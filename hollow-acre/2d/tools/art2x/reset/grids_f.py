"""Her (female body): every pixel typed by hand. Letters: core.body_palette. '.' empty.
Frame coords: 48x64, soles on row 61, top of the hair on row 17 (today's player height, 45 px).
Each grid: (x0, y0, rows). Column 0 of a grid sits at frame x0. Arms and legs are shared parts (grids_shared.py),
placed at this body's own shoulder columns (ARM_X)."""

ARM_X = {'S': (14, 28)}   # left arm part's x0, right arm part's x0, facing S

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

# ---- torso facing S, no arms: x0 18, y0 37; rows y37 (shoulder line) - y48 (hips). Round 7 (critic: a flat rectangle
# in one mid tone; Sun Haven runs near-black to cream): a cream linen blouse over the bust (lit top-left, a lavender
# under-shadow), a dark teal laced bodice from under the bust to the hips that pulls the waist in a px a side (rows
# y43-y45), its top edge lit on the left and its lacing a mustard zigzag; the mustard neckerchief knotted at the throat
TORSO_S = (18, 37, """
oooUyvyxRoooo
QUUTxyvxTTRRQ
QUUUTTxTTTRRQ
QTUTTRRRTTRRQ
oRTRRQoQRRRQo
olqqnnvnnmmlo
.oqnnlvlnmlo.
.oqnnnvnnmlo.
.oqnnlvlnmlo.
oqnnnnvnnmmlo
olnnnnlnnmllo
.oNMMMHHHHGo.
""")

# ---- head facing E (profile): x0 12, y0 17; rows y17-y37. Round 7 (critic: one dome, one crown shine, a level hem;
# the face a quarter of the head, a helmet): the back pulled in two px so the face is half the head at the eye; the bob
# as four locks, each with its own shine arc and a near-black tuck between them: the fringe lock sweeping forward to
# the brow, the side lock over the ear ending at the jaw with its tip turned forward, the long middle lock, and the
# back lock flicking out at the nape; the tips end on three different rows
HEAD_E = (12, 17, """
.........ooooooo.......
.......ooEFEDEFEoo.....
......oEFEDDCDEFEDo....
.....oEFEDDCADDEFEDo...
....oDEEDDCADDDDEFEDo..
....oDDEDCAEDCDDDEEDo..
...oDEDDDCAEDCDDDDEDo..
...oDDDDCADEBCBBCDDCo..
..oDEDDCCADEB23343BCo..
..oDDDCCCADDB23334333o.
..oDDCCCCADDB233ooo33o.
..oDDCCCCCDDB233wgi33o.
..oBDCCCCCDDB233wij333o
..oBCDCCCADCB2b33jj332o
...oBCCCADCCB22333333o.
...oBCCAADCCB2223333po.
..oBCCACCACCCB1223333o.
..oCBoCCBoBCo11223ooo..
..ooo.oCBoooo1122o.....
......ooo...o2211o.....
............o2211o.....
""")

# ---- torso facing E, no arms: x0 17, y0 37; rows y37-y48. Round 7: the cream blouse over the shoulder and the bust
# (the bust a soft step out at the front, its underside in the blouse's shadow), the teal bodice from under the bust,
# the waist in a px at the back and the front (y43-y45), the knot of the neckerchief at the throat
TORSO_E = (17, 37, """
..ooooooooooooo.
..oUUUTTTTTTyvxo
..oUUTTTTTTTxyRo
..oUTTTTTTTTTRRo
..olqqnnnnnmmQo.
..olqnnnnnnmmlo.
...olqnnnnnmlo..
...olqnnnnnmlo..
...olqnnnnmmlo..
..olqnnnnnnmmlo.
..olnnnnnnnmllo.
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
..ooo.ooooooo1122o.....
............o2211o.....
............o2211o.....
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
QUTTTTRRRRRQQ
olqqnnnnmmmlo
olqnnnnnmmmlo
.oqnnnnnmmlo.
.oqnnnnmmmlo.
.oqnnnnmmmlo.
olqnnnnnmmmlo
olnnnnnnmmllo
oNMMMMHHHHHGo
""")

# ---- facing W: x0 15, y0 17; drawn for W, lit from the same top-left light: the face toward the light (a lit
# forehead, nose and chin), the fringe lock's arc on the lit front, the back lock's own short arc at its top and its
# belly in shade (round 7: the four locks and the face half the head, as facing E)
HEAD_W = (15, 17, """
.......ooooooo.........
.....ooEFEDEFDoo.......
....oDEFEDCEEDDDo......
...oDEFEDDADEDDCCo.....
..oDEFEDDDDACDDCCCo....
..oDEEDDDCDEACDDCCo....
..oDEDDDDCDEACDDDCCo...
..oCDDCBBCBEDACDDCCo...
..oCB44332BEDACCDDCCo..
.o44433332BDDACCCDCCo..
.o44ooo332BDDACCCCDCo..
.o43igw332BDDCCCCCDCo..
o443jiw332BDDCCCCCCBo..
o243jj33b2BCDACCCCCBo..
.o43333322BCCDACCCBo...
.op3333222BCCDAACCBo...
.o4333221BCCCACCACCBo..
..ooo32211oCBoBCCoBCo..
.....o2211ooooBCo.ooo..
.....o1122o...ooo......
.....o1122o............
""")
TORSO_W = (17, 37, """
.ooooooooooooo..
oyvxUUTTTTTRRo..
oTyxUTTTTTTRRo..
oRRUTTTTTTTRRo..
.oQqqnnnnnmmlo..
.olqnnnnnnmmlo..
..olqnnnnnmlo...
..olqnnnnnmlo...
..olqnnnnmmlo...
.olqnnnnnnmmlo..
.olnnnnnnnmllo..
.oNMMMMMMHHHo...
""")

# ---- round 5: her third layer, a tan canvas apron tied at the waist. Round 7: it hangs from the waist (its band at
# y46 over the bodice's foot) and flares over the hips in folds that fan from the band (a lit fold on the left, a
# shadow fold right of centre), the pocket's lip a px lighter than the cloth, the hem lit on the left, dark on the right
APRON_S = (17, 46, """
.outttttttssro.
.outsttttstsro.
outtsttttstssro
outtsttttsttsro
outsttttttstsro
outstttttsttsro
ouustttttstssro
oususttttsstsro
ooooooooooooooo
""")
# round 7 (critic: the side apron a tan box outlined all round, a holster): the band round the waist with the bow at
# the back; the skirt hangs from the band over the front of the thigh as cloth (its back edge and hem the apron's own
# dark step on the trousers, outlined only along the front), a lit fold running down and forward, the front in shadow
APRON_E = (17, 46, """
.ooutttttttttso.
outo............
.oro............
..o.............
""")
# the skirt on its own, so it alone lags the near thigh on the walk (the band and the bow hold)
APRON_E_PANEL = (24, 47, """
.rttttso.
rutttsso.
rutttsso.
rtuttsso.
rttutsso.
rtttutsso
rttttusso
rrrrrrroo
""")
APRON_W = (17, 46, """
.outttttttttsoo.
............otso
............oro.
.............o..
""")
# facing W the skirt hangs over the front of the thigh, its front edge toward the light (lit), a shadow fold behind
APRON_W_PANEL = (17, 47, """
.outtttr.
.ouutttsr
.ouutttsr
.ouuttstr
.ouutsttr
ouutstttr
ouusttttr
oorrrrrrr
""")
APRON_N = (17, 46, """
.oussstutsssro.
....ostusto....
.....osoto.....
......o.o......
""")

# round 5: her right hand on her hip, her left arm easy (from behind the same pose shows mirrored)
IDLE_ARMS_S = [('ARM_SL_AKIMBO', 10, 37), ('ARM_SR_EASY', 29, 37)]
IDLE_N = [(17, 48, None), TORSO_N, APRON_N, ('ARM_SL_EASY', 13, 37), ('ARM_SR_AKIMBO', 29, 37), HEAD_N]
IDLE_W = [(14, 48, None), TORSO_W, APRON_W, APRON_W_PANEL, ('ARM_WN', 22, 38), HEAD_W]
