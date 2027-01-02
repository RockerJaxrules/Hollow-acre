"""women_nw_g.py: the town's women from behind (N) and to the left (W), and how each part of them walks. Every pixel typed: W is drawn
over the E grids turned round and lit again from the top left of the screen.

FACE_W    women_g.FACE's changes on the bald head facing W
NW[id]    {'N': [parts back to front], 'W': [...]}, as WOMEN[id]['S']
WALK[id]  'shoe': (rows of shoe over the sole, the cuff's letter or None); 'arm': bare, rolled or long; per facing one role a part:
    body:n     the first n rows are the torso and the hips; the player's walking legs go under them
    L R near   an arm: the player's swinging arm takes its place (women.sleeved)
    head       goes with the head;  hair:n  the same, its rows from n on trail a row (side on a column too)
    tail:n     a ponytail: with the head, its rows from n on swing
    eyes       her own lashes on the player's eye, gone in the blink
    hip        hangs at the hip;  carry  her far hand with something in it, held in front of her;  drop  only standing
A '!' after an arm: the hand rests on something, so in the breath only the shoulder settles.
'out': a facing's arms (left, right) this much further out, clear of what hangs there. 'swing': poses of an arm that another stands in for.
'skirt': the body's row where the hem is; the legs show only under it; 'under': boots or bare, if no stockings show there.
'far': where a facing's far arm comes out, dx dy; 'hidden': the facings where it stays behind her and what she carries.
HOLD[id][facing] = (arm, dx, dy, rows): what the swinging hand carries, set from the hand's middle column and last row, under the fingers."""

FACE_W = (16, 24, """
4444333...
4443333...
..44333...
..........
..........
..........
..........
..........
.Lp..333..
.b.3333332
.....33221
""")
NW, WALK, HOLD, BLACK, BLINK = {}, {}, {}, {}, {}
# the player's blink (grids_f.BLINK), a column wider on the left: nothing hides that corner of the lash here
BLINK_S = (17, 27, """
33333333333332
33333333333332
333ooo333ooo32
33o333333333o2
""")
# mourning. BLACK[id]: 'pal' the letters that change; a facing {part's place in the list: what is worn there instead, or None: left at home}.
# Every neckline is closed and every sleeve long (women.mourning)
_COAL = {'l': '#17151c', 'm': '#292631', 'n': '#403c4a', 'q': '#837e90'}
_TOP = {'Q': '#17151c', 'R': '#292631', 'T': '#403c4a', 'U': '#837e90'}
_LEGS = {'G': '#2a2a36', 'H': '#40414f', 'M': '#5d5f70', 'N': '#8f91a3'}
_SHOES = {'W': '#121015', 'X': '#1f1c24', 'Y': '#322e39', 'Z': '#5c5766'}
_METAL = {'k': '#17151a', 'K': '#c2bdc8', 'J': '#8a8694'}

# ---- the women's swinging arms, on the player's lengths. Facing S and N (x 10 or 26, y 38) the shoulder is open to the chest: cloth runs into
# cloth; the elbow is bent and an arm is as thick in every step as it is when she stands -------------------------------------------------
ARM_X, ARM_Y = {'L': 10, 'R': 26}, 38
ARM_S = {'L': {'mid': """
....ooo.....
...oUUTT....
...oUUTT....
...oUTTo....
...oUTTo....
...oUTRo....
..oUUTo.....
..oQRRo.....
..o33o......
..o33o......
..o32o......
..o332o.....
..o322o.....
...ooo......
""", 'fwd1': """
....ooo
...oUUTT
...oUUTT
...oUTTo
...oUTTo
...oUTTo
...oUUTo
...oQRRo
...o333o
...o332o
...o332o
...o3332o
...o3322o
....oooo
""", 'fwd2': """
....ooo
...oUUTT
...oUUTT
...oUTTo
...oUTTTo
...oUUTTo
....oUUTo
....oQRRo
....o333o
....o333o
....o3332o
....o43332o
....o33322o
.....ooooo
""", 'back1': """
....ooo
...oUTTR
...oUTTR
...oUTRo
...oUTRo
..oUTRo
..oUTRo
..oQRRo
..o32o
..o32o
..o332o
..o221o
...ooo
""", 'back2': """
....ooo
...oUTTR
...oUTTR
...oUTRo
..oUTRo
..oUTRo
..oQRRo
..o32o
..o32o
..o22o
..o221o
...ooo
"""}, 'R': {'mid': """
.....ooo....
....TTTRo...
....TTTRo...
....oTTRo...
....oTTRo...
....oTRRo...
.....oUTRo..
.....oRRQo..
......o32o..
......o32o..
......o32o..
.....o332o..
.....o221o..
......ooo...
""", 'fwd1': """
.....ooo
....TTTRo
....TTTRo
....oTTRo
....oTTRo
....oTTRo
....oUTRo
....oRRQo
....o332o
....o332o
....o332o
...o3322o
...o3221o
....oooo
""", 'fwd2': """
.....ooo
....TTTRo
....TTTRo
....oTTRo
...oTTTRo
...oTTTRo
...oUTRo
...oRRQo
...o332o
...o332o
..o3332o
.o33322o
.o33221o
..ooooo
""", 'back1': """
.....ooo
....TTRRo
....TTRRo
....oTRRo
....oTRRo
.....oTRRo
.....oUTRo
.....oRRQo
......o32o
......o32o
.....o332o
.....o221o
......ooo
""", 'back2': """
.....ooo
....TTRRo
....TTRRo
....oTRRo
.....oTRRo
.....oUTRo
.....oRRQo
......o32o
......o32o
......o22o
.....o221o
......ooo
"""}}
# side on (x, rows from y 38): the shoulder sits at the back of the chest, as when she stands; P is the arm's edge where it lies on her own body,
# a shade of the arm and no outline, so the chest in front of it stays one piece with the back
ARM_E = {'mid': (17, """
...oUU..
..oUUTP.
..oUTTP.
..oUTTP.
..oUTRP.
..oUTRP.
..oUUTP.
..oQRRP.
...o33P.
...o33P.
...o332P
...o332o
....o22o
.....oo.
"""), 'fwd1': (17, """
...oUU......
..oUUTP.....
..oUTTP.....
..oUTTP.....
..oUTTRP....
...oTTRP....
...oUUTP....
...oQRRRP...
....P333P...
.....P332P..
.....P332P..
......o332o.
......o322o.
.......ooo..
"""), 'fwd2': (17, """
...oUU..........
..oUUTP.........
..oUTTP.........
..oUTTRP........
...oTTRP........
...oUTTRP.......
....oUUTTP......
....oQRRRPP.....
.....P33333P....
......PP3333P...
........P3333o..
.........o333o..
.........o322o..
..........ooo...
"""), 'back1': (14, """
......oUU.
.....oUUTP
.....oUTTP
....oUTTRP
....oUTTP.
....oUTRP.
...oUUTP..
...oQRRP..
...o32o...
...o32o...
..o332o...
..o332o...
..o221o...
...ooo....
"""), 'back2': (12, """
........oUU.
.......oUUTP
......oUTTRP
......oUTTP.
.....oUTTRP.
.....oUTRP..
....oUUTP...
....oQRRo...
....o32o....
...o32o.....
..o332o.....
..o221o.....
...ooo......
""")}
ARM_W = {'mid': (25, """
..UUo...
.PUUTo..
.PUTRo..
.PUTRo..
.PUTRo..
.PUTRo..
.PUUTo..
.PRRQo..
.P33o...
.P32o...
P332o...
o332o...
o22o....
.oo.....
"""), 'fwd1': (21, """
......UUo...
.....PUUTo..
.....PUTRo..
.....PUTRo..
....PUTTRo..
....PUTRo...
....PUUTo...
...PRRRQo...
...P333P....
..P332P.....
..P332P.....
.o332o......
.o322o......
..ooo.......
"""), 'fwd2': (17, """
..........UUo...
.........PUUTo..
.........PUTRo..
........PUTTRo..
........PUTRo...
.......PUTTRo...
......PUUTTo....
.....PPRRRQo....
....P33333P.....
...P3333PP......
..o3333P........
..o333o.........
..o322o.........
...ooo..........
"""), 'back1': (26, """
.UUo......
PUUTo.....
PUTRo.....
PUTTRo....
.PUTRo....
.PUTRo....
..PUUTo...
..PRRQo...
...o32o...
...o32o...
...o332o..
...o332o..
...o221o..
....ooo...
"""), 'back2': (26, """
.UUo........
PUUTo.......
PUTTRo......
.PUTRo......
.PUTTRo.....
..PUTRo.....
...PUUTo....
...oRRQo....
....o32o....
.....o32o...
.....o332o..
.....o221o..
......ooo...
""")}
# the far arm (x, y, rows): only where it swings forward, a forearm coming out from under the chest, a wrist and a hand
FAR = {'E': {'fwd2': (28, 44, """
oooo......
TTTToo....
oT3333o...
.oo3333o..
...o333oo.
....o333o.
....o322o.
.....ooo..
"""), 'fwd1': (28, 45, """
oooo....
T333o...
o3333o..
.o333o..
..o333o.
..o322o.
...ooo..
""")}, 'W': {'fwd2': (12, 44, """
......oooo
....ooTTTT
...o3333To
..o3333oo.
.oo333o...
.o333o....
.o322o....
..ooo.....
"""), 'fwd1': (14, 45, """
....oooo
...o333T
..o3333o
..o333o.
.o333o..
.o322o..
..ooo...
""")}}
# ---- the feet under a skirt facing S and N, where the hem hides the rest: the foot that stands and the one that follows; they stand where the
# player's feet stand in each step (bottom row); the standing one goes 2 px a frame with the ground, never higher than two
# rows under the hem: hidden, she would hop on one leg
FEET = {'S': ("""
.oNMHo.
.oNMHo.
.oNMHo.
.oNMHo.
.oNMHo.
.oNMHo.
oZYYXo.
oZYYYXo
ooooooo
""", """
.oHHGo
.oHHGo
.oHHGo
.oHHGo
.oHHGo
.oYXXo
.oXXWo
.ooooo
"""), 'N': ("""
.oNMHo
.oNMHo
.oNMHo
.oNMHo
.oNMHo
.oNMHo
.oZYXo
.oYYXo
.ooooo
""", """
.oHHGo
.oHHGo
.oHHGo
.oHHGo
.oHHGo
.oXXWo
.oXXXo
.ooooo
""")}
# side on under a skirt (y 54 to 61): the foot that comes through stays low and close to the one that stands; the other steps are the player's
FEET_SIDE = {'E': {1: """
....oHHGo.oNMMHo.....
....oHHGo.oNMMHo.....
....oMMGo.oMMHHo.....
....oXXWo.oZYXoo.....
.....oXXWooZYYYXo....
......oWWooZYYYXXo...
.......oo.oZZYYYXo...
..........oooooooo...
""", 2: """
.......oNMMHoHGGo....
.......oNMMHoGGGo....
.......oMMMHoMMGo....
.......oZYYXoYXXo....
.......oZYYYXoYXXo...
.......oZYYYXXoooo...
.......oZZYYYXo......
.......oooooooo......
""", 5: """
....oNMHo.oHHHGo.....
....oNMHo.oHHHGo.....
....oMMHo.oMMHGo.....
....oZYXo.oXXWoo.....
.....oZYXooXXXXWo....
......oYXooXXXXXWo...
.......oo.oXXXXXWo...
..........oooooooo...
""", 6: """
.......oGGoNMMHo.....
.......oGGoNMMHo.....
.......oMGoMMMHo.....
.......oWWoZYYXo.....
.......oWWXoZYYXo....
.......oXXWWoooo.....
.......oXXXWWWo......
.......oooooooo......
"""}, 'W': {1: """
.....oNMMHo.oHHGo....
.....oNMMHo.oHHGo....
.....oMMHHo.oMMGo....
.....ooZYXo.oXXWo....
....oZYYYXooXXWo.....
...oZYYYXXooWWo......
...oZZYYYXo.oo.......
...oooooooo..........
""", 2: """
....oHGGoNMMHo.......
....oGGGoNMMHo.......
....oMMGoMMMHo.......
....oYXXoZYYXo.......
...oYXXoZYYYXo.......
...ooooZYYYXXo.......
......oZZYYYXo.......
......oooooooo.......
""", 5: """
.....oHHHGo.oNMHo....
.....oHHHGo.oNMHo....
.....oMMHGo.oMMHo....
.....ooXXWo.oZYXo....
....oXXXXWooZYXo.....
...oXXXXXWooYXo......
...oXXXXXWo.oo.......
...oooooooo..........
""", 6: """
.....oNMMHoGGo.......
.....oNMMHoGGo.......
.....oMMMHoMGo.......
.....oZYYXoWWo.......
....oZYYXoXWWo.......
.....ooooXXWWo.......
......oXXXWWWo.......
......oooooooo.......
"""}}
# Agnes's own feet side on: her hem is nearly on the ground and she takes short steps. A foot goes back 2 px a frame while it stands. stamps, then
# per frame the near and the far foot (stamp, x, y); the far one takes two shades less light (women.walk)
FOOT = {'E': {'flat': """
.oZYYXo
oZZYYYXo
oooooooo
""", 'toe': """
oZYXo...
.oZYYXo.
..oYYYXo
...ooooo
""", 'lift': """
.oZYXo..
oZYYYXXo
.ooooooo
"""}, 'W': {'flat': """
..oZYYXo
oZZYYYXo
oooooooo
""", 'toe': """
...oZYXo
..oZYYXo
.oZZYXo.
.ooooo..
""", 'lift': """
...oZYXo
.oZZYYXo
.ooooooo
"""}}
STEPS = {'E': ((('flat', 25, 59), ('toe', 17, 58)), (('flat', 23, 59), ('lift', 17, 58)), (('flat', 21, 59), ('lift', 22, 58)), (('toe', 19, 58), ('lift', 26, 58)),
               (('toe', 17, 58), ('flat', 25, 59)), (('lift', 17, 58), ('flat', 23, 59)), (('lift', 22, 58), ('flat', 21, 59)), (('lift', 26, 58), ('toe', 19, 58))),
         'W': ((('flat', 17, 59), ('toe', 25, 58)), (('flat', 19, 59), ('lift', 25, 58)), (('flat', 21, 59), ('lift', 20, 58)), (('toe', 23, 58), ('lift', 16, 58)),
               (('toe', 25, 58), ('flat', 17, 59)), (('lift', 25, 58), ('flat', 19, 59)), (('lift', 20, 58), ('flat', 21, 59)), (('lift', 16, 58), ('toe', 23, 58)))}
FEET_AT = {'S': ((62, 60, 58, 56, 55, 56, 59, 61), (55, 56, 59, 61, 62, 60, 58, 56)), 'N': ((62, 60, 58, 56, 56, 58, 60, 62), (56, 58, 60, 62, 62, 60, 58, 56))}
FEET_BACK = {'S': ((4, 5, 6), (0, 1, 2)), 'N': ((1, 2, 3), (5, 6, 7))}

# ---- one arm set for all of them, on the player's lengths: the arm that holds, half raised, raised, given, and up with a lamp hanging from the
# fist. S and N her right arm, E and W the near one. U T R Q the sleeve to the elbow, 8 7 6 the forearm, 9 5 the wrist or cuff, 4 3 2 1 the hand
USE = {'S': {'hold': (10, 38, """
....ooo........
...oUUTT.......
...oUUTT.......
...oUTTo.......
...oUTTo..ooo..
..oUTTRo.o443o.
..oUTTTRoo4332o
..oUUTTQ894332o
...oQRRQ775322o
....ooo666o22o.
.......oooooo..
"""),
      'lift': (3, 28, """
..ooo..........
.o443o.........
.o4332o........
.o4332o........
.o332o.........
.o995o.........
.o877o.........
.o877o.........
.o8776o........
.o8776o........
..o877o.oUUTTo.
..o8776oUUTTTTT
..oQRRQUUTTTRR.
..oUUTTTTTRRo..
...oUUTTRoo....
....ooooo......
"""),
      'raise': (3, 22, """
..ooo..........
.o443o.........
.o4332o........
.o4332o........
.o332o.........
.o995o.........
.o877o.........
.o877o.........
.o8776o........
.o8776o........
..oQRRo........
..oUUTRo.......
...oUTTRo......
...oUUTTRo.....
....oUUTTRooo..
.....oUUTTTTTo.
......oUUTTTTTT
.......oUUTTTTR
........oUTTTRR
.........oooTRR
"""),
      'give': (10, 38, """
....ooo..........
...oUUTT.........
...oUUTT.........
...oUTTo.........
..oUTTRo.........
..oUTTTRo........
..oUUTTRQoo......
..oUUTTQ877oooo..
...oQRRQ77954443o
....ooo677953333o
.......oooo2222o.
...........oooo..
"""),
      'lamp': (1, 24, """
..ooo............
.o443o...........
.o4332o..........
.o4332o..........
.o332o...........
.o9955o..........
..o877o..........
..o8776o.........
...o877o.........
...o8776o........
....oQRRo........
....oUUTRo.......
.....oUUTRooo....
......oUUTTTTTo..
.......oUUTTTTTTT
........oUUTTTTTR
.........oUUTTTRR
..........ooooTRR
""")},
    'N': {'hold': (26, 38, """
.....ooo....
....TTTRo...
....TTTRo...
....oTTRo...
....oTTTRo..
.....oTTRo..
.....oTTRo..
....oTTRQo..
....TTRRo...
....RRQo....
....ooo.....
"""),
      'lift': (30, 28, """
..........ooo..
.........o443o.
........o4332o.
........o4332o.
.........o332o.
.........o955o.
.........o876o.
.........o876o.
........o8776o.
........o8776o.
.oUTTTo.o876o..
TTTTTTRo8776o..
.TTTTTRRQRRQo..
..oTTTTTTRRQo..
....ooTTTRQo...
......ooooo....
"""),
      'raise': (30, 22, """
..........ooo..
.........o443o.
........o4332o.
........o4332o.
.........o332o.
.........o955o.
.........o876o.
.........o876o.
........o8776o.
........o8776o.
........oRRQo..
.......oTTRQo..
......oTTRRo...
.....oTTTRQo...
..oooTTTRQo....
.oTTTTTTRQo....
TTTTTTRQo......
TTTTTRQo.......
RTTTRQo........
RRTooo.........
"""),
      'give': (30, 28, """
......oo.o...
.....o44o3o..
.....o4433o..
.....o4333o..
......o332o..
......o955o..
......o876o..
......o876o..
.....o8776o..
..oooo8776o..
.oTTToQRRQo..
TTTTTTTTRQo..
TTTTTTTRQo...
.oTTTTRRo....
..oooooo.....
"""),
      'lamp': (30, 24, """
............ooo..
...........o443o.
..........o4332o.
..........o4332o.
...........o332o.
..........o9555o.
..........o876o..
.........o8776o..
.........o876o...
........o8776o...
........oRRQo....
.......oTTRQo....
....oooTTRQo.....
..oTTTTTRQo......
TTTTTTTRQo.......
TTTTTTRQo........
RTTTTRQo.........
RRToooo..........
""")},
    'E': {'hold': (17, 38, """
...oUU............
..oUUTP...........
..oUTTP.....ooo...
..oUTTP....o443o..
..oUTTRPooo4332o..
..oUUTTRQ8794332o.
...oUUTRQ7795322o.
....oQRRQ6675oooo.
.....ooooooooo....
"""),
      'lift': (18, 32, """
...................ooo...
..................o443o..
..................o4332o.
..................o4332o.
.................o9332o..
................o8755o...
..oUU..........o8776o....
.oUUTP........o8776o.....
.oUUTTP......o8776o......
.oUUTTTPP...oQRRo........
..oUUTTTTPPoUTTRo........
...oUUTTTTTTTTRo.........
....ooUUTTTRRRo..........
......oooooooo...........
"""),
      'raise': (18, 25, """
.....................ooo..
....................o443o.
....................o4332o
....................o4332o
....................o332o.
...................o995o..
...................o876o..
..................o8776o..
..................o876o...
.................o8776o...
.................o876o....
................oQRRQo....
...............oUTTRo.....
..oUU.........oUTTRo......
.oUUTP.....oooUTTRo.......
.oUUTTPPPPUUTTTTRo........
.oUUTTTTTTTTTTRRo.........
..oUUTTTTTRRRRoo..........
...ooooooooooo............
"""),
      'give': (18, 38, """
..oUU..................
.oUUTP.................
.oUUTTPP...............
.oUUTTTTPPooooooooo....
..oUUTTTTTQ888994443oo.
...oUUTTRRQ77755333322o
....ooURRRQ6665522oooo.
......oooooooooooo.....
"""),
      'lamp': (18, 30, """
......................ooo..
.....................o443o.
.....................o4332o
.....................o4332o
....................o9332o.
...................o8755o..
..................o8776o...
.................o8776o....
..oUU...........o8776o.....
.oUUTP.........o8776o......
.oUUTTP.......o8776o.......
.oUUTTTPP...ooQRRo.........
..oUUTTTTPPPUUTTRo.........
...oUUTTTTTTTTTRo..........
....ooUUTTTTRRRo...........
......ooooooooo............
""")},
    'W': {'hold': (15, 38, """
............UUo...
...........PUTTo..
...ooo.....PUTRo..
..o443o....PUTRo..
..o4433oooPUUTRo..
.o4433987QUTTTRo..
.o4335777QUTTRo...
.oooo5766QRRQo....
....ooooooooo.....
"""),
      'lift': (7, 32, """
...ooo...................
..o443o..................
.o4433o..................
.o4332o..................
..o4339o.................
...o9576o................
....o8776o..........UUo..
.....o8776o........PUTTo.
......o8776o......PUTTRo.
........oRRQo...PPUTTTRo.
........oUTTToPPUTTTTRo..
.........oUUTTTTTTTRRo...
..........oUTTTTRRRoo....
...........oooooooo......
"""),
      'raise': (6, 25, """
..ooo.....................
.o443o....................
o4433o....................
o4332o....................
.o433o....................
..o955o...................
..o876o...................
..o8776o..................
...o876o..................
...o8776o.................
....o876o.................
....oRRRQo................
.....oUTTRo...............
......oUTTRo.........UUo..
.......oUTTRooo.....PUTTo.
........oUTTTTUUPPPPUTTRo.
.........oUUTTTTTTTTTTRRo.
..........ooUTTTTTTRRRRo..
............ooooooooooo...
"""),
      'give': (9, 38, """
..................UUo..
.................PUTTo.
...............PPUTTRo.
....oooooooooPPUTTTTRo.
.oo444499888QUUTTTTRo..
o43333355777QUTTTRRo...
.oooo2255666QRRRRoo....
.....oooooooooooo......
"""),
      'lamp': (5, 30, """
..ooo......................
.o443o.....................
o4433o.....................
o4332o.....................
.o4339o....................
..o9576o...................
...o8776o..................
....o8776o.................
.....o8776o...........UUo..
......o8776o.........PUTTo.
.......o8776o.......PUTTRo.
.........oRRQoo...PPUTTTRo.
.........oUTTTUUPPPUTTTRo..
..........oUUTTTTTTTTRRo...
...........oUTTTTTRRRoo....
............ooooooooo......
""")}}

# her body for those poses where her hands were folded into it: one hand keeps the shawl closed, the other is free. (x, y, rows); 'at': how
# far the pose arms sit from where they sit on the others; 'arm': the letters of her sleeve
FREE = {'agnes': {'at': {'S': (0, 2), 'N': (0, 2), 'E': (2, 4), 'W': (-2, 4)}, 'arm': 'qnmlNMHUTl', 'S': (14, 40, """
.......oU433To.......
....ooonUU3TTRooo....
...oqqnqmUKTRmnnmo...
..oqqnqmnnJnnmqnnmo..
.oqnnqmnnnnnnnmqnnmo.
.oqnnqmnnnmnnnmqnnmo.
oqnnqmnnnnmnnnnmqnnmo
oqnnnqmnnnmnnnmqnnmlo
oqnnnnqmnnnnmoooqnmlo
oqnnnnnqmnnmo443omnlo
oqnmnnnnqmno4332omnlo
.ommmnnnnqmmo322ommo.
..ooommmnnmmlooooHoo.
..oNNoommmmloMMMMHGo.
..oNNMMoooooMMMMMHGo.
..oNMMMMHMMMMHMMMHGo.
.oNNMMMMHMMMMMHMMMHGo
.oNMMMMHMMMMMMHMMMHGo
.oGGGGGGGGGGGGGGGGGGo
.....oZYYXo.oZYYXo...
....oZYYYXo.oZYYYXo..
....ooooooo.ooooooo..
"""), 'E': (15, 40, """
....oooooo.......
..ooqqqnnnoo.....
.oqqnnnnnnnnoo...
.oqqnnnnnnnnUTo..
.oqnnnnnnnnnKnmo.
.oqnnnnnnnnnnnmo.
.oqnnnnnnnnnnmmo.
.oqnnnnnnnnnnnmlo
.oqnnnnnnnnnnnmo.
.oqnnnnnnnnnnmmo.
.oqmnnnnnnnnmmlo.
..oommmnnnnmmoo..
..oNNoommmmloHo..
..oNNMMoooooMHGo.
..oNMMMHMMMMMHGo.
.oNNMMMHMMMMMMHGo
.oNNMMHMMMMMMMHGo
.oNMMMHMMMMMMMHGo
.oGGGGGGGGGGGGGGo
....oXXooZYYXo...
....oXXXoZYYYXo..
....ooooooooooo..
"""), 'W': (17, 40, """
.......oooooo....
.....oonnqqnnoo..
...oonnnnnnnnnmo.
..oUUnnnnnnnnnmo.
.oqnKnnnnnnnnnmo.
.oqnnnnnnnnnnnmo.
.oqnnnnnnnnnnnmo.
oqnnnnnnnnnnnnmlo
.oqnnnnnnnnnnnmlo
.oqnnnnnnnnnnnmlo
.oqmnnnnnnnnnmmlo
..oommnnnnnmmmoo.
..oNoommmmmlooHo.
.oNNMMooooooMMHo.
.oNMMMMMHMMMMMHo.
oNNMMMMMMHMMMMHHo
oNMMMMMMMHMMMMHHo
oNMMMMMMMMHMMMHHo
oGGGGGGGGGGGGGGGo
...oZYYXooXXo....
..oZZYYXoXXXo....
..ooooooooooo....
""")}}

# ---- CAITLYN -----------------------------------------------------------------------------------------------------------------
NW['mae'] = {
 'N': [(15, 37, """
...oooo22222oooo..
..o33UT33333TU22o.
.o433UT33333TU332o
..oUUTT33333TTTRo.
..oUTTTTTTTTTTRRo.
..oUTTTTTTTTTTRQo.
...oUTTTTTTTTRQo..
....oUTTTTTTRQo...
....oUTTTTTTRQo...
...oUUTTTTTTTRQo..
...okkkkkkkkkkko..
..oNNMMMMMMMMMHGo.
..oNMNNNMHNNNMHGo.
..oNMMMMMHMMMMHGo.
..oNMMMHoNMMMMHo..
..oNMMMHooNMMMHo..
..oNMMMHooNMMMHo..
..oNMMHo..oNMMHo..
..oNMMHo..oNMMHo..
..oNMMHo..oNMMHo..
..oNMMMo..oNMMHo..
..oZYYXo.oNMMMHo..
..oZYYYXooZYYYXo..
..ooooooooZYYYYXo.
.........oooooooo.
"""), (9, 38, """
....SSS.....
...S4433....
...S4433....
...S433S....
...S433S....
...S43S.....
..S443S.....
..S433S.....
..S33S......
..S33S......
..S33S......
..S433S.....
..S432S.....
...SSS......
"""), (28, 38, """
.....SSS....
....3332S...
....3332S...
....S332S...
....S332S...
.....S32S...
.....S332S..
.....S322S..
......S32S..
......S32S..
......SIIS..
.....S332S..
.....S322S..
......SSS...
"""), 'HEAD', (9, 15, """
...........AAAAAAAAA...........
........AAAEEFFFEEDDAAA........
......AAEFFFFFFEEDDDCDDAA......
.....AEFFFFFFEEEDDCDDDDDCA.....
....AEFFFFFFEEEDDCCDDDDDDCA....
...AEFFFFFEEEEDDDCDDEEDDDDCA...
...AEFFFFEEEEDDDCCDDEEEDDDCA...
..AEEFFFEEEEDDDDCDDDEEEEDDDCA..
..AEFFFEEEEDDDDCCDDDEEEEDDDCA..
..AEFFEEEEDDDDDCCDDDDEEEEDDCA..
..AEEFEEEDDDDDDCBCDDDEEEEDDCA..
...AEEEEDDDDDDDCBCDDDEEEDDCA...
...AEEEEDDDDDDDDCBCDDDEEEDCA...
...AEEEDDDDDEDDDDCBCDDDEEDCA...
...ADEEDDDDEEEDDDDCBCDDDEDCA...
...ADEEDCDEEEEDDDDDCBCDDDDCA...
....ADEDCCDEEFEEDDDDCBCDDCA....
....ADEDCBCDEFFEEDDDDCBCDCA....
....ADEEDCBCDEFFEEDDDDCBDCA....
....ADDEEDCBCDEFEEEDDDDBCCA....
.....ADEEDCBCDEFEEEDDDDCCA.....
......ADEEDCBCDEFEEEDDDCA......
.......ADEEDCBCDEFEEDDCA.......
........ADEEDCCDEEFEDCA........
........ADEEEDCDDEFEEDA........
.........ADEEDCDDEFEDA.........
.........ADDEEDCDEEFEDA........
........ACDDEEDCDDEEFEA........
........AECDDEEDCDDEEEDA.......
.......AEEDCDDEEDCDDEEDA.......
.......AEEDCCDDEEDCDDEEDA......
......A7EEDDCDDDEEDCDDE7A......
......A8D7EDDC7DEED7CD8DA......
.....588D88D7C8D7E887885.......
.....5898D887588D8897785.......
.....58898775898888765.5.......
.......588875.58898875.........
.......58985...5898875.........
........5875...588875..........
........585.....58875..........
.........5......5875...........
.................55............
""")],
 'W': [(26, 37, """
BCDEEDDDCCDDDCA
ACDEEDDCCDDDDCA
ACDEEDDCCDDDCA.
ACDEEDCCDDDDCA.
.ADEEDCCDD7DCA.
.ACDED7CDD8DCA.
.AD7ED8C7D88A..
.A78D8878D885..
.577897788985..
.56887988985...
.56887789885...
.5885779885....
.585.567885....
.55..57885.....
......5785.....
......575......
.......55......
"""), (17, 37, """
..oo3321SSSS....
...o43UT4433S...
..o433TTU4433S..
..o43UTTTT443S..
.oUTTTTTTTT3Ro..
oUTTTTTTTTTTRo..
oUTTTTTTTTTTRo..
.oUTTTTTTTTRo...
..oUTTTTTTRQo...
..oUTTTTTTTRRo..
..oKJkkkkkkkko..
..oNMMMMMMMMHHo.
.oNNMMMMMMMMHGo.
.oNNMMMMMMMHHGo.
..oNMMMMHoHHGo..
...oNMMMHoHHGo..
...oNMMMHoHGGo..
...oNMMHo.oHGo..
...oNMMHo.oHHGo.
...oNMMHo.oHHGo.
...oNMMHo.oHHGo.
..oNNMMHo.oHHGo.
..oZYYYXo.oYYXo.
.oZZYYYXooYYYXo.
ooooooooooooooo.
"""), (25, 38, """
..44S...
.2443S..
.2433S..
.2433S..
.2433S..
.2433S..
.2443S..
.2333S..
.233S...
.232S...
2332S...
S332S...
S22S....
.SS.....
"""), (15, 20, """
..S44
.S4444
.S44443
.S4eeee3
.S4443333
..OOOOOOOOO
.SO3igw3O33
.SO3jiw3O33
.SO3jj33O33
S43OOOOO333
..S33333bb3
..S33333bb3
.S003333333
..S33333322
.S333332221
..SSSS2211S
.....S2211S
.....S2211S
"""), (14, 15, """
........AAAAAAAAA..........
......AAEEFFFEEDDDAAA......
.....AEEFFFEEDDCDDEDDAA....
....AEFFFEEDDCDDEEEEDDCA...
...AEFFEEDDCCDDEEFEEDDDCA..
......BEFEEDCDDEEFEEDDDCA..
.......BEFEDCCDDEEFEEDDCA..
........BEEEDCCDDEEEEDDDCA.
.........BEEDDCCDDEEEDDDCA.
..........BEEDCCDDEEEDDDCA.
...........BEDDCCDDEEEDDCCA
...........BDEEDDCCDDEEDDCA
...........BDEEDDCCDDEEDDCA
............BDEEDDCCDDEDDCA
............BDEEDDCCDDEDDCA
............BCDEEDDCCDEDDCA
............BDDEEDDCCDEDCA.
............BDEEDDCCDDEDCA.
...........BCDEEDDCCDDEDCA.
...........BDDEEDDCCDDDEDCA
...........BDEEEDDCCCDDDDCA
...........BDEEEDDCCDDDDDCA
""")]}
WALK['mae'] = {'shoe': (3, None), 'arm': 'bare', 'edge': 'S', 'tie': {'S': 'L', 'N': 'R', 'E': 'near', 'W': 'far'},
    'S': ['hair:6', 'body:13', 'head', 'head', 'hair:27', 'head', 'L', 'R!'], 'N': ['body:14', 'L', 'R', 'head', 'tail:24'], 'out': {'N': (-1, 2)}, 'swing': {'N': {'fwd1': 'mid', 'fwd2': 'mid'}},
    'E': ['hair:4', 'body:14', 'near', 'head', 'head'], 'W': ['hair:4', 'body:14', 'near', 'head', 'head']}
# her blink stays inside her glasses: the lid comes down, the white and the frame are kept
BLINK['mae'] = {'S': (18, 26, """
33333...33333
3oooo...oooo3
33333...33333
"""), 'E': (27, 26, """
33333
3oooo
33333
"""), 'W': (18, 26, """
33333
oooo3
33333
""")}

# ---- JUNE --------------------------------------------------------------------------------------------------------------------
NW['june'] = {
 'N': [(16, 37, """
ooooolnnnnmlooooo
oqqkknlmmmlnnnmmo
oqnnkknnnnnnnnmmo
.oqnnkknnnnnnnmo.
.oqnnnkknnnnnnmo.
.oqnnnnkknnnnmlo.
..oqnnnnkknnnmlo.
..oqnnnnmkknmmlo.
..oKJmmmmmkkJKlo.
..oqnnnnmnnkknmlo
.oqnnnnnmnnnkkmlo
.oqnnnnnmnnnnkklo
.oolllllolllllloo
..oNNMMMMHMMMMHo.
..oNMMMHo.oNMMHo.
..oNMMMHo.oNMMHo.
..oNMMHo..oNMMHo.
..oXXXXo..oXXXXo.
..oZYYXo..oZYYXo.
..oZYYXo..oZYYXo.
..oZYYXo..oZYYXo.
..oZYYXo..oZYYXo.
..oZYYXo..oZYYXo.
..oYYYXXo.oYYYXXo
..ooooooo.ooooooo
"""), (28, 47, """
kk........
.oooooooo.
osttttttso
ortttttsso
ortttttsso
orrssssrro
ortttttsso
ortttttsso
.orstttsro
..ooooooo.
"""), (8, 48, """
aaaaaaaaa
afefffefa
affefeffa
afffffffa
affffffea
aaaaaaaaa
"""), 'SL_EASY', 'SR_EASY', 'HEAD', (10, 19, """
...AA.....................AA...
..AEDA...................ACDA..
.AEFEDCCDDEEEEDDDCCDDEEDDDDDCA.
.AEFFEDDEEFFFEEDDDDDDDEEDDDDCA.
.AEFFEEEEFFFFEEDDDDDDDDEEDDDCA.
.AEFFFEEFFFFEEEDDDDDDDDDEEDDCA.
.AEFFFEFFFFEEEDDDCDDDDDDEEDDCA.
.AEEFFFFFFEEEDDDCBCDDDDDDEDDCA.
.AEEFFFFEEEEDDDDCBCDDDDDDDDDCA.
.ADEEFFEEEEDDDDDDCBCDDDDDDDCCA.
.ADEEEEEEEDDDDDDDDCBCDDDDDDCCA.
.ACDEEEEEDDDDEDDDDDCBCDDDDDCCA.
..ACDEEEEDDDEEEDDDDDCBCDDDDCBA.
..AACDDEEEDDDEEEEDDDDCBCDDCCA..
...AACCDDEEEDDEEEEEDDDDCBCDCA..
.....AACCDDEEEDDEEEEEDDDCBCCA..
.......AACCDDDEEDDEEEDDDCBCA...
.........AAACCDDEDDEEDDCBCA....
............AAABCDDEDDCCBA.....
...............AABDDDDCBAA.....
...............ABEEDBEEDA......
...............AEFEDBEFEDA.....
................AEDBEFEDBA.....
................ABBEFEDBEEA....
.................ABEEDBEFEDA...
..................AABBEFEDBA...
....................ABEEDBA....
.....................AAAAA.....
"""), (11, 14, """
........ooooooooooo........
.....oooqqqqqnnnnnnooo.....
...ooqqqqqnnnnnnnnnnmmoo...
..oqqqqnnnnnnnnnnnnnnmmlo..
..oqqnnnnnnnnnnnnnnnnmmlo..
...olmmmmmmmmmmmmmmmmmlo...
...oIIIIIIIIIIIIIIIIIIIo...
....ooooooooooooooooooo....
""")],
 'W': [(27, 46, """
...kk.....
.offekfeo.
.oooooooo.
ruuuuttttso
rtttttttsso
rtttttttsso
rsttttttsro
rrsssssssro
rttttttsso.
rsttttssro.
oooooooooo.
"""), (17, 37, """
..oo3321oooo....
...o433Uqqnkko..
..o433UTqnnkkmo.
.o433Tqnnnkkmlo.
.oUTTTqnnkkmlo..
oUTTTqnnkknmlo..
oUTTTqnkknnmlo..
.oUTTqkknnnmo...
..oUmkknnnmlo...
.oqnkknnnnnmlo..
.oqkknnnnnnmlo..
oqnnnnnnnnnnmlo.
oollllllllllloo.
.oNNMMMMMMHHHo..
..oNMMMMHoHHGo..
...oNMMMHoHHGo..
...oNMMMHoHGGo..
...oXXXXo.oXXo..
...oZYYXo.oXXWo.
...oZYYXo.oXXWo.
...oZYYXo.oXXWo.
...oZYYXo.oXXWo.
..oZYYYXo.oXXWo.
.oZZYYYXooXXXWo.
ooooooooooooooo.
"""), (17, 36, """
....AEDA
...AEEBDA
..AEDBEFA
..ADBEFEA
.ABEFEDA.
.AEFEDBA.
.AEEDBEA.
..ADBEFA.
..ABEFEA.
...xyyx..
...AEDA..
....AA...
"""), (25, 38, """
..nqqo
.lqnnmo
.lqnnmo
.lqnnmo
.lqnmmo
.lqnnmo
.lqnnmo
lqnnmo
"""), 'HEAD', (14, 20, """
..................AAA......
................CDDDEAA....
...CEDCDEEFEEDDCDDEEDDCA...
.....BDEEFEEDDCCDDEEDDDCA..
......BDEEFEEDDCCDDEEDDCA..
.......BDEEEEDDCCDDEEDDCA..
........BDEEEEDDCCDDEDDDCA.
.........BDEEEDDCDDEEDDDCA.
..........BDEEEDDCCDDEDDCA.
..........BDDEEEDCCDDEDDCA.
...........BDDEEDDCDDDDDCA.
...........BDDDEEDCDDDDCCA.
...........BDDDEDDCDDDDCA..
...........BDDDEDCCDDDDCA..
...........BCDDDCCDDDCCA...
...........AEEDCCDDDCAA....
............ABDCDCBAA......
.............AAAAAA........
"""), 'BROW', (14, 14, """
........oooooooooo.......
......ooqqqqnnnnnnooo....
....ooqqqnnnnnnnnnnmmoo..
...oqKKqnnnnnnnnnnnnmmlo.
..oqnKJnnnnnnnnnnnnnmmlo.
...ommmmmmmmmmmmmmmmmlo..
.oIOOOOIIIIIIIIIIIIIo....
.oIIIIIIIIIIIIIIIo.......
"""), (9, 42, """
aaaaaaaaa
affefeffa
affeefffa
afffyffea
affffffea
aaaaaaaaa
"""), (14, 45, """
..oo........oqnmo
.o43oollllllqnnmo
o4433UTqnnnnnnmo.
o3322TRmnnnnnmo..
ooooooooooooo....
""")]}
WALK['june'] = {'shoe': (7, 'X'), 'arm': 'long', 'swing': {'E': {'fwd2': 'fwd1'}},
    'S': ['body:14', 'hip', 'L', 'drop', 'R', 'head', 'hair:22', 'head'], 'N': ['body:14', 'hip', 'drop', 'L', 'R', 'head', 'head', 'head'],
    'E': ['carry', 'carry', 'body:14', 'hip', 'near', 'head', 'hair:22', 'head', 'head'], 'W': ['hip', 'body:14', 'hair:4', 'carry', 'head', 'head', 'head', 'head', 'carry', 'carry']}
_LETTER = """
aaaaaaaaa
afefffefa
affefeffa
afffyffea
affffffea
aaaaaaaaa
"""
_LETTER_N = _LETTER.replace('y', 'f')
HOLD['june'] = {'S': ('R', -1, -1, _LETTER), 'N': ('L', -7, -1, _LETTER_N)}

# ---- NELL --------------------------------------------------------------------------------------------------------------------
NW['nell'] = {
 'N': [(16, 37, """
oooooo22221oooooo
oUUTTTRTTTTRTTTRo
oUTTRTTTRTTTRTTRo
.oUTRTTTRTTTRTRo.
.oURTTTRTTTRTTRo.
.oTRTTTRTTTRTTQo.
..oTTTRTTTRTTQo..
..oTTTRTTTRTTQo..
..oUTTRTTTRTTQo..
..oUTTTRTTTRTQo..
.okkkkkkkkkkkko..
.okJJJkJJJkkJJo..
.okJJJkMMMkJJJHo.
.oNkkkkHoNkkkko..
.oNMMHo.oNMMMHo..
.oNMMHo.oNMMMHo..
.oNMMHo..oNMMHo..
.oNMMHo..oNMMHo..
oNMMMHo.oNMMMHo..
oHHHHHo.oHHHHHo..
oZYYXo...oZYYXo..
oZYYXo...oZYYXo..
oZYYYXo..oZYYYXo.
oYYYYXo..oYYYYXo.
ooooooo..ooooooo.
"""), (2, 38, """
..............oUT
.............oUTT
............oUTTo
............oUTRo
............oUTRo
...........oUTRo.
...........oUUTo.
..........o433o..
..........o433o..
..........o433o..
.......aaao433o..
...aaaeffaJ433Jo.
.aaeffffea43332o.
.aefffffeaJ3322o.
.aefeeeeaaJ22JJo.
.aaeaaeaa.oJJJo..
.a.aa.aa...ooo...
"""), (29, 38, """
..TRo
.TTTRo
.oTTTRo
..oTTTRo
...oTTRQo
....oTTRQo
....oTTRQo
..ooo332oo
.oo3322oo
o3332oo
o33oo
.oo
"""), 'HEAD', (9, 15, """
...........AAAAAAAAA...........
........AAAEFFFEEDDDAAA........
......AAEFFFFEEDDDDDDDDAA......
.....AEEvvvyyyyyyyyyyyyyDCA....
....AxvvyyyyyyyyyyyyyyyyyxCA...
...AxyyyyEFFFEEDDDDDDDDxyyxA...
...AEDDEEFFFFEEDDDDDDDDDDxDA...
..AEEEEFFFFFEEDDDDDDDDDDDDCCA..
..AEFEEFFFFEEEDDDDCDDDDDDDDCA..
..AEFFFFFFEEEDDDDCBCDDDDDDDCA..
..AEFFFFFEEEDDDDDCBCDDDDDDCCA..
..AEEFFEEEDDDDDDDCBDDEDDDDCCA..
..ADEEEEEDDDDDDDCBCDDEEDDDCCA..
...ADEEEDDDCDDDCBCDDEEEDDDCA...
...ADDEEDDDCBCCBCDDEEEDDDCCA...
...ADDEEEDDDCBBCDDEEEDDDCCA....
....ADDEEEDDDCBCDDEEDDDCCCA....
....ACDDEEEDDDCBCDDDDDCCCA.....
.....ACDDDEEDDDCBCCCCCCCCA.....
.....ACCDDDDDDDCCBBCCCCCA......
......ABCCDDDCCCCBBABCCCA......
......AEDA.AAAAAAAA..ADCA......
.......AA.............AA.......
"""), (9, 20, """
............xyyx..
.........AAAxvyx..
.......AAEFFDxx...
.....AAEFFFEEDA...
....AEFFFFEEDDA...
...AEFFFFEEDDCA...
..AEFFFFEEDDCA....
..AEFFFEEDDCCA....
.AEFFFEEDDDCA.....
.AEFFEEDDDCCA.....
.AEFFEEDDDCA......
.AEFEEDDDCCA......
.AEFEEDDDCA.......
.AEEEEDDCCA.......
.AEEEDDDCA........
.AEEEDDDCA........
.AEEEDDCCA........
.AEEDDDCA.........
.AEEDDDCA.........
.ADEDDCCA.........
..AEDDCA..........
..ADEDCA..........
..ADDDA...........
...ADCA...........
...ADA............
....A.............
""")],
 'W': [(34, 17, """
...AAAA
.AAEFEDAA
AEDEFFEDCA
AEEFFEEDDCA
ABDEFFEEDCA
.ABDEFFEDDCA
..ACDEFEEDCA
...ADEFEDDCA
...ADEFEDDCA
..ACDEEEDDCA
....AEFEDDCA
....AEFEDDCA
....AEEEDDCA
....AEEDDCA
....AEEDDCA
.....AEDDCA
.....AEDDCA
.....AEDCA
.....AEDCA
......ADCA
......ACA
.......A
"""), (17, 37, """
..oo3321oooo....
...o43UUTTTRo...
..o433UTTRTTRo..
.o433UTTRTTTRo..
.oUTUTTRTTTRRo..
oUTTTRTTTRTTRo..
oUTTRTTTRTTRo...
.oUTTTRTTTRQo...
..oUUTTRTTTRRo..
.oUTU43333332o..
.oUTKkkkkkkkko..
..oTkMMMkJJJkHo.
..oNMMMMkJJJkHo.
..oNMMMMkJJJkHo.
..oNMMMMHoHHGo..
...oNMMMHoHHGo..
...oNMMMHoHGGo..
...oNMMHo.oHGo..
...oNMMHo.oHHGo.
..oNMMMHo.oHHGo.
..oHHHHHo.oHGGo.
...oZYYXo.oXXWo.
..oZYYYXo.oXXWo.
.oZZYYYXooXXXWo.
ooooooooooooooo.
"""), (10, 38, """
.................UUo
................QUUTo
................QUTRo
................QUTRo
...............QUTTRo
...............QUTRo
...............QUUTo
...........oooQRRRQo
........aaoJJJ23332
....aaaaefoJk23322
.aaaeffffaoJk23322
aeffffffeaoJo332oo
aefffeeeeaoJo322oo
aeaaeaaeaa.oJoooo
aa.aa.aa....oooo
"""), 'HEAD', (17, 25, """
.CBB..
......
......
......
.....2
......
......
..2...
"""), (14, 15, """
........AAAAAAAAA..........
......AAEEFFFEEDDAAA.......
....AEEEFFFEEDDCDDDCA......
...AEDvvyyyyyyyyEDDDCA.....
..AyvvyyyyyyyyyyyyyyxxA....
..xyyyyEFFEEDDDEyyyyyyx....
...AEEFFEEDDCDDEEEDDDCA....
....BEEFFEEDDCDDEEDDDCA....
.....BDEFFEEDDCDDEDDDCA....
......BDEFEEDDCDDEEDDCA....
........BDEEEDCCDDEDDCA....
.........BDEEEDDCDDEDCA....
..........BDEEDDCDDEDCA....
..........BDEEDDCDDDCA.....
..........BDEEDDCCDDCA.....
..........BDDEEDCDDDCA.....
..........BDEEDDCDDCA......
..........BDEEDCDDCA.......
.........BCDEEDDCCA........
.........BCDEEDDAA.........
.........BCDEEAA...........
.........ACDEA.............
..........AAA..............
""")]}
WALK['nell'] = {'shoe': (5, 'H'), 'arm': 'rolled',
    'S': ['tail:8', 'body:14', 'L!', 'R!', 'head', 'head', 'head'], 'N': ['body:14', 'L!', 'R!', 'head', 'head', 'tail:8'],
    'E': ['tail:7', 'carry', 'body:14', 'near!', 'head', 'head', 'head'], 'W': ['tail:7', 'body:14', 'near!', 'head', 'head', 'head'],
    'calm': 'SNW', 'swing': {'E': {'fwd2': 'fwd1'}}}
_SAW = """
.oooo..........
oJJJJJaaa......
oJJJJJaffeaaa..
oJJJJJaeffffeaa
oJJJJJaefffffea
.oJJJoaaeeeeefa
..ooo..aaeaaeaa
........aa.aa.a
"""
_SAW_N = """
..........oooo.
......aaaJJJJJo
..aaaeffaJJJJJo
aaeffffeaJJJJJo
aefffffeaJJJJJo
aefeeeeaaoJJJo.
aaeaaeaa..ooo..
a.aa.aa........
"""
_SAW_W = """
...........ooooo...
........aaoJJJJJo..
....aaaaefoJkkkJJo.
.aaaeffffaoJk..kJo.
aeffffffeaoJk..kJo.
aefffeeeeaoJJkkJJo.
aeaaeaaeaa.oJJJJo..
aa.aa.aa....oooo...
"""
HOLD['nell'] = {'S': ('R', -3, -2, _SAW), 'N': ('L', -11, -2, _SAW_N), 'W': ('near', -14, -5, _SAW_W)}

# ---- IDA --------------------------------------------------------------------------------------------------------------------------
NW['ida'] = {
 'N': [(10, 38, """
....oqq
...oqnn
..oqnnm
.oqnnmo
.oqnnmo
oqnnmo.
oqnnmo.
oqnnmooo
oqnnmU44
.omnnT332
..ooooo22
.......oo
"""), (15, 37, """
.oooooo22221oooooo..
.oqqnnnURRRTnnnmmo..
.oqnnnnnTTTnnnnnmo..
..oqnnnnnnnnnnnmo...
..oqnnnnnnnnnnnmo...
..oqnnnnnnnnnnmlo...
..oqnnnnnnnnnmmlo...
..oqnnnnnnnnnmmlo...
..oqnnnnnnnnnmmlo...
..oqnnnnnnnnnmmlo...
...outttuuutttsro...
..oqnnnnuutssnnmlo..
..oqnnnnutnssnnmlo..
.oqnnnmnutnnssnmlo..
oqnnnmnnutnnsmnmlo..
oqnnnmnnnnnnnmnmlo..
oqnnmnnnnnnnnnmnlo..
oqnnmnnnnnnnnnmnlo..
oqnnmnnnnnnnnnmnlo..
ollllllllllllllllo..
...oNMHo..oNMHo.....
...oNMHo..oNMHo.....
..oZYYXo..oZYYXo....
..oYYYXo..oYYYXo....
..oooooo..oooooo....
"""), 'SR_EASY', 'HEAD', (9, 15, """
...........AAAAAAAAAA..........
........AAAEFFEEDDDDDAAA.......
.....AAEFFFEEDCDDEEEEDDDAA.....
....AEFFFFEEDCDDEEEEDDDDDCA....
...AEFFFFEEDDCDDEEEDDDDEDDCA...
...AEFFFEEDDCCDDDEEDDDDEEDCA...
..AEFFFFEEDDCDDDDEEEDDDDEEDCA..
..AEFFFEEDDCCDDDDDEEDDDDEEDCA..
.AEFFFEEDDDCDDDDDDEEEDDCDEEDCA.
.AEFFEEDDDCCDDDEDDDEEDDCCDEDCA.
.AEFEEEDDDCDDDDEEDDEEEDDCDEDCA.
AEEFEEDDDCCDDDDEEDDDEEDDCCDEDCA
AEEEEEDDDCDDDDDDEEDDEEEDDCDEDCA
AEEEEDDDCCDDEDDDEEDDDEEDDCCDDCA
AEEEEDDDCDDDEDDDDEEDDEEDDDCDDCA
ADEEEDDCCDDEEDCDDDEEDDEEDCDDCCA
AEDEDDDCDDDEEDCDDDEEDCDEDCCDCEA
AEEDDDCCDDEEDCACDDEEDCDDDCCCEDA
AFEEDCDACDEEDCACDDEEDCACDDCEEDA
.ADEEEDA.ACDDCA.ACDDCA.ADEEEDA.
..AACCA...AAAA...AAAA...ACCAA..
....AA..................AA.....
"""), (32, 21, """
.99.
9889
8KK7
7887
.77.
""")],
 'W': [(15, 37, """
....oo3321oooo......
.....o33UUqnnmo.....
....oUTUqqnnnnmo....
....oqnTqnnnnnmo....
...oqnnnnnnnnnmo....
..oqnnnnnnnnnmlo....
.oqnnnnnnnnnnmlo....
..oqnnnnnnnnmlo.....
...oqnnnnnnnnmo.....
...oqnnnnnnnnmo.....
...outttttttttso....
...ouuttsnmnnnmlo...
..ouuuttsnmnnnmlo...
..ouuuttsnmnnnmlo...
.ouutttttsnnmnnmlo..
.ouutsttsnnnmnnmlo..
ouuutsttsnnnmnnmlo..
ossssssssnnnmnnmlo..
oqnnnnmnnnnnmnnmlo..
ollllllllllllllllo..
....oNMHooHHGo......
....oNMHo.oHGo......
....oZYYXooXXWo.....
...oZZYYXoXXXWo.....
...oooooooooooo.....
"""), (12, 39, """
..ooooo
.oexyyo
.oexyyo
.oexKyo
.oexKKo
.oexKyo
.oexyyo
.oexxxo
.oooooo
"""), 'W_IN', 'HEAD', 'AGE', (19, 27, """
AAA
"""), (14, 15, """
........AAAAAAAAA..........
......AAEEFFFEEDDDAAA......
....AEEFFFEEDDCDDEDDAA.....
...AEFFFEEDDCCDDEEEDDCA....
..AEEFFEEDDCCDDEEEEDDDCA...
..AEFFEEDDCCDDEEEEDDDDDCA..
...ADEEFFEEDDCCDDEEEDDDCA..
.....BDEEFEEDDCCDDEEEDDDCA.
.......BDEEEEDDCCDDEEEDDCA.
........BDEEEEDDCCDDEEDDCA.
.........BDEEEDDCCDDEEDDCA.
..........BDEEEDDCCDEEDDCA.
..........BDEEEDDCCDDEEDDCA
..........BDDEEEDDCCDDEDDCA
..........BDDEEEDDCCDDEEDCA
..........BDDEEEDDCCDDEEDCA
..........BDEEEEDDCCDDEFECA
..........BDEEDCCDDEEFFEDCA
..........BDEEDDDEEFFFEDCA.
..........ADEEEEFFFEEEDCA..
...........ADDEEEEEEDCAA...
............AAAAAAAAAA.....
""")]}
WALK['ida'] = {'shoe': (3, None), 'arm': 'long', 'skirt': 19, 'swing': {'E': {'fwd2': 'fwd1'}},
    'S': ['body:20', 'L', 'hold', 'hold', 'head', 'head', 'eyes', 'hair:18', 'head'], 'N': ['hold', 'body:20', 'R', 'head', 'hair:18', 'head'],
    'E': ['body:20', 'hold', 'near', 'head', 'head', 'eyes', 'hair:18', 'head'], 'W': ['body:20', 'hold', 'hold', 'head', 'head', 'eyes', 'hair:18']}

# ---- ORLA -------------------------------------------------------------------------------------------------------------------------
NW['orla'] = {
 'N': [(16, 41, """
...55...555.5
..5675.56758675
..67665666566765
..66666665666665
aaaaaaaaaaaaaaaaa
aeddeddeddeddedca
addcddcddcddcddca
.aeddeddeddeddca
.addcddcddcddcca
..aaaaaaaaaaaaa
"""), (11, 38, """
...oqq
..oqnn
.oqnnm
.oqnmo
oqnnmo
oqnnmo
oUTTRo
o443oo
.o4433oo
..o3332o
...ooooo
"""), (30, 38, """
.nmo
.nnmo
.onnmo
..onnmo
..onnmo
..onnmo
..oUTRo
.oo332o
o3332o
o332o
oooo
"""), (15, 37, """
.oooooo22221oooooo..
.oqqnutmnnnnmtsnmo..
.oqnnnutmnnmtsnnmo..
..oqnnnutmmtsnnmo...
..oqnnnnuttsnnnmo...
..oqnnnntustnnmlo...
..oqnnnutmmtsnnmo...
..oqnnutmnnmtssmo...
..oquutmnnnnmttso...
..oquutmnnnnmttso...
...outtttttttsro....
..oqnnnnuutssnnmlo..
..oqnnnnutnssnnmlo..
.oqnnnmnutnnssnmlo..
oqnnnmnnnnnnnmnmlo..
oqnnnmnnnnnnnmnmlo..
oqnnmnnnnnnnnnmnlo..
oqnnmnnnnnnnnnmnlo..
ollllllllllllllllo..
...oNMHo..oNMHo.....
...oNMHo..oNMHo.....
...oNMHo..oNMHo.....
..oZYYXo..oZYYXo....
..oYYYXo..oYYYXo....
..oooooo..oooooo....
"""), 'HEAD', (9, 14, """
...........xxxxxxxxx...........
........xxxvvvvyyyyyxxx........
......xxvvvvvvyyyyyyyyVxx......
....xxvvvvvvyyyyyyyyyyyVVx.....
...xxvvvvvyyyyyyyVyyyyyyVVx....
...xvvvvyyyyyyyyVVyyyyyyyVVx...
...xvvyyyyyyyyyVVyyyyyyyVVVx...
..AExvyyyyyyyyVVyyyyyyyVVVxDA..
..AEExvyyyyyyVVyyyyyyyVVVxDDCA.
..AEEDxyyyyyVVyyyyyyyVVVxEDDCA.
.AEFEDDxyyyVVyyyyyyVVVVxEEDDCA.
.AEFEDDCxyyVyyyyyyVVVVxEEEDCCA.
.AEFEDDCCxyVyyyyyVVVVxDEEEDCCA.
.AEEEDDCCDxVyyyyVVVVxDDEEDDCCA.
.AEEEDDCCDDxxVVVVVxxDDEEEDDCA..
..AEEDDDCCDDDxVxVxDDCDEEDDCCA..
..AEEEDDCCDDxvyxVyxCCDEEDDCA...
...AEEDDDCCxvyyxVyyxCDEDDCCA...
...AAEEDDCCxyyxxxVyxCDDDCAA....
.....AAEDDCCxx.A.xxCCDCAA......
.......AAAAAA.....AAAA.........
""")],
 'W': [(15, 37, """
....oo3321oooo......
.....o33UUqnnmo.....
....oUUTTmqnnnmo....
....ouuttmqnnnmo....
...ouutttmqnnnmo....
..ouuuttsmqnnnmo....
.ouuuuttsmqnnmo.....
..ouuuttsmqnnmo.....
....ouuutmqnnmo.....
....ouuutmqnnmo.....
...outttttttsro.....
...ouuttsnmnnnmlo...
..ouuuttsnmnnnmlo...
..ouuuttsnmnnnmlo...
.ouutttttsnnmnnmlo..
.ouutsttsnnnmnnmlo..
ouuutsttsnnnmnnmlo..
ossssssssnnnmnnmlo..
ollllllllllllllllo..
....oNMHooHHGo......
....oNMHooHHGo......
....oNMHo.oHGo......
....oZYYXooXXWo.....
...oZZYYXoXXXWo.....
...oooooooooooo.....
"""), (11, 40, """
...555.55
.567567665
.566656665
aaaaaaaaaaa
aeddeddedca
addcddcddca
.aeddeddca
.addcddcca
..aaaaaaa
"""), (19, 38, """
........oqqo
.......lqnnmo
.......lqnnmo
.......lqnnmo
.......lqnnmo
.......lqnnmo
.......lUTTRo
.....11443o
.111144332o
o443333332o
o3333322oo
.ooooooo
"""), 'HEAD', 'OLD', (19, 28, """
AAA.
igwA
jj.3
"""), (14, 14, """
........xxxxxxxxx
......xxvvvvyyyyyxxx
....xxvvvvvvyyyyyyyVxx
...xvvvvvvyyyyyyyyyyVVx
..xvvvvvyyyyyyVyyyyyyVVx
..xvvvyyyyyyyVVyyyyyyVVVx
.xvvvyyyyyyyyVVyyyyyyVVVx
.xxxxxxxxvyyyyyVVyyyyyVVVx
..ADEEEEDxxvyyyyVVyyyyVVVx
......BCDEDxvyyyyVVyyyVVVx
........BDEDxvyyyVVyyyVVVx
........BDEEDxvyyyVVyyVVVx
........BDEEEDxvyyVVyyVVVx
.........BDDEEEDxvyyVVVVx
.........BDDEEEDDxvyyVVVx
..........BDDEEEDDxvVVxxx
..........BCDDEEEDDDxVVx.x
..........BCDDEEEDDAxxvxxyx
..........BCDDDEEEDAxxxyyyx
..........BCDDDEEDAAxyxyyx
..........BCDDEEDAAxyyxxx
.........ACDDEDAA..xyxyx
..........AAAAA....xx.xx
""")]}
WALK['orla'] = {'shoe': (3, None), 'arm': 'long', 'skirt': 18,
    'S': ['body:19', 'hold', 'hold', 'hold', 'head', 'head', 'eyes', 'hair:18'], 'N': ['hold', 'hold', 'hold', 'body:19', 'head', 'hair:18'],
    'E': ['body:19', 'hold', 'hold', 'head', 'head', 'eyes', 'hair:18'], 'W': ['body:19', 'hold', 'hold', 'head', 'head', 'eyes', 'hair:18']}

# ---- AGNES ------------------------------------------------------------------------------------------------------------------------
NW['agnes'] = {
 'N': [(13, 40, """
......ooo2222ooo......
....ooqnnnnnnnnnmoo...
...oqqnnnnmnnnnnnnmo..
..oqnnnqnnnmnnnnqnnmo.
..oqnnqmnnnnnnnmqnnmo.
.oqnnnnqmnnnnnmqnnnnmo
.oqnnnnnqmnnnmqnnnnnmo
.oqnnnnnnqmnmqnnnnnmlo
.oqnnnnnnnqmqnnnnnnmlo
.oqmnnnnnnnqnnnnnnmmlo
.ooommnnnnnnnnnnmmlooo
.oNNoommnnnnnnmmlooHGo
.oNNMMoommnnmmlooMMHGo
..oNNMMMoommlooMMHGo..
..oNNMMHMMooMMMHMHGo..
..oNMMMHMMMMMMHMMHGo..
.oNNMMHMMMMMMMHMMMHGo.
.oNMMMHMMMMMMMMHMMHGo.
.oGGGGGGGGGGGGGGGGGGo.
....oZYYXo.oZYYXo.....
....oYYYXo.oYYYXo.....
....oooooo.oooooo.....
"""), ('HEAD', 0, 5), (12, 14, """
.........AAAAAAA
.......AAEFFEDDDAA
......AEFFFEEDDCDCA
......AEFFEEDDCDDCA
......ACEEDDCDDDCCA
.......ACCDDDDCCCA
.....AAAxyyyyyyyxAAA
....AEFFEDDCDDEEDDDCA
...AEFFEDDCDDEDDCDEDCA
..AEFFEEDCDDDEDDDCDEDCA
..AEFFEDDCDDEEDDDCDEDCA
.AEFFEEDDCDDEEEDDCDDEDCA
AEEFFEDDCCDDEEDDDCDDEDCA
AEEFFEDDCDDDEEDDDCCDEDCA
AEEFEEDDCDDDEEDDDDCDEDCA
AEEFEDDCCDDDEEDDDDCDDDCA
AEEFEDDCDDDDEDDDDDCCDDCA
AEEEEDDCDDDDEDDDDDDCDDCA
AEEEDDCCDDDDDDDDDDDCDDCA
AEEDDDCDDDDDDDDDDDDCCDCA
AECDDCCDDDCDDDDCDDDDCCCA
.ACCDCDDDCCDDDDCCDDCCCA
...ACCDDDCDDDDDCDDCCCA
....AAACCDDCDDDCCCAA
.......AAACCCCCAAA
..........AAAAA
""")],
 'W': [(17, 40, """
.......oooooo....
.....oonnqqnnoo..
...oonnnnnnnnnmo.
..oUUnnnnmqnnnmo.
.oqnKnnnnnmqnnmo.
.oqnnnnnnnnmqnmo.
.oqmnnnnnnnmqnmo.
oqnnnnnnnnmqnnmlo
.oqnnnnnmmqnnnmlo
oo443ooqqnnnnnmlo
.o44332omqnnnnmlo
..o3322oooommmoo.
..oooNNMMHMMMMHo.
.oNNMMMMHMMMMMHo.
.oNMMMMMHMMMMMHo.
oNNMMMMMMHMMMMHHo
oNMMMMMMMHMMMMHHo
oNMMMMMMMMHMMMHHo
oGGGGGGGGGGGGGGGo
..oZYYXo.oXXo....
.oZZYYXo.oXXXo...
.ooooooo.ooooo...
"""), ('HEAD', -1, 5), ('OLD', -1, 5), (18, 33, """
AAA.
igwA
jj.3
"""), (15, 34, """
.....OOO
O...O
.OOO
"""), (12, 14, """
...........AAAAAA
.........AAEEEFFCAA
........AEEDDEEFFFCA
........AEECDDEEFFCA
........AEEDCDDDEECA
.........AEECDDDCCA
........AAAxyyyyyxAA
......AAEEDDCDDEFFCAA
.....AEEDEDDCDDEEFFFCA
....AEEDDEEDCCDDEEFFFCA
....AEEDDEEDDCCDDEEFFCA
.....EEDDDEEDDCDDEEFFCA
......EEDDDEEDCCDDEFFCA
.......EEDDEEDDCDDEFFCA
........EEDDEEDCDDEEFCA
.........EEDDEDCCDDEFCA
..........EEDEDDCDDEFCA
..........EEDDEDCDDEECA
..........EEDDEDCCDDECA
..........EECDDDDCDDECA
..........EECDDDDCDDECA
...........EECDDDCDDCA
...........AEECDDCDDCA
............AAEECDCAA
..............AAAAA
""")]}
WALK['agnes'] = {'short': True, 'shoe': (9, None), 'arm': 'long', 'skirt': 18, 'folded': True, 'under': 'boots',
    'S': ['body:19', 'head', 'head', 'eyes', 'head', 'head', 'head'], 'N': ['body:19', 'head', 'head'],
    'E': ['body:19', 'head', 'head', 'eyes', 'head', 'head'], 'W': ['body:19', 'head', 'head', 'eyes', 'head', 'head']}

# ---- TESS -------------------------------------------------------------------------------------------------------------------------
NW['tess'] = {
 'N': [(14, 37, """
..oooooo22221oooooo.
..oqqnnnUTTTRnnnmmo.
..oqnnnnnTTTnnnnnmo.
...oqnnnnnnnnnnnmo..
...oqnnnnnnnnnnnmo..
...oqnnnnnnnnnnmlo..
....oqnnnnnnnnmlo...
.....oqnnnnnnmlo....
.....oqnnnnnnmlo....
....okkkkkkkkkkko...
...oqnnnnmnnnnmmlo..
..oqnnnnmnnnnmnmmlo.
.oqnnnnnmnnnnmnmmlo.
.oqnnnnmnnnnnmnmmlo.
..oqnnnmnnnnnnmnmlo.
..oqnnmnnnnnnnmnmlo.
oqnnnnmnnnnnnnmnmlo.
oqnnnmnnnnnnnnnmnlo.
.olllllllllllllllo..
....oNMHo.oNMHo.....
....oNMHo.oNMHo.....
....oZYXo.oZYXo.....
...oZYYXo.oZYYXo....
...oYYYXo.oYYYXo....
...oooooo.oooooo....
"""), (11, 50, """
...676
..6...6
.6.555.6
.577665.
66666666
.5yzzyr5
.5yzzyr5
.5ryyrr5
66666666
.555555.
"""), 'SL_EASY', 'SR_EASY', 'HEAD', (9, 15, """
...........AAAAAAAAA
........AAAEEFFFEEDDAAA
......AAEFFFFFEEDDDDDDDCAA
.....AEFFFFFFEEDDDDDDDDDCA
....AEFFFFFFEEEDDDDCDDDDDCA
...AEFFFFFFEEDcdDDCCDDDDDDCA
...AEFFFFFEEDDcdDDCBCDDEEDCA
..AEFFFFFEEDDcdDDDCBCDDEEDCA
..AEFFFFEEDDcdDDDDCBCDDEEDCA
..AEFFFFEEDcdDDDDDCBDDEEEDCA
..AEFFFEEDDcdDDDDDCBDDEEEDCA
.AEFFFFEEDcdDDDDDCBCDEEEEDCA
.AEFFFEEDDcdDDDDDCBCDEEEDDCA
.AEFFFEEDcdDDDDDCBCDDEEEDDCA
.AEFFFEEDcdDDDDDCBCDDEEDDCCA
.AEFFEEDDcDDDDDCBCDDDEDDDCCA
.AEFFEEDDDDDDDDCBCDDDDDDCCA
.AEFFEEDDDDDDDCBCDDDDDDCCCA
.AEFFEEDDDDDDCBCDDDDDDCCCA
.AEFEEEDDDDDCBCDDDDDCCCCA
AEEFFEEDDDDCBCCCDDCCCCCAA
AEFFFEEDDDCAAACCCCCCAAA
AEFFFEEDDDCA.AAAAAAAA
.AEFFFEEDDCA
.AEFFEEDDDCA
.AEFFEEDDCA
.AEFEEEDDCA
.AEFEEDDCA
.AEEEEDDCA
.AEEEDDCA
..AEEDDCA
...AEDCA
....AAA
""")],
 'W': [(14, 37, """
.....oo3321oooo.....
......o33TUqnnmo....
......oUTTqnnnnmo...
.....oqnnnnnnnnmo...
....oqnnnnnnnnnmo...
...oqnnnnnnnnnmlo...
...oqnnnnnnnnnmlo...
....oqnnnnnnnmlo....
.....oqnnnnnnnmo....
.....oKJkkkkkkkko...
....oqnJKnnnnnmmlo..
....oqnJnnmnnnnmmlo.
...oqnKJKnmnnnnmmlo.
...oqnJnJnnmnnnmmlo.
..oqnnnKnnnmnnnnmlo.
..oqnnnmnnnnmnnnmlo.
.oqnnmnnnnnnnmnnmlo.
oqnnnmnnnnnnnnmnmlo.
.olllllllllllllllo..
.....oNMHo.oHGo.....
.....oNMHo.oHGo.....
.....oZYXoooXXo.....
.....oZYYXooXXWo....
....oZZYYXoXXXWo....
....oooooooooooo....
"""), (23, 50, """
...676
..6...6
.6.555.6
.577665.
66666666
.5yzzyr5
.5yzzyr5
.5ryyrr5
66666666
.555555.
"""), 'W_EASY', 'HEAD', 'BROW', (14, 15, """
........AAAAAAAAA
......AAEEFFFEEDDAAA
....AEEFFFEEDDCDDEDDAA
...AEEdcDEEFFFEEDDDEDCA
..AEDdcDEdcDEEFFEEDDDDCA
..ADDdcDEdcDDEEFFEEDDDDCA
...ADDdcDEdcDDEEFFEEDDDCA
.....BDdcDEdcDDCDDEEFEEDCA
.......BDdcEEdcDDCDEEFEDCA
........BDdDEEdcDCDDEEEDCA
.........BDdDEEcDCDDEEEDCA
..........BDDEEDDCCDDEEDCA
..........BDDEEDDCCDDEEDCA
..........BDDEEEDDCCDEEDCA
..........BCDDEEDDCCDDDCA
..........BDDDEEDDCCDDDCA
..........BDDEEEDDCCDDDCA
..........BDDEEDDCCDDDDCA
..........BDEEDDCCDDDDCA
..........BDDDCCDDDDDCA
...........BCCDDDDDCAA
............ADDDAAAA
.............AAA
"""), (20, 33, """
.AEFEEDDCA
AEFFEEDDCA
AEFFEEDDDCA
AEFFFEEDDCA
AEEFFEEDDCA
.AEFFEEDDCA
.AEEFFEEDCA
..AEFFEEDCA
..AEEFEEDCA
...AEFEEDCA
...AEEEDDCA
....AEEDCA
....AEDDCA
.....ADCA
......AA
""")]}
WALK['tess'] = {'shoe': (3, None), 'arm': 'long', 'skirt': 18, 'calm': 'SNW', 'reach': -1, 'swing': {'E': {'fwd2': 'fwd1'}},
    'S': ['body:19', 'L', 'drop', 'R', 'head', 'head', 'eyes', 'hair:22'], 'N': ['body:19', 'drop', 'L', 'R', 'head', 'hair:22'],
    'free': 'E', 'E': ['body:19', 'carry', 'carry', 'head', 'head', 'hair:18'], 'W': ['body:19', 'drop', 'near', 'head', 'head', 'hair:18', 'hair:9']}
_LANTERN = NW['tess']['N'][1][2]
HOLD['tess'] = {'S': ('R', -4, 0, _LANTERN), 'N': ('L', -4, 0, _LANTERN), 'W': ('near', -4, 0, _LANTERN)}

# ---- IRIS -----------------------------------------------------------------------------------------------------------
NW['iris'] = {
    'N': [(16, 37, """
oooooo22221oooooo.
oqqnnnmmmmmnnnmmo.
oqnnnnyyyyynnnnmo.
.oqnnnnnnnnnnnmo..
.oqnnnnnnnnnnnmo..
.oqnnnnnmnnnnmlo..
..oqnnnnmnnnmlo...
..oqnnnnmnnnmlo...
..oqnnnnmnnnmlo...
..oqnnnnmnnnnmo...
.oqnnnnnmnnnnmlo..
.oqnnnnnmnnnnmlo..
.oqnnnnnmnnnnmlo..
ommmmmmmmmmmmmmlo.
.oNMMMMHMMMHMMMo..
oNNNMMMHMMMHMMMHo.
oNNNMMMHMMMHMMMHo.
oNNMMMHMMMMMHMMHo.
oGGGGGGGGGGGGGGGo.
..o332o..o332o....
..o332o..o332o....
..o322o..o322o....
.oZYYXo..oZYYXo...
.oYYYXo..oYYYXo...
.oooooo..oooooo...
"""), 'SL_AKIMBO', 'SR_EASY', (31, 45, """
.dfd.
dfffd
ffyff
dfffd
.dxd.
"""), 'HEAD', (9, 15, """
...........AAAAAAAAA............
........AAAEFFFFEEDDAAA.........
......AAEFFFFFEEEDDDDDDAA.......
.....AEFFFFFFEEEDDDDDDDDCA......
....AEFFFFFFEEEDDDCDDDEDDCA.....
...AEFFFFFFEEEDDDCCDDEEEDDCA....
...AEFFFFFEEEEDDDCDDDEEEDDCA....
..AEFFFFFEEEEDDDCCDDEEEDDDDCA...
..AEFFFFEEEEDDDDCDDDEEEDDCDCA...
..AEFFFEEEEDDDDCCDDEEEEDDCDCA...
..AEEFFEEEEDDDDCDDDEEEDDCCDCA...
..AEEEEEEEDDDDDCBDDEEEDDCDDCA...
..ADEEEEEEDDDDDCBCDDEEEDDCCCA...
..ACDEEEEEEDDDDDCBCDEEEDDDCCA...
...ADDEEEEEEDDDDCCBCDDEEDDDCA...
...ACDDEEEEEEDDDDCCBCDDEEDDCA...
..ADCDDDEEEEEEDDDDCCBCDDEEDCA...
..AEDCDDDEEEEEEDDDDCCBCDDEDDCA..
.AEEDCCDDDEEEEEDDDDDCCBCDDDDCCA.
.AEEDDCCDDDEEEEEDDDDDCCCDDDDECA.
AEEDDDCACCDDDEEEEDDDDDCCACDDDDEA
AEDDCCAACDDDDEEEDDCDDDDCAACCDDDA
AEDAAA..ACDDAACDDCAACDDCA.AAACDA
.AA......AAA..ACCA..AAAA.....AA.
...............AA...............
""")],
    'W': [(16, 37, """
...oo3321oooooo...
...o433Uyqnnnmo...
..o4433Uyqnnnmo...
..o433UTyqnnnmo...
.oUUTTTRyqnnnmo...
.oUUTTTRyqnnnmo...
.oUTTTTRvqnnmo....
..oUTTTRyqnnmo....
...oUTTRyqnnmo....
...oUTTRvqnnnmo...
..oUTTTRmqnnnmo...
..oNMMMHmqnnnnmo..
..oNMMMMmqnnnnmo..
..oNMMMMmmmmmmmoo.
..oNNMMMMHMMMMHo..
.oNNMMMMHMMMHHGo..
.oNNMMMMMHMMMHHGo.
oNNMMMMMMHMMMHGo..
oGGGGGGGGGGGGGGo..
...o332oo322o.....
...o332oo322o.....
...o332o.o22o.....
...oZYYXooXXWo....
..oZYYYXoXXXWo....
..oooooooooooo....
"""), 'W_AKIMBO', 'HEAD', (14, 15, """
........AAAAAAAAA..........
......AAEEFFFEEDDAAA.......
....ACDEEFFFEEDDCDDDAA.....
...ACDEEFFFEEDDCDDDEEDA....
..ACDDEEFEEEDDCCDDEEEDCA...
..ACDDDEEFEEEDDCCDDEEDDCA..
.ACDDCDDEEEEEDDCCDDEEEDCA..
.ADDCBCCDDEEEEDDCCDDEEDDCA.
.ADDB..BCDDEEEDDCCDDEEDDCA.
.ADB....BCDDEEEDDCCDDEDDCA.
.AB.....BCDDEEEEDCCDDDEDCA.
.........BCDDEEEDDCCDDDDCA.
.........BCDDDEEEDCCDDDDCA.
..........BCDDDEEDDCCDDDCA.
..........BCDDDEEEDCCDDDCA.
..........BCCDDDEEDCCDDCCA.
..........BCDDDEEDCCDDDCCA.
..........BCDDEEEDCCDDCCA..
.........BCDDDEEDCCDDDCCA..
.........BCDDEEDDCCDDDECCA.
.........ACDEEEDDCCCDDDDCCA
........ACDDEEDDCCCDDDCCDEA
........ACDEEDDCACCDDCAADEA
.........ACDDDCA.ACDCA..AA.
.........ACCAAA...AAA......
..........AA...............
""")]}
WALK['iris'] = {'shoe': (3, None), 'arm': 'long', 'skirt': 18, 'under': 'bare', 'swing': {'E': {'fwd2': 'fwd1'}},
    'S': ['body:19', 'L', 'drop', 'R!', 'head', 'hair:18'], 'N': ['body:19', 'L!', 'R', 'drop', 'head', 'hair:18'],
    'E': ['body:19', 'near', 'drop', 'head', 'hair:19'], 'W': ['body:19', 'near!', 'head', 'hair:19']}
_CORSAGE = NW['iris']['N'][3][2]
HOLD['iris'] = {'S': ('L', -4, -5, _CORSAGE, 'over'), 'N': ('R', -2, -5, _CORSAGE, 'over'), 'E': ('near', -3, -5, _CORSAGE, 'over')}

# ---- CORA -----------------------------------------------------------------------------------------------------------
NW['cora'] = {
    'N': [(10, 38, """
....oqq
...oqnn
..oqnnm
.oqnnmo
.oqnnmo
oqnnmo.
oqnnmo.
oqnnmooo
oqnnmU44
.omnnT332
..ooooo22
.......oo
"""), (15, 37, """
.oooooo22221oooooo...
.oqqnnnUUTTRnnnmmo...
.oqnnnnnTTTnnnnnmo...
..oqnnnnnnnnnnnmo....
..oqnnnnnnnnnnnmo....
..oqnnnnnmnnnnmlo....
..oqnnnnnmnnnmmlo....
..oqnnnnnmnnnmmlo....
...oqnnnnmnnmmlo.....
...oqnnnnmnnmmlo.....
..okkkkkkkkkkkkko....
..oqnnnnnnnnnnmlo....
..oqnnnmnnnnmnnmlo...
..oqnnnmnnnnmnnmlo...
.oqnnnmnnnnnnmnnmlo..
.oqnnmnnnnnnnnmnmlo..
oqnnnmnnnnnnnnmnmlo..
olllllllllllllllllo..
...oNMHo..oNMHo......
...oNMHo..oNMHo......
...oNMHo..oNMHo......
...oNMHo..oNMHo......
..oZYYXo..oZYYXo.....
..oYYYXo..oYYYXo.....
..oooooo..oooooo.....
"""), 'SR_EASY', 'HEAD', (9, 10, """
............AAAAAAA
........fKAAEFFEDDCAAKJ
..........AEFEDDDDCCA
...........ACDDDCCCA
...........xyyyyyyxx
.........AAAEFFEEDDAAA
.......AAEFFFFEEDDDDDDA
......AEFFFFEEDDDCDDDDCA
.....AEFFFFEEDDDCCDDDEDCA
.....AEFFFEEDDDDCDDDEEDCA
.....AEFFEEEDDDCCDDDEEDCA
.....AEEEEEDDDDCBDDEEDDCA
.....AEEEEDDDDDCBCDDEEDCA
.....ADEEEEDDDDDCBCDEEDCA
.....ADDEEEEDDDDCCBCDDDCA
.....ADDDEEEEDDDDCCCDDDCA
.....ACDDDEEEEDDDDDCCDCCA
.....ADCDDDEEEDDDDDDCCCBA
.....ADCCDDDEEDDDDDDCCCBA
.....ACDCCDDDDEDDDDCCCCBA
.....ACCDCCDDDDDDDCCCCBBA
.......AAACCCDDDDCCCCAA
.........AAACCCCCCCAA
............AAAAAAA
""")],
    'W': [(15, 37, """
....oo3321oooooo....
....oU33TTqnnnmo....
....oUUTTqnnnnmo....
...oqnTqnnnnnnmo....
..oqnnnnnnnnnnmo....
..oqnnnnnnnnnmlo....
.oqnnnnnnnnnmlo.....
..omnnnnnnnnmlo.....
...omnnnnnnnmlo.....
...omnnnnnnnmlo.....
...oJKKkkkkkkkko....
...oqnnnnnnnnmlo....
...oqnnnnmnnnnmlo...
..oqnnnnnmnnnnmlo...
.oqnnnmnnnmnnnnmlo..
.oqnnnmnnnnmnnnmlo..
oqnnmnnnnnmnnnnmlo..
ollllllllllllllllo..
....oNMHooHHGo......
....oNMHooHHGo......
....oNMHo.oHGo......
....oNMHo.oHGo......
....oZYYXooXXWo.....
...oZYYYXoXXXWo.....
...oooooooooooo.....
"""), (12, 38, """
.ooooo
ouuuutoo
ouaaatsso
ouaaaaaso
oueeeaaso
ouaaaaaso
oueeaeaso
ouaaaaaso
oueeaaaso
ouaaaaaso
ottsaaaso
orrrsssoo
.ooooooo
"""), 'W_IN', 'HEAD', 'BROW', (15, 31, """
2.
.2
"""), 'GLASSES', (14, 10, """
............AAAAAA
........fKAAEFFEDCAAKJ
..........AEFEDDDDCA
...........ACDDDCCA
...........xyyyyyyx
......AAAAEFFEEDDAAA
....AAEFFFFEEDDDDDCCAA
..AEDDEFFFEEDDDDCDDDDCA
..AEDhDEFFFEEDDDCCDDDDCA
.AEDDCDhDEFFEEDDDCCDDDCA
.AEDCCDEhDDEFEEDDDCCDDCA
.AEDBCCDEhDDEEEDDDCCDDCA
.ADB.BCCDEhDDEEEDDDCCDCA
.AB...BCCDEhDDEEDDDCCDCA
.A.....BCCDEhDDEDDDCCDCA
........BChDEDhDEDDCCDCA
........BChDEDhDEDDCCDCA
........BChDDDDDEDDCCDCA
........BChDDDDDDDCCDCA
.........BCCDDDDDCCDDCA
.........BCCDDDDCCDDCA
..........ACDDDCCDDCA
...........ACDDDCCAA
...........ACCDCAA
............AAAA
"""), (25, 27, """
434
323
233
.2.
""")]}
WALK['cora'] = {'shoe': (3, None), 'arm': 'long', 'skirt': 17, 'swing': {'E': {'fwd2': 'fwd1'}},
    'S': ['body:18', 'L', 'hold', 'hold', 'head', 'head', 'head', 'head', 'head'], 'N': ['hold', 'body:18', 'R', 'head', 'head'],
    'E': ['body:18', 'hold', 'near', 'head', 'head', 'head', 'head', 'head', 'head'], 'W': ['body:18', 'hold', 'hold', 'head', 'head', 'head', 'head', 'head', 'head']}

# ---- MAUD -----------------------------------------------------------------------------------------------------------
NW['maud'] = {
    'N': [(16, 37, """
oooooo22221oooooo.
oqqnnnmmmmmnnnmmo.
oqnnnnnnnnnnnnnmo.
.oqnnnnnmnnnnnmo..
.oqnnnnnmnnnnnmo..
.oqnnnnnmnnnnmlo..
..oqnnnnmnnnnmo...
..oqnnnnmnnnnmo...
..oqnnnnmnnnnmlo..
..oqnnnnmnnnnmlo..
..ooookkkkkkoooo..
oNNNMMMMMMMMMHHGo.
oNNNMMMMHMMMMHHGo.
oNNNMMMHoNMMMHHGo.
..oNMMMHoNMMMHo...
..oNMMHo.oNMMHo...
..oNMMHo..oNMMHo..
..oXXXXXo.oXXXXXo.
..oZYYYXo.oZYYYXo.
..oZYYYXo.oZYYYXo.
..oZYYYXo.oZYYYXo.
..oZYYYXo.oZYYYXo.
..oZYYYXo.oZYYYXo.
..oYYYYXo.oYYYYXo.
..ooooooo.ooooooo.
"""), 'SL_AKIMBO', 'SR_AKIMBO', 'HEAD', (9, 15, """
...........AAAAAAAAA...........
........AAAEFFFFEEDDAAA........
......AAEFFFFFEEDDDDDDDAA......
.....AEFFFFFEEDDDCDDDDDDCA.....
....AEFFFFFEEDDDCCDDDDEDDCA....
....AEFFFFEEDDDDCDDDDEEDDCA....
...AvvEFFFEEDDDCCDDDDEEDDyxA...
...AxvvyyEEDDDDCDDDDDDyyyyxA...
...AExxyyyyyyyyyyyyyyyyyxxDA...
...AEFExxyyyyyyyyyyyyxxxEDCA...
..AEEFFEEExxxxxxxxxxxEEEDDCA...
..AEEFFEEEDDDDCBDDDEEEEDDCDCA..
..AEEEEEEDDDDDCBCDDDEEEDDCDCA..
..ADEEEEDEDDDDDCBCDDEEEEDCDCA..
..ADDEEEECEEDDDCCBCDDEEEDCCCA..
..ACDDEEEECEEDDDDCBCDDEEDDCCA..
...ACDDEEECCEEDDDCCBCDDEEDCCA..
...AACDDEEECBEEDDDCCBCDEEDDCA..
....AACDDDEECCEEDDDCCDDEEDDCA..
......AACDDDECCEEDDCCDDEEDDCA..
........AACCDDCCDDDCCDDEEDDCA..
..........AAAACCDDDCCDDEEDDCA..
..............AAAACCDDDEEDCA...
..................AACDDEDDCA...
....................ACDDDCA....
.....................AAAAA.....
""")],
    'W': [(16, 37, """
...oo3321oooooo...
...oU43TRqnnnmo...
...oUUTTqnnnnmo...
..oUUTTRqnnnnmo...
.oUUTTTRqnnnnmo...
.oUTTTTRqnnnnmo...
.oUTTTTRqnnnmo....
..oUTTTRqnnnmo....
...oUTTRqnnnmo....
..oUTTTRqnnnnmo...
..okKJkmqnnnnmo...
..oNMMMmmmmmmmmoo.
..oNMMMMMMMMMHHGo.
..oNMMMMMMMMMHHGo.
...oNNMMMHoHHGo...
....oNNMMHoHHGo...
....oNNMMHoHHGo...
...oXXXXXo.oXXo...
...oZYYYXo.oXXWo..
...oZYYYXo.oXXWo..
...oZYYYXo.oXXWo..
...oZYYYXo.oXXWo..
..oZYYYYXooXXXWo..
.oZZYYYYXoXXXXWo..
oooooooooooooooo..
"""), (17, 35, """
....AEDA
...AKKKA
..AEFEDA
.AEFFEDA
.AEFEEDA
.AEFEDCA
.AEEEDCA
..AEDDA.
..AEDCA.
...AEDA.
....AA..
"""), 'W_AKIMBO', 'HEAD', 'BROW', (21, 29, """
.2
2.
"""), (14, 11, """
...........................
...........................
...........................
...........................
........AAAAAAAAA..........
......AAEFFFFEEDDAAA.......
....AAEFFFFEEDDDDDDDAA.....
...AExxxxFEEDDDCDDDDDCA....
..AyxvvyyxyDDDCDDDDEEDCA...
.AxyxyyyyxyyyyyDCDDDEEDCA..
.ADExyxxyxyyyyyyyDDEEDDCA..
.ACDxyFExyxxxxyyyyyyyvDDCA.
.ACDCBEEDDCCDDExxxyyyyyvvA.
.ACB..BDDCCDDDEEDDDxxxyyvx.
.AB.....BCCDDDEEDDCCDDExxA.
.........BCDDEEEEDDCCDDDCA.
.........BCCDDEEEDDDCCDDCA.
..........BCDDEEEDDCCDDDCA.
..........BCCDEEEDDCCDDCA..
...........BCDDEEEDCDDDCA..
...........BCDEEEDDCCDDCA..
...........BCDEEDDCDDDCA...
..........BCDEEDDCCDDCCA...
.........ACDDEEDDCCDDCAA...
.........ACDDEEDDCCCAA.....
..........ACDEEDCCAA.......
...........AADDCAA.........
.............AAA...........
""")]}
WALK['maud'] = {'shoe': (7, 'X'), 'arm': 'long',
    'S': ['body:13', 'L!', 'R!', 'head', 'head', 'head', 'hair:24'], 'N': ['body:13', 'L!', 'R!', 'head', 'hair:21'],
    'E': ['body:14', 'head', 'head', 'head', 'hair:24', 'near!'], 'W': ['body:14', 'hair:4', 'near!', 'head', 'head', 'head', 'hair:21']}

# ---- DELLA ----------------------------------------------------------------------------------------------------------
NW['della'] = {
    'N': [(16, 37, """
oooooo22221oooooo...
oqqnnnmmmmmnnnmmo...
oqnnnnnnnnnnnnnmo...
.oqnnnnnnnnnnnmo....
.oqnnnnnnnnnnnmo....
.oqnnnnnnnnnnmlo....
.oqnnnnnnnnnmmlo....
.oqnnnnnnnnnmmlo....
.oqnnnnnnnnnmmlo....
.okKKkkkkkkKkkko....
.oqnnnnnnnnnnnmlo...
.oqnnnmnnnnmnnmlo...
.oqnnnmnnnnmnnmlo...
.oqnnmnnnnnnmnmlo...
.oqnnmnnnnnnmnmlo...
oqnnnmnnnnnnmnnmlo..
oqnnmnnnnnnnnmnmlo..
olllllllllllllllllo.
.oNMMHoooNMMHo......
.oNMMHo.oNMMHo......
.oNMMHo.oNMMHo......
.oNMMHo.oNMMHo......
.oZYYXo.oZYYXo......
oYYYYXo.oYYYYXo.....
ooooooo.ooooooo.....
"""), (9, 50, """
....JKKJ
..oooooooo
.outtttttso
outttKKtttso
ottttttttsso
osssssssssro
orrrrrrrrrro
.oooooooooo
"""), 'SL_EASY', 'SR_EASY', 'HEAD', (9, 15, """
...........AAAAAAAAA
........AAAEFFFDEEEDAAA
......AAEFFFFEEBDEEEDDDAA
.....AEFFFFFEEDBDDEEEDDDCA
....AEFFFFFEEDCBCDDEEEDDDCA
....AEFFFFEEDDCBCDDDEEEDDDCA
...AEFFFFEEDDCCBCCDDDEEEDDCA
...AEFFFEEDDDCCBCCDDDEEEDDDCA
...AEFFFEEDDCCDBDCCDDDEEEDDCA
...AEFFEEDDDCCDBDCCDDDEEEDDCA
...AEFEEEDDCCDDBDDCCDDDEEDDCA
...AEFEEDDDCCDDBDDCCDDDEEDDCA
...AEEEEDDCCDDCBCDDCCDDDEEDCA
...AEEEDDDCCDDCBCDDCCDDDEEDCA
...AEEEDDCCDDCCBCCDDCCDDEEDCA
...AEEDDDCCDDCBABCDDCCDDDDDCA
...ADEDDCCDDCCBABCDDCCDDDDCA
....ADDDCCDDDCCACCDDCCDDDCA
....ACDDCDDDCCA.ACDDCDDDDCA
.....ACDDDDCCA...ACDDDDDCA
......AACDCAA.....AACDCAA
.......AAAA.........AAAA
""")],
    'W': [(16, 37, """
...oo3321oooooo...
...oU43TRqnnnmo...
...oUUTTqnnnnmo...
..oUUTTRqnnnnmo...
.oUUTTTRqnnnnmo...
.oUTTTTRqnnnnmo...
oUTTTTTRqnnnmo....
.oUTTTTRqnnnmo....
..oUTTTRqnnnmo....
.oUTTTTRqnnnnmo...
..okkkkmqnnnnmo...
..oNMMHqnnnnnnmo..
..oNMMHqnnnnnnmo..
..oNMMHqnnnnnnmo..
..oNMMHqnnnnnnmo..
..oNMMHqnnnnnnnmo.
..oNMMHqnnnnnnnmo.
..oNMMllllllllllo.
...oNNMMHooHHGo...
...oNMMHo.oHHGo...
...oNMMHo.oHHGo...
...oNMMHo.oHHGo...
..oZYYXXo.oXXWo...
.oZYYYYXooXXXWo...
.oooooooooooooo...
"""), (21, 50, """
....JKKJ
..oooooooo
.outtttttso
outttKKtttso
ottttttttsso
osssssssssro
orrrrrrrrrro
.oooooooooo
"""), 'W_EASY', 'HEAD', 'AGE', 'SPECS', (14, 15, """
........AAAAAAAAA..........
......AAEFFFDEEEDAAA.......
....AEEFFEDCDEEFFEEDAA.....
...AEEFFEDDCDDEEFFEEDCA....
..AEEEFFEEDDCDDDEEFEEDCA...
..AEDDEEFEEDDCCDDDEEFEDCA..
.AEDDCDDEEEEDDCCDDDEEEDCA..
.AEDCBCCDDEEEEDDCCDDDEEDCA.
.AEDB..BCDDEEEEDDCCDDDEDCA.
.ADB....BCDDEEEEDDCCDDEDCA.
.AB.....BCDDEEEDDDCCDDDDCA.
.........BCDDEEEEDDCCDDDCA.
.........BCCDDEEEDDCCDDDCA.
..........BCDDEEEDDCCDDDCA.
..........BCDDEEEDDCCDDCA..
..........BCDDEEDDCCDDDCA..
..........BCDDEDDDCCDDCA...
..........BCDDEDDCCDDCA....
..........BCDDDCCDDCAA.....
..........ACDEDCAAAA.......
.........ADEFDCA...........
.....AEBDEFA...........
.....AFEBDEA...........
.....AEFEBDA...........
.....ADEFEBA...........
.....ABDEFEA...........
.....AEBDEA............
.....AFEBDA............
.....AEFEBA............
.....ADEFEA............
......AEDA.............
......JKKJ.............
......AEDA.............
......AEDA.............
.......AA..............
""")]}
WALK['della'] = {'shoe': (3, None), 'arm': 'long', 'skirt': 17, 'calm': 'SNW', 'reach': -1, 'swing': {'E': {'fwd2': 'fwd1'}},
    'S': ['body:18', 'L', 'drop', 'R', 'head', 'head', 'head', 'hair:20'], 'N': ['body:18', 'drop', 'L', 'R', 'head', 'hair:17'],
    'E': ['carry', 'carry', 'body:18', 'near', 'head', 'head', 'head', 'hair:24'], 'W': ['body:18', 'drop', 'near', 'head', 'head', 'head', 'hair:24']}
_BAG = NW['della']['N'][1][2]
HOLD['della'] = {'S': ('R', -5, 0, _BAG), 'N': ('L', -6, 0, _BAG), 'W': ('near', -6, 0, _BAG)}

# ---- NAN ------------------------------------------------------------------------------------------------------------
NW['nan'] = {
    'N': [(16, 37, """
oooooqnnnnmoooooo
oqqnnnnnnnnnnnmmo
oqnnnnnnnnnnnnnmo
.oqnnqmnqmnqmnmo.
.oqnnnnnnnnnnnmo.
.oqnqmnqmnqmnmmo.
..oqnnnnnnnnnmo..
..oqnqmnqmnqmmo..
..oqnnnnnnnnnmo..
..oqmqmqmqmqmmo..
.oqmqmqmqmqmqmmo.
.olllllllllllllo.
.oNNMMMMMMMMMMHo.
.oNMMMMHoNMMMMHo.
.oNMMMHo.oNMMMHo.
.oNMMMHo.oNMMMHo.
.oNMMMHo.oNMMMHo.
.oNMMMHo.oNMMMHo.
oZZZYYXo.oZZZYYXo
oXXXXXXo.oXXXXXXo
.oZYYXo...oZYYXo.
.oZYYXo...oZYYXo.
oZYYYXo...oZYYYXo
oZYYYXo...oZYYYXo
ooooooo...ooooooo
"""), (9, 37, """
.................cef
................cedc
...............cfec
..............cedc
.............cfec
............cedc
...........cfec
..........cedc
...oooooocec
..oedeedeo.c
.oefcoocdeo
.ofco..ocdo
.oeco..ocdo
.ofco..ocdo
.oeco..ocdo
.oedcoocdeo
..oddeeddo.
...oooooo..
"""), 'SL_EASY', 'SR_EASY', 'HEAD', (9, 23, """
...ACDDDCCCCCCBBBBCCCCDDDCCBA
..ADEEEDDCCCBBBBBBCCCDDDCCCBA
..AEFFEEDDDCCDBBDCCDDDEEEDDCA
..AEFEEEDDCCDDBBDDCCDDDEEDDCA
..AEFEEDDDCCDDCBDDCCDDDEEDDCA
..AEEEEDDCCDDCBBCDDCCDDDEEDCA
..AEEEDDDCCDDCBBCDDCCDDDEEDCA
..AEEEDDCCDDCCB.BCCDDCCDDEEDCA
..AEEDDDCCDDCB...BCDDCCDDDDDCA
...ADDDCCDDCCA....ACCDDCCDDDCA
....ADDDCCDDCA......ACDDCCDDCA
.....ACDDCDDCA.......ACDDCDCA
......ACDDDDCA........ACDDCA
.......AEFDCDA..........ACCA
........AFEDBDA
........AFDBEDA
........ADBFEDA
........ABFEDCA
........AFFEDBA
........AFEDCDA
........AFEDBDA
........AFDBEDA
........ADBFEDA
........ABFEDCA
........AFFEDBA
.........AEFEA
.........xyyyx
.........AEFDA
.........AEEDA
..........AEA
...........A
"""), (5, 10, """
...........rrrrrrrrrrrrrr
.........rruuuuttttttttssrr
........ruuuuttttttttttttsssr
.......ruuuutttttttttttttssssr
.......ruuuttttttttttttttssssr
.......ruuttttttttttttttsssssr
.......ruutttttttttttttssssssr
.......reeeeddeeeeeddeeeedddcr
...rrrrssssssssssssssssssssssrrrr
.rruuuuuutttttttttttttttttttssssssrr
ruuuuutttttttttttttttttttttttssssssssr
rsstttttttttttttttttttttsssssssssssssr
.rrrsssssssssssssssssssssssssssssssrrr
....rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr
""")],
    'W': [(17, 37, """
..ooqnnnmooo....
..oqnmmmnnnmo...
.oqnnnnnnnnnmo..
.oqmnqmnqmnnmo..
oqnnnnnnnnnnmo..
oqmnqmnqmnqmmo..
oqnnnnnnnnnnmo..
.oqmnqmnqmnqmo..
.oqnnnnnnnnnmo..
.oqmqmqmqmqmmo..
oqmqmqmqmqmqmo..
.olllllllllllo..
.oNMMMMMMMMHHo..
.oNMMMMMHMHHHo..
..oNMMMMHoHHGo..
...oNMMMHoHHGo..
...oNMMMHoHHGo..
...oNMMMHoHHGo..
..oZZYYXXoXXXWo.
..oXXXXXXoWWWWo.
...oZYYXooXXWo..
...oZYYXooXXWo..
..oZZYYXooXXWo..
.oZZYYYXoXXXWo..
.ooooooooooooo..
"""), (18, 39, """
.cfec
..cedc
...cfec
....cedc
.....cfec
......cedc
.......cfec
........oooooo..
.......oedeedeo.
......oefcoocdeo
......ofco..ocdo
......oeco..ocdo
......ofco..ocdo
......oeco..ocdo
......oedcoocdeo
.......oddeeddo.
........oooooo..
"""), (28, 32, """
.ADEDCA
AFCDDDA
AFBEDCA
AFEBEDA
AFEDBDA
AEEDCBA
ABFEDDA
AFCDDDA
AFBEDCA
AFEBEDA
AFEDBDA
AEEDCBA
ABFEDDA
AFCDDDA
AFBEDCA
.AEFEA
.xyyyx
.ADFEA
.AEEDA
..AEA
...A
"""), 'W_EASY', 'HEAD', 'AGE', (9, 23, """
......BBBBBCCDDDCCBBCCCDDECA
........BBBBCCDDDCCBBCCDDECA
..........BCDDEEEDDCCDDDEEDA
...........BCDDEEEDDCCDDEEDA
...........BCCDDEEDDCCDDDEDA
............BCDDDEEDDCCDDEDA
............BCDDDEEDDCCDDCA
............BCDDDEEDCCDDDCA
............BCDDDDDCCDDCCA
............BCDDDDCCDDCCA
............BCDDDCCDDCAA
.............ACDDDCAAAA
..............AAAA
"""), (7, 10, """
............rrrrrrrrrrrrr
..........rruuuutttttttssrr
.........ruuuuttttttttttsssr
........ruuuutttttttttttssssr
........ruuuttttttttttttssssr
........ruutttttttttttttssssr
........ruuttttttttttttsssssr
........reeeeddeeeeeddeeeddcr
......rrrsssssssssssssssssssrrrr
...rruuuuuttttttttttttttttttssssr
.rruuuutttttttttttttttttttttsssssr
ruuuttttttttttttttttttttttsssssssr
rrrsssssssssssssssssssssssssssrrr
...rrrrrrrrrrrrrrrrrrrrrrrrrrr
""")]}
WALK['nan'] = {'shoe': (6, 'Z'), 'arm': 'long',
    'S': ['body:14', 'hip', 'L', 'R', 'head', 'head', 'hair:12', 'head'], 'N': ['body:14', 'hip', 'L', 'R', 'head', 'hair:12', 'head'],
    'E': ['tail:8', 'body:14', 'hip', 'near', 'head', 'head', 'hair:14', 'head'], 'W': ['body:14', 'hip', 'tail:8', 'near', 'head', 'head', 'head', 'head']}

BLACK['mae'] = {'pal': dict(_TOP, **_LEGS, **_SHOES, **_METAL, l='#24212b', m='#403c4a', n='#595463', q='#9c97a8',
    **{'5': '#4a2a3c', '6': '#7d4a65', '7': '#a56d88', '8': '#c290a6', '9': '#dbb8c6'}), 'S': {7: 'SR_EASY'}}
BLACK['june'] = {'pal': dict(_COAL, I='#17151a', O='#5a5763', **_LEGS, **_SHOES, **dict(_METAL, k='#292631'), Q='#4a4654', R='#6b6778', T='#8d8999', U='#b4b0be', x='#1f1d26', y='#4a4654', f='#c2bdc8'),
    'S': {1: None, 3: None}, 'N': {1: None, 2: None}, 'E': {0: None, 1: None, 3: None}, 'W': {0: None, 3: 'W_EASY', 8: None, 9: None}}
BLACK['nell'] = {'pal': dict(_COAL, **_TOP, **_LEGS, **_SHOES, **dict(_METAL, J='#3b3844'), x='#1f1d26', y='#4a4654', v='#777384'),
    'S': {3: 'SR_EASY'}, 'N': {1: 'SL_EASY'}, 'E': {1: None}, 'W': {2: 'W_EASY'}}
_APRON = {'r': '#211f29', 's': '#353240', 't': '#4a4756', 'u': '#7d798a'}
BLACK['ida'] = {'pal': dict(_COAL, **_TOP, **_LEGS, **_SHOES, **_APRON), 'S': {8: None}, 'N': {5: None}, 'E': {7: None}}
BLACK['orla'] = {'pal': dict(_COAL, **_TOP, **_LEGS, **_SHOES, **_APRON, x='#17151c', y='#403c4a', v='#6b6778', V='#292631'),
    'S': {1: None, 2: 'SL_EASY', 3: 'SR_EASY'}, 'N': {0: None, 1: 'SL_EASY', 2: 'SR_EASY'}, 'E': {1: None, 2: 'E_EASY'}, 'W': {1: None, 2: 'W_EASY'}}
BLACK['agnes'] = {'pal': dict(_COAL, **_TOP, **_LEGS, **_SHOES, K='#c2bdc8', J='#8a8694', x='#17151c', y='#403c4a', v='#6b6778')}
BLACK['tess'] = {'pal': dict(_COAL, **_TOP, **_LEGS, **_SHOES, **_METAL), 'S': {2: None}, 'N': {1: None}, 'E': {1: None, 2: 'E_EASY'}, 'W': {1: None}}
BLACK['iris'] = {'pal': dict(_COAL, **_TOP, **_LEGS, **_SHOES, y='#6b6778', v='#403c4a'), 'S': {2: None}, 'N': {3: None}, 'E': {2: None}}
BLACK['cora'] = {'pal': dict(_COAL, **_TOP, **_LEGS, **_SHOES, **_METAL, f='#8a8694', x='#17151c', y='#403c4a'),
    'S': {2: None, 3: 'SR_EASY'}, 'N': {0: 'SL_EASY'}, 'E': {1: None}, 'W': {1: None, 2: 'W_EASY'}}
BLACK['maud'] = {'pal': dict(_COAL, **_TOP, **_LEGS, **_SHOES, **_METAL, x='#17151c', y='#403c4a', v='#6b6778', **{'5': '#403c4a'})}
BLACK['della'] = {'pal': dict(_COAL, **_TOP, **_LEGS, **_SHOES, **_METAL), 'S': {2: None}, 'N': {1: None}, 'E': {0: None, 1: None}, 'W': {1: None}}
BLACK['nan'] = {'pal': dict(_COAL, **_TOP, **_LEGS, **_SHOES, r='#121015', s='#211f29', t='#403c4a', u='#6b6778', c='#17151c', d='#292631', e='#403c4a', x='#17151c', y='#403c4a'),
    'S': {1: None}, 'N': {1: None}, 'E': {2: None}, 'W': {1: None}}

# ---- VERA -----------------------------------------------------------------------------------------------------------
NW['vera'] = {
 'N': [(15, 41, """
.ooooooooooooooo.
.oqnutnnnnntsnmo.
.oqnnutnnntsnnmo.
.oqnnnutntsnnnmo.
.oqnnnnutsnnnnmo.
..oqnnutntsnnmo..
..ooutttttttsoo..
..ovyyvyxyyyxxo..
.outtvyxvyxttsso.
.outtvyxvyxttsso.
.outttyttyxttsso.
.outttsttttsttso.
outtttsttttsttsso
outtstttttttsttso
outtstttttttsttso
orrrrrrrrrrrrrrro
...oNMHo.oNMHo...
...oZYXo.oZYXo...
...oZYXo.oZYXo...
..oZYYXo.oZYYXo..
..oooooo.oooooo..
"""), (12, 42, """
..oqqq
.oqqnn
.oqnnm
.oqnmo
.oqmo
.oqmo
.oqmo
.oUTo
.o43o
.o433o
.o332o
..ooo
"""), (28, 42, """
nnmo
nnnmo
onnmo
.onmo
.onmo
.onmo
.onmo
.oUTo
.o32o
.o332o
.o322o
..ooo
"""), ('HEAD', 0, 4), (17, 39, """
.57777766665.
5887777776665
5777777766665
.55555555555.
"""), (10, 19, """
..........AAAAAAAAA..........
.......AAAEEFFEEDDAAA........
.....AAEEFFFFEEDDDDDDAA......
....AEEFFFFEEEDDDCDDDDCA.....
...AEFFFFEEEEDDDDCDDDDDCA....
..AEEFFFEEEEDDDDCCDDDDDDCA...
..AEFFFEEEEDDDDDCDDDDEDDDCA..
.AEEFFEEEEDDDDDCCDDDDEEDDDCA.
.AEEFEEEEDDDDDDCCDDDDDEDDDCA.
.AEEEEEEDDCDDDCCCDDDDDEDDDCA.
.AEEEEEDDDCDDDCCDDDCDDEDDDCA.
.AEEEEEDDCCDDDCCDDDCDDDDDDCA.
.AEEEEDDDCCDDDCBDDDCCDDDDDCA.
.AEEEDDDDCDDDDCBDDDCCDDDDDCA.
.AEEEDDDCCDDDDCBDDDDCDDDDDCA.
.AEEEDDDCCDDDCCBDDDDCDDDDDCA.
.AEEDDDDCCDDDCCBDDDDCCDDDDCA.
.AEEDDDDCDDDDCCBDDDDCCDDDDCA.
.AEEDDDDCDDDDCBBDDDDCCDDDDCA.
.ACDDDDCCDDDDCBCDDDDCCDDDCCA.
.ACCDDDCBDDDCCBCDDDDCBDDDCA..
..AACCACBCDDCCBCCDDCABCCAA...
....AA.AAAAAAAAAAAAAA.AA.....
"""), (9, 30, """
fKK....
.JJKKK.
....JJJ
""")],
 'W': [(17, 41, """
...oooooooooo...
...oqnutnnnnmo..
...oqnutnnnnmo..
...outttsnnnmo..
...outttttsnmo..
...outtttttsmo..
...outttttttso..
...ovvyyyyyxso..
..ovvyyyyyxttso.
..ovykyyyxtttso.
.ovvyyyyxtttttso
.ovyyyyxttttttso
.ovxxxxxttttttso
outtttsttttttsso
outttttstttttsso
orrrrrrrrrrrrrro
...oNMHooHGo....
...oZYXooXWo....
.oZYYXo.oXWo....
oZYYYXooXXWo....
oooooooooooo....
"""), (25, 42, """
..nqqo.
.lqnnmo
.lqnnmo
.lqnnmo
.lqnmo.
.lqnmo.
.lqnmo.
lUTRo..
o433o..
o332o..
o32o...
.oo....
"""), ('HEAD', 0, 4), (19, 39, """
.5.....85..
5887777765.
58877776665
.555787655.
...5876....
..58765....
..5876.....
.58765.....
.5.5.5.....
"""), (14, 19, """
........AAAAAAAAA..........
......AAEEFFFEEDDAAA.......
.....AEEFFFEEDDDDDDDAA.....
....AEFFFEEDDCDDDDDDDDA....
...AEDCEFEDDCDDDDDDDDDCA...
...AEDCCEEDCCDDDDDDDDDDCA..
..AEDCDDCDDDCDDDDDDEDDDCA..
..AEDCDDCCDDCCDDDDDEEDDDCA.
..AEDCCDDCDDDCDDDCDDEEDDCA.
..AEDCCDDCCDDCDDDCCDDEEDCA.
..ABBCCBCCDDCCDDDCDDDEEDCA.
.....B..BBBBCCDDDCCDDDEDCA.
...........BCCDDDDCDDDEDCA.
...........BCCDDDDCCDDDDCA.
...........BCCDDDDDCDDDDCA.
............BCCDDDDCCDDDCA.
............BCCDDDDCCDDDCA.
............BCCDDDDDCDDDCA.
............BCCDDDDDCCDDCA.
.............BCCDDDDDCDDCA.
..............ACCDDDDCDDCA.
...............AACDDCDCCA..
.................AAAAAAA...
"""), (30, 29, """
...f
..KK
eKJ
""")]}
WALK['vera'] = {'shoe': (4, None), 'arm': 'long', 'skirt': 15, 'low': 4, 'cut': 2, 'out': {'S': (1, -1), 'N': (1, -1)}, 'far': {'E': (-1, 3), 'W': (1, 3)},
    'S': ['body:16', 'L', 'R', 'head', 'head', 'head', 'hair:19', 'head'], 'N': ['body:16', 'L', 'R', 'head', 'head', 'hair:20', 'head'],
    'E': ['body:16', 'near', 'head', 'head', 'hair:20', 'head'], 'W': ['body:16', 'near', 'head', 'head', 'hair:20', 'head']}
BLACK['vera'] = {'pal': dict(_COAL, **_TOP, r='#17151c', s='#292631', t='#403c4a', u='#5a5664', x='#17151c', y='#292631', v='#403c4a', k='#17151c', **{'5': '#17151c', '6': '#292631', '7': '#403c4a', '8': '#5a5664'})}

# ---- ADA ------------------------------------------------------------------------------------------------------------
NW['ada'] = {
 'N': [(10, 43, """
....oqq
...oqnn
..oqnnm
.oqnnmo
.oqnnmo
oqnnmo.
oTTTRooo
oTTRU443
.oRRT332
..oooo22
......oo
"""), (10, 51, """
ovvyo
o555o
ovyxo
o555o
.ooo.
"""), (15, 42, """
.oooooTUUTRooooo.
.oqnnnnTTTnnnnmo.
.oqnnnnnnnnnnnmo.
.oqnnnnnnnnnnnmo.
.oqnnnnnnnnnnnmo.
..oqnnnnnnnnnmo..
..olllllllllllo..
..ovvvvyvvvvyxo..
.outtvyvxvyttsso.
.outtvytxvyttsso.
.outttytttxttsso.
.outttsttttsttso.
outtttsttttsttsso
outtttsttttsttsso
outttsttttttsttso
outttsttttttsttso
orrrrrrrrrrrrrrro
...oYYXo.oYYXo...
..oYYYXo.oYYYXo..
..oooooo.oooooo..
"""), (28, 43, """
nnmo
nnnmo
onnmo
.onmo
.oTTo
.oTRo
.oTRo
.oURo
.o32o
.o332o
.o322o
..ooo
"""), ('HEAD', 0, 5), (12, 20, """
........AAAAAAAA
.....AAAEFFEEEDDAAA
...AAEFFFEEEDDEEDDDAA
..AEFFFEEDDEEEDDDDDDCA
..AEFFEEDDEEEDDDEEDDCA
.AEFFEEDDDEEDDDEEEDDDCA
.AEFEEDDDDDDDDDEEDDDDCA
.AEEDDDDEEEDDDDDDDDEDCA
AEEDDDEEEEDDDDEDDDEEDDCA
AEEDDEEEDDDDDEEDDEEDDDCA
.AEDDEEDDDDDEEEDDDDDDCA
AEEDDDDDDEEDDEDDDDDDDDCA
AEEDEDDDEEEDDDDDEEDDDCCA
.ADDEEDDEEDDDDDEEDDDCCA
.AEDDEDDDDDDEDDEDDDDCCA
.ADDDDDDCDDEEDDCDDCCCA
..ACDDCDCCDDDCCDDCCCA
...AACCAACCCAACCCAAA
.....AA...AAA..AA
""")],
 'W': [(17, 42, """
....oTUToooooo..
...oUTTnnnnnnmo.
...onTnnnnnnnmo.
...oqnnnnnnnnmo.
...oqnnnnnnnnmo.
...oqnnnnnnnnmo.
...olllllllllno.
..ovvKvvKvuttto.
..ovKvvKvvsttto.
.ovvvvvvysttttso
.ovvvvvysttttsso
.ovvvvvysttttsso
.ovvvvysttttttso
ovvvvvysttttttso
oyyyyyxttttttsso
outttsttttttttso
orrrrrrrrrrrrrro
..oZYYXo.oXXo...
.oZZYYXo.oXXXo..
.ooooooo.ooooo..
"""), (17, 43, """
..........nqqo
.........lqnnmo
.........lqnnmo
.........lqnnmo
...ooollllnnnmo
.o43UTTTTRnnmo
o433TTTRRRmmo
.ooooooooooo
"""), (20, 48, """
ovvvyo
ovvvyo
ovvyyo
o5555o
ovvyxo
o5555o
.oooo.
"""), ('HEAD', -1, 5), ('AGE', -1, 5), (13, 20, """
........AAAAAAAAAA
......AAEEDDEEFFFCAA
....AEEDDDEEDDEEFFFCA
...AEEDDDDEEEDDEEFFFCA
...AEEEEDDDEEEDDEEFFFCA
..AEEDDEEDDDEEDDDEEFFCA
....EEDDEDDDDDDDDDEEFECA
......E.EDDDDEEEDDDDEECA
........EEDDDDEEEEDDDCA
........EEDEDDDDEEEDDECA
.........EEEEDDDDEEDDECA
.........EEEEDEEDDDDDCA
.........EEDDDEEEDDEDECA
.........EEDDDEEDDEEDDCA
.........EEDEDDDDEEDDCA
..........EEDDDEDDDDCA
..........AEEDCDDCDDCA
............AEECAACCA
.............AAA..AA
"""), (24, 34, """
3.
33
23
""")]}
WALK['ada'] = {'short': True, 'shoe': (9, None), 'arm': 'long', 'pushed': True, 'skirt': 16, 'low': 5, 'cut': 2, 'out': {'S': (1, -1), 'N': (1, -1)},
    'S': ['body:17', 'L', 'hold', 'hold', 'head', 'head', 'hair:26'], 'N': ['hold', 'hold', 'body:17', 'R', 'head', 'hair:26'],
    'E': ['body:17', 'hold', 'near', 'head', 'head', 'hair:26', 'head'], 'W': ['body:17', 'hold', 'hold', 'head', 'head', 'hair:26', 'head']}
BLACK['ada'] = {'pal': dict(_COAL, **_TOP, r='#121015', s='#211f29', t='#353240', u='#55525f', x='#292631', y='#403c4a', v='#5a5664', K='#6b6778'),
    'S': {3: None}, 'N': {1: None}, 'E': {}, 'W': {2: None}}

# ---- RUTH -----------------------------------------------------------------------------------------------------------
NW['ruth'] = {
 'N': [(15, 45, """
..ooooooooooooo..
..oqnnUUTTRnnmo..
..oqnnnnnnnnnmo..
..oqnnnnnnnnnmo..
..oqnnnnmnnnnmo..
..olKlllllllKlo..
.oqnnnnnmnnnnnmo.
.oqnnnnnmnnnnnmo.
.olllllllllllllo.
.outttsttttsttso.
outttsttttsttttso
orrrrrrrrrrrrrrro
...odcao.oNMHo...
..oNNMHo.oNMHo...
...oZYXo.oZYXo...
..oZYYXo.oZYYXo..
..oooooo.oooooo..
"""), (13, 46, """
..oqqq
.oqqnn
.oqnnm
.oqmo
.oqmo
.oUTo
.o43o
.o433o
.o332o
..ooo
"""), (27, 46, """
nnmo
nnnmo
onnmo
.onmo
.onmo
.oUTo
.o32o
.o332o
.o322o
..ooo
"""), ('HEAD', 0, 8), (9, 23, """
..........AAAAAAAAA..........
.......AAAEEFFEEDDAAA........
.....AAEEFFFFEEDDDDDDAA......
....AEEFFFFEEEDDDCDDDDCA.....
...AEFFFFEEEEDDDDCDDDDDCA....
..AEEFFFEEEEDDDDCCDDDDDDCA...
..AEFFFEEEEDDDDDCDDDDEDDDCA..
.AEEFFEEEEDDDDDCCDDDDEEDDDCA.
.AEEFEEEEDDDDDDCCDDDDDEDDDCA.
.AEEEEEEDDCDDDCCCDDDDDEDDDCA.
.AEEEEEDDDCDDDCCDDDCDDEDDDCA.
.AEEEEEDDCCDDDCCDDDCDDDDDDCA.
.AEEEEDDDCCDDDCBDDDCCDDDDDCA.
.AEEEDDDDCDDDDCBDDDCCDDDDDCA.
.AEEEDDDCCDDDDCBDDDDCDDDDDCA.
.AEEEDDDCCDDDCCBDDDDCDDDDDCA.
.AEEDDDDCCDDDCCBDDDDCCDDDDCA.
.AEEDDDDCDDDDCCBDDDDCCDDDDCA.
.AEEDDDDCDDDDCBBDDDDCCDDDDCA.
.AEDDDDCCDDDDCBCDDDDCCDDDDCA.
.AEDDDDCCDDDCCBCDDDDCCDDDDCA.
.ACDDDCCDDDDCBCCDDDDDCCDDCCA.
..ACCDCCCDDCCBCCCDDDCCCDCCA..
...AAAAAAAAAAAAAAAAAAAAAAA...
"""), (17, 26, """
.5555...5555.
5887755577665
5777766677665
5776657566765
.55557675555.
...576.5765..
..5765..5765.
..555....555.
""")],
 'W': [(17, 45, """
....oUUUTooooo..
...oUUUTTnnnmo..
...oKqnnnnnnnmo.
...oqnnnnnnnnmo.
...oKnnnnnnnnmo.
...oqnnnnnnnnmo.
..oKqnnnnnnnnmo.
..oqnnnnnnnnnnmo
.olllllllllllllo
outttsttttsttso.
outtttsttttsttso
orrrrrrrrrrrrrro
...odcaooHGo....
..oNNMHo.oHGo...
..oZYXo.oXWo....
.oZYYXooXXWo....
.ooooooooooo....
"""), (25, 46, """
..nqqo
.lqnnmo
.lqnnmo
.lqnmo
.lqnmo
lUTRo
o433o
o332o
o32o
.oo
"""), ('HEAD', 0, 8), (14, 23, """
........AAAAAAAAA..........
......AAEEFFFEEDDAAA.......
.....AEEFFFEEDDDDDDDAA.....
....AEFFFEEDCDDDDDDDDDA....
...AEFFEEDDDCDDDDDDDDDCA...
...AEFEEDDDCCDDDDDDDDDDCA..
...AEEDDDDDCDDDDDDEEDDDCA..
....BCDDDDDCCDDDDDEEDDDDCA.
......BCDDDDCDDDCDDEEDDDCA.
.......BCCDDCDDDCCDDEEDDCA.
.........BCDCCDDDCDDEEDDCA.
..........BCCCDDDCCDDEDDCA.
...........BCCDDDDCDDEDDCA.
...........BCCDDDDCCDDDDCA.
...........BCCDDDDDCDDDDCA.
............BCCDDDDCCDDDCA.
............BCCDDDDCCDDDCA.
............BCCDDDDDCDDDCA.
............BCCDDDDDCCDDCA.
............BCCDDDDDDCDDCA.
.............BCDDDDDDCDDCA.
.............ACCDDDDDCDDCA.
..............ACCDDDCCDCA..
...............AAAAAAAAA...
"""), (31, 21, """
...5555..
.5588775.
588777665
585776665
.5765555.
..5765...
...5765..
....555..
""")]}
WALK['ruth'] = {'shoe': (3, None), 'arm': 'long', 'skirt': 11, 'low': 8, 'cut': 4, 'out': {'S': (2, -2), 'N': (2, -2)}, 'far': {'E': (-1, 6), 'W': (1, 6)},
    'S': ['body:12', 'L', 'R', 'head', 'head', 'head', 'hair:19'], 'N': ['body:12', 'L', 'R', 'head', 'hair:19', 'head'],
    'E': ['body:12', 'near', 'head', 'hair:19', 'head'], 'W': ['body:12', 'near', 'head', 'hair:19', 'head']}
BLACK['ruth'] = {'pal': dict(_COAL, r='#17151c', s='#292631', t='#403c4a', u='#5a5664', K='#403c4a', k='#17151c')}


# ---- the women on the train: they wear one set of clothes, day and night ----
NW['hester'] = {
    'N': [(10, 41, """
....oqq
...oqnn
..oqnnm
.oqnnmo
.oqnnmo
.oqnnmo
..oqnnmoo
..ommnnnn
...olmmmm
....ooooo
"""), (13, 40, """
...ooooo22222ooooo
..oqnnnmmmmmmmnnnmo
.oqnnnuunnnnnuunnnmo
.oqnnnnuunnnuunnnnmo
.oqnnnnnuunuunnnnnmo
.oqnnnnnnuuunnnnnnmo
.oqnnnnnnuuunnnnnnmo
oqnnnnnnuunuunnnnnnmo
osuuuuuuuuuuuuuuuttso
oqnnnnnuutttuunnnnnmo
oqnnnnuuttnttuunnnnmo
oqnnnnnttnnnttnnnnnmo
oqnnnnnutnnnutnnnnnmo
oqnnnnnutnnnutnnnnnmo
oqnnnmnnnnmnnnmnnnnmo
oqnnnmnnnnmnnnmnnnnmo
olllllllllllllllllllo
.....oNMHo..oNMHo
.....oNMHo..oNMHo
.....oZYXo..oZYXo
....oZYYXo..oZYYXo
....oooooo..oooooo
"""), (30, 41, """
nnmo
nnnmo
onnmo
.onmo
.onmo
.onmo
.onmo
.oUTo
.oUTo
.o32o
.o332o
.o322o
..ooo
"""), ('HEAD', 0, 3), (11, 18, """
.........AAAAAAAAA.........
......AAAEFFFEEDDDAAA......
....AAEFFFFxEEDDDDDDCAA....
...AEEFFFExEDDDDDDDDDCCA...
..AEEFFEExDDDCDDDDDDDDCCA..
.AEEFFEEyDDDCDDyDDDCDDDCCA.
.AEFFEEyDDDCDDDyDDDCDDDCCA.
AEFFEEyDDCDDDEyDDCDDEDDDCCA
AEFEEDyDCCDDEEyDDCCDxEDDDCA
AEFEDyDDCDDDExDDDDCDxEDDDCA
AEEDDyDCCDDEExDDDCCDyEDDCCA
AEEyDDDCDDEEEyDDDCDDEyDDCCA
AEFxDDDCDDEEyDDDCCDEEyDDyCA
AFFxDDDCCDDEyDDDCDDEEyDDyCA
AEEDDDDDCDDEEDDDCCDDxDDDCvA
.ADDDDDDCCDDEDDDDCDDEDDCCA.
.AEDDDDCCDDEEDDDCCDEDDDCCA.
AEFxDDCCCDEFEDDCCCDEEDDyDCA
AEEDyCBBCDEEDDCBBCDEEDDvCCA
ACDDCCAACDDDDCCAACDDDDCCCCA
.ACCCCA..ACCCCA...ACCCCCCA.
..AAAA....AAAA.....AAAAAA..
"""), (16, 15, """
...ooooooooo...
..oggggggwwwo..
.oggggggggwwwo.
.ogwgwgwgwgwwo.
oggggggggggwwwo
.ooooooooooooo.
""")],
    'W': [(17, 40, """
.....ooooooooo
....onUTqqnnnno
..onmuutqnnnnnno
.ouuuttsqnnnnnno
ouuuuuttsqnnnnno
ouuuuuttsqnnnnno
ouuuuuttsqnnnnno
.ouuuuutsqnnnnno
.osssssttttttsso
ouuuuuttsqnnnnno
ouuuuuttsqnnnnnno
ouuuuuttsqnnnnnno
ouuuuuttsqnnnnnno
ouuuuuttsqnnnnnno
omttttttsqnnnnnno
.oqnnnmnnnnmnnnmo
.ollllllllllllllo
...oNMHo.oHGo
...oNMHo.oHGo
...oZYXo.oXWo
..oZYYXooXXWo
..ooooooooooo
"""), (9, 42, """
...oooooo
.oowwgggo
owo66666o
.oowwgggo
...owggo
..owggggo
"""), ('W_IN', 0, 3), ('HEAD', 0, 3), ('AGE', 0, 3), (15, 18, """
.......AAAAAAAAA
....AAEEDDDEEFFCAAA
...AEEDDDDDyDEEFFFCAA
..AEEDDDDDDDyDEEFFFECA
.AEEDDDDDDDCDyDEEFFFECA
.AEEDDCDDDDDCDyDEEFFFCA
AEEDDyDCDDDDDCDyDEEFFECA
AEEDEyDCDDxDDCCDyDEEFFCA
AEEDCDxEDCDxEDDCDyEEFFCA
.EEEDCDxEDCDxEDCDyDEEFCA
...EEBCCBCCDxEDCCDyDEECA
..........EEDxxDCCyDDECA
..........EEDxxEDCDDExCA
..........EEDxEEDCDEExCA
..........EEDDyEDCCDDxCA
..........EECDyDDCCDDCA
...........EEDDxDDCDDCA
...........EEDDxEDCDExCA
...........EEDDDEDCDxECA
...........AEEDDDCCCDDCA
.............AEECAAACCA
..............AAA...AA
"""), (22, 15, """
...ooooooooo
..owwwggggggo
.owwwggggggggo
.owwgwgwgwgwgo
owwwggggggggggo
.ooooooooooooo
""")]}
NW['rand'] = {
    'N': [(11, 38, """
....oqq
...oqnn
..oqnnm
..oqnmo
..oqnmo
.oqnnmo
.oqnnmo
.oqnnnmo
..ommnnn
...ooooo
"""), (28, 38, """
.nnmo
.nnnmo
.onnmo
..onmo
..onnmo
..onnmo
..onnmo
.onnnmo
nnnmmo
ooooo
"""), (15, 37, """
oooooo22222oooooo
oqqnnnnmmmnnnnnmo
oqnnnnnnnnnnnnnmo
.oqnnnnnmnnnnnmo.
.oqnnnnnmnnnnnmo.
.oqnnnnnmnnnnnmo.
..oqnnnnmnnnnmo..
..oqnnnnmnnnnmo..
..omKmmmmmmmKmo..
..oqnnnnmnnnnmo..
..oqnnnnmnnnnmo..
..oqnnnnmnnnnmo..
.oqnnnnmnmnnnnmo.
.oqnnnnmnmnnnnmo.
.oqnnmnmnmnmnnmo.
.oqnnmnmnmnmnnmo.
oqnnnmnmnmnmnnnmo
oqnnnmnmnmnmnnnmo
oqnnnmnmnmnmnnnmo
oqnnmnnmnmnnmnnmo
olllllllllllllllo
...oZYXo.oZYXo...
...oZYXo.oZYXo...
..oZYYXo.oZYYXo..
..oooooo.oooooo..
"""), 'HEAD', (17, 36, """
.58777777765.
5887777777665
.57777777665.
..555555555..
"""), (11, 15, """
........AAEFFEEDDDAA......
.....AAEFFFEEDDDDDDAA.....
....AEFFFEEDDDDDCDDDCA....
...AEFFFEEDDDCDDDCDDDCA...
..AEFFFEEDDDCDDEDDCDDDCA..
..AEFFEEDDDCCDDEDDCCDDCA..
..AEFEEDDDCCDDEEDDDCDDDCA.
..AEFEDDDDCDDDEEDDDCCDDCA.
..AEEEDDDDCDDDEEDDDDCDDCA.
..AEEDDDDCCDDDEEDDDDCDDCA.
.AEEEDDDCDDDEEDDDDDCDDCCA
.AEEDDDDCDDDEEDDDDDCDDDCA
.ADEDDDDCDDDEEDDDDCCDDDCA
.ADDDDDDCCDDEDDDDDCDDDCCA
.ACDDDDDDCDDEDDDDCCDDDCCA
..ACDDDDDCDDEDDDCCDDDCCA.
...ACDDDDCCDEDDCCDDDCCA..
.....AACDDCCDDCCDDCAA....
........AACCCCCCAA.......
"""), (10, 10, """
.........ooooooooo
......oooqqqnnnnnnooo
.....oqqqqnnnnnnnnnmmo
....oqqqqnnnnnnnnnnnmmo
....oqqqnnnnnnnnnnnnmmo
....olllllllllllllllllo
..oooqqnnnnnnnnnnnnnmmooo
.oqqqqqnnnnnnnnnnnnnmmmmmo
oqqqnnnnnnnnnnnnnnnnnmmmmmo
.ooommnnnnnnnnnnnnnmmmmooo
....oooooooooooooooooooB
....DEDDCCC..CCDDCCC.CCC
.
"""), (14, 13, """
.587
58g76
57876
.565
""")],
    'W': [(17, 37, """
....oooooooooo
...oqqnnnnnnmo
..oqnnnnnnnnmo
..oqnnnnnnnnmo
..oqnnnnnnnnmo
..oqnnnnnnnnmo
...oqnnnnnnnmo
...oqnnnnnnnmo
...oqnnnnnnnmo
...oKqnnnnnnno
...oqnnnnnnnmo
...oKqnnnnnnno
..oqnnnnnnnnnmo
..oKqnnnmnnnnno
.oqnnnmnnnnnnmo
.oqnnnmnnnnnnmo
.oqnnnmnnnnnnmo
oqnnnmnnnnmnnnmo
oqnnnmnnnnmnnnmo
oqnnnmnnnnmnnnmo
ollllllllllllllo
..oZYXo.oXWo
..oZYXo.oXWo
.oZYYXooXXWo
.ooooooooooo
"""), (11, 38, """
..owwgggo
..owggwgo
..oocccoo
..ocdefeo
.ocddeefeo
occddeeffeo
ocdddeefeeo
.ocdddeeeo
..ocddeeo
...ocdeo
..occdeeo
..ooooooo
"""), (16, 38, """
...........qqno
..........qnnmlo
..........qnnmlo
..........qnnmlo
..........qnnmlo
..........qnnmlo
..........qnnmlo
..oooqnnmllllllo
.oUTTqnnnnnnnlo
oTTRRmnnnnnmlo
.ooooooooooo
"""), 'HEAD', 'AGE', (20, 36, """
765..587
588778766
57788665
65g5578
.57765
.5.5.5
"""), (14, 15, """
.....AAAEEDEEFFCAAA
...AEEDDDDDDEEFFFECA
..AEEDDDDDEEDDEEFFFCA
.AEEDDDDDDEFEEDEEFFFCA
.AEEDDDDCDDEFEEDEEFFCA
...EEDDDDCDDEFEEDEEFECA
.....EEDDDCDDEEEDDEFECA
......EEDDDCDDEEDDEEECA
.......EEDDCCDDEEDDEECA
........EEDDCDDEEDDEECA
.........EEDCDDEEDDEECA
..........EECCDDEDDDECA
...........EECDDEDDDCA
............EEDDDDDDCA
............EECDDDDCA
.............EEDDDCA
.............AEECCA
..............AAAA
"""), (13, 10, """
.........ooooooooo
......oooqqqnnnnnnooo
.....oqqqqnnnnnnnnnmmo
....oqqqqnnnnnnnnnnnmmo
....oqqqnnnnnnnnnnnnmmo
....olllllllllllllllllo
..oooqqnnnnnnnnnnnnnmmooo
.oqqqqqnnnnnnnnnnnnnmmmmmo
oqqqnnnnnnnnnnnnnnnnnmmmmmo
.ooommnnnnnnnnnnnnnmmmmooo
....ooooooooooooooooooo
....22DDCCC.CCDDDCCDED
....333
""")]}
NW['jean'] = {
    'N': [(8, 38, """
.......oUT
.....oUTTT
....oUTTTo
...oUTTTo
..oUTTTo
.oUTTTo
.oUTTRo
.oQQQ3ooo
.o4333333oo
..oo3333333
....ooooooo
"""), (15, 37, """
oooooo22222oooooo
oUUTTvTTTTTvTTRRo
oUTTTvvTTTvvTTTRo
.oUTTTvvTvvTTTRo.
.oUTTTTvvvTTTTRo.
.oUTTTTvvvTTTTRo.
..oUTTTvTvTTTRo..
..oUTTvvTvvTTRo..
...oUTvTTTvTRo...
..ovvvvyvyvvvyo..
.oUTTTvvyvvTTTRo.
.oUTTvvTyTvvTTRo.
oUTTTvyTTTvyTTTRo
oUTTTvyTTTvyTTTRo
oUTTTTTTTTTTTTTRo
oUTTRTTTRTTTRTTRo
oUTTRTTTRTTTRTTRo
oQQQQQQQQQQQQQQQo
...oNMHo.oNMHo...
...oNMHo.oNMHo...
...oNMHo.oNMHo...
...oNMHo.oNMHo...
...oZYXo.oZYXo...
..oZYYXo.oZYYXo..
..oooooo.oooooo..
"""), (30, 50, """
.cd.
.cd.
oedo
oeeo
.oo.
"""), (28, 38, """
TTRo
TTTRo
oTTRo
oTTRo
.oTRo
.oTRo
.oTRo
.oQQo
.o32o
.o32o
.o32o
.o332o
.o322o
..ooo
"""), 'HEAD', (11, 22, """
.AEFDAEDCAEFDCAEDCAAEFDCA.
AEFEDCDDCBEEDCBDDCBEEDDCCA
AEEDCBCDCBCDDCBCCBBCDDCDCA
ACDDCBEFDCBBCBEFDCBBCBEFDA
.ACCBEFEDCBEBEEDDCBEBEEDA.
AEFDBEEDDCBEDBEDDCBEDBEDCA
AEEDCBCDDCBDDCBCDCBDDCBCCA
ACDDCBBCCBBCCBEFDBBCCBEFDA
.ACCBEFDCBEFDBEEDCBEFBEEDA
AEFDBEEDCBEEDCBCDCBEEDBDCA
AEEDCBCDCACDDCBBCBBCDDCBCA
ACDDCBBCA.ACCBBEDBBACCBEDA
.ACCABEDCA.AAEFDCAA.ABCDCA
..AA.ACCA....ACCA....ACCA.
......AA......AA......AA..
"""), (11, 11, """
.......rrr..rrr..........
......ruutrruttsr........
.......rutrrutsr.........
........rrutssrr.........
......rrrrusrrrrrr.......
....rruuugttttgtssrr.....
...ruuutttttgtttttssr....
..ruugttttttttttgttssr...
.ruuttttgttttttttttgssr..
.rutttttttttgtttttttssr..
.rugttttttttttttgtttssr..
.rssttttttttttttttttssr..
...rssstttttttttttssr....
......rrsstttttssrr......
.........rrsssrr.........
""")],
    'W': [(17, 37, """
..oo1122oooooo
..oT23UUTTTUUo
.oUTTTRvUTTTTo
.oTTTTRvUTTTTo
.ovvvvyxUTTTTo
.ovvvvyxUTTTTo
..ovvvvxUTTTo
..ovvvyxUTTTo
...ovvvyUTTTo
..oyyyyyyyyyxo
.ovvvvyxUTTTTTo
.ovvvvyxUTTTTTo
ovvvvvyxUTTTTTo
ovvvvvyxUTTTTTo
ovvvvvyxUTTTTTo
oTRyyyyyUTTTRTTo
oUTTTRTTTTRTTTRo
oQQQQQQQQQQQQQQo
..oNMHooHHGo
..oNMHooHHGo
..oNMHo.oHGo
..oNMHo.oHGo
..oZYYXooWXXo
.oZYYYXoWXXXo
.oooooooooooo
"""), (25, 38, """
..UUTo
.UTTRQo
.UTTRQo
.UTTRQo
.UTTRQo
.UTTRQo
.TRRQo
.oQQQo
o334o
o334o
o334o
o334o
o23o
.oo
"""), 'HEAD', (15, 22, """
.AEEEAADEAADFEAADEADFCA
.AEEDFEBCDBBCDEBCDCDEFCA
.AEA.AEACDEBCDCBDEBCDECA
........EEDEBDEBCDBCDDCA
..........EEDCBDFEBCDCA
..........EEFEBCDDCDEFCA
..........EEDEEBCBBCDECA
..........EEDDCBDEBCDDCA
...........EECBCDEBCDCA
..........EEDEBCDDCDEFCA
..........EEDFEBCBCDDECA
..........AEEDCBDABCDDCA
...........AEEACA.ACCCA
............AA.A...AAA
"""), (16, 11, """
.........rrr..rrr
.......rutttrrttsr
........ruttrrtsr
........rruttsrr
......rrrrrrusrrrr
....rruutgttttgtssrr
...ruuuttttgtttttsssr
..ruuuugttttttttssgssr
.ruuguuttttttttgttssssr
.rtttttttttgttttttssssr
.rtttttgtttttttttsssgsr
..rtttttttttttttssssrr
""")]}
NW['thrale'] = {
    'N': [(10, 38, """
....oqq
...oqnn
..oqnnm
.oqnnmo
.oqnnmo
oqnnmo.
oqnnmooo
oqnnnnnn
.ommnnnn
..oooooo
"""), (15, 37, """
ooooooUUTTRoooooo
onnmmnnmmnnmmnnmo
onnmmnnmmnnmmnnmo
.oqnnqqnnqqnnqqo.
.oqnnqqnnqqnnqqo.
.onmmnnmmnnmmnno.
..ommnnmmnnmmno..
..onnqqnnqqnnqo..
..onnqqnnqqnnqo..
..ommnnmmnnmmno..
..ommnnmmnnmmno..
..olllllllllllo..
.outttttttttttso.
.outttsttttsttso.
.outttsttttsttso.
.outttsttttsttso.
outttsttttsttttso
outttsttttsttttso
outttsttttsttttso
outtsttttttsttsso
orrrrrrrrrrrrrrro
...oZYXo.oZYXo...
...oZYXo.oZYXo...
..oZYYXo.oZYYXo..
..oooooo.oooooo..
"""), 'SR_EASY', 'HEAD', (11, 15, """
........AAAAAAAAA........
.....AAAEEFFEEDDAAA......
....AEEFFFFEEDDDDDCA.....
...AEEFFFEEDDDDDDDDCA....
..AEEFFFEEDDDCDDDDDDCA...
..AEFFFEEDDDCDDDDDDDCA...
.AEFFFEEDDDDCDDDEDDDDDCA.
.AEFFEEDDCDDCDDDEDCDDDCA.
.AEFFEDDCDDDCDDEEDDCDDCA.
.AEFEEDDCDDDCDDEDDDCDDCA.
.AEEEDDDCDDDCDDEDDDCDDCA.
.AEEDDDDCCDDCDDEDDCCDDCA.
.AEEDDDDDCDDCDEEDDCDDDCA.
.ADEEDDDDCCDCDEDDCCDCDCA.
..AEDDDDDDCDCDEDDCDDDCA..
..AEDDDDDDCCCDDDCCDDDCA..
..ACDDDDDDDCCDDCCDDCDCA..
...ABBCCCCCBBCCCCCBBA....
..AEFFEDDCEEDDCDDEDDCA...
..AEFEDDCDEDDCDDEDDCCA...
..AEEDDCDEDDCDDEDDCCCA...
...ACDDCCDDCCDDCDDCCA....
....AAAAAAAAAAAAAAAA.....
""")],
    'W': [(17, 37, """
....oUUTTooooo
...oUTTnnmmnno
..oUTTTnnmmnno
..oUTTTqqnnqqo
..oUTTTqqnnqqo
...oUTTnnmmnno
...oTTnnmmnnmo
...oTTqqnnqqno
...oTqqnnqqnno
...onnmmnnmmno
...onnmmnnmmno
..ollllllllllo
outttttttttttso
outttsttttttsso
outttsttttttsso
outttsttttttsso
outttsttttsttsso
outttsttttsttsso
outttsttttsttsso
outttsttttsttsso
orrrrrrrrrrrrrro
..oZYXo.oXWo
..oZYXo.oXWo
.oZYYXooXXWo
.ooooooooooo
"""), (13, 41, """
oooooo
oxvvyo
oxvvyo
oxvvyo
oxyyyo
oooooo
"""), 'W_IN', 'HEAD', (20, 35, """
oUUTTo
oUTTRo
"""), 'SPECS', (14, 15, """
........AAAAAAAAAAA
......AAEEDDEEFFFECAA
....AAEEDDDDEEEFFFFECA
...AEEDDDCDDDEEEFFFFECA
..AEEDDDDDCDDDEEEFFFFCA
..AEEDDDDDCCDDDEEEFFFECA
....EEDDDDDCCDDDEEEFFFCA
.....EEDDDDDCDDDDEEEFFCA
......EEDDDDCCDDDEEEFFCA
.......EEDDDDCDDDDEEEECA
........EEDDDCCDDDEEEECA
.........EEDDDCDDDDEEECA
..........EEDDCCDDDEECA
...........EEDDCDDDDECA
...........EEDDCCDDDECA
............EEDDCDDDCA
............AEECDDDECAA
............AEEDDDEEFCA
............AEECDDDEECA
.............AEECCDDDCA
..............AACCCAAA
................AAA
""")]}
WALK['hester'] = {'shoe': (3, None), 'arm': 'long', 'skirt': 16, 'low': 3, 'cut': 1, 'out': {'S': (0, 0), 'N': (1, 1)},
    'S': ['body:17', 'L', 'hold', 'hold', 'head', 'head', 'hair:20', 'head'], 'N': ['hold', 'body:17', 'R', 'head', 'hair:20', 'head'],
    'E': ['body:17', 'hold', 'hold', 'near', 'head', 'head', 'hair:20', 'head'], 'W': ['body:17', 'hold', 'hold', 'head', 'head', 'hair:20', 'head']}
WALK['rand'] = {'gloves': True, 'shoe': (5, None), 'arm': 'long', 'skirt': 20,
    'S': ['body:21', 'hold', 'hold', 'hold', 'head', 'head', 'head', 'head', 'head', 'head'], 'N': ['hold', 'hold', 'body:21', 'head', 'head', 'head', 'head', 'head'],
    'E': ['body:21', 'hold', 'hold', 'head', 'head', 'head', 'head', 'head'], 'W': ['body:21', 'hold', 'hold', 'head', 'head', 'head', 'head', 'head']}
WALK['jean'] = {'shoe': (3, None), 'arm': 'rolled', 'skirt': 17,
    'S': ['body:18', 'drop', 'L', 'hold', 'head', 'hair:12', 'head'], 'N': ['hold', 'body:18', 'drop', 'R', 'head', 'hair:12', 'head'],
    'E': ['body:18', 'drop', 'near', 'head', 'hair:12', 'head'], 'W': ['body:18', 'near', 'head', 'hair:12', 'head']}
_SPOON = """
.cd.
.cd.
oedo
oeeo
.oo.
"""
HOLD['jean'] = {'S': ('L', -2, -1, _SPOON), 'N': ('R', -1, -1, _SPOON), 'E': ('near', -1, -1, _SPOON)}
WALK['thrale'] = {'shoe': (4, None), 'arm': 'long', 'skirt': 20,
    'S': ['body:21', 'L', 'hold', 'hold', 'head', 'head', 'head', 'head', 'head'], 'N': ['hold', 'body:21', 'R', 'head', 'head'],
    'E': ['body:21', 'hold', 'near', 'head', 'head', 'head', 'head'], 'W': ['body:21', 'hold', 'hold', 'head', 'head', 'head', 'head']}
for _w in ('hester', 'rand', 'jean', 'thrale'):         # nobody on the train goes to a funeral: they wear what they wear
    BLACK[_w] = {'pal': {}}
# WINIFRED, 50: she sits back on her heels (her standing frame, her breath) or scrubs (SCRUB, two strokes, side on); she never walks
NW['winifred'] = {
    'N': [(14, 45, """
...ooooo22222ooooo
...oqnnvnnnnnvnnmo
...oqnnvvnnnvvnnmo
...oqnnnvvnvvnnnmo
....oqnnnvvvnnnmo
....oqnnnnvnnnnmo
....oxxxxyyyyxxxo
...oqnnnvynvynnnmo
..oqnnnnvynvynnnnmo
.oqnnnnnvynvynnnnnmo
.oqnnnnnnnnnnnnnnnmo
oqnnnnmnnnnnnnmnnnnmo
oqnnnmnnnnnnnnnmnnnmo
ommmmmmmmmmmmmmmmmmmo
.oooNMMHoooooNMMHooo
...oZYYXo...oZYYXo
...oooooo...oooooo
"""), (12, 46, """
..oqqq
.oqqnn
.oqnnm
.oqnnm
.oqnnm
.oQQRo
..o32o
...ooo
"""), (31, 46, """
nnmo
nnnmo
onnmo
onnmo
onnmo
oQRRo
o22o
ooo
"""), ('HEAD', 0, 8), (12, 23, """
........rrrrrrrrr
......rruuuuuttttrr
.....ruuuuuuttttttsr
....ruuuuuutttttttssr
...ruuuuuutttttttttssr
..ruuuuuuttttttttttsssr
..ruuusuutttttttsttsssr
..ruuutsuttttttststtssr
..ruuuttsutttttsttsttsr
..rsuuuttsutttstttttsrr
..rsssuuutsutstttssssrr
ACDrsssssuuttttssssssrA
AEDrrsssssrrrsssssrrCCA
AEDDDrrrrruturrrrrDDCCA
.AEDDDCCrututrCDDDDCA
..ACDDDCrutsrDDDDDCA
....AACDCrutsrCDDCA
.......AAA.rtsr.AAA
...........rrrr
""")],
    'W': [(14, 45, """
...........oooooo
..........oqqnnnmo
.........ovvqnnnno
........ovvyqnnnno
........ovvyqnnnno
........ovvyqnnnno
........oxxxxxxxxo
....oooovvvyyqnnno
..oovvvvvyyyyyqnnno
.ovvvvvvvyyyyxqnnnno
ovvvvvvyyyyxxqnnnnno
ovvvvvyyyyxxqnnnnnno
ovvvyyyyxxxmnnnnnnno
.oxxxxxxxxmmmmmmmmmoo
..oNMMMMMMMHHHHHHHoZYo
..ooooooooooooooooYYXo
..................oooo
"""), (20, 46, """
......oqqo
.....oqqnno
....oqnnnmo
....oqnnnmo
.....oqnnmo
.....oQQRRo
.....o334o
...oo3344o
..o23344o
..o223oo
...ooo
"""), ('HEAD', 0, 8), (14, 24, """
........rrrrrrrrr
.....rruuuttttttsrr
...Aruuuuutttttttssrr
..ADEruuuuuttttttttssr
.ADDEruuuustttttttttssr
.ACDDEruuuusttttttttssr
.ADCDDEruuuustttttttssr
..BDCDDEruuuusttttttssr
...BDCDDEruuuustttttssr
....BDCDDErusuustttttsr
.....BDCDDEruuussttstsr
.......BDCDDErusssstsr
........BDDCDErsssssrr
.........BCCDDErrrrrrurr
..........BCCDDDDDCArutur
...........AACDDCAA..rttr
....................rtur
.....................rr
""")]}
WALK['winifred'] = {'still': True, 'shoe': (3, None), 'arm': 'rolled', 'low': 8,
    'S': ['body:17', 'L', 'R', 'head', 'head'], 'N': ['body:17', 'L', 'R', 'head', 'head'], 'E': ['body:17', 'near', 'head', 'head'], 'W': ['body:17', 'near', 'head', 'head']}
SCRUB = {'winifred': {
    'E': [(12, 48, """
.........ooooooo
......oooqqqqnnnoo
....ooqqqnnnnnnnnmo
...oqqnnnnnnnnnnnnmo
..oqqnnnxxxnnnnnnnmo
..oqnnnxvvvvnnnnnmmo
.oqnnnnxvvvvvvnnmmo
.oqnnnnxvvvvvvyyoo
.oqnnnnnxvvvvvyyo
.oqnnnnnnxvvvyyyo
.ommnnnnnnxvvyyxo
oZYommmmmmmxxxxxo
oYYXoNMMMMMHHHHHo
ooooooooooooooooo
"""), ('HEAD', 1, 11), (12, 27, """
........rrrrrrrrr
......rruuuuttttttrr
....rruuuuutttttttttrA
...ruuuuuttttttttttrEDA
..ruuuuuttttttsttttrEDDA
..ruuuuttttttsttttrEDDCA
..ruuuttttttsttttrEDDCDA
..ruuttttttsttttrEDDCDB
..rsutttttstttsrEDDCDB
..rssttttsttssrEDDCDB
..rsssttssttsrEDDCDB
...rsssssssrEDDCDB
...rrsssssrEDCDDB
.rrurrrrrrEDDCCB
ruturACDDDDDCCB
rttr..AACDDCAA
.rutr
..rr
"""), (26, 49, """
.oqqo
oqqnno
oqnnnmo
.oqnnmo
.oqnnnmo
..oQQRRo
...o433oo
....o4332o
.....o433oo
....oo4332ooo
...oeeddddddo
...occccccco
....ofgfgfo
""")],
    'W': [(12, 48, """
..........ooooooo
........ooqqqqnnnooo
.......oqqqnnnnnnnnmoo
......oqqnnnnnnnnnnnnmo
......onnnnnnnmxxxqqnnno
......onnnnnmmxvvvvqnnno
.......onnmmxvvvvvvqnnnno
........ooxvvvvvvyyqnnnno
.........oxvvvvvyyqnnnnno
.........oxvvvyyyqnnnnnno
.........oxvvyyxmmnnnnnno
.........oxxxxxmmmmmmmoZYo
.........oNMMMMMHHHHHoYYXo
.........ooooooooooooooooo
"""), ('HEAD', -1, 11), (13, 27, """
........rrrrrrrrr
.....rruuuttttttsrr
...Aruuuuutttttttssrr
..ADEruuuuuttttttttssr
.ADDEruuuustttttttttssr
.ACDDEruuuusttttttttssr
.ADCDDEruuuustttttttssr
..BDCDDEruuuusttttttssr
...BDCDDEruuuustttttssr
....BDCDDErusuustttttsr
.....BDCDDEruuussttstsr
.......BDCDDErusssstsr
........BDDCDErsssssrr
.........BCCDDErrrrrrurr
..........BCCDDDDDCArutur
...........AACDDCAA..rttr
....................rtur
.....................rr
"""), (11, 49, """
........oqqo
.......onnqqo
......omnnnqo
......omnnqo
.....omnnnqo
.....oRRQQo
....oo334o
...o2334o
..oo334o
ooo2334oo
oddddddeeo
.occccccco
..ofgfgfo
""")]}}
BLACK['winifred'] = {'pal': {}}

# ---- the women who come home (ch. 12) ----
NW['silence'] = {
    'N': [(15, 37, """
oooooo22222oooooo
oqqnnnnmmmnnnnnmo
oqnnnnnnnnnnnnnmo
.oqnnnnnmnnnnnmo
.oqnnnnnmnnnnnmo
.oqnnnnnmnnnnnmo
..oqnnnnmnnnnmo
..oqnnnnmnnnnmo
..omKmmmmmmmKmo
..oqnnnnmnnnnmo
..oqnnnnmnnnnmo
..oqnnnnmnnnnmo
.oqnnnnmnmnnnnmo
.oqnnnnmnmnnnnmo
.oqnnmnmnmnmnnmo
.oqnnmnmnmnmnnmo
oqnnnmnmnmnmnnnmo
oqnnnmnmnmnmnnnmo
oqnnnmnmnmnmnnnmo
oqnnmnnmnmnnmnnmo
olllllllllllllllo
...oZYXo.oZYXo
...oZYXo.oZYXo
..oZYYXo.oZYYXo
..oooooo.oooooo
"""), 'SL_EASY', 'SR_EASY', 'HEAD', (12, 16, """
........AAAAAAAAA
.....AAAEFFEEDDDDAAA
....AEEFFFEEDDDDDDDCA
...AEFFFFEEDCDDDDDDDCA
..AEFFFFEEDDCDDEDDDDDCA
..AEFFFEEDDDCDDEEDDDDCA
.AEFFFEEDDDCCDDEEDDDDDCA
.AEFFEEDDDDCDDDEEDDDDDCA
AEEFFEEDDDCCDDEEDDDDDDCA
AEEFEEDDDDCDDDEEDDDDDCCA
AEEEEDDDDCCDDEEDDDDDDCCA
AEEEDDDDDCDDDEEDDDDDCCCA
AEDDDDDDCCDDEEDDDDDDCCCA
.ACDDDDCAAAAAAAAACDDDCCA
..ACDDCAEDEDEDEDDACDDCA
..AACCAEDEDEDEDEDCACCAA
....AAADEDEDEDEDCCAAA
......AEDEDEDEDCCA
......ADEDEDEDCCCA
.......ACDEDEDCCA
........AACCCCAA
""")],
    'W': [(17, 37, """
....oooooooooo
...oqqnnnnnnmo
..oqnnnnnnnnmo
..oqnnnnnnnnmo
..oqnnnnnnnnmo
..oqnnnnnnnnmo
...oqnnnnnnnmo
...oqnnnnnnnmo
...oqnnnnnnnmo
...oKqnnnnnnno
...oqnnnnnnnmo
...oKqnnnnnnno
..oqnnnnnnnnnmo
..oKqnnnmnnnnno
.oqnnnmnnnnnnmo
.oqnnnmnnnnnnmo
.oqnnnmnnnnnnmo
oqnnnmnnnnmnnnmo
oqnnnmnnnnmnnnmo
oqnnnmnnnnmnnnmo
ollllllllllllllo
..oZYXo.oXWo
..oZYXo.oXWo
.oZYYXooXXWo
.ooooooooooo
"""), 'W_EASY', 'HEAD', (19, 37, """
.ouuuto
ouuutto
.tsfsu
..rss
"""), (15, 16, """
......AAAAAAAAA
....AAAEEDEEFFCAAA
...AEEDDDDDEEFFFFCAA
..AEEDDDDDDDEEEFFFFCA
.AEEDDDDDCDDDEEEFFFFCA
.AEEDDDDDDCDDDEEEFFFCA
.AEEDDDEDDDCDDDEEEFFFCA
..EEDDDEEDDDCDDDEEFFFCA
...EEDDDEEDDCCDDDEEFFCA
....EEDDDEEDDCDDDEEFFCA
.....EEDDEEDDCCDDDEEFCA
......EEDDEEDDCDDDEEFCA
.......EEDDEDDCCDDDEECA
........EEDDEDDCDDDDECA
.........EEDDDDCCDDCCCAA
.........EECDDDDCCEDEDCA
..........AEEDDCADDEDECA
...........AEECACDEDEDCA
............AAAAEEDEDECA
................AEECDCA
.................AAAAA
""")]}
WALK['silence'] = {'shoe': (5, None), 'arm': 'long', 'skirt': 20,
    'S': ['body:21', 'L', 'R', 'head', 'head', 'head'], 'N': ['body:21', 'L', 'R', 'head', 'head'], 'E': ['body:21', 'near', 'head', 'head', 'head'], 'W': ['body:21', 'near', 'head', 'head', 'head']}
BLACK['silence'] = {'pal': {}}
NW['mercy'] = {
    'N': [(15, 37, """
oooooo22222oooooo
oqqnunnnnnnnunnmo
oqnnuunnnnnuunnmo
.oqnnuunnnuunnmo
.oqnnnuunuunnnmo
.oqnnnnuuunnnnmo
..oqnnnnunnnnmo
..oqnnnnnnnnnmo
..ossssuuttssro
..oqnnuutuutnmo
..oqnuutnnuutmo
..oqnuunnnnuumo
.oqnnnunnnnunnmo
.oqnnnmnnnnmnnmo
.oqnnmnnnnnmnnmo
.oqnnmnnnnnmnnmo
oqnnnmnnnnnmnnnmo
oqnnnmnnnnnmnnnmo
oqnnnmnnnnnmnnnmo
oqnnmnnnnnnnmnnmo
olllllllllllllllo
...oZYXo.oZYXo
...oZYXo.oZYXo
..oZYYXo.oZYYXo
..oooooo.oooooo
"""), (12, 38, """
..oUUU
.oUUTT
.oUTTR
.oUTTR
.oUTRo
.oUTRo
.oTRo
.oQQo
.o43o
.ou3o
.o4uo
.ou33o
.o3t2o
..ooo
"""), (28, 38, """
TTRo
TTTRo
oTTRo
oTTRo
.oTRo
.oTRo
.oTRo
.oQQo
.o32o
.ou2o
.ou2o
.ou32o
.ot22o
..ooo
"""), 'HEAD', (12, 16, """
........AAAAAAAAA
.....AAAEFFEEDDDDAAA
....AEEFFFEEDDDDDDDCA
...AEFFFFEEDCDDDDDDDCA
..AEFFFFEEDDCDDEDDDDDCA
..AEFFFEEDDDCDDEEDDDDCA
.AEFFFEEDDDCCDDEEDDDDDCA
.AEFFEEDDDDCDDDEEDDDDDCA
AEEFFEEDDDCCDDEEDDDDDDCA
AEEFEEDDDDCDDDEEDDDDDCCA
AEEEEDDDDCCDDEEDDDDDDCCA
AEEEDDDDDCDDDEEDDDDDCCCA
AEDDDDDDCCDDEEDDDDDDCCCA
.ACDDDDDCDDDEEDDDDDCCCA
..ACDDDDCDDDEDDDDDCCCA
...AACDDCDDDEDDDDCCAA
.....AAACDDDDDCCAAA
........AAAAAAAAA
"""), (13, 13, """
........rrrrrrr
.....rruuuuuttttrr
...rruuuuuutttttttrr
..ruuuuuuuttttttttssr
.ruuuuuuuttttttttttssr
.ruuuuuuttttttttttsssr
.ruuuuuttttttttttssssr
.ruuuuttttttttttsssssr
..ruuuttttttttttssssr
..rsususutststststssr
...rrrrrrrrrrrrrrrrr
"""), (20, 30, """
..AAAA
.AEFDDA
AEFDADCA
AEDAEDCA
.AAEFDA
AEFDACCA
AEDAEDCA
.AAEFDA
AEFDACCA
AEDAEDCA
.AAEFDA
.AEDACA
..AEDA
..rssr
..AEDA
..AEDCA
...AAA
""")],
    'W': [(17, 37, """
....oooooooooo
....ouuqqnnnno
...ouutqnnnnno
..ouuutqnnnnno
..ouuutqnnnnno
..ouuutqnnnnno
..ouuttqnnnnno
...ouutqnnnnno
..osssssssssro
...ouuutqnnnno
..ouuuutqnnnno
..ouuuutqnnnno
.ouuuuttqnnnnno
.ouuuuttqnnnmno
.ouuuuttqnnnmno
ouuuuttsqnnnmno
ouuuuttsqnnnmno
ouuuuttsqnnnmnno
ouuuuttsqnnnmnno
osssssrsqnnnmnno
ollllllllllllllo
..oZYXo.oXWo
..oZYXo.oXWo
.oZYYXooXXWo
.ooooooooooo
"""), (25, 38, """
..UUTo
.UTTRQo
.UTTRQo
.UTTRQo
.UTTRQo
.UTTRQo
.TRRQo
.oQQQo
o334o
ou34o
o33uo
ou34o
o2to
.oo
"""), 'HEAD', (15, 16, """
......AAAAAAAAA
....AAAEEDEEFFCAAA
...AEEDDDDDEEFFFFCAA
..AEEDDDDDDDEEEFFFFCA
.AEEDDDDDCDDDEEEFFFFCA
.AEEDDDDDDCDDDEEEFFFCA
.AEEDDDEDDDCDDDEEEFFFCA
..EEDDDEEDDDCDDDEEFFFCA
...EEDDDEEDDCCDDDEEFFCA
....EEDDDEEDDCDDDEEFFCA
.....EEDDEEDDCCDDDEEFCA
......EEDDEEDDCDDDEEFCA
.......EEDDEDDCCDDDEECA
........EEDDEDDCDDDDECA
..........EEDDDDCDDCDCA
...........AEEDDDDCCCA
............AAEECCCAA
"""), (15, 13, """
........rrrrrrrrr
.....rruuuttttttsrr
...ruuuuuttttttttssrr
..ruusuuutttttttttsssr
..ruusuuuttttttttttsssr
...ruusuuutttttttttsssr
....ruussuuttttttttsssr
......ruussuttttttttssr
........ruusssttttttssr
..........ruusssssstsr
............rrrrrrrrr
"""), (32, 31, """
.AAAA
AEEFCA
AEEECA
ACADEA
ADFEA
AEEFCA
AEEECA
ADFEA
AEEFCA
AEEECA
ADFEA
ACDEA
.rssr
.ADEA
ACDEA
.AAA
""")]}
WALK['mercy'] = {'shoe': (4, None), 'arm': 'rolled', 'skirt': 20,
    'S': ['body:21', 'L', 'R', 'head', 'head', 'head', 'hair:6'], 'N': ['body:21', 'L', 'R', 'head', 'head', 'head', 'tail:6'], 'E': ['body:21', 'near', 'head', 'head', 'head', 'hair:6'], 'W': ['body:21', 'near', 'head', 'head', 'head', 'hair:6']}
BLACK['mercy'] = {'pal': {}}
NW['marian'] = {
    'N': [(15, 37, """
oooooo22222oooooo
oqqnnnnmmmnnnnnmo
oqnnnnnnnnnnnnnmo
.oqnnnnnmnnnnnmo
.oqnnnnnmnnnnnmo
.oqnnnnnmnnnnnmo
..oqnnnnmnnnnmo
..orrrrruurrrro
..oqnnnuttutnmo
..oqnnnutnutnmo
..oqnnnutnutnmo
..oqnnnnmnnnnmo
.oqnnnnmnmnnnnmo
.oqnnnnmnmnnnnmo
.oqnnmnmnmnmnnmo
.oqnnmnmnmnmnnmo
oqnnnmnmnmnmnnnmo
oqnnnmnmnmnmnnnmo
oqnnnmnmnmnmnnnmo
oqnnmnnmnmnnmnnmo
olllllllllllllllo
...oZYXo.oZYXo
...oZYXo.oZYXo
..oZYYXo.oZYYXo
..oooooo.oooooo
"""), 'SL_EASY', 'SR_EASY', 'HEAD', (12, 15, """
.......AAAAAAAAAAA
.....AAEFDAEFDAEFDAA
....AEFFDAEFDDAEFDDCA
...AEFDAAEEDCAEEDCADCA
..AEFDAEEACCAEEACCAEDCA
..AEDAEFEEDDCDDEDDAEDCA
.AEFAEFFEEDDCDDEEDDAEDCA
.AEDAEFEEDDDCDDEEDDDADCA
.ADCAEFEEDDCCDDEEDDDACCA
.AACEEFEEDDCDDDEEDDDCCAA
AEAEEFEEDDCDDDEEDDDDCCA
AEAEEEEDDDCDDDEEDDDDCCA
AEAEEEDDDDCDDDEEDDDDCCA
AE.AEEDDDDCDDEEDDDDCCA
AE.ADEDDDDCDDEEDDDCCCA
AE..ACDDDDCDDEDDDCCCA
.....ACDDDCDDEDDCCCA
......AACDCDDDDCCAA
........AACCCCCAA
""")],
    'W': [(17, 37, """
....oooooooooo
....oqqnnnnnno
...ottqnnnnnno
..ottutqnnnnno
..ottutqnnnnno
..ottutqnnnnno
..ottutqnnnnno
...ottuqnnnnno
..orrrrrrrrrro
...ottutqnnnno
..ottuttqnnnno
..ottuttqnnnno
.ottuttsqnnnnno
.ottuttsqnnnmno
.ottuttsqnnnmno
ottuttusqnnnmno
ottuttusqnnnmno
ottuttusqnnnmnno
orrrrrrrqnnnmnno
oqnnnmnnnnnnnnmo
ollllllllllllllo
..oZYXo.oXWo
..oZYXo.oXWo
.oZYYXooXXWo
.ooooooooooo
"""), 'W_EASY', 'HEAD', (15, 15, """
......AAAAAAAAAA
....AEEEADFEADFCAA
...AEEFEADDFEADDFCAA
..AEEEACDEEACDEEADFCA
.AEEACCAEEACCADEEADFCA
.AEEDDDDDDDDDEEFFEADCA
.AEEDDDDDDCDDDEEFFEAFCA
..EEDDDEDDDCDDDEEFEADCA
...EEDDEEDDDCDDEEFEACCA
....EEDDEEDDDCDDEEFECAA
.....EEDDEEDDDCDDEEFCA
......EEDDEEDDDCDDEECA
.......EEDDEEDDDCDDECA
........EEDDEEDDCDDCA
.........EEDDEDDCDDCA
..........EEDEDDCDCA
...........EEDDDCDCA
............AEEDCCA
.............ACCCA
..............AAA
""")]}
WALK['marian'] = {'shoe': (5, None), 'arm': 'long', 'skirt': 20,
    'S': ['body:21', 'L', 'R', 'head', 'head'], 'N': ['body:21', 'L', 'R', 'head', 'head'], 'E': ['body:21', 'near', 'head', 'head'], 'W': ['body:21', 'near', 'head', 'head']}
BLACK['marian'] = {'pal': {}}
NW['hettie'] = {
    'N': [(15, 40, """
oooooo22222oooooo
oqqnnnnmmmnnnnnmo
oqnnnnnnnnnnnnnmo
.oqnnnnnmnnnnnmo
.oqnnnnnmnnnnnmo
.oqnnnnnmnnnnnmo
.orrrrrruurrrrro
.oqnnnnuttutnnmo
.oqnnnnutnutnnmo
.oqnnnnutnutnnmo
oqnnnnnnmnnnnnnmo
oqnnnnnnmnnnnnnmo
oqnnnmnnmnnnmnnmo
oqnnnmnnmnnnmnnmo
oqnnnmnnmnnnmnnmo
oqnnnmnnmnnnmnnmo
olllllllllllllllo
...oZYXo.oZYXo
...oZYXo.oZYXo
...oZYXo.oZYXo
..oZYYXo.oZYYXo
..oooooo.oooooo
"""), ('SL_EASY', -1, 2), ('SR_EASY', -1, 2), ('HEAD', 0, 4), (12, 19, """
........AAAAAAAAA
.....AAAEFFEEDDDDAAA
....AEEFFFEEDDDDDDDCA
...AEFFFFEEDCDDDDDDDCA
..AEFFFFEEDDCDDEDDDDDCA
..AEFFFEEDDDCDDEEDDDDCA
.AEFFFEEDDDCCDDEEDDDDDCA
.AEFFEEDDDDCDDDEEDDDDDCA
.AEFFEEDDDCCDDEEDDDDDDCA
AEEFEEDDDDCDDDEEDDDDDCCA
AEEEEDDDDCCDDEEDDDDDDCCA
AEEEDDDDDCDDDEEDDDDDCCCA
AEDDDDDDCCDDEEDDDDDDCCCA
AECDDDDDCDDDEEDDDDDCCCA
AEACDDDDCDDDEDDDDDCCCA
...AACDDCDDDEDDDDCCAA
.....AAACDDDDDCCAAA
........AAAAAAAAA
"""), (9, 13, """
..........ooooooooo
.......ooofffeeeeeeooo
......offfeeefeeefeeddo
.....offfeeeefeeefeeeddo
.....offeeeeeeeeeeeeeddo
.....olllllllllllllllllo
..ooofffeeeeeeeeeeeeedddooo
.offfeefeeefeeefeeefeddddddo
offfeeefeeefeeefeeefeeedddddo
.ooodddeeeeeeeeeeeeedddddooo
....ooooooooooooooooooooo
""")],
    'W': [(18, 40, """
...oooooooooo
...oqqnnnnnnlo
..outqnnnnnnlo
.ouutqnnnnnnlo
.ouutqnnnnnnlo
.ouutqnnnnnnlo
.osssqnnnnnnlo
.ouutqnnnnnnlo
.ouutqnnnnnnnlo
.ouutqnnnnnnnlo
ouuttqnnnmnnnlo
ouuttqnnnmnnnlo
ouuttqnnnmnnnnlo
ouuttqnnnmnnnnlo
orrrrqnnnmnnnnlo
oqnnnmnnnnnnnnmo
ollllllllllllllo
..oZYXo.oXWo
..oZYXo.oXWo
..oZYXo.oXWo
.oZYYXooXXWo
.ooooooooooo
"""), ('W_EASY', 0, 2), ('HEAD', -2, 4), (12, 19, """
.....AAAEEDEEFFCAAA
...AEEDDDDDDEEFFFECA
..AEEDDDDDEEDDEEFFFCA
.AEEDDDDDDEFEEDEEFFFCA
.AEEDDDDCDDEFEEDEEFFCA
.AEEDDEDDCDDEFEEDEEFECA
..EECDDEDDCDDEEEDDEFECA
....E.EDEDDCDDEEDDEEECA
.......EEDDCCDDEEDDEECA
........EEDDCDDEEDDEECA
..........EECDDEEDDEECA
............EECDDEDDCA
.............EEDDDDCA
..............AACCAA
"""), (9, 13, """
..........ooooooooo
.......ooofffeeeeeeooo
......offfeeefeeefeeddo
.....offfeeeefeeefeeeddo
.....offeeeeeeeeeeeeeddo
.....olllllllllllllllllo
..ooofffeeeeeeeeeeeeedddooo
.offfeefeeefeeefeeefeddddddo
offfeeefeeefeeefeeefeeedddddo
.ooodddeeeeeeeeeeeeedddddooo
....ooooooooooooooooooooo
""")]}
WALK['hettie'] = {'shoe': (5, None), 'arm': 'long', 'skirt': 16, 'low': 3,
    'S': ['body:17', 'L', 'R', 'head', 'head', 'head'], 'N': ['body:17', 'L', 'R', 'head', 'head', 'head'], 'E': ['body:17', 'near', 'head', 'head', 'head'], 'W': ['body:17', 'near', 'head', 'head', 'head']}
BLACK['hettie'] = {'pal': {}}
_CORER = """
.cd.
.ed.
.sto
.sto
..o.
"""
HOLD['hettie'] = {'S': ('L', -1, -1, _CORER), 'N': ('R', -1, -1, _CORER), 'E': ('near', -1, -1, _CORER)}

# ---- Winifred on her feet: the way in and out of a car (women_nw_g.UP); at her place she is on her knees
NW['winifred_up'] = {
    'N': [(15, 37, """
oooooo22222oooooo
oqqnvnnnnnnnvnnmo
oqnnvvnnnnnvvnnmo
.oqnnvvnnnvvnnmo
.oqnnnvvnvvnnnmo
.oqnnnnvvvnnnnmo
..oqnnnnvnnnnmo
..oqnnnnnnnnnmo
..oxxxxvvyyxxxo
..oqnnvvyvvynmo
..oqnvvynnvvymo
..oqnvvnnnnvvmo
.oqnnnvnnnnvnnmo
.oqnnnmnnnnmnnmo
.oqnnmnnnnnmnnmo
.oqnnmnnnnnmnnmo
oqnnnmnnnnnmnnnmo
oqnnnmnnnnnmnnnmo
oqnnnmnnnnnmnnnmo
oqnnmnnnnnnnmnnmo
olllllllllllllllo
...oZYXo.oZYXo
...oZYXo.oZYXo
..oZYYXo.oZYYXo
..oooooo.oooooo
"""), (12, 38, """
..oUUU
.oUUTT
.oUTTR
.oUTTR
.oUTRo
.oUTRo
.oTRo
.oQQo
.o43o
.o43o
.o43o
.o433o
.o332o
..ooo
"""), (28, 38, """
TTRo
TTTRo
oTTRo
oTTRo
.oTRo
.oTRo
.oTRo
.oQQo
.o32o
.o32o
.o32o
.o332o
.o322o
..ooo
"""), 'HEAD', (12, 15, """
........rrrrrrrrr
......rruuuuuttttrr
.....ruuuuuuttttttsr
....ruuuuuutttttttssr
...ruuuuuutttttttttssr
..ruuuuuuttttttttttsssr
..ruuusuutttttttsttsssr
..ruuutsuttttttststtssr
..ruuuttsutttttsttsttsr
..rsuuuttsutttstttttsrr
..rsssuuutsutstttssssrr
ACDrsssssuuttttssssssrA
AEDrrsssssrrrsssssrrCCA
AEDDDrrrrruturrrrrDDCCA
.AEDDDCCrututrCDDDDCA
..ACDDDCrutsrDDDDDCA
....AACDCrutsrCDDCA
.......AAA.rtsr.AAA
...........rrrr
""")],
    'W': [(17, 37, """
....oooooooooo
....ovvqqnnnno
...ovvyqnnnnno
..ovvvyqnnnnno
..ovvvyqnnnnno
..ovvvyqnnnnno
..ovvyyqnnnnno
...ovvyqnnnnno
..oxxxxxxxxxxo
...ovvvyqnnnno
..ovvvvyqnnnno
..ovvvvyqnnnno
.ovvvvyyqnnnnno
.ovvvvyyqnnnmno
.ovvvvyyqnnnmno
ovvvvyyxqnnnmno
ovvvvyyxqnnnmno
ovvvvyyxqnnnmnno
ovvvvyyxqnnnmnno
oxxxxxxxqnnnmnno
ollllllllllllllo
..oZYXo.oXWo
..oZYXo.oXWo
.oZYYXooXXWo
.ooooooooooo
"""), (25, 38, """
..UUTo
.UTTRQo
.UTTRQo
.UTTRQo
.UTTRQo
.UTTRQo
.TRRQo
.oQQQo
o334o
o334o
o334o
o334o
o23o
.oo
"""), 'HEAD', (14, 16, """
........rrrrrrrrr
.....rruuuttttttsrr
...Aruuuuutttttttssrr
..ADEruuuuuttttttttssr
.ADDEruuuustttttttttssr
.ACDDEruuuusttttttttssr
.ADCDDEruuuustttttttssr
..BDCDDEruuuusttttttssr
...BDCDDEruuuustttttssr
....BDCDDErusuustttttsr
.....BDCDDEruuussttstsr
.......BDCDDErusssstsr
........BDDCDErsssssrr
.........BCCDDErrrrrrurr
..........BCCDDDDDCArutur
...........AACDDCAA..rttr
....................rtur
.....................rr
""")]}
WALK['winifred_up'] = {'shoe': (4, None), 'arm': 'rolled', 'skirt': 20,
    'S': ['body:21', 'L', 'R', 'head', 'head'], 'N': ['body:21', 'L', 'R', 'head', 'head'], 'E': ['body:21', 'near', 'head', 'head'], 'W': ['body:21', 'near', 'head', 'head']}
BLACK['winifred_up'] = {'pal': {}}
UP = {'winifred': 'winifred_up'}

# ---- empty hands (OWNER_QUEUE 181, 183): standing and walking nobody has their work in the hand; it is there where they work and nowhere else. EMPTY[id]: a facing {part's
# place in the list: the arm that hangs there instead, or None: put away}, by day and in mourning alike (what BLACK says for a part goes before it). June keeps the bag on her strap
EMPTY = {
    'nell': {'S': {3: 'SR_BARE'}, 'E': {1: None}, 'N': {1: 'SL_BARE'}, 'W': {2: 'W_BARE'}},
    'june': {'S': {3: None}, 'E': {0: None, 1: None}, 'N': {2: None}, 'W': {3: 'W_EASY', 8: None, 9: None}},
    'ida': {'S': {2: None, 3: 'SR_EASY'}, 'E': {1: None}, 'N': {0: 'SL_EASY'}, 'W': {1: None, 2: 'W_EASY'}},
    'thrale': {'S': {2: 'SR_EASY', 3: None}, 'E': {1: None}, 'N': {0: 'SL_EASY'}, 'W': {1: None, 2: 'W_EASY'}},
    'rand': {'S': {1: None, 2: 'SL_EASY', 3: 'SR_EASY'}, 'E': {1: None, 2: 'E_EASY'}, 'N': {0: 'SL_EASY', 1: 'SR_EASY'}, 'W': {1: None, 2: 'W_EASY'}},
    'hester': {'S': {2: 'SR_LOW', 3: None}, 'E': {1: None, 2: None}, 'N': {0: 'SL_LOW'}, 'W': {1: None, 2: 'W_LOW'}}}
for _w in ('cora', 'orla', 'della', 'tess'):             # what stays home for a funeral stays at work every other day
    EMPTY[_w] = {f: dict(BLACK[_w][f]) for f in 'SENW' if f in BLACK[_w]}
# hanging arms of their own: Hester is a row shorter in the arm and stands 3 px lower; Nell's sleeves are pushed up
LOW = {'SR_BARE': (30, 38, """
TRo....
TTRo...
oTTRo..
oTRRo..
oTTRo..
.oUTRo.
.oUUTo.
..o332o
..o332o
..o332o
..o32o.
..o332o
..o322o
...ooo.
"""), 'SL_BARE': (12, 38, """
....oUT
...oUTT
..oUTTo
..oUTRo
..oUTRo
.oUTRo.
.oUUTo.
o433o..
o433o..
o433o..
.o32o..
o433o..
o332o..
.ooo...
"""), 'W_BARE': (24, 38, """
...UUo.
..QUUTo
..QUTRo
..QUTRo
.QUTTRo
.QUTRo.
.QUUTo.
.QRRRo.
.o333o.
.o332o.
.o32o..
o332o..
o322o..
.ooo...
"""),
       'SL_LOW': (10, 41, """
..oqqq
.oqqnn
.oqnnm
.oqnmo
.oqnmo
.oqmo.
.oqmo.
.oUTo.
.oUTo.
.o43o.
.o433o
.o332o
..ooo.
"""), 'SR_LOW': (31, 41, NW['hester']['N'][2][2]), 'W_LOW': (24, 41, """
..nqqo.
.lqnnmo
.lqnnmo
.lqnnmo
.lqnnmo
.lqnmo.
.lqnmo.
lUTRo..
lUTRo..
o433o..
o332o..
o32o...
.oo....
""")}
