"""Her (female body) clothes, P1 B5 (P1_ROLLOUT §1.2-1.3, §2, §3.0, §3.1): the bare base and the clothing items, every pixel
typed by hand. Round 1: the bare base, the tank top and the shorts, at rest (idle frame 0), facing S, E, N and W; the tank
and the shorts passed and are locked (locked/clothes_tank_r1, clothes_shorts_r1; clothes.ITEM_LOCKS). Round 2: the bare
base redrawn (BASE, UNDER; round 1's kept as BASE_R1, UNDER_R1 for the critic's context), and lock polish variants of
the tank and shorts, adopted (OWNER_QUEUE decision 18) and locked again at round 2 (locked/clothes_tank_r2, clothes_shorts_r2):
the ids 'tank' and 'shorts' are the adopted drawings, round 1's are 'tank_r1' and 'shorts_r1' (GAME_ID). Round 3: the
shorts' side-on far-cuff tick fixed and locked again (clothes_shorts_r3; round 2's drawing 'shorts_r2'); the bare base's
round 3 fixes (BASE, UNDER; round 2's kept as BASE_R2, UNDER_R2); the DRESS, the SKIRT and the NIGHTGOWN at rest, S, E, N
and W, the sleeves as parts over her front arms (ITEM_FRONT). Round 3's verdict: the SKIRT passed and is locked at round 3
(locked/clothes_skirt_r3, its look with her blouse and boots); the dress and the nightgown are redrawn in round 4. Round 4:
the DRESS and the NIGHTGOWN redrawn on both critics' findings (round 3's kept as 'dress_r3', 'nightgown_r3'), each with a
second ramp, a TRIM in its own slot ('top2', as her blouse's cream): the dress's collar, sash and bow, the nightgown's neck
binding, bow, sleeve bands and hem ruffle; and SKIRT_P, a lock polish variant of the skirt (POLISH). Round 4's verdict:
the DRESS passed and is locked at round 4 (locked/clothes_dress_r4); the skirt polish was not adopted. Round 5: the
NIGHTGOWN redrawn (round 4's kept as 'nightgown_r4'), and the everyday tops begin with four, the TEE, the LONG TEE, the
SHIRT and the SWEATER, at rest, S, E, N and W, each told apart by its outline (sleeves, neckline, collar, hem, bagginess).

Letters ('.' empty; the reset's one outline 'o', #2e1a01, never recoloured):
  - the base: her skin 1-4 (deep, shadow, base, light; core.body_palette), the face's w g i j p b (her locked face, from
    hair_f.BALD), and the modest underclothes 5-8 (deep, shadow, base, light: one muted colour, fixed, UNDER below);
  - an item: its own slot's step letters in its own colours (ITEM_PAL): a top in Q R T U (deep, shadow, base, light), a
    bottom in G H M N, as her sample's top2 and bottom slots are keyed (sheet.LAYERS), so the game's recolour maps them by
    step; a top's trim, where it has one, in l m n q in a second slot, 'top2' (ITEM_SLOT). At the first picks (ITEM_PAL) an
    item draws exactly as typed.

How the base is stored (BASE[<facing>]): parts in her paint order, each (x0, y0, rows) in frame space:
  'back'   parts behind the torso (side on: the far arm), pasted first;
  'body'   the torso and the legs, one part: the bare skin, the camisole over the chest to the waist, the shorts-shaped
           underwear over the hips;
  'front'  the arms in front (her hands are her locked hands, pixel for pixel), pasted after every garment's body;
  the head is hair_f.BALD[<facing>] (her locked face and neck, the bald scalp), pasted last.
The base layer is all of it composed in that order. Her locked bob (or any hair) and every item lie over it (Z base 10).

How an item is stored (ITEMS[<id>][<facing>] = (x0, y0, rows)): its whole drawing at rest, in frame space, drawn for her
body. A worn frame pastes base back, base body, the items by depth (bottom 30, top 40, outer 50), base front, the head,
the hair; the item's sheet layer is what of it survives there (clothes.item_layer): pre-occluded, as LPC sheets are, by
her arms in front, her head and her hair, never by another garment. Composed by depth over the base (the game's order),
the layers give the paint-order frame again, 0 px (clothes.py check).

The keyed regions (P1_ROLLOUT §1.2: socks, gloves and the wrist cuff recolour the base's hand, wrist, ankle, shin and knee):
REGIONS[<facing>][<region>] = [(part, y0, y1), ...]: the skin pixels of that base part ('front0', 'front1', 'back0',
'body') on rows y0..y1-1. clothes.regions() gives the mask per pixel; the art is the same skin either way.
"""

# ---- the underclothes: one muted colour, never recoloured (fixed), a warm greige two value steps under her skin (L* 56
# against her skin's 83), so at night it reads as cloth, not skin (STANDARD §3, §9). Each step a master step: stone.warm's
# shadow, base and light, its deep a stated mix of stone.warm's and plum's deep (a violet-leaning deep, as her ramps)
UNDER_R1 = {'5': '#55403f', '6': '#79675c', '7': '#928476', '8': '#a49b8d'}

# ---- the items' first picks (each a 4-step ramp: deep, shadow, base, light). Chosen on the night plate against her skin
# and her bob (clothes.py nightcheck), and against each other in grey:
#   tank   a sage moss green (hue 115-125), mid-light (base L* 60), so it sits two value steps under her skin and two over
#          her auburn hair where the bob lies on it; complementary to the auburn; the deep a blue-green near-black
#   shorts a bruised-denim navy (base L* 33), dark, so it parts from the sage tank, from her skin and from her violet
#          bodice (L* 48) by two value steps each
ITEM_PAL = {
    'tank': {'Q': '#2c4a3e', 'R': '#60734e', 'T': '#8d9965', 'U': '#b4b77f'},
    'shorts': {'G': '#1f2236', 'H': '#2c3756', 'M': '#3b4a6c', 'N': '#5d7195'},
}
# the slot each item's letters are keyed in, by step (sheet.LAYERS' format: slot key, ramp kind, {letter: step})
ITEM_SLOT = {
    'tank': ('top', 'pl_top_tank', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4})}),
    'shorts': ('bottom', 'pl_bottom_shorts', {'bottom': ('bottom', 'cloth', {'G': 1, 'H': 2, 'M': 3, 'N': 4})}),
}

# ======================================================================================================================
# FACING S. Her locked idle S: the right hand on the hip (screen left, the elbow out), the left arm easy (screen right),
# the weight on the screen-left leg. Under the clothes: the shoulders slope from the neck (x22-26) to the arms; the bust
# rows 40-42 (the camisole's top edge on row 40, a 1 px strap over each shoulder, x20 and x28), the waist rows 43-45
# (x19-29), the hips rows 46-48 (the underwear's waistband a deep row on 46), the legs from row 50: the planted leg
# straight (a lit kneecap and a deep crease at the knee, row 54), the easy leg's knee against it, its foot on its toes
# (the boot's lifted heel); bare feet with the toes marked by a shadow pixel between lit ones. Light from the top left.
# The arms are drawn over the torso; the hands (rows 45-51) are her locked hands.
_BODY_S_R1 = (15, 37, """
.oooooo33221oooooo.
o44438343332363322o
o44338333332263221o
..o5555555555555o..
..o8877765777665o..
...o76665566655o...
....o877777665o....
....o877776765o....
....o777777665o....
...o55555555555o...
...o87777777666o...
....o777656666o....
...o5555o55555o....
...o4332o3332o.....
...o4332o3322o.....
...o4332o3322o.....
...o4322o3322o.....
...o3431oo431o.....
...o4322o.o332o....
...o4322o.o332o....
...o432o...o332o...
...o332o...o332o...
..o44332o.o3332o...
..o32323o..ooooo...
..ooooooo..........
""")
_FRONT_S = [
    # her right arm, the hand on the hip: the upper arm down and out to the elbow (x11, rows 43-45), the forearm in to
    # the locked hand (rows 45-49)
    (11, 38, """
....o443.
...o4432.
..o432o..
..o432o..
.o432o...
o432o....
o431o....
o333ooo..
.o33322o.
..oo3322o
....oo21o
......oo.
"""),
    # her left arm, easy: in the shade side, the lit edge toward the body; the locked forearm and hand (rows 45-51)
    (30, 39, """
3322o.
o322o.
o321o.
o32o..
.o32o.
.o31o.
.o21o.
.o21o.
..o21o
..o21o
.o221o
..o11o
...oo.
"""),
]

# ======================================================================================================================
# FACING E. Her locked idle E: the near hand on the hip with the elbow jutting back (x18), the weight on the far leg
# (straight, its foot flat), the near knee bent forward and its heel lifted. Lit from the top left: her back lit, her
# front (the bust's profile, rows 38-42) in shade. The far arm hangs behind the torso and never shows side on (Sun
# Haven's side views show none), so E has no back part. The bare feet in profile, the toes forward; the far leg a step
# darker.
_BODY_E_R1 = (18, 37, """
.ooooooooooooo..
.o443333343322o.
.o433333333322o.
.o555555555555o.
.o87777777766o..
.o87777766555o..
..o877777776o...
..o877777766o...
..o777777666o...
.o55555555555o..
.o87777777766o..
.o7777777766o...
..o55555555o....
..o34433332o....
..o23433322o....
.o32o343322o....
.o32oo34322o....
.o32o.o33342o...
.o32o..o3332o...
.o32o..o3332o...
.o32o..o332o....
.o32oo..o32o....
.o3322o.o332o...
.o32222ooo332o..
.ooooooo.ooooo..
""")
_FRONT_E = [
    # the near arm: the shoulder cap under the neck, the upper arm down and back to the elbow (x18, rows 43-45), the
    # forearm forward to the locked hand on the hip (rows 45-49)
    (18, 38, """
....o43o.
...o432o.
...o432o.
..o432o..
.o432o...
o432o....
o331o....
o333ooo..
.oo3322o.
...oo332o
.....oo2o
.......o.
"""),
]

# ======================================================================================================================
# FACING N (from behind). Her locked idle N: her left arm easy (screen left), her right hand on the hip (screen right, the
# elbow out to x37); the bob covers her shoulders to row 40 on the left. The back: the camisole's back and its straps,
# the underwear's seat with its centre seam, the legs straight with a crease behind each knee (row 54), the calves, the
# heels. Lit from the top left: the screen-left side lit, the right arm in shade.
_BODY_N_R1 = (17, 37, """
.oooo33221oooo...
o44833333336322o.
o43833333336221o.
.o55555555555o...
.o88777677665o...
.o87776776655o...
..o877767665o....
..o877767665o....
..o777767665o....
.o55555555555o...
.o87777677666o...
.o77776566665o...
.o55555o55555o...
..o4332o3322o....
..o4332o3322o....
..o4332o3322o....
..o4322o3322o....
..o4322o3222o....
..o4332o3321o....
..o4332o3321o....
..o332o.o322o....
..o332o.o322o....
..o3322o3221o....
..o2221o2211o....
..ooooooooooo....
""")
_FRONT_N = [
    # her left arm, easy: the locked forearm and hand (rows 45-51)
    (13, 37, """
..ooo..
.o443o.
.o432o.
.o432o.
.o432o.
..o43o.
.o32o..
.o33o..
.o33o..
.o32o..
o32o...
o32o...
o332o..
.o21o..
..oo...
"""),
    # her right arm, the hand on the hip: the upper arm down and out to the elbow (x37, rows 43-45), the forearm in to
    # the locked hand (rows 45-49), in shade
    (29, 37, """
..ooo.....
.3321o....
.o3221o...
.o3221o...
..o3221o..
...o321o..
....o321o.
....o332o.
...oo321o.
.o12222o..
o1222oo...
o11oo.....
.oo.......
"""),
]

# ======================================================================================================================
# FACING W, drawn for W (never E flipped): the face toward the light, so her front (the bust's profile) is lit and her
# back in shade; the near arm's hand on the hip with the elbow jutting back (x30); the near leg (lit) bent forward with
# its heel lifted, the far leg (dark) straight, its foot flat. The locked hand (rows 45-49) and neck (row 37) are hers.
_BODY_W_R1 = (15, 37, """
...ooooooooooooo..
..o443333333322o..
..o433333333322o..
..o555555555555o..
...o88777777766o..
...o65567777766o..
....o877777766o...
....o877777766o...
....o777777666o...
...o55555555555o..
...o87777777766o..
...o7777777766o...
....o55555555o....
....o44333322o....
....o43333222o....
....o433322o32o...
....o34322oo32o...
...o43322o.o32o...
...o3321o..o32o...
....o332o..o32o...
....o32o...o32o...
...o332o..oo32o...
..o4332o.o3322o...
.o332oooo32222o...
..oooo..ooooooo...
""")
_FRONT_W = [
    # the near arm: the shoulder cap, the upper arm down and back to the elbow (x30, rows 43-45), the forearm forward to
    # the locked hand on the hip
    (21, 38, """
..o43o.....
..o432o....
..o432o....
...o432o...
....o432o..
.....o432o.
.....o133o.
...ooo333o.
..o3322oo..
.o332oo....
.o2oo......
..o........
"""),
]

BASE_R1 = {
    'S': {'back': [], 'body': _BODY_S_R1, 'front': _FRONT_S},
    'E': {'back': [], 'body': _BODY_E_R1, 'front': _FRONT_E},
    'N': {'back': [], 'body': _BODY_N_R1, 'front': _FRONT_N},
    'W': {'back': [], 'body': _BODY_W_R1, 'front': _FRONT_W},
}

# ======================================================================================================================
# THE BARE BASE, ROUND 2 (round 1 above, kept as the critic's context: BASE_R1, UNDER_R1). Round 1 read as a TOWEL, a TUBE
# DRESS or a BANDEAU swimsuit in both critiques: its 1 px straps vanished, its top edge was ruler straight, and camisole
# and underwear were one greige in parallel dark and light rows. Round 2 draws TWO plain underclothes pieces:
#   - the camisole in the lit step (8) with one shade (7) down the shade side and under the bust, flat, no rows; its top
#     edge a deep line (5) in a SCOOP (facing S the middle 4 px, from behind the middle 3, dropped a row; side on the
#     front 2-3 px dropped a row); 2 px STRAPS (the lit step over the shadow step's line, 8 6) from its top corners up
#     over the shoulder to the root of the neck, both facing S and N, the near one side on (E: three px show in front of
#     the arm; W: one, as the tank's own neckline meets the arm there);
#   - a 1 px deep line (5) between the pieces at the waist;
#   - the briefs ONE STEP DARKER (7, its shade 6), flat, no hem row: they end on the skin.
# The ramp is darker than round 1's (two value steps off her skin under the moon grade; still a muted warm greige, its
# shadows leaning violet as her ramps do). Side on, the legs bend at the knee: the near knee a px forward of the thigh and
# the shin set back from it (the front edge steps back 2 px from the knee to the ankle), the far leg's knee a px forward
# of its shin and its calf a px back; a deep pixel in the near knee's pit. Facing S and N the legs are round 1's (the
# critics: clean). Every strap, scoop and waist pixel lies under the locked tank, the locked shorts and her own blouse
# and trousers (clothes.py check: modesty in every look; the 0 px condition).
UNDER_R2 = {'5': '#463236', '6': '#5c4644', '7': '#6c5b53', '8': '#827569'}

_BODY_S_R2 = (15, 37, """
.oooooo33221oooooo.
o44438643332863322o
o44386333332286221o
..o5555333355555o..
..o8888555588777o..
...o88888888777o...
....o877887777o....
....o888888877o....
....o888888877o....
...o55555555555o...
...o77777777666o...
....o777777666o....
...o7777o77666o....
...o4332o3332o.....
...o4332o3322o.....
...o4332o3322o.....
...o4322o3322o.....
...o3431oo431o.....
...o4322o.o332o....
...o4322o.o332o....
...o432o...o332o...
...o332o...o332o...
..o44332o.o3332o...
..o32323o..ooooo...
..ooooooo..........
""")

_BODY_E_R2 = (18, 37, """
.ooooooooooooo..
.o443333843322o.
.o433333863322o.
.o555555555332o.
.o88888888855o..
.o88888888887o..
..o888888877o...
..o888888877o...
..o888888877o...
.o55555555555o..
.o77777777766o..
.o7777777766o...
..o77777776o....
..o34433332o....
..o2o443332o....
.o322o44332o....
.o322oo4332o....
.o32o.o13342o...
o332o.o43332o...
o332o..o332o....
.o32o..o332o....
.o32oo..o32o....
.o3322o.o332o...
.o32222ooo332o..
.ooooooo.ooooo..
""")

_BODY_N_R2 = (17, 37, """
.oooo33221oooo...
o44863333386322o.
o48633333338621o.
.o55553335555o...
.o88885558877o...
.o88888888777o...
..o888888877o....
..o888888877o....
..o888888877o....
.o55555555555o...
.o77777777666o...
.o77777677666o...
.o77777o77666o...
..o4332o3322o....
..o4332o3322o....
..o4332o3322o....
..o4322o3322o....
..o4322o3222o....
..o4332o3321o....
..o4332o3321o....
..o332o.o322o....
..o332o.o322o....
..o3322o3221o....
..o2221o2211o....
..ooooooooooo....
""")

_BODY_W_R2 = (15, 37, """
...ooooooooooooo..
..o443338633322o..
..o433386333322o..
..o433555555555o..
...o55888888877o..
...o88888888877o..
....o788888877o...
....o888888877o...
....o888888877o...
...o55555555555o..
...o77777777766o..
...o7777777766o...
....o77777776o....
....o44333322o....
....o443332o2o....
....o44332o322o...
....o4332oo322o...
...o44331o.o32o...
...o43332o.o332o..
....o432o..o332o..
....o432o..o32o...
....o32o..oo32o...
...o432o.o3322o...
..o332ooo32222o...
..ooooo.ooooooo...
""")

BASE_R2 = {
    'S': {'back': [], 'body': _BODY_S_R2, 'front': _FRONT_S},
    'E': {'back': [], 'body': _BODY_E_R2, 'front': _FRONT_E},
    'N': {'back': [], 'body': _BODY_N_R2, 'front': _FRONT_N},
    'W': {'back': [], 'body': _BODY_W_R2, 'front': _FRONT_W},
}

# ======================================================================================================================
# THE BARE BASE, ROUND 3 (round 2 above, kept as the record: BASE_R2, UNDER_R2). Round 2 passed with the tank and the
# shorts (decision 18: the base is judged through the items it shows under) and takes both critics' fixes:
#   - the briefs TWO value steps darker than the camisole (6, its shade 5; the camisole 8 with its shade 7), the 1 px waist
#     line kept (5): at 1x and at night two pieces, the line the briefs' own top edge, not a belt on a playsuit;
#   - the ramp HUE-SHIFTED, not only darker: a warm sand lit step (8, L* 51, hue 80), a cooler taupe shade (7, L* 42, hue
#     34), a mauve (6, L* 33, hue 345) and a violet deep (5, L* 23, hue 314); chroma 10-15 so the shift shows (round 2's
#     ramp ran hue 71 to 6 at chroma 9-10 and read as greige only darker). By moonlight the light end sits 0.174 under
#     her skin's median (the line is 0.15);
#   - facing N, the nape: her neck (rows 33-36, her locked pixels) flares a px each side into the shoulders at its base
#     (row 37) in shade, the upper back under it in the neck's shade on its right half, and the straps stand straight up
#     from the camisole's top corners over the shoulder blades (x19-20, x28-29) instead of hugging the neck, so the lit
#     neck is 5 px and the skin under it widens into shoulders, not one skin rectangle. The top row of the nape is her
#     locked neck (row 33, under the bob): the hair's shadow there would change her locked frame, so it is not drawn;
#   - side on, the straps as far as the locked tank allows (every strap pixel under it): facing E 3 px (2 px across on
#     row 39) as round 2; facing W 3 px (round 2: 1), down from the arm to the camisole's front corner, 2 px across on
#     row 40.
# Every other pixel is round 2's.
UNDER = {'5': '#3e3345', '6': '#5c4852', '7': '#745e5a', '8': '#877761'}

_BODY_S = (15, 37, """
.oooooo33221oooooo.
o44438643332863322o
o44386333332286221o
..o5555333355555o..
..o8888555588777o..
...o88888888777o...
....o877887777o....
....o888888877o....
....o888888877o....
...o55555555555o...
...o66666666555o...
....o666666555o....
...o6666o66555o....
...o4332o3332o.....
...o4332o3322o.....
...o4332o3322o.....
...o4322o3322o.....
...o3431oo431o.....
...o4322o.o332o....
...o4322o.o332o....
...o432o...o332o...
...o332o...o332o...
..o44332o.o3332o...
..o32323o..ooooo...
..ooooooo..........
""")
_BODY_E = (18, 37, """
.ooooooooooooo..
.o443333843322o.
.o433333863322o.
.o555555555332o.
.o88888888855o..
.o88888888887o..
..o888888877o...
..o888888877o...
..o888888877o...
.o55555555555o..
.o66666666655o..
.o6666666655o...
..o66666665o....
..o34433332o....
..o2o443332o....
.o322o44332o....
.o322oo4332o....
.o32o.o13342o...
o332o.o43332o...
o332o..o332o....
.o32o..o332o....
.o32oo..o32o....
.o3322o.o332o...
.o32222ooo332o..
.ooooooo.ooooo..
""")
_BODY_N = (17, 37, """
.ooo2333321ooo...
o48623332218621o.
o48633333338621o.
.o55553335555o...
.o88885558877o...
.o88888888777o...
..o888888877o....
..o888888877o....
..o888888877o....
.o55555555555o...
.o66666666555o...
.o66666566555o...
.o66666o66555o...
..o4332o3322o....
..o4332o3322o....
..o4332o3322o....
..o4322o3322o....
..o4322o3222o....
..o4332o3321o....
..o4332o3321o....
..o332o.o322o....
..o332o.o322o....
..o3322o3221o....
..o2221o2211o....
..ooooooooooo....
""")
_BODY_W = (15, 37, """
...ooooooooooooo..
..o443338633322o..
..o433386333322o..
..o433865555555o..
...o55888888877o..
...o88888888877o..
....o788888877o...
....o888888877o...
....o888888877o...
...o55555555555o..
...o66666666655o..
...o6666666655o...
....o66666665o....
....o44333322o....
....o443332o2o....
....o44332o322o...
....o4332oo322o...
...o44331o.o32o...
...o43332o.o332o..
....o432o..o332o..
....o432o..o32o...
....o32o..oo32o...
...o432o.o3322o...
..o332ooo32222o...
..ooooo.ooooooo...
""")

BASE = {
    'S': {'back': [], 'body': _BODY_S, 'front': _FRONT_S},
    'E': {'back': [], 'body': _BODY_E, 'front': _FRONT_E},
    'N': {'back': [], 'body': _BODY_N, 'front': _FRONT_N},
    'W': {'back': [], 'body': _BODY_W, 'front': _FRONT_W},
}

# the legs' regions by row in every facing: the knee (the kneecap and the crease), the shin, the ankle with the foot
_LEGS = {'knee': [('body', 53, 56)], 'shin': [('body', 56, 58)], 'ankle': [('body', 58, 62)]}
REGIONS = {
    'S': dict(_LEGS, hand=[('front0', 46, 50), ('front1', 49, 52)], wrist=[('front0', 45, 46), ('front1', 47, 49)]),
    'E': dict(_LEGS, hand=[('front0', 46, 50)], wrist=[('front0', 45, 46)]),
    'N': dict(_LEGS, hand=[('front0', 49, 52), ('front1', 46, 50)], wrist=[('front0', 47, 49), ('front1', 45, 46)]),
    'W': dict(_LEGS, hand=[('front0', 46, 50)], wrist=[('front0', 45, 46)]),
}

# ======================================================================================================================
# THE TANK TOP. A plain fitted sleeveless top: 2 px straps over the shoulders (covering the camisole's), a scoop neck
# (the skin of the upper chest showing to row 39, the neckline's lowest edge on row 40), the armholes cut to the arm,
# hip length (the lit hem lip on row 46, its outline on 47, so it meets her trousers' top on 48 with no gap; facing S and
# N the hem curves, its middle a row lower than its ends). Cloth with
# form: the lit plane down the left, the base, the shade down the right; the bust's centre split and the shadow under
# it (rows 41-42), two short pulls at the waist converging toward the middle (rows 44-45), a lit hem lip.
_TANK_S = (17, 37, """
.oooo.....oooo....
.oUTo.....oTRo....
oUUTTo...oTRRQo...
oUUTTToooTTRRQo...
oUUTTTRQTTTRRQo...
.oTRRRQQRRRQQo....
..oUTTTTTRRQo.....
..oURTTTTTRQo.....
..oUTRTTTRRQo.....
.oUUUUUTTTTRRo....
.oooUUUTTTRooo....
...ooooooooo......
""")

# THE SHORTS. Plain mid-thigh shorts: the waistband (a lit row over a deep line, rows 46-47, under any top at rest), the
# body over the hips (a fly seam), the crotch, the legs to mid-thigh with a turned hem (a deep crease over a lit cuff, the
# cuff flaring 1 px), the inseam an outline column. The hem's outline on row 52, so the bare thigh shows from row 53.
_SHORTS_S = (17, 45, """
..ooooooooooo..
.oNNNNNMMMMMHo.
.oGGGGGGGGGGGo.
.oNMMMMGMMHHGo.
.oNMMMHGMMHHGo.
oNMMHHGoMMHHGGo
oNNNNMMoNNNMMHo
ooooooooooooooo
""")

# side on (E): the back of the tank up to the shoulder (row 37), the strap under the near arm, the scoop dropping to the
# front's low edge on row 40 (the upper chest's skin showing in front of the arm, rows 38-39); lit on her back, the
# shade and the bust's underside at the front; the pulls at the waist; the lit hem lip
_TANK_E = (18, 37, """
.ooooo..........
.oUUTTTTo.......
.oUTTTTTTo......
.oUTTTTTTTooooo.
.oUTTTTTTTTRRo..
.oUTTTTTRRQQQo..
..oUTTTTTTRRo...
..oUTRTTTTRQo...
..oUTTRTTTRQo...
.oUUUUTTTTTRRo..
.ooooooooooooo..
""")
_SHORTS_E = (18, 45, """
..ooooooooooo...
.oNNNNNNNMMMHo..
.oGGGGGGGGGGGo..
.oNMMMMMMHHHGo..
.oNMMMMMMHHHGo..
.oNMMMMMHHHGo...
.oMoNNNNNMMHo...
.oooooooooooo...
""")
# from behind: the straps over the shoulders, a shallow back scoop (row 39), the back lit on the left and in shade on its
# right half (the light top left, as facing S), the pulls at the waist, the hem lip lit on the left
_TANK_N = (17, 37, """
.oooo.....oooo...
.oUTo.....oTRo...
oUUTToooooRRRQo..
oUUTTTTTRRRRRQo..
.oUTTTTTRRRRRo...
.oUTTTTTRRRRQo...
..oUTTTTRRRQo....
..oUTRTTRRRQo....
..oUTTRTRRRQo....
.oUUUUTTTRRRRo...
.oooUUTTRRRooo...
...ooooooooo.....
""")
# from behind: the seat's centre seam, the inseam, the turned hems
_SHORTS_N = (17, 45, """
..ooooooooooo..
.oNNNNNMMMMMHo.
.oGGGGGGGGGGGo.
.oNMMMMGMMHHGo.
.oNMMMHGMHHHGo.
oNMMHHGoMMHHGGo
oNNNNMMoNNNMMHo
ooooooooooooooo
""")
# W, drawn for W: the front (left) toward the light, the back in shade
_TANK_W = (16, 37, """
..........ooooo..
.......oUTTTRRo..
......oUTTTTRRo..
.oooooUTTTTTRRo..
..oUUTTTTTTTRRo..
..oRQQRTTTTTRRo..
...oUTTTTTTRRo...
...oUTTTTRTRQo...
...oUTTTRTTRQo...
..oUUUUUTTTTRRo..
..ooooooooooooo..
""")
_SHORTS_W = (16, 45, """
..ooooooooooo....
.oNNNNNNNMMMHo...
.oGGGGGGGGGGGo...
.oNNMMMMMMHHGo...
.oNNMMMMMMHHGo...
.oNMMMMMMHHHGo...
.oNNNNNNMMHoHo...
.ooooooooooooo...
""")

ITEMS = {
    'tank': {'S': _TANK_S, 'E': _TANK_E, 'N': _TANK_N, 'W': _TANK_W},
    'shorts': {'S': _SHORTS_S, 'E': _SHORTS_E, 'N': _SHORTS_N, 'W': _SHORTS_W},
}

# ======================================================================================================================
# LOCK POLISH, round 2 (the critics' round 1 notes; judged against the locks, kept only if scored better): separate
# variants of the locked items, the same slot, letters and first picks. The locks (tank, shorts) never change.
# tank_p: the neckline a U, its middle 3 px two rows under its corners (row 41 facing S, the camisole's scoop exactly, so
#   no underwear shows inside it), one sage row under it between the two under-bust shades (no split pixel to touch it);
#   one 3 px diagonal pull from the hand on her hip (screen left) toward the bust and a 2 px pull at the right hip off
#   the side shade, in place of the specks; side on the front 3 px of the neckline a row lower (the camisole's scoop);
#   from behind the right-third shade shaped (from x27 at the shoulder blade in to x25 at the waist, out to x26 at the
#   hip), the mid-back specks gone.
_TANK_P_S = (17, 37, """
.oooo.....oooo....
.oUTo.....oTRo....
oUUTTo...oTRRQo...
oUUTTo...oTRRQo...
oUUTTToooTTRRQo...
.oTRRRTTTRRQQo....
..oUTTRTTTRQo.....
..oUTRTTRTRQo.....
..oURTTTTRRQo.....
.oUUUUUTTTTRRo....
.oooUUUTTTRooo....
...ooooooooo......
""")
_TANK_P_E = (18, 37, """
.ooooo..........
.oUUTTTTo.......
.oUTTTTTTo......
.oUTTTTTTTo.....
.oUTTTTTTTTooo..
.oUTTTTTRRQQQo..
..oUTTTTTTRRo...
..oUTRTTTTRQo...
..oUTTRTTTRQo...
.oUUUUTTTTTRRo..
.ooooooooooooo..
""")
_TANK_P_N = (17, 37, """
.oooo.....oooo...
.oUTo.....oTRo...
oUUTToooooRRRQo..
oUUTTTTTTTRRRQo..
.oUTTTTTTTRRRo...
.oUTTTTTTRRRQo...
..oUTTTTTRRQo....
..oUTTTTRRRQo....
..oUTTTTRRRQo....
.oUUUUTTTRRRRo...
.oooUUTTRRRooo...
...ooooooooo.....
""")
_TANK_P_W = (16, 37, """
..........ooooo..
.......oUTTTRRo..
......oUTTTTRRo..
....oUUTTTTTRRo..
..oooUTTTTTTRRo..
..oRQQRTTTTTRRo..
...oUTTTTTTRRo...
...oUTTTTRTRQo...
...oUTTTRTTRQo...
..oUUUUUTTTTRRo..
..ooooooooooooo..
""")
# shorts_p: a row longer (the hem's outline on row 53, mid-thigh); the inseam's outline column from row 48 facing S and
#   N (two rows higher), so the legs part over five rows; the sides straight, no flare at the cuffs; side on the seat's
#   lower back edge a px in (rows 50-51) and the far leg's cuff behind it, the inseam from row 49
_SHORTS_P_S = (17, 45, """
..ooooooooooo..
.oNNNNNMMMMMHo.
.oGGGGGGGGGGGo.
.oNMMMMoMMHHGo.
.oNMMMHoMMHHGo.
.oNMMHGoMMHHGo.
.oNMMHGoMMHHGo.
.oNNNMMoNNNMHo.
.ooooooooooooo.
""")
_SHORTS_P_N = (17, 45, """
..ooooooooooo..
.oNNNNNMMMMMHo.
.oGGGGGGGGGGGo.
.oNMMMMoMMHHGo.
.oNMMMHoMHHHGo.
.oNMMHGoMMHHGo.
.oNMMHGoMMHHGo.
.oNNNMMoNNNMHo.
.ooooooooooooo.
""")
_SHORTS_P_E = (18, 45, """
..ooooooooooo...
.oNNNNNNNMMMHo..
.oGGGGGGGGGGGo..
.oNMMMMMMHHHGo..
.oNMoMMMMHHHGo..
..oMoMMMMHHGo...
..oMoMMMMHHGo...
.oNNoNNNNNMHo...
.oooooooooooo...
""")
_SHORTS_P_W = (16, 45, """
..ooooooooooo....
.oNNNNNNNMMMHo...
.oGGGGGGGGGGGo...
.oNNMMMMMMHHGo...
.oNNMMMMMHoHGo...
.oNMMMMMHHoHo....
.oNMMMMMHHoHo....
.oNNNNNMMHoNMo...
.ooooooooooooo...
""")
# ROUND 2's RULING (OWNER_QUEUE decision 18): both critics scored the polish variants BETTER, so they are ADOPTED and
# locked again at round 2 (locked/clothes_tank_r2, clothes_shorts_r2). From here the item ids 'tank' and 'shorts' are the
# adopted drawings; round 1's drawings stay as 'tank_r1' and 'shorts_r1', the record its locks (clothes_*_r1) hold.
# GAME_ID names the wardrobe item a drawing is (its lock folder's name and item.json's 'item').
ITEMS['tank_r1'], ITEMS['shorts_r1'] = ITEMS['tank'], ITEMS['shorts']
ITEMS['tank'] = {'S': _TANK_P_S, 'E': _TANK_P_E, 'N': _TANK_P_N, 'W': _TANK_P_W}
ITEMS['shorts'] = {'S': _SHORTS_P_S, 'E': _SHORTS_P_E, 'N': _SHORTS_P_N, 'W': _SHORTS_P_W}
ITEM_PAL['tank_r1'], ITEM_PAL['shorts_r1'] = ITEM_PAL['tank'], ITEM_PAL['shorts']
ITEM_SLOT['tank_r1'], ITEM_SLOT['shorts_r1'] = ITEM_SLOT['tank'], ITEM_SLOT['shorts']
GAME_ID = {'tank_r1': 'tank', 'shorts_r1': 'shorts'}

# ROUND 3, the shorts' lock fix (critic B, round 2: side on, the far leg's cuff behind the seat read as a separate navy
# tick, a 1 px column between two outlines; a garment is one piece). The inner outline column between the far leg and the
# near thigh, rows 49-51, becomes the shade step: the far leg joins the seat with a crease and the legs part only at the
# cuff (row 52). S and N unchanged. Locked again at round 3 (locked/clothes_shorts_r3); round 2's drawing is 'shorts_r2'.
_SHORTS_R3_E = (18, 45, """
..ooooooooooo...
.oNNNNNNNMMMHo..
.oGGGGGGGGGGGo..
.oNMMMMMMHHHGo..
.oNMHMMMMHHHGo..
..oMHMMMMHHGo...
..oMHMMMMHHGo...
.oNNoNNNNNMHo...
.oooooooooooo...
""")
_SHORTS_R3_W = (16, 45, """
..ooooooooooo....
.oNNNNNNNMMMHo...
.oGGGGGGGGGGGo...
.oNNMMMMMMHHGo...
.oNNMMMMMHHHGo...
.oNMMMMMHHHHo....
.oNMMMMMHHHHo....
.oNNNNNMMHoNMo...
.ooooooooooooo...
""")
ITEMS['shorts_r2'] = ITEMS['shorts']
ITEMS['shorts'] = dict(ITEMS['shorts_r2'], E=_SHORTS_R3_E, W=_SHORTS_R3_W)
ITEM_PAL['shorts_r2'], ITEM_SLOT['shorts_r2'] = ITEM_PAL['shorts'], ITEM_SLOT['shorts']
GAME_ID['shorts_r2'] = 'shorts'
# lock polish variants under judgement (none open: round 2's were adopted)
POLISH = {}


# ======================================================================================================================
# ROUND 3: THE DRESS, THE SKIRT AND THE NIGHTGOWN, at rest (idle frame 0), facing S, E, N and W, on the round 3 base. Every
# pixel typed by hand. Each is its own silhouette (measured, LESSONS: the B5 r3 table): the dress fitted to a waist and
# flaring a little to just under the knee, the skirt flaring fully from the waist to the knee, the nightgown loose from
# the shoulders, no waist, to mid-calf. Cloth with form: lit on the left (the light top left), the base, a shade down the
# right, the deep at the far edge and in creases; each ramp HUE-SHIFTED (warm lights, cool shades). Detail on the edges
# that name the garment: the dress a bound round neck, cap sleeves with a lit band, a sash (a lit ribbon row over a deep
# row) and a lit hem band; the skirt a lit waistband, three folds (lit ridges, shade valleys) with the hem notched at the
# two valleys, a lit hem band; the nightgown a bound neckline, loose short sleeves flaring to a lit band, long gathers and
# a cream ruffle at the hem over a seam line. One outline. Pre-occluded by her front arms, head and hair; the sleeves are
# ITEM_FRONT parts, painted over her front arms (clothes.paint). The hems part from the legs: two bare legs under every
# hem, the hem standing 1-4 px off them.
#
# First picks (clothes.py night: each 0.08+ from her skin by moonlight, and from her hair where they touch):
#   dress      a faded cornflower (base L* 58, hue 254): its light a cooler-lit cyan-grey (hue 226), its shade a
#              violet-blue (275), its deep a violet slate (300); apart from the sage tank, the navy shorts and her auburn
#   skirt      a moss green (base L* 40, hue 150): a yellow-olive light (119), a teal shade (177), a blue-slate deep
#              (214); a step under her blouse's violet bodice and far from it in hue, apart from the boots
#   nightgown  a heather mauve (base L* 54, hue 319) with cream lights (L* 76, hue 83) and violet shades (L* 42 and 29,
#              hue 307). A pale gown can't pass: from behind, under a long gown her visible skin is mostly her arms'
#              shade step (0.305 by moonlight), from the front her base step (0.418), so anything from 0.23 to 0.39 fails
#              one facing (a lilac grey, base L* 66, sat 0.044 from her skin facing N)
ITEM_PAL['dress'] = {'Q': '#463f5e', 'R': '#536c93', 'T': '#6593b4', 'U': '#89b6c4'}
ITEM_PAL['skirt'] = {'G': '#14323b', 'H': '#264b44', 'M': '#47624a', 'N': '#7a8055'}
ITEM_PAL['nightgown'] = {'Q': '#4a4256', 'R': '#6a6078', 'T': '#8c7c90', 'U': '#c8b9a3'}
ITEM_SLOT['dress'] = ('top', 'pl_top_dress', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4})})
ITEM_SLOT['skirt'] = ('bottom', 'pl_bottom_skirt', {'bottom': ('bottom', 'cloth', {'G': 1, 'H': 2, 'M': 3, 'N': 4})})
ITEM_SLOT['nightgown'] = ('top', 'pl_top_nightgown', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4})})
# a one-piece (the wardrobe's 'onepiece' flag: it clears the bottoms) covers the underwear as a bottom would
ONE_PIECE = {'dress', 'nightgown'}

# THE DRESS: a round neck bound in the light step, cap sleeves (ITEM_FRONT) with a lit band at the hem, a fitted bodice
# (the bust's underside in shade, lit down the left), a sash at the waist (a lit ribbon row over a deep row), an A-line
# skirt from row 47 flaring 2-3 px past the hips to a lit hem band on row 54, its outline on row 55 (just under the knee);
# two folds (a shade crease with a lit ridge beside it) fanning from the sash
_DRESS_S = (15, 37, """
.oooooo.....oooooo.
oUUTTTo.....oTTRRQo
oUTTTTUo...oUTRRRQo
..oUTTTUoooUTTRRo..
..oUTTTTUUUTTRRRo..
...oURRTTTTRRRRo...
....oUTTTTTRRRo....
....oUTTTTTRRRo....
....oUUUUTTTTRo....
...oQQQQQQQQQQQo...
...oUTTTRTTTRRRo...
...oUTTRUTTTTRQo...
..oUTTTRUTTTRRRQo..
..oUTTRUTTTTTRRQo..
..oUTTRUTTTTRTRQo..
.oUTTTRUTTTTRTRRQo.
.oUTTRUTTTTRTTRRQo.
.oUUUUUUUUUUTTTRRo.
..ooooooooooooooo..
""")
_DRESS_E = (16, 37, """
...oooooo.........
...oUUTTTTo.......
...oUTTTTTUo......
...oUTTTTTTUo.....
...oUTTTTTTUoooo..
...oUTTTTTTUUTRo..
....oUTTTTTRRRo...
....oUTTTTTTRRo...
....oUUUUTTTTRo...
...oQQQQQQQQQQQo..
...oUTTTRTTTTRRo..
...oUTTRUTTTTRRo..
..oUTTTRUTTTRTRRo.
..oUTTRUTTTTRTRQo.
.oUTTTRUTTTTRTRQo.
.oUTTRUTTTTTRTRRQo
oUTTTRUTTTTTRTRRQo
oUUUUUUUUUUUTTTRRo
.oooooooooooooooo.
""")
_DRESS_N = (15, 37, """
...oooo.....oooo...
..oUTTToooooTRRRRo.
..oUTTTTTTTTRRRRRo.
...oUTTTTTTTRRRo...
...oUTTTTTTTRRRo...
...oUTTTTTTRRRRo...
....oUTTTTTTRRo....
....oUTTTTTRRRo....
....oUUUUTTTTRo....
...oQQQQQQQQQQQo...
...oUTTTRTTTRRRo...
...oUTTRUTTTTRQo...
..oUTTTRUTTTRRRQo..
..oUTTRUTTTTTRRQo..
..oUTTRUTTTTRTRQo..
.oUTTTRUTTTTRTRRQo.
.oUTTRUTTTTRTTRRQo.
.oUUUUUUUUUUTTTRRo.
..ooooooooooooooo..
""")
_DRESS_W = (14, 37, """
...........oooooo...
.........oTTTTRRo...
........oUTTTTTRo...
.......oUTTTTTTRo...
....ooooUTTTTTTRo...
....oUUTTTTTTTTRo...
.....oUTTTTTTTRo....
.....oUTTTTTTTRo....
.....oUUUUTTTTRo....
....oQQQQQQQQQQQo...
....oUTTTRTTTTRRo...
....oUTTRUTTTTRRo...
...oUTTTRUTTTRTRo...
...oUTTRUTTTTRTRQo..
...oUTTRUTTTTTRTRQo.
..oUTTTRUTTTTRTRRQo.
.oUTTTRUTTTTTRTRRQo.
.oUUUUUUUUUUUTTTRRo.
..oooooooooooooooo..
""")
_DRESS_FRONT_S = [(12, 37, """
...oooo
..oUUTT
.oUUTTR
oUUTTRo
oUUUURo
oooooo.
"""), (29, 38, """
.TRRRo
TRRRQo
oRRRQo
oTTTRo
oooooo
""")]
_DRESS_FRONT_E = [(20, 37, """
..oooo.
.oUUTTo
oUUTTTo
oUTTTRo
oUUUURo
oooooo.
""")]
_DRESS_FRONT_N = [(13, 37, """
..ooo.
.oUUTo
oUUTTo
oUTTTo
oUUUTo
ooooo.
"""), (29, 37, """
..oooo..
.TRRRQo.
.RRRRQo.
.oRRRQQo
..oTTTRo
...ooooo
""")]
_DRESS_FRONT_W = [(22, 37, """
.oooo..
oUUTTo.
oUTTTRo
oUTTTRo
.oUUUTo
.oooooo
""")]

# THE SKIRT: a knee skirt, worn here with her blouse and boots: a lit waistband (rows 46-47, under her blouse at rest), the
# skirt flaring from the waist about 1 px a row each side to the hem (front on 21 px across, past the hips by 4-5 px), three
# folds (a lit ridge down the middle and two shade valleys fanning out), the hem notched a row at each valley, a lit hem
# band, its outline on row 54 at the knee. Side on, the same cone (the flare a px further at the back).
_SKIRT_S = (13, 46, """
.....ooooooooooooo.....
.....oNNNNMMMMMMHo.....
.....oNMHMNNMHMMGo.....
....oNMMHMNNMMHMHGo....
...oNMMHMMNNMMMHMHGo...
..oNMMHMMMNNMMMHMMHGo..
.oNMMHMMMMNNMMMMHMMHGo.
.oNNNNoNNNNNNNNNoNNHGo.
..oooo.ooooooooo.oooo..
""")
_SKIRT_E = (13, 46, """
......ooooooooooooo....
......oNNNNMMMMMMHo....
......oNMMHMNMMMHGo....
.....oNMMHMMNMMMHGGo...
....oNMMHMMMNMMMMHGo...
...oNMMHMMMMNMMMMHHGo..
..oNMMHMMMMMNMMMMMHHGo.
..oNNNoNNNNNNNNNNoNHGo.
...ooo.oooooooooo.oooo.
""")
_SKIRT_N = (13, 46, """
.....ooooooooooooo.....
.....oNNNNMMMMMMHo.....
.....oNMHMNNMHMMGo.....
....oNMMHMNNMMHMHGo....
...oNMMHMMNNMMMHMHGo...
..oNMMHMMMNNMMMHMMHGo..
.oNMMHMMMMNNMMMMHMMHGo.
.oNNNNoNNNNNNNNNoNNHGo.
..oooo.ooooooooo.oooo..
""")
_SKIRT_W = (12, 46, """
......ooooooooooooo....
......oNNNNMMMMMMHo....
......oNMMHMNMMMHGo....
.....oNMMHMMNMMMHGGo...
....oNMMHMMMNMMMMHGo...
...oNMMHMMMMNMMMMHHGo..
..oNMMHMMMMMNMMMMMHHGo.
..oNNNoNNNNNNNNNNoNHGo.
...ooo.oooooooooo.oooo.
""")

# THE NIGHTGOWN: long and loose to mid-calf: the shoulders as the dress's, a round neck bound in cream, loose short
# sleeves (ITEM_FRONT) flaring to a lit band, the body falling straight from the armpits (no waist) and flaring from the
# hips, two long gathers (shade valleys with lit ridges), a seam line (the shade step) and a cream ruffle at the hem,
# its outline on row 56; the ankles and feet under it.
_NIGHTGOWN_S = (14, 37, """
..oooooo.....oooooo..
.oUUTTTo.....oTTRRQo.
.oUTTTTUo...oUTRRRQo.
...oUTTTUoooUTTRRo...
...oUTTTTUTUTTRRRo...
...oUTTRTTTTRTTRRo...
...oUTTRTTTTRTTRRo...
...oUTTRTTTTRTTRQo...
...oUTRTTTTTRTTRQo...
...oUTRTTTTTTRTRQo...
...oUTRTTTTTTRTRRQo..
..oUTTRTTTTTTRTTRQo..
..oUTRTTTTTTTRTTRQo..
..oUTRTTTTTTTTRTRRQo.
.oUTTRTTTTTTTTRTTRQo.
.oUTRTTTTTTTTTRTTRQo.
.oUTRTTTTTTTTTTRTRRQo
.oRRRRRRRRRRRRRRRRRQo
oUUUUUUUUUUUUUTTTTRRo
.ooooooooooooooooooo.
""")
_NIGHTGOWN_E = (15, 37, """
....oooooo.........
....oUUTTTTo.......
....oUTTTTTUo......
....oUTTTTTTUo.....
....oUTTTTTTUoooo..
....oUTTTTTTUUTRo..
....oUTTRTTTTTRRo..
....oUTTRTTTTTRRo..
....oUTTRTTTTTRQo..
....oUTRTTTTTTRQo..
...oUTTRTTTTTRTRQo.
...oUTRTTTTTTRTRQo.
...oUTRTTTTTTRTRQo.
..oUTTRTTTTTTRTRRQo
..oUTRTTTTTTTRTRRQo
.oUTTRTTTTTTTRTRRQo
.oUTRTTTTTTTTRTRRQo
.oRRRRRRRRRRRRRRRQo
oUUUUUUUUUUUUTTTRRo
.ooooooooooooooooo.
""")
_NIGHTGOWN_N = (14, 37, """
....oooo.....oooo....
...oUTTToooooTRRRRo..
...oUTTTTTTTTRRRRRo..
....oUTTRTTTTRRRo....
....oUTTRTTTTRRRo....
....oUTTRTTTTRRRo....
....oUTTRTTTRTRRo....
....oUTTRTTTRTRRo....
....oUTRTTTTRTRQo....
....oUTRTTTTTRTRQo...
...oUTRTTTTTTRTRQo...
...oUTTRTTTTTRTTRQo..
..oUTTRTTTTTTRTTRQo..
..oUTRTTTTTTTTRTRQo..
..oUTRTTTTTTTTRTRRQo.
.oUTTRTTTTTTTTRTRRQo.
.oUTRTTTTTTTTTTRTRRQo
.oRRRRRRRRRRRRRRRRRQo
oUUUUUUUUUUUUUTTTTRRo
.ooooooooooooooooooo.
""")
_NIGHTGOWN_W = (13, 37, """
............oooooo..
..........oTTTTRRo..
.........oUTTTTTRo..
........oUTTTTTTRo..
.....ooooUTTTTTTRo..
.....oUTTTTTTTTRRo..
.....oUTTRTTTTTRRo..
.....oUTTRTTTTTRRo..
.....oUTTRTTTTTRQo..
.....oUTRTTTTTTRQo..
....oUTTRTTTTTRTRQo.
....oUTRTTTTTTRTRQo.
....oUTRTTTTTTRTRQo.
...oUTTRTTTTTTRTRRQo
...oUTRTTTTTTTRTRRQo
..oUTTRTTTTTTTRTRRQo
..oUTRTTTTTTTTRTRRQo
..oRRRRRRRRRRRRRRRQo
.oUUUUUUUUUUUUTTTRRo
..ooooooooooooooooo.
""")
_NIGHTGOWN_FRONT_S = [(11, 37, """
....oooo
...oUUTT
..oUUTTR
.oUTTTRo
oUUUUURo
ooooooo.
"""), (29, 38, """
.TRRRo.
TRRRQo.
oRRRQQo
oTTTTRo
ooooooo
""")]
_NIGHTGOWN_FRONT_E = [(19, 37, """
...oooo.
..oUUTTo
.oUUTTTo
oUTTTTRo
oUUUUURo
ooooooo.
""")]
_NIGHTGOWN_FRONT_N = [(12, 37, """
...ooo.
..oUUTo
.oUUTTo
oUTTTTo
oUUUUTo
oooooo.
"""), (29, 37, """
..oooo...
.TRRRQo..
.RRRRQQo.
.oRRRRQQo
..oTTTTRo
..ooooooo
""")]
_NIGHTGOWN_FRONT_W = [(22, 37, """
.oooo...
oUUTTo..
oUTTTRo.
oUTTTRRo
.oUUUTTo
.ooooooo
""")]

ITEMS['dress'] = {'S': _DRESS_S, 'E': _DRESS_E, 'N': _DRESS_N, 'W': _DRESS_W}
ITEMS['skirt'] = {'S': _SKIRT_S, 'E': _SKIRT_E, 'N': _SKIRT_N, 'W': _SKIRT_W}
ITEMS['nightgown'] = {'S': _NIGHTGOWN_S, 'E': _NIGHTGOWN_E, 'N': _NIGHTGOWN_N, 'W': _NIGHTGOWN_W}
# the parts of an item painted over her front arms (sleeves), per facing: [(x0, y0, rows)]
ITEM_FRONT = {
    'dress': {'S': _DRESS_FRONT_S, 'E': _DRESS_FRONT_E, 'N': _DRESS_FRONT_N, 'W': _DRESS_FRONT_W},
    'nightgown': {'S': _NIGHTGOWN_FRONT_S, 'E': _NIGHTGOWN_FRONT_E, 'N': _NIGHTGOWN_FRONT_N, 'W': _NIGHTGOWN_FRONT_W},
}


# ======================================================================================================================
# ROUND 4: THE DRESS AND THE NIGHTGOWN REDRAWN on both critics' round 3 findings (the skirt passed and is locked). Round 3's
# drawings stay as 'dress_r3' and 'nightgown_r3' (the critic's context; GAME_ID names them the dress and the nightgown).
ITEMS['dress_r3'], ITEMS['nightgown_r3'] = ITEMS['dress'], ITEMS['nightgown']
ITEM_FRONT['dress_r3'], ITEM_FRONT['nightgown_r3'] = ITEM_FRONT['dress'], ITEM_FRONT['nightgown']
ITEM_PAL['dress_r3'], ITEM_PAL['nightgown_r3'] = ITEM_PAL['dress'], ITEM_PAL['nightgown']
ITEM_SLOT['dress_r3'], ITEM_SLOT['nightgown_r3'] = ITEM_SLOT['dress'], ITEM_SLOT['nightgown']
GAME_ID['dress_r3'], GAME_ID['nightgown_r3'] = 'dress', 'nightgown'
ONE_PIECE = ONE_PIECE | {'dress_r3', 'nightgown_r3'}

# Each now carries a TRIM, a second ramp in its own slot ('top2', as her blouse's cream is), so the game recolours the cloth
# and the trim apart: l m n q (deep, shadow, base, light).
ITEM_PAL['dress'] = {'Q': '#463f5e', 'R': '#536c93', 'T': '#6593b4', 'U': '#89b6c4',
                     'l': '#5e5670', 'm': '#9890a6', 'n': '#cbc0b4', 'q': '#ede4d0'}
ITEM_SLOT['dress'] = ('top', 'pl_top_dress', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4}),
                                              'top2': ('top2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})})

_DRESS4_S = (12, 37, """
....oooooo.....oooooo...
...oUUqqqo.....onnnRQo..
...oUUqqqno...onnnmRQo..
.....oUqqnnooonnnmRo....
.....oUUTRRTTTQQQRRo....
......oUUTTTTTRRRQo.....
.......oUUTTTTRRQo......
.......oUTTTTRRRQo......
.......oqqqqqnnnmo......
......onnnnnnnmmmlo.....
.......oTTURRRTQQQo.....
......oUUURTTTTUQRQo....
......oUURRTTTTUQQRo....
.....oUUUUTTTTTTUQRQo...
.....oUURRTTTTTTUQQRo...
....oUTTRTTTTTTTTTQQRo..
....oQUUUUUUUTTTTTRRQo..
....oQQQQQQQQQQQQQQQo...
.....ooooooooooooooo....
""")
_DRESS4_FRONT_S = [(12, 37, """
...oooo
..oUUUU
.oUUUTo
oUUTTo.
oUUUTo.
ooooo..
"""), (29, 38, """
.RRRQo
TRRRQo
oRRRQo
oTTTRo
oooooo
""")]
_DRESS4_E = (16, 37, """
...oooooo...........
...oUUUTTTqqno......
...oUUTTTTUqnnmmo...
...oUTTTTTTTnmmRo...
...oUTTTTTTTRQRo....
...oUTTTTTTRRRQo....
....oUTTTTRRRQo.....
.ooooUTTTTRRRQo.....
oqnmmqqqqqnnnmo.....
ommnnnnnnnnnmmlo....
.oomTTURTTTRQQQo....
..omUURTTTTUQRQo....
..olURRTTTTUQQRQo...
..oUUUUTTTTTUQRQo...
.oUURRTTTTTTUQQRQo..
.oUTTRTTTTTTTTQQRo..
oQUUUUUUUTTTTTRRQo..
oQQQQQQQQQQQQQQQo...
.ooooooooooooooo....
""")
_DRESS4_N = (12, 37, """
...oooooo.......oooooo..
...oUUUqqqooooonnmRRQo..
...oUUUqqqqqnnnnmmRRQo..
...oUUUTTRRRRRRQQQRRQo..
......oUUUTTTTTRRQo.....
......oUUTTTTTRRRQo.....
.......oUUTTTTRRQo......
.......oUqqTTTnnQo......
.......oqqnmlmnnmo......
......onnnmmlmmmmlo.....
......oTTURnQmQQQo......
.....oUUUTnRTTmQRQo.....
.....oUURnRTTTUmQRo.....
....oUUUUTTTTTTUQRQo....
....oUURRTTTTTTUQQRo....
...oUTTRTTTTTTTTTQQRo...
...oQUUUUUUUTTTTTRRQo...
...oQQQQQQQQQQQQQQQo....
....ooooooooooooooo.....
""")
_DRESS4_W = (12, 37, """
.............oooooo.....
........oqqUTTTRRQo.....
.....oqqqnnUTTTRRQo.....
.....oqqnUUTTTTRRQo.....
......oUUTRTTTTRRQo.....
......oUUUTTTTRRRQo.....
.......oUUTTTTTRRQo.....
.......oUTTTTTTRRQo.....
.......oqqqqnnnnmmooo...
......onnnnnnnmmmmmqno..
......oTTURTTTRQQQnmmo..
......oUUURTTTTUQRmoo...
.....oUURRTTTTUQQRlo....
.....oUUUUTTTTTUQRQo....
....oUURRTTTTTTUQQRQo...
....oUTTRTTTTTTTTQQRo...
....oQUUUUUUUTTTTTRRQo..
.....oQQQQQQQQQQQQQQQo..
......ooooooooooooooo...
""")
_DRESS4_FRONT_W = [(22, 37, """
.oooo..
oUUUTo.
oUUTTRo
oTTTRRo
.oUUUTo
.oooooo
""")]
_DRESS4_FRONT_E = [(20, 37, """
..oooo.
.oUUUTo
oUUTTTo
oTTTRRo
oUUUUTo
oooooo.
""")]
ITEMS['dress'] = {'S': _DRESS4_S, 'E': _DRESS4_E, 'N': _DRESS4_N, 'W': _DRESS4_W}
ITEM_FRONT['dress'] = {'S': _DRESS4_FRONT_S, 'E': _DRESS4_FRONT_E, 'N': _DRESS_FRONT_N, 'W': _DRESS4_FRONT_W}

ITEM_PAL['nightgown'] = {'Q': '#4a4256', 'R': '#6a6078', 'T': '#8c7c90', 'U': '#b39aa3',
                         'l': '#6e6276', 'm': '#a0919a', 'n': '#cdbda6', 'q': '#ece0c8'}
ITEM_SLOT['nightgown'] = ('top', 'pl_top_nightgown', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4}),
                                                      'top2': ('top2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})})
_NIGHTGOWN4_S = (12, 37, """
....oooooo.....oooooo...
...oUUUUqo.....onRRRQo..
...oUUUUUqo...onTRRRQo..
.....oUUUUqooonTTRRo....
.....oUUUTTqmnTTRRRo....
.....oUUTTTnTmTTRRQo....
.....oUUURTTTTTTQRRo....
.....oUURUTTTTTTQRRo....
.....oURUUTTTTTTQRQo....
.....oRUUUTTTTTTQRQo....
.....oRRRUUTTTTTTQRo....
.....oUUURUTTRTTTQRo....
.....oUUURRUTRTTTQRo....
.....oUUUURRURTTTQRo....
.....oUUUUTRTRUTTTQo....
....oUUUUTTRTRUUTTQRo...
....oUUUTTTTRRTUTTTQo...
...oUUUTTTTTRTTTTTTQRo..
...oTTTRRRRRQRRRRRQQQo..
..oqqqqqqqnnnnnnnnmmmlo.
..ooqnoqnoqnonmonmomloo.
...ooooooooooooooooooo..
""")
_NIGHTGOWN4_FRONT_S = [(12, 37, """
...oooo
..oUUUT
.oUUTTT
.oqqqno
..oooo.
"""), (29, 38, """
.RRRQo
TRRRQo
onnnmo
.oooo.
""")]
_NIGHTGOWN4_E = (12, 37, """
.......oooooo...........
.......oUUUTTTTqo.......
.......oUUTTTTTTqo......
.......oUTTTTTTTTqo.....
.......oUTTTTTTTRRqo....
.......oUTTTTTTRRRQo....
.......oUUTTTTTTRQRo....
.......oUUTTTTTTRQRo....
.......oUTTTTTTTRQRo....
.......oUTTTTTTTTQRo....
.......oUUTTTTTTTQRo....
.......oUUTTTTTRTTQo....
.......oUUTTTTURTTQo....
......oUUURTTTTURTTQo...
......oUURRTTTTTRTTQo...
......oUUURTTTTTURTQo...
.....oUUUURTTTTTUURQo...
.....oUUUTRTTTTTTURQo...
.....oTTTRRRRRRRRRQQo...
....oqqqqqqnnnnnnmmmlo..
....ooqnoqnonmonmomloo..
.....oooooooooooooooo...
""")
_NIGHTGOWN4_FRONT_E = [(20, 37, """
..oooo.
.oUUUTo
oUUTTTo
oqqqnno
.ooooo.
""")]
_NIGHTGOWN4_N = (12, 37, """
...oooooo.......oooooo..
...oUUUUUqooooonTRRRQo..
...oUUUUUTqqnnnTRRRRQo..
...oUUUUTTTTTTRRRRRQQo..
.....oUUUUTTTTTRRRQo....
.....oUUUTTTTTRRRRQo....
.....oUURUTTTRRRRRQo....
.....oUURUTTRRRRRRQo....
.....oUURUTTRRRRRRQo....
.....oUURUTTTRRRRRQo....
.....oUURUTTTTURRRQo....
.....oUURUTTTURRRRQo....
.....oUURUTTURRRRRQo....
.....oUURUTURRRRRRQo....
.....oUURUURRRRRRRQo....
....oUUURURTTRRRRRRQo...
....oUUURRTTTTRRRRRQo...
...oUUUURTRTTTTTRRRRQo..
...oTTTRRRRRRRRRRRQQQo..
..oqqqqqqqnnnnnnnnmmmlo.
..ooqnoqnoqnonmonmomloo.
...ooooooooooooooooooo..
""")
_NIGHTGOWN4_W = (12, 37, """
.............oooooo.....
.........oqUUTTRRQo.....
........oqUUTTTRRQo.....
.......oqUUUTTTRRQo.....
......oqUUUTTTTRRQo.....
......oUUUUTTTTRRQo.....
......oURUTTTTTRRQo.....
......oURUTTTTTRRQo.....
......oURUTTTTTRRQo.....
......oURUTTTTTRRQo.....
......oURUTTTTTTRQo.....
......oURUUTTTTTRQo.....
......oURURTTTTTRQo.....
.....oUURURTTTTTTRQo....
.....oUURRUTTTTTTRQo....
.....oUUURTTTTTTTRQo....
....oUUUURTTTTTTTTRQo...
....oUUUTRTTTTTTTTRQo...
....oTTTRRRRRRRRRRQQo...
...oqqqqqqnnnnnnnmmmlo..
...ooqnoqnonnonmomlooo..
....ooooooooooooooooo...
""")
_NIGHTGOWN4_FRONT_N = [(13, 37, """
..ooo.
.oUUTo
oUUTTo
oqqqno
.oooo.
"""), (29, 37, """
..oooo..
.TRRRQo.
.RRRRQo.
.onnnmmo
..ooooo.
""")]
_NIGHTGOWN4_FRONT_W = [(22, 37, """
.oooo..
oUUUTo.
oUUTTRo
oqqqnno
.ooooo.
""")]
ITEMS['nightgown'] = {'S': _NIGHTGOWN4_S, 'E': _NIGHTGOWN4_E, 'N': _NIGHTGOWN4_N, 'W': _NIGHTGOWN4_W}
ITEM_FRONT['nightgown'] = {'S': _NIGHTGOWN4_FRONT_S, 'E': _NIGHTGOWN4_FRONT_E, 'N': _NIGHTGOWN4_FRONT_N,
                           'W': _NIGHTGOWN4_FRONT_W}

# ======================================================================================================================
# LOCK POLISH, round 4 (optional; judged against the lock, kept only if the critic calls it better): SKIRT_P, the locked
# skirt's variant on both critics' round 3 notes, the same slot, letters and first picks. The lock (clothes_skirt_r3) never
# changes.
#   - the hem rounded: the band raised a row at the sides (on the widest row, 52), the middle's band a row lower (53), each
#     corner inset a pixel (row 53 in by one, the bottom outline in by two), so the middle hangs lowest (a lampshade's square
#     corners in both critiques); the notched hem (ragged at 4x) gone, the two valleys meeting the band as a shade pixel;
#   - a shade row under her bodice's hem (row 48, the skirt's top row with her blouse at rest): the value step from her violet
#     bodice in grey (the critics: in grey the skirt sat at the bodice's value, only the waistband between them);
#   - from behind, the centre ridge no longer one even stripe (a seam): 1 px at the top, broken a row, 2 px lower down and
#     drifting a px to the right with the pull of the hand on her hip.
_SKIRT_P_S = (13, 46, """
.....ooooooooooooo.....
.....oNNNNMMMMMMHo.....
.....oHHGHMMHGHHGo.....
....oNMMHMNNMMHMHGo....
...oNMMHMMNNMMMHMHGo...
..oNMMHMMMNNMMMHMMHGo..
.oNNMHMMMMNNMMMMHMMHGo.
..oGNHNNNNNNNNNNHNHGo..
...ooooooooooooooooo...
""")
_SKIRT_P_N = (13, 46, """
.....ooooooooooooo.....
.....oNNNNMMMMMMHo.....
.....oHHGHNHHGHHGo.....
....oNMMHMMNMMHMHGo....
...oNMMHMMMMMMMHMHGo...
..oNMMHMMMMNNMMHMMHGo..
.oNNMHMMMMMMNNMMHMMHGo.
..oGNHNNNNNNNNNNHNHGo..
...ooooooooooooooooo...
""")
_SKIRT_P_E = (13, 46, """
......ooooooooooooo....
......oNNNNMMMMMMHo....
......oHHGHHMHHHGGo....
.....oNMMHMMNMMMHGGo...
....oNMMHMMMNMMMMHGo...
...oNMMHMMMMNMMMMHHGo..
..oNNMHMMMMMNMMMMMHHGo.
...oGNHNNNNNNNNNNHHGo..
....oooooooooooooooo...
""")
_SKIRT_P_W = (12, 46, """
......ooooooooooooo....
......oNNNNMMMMMMHo....
......oHHGHHMHHHGGo....
.....oNMMHMMNMMMHGGo...
....oNMMHMMMNMMMMHGo...
...oNMMHMMMMNMMMMHHGo..
..oNNMHMMMMMNMMMMMHHGo.
...oGNHNNNNNNNNNNHHGo..
....oooooooooooooooo...
""")
ITEMS['skirt_p'] = {'S': _SKIRT_P_S, 'E': _SKIRT_P_E, 'N': _SKIRT_P_N, 'W': _SKIRT_P_W}
ITEM_PAL['skirt_p'], ITEM_SLOT['skirt_p'] = ITEM_PAL['skirt'], ITEM_SLOT['skirt']
GAME_ID['skirt_p'] = 'skirt'
POLISH = {'skirt': 'skirt_p'}


# ======================================================================================================================
# ROUND 5. Round 4's verdict: the DRESS passed and is locked at round 4 (locked/clothes_dress_r4); the NIGHTGOWN reads as a
# nightgown in both critiques (no waist, the ruffle, the length) but sits a point under the best hidden dress, and is
# redrawn here. Round 4's gown stays as 'nightgown_r4' (the critic's context). The skirt polish was not adopted (POLISH
# closes; skirt_p stays as the record).
ITEMS['nightgown_r4'], ITEM_FRONT['nightgown_r4'] = ITEMS['nightgown'], ITEM_FRONT['nightgown']
ITEM_PAL['nightgown_r4'], ITEM_SLOT['nightgown_r4'] = ITEM_PAL['nightgown'], ITEM_SLOT['nightgown']
GAME_ID['nightgown_r4'] = 'nightgown'
ONE_PIECE = ONE_PIECE | {'nightgown_r4'}
POLISH = {}

# THE NIGHTGOWN, round 5, on both critics' round 4 fixes (the silhouette, the length, the neck binding and the ruffle kept):
#   - the cloth in three big planes lit from the top left: a lit band down the left (her right side), the mid step through
#     the middle, the shade massed in the right third with the deep at its far edge, a shade row over the ruffle;
#   - facing S the crossing 1 px creases gone: ONE fold from the hand on her hip, a 2 px lit ridge tapering to 1 px with its
#     2 px shade valley on its right tapering beside it, fanning down toward the hem; the hanging side (her left) plain;
#   - from behind no diagonal split: the shade is a plane down the right third that follows the body (in under the
#     shoulder blade, straight past the waist, out over the hip to the hem), the shoulder blades lit, one fold from the
#     hand on her hip into it;
#   - the PUFF SLEEVES bulge the outline (2 px out at their widest, gathered at the shoulder and into the band), lit on
#     top, shaded underneath, the trim band at the sleeve's lower edge round the arm, not on the shoulder;
#   - the bow at the neck (invisible at 1x) gone: the binding runs round the whole neckline.
_NIGHTGOWN5_S = (12, 37, """
....oooooo.....oooooo...
...oUUUUqo.....onRRRQo..
...oUUUUUqo...onTRRRQo..
.....oUUUUqooonTTRRo....
.....oUUUUTqnnTTRRRo....
.....oUUUTTTTTTRRRQo....
.....oUUUTTTTTTRRRQo....
.....oUUTTTTTTTRRRQo....
.....oUUTTTTTTTRRRQo....
.....oUUTTTTTTTRRRQo....
.....oUUUURRTTTRRRQo....
.....oUUUURRTTTRRRQo....
.....oUUTUURRTTRRRQo....
.....oUUTTURTTTRRRQo....
.....oUUUTURTTTRRRQo....
....oUUUTTTURTTRRRRQo...
....oUUUTTTTRTTRRRRQo...
...oUUUTTTTTTTRRRRRRQo..
...oTTTRRRRRRRRRRRQQQo..
..oqqqqqqqnnnnnnnnmmmlo.
..ooqnoqnoqnonmonmomloo.
...ooooooooooooooooooo..
""")
_NIGHTGOWN5_FRONT_S = [(12, 37, """
...oooo.
.ooUUUTo
oUUUUTTo
oUUTTTRo
.oqqnno.
.ooooo..
"""), (28, 37, """
..oooo...
.oTRRQo..
.oTRRRQo.
.oRRRRQo.
..onnmmo.
...oooo..
""")]
_NIGHTGOWN5_N = (12, 37, """
...oooooo.......oooooo..
...oUUUUUqooooonTRRRQo..
...oUUUUUTqqnnnTRRRRQo..
...oUUUUUUTTTTTTRRRRQo..
.....oUUUUUTTTTRRRQo....
.....oUUUUUTTTTRRRQo....
.....oUUUUTTTTTRRRQo....
.....oUUUTTTTTRRRRQo....
.....oUUTTTTTRRRRRQo....
.....oUUTTTTTRRRRRQo....
.....oUUTTTTTRRRRRQo....
.....oUUUTTTTTTQQRQo....
.....oUUUTTTTTQQRRQo....
.....oUUUTTTTRQRRRQo....
.....oUUTTTTRQRRRRQo....
....oUUUTTTTRRRRRRRQo...
....oUUUTTTTRRRRRRRQo...
...oUUUTTTTRRRRRRRRRQo..
...oTTTRRRRRRRRRRRQQQo..
..oqqqqqqqnnnnnnnnmmmlo.
..ooqnoqnoqnonmonmomloo.
...ooooooooooooooooooo..
""")
_NIGHTGOWN5_E = (12, 37, """
.......oooooo...........
.......oUUUTTTTqo.......
.......oUUTTTTTTqo......
.......oUTTTTTTTTqo.....
.......oUTTTTRRRRRqo....
.......oUTTTRRRRRRQo....
.......oUUTRRRRRRRQo....
.......oUUTRRRRRRRQo....
.......oUUTRRRRRRRQo....
.......oUUTTTTRRRRQo....
.......oUUTTTTTRRRQo....
.......oUUTTTTTRRRQo....
.......oUUTUURRTRRQo....
......oUUTUURRTTRRRQo...
......oUUTURTTTTRRRQo...
......oUUTTRTTTTRRRQo...
.....oUUUTTTTTTRRRRQo...
.....oUUUTTTTTTRRRRQo...
.....oTTTRRRRRRRRRQQo...
....oqqqqqqnnnnnnmmmlo..
....ooqnoqnonmonmomloo..
.....oooooooooooooooo...
""")
_NIGHTGOWN5_W = (12, 37, """
.............oooooo.....
.........oqUUTTRRQo.....
........oqUUTTTRRQo.....
.......oqUUUTTTRRQo.....
......oqUUUTTTTRRQo.....
......oUUUUTTTTRRQo.....
......oUUUTTTTTRRQo.....
......oUUUTTTTTRRQo.....
......oUUUTTTTTRRQo.....
......oUUUTTTTTRRQo.....
......oUUUTTTTTRRQo.....
......oUUUTTTTTRRQo.....
......oUUTTUURTRRQo.....
.....oUUUTTURTTRRRQo....
.....oUUTTURTTTRRRQo....
.....oUUUTTRTTTRRRQo....
....oUUUTTTTTTTRRRRQo...
....oUUUTTTTTTTRRRRQo...
....oTTTRRRRRRRRRRQQo...
...oqqqqqqnnnnnnnmmmlo..
...ooqnoqnonnonmomlooo..
....ooooooooooooooooo...
""")
_NIGHTGOWN5_FRONT_E = [(18, 37, """
...ooooo.
..oUUUUTo
.oUUUTTRo
.oUUTTRRo
.oqqqnmo.
..ooooo..
""")]
_NIGHTGOWN5_FRONT_W = [(21, 37, """
..ooooo..
.oUUUTo..
oUUUTTRo.
.oUTTRRo.
..oqqqnmo
...ooooo.
""")]
ITEMS['nightgown'] = {'S': _NIGHTGOWN5_S, 'E': _NIGHTGOWN5_E, 'N': _NIGHTGOWN5_N, 'W': _NIGHTGOWN5_W}
_NIGHTGOWN5_FRONT_N = [(12, 37, """
...ooo..
..oUUTo.
.oUUUTTo
oUUTTTRo
.oqqnnmo
..ooooo.
"""), (28, 37, """
...oooo...
.oTRRRQo..
.oTRRRRQo.
.oRRRRRQQo
..onnnmmo.
...ooooo..
""")]
ITEM_FRONT['nightgown'] = {'S': _NIGHTGOWN5_FRONT_S, 'E': _NIGHTGOWN5_FRONT_E, 'N': _NIGHTGOWN5_FRONT_N,
                           'W': _NIGHTGOWN5_FRONT_W}


# THE TEE (round 5, new): a plain short-sleeved crew-neck tee, worn with her trousers and boots. Told apart by its outline:
# SHORT SLEEVES standing a pixel off the arm and ending at the middle of the upper arm in a hem band a step darker (a tube,
# not a puff and not a cap), a CREW NECK at the base of the neck (a dark neckline with a lit rib row under it; from behind
# the back neckline straight across the nape), a straight body from the armpit to the hip (no waist), a hem band a step
# down over its outline on row 48, over her trousers' waistband. Planes lit from the top left: the lit step down her right
# side, the mid through the middle, the shade massed in the right third with the deep at its edge; facing S the bust's
# underside a shade row and ONE pull fold from the hand on her hip up toward the bust (a 2 px lit ridge tapering to 1 px
# with its 2 px valley beside it); from behind and side on the planes and the hem band only (a quiet back).
_TEE_S = (15, 37, """
..ooooo.....oooo..
.oUUUUo.....oTRRo.
oUUUUTUoooooUTRRo.
.oUUTTTUUUUUTTRRo.
..oUUUTTTTTTTRRQo.
...oUTTTTTRRRRQo..
...oTTTTUTTTRRQo..
...oTTTURTTTRRQo..
...oTTUURRTTRRQo..
...oTUURRTTTRRQo..
...oTTTTRRRRRRQo..
...ooooooooooooo..
""")
_TEE_FRONT_S = [(10, 37, """
.....oooo
....oUUUU
...oUUUTT
..oUTTTRo
.oTTRRRo.
.oooooo..
"""), (28, 38, """
..TRRQo..
.TRRRQQo.
.oRRRRQo.
.oRQQQQo.
..ooooo..
""")]
_TEE_E = (17, 37, """
..ooooooo........
..oUUUUTToooooooo
..oUUUTTTUUUUTTo.
..oUUTTTTTTTTRRo.
..oUUTTTTTTTRRQo.
..oUUTTTTTRRRRo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oTTTTRRRRRRQo..
..ooooooooooooo..
""")
_TEE_FRONT_E = [(18, 37, """
...ooooo.
...oUUUTo
..oUUUTTo
.oUUTTRRo
.oTTRRQo.
.oooooo..
""")]
_TEE_N = (15, 37, """
..oooo.......oooo.
.oUUUUoooooooTRRo.
.oUUUUUUUUTTTRRQo.
.oUUUUTTTTTTRRRQo.
..oUUUUTTTTTRRRQo.
...oUUTTTTTRRRQo..
...oUTTTTTRRRRQo..
...oTTTTTTRRRRQo..
...oTTTTTTRRRRQo..
...oTTTTTTTRRRQo..
...oTTTRRRRRRRQo..
...ooooooooooooo..
""")
_TEE_FRONT_N = [(29, 37, """
..oooo...
.oTRRQo..
.oRRRRQo.
.oRRRRQo.
..oRQQQQo
...oooooo
"""), (12, 37, """
...ooo..
..oUUTo.
.oUUUTTo
.oUUTTRo
.oTTRRRo
..ooooo.
""")]
_TEE_W = (15, 37, """
.........ooooooo.
..oooooooTUUUTRo.
..oUUUUTTTTTTTRo.
..oUUTTTTTTTTRRo.
..oUUTTTTTTTRRQo.
...oRRRTTTTTRRQo.
...oUUTTTTTRRRQo.
...oUUTTTTTRRRQo.
...oUUTTTTTRRRQo.
...oUUTTTTTRRRQo.
...oTTTTRRRRRRQo.
...ooooooooooooo.
""")
_TEE_FRONT_W = [(21, 37, """
..ooooo..
.oUUUTo..
.oUUTTTo.
.oUTTTRo.
..oTTTRRo
...ooooo.
""")]
ITEMS['tee'] = {'S': _TEE_S, 'E': _TEE_E, 'N': _TEE_N, 'W': _TEE_W}
ITEM_FRONT['tee'] = {'S': _TEE_FRONT_S, 'E': _TEE_FRONT_E, 'N': _TEE_FRONT_N, 'W': _TEE_FRONT_W}
ITEM_SLOT['tee'] = ('top', 'pl_top_tee', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4})})
ITEM_PAL['tee'] = {'Q': '#2e4044', 'R': '#4d6644', 'T': '#6f8a48', 'U': '#a2ae60'}

# THE LONG TEE (round 5, new): a crew-neck tee with LONG SLEEVES to the wrist, worn with her trousers and boots. Told apart
# by its outline: the sleeves follow the whole arm a pixel off it to a narrow cuff a step darker at the wrist, the hand
# below it (her blouse's sleeves end at the elbow on the hanging arm; these reach the hand), one shade pixel at the
# elbow's bend; the body two rows LONGER than the tee's, its hem band on row 49 over her trousers' top; the tee's crew neck.
# Planes as the tee's; facing S its one fold runs from the hand on her hip DOWN into the hem band (the tee's runs up to
# the bust); from behind and side on the planes and the hem band only.
_LONGTEE_S = (15, 37, """
..ooooo.....oooo..
.oUUUUo.....oTRRo.
oUUUUTUoooooUTRRo.
.oUUTTTUUUUUTTRRo.
..oUUUTTTTTTTRRQo.
...oUTTTTTRRRRQo..
...oTTTTTTTTRRQo..
...oTTTTTTTTRRQo..
...oTTTTTTTTRRQo..
...oTTTTTTTRRRQo..
...oTUURRTTTRRQo..
...oTTUURTTTRRQo..
...oTTTTRRRRRRQo..
...ooooooooooooo..
""")
_LONGTEE_FRONT_S = [(10, 37, """
.....oooo
....oUUUT
...oUUUTT
..oUUTTRo
..oUTTRo.
.oUTTRo..
oUTTRo...
oTTRRo...
oRRRQo...
.o.......
"""), (29, 38, """
.TRRQo.
TRRRQQo
oRRRQQo
oRRRQo.
oRRQo..
.oRRQo.
.oRRQo.
.oRRQo.
.oRRQo.
..oRRQo
..oQQQo
""")]
_LONGTEE_E = (17, 37, """
..ooooooo........
..oUUUUTToooooooo
..oUUUTTTUUUUTTo.
..oUUTTTTTTTTRRo.
..oUUTTTTTTTRRQo.
..oUUTTTTTRRRRo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oUUTTTTRRRRQo..
..oTTTTRRRRRRQo..
..ooooooooooooo..
""")
_LONGTEE_FRONT_E = [(17, 37, """
....ooooo.
....oUUUTo
...oUUUTTo
...oUUTTRo
..oUUTTRo.
.oUUTTRo..
oUUTTRo...
oUTTRRo...
oRRRQo....
.o........
""")]
_LONGTEE_N = (15, 37, """
..oooo.......oooo.
.oUUUUoooooooTRRo.
.oUUUUUUUUTTTRRQo.
.oUUUUTTTTTTRRRQo.
..oUUUUTTTTTRRRQo.
...oUUTTTTTRRRQo..
...oUTTTTTRRRRQo..
...oTTTTTTRRRRQo..
...oTTTTTTRRRRQo..
...oTTTTTTTRRRQo..
...oTTTTTTTRRRQo..
...oTTTTTTRRRRQo..
...oTTTRRRRRRRQo..
...ooooooooooooo..
""")
_LONGTEE_FRONT_N = [(29, 37, """
..oooo...
oTRRRQo..
.oRRRRQo.
.oRRRRQo.
..oRRRRQo
...oRRRQo
...oRRRQo
...oRRQQo
....oQQQo
"""), (12, 37, """
...ooo.
..oUUTo
.oUUUTo
.oUUTTo
.oUUTRo
..oUTRo
.oUTRo.
.oUTRo.
.oTTRo.
.oTRRo.
oTTRo..
oRRQo..
""")]
_LONGTEE_W = (15, 37, """
.........ooooooo.
..oooooooTTTRRQo.
..oUUUUTTTTTRRQo.
..oUUTTTTTTTRRQo.
..oUUTTTTTTTRRQo.
...oRRRTTTTTRRQo.
...oUUTTTTTRRRQo.
...oUUTTTTTRRRQo.
...oUUTTTTTRRRQo.
...oUUTTTTTRRRQo.
...oUUTTTTTRRRQo.
...oUUTTTTRRRRQo.
...oTTTTRRRRRRQo.
...ooooooooooooo.
""")
_LONGTEE_FRONT_W = [(22, 37, """
.ooooo....
oUUUTo....
oUUTTRo...
oUTTTRo...
.oUTTRRo..
..oUTTRo..
...oUTTRo.
...oTTRRRo
....oRRQQo
........oo
""")]
ITEMS['longtee'] = {'S': _LONGTEE_S, 'E': _LONGTEE_E, 'N': _LONGTEE_N, 'W': _LONGTEE_W}
ITEM_FRONT['longtee'] = {'S': _LONGTEE_FRONT_S, 'E': _LONGTEE_FRONT_E, 'N': _LONGTEE_FRONT_N, 'W': _LONGTEE_FRONT_W}
ITEM_SLOT['longtee'] = ('top', 'pl_top_longtee', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4})})
ITEM_PAL['longtee'] = {'Q': '#4a4256', 'R': '#6e6472', 'T': '#a09888', 'U': '#c8bca4'}

# THE SHIRT (round 5, new): a collared button shirt worn loose over her trousers, with her boots. Told apart by its outline
# and its edges: a COLLAR (from the front two lit points lying on the chest either side of a small open V at the throat;
# from behind a lit band standing across the nape between two dark lines, over the tee's back neckline; side on the band
# behind the neck and a lit point on the chest's front); a PLACKET (a shade seam down the front with two lit button pixels
# beside it, at the front edge side on); SLEEVES ROLLED above the elbow (a lit roll band a pixel wider than the sleeve each
# side, over its shade row, the forearm bare below); a SHIRTTAIL hem, untucked: facing S and N the middle hangs two rows
# under the sides, side on the front and back tails hang under the side seam. Planes lit from the top left as the tee's; no
# folds (a crisp shirt: the collar, placket and tail name it).
_SHIRT_S = (15, 37, """
..ooooo.....oooo..
.oTTTUUo...oUTRRo.
oTTTTUUUo.oUUTRRo.
.oTTTTUUUoUTTRRRo.
..oTTTTTRTTTTRRQo.
...oTTTTTRTTRRQo..
...oTTTTTRUTRRQo..
...oTTTTTRTTRRQo..
...oTTTTTRTTRRQo..
...oTTTTTRUTRRQo..
...oTTTTTRTTRRQo..
...oTTTTTRTTRRRo..
....ooTTTRRRRoo...
......ooooooo.....
""")
_SHIRT_FRONT_S = [(10, 37, """
.....oooo
....oUUUT
...oUUUTT
..oUUTTRo
..oUTTRo.
.oUUUUUo.
oTTTRRo..
.ooooo...
"""), (29, 38, """
.TRRQo.
TRRRQQo
oRRRQQo
oRRRQo.
oRRQo..
.oRRQo.
oTTRRQo
oRRQQQo
.ooooo.
""")]
_SHIRT_E = (17, 36, """
.......oooo......
..oooooUUUTo.....
..oUUUUTooooooooo
..oUUUTTTTTTUUTo.
..oUUTTTTTTTTURo.
..oUUTTTTTTTRTQo.
..oUUTTTTTRRRTo..
..oUUTTTTTRRRUo..
..oUUTTTTTRRRTo..
..oUUTTTTTRRRTo..
..oUUTTTTTRRRUo..
..oUUTTTTTRRRTo..
..oUUTTTTRRRRTo..
..oTTooooooooRTo.
..ooo.......ooo..
""")
_SHIRT_FRONT_E = [(17, 37, """
....ooooo..
....oUUUTo.
...oUUUTTo.
...oUUTTRo.
..oUUTTRo..
.oUUUUUo...
oTTTRRo....
.ooooo.....
""")]
_SHIRT_N = (15, 36, """
......ooooooo.....
..ooooUUUUTTToooo.
.oUUUUoooooooTRRo.
.oUUUUUUUUTTTRRQo.
.oUUUUTTTTTTRRRQo.
..oUUUTTTTTTRRRQo.
...oUTTTTTTRRRQo..
...oTTTTTTTRRRQo..
...oTTTTTTRRRRQo..
...oTTTTTTRRRRQo..
...oTTTTTTTRRRQo..
...oTTTTTTTRRRQo..
...oTTTTTTRRRRQo..
....ooTTTRRRRoo...
......ooooooo.....
""")
_SHIRT_FRONT_N = [(29, 37, """
..oooo....
oTRRRQo...
.oRRRRQo..
.oRRRRQo..
..oRRRRQo.
..oTTRRQo.
...oRRQQo.
....ooooo.
"""), (12, 37, """
...ooo..
..oUUTo.
.oUUUTTo
.oUUTTRo
.oUTTRRo
..oUTRRo
.oUTRRo.
oUUUUUo.
oTTRRQo.
.ooooo..
""")]
_SHIRT_W = (15, 36, """
.......oooo......
......oTUUUooooo.
..ooooooooTTRRQo.
..oUUUTTTTTTRRQo.
..oRUTTTTTTTRRQo.
..oTRUUTTTTTRRQo.
...oTRUUTTTTRRQo.
...oURUUTTTTRRQo.
...oTRUUTTTTRRQo.
...oTRUUTTTTRRQo.
...oURUUTTTTRRQo.
...oTRUUTTTTRRQo.
...oTRUTTTTRRRQo.
...oTRoooooooRQo.
...ooo.......ooo.
""")
_SHIRT_FRONT_W = [(21, 37, """
..ooooo....
.oUUUTo....
.oUUTTRo...
.oUTTRRo...
..oUTTRRo..
...oUUUUUo.
....oTTRRQo
.....ooooo.
""")]
ITEMS['shirt'] = {'S': _SHIRT_S, 'E': _SHIRT_E, 'N': _SHIRT_N, 'W': _SHIRT_W}
ITEM_FRONT['shirt'] = {'S': _SHIRT_FRONT_S, 'E': _SHIRT_FRONT_E, 'N': _SHIRT_FRONT_N, 'W': _SHIRT_FRONT_W}
ITEM_SLOT['shirt'] = ('top', 'pl_top_shirt', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4})})
ITEM_PAL['shirt'] = {'Q': '#2e3650', 'R': '#4a5a7e', 'T': '#6a86a8', 'U': '#a6bcc4'}

# THE SWEATER (round 5, new): a baggy knit crew-neck sweater, worn with her trousers and boots. Told apart by its outline:
# a THICK CREW NECK, a 2-row rib (a lit row with rib ticks over a shaded ticked row) high round the base of the neck (from
# behind a rib roll with no outline of its own: a lit top row and a shaded ticked underside, as round 2's lock polish
# ruled); a BAGGY BODY a pixel wider than the tee's each side, BLOUSING over a RIBBED HEM pulled in a pixel each side (the
# body's last row its shaded underside, two short gathers above it), the rib two rows of vertical ticks lit on the left;
# BAGGY SLEEVES billowing a pixel or two off the arm and GATHERED into ribbed cuffs narrower than the billow (two rows on
# the hanging arm, one on the bent arm's short forearm). Knit is named only by the ribs (no texture on the body: a quiet
# front). Planes as the tee's.
_SWEATER_S = (14, 37, """
...ooooo.....oooo..
..oUUUUoooooooTRRo.
.oUUUUUTUTUTTRTRRo.
..oUUTTRTRTRRQRRQo.
...oUUTTTTTTTRRRQo.
...oUTTTTTTRRRRRQo.
...oTTTTTTTTRRRRQo.
...oTTTTTTTTRRRRQo.
...oTTTTTTTTRRRRQo.
...oTUTRUTTRTRRRQo.
...oTRRQRRRQRQQQQo.
....oUTUTUTTRTRQo..
....oTRTRTRRQRQRo..
....ooooooooooooo..
""")
_SWEATER_FRONT_S = [(9, 37, """
......oooo
....ooUUUT
...oUUUUTT
..oUUUTTRo
..oUUTTRRo
.oUUTTTRo.
oUUTTTRo..
oUTTTRRo..
.oRTRTo...
.oo.......
"""), (28, 38, """
..TRRQo..
.TRRRQQo.
.oRRRRQo.
.oRRRRQo.
.oRRRQo..
.oRRRRQo.
.oRRRRQQo
.oRRRRQQo
..oRRRQQo
...oRQRo.
...oQRQo.
""")]
_SWEATER_E = (16, 37, """
...ooooooUUTTooo..
...oUUUUTTRTRTRoo.
..oUUUTTTTTTTTRRo.
..oUUTTTTTTTTRRQo.
..oUUTTTTTTTRRRQo.
..oUUTTTTTTRRRRQo.
..oUUTTTTTTRRRRQo.
..oUUTTTTTTRRRRQo.
..oUUTTTTTTRRRRQo.
..oUUTRUTTRTRRRQo.
..oTRRQRRRQRQQQQo.
...oUTUTUTTRTRQo..
...oTRTRTRRQRQRo..
...ooooooooooooo..
""")
_SWEATER_FRONT_E = [(16, 37, """
.....ooooo..
....oUUUUTo.
...oUUUUTTo.
...oUUUTTRRo
..oUUUTTRRo.
.oUUUTTRRo..
oUUUTTRRo...
oUTTTRRRo...
.oRTRTRo....
..o.........
""")]
_SWEATER_N = (14, 37, """
...ooooUUUUTTToooo.
..oUUUUTRTRTRRRRRo.
.oUUUUUTTTTTRRRRQo.
..oUUUUTTTTTRRRRQo.
...oUUUTTTTTRRRRQo.
...oUTTTTTTTRRRRQo.
...oTTTTTTTRRRRRQo.
...oTTTTTTTRRRRRQo.
...oTTTTTTTTRRRRQo.
...oTUTRUTTRTRRRQo.
...oTRRQRRRQRQQQQo.
....oUTUTUTTRTRQo..
....oTRTRTRRQRQRo..
....ooooooooooooo..
""")
_SWEATER_FRONT_N = [(29, 37, """
..oooo....
oTRRRQo...
.oRRRRQo..
.oRRRRRQo.
..oRRRRQo.
..oRRRRQo.
..oRRRRQo.
..oRRRQQo.
....oRQRo.
"""), (11, 37, """
....ooo..
...oUUTo.
..oUUUTTo
..oUUTTRo
..oUUTTRo
..oUUTRRo
.oUUTTRo.
oUUTTRRo.
oUTTTRRo.
.oUTTRRo.
.oTRTRo..
.oRQRQo..
""")]
_SWEATER_W = (14, 37, """
....oooUUTToooooo..
...ooUTUTTRTTRRQo..
...oUUUTTTTTTTRRQo.
...oUUTTTTTTTTRRQo.
...oUUTTTTTTTRRRQo.
...oUUTTTTTTRRRRQo.
...oUUTTTTTTRRRRQo.
...oUUTTTTTTRRRRQo.
...oUUTTTTTTRRRRQo.
...oUUTRUTTRTRRRQo.
...oTRRQRRRQRQQQQo.
....oUTUTUTTRTRQo..
....oTRTRTRRQRQRo..
....ooooooooooooo..
""")
_SWEATER_FRONT_W = [(21, 37, """
..ooooo.....
.oUUUUTo....
oUUUTTRo....
oUUTTTRRo...
.oUUTTTRRo..
..oUUTTTRRo.
...oUTTTRRRo
...oTTTRRRRo
....oRTRTRo.
.........o..
""")]
ITEMS['sweater'] = {'S': _SWEATER_S, 'E': _SWEATER_E, 'N': _SWEATER_N, 'W': _SWEATER_W}
ITEM_FRONT['sweater'] = {'S': _SWEATER_FRONT_S, 'E': _SWEATER_FRONT_E, 'N': _SWEATER_FRONT_N, 'W': _SWEATER_FRONT_W}
ITEM_SLOT['sweater'] = ('top', 'pl_top_sweater', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4})})
ITEM_PAL['sweater'] = {'Q': '#46333a', 'R': '#7c5530', 'T': '#a8842f', 'U': '#cfae56'}

# ======================================================================================================================
# ROUND 6 (P1 B5). Round 5's verdict: all five passed and are locked at round 5 (locked/clothes_nightgown_r5,
# clothes_tee_r5, clothes_longtee_r5, clothes_shirt_r5, clothes_sweater_r5). Both critics' main note: the tee and the
# shirt matched from behind and from the side, the long tee and the sweater side on by a pixel; a top is named by its
# OUTLINE at 1x in every facing, not by colour or 1 px marks. Round 6: six new everyday tops at rest, each told apart from
# every other top (these six and the locked four) by its silhouette in every facing; and polish variants of the long tee
# and the shirt (POLISH, adopted only if the critic scores them better).

# THE TURTLENECK (round 6, new): a fitted knit with a TALL FOLDED NECK, worn with her trousers and boots. Told apart by its
# outline: the neck a tube a pixel wider than her neck on each side, three rows up the neck to the jaw (a lit fold on
# top, the band, a shade row where it sits on the shoulders), filling the gaps beside the neck under the hair in every
# facing (from behind it covers the nape up to the hairline); a FITTED body, in a pixel at the waist (rows 43-45) and out
# again over the hips; long FITTED sleeves on the arm's own outline to a ribbed cuff at the wrist; tee length, its hem a
# shade band. Planes lit from the top left: the shoulder and the bust's top lit, the mid the big plane, the shade massed
# in the right third; from behind a central lit plane across the shoulder blades, rounding off above the waist.
_TURTLE_S = (15, 37, """
..ooooUTTTTRRooo..
.oUUUURRRRRRQTRRo.
oUUUUTTTTTTTTRRRo.
.oUUUTTTTTTTTRRQo.
..oUUTTTTTTTRRRQo.
...oUTTTTTRRRRQo..
....oTTTTTTRRQo...
....oTTTTTRRRQo...
....oTTTTTRRRQo...
...oTTTTTTRRRRQo..
...oRRRRRRRRRRQo..
...ooooooooooooo..
""")
_TURTLE_FRONT_S = [(11, 37, """
....oooo
....oUUU
...oUUUT
..oUTRo.
..oUTRo.
.oUTRo..
oUTRo...
oTRRo...
oRQRo...
"""), (30, 38, """
TRRQo.
TRRQQo
oTRQQo
oTRQo.
oTQo..
.oTQo.
.oRQo.
.oRQo.
.oRQo.
..oRQo
..oQRo
""")]
_TURTLE_N = (15, 37, """
..oooRRRRRRRRQooo.
.oTTTUUUUUUUUTRRo.
.oTTTUUUUUUUUTRQo.
.oTTTTUUUUUUTTRQo.
..oTTTUUUUUUTRRQo.
...oTTUUUUUUTRQo..
....oTTUUUUTRQo...
....oTTTUUTTRQo...
....oTTTTTTRRQo...
...oTTTTTTTRRRQo..
...oRRRRRRRRRQQo..
...ooooooooooooo..
""")
_TURTLE_FRONT_N = [(13, 37, """
..ooo.
.oUUTo
.oUUTo
.oUTRo
.oUTRo
..oTRo
.oTRo.
.oTRo.
.oTRo.
.oTRo.
oTRo..
oRQo..
"""), (29, 37, """
..oooo...
oTTTTRo..
.oTTTRQo.
.oTTRQo..
..oTTRQo.
...oTRQo.
....oTRQo
....oTRQo
...ooRQRo
""")]
_TURTLE_E = (17, 37, """
..oooooRRRRRQoo..
..oUUUURRRRRQTTo.
..oUUUTTTTTTTTRo.
..oUUTTTTTTTTRRo.
..oUUTTTTTTTRRQo.
..oUUTTTTTTRRQo..
..oUUTTTTTRRQo...
..oUUTTTTTRRQo...
..oUUTTTTTRRQo...
..oUUTTTTTTRRQo..
..oTTRRRRRRRRQo..
..ooooooooooooo..
""")
_TURTLE_FRONT_E = [(18, 37, """
...oooo.
...oUUTo
...oUUTo
...oUTRo
..oUTRo.
.oUTRo..
oUTRo...
oTTRo...
oRQRo...
""")]
_TURTLE_W = (15, 37, """
...ooTTTRRQooooo.
..oUUUTTTTTUUTRo.
..oUUUTTTTTTTTRo.
..oUUTTTTTTTTTRo.
..oUUTTTTTTTTRRo.
...oUTTTTTTRRQo..
....oUTTTTTRRQo..
....oUTTTTTRRQo..
....oUTTTTTRRQo..
...oUUTTTTTRRRQo.
...oTTRRRRRRRRQo.
...ooooooooooooo.
""")
_TURTLE_FRONT_W = [(21, 37, """
..oooo....
..oUUTo...
..oUTTo...
..oUTTo...
...oUTTo..
....oUTRo.
.....oTRRo
.....oTRQo
.....oRQRo
""")]
ITEMS['turtleneck'] = {'S': _TURTLE_S, 'E': _TURTLE_E, 'N': _TURTLE_N, 'W': _TURTLE_W}
ITEM_FRONT['turtleneck'] = {'S': _TURTLE_FRONT_S, 'E': _TURTLE_FRONT_E, 'N': _TURTLE_FRONT_N, 'W': _TURTLE_FRONT_W}
# the tube's rows over her locked neck (her head part holds the neck under the jaw, to row 36 facing S and N, row 37 side
# on): painted after her head (clothes.item_neck), the jaw's outline and her bob over them
ITEM_NECK = {'turtleneck': {
    'S': [(20, 36, """
oUUUTTTRo
""")],
    'N': [(19, 34, """
.oUUUTTTRo.
oUUUTTTTRRo
oUTTTTTRRRo
""")],
    'E': [(23, 35, """
.oUTTRRo
oUUTTRRo
oRRRRRQo
""")],
    'W': [(19, 35, """
oUUTTRo.
oUUTTTRo
oTTTRRQo
""")]}}
ITEM_SLOT['turtleneck'] = ('top', 'pl_top_turtleneck', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4})})
ITEM_PAL['turtleneck'] = {'Q': '#2a3440', 'R': '#3e5a62', 'T': '#628a88', 'U': '#8eae9e'}

# THE HOODIE (round 6, new): a baggy pullover hoodie, worn with her trousers and boots, the hood down. Told apart by its
# outline: the HOOD lies on her back and shoulders, from behind a mound rising two rows over the shoulder line under the
# bob and across the nape, its lower edge a deep curve on the back; side on a lump bunched behind the neck standing
# three to four pixels off the back's outline; from the front its two sides roll round the neck, lined in the trim, and
# cross in a V at the throat where the two DRAWSTRINGS hang; a KANGAROO POCKET across the belly (a deep seam over it, its
# sides seamed, side on a pixel's bulge at the front); a boxy body a pixel wider than the tee's each side, straight down
# to a ribbed hem band the body's own width; long baggy sleeves a pixel off the arm into ribbed cuffs gathered to the
# wrist. A second ramp, the trim (top2: the hood's lining and the cords), recoloured apart.
_HOODIE_S = (14, 36, """
.....oT.......T....
...ooUqo.....oqo...
..oUUTqo.....oqTRo.
.oUUUTTqo...oqTRRo.
..oUUTTTqo.oqTRRQo.
...oUUTTTqoqTRRRQo.
...oUTTTTnTnTRRRQo.
...oTTTTTqTqTRRRQo.
...oTTQQQQQQQQQRQo.
...oTTQUUTTTTRQRQo.
...oTTQTTTTTRRQRQo.
...oRRQRRRRRRRQQQo.
...oTRTRTRTRTRTRQo.
...oRQRQRQRQRQRQQo.
...ooooooooooooooo.
""")
_HOODIE_FRONT_S = [(10, 37, """
.....oooo
....oUUUT
...oUUUTT
..oUUTTRo
..oUTTRo.
.oUTTRo..
oUTTRo...
.oRQRo...
.oQRQo...
"""), (29, 38, """
.TRRQo.
TTRRQQo
oTTRQQo
oTTRQo.
oTRQo..
.oTRQo.
.oTRQo.
.oTRQo.
.oTRRo.
...oRQo
...oQRo
""")]
_HOODIE_N = (14, 37, """
...oooooooooooooo..
..oUUUUTTTTTTRRRRo.
.oUUUUUTTTTTRRRRQo.
..oUUUUTTTTTRRRRQo.
...oUUTTTTTTRRRRQo.
...oTTTTUUUTTRRRQo.
...oTTTUUUUUTRRRQo.
...oTTTUUUUTTRRRQo.
...oTTTTUUTTTRRRQo.
...oTTTTTTTTTRRRQo.
...oRRRRRRRRRRQQQo.
...oTRTRTRTRTRTRQo.
...oRQRQRQRQRQRQQo.
...ooooooooooooooo.
""")
_HOODIE_FRONT_N = [(12, 37, """
...ooo.
..oUUTo
.oUUUTo
.oUUTTo
.oUUTRo
..oUTRo
.oUTRo.
.oUTRo.
.oTTRo.
.oTRRo.
.oRQRo.
.oQRQo.
"""), (29, 37, """
..oooo...
oTTTRQo..
.oTTRRQo.
.oTTRRQo.
..oTTRRQo
...oTRRQo
...oTRRQo
....oRQRo
....oQRQo
"""), (18, 37, """
oUUUUUTTTTTTRRo.
oUUUTTTTTTTRRRQo
.oUTTTTTTTTRRQo.
..oTTTTTTTRRQo..
...oTTTTTRRQo...
....oRRRRRQo....
.....oooooo.....
""")]
_HOODIE_E = (14, 36, """
......UUqq..........
.oUUUUTTqqoTTTTooo..
oUUUTTTRQUTTRRo.....
oUUTTTRQUUTTTTTRo...
oUTTTRQUUTTTTTTRRno.
.oTTTRQUUTTTTTTRRno.
..oTRRQUUTTTTTTRRqo.
...oQQUUTTTTTTRRRQo.
....oUUTTTTTTTRQQQQo
....oUUTTTTTTRRQTTRo
....oUUTTTTTTRRQTRRo
....oTRRRRRRRRQQRRQo
....oTRTRTRTRTRTRQo.
....oRQRQRQRQRQRQQo.
....ooooooooooooooo.
""")
_HOODIE_FRONT_E = [(17, 39, """
...oUUUTTo
...oUUTTRo
..oUUTTRo.
.oUUTTRo..
oUUTTRo...
.oRQRo....
.oQRQo....
""")]
_HOODIE_W = (14, 38, """
......oUUUTTRQTTTRRQo.
.....oqUUTTTTTTRRRRRQo
...onUUUTTTTTTTRRRRRQo
...onUUTTTTTTTRRRQRRQo
...oqUUTTTTTTTRRRQRQo.
...oUUTTTTTTTRRRRQRo..
..oQQQQTTTTTTTRRRQo...
..oTTRQTTTTTTRRRRQo...
..oTRRQTTTTTTRRRRQo...
..oRRRQRRRRRRRRQQQo...
...oTRTRTRTRTRTRQo....
...oRQRQRQRQRQRQQo....
...ooooooooooooooo....
""")
_HOODIE_FRONT_W = [(22, 39, """
oUUTTRo...
oUTTTRo...
.oUTTRRo..
..oUTTRo..
...oUTTRo.
....oRQRo.
....oQRQo.
""")]
ITEMS['hoodie'] = {'S': _HOODIE_S, 'E': _HOODIE_E, 'N': _HOODIE_N, 'W': _HOODIE_W}
ITEM_FRONT['hoodie'] = {'S': _HOODIE_FRONT_S, 'E': _HOODIE_FRONT_E, 'N': _HOODIE_FRONT_N, 'W': _HOODIE_FRONT_W}
# the hood's rim bunched at the nape over her locked neck, from behind (its lining along the top)
ITEM_NECK['hoodie'] = {'N': [(19, 35, """
ooqqqqnnno...
oUUUUUUTTTTTo
""")]}
ITEM_SLOT['hoodie'] = ('top', 'pl_top_hoodie', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4}),
                                                'top2': ('top2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})})
ITEM_PAL['hoodie'] = {'Q': '#3a3442', 'R': '#5e5a66', 'T': '#85807f', 'U': '#aba595',
                      'l': '#3e1f22', 'm': '#6e3428', 'n': '#9a5034', 'q': '#c07a4e'}

# THE POLO (round 6, new): a knit polo shirt, worn loose over her trousers with her boots. Told apart by its outline: a
# SHORT SOFT COLLAR standing round the neck (from behind a band two rows deep over the nape, its under-edge a deep row
# across the shoulders; from the front its sides standing beside the neck, the two points lying flat on the chest over a
# deep row, either side of a small V), a 2 px PLACKET down from the V (a lit column and its shaded edge); SHORT FITTED
# SLEEVES on the arm's own outline, a row longer than the tee's, ending in a LIT RIBBED BAND over the sleeve's edge; a
# FITTED body, in a pixel at the waist; a tennis tail, the back hanging a row lower than the front (from behind the hem
# a row longer, side on the hem stepping down behind). Planes as the turtleneck's.
_POLO_S = (15, 36, """
....oU.......T....
..ooUUo.....oToo..
.oTTUUUo...oUTTRo.
oUUTTUUUo.oUUTRRo.
.oUTTQQQTURQQTRRo.
..oUTTTTTURTTRRQo.
...oUTTTTUQTRRQo..
....oTTTTTTRRQo...
....oTTTTTRRRQo...
....oTTTTTRRRQo...
...oTTTTTTRRRRQo..
...oTTTTTRRRRRQo..
...ooooooooooooo..
""")
_POLO_FRONT_S = [(11, 37, """
....oooo
....oUUU
...oUUUT
..oUTRo.
..oTTRo.
.oUUUo..
ooooo...
"""), (29, 38, """
.TRRQo.
TTTRQQo
.oTRQo.
.oTRQo.
.oUUo..
..oooo.
""")]
_POLO_N = (15, 37, """
..oooUUUUUTTTRooo.
.oTTTQQQQQQQQQTRo.
.oTTTUUUUUUUUTRQo.
.oTTTTUUUUUUTTRQo.
..oTTTUUUUUUTRRQo.
...oTTUUUUUUTRQo..
....oTTUUUUTRQo...
....oTTTUUTTRQo...
....oTTTTTTRRQo...
...oTTTTTTTRRRQo..
...oTTTTTTTRRRQo..
...oRRRRRRRRRQQo..
...ooooooooooooo..
""")
_POLO_FRONT_N = [(13, 37, """
..ooo.
.oUUTo
.oUUTo
.oUTRo
.oUUUo
..ooo.
"""), (29, 37, """
..oooo..
oTTTTRo.
.oTTRQo.
.oTTRQo.
..oTRRQo
...oUUUo
....oooo
""")]
_POLO_E = (17, 36, """
....oUU..........
..oooTTo.....ooo.
..oUUUUTTTTTUUUo.
..oUUUTTTTTTUUQo.
..oUUTTTTTTTQQUo.
..oUUTTTTTTRRQUo.
..oUUTTTTTTRRUo..
..oUUTTTTTRRQo...
..oUUTTTTTRRQo...
..oUUTTTTTRRQo...
..oUUTTTTTTRRQo..
..oTTRRRRRRRRQo..
..oTTRooooooooo..
..oRRRo..........
...ooo...........
""")
_POLO_FRONT_E = [(18, 37, """
...oooo.
...oUUTo
...oUTRo
...oUTRo
..oUUUo.
.ooooo..
""")]
_POLO_W = (15, 37, """
...oo......ooooo.
..oUUUTTTTTUUTRo.
..oUUQTTTTTTTTRo.
..oUQQTTTTTTTTRo.
..oURTTTTTTTTRRo.
...oUTTTTTTRRQo..
....oUTTTTTRRQo..
....oUTTTTTRRQo..
....oUTTTTTRRQo..
...oUUTTTTTRRRQo.
...oTTTTTRRRRRQo.
...ooooooooTTRRo.
..........oRRRRo.
...........oooo..
""")
_POLO_FRONT_W = [(22, 37, """
.oooo...
.oUUTo..
.oUTRo..
.oUTRo..
..oUUUo.
...ooooo
""")]
ITEMS['polo'] = {'S': _POLO_S, 'E': _POLO_E, 'N': _POLO_N, 'W': _POLO_W}
ITEM_FRONT['polo'] = {'S': _POLO_FRONT_S, 'E': _POLO_FRONT_E, 'N': _POLO_FRONT_N, 'W': _POLO_FRONT_W}
# the collar standing over her nape from behind
ITEM_NECK['polo'] = {'N': [(19, 36, """
ooUUUUTTRoo
""")]}
ITEM_SLOT['polo'] = ('top', 'pl_top_polo', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4})})
ITEM_PAL['polo'] = {'Q': '#2a2a48', 'R': '#4a4a78', 'T': '#6a6ca4', 'U': '#9a9cca'}

# THE RAGLAN (round 6, new): a two-colour raglan tee (CLOTHES2's ruling: never a waistcoat), worn with her trousers and
# boots. The SLEEVES are the second colour (top2, l m n q) and run up over the shoulders to the neckline, meeting the body
# on a BOLD DIAGONAL SEAM from the neck to the armpit (a deep line with the body's lit step beside it), so the body is a
# panel widening from the neck down, never a vest: the crew rib round the neck and the cuffs are in the body's colour
# (a ringer), joining front and back over the shoulders. Two mid colours a value step apart, neither near white. Told
# apart by its outline: 3/4 SLEEVES ending below the elbow in a ringer cuff a pixel off the arm (the hanging arm's
# forearm bare for two rows over the wrist), the shoulders' line one slope from the neck to the arm (no shoulder corner),
# a straight body to tee length.
_RAGLAN_S = (15, 37, """
..ooooo.....oooo..
.oqqqqo.....oqnmo.
oqqqnnlooooolqnmo.
.oqnnlUUUUUUTlnmo.
..onlUTTTTTTTRlmo.
..oUTTTTTTRRRRRQo.
..oTTTTTUTTTRRRQo.
..oTTTTURTTTRRRQo.
..oTTTUURRTTRRRQo.
..oTTUURRTTTRRRQo.
..oTTTTTRRRRRRRQo.
..ooooooooooooooo.
""")
_RAGLAN_FRONT_S = [(10, 37, """
.....oooo
....oqqqn
...oqqqnn
..oqqnnmo
..oqnnmo.
.oqnnmo..
oTUTRo...
oooooo...
"""), (29, 38, """
.qnnmo.
qqnnmmo
oqnnmmo
oqnmmo.
oqnmo..
.oqnmo.
.oqnmo.
oTUUTRo
.ooooo.
""")]
_RAGLAN_N = (15, 37, """
..oooo.......oooo.
.oqqqqoooooooqnmo.
.oqqqlUUUUUUUlnmo.
.oqqlTUUUUUUUTlmo.
..olTTUUUUUUTRRlo.
..oTTTUUUUUUTRRQo.
..oTTTTUUUUTTRRQo.
..oTTTTTUUTTTRRQo.
..oTTTTTTTTTRRRQo.
..oTTTTTTTTRRRRQo.
..oRRRRRRRRRRRQQo.
..ooooooooooooooo.
""")
_RAGLAN_FRONT_N = [(12, 37, """
...ooo.
..oqqno
.oqqqno
.oqqnno
.oqqnmo
..oqnmo
.oqnmo.
.oqnmo.
oTUURo.
.oooo..
"""), (29, 37, """
..oooo...
oqqqnmo..
.oqqnmmo.
.oqnnmmo.
..oqnnmmo
...oqnmmo
...oTUTRo
....ooooo
""")]
_RAGLAN_E = (17, 37, """
..ooooooo........
..oqqqqnnoooooooo
..oqqnnTUUUUTTTo.
..oqnnTUTTTTTRRo.
..onnTTTTTTTRRQo.
.oUUTTTTTTRRRRQo.
.oUUTTTTTTRRRRQo.
.oUUTTTTTTRRRRQo.
.oUUTTTTTTRRRRQo.
.oUUTTTTTTRRRRQo.
.oTTTTTRRRRRRRQo.
.ooooooooooooooo.
""")
_RAGLAN_FRONT_E = [(17, 37, """
....oooooo
....oqqqnl
...oqqqnnl
...oqqnnml
..oqqnnml.
.oqqnnmo..
oTUTRo....
ooooo.....
""")]
_RAGLAN_W = (15, 37, """
.........ooooooo.
..ooooooonqqqqno.
..oUUUTTTlqqqnmo.
..oUUTTTTTlnnmmo.
..oUUTTTTTTlmmQo.
..oUUTTTTTTTRRRQo
..oUUTTTTTTTRRRQo
..oUUTTTTTTTRRRQo
..oUUTTTTTTTRRRQo
..oUUTTTTTTTRRRQo
..oTTTTTRRRRRRRQo
..ooooooooooooooo
""")
_RAGLAN_FRONT_W = [(21, 37, """
..ooooo...
.lqqqno...
.lqqnnmo..
.lqqnnmo..
..lqnnmmo.
...oqnnmo.
....oTUTRo
.....ooooo
""")]
ITEMS['raglan'] = {'S': _RAGLAN_S, 'E': _RAGLAN_E, 'N': _RAGLAN_N, 'W': _RAGLAN_W}
ITEM_FRONT['raglan'] = {'S': _RAGLAN_FRONT_S, 'E': _RAGLAN_FRONT_E, 'N': _RAGLAN_FRONT_N, 'W': _RAGLAN_FRONT_W}
ITEM_SLOT['raglan'] = ('top', 'pl_top_raglan', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4}),
                                                'top2': ('top2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})})
ITEM_PAL['raglan'] = {'Q': '#22342c', 'R': '#36584a', 'T': '#56805e', 'U': '#7ca072',
                      'l': '#3a2c2a', 'm': '#7a6a52', 'n': '#a8946c', 'q': '#ccb88a'}

# THE WESTERN (round 6, new): a western snap shirt, worn loose over her trousers with her boots. Its YOKE is the trim
# (top2, l m n q: buckskin), POINTED front and back (from the front two points dipping on the chest either side of the
# placket, from behind one point down the middle of the back), its lower edge a LIT SEAM line in the yoke's light step;
# PEARL SNAPS as lit 2 px dots in the same light step (down the placket, on each cuff); from behind the yoke lies apart
# from her bob by value at night. Told apart by its outline: a COLLAR (two points lying 2 rows deep over a deep row
# either side of a small V; from behind a band standing over the nape between dark lines; side on a point on the chest),
# LONG SLEEVES to DEEP SNAPPED CUFFS three rows deep and a pixel wider than the sleeve (a seam row over them), and a
# CURVED SHIRTTAIL (the middle hanging two rows under the sides front and back; side on the side seam notched up two
# rows between the front and back tails).
_WEST_S = (15, 37, """
..ooooo.....oooo..
.oqqqUUo...oUTnmo.
oqqqqUUUo.oUTTnmo.
.oqnnQQQo.oQQQnmo.
..oqnnnqTQTqnnmqo.
...oUqTTTQqTTqRo..
....oTTTTQqTRQo...
....oTTTTQTTRQo...
....oTTTTQqTRQo...
...oTTTTTQqTRRQo..
...oTTTTRQRRRRQo..
...oooTTTQTTTooo..
.....oTTTQTTRo....
......ooooooo.....
""")
_WEST_FRONT_S = [(9, 37, """
......oooo
.....oUUUT
....oUUUTT
...oUUTTRo
...oUTTRo.
..oUTTRo..
.oQQQQo...
oUqqTRo...
oTTTRQo...
.oo.......
"""), (29, 38, """
.TRRQo.
TTRRQQo
oTTRQQo
oTTRQo.
oTRQo..
.oTRQo.
.oTRQo.
.oTRQo.
.oQQQo.
.oTqqRo
.oTRRQo
""")]
_WEST_N = (15, 37, """
..oooUUUUTTTRRooo.
.oqqqoooooooooqno.
.oqqqqqqqqnnnnmmo.
.oTqqqnnnnnnnmqRo.
..oTqnnnnnnnmmqRo.
...oTTqnnnnmqRRo..
....oTTTqnqTRQo...
....oUTTTqTTRQo...
....oTUUUUUTRQo...
...oTTTUUUTTRRQo..
...oTTTTTTTRRRQo..
...oooTTTTRRRooo..
.....oTTTRRRRo....
......ooooooo.....
""")
_WEST_FRONT_N = [(12, 37, """
...ooo.
..oUUTo
.oUUUTo
.oUUTTo
.oUUTRo
..oUTRo
.oUTRo.
.oUTRo.
.oTTRo.
.oQQQo.
oTqqRo.
oTRRQo.
"""), (29, 37, """
..oooo...
oTTTRQo..
.oTTTRQo.
.oTTRRQo.
..oTTRRQo
...oTRRQo
...oQQQQo
...oTqqRo
...oTRRQo
""")]
# the collar band's top edge over her nape, from behind
_WEST_NECK_N = [(20, 36, """
ooooooooo
""")]
_WEST_E = (17, 36, """
....oUU..........
..oooTTo.....ooo.
..oqqqqnnoooooooo
..oqqnnnnqUUTTTo.
..oqnnnnqqUUTTRo.
..oTqqqqqqQQqqRo.
..oUUTTTTTTRRRo..
..oUUTTTTTRRqo...
..oUUTTTTTRRqo...
..oUUTTTTTRRRo...
..oUUTTTTTTRRRo..
..oTTRRRRRRRRRo..
..oTToooooooRRo..
..oTTo.....oRRo..
..oooo.....oooo..
""")
_WEST_FRONT_E = [(16, 37, """
.....ooooo.
.....oUUUTo
....oUUUTTo
....oUUTTRo
...oUUTTRo.
..oUUTTRo..
.oQQQQo....
oUqqTRo....
oTTRRQo....
.oo........
""")]
_WEST_W = (15, 36, """
...........UUo...
...ooo.....oTToo.
..ooooooonnqqqqo.
..oTUUqqqnnnnmmo.
..oUUqnnnnnnnmmo.
..oUqQQQqqqqqqTo.
...oUURTTTTTRRQo.
....oqRTTTTTRRQo.
....oqRTTTTTRRQo.
....oUTTTTTTRRQo.
...oUUTTTTTTRRQo.
...oTRRRRRRRRRQo.
...oTTooooooTTQo.
...oTTo.....oTQo.
...oooo.....oooo.
""")
_WEST_FRONT_W = [(21, 37, """
..ooooo....
..oUUUTo...
..oUUTTRo..
..oUTTTRo..
...oUTTRRo.
....oUTTRo.
.....oQQQQo
.....oUqqRo
.....oTRRQo
.........o.
""")]
ITEMS['western'] = {'S': _WEST_S, 'E': _WEST_E, 'N': _WEST_N, 'W': _WEST_W}
ITEM_FRONT['western'] = {'S': _WEST_FRONT_S, 'E': _WEST_FRONT_E, 'N': _WEST_FRONT_N, 'W': _WEST_FRONT_W}
ITEM_NECK['western'] = {'N': _WEST_NECK_N}
ITEM_SLOT['western'] = ('top', 'pl_top_western', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4}),
                                                  'top2': ('top2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})})
ITEM_PAL['western'] = {'Q': '#1e2438', 'R': '#34446a', 'T': '#586e9a', 'U': '#7e96bc',
                       'l': '#4a3626', 'm': '#7e6446', 'n': '#a8885e', 'q': '#d8c49a'}

# THE UNIFORM (round 6, new): a work-uniform shirt, worn with her trousers and boots. Its BELT is the trim (top2, l m n q:
# dark leather, the buckle in the light step, brass). Told apart by its outline: EPAULETTES, a strap on each shoulder
# standing a row over the shoulder line and squaring the shoulder's point a pixel out (from behind on her right shoulder
# under the bob, side on on the near shoulder, facing S at the left shoulder's point below the hair), each with a
# button; a BELTED HEM, the shirt bloused a pixel over a belt pinched in a pixel at the waist (two rows, the buckle 2x2
# at the front), its skirt flaring out again a pixel below the belt to a hem band; long sleeves to buttoned cuffs; a
# shirt collar (two points over a deep row). Two CHEST POCKETS with flaps (a lit flap over its deep under-edge) either
# side of the placket; side on one flap under the collar's point.
_UNIF_S = (15, 37, """
..ooooo.....oooo..
.oTTUUUo...oUUTRo.
oUTTTUUUo.oUUTTRo.
.oTTTQQQRQRQQQTRo.
..oTUUUUTQTUUTRRo.
..oTQQQQTQTQQQQRo.
..oTTTTRTQTTTRRQo.
..onnnnnnqqnnnmmo.
..ommmmmmqqmmmmlo.
..oUTTTTTTTTRRRQo.
.oTTTTTTTTTTRRRQQo
.oRRRRRRRRRRRRQQQo
..ooooooooooooooo.
""")
_UNIF_FRONT_S = [(9, 37, """
....oooooo
....oUUUqU
....oRRUTT
...oUUTTRo
...oUTTRo.
..oUTTRo..
.oQQQQo...
oUTqTRo...
oTTTRQo...
.oo.......
"""), (29, 38, """
.TRRQo.
TTRRQQo
oTTRQQo
oTTRQo.
oTRQo..
.oTRQo.
.oTRQo.
.oTRQo.
.oQQQo.
.oTqTRo
.oTRRQo
""")]
_UNIF_N = (15, 37, """
..oooUUUUTTTRRooo.
.oTTToooooooooTRo.
.oTTTUUUUUUUUTRQo.
.oTTTTUUUUUUTTRQo.
..oTTTUUUUUUTRRQo.
...oTTUUUUUUTRRQo.
...oTTTUUUUTTRRQo.
...onnnnnnnnnnmmo.
...ommmmmmmmmmmlo.
..oTTTTTTUTTTRRQo.
.oTTTTTTTTTTTRRQQo
.oRRRRRRRRRRRRQQQo
..ooooooooooooooo.
""")
_UNIF_FRONT_N = [(12, 37, """
...ooo.
..oUUTo
.oUUUTo
.oUUTTo
.oUUTRo
..oUTRo
.oUTRo.
.oUTRo.
.oTTRo.
.oQQQo.
oTqTRo.
oTRRQo.
"""), (29, 36, """
.oooooo..
.oqUUUUo.
oRRRRRQo.
.oTTTRQo.
.oTTRRQo.
..oTTRRQo
...oTRRQo
...oQQQQo
...oTqTRo
...oTRRQo
""")]
_UNIF_NECK_N = [(20, 36, """
ooooooooo
""")]
_UNIF_E = (17, 36, """
....oUU..........
..oooTTo.....ooo.
..oUUUUTTTTTUUUo.
..oUUUTTTTTTTUQo.
..oUUTTTTTTTTQQo.
..oUUTTTTTTUUUTo.
..oUUTTTTTTQQQo..
.oUUTTTTTTRRRRo..
..onnnnnnnnqqo...
..ommmmmmmmqqo...
.oTTTTTTTTTRRQo..
oTTTTTTTTTTRRQQo.
oRRRRRRRRRRRQQQo.
.oooooooooooooo..
""")
_UNIF_FRONT_E = [(16, 36, """
....oooooo.
....oqUUUUo
.....oRRRTo
....oUUUTTo
....oUUTTRo
...oUUTTRo.
..oUUTTRo..
.oQQQQo....
oUTqTRo....
oTTRRQo....
.oo........
""")]
_UNIF_W = (15, 37, """
...oo......ooooo.
..oUUUTTTTTUUTRo.
..oUUQTTTTTTTTRo.
..oUQQTTTTTTTTRo.
..oUUUTTTTTTTRRo.
..oQQQTTTTTTRRQo.
..oUUTTTTTTTRRQo.
...oqqnnnnnnnmo..
...oqqmmmmmmmlo..
..oUTTTTTTTRRRQo.
.oUTTTTTTTTRRRQQo
.oTRRRRRRRRRRQQQo
..oooooooooooooo.
""")
_UNIF_FRONT_W = [(21, 37, """
..oooooo...
..oUUUUqo..
..oTTTRo...
..oUTTTTo..
...oUTTRRo.
....oUTTRo.
.....oQQQQo
.....oUqTRo
.....oTRRQo
.........o.
""")]
ITEMS['uniform'] = {'S': _UNIF_S, 'E': _UNIF_E, 'N': _UNIF_N, 'W': _UNIF_W}
ITEM_FRONT['uniform'] = {'S': _UNIF_FRONT_S, 'E': _UNIF_FRONT_E, 'N': _UNIF_FRONT_N, 'W': _UNIF_FRONT_W}
ITEM_NECK['uniform'] = {'N': _UNIF_NECK_N}
ITEM_SLOT['uniform'] = ('top', 'pl_top_uniform', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4}),
                                                  'top2': ('top2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})})
ITEM_PAL['uniform'] = {'Q': '#262a1c', 'R': '#454b2c', 'T': '#666c3e', 'U': '#8e9258',
                       'l': '#1e140e', 'm': '#36241a', 'n': '#523826', 'q': '#c8a050'}

# ---- ROUND 6 LOCK POLISH (POLISH: adopted only if the critic scores it better than the round 5 lock)
# LONGTEE_P, the long tee on both critics' round 5 notes: from behind a CENTRED, ROUNDED lit plane across the shoulder
# blades, falling off above the waist, in a field of the shade step on both sides (no vertical panel edge; the field on
# the shade step keeps the night median there, as her visible skin from behind is her arms' shade); facing S the lit
# area rounded off from the shoulder and the bust's top (no hard rectangle); the sleeves on her hand-on-hip side, facing
# S and N, in the body's lit and mid steps with the shade only along their underside; more hue in the oatmeal (chroma
# about doubled: oat light, taupe shade, a violet deep) at the same moonlit value of the shade step.
_LONGTEE_P_S = (15, 37, """
..ooooo.....oooo..
.oUUUTo.....oTRRo.
oUUUTTToooooUTRRo.
.oUUTTTUUUUUTTRRo.
..oUTTTTTTTTTRRQo.
...oTTTTTTRRRRQo..
...oTTTTTTTTRRQo..
...oTTTTTTTTRRQo..
...oTTTTTTTTRRQo..
...oTTTTTTTRRRQo..
...oTUURRTTTRRQo..
...oTTUURTTTRRQo..
...oTTTTRRRRRRQo..
...ooooooooooooo..
""")
_LONGTEE_P_FRONT_S = [_LONGTEE_FRONT_S[0], (29, 38, """
.TTRQo.
TTTRQQo
oTTRQQo
oTTRQo.
oTRQo..
.oTRQo.
.oTRQo.
.oTRQo.
.oTRQo.
..oTRQo
..oRQQo
""")]
_LONGTEE_P_N = (15, 37, """
..oooo.......oooo.
.oRTTToooooooTRRo.
.oRRTUUUUUUTTRRQo.
.oRRTUUUUUUTTRRQo.
..oRTUUUUUUTRRRQo.
...oRTUUUUTTRRQo..
...oRTTUUTTTRRQo..
...oRRTTTTTRRRQo..
...oRRRTTTRRRRQo..
...oRRRRRRRRRRQo..
...oRRRRRRRRRRQo..
...oRRRRRRRRRRQo..
...oQRRRRRRRRQQo..
...ooooooooooooo..
""")
_LONGTEE_P_FRONT_N = [_LONGTEE_FRONT_N[1], (29, 37, """
..oooo...
oTTTRQo..
.oTTTRQo.
.oTTRRQo.
..oTTRRQo
...oTRRQo
...oTRRQo
...oTRQQo
....oRQQo
""")]
ITEMS['longtee_p'] = dict(ITEMS['longtee'], S=_LONGTEE_P_S, N=_LONGTEE_P_N)
ITEM_FRONT['longtee_p'] = dict(ITEM_FRONT['longtee'], S=_LONGTEE_P_FRONT_S, N=_LONGTEE_P_FRONT_N)
ITEM_SLOT['longtee_p'] = ITEM_SLOT['longtee']
ITEM_PAL['longtee_p'] = {'Q': '#4c3e4e', 'R': '#766460', 'T': '#ac9876', 'U': '#d2bf98'}
GAME_ID['longtee_p'] = 'longtee'

# SHIRT_P, the shirt on both critics' round 5 notes (critic A's first fix and critic B's): the SHIRTTAIL IN THE OUTLINE,
# facing S and N the sides ending two rows above the middle (the sides' outline on row 48, the middle hanging to row 49
# over its outline on row 50), side on the side seam notched up two rows between the front and back tails; the COLLAR
# POINTS two rows deep over a deep row (S, E, W), no 1 px buttons, the placket a quiet seam (facing W the front's three
# light marks down to the lit front edge); from behind a centred lit plane; the rolled sleeves as locked.
_SHIRT_P_S = (15, 37, """
..ooooo.....oooo..
.oTTUUUo...oUUTRo.
oTTTTUUUo.oUUTTRo.
.oTTTQQQo.oQQQRRo.
..oUTTTTTRTTTRRQo.
...oUTTTTRTTRRQo..
...oTTTTTRTTRRQo..
...oTTTTTRTTRRQo..
...oTTTTTRTTRRQo..
...oTTTTTRTTRRQo..
...oTTTTTRTTRRQo..
...oooTTTRRRRooo..
.....oTTTTTRRo....
......ooooooo.....
""")
_SHIRT_P_N = (15, 36, """
......ooooooo.....
..ooooUUUUTTToooo.
.oTTTToooooooTRRo.
.oTTTUUUUUUUUTRQo.
.oTTTTUUUUUUTTRQo.
..oTTTUUUUUUTRRQo.
...oTTUUUUUUTRQo..
...oTTTUUUUTTRQo..
...oTTTTUUTTTRQo..
...oTTTTTTTTRRQo..
...oTTTTTTTRRRQo..
...oTTTTTTTRRRQo..
...oooTTTTRRRooo..
.....oTTTTTRRo....
......ooooooo.....
""")
_SHIRT_P_E = (17, 36, """
.......oooo......
..oooooUUUTo.....
..oUUUUTooooooooo
..oUUUTTTTTUUUTo.
..oUUTTTTTTTUUQo.
..oUUTTTTTTTQQTo.
..oUUTTTTTRRRTo..
..oUUTTTTTRRRTo..
..oUUTTTTTRRRTo..
..oUUTTTTTRRRTo..
..oUUTTTTTRRRTo..
..oUUTTTTRRRRTo..
..oTToooooooRTo..
..oTTo.....oRTo..
..oooo.....oooo..
""")
_SHIRT_P_W = (15, 36, """
.......oooo......
......oTUUUooooo.
..ooooooooTTRRQo.
..oUUUTTTTTTRRQo.
..oUUQTTTTTTRRQo.
..oQQRTTTTTTRRQo.
...oURTTTTTTRRQo.
...oURTTTTTTRRQo.
...oURTTTTTTRRQo.
...oURTTTTTTRRQo.
...oURTTTTTTRRQo.
...oURTTTTTRRRQo.
...oTToooooooRQo.
...oTTo.....oRQo.
...oooo.....oooo.
""")
ITEMS['shirt_p'] = {'S': _SHIRT_P_S, 'E': _SHIRT_P_E, 'N': _SHIRT_P_N, 'W': _SHIRT_P_W}
ITEM_FRONT['shirt_p'] = ITEM_FRONT['shirt']
ITEM_SLOT['shirt_p'], ITEM_PAL['shirt_p'] = ITEM_SLOT['shirt'], ITEM_PAL['shirt']
GAME_ID['shirt_p'] = 'shirt'
POLISH = {'longtee': 'longtee_p', 'shirt': 'shirt_p'}


# ======================================================================================================================
# ROUND 7 (P1 B5). Round 6's verdict: the HOODIE passed (critic A 6.5 against the best hidden top 7.0, critic B 6.5 against
# 6.0; nothing BLOCKING; both beat today's) and is locked at round 6 (locked/clothes_hoodie_r6). Both critics scored the
# LONG TEE and SHIRT polish BETTER, so they are ADOPTED and locked again at round 6 (locked/clothes_longtee_r6,
# clothes_shirt_r6). From here the ids 'longtee' and 'shirt' are the adopted drawings (round 6's longtee_p and shirt_p,
# rows unchanged); round 5's drawings stay as 'longtee_r5' and 'shirt_r5', the record their locks (clothes_*_r5) hold.
for _g in ('longtee', 'shirt'):
    _p = _g + '_p'
    ITEMS[_g + '_r5'], ITEM_FRONT[_g + '_r5'] = ITEMS[_g], ITEM_FRONT[_g]
    ITEM_PAL[_g + '_r5'], ITEM_SLOT[_g + '_r5'] = ITEM_PAL[_g], ITEM_SLOT[_g]
    GAME_ID[_g + '_r5'] = _g
    ITEMS[_g], ITEM_FRONT[_g] = ITEMS.pop(_p), ITEM_FRONT.pop(_p)
    ITEM_PAL[_g], ITEM_SLOT[_g] = ITEM_PAL.pop(_p), ITEM_SLOT.pop(_p)
    GAME_ID.pop(_p)
# lock polish variants under judgement (none open: round 6's were adopted)
POLISH = {}

# ---- the five tops REDRAWN at round 7 on both critics' round 6 findings (round 6's drawings stay as '<id>_r6', the critic's
# context). Shared notes: a back is a centred, ROUNDED lit plane fading out (never a box, a dome, a tombstone or a pillow
# ring with crisp straight edges); no 1-2 px speckle on a front (what names a garment is a 2+ px shape or a quiet seam);
# side on every top differs by its outline.
for _g in ('turtleneck', 'polo', 'raglan', 'western', 'uniform'):
    ITEMS[_g + '_r6'], ITEM_FRONT[_g + '_r6'] = ITEMS[_g], ITEM_FRONT[_g]
    ITEM_PAL[_g + '_r6'], ITEM_SLOT[_g + '_r6'] = ITEM_PAL[_g], ITEM_SLOT[_g]
    if _g in ITEM_NECK:
        ITEM_NECK[_g + '_r6'] = ITEM_NECK[_g]
    GAME_ID[_g + '_r6'] = _g

# ---- THE TURTLENECK, round 7 (critic A: from behind the tube and the lit back one tombstone, a hood lying down; side on a
# plain long-sleeve top; critic B: facing N the lit dome under the nape a hood). Side on the tube stands a pixel off the
# neck at the front (under the jaw) and the back (where the bob leaves the nape), three rows: a lit fold, a shade row under
# it, the band. Facing N the tube a lit fold, its mid, a shade row under the fold; the back's field from the shoulder
# line; the lit plane a row under it, its arc broken (the left shoulder blade lit a row before the right), rounding off
# above the waist (4-8-8-6-4 px); the shade the right third. S as round 6.
_TURTLE7_S = (15, 37, """
..ooooUTTTTRRooo..
.oUUUURRRRRRQTRRo.
oUUUUTTTTTTTTRRRo.
.oUUUTTTTTTTTRRQo.
..oUUTTTTTTTRRRQo.
...oUTTTTTRRRRQo..
....oTTTTTTRRQo...
....oTTTTTRRRQo...
....oTTTTTRRRQo...
...oTTTTTTRRRRQo..
...oRRRRRRRRRRQo..
...ooooooooooooo..
""")
_TURTLE7_FRONT_S0 = (11, 37, """
....oooo
....oUUU
...oUUUT
..oUTRo.
..oUTRo.
.oUTRo..
oUTRo...
oTRRo...
oRQRo...
""")
_TURTLE7_FRONT_S1 = (30, 38, """
TRRQo.
TRRQQo
oTRQQo
oTRQo.
oTQo..
.oTQo.
.oRQo.
.oRQo.
.oRQo.
..oRQo
..oQRo
""")
_TURTLE7_NECK_S0 = (20, 36, """
oUUUTTTRo
""")
_TURTLE7_E = (17, 37, """
..oooooRRRRRQoo..
..oUUUURRRRRQTTo.
..oUUUTTTTTTTTRo.
..oUUTTTTTTTTRRo.
..oUUTTTTTTTRRQo.
..oUUTTTTTTRRQo..
..oUUTTTTTRRQo...
..oUUTTTTTRRQo...
..oUUTTTTTRRQo...
..oUUTTTTTTRRQo..
..oTTRRRRRRRRQo..
..ooooooooooooo..
""")
_TURTLE7_FRONT_E0 = (18, 37, """
...oooo.
...oUUTo
...oUUTo
...oUTRo
..oUTRo.
.oUTRo..
oUTRo...
oTTRo...
oRQRo...
""")
_TURTLE7_NECK_E0 = (22, 35, """
oUUUTTTTRo
oRRRRRRQQo
oUUTTTTRQo
""")
_TURTLE7_N = (15, 37, """
..oooTTTTTTTRRooo.
.oTTTTTTTTTTTTRRo.
.oTTTUUUUTTTTTRQo.
.oTTUUUUUUUUTTRQo.
..oTUUUUUUUUTRRQo.
...oTUUUUUUTTRQo..
....oTUUUUTTRQo...
....oTTTTTTTRQo...
....oTTTTTTRRQo...
...oTTTTTTTRRRQo..
...oRRRRRRRRRQQo..
...ooooooooooooo..
""")
_TURTLE7_FRONT_N0 = (13, 37, """
..ooo.
.oUUTo
.oUUTo
.oUTRo
.oUTRo
..oTRo
.oTRo.
.oTRo.
.oTRo.
.oTRo.
oTRo..
oRQo..
""")
_TURTLE7_FRONT_N1 = (29, 37, """
..oooo...
oTTTTRo..
.oTTTRQo.
.oTTRQo..
..oTTRQo.
...oTRQo.
....oTRQo
....oTRQo
...ooRQRo
""")
_TURTLE7_NECK_N0 = (19, 34, """
.oUUUUTTRo.
oUUTTTTTRRo
oRRRRRRRQQo
""")
_TURTLE7_W = (15, 37, """
...ooTTTRRQooooo.
..oUUUTTTTTUUTRo.
..oUUUTTTTTTTTRo.
..oUUTTTTTTTTTRo.
..oUUTTTTTTTTRRo.
...oUTTTTTTRRQo..
....oUTTTTTRRQo..
....oUTTTTTRRQo..
....oUTTTTTRRQo..
...oUUTTTTTRRRQo.
...oTTRRRRRRRRQo.
...ooooooooooooo.
""")
_TURTLE7_FRONT_W0 = (21, 37, """
..oooo....
..oUUTo...
..oUTTo...
..oUTTo...
...oUTTo..
....oUTRo.
.....oTRRo
.....oTRQo
.....oRQRo
""")
_TURTLE7_NECK_W0 = (18, 35, """
oUUTTTTRo.
oRRRRRRQQo
oUTTTTRRQo
""")
ITEMS['turtleneck'] = {'S': _TURTLE7_S, 'E': _TURTLE7_E, 'N': _TURTLE7_N, 'W': _TURTLE7_W}
ITEM_FRONT['turtleneck'] = {'S': [_TURTLE7_FRONT_S0, _TURTLE7_FRONT_S1], 'E': [_TURTLE7_FRONT_E0], 'N': [_TURTLE7_FRONT_N0, _TURTLE7_FRONT_N1], 'W': [_TURTLE7_FRONT_W0]}
ITEM_NECK['turtleneck'] = {'S': [_TURTLE7_NECK_S0], 'E': [_TURTLE7_NECK_E0], 'N': [_TURTLE7_NECK_N0], 'W': [_TURTLE7_NECK_W0]}
ITEM_PAL['turtleneck'] = {'Q': '#2a3440', 'R': '#3e5a62', 'T': '#628a88', 'U': '#8eae9e'}

# ---- THE POLO, round 7 (both critics: side on it read as the tee; facing N the lit plane a box with straight sides). The
# back hem two rows under the front's: facing N the hem's outline on row 50; side on the back half of the hem a curved tail
# two rows under the front's (E x20-26, W x24-29). The collar stands off the nape side on (E a flap two rows up behind the
# neck and the band across the neck's base to the front point; W, where the bob covers the nape, the band across the
# neck's base with its back edge at the nape). Facing N a rounded lit plane across the shoulder blades (7-9-7-5 px) a row
# under the collar's deep edge, the lower back fading into the shade step (the night median stays on it).
_POLO7_S = (15, 36, """
....oU.......T....
..ooUUo.....oToo..
.oTTUUUo...oUTTRo.
oUUTTUUUo.oUUTRRo.
.oUTTQQQTURQQTRRo.
..oUTTTTTURTTRRQo.
...oUTTTTUQTRRQo..
....oTTTTTTRRQo...
....oTTTTTRRRQo...
....oTTTTTRRRQo...
...oTTTTTTRRRRQo..
...oTTTTTRRRRRQo..
...ooooooooooooo..
""")
_POLO7_FRONT_S0 = (11, 37, """
....oooo
....oUUU
...oUUUT
..oUTRo.
..oTTRo.
.oUUUo..
ooooo...
""")
_POLO7_FRONT_S1 = (29, 38, """
.TRRQo.
TTTRQQo
.oTRQo.
.oTRQo.
.oUUo..
..oooo.
""")
_POLO7_E = (17, 36, """
....oUU..........
..oooTTo.....ooo.
..oUUUUTTTTTUUUo.
..oUUUTTTTTTUUQo.
..oUUTTTTTTTQQUo.
..oUUTTTTTTRRQUo.
..oUUTTTTTTRRUo..
..oUUTTTTTRRQo...
..oUUTTTTTRRQo...
..oUUTTTTTRRQo...
..oUUTTTTTTRRQo..
..oTTRRRRRRRRQo..
..oTTTRRRRooooo..
..oRRRRRRo.......
...oooooo........
""")
_POLO7_FRONT_E0 = (18, 37, """
...oooo.
...oUUTo
...oUTRo
...oUTRo
..oUUUo.
.ooooo..
""")
_POLO7_N = (15, 37, """
..oooUUUUUTTTRooo.
.oTTTQQQQQQQQQTRo.
.oRTTTTTTTTTTTRQo.
.oRTTUUUUUUUTTRQo.
..oTUUUUUUUUUTRQo.
...oTUUUUUUUTRQo..
....oTUUUUUTRQo...
....oRTTTTTTRQo...
....oRRTTTTRRQo...
...oRRRTTTTRRRQo..
...oRRRRTTRRRRQo..
...oRRRRRRRRRRQo..
...oRRRRRRRRRQQo..
...ooooooooooooo..
""")
_POLO7_FRONT_N0 = (13, 37, """
..ooo.
.oUUTo
.oUUTo
.oUTRo
.oUUUo
..ooo.
""")
_POLO7_FRONT_N1 = (29, 37, """
..oooo..
oTTTTRo.
.oTTRQo.
.oTTRQo.
..oTRRQo
...oUUUo
....oooo
""")
_POLO7_NECK_N0 = (19, 36, """
ooUUUUTTRoo
""")
_POLO7_W = (15, 37, """
...oo......ooooo.
..oUUUTTTTTUUTRo.
..oUUQTTTTTTTTRo.
..oUQQTTTTTTTTRo.
..oURTTTTTTTTRRo.
...oUTTTTTTRRQo..
....oUTTTTTRRQo..
....oUTTTTTRRQo..
....oUTTTTTRRQo..
...oUUTTTTTRRRQo.
...oTTTTTRRRRRQo.
...ooooooTTTRRRo.
.........oRRRRRo.
..........ooooo..
""")
_POLO7_FRONT_W0 = (22, 37, """
.oooo...
.oUUTo..
.oUTRo..
.oUTRo..
..oUUUo.
...ooooo
""")
ITEMS['polo'] = {'S': _POLO7_S, 'E': _POLO7_E, 'N': _POLO7_N, 'W': _POLO7_W}
ITEM_FRONT['polo'] = {'S': [_POLO7_FRONT_S0, _POLO7_FRONT_S1], 'E': [_POLO7_FRONT_E0], 'N': [_POLO7_FRONT_N0, _POLO7_FRONT_N1], 'W': [_POLO7_FRONT_W0]}
_POLO7_NECK_E0 = (20, 35, """
..oUo.....
oUUTo.....
....oTTRRo
""")
_POLO7_NECK_W0 = (20, 36, """
.....To
oTTRRRo
""")
ITEM_NECK['polo'] = {'N': [_POLO7_NECK_N0], 'E': [_POLO7_NECK_E0], 'W': [_POLO7_NECK_W0]}
ITEM_PAL['polo'] = {'Q': '#2a2a48', 'R': '#4a4a78', 'T': '#6a6ca4', 'U': '#9a9cca'}

# ---- THE RAGLAN, round 7 (critic B close to blocking: the light mid-belly and rounded corners a barrel, side on a flat
# box, in grey the sand sleeves at her skin's value, a vest; critic A: a dark smudge mid-chest, the back ringed in shade).
# Facing S the light on the upper-left chest under the seam (rows 41-43), the mid the big plane, the shade the right
# third, a squared hem band across; the mid-chest fold gone. Facing N the lit plane hangs from the neckline between the
# seams (no shade above it), narrowing over the shoulder blades. Side on a shaped relaxed body (the bust, a pixel in under
# it, out over the hip), the light on the upper side under the sleeve's seam, the shade toward the front, the squared band;
# no lit stripe down the back. The sleeves a darker khaki, a value step under her skin's shade in grey.
_RAGLAN7_S = (15, 37, """
..ooooo.....oooo..
.oqqqqo.....oqnmo.
oqqqnnlooooolqnmo.
.oqnnlUUUUUTTlnmo.
..onlUUUTTTTTRlmo.
..oUUUUTTTTRRRRQo.
..oUUTTTTTTTRRRQo.
..oTTTTTTTTTRRRQo.
..oTTTTTTTTRRRRQo.
..oTTTTTTTTRRRRQo.
..oRRRRRRRRRRRRQo.
..ooooooooooooooo.
""")
_RAGLAN7_FRONT_S0 = (10, 37, """
.....oooo
....oqqqn
...oqqqnn
..oqqnnmo
..oqnnmo.
.oqnnmo..
oTUTRo...
oooooo...
""")
_RAGLAN7_FRONT_S1 = (29, 38, """
.qnnmo.
qqnnmmo
oqnnmmo
oqnmmo.
oqnmo..
.oqnmo.
.oqnmo.
oTUUTRo
.ooooo.
""")
_RAGLAN7_E = (17, 37, """
..ooooooo........
..oqqqqnnoooooooo
..oqqnnUUUUTTTTo.
..oqnnUUUTTTTRRo.
..onnUUTTTTTRRQo.
.oUUUTTTTTTRRQo..
.oUTTTTTTTRRRQo..
.oTTTTTTTRRRRQo..
.oTTTTTTTRRRRRQo.
.oTTTTTTRRRRRRQo.
.oRRRRRRRRRRRRQo.
.ooooooooooooooo.
""")
_RAGLAN7_FRONT_E0 = (17, 37, """
....oooooo
....oqqqnl
...oqqqnnl
...oqqnnml
..oqqnnml.
.oqqnnmo..
oTUTRo....
ooooo.....
""")
_RAGLAN7_N = (15, 37, """
..oooo.......oooo.
.oqqqqoooooooqnmo.
.oqqqlUUUUUUUlnmo.
.oqqlUUUUUUUUTlmo.
..olTUUUUUUUURRlo.
..oTTUUUUUUUTRRQo.
..oTTTUUUUUTTRRQo.
..oTTTTUUUTTTRRQo.
..oTTTTTTTTTRRRQo.
..oTTTTTTTTRRRRQo.
..oRRRRRRRRRRRQQo.
..ooooooooooooooo.
""")
_RAGLAN7_FRONT_N0 = (12, 37, """
...ooo.
..oqqno
.oqqqno
.oqqnno
.oqqnmo
..oqnmo
.oqnmo.
.oqnmo.
oTUURo.
.oooo..
""")
_RAGLAN7_FRONT_N1 = (29, 37, """
..oooo...
oqqqnmo..
.oqqnmmo.
.oqnnmmo.
..oqnnmmo
...oqnmmo
...oTUTRo
....ooooo
""")
_RAGLAN7_W = (15, 37, """
.........ooooooo.
..ooooooonqqqqno.
..oUUUUTTlqqqnmo.
..oUUUTTTTlnnmmo.
..oUUTTTTTTlmmQo.
...oUTTTTTTTRRRQo
...oTTTTTTTTRRRQo
...oTTTTTTTRRRRQo
..oTTTTTTTTRRRRQo
..oTTTTTTTRRRRRQo
..oRRRRRRRRRRRRQo
..ooooooooooooooo
""")
_RAGLAN7_FRONT_W0 = (21, 37, """
..ooooo...
.lqqqno...
.lqqnnmo..
.lqqnnmo..
..lqnnmmo.
...oqnnmo.
....oTUTRo
.....ooooo
""")
ITEMS['raglan'] = {'S': _RAGLAN7_S, 'E': _RAGLAN7_E, 'N': _RAGLAN7_N, 'W': _RAGLAN7_W}
ITEM_FRONT['raglan'] = {'S': [_RAGLAN7_FRONT_S0, _RAGLAN7_FRONT_S1], 'E': [_RAGLAN7_FRONT_E0], 'N': [_RAGLAN7_FRONT_N0, _RAGLAN7_FRONT_N1], 'W': [_RAGLAN7_FRONT_W0]}
# the sleeves a value step under her skin's shade in grey (round 6's sand sat on it: a vest): a darker khaki, the light
# warm, the deep a violet brown
ITEM_PAL['raglan'] = {'Q': '#22342c', 'R': '#36584a', 'T': '#56805e', 'U': '#7ca072', 'l': '#34282a', 'm': '#5a4c3c', 'n': '#7a6a52', 'q': '#988468'}

# ---- THE WESTERN, round 7 (critic A BLOCKING facing N: the back yoke's tan triangle a NECKERCHIEF; critic B: the 2 px
# placket snaps speckle, the front yoke in pieces). The back yoke a SHALLOW V, full width over the shoulders, its point
# on row 41 (two to three rows under them), its lower edge a lit seam on the denim with no dark edge under it; a centred
# lit plane under it. Each front yoke one shape from the shoulder to a point over the chest, the collar point's underside
# the yoke's shade (no dark bar); the placket a quiet seam a step down, no snaps; snaps on the cuffs only, one 2 px snap
# each. Told apart by its outline: DEEP FLARED CUFFS standing a pixel or two past the sleeve (a gauntlet; the long tee's
# are narrow, the uniform's plain bands), side on a deep curved tail, the back tail a row under the front's.
_WEST7_S = (15, 37, """
..ooooo.....oooo..
.oqqqUUo...oUTnmo.
oqqqqUUUo.oUTTnmo.
.onnnmmmo.ommmnmo.
..oqnnnnqRqnnmmqo.
...oTqqqTRTqqqRo..
....oUUTTRTTRQo...
....oUTTTRTTRQo...
....oTTTTRTTRQo...
...oTTTTTRTTRRQo..
...oTTTTRRRRRRQo..
...oooTTTRTTTooo..
.....oTTTRTTRo....
......ooooooo.....
""")
_WEST7_FRONT_S0 = (8, 37, """
.......oooo
......oUUUT
.....oUUUTT
....oUUTTRo
....oUTTRo.
...oUTTRo..
.ooRRRRo...
oUUqqTRo...
oTTTTRQo...
.oTRo......
..oo.......
""")
_WEST7_FRONT_S1 = (29, 38, """
.TRRQo..
TTRRQQo.
oTTRQQo.
oTTRQo..
oTRQo...
.oTRQo..
.oTRQo..
.oTRQo..
.oRRRRo.
.oUqqTRo
.oTTRRQo
""")
_WEST7_E = (17, 36, """
....oUU..........
..oooTTo.....ooo.
..oqqqqnnoooooooo
..oqqnnnnqUUTTTo.
..oqnnnnqqUUTTRo.
..oTqqqqqqmmqqRo.
..oUUTTTTTTRRRo..
..oUUTTTTTRRRo...
..oUUTTTTTRRRo...
..oUUTTTTTRRRo...
..oUUTTTTTTRRRo..
..oTTRRRRRRRRRo..
..oTTRooooooRRo..
..oTTRo....oRRo..
..oTRo.....oooo..
..ooo............
""")
_WEST7_FRONT_E0 = (15, 37, """
......ooooo.
......oUUUTo
.....oUUUTTo
.....oUUTTRo
....oUUTTRo.
...oUUTTRo..
.ooRRRRo....
oUUqqTRo....
oTTTRRQo....
.ooo........
""")
_WEST7_N = (15, 37, """
..oooUUUUTTTRRooo.
.oqqqoooooooooqno.
.oqqqnnnnnnnmqqqo.
.oTTTqqqnnqqqTRQo.
..oTTTTTqqTTTRRQo.
...oTTTUUUUUTRQo..
....oTTUUUUTRQo...
....oTTTUUTTRQo...
....oTTTTTTTRQo...
...oTTTTTTTTRRQo..
...oTTTTTTTRRRQo..
...oooTTTTRRRooo..
.....oTTTRRRRo....
......ooooooo.....
""")
_WEST7_FRONT_N0 = (11, 37, """
....ooo.
...oUUTo
..oUUUTo
..oUUTTo
..oUUTRo
...oUTRo
..oUTRo.
..oUTRo.
..oTTRo.
.ooRRRo.
oUqqTRo.
oTTRRQo.
.o......
""")
_WEST7_FRONT_N1 = (29, 37, """
..oooo...
oTTTRQo..
.oTTTRQo.
.oTTRRQo.
..oTTRRQo
...oTRRQo
...oQQQQo
...oTqqRo
...oTRRQo
""")
_WEST7_NECK_N0 = (20, 36, """
ooooooooo
""")
_WEST7_W = (15, 36, """
...........UUo...
...ooo.....oTToo.
..ooooooonnqqqqo.
..oTUUqqqnnnnmmo.
..oUUqnnnnnnnmmo.
..oUqmmmqqqqqqTo.
...oUURTTTTTRRQo.
....oUTTTTTTRRQo.
....oUTTTTTTRRQo.
....oUTTTTTTRRQo.
...oUUTTTTTTRRQo.
...oTRRRRRRRRRQo.
...oTTooooooTTQo.
...oTTo....oTTQo.
...oooo.....oTQo.
.............ooo.
""")
_WEST7_FRONT_W0 = (21, 37, """
..ooooo.....
..oUUUTo....
..oUUTTRo...
..oUTTTRo...
...oUTTRRo..
....oUTTRo..
.....oRRRRoo
.....oUqqTRo
.....oTTRRQo
.........ooo
""")
ITEMS['western'] = {'S': _WEST7_S, 'E': _WEST7_E, 'N': _WEST7_N, 'W': _WEST7_W}
ITEM_FRONT['western'] = {'S': [_WEST7_FRONT_S0, _WEST7_FRONT_S1], 'E': [_WEST7_FRONT_E0], 'N': [_WEST7_FRONT_N0, _WEST7_FRONT_N1], 'W': [_WEST7_FRONT_W0]}
ITEM_NECK['western'] = {'N': [_WEST7_NECK_N0]}
ITEM_PAL['western'] = {'Q': '#1e2438', 'R': '#34446a', 'T': '#586e9a', 'U': '#7e96bc', 'l': '#4a3626', 'm': '#7e6446', 'n': '#a8885e', 'q': '#d8c49a'}

# ---- THE UNIFORM, round 7 (critic B BLOCKING facing N: a full-width lit rectangle under a dark band, a panel or a pack;
# critic A: the flap bars stripe the front, a dark ring on the chest facing W, at night close to her trousers). Facing N a
# centred, rounded lit plane across the shoulder blades (6-7-5-3 px) a row under the collar's edge. The pocket flaps two
# separate boxes in the olive, a lit top over a mid line (no dark bars; side on the same, no ring); the placket a quiet
# seam. The epaulette facing S a 2-row strap whose end stands a pixel past the shoulder (a squared shoulder in the
# outline, where the western's slopes); no 1 px buttons on the straps or cuffs. The olive a step lighter.
_UNIF7_S = (15, 37, """
..ooooo.....oooo..
.oTTUUUo...oUUTRo.
oUTTTUUUo.oUUTTRo.
.oTTTUUUTRTUUUTRo.
..oUTRRRTRTRRRTRo.
..oUTTTTTRTTTTTRo.
..oTTTTTTRTTTRRQo.
..onnnnnnqqnnnmmo.
..ommmmmmqqmmmmlo.
..oUTTTTTTTTRRRQo.
.oTTTTTTTTTTRRRQQo
.oRRRRRRRRRRRRQQQo
..ooooooooooooooo.
""")
_UNIF7_FRONT_S0 = (9, 37, """
....oooooo
...oUUUUUT
...oTTTTTT
...oRRTTRo
...oUTTRo.
..oUTTRo..
.oQQQQo...
oUTTTRo...
oTTTRQo...
.oo.......
""")
_UNIF7_FRONT_S1 = (29, 38, """
.TRRQo.
TTRRQQo
oTTRQQo
oTTRQo.
oTRQo..
.oTRQo.
.oTRQo.
.oTRQo.
.oQQQo.
.oTTTRo
.oTRRQo
""")
_UNIF7_E = (17, 36, """
....oUU..........
..oooTTo.....ooo.
..oUUUUTTTTTUUUo.
..oUUUTTTTTTTUQo.
..oUUTTTTTTTTTTo.
..oUUTTTTTTUUUTo.
..oUUTTTTTTRRRo..
.oUUTTTTTTRRRRo..
..onnnnnnnnqqo...
..ommmmmmmmqqo...
.oTTTTTTTTTRRQo..
oTTTTTTTTTTRRQQo.
oRRRRRRRRRRRQQQo.
.oooooooooooooo..
""")
_UNIF7_FRONT_E0 = (16, 36, """
....oooooo.
....oUUUUUo
.....oRRRTo
....oUUUTTo
....oUUTTRo
...oUUTTRo.
..oUUTTRo..
.oQQQQo....
oUTTTRo....
oTTRRQo....
.oo........
""")
_UNIF7_N = (15, 37, """
..oooUUUUTTTRRooo.
.oTTToooooooooTRo.
.oTTTTTTTTTTTRRQo.
.oTTTTUUUUUUTRRQo.
..oTTUUUUUUUTRRQo.
...oTTUUUUUTTRRQo.
...oTTTUUUTTTRRQo.
...onnnnnnnnnnmmo.
...ommmmmmmmmmmlo.
..oTTTTTTTTTTRRQo.
.oTTTTTTTTTTTRRQQo
.oRRRRRRRRRRRRQQQo
..ooooooooooooooo.
""")
_UNIF7_FRONT_N0 = (12, 37, """
...ooo.
..oUUTo
.oUUUTo
.oUUTTo
.oUUTRo
..oUTRo
.oUTRo.
.oUTRo.
.oTTRo.
.oQQQo.
oTTTRo.
oTRRQo.
""")
_UNIF7_FRONT_N1 = (29, 36, """
.oooooo..
.oUUUUUo.
oRRRRRQo.
.oTTTRQo.
.oTTRRQo.
..oTTRRQo
...oTRRQo
...oQQQQo
...oTTTRo
...oTRRQo
""")
_UNIF7_NECK_N0 = (20, 36, """
ooooooooo
""")
_UNIF7_W = (15, 37, """
...oo......ooooo.
..oUUUTTTTTUUTRo.
..oUUTTTTTTTTTRo.
..oUUUTTTTTTTTRo.
..oRRRTTTTTTTRRo.
..oUTTTTTTTTRRQo.
..oUUTTTTTTTRRQo.
...oqqnnnnnnnmo..
...oqqmmmmmmmlo..
..oUTTTTTTTRRRQo.
.oUTTTTTTTTRRRQQo
.oTRRRRRRRRRRQQQo
..oooooooooooooo.
""")
_UNIF7_FRONT_W0 = (21, 37, """
..oooooo...
..oUUUUUo..
..oTTTRo...
..oUTTTTo..
...oUTTRRo.
....oUTTRo.
.....oQQQQo
.....oUTTRo
.....oTRRQo
.........o.
""")
ITEMS['uniform'] = {'S': _UNIF7_S, 'E': _UNIF7_E, 'N': _UNIF7_N, 'W': _UNIF7_W}
ITEM_FRONT['uniform'] = {'S': [_UNIF7_FRONT_S0, _UNIF7_FRONT_S1], 'E': [_UNIF7_FRONT_E0], 'N': [_UNIF7_FRONT_N0, _UNIF7_FRONT_N1], 'W': [_UNIF7_FRONT_W0]}
ITEM_NECK['uniform'] = {'N': [_UNIF7_NECK_N0]}
# the olive a step lighter (round 6's sat on her plum trousers by moonlight, only the belt between them): its median, the
# shade step, 0.05 over the trousers' at night and still 0.13 under her skin's shade from behind
ITEM_PAL['uniform'] = {'Q': '#2e3220', 'R': '#585e34', 'T': '#7c8248', 'U': '#a4a866', 'l': '#1e140e', 'm': '#36241a', 'n': '#523826', 'q': '#c8a050'}


# ======================================================================================================================
# ROUND 8 (P1 B5). Round 7's verdict: the TURTLENECK (critic A 6.0, B 6.0) and the UNIFORM (A 6.0, B 5.0) passed against the
# bar (the best hidden top less 0.5: A 6.0, B 5.0) and are locked at round 7 (locked/clothes_turtleneck_r7,
# clothes_uniform_r7). The POLO, the RAGLAN and the WESTERN (BLOCKED in critic A facing N: the back yoke a band across the
# shoulders) are redrawn on both critics' findings; round 7's drawings stay as '<id>_r7', the critic's context. And three
# new tops, round 1 of each: the BLOUSE, the PINAFORE and the ROBE.
# Shared notes (round 8 rulings): every back's light falls from the SCREEN-LEFT SHOULDER BLADE (the light top left), open
# to the left shoulder and the left edge, fading into the shade on the right and the lower back; never a centred oval or
# a dome ringed in shade, and each top's back its own shape. (Measured: Sun Haven's 86 small backs centre their light at
# 0.40 of the height, but on 84 of them it reaches a side edge and on 62 the top two rows: their light is never ringed.)
for _g in ('polo', 'raglan', 'western'):
    ITEMS[_g + '_r7'], ITEM_FRONT[_g + '_r7'] = ITEMS[_g], ITEM_FRONT[_g]
    ITEM_PAL[_g + '_r7'], ITEM_SLOT[_g + '_r7'] = ITEM_PAL[_g], ITEM_SLOT[_g]
    if _g in ITEM_NECK:
        ITEM_NECK[_g + '_r7'] = ITEM_NECK[_g]
    GAME_ID[_g + '_r7'] = _g

# ---- THE POLO, round 8 (critic B's first fix: end the sleeves at MID UPPER ARM in a band that FLARES out, off the shirt
# facing S and the tee side on; critic A: the back's hard-edged shield a panel). The sleeve fitted from the shoulder to mid
# upper arm, then a 2-row band, its lit top row standing a pixel past the sleeve on the outer side and its underside a
# pixel further, over an outline row: a bell at the sleeve's end (the tee's stub is straight, the shirt's reaches the
# elbow). Side on the band stands a pixel past her back. Facing N the light falls from the screen-left shoulder blade, open
# to the shoulder and the left edge, fading down and to the right into the shade step; the collar, the standing collar
# side on and the back hem two rows lower kept from round 7.
_POLO8_FRONT_S0 = (10, 37, """
.....oooo
....ooUTT
..oooUTTR
.oUUUUUUo
oTTTRRRQo
.ooooooo.
""")
_POLO8_FRONT_S1 = (29, 38, """
.TRRQo...
TTTRQQoo.
.oUUUUUUo
.oTRRRRQo
..oooooo.
""")
_POLO8_FRONT_E0 = (16, 37, """
.....oooo.
.....oUTTo
...oooUTRo
..oUUUUUUo
.oTTTRRRQo
..ooooooo.
""")
_POLO8_FRONT_W0 = (22, 37, """
.oooo......
.oUTTo.....
.oUTRoooo..
.oUUUUUUUo.
.oTTRRRRRQo
..oooooooo.
""")
_POLO8_N = (15, 37, """
..oooUUUUUTTTRooo.
.oTTTQQQQQQQQQTRo.
.oUUUUUUTTTTTTRQo.
.oUUUUUUUTTTTTRQo.
..oUUUUUUTTTTRRQo.
...oUUUUTTTTRRQo..
....oUTTTTRRRQo...
....oTTTTRRRRQo...
....oTTTRRRRRQo...
...oTTTRRRRRRRQo..
...oTTRRRRRRRRQo..
...oTRRRRRRRRRQo..
...oRRRRRRRRRQQo..
...ooooooooooooo..
""")
_POLO8_FRONT_N0 = (12, 37, """
...ooo.
..oUUTo
..oUUTo
..oUTRo
oUUUUTo
.oooooo
""")
_POLO8_FRONT_N1 = (29, 37, """
..oooo...
oTTTTRo..
.oTTRQoo.
.oUUUUUUo
..oTRRRQo
...ooooo.
""")
ITEMS['polo'] = dict(ITEMS['polo_r7'], N=_POLO8_N)
ITEM_FRONT['polo'] = {'S': [_POLO8_FRONT_S0, _POLO8_FRONT_S1], 'E': [_POLO8_FRONT_E0], 'N': [_POLO8_FRONT_N0, _POLO8_FRONT_N1],
                      'W': [_POLO8_FRONT_W0]}

# ---- THE RAGLAN, round 8 (critic A: in grey the khaki and the green ONE value, the seam gone, a plain long-sleeve tee;
# facing W the body a flat wedge with a pointed bust; critic B: at night the seam vanishes). The khaki a full step BELOW
# the green's mid (its base on the green's shade step, its light under the green's mid), so the sleeves read darker than
# the body in grey and by moonlight, and stay far under her skin. Facing N the light falls from the screen-left shoulder
# blade into the panel's shade on the right and the lower back (round 7 hung it centred from the neckline). Facing W the
# body rounded: the bust a curve over a shade row under it, the waist in a pixel, the hip out, the back plane lit at the
# shoulder blade and fading down.
_RAGLAN8_N = (15, 37, """
..oooo.......oooo.
.oqqqqoooooooqnmo.
.oqqqlUUUUTTTlnmo.
.oqqlUUUUTTTTRlmo.
..olUUUUUTTTTRRlo.
..oUUUUTTTTTRRRQo.
..oUUUTTTTTRRRRQo.
..oUTTTTTTRRRRRQo.
..oTTTTTTRRRRRRQo.
..oTTTTTRRRRRRRQo.
..oRRRRRRRRRRRQQo.
..ooooooooooooooo.
""")
ITEMS['raglan'] = dict(ITEMS['raglan_r7'], N=_RAGLAN8_N)
ITEM_FRONT['raglan'] = dict(ITEM_FRONT['raglan_r7'])
ITEM_PAL['raglan'] = {'Q': '#22342c', 'R': '#36584a', 'T': '#56805e', 'U': '#7ca072',
                      'l': '#1e1a1a', 'm': '#382e2a', 'n': '#54483a', 'q': '#726246'}
_RAGLAN8_W = (15, 37, """
.........ooooooo.
...oooooonqqqqno.
..oUUUUTTlqqqnmo.
..oUUUTTTTlnnmno.
..oTTTTTTTTlmmQo.
...oRRTTTTTTRRRQo
...oTTTTTTTTRRRQo
...oTTTTTTTRRRRQo
..oUTTTTTTTRRRRQo
..oTTTTTTTRRRRRQo
..oRRRRRRRRRRRRQo
..ooooooooooooooo
""")
# the sleeve's top lit along her bob (by moonlight the khaki's shade sat on the hair's dark strands)
_RAGLAN8_FRONT_W0 = (21, 37, """
..ooooo...
.lqqqqo...
.lqqqqqo..
.lqqnqqo..
..lqnnnno.
...oqnnmo.
....oTUTRo
.....ooooo
""")
ITEMS['raglan']['W'] = _RAGLAN8_W
ITEM_FRONT['raglan']['W'] = [_RAGLAN8_FRONT_W0]

# ---- THE WESTERN, round 8 (critic A BLOCKING facing N: the back yoke a 2-3 px strip, a BAND across the shoulders at 1x;
# critic B close to blocking: the front yoke a tan BAR across the chest). Facing N the back yoke a V PLANE over the full
# width of the shoulders, two rows deep at the sides and five at the centre, lit from the left (its light, its base, its
# shade across), its lower edge a seam in the denim's own shade step under it (never a dark line: round 6's neckerchief);
# under it the denim lit from the screen-left shoulder blade. Each cuff's snap one dot inside the cuff.
_WEST8_N = (15, 37, """
..oooUUUUTTTRRooo.
.oqqqoooooooooqno.
.oqqqqqqqqnnnnmmo.
.oqqqqqqnnnnnmmmo.
..oRRRqqnnnnmRRQo.
...oUURRnnmRRRQo..
....oUUTRmRTRQo...
....oUTTTRTTRQo...
....oTTTTTTRRQo...
...oTTTTTTRRRRQo..
...oTTTTTRRRRRQo..
...oooTTTRRRRooo..
.....oTTRRRRRo....
......ooooooo.....
""")
_WEST8_FRONT_S0 = (8, 37, """
.......oooo
......oUUUT
.....oUUUTT
....oUUTTRo
....oUTTRo.
...oUTTRo..
.ooRRRRo...
oUUTqTRo...
oTTTTRQo...
.oTRo......
..oo.......
""")
_WEST8_FRONT_S1 = (29, 38, """
.TRRQo..
TTRRQQo.
oTTRQQo.
oTTRQo..
oTRQo...
.oTRQo..
.oTRQo..
.oTRQo..
.oRRRRo.
.oUTqTRo
.oTTRRQo
""")
_WEST8_FRONT_E0 = (15, 37, """
......ooooo.
......oUUUTo
.....oUUUTTo
.....oUUTTRo
....oUUTTRo.
...oUUTTRo..
.ooRRRRo....
oUUTqTRo....
oTTTRRQo....
.ooo........
""")
_WEST8_FRONT_N0 = (11, 37, """
....ooo.
...oUUTo
..oUUUTo
..oUUTTo
..oUUTRo
...oUTRo
..oUTRo.
..oUTRo.
..oTTRo.
.ooRRRo.
oUTqTRo.
oTTRRQo.
.o......
""")
_WEST8_FRONT_N1 = (29, 37, """
..oooo...
oTTTRQo..
.oTTTRQo.
.oTTRRQo.
..oTTRRQo
...oTRRQo
...oQQQQo
...oTTqRo
...oTRRQo
""")
_WEST8_FRONT_W0 = (21, 37, """
..ooooo.....
..oUUUTo....
..oUUTTRo...
..oUTTTRo...
...oUTTRRo..
....oUTTRo..
.....oRRRRoo
.....oUTqTRo
.....oTTRRQo
.........ooo
""")
ITEMS['western'] = dict(ITEMS['western_r7'], N=_WEST8_N)
ITEM_FRONT['western'] = {'S': [_WEST8_FRONT_S0, _WEST8_FRONT_S1], 'E': [_WEST8_FRONT_E0], 'N': [_WEST8_FRONT_N0, _WEST8_FRONT_N1],
                         'W': [_WEST8_FRONT_W0]}
# the front: no tan bar across the chest. Each front yoke is the denim itself, its edge a tan seam line (piping) from the
# armhole down to a point two rows lower than round 7's, beside the placket (facing S) or at the front edge (side on); the
# collar points' undersides in the denim's shade. Side on the back yoke a plane deepest at the back's edge, its lower edge
# a seam in the denim's shade; no tan flecks on the front.
_WEST8_S = (15, 37, """
..ooooo.....oooo..
.oqqqUUo...oUTnmo.
oqqUUUUUo.oUUTTmo.
.oqUUTRRo.oRRTTno.
..oqqUUUTRTTTnnRo.
...oUqUUTRTTnRRo..
....oUqTTRTnRQo...
....oUTqqRnTRQo...
....oTTTTRTTRQo...
...oTTTTTRTTRRQo..
...oTTTTRRRRRRQo..
...oooTTTRTTTooo..
.....oTTTRTTRo....
......ooooooo.....
""")
_WEST8_E = (17, 36, """
....oUU..........
..oooTTo.....ooo.
..oqqqqnnoooooooo
..oqqnmmUqUUTTTo.
..oqnnmRTTqUTTRo.
..onmRTTTTTqUTRo.
..oRUTTTTTTqURo..
..oUUTTTTTRRqo...
..oUUTTTTTRRRo...
..oUUTTTTTRRRo...
..oUUTTTTTTRRRo..
..oTTRRRRRRRRRo..
..oTTRooooooRRo..
..oTTRo....oRRo..
..oTRo.....oooo..
..ooo............
""")
_WEST8_W = (15, 36, """
...........UUo...
...ooo.....oTToo.
..ooooooonnqqqqo.
..oTUUUUqUqqnnmo.
..oUUUUqTTRnnmmo.
..oUUUqTTTTRRmmo.
...oUUqTTTTTRRQo.
....oqTTTTTTRRQo.
....oUTTTTTTRRQo.
....oUTTTTTTRRQo.
....oUTTTTTTRRQo.
...oUUTTTTTTRRQo.
...oTRRRRRRRRRQo.
...oTTooooooTTQo.
...oTTo....oTTQo.
...oooo.....oTQo.
.............ooo.
""")
ITEMS['western'] = {'S': _WEST8_S, 'E': _WEST8_E, 'N': _WEST8_N, 'W': _WEST8_W}

# ---- THE BLOUSE, round 1 (new; id 'blousetop', since 'blouse' in a look is her own sample blouse; GAME_ID 'blouse'; today's pl_top_blouse: long sleeves, a soft collar in a second colour, hip length). Worn
# with her trousers and boots. Told apart by its outline: a PEPLUM (fitted at the waist, flaring two pixels each side over
# her hips to a lit band two rows under the long tee's hem, front and back side on); the SLEEVES PUFF at the middle of the upper arm (a pixel or two
# past the arm, past her back side on), gather in under the puff, fit the forearm and end in a RUFFLE at the wrist that
# flares a pixel each side (the long tee's sleeve is straight to a narrow cuff, the sweater's billows at the forearm into a
# rib, the western's gauntlet is a flared cuff with no puff above). A ROUNDED FLAT COLLAR in the trim ramp ('top2', l m n
# q): from the front two rounded lobes parting under the chin, side on one lobe on the chest, from behind a crescent round
# the nape, deepest at the centre (never a band across the shoulders). Two soft gathers under the collar, one each side,
# each a lit ridge with its valley beside it, and one pleat in the peplum. The back lit from the screen-left shoulder blade.
_BLOUSE_S = (15, 37, """
..ooooo.....oooo..
.oUUqqno....oqnmo.
oUUoqqnnmoqqnmoRo.
.oUUonnmoTonmoRRo.
..oUUoooTTTooTRQo.
...oUTURTTTURRQo..
...oTTURTTTTRRQo..
...oTTTRTTTTRRQo..
...oTTTTTTTRRRQo..
..oUTTTTTTTTRRRQo.
..oUTTRTTTTTRRRQo.
.oUTTTRTTTTTRRRQQo
.oUTTTRTTTTRRRRRQo
.oUUUURUUUURUURRQo
..ooooooooooooooo.
""")
_BLOUSE_FRONT_S0 = (9, 37, """
......oooo
....ooUUUT
...oUUUUTT
..oUUUTTRo
..oUTTRRo.
...oRRRo..
..oUTRo...
.oUTTRo...
oqnqnqo...
onoo......
.o........
""")
_BLOUSE_FRONT_S1 = (29, 38, """
.TTRRQo..
TTTRRRQo.
oTTRRRQo.
oTRRRQo..
.oRRQo...
.oRRQo...
.oRRQo...
.oRRQo...
.oRRQoo..
.onqnqno.
onqnqnqo.
""")
_BLOUSE_E = (17, 37, """
..ooooooo........
..oqqqqnnoooooooo
..oUUUTTToqqnnmo.
..oUUTTTTToqnnmo.
..oUUTTTTTTooooo.
..oUUTTTTTRRRRo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
.oUUTTTTTTRRRRQo.
.oUTTRTTTTTRRRQo.
oUUTTRTTTTTRRRRQo
oUTTTRTTTTRRRRRQo
oUUUURUUUURUURRQo
.ooooooooooooooo.
""")
_BLOUSE_FRONT_E0 = (17, 37, """
....ooooo.
...oUUUUTo
.oUUUUUTTo
.oUUUUTTRo
..oUTTRRo.
...oRRRo..
..oUTRo...
.oUTTRo...
oqnqnqo...
ono.......
.o........
""")
_BLOUSE_N = (15, 37, """
..oooo.......oooo.
.oUUUUoooooooTRRo.
.oUoqqqqnnnnmmoRo.
.oUUoqqnnnnmmoRQo.
..oUUoonnmmooTRQo.
...oUUUooooTTRQo..
...oUUUTTTTTRRQo..
...oUUTTTTTRRRQo..
...oUTTTTTRRRRQo..
..oUTTTTTTRRRRRQo.
..oTTTTTTRRRRRRQo.
.oUTTTTTTRRRRRRQQo
.oTTTTTTRRRRRRRRQo
.oUUUURUUURRRRRRQo
..ooooooooooooooo.
""")
_BLOUSE_FRONT_N0 = (11, 37, """
....ooo.
...oUUTo
..oUUUTo
.oUUUTTo
.oUUTTRo
.ooooRRo
...oURo.
...oUTo.
...oTRo.
..ooTRo.
.oqnqno.
.onqnqo.
""")
_BLOUSE_FRONT_N1 = (29, 37, """
..oooo...
oTTTTRoo.
.oTTTRRQo
.oTTRRRQo
..oTRRRQo
....oRRRo
....oTRQo
....oqnqo
....onqno
""")
_BLOUSE_W = (15, 37, """
.........ooooooo..
..oooooooqqqnnmo..
..oqqnnoTTTTRRQo..
..oqnnmoTTTTRRQo..
..oooooUTTTTRRQo..
...oRRRTTTTTRRQo..
...oUUTTTTTRRRQo..
...oUUTTTTTRRRQo..
...oUUTTTTTRRRQo..
..oUUTTTTTTRRRRQo.
..oUTTRTTTTTRRRQo.
.oUUTTRTTTTTRRRRQo
.oUTTTRTTTTRRRRRQo
.oUUUURUUUURUURRQo
..ooooooooooooooo.
""")
_BLOUSE_FRONT_W0 = (22, 37, """
.ooooo.....
oUUUTTo....
oUUTTTTRRo.
oUTTTTRRRo.
.oUTTRRRo..
...oRRRo...
....oTRRo..
....oTTRRo.
.....oqnqno
........ono
.........o.
""")
ITEMS['blousetop'] = {'S': _BLOUSE_S, 'E': _BLOUSE_E, 'N': _BLOUSE_N, 'W': _BLOUSE_W}
ITEM_FRONT['blousetop'] = {'S': [_BLOUSE_FRONT_S0, _BLOUSE_FRONT_S1], 'E': [_BLOUSE_FRONT_E0],
                        'N': [_BLOUSE_FRONT_N1, _BLOUSE_FRONT_N0], 'W': [_BLOUSE_FRONT_W0]}
ITEM_SLOT['blousetop'] = ('top', 'pl_top_blouse', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4}),
                                                 'top2': ('top2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})})
# celadon (a cool grey-green, hue 150-170) with a cream collar; the collar's shade a warm stone
ITEM_PAL['blousetop'] = {'Q': '#2a3a40', 'R': '#46645e', 'T': '#6e9082', 'U': '#9cbaa4',
                      'l': '#4a3c3a', 'm': '#9a8a7c', 'n': '#cfc2aa', 'q': '#efe6d0'}
GAME_ID['blousetop'] = 'blouse'

# ---- THE PINAFORE, round 1 (new; today's pl_top_pinafore: a bib and straps over a long-sleeved top, the straps crossed on
# the back, a skirt to the boot tops). Worn with her trousers and boots, the skirt over the trousers. Two ramps: the
# pinafore's cloth (Q R T U: the bib, the straps, the skirt) and the blouse under it (l m n q, 'top2'), so the game
# recolours the two apart. Told apart by its outline: a PLEATED SKIRT from the waist to under the knee (three box pleats, a
# lit hem band over a deep row, notched at the pleats), past her legs by four pixels each side; short PUFFED sleeves on the
# blouse, bulging past the arm and gathered into a band at mid upper arm. Facing S a square bib from the bust to the waist,
# its top edge an outline over the blouse, two 2 px straps up over the shoulders; side on the bib's panel at the chest front,
# its strap over the shoulder and down the back; facing N the straps CROSS on the back from the shoulders to the waist, the
# blouse lit from the screen-left shoulder blade between them. The value design (a dark pinafore over a light blouse) as the
# study's bib and straps read at this density.
_PINA_S = (13, 37, """
....ooooo.....oooo.....
...oqqUTo.....oTRmo....
..oqqnUTnooooonTRmo....
...oqnUTqqqnnnmTRmo....
....onUToooooooTRmo....
.....oUUUUUTTTTRRo.....
.....oUTTTTTTTRRQo.....
.....oTTTTTTTRRRQo.....
.....oTTTTTTRRRRQo.....
....oRRRRRRRRRRRRQo....
....oTURTUTRTTTRRQo....
...oTTURTUTRTUTRTRQo...
...oTTURTUTRTTTRRRQo...
..oTTTURTUTRTTTRTRRQo..
..oTTTURTUTRTTTRTRRQo..
.oTTTTURTUTRTTTRTRRRQo.
.oUUUUURUUURUUURTTTRQo.
..oRRRRoRRRoRRRoQQQQo..
...oooo.ooo.ooo.oooo...
""")
_PINA_FRONT_S0 = (10, 37, """
.....oooo
...ooqqqn
..oqqqqnn
.oqqqnnmo
.ommmmlo.
..oooooo.
""")
_PINA_FRONT_S1 = (29, 38, """
.qnnmo..
qqnnnmoo
oqnnnmmo
.ommmmlo
..ooooo.
""")
_PINA_E = (13, 37, """
......ooooooo..........
......onnUTnnoooooooo..
......onUTqUTqqqqnno...
......oUTnnqUTqqnnmo...
......oUTnnnmUTooooo...
......oTRnnmmoUUTTo....
......oTRmmmmoUTTRo....
......oTRmmmmoTTTRo....
......oTRmmmmoTTRRo....
.....oRRRRRRRRRRRRQo...
.....oTURTTURTTTRRQo...
....oTTURTTURTTTRRRQo..
....oTTURTTURTTTRRRQo..
...oTTTURTTURTTTRRRRQo.
...oTTTURTTURTTTRRRRQo.
..oTTTTURTTURTTTRRRRQo.
..oUUUUURUUURUUUTTTRQo.
...oRRRRoRRRoRRRRQQQo..
....oooo.ooo.ooooooo...
""")
_PINA_FRONT_E0 = (17, 37, """
....ooooo.
...oqqqqno
.oqqqqnnno
.oqqqnnmmo
..ommmmlo.
...ooooo..
""")
_PINA_W = (14, 37, """
..........ooooooo......
..oooooooonnUTnno......
...oqqqnnnUTnUTmo......
...oqqnnnUTnnmTRo......
...oooooUTnnnmTRo......
....oUUTTonnmmTRo......
....oUTTRommmmTRo......
....oTTTRommmmTRo......
....oTTRRommmmTRo......
...oRRRRRRRRRRRRQo.....
...oTURTTURTTTRRQo.....
..oTTURTTURTTTRRRQo....
..oTTURTTURTTTRRRQo....
.oTTTURTTURTTTRRRRQo...
.oTTTURTTURTTTRRRRQo...
oTTTTURTTURTTTRRRRRQo..
oUUUUURUUURUUUTTTRRQo..
.oRRRRoRRRoRRRRQQQQo...
..oooo.ooo.oooooooo....
""")
_PINA_FRONT_W0 = (22, 37, """
.ooooo....
oqqqnno...
oqqqnnnmmo
oqqnnnmmmo
.ommmmmlo.
..oooooo..
""")
_PINA_N = (13, 37, """
....oooo.......oooo....
...oqqUTooooooooTRmo...
...oqqqUTqqnnnTRmmo....
...oqqqqUTqnnTRnmmo....
....oqqqqUTnTRnmmlo....
.....oqqnnUTRnmmlo.....
.....oqnnnRUTmmmlo.....
.....onnnTRmTRmmlo.....
.....onmTRmmmTRllo.....
....oRRRRRRRRRRRRQo....
....oTURTUTRTTTRRQo....
...oTTURTUTRTUTRTRQo...
...oTTURTUTRTTTRRRQo...
..oTTTURTUTRTTTRTRRQo..
..oTTTURTUTRTTTRTRRQo..
.oTTTTURTUTRTTTRTRRRQo.
.oUUUUURUUURUUURTTTRQo.
..oRRRRoRRRoRRRoQQQQo..
...oooo.ooo.ooo.oooo...
""")
_PINA_FRONT_N0 = (12, 37, """
...ooo.
..oqqno
.oqqqno
oqqnnmo
.ommmlo
..oooo.
""")
_PINA_FRONT_N1 = (29, 37, """
..oooo...
oqqnnmoo.
.oqnnnmmo
.oqnnmmmo
..ommmmlo
...ooooo.
""")
ITEMS['pinafore'] = {'S': _PINA_S, 'E': _PINA_E, 'N': _PINA_N, 'W': _PINA_W}
ITEM_FRONT['pinafore'] = {'S': [_PINA_FRONT_S0, _PINA_FRONT_S1], 'E': [_PINA_FRONT_E0], 'N': [_PINA_FRONT_N0, _PINA_FRONT_N1],
                          'W': [_PINA_FRONT_W0]}
ITEM_SLOT['pinafore'] = ('top', 'pl_top_pinafore', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4}),
                                                     'top2': ('top2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})})
# a bottle green pinafore (hue 140, its deep a blue-green) over a chalky blue-grey blouse a step under her skin's shade
ITEM_PAL['pinafore'] = {'Q': '#142a22', 'R': '#22402e', 'T': '#325c3c', 'U': '#507c4c',
                        'l': '#2e3442', 'm': '#566478', 'n': '#8090a4', 'q': '#b2bccb'}

# ---- THE ROBE, round 1 (new; today's pl_top_robe: long, a wrap front, a sash, wide sleeves). A dressing gown, CLOSED AND
# BELTED, worn alone over her bare base (it reaches her shins: her bare shins and feet under it, as the nightgown's). Two
# ramps: the robe's cloth (Q R T U) and a trim (l m n q, 'top2': the shawl collar, the sash, the cuffs). Told apart by its
# outline: MID-CALF (between the dress's knee and the nightgown's ankle), an A-line from the sash; WIDE SLEEVES (on the bent
# arm a drape hanging under the forearm, on the hanging arm a bell a pixel or two past the arm each side over a trim cuff);
# the SASH two rows across the waist, a knot to the right of centre and its tails hanging to the thigh. The wrap: a shawl
# collar along both edges of a V that shows only her neck and the skin above her camisole (never the camisole), the left
# front crossing over the right and running down to the sash, the front edge a lit trim line down the skirt below the
# tails. From behind the collar a band round the neck, the sash across, the back lit from the screen-left shoulder blade.
_ROBE_S = (12, 37, """
.....ooooo.....oooo.....
....oUUUqq.....nmTRo....
...oUUUTTqq...nmTTRo....
....oUUTTTqq.nmTTRRo....
.....oUTTTTqqRTTTRQo....
......oUTTTTqqRTRQo.....
.....oUTTTTTTqnRRQo.....
.....oqqqnnnoqqnonmo....
.....onnnmmmoqnmomlo....
.....oUTTTTToqnmoRRo....
.....oUTTTTToqnmoRRo....
....oUUTTTTToqnmoTRRo...
....oUTTTTTToqomoTRRo...
....oTTTTTTTToToTTRRo...
....oTTTTTTTTTqRTRRRo...
...oTTTTTTTTTTqRTTRRQo..
...oTTTTTTTTTTqRTTRRQo..
...oTTTTTTTTTTqRTTRRQo..
...oRRRRRRRRRRnQRRRRQo..
....ooooooooooooooooo...
""")
_ROBE_FRONT_S0 = (8, 37, """
.......oooo
......oUUUT
.....oUUUTT
....oUUTTTR
...oUUTTTRo
..oUUTTTRo.
.oUTTTTRo..
.oUTTTRqqo.
oUTTTRRnqo.
oTTRo......
.oTRRo.....
..oRo......
...o.......
""")
_ROBE_FRONT_S1 = (28, 38, """
..TRRQo...
.TTRRQQo..
.oTRRRQo..
.oTRRRQo..
.oTRRQo...
..oTRRQo..
..oTRRQo..
.oTTRRRQo.
oTTRRRRRQo
oqqqnnnnmo
.oqnnnnmo.
..o.......
""")
_ROBE_E = (13, 37, """
......ooooooo.........
......oUUUUTToooooooo.
......oUUUTTTUUTqqno..
......oUUTTTTTTTqnmo..
......oUUTTTTTTRqnmo..
......oUTTTTTRRRqno...
......oUTTTTTRRRqnoo..
.....oqqqnnnnnmmoqqno.
.....onnnmmmmmlloqnmo.
.....oUTTTTTTRRRoqnmo.
.....oUTTTTTTRRRRoqno.
....oUUTTTTTTRRRRQoqno
....oUTTTTTTTRRRRQoqno
...oTTTTTTTTTRRRRRQoqo
...oTTTTTTTTTRRRRRQoo.
..oTTTTTTTTTTRRRRRRQo.
..oTTTTTTTTTTRRRRRRQo.
..oTTTTTTTTTTRRRRRRQo.
..oRRRRRRRRRRRRRRRRQo.
...ooooooooooooooooo..
""")
_ROBE_FRONT_E0 = (16, 37, """
.....ooooo.
.....oUUUTo
....oUUUTTo
...oUUUTTRo
..oUUTTTRo.
.oUUTTTRo..
oUUTTTRo...
oUTTTRRo...
oTTRnqqo...
oTTRo......
.oRRo......
..oRo......
...o.......
""")
_ROBE_W = (13, 37, """
...........ooooooo....
....oooooooTTTRRQo....
....oqqnUUTTTTRRQo....
....oqnmUTTTTTRRQo....
....oqnmTTTTTTRRQo....
.....oqnRTTTTTRRQo....
...oooqnUTTTTTRRQo....
..oqqnoqqnnnnnmmmlo...
..oqnmonnmmmmmllllo...
..oqnmoUTTTTTRRRRQo...
...oqnoUTTTTTTRRRRo...
..oqnoUUTTTTTTRRRRQo..
..oqnoUTTTTTTTRRRRQo..
..oqoUTTTTTTTTTRRRRQo.
...ooUTTTTTTTTTRRRRQo.
...oUTTTTTTTTTRRRRRRQo
...oUTTTTTTTTTRRRRRRQo
...oUTTTTTTTTTRRRRRRQo
...oRRRRRRRRRRRRRRRRQo
....ooooooooooooooooo.
""")
_ROBE_FRONT_W0 = (22, 37, """
.ooooo.....
oUUUTo.....
oUUTTTo....
oUTTTTTo...
.oUTTTTTo..
..oUTTTTRo.
...oUTTTRRo
...oUTTTRRo
....oqqnRRo
.......oRRo
........oRo
.........o.
""")
_ROBE_N = (12, 37, """
.....oooo.......oooo....
....oqqqqooooooonmmo....
....oqqqqqqnnnnnmmmo....
....oUoqqqnnnnnmmoRo....
.....oUUoqnnnnmmoRQo....
......oUUUoooooTRRo.....
......oUUUTTTTTTRRo.....
.....oqqqqnnnnnmmmo.....
.....onnnnmmmmmlllo.....
.....oUUTTTTTRRRRRQo....
.....oUUTTTTTRRRRRQo....
....oUUTTTTTTRRRRRRQo...
....oUTTTTTTTRRRRRRQo...
....oTTTTTTTTRRRRRRQo...
....oTTTTTTTTRRRRRRQo...
...oTTTTTTTTTRRRRRRRQo..
...oTTTTTTTTTRRRRRRRQo..
...oTTTTTTTTTRRRRRRRQo..
...oRRRRRRRRRRRRRRRRQo..
....ooooooooooooooooo...
""")
_ROBE_FRONT_N0 = (10, 37, """
.....ooo.
....oUUTo
...oUUUTo
...oUUTTo
...oUUTRo
....oUTRo
...oUTRo.
...oUTRo.
..oUTTRQo
.oUTTTRQo
oqqqnnnmo
.oqnnnmo.
..o......
""")
_ROBE_FRONT_N1 = (29, 37, """
..oooo...
oTTRRQo..
.oTRRRQo.
.oTRRRQo.
..oTRRRQo
...oTRRQo
...oTRRQo
...oqnRQo
...oqqnQo
""")
ITEMS['robe'] = {'S': _ROBE_S, 'E': _ROBE_E, 'N': _ROBE_N, 'W': _ROBE_W}
ITEM_FRONT['robe'] = {'S': [_ROBE_FRONT_S0, _ROBE_FRONT_S1], 'E': [_ROBE_FRONT_E0], 'N': [_ROBE_FRONT_N0, _ROBE_FRONT_N1],
                      'W': [_ROBE_FRONT_W0]}
ITEM_SLOT['robe'] = ('top', 'pl_top_robe', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4}),
                                             'top2': ('top2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})})
# a rosy wine (hue 350, its deep a violet) with an old-gold trim: its mid a step over her hair's dark strands by moonlight
ITEM_PAL['robe'] = {'Q': '#30182a', 'R': '#6a2c42', 'T': '#9c4a58', 'U': '#c2726a',
                    'l': '#4e3a2e', 'm': '#8e7454', 'n': '#c4a674', 'q': '#e8d6a4'}
ONE_PIECE = ONE_PIECE | {'robe'}


# ======================================================================================================================
# ROUND 9 (P1 B5). Round 8's verdict: the POLO (critic A 6.0, B 6.0), the PINAFORE (6.0, 6.0) and the ROBE (6.0, 6.5) passed
# against the bar (the best hidden top less 0.5: 6.0 in both) and are locked at round 8 (locked/clothes_polo_r8,
# clothes_pinafore_r8, clothes_robe_r8). The RAGLAN plateaued (5.5 in both for three rounds) and is PARKED at round 8 as the
# working version. The WESTERN (A 5.5, B 6.0; its last round) and the BLOUSE (5.5, 5.5) are redrawn; round 8's drawings stay
# as '<id>_r8', the critic's context. And three new OUTERWEAR items, round 1 of each, in the outer slot (her apron's letters
# r s t u, depth 50, over the top): the APRON, the CARDIGAN and the VEST, each worn over the TEE (OUTER_OVER).
# Shared notes (round 9 rulings): the light is not a formula: no back with a straight 45 degree light edge or parallel
# diagonal bands; the light from the left shoulder fades through the mid step along a fold, each back its own shape; where
# the hand is on her hip, one fold pulled toward it; trims a step down from full brightness, never brighter than her face.
for _g in ('western', 'blousetop'):
    ITEMS[_g + '_r8'], ITEM_FRONT[_g + '_r8'] = ITEMS[_g], ITEM_FRONT[_g]
    ITEM_PAL[_g + '_r8'], ITEM_SLOT[_g + '_r8'] = ITEM_PAL[_g], ITEM_SLOT[_g]
    if _g in ITEM_NECK:
        ITEM_NECK[_g + '_r8'] = ITEM_NECK[_g]
    GAME_ID[_g + '_r8'] = GAME_ID.get(_g, _g)
# an outerwear item's slot (her sample's outer: the apron, keyed r s t u) and the top it is worn over
_OUTER_SLOT = {'outer': ('outer', 'cloth', {'r': 1, 's': 2, 't': 3, 'u': 4})}
OUTER_OVER = {}

# ---- THE WESTERN, round 9 (its last round; critic A: facing N a lighter tan triangle under a darker band, the tip of a
# neckerchief, as round 6; facing S the 1 px piping V a necklace; side on the cuffs and the elbow spikes; critic B: E the
# single tan diagonal a bag strap). Facing N the back yoke ONE plane in the buckskin's base step across the full shoulder
# width, the same step at the sides and the point, its lower edge a LIT SEAM (the light step) with the denim straight under
# it (no dark line), two rows at the sides and four at the point; under it the denim lit from the left blade and fading
# through its mid step, one fold pulled toward the hand on her right hip (no straight 45 degree edge). In front no tan
# line: each front yoke's edge a quiet seam in the denim's shade step, the yoke above it lit (S, E, W). Side on the back
# yoke one plane with the same lit seam; the cuffs rounded, a pixel past the forearm, no corner spikes.
_WEST9_N = (15, 37, """
..oooUUUUTTTRRooo.
.onnnooooooooonno.
.onnnnnnnnnnnnnno.
.oqqqqnnnnnnnqqqo.
..oUUUqqnnnqqTRQo.
...oUUUTqqqTTRQo..
....oUUTTTTTRQo...
....oUTTTTTRRQo...
....oTTTTRTRRQo...
...oTTTTTTRTRRQo..
...oTTTTTRRRTRQo..
...oooTTTRRRRooo..
.....oTTRRRRRo....
......ooooooo.....
""")
_WEST9_S = (15, 37, """
..ooooo.....oooo..
.oqqqUUo...oUTnmo.
oqqUUUUUo.oUUTTmo.
.oqUUTRRo.oRRTTTo.
..oRRUUUTRTTTRRRo.
...oTRUUTRTTRTRo..
....oTRUURTRRQo...
....oTTRURRTRQo...
....oTTTTRTTRQo...
...oTTTTTRTTRRQo..
...oTTTTRRRRRRQo..
...oooTTTRTTTooo..
.....oTTTRTTRo....
......ooooooo.....
""")
_WEST9_E = (17, 36, """
....oUU..........
..oooTTo.....ooo.
..oqqnnnnoooooooo
..oqnnnnURUUTTTo.
..onnnnqTTRUTTRo.
..onnqTTTTTRUTRo.
..oqUTTTTTTRURo..
..oUUTTTTTRRRo...
..oUUTTTTTRRRo...
..oUUTTTTTRRRo...
..oUUTTTTTTRRRo..
..oTTRRRRRRRRRo..
..oTTRooooooRRo..
..oTTRo....oRRo..
..oTRo.....oooo..
..ooo............
""")
_WEST9_W = (15, 36, """
...........UUo...
...ooo.....oTToo.
..ooooooonnnnnmo.
..oTUUUURUnnnnmo.
..oUUUURTTTnnnmo.
..oUUURTTTTTnnmo.
...oUURTTTTTTnmo.
....oRTTTTTTRRQo.
....oUTTTTTTRRQo.
....oUTTTTTTRRQo.
....oUTTTTTTRRQo.
...oUUTTTTTTRRQo.
...oTRRRRRRRRRQo.
...oTTooooooTTQo.
...oTTo....oTTQo.
...oooo.....oTQo.
.............ooo.
""")
_WEST9_FRONT_E0 = (15, 37, """
......ooooo.
......oUUUTo
.....oUUUTTo
.....oUUTTRo
....oUUTTRo.
...oUUTTRo..
..oRRRRRo...
.oUUTqTRo...
.oTTTRRQo...
..oooo......
""")
_WEST9_FRONT_W0 = (21, 37, """
..ooooo.....
..oUUUTo....
..oUUTTRo...
..oUTTTRo...
...oUTTRRo..
....oUTTRoo.
.....oRRRRRo
.....oUTqTRo
.....oTTRRQo
.......oooo.
""")
ITEMS['western'] = {'S': _WEST9_S, 'E': _WEST9_E, 'N': _WEST9_N, 'W': _WEST9_W}
ITEM_FRONT['western'] = dict(ITEM_FRONT['western_r8'], E=[_WEST9_FRONT_E0], W=[_WEST9_FRONT_W0])

# ---- THE BLOUSE, round 2 (both critics 5.5; critic B's first fix: the celadon's steps too close, the cream collar at her
# skin's value in grey so the neckline looks bare; critic A: the green on her skin's value at night, the cream ruffle merging
# with the hand on her hip in grey, facing N the collar a scarf, the outline facing N near the western's). The celadon a step
# down with a deeper shade step; the collar EDGED in that shade step (no outline ring), so cloth, collar and skin part in
# grey; the trim a step down (never brighter than her face) and the wrist ruffles in its mid steps. Facing N a small
# rounded collar hugging the nape and dipping at its centre (no band to the shoulders); the back's light from the left blade
# wandering down the left edge, one fold pulled toward the hand on her right hip; the peplum flaring three pixels each side
# to a band two rows lower than round 1's. Side on the collar one row behind the neck, edged, no lump at the nape.
_BLOUSE9_S = (15, 37, """
..ooooo.....oooo..
.oUUqqnR....Rqnmo.
oUURqqnnmRqqnmRRo.
.oUURnnmRTRnmRRRo.
..oUURRRTTTRRTRQo.
...oUTURTTTURRQo..
...oTTURTTTTRRQo..
...oTTTRTTTTRRQo..
...oTTTTTTTRRRQo..
..oUTTTTTTTTRRRQo.
..oUTTRTTTTTRRRQo.
.oUTTTRTTTTTRRRQQo
.oUTTTRTTTTRRRRRQo
.oUUUURUUUURUURRQo
..ooooooooooooooo.
""")
_BLOUSE9_E = (17, 37, """
..ooooooo........
..oRnnmmRoooooooo
..oUUUTTTRnnnmmo.
..oUUTTTTTRnnmmo.
..oUUTTTTTTRRRRo.
..oUUTTTTTRRRRo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
.oUUTTTTTTRRRRQo.
.oUTTRTTTTTRRRQo.
oUUTTRTTTTTRRRRQo
oUTTTRTTTTRRRRRQo
oUUUURUUUURUURRQo
.ooooooooooooooo.
""")
_BLOUSE9_W = (15, 37, """
.........ooooooo..
..oooooooRnnmmRo..
..onnnmRTTTTRRQo..
..onnmmRTTTTRRQo..
..oRRRRUTTTTRRQo..
...oRRRTTTTTRRQo..
...oUUTTTTTRRRQo..
...oUUTTTTTRRRQo..
...oUUTTTTTRRRQo..
..oUUTTTTTTRRRRQo.
..oUTTRTTTTTRRRQo.
.oUUTTRTTTTTRRRRQo
.oUTTTRTTTTRRRRRQo
.oUUUURUUUURUURRQo
..ooooooooooooooo.
""")
_BLOUSE9_N = (15, 37, """
..oooo.......oooo..
.oUUUUoooooooTRRo..
.oUUURqqnnnmmRTRo..
.oUUUURqnnnmRTRQo..
..oUUUTRnnmRTTRQo..
...oUUUTRRRTTRQo...
...oUUUTTTTTRRQo...
...oUUTTTTTTRRQo...
...oUTTTTTRTRRQo...
..oUTTTTTTTRTRRQo..
..oTTTTTTTTTRTRQo..
.oUTTTTTTTTRRTRQQo.
.oTTTTTTTTTRRRRQQo.
oUUUUURUUURRRTRRQQo
oRRRRRRRRRRRRRRRRQo
.ooooooooooooooooo.
""")
_BLOUSE9_FRONT_S0 = (9, 37, """
......oooo
....ooUUUT
...oUUUUTT
..oUUUTTRo
..oUTTRRo.
...oRRRo..
..oUTRo...
.oUTTRo...
onmnmno...
omoo......
.o........
""")
_BLOUSE9_FRONT_S1 = (29, 38, """
.TTRRQo..
TTTRRRQo.
oTTRRRQo.
oTRRRQo..
.oRRQo...
.oRRQo...
.oRRQo...
.oRRQo...
.oRRQoo..
.omnmnmo.
omnmnmno.
""")
_BLOUSE9_FRONT_E0 = (17, 37, """
....ooooo.
...oUUUUTo
.oUUUUUTTo
.oUUUUTTRo
..oUTTRRo.
...oRRRo..
..oUTRo...
.oUTTRo...
onmnmno...
omo.......
.o........
""")
_BLOUSE9_FRONT_N0 = (11, 37, """
....ooo.
...oUUTo
..oUUUTo
.oUUUTTo
.oUUTTRo
.ooooRRo
...oURo.
...oUTo.
...oTRo.
..ooTRo.
.onmnmo.
.omnmno.
""")
_BLOUSE9_FRONT_N1 = (29, 37, """
..oooo...
oTTTTRoo.
.oTTTRRQo
.oTTRRRQo
..oTRRRQo
....oRRRo
....oTRQo
....onmno
....omnmo
""")
_BLOUSE9_FRONT_W0 = (22, 37, """
.ooooo.....
oUUUTTo....
oUUTTTTRRo.
oUTTTTRRRo.
.oUTTRRRo..
...oRRRo...
....oTRRo..
....oTTRRo.
.....onmnmo
........omo
.........o.
""")
ITEMS['blousetop'] = {'S': _BLOUSE9_S, 'E': _BLOUSE9_E, 'N': _BLOUSE9_N, 'W': _BLOUSE9_W}
ITEM_FRONT['blousetop'] = {'S': [_BLOUSE9_FRONT_S0, _BLOUSE9_FRONT_S1], 'E': [_BLOUSE9_FRONT_E0],
                           'N': [_BLOUSE9_FRONT_N1, _BLOUSE9_FRONT_N0], 'W': [_BLOUSE9_FRONT_W0]}
# the celadon a step down with a deeper shade step; the cream trim a step down (its light under her face's light)
ITEM_PAL['blousetop'] = {'Q': '#1e2a30', 'R': '#344c4a', 'T': '#5a7a6c', 'U': '#82a08c',
                         'l': '#4a3c3a', 'm': '#8a7c6e', 'n': '#bfb29a', 'q': '#ddd2b8'}

# ---- THE APRON, round 1 (new; outerwear; today's pl_outer_apron: a bib and a skirt panel to the knee, straps crossed on
# the back). Worn over the TEE with her trousers and boots. A work apron in natural canvas: a bib on a strap round the neck,
# its top edge an outline over the tee, a skirt panel hanging straight to the knee (no flare: it is not a skirt), a lit hem
# band over a deep row, one fold pulled from the hand on her hip across the panel; tied at the waist, the ties knotted in a
# bow at the back with two tails hanging. Told apart by its outline: from behind only the bow and its tails at her waist
# (her trousers show under it, where a skirt or a pinafore would hang); side on the panel standing a pixel off the front of
# her legs to the knee (its bib lying on her chest) and the bow standing out three pixels behind her back.
_APRON_S = (17, 38, """
...t.....s.....
...ut....ts....
...utooooots...
..ouuuuutttso..
..outtttttsso..
..otttttttsso..
.oottttttsssoo.
ouuuuutttttttso
.outttttttttso.
.ouusttttttsso.
.ottustttttsso.
.otttusttttsso.
.ottttustttsso.
.otttttusttsso.
.otttttttttsso.
.ouuuuuuuuutto.
.ossssssssssso.
..ooooooooooo..
""")
_APRON_N = (17, 44, """
..oo.ooooo.oo..
.ottouuttsosso.
.otsouttssosso.
..oooutotsooo..
....outotso....
....outotso....
....oto.oso....
.....o...o.....
""")
_APRON_E = (16, 38, """
............u......
............ut.....
.............utso..
.............utso..
............utso...
............utso...
ooo.........utso...
outotttttttttttso..
otsosssssssssssso..
.outo........ouso..
.outo........ouso..
.outo........ouso..
.outo........ouso..
..oo.........ouso..
.............ouso..
.............ouuo..
.............osso..
.............oooo..
""")
_APRON_W = (15, 38, """
......s............
.....ts............
..outs.............
..outs.............
...outs............
...outs............
...outs.........ooo
..outttttttttttotso
..ouuuuuuuuuuuuouto
..ouso.........otso
..ouso.........otso
..ouso.........otso
..ouso.........otso
..ouso..........oo.
..ouso.............
..osso.............
..ouuo.............
..oooo.............
""")
ITEMS['apron'] = {'S': _APRON_S, 'E': _APRON_E, 'N': _APRON_N, 'W': _APRON_W}
ITEM_SLOT['apron'] = ('outer', 'pl_outer_apron', _OUTER_SLOT)
# natural canvas: a warm flax, its shade a step toward violet; light enough to part from the moss tee by moonlight
ITEM_PAL['apron'] = {'r': '#5c4a3e', 's': '#8c7862', 't': '#b8a484', 'u': '#d8c8a4'}
OUTER_OVER['apron'] = 'tee'

# ---- THE CARDIGAN, round 1 (new; outerwear; today's pl_outer_cardigan: open down the front with a button band, long
# sleeves, hip length). Worn over the TEE with her trousers and boots. A long charcoal heather knit (to the upper thigh) worn open: two fronts each
# edged in a lit 2 px band from the neck to the hem, the tee showing between them (the trousers' waist under the tee's
# hem); long sleeves a pixel looser than her arm to a 2-row rib cuff at the wrist; a 2-row rib hem five rows under the tee's,
# a pixel looser; one fold pulled from the bust toward the hand on her hip. Told apart by its outline: the open front (a
# gap down the middle facing S, the tee's edge in front of the band side on), the rib hem past the tee's, the long sleeves
# over the tee's short ones. From behind the light on the left shoulder blade wandering down the left edge, a fold pulled
# toward the hand on her right hip, the rib hem.
_CARDI_S = (15, 37, """
..ooooo.....oooo..
.outtuo.....outso.
outttss.....sstso.
.outttss...sstsso.
..otttss...sstsso.
..otttss...sstsso.
..ottuss...sstsso.
..otusss...sstsso.
..oustss...sstsso.
..otttss...sstsso.
..otttss...sstsso.
..otttss...sstsso.
..otttss...sstsso.
..otttss...sstsso.
..otttss...sstsso.
..ostsss...sstsro.
..ostsss...sstsro.
..oooooo...oooooo.
""")
_CARDI_FRONT_S0 = (9, 37, """
......oooo
.....ouuut
....ouuutt
...ouuttso
..ouuttso.
.ouuttso..
outttso...
oststso...
oststso...
.ooo......
""")
_CARDI_FRONT_S1 = (29, 38, """
.ttsso..
tttssso.
otttsso.
ottsso..
otssro..
.otsso..
.otsso..
.otsso..
.otssro.
.oststo.
.oststo.
""")
_CARDI_N = (15, 37, """
..oooo.......oooo.
.ouuuuooooooottso.
.ouuuuuuttttttsso.
.ouuuuuuttttttsso.
..ouuuuuttttttsso.
...ouuuuttttttso..
...ouuutttttttso..
...ouuttsutttsso..
...outtttsuttsso..
...ottttttsutsso..
...otttttttsusso..
...ottttttsstsso..
...ottttttsstsso..
...ottttttsstsso..
...ottttttsstsso..
...ostststststso..
...ostststststso..
...ooooooooooooo..
""")
_CARDI_FRONT_N0 = (11, 37, """
....ooo.
...ouuto
..ouuuto
..ouuuto
..ouutto
...outto
..outso.
..outso.
..outso.
..otsso.
.oststo.
.oststo.
""")
_CARDI_FRONT_N1 = (29, 37, """
..oooo...
outttso..
.outttso.
.otttsso.
..otttsso
...ottsso
...otssso
...oststo
...oststo
""")
_CARDI_E = (16, 37, """
...ooooooo........
..ouuuuttso.......
..ouutttttsso.....
..outttttttsso....
..outttttttssso...
..outtttttsssso...
..outtttttsssso...
..outtttttsssso...
..outtttttsssso...
..outtttttsssso...
..outtttttsssso...
..outtttttsssso...
..outtttttsssso...
..outtttttsssso...
..outtttttsssso...
.ostststststsso...
.ostststststsso...
.ooooooooooooo....
""")
_CARDI_W = (16, 37, """
........ooooooo...
.......osttsssso..
.....osstttttsso..
....osstttttttso..
...ossutttttttso..
...ossuuttttttso..
...ossuuttttttso..
...ossuuttttttso..
...ossuuttttttso..
...ossuuttttttso..
...ossuuttttttso..
...ossuuttttttso..
...ossuuttttttso..
...ossuuttttttso..
...ossuuttttttso..
...osstututututuo.
...osstututututuo.
....ooooooooooooo.
""")
_CARDI_FRONT_E0 = (16, 37, """
.....ooooo.
.....ouuuto
....ouuutto
...ouuuttso
..ouuttso..
.ouuttso...
outttso....
oststso....
oststso....
.oooo......
""")
_CARDI_FRONT_W0 = (22, 37, """
.ooooo.....
ouuuto.....
ouuttso....
ouutttso...
.ouuttsso..
..ouuttso..
...outttso.
....oststso
....oststso
.........o.
""")
ITEMS['cardigan'] = {'S': _CARDI_S, 'E': _CARDI_E, 'N': _CARDI_N, 'W': _CARDI_W}
ITEM_FRONT['cardigan'] = {'S': [_CARDI_FRONT_S0, _CARDI_FRONT_S1], 'E': [_CARDI_FRONT_E0],
                          'N': [_CARDI_FRONT_N0, _CARDI_FRONT_N1], 'W': [_CARDI_FRONT_W0]}
ITEM_SLOT['cardigan'] = ('outer', 'pl_outer_cardigan', _OUTER_SLOT)
# a charcoal heather knit, leaning violet: dark enough to part from the moss tee by moonlight, its light step lit along
# the bob
ITEM_PAL['cardigan'] = {'r': '#26222c', 's': '#3e3a48', 't': '#5a5666', 'u': '#7e7a88'}
OUTER_OVER['cardigan'] = 'tee'

# ---- THE VEST, round 1 (new; outerwear; today's pl_outer_vest: sleeveless, open down the front, hip length). Worn over the
# LONG TEE (oatmeal: over the moss tee no vest value parted from both the tee and her skin by moonlight) with her
# trousers and boots. A fitted waistcoat in oxblood: sleeveless (the tee's sleeves out of its armholes), a V to
# the bust with a lit lapel edge, closed below it on a front edge, waist length, the long tee hanging under it, the hem
# dropping to two POINTS at the centre front with a notch between them; one fold from the front edge toward the hand on her hip. From behind
# a half-belt across the waist (a lit top over a shade row, no outline bars), the light on the left shoulder blade. Side on
# the V's lapel at the chest and the front point under the hem.
_VEST_S = (15, 37, """
...ooo.......ooo..
..ouuuo.....ouuso.
..ouuuto...ouuuso.
..ouuttuo.ottuuso.
..outtttuottttuso.
...outtttrtttsso..
...ottustrtttsso..
...otusttrttssso..
...oustttrtttsso..
...oottttottsoo...
.....otttottso....
......ottotso.....
.......oo.oo......
""")
_VEST_N = (15, 37, """
..oooo.......oooo.
.osuuuooooooostso.
.osuuuuutttttssso.
.osuuuuttttttssso.
..osuuuuttttttsso.
...ouuutttttttso..
...osutttttttsso..
...osttuuuuuttso..
...osttssssstsso..
...ooooooooooooo..
""")
_VEST_E = (16, 37, """
....ooooo.........
...ouuuuto........
...ouuuttto.......
...ouutttttuo.....
...outtttttttuo...
...outtttttttsuo..
...outtttttttsso..
...outtttttttsso..
...outtttttttsso..
...oooottttttsso..
.......ootttsso...
.........ootso....
...........ooo....
""")
_VEST_W = (16, 37, """
.........ooooo....
........otsusso...
.......otttsuso...
.....outttttuuo...
...outtttttttuo...
..ouuttttttttso...
..ouuttttttttso...
..ouuttttttttso...
..ouuttttttttso...
..ouuttttttoooo...
...ouutttoo.......
....outoo.........
....ooo...........
""")
ITEMS['vest'] = {'S': _VEST_S, 'E': _VEST_E, 'N': _VEST_N, 'W': _VEST_W}
ITEM_SLOT['vest'] = ('outer', 'pl_outer_vest', _OUTER_SLOT)
# ochre (hue 45, its deep a warm brown): its mid a step over the moss tee by moonlight, far under her skin
ITEM_PAL['vest'] = {'r': '#2a1420', 's': '#4e1e2c', 't': '#74303a', 'u': '#9a4c4a'}
OUTER_OVER['vest'] = 'longtee'


# ======================================================================================================================
# ROUND 10 (P1 B5). Round 9's verdict: the WESTERN (critic A 6.0, B 6.0) and the BLOUSE (6.0, 6.0) passed against the bar
# (6.0 in both) and are locked at round 9 (locked/clothes_western_r9, clothes_blouse_r9): the everyday tops are done (the
# raglan parked). The VEST (A 5.5, B 6.0), the CARDIGAN (5.5, 5.0, BLOCKED in B: its dark bands merged into the outline, a
# coat) and the APRON (5.0, 5.0, BLOCKED in both: side on a strap and a boxed bow, a harness) are redrawn; round 9's
# drawings stay as '<id>_r9', the critic's context. And three new outerwear items, round 1 of each: the JACKET, the BARN
# COAT and the OVERALLS. Shared notes (round 10 rulings): folds are SHAPES, 2-3 px tapered planes, never one ruled 1 px
# diagonal; trims 2 px or more; side views designed (the W views placed by mirror from E, relit, then checked by eye).
for _g in ('apron', 'cardigan', 'vest'):
    ITEMS[_g + '_r9'], ITEM_PAL[_g + '_r9'], ITEM_SLOT[_g + '_r9'] = ITEMS[_g], ITEM_PAL[_g], ITEM_SLOT[_g]
    if _g in ITEM_FRONT:
        ITEM_FRONT[_g + '_r9'] = ITEM_FRONT[_g]
    GAME_ID[_g + '_r9'] = _g
    OUTER_OVER[_g + '_r9'] = OUTER_OVER[_g]

# ---- ROUND 10 FIX PASS (OWNER_QUEUE 64: the six beat today's in both critiques and go in as stand-ins after one fix pass,
# with no judging round; the last point toward Sun Haven comes later for everyone).

# ---- THE APRON (round 2 + fix pass; BLOCKING in critic A: from behind a tool belt, side on a pouch). Rust duck canvas over
# the LONG TEE. Facing S as round 2. From behind no band across her back: the ties a thin cord from her sides into a bow of
# two clear lobed loops either side of a knot, two tails of uneven length hanging over her trousers, no outline box. Side on
# the bib a narrow plane lying on her chest, the panel wrapping the front of the near thigh (its inner edge with no outline,
# its lower front corner rounded), the tails two uneven lines lying on her back inside her outline.
_APRON10_S = (17, 38, """
...u.....s.....
...ut....ts....
...utuuuuuts...
..osutttttssso.
..osutttttssso.
..osttttttssso.
.oosttttttssso.
ouuuuuttttttsso
ottttssssssssro
.outtttttttsso.
.ouustttttttso.
.outssttttttso.
.otusssttttsso.
.ottussstttsso.
.ouuuuuuuuutto.
.otttttttttsso.
.ossssssssssso.
..ooooooooooo..
""")
_APRON10_N = (17, 38, """
....sssssss....
...............
...............
...............
...............
...oo.....oo...
...oto...oso...
..ootsotossoo..
...osoosooro...
...oo.tssroo...
.....ts.sr.....
....ts...sr....
....us...ts....
...ut....oo....
...ut..........
...oo..........
""")
_APRON10_E = (16, 38, """
...........ut.....
............ut....
............uuto..
.............tto..
.............tto..
.............tto..
............utto..
..........stttso..
..........utttso..
...........uttso..
.....us....utttso.
.....us..uutsttso.
.....us..uttsttso.
.....us..utssttso.
.....uo.utsstttso.
.....u..utsttttso.
.....o..outttsso..
.........oooooo...
""")
_APRON10_W = (16, 38, """
.....ts...........
....ts............
..otss............
..ott.............
..ott.............
..ott.............
..otts............
..outttu..........
..outtts..........
.ooutts...........
outtts....uu......
outtutss..uu......
outtutts..uu......
outtuuts..uu......
outttuuts.ou......
outtttuts..u......
.ouutttso..o......
..oooooo..........
""")
# The maker's apron is the drawing 'apronwear', game id 'apron', as 'blousetop' is 'blouse'. In her frames, 'apron' names
# her own sample costume's apron (garment_motion.py OWN), which owns the sheet pl_outer_apron_f. Round 9's apron stays
# 'apron_r9'. The id 'apron' is free here: in a look of clothes.py it names no sample piece.
ITEMS['apronwear'] = {'S': _APRON10_S, 'E': _APRON10_E, 'N': _APRON10_N, 'W': _APRON10_W}
ITEM_SLOT.pop('apron')
ITEM_SLOT['apronwear'] = ('outer', 'pl_outer_apronwear', _OUTER_SLOT)      # (a sheet of its own: pl_outer_apron is her costume's)
ITEM_PAL['apronwear'] = {'r': '#3a2018', 's': '#5e3424', 't': '#844c30', 'u': '#b07448'}
OUTER_OVER['apronwear'] = 'longtee'
GAME_ID['apronwear'] = 'apron'
for _t in (ITEMS, ITEM_PAL, OUTER_OVER):
    _t.pop('apron', None)

# ---- THE CARDIGAN (round 2 + fix pass; the critics: a dark line between the tee and the band, the tee showing beside the
# band side on, a pale patch on the back). Slate-blue heather over the TEE. Facing S as round 2. Side on the front band runs
# to her front (the tee tucked behind it, no outline between them). Facing N the light step only at the left shoulder and
# the left edge, the back's plane in the mid step, the fold toward her right hip, the lit rib hem.
_CARDI10_S = (15, 37, """
..ooooo.....oooo..
.outtuo.....outso.
outttuu.....uutso.
.outttuu...uutsso.
..ottttu...uttsso.
..otttuu...uutsso.
..ottstu...uttsso.
..otssuu...uutsso.
..ossstu...uttsso.
..osttuu...uutsso.
..ottttu...uttsso.
..otttuu...uutsso.
..ottttu...uttsso.
..otttuu...uutsso.
..ottttu...uttsso.
..oututu...ututto.
..oututu...ututto.
..oooooo...oooooo.
""")
_CARDI10_N = (15, 37, """
..oooo.......oooo.
.ouuuuooooooottso.
.ouuutttttttttsso.
.ouuutttttttttsso.
..ouutttttttttsso.
...outttttttttso..
...otttttttttsso..
...ouuttttsttsso..
...outttttsstsso..
...ottttttssstso..
...otttttttsssso..
...ottttttttssso..
...ottttttttssso..
...ottttttttssso..
...ottttttttssso..
...outututututso..
...outututututso..
...ooooooooooooo..
""")
_CARDI10_E = (16, 37, """
...ooooooo........
..ouuuuttttttuuo..
..ouutttttttsuuo..
..outtttttttsuuo..
..outtttttttsuto..
..outttttttssuto..
..outttttttssuuo..
..outttttttssuto..
..outttttttssuuo..
..outttttttssuto..
..outttttttssuuo..
..outttttttssuto..
..outttttttssuuo..
..outttttttssuto..
..outttttttssuuo..
.outututututuuuo..
.outututututuuuo..
.ooooooooooooooo..
""")
_CARDI10_W = (16, 37, """
........ooooooo...
..ouuttttttsssso..
..ouuttttttttsso..
..ouutttttttttso..
..otutttttttttso..
..otutttttttttso..
..ouutttttttttso..
..otutttttttttso..
..ouutttttttttso..
..otutttttttttso..
..ouutttttttttso..
..otutttttttttso..
..ouutttttttttso..
..otutttttttttso..
..ouutttttttttso..
..ouuutututututuo.
..ouuutututututuo.
..ooooooooooooooo.
""")
_CARDI10_FRONT_S0 = (9, 37, """
......oooo
.....ouuut
....ouuutt
...ouuttso
..ouuttso.
.ouuttso..
outttso...
oututuo...
oututuo...
.ooo......
""")
_CARDI10_FRONT_S1 = (29, 38, """
.ttsso..
tttssso.
otttsso.
ottsso..
otssro..
.otsso..
.otsso..
.otsso..
.otssro.
.oututo.
.oututo.
""")
_CARDI10_FRONT_E0 = (16, 37, """
.....ooooo.
.....ouuuto
....ouuutto
...ouuuttso
..ouuttso..
.ouuttso...
outttso....
oututuo....
oututuo....
.oooo......
""")
_CARDI10_FRONT_W0 = (22, 37, """
.ooooo.....
ouuuto.....
ouuttso....
ouutttso...
.ouuttsso..
..ouuttso..
...outttso.
....oututuo
....oututuo
.........o.
""")
_CARDI10_FRONT_N0 = (11, 37, """
....ooo.
...ouuto
..ouuuto
..ouuuto
..ouutto
...outto
..outso.
..outso.
..outso.
..otsso.
.oututo.
.oututo.
""")
_CARDI10_FRONT_N1 = (29, 37, """
..oooo...
outttso..
.outttso.
.otttsso.
..otttsso
...ottsso
...otssso
...oututo
...oututo
""")
ITEMS['cardigan'] = {'S': _CARDI10_S, 'E': _CARDI10_E, 'N': _CARDI10_N, 'W': _CARDI10_W}
ITEM_FRONT['cardigan'] = {'S': [_CARDI10_FRONT_S0, _CARDI10_FRONT_S1], 'E': [_CARDI10_FRONT_E0],
                          'N': [_CARDI10_FRONT_N0, _CARDI10_FRONT_N1], 'W': [_CARDI10_FRONT_W0]}
ITEM_PAL['cardigan'] = {'r': '#222a3c', 's': '#3a4660', 't': '#5a6680', 'u': '#c2cadc'}

# ---- THE VEST (round 2 + fix pass; the critics: carry it over the shoulder with a clear armhole; the lit side a step up so
# the oxblood parts from her plum trousers in grey and by moonlight; the half-belt the full width from behind). Oxblood over
# the LONG TEE, its light step a notch lighter and its left side in it. Its armholes bound in a 2 px lit edge carried OVER the
# long tee's shoulders (parts over her sleeves, ITEM_FRONT, painted after the top's), the vest's shoulder over the sleeve's
# top side on. From behind a 2-row half-belt across the whole back in the light step with a buckle at its centre.
_VEST10_S = (15, 37, """
...ooo.......ooo..
..ouuuo.....ouuso.
..ouuuto...ouuuso.
..ouuttuo.ottuuso.
..outtttuottttuso.
...ouuuttrtttsso..
...ouusttrtttsso..
...oussttrtttsso..
...ouusttrtttsso..
...ouutttrtttsso..
...ouutttrtttsso..
...oottttottsoo...
.....otttottso....
......ottotso.....
.......oo.oo......
""")
_VEST10_N = (15, 37, """
..oooo.......oooo.
.osuuuooooooossso.
.osuuuuuttttttsso.
.osuuuutttttttsso.
..osuuuuttttttsso.
...ouuutttttttso..
...osutttttttsso..
...ouuuuuruuuuto..
...otuuuuruuutso..
...otsssssssssso..
...otttttttsssso..
...otttttttsssso..
...otttttttsssso..
...ooooooooooooo..
""")
_VEST10_E = (16, 37, """
....ooooo.........
...ouuuuto........
...ouuuttto.......
...ouutttttuo.....
...outttttttuo....
...ouutttttttsuo..
...ouutttttttsso..
...ouutttttttsso..
...ouutttttttsso..
...ouutttttttsso..
...ouutttttttsso..
...oooottttttsso..
.......ootttsso...
.........ootso....
...........ooo....
""")
_VEST10_W = (16, 37, """
.........ooooo....
........otsusso...
.......otttsuso...
.....outttttuuo...
....outttttttuo...
..ouutttttttsso...
..ouutttttttsso...
..ouutttttttsso...
..ouutttttttsso...
..ouutttttttsso...
..ouutttttttsso...
..ouuttttttoooo...
...ouutttoo.......
....outoo.........
....ooo...........
""")
_VEST10_FRONT_S0 = (18, 37, """
ooo
ouu
ouu
.ou
.ou
""")
_VEST10_FRONT_S1 = (28, 37, """
ooo
uto
uto
uo.
uo.
""")
_VEST10_FRONT_E0 = (21, 38, """
ouuuto
otttso
""")
_VEST10_FRONT_W0 = (22, 38, """
ouuuto
otttso
""")
ITEMS['vest'] = {'S': _VEST10_S, 'E': _VEST10_E, 'N': _VEST10_N, 'W': _VEST10_W}
ITEM_FRONT['vest'] = {'S': [_VEST10_FRONT_S0, _VEST10_FRONT_S1], 'E': [_VEST10_FRONT_E0], 'W': [_VEST10_FRONT_W0]}
ITEM_PAL['vest'] = {'r': '#2a1420', 's': '#4e1e2c', 't': '#74303a', 'u': '#b0605c'}

# ---- THE JACKET (round 1 + fix pass; BLOCKING in both: the row of light squares over the hem read as a knitted pattern,
# and the tee under the crop as a second hem). Worn over the TEE with her trousers and boots. An olive bomber zipped closed
# (a 2 px zip, its lit edge over its dark line), HIP length on a PLAIN 2-row rib band (its light step over its mid, no ticks)
# that covers the tee's hem; the body bloused two pixels over the band each side, with two or three uneven gathers where it
# bunches into it; a plain rib stand collar round the neck; full sleeves into rib cuffs. From behind the collar across the
# nape, the light on the left blade, a tapered shade plane pulled toward the hand on her right hip, the gathers, the band.
_JACKET_S = (14, 37, """
......ouuuuuto......
..ouuttttttttttsso..
.ouuutttturttttssso.
.ouuttttturttttssso.
.outttttturtttsssso.
.ossttttturtttsssso.
.ossttttturttttssso.
.ottusttturtttussso.
..otusttturustusso..
...ouuuuuuuuuutto...
...otttttttttssso...
...oooooooooooooo...
""")
_JACKET_N = (15, 37, """
..oooo.......oooo.
.ouuuutttttttttso.
.ouuuuuutttttttso.
.ouuuuutttttttsso.
.ouuuutttttttssso.
.ouuttttttsstssso.
.outttttsssttssso.
.otustttsstustsso.
..ousttusttustso..
...ouuuuuuuuttto..
...otttttttsssso..
...ooooooooooooo..
""")
_JACKET_E = (16, 37, """
...ooooooo........
..ouuuuttttttuo...
.ouuuttttttttsuuo.
.outtttttttttsuuo.
.outtttttttttsuuo.
.outtttttttssuuo..
.outtttttttssuuo..
.otustttusttsuuo..
..ousttusttsuuo...
..ouuuuuuuuttto...
..otttttttsssso...
..ooooooooooooo...
""")
_JACKET_W = (16, 37, """
........ooooooo...
...outtttttsssso..
.ouuuttttttttssso.
.ouuuttttttttttso.
.ouuuttttttttttso.
..ouuuuttttttttso.
..ouuuuttttttttso.
..ouuuttustttusto.
...ouuuttusttuso..
...otttuuuuuuuuo..
...ouuuuttttttto..
...ooooooooooooo..
""")
_JACKET_FRONT_N0 = (11, 37, """
....ooo.
...ouuto
..ouuuto
..ouuuto
..ouutto
...outto
..outso.
..outso.
..outso.
..otsso.
.outuo..
.outuo..
""")
ITEMS['jacket'] = {'S': _JACKET_S, 'E': _JACKET_E, 'N': _JACKET_N, 'W': _JACKET_W}
ITEM_FRONT['jacket'] = dict(ITEM_FRONT['cardigan'], N=[_JACKET_FRONT_N0, _CARDI10_FRONT_N1])
ITEM_SLOT['jacket'] = ('outer', 'pl_outer_jacket', _OUTER_SLOT)
ITEM_PAL['jacket'] = {'r': '#262a1a', 's': '#3e4426', 't': '#5e6838', 'u': '#aab26c'}
OUTER_OVER['jacket'] = 'tee'

# ---- THE BARN COAT (round 1 + fix pass; the critics: the collar two steps paler and one solid shape in every facing; the
# back blank). Brown duck over the TEE, closed, boxy to the upper thigh. The corduroy collar's ramp two steps paler, drawn as
# one solid shape (no outline inside it: side on round the neck from the nape to the front, from behind a crescent dipping at
# the nape). A box pleat down the centre of the back, a lit ridge beside a shade valley widening toward the hem.
_BARN_S = (15, 37, """
..ooooo.....oooo..
.oqqnno....onnmmo.
otqqnnmo..omnnmso.
.ouuqnmo..omnmtso.
.ouutttturttttsso.
.outtttttuttttsso.
.otstttturttttsso.
.osstttturttttsso.
.ostttturtttttsso.
.otttttturttttsso.
.ouuuuuturtuuuuso.
.osssssturtssssso.
.otttttturtttttso.
.otttttturttttsso.
.otttttturttttsso.
.osssssssrsssssso.
.oooooooooooooooo.
""")
_BARN_N = (15, 37, """
..oooo.......oooo.
.oqqqqooooooonnmo.
.oqqqqnnnnnnmmmso.
.ouuqqnnnnmmmtsso.
.ouuutqnnmmtttsso.
.ouuuttooottttsso.
.ouutttttsttttsso.
.outttttusttsssso.
.ottttttussttssso.
.ottttttussttssso.
.ottttttussstssso.
.ottttttussstssso.
.ottttttussstssso.
.ottttttussstssso.
.ottttttussstssso.
.osssssssssssssso.
.oooooooooooooooo.
""")
_BARN_E = (16, 37, """
...ooooooo........
..oqqqnnnnqqnno...
.ouuuttttttqqno...
.ouuttttttttnno...
.outtttttttmno....
.outtttttttssuo...
.outtttttttssuo...
.outtttttttssuo...
.outtttttttssuo...
.outtttttttssuo...
.outttttuuuusuo...
.outttttsssssso...
.outtttttttssuo...
.outtttttttssuo...
.outtttttttssuo...
.osssssssssssso...
.oooooooooooooo...
""")
_BARN_W = (16, 37, """
........ooooooo...
...oqqqqqnnnqqqo..
...oqqqttttttuuuo.
...oqqttttttttuuo.
....oqqttttttttuo.
...ouuuttttttttso.
...ouuuttttttttso.
...ouuuttttttttso.
...ouuuttttttttso.
...ouuuttttttttso.
...ouuuuuutttttso.
...ouuuuuutttttso.
...ouuuttttttttso.
...ouuuttttttttso.
...ouuuttttttttso.
...ouuuuuuuuuuuuo.
...oooooooooooooo.
""")
ITEMS['barncoat'] = {'S': _BARN_S, 'E': _BARN_E, 'N': _BARN_N, 'W': _BARN_W}
ITEM_FRONT['barncoat'] = dict(ITEM_FRONT['cardigan'])
ITEM_SLOT['barncoat'] = ('outer', 'pl_outer_barncoat', dict(_OUTER_SLOT, outer2=('outer2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})))
ITEM_PAL['barncoat'] = {'r': '#2e2218', 's': '#4a3826', 't': '#6e5638', 'u': '#9a7c52',
                        'l': '#8a7454', 'm': '#b09a6c', 'n': '#d0bc8e', 'q': '#e8d8b0'}
OUTER_OVER['barncoat'] = 'tee'

# ---- THE OVERALLS (round 1 + fix pass; the critics: the legs narrowed to the boots, the split higher, a bent knee). Dark
# denim over the LONG TEE, her trousers under. The legs part from the hip (one row higher), each narrowing a pixel to its
# turned cuff over the boot; the easy leg's knee bent (a shade crease and the outline a pixel forward), side on the near leg
# bent forward at the knee as her trousers are.
_OVERALLS_S = (15, 38, """
....uu.......uu...
....uu.......ut...
....ut.......ts...
...ouuuuuuuuutso..
...outtuuuuutsso..
...otttttttttsso..
...otttttttttsso..
...ostttttttttso..
..ouuuuuttttttsso.
..ottttttttttttso.
..outtttotttssso..
..outtttotttssso..
..outtttottttsso..
...outttotttsso...
...outttouutsso...
...outttoutstso...
...outttootttsso..
..ouuuuuo.ouuuuto.
..ooooooo.ooooooo.
""")
_OVERALLS_N = (15, 38, """
....uu.......uu...
.....ut.....ts....
......ut...ts.....
.......ut.ts......
........uts.......
.......tsut.......
...o..ts..ut...o..
..ouuuuuuuuuuuso..
..otttttttttttsso.
..otttttttttttsso.
...outtttotttsso..
...outtttotttsso..
...outtttotttsso..
....outttottsso...
....outttotstso...
....outttosstto...
....outttottsso...
...ouuuuuouuuuto..
...ooooooooooooo..
""")
_OVERALLS_E = (16, 38, """
.........ut.......
....uu....ut......
....uu.....ut.....
....uu.....uuuto..
....uu.....uttso..
....uu.....uttso..
....uu.....uttso..
..ouuuuuuuuuuuso..
..outttttttttsso..
..outttttttttsso..
..outttttttttsso..
..outtttttttssso..
..outtoutttttsoo..
..outtouttttso....
..outtouutttso....
..outtoouuttsto...
..ouuuo.ouuuuto...
..ottto.ottsso....
..ooooo..oooooo...
""")
_OVERALLS_W = (16, 38, """
.......ts.........
......ts....uu....
.....ts.....uu....
..otsss.....uu....
..outts.....uu....
..outts.....uu....
..outts.....uu....
..oussssssssssuo..
..ouutttttttttuo..
..ouutttttttttuo..
..ouutttttttttuo..
..ouuuttttttttuo..
.ooutttttsottuo...
...outtttsottuo...
...outttssottuo...
..otuttssoottuo...
..otsssso.ouuuo...
...ouutto.ottto...
..oooooo..ooooo...
""")
ITEMS['overalls'] = {'S': _OVERALLS_S, 'E': _OVERALLS_E, 'N': _OVERALLS_N, 'W': _OVERALLS_W}
ITEM_SLOT['overalls'] = ('outer', 'pl_outer_overalls', _OUTER_SLOT)
ITEM_PAL['overalls'] = {'r': '#161c2c', 's': '#283656', 't': '#3c5078', 'u': '#566c94'}
OUTER_OVER['overalls'] = 'longtee'


# ==================================================================================================================== BATCH B1
# Breadth before depth (OWNER_QUEUE 54, 62, 64): the maker's coats with no new drawing yet, six at a time, one careful round
# each, then in as stand-ins once two critics agree. Batch b1: the puffer, the peacoat, the shawl, the open shirt, the trench
# and the raincoat, each over a passed top with her trousers and boots (clothes_f.OUTER_OVER). Every row typed as counted
# pieces over a fixed window; the W side views mirrored from E at her torso's axis and relit, then fitted by hand.

# ---- round 1's PUFFER and SHAWL, kept as the critics' context for their round 2 ('puffer_r1', 'shawl_r1'; game ids the
# puffer and the shawl)
# ---- THE PUFFER, round 1 (batch b1). A quilted down jacket in brick red over the TEE, hip length: three quilted tubes
# across the body, each a lit top tapering toward the right, a mid and a shade seam where the outline pinches in a pixel (the
# silhouette swells at each tube); a stand collar zipped to the chin (a 2 px zip, its lit edge over a dark line); an elastic
# hem band two pixels narrower, the body bloused over it; full sleeves (the jacket's) into rib cuffs. From behind the same
# tubes lit from the left blade, the collar across the nape.
_PUFF1_S = (15, 37, """
.....ouuuuuuto....
.ouuuuuturttttsso.
.ouuuuuuurttttsso.
ouuttttturttttssso
.otsssssursssssro.
.ouuuuuturtttttso.
outttttturttttssso
.otsssssursssssro.
.ouuuutturtttttso.
outttttturttttssso
.otsssssursssssro.
..ouuuuuurtttsso..
..ottttttrssssso..
..oooooooooooooo..
""")
_PUFF1_N = (15, 37, """
..oooo.......oooo.
.ouuuuutttttttsso.
.otssssssssssssso.
.ouuuuuutttttttso.
ouuuttttttttttssso
.otssssssssssssro.
.ouuuuuttttttttso.
outttttttttttsssso
.otssssssssssssro.
.ouuuutttttttttso.
outttttttttttsssso
..ottttttttsssso..
..osssssssssssso..
..oooooooooooooo..
""")
_PUFF1_E = (16, 37, """
...oooooouuttso...
..ouuuuttttttsso..
.ouuuttttttttsso..
ouuttttttttttssso.
.otsssssssssssso..
.ouuutttttttttso..
outtttttttttssso..
.otsssssssssssso..
.ouuttttttttttso..
outtttttttttssso..
.otsssssssssssso..
..ouuutttttttsso..
..otttssssssssso..
..oooooooooooooo..
""")
_PUFF1_W = (16, 37, """
...outtssoooooo...
..ouuttttttsssso..
..ouuttttttttssso.
.ouuuttttttttttsso
..ouuuuuuuuuuuuto.
..outttttttttssso.
..ouuuttttttttttso
..ouuuuuuuuuuuuto.
..outtttttttttsso.
..ouuuttttttttttso
..ouuuuuuuuuuuuto.
..ouutttttttssso..
..ouuuuuuuuuttto..
..oooooooooooooo..
""")
ITEMS['puffer_r1'] = {'S': _PUFF1_S, 'E': _PUFF1_E, 'N': _PUFF1_N, 'W': _PUFF1_W}
ITEM_FRONT['puffer_r1'] = dict(ITEM_FRONT['jacket'])
ITEM_SLOT['puffer_r1'] = ('outer', 'pl_outer_puffer', _OUTER_SLOT)
ITEM_PAL['puffer_r1'] = {'r': '#3a1610', 's': '#6e2a1e', 't': '#a8442e', 'u': '#d4704e'}
OUTER_OVER['puffer_r1'] = 'tee'
GAME_ID['puffer_r1'] = 'puffer'

# ---- THE SHAWL, round 1 (batch b1). A knitted wrap in wine with tan stripes (outer2) over the LONG TEE, worn over the
# shoulders and the upper arms: the drape over her arms (front parts, painted after her arms) lit along its top where the
# bob lies on it, a tan stripe at its edge and a short fringe over the sleeve; in front two ends hanging down the chest
# either side of the long tee, two stripes near their ends and a fringe. From behind one large triangle from the shoulders
# to a point at the small of the back, lit from the left blade, a tan V stripe parallel to its lower edges, a fringe at the
# point. Side on the drape over the near arm, the front end hanging before the chest, the back's tip behind the hand.
_SHAWL1_S = (15, 37, """
..ooooo.....oooo..
.ouuuuu.....uuuuo.
..otuuu.....uutso.
...otuu....uuto...
...otuu....uuto...
...ottu....utso...
...ottu....utso...
...onnn....nnmo...
...ottu....utso...
...omnn....nmlo...
...otts....tsso...
....m.m....m.m....
""")
_SHAWL1_N = (15, 37, """
..oooo.......oooo.
.ouuuuutttttttsso.
.ouuuuttttttttsso.
.ouuutttttttttsso.
.ouuttttttttttsso.
.outtttttttttssso.
..ounnttttttnnso..
...ounnttttnnso...
....ounnttnnso....
.....ounnnnso.....
......outtso......
.......otso.......
........oo........
.......m.m........
........m.........
""")
_SHAWL1_E = (16, 37, """
...ooooooo........
..ouuuutttttuuo...
.ouuuttttttttutso.
.ouutttttttttutso.
.outtttttttttutso.
.outttttttttutso..
.outttttttttnnmo..
.outttttttttttso..
.ontttttttttnmlo..
.onno.......ttso..
..oto.......m.m...
...o..............
""")
_SHAWL1_W = (16, 37, """
........ooooooo...
...ouutttttuuuuo..
.outsttttttttuuuo.
.outstttttttttuuo.
.outsttttttttttso.
..outstttttttttso.
..omnntttttttttso.
..outttttttttttso.
..olmntttttttttno.
..outt.......onno.
...m.m.......oto..
..............o...
""")
_SHAWL1_FRONT_S0 = (10, 37, """
....oooooooo
...ouuuuuuuo
..ouuuttttuu
..ouuttso...
..outtso....
.onnnmo.....
..m.m.......
""")
_SHAWL1_FRONT_S1 = (26, 38, """
ouuuuuo...
uuttuuo...
...ouuto..
...outtso.
....onmo..
......m...
""")
_SHAWL1_FRONT_N0 = (13, 41, """
ouuuto
.onnmo
..m.m.
""")
_SHAWL1_FRONT_N1 = (29, 37, """
...oooo..
ouuuuuo..
.ouuutto.
.outtsso.
..onnnmmo
....m.m..
""")
_SHAWL1_FRONT_E0 = (16, 37, """
.....ooooo..
.....ouuuto.
....ouuutto.
...ouutttso.
..outttso...
.onnnmmo....
..m.m.......
""")
_SHAWL1_FRONT_W0 = (22, 37, """
.ooooo.....
ouuuuo.....
ouuuuto....
ouuuutto...
.ouuuuuto..
..onnnmmo..
.....m.m...
""")
ITEMS['shawl_r1'] = {'S': _SHAWL1_S, 'E': _SHAWL1_E, 'N': _SHAWL1_N, 'W': _SHAWL1_W}
ITEM_FRONT['shawl_r1'] = {'S': [_SHAWL1_FRONT_S0, _SHAWL1_FRONT_S1], 'N': [_SHAWL1_FRONT_N0, _SHAWL1_FRONT_N1],
                       'E': [_SHAWL1_FRONT_E0], 'W': [_SHAWL1_FRONT_W0]}
ITEM_SLOT['shawl_r1'] = ('outer', 'pl_outer_shawl', dict(_OUTER_SLOT, outer2=('outer2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})))
ITEM_PAL['shawl_r1'] = {'r': '#2a1014', 's': '#441a1e', 't': '#6a3030', 'u': '#9a5048',
                     'l': '#8a7a5c', 'm': '#b0a07c', 'n': '#d0c0a0', 'q': '#e8dcc0'}
OUTER_OVER['shawl_r1'] = 'longtee'
GAME_ID['shawl_r1'] = 'shawl'

# ---- THE PUFFER, round 2 + fix pass (batch b1; a stand-in: round 2 beat today's in both critiques). A quilted down jacket in brick
# red over the TEE, hip length: four-row tubes across the body, each a lit top tapering right, two mid rows with the shade
# creeping in and a dark underside, each a pixel out at the outline with the seam notched in (the seams darker); a stand
# collar round the neck in every facing, up to the chin in front and over the nape behind (a part over her neck, painted
# after her head), zipped; a gathered elastic hem band a pixel narrower each side; side on a dark break under the arm and
# quieter tubes behind the hand; its own sleeves quilted, two dark seams
# each, into a dark elastic cuff. From behind the same tubes lit from the left blade. Facing W the seams stay dark.
_PUFF_S = (15, 37, """
.....ouuuuuuto....
.ouuuuuturttttsso.
.ouuuuuuurttttsso.
ouuttttturttttssso
outttttsurttssssso
.osrrrrrsrrrrrrro.
.ouuuuuturtttttso.
outttttturttttssso
outttttsurttssssso
.osrrrrrsrrrrrrro.
.ouuuutturtttttso.
outttttturttttssso
.oosrrrrsrrrrrsoo.
...otstturtstso...
...otssssrsstso...
....oooooooooo....
""")
_PUFF_N = (15, 37, """
..oooo.......oooo.
.ouuuuutttttttsso.
.ouuuuuuutttttsso.
ouuuutttttttttssso
ouutttttttttssssso
.otsssssssssssrro.
.ouuuttttttttttso.
ouutttttttttttssso
outttttttttsssssso
.otsssssssssssrro.
.ouuuuuutttttttso.
ouutttttttttttssso
.oorrrrrrrrrrrroo.
...outsttstssto...
...osssssssssso...
....oooooooooo....
""")
_PUFF_E = (16, 37, """
...oooooouuttso...
..ouuuuttttstsso..
.ouuuutttttstsso..
ouuttttttttstssso.
outttttttrtssssso.
.otsssssrsssssro..
.ottuttsttttttso..
ottttttstttttssso.
ottttttstttssssso.
.otsssssssssssro..
.ottttttttttttso..
ottttttttttttssso.
.oorrrrrrrrrrroo..
...otsttsttsto....
...ossssssssso....
....ooooooooo.....
""")
_PUFF_W = (16, 37, """
...outtssoooooo...
..ouututtttuuuuo..
..ouututttttuuuuo.
.ouuututtttttttuuo
.ouuuuutrtttttttuo
..orsssssrsssssto.
..outtttttuttstto.
.ouuutttttutttttto
.ouuuuutttutttttto
..orsssssssssssto.
..outttttttttttto.
.ouuutttttttttttto
..oorrrrrrrrrrroo.
....otsttsttsto...
....ossssssssso...
.....ooooooooo....
""")
_PUFF_FRONT_E0 = (16, 37, """
.....ooooo.
.....ouuuto
....ouuutto
...osssssso
..ouuttso..
.ouuttso...
ossssso....
ottttto....
ossssso....
.oooo......
""")
_PUFF_FRONT_N0 = (11, 37, """
....ooo.
...ouuto
..ouuuto
..ouuuto
..osssso
...outto
..outso.
..ossso.
..outso.
..otsso.
.otttto.
.osssso.
""")
_PUFF_FRONT_N1 = (29, 37, """
..oooo...
outttso..
.outttso.
.ossssso.
..otttsso
...osssso
...otssso
...otttto
...osssso
""")
_PUFF_FRONT_S0 = (9, 37, """
......oooo
.....ouuut
....ouuutt
...ossssso
..ouuttso.
.ouuttso..
ossssso...
ottttto...
ossssso...
.ooo......
""")
_PUFF_FRONT_S1 = (29, 38, """
.ttsso..
tttssso.
otttsso.
osssso..
otssro..
.otsso..
.ossso..
.otsso..
.otssro.
.otttto.
.osssso.
""")
_PUFF_FRONT_W0 = (22, 37, """
.ooooo.....
ouuuuo.....
ouuuuto....
ouuuutto...
.ouuuuuto..
..ouuuuto..
...ossssso.
....ottttto
....ossssso
.........o.
""")
_PUFF_NECK_S = (20, 36, """
ouuurttso
""")
_PUFF_NECK_E = (22, 35, """
ouuuttttso
ouuttttsso
ouuttttsro
""")
_PUFF_NECK_N = (19, 34, """
.ouuuuuuuo.
ouuuuuuuuso
ouuuuutttso
""")
_PUFF_NECK_W = (18, 35, """
ouuuuuuuo.
ouuuuuuuso
ouuuuuutso
""")
ITEMS['puffer'] = {'S': _PUFF_S, 'E': _PUFF_E, 'N': _PUFF_N, 'W': _PUFF_W}
ITEM_FRONT['puffer'] = {'S': [_PUFF_FRONT_S0, _PUFF_FRONT_S1], 'E': [_PUFF_FRONT_E0], 'N': [_PUFF_FRONT_N0, _PUFF_FRONT_N1], 'W': [_PUFF_FRONT_W0]}
ITEM_NECK['puffer'] = {'S': [_PUFF_NECK_S], 'E': [_PUFF_NECK_E], 'N': [_PUFF_NECK_N], 'W': [_PUFF_NECK_W]}
ITEM_SLOT['puffer'] = ('outer', 'pl_outer_puffer', _OUTER_SLOT)
ITEM_PAL['puffer'] = {'r': '#3a1610', 's': '#6e2a1e', 't': '#a8442e', 'u': '#d4704e'}
OUTER_OVER['puffer'] = 'tee'

# ---- THE PEACOAT, round 1 + fix pass (batch b1; a stand-in after one fix pass). Navy wool over the LONG TEE,
# double-breasted, thigh length: the overlap off-centre to her right (a shadow under the edge and its lit face), wide lapels
# in the light step open on the long tee down to the chest with a notch at the collar, two columns of brass buttons either
# side of the centre (the second ramp, outer2). Its own sleeve: a turned-back cuff (the fold a dark line across, a lit row, a
# shade row with a brass button). From behind a broad collar across the shoulders over a shade row, the left blade lit, a
# centre seam to a vent. Side on a lapel band down the front edge over the long tee, two buttons, the hem in shade.
_PEA_S = (15, 37, """
..ooooo.....oooo..
.otuuuu.....uuuso.
.ottuuu....uuuuso.
.ottouu...uuuuoso.
.otttu..uuuuttsso.
.otttu.uuuutttsso.
.ottruuuutttttsso.
.outrutttttttssso.
.outruntttttnssso.
.outrultttttlssso.
.outruttttttsssso.
.outrutttttssssso.
.outruntttttnssso.
.outrultttttlssso.
.outrutttttttssso.
.ossrusssssssssso.
.oooooooooooooooo.
""")
_PEA_N = (15, 37, """
..oooo.......oooo.
.ouuuuutttttttsso.
.ouuuutttttttssso.
.ouussssssssssrro.
.ouuuuuttsttttsso.
.ouuuutttsttttsso.
.ouuuttttstttssso.
.ouutttttstttssso.
.outtttttsttsssso.
.outtttttsttsssso.
.outtttttstssssso.
.outtttttstssssso.
.outtttttrtssssso.
.outtttttrtssssso.
.outtttttrtssssso.
.osssssssrsssssso.
.oooooooooooooooo.
""")
_PEA_E = (16, 37, """
...ooooooo........
..ouuutttttuuso...
.ouuutttttuuuso...
.osssssssstuuuo...
.outttttttttuuuo..
.outtttttttttuuo..
.outtttttttttuuo..
.outtttttttttuuo..
.outtttttttttuuo..
.outttttttttssso..
.outttttttttsnso..
.outtttttttsslso..
.outttttttttssso..
.outttttttttsnso..
.outttttttttslso..
.ossssssssssssso..
.ooooooooooooooo..
""")
_PEA_W = (16, 37, """
........ooooooo...
...ouuutttttuuuo..
...ouuuutttttuuuo.
...ouuutuuuuuuuuo.
..ouuutttttttttso.
..ouuttttttttttso.
..ouuttttttttttso.
..ouuttttttttttso.
..ouuttttttttttso.
..ouuutttttttttso.
..ounutttttttttso.
..ouluuttttttttso.
..ouuutttttttttso.
..ounutttttttttso.
..oulutttttttttso.
..ossssssssssssso.
..ooooooooooooooo.
""")
_PEA_FRONT_E0 = (16, 37, """
.....ooooo.
.....ouuuto
....ouuutto
...ouuuttso
..ouuttso..
.ouuttso...
ooooooo....
ouuuuuo....
osnssso....
.oooo......
""")
_PEA_FRONT_N0 = (11, 37, """
....ooo.
...ouuto
..ouuuto
..ouuuto
..ouutto
...outto
..outso.
..outso.
..outso.
..ooooo.
.ouuuuo.
.osnsso.
""")
_PEA_FRONT_N1 = (29, 37, """
..oooo...
outttso..
.outttso.
.otttsso.
..otttsso
...ottsso
...oooooo
...ouuuuo
...osnsso
""")
_PEA_FRONT_S0 = (9, 37, """
......oooo
.....ouuut
....ouuutt
...ouuttso
..ouuttso.
.ouuttso..
ooooooo...
ouuuuuo...
osnssso...
.ooo......
""")
_PEA_FRONT_S1 = (29, 38, """
.uutso..
uuutsso.
ouutsso.
ottsso..
otssro..
.otsso..
.otsso..
.otsso..
.oooooo.
.ouuuuo.
.osnsso.
""")
_PEA_FRONT_W0 = (22, 37, """
.ooooo.....
ouuuuo.....
ouuuuto....
ouuuutto...
.ouuuuuto..
..ouuuuto..
...ooooooo.
....ouuuuuo
....osnssso
.........o.
""")
ITEMS['peacoat'] = {'S': _PEA_S, 'E': _PEA_E, 'N': _PEA_N, 'W': _PEA_W}
ITEM_FRONT['peacoat'] = {'S': [_PEA_FRONT_S0, _PEA_FRONT_S1], 'E': [_PEA_FRONT_E0], 'N': [_PEA_FRONT_N0, _PEA_FRONT_N1], 'W': [_PEA_FRONT_W0]}
ITEM_SLOT['peacoat'] = ('outer', 'pl_outer_peacoat', dict(_OUTER_SLOT, outer2=('outer2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})))
ITEM_PAL['peacoat'] = {'r': '#161a28', 's': '#262e44', 't': '#3a4258', 'u': '#56648a',
                       'l': '#6a5426', 'm': '#8a7438', 'n': '#d0b060', 'q': '#e8d080'}
OUTER_OVER['peacoat'] = 'longtee'

# ---- THE SHAWL, round 1 + fix pass (batch b1; a stand-in: its round 1 beat today's in both critiques and was the better of
# its two rounds). A knitted wrap in wine over the LONG TEE, its trim cream: one unbroken fall of cloth from the neck over
# each shoulder and upper arm (the drape over the arms in front parts, painted after her arms), its lower edge slanting
# into the hanging end, no armhole line; every border a cream band with a dark line on its inner side, seen against a light
# top or a dark one; the two ends hanging unevenly past the hem, each ending in a broken, clustered fringe. From behind one
# triangle to a point, lit from the left blade, its cream V stripe following the lower edges, a clustered fringe along the
# whole V. Side on the drape over the near arm slanting into the front end, the end's border and fringe.
_SHAWL_S = (15, 37, """
..ooooo.....oooo..
.ouuuuu.....uuuuo.
..otuuu.....uutso.
...otuu....uuto...
...otuu....uuto...
...ottu....utso...
...ottu....utso...
...ottu....utso...
...ottu....rrro...
...orrr....nnno...
...onnn....tsso...
...otts....tsso...
...otts....tsso...
...otts....tsso...
...otts....qq.....
...otss....q......
....qq............
......q...........
""")
_SHAWL_N = (15, 37, """
..oooo.......oooo.
.ouuuuuuutttttsso.
.ouuuuuuttttttsso.
.ouuuuuuttttttsso.
.ouuuuuttttttssso.
.ouuuuutttttsssso.
..ounnuuttttnnso..
..qounnutttnnso...
...qounnutnnso....
.....ounnnnso.....
.....qouutsoq.....
......qousoq......
.......qooq.......
.......qq.q.......
.........q........
""")
_SHAWL_E = (16, 37, """
...ooooooo........
..ouuuutttttuuo...
.ouuuttttttttutso.
.ouutttttttttutso.
.outtttttttttutso.
.outttttttttutso..
.outttttttttutso..
.outttttttttttso..
.outttttttttrrro..
.onno.......nnno..
..oto.......ttso..
...o........ttso..
............ttso..
............tsso..
............qoo...
...........qq.....
""")
_SHAWL_W = (16, 37, """
........ooooooo...
...ouutttttuuuuo..
.outsttttttttuuuo.
.outstttttttttuuo.
.outsttttttttttso.
..outstttttttttso.
..outstttttttttso.
..outttttttttttso.
..orrrtttttttttso.
..onnn.......onno.
..outt.......oto..
..outt........o...
..outt............
..ouut............
...ooq............
.....qq...........
""")
_SHAWL_FRONT_S0 = (9, 37, """
.....oooooooo
....ouuuuuuuo
...ouuuttttuu
..ouutttsstuu
..outtttsstuu
.onnrttssttuu
...onnrssttuu
.....onnrsttu
.......onnrtt
.........onnr
""")
_SHAWL_FRONT_S1 = (26, 37, """
.ooooo....
ouuuuuo...
uuttuuuo..
uuttuuto..
uuttuttso.
utsstrnno.
utsrnno...
utrno.....
""")
_SHAWL_FRONT_N0 = (13, 41, """
ouuuto
.onnmo
..q.q.
""")
_SHAWL_FRONT_N1 = (29, 37, """
...oooo..
ouuuuuo..
.ouuutto.
.outtsso.
..onnnmmo
....q.q..
""")
_SHAWL_FRONT_E0 = (16, 37, """
.....ooooo..
.....ouuuttt
....ouuutttt
...ouuttttts
.onnrtttttts
...onnrtttts
.....onnrtts
.......onnrt
.........onn
""")
_SHAWL_FRONT_W0 = (21, 37, """
..ooooo.....
tttuuuo.....
ttttuuuo....
stttttuuo...
sttttttrnno.
sttttrnno...
sttrnno.....
trnno.......
nno.........
""")
ITEMS['shawl'] = {'S': _SHAWL_S, 'E': _SHAWL_E, 'N': _SHAWL_N, 'W': _SHAWL_W}
ITEM_FRONT['shawl'] = {'S': [_SHAWL_FRONT_S0, _SHAWL_FRONT_S1], 'N': [_SHAWL_FRONT_N0, _SHAWL_FRONT_N1],
                       'E': [_SHAWL_FRONT_E0], 'W': [_SHAWL_FRONT_W0]}
ITEM_SLOT['shawl'] = ('outer', 'pl_outer_shawl', dict(_OUTER_SLOT, outer2=('outer2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})))
ITEM_PAL['shawl'] = {'r': '#2a1014', 's': '#441a1e', 't': '#6a3030', 'u': '#9a5048',
                     'l': '#8a7a5c', 'm': '#b0a07c', 'n': '#d0c0a0', 'q': '#e8dcc0'}
OUTER_OVER['shawl'] = 'longtee'

# ---- THE OPEN SHIRT, round 1 + fix pass (batch b1; a stand-in after one fix pass). An off-white overshirt worn open over the TEE: a pointed collar lying open on the
# chest (its points lit, a shade line under them), 2 px lit placket edges meeting the tee directly (no dark line), a chest
# pocket (a lit flap over a shade line), a fold toward the hand on her hip, a shirttail hem (the corners rounded, the sides
# higher than the front panels); its own sleeves ROLLED to the elbow (a lit roll a pixel proud of the sleeve, her forearm
# bare under it). From behind a lit collar band, a yoke across the shoulders over a soft seam, a box pleat with one soft
# fold beside it, the light from the left blade, the shirttail curving lower at the centre. Side on the collar at the nape and its point at the chest, the front edge
# pulled back so the tee shows ahead of it, the tails longer at the back and the front than at the side.
_OSHIRT_S = (15, 37, """
..ooooo.....oooo..
.otuuuu.....uuuso.
.otsuuu.....uusso.
.ottsuu.....ustso.
.otttsuu...uustso.
.outttuu...uuttso.
.ouuuuuu...uuttso.
.ousssuu...uuttso.
.outttuu...uutsso.
.outttuu...uussso.
.outttuu...uutsso.
.outttuu...uuttso.
.outttuu...uuttso.
..osssus...ussso..
...ooooo...oooo...
""")
_OSHIRT_N = (15, 37, """
..oooo.......oooo.
.ouuuuuuuuuuuutto.
.ouuuuuuuuuuuttso.
.ouuuuuuuuuuuuuto.
.ottttttttttttsso.
.ouuuuuutuuuuuuso.
.ouuuuuutuuuuuuso.
.ouuuuuutuutuuuso.
.ouuuuuutuutuuuso.
.ouuuuuutuuttuuso.
.ouuuuuutuuttuuso.
.ouuuuuutuutttuso.
..ouuuuutuutttso..
...ouuuuuuuutto...
....oooooooooo....
""")
_OSHIRT_E = (16, 37, """
...ooooooo........
..ouuutttttuuo....
.ouuttttttttuu....
.ouustttttttuu....
.outttttttttuu....
.outttttttttuu....
.outttttttttuu....
.outttttttttuu....
.outtttttttsuu....
.outttttttssuu....
.outtttttttsuu....
.outttttttttuu....
.outttttttttuuo...
.osssoooossssuo...
..ooo....ooooo....
""")
_OSHIRT_W = (16, 37, """
........ooooooo...
....ouutttttssso..
....uuttttttttsso.
....uutttttttusso.
....uutttttttttso.
....uutttttttttso.
....uutttttttttso.
....uutttttttttso.
....uuuttttttttso.
....uuuutttttttso.
....uuuttttttttso.
....uutttttttttso.
...ouutttttttttso.
...ouuuuuoooouuuo.
....ooooo....ooo..
""")
_OSHIRT_FRONT_S0 = (9, 37, """
......oooo
.....ouuut
....ouuutt
...ouuttso
..ouuttso.
.ouuuuuo..
oooooooo..
""")
_OSHIRT_FRONT_S1 = (29, 38, """
.ttsso..
tttssso.
otttsso.
ottsso..
otssro..
.ouuuo..
oooooo..
""")
_OSHIRT_FRONT_E0 = (16, 37, """
.....ooooo.
.....ouuuto
....ouuutto
...ouuuttso
..ouuttso..
.ouuuuuo...
oooooooo...
""")
_OSHIRT_FRONT_W0 = (22, 37, """
.ooooo.....
ouuuto.....
ouuttso....
ouutttso...
.ouuttsso..
..ouuuuuo..
.oooooooo..
""")
_OSHIRT_FRONT_N0 = (11, 37, """
....ooo.
...ouuto
..ouuuto
..ouuuto
..ouutto
...outto
..ouuuo.
.oooooo.
""")
_OSHIRT_FRONT_N1 = (29, 37, """
..oooo...
outttso..
.outttso.
.otttsso.
..otttsso
...ouuuuo
..ooooooo
""")
ITEMS['openshirt'] = {'S': _OSHIRT_S, 'E': _OSHIRT_E, 'N': _OSHIRT_N, 'W': _OSHIRT_W}
ITEM_FRONT['openshirt'] = {'S': [_OSHIRT_FRONT_S0, _OSHIRT_FRONT_S1], 'E': [_OSHIRT_FRONT_E0],
                           'N': [_OSHIRT_FRONT_N0, _OSHIRT_FRONT_N1], 'W': [_OSHIRT_FRONT_W0]}
ITEM_SLOT['openshirt'] = ('outer', 'pl_outer_openshirt', _OUTER_SLOT)
ITEM_PAL['openshirt'] = {'r': '#4a453c', 's': '#6c665a', 't': '#a49e90', 'u': '#d4cec0'}
OUTER_OVER['openshirt'] = 'tee'

# ---- THE TRENCH COAT, round 1 + fix pass (batch b1; a stand-in after one fix pass). Khaki gabardine over the TEE, to the
# boot tops (her boots under the hem), the front parting in a small inverted V at the hem (her legs show: a coat, not a dress):
# double-breasted, wide lapels in the light step open on the tee to a V at the chest with a notch at the collar, the front
# edge left of centre, a belt at the waist in a clearly darker second ramp (outer2) with a bright buckle and the coat
# bloused over it, the skirt flaring a pixel each side, one soft fold from the hand on her hip; its own sleeves, a strap at
# the cuff in the belt's dark with a bright buckle. From behind the storm flap a lit plane on the shoulders, the belt across
# the back to a buckle, a vent up the skirt (a dark line with its lit edge). Side on the collar at the nape, the lapel at the chest, the
# belt to its buckle at the front, the skirt flaring at the back and the front.
_TRENCH_S = (14, 37, """
...ooooo.....oooo...
..otuuuu.....uuuso..
..ottuuu.....uutso..
..ottouuu....uuoso..
..ottttuu...uutsso..
..otttttuu..uttsso..
..outmtturtttmtsso..
..outltturtttltsso..
..outttturttttssso..
..onnnnnqqmmmmmllo..
..ommmmmqllllllllo..
..outttturttttssso..
..outttturttttssso..
.outtttturttttsssso.
.outtttturttttsssso.
.outtttturtttssssso.
.outtttturtttssssso.
.outttto..ottssssso.
.osssso....osssssso.
.oooooo....oooooooo.
""")
_TRENCH_N = (14, 37, """
...oooo.......oooo..
..ouuuuutttttttsso..
..ouuuuttttttttsso..
..ouuuttttttttssso..
..ouuuutttttttssso..
..ouuuutttttttssso..
..ouuuutttttttssso..
..ouuuttttttttssso..
..ouuutttttttsssso..
..onnnnmmmqqmmmllo..
..ommmmlllqllllllo..
..ouutttttttttssso..
..ouutttttttttssso..
.ouuttttttruttttsso.
.ouuttttttruttttsso.
.outttttttrutttssso.
.outttttttrutttssso.
.outttttttrutttssso.
.ossssssssrssssssso.
.oooooooooooooooooo.
""")
_TRENCH_E = (15, 37, """
....ooooooo.........
...ouuutttttuuuo....
..ouuutttttuuuuo....
..ouuttttttouuuo....
..outtttttttuuo.....
..outtttttttttsso...
..outtttttttttsso...
..outtttttttttsso...
..outtttttttttsso...
..onnnmmmmmmmmlqo...
..ommmllllllllllo...
..outtttttttttsso...
..outttttttttssso...
.outtttttttttssso...
.outttttttttsssso...
.outtttttttttsssso..
.outtttttttttsssso..
.outtttttttttsssso..
.ossssssssssssssso..
.ooooooooooooooooo..
""")
_TRENCH_W = (15, 37, """
.........ooooooo....
....ouuutttttuuuo...
....ouuuutttttuuuo..
....ouuuottttttsso..
.....ouuttttttttso..
...outttttttttttso..
...outttttttttttso..
...outttttttttttso..
...outttttttttttso..
...oqlmmmmmmmmnnno..
...ollllllllllmmmo..
...outttttttttttso..
...outttttttttttso..
...outtttttttttttso.
...outtttttttttttso.
..outttttttttttttso.
..outttttttttttttso.
..outttttttttttttso.
..outttttttttttttto.
..ooooooooooooooooo.
""")
_TRENCH_FRONT_E0 = (16, 37, """
.....ooooo.
.....ouuuto
....ouuutto
...ouuuttso
..ouuttso..
.ouuttso...
outttso....
ottttto....
ollllqo....
.oooo......
""")
_TRENCH_FRONT_N0 = (11, 37, """
....ooo.
...ouuto
..ouuuto
..ouuuto
..ouutto
...outto
..outso.
..outso.
..outso.
..otsso.
.otttto.
.olllqo.
""")
_TRENCH_FRONT_N1 = (29, 37, """
..oooo...
outttso..
.outttso.
.otttsso.
..otttsso
...ottsso
...otssso
...otttto
...olllqo
""")
_TRENCH_FRONT_S0 = (9, 37, """
......oooo
.....ouuut
....ouuutt
...ouuttso
..ouuttso.
.ouuttso..
outttso...
ottttto...
ollllqo...
.ooo......
""")
_TRENCH_FRONT_S1 = (29, 38, """
.ttsso..
tttssso.
otttsso.
ottsso..
otssro..
.otsso..
.otsso..
.otsso..
.otssro.
.otttto.
.olllqo.
""")
_TRENCH_FRONT_W0 = (22, 37, """
.ooooo.....
ouuuto.....
ouuttso....
ouutttso...
.ouuttsso..
..ouuttso..
...outttso.
....ottttto
....ollllqo
.........o.
""")
ITEMS['trench'] = {'S': _TRENCH_S, 'E': _TRENCH_E, 'N': _TRENCH_N, 'W': _TRENCH_W}
ITEM_FRONT['trench'] = {'S': [_TRENCH_FRONT_S0, _TRENCH_FRONT_S1], 'E': [_TRENCH_FRONT_E0], 'N': [_TRENCH_FRONT_N0, _TRENCH_FRONT_N1], 'W': [_TRENCH_FRONT_W0]}
ITEM_SLOT['trench'] = ('outer', 'pl_outer_trench', dict(_OUTER_SLOT, outer2=('outer2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})))
ITEM_PAL['trench'] = {'r': '#3e3220', 's': '#5e4c32', 't': '#7e6a48', 'u': '#e0cc9c',
                      'l': '#2a2016', 'm': '#3e3020', 'n': '#5a4830', 'q': '#f0dc98'}
OUTER_OVER['trench'] = 'tee'

# ---- THE RAINCOAT, round 1 + fix pass (batch b1; a stand-in after one fix pass; critic A had it BLOCKING: facing W a blank
# slab, side on the hood a second shoulder, from behind the trench's outline). An ochre oilskin slicker over the LONG TEE,
# closed to the throat, to the boot tops, flaring three pixels each side by the hem: the hood's rim round the neck showing
# its lining (a teal second ramp, outer2), a 2 px placket, a sheen down the lit front broken in two, a fold from the hand on
# her hip; its own sleeves flaring at the cuff (lit, then mid). From behind the hood's top rising over her nape (painted
# after her head) and the hood lying down the upper back, outlined, its opening dark and lined, its lower edge curving to a
# tip; the skirt flaring. Side on the hood a lobe lying down the back from the nape (its mouth dark and lined, its tip
# down), the placket a lit edge over a dark line near the front, one broken fold of sheen (two lit streaks), the hem in shade.
_RAIN_S = (13, 36, """
.....oooo.....ooo.....
....onnnm.....mmlo....
...ouusssuutttsssso...
...outtttturtttttso...
...otuuttturttttsso...
...otuuttturttttsso...
...otuuttturttttsso...
...otuuttturttttsso...
...otuuttturttttsso...
...otttttturttttsso...
...otttttturtttssso...
...ottuttturttsssso...
...ottuttturttsssso...
...ottuttturttsssso...
..outtuttturtttsssso..
..outtuttturtttsssso..
.outtttttturttttsssso.
.outtttttturttttsssso.
.outtttttturttttsssso.
ossssssssssrssssssssso
oooooooooooooooooooooo
""")
_RAIN_N = (13, 37, """
....oooouuuutttoooo...
...ouuouuuuutttotso...
...ouonrrrrrrrmosso...
...ououuuuttttsosso...
...ououutttttssosso...
...ouuouttttssotsso...
...ouuuotttssottsso...
...ouuuuosssottssso...
...ouuuuuoootttssso...
...ouuuutttttttssso...
...ouuuutttttttssso...
...ouuuutttttttssso...
...ouuuutttttttssso...
..ouuuttttttttttssso..
..ouuuttttttttttssso..
.ouutttttttttttttssso.
.ouutttttttttttttssso.
.ouutttttttttttttssso.
osssssssssssssssssssso
oooooooooooooooooooooo
""")
_RAIN_E = (14, 37, """
...oooooooo...........
..oqqnotttttttttsso...
.ouqnoutttttttturso...
.ouunoutttttttturso...
.ouutoutttttttturso...
.outsoutttttttturso...
..otsoutttttttturso...
...osouttuutttturso...
...outttuuttttturso...
...outttuuttttturso...
...outttuuttttturso...
...outttttttttturso...
...outtttuutttturso...
..outttttuutttturso...
..outttttuutttturso...
.outttttttuutttursso..
.outtttttttttttursso..
.outtttttttttttursso..
.ossssssssssssssssso..
.ooooooooooooooooooo..
""")
_RAIN_W = (14, 37, """
...........oooooooo...
...ouutttttttttonqqo..
...ouruttttttttsonquo.
...ouruttttttttsonuuo.
...ouruttttttttsotuuo.
...ouruttttttttsoutuo.
...ouruttttttttsouto..
...ouruttttuuttsouo...
...ourutttttuutttso...
...ourutttttuutttso...
...ourutttttuutttso...
...ouruttttttttttso...
...ouruttttuuttttso...
...ouruttttuutttttso..
...ouruttttuutttttso..
..ouurutttuutttttttso.
..ouuruttttttttttttso.
..ouuruttttttttttttso.
..ossssssssssssssssso.
..ooooooooooooooooooo.
""")
_RAIN_NECK_N = (19, 35, """
.oooooooo.
ouuuutttso
""")
_RAIN_FRONT_E0 = (15, 37, """
......ooooo..
......ouuuto.
.....ouuutto.
....ouuuttso.
...ouuttso...
..ouuttso....
ooutttsoo....
ouuuuuuuo....
ottttttto....
ooooooooo....
""")
_RAIN_FRONT_N0 = (10, 37, """
.....ooo..
....ouuto.
...ouuuto.
...ouuuto.
...ouutto.
....outto.
...outso..
...outso..
...outso..
.oootssoo.
.ouuuuuuo.
.otttttto.
.oooooooo.
""")
_RAIN_FRONT_N1 = (28, 37, """
...oooo....
.outttso...
..outttso..
..otttsso..
...otttsso.
....ottsso.
...ootssso.
...ouuuuuo.
...ottttto.
...ooooooo.
""")
_RAIN_FRONT_S0 = (8, 37, """
.......oooo.
......ouuut.
.....ouuutt.
....ouuttso.
...ouuttso..
..ouuttso...
ooutttsoo...
ouuuuuuuo...
ottttttto...
ooooooooo...
""")
_RAIN_FRONT_S1 = (28, 38, """
..ttsso...
.tttssso..
.otttsso..
.ottsso...
.otssro...
..otsso...
..otsso...
..otsso...
.ootssroo.
.ouuuuuuo.
.otttttto.
.oooooooo.
""")
_RAIN_FRONT_W0 = (21, 37, """
..ooooo......
.ouuuto......
.ouuttso.....
.ouutttso....
..ouuttsso...
...ouuttso...
....outttsooo
....ouuuuuuuo
....ottttttto
....ooooooooo
""")
ITEMS['raincoat'] = {'S': _RAIN_S, 'E': _RAIN_E, 'N': _RAIN_N, 'W': _RAIN_W}
ITEM_FRONT['raincoat'] = {'S': [_RAIN_FRONT_S0, _RAIN_FRONT_S1], 'E': [_RAIN_FRONT_E0], 'N': [_RAIN_FRONT_N0, _RAIN_FRONT_N1], 'W': [_RAIN_FRONT_W0]}
ITEM_NECK['raincoat'] = {'N': [_RAIN_NECK_N]}
ITEM_SLOT['raincoat'] = ('outer', 'pl_outer_raincoat', dict(_OUTER_SLOT, outer2=('outer2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})))
ITEM_PAL['raincoat'] = {'r': '#3a2c0a', 's': '#6a5014', 't': '#8e701e', 'u': '#d0ac40',
                        'l': '#1e2e2e', 'm': '#2e4848', 'n': '#4a6c6a', 'q': '#6e908c'}
OUTER_OVER['raincoat'] = 'longtee'


# ==================================================================================================================== BATCH B3
# The next group (breadth before depth): the maker's low-cut top and its cleavage option, for the adult player (OWNER_QUEUE
# 74: attractive, natural, everyday clothes, nothing sexual; young adult, realistic), and the long coat. Each neckline opens
# only onto her own skin, between her camisole's straps down to the camisole's top; the modesty check is unchanged.

# ---- THE LOW-CUT TOP, round 1 + fix pass (batch b3; a stand-in). A fitted summer top in warm rose-red, worn with her
# trousers and boots: a scoop with rounded corners a row under the tee's, between her camisole's straps, edged in the
# fabric's own steps (no black line); cap sleeves over her bare upper arms (from behind a sliver below her hair); a fold
# pulling from the hand on her hip, the light on the upper left chest; a curved hem a row longer than the tee's (it covers
# her briefs in any outfit). Side on the cloth over the shoulder to the base of the neck, a small wedge of skin in front.
_LC_S = (15, 37, """
..ooooo.....oooo..
.oUUUUU.....UTRRo.
oUUUUTUU...RRTRRo.
.oUUTTTURRRRTTRRo.
..oUUUTTTTTTTRRQo.
...oUUTTTTRRRRQo..
...oUTTTTTTTRRQo..
...oTTTTTTRTRRQo..
...oTTTTTRRRTRQo..
...oTTTTTTRRRRQo..
...oTTTTTRRRRRQo..
...oTTTTTTRRRRQo..
...oTTTTRRRRRRQo..
....ooooooooooo...
""")
_LC_N = (15, 37, """
..oooo.......oooo.
.oUUUUoooooooTRRo.
.oUUUUUUUUTTTRRQo.
.oUUUUTTTTTTRRRQo.
..oUUUUTTTTTRRRQo.
...oUUTTTTTRRRQo..
...oUTTTTTRTRRQo..
...oTTTTTRRTRRQo..
...oTTTTRRTTRRQo..
...oTTTTTTTRRRQo..
...oTTTTTRRRRRQo..
...oTTTTRRRRRRQo..
...oTTTRRRRRRRQo..
....ooooooooooo...
""")
_LC_E = (17, 37, """
..ooooooo........
..oUUUUTTTUUTU...
..oUUUTTTUUTT....
..oUUTTTTTTTURRo.
..oUUTTTTTTTRRQo.
..oUUTTTTTRRRRo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oTTTTTRRRRRQo..
..oTTTTRRRRRRQo..
..oTTTRRRRRRQo...
...oooooooooo....
""")
_LC_W = (16, 37, """
........ooooooo..
...RTRRTTTRRRRo..
....TTRRTTTRRRo..
.oUURTTTTTTTRRo..
.oQUUTTTTTTTRRo..
..oUUUUTTTTTRRo..
..oQUUUTTTTTRRo..
..oQUUUTTTTTRRo..
..oQUUUTTTTTRRo..
..oQUUUTTTTTRRo..
..oQUUUUUTTTTTo..
..oQUUUUUUTTTTo..
...oQUUUUUUTTTo..
....oooooooooo...
""")
_LC_FRONT_E0 = (18, 37, """
...ooooo.
...oUUUTo
..oUUUTTo
.oooooooo
""")
_LC_FRONT_N0 = (12, 37, """
...ooo..
..oUUTo.
.oUUUTTo
.oUUTTRo
.oTTRRRo
..ooooo.
""")
_LC_FRONT_N1 = (29, 37, """
..oooo...
.oTRRQo..
.oRRRRQo.
.ooooooo.
""")
_LC_FRONT_S0 = (10, 37, """
.....oooo
....oUUUU
...oUUUTT
..ooooooo
""")
_LC_FRONT_S1 = (28, 38, """
..TRRQo..
.TRRRQQo.
.ooooooo.
""")
_LC_FRONT_W0 = (21, 37, """
..ooooo..
.oUUUTo..
.oUUTTTo.
.ooooooo.
""")
ITEMS['lowcut'] = {'S': _LC_S, 'E': _LC_E, 'N': _LC_N, 'W': _LC_W}
ITEM_FRONT['lowcut'] = {'S': [_LC_FRONT_S0, _LC_FRONT_S1], 'E': [_LC_FRONT_E0], 'N': [_LC_FRONT_N0, _LC_FRONT_N1], 'W': [_LC_FRONT_W0]}
ITEM_SLOT['lowcut'] = ('top', 'pl_top_lowcut', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4})})
ITEM_PAL['lowcut'] = {'Q': '#5a2030', 'R': '#843444', 'T': '#b0525c', 'U': '#d87a78'}

# ---- THE LOW-CUT TOP, LOWER-NECKLINE OPTION, round 1 + fix pass (batch b3; a stand-in; in the maker a "Low-cut neckline"
# choice on the top). The same top with a soft V two rows deeper than the scoop at its point: where the form turns, 2 px of
# her own skin's shade, and over her camisole her skin, both in the garment's own layer (letters 2 and 3, keyed in a
# 'skin' slot so the game gives them her skin colour); her base unchanged and her underclothes never shown. Side on the
# wedge of skin a row deeper.
_LCCL_S = (15, 37, """
..ooooo.....oooo..
.oUUUUU.....UTRRo.
oUUUUTU.....RTRRo.
.oUUTTTU.2.RTTRRo.
..oUUUTT32RTTRRQo.
...oUUTTRRRRRRQo..
...oUTTTTTTTRRQo..
...oTTTTTTRTRRQo..
...oTTTTTRRRTRQo..
...oTTTTTTRRRRQo..
...oTTTTTRRRRRQo..
...oTTTTTTRRRRQo..
...oTTTTRRRRRRQo..
....ooooooooooo...
""")
_LCCL_N = (15, 37, """
..oooo.......oooo.
.oUUUUoooooooTRRo.
.oUUUUUUUUTTTRRQo.
.oUUUUTTTTTTRRRQo.
..oUUUUTTTTTRRRQo.
...oUUTTTTTRRRQo..
...oUTTTTTRTRRQo..
...oTTTTTRRTRRQo..
...oTTTTRRTTRRQo..
...oTTTTTTTRRRQo..
...oTTTTTRRRRRQo..
...oTTTTRRRRRRQo..
...oTTTRRRRRRRQo..
....ooooooooooo...
""")
_LCCL_E = (17, 37, """
..ooooooo........
..oUUUUTTTUUTU...
..oUUUTTTUUTT....
..oUUTTTTTTTU....
..oUUTTTTTTTRRQo.
..oUUTTTTTRRRRo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oUUTTTTTRRRQo..
..oTTTTTRRRRRQo..
..oTTTTRRRRRRQo..
..oTTTRRRRRRQo...
...oooooooooo....
""")
_LCCL_W = (16, 37, """
........ooooooo..
...RTRRTTTRRRRo..
....TTRRTTTRRRo..
....RTTTTTTTRRo..
.oQUUTTTTTTTRRo..
..oUUUUTTTTTRRo..
..oQUUUTTTTTRRo..
..oQUUUTTTTTRRo..
..oQUUUTTTTTRRo..
..oQUUUTTTTTRRo..
..oQUUUUUTTTTTo..
..oQUUUUUUTTTTo..
...oQUUUUUUTTTo..
....oooooooooo...
""")
_LCCL_FRONT_E0 = (18, 37, """
...ooooo.
...oUUUTo
..oUUUTTo
.oooooooo
""")
_LCCL_FRONT_N0 = (12, 37, """
...ooo..
..oUUTo.
.oUUUTTo
.oUUTTRo
.oTTRRRo
..ooooo.
""")
_LCCL_FRONT_N1 = (29, 37, """
..oooo...
.oTRRQo..
.oRRRRQo.
.ooooooo.
""")
_LCCL_FRONT_S0 = (10, 37, """
.....oooo
....oUUUU
...oUUUTT
..ooooooo
""")
_LCCL_FRONT_S1 = (28, 38, """
..TRRQo..
.TRRRQQo.
.ooooooo.
""")
_LCCL_FRONT_W0 = (21, 37, """
..ooooo..
.oUUUTo..
.oUUTTTo.
.ooooooo.
""")
ITEMS['lowcut_cl'] = {'S': _LCCL_S, 'E': _LCCL_E, 'N': _LCCL_N, 'W': _LCCL_W}
ITEM_FRONT['lowcut_cl'] = {'S': [_LCCL_FRONT_S0, _LCCL_FRONT_S1], 'E': [_LCCL_FRONT_E0], 'N': [_LCCL_FRONT_N0, _LCCL_FRONT_N1], 'W': [_LCCL_FRONT_W0]}
ITEM_SLOT['lowcut_cl'] = ('top', 'pl_top_lowcut_cl', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4}), 'skin': ('skin', 'skin', {'2': 2, '3': 3})})
ITEM_PAL['lowcut_cl'] = {'Q': '#5a2030', 'R': '#843444', 'T': '#b0525c', 'U': '#d87a78', '2': '#de7e6e', '3': '#fcc49c'}

# ---- THE LONG COAT, round 1 + fix pass (batch b3; it PASSED: 6.0 and 6.0, within half a point of the best hidden coat in
# both critiques). A camel-grey wool overcoat over the TEE, single-breasted, to the boot tops (her
# boots under the hem): a dark velvet collar and lapels in a second ramp (outer2), open on the tee at the throat; a straight
# hem with a slit each side; buttons down the front; its own sleeves into turned-back cuffs. From behind the dark collar
# right across the neck, the light from the left blade, a vent up the skirt. Side on shade under the sleeve to the cuff,
# one long fold from the elbow to the hem, the waist in a pixel, a slit at the back of the hem.
_LCOAT_S = (14, 37, """
...ooooo.....oooo...
..otnnnn.....nnnso..
..ottnnn.....nntso..
..ottonnn....nnoso..
..ottttnn...nntsso..
..otttttnn..nttsso..
..outttturtttttsso..
..outttturtttttsso..
..outttturqtttssso..
..outttturmtttssso..
..outttturttttssso..
..outttturttttssso..
..outttturqtttssso..
.outtttturmtttsssso.
.outtttturttttsssso.
.outtttturtttssssso.
.oottttturtttssssoo.
.oottttrurtttssssoo.
.oosssossssosssssoo.
.oooooooooooooooooo.
""")
_LCOAT_N = (14, 37, """
...oooo.......oooo..
..onnnnnnnnnnnnnno..
..ommmmmmmmmmmmmmo..
..ouuuttttttttssso..
..ouuuutttttttssso..
..ouuuutttttttssso..
..ouuuutttttttssso..
..ouuuttttttttssso..
..ouuutttttttsssso..
..ouuutttttttsssso..
..ouuutttttttsssso..
..ouutttttttttssso..
..ouutttttttttssso..
.ouuttttttruttttsso.
.ouuttttttruttttsso.
.outttttttrutttssso.
.outttttttrutttssso.
.outttttttrutttssso.
.ossssssssrssssssso.
.oooooooooooooooooo.
""")
_LCOAT_E = (15, 37, """
....ooooooo.........
...ouuutttttmmmo....
..ouuutttttmmmmo....
..ouuttttttommmo....
..outtttttstmmo.....
..outttttsttttsso...
..outtttstttttsso...
..outtttstttttsso...
...ottttstttttso....
...ottttttttttso....
...ottttttttttso....
..outtttstttttsso...
..outtttsttttssso...
.outttttsstttssso...
.outtttttsstsssso...
.outttttttsstsssso..
.ouotttttttstsssso..
.ouottttttttssssso..
.osossssssssssssso..
.ooooooooooooooooo..
""")
_LCOAT_W = (15, 37, """
.........ooooooo....
....ommmtttttuuuo...
....ommmmtttttuuuo..
....ommmottttttsso..
.....ommtuttttttso..
...outttttutttttso..
...outtttttuttttso..
...outtttttuttttso..
....outttttutttto...
....outttttttttto...
....outttttttttto...
...outtttttuttttso..
...outtttttuttttso..
...outttttuutttttso.
...outtttuuttttttso.
..outtttuutttttttso.
..outtttutttttttoso.
..outtttttttttttoso.
..osssssssssssssoso.
..ooooooooooooooooo.
""")
_LCOAT_FRONT_E0 = (16, 37, """
.....ooooo.
.....ouuuto
....ouuutto
...ouuuttso
..ouuttso..
.ouuttso...
ooooooo....
ouuuuuo....
ossssso....
.oooo......
""")
_LCOAT_FRONT_N0 = (11, 37, """
....ooo.
...ouuto
..ouuuto
..ouuuto
..ouutto
...outto
..outso.
..outso.
..outso.
..ooooo.
.ouuuuo.
.osssso.
""")
_LCOAT_FRONT_N1 = (29, 37, """
..oooo...
outttso..
.outttso.
.otttsso.
..otttsso
...ottsso
...oooooo
...ouuuuo
...osssso
""")
_LCOAT_FRONT_S0 = (9, 37, """
......oooo
.....ouuut
....ouuutt
...ouuttso
..ouuttso.
.ouuttso..
ooooooo...
ouuuuuo...
ossssso...
.ooo......
""")
_LCOAT_FRONT_S1 = (29, 38, """
.ttsso..
tttssso.
otttsso.
ottsso..
otssro..
.otsso..
.otsso..
.otsso..
.oooooo.
.ouuuuo.
.osssso.
""")
_LCOAT_FRONT_W0 = (22, 37, """
.ooooo.....
ouuuuo.....
ouuuuto....
ouuuutto...
.ouuuuuto..
..ouuuuto..
...ooooooo.
....ouuuuuo
....ossssso
.........o.
""")
ITEMS['longcoat'] = {'S': _LCOAT_S, 'E': _LCOAT_E, 'N': _LCOAT_N, 'W': _LCOAT_W}
ITEM_FRONT['longcoat'] = {'S': [_LCOAT_FRONT_S0, _LCOAT_FRONT_S1], 'E': [_LCOAT_FRONT_E0], 'N': [_LCOAT_FRONT_N0, _LCOAT_FRONT_N1], 'W': [_LCOAT_FRONT_W0]}
ITEM_SLOT['longcoat'] = ('outer', 'pl_outer_longcoat', dict(_OUTER_SLOT, outer2=('outer2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})))
ITEM_PAL['longcoat'] = {'r': '#2a221c', 's': '#463a30', 't': '#6a5a4a', 'u': '#9a8670',
                        'l': '#16121a', 'm': '#2a2430', 'n': '#423a48', 'q': '#6a6070'}
OUTER_OVER['longcoat'] = 'tee'


# ==================================================================================================================== BATCH B4
# Breadth before depth: three of the maker's bottoms with no new drawing yet, round 1 of each after its fix pass, seen in every
# frame and with every top: the work trousers drawn as everyday jeans (PASSED), the long skirt and the mini skirt; each worn
# with the tee and her riding boots.
# ---- THE JEANS (the maker's work trousers), round 1 and its fix pass (batch b4). Everyday blue denim on her trousers' own legs:
# curved front pockets and a fly seam in the dark step, a faded highlight down the thigh, the easy knee lit, turned-up
# cuffs (a lit row over a mid row) over the boot tops. From behind two patch pockets a step darker than the cloth below
# the tee's hem, the right leg a step under the left, a gap between the cuffs. Facing W the leading leg and its cuff are lit
# (her front is the lit side), the trailing leg a step down.
_JEANS_S = (15, 46, """
...oNNMMMMMMMMHo..
...oNMMMMMMMMMHo..
...oNGMMMGMMGHHo..
...oNGMMMGMMGHo...
...oNNMHoMMMHGo...
...oNNMHoMMHGo....
...oNMMHoNMHGo....
...oNMMHoNNHGo....
...oNMMHooNMHGoo..
..oNNNNNo.oNNNNHo.
..oMMMMHo.oMMMMHo.
""")
_JEANS_N = (18, 46, """
oNNMMMMMMMMHo
oNMGGGGGGGGHo
oNNNNMGMNNNMo
oNHHHMGMHHHMo
oNHHHMGMHHHMo
.oNMHMoMHGHo.
.oNMMHoMHHGo.
.oNMHHoHMHGo.
.oNMMHoMHHGo.
oNNNNooMMMMHo
oMMMHooHHHHGo
""")
_JEANS_E = (16, 46, """
...oMMMMMMMMMHo...
...oNNMMMMMMMHo...
...oNNNMMMMGMHo...
...oNMMHMMMMGHo...
...oNMMHMMMMHHo...
....oNMHMMMMHo....
...oNMHoNNMMHGo...
...oNMHooNNMHGo...
...oNMHo.oNMMHHo..
..oNNNNo.oNNNNNo..
..oMMMHo..oMMHo...
""")
_JEANS_W = (17, 46, """
..oNNMMMMMMHo.
..oNMMMMMMHHo.
..oNMGMMMMHGo.
..oNGMMMMMHHGo
.oNNMMMMHMHGo.
..oNMMMMHHGo..
.oNNMMHGoHHGo.
.oNNMHGooHHGo.
oNNMMHo.oHHGo.
oNNNNNo.oMMMHo
.oMMHo..oHHHGo
""")
ITEMS['worktrousers'] = {'S': _JEANS_S, 'E': _JEANS_E, 'N': _JEANS_N, 'W': _JEANS_W}
ITEM_SLOT['worktrousers'] = ('bottom', 'pl_bottom_worktrousers', {'bottom': ('bottom', 'cloth', {'G': 1, 'H': 2, 'M': 3, 'N': 4})})
ITEM_PAL['worktrousers'] = {'G': '#1c2a44', 'H': '#2c4064', 'M': '#40598a', 'N': '#6c88b6'}
# ---- THE LONG SKIRT, round 1 and its fix pass (batch b4). A soft A-line skirt in dusty rose from a waistband to the boot tops
# (her boots under the hem): two folds, each a lit ridge with its shade valley widening as it falls, the light at the
# left edge, the shade at the right; the hem ends at the cloth's own edge, rounds up at both sides and is notched where a
# fold turns under. Side on one field with its two folds, fuller behind.
_LSKIRT_S = (15, 46, """
...oNNNNNNNNNNNo...
...oHHHHHHHHHHHo...
...oNMMHMMMNHMGo...
..oNMMHMMMMNHMHGo..
..oNMMHMMMMNHMHGo..
..oNMNHHMMMNHMHGo..
.oNMMNHHMMMMNHMHGo.
.oNMMNHHMMMMNHHHGo.
.oNMMNHHMMMMNHHHGo.
oNMMMNHHMMMMNHHMHGo
oNMMMNHHHMMMNHHMHGo
.oNNNNooHNNNNNoNHo.
..oooo..oooooo.oo..
""")
_LSKIRT_N = (15, 46, """
...oNNNNNNNNNNNo...
...oHHHHHHHHHHHo...
...oNMMMMHMMMHGo...
..oNMMMNHMMMMMHGo..
..oNMMMNHMMMMMHGo..
..oNMMMNHHMMMMHGo..
.oNMMMMNHHMMMNHHGo.
.oNMMMMNHHMMMNHHGo.
.oNMMMMNHHMMMNHHGo.
oNMMMMMNHHHMMMNHHGo
oNMMMMMNHHHMMMNHHGo
.oNNNNNNooHNNNoHHo.
..oooooo..oooo.oo..
""")
_LSKIRT_E = (15, 46, """
...oNNNNNNNNNNNo..
...oHHHHHHHHHHHo..
..oNMMMHMMMMMHGo..
..oNMMMHMMMMMHGo..
..oNMMMHMMMMMHGo..
.oNMMMNHMMMMMMHGo.
.oNMMMNHMMMMNHHGo.
.oNMMMNHHMMMNHHGo.
oNMMMMNHHMMMNHHGo.
oNMMMMNHHMMMMNHHGo
oNMMMMNHHHMMMNHHGo
.oNNNNNHoHNNNNoHHo
..oooooo.ooooo.oo.
""")
_LSKIRT_W = (16, 46, """
..oNNNNNNNNNNNo...
..oHHHHHHHHHHHo...
..oNMMMMMNHMMHGo..
..oNMMMMMNHMMHGo..
..oNMMMMMNHMMHGo..
.oNMMMMMMNHMMHHGo.
.oNMMNHMMNHMMMHGo.
.oNMMNHMMNHHMMHGo.
.oNMMNHMMMNHHMMHGo
oNMMNHHMMMNHHMMHGo
oNMMNHHMMMNHHHMHGo
oNNNNoHNNNNooNNHo.
.oooo.ooooo..ooo..
""")
ITEMS['longskirt'] = {'S': _LSKIRT_S, 'E': _LSKIRT_E, 'N': _LSKIRT_N, 'W': _LSKIRT_W}
ITEM_SLOT['longskirt'] = ('bottom', 'pl_bottom_longskirt', {'bottom': ('bottom', 'cloth', {'G': 1, 'H': 2, 'M': 3, 'N': 4})})
ITEM_PAL['longskirt'] = {'G': '#40222e', 'H': '#66394a', 'M': '#935668', 'N': '#c08290'}
# ---- THE MINI SKIRT, round 1 and its fix pass (batch b4; a stand-in). A short A-line skirt in mustard, a flat lit box-pleat
# panel at the centre front between two dark pleat lines, the left side in the mid step, the right in shade; from behind it
# goes from light on the left to dark on the right past one pleat line; side on one side seam. Its hem rounds up at both
# sides. It covers her briefs; her legs are bare under it to the boots.
_MSKIRT_S = (16, 46, """
..oNNNNNNNNNNNo..
..oHHHHHHHHHHHo..
..oMGNNNNNNNGHo..
..oMGNNNNNNNGHo..
.oMMGNNNNNNNGHHo.
oMMMGNNNNNNNGHHHo
oMMGNNNNNNNNNGHHo
.ooooooooooooooo.
""")
_MSKIRT_N = (16, 46, """
..oNNNNNNNNNNNo..
..oHHHHHHHHHHHo..
..oNNMMMGMMHHGo..
..oNNMMMGMMHHGo..
.oNNNMMMGMMMHHGo.
oNNNMMMMGMMMHHHGo
oNNNNMMMGHMMHHHGo
.ooooooooooooooo.
""")
_MSKIRT_E = (16, 46, """
..oNNNNNNNNNNNo.
..oHHHHHHHHHHHo.
..oNMMMGMMMMHGo.
..oNMMMGMMMMHGo.
.oNNMMMGMMMMMHGo
oNNMMMGMMMMMMHGo
oNNMMGHMMMMMMHGo
.oooooooooooooo.
""")
_MSKIRT_W = (17, 46, """
.oNNNNNNNNNNNo..
.oHHHHHHHHHHHo..
.oNNMMMMGMMHGo..
.oNNMMMMGMMHGo..
oNNNMMMMGMMHHGo.
oNNNMMMMGMMMHHGo
oNNNMMMMMGHMMHGo
.oooooooooooooo.
""")
ITEMS['miniskirt'] = {'S': _MSKIRT_S, 'E': _MSKIRT_E, 'N': _MSKIRT_N, 'W': _MSKIRT_W}
ITEM_SLOT['miniskirt'] = ('bottom', 'pl_bottom_miniskirt', {'bottom': ('bottom', 'cloth', {'G': 1, 'H': 2, 'M': 3, 'N': 4})})
ITEM_PAL['miniskirt'] = {'G': '#4a2c12', 'H': '#77501e', 'M': '#a0742e', 'N': '#c89c4c'}


# ==================================================================================================================== BATCH B5
# Two more of the maker's bottoms, round 1 of each, worn with the tee and her riding boots: the pleated skirt and the short
# shorts.
# ---- THE PLEATED SKIRT, round 1 (batch b5). Deep teal, to the knee: four broad knife pleats, each a lit fold edge, its flat
# face and the dark line where it lies on the next, opening as they fall; the hem parts at every pleat.
_PLEAT_S = (15, 46, """
...oNNNNNNNNNNNo...
...oHHHHHHHHHHHo...
...oNMHMMHMMHMHo...
..oNMMHNMHNMHMHGo..
..oNMMHNMGNMGMHGo..
.oNMMGNMMGMMHGHHGo.
.oNMMGNMMGNMHGMHGo.
oNNMMoNMMoNMHGMHHGo
oNNNMoNNMoNMHoMHHGo
.oooooNMHoooo.oooo.
......ooo..........
""")
_PLEAT_N = (15, 46, """
...oNNNNNNNNNNNo...
...oHHHHHHHHHHHo...
...oNMHNMHMMHHGo...
..oNNMHNMHMMHHHGo..
..oNNMGNMHMMGHHGo..
.oNNMGNMMGMMHGHHGo.
.oNNMGNMMGMMHGHHGo.
oNNMMoNMMoMMHGHHGGo
oNNNMoNNMoMMHoHHHGo
.oooooNMHoooo.oooo.
......ooo..........
""")
_PLEAT_E = (15, 46, """
...oNNNNNNNNNNNo...
...oHHHHHHHHHHHo...
..oNMHNMHMMMHMHo...
..oNMHNMHMMMHMHo...
.oNMMHNMHMMMGMHGo..
.oNMMGNMGNMMGMHGo..
oNNMGNMMGNMHGMHHGo.
oNNMoNMMoNMHGMHHGo.
oNNMoNNMoNNMHoMHHGo
.ooooNMHooooo.oooo.
.....ooo...........
""")
_PLEAT_W = (15, 46, """
...oNNNNNNNNNNNo...
...oHHHHHHHHHHHo...
...oNMHNMMHMMHHGo..
...oNMHNMMHMMHHGo..
..oNNMHNMMHMMGMHGo.
..oNNMGNMMGMMGMHGo.
.oNNMMGNMMGNMHGMHGo
.oNNMMGNMMoNMHGMHGo
oNNNMoNNMMoNMHoMHGo
.oooooNMMHoooo.ooo.
......oooo.........
""")
ITEMS['pleated'] = {'S': _PLEAT_S, 'E': _PLEAT_E, 'N': _PLEAT_N, 'W': _PLEAT_W}
ITEM_SLOT['pleated'] = ('bottom', 'pl_bottom_pleated', {'bottom': ('bottom', 'cloth', {'G': 1, 'H': 2, 'M': 3, 'N': 4})})
ITEM_PAL['pleated'] = {'G': '#16283c', 'H': '#25465c', 'M': '#386878', 'N': '#6498a0'}
# ---- THE SHORT SHORTS, round 1 (batch b5). Washed denim, two rows shorter than the shorts: a buttoned waistband, slanted
# front pockets, two patch pockets behind, a turned-up pale cuff that rises at the outer hip (side on it opens at the seam).
_SSHORTS_S = (18, 45, """
.ooooooooooo.
oNNNNNGNNNNMo
oHHHHHHHHHHHo
oNGMMMGMMMGHo
oNMMMMGMMMHHo
oNMMMHoMMMHGo
oNMMMHoMMMHGo
.oNNNNoNNNMo.
..ooo...ooo..
""")
_SSHORTS_N = (18, 45, """
.ooooooooooo.
oNNNNNNNNNNMo
oHHHHHHHHHHHo
oNNNNMGMNNNMo
oNHHHMGMHHHMo
oNHHHMoMHHHHo
oNMMMMoMMMMHo
.oNNNNoNNNMo.
..ooo...ooo..
""")
_SSHORTS_E = (19, 45, """
.ooooooooooo.
oNNNNNNNNMMHo
oHHHHHHHHHHHo
oNMMMHMMMMHGo
oNMMMHMMMHHGo
.oNMMHMMMHGo.
.oNMMHHHHGGo.
.oHHHoNNNNNo.
..ooo.ooooo..
""")
_SSHORTS_W = (17, 45, """
.ooooooooooo.
oNNNNNNNNMMHo
oHHHHHHHHHHHo
oNNMMMMHMMHGo
oNNMMMMHMMHGo
oNNMMMMHMHGo.
oNMHHHHHMHGo.
oNNNNNNoHHHo.
.oooooo.ooo..
""")
ITEMS['shortshorts'] = {'S': _SSHORTS_S, 'E': _SSHORTS_E, 'N': _SSHORTS_N, 'W': _SSHORTS_W}
ITEM_SLOT['shortshorts'] = ('bottom', 'pl_bottom_shortshorts', {'bottom': ('bottom', 'cloth', {'G': 1, 'H': 2, 'M': 3, 'N': 4})})
ITEM_PAL['shortshorts'] = {'G': '#263a56', 'H': '#39587c', 'M': '#527299', 'N': '#8caaca'}


# ==================================================================================================================== BATCH B6
# Her shoes, round 1 of each, worn with the tee and the shorts: the leather shoes, the sneakers and the wellies (slot 'shoes',
# under every bottom; the game lays the tall ones over long trousers, src/clothes2.js).
# ---- THE SHOES, round 1 (batch b6). Low brown leather with a strap over the instep, the toe lit.
_SHOE_S = (16, 58, """
.oY...Xo.oYWWXXo.
.oZWWWXo.oZeYYXo.
.oZeYYXo.ooooooo.
.ooooooo.........
""")
_SHOE_E = (18, 58, """
..X......Y.....
.oXXWXo.oYWYo..
.oWXXYXoooYYYo.
.ooooooo.ooooo.
""")
_SHOE_N = (18, 59, """
.oZYYXoYYXXo.
.oXXXWoXXWWo.
.ooooooooooo.
""")
_SHOE_W = (16, 58, """
.....X......X..
..oYWXo.oYWXXo.
.oYYYoooYYXXWo.
.ooooo.ooooooo.
""")
ITEMS['shoes'] = {'S': _SHOE_S, 'E': _SHOE_E, 'N': _SHOE_N, 'W': _SHOE_W}
ITEM_SLOT['shoes'] = ('shoes', 'pl_shoes_shoes', {'shoes': ('shoes', 'cloth', {'W': 1, 'X': 2, 'Y': 3, 'Z': 4, 'e': 5})})
ITEM_PAL['shoes'] = {'W': '#2a1524', 'X': '#4e2a2a', 'Y': '#7c4630', 'Z': '#b0744a', 'e': '#dcae7c'}
# ---- THE SNEAKERS, round 1 (batch b6). Red canvas, laced in the second colour, on a pale rubber sole and toe cap.
_SNEAK_S = (17, 57, """
........oZqXo..
.oZYqXo.oZYqXo.
oZYqYXo.oqqnnmo
oqqnnmo.oooooo.
ooooooo........
""")
_SNEAK_E = (19, 58, """
oYXo...oqYoo..
oYYXo..oZqYYo.
onnnmoooqqqqno
ooooooo.ooooo.
""")
_SNEAK_N = (19, 58, """
oZYXo.oYXXo
oZYYXoYYXXo
oqqnnonnmmo
ooooooooooo
""")
_SNEAK_W = (16, 58, """
..oZqXo..ooYXo
.oZYqXo.oYYXXo
oqqqnooonnnmmo
.ooooo.ooooooo
""")
ITEMS['sneakers'] = {'S': _SNEAK_S, 'E': _SNEAK_E, 'N': _SNEAK_N, 'W': _SNEAK_W}
ITEM_SLOT['sneakers'] = ('shoes', 'pl_shoes_sneakers', {'shoes': ('shoes', 'cloth', {'W': 1, 'X': 2, 'Y': 3, 'Z': 4}), 'shoes2': ('shoes2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})})
ITEM_PAL['sneakers'] = {'W': '#3a1424', 'X': '#6a2434', 'Y': '#a03c40', 'Z': '#cc6a58', 'l': '#5a6070', 'm': '#8c929c', 'n': '#b8bec4', 'q': '#e4e8e8'}
# ---- THE WELLIES, round 1 (batch b6). Green rubber boots to mid-calf, their mouths open round her shins, one streak of sheen
# (the second colour) down the lit side of the near boot.
_WELL_S = (14, 53, """
...............oo...
...oW...WooZZZZZYo..
..oZqZZYYXooZZYXWo..
...oZqZYXooZZYXWWo..
...oZqYYXooZYYXWWoo.
...oYYYXWoooZYYYXWWo
..oZqZYYXWooYYYXXWWo
..oYYYYXXWo.ooooooo.
...ooooooo..........
""")
_WELL_E = (15, 54, """
...oW..WoW....Wo...
..oZZZZYoZZZZZZYo..
...oZYXWooZqZYXo...
...oYXXWooZqYXXo...
...oYYXWooZqYYXoo..
...oYZZYXWooYYZqYo.
...oXXXXXWWooYYYXWo
....ooooooo..ooooo.
""")
_WELL_N = (16, 54, """
..oW.........Wo..
.oZZZZZYoZZZZZYo.
..oZqZYXoZZYXWo..
..oZqYYXoYZYXWo..
..oZYYXWoYYXXWo..
.oZZYYXWoZYYXXWo.
.oYYYXXWoYYXXWWo.
..oooooo.oooooo..
""")
_WELL_W = (15, 54, """
...oW....WoW..Wo...
..oZZZZZZYoZZZZYo..
...oZqZYXooZYXWo...
...oZqYYXooYXXWo...
..ooZqYYXooYYXWo...
.oZqZYXooYZYYXWo...
oYYYYXooYYXXXWWo...
.ooooo..ooooooo....
""")
ITEMS['wellies'] = {'S': _WELL_S, 'E': _WELL_E, 'N': _WELL_N, 'W': _WELL_W}
ITEM_SLOT['wellies'] = ('shoes', 'pl_shoes_wellies', {'shoes': ('shoes', 'cloth', {'W': 1, 'X': 2, 'Y': 3, 'Z': 4}), 'shoes2': ('shoes2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})})
ITEM_PAL['wellies'] = {'W': '#10202c', 'X': '#1e3c3c', 'Y': '#33604a', 'Z': '#64905a', 'q': '#c4d8a4'}


# ==================================================================================================================== BATCH B7
# ---- THE CROP TOP, round 1 (batch b7). An ordinary summer top in soft violet: short cap sleeves, a low round neckline
# with a lit rim, a lit band for a hem under the ribs. Her waist shows between it and the waistband: her own
# skin in this layer over her underclothes (letters 1 to 4 in a 'skin' slot, so the game gives it her skin colour), a shadow row under the
# hem, down to row 47, so nothing under a waistband shows. Always worn with a bottom.
_CROP_S = (15, 37, """
..ooooo.....oooo.
.oUUUUU.....UTRRo
oUUUUTU33332UTTRo
.oUUUTTU332UTTRRo
..oUUTTTUUUTTTRQo
...oUUUUUUTTTTRo.
....ooooooooooo..
.....322222221...
.....433333332...
....43333233322..
....43333333222..
""")
_CROP_E = (19, 37, """
ooooooo.......
oUUUUTToooooo.
oUUUTTTUUUUTTo
oUUTTTTTTTTRRo
oUUTTTTTTTRRQo
oUUUUUUTTTTRo.
.ooooooooooo..
..222222221...
..322222221...
.33222222211..
.33322222211..
""")
_CROP_N = (16, 37, """
.oooo.......oooo
oUUUUoooooooTRRo
oUUUUUUUUTTTRRQo
oUUUUTTTTTTRRRQo
.oUUUTTTTTRRRRQo
..oUUUTTTTTRRRo.
...ooooooooooo..
....222222221...
....333333322...
...33333333322..
...33333333222..
""")
_CROP_W = (17, 37, """
.......ooooooo
oooooooTUUUTRo
oUUUUTTTTTTTRo
oUUTTTTTTTTRRo
oUUTTTTTTTRRQo
.oUUUUUUTTTTRo
..ooooooooooo.
...322222221..
...332222221..
..33322222221.
..33322222221.
""")
_CROP_FRONT_E0 = (19, 37, """
..ooooo.
..oUUUTo
.oUUUTTo
oooooooo
""")
_CROP_FRONT_N0 = (13, 37, """
..ooo..
.oUUTo.
oUUUTTo
oUUTTRo
oTTRRRo
.ooooo.
""")
_CROP_FRONT_N1 = (30, 37, """
.oooo..
oTRRQo.
oTRRRQo
oRRRRQo
.oooooo
""")
_CROP_FRONT_S0 = (12, 37, """
...oooo
..oUUUU
.oUUTTT
ooooooo
""")
_CROP_FRONT_S1 = (29, 38, """
.TRRo..
TTRRQo.
ooooooo
""")
_CROP_FRONT_W0 = (22, 37, """
.ooooo.
oUUUTo.
oUUTTTo
ooooooo
""")
ITEMS['crop'] = {'S': _CROP_S, 'E': _CROP_E, 'N': _CROP_N, 'W': _CROP_W}
ITEM_FRONT['crop'] = {'S': [_CROP_FRONT_S0, _CROP_FRONT_S1], 'E': [_CROP_FRONT_E0], 'N': [_CROP_FRONT_N0, _CROP_FRONT_N1], 'W': [_CROP_FRONT_W0]}
ITEM_SLOT['crop'] = ('top', 'pl_top_crop', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4}), 'skin': ('skin', 'skin', {'1': 1, '2': 2, '3': 3, '4': 4})})
ITEM_PAL['crop'] = {'Q': '#3a3260', 'R': '#5c5690', 'T': '#8680b8', 'U': '#b8b2dc', '1': '#85383a', '2': '#de7e6e', '3': '#fcc49c', '4': '#fedca7'}
