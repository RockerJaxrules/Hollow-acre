"""him_clothes_f.py: the male player's clothes at rest beyond his first tee, trousers and boots (him_f.py): the SHIRT, the JEANS, the OVERALLS
and the JACKET, every pixel typed by hand. Same places and paint order as him_f's items: ITEMS[<id>][F] is the body part,
ITEM_FRONT[<id>][F] what lies over his arms (the sleeves). Each item has its own colours (PAL) and slots (SLOT: the wardrobe slot, the sheet,
the letters' steps, as clothes_f.ITEM_SLOT). him_clothes.py composes, checks and shows them.
"""
ITEMS, ITEM_FRONT = {}, {}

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

# THE JEANS (the maker's work trousers): dark blue denim on his trousers' own legs, slanted front pockets, a fly, a turn-up of two rows with
# its shadow on the boots; from behind two patch pockets, the right leg a step darker.
_WORKTROUSERS_S = (17, 46, """
oHHHHHHHHHHHHHo.
oNGMMMMGMMMGHGo.
oNMGMMMGMMGMHGo.
oNMMMMHoMMMMHGo.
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
..oNMMMMGMHHo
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
.oMNNNNMGMNNNNHo
.oNHHHHMGMHHHHGo
.oNHHHHMoMHHHHGo
.oNMHHMMoMMHHHGo
.oNMMMMHoMMMHHGo
.oNMMMHHoMMHHHGo
.oNMMMMHoMMMHHGo
oNNNNNMo.oMMMMHo
oNNNNMMo.oMMMHHo
oGGGGGGo.oGGGGGo
""")
_WORKTROUSERS_W = (19, 46, """
oHHHHHHHHHo..
oNNMGMMMHHo..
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
outttso.outttsro
ossssro.ossssrro
""")
_OVERALLS_E = (18, 38, """
...nl.....nl..
...nl.....nl..
...nl.....nl..
...nl.....nl..
...nl....rutso
...nl....rutso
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
outtttso.ottssro
osssssro.osssrro
""")
_OVERALLS_W = (18, 38, """
..nl.....nl...
..nl.....nl...
..nl.....nl...
..nl.....nl...
outtr....nl...
outtr....nl...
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
ouuttttsnnnmmo
ouutttttttssuo
ouutttttttssuo
outtttttttssuo
outtttttttssuo
outttttttsssuo
outttttttsssuo
ossssssssrrrro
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
oqqnnsttttssro
oustttttttssro
oustttttttssro
oustttttttssro
oustttttttssro
oustttttttssro
ousttttttsssro
orrssssssssrro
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
    'shirt': {'Q': '#4a201c', 'R': '#7a3a30', 'T': '#a65a48', 'U': '#d08a70'},
    'worktrousers': {'G': '#1a2438', 'H': '#2a3a56', 'M': '#3c5478', 'N': '#6680a8'},
    'overalls': {'r': '#3a2614', 's': '#583a20', 't': '#7c5632', 'u': '#a98350', 'l': '#6a5836', 'n': '#dcc490'},
    'jacket': {'r': '#2a1812', 's': '#4a2c1e', 't': '#70442c', 'u': '#9c6844', 'l': '#85765c', 'm': '#aa9a7a', 'n': '#d0c29e', 'q': '#e8dec2'},
}
OUTER_OVER = {'overalls': 'tee', 'jacket': 'tee'}
