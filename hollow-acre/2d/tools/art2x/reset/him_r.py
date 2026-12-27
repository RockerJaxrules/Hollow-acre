#!/usr/bin/env python3
"""him_r.py: the male player's RUN, typed (OWNER_QUEUE decision 107; standing him_f.py, walk him_w.py, tool him.py).

Eight frames on her run's rig and timing (sample.py RUN_BOB, RUN_LEAN_E, RUN_ARMS_S, RUN_ARMS_N): contact, down (the
lowest), push, flight (the highest, both feet off the ground), twice; at most a pixel up or down between two frames.
Everything goes up and down together, the legs with the rest.
HIS LEGS are hers as his walk's are: facing S and N each leg a pixel thicker under his own two hip rows, side on as slim
as hers under his own hips, the far leg a tone darker. One grid a frame, trousers and boots together.
HIS ARMS are his own, 3 px wide, the tee's sleeve to the middle of the upper arm (OWNER_QUEUE decision 168): they swing from the
shoulder, the elbow bent about a right angle, each against the leg of its own side, furthest where the feet are furthest apart
(frames 8, 1 and 4, 5), changing over in the frames between; shoulder, elbow and fist are one piece in every frame and one length:
  side on: swung forward the fist comes up before the chest, the forearm out from under it; swung back the elbow stands out behind
  the back and the fist is at the hip. The far arm lies a pixel or two nearer the front and a tone darker.
  facing S and N, seen shortened: forward the fist rises before the ribs, a little inward (from behind it goes before him: the elbow
  is what is seen); back the elbow stands out and the fist sinks beside the hip.
Side on he leans: the shoulders 2 px, the waist 1, the hips 0, the head 3.
"""
BOB = [0, 1, 0, -1, 0, 1, 0, -1]
LEAN = [(0, 3, 2), (3, 7, 1), (7, None, 0)]      # rows of the body and the tee, px forward
HEAD_LEAN = 3
PX = {'S': 3, 'N': 3, 'E': 4, 'W': 4}            # the ground a frame covers (feet_track.py's numbers for her run)

# ==================================================================================================================
# LEGS
LEGS_RUN_S_AT = (12, 46)
LEGS_RUN_S = [
    # frame 1
    """
.....oHHHHHHHHHHGGGo.....
.....oNMMMMMMHHHHHGo.....
.....oNMMMMMMMMMMMHo.....
.....oNMMMMMoMMMMMHo.....
......oNMMMMoMMMMHo......
......oNMMMMoMMMMHo......
......oNMMMHoMMMMHo......
......oNMMMHoMMHHHo......
......oNMMMHoMHHHHo......
......oNMMMHoMMHHHooo....
......oNNMMHooooZZZZXo...
.....oNNNNMHo..oYYYYXo...
.....oMMMMMHo..ooooooo...
......oZZZZXo............
......oYYYYXo............
.....oYZYYYXo............
.....oYYYYYXo............
.....oooooooo............
""",
    # frame 2
    """
.....oHHHHHHHHHHGGGo.....
.....oNMMMMMMHHHHHGo.....
.....oNMMMMMMMMMMMHo.....
.....oNMMMMMoMMMMMHo.....
......oNMMMMoMMMMHo......
.....oNNMMMHoMMMMHo......
.....oMMMMMHoMMMMHo......
......oNNMMHoMMMMHo......
......oMMMMHoZZZZXo......
......oZZZZXoYYYYXo......
......oYYYYXooooooo......
.....oYZYYYXo............
.....oYYYYYXo............
.....oooooooo............
""",
    # frame 3
    """
.....oHHHHHHHHHHGGGo.....
.....oNMMMMMMHHHHHGo.....
.....oNMMMMMMMMMMMHo.....
.....oNMMMMMoMMMMMHo.....
......oNMMMMoNMMMHo......
......oMMMMHoNMMMMHo.....
......oMMMMHoNNMMMHo.....
......oMMMMHoNMMMMHo.....
......oMMHHHoNNMMMHo.....
......oZZZZXoNMMMMHo.....
......oYYYYXoZZZZXo......
......oooooooYYYYXo......
............oYZYYXo......
............ooooooo......
""",
    # frame 4
    """
.....oHHHHHHHHHHGGGo.....
.....oNMMMMMMHHHHHGo.....
.....oNMMMMMMMMMMMHo.....
.....oNMMMMMoMMMMMHo.....
......oMMMMHoNMMMMo......
......oMMMMHoNMMMMo......
......oMMHHHoNMMMHo......
......oZZZZXoNMMMHo......
......oYYYYXoNMMMHo......
......oYYYYXoNNMMHo......
......oooooooZZZZXo......
............oYYYYXo......
.............oYYYXo......
.............oYYYXo......
.............oooooo......
""",
    # frame 5
    """
.....oHHHHHHHHHHGGGo.....
.....oNMMMMMMHHHHHGo.....
.....oNMMMMMMMMMMMHo.....
.....oNMMMMMoMMMMMHo.....
......oMMMMHoNMMMMo......
......oMMMMHoNMMMMo......
......oMMMMHoNMMMHo......
....oooMMHHHoNMMMHo......
...oZZZZXooooNMMMHo......
...oYYYYXo..oNMMMHo......
...ooooooo..oNNMMHo......
............oNNNNMHo.....
............oMMMMMHo.....
............oZZZZXo......
............oYYYYXo......
............oYZYYYXo.....
............oYYYYYXo.....
............oooooooo.....
""",
    # frame 6
    """
.....oHHHHHHHHHHGGGo.....
.....oNMMMMMMHHHHHGo.....
.....oNMMMMMMMMMMMHo.....
.....oNMMMMMoMMMMMHo.....
......oMMMMHoNMMMMo......
......oMMMMHoNNMMMHo.....
......oMMMMHoMMMMMHo.....
......oMMHHHoNNMMHo......
......oZZZZXoMMMMHo......
......oYYYYXoZZZZXo......
......oooooooYYYYXo......
............oYZYYYXo.....
............oYYYYYXo.....
............oooooooo.....
""",
    # frame 7
    """
.....oHHHHHHHHHHGGGo.....
.....oNMMMMMMHHHHHGo.....
.....oNMMMMMMMMMMMHo.....
.....oNMMMMMoMMMMMHo.....
......oNMMMMoMMMMHo......
.....oNMMMMHoMMMMHo......
.....oNNMMMHoMMMMHo......
.....oNMMMMHoMMHHHo......
.....oNNMMMHoMMHHHo......
.....oNMMMMHoZZZZXo......
......oZZZZXoYYYYXo......
......oYYYYXooooooo......
......oYZYYXo............
......ooooooo............
""",
    # frame 8
    """
.....oHHHHHHHHHHGGGo.....
.....oNMMMMMMHHHHHGo.....
.....oNMMMMMMMMMMMHo.....
.....oNMMMMMoMMMMMHo.....
......oNMMMMoMMMMHo......
......oNMMMMoMMMMHo......
......oNMMMHoZZZZXo......
......oNMMMHoYYYYXo......
......oNMMMHoYYYYXo......
......oNNMMHoYYYYXo......
......oZZZZXooooooo......
......oYYYYXo............
.......oYYYXo............
.......oYYYXo............
.......oooooo............
""",
]

LEGS_RUN_N_AT = (16, 46)
LEGS_RUN_N = [
    # frame 1
    """
.oHHHHHHHHHHGGGo.
.oNMMMMMMHHHHHGo.
.oNMMMMMoMMMMMHo.
.oNMMMMMoNMMMMHo.
..oNMMMMoNMMMHo..
..oMMMMHoNMMMHo..
.oZZYYXooMHHHHo..
.oXYYYXooNMMMHo..
.oYYYYo.oZZYYXo..
.oYYYYo.oYYYYXo..
..oooo..oYYXXXo..
........ooooooo..
""",
    # frame 2
    """
.oHHHHHHHHHHGGGo.
.oNMMMMMMHHHHHGo.
.oNMMMMMoMMMMMHo.
.oNMMMMMoNMMMMHo.
.oMMMMHooNMMMHo..
oZZYYXo.oNMMMHo..
oXYYYXo.oNMMMHo..
.oYYYYo.oMHHHHo..
.oYYYYo.oNMMMHo..
..oooo..oNMMMHo..
........oZZYYXo..
........oYYYYXo..
........oYYXXXo..
........ooooooo..
""",
    # frame 3
    """
.oHHHHHHHHHHGGGo.
.oNMMMMMMHHHHHGo.
.oNMMMMMoMMMMMHo.
.oNMMMMMoNMMMMHo.
..oMHHHHoNMMMHo..
..oNMMMHoNMMMHo..
..oNMMMHoNMMMHo..
..oNMMMHoNMMMHo..
..oZZYYXoMHHHHo..
..oYYYYXooNMMMHo.
..oYYXXXooNMMMHo.
..ooooooooNMMMHo.
.........oZZYYXo.
.........oYYYYXYo
.........oYYXXXXo
.........oYYYYXXo
.........oYYYYXXo
.........oooooooo
""",
    # frame 4
    """
.oHHHHHHHHHHGGGo.
.oNMMMMMMHHHHHGo.
.oNMMMMMoMMMMMHo.
.oNMMMMMoNMMMMHo.
..oNMMMMoNMMMHo..
..oNMMMHoNMMMHo..
..oMHHHHoMMMMHo..
..oNMMMHoMMMMHo..
..oNMMMHooZZYYXo.
..oNMMMHooXYYYXo.
..oZZYYXo.oYYYYo.
..oYYYYXo.oYYYYo.
..oYYXXXo..oooo..
..ooooooo........
""",
    # frame 5
    """
.oHHHHHHHHHHGGGo.
.oNMMMMMMHHHHHGo.
.oNMMMMMoMMMMMHo.
.oNMMMMMoMMMMMHo.
..oNMMMMoNMMMHo..
..oNMMMHoNMMMHo..
..oMHHHHooZZYYXo.
..oNMMMHooXYYYXo.
..oZZYYXo.oYYYYo.
..oYYYYXo.oYYYYo.
..oYYXXXo..oooo..
..ooooooo........
""",
    # frame 6
    """
.oHHHHHHHHHHGGGo.
.oNMMMMMMHHHHHGo.
.oNMMMMMoMMMMMHo.
.oNMMMMMoMMMMMHo.
..oNMMMMooMMMMHo.
..oNMMMHo.oZZYYXo
..oNMMMHo.oXYYYXo
..oMHHHHo.oYYYYo.
.oNMMMMHo.oYYYYo.
.oNMMMMHo..oooo..
..oZZYYXo........
..oYYYYXo........
..oYYXXXo........
..ooooooo........
""",
    # frame 7
    """
.oHHHHHHHHHHGGGo.
.oNMMMMMMHHHHHGo.
.oNMMMMMoMMMMMHo.
.oNMMMMMoMMMMMHo.
..oNMMMMoMHHHHo..
..oNMMMHoNMMMHo..
..oNMMMHoNMMMHo..
..oNMMMHoNMMMHo..
..oMHHHHoZZYYXo..
.oNMMMHooYYYYXo..
.oNMMMHooYYXXXo..
.oNMMMHoooooooo..
.oZZYYXo.........
oZYYYYXo.........
oYYYYXXo.........
oYYYYYXo.........
oYYYYYXo.........
oooooooo.........
""",
    # frame 8
    """
.oHHHHHHHHHHGGGo.
.oNMMMMMMHHHHHGo.
.oNMMMMMoMMMMMHo.
.oNMMMMMoMMMMMHo.
..oNMMMMoNMMMHo..
..oNMMMHoNMMMHo..
..oMMMMHoMHHHHo..
..oMMMMHoNMMMHo..
.oZZYYXooNMMMHo..
.oXYYYXooNMMMHo..
.oYYYYo.oZZYYXo..
.oYYYYo.oYYYYXo..
..oooo..oYYXXXo..
........ooooooo..
""",
]

LEGS_RUN_E_AT = (12, 46)
LEGS_RUN_E = [
    # frame 1
    """
........oHHHHHHGGGo.......
........oNMMMMHHHGo.......
........oNNMMMMHHHo.......
........ooNMMMMMMHo.......
.......oHHoNMMMMHo........
.......oHHHoNMMMHo........
...ooo.oHHHHoNMMMHo.......
..oXXWooHHHHGoNMMHo.......
..oXXXWHHHHHGooMMMHo......
...oXXHHHHHGo.oNMMHo......
...oXWoHHHGo..oNMMHo......
....oo.oooo....oZZXo......
...............oYYYXo.....
...............oYYYZXo....
...............oYYYYXo....
...............ooooooo....
""",
    # frame 2
    """
........oHHHHHHGGGo.......
........oNMMMMHHHGo.......
........oNNMMMMHHHo.......
........ooNMMMMMMHo.......
........oHoNMMMMHo........
.....ooo.oHoNMMMMHo.......
....oXXWoHHHoMMMMMHo......
....oXXXWHHHoNMMMHo.......
.....oXXHHHHoNMMHo........
.....oXWooooNMMHo.........
......oo...oZZXo..........
...........oYYYXo.........
...........oYYYZXo........
...........oYYYYXo........
...........ooooooo........
""",
    # frame 3
    """
........oHHHHHHGGGo.......
........oNMMMMHHHGo.......
........oNNMMMMHHHooo.....
........oNMMMMMHoHGGo.....
.......oNMMMMHoHHHHGGo....
.......oNMMMMHoHHHHHHGo...
......oNMMMHoooHHHHHHGo...
......oNMMMHo.oooHHHHGo...
......oNMMHo.....oHHHGo...
......oNMMHo....oHHHGo....
......oZZZXo....oXXWo.....
.....oYYYXo.....oXXXWo....
.....oYYYYXo....oXXXXWo...
......oYYYYXo...ooooooo...
.......ooYYXXo............
.........oooo.............
""",
    # frame 4
    """
........oHHHHHHGGGo.......
........oNMMMMHHHGo.......
........oNNMMMMHHHo.......
..ooo...oNMMMMMMHoo.......
.oZZXo.oNMMMMHoHHGo.......
.oYYYXooNMMMMHoHHGo.......
..oYYNNNMMMHooHHHHGo......
..oZXoMMMMHo..oHHHGo......
...oo.oooooo...oHHHGo.....
................oXXWo.....
................oXXXWo....
................oXXXXWo...
................oXXXXWo...
................ooooooo...
""",
    # frame 5
    """
........oHHHHHHGGGo.......
........oNMMMMHHHGo.......
........oNNMMMMHHHo.......
........oNMMMMMMHoo.......
.......oNMMMMMHoGo........
.......oNMMMMHoHGo........
...ooo.oNMMMMHoHHGo.......
..oZZXooNMMMHoHHHGo.......
..oYYYXNNMMMHooHHHGo......
...oYYMMMMMHo.oHHHGo......
...oZXoMMMHo..oHHHGo......
....oo.oooo....oXXWo......
...............oXXXWo.....
...............oXXXXWo....
...............oXXXXWo....
...............ooooooo....
""",
    # frame 6
    """
........oHHHHHHGGGo.......
........oNMMMMHHHGo.......
........oNNMMMMHHHo.......
........oNMMMMMMHHo.......
........oNMMMMMHoo........
.....ooo.oNMMMMHoGo.......
....oZZXoNNMMMMHoHGo......
....oYYYXMMMMMMHoGo.......
.....oYYMMMMMMHoGo........
.....oZXoooooooGo.........
......oo...oXXWo..........
...........oXXXWo.........
...........oXXXXWo........
...........oXXXXWo........
...........ooooooo........
""",
    # frame 7
    """
........oHHHHHHGGGo.......
........oNMMMMHHHGo.......
........oNNMMMMHHHooo.....
........oHHHGoNMMMMHHo....
.......oHHHHoNMMMMMMHHo...
.......oHHHGoNMMMMMMMHo...
......oHHHGoooNMMMMMMHo...
......oHHHGo.oooNMMMMHo...
......oHHGo.....oNMMMHo...
......oHHGo....oNMMMHo....
......oXXXWo....oZYXo.....
.....oXXXWo.....oZYYXo....
.....oXXXXWo....oZYYYXo...
......oXXXXWo...ooooooo...
.......ooXXWWo............
.........oooo.............
""",
    # frame 8
    """
........oHHHHHHGGGo.......
........oNMMMMHHHGo.......
........oNNMMMMHHHo.......
..ooo...ooNMMMMMMHo.......
.oXXWo.oHHoNMMMMMHo.......
.oXXXWooHHHoNMMMMHo.......
..oXXHHHHHHGooNMMMHo......
..oXWoHHHHGo..oMMMHo......
...oo.oooooo...oNMMHo.....
................oZZXo.....
................oYYYXo....
................oYYYZXo...
................oYYYYXo...
................ooooooo...
""",
]

LEGS_RUN_W_AT = (12, 46)
LEGS_RUN_W = [
    # frame 1
    """
.......oHHHHHHGGGo........
.......oNMMMMHHHGo........
.......oNNMMMMHHHo........
.......oNMMMMMMHoo........
........oNMMMMHoHHo.......
........oNMMMHoHHHo.......
.......oNMMMHoHHHHo.ooo...
.......oNMMHoHHHHGooXXWo..
......oMMMHooHHHHHGXXXWo..
......oNMMHo.oHHHHHGXXo...
......oNMMHo..oHHHGoXWo...
......oZZXo....oooo.oo....
.....oYYYXo...............
....oYYYZXo...............
....oYYYYXo...............
....ooooooo...............
""",
    # frame 2
    """
.......oHHHHHHGGGo........
.......oNMMMMHHHGo........
.......oNNMMMMHHHo........
.......oNMMMMMMHoo........
........oNMMMMHoHo........
.......oNMMMMHoHo.ooo.....
......oMMMMMHoHHHoXXWo....
.......oNMMMHoHHHXXXWo....
........oNMMHoHHHHXXo.....
.........oNMMHooooXWo.....
..........oZZXo...oo......
.........oYYYXo...........
........oYYYZXo...........
........oYYYYXo...........
........ooooooo...........
""",
    # frame 3
    """
.......oHHHHHHGGGo........
.......oNMMMMHHHGo........
.....oooNNMMMMHHHo........
.....oHGGoNMMMMMHo........
....oHHHHGGoNMMMMHo.......
...oGHHHHHHoNMMMMHo.......
...oGHHHHHHoooNMMMHo......
...oGHHHHooo.oNMMMHo......
...oGHHHo.....oNMMHo......
....oGHHHo....oNMMHo......
.....oXXWo....oZZZXo......
....oXXXWo.....oYYYXo.....
...oXXXXWo....oYYYYXo.....
...ooooooo...oYYYYXo......
............oYYXXoo.......
.............oooo.........
""",
    # frame 4
    """
.......oHHHHHHGGGo........
.......oNMMMMHHHGo........
.......oNNMMMMHHHo........
.......ooNMMMMMMHo...ooo..
.......oHHGoNMMMMHo.oZZXo.
.......oHHGoNMMMMHooYYYXo.
......oHHHHGooNNNMMMHYYo..
......oHHHGo..oMMMMHoZXo..
.....oHHHGo...oooooo.oo...
.....oXXWo................
....oXXXWo................
...oXXXXWo................
...oXXXXWo................
...ooooooo................
""",
    # frame 5
    """
.......oHHHHHHGGGo........
.......oNMMMMHHHGo........
.......oNNMMMMHHHo........
.......ooNMMMMMMHo........
........oGoNMMMMMHo.......
........oHGoNMMMMHo.......
.......oHHGoNMMMMHo.ooo...
.......oHHHGoNMMMHooZZXo..
......oHHHGooNNMMMHYYYXo..
......oHHHGo.oMMMMMHYYo...
......oHHHGo..oMMMHoZXo...
......oXXWo....oooo.oo....
.....oXXXWo...............
....oXXXXWo...............
....oXXXXWo...............
....ooooooo...............
""",
    # frame 6
    """
.......oHHHHHHGGGo........
.......oNMMMMHHHGo........
.......oNNMMMMHHHo........
.......oNMMMMMMHHo........
........ooNMMMMMHo........
.......oGoNMMMMHo.ooo.....
......oHGoNNMMMMHoZZXo....
.......oGoMMMMMMHYYYXo....
........oGoMMMMMMHYYo.....
.........oGoooooooZXo.....
..........oXXWo...oo......
.........oXXXWo...........
........oXXXXWo...........
........oXXXXWo...........
........ooooooo...........
""",
    # frame 7
    """
.......oHHHHHHGGGo........
.......oNMMMMHHHGo........
.....oooNNMMMMHHHo........
....oNMMMMHHoHHHGo........
...oNMMMMMMHHoHHHHo.......
...oNMMMMMMMHoGHHHo.......
...oNMMMMMMHoooGHHHo......
...oNMMMMHooo.oGHHHo......
...oNMMMHo.....oGHHo......
....oNMMMHo....oGHHo......
.....oZYXo....oXXXWo......
....oZYYXo.....oXXXWo.....
...oZYYYXo....oXXXXWo.....
...ooooooo...oXXXXWo......
............oXXWWoo.......
.............oooo.........
""",
    # frame 8
    """
.......oHHHHHHGGGo........
.......oNMMMMHHHGo........
.......oNNMMMMHHHo........
.......oNMMMMMMHoo...ooo..
.......oNMMMMMHoHHo.oXXWo.
.......oNMMMMHoHHHooXXXWo.
......oNMMMHooHHHHHHGXXo..
......oMMMHo..oHHHHGoXWo..
.....oNMMHo...oooooo.oo...
.....oZZXo................
....oYYYXo................
...oYYYZXo................
...oYYYYXo................
...ooooooo................
""",
]

LEGS_RUN = {'S': LEGS_RUN_S, 'N': LEGS_RUN_N, 'E': LEGS_RUN_E, 'W': LEGS_RUN_W}
LEGS_RUN_AT = {'S': LEGS_RUN_S_AT, 'N': LEGS_RUN_N_AT, 'E': LEGS_RUN_E_AT, 'W': LEGS_RUN_W_AT}

# ==================================================================================================================
# ARMS: ARMS[facing][arm] = the eight frames' grids (x, y, rows), side on with the shoulders' lean in them, frame 1's height; near and far, or the
# screen's left (L) and right (R). From one shoulder, one upper arm (5.8) and one forearm (5.0 to the fist), limb.py's drawing, mended by hand
ARMS = {
    'E': {
        'near': [
            # frame 1
            (17, 38, """
......oooo.
...oooUUTTQ
.ooUUTTTTTQ
o44oTTTTRQ.
o333TRRQQ..
.o3333Q....
.o3333o....
..o3333o...
..o3332o...
...o211o...
....ooo....
"""),
            # frame 2
            (19, 38, """
.....ooo..
....QUUTQ.
...QUUTTQ.
..oUUTTRQ.
.oUTTTRQ..
o4oTTRQ...
o33333oo..
.o223333o.
..o223332o
...oo2221o
.....o21o.
......oo..
"""),
            # frame 3
            (24, 38, """
.ooo......
QUUTQ.....
QUTTQ.....
QUTTQ.....
QTTTQ.oo..
QTTTQo44o.
QTTT44433o
ooo333322o
o32222211o
.oooooooo.
"""),
            # frame 4
            (25, 38, """
.ooo........
QUUTQ.......
QTTTQ...oo..
QTTTTQ.o44o.
.QTTTQo4432o
.QTTTT43322o
..QTT43211o.
..ooo221oo..
...o21oo....
....oo......
"""),
            # frame 5
            (25, 38, """
.ooo........
QUUTQ.......
QTTTTQ..ooo.
.QTTTQoo443o
.QTTTT44332o
..QTTT43221o
..QTTo321oo.
...oo321o...
...o221o....
....ooo.....
"""),
            # frame 6
            (25, 38, """
.ooo.......
QUTTQ......
QTTTQ......
QTTTQ..oo..
QTTTQoo44o.
QTTTT44432o
QTTT433222o
.ooo32211o.
.o3221ooo..
..oooo.....
"""),
            # frame 7
            (22, 38, """
...ooo...
..QUTTQ..
.QUTTTQ..
.QUTTQ...
QUTTRQ...
QUTTQ....
ooTRoooo.
o3333343o
o2222332o
.ooo1221o
....oooo.
"""),
            # frame 8
            (18, 38, """
.....oooo.
....oUUTTQ
..ooUUTTTQ
.ooUTTTRQ.
o4oTTRRQ..
o3333RQ...
.o3333o...
.o23333o..
..o23322o.
...o2211o.
....o11o..
.....oo...
"""),
        ],
        'far': [
            # frame 1
            (27, 38, """
.ooo........
oRRRo...oo..
oRRRo..o33o.
oRRRRoo3322o
.oRRRoo3222o
.oRRRR32211o
..oRo2221oo.
..ooo221o...
...o21oo....
....oo......
"""),
            # frame 2
            (25, 38, """
..oo.......
.oRRo......
oRRQQo.....
oRRQQo.....
.oRRQo.ooo.
.oRRQoo332o
.oRRQ33222o
.ooo222221o
.o2222111o.
..ooooooo..
"""),
            # frame 3
            (19, 38, """
.....ooo.
....oRRRo
...oRRQQo
..oRRQQo.
.oRRQQo..
o3oQQQo..
o222232o.
o2222222o
.oo22222o
...oo211o
.....ooo.
"""),
            # frame 4
            (17, 38, """
.....oooo.
...ooRRRRo
.ooRRRRRQo
o3oRRQQQQo
o2ooQQQoo.
o222223o..
.o222222o.
..o22222o.
...o2221o.
....o21o..
.....oo...
"""),
            # frame 5
            (16, 38, """
......oooo.
...oooRRRRo
.oooRRRRQQo
o33oRQQQQo.
o2222QQoo..
.o22222o...
..o22222o..
...o2222o..
....o221o..
.....ooo...
"""),
            # frame 6
            (18, 38, """
.....ooo.
....oRRRo
..ooRRRQo
.oRRRQQQo
o3oRQQQo.
o222233o.
o2222222o
.oo22222o
...o2221o
....o211o
.....ooo.
"""),
            # frame 7
            (24, 38, """
..ooo.....
.oRRRo....
oRRQQo....
oRRQQo....
oRRQo.....
oRRQooooo.
oRRQ33332o
ooo222222o
o22222221o
.ooooo11o.
......oo..
"""),
            # frame 8
            (27, 38, """
.oo........
oRRo.......
oRRQo..ooo.
oRRRooo332o
oRRRQ33322o
.oRRQ33222o
.oRRo22211o
.ooo221ooo.
..o221o....
...ooo.....
"""),
        ],
    },
    'W': {
        'near': [
            # frame 1
            (22, 38, """
.oooo......
QUUTUooo...
QTTTTTTUoo.
.QTTTTTo33o
..QQTTT322o
....Q4432o.
....o4321o.
...o4321o..
...o3321o..
...o221o...
....ooo....
"""),
            # frame 2
            (21, 38, """
..ooo.....
.QUTTQ....
.QTTTTQ...
.QTTTTTo..
..QTTTTTo.
...QTTTo3o
..oo44332o
.o443321o.
o443221o..
o3321oo...
.o21o.....
..oo......
"""),
            # frame 3
            (16, 38, """
......ooo.
.....QUTTQ
.....QTTTQ
.....QTTTQ
..oo.QTTTQ
.o44oQTTTQ
o44444TTTQ
o433333ooo
o32222222o
.oooooooo.
"""),
            # frame 4
            (13, 38, """
........ooo.
.......QUTTQ
..oo...QTTTQ
.o44o.QUTTRQ
o4433oQUTTQ.
o33333UTTRQ.
.o22233TTQ..
..oo223ooo..
....oo22o...
......oo....
"""),
            # frame 5
            (13, 38, """
........ooo.
.......QUTTQ
.ooo..QUTTTQ
o443ooQUTTQ.
o33333UTTRQ.
o22333UTTQ..
.oo233oTRQ..
...o223oo...
....o221o...
.....ooo....
"""),
            # frame 6
            (14, 38, """
.......ooo.
......QUUTQ
......QUTTQ
..oo..QUTTQ
.o44ooQTTTQ
o44344UTTTQ
o333333TTRQ
.o22223ooo.
..ooo2222o.
.....oooo..
"""),
            # frame 7
            (19, 38, """
...ooo...
..QUUTQ..
..QTTTTQ.
...QTTTQ.
...QTTTTQ
....QTTTQ
.ooooTToo
o4443333o
o3322221o
o2211ooo.
.oooo....
"""),
            # frame 8
            (22, 38, """
.oooo.....
QUUTUo....
QTTTTToo..
.QTTTTToo.
..QTTTTo3o
...QR4332o
...o4432o.
..o44321o.
.o44321o..
.o3321o...
..o21o....
...oo.....
"""),
        ],
        'far': [
            # frame 1
            (11, 38, """
........ooo.
..oo...oRRRo
.o33o..oRRQo
o3322ooRRQQo
o3222ooRRQo.
o22222RRQQo.
.oo2222oQo..
...o222ooo..
....oo21o...
......oo....
"""),
            # frame 2
            (14, 38, """
.......oo..
......oRRo.
.....oRRQQo
.....oRRQQo
.ooo.oRRQo.
o333ooRRQo.
o32223RRQo.
o222222ooo.
.o2122222o.
..ooooooo..
"""),
            # frame 3
            (22, 38, """
.ooo.....
oRRRo....
oRRRRo...
.oQRRRo..
..oQRRRo.
..oQQRo2o
.o333222o
o3322211o
o22211oo.
o211oo...
.ooo.....
"""),
            # frame 4
            (23, 38, """
.oooo.....
oRRRRoo...
oRRRRRRoo.
oQQQRRRo2o
.ooQQQoo2o
..o333221o
.o332221o.
.o32221o..
.o2211o...
..o11o....
...oo.....
"""),
            # frame 5
            (23, 38, """
.oooo......
oRRRRooo...
oRRRRRRooo.
.oQQQRRo22o
..ooQQ3221o
...o33221o.
..o33221o..
..o2221o...
..o221o....
...ooo.....
"""),
            # frame 6
            (23, 38, """
.ooo.....
oRRRo....
oRRRRoo..
oQQRRRRo.
.oQQQRo2o
.o333322o
o3332221o
o32221oo.
o2221o...
o211o....
.ooo.....
"""),
            # frame 7
            (16, 38, """
.....ooo..
....oRRRo.
....oRRQQo
....oRRRQo
.....oRRQo
.oooooRRQo
o33333RRQo
o322222ooo
o22222222o
.o21ooooo.
..oo......
"""),
            # frame 8
            (12, 38, """
........oo.
.......oRRo
.ooo..oRRQo
o332oooRRQo
o32223RRQQo
o22222RRQo.
o22222oRQo.
.ooo222ooo.
....o221o..
.....ooo...
"""),
        ],
    },
    'S': {
        'L': [
            # frame 1
            (12, 39, """
..ooQ..
.oUUTQ.
.oUTTQ.
.oTTTo.
oUTTRo.
oooTo..
oo33o..
o3332o.
.o332o.
.o3332o
.o3321o
..o21o.
...oo..
"""),
            # frame 2
            (12, 39, """
..ooQ..
.oUUTQ.
.oUTTQ.
.oUTTo.
.oTTTo.
oooTRo.
o3333o.
.o333o.
.o3333o
.o3332o
..o211o
...ooo.
"""),
            # frame 3
            (13, 39, """
.ooQ...
oUUTQ..
oUTTQ..
oUTTo..
oUTTo..
oooTo..
o3244o.
o33332o
o22221o
.oo21o.
...oo..
"""),
            # frame 4
            (13, 39, """
.ooQ....
oUUTQ...
oUTTQ...
oUTTo...
oUTTooo.
oooT433o
o333322o
o322211o
o21oooo.
.oo.....
"""),
            # frame 5
            (13, 39, """
.ooQ.....
oUUTQ....
oUTTQ....
oUTTQoo..
oUTT444o.
oooT4332o
o3333211o
o322111o.
o21oooo..
.oo......
"""),
            # frame 6
            (13, 39, """
.ooQ....
oUUTQ...
oUTTQ...
oUTTo...
oUTToo..
oooT44o.
o334332o
o332221o
o21111o.
.ooooo..
"""),
            # frame 7
            (13, 39, """
.ooQ..
oUUTQ.
oUTTQ.
oUTTo.
oTTTo.
oooTo.
o3ooo.
o3333o
o3333o
.o321o
.o211o
..ooo.
"""),
            # frame 8
            (12, 39, """
..ooQ..
.oUUTQ.
.oUTTQ.
.oTTTo.
oUTTRo.
oooTo..
oo33o..
o3332o.
.o333o.
.o3332o
.o3321o
..o21o.
...oo..
"""),
        ],
        'R': [
            # frame 1
            (27, 39, """
.....Qoo.
....QUTTo
....QTTTo
..ooQTTTo
.o444TTTo
o4333Tooo
o3223332o
.o222232o
..oooo21o
......oo.
"""),
            # frame 2
            (28, 39, """
....Qoo.
...QUTTo
...QTTTo
...oTTTo
..ooTTTo
.o44Tooo
o443332o
o332232o
.o21121o
..ooooo.
"""),
            # frame 3
            (30, 39, """
..Qoo.
.QUTTo
.QTTTo
.oTTTo
.oTTTo
.oTooo
.ooo3o
o4432o
o4321o
o321o.
o211o.
.ooo..
"""),
            # frame 4
            (30, 39, """
..Qoo..
.QUTTo.
.QTTTo.
.oTTTo.
.oTTTTo
..oTooo
..o43oo
.o4321o
.o432o.
o4321o.
o3221o.
.o21o..
..oo...
"""),
            # frame 5
            (30, 39, """
..Qoo..
.QUTTo.
.QTTTo.
.oTTTo.
.oTTTTo
..oTooo
..o43oo
.o4321o
.o432o.
o4321o.
o3321o.
.o11o..
..oo...
"""),
            # frame 6
            (30, 39, """
..Qoo..
.QUTTo.
.QTTTo.
.oTTTo.
.oTTTo.
.oTTooo
.o4432o
.o432o.
o4331o.
o4321o.
o321o..
.ooo...
"""),
            # frame 7
            (29, 39, """
...Qoo.
..QUTTo
..QTTTo
..oTTTo
..oTTTo
..oTooo
.o4432o
o44332o
o33211o
.o21oo.
..oo...
"""),
            # frame 8
            (28, 39, """
....Qoo.
...QUTTo
...QTTTo
...oTTTo
.oooTTTo
o444Tooo
o333332o
o222232o
.oooo21o
.....oo.
"""),
        ],
    },
    'N': {
        'L': [
            # frame 1
            (13, 39, """
.ooQ.
oUUTQ
oUTTQ
oUTTo
oUTTo
oooTo
o33oo
o321o
.ooo.
"""),
            # frame 2
            (13, 39, """
.ooQ.
oUUTQ
oUTTQ
oUTTo
oUTTo
oooTo
o33oo
o321o
.ooo.
"""),
            # frame 3
            (12, 39, """
..ooQ..
.oUUTQ.
.oUTTQ.
.oUTTo.
.oTTTo.
.ooTRo.
o43o3o.
o33333o
.o3332o
..o321o
..o211o
...ooo.
"""),
            # frame 4
            (12, 39, """
..ooQ..
.oUUTQ.
.oUTTQ.
oUTTTo.
oUTTRo.
oooTo..
o333o..
o3333o.
.o333o.
.o3333o
.o3321o
..o211o
...ooo.
"""),
            # frame 5
            (12, 39, """
..ooQ..
.oUUTQ.
.oUTTQ.
oUTTRo.
oUTTo..
oooRo..
o333o..
o333o..
.o333o.
.o3333o
.o3322o
..o211o
...ooo.
"""),
            # frame 6
            (12, 39, """
..ooQ..
.oUUTQ.
.oUTTQ.
.oUTTo.
oUTTRo.
oooTo..
o333o..
o3333o.
.o3333o
.o3332o
..o221o
...ooo.
"""),
            # frame 7
            (13, 39, """
.ooQ..
oUUTQ.
oUTTQ.
oUTTo.
oTTTo.
oooTo.
o3233o
o3333o
.o222o
.o211o
..ooo.
"""),
            # frame 8
            (13, 39, """
.ooQ.
oUUTQ
oUTTQ
oUTTo
oUTTo
oooTo
o33oo
o321o
.ooo.
"""),
        ],
        'R': [
            # frame 1
            (30, 39, """
..Qoo..
.QUTTo.
.QTTTo.
.oTTTTo
..oTTTo
..oTooo
..o432o
..o321o
.o432o.
o4321o.
o4321o.
o321o..
.ooo...
"""),
            # frame 2
            (30, 39, """
..Qoo..
.QUTTo.
.QTTTo.
.oTTTo.
.oTTTTo
..oTooo
..o432o
.o4321o
o4331o.
o4321o.
o321o..
.ooo...
"""),
            # frame 3
            (30, 39, """
..Qoo.
.QUTTo
.QTTTo
.oTTTo
.oTTTo
.oTooo
o4432o
o4332o
o321o.
o211o.
.ooo..
"""),
            # frame 4
            (31, 39, """
.Qoo.
QUTTo
QTTTo
oTTTo
oTTTo
oTooo
oo32o
o321o
.ooo.
"""),
            # frame 5
            (31, 39, """
.Qoo.
QUTTo
QTTTo
oTTTo
oTTTo
oTooo
oo32o
o321o
.ooo.
"""),
            # frame 6
            (31, 39, """
.Qoo.
QUTTo
QTTTo
oTTTo
oTTTo
oTooo
oo32o
o322o
.ooo.
"""),
            # frame 7
            (30, 39, """
..Qoo..
.QUTTo.
.QTTTo.
.oTTTo.
.oTTTo.
.oTToo.
.o4o32o
o44321o
o4321o.
o321o..
o211o..
.ooo...
"""),
            # frame 8
            (30, 39, """
..Qoo..
.QUTTo.
.QTTTo.
.oTTTTo
.oTTTTo
..oTooo
..o432o
.o4321o
.o432o.
o4321o.
o3321o.
o211o..
.ooo...
"""),
        ],
    },
}

# the same arms' joints (px in the frame): shoulder, elbow, fist (from behind the forearm swung forward isn't seen: no fist), and how far along them
# the tee's sleeve reaches: a long sleeve, a cuff and a rolled one go by these (him_clothes_m.py)
SLEEVE_END = {'E': 4.6, 'W': 4.6, 'S': 3.4, 'N': 3.4}
JOINTS = {
    'E': {
        'near': [((24.6, 39.8), (19.1, 41.7), (21.9, 45.9)),
              ((25.2, 39.8), (21.1, 43.9), (25.4, 46.4)),
              ((26.3, 39.8), (25.6, 45.6), (30.6, 44.9)),
              ((27.2, 39.8), (29.3, 45.2), (33.5, 42.5)),
              ((27.4, 39.8), (30.0, 45.0), (34.0, 41.9)),
              ((26.8, 39.8), (27.8, 45.5), (32.4, 43.6)),
              ((25.7, 39.8), (23.2, 45.0), (28.1, 46.0)),
              ((24.8, 39.8), (19.7, 42.5), (23.1, 46.2))],
        'far': [((28.9, 39.8), (31.6, 45.0), (35.6, 41.9)),
              ((27.5, 39.8), (27.9, 45.6), (32.7, 44.3)),
              ((24.8, 39.8), (20.5, 43.7), (25.0, 45.9)),
              ((24.1, 39.8), (18.8, 42.2), (22.7, 45.3)),
              ((23.8, 39.8), (18.3, 41.6), (22.0, 44.9)),
              ((24.4, 39.8), (19.6, 43.0), (23.8, 45.6)),
              ((26.7, 39.8), (25.5, 45.5), (30.5, 45.3)),
              ((28.6, 39.8), (30.7, 45.2), (34.9, 42.6))],
    },
    'W': {
        'near': [((24.4, 39.8), (29.9, 41.7), (27.1, 45.9)),
              ((23.8, 39.8), (27.9, 43.9), (23.6, 46.4)),
              ((22.7, 39.8), (23.4, 45.6), (18.4, 44.9)),
              ((21.8, 39.8), (19.7, 45.2), (15.5, 42.5)),
              ((21.6, 39.8), (19.0, 45.0), (15.0, 41.9)),
              ((22.2, 39.8), (21.2, 45.5), (16.6, 43.6)),
              ((23.3, 39.8), (25.8, 45.0), (20.9, 46.0)),
              ((24.2, 39.8), (29.3, 42.5), (25.9, 46.2))],
        'far': [((20.1, 39.8), (17.4, 45.0), (13.4, 41.9)),
              ((21.5, 39.8), (21.1, 45.6), (16.3, 44.3)),
              ((24.2, 39.8), (28.5, 43.7), (24.0, 45.9)),
              ((24.9, 39.8), (30.2, 42.2), (26.3, 45.3)),
              ((25.2, 39.8), (30.7, 41.6), (27.0, 44.9)),
              ((24.6, 39.8), (29.4, 43.0), (25.2, 45.6)),
              ((22.3, 39.8), (23.5, 45.5), (18.5, 45.3)),
              ((20.4, 39.8), (18.3, 45.2), (14.1, 42.6))],
    },
    'S': {
        'L': [((15.4, 40.6), (13.8, 44.2), (15.6, 48.6)),
              ((15.4, 40.6), (14.2, 45.0), (15.7, 48.0)),
              ((15.4, 40.6), (14.6, 45.7), (16.6, 46.5)),
              ((15.4, 40.6), (14.7, 45.9), (17.9, 44.8)),
              ((15.4, 40.6), (14.7, 45.8), (18.3, 44.3)),
              ((15.4, 40.6), (14.7, 45.9), (17.3, 45.6)),
              ((15.4, 40.6), (14.4, 45.4), (16.1, 47.4)),
              ((15.4, 40.6), (14.0, 44.5), (15.6, 48.4))],
        'R': [((32.6, 40.6), (33.3, 45.8), (29.7, 44.3)),
              ((32.6, 40.6), (33.3, 45.9), (30.7, 45.6)),
              ((32.6, 40.6), (33.6, 45.4), (31.9, 47.4)),
              ((32.6, 40.6), (34.0, 44.5), (32.4, 48.4)),
              ((32.6, 40.6), (34.2, 44.2), (32.4, 48.6)),
              ((32.6, 40.6), (33.8, 45.0), (32.3, 48.0)),
              ((32.6, 40.6), (33.4, 45.7), (31.4, 46.5)),
              ((32.6, 40.6), (33.3, 45.9), (30.1, 44.8))],
    },
    'N': {
        'L': [((15.4, 40.6), (15.0, 45.2)),
              ((15.4, 40.6), (14.8, 45.5)),
              ((15.4, 40.6), (14.2, 45.3), (16.0, 47.4)),
              ((15.4, 40.6), (13.6, 44.3), (15.8, 48.7)),
              ((15.4, 40.6), (13.4, 44.0), (15.7, 49.0)),
              ((15.4, 40.6), (13.9, 44.8), (15.9, 48.1)),
              ((15.4, 40.6), (14.5, 45.5), (16.0, 46.6)),
              ((15.4, 40.6), (14.9, 45.3))],
        'R': [((32.6, 40.6), (34.6, 44.0), (32.3, 49.0)),
              ((32.6, 40.6), (34.1, 44.8), (32.1, 48.1)),
              ((32.6, 40.6), (33.5, 45.5), (32.0, 46.6)),
              ((32.6, 40.6), (33.1, 45.3)),
              ((32.6, 40.6), (33.0, 45.2)),
              ((32.6, 40.6), (33.2, 45.5)),
              ((32.6, 40.6), (33.8, 45.3), (32.0, 47.4)),
              ((32.6, 40.6), (34.4, 44.3), (32.2, 48.7))],
    },
}

# the bent arms the still poses borrow (him_s.py: the hands at his chest, the fright)
ARM_RUN_E = {
    'fwd2': (23, 38, """
QUUTTQ.........
QUTTTRQ...ooo..
.QUTTRRo.o433o.
..QTTRRo.o4332o
...ooooooo4322o
...o4332o4332o.
....o43324332o.
.....o433332o..
......o4322o...
.......oooo....
"""),
}

ARM_RUN_W = {
    'fwd2': (12, 38, """
.........QUUTTQ
..ooo...QUTTTRQ
.o433o.oUTTRRQ.
o4332o.oTTRRQ..
o4322ooooooo...
.o4332o4332o...
.o43324332o....
..o433332o.....
...o4322o......
....oooo.......
"""),
}

ARM_RUN_SL = {
    'bust': (26, 40, """
.....oTTRo
.....oTRRo
.ooo.oRRQo
o333oooooo
3332o3332o
o33323332o
.o333332o.
..o3322o..
...oooo...
"""),
}

ARM_RUN_NL = {
    'pump': (10, 40, """
...oUUTo
...oUTTo
..oUTTRo
..oooooo
.o4332o.
o4332o..
o4332o..
o43332o.
.o43333o
..oo322o
....ooo.
"""),
    'short': (12, 40, """
.oTTRo
.oTRRo
.oRRQo
.ooooo
.o322o
.o221o
..ooo.
"""),
}

ARM_RUN_NR = {
    'short': (31, 40, """
oRRQo.
oRQQo.
oQQQo.
ooooo.
o322o.
o221o.
.ooo..
"""),
}
