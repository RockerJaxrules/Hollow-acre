"""Her (female body): every pixel typed by hand. Letters: core.body_palette. '.' empty.
Frame coords: 48x64, soles on row 61, top of the hair on row 17 (today's player height, 45 px).
Each grid: (x0, y0, rows). Column 0 of a grid sits at frame x0. Arms and legs are shared parts (grids_shared.py),
placed at this body's own shoulder columns (ARM_X)."""

ARM_X = {'S': (15, 30)}   # left arm part's x0, right arm part's x0, facing S

# ---- head facing S: x0 14, y0 17 (frame centre x24 = column 10); rows y17-y36 ----------------------------------------
HEAD_S = (12, 17, """
......BBBBBBBoooooo......
....BBBEFFFFEDDDDCCoo....
...BEEFFFFEEDDDBDDCCCo...
..BFEFFFEEDDDDDBDDCCCCo..
.BFFFFEDDDDDDDCBDDCCBCCo.
.BEFFEDDDDDDCCA3BDCCBCCo.
.BEDEDDDDCCCA234ADCCBCCo.
.BDDEDCCCA22344332CDBCCo.
.BDDECCA4DD443DDD32CDCCo.
.BDDDC3444343333322CDCBo.
.BDCDCooooo333oooooCDCBo.
.BDCDC3wgiw333wgiw2CDCBo.
.BDCDC3wijw333wijw2CCCBo.
.BDCBC34jj33333jj32CCCBo.
.BCBBCbb433332333bbCBCCo.
oDCBBC3343333333322CBCCBo
oDCBBCo33333pp3322oCBACBo
oDCDBCCoo3343322ooCCBBCBo
oCCDACBBoooooooooBCACBBCo
oCBDBBo..o22111o..oBBCCBo
.ooo.................ooo.
""")

# ---- torso facing S, no arms: x0 18, y0 37; rows y37 (shoulder line) - y48 (hips) ------------------------------------
TORSO_S = (18, 37, """
oooT3322RRooo
QUUTT22TRRRRQ
QUUUTTRTTRRRQ
QUUUTTRTTTRRQ
QTRRRTRRRRQRQ
oQUTTTTRRRRQo
oQUTTTRRRRRQo
oQUTTRTRRRQQo
oQTRTTRRQRQQo
oQRTTRTRQRRQo
okkkkkKJkkkko
.oNMMMHHHHGo.
""")

# ---- head facing E (profile): x0 13, y0 17; rows y17-y36. The bob hangs behind the cheek, the fringe over the brow,
# one eye at the front, the nose a pixel past the face line, the jaw tucked into the bob ------------------------------
HEAD_E = (11, 17, """
.....BBBBBBBBBooo......
...BBEEEFFFFEDDDDoo....
..BEEEFFFEEDDDDDDDCo...
.BEFEFFEEDDDDDDDDDDCo..
.BFFFEEDDDDDDDDDDDDCo..
.BEEEDDDDDDDDDCCDDDCo..
.BEDEDDDDDDDDCCDDDCCo..
.BDDEDDDDDDDCCACA332o..
.BDDDDDDDDDCCB233DD3o..
.BDDDDDDDDDCCB234333o..
.BDDDDDDDDDCCB23ooo3o..
.BDDDDDDDDDCCB23wgi3o..
.BDDDDDDDDDCCB23wij33o.
.BDDDDDDDDCCCB2b3jj32o.
.BDDDDDDDDCCCB2b3333o..
.BCCCDDDDDCCCB23333po..
oDCCCCDDDDCCCB233343o..
oDCBCCCDDDCCCB12233o...
oCADCACCCCBACBooooo....
.oCBCBoCBBoBo1122o.....
.ooooo.ooo.o...........
""")

# ---- torso facing E, no arms: x0 18, y0 37; rows y37-y48. The bust a soft step out at the front, the waist in ------
TORSO_E = (17, 37, """
..oooUUUT2Rooo..
..oUUUUTTTTRRQo.
..oUUUTTTTTTUTRo
..oUUTTTTTTTTTRo
..oUTTTTTTTTRRQo
..oUTTTTTTTRRQo.
...oTTTTTTTRQo..
...oUTTTTTRRQo..
...oTTTRTTRRQo..
...oTTRTTTRQQo..
...okkkkkkkkKo..
..oNMMMMMMHHHo..
""")

# ---- the hem's follow-through on the walk: the tips lag the body's bob by a frame (lifted on the frames after a rise).
# HEM_S_UP replaces the last two head rows (y35-y36) facing S; HEM_E_UP the last three (y35-y37) facing E -------------
HEM_S_UP = """
oCCDACBBoooooooooBCACBBCo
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
....BBBEFFFFEDDDDCCoo....
...BEEFFFFEEDDDDDCCCCo...
..BFEFFFEEDDDDDDDCCCCCo..
.BFFFFEEDDDDDDDDDCCCBCCo.
.BEFFEDDDDDDDDDDCCCCBCCo.
.BEDEDDDDDDDDDDCCCCCBCCo.
.BDDEDDDDDDDDDCCCCCCBCCo.
.BDDEDDDDDDDDDCCCCCCBCCo.
.BDDDDDDDDDDDDCCCCCCBCCo.
.BDDDDDDDDDDDCCCCCCCBCBo.
.BDDDDDDBDDDDCCCBCCCBCBo.
.BDCDDDDBDDDDCCCBCCCBCBo.
.BDCDDDCBDDDCCCCBCCCBBCo.
.BCCDDDCBDDDCCCCBCCCBCCo.
oDCCDDCCBCDDCCCCBCCCBCCBo
oDCBDDCCACDCCCCCACCCBBCBo
oDCDDCCCACCCCCCCACCCCBCBo
oCCDCCCAACCCCCCCAACCCBACo
oCACCCAooCCCCCCCooACCCCCo
.oooooo..ooooooo..oooooo.
""")
TORSO_N = (18, 37, """
ooooooooooooo
QUUUTTTTTRRRQ
QUUTTTTTRRRRQ
QUTTTTTTRRRRQ
QTTTTTTRRRRQQ
oQTTTTTRRRRQo
oQTTTTRRRRRQo
oQTTTTRRRRQQo
oQTTTRRRRRQQo
oQRTTRRRRRQQo
okkkkkkkkkkko
oNMMMMHHHHHGo
""")

# ---- facing W: x0 15, y0 17; the face toward the light (lit cheek, lit nose), the bob behind in shade -------------
HEAD_W = (15, 17, """
......BBBBBBBooooo.....
....BBEFFFFEDDDDDDoo...
...BEFFFFEEDDDDDCCCCo..
..BEFFFEEDDDDDDDCCCCCo.
..BEEDDDDDDDDDDDDCCCCo.
..BDDDCCDDDDDDDCCCCCCo.
..BCDDDCCDDDDDDCCCCCCo.
..o443ACACCDDDDDDCCCCo.
..o4DD432BCCDDDDCCCCCo.
..o444332BCCDDDDCCCCBo.
..o4ooo32BCCDDDDCCCCBo.
..o4giw32BCCDDDDCCCCBo.
.o44jiw32BCCDDDCCCCCBo.
.o34jj4b2BCCCDDCCCCCBo.
..o4444b2BCCCDCCCCBCCo.
..op44332BCCCCCCCCBCCo.
..o343332BCCCCCCCCBCCo.
...o33221BCCCACCCCCBCBo
....oooooBCABCCCCACCACo
.....o2211oBoBBCoBCCBo.
...........o.ooo.oooo..
""")
TORSO_W = (16, 37, """
...oooU3TRRooo..
..oUUUTTTTRRRQo.
.oUUUUTTTTTRRRQo
.oUUTTTTTTTRRRQo
.oQUTTTTTTTRRRQo
..oUTTTTTTRRRQo.
..oTTTTTTRRRQo..
..oTTTTTRRRQQo..
..oTTRTTTRRRQo..
..oTTTRTTRRQQo..
..oKkkkkkkkkko..
..oNMMMMMMHHHo..
""")

IDLE_N = [(17, 48, None), TORSO_N, ('ARM_SL', 15, 37), ('ARM_SR', 30, 37), HEAD_N]
IDLE_W = [(14, 48, None), TORSO_W, ('ARM_WN', 22, 38), HEAD_W]
