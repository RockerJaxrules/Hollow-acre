"""w1v2_world: the redesigned valley as data (W1 v2; owner: "I want a full redesign for map layout inspired off the beauty
and detail of the layout of Sun Haven. It's fine if it forces everyone to start over.").

Units are tiles (one pace, 32 game px, 64 art px at 2x). The valley is 288 x 256 tiles: 14 x 23 desktop screens, about
a quarter of today's area, so nothing is an empty run. x runs east, y south. Every one of our places is here; the
geography is new: a bowl under a northern escarpment, the Marrow River falling from Old Marrow's spring past the farm,
through the town's meadows to Wickham and into the drowned reservoir, dammed above the Low Fields; the railway leaves by a
tunnel in the southern rim. Nothing in here is taken from another game.
"""

W, H = 288, 256

# ---------------------------------------------------------------- elevation: later polygons override earlier ones
# level -1 the Fen's basin, 0 the valley floor, 1 terraces and hills, 2 the escarpment, 3 the high plateaus
LEVELS = [
    (2, [(0, 0), (288, 0), (288, 66), (262, 72), (240, 66), (214, 64), (188, 58), (160, 56), (136, 58), (118, 60), (100, 56),
         (80, 58), (62, 62), (40, 68), (20, 66), (0, 70)]),
    (3, [(80, 0), (172, 0), (170, 32), (156, 42), (132, 44), (110, 42), (92, 38), (82, 28)]),
    (3, [(182, 0), (288, 0), (288, 44), (266, 50), (240, 46), (216, 42), (196, 34)]),
    (1, [(48, 58), (124, 58), (130, 70), (128, 88), (118, 96), (96, 100), (70, 99), (54, 92), (44, 74)]),      # the farm's terrace
    (1, [(158, 64), (214, 62), (218, 80), (204, 88), (176, 90), (160, 84)]),                                   # Church Hill
    (1, [(0, 116), (58, 112), (68, 128), (62, 148), (34, 154), (0, 152)]),                                     # Greyfield's rise
    (1, [(214, 62), (288, 60), (288, 156), (270, 146), (248, 150), (230, 142), (216, 126), (212, 94)]),        # the eastern hills
    (1, [(262, 150), (288, 150), (288, 216), (256, 218), (248, 212), (268, 200), (280, 184), (276, 164)]),     # the reservoir's eastern hills
    (1, [(250, 50), (280, 48), (284, 70), (256, 74)]),                                                         # the quarry's floor
    (-1, [(0, 160), (66, 150), (90, 168), (94, 204), (72, 222), (32, 230), (0, 226)]),                         # the Fen
    (-1, [(94, 211), (150, 209), (200, 210), (214, 214), (232, 217), (254, 217), (288, 214), (288, 246), (94, 246)]),  # the Low Fields, under the dam
    (1, [(0, 238), (96, 228), (122, 244), (168, 242), (204, 238), (288, 232), (288, 256), (0, 256)]),          # the southern rim
    (1, [(0, 70), (8, 70), (8, 112), (0, 114)]),                                                               # the west rim
]

# ---------------------------------------------------------------- water
RIVER = [((142, 20), 1.0), ((139, 27), 1.1), ((134, 33), 1.2), ((133, 40), 1.4), ((129, 48), 1.5), ((128, 57), 1.6),
         ((127, 64), 2.0), ((124, 71), 2.0), ((126, 78), 2.0), ((131, 84), 2.1), ((131, 91), 2.2), ((134, 100), 2.4),
         ((136, 107), 2.5), ((141, 112), 2.6), ((142, 119), 2.6), ((145, 126), 2.8), ((152, 129), 2.9), ((158, 136), 3.0),
         ((166, 138), 3.1), ((175, 145), 3.2), ((182, 151), 3.3), ((190, 157), 3.4), ((198, 160), 3.5), ((205, 162), 3.6)]
STREAMS = [[((248, 124), 1.2), ((236, 132), 1.4), ((227, 140), 1.6), ((221, 152), 1.8)],            # Black Lake past Wickham
           [((238, 212), 1.2), ((233, 222), 1.3), ((216, 233), 1.4), ((200, 236), 1.4)],            # the dam's outflow
           [((60, 120), .8), ((52, 136), .9), ((46, 152), 1.0)]]                                    # Greyfield's brook to the Fen
LAKES = [
    [(201, 157), (222, 151), (250, 155), (272, 163), (277, 184), (262, 200), (238, 206), (214, 200), (202, 184)],  # the reservoir
    [(248, 110), (264, 106), (278, 112), (279, 124), (268, 130), (252, 128), (246, 120)],                       # Black Lake
    [(122, 60), (130, 60), (133, 67), (127, 70), (121, 66)],                                                   # the falls' plunge pool
    [(64, 88), (73, 86), (76, 91), (70, 95), (63, 93)],                                                        # the farm pond
    [(190, 230), (200, 228), (204, 234), (198, 239), (189, 236)],                                              # the Low Fields pond
    [(140, 18), (145, 17), (147, 21), (142, 23)],                                                             # Old Marrow's spring
]
FALLS = [(128, 57, 6), (132, 95, 3)]      # where the river drops a level: (x, y at the edge, width in px of the tile)

# ---------------------------------------------------------------- districts (ground) and their woods
# kind: farm, meadow, town, ash, birch, pine, oakwood, fen, corn, lowfield, greyfield, dry, orchard
DISTRICTS = [
    ('meadow', [(0, 0), (288, 0), (288, 256), (0, 256)]),
    ('birch', [(0, 0), (82, 0), (88, 40), (70, 62), (40, 70), (0, 70)]),
    ('ash', [(82, 0), (176, 0), (172, 34), (156, 46), (110, 46), (90, 40)]),
    ('pine', [(176, 0), (288, 0), (288, 62), (250, 70), (214, 64), (190, 50)]),
    ('farm', [(48, 58), (124, 58), (130, 72), (126, 92), (110, 100), (70, 100), (52, 90)]),
    ('dry', [(0, 70), (60, 66), (66, 110), (40, 114), (0, 116)]),
    ('greyfield', [(0, 114), (58, 110), (68, 128), (62, 148), (34, 154), (0, 154)]),
    ('town', [(150, 62), (218, 62), (222, 92), (214, 136), (160, 138), (150, 110)]),
    ('oakwood', [(214, 62), (288, 60), (288, 152), (262, 150), (232, 142), (214, 128), (212, 92)]),
    ('orchard', [(194, 118), (218, 116), (218, 138), (196, 140)]),
    ('fen', [(0, 156), (66, 148), (92, 168), (96, 206), (72, 224), (30, 232), (0, 228)]),
    ('corn', [(100, 168), (188, 164), (192, 210), (110, 214), (98, 196)]),
    ('lowfield', [(96, 214), (200, 212), (240, 216), (288, 214), (288, 236), (204, 240), (120, 246), (96, 230)]),
]
# woods: (species mix, polygon, density 0-1)
WOODS = [
    (('birch', 'birch', 'birchgold', 'pine'), [(0, 0), (80, 0), (86, 38), (72, 56), (44, 64), (0, 66)], .85),
    (('pine', 'pine', 'olive'), [(176, 0), (288, 0), (288, 58), (262, 64), (246, 52), (220, 58), (196, 46)], .9),
    (('dead', 'dead', 'pine'), [(84, 0), (176, 0), (172, 30), (160, 40), (110, 44), (92, 36)], .18),
    (('olive', 'russet', 'pine', 'olive'), [(214, 64), (288, 62), (288, 150), (262, 148), (234, 140), (216, 126), (212, 94)], .82),
    (('olive', 'russet', 'pine'), [(40, 58), (60, 56), (64, 108), (44, 112), (30, 96)], .55),       # between the farm and the west
    (('pine', 'olive', 'russet'), [(66, 150), (112, 148), (118, 172), (100, 182), (78, 176)], .8),  # round the Tithe clearing
    (('willow', 'dead', 'dead'), [(0, 158), (64, 150), (90, 168), (94, 204), (70, 222), (30, 230), (0, 226)], .12),
    (('pine', 'pine', 'olive'), [(0, 236), (96, 228), (122, 244), (168, 242), (204, 238), (288, 232), (288, 256), (0, 256)], .9),
    (('olive', 'russet', 'pine'), [(196, 152), (288, 150), (288, 214), (256, 216), (270, 200), (278, 172), (262, 158), (216, 150)], .5),
    (('olive', 'pine'), [(0, 70), (8, 70), (8, 114), (0, 116)], .9),
    (('russet', 'olive', 'pine'), [(124, 58), (152, 58), (156, 74), (140, 84), (130, 74)], .6),     # by the falls
]
CLEAR = [  # clearings inside woods (no trees): (cx, cy, rx, ry)
    (88, 168, 9, 6), (236, 118, 6, 4), (225, 110, 5, 3), (256, 16, 6, 5), (266, 24, 5, 4), (40, 30, 6, 5), (16, 50, 5, 4),
    (266, 62, 14, 10), (122, 22, 12, 9), (40, 190, 6, 5), (170, 247, 6, 4), (250, 98, 6, 3)]

# ---------------------------------------------------------------- roads, paths, rail: (kind, points)
# kinds: road (Route 9, Mill Road), lane, path, board (boardwalk), stair (switchbacks), rail, ferry
ROADS = [
    ('road', [(0, 104), (14, 102), (28, 99), (44, 103), (56, 105), (70, 106), (88, 105), (110, 104), (126, 102), (134, 100),
              (146, 101), (152, 102), (168, 101), (186, 100), (206, 98), (222, 96), (240, 98), (258, 96), (288, 94)]),
    ('road', [(152, 102), (152, 112), (150, 122), (148, 132), (147, 142), (148, 152), (146, 164), (144, 176), (146, 192),
              (150, 206), (152, 220), (150, 236), (152, 244)]),
    ('lane', [(86, 105), (86, 98), (84, 90), (82, 80), (80, 74)]),
    ('stair', [(96, 64), (104, 60), (110, 57), (116, 52), (122, 47), (130, 41), (138, 35), (130, 28), (124, 24)]),
    ('lane', [(28, 99), (22, 86), (24, 72), (30, 56), (36, 42), (40, 32)]),
    ('path', [(100, 30), (80, 34), (60, 38), (44, 34)]),
    ('path', [(98, 80), (110, 81), (121, 81.5), (132, 82), (141, 85), (148, 90), (152, 95), (153, 99.6)]),   # the farm's shortcut to town: the footbridge
    ('stair', [(240, 97), (244, 86), (238, 76), (246, 68), (240, 58), (250, 50), (246, 40), (256, 30), (256, 20)]),
    ('lane', [(258, 96), (262, 84), (266, 72), (266, 64)]),
    ('lane', [(240, 98), (246, 104), (250, 110)]),
    ('path', [(250, 110), (246, 120), (252, 129), (268, 131), (279, 120), (276, 108), (264, 104)]),
    ('lane', [(40, 103), (38, 112), (34, 124), (32, 141)]),
    ('board', [(32, 142), (36, 156), (42, 170), (40, 186)]),
    ('lane', [(198, 99), (198, 116), (192, 126), (186, 136), (188, 145)]),
    ('lane', [(146, 164), (128, 165), (110, 163), (96, 166), (90, 167)]),
    ('lane', [(148, 141), (130, 141), (116, 142)]),
    ('lane', [(146, 172), (158, 171), (166, 170)]),
    ('path', [(124, 176), (126, 188), (128, 198)]),
    ('lane', [(196, 149), (195.5, 158), (196, 168), (197, 180), (200, 191), (208, 201), (220, 207), (226, 208.4), (250, 208.4), (262, 204)]),
    ('lane', [(150, 220), (166, 224), (182, 228), (198, 232)]),
    ('lane', [(150, 234), (130, 232), (112, 234), (100, 236)]),
    ('lane', [(166, 101), (166, 116), (168, 124), (176, 128)]), ('lane', [(166, 116), (182, 116), (198, 116), (206, 120)]),
    ('stair', [(176, 100), (176, 92), (178, 84)]), ('lane', [(178, 84), (196, 78), (204, 76)]),
    ('lane', [(176, 140), (186, 145), (196, 148.6), (208, 148.6), (218, 146)]), ('lane', [(202, 148.6), (202, 156)]),
    ('rail', [(148, 104), (147, 116), (144, 128), (143, 142), (142, 160), (140, 176), (142, 196), (146, 214), (147, 228),
              (146, 232), (156, 242), (170, 247)]),
    ('rail', [(149, 106), (151, 114), (153, 122), (160, 128.5), (168, 133), (176, 136.5), (188, 138.5)]),
    ('ferry', [(202, 158), (214, 171)]),
]

# ---------------------------------------------------------------- buildings and landmarks: (kind, x, y, w, d, roof, label)
# x, y: the middle of the front wall's foot; w, d in tiles. roof: a colour key.
B = [
    # Hollow Acre: Grandpa's shack, a shed, the well, the plot
    ('yard', 82, 80, 22, 9, '', ''), ('shack', 80, 72, 6, 4, 'slate', "Grandpa's cabin"), ('shed', 92, 73, 4, 3, 'rust', ''),
    ('well', 74, 79, 1, 1, '', ''), ('bigoak', 70, 75, 3, 3, '', ''), ('woodpile', 89, 76, 2, 1, '', ''), ('beds', 77, 77, 4, 1, '', ''),
    ('plot', 91, 88, 14, 7, '', ''), ('plot', 99, 79, 6, 5, '', ''), ('fence', 91, 89, 16, 1, '', ''), ('fence', 91, 80.6, 16, 1, '', ''),
    ('fence', 80, 95, 30, 1, '', ''), ('scarecrow', 95, 84, 1, 1, '', ''), ('hay', 106, 86, 3, 2, '', ''), ('dock', 72, 90, 1, 3, '', ''),
    ('reeds', 64, 92, 3, 2, '', ''),
    # the Crossroads: Marrow Halt, its water tank, Pruitt's
    ('station', 145.4, 108.6, 3, 2.5, 'maroon', 'Marrow Halt'), ('tank', 144, 101, 2, 2, '', ''), ('garage', 158, 97, 6, 4, 'tin', "Pruitt's"),
    ('sign', 152, 100, 1, 1, '', ''), ('sign', 133.6, 85, 1, 1, '', 'the footbridge'), ('label', 143.5, 22.4, .1, .1, '', 'the spring'),
    ('stall', 177, 106, 2, 1, 'red', ''), ('stall', 177, 110.2, 2, 1, 'teal', ''), ('stall', 187.2, 106, 2, 1, 'brown', ''), ('bridge', 134.2, 101.7, 6.4, 2, 'barn', 'the covered bridge'),
    # Marrow Hollow: Main Street, the green and its water tower, the lanes, Church Hill
    ('house', 164, 97, 6, 4, 'red', 'the store'), ('house', 172, 97, 5, 4, 'slate', 'post office'),
    ('hall', 183, 96, 8, 5, 'slate', 'town hall'), ('house', 193, 97, 5, 4, 'brown', ''), ('house', 202, 96, 6, 4, 'red', 'the tavern'),
    ('house', 162, 110, 4, 3, 'brown', ''), ('house', 171, 111.4, 4, 3, 'red', ''), ('house', 203, 110, 4, 3, 'slate', ''),
    ('house', 208.4, 112.6, 4, 3, 'brown', ''), ('tower', 194, 110, 2, 2, '', 'water tower'), ('square', 182, 112, 16, 9, '', 'the square'), ('fountain', 182, 108.6, 2, 1, '', ''),
    ('school', 180, 127, 6, 4, 'red', 'the school'), ('house', 160, 124, 4, 3, 'slate', ''), ('house', 172, 125, 4, 3, 'brown', ''),
    ('church', 180, 79, 6, 5, 'slate', 'the church'), ('house', 168, 82, 4, 3, 'slate', 'the parsonage'),
    ('graves', 200, 74, 10, 6, '', 'the graveyard'), ('garden', 164, 72, 5, 4, '', ''),
    # Quill Orchard, the mill, the Marsh place, the Tithe House
    ('orchardrows', 207, 138, 20, 16, '', ''), ('house', 210, 120.5, 4, 3, 'red', 'Quill Orchard'),
    ('mill', 143, 129, 4, 3, 'brown', 'the old mill'), ('ruin', 114, 142, 5, 3, 'rust', 'the Marsh place'),
    ('manor', 88, 167, 7, 5, 'slate', 'the Tithe House'),
    # Wickham Crossing
    ('house', 186, 143.4, 4, 3, 'white', 'the inn'), ('house', 192, 146.6, 4, 3, 'teal', ''), ('house', 197.6, 147.2, 3, 3, 'white', ''),
    ('house', 207, 147.2, 4, 3, 'barn', ''), ('house', 213, 146.6, 3, 3, 'teal', ''), ('house', 194, 141.6, 4, 3, 'barn', ''),
    ('house', 204, 142.4, 4, 3, 'white', ''), ('chapel', 214, 142.2, 4, 4, 'copper', "Wickham's chapel"), ('bell', 200, 151, 1, 1, '', ''),
    ('boats', 210, 157.6, 6, 2, '', ''), ('dock', 202, 159.4, 1, 3, '', ''), ('station', 181, 135.4, 5, 2.5, 'maroon', ''),
    ('fence', 207, 151.4, 8, 1, '', ''),
    # Deep Corn: Harlan's farm, the maze, the scarecrow ring, the station
    ('farmhouse', 166, 170, 6, 4, 'red', "Harlan's"), ('barn', 174, 170, 6, 5, 'barn', ''), ('maze', 126, 188, 22, 18, '', 'the maze'),
    ('watch', 126, 176, 2, 2, '', ''), ('station', 137.8, 180, 3, 2.5, 'maroon', 'Deep Corn'),
    # the Drowned Village and the dam
    ('steeple', 238, 182, 2, 2, '', 'the drowned steeple'), ('drowned', 230, 188, 3, 2, '', ''), ('drowned', 246, 176, 3, 2, '', ''),
    ('dam', 238, 208, 26, 2, '', 'the dam'), ('shed', 249, 207.2, 2.4, 1.6, 'tin', ''), ('dock', 214, 172, 3, 2, '', ''),
    # the Low Fields
    ('windpump', 202, 230, 2, 2, '', 'the windpump'), ('plough', 140, 230, 2, 1, '', ''), ('ruin', 228, 240, 5, 3, 'rust', ''),
    ('station', 143.2, 231, 3, 2.5, 'maroon', 'Low Fields'), ('tunnel', 170, 247, 4, 2, '', ''), ('hedges', 0, 0, 0, 0, '', ''),
    # Route 9 West, Greyfield, the Fen
    ('motel', 22, 97, 12, 3, 'teal', 'the Pine Rest'), ('cars', 12, 112, 12, 8, '', 'the dead cars'), ('countyline', 2, 103, 1, 1, '', ''),
    ('deadoak', 54, 101, 2, 2, '', 'where you crashed'),
    ('home', 30, 132, 12, 6, 'brick', 'Greyfield'), ('ironfence', 30, 142, 28, 20, '', ''), ('graves', 50, 128, 8, 6, '', ''),
    ('hut', 40, 190, 3, 3, 'slate', "the cutter's hut"),
    # the north: Old Marrow, the Weeping Birches, Pine Ridge
    ('roofless', 122, 26, 6, 4, '', 'the roofless chapel'), ('chimney', 104, 32, 1, 1, '', ''), ('chimney', 112, 37, 1, 1, '', ''),
    ('chimney', 134, 32, 1, 1, '', ''), ('chimney', 146, 38, 1, 1, '', ''), ('chimney', 98, 24, 1, 1, '', ''),
    ('dolls', 40, 30, 6, 5, '', 'the dolls'), ('den', 16, 50, 3, 2, 'slate', ''),
    ('lookout', 256, 16, 2, 2, '', 'the fire lookout'), ('cabin', 266, 24, 4, 3, 'brown', "the ranger's"),
    # the east: the Hollow Woods, the quarry, Black Lake
    ('hollowtree', 236, 118, 3, 3, '', 'the hollow tree'), ('camp', 225, 110, 2, 2, '', ''),
    ('quarry', 266, 62, 24, 18, '', 'the quarry'), ('crane', 272, 58, 2, 2, '', ''), ('mine', 278, 54, 2, 1, '', 'the mine'),
    ('filling', 250, 98, 4, 3, 'tin', "Lusk's"),
]

# hedgerows (bush lines along field edges and lanes) and fenced fields of different crops, so no meadow is an empty run
HEDGES = [
    [(96, 219), (130, 220), (160, 219), (196, 220)], [(120, 222), (122, 238)], [(176, 216), (178, 236)], [(210, 222), (240, 226), (262, 222)],
    [(232, 226), (236, 238)], [(100, 140), (100, 156)], [(122, 134), (138, 134)], [(90, 112), (122, 112)], [(70, 114), (68, 140)],
    [(156, 150), (186, 160)], [(102, 120), (102, 134)], [(160, 202), (190, 202)], [(66, 106), (120, 108)],
]
FIELDS = [   # (x0, y0, x1, y1, kind): wheat, cabbage, fallow, pasture, hay
    (104, 114, 122, 128, 'wheat'), (124, 116, 138, 130, 'fallow'), (104, 130, 120, 140, 'pasture'), (122, 144, 138, 154, 'cabbage'),
    (100, 216, 118, 228, 'wheat'), (124, 218, 146, 228, 'hay'), (156, 216, 174, 226, 'cabbage'), (180, 218, 196, 226, 'fallow'),
    (212, 226, 230, 236, 'wheat'), (240, 226, 262, 236, 'pasture'), (156, 150, 176, 160, 'hay'), (60, 106, 64, 108, 'fallow'),
    (168, 186, 186, 198, 'pasture'), (70, 104, 90, 112, 'hay'),
]
TOWN_FILL = [  # more houses down the lanes and round the green, so the town reads as a town
    (160, 114.6, 4, 3, 'red'), (203, 114.6, 4, 3, 'brown'), (160, 104.6, 3, 3, 'brown'),
    (212, 104, 4, 3, 'slate'), (204, 106, 4, 3, 'red'), (190, 121.6, 4, 3, 'slate'), (160, 90, 4, 3, 'brown'), (208, 88, 4, 3, 'red'),
    (196, 86, 4, 3, 'slate'),
]
SCATTER = .06    # lone field trees and bushes over the open valley (by world position)

# district names for the map (banner positions) and the story's places (tags)
NAMES = [('THE WEEPING BIRCHES', 18, 12), ('OLD MARROW', 106, 8), ('PINE RIDGE', 220, 8), ('HOLLOW ACRE', 66, 64),
         ('MARROW HOLLOW', 168, 60), ('THE HOLLOW WOODS', 226, 84), ('ROUTE 9 WEST', 8, 86), ('GREYFIELD', 12, 116),
         ('THE FEN', 18, 200), ('THE DEEP CORN', 110, 206), ('WICKHAM CROSSING', 176, 138), ('THE DROWNED VILLAGE', 214, 192),
         ('BLACK LAKE', 252, 134), ('THE LOW FIELDS', 214, 222), ('THE CROSSROADS', 138, 114)]

# street lamps (Main Street, the square, Wickham's waterfront), the drowned village's sunk houses (seen under the water),
# and Old Marrow's burnt foundations (each round a standing chimney): (x, y) and (x, y, w, d)
LAMPS = [(162, 98.6), (171, 98.4), (190, 98.2), (199, 98.0), (208, 97.6), (173.4, 103.2), (190.6, 103.2), (173.4, 112.4), (190.6, 112.4),
         (149.6, 103.6), (190, 150.4), (204, 150.6), (214, 150.2)]
SUNK = [(226, 179, 5, 3), (233, 192, 4, 3), (245, 188, 5, 3), (251, 172, 4, 3), (223, 169, 4, 3), (242, 198, 6, 3), (232, 174, 3, 2)]
FOUNDATIONS = [(105.6, 34.6, 5, 3), (113.6, 39.6, 4, 3), (135.6, 34.6, 4, 3), (147.4, 40.6, 4, 3), (99.6, 26.6, 4, 3)]
