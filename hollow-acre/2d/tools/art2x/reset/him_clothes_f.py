"""him_clothes_f.py: the male player's clothes at rest beyond his first tee, trousers and boots (him_f.py): the SHIRT, the JEANS, the OVERALLS
and the JACKET, every pixel typed by hand. Same places and paint order as him_f's items: ITEMS[<id>][F] is the body part,
ITEM_FRONT[<id>][F] what lies over his arms (the sleeves). Each item has its own colours (PAL) and slots (SLOT: the wardrobe slot, the sheet,
the letters' steps, as clothes_f.ITEM_SLOT). him_clothes.py composes, checks and shows them.
"""
ITEMS, ITEM_FRONT = {}, {}

# THE SHIRT: a work shirt in brick red, open at the neck between two collar points, a lit placket with its buttons, the sleeves rolled
# to the elbow (a dark line and a lit band), a shirt tail that hangs a row longer in the middle; from behind the collar's band, a
# yoke seam and a pleat.
_SHIRT_S = (14, 37, """
.oooooo.......oooooo.
oUTTQUU.......UTQRRQo
oUTTTQUU.....UTQTRRQo
.oUTTTQUo...oTQTRRQo.
.oUTTTTTUoooTTTRRRQo.
..oUTTTTTUQTTTRRRQo..
...oTTTTTUQTTRRRQo...
...oTTTTTUUTTRRRQo...
...oUTTTTUQTTRRRQo...
...oTTTTTUUTRRRRQo...
...ooTTTTUQTRRRQoo...
.....ooooo.ooooo.....
""")
_SHIRT_E = (18, 37, """
.oooooooooooooo..
oUUTTTTTTUUUURRo.
oUUTTTTTTQUUQRRo.
oUUTTTTTTTQQTRRRo
oUTTTTTTTTTTRRRQo
oUTTTTTTTTTRRRQo.
.oTTTTTTTTRRRQo..
..oTTTTTTTRRRQo..
..oTTTTTTRRRRQo..
.oTTTTTTRRRRRQo..
.oTTTTTRRRRRQo...
..ooooooooooo....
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
_SHIRT_W = (15, 37, """
..oooooooooooooo.
.oTUUUUTTTTTTRRQo
.oUQUUQTTTTTTRRQo
oUUTQQTTTTTTTRRQo
oUUTTTTTTTTTRRRQo
.oUUTTTTTTTTRRRQo
..oUUTTTTTTRRRQo.
..oUUTTTTTRRRQo..
..oUTTTTTRRRRQo..
..oUTTTTTRRRRQQo.
...oUTTTTRRRRRQo.
....ooooooooooo..
""")
_SHIRT_FRONT_S0 = (13, 40, """
oUUTo
oUTTo
oTTRo
oRRQo
oUUTo
oTTRo
ooooo
""")
_SHIRT_FRONT_S1 = (31, 40, """
oTRQo.
oTRQo.
oRRQo.
oRQQQo
oUTTRo
oTRRQo
oooooo
""")
_SHIRT_FRONT_E0 = (22, 38, """
oUUTo.
oUTTo.
oTTRo.
oTTRo.
oRRQo.
oUUTo.
oTTRRo
oooooo
""")
_SHIRT_FRONT_N0 = (12, 40, """
.oUUTo
.oUTTo
.oTTRo
oRRRQo
oUUUTo
oTTTRo
oooooo
""")
_SHIRT_FRONT_N1 = (30, 40, """
.oTRQo
.oTRQo
.oRRQo
.oRQQo
.oUTTo
.oTRRo
oooooo
""")
_SHIRT_FRONT_W0 = (22, 38, """
.oUUTo
.oUTTo
.oTTRo
.oTTRo
.oRRQo
.oUUTo
oTTRRo
oooooo
""")
ITEMS['shirt'] = {'S': _SHIRT_S, 'E': _SHIRT_E, 'N': _SHIRT_N, 'W': _SHIRT_W}
ITEM_FRONT['shirt'] = {'S': [_SHIRT_FRONT_S0, _SHIRT_FRONT_S1], 'E': [_SHIRT_FRONT_E0], 'N': [_SHIRT_FRONT_N0, _SHIRT_FRONT_N1], 'W': [_SHIRT_FRONT_W0]}

# THE JEANS (the maker's work trousers): dark blue denim on his trousers' own legs, slanted front pockets, a fly, turned-up cuffs over
# the boots; from behind two patch pockets, the right leg a step darker.
_WORKTROUSERS_S = (17, 46, """
oHHHHHHHHHHHHHo.
oNGMMMMGMMMGHGo.
oNMGMMMGMMGMHGo.
oNMMMMHoMMMMHGo.
oNNMMMHoNMMMHGo.
oNNMMMHoNMMHHGo.
oNMMMMHoNMMHHGo.
oNMMMHHoMMMHHGo.
oNMMMHo.oMMMHHGo
oNNNNNo.oNNNNNMo
oMMMMHo.oMMMMHGo
""")
_WORKTROUSERS_E = (18, 46, """
.oHHHHHHHHHHHHo
oNNMMMMMMGMMHGo
.oNHHMMMMGMHGo.
..oHHMMMMMHHo..
..oNNMMMMHHo...
..oGNMMMMHHo...
.oGHoNNMMHHo...
.oGHooNMMHHo...
.oGHo.oNMMHHo..
oNMHo.oNNNNMo..
oHHGo..oMMMHo..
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
oNMMMMHo.oMMHHGo
oNNNNNMo.oMMMMHo
oMMMMHHo.oHHHHGo
""")
_WORKTROUSERS_W = (17, 46, """
oHHHHHHHHHHHHo.
oNNMGMMMMMMMHGo
.oNMGMMMMMGGGo.
..oNNMMMMMGGo..
...oNNMMMMHHo..
...oNNMMMHHGo..
...oNNMMHHoHGo.
...oNMMMHooHGo.
..oNNMMHo.oHGo.
..oNNNNMo.oMMHo
..oMMMHo..oHHGo
""")
ITEMS['worktrousers'] = {'S': _WORKTROUSERS_S, 'E': _WORKTROUSERS_E, 'N': _WORKTROUSERS_N, 'W': _WORKTROUSERS_W}

# THE OVERALLS, an outer over the tee: tobacco canvas, two straps with brass buckles to a bib with a pocket, cut in under the arms so that
# the tee shows, straight legs to the boots; from behind the straps meet over the waist; side on the bib lies on the chest.
_OVERALLS_S = (17, 38, """
..ut.......ts...
..ut.......ts...
..ut.......ts...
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
..........ut....
..........ut....
..ts.......ut...
..ts.......nl...
..ts......ruuuso
..ts.....ruttso.
...s....rutttso.
...ruuuuuttttso.
.ouuuuuuutttsso.
outttttttrttsso.
.outttttrttsso..
..outtttttsso...
..outttttsso....
..orutttttso....
.orsouttttso....
.orsootttsso....
.orso.otttsso...
otsro.outttso...
osrro..osssro...
""")
_OVERALLS_N = (16, 38, """
..ut.........ts.
..ut.........ts.
...ut.......ts..
....ut.....ts...
.....ut...ts....
......uttts.....
......rutsr.....
....ruuuuttsr...
.ouuuuuuttttssso
.outttttttttssso
.ourrrrtrtrrrrso
.ourttrtotrttrso
.outttttottttsso
.outtttsottttsso
.outttssotttssro
.outtttsottttsro
outtttso.ottssro
outtttso.ottssro
osssssro.osssrro
""")
_OVERALLS_W = (16, 38, """
...ut...........
...ut...........
..ut........sr..
..nl........sr..
ouuutr......sr..
.ouuttr....sr...
.ouutttr...sr...
.ouuutttttttr...
.ouuuuuuttttsso.
.ouuttrttttttsso
..ouutrtttttsso.
...ouutttttsso..
....ouuttttsso..
....ouutttssro..
....ouuttssosro.
....outttsoosro.
...ouuttso.osro.
...ouuttso.ossro
...osssro..osrro
""")
ITEMS['overalls'] = {'S': _OVERALLS_S, 'E': _OVERALLS_E, 'N': _OVERALLS_N, 'W': _OVERALLS_W}

# THE JACKET, an outer over the tee: brown suede with a cream shearling collar and cuffs, worn open, square over the hips.
_JACKET_S = (14, 37, """
.oooooo.......oooooo.
ouuuqqn.......nnmssro
ouuuqqnn.....nnmmssro
.ouutqnnr...rnmmtsro.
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
.oooooooooooooo
ouutqqqqqqnnmo.
ouuttsqnnnnmmr.
ouutttttsnnnmr.
ouuttttttttsur.
ouutttttttsur..
ouutttttttsur..
outttttttssur..
outttttttssur..
ottttttttssur..
ossssssssrrro..
.ooooooooooo...
""")
_JACKET_N = (14, 37, """
.oooooo.......oooooo.
ouuuqqqqqqqqnnnmmssro
ouuutnnnnnnnmmmmtssro
.ouutsssssssssssssro.
.ouuuuttttttttssssro.
..ouuutttttttssssro..
..ouutttttttsssssro..
..ouuttttttttsssrro..
..outtttttttssssrro..
..outttttttsssssrro..
..ossssssssssrrrrro..
...ooooooooooooooo...
""")
_JACKET_W = (17, 37, """
oooooooooooooo.
.oqqqqqnnnmtsro
.rqqnnnnmmstsro
.rqnnnsttttssro
.ruuuttttttssro
..ruutttttttsro
..ruutttttttsro
..ruutttttttsro
..rutttttttssro
..rutttttttssro
..orrsssssssrro
...ooooooooooo.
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
_JACKET_FRONT_S1 = (30, 40, """
.ottso..
.ottsro.
.ottsro.
.ottssro
.ottssro
.onnmmlo
onmmllo.
ooooooo.
""")
_JACKET_FRONT_E0 = (21, 38, """
ouuuto..
ouutto..
ouutso..
ouutso..
outtso..
outtso..
outttso.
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
_JACKET_FRONT_W0 = (21, 38, """
..ouuuto
..ouutto
..ouutso
..ouutso
..outtso
..outtso
.ouuttso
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
    'overalls': {'r': '#3a2614', 's': '#5f4024', 't': '#8a643a', 'u': '#b48e5a', 'l': '#6a5830', 'n': '#d8c07a'},
    'jacket': {'r': '#2a1812', 's': '#4a2c1e', 't': '#70442c', 'u': '#9c6844', 'l': '#85765c', 'm': '#aa9a7a', 'n': '#d0c29e', 'q': '#e8dec2'},
}
OUTER_OVER = {'overalls': 'tee', 'jacket': 'tee'}
