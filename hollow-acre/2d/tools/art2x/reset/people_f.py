"""The townsfolk redrawn at her density (P3 of the reset), round 2: the people of the first evening on the women's side,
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
  - STEPS[id][facing]: the parts only the walk uses (legs, arms, hems, shoes). WALK[id][facing]: its 8 frames (today's columns
    1-8), each a list of (part, dx, dy) or (part, dx, dy, first row, last row): that part, or those frame rows of it, moved.
  - DRESS[id][look]: clothes a look adds over the standing ones.
Letters: o outline; 1 2 3 4 skin (deep, shadow, base, light), b blush, p mouth, L lipstick; w g i j the eye (white, glint,
iris dark, iris light); A B C D E F hair (tuck, deep, shadow, base, light, shine), V lashes and brows, e pale brows; k K
the glasses' frame and its lower rim. The rest are each person's own clothes (RAMPS).
"""
from core import mix, ramp, OUTLINE, SKIN_PEACH

T = lambda f, n, i: ramp(f, n)[i]

RAMPS, LOOKS, PARTS, VARIANTS, IDLE, STEPS, WALK, DRESS = {}, {}, {}, {}, {}, {}, {}, {}

# ======================================================================================================================
# CAITLYN (id mae, 25): long blonde hair going pink at the ends, square black glasses, a black tank top, blue jeans, pale
# canvas shoes. Who she is at 1x: the blonde head with its black glasses, and the pink ends at her chest.
#   head      a round, full-cheeked face (17 px across the cheeks, two more than the player's, on the same head height);
#             the hair parted in the middle and swept off the forehead, the crown rounded at both corners, each lock with its
#             own shine at its own height. A one-sided smile, one brow line, the eyes grey (clearly not the player's green)
#   glasses   two square rings, 6 x 5, the top rim and the sides black, the lower rim a step lighter so the eyes are not
#             ringed; three px of skin between them under a one-row bridge; the arm runs back into the hair side on
#   lengths   to the hips, both BEHIND the shoulders, so the arms and the tank are clear in every facing. The pink comes in
#             lock by lock at staggered heights (over 6 rows from behind), a peach px between, and each lock ends in a point
#   body      her own stance: her LEFT hand on her hip (the player's is the right one), the right arm hanging with a black hair
#             tie, the weight on her right leg. A modest scoop with wide straps, a brown belt with a brass buckle, rolled cuffs
#   funeral   a long black cardigan over the same clothes (DRESS): typed fronts and back, and the arms' own px in wool
# ======================================================================================================================
_SK = {'1': SKIN_PEACH[1], '2': SKIN_PEACH[2],                    # deep and shadow the player's own
       '3': mix(T('metal', 'copper', 5), T('hair', 'pink', 5), 0.35),       # fairer and pinker than hers: base
       '4': mix(T('metal', 'gold', 4), T('cloth', 'white', 5), 0.4)}        # and a cream light
RAMPS['mae'] = {
    'skin': dict(_SK, b=mix(_SK['3'], T('cloth', 'red', 4), 0.38), p=mix(_SK['2'], T('cloth', 'red', 2), 0.42), L='#c2454f'),
    'eye': {'w': '#d3dcd6', 'g': T('cloth', 'white', 5), 'i': '#2f3a3a', 'j': '#6d7d78'},      # grey, a little green
    # the blonde: hand-picked a little over the master blonde's values with more gold (the base measures L74 C51, the master's L72 C35)
    'hair': {'A': '#4b2c1e', 'B': '#7a4d2b', 'C': '#b5853f', 'D': '#d9b057', 'E': '#f0d27c', 'F': '#fff0b4', 'V': '#8f6038'},
    # the pink ends: a plum deep to a pale rose, hand-picked darker and stronger than the master pink (the base L56 C47 against
    # L66 C37), so they hold beside the blonde
    'tips': {'r': '#5a2a4c', 's': '#96467a', 't': '#c9669a', 'u': '#ea8fb4', 'v': '#fbc3d2',
             'h': '#e29f88'},                                        # the peach px where the blonde turns
    'glasses': {'k': '#1d1922', 'K': '#4b4552'},
    'top': {'Q': '#1a1822', 'R': '#2b2936', 'T': '#434153', 'U': '#7a788c'},                # black, cool, its lit edge grey
    'jeans': {'G': '#2b3a63', 'H': '#446394', 'M': '#6288b8', 'N': '#93b6da', 'n': '#c3d7e8'},   # a mid denim, lit pale; the cuff
    'belt': {'a': '#46301f', 'c': '#7d5836', 'd': '#dcb65e'},
    'wool': {'I': '#17151b', 'O': '#26232d', 'P': '#3a3743', 'S': '#716d80'},                # the funeral's cardigan
    'shoes': {'W': T('cloth', 'white', 1), 'X': T('cloth', 'white', 2), 'Y': T('cloth', 'white', 3), 'Z': T('cloth', 'white', 5)},
}
LOOKS['mae'] = {
    # the funeral: black over black, so every piece keeps a light left edge and the trousers sit a value over the top
    'funeral': {'top': {'Q': '#141218', 'R': '#1d1b23', 'T': '#292731', 'U': '#5d596a'},
                'jeans': {'G': '#1f1d26', 'H': '#35323e', 'M': '#4d4957', 'N': '#7f7a8c', 'n': '#8f8a9c'},
                'belt': {'a': '#17151a', 'c': '#4a4654', 'd': '#b9b4bd'},
                'shoes': {'W': '#17151b', 'X': '#26232c', 'Y': '#383440', 'Z': '#6a6575'}},
}
DRESS['mae'] = {
    # a look's extra clothes: 'over' lies on the torso (and moves with it), 'sleeve' turns the arms' skin to wool down to the
    # hair tie or, on an arm without one, to the hand: its last rows, or from the frame row given in 'hand'
    'funeral': {'over': {
        'S': (17, 38, """
.SPI......IPO.
.SPI.......IPO
.SPPI.....IPPO
.SPPI.....IPPO
..SPI.....IPO.
..SPI....IPPO.
...SPI..IPPO..
...SPI..IPPO..
...SPI..IPPO..
..SPPI...IPPO.
.oSPPI..IPPPOo
oSPPI...IPPPOo
oSPOo....oPPOo
.ooo......ooo.
"""),
        'E': (18, 38, """
.SPPPPPI....
.SPPPPPI....
.SPPPPPPI...
.SPPPPPPI...
..PPPPPPI...
..SPPPPPI...
..SPPPPPI...
..SPPPPPI...
..SPPPPPI...
.SPPPPPPI...
oSPPPPPPI...
oSPPPPPPPPOo
oSPPPPPPPOOo
.oooooooooo.
"""),
        'N': (17, 38, """
.SSPPPPPPPPPO.
.SSPPPPPPPPPPO
.SPPPPPPPPPPOO
..SPPPPPPPPPO.
..SPPPPPPPPPO.
..SPPPPPPPPOO.
...SPPPPPPPO..
...SPPPPPPPO..
...SPPPPPPPO..
.oSPPPPPPPPPOo
.oSPPPPPPPPOOo
oSSPPPPPPPPPOo
oSPPPPPPPPPOOo
.oooooooooooo.
"""),
        'W': (20, 38, """
....IPPPPPO.
....IPPPPPO.
...IPPPPPPO.
...IPPPPPOO.
...IPPPPPP..
..IPPPPPOO..
..IPPPPPO...
..IPPPPOO...
..IPPPPPO...
..IPPPPPPOO.
..IPPPPPPPOo
oSPPPPPPPOOo
oSPPPPPPOOOo
.oooooooooo.
"""),
    }, 'sleeve': {'4': 'S', '3': 'P', '2': 'O', '1': 'I'},
        'hand': {'S': {'armr': 46, 'armr_b': 46}, 'N': {'arml': 47, 'arml_b': 47}, 'W': {'arm': 46, 'arm_b': 46}}},
}
PARTS['mae'] = {
    'S': [
        ('back', 9, 37, """
..oEEDCCBAA.........AABCDDDo...
.ooEFEDCBAA.........ABBCDEDDo..
.ohEFEDCBAA.........ABBCDEEDo..
.ouhEDCBAA..........ABBCDEFEDo.
.ouuhDChrA..........ArBCDEEEho.
otuvuhhstr..........rrBChhhEhuo
otuvutthso..........rrBChhuhuso
otuvuttsso..........ooshhuuuuso
ottuuttsso..........oosthuvuuso
osttuuttso..........oosttuvuuso
.osttuutso...........rsttuuvuso
.oosttutso............osttuuvso
..oosttuso.............osttuuso
...oosttso..............osttuso
....oosso................osttso
......oo..................osso.
...........................oo..
"""),
        ('legs', 17, 49, """
oNNMMMMoMHHHGo..
oNMMMMMoNMHHGo..
.oNMMMMoNMMHGo..
.oNMMMHoNMMHHo..
.oNNMMHoNNMHHo..
.oNMMHooNMMHGo..
.oNMMHo.oNMMHGo.
.oNMMHo.oNMMHGo.
onnNMHo..onNMHo.
oMHHHGo..oZYYXo.
oZZYYXo..oZZYYXo
oZZZYXo..ooooooo
ooooooo.........
"""),
        ('torso', 17, 37, """
.oooo33221oooo.
o4UT443332TR2o.
o4UUT43332TRR2o
oUUTTT333TTRRQo
oUUTTUTTTTTRRQo
.oUUTTUTTTTRQo.
.oURTTTTTRRQQo.
..oUTTTTTRRQo..
..oUUTTTRRQQo..
..oUUTTTTRRQo..
.oUUUUTUTTRRQo.
.oacaaddcaaao..
"""),
        ('armr', 26, 37, """
...oooo.....
..o4332o....
...o4332o...
....o4332o..
.....o4332o.
.....o43322o
....oo4322o.
...o43322o..
..o43322o...
.o43322o....
o433322o....
o43322oo....
.oooooo.....
"""),
        ('arml', 12, 37, """
..oooo.
..o443o
.o4433o
.o4433o
.o4432o
.o4432o
.o432o.
.o432o.
.o432o.
.okkko.
.o432o.
o4332o.
o4332o.
o4332o.
.o322o.
..ooo..
"""),
        ('head', 12, 16, """
........oooooooo........
.....oooEFFECDEEooo.....
...ooDEFFEDCBDEFEDDoo...
..oDEFFEEDCDBCEFFEEDCo..
.oDEFEEDCDEEBCEFFEDCDCo.
.oEFFEDCDEFDBCDFFEDCDCo.
oDEFEDCDEFEB2BDEFEDCDDCo
oEFEDCDEFEB332BEFEDCDDCo
oEEDCDEFEB34332BEFDCDDCo
oEDCDEDB344433332BEDCDCo
oDDCDCBVVV444333VVVBBDCo
oDDCDkkkkkk333kkkkkkBDCo
oDDCBkwgiwkkkkkwgiwkBDCo
oDCCBkwiiwk343kwiiwkBDCo
oDDCBk3jj3k343k3jj3kBCCo
.oDCB3KKKK33423KKKK3BCo.
.oDCB3bbb333333pbbb2BCo.
.oDCB23333LLLLp33332BDo.
oEDCAo2333322233322oACDo
oEDDCAoo333333332ooBCDDo
oEEDDCAoooooooooooABCDEo
"""),
    ],
    'E': [
        ('legs', 19, 49, """
oNNMMMMHHHGo
oNMMMMMHHHGo
oNMMMMMHHGo.
oGoNMMMMHGo.
oGoNMMMHHGo.
oGGoNMMHHo..
oGGoNMMHHo..
oGGoNMMHHo..
oGHonnNMHHo.
oGHoMHHHGGo.
oWXoZZYYYXo.
oWWoZZZZYYXo
oooooooooooo
"""),
        ('torso', 18, 37, """
.oooooooooooo.
oUTTTTUU3332o.
oUTTTTTT33332o
oUTTTTTTUT332o
oUTTTTTTTUTRRo
ooTTTTTTTTRQQo
.oUTTTTTTRQQo.
.oUTTTTTTRQo..
.oUTTTTTRRQo..
.oooTTTTTRQo..
oooooTTTUTRRo.
oacaaaaaacddo.
"""),
        ('head', 11, 16, """
........ooooooooo.......
......ooDEFFEDDEDoo.....
....ooDEFFEDCDEEDDoo....
...oDEFFEEDCDEFFEDDCo...
..oDEFFEEDCDEFFFEDCCo...
.oDEFFEDCDEFFEDCDEDBo...
.oDEFEDCDEFFEDCDEEDB3o..
oDEFEDCDEFEEDCDEEDB34o..
oDEEEDCDEEEDCCDEDB344o..
oDEEDCCDEEEDCCDDBVVV4o..
oDEEDCCDEEDDCCDB33444o..
oDEDDCCDEEDCCB33kkkkk3o.
oDDDDCCDEDCBkkkkkwgik3o.
oDDDCCDDEDCB3333kwijk33o
oDDDCCDDDDCA3333k3jjk33o
.oDDCCDDEDCA33333KKK33o.
.oDDCCDEEDCB3bbb3333LLo.
.oEDDCDEEDCB23bb333pLo..
.oEEDCDEEDCAo2233333o...
oEEEDCDEEDCAo2211ooooo..
oEEEDDCDEDCAoo2211o.....
"""),
        ('tail', 9, 37, """
.oEFEDDCDEDCBo
.ohEFEDCDEDCBo
ohhEEDCDEEDCBo
ouhhEDCDEEDCBo
ouuhhDCDEEhCo.
ouvuthChEEhso.
ouvuutshEhtso.
otvuutsuhhtso.
otuvutsuuhtso.
.otuutsuvutso.
.osttsouvutso.
..oosouuvtso..
....ootuvtso..
.....otuutso..
......ottso...
.......oso....
........o.....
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
..okkko.
..o432o.
..o4332o
..o4332o
..o4332o
...o322o
....ooo.
"""),
    ],
    'N': [
        ('arml', 10, 38, """
...ooo.....
..o443o....
..o4433o...
.o4433o....
.o4433o....
o44332o....
o443322o...
.o443322o..
..oo43332o.
....oo3332o
......ooooo
"""),
        ('armr', 31, 37, """
ooo...
o332o.
o3322o
o3322o
o3322o
o3322o
.o332o
.o332o
.o332o
.okkko
.o332o
o3322o
o3322o
o3322o
.o22o.
..oo..
"""),
        ('legs', 17, 49, """
oNMNNMMoMNNHGo
oNMHHMMoMHGHGo
.oNMMMHoMMMHHo
.oNMMHHoNMMHGo
oNNMMHoNMMHHo.
oNMMHo.oNMHGo.
oNMMHo.oNMHGo.
oNMMHo.oNMHGo.
onNMHo.onNMHo.
oYYXXo.oMHHGo.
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
.oacaaaaacaao..
"""),
        ('head', 12, 16, """
........oooooooo........
.....oooEFFEDEEDooo.....
...ooDEFFFEDDEFEDDDoo...
..oDEFFFEDDDEFFEDDDDCo..
.oDEFFFEDCDEFFFEDDEDDCo.
.oEFFFEDCDEEFFFEDCDEEDo.
oDEFFFEDCDEEFFEDCDEFEDCo
oDEFFEDCCDEEFEDCDEFFEDCo
oEEFEEDCBCDEEEDCDEFFEDCo
oEEEEDDCBCDEEEDCDEEFEDCo
oDEEEDDCBCDDEEDCCDEEEDBo
oDEEEDCCBCDDEDDCCDEEDCBo
oDDEDDCCBCDDEDDCCDDEDCBo
oDDDDDCBBCDDDDDCBCDDDCBo
oDDDDCCBCCDDDDCCBCDDDCBo
.oDEDCCBCDDDDDCCBCDDCBo.
.oEEDCCBCDDEDDCCBCDECBo.
.oEEDDCBCDEEDDCBBCDEDCo.
oEEFEDCBCDEEEDCBCDEEEDCo
oEFFEDCBDEFEEDCBCDEFEDCo
oEFFEDCCDEFFEDCBCDEFEEDo
"""),
        ('tail', 13, 37, """
oEEEDCCDEFFEDCBCDEEEDo
ohEEDCCDEFFEDCBCDEEEDo
.ohhEDCCDEFEDCBCDEEDo.
..ouhhDCCDEFEDCBCDEo..
..ouuhtsCDEFEDCBCEo...
..ouvuttsCDEEEDCBho...
..ouvuttssCDEEEDsho...
..ouvuuttsCDEEEDsuo...
..otvvuttsrhEhtsuuo...
..otuvuttsruhhtsuuo...
..osuuuttsruuhtrsuo...
..osttuttsruvuttrso...
...osttuusruvuttsoo...
...oosttsoruvuttoo....
.....ooo.ortutso......
..........ottso.......
...........ooo........
"""),
    ],
    'W': [
        ('legs', 19, 49, """
oNNMMMMHHHGo
oNMMMMMMHHGo
.oNMMMMMHHGo
.oNMMMMHGoGo
.oNMMMHHGoGo
..oNMMHHoGGo
..oNMMHHoGGo
..oNMMHHoGGo
.onnNMHHoHGo
.oMHHHGGoHGo
.oZZYYYXoXWo
oZZZYYYXoWWo
oooooooooooo
"""),
        ('torso', 18, 37, """
.oooooooooooo.
.o4333UUTTTTRo
o43333TTTTTTRo
o433UUTTTTTTRo
oUUUTTTTTTTRRo
oUUTTUTTTTTRoo
.oUUTTTTTTRQo.
..oUTTTTTTRQo.
..oUUTTTTRRQo.
..oUUTTTTTooo.
.oUUUUTTTToooo
.odcaaacaaooo.
"""),
        ('head', 15, 16, """
.......ooooooooo.......
.....ooDEFFEDDCDoo.....
....oDEFFFEDCDEDDCoo...
...oDEFFEEDCDEEEDDCCo..
..oDEFFEEDCDEFFEDDCCBo.
..oBDEFEDCDEFFFEDCDDCo.
..o4BDEFEDCDEFFEDCDEDBo
..o44BDEEDCDEFEDCDEEDBo
..o444BDEEDCDEEDCDEFDBo
..o4VVVBDEDCDEEDCDEFDBo
..o44433BDDCDEEDCDEEDBo
.o4kkkkk33BCDEEDCDDEDBo
.o4kigwkkkkkBCDEDCCDDBo
o44kjiwk3333BDDDCCDDDBo
o43kjj3k3333ABDDDCCDDBo
.o43KKK33333ABDEDCCDBo.
.oLp3333bbb33BDEEDCCBo.
..oL3333bb332BDEEDCDBo.
...o43333222oACDEEDCBo.
...oooo3221ABCDEEDDCBo.
.....o3221ABCDEEEEDCBo.
"""),
        ('tail', 25, 37, """
oABCDEEDDDBo.
.oBCDEEDChBo.
.oBCDEFDChhCo
.oBChEFEDhuso
..oshDEEhuuso
..osthEEtuvso
..ostuhhtuvso
..ostuuhtuuso
...osuvusttso
...osuvustoso
...oosuvtsooo
....ostuvtso.
.....ostuso..
......ostso..
.......osso..
........oo...
"""),
        ('arm', 20, 37, """
...oooo......
..o4433o.....
..o44332o....
...o44332o...
....o44332o..
.....o44332o.
......o43322o
.....o433322o
...oo43332oo.
.oo433322oo..
o4333322oo...
o333222oo....
.ooooooo.....
"""),
    ],
}
VARIANTS['mae'] = {
    'S': {
        'blink': (18, 28, """
3333.....3333
AAAA.....AAAA
3333.....3333
"""),
        'armr_b': (26, 37, """
...oooo.....
..o4332o....
...o4332o...
....o4332o..
.....o4332o.
.....o43322o
.....o43322o
....oo4322o.
..oo43322o..
.o43322oo...
o433322o....
o43322oo....
.oooooo.....
"""),
        'back_b': (9, 37, """
..oEEDCCBAA.........AABCDDDo...
.ooEFEDCBAA.........ABBCDEDDo..
.ohEFEDCBAA.........ABBCDEEDo..
.ouhEDCBAA..........ABBCDEFEDo.
.ouuhDChrA..........ArBCDEEEho.
otuvuhhstr..........rrBChhhEhuo
otuvutthso..........rrBChhuhuso
otuvutthso..........rrBChhuhuso
otuvuttsso..........ooshhuuuuso
ottuuttsso..........oosthuvuuso
osttuuttso..........oosttuvuuso
.osttuutso...........rsttuuvuso
.oosttutso............osttuuvso
..oosttuso.............osttuuso
...oosttso..............osttuso
....oosso................osttso
......oo..................osso.
...........................oo..
"""),
    },
    'E': {
        'blink': (28, 28, """
333
AAA
333
"""),
        'tail_b': (9, 37, """
.oEFEDDCDEDCBo
.ohEFEDCDEDCBo
ohhEEDCDEEDCBo
ouhhEDCDEEDCBo
ouuhhDCDEEhCo.
ouvuthChEEhso.
ouvuutshEhtso.
ouvuutshEhtso.
otvuutsuhhtso.
otuvutsuuhtso.
.otuutsuvutso.
.osttsouvutso.
..oosouuvtso..
....ootuvtso..
.....otuutso..
......ottso...
.......oso....
........o.....
"""),
    },
    'N': {
        'arml_b': (10, 38, """
...ooo.....
..o443o....
..o4433o...
.o4433o....
.o4433o....
.o44332o...
o44332o....
o443322o...
.ooo4332o..
....oo3332o
......ooooo
"""),
        'tail_b': (13, 37, """
oEEEDCCDEFFEDCBCDEEEDo
ohEEDCCDEFFEDCBCDEEEDo
.ohhEDCCDEFEDCBCDEEDo.
..ouhhDCCDEFEDCBCDEo..
..ouuhtsCDEFEDCBCEo...
..ouvuttsCDEEEDCBho...
..ouvuttssCDEEEDsho...
..ouvuttssCDEEEDsho...
..ouvuuttsCDEEEDsuo...
..otvvuttsrhEhtsuuo...
..otuvuttsruhhtsuuo...
..osuuuttsruuhtrsuo...
..osttuttsruvuttrso...
...osttuusruvuttsoo...
...oosttsoruvuttoo....
.....ooo.ortutso......
..........ottso.......
...........ooo........
"""),
    },
    'W': {
        'blink': (19, 28, """
333
AAA
333
"""),
        'arm_b': (20, 37, """
...oooo......
..o4433o.....
..o44332o....
...o44332o...
....o44332o..
.....o44332o.
......o44322o
......o43322o
....oo43332oo
.oo4333322oo.
o4333322oo...
o333222oo....
.ooooooo.....
"""),
        'tail_b': (25, 37, """
oABCDEEDDDBo.
.oBCDEEDChBo.
.oBCDEFDChhCo
.oBChEFEDhuso
..oshDEEhuuso
..osthEEtuvso
..ostuhhtuvso
..ostuhhtuvso
..ostuuhtuuso
...osuvusttso
...osuvustoso
...oosuvtsooo
....ostuvtso.
.....ostuso..
......ostso..
.......osso..
........oo...
"""),
    },
}
# the breath: frame 1 the hanging arm settles a row and the elbow of the other sinks; frame 2 the lengths follow a row lower
IDLE['mae'] = {
    'S': {1: {'arml': ('arml', 0, 1), 'armr': ('armr_b', 0, 0)},
          2: {'arml': ('arml', 0, 1), 'armr': ('armr_b', 0, 0), 'back': ('back_b', 0, 0)}, 3: 'blink'},
    'E': {1: {'arm': ('arm', 0, 1)}, 2: {'arm': ('arm', 0, 1), 'tail': ('tail_b', 0, 0)}, 3: 'blink'},
    'N': {1: {'armr': ('armr', 0, 1), 'arml': ('arml_b', 0, 0)},
          2: {'armr': ('armr', 0, 1), 'arml': ('arml_b', 0, 0), 'tail': ('tail_b', 0, 0)}, 3: {}},
    'W': {1: {'arm': ('arm_b', 0, 0)}, 2: {'arm': ('arm_b', 0, 0), 'tail': ('tail_b', 0, 0)}, 3: 'blink'},
}
# the walk, on the player's bob and sway with legs of her own: the rear foot stays on the ground and in sight (S and N), and side
# on a planted foot goes back an even 3 px a frame. From behind the legs are the front's played the other way, their heels to
# us; facing W is facing E's joints with every piece lit from the left again. The lengths swing in three tiers, each a frame
# behind the one over it
STEPS['mae'] = {
    'S': {
        'legs1': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoMHHHo..
..oNMMMoMHHGo..
..oNMMHoHHHGo..
..oNMMHoHHGGo..
..oNNMHoHHGGo..
..oNMMHoHMHHGo.
..oNMMHoXXXWo..
..oNMMHoXXWWo..
..oNMMHoooooo..
.onnNMHo.......
.oZYYXXo.......
.oZZYXXo.......
.ooooooo.......
"""),
        'legs2': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoMHHHo..
..oNMMMoMHHGo..
.oNNMMHoHHHGo..
.oNNMMHoHHGGo..
..oNMMHoHHGGo..
..oNMMHoHMHHGo.
..oNMMHoXXXWo..
..oNMMHoXXWWo..
.onnNMHoooooo..
.oZYYXXo.......
.oZZYXXo.......
.ooooooo.......
"""),
        'legs3': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoMHHHo..
..oNMMMoNMHHo..
..oNMMHoNNMHGo.
..oNMMHoNMMHGo.
..oNMMHoNMMHo..
..oNMMHonnNMHo.
..oNMMHoYYXXo..
.onnNMHoYYXXo..
.oZYYXXoooooo..
.oZZYXXo.......
.ooooooo.......
"""),
        'legs4': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoNMHHo..
..oNMMHoNMHHo..
..oMMHHoNMMHGo.
..oMMHHoNMMHGo.
..oMHHGoNMMHo..
..oMHHGoNMMHo..
.oMMHHGoNMMHo..
..oYXXXoNMMHo..
..oXXXWonnNMHo.
..ooooooZYYXXo.
.......oZZYXXo.
.......ooooooo.
"""),
        'legs5': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoNMHHo..
..oMMMHoNMHHo..
..oMMHHoNMMHo..
..oMHHGoNMMHo..
..oMHHGoNNMHo..
.oMMHHGoNMMHo..
..oYXXXoNMMHo..
..oXXXWoNMMHo..
..ooooooNMMHo..
.......onnNMHo.
.......oZYYXXo.
.......oZZYXXo.
.......ooooooo.
"""),
        'legs6': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoNMHHo..
..oMMMHoNMMHo..
..oMMHHoNNMMHo.
..oMHHGoNNMMHo.
..oMHHGoNMMHo..
.oMMHHGoNMMHo..
..oYXXXoNMMHo..
..oXXXWoNMMHo..
..oooooonnNMHo.
.......oZYYXXo.
.......oZZYXXo.
.......ooooooo.
"""),
        'legs7': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoNMHHo..
..oNMMMoNMMHo..
.oNNMMHoNMMHo..
.oNNMMHoNMMHo..
..oNMMHoNMMHo..
.onnNMHoNMMHo..
..oZYYXoNMMHo..
..oZYXXonnNMHo.
..ooooooZYYXXo.
.......oZZYXXo.
.......ooooooo.
"""),
        'legs8': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoMHHHo..
..oNMMMoMHHGo..
.oNNMMHoMHHGo..
.oNNMMHoHHHGo..
..oNMMHoHHGGo..
..oNMMHoHHGGo..
..oNMMHoHMHHGo.
..oNMMHoYXXXo..
.onnNMHoXXXWo..
.oZYYXXoooooo..
.oZZYXXo.......
.ooooooo.......
"""),
        'arml_mid': (9, 37, """
......ooo......
.....o443o.....
....o4433o.....
....o4433o.....
....o4432o.....
.....o432o.....
.....o432o.....
.....o432o.....
.....o432o.....
.....okkko.....
.....o432o.....
.....o332o.....
....o4332o.....
....o332o......
.....ooo.......
"""),
        'arml_fwd1': (9, 37, """
......ooo......
.....o443o.....
....o4433o.....
....o4433o.....
....o4432o.....
.....o432o.....
.....o432o.....
.....o432o.....
.....o4332o....
......o432o....
......okkko....
......o432o....
......o4332o...
......o4332o...
.......o322o...
........ooo....
"""),
        'arml_fwd2': (9, 37, """
......ooo......
.....o443o.....
....o4433o.....
....o4433o.....
....o4432o.....
.....o432o.....
.....o432o.....
.....o4332o....
......o432o....
.......okkko...
......o4332o...
.......o4333o..
.......o43332o.
.......o43332o.
.......o33322o.
........o222o..
.........ooo...
"""),
        'arml_back1': (9, 37, """
......ooo......
.....o332o.....
....o3332o.....
....o3332o.....
....o3322o.....
.....o322o.....
.....o322o.....
.....o322o.....
.....okkko.....
.....o322o.....
.....o322o.....
.....o322o.....
......ooo......
"""),
        'arml_back2': (9, 37, """
......ooo......
.....o332o.....
....o3322o.....
....o3322o.....
.....o322o.....
.....o322o.....
.....o222o.....
.....okkko.....
.....o222o.....
.....o222o.....
.....o222o.....
......ooo......
"""),
        'armr_mid': (24, 37, """
......ooo......
.....o332o.....
.....o3322o....
.....o3322o....
......o332o....
......o332o....
......o332o....
......o332o....
.....o332o.....
.....o332o.....
.....o332o.....
.....o332o.....
.....o3332o....
......o22o.....
.......oo......
"""),
        'armr_fwd1': (24, 37, """
......ooo......
.....o332o.....
.....o3322o....
.....o3322o....
......o332o....
......o332o....
......o332o....
.....o332o.....
.....o332o.....
....o332o......
....o332o......
....o332o......
...o3332o......
...o3322o......
....o22o.......
.....oo........
"""),
        'armr_fwd2': (24, 37, """
......ooo......
.....o332o.....
.....o3322o....
.....o3322o....
......o332o....
......o332o....
.....o332o.....
.....o332o.....
....o3332o.....
....o332o......
...o3332o......
..o43332o......
..o43332o......
..o33322o......
...o222o.......
....ooo........
"""),
        'armr_back1': (24, 37, """
......ooo......
.....o322o.....
.....o3222o....
.....o3222o....
......o322o....
......o322o....
......o322o....
......o322o....
......o322o....
......o322o....
......o322o....
......o222o....
.......ooo.....
"""),
        'armr_back2': (24, 37, """
......ooo......
.....o322o.....
.....o3222o....
.....o2222o....
......o222o....
......o222o....
......o222o....
......o222o....
......o222o....
......oo22o....
.......ooo.....
"""),
    },
    'E': {
        'legs1': (14, 48, """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
.....oGHoNMMMMHo.....
.....oGHooNMMMHo.....
....oGHHo.oNMMHo.....
....oGHo...oNMMHo....
...oGHHo...oNMMHo....
...oGHo.....oNMHHo...
..oGHHo.....oNMMHo...
..oGHo.......oNMHo...
..oHHo......onnNMHo..
..oXXWo.....oMHHHXXo.
...oXXWo.....oZZYYXXo
....oooo.....oooooooo
"""),
        'legs2': (14, 48, """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
.....oGHoNMMMMHo.....
.....oGHooNMMMHo.....
....oGHHo.oNMMHo.....
...oGHHo..oNMMHHo....
..oGHHo...oNMMHHo....
..oGHo....oNMMHo.....
..oGHo....oNMMHo.....
..oXXWo...oNMMHo.....
...oXXWo.onnNMHo.....
....oXXo.oMHHHXXo....
.....oo...oZZYYXXo...
..........oooooooo...
"""),
        'legs3': (14, 48, """
......oNMMMMMHHHo....
.....ooNMMMMMHHo.....
......oNMMMMHHo......
....oooNMMMMHHo......
...oGHoNMMMHHo.......
..oGHHoNMMMHo........
.oGHHo.oNMMHo........
.oGHo..oNMMHo........
.oGHo..oNMMHo........
.oXXo..oNMMHo........
.oXXWoonnNMHo........
..oXXooMHHHXXo.......
...oo..oZZYYXXo......
.......oooooooo......
"""),
        'legs4': (14, 48, """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
......oNMMMMHHGo.....
......oNMMMHHoHGo....
.....oNMMHHoo.oHGo...
.....oNMMHo...oHGo...
.....oNMMHo....oHGo..
....oNMMHo.....oHGo..
....oNMHo......oHHGo.
....onMHo.....ooHHGo.
.....oZYXo....oXXXWo.
......oZYXo...oXXXXWo
.......oZYXo..oooooo.
........oooo.........
"""),
        'legs5': (14, 48, """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
.....oNMMMHoHHGo.....
.....oNMMHoHHHGo.....
....oNMMHooHHHGo.....
....oNMHo..oHHGGo....
...oNMHo...oHHGGo....
...oNMHo....oHHGo....
...oNMHo....oHHGo....
..onNMo......oHHGo...
..oZYXo.....oHHHGGo..
..oZYYXo....oGGGGXXo.
...oZYYXo....oXXXXXWo
....ooooo....oooooooo
"""),
        'legs6': (14, 48, """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
.....oNMMMHoHHGo.....
.....oNMMHoHHHGo.....
....oNMMHooHHHGo.....
...oNMMHo.oHHHGo.....
..oNMMHo..oHHGGo.....
..oNMHo...oHHGo......
..onMHo...oHHGo......
..oZYYXo..oHHGo......
...oZYYXooHHHGGo.....
....oZYYooGGGGXXo....
.....ooo..oXXXXXWo...
..........oooooooo...
"""),
        'legs7': (14, 48, """
......oNMMMMMHHHo....
.....ooNMMMMMHHo.....
......oNMMMMHHo......
......oNMMMMHHo......
.....oNMMMMHHo.......
....oNMMMHHHGo.......
...oNMMHHoHHGo.......
..oNMMHoooHHGo.......
.oNMMHo.oHHGo........
.onMMHo.oHHGo........
.oZYYXooHHHGGo.......
..oZYYXoGGGGXXo......
...oooooXXXXXWo......
.......oooooooo......
"""),
        'legs8': (14, 48, """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
......oNMMMMMHHo.....
.....oGHNMMMMHo......
.....oGHooNMMMHo.....
.....oGHo.ooNMMHo....
....oGHo...oNMMHo....
....oGHo....oNMHHo...
....oGHo....oNMMHo...
....oHHHo..onnNMHHo..
.....oXXXo..oZZYYXXo.
......oXXWo.oZZZYYXXo
.......oXXWooooooooo.
........oooo.........
"""),
        'near_mid': (19, 37, """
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
..okkko.
..o432o.
..o4332o
..o4332o
...o322o
....ooo.
"""),
        'near_fwd1': (19, 37, """
.oooo.....
o4433o....
o4433o....
o4432o....
o4432o....
.o432o....
.o4332o...
..o432o...
..o4332o..
...o432o..
...okkko..
...o4332o.
...o4332o.
....o322o.
.....ooo..
"""),
        'near_fwd2': (19, 37, """
.oooo......
o4433o.....
o4433o.....
o4432o.....
oo4432o....
.o4332o....
.o4332o....
..o4332o...
..o4332o...
...okkko...
...o432o...
...o4332o..
...o43332o.
....o3322o.
.....oooo..
"""),
        'near_back1': (16, 37, """
....oooo..
...o3332o.
...o3332o.
...o3322o.
...o3322o.
..o3322o..
..o3322o..
..o322o...
.o3322o...
.o322o....
.okkko....
.o3322o...
.o3322o...
..o22o....
...oo.....
"""),
        'near_back2': (15, 37, """
.....oooo..
....o3332o.
....o3332o.
....o3322o.
....o3322o.
...o3322o..
...o3322o..
..o3322o...
..o3322o...
.okkko.....
.o3322o....
.o3322o....
.o3322o....
..o22o.....
...oo......
"""),
        'far_fwd': (23, 37, """
.oooo.....
o3322o....
o3322o....
o3322o....
o3322o....
.o322o....
.o3222o...
..o322o...
..o3222o..
...o322o..
...o322o..
...o3222o.
...o322oo.
....o22oo.
.....ooo..
"""),
    },
    'N': {
        'legs1': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoMHHHo..
..oNMMMoMHHGo..
..oNMMHoHHHGo..
..oNMMHoHHGGo..
..oNNMHoHHGGo..
..oNMMHoHMHHGo.
..oNMMHoXXXWo..
..oNMMHoXXWWo..
..oNMMHoooooo..
.onnNMHo.......
.oYXXXWo.......
.oZYYXXo.......
.ooooooo.......
"""),
        'legs2': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoMHHHo..
..oNMMMoMHHGo..
.oNNMMHoMHHGo..
.oNNMMHoHHHGo..
..oNMMHoHHGGo..
..oNMMHoHHGGo..
..oNMMHoHMHHGo.
..oNMMHoXXXWo..
.onnNMHoXXXWo..
.oYXXXWoooooo..
.oZYYXXo.......
.ooooooo.......
"""),
        'legs3': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoNMHHo..
..oNMMMoNMMHo..
.oNNMMHoNMMHo..
.oNNMMHoNMMHo..
..oNMMHoNMMHo..
.onnNMHoNMMHo..
..oYXXXoNMMHo..
..oZYXXonnNMHo.
..ooooooYXXXWo.
.......oZYYXXo.
.......ooooooo.
"""),
        'legs4': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoNMHHo..
..oMMMHoNMMHo..
..oMMHHoNNMMHo.
..oMHHGoNNMMHo.
..oMHHGoNMMHo..
.oMMHHGoNMMHo..
..oXXXWoNMMHo..
..oXXXWoNMMHo..
..oooooonnNMHo.
.......oYXXXWo.
.......oZYYXXo.
.......ooooooo.
"""),
        'legs5': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoNMHHo..
..oMMMHoNMHHo..
..oMMHHoNMMHo..
..oMHHGoNMMHo..
..oMHHGoNNMHo..
.oMMHHGoNMMHo..
..oXXXWoNMMHo..
..oXXXWoNMMHo..
..ooooooNMMHo..
.......onnNMHo.
.......oYXXXWo.
.......oZYYXXo.
.......ooooooo.
"""),
        'legs6': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoNMHHo..
..oNMMHoNMHHo..
..oMMHHoNMMHGo.
..oMMHHoNMMHGo.
..oMHHGoNMMHo..
..oMHHGoNMMHo..
.oMMHHGoNMMHo..
..oXXXWoNMMHo..
..oXXXWonnNMHo.
..ooooooYXXXWo.
.......oZYYXXo.
.......ooooooo.
"""),
        'legs7': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoMHHHo..
..oNMMMoNMHHo..
..oNMMHoNNMHGo.
..oNMMHoNMMHGo.
..oNMMHoNMMHo..
..oNMMHonnNMHo.
..oNMMHoXXXWo..
.onnNMHoXXXWo..
.oYXXXWoooooo..
.oZYYXXo.......
.ooooooo.......
"""),
        'legs8': (17, 48, """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoMHHHo..
..oNMMMoMHHGo..
.oNNMMHoHHHGo..
.oNNMMHoHHGGo..
..oNMMHoHHGGo..
..oNMMHoHMHHGo.
..oNMMHoXXXWo..
..oNMMHoXXWWo..
.onnNMHoooooo..
.oYXXXWo.......
.oZYYXXo.......
.ooooooo.......
"""),
        'arml_mid': (9, 37, """
......ooo......
.....o443o.....
....o4433o.....
....o4433o.....
....o4432o.....
.....o432o.....
.....o432o.....
.....o432o.....
.....o432o.....
.....o432o.....
.....o432o.....
.....o332o.....
....o4332o.....
....o332o......
.....ooo.......
"""),
        'armr_mid': (24, 37, """
......ooo......
.....o332o.....
.....o3322o....
.....o3322o....
......o332o....
......o332o....
......o332o....
......o332o....
.....o332o.....
.....okkko.....
.....o332o.....
.....o332o.....
.....o3332o....
......o22o.....
.......oo......
"""),
        'arml_back1': (9, 37, """
......ooo......
.....o332o.....
....o3332o.....
....o3332o.....
....o3322o.....
.....o322o.....
.....o322o.....
.....o322o.....
.....o432o.....
.....o322o.....
.....o322o.....
.....o322o.....
......ooo......
"""),
        'armr_back1': (24, 37, """
......ooo......
.....o322o.....
.....o3222o....
.....o3222o....
......o322o....
......o322o....
......o322o....
......o322o....
......okkko....
......o322o....
......o322o....
......o222o....
.......ooo.....
"""),
        'arml_back2': (9, 37, """
......ooo......
.....o332o.....
....o3322o.....
....o3322o.....
.....o322o.....
.....o322o.....
.....o222o.....
.....o432o.....
.....o222o.....
.....o222o.....
.....o222o.....
......ooo......
"""),
        'armr_back2': (24, 37, """
......ooo......
.....o322o.....
.....o3222o....
.....o2222o....
......o222o....
......o222o....
......o222o....
......okkko....
......o222o....
......oo22o....
.......ooo.....
"""),
    },
    'W': {
        'legs1': (15, 48, """
....oNMMMMMHHHo......
.....oNMMMMMHHo......
.....oNMMMMHoGHo.....
.....oNMMMHooGHo.....
.....oNMMHo.oGHHo....
....oNMMHo...oGHo....
....oNMMHo...oGHHo...
...oNMHHo.....oGHo...
...oNMMHo.....oGHHo..
...oNMHo.......oGHo..
..onnNMHo......oHHo..
.oMHHHXXo.....oXXWo..
oZZYYXXo.....oXXWo...
oooooooo.....oooo....
"""),
        'legs2': (15, 48, """
....oNMMMMMHHHo......
.....oNMMMMMHHo......
.....oNMMMMHoGHo.....
.....oNMMMHooGHo.....
.....oNMMHo.oGHHo....
....oNMMHHo..oGHHo...
....oNMMHHo...oGHHo..
.....oNMMHo....oGHo..
.....oNMMHo....oGHo..
.....oNMMHo...oXXWo..
.....onnNMHo.oXXWo...
....oMHHHXXo.oXXo....
...oZZYYXXo...oo.....
...oooooooo..........
"""),
        'legs3': (15, 48, """
....oNMMMMMHHHo......
.....oNMMMMMHHoo.....
......oNMMMMHHo......
......oNMMMMHHooo....
.......oNMMMHHoGHo...
........oNMMMHoGHHo..
........oNMMHo.oGHHo.
........oNMMHo..oGHo.
........oNMMHo..oGHo.
........oNMMHo..oXXo.
........onnNMHooXXWo.
.......oMHHHXXooXXo..
......oZZYYXXo..oo...
......oooooooo.......
"""),
        'legs4': (15, 48, """
....oNMMMMMHHHo......
.....oNMMMMMHHo......
.....oNMMMMHHGo......
....oHGoNMMMHHo......
...oHGo.ooNMMHHo.....
...oHGo...oNMMHo.....
..oHGo....oNMMHo.....
..oHGo.....oNMMHo....
.oHHGo......oNMHo....
.oHHGoo.....onMHo....
.oXXXWo....oZYXo.....
oXXXXWo...oZYXo......
.oooooo..oZYXo.......
.........oooo........
"""),
        'legs5': (15, 48, """
....oNMMMMMHHHo......
.....oNMMMMMHHo......
.....oHHGoNMMMHo.....
.....oHHHGoNMMHo.....
.....oHHHGooNMMHo....
....oHHGGo..oNMHo....
....oHHGGo...oNMHo...
....oHHGo....oNMHo...
....oHHGo....oNMHo...
...oHHGo......onNMo..
..oHHHGGo.....oZYXo..
.oGGGGXXo....oZYYXo..
oXXXXXWo....oZYYXo...
oooooooo....ooooo....
"""),
        'legs6': (15, 48, """
....oNMMMMMHHHo......
.....oNMMMMMHHo......
.....oHHGoNMMMHo.....
.....oHHHGoNMMHo.....
.....oHHHGooNMMHo....
.....oHHHGo.oNMMHo...
.....oHHGGo..oNMMHo..
......oHHGo...oNMHo..
......oHHGo...onMHo..
......oHHGo..oZYYXo..
.....oHHHGGooZYYXo...
....oGGGGXXooZYYo....
...oXXXXXWo..ooo.....
...oooooooo..........
"""),
        'legs7': (15, 48, """
....oNMMMMMHHHo......
.....oNMMMMMHHoo.....
......oNMMMMHHo......
......oNMMMMHHo......
.......oNMMMMHHo.....
.......oNMMMHHHGo....
.......oHHGoNMMHHo...
.......oHHGoooNMMHo..
........oHHGo.oNMMHo.
........oHHGo.onMMHo.
.......oHHHGGooZYYXo.
......oGGGGXXoZYYXo..
......oXXXXXWooooo...
......oooooooo.......
"""),
        'legs8': (15, 48, """
....oNMMMMMHHHo......
.....oNMMMMMHHo......
.....oNMMMMMHHo......
......oGHNMMMMHo.....
.....oNMMMHooGHo.....
....oNMMHoo.oGHo.....
....oNMMHo...oGHo....
...oNMHHo....oGHo....
...oNMMHo....oGHo....
..onnNMHHo..oHHHo....
.oZZYYXXo..oXXXo.....
oZZZYYXXo.oXXWo......
.oooooooooXXWo.......
.........oooo........
"""),
        'near_mid': (23, 37, """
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
        'near_fwd1': (21, 37, """
.....oooo.
....o4433o
....o4433o
....o4432o
....o4432o
....o432o.
...o4332o.
...o432o..
..o4332o..
..o432o...
..o432o...
.o4332o...
.o4332o...
.o322o....
..ooo.....
"""),
        'near_fwd2': (20, 37, """
......oooo.
.....o4433o
.....o4433o
.....o4432o
....o4432oo
....o4332o.
....o4332o.
...o4332o..
...o4332o..
...o432o...
...o432o...
..o4332o...
.o43332o...
.o3322o....
..oooo.....
"""),
        'near_back1': (24, 37, """
..oooo....
.o3332o...
.o3332o...
.o3322o...
.o3322o...
..o3322o..
..o3322o..
...o322o..
...o3322o.
....o322o.
....o432o.
...o3322o.
...o3322o.
....o22o..
.....oo...
"""),
        'near_back2': (24, 37, """
..oooo.....
.o3332o....
.o3332o....
.o3322o....
.o3322o....
..o3322o...
..o3322o...
...o3322o..
...o3322o..
.....o432o.
....o3322o.
....o3322o.
....o3322o.
.....o22o..
......oo...
"""),
        'far_fwd': (17, 37, """
.....oooo.
....o3322o
....o3322o
....o3322o
....o3322o
....o322o.
...o3222o.
...o322o..
..o3222o..
..o322o...
..okkko...
.o3222o...
.oo322o...
.oo22o....
..ooo.....
"""),
    },
}
WALK['mae'] = {
    'S': [
        [('back', 0, 0, 36, 38), ('back', 0, 0, 39, 42), ('back', -1, 0, 43, 46), ('back', -1, 0, 47, 55), ('legs1', 0, 0, 48, 52), ('legs1', 0, 0, 53, 63), ('torso', 0, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 0, 0, 47, 48), ('armr_fwd2', 0, 0), ('arml_back2', 0, 0), ('head', 0, 0)],
        [('back', 1, 1, 36, 38), ('back', 0, 1, 39, 42), ('back', 0, 1, 43, 46), ('back', 0, 1, 47, 55), ('legs2', -1, 0, 48, 52), ('legs2', 0, 0, 53, 63), ('torso', 1, 1, 37, 42), ('torso', 0, 1, 43, 46), ('torso', -1, 1, 47, 48), ('armr_fwd1', 1, 1), ('arml_back1', 1, 1), ('head', 1, 1)],
        [('back', 1, 0, 36, 38), ('back', 1, 0, 39, 42), ('back', 0, 0, 43, 46), ('back', 0, 0, 47, 55), ('legs3', -1, 0, 48, 52), ('legs3', 0, 0, 53, 63), ('torso', 1, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', -1, 0, 47, 48), ('armr_mid', 1, 0), ('arml_mid', 1, 0), ('head', 1, 0)],
        [('back', 0, -1, 36, 38), ('back', 1, -1, 39, 42), ('back', 1, -1, 43, 46), ('back', 1, -1, 47, 55), ('legs4', 0, 0, 48, 52), ('legs4', 0, 0, 53, 63), ('torso', 0, -1, 37, 42), ('torso', 0, -1, 43, 46), ('torso', 0, -1, 47, 48), ('armr_back1', 0, -1), ('arml_fwd1', 0, -1), ('head', 0, -1)],
        [('back', 0, 0, 36, 38), ('back', 0, 0, 39, 42), ('back', 1, 0, 43, 46), ('back', 1, 0, 47, 55), ('legs5', 0, 0, 48, 52), ('legs5', 0, 0, 53, 63), ('torso', 0, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 0, 0, 47, 48), ('armr_back2', 0, 0), ('arml_fwd2', 0, 0), ('head', 0, 0)],
        [('back', -1, 1, 36, 38), ('back', 0, 1, 39, 42), ('back', 0, 1, 43, 46), ('back', 0, 1, 47, 55), ('legs6', 1, 0, 48, 52), ('legs6', 0, 0, 53, 63), ('torso', -1, 1, 37, 42), ('torso', 0, 1, 43, 46), ('torso', 1, 1, 47, 48), ('armr_back1', -1, 1), ('arml_fwd1', -1, 1), ('head', -1, 1)],
        [('back', -1, 0, 36, 38), ('back', -1, 0, 39, 42), ('back', 0, 0, 43, 46), ('back', 0, 0, 47, 55), ('legs7', 1, 0, 48, 52), ('legs7', 0, 0, 53, 63), ('torso', -1, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 1, 0, 47, 48), ('armr_mid', -1, 0), ('arml_mid', -1, 0), ('head', -1, 0)],
        [('back', 0, -1, 36, 38), ('back', -1, -1, 39, 42), ('back', -1, -1, 43, 46), ('back', -1, -1, 47, 55), ('legs8', 0, 0, 48, 52), ('legs8', 0, 0, 53, 63), ('torso', 0, -1, 37, 42), ('torso', 0, -1, 43, 46), ('torso', 0, -1, 47, 48), ('armr_fwd1', 0, -1), ('arml_back1', 0, -1), ('head', 0, -1)],
    ],
    'E': [
        [('far_fwd', 1, 0), ('legs1', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 37, 42), ('tail', 0, 0, 43, 47), ('tail', -1, 0, 48, 55), ('near_back2', 0, 0)],
        [('far_fwd', 0, 1), ('legs2', 0, 0), ('torso', 0, 1), ('head', 0, 1), ('tail', 0, 1, 37, 42), ('tail', -1, 1, 43, 47), ('tail', -1, 1, 48, 55), ('near_back1', 0, 1)],
        [('legs3', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 37, 42), ('tail', -1, 0, 43, 47), ('tail', -2, 0, 48, 55), ('near_mid', 0, 0)],
        [('legs4', 0, 0), ('torso', 0, -1), ('head', 0, -1), ('tail', 0, -1, 37, 42), ('tail', 0, -1, 43, 47), ('tail', -1, -1, 48, 55), ('near_fwd1', 0, -1)],
        [('legs5', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 37, 42), ('tail', 0, 0, 43, 47), ('tail', -1, 0, 48, 55), ('near_fwd2', 0, 0)],
        [('legs6', 0, 0), ('torso', 0, 1), ('head', 0, 1), ('tail', 0, 1, 37, 42), ('tail', -1, 1, 43, 47), ('tail', -1, 1, 48, 55), ('near_fwd1', 0, 1)],
        [('legs7', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 37, 42), ('tail', -1, 0, 43, 47), ('tail', -2, 0, 48, 55), ('near_mid', 0, 0)],
        [('far_fwd', 0, -1), ('legs8', 0, 0), ('torso', 0, -1), ('head', 0, -1), ('tail', 0, -1, 37, 42), ('tail', 0, -1, 43, 47), ('tail', -1, -1, 48, 55), ('near_back1', 0, -1)],
    ],
    'N': [
        [('arml_back2', -1, 0), ('armr_mid', 2, 1), ('legs1', 0, 0, 48, 52), ('legs1', 0, 0, 53, 63), ('torso', 0, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 0, 0, 47, 48), ('head', 0, 0), ('tail', 0, 0, 37, 38), ('tail', 0, 0, 39, 42), ('tail', 1, 0, 43, 46), ('tail', 1, 0, 47, 55)],
        [('arml_back1', -1, 1), ('armr_mid', 2, 2), ('legs2', 1, 0, 48, 52), ('legs2', 0, 0, 53, 63), ('torso', -1, 1, 37, 42), ('torso', 0, 1, 43, 46), ('torso', 1, 1, 47, 48), ('head', -1, 1), ('tail', -1, 1, 37, 38), ('tail', 0, 1, 39, 42), ('tail', 0, 1, 43, 46), ('tail', 0, 1, 47, 55)],
        [('arml_mid', 0, 0), ('armr_mid', 2, 0), ('legs3', 1, 0, 48, 52), ('legs3', 0, 0, 53, 63), ('torso', -1, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 1, 0, 47, 48), ('head', -1, 0), ('tail', -1, 0, 37, 38), ('tail', -1, 0, 39, 42), ('tail', 0, 0, 43, 46), ('tail', 0, 0, 47, 55)],
        [('arml_mid', 0, 0), ('armr_back1', 1, -1), ('legs4', 0, 0, 48, 52), ('legs4', 0, 0, 53, 63), ('torso', 0, -1, 37, 42), ('torso', 0, -1, 43, 46), ('torso', 0, -1, 47, 48), ('head', 0, -1), ('tail', 0, -1, 37, 38), ('tail', -1, -1, 39, 42), ('tail', -1, -1, 43, 46), ('tail', -1, -1, 47, 55)],
        [('arml_mid', 0, 1), ('armr_back2', 1, 0), ('legs5', 0, 0, 48, 52), ('legs5', 0, 0, 53, 63), ('torso', 0, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 0, 0, 47, 48), ('head', 0, 0), ('tail', 0, 0, 37, 38), ('tail', 0, 0, 39, 42), ('tail', -1, 0, 43, 46), ('tail', -1, 0, 47, 55)],
        [('arml_mid', 0, 2), ('armr_back1', 1, 1), ('legs6', -1, 0, 48, 52), ('legs6', 0, 0, 53, 63), ('torso', 1, 1, 37, 42), ('torso', 0, 1, 43, 46), ('torso', -1, 1, 47, 48), ('head', 1, 1), ('tail', 1, 1, 37, 38), ('tail', 0, 1, 39, 42), ('tail', 0, 1, 43, 46), ('tail', 0, 1, 47, 55)],
        [('arml_mid', 0, 0), ('armr_mid', 2, 0), ('legs7', -1, 0, 48, 52), ('legs7', 0, 0, 53, 63), ('torso', 1, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', -1, 0, 47, 48), ('head', 1, 0), ('tail', 1, 0, 37, 38), ('tail', 1, 0, 39, 42), ('tail', 0, 0, 43, 46), ('tail', 0, 0, 47, 55)],
        [('arml_back1', -1, -1), ('armr_mid', 2, 0), ('legs8', 0, 0, 48, 52), ('legs8', 0, 0, 53, 63), ('torso', 0, -1, 37, 42), ('torso', 0, -1, 43, 46), ('torso', 0, -1, 47, 48), ('head', 0, -1), ('tail', 0, -1, 37, 38), ('tail', 1, -1, 39, 42), ('tail', 1, -1, 43, 46), ('tail', 1, -1, 47, 55)],
    ],
    'W': [
        [('far_fwd', -1, 0), ('legs1', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 37, 42), ('tail', 0, 0, 43, 47), ('tail', 1, 0, 48, 55), ('near_back2', 0, 0)],
        [('far_fwd', 0, 1), ('legs2', 0, 0), ('torso', 0, 1), ('head', 0, 1), ('tail', 0, 1, 37, 42), ('tail', 1, 1, 43, 47), ('tail', 1, 1, 48, 55), ('near_back1', 0, 1)],
        [('legs3', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 37, 42), ('tail', 1, 0, 43, 47), ('tail', 2, 0, 48, 55), ('near_mid', 0, 0)],
        [('legs4', 0, 0), ('torso', 0, -1), ('head', 0, -1), ('tail', 0, -1, 37, 42), ('tail', 0, -1, 43, 47), ('tail', 1, -1, 48, 55), ('near_fwd1', 0, -1)],
        [('legs5', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 37, 42), ('tail', 0, 0, 43, 47), ('tail', 1, 0, 48, 55), ('near_fwd2', 0, 0)],
        [('legs6', 0, 0), ('torso', 0, 1), ('head', 0, 1), ('tail', 0, 1, 37, 42), ('tail', 1, 1, 43, 47), ('tail', 1, 1, 48, 55), ('near_fwd1', 0, 1)],
        [('legs7', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 37, 42), ('tail', 1, 0, 43, 47), ('tail', 2, 0, 48, 55), ('near_mid', 0, 0)],
        [('far_fwd', 0, -1), ('legs8', 0, 0), ('torso', 0, -1), ('head', 0, -1), ('tail', 0, -1, 37, 42), ('tail', 0, -1, 43, 47), ('tail', 1, -1, 48, 55), ('near_back1', 0, -1)],
    ],
}

# ======================================================================================================================
# AGNES (id agnes, about 80): small and stooped, white hair in a high bun, glasses, a purple dress with a pale collar and
# cuffs, dark shoes. Who she is at 1x: the bun, the head sunk between the shoulders, the hands folded in front.
#   height    her head is the player's own size, but it sits 8 rows lower (the crown without the bun on y24, the player's on y16);
#             with the bun she stands 45 rows, her body 18 rows under the chin where the player's has 26
#   stoop     in every facing: facing S the chin's line lies over the collar and the shoulders rise beside the jaw, no neck; side
#             on ONE curve runs from the nape over the shoulders to the hem and the face hangs forward of the toes; from behind
#             the rounded back stands in front of the nape and the ears' foot, so the head is half sunk behind it, and
#             the bun sits low on the back of the bowed head (she stands 43 rows there, 45 in the other facings)
#   head      the hair swept up to the bun from every side, a lavender ribbon round its foot, the ears bare; grey brows, lifted
#             at the inner ends, a lash arch over a small blue eye, the lips thin. No single brown or red px on the skin
#   glasses   thin round rims in slate, not Caitlyn's square black ones
#   dress     three layers a value apart: a pale round collar, a lavender wool shawl (the light middle value between the white
#             hair and the dress; from behind its point lies on the skirt), and today's plum dress to the ankle, lit on the
#             left sleeve and skirt, darkest under the arms and in the folds. The hands folded, pale cuffs
# ======================================================================================================================
_SA = {'1': SKIN_PEACH[1], '2': '#d58c74', '3': '#f3c4a2', '4': '#fde0bd'}          # the player's, a little paler and cooler
RAMPS['agnes'] = {
    'skin': dict(_SA, b=mix(_SA['3'], T('cloth', 'red', 4), 0.30), p=mix(_SA['2'], T('cloth', 'red', 2), 0.55)),
    'eye': {'w': T('glass', 'glass', 3), 'g': T('cloth', 'white', 5), 'i': '#33507e', 'j': '#7fa6cc'},          # blue
    'hair': {'A': '#3d3846', 'B': '#76728a', 'C': '#a5a3b5', 'D': '#cfccd2', 'E': '#eeeae4', 'F': '#fffdf6',    # white, cool shades
             'V': '#694b52', 'e': '#a8a0ab'},
    'glasses': {'k': '#35384a'},
    'dress': {'l': '#271a3d', 'm': '#422d5a', 'n': '#5d4178', 'q': '#7f5f9b', 'h': '#9b7db6'},
    'shawl': {'a': '#40364f', 'c': '#6b5f85', 'd': '#9082a8', 'f': '#b9accb'},
    'collar': {'x': '#b7b0c4', 'y': '#f4ede0'},
    'shoes': {'W': '#1f1a26', 'X': '#332c3a', 'Y': '#4e4452', 'Z': '#7d7078'},
}
LOOKS['agnes'] = {
    'funeral': {'dress': {'l': '#141218', 'm': '#25222c', 'n': '#35313c', 'q': '#565160', 'h': '#726c7e'},        # black, the collar greyer
                'shawl': {'a': '#17151b', 'c': '#37333f', 'd': '#504b5a', 'f': '#7d7788'},                 # charcoal wool
                'collar': {'x': '#8f8a9c', 'y': '#cfc9cc'}},
}
PARTS['agnes'] = {
    'S': [
        ('neck', 15, 42, """
oo...............oo
.oo1111111111111oo.
..oo11111111111oo..
"""),
        ('skirt', 12, 53, """
..oqhqnmlnnlllnnmqnmmlo..
.oqhhqnmlnnnlnnnmlqnnmlo.
oqqhqnnmlnnnmnnnmlqqnnmlo
oqqhqqnmlqnnmnnnmlqqnnmlo
oqqqqqnmmqqnnnnnmmqqnnmlo
.oooooZYXXoooooYXXWooooo.
.....oZYXXo...oYXXWo.....
.....oZYXXo...oYXXWo.....
.....oooooo...oooooo.....
"""),
        ('body', 11, 38, """
..oo...................oo..
.oddc.................dcao.
.ofddc................dcao.
offddcc..............ddccao
offdddcaa..........aaddccao
offdddcyoooooooooooxdddccao
offdddcyyyyyxlxyyyyxdddccao
offdddfcyyyxnlnxyyyxcddccao
offddcdfcxxnnlnnxxcfddcccao
offddccddfcannnnnacdfdcccao
offddcccddfcannnacdfddcccao
oqfdcaacddffcaacdffdcaacmmo
oqqqnncanyy43332xxnacnnmmlo
.onqqnnnnyx43232xxnnnnmmlo.
..ollmmmmlo3212olmmmmmllo..
"""),
        ('head', 12, 17, """
..........ooooo..........
........ooEFFEDoo........
.......oEFFECEDDCo.......
.......oEFEDCEEDCo.......
.......oEEDCEEDDBo.......
.......oDDCCDDDCBo.......
.....ooocffdddccaooo.....
...ooDEFEEDDCDDEEDDCoo...
..oDEFFEEDDDCDDEEEDDDCo..
.oDEFFEEDDDCDDDEEEDDDCCo.
.oEFFEEDDDCCBCCDDEEDDCCo.
oDEFEDCCB2222222BCCDEDCBo
oDEEDCB23444433332BCDDCBo
oDEDCB23ee44433ee32BCDCBo
oDEDCBee344433333eeBCDCBo
oDDCB3kkkk33433kkkk2BCDBo
o33CBk3333k343k3333kBC22o
o32CBk3VV3kkkkk3VV3kBC12o
o321Bkwgiwk343kwgiwkB112o
o4321k3jj3k343k3jj3k112o.
.oo233kkkk33423kkkk221o..
...o3bbb333333333bbb2o...
...o33bb3p33333p3bb32o...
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
        ('skirt', 11, 53, """
oaqqhqnmqnnnmnnnmmlo...
oqqhhqnmqqnnmnnnnmmlo..
oqqhqqnmmqqnnmnnnnmmlo.
oqqhqqnmmqqnnmnnnnmmmlo
oqqqqqnnmqqqnnnnnnnmmlo
.ooooooWXoooZYXXoooooo.
......oWXXXoZYXXXo.....
......oWXXXoZZYYXXo....
......ooooooooooooo....
"""),
        ('body', 11, 38, """
.....ooo...............
....offd...............
...offfdyyx............
..offfdddyyyx..........
.offfdddddyyyyyx.......
.offdddddddcyyyyyxxo...
offfddddddddcxyyyxdo...
offdcdddddddddcxxfddo..
offddccdddddddccdaaao..
offdddcccddddcaaannmo..
offdddddcccaaanqnnnmo..
offdddddcaaqqnnnnnmooo.
ofddddcaanqqqnnnnyx432o
ofddcaalnnqqnnnmmyx321o
ofcaalllmnnnmllllloooo.
"""),
        ('head', 12, 17, """
.......ooooo.............
.....ooEFFEDoo...........
....oEFFECEDDCo..........
....oEFEDCEEDCo..........
....oEEDCEEDDBo..........
....oDDCCDDDCBo..........
....oocffdddcaooooo......
...ooDEDCCDEEEDDDCoo.....
..oDEEDDCDEFFEEDDDDCo....
.oDEEDDCDEFFEEEDDDDCCo...
.oEEDDCDDEFFEEDDDCCB2o...
oDEEDCDDEEFEEDDCCB234o...
oDEDDCDDEEEEDDCB23344o...
oDEDCCDDEEEDDCB233444o...
oDDDCCDEEEDDCB2333eee4o..
oDDCCDDEEDDCB2333kkk34o..
.oDCCDDEDCB34333k333k4o..
.oCCDDDDCB3423kkk3VVk4o..
..oCDDDCCB342333kwgik34o.
...oCDDCBA322333k3jjk332o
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
        ('head', 12, 19, """
.........ooooooo.........
.......ooEFFEDDCoo.......
......oEFFEDCDEDDCo......
......oEFEDCDEFEDCo......
.....ooEEDCDEFEDCBoo.....
...ooDoDEDCDEDDCBoDCoo...
..oDEDocffdddccaoDDDCCo..
.oDEFEoooooooooooDEDDCCo.
.oEFFEDCBBBCCCBBBCDEEDCo.
oDEFFEDCDDEEEDDCCDDEEEDCo
oDEFEDCCDDEFEDDDCCDDEEDCo
oDEEDCCDDDEFEDDDDCCDDEDBo
oDEDDCCDDDEEEDDDDCCDDDDBo
oDDDCCDDDDEEDDDDDDCCDDCBo
o33DCCDDDDDEDDDDDDCCCD22o
o32DCCCDDDDDDDDDDCCCCC12o
o212CBCCCDDDDDDCCCBBC112o
.o22CBBCCCCDDCCCCBBBC11o.
..oo2BBBBBCCCCCBBBBB1oo..
....ooBBBBBBBBBBBBBoo....
"""),
        ('skirt', 12, 53, """
..oqhqnmqnnmnnnmnnqnmlo..
.oqhhqnmqnnmnnnnmnqqnmlo.
oqqhqnnmqqnnmnnnmnnqqnmlo
oqqhqqnmqqnnmnnnmmnqqnmlo
oqqqqqnmqqqnnnnnmmnqqnmlo
.oooooYXXXoooooXXXWooooo.
.....oYXXXo...oXXXWo.....
.....oYXXXo...oXXXWo.....
.....oooooo...oooooo.....
"""),
        ('body', 11, 35, """
.........ooooooooo.........
......ooofffdddddcooo......
....ooffffdddddddddccoo....
..ooffffdddddddddddddccoo..
.offfffdddddddddddddddccao.
offfffdddddddddddddddddccao
offfdddddddddddddddddddccao
offcdddddddddddddddddddccao
offdccdddddddddddddddccdcao
offdddccdddddddddddccddccao
.offddddccdddddddccddddcao.
.oafddddddccdddccddddddcao.
..oaafddddddcccddddddcaao..
..oqmafdddddddddddddcanmo..
..oqnlaafdddddddddcaanmlo..
..oqnmlnafdddddddcannmmlo..
...onmlnnaafdddcaannmllo...
...olllnnnnafdcannnmlllo...
............aca............
.............a.............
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
...oqhqnmqnnnmnnnmmnmao
..oqhhqnmqqnnmnnnnmnmlo
.oqhhqnmmqqnnmnnnnmnmlo
oqqhhqnmmqqnnmnnnnmmnlo
oqqqqqnnmqqqnnnnnnmmnlo
.ooooooZYYXoooXWoooooo.
....oZYYXXoXXXWo.......
....oZZYYXXoXXXWo......
....ooooooooooooo......
"""),
        ('body', 16, 38, """
...............ooo.....
...............dcao....
............yyxddcao...
..........yyyxddddcao..
.......yyyyyxddddddcao.
...oyyyyyyxcddddddccao.
...ofxyyyxcdddddddddcao
..offdxxcfddddddddcdcao
..oaaafccdddddddccdccao
..oqnnaaafddddcccddccao
..oqqnnnmaaafccddddccao
.oooqnqqnnnnaafddddccao
o443yxnqqnnnnmaafdddcao
o332yxnqqnnnnmmlaafdcao
.oooolllllmnnnmlllaacao
"""),
        ('head', 13, 17, """
.............ooooo.......
...........ooEFFEDoo.....
..........oEFFEDCDDCo....
..........oEFEDCDDCCo....
..........oEEDDCDDCBo....
..........oDDCDDCDCBo....
......ooooocffdddcaoo....
.....ooDEFFEDDDCCDCDoo...
....oDEFFFEEDDDCDDDDCCo..
...oDEFFFEEDDDDCDDDDDCCo.
...o3BDEFFEEDDDDCDDDDCCo.
...o443BCDEEEEDDDCDDDDCBo
...o44433BCDEEEDDDCDDDCBo
...o444333BCDEEDDDDCDDCBo
..o4eee4333BCDEEDDCCDDCBo
..o43kkk3333BCDEDDDCCDCBo
..o4k333k33343BCDDDCCDCo.
..o4kVV3kkk3243BCDDDCCBo.
.o44kigwk3333243BCDDCBo..
o434kjj3k3333222ABCDCo...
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
        'body_b': (11, 39, """
..oo...................oo..
.oddc.................dcao.
.ofddc................dcao.
offddcc..............ddccao
offdddcaa..........aaddccao
offdddcyoooooooooooxdddccao
offdddcyyyyyxlxyyyyxdddccao
offdddfcyyyxnlnxyyyxcddccao
offddcdfcxxnnlnnxxcfddcccao
offddcccddfcannnacdfddcccao
oqfdcaacddffcaacdffdcaacmmo
oqqqnncanyy43332xxnacnnmmlo
.onqqnnnnyx43232xxnnnnmmlo.
..ollmmmmlo3212olmmmmmllo..
"""),
        'body_c': (11, 39, """
..oo...................oo..
.oddc.................dcao.
.ofddc................dcao.
offddcc..............ddccao
offdddcaa..........aaddccao
offdddcyoooooooooooxdddccao
offdddcyyyyyxlxyyyyxdddccao
offdddfcyyyxnlnxyyyxcddccao
offddcdfcxxnnlnnxxcfddcccao
offddccddfcannnnnacdfdcccao
offddcccddfcannnacdfddcccao
oqfdcaacddffcaacdffdcaacmmo
oqqqnncanyy43332xxnacnnmmlo
.onqqnnnnyx43232xxnnnnmmlo.
..ollmmmmlo3212olmmmmmllo..
"""),
        'blink': (18, 34, """
3333.....3333
VVVV.....VVVV
3333.....3333
"""),
    },
    'E': {
        'body_b': (11, 39, """
.....ooo...............
....offd...............
...offfdyyx............
..offfdddyyyx..........
.offfdddddyyyyyx.......
.offdddddddcyyyyyxxo...
offfddddddddcxyyyxdo...
offdcdddddddddcxxfddo..
offddccdddddddccdaaao..
offdddddcccaaanqnnnmo..
offdddddcaaqqnnnnnmooo.
ofddddcaanqqqnnnnyx432o
ofddcaalnnqqnnnmmyx321o
ofcaalllmnnnmllllloooo.
"""),
        'body_c': (11, 39, """
.....ooo...............
....offd...............
...offfdyyx............
..offfdddyyyx..........
.offfdddddyyyyyx.......
.offdddddddcyyyyyxxo...
offfddddddddcxyyyxdo...
offdcdddddddddcxxfddo..
offddccdddddddccdaaao..
offdddcccddddcaaannmo..
offdddddcccaaanqnnnmo..
offdddddcaaqqnnnnnmooo.
ofddddcaanqqqnnnnyx432o
ofddcaalnnqqnnnmmyx321o
ofcaalllmnnnmllllloooo.
"""),
        'blink': (28, 34, """
333
VVV
333
"""),
    },
    'N': {
        'body_b': (11, 36, """
.........ooooooooo.........
......ooofffdddddcooo......
....ooffffdddddddddccoo....
..ooffffdddddddddddddccoo..
.offfffdddddddddddddddccao.
offfffdddddddddddddddddccao
offfdddddddddddddddddddccao
offcdddddddddddddddddddccao
offdccdddddddddddddddccdcao
offdddccdddddddddddccddccao
.offddddccdddddddccddddcao.
.oafddddddccdddccddddddcao.
..oqmafdddddddddddddcanmo..
..oqnlaafdddddddddcaanmlo..
..oqnmlnafdddddddcannmmlo..
...onmlnnaafdddcaannmllo...
...olllnnnnafdcannnmlllo...
............aca............
.............a.............
"""),
        'body_c': (11, 36, """
.........ooooooooo.........
......ooofffdddddcooo......
....ooffffdddddddddccoo....
..ooffffdddddddddddddccoo..
.offfffdddddddddddddddccao.
offfffdddddddddddddddddccao
offfdddddddddddddddddddccao
offcdddddddddddddddddddccao
offdccdddddddddddddddccdcao
offdddccdddddddddddccddccao
.offddddccdddddddccddddcao.
.oafddddddccdddccddddddcao.
..oaafddddddcccddddddcaao..
..oqmafdddddddddddddcanmo..
..oqnlaafdddddddddcaanmlo..
..oqnmlnafdddddddcannmmlo..
...onmlnnaafdddcaannmllo...
...olllnnnnafdcannnmlllo...
............aca............
.............a.............
"""),
    },
    'W': {
        'body_b': (16, 39, """
...............ooo.....
...............dcao....
............yyxddcao...
..........yyyxddddcao..
.......yyyyyxddddddcao.
...oyyyyyyxcddddddccao.
...ofxyyyxcdddddddddcao
..offdxxcfddddddddcdcao
..oaaafccdddddddccdccao
..oqqnnnmaaafccddddccao
.oooqnqqnnnnaafddddccao
o443yxnqqnnnnmaafdddcao
o332yxnqqnnnnmmlaafdcao
.oooolllllmnnnmlllaacao
"""),
        'body_c': (16, 39, """
...............ooo.....
...............dcao....
............yyxddcao...
..........yyyxddddcao..
.......yyyyyxddddddcao.
...oyyyyyyxcddddddccao.
...ofxyyyxcdddddddddcao
..offdxxcfddddddddcdcao
..oaaafccdddddddccdccao
..oqnnaaafddddcccddccao
..oqqnnnmaaafccddddccao
.oooqnqqnnnnaafddddccao
o443yxnqqnnnnmaafdddcao
o332yxnqqnnnnmmlaafdcao
.oooolllllmnnnmlllaacao
"""),
        'blink': (19, 34, """
333
VVV
333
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
# the walk: slow short steps, 8 frames a second. The hands stay folded, the body dips on each step and the head settles a frame
# after it (the nod), the shoulders lean over the planted foot and the hem follows a frame late. Side on a planted shoe goes
# back 3 px a frame and the hem is pushed out by the knee; the swinging shoe trails behind it as they pass
STEPS['agnes'] = {
    'S': {
        'skirt_rest': (12, 53, """
..oqhqnmlnnlllnnmqnmmlo..
.oqhhqnmlnnnlnnnmlqnnmlo.
oqqhqnnmlnnnmnnnmlqqnnmlo
oqqhqqnmlqnnmnnnmlqqnnmlo
oqqqqqnmmqqnnnnnmmqqnnmlo
.ooooooooooooooooooooooo.
"""),
        'skirt_l': (12, 53, """
..oqhhqnmlnlllnnmnmmmlo..
.oqhhhqnmlnnlnnnmlnnmmlo.
oqqhhhqnmlnnmnnnmlnnmmmlo
oqqhhhqnmlnnmnnnmlnnmmmlo
oqqqqqqnmmnnnnnnmmnnmmmlo
.ooooooooooooooooooooooo.
"""),
        'skirt_r': (12, 53, """
..oqnnmlnnlllnnmqhqnmlo..
.oqqnnmlnnnlnnnmqhhqnmlo.
oqqnnnmlnnnmnnnmqhhqnnmlo
oqqnnnmlnnnmnnnmqhhqnnmlo
oqqqnnnmmnnnnnnmqqqqqnmlo
.ooooooooooooooooooooooo.
"""),
        'shoer_fwd': (17, 58, """
oZYXXo
oZYXXo
oZYXXo
oZZYXo
oooooo
"""),
        'shoer_flat': (17, 58, """
oZYXXo
oZYXXo
oZZYXo
oooooo
"""),
        'shoer_reach': (17, 58, """
oZYXXo
oZYXXo
oZZYXo
oooooo
"""),
        'shoer_pass': (17, 58, """
oYXXWo
oYXXWo
oooooo
"""),
        'shoer_off': (17, 58, """
oXXWWo
oXWWWo
oooooo
"""),
        'shoel_fwd': (26, 58, """
oZYXXo
oZYXXo
oZYXXo
oZZYXo
oooooo
"""),
        'shoel_flat': (26, 58, """
oZYXXo
oZYXXo
oZZYXo
oooooo
"""),
        'shoel_reach': (26, 58, """
oZYXXo
oZYXXo
oZZYXo
oooooo
"""),
        'shoel_pass': (26, 58, """
oYXXWo
oYXXWo
oooooo
"""),
        'shoel_off': (26, 58, """
oXXWWo
oXWWWo
oooooo
"""),
    },
    'E': {
        'skirt_rest': (11, 53, """
oaqqhqnmqnnnmnnnmmlo...
oqqhhqnmqqnnmnnnnmmlo..
oqqhqqnmmqqnnmnnnnmmlo.
oqqhqqnmmqqnnmnnnnmmmlo
oqqqqqnnmqqqnnnnnnnmmlo
.ooooooooooooooooooooo.
"""),
        'skirt_step': (11, 53, """
oaqqhqnmqnnnmnnnqmmlo...
oqqhhqnmqqnnmnnnqqmmlo..
oqqhqqnmmqqnnmnnnqqmmlo.
oqqhqqnmmqqnnmmnnnqqmmlo
oqqqqqnnmmqqnnnnnnqqmmlo
.oooooooooooooooooooooo.
"""),
        'near_heel': (0, 58, """
.oZYXXo.
oZYXXXXo
oZZYYoo.
ooooo...
"""),
        'far_heel': (0, 58, """
.oXXWWo.
oXXWWWWo
oXXXXoo.
ooooo...
"""),
        'near_flat': (0, 58, """
oZYXXo..
oZYXXXo.
oZZYYXXo
oooooooo
"""),
        'far_flat': (0, 58, """
oXXWWo..
oXXWWWo.
oXXXXWWo
oooooooo
"""),
        'near_toe': (0, 58, """
oZYXo...
oZZYXo..
.oZYYXo.
..ooooo.
"""),
        'far_toe': (0, 58, """
oXXWo...
oXXXWo..
.oXXXWo.
..ooooo.
"""),
        'near_pass': (0, 58, """
oZYXXo..
oZYYXXo.
ooooooo.
"""),
        'far_pass': (0, 58, """
oXXWWo..
oXXXWWo.
ooooooo.
"""),
    },
    'N': {
        'skirt_rest': (12, 53, """
..oqhqnmqnnmnnnmnnqnmlo..
.oqhhqnmqnnmnnnnmnqqnmlo.
oqqhqnnmqqnnmnnnmnnqqnmlo
oqqhqqnmqqnnmnnnmmnqqnmlo
oqqqqqnmqqqnnnnnmmnqqnmlo
.ooooooooooooooooooooooo.
"""),
        'skirt_l': (12, 53, """
..oqhhqnmlnlllnnmnmmmlo..
.oqhhhqnmlnnlnnnmlnnmmlo.
oqqhhhqnmlnnmnnnmlnnmmmlo
oqqhhhqnmlnnmnnnmlnnmmmlo
oqqqqqqnmmnnnnnnmmnnmmmlo
.ooooooooooooooooooooooo.
"""),
        'skirt_r': (12, 53, """
..oqnnmlnnlllnnmqhqnmlo..
.oqqnnmlnnnlnnnmqhhqnmlo.
oqqnnnmlnnnmnnnmqhhqnnmlo
oqqnnnmlnnnmnnnmqhhqnnmlo
oqqqnnnmmnnnnnnmqqqqqnmlo
.ooooooooooooooooooooooo.
"""),
        'shoel_fwd': (17, 58, """
oYXXXo
oYXXXo
oYXXXo
oYYXXo
oooooo
"""),
        'shoel_flat': (17, 58, """
oYXXXo
oYXXXo
oYYXXo
oooooo
"""),
        'shoel_reach': (17, 58, """
oYXXXo
oYXXXo
oYYXXo
oooooo
"""),
        'shoel_pass': (17, 58, """
oXXXWo
oXXXWo
oooooo
"""),
        'shoel_off': (17, 58, """
oXXWWo
oXWWWo
oooooo
"""),
        'shoer_fwd': (26, 58, """
oYXXXo
oYXXXo
oYXXXo
oYYXXo
oooooo
"""),
        'shoer_flat': (26, 58, """
oYXXXo
oYXXXo
oYYXXo
oooooo
"""),
        'shoer_reach': (26, 58, """
oYXXXo
oYXXXo
oYYXXo
oooooo
"""),
        'shoer_pass': (26, 58, """
oXXXWo
oXXXWo
oooooo
"""),
        'shoer_off': (26, 58, """
oXXWWo
oXWWWo
oooooo
"""),
    },
    'W': {
        'skirt_rest': (16, 53, """
...oqhqnmqnnnmnnnmmnmao
..oqhhqnmqqnnmnnnnmnmlo
.oqhhqnmmqqnnmnnnnmnmlo
oqqhhqnmmqqnnmnnnnmmnlo
oqqqqqnnmqqqnnnnnnmmnlo
.ooooooooooooooooooooo.
"""),
        'skirt_step': (15, 53, """
...oqhhqnmqnnnmnnnmmnmao
..oqhhhqnmqqnnmnnnnmnmlo
.oqqhhhqnmmqqnnmnnnmnmlo
oqqhhhqnnmmqqnnmnnnmmnlo
oqqqqqqnnmmqqqnnnnnmmnlo
.oooooooooooooooooooooo.
"""),
        'near_heel': (0, 58, """
.oZYXXo.
oZYXXXXo
.ooZZYYo
...ooooo
"""),
        'far_heel': (0, 58, """
.oXXWWo.
oXXWWWWo
.ooXXXXo
...ooooo
"""),
        'near_flat': (0, 58, """
..oZYXXo
.oZYXXXo
oZZYYXXo
oooooooo
"""),
        'far_flat': (0, 58, """
..oXXWWo
.oXXWWWo
oXXXXWWo
oooooooo
"""),
        'near_toe': (0, 58, """
...oZYXo
..oZZYXo
.oZYYXo.
.ooooo..
"""),
        'far_toe': (0, 58, """
...oXXWo
..oXXXWo
.oXXXWo.
.ooooo..
"""),
        'near_pass': (0, 58, """
..oZYXXo
.oZYYXXo
.ooooooo
"""),
        'far_pass': (0, 58, """
..oXXWWo
.oXXXWWo
.ooooooo
"""),
    },
}
WALK['agnes'] = {
    'S': [
        [('neck', 0, 0), ('skirt_l', 0, 0, 53, 55), ('skirt_l', 0, 0, 56, 58), ('shoer_fwd', 0, 0, 58, 63), ('shoel_off', 0, 0, 58, 63), ('body', 0, 0), ('head', 0, 0)],
        [('neck', -1, 1), ('skirt_l', -1, 1, 53, 55), ('skirt_l', 0, 1, 56, 58), ('shoer_flat', 0, 0, 59, 63), ('shoel_off', 0, 0, 59, 63), ('body', -1, 1), ('head', -1, 1)],
        [('neck', -1, 0), ('skirt_rest', -1, 0, 53, 55), ('skirt_rest', -1, 0, 56, 58), ('shoer_flat', 0, 0, 58, 63), ('shoel_pass', 0, 0, 58, 63), ('body', -1, 0), ('head', -1, 1)],
        [('neck', 0, 0), ('skirt_r', 0, 0, 53, 55), ('skirt_r', -1, 0, 56, 58), ('shoer_off', 0, 0, 58, 63), ('shoel_reach', 0, 0, 58, 63), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 0), ('skirt_r', 0, 0, 53, 55), ('skirt_r', 0, 0, 56, 58), ('shoer_off', 0, 0, 58, 63), ('shoel_fwd', 0, 0, 58, 63), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 1, 1), ('skirt_r', 1, 1, 53, 55), ('skirt_r', 0, 1, 56, 58), ('shoer_off', 0, 0, 59, 63), ('shoel_flat', 0, 0, 59, 63), ('body', 1, 1), ('head', 1, 1)],
        [('neck', 1, 0), ('skirt_rest', 1, 0, 53, 55), ('skirt_rest', 1, 0, 56, 58), ('shoer_pass', 0, 0, 58, 63), ('shoel_flat', 0, 0, 58, 63), ('body', 1, 0), ('head', 1, 1)],
        [('neck', 0, 0), ('skirt_l', 0, 0, 53, 55), ('skirt_l', 1, 0, 56, 58), ('shoer_reach', 0, 0, 58, 63), ('shoel_off', 0, 0, 58, 63), ('body', 0, 0), ('head', 0, 0)],
    ],
    'E': [
        [('neck', 0, 0), ('skirt_step', 0, 0), ('far_toe', 15, 0, 58, 63), ('near_heel', 26, 0, 58, 63), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 1), ('skirt_rest', 0, 1), ('far_toe', 15, 0, 59, 63), ('near_flat', 23, 0, 59, 63), ('body', 0, 1), ('head', 0, 1)],
        [('neck', 0, 0), ('skirt_rest', 0, 0), ('far_pass', 17, 0, 58, 63), ('near_flat', 20, 0, 58, 63), ('body', 0, 0), ('head', 0, 1)],
        [('neck', 0, 0), ('skirt_step', 0, 0), ('far_heel', 23, 0, 58, 63), ('near_flat', 17, 0, 58, 63), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 0), ('skirt_step', 0, 0), ('far_heel', 26, 0, 58, 63), ('near_toe', 15, 0, 58, 63), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 1), ('skirt_rest', 0, 1), ('far_flat', 23, 0, 59, 63), ('near_toe', 15, 0, 59, 63), ('body', 0, 1), ('head', 0, 1)],
        [('neck', 0, 0), ('skirt_rest', 0, 0), ('far_flat', 20, 0, 58, 63), ('near_pass', 17, 0, 58, 63), ('body', 0, 0), ('head', 0, 1)],
        [('neck', 0, 0), ('skirt_step', 0, 0), ('far_flat', 17, 0, 58, 63), ('near_heel', 23, 0, 58, 63), ('body', 0, 0), ('head', 0, 0)],
    ],
    'N': [
        [('neck', 0, 0), ('head', 0, 0), ('skirt_l', 0, 0, 53, 55), ('skirt_l', 0, 0, 56, 58), ('shoel_fwd', 0, 0, 58, 63), ('shoer_off', 0, 0, 58, 63), ('body', 0, 0)],
        [('neck', 1, 1), ('head', 1, 1), ('skirt_l', 1, 1, 53, 55), ('skirt_l', 0, 1, 56, 58), ('shoel_reach', 0, 0, 59, 63), ('shoer_off', 0, 0, 59, 63), ('body', 1, 1)],
        [('neck', 1, 0), ('head', 1, 1), ('skirt_rest', 1, 0, 53, 55), ('skirt_rest', 1, 0, 56, 58), ('shoel_pass', 0, 0, 58, 63), ('shoer_flat', 0, 0, 58, 63), ('body', 1, 0)],
        [('neck', 0, 0), ('head', 0, 0), ('skirt_r', 0, 0, 53, 55), ('skirt_r', 1, 0, 56, 58), ('shoel_off', 0, 0, 58, 63), ('shoer_flat', 0, 0, 58, 63), ('body', 0, 0)],
        [('neck', 0, 0), ('head', 0, 0), ('skirt_r', 0, 0, 53, 55), ('skirt_r', 0, 0, 56, 58), ('shoel_off', 0, 0, 58, 63), ('shoer_fwd', 0, 0, 58, 63), ('body', 0, 0)],
        [('neck', -1, 1), ('head', -1, 1), ('skirt_r', -1, 1, 53, 55), ('skirt_r', 0, 1, 56, 58), ('shoel_off', 0, 0, 59, 63), ('shoer_reach', 0, 0, 59, 63), ('body', -1, 1)],
        [('neck', -1, 0), ('head', -1, 1), ('skirt_rest', -1, 0, 53, 55), ('skirt_rest', -1, 0, 56, 58), ('shoel_flat', 0, 0, 58, 63), ('shoer_pass', 0, 0, 58, 63), ('body', -1, 0)],
        [('neck', 0, 0), ('head', 0, 0), ('skirt_l', 0, 0, 53, 55), ('skirt_l', -1, 0, 56, 58), ('shoel_flat', 0, 0, 58, 63), ('shoer_off', 0, 0, 58, 63), ('body', 0, 0)],
    ],
    'W': [
        [('neck', 0, 0), ('skirt_step', 0, 0), ('far_toe', 27, 0, 58, 63), ('near_heel', 16, 0, 58, 63), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 1), ('skirt_rest', 0, 1), ('far_toe', 27, 0, 59, 63), ('near_flat', 19, 0, 59, 63), ('body', 0, 1), ('head', 0, 1)],
        [('neck', 0, 0), ('skirt_rest', 0, 0), ('far_pass', 25, 0, 58, 63), ('near_flat', 22, 0, 58, 63), ('body', 0, 0), ('head', 0, 1)],
        [('neck', 0, 0), ('skirt_step', 0, 0), ('far_heel', 19, 0, 58, 63), ('near_flat', 25, 0, 58, 63), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 0), ('skirt_step', 0, 0), ('far_heel', 16, 0, 58, 63), ('near_toe', 27, 0, 58, 63), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 1), ('skirt_rest', 0, 1), ('far_flat', 19, 0, 59, 63), ('near_toe', 27, 0, 59, 63), ('body', 0, 1), ('head', 0, 1)],
        [('neck', 0, 0), ('skirt_rest', 0, 0), ('far_flat', 22, 0, 58, 63), ('near_pass', 25, 0, 58, 63), ('body', 0, 0), ('head', 0, 1)],
        [('neck', 0, 0), ('skirt_step', 0, 0), ('far_flat', 25, 0, 58, 63), ('near_heel', 19, 0, 58, 63), ('body', 0, 0), ('head', 0, 0)],
    ],
}
