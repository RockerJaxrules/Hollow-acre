"""Her (female body): every pixel typed by hand. Letters: core.body_palette. '.' empty.
Frame coords: 48x64, soles on row 61, top of the hair on row 17 (today's player height, 45 px).
Each grid: (x0, y0, rows). Column 0 of a grid sits at frame x0. Arms and legs are shared parts (grids_shared.py),
placed at this body's own shoulder columns (ARM_X)."""

ARM_X = {'S': (15, 30)}   # left arm part's x0, right arm part's x0, facing S

# ---- head facing S: x0 14, y0 17 (frame centre x24 = column 10); rows y17-y36 ----------------------------------------
HEAD_S = (9, 17, """
..........ooooooooooooo........
........oBEEFFFFEDDDDCCoo......
......oBEEDCFFEEDDDDDDCCCo.....
.....oBEFFCDEDDDDDDDEFDCCCo....
....oBEFECDDDDDDDDDDDEEDDCCo...
...oBEFFEDDDDDDCCA3BDCCBCCCo...
...oBEDEDDDDCCCA234ADCCBCCBCo..
..oEBDDEDCCCA22344332CDBCCBCo..
..oEBDDECCA4DD443DDD32CDCCBCo..
..oEBDDDC3444343333322CDCBBCo..
.oEFBDCDCooooo333oooooCDCBBDCo.
.oFEBEBDCowgiw333wgiwoCCBDBDCo.
.oEDBEBDC3wijw333wijw2CCBDBDCo.
.oDDBDBDC34jj33333jj32CCBDBCCo.
.oDDBDBDCbb433332333bbCCBDBCCo.
oDDCDCBDC33433p33p33322CCBDBCCo
oDCCACBDCo33333pp3322oCCBDACCBo
oCACoCBDCCoo3343322ooCCCBDoCACo
oBACooooooooooooooooBCCCADoCACo
oCBo........o22111o.oooooooooo.
.oo............................
""")

# ---- torso facing S, no arms: x0 18, y0 37; rows y37 (shoulder line) - y48 (hips) ------------------------------------
TORSO_S = (18, 37, """
oooxyvyyxoooo
QUUTxvyxTRRRQ
QUUUTyxTTRRRQ
QUUTTxRTTTRRQ
QTRQQRRRQQRRQ
oQUTTTTRRRRQo
oQUTTTTTRRRQo
oQUTTTTRRRRQo
oQUQTTTRRQRQo
oQUTQTTRQRRQo
okkkkkKJkkkko
.oNMMMHHHHGo.
""")

# ---- head facing E (profile): x0 13, y0 17; rows y17-y36. The bob hangs behind the cheek, the fringe over the brow,
# one eye at the front, the nose a pixel past the face line, the jaw tucked into the bob ------------------------------
HEAD_E = (11, 17, """
.......BBBBBBBooo......
.....BBEEEFFFFDDDoo....
....BEFFFEEDDDDDDDCo...
...BEFFEEDDDDDDDDDDCo..
...BEEDDDDDDDDDDDDDCo..
...BEDDCDDDDDDCCDDDCo..
...BEDDCEDDDDCCDDDCCo..
...BDEDCEDDDCCACA332o..
...BDEDCDEDB22233DD3o..
...BDDDCDEDB22234333o..
...BEDDCDDDB2223ooo3o..
...BEDDCDDDB2223wgi3o..
...BDDDCDDDB2223wij33o.
...BDDDCDDCB222b3jj32o.
...BDDCCDDCB222b3333o..
...BDCACDCCB2223333po..
..oDCACDCACB22233343o..
..oCACBCACCCCB12233o...
..oCABCACABACBooooo....
...oCBoCBBoBo1122o.....
....oo.ooo.o...........
""")

# ---- torso facing E, no arms: x0 18, y0 37; rows y37-y48. The bust a soft step out at the front, the waist in ------
TORSO_E = (17, 37, """
..oooUUxyyvxoo..
..oUUUUTTxyvxRo.
..oUUUTTTTTxyURo
..oUUTTTTTTTxTRo
..oUTTTTTTTQQRQo
..oUTTTTTTTRRQo.
...oTTTTTTTRQo..
...oUTTTTTTRQo..
...oUTTTQTRRQo..
...oUTTQTTRRQo..
...okkkkkkkkKo..
..oNMMMMMMHHHo..
""")

# ---- the hem's follow-through on the walk: the tips lag the body's bob by a frame (lifted on the frames after a rise).
# HEM_S_UP replaces the last two head rows (y35-y36) facing S; HEM_E_UP the last three (y35-y37) facing E -------------
HEM_S_UP = """
oBACooooooooooooooooBCCCADoCACo
oooo........o22111o.oooooooooo.
...............................
"""
HEM_E_UP = """
..oCABCACCACBoooooo....
...oooooooooo1122o.....
.......................
"""

# ---- facing N (from behind): x0 14, y0 17; the bob's back in three big clumps under one crescent -----------------
HEAD_N = (9, 17, """
..........ooooooooooooo........
........oBEEFFFFEDDDDCCoo......
......oBEEDCFFEEDDDDDDCCCo.....
.....oBEFFCDEDDDDDDDEFDCCCo....
....oBEFECDDDDDDDDDDDEEDDCCo...
...oBEFFEDCEEDDDDDEEDDCCDCCo...
...oBEEDDDCDEDDDDDDEDDCCDCCCo..
..oEDEDDDCBDEDDDCDDEDCBCDCCCo..
..oEDDEDDCBDDEDDCDDDECBCDCCCo..
..oDEDDDCBDDDEDDCDDDDCBCCDCCo..
.oEDEDDDCBDDDDDDBDDDDDCCCDCCCo.
.oDEDDDDCBDDDDDDBDDDDDDCCCDCCo.
.oDDDDDDCBDDDDDCBDDDDDCCCCDCCo.
.oDDDDDCBDDDDDDCBDDDDCCCCCBCCo.
.oDDCDDCBDDDDDCCBDDDCCCCCCBCCo.
oDDCDDCCBDDDDDCCCBDDCCCCCCBCCCo
oDCADCCAoDDCCCCCAoDCCCCCCAoCCCo
oCACDCAAoCCCCCAACoCCCCAACCoCACo
oBACCAACoBCAACBBCoACBBCAACoACBo
oCBCACBCoCBCAACBCoCACBCACBoCABo
oCACCBAoooooooooooBCACCBACoooo.
.oCBAoo...........oCACCBoo.....
..ooo..............oCBoo.......
....................oo.........
""")
TORSO_N = (18, 37, """
oooxyyyyxoooo
QUUUTTTTRRRRQ
QUUTTTTTRRRRQ
QUUTTTTRRRRRQ
QUTTTTTRRRRQQ
oQUTTTTRRRRQo
oQUTTTTRRRRQo
oQUTTTRRRRQQo
oQUQTTTRRQRQo
oQUTQTTRQRRQo
okkkkkkkkkkko
oNMMMMHHHHHGo
""")

# ---- facing W: x0 15, y0 17; the face toward the light (lit cheek, lit nose), the bob behind in shade -------------
HEAD_W = (15, 17, """
......BBBBBBBooo.......
....BBEFFFFDDDDDoo.....
...BEFFFFEEDDDDCCo.....
..BEFFFEEDDDDDDCCCo....
..BEEDDDDDDDDDCCCCo....
..BDDDCCDDDDDCDCCCo....
..BCDDDCCDDDDCDDCCo....
..o443ACACCDDDCDDCCo...
..o4DD43222BDDCDDCCo...
..o44433222BDDCEDCCo...
..o4ooo3222BDDCEDCCo...
..o4giw3222BDDCDDCCo...
.o44jiw3222BDDCDCCCo...
.o34jj4b222BCDCCCBCo...
..o4444b222BCDCCACCo...
..op4433222BCCACCACCo..
..o34333222BCACCACBCCo.
...o33221BCCABCCACBCo..
....oooooBCABCACBACo...
.....o2211oBoBCoBCBo...
...........o.oo.ooo....
""")
TORSO_W = (16, 37, """
...ooxvyyxRooo..
..oxvyxTTTRRRQo.
.oUyxUTTTTTRRRQo
.oUUxTTTTTTRRRQo
.oQQTTTTTTTRRRQo
..oUTTTTTTRRRQo.
..oUTTTTTRRRQo..
..oUTTTTRRRQQo..
..oUTQTTTRRRQo..
..oUTTQTTRRQQo..
..oKkkkkkkkkko..
..oNMMMMMMHHHo..
""")

# ---- round 5: her third layer, a tan canvas apron tied at the waist (critic: Sun Haven's costumes are layered and
# wider). Facing S it flares a px past the hips with a pocket; side on it hangs as a panel at the front of the thighs with
# the bow at the back; from behind only the string and the bow show. Placed after the legs and the torso.
APRON_S = (17, 48, """
.olqnnnnnnnmlo.
.oqnnnnnnnnmlo.
oqnnllllnnnmllo
oqnnmnnmnnmmllo
oqnnmmmmnnmmllo
oyyyyyyyyyyxxxo
.ooooooooooooo.
""")
APRON_E = (17, 48, """
.oo.olllllloooo.
onmo............
.omo............
..o.............
""")
# round 6: the front panel on its own, so it alone lags the near thigh on the walk (the waistband and the bow hold)
APRON_E_PANEL = (28, 48, """
oooo
onmo
onmo
onmo
onmo
onno
oooo
""")
APRON_W = (15, 48, """
..ooolllllllooo.
.oqmo.......omno
.oqmo.......omo.
.oqmo........o..
.oqmo...........
.oqqo...........
.oooo...........
""")
APRON_N = (17, 48, """
.ollllnqnllllo.
....onqmqno....
.....onomo.....
......o.o......
""")

# round 5: her right hand on her hip, her left arm easy (from behind the same pose shows mirrored)
IDLE_ARMS_S = [('ARM_SL_AKIMBO', 10, 37), ('ARM_SR_EASY', 30, 37)]
IDLE_N = [(17, 48, None), TORSO_N, APRON_N, ('ARM_SL_EASY', 13, 37), ('ARM_SR_AKIMBO', 29, 37), HEAD_N]
IDLE_W = [(14, 48, None), TORSO_W, APRON_W, ('ARM_WN', 22, 38), HEAD_W]
