"""Parts both bodies share (the same letters render in each body's own ramps, as the game's recolourable slots do):
arms in their swing poses and the legs of every walk frame. Every pixel typed by hand.
Legs facing S: x0 17, y0 48 (hips) - soles on y61 (y62 for a foot stepping toward the camera)."""

# ---- arms facing S. Left = the screen-left arm (her right arm). y0 37 (the shoulder's top line) ------------------------
# poses: mid (hanging), fwd1/fwd2 (swinging toward the camera: the hand lower, at fwd2 also in over the hip),
#        back1/back2 (swinging away: the hand higher and a step darker)
ARM_SL = {
    'mid': """
oooo
oUTQ
oUTQ
oUTQ
oTTQ
oTRo
oTRo
oUUo
o43o
o43o
o43o
o32o
o32o
.oo.
""",
    'fwd1': """
oooo
oUTQ
oUTQ
oUTQ
oTTQ
oTRo
oTRo
oUUo
o43o
o43o
o43o
o43o
o32o
o32o
.oo.
""",
    'fwd2': """
oooo.
oUTQ.
oUTQ.
oUTQ.
oTTQ.
oTRo.
oTRo.
oUUo.
o43o.
o443o
.o43o
.o43o
.o33o
.o32o
..oo.
""",
    'back1': """
oooo
oUTQ
oUTQ
oUTQ
oTTQ
oTRo
oTRo
oTTo
o43o
o43o
o32o
o32o
.oo.
""",
    'back2': """
oooo
oUTQ
oUTQ
oUTQ
oTTQ
oTRo
oTRo
oTRo
o32o
o32o
o21o
.oo.
""",
}
ARM_SR = {
    'mid': """
oooo
QRRo
QRQo
QRQo
QRQo
oRQo
oRQo
oTRo
o21o
o21o
o21o
o32o
o21o
.oo.
""",
    'fwd1': """
oooo
QRRo
QRQo
QRQo
QRQo
oRQo
oRQo
oTRo
o21o
o21o
o21o
o21o
o32o
o21o
.oo.
""",
    'fwd2': """
.oooo
.QRRo
.QRQo
.QRQo
.QRQo
.oRQo
.oRQo
.oTRo
.o21o
o321o
o32o.
o32o.
o32o.
o21o.
.oo..
""",
    'back1': """
oooo
QRRo
QRQo
QRQo
QRQo
oRQo
oRQo
oRQo
o21o
o21o
o21o
o21o
.oo.
""",
    'back2': """
oooo
QRRo
QRQo
QRQo
QRQo
oRQo
oRQo
oRQo
o11o
o21o
o11o
.oo.
""",
}
ARM_SR_DX = {'fwd2': -1}     # parts drawn one column wider to the left

# ---- legs facing S: x0 17, y0 48. L' = the screen-left leg (her right leg) ----------------------------------------------
LEGS_S_IDLE = """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoHHHHo..
..oNMMMoHHHGo..
..oNMMHoMHHGo..
..oNNMHoMHHGo..
..oNMMHoHHGGo..
..oMMMHoHHHGo..
..oMMHHoHHGGo..
..oZYYXoXYXWo..
..oZYYXoXYXWo..
.oYZYYXoXYXXWo.
.oZzYYXoXYXXWo.
.ooooooooooooo.
"""

# walk S, today's 8 frames (sheet columns 1-8): contact, down, passing, up, then the other leg.
# a foot stepping toward the camera lands a row lower (y62) and a boot taller; a foot pushing off lifts and shortens.
LEGS_S = [
    # 1 contact: L' forward (sole y62), R' back on its toe (sole y60)
    """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoHHHHo..
..oNMMMoHHHGo..
..oNMMHoHHHGo..
..oNNMHoHHHGo..
..oNMMHoHHGGo..
..oNMMHoGHGGo..
..oMMHHoXYXWo..
..oZYYXoXYXWo..
..oZYYXoYXXWo..
.oYZYYXoXXXWo..
.oZYYYXoooooo..
.oZzYYXo.......
.ooooooo.......
""",
    # 2 down: L' planted, R' lifting (sole y59)
    """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoHHHHo..
..oNMMMoHHHGo..
..oNNMHoHHHGo..
..oNMMHoHHGGo..
..oNMMHoGHGGo..
..oMMMHoXYXWo..
..oMMHHoXYXWo..
..oZYYXoYXXWo..
..oZYYXoXXXWo..
.oYZYYXoooooo..
.oZzYYXo.......
.ooooooo.......
""",
    # 3 passing: L' planted, R' passing, its knee forward (a lit cap)
    """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoHHHHo..
..oNMMMoHMHGo..
..oNMMHoHNHGo..
..oNNMHoHHHGo..
..oNMMHoGHGGo..
..oMMMHoXYXWo..
..oMMHHoXYXWo..
..oZYYXoYXXWo..
..oZYYXoXXXWo..
.oYZYYXoooooo..
.oZzYYXo.......
.ooooooo.......
""",
    # 4 up: L' pushing, R' reaching forward (sole y60)
    """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoHHHHo..
..oNMMMoHHHGo..
..oNMMHoHHHGo..
..oNNMHoHHHGo..
..oNMMHoHHGGo..
..oMMMHoHHHGo..
..oMMHHoXYXWo..
..oZYYXoXYXWo..
..oZYYXoYXXWo..
.oYZYYXoXXXXWo.
.oZzYYXooooooo.
.ooooooo.......
""",
    # 5 contact: R' forward (sole y62), L' back on its toe (sole y60)
    """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoHHHHo..
..oNMMMoHHHGo..
..oNMMHoHHHGo..
..oNMMHoHHGGo..
..oNMHHoHHHGo..
..oMMHHoHHGGo..
..oZYXXoHHGGo..
..oZYYXoXYXWo..
..oYYXXoXYXWo..
..oZYXXoXYXXWo.
..ooooooXYXXWo.
.......oYYXXWo.
.......ooooooo.
""",
    # 6 down: R' planted, L' lifting (sole y59)
    """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoHHHHo..
..oNMMMoHHHGo..
..oNMMHoHHHGo..
..oNMHHoHHGGo..
..oMMHHoHHHGo..
..oZYXXoHHGGo..
..oZYYXoHHGGo..
..oYYXXoXYXWo..
..oZYXXoXYXWo..
..ooooooXYXXWo.
.......oXYXXWo.
.......ooooooo.
""",
    # 7 passing: R' planted, L' passing, its knee forward (a lit cap)
    """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoHHHHo..
..oNMNMoHHHGo..
..oNNNHoHHHGo..
..oNMHHoHHGGo..
..oMMHHoHHHGo..
..oZYXXoHHGGo..
..oZYYXoHHGGo..
..oYYXXoXYXWo..
..oZYXXoXYXWo..
..ooooooXYXXWo.
.......oXYXXWo.
.......ooooooo.
""",
    # 8 up: R' pushing, L' reaching forward (sole y60)
    """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoHHHHo..
..oNMMMoHHHGo..
..oNMMHoHHHGo..
..oNNMHoHHGGo..
..oNMMHoHHHGo..
..oMMMHoHHGGo..
..oZYYXoHHGGo..
..oZYYXoXYXWo..
..oYYYXoXYXWo..
.oYZYYXoXYXXWo.
.oooooooXYXXWo.
.......ooooooo.
""",
]

# body bob per walk frame (contact 0, down +1, passing 0, up -1) and the arm poses (opposite the legs)
BOB = [0, 1, 0, -1, 0, 1, 0, -1]
ARMS_S = [('back2', 'fwd2'), ('back1', 'fwd1'), ('mid', 'mid'), ('fwd1', 'back1'),
          ('fwd2', 'back2'), ('fwd1', 'back1'), ('mid', 'mid'), ('back1', 'fwd1')]

# ---- arms facing E. Near arm (over the torso): x0 22 + ARM_EN_DX, y0 38. Far arm (behind the torso, a step darker,
# showing only where it swings past the body): x0 from ARM_EF_X, y0 38 -------------------------------------------------
ARM_EN = {
    'mid': """
QUUTQ
QUTTQ
QUTRQ
QUTRQ
QTTRQ
QTRRQ
oUUTo
.o43o
.o43o
.o43o
.o33o
.o32o
..oo.
""",
    'fwd1': """
QUUTQ.
QUTTQ.
QUTRQ.
QUTRQ.
.QTTRQ
.QTRRQ
.oUUTo
.o443o
..o43o
..o43o
..o33o
..o32o
...oo.
""",
    'fwd2': """
QUUTQ..
QUTTQ..
QUTRQ..
.QUTRQ.
.QTTRQ.
.QTRRQ.
..oUUTo
..o443o
...o43o
...o33o
...o32o
....oo.
""",
    'back1': """
.QUUTQ
.QUTTQ
.QUTRQ
QUTRQ.
QTTRQ.
QTRRQ.
oUUTo.
o43o..
o43o..
o43o..
o33o..
o32o..
.oo...
""",
    'back2': """
..QUUTQ
..QUTTQ
.QUTRQ.
.QUTRQ.
QTTRQ..
QTRRQ..
oUUTo..
o43o...
o43o...
o33o...
o32o...
.oo....
""",
}
ARM_EN_DX = {'mid': 0, 'fwd1': 0, 'fwd2': 0, 'back1': -1, 'back2': -2}
ARM_EF = {
    'mid': """
QRRRQ
QRRQQ
QRRQQ
QRRQQ
QRQQQ
QRQQQ
oRRQo
.o21o
.o21o
.o21o
.o21o
.o11o
..oo.
""",
    'fwd1': """
QRRQ....
QRRQ....
.QRRQ...
.QRQQ...
..QRQQ..
..QRQQ..
...oRRo.
...o21o.
....o21o
....o21o
....o11o
.....oo.
""",
    'fwd2': """
QRRQ.....
QRRQ.....
.QRRQ....
.QRQQ....
..QRQQ...
..QRQQ...
...oRRo..
....o21o.
.....o21o
.....o21o
.....o11o
......oo.
""",
    'back1': """
...QRRQ
...QRRQ
..QRRQ.
..QRQQ.
.QRQQ..
.QRQQ..
.oRRo..
o21o...
o21o...
o21o...
o11o...
.oo....
""",
    'back2': """
....QRRQ
....QRRQ
...QRRQ.
...QRQQ.
..QRQQ..
..QRQQ..
.oRRo...
o21o....
o21o....
o21o....
o11o....
.oo.....
""",
}
ARM_EF_X = {'mid': 22, 'fwd1': 23, 'fwd2': 24, 'back1': 19, 'back2': 18}

# ---- legs facing E: x0 14, y0 48 (hips) - soles y61. Near leg lit (N M H, boots Z Y X), far leg a step darker (H G,
# boots X W) and behind. Joint plan per frame (hip, knee, ankle), stride about 25 degrees each way ----------------------
LEGS_E_IDLE = """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
......oNMMMMHHo......
......oNMMMMHHo......
......oNMMMHHo.......
......oNMMMHHo.......
.....oGNMMHHo........
.....oGNMMHHo........
.....oGMMMHHo........
.....oWYYYXXo........
.....oWZYYYXXo.......
.....oWZYYYXXo.......
.....oXZzYYYXXo......
.....oooooooooo......
"""
LEGS_E = [
    # 1 contact: near leg forward (heel down, toe up), far leg back on its toe
    """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
.....oGHoNMMMMHo.....
.....oGHooNMMMHo.....
....oGHHo.oNMMHo.....
....oGHHo..oNMMHo....
...oGHHo...oNMHHo....
...oGHHo....oNMHo....
...oHGo.....oNMHo....
...oXWo.....oZYXo....
..oXXXWo....oZYYXo...
...oXXXWo...oZYYXXo..
....oWXXWo..oZzYYXo..
.....ooooo..oooooo...
""",
    # 2 down: near leg planted, knee giving; far leg lifting behind, toe down
    """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
.....oGHoNMMMMHo.....
.....oGHooNMMMHo.....
....oGHHo.oNMMHo.....
....oGHHo.oNMMMHo....
...oGHHo...oNMHHo....
...oHGo...oNMHHo.....
..oXXWo...oNMHo......
...oXXWo..oZYXoo.....
....oWXWo.oZYYYXo....
.....oooo.oZYYYXXo...
..........oZzYYYXo...
..........oooooooo...
""",
    # 3 passing: near leg planted upright; far leg passing behind it, knee forward, foot lifted
    """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
......oNMMMMHHo......
......oNMMMMHHGo.....
......oNMMMHHoGo.....
......oNMMHHoHGo.....
......oNMMHHoGo......
......oNMHHo.........
......oNMHHooo.......
......oZYYXoWXo......
......oZYYYXXoo......
......oZYYYYXXo......
......oZzYYYXXXo.....
......oooooooooo.....
""",
    # 4 up: near leg behind, pushing off its toe; far leg reaching forward, foot lifted
    """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
......oNMMMMHHGo.....
......oNMMMHHoHGo....
.....oNMMMHHo.oHGo...
.....oNMMHHo..oHGo...
.....oNMMHo...oHGo...
....oNMHHo....oHGo...
....oMHHo.....oXWo...
....oZYXo.....oXXWo..
....oZYYXo....oXXXWo.
.....oZYYXo...oooooo.
......oZYYXo.........
.......ooooo.........
""",
    # 5 contact: far leg forward (heel down), near leg back on its toe (the near leg still drawn in front)
    """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
.....oNMMMHoHHGo.....
.....oNMMHoHHHGo.....
....oNMMHooHHHGo.....
....oNMHo..oHHHGo....
...oNMHo...oHHGGo....
...oNMHo....oHGGo....
...oMHo.....oHGGo....
...oZXo.....oXXWo....
..oZYYXo....oXXXWo...
...oZYYXo...oXXXXWo..
....oZzYXo..oXXXXWo..
.....ooooo..oooooo...
""",
    # 6 down: far leg planted; near leg lifting behind, toe down
    """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
.....oNMMMHoHHGo.....
.....oNMMHoHHHGo.....
....oNMMoooHHHGo.....
....oNMMo.oHHHHGo....
...oNMHo...oHHHGo....
...oNMo...oHHHGo.....
..oZYXo...oHHGo......
...oZYXo..oXXWo......
....oYYXo.oXXXXWo....
.....oooo.oXXXXXWo...
..........oXXXXXWo...
..........oooooooo...
""",
    # 7 passing: far leg planted upright; near leg passing in front of it, knee forward, foot lifted
    """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
......oNMMMMHHo......
......oNMMMMHHHo.....
......oGNMMMHHo......
......oGoNMMMHo......
......oGoNMMHHo......
......oGHoNMHo.......
......oGHoZYXo.......
......oGHoZYYXo......
......oXWXooooo......
......oXXXXWo........
......oXXXXXWo.......
......oooooooo.......
""",
    # 8 up: far leg behind, pushing off its toe; near leg reaching forward, foot lifted
    """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
......oNMMMMMHHo.....
.....oGHNMMMMHo......
.....oGHooNMMMHo.....
.....oGHo.oNMMHo.....
....oGHo...oNMHHo....
....oGHo....oNMHo....
....oHGo....oZYXo....
....oXWo....oZYYXo...
....oXXWo...oZzYYXo..
.....oXXWo..ooooooo..
......oXXWo..........
.......ooooo.........
""",
]
ARMS_E = [('back2', 'fwd2'), ('back1', 'fwd1'), ('mid', 'mid'), ('fwd1', 'back1'),
          ('fwd2', 'back2'), ('fwd1', 'back1'), ('mid', 'mid'), ('back1', 'fwd1')]   # (near, far)

# ---- legs facing N (from behind: the backs of the knees, the boots' heels): x0 17, y0 48 ----------------------------
LEGS_N_IDLE = """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoHHHHo..
..oNMMMoHHHGo..
..oNMMHoMHHGo..
..oNMMHoHHHGo..
..oNHMHoHGHGo..
..oMMMHoHHHGo..
..oMMHHoHHGGo..
..oZYYXoXYXWo..
..oZYYXoXYXWo..
..oYYYXoXXXWo..
..oXYYXoXXWWo..
..ooooooooooo..
"""

# ---- facing W: drawn for W, lit from the same top-left light (the face toward the light), never a flipped E --------
# near arm over the torso: x0 22, y0 38
ARM_WN = """
QUTRQ
QUTRQ
QUTRQ
QUTRQ
QUTRQ
QTRRQ
oUTRo
o43o.
o43o.
o43o.
o43o.
o32o.
.oo..
"""
# legs: x0 14, y0 48; the boot's toe points left
LEGS_W_IDLE = """
....oNMMMMMHHHo......
.....oNMMMMMHHo......
......oNMMMMHHo......
......oNMMMMHHo......
.......oNMMMHHo......
.......oNMMMHHo......
........oNMMHHGo.....
........oNMMHHGo.....
........oMMMHHGo.....
........oZYYYXWo.....
.......oZYYYYXWo.....
......oZYYYYYXWo.....
......oZzYYYYXXo.....
......oooooooooo.....
"""
