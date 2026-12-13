"""Her (female body): every pixel typed by hand. Letters: core.body_palette. '.' empty.
Frame coords: 48x64, soles on row 61, top of the hair on row 17 (today's player height, 45 px).
Each grid: (x0, y0, rows). Column 0 of a grid sits at frame x0. Arms and legs are shared parts (grids_shared.py),
placed at this body's own shoulder columns (ARM_X)."""

ARM_X = {'S': (15, 30)}   # left arm part's x0, right arm part's x0, facing S

# ---- head facing S: x0 14, y0 17 (frame centre x24 = column 10); rows y17-y36 ----------------------------------------
HEAD_S = (12, 17, """
......BBBBBBBoooooo......
....BBBEFFFDFFEDDCCoo....
...BEFFFDFFEDDDBDDCCCo...
..BFEFFFEEDDDDDBEDCCCCo..
.BFFFFEDDDDDDDCBEDCCBCCo.
.BEFFEDDDDDDCCA3BDCCBCCo.
.BEDEDDDDCCCA234ADCCBCCo.
.BDDEDCCCA22344332CDBCCo.
.BDDECCA4DD443DDD32CDCCo.
.BDDDC3444343333322CDCBo.
.BDCDCooooo333oooooCDCBo.
.BEBDCowgiw333wgiwoCCBDo.
.BEBDC3wijw333wijw2CCBDo.
.BDBDC34jj33333jj32CCBDo.
.BDBDCbb433332333bbCCBDo.
oDCBDC3343333333322CCBDCo
oDCBDCo33333pp3322oCCBDBo
oDCBDCCoo3343322ooCCCBDBo
oCDACCBBoooooooooBCCCADCo
oCDoBBo..o22111o..oBCoDBo
.ooo.................ooo.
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
.....BBBBBBBBBooo......
...BBEEEFDFFEDDDDoo....
..BEEEFDFEEDDDDDDDCo...
.BEFEFFEEDDDDDDDDDDCo..
.BFFFEEDDDDDDDDDDDDCo..
.BEEEDDDDDDDDDCCDDDCo..
.BEDEDDDDDDDDCCDDDCCo..
.BDDEDDDDDDDCCACA332o..
.BDDDDDDDDDCB2233DD3o..
.BDDDDDDDDDCB2234333o..
.BDDEBDDEBDCB223ooo3o..
.BDDEBDDDBDCB223wgi3o..
.BDDDBDDDBDCB223wij33o.
.BDDDBDDDBCCB22b3jj32o.
.BDDDBDDDBCCB22b3333o..
.BCCCBDDDBCCB223333po..
oDCCCBDDDBCCB2233343o..
oDCBCBCDDBCCCB12233o...
oCADCACCCABACBooooo....
.oCBCBoCBBoBo1122o.....
.ooooo.ooo.o...........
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
oCDACCBBoooooooooBCCCADCo
.ooooooo.o22111o.ooooooo.
.........................
"""
HEM_E_UP = """
oCADCACCCCBACBooooo....
.oooooooooooo1122o.....
.......................
"""

# ---- facing N (from behind): x0 14, y0 17; the bob's back in three big clumps under one crescent -----------------
HEAD_N = (12, 17, """
......BBBBBBBoooooo......
....BBBEFFFDEDDDDCCoo....
...BEEFFFDEEDDDDDCCCCo...
..BFEFFFEEDDDDDDDCCCCCo..
.BFFFFEEDDDDDDDDDCCCBCCo.
.BEFFEDDDDDDDDDDCCCCBCCo.
.BEDEDDDDDDDDDDCCCCCBCCo.
.BDDEDDDDDDDDDCCCCCCBCCo.
.BDDEDDDDDDDDDCCCCCCBCCo.
.BDDDDDDDDDDDDCCCCCCBCCo.
.BDDDDDDDDDDDCCCCCCCBCBo.
.BDDDDDDBDDDDCCCBCCCBCBo.
.BEBDDDDBDDDDCCCBCCCBBDo.
.BEBDDDCBDDDCCCCBCCCBBDo.
.BCBDDDCBDDDCCCCBCCCBBCo.
oDCBDDCCBCDDCCCCBCCCBBCBo
oDCBDDCCACDCCCCCACCCBBCBo
oDCBDCCCACCCCCCCACCCCBCBo
oCCACCCAACCCCCCCAACCCAACo
oCACCCAooCCCCCCCooACCCCCo
.oooooo..ooooooo..oooooo.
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
......BBBBBBBooooo.....
....BBEFFFFDDDDDDDoo...
...BEFFFFEEDDDDDCCCCo..
..BEFFFEEDDDDDDDCCCCCo.
..BEEDDDDDDDDDDDDCCCCo.
..BDDDCCDDDDDDDCCCCCCo.
..BCDDDCCDDDDDDCCCCCCo.
..o443ACACCDDDDDDCCCCo.
..o4DD4322BCDDDDCCCCCo.
..o4443322BCDDDDCCCCBo.
..o4ooo322BCDDBDCCBCBo.
..o4giw322BCDDBDCCBCBo.
.o44jiw322BCDDBCCCBCBo.
.o34jj4b22BCCDBCCCBCBo.
..o4444b22BCCDBCCCBCCo.
..op443322BCCCBCCCBCCo.
..o3433322BCCCBCCCBCCo.
...o33221BCCCABCCCBBCBo
....oooooBCABCCCCACCACo
.....o2211oBoBBCoBCCBo.
...........o.ooo.oooo..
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

IDLE_N = [(17, 48, None), TORSO_N, ('ARM_SL', 15, 37), ('ARM_SR', 30, 37), HEAD_N]
IDLE_W = [(14, 48, None), TORSO_W, ('ARM_WN', 22, 38), HEAD_W]
