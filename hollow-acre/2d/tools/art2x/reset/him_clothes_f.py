"""him_clothes_f.py: the male player's clothes at rest beyond his first tee, trousers and boots (him_f.py): the SHIRT, the JEANS, the OVERALLS
and the JACKET, every pixel typed by hand. Same places and paint order as him_f's items: ITEMS[<id>][F] is the body part,
ITEM_FRONT[<id>][F] what lies over his arms (the sleeves). Each item has its own colours (PAL) and slots (SLOT: the wardrobe slot, the sheet,
the letters' steps, as clothes_f.ITEM_SLOT). him_clothes.py composes, checks and shows them.
"""
ITEMS, ITEM_FRONT = {}, {}
ITEM_NECK = {}          # what goes round his neck: painted after his head, which brings the neck, and under his hair

# THE SHIRT: a work shirt in brick red: a collar with two points close round his neck, a lit placket with its buttons, the sleeves rolled
# to the elbow (a dark line and a lit band), the forearms bare, a shirt tail that hangs a row longer in the middle; from behind the collar's band, a
# yoke seam and a pleat.
_SHIRT_S = (14, 37, """
.ooooooUo...oUoooooo.
oUTTTQUUUo.oUUTQRRRQo
oUTTTTQUUUoUUTQTRRRQo
.oUTTTTQUQQQTQTTRRQo.
.oUTTTTTQTQTQTTRRRQo.
..oUTTTTTUQTTTRRRQo..
...oTTTTTUQTTRRRQo...
...oTTTTTUUTTRRRQo...
...oUTTTTUQTTRRRQo...
...oTTTTTUUTRRRRQo...
...ooTTTTUQTRRRQoo...
.....ooooo.ooooo.....
""")
_SHIRT_E = (19, 37, """
.ooooooooooo.
oUUUTTTTTUUo.
oQQQTTTTTUUQo
oUTTTTTTTQUQo
oUTTTTTTTRQRo
oUTTTTTTRRRQo
oUTTTTTTRRRQo
.oTTTTTRRRRQo
.oTTTTRRRRRQo
.oTTTTRRRRQo.
.oTTTRRRRQQo.
..ooooooooo..
""")
_SHIRT_N = (14, 37, """
.oooooo.......oooooo.
oUUUUUUUoooooUTTRRRQo
oUUTTQUUUUUUUUUQTRRQo
.oUUTTRRRRRRRRRTRRQo.
.oUUTTTTTTTTTTRRRRQo.
..oURRRRRRRRRRRRRQo..
...oUTTTTTRTTRRRQo...
...oUTTTTTRTTRRRQo...
...oTTTTTTRTRRRRQo...
...oTTTTTTRTRRRQQo...
...ooTTTTTRRRRRQoo...
.....ooooooooooo.....
""")
_SHIRT_W = (18, 37, """
.ooooooooooo.
.oUUTTTTTUTo.
oQUUTTTTTQQQo
oQUQTTTTTRRQo
oUQTTTTTTRRQo
oUTTTTTTRRRQo
oUTTTTTTRRRQo
oUTTTTTRRRQo.
oTTTTTRRRRQo.
.oTTTTRRRRQo.
.oTTTRRRRQQo.
..ooooooooo..
""")
_SHIRT_FRONT_S0 = (13, 40, """
oUUTo
oUTTo
oRRQo
oUUTo
oTTRo
ooooo
""")
_SHIRT_FRONT_S1 = (31, 40, """
oTRQo.
oTRQo.
oRQQo.
oUTTRo
oTRRQo
oooooo
""")
_SHIRT_FRONT_E0 = (23, 38, """
oUUTo
oUTTo
oRRQo
oUUTo
oTTRo
ooooo
""")
_SHIRT_FRONT_N0 = (12, 40, """
.oUUTo
.oUTTo
.oRRQo
oUUUTo
oTTTRo
oooooo
""")
_SHIRT_FRONT_N1 = (31, 40, """
oTRQo
oTRQo
oRQQo
oUTTo
oTRRo
ooooo
""")
_SHIRT_FRONT_W0 = (22, 38, """
oUUTo
oUTTo
oRRQo
oUUTo
oTTRo
ooooo
""")
ITEMS['shirt'] = {'S': _SHIRT_S, 'E': _SHIRT_E, 'N': _SHIRT_N, 'W': _SHIRT_W}
ITEM_FRONT['shirt'] = {'S': [_SHIRT_FRONT_S0, _SHIRT_FRONT_S1], 'E': [_SHIRT_FRONT_E0], 'N': [_SHIRT_FRONT_N0, _SHIRT_FRONT_N1], 'W': [_SHIRT_FRONT_W0]}

# its collar: side on a band round the neck with its point in front, a dark line under it; from behind the band folded over
_SHIRT_NECK_E = (20, 37, """
.oUUUUUTo..
..QQQQQUUT.
......QQUT.
........QQ.
""")
_SHIRT_NECK_W = (18, 37, """
...oUUUUTTo..
..UUTQQQQQ...
..UTQQ.......
..QQ.........
""")
_SHIRT_NECK_N = (19, 36, """
.oUUUTTTRo.
oUUTTTTRRRo
oQQQQQQQQQo
""")
ITEM_NECK['shirt'] = {'E': _SHIRT_NECK_E, 'W': _SHIRT_NECK_W, 'N': _SHIRT_NECK_N}

# THE JEANS (the maker's work trousers): dark blue denim on his trousers' own legs, slanted front pockets, a fly, a turn-up of two rows with
# its shadow on the boots; from behind two patch pockets, the right leg a step darker.
_WORKTROUSERS_S = (17, 46, """
oHHHHHHHHHHHHHo.
oHHGHHHNHHHGHGo.
oNGMMMGMMMMGHGo.
oNMGMMHoMMGMHGo.
oNNMMMHoNMMMHGo.
oNNMMMHoNMMHHGo.
oNMMMMHoNMMHHGo.
oNMMMHHoMMMHHGo.
oNNNNNo.oNNNNNMo
oNNNNMo.oNNNMMHo
oGGGGGo.oGGGGGGo
""")
_WORKTROUSERS_E = (18, 46, """
..oHHHHHHHHHo
..oHHHGHHHHGo
..oNMMMMGMHHo
..oNNMMMMMHHo
..oNNMMMMHHo.
..oNNMMMMHHo.
.oGHoNNMMHHo.
.oGHooNMMHHo.
.oNMo.oNNNNMo
oNMHo.oNNNNHo
oGGGo..oGGGGo
""")
_WORKTROUSERS_N = (16, 46, """
.oHHHHHHHHHHHHHo
.oHHGHHHGHHHGHGo
.oMNNNNMGMNNNNHo
.oNHHHHMoMHHHHGo
.oNHHHHMoMHHHHGo
.oNMMMMHoMMMHHGo
.oNMMMHHoMMHHHGo
.oNMMMMHoMMMHHGo
oNNNNNMo.oMMMMHo
oNNNNMMo.oMMMHHo
oGGGGGGo.oGGGGGo
""")
_WORKTROUSERS_W = (19, 46, """
oHHHHHHHHHo..
oHHGHHHHHGo..
oNNMGMMMHHo..
oNNMMMMMHHo..
.oNNMMMMHHo..
.oNNMMMMHHo..
.oNNMMHHoHGo.
.oNNMMHooHGo.
oNNNNMo.oMHo.
oNNNMHo.oMMHo
oGGGGo..oGGGo
""")
ITEMS['worktrousers'] = {'S': _WORKTROUSERS_S, 'E': _WORKTROUSERS_E, 'N': _WORKTROUSERS_N, 'W': _WORKTROUSERS_W}

# THE OVERALLS, an outer over the tee: tobacco canvas, two straps of pale webbing to a bib with a pocket, cut in under the arms so that
# the tee shows, straight legs to the boots; from behind the straps meet over the waist; side on the bib lies on the chest.
_OVERALLS_S = (17, 38, """
..nl.......nl...
..nl.......nl...
..nl.......nl...
..nl.......nl...
..ruuuuuuttsr...
..rutrrrrrtsr...
..rutrtttrtsr...
.ruutrttsrttsr..
outttrrrrrttsso.
ouuuuuuuttttsso.
outrtttttttrsso.
outtttsottttsso.
outtttsoutttsro.
outtttsoutttsro.
outtttsoutttsro.
outttssotttssro.
outttso.outttsro
ouuutso.ouuuttso
orrrrro.orrrrrro
""")
_OVERALLS_E = (18, 38, """
...nl.....nl..
...nl.....nl..
...nl....uuuto
...nl...ruttso
...nl...ruttso
...nl...rutsso
...nl...ruttso
...nltttttttso
..ouuuuuuttso.
..outtttrtsso.
..outtttrtsso.
..outtttttsso.
..outttttsso..
..orutttttso..
.orsouttttso..
.orsootttsso..
.orso.otttsso.
otsro.outttso.
osrro..osssro.
""")
_OVERALLS_N = (16, 38, """
..nl.........nl.
..nl.........nl.
...nl.......nl..
....nl.....nl...
.....nl...nl....
......nnnnl.....
......rnnlr.....
....ruuuuttsr...
.ouuuuuuttttssso
.outttttrttttsso
.outuuutrttttsso
.outssstotssstso
.outssstotssstso
.outtsttottsttso
.outttssotttssro
.outtttsottttsro
outtttso.ottssro
ouuuutso.ouutsso
orrrrrro.orrrrro
""")
_OVERALLS_W = (18, 38, """
..nl.....nl...
..nl.....nl...
ouuut....nl...
ouuttr...nl...
ouuttr...nl...
outttr...nl...
outttr...nl...
outttttttnl...
.ouuuuuttsso..
.ouutrtttsso..
.ouutrtttsso..
.ouutttttsso..
..ouuttttsso..
..ouutttssro..
..ouuttssosro.
..outttsoosro.
.ouuttso.osro.
.ouuttso.ossro
.osssro..osrro
""")
ITEMS['overalls'] = {'S': _OVERALLS_S, 'E': _OVERALLS_E, 'N': _OVERALLS_N, 'W': _OVERALLS_W}

# THE JACKET, an outer over the tee: brown suede with a cream shearling collar and cuffs, worn open, square over the hips; side on its
# front edge falls straight from the collar.
_JACKET_S = (14, 37, """
.oooooo.......oooooo.
ouuuqqn.......nnmssro
ouuuqqn.......nmmssro
.ouutqr.......rmtsro.
.ouuttnr.....rmttsro.
..outttr.....rttsro..
..outtur.....ruttro..
..outtur.....rutsro..
..outrur.....rurtro..
..ourtur.....rutrro..
..ossssr.....rsssro..
...ooooo.....ooooo...
""")
_JACKET_E = (18, 37, """
..ooooooooooo.
.ouutqqqqnnmo.
ouuttsqnnnnmmo
ouuttttsnnn...
ouuttttttsn...
ouuttttttsn...
outttttttsn...
outttttttsn...
outttttttsn...
outttttttsno..
osssssssrrlo..
.ooooooooooo..
""")
_JACKET_N = (14, 36, """
.......ooooooo.......
.oooooqqqqqnnnmooooo.
ouutqqqqqqqnnnnmmtsro
ouuutsnnnnnnmmmsttsro
.ouuttsssssssssttsro.
.ouuuuttttttttssssro.
..ouuttttsttttsssro..
..ouuttttsttttsssro..
..ouuttttsttttssrro..
..outttttstttsssrro..
..outttttttttsssrro..
..ossssssssssrrrrro..
...ooooooooooooooo...
""")
_JACKET_W = (18, 37, """
.ooooooooooo..
.oqqqqnnnmtso.
oqqnnnnnmttsro
...qqnstttssro
...qstttttssro
...qstttttssro
...qstttttssro
...qstttttssro
...qstttttssro
..oqstttttssro
..olrssssssrro
..ooooooooooo.
""")
_JACKET_FRONT_S0 = (12, 40, """
.ouuto.
ouutto.
outtso.
outtso.
outsso.
oqnnnmo
onnmmlo
ooooooo
""")
_JACKET_FRONT_S1 = (29, 40, """
..ottso.
..ottsro
..ottsro
..ottsro
..ottsro
..otssro
..otsro.
.onnmo..
onmlo...
oooo....
""")
_JACKET_FRONT_E0 = (22, 38, """
ouuuto..
ouutto..
ouutso..
outtso..
outtso..
.oqnnnmo
.onnnmmo
.ooooooo
""")
_JACKET_FRONT_N0 = (11, 40, """
..ouuto
.ouutto
.ouutto
ouuttso
outttso
oqnnnmo
onnnmmo
ooooooo
""")
_JACKET_FRONT_N1 = (30, 40, """
.ottso.
.ottsro
.ottsro
.otssro
.otssro
onnnmmo
onnmmlo
ooooooo
""")
_JACKET_FRONT_W0 = (20, 38, """
..ouuuto
..ouutto
..ouutso
..outtso
..outtso
oqnnnmo.
onnnmmo.
ooooooo.
""")
ITEMS['jacket'] = {'S': _JACKET_S, 'E': _JACKET_E, 'N': _JACKET_N, 'W': _JACKET_W}
ITEM_FRONT['jacket'] = {'S': [_JACKET_FRONT_S0, _JACKET_FRONT_S1], 'E': [_JACKET_FRONT_E0], 'N': [_JACKET_FRONT_N0, _JACKET_FRONT_N1], 'W': [_JACKET_FRONT_W0]}

SLOT = {
    'shirt': ('top', 'pl_top_shirt', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4})}),
    'worktrousers': ('bottom', 'pl_bottom_worktrousers', {'bottom': ('bottom', 'cloth', {'G': 1, 'H': 2, 'M': 3, 'N': 4})}),
    'overalls': ('outer', 'pl_outer_overalls', {'outer': ('outer', 'cloth', {'r': 1, 's': 2, 't': 3, 'u': 4}), 'outer2': ('outer2', 'cloth', {'l': 1, 'n': 3})}),
    'jacket': ('outer', 'pl_outer_jacket', {'outer': ('outer', 'cloth', {'r': 1, 's': 2, 't': 3, 'u': 4}), 'outer2': ('outer2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})}),
}
PAL = {
    'shirt': {'Q': '#4a201c', 'R': '#7a3a30', 'T': '#a65a48', 'U': '#d08a70'},
    'worktrousers': {'G': '#1a2438', 'H': '#2a3a56', 'M': '#3c5478', 'N': '#6680a8'},
    'overalls': {'r': '#3a2614', 's': '#583a20', 't': '#7c5632', 'u': '#a98350', 'l': '#6a5836', 'n': '#dcc490'},
    'jacket': {'r': '#2a1812', 's': '#4a2c1e', 't': '#70442c', 'u': '#9c6844', 'l': '#85765c', 'm': '#aa9a7a', 'n': '#d0c29e', 'q': '#e8dec2'},
}
OUTER_OVER = {'overalls': 'tee', 'jacket': 'tee'}

# HIS SHOES. Under his trousers' hems only the foot shows, so a pair is his boot's own shape (every step of it) in another make: him_clothes_m.SHOES
# says what goes where. SNEAKERS red canvas with a pale sole and laces, WELLIES green rubber with a glint, RIDING BOOTS black with a tan strap and a heel.
PAL['sneakers'] = {'W': '#4a1822', 'X': '#742632', 'Y': '#a63e40', 'Z': '#d0705c', 'l': '#6a6e78', 'm': '#9a9ea4', 'n': '#c2c6c6', 'q': '#ece8dc'}
PAL['wellies'] = {'W': '#10222a', 'X': '#1e3e3a', 'Y': '#356248', 'Z': '#66905a', 'l': '#6c5a3a', 'q': '#c8dca6'}
PAL['ridingboots'] = {'W': '#171214', 'X': '#2a2226', 'Y': '#403438', 'Z': '#6e5e5e', 'l': '#6a4a2e', 'm': '#8a6a4a', 'n': '#b48c60'}
_SHOE = ('shoes', 'cloth', {'W': 1, 'X': 2, 'Y': 3, 'Z': 4})
SLOT['sneakers'] = ('shoes', 'pl_shoes_sneakers', {'shoes': _SHOE, 'shoes2': ('shoes2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})})
SLOT['wellies'] = ('shoes', 'pl_shoes_wellies', {'shoes': _SHOE, 'shoes2': ('shoes2', 'cloth', {'l': 2, 'q': 4})})
SLOT['ridingboots'] = ('shoes', 'pl_shoes_ridingboots', {'shoes': _SHOE, 'shoes2': ('shoes2', 'cloth', {'l': 1, 'm': 2, 'n': 3})})

# HIS LONG-SLEEVED TOPS. The body is typed; the sleeve is laid along his arm to the wrist by him_clothes_m.COVER, at rest too. THE LONG TEE a henley
# with a placket of two buttons, no longer than his tee; THE SWEATER two cables up the front, ribs at neck, hem and cuff; THE TURTLENECK a fine knit whose
# roll goes round his neck (ITEM_NECK, painted over the head's own neck); THE HOODIE its hood lying on his shoulders, two strings, a pouch, ribs.
_SWEATER_S = (14, 37, """
.oooooo.......oooooo.
oUUUUTQ.......QTRRRQo
oUUUTTTQoooooQTTRRRQo
.oUTTTTTQRQRQTTTRRQo.
.oUTTURTTTTTTURTRRQo.
..oUTRUTTUQTTRURRQo..
...oTURTTQUTTURRQo...
...oTRUTTUQTTRURQo...
...oTURTTQUTTURRQo...
...oTRUTTUQTTRURQo...
...oRQTQTQRQRQRQQo...
....ooooooooooooo....
""")
_SWEATER_N = (14, 37, """
.oooooo.......oooooo.
oUUUUTTQoooooQTTRRRQo
oUUUTTTTQRQRQTTTRRRQo
.oUTTTTTTTTTTTTRRRQo.
.oUTTURTTTTTTURTRRQo.
..oUTRUTTTTTTRURRQo..
...oTURTTTTTTURRQo...
...oTRUTTTTTTRURQo...
...oTURTTTTTTURRQo...
...oTRUTTTTTTRURQo...
...oRQTQTQRQRQRQQo...
....ooooooooooooo....
""")
_SWEATER_E = (19, 37, """
.ooooooooooo.
oUUTQRQRQTRo.
oUUTTTTTTTRRo
oUTURTTTURRQo
oUTRUTTTRURQo
oUTURTTTURRQo
oUTRUTTTRURQo
.oTURTTTURRQo
.oTRUTTTRURQo
.oTURTTURRQo.
.oRQRQRQRQQo.
..ooooooooo..
""")
_SWEATER_W = (18, 37, """
.ooooooooooo.
.oUTQRQRQTRo.
oUUTTTTTTTRQo
oUTURTTTURRQo
oUTRUTTTRURQo
oUTURTTTURRQo
oUTRUTTTRURQo
oTURTTTURRQo.
oTRUTTTRURQo.
.oTURTTURRQo.
.oRQRQRQRQQo.
..ooooooooo..
""")
_LONGTEE_S = (14, 37, """
.oooooo.......oooooo.
oUUUUUQ.......QTRRRQo
oUUUUTTQoooooQTTRRRQo
.oUUTTTTQRQRQTTRRRQo.
.oUTTTTTTUQTTTTRRRQo.
..oUTTTTTTQTTRRRRQo..
...oTTTTTUQTTRRRQo...
...oUTTTTTTTRRRRQo...
...oTTTTTTTRRRRQQo...
...ooooooooooooooo...
""")
_LONGTEE_N = (14, 37, """
.oooooo.......oooooo.
oUUUUUTQoooooQTTRRRQo
oUUUUTTTQRQRQTTTRRRQo
.oUUTTTTTTTTTTTRRRQo.
.oUTTTTTTTTTTTRRRRQo.
..oUTTTTTTTTRRRRQQo..
...oTTTTTTTTRRRQQo...
...oTTTTRTTRRRRQQo...
...oTTTTTRRRRRQQQo...
...ooooooooooooooo...
""")
_LONGTEE_E = (19, 37, """
.ooooooooooo.
oUUTQRRRQTRo.
oUUTTQQQTTRRo
oUTTTTTTTUQRo
oUTTTTTTTRQQo
oUTTTTTTRUQQo
oUTTTTTTRRRQo
.oTTTTTRRRRQo
.oTTTTRRRRQQo
.ooooooooooo.
""")
_LONGTEE_W = (18, 37, """
.ooooooooooo.
.oUTQRRRQTRo.
oUUTTQQQTTRQo
oUQUTTTTTRRQo
oUQTTTTTTRRQo
oTQUTTTTRRRQo
oUTTTTTTRRRQo
oTTTTTTRRRQo.
oTTTTTRRRQQo.
.ooooooooooo.
""")
_TURTLE_S = (14, 37, """
.oooooo.......oooooo.
oUUUUUTQQQQQQQTTRRRQo
oUUUUUTTTTTTTTTTRRRQo
.oUUTTTTTTTTTTTRRRQo.
.oUTTTTTTTTTTTRRRRQo.
..oUTTTTTTTTRRRRQQo..
...oTTTTTTTRRRRQQo...
...oTTTUTTTRRRRQQo...
...oUTTTTTTRRRRQQo...
...oTTTTTRRRRRQQQo...
...oRRRRRRRRQQQQQo...
....ooooooooooooo....
""")
_TURTLE_N = (14, 37, """
.oooooo.......oooooo.
oUUUUUTQQQQQQQTTRRRQo
oUUUUUTTTTTTTTTTRRRQo
.oUUTTTTTTTTTTTRRRQo.
.oUTTTTTTTTTTTRRRRQo.
..oUTTTTTTTTRRRRQQo..
...oTTTTTRTRRRRQQo...
...oTTTTTRTRRRRQQo...
...oTTTTTTTRRRRQQo...
...oTTTTTRRRRRQQQo...
...oRRRRRRRRQQQQQo...
....ooooooooooooo....
""")
_TURTLE_E = (19, 37, """
.ooooooooooo.
oUUQQQQQQTRo.
oUUTTTTTTTRRo
oUTTTTTTTRRQo
oUTTTTTTTRRQo
oUTTTTTTRRRQo
oUTTTTTTRRRQo
.oTTTTTRRRRQo
.oTTTTRRRRRQo
.oTTTTRRRRQo.
.oRRRRRQQQQo.
..ooooooooo..
""")
_TURTLE_W = (18, 37, """
.ooooooooooo.
.oUQQQQQQTRo.
oUUTTTTTTTRQo
oUTTTTTTTRRQo
oUTTTTTTRRRQo
oUTTTTTTRRRQo
oUTTTTTRRRRQo
oUTTTTRRRRQo.
oTTTTTRRRRQo.
.oTTTTRRRQQo.
.oRRRRRQQQQo.
..ooooooooo..
""")
_TURTLE_NECK_S = (20, 36, """
oUUTTTRRo
oTTTRRRQo
""")
_TURTLE_NECK_N = (20, 35, """
oUUTTTRRo
oUTTTTRRo
oTTTRRRQo
""")
_TURTLE_NECK_E = (21, 36, """
oUTTTRRo
oTTTRRQo
""")
_TURTLE_NECK_W = (21, 36, """
oUTTTRRo
oTTTRRQo
""")
_HOODIE_S = (14, 37, """
.oooooUo.....oTooooo.
oUUUQUUUo...oUTRQRRQo
oUUTTQUUToooTTRQRRRQo
.oUTTTQTTTQTTRQTRRQo.
.oUTTTTQqQTQqQTTRRQo.
..oUTTTTqTTTqTTRRQo..
...oTTTTqTTTTTRRQo...
...oTTQQQQQQQTRRQo...
...oTQTTTTTRRQRRQo...
...oQTTTTTTRRRQRQo...
...oRQTQTQRQRQRQQo...
....ooooooooooooo....
""")
_HOODIE_N = (14, 36, """
......ooooooooo......
.oooooUUUTTTTTRooooo.
oUUUQUUTTTTTTRRQRRRQo
oUUTTQUTTTTTTTRQRRRQo
.oUTTTQUTTTTTRRQRRQo.
.oUTTTTQTTTTTRQTRRQo.
..oUTTTQQQQQQTTRRQo..
...oTTTTTTTTTRRRQo...
...oTTTTTTTTTRRRQo...
...oUTTTTTTTRRRRQo...
...oTTTTTTTRRRRRQo...
...oRQTQTQRQRQRQQo...
....ooooooooooooo....
""")
_HOODIE_E = (18, 36, """
..oooo........
.oUUUTooooooo.
.oUUTTTQTUUTo.
.oUTTTRQTTTTRo
.oQRRRQTTTTRQo
.oUQQQTTTTRRQo
.oUTTTTTTTRRQo
.oUTTTTTTTRRQo
..oTTTTTTRRRQo
..oTTQQQQQRRQo
..oTQTTTRRQQo.
..oRQTQRQRQQo.
...ooooooooo..
""")
_HOODIE_W = (18, 36, """
........oooo..
.oooooooTTRRo.
.oUUTTTQTTTRo.
oUTTTTTQTTTRo.
oUTTTTTQRRRQo.
oUTTTTTTQQQRo.
oUTTTTTTTRRQo.
oUTTTTTTTRRQo.
oUTTTTTTRRQo..
oUTQQQQQRRQo..
.oTTTTTRQRQo..
.oTQTQRQRQQo..
..ooooooooo...
""")
ITEMS['sweater'] = {'S': _SWEATER_S, 'E': _SWEATER_E, 'N': _SWEATER_N, 'W': _SWEATER_W}
ITEMS['longtee'] = {'S': _LONGTEE_S, 'E': _LONGTEE_E, 'N': _LONGTEE_N, 'W': _LONGTEE_W}
ITEMS['turtleneck'] = {'S': _TURTLE_S, 'E': _TURTLE_E, 'N': _TURTLE_N, 'W': _TURTLE_W}
ITEMS['hoodie'] = {'S': _HOODIE_S, 'E': _HOODIE_E, 'N': _HOODIE_N, 'W': _HOODIE_W}
ITEM_NECK['turtleneck'] = {'S': _TURTLE_NECK_S, 'E': _TURTLE_NECK_E, 'N': _TURTLE_NECK_N, 'W': _TURTLE_NECK_W}
PAL['longtee'] = {'Q': '#1e3a3c', 'R': '#2f5a58', 'T': '#487c76', 'U': '#74a496'}
PAL['sweater'] = {'Q': '#4e3416', 'R': '#7e5822', 'T': '#ac7e34', 'U': '#d6ab5c'}
PAL['turtleneck'] = {'Q': '#2a2630', 'R': '#423c4a', 'T': '#5e5668', 'U': '#867e8e'}
PAL['hoodie'] = {'Q': '#3a3c40', 'R': '#5a5c60', 'T': '#7e8082', 'U': '#a8a8a4', 'q': '#e4e0d0'}
_TOP = ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4})
for _i in ('longtee', 'sweater', 'turtleneck', 'hoodie'):
    SLOT[_i] = ('top', 'pl_top_' + _i, dict({'top': _TOP}, **({'top2': ('top2', 'cloth', {'q': 4})} if _i == 'hoodie' else {})))

# HIS BARN COAT: tan canvas to the hip, closed with dark buttons, a dark corduroy collar and cuffs, two patch pockets. What hangs below the belt goes with
# his legs (him_clothes_m.skirt); the sleeves are laid along his arms (COVER).
_BARN_S = (14, 37, """
.oooooo.......oooooo.
ouuumnno.....onmlssro
ouuummnno...onnmlssro
.ouutmmnnooonnmltsro.
.ouuttmmnnonmmlttsro.
..outttlmmnmlrttsro..
..otttttlmmlrtttsro..
..ottttttlrttttssro..
..otttttttrttttssro..
..ottttttlrttttssro..
..otttttttrttttssro..
.ourrrrrtlrttrrrrrro.
.ouutttsttrttuttssro.
.outtttstlrttttssrro.
.ossssssssrsssssrrro.
..ooooooooooooooooo..
""")
_BARN_N = (14, 36, """
.......ooooooo.......
.ooooonnnnnmmmlooooo.
ouuutnnnnnnmmmmlttsro
ouuutlllllllllllttsro
.ouuttttttttttttssro.
.ouutttttttttttsssro.
..oussssssssssssrro..
..outttttttttttssro..
..outtttttttttsssro..
..outtttttttttsssro..
..otttttttttttsssro..
..otttttttttttsssro..
.outttttttrttttsssro.
.outttttttrttttsssro.
.ottttttttrttttssrro.
.ossssssssrsssssrrro.
..ooooooooooooooooo..
""")
_BARN_E = (18, 37, """
..ooooooooooo.
.ouutnnnnnnmo.
ouutttllmnnmlo
outttttttlmtro
outttttttttrso
outttttttttrlo
outttttttttrso
outttttttttrso
outttttttttrlo
outttttttttrso
outttttttttrso
outtrrrrrttrlo
outtutttsttrso
outtttttsttrso
ossssssssssrro
.oooooooooooo.
""")
_BARN_W = (18, 37, """
.ooooooooooo..
.onnnnnmttsso.
onnnnmlltttsro
ounmltttttssro
ourttttttttsro
olrttttttttsro
ourttttttttsro
ourttttttttsro
olrttttttttsro
ourttttttttsro
ourttttttttsro
olrttrrrrrtsro
ourttuttttssro
ourttttttstsro
orsssssssssrro
.oooooooooooo.
""")
ITEMS['barncoat'] = {'S': _BARN_S, 'E': _BARN_E, 'N': _BARN_N, 'W': _BARN_W}
SLOT['barncoat'] = ('outer', 'pl_outer_barncoat', dict(SLOT['jacket'][2]))
PAL['barncoat'] = {'r': '#3c2c1a', 's': '#624a2a', 't': '#8c6e42', 'u': '#b8986a', 'l': '#1e1612', 'm': '#34261e', 'n': '#4e3a2c', 'q': '#6e5642'}
OUTER_OVER['barncoat'] = 'tee'
