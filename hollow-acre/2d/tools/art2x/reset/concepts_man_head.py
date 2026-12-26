#!/usr/bin/env python3
"""concepts_man_head.py: concept-first heads for HIM (the man's restart, HEAD ONLY, step 1 of concept, pixelate, polish).

    python3 -I concepts_man_head.py check [folder]    the grids, the face rulings, the hats, the measures; then the
                                                      critic's folder rebuilt and compared byte for byte (default
                                                      ../judge/man_head_concepts_r1)
    python3 -I concepts_man_head.py review <folder>   write the critic's folder (brief.txt included)
    python3 -I concepts_man_head.py notes             per option: the idea, the misreads it is built to avoid, the risks
    python3 -I concepts_man_head.py parked <png>      the parked head beside the four (for us, never in the folder)

Why: the man is parked at 7.5 against a bar of 8.5-9.0 (reset man r5) after nine rounds, a drill and a costume redesign.
His jacket and his walks are fine. The critics' repeated gap is his FACE and the finish of his HEAD (the eye glint, the
lip, the shadow under the hat's brim) and his accent, and every polish swapped one misread for another. So the head is
redesigned: four options, each a different idea with ONE strong feature that has to read at 1x, judged before any polish.

What a concept head is:
  - his parked body with its jacket, pixel for pixel (sample.idle_S and idle_E less the head and the hat; side on the
    collar rows of HEAD_E, which wrap the neck, stay). Only the head is typed here. grids_m.py is read, never edited;
  - every row typed full width (48 columns), so a character's column IS its frame x; y0 is the frame row of the first
    typed row. Margin notes after '|';
  - VALUES: dark, mid and light, plus the skin in two steps (lit and shaded). One table (VALUE) turns every letter into
    one of the five; his body and her locked figure go through the same rule (L* 33 and under dark, 66 and over light);
  - FLAT COLOUR: the same pixels, each material's three steps in its own master ramp, on his parked body in its own
    colours, with her in hers. A palette swap, no pixel moved: a guide to how the idea sits beside her, not a finish.

The face (all four): the eyes built as hers are (a solid 4 px lid bar, its outer end a row lower; white, glint, iris,
white; the iris dark under the glint) but two rows tall, over a shaded lower lid (tired); solid dark brows of 4-5 px with
a skin row between them and the lid bar; a nose of 2 px of shade; the mouth 4 px in the lip's step with a skin row over
it, never in the hair's or the outline's brown; ears (2 px of skin past the skull each side), which the parked head has
none of facing S; the jaw a row longer than the parked one, its corners square. Side on a brow, a 3 px nose, a lip, a chin
and a jaw corner.

Measured first (Sun Haven's men standing, native 1x; STUDY AND MEASURE ONLY, nothing traced, copied or kept here):
the table is in LESSONS, "Reset man's head, measured first". In short: a man's head is 0.50-0.62 of his height and 1.0-1.8
times his body's width; the lid bars are 4-6 px long and 2-6 px apart; a brow is 3-6 px long and 1-3 rows thick, one
solid mark; a hat covers 0.36-0.46 of the head and leaves 3 rows over the brows (the parked hat 0.52, one row over the lids); and each man is ONE
shape at 1x: a mane, a bald dome over a white moustache, a full beard under dark brows, a low cap.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import core as C
import sample
import grids_m as M

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(HERE, '..', 'judge', 'man_head_concepts_r1')

# ---- letters ----------------------------------------------------------------------------------------------------
# his own palette's (core.PAL['m']): o outline; 3 2 skin lit and shaded; w g i j the eye (white, glint, iris dark, iris
# light); p the lip; B C D F hair dark to light; I L O P straw dark to light; k W the hat's leather band. New here:
#   9 8 7  iron-grey hair, light to dark (cloth.grey light, hair.grey shadow and deep)
#   6 5    the beard, a step redder and darker than his hair (mixes of hair.auburn and hair.brown)
#   0      stubble: his shaded skin mixed toward his hair's dark (skin's shaded step in the values)
#   e f a  the flat cap's moss wool, light to dark (cloth.moss light, shadow, deep)
T = C.T
COLOUR = dict(C.PAL['m'])
COLOUR.update({
    '9': T('hair', 'grey', 4), '8': T('hair', 'grey', 2), '7': T('hair', 'grey', 1),
    '6': C.mix(T('hair', 'auburn', 2), T('hair', 'brown', 2), 0.55), '5': C.mix(T('hair', 'auburn', 1), T('hair', 'brown', 1), 0.6),
    '0': C.mix(C.PAL['m']['2'], C.PAL['m']['B'], 0.38),
    'e': T('cloth', 'moss', 4), 'f': T('cloth', 'moss', 2), 'a': T('cloth', 'moss', 1)})

DARK, MID, LIGHT, SKIN, SKIN2 = '#2a2530', '#7c7479', '#d9d2c6', '#dfa27c', '#b06f55'     # concepts_m's three greys


def lstar(h):
    r, g, b = [(v / 255 / 12.92 if v / 255 <= 0.04045 else ((v / 255 + 0.055) / 1.055) ** 2.4) for v in C.hexrgb(h)]
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return 116 * y ** (1 / 3) - 16 if y > 0.008856 else 903.3 * y


def values(pal):
    """a palette's letters -> the three values plus skin: by each letter's L*, the eyes and the skin by name"""
    v = {ch: (DARK if lstar(h) < 33.5 else LIGHT if lstar(h) >= 65.5 else MID) for ch, h in pal.items()}
    v.update({'3': SKIN, '4': SKIN, '2': SKIN2, '1': SKIN2, 'b': SKIN2, 'w': LIGHT, 'g': LIGHT, 'i': DARK, 'j': MID, 'p': MID})
    return v


VALUE = values(COLOUR)
# the head's own letters are typed as values, so their value is the drawing's, not the ramp's
VALUE.update({'B': DARK, 'C': DARK, 'D': MID, 'F': LIGHT, '9': LIGHT, '8': MID, '7': DARK, '6': MID, '5': DARK, '0': SKIN2,
              'e': LIGHT, 'f': MID, 'a': DARK, 'I': DARK, 'L': MID, 'O': MID, 'P': LIGHT, 'k': DARK, 'W': DARK})
VALUE_HER = values(C.PAL['f'])

# ==================================================================================================================
# A: THE HAT PUSHED BACK. His own straw hat worn on the back of the head: the brim's front lifted off the brow, so its
# dark underside lies on his hair and the whole face shows, lit, with a rough side-swept fringe. The strong feature: side
# on the hat's line runs from high in front to low behind; from the front the light brim arches over an open face.
# Brim ends curve down one row at the tip only (hooks read as ears or horns); the band is dark leather (a coloured ribbon
# on a flat brim is a boater); the crown is round and wider than the skull's top (a narrow one perches, a pinched one is
# a cowboy's).
# ==================================================================================================================
A_HEAD_S = (0, 15, """
...................oooooooooo...................
.................ooFFFDDDDDDDoo.................
................oFFFDDDDDDDDDDDo................
...............oDFFDDDDDDDDDDDDBo...............
...............oDDDDDDDDBDDDDDDBo...............
..............oDDDDDDDBBDDDDDDDDBo..............
..............oDDDDDBBDDDDDDDDDDBo..............
..............oDDDB3333BBDDDDDDDBo..............
..............oDDB33333333BBDDDDBo..............  | the fringe swept to his left, the forehead open
..............oDB3333333333333DDBo..............
..............oDB3BBBBB33BBBBB32Bo..............  | brows 5 px, a skin row over the lid bars
.............ooD3333333333333332Boo.............
............o32B33oooo33333oooo2B22o............  | the lid bars; the ears past the skull
............o32B33owgiw333wgiwo2B22o............
............o323333wiiw333wiiw22222o............
.............o3233222233322222222oo.............  | the shaded lower lids
..............oo3333333322333322oo..............
................o32333333333322o................
................o32233pppp33222o................  | the mouth 4 px, a skin row over it
................o32233322333222o................
.................o322333333222o.................
..................oooooooooooo..................  | the chin, a row under the parked one
""")
A_HAT_S = (0, 9, """
....................oooooooo....................
.................oooPPPOOOOOooo.................
................oPPPPPPOOOOOOLLo................
...............oPPPPPPOOOOOOOOLLo...............
...............oPPPPPOOOOOOOOLLLo...............
...............okkkkkkkkkkkkkkWWo...............  | the band, dark leather
............oooPPPPPPPPPOOOOOOOOLooo............
.........oooPPPPPPPPPPPPPOOOOOOOOOOLooo.........
.......ooPPPPPPPPPPPPPPPOOOOOOOOOOOOOLLoo.......
......oPPPPPPPPIIIIIIIIIIIIIIIIIIOOOOOLLLo......  | the brim's dark underside: it lies on his hair, not on his face
......oPPPPPIIIIIIIIIIIIIIIIIIIIIIIIOOLLLo......
......oPPPIIIIIooooooooooooooooooIIIIIOLLo......
.......ooIIIIo....................oIIIIoo.......
.........oooo......................oooo.........
""")
A_HEAD_E = (0, 15, """
....................ooooooooo...................
..................ooFFFDDDDDDoo.................
.................oDFFDDDDDDDDDDo................
................oDFFDDDDDDDDDDDo................
...............oDDDDDDBDDDDDDDDDo...............
...............oDDDDDBDDDDDDDDDBo...............
...............oBDDDBDDDDDDDDDB3o...............
...............oBDDDDDDDDDBBBB33o...............
...............oBDDDDDDDBB333333o...............
...............oBBDDDDDDB3333333o...............
................oBDDDDDBD333BBBBo...............
................oBDDDDBD33333333o...............
................oBBD33BD3333ooo3o...............
.................oBB323B3333wgi3o...............
.................oBB233B3333wii33o..............  | the nose from here
..................oB23333333222333o.............
...................o2233333333322o..............
....................o22333333333o...............
....................o222333333ppo...............  | the lip
....................o22222333333o...............
....................oo222223333o................
......................ooooooooo.................
""")
A_HAT_E = (0, 9, """
................oooooooo........................
..............ooPPPPOOOOoo......................
.............oPPPPOOOOOOOLo.....................
............oPPPPOOOOOOOOLo.....................
............oPPPOOOOOOOOOkWooooooooo............  | the brim's front, lifted
............oPPOOOOOOkkkkWoooPPPPPOo............
............oPOOkkkkkkWWooPPPOOOOOo.............
............okkkkkkWWoooPPPOOOIIIIo.............
............oWWWWooooPPPPOOOIIIooo..............
..........oooooooPPPPPPOOOIIIIoo................
.........oPPPPPPPPOOOOOIIIIooo..................  | its back, low behind the head
........oPPPOOOOOOOIIIIoooo.....................
........oPOOOOOIIIIoooo.........................
........oOOOIIIooo..............................
.........oooooo.................................
""")

# ==================================================================================================================
# B: IRON-GREY HAIR, no hat. A thick head of grey hair, short at the sides, swept over from a side parting with the
# temples receding, over black brows. The strong feature: light grey hair against dark brows and brown skin, the same
# read from every side. Nothing stands up or sticks out: the sweep lies over and down (tufts were horns, a fin, a
# tricorn; a mop read young), the back is one curve to the nape.
# ==================================================================================================================
B_HEAD_S = (0, 14, """
....................ooooooooo...................
.................ooo999998888oo.................
................o99999998888887o................  | lit at the top left, the sweep's two folds
...............o9999998887788887o...............
...............o9999888778888887o...............
..............o9998887788899888877o.............
..............o9988778889998888877o.............
..............o9888733889988888777o.............  | the temple receding on the parting's side
..............o9887333388888883377o.............
..............o9883333333773333377o.............
..............o9883333333333333377o.............
..............o9873BBBBB33BBBBB377o.............  | black brows
.............oo8873333333333333277oo............  | the temples a step darker than the top
............o32873oooo33333oooo2722o............
............o32733owgiw333wgiwo2222o............
............o323333wiiw333wiiw22222o............
.............o3233222233322222222oo.............
..............oo3333333322333322oo..............
................o32333333333322o................
................o32233pppp33222o................
................o32233322333222o................
.................o322333333222o.................
..................oooooooooooo..................
""")
B_HEAD_E = (0, 14, """
.....................ooooooooo..................
..................ooo999998887o.................
................oo9999988888887o................
...............o9999988888778888o...............
...............o9999988877888998o...............  | the sweep runs back from the brow
...............o9988887788899987o...............
...............o8888887888998877o...............
...............o7888888888877333o...............
...............o7888888887733333o...............  | the hairline high
...............o7788888887333333o...............
...............o7788888873333333o...............
................o7888887333BBBBBo...............
................o778888733333333o...............
................o77833783333ooo3o...............
.................o7732373333wgi3o...............
.................o7723373333wii33o..............
..................o723333333222333o.............
...................o2233333333322o..............
....................o22333333333o...............
....................o222333333ppo...............
....................o22222333333o...............
....................oo222223333o................
......................ooooooooo.................
""")

# ==================================================================================================================
# C: THE FULL SHORT BEARD, no hat. A square, close beard that makes the jaw: two px wider than the bare jaw and a row
# deeper, darker and redder than his cropped hair. The strong feature: the dark block at the foot of the face over the
# cream collar. Skin breaks the ring at the temples and the ears (a beard that runs on into the hair is a hood); the
# cheek line steps down toward the moustache (a straight edge at nose height is a mask); the lip is a 5 px opening of
# shaded skin, so the mouth is a mouth and not one dark bar.
# ==================================================================================================================
C_HEAD_S = (0, 16, """
...................oooooooooo...................  | cropped close: a row lower than B's and A's hair
.................ooFFFDDDDDDDoo.................
................oFFFDDDDDDDDDDBo................
...............oDFFDDDDDDDDDDDBBo...............
..............oDDDDDBBDDDDDDDDDBBo..............
..............oDDDBBBBBBDBBBBBDBBo..............  | a plain cropped hairline
..............oDDB3333BBB33333BDBo..............
..............oDB333333333333332Bo..............
..............oDB333333333333332Bo..............
..............oDB3BBBBB33BBBBB32Bo..............
.............ooD33333333333333332oo.............
............o32333oooo33333oooo2222o............
............o32333owgiw333wgiwo2222o............  | skin between the hair and the beard at the ears
............o325333wiiw333wiiw22522o............
.............o5533222233322222555oo.............
..............o5533333322333325555o.............  | the cheek line steps down to the moustache
..............o5566555666655555555o.............
..............o5566555555555565555o.............
...............o566655222255566555o.............  | the lip: 5 px of shaded skin
...............o55666655555666555o..............
................oo5666666666655oo...............
..................oooooooooooooo................  | the beard ends a row under the bare chin
""")
C_HEAD_E = (0, 16, """
....................ooooooooo...................
..................ooFFFDDDDDDoo.................
.................oDFFDDDDDDDDDDo................
................oDDFDDDDDDDDDDDo................
...............oDDDDDDDDDDDDDDBBo...............
...............oBDDDDDDDDDDBBBB3o...............
...............oBDDDDDDDDBBB3333o...............
...............oBDDDDDDDB3333333o...............
...............oBBDDDDDDB3333333o...............
................oBDDDDDB333BBBBBo...............
................oBBDDDBD33333333o...............
................oBBD33D33333ooo3o...............
.................oBB32353333wgi3o...............  | the beard starts in front of the ear
.................oB332553333wii33o..............
..................o333555333222333o.............
..................oo3355553333322o..............
...................oo555555665555o..............
....................o55666655555o...............
....................o556666655225o..............  | the lip
....................o556666665555o..............
.....................oo5555555555o..............
.......................oooooooooo...............
""")

# ==================================================================================================================
# D: THE LOW FLAT CAP, heavy brows and stubble. A soft wool cap, low and wider than the head, its short peak shading the
# forehead; thick brows sloping down at the outer ends; a day's beard along the jaw. The strong feature: the flat wide
# cap with its peak (side on a wedge running forward). The peak's shade is one skin row, then the brows on lit skin, so
# the brow never sits on the cap's edge or on the lid (both merged into one bar on the parked head). The stubble is one
# soft step along the jaw and the chin with skin round the mouth (a whole lower face is a muzzle, a line a chinstrap).
# ==================================================================================================================
D_HEAD_S = (0, 16, """
...................oooooooooo...................
.................ooDDDCCCCCCCoo.................
................oDDDCCCCCCCCCCCo................
...............oCDDCCCCCCCCCCCCBo...............
...............oCCCCCCCCCCCCCCBBo...............
..............oCCCBBBBCCCCBBCCCBBo..............  | under the cap: cropped dark hair, an open forehead
..............oCCB3333BBBB33BBCCBo..............
..............oCB3333333333333CBBo..............
..............oCB33BBBB333BBBB2CBo..............  | heavy brows, sloping down at the outer ends
..............oCB3BBB3333333BBB2Bo..............
.............ooC3333333333333332Boo.............
............o32C33oooo33333oooo2B22o............
............o32333owgiw333wgiwo2222o............
............o323333wiiw333wiiw22222o............
.............o3233222233322222222oo.............
..............oo3333333322333332oo..............
................o33333333333332o................
................o00333pppp33300o................  | stubble beside the mouth, skin round it
................o00033322333000o................
.................o000000000000o.................  | and along the jaw
..................oooooooooooo..................
""")
D_HAT_S = (0, 13, """
...................oooooooooo...................  | the crown low, soft and round, wider than the head
...............ooooeeeeffffffoooo...............
.............ooeeeeeefffffffffffaoo.............
............oeeeeeeefffffffffffffaao............
...........oeeeeeefffffffffffffffaaao...........  | widest low, over the ears (widest at the top is an officer's cap)
...........oeeeeffffffffffffffffaaaao...........
...........oaaaeeeeeeeeeffffffffaaaao...........  | its front rolls down onto the peak, lit on the left
............ooaeeeeeeeefffffffffaaoo............
..............ooaaaaaaaaaaaaaaaaoo..............  | the peak's front edge
................oooooooooooooooo................
""")
D_SHADE_S = (0, 23, """
.................2222222222222..................  | the peak's shade on the forehead (the hats stream's brim mark)
""")
D_HEAD_E = (0, 16, """
....................ooooooooo...................
..................ooDDDCCCCCCoo.................
.................oCDDCCCCCCCCCCo................
................oCCDCCCCCCCCCCCo................
...............oCCCCCCCCCCCCCCBCo...............
...............oCCCCCCCCCCCCCBBBo...............
...............oBCCCCCCCCCCBBB33o...............
...............oBCCCCCCCCBB33333o...............
...............oBBCCCCCCB333BBBBo...............
................oBCCCCCB333BBB33o...............
................oBCCCCBC33333333o...............
................oBBC33BC3333ooo3o...............
.................oBB323B3333wgi3o...............
.................oBB233B3333wii33o..............
..................oB23333333222333o.............
...................o2233333333322o..............
....................o02333333333o...............
....................o002333333ppo...............
....................o00000333300o...............
....................oo000000000o................
......................ooooooooo.................
""")
D_HAT_E = (0, 13, """
..................oooooooooo....................
...............oooeeeeffffffoo..................
.............ooeeeeeffffffffffoo................
............oeeeeefffffffffffffaoo..............
............oeeeffffffffffffffffaaoo............
............oeffffffffffffffffffaeeeooo.........  | the peak runs forward and down
............oaffffffffffffffffaaeffffeeo........
.............oaaafffffffffaaaaooaaaaaaao........
..............oooaaaaaaaaaooooo.ooooooo.........
.................ooooooooo......................
""")
D_SHADE_E = (0, 23, """
...........................22222................
""")


# ---- the critic's brief (written into the folder, so the folder rebuilds whole) and our own notes (never in it) ---
BRIEF = '''HIM, HEAD CONCEPT ROUND 1: four heads for the man, in three values plus skin. The body is finished; only the head is new.

PLEASE LOOK FIRST. Open cold_read_values_1x.png, then cold_read_colour_1x.png, and only then the 4x of each. They show
four men in a mixed order, the same order in both, front view above side view. For each man, left to right, write down
before you read on:
  - who he is and what he does;
  - his age;
  - his mood;
  - what is on his head, and what is on his face.

What this round judges: THE IDEA OF EACH HEAD, not its finish. Every option is one idea with one strong feature that has to
read at 1x, the real size. Nothing is polished: the drawing has three values (dark, mid, light) and the skin in a lit and
a shaded step. The flat colour version is the same pixels with each material's three steps in its own colour. It is a
guide to how the idea sits beside her, not the finish.

Who he should be: the male player in a dark farming game, a grown farmer. Tired, solid and likeable. Never comic, never a
child, never a villain.

Not judged: everything below his chin. The jacket with its fleece collar, the green shirt at the throat, the pose, the
arms, legs and boots are his finished body, the same in all four. The proportions are the owner's choice too: a 48x64
frame, figures about 47 px tall to the top of the hair, the head a little under half of that, both of them adults. The dark
autumn palette is the game's. She is finished and locked; she is there because he has to stand beside her.

Files (every sheet is on one plain ground; 1x is the real size, the others are there to look closer)
  - cold_read_values_1x / _4x and cold_read_colour_1x / _4x: the four men alone, mixed order, front above side.
  - option_A to option_D, _1x / _4x: one option on his body with her beside him: him and her from the front, then him and
    her from the side. The values on top, the flat colours below.
  - head_A to head_D, _8x: the head alone, front and side, values on top, flat colours below.
  - lineup_values_1x / _4x and lineup_colour_1x / _4x: A, B, C, D and her, front above side.
  - grey_1x / _4x: the colour lineup in grey.
  - outlines_1x / _4x: the same lineup as solid shapes.
  - hat_off_1x / _4x: A and D bare-headed (A front, A side, D front, D side), since he can take a hat off in the game.

Questions, after the cold read
  1. For each option, does your cold read match "a grown farmer, tired, solid and likeable"? What pulls it away?
  2. Which one reads clearest at 1x, and what one thing makes it read? Rank all four.
  3. For each option: is he an adult man who belongs beside her, in age, in the size of the head and the face, and in how
     the face is drawn (brows, eyes, mouth)?
  4. Name every misread, with the option, the view (front or side) and the size where you see it: a hat that reads as
     something else, hair that reads as a hat, a mouth that reads as a moustache, brows that read as a mask or an angry
     face, a beard that reads as a hood or a scarf. Mark a misread BLOCKING if it changes who he is or what is on his head.
  5. Is anything lost in grey? Can you tell the four apart from the outlines alone?
  6. With the hat off, do A and D still read as the same men?
  7. For the one you would take forward, give the first fix.

What each option is meant to be (read this last)
  A  His straw hat pushed back on his head, so the brim's front lifts and the whole face shows under a side-swept fringe.
  B  No hat: a thick head of iron-grey hair swept over from a side parting, over black brows.
  C  No hat: a full short beard that makes the jaw, darker and redder than his cropped brown hair.
  D  A low wool flat cap with a short peak, heavy brows that slope down at the outer ends, and a day's stubble.
'''

NOTES = '''THE MISREADS THE HEAD HAS HAD (PRACTICE_LOG, reset rounds r1-r21, his concept round, man r1-r5) and what caused them.
HAIR
  mushroom cap, a brim            r1 r3   sides ending level over the ears; a flare past both temples
  a cap's brim                    r5      a fringe with a straight underside
  shuttlecock, mushroom, walnut   r1 r3 r11 r12  from behind: a fan narrowing to the neck, a shelf, even strokes
  helmet, fin                     r2 r4 man r3   one smooth dome with one shine band; the crown jutting back
  bun, topknot, ponytail          r2 r11 r15     a bulge or a tuft at the back of the skull
  two lumps                       r6      a notch in the crown side on
  horns, a fin, a tricorn         r11     tufts pointing up, pale crescent shines on them
  young, anime, a pompadour       r12     a mop with side points; a front lifted off the brow
  mullet                          r13 r15 man r1 man r3  hair under the hat reaching the collar, or as deep as the face
  shaved                          r16 man r4     the side hair near the skin's value
  wicker                          r19     from behind: evenly spaced dark gaps between the locks
  a mole, a hole                  r6 r5   a 2 px dark ear mark; a violet tuck at the nape
HAT
  a cowboy hat                    r13 man r1     a pinched crown, one heavy dark slab
  a boater                        r14     a flat brim with a coloured band
  a loose hat jumping             r14     the whole hat lagging the head
  ears, horns                     man concepts   brim tips curled down 2-4 px
  a goblet, a bucket, a ball on a stalk  r15-r18  from behind: a narrow dark nape under a wide brim
  noise                           r13 man r1     wear dots on the crown
FACE
  sleepy, sullen, stern           r4 r5 r10      a thick dark lid over the iris; a mark right over the lash
  smug                            r5      a smile on one side only
  plain, blank                    man r3 man r4  no brow, no lip, a glint beside white: nothing solid at 1x
  a sulk                          man r5  a lower lip plus one turned-down corner
  a beard                         man r1  a dark V under the chin
  no brim shadow, no finish       man r5  the hat's edge one row over the lids: no room for a shadow or a brow
THROAT (his accent, part of the parked body, not of this round)
  a bib, a bow, a collar with a lump, a tie, a bolo  r19-r21 man r2 man r4 man r5  a small shape closed under the chin
  (hers, B9: a dark bar under the nose is a moustache; a fringe can't stand in for brows; single px don't read)

THE OPTIONS, and what each is built to avoid
  A  avoids the cowboy hat (a round crown), the boater (a leather band, a curved brim), the ears (the tips drop a row), the
     lost face (the hat's edge 6 rows over the lids), the mullet and the shaved side (cropped mid-brown sides, ears).
     Risks: from the front the hat may only read as worn high, not pushed back; the lightest and the youngest of the four;
     the widest outline, and a hat most players will change; tools cross a wide brim.
  B  avoids the helmet (a parting, two folds), the brim (sides hug the skull), horns and tufts (nothing points up), the
     pompadour (the front lies over), shaved (the grey is two steps under the skin).
     Risks: his age may read past the farmer he should be; the dye picker recolours it, so the idea lives only in one
     colour; his lit hair is near the skin in grey; the weakest outline.
  C  avoids the hood (skin at the temples and ears), the mask (a stepped cheek line), the moustache (a lip opening 5 px
     wide), the muzzle and the chinstrap (one solid mass with a lit part), the bow tie (the beard covers most of the throat).
     Risks: the opening may read as a grin; the fear faces need their mouths drawn inside a beard; the game's beard slot
     then starts filled, and a hat plus a beard leaves few skin rows.
  D  avoids the lost brow (a skin row over it and one under it), the angry mask (the brows slope down at the outer ends),
     the newsboy, the beret and the officer's cap (low, soft, no band, the peak in the crown's own wool), the muzzle.
     Risks: from the front the peak hardly shows, so it leans on the side view; the slope may read sad rather than tired;
     a dark cap goes dark at night; it hides the hair the player picks.
MY PICK: C, with D second. C's feature is part of the man, so it survives every hat, every hair dye and every facing; it is
the darkest mass right over the lightest (the collar), so it reads at 1x, in grey and at night; and it takes the lip, the
corner and the chin, the features that kept misreading, out of the drawing.
THE COLD-READ ORDER, left to right: D, A, C, B.
'''

# ---- the options ------------------------------------------------------------------------------------------------
OPTIONS = {
    'A': {'name': 'the hat pushed back',
          'S': {'head': A_HEAD_S, 'hat': [A_HAT_S]}, 'E': {'head': A_HEAD_E, 'hat': [A_HAT_E]}},
    'B': {'name': 'iron-grey hair, black brows', 'S': {'head': B_HEAD_S, 'hat': []}, 'E': {'head': B_HEAD_E, 'hat': []}},
    'C': {'name': 'the full short beard', 'S': {'head': C_HEAD_S, 'hat': []}, 'E': {'head': C_HEAD_E, 'hat': []}},
    'D': {'name': 'the low flat cap', 'S': {'head': D_HEAD_S, 'hat': [D_HAT_S, D_SHADE_S]},
          'E': {'head': D_HEAD_E, 'hat': [D_HAT_E, D_SHADE_E]}},
}
MIXED = 'DACB'                    # the cold-read sheet's order, left to right (told to the coordinator, not in the brief)
GROUND = (163, 156, 143, 255)     # one plain ground for every sheet, so the outlines show


# ---- composing --------------------------------------------------------------------------------------------------
def body(f):
    """his parked idle without its head and hat; side on, HEAD_E's collar rows (y34 down: the fleece wraps the neck)"""
    if f == 'S':
        return sample.idle_S('m')[:-2]
    x, y, rows = M.HEAD_E
    return sample.idle_E('m')[:-2] + [(C.part(rows)[34 - y:], x, 34)]


def grid(p):
    return C.part(p[2]), p[0], p[1]


def frame(o, f, hat=True):
    """an option's frame in letters: his parked body, the head, then his hat (its own layer, so he can take it off)"""
    q = OPTIONS[o][f]
    return C.compose(body(f) + [grid(q['head'])] + ([grid(p) for p in q['hat']] if hat else []))


_HER = {}


def her(f):
    """her locked idle, read only"""
    if not _HER:
        _HER.update(sample.build('f'))
    return _HER['idle_' + f]


def draw(ch, who='m', kind='colour'):
    if kind == 'outline':
        return C.render(ch, {k: DARK for k in set(COLOUR) | set(C.PAL['f'])})
    pal = {('m', 'colour'): COLOUR, ('m', 'values'): VALUE, ('f', 'colour'): C.PAL['f'], ('f', 'values'): VALUE_HER}
    a = C.render(ch, pal[who, 'colour' if kind == 'grey' else kind])
    return C.grey(a) if kind == 'grey' else a


# ---- the critic's folder ----------------------------------------------------------------------------------------
def sheet(rows, out, scales=(1, 4), crop=None, pad=4):
    """rows of frames (RGBA; None leaves a gap) -> one sheet on the plain ground, saved at each scale"""
    x0, y0, x1, y1 = crop or (0, 0, C.FW, C.FH)
    w, h = x1 - x0, y1 - y0
    im = Image.new('RGBA', (pad + max(len(r) for r in rows) * (w + pad), pad + len(rows) * (h + pad)), GROUND)
    for j, r in enumerate(rows):
        for i, a in enumerate(r):
            if a is not None:
                im.alpha_composite(Image.fromarray(a[y0:y1, x0:x1].copy(), 'RGBA'), (pad + i * (w + pad), pad + j * (h + pad)))
    for s in scales:
        im.resize((im.width * s, im.height * s), Image.NEAREST).save('%s_%dx.png' % (out, s))


def review(out):
    os.makedirs(out, exist_ok=True)
    p = lambda n: os.path.join(out, n)
    man = lambda o, f, kind, hat=True: draw(frame(o, f, hat), 'm', kind)
    # the cold read: the four men alone, mixed, no letters; the values and the colours in the same order
    for kind in ('values', 'colour'):
        sheet([[man(o, f, kind) for o in MIXED] for f in 'SE'], p('cold_read_' + kind))
    # each option on his body, her beside him: the values over the colours; him S, her S, him E, her E
    for o in OPTIONS:
        sheet([[a for f in 'SE' for a in (man(o, f, k), draw(her(f), 'f', k))] for k in ('values', 'colour')], p('option_' + o))
        sheet([[man(o, f, k) for f in 'SE'] for k in ('values', 'colour')], p('head_' + o), (8,), (0, 5, 48, 44), 2)
    # the four in a line with her: colours, grey, outlines alone (S over E)
    for name, kind in (('lineup_colour', 'colour'), ('lineup_values', 'values'), ('grey', 'grey'), ('outlines', 'outline')):
        sheet([[man(o, f, kind) for o in OPTIONS] + [draw(her(f), 'f', kind)] for f in 'SE'], p(name))
    # the hats off: A and D bare-headed
    sheet([[man(o, f, k, False) for o in 'AD' for f in 'SE'] for k in ('values', 'colour')], p('hat_off'))
    with open(p('brief.txt'), 'w') as fh:
        fh.write(BRIEF)


# ---- checks -----------------------------------------------------------------------------------------------------
EYES = {'S': ((18, 21), (27, 30)), 'E': ((28, 30),)}       # the lid bars' columns on row 27
HAIR = set('oBCDFILOPkW987650efa'.replace('0', ''))         # what a mouth may never be drawn in, and what is not skin
SKINS = set('32140b')


def face_rulings(o, f):
    """the rulings the misread list sets on every option's face, facing S (the brows and lids side on too)"""
    ch, bad = frame(o, f), []
    row = lambda y, a, b: ''.join(ch[y, a:b + 1])
    for a, b in EYES[f]:
        if set(row(27, a, b)) != {'o'}:
            bad.append('the lid bar on x%d-%d is not one solid stroke: %s' % (a, b, row(27, a, b)))
        if not set(row(26, a, b)) <= SKINS:
            bad.append('no skin row between the brow and the lid on x%d-%d: %s' % (a, b, row(26, a, b)))
        brow = [max((len(r) for r in ''.join(c if c == 'B' else ' ' for c in row(y, a - 1, b + 1)).split()), default=0)
                for y in (24, 25)]
        if max(brow) < 4:
            bad.append('no solid brow of 4+ px over x%d-%d (%s)' % (a, b, brow))
        top = 24 if brow[0] else 25
        n = sum(c in SKINS for c in row(top - 1, a, b))
        if n < (3 if f == 'S' else 1):
            bad.append('the brow over x%d-%d has skin over only %d px: it joins the hair or the hat' % (a, b, n))
        whites = [x for x in range(a, b + 3) if ch[28, x] == 'g']
        if len(whites) != 1 or ch[29, whites[0]] != 'i' or ch[28, whites[0] + 1] != 'i':
            bad.append('the glint has no dark iris beside and under it')
    if f == 'S':
        lip = '2' if o == 'C' else 'p'
        y = 34 if o == 'C' else 33
        run = max((len(r) for r in ''.join(c if c == lip else ' ' for c in row(y, 20, 28)).split()), default=0)
        if run < 4:
            bad.append('the mouth is under 4 px')
        if o != 'C':
            for yy in range(31, 36):
                if set(row(yy, 19, 28)) & HAIR:
                    bad.append('hair or outline colour round the mouth on row %d: a moustache by accident' % yy)
            if not set(row(32, 20, 27)) <= SKINS:
                bad.append('no skin row over the mouth')
        for y in range(27, 30):       # the ears: 2 px of skin past the skull each side
            if not (set(row(y, 13, 14)) <= SKINS and set(row(y, 33, 34)) <= SKINS):
                bad.append('an ear is missing on row %d' % y)
    return bad


def lone(ch, table, y1=37):
    """a head pixel whose value no neighbour shares (the eyes left out): speckle"""
    v = np.array([[table.get(c, '') for c in r] for r in ch])
    return [(x, y, ch[y, x]) for y in range(y1) for x in range(C.FW) if v[y, x] and ch[y, x] not in 'wgijp' and not any(
        0 <= y + j < C.FH and 0 <= x + i < C.FW and v[y + j, x + i] == v[y, x]
        for j in (-1, 0, 1) for i in (-1, 0, 1) if i or j)]


def check(folder=None):
    bad = 0

    def fail(*a):
        nonlocal bad
        bad += 1
        print('   FAIL', *a)
    edge_ok = C.EDGE_OK | set('C57')
    parked = {f: sample.build('m')['idle_' + f] for f in 'SE'}
    for o, q in OPTIONS.items():
        for f in 'SE':
            parts = [q[f]['head']] + q[f]['hat']
            for x0, y0, r in parts:
                rows = C.part(r)
                if x0 or len(rows[0]) != C.FW:
                    fail(o, f, 'a part is not typed full width')
                if set(''.join(rows)) - set(COLOUR) - {'.'}:
                    fail(o, f, 'letters with no colour', set(''.join(rows)) - set(COLOUR) - {'.'})
            on, off = frame(o, f), frame(o, f, False)
            for tag, ch in (('', on),) + ((('hat off', off),) if q[f]['hat'] else ()):
                e = C.lint(ch, edge_ok=edge_ok)
                if e:
                    fail(o, f, tag, 'fill open to the outside', [t[1:] for t in e][:8])
                n = lone(ch, VALUE)
                if n:
                    fail(o, f, tag, 'lone px', n)
            for t in face_rulings(o, f):
                fail(o, f, t)
            # his body, the collar and the legs are the parked ones: below the chin nothing moves
            d = [y for y in range(39, C.FH) if (on[y] != parked[f][y]).any()]
            if d:
                fail(o, f, 'the parked body differs on rows', d)
            h, w = np.nonzero(C.compose([grid(p) for p in parts]) != '.')
            bare = np.nonzero(C.compose([grid(parts[0])]) != '.')
            line = '%s %s  head rows %d-%d (%d of %d rows, %.2f), %d px wide (x%d-%d), bare %d wide' % (
                o, f, h.min(), h.max(), h.max() - h.min() + 1, 62 - h.min(), (h.max() - h.min() + 1) / (62 - h.min()),
                w.max() - w.min() + 1, w.min(), w.max(), bare[1].max() - bare[1].min() + 1)
            if q[f]['hat']:
                hc = C.compose([grid(q[f]['hat'][0])])
                hd = C.compose([grid(q[f]['head'])])
                over = [(x, y) for y in range(C.FH) for x in range(C.FW)
                        if hd[y, x] != '.' and hc[y, x] == '.' and (hc[y:, x] != '.').any() and not (hc[:y, x] != '.').any()]
                if over:
                    fail(o, f, 'hair shows over the hat', over[:8])
                mid = max(y for y in range(C.FH) if hc[y, 24 if f == 'S' else 29] != '.')
                line += '; the hat covers %d of %d rows (%.2f), %d rows from its edge to the lids' % (
                    mid - h.min() + 1, h.max() - h.min() + 1, (mid - h.min() + 1) / (h.max() - h.min() + 1), 26 - mid)
            print(line)
    print('outlines, the head region (rows 5-37): how far apart each pair is')
    for f in 'SE':
        m = {o: frame(o, f)[5:38] != '.' for o in OPTIONS}
        m['parked'] = parked[f][5:38] != '.'
        ks = list(m)
        print('  %s ' % f + ', '.join('%s-%s %d%%' % (a, b, round(100 * (1 - (m[a] & m[b]).sum() / (m[a] | m[b]).sum())))
                                      for i, a in enumerate(ks) for b in ks[i + 1:]))
    skin = lstar(COLOUR['3'])
    print('L* against the lit skin (%.0f): brows and lids %.0f, brown hair %.0f, dark hair %.0f, grey hair %.0f (lit %.0f), '
          'beard %.0f and %.0f, stubble %.0f, lip %.0f, shaded skin %.0f' % ((skin,) + tuple(
              lstar(COLOUR[c]) for c in 'BDC8965' '0p2')))
    folder = folder or FOLDER
    if not os.path.isdir(folder):
        print('no critic folder at', folder, '(build it with review)')
        return bad + 1
    import filecmp, tempfile
    with tempfile.TemporaryDirectory() as tmp:
        review(tmp)
        mine, theirs = sorted(os.listdir(tmp)), sorted(os.listdir(folder))
        diff = [n for n in mine if n not in theirs or not filecmp.cmp(os.path.join(tmp, n), os.path.join(folder, n), shallow=False)]
        extra = [n for n in theirs if n not in mine]
        if diff or extra:
            fail('the folder: different or missing %s, not ours %s' % (diff, extra))
        else:
            print('the critic folder: %d files rebuilt, all the same byte for byte' % len(mine))
    return bad


def parked_beside(png):
    """for us, never in the critic's folder: the parked head, then the four, then her; colours, grey, night"""
    p = sample.build('m')
    rows = []
    for g in (lambda a: a, C.grey, C.night):
        for f in 'SE':
            rows.append([g(a) for a in [draw(p['idle_' + f])] + [draw(frame(o, f)) for o in OPTIONS] + [draw(her(f), 'f')]])
    sheet(rows, png[:-4] if png.endswith('.png') else png, (4,))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'check':
        n = check(sys.argv[2] if len(sys.argv) > 2 else None)
        print('clean' if not n else '%d problem(s)' % n)
        sys.exit(1 if n else 0)
    elif cmd == 'review':
        review(sys.argv[2])
    elif cmd == 'notes':
        print(NOTES)
    elif cmd == 'parked':
        parked_beside(sys.argv[2])
    else:
        print(__doc__)
