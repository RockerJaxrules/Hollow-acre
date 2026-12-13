"""Him (male body): every pixel typed by hand. Letters: core.body_palette. '.' empty.
Frame coords: 48x64, soles on row 61, top of the hair on row 17 (today's player height, 45 px).
Each grid: (x0, y0, rows). Column 0 of a grid sits at frame x0. Arms and legs are shared parts (grids_shared.py),
placed at this body's own shoulder columns (ARM_X): his shoulders are two columns wider than hers."""

ARM_X = {'S': (14, 31)}

# ---- head facing S: x0 14, y0 17 (frame centre x24 = column 10); rows y17-y36. Short side-swept cut, ears showing,
# straight 4 px brows, a square jaw (a 9 px chin line) -----------------------------------------------------------------
HEAD_S = (12, 17, """
.......BBBBBBBoooo.......
.....BBBEFFFEDDDDCoo.....
...BBEFFFFEEDDDDDDCCoo...
..BEFFFFEEDDDDDDDDDCCCo..
.BEFFEEDDDDDDDDDDDCCCCCo.
BEFEEEDDDDDDDCCA3BCCCCCo.
.BDEDDDDDDCCCA2343CCCBo..
..BDCCCCA234433332CCBo...
..BCBC3BBBB443BBBB2CBo...
...oBC3444343333332CBo...
....oC3oooo333oooo2Co....
....o43wgiw333wgiw22o....
....o32wijw333wijw21o....
....o234jj33333jj321o....
.....o3433333233322o.....
.....o3333333233222o.....
.....o333333pp33222o.....
......o33344332221o......
.......ooooooooooo.......
.........o21111o.........
""")

# ---- torso facing S, no arms: x0 17, y0 37; rows y37 (shoulder line) - y48 (hips). A work shirt: collar, placket,
# a chest pocket on the lit side, tucked into a belt ----------------------------------------------------------------
TORSO_S = (17, 37, """
ooooU33211Roooo
QUTTUU21RRTRRRQ
QUUTTUTRTTTRRRQ
QURRRTTRTTRRRQQ
QUUTRTTUTTRRRRQ
oTTTTTTRTRRRRQo
oTTTTTTRRRRRRQo
oTTTTTTURRRRRQo
oQTTTTTRRRRRQQo
oQRTTTTRRRRRQQo
okkkkkkKJkkkkko
ooNMMMMHHHHHGoo
""")

# ---- head facing E (profile): x0 14, y0 17; rows y17-y36. The ear shows under the short sides, a sideburn, the brow
# and nose past the face line, the jaw's corner under the ear ----------------------------------------------------------
HEAD_E = (12, 17, """
.....BBBBBBBBBooo......
...BBEEEFFFFEDDDDoo....
..BEEEFFFEEDDDDDDDCo...
..BEEEFEEDDDDDDDDDDCo..
..BFFFEDDDDDDDDDDDDCo..
..BEEEDDDDCDDDDDDDCCo..
..BEDDDDDCBDDDDCCDDCo..
..BDCCDDCBDDCCA23CDCo..
..BDCCDDBDDCB2333BB3o..
..BDCCCDADCCB2334333o..
..BCCDDDDCCCB233ooo3o..
..BCCDDDCC322333wgi3o..
...oCCDDCC312333wij33o.
....oCACCB2233333jj32o.
.....ooooo1233333333o..
........o112333333p3o..
........o11o23333433o..
........o111o222333o...
........o1111oooooo....
........o2111o.........
""")

# ---- torso facing E, no arms: x0 18, y0 37; rows y37-y48 ----------------------------------------------------------
TORSO_E = (18, 37, """
..oT122Uoooo..
..oUUTTUURRQo.
..oUTTTTTTRQo.
..oUTTTTTRRQo.
..oTTTTTTRRQo.
..oTTTTTTRRQo.
..oQTTTTTRRQo.
..oQTTTTRRRQo.
..oQTTTTRRRQo.
..oQRTTTRRRQo.
..okkkkkkkkKo.
..oNMMMMMHHHo.
""")

# ---- facing N (from behind): x0 14, y0 17; the short cut's back, the ears, the nape hem and the neck -------------
HEAD_N = (12, 17, """
.......BBBBBBBoooo.......
.....BBBEFFFEDDDDCoo.....
...BBEFFFFEEDDDDDDCCoo...
..BEFFFFEEDDDDDDDDDCCCo..
.BEFFEEDDDDDDDDDDDCCCCCo.
.BEDDDDDDDDDDDDDCCCCCCCBo
.BDDDDDDDDDDDDCCCCCCCCBo.
..BDDDDDDDDDDCCCCCCCCBo..
..BCDDDDDDDDCCCCCCCCCBo..
...oBDDDDDDCCCCCCCCBo....
....oDDDDDDCCCCCCCCCo....
....o4CDDDDCCCCCCCC2o....
....o3CCDDCCCCCCCCC1o....
....o2CCCCCCCCCCCCB1o....
.....oBCCCCCCCCCCCBo.....
......oBCCACCCCACBo......
.......oo1222221oo.......
........o1222221o........
........o1222221o........
........o1122211o........
""")
TORSO_N = (17, 37, """
ooooUTTTTRRoooo
QUUUTTTTTRRRRRQ
QURRRRRRRRRRRQQ
QUUTTTTTTRRRRRQ
QUTTTTTTRRRRRRQ
oTTTTTTTRRRRRQo
oTTTTTTRRRRRRQo
oTTTTTTRRRRRRQo
oQTTTTTRRRRRQQo
oQRTTTTRRRRRQQo
okkkkkkkkkkkkko
ooNMMMMHHHHHGoo
""")

# ---- facing W: x0 13, y0 17; the face toward the light, the ear lit, the nape in shade ---------------------------
HEAD_W = (13, 17, """
......BBBBBBBooooo.....
....BBEFFFFEDDDDDDoo...
...BEFFFEEDDDDDDDCCCo..
..BEFFEEDDDDDDDDDCCCCo.
..BFEDDDDDDDDDDDDCCCCo.
.BEDDDDDDDDDDDDDCCCCCo.
.BDDDCCDDDDDDDDDCCCCCo.
..BDC43ACCDDDDDDDCCCCo.
..o4BB4332BCDDDDDDCCBo.
..o4443432BCCDDDDCCCo..
..o4ooo332BCCCDDDCCBo..
..o4giw333234CCDDBCBo..
.o44jiw333213CCDCCo....
.o34jj3333322BCCAo.....
..o4433333321oooo......
..o4p333333211o........
..o34433332o11o........
...o333222o111o........
....oooooo1111o........
.........o1112o........
""")
TORSO_W = (17, 37, """
..ooooU221To..
.oUUUTTTTRRQo.
.oUTTTTTTRRQo.
.oUTTTTTRRRQo.
.oUTTTTTRRRQo.
.oTTTTTTRRRQo.
.oTTTTTRRRRQo.
.oTTTTTRRRQQo.
.oTTTTTRRRQQo.
.oTRTTTRRRQQo.
.oKkkkkkkkkko.
.oNMMMMMHHHo..
""")

IDLE_N = [(17, 48, None), TORSO_N, ('ARM_SL', 14, 37), ('ARM_SR', 31, 37), HEAD_N]
IDLE_W = [(14, 48, None), TORSO_W, ('ARM_WN', 22, 38), HEAD_W]
