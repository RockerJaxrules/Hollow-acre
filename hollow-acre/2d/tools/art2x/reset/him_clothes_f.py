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
oUTTo
oUUTo
oTTRo
ooooo
""")
_SHIRT_FRONT_S1 = (31, 40, """
oTRQo.
oTRQo.
oTRQo.
oUTTRo
oTRRQo
oooooo
""")
_SHIRT_FRONT_E0 = (23, 38, """
oUUTo
oUTTo
oUTTo
oUUTo
oTTRo
ooooo
""")
_SHIRT_FRONT_N0 = (12, 40, """
.oUUTo
.oUTTo
.oUTTo
oUUUTo
oTTTRo
oooooo
""")
_SHIRT_FRONT_N1 = (31, 40, """
oTRQo
oTRQo
oTRQo
oUTTo
oTRRo
ooooo
""")
_SHIRT_FRONT_W0 = (22, 38, """
oUUTo
oUTTo
oUTTo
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
..nl......nl..
..nl.......nl.
..nl.....uuuto
..nl....ruttso
..nl....ruttso
..nl....rutsso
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
.nl.......nl..
ouuut.....nl..
ouuttr....nl..
ouuttr....nl..
outttr....nl..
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
ouuttttsrnnnmo
ouutttttttsnmo
ouutttttttsnmo
outttttttttsmo
outttttttttsmo
outttttttttsmo
outttttttttsmo
ossssssssssrlo
.oooooooooooo.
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
oqnnnrstttssro
oqnsttttttssro
oqnsttttttssro
onsttttttttsro
onsttttttttsro
onsttttttttsro
onsttttttttsro
omrsssssssssro
.oooooooooooo.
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
    'shirt': {'Q': '#3a4252', 'R': '#667080', 'T': '#98a2b0', 'U': '#c8d1d8'},
    'worktrousers': {'G': '#1a2438', 'H': '#2a3a56', 'M': '#3c5478', 'N': '#6680a8'},
    'overalls': {'r': '#3a2614', 's': '#583a20', 't': '#7c5632', 'u': '#a98350', 'l': '#6a5836', 'n': '#dcc490'},
    'jacket': {'r': '#2a1812', 's': '#4a2c1e', 't': '#70442c', 'u': '#9c6844', 'l': '#85765c', 'm': '#aa9a7a', 'n': '#d0c29e', 'q': '#e8dec2'},
}
OUTER_OVER = {'overalls': 'tee', 'jacket': 'tee'}

# HIS SHOES. Under his trousers' hems only the foot shows, so a pair is his boot's own shape (every step of it) in another make: him_clothes_m.SHOES
# says what goes where. SNEAKERS red canvas with a pale sole and laces, WELLIES green rubber with a glint, RIDING BOOTS black with a tan strap and a heel.
PAL['sneakers'] = {'W': '#4a1822', 'X': '#742632', 'Y': '#a63e40', 'Z': '#d0705c', 'l': '#6a6e78', 'm': '#9a9ea4', 'n': '#c2c6c6', 'q': '#ece8dc'}
PAL['wellies'] = {'W': '#10222a', 'X': '#1e3e3a', 'Y': '#356248', 'Z': '#66905a', 'l': '#6c5a3a', 'q': '#c8dca6'}
PAL['ridingboots'] = {'W': '#1f181a', 'X': '#382e32', 'Y': '#56484c', 'Z': '#8c7a78', 'l': '#6a4a2e', 'm': '#8a6a4a', 'n': '#b48c60'}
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
.oooooooooo..
oUUTQRQRQTRo.
oUUTTTTTTTRRo
oUTURTTTURRQo
oUTRUTTTRURQo
oUTURTTTURRQo
oUTRUTTTRURQo
.oTURTTTURRQo
.oTRUTTTRURQo
.oTURTTTURRQo
.oRQRQRQRQRQo
..oooooooooo.
""")
_SWEATER_W = (18, 37, """
..oooooooooo.
.oUTQRQRQTRo.
oUUTTTTTTTRQo
oUTURTTTURRQo
oUTRUTTTRURQo
oUTURTTTURRQo
oUTRUTTTRURQo
oTURTTTURRQo.
oTRUTTTRURQo.
oTURTTTURRQo.
oRQRQRQRQRQo.
.oooooooooo..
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
...oTTTTTTTRRRRQQo...
...oUUUTTTTTTTRRRo...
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
...oTTTTRTTRRRRQQo...
...oTTTTTTTRRRRQQo...
...oUUUTTTTTTTRRRo...
...ooooooooooooooo...
""")
_LONGTEE_E = (19, 37, """
.oooooooooo..
oUUTQRRRQTRo.
oUUTTQQQTTRRo
oUTTTTTTTRQRo
oUTTTTTTTRRRo
oUTTTTTTTRQRo
oUTTTTTTRRRQo
.oTTTTTRRRRQo
.oTTTTRRRRRQo
.oTTTTTRRRRQo
.oUUUTTTTTRRo
.oooooooooooo
""")
_LONGTEE_W = (18, 37, """
..oooooooooo.
.oUTQRRRQTRo.
oUUTTQQQTTRQo
oUQTTTTTTRRQo
oUUTTTTTTRRQo
oUQTTTTTTRRQo
oUTTTTTTRRRQo
oUTTTTTRRRQo.
oTTTTTRRRQQo.
oTTTTTRRRRQo.
oUUUTTTTTRRo.
oooooooooooo.
""")
_TURTLE_S = (14, 37, """
.oooooo.......oooooo.
oUUUUUTQQQQQQQTTRRRQo
oUUUUURRRRRRRRRTRRRQo
.oUUTTTTTTTTTTTRRRQo.
.oUTTTTTTTTTTTRRRRQo.
..oUTTTTTTTTRRRRQQo..
...oTTTTTTTRRRRQQo...
...oTTTUTTTRRRRQQo...
...oUTTTTTTRRRRQQo...
...oTTTTTRRRRRQQQo...
...oRTRTRTRQRQRQQo...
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
...oRTRTRTRQRQRQQo...
....ooooooooooooo....
""")
_TURTLE_E = (19, 37, """
.oooooooooo..
oUUQQQQQQTRo.
oUURRRRRRTRRo
oUTTTTTTTRRQo
oUTTTTTTTRRQo
oUTTTTTTRRRQo
oUTTTTTTRRRQo
.oTTTTTRRRRQo
.oTTTTRRRRRQo
.oTTTTRRRRRQo
.oRTRTRTQRQRo
..oooooooooo.
""")
_TURTLE_W = (18, 37, """
..oooooooooo.
.oUQQQQQQTRo.
oUURRRRRRTRQo
oUTTTTTTTRRQo
oUTTTTTTRRRQo
oUTTTTTTRRRQo
oUTTTTTRRRRQo
oUTTTTRRRRQo.
oTTTTTRRRRQo.
oTTTTRRRRQQo.
oTRTRTRQRQQo.
.oooooooooo..
""")
_TURTLE_NECK_S = (20, 36, """
oVVVVVUUo
oUTTTTRRo
oVVVVUUUo
oQRRRRRQo
""")
_TURTLE_NECK_N = (20, 34, """
oooVVVUUo
oVVVVUUUo
oUTTTTRRo
oVVVVUUUo
""")
_TURTLE_NECK_E = (21, 35, """
oVVVVUUo
oVVVVUUo
oUTTTRRo
oVVVVUUo
""")
_TURTLE_NECK_W = (21, 35, """
oVVVVUUo
oVVVVUUo
oUTTTRRo
oVVVVUUo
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
...oTQUUUUTTRQRRQo...
...oQUTTTTTRRRQRQo...
...oRQTQTQRQRQRQQo...
....ooooooooooooo....
""")
_HOODIE_N = (14, 36, """
......ooooooooo......
.oooooUUUUUTTTRooooo.
oUUUQURRRRRRRRRQRRRQo
oUUTQUUUTTTTTTRQRRRQo
.oUTTQUUTTTTTRQTRRQo.
.oUTTRQUTTTTRQRTRRQo.
..oUTTRQQQQQQRTRRQo..
...oTTTRRRRRRTRRQo...
...oTTTTTTTTTRRRQo...
...oUTTTTTTTRRRRQo...
...oTTTTTTTRRRRRQo...
...oRQTQTQRQRQRQQo...
....ooooooooooooo....
""")
_HOODIE_E = (18, 37, """
.oUUUToooooo..
.oUUTTTQTUUTo.
.oUTTTRQTTTTRo
.oQRRRQTTTTqQo
.oUQQQTTTTTqRo
.oUTTTTTTTRqQo
.oUTTTTTTTRRQo
..oTTTTTTTRRQo
..oTTTTTQQQQQo
..oTTTTQTTRRQo
..oRQTQRQRQRQo
...oooooooooo.
""")
_HOODIE_W = (18, 37, """
..ooooooTTRRo.
.oUUTTTQTTTRo.
oUTTTTTQTTTRo.
oUqTTTTQRRRQo.
oUqTTTTTQQQRo.
oUqTTTTTTRRQo.
oUTTTTTTTRRQo.
oUTTTTTTRRQo..
oQQQQQTTRRQo..
oUTTTTQRRRQo..
oTQTQRQRQQQo..
.oooooooooo...
""")
ITEMS['sweater'] = {'S': _SWEATER_S, 'E': _SWEATER_E, 'N': _SWEATER_N, 'W': _SWEATER_W}
ITEMS['longtee'] = {'S': _LONGTEE_S, 'E': _LONGTEE_E, 'N': _LONGTEE_N, 'W': _LONGTEE_W}
ITEMS['turtleneck'] = {'S': _TURTLE_S, 'E': _TURTLE_E, 'N': _TURTLE_N, 'W': _TURTLE_W}
ITEMS['hoodie'] = {'S': _HOODIE_S, 'E': _HOODIE_E, 'N': _HOODIE_N, 'W': _HOODIE_W}
_HOOD_E = (17, 35, """
..oooo.......
.oUUUTo......
oUUUTTRQooo..
oUTTTTRRTTRRo
oTTRRRRQQQQo.
.oRRQQoo.....
..oooo.......
""")
_HOOD_W = (20, 35, """
.......oooo..
......oUTTRo.
..oooUTTTRRRo
oUUTTUTTTRRQo
.oQQQQRRRRQQo
.....ooRQQQo.
.......oooo..
""")
ITEM_NECK['hoodie'] = {'E': _HOOD_E, 'W': _HOOD_W}
ITEM_NECK['turtleneck'] = {'S': _TURTLE_NECK_S, 'E': _TURTLE_NECK_E, 'N': _TURTLE_NECK_N, 'W': _TURTLE_NECK_W}
PAL['longtee'] = {'Q': '#1e3a3c', 'R': '#2f5a58', 'T': '#487c76', 'U': '#74a496'}
PAL['sweater'] = {'Q': '#4e3416', 'R': '#7e5822', 'T': '#ac7e34', 'U': '#d6ab5c'}
PAL['turtleneck'] = {'Q': '#2a2630', 'R': '#423c4a', 'T': '#5e5668', 'U': '#867e8e', 'V': '#b0a8b8'}
PAL['hoodie'] = {'Q': '#3a3c40', 'R': '#5a5c60', 'T': '#7e8082', 'U': '#a8a8a4', 'q': '#e4e0d0'}
_TOP = ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4})
for _i in ('longtee', 'sweater', 'turtleneck', 'hoodie'):
    SLOT[_i] = ('top', 'pl_top_' + _i, dict({'top': _TOP}, **({'top2': ('top2', 'cloth', {'q': 4})} if _i == 'hoodie' else {})))

# HIS BARN COAT: tan canvas to the hip, closed with dark buttons, a dark corduroy collar and cuffs, two patch pockets. What hangs below the belt goes with
# his legs (him_clothes_m.skirt); the sleeves are laid along his arms (COVER).
_BARN_S = (14, 37, """
.oooooo.......oooooo.
ouuumnno.....onmlssro
ouuumnno.....onmlssro
.ouumnno.....onmlsro.
.ouutmnno...onmltsro.
..outmmnno.onnmltro..
..otttmmnonmltttsro..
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
.outttttttttttttssro.
.outtttttttttttsssro.
.ottttttttttttssssro.
.osssssssssssssrrrro.
..ooooooooooooooooo..
""")
_BARN_E = (18, 37, """
..oooooooooo..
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
..oooooooooo..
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
# HIS OUTERS, the first four. THE CARDIGAN a V neck in moss wool, a lit band down the front with three buttons, ribs at the hem; THE OPEN SHIRT oat
# cotton, its collar points spread, hanging open over his top, tails behind; THE VEST a waistcoat over his own sleeves, two points at the hem; THE
# LONG COAT dark wool to the shin, lapels, three buttons, open below the last one.
_CARDIGAN_S = (14, 37, """
.oooooo.......oooooo.
ouuutsu.......usttsro
ouuuttsu.....usttssro
.ouutttsu...ustttsro.
.ouutttsu...ustttsro.
..outttttsu.ustttsro.
..outttttsurttttsro..
..outtsttsurttsttro..
..outtsttsuuttsttro..
..outttttsurttttsro..
..ouuttttsuutttssro..
..osrtrtrsurtrtrsro..
...ooooooooooooooo...
""")
_CARDIGAN_N = (14, 37, """
.oooooo.......oooooo.
ouuuuttrooooorttssrro
ouuutttttrrrtttttssro
.ouuttttttttttttssro.
.ouutttttttttttsssro.
..outttttttttttsssro.
..outtstttttttsttro..
..outtstttttttsttro..
..outttttttttttssro..
..outttttttttttssro..
..outtttttttttsssro..
..osrtrtrtrtrtrsrro..
...ooooooooooooooo...
""")
_CARDIGAN_E = (18, 37, """
..oooooooooo..
.ouuttttttsuo.
ouutttttttssuo
outttttttttsuo
outttttttttsro
outttttttttsuo
outttttttttsuo
outttttttttsro
outttttttttsuo
outttttttttsuo
outtttttttssro
osrtrtrtrtrsuo
.oooooooooooo.
""")
_CARDIGAN_W = (18, 37, """
..oooooooooo..
.ousttttttsso.
ousstttttttsro
oustttttttssro
orstttttttssro
oustttttttssro
oustttttttssro
orstttttttssro
oustttttttssro
oustttttttssro
orsttttttsssro
ousrtrtrtrsrro
.oooooooooooo.
""")
_OPENSHIRT_S = (14, 37, """
.oooooo.......oooooo.
ouuuuuuo.....ouuttsro
ouuuuuuro...oruutssro
.outtruur...ruurtsro.
.outttrr.....rrttsro.
..outttr.....rttsro..
..outttr.....rttsro..
..outstr.....rtstro..
..outstr.....rtstro..
..outstr.....rtstro..
..outttr.....rttsro..
..outtsr.....rttsro..
..osssro.....orsrro..
...ooooo.....ooooo...
""")
_OPENSHIRT_N = (14, 36, """
.......ooooooo.......
.ooooouuuuuutttooooo.
ouuuurrrrrrrrrrrttsro
ouuuttttttttttttttsro
.ouutttttttttttttsro.
.osssssssssssssssrro.
..outttttrsttttttro..
..outttttrsttttttro..
..outttttrsttttttro..
..outttttrsttttttro..
..outttttrsttttttro..
..outttttrsttttttro..
..outttttrstttttsro..
..osstttttttttttsro..
...oosssssssssrroo...
.....oooooooooo......
""")
_OPENSHIRT_E = (18, 37, """
..oooooooooo..
.ouuuuuuur....
ouuttttttr....
outttttttr....
outtttttur....
outtttttur....
outtttttur....
outtttttur....
outtttttur....
outtttttur....
outtttttur....
outttttssr....
osttttssso....
.osssssso.....
..oooooo......
""")

_OPENSHIRT_W = (18, 37, """
..oooooooooo..
....ruuuuttso.
....rttttttsso
....rttttttsso
....rutttttsso
....rutttttsso
....rutttttsso
....rutttttsso
....rutttttsso
....rutttttsso
....rutttttsso
....rstttttsso
....osstttttso
.....osssssro.
......oooooo..
""")
# the colours an item was drawn in before: a look saved in them, or with none of its own, keeps them (src/sh1.js shMaps)
WAS = {'shirt': {'Q': '#4a201c', 'R': '#7a3a30', 'T': '#a65a48', 'U': '#d08a70'},
       'raglan': {'Q': '#2c1216', 'R': '#46201f', 'T': '#672f2e', 'U': '#924e46', 'l': '#5c5646', 'm': '#8a8270', 'n': '#b0a792', 'q': '#d8d0bc'}}

# what stands round his neck on an outer: a collar, a padded roll, the hood on his back
ITEM_NECK['openshirt'] = {'E': (20, 35, """
.oo.......
ouuoo.....
ouuuuooo..
orrruuuuo.
...rrruuo.
....rruuo.
.....ruuo.
"""), 'W': (20, 35, """
.......oo.
.....oouuo
..ooouuuuo
.ouuuurrro
.ouurrr...
.ouurr....
.ourr.....
""")}
ITEM_NECK['puffer'] = {'S': (19, 36, """
ouuuurttsso
outttrsssro
orrrrrrrrro
"""), 'N': (19, 35, """
ouuuuuttsso
outttttssro
orrrrrrrrro
"""), 'E': (20, 36, """
ouuuuttsso
outttsssro
orrrrrrrro
"""), 'W': (20, 36, """
ouuuuttsso
outttsssro
orrrrrrrro
""")}
ITEM_NECK['raincoat'] = {'E': (16, 35, """
...oooo.......
..ouuuuoo.....
.ouuuttttoooo.
ouuutttttruuto
ouuttttssrrrro
outtttssrooo..
otttsssro.....
.osssrro......
..ooooo.......
"""), 'W': (20, 35, """
.......oooo...
.....oouuuuo..
.oooouuttttso.
otuuruutttttso
orrrrsuuttttso
..ooorsstttsro
.....orsssssro
......orrssso.
.......ooooo..
""")}

_VEST_S = (14, 37, """
....ooo.......ooo....
....outr.....rtro....
...ouutr.....rttro...
...ouuttr...rtttro...
...outttr...rtttro...
...outtttr.rttttro...
...outttttrttttsro...
...outttuurttttsro...
...ourrrttrrrrtsro...
...outttuurttttsro...
...outttttrtttssro...
...osstttsrstttsro...
....oossssorsssoo....
......oooo.oooo......
""")
_VEST_N = (14, 37, """
....ooooooooooooo....
....outtttttttsro....
...otutttrtttssro....
...otutttrtttssro....
...outtttrtttssro....
...outtttrtttssro....
...outtttrttttsro....
...outtttrttttsro....
...ourrruuurrrrro....
...outttsrsttssro....
...outtttrttttsro....
...ossssstssssrro....
....oooooooooooo.....
""")
_VEST_E = (18, 37, """
....oooooooo..
..ouutttttrro.
.ourttttttrtro
.ourttttttrsro
.ourttttttruro
.ourttttttrsro
.ourttttttrsro
.outrrrrrrturo
.outrrrrtttsro
.outtttttttsro
.outttttttturo
.osstttttttsro
..ooosssssssro
.....oooooooo.
""")
_VEST_W = (18, 37, """
..oooooooo....
.orruttttsro..
orurttttttrro.
orurttttttrro.
ouurtttttsrro.
orurttttttrro.
orurttttttrro.
ouuttrrrrrsro.
oruttrrrrtsro.
orutttttttsro.
ouuttttttssro.
orutttttsssro.
orussssssooo..
.oooooooo.....
""")
_LONGCOAT_S = (14, 37, """
.oooooo.......oooooo.
ouuuuuuo.....ouuttsro
ouuutuuur...ruuttssro
.ouutruuur.ruurttsro.
.ouuttruuuruurtttsro.
..outttruuuurttttsro.
..outtturrurtttttsro.
..outtttttrrttttssro.
..outttttturtttttsro.
..outttttturttttssro.
..ourrrrttrrtrrrrsro.
..outttttturtttttsro.
..outttttturttttssro.
..outtsttturttsttsro.
.ouuttsttturttsttssro
.outttstttuorttsttsro
.outttstttuorttsttsro
.ouuutsuuuuorttttssro
.osssssssssorssssssro
..ooooooooo.oooooooo.
""")
_LONGCOAT_N = (14, 36, """
.......ooooooo.......
.ooooouuuuuutttooooo.
ouuuuuuuuuttttttttsro
ouuurrrrrrrrrrrrrtsro
.ouuttttttttttttssro.
.ouutttttttttttsssro.
..outttttttttttttsro.
..outtsttttttttstsro.
..outtsttttttttstsro.
..outttttttttttttsro.
..outttrutttsrtttsro.
..outttrrrrrrrtttsro.
..outtttttttttttssro.
..outtttttttttttssro.
..outtstttttttsttsro.
.ouuttstttttttsttssro
.outttsttsttttsttssro
.outttsttrttttsttssro
.ouuutsuurtttttttssro
.osssssssrssssssssrro
..ooooooooooooooooooo
""")
_LONGCOAT_E = (18, 37, """
..oooooooooo..
.ouuuuuuuttso.
ouuttrruuuutso
outttttrruuuro
outttttttrruro
outttttttttruo
outttttttttruo
outttttttttruo
outttttttttruo
outttttttttruo
ourrrrrrrrtruo
outttttttttruo
outttttttttruo
outtttsttttruo
outtttsttttruo
outtttsttttruo
outtttsttttruo
ouuutsuuuttruo
osssssssssssro
.oooooooooooo.
""")
_LONGCOAT_W = (18, 37, """
..oooooooooo..
.ouuuuuutttso.
ouuuuurrrttsro
oruuurrttttsro
oruurttttttsro
ourttttttttsro
ourtttttttssro
ourttttttttsro
ourttttttttsro
ourttttttttsro
ourtrrrrrrrrro
ourtttttttssro
ourtttttttssro
ourtttstttssro
ourtttstttssro
ourtttstttssro
ourtttstttssro
ouruttuuusttso
orsssssssssrro
.oooooooooooo.
""")
for _i in ('cardigan', 'openshirt', 'vest', 'longcoat'):
    ITEMS[_i] = {_f: globals()['_%s_%s' % (_i.upper(), _f)] for _f in 'SENW'}
    SLOT[_i] = ('outer', 'pl_outer_' + _i, {'outer': ('outer', 'cloth', {'r': 1, 's': 2, 't': 3, 'u': 4})})
    OUTER_OVER[_i] = 'shirt' if _i == 'vest' else 'tee'
PAL['cardigan'] = {'r': '#2a2c14', 's': '#464a22', 't': '#666a36', 'u': '#929858'}
PAL['openshirt'] = {'r': '#574d3c', 's': '#8d8168', 't': '#ada184', 'u': '#d6ccb0'}
PAL['vest'] = {'r': '#2a1420', 's': '#4a1e2c', 't': '#6e2e3a', 'u': '#9a4c4e'}
PAL['longcoat'] = {'r': '#1c1512', 's': '#382b22', 't': '#544235', 'u': '#947c64'}
# THE SECOND FIVE. THE RAINCOAT a yellow slicker, its hood lying on his back, a streak of gloss; THE PEACOAT navy, a broad collar and two rows of brass
# buttons; THE PUFFER quilted across in five rolls, a stand-up collar; THE TRENCH its cape over the shoulders behind, a belt with a buckle; THE WORK APRON
# leather, straps crossed over his back, tied behind with a bow, over any top's own sleeves.
_RAINCOAT_S = (14, 37, """
.ooooouo.....ouooooo.
ouuuuuuo.....outtssro
ouuuttuuoooooutttssro
.ouutttuuuuuutttssro.
.ouutttrrrrrrtttssro.
..outtttturtttttsro..
..oututtturtttttsro..
..oututtturtttttsro..
..oututtturtttttsro..
..outtttturtttttsro..
..ourrrrturtrrrrsro..
..ouuuuuturtuuutsro..
..outtttturtttttsro..
.ouuttttturtttttssro.
.ouutsttturttsttssro.
.ouutsttturttsttssro.
.ouutsttturttsttssro.
.ossssssssrsssssrrro.
..ooooooooooooooooo..
""")
_RAINCOAT_N = (14, 36, """
.......ooooooo.......
.ooooouuuuuutttooooo.
ouuuuuuuuuuttttttssro
ouuuouuuuuutttttossro
.ouuotuuuuttttsottro.
.outtottttttttsotsro.
..outtoottttsootsro..
..outttooooootttsro..
..outtttttttttttsro..
..outtutttttttttsro..
..outtutttttttttsro..
..outtutttttttttsro..
..outtttttttttttsro..
..outtttttttttttsro..
.ouuttttttttttttssro.
.ouutstttttttsttssro.
.ouutstttttttsttssro.
.ouutstttttttsttssro.
.osssssssstssssrrrro.
..ooooooooooooooooo..
""")
_RAINCOAT_E = (18, 37, """
..oooooooooo..
.ouuuuuuuuuto.
ouuuutttttuuto
orrrrrrrttttso
outttttttttrso
outtuttttttrso
outtuttttttrso
outtuttttttrso
outtuttttttrso
outttttttttrso
outtrrrrrttrso
outtuuuttttrso
outttttttttrso
outttstttttrso
outttstttttrso
outttstttttrso
outttstttttrso
ossssssssssrro
.oooooooooooo.
""")
_RAINCOAT_W = (18, 37, """
..oooooooooo..
.ouuuuuuuutso.
ouuuuttttuuuto
outtttrrrrrrro
ourttttttttsro
ourttutttttsro
ourttutttttsro
ourttutttttsro
ourttutttttsro
ourttttttttsro
ourttrrrrrtsro
ourttuuutttsro
ourttttttttsro
ourttttstttsro
ourttttstttsro
ourttttstttsro
ourttttstttsro
orsssssssssrro
.oooooooooooo.
""")
_PEACOAT_S = (14, 37, """
.oooooo.......oooooo.
ouuuuuuo.....ouuttsro
ouuuuuuur...ruuuttsro
.ouutuuuur.ruuuutsro.
.ouutrruuuruurrttsro.
..outttruururtttsro..
..outtttrurtttstsro..
..outttyttttytstsro..
..outtttttttttstsro..
..outttyttttytstsro..
..outtttttttttstsro..
..outttyttttytstsro..
..outtttttttttstsro..
..osssssssssssrsrro..
...ooooooooooooooo...
""")
_PEACOAT_N = (14, 36, """
.......ooooooo.......
.ooooouuuuuutttooooo.
ouuuuuuuuuuttttttssro
ouuuruuuuuuttttrttsro
.ouutrrrrrrrrrrttsro.
..outtttttttttttsro..
..outsttttttttstsro..
..outsttttttttstsro..
..outsttttttttstsro..
..outsttttttttstsro..
..outsttttttttstsro..
..outsttttttttstsro..
..outsttttttttstsro..
..outsttttttttstsro..
..ossssssssssssrrro..
...ooooooooooooooo...
""")
_PEACOAT_E = (18, 37, """
..oooooooooo..
.ouuuuuuuttso.
ouuuttruuuutso
outttttruuuuro
outttttttrruro
outttttttttrso
outttttttttrso
outttttttttyso
outttttttttrso
outttttttttyso
outttttttttrso
outttttttttyso
outttttttttrso
ossssssssssrro
.oooooooooooo.
""")
_PEACOAT_W = (18, 37, """
..oooooooooo..
.ouuuuuutttso.
ouuuuurtttttso
oruuuurttttsro
orurrttttttsro
osrttttttttsro
osrttttttttsro
osyttttttttsro
osrttttttttsro
osyttttttttsro
osrttttttttsro
osyttttttttsro
osrttttttttsro
orsssssssssrro
.oooooooooooo.
""")
_PUFFER_S = (14, 37, """
.oooooo.......oooooo.
ouuuuuuooooooouutssro
ouuuttuuuuuuuutttssro
..orrrrrrrrrrrrrrro..
.otuuuuuuuruuuttttro.
.outttttttrttttttsro.
.ottttttssrsssssssro.
..orrrrrrrrrrrrrrro..
.otuuuuuuuruuuttttro.
.outttttttrttttttsro.
.ottttttssrsssssssro.
..osrsrsrsrsrsrsrro..
...ooooooooooooooo...
""")
_PUFFER_N = (14, 36, """
.......ooooooo.......
.ooooouuuuuutttooooo.
ouuuuuuuuuuttttttssro
.oussssssssssssssrro.
..orrrrrrrrrrrrrrro..
.otuuuuuuutuuuttttro.
.outtttttttttttttsro.
.ottttttsstsssssssro.
..orrrrrrrrrrrrrrro..
.otuuuuuuutuuuttttro.
.outtttttttttttttsro.
.ottttttsstsssssssro.
..osrsrsrsrsrsrsrro..
...ooooooooooooooo...
""")
_PUFFER_E = (18, 37, """
..oooooooooo..
.ouuuuuuuuuto.
ouutttttuuutto
.orrrrrrrrrrro
ouuuuuuuttttso
outttttttttsro
ottttsssssssro
.orrrrrrrrrrro
ouuuuuuuttttso
outttttttttsro
ottttsssssssro
.osrsrsrsrsrro
..ooooooooooo.
""")
_PUFFER_W = (18, 37, """
..oooooooooo..
.ouuuuuuuttso.
ouuuutttttttso
orrrrrrrrrrro.
ouuuuuutttttso
outttttttttsro
otttttssssssro
orrrrrrrrrrro.
ouuuuuutttttso
outttttttttsro
otttttssssssro
osrsrsrsrsrro.
.ooooooooooo..
""")
_TRENCH_S = (14, 37, """
.oooooo.......oooooo.
ouuuuuuo.....ouuttsro
ouuuuuuur...ruuuttsro
.ouutuuuur.ruuuutsro.
.ouutrruuuruurrttsro.
..outttruururtttsro..
..outttyttttytstsro..
..outtttttttttstsro..
..outttyttttytstsro..
..outtttttttttstsro..
..onmmmmyvymmmmmllo..
..olllllylylllllllo..
..outtttttttttstsro..
..outttyttttytstsro..
.ouuttttttttttsttsro.
.ouutsttttttttsttsro.
.ouutsttttttttsttsro.
.ouutsttttttttsttsro.
.osssssssssssrsssrro.
..ooooooooooooooooo..
""")
_TRENCH_N = (14, 36, """
.......ooooooo.......
.ooooouuuuuutttooooo.
ouuuuuuuuuuttttttssro
ouuuruuuuuuttttrttsro
.ouuttssssssssttssro.
..outtttttttttttsro..
..outtttttttttttsro..
..orrtttttttttttrro..
..outrrrrrrrrrrtsro..
..outtttttttttttsro..
..outtttttttttttsro..
..onnmmmmmmmmmmmllo..
..olllllllllllllllo..
..outtttttttttttsro..
..outtttttttttttsro..
.ouuttttttttttttssro.
.ouutsttttsttsttssro.
.ouutsttttrttsttssro.
.ouutsttttrttsttssro.
.ossssssssrssssrrrro.
..ooooooooooooooooo..
""")
_TRENCH_E = (18, 37, """
..oooooooooo..
.ouuuuuuuttso.
ouuuttruuuutso
outttttruuuuro
outttttttrruro
outttttttttrso
outttttttttyso
orrrrrrttttrso
outttttttttyso
outttttttttrso
onmmmmmmmmyvmo
olllllllllyllo
outttttttttrso
outttttttttyso
outttstttttrso
outttstttttrso
outttstttttrso
outttstttttrso
ossssssssssrro
.oooooooooooo.
""")
_TRENCH_W = (18, 37, """
..oooooooooo..
.ouuuuuutttso.
ouuuuurtttttso
oruuuurttttsro
orurrttttttsro
osrttttttttsro
osyttttttttsro
osrttttrrrrrro
osyttttttttsro
osrttttttttsro
omvymmmmmmmmlo
ollylllllllllo
osrttttttttsro
osyttttttttsro
osrtttttsttsro
osrtttttsttsro
osrtttttsttsro
osrtttttsttsro
orsssssssssrro
.oooooooooooo.
""")
_APRON_S = (14, 37, """
.....................
......ts.....tr......
......ts.....tr......
.....ooooooooooo.....
.....ouuuuuuutso.....
.....outttttttso.....
.....outrrrrrtso.....
.....outuuuuttso.....
.....outttttttso.....
...oooutttttttsooo...
..orrrrrrrrrrrrrrro..
..outtttttttttttsro..
..outrrrrttrrrrtsro..
..outuuutttuuuttsro..
..outtttttstttttsro..
..outtttttstttttsro..
..osssssssssssssrro..
...ooooooooooooooo...
""")
_APRON_N = (14, 37, """
.....................
.....tr.......tr.....
......tr.....tr......
.......tr...tr.......
........tr.tr........
.........ttr.........
........tr.tr........
.......tr...tr.......
......tr.....tr......
.....tr.......tr.....
..orrrruutruutrrrro..
..oto...ts.st...oro..
..oto...t...t...oro..
..oto...........oro..
..oto...........oro..
..oto...........oro..
..osso.........osro..
..oooo.........oooo..
""")
_APRON_E = (18, 37, """
..............
.........uuso.
..........uuso
.......ooooooo
.......ouuutso
.......outttso
.......outttso
.......outttso
.......outttso
....ooouttttso
.orrrrrrrrrrro
.oo..ouuttttso
.....outttttso
.....outttttso
.....outttttso
.....outttttso
.....osssssrro
.....ooooooooo
""")
_APRON_W = (18, 37, """
..............
.ouut.........
ouur..........
ooooooo.......
ouurtro.......
outrtro.......
outrtro.......
outttro.......
outttro.......
outtttsooo....
orrrrrrrrrrro.
outttttro..oo.
outttttro.....
outttttro.....
outttttso.....
outttttso.....
osssssrro.....
ooooooooo.....
""")
_METAL = ('metal', 'cloth', {'x': 2, 'y': 3, 'v': 4})
for _i in ('raincoat', 'peacoat', 'puffer', 'trench', 'apron'):
    ITEMS[_i] = {_f: globals()['_%s_%s' % (_i.upper(), _f)] for _f in 'SENW'}
    SLOT[_i] = ('outer', 'pl_outer_' + _i, {'outer': ('outer', 'cloth', {'r': 1, 's': 2, 't': 3, 'u': 4})})
    OUTER_OVER[_i] = 'tee'
for _i in ('peacoat', 'trench'):
    SLOT[_i][2]['metal'] = _METAL
SLOT['trench'][2]['outer2'] = ('outer2', 'cloth', {'l': 1, 'm': 2, 'n': 3})
_BRASS = {'x': '#8a6a2c', 'y': '#b89a4a', 'v': '#e6cc80'}
PAL['raincoat'] = {'r': '#4e3810', 's': '#80621c', 't': '#b08a2a', 'u': '#dcb850'}
PAL['peacoat'] = dict(_BRASS, r='#10131c', s='#1c2230', t='#2a3246', u='#4a5672')
PAL['puffer'] = {'r': '#3a1412', 's': '#5c2320', 't': '#8a3428', 'u': '#bc5a42'}
PAL['trench'] = dict(_BRASS, r='#4a3c26', s='#776244', t='#a08a62', u='#c8b488', l='#2e2414', m='#4c3c24', n='#6a5838')
PAL['apron'] = {'r': '#26160d', 's': '#402617', 't': '#573622', 'u': '#865b38'}
# HIS LAST TOPS. THE POLO a spread collar, a buttoned placket, his tee's short sleeves with a ribbed hem; THE RAGLAN its pale sleeves run up to the neck
# on a slant; THE WESTERN SHIRT a yoke in a second cloth, pointed on the chest and behind, pearl snaps; THE UNIFORM a tunic with a stand-up collar,
# brass buttons, two breast pockets and a belt.
_POLO_S = (14, 37, """
.ooooooVo...oVoooooo.
oUUUUTQVVo.oVVQTRRRQo
oUUUTTQVVVoVVVQTTRRQo
.oUUTTTQQQUQQQTTRRQo.
.oUTTTTTTQUQTTTRRRQo.
..oUTTTTTQVQTTRRRQo..
...oTTTTTQQQTTRRQo...
...oUTTTTTTTRRRRQo...
...oTTTTTTTRRRRQQo...
...ooooooooooooooo...
""")
_POLO_N = (14, 36, """
.......ooooooo.......
.oooooUUUUUUTTTooooo.
oUUUUQQQQQQQQQTTRRRQo
oUUUTTTTTTTTTTTRRRRQo
.oUUTTTTTTTTTTTRRRQo.
.oUTTTTTTTTTTTRRRRQo.
..oUTTTTTTTTRRRRQQo..
...oTTTTTTTTRRRQQo...
...oTTTTRTTRRRRQQo...
...oTTTTTTRRRRQQQo...
...ooooooooooooooo...
""")
_POLO_E = (19, 37, """
.oooooooooo..
oUUUUUUUTTRo.
oUUTTTTTTTRRo
oUTTTTTTTTQUo
oUTTTTTTTTQUo
oUTTTTTTRRQVo
oUTTTTTTRRQUo
.oTTTTTRRRQQo
.oTTTTRRRRQQo
.ooooooooooo.
""")
_POLO_W = (18, 37, """
..oooooooooo.
.oUUUUUUTTRo.
oUUTTTTTTTRRo
oUQTTTTTTTRRo
oUQTTTTTTRRQo
oVQUTTTTRRRQo
oUQTTTTTRRRQo
oQQTTTTTRRQo.
oTTTTTRRRQQo.
.ooooooooooo.
""")
_RAGLAN_S = (14, 37, """
.oooooo.......oooooo.
onqqqnl.......lnnmmlo
oqqqnnlmooooomlnnmmlo
.oqqnnnlmmmmmlnnnmlo.
.oqnnnnRRRRRRRnnnmlo.
..oqnnRUTTTTTTRnnmo..
...onUUTTTTTTTRRmo...
...oUUTTTTTTTRRRQo...
...oUTTTTTTTTRRRQo...
...oTTTTTTTTRRRRQo...
...oRRRRRRRRRQQQQo...
...ooooooooooooooo...
""")
_RAGLAN_N = (14, 37, """
.oooooo.......oooooo.
onqqqnlmmmmmmmlnnmmlo
oqqqnnnRRRRRRRnnnmmlo
.oqqnnnUTTTTTRnnnmlo.
.oqnnnUTTTTTTTRnnmlo.
..oqnUUTTTTTTTRRnmo..
...oUUTTTTTTTTRRRo...
...oUTTTTTTTTRRRQo...
...oUTTTTTTTTRRRQo...
...oTTTTTTTTRRRRQo...
...oRRRRRRRRRQQQQo...
...ooooooooooooooo...
""")
_RAGLAN_E = (19, 37, """
.oooooooooo..
oUTnnnnnmRRo.
oUTqnnnnmmRRo
oUTTnnnnmRRRo
oUTTTTTTTRRQo
oUTTTTTTTRRQo
oUTTTTTTRRRQo
.oTTTTTTRRRQo
.oTTTTTTRRRQo
.oTTTTTRRRRQo
.oRRRRRRQQQQo
.ooooooooooo.
""")
_RAGLAN_W = (18, 37, """
..oooooooooo.
.oUTqnnnmmRo.
oUUqqnnnmmRRo
oUUTnnnnmRRQo
oUTTTTTTTRRQo
oUTTTTTTTRRQo
oUTTTTTTRRRQo
oUTTTTTTRRQo.
oUTTTTTTRRQo.
oTTTTTTRRRQo.
oRRRRRRQQQQo.
.ooooooooooo.
""")
_WESTERN_S = (14, 37, """
.oooooo.......oooooo.
onnqQUUo.....oUUQnmlo
oqqnnQUUo...oUUQnmmlo
.oqnnnQUUo.oUUQnnmlo.
.olnnnnlQQyQQnnnllQo.
..oUlnnlTTUQTlnlRQo..
...oTllTTUyQTlRRQo...
...oUTTTTTUQTRRRQo...
...oTTTTTTUyTRRRQo...
...oTTTTTTUQRRRQQo...
...ooooooooooooooo...
""")
_WESTERN_N = (14, 36, """
.......ooooooo.......
.oooooUUUUUUTTTooooo.
oqqqqQQQQQQQQQnnmmmlo
oqnnnnnnnnnnnnnnmmmlo
.oqnnnnnnnnnnnnnmmlo.
.olllnnnnnnnnnnlllQo.
..oUTlllnnnnlllRRQo..
...oTTTTTllTTRRRQo...
...oUTTTTTTTRRRRQo...
...oTTTTRTTRRRRQQo...
...oTTTTTTRRRRQQQo...
...ooooooooooooooo...
""")
_WESTERN_E = (19, 37, """
.oooooooooo..
oqqnnnnnnnmo.
oqqnnnnnnnnmo
oqnnnnnnnnnmo
olnnnnnnnnnlo
oUllnnnnlllRo
oUTTlTTTRUyQo
.oTTTTTTRUQQo
.oTTTTTRRUyQo
.oTTTTRRRUQQo
.ooooooooooo.
""")
_WESTERN_W = (18, 37, """
..oooooooooo.
.oqnnnnnnmmo.
oqqnnnnnnmmlo
oqnnnnnnnmmlo
olnnnnnnnmllo
oUlllnnnllRQo
oUyTTTTlTRRQo
oUQTTTTTRRQo.
oUyTTTTRRRQo.
oUQTTTRRRQQo.
.ooooooooooo.
""")
_UNIFORM_S = (14, 37, """
.oooooo.......oooooo.
oUUUUTUUoooooUUTRRRQo
oUUUTTTQUUUQQTTTRRRQo
.oUUTTTTTQyQTTTTRRQo.
.oUTQQQQTTUQTQQQRRQo.
..oUUyUTTUyTTUyURQo..
...oUTTTTUQTTRRRQo...
...oTTTTTUyTTRRRQo...
...oTTTTTUQTTRRRQo...
...oqqnnnyvynnnmmo...
...ommmmmmymmmmmmo...
..oUTTTTTTUQTTRRRQo..
..oUUUTTTTUQTTRRRQo..
..ooooooooooooooooo..
""")
_UNIFORM_N = (14, 36, """
.......ooooooo.......
.oooooUUUUUUTTTooooo.
oUUUUUUUUUUUTTTRRRRQo
oUUUQQQQQQQQQQQRRRRQo
.oUUTTTTTTTTTTTRRRQo.
.oUTTTTTTTTTTTRRRRQo.
..oUTTTTTTTTRRRRQQo..
...oTTTTTTTTRRRQQo...
...oTTTTRTTRRRRQQo...
...oTTTTTTRRRRRQQo...
...onnnnnnnnnnnmmo...
...ommmmmmmmmmmmmo...
..oUTTTTTTQTTTRRRQo..
..oUUUTTTTQTTTRRRQo..
..ooooooooooooooooo..
""")
_UNIFORM_E = (19, 37, """
.oooooooooo..
oUUUUUUUTTRo.
oUUTTTTTTTRRo
oUTTQQQQTTUyo
oUTTUUUyTTURo
oUTTTTTTRRUyo
oUTTTTTTRRURo
.oTTTTTRRRUyo
.oTTTTTRRRURo
.onnnnnnnnyvo
.ommmmmmmmmyo
oUTTTTTTRRURo
oUUUTTTTRRURo
ooooooooooooo
""")
_UNIFORM_W = (18, 37, """
..oooooooooo.
.oUUUUUUUTRo.
oUUUTTTTTTRQo
oyUTTQQQQTRQo
oRUTTyUUUTRQo
oyUTTTTTTRRQo
oRUTTTTTTRRQo
oyUTTTTTRRQo.
oRUTTTTTRRQo.
ovynnnnnnnmo.
oymmmmmmmmmo.
oRUTTTTTTRRQo
oRUUUTTTTRRQo
ooooooooooooo
""")
for _i in ('polo', 'raglan', 'western', 'uniform'):
    ITEMS[_i] = {_f: globals()['_%s_%s' % (_i.upper(), _f)] for _f in 'SENW'}
    SLOT[_i] = ('top', 'pl_top_' + _i, {'top': _TOP})
_TOP2 = ('top2', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4})
SLOT['raglan'][2]['top2'] = SLOT['western'][2]['top2'] = _TOP2
SLOT['uniform'][2]['top2'] = ('top2', 'cloth', {'l': 2, 'm': 3, 'n': 4, 'q': 5})      # (a dark belt, drawn in the light steps of its colour)
SLOT['polo'][2]['top'] = ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4, 'V': 5})      # (V: the collar)
SLOT['turtleneck'][2]['top'] = SLOT['polo'][2]['top']          # (V: the roll)
SLOT['western'][2]['metal'] = ('metal', 'cloth', {'y': 3})
SLOT['uniform'][2]['metal'] = ('metal', 'cloth', {'y': 3, 'v': 4})
PAL['polo'] = {'Q': '#10242a', 'R': '#1a363a', 'T': '#24484a', 'U': '#5f8c8e', 'V': '#94b8b8'}
PAL['raglan'] = {'Q': '#645f58', 'R': '#868077', 'T': '#a8a297', 'U': '#c6c0b4', 'l': '#182a22', 'm': '#244033', 'n': '#335a45', 'q': '#6a967d'}
PAL['western'] = {'Q': '#3c1c10', 'R': '#62321c', 'T': '#8a4a2a', 'U': '#be8058', 'l': '#54402a', 'm': '#7e6340', 'n': '#a8865a', 'q': '#d2b890', 'y': '#d8d0c0'}
PAL['uniform'] = {'Q': '#262b1e', 'R': '#3f472f', 'T': '#5a6440', 'U': '#929d84', 'l': '#1c1510', 'm': '#2a2018', 'n': '#52443a', 'q': '#7c6c60', 'y': '#b89a4a', 'v': '#e6cc80'}


def _ribbed(g):
    """his tee's sleeve at rest, its last row of cloth a rib"""
    x, y, rows = g
    rows = rows.strip('\n').split('\n')
    n = max(j for j, r in enumerate(rows) if set(r) & set('QRTU'))
    return x, y, '\n'.join(''.join({'U': 'T', 'T': 'R', 'R': 'Q'}.get(c, c) for c in r) if j == n else r for j, r in enumerate(rows))


import him_f as _HM
for _i in ('uniform',):                         # (its collar stands round his neck as the shirt's does; the polo's, the western's and the raglan's band below)
    ITEM_NECK[_i] = {'E': _SHIRT_NECK_E, 'W': _SHIRT_NECK_W, 'N': _SHIRT_NECK_N}
ITEM_NECK['polo'] = {'E': (20, 37, """
.oVVVVVUo..
..QQQQQVVU.
......QQVVU
........QV.
"""), 'W': (18, 37, """
...oVVVVUUo..
..VVUQQQQQ...
.VVUQQ.......
..VQ.........
"""), 'N': (19, 36, """
.oVVVVUUUo.
oVVVVVUUUTo
oQQQQQQQQQo
""")}
ITEM_NECK['western'] = {'E': (20, 37, """
.oUUUUUTo..
..QQQQQUUT.
......QQQQ.
"""), 'W': (18, 37, """
...oUUUUTTo..
..UUTQQQQQ...
..QQQQ.......
"""), 'N': _SHIRT_NECK_N}
ITEM_NECK['raglan'] = {'E': (20, 37, """
.onnmmmmo..
.......mml.
"""), 'W': (18, 37, """
...onnmmmmo..
..nnm........
""")}
ITEM_FRONT['polo'] = {_f: [_ribbed(_g) for _g in _HM.ITEM_FRONT['tee'][_f]] for _f in 'SENW'}
