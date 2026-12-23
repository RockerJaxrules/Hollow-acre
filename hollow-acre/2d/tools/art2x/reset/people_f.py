"""The townsfolk redrawn at her density (P3 of the reset), round 4: the people of the first evening on the women's side,
Caitlyn and Agnes. Every pixel typed by hand, on HER locked proportions
(her_r21: the head 20 rows from crown to chin line, the face centred on x24, the soles on y61, the frame 48x64, the anchor
(24, 60)), under her light (top left) and her way of drawing an eye. THE LINE (LESSONS, "P3 people r3, THE LINE"): every stretch of the
contour is a deep step of the fill it bounds, the lighter one on the left and on top, the darker on the right and underneath; one
or two px of plain fill break it on the upper left; the player's own #2e1a01 is left for the soles.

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
Letters: o the soles' line; 1 2 3 4 skin (deep, shadow, base, light), b blush, p mouth, L lipstick; w g i j the eye (white, glint,
iris dark, iris light); A B C D E F hair (tuck, deep, shadow, base, light, shine), V lashes and brows, e pale brows; k K
the glasses' frame and its lower rim. The rest are each person's own clothes (RAMPS).
"""
from core import mix, ramp, OUTLINE, SKIN_PEACH

T = lambda f, n, i: ramp(f, n)[i]

RAMPS, LOOKS, PARTS, VARIANTS, IDLE, STEPS, WALK, DRESS = {}, {}, {}, {}, {}, {}, {}, {}

# ======================================================================================================================
# CAITLYN (id mae, 25): long blonde hair going pink at the ends, square black glasses, a black tank top, blue jeans, pale
# canvas shoes. Who she is at 1x: the blonde head with its black glasses, and the pink ends at her chest.
#   head      full cheeks that run down to a small chin (15, 15, 13, 11, 5 px, the town's cup); the hair parted in the middle and swept off the forehead, the crown rounded at both corners, each lock with its
#             own shine at its own height. A one-sided smile, one brow line, the eyes grey (clearly not the player's green)
#   eyes      the upper rim of her glasses is the lash line: under it a second row of lash with the iris's dark and its glint, then
#             two rows of eye, 4 px wide; the lower half of the frame is a step softer, so the lids carry the look and not the ring
#   glasses   two square rings, 6 x 5, three px of skin between them under a one-row bridge; the arm runs back into the hair side on
#   lengths   to the hips, down her back and behind both arms, so the tank stays one dark block from the armpit to the belt; facing S
#             one strand comes forward over her right shoulder. The pink comes in lock by lock at staggered heights with a peach
#             px between, and every lock ends in a point clear of the next
#   body      arms of 3 px, a wrist of 2 and a hand: the right one hangs with a black hair tie, the left rests its thumb in her front
#             pocket; the weight on her left leg, the right one out to the side. A modest scoop with wide straps, a brown belt
#             with a brass buckle, rolled cuffs
#   funeral   a black cardigan to the knee over the same clothes (DRESS), its front edges lit: typed fronts and back, and the
#             arms' own px in wool
# ======================================================================================================================
_SK = {'1': SKIN_PEACH[1], '2': SKIN_PEACH[2],                    # deep and shadow the player's own
       '3': mix(T('metal', 'copper', 5), T('hair', 'pink', 5), 0.35),       # fairer and pinker than hers: base
       '4': mix(T('metal', 'gold', 4), T('cloth', 'white', 5), 0.4)}        # and a cream light
RAMPS['mae'] = {
    'skin': dict(_SK, b=mix(_SK['3'], T('cloth', 'red', 4), 0.38), p=mix(_SK['2'], T('cloth', 'red', 2), 0.42), L='#c2454f',
                 e='#7a3a2c', m='#4a2018'),                       # the skin's line, lit and shaded
    'eye': {'w': '#d3dcd6', 'g': T('cloth', 'white', 5), 'i': '#2f3a3a', 'j': '#6d7d78'},      # grey, a little green
    # the blonde: hand-picked a little over the master blonde's values with more gold (the base measures L74 C51, the master's L72 C35)
    'hair': {'A': '#4b2c1e', 'B': '#7a4d2b', 'C': '#b5853f', 'D': '#d9b057', 'E': '#f0d27c', 'F': '#fff0b4', 'V': '#8f6038'},
    # the pink ends: a plum deep to a pale rose, hand-picked darker and stronger than the master pink (the base L56 C47 against
    # L66 C37), so they hold beside the blonde
    'tips': {'r': '#5a2a4c', 's': '#96467a', 't': '#c9669a', 'u': '#ea8fb4', 'v': '#fbc3d2',
             'h': '#e29f88'},                                        # the peach px where the blonde turns
    'glasses': {'k': '#1d1922', 'K': '#332c38'},
    'top': {'Q': '#1a1822', 'R': '#2b2936', 'T': '#434153', 'U': '#7a788c'},                # black, cool, its lit edge grey
    'jeans': {'l': '#1f2849', 'G': '#2b3a63', 'H': '#446394', 'M': '#6288b8', 'N': '#93b6da', 'n': '#c3d7e8'},   # a mid denim, lit pale; the cuff
    'belt': {'a': '#46301f', 'c': '#7d5836', 'd': '#dcb65e'},
    'wool': {'I': '#17151b', 'O': '#26232d', 'P': '#3a3743', 'S': '#716d80', 'q': '#9b97aa'},                # the funeral's cardigan
    'shoes': {'W': T('cloth', 'white', 1), 'X': T('cloth', 'white', 2), 'Y': T('cloth', 'white', 3), 'Z': T('cloth', 'white', 5)},
}
LOOKS['mae'] = {
    # the funeral: black over black, so every piece keeps a light left edge and the trousers sit a value over the top
    'funeral': {'top': {'Q': '#141218', 'R': '#1d1b23', 'T': '#292731', 'U': '#5d596a'},
                'jeans': {'l': '#17151b', 'G': '#1f1d26', 'H': '#35323e', 'M': '#4d4957', 'N': '#7f7a8c', 'n': '#8f8a9c'},
                'belt': {'a': '#17151a', 'c': '#4a4654', 'd': '#b9b4bd'},
                'shoes': {'W': '#17151b', 'X': '#2a2731', 'Y': '#4c4856', 'Z': '#9490a2'},
                'tips': {'r': '#46293e', 's': '#74486a', 't': '#9a6582', 'u': '#b78799', 'v': '#cfb0b6', 'h': '#cf9f88'}},      # the pink quieter
}
DRESS['mae'] = {
    # a look's extra clothes: 'over' lies on the torso (and moves with it), 'sleeve' turns the arms' skin to wool down to the
    # hair tie or, on an arm without one, to the hand: its last rows, or from the frame row given in 'hand'
    'funeral': {'over': {
        'S': (15, 37, """
...OPq.............
...OPq.......qPI...
...OPq.......qPOI..
...OPPq.....qPOI...
...OPPq.....qPOI...
...OPPq.....qPI....
...OPPq....qPPI....
....OPPq...qPI.....
....OPPq...qPOI....
...OPPPq...qPPI....
...OOOPq...qPPOI...
..OOPPPq...qPPOI...
..OPPPPq...qPPPOI..
.OPPPPPq...qPPPPOI.
.SPPPPPq...qPPPPOI.
SPPOPPqI..qPPOPPPOI
OqqqqqSI..SqqqqqqSI
IIIIIIII..IIIIIIIII
"""),
        'E': (16, 38, """
..OPPPPPPq...
..OPPPPPPq...
..OPPPPPPPq..
..OPPPPPPPq..
..OPPPPPPPq..
...OPPPPPPq..
...OPPPPPPq..
...OPPPPPPq..
...OPPPPPPq..
..OPPPPPPPq..
..SPPPPPPPq..
..SPPPPPPPPq.
.SPPPPPPPPPq.
.SPPOPPPPPPqI
SPPPOPPPPPPqI
SqqqqqqqqqqqI
IIIIIIIIIIIII
"""),
        'N': (16, 38, """
..OSSPPPPPPPPOI.
..OSSPPPPPPPPOI.
..OSPPPPPPPPPOI.
..OSPPPPPPPPOI..
..OSPPPPPPPPOI..
..OSPPPPPPPPOI..
...OSPPPPPPOI...
...OSPPPPPPOI...
..OSPPPPPPPPOI..
..OSPPPPPPPPPOI.
.OSPPPPPPPPPPOI.
.OSPPPOPPPPPPOI.
.OSPPPOPPPPPPPOI
OSPPPPIPPPPPPPOI
OSPPPPIPPPPPPPOI
OqqqqSISqqqqqqSI
IIIIIIIIIIIIIIII
"""),
        'W': (21, 38, """
...qPPPPOI...
...qPPPPOI...
..qPPPPPOI...
..qPPPPPOI...
..qPPPPPOI...
..qPPPPOI....
..qPPPPOI....
..qPPPPPOI...
..qPPPPPOI...
.qPPPPPPOI...
.qPPPPPPOI...
.qPPPPPPPOI..
.qPPPPPPPOI..
qPPPOPPPPOI..
qPPPOPPPPPOI.
OqqqqqqqqqSI.
IIIIIIIIIIIII
"""),
    }, 'sleeve': {'4': 'S', '3': 'P', '2': 'O', '1': 'I', 'e': 'O', 'm': 'I'},
        'hand': {'S': {'armr': 49, 'armr_b': 49}, 'N': {'arml': 60, 'arml_b': 60}, 'W': {'arm': 46, 'arm_b': 46}}},
}
PARTS['mae'] = {
    'S': [
        ('legs', 12, 49, """
......GNNMMMlMMHHGl
.....GNNMMMllNMMHGl
....GNNMMMllGNMMHGl
....GNNMMl..GNMMHGl
...GNNMMHl..GNMMHGl
...GNNMMHl..GNMMHGl
...GNNMMHl..GNMMHGl
...GnnNMHl..GNMMHGl
..GMHHHGGl..GnnNMHl
.WZZYYXXo..GMHHHGGl
WZZZYYXWo..WZZYYXXo
ooooooooo..WZZZYYXo
...........oooooooo
"""),
        ('torso', 18, 37, """
RUT221122TTR.
RUT322112TTRR
RUUT43332TTRQ
RUUTTT333TTRQ
RUUTTUTTTTTRQ
RUUTTUTTTTRQ.
.RUTTTTTRRQ..
..RUTTTTRQQ..
..RUTTTTRRQ..
.RUUTTTTRRQ..
.RUUUTUTTRRQ.
aacaaddcaaaa.
"""),
        ('armr', 29, 38, """
..332m..
..3332m.
..e332m.
...e332m
...e332m
...e332m
...e332m
...e332m
...e32m.
...e32m.
..e332m.
.e4332m.
e4332m..
e3322m..
.mmmm...
"""),
        ('tuck', 31, 37, """
ACDEEDA.
...BDEDA
.....BAA
"""),
        ('arml', 12, 38, """
.e44..
e443..
e443m.
e443m.
e443m.
e432m.
e432m.
.e32m.
.e42m.
.ekkm.
e432m.
e4432m
e4332m
.e322m
..mmm.
"""),
        ('lockl', 12, 37, """
BEFEEDCA..
.BEFEEDA..
..BEFEDA..
...BEFEDA.
....BEDhA.
....shhhr.
....suhur.
....suuhr.
....suvur.
.....suvr.
.....suutr
......suvr
......sutr
.......str
.......sr.
........r.
"""),
        ('head', 11, 16, """
..........BVVVBBAA.........
......BVVEFFECDEEBAA.......
....VCDEFFEDCBDEFEDCAA.....
...CDEFFEEDCDBCEFFEEDBA....
..CDEFEEDCDEEBCEFFEDCCBA...
..VEFFEDCDEFDBCDFFEDCCBA...
.VDEFEDCDEFEB2BDEFEDCDCBA..
.BEFEDCDEFEB332BEFEDCDCBA..
.BEEDCDEFEB34332BEFDCDCBA..
..BDCDEDB344433332BEDCDBA..
..BDCDCBVVV444333VVVBBDA...
.BDDCDkkkkkk343kkkkkkBDA...
.BDDCBkmgi3kkkkk3gimkBDCA..
.BDCCBkwii3k343k3iiwkBDCA..
..DDCBKwjj3K343K3jjwKBCCA..
..BDCB3KKKK33423KKKK3BCA...
..BDCB3bb3p3333p33bb2BCA...
.BEDCB233333LLLp33332BDA...
BEEDCAe3333323333322mACDA..
BEFEDCAe23333333322mABCEDA.
.BEFEDCAemm23322mmmABCDEDCA
...........mmmmm...........
"""),
    ],
    'E': [
        ('legs', 16, 49, """
...GNNMMMMMHHGl.
...GNNMMMMMHHGl.
..GHlNNMMMMHGl..
..GHGlNMMMMHGl..
.GHHlGNMMMHGl...
GHHl..GNMMMHl...
GHHl..GNMMMHl...
GHHl...GNMMHGl..
GnHGl..GnnNMHl..
WYXXXoGMHHHGGl..
WYXXWoWZZZYYXo..
ooooooWZZZZYYXWo
......oooooooooo
"""),
        ('torso', 18, 37, """
.RTTTTTT3332m.
RUTTTTUU3332m.
RUTTTTTT33332m
RUTTTTTTUT332m
RUTTTTTTTUTRRQ
RTTTTTTTTTRQQ.
.RUTTTTTTRQQ..
..RUTTTTRRQ...
..RUTTTTRRQ...
..RTTTTTRRQ...
.RUTTTTUTRRQ..
.acaaaaaacda..
"""),
        ('head', 11, 16, """
........VVBBBBBAA........
......VVDEFFEDDEDBA......
....VVDEFFEDCDEEDDBA.....
...VDEFFEEDCDEFFEDDCA....
..VDEFFEEDCDEFFFEDCCA....
.EDEFFEDCDEFFEDCDEDBA....
.EDEFEDCDEFFEDCDEEDB3mm..
VDEFEDCDEFEEDCDEEDB3444m.
BDEEEDCDEEEDCCDEDB34444m.
.BEEDCCDEEEDCCDDB3VVVV4m.
.BEEDCCDEEDDCCDB3334444m.
BDEDDCCDEEDCCB33kkkkkk3m.
BDDDDCCDEDCBkkkkk3mgik3m.
BDDDCCDDEDCB3333K3wiiK33m
.BDDCCDDDDCA3333K3wjjK33m
.BDDCCDDEDCA33333KKKK33m.
.BDDCCDEEDCB3bb3333333Lm.
.BEDDCDEEDCB2bb33333pLm..
.BEEDCDEEDCAm233333332m..
BEEEDCDEEDCAAm2233332m...
BEEEDDCDEDCAA2mmmmmmm....
"""),
        ('tail', 10, 37, """
BEFEDDCDEDCA
VFEDDCDEEDCA
BhhDDCDEEDCA
shhDCDEEDhA.
suhhDCDEhhr.
suuhhDEEhtr.
.suvuhhhutr.
.suvutshutr.
.stvutshutr.
..suvutsutr.
..stuutsutr.
...suutrutr.
....surruutr
.....rrsuutr
.......suttr
........sutr
........str.
.........rr.
"""),
        ('arm', 18, 37, """
.eee....
e443m...
e443m...
e443m...
e432m...
e432m...
.e432m..
.e432m..
..e32m..
..ekkm..
..e42m..
..e432m.
..e4332m
..e4332m
...e322m
....mmm.
"""),
    ],
    'N': [
        ('arml', 12, 38, """
..e433..
.e4433..
.e443m..
e443m...
e443m...
e443m...
e432m...
e432m...
.e42m...
.e42m...
.e432m..
.e4332m.
..e3322m
...m222m
....mmm.
"""),
        ('armr', 31, 37, """
mmm...
3332m.
33332m
e3332m
.e332m
.e332m
.e322m
.e322m
.e32m.
.e32m.
.ekkm.
.e322m
.e322m
.e322m
..e2m.
...m..
"""),
        ('legs', 17, 49, """
.GNMMHlMMMMHGl.....
.GNMMHGlNMMMHGl....
.GNMMHGllNNMMHGl...
.GNMMHl..GNNMMHl...
.GNMMHGl..GNMMHGl..
.GNMMHGl..GNMMHGl..
.GNMMHGl...GNMMHGl.
.GNMMHGl...GnnNMHl.
.GnnNMHl...GMHHHGGl
GMHHHGGl....WYYXXWo
.WYYXXWo....WZYXXWo
.WZYXXWo....ooooooo
.ooooooo...........
"""),
        ('torso', 18, 37, """
RUUT333332TTR
RUUTTTTTTTRRQ
RUUTTTTTTTRRQ
RUUTTTTTTTRRQ
RUTTTTTTTRRQ.
RUTTTTTTTRRQ.
RUTTTTTTTRQQ.
.RUTTTTTRRQ..
.RUTTTTTRRQ..
RUTTTTTTRRQ..
RUUTTTTTRRRQ.
aacaaaaacaaaa
"""),
        ('head', 12, 16, """
........VVBBBBAA........
.....VVBEFFEDEEDBAA.....
...VEEFFFEDDEFEDDCBAA...
..VDEFFFEDDDEFFEDDCCBA..
.VDEFFFEDCDEFFFEDDCCCBA.
.EEFFFEDCDEEFFFEDCCDCBA.
VEEFFFEDCDEEFFEDCDDDCCBA
EDEFFEDCCDEEFEDCDEEDCCBA
EEEFEEDCBCDEEEDCDEEDCCBA
BEEEEDDCBCDEEEDCDEEDDCBA
BDEEEDDCBCDDEEDCCDEDDCBA
BDEEEDCCBCDDEDDCCDDDCCBA
BDDEDDCCBCDDEDDCCDDDCBBA
BDDDDDCBBCDDDDDCBCDDCBBA
BDDDDCCBCCDDDDCCBCDDCBBA
.BDEDCCBCDDDDDCCBCDCCBA.
.BEEDCCBCDDEDDCCBCDDCBA.
.BEEDDCBCDEEDDCBBCDDCBA.
BEEFEDCBCDEEEDCBCDEDDCBA
BEFFEDCBDEFEEDCBCDEEDCBA
BEFFEDCCDEFFEDCBCDEEDCBA
"""),
        ('tail', 13, 37, """
BEEEDCCDEFFEDCBCDEEDCA
BDEEDCCDEFFEDCBCDEEDCA
.BhEEDCCDEFEDCBCDEhCA.
..shhDCCDEFEDCBCDhhur.
...suhhDCDEFEDCBhhuur.
....suuhhCDEFEDChhuur.
....suvuthCDEEDhuuutr.
....suvuuthDEEDhsuutr.
....stuvutshEEhtsuutr.
....suuvuttshhuttsutr.
.....suvuttsuuvutstr..
.....stuuttsuvutrstr..
......suuttrsuvutrr...
.......suttrsuvutr....
........sutr.suutr....
.........srr.suttr....
..............sutr....
...............rr.....
"""),
    ],
    'W': [
        ('legs', 15, 49, """
....GNNMMMMMMHGl
....GNNMMMMMMHGl
....GHlNNMMMMHGl
...GHHlNNMMMHHGl
...GHHlGNMMMHHGl
..GHHl..GNMMMHGl
..GHHl..GNMMHHGl
..GHHl..GNMMHHGl
..GnHl..GnnNMHHl
.WYXXXoGMHHHHGGl
WYXXXoWZZZYYYXXo
oooooWZZZZYYYXXo
.....ooooooooooo
"""),
        ('torso', 18, 37, """
..m3333TTTTTR
.e4333UTTTTTR
e43333TTTTTTR
e433UTTTTTTTR
RUUTTTTTTTTRQ
RUTTTTTTTTTRQ
.RUTTTTTTTRQ.
..RUTTTTTTRQ.
..RUTTTTTRRQ.
..RUTTTTTRRQ.
.RUUTTTTTRRQ.
.adcaaacaaaa.
"""),
        ('head', 14, 16, """
........VVVBBBBAA.......
......VVDEFFEDDCDBA.....
.....VDEFFFEDCDEDDCAA...
....VDEFFEEDCDEEEDDCCA..
...VDEFFEEDCDEFFEDDCCBA.
...VBDEFEDCDEFFFEDCDDCA.
..e44BDEFEDCDEFFEDCDEDBA
.e4444BDEEDCDEFEDCDEEDBA
.e44444BDEEDCDEEDCDEEDBA
.e4VVVV3BDEDCDEEDCDEEDA.
.e4444333BDDCDEEDCDDEDA.
.e4kkkkkk33BCDEEDCDDEDBA
.e4kgim3kkkkkBCDEDCCDDBA
e44Kiiw3K3333BDDDCCDDDBA
e43Kjjw3K3333ABDDDCCDDA.
.e43KKKK33333ABDEDCCDBA.
.eL44333333bb3BDEEDCCBA.
..eLp33333bb32BDEEDCDBA.
..e4333333322mACDEEDCBA.
...e33333322mABDEEDDCBA.
....mmmmmmmABCDEEEEDCBA.
"""),
        ('tail', 25, 37, """
AABCDEEDDDBA
.ABCDEEDhhhA
.ABChEFEhhur
.ArhhDEEhuur
..rsthEEtuur
..rstuhhtuvr
..rstuuhtuvr
..rstuuutuur
...rsuvustur
...rsuvusttr
...rstuvutsr
....rstuvtr.
.....rstutr.
......rstsr.
.......rstr.
........rsr.
.........r..
"""),
        ('arm', 19, 37, """
....eee...
...e443m..
...e443m..
...e4432m.
....e443m.
....e4432m
.....e432m
.....e432m
....e432m.
...e42m...
..e42m....
.e432m....
e4432m....
e4332m....
.mmmm.....
"""),
    ],
}
VARIANTS['mae'] = {
    'S': {
        'blink': (18, 28, """
3333.....3333
mmmm.....mmmm
3333.....3333
"""),
        'armr_b': (29, 38, """
..mmm...
..332mm.
..3332m.
..e332m.
...e332m
...e332m
...e332m
...e332m
...e332m
...e32m.
..e332m.
.e4332m.
e4332m..
e3322m..
.mmmm...
"""),
        'lockl_b': (12, 37, """
BEFEEDCA..
.BEFEEDA..
..BEFEDA..
...BEFEDA.
....BEDhA.
....shhhr.
....shhhr.
....suhur.
....suuhr.
....suvur.
.....suvr.
.....suutr
......suvr
......sutr
.......str
.......sr.
........r.
"""),
    },
    'E': {
        'blink': (28, 28, """
3333
mmmm
3333
"""),
        'tail_b': (10, 37, """
BEFEDDCDEDCA
VFEDDCDEEDCA
BhhDDCDEEDCA
shhDCDEEDhA.
suhhDCDEhhr.
suuhhDEEhtr.
suuhhDEEhtr.
.suvuhhhutr.
.suvutshutr.
.stvutshutr.
..suvutsutr.
..stuutsutr.
...suutrutr.
....surruutr
.....rrsuutr
.......suttr
........sutr
........str.
.........rr.
"""),
    },
    'N': {
        'arml_b': (12, 39, """
..e433..
.e4433..
.e443m..
e443m...
e443m...
e443m...
e432m...
e432m...
.e42m...
.e432m..
.e4332m.
..e3322m
...m222m
....mmm.
"""),
        'tail_b': (13, 37, """
BEEEDCCDEFFEDCBCDEEDCA
BDEEDCCDEFFEDCBCDEEDCA
.BhEEDCCDEFEDCBCDEhCA.
..shhDCCDEFEDCBCDhhur.
...suhhDCDEFEDCBhhuur.
....suuhhCDEFEDChhuur.
....suuhhCDEFEDChhuur.
....suvuthCDEEDhuuutr.
....suvuuthDEEDhsuutr.
....stuvutshEEhtsuutr.
....suuvuttshhuttsutr.
.....suvuttsuuvutstr..
.....stuuttsuvutrstr..
......suuttrsuvutrr...
.......suttrsuvutr....
........sutr.suutr....
.........srr.suttr....
..............sutr....
...............rr.....
"""),
    },
    'W': {
        'blink': (18, 28, """
3333
mmmm
3333
"""),
        'arm_b': (19, 38, """
....eee...
...e443m..
...e443m..
...e4432m.
....e443m.
....e4432m
.....e432m
.....e432m
....e42m..
..e432m...
.e432m....
e4432m....
e4332m....
.mmmm.....
"""),
        'tail_b': (25, 37, """
AABCDEEDDDBA
.ABCDEEDhhhA
.ABChEFEhhur
.ArhhDEEhuur
..rsthEEtuur
..rsthEEtuur
..rstuhhtuvr
..rstuuhtuvr
..rstuuutuur
...rsuvustur
...rsuvusttr
...rstuvutsr
....rstuvtr.
.....rstutr.
......rstsr.
.......rstr.
........rsr.
.........r..
"""),
    },
}
# the breath: frame 1 the hanging arm settles a row and the elbow of the other sinks; frame 2 the lengths follow a row lower
IDLE['mae'] = {
    'S': {1: {'arml': ('arml', 0, 1), 'armr': ('armr_b', 0, 0)},
          2: {'arml': ('arml', 0, 1), 'armr': ('armr_b', 0, 0), 'lockl': ('lockl_b', 0, 0)}, 3: 'blink'},
    'E': {1: {'arm': ('arm', 0, 1)}, 2: {'arm': ('arm', 0, 1), 'tail': ('tail_b', 0, 0)}, 3: 'blink'},
    'N': {1: {'armr': ('armr', 0, 1), 'arml': ('arml_b', 0, 0)},
          2: {'armr': ('armr', 0, 1), 'arml': ('arml_b', 0, 0), 'tail': ('tail_b', 0, 0)}, 3: {}},
    'W': {1: {'arm': ('arm_b', 0, 0)}, 2: {'arm': ('arm_b', 0, 0), 'tail': ('tail_b', 0, 0)}, 3: 'blink'},
}
# the walk, on the player's bob and sway with legs of her own. S and N: one leg typed in 8 phases and set down for either side;
# a planted foot comes back 2 rows a frame, a lifted one stays in view, 2 to 7 rows up beside it. Side
# on a planted foot goes back an even 3 px a frame. From behind the legs are the front's played the other way, their heels to
# us; facing W is facing E's joints with every piece lit from the left again. The lengths swing in three tiers, each a frame
# behind the one over it
STEPS['mae'] = {
    'S': {
        'leg0': (0, 50, """
.GNMMHGl
.GNMMHGl
.GNMMHGl
.GNNMHGl
.GNNMMHl
.GNMMMHl
.GNMMHGl
.GNMMHGl
.GnnNMHl
GMHHHGGl
WZZYYXXo
WZZZYYXo
oooooooo
"""),
        'leg1': (0, 50, """
.GNMMHGl
.GNMMHGl
.GNNMHGl
.GNNMMHl
.GNMMHGl
.GNMMHGl
.GnnNMHl
GMHHHGGl
WZZYYXXo
WZZZYYXo
oooooooo
"""),
        'leg2': (1, 50, """
GNMMHGl
GNMMHGl
GNNMHGl
GNMMHGl
GnnNMHl
GMHHHGl
WZZYXXo
WZZYYXo
ooooooo
"""),
        'leg3': (1, 50, """
GNMMHGl
GNMMHGl
GnnNHGl
GMHHHGl
WZYYXXo
WZYYXXo
ooooooo
"""),
        'leg4': (1, 50, """
GMMHHGl
GNMMHGl
GNNMHGl
GMHHGGl
WZYYXXo
WZYYXXo
ooooooo
"""),
        'leg5': (1, 49, """
GNMMHGl
GNNMHGl
GNNMMHl
GNMMHGl
GnnNHGl
GMHHGGl
WZZYXXo
ooooooo
"""),
        'leg6': (1, 49, """
GNMMHGl
GNNMHGl
GNNMMHl
GNMMHGl
GnnNHGl
GMHHHGl
WZYYXXo
WZZYXXo
ooooooo
"""),
        'leg7': (0, 50, """
.GNMMHGl
.GNNMHGl
.GNNMMHl
.GNMMHGl
.GNMMHGl
.GnnNMHl
GMHHHGGl
WZZYYXXo
WZZZYYXo
WZZZYYXo
oooooooo
"""),
        'hips': (17, 49, """
.GNNMMMlMMHHGl
GNNMMMllNMMHGl
.GNMMMllNMMHGl
"""),
        'arml_mid': (12, 38, """
.e44..
e443..
e443m.
e443m.
e443m.
e432m.
e432m.
.e32m.
.e42m.
.ekkm.
e432m.
e4432m
e4332m
.e322m
..mmm.
"""),
        'arml_fwd1': (12, 38, """
.e44...
e443...
e443m..
e443m..
e443m..
e432m..
.e432m.
.e432m.
..e42m.
..ekkm.
.e443m.
.e4432m
.e4432m
..e332m
...mmm.
"""),
        'arml_fwd2': (12, 38, """
.e44....
e443....
e443m...
e443m...
e443m...
.e443m..
.e432m..
..e432m.
...e42m.
...ekkm.
..e443m.
..e4432m
..e4432m
...e332m
....mmm.
"""),
        'arml_back1': (11, 38, """
..e44.
.e443.
.e443m
.e443m
.e432m
.e432m
.e42m.
.e42m.
.ekkm.
e432m.
e4332m
e332m.
.mmm..
"""),
        'arml_back2': (11, 38, """
..e44.
.e443.
.e443m
.e443m
.e432m
.e42m.
.e42m.
.ekkm.
e432m.
e4332m
e322m.
.mmm..
"""),
        'armr_mid': (31, 38, """
332m..
3332m.
e332m.
.e332m
.e332m
.e332m
.e332m
.e332m
..e32m
..e32m
.e332m
.e332m
.e332m
..e2m.
...m..
"""),
        'armr_fwd1': (29, 38, """
..332m..
..3332m.
..e332m.
...e332m
...e332m
...e332m
...e332m
..e332m.
..e32m..
.e32m...
e432m...
e4332m..
e4332m..
.e322m..
..mmm...
"""),
        'armr_fwd2': (27, 38, """
....332m..
....3332m.
....e332m.
.....e332m
.....e332m
....e332m.
....e332m.
...e332m..
...e32m...
..e32m....
e4332m....
e4332m....
e3322m....
.mmmm.....
"""),
        'armr_back1': (31, 38, """
332m...
3332m..
e332m..
.e332m.
.e332m.
..e332m
..e32m.
..e32m.
..e332m
..e332m
..e322m
...mmm.
"""),
        'armr_back2': (31, 38, """
332m...
3332m..
e332m..
.e332m.
..e332m
..e32m.
..e32m.
..e332m
..e332m
..e322m
...mmm.
"""),
    },
    'E': {
        'near0': (22, 50, """
GNNMMMHl.....
.GNNMMHl.....
.GNNMMHl.....
..GNMMHl.....
..GNMMHl.....
...GNMMHl....
...GNMMHl....
....GNMMHl...
....GnnNMHl..
....GMHHHGl..
....WZZYYXXo.
.....oooooooo
"""),
        'farl0': (22, 50, """
GHHHHHGl.....
.GHHHHGl.....
.GHHHHGl.....
..GHHHGl.....
..GHHHGl.....
...GHHHGl....
...GHHHGl....
....GHHHGl...
....GMMHHGl..
....GHGGGGl..
....WYYXXXXo.
.....oooooooo
"""),
        'near1': (22, 50, """
GNNMMMHl..
GNNMMHl...
.GNNMMHl..
.GNMMHl...
..GNMMHl..
..GNMMHl..
.GNMMHl...
.GnnNMHl..
.GMHHHGl..
.WZZYYXo..
.WZZZYYXo.
.ooooooooo
"""),
        'farl1': (22, 50, """
GHHHHHGl..
GHHHHGl...
.GHHHHGl..
.GHHHGl...
..GHHHGl..
..GHHHGl..
.GHHHGl...
.GMMHHGl..
.GHGGGGl..
.WYYXXXo..
.WYYYXXXo.
.ooooooooo
"""),
        'near2': (20, 50, """
..GNNMMMHl
..GNNMMHl.
..GNNMMHl.
..GNMMHl..
..GNMMHl..
.GNMMHl...
.GNMMHl...
GnnNMHl...
GMHHHGl...
WZZYYXo...
WZZZYYXo..
ooooooooo.
"""),
        'farl2': (20, 50, """
..GHHHHHGl
..GHHHHGl.
..GHHHHGl.
..GHHHGl..
..GHHHGl..
.GHHHGl...
.GHHHGl...
GMMHHGl...
GHGGGGl...
WYYXXXo...
WYYYXXXo..
ooooooooo.
"""),
        'near3': (17, 50, """
.....GNNMMMHl
....GNNMMHl..
....GNNMMHl..
...GNMMHl....
...GNMMHl....
..GNMMHl.....
.GNMMHl......
GnnNMHl......
GMHHHGl......
WZZYYXo......
WZZZYYXo.....
ooooooooo....
"""),
        'farl3': (17, 50, """
.....GHHHHHGl
....GHHHHGl..
....GHHHHGl..
...GHHHGl....
...GHHHGl....
..GHHHGl.....
.GHHHGl......
GMMHHGl......
GHGGGGl......
WYYXXXo......
WYYYXXXo.....
ooooooooo....
"""),
        'near4': (14, 50, """
.......GNNMMMHl
......GNNMMHl..
......GNNMMHl..
.....GNMMHl....
....GNMMHl.....
...GNMMHl......
..GnnNMl.......
.GMHHGl........
WZYXXo.........
.WZYXXo........
..WWYXXo.......
...ooooo.......
"""),
        'farl4': (14, 50, """
.......GHHHHHGl
......GHHHHGl..
......GHHHHGl..
.....GHHHGl....
....GHHHGl.....
...GHHHGl......
..GMMHHl.......
.GHGGGl........
WYXXXo.........
.WYXXXo........
..WWXXXo.......
...ooooo.......
"""),
        'near5': (16, 50, """
.....GNNMMMHl
.....GNNMMHl.
.....GNNMMHl.
.....GNMMHl..
....GNMMHl...
...GNMMHl....
..GnnNMl.....
.GMHHGl......
WZYYXo.......
WZZYYXo......
.oooooo......
"""),
        'farl5': (16, 50, """
.....GHHHHHGl
.....GHHHHGl.
.....GHHHHGl.
.....GHHHGl..
....GHHHGl...
...GHHHGl....
..GMMHHl.....
.GHGGGl......
WYXXXo.......
WYYXXXo......
.oooooo......
"""),
        'near6': (20, 50, """
..GNNMMMHl
..GNNMMHl.
...GNNMMHl
...GNMMHl.
..GNMMHl..
.GNMMHl...
GnnNMHl...
GMHHHGl...
WZZYYXo...
WZZZYYXo..
.oooooooo.
"""),
        'farl6': (20, 50, """
..GHHHHHGl
..GHHHHGl.
...GHHHHGl
...GHHHGl.
..GHHHGl..
.GHHHGl...
GMMHHGl...
GHGGGGl...
WYYXXXo...
WYYYXXXo..
.oooooooo.
"""),
        'near7': (22, 50, """
GNNMMMHl...
.GNNMMHl...
.GNNMMHl...
..GNMMHl...
..GNMMHl...
..GNMMHl...
..GNMMHl...
..GnnNMHl..
..GMHHHGl..
..WZZYYXXo.
...oooooooo
"""),
        'farl7': (22, 50, """
GHHHHHGl...
.GHHHHGl...
.GHHHHGl...
..GHHHGl...
..GHHHGl...
..GHHHGl...
..GHHHGl...
..GMMHHGl..
..GHGGGGl..
..WYYXXXXo.
...oooooooo
"""),
        'hips': (20, 48, """
GNNMMMMHHHl
GNNMMMMHHl.
.GNNMMMHHl.
"""),
        'arm_mid': (19, 37, """
.eee....
e443m...
e443m...
e443m...
e432m...
e432m...
.e432m..
.e432m..
..e32m..
..e42m..
..ekkm..
..e432m.
..e4332m
..e4332m
...e322m
....mmm.
"""),
        'arm_fwd1': (19, 37, """
.eee......
e443m.....
e443m.....
e443m.....
e432m.....
.e432m....
.e432m....
..e432m...
...e42m...
....e42m..
....ekkm..
....e432m.
....e4332m
.....e332m
......mmm.
"""),
        'arm_fwd2': (19, 37, """
.eee........
e443m.......
e443m.......
e443m.......
.e443m......
.e432m......
..e432m.....
...e432m....
....e42m....
.....e42m...
.....ekkm...
......e432m.
......e4332m
.......e332m
........mmm.
"""),
        'arm_back1': (15, 37, """
.....eee.
....e433m
....e433m
....e432m
....e332m
...e332m.
...e332m.
..e332m..
..e42m...
.e42m....
.ekkm....
e432m....
e4332m...
.e322m...
..mmm....
"""),
        'arm_back2': (13, 37, """
.......eee.
......e433m
......e433m
.....e432m.
.....e332m.
....e332m..
....e332m..
...e42m....
..e42m.....
..ekkm.....
.e432m.....
e4332m.....
.e322m.....
..mmm......
"""),
        'far_fwd': (27, 43, """
mmmm.....
m322m....
.m322m...
..m32m...
...m32m..
...m332m.
...m3322m
....m222m
.....mmm.
"""),
    },
    'N': {
        'leg0': (0, 50, """
.GNMMHGl
.GNMMHGl
.GNMMHGl
.GNNMHGl
.GNNMMHl
.GNMMMHl
.GNMMHGl
.GNMMHGl
.GnnNMHl
GMHHHGGl
WYYXXXXo
WZYYXXXo
oooooooo
"""),
        'leg1': (0, 50, """
.GNMMHGl
.GNMMHGl
.GNNMHGl
.GNNMMHl
.GNMMHGl
.GNMMHGl
.GnnNMHl
GMHHHGGl
WYYXXXXo
WZYYXXXo
oooooooo
"""),
        'leg2': (1, 50, """
GNMMHGl
GNMMHGl
GNNMHGl
GNMMHGl
GnnNMHl
GMHHHGl
WYYXXXo
WYYXXXo
ooooooo
"""),
        'leg3': (1, 50, """
GNMMHGl
GNMMHGl
GnnNHGl
GMHHHGl
WYYXXXo
WYYXXXo
ooooooo
"""),
        'leg4': (1, 50, """
GMMHHGl
GNMMHGl
GNNMHGl
GMHHGGl
WYYXXXo
WYYXXXo
ooooooo
"""),
        'leg5': (1, 49, """
GNMMHGl
GNNMHGl
GNNMMHl
GNMMHGl
GnnNHGl
GMHHGGl
WYYXXXo
ooooooo
"""),
        'leg6': (1, 49, """
GNMMHGl
GNNMHGl
GNNMMHl
GNMMHGl
GnnNHGl
GMHHHGl
WYYXXXo
WYYXXXo
ooooooo
"""),
        'leg7': (0, 50, """
.GNMMHGl
.GNNMHGl
.GNNMMHl
.GNMMHGl
.GNMMHGl
.GnnNMHl
GMHHHGGl
WYYXXXXo
WZYYXXXo
WZYYXXXo
oooooooo
"""),
        'hips': (18, 49, """
GNMMMMlMMMHGl.
GNMMMMlNMMMHGl
GNMMMHlNMMMHGl
"""),
        'arml_mid': (12, 38, """
.e44..
e443..
e443m.
e443m.
e443m.
e432m.
e432m.
.e32m.
.e42m.
.e42m.
e432m.
e4432m
e4332m
.e322m
..mmm.
"""),
        'armr_mid': (31, 38, """
332m..
3332m.
e332m.
.e332m
.e332m
.e332m
.e332m
.e332m
..e32m
..ekkm
.e332m
.e332m
.e332m
..e2m.
...m..
"""),
        'arml_back1': (11, 38, """
..e44.
.e443.
.e443m
.e443m
.e432m
.e432m
.e42m.
.e42m.
.e42m.
e432m.
e4332m
e332m.
.mmm..
"""),
        'armr_back1': (31, 38, """
332m...
3332m..
e332m..
.e332m.
.e332m.
..e332m
..e32m.
..e32m.
..ekkkm
..e332m
..e322m
...mmm.
"""),
    },
    'W': {
        'near0': (15, 50, """
.....GNNMMMHl
.....GNNMMHl.
.....GNNMMHl.
.....GNMMHl..
.....GNMMHl..
....GNMMHl...
....GNMMHl...
...GNMMHl....
..GnnNMHl....
..GMHHHGl....
.WZZYYXXo....
oooooooo.....
"""),
        'farl0': (15, 50, """
.....GHHHHHGl
.....GHHHHGl.
.....GHHHHGl.
.....GHHHGl..
.....GHHHGl..
....GHHHGl...
....GHHHGl...
...GHHHGl....
..GMMHHGl....
..GHGGGGl....
.WYYXXXXo....
oooooooo.....
"""),
        'near1': (18, 50, """
..GNNMMMHl
...GNNMMHl
..GNNMMHl.
...GNMMHl.
..GNMMHl..
..GNMMHl..
...GNMMHl.
..GnnNMHl.
..GMHHHGl.
..WZZYYXo.
.WZZZYYXo.
ooooooooo.
"""),
        'farl1': (18, 50, """
..GHHHHHGl
...GHHHHGl
..GHHHHGl.
...GHHHGl.
..GHHHGl..
..GHHHGl..
...GHHHGl.
..GMMHHGl.
..GHGGGGl.
..WYYXXXo.
.WYYYXXXo.
ooooooooo.
"""),
        'near2': (20, 50, """
GNNMMMHl..
.GNNMMHl..
.GNNMMHl..
..GNMMHl..
..GNMMHl..
...GNMMHl.
...GNMMHl.
...GnnNMHl
...GMHHHGl
...WZZYYXo
..WZZZYYXo
.ooooooooo
"""),
        'farl2': (20, 50, """
GHHHHHGl..
.GHHHHGl..
.GHHHHGl..
..GHHHGl..
..GHHHGl..
...GHHHGl.
...GHHHGl.
...GMMHHGl
...GHGGGGl
...WYYXXXo
..WYYYXXXo
.ooooooooo
"""),
        'near3': (20, 50, """
GNNMMMHl.....
..GNNMMHl....
..GNNMMHl....
....GNMMHl...
....GNMMHl...
.....GNMMHl..
......GNMMHl.
......GnnNMHl
......GMHHHGl
......WZZYYXo
.....WZZZYYXo
....ooooooooo
"""),
        'farl3': (20, 50, """
GHHHHHGl.....
..GHHHHGl....
..GHHHHGl....
....GHHHGl...
....GHHHGl...
.....GHHHGl..
......GHHHGl.
......GMMHHGl
......GHGGGGl
......WYYXXXo
.....WYYYXXXo
....ooooooooo
"""),
        'near4': (21, 50, """
GNNMMMHl.......
..GNNMMHl......
..GNNMMHl......
....GNMMHl.....
.....GNMMHl....
......GNMMHl...
.......GnnNMl..
........GMHHGl.
.........WZYXXo
........WZYXXo.
.......WWYXXo..
.......ooooo...
"""),
        'farl4': (21, 50, """
GHHHHHGl.......
..GHHHHGl......
..GHHHHGl......
....GHHHGl.....
.....GHHHGl....
......GHHHGl...
.......GMMHHl..
........GHGGGl.
.........WYXXXo
........WYXXXo.
.......WWXXXo..
.......ooooo...
"""),
        'near5': (21, 50, """
GNNMMMHl.....
.GNNMMHl.....
.GNNMMHl.....
..GNMMHl.....
...GNMMHl....
....GNMMHl...
.....GnnNMl..
......GMHHGl.
.......WZYYXo
......WZZYYXo
......oooooo.
"""),
        'farl5': (21, 50, """
GHHHHHGl.....
.GHHHHGl.....
.GHHHHGl.....
..GHHHGl.....
...GHHHGl....
....GHHHGl...
.....GMMHHl..
......GHGGGl.
.......WYXXXo
......WYYXXXo
......oooooo.
"""),
        'near6': (20, 50, """
GNNMMMHl..
.GNNMMHl..
GNNMMHl...
.GNMMHl...
..GNMMHl..
...GNMMHl.
...GnnNMHl
...GMHHHGl
...WZZYYXo
..WZZZYYXo
.oooooooo.
"""),
        'farl6': (20, 50, """
GHHHHHGl..
.GHHHHGl..
GHHHHGl...
.GHHHGl...
..GHHHGl..
...GHHHGl.
...GMMHHGl
...GHGGGGl
...WYYXXXo
..WYYYXXXo
.oooooooo.
"""),
        'near7': (17, 50, """
...GNNMMMHl
...GNNMMHl.
...GNNMMHl.
...GNMMHl..
...GNMMHl..
...GNMMHl..
...GNMMHl..
..GnnNMHl..
..GMHHHGl..
.WZZYYXXo..
oooooooo...
"""),
        'farl7': (17, 50, """
...GHHHHHGl
...GHHHHGl.
...GHHHHGl.
...GHHHGl..
...GHHHGl..
...GHHHGl..
...GHHHGl..
..GMMHHGl..
..GHGGGGl..
.WYYXXXXo..
oooooooo...
"""),
        'hips': (19, 48, """
GNNMMMMHHHl
.GNNMMMMHHl
.GNNMMMHHl.
"""),
        'arm_mid': (23, 37, """
....eee.
...e443m
...e443m
...e443m
...e432m
...e432m
..e432m.
..e432m.
..e32m..
..e42m..
..e42m..
.e432m..
e4332m..
e4332m..
e322m...
.mmm....
"""),
        'arm_fwd1': (21, 37, """
......eee.
.....e443m
.....e443m
.....e443m
.....e432m
....e432m.
....e432m.
...e432m..
...e42m...
..e42m....
..e42m....
.e432m....
e4332m....
e332m.....
.mmm......
"""),
        'arm_fwd2': (19, 37, """
........eee.
.......e443m
.......e443m
.......e443m
......e443m.
......e432m.
.....e432m..
....e432m...
....e42m....
...e42m.....
...e42m.....
.e432m......
e4332m......
e332m.......
.mmm........
"""),
        'arm_back1': (26, 37, """
.eee.....
e433m....
e433m....
e432m....
e332m....
.e332m...
.e332m...
..e332m..
...e42m..
....e42m.
....e42m.
....e432m
...e4332m
...e322m.
....mmm..
"""),
        'arm_back2': (26, 37, """
.eee.......
e433m......
e433m......
.e432m.....
.e332m.....
..e332m....
..e332m....
....e42m...
.....e42m..
.....e42m..
.....e432m.
.....e4332m
.....e322m.
......mmm..
"""),
        'far_fwd': (14, 43, """
.....mmmm
....m322m
...m322m.
...m32m..
..mkkm...
.m332m...
m3322m...
m222m....
.mmm.....
"""),
    },
}
WALK['mae'] = {
    'S': [
        [('leg4', 24, 0), ('leg0', 17, 0), ('hips', 0, 0), ('torso', 0, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 0, 0, 47, 48), ('armr_fwd2', 0, 0), ('tuck', 0, 0), ('arml_back2', 0, 0), ('lockl', 0, 0, 36, 38), ('lockl', 0, 0, 39, 42), ('lockl', -1, 0, 43, 56), ('head', 0, 0)],
        [('leg5', 23, 0), ('leg1', 17, 0), ('hips', -1, 1), ('torso', 1, 1, 37, 42), ('torso', 0, 1, 43, 46), ('torso', -1, 1, 47, 48), ('armr_fwd1', 1, 1), ('tuck', 1, 1), ('arml_back1', 1, 1), ('lockl', 1, 1, 36, 38), ('lockl', 0, 1, 39, 42), ('lockl', 0, 1, 43, 56), ('head', 1, 1)],
        [('leg6', 23, 0), ('leg2', 17, 0), ('hips', -1, 0), ('torso', 1, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', -1, 0, 47, 48), ('armr_mid', 1, 0), ('tuck', 1, 0), ('arml_mid', 1, 0), ('lockl', 1, 0, 36, 38), ('lockl', 1, 0, 39, 42), ('lockl', 0, 0, 43, 56), ('head', 1, 0)],
        [('leg7', 23, 0), ('leg3', 17, 0), ('hips', 0, -1), ('torso', 0, -1, 37, 42), ('torso', 0, -1, 43, 46), ('torso', 0, -1, 47, 48), ('armr_back1', 0, -1), ('tuck', 0, -1), ('arml_fwd1', 0, -1), ('lockl', 0, -1, 36, 38), ('lockl', 1, -1, 39, 42), ('lockl', 1, -1, 43, 56), ('head', 0, -1)],
        [('leg4', 16, 0), ('leg0', 23, 0), ('hips', 0, 0), ('torso', 0, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 0, 0, 47, 48), ('armr_back2', 0, 0), ('tuck', 0, 0), ('arml_fwd2', 0, 0), ('lockl', 0, 0, 36, 38), ('lockl', 0, 0, 39, 42), ('lockl', 1, 0, 43, 56), ('head', 0, 0)],
        [('leg5', 17, 0), ('leg1', 23, 0), ('hips', 1, 1), ('torso', -1, 1, 37, 42), ('torso', 0, 1, 43, 46), ('torso', 1, 1, 47, 48), ('armr_back1', -1, 1), ('tuck', -1, 1), ('arml_fwd1', -1, 1), ('lockl', -1, 1, 36, 38), ('lockl', 0, 1, 39, 42), ('lockl', 0, 1, 43, 56), ('head', -1, 1)],
        [('leg6', 17, 0), ('leg2', 23, 0), ('hips', 1, 0), ('torso', -1, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 1, 0, 47, 48), ('armr_mid', -1, 0), ('tuck', -1, 0), ('arml_mid', -1, 0), ('lockl', -1, 0, 36, 38), ('lockl', -1, 0, 39, 42), ('lockl', 0, 0, 43, 56), ('head', -1, 0)],
        [('leg7', 17, 0), ('leg3', 23, 0), ('hips', 0, -1), ('torso', 0, -1, 37, 42), ('torso', 0, -1, 43, 46), ('torso', 0, -1, 47, 48), ('armr_fwd1', 0, -1), ('tuck', 0, -1), ('arml_back1', 0, -1), ('lockl', 0, -1, 36, 38), ('lockl', -1, -1, 39, 42), ('lockl', -1, -1, 43, 56), ('head', 0, -1)],
    ],
    'E': [
        [('farl4', 0, 0), ('far_fwd', 1, 0), ('hips', 0, 0), ('near0', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', 0, 0, 43, 47), ('tail', -1, 0, 48, 56), ('arm_back2', 0, 0)],
        [('farl5', 0, 0), ('far_fwd', 0, 1), ('hips', 0, 0), ('near1', 0, 0), ('torso', 0, 1), ('head', 0, 1), ('tail', 0, 1, 36, 42), ('tail', -1, 1, 43, 47), ('tail', -1, 1, 48, 56), ('arm_back1', 0, 1)],
        [('farl6', 0, 0), ('hips', 0, 0), ('near2', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', -1, 0, 43, 47), ('tail', -2, 0, 48, 56), ('arm_mid', 0, 0)],
        [('farl7', 0, 0), ('hips', 0, 0), ('near3', 0, 0), ('torso', 0, -1), ('head', 0, -1), ('tail', 0, -1, 36, 42), ('tail', 0, -1, 43, 47), ('tail', -1, -1, 48, 56), ('arm_fwd1', 0, -1)],
        [('farl0', 0, 0), ('hips', 0, 0), ('near4', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', 0, 0, 43, 47), ('tail', -1, 0, 48, 56), ('arm_fwd2', 0, 0)],
        [('farl1', 0, 0), ('hips', 0, 0), ('near5', 0, 0), ('torso', 0, 1), ('head', 0, 1), ('tail', 0, 1, 36, 42), ('tail', -1, 1, 43, 47), ('tail', -1, 1, 48, 56), ('arm_fwd1', 0, 1)],
        [('farl2', 0, 0), ('hips', 0, 0), ('near6', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', -1, 0, 43, 47), ('tail', -2, 0, 48, 56), ('arm_mid', 0, 0)],
        [('farl3', 0, 0), ('far_fwd', 0, -1), ('hips', 0, 0), ('near7', 0, 0), ('torso', 0, -1), ('head', 0, -1), ('tail', 0, -1, 36, 42), ('tail', 0, -1, 43, 47), ('tail', -1, -1, 48, 56), ('arm_back1', 0, -1)],
    ],
    'N': [
        [('arml_back1', 0, -1), ('armr_mid', 0, 1), ('leg4', 24, 0), ('leg0', 17, 0), ('hips', 0, 0), ('torso', 0, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 0, 0, 47, 48), ('head', 0, 0), ('tail', 0, 0, 36, 38), ('tail', 0, 0, 39, 42), ('tail', 1, 0, 43, 56)],
        [('arml_back1', -1, 1), ('armr_mid', -1, 2), ('leg7', 17, 0), ('leg3', 23, 0), ('hips', 1, 1), ('torso', -1, 1, 37, 42), ('torso', 0, 1, 43, 46), ('torso', 1, 1, 47, 48), ('head', -1, 1), ('tail', -1, 1, 36, 38), ('tail', 0, 1, 39, 42), ('tail', 0, 1, 43, 56)],
        [('arml_mid', -1, 0), ('armr_mid', -1, 0), ('leg6', 17, 0), ('leg2', 23, 0), ('hips', 1, 0), ('torso', -1, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 1, 0, 47, 48), ('head', -1, 0), ('tail', -1, 0, 36, 38), ('tail', -1, 0, 39, 42), ('tail', 0, 0, 43, 56)],
        [('arml_mid', 0, 0), ('armr_back1', 0, -1), ('leg5', 17, 0), ('leg1', 23, 0), ('hips', 0, -1), ('torso', 0, -1, 37, 42), ('torso', 0, -1, 43, 46), ('torso', 0, -1, 47, 48), ('head', 0, -1), ('tail', 0, -1, 36, 38), ('tail', -1, -1, 39, 42), ('tail', -1, -1, 43, 56)],
        [('arml_mid', 0, 1), ('armr_back1', 0, -1), ('leg4', 16, 0), ('leg0', 23, 0), ('hips', 0, 0), ('torso', 0, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 0, 0, 47, 48), ('head', 0, 0), ('tail', 0, 0, 36, 38), ('tail', 0, 0, 39, 42), ('tail', -1, 0, 43, 56)],
        [('arml_mid', 1, 2), ('armr_back1', 1, 1), ('leg7', 23, 0), ('leg3', 17, 0), ('hips', -1, 1), ('torso', 1, 1, 37, 42), ('torso', 0, 1, 43, 46), ('torso', -1, 1, 47, 48), ('head', 1, 1), ('tail', 1, 1, 36, 38), ('tail', 0, 1, 39, 42), ('tail', 0, 1, 43, 56)],
        [('arml_mid', 1, 0), ('armr_mid', 1, 0), ('leg6', 23, 0), ('leg2', 17, 0), ('hips', -1, 0), ('torso', 1, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', -1, 0, 47, 48), ('head', 1, 0), ('tail', 1, 0, 36, 38), ('tail', 1, 0, 39, 42), ('tail', 0, 0, 43, 56)],
        [('arml_back1', 0, -1), ('armr_mid', 0, 0), ('leg5', 23, 0), ('leg1', 17, 0), ('hips', 0, -1), ('torso', 0, -1, 37, 42), ('torso', 0, -1, 43, 46), ('torso', 0, -1, 47, 48), ('head', 0, -1), ('tail', 0, -1, 36, 38), ('tail', 1, -1, 39, 42), ('tail', 1, -1, 43, 56)],
    ],
    'W': [
        [('farl4', 0, 0), ('far_fwd', -1, 0), ('hips', 0, 0), ('near0', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', 0, 0, 43, 47), ('tail', 1, 0, 48, 56), ('arm_back2', 0, 0)],
        [('farl5', 0, 0), ('far_fwd', 0, 1), ('hips', 0, 0), ('near1', 0, 0), ('torso', 0, 1), ('head', 0, 1), ('tail', 0, 1, 36, 42), ('tail', 1, 1, 43, 47), ('tail', 1, 1, 48, 56), ('arm_back1', 0, 1)],
        [('farl6', 0, 0), ('hips', 0, 0), ('near2', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', 1, 0, 43, 47), ('tail', 2, 0, 48, 56), ('arm_mid', 0, 0)],
        [('farl7', 0, 0), ('hips', 0, 0), ('near3', 0, 0), ('torso', 0, -1), ('head', 0, -1), ('tail', 0, -1, 36, 42), ('tail', 0, -1, 43, 47), ('tail', 1, -1, 48, 56), ('arm_fwd1', 0, -1)],
        [('farl0', 0, 0), ('hips', 0, 0), ('near4', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', 0, 0, 43, 47), ('tail', 1, 0, 48, 56), ('arm_fwd2', 0, 0)],
        [('farl1', 0, 0), ('hips', 0, 0), ('near5', 0, 0), ('torso', 0, 1), ('head', 0, 1), ('tail', 0, 1, 36, 42), ('tail', 1, 1, 43, 47), ('tail', 1, 1, 48, 56), ('arm_fwd1', 0, 1)],
        [('farl2', 0, 0), ('hips', 0, 0), ('near6', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', 1, 0, 43, 47), ('tail', 2, 0, 48, 56), ('arm_mid', 0, 0)],
        [('farl3', 0, 0), ('far_fwd', 0, -1), ('hips', 0, 0), ('near7', 0, 0), ('torso', 0, -1), ('head', 0, -1), ('tail', 0, -1, 36, 42), ('tail', 0, -1, 43, 47), ('tail', 1, -1, 48, 56), ('arm_back1', 0, -1)],
    ],
}

# ======================================================================================================================
# AGNES (id agnes, about 80): small and stooped, white hair in a high bun, glasses, a purple dress with a pale collar and
# cuffs, dark shoes. Who she is at 1x: the bun, the head sunk between the shoulders, the hands folded in front.
#   height    her head is the player's own size, but it sits 10 rows lower (the crown without the bun on y26, the player's on
#             y16); with the bun she stands 43 rows, her body 16 rows under the chin where the player's has 26, and narrower
#             than her own head
#   stoop     in every facing: facing S the chin's line lies over the collar and the shoulders rise beside the jaw, no neck; side
#             on the back is ONE round from the nape over the shoulders, tucked in again under the shawl's point, and the face
#             hangs forward of the toes; from behind the round of the back stands before the ears' foot
#   head      the hair swept up to the bun from every side, a ribbon of the shawl's wool round its foot, the ears bare; grey brows,
#             lifted at the inner ends, a dark lash over a small blue eye; soft cheeks to a chin of 7 px; side on the nose is one px,
#             the lips one behind it and the chin two (the town's profile), so nothing caves in under it
#   glasses   reading glasses worn LOW, half lenses in slate with a cool glint: the eyes look out over them
#   dress     a pale collar, a sea green wool shawl whose left end crosses over the right in ONE lit edge from the neck to the elbow,
#             a gold brooch where they meet; from behind it lies round her in three soft folds. Under it today's plum dress in one
#             piece, an unbroken hem on the ground, the toes showing. The hands folded, pale cuffs
# ======================================================================================================================
_SA = {'1': SKIN_PEACH[1], '2': '#d58c74', '3': '#f3c4a2', '4': '#fde0bd'}          # the player's, a little paler and cooler
RAMPS['agnes'] = {
    'skin': dict(_SA, b=mix(_SA['3'], T('cloth', 'red', 4), 0.30), p=mix(_SA['2'], T('cloth', 'red', 2), 0.55),
                 r='#7a4434', s='#4e2a28'),                       # the skin's line, lit and shaded
    'eye': {'w': T('glass', 'glass', 3), 'g': T('cloth', 'white', 5), 'i': '#33507e', 'j': '#7fa6cc'},          # blue
    'hair': {'A': '#3d3846', 'B': '#76728a', 'C': '#a5a3b5', 'D': '#cfccd2', 'E': '#eeeae4', 'F': '#fffdf6',    # white, cool shades
             'V': '#43303a', 'e': '#a8a0ab'},
    'glasses': {'k': '#35384a'},
    'dress': {'l': '#231536', 'm': '#3a2450', 'n': '#523468', 'q': '#6f4d88', 'h': '#8d68a6'},        # today's plum
    'shawl': {'a': '#1f3a46', 'c': '#38646c', 'd': '#5f9694', 'f': '#a2cbbb'},                         # sea green wool, her second colour
    'brooch': {'u': '#ecc466', 'v': '#9a6a2c'},
    'collar': {'x': '#b7b0c4', 'y': '#f4ede0'},
    'shoes': {'W': '#1f1a26', 'X': '#332c3a', 'Y': '#4e4452', 'Z': '#7d7078'},
}
LOOKS['agnes'] = {
    'funeral': {'dress': {'l': '#141218', 'm': '#25222c', 'n': '#35313c', 'q': '#565160', 'h': '#726c7e'},        # black, the collar greyer
                'shawl': {'a': '#17151b', 'c': '#37333f', 'd': '#504b5a', 'f': '#7d7788'},                 # charcoal wool
                'brooch': {'u': '#c9c4ce', 'v': '#6a6575'}, 'collar': {'x': '#8f8a9c', 'y': '#cfc9cc'}},
}
PARTS['agnes'] = {
    'S': [
        ('neck', 19, 45, """
aaaaaaaaaaa
"""),
        ('skirt', 14, 54, """
.mqqnnnnnnnnnnnnnnml.
.mhqnnnmnnnnnmnnnnml.
.mhqnnnmnnnnnmnnnnml.
mhqqnnnmnnnnnnmnnnnml
mhqqnnnmnnnnnnnmnnnml
mqqnnnmmnnnnnnnmmnnml
mmmWZYXXlllllWZYXXlll
...ooooo.....ooooo...
"""),
        ('body', 14, 41, """
..cc.............aa..
.cfddd.........dddca.
cffddd........ddddcca
ffddd.........ddddcca
ffddddyyyyyyyyydddcca
cfdddcyyyyyyyyxfddcca
cfddddcyyyyyxfddddcca
cfddddccyuufddddddcca
cfdddddccuvfddddddcca
cfdddccfffddddcdddcca
cfdccfffdddddcddddcca
cfcfffddddddcddddccca
cffddddaaaaaaaddddcca
.accddayy4433yxaddca.
.maaaaamr222smaaaaal.
.........sss.........
"""),
        ('head', 12, 19, """
..........BBBBA..........
........BBEFFEDBA........
.......BEFFECEDDCA.......
.......EEFEDCEEDCA.......
.......BEEDCEEDDBA.......
.......BDDCCDDDCBA.......
.....BBAcffdddccaAAA.....
...BBDEFEEDDCDDEEDDCAA...
..BDEFFEEDDDCDDEEEDDDCA..
.BDEFFEEDDDCDDDEEEDDDCCA.
.EEFFEEDDDCCBCCDDEEDDCCA.
BDEFEDCCB2222222BCCDEDCBA
BDEEDCB23444433332BCDDCBA
BDEDCB23ee44433ee32BCDCBA
BDEDCBee344433333eeBCDCBA
BDDCB334444433333332BCDBA
r33CB3VVVV34343VVVV3BC22s
r32CB3VgiV34343VgiV3BC22s
r322B3wjj3334333jjw3B222s
r4322kkkkkkkkkkkkkkk222s.
.rrr2kwgwwk343kwgwwk2sss.
....r3kkkk33423kkkk2s....
....r3bb3p33333p3bb2s....
.....r3333ppppp3322s.....
......r23333333322s......
.......ss2233322ss.......
.........sssssss.........
"""),
    ],
    'E': [
        ('neck', 19, 42, """
ss2.........
..s22.......
...s2222....
....222222..
........22ss
"""),
        ('skirt', 14, 54, """
..qqnnnnnnnnnnnnnml.
.mhqqnaaaannnmnnnml.
.mhqqnnnmnnnnmnnnml.
.mhqqnnnmnnnnmnnnml.
mhqqnnnmnnnnnmnnnnml
mqqnnnmmnnnnnmmnnnml
mmmmmmWXXllllWZZYXXo
......oooo...ooooooo
"""),
        ('body', 13, 40, """
....cccc.............
..ccfdccc............
..cffddyyx...........
.cfffddddyyx.........
.fffddddddyyyyx......
cffddddddddyyyyyxa...
cffddddddddddfyxfda..
cffdddcddddddddfdda..
cffddcfdddddddddfda..
cffddcfddddddddfcnl..
cfdddcfdddddddffcnml.
.cfddcfdddddddfcqnnml
.cfddcfdddfcqnnyx432s
..acddcdddfcnnmyx321s
..maacccccaannmlllsss
"""),
        ('head', 12, 19, """
.......BBBBA............
.....BBEFFEDBA..........
....BEFFECEDDCA.........
....EEFEDCEEDCA.........
....BEEDCEEDDBA.........
....BDDCCDDDCBA.........
....BBcffdddcaAAAAA.....
...BBDEDCCDEEEDDDCAA....
..BDEEDDCDEFFEEDDDDCA...
.BDEEDDCDEFFEEEDDDDCCA..
.EEEDDCDDEFFEEDDDCCB2s..
BDEEDCDDEEFEEDDCCB234s..
BDEDDCDDEEEEDDCB233444s.
BDEDCCDDEEEDDCB2334444s.
BDDDCCDEEEDDCB2333eee4s.
BDDCCDDEEDDCB333333444s.
.BDCCDDEDCB343333VVVV4s.
.BCCDDDDCB3423333VgiV4s.
..BCDDDCCB34233333wjj3s.
...BCDDCBA322kkkkkkkkk3s
....BCCBA22333333kwgwk3s
.....BBA1223333333kkk3s.
.......ss22233bb33333ps.
..........222333333pps..
...........2222333333s..
.............sss3332s...
................ssss....
"""),
    ],
    'N': [
        ('head', 12, 21, """
.........BBBBBAA.........
.......BBEFFEDDCAA.......
......BEFFEDCDEDDCA......
......EEFEDCDEFEDCA......
.....BBEEDCDEFEDCBAA.....
...BBDBDEDCDEDDCBADCAA...
..BDEDBcffdddccaADDDCCA..
.BDEFECCCCBBBBBBBDEDDCCA.
.EEFFEDCCCCDDDCCCCDEEDCA.
BDEFFEDCDDEEEDDCCDDDDDCCA
BDEFEDCCDDEFEDDDCCDDDDCCA
BDEEDCCDDDEFEDDDDCCDDCCBA
BDEDDCCDDDEEEDDDDCCDDCCBA
BDDDCCDDDDEEDDDDDCCCDCCBA
r33DCCDDDDDEDDDDDDCCCD22s
r32DCCCDDDDDDDDDDCCCCC22s
r222CBCCCDDDDDDCCCBBC222s
.r22CBBCCCCDDCCCCBBBC22s.
..rrrBBBBBCCCCCBBBBBsss..
.....BBBBBBBBBBBBBBB.....
"""),
        ('skirt', 14, 53, """
..qnnnnnnnnnnnnnnnl..
.mqnnnnnnnnnnnnnnnml.
.mhqnnnmnnnnnnmnnnml.
.mhqnnnmnnnnnnmnnnml.
mhqqnnnmnnnnnnnmnnnml
mhqnnnnmnnnnnnnmnnnml
mqqnnnmmnnnnnnnmmnnml
mmmWYXXWlllllWYXXWlll
...ooooo.....ooooo...
"""),
        ('body', 14, 38, """
.....cddddddddca.....
....cffdddddddcca....
..cffffdddddddddcca..
.cffffdddddddddddcca.
cfffddddddddddddddcca
cffdddcddddddddcdddca
cffddcfddddddddcddcca
cffddcfdddddcdddcdcca
cfddcffdddddcfdddcdca
cfddcffddddddcfddcdca
cfddcffddddddcfdddcca
cfdccfdddddddcfdddcca
acfdcfddddddddcfddcca
macccfddddddddcfddcal
mqaaacfddddddddcccaml
.mqnnaacffddddcaanml.
.mqnnnnaaaaaaannnnml.
"""),
    ],
    'W': [
        ('neck', 18, 42, """
.........2ss
........22s.
....2222s...
..222222....
ss22........
"""),
        ('skirt', 16, 54, """
mnnnnnnnnnnnnnnnml..
.mqqnnnmnnnaaaannml.
.mhqnnnmnnnnmnnnnml.
.mhqnnnmnnnnnmnnnml.
mhqqnnnmnnnnnmnnnnml
mqqnnnmmnnnnnmmnnnml
WZZYYXllllWXXlllllll
ooooooo...oooo......
"""),
        ('body', 16, 40, """
.............dcca....
............fddddca..
...........yxfdddca..
.........yyxfddddcca.
......yyyyxfdddddcca.
...cfyyyyxfddddddddca
..cffxyyfdddddddddcca
..cfdfdddddddddcdddca
..cfdddddddddddcfddca
..mnffdddddddddcfddca
.mqnffdddddddddcfddca
mqnnffdddddddcfddcca.
r443yxnqffddddcfddca.
r332yxnnccdddddcdca..
sssllmnnaacccccaaal..
"""),
        ('head', 14, 19, """
............BBBBA.......
..........BBEFFEDBA.....
.........BEFFEDCDDCA....
.........EEFEDCDDCCA....
.........BEEDDCDDCBA....
.........BDDCDDCDCBA....
.....BBBBBcffdddcaAA....
....BBDEFFEDDDCCDCDAA...
...BDEFFFEEDDDCDDDDCCA..
..BDEFFFEEDDDDCDDDDDCCA.
..r3BDEFFEEDDDDCDDDDCCA.
..r443BCDEEEEDDDCDDDDCBA
.r444433BCDEEEDDDCDDDCBA
.r4444333BCDEEDDDDCDDCBA
.r4eee4333BCDEEDDCCDDCBA
.r444433333BCDEDDDCCDCBA
.r4VVVV333343BCDDDCCDCA.
.r4VgiV3333243BCDDDCCBA.
.r3jjw333333243BCDDCBA..
r3kkkkkkkkk3222ABCDCA...
r3kgwwk333333322ABCCA...
.r3kkk33333333322AAA....
.rp33333bb333222ss......
..rpp33333333222s.......
..r333333333222s........
...r33322sss............
....ssss................
"""),
    ],
}
VARIANTS['agnes'] = {
    'S': {
        'blink': (18, 35, """
3333.....3333
VVVV.....VVVV
3333.....3333
"""),
        'body_b': (14, 42, """
..cc.............aa..
.cfddd.........dddca.
cffddd........ddddcca
ffddd.........ddddcca
ffddddyyyyyyyyydddcca
cfdddcyyyyyyyyxfddcca
cfddddcyyyyyxfddddcca
cfddddccyuufddddddcca
cfdddccfffddddcdddcca
cfdccfffdddddcddddcca
cfcfffddddddcddddccca
cffddddaaaaaaaddddcca
.accddayy4433yxaddca.
.maaaaamr222smaaaaal.
.........sss.........
"""),
        'body_c': (14, 42, """
..cc.............aa..
.cfddd.........dddca.
cffddd........ddddcca
ffddd.........ddddcca
ffddddyyyyyyyyydddcca
cfdddcyyyyyyyyxfddcca
cfddddcyyyyyxfddddcca
cfddddccyuufddddddcca
cfdddddccuvfddddddcca
cfdddccfffddddcdddcca
cfdccfffdddddcddddcca
cfcfffddddddcddddccca
cffddddaaaaaaaddddcca
.accddayy4433yxaddca.
.maaaaamr222smaaaaal.
.........sss.........
"""),
    },
    'E': {
        'blink': (29, 35, """
3333
VVVV
3333
"""),
        'body_b': (13, 41, """
....cccc.............
..ccfdccc............
..cffddyyx...........
.cfffddddyyx.........
.fffddddddyyyyx......
cffddddddddyyyyyxa...
cffddddddddddfyxfda..
cffdddcddddddddfdda..
cffddcfdddddddddfda..
cfdddcfdddddddffcnml.
.cfddcfdddddddfcqnnml
.cfddcfdddfcqnnyx432s
..acddcdddfcnnmyx321s
..maacccccaannmlllsss
"""),
        'body_c': (13, 41, """
....cccc.............
..ccfdccc............
..cffddyyx...........
.cfffddddyyx.........
.fffddddddyyyyx......
cffddddddddyyyyyxa...
cffddddddddddfyxfda..
cffdddcddddddddfdda..
cffddcfdddddddddfda..
cffddcfddddddddfcnl..
cfdddcfdddddddffcnml.
.cfddcfdddddddfcqnnml
.cfddcfdddfcqnnyx432s
..acddcdddfcnnmyx321s
..maacccccaannmlllsss
"""),
    },
    'N': {
        'body_b': (14, 39, """
.....cddddddddca.....
....cffdddddddcca....
..cffffdddddddddcca..
.cffffdddddddddddcca.
cfffddddddddddddddcca
cffdddcddddddddcdddca
cffddcfddddddddcddcca
cffddcfdddddcdddcdcca
cfddcffdddddcfdddcdca
cfddcffddddddcfddcdca
cfddcffddddddcfdddcca
acfdcfddddddddcfddcca
macccfddddddddcfddcal
mqaaacfddddddddcccaml
.mqnnaacffddddcaanml.
.mqnnnnaaaaaaannnnml.
"""),
        'body_c': (14, 39, """
.....cddddddddca.....
....cffdddddddcca....
..cffffdddddddddcca..
.cffffdddddddddddcca.
cfffddddddddddddddcca
cffdddcddddddddcdddca
cffddcfddddddddcddcca
cffddcfdddddcdddcdcca
cfddcffdddddcfdddcdca
cfddcffddddddcfddcdca
cfddcffddddddcfdddcca
cfdccfdddddddcfdddcca
acfdcfddddddddcfddcca
macccfddddddddcfddcal
mqaaacfddddddddcccaml
.mqnnaacffddddcaanml.
.mqnnnnaaaaaaannnnml.
"""),
    },
    'W': {
        'blink': (17, 35, """
3333
VVVV
3333
"""),
        'body_b': (16, 41, """
.............dcca....
............fddddca..
...........yxfdddca..
.........yyxfddddcca.
......yyyyxfdddddcca.
...cfyyyyxfddddddddca
..cffxyyfdddddddddcca
..cfdfdddddddddcdddca
..cfdddddddddddcfddca
.mqnffdddddddddcfddca
mqnnffdddddddcfddcca.
r443yxnqffddddcfddca.
r332yxnnccdddddcdca..
sssllmnnaacccccaaal..
"""),
        'body_c': (16, 41, """
.............dcca....
............fddddca..
...........yxfdddca..
.........yyxfddddcca.
......yyyyxfdddddcca.
...cfyyyyxfddddddddca
..cffxyyfdddddddddcca
..cfdfdddddddddcdddca
..cfdddddddddddcfddca
..mnffdddddddddcfddca
.mqnffdddddddddcfddca
mqnnffdddddddcfddcca.
r443yxnqffddddcfddca.
r332yxnnccdddddcdca..
sssllmnnaacccccaaal..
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
# the walk: slow short steps, 8 frames a second. The hands stay folded, the body and the head dip on each step together. The hem is
# one unbroken line and swings a px to the side of the step; under it only the toes. S and N: a planted foot comes back a row a
# frame and the lifted one is under the skirt; side on a planted shoe goes back 2.4 px a frame (Caitlyn's 3) and the hem is pushed out by the knee
STEPS['agnes'] = {
    'S': {
        'skirt_rest': (14, 54, """
.mqqnnnnnnnnnnnnnnml.
.mhqnnnmnnnnnmnnnnml.
.mhqnnnmnnnnnmnnnnml.
mhqqnnnmnnnnnnmnnnnml
mhqqnnnmnnnnnnnmnnnml
mmmmmmlllllllllllllll
"""),
        'skirt_l': (13, 54, """
..mqqnnnnnnnnnnnnnnml.
..mhqqnnnmnnnnmnnnnml.
.mhqqqnnnmnnnnmnnnnml.
.mhhqqnnnmnnnnnmnnnnml
mhhqqqnnnmnnnnnmnnnnml
mmmmmmmlllllllllllllll
"""),
        'skirt_r': (14, 54, """
.mqqnnnnnnnnnnnnnnml..
.mqnnnmnnnnmqqnnnnml..
.mqnnnmnnnnmqhqnnnnml.
mqnnnnmnnnnmqhqqnnnml.
mqnnnnmnnnnnmqhqqnnnml
mmmmmmllllllllllllllll
"""),
        'shoe_toe': (0, 58, """
.WWWW.
WZYYXo
oooooo
"""),
        'shoe_tip': (0, 58, """
WZYYXo
oooooo
"""),
    },
    'E': {
        'skirt_rest': (15, 54, """
.qqnnnnnnnnnnnnnml.
mhqqnaaaannnmnnnml.
mhqqnnnmnnnnmnnnml.
mhqqnnnmnnnnmnnnml.
mhqqnnnmnnnnnmnnnml
mmmmmmlllllllllllll
"""),
        'skirt_step': (14, 54, """
..qqnnnnnnnnnnnnnml...
.mhqqnaaaannnmnnnml...
.mhqqnnnmnnnnmqnnnml..
mhqqnnnmnnnnnmqnnnml..
mhqqnnnmnnnnnnmqnnnml.
mmmmmmllllllllllllllll
"""),
        'near_heel': (0, 57, """
.WZYXXo.
.WZYXXo.
WZYXXXXo
WZZYYoo.
ooooo...
"""),
        'far_heel': (0, 57, """
.oXXWWo.
.oXXWWo.
oXXWWWWo
oXXXXoo.
ooooo...
"""),
        'near_flat': (0, 57, """
WZYXXo..
WZYXXo..
WZYXXXo.
WZZYYXXo
oooooooo
"""),
        'far_flat': (0, 57, """
oXXWWo..
oXXWWo..
oXXWWWo.
oXXXXWWo
oooooooo
"""),
        'near_toe': (0, 57, """
WZYXo...
WZYXo...
WZZYXo..
.WZYYXo.
..ooooo.
"""),
        'far_toe': (0, 57, """
oXXWo...
oXXWo...
oXXXWo..
.oXXXWo.
..ooooo.
"""),
        'near_pass': (0, 59, """
WZYXXo..
WZYYXXo.
ooooooo.
"""),
        'far_pass': (0, 59, """
oXXWWo..
oXXXWWo.
ooooooo.
"""),
    },
    'N': {
        'skirt_rest': (14, 53, """
..qnnnnnnnnnnnnnnnl..
.mqnnnnnnnnnnnnnnnml.
.mhqnnnmnnnnnnmnnnml.
.mhqnnnmnnnnnnmnnnml.
mhqqnnnmnnnnnnnmnnnml
mhqnnnnmnnnnnnnmnnnml
mmmmmmlllllllllllllll
"""),
        'skirt_l': (13, 53, """
...qnnnnnnnnnnnnnnnl..
..mqnnnnnnnnnnnnnnnml.
..mhqqnnnmnnnnmnnnnml.
.mhqqqnnnmnnnnmnnnnml.
.mhhqqnnnmnnnnnmnnnnml
mhhqqqnnnmnnnnnmnnnnml
mmmmmmmlllllllllllllll
"""),
        'skirt_r': (14, 53, """
..qnnnnnnnnnnnnnnnl...
.mqnnnnnnnnnnnnnnnml..
.mqnnnmnnnnmqqnnnnml..
.mqnnnmnnnnmqhqnnnnml.
mqnnnnmnnnnmqhqqnnnml.
mqnnnnmnnnnnmqhqqnnnml
mmmmmmllllllllllllllll
"""),
        'shoe_toe': (0, 58, """
.WWWW.
WYXXXo
oooooo
"""),
        'shoe_tip': (0, 58, """
WYXXXo
oooooo
"""),
    },
    'W': {
        'skirt_rest': (16, 54, """
mnnnnnnnnnnnnnnnml.
.mqqnnnmnnnaaaannml
.mhqnnnmnnnnmnnnnml
.mhqnnnmnnnnnmnnnml
mhqqnnnmnnnnnmnnnml
mmmmmmlllllllllllll
"""),
        'skirt_step': (14, 54, """
..mnnnnnnnnnnnnnnnml..
...mqqnnnmnnnaaaannml.
..mhqqnnnmnnnnmnnnnml.
..mhhqqnnnmnnnnmnnnnml
.mhqqqnnnmnnnnnmnnnnml
mmmmmmmlllllllllllllll
"""),
        'near_heel': (0, 57, """
.WZYXXo.
.WZYXXo.
WZYXXXXo
.ooZZYYo
...ooooo
"""),
        'far_heel': (0, 57, """
.oXXWWo.
.oXXWWo.
oXXWWWWo
.ooXXXXo
...ooooo
"""),
        'near_flat': (0, 57, """
..WZYXXo
..WZYXXo
.WZYXXXo
WZZYYXXo
oooooooo
"""),
        'far_flat': (0, 57, """
..oXXWWo
..oXXWWo
.oXXWWWo
oXXXXWWo
oooooooo
"""),
        'near_toe': (0, 57, """
...WZYXo
...WZYXo
..WZZYXo
.WZYYXo.
.ooooo..
"""),
        'far_toe': (0, 57, """
...oXXWo
...oXXWo
..oXXXWo
.oXXXWo.
.ooooo..
"""),
        'near_pass': (0, 59, """
..WZYXXo
.WZYYXXo
.ooooooo
"""),
        'far_pass': (0, 59, """
..oXXWWo
.oXXXWWo
.ooooooo
"""),
    },
}
WALK['agnes'] = {
    'S': [
        [('neck', 0, 0), ('shoe_toe', 17, 2), ('shoe_tip', 27, 1), ('skirt_l', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', -1, 1), ('shoe_tip', 17, 2), ('shoe_tip', 27, 1), ('skirt_l', -1, 1), ('body', -1, 1), ('head', -1, 1)],
        [('neck', -1, 0), ('shoe_tip', 17, 2), ('shoe_tip', 27, 1), ('skirt_rest', -1, 0), ('body', -1, 0), ('head', -1, 0)],
        [('neck', 0, 0), ('shoe_tip', 17, 1), ('shoe_tip', 27, 2), ('skirt_r', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 0), ('shoe_tip', 17, 1), ('shoe_toe', 27, 2), ('skirt_r', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 1, 1), ('shoe_tip', 17, 1), ('shoe_tip', 27, 2), ('skirt_r', 1, 1), ('body', 1, 1), ('head', 1, 1)],
        [('neck', 1, 0), ('shoe_tip', 17, 1), ('shoe_tip', 27, 2), ('skirt_rest', 1, 0), ('body', 1, 0), ('head', 1, 0)],
        [('neck', 0, 0), ('shoe_tip', 17, 2), ('shoe_tip', 27, 1), ('skirt_l', 0, 0), ('body', 0, 0), ('head', 0, 0)],
    ],
    'E': [
        [('neck', 0, 0), ('far_toe', 16, 0), ('near_heel', 25, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 1), ('far_toe', 18, 0), ('near_flat', 23, 0), ('skirt_rest', 0, 1), ('body', 0, 1), ('head', 0, 1)],
        [('neck', 0, 0), ('far_pass', 20, 0), ('near_flat', 20, 0), ('skirt_rest', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 0), ('far_heel', 24, 0), ('near_flat', 18, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 0), ('far_heel', 26, 0), ('near_toe', 15, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 1), ('far_flat', 24, 0), ('near_toe', 17, 0), ('skirt_rest', 0, 1), ('body', 0, 1), ('head', 0, 1)],
        [('neck', 0, 0), ('far_flat', 21, 0), ('near_pass', 19, 0), ('skirt_rest', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 0), ('far_flat', 19, 0), ('near_heel', 23, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
    ],
    'N': [
        [('head', 0, 0), ('shoe_toe', 17, 2), ('shoe_tip', 27, 1), ('skirt_l', 0, 0), ('body', 0, 0)],
        [('head', 1, 1), ('shoe_tip', 17, 2), ('shoe_tip', 27, 1), ('skirt_l', 1, 1), ('body', 1, 1)],
        [('head', 1, 0), ('shoe_tip', 17, 1), ('shoe_tip', 27, 2), ('skirt_rest', 1, 0), ('body', 1, 0)],
        [('head', 0, 0), ('shoe_tip', 17, 1), ('shoe_tip', 27, 2), ('skirt_r', 0, 0), ('body', 0, 0)],
        [('head', 0, 0), ('shoe_tip', 17, 1), ('shoe_toe', 27, 2), ('skirt_r', 0, 0), ('body', 0, 0)],
        [('head', -1, 1), ('shoe_tip', 17, 1), ('shoe_tip', 27, 2), ('skirt_r', -1, 1), ('body', -1, 1)],
        [('head', -1, 0), ('shoe_tip', 17, 2), ('shoe_tip', 27, 1), ('skirt_rest', -1, 0), ('body', -1, 0)],
        [('head', 0, 0), ('shoe_tip', 17, 2), ('shoe_tip', 27, 1), ('skirt_l', 0, 0), ('body', 0, 0)],
    ],
    'W': [
        [('neck', 0, 0), ('far_toe', 26, 0), ('near_heel', 17, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 1), ('far_toe', 24, 0), ('near_flat', 19, 0), ('skirt_rest', 0, 1), ('body', 0, 1), ('head', 0, 1)],
        [('neck', 0, 0), ('far_pass', 22, 0), ('near_flat', 22, 0), ('skirt_rest', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 0), ('far_heel', 18, 0), ('near_flat', 24, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 0), ('far_heel', 16, 0), ('near_toe', 27, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 1), ('far_flat', 18, 0), ('near_toe', 25, 0), ('skirt_rest', 0, 1), ('body', 0, 1), ('head', 0, 1)],
        [('neck', 0, 0), ('far_flat', 21, 0), ('near_pass', 23, 0), ('skirt_rest', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 0), ('far_flat', 23, 0), ('near_heel', 19, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
    ],
}
