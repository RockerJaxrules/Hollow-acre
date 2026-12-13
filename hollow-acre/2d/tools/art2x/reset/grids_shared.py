"""Parts both bodies share (the same letters render in each body's own ramps, as the game's recolourable slots do):
arms in their swing poses and the legs of every walk frame. Every pixel typed by hand.
Legs facing S: x0 17, y0 48 (hips) - soles on y61 (y62 for a foot stepping toward the camera)."""

# ---- arms facing S. Left = the screen-left arm (her right arm). y0 37 (the shoulder's top line). Round 2 (critic: the
# walk lives in the arms): swung from the shoulder; toward the camera the hand drops 2 px and comes 2 px in over the thigh,
# away from it the hand rises 3 px and goes 1 px out, a step darker (hands about 5 px apart between the extremes). The
# forearm and hand sit a step under the face (base and shadow); an elbow fold on the sleeve.
ARM_SL = {
    'mid': """
oooo
oUTQ
oUTQ
oTTQ
oTRQ
oRTo
oUUo
oQRo
o32o
o32o
o32o
o32o
o21o
.oo.
""",
    'fwd1': """
oooo..
oUTQ..
oUTQ..
oTTQ..
oTRQ..
oRTo..
.oUUo.
.oQRo.
.o332o
..o32o
..o32o
..o32o
..o32o
..o21o
...oo.
""",
    'fwd2': """
oooo..
oUTQ..
oUTQ..
oTTQ..
oTRQ..
oRTo..
.oUUo.
.oQRo.
.o332o
..o32o
..o32o
..o32o
..o32o
..o32o
..o21o
...oo.
""",
    'back1': """
oooo
oUTQ
oUTQ
oTTQ
oTRQ
oRTo
oTRo
oTTo
o32o
o32o
o21o
.oo.
""",
    'back2': """
oooo
oUTQ
oUTQ
oTTQ
oTRQ
oRTo
oTRo
oRRo
o21o
o11o
.oo.
""",
}
ARM_SL_DX = {}
ARM_SR = {
    'mid': """
oooo
QRRo
QRQo
QRQo
QRQo
oQRo
oTTo
oQQo
o21o
o21o
o21o
o21o
o21o
.oo.
""",
    'fwd1': """
..oooo
..QRRo
..QRQo
..QRQo
..QRQo
..oQRo
.oTTo.
.oQQo.
o221o.
o21o..
o21o..
o21o..
o21o..
o11o..
.oo...
""",
    'fwd2': """
..oooo
..QRRo
..QRQo
..QRQo
..QRQo
..oQRo
.oTTo.
.oQQo.
o221o.
o21o..
o21o..
o21o..
o21o..
o21o..
o11o..
.oo...
""",
    'back1': """
oooo
QRRo
QRQo
QRQo
QRQo
oQRo
oRQo
oRRo
o21o
o21o
o11o
.oo.
""",
    'back2': """
oooo
QRRo
QRQo
QRQo
QRQo
oQRo
oRQo
oRRo
o11o
o11o
.oo.
""",
}
ARM_SR_DX = {'fwd1': -2, 'fwd2': -2}

# ---- legs facing S: x0 17, y0 48. L' = the screen-left leg (her right leg) ----------------------------------------------
LEGS_S_IDLE = """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoMHHHo..
..oNMMMoMHHGo..
..oNMMHoMHHGo..
..oNNMHoMHHGo..
..oNMMHoMHGGo..
..oMMMHoMHHGo..
..oMMHHoMHGGo..
..oZYYXoXYXWo..
..oZYYXoXYXWo..
.oYZYYXoXYXXWo.
.oZZYYXoXYXXWo.
.ooooooooooooo.
"""

# walk S, today's 8 frames (sheet columns 1-8): contact, down, passing, up, then the other leg.
# a foot stepping toward the camera lands a row lower (y62) and a boot taller; a foot pushing off lifts and shortens.
LEGS_S = [
    # 1 contact: L' forward (sole y62), R' back, its boot tucked up behind (sole y58)
    """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoMHHHo..
..oNMMMoMHHGo..
..oNMMHoMHHGo..
..oNNMHoMHGGo..
..oNMMHoXYXWo..
..oNMMHoXYXWo..
..oMMHHoYXXWo..
..oZYYXoXXWWo..
..oZYYXoooooo..
.oYZYYXo.......
.oZYYYXo.......
.oZZYYXo.......
.ooooooo.......
""",
    # 2 down: L' planted, R' lifting (sole y59)
    """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoMHHHo..
..oNMMMoMHHGo..
..oNNMHoMHHGo..
..oNMMHoMHGGo..
..oNMMHoGHGGo..
..oMMMHoXYXWo..
..oMMHHoXYXWo..
..oZYYXoYXXWo..
..oZYYXoXXXWo..
.oYZYYXoooooo..
.oZZYYXo.......
.ooooooo.......
""",
    # 3 passing: L' planted, R' passing, its knee forward (a lit cap)
    """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoMHHHo..
..oNMMMoMMHGo..
..oNMMHoMNHGo..
..oNNMHoMHHGo..
..oNMMHoGHGGo..
..oMMMHoXYXWo..
..oMMHHoXYXWo..
..oZYYXoYXXWo..
..oZYYXoXXXWo..
.oYZYYXoooooo..
.oZZYYXo.......
.ooooooo.......
""",
    # 4 up: L' pushing, R' reaching forward (sole y60)
    """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoMHHHo..
..oNMMMoMHHGo..
..oNMMHoMHHGo..
..oNNMHoMHHGo..
..oNMMHoMHGGo..
..oMMMHoMHHGo..
..oMMHHoXYXWo..
..oZYYXoXYXWo..
..oZYYXoYXXWo..
.oYZYYXoXXXXWo.
.oZZYYXooooooo.
.ooooooo.......
""",
    # 5 contact: R' forward (sole y62), L' back, its boot tucked up behind (sole y58)
    """
.oNMMMMHHHHHGo.
.oNMMMMoMHHHGo.
..oNMMMoMHHHo..
..oNMMMoMHHGo..
..oNMMHoMHHGo..
..oNMHHoMHGGo..
..oZYXXoMHHGo..
..oZYYXoMHGGo..
..oYYXXoMHGGo..
..oZYXXoXYXWo..
..ooooooXYXWo..
.......oXYXXWo.
.......oYYXXWo.
.......oYYXXWo.
.......ooooooo.
""",
    # 6 down: R' planted, L' lifting (sole y59)
    """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoMHHHo..
..oNMMMoMHHGo..
..oNMMHoMHHGo..
..oNMHHoMHGGo..
..oMMHHoMHHGo..
..oZYXXoMHGGo..
..oZYYXoMHGGo..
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
..oNMMMoMHHHo..
..oNMNMoMHHGo..
..oNNNHoMHHGo..
..oNMHHoMHGGo..
..oMMHHoMHHGo..
..oZYXXoMHGGo..
..oZYYXoMHGGo..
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
..oNMMMoMHHHo..
..oNMMMoMHHGo..
..oNMMHoMHHGo..
..oNNMHoMHGGo..
..oNMMHoMHHGo..
..oMMMHoMHGGo..
..oZYYXoMHGGo..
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

# ---- arms facing E. Near arm (over the torso), y0 38, at x0 ARM_EN_X. Round 2: swung from the shoulder, the hand 6-7 px
# ahead of and behind its hanging place at the extremes (forward: the elbow bending, the forearm reaching; back: straight).
# Far arm: the same hand-typed poses in the far side's darker steps (FAR), behind the torso, showing past it at the ends.
ARM_EN = {
    'mid': """
QUUTQ
QUTTQ
QUTRQ
QTTRQ
QRTRQ
QUUTQ
oQRRo
.o32o
.o32o
.o32o
.o32o
.o21o
..oo.
""",
    'fwd1': """
QUUTQ...
QUTTQ...
QUTRQ...
.QTTRQ..
.QRTRQ..
.oUUTo..
..o32o..
..o332o.
...o32o.
...o32o.
...o21o.
....oo..
""",
    'fwd2': """
QUUTQ......
QUTTQ......
.QUTRQ.....
.QTTRQ.....
..QRTRQ....
..oQUUTo...
....o332o..
.....o332o.
......o332o
.......o21o
........oo.
""",
    'back1': """
....QUUTQ
....QUTTQ
...QUTRQ.
...QTTRQ.
..QRTRQ..
..oUUTo..
.o32o....
.o32o....
o32o.....
o32o.....
o21o.....
.oo......
""",
    'back2': """
.......QUUTQ
......QUUTQ.
......QUTRQ.
.....QUTRQ..
....QUUTQ...
....oQRRo...
...o32o.....
..o32o......
.o32o.......
.o21o.......
..oo........
""",
}
ARM_EN_X = {'mid': 22, 'fwd1': 22, 'fwd2': 22, 'back1': 18, 'back2': 15}
FAR = str.maketrans({'U': 'R', 'T': 'R', 'R': 'Q', '3': '2', '2': '1'})
ARM_EF = {k: v.translate(FAR) for k, v in ARM_EN.items()}
ARM_EF_X = dict(ARM_EN_X)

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
.....oXZZYYYXXo......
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
....oWXXWo..oZZYYXo..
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
..........oZZYYYXo...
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
......oZZYYYXXXo.....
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
....oZZYXo..oXXXXWo..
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
....oXXWo...oZZYYXo..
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
..oNMMMoMHHHo..
..oNMMMoMHHGo..
..oNMMHoMHHGo..
..oNMMHoMHHGo..
..oNHMHoMGHGo..
..oMMMHoMHHGo..
..oMMHHoMHGGo..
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
QTTRQ
QRTRQ
QUUTQ
oQRRo
o32o.
o32o.
o32o.
o32o.
o21o.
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
......oZZYYYYXXo.....
......oooooooooo.....
"""
# round 2: the upper body (shoulders, arms, head) sways 1 px over the planted leg on the down and passing frames, against
# the hips, which stay with the legs (L' planted on frames 2-3: toward screen-left; R' on 6-7: toward screen-right)
SWAY_S = [0, -1, -1, 0, 0, 1, 1, 0]
