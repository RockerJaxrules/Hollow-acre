"""Her (female body): every pixel typed by hand. Letters: core.body_palette. '.' empty.
Frame coords: 48x64, soles on row 61, top of the hair on row 17 (today's player height, 45 px).
Each grid: (x0, y0, rows). Column 0 of a grid sits at frame x0. Arms and legs are shared parts (grids_shared.py),
placed at this body's own shoulder columns (ARM_X)."""

ARM_X = {'S': (9, 25)}   # left arm part's x0, right arm part's x0, facing S

# ---- head facing S: x0 14, y0 17 (frame centre x24 = column 10); rows y17-y40. Round 8 (critic: a symmetric bell,
# wider than the shoulders, every tip level at the chin): her right side (screen-left) tucked behind the ear, hugging the
# skull, the ear showing; her left side (screen-right) long, the lock by the jaw ending at y37, the outer one at y40 ----------------------------------------
HEAD_S = (9, 17, """
..........ooooooooooooo........
........oBEEFFFFEDDDDCCoo......
......oBEEDCFFEEDDDDDDCCCo.....
.....oBEFFCDEDDDDDDDEFDCCCo....
....oBEFECDDDDDDDDDDDEEDDCCo...
...oBEFFEDDDDDDCCA3BDCCDDEDo...
...oBEDEDDDDCCCA234ADCCDDEFDo..
...oBDDEDCCCA22344332CBDCDFEo..
...oBDDECCA4DD443DDD32BECDDEo..
...oBDDDC3444343333322BEDADDo..
....oBDCCoooo33333ooooCDDCADCo.
....oBCCoowgjw333wgjwoCDDDADCo.
....oBo433wiiw333wiiw2CCDDCDDo.
....oBo3234jj33333jj32CCDADDCo.
......oo2bb433332333bbCBCADCCo.
........o33433p33p33322CBCDDCCo
.........o33333pp3322oCBCCDCCBo
..........oo3343322ooCCBCoCDCBo
............ooooooooBCBCoCCDCBo
............o22111o.oBCo.oCCBCo
.....................oo...oCBCo
...........................oCBo
............................oBo
............................oo.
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
olqqnvlvnnmlo
.oqqnnvnnmlo.
.oqnnvlvnmlo.
.oqnnnvnnmlo.
oqqnnvlvnmmlo
olnnnnlnnmllo
.oNMMMHHHHGo.
""")

# ---- head facing E (profile): x0 12, y0 17; rows y17-y37. Round 7 (critic: one dome, one crown shine, a level hem;
# the face a quarter of the head, a helmet): the back pulled in two px so the face is half the head at the eye; the bob
# as four locks, each with its own shine arc and a near-black tuck between them: the fringe lock sweeping forward to
# the brow, the side lock over the ear ending at the jaw with its tip turned forward, the long middle lock, and the
# back lock flicking out at the nape; the tips end on three different rows. Round 8: facing E we see her right side,
# the side tucked behind the ear in front view, so the side lock is tucked here too and the ear shows (a lit rim over
# the hollow, the lobe), the back locks long behind it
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
..oDDCCCCCo43233wgi33o.
..oBDCCCCCo32233wij333o
..oBCDCCCAo322b33jj332o
...oBCCCADo3222333333o.
...oBCCAADo222223333po.
..oBCCACCACo111223333o.
..oCBoCCBooo111223ooo..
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
# HEM_S_UP replaces the last five head rows (y36-y40) facing S (round 8: the long lock's tips lifted); HEM_E_UP the last three (y35-y37) facing E -------------
HEM_S_UP = """
............o22111o..ooo.oCCBCo
..........................ooCBo
............................oBo
............................oo.
...............................
"""
HEM_E_UP = """
..ooo.ooooooo1122o.....
............o2211o.....
............o2211o.....
"""

# ---- facing N (from behind): x0 14, y0 17; the bob's back in three big clumps under one crescent. Round 8 (critic: a
# symmetric dome ending in a flat shelf, no nape): her right side tucked behind the ear (the ear's back showing), her
# left side long to y40, and at the centre the hairline curving up over the nape with the neck showing below it
HEAD_N = (9, 17, """
..........ooooooooooooo........
........oBEEFFFFEDDDDCCoo......
......oBEEDCFFEEDDDDDDCCCo.....
.....oBEFFCDEDDDDDDDEFDCCCo....
....oBEFECDDDDDDDDDDDEEDDCCo...
...oBEFFEDCEEDDDDDEEDDCCDCCo...
...oBEEDDDCDEDDDDDDEDDCCDCCCo..
..oEDEDDDCBDEDDDCDDEDCBCDCCo...
..oEDDEDDCBDDEDDCDDDECBCDCCo...
..oDEDDDCBDDDEDDCDDDDCBCCDCo...
.oEDEDDDCBDDDDDDBDDDDDCCDCCo...
.oDEDDDDCBDDDDDDBDDDDDCCDCo....
.oDDDDDDCBDDDDDCBDDDDDCCo32o...
.oDDDDDCBDDDDDDCBDDDDCCBo22o...
.oDDCDDCBDDDDDCCBDDDCCCBo2o....
oDDCDDCCBDDDDDCCCBDDCCBooo.....
oDCADCCAoDDCCCCCAoCCBo.........
oCACDCAAoCCCAooooCoooo.........
oBACCAACoBCAo22211o............
oDCACoCDCBo.o22111o............
oCACBooCoo.....................
oCBCo..o.......................
oCBo...........................
.oo............................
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
# shadow fold right of centre), the pocket's lip a px lighter than the cloth, the hem lit on the left, dark on the right.
# Round 10 (critic: a dark field with scattered light pixels, speckle): drawn folds only: gathers under the band, two
# fold valleys fanning outward with a lit ridge between them drifting right, a lit left edge, a lit hem lip; a loose tie
# hanging from the band's end past the hip (critic: one costume piece breaking the outline)
APRON_S = (14, 46, """
..oooouuuuttttsro.
.ouootsrtuutsrtso.
ousoutrstuttssrsro
otooursttutttssrro
osoourstttuttssrro
oo.oursttttuttsrro
...ourstttttutsrro
...ouuuuuttuuttsso
...ooooooooooooooo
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
IDLE_W = [(14, 48, None), TORSO_W, APRON_W, APRON_W_PANEL, ('ARM_WN_REST', 21, 38), HEAD_W]
