"""The townsfolk redrawn at her density (P3 of the reset), round 3: the people of the first evening on the women's side,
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
#   head      a round, full-cheeked face (17 px across the cheeks, two more than the player's, on the same head height);
#             the hair parted in the middle and swept off the forehead, the crown rounded at both corners, each lock with its
#             own shine at its own height. A one-sided smile, one brow line, the eyes grey (clearly not the player's green)
#   glasses   two square rings, 6 x 5, the top rim and the sides black, the lower rim a step lighter so the eyes are not
#             ringed; three px of skin between them under a one-row bridge; the arm runs back into the hair side on
#   lengths   to the hips, parted by the shoulders: the most of it down her back, one lock on each side forward over the tank (from
#             the side the near one lies in front of the arm). The pink comes in lock by lock at staggered heights with a peach
#             px between, and every lock ends in a point clear of the next
#   body      her own stance: the thumb of her LEFT hand in her belt, the elbow out with grass inside it, the right arm hanging
#             with a black hair tie; the weight on her left leg, the right one out to the side. A modest scoop with wide straps,
#             a brown belt with a brass buckle, rolled cuffs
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
    'wool': {'I': '#17151b', 'O': '#26232d', 'P': '#3a3743', 'S': '#716d80'},                # the funeral's cardigan
    'shoes': {'W': T('cloth', 'white', 1), 'X': T('cloth', 'white', 2), 'Y': T('cloth', 'white', 3), 'Z': T('cloth', 'white', 5)},
}
LOOKS['mae'] = {
    # the funeral: black over black, so every piece keeps a light left edge and the trousers sit a value over the top
    'funeral': {'top': {'Q': '#141218', 'R': '#1d1b23', 'T': '#292731', 'U': '#5d596a'},
                'jeans': {'l': '#17151b', 'G': '#1f1d26', 'H': '#35323e', 'M': '#4d4957', 'N': '#7f7a8c', 'n': '#8f8a9c'},
                'belt': {'a': '#17151a', 'c': '#4a4654', 'd': '#b9b4bd'},
                'shoes': {'W': '#17151b', 'X': '#26232c', 'Y': '#383440', 'Z': '#6a6575'}},
}
DRESS['mae'] = {
    # a look's extra clothes: 'over' lies on the torso (and moves with it), 'sleeve' turns the arms' skin to wool down to the
    # hair tie or, on an arm without one, to the hand: its last rows, or from the frame row given in 'hand'
    'funeral': {'over': {
        'S': (15, 37, """
...OPS............
...OPS.......SPI..
...OPS.......SPOI.
...OPPS.....SPOI..
...OPPS.....SPOI..
...OPPS.....SPI...
...OPPS....SPPI...
....OPPS...SPI....
....OPPS...SPOI...
...OPPPS...SPPI...
...OPPPS...SPPOI..
..OPPPPS...SPPOI..
..OPPPPS...SPPPOI.
.OPPPPPO..SPPPPOI.
.OPPPPPO..SPPPPOI.
OPPOPPOI..SPPOPPOI
IIIIIIII..IIIIIIII
"""),
        'E': (16, 38, """
..OPPPPPPS...
..OPPPPPPS...
..OPPPPPPPS..
..OPPPPPPPS..
..OPPPPPPPS..
...OPPPPPPS..
...OPPPPPPS..
...OPPPPPPS..
...OPPPPPPS..
..OPPPPPPPS..
..OPPPPPPPS..
..OPPPPPPPPS.
.OPPPPPPPPPS.
.OPPOPPPPPPSI
OPPPOPPPPPPSI
OPPPOPPPPPPSI
IIIIIIIIIIIII
"""),
        'N': (16, 38, """
..OSSPPPPPPPPOI..
..OSSPPPPPPPPOI..
..OSPPPPPPPPPOI..
..OSPPPPPPPPOI...
..OSPPPPPPPPOI...
..OSPPPPPPPPOI...
...OSPPPPPPOI....
...OSPPPPPPOI....
..OSPPPPPPPPOI...
..OSPPPPPPPPPOI..
.OSPPPPPPPPPPOI..
.OSPPPPOPPPPPPOI.
.OSPPPPOPPPPPPPOI
OSPPPPPIPPPPPPPOI
OSPPPPPIPPPPPPPOI
IIIIIIIIIIIIIIIII
"""),
        'W': (21, 38, """
...SPPPPOI...
...SPPPPOI...
..SPPPPPOI...
..SPPPPPOI...
..SPPPPPOI...
..SPPPPOI....
..SPPPPOI....
..SPPPPPOI...
..SPPPPPOI...
.SPPPPPPOI...
.SPPPPPPOI...
.SPPPPPPPOI..
.SPPPPPPPOI..
SPPPOPPPPPOI.
SPPPOPPPPPPOI
OPPPOPPPPPPOI
IIIIIIIIIIIII
"""),
    }, 'sleeve': {'4': 'S', '3': 'P', '2': 'O', '1': 'I', 'e': 'O', 'm': 'I'},
        'hand': {'S': {'armr': 49, 'armr_b': 49}, 'N': {'arml': 60, 'arml_b': 60}, 'W': {'arm': 47, 'arm_b': 47}}},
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
RUT443332TTR.
RUT443332TTRR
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
        ('lockr', 28, 37, """
ACDEEDDA
ACDEEDA.
ACDEDA..
BDhDA...
shhhA...
suhr....
suur....
suur....
suvr....
suvr....
sutr....
.str....
..r.....
"""),
        ('armr', 28, 38, """
......mm....
......32m...
.....332m...
.....e332m..
......e432m.
.......e432m
.......e432m
......e4322m
....e43322m.
..e43332mm..
e433322m....
e43322m.....
e3232m......
.mmmm.......
"""),
        ('arml', 11, 38, """
.e44..
e4433.
e4433m
e4432m
e4432m
e4432m
.e432m
.e432m
.ekkkm
.e432m
e4332m
e4332m
e4332m
.m322m
..mmm.
"""),
        ('lockl', 13, 37, """
BEFEDCA..
.BEFEDA..
..BFEDCA.
...BEDhA.
...BDhhA.
...shuhr.
...suuhr.
...suhur.
...suhur.
...suvur.
...suvtr.
....suvtr
....suutr
....sutr.
.....sutr
.....str.
......rr.
"""),
        ('head', 12, 16, """
.........BVVVBBAA.......
.....BVVEFFECDEEBAA.....
...VCDEFFEDCBDEFEDCAA...
..CDEFFEEDCDBCEFFEEDBA..
.CDEFEEDCDEEBCEFFEDCCBA.
.VEFFEDCDEFDBCDFFEDCCBA.
VDEFEDCDEFEB2BDEFEDCDCBA
BEFEDCDEFEB332BEFEDCDCBA
BEEDCDEFEB34332BEFDCDCBA
BEDCDEDB344433332BEDCDBA
BDDCDCBVVV444333VVVBBDBA
BDDCDkkkkkk333kkkkkkBDCA
BDDCBkwgiwkkkkkwgiwkBDCA
BDCCBkwiiwk343kwiiwkBDCA
BDDCBk3jj3k343k3jj3kBCCA
.BDCB3KKKK33423KKKK3BCA.
.BDCB3bbb333333pbbb2BCA.
.BDCB23333LLLLp33332BDA.
BEDCAe2333322233322eACDA
BEDDCAem333333332mmBCDDA
BEEDDCAmmmmmmmmmmmABCDEA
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
........VVBBBBBAA.......
......VVDEFFEDDEDBA.....
....VVDEFFEDCDEEDDBA....
...VDEFFEEDCDEFFEDDCA...
..VDEFFEEDCDEFFFEDCCA...
.EDEFFEDCDEFFEDCDEDBA...
.EDEFEDCDEFFEDCDEEDB3m..
VDEFEDCDEFEEDCDEEDB34m..
BDEEEDCDEEEDCCDEDB344m..
BDEEDCCDEEEDCCDDBVVV4m..
BDEEDCCDEEDDCCDB33444m..
BDEDDCCDEEDCCB33kkkkk3m.
BDDDDCCDEDCBkkkkkwgik3m.
BDDDCCDDEDCB3333kwijk33m
BDDDCCDDDDCA3333k3jjk33m
.BDDCCDDEDCA33333KKK33m.
.BDDCCDEEDCB3bbb3333LLm.
.BEDDCDEEDCB23bb333pLm..
.BEEDCDEEDCAm2233333m...
BEEEDCDEEDCAm2211mmmmm..
BEEEDDCDEDCAmm2211m.....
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
.eeee...
e4433m..
e4433m..
e4432m..
e4432m..
.e432m..
.e432m..
.e432m..
..e432m.
..ekkkm.
..e432m.
..e4332m
..e4332m
..e4332m
...m322m
....mmm.
"""),
        ('lock', 19, 37, """
BDEEDCA.
.BEFDCA.
..BEEDA.
...BEDhA
...BDhhA
...shuhr
...suuhr
...suutr
....suur
....suvr
....sutr
.....str
......r.
"""),
    ],
    'N': [
        ('arml', 9, 38, """
...e443..
..e4433..
..e4433m.
.e4433m..
.e443m...
e4432m...
e4332m...
.e3322mm.
..mm2211m
....mmmmm
"""),
        ('armr', 32, 37, """
mmmm..
3322m.
33322m
33322m
e3322m
e3322m
.e322m
.e322m
.e322m
.ekkkm
.e322m
e3322m
e3322m
e3322m
.m222m
..mmm.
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
..m333UTTTTTR
.e4333UUTTTTR
e43333TTTTTTR
e433UUTTTTTTR
RUUUTTTTTTTRQ
RUUTTUTTTTTRQ
.RUUTTTTTTRQ.
..RUTTTTTTRQ.
..RUUTTTTRRQ.
..RUUTTTTRRQ.
.RUUUTTTTRRQ.
.adcaaacaaaa.
"""),
        ('head', 15, 16, """
.......VVVBBBBAA.......
.....VVDEFFEDDCDBA.....
....VDEFFFEDCDEDDCAA...
...VDEFFEEDCDEEEDDCCA..
..VDEFFEEDCDEFFEDDCCBA.
..VBDEFEDCDEFFFEDCDDCA.
..e4BDEFEDCDEFFEDCDEDBA
..e44BDEEDCDEFEDCDEEDBA
..4444BDEEDCDEEDCDEEDBA
..e4VVVBDEDCDEEDCDEEDBA
..e44433BDDCDEEDCDDEDBA
.e4kkkkk33BCDEEDCDDEDBA
.e4kigwkkkkkBCDEDCCDDBA
e44kjiwk3333BDDDCCDDDBA
e43kjj3k3333ABDDDCCDDBA
.e43KKK33333ABDEDCCDBA.
.eLp3333bbb33BDEEDCCBA.
..eL3333bb332BDEEDCDBA.
...e43333222mACDEEDCBA.
...mmmm3221ABCDEEDDCBA.
.....m3221ABCDEEEEDCBA.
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
        ('arm', 22, 37, """
.eeee.....
e4433m....
e44332m...
.e44332m..
..e4433m..
...e4433m.
....e4432m
....e4332m
...e4332m.
..e4332m..
.e4332m...
.e3322m...
..mmmm....
"""),
        ('lock', 21, 37, """
...BDEEDA
..BEEDCA.
.BEEDA...
BEDhA....
BDhhA....
shuhr....
suuhr....
suuvr....
suvr.....
suur.....
str......
.rr......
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
        'armr_b': (28, 38, """
......mm....
......32m...
.....332m...
.....e332m..
.....e332m..
......e432m.
.......e432m
.......e432m
......e4322m
....e4332mm.
e433332mm...
e43322m.....
e3232m......
.mmmm.......
"""),
        'lockl_b': (13, 37, """
BEFEDCA..
.BEFEDA..
..BFEDCA.
...BEDhA.
...BDhhA.
...shuhr.
...shuhr.
...suuhr.
...suhur.
...suhur.
...suvur.
...suvtr.
....suvtr
....suutr
....sutr.
.....sutr
.....str.
......rr.
"""),
        'lockr_b': (28, 37, """
ACDEEDDA
ACDEEDA.
ACDEDA..
BDhDA...
shhhA...
shhhA...
suhr....
suur....
suur....
suvr....
suvr....
sutr....
.str....
..r.....
"""),
    },
    'E': {
        'blink': (28, 28, """
333
AAA
333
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
        'lock_b': (19, 37, """
BDEEDCA.
.BEFDCA.
..BEEDA.
...BEDhA
...BDhhA
...BDhhA
...shuhr
...suuhr
...suutr
....suur
....suvr
....sutr
.....str
......r.
"""),
    },
    'N': {
        'arml_b': (9, 38, """
...e443.
..e4433.
..e4433m
.e4433m.
.e443m..
e4432m..
e4432m..
e4332m..
.em322mm
...m221m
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
        'blink': (19, 28, """
333
AAA
333
"""),
        'arm_b': (22, 37, """
.eeee.....
e4433m....
e44332m...
.e44332m..
..e4433m..
...e4433m.
....e4432m
....e4432m
...e44332m
...e4332m.
.e44332m..
.e3322m...
..mmmm....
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
        'lock_b': (21, 37, """
...BDEEDA
..BEEDCA.
.BEEDA...
BEDhA....
BDhhA....
BDhhA....
shuhr....
suuhr....
suuvr....
suvr.....
suur.....
str......
.rr......
"""),
    },
}
# the breath: frame 1 the hanging arm settles a row and the elbow of the other sinks; frame 2 the lengths follow a row lower
IDLE['mae'] = {
    'S': {1: {'arml': ('arml', 0, 1), 'armr': ('armr_b', 0, 0)},
          2: {'arml': ('arml', 0, 1), 'armr': ('armr_b', 0, 0), 'lockl': ('lockl_b', 0, 0), 'lockr': ('lockr_b', 0, 0)}, 3: 'blink'},
    'E': {1: {'arm': ('arm', 0, 1)}, 2: {'arm': ('arm', 0, 1), 'tail': ('tail_b', 0, 0), 'lock': ('lock_b', 0, 0)}, 3: 'blink'},
    'N': {1: {'armr': ('armr', 0, 1), 'arml': ('arml_b', 0, 0)},
          2: {'armr': ('armr', 0, 1), 'arml': ('arml_b', 0, 0), 'tail': ('tail_b', 0, 0)}, 3: {}},
    'W': {1: {'arm': ('arm_b', 0, 0)}, 2: {'arm': ('arm_b', 0, 0), 'tail': ('tail_b', 0, 0), 'lock': ('lock_b', 0, 0)}, 3: 'blink'},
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
        'arml_fwd1': (11, 38, """
.e44.....
e4433....
e4433m...
e4432m...
e4432m...
.e432m...
.e432m...
.e4332m..
..ekkkm..
..e432m..
.e44332m.
..e44332m
..e43332m
...m322m.
....mmm..
"""),
        'arml_fwd2': (11, 38, """
.e44......
e4433.....
e4433m....
e4432m....
e4432m....
.e4432m...
.e4432m...
..e4332m..
...ekkkm..
...e4332m.
...e44332m
...e44332m
....e4332m
.....m322m
......mmm.
"""),
        'arml_back1': (11, 38, """
.e44..
e4433.
e4433m
e4432m
e4432m
e432m.
e432m.
ekkkm.
e432m.
e4332m
e3322m
.mmmm.
"""),
        'arml_back2': (11, 38, """
.e44..
e4433.
e4433m
e4432m
e432m.
e432m.
ekkkm.
e4332m
e4332m
e3322m
.mmmm.
"""),
        'arml_mid': (11, 38, """
.e44..
e4433.
e4433m
e4432m
e4432m
e4432m
.e432m
.e432m
.ekkkm
.e432m
e4332m
e4332m
e4332m
.m322m
..mmm.
"""),
        'armr_mid': (32, 38, """
.mmm..
.332m.
.4332m
.4332m
.e432m
.e432m
.e432m
.e432m
.e432m
.e432m
e4332m
e4332m
e4322m
.m322m
..mmm.
"""),
        'armr_fwd1': (30, 38, """
...mmm..
...332m.
...4332m
...4332m
...e432m
...e432m
...e432m
..e4332m
..e432m.
..e432m.
e44332m.
e44332m.
e43322m.
.m322m..
..mmm...
"""),
        'armr_fwd2': (28, 38, """
.....mmm..
.....332m.
.....4332m
.....4332m
.....e432m
.....e432m
....e4332m
...e4332m.
..e4332m..
.e44332m..
e44332m...
e43332m...
e3322m....
.mmmm.....
"""),
        'armr_back1': (33, 38, """
mmm...
332m..
4332m.
4332m.
e432m.
.e432m
.e432m
.e432m
.e432m
e4332m
e3322m
.mmmm.
"""),
        'armr_back2': (33, 38, """
mmm....
332m...
4332m..
4332m..
e432m..
.e432m.
.e432m.
.e4332m
.e4332m
.e3322m
..mmmm.
"""),
    },
    'E': {
        'legs1': (14, 48, """
......GNMMMMMHHHl....
......GNMMMMMHHl.....
.....lGHlNMMMMHl.....
.....lGHlGNMMMHl.....
....lGHHl.GNMMHl.....
....lGHl...GNMMHl....
...lGHHl...GNMMHl....
...lGHl.....GNMHHl...
..lGHHl.....GNMMHl...
..lGHl.......GNMHl...
..lHHl......GnnNMHl..
..oXXWo.....GMHHHXXo.
...oXXWo.....WZZYYXXo
....oooo.....oooooooo
"""),
        'legs2': (14, 48, """
......GNMMMMMHHHl....
......GNMMMMMHHl.....
.....lGHlNMMMMHl.....
.....lGHlGNMMMHl.....
....lGHHl.GNMMHl.....
...lGHHl..GNMMHHl....
..lGHHl...GNMMHHl....
..lGHl....GNMMHl.....
..lGHl....GNMMHl.....
..oXXWo...GNMMHl.....
...oXXWo.GnnNMHl.....
....oXXo.GMHHHXXo....
.....oo...WZZYYXXo...
..........oooooooo...
"""),
        'legs3': (14, 48, """
......GNMMMMMHHHl....
.....oGNMMMMMHHl.....
......GNMMMMHHl......
....llGNMMMMHHl......
...lGHlNMMMHHl.......
..lGHHlNMMMHl........
.lGHHl.GNMMHl........
.lGHl..GNMMHl........
.lGHl..GNMMHl........
.oXXo..GNMMHl........
.oXXWoGnnNMHl........
..oXXoGMHHHXXo.......
...oo..WZZYYXXo......
.......oooooooo......
"""),
        'legs4': (14, 48, """
......GNMMMMMHHHl....
......GNMMMMMHHl.....
......GNMMMMHHGl.....
......GNMMMHHlHGl....
.....GNMMHHll.lHGl...
.....GNMMHl...lHGl...
.....GNMMHl....lHGl..
....GNMMHl.....lHGl..
....GNMHl......lHHGl.
....GnMHl.....olHHGl.
.....WZYXo....oXXXWo.
......WZYXo...oXXXXWo
.......WZYXo..oooooo.
........oooo.........
"""),
        'legs5': (14, 48, """
......GNMMMMMHHHl....
......GNMMMMMHHl.....
.....GNMMMHlHHGl.....
.....GNMMHlHHHGl.....
....GNMMHllHHHGl.....
....GNMHl..lHHGGl....
...GNMHl...lHHGGl....
...GNMHl....lHHGl....
...GNMHl....lHHGl....
..GnNMl......lHHGl...
..WZYXo.....lHHHGGl..
..WZYYXo....lGGGGXXo.
...WZYYXo....oXXXXXWo
....ooooo....oooooooo
"""),
        'legs6': (14, 48, """
......GNMMMMMHHHl....
......GNMMMMMHHl.....
.....GNMMMHlHHGl.....
.....GNMMHlHHHGl.....
....GNMMHllHHHGl.....
...GNMMHl.lHHHGl.....
..GNMMHl..lHHGGl.....
..GNMHl...lHHGl......
..GnMHl...lHHGl......
..WZYYXo..lHHGl......
...WZYYXolHHHGGl.....
....WZYYolGGGGXXo....
.....ooo..oXXXXXWo...
..........oooooooo...
"""),
        'legs7': (14, 48, """
......GNMMMMMHHHl....
.....oGNMMMMMHHl.....
......GNMMMMHHl......
......GNMMMMHHl......
.....GNMMMMHHl.......
....GNMMMHHHGl.......
...GNMMHHlHHGl.......
..GNMMHlllHHGl.......
.GNMMHl.lHHGl........
.GnMMHl.lHHGl........
.WZYYXolHHHGGl.......
..WZYYXoGGGGXXo......
...oooooXXXXXWo......
.......oooooooo......
"""),
        'legs8': (14, 48, """
......GNMMMMMHHHl....
......GNMMMMMHHl.....
......GNMMMMMHHl.....
.....lGHNMMMMHl......
.....lGHlGNMMMHl.....
.....lGHl.GGNMMHl....
....lGHl...GNMMHl....
....lGHl....GNMHHl...
....lGHl....GNMMHl...
....lHHHl..GnnNMHHl..
.....oXXXo..WZZYYXXo.
......oXXWo.WZZZYYXXo
.......oXXWooooooooo.
........oooo.........
"""),
        'near_mid': (19, 37, """
.eeee...
e4433m..
e4433m..
e4432m..
e4432m..
.e432m..
.e432m..
.e432m..
..e432m.
..e432m.
..ekkkm.
..e432m.
..e4332m
..e4332m
...e322m
....mmm.
"""),
        'near_fwd1': (19, 37, """
.eeee.....
e4433m....
e4433m....
e4432m....
e4432m....
.e432m....
.e4332m...
..e432m...
..e4332m..
...e432m..
...ekkkm..
...e4332m.
...e4332m.
....e322m.
.....mmm..
"""),
        'near_fwd2': (19, 37, """
.eeee......
e4433m.....
e4433m.....
e4432m.....
me4432m....
.e4332m....
.e4332m....
..e4332m...
..e4332m...
...ekkkm...
...e432m...
...e4332m..
...e43332m.
....e3322m.
.....mmmm..
"""),
        'near_back1': (16, 37, """
....eeee..
...e3332m.
...e3332m.
...e3322m.
...e3322m.
..e3322m..
..e3322m..
..e322m...
.e3322m...
.e322m....
.ekkkm....
.e3322m...
.e3322m...
..e22m....
...mm.....
"""),
        'near_back2': (15, 37, """
.....eeee..
....e3332m.
....e3332m.
....e3322m.
....e3322m.
...e3322m..
...e3322m..
..e3322m...
..e3322m...
.ekkkm.....
.e3322m....
.e3322m....
.e3322m....
..e22m.....
...mm......
"""),
        'far_fwd': (23, 37, """
.eeee.....
e3322m....
e3322m....
e3322m....
e3322m....
.e322m....
.e3222m...
..e322m...
..e3222m..
...e322m..
...e322m..
...e3222m.
...e322mm.
....e22mm.
.....mmm..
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
        'arml_mid': (11, 38, """
.e44..
e4433.
e4433m
e4432m
e4432m
e4432m
.e432m
.e432m
.e432m
.e432m
e4332m
e4332m
e4332m
.m322m
..mmm.
"""),
        'armr_mid': (32, 38, """
.mmm..
.332m.
.4332m
.4332m
.e432m
.e432m
.e432m
.kkkkk
.e432m
.e432m
e4332m
e4332m
e4322m
.m322m
..mmm.
"""),
        'arml_back1': (11, 38, """
.e44..
e4433.
e4433m
e4432m
e4432m
e432m.
e432m.
e432m.
e432m.
e4332m
e3322m
.mmmm.
"""),
        'armr_back1': (33, 38, """
mmm...
332m..
4332m.
4332m.
e432m.
.e432m
.kkkkk
.e432m
.e432m
e4332m
e3322m
.mmmm.
"""),
    },
    'W': {
        'legs1': (15, 48, """
....GNMMMMMHHHl......
.....GNMMMMMHHl......
.....GNMMMMHlGHl.....
.....GNMMMHllGHl.....
.....GNMMHl.lGHHl....
....GNMMHl...lGHl....
....GNMMHl...lGHHl...
...GNMHHl.....lGHl...
...GNMMHl.....lGHHl..
...GNMHl.......lGHl..
..GnnNMHl......lHHl..
.GMHHHXXo.....oXXWo..
WZZYYXXo.....oXXWo...
oooooooo.....oooo....
"""),
        'legs2': (15, 48, """
....GNMMMMMHHHl......
.....GNMMMMMHHl......
.....GNMMMMHlGHl.....
.....GNMMMHllGHl.....
.....GNMMHl.lGHHl....
....GNMMHHl..lGHHl...
....GNMMHHl...lGHHl..
.....GNMMHl....lGHl..
.....GNMMHl....lGHl..
.....GNMMHl...oXXWo..
.....GnnNMHl.oXXWo...
....GMHHHXXo.oXXo....
...WZZYYXXo...oo.....
...oooooooo..........
"""),
        'legs3': (15, 48, """
....GNMMMMMHHHl......
.....GNMMMMMHHlo.....
......GNMMMMHHl......
......GNMMMMHHlll....
.......GNMMMHHlGHl...
........GNMMMHlGHHl..
........GNMMHl.lGHHl.
........GNMMHl..lGHl.
........GNMMHl..lGHl.
........GNMMHl..oXXo.
........GnnNMHloXXWo.
.......GMHHHXXooXXo..
......WZZYYXXo..oo...
......oooooooo.......
"""),
        'legs4': (15, 48, """
....GNMMMMMHHHl......
.....GNMMMMMHHl......
.....GNMMMMHHGl......
....lHGlNMMMHHl......
...lHGl.GGNMMHHl.....
...lHGl...GNMMHl.....
..lHGl....GNMMHl.....
..lHGl.....GNMMHl....
.lHHGl......GNMHl....
.lHHGlo.....GnMHl....
.oXXXWo....WZYXo.....
oXXXXWo...WZYXo......
.oooooo..WZYXo.......
.........oooo........
"""),
        'legs5': (15, 48, """
....GNMMMMMHHHl......
.....GNMMMMMHHl......
.....lHHGlNMMMHl.....
.....lHHHGlNMMHl.....
.....lHHHGlGNMMHl....
....lHHGGl..GNMHl....
....lHHGGl...GNMHl...
....lHHGl....GNMHl...
....lHHGl....GNMHl...
...lHHGl......GnNMl..
..lHHHGGl.....WZYXo..
.lGGGGXXo....WZYYXo..
oXXXXXWo....WZYYXo...
oooooooo....ooooo....
"""),
        'legs6': (15, 48, """
....GNMMMMMHHHl......
.....GNMMMMMHHl......
.....lHHGlNMMMHl.....
.....lHHHGlNMMHl.....
.....lHHHGlGNMMHl....
.....lHHHGl.GNMMHl...
.....lHHGGl..GNMMHl..
......lHHGl...GNMHl..
......lHHGl...GnMHl..
......lHHGl..WZYYXo..
.....lHHHGGlWZYYXo...
....lGGGGXXoWZYYo....
...oXXXXXWo..ooo.....
...oooooooo..........
"""),
        'legs7': (15, 48, """
....GNMMMMMHHHl......
.....GNMMMMMHHlo.....
......GNMMMMHHl......
......GNMMMMHHl......
.......GNMMMMHHl.....
.......GNMMMHHHGl....
.......lHHGlNMMHHl...
.......lHHGlGGNMMHl..
........lHHGl.GNMMHl.
........lHHGl.GnMMHl.
.......lHHHGGlWZYYXo.
......lGGGGXXoZYYXo..
......oXXXXXWooooo...
......oooooooo.......
"""),
        'legs8': (15, 48, """
....GNMMMMMHHHl......
.....GNMMMMMHHl......
.....GNMMMMMHHl......
......lGHNMMMMHl.....
.....GNMMMHllGHl.....
....GNMMHll.lGHl.....
....GNMMHl...lGHl....
...GNMHHl....lGHl....
...GNMMHl....lGHl....
..GnnNMHHl..lHHHl....
.WZZYYXXo..oXXXo.....
WZZZYYXXo.oXXWo......
.oooooooooXXWo.......
.........oooo........
"""),
        'near_mid': (23, 37, """
...eeee.
..e4433m
..e4433m
..e4432m
..e4432m
..e432m.
..e432m.
..e432m.
.e432m..
.e432m..
.e432m..
.e432m..
e4332m..
e4332m..
e322m...
.mmm....
"""),
        'near_fwd1': (21, 37, """
.....eeee.
....e4433m
....e4433m
....e4432m
....e4432m
....e432m.
...e4332m.
...e432m..
..e4332m..
..e432m...
..e432m...
.e4332m...
.e4332m...
.e322m....
..mmm.....
"""),
        'near_fwd2': (20, 37, """
......eeee.
.....e4433m
.....e4433m
.....e4432m
....e4432mm
....e4332m.
....e4332m.
...e4332m..
...e4332m..
...e432m...
...e432m...
..e4332m...
.e43332m...
.e3322m....
..mmmm.....
"""),
        'near_back1': (24, 37, """
..eeee....
.e3332m...
.e3332m...
.e3322m...
.e3322m...
..e3322m..
..e3322m..
...e322m..
...e3322m.
....e322m.
....e432m.
...e3322m.
...e3322m.
....e22m..
.....mm...
"""),
        'near_back2': (24, 37, """
..eeee.....
.e3332m....
.e3332m....
.e3322m....
.e3322m....
..e3322m...
..e3322m...
...e3322m..
...e3322m..
.....e432m.
....e3322m.
....e3322m.
....e3322m.
.....e22m..
......mm...
"""),
        'far_fwd': (17, 37, """
.....eeee.
....e3322m
....e3322m
....e3322m
....e3322m
....e322m.
...e3222m.
...e322m..
..e3222m..
..e322m...
..ekkkm...
.e3222m...
.me322m...
.me22m....
..mmm.....
"""),
    },
}
WALK['mae'] = {
    'S': [
        [('leg4', 24, 0), ('leg0', 17, 0), ('hips', 0, 0), ('torso', 0, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 0, 0, 47, 48), ('lockr', 0, 0, 36, 38), ('lockr', 0, 0, 39, 42), ('lockr', -1, 0, 43, 56), ('armr_fwd2', 0, 0), ('arml_back2', 0, 0), ('lockl', 0, 0, 36, 38), ('lockl', 0, 0, 39, 42), ('lockl', -1, 0, 43, 56), ('head', 0, 0)],
        [('leg5', 23, 0), ('leg1', 17, 0), ('hips', -1, 1), ('torso', 1, 1, 37, 42), ('torso', 0, 1, 43, 46), ('torso', -1, 1, 47, 48), ('lockr', 1, 1, 36, 38), ('lockr', 0, 1, 39, 42), ('lockr', 0, 1, 43, 56), ('armr_fwd1', 1, 1), ('arml_back1', 1, 1), ('lockl', 1, 1, 36, 38), ('lockl', 0, 1, 39, 42), ('lockl', 0, 1, 43, 56), ('head', 1, 1)],
        [('leg6', 23, 0), ('leg2', 17, 0), ('hips', -1, 0), ('torso', 1, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', -1, 0, 47, 48), ('lockr', 1, 0, 36, 38), ('lockr', 1, 0, 39, 42), ('lockr', 0, 0, 43, 56), ('armr_mid', 1, 0), ('arml_mid', 1, 0), ('lockl', 1, 0, 36, 38), ('lockl', 1, 0, 39, 42), ('lockl', 0, 0, 43, 56), ('head', 1, 0)],
        [('leg7', 23, 0), ('leg3', 17, 0), ('hips', 0, -1), ('torso', 0, -1, 37, 42), ('torso', 0, -1, 43, 46), ('torso', 0, -1, 47, 48), ('lockr', 0, -1, 36, 38), ('lockr', 1, -1, 39, 42), ('lockr', 1, -1, 43, 56), ('armr_back1', 0, -1), ('arml_fwd1', 0, -1), ('lockl', 0, -1, 36, 38), ('lockl', 1, -1, 39, 42), ('lockl', 1, -1, 43, 56), ('head', 0, -1)],
        [('leg4', 16, 0), ('leg0', 23, 0), ('hips', 0, 0), ('torso', 0, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 0, 0, 47, 48), ('lockr', 0, 0, 36, 38), ('lockr', 0, 0, 39, 42), ('lockr', 1, 0, 43, 56), ('armr_back2', 0, 0), ('arml_fwd2', 0, 0), ('lockl', 0, 0, 36, 38), ('lockl', 0, 0, 39, 42), ('lockl', 1, 0, 43, 56), ('head', 0, 0)],
        [('leg5', 17, 0), ('leg1', 23, 0), ('hips', 1, 1), ('torso', -1, 1, 37, 42), ('torso', 0, 1, 43, 46), ('torso', 1, 1, 47, 48), ('lockr', -1, 1, 36, 38), ('lockr', 0, 1, 39, 42), ('lockr', 0, 1, 43, 56), ('armr_back1', -1, 1), ('arml_fwd1', -1, 1), ('lockl', -1, 1, 36, 38), ('lockl', 0, 1, 39, 42), ('lockl', 0, 1, 43, 56), ('head', -1, 1)],
        [('leg6', 17, 0), ('leg2', 23, 0), ('hips', 1, 0), ('torso', -1, 0, 37, 42), ('torso', 0, 0, 43, 46), ('torso', 1, 0, 47, 48), ('lockr', -1, 0, 36, 38), ('lockr', -1, 0, 39, 42), ('lockr', 0, 0, 43, 56), ('armr_mid', -1, 0), ('arml_mid', -1, 0), ('lockl', -1, 0, 36, 38), ('lockl', -1, 0, 39, 42), ('lockl', 0, 0, 43, 56), ('head', -1, 0)],
        [('leg7', 17, 0), ('leg3', 23, 0), ('hips', 0, -1), ('torso', 0, -1, 37, 42), ('torso', 0, -1, 43, 46), ('torso', 0, -1, 47, 48), ('lockr', 0, -1, 36, 38), ('lockr', -1, -1, 39, 42), ('lockr', -1, -1, 43, 56), ('armr_fwd1', 0, -1), ('arml_back1', 0, -1), ('lockl', 0, -1, 36, 38), ('lockl', -1, -1, 39, 42), ('lockl', -1, -1, 43, 56), ('head', 0, -1)],
    ],
    'E': [
        [('far_fwd', 1, 0), ('legs1', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', 0, 0, 43, 47), ('tail', -1, 0, 48, 56), ('near_back2', 0, 0), ('lock', 0, 0, 36, 42), ('lock', 0, 0, 43, 47), ('lock', -1, 0, 48, 56)],
        [('far_fwd', 0, 1), ('legs2', 0, 0), ('torso', 0, 1), ('head', 0, 1), ('tail', 0, 1, 36, 42), ('tail', -1, 1, 43, 47), ('tail', -1, 1, 48, 56), ('near_back1', 0, 1), ('lock', 0, 1, 36, 42), ('lock', -1, 1, 43, 47), ('lock', -1, 1, 48, 56)],
        [('legs3', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', -1, 0, 43, 47), ('tail', -2, 0, 48, 56), ('near_mid', 0, 0), ('lock', 0, 0, 36, 42), ('lock', -1, 0, 43, 47), ('lock', -2, 0, 48, 56)],
        [('legs4', 0, 0), ('torso', 0, -1), ('head', 0, -1), ('tail', 0, -1, 36, 42), ('tail', 0, -1, 43, 47), ('tail', -1, -1, 48, 56), ('near_fwd1', 0, -1), ('lock', 0, -1, 36, 42), ('lock', 0, -1, 43, 47), ('lock', -1, -1, 48, 56)],
        [('legs5', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', 0, 0, 43, 47), ('tail', -1, 0, 48, 56), ('near_fwd2', 0, 0), ('lock', 0, 0, 36, 42), ('lock', 0, 0, 43, 47), ('lock', -1, 0, 48, 56)],
        [('legs6', 0, 0), ('torso', 0, 1), ('head', 0, 1), ('tail', 0, 1, 36, 42), ('tail', -1, 1, 43, 47), ('tail', -1, 1, 48, 56), ('near_fwd1', 0, 1), ('lock', 0, 1, 36, 42), ('lock', -1, 1, 43, 47), ('lock', -1, 1, 48, 56)],
        [('legs7', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', -1, 0, 43, 47), ('tail', -2, 0, 48, 56), ('near_mid', 0, 0), ('lock', 0, 0, 36, 42), ('lock', -1, 0, 43, 47), ('lock', -2, 0, 48, 56)],
        [('far_fwd', 0, -1), ('legs8', 0, 0), ('torso', 0, -1), ('head', 0, -1), ('tail', 0, -1, 36, 42), ('tail', 0, -1, 43, 47), ('tail', -1, -1, 48, 56), ('near_back1', 0, -1), ('lock', 0, -1, 36, 42), ('lock', 0, -1, 43, 47), ('lock', -1, -1, 48, 56)],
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
        [('far_fwd', -1, 0), ('legs1', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', 0, 0, 43, 47), ('tail', 1, 0, 48, 56), ('near_back2', 0, 0), ('lock', 0, 0, 36, 42), ('lock', 0, 0, 43, 47), ('lock', 1, 0, 48, 56)],
        [('far_fwd', 0, 1), ('legs2', 0, 0), ('torso', 0, 1), ('head', 0, 1), ('tail', 0, 1, 36, 42), ('tail', 1, 1, 43, 47), ('tail', 1, 1, 48, 56), ('near_back1', 0, 1), ('lock', 0, 1, 36, 42), ('lock', 1, 1, 43, 47), ('lock', 1, 1, 48, 56)],
        [('legs3', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', 1, 0, 43, 47), ('tail', 2, 0, 48, 56), ('near_mid', 0, 0), ('lock', 0, 0, 36, 42), ('lock', 1, 0, 43, 47), ('lock', 2, 0, 48, 56)],
        [('legs4', 0, 0), ('torso', 0, -1), ('head', 0, -1), ('tail', 0, -1, 36, 42), ('tail', 0, -1, 43, 47), ('tail', 1, -1, 48, 56), ('near_fwd1', 0, -1), ('lock', 0, -1, 36, 42), ('lock', 0, -1, 43, 47), ('lock', 1, -1, 48, 56)],
        [('legs5', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', 0, 0, 43, 47), ('tail', 1, 0, 48, 56), ('near_fwd2', 0, 0), ('lock', 0, 0, 36, 42), ('lock', 0, 0, 43, 47), ('lock', 1, 0, 48, 56)],
        [('legs6', 0, 0), ('torso', 0, 1), ('head', 0, 1), ('tail', 0, 1, 36, 42), ('tail', 1, 1, 43, 47), ('tail', 1, 1, 48, 56), ('near_fwd1', 0, 1), ('lock', 0, 1, 36, 42), ('lock', 1, 1, 43, 47), ('lock', 1, 1, 48, 56)],
        [('legs7', 0, 0), ('torso', 0, 0), ('head', 0, 0), ('tail', 0, 0, 36, 42), ('tail', 1, 0, 43, 47), ('tail', 2, 0, 48, 56), ('near_mid', 0, 0), ('lock', 0, 0, 36, 42), ('lock', 1, 0, 43, 47), ('lock', 2, 0, 48, 56)],
        [('far_fwd', 0, -1), ('legs8', 0, 0), ('torso', 0, -1), ('head', 0, -1), ('tail', 0, -1, 36, 42), ('tail', 0, -1, 43, 47), ('tail', 1, -1, 48, 56), ('near_back1', 0, -1), ('lock', 0, -1, 36, 42), ('lock', 0, -1, 43, 47), ('lock', 1, -1, 48, 56)],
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
#   head      the hair swept up to the bun from every side, a lavender ribbon round its foot, the ears bare; grey brows, lifted
#             at the inner ends, a lash arch over a small blue eye, the lips thin; one crease from the nose, no patches
#   glasses   thin round rims in slate, not Caitlyn's square black ones
#   dress     three layers a value apart: a pale round collar, a lavender wool shawl (its left end crossed over the right, a lit
#             edge between; from behind lit on the left shoulder, folds running from the nape, a fringe along the point), and
#             today's plum dress to the ankle. The hands folded, pale cuffs, the feet clear of the hem
# ======================================================================================================================
_SA = {'1': SKIN_PEACH[1], '2': '#d58c74', '3': '#f3c4a2', '4': '#fde0bd'}          # the player's, a little paler and cooler
RAMPS['agnes'] = {
    'skin': dict(_SA, b=mix(_SA['3'], T('cloth', 'red', 4), 0.30), p=mix(_SA['2'], T('cloth', 'red', 2), 0.55),
                 r='#7a4434', s='#4e2a28'),                       # the skin's line, lit and shaded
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
        ('neck', 15, 44, """
s22.............22s
.sssssssssssssssss.
..222222222222222..
"""),
        ('skirt', 15, 55, """
.mhqnmlnnllnnmqnml.
mqhqnmlnnnlnnnmqnml
qqhqnnmlnnnmnnmqqml
mmmmZYXXlllllYXXWll
...WZYXXo...WYXXWo.
...WZYYXo...WYYXWo.
...oooooo...oooooo.
"""),
        ('body', 14, 41, """
..cc.............aa..
.cfcc...........ccda.
cffdc...........cddda
fffddc.........cdddca
fffdddc.......cdddcca
cffdcyyyyyxyyyycdddca
cffddfcyyxnxyycdddcca
cfddddffcxnxcdddddcca
cfdddddffcacdddddccca
cfdcddddddffcacddcdca
mfdcaacddddffcacdcaml
mqnncanyy43332xxacnml
.mqnnnnyx43232xxnnml.
..mmmmmls3222slmmml..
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
BDDCB3kkkk33433kkkk2BCDBA
r33CBk3333k343k3333kBC22s
r32CBk3VV3kkkkk3VV3kBC22s
r322Bkwgiwk343kwgiwkB222s
r4322k3jj3k343k3jj3k222s.
.rr233kkkk33423kkkk222ss.
...r3bbb333333333bbb2s...
...r33bb3p33333p3bb32s...
....r23333ppppp33332s....
....r223333222333222s....
.....ss22333333222ss.....
.......sssssssssss.......
"""),
    ],
    'E': [
        ('neck', 19, 42, """
ss2.........
..s22.......
...s2222....
....22222...
........22ss
"""),
        ('skirt', 16, 55, """
.mqhqnmqnnmnnmml.
mqhhqnmqnnmnnnmml
qqhqnnmqnnmnnnmml
mmmmlWXXlZYXXllll
....WWXXWZYYXo...
....WWXXWZZYXXo..
....ooooooooooo..
"""),
        ('body', 13, 40, """
....cccc.............
...ccfdccc...........
..cffddyyx...........
.cfffddddyyx.........
.fffddddddyyyyx......
cffdddddddcyyyyxa....
cffddddddddcxyyxda...
cfdcddddddddccxfdda..
cfdccddddddddccdaa...
.cfdccdddddccaannnl..
.cfddddddccaaqnnnml..
..cfddddccaqqqnnnnml.
..cfddcaqqqnnnnyx432s
...cfdcaqqnnnnmyx321s
...cdcalllmmmmlllsss.
"""),
        ('head', 12, 19, """
.......BBBBA.............
.....BBEFFEDBA...........
....BEFFECEDDCA..........
....EEFEDCEEDCA..........
....BEEDCEEDDBA..........
....BDDCCDDDCBA..........
....BBcffdddcaAAAAA......
...BBDEDCCDEEEDDDCAA.....
..BDEEDDCDEFFEEDDDDCA....
.BDEEDDCDEFFEEEDDDDCCA...
.EEEDDCDDEFFEEDDDCCB2s...
BDEEDCDDEEFEEDDCCB234s...
BDEDDCDDEEEEDDCB23344s...
BDEDCCDDEEEDDCB233444s...
BDDDCCDEEEDDCB2333eee4s..
BDDCCDDEEDDCB2333kkk34s..
.BDCCDDEDCB34333k333k4s..
.BCCDDDDCB3423kkk3VVk4s..
..BCDDDCCB342333kwgik34s.
...BCDDCBA322333k3jjk332s
....BCCBA22333333kkk3332s
.....BBA12233332333332ss.
.......ss2223332233pps...
..........222333233333s..
...........22223333332s..
.............sss233332s..
................ssssss...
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
        ('skirt', 15, 55, """
.mhqnnnnfcafnnmnml.
mqhqnmnnnfcfnnmqnml
qqhqnnmnnnfnnnmqqml
mmmlYXXXlllllXXXWll
...WYXXXo...WXXXWo.
...WYXXXo...WXXXWo.
...oooooo...oooooo.
"""),
        ('body', 14, 38, """
.....cddddddddca.....
....cfffdddddddca....
..cffffddddddddccca..
.cfffffddddddddddcca.
cfffffdcddddddddcccca
fffffdddcddddddcdccca
ffffddddcdddddcddccca
cfffdfdddcddddcdddcca
cffdfddddcdddcddddcca
mcffddddddcddddddccal
mqcffdddddcdddddccaml
mqqcffddddcddddccanml
mqqncffdddcdddccannml
.mqnncffddcddcannnml.
.mqnnncffdcdcannnmml.
..mqnnfcfdcdcafnnml..
..mqnnnfcfdcafnnnml..
"""),
    ],
    'W': [
        ('neck', 20, 42, """
.......2ss
......22s.
.222222s..
.22222....
ss222.....
"""),
        ('skirt', 17, 55, """
.mqhqnmqnnmnnmml.
mqhhqnmqnnmnnnmml
qqhqnnmqnnmnnnmml
mmmmZYYXlXXWlllll
...WZYYXoXXWo....
..WZZYYXoXXWo....
..ooooooooooo....
"""),
        ('body', 16, 41, """
..............ddca...
...........xyydddca..
.........xyyyfddddca.
......xyyyyfdddddcca.
....cxyyyycddddddddca
...cfxyyxcfdddddddcca
..cffdxccfddddddddcca
...caaccfddddddddccca
..mqnnaccfddddddccca.
..mqqnnnaaccfddddcca.
.mqqnqnnnnaccfdddca..
r443yxnqnnnnmacfdca..
r332yxnqnnnnmacfca...
.sssllmmmmmlllacca...
"""),
        ('head', 13, 19, """
.............BBBBA.......
...........BBEFFEDBA.....
..........BEFFEDCDDCA....
..........EEFEDCDDCCA....
..........BEEDDCDDCBA....
..........BDDCDDCDCBA....
......BBBBBcffdddcaAA....
.....BBDEFFEDDDCCDCDAA...
....BDEFFFEEDDDCDDDDCCA..
...BDEFFFEEDDDDCDDDDDCCA.
...r3BDEFFEEDDDDCDDDDCCA.
...r443BCDEEEEDDDCDDDDCBA
...r44433BCDEEEDDDCDDDCBA
...4444333BCDEEDDDDCDDCBA
..r4eee4333BCDEEDDCCDDCBA
..r43kkk3333BCDEDDDCCDCBA
..r4k333k33343BCDDDCCDCA.
..r4kVV3kkk3243BCDDDCCBA.
.r44kigwk3333243BCDDCBA..
r434kjj3k3333222ABCDCA...
r4333kkk333333222ABCCA...
.rr333333323333222AAA....
...rpp33223333222ss......
..r43333233333222s.......
...r4333333333222s.......
...r233332s22............
...rsssss................
"""),
    ],
}
VARIANTS['agnes'] = {
    'S': {
        'blink': (18, 36, """
3333.....3333
VVVV.....VVVV
3333.....3333
"""),
        'body_b': (14, 42, """
..cc.............aa..
.cfcc...........ccda.
cffdc...........cddda
fffddc.........cdddca
fffdddc.......cdddcca
cffdcyyyyyxyyyycdddca
cffddfcyyxnxyycdddcca
cfddddffcxnxcdddddcca
cfdcddddddffcacddcdca
mfdcaacddddffcacdcaml
mqnncanyy43332xxacnml
.mqnnnnyx43232xxnnml.
..mmmmmls3222slmmml..
"""),
        'body_c': (14, 42, """
..cc.............aa..
.cfcc...........ccda.
cffdc...........cddda
fffddc.........cdddca
fffdddc.......cdddcca
cffdcyyyyyxyyyycdddca
cffddfcyyxnxyycdddcca
cfddddffcxnxcdddddcca
cfdddddffcacdddddccca
cfdcddddddffcacddcdca
mfdcaacddddffcacdcaml
mqnncanyy43332xxacnml
.mqnnnnyx43232xxnnml.
..mmmmmls3222slmmml..
"""),
    },
    'E': {
        'blink': (29, 36, """
333
VVV
333
"""),
        'body_b': (13, 41, """
....cccc.............
...ccfdccc...........
..cffddyyx...........
.cfffddddyyx.........
.fffddddddyyyyx......
cffdddddddcyyyyxa....
cffddddddddcxyyxda...
cfdcddddddddccxfdda..
cfdccddddddddccdaa...
.cfddddddccaaqnnnml..
..cfddddccaqqqnnnnml.
..cfddcaqqqnnnnyx432s
...cfdcaqqnnnnmyx321s
...cdcalllmmmmlllsss.
"""),
        'body_c': (13, 41, """
....cccc.............
...ccfdccc...........
..cffddyyx...........
.cfffddddyyx.........
.fffddddddyyyyx......
cffdddddddcyyyyxa....
cffddddddddcxyyxda...
cfdcddddddddccxfdda..
cfdccddddddddccdaa...
.cfdccdddddccaannnl..
.cfddddddccaaqnnnml..
..cfddddccaqqqnnnnml.
..cfddcaqqqnnnnyx432s
...cfdcaqqnnnnmyx321s
...cdcalllmmmmlllsss.
"""),
    },
    'N': {
        'body_b': (14, 39, """
.....cddddddddca.....
....cfffdddddddca....
..cffffddddddddccca..
.cfffffddddddddddcca.
cfffffdcddddddddcccca
fffffdddcddddddcdccca
ffffddddcdddddcddccca
cfffdfdddcddddcdddcca
cffdfddddcdddcddddcca
mcffddddddcddddddccal
mqcffdddddcdddddccaml
mqqncffdddcdddccannml
.mqnncffddcddcannnml.
.mqnnncffdcdcannnmml.
..mqnnfcfdcdcafnnml..
..mqnnnfcfdcafnnnml..
"""),
        'body_c': (14, 39, """
.....cddddddddca.....
....cfffdddddddca....
..cffffddddddddccca..
.cfffffddddddddddcca.
cfffffdcddddddddcccca
fffffdddcddddddcdccca
ffffddddcdddddcddccca
cfffdfdddcddddcdddcca
cffdfddddcdddcddddcca
mcffddddddcddddddccal
mqcffdddddcdddddccaml
mqqcffddddcddddccanml
mqqncffdddcdddccannml
.mqnncffddcddcannnml.
.mqnnncffdcdcannnmml.
..mqnnfcfdcdcafnnml..
..mqnnnfcfdcafnnnml..
"""),
    },
    'W': {
        'blink': (18, 36, """
333
VVV
333
"""),
        'body_b': (16, 42, """
..............ddca...
...........xyydddca..
.........xyyyfddddca.
......xyyyyfdddddcca.
....cxyyyycddddddddca
...cfxyyxcfdddddddcca
..cffdxccfddddddddcca
...caaccfddddddddccca
..mqqnnnaaccfddddcca.
.mqqnqnnnnaccfdddca..
r443yxnqnnnnmacfdca..
r332yxnqnnnnmacfca...
.sssllmmmmmlllacca...
"""),
        'body_c': (16, 42, """
..............ddca...
...........xyydddca..
.........xyyyfddddca.
......xyyyyfdddddcca.
....cxyyyycddddddddca
...cfxyyxcfdddddddcca
..cffdxccfddddddddcca
...caaccfddddddddccca
..mqnnaccfddddddccca.
..mqqnnnaaccfddddcca.
.mqqnqnnnnaccfdddca..
r443yxnqnnnnmacfdca..
r332yxnqnnnnmacfca...
.sssllmmmmmlllacca...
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
# the walk: slow short steps, 8 frames a second. The hands stay folded, the body dips on each step and the head nods and sways a
# frame after it. S and N: a planted foot comes back a row a frame, and the hem hangs a row higher over the lifted one, which
# stays in sight; side on a planted shoe goes back 2.4 px a frame (Caitlyn's 3) and the hem is pushed out by the knee
STEPS['agnes'] = {
    'S': {
        'skirt_rest': (15, 55, """
.mhqnmlnnllnnmqnml.
mqhqnmlnnnlnnnmqnml
qqhqnnmlnnnmnnmqqml
mmmmlllllllllllllll
"""),
        'skirt_l': (14, 55, """
..mhhqnmlnnlnnnmnml.
.mqhhqnmlnnnlnnmnnml
mqqhhqnmlnnnmlllllll
mmmmlllllllll.......
"""),
        'skirt_r': (15, 55, """
.mqnnmlnnlnmqhqnml..
mqnnnmlnnnlnmqhqnml.
mmmmlllnmlnnmqhhqnml
.......lllllllllllll
"""),
        'shoe_down': (0, 58, """
.WWWWo
.WYXXo
WZYXXo
WZYYXo
oooooo
"""),
        'shoe_up': (0, 58, """
.WWWWo
.WXXWo
WYYXWo
oooooo
"""),
    },
    'E': {
        'skirt_rest': (16, 55, """
.mqhqnmqnnmnnmml.
mqhhqnmqnnmnnnmml
qqhqnnmqnnmnnnmml
mmmmlllllllllllll
"""),
        'skirt_step': (15, 55, """
..mqhqnmqnnmnnqmml..
.mqhhqnmqnnmnnqqmml.
mqqhqnnmqnnmnnnqqmml
mmmmlllllllllllllll.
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
        'skirt_rest': (15, 55, """
.mhqnnnnfcafnnmnml.
mqhqnmnnnfcfnnmqnml
qqhqnnmnnnfnnnmqqml
mmmmlllllllllllllll
"""),
        'skirt_l': (14, 55, """
..mhhqnnnfcafnnmnml.
.mqhhqnnnnfcfnnnmnml
mqqhhqnnmnnfnlllllll
mmmmlllllllll.......
"""),
        'skirt_r': (15, 55, """
.mqnnnnnfcafnmqnml..
mqnnnmnnnfcfnmqhqml.
mmmmlllnnnfnnmqhhqml
.......lllllllllllll
"""),
        'shoe_down': (0, 58, """
.WWWWo
.WXXXo
WYXXXo
WYXXXo
oooooo
"""),
        'shoe_up': (0, 58, """
.WWWWo
.WXXWo
WXXXWo
oooooo
"""),
    },
    'W': {
        'skirt_rest': (17, 55, """
.mqhqnmqnnmnnmml.
mqhhqnmqnnmnnnmml
qqhqnnmqnnmnnnmml
mmmmlllllllllllll
"""),
        'skirt_step': (15, 55, """
..mqhhqnmqnnmnnmml..
.mqhhhqnmqnnmnnnmml.
mqqhhqnnmqnnmnnnnmml
.mmmmlllllllllllllll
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
        [('neck', 0, 0), ('shoe_up', 27, -1), ('shoe_down', 19, 1), ('skirt_l', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', -1, 1), ('shoe_up', 27, -2), ('shoe_down', 19, 0), ('skirt_l', -1, 1), ('body', -1, 1), ('head', 0, 0)],
        [('neck', -1, 0), ('shoe_up', 27, -2), ('shoe_down', 19, -2), ('skirt_rest', -1, 0), ('body', -1, 0), ('head', -1, 1)],
        [('neck', 0, 0), ('shoe_down', 27, -1), ('shoe_down', 19, -3), ('skirt_r', 0, 0), ('body', 0, 0), ('head', -1, 0)],
        [('neck', 0, 0), ('shoe_up', 18, -1), ('shoe_down', 26, 1), ('skirt_r', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 1, 1), ('shoe_up', 18, -2), ('shoe_down', 26, 0), ('skirt_r', 1, 1), ('body', 1, 1), ('head', 0, 0)],
        [('neck', 1, 0), ('shoe_up', 18, -2), ('shoe_down', 26, -2), ('skirt_rest', 1, 0), ('body', 1, 0), ('head', 1, 1)],
        [('neck', 0, 0), ('shoe_down', 18, -1), ('shoe_down', 26, -3), ('skirt_l', 0, 0), ('body', 0, 0), ('head', 1, 0)],
    ],
    'E': [
        [('neck', 0, 0), ('far_toe', 15, 0), ('near_heel', 25, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 1), ('far_toe', 16, 0), ('near_flat', 23, 0), ('skirt_rest', 0, 1), ('body', 0, 1), ('head', 0, 0)],
        [('neck', 0, 0), ('far_pass', 19, 0), ('near_flat', 20, 0), ('skirt_rest', 0, 0), ('body', 0, 0), ('head', 0, 1)],
        [('neck', 0, 0), ('far_heel', 23, 0), ('near_flat', 18, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 0), ('far_heel', 25, 0), ('near_toe', 15, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 1), ('far_flat', 23, 0), ('near_toe', 16, 0), ('skirt_rest', 0, 1), ('body', 0, 1), ('head', 0, 0)],
        [('neck', 0, 0), ('far_flat', 20, 0), ('near_pass', 19, 0), ('skirt_rest', 0, 0), ('body', 0, 0), ('head', 0, 1)],
        [('neck', 0, 0), ('far_flat', 18, 0), ('near_heel', 23, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
    ],
    'N': [
        [('head', 0, 0), ('shoe_up', 27, -1), ('shoe_down', 19, 1), ('skirt_l', 0, 0), ('body', 0, 0)],
        [('head', 0, 0), ('shoe_down', 18, -1), ('shoe_down', 26, -3), ('skirt_l', 1, 1), ('body', 1, 1)],
        [('head', 1, 1), ('shoe_up', 18, -2), ('shoe_down', 26, -2), ('skirt_rest', 1, 0), ('body', 1, 0)],
        [('head', 1, 0), ('shoe_up', 18, -2), ('shoe_down', 26, 0), ('skirt_r', 0, 0), ('body', 0, 0)],
        [('head', 0, 0), ('shoe_up', 18, -1), ('shoe_down', 26, 1), ('skirt_r', 0, 0), ('body', 0, 0)],
        [('head', 0, 0), ('shoe_down', 27, -1), ('shoe_down', 19, -3), ('skirt_r', -1, 1), ('body', -1, 1)],
        [('head', -1, 1), ('shoe_up', 27, -2), ('shoe_down', 19, -2), ('skirt_rest', -1, 0), ('body', -1, 0)],
        [('head', -1, 0), ('shoe_up', 27, -2), ('shoe_down', 19, 0), ('skirt_l', 0, 0), ('body', 0, 0)],
    ],
    'W': [
        [('neck', 0, 0), ('far_toe', 27, 0), ('near_heel', 17, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 1), ('far_toe', 26, 0), ('near_flat', 19, 0), ('skirt_rest', 0, 1), ('body', 0, 1), ('head', 0, 0)],
        [('neck', 0, 0), ('far_pass', 23, 0), ('near_flat', 22, 0), ('skirt_rest', 0, 0), ('body', 0, 0), ('head', 0, 1)],
        [('neck', 0, 0), ('far_heel', 19, 0), ('near_flat', 24, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 0), ('far_heel', 17, 0), ('near_toe', 27, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
        [('neck', 0, 1), ('far_flat', 19, 0), ('near_toe', 26, 0), ('skirt_rest', 0, 1), ('body', 0, 1), ('head', 0, 0)],
        [('neck', 0, 0), ('far_flat', 22, 0), ('near_pass', 23, 0), ('skirt_rest', 0, 0), ('body', 0, 0), ('head', 0, 1)],
        [('neck', 0, 0), ('far_flat', 24, 0), ('near_heel', 19, 0), ('skirt_step', 0, 0), ('body', 0, 0), ('head', 0, 0)],
    ],
}
