"""him_t.py: the male player's working poses, typed by hand: the eight frames of a tool's swing in each facing, on his own
body, legs and arms. The tool itself is the one she carries (tools_f.py, drawn once for both of them), placed in HIS hands;
where his fist closes over a haft the haft is left out, so nothing is ever drawn over his fingers. him.py puts the frames
together (tool_frame), writes the sheets (pl_*_<tool>_m) and tests them.

A swing: SWING[tool][facing] = eight dicts
  legs   the legs' name in LEGS_T[facing] (their hips' row comes down with dy, the soles stay on y60)
  dy     how far the body comes down over bent knees
  lean   three steps of the body, px along x: shoulders (tee rows 0-4), waist (5-6), hem (7-); the arms go with the shoulders
  head   (dx, dy) of the head beside the body's own dy
  off    facing S and N the other arm: 'mid' his own at rest on the screen's left, 'right' the same on the right, None both arms in `near`
  near, far   the arms' poses in ARM_T[facing] (far may be None: hidden behind him)
  at     where the tool's grid lies, its top left corner, and `of`, the frame of hers whose drawing of the tool it is
"""

LEGS_T_AT = {'E': 14, 'W': 14, 'S': 15, 'N': 15}
LEGS_T = {'E': {}, 'W': {}, 'S': {}, 'N': {}}
LEGS_T['E']['stance'] = """
......oHHHHHHGGGo.....
......oNMMMMHHHGo.....
......oNMMMMMHHHo.....
......oGNMMMMHHHo.....
.....oGHoNMMMMMHHo....
....oGHHooNMMMMHHo....
....oGHHo.oNMMMMHo....
...oGGHo...oNMMHHo....
...oGHHo...oNMMMHo....
...oGHGo...oNMMMHo....
...oMHGo....oMMHHo....
...oXXWo....oZYYXo....
...oXXXWo...oZYYXXo...
...oXXXXWo..oZYYYXXo..
...oXXXXXWo.oZZYYXXXo.
...oooooooo.ooooooooo.
"""
LEGS_T['E']['bend1'] = """
......oHHHHHHGGGo.....
......oNMMMMHHHGo.....
......oNMMMMMHHHo.....
.....oGHNMMMMMHHHo....
....oGHHoNMMMMMMHHo...
....oGHHooNMMMMHHHo...
...oGGHo..ooNMMMMHo...
...oGHHo...oNMMMHHo...
...oGHGo...oNMMMHo....
...oMHGo....oMMHHo....
...oXXWo....oZYYXo....
...oXXXWo...oZYYXXo...
...oXXXXWo..oZYYYXXo..
...oXXXXXWo.oZZYYXXXo.
...oooooooo.ooooooooo.
"""
LEGS_T['E']['bend2'] = """
......oHHHHHHGGGo.....
......oNMMMMHHHGo.....
.....oGNMMMMMMHHHo....
....oGGHNMMMMMMHHHo...
....oGHHoNNMMMMMMHHo..
...oGGHHooooNMMMMHHo..
...oGHHo....oNMMMHHo..
...oGHGo...oNMMMHHo...
...oMHGo....oMMHHo....
...oXXWo....oZYYXo....
...oXXXWo...oZYYXXo...
...oXXXXWo..oZYYYXXo..
...oXXXXXWo.oZZYYXXXo.
...oooooooo.ooooooooo.
"""
LEGS_T['E']['bend3'] = """
......oHHHHHHGGGo.....
......oNMMMMMHHGGo....
.....oGNMMMMMMMHHHo...
....oGHNNMMMMMMMMHHo..
...oGHHHooNNMMMMMMHHo.
...oGHHo..oooNMMMMHHo.
...oGHGo....oNMMMHHo..
...oMHGo....oMMMHHo...
...oXXWo....oZYYXo....
...oXXXWo...oZYYXXo...
...oXXXXWo..oZYYYXXo..
...oXXXXXWo.oZZYYXXXo.
...oooooooo.ooooooooo.
"""

ARM_T = {'E': {}, 'W': {}, 'S': {}, 'N': {}}
FAR_T = {'E': {}, 'W': {}, 'S': {}, 'N': {}}
# ---- the watering can, facing E: carried low, lifted, held out and tipped
ARM_T['E']['canhang'] = (23, 38, """
QUUTQ........
QUTTQ........
QTTRQ........
QTRRQ........
ooooo........
o222oo.......
o4432ooooooo.
.o4433334332o
..oo22223221o
....ooooooooo
""")
ARM_T['E']['canlift'] = (23, 38, """
QUUTQ..........
QUTTQ..........
QTTRQ..........
QTRRQ..........
ooooo....ooooo.
o2222oooo43332o
o4433333332221o
.oo22222222111o
...ooooooooooo.
""")
ARM_T['E']['canout'] = (23, 38, """
QUUTQ............
QUTTTQ...........
.QTTTRQ..........
..QTRRRo.........
...oooooooooooo..
...o44433334333o.
....oo3333343322o
......ooo2232211o
.........oooooooo
""")
# ---- the hoe, facing E
ARM_T['E']['ready'] = (23, 38, """
QUUTQ.........
QUTTQ.........
QTTRQ.........
QTRRQ.........
ooooo.........
o222o.........
o4432oo.......
.o44333oooo...
..oo3332433o..
....oo234332o.
......oo33221o
........o2211o
.........oooo.
""")
FAR_T['E']['ready'] = (28, 39, """
.oooo..........
oRRRQo.........
oRRRRQo........
.oRRRRQo.......
..oRRRQo.......
...ooooo.......
....o222o......
.....o332o.....
......o332o....
.......o332o...
........o332oo.
.........o3321o
.........o3221o
..........o221o
...........ooo.
""")
ARM_T['E']['lift'] = (22, 38, """
.QUUTQ.......
.QUTTQ.......
.QTTRQ.......
QTTRQ........
ooooo.oooo...
o2222o4332oo.
.o4433333221o
..oo22332211o
....oooooooo.
""")
FAR_T['E']['lift'] = (28, 39, """
.oooo.......
oRRRQo......
oRRRRQo.....
..oRRRQo....
...oooooo...
....o2221oo.
.....oo3321o
......o3221o
.......o221o
........ooo.
""")
ARM_T['E']['wind'] = (21, 18, """
....ooooo.
...o43332o
...o43322o
...o33221o
...oo322o.
..o4332o..
..o4332o..
.o4332o...
.o4332o...
o4432o....
o4332o....
oooooo....
oUUTTo....
oUUTRo....
.oUTTRo...
.oUTTRo...
.oUTTRo...
..oTTRRo..
..oTTRRo..
...oTRRo..
....ooo...
""")
ARM_T['E']['top'] = (20, 18, """
...ooooo.
..o43332o
..o43322o
..o33221o
...o322o.
..o4332o.
..o4332o.
.o4332o..
.o4332o..
.o4332o..
.o4432o..
.oooooo..
.oUUTTo..
.oUUTRo..
.oUTTRo..
.oUTTRo..
.oUTTRRo.
..oTTRRo.
..oTTRRo.
...oTRRo.
....ooo..
""")
ARM_T['E']['fall'] = (22, 38, """
.oooooo.........
QUUTTTRoo.......
QUTTTRRRoooooo..
.QTTRRRRo443332o
..oooRRRo333221o
.....ooooo22211o
.........oooooo.
""")
FAR_T['E']['fall'] = (28, 39, """
.ooooo...........
oRRRRRooo........
oRRRRRQo2ooo.....
.oooooo22333oo...
......ooo22333oo.
.........oo33321o
...........o3221o
............o221o
.............ooo.
""")
ARM_T['E']['bite'] = (23, 38, """
QUUTQ........
QUTTQ........
QTTRQ........
QTRRQ........
ooooo........
o2222o.......
o44332oo.....
.oo43332ooo..
...oo233433o.
.....oo43322o
.......o3221o
........oooo.
""")
FAR_T['E']['bite'] = (28, 39, """
.oooo.......
oRRRQo......
oRRRQo......
.oRRRQo.....
..oRRQo.....
...oooo.....
...o221o....
....o332o...
.....o332oo.
......o3321o
......o3221o
.......o221o
........ooo.
""")
ARM_T['E']['pull'] = (19, 38, """
....QUUTQ....
....QUTTQ....
...QTTRQ.....
..QTTRRQ.....
..ooooo......
.o2222o......
.o44332oo....
..oo43332oo..
....oo23433o.
......o43322o
......o33221o
.......o221o.
........ooo..
""")
FAR_T['E']['pull'] = (27, 39, """
.oooo.....
oRRRQo....
oRRRQo....
.oRRRQo...
.oRRRQo...
..ooooo...
...o221o..
...o332o..
...o332oo.
....o3321o
....o3321o
....o3221o
.....o221o
......ooo.
""")

# ---- facing W: the same poses, lit from the left
LEGS_T['W']['stance'] = """
.....oHHHHHHGGGo......
.....oNMMMMHHHGo......
.....oNMMMMMHHHo......
.....oNMMMMHHHGo......
....oNMMMMMHHoHGo.....
....oNMMMMHHooHHGo....
....oNMMMMHo.oHHGo....
....oNMMHHo...oHGGo...
....oNMMMHo...oHHGo...
....oNMMMHo...oGHGo...
....oMMHHo....oGHMo...
....oZYYXo....oXXWo...
...oZYYXXo...oXXXWo...
..oZYYYXXo..oXXXXWo...
.oZZYYXXXo.oXXXXXWo...
.ooooooooo.oooooooo...
"""
LEGS_T['W']['bend1'] = """
.....oHHHHHHGGGo......
.....oNMMMMHHHGo......
.....oNMMMMMHHHo......
....oNMMMMMHHHHGo.....
...oNMMMMMMHHoHHGo....
...oNMMMMHHHooHHGo....
...oNMMMMHoo..oHGGo...
...oNMMMHHo...oHHGo...
....oNMMMHo...oGHGo...
....oMMHHo....oGHMo...
....oZYYXo....oXXWo...
...oZYYXXo...oXXXWo...
..oZYYYXXo..oXXXXWo...
.oZZYYXXXo.oXXXXXWo...
.ooooooooo.oooooooo...
"""
LEGS_T['W']['bend2'] = """
.....oHHHHHHGGGo......
.....oNMMMMHHHGo......
....oNMMMMMMHHHGo.....
...oNMMMMMMHHHHGGo....
..oNNMMMMMMHHoHHGo....
..oNMMMMHHooooHHGGo...
..oNMMMHHo....oHHGo...
...oNMMMHHo...oGHGo...
....oMMHHo....oGHMo...
....oZYYXo....oXXWo...
...oZYYXXo...oXXXWo...
..oZYYYXXo..oXXXXWo...
.oZZYYXXXo.oXXXXXWo...
.ooooooooo.oooooooo...
"""
LEGS_T['W']['bend3'] = """
.....oHHHHHHGGGo......
....oNMMMMMHHGGo......
...oNMMMMMMMHHHGo.....
..oNNMMMMMMMMHHHGo....
.oNNMMMMMMHHooHHHGo...
.oNMMMMHHooo..oHHGo...
..oNMMMHHo....oGHGo...
...oMMMHHo....oGHMo...
....oZYYXo....oXXWo...
...oZYYXXo...oXXXWo...
..oZYYYXXo..oXXXXWo...
.oZZYYXXXo.oXXXXXWo...
.ooooooooo.oooooooo...
"""
ARM_T['W']['canhang'] = (14, 38, """
........QUUTQ
........QUTTQ
........QTTRQ
........QTRRQ
........ooooo
.......oo222o
.ooooooo4432o
o4443333332o.
o32222221oo..
ooooooooo....
""")
ARM_T['W']['canlift'] = (12, 38, """
..........QUUTQ
..........QUTTQ
..........QTTRQ
..........QTRRQ
.ooooo....ooooo
o43332oooo2222o
o4433333332221o
o22222222111oo.
.ooooooooooo...
""")
ARM_T['W']['canout'] = (10, 38, """
............QUUTQ
...........QUTTTQ
..........QTTTRQ.
.........oTRRRQ..
..oooooooooooo...
.o44443333333o...
o4333333322oo....
o3222211ooo......
oooooooo.........
""")
ARM_T['W']['ready'] = (13, 38, """
.........QUUTQ
.........QUTTQ
.........QTTRQ
.........QTRRQ
.........ooooo
.........o222o
.......oo4432o
...oooo44333o.
..o4333332oo..
.o433322oo....
o33221oo......
o2211o........
.oooo.........
""")
ARM_T['W']['lift'] = (15, 38, """
.......QUUTQ.
.......QUTTQ.
.......QTTRQ.
........QTTRQ
...oooo.ooooo
.oo4332o2222o
o4433333221o.
o33222211oo..
.oooooooo....
""")
ARM_T['W']['wind'] = (19, 18, """
.ooooo....
o43332o...
o43322o...
o33221o...
.o322oo...
..o4332o..
..o4332o..
...o4332o.
...o4332o.
....o4432o
....o4332o
....oooooo
....oUUTTo
....oUUTRo
...oUTTRo.
...oUTTRo.
...oUTTRo.
..oTTRRo..
..oTTRRo..
..oTRRo...
...ooo....
""")
ARM_T['W']['top'] = (21, 18, """
.ooooo...
o43332o..
o43322o..
o33221o..
.o322o...
.o4332o..
.o4332o..
..o4332o.
..o4332o.
..o4332o.
..o4432o.
..oooooo.
..oUUTTo.
..oUUTRo.
..oUTTRo.
..oUTTRo.
.oUTTRRo.
.oTTRRo..
.oTTRRo..
.oTRRo...
..ooo....
""")
ARM_T['W']['fall'] = (12, 38, """
.........oooooo.
.......ooUUTTTRQ
..ooooooUTTTRRRQ
o443332oTTRRRRQ.
o333221oRRRooo..
o22211ooooo.....
.oooooo.........
""")
ARM_T['W']['bite'] = (14, 38, """
........QUUTQ
........QUTTQ
........QTTRQ
........QTRRQ
........ooooo
.......o2222o
.....oo44332o
..ooo43332oo.
.o433332oo...
o43322oo.....
o3221o.......
.oooo........
""")
ARM_T['W']['pull'] = (18, 38, """
....QUUTQ....
....QUTTQ....
.....QTTRQ...
.....QTTRRQ..
......ooooo..
......o2222o.
....oo44332o.
..oo43332oo..
.o43332oo....
o43322o......
o33221o......
.o221o.......
..ooo........
""")
ARM_T['W']['cast'] = (9, 36, """
.ooo...............
o332ooo.....oooooo.
o444322oooooUUTTRRQ
o4443333322oUTTTRRQ
o3333322221oTTTRRRQ
oooooooo222oTTRRQQ.
........ooooooooo..
""")
FAR_T['W']['ready'] = (7, 39, """
..........oooo.
.........oRRRQo
........oRRRRQo
.......oRRRRQo.
.......oRRRQo..
.......ooooo...
......o222o....
.....o332o.....
....o332o......
...o332o.......
.oo332o........
o3321o.........
o3221o.........
o221o..........
.ooo...........
""")
FAR_T['W']['lift'] = (10, 39, """
.......oooo.
......oRRRQo
.....oRRRRQo
....oRRRQo..
...oooooo...
.oo2221o....
o3321oo.....
o3221o......
o221o.......
.ooo........
""")
FAR_T['W']['fall'] = (5, 39, """
...........ooooo.
........oooRRRRRo
.....ooo2oRRRRRQo
...oo33322oooooo.
.oo33322ooo......
o33321oo.........
o3221o...........
o221o............
.ooo.............
""")
FAR_T['W']['bite'] = (10, 39, """
.......oooo.
......oRRRQo
......oRRRQo
.....oRRRQo.
.....oRRQo..
.....oooo...
....o221o...
...o332o....
.oo332o.....
o3321o......
o3221o......
o221o.......
.ooo........
""")
FAR_T['W']['pull'] = (13, 39, """
.....oooo.
....oRRRQo
....oRRRQo
...oRRRQo.
...oRRRQo.
...ooooo..
..o221o...
..o332o...
.oo332o...
o3321o....
o3321o....
o3221o....
o221o.....
.ooo......
""")
# ---- facing S and N: his standing legs; `bend1` a row shorter over the knee
LEGS_T['S']['stance'] = """
..oHHHHHHHHHHGGGo....
..oNMMMMMMHHHHHGo....
..oNMMMMMMHHHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMHoooNMHHHGo...
..oNMMMHo.oNMHHHGo...
..oNMMMHo.oNMHHHGo...
..oZYYXXo.oZYYXXWo...
..oZYYXXo.oZYYXXWoo..
.oZZYYXXo.oZYYXXXXWo.
.oZYYXXXo.oYYYXXXXWWo
.oooooooo.ooooooooooo
"""
LEGS_T['S']['bend1'] = """
..oHHHHHHHHHHGGGo....
..oNMMMMMMHHHHHGo....
..oNMMMMMMHHHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMHoooNMHHHGo...
..oNMMMHo.oNMHHHGo...
..oNMMMHo.oNMHHHGo...
..oZYYXXo.oZYYXXWo...
..oZYYXXo.oZYYXXWoo..
.oZZYYXXo.oZYYXXXXWo.
.oZYYXXXo.oYYYXXXXWWo
.oooooooo.ooooooooooo
"""
LEGS_T['N']['stance'] = """
..oHHHHHHHHHHGGGo
..oNMMMMMMHHHHHGo
..oNMMMMMMHHHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
.oNMMMMHoooNMHHGo
.oNMMMMHo.oNMHHGo
.oNMMMMHo.oNMHHGo
.oZYYYXXo.oZYXXWo
.oZYYYXXo.oZYXXWo
.oZYYYXXo.oZYXXWo
oZZYYXXXo.oYYXWWo
ooooooooo.ooooooo
"""
LEGS_T['N']['bend1'] = """
..oHHHHHHHHHHGGGo
..oNMMMMMMHHHHHGo
..oNMMMMMMHHHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
.oNMMMMHoooNMHHGo
.oNMMMMHo.oNMHHGo
.oNMMMMHo.oNMHHGo
.oZYYYXXo.oZYXXWo
.oZYYYXXo.oZYXXWo
.oZYYYXXo.oZYXXWo
oZZYYXXXo.oYYXWWo
ooooooooo.ooooooo
"""
# ---- the watering can facing S and N: in the hand on the screen's right, the other arm at his side
ARM_T['S']['canlow'] = (31, 40, """
oTRQo...........
oTTRRoo.........
.oTRRRRoo.......
..oTRRRQooooooo.
...oTRRo33o3332o
....ooo33223221o
.......ooooooooo
""")
ARM_T['S']['canlift'] = (31, 40, """
oTRRoo..........
oTTRRRooooooooo.
.oTRRRRQo3o3332o
..ooTRRo3323221o
....ooooooooooo.
""")
ARM_T['S']['canmid'] = (31, 40, """
oTRRo..........
oTTRRoo........
.oTRRRRoo.oooo.
..oTRRRQoo3332o
...ooTRo333221o
.....oooooooooo
""")
ARM_T['S']['canpour'] = (31, 40, """
oTRQo.......
oTTRQo......
.oTRRQo.....
.oTRRQo.....
..ooooo.....
..o332ooooo.
..oo33o3332o
....oo33221o
......oooooo
""")
ARM_T['N']['canlow'] = (30, 40, """
oTRQo....
oTRRQo...
.oTRRQo..
.oTRRQo..
..ooooo..
..o332oo.
...o3332o
...o3221o
....oooo.
""")
ARM_T['N']['canlift'] = (30, 40, """
oTRQo........
oTRRQoo......
.oTRRRQoo....
..oTRRRooooo.
...ooooo3332o
....o3323221o
.....oooooooo
""")
ARM_T['N']['canout'] = (30, 40, """
oTRRoo.........
oTTRRRoooooooo.
.oTRRRRQo33332o
..ooTRRo333221o
....ooooooooooo
""")

LEGS_T['S']['tall'] = """
..oHHHHHHHHHHGGGo....
..oNMMMMMMHHHHHGo....
..oNMMMMMMHHHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMHoooNMHHHGo...
..oNMMMHo.oNMHHHGo...
..oNMMMHo.oNMHHHGo...
..oZYYXXo.oZYYXXWo...
..oZYYXXo.oZYYXXWoo..
.oZZYYXXo.oZYYXXXXWo.
.oZYYXXXo.oYYYXXXXWWo
.oooooooo.ooooooooooo
"""
LEGS_T['S']['bend2'] = """
..oHHHHHHHHHHGGGo....
..oNMMMMMMHHHHHGo....
..oNMMMMMMHHHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMHoooNMHHHGo...
..oNMMMHo.oNMHHHGo...
..oNMMMHo.oNMHHHGo...
..oZYYXXo.oZYYXXWo...
..oZYYXXo.oZYYXXWoo..
.oZZYYXXo.oZYYXXXXWo.
.oZYYXXXo.oYYYXXXXWWo
.oooooooo.ooooooooooo
"""
LEGS_T['S']['bend3'] = """
..oHHHHHHHHHHGGGo....
..oNMMMMMMHHHHHGo....
..oNMMMMMMHHHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMMHoNMHHHGo....
..oNMMMHoooNMHHHGo...
..oNMMMHo.oNMHHHGo...
..oNMMMHo.oNMHHHGo...
..oZYYXXo.oZYYXXWo...
..oZYYXXo.oZYYXXWoo..
.oZZYYXXo.oZYYXXXXWo.
.oZYYXXXo.oYYYXXXXWWo
.oooooooo.ooooooooooo
"""
LEGS_T['N']['tall'] = """
..oHHHHHHHHHHGGGo
..oNMMMMMMHHHHHGo
..oNMMMMMMHHHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
.oNMMMMHoooNMHHGo
.oNMMMMHo.oNMHHGo
.oNMMMMHo.oNMHHGo
.oZYYYXXo.oZYXXWo
.oZYYYXXo.oZYXXWo
.oZYYYXXo.oZYXXWo
oZZYYXXXo.oYYXWWo
ooooooooo.ooooooo
"""
LEGS_T['N']['bend2'] = """
..oHHHHHHHHHHGGGo
..oNMMMMMMHHHHHGo
..oNMMMMMMHHHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
.oNMMMMHoooNMHHGo
.oNMMMMHo.oNMHHGo
.oNMMMMHo.oNMHHGo
.oZYYYXXo.oZYXXWo
.oZYYYXXo.oZYXXWo
.oZYYYXXo.oZYXXWo
oZZYYXXXo.oYYXWWo
ooooooooo.ooooooo
"""
LEGS_T['N']['bend3'] = """
..oHHHHHHHHHHGGGo
..oNMMMMMMHHHHHGo
..oNMMMMMMHHHHHGo
..oNMMMMHoNMHHHGo
..oNMMMMHoNMHHHGo
.oNMMMMHoooNMHHGo
.oNMMMMHo.oNMHHGo
.oNMMMMHo.oNMHHGo
.oZYYYXXo.oZYXXWo
.oZYYYXXo.oZYXXWo
.oZYYYXXo.oZYXXWo
oZZYYXXXo.oYYXWWo
ooooooooo.ooooooo
"""
# ---- the hoe facing S (both arms one grid, his hands closed over the haft before him) and N (he works away from us: the near
# hand shows at his side, the other elbow out)
ARM_T['S']['hoeready'] = (13, 40, """
oUUTo.............oTRQo
oUTTo.............oRRQo
.oTTRo...........oTRRo.
.oTTRRo.........oTRRQo.
..oooooo.......oooooo..
...o4332o.....o3321o...
....o4332o...o3321o....
.....o4332ooo3321o.....
......o433o43332o......
......o433o43322o......
.......ooo433221o......
.........oo3221o.......
...........oooo........
""")
ARM_T['S']['hoelow'] = (13, 40, """
oUUTo.............oTRQo
oUTTo.............oRRQo
.oTTRRo.........oTRRQo.
..oooooo.......oooooo..
...o4332o.....o3321o...
....o4332o...o3321o....
.....o4332ooo3321o.....
......o433o43332o......
......o433o43322o......
.......ooo433221o......
.........oo3221o.......
...........oooo........
""")
ARM_T['S']['hoeup'] = (13, 40, """
oUUTo.............oTRQo
oUTTo.............oRRQo
oTTRo.............oTRQo
oooooo...........oooooo
o43332oo.......oo33221o
.oo433332ooooo333221oo.
...ooo433o43332221oo...
......oooo433221oo.....
..........oooooo.......
""")
ARM_T['S']['hoehigh'] = (13, 40, """
oUUTo.............oTRQo
oUTTRo...........oTRRQo
ooooooo.........ooooooo
o433332ooo...ooo333221o
.oo44433332oo3333222oo.
...oooo433o43332oooo...
.......oooo433221o.....
...........ooooo.......
""")
ARM_T['S']['hoetop'] = (13, 40, """
oUUTo..ooooooooo..oTRQo
oUTTo.o4332o3332o.oRRQo
oTTRo.o4322o3221o.oTRQo
oooooo43322oo3221oooooo
o44333322o..oo33222221o
.o433322o.....o322221o.
..oooooo.......oooooo..
""")
ARM_T['N']['hoeready'] = (30, 40, """
oTRQo...
oTRRQo..
.oTRRQo.
.oTRRQo.
.oooooo.
..o332o.
..o332o.
..o332o.
..o3322o
..o3322o
...o221o
....ooo.
""")
ARM_T['N']['hoeup'] = (30, 40, """
oTRRo.....
oTTRQo....
.oTRRQo...
.oTRRQooo.
..oooo332o
....o3322o
.....oooo.
""")
ARM_T['N']['hoehigh'] = (30, 40, """
oTRRooooo.
oTTRRo332o
.oTRRo322o
..oooooooo
""")
ARM_T['N']['hoetop'] = (30, 38, """
.....oooo.
....oo332o
oTRoo3322o
oTTRRo322o
.oTRRRooo.
..oTRRo...
...ooo....
""")
ARM_T['N']['hoehit'] = (30, 40, """
oTRoooo.
oTTo332o
.oRo322o
..ooooo.
""")
ARM_T['N']['hoepull'] = (30, 40, """
oTRRo...
oTTRooo.
.oTo332o
..oo322o
....ooo.
""")
ARM_T['N']['bent'] = (13, 40, """
oUUTo
oUTTo
oTTRo
ooooo
o433o
.o43o
..ooo
""")

# the hoe facing S lies over his forearm; only his closed hands lie over it: their box in the arms' grid (x0, y0, x1, y1)
FIST = {'hoeready': (9, 7, 18, 13), 'hoelow': (9, 6, 18, 12), 'hoeup': (5, 5, 18, 9), 'hoehigh': (6, 4, 18, 8), 'hoetop': (6, 0, 17, 4)}

# a tool's own cell (w, h), its frame in the middle of the width; and what the game is told of a row (her can's: where the water ends
# from the rose, and which frames pour)
CELL = {t: (64, 64) for t in ('can', 'hoe', 'axe', 'pick', 'rod')}
STAGING = {}

SWING = {'can': {}, 'hoe': {}, 'axe': {}, 'pick': {}, 'rod': {}}
_d = lambda legs, dy, lean, head, near, far, at, of, off='mid': dict(legs=legs, dy=dy, lean=lean, head=head, near=near, far=far, at=at, of=of, off=off)
# the axe and the pick facing S: one arm swings, the screen's left; carried upright, raised, coming down before him, the hit
ARM_T['S']['axcarry'] = (6, 38, """
.oooo.......
o4332o......
o4322o.oUUTo
o3321o.oUTTo
.oo32ooUTTRo
.o443ooooooo
.o44333o332o
..o44333322o
...oo433221o
.....oooooo.
""")
ARM_T['S']['axhigh'] = (4, 22, """
..oooo........
.o4332o.......
.o4322o.......
.o3321o.......
.oo332o.......
..o432o.......
..o432o.......
..o4332o......
.o44332o......
.o44332o......
.o43332o......
.o43332o......
.o43332oo.....
.o4333oUUo....
.o4333oUUUo...
.oo333oUUUToo.
..oo32oUUTTTTo
...ooooUTTTTTo
......oUTTTTTo
......ooTTTTRo
.......ooTTRRo
........oTRRRo
........oooooo
""")
ARM_T['S']['axfront'] = (11, 42, """
.ooooo.
o44332o
o43322o
o33221o
.ooooo.
""")
ARM_T['S']['axhit'] = (12, 40, """
.oUUTo.
.oUTTo.
.oTTRo.
.ooooo.
.o2222o
.o4332o
o44332o
o43322o
o33221o
.ooooo.
""")

# the same two facing N, on the screen's right
ARM_T['N']['axcarry'] = (30, 38, """
.......oooo.
......o3332o
oTRQo.o3332o
oTRQo.o3332o
oTRRQoo32oo.
ooooooo332o.
o332o33322o.
o43333322o..
o433322oo...
.oooooo.....
""")
ARM_T['N']['axhigh'] = (30, 22, """
........oooo..
.......o3332o.
.......o3332o.
.......o3332o.
.......o332oo.
.......o332o..
.......o332o..
......o3332o..
......o33322o.
......o33322o.
......o33322o.
......o33322o.
.....oo33322o.
....oRQo3332o.
...oTRQo3332o.
.ooTRRQo332oo.
oTTRRRQo32oo..
oTTRRRQoooo...
oTTRRRQo......
oTRRRQoo......
oTRRQoo.......
oTRRQo........
oooooo........
""")

# the rod: thrown out before him (E), held in the hand on the screen's right (S); raised and carried as the axe's facing N
ARM_T['E']['cast'] = (22, 36, """
...............ooo.
.oooooo.....ooo332o
QUUTTRRooooo444322o
QUTTTRRo4443333322o
QTTTRRRo3333322221o
.QTTRRQo222oooooooo
..ooooooooo........
""")
ARM_T['S']['rodhold'] = (30, 40, """
oTRQo.....
oTRRQo....
.oTRRQo...
.ooooooo..
..o43322o.
..oo4322o.
...o3221o.
....oooo..
""")
ARM_T['S']['rodhigh'] = ARM_T['N']['axhigh']
ARM_T['S']['rodcarry'] = ARM_T['N']['axcarry']

SWING['can']['E'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'canhang', None, (27, 47), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'canlift', None, (29, 46), 1),
    _d('stance', 0, (0, 0, 0), (0, 0), 'canout', None, (26, 44), 2),
    _d('stance', 0, (1, 0, 0), (0, 0), 'canout', None, (25, 43), 3),
    _d('bend1', 1, (1, 0, 0), (1, 0), 'canout', None, (25, 44), 4),
    _d('bend1', 1, (2, 1, 0), (1, 0), 'canout', None, (26, 44), 5),
    _d('stance', 0, (1, 0, 0), (1, 0), 'canout', None, (27, 44), 6),
    _d('bend1', 1, (1, 0, 0), (0, 0), 'canhang', None, (28, 48), 7),
]
SWING['hoe']['E'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'ready', 'ready', (33, 48), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'lift', 'lift', (31, 44), 1),
    _d('bend2', 2, (-2, -1, -1), (-1, 0), 'wind', None, (26, 11), 2),
    _d('bend3', 3, (-2, -1, -1), (-2, 0), 'top', None, (18, 8), 3),
    _d('stance', 0, (-1, 0, 0), (0, 0), 'fall', 'fall', (35, 39), 4),
    _d('bend3', 3, (2, 1, 0), (2, 0), 'bite', 'bite', (28, 34), 5),
    _d('bend2', 2, (1, 0, 0), (1, 0), 'pull', 'pull', (27, 42), 6),
    _d('bend1', 1, (1, 0, 0), (0, 0), 'ready', 'ready', (34, 49), 7),
]
SWING['can']['W'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'canhang', None, (3, 47), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'canlift', None, (1, 46), 1),
    _d('stance', 0, (0, 0, 0), (0, 0), 'canout', None, (3, 44), 2),
    _d('stance', 0, (-1, 0, 0), (0, 0), 'canout', None, (5, 43), 3),
    _d('bend1', 1, (-1, 0, 0), (-1, 0), 'canout', None, (5, 44), 4),
    _d('bend1', 1, (-2, -1, 0), (-1, 0), 'canout', None, (4, 44), 5),
    _d('stance', 0, (-1, 0, 0), (-1, 0), 'canout', None, (2, 44), 6),
    _d('bend1', 1, (-1, 0, 0), (0, 0), 'canhang', None, (2, 48), 7),
]
SWING['hoe']['W'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'ready', 'ready', (2, 48), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'lift', 'lift', (5, 44), 1),
    _d('bend2', 2, (2, 1, 1), (1, 0), 'wind', None, (5, 11), 2),
    _d('bend3', 3, (2, 1, 1), (2, 0), 'top', None, (9, 8), 3),
    _d('stance', 0, (1, 0, 0), (0, 0), 'fall', 'fall', (3, 39), 4),
    _d('bend3', 3, (-2, -1, 0), (-2, 0), 'bite', 'bite', (1, 34), 5),
    _d('bend2', 2, (-1, 0, 0), (-1, 0), 'pull', 'pull', (1, 42), 6),
    _d('bend1', 1, (-1, 0, 0), (0, 0), 'ready', 'ready', (1, 49), 7),
]
SWING['can']['S'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'canlow', None, (34, 44), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'canlift', None, (34, 42), 1),
    _d('stance', 0, (0, 0, 0), (0, 0), 'canmid', None, (33, 43), 2),
    _d('stance', 0, (0, 0, 0), (0, 1), 'canpour', None, (33, 45), 3),
    _d('bend1', 1, (0, 0, 0), (0, 1), 'canpour', None, (33, 46), 4),
    _d('bend1', 1, (0, 0, 0), (0, 1), 'canpour', None, (33, 46), 5),
    _d('stance', 0, (0, 0, 0), (0, 1), 'canpour', None, (33, 45), 6),
    _d('stance', 0, (0, 0, 0), (0, 0), 'canmid', None, (33, 43), 7),
]
SWING['can']['N'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'canlow', None, (30, 48), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'canlift', None, (34, 46), 1),
    _d('stance', 0, (0, 0, 0), (0, 0), 'canout', None, (36, 44), 2),
    _d('stance', 0, (0, 0, 0), (0, 1), 'canout', None, (31, 42), 3),
    _d('bend1', 1, (0, 0, 0), (0, 1), 'canout', None, (31, 43), 4),
    _d('bend1', 1, (0, 0, 0), (0, 1), 'canout', None, (31, 43), 5),
    _d('stance', 0, (0, 0, 0), (0, 1), 'canout', None, (31, 42), 6),
    _d('stance', 0, (0, 0, 0), (0, 0), 'canout', None, (36, 44), 7),
]
SWING['hoe']['S'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'hoeready', None, (5, 49), 0, None),
    _d('stance', 0, (0, 0, 0), (0, 0), 'hoeup', None, (5, 45), 1, None),
    _d('stance', 0, (0, 0, 0), (0, 0), 'hoehigh', None, (7, 43), 2, None),
    _d('tall', -1, (0, 0, 0), (0, 0), 'hoetop', None, (8, 41), 3, None),
    _d('stance', 0, (0, 0, 0), (0, 0), 'hoeup', None, (9, 45), 4, None),
    _d('bend3', 3, (0, 0, 0), (0, 1), 'hoelow', None, (0, 51), 5, None),
    _d('bend2', 2, (0, 0, 0), (0, 1), 'hoeup', None, (2, 47), 6, None),
    _d('stance', 0, (0, 0, 0), (0, 0), 'hoelow', None, (5, 48), 7, None),
]
SWING['hoe']['N'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'hoeready', None, (35, 47), 0, 'bent'),
    _d('stance', 0, (0, 0, 0), (0, 0), 'hoeup', None, (36, 43), 1, 'bent'),
    _d('stance', 0, (0, 0, 0), (0, 0), 'hoehigh', None, (37, 40), 2, 'bent'),
    _d('tall', -1, (0, 0, 0), (0, 0), 'hoetop', None, (29, 32), 3, 'bent'),
    _d('stance', 0, (0, 0, 0), (0, 0), 'hoehigh', None, (28, 35), 4, 'bent'),
    _d('bend2', 2, (0, 0, 0), (0, 1), 'hoehit', None, (33, 42), 5, 'bent'),
    _d('bend2', 2, (0, 0, 0), (0, 1), 'hoepull', None, (33, 42), 6, 'bent'),
    _d('bend1', 1, (0, 0, 0), (0, 0), 'hoeup', None, (36, 44), 7, 'bent'),
]

SWING['axe']['E'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'ready', 'ready', (36, 49), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'lift', 'lift', (33, 44), 0),
    _d('bend2', 2, (-2, -1, -1), (-1, 0), 'wind', None, (13, 3), 2),
    _d('bend3', 3, (-2, -1, -1), (-2, 0), 'top', None, (11, 4), 3),
    _d('stance', 0, (-1, 0, 0), (0, 0), 'fall', 'fall', (43, 43), 5),
    _d('bend3', 3, (2, 1, 0), (2, 0), 'bite', 'bite', (39, 50), 5),
    _d('bend2', 2, (1, 0, 0), (1, 0), 'bite', 'bite', (39, 49), 6),
    _d('bend1', 1, (1, 0, 0), (0, 0), 'ready', 'ready', (37, 50), 0),
]
SWING['pick']['E'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'ready', 'ready', (36, 48), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'lift', 'lift', (33, 43), 0),
    _d('bend2', 2, (-2, -1, -1), (-1, 0), 'wind', None, (10, 3), 2),
    _d('bend3', 3, (-2, -1, -1), (-2, 0), 'top', None, (0, 17), 3),
    _d('stance', 0, (-1, 0, 0), (0, 0), 'fall', 'fall', (43, 40), 5),
    _d('bend3', 3, (2, 1, 0), (2, 0), 'bite', 'bite', (38, 48), 5),
    _d('bend2', 2, (1, 0, 0), (1, 0), 'bite', 'bite', (38, 48), 6),
    _d('bend1', 1, (1, 0, 0), (0, 0), 'ready', 'ready', (37, 49), 0),
]
SWING['axe']['W'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'ready', 'ready', (0, 49), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'lift', 'lift', (3, 44), 0),
    _d('bend2', 2, (2, 1, 1), (1, 0), 'wind', None, (19, 3), 2),
    _d('bend3', 3, (2, 1, 1), (2, 0), 'top', None, (21, 4), 3),
    _d('stance', 0, (1, 0, 0), (0, 0), 'fall', 'fall', (-3, 43), 5),
    _d('bend3', 3, (-2, -1, 0), (-2, 0), 'bite', 'bite', (1, 50), 5),
    _d('bend2', 2, (-1, 0, 0), (-1, 0), 'bite', 'bite', (1, 49), 6),
    _d('bend1', 1, (-1, 0, 0), (0, 0), 'ready', 'ready', (-1, 50), 0),
]
SWING['pick']['W'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'ready', 'ready', (0, 48), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'lift', 'lift', (3, 43), 0),
    _d('bend2', 2, (2, 1, 1), (1, 0), 'wind', None, (23, 3), 2),
    _d('bend3', 3, (2, 1, 1), (2, 0), 'top', None, (40, 16), 3),
    _d('stance', 0, (1, 0, 0), (0, 0), 'fall', 'fall', (-4, 40), 5),
    _d('bend3', 3, (-2, -1, 0), (-2, 0), 'bite', 'bite', (1, 48), 5),
    _d('bend2', 2, (-1, 0, 0), (-1, 0), 'bite', 'bite', (1, 48), 6),
    _d('bend1', 1, (-1, 0, 0), (0, 0), 'ready', 'ready', (-1, 49), 0),
]
SWING['axe']['S'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'axcarry', None, (-2, 20), 0, 'right'),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axcarry', None, (-2, 19), 1, 'right'),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axhigh', None, (-3, 4), 2, 'right'),
    _d('tall', -1, (0, 0, 0), (0, 0), 'axhigh', None, (-3, 3), 2, 'right'),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axfront', None, (10, 46), 4, 'right'),
    _d('bend2', 2, (0, 0, 0), (0, 1), 'axhit', None, (9, 45), 5, 'right'),
    _d('bend1', 1, (0, 0, 0), (0, 1), 'axhit', None, (5, 44), 6, 'right'),
    _d('stance', 0, (0, 0, 0), (0, 0), 'hoeready', None, (8, 37), 7, None),
]
SWING['pick']['S'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'axcarry', None, (-2, 17), 0, 'right'),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axcarry', None, (-2, 16), 1, 'right'),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axhigh', None, (-3, 1), 2, 'right'),
    _d('tall', -1, (0, 0, 0), (0, 0), 'axhigh', None, (-3, 0), 2, 'right'),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axfront', None, (4, 46), 4, 'right'),
    _d('bend2', 2, (0, 0, 0), (0, 1), 'axhit', None, (5, 47), 5, 'right'),
    _d('bend1', 1, (0, 0, 0), (0, 1), 'axhit', None, (2, 46), 6, 'right'),
    _d('stance', 0, (0, 0, 0), (0, 0), 'hoeready', None, (9, 39), 7, None),
]
SWING['axe']['N'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'axcarry', None, (36, 18), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axcarry', None, (36, 17), 1),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axhigh', None, (37, 10), 2),
    _d('tall', -1, (0, 0, 0), (0, 0), 'axhigh', None, (37, 9), 2),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axcarry', None, (37, 27), 7),
    _d('bend2', 2, (0, 0, 0), (0, 1), 'canout', None, (36, 26), 5),
    _d('bend1', 1, (0, 0, 0), (0, 1), 'canout', None, (36, 21), 6),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axcarry', None, (37, 27), 7),
]
SWING['pick']['N'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'axcarry', None, (32, 20), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axcarry', None, (32, 19), 1),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axhigh', None, (32, 10), 2),
    _d('tall', -1, (0, 0, 0), (0, 0), 'axhigh', None, (32, 9), 2),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axcarry', None, (36, 26), 7),
    _d('bend2', 2, (0, 0, 0), (0, 1), 'canout', None, (36, 21), 5),
    _d('bend1', 1, (0, 0, 0), (0, 1), 'canout', None, (36, 13), 6),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axcarry', None, (36, 26), 7),
]
SWING['rod']['E'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'lift', None, (29, 24), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'lift', None, (31, 20), 1),
    _d('stance', 0, (-1, -1, -1), (-1, 0), 'wind', None, (16, 1), 2),
    _d('stance', 0, (-1, -1, -1), (-1, 0), 'top', None, (11, 3), 3),
    _d('stance', 0, (1, 0, 0), (1, 0), 'cast', None, (38, 14), 4),
    _d('stance', 0, (1, 0, 0), (0, 0), 'lift', None, (30, 24), 5),
    _d('stance', 0, (0, 0, 0), (0, 0), 'lift', None, (27, 28), 6),
    _d('stance', 0, (0, 0, 0), (0, 0), 'lift', None, (29, 24), 7),
]
SWING['rod']['W'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'lift', None, (2, 24), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'lift', None, (3, 20), 1),
    _d('stance', 0, (1, 1, 1), (1, 0), 'wind', None, (11, 1), 2),
    _d('stance', 0, (1, 1, 1), (1, 0), 'top', None, (11, 1), 3),
    _d('stance', 0, (-1, 0, 0), (-1, 0), 'cast', None, (3, 14), 4),
    _d('stance', 0, (-1, 0, 0), (0, 0), 'lift', None, (3, 24), 5),
    _d('stance', 0, (0, 0, 0), (0, 0), 'lift', None, (0, 28), 6),
    _d('stance', 0, (0, 0, 0), (0, 0), 'lift', None, (2, 24), 7),
]
SWING['rod']['S'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'rodhold', None, (32, 25), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'rodhold', None, (33, 23), 1),
    _d('stance', 0, (0, 0, 0), (0, 0), 'rodhigh', None, (38, 1), 2),
    _d('stance', 0, (0, 0, 0), (0, 0), 'rodhigh', None, (39, 8), 3),
    _d('stance', 0, (0, 0, 0), (0, 0), 'rodcarry', None, (35, 25), 4),
    _d('bend1', 1, (0, 0, 0), (0, 1), 'rodhold', None, (34, 50), 5),
    _d('stance', 0, (0, 0, 0), (0, 0), 'rodhold', None, (38, 42), 6),
    _d('stance', 0, (0, 0, 0), (0, 0), 'rodhold', None, (32, 25), 7),
]
SWING['rod']['N'] = [
    _d('stance', 0, (0, 0, 0), (0, 0), 'canlow', None, (32, 26), 0),
    _d('stance', 0, (0, 0, 0), (0, 0), 'canlow', None, (34, 24), 1),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axhigh', None, (38, 1), 2),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axhigh', None, (39, 8), 3),
    _d('stance', 0, (0, 0, 0), (0, 0), 'axcarry', None, (37, 19), 4),
    _d('bend1', 1, (0, 0, 0), (0, 1), 'canlow', None, (34, 36), 5),
    _d('stance', 0, (0, 0, 0), (0, 0), 'canlow', None, (37, 41), 6),
    _d('stance', 0, (0, 0, 0), (0, 0), 'canlow', None, (32, 26), 7),
]


# ================= the frames put together =================
import sys
import farm_m
farm_m.use(sys.modules[__name__])         # (the hoe, the can, the axe and the pick: farm_m.py's rows, in all four facings)
CELL.update({t: farm_m.CELL[t] for t in farm_m.TOOLS})


def tool_frame(tool, f, k, hair=None):
    """frame k of a tool's swing facing f: his body over bent knees, leaning in three steps, the head, the near arm"""
    import him as H
    C, HM = H.C, H.HM
    s = SWING[tool][f][k]
    dy, (a, b, c), w = s['dy'], s['lean'], s.get('bow', 0)         # (bow: the shoulders so far down over the waist, up if less than 0)
    body = (HM.BODY[f][0], HM.BODY[f][1], '\n'.join(C.part(HM.BODY[f][2])[:9]))

    def arm(A, pose):
        x, y, rows = A[f][pose]
        return ('darm', C.part(rows), x + a, y + dy + w)
    seq = [arm(FAR_T, s['far'])] if s['far'] else []
    seq += [('legs', C.part(LEGS_T[f][s['legs']]), LEGS_T_AT[f], 46 + dy)]
    for name, g, bands in (('body', body, ((0, 5, a), (5 + w, 7, b), (7, 9, c))), ('tee', HM.ITEMS['tee'][f], ((0, 5, a), (5 + w, 7, b), (7, None, c)))):
        seq += [H.cut(name, g, n, dy + (w if not r0 else 0), r0, r1) for r0, r1, n in bands]
    if f in 'SN':       # the other arm: his own at rest (him_w.ARM_S), on the screen's left
        if s['off'] == 'right':     # (the near arm is the screen's left one: his other hangs on the right)
            x, rows = H.HW.ARM_S['L']['mid']
            seq += [('darm', C.part(rows), x + a, 40 + dy + w)]
        elif s['off'] in H.HW.ARM_S['R']:
            x, rows = H.HW.ARM_S['R'][s['off']]
            seq += [('darm', C.part(rows), x + a, 40 + dy + w)]
        elif s['off']:
            seq += [arm(ARM_T, s['off'])]
        seq += [arm(ARM_T, s['near'])]
        return seq + H.head_parts(f, s['head'][0], dy + s['head'][1], hair or H.HAIR)
    seq += H.head_parts(f, s['head'][0], dy + s['head'][1], hair or H.HAIR)
    return seq + [arm(ARM_T, s['near'])]


def tool_entry(tool, f, k):
    """her drawing of the tool for this frame (tools_f.py), moved into his hands, left out where his arm, or facing S with the hoe
    his closed hand, covers it: {origin, back, front, tip, smear} as tools_f.py types them, the parts as rows"""
    import him as H, tools_f as TF
    C = H.C
    s = SWING[tool][f][k]
    if 'tool' in s:
        return s['tool']
    e = getattr(TF, tool.upper())[f][s['of']]
    box, own = FIST.get(s['near']), set()
    for name, rows, x0, y0 in tool_frame(tool, f, k):
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                if c != '.':
                    mine = name == 'darm' and (box is None or box[0] <= i < box[2] and box[1] <= j < box[3])
                    (own.add if mine else own.discard)((x0 + i, y0 + j))
    X, Y = s['at']
    rows = lambda g: (C.part(g) if isinstance(g, str) else list(g)) if g else None
    if f in 'EW' and e.get('back') and not e.get('front'):      # (side on it is in his near hand: before his head, not behind it as hers)
        e = dict(e, front=e['back'], back=None)
    front, sm = rows(e.get('front')), e.get('smear') if s['of'] == k else None
    if front:
        front = [''.join('.' if (X + i, Y + j) in own else c for i, c in enumerate(r)) for j, r in enumerate(front)]
    dx, dy = X - e['origin'][0], Y - e['origin'][1]
    return {'origin': [X, Y], 'back': rows(e.get('back')), 'front': front, 'tip': [e['tip'][0] + dx, e['tip'][1] + dy],
            'smear': [sm[0] + dx, sm[1] + dy, rows(sm[2]), sm[3]] if sm else None}


REDRAW = ('rod',)           # (their arms are still the ones drawn before the ruler: listed by `arms`, not yet a fault)


def arms(tools=None):
    """every arm of every frame under the ruler (ruler.py): [(tool, facing, frame, which arm, length, thickness, both arms in one?, faults)]"""
    import him as H, ruler
    out = []
    for tool in tools or SWING:
        for f in SWING[tool]:
            for k, s in enumerate(SWING[tool][f]):
                for A, key in ((ARM_T, 'near'), (ARM_T, 'off'), (FAR_T, 'far')):
                    if s.get(key) in A[f]:
                        g = H.C.part(A[f][s[key]][2])
                        out += [(tool, f, k, key, n, w, both, ruler.over(g)) for n, w, both in ruler.measure(g)]
    return out


def arms_faults():
    """how many arms are longer or thicker than his own standing (OWNER_QUEUE 148), and how many tools are not their one model (151): none may be"""
    bad = [a for a in arms() if a[7]]
    for t, f, k, key, *_, why in bad:
        if t not in REDRAW:
            print('STRETCHED %s_%s_%d %s: %s' % (t, f, k, key, why))
    old = [a for a in bad if a[0] in REDRAW]
    if old:
        print('to be redrawn, stretched: ' + ', '.join('%s %d' % (t, len({a[1:3] for a in old if a[0] == t})) for t in REDRAW) + ' frames')
    return len(bad) - len(old) + farm_m.model_faults()


def staging(tool):
    """what the game is told of a tool's rows (sheet.py tool_staging, hers): the can's water; the axe's target facing S and N, moved
    as his blade lies beside hers in the strike, with the frames drawn over it and the stumps its bite fits"""
    import sheet as SH, tools_f as TF, him as H
    out = dict(STAGING.get(tool, {}))
    if tool in farm_m.TOOLS:
        out.update(farm_m.staging(tool, H.row_of(tool)))
        return out
    for f in 'SN':
        if (tool, f) in SH.TOOL_TARGET and f in SWING[tool]:
            (tx, ty), (x, y), (hx, hy) = SH.TOOL_TARGET[(tool, f)], SWING[tool][f][5]['at'], getattr(TF, tool.upper())[f][5]['origin']
            out.setdefault('target', {})[{'N': '12', 'S': '14'}[f]] = [tx + x - hx, ty + y - hy]
            if (tool, f) in SH.TOOL_OVER:
                out.setdefault('over', {})[{'N': '12', 'S': '14'}[f]] = list(SH.TOOL_OVER[(tool, f)])
    if 'target' in out and tool in SH.BITE:
        out['bite'] = SH.bite_targets()
    return out


def with_tool(tool, f, k, hair=None):
    """the frame with the tool in his hands, in the game's order (the back part, he, the front part, the smear), 96 wide and as tall as the
    tool's own cell; returns it and the frame's column"""
    import numpy as np, him as H, tools_f as TF
    C = H.C
    h = max(C.FH, CELL.get(tool, (0, 0))[1])
    e, out = tool_entry(tool, f, k), np.zeros((h, 96, 4), np.uint8)

    def lay(a):
        out[a[..., 3] > 0] = a[a[..., 3] > 0]
    draw = lambda rows, x, y: C.render(C.compose([(rows, 24 + x, y)], 96, h), TF.PAL)
    under = e['smear'] and e['smear'][3] == 'back'
    if under:
        lay(draw(e['smear'][2], *e['smear'][:2]))
    if e['back']:
        lay(draw(e['back'], *e['origin']))
    me = np.zeros_like(out)
    me[:C.FH, 24:72] = H.frame_rgba(tool_frame(tool, f, k, hair))
    lay(me)
    if e['front']:
        lay(draw(e['front'], *e['origin']))
    if e['smear'] and not under:
        lay(draw(e['smear'][2], *e['smear'][:2]))
    return out, 24


if __name__ == '__main__':
    # him_t.py <out.png> [scale]: every swing drawn, a row each
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import numpy as np
    from PIL import Image
    sc = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    todo = [(t, f) for t in SWING for f in SWING[t] if len(sys.argv) < 4 or f in sys.argv[3] or t in sys.argv[3]]
    im = Image.new('RGB', (8 * 60 * sc, len(todo) * 60 * sc), (92, 110, 84))
    for r, (t, f) in enumerate(todo):
        for k in range(8):
            c = Image.fromarray(with_tool(t, f, k)[0], 'RGBA').crop((18, 4, 78, 64)).resize((60 * sc, 60 * sc), 0)
            im.paste(c, (k * 60 * sc, r * 60 * sc), c)
    im.save(sys.argv[1])
