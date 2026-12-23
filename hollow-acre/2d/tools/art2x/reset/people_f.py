"""The townsfolk redrawn at her density (P3 of the reset), round 1: the people of the first evening on the women's side,
Caitlyn and Agnes. Every pixel typed by hand, on HER locked proportions
(her_r21: the head 20 rows from crown to chin line, the face centred on x24, the soles on y61, the frame 48x64, the anchor
(24, 60)), under her light (top left), her outline (#2e1a01) and her way of drawing an eye.

How a person is stored
  - RAMPS[id]: her colours as NAMED RAMPS, slot -> {letter: colour}, dark to light. LOOKS[id][look]: the same slots in
    other colours, so the funeral's black clothes are a ramp swap and never a redraw (the night is a swap too: people.py
    grades the ramps by the game's moon).
  - PARTS[id][facing]: the standing figure as [(part, x0, y0, rows)], drawn first to last, later parts over earlier ones.
    Column 0 of a part sits at frame x0, row 0 at frame y0; '.' is empty. Facing W is drawn for W, never a flipped E.
  - VARIANTS[id][facing]: a part's other drawings (a lock a row lower, the shoulders settled), and the closed eyes.
  - IDLE[id]: the idle's four frames (today's: 0 at rest, 1 and 2 the breath, 3 the blink), frame -> {part: (drawing, dx, dy)}.
Letters: o outline; 1 2 3 4 skin (deep, shadow, base, light), b blush, p mouth, L lipstick; w g i j the eye (white, glint,
iris dark, iris light); A B C D E F hair (tuck, deep, shadow, base, light, shine), V lashes and brows, e pale brows; k K
the glasses' frame and its lower rim. The rest are each person's own clothes (RAMPS).
"""
from core import mix, ramp, OUTLINE, SKIN_PEACH

T = lambda f, n, i: ramp(f, n)[i]

RAMPS, LOOKS, PARTS, VARIANTS, IDLE = {}, {}, {}, {}, {}

# ======================================================================================================================
# CAITLYN (id mae, 25): long blonde hair going pink at the ends, square black glasses, a black tank top, blue jeans, pale
# canvas shoes. Who she is at 1x: the blonde head with its black glasses, and the pink ends at her chest.
#   head      a round, full-cheeked face (17 px across the cheeks, two more than the player's, on the same head height);
#             the hair parted in the middle, two curtain locks sweeping off the forehead to the temples (each one lit body
#             with its shine, a shadow wedge under it), then straight down past the jaw
#   glasses   two square rings, 6 x 5, the top rim and the sides black, the lower rim a step lighter so the eyes are not
#             ringed; three px of skin between them under a one-row bridge; the arm runs back into the hair side on
#   lengths   her LEFT length falls in front of her shoulder to the chest, her RIGHT one behind it, so no facing is a
#             curtain of hair and the tank's strap shows; from behind the mass hangs to her right. The pink begins at the
#             shoulder in tongues, two px wide, not dots
#   body      her own easy stance, not the player's hand on the hip: both arms down, the weight on her right leg, the left
#             knee out and the foot turned. A black hair tie on her RIGHT wrist. The tank a modest scoop with wide straps
# ======================================================================================================================
_SK = {'1': SKIN_PEACH[1], '2': SKIN_PEACH[2],                    # deep and shadow the player's own
       '3': mix(T('metal', 'copper', 5), T('hair', 'pink', 5), 0.35),       # fairer and pinker than hers: base
       '4': mix(T('metal', 'gold', 4), T('cloth', 'white', 5), 0.4)}        # and a cream light
RAMPS['mae'] = {
    'skin': dict(_SK, b=mix(_SK['3'], T('cloth', 'red', 4), 0.38), p=mix(_SK['2'], T('cloth', 'red', 2), 0.42), L='#c2454f'),
    'eye': {'w': T('glass', 'glass', 3), 'g': T('cloth', 'white', 5), 'i': '#2f5a4a', 'j': '#7fa27a'},      # grey-green
    # the blonde: the master blonde is muted (chroma 30 at the base), so hand-picked at its values with more gold in it
    'hair': {'A': '#4b2c1e', 'B': '#7a4d2b', 'C': '#b5853f', 'D': '#d9b057', 'E': '#f0d27c', 'F': '#fff0b4', 'V': '#8f6038'},
    # the pink ends: a plum deep to a pale rose, hand-picked (the master pink's base and light with a magenta shadow)
    'tips': {'r': '#5a2a4c', 's': '#96467a', 't': '#c9669a', 'u': '#ea8fb4', 'v': '#fbc3d2'},
    'glasses': {'k': '#1d1922', 'K': '#4b4552'},
    'top': {'Q': '#1b1922', 'R': '#2a2833', 'T': '#3d3b49', 'U': '#676475'},                # black, cool, its lit edge grey
    'jeans': {'G': '#2b3a63', 'H': '#446394', 'M': '#6288b8', 'N': '#93b6da'},                 # a mid denim, lit pale
    'shoes': {'W': T('cloth', 'white', 1), 'X': T('cloth', 'white', 2), 'Y': T('cloth', 'white', 3), 'Z': T('cloth', 'white', 5)},
}
LOOKS['mae'] = {
    # the funeral: the same clothes in black, the trousers a value over the top so the waist still shows
    'funeral': {'top': {'Q': '#141218', 'R': '#201e27', 'T': '#302e3a', 'U': '#565363'},
                'jeans': {'G': '#1c1a22', 'H': '#2f2c38', 'M': '#45414f', 'N': '#6a6575'},
                'shoes': {'W': '#17151b', 'X': '#26232c', 'Y': '#383440', 'Z': '#5d5866'}},
}
PARTS['mae'] = {
    'S': [
        ('back', 8, 33, """
...oDDCBB...................
...oEDCCBA..................
..oEEDDCCBAo................
..oEuDDCCBAAo......oAACDtDCo
.oEuuDCCCBo.................
.ouutDsCrr..................
.ouutts.....................
.ouvuts.....................
.otuvut.....................
ottuuts.....................
osttuts.....................
oosttso.....................
outtso......................
otsroo......................
oooo........................
"""),
        ('legs', 17, 47, """
.oNMMMMHHHHGo...
oNMMMMMHHHHGGo..
oNNMMMMoMHHHGo..
oNMMMMMoNMHHGo..
.oNMMMMoNMMHGo..
.oNMMMHoNMMHHo..
.oNNMMHoNNMHHo..
.oNMMHooNMMHGo..
.oNMMHo.oNMMHGo.
.oNMMHo.oNMMHGo.
.oNMMHo..oNNMHo.
.oNNMHo..oZYYXo.
oZZYYXo..oZZYYXo
oZZZYXo..ooooooo
ooooooo.........
"""),
        ('torso', 17, 37, """
.oooo33221oooo.
o4UT443332TR2o.
o4UUT43332TRR2o
oUUTTT333TTRRQo
oUUTTTTTTTTRRQo
.oUTTTTTTTRRQo.
.oURRTTTTRRQQo.
..oUTTTTTTRQo..
..oUTTTTTTRQo..
..oUTTTTTRRQo..
.oUUUTTTTRRRQo.
.oooooooooooo..
"""),
        ('armr', 29, 37, """
.ooo..
o332o.
o3322o
o3322o
.o332o
.o332o
.o332o
.o322o
o332o.
o332o.
o332o.
o332o.
o3332o
o3322o
.o22o.
..oo..
"""),
        ('arml', 12, 37, """
...ooo.
..o443o
.o4433o
.o4433o
.o4432o
.o4432o
.o432o.
.o432o.
.o432o.
.o432o.
.o432o.
.okkko.
o4332o.
o4332o.
.o322o.
..ooo..
"""),
        ('head', 11, 16, """
........oooooooooo.........
.....oooDEFFEDCEEDooo......
...ooDEFFEEDBCDEFEDDCoo....
..oDEFEEDCEDBCEFCEEDDDCo...
.oDEFEDCEFEDBCEFEDCEDDDCo..
.oEFEDCEFFEDBCDFFEDCEDDCo..
oDEEDCEFFEDB2BCDEFEDCEDDBo.
oDEDCDEFEDB2332BCDEEDCDDBo.
oDEDCDEEDB3444332BCDDCDDBo.
oDDCDEDBVV3444333VVBCDCDBo.
oDDCDDB3344444333332BCDDBo.
oDDCDCkkkkkk333kkkkkkCDCBo.
oDDCCBkwgjwkkkkkwgjwkBDCBo.
oDCCCBkwiiwk343kwiiwkBDCBo.
oDDCBAk3jj3k343k3jj3kBCCBo.
oDDCB33KKKK33423KKKK32BCBo.
oDDCB3bbb33p333p33bbb2BCBo.
oDDCBB233333LLL333332BCDCo.
.....Ao2333332333322oACDDCo
......Aoo333333332ooBCDEDCo
........oooooooooooBCDEDtCo
"""),
        ('lock', 28, 37, """
oBCDuEtCso.
orCtuutCso.
orstuvutso.
orstuutso..
orsttsso...
.orsttsro..
..orstutso.
...orsuutso
...orstutso
....orssro.
.....oooo..
"""),
    ],
    'E': [
        ('legs', 19, 48, """
.oNMMMMMHHHo
oNNMMMMHHHGo
oNMMMMMHHHGo
oNMMMMMHHGo.
oGoNMMMMHGo.
oGoNMMMHHGo.
oGGoNMMHHo..
oGGoNMMHHo..
oGGoNMMHHo..
oGHoNMMHHo..
oGHoNNMMHo..
oWXoZZYYYXo.
oWWoZZZZYYXo
oooooooooooo
"""),
        ('torso', 18, 37, """
.oooooooooooo.
oUTTTTUU3332o.
oUTTTTTT33332o
oUTTTTTTTT332o
oUTTTTTTTTTRRo
ooTTTTTTTRRQQo
.oUTTTTTTRQQo.
.oUTTTTTTRQo..
.oUTTTTTTRQo..
.oUTTTTTTRQo..
oUUUUTTTTRRQo.
ooooooooooooo.
"""),
        ('lock', 29, 35, """
.BCo...
ossso..
osttso.
orsttso
.orstso
.orstso
..orsso
..orsso
...oro.
...oo..
"""),
        ('arm', 19, 37, """
.oooo...
o4433o..
o4433o..
o4432o..
o4432o..
.o432o..
.o432o..
.o432o..
..o432o.
..o432o.
..o432o.
..okkko.
..o4332o
..o4332o
...o322o
....ooo.
"""),
        ('head', 8, 16, """
..........ooooooooo........
........ooDEFFECEEDoo......
......ooDEFFEDCEFFEDCoo....
.....oDEFFEDDCEFFEEDDCo....
....oDEFFEEDCDEFFEEDDDCo...
...oDEFFEDCDEFEDCEFEEDCBo..
...oDEFEEDCDEFFEDCDEEDB3o..
..oDEEEEDCDEFFEDCDEEDB34o..
..oDEEEDCCDEFEEDCDEDB344o..
..oDEEDDCDEEEEDCCDDBVVV4o..
..oDEEDDCDEEEDDCCDB33444o..
..oDEDDDCDEEDDCCB33kkkkk3o.
..oDDDDCCDEEDCBkkkkkwgik3o.
..oDDDCCDDEDDCB3333kwijk33o
..oDDDCCDDDDCBA3333k3jjk33o
..oDDCCDDEDDCBA33333KKK33o.
..oDDCCDDEDDCB33bbb3333LLo.
.oEDDCCDDEDCBB233bb3333Lo..
.oEEDDCDEEDCBAo22233333o...
.oEuEDCDEtDCCBAo2211oooo...
ouEutDCDuEtDCBAoo2211o.....
"""),
        ('tail', 7, 37, """
.ouvutsDuutsBo
.ouvvutsruutso
.ouvvutsruut..
..ouuuttsrut..
..otuuttsrut..
.ottuuttsrts..
otuvutsrtuso..
ouvuttsrttso..
ouuttsottsro..
.ossroutsro...
..oooottso....
......ooo.....
"""),
    ],
    'N': [
        ('back', 9, 41, """
..oo
.ots
outs
outs
otts
.osr
..oo
"""),
        ('legs', 17, 47, """
.oNMMMMHHHHGo.
oNMMMMMHHHHGGo
oNMNNMMoMNNHGo
oNMHHMMoMHGHGo
.oNMMMHoMMMHHo
.oNMMHHoNMMHGo
oNNMMHoNMMHHo.
oNMMHo.oNMHGo.
oNMMHo.oNMHGo.
oNMMHo.oNMHGo.
.oNNMHooNMHGo.
.oYYXXooNNMHo.
oZYYXXooYYXXo.
oooooo.oYXXXXo
.......ooooooo
"""),
        ('torso', 17, 37, """
.ooooooooooooo.
o44UT333332TR2o
o4UUTTTTTTTRR2o
oUUTTTTTTTTTRRo
.oUTTTTTTTRRRo.
.oUTTTTTTTRRRo.
.oUTTTTTTTRRQo.
..oUTTTTTRRQo..
..oUTTTTTRRQo..
..oUTTTTTRRQo..
.oooUTTTTRRRQo.
.oooooooooooo..
"""),
        ('arml', 13, 37, """
..ooo.
.o443o
o4433o
o4433o
o4432o
o4432o
o432o.
o432o.
o432o.
o432o.
o432o.
o432o.
o4322o
o4322o
.o22o.
..oo..
"""),
        ('armr', 30, 37, """
.ooo..
o332o.
o3322o
o3322o
o3322o
o3322o
.o332o
.o332o
.o332o
.o332o
.o322o
.okkko
o3322o
o3322o
.o22o.
..oo..
"""),
        ('head', 11, 16, """
........oooooooooo.........
.....oooDEFFEDEEDDooo......
...ooDEFFEDDEFEEDDDDCoo....
..oDEFFEEDDEFFEDDEEDDDCo...
.oDEFFEEDCDEFFEEDDEEDDDCo..
.oEFFFEEDCEFFFFEDDEEEDDCo..
oDEFFEEDCDEEFFFEEDCDEEDDCo.
oEEFFFEDCDEFFFFEEDCDEEDDBo.
oEEEFEDDCEEEFFEEDDCDEEDCBo.
oEEEEEDCCDEEEEEEDCCDEDDCBo.
oDEEEDDCCDEEEEEDDCCDDDDCBo.
oDEEEDCCDDEEEEDDDCCDDDCCBo.
oDDEDDCCDDEEEDDDCCCDDDCBBo.
oDDDDDCCDDDEEDDDCCDDDCCBBo.
oDDDDCCDDDDDDDDCCCDDDCCCBo.
oDDDDCCDDEDDDDDCCDDEDCCDCo.
oDEDDCCDEEDDDDDCCDEEDCCDCo.
oEEDDCDEEDDDEDDCCDEDDCDECo.
oEEDDCDEEDDEEDDCCEEDDCEDCo.
oEuDDCDEuDDEuEDCDEuDDCuDCo.
.outtsDuuuttsDuuuttsDuuttso
"""),
        ('tail', 13, 37, """
ottssuvuuttssuvuuttsuvuto..
.otsstuvuuttssuvvuttsuvto..
..osstuuvuttsstuvuttssuvto.
...osttuuuttsrstuuuttsuuto.
....otttuutssrsttuuttstuuto
....ostttuttsrsstuuttssuvto
....osstttutsrrsttuttsrtuto
.....osstttsrosttuutsrtuuto
......osstsrosttutsrttutso.
.......ossroosttsrotttsro..
........ooo..osso.ostsro...
..............oo...oooo....
"""),
    ],
    'W': [
        ('legs', 19, 48, """
oNMMMMMHHHo.
oNNMMMMHHHGo
oNMMMMMMHHGo
.oNMMMMMHHGo
.oNMMMMHGoGo
.oNMMMHHGoGo
..oNMMHHoGGo
..oNMMHHoGGo
..oNMMHHoGGo
..oNMMHHoHGo
..oNNMMHoHGo
.oZZYYYXoXWo
oZZZYYYXoWWo
oooooooooooo
"""),
        ('torso', 18, 37, """
.oooooooooooo.
.o4333UUTTTTRo
o43333TTTTTTRo
o433UTTTTTTTRo
oUUTTTTTTTTRRo
oURRTTTTTTTRoo
.oUTTTTTTTRQo.
..oUTTTTTTRQo.
..oUTTTTTTRQo.
..oUTTTTTTRQo.
.ooUUTTTTTRRQo
.ooooooooooooo
"""),
        ('arm', 23, 37, """
...oooo.
..o4433o
..o4433o
..o4432o
..o4432o
..o432o.
..o432o.
..o432o.
.o432o..
.o432o..
.o432o..
.o432o..
o4332o..
o4332o..
o322o...
.ooo....
"""),
        ('head', 15, 16, """
........ooooooooo.........
......ooDEFFEDEDCoo.......
....ooDEFFFEDCEEDDCoo.....
....oDEFFEEDCDEEDDDCCo....
...oDEFFEEDCDEFEDDDCCBo...
..oBDEFFEDCDEFFEDCDDDCBo..
..o4BDEFFEDCDEFFEDCDDCBo..
..o44BDEEDCDEFFEDCDDDCCBo.
..o444BDEEDCDEFEEDCDDDCBo.
..o4VVVBDEDCDEEEDDCDDCCBo.
..o44433BDDCDEEEDCCDDCCBo.
.o4kkkkk33BCDEEEDDCDDDCBo.
.o4kigwkkkkkBCDEEDCCDDCBo.
o44kjiwk3333BDDEDDCCDDCBo.
o43kjj3k3333ABDDDDCCDDCBo.
.o43KKK33333ABDEDDCCDDCBo.
.oLL3333bbb33BDEEDCCDDCBo.
..oL3333bb332BCDEDDCCDDCBo
...o43333222oACDEDDCDDDCBo
...oooo3221ABDEuDCDDEuDCBo
.....o3221ABDEutCDEutDCCBo
"""),
        ('tail', 19, 37, """
....orsDtuEtCDuutDsCso.
...orstuvutsortuutssro.
..orstuvutso.rtuutsro..
..orstuutso..ttuttsro..
..orsttutso..stuutsso..
.orstutso....rtuvutsro.
ostuutso....ostuvutssro
osuvutro....ortuvutsro.
ostutsro.....ostutso...
.osttso.......ossro....
..oooo.........ooo.....
"""),
    ],
}
VARIANTS['mae'] = {
    'S': {
        'lock_b': (28, 37, """
oBCDuEtCso.
oBCDuEtCso.
orCtuutCso.
orstuvutso.
orstuutso..
orsttsso...
.orsttsro..
..orstutso.
...orsuutso
...orstutso
....orssro.
.....oooo..
"""),
        'back_b': (8, 33, """
...oDDCBB...................
...oEDCCBA..................
..oEEDDCCBAo................
..oEuDDCCBAAo......oAACDtDCo
.oEuuDCCCBo.................
.ouutDsCrr..................
.ouutts.....................
.ouvuts.....................
.ouuvtsr....................
.otuvut.....................
ottuuts.....................
osttuts.....................
oosttso.....................
outtso......................
otsroo......................
oooo........................
"""),
        'blink': (18, 28, """
3333.....3333
3333.....3333
AAAA.....AAAA
"""),
    },
    'E': {
        'tail_b': (7, 37, """
.ouvutsDuutsBo
.ouvutsDuutsBo
.ouvvutsruutso
.ouvvutsruut..
..ouuuttsrut..
..otuuttsrut..
.ottuuttsrts..
otuvutsrtuso..
ouvuttsrttso..
ouuttsottsro..
.ossroutsro...
..oooottso....
......ooo.....
"""),
        'blink': (28, 28, """
333
333
AAA
"""),
    },
    'N': {
        'tail_b': (13, 37, """
ottssuvuuttssuvuuttsuvuto..
ottssuvuuttssuvuuttsuvuto..
.otsstuvuuttssuvvuttsuvto..
..osstuuvuttsstuvuttssuvto.
...osttuuuttsrstuuuttsuuto.
....otttuutssrsttuuttstuuto
....ostttuttsrsstuuttssuvto
....osstttutsrrsttuttsrtuto
.....osstttsrosttuutsrtuuto
......osstsrosttutsrttutso.
.......ossroosttsrotttsro..
........ooo..osso.ostsro...
..............oo...oooo....
"""),
    },
    'W': {
        'tail_b': (19, 37, """
....orsDtuEtCDuutDsCso.
....orsDtuEtCDuutDsCso.
...orstuvutsortuutssro.
..orstuvutso.rtuutsro..
..orstuutso..ttuttsro..
..orsttutso..stuutsso..
.orstutso....rtuvutsro.
ostuutso....ostuvutssro
osuvutro....ortuvutsro.
ostutsro.....ostutso...
.osttso.......ossro....
..oooo.........ooo.....
"""),
        'blink': (19, 28, """
333
333
AAA
"""),
    },
}
# the breath: frame 1 both arms settle a row; frame 2 the lengths follow a row lower. The face and the crown never move
IDLE['mae'] = {
    'S': {1: {'armr': ('armr', 0, 1), 'arml': ('arml', 0, 1)},
          2: {'armr': ('armr', 0, 1), 'arml': ('arml', 0, 1), 'lock': ('lock_b', 0, 0), 'back': ('back_b', 0, 0)}, 3: 'blink'},
    'E': {1: {'arm': ('arm', 0, 1)}, 2: {'arm': ('arm', 0, 1), 'tail': ('tail_b', 0, 0)}, 3: 'blink'},
    'N': {1: {'armr': ('armr', 0, 1), 'arml': ('arml', 0, 1)},
          2: {'armr': ('armr', 0, 1), 'arml': ('arml', 0, 1), 'tail': ('tail_b', 0, 0)}, 3: {}},
    'W': {1: {'arm': ('arm', 0, 1)}, 2: {'arm': ('arm', 0, 1), 'tail': ('tail_b', 0, 0)}, 3: 'blink'},
}

# ======================================================================================================================
# AGNES (id agnes, about 80): small and stooped, white hair in a high bun, glasses, a purple dress with a pale collar and
# cuffs, dark shoes. Who she is at 1x: the bun, the head sunk between the shoulders, the hands folded in front.
#   height    her head is the player's own size, but it sits 8 rows lower (the crown without the bun on y24, the player's on y16);
#             with the bun she stands 45 rows, her body 18 rows under the chin where the player's has 26
#   stoop     facing S the chin's line lies over the collar and the shoulders rise beside the jaw, no neck; side on the back
#             is a round hump and the face hangs forward of the toes (the nose 7 px past the shoe); from behind the hump
#             and the collar cover the nape
#   head      the hair swept up to the bun from every side, the ears bare, the nape's skin showing under it from behind (a
#             bob with a bun on it is another hairdo); pale brows, a heavy lid over a small eye, soft lines from the nose to
#             the mouth, the lips thin
#   glasses   thin round rims in slate, not Caitlyn's square black ones
#   dress     plum purple to the ankle, long sleeves, gathers under the folded hands, a lit hem; a pale round collar
# ======================================================================================================================
_SA = {'1': SKIN_PEACH[1], '2': '#d58c74', '3': '#f3c4a2', '4': '#fde0bd'}          # the player's, a little paler and cooler
RAMPS['agnes'] = {
    'skin': dict(_SA, b=mix(_SA['3'], T('cloth', 'red', 4), 0.30), p=mix(_SA['2'], T('cloth', 'red', 2), 0.55)),
    'eye': {'w': T('glass', 'glass', 3), 'g': T('cloth', 'white', 5), 'i': '#33507e', 'j': '#7fa6cc'},          # blue
    'hair': {'A': '#3d3846', 'B': '#76728a', 'C': '#a5a3b5', 'D': '#cfccd2', 'E': '#eeeae4', 'F': '#fffdf6',    # white, cool shades
             'V': '#5a3a3c', 'e': '#c9b3ad'},
    'glasses': {'k': '#35384a'},
    'dress': {'l': '#271a3d', 'm': '#422b61', 'n': '#5f4086', 'q': '#835ca8'},
    'collar': {'x': '#b7b0c4', 'y': '#f4ede0'},
    'shoes': {'W': '#1f1a26', 'X': '#332c3a', 'Y': '#4e4452', 'Z': '#7d7078'},
}
LOOKS['agnes'] = {
    'funeral': {'dress': {'l': '#141218', 'm': '#25222c', 'n': '#38343f', 'q': '#5a5563'},        # black, the collar greyer
                'collar': {'x': '#8f8a9c', 'y': '#cfc9cc'}},
}
PARTS['agnes'] = {
    'S': [
        ('neck', 15, 42, """
oo...............oo
.oo1111111111111oo.
..oo11111111111oo..
"""),
        ('skirt', 13, 53, """
..oqnmqnnllllnnmnnmlo..
.oqqnmqnnmnnnmnnmnmmlo.
oqqnnmqqnmmnnnmnnnmnmlo
oqqqnmqqnnmnnnmmnnmnmlo
oqqqnnqqqnnnnnnnnnmmmlo
.ooooZYXXoooooYXXWoooo.
....oZYXXo...oYXXWo....
....oZYXXo...oYXXWo....
....oooooo...oooooo....
"""),
        ('body', 12, 41, """
..oo.................oo..
.oqqn...............nmmo.
oqqnnyy...........xxnnmmo
oqqnmlyyyyyxlyyyyxxlnmmlo
oqqnmlnxyyxnnnxyxxnlnmmlo
oqqnmlqnnnnnnnnmmmmlnmmlo
oqqnmlqnnnnnmnnmmmmlnmmlo
oqqnnmlnnnnnmnnmmmlnnmmlo
oqqqnnnmlnnnmnnmmlnnnmmlo
onqqqnnnyy43332xxnnnnnmlo
.omnnnnnyx43232xxnnnmmlo.
..ollmmmlo3212olmmmmllo..
"""),
        ('head', 12, 17, """
..........ooooo..........
........ooEFFEDoo........
.......oEFFECEDDCo.......
.......oEFEDCEEDCo.......
.......oEEDCEEDDBo.......
.......oDDCCDDDCBo.......
.....oooBCCCCCCBBooo.....
...ooDEFEEDDCDDEEDDCoo...
..oDEFFEEDDDCDDEEEDDDCo..
.oDEFFEEDDDCDDDEEEDDDCCo.
.oEFFEEDDDCCBCCDDEEDDCCo.
oDEFEDCCB2222222BCCDEDCBo
oDEEDCB23444433332BCDDCBo
oDEDCB2344444333332BCDCBo
oDEDCB3eee44333eee2BCDCBo
oDDCB3kkkk33433kkkk2BCDBo
o33CBk3333k343k3333kBC22o
o32CBkVVVVkkkkkVVVVkBC12o
o321Bkwgjwk343kwgjwkB112o
o4321k2ii2k343k2ii2k112o.
.oo233kkkk33423kkkk221o..
...o3bbb323333323bbb2o...
...o33b32p33333p23b32o...
....o23333ppppp33332o....
....o223333222333222o....
.....oo22333333222oo.....
.......ooooooooooo.......
"""),
    ],
    'E': [
        ('neck', 19, 40, """
oo1.........
..o11.......
...o1111....
....11111...
........11oo
"""),
        ('skirt', 12, 53, """
..oqqnmqnnnmnnnmmlo...
.oqqnnmqqnnmnnnnmmlo..
.oqqqnmqqnnmnnnnnmmlo.
oqqqnnmqqnnnmnnnnmmmlo
oqqqqnqqqnnnnnnnnmmmlo
.oooooWXoooZYXXoooooo.
.....oWXXXoZYXXXo.....
.....oWXXXoZZYYXXo....
.....ooooooooooooo....
"""),
        ('body', 11, 40, """
.....oooyyx............
...ooqqnyyyx...........
..oqqnnnyyyyyx.........
.oqqnnnnmxyyyyyxxo.....
.oqqnnlqqqnnmlxyyxno...
oqqnnnlqqqnnmlnnxmmo...
oqqnnnlqqqnnmlnnnmmo...
oqnnnmlqqnnnmlnnnnmo...
oqnnnmlqqnnnnmlnnnmmo..
.onnnmlqqqnnnnnmmlmooo.
..onnmlnqqnnnnnnmyx432o
..onnmmlmnnnnnnmmyx321o
...onnmmllllllllllmooo.
"""),
        ('head', 12, 17, """
.......ooooo.............
.....ooEFFEDoo...........
....oEFFECEDDCo..........
....oEFEDCEEDCo..........
....oEEDCEEDDBo..........
....oDDCCDDDCBo..........
....ooCBBCCCCBooooo......
...ooDEDCCDEEEDDDCoo.....
..oDEEDDCDEFFEEDDDDCo....
.oDEEDDCDEFFEEEDDDDCCo...
.oEEDDCDDEFFEEDDDCCB2o...
oDEEDCDDEEFEEDDCCB234o...
oDEDDCDDEEEEDDCB23344o...
oDEDCCDDEEEDDCB233444o...
oDDDCCDEEEDDCB2333eee4o..
oDDCCDDEEDDCB2333kkk34o..
.oDCCDDEDCB33233k333k4o..
.oCCDDDDCB3232kkkVVVk4o..
..oCDDDCCB321333kwgik34o.
...oCDDCBA232333k2ijk332o
....oCCBA22333333kkk3332o
.....ooo12233bbb333332oo.
.......oo1223bb3233ppo...
..........122333233333o..
...........11223333332o..
.............11o233332o..
................oooooo...
"""),
    ],
    'N': [
        ('neck', 18, 40, """
o22222222211o
o22222222211o
"""),
        ('head', 12, 17, """
..........ooooo..........
........ooEFFEDoo........
.......oEFFEDEDDCo.......
.......oEFEDCDEDCo.......
.......oEEDDCEEDBo.......
.......oDDCDDCDCBo.......
.....oooBCCBCCBCBooo.....
...ooDEFEDDCDCDEEDDCoo...
..oDEFFEEDDCDCDEEEDDDCo..
.oDEFFEEDDDCDDCDEEEDDDCo.
.oEFFEEDDDCDDDCDDEEDDDCo.
oDEFFEDDDCDDDDDCDDEEDDCBo
oDEFEEDDDCDDDDDCDDEEDDCBo
oDEEEDDDCCDDDDDCCDDEDDCBo
oDEEDDDDCDDDDDDDCDDEDCCBo
oDDEDDDCCDDDDDDDCCDDDCCBo
o33CDDDDCDDDDDDDDCDDCB22o
o32BDDDCCDDDDDDDDCCDCB12o
o212BDDCDDDDDDDDCDCCB112o
.o222BCDCDDDDDDCDCCB112o.
..oo22BCDCDDDDCDCCB11oo..
....o22BCCDCDCCBBB11o....
.....o222BBBBBBB211o.....
"""),
        ('skirt', 13, 53, """
..oqnmqnnmnnnnnmnnmlo..
.oqqnmqnnmnnnmnnmnmmlo.
oqqnnmqqnmmnnnmnnnmnmlo
oqqqnmqqnnmnnnmmnnmnmlo
oqqqnnqqqnnnnnnnnnmmmlo
.ooooYXXXoooooXXXWoooo.
....oYXXXo...oXXXWo....
....oYXXXo...oXXXWo....
....oooooo...oooooo....
"""),
        ('body', 12, 40, """
..oooooyyyyyyyyyxxooooo..
.oqqqnxyyyyyyyyyxxxnnmmo.
oqqqnnqxxxxxxxxxxxnnnnmmo
oqqnnlqqqnnnnnnnmmmlnnmmo
oqqnnlqqnnnnnnnnmmmlnnmmo
oqqnnlqqnnnnnnnnmmmlnnmmo
oqqnmlqqnnnnnnnmmmmlnmmlo
oqqnmlqnnnnnnnnmmmmlnmmlo
oqqnnmlqnnnnnnnmmmlnnmmlo
onqnnmlqnnnnnnnmmmlnnmmlo
.olnnmmlqnnnnnmmmlnmmllo.
..ollmmlqnnnnnnmmlmmllo..
...olllnnnnnnnnmmmlllo...
"""),
    ],
    'W': [
        ('neck', 20, 40, """
.......1oo
......11o.
.111111o..
.11111....
oo111.....
"""),
        ('skirt', 16, 53, """
..ooqqnmqnnnmnnnmmlo..
.oqqnnnmqqnnmnnnnmmlo.
oqqqnnnmqqnnmnnnnmmlo.
oqqqnnnmqqnnnmnnnmmmlo
oqqqqnnnqqqnnnnnnmmmlo
.ooooooZYYXoooXWooooo.
....oZYYXXoXXXWo......
....oZZYYXXoXXXWo.....
....ooooooooooooo.....
"""),
        ('body', 16, 40, """
............xyyooo....
...........xyyynmmoo..
.........xyyyyynnnmmo.
....onxyyyyyxqnnnmmo..
...onxyyxlqqqnnmlnmmo.
...onqxnnlqqqnnmlnnmmo
...oqqnnnlqqqnnmlnnmmo
...oqnnnnlqqnnnmlnnmmo
..oqqnnnlqqnnnnmlnnmmo
.oooqlqqqnnnnnnmlnmmo.
o443yyqnnnnnnmmlnmmo..
o332xynnnnnnmmlmmmo...
.ooonllllllllllmmmo...
"""),
        ('head', 13, 17, """
.............ooooo.......
...........ooEFFEDoo.....
..........oEFFEDCDDCo....
..........oEFEDCDDCCo....
..........oEEDDCDDCBo....
..........oDDCDDCDCBo....
......oooooDCCCCBBCoo....
.....ooDEFFEDDDCCDCDoo...
....oDEFFFEEDDDCDDDDCCo..
...oDEFFFEEDDDDCDDDDDCCo.
...o3BDEFFEEDDDDCDDDDCCo.
...o443BCDEEEEDDDCDDDDCBo
...o44433BCDEEEDDDCDDDCBo
...o444333BCDEEDDDDCDDCBo
..o4eee4333BCDEEDDCCDDCBo
..o43kkk3333BCDEDDDCCDCBo
..o4k333k33233BCDDDCCDCo.
..o4kVVVkkk2323BCDDDCCBo.
.o44kigwk3332123BCDDCBo..
o434kji2k3332232ABCDCo...
o4333kkk333333222ABCCo...
.oo3333333bbb33221ooo....
...opp3323bb33221oo......
..o433332333332211.......
...o43333333332211.......
...o233332o11............
...oooooo................
"""),
    ],
}
VARIANTS['agnes'] = {
    'S': {
        'body_b': (12, 42, """
..oo.................oo..
.oqqn...............nmmo.
oqqnnyy...........xxnnmmo
oqqnmlyyyyyxlyyyyxxlnmmlo
oqqnmlnxyyxnnnxyxxnlnmmlo
oqqnmlqnnnnnnnnmmmmlnmmlo
oqqnnmlnnnnnmnnmmmlnnmmlo
oqqqnnnmlnnnmnnmmlnnnmmlo
onqqqnnnyy43332xxnnnnnmlo
.omnnnnnyx43232xxnnnmmlo.
..ollmmmlo3212olmmmmllo..
"""),
        'body_c': (12, 42, """
..oo.................oo..
.oqqn...............nmmo.
oqqnnyy...........xxnnmmo
oqqnmlyyyyyxlyyyyxxlnmmlo
oqqnmlnxyyxnnnxyxxnlnmmlo
oqqnmlqnnnnnnnnmmmmlnmmlo
oqqnmlqnnnnnmnnmmmmlnmmlo
oqqnnmlnnnnnmnnmmmlnnmmlo
oqqqnnnmlnnnmnnmmlnnnmmlo
onqqqnnnyy43332xxnnnnnmlo
.omnnnnnyx43232xxnnnmmlo.
..ollmmmlo3212olmmmmllo..
"""),
        'blink': (18, 34, """
3333.....3333
2222.....2222
VVVV.....VVVV
"""),
    },
    'E': {
        'body_b': (11, 41, """
.....oooyyx............
...ooqqnyyyx...........
..oqqnnnyyyyyx.........
.oqqnnnnmxyyyyyxxo.....
.oqqnnlqqqnnmlxyyxno...
oqqnnnlqqqnnmlnnxmmo...
oqqnnnlqqqnnmlnnnmmo...
oqnnnmlqqnnnnmlnnnmmo..
.onnnmlqqqnnnnnmmlmooo.
..onnmlnqqnnnnnnmyx432o
..onnmmlmnnnnnnmmyx321o
...onnmmllllllllllmooo.
"""),
        'body_c': (11, 41, """
.....oooyyx............
...ooqqnyyyx...........
..oqqnnnyyyyyx.........
.oqqnnnnmxyyyyyxxo.....
.oqqnnlqqqnnmlxyyxno...
oqqnnnlqqqnnmlnnxmmo...
oqqnnnlqqqnnmlnnnmmo...
oqnnnmlqqnnnmlnnnnmo...
oqnnnmlqqnnnnmlnnnmmo..
.onnnmlqqqnnnnnmmlmooo.
..onnmlnqqnnnnnnmyx432o
..onnmmlmnnnnnnmmyx321o
...onnmmllllllllllmooo.
"""),
        'blink': (29, 34, """
333
222
VVV
"""),
    },
    'N': {
        'body_b': (12, 41, """
..oooooyyyyyyyyyxxooooo..
.oqqqnxyyyyyyyyyxxxnnmmo.
oqqqnnqxxxxxxxxxxxnnnnmmo
oqqnnlqqqnnnnnnnmmmlnnmmo
oqqnnlqqnnnnnnnnmmmlnnmmo
oqqnnlqqnnnnnnnnmmmlnnmmo
oqqnmlqqnnnnnnnmmmmlnmmlo
oqqnnmlqnnnnnnnmmmlnnmmlo
onqnnmlqnnnnnnnmmmlnnmmlo
.olnnmmlqnnnnnmmmlnmmllo.
..ollmmlqnnnnnnmmlmmllo..
...olllnnnnnnnnmmmlllo...
"""),
        'body_c': (12, 41, """
..oooooyyyyyyyyyxxooooo..
.oqqqnxyyyyyyyyyxxxnnmmo.
oqqqnnqxxxxxxxxxxxnnnnmmo
oqqnnlqqqnnnnnnnmmmlnnmmo
oqqnnlqqnnnnnnnnmmmlnnmmo
oqqnnlqqnnnnnnnnmmmlnnmmo
oqqnmlqqnnnnnnnmmmmlnmmlo
oqqnmlqnnnnnnnnmmmmlnmmlo
oqqnnmlqnnnnnnnmmmlnnmmlo
onqnnmlqnnnnnnnmmmlnnmmlo
.olnnmmlqnnnnnmmmlnmmllo.
..ollmmlqnnnnnnmmlmmllo..
...olllnnnnnnnnmmmlllo...
"""),
    },
    'W': {
        'body_b': (16, 41, """
............xyyooo....
...........xyyynmmoo..
.........xyyyyynnnmmo.
....onxyyyyyxqnnnmmo..
...onxyyxlqqqnnmlnmmo.
...onqxnnlqqqnnmlnnmmo
...oqqnnnlqqqnnmlnnmmo
..oqqnnnlqqnnnnmlnnmmo
.oooqlqqqnnnnnnmlnmmo.
o443yyqnnnnnnmmlnmmo..
o332xynnnnnnmmlmmmo...
.ooonllllllllllmmmo...
"""),
        'body_c': (16, 41, """
............xyyooo....
...........xyyynmmoo..
.........xyyyyynnnmmo.
....onxyyyyyxqnnnmmo..
...onxyyxlqqqnnmlnmmo.
...onqxnnlqqqnnmlnnmmo
...oqqnnnlqqqnnmlnnmmo
...oqnnnnlqqnnnmlnnmmo
..oqqnnnlqqnnnnmlnnmmo
.oooqlqqqnnnnnnmlnmmo.
o443yyqnnnnnnmmlnmmo..
o332xynnnnnnmmlmmmo...
.ooonllllllllllmmmo...
"""),
        'blink': (18, 34, """
333
222
VVV
"""),
    },
}
# the breath: frame 1 the shoulders and the collar sink a row, the hands hold; frame 2 the arms and the hands follow
IDLE['agnes'] = {
    'S': {1: {'body': ('body_b', 0, 0)}, 2: {'body': ('body_c', 0, 0)}, 3: 'blink'},
    'E': {1: {'body': ('body_b', 0, 0)}, 2: {'body': ('body_c', 0, 0)}, 3: 'blink'},
    'N': {1: {'body': ('body_b', 0, 0)}, 2: {'body': ('body_c', 0, 0)}, 3: {}},
    'W': {1: {'body': ('body_b', 0, 0)}, 2: {'body': ('body_c', 0, 0)}, 3: 'blink'},
}
