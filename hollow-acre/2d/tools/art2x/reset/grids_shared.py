"""Parts both bodies share (the same letters render in each body's own ramps, as the game's recolourable slots do):
arms in their swing poses and the legs of every walk frame. Every pixel typed by hand.
Legs facing S: x0 17, y0 48 (hips) - soles on y61 (y62 for a foot stepping toward the camera)."""

# ---- arms facing S. Left = the screen-left arm (her right arm). y0 37 (the shoulder's top line). Round 2 (critic: the
# walk lives in the arms): swung from the shoulder; toward the camera the hand drops and comes in over the thigh, away
# from it the hand rises and the sleeve turns a step darker. Round 7 (critic: straight tube arms): a rounded shoulder cap
# a px wider than the sleeve below, the sleeve tapering to a rolled cuff at the elbow (a lit roll over its dark
# underside), the forearm kinking in a px below the elbow, a 3 px hand. 7 columns: on the screen-left arm the inner
# outline is column 4 (on the torso's edge), on the screen-right arm column 2.
ARM_SL = {
    'mid': """
.ooo...
oUUTo..
oUTTo..
oUTRo..
oTTRo..
.oTRo..
.oUUo..
.oQRo..
.o33o..
.o32o..
..o32o.
..o32o.
.o332o.
..o21o.
...oo..
""",
    'fwd1': """
.ooo...
oUUTo..
oUTTo..
oUTRo..
oTTRo..
.oTRo..
.oUUo..
.oQRo..
..o33o.
..o32o.
..o32o.
...o32o
...o32o
..o332o
...o21o
....oo.
""",
    'fwd2': """
.ooo...
oUUTo..
oUTTo..
oUTRo..
oTTRo..
.oTRo..
.oUUo..
..oQRo.
..o33o.
..o32o.
...o32o
...o32o
...o32o
..o332o
...o32o
...o21o
....oo.
""",
    'back1': """
.ooo...
oUUTo..
oUTTo..
oTTRo..
oTRRo..
oRRQo..
.oTRo..
.oQQo..
.o32o..
.o32o..
.o21o..
..oo...
""",
    'back2': """
.ooo...
oUUTo..
oUTRo..
oTRRo..
oRRQo..
.oRQo..
.oRRo..
.oQQo..
.o21o..
.o11o..
..oo...
""",
}
ARM_SL_DX = {}
ARM_SR = {
    'mid': """
...ooo.
..oRRQo
..oTRQo
..oRRQo
..oRQQo
..oRQo.
..oTTo.
..oQQo.
..o21o.
..o21o.
.o21o..
.o21o..
.o221o.
.o11o..
..oo...
""",
    'fwd1': """
...ooo.
..oRRQo
..oTRQo
..oRRQo
..oRQQo
..oRQo.
..oTTo.
..oQQo.
.o21o..
.o21o..
.o21o..
o21o...
o21o...
o221o..
o11o...
.oo....
""",
    'fwd2': """
...ooo.
..oRRQo
..oTRQo
..oRRQo
..oRQQo
..oRQo.
..oTTo.
.oQQo..
.o21o..
.o21o..
o21o...
o21o...
o21o...
o221o..
o21o...
o11o...
.oo....
""",
    'back1': """
...ooo.
..oRRQo
..oRRQo
..oRQQo
..oQQQo
..oRQQo
..oRRo.
..oQQo.
..o21o.
..o21o.
..o11o.
...oo..
""",
    'back2': """
...ooo.
..oRRQo
..oRQQo
..oQQQo
..oRQQo
..oRQo.
..oRQo.
..oQQo.
..o11o.
..o11o.
...oo..
""",
}
ARM_SR_DX = {}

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
..oNMMHoMHGGo..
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
..oNMMHoMHHGo..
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
..oNMMMoMHHGo..
..oNMMHoMHHGo..
..oNMMHoMHHGo..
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
..oNMMHoMHHGo..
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
    # 8 up: R' pushing, L' reaching forward (sole y60)
    """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
..oNMMMoMHHHo..
..oNMMMoMHHGo..
..oNMMHoMHHGo..
..oNMMHoMHGGo..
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

# round 5 (critic: light flecks on his jeans read as speckle): the lit edge runs unbroken down each leg; no knee-cap
# or thigh flecks in the light step
# body bob per walk frame (contact 0, down +1, passing 0, up -1) and the arm poses (opposite the legs)
BOB = [0, 1, 0, -1, 0, 1, 0, -1]
ARMS_S = [('back2', 'fwd2'), ('back1', 'fwd1'), ('mid', 'mid'), ('fwd1', 'back1'),
          ('fwd2', 'back2'), ('fwd1', 'back1'), ('mid', 'mid'), ('back1', 'fwd1')]

# ---- arms facing E. Near arm (over the torso), y0 38, at x0 ARM_EN_X. Round 2: swung from the shoulder, the hand 6-7 px
# ahead of and behind its hanging place at the extremes. Round 7 (critic: tube arms): a rounded cap, the sleeve tapering
# to the rolled cuff at the elbow, the forearm bending forward from the elbow (a little at rest, most at the forward
# extreme), a 3 px hand. Far arm: the same hand-typed poses in the far side's darker steps (FAR), behind the torso.
ARM_EN = {
    'mid': """
.QUTQ.
QUUTRQ
QUTTRQ
QUTRRQ
.QTRQ.
.QUUQ.
.oQRo.
.o33o.
..o32o
..o32o
..o32o
.o332o
..o21o
...oo.
""",
    'fwd1': """
.QUTQ...
QUUTRQ..
QUTTRQ..
.QUTRQ..
.QTTRQ..
..QUUQ..
..oQRRo.
...o332o
....o32o
....o32o
...o332o
....o21o
.....oo.
""",
    'fwd2': """
.QUTQ........
QUUTRQ.......
.QUTRQ.......
.QUTTRQ......
..QTTRQ......
..QUUUQ......
...oQRRooo...
....oo3332oo.
......oo3322o
........oo21o
..........oo.
""",
    'back1': """
....QUTQ.
...QUUTRQ
...QUTTRQ
...QUTRQ.
..QUTRQ..
..QUUQ...
.oQRo....
.o33o....
o32o.....
o32o.....
o21o.....
.oo......
""",
    'back2': """
.......QUTQ.
......QUUTRQ
......QUTRQ.
.....QUTRQ..
....QUTRQ...
...QUUQ.....
..oQRo......
.o33o.......
o32o........
o21o........
.oo.........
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
    # 3 passing: near leg planted upright; round 7 (critic: the free foot hid behind the planted leg, the legs one
    # column, standing): the far knee bends and its foot trails 3 px behind the planted heel, lifted 2 rows, toe down
    """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
......oNMMMMHHo......
......oNMMMMHHo......
.....ooNMMMHHo.......
....oGoNMMHHo........
...oHGooNMHHo........
..oHGo.oNMHHo........
..oHGo.oNMHHo........
.oXWo..oZYYXoo.......
oXXWo..oZYYYXXo......
.ooo...oZYYYYXXo.....
.......oZZYYYXXXo....
.......ooooooooooo...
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
    # 7 passing: far leg planted upright; round 7: the near knee bends and its shin crosses in front of the far leg,
    # the near foot trailing 3 px behind the planted heel, lifted 2 rows, toe down
    """
......oNMMMMMHHHo....
......oNMMMMMHHo.....
......oNMMMMHHo......
......oNMMMMHHo......
......oNMMMHHo.......
.....oNMMHHoGo.......
....oNMMHHoHGo.......
...oNMHHoooHGo.......
..oNMHoo.oHHGo.......
.oZYXo...oHGGo.......
oZYYXo...oXXWo.......
.oooo....oXXXXWo.....
.........oXXXXXWo....
.........oooooooo....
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
..oNMMHoMHHGo..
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
.QUTQ.
QUUTRQ
QUTTRQ
QUTRRQ
.QTRQ.
.QUUQ.
.oQRo.
.o33o.
o33o..
o32o..
o32o..
o332o.
.o21o.
..oo..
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

# ---- round 5, the relaxed idle (critic: the figures stand to attention with straight arms; Sun Haven's are 36-40 px wide).
# Four arm poses, each its own drawing (nothing mirrored by code): a hand on the hip with the elbow well out (the elbow
# 4 px past the shoulder, a sliver of background between the forearm and the waist), and an easy hang (the rolled
# sleeve and forearm 1 px out, the hand 2 px clear of the hip). Lit side (screen-left) in the top's light steps, the
# shaded side in its shadow steps. Each part's grid is placed by the body's IDLE_ARMS (x0 = its own column 0).
ARM_SL_AKIMBO = """
.....ooo..
....oUUTo.
...oUUTTo.
...oUTTRo.
..oUTTRo..
..oUTRQo..
.oTTRQo...
.oUUUo....
.oQRRooo..
..o33322o.
...oo3322o
.....oo21o
.......oo.
"""
ARM_SR_AKIMBO = """
..ooo.....
.oRRQo....
.oTRQQo...
.oRRQQo...
..oRRQQo..
..oRRQQo..
...oRQQTo.
....oTTTo.
...ooRQQo.
.o12222o..
o1222oo...
o11oo.....
.oo.......
"""
ARM_SL_EASY = """
..ooo..
.oUUTo.
.oUTTo.
.oUTRo.
.oTTRo.
..oTRo.
.oUUo..
.oQRo..
.o33o..
.o32o..
o32o...
o32o...
o332o..
.o21o..
..oo...
"""
ARM_SR_EASY = """
..ooo..
.oRRQo.
.oTRQo.
.oRRQo.
.oRQQo.
.oRQo..
..oTTo.
..oQQo.
..o21o.
..o21o.
...o21o
...o21o
..o221o
...o11o
....oo.
"""
# weight on the screen-left leg (straight, the foot planted wide); the other leg easy: the thigh angled in, the knee
# against the planted knee, a sliver of background between the shins, the boot turned out with its heel lifted a row.
# The lit edge runs unbroken down the planted leg (no flecks).
LEGS_S_EASY = """
.oNMMMMHHHHHGo.
.oNMMMMoHHHHGo.
.oNMMMoMHHHGo..
.oNMMMoMHHGo...
.oNMMHoMHHGo...
.oNMMHoMHHGo...
.oNMMHooMHHGo..
.oMMMHo.oMHHGo.
.oMMHHo.oMHGGo.
.oZYYXo.oXYXWo.
.oZYYXo.oXYXXWo
oYZYYXo.oXYXXWo
oZZYYXo..ooooo.
oooooooo.......
"""
