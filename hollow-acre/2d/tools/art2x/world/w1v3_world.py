"""w1v3_world: the valley, third design (W1 v3), as data, built round the new story (docs/STORY_V2.md §0, §11, §12).

The owner on v2: "I think it doesn't really capture the uniqueness, aliveness, terrain and vast open world need and beauty
as Sun Haven." The brief for v3:
- vast (at least today's 528 x 610 paces);
- every district a biome of its own;
- real terrain drama;
- alive;
- beautiful in the game's own view.
The study is WORLD_STUDY.md.

Units are paces (one tile: 32 game px, 64 art px at 2x). The valley is 600 x 640 paces, about 30 x 58 desktop screens.
x runs east, y south.

The shape: a bowl. A rim of high woods (level 3) runs all the way round, with the No. 9's line on top of it: a ring with
a viaduct, two tunnels, Marrow Halt, and the Unlit Halt's dead spur running out into the dark. Old Marrow's burnt plateau
juts in from the north rim. The Marrow River rises on it and falls off its lip by the quarry and the falls stair. It runs
past the Deep Corn and the town, under the Wickham bridge, and into Black Lake, the Company's reservoir over the drowned
village. Below the dam the outflow crosses the Low Fields and is swallowed by the Sink. Near the middle stands the Acre,
the Hollow's hill with its post. The farm faces it from the north, the corn wraps its east side, and the roads run round
it like a wheel.

Every place is a record (an id, a position, a size), so the story can move, add or drop places and the drawings follow.
`STORY` maps the story bible's place ids (§12.2) to the records here.
"""
import math

W, H = 600, 640


def blob(cx, cy, rx, ry, seed=0, n=28, wob=.16):
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        r = 1 + wob * math.sin(a * 3 + seed) + wob * .6 * math.sin(a * 5 + seed * 2.3) + wob * .3 * math.sin(a * 9 + seed * 1.7)
        pts.append((round(cx + math.cos(a) * rx * r, 1), round(cy + math.sin(a) * ry * r, 1)))
    return pts


def rough(pts, amp, seed, step=7.0):
    """break every long straight edge into a natural one (two octaves of smooth noise, the same at every scale)"""
    out = []
    n = len(pts)
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        L = math.hypot(x1 - x0, y1 - y0)
        k = max(1, int(L / step))
        nx, ny = (-(y1 - y0) / L, (x1 - x0) / L) if L else (0, 0)
        for j in range(k):
            t = j / k
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            d = (math.sin(x * .061 + seed) + math.sin(y * .053 + seed * 1.7)) * .5 * amp + \
                (math.sin(x * .19 + y * .07 + seed * 2.9) + math.sin(y * .17 - x * .05 + seed)) * .25 * amp
            if j == 0:
                d *= .3
            out.append((round(x + nx * d, 1), round(y + ny * d, 1)))
    return out


# the valley's floor inside the rim (clockwise from the north-west); Old Marrow's plateau bites in from the north
FLOOR = [(56, 140), (100, 96), (170, 84), (214, 98), (236, 120), (290, 126), (350, 124), (410, 122), (448, 104), (500, 86),
         (548, 104), (570, 150), (574, 220), (566, 300), (576, 380), (566, 460), (574, 530), (548, 590), (470, 606), (380, 598),
         (300, 612), (210, 600), (120, 598), (64, 566), (34, 500), (30, 420), (42, 350), (30, 280), (36, 200)]

# ---------------------------------------------------------------- elevation (later polygons override earlier ones)
# -2 the Sink's throat and the quarry's pit, -1 the Fen's basin and the Low Fields, 0 the valley floor, 1 rises, terraces
# and the Acre, 2 the slopes under the rim, 3 the rim and Old Marrow's plateau
LEVELS = [
    (3, [(0, 0), (600, 0), (600, 640), (0, 640)]),                                                          # the rim, all round
    (2, [(46, 150), (96, 104), (170, 94), (210, 108), (228, 130), (300, 136), (420, 132), (452, 114), (504, 98), (544, 116),
         (562, 156), (566, 226), (558, 300), (568, 380), (558, 460), (566, 528), (540, 580), (468, 596), (380, 588), (300, 600),
         (210, 590), (124, 588), (74, 558), (44, 500), (40, 420), (52, 350), (40, 280), (46, 206)]),           # the slopes under the rim
    (0, [(84, 190), (130, 150), (190, 150), (240, 150), (300, 150), (380, 146), (452, 140), (510, 132), (540, 160), (548, 230),
         (540, 300), (548, 380), (536, 460), (540, 520), (516, 566), (450, 574), (380, 566), (300, 576), (210, 566), (130, 560),
         (90, 530), (70, 470), (70, 410), (80, 350), (70, 290), (76, 236)]),                                 # the valley floor
    (2, [(60, 120), (180, 110), (214, 128), (200, 190), (150, 220), (100, 230), (64, 210)]),                 # the Birches' slope (north-west)
    (2, [(452, 120), (548, 112), (556, 170), (520, 200), (470, 190)]),                                       # the Pine heights (north-east)
    (1, blob(290, 307, 7, 4.5, .6)),                                                                         # THE ACRE: the Hollow's hill
    (1, [(410, 252), (470, 248), (478, 272), (450, 286), (414, 282)]),                                       # Church Hill
    (1, [(150, 300), (210, 296), (232, 330), (214, 372), (160, 380), (138, 344)]),                           # the west rise (Route 9's bend)
    (1, [(470, 440), (548, 430), (560, 470), (548, 560), (520, 572), (486, 520)]),                           # Black Lake's east bank
    (-1, [(502, 196), (544, 192), (552, 250), (540, 300), (506, 304), (494, 250)]),                          # the Fen's basin
    (-1, [(150, 520), (260, 506), (380, 512), (470, 540), (500, 570), (380, 572), (260, 578), (150, 566)]),   # the Low Fields
    (-1, blob(196, 540, 26, 18, 1.1)),                                                                       # the Sink, stepping down
    (-2, blob(198, 544, 16, 10, 1.1)),
    (1, blob(330, 150, 26, 15, 2.2)),                                                                        # Thorne's quarry, stepping down
    (0, blob(330, 153, 19, 11, 2.2)),
    (-1, blob(330, 155, 12, 7, 2.2)),
    (-2, blob(330, 157, 6, 4, 2.2)),
]
_SHARP = {5}
LEVELS = [(lv, p if i < 3 or i in _SHARP else rough(p, 5.5, i * 1.3)) for i, (lv, p) in enumerate(LEVELS)]
LEVELS[1] = (2, rough(LEVELS[1][1], 7, 1.1))
LEVELS[2] = (0, rough(LEVELS[2][1], 7, 2.3))

# ---------------------------------------------------------------- water
RIVER = [((330, 40), 1.4), ((336, 60), 1.6), ((348, 80), 1.8), ((364, 100), 2.0), ((376, 116), 2.4), ((380, 128), 3.4),
         ((386, 140), 3.0), ((398, 160), 2.8), ((418, 180), 2.9), ((440, 200), 3.0), ((462, 222), 3.1), ((478, 248), 3.2),
         ((488, 276), 3.3), ((492, 304), 3.4), ((494, 330), 3.5), ((496, 352), 3.6), ((500, 378), 3.7), ((504, 404), 3.9),
         ((508, 426), 4.4)]
STREAMS = [
    [((520, 568), 1.4), ((480, 572), 1.5), ((420, 560), 1.5), ((360, 552), 1.5), ((300, 548), 1.4), ((250, 548), 1.3), ((214, 546), 1.2)],   # the dam's outflow, into the Sink
    [((148, 26), .7), ((150, 60), .8), ((148, 110), .9), ((150, 150), .9), ((166, 190), 1.0), ((190, 230), 1.0), ((226, 262), 1.1), ((262, 280), 1.1), ((330, 298), 1.2), ((384, 304), 1.3), ((440, 312), 1.4), ((492, 318), 1.5)],  # Birch Run, past the farm to the river
    [((526, 210), .9), ((516, 240), 1.0), ((508, 266), 1.1), ((494, 290), 1.2)],                              # the Fen's drain
]
LAKES = [
    [(470, 422), (502, 416), (540, 420), (556, 450), (552, 494), (540, 530), (528, 556), (500, 560), (472, 540), (458, 500),
     (450, 460)],                                                                                         # Black Lake (the reservoir)
    blob(383, 136, 10, 5.5, .2),                                                                          # the falls' plunge pool
    blob(330, 34, 6, 4, .4),                                                                              # Old Marrow's spring
    blob(408, 372, 12, 7, 1.7),                                                                           # the town's millpond (Otto's dock)
    blob(330, 157, 5, 3, 2.2),                                                                            # the quarry's pool
]
ISLANDS = [blob(520, 470, 7, 5, 2.6), blob(490, 500, 4, 3, 3.9), blob(534, 512, 5, 3.5, 1.2)]
FALLS = [(380, 122), (520, 562)]

# ---------------------------------------------------------------- districts: each a biome of its own
DISTRICTS = [
    ('meadow', [(0, 0), (600, 0), (600, 640), (0, 640)]),
    ('rim', [(0, 0), (600, 0), (600, 640), (0, 640)]),            # the rim woods (the floor's districts are cut out of it)
    ('valley', FLOOR),
    ('birch', [(56, 140), (100, 96), (170, 84), (214, 100), (236, 140), (220, 200), (170, 236), (110, 240), (66, 216)]),
    ('ash', [(214, 0), (452, 0), (448, 104), (410, 122), (350, 124), (290, 126), (236, 118), (214, 96)]),
    ('pine', [(448, 104), (500, 86), (548, 104), (570, 150), (560, 196), (520, 206), (470, 196), (452, 140)]),
    ('quarry', [(290, 128), (376, 128), (372, 176), (330, 182), (296, 170)]),
    ('farm', [(230, 252), (290, 246), (330, 262), (334, 298), (318, 312), (290, 338), (250, 336), (228, 300)]),
    ('acre', blob(290, 307, 10, 6.5, .6)),
    ('corn', [(306, 300), (330, 280), (326, 220), (340, 196), (374, 184), (404, 196), (418, 236), (410, 262), (396, 300),
              (378, 334), (340, 344), (310, 336)]),
    ('town', [(388, 250), (476, 244), (486, 300), (480, 352), (440, 386), (392, 386), (380, 330), (396, 300)]),
    ('wickham', [(498, 318), (546, 314), (556, 360), (530, 384), (500, 380)]),
    ('fen', [(496, 186), (548, 186), (558, 250), (548, 310), (500, 310), (488, 250)]),
    ('drowned', [(440, 400), (560, 404), (570, 470), (558, 572), (480, 580), (444, 520)]),
    ('dry', [(30, 260), (110, 250), (160, 270), (150, 340), (100, 380), (40, 384)]),
    ('orchard', [(330, 350), (380, 346), (392, 400), (350, 420), (322, 396)]),
    ('rot', [(130, 470), (230, 452), (262, 500), (240, 560), (170, 572), (120, 536)]),
    ('lowfield', [(240, 506), (380, 506), (470, 530), (500, 572), (380, 578), (262, 582), (240, 560)]),
]

# woods: (species mix, polygon, density)
WOODS = [
    (('pine', 'olive', 'russet', 'pine', 'pine'), [(0, 0), (600, 0), (600, 640), (0, 640)], .92),                       # the rim woods (cut by the floor below)
    (('birch', 'birch', 'birchgold', 'birch', 'birchgold'), [(56, 140), (100, 96), (170, 84), (214, 100), (232, 140), (216, 196), (170, 230), (110, 236), (66, 212)], .9),
    (('burnt', 'burnt', 'burnt', 'dead', 'pine'), [(214, 0), (452, 0), (446, 100), (410, 118), (350, 118), (290, 120), (236, 112), (214, 94)], .32),
    (('pine', 'pine', 'olive', 'pine'), [(448, 104), (500, 86), (548, 104), (568, 150), (556, 192), (520, 200), (470, 190), (454, 140)], .92),
    (('russet', 'olive', 'russet', 'pine', 'olive'), [(200, 230), (236, 246), (232, 300), (220, 330), (196, 300)], .75),   # the woods behind the farm
    (('dead', 'dead', 'willow', 'dead', 'bush'), [(496, 186), (548, 186), (558, 250), (548, 310), (500, 310), (488, 250)], .26),
    (('rot', 'dead', 'rot', 'dead', 'olive'), [(130, 470), (230, 452), (262, 500), (240, 560), (170, 572), (120, 536)], .62),
    (('apple', 'apple', 'apple', 'dead', 'apple'), [(330, 350), (380, 346), (392, 400), (350, 420), (322, 396)], .34),
    (('russet', 'olive', 'russet', 'pine'), [(80, 400), (160, 390), (230, 420), (240, 460), (130, 470), (80, 450)], .7),     # the south-west woods
    (('olive', 'russet', 'pine'), [(420, 400), (450, 420), (448, 480), (424, 500), (400, 470)], .5),
    (('olive', 'russet', 'willow'), [(540, 380), (566, 380), (570, 470), (560, 540), (546, 520), (548, 440)], .6),
]
VALLEY_CLEAR = [FLOOR]          # the rim woods stop at the floor's edge (with a ragged fringe)
CLEAR = [(290, 307, 10, 6.5), (282, 300, 9, 5), (330, 34, 9, 7), (300, 60, 9, 6), (258, 70, 8, 6), (360, 70, 10, 7), (330, 150, 26, 16),
         (520, 470, 7, 5), (196, 540, 26, 18), (180, 104, 9, 7), (120, 170, 8, 6), (300, 112, 10, 6), (500, 140, 10, 7)]

# ---------------------------------------------------------------- the ways: a wheel round the Acre, a ring on the rim
ROADS = [
    # Route 9: in over the west rim (the drive in), down the switchbacks, past the Pine Rest and Pruitt's, south of the
    # Acre, into Main Street; it loops back on itself at the county line (only the good ending opens it)
    ('road', [(0, 330), (24, 328), (40, 318), (56, 330), (44, 344), (66, 352), (100, 346), (140, 344), (180, 350), (230, 352),
              (262, 320), (280, 317), (300, 317.4), (320, 322), (350, 338), (384, 344), (410, 336), (440, 334), (476, 332)]),
    ('lane', [(278, 302), (276, 310), (278, 316.6)]),                                                 # the farm lane, past the Acre to Route 9
    ('path', [(282, 313), (290, 314), (298, 313), (300, 307), (298, 301.5), (290, 300.6), (283, 301.5), (280.5, 307), (282, 313)]),   # the bounds path
    # the wheel: a ring lane round the corn and the Acre, and its spokes
    ('lane', [(262, 320), (256, 300), (264, 262), (300, 240), (326, 200), (360, 184), (380, 170)]),          # north to the quarry and the falls
    ('lane', [(384, 344), (402, 300), (420, 262), (440, 228), (460, 206)]),                               # Church Hill to the Fen road
    ('lane', [(320, 322), (330, 380), (360, 420), (400, 440), (440, 424), (462, 420)]),                   # south to Black Lake's north shore
    ('lane', [(230, 352), (200, 400), (190, 450), (200, 500), (240, 520), (300, 528), (380, 530), (440, 520), (470, 540)]),  # the outer south road
    ('lane', [(180, 350), (150, 300), (130, 250), (130, 200)]),                                         # the Birches road
    ('stair', [(380, 170), (392, 156), (398, 140), (402, 126), (396, 114), (400, 100)]),                 # the falls stair (rockfall until ch. 7)
    ('path', [(400, 100), (380, 86), (350, 74), (330, 60), (320, 44)]),                                  # Old Marrow, to the spring
    ('path', [(350, 74), (300, 80), (270, 92), (300, 112)]),                                             # the footings and the lookout
    ('lane', [(476, 332), (490, 336), (500, 344)]),                                                     # Main Street to the Wickham bridge
    ('board', [(486, 344), (506, 346)]),                                                                # the Wickham bridge (out in the flood, then rebuilt)
    ('lane', [(506, 346), (520, 346), (536, 348), (548, 350)]),                                         # Wickham's street
    ('lane', [(530, 346), (534, 320), (540, 300)]),                                                     # to Greyfield Rest
    ('board', [(526, 300), (520, 270), (530, 244), (518, 220)]),                                        # the Fen's boardwalk
    ('lane', [(476, 332), (500, 300), (520, 260)]),
    # the rim road: up from Wickham's end of the valley to the Company gate and Marrow Halt
    ('lane', [(548, 350), (556, 330), (560, 300)]),
    ('stair', [(560, 300), (572, 280), (566, 262), (580, 246)]),
    # the town's streets
    ('lane', [(412, 334), (412, 352), (420, 364)]), ('lane', [(446, 334), (448, 356), (436, 372)]), ('lane', [(428, 334), (430, 296), (432, 280)]),
    ('stair', [(432, 296), (434, 286), (436, 278)]),
    # the No. 9's ring on the rim: round the valley, over the viaduct (by the Birches' ravine), through two tunnels
    ('rail', [(30, 120), (80, 60), (160, 40), (230, 30), (300, 20), (380, 22), (450, 30), (520, 40), (575, 80), (586, 160),
              (584, 260), (586, 360), (588, 460), (582, 560), (540, 618), (460, 626), (380, 622), (300, 628), (210, 624),
              (120, 620), (50, 590), (16, 500), (12, 420), (14, 330), (12, 240), (16, 170), (30, 120)]),
    ('rail', [(588, 560), (600, 580)]),                                                                 # the Unlit Halt's dead spur, into the dark
    ('ferry', [(474, 428), (484, 432), (492, 434)]),                                                    # Nan's ferry to the drowned spire
]

# ---------------------------------------------------------------- places: (kind, x, y, w, d, roof, label)
B = [
    # Hollow Acre: the farmhouse facing the Acre (its lamp window on the front, toward the post), the yard, the field
    ('yard', 282, 303, 22, 8, '', ''), ('farmhouse', 282, 300, 8, 5, 'slate', "Grandpa's farmhouse"), ('shed', 296, 298, 4, 3, 'rust', ''),
    ('barn', 266, 296, 8, 5, 'barn', 'the hen barn'), ('well', 274, 302, 1, 1, '', ''), ('bigoak', 262, 304, 3, 3, '', ''),
    ('woodpile', 290, 301, 2, 1, '', ''), ('plot', 250, 286, 26, 12, '', ''), ('plot', 296, 286, 18, 10, '', ''),
    ('fence', 250, 287, 28, 1, '', ''), ('hay', 304, 300, 3, 2, '', ''), ('sign', 276, 319, 1, 1, '', 'the lane and the gate'),
    # the Acre: the post on its crown (8 paces from the lamp window, 10 from the lane's gate), the share stone, eight stones
    ('post', 290, 306, 1, 1, '', 'the Acre'),
    ('stone', 290.0, 301.4, .6, .4, '', ''), ('stone', 295.7, 303.0, .6, .4, '', ''), ('stone', 298.0, 307.0, .6, .4, '', ''), ('stone', 295.7, 311.0, .6, .4, '', ''), ('stone', 290.0, 312.6, .6, .4, '', ''), ('stone', 284.3, 311.0, .6, .4, '', ''), ('stone', 282.0, 307.0, .6, .4, '', ''), ('stone', 284.3, 303.0, .6, .4, '', ''),
    ('maze', 362, 252, 40, 34, '', 'the Deep Corn'), ('watch', 340, 216, 2, 2, '', ''),
    # Marrow Hollow: Main Street, Coyle's store (its back window toward the corn; the Coyles live over it), the square
    ('house', 398, 330, 8, 5, 'red', "Coyle's store"), ('house', 386, 330, 5, 4, 'brown', "Agnes's"),
    ('garage', 372, 340, 7, 4, 'tin', "Pruitt's"), ('house', 410, 330, 5, 4, 'slate', 'post office'),
    ('house', 420, 330, 5, 4, 'brown', "Dunn's office"), ('hall', 436, 329, 9, 5, 'slate', 'the town hall'),
    ('house', 452, 330, 6, 4, 'red', 'the tavern'), ('house', 466, 330, 5, 4, 'brown', "Bell's Feed"),
    ('square', 432, 352, 22, 12, '', 'the square'), ('fountain', 432, 347, 2, 1, '', ''), ('tower', 452, 344, 2, 2, '', ''),
    ('stall', 422, 344, 2, 1, 'red', ''), ('stall', 422, 352, 2, 1, 'teal', ''), ('stall', 444, 352, 2, 1, 'brown', ''),
    ('house', 404, 352, 5, 3, 'slate', "Brannock's forge"), ('house', 460, 362, 5, 4, 'red', "Cora's school"),
    ('house', 412, 384, 4, 3, 'brown', "Otto's bait shop"), ('dock', 404, 376, 1, 4, '', 'the pond'),
    ('house', 446, 374, 5, 3, 'brown', "Nell's yard"),
    ('church', 440, 276, 7, 6, 'slate', 'the church'), ('house', 424, 278, 5, 3, 'slate', 'the parsonage'),
    ('graves', 460, 268, 14, 10, '', 'the churchyard'),
    # the falls, the falls stair, Thorne's quarry
    ('label', 380, 122, .1, .1, '', 'the falls'), ('rockfall', 398, 140, 6, 3, '', 'the falls stair'),
    ('crane', 348, 144, 2, 2, '', "Thorne's quarry"), ('hut', 312, 140, 4, 3, 'slate', "Maud's hut"),
    # Old Marrow: nine footings, the hearthstone, the Covenant stone, the lookout
    ('roofless', 300, 66, 6, 4, '', 'Old Marrow'), ('chimney', 262, 60, 1, 1, '', ''), ('chimney', 282, 50, 1, 1, '', ''),
    ('chimney', 346, 50, 1, 1, '', ''), ('chimney', 362, 70, 1, 1, '', ''), ('chimney', 248, 84, 1, 1, '', ''),
    ('covenant', 318, 86, 3, 2, '', 'the Covenant stone'), ('lookout', 300, 116, 2, 2, '', 'the lookout'),
    ('label', 330, 30, .1, .1, '', 'the spring'),
    # the river, Wickham, Greyfield Rest, the Fen
    ('house', 512, 340, 5, 4, 'white', 'the Lantern Inn'), ('house', 522, 342, 4, 3, 'teal', "Dr Ashby's"),
    ('house', 538, 342, 4, 3, 'white', ''), ('chapel', 546, 334, 4, 4, 'copper', 'Wickham chapel'), ('house', 516, 358, 4, 3, 'barn', ''),
    ('house', 530, 360, 4, 3, 'teal', ''), ('label', 496, 352, .1, .1, '', 'the Wickham bridge'),
    ('home', 540, 302, 14, 6, 'brick', 'Greyfield Rest'), ('ironfence', 540, 314, 30, 20, '', ''),
    ('hut', 516, 222, 3, 3, 'slate', ''),
    # Black Lake: the dam, Nan's ferry house, the north shore, the drowned village
    ('house', 468, 420, 5, 4, 'brown', "Nan's ferry house"), ('dock', 474, 428, 1, 4, '', ''), ('boats', 484, 426, 6, 2, '', ''),
    ('label', 452, 414, .1, .1, '', 'the north shore'),
    ('steeple', 498, 431, 2, 2, '', 'the drowned spire'), ('drowned', 488, 444, 3, 2, '', ''), ('drowned', 514, 440, 3, 2, '', ''),
    ('drowned', 506, 462, 3, 2, '', ''), ('dam', 522, 566, 32, 2, '', 'the Company dam'), ('shed', 538, 565, 2.4, 1.6, 'tin', ''),
    # Route 9 West: the county line where the road turns back, the Pine Rest
    ('countyline', 30, 324, 1, 1, '', 'the county line'), ('motel', 100, 340, 14, 3, 'teal', 'the Pine Rest'),
    ('cars', 74, 370, 12, 8, '', ''),
    # the rim: Marrow Halt, the Company gate, the viaduct, the tunnels, the Unlit Halt
    ('station', 584, 238, 4, 3, 'maroon', 'Marrow Halt'), ('gate', 572, 270, 3, 1, '', 'the Company gate'),
    ('viaduct', 150, 46, 26, 5, '', 'the viaduct'), ('tunnel', 300, 20, 4, 2, '', ''), ('tunnel', 300, 628, 4, 2, '', ''),
    ('station', 594, 572, 3, 2.5, 'maroon', 'the Unlit Halt'),
    # the wilds: the Weeping Birches, the Sink, the Low Fields, Quill Orchard, the Pine heights
    ('dolls', 140, 150, 8, 6, '', 'the Weeping Birches'), ('label', 196, 540, .1, .1, '', 'the Sink'), ('mine', 182, 534, 2, 1, '', ''),
    ('pumpkins', 196, 546, 8, 5, '', ''), ('windpump', 330, 540, 2, 2, '', 'the Low Fields'), ('ruin', 400, 548, 5, 3, 'rust', ''),
    ('ruin', 356, 392, 6, 4, 'rust', 'Quill Orchard'), ('cabin', 500, 140, 4, 3, 'brown', 'the Pine heights'),
]

HEDGES = [[(240, 520), (300, 524)], [(320, 530), (370, 534)], [(400, 540), (450, 548)], [(160, 300), (220, 296)],
          [(330, 300), (330, 280)], [(230, 262), (250, 250)]]
FIELDS = [(244, 536, 280, 552, 'wheat'), (290, 536, 320, 552, 'hay'), (330, 556, 370, 570, 'pasture'), (390, 556, 430, 570, 'fallow'),
          (250, 556, 300, 572, 'cabbage'), (440, 556, 470, 572, 'wheat'), (110, 300, 140, 316, 'fallow')]
TOWN_FILL = [(392, 352, 4, 3, 'brown'), (394, 362, 4, 3, 'red'), (470, 350, 4, 3, 'slate'), (470, 372, 4, 3, 'red'),
             (428, 376, 4, 3, 'slate'), (456, 384, 4, 3, 'brown'), (408, 312, 4, 3, 'brown'), (420, 312, 4, 3, 'red'),
             (452, 312, 4, 3, 'slate'), (466, 316, 4, 3, 'brown'), (380, 312, 4, 3, 'slate')]
SCATTER = .07
LAMPS = [(392, 332.6), (404, 332.4), (416, 332.4), (428, 332.2), (440, 332.2), (452, 332.4), (464, 332.4), (420, 345), (444, 345),
         (420, 360), (444, 360), (508, 348), (518, 348), (528, 349), (540, 350), (500, 344), (490, 344), (470, 424), (480, 424)]
SUNK = [(492, 446, 6, 3), (510, 452, 5, 3), (520, 440, 4, 3), (500, 466, 6, 3), (486, 460, 4, 3), (516, 470, 5, 3), (504, 432, 4, 2)]
FOUNDATIONS = [(263.6, 62.6, 5, 3), (283.6, 52.6, 4, 3), (347.6, 52.6, 4, 3), (363.6, 72.6, 5, 3), (249.6, 86.6, 4, 3),
               (322, 60, 4, 3), (276, 74, 4, 3), (338, 96, 4, 3), (262, 100, 4, 3)]

# the story bible's places (§12.2) -> where they stand here
STORY = {
    'farmhouse': (282, 300), 'farm_yard': (282, 303), 'farm_field': (250, 286), 'the_acre': (290, 306), 'bounds_path': (290, 307),
    'deep_corn': (362, 240), 'farm_lane': (278, 316.6), 'church': (440, 276), 'churchyard': (460, 268), 'coyle_store': (398, 330),
    'coyle_home': (398, 326), 'square': (432, 352), 'garage': (372, 340), 'agnes_house': (386, 330), 'pond': (408, 372),
    'forge': (404, 352), 'feed': (466, 330), 'parsonage': (424, 278), 'school': (460, 362), 'post': (410, 330),
    'sheriff': (420, 330), 'nell_yard': (446, 374), 'route9_w': (30, 324), 'bridge': (496, 345), 'wickham': (524, 344),
    'greyfield': (540, 302), 'black_lake': (500, 480), 'drowned': (498, 431), 'falls_stair': (398, 130), 'quarry': (330, 152),
    'old_marrow': (300, 66), 'rim_road': (566, 280), 'marrow_halt': (584, 238), 'rim_line': (300, 20), 'orchard': (356, 392),
    'pine_rest': (100, 340), 'unlit_halt': (594, 572),
}
NAMES = [('THE WEEPING BIRCHES', 70, 112), ('OLD MARROW', 268, 26), ('THE PINE HEIGHTS', 470, 92), ('THE FALLS', 352, 104),
         ('HOLLOW ACRE', 226, 270), ('THE DEEP CORN', 330, 196), ('MARROW HOLLOW', 404, 232), ('WICKHAM', 506, 366),
         ('THE FEN', 504, 178), ('BLACK LAKE', 470, 404), ('ROUTE 9 WEST', 40, 290), ('THE ROT', 140, 470),
         ('THE LOW FIELDS', 300, 512), ('QUILL ORCHARD', 316, 410), ('THE RIM', 250, 600)]

# district identities: what you would know the place by from one screenshot
BIOMES = {
    'farm': ('Hollow Acre', 'honey light on green; the farmhouse facing the Acre, the scarecrow on its post'),
    'acre': ('the Acre', 'a bare low rise never ploughed, eight stones round it, one post on its crown'),
    'corn': ('the Deep Corn', 'a gold-brown sea of corn taller than you, the wind running across it in waves'),
    'town': ('Marrow Hollow', 'slate roofs and ochre walls round a cobbled square, lamps strung over it'),
    'wickham': ('Wickham Crossing', 'a lamp on every post all night, the chapel bell, the river'),
    'fen': ('the Fen', 'black water, white dead trees, boardwalks into the mist, lights that move'),
    'drowned': ('Black Lake', 'indigo water with a church spire standing in it; the dam'),
    'quarry': ('the falls and the quarry', 'the river dropping off the plateau into spray, pale stepped stone'),
    'ash': ('Old Marrow', 'black trunks on grey ash, fog, nine footings, a stone with words on it'),
    'birch': ('the Weeping Birches', 'white trunks in pale gold, close together, dolls in the branches'),
    'pine': ('the Pine heights', 'dark blue-green spires under the rim'),
    'rot': ('the Rot', 'red-brown dead wood, fungus in rings, the Sink that drinks the river'),
    'lowfield': ('the Low Fields', 'open straw fields under the dam, hedgerows, a windpump'),
    'orchard': ('Quill Orchard', 'twisted apple trees gone wild, windfalls in long grass'),
    'dry': ('Route 9 West', 'dusty grass, the motel sign, the road that turns back on itself'),
    'rim': ('the rim', 'dark woods on high ground all round, the No. 9 on its line'),
}

DISTRICTS = [(k, p if k in ('meadow', 'rim', 'valley', 'acre') else rough(p, 11, i * 2.1)) for i, (k, p) in enumerate(DISTRICTS)]
DISTRICTS[2] = ('valley', rough(FLOOR, 6, 4.4))
WOODS = [(m, p if i == 0 else rough(p, 10, i * 1.9), d) for i, (m, p, d) in enumerate(WOODS)]

# ---------------------------------------------------------------- the story's sightlines (STORY_V2 §12.1), checked in w1v3_check
# A desktop screen shows 20 x 11.25 paces (a phone held upright 12 x 26). "Sees" here means: both on one screen.
SCREEN = (20.0, 11.25)
SIGHTLINES = [
    ('1 the lamp window and the post see each other', (282, 297), (290, 306), 'screen'),
    ('2 the post seen from the lane where it meets Route 9', (278, 316.6), (290, 306), 'screen'),
    ('3 the rim line on the skyline from the farm and the square', (282, 300), (300, 20), 'far'),
    ('4 the church bell tower seen from the farm', (282, 300), (440, 270), 'far'),
    ('5 the whole valley from the Old Marrow lookout, the Acre near its middle', (300, 116), (290, 308), 'far'),
    ('6 from Coyle\'s back window toward the corn', (398, 326), (386, 320), 'screen'),
    ('7 the drowned spire above the water from the shore', (494, 420), (498, 431), 'screen'),
]
