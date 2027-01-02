"""women_g.py: the town's women on HER rig (grids_f.py, hair_f.BALD: the player's own head, neck, shoulders, arm lengths and legs), every pixel typed.

FACE        what changes on the player's bald head for all of them: no nose stroke, a small soft mouth
WOMEN[id]   {'pal': letter -> colour, 'S': [(x0, y0, rows) back to front], ...}; 'HEAD' in a list is where the bald head goes in
Letters are the player's (core.body_palette): o the outline, 1-4 skin, b blush, p L lips (0 side on), A-F hair, w g i j eyes, Q R T U top, G H M N bottom,
W X Y Z shoes, S the outline of bare skin, l m n q a second cloth, r s t u a third, k K J belt and buckle; 5-9 dyed hair ends, I O glasses or a visor, a c d e f h what they carry."""

PROFILE = {'E': (20, 19, """
......444433S..
....44444333S..
...4444443333S.
...4444443333S.
...3444433333S.
...3344333333S.
...3333333333S.
...333333333S..
...33333ooo3S..
...33333wgi33S.
...33333wij333S
...333333jj334S
...333bb3333S..
...233bb33300S.
...223333333S..
...1222333333S.
....S2211SSSS..
....S2211S.....
....S2211S.....
"""), 'W': (15, 19, """
..S444433......
..S44444333....
.S4444444333...
.S4444444333...
.S4444433333...
.S4444333333...
.S4433333333...
..S433333333...
..S4ooo33333...
.S43igw33333...
S443jiw33333...
S433jj333333...
..S4333bb333...
.S00333bb332...
..S333333322...
.S3333332221...
..SSSS2211S....
.....S2211S....
.....S2211S....
""")}
FACE = {'S': (17, 22, """
444443333333333
444433333333333
444433333333333
444333333333333
333333333333332
...............
...............
...............
...............
......3b3.....
.3333.pLp.3332.
..3333.b.3322..
...3334332222..
...S1111111S...
"""), 'E': (24, 24, """
...3344333
...3344333
...33443
..........
..........
..........
..........
..33.
..233..pL
2233333.b
12233
""")}

# three side faces, by WOMEN[id]['face']: none = the player's; 'soft' = a short nose that turns up, a round chin; 'firm' = a longer straight nose, a stronger
# chin. Rows by their number in PROFILE, a column wider on the outside
NOSES = {'soft': {'E': {9: '...33333wgi34S.', 10: '...33333wij33S.', 11: '...333333jj3S..', 14: '...2233333333S.', 15: '...122233333S..'},
                  'W': {9: '..S43igw33333...', 10: '..S33jiw33333...', 11: '...S3jj333333...', 14: '..S3333333322...', 15: '...S333332221...'}},
         'firm': {'E': {8: '...33333ooo33S.', 15: '...12223333333S'}, 'W': {8: '..S34ooo33333...', 15: '.S33333332221...'}}}
# their years, by WOMEN[id]['age'], kindly: 'mid' about forty, 'late' about fifty to sixty, 'old' past that
AGES = {'mid': {'S': (17, 26, """
.000.......000.
...............
...............
...............
...............
.....0...0.....
....0.....0....
"""), 'E': (24, 26, """
..000
.....
.....
.....
.....
.....
..0..
.0...
"""), 'W': (17, 26, """
....000..
.........
.........
.........
.........
.........
....0....
.....0...
""")}, 'late': {'S': (17, 26, """
.222.......222.
...............
...............
...............
.....0...0.....
....2.....2....
....0.....0....
...............
..S333433222S..
...S1111111S...
"""), 'E': (22, 26, """
....222
.......
.......
.......
.......
....2..
....2..
...0...
.......
"""), 'W': (17, 26, """
....222..
.........
.........
.........
.........
.....2...
.....2...
......0..
"""), }}
AGES['smile'] = {'S': (22, 31, """
p...p
""")}
AGES['fifty'] = {'S': (17, 26, """
.222.......222.
.AAAA.....AAA..
AA...........A.
...............
.....0...0.....
....0.....0....
...0.......0...
...............
..S333433222S..
...S1111111S...
"""), 'E': (22, 26, """
....222..
......AAA
.........
.........
.........
....0....
....0....
...0.....
"""), 'W': (17, 26, """
....222..
..AAA....
.........
.........
.........
....0....
....0....
.....0...
""")}
AGES['old'] = {'S': (17, 26, """
.222.......222.
20...........02
...............
...............
...............
..00.......00..
....0.....0....
..b0.......0b..
..S3334333322S.
...S1111111S...
"""), 'E': (22, 26, """
....222
.....22
.......
.......
.......
...00..
....0..
..b0...
..0....
"""), 'W': (17, 26, """
....222..
....22...
.........
.........
.........
....00...
....0....
.....0b..
......0..
""")}

SKIN = {'fair': {'1': '#a34a43', '2': '#dd8f78', '3': '#fbc9a6', '4': '#ffe3c2', 'b': '#f2a288', 'p': '#d9736a', 'L': '#c4474d'}}
WOMEN = {}

# ---- CAITLYN (mae), 25: her blonde waves with the pink ends, black frames, the black top, jeans, white trainers, the band on her wrist
WOMEN['mae'] = {'face': 'soft', 'pal': dict(SKIN['fair'], **{'0': '#eca196', '2': '#e08a7c', '3': '#fdceb3', '4': '#ffe6cc', 'b': '#f6a596', 'p': '#dc7478', 'L': '#c23a50',
    'A': '#5a3417', 'B': '#87582b', 'C': '#b5823a', 'D': '#dcb054', 'E': '#f3d47c', 'F': '#fff2bd', 'e': '#c08a4c', 'w': '#e4ece8', 'g': '#ffffff', 'i': '#2c4a40', 'j': '#6f9c80',
    'Q': '#16141d', 'R': '#26242f', 'T': '#3c3a48', 'U': '#625f72', 'G': '#263459', 'H': '#3d5a8a', 'M': '#5b82b3', 'N': '#8fb4da',
    'W': '#8a8796', 'X': '#b4b1ba', 'Y': '#dedad6', 'Z': '#fffaf2', 'k': '#6a4526', 'K': '#ecc25c', 'J': '#b5853a', 'I': '#1b1822', 'O': '#3f3b4a',
    '5': '#6b2550', '6': '#a4467c', '7': '#d46aa0', '8': '#ee95bd', '9': '#fdcbdc'}),
 'S': [(29, 36, """
BDEEDCA
BDDEEDA
BCDEEDA
BCDDEDA
BCDDEDA
BCDDEEA
.BCDEA.
..AAA..
"""), (12, 37, """
......oooo33221oooo..
.....o33UT43333TR22o.
....o333UT43333TR322o
.....o3UTT43b34TTT2o.
.....oUUTTR3b3RTTTRo.
.....oTUUTTRbRTTTRQo.
......oRTTTRRTTTRQo..
.......oUTTTTTTRQo...
.......oUTTTTTTRQo...
......oUUTTTTTTTRQo..
......okkkkkKJkkkko..
.....oNNMMMMMMMMMHGo.
.....oNNMMMMMHMMMHGo.
....oNNMMMMMHGNMMMHo.
....oNNMMMMHooNMMMHo.
....oNNMMMMHo.oNMMHo.
...oNNMMMMHo..oNMMHo.
...oNNMMMHo...oNMMMo.
...oNNMMMHo...oNMMMHo
...oNNMMHo....oNNMMHo
..oNNMMHHo....oNNMMHo
..oNMMMMHo....oNMMMHo
.oZZYYXXo.....oZZYYXo
oZZYYYXXo.....oZZYYYXo
ooooooooo.....oooooooo
"""), 'HEAD', (17, 23, """
344333333333333
3eeee33333eeee3
333333333333333
333333333333333
333333333333333
333333333333333
333333333333333
3bb433323333bb2
.3333p333p3332.
.43333LpL33322.
..33333333332..
....3333322
"""), (9, 15, """
..........AAAAAAAAAAA..........
.......AAAEEFFEECDDEEDAAA......
......AEEFFFEEDDCBDEEEEDDAA....
.....AEFFFEEEDDCBCCDEEEEDDCA...
....AEFFEEEDDDCBDBCDDEEEEDDCA..
...AEFFEEDDDDCBCDCBCDDDEEEDCA..
...AEFEEDDDDCCB...BCCDDDEEEDCA.
..AEEEEDDDDCCB.....BCCDDEEEDCA.
..AEEEEDDDCCB.......BCCDDEEDCA.
..AEEEDDDCCB.........BCCDDEDCA.
..AEEEDDCB.............BCDDDCA.
..AEEDDCB...............BCDDCA.
..AEEDDCB...............BCDDCA.
..AEDDDCB...............BCEDCA.
..AEEDDCB...............BCEDCA.
..AEFEDCB...............BCDEEA.
..AEFEDCCB.............BCDDEFA.
...AEEFDCB.............BCDEFDA.
...AEFEDDCB...........BCDDEFA..
...AEEFDDB..........BCDDEEFA...
....AEEFDDB........BBCDDEEFA...
....AEEFEEDB......BBCDDEEFA....
.....AEEFEEDA.....ABCDEFA......
.......AEFEEDA......ACDEA......
........AEFEDA.......AADA......
........AEFEDA.................
........AEFEDA.................
.......AEFEEDA.................
.......AEFEDA..................
.......AEFEDA..................
.......AEFEDCA.................
.......AE7EDEA.................
........588D85.................
........589875.................
.........58895.................
.........59875.................
..........5875.................
..........585..................
...........5...................
"""), (17, 25, """
.OOOOO...OOOOO
O3wgjwOIOwgjw3O
O3wiiwO.Owiiw3O
O4wjjwO.Owjjw3O
.OOOOO...OOOOO
"""), (10, 38, """
....SSS.....
...S4433....
...S4433....
...S433S....
...S433S....
...S43S.....
..S443S.....
..S43S......
..S33S......
..S33S......
..SIIS......
..S433S.....
..S432S.....
...SSS......
"""), (26, 38, """
.....SSS.....
....3332S....
....3332S....
....S332S....
.....S332S...
......S32S...
......S332S..
.......S32S..
......S332S..
...SSS332S...
..S43332S....
..S4332S.....
...S22S......
....SS.......
""")],
 'E': [(9, 37, """
AEEDDCCDDDEEDCB
AEEDDDCCDDEEDCA
.AEDDDCCDDEEDCA
.AEEDDDCCDEEDCA
.AEE7DDCCDEEDA.
.AED8DDC7DEDCA.
..A88D7C8DE7DA.
..588D8788D87A.
..589887798775.
...58988798865.
...58898778865.
....5889775885.
....588765.585.
.....58875..55.
.....5875......
......575......
......55.......
"""), (17, 37, """
....SSSS2211oo..
..S444332T33o...
..S4433UTT433o..
..S443UTTTT33o..
..oU4UTTTTTTTRo.
..oUUTTTTTTTTTRo
..oUTTTTTTTTTTRo
...oUTTTTTTTRQo.
...oUTTTTTTRQo..
..oUUTTTTTTTRo..
..okkkkkkkkKJo..
.oNNMMMMMMMMHo..
.oNNMMMMMMMMHGo.
.oNNMMMMMMMHHGo.
..oHHMoNNMMMHo..
..oHHHoNNMMHo...
..oGHHoNNMMHo...
..oGHo.oNMMHo...
.oGHHo.oNMMHo...
.oGHHo.oNMMHo...
.oGHHo.oNMMHo...
.oGHHo.oNNMMHo..
.oXYYo.oZZYYXo..
.oXYYYooZZZYYXo.
.ooooooooooooooo
"""), (17, 38, """
...S44..
..S4432.
..S4332.
..S4332.
..S4332.
..S4332.
..S4432.
..S3322.
...S332.
...SII2.
...S3322
...S332S
....S22S
.....SS.
"""), (23, 20, """
.......44S
......4444S
.....44443S
....4eeee3S
...4433333S
.OOOOOOOOOS
.33O3wgi3OS
.33O3wij3OS
.33O33jj3OS
.333OOOOO34S
.3bb33333S
.3bb33333S
.333333300S
.22333333S
.122233333S
.S2211SSSS
.S2211S
.S2211S
"""), (9, 15, """
..........AAAAAAAAA........
.......AAAEFFFEEDDDAA......
.....AAEEFFFEEDDCDDEDA.....
....AEEFFFEEDDCDDEEEEDA....
...AEEFFEEDDDCDDEEFEEDDA...
..AEEFFEEDDDCDDEEFEDB......
..AEFFEEDDDCCDEEFEDB.......
.AEEFEEDDDCCDEEFEDB........
.AEEEEDDDCCDDEEEDB.........
.AEEEEDDDCCDDEEDB..........
AEEEDDDCCDDEEDDB...........
AEEDDDCCDDEEDDCB...........
AEEDDDCCDDEEDDCB...........
AEEDDCCDDEEDDCB............
AEDDDCCDDEEDDCB............
AEEDDCCDEEDDCCB............
.AEDDCCDEEDDDCB............
.AEEDDCCDEEDDCB............
.AEEDDCCDEEDDCCB...........
AEEDDDCCDDEEDDCB...........
AEEDDCCCDDEEEDCB...........
AEEDDCCDDDEEEDCB...........
""")]}

# ---- JUNE, 26: the post. A cap over a cloud of ginger hair, the thick plait on her shoulder, freckles, the open jacket, satchel and a letter
WOMEN['june'] = {'pal': dict(SKIN['fair'], **{'0': '#ea9e88', 
    'A': '#5a1f12', 'B': '#872f1a', 'C': '#b44e24', 'D': '#dc7434', 'E': '#f59e54', 'F': '#ffd18c', 'w': '#e4ece8', 'g': '#ffffff', 'i': '#1f5a48', 'j': '#5fae86',
    'Q': '#8d8794', 'R': '#c4becb', 'T': '#ebe6e6', 'U': '#fffcf4', 'l': '#1a2248', 'm': '#2a3a72', 'n': '#4059a4', 'q': '#6f8bd0',
    'G': '#23262f', 'H': '#3a3e4c', 'M': '#585d6f', 'N': '#838aa0', 'W': '#2c170d', 'X': '#4f2d19', 'Y': '#7e4e2c', 'Z': '#b57d4a',
    'k': '#6a4526', 'K': '#f2c85a', 'J': '#b98a34', 'I': '#15172a', 'O': '#565f86', 'r': '#6b5230', 's': '#a68a58', 't': '#cdb483', 'u': '#efe0b6', 'x': '#8a2030', 'y': '#d8414a',
    'a': '#7d7886', 'f': '#fffdf4', 'e': '#d9d3d6'}),
 'S': [(16, 37, """
oooooo33221oooooo
oqqnnUU3333TTkkmo
oqnnmUT4333Tkkmno
.oqnmUU3b3Tkknmo.
.oqnmUUTb3kkRnmo.
.oqnmTUUbkkRmnmo.
..onnmTUkkTRmnlo.
..oqnmTkkTTRmmlo.
..oqnmkkTTRmnmlo.
..oqnkkTTTRmnnmlo
.oqnkknmTRmnnnmlo
.oqkknnmlmnnnnmlo
.oollllNMHlllllo.
..oNNMMMHoNMMMHo.
..oNMMMHo.oNMMHo.
..oNMMMHo.oNMMHo.
..oNMMHo..oNMMHo.
..oXXXXo..oXXXXo.
..oZYYXo..oZYYXo.
..oZYYXo..oZYYXo.
..oZYYXo..oZYYXo.
..oZYYXo..oZYYXo.
.oZZYYXo..oZYYYXo
.oZYYYYXo.oZYYYYXo
.oooooooo.oooooooo
"""), (9, 47, """
.......kk
.oooooooo
oruuuutsso
ortttttsso
orsttttsro
orrssKsrro
orttsJstso
ortttttsso
orstttssro
.oooooooo
"""), 'SL_EASY', (31, 48, """
aaaaaaaaa
affefffea
afefeffea
afffyffea
affffffea
aaaaaaaaa
"""), 'SR_EASY', 'HEAD', (9, 19, """
...AA....................AA....
..AEDA..................ACDA...
.AEFEDC................CDDDCA..
AEFEDCDDEEFFEEDCBDDEEEDCDDDCA..
AEFEDCCDDEEFEDCBCDEEEDCBCDDCA..
AEEEDCBCDDEEDCB.BCDEDCBBCDDCA..
AEEDDCB.BCDDCB...BCDDCBBCDDCA..
AEEDDCB..BCCB.....BCCBCDDDDCA..
AEDDDCCB..............BCDDDCA..
AEDDDCCB..............BCDDDCA..
AEEDDCCB..............BCDDDCA..
AEEDDCCB..............BCDDCCA..
AEEDDCCB..............BCDDCCA..
.AEEDDCB..............BCDDCA...
.AEEDDDCB............BCCDDCA...
..AEEDDDCB..........BBCDDCA....
..AEEEDDDCB.........ABCCCA.....
...AAEEDDCDA.........AAA.......
......AEEDCEDA.................
......AFEDBEEDA................
......AEDBCFEDA................
......ADBEFEDCA................
......ABEFEDBDA................
......AEFEDBEEA................
......AEEDBCEDA................
......ADDBEFDCA................
.......ABEFEDA.................
.......AEEDCA..................
........xyyx...................
........xyyx...................
.......AEEDCA..................
.......AEFDCA..................
........AEDA...................
.........AA....................
"""), (10, 14, """
........ooooooooooo
.....oooqqqqqnnnnnnooo
...ooqqqqnnnKfKKnnnnnmoo
..oqqqqnnnnnKKKJnnnnnmmlo
..oqqnnnnnnnnKJnnnnnnmmlo
...olmmmmmmmmmmmmmmmmmlo
....IIOOOOIIIIIIIIIIIIIo
....IIIIIIIIIIIIIIIIIII
""")],
 'E': [(36, 41, """
aaaaaaaaa
afefffefa
affefeffa
afffyffea
affffffea
aaaaaaaaa
"""), (28, 44, """
oooooooooo
mmnnnUT433o
llmmmTR322o
oooooooooo
"""), (17, 37, """
....oooo2211oo..
...oqqnnU433o...
..oqnnnnmU433o..
..oqnnnnmUT433o.
..oqnnnnnmUTTTo.
..oqnnnnnmUTTTRo
..oqnnnnnnmTTTRo
...onnnnnnmTTRo.
...oqnnnnnmmTo..
..oqnnnnnnnnmlo.
..oqnnnnnnnnmlo.
.oqnnnnnnnnnnmlo
.oollllllllllloo
..oNNNMMMMMMHHo.
..oHHMoNNMMMHo..
..oHHHoNNMMHo...
..oGHHoNNMMHo...
..oXXo.oXXXXo...
.oWXXo.oZYYXo...
.oWXXo.oZYYXo...
.oWXXo.oZYYXo...
.oWXXo.oZYYXo...
.oWXXo.oZZYYXo..
.oWXXXooZZYYYXo.
.ooooooooooooooo
"""), (12, 46, """
.....kk..kk
.offekoffko
.oooooooooo
oruuuuttttso
oruttttttsso
orsttttttsro
orrsskKssrro
orttsJJstsso
orttttttsso
orsttttssro
.oooooooooo
"""), 'E_EASY', 'HEAD', (9, 20, """
......AAA..................
....AAEEFDC................
...AEEFFEDDCDDEEFEEDCDDC...
..AEEFFEDDCDDEEFEEDCCB.....
..AEFFEDDCCDEEFEEDDCB......
..AEFEEDDCDDEEEEDDCB.......
.AEEFEDDCCDEEEEDDCB........
.AEEEEDDCDDEEEDDCB.........
.AEEEDDCCDEEEDDCB..........
.AEEEDDCCDEEDDDCB..........
.AEEDDDCDDEEDDCB...........
.AEEDDDCDDEDDDCB...........
..AEEDDCCDEDDDCB...........
..AEEDDDCDDDDDCB...........
...AEEDDCCDDDCCB...........
....AAEDDCCEEDCA...........
......AABACEDBEDA..........
............AFEDCEDA.......
.............AEDBEFEA......
.............ADBEFEDA......
.............ABEFEDBA......
.............AEFEDBEA......
.............AEEDBEDA......
..............ADBEFDA......
..............ABEFEDA......
..............AEFEDA.......
...............AEDCA.......
...............xyyx........
...............xyyx........
..............AEEDCA.......
..............AEFDCA.......
...............AEDA........
................AA.........
"""), 'BROW', (11, 14, """
.......oooooooooo.......
....oooqqqqnnnnnnoo.....
..ooqqqqnnnnnnnnnnmoo...
.oqqqqnnnnnnnnnnnKKnmo..
.oqqnnnnnnnnnnnnnKJnmlo.
..olmmmmmmmmmmmmmmmmmo..
....oIIIIIIIIIIIIOOOOIIo.
.......oIIIIIIIIIIIIIIIo.
""")]}

# ---- NELL, 39: the carpenter. A honey ponytail and a coral band, loose locks at both cheeks, the green check shirt knotted at her waist
WOMEN['nell'] = {'age': 'mid', 'pal': dict(SKIN['fair'], **{'0': '#e89a82', '2': '#d9886c', '3': '#f6c09a', '4': '#fedcb4', 'b': '#ee9a7e',
    'A': '#5c2c12', 'B': '#8a481c', 'C': '#b8702a', 'D': '#dd9a40', 'E': '#f4c266', 'F': '#ffe6a0', 'w': '#e6ece4', 'g': '#ffffff', 'i': '#2c5a2a', 'j': '#76ac50',
    'Q': '#1c3a24', 'R': '#2f5e36', 'T': '#4c8a4a', 'U': '#8abb68', 'l': '#8a4030', 'G': '#2c1a12', 'H': '#4a3022', 'M': '#6d4c36', 'N': '#977253',
    'W': '#1f140e', 'X': '#3c2618', 'Y': '#694630', 'Z': '#9c7048', 'k': '#6e4022', 'K': '#f0c456', 'J': '#a8662e', 'x': '#a83a30', 'y': '#ec6a54', 'v': '#ffa184',
    'a': '#4c5260', 'e': '#9aa2ae', 'f': '#eef2f4'}),
 'S': [(35, 20, """
.AAA....
AFFEDA..
EFFEEDA.
EFEEEDCA
DEEEDDCA
CEEEDDCA
CDEEDDCA
CDEEEDCA
CDEEEDCA
.CEEEDCA
.CEFEDCA
.CEFEDCA
.AEFEDCA
.AEEEDCA
.AEEDDCA
.AEEDDCA
.AEEDDA.
.AEEDCA.
..AEDCA.
..AEDCA.
..AEDA..
..ADCA..
...AA...
"""), (16, 37, """
oooooo33221oooooo
oUUTTU433333UTTRo
oUTTRU433333URTRo
.oUTTRU43b3URTRo.
.oURTTUR3b3RRTRo.
.oTTRTTUbRTTRTQo.
.oTRTTRTUTRTTRQo.
..oTTRTTRTTRTQo..
..oUTRTTRTTRTQo..
..oo43UTRTR32oo..
.okkkkUTRTkkkkko.
.oJJJkUKRkJJJJko.
.oNJJJkMMMkJJJko.
.oNkkkkMoNkkkkHo.
..oNMMMHo.oNMMHo.
..oNMMMHo.oNMMHo.
..oNMMHo..oNMMHo.
..oNMMHo..oNMMHo.
..oNMMMHo.oNMMMHo
..oHHHHHo.oHHHHHo
..oZYYXo...oZYYXo
..oZYYXo...oZYYXo
.oZZYYXo...oZYYYXo
.oZYYYYXo..oZYYYYXo
.ooooooooo.oooooooo
"""), (8, 38, """
.......oUT
......oUTTR
.....oUTTRo
....oUTTRo
...oURTRo
..oUTTRo
..oUUTRo
..o4433ooo
..oo44332ooo
....oo33333o
......oo333o
........ooo
"""), (30, 38, """
TRo.............
TTRo............
oTTRo...........
oTRRo...........
oTTRo...........
.oUTRo..........
.oUUTo..........
..o332o.........
..o332o.........
..o332o.........
..o332oaaa......
.oJ332Jaffeaaa..
.o43332aeffffeaa
.o32322aefffffea
.oJ222Jaaeeeeefa
..oJJJo.aaeaaeaa
...ooo...aa.aa.a
"""), 'HEAD', (17, 25, """
.BBC.......CBB..
................
................
................
................
2.............2
................
....2.....2.....
o3333......3322o
.o333333332222o.
..oooooooooooo..
"""), (9, 15, """
...........AAAAAAAAA...........
........AAAEEFFFEEDDAAA........
......AEEFFFEEDDCDDEEDCAA......
.....AEEvvyyyyyyyyyyyDDDCA.....
....AEvvyyyyyyyyyyyyyyyxDCA....
....xyyyEFFEEDDCDDEEFEExxyxA...
...AxyEEFFEEDDCDDEEFFEEDDxxA...
...AEEFFEEDDCDDEEFFEEDCDDDCA...
...AEFFEEDDCDDEEFEEDCB.BDDDCA..
...AEFEEDDCDDEEEEDCB...BDEDCA..
...AEEEDDCCDDEEDCB.....BDEDCA..
...AEEDDCBCDDDCB......BDEEDCA..
...AEEDCB.............BDEDCA...
...AEDDCB.............BDEDCA...
...AEDDCB.............BDEDCA...
...AEEDCB.............BDEDCA...
....AEDCB.............BDDCA....
....AEDDCB...........BCDDCA....
.....AEDCB...........BDDCA.....
.....AEDDCB.........BCDDCA.....
......AEDCA.........ACDCA......
.......AEDA.........ADCA.......
........AA...........AA........
""")],
 'E': [(3, 17, """
......AAAA
....AAEFEDAA
...AEFFEDDCDA
..AEFFEEDDCCA
..AEFEEDDCCBA
.AEFFEDDDCBA
.AEFEEDDCCA
.AEFEDDDCA
.AEEEDDDCA
.AEEDDDCCA
.AEFEDDCA
.AEFEDDCA
.AEEEDDCA
..AEEDDCA
..AEEDDCA
..AEEDCA
..AEDDCA
...AEDCA
...AEDCA
...ADCA
....ACA
.....A
"""), (25, 41, """
oooo.................
TTTooo...............
RTTU33oo.............
oRTU3333oo...........
.ooo33333oo..........
...ooo33JJoaaa.......
.....o33kJaffeaaa....
.....o22JJaeffffeaaa.
......oJJkaeefffffffa
......oJJoaaeeeeeffea
.......oo..aaeaaeaaea
.............aa.aa.aa
"""), (17, 37, """
....oooo2211oo..
...oUUTTTU33o...
..oUTTRTTTU43o..
..oUTTTRTTTU43o.
..oURTTTRTTTUTo.
..oTTRTTTRTTTTRo
..oTTTRTTTRTTTRo
..oUUTTRTTTRTRo.
..oUTTTTRTTUUo..
..o44333333UTRo.
..okkkkkkkkKTRo.
.oNkJJJkMMMkRo..
.oNkJJJkMMMMHo..
.oNkJJJkMMMHGo..
..oHHMoNNMMMHo..
..oHHHoNNMMHo...
..oGHHoNNMMHo...
..oGHo.oNMMHo...
.oGHHo.oNMMHo...
.oGHHo.oNMMMHo..
.oGGHo.oHHHHHo..
.oWXXo.oZYYXo...
.oWXXo.oZZYYXo..
.oWXXXooZZYYYXo.
.ooooooooooooooo
"""), (15, 38, """
.....oUUQ
....oUTTRQ
....oUTTRQ
...oUTTRQ
..oUTTRQ
.oUTTRQ
.oUURo
.o4332oo
..o43332oo
...oo3332o
.....oooo
"""), 'HEAD', (27, 25, """
..BBC
.....
.....
.....
2....
.....
.....
...2.
"""), (9, 15, """
..........AAAAAAAAA........
.......AAAEFFFEEDDDAA......
......AEEFFFEEDDCDDEDCA....
.....AEEFFEyyyyyyyyDDEDA...
....xxyvvyyyyyyyyyyyyyyyA..
....xyyyyyyEDDDEEFFEyyyyx..
....AEEFFEEDCDDEEFFEEDDA...
....AEFFEEDCDDEEFFEEDDB....
....AEFEEDCCDEEFFEEDCB.....
....AEEEDDCDDEEFEEDCB......
....AEEEDCCDEEEEDDB........
....AEEDDCDDEEEDDB.........
....AEEDDCDEEEDCB..........
.....AEEDCDEEDDCB..........
.....AEEDCCDEEDCB..........
.....AEEDDCDEDDCB..........
......AEEDCDDEDCB..........
.......AEDDCDEDCB..........
........AEDCDEDDCB.........
.........AADDEEDCB.........
...........AAEEDCB.........
.............AEDCA.........
..............AAA..........
""")]}

# ---- long sleeves in l m n q with the cuff in U T R, on her arm lengths; a name in a woman's list stands for one of these --------------
ARMS = {
'SL_EASY': (12, 38, """
..oqqq
.oqqnn
.oqnnm
.oqnnm
.oqnmo
.oqnmo
.oqmo
.oqmo
.oqmo
.oUTo
.o43o
.o433o
.o332o
..ooo
"""),
'SL_AKIMBO': (8, 38, """
.......oqq
......oqnnm
.....oqnnmo
....oqnnmo
...oqnnmo
..oqnnmo
..oqnnmo
..oqnnmooo
...omnnnUToo
.....oonT4332
.......oo332o
.........ooo
"""),
'SL_IN': (12, 38, """
....oqq
...oqnn
..oqnnm
..oqnmo
..oqnmo
.oqnmo
.oqnnmoo
.oqnnnnnoooo
.oqnnnnnnU34o
..ommnnnnTR32o
...oooooooooo
"""),
'SR_EASY': (30, 38, """
nnmo
nnnmo
onnmo
onnmo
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
"""),
'SR_AKIMBO': (27, 38, """
...nmo
...nnnmo
...onnnmo
....onnnmo
.....onnnmo
......onnnmo
......onnnmo
....ooonnnmo
..ooUTnnnmo
.2334Rmmoo
.o332ooo
..ooo
"""),
'SR_IN': (24, 38, """
......nmo
......nnmo
......onnmo
......onnmo
......onnmo
.......onnmo
......oonnmo
.oooooqnnnmo
o43Uqnnnnmmo
o332Tnmmmmo
.ooooooooo
"""),
'E_EASY': (18, 38, """
.oqqn
oqnnml
oqnnml
oqnnml
oqnnml
oqnnml
.oqnml
.oqnml
.oqnml
..oUTRl
..o433o
..o433o
...o32o
....oo
"""),
'W_EASY': (25, 38, """
..nqqo
.lqnnmo
.lqnnmo
.lqnnmo
.lqnnmo
.lqnnmo
.lqnmo
.lqnmo
.lqnmo
lUTRo
o433o
o332o
o32o
.oo
"""),
'W_IN': (17, 38, """
..........nqqo
.........lqnnmo
.........lqnnmo
.........lqnnmo
.........lqnnmo
.........lqnnmo
.........lqnnmo
...ooolllqnnnmo
.o43UTqnnnnnmo
o433TRmnnnmmo
.oooooooooo
"""),
'E_IN': (18, 38, """
.oqqn
oqnnml
oqnnml
oqnnml
oqnnml
oqnnml
oqnnml
oqnnmllllllo
.oqnnnnnnUT43o
..omnnnnmTR433o
....oooooooooo
"""),
'W_AKIMBO': (25, 38, """
.lnqqo....
.lqnnmo...
.oqnnmo...
..oqnnmo..
...oqnnmo.
....oqnnmo
.....onnmo
...ooonnmo
.o4433TRo.
.o332oo...
..ooo.....
"""),
    'E_AKIMBO': (15, 38, """
.....oqno
....oqqnmo
....oqnnmo
...oqnnmo
..oqnnmo
.oqnnmo
.oqnnooo
.onnnnUT33o
..onmmTR322o
...oooo332o
.......ooo
"""),
}
OLD = {'S': (17, 25, """
.CCC.......CCC.
C.............C
333222...222333
...............
...............
2.............2
333332...233333
.bb32.ppp.23bb.
..b.b..b..b.b..
"""), 'E': (26, 25, """
...CCC.
..C....
..222..
.......
.......
.......
33...2.
....2..
bb..2..
"""), 'W': (17, 25, """
.CCC...
....C..
..222..
.......
.......
.......
.2...33
..2....
..2..bb
""")}
BROW = {'S': (18, 25, """
CCC.......CCC
"""), 'E': (29, 25, """
CCC
"""), 'W': (18, 25, """
CCC
""")}
AGE = {'S': (18, 25, """
CCC.......CCC
.............
.............
.............
.............
.............
.............
..2.......2..
"""), 'E': (28, 25, """
.CCC
"""), 'W': (18, 25, """
CCC
""")}
SPECS = {'S': (16, 27, """
.O.....O.O.....O
.O.....OOO.....O
.O.....O.O.....O
..O...O...O...O.
...OOO.....OOO..
"""), 'E': (25, 27, """
...O....O
.IIO....O
...O....O
....O..O.
.....OO..
"""), 'W': (16, 27, """
O....O...
O....OII.
O....O...
.O..O....
..OO.....
""")}
GLASSES = {'S': (16, 27, """
..IIIII...IIIII.
.I3....III....3I
.O4....O.O....3O
.O3....O.O....2O
..OOOOO.b.OOOOO.
"""), 'E': (25, 27, """
.OIIIIIII
...O....O
...O....O
...O....O
....OOOO.
"""), 'W': (16, 27, """
IIIIIIIO.
O....O...
O....O...
O....O...
.OOOO....
""")}

# ---- IRIS, 38: the seamstress. Pale waves that flick out at the shoulders, a rose cardigan open over a plum top, her yellow tape measure
WOMEN['iris'] = {'age': 'mid', 'pal': dict(SKIN['fair'], **{'d': '#e58aa0', 'f': '#fbd0da', '0': '#ec9c97', '3': '#fccdb0', '4': '#ffe8d0', 'L': '#c03a62', 'p': '#dc6c7e',
    'A': '#6a4c2a', 'B': '#94703f', 'C': '#bf9a5a', 'D': '#e2c680', 'E': '#f6e4a8', 'F': '#fffade', 'w': '#e2e8ee', 'g': '#ffffff', 'i': '#2a4a8a', 'j': '#6f9ad8',
    'l': '#6b1f3c', 'm': '#a23a5e', 'n': '#d9668a', 'q': '#f7a4b6', 'Q': '#2a1440', 'R': '#462560', 'T': '#6b3c8a', 'U': '#9668b4',
    'G': '#1c1f3a', 'H': '#2f355c', 'M': '#474f84', 'N': '#6f79b0', 'W': '#2a0e14', 'X': '#4c1822', 'Y': '#7c2a36', 'Z': '#b45866',
    'y': '#f6cf4c', 'v': '#b98420', 'x': '#8a1c2c', 'z': '#e2485a'}),
 'S': [(16, 37, """
oooooo33221oooooo.
oqqnyU4333TRynnmo.
oqnnyUT433TRynnmo.
.oqnyUUb3TTRynmo..
.oqnyUUTbTTRynmo..
.oqnvUTTRTTRvnmo..
..oqyUTTRTRQymo...
..oqyUTTTTRQymo...
..oqyUTTTTRQymlo..
..oqvUTTTTRQvnmo..
.oqnnTTTTTRQnnmlo.
.oqnnNMMMMHGnnmlo.
.oqnnNMMMMHGnnmlo.
oommmNMMMHMHmmlloo
.ooooNMMMHMMHoooo.
.oNNNMMMHMMMMMHo..
.oNNNMMMHMMMMHHGo.
.oNNMMMHMMMHMMHGo.
.oGGGGGGGGGGGGGGo.
...o332oo.o332o...
...o332o..o332o...
...o322o..o322o...
..oZYYXo..oZYYXo..
..oZYYYXo.oZYYYXo.
..ooooooo.ooooooo.
"""), 'SL_EASY', (11, 45, """
.dfd.
dfffd
ffyff
dfffd
.dxd.
"""), 'SR_AKIMBO', 'HEAD', (9, 15, """
...........AAAAAAAAA...........
........AAAEFFFEEDDDAAA........
......AAEFFFFEEDDDBDEEDCA......
.....AEFFFFEEDDDCBBDDEEDDCA....
....AEFFFEEDDDCCBDCCDDEEDDCA...
...AEFFEEDDDCCBBDDDCCDDEEDCA...
...AEFEEDDCCBDEEEDDDCCDDEEDCA..
..AEFEEDDCBDEEFEEDDCB.CDDEEDA..
..AEEEDDCBDEEFEEDDCB..BCDDEDCA.
..AEEDDCBDEEEEDDCCB...BBCDEDCA.
..AEEDDCBDDDDDCCB......BCDDDCA.
..AEDDCCBBCCCBB.......BBCDDDCA.
..AEDDDCB.............BCDEDDCA.
...AEDDCB.............BCDEDDA..
...AEEDCB.............BCDDDCA..
...AEEDDB.............BDDDDCA..
..AEEDDCB.............BCDDDDCA.
..AEFEDDCB...........BCDDEDDCA.
.AEFEEDDCB...........BCDDEEDDCA
.AEFEEDDCCB.........BCCDDEEEDDCA
AEEDDDDDCCA.........ACCDDDDDEDCA
AEDDCCDDDCA.........ACDDDCCDDDDA
AEDAAACDDCA..........ACDCAAACDDA
.AA...ACCA............ACA...AEA.
.......AA..............A.....A..
""")],
 'E': [(17, 37, """
..oooooo2211oo....
..oqqnnnyU433o....
..oqnnnnyU4433o...
..oqnnnnyUT433o...
..oqnnnnyUUTTTRo..
..oqnnnnyUTTTTRo..
...onnnnvUTTTTRo..
...oqnnnyTTTTRo...
...oqnnnyTTRRo....
..oqnnnnvTTTRo....
..oqnnnnmTTTRQo...
.oqnnnnnmMMMHGo...
.oqnnnnnmMMMMHo...
oommmmmmmMMMMHo...
.oNNNMMMHMMMMHo...
.oNNNMMMHMMMMHGo..
oNNNMMMHMMMMMHGo..
.oNNMMMHMMMMMMHGo.
.oGGGGGGGGGGGGGGo.
....o322oo332o....
....o322oo332o....
....o22o.o332o....
...oWXXooZYYXo....
...oWXXXoZYYYXo...
...oooooooooooo...
"""), 'E_EASY', (19, 45, """
.dfd.
dfffd
ffyff
dfffd
.dxd.
"""), 'HEAD', (9, 15, """
..........AAAAAAAAA........
.......AAAEFFFEEDDDAA......
.....AAEFFFFEEDDCDDEDCA....
....AEFFFFEEDDCCDEEEEDCA...
...AEFFFEEDDDCCDEEFEEDDCA..
..AEEFFEEDDDCCDEEFEEDDDCA..
..AEFFEEDDDCCDDEEEEDDCDDCA.
.AEEFEEDDDCCDDEEEDDCCBCDDA.
.AEFEEDDDCCDDEEEDDCB..BDDA.
.AEFEEDDCCDDEEEDDCB....BDA.
.AEEEDDDCCDEEEEDDCB.....BA.
.AEEEDDCCDDEEEDDCB.........
.AEEDDDCCDEEEDDDCB.........
.AEEDDCCDDEEDDDCB..........
.AEEDDCCDEEEDDDCB..........
.AEEDDCCDEEDDDCCB..........
.AEEDDDCCDEEDDDCB..........
..AEEDDCCDEEEDDCB..........
..AEEDDDCCDEEDDDCB.........
.AEEEDDDCCDDEEDDCB.........
AEEDDDDCCCDDEEEDCA.........
AEDCCDDDCCCDDEEDDCA........
AEDAACDDCCACDDEEDCA........
.AA..ACDCA.ACDDDCA.........
......AAA...AAACCA.........
...............AA..........
""")]}

# ---- CORA, about 50: the schoolteacher. Dark hair up in a knot with two pencils through it, one grey strand, a wine dress, her slate
WOMEN['cora'] = {'face': 'firm', 'age': 'late', 'pal': dict(SKIN['fair'], **{'0': '#e29689', '3': '#f6c6aa', '4': '#ffe2cc', 'L': '#b83246', 'p': '#cf6668',
    'A': '#1c1420', 'B': '#34263a', 'C': '#4c3a50', 'D': '#6f5a72', 'E': '#9a849a', 'F': '#d6c6d4', 'h': '#b7a6b4', 'w': '#e4e8ea', 'g': '#ffffff', 'i': '#6a3c16', 'j': '#bd8138',
    'l': '#4a1226', 'm': '#76203a', 'n': '#a83550', 'q': '#d8687a', 'R': '#b9b4c4', 'T': '#e6e2e8', 'U': '#ffffff', 'G': '#34323e', 'H': '#4e4b5a', 'M': '#716d7e', 'N': '#9b97a6',
    'W': '#17121a', 'X': '#2a212c', 'Y': '#443848', 'Z': '#6f6074', 'k': '#5a3620', 'K': '#f2c24e', 'J': '#c48a2c', 'f': '#f0907c', 'x': '#6a1a32', 'y': '#c04462', 'I': '#262c40', 'O': '#5a6684',
    'r': '#6b4526', 's': '#94683e', 't': '#bd8f58', 'u': '#e0bd86', 'a': '#232b36', 'e': '#e8ecee'}),
 'S': [(16, 37, """
oooooo33221oooooo...
oqqnUUU433TTTnmmo...
oqnnnUUU3TTTnnnmo...
.oqnnnUUKTTnnnmo....
.oqnnnnnmnnnnnmo....
.oqnnnnnmnnnnmlo....
.oqnnnnnmnnnmmlo....
..oqnnnnmnnmmlo.....
..oqnnnnmnnmmlo.....
..oqnnnnmnnmmlo.....
.okkkkkkKJkkkkko....
..oqnnnnnnnnmmlo....
.oqnnnnnnmnnnmlo....
.oqnnnnnnmnnnmmlo...
oqnnnnmnnnmnnmmlo...
oqnnnnmnnnmnnnmlo...
oqnnnmmnnnmmnnmmlo..
ollllllllllllllllo..
...oNMHoo.oNMHo.....
...oNMHo..oNMHo.....
...oNMHo..oNMHo.....
...oNMHo..oNMHo.....
..oZYYXo..oZYYXo....
..oZYYYXo.oZYYYXo...
..ooooooo.ooooooo...
"""), 'SL_EASY', (18, 39, """
orrrrrrrrro
ouuuuuuuuto
ouaaaaaaato
otaeeeaaato
otaaaaaaato
otaeeaeeaso
otaaaaaaaso
otaeeeeaaso
osaaaaaaaso
osssssssrro
ooooooooooo
"""), 'SR_IN', 'HEAD', 'BROW', (20, 31, """
.2.....2.
2.......2
"""), 'GLASSES', (9, 10, """
............AAAAAAA
........JKAAEFFEDDCAAKf
..........AEFEDDDDCCA
...........ACDDDCCCA
...........xyyyyyyxx
.........AAAEFFEEDDAAA
.......AAEFFFEEDDDDDCCA
......AEFFFEEDDDCDDDDDCA
.....AEFFEEDDDCCDDDEEDDCA
.....AEFEEDDDCCDDDDEEDDCA
.....AEEEDDDCCDDBDDDEEDCA
.....AEEDDDCCDDB.BCDDEDCA
.....AEDDDCCDDB...BCDDhCA
.....AEhDCCDDB.....BCDhCA
.....AEhDCDCB.......BChDA
.....AhDhCCB.........BhDA
.....AhDhCB...........BhA
.....AhhDB............BDA
.....AhDB.............BDA
.....AhDB.............hDA
.....ADDB.............DCA
""")],
 'E': [(17, 37, """
..oooooo2211oo......
..oqqnnnUU33To......
..oqnnnnmUUTTo......
..oqnnnnnnnTnno.....
..oqnnnnnnnnnnmo....
..oqnnnnnnnnnnlo....
...oqnnnnnnnnmmlo...
...oqnnnnnnmlllo....
...oqnnnnnnmmlo.....
...oqnnnnnnmmlo.....
..okkkkkkkkKKJo.....
..oqnnnnnnnnmlo.....
.oqnnnnmnnnnmlo.....
.oqnnnnmnnnnnmlo....
oqnnnnmnnnmnnnmlo...
oqnnnmnnnnmnnnmlo...
oqnnnmnnnnnmnnmmlo..
ollllllllllllllllo..
....oHHGooNMHo......
....oHHGooNMHo......
....oHGo.oNMHo......
....oHGo.oNMHo......
...oWXXooZYYXo......
...oWXXXoZYYYXo.....
...oooooooooooo.....
"""), (29, 38, """
...ooooo
.oouuuuto
ouutaaaso
otaaaaaso
oteeeaaso
otaaaaaso
oteeaeaso
otaaaaaso
oteeaaaso
qnmUT4aso
nnmUT33so
mmlRT32ro
oooooooo
"""), 'E_EASY', 'HEAD', 'BROW', (33, 31, """
.2
2.
"""), 'GLASSES', (9, 10, """
.........AAAAAA
.....JKAAEFFEDCAAKf
.......AEFEDDDDCA
........ACDDDCCA
........xyyyyyyx
.......AAAEFFEEDDAAAA
.....AAEFFFFEEDDDDDDDAA
....AEFFFEEDDDDCDDDDDDDCA
...AEFFFEEDDDDCCDDDDhDDCA
...AEFFEEDDDCCDDDDhDDCDDCA
...AEFFEEDDDCCDDDhEDDCCDCA
...AEFEEDDDCCDDDhEDDCCBDCA
...AEEEDDDCCDDDhEDDCCB.BDA
...AEEDDDCCDDDhEDDCCB...BA
...AEEDDDCCDDhEDDCCB.....A
...AEDDDCCDDhDEDhCB
...AEDDCCDDDhDEDhCB
...AEDDCCDDDDDDDhCB
....AEDDCCDDDDDDhCB
....AEEDDCCDDDDCCB
.....AEEDDCCDDDCCB
......AEEDDCCDDCA
.......AAEDDCCCA
.........AACDCCA
...........AAAA
"""), (22, 27, """
434
323
332
.2.
""")]}

# ---- TESS, 52: keeps the Lantern Inn. Copper hair with a grey sweep from the parting, all of it over one shoulder; a green dress, keys, a lit lantern
LANTERN = """
...ooo...
.onnmmno.
ommmmmmmo
.oyzzyro.
.oyzzyro.
.oyzzyro.
.oryyrro.
ommmmmmmo
..ooooo..
"""
WOMEN['tess'] = {'face': 'firm', 'age': 'late', 'pal': dict(SKIN['fair'], **{'0': '#e6987f', '3': '#f8c4a0', '4': '#ffdfbe', 'L': '#bd3b40', 'p': '#d56c5e',
    'A': '#4a1c14', 'B': '#74301c', 'C': '#9e4a26', 'D': '#c86c38', 'E': '#e69a5c', 'F': '#fccb96', 'c': '#c48c68', 'd': '#deb99c', 'w': '#e6ece4', 'g': '#ffffff', 'i': '#6a4418', 'j': '#c08c3a',
    'l': '#122c24', 'm': '#1e4a38', 'n': '#2f6e50', 'q': '#5c9c74', 'R': '#b0a084', 'T': '#e4d8ba', 'U': '#fff8e2', 'W': '#22130c', 'X': '#3c2416', 'Y': '#64402a', 'Z': '#966844',
    'G': '#4a3226', 'H': '#6e4c3a', 'M': '#94705a', 'N': '#b89478', 'k': '#5a3620', 'K': '#f2c65a', 'J': '#b88a34', '5': '#2a2830', '6': '#4b4a50', '7': '#86848a', 'y': '#ffd873', 'z': '#fff2b8', 'r': '#e08a2c'}),
 'S': [(16, 37, """
oooooo33221oooooo...
oqqnnU4333TRnnmmo...
oqnnnUU43TTRnnnmo...
.oqnnnUUTTRnnnmo....
.oqnnnnnmnnnnnmo....
.oqnnnnnmnnnnmlo....
..oqnnnnmnnnmlo.....
...oqnnnmnnmlo......
...oqnnnmnnmlo......
..okkkkkKJkkkko.....
.oqnnKJnnnnnmmmlo...
oqnnnJnnnmnnnmmlo...
oqnnKJKnnmnnnmmmlo..
oqnnJnJnnmnnmnmmlo..
oqnnKnnnnnmnnmmlo...
oqnnnnmnnnmnnnmlo...
oqnnnmnnnnnmnnnmmlo.
oqnnnmnnnnnmnnnnmlo.
.olllllllllllllllo..
....oNMHo.oNMHo.....
....oNMHo.oNMHo.....
....oZYXo.oZYXo.....
...oZYYXo.oZYYXo....
...oZYYYXooZYYYXo...
...ooooooooooooooo..
"""), 'SL_EASY', (29, 50, """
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
"""), 'SR_EASY', 'HEAD', 'BROW', (17, 27, """
o............o
"""), (9, 15, """
...........AAAAAAAAA...........
........AAAEEFFFEEDDAAA........
......AAEDDEFFFFEEDDDDCAA......
.....AEEDCDDEFFFFEEDDDDDCA.....
....AEEDCCCdDEEFFFEEDDDDDCA....
...AEEDDCBCcddEEEFFEEDDDDDCA...
...AEEDDCB.BCcdddddEEEDDDDCA...
...AEEDCB...BCCcdddcddEDDDDCA..
...AEEDCB.....BBCcdddcddDDDCA..
...AEDDCB........BCcdddcdDDCA..
...AEDDCB..........BCcddcdDCA..
...AEEDCB............BCDEcdDCA.
...AEEDCB.............BCDcdDCA.
...AEEDDB.............BCDcdDDA.
....AEDCB.............BDDEcdCA.
....AEDDB.............BDEEdDCA.
....AEEDCB...........BCDEEDDCA.
.....AEDCB...........BDEFEDDCA.
.....AEEDCB.........BCDEFEDDCA.
......AEDCA........ABCDEEEDDCA.
......AEEDA........ACDDEEDDDDCA
.......AEDA........ACDEEDDDDDCA
........AA.........ACDEFEDDDCCA
...................ACDEFEEDDCA.
...................ACDDEFEDDCA.
....................ACDEFEEDCA.
....................ACDDEEEDDA.
.....................ACDEEEDCA.
.....................ACDDEEDCA.
......................ACDEEDCA.
......................ACDDDCA..
.......................ACDCA...
........................AAA....
""")],
 'E': [(17, 37, """
....oooo2211oo......
...oqnnnUT33o.......
..oqqnnnnUTTo.......
..oqnnnnnnnnmo......
..oqnnnnnnnnnmo.....
..oqnnnnnnnnnmlo....
..oqnnnnnnnnnmlo....
...oqnnnnnnnmlo.....
...oqnnnnnnnmo......
..okkkkkkkkKJo......
.oqnnnnnnKJnmlo.....
oqnnnnnmnnJnmlo.....
oqnnnnnmnKJKnmlo....
oqnnnnmnnJnJnmlo....
oqnnnnmnnnKnnnmlo...
oqnnnmnnnnmnnnmlo...
oqnnmnnnnnnnmnnmlo..
oqnnmnnnnnnnmnnmmlo.
.olllllllllllllllo..
....oHGo.oNMHo......
....oHGo.oNMHo......
....oXXoooZYXo......
...oWXXooZYYXo......
...oWXXXoZYYYXo.....
...oooooooooooo.....
"""), (31, 50, """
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
"""), (18, 39, """
..oooo
.oqqnno
.oqnnnl
.oqnnnml
.oqnnnnml
..oqnnnml
..oqnnnnmoooo
...oqnnnnnnnnoooo
...oqnnnnnnnnUT443o
....ommnnnnnmTR3332o
.....ollmmmmmoo322o
......oooooooo.ooo
"""), 'HEAD', 'BROW', (9, 15, """
..........AAAAAAAAA........
.......AAAEFFFEEDDDAA......
.....AAEEFFFEEDDCDDEDCA....
....AEEFFFEEDDDCCdEEEDCA...
...AEEFFEEDDDDCcdddddDDCA..
..AEEFFEEDDDCCcdddddcDDCA..
..AEFFEEDDDCCcdddddcDDDA...
.AEEFEEDDDCcdddddcDDCB.....
.AEFEEDDDCcdddddcDCB.......
.AEEEDDDCcdddddDDCB........
.AEEEDDCCcddddDDCB.........
.AEEDDDCCDDEEDDDB..........
.AEEDDCCDDEEDDDCB..........
.AEEDDCCDEEEDDDCB..........
..AEDDCCDEEDDDCCB..........
..AEDDDCCDEEDDDCB..........
..AEEDDCCDEEEDDCB..........
..AEEDDDCCDEEDDCB..........
...AEEDDDCCDEEDCB..........
....AEEDDDCCDDDCB..........
.....AAEEDDDCCCB...........
.......AAAADDDA............
...........AAA.............
""")]}

# ---- MAUD, about 50: the quarry's foreman. A red scarf knotted on top, auburn hair down one shoulder, hoops, a tan work jacket, both hands on her hips
WOMEN['maud'] = {'face': 'soft', 'age': 'mid', 'pal': dict(SKIN['fair'], **{'5': '#d3cbb8', '0': '#d08160', '1': '#6e3322', '2': '#b87048', '3': '#e0a274', '4': '#f6c99a', 'b': '#dc8662', 'p': '#c0604c', 'L': '#a83434',
    'A': '#38110e', 'B': '#5e1f16', 'C': '#883620', 'D': '#b05230', 'E': '#d67c48', 'F': '#f4b27a', 'w': '#ece8e0', 'g': '#ffffff', 'i': '#4a2c14', 'j': '#a06a2c',
    'l': '#4a381c', 'm': '#7c6236', 'n': '#b3935a', 'q': '#dcc48c', 'Q': '#4a0f14', 'R': '#7a1c20', 'T': '#ac2f2c', 'U': '#d6604c', 'G': '#22304e', 'H': '#385078', 'M': '#54749e', 'N': '#86a6c8',
    'W': '#1f140e', 'X': '#3a2818', 'Y': '#62482e', 'Z': '#94724a', 'k': '#4a2a18', 'K': '#f4c856', 'J': '#b8842e', 'x': '#7e1a20', 'y': '#d23c36', 'v': '#f47c66'}),
 'S': [(16, 37, """
oooooo33221oooooo....
oqqqnUU433TRnnmmo....
oqqqmUUT3TTRmnnmo....
.oqnnmUUTTRmnnmo.....
.oqnnmUTRTRmnnmo.....
.oqnnmUTRTRmnnlo.....
..oqnmUTRTRmmmo......
..oqnmUTRTRmmmo......
..oqnmUTRTRmnmlo.....
..oqnnmTRRQnnmlo.....
..ooookkKJkkoooo.....
oNNNMMMMMMMMMHHGo....
oNNNNNMMHMMMMHHGo....
oNNNMMMHoNMMMHHGo....
..oNMMMHoNMMMHo......
..oNMMHo.oNMMHo......
..oNMMHo..oNMMHo.....
..oXXXXXo.oXXXXXo....
..oZYYYXo.oZYYYXo....
..oZYYYXo.oZYYYXo....
..oZYYYXo.oZYYYXo....
..oZYYYXo.oZYYYXo....
.oZYYYYXo.oZYYYYXo...
.oZYYYYYXooZYYYYYXo..
.ooooooooooooooooooo.
"""), 'SL_AKIMBO', 'SR_AKIMBO', 'HEAD', 'AGE', (18, 29, """
...........2
2..........2
"""), (9, 11, """
...............................
...............................
...............................
...............................
...........AAAAAAAAA...........
........AAAEFFFFEEDDAAA........
......AAEFFFFEEDDDDDDDDAA......
.....AEFFFFEEDDDDDCxxxxDCA.....
.....AvvyyyyyyyyyyxvvyyxyxA....
....xvyyyyyyyyyyyyxyyyyxyyxA...
...AExxDEEFFFEEDDExyxxyxDxDA...
...AEFEEDEEFFEEDCCxyDExyCDDCA..
...AEFEDDCDEEEDDCBCDDEEDCCDCA..
...AEEEDDCCDDDDCB.BCDDDDCBDCA..
...AEEDDCBBCDDCB...BCDDCBCDCA..
...AEEDDCB.BBB......BBBBCDDCA..
..AEFEDDB.............BCDDCA...
..AEFEDCB.............BCDDCA...
..AEEDDCB.............BCDDCA...
..AEEDDCB.............BDDCA....
..AEEDDCB.............BDDCA....
..AEFEDDCB...........BCDCA.....
..AEFEEDCB...........KDCA......
..AEEFEEDDCB........K.KA.......
..AEEFFEEDCA.........K.........
...AEEFFEDDCA..................
...AEDEEFFEDCA.................
....AEDDEFFEDCA................
.....AEEDDEFEDCA...............
......AEEDEEEDCA...............
......AEEEDEEDCA...............
.......AEEDDEDCA...............
........AEEDDCA................
.........AEDCA.................
..........AAA..................
...............................
...............................
""")],
 'E': [(17, 37, """
..oooooo2211oo....
..oqqnnnmU43To....
..oqnnnnnUUTTo....
..oqnnnnnmUTTTo...
..oqnnnnnmUTTTRo..
..oqnnnnnmUTTTRo..
...onnnnnmTTTTRo..
...oqnnnnmTTTRo...
...oqnnnnmTTRo....
..oqnnnnnmTTRQo...
..oqnnnnnmkKJko...
oommmmmmmmMMMHo...
oNNNMMMMMMMMMHo...
oNNNMMMMMMMMHGo...
..oHHMoNNMMMHo....
..oHHHoNNMMHo.....
..oGHHoNNMMHo.....
..oXXo.oXXXXXo....
.oWXXo.oZYYYXo....
.oWXXo.oZYYYXo....
.oWXXo.oZYYYXo....
.oWXXo.oZYYYXo....
.oWXXXooZYYYYXo...
.oWXXXXoZZYYYYXo..
.oooooooooooooooo.
"""), 'HEAD', 'BROW', (27, 29, """
2.
.2
"""), (9, 11, """
...........................
...........................
...........................
...........................
..........AAAAAAAAA........
.......AAAEFFFEEDDDAA......
.....AAEFFFFEEDDDDDDDCA....
....AEFFFFEEDDCDDDDDDDCA...
...AEFFFEEDDDCDDDDDyyyyyA..
..AEEFFEEDDDCDyyyyyyyyyyxA.
..AEFFEEDDyyyyyyyyyxxxxEDA.
.AEEFvyyyyyyyxxxxDEEFEEDCA.
.AvvyyyyyxxxEDDCCDDEEBCDCA.
.xvyyxxxDDDEEDDDCCDDB..BCA.
.AxxEDDCCDDEEDDDCCB.....BA.
.AEEDDDCCDEEEDDDCB.........
.AEEDDCCDDEEDDDCCB.........
.AEEDDCCDEEDDDDCB..........
..AEDDCCDEEDDDCCB..........
..AEDDDCDEEDDDCB...........
..AEEDDCCDEEDDCB...........
...AEEDDCDEEDDCB...........
...AEEDDCCDEEDCB...........
....AEEDDCDEEDCKK..........
.....AAEDCDEEDCK.K.........
.......AACDEEDDCK..........
.........ACDEEDDA..........
.........ACDEFEDA..........
.........ACDEFEDCA.........
........ACDDEFEDCA.........
........ACDEEEEDCA.........
........ACDEEEDDCA.........
.........ACDEEDCA..........
..........ACDCA............
...........AAA.............
...........................
...........................
...........................
"""), 'E_EASY']}

# ---- IDA, the pastor's wife, plays the organ. Ash-gold hair in soft rolls, a pink flower, a blue dress with a white collar, a pink apron, her hymn book
WOMEN['ida'] = {'face': 'soft', 'age': 'late', 'pal': dict(SKIN['fair'], **{'0': '#eaa293', '3': '#fbcab0', '4': '#ffe6d2', 'b': '#f4a496', 'p': '#d97a76', 'L': '#c4505c',
    'A': '#4a3a32', 'B': '#6e5a4c', 'C': '#947e6a', 'D': '#b8a48c', 'E': '#d8cab4', 'F': '#f6efe2', 'w': '#e2e8ee', 'g': '#ffffff', 'i': '#2f558c', 'j': '#7aa8dc',
    'l': '#1f2f4c', 'm': '#365681', 'n': '#5080b2', 'q': '#8db6dc', 'R': '#b4bccb', 'T': '#e2e5ea', 'U': '#ffffff', 'r': '#8a4a58', 's': '#b9737e', 't': '#e2a5a8', 'u': '#f8d2cc',
    'G': '#6b4a3c', 'H': '#94705a', 'M': '#bd957a', 'N': '#dcb99c', 'W': '#22130c', 'X': '#3c2618', 'Y': '#634430', 'Z': '#96704e',
    'x': '#4a1420', 'y': '#7e2436', 'K': '#f0c456', 'e': '#f4ecdc', '7': '#c04a72', '8': '#f28aa8', '9': '#ffc6d2'}),
 'S': [(16, 37, """
oooooo33221oooooo...
oqqnUUU333TTTnmmo...
oqnnnUUUTTTTnnnmo...
.oqnnnUTnTTnnnmo....
.oqnnnnnmnnnnnmo....
.oqnnnnnmnnnnmlo....
.oqnnnnnmnnnmmmlo...
.oqnnnnnmnnnmmlo....
.oqnnnnnmnnnmmlo....
.oqnnnnnmnnnmmlo....
..ouuuuttttttsro....
.oqnuuuuttttssmlo...
.oqnuuuttttttssmo...
oqnnuuutttsttssmlo..
oqnnuuuttttttssmlo..
oqnnuuutttsttssmlo..
oqnnuuuttstttssmlo..
oqnnssssssssssrmlo..
oqnnnnmnnnnmnnnmlo..
ollllllllllllllllo..
...oNMHoo.oNMHo.....
...oNMHo..oNMHo.....
..oZYYXo..oZYYXo....
..oZYYYXo.oZYYYXo...
..ooooooo.ooooooo...
"""), 'SL_EASY', (20, 40, """
oooooooo
oyyyKyyo
oyyKKKyo
oyyyKyyo
oyyyKyxo
oyyyyyxo
oeeeeeeo
oooooooo
"""), 'SR_IN', 'HEAD', 'AGE', (17, 27, """
.AAAA.....AAA.
AA...........A
"""), (9, 15, """
..........AAAAAAAAAA...........
.......AAAEEFFFEEDDDAAA........
.....AAEEFFFFEEDDCDDDDDCAA.....
....AEEFFFFEEDDCCDDEEEDDDCA....
...AEEFFFEEDDCCDDEEFEEDDDDCA...
..AEEFFEEDDCCBDEEFFEEDDCDDCA...
..AEFFEEDDCB.BBDEEEEEDDCCDDCA..
..AEFEEDDCB....BCDEEEEDDCDDCA..
.AEEFEDDCB.......BCDEEEDDCDDCA.
.AEFEEDDCB.........BCDEEDDCDCA.
.AEFEDDCB............BCDEEDDCA.
.AEEEDDCB.............BCDEEDDCA
.AEEDDDCB.............BCDDEDDCA
.AEEDDCCB.............BCDDEEDCA
.AEDDDCB..............BCDDEEDCA
.AEEDCCB..............BCDEEDDCA
.AEEDDDCB.............BDDEEDCA.
..AEEEDDCB...........BCDEEDDCA.
..AEFFEEDDB.........BCDEFFEDCA.
...AEEFFEDA.........ADEFFEDCA..
....AAEEDA...........ADDDCAA...
......AAA.............AAA......
"""), (12, 21, """
.99.
9889
8KK7
7887
.77.
""")],
 'E': [(17, 37, """
....oooo2211oo......
...oqnnnUU33o.......
..oqqnnnmUUTTo......
..oqnnnnnnTnmo......
..oqnnnnnnnnnmo.....
..oqnnnnnnnnnmlo....
..oqnnnnnnnnnmmlo...
...oqnnnnnnnmmlo....
...oqnnnnnnnnmo.....
...oqnnnnnnnnmo.....
..otttttttttsro.....
.oqnnnmnuuttsro.....
.oqnnnmnuuuttsro....
.oqnnnmnuuuttsro....
oqnnnmnnuuttttsro...
oqnnmnnnuutsttsro...
oqnnmnnnuutsttssro..
oqnnmnnnsssssssrro..
oqnnmnnnnnmnnnnmlo..
ollllllllllllllllo..
....oHHGooNMHo......
....oHGo.oNMHo......
...oWXXooZYYXo......
...oWXXXoZYYYXo.....
...oooooooooooo.....
"""), (30, 38, """
.ooooo
.oyyxeo
.oyyxeo
.oyyxeo
.oyyxeo
.oyyxeo
ooyyxeoo
qnmUT43o
nnmUT33o
mmlRT22o
ooooooo
"""), 'E_EASY', 'HEAD', 'AGE', (28, 27, """
AAA
"""), (9, 15, """
..........AAAAAAAAA........
.......AAAEFFFEEDDDAA......
.....AAEFFFFEEDDCDDEDCA....
....AEFFFFEEDDCCDEEEDDCA...
...AEFFFEEDDCCDDEEEEDDDCA..
..AEEFFEEDDCCDDEEEEDDDDCA..
..AEFFEEDDCCDDEEEEDDCCDA...
.AEEFEEDDCCDDEEEEDDCCB.....
.AEFEEDDCCDDEEEEDDCB.......
.AEFEEDDCCDEEEEDDCB........
.AEEEDDCCDDEEEDDCB.........
.AEEEDDCCDDEEEDDB..........
AEEEDDCCDDEEEDDCB..........
AEEDDCCDDEEEDDDCB..........
AEEDDCCDDEEEDDDCB..........
AEFEDDCCDDEEEDDCB..........
AEFFEDDCCDDEEEDCB..........
AEEFFEEDDCCDEEDCB..........
.AEEFFFEEDDDEEDCB..........
..AEEEFFFEEEEDDCA..........
...AAEEEEEEDDCCA...........
.....AAAAAAAAAA............
"""), (21, 21, """
.99.
9889
8KK7
7887
.77.
""")]}

# ---- ORLA, keeps the orchard. Silver hair up in a loose bun under an orange scarf, green eyes, brown arms, a rust dress, a cream apron, a basket of apples
WOMEN['orla'] = {'face': 'soft', 'age': 'smile', 'pal': dict(SKIN['fair'], **{'0': '#dd8f70', '1': '#8a4028', '2': '#cc7e58', '3': '#eeb48a', '4': '#fdd8ae', 'b': '#e8906c', 'p': '#cc6a56', 'L': '#b8443c',
    'A': '#55525e', 'B': '#7c7886', 'C': '#a3a0ac', 'D': '#c8c6ce', 'E': '#e6e5e9', 'F': '#ffffff', 'w': '#eceee8', 'g': '#ffffff', 'i': '#2c6434', 'j': '#74b45c',
    'l': '#3f1a10', 'm': '#74331a', 'n': '#ac5530', 'q': '#d98a54', 'R': '#c3b492', 'T': '#e6dabb', 'U': '#fff8e4', 'r': '#8a7a5e', 's': '#c3b492', 't': '#e8dcbc', 'u': '#fff8e4',
    'G': '#5a4634', 'H': '#7e6650', 'M': '#a68a70', 'N': '#ccb296', 'W': '#22130c', 'X': '#3c2618', 'Y': '#634430', 'Z': '#96704e',
    'x': '#9c3a1c', 'y': '#e8743c', 'V': '#c4532a', 'v': '#ffab74', '5': '#7c1420', '6': '#c42a30', '7': '#f0625a', '8': '#6a9c48', 'a': '#4a2c14', 'c': '#74491f', 'd': '#a9763a', 'e': '#dcb06a'}),
 'S': [(16, 37, """
oooooo33221oooooo...
oqqnUU4333TTnnmmo...
oqnnnUU33TTnnnnmo...
.oqnnuUUTTtnnnmo....
.oqnnuutttsnnnmo....
.oqnnuutttsnnmlo....
.oqnnuutttsnnnmo....
.oqnnuutttsnmmlo....
.oqnnuutttsnmmlo....
.oqnnuutttsnmmlo....
..ouuuuttttttsro....
.oqnuuuuttttssmlo...
.oqnuuuttttttssmo...
oqnnuuutttsttssmlo..
oqnnuuuttttttssmlo..
oqnnuuutttsttssmlo..
oqnnuuuttstttssmlo..
oqnnssssssssssrmlo..
ollllllllllllllllo..
...oNMHoo.oNMHo.....
...oNMHo..oNMHo.....
...oNMHo..oNMHo.....
..oZYYXo..oZYYXo....
..oZYYYXo.oZYYYXo...
..ooooooo.ooooooo...
"""), (16, 41, """
...55...555.5....
..5675.56758675..
.567665666566765.
.566666665666665.
aaaaaaaaaaaaaaaaa
aeddeddeddeddedca
addcddcddcddcddca
.aeddeddeddeddca.
.addcddcddcddcca.
..aaaaaaaaaaaaa..
"""), (11, 38, """
....oqq
...oqnn
..oqnnm
..oqnmo
.oqnnmo
.oqnmo
.oUTRo
.o43o
.o433oo
..o4433o
...o333o
....ooo
"""), (28, 38, """
..nmo
..nnmo
..onnmo
..onnmo
..onnnmo
...onnmo
...oUTRo
....o32o
..oo332o
.o3332o
.o332o
..ooo
"""), 'HEAD', 'OLD', (17, 28, """
3AAAAA...AAAAA3
3Awgiw...wgiwA3
..3jj3...3jj3..
"""), (9, 14, """
...........xxxxxxxxx...........
........xxxvvvvyyyyyxxx........
......xxvvvvvvyyyyyyyyVxx......
.....xvvvvvvyyyyyyyyyyyVVx.....
....xvvvvvyyyyyyyVyyyyyyVVx....
....xvvvyyyyyyyVVyyyyyyyyVVx...
...xvyyyyyyyVVVyyyyyyVVVVxxx...
...AExxVVVVyyyyyyyVVVVVxxEDA...
...AEFFEEDDCBDDEEFEEDDCCDDCA...
..AEEFEEDDCB.BDDEEEEDDCCDDDCA..
..AEFEEDDCB...BCDDEEDDCBDDDCA..
..AEFEDDCB......BCDDDCCBCDDCA..
..AEEDDCCB.........BBCCBCDEDCA.
..AEEDDCB.............BCDEEDCA.
..AEDDDCB.............BCDEDDCA.
...AEDDCB.............BCDDDCA..
...AEEDCB.............BCDEDCA..
...AEEDDB.............BDDEDCA..
....AEEDCB...........BCDEDCA...
....AEEDDB...........BDDEDCA...
.....AEEDCA.........ACDDCA.....
......AAEDA.........ADCAA......
........AA...........AA........
""")],
 'E': [(17, 37, """
....oooo2211oo......
...oqnnnUU33o.......
..oqqnnnmUUTTo......
..oqnnnnmuutso......
..oqnnnnmuuttso.....
..oqnnnnmuutttso....
...oqnnnmuuttttso...
...oqnnnmuutttso....
...oqnnnmuuuto......
...oqnnnmuuuto......
..otttttttttsro.....
.oqnnnmnuuttsro.....
.oqnnnmnuuuttsro....
.oqnnnmnuuuttsro....
oqnnnmnnuuttttsro...
oqnnmnnnuutsttsro...
oqnnmnnnuutsttssro..
oqnnmnnnsssssssrro..
ollllllllllllllllo..
....oHHGooNMHo......
....oHHGooNMHo......
....oHGo.oNMHo......
...oWXXooZYYXo......
...oWXXXoZYYYXo.....
...oooooooooooo.....
"""), (28, 40, """
..55.555
.567567665
.566656665
aaaaaaaaaaa
aeddeddedca
addcddcddca
.aeddeddca
.addcddcca
..aaaaaaa
"""), (18, 38, """
.oqqo
oqnnml
oqnnml
oqnnml
oqnnml
oqnnml
oUTTRl
.o44311
..o443331111
...oo4433332o
.....oo33332o
.......ooooo
"""), 'HEAD', 'OLD', (27, 28, """
.AAA
Awgi
3.jj
"""), (9, 14, """
..........xxxxxxxxx........
.......xxxvvvvyyyyyxx......
.....xxvvvvvvyyyyyyyVxx....
....xvvvvvvyyyyyyyyyyVVx...
...xvvvvvyyyyyyVyyyyyyVVx..
..xvvvvvyyyyyyVVyyyyyyVVx..
..xvvvyyyyyyyVVyyyyyyyVVVx.
.xvvvyyyyyyyVVyyyyxxxxxxxx.
.xvvyyyyyyyVVyyyxxDEEEEDA..
.xvvyyyyyyVVyyxDEDCCB......
.xvyyyyyyVVyyxDEDCB........
.xvyyyyyVVyyxDEEDCB........
.xyyyyyVVyyxDEEEDCB........
..xyyyVVyxDEEEDDCB.........
..xyyVVVxDEEEDDDCB.........
..xxVVVxDEEEDDCCB..........
.x.xVVxDEEEDDDCCB..........
xvxxyxxAEEEDDDCCB..........
xvyyxxxAEEEDDDDCB..........
.xvyxyxAAEEDDDDCB..........
..xxxVyxAAEEDDDCB..........
...xVxVx..AAEDDDCA.........
...xx.xx....AAAAA..........
""")]}

# ---- DELLA, the midwife. Two long dark braids going grey, gold spectacles, brown skin, a long lilac cardigan over mustard, her black bag
WOMEN['della'] = {'face': 'firm', 'age': 'late', 'pal': dict(SKIN['fair'], **{'0': '#b66e55', '1': '#5c2e22', '2': '#955339', '3': '#c48a60', '4': '#e2b184', 'b': '#cf7f60', 'p': '#a8524a', 'L': '#a03440',
    'A': '#17131c', 'B': '#2f2a37', 'C': '#4a4353', 'D': '#6a6272', 'E': '#9b93a1', 'F': '#c2bac8', 'w': '#ece8e4', 'g': '#ffffff', 'i': '#3a2012', 'j': '#8c5a30',
    'l': '#352a50', 'm': '#5a4a80', 'n': '#8a75b6', 'q': '#bfaee0', 'Q': '#5a3410', 'R': '#98621c', 'T': '#d29a38', 'U': '#f4cf74', 'G': '#22232c', 'H': '#383a48', 'M': '#565a6c', 'N': '#82879a',
    'W': '#17121a', 'X': '#2a212c', 'Y': '#443848', 'Z': '#6f6074', 'k': '#4a2c18', 'K': '#f6d264', 'J': '#c08a30', 'I': '#7e5420', 'O': '#f4d884',
    'r': '#1f1420', 's': '#3a2838', 't': '#5a4054', 'u': '#86657c'}),
 'S': [(16, 37, """
oooooo33221oooooo...
oqqnnU4333TRnnmmo...
oqnnmUU33TTRmnnmo...
.oqnnmUUJTRmnnmo....
.oqnnmUTJTRmnnmo....
.oqnnmUTTTRmnnlo....
.oqnnmUTJTRmnnmo....
.oqnnmUTTTRmnnmo....
.oqnnmUTJTRmnnmo....
.oqnnmTTTRRmnmmlo...
.oqnnmkkkkkmnnmlo...
.oqnnmNMMHGmnnmlo...
.oqnnmNMHMGmnnmlo...
.oqnnmNMHMGmnnmlo...
.oqnnmNMoMGmnnmlo...
oqnnnmNMoMGmnnnmlo..
oqnnnmNMoMGmnnnmlo..
olllllNMoMHlllllllo.
..oooNMHooNMHooo....
...oNMMHo.oNMMHo....
...oNMMHo.oNMMHo....
...oNMMHo.oNMMHo....
..oZYYXXo.oZYYXXo...
..oZYYYXo.oZYYYXo...
..ooooooo.ooooooo...
"""), 'SL_EASY', (28, 50, """
....JKKJ
..oooooooo
.outtttttso
outttKKtttso
ottttttttsso
osssssssssro
orrrrrrrrrro
.oooooooooo
"""), 'SR_EASY', 'HEAD', 'AGE', 'SPECS', (9, 15, """
...........AAAAAAAAA...........
........AAAEEFFDEEFFAAA........
......AAEEFFFEDBDEEFFEDAA......
.....AEEFFFEEDCBCDEEFFEDCA.....
....AEEFFFEEDCBBBCDEEFFEDCA....
....AEFFFEEDCBC.CBCDEEFEDDCA...
...AEEFFEEDCB.....BCDEEEEDCA...
...AEFFEEDCB.......BCDEEEDDCA..
...AEFEEDCB.........BCDEEEDCA..
...AEEEDDB...........BCDEEDCA..
...AEEDDCB............BDDEDCA..
...AEEDCB.............BCDEDCA..
...AEDDCB.............BCDDDCA..
...AEDDCB.............BCDDDCA..
...AEEDCB.............BCDDDCA..
...AEEDCB.............BCDDDCA..
...AEEDCB.............BCDDCA...
....AEDDCB...........BCDDCA....
....AEEDCA...........ACDDCA....
....AEFDCDA.........ACEFDCA....
....AFEDBEA.........AEDBFEA....
....AEDBEFA.........AFEDBEA....
....ADBEFEA.........AEFEDBA....
....ABEFEDA.........ADEFEBA....
....AEFEDBA.........ABDEFEA....
.....AEDBEA.........AEBDEA.....
.....ADBEFA.........AFEBDA.....
.....ABEFEA.........AEFEBA.....
.....AEFEDA.........ADEFEA.....
......AEDA...........ADEA......
......JKKJ...........JKKJ......
......AEDA...........ADEA......
......AEDA...........ADEA......
.......AA.............AA.......
""")],
 'E': [(27, 50, """
....JKKJ
..oooooooo
.outtttttso
outttKKtttso
ottttttttsso
osssssssssro
orrrrrrrrrro
.oooooooooo
"""), (28, 43, """
.oooo....
onnnmo...
.onnnmo..
..onUTo..
...o443o.
...o332o.
...o322o.
....ooo..
"""), (17, 37, """
..oooooo2211oo...
..oqqnnnmU43To...
..oqnnnnnmUTTo...
..oqnnnnnmUTTTo..
..oqnnnnnmUTTTRo.
..oqnnnnnmUTTTRo.
...oqnnnnmTTTTTRo
...oqnnnnmTTTTRo.
...oqnnnnmTTTRo..
..oqnnnnnmTTTTRo.
..oqnnnnnmkkkko..
.oqnnnnnnmNMMHo..
.oqnnnnnnmNMMHo..
.oqnnnnnnmNMMHo..
.oqnnnnnnmNMMHo..
oqnnnnnnnmNMMHo..
oqnnnnnnnmNMMHo..
ollllllllllMMHo..
..oGHHooNMMMHo...
..oGHHo.oNMMHo...
..oGHHo.oNMMHo...
..oGHHo.oNMMHo...
..oWXXo.oZYYXXo..
..oWXXXooZYYYYXo.
..oooooooooooooo.
"""), 'E_EASY', 'HEAD', 'AGE', 'SPECS', (9, 15, """
..........AAAAAAAAA........
.......AAAEFFFDEEEDAA......
.....AAEFFFFEDDCDEFEDCA....
....AEFFFFEEDDCDDEFFEDCA...
...AEFFFEEDDDCDDEEFEEDDCA..
..AEEFFEEDDDCCDDEFEEDDDCA..
..AEFFEEDDDCCDDEEEEDDCDDCA.
.AEEFEEDDDCCDDEEEDDCCBCDDA.
.AEFEEDDDCCDDEEEDDCB..BDDA.
.AEFEEDDCCDDEEEDDCB....BDA.
.AEEEDDDCCDDEEEDDCB.....BA.
.AEEEDDCCDDEEEDDCB.........
.AEEDDDCCDDEEDDCCB.........
.AEEDDCCDDEEDDDCB..........
..AEDDCCDDEEDDDCB..........
..AEDDDCCDEEDDDCB..........
...AEEDDCCDDDDDCB..........
....AEEDDCCDDDDCB..........
.....AAEDDCCDDDCB..........
.......AAAACDEDCA..........
...........AEFDCDA.........
...........AFEDBEA.........
...........AEDBEFA.........
...........ADBEFEA.........
...........ABEFEDA.........
...........AEFEDBA.........
............AEDBEA.........
............ADBEFA.........
............ABEFEA.........
............AEFEDA.........
.............AEDA..........
.............JKKJ..........
.............AEDA..........
.............AEDA..........
..............AA...........
""")]}

# ---- AGNES, the oldest: small, her white hair in a high bun with a teal ribbon, half-moon glasses, a teal shawl with a brooch, folded hands, a violet skirt
WOMEN['agnes'] = {'pal': dict(SKIN['fair'], **{'0': '#e8a598', '3': '#fbccb4', '4': '#ffe8d8', 'b': '#f5a89c', 'p': '#d67e7c', 'L': '#c05862',
    'A': '#686478', 'B': '#918da4', 'C': '#b9b6c8', 'D': '#dad8e4', 'E': '#f1f0f6', 'F': '#ffffff', 'w': '#dfe6ee', 'g': '#ffffff', 'i': '#30619a', 'j': '#7db2e4',
    'l': '#1d3c42', 'm': '#39696c', 'n': '#5f9e9a', 'q': '#a0d0c6', 'R': '#c4bccc', 'T': '#e8e2ea', 'U': '#ffffff', 'G': '#2a1840', 'H': '#452a66', 'M': '#66438e', 'N': '#9270b8',
    'W': '#22130c', 'X': '#3c2618', 'Y': '#634430', 'Z': '#96704e', 'K': '#f6cc5c', 'J': '#c8902e', 'x': '#2c5c62', 'y': '#5fa8a6', 'v': '#a4dcd4', 'O': '#2f5f70', 'I': '#6b7594'}),
 'S': [(14, 40, """
.......oU433To
....ooonUU3TTRooo
...oqqnnqUKKRmnnmo
..oqqnnnnqKJmnnnnmo
.oqqnnnnnmoonnnnnnmo
.oqnnnnnmnooomnnnnmo
oqnnnnnmnnoMomnnnnmlo
oqnnnnmmnoMMMonnnnmlo
oqnnnmmnooMMMoomnnmlo
.ommmmmoNMMMMMHommlo
..oooooNNo443oMHoooo
.oNNNMMMo4332oMMMHGo
..oNNMMMo3322oMMMHGo
..oNNMMMMooooMMMMHGo
..oNNMMMHMMMMHMMMHGo
..oNMMMMHMMMMHMMMHGo
.oNNMMMMHMMMMMHMMMHGo
.oNMMMMHMMMMMMHMMMHGo
.oGGGGGGGGGGGGGGGGGGo
.....oZYYXo.oZYYXo
....oZYYYXo.oZYYYXo
....ooooooo.ooooooo
"""), ('HEAD', 0, 5), ('OLD', 0, 5), (17, 33, """
3AAAAA...AAAAA3
3Awgiw...wgiwA3
..3jj3...3jj3..
"""), (16, 34, """
........O
.O....OO.OO....O
..OOOOO...OOOOO.
"""), (21, 41, """
nUUKTTR
"""), (12, 14, """
.........AAAAAAA........
.......AAEFFEDDDAA......
......AEFFFEEDDCDCA.....
......AEFFEEDDCDDCA.....
......ACEEDDCDDDCCA.....
.......ACCDDDDCCCA......
.....AAAxyyyyyyyxAAA....
....AEFFEDDCBCEEDDDCA...
...AEFFEEDDCBCDEEEDDCA..
..AEFFEEDDCCBCCDEEEDDCA.
..AEFFEEDDCDBDCDDEEDDCA.
.AEFFEEDDCDB.BDCDDEEDDCA
AEEFEEDDCDB...BDCDDEDDCA
AEEFEDDCDB.....BDCDEDDCA
AEEFEDCDB.......BDCDEDCA
AEEFDCCB.........BCDEDCA
AEEEDCB...........BCDECA
AEEDDB.............BDDCA
AEEDCB.............BDDCA
AEEDB...............BDCA
AEEDB...............BDCA
AEEDB...............BDCA
.ADDC...............CDCA
..ACA...............ACA.
""")],
 'E': [(15, 40, """
....oooooo.......
..ooqqqnnnoo.....
.oqqnnnnnnnnoo...
.oqqnnnqmnnnUTo..
.oqnnnqmnnnnKnmo.
.oqnnqmnnnnnnnmo.
.oqnnqmnnnnnnmmo.
.oqnnnqmnnnnnnmlo
.oqnnnnqmmnnnnmo.
.oqnnnnnqqoo443oo
.oqmnnnmmo44332o.
..oommoooo3322o..
..oNNMMMHMMMooo..
..oNNMMMHMMMMHGo.
..oNMMMHMMMMMHGo.
.oNNMMMHMMMMMMHGo
.oNNMMHMMMMMMMHGo
.oNMMMHMMMMMMMHGo
.oGGGGGGGGGGGGGGo
...oXXo.oZYYXo...
...oXXXo.oZYYYXo.
...ooooo.ooooooo.
"""), ('HEAD', 1, 5), ('OLD', 1, 5), (28, 33, """
.AAA
Awgi
3.jj
"""), (26, 34, """
.OOO
....O...O
.....OOO
"""), (14, 14, """
.......AAAAAA.......
.....AAEFFEDDAA.....
....AEFFFEEDDCCA....
....AEFFEEDDCDCA....
....ACEEDDDCDCCA....
.....ACCDDDCCCA.....
....AAxyyyyyxAAA....
...AAEFFEDDCDDDDAA..
..AEFFFEEDDCDDEDDDA.
.AEFFFEEDDCCDEEDDDCA
.AEFFEEDDCCDDEEDDDCA
.AEFFEEDDCDDEEDDDCB.
.AEFFEDDCCDEEDDDCB..
.AEFFEDDCDDEEDDCB...
.AEFEEDDCDEEDDCB....
.AEFEDDCCDEDDCB.....
.AEFEDDCDDEDCB......
.AEEEDDCDEDDCB......
.AEEDDCCDEDDCB......
.AEEDDCDDDDCCB......
.ACEDDCDDDDCCB......
..AEDDCDDDCCB.......
..ACDDCDDCCCA.......
...AACDCCCAA........
.....AAAAA..........
""")]}

# ---- NAN, 68: runs the ferry. Two long white plaits under a broad blue hat, weathered brown skin, a green knitted gansey, sea boots, a coil of rope
WOMEN['nan'] = {'face': 'firm', 'pal': dict(SKIN['fair'], **{'0': '#c17857', '1': '#6a3324', '2': '#a9633f', '3': '#d29766', '4': '#ecbd8a', 'b': '#d98766', 'p': '#b05a48', 'L': '#a83c3c',
    'A': '#5c5a6c', 'B': '#8d8b9c', 'C': '#b4b2c0', 'D': '#d6d4de', 'E': '#efeef3', 'F': '#ffffff', 'w': '#ece8e4', 'g': '#ffffff', 'i': '#28506e', 'j': '#6aa6c8',
    'l': '#16301f', 'm': '#27523a', 'n': '#3f7d54', 'q': '#74b07a', 'Q': '#16301f', 'R': '#27523a', 'T': '#3f7d54', 'U': '#8cc48c', 'G': '#22232c', 'H': '#363844', 'M': '#50545f', 'N': '#7a808c',
    'W': '#1c120c', 'X': '#38261a', 'Y': '#5c4230', 'Z': '#8a6848', 'r': '#17233f', 's': '#27406e', 't': '#3f649c', 'u': '#7499cc', 'x': '#8a2c2a', 'y': '#d0503e',
    'c': '#6e4c26', 'd': '#a87f48', 'e': '#d8b478', 'f': '#f6e2ae'}),
 'S': [(16, 37, """
ooooooqnnnmoooooo
oqqnnnqnnnmnnnmmo
oqnnnnmmmmmnnnnmo
.oqnnqmnqmnqmnmo.
.oqnnnnnnnnnnnmo.
.oqnqmnqmnqmnmmo.
..oqnnnnnnnnnmo..
..oqnqmnqmnqmmo..
..oqnnnnnnnnnmo..
..oqmqmqmqmqmmo..
.oqmqmqmqmqmqmmo.
.olllllllllllllo.
.oNNMMMHMNMMMMHo.
.oNMMMMHoNMMMMHo.
.oNMMMHo.oNMMMHo.
.oNMMMHo.oNMMMHo.
.oNMMMHo.oNMMMHo.
.oNMMMHo.oNMMMHo.
oZZZYYXo.oZZZYYXo
oXXXXXXo.oXXXXXXo
.oZYYXo...oZYYXo.
.oZYYXo...oZYYXo.
oZZYYXo...oZYYYXo
oZYYYYXo..oZYYYYXo
oooooooo..oooooooo
"""), (19, 37, """
cfe
.cedc
..cfec
...cedc
....cfec
.....cedc
......cfec
.......cedc
..........oooooo..
.........oedeedeo.
........oefcoocdeo
........ofco..ocdo
........oeco..ocdo
........ofco..ocdo
........oeco..ocdo
........oedcoocdeo
.........oddeeddo.
..........oooooo..
"""), 'SL_EASY', 'SR_EASY', 'HEAD', 'AGE', (9, 23, """
...ADDEEDCB.......BCDDDCBA
..ADEEEDDCCBB....BBCCDDDCCBA
..AEFFEEDCB........BCDEEDDCA
..AEFEEDCB..........BDEEDDCA
..AEFEDCB............BDEEDCA
..AEFEDCB............BDEEDCA
..AEEEDCB............BDEDDCA
..AEEDDCB............BDEDDCA
..AEEDCB..............BDEDCA
...AEEDCB............BDEDCA
...AFEDCDA...........ACDDCA
....AFEDBDA...........ACDCA
.....AFDBEDA...........AAA
......ADBFEDA
......ABFEDCA
......AFFEDBA
......AFEDCDA
......AFEDBDA
......AFDBEDA
......ADBFEDA
......ABFEDCA
......AFFEDBA
......AFEDCDA
......AFEDBDA
......AFDBEDA
.......AEFEA
.......xyyyx
.......AEFDA
.......AEEDA
........AEA
.........A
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
 'E': [(15, 33, """
..AEA
.AEDA
AFEDCDA
AFEDBDA
AFDBEDA
ADBFEDA
ABFEDCA
AFFEDBA
AFEDCDA
AFEDBDA
AFDBEDA
ADBFEDA
ABFEDCA
AFFEDBA
AFEDCDA
.AEFEA
.xyyyx
.AEFDA
.AEEDA
..AEA
...A
"""), (17, 37, """
....oooqnnnmoo..
...oqqnnmmmmno..
..oqnnnnnnnnnmo.
..oqnnqmnqmnqmo.
..oqnnnnnnnnnnmo
..oqnqmnqmnqmnmo
..oqnnnnnnnnnnmo
..oqnqmnqmnqmmo.
..oqnnnnnnnnnmo.
..oqmqmqmqmqmmo.
..oqmqmqmqmqmqmo
..olllllllllllo.
..oHHMMMMMMMMHo.
..oHHHMNMMMMMHo.
..oHHHoNNMMMHo..
..oGHHoNNMMHo...
..oGHHoNNMMHo...
..oGHHoNNMMHo...
.oWXXXoZZZYYXo..
.oWWWWoXXXXXXo..
..oWXXooZYYXo...
..oWXXooZYYXo...
..oWXXooZZYYXo..
..oWXXXoZZYYYXo.
..ooooooooooooo.
"""), (18, 38, """
..cfec
...cfec
....cedc
.....cfec
......cedc
.......cfec
........cedc
.........cfec
..........cec
"""), 'E_EASY', 'HEAD', 'AGE', (9, 23, """
.ADEDDCCCBBCCDDDCCBBBBB
.ADEDDCCBBCCDDDCCBBBB
.AEEEDDDCCDDEEEDDCB
.AEEEDDCCDDEEEDDCB
.AEEDDDCCDDEEDDCCB
.AEEDDCCDDEEDDDCB
..AEDDCCDDEEDDDCB
..AEDDDCCDEEDDDCB
...AEEDDCCDDDDDCB
....AEEDDCCDDDDCB
.....AAEDDCCDDDCB
.......AAACDEEDCB
...........AFEDCDA
............AFEDBDA
.............AFDBEDA
..............ADBFEDA
..............ABFEDCA
...............AFFEDBA
...............AFEDCDA
...............AFEDBDA
...............AFDBEDA
...............ADBFEDA
...............ABFEDCA
...............AFFEDBA
................AEFEA
................xyyyx
................AEFDA
................AEEDA
.................AEA
..................A
"""), (7, 10, """
.........rrrrrrrrrrrrr
.......rruuuutttttttssrr
......ruuuuttttttttttsssr
.....ruuuutttttttttttssssr
.....ruuuttttttttttttssssr
.....ruutttttttttttttssssr
.....ruuttttttttttttsssssr
.....reeeeddeeeeeddeeeddcr
..rrrrsssssssssssssssssssrrr
.ruuuuuttttttttttttttttttssssrr
ruuuutttttttttttttttttttttsssssrr
rssttttttttttttttttttttttssssssssr
.rrrsssssssssssssssssssssssssssrrr
....rrrrrrrrrrrrrrrrrrrrrrrrrrr
""")]}

# ---- VERA, 16, a schoolgirl who prints the Wickham paper: a black bob she cuts herself, a pencil behind her ear, a green pinafore to the calf over a cream
# jersey, a printer's half-apron with ink on it, black stockings, laced boots, her red scarf (docs/PEOPLE_LOOKS.md). Shorter than the rest: women.walk 'low', 'cut'
WOMEN['vera'] = {'face': 'soft', 'pal': dict(SKIN['fair'], **{'0': '#c98a70', '1': '#7e3f2e', '2': '#bd7a58', '3': '#e4ab80', '4': '#f7cfa4', 'b': '#dc9474', 'p': '#c07a62', 'L': '#a85a4e',
    'A': '#0f0d16', 'B': '#1a1726', 'C': '#262236', 'D': '#3d3858', 'E': '#5f5a84', 'F': '#9a96c0', 'w': '#e6e6ea', 'g': '#ffffff', 'i': '#2c1a14', 'j': '#7c4e2c',
    'l': '#8f7a5e', 'm': '#c4b08c', 'n': '#ece0c4', 'q': '#fffaea', 'Q': '#8f7a5e', 'R': '#c4b08c', 'T': '#d8caa8', 'U': '#f6ecd4',
    'r': '#0f2a20', 's': '#1a4433', 't': '#28614a', 'u': '#4c9070', 'x': '#4e4d58', 'y': '#777683', 'v': '#a3a2ac', 'k': '#26242e',
    'G': '#17151d', 'H': '#24222c', 'M': '#35323f', 'N': '#524e60', 'W': '#1e120c', 'X': '#3c2518', 'Y': '#613d26', 'Z': '#90623e',
    '5': '#5a1018', '6': '#9a1f28', '7': '#cc3a3a', '8': '#ee7262', 'K': '#f4c64c', 'J': '#b8842a', 'f': '#f0a0a0', 'e': '#ead2a4'}),
 'S': [(16, 41, """
.ooooo33221ooooo.
.oqnutnnnnntsnmo.
.oqnutnnnnntsnmo.
.oqnutuuttttsnmo.
.oqnutttttttsnmo.
..oqutttttttsmo..
..ooutttttttsoo..
..ovvyyyyyyyxxo..
.ouvvyyyyyyyyxso.
.ouvyykyyyyyyxso.
.outvyyyyyykkxso.
.outvyyyyyyyyxso.
outtvxxxxxxxxxtso
outtttsttttsttsso
outtstttttttsttso
orrrrrrrrrrrrrrro
...oNMHo.oNMHo...
...oZYXo.oZYXo...
..oZYYXo.oZYYXo..
.oZZYYXo.oZZYYXo.
.ooooooo.ooooooo.
"""), (13, 42, """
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
"""), (29, 42, """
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
"""), (17, 34, """
CBBBBBBBBBBBBBC
CBBBBBBBBBBBBBC
CBBBBBBBBBBBBBC
CBBBBBBBBBBBBBC
CBBBBBBBBBBBBBC
.BBBBBBBBBBBBB.
"""), ('HEAD', 0, 4), (18, 39, """
.587.....765.
5887788877665
5778877766665
.55577665555.
....5876.....
....5876.....
....58765....
....58765....
....57666....
....5.5.5....
"""), (10, 19, """
..........AAAAAAAAA..........
.......AAAEEFFEEDDAAA........
.....AAEEFFFFEEDDDCDDAA......
....AEEFFFFEEEDDDCDDDDCA.....
...AEFFFFEEEDDDDCDDDDDDCA....
..AEFFEEEEDDDDCDDDCDDDDDCA...
..AEFEEDDDCDDDCDDDCCDDEEDCA..
.AEEEEDDDCCDDCCDDDCCDDDEEDCA.
.AEEEDDDDCCDDCCDDCCDDCDDEDCA.
.AEEDDDDCCDDDCDDDCCDDCCDDDCA.
.AEEDDDBCBDDCCDDCCDDCCCDDDCA.
.AEEDDCB..BBCBCCBBCCBBCDDDCA.
.AEEDDCB......B..B..B.BCDDCA.
.AEEDDCB..............BCDDCA.
.AEEDDCB..............BCDDCA.
.AEEDDCB..............BCDDCA.
.AEEDDCB..............BCDDCA.
.AEEDDCB..............BCDDCA.
.AEEDDCCB............BCDDDCA.
.AEDDDDCA............ACDDDCA.
..ACDDCCA............ACDDDCA.
...AAAAA..............ACDDCA.
.......................AAAA..
"""), (32, 31, """
..KKKf
.JJJ
""")],
 'E': [(17, 41, """
...oooooooooo...
..oqnnnnutnmo...
..oqnnnnutnmo...
..oqnnnuuttso...
..oqnnuttttso...
..oqnutttttso...
..oouttttttso...
..ouuvyyyyyxo...
..outtvyyyyyxo..
..outttvyykyxo..
.outtttsvyyyyxo.
.outttttsvyyyxo.
.outttttsvxxxxo.
.outtttttsttttso
outttttsttttttso
orrrrrrrrrrrrrro
....oHGooNMHo...
....oXWooZYXo...
....oXWo.oZYYXo.
....oXXWooZYYYXo
....oooooooooooo
"""), (18, 42, """
.oqqn
oqnnml
oqnnml
oqnnml
.oqnml
.oqnml
.oqnml
..oUTRl
..o433o
..o433o
...o32o
....oo
"""), ('HEAD', 0, 4), (20, 39, """
..58.....5.
.5887777665
58877766665
.555587655.
....5876...
....58765..
.....5876..
.....57665.
.....5.5.5.
"""), (9, 19, """
..........AAAAAAAAA........
.......AAAEFFFEEDDDAA......
.....AAEEFFFEEDDDDDDDA.....
....AEEFFFEEEDDDDCDDDDA....
...AEEFFFEEDDDDDCDDDCDCA...
..AEEFFFEEDDDDDCCDDCCDDA...
..AEFFFEEDDDDDDCDDDCDDCDA..
.AEEFFEEDDDDDDCCDDCCDDCDA..
.AEFFEEDDDCDDDCDDDCDDCCDA..
.AEFEEDDDCCDDDCDDCCDDCCDA..
.AEEEEDDDCDDDCCDDCCBCCBBA..
.AEEEDDDCCDDDCCBBBB..B.....
.AEEEDDDCDDDDCCB...........
.AEEDDDCCDDDDCCB...........
.AEEDDDCDDDDDCCB...........
.AEEDDCCDDDDCCB............
.AEDDDCCDDDDCCB............
.AEDDDCDDDDDCCB............
.AEDDCCDDDDDCCB............
.AEDDCDDDDDCCB.............
.ACDDCDDDDCCA..............
..ACCDCDDCAA...............
...AAAAAAA.................
"""), (16, 29, """
f
KK
.JKe
""")]}

# ---- ADA, 82, blind: was a laundress. The smallest grown-up, very upright, white hair cropped like a boy's, a mustard cardigan pushed up over a gray blouse,
# a long brown skirt, a white apron with pegs along its band, a folded cloth over her forearm; her eyes are open and milky (docs/PEOPLE_LOOKS.md)
WOMEN['ada'] = {'face': 'firm', 'age': 'old', 'pal': dict(SKIN['fair'], **{'0': '#c48a72', '1': '#7a4634', '2': '#b97f62', '3': '#dfae8a', '4': '#f5d4b2', 'b': '#dc9c80', 'p': '#c08070', 'L': '#a8625a',
    'A': '#74728a', 'B': '#a5a3b6', 'C': '#c4c3d2', 'D': '#dcdbe6', 'E': '#f0eff6', 'F': '#ffffff', 'w': '#eef0f2', 'g': '#ffffff', 'i': '#86a6bc', 'j': '#b2ccd8',
    'l': '#6a4610', 'm': '#a5731e', 'n': '#d79f34', 'q': '#f6d070', 'Q': '#363642', 'R': '#575765', 'T': '#7f7f8d', 'U': '#b2b2be',
    'r': '#2a1810', 's': '#492d1e', 't': '#6b452f', 'u': '#976b4b', 'x': '#9b98a8', 'y': '#d0cdd8', 'v': '#f8f6fa', 'K': '#c49254', 'k': '#5a3a10', '5': '#7ea4c6',
    'G': '#2e2c34', 'H': '#46444e', 'M': '#62606c', 'N': '#85838f', 'W': '#22130b', 'X': '#40271a', 'Y': '#664430', 'Z': '#966a4c'}),
 'S': [(16, 42, """
.oooooTU3TRooooo.
.oqnnnTUUTRnnnmo.
.oqnnnnTTRnnnnmo.
.oqnnnnnknnnnnmo.
.oqnnnnnnnnnnnmo.
..oqnnnnknnnnmo..
..olllllllllllo..
..ovKvvvKvvvKxo..
.ouvKvvvKvvvKxso.
.outvvvvvvvvyxso.
.outvvvvvvvvyxso.
.outvvvvyvvvyxso.
outtvvvvyvvvyxtso
outtvvvvyvvvyxtso
outtyyyyyyyyyxtso
outttsttttsttstso
orrrrrrrrrrrrrrro
...oZYXo.oZYXo...
..oZYYXo.oZYYXo..
..oooooo.oooooo..
"""), (13, 43, """
..oqqq
.oqqnn
.oqnnm
.oqnmo
.oTTo
.oTRo
.oTRo
.oURo
.o43o
.o433o
.o332o
..ooo
"""), (23, 43, """
......nmo
......nnmo
......onnmo
......onnmo
......oonnmo
.oooooTmnnmo
o43UUTTRmmmo
o332TTRRmmo
.oooooooooo
"""), (26, 48, """
ovvvyo
ovvvyo
ovvyyo
o5555o
ovvvyo
o5555o
oxxxxo
.oooo.
"""), ('HEAD', 0, 5), ('AGE', 0, 5), (12, 20, """
........AAAAAAAA
.....AAAEFFEEEDDAAA
...AAEFFFEEEDDEEDDDAA
..AEFFFEEDDEEEDDDDDDCA
..AEFFEEDDEEEDDDEEDDCA
.AEFFEEDDDEEDDDEEEDDDCA
.AEFEEDDEDDEDDDEEDDDDCA
.AEEDEEED.DD.DD.DDDEDCA
AEEDDEED...D..D..DDEDDCA
AEEDDED...........DDDDCA
.AEEDC............CDEDCA
AEEEDC............CDEDCA
AEEDC..............CDDCA
AAEDC..............CDCAA
AEEEC..............CEDCA
AEDDC..............CDDCA
.ACDA..............ADCA
..AA................AA
""")],
 'E': [(17, 42, """
...oooooTUTo....
.oqqnnnnnTTRo...
.oqnnnnnnnTno...
.oqnnnnnnnnmo...
..oqnnnnnnnmo...
..oqnnnnnnnmo...
..olllllllllo...
..ottuvKvvKvxo..
..otttvvKvvKxo..
.outttsvvvvvyxo.
.outtttsvvvvyxo.
.outtttsvvvvyxo.
.outttttsvvvyxo.
outtttttsvvvvyxo
outttttttsyyyyxo
outttttttsttttso
orrrrrrrrrrrrrro
...oXXo.oZYYXo..
..oXXXo.oZYYYXo.
..ooooo.ooooooo.
"""), (28, 48, """
oooooo.
TTTU43o
QRRT32o
ovvvoo.
ovvyo..
o555o..
ovyxo..
o555o..
.ooo...
"""), (18, 43, """
.oqqn
oqnnml
oqnnml
oqnnml
.oTTRl
.oTTRl
.oTTRl
..oURRl
..o433o
..o433o
...o32o
....oo
"""), ('HEAD', 1, 5), ('AGE', 1, 5), (13, 20, """
......AAAAAAAAAA
....AAEFFFEEDDDDAA
...AEFFFEEDDEEDDDDDA
..AEFFFEEDDEEEDDDDDDA
.AEFFFEEDDEEEDDDEEDDA
.AEFFEEDDDEEDDDEEDDDDA
AEEFEEDDDDDDDDDEDDDD
AEEEDDDDEEEDDDDD.D
.AEDDDEEEEDDDDDC
AEEDDEEEDDDDEDDC
AEEDDEEDDDDEEDC
.AEDDDDDEEDEEDC
AEEDEDDEEEDDDDC
AEDDEEDDEEDDDDC
.AEDDEEDDDDEDDC
..AEDDDDEDDDCC
..ACDDCDDCDCCA
...ACCAACCCA
....AA..AAA
"""), (24, 34, """
.3
43
32
""")]}

# ---- RUTH, 9, a child: small and straight-backed, brown hair to her shoulders with a blue ribbon in it, a buttoned navy coat with a white collar, a red wool
# dress to the calf, wool tights, gray knee socks (one is down), brown shoes (docs/PEOPLE_LOOKS.md)
WOMEN['ruth'] = {'face': 'soft', 'pal': dict(SKIN['fair'], **{'0': '#e09a88', '2': '#dd957e', '3': '#fbd0b4', '4': '#ffe8d2', 'b': '#f4aa98', 'p': '#d98478', 'L': '#c4685e',
    'A': '#24130e', 'B': '#3a2018', 'C': '#523022', 'D': '#70452e', 'E': '#966240', 'F': '#c08c5e', 'w': '#ece8e4', 'g': '#ffffff', 'i': '#3c2010', 'j': '#8a5a30',
    'l': '#141b36', 'm': '#202c54', 'n': '#314478', 'q': '#5a72ac', 'Q': '#8a8ca0', 'R': '#b9bac8', 'T': '#e2e2ea', 'U': '#ffffff', 'K': '#e6c468', 'k': '#141b36',
    'r': '#4a0f18', 's': '#7e1c26', 't': '#b23238', 'u': '#dc6458', 'G': '#3e3f4a', 'H': '#5a5c68', 'M': '#7c7e8a', 'N': '#a6a8b2', 'a': '#8a6a4c', 'c': '#b08c68', 'd': '#d0ae88',
    'W': '#22130b', 'X': '#46291a', 'Y': '#704630', 'Z': '#a06e4c', '5': '#1a3c78', '6': '#2c62ae', '7': '#4a8cd8', '8': '#96c6f4'}),
 'S': [(16, 45, """
..oooUUU3TTTooo..
..oqnUUTkTTRnmo..
..oqnnnnKnnnnmo..
..oqnnnnnnnnnmo..
..oqnnnnKnnnnmo..
..oqnnnnmnnnnmo..
.oqnnnnnKnnnnnmo.
.oqnnnnnmnnnnnmo.
.olllllllllllllo.
.outttsttttsttso.
outttsttttsttttso
orrrrrrrrrrrrrrro
...oNMHo.odcao...
...oNMHo.oNNMHo..
...oZYXo.oZYXo...
..oZYYXo.oZYYXo..
..oooooo.oooooo..
"""), (14, 46, """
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
"""), (28, 46, """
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
"""), (17, 38, """
CBBBBBBBBBBBBBC
CBBBBBBBBBBBBBC
CBBBBBBBBBBBBBC
CBBBBBBBBBBBBBC
CBBBBBBBBBBBBBC
CBBBBBBBBBBBBBC
.BBBB.....BBBB.
"""), ('HEAD', 0, 8), (18, 21, """
.5555...5555.
5887755577665
5777766677665
.57765.56765.
..555...555..
"""), (10, 23, """
..........AAAAAAAAA..........
.......AAAEEFFEEDDAAA........
.....AAEEFFFFEEDDDDDDAA......
....AEEFFFFEEEDDDCDDDDCA.....
...AEFFFFEEEDDCDDDDDDDDCA....
...AEFFEEEDDDCBDDDDEEDDCA....
..AEFFEEDDDCCB.BCDDDEEDDCA...
..AEFEEDDDCB.....BCDDEEDCA...
..AEEEDDCCB........BCDDEDCA..
..AEEDDCB...........BCDDDCA..
.AEEEDDCB............BCDDDCA.
.AEEDDCB..............BCDDCA.
.AEEDDCB..............BCDDCA.
.AEEDDCB..............BCDDCA.
.AEEDDCB..............BCDDCA.
.AEEDDCB..............BCDDCA.
.AEEDDCB..............BCDDCA.
.AEEDDCB..............BCDDCA.
.AEEDDCCB............BCDDDCA.
.AEEDDDCCB..........BCCDDDCA.
.AEDDDDDCA..........ACDDDDCA.
.AEDDEDDCA..........ACDDDDCA.
..ADDDDCCA..........ACCDDCA..
...AAAAAA............AAAAA...
""")],
 'E': [(17, 45, """
...ooooUUUTo....
...oqnnUUTTRo...
..oqnnnnnnnKo...
..oqnnnnnnnno...
..oqnnnnnnnKo...
..oqnnnnnnnno...
..oqnnnnnnnnKo..
.oqnnnnnnnnnno..
.ollllllllllllo.
.outttsttttsttso
outttsttttstttso
orrrrrrrrrrrrrro
....oHGooNMHo...
....oHGo.oNMHo..
....oXWo.oZYXo..
....oXXWooZYYXo.
....ooooooooooo.
"""), (18, 46, """
.oqqn
oqnnml
oqnnml
.oqnml
.oqnml
..oUTRl
..o433o
..o433o
...o32o
....oo
"""), ('HEAD', 0, 8), (9, 23, """
..........AAAAAAAAA........
.......AAAEFFFEEDDDAA......
.....AAEEFFFEEDDDDDDDA.....
....AEEFFFEEEDDDDCDDDDA....
...AEEFFFEEDDDDDCDDDDDCA...
..AEEFFFEEDDDDDCCDDDDDDA...
..AEFFFEEDDDDDDCDDDDDDCA...
.AEEFFEEDDDDDDCCDDDDDCB....
.AEFFEEDDDCDDDCDDDDCB......
.AEFEEDDDCCDDDCDDCCB.......
.AEEEEDDDCDDDCCDCB.........
.AEEEDDDCCDDDCCCB..........
.AEEEDDDCDDDDCCB...........
.AEEDDDCCDDDDCCB...........
.AEEDDDCDDDDDCCB...........
.AEEDDCCDDDDCCB............
.AEDDDCCDDDDCCB............
.AEDDDCDDDDDCCB............
.AEDDCCDDDDDCCB............
.AEDDCDDDDDDCCB............
.AEDDCDDDDDDCB.............
.AEDDCDDDDDCCA.............
..ADDCCDDDCCA..............
...AAAAAAAAA...............
"""), (10, 21, """
..5555...
.5887755.
588777665
577766575
.5555765.
...5765..
..5765...
..555....
""")]}


# ---- the women on the train ----
# HESTER QUAY, 58, of the buffet car: round and soft, sandy waves with a straight fringe, a white cap, the mint-green overall, a cup on its saucer
WOMEN['hester'] = {'face': 'soft', 'age': 'fifty',
    'pal': {'1': '#a34a43', '2': '#dd8f78', '3': '#fbccb6', '4': '#ffe6d6', 'b': '#f59f94', 'p': '#d97870', 'L': '#c0485a', '0': '#cc7d6c', 'v': '#9c8c84', 'y': '#c9bab0', 'x': '#efe7df', 'A': '#5a2f22', 'B': '#7c4630',
    'C': '#a0623f', 'D': '#c48457', 'E': '#e2aa7c', 'F': '#f6d0a6', 'w': '#d2d6de', 'g': '#ffffff', 'i': '#4a4a22', 'j': '#8a8a48', 'l': '#2a5548', 'm': '#4c8a74',
    'n': '#7cbda2', 'q': '#b4e2cc', 'Q': '#9a98a8', 'R': '#c4c2ce', 'T': '#e4e2ea', 'U': '#ffffff', 'K': '#e2c884', 'r': '#8c8a9a', 's': '#b6b4c2', 't': '#dcdae4',
    'u': '#fbfafd', 'G': '#6a5a56', 'H': '#8a7872', 'M': '#ae9a92', 'N': '#cdbcb2', '6': '#3f6ea8', 'W': '#100e14', 'X': '#211e28', 'Y': '#393542', 'Z': '#625d6e'},
    'S': [(14, 40, """
...ooooo33221ooooo
..oqnnnUU3TTnnnnmmo
.oqnnuunUTTnnttnnmmo
.oqnnuunnKnnnttnnmmo
.oqnnuuuuuuuuttsnmmo
.oqnuuuuuuuuuuttsnmo
.oqnuuuuuuuuuuttsnmo
oqnnuuuuuuuuuuttsnnmo
osuuuttttttttttttssso
oqnnuuuuuuuuuuttsnnmo
oqnnuuuuuuuuuuttsnnmo
oqnnuuuuutuuuuttsnnmo
oqnnuuuuutuuuuttsnnmo
oqnnuuuuutuuuuttsnnmo
oqnnnttttttttttsnnnmo
oqnnnnnmnnnnmnnnnmmmo
olllllllllllllllllllo
.....oNMHo..oNMHo
.....oNMHo..oNMHo
.....oZYXo..oZYXo
....oZYYXo..oZYYXo
....oooooo..oooooo
"""), (11, 41, """
..oqqq
.oqqnn
.oqnnm
.oqnmo
.oqnmo
.oqmo
.oqmo
.oUTo
.oUTo
.o43o
.o433o
.o332o
..ooo
"""), (25, 41, """
......nmo
......nnmo
......onnmo
......onnmo
......onnmo
......oonnmo
.oooooqnnnmo
o43UUnnnnmmo
o332TTnmmmo
.ooooooooo
"""), (20, 43, """
.oooooo..
oggggwwo.
oggggwwoo
o666666owo
oggggwwoo
.ogggwo..
oggggggwo
.ooooooo.
"""), ('HEAD', 0, 3), ('AGE', 0, 3), (11, 18, """
.........AAAAAAAAA.........
......AAAEFFFEEDDDAAA......
....AAEFxFFEEEDDDDDDCAA....
...AEEFxFEEEDDDDDyDDDCCA...
..AEEFxEEEDDDCyDDDyDDDCCA..
.AEEFxEEDDDDCDyDDDDCyDDCCA.
.AEFFxEDDDDCDDyDDDDCyDDCCA.
AEFFxEDDDCDDEyDCDDEDyCDDCCA
AEFExDDEDCDEEyCDEEDDCyDDCCA
AEFEDDvEECDEEyCDEEDCCyDDDCA
AEEDDvBCCBCDDCBCDDCBCBCDDCA
AEEDvB...............BCyDCA
AEFxDB...............BDxDCA
AFFxCB...............BDxDCA
AEEyCB...............BCDyCA
.ADDCB...............BCDCA.
.AEDCB...............BCDDA.
AExEDB...............BDEyCA
AExDCB...............BCyDCA
ACDyCA...............ACDDCA
.ACCA.................ACCA.
..AA...................AA..
"""), (17, 15, """
...ooooooooo...
..oggggggwwwo..
.oggggggggwwwo.
.ogwgwgwgwgwwo.
oggggggggggwwwo
.ooooooooooooo.
""")],
    'E': [(16, 40, """
...ooooooooo
..oqqnnnnUTno
.oqnnnnnnuutnmo
.oqnnnnnnuuuttso
.oqnnnnnuuuuuttso
.oqnnnnnuuuuuttso
.oqnnnnnuuuuuttso
.oqnnnnnuuuuutso
.osssssttttttsso
.oqnnnnnuuuuuttso
oqnnnnnnuuuuuttso
oqnnnnnnuuuuuttso
oqnnnnnnuuuuuttso
oqnnnnnnuuuuuttso
oqnnnnnnttttttsmo
oqnnnmnnnnmnnnmo
ollllllllllllllo
....oHGo.oNMHo
....oHGo.oNMHo
....oXWo.oZYXo
....oXXWooZYYXo
....ooooooooooo
"""), (29, 47, """
.ooooo...
qnmUU43o.
mmlTT32o.
ooooooo..
"""), (32, 42, """
oooooo...
ogggwwoo.
o66666owo
ogggwwoo.
.oggwo...
oggggwo..
"""), (17, 41, """
.oqqn
oqnnml
oqnnml
oqnnml
oqnnml
.oqnml
.oqnml
..oUTRl
..oUTRl
..o433o
..o433o
...o32o
....oo
"""), ('HEAD', 0, 3), ('AGE', 0, 3), (10, 18, """
.........AAAAAAAAA.......
......AAAEFFEEDDDDDAA....
....AAEFFFEEDyDDDDDDDA...
...AEEFFFEEDyDDDDDDDDDA..
..AEEFFFEEDyDCDDDDDDDDDA.
..AEFFFEEDyDCDDDDDCDDDDA.
.AEEFFEEDyDCDDDDDCDyDDDCA
.AEFFEEDyDCCDDxDDCDyEDDCA
.AEFFEEyDCDDExDCDExDCDDCA
.AEFEEDyDCDExDCDExDCDECB.
.AEEEDyDCCDExDCCBCCBCB...
.AEEDDyCCDxxDCB..........
.AExEDDCDExxDCB..........
.AFxEEDCDEExDCB..........
.AExDDCCDEyDDCB..........
..ADDDCCDDyDCCB..........
..AEDDCDDxDDCB...........
.AExEDCDExDDCB...........
.AEExDCDEDDDCB...........
.ACDDCCCDDDCCA...........
..ACCAAACCCA.............
...AA...AAA..............
"""), (13, 15, """
...ooooooooo...
..oggggggwwwo..
.oggggggggwwwo.
.ogwgwgwgwgwwo.
oggggggggggwwwo
.ooooooooooooo.
""")]}
# ODILE RAND, 66, a widow taking her husband home: white hair under a flat gray hat, the dove-gray coat, a lavender scarf, gray gloves, the urn in both hands
WOMEN['rand'] = {'age': 'old',
    'pal': {'1': '#a34a43', '2': '#d9978a', '3': '#fad8c8', '4': '#fff0e6', 'b': '#f0b0a8', 'p': '#c87a80', 'L': '#ac4c62', '0': '#e3a49c', 'A': '#747290', 'B': '#a3a1ba',
    'C': '#c3c2d6', 'D': '#dddcea', 'E': '#f1f0f8', 'F': '#ffffff', 'w': '#d4d6e0', 'g': '#ffffff', 'i': '#2c5488', 'j': '#7aa6d4', 'l': '#43465a', 'm': '#6e7288',
    'n': '#9a9eb4', 'q': '#cbcfde', 'Q': '#3e4052', 'R': '#5c5f74', 'T': '#7f8298', 'U': '#a8abc0', 'K': '#e8e6ee', '5': '#54407a', '6': '#7a62a6', '7': '#a48cce',
    '8': '#d2c0ee', 'c': '#5a341a', 'd': '#8e5a2a', 'e': '#c68a42', 'f': '#f2cc82', 'G': '#2e2c38', 'H': '#454352', 'M': '#605e70', 'N': '#85839a', 'W': '#17151d',
    'X': '#2a2733', 'Y': '#454152', 'Z': '#716c82'},
    'S': [(16, 37, """
oooooo33221oooooo
oqqnnnnnnnnnnnmmo
oqnnnnnnnnnnnnnmo
.oqnnnnnmnnnnnmo.
.oqnnnnnmnnnnnmo.
.oqnnnnnmnnnnnmo.
..oqnnnnmnnnnmo..
..oqnnnnmnnnnmo..
..oqnnnnKnnnnmo..
..oqnnnnmnnnnmo..
..oqnnnnKnnnnmo..
..oqnnnnmnnnnmo..
.oqnnnnnKnnnnnmo.
.oqnnnnnmnnnnnmo.
.oqnnnmnmnnmnnmo.
.oqnnnmnmnnmnnmo.
oqnnnnmnmnnmnnnmo
oqnnnnmnmnnmnnnmo
oqnnnnmnmnnmnnnmo
oqnnnmnnmnnnmnnmo
olllllllllllllllo
...oZYXo.oZYXo...
...oZYXo.oZYXo...
..oZYYXo.oZYYXo..
..oooooo.oooooo..
"""), (18, 41, """
...ogggwwo...
...ogwggwo...
...occcdco...
.oooeedccooo.
odoefeddccodo
oeoeffeddcoco
.oeefeedddcco
..oeeedddco..
...oeeddco...
....oedco....
...oeeddco...
...ooooooo...
"""), (12, 38, """
....oqq
...oqnn
..oqnnm
..oqnmo
..oqnmo
.oqnmo
.oqnmo
.oqnnmoo
.oqnnnlUTo
.ommnnnlTTo
..ooomnlTRo
.....oooooo
"""), (26, 38, """
....nmo
....nnmo
....onnmo
....onnmo
....onnmo
.....onnmo
.....onnmo
...oonnnmo
.oTUlnnnmo
oTTTlnnmmo
oRTTlnooo
oooooo
"""), 'HEAD', 'AGE', (18, 36, """
.587.....765.
5887788877665
.57788776665.
..5578g655...
....5765.....
....5.5......
"""), (11, 15, """
........AAEFFEEDDDAA.......
.....AAEFFFEEEDDDDDAA......
....AEFFFEEDDEEDDDDDDCA....
...AEFFEEDDEEFEDDDEEDDCA...
..AEFFEDDEEFEDDCDDDEEDDCA..
..AEFEEDEEFEDDC.CDDDEEDCA..
..AEEDDEEEDDC.....CDDEDCA..
..AEEDDEEDDC.......CDDDCA..
..AEDDEEDDC.........CDDCA..
...AEDDDDC..........CDCA...
...AEDDDC............CCA...
....AEDDC............CA....
....ADDC..............A....
.....AC....................
"""), (11, 10, """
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
...CoooooooooooooooooooB
...DDCCDDDCC.22222.CCDC
.
"""), (28, 13, """
.587
58g76
57876
.565
""")],
    'E': [(17, 37, """
..oooooooooo....
..oqqnnnnnnmo...
..oqnnnnnnnnmo..
..oqnnnnnnnnmo..
..oqnnnnnnnnmo..
..oqnnnnnnnnmo..
..oqnnnnnnnmo...
..oqnnnnnnnmo...
..oqnnnnnnnmo...
..oqnnnnnnnKo...
..oqnnnnnnnmo...
..oqnnnnnnnKo...
.oqnnnnnnnnnmo..
.oqnnnmnnnnnKo..
.oqnnnmnnnnnnmo.
.oqnnnmnnnnnnmo.
.oqnnnmnnnnnnmo.
oqnnnmnnnnmnnnmo
oqnnnmnnnnmnnnmo
oqnnnmnnnnmnnnmo
ollllllllllllllo
....oXWo.oZYXo..
....oXWo.oZYXo..
....oXXWooZYYXo.
....ooooooooooo.
"""), (28, 38, """
..ogggwwo..
..ogwggwo..
..oocccoo..
..oefedco..
.oefeeddco.
oeffeeddcco
oeefeedddco
.oeeedddco.
..oeeddco..
...oedco...
..oeedcco..
..ooooooo..
"""), (18, 38, """
.oqqn
oqnnml
oqnnml
oqnnml
oqnnml
oqnnml
oqnnml
oqnnmllllllooo
.oqnnnnnnnlUTTo
..omnnnnnmlTTRRo
....ooooooooooo
"""), 'HEAD', 'AGE', (21, 36, """
.587..765
588778766
.57788665
..5578g65
...57765.
...5.5.5.
"""), (12, 15, """
.....AAAEFFEEDDDAAA.....
....AEEFFFEEDDDDDDDCA...
...AEFFFEEDDEEDDDDDDCA..
..AEFFFEEDEEFEDDDDDDDCA.
..AEFFEEDEEFEDDCDDDDDCA.
.AEEFEEDEEFEDDCDDDDDC...
.AEEFEDDEEEDDCDDDDC.....
.AEEEEDDEEDDCDDDDC......
.AEEEDDEEDDCCDDDC.......
.AEEEDDEEDDCDDDC........
.ADEEDDEEDDCDDC.........
.ADEDDDEDDCCDC..........
..ADDDDEDDCCC...........
..ACDDDDDDCC............
...ACDDDDCCC............
....ACDDDCC.............
.....ACCCCA.............
......AAAA..............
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
....ooooooooooooooooooo
....DDEDCCDDDCC.CCCC.22
.
""")]}
# JEAN TOLLEY, 24, the cook's girl: dark curls in a blue spotted scarf, a sky-blue dress with its sleeves rolled, a big apron, a wooden spoon
WOMEN['jean'] = {'face': 'soft', 'age': 'smile',
    'pal': {'1': '#83452e', '2': '#c58258', '3': '#ecb988', '4': '#ffddb2', 'b': '#e89672', 'p': '#c86a5a', 'L': '#b0443e', '0': '#cf8468', 'A': '#22130d', 'B': '#38221a',
    'C': '#543426', 'D': '#744a34', 'E': '#9a6a4a', 'F': '#c08c68', 'w': '#ece8e2', 'g': '#ffffff', 'i': '#3a2010', 'j': '#8c5a2c', 'Q': '#22486c', 'R': '#3a74a4',
    'T': '#62a4d2', 'U': '#a2d4f0', 'l': '#22486c', 'm': '#3a74a4', 'n': '#62a4d2', 'q': '#a2d4f0', 'x': '#a8a094', 'y': '#d6d0c4', 'v': '#f8f4ea', 'r': '#14245a',
    's': '#1f3a88', 't': '#3258b4', 'u': '#6288dc', 'G': '#7a5848', 'H': '#a07a64', 'M': '#c49c80', 'N': '#e0bea0', 'c': '#8a5a2c', 'd': '#b88248', 'e': '#dcae70',
    'W': '#1c1410', 'X': '#36261c', 'Y': '#563c2c', 'Z': '#806048'},
    'S': [(16, 37, """
oooooo33221oooooo
oUUTUU43322TTRRRo
oUTTvUU332TTxTTRo
.oUTvUUUTTTTxTRo.
.oUTvvvvvvvyxTRo.
.oUTvvvvvvvyxTRo.
..oUvvvvvvvyxRo..
..oUvvvvvvvyxRo..
...ovvvvvvvyxo...
..oyyyyyyyyyyxo..
.oUvvvvvvvvvyxRo.
.oUvvvvvvvvvyxRo.
oUTvvvvyvvvvyxTRo
oUTvvvvyvvvvyxTRo
oUTvvvvyvvvvyxTRo
oUTTyyyyyyyyyTTRo
oUTTTTRTTTTRTTTRo
oQQQQQQQQQQQQQQQo
...oNMHo.oNMHo...
...oNMHo.oNMHo...
...oNMHo.oNMHo...
...oNMHo.oNMHo...
...oZYXo.oZYXo...
..oZYYXo.oZYYXo..
..oooooo.oooooo..
"""), (13, 50, """
.cd.
.cd.
oedo
oeeo
.oo.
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
"""), (27, 38, """
...TRo
...TTTRo
...oTTTRo
....oTTTRo
.....oTTRRo
......oTTRRo
......oTRRRo
....ooo3QQQo
..oo4333332o
.23343332oo
.o332oooo
..ooo
"""), 'HEAD', (11, 22, """
.AEFDAEDAAEFDAAEDAAEFDEDA.
AEFEDCDCAEDCADCABEDCDEDDCA
AEEDCB.A...A....A..BCDDDCA
ACDDCB..............BCDDCA
.AEDCB..............BCDCA.
AEFEDB..............BDEEDA
AEEDCB..............BCDDCA
ACDDCB..............BCDDCA
.AEDCB..............BCEDA.
AEFEDB..............BDEEDA
AEEDDCB............BCDDDCA
ACDDCBA............ABCDDCA
.ACCCA..............ACCCA.
..AAA................AAA..
"""), (12, 11, """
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
.rssssssssssssssssssssr..
""")],
    'E': [(17, 37, """
..oooooo2211oo..
..oUUTTTUU32To..
..oUTTTTvUTTTRo.
..oUTTTTvTTTTRo.
..oUTTTTvvvvyxo.
..oUTTTTvvvvyxo.
...oUTTTvvvvxo..
...oUTTTvvvyxo..
...oUTTTvvvyo...
..oyyyyyyyyyxo..
.oUTTTTTvvvvyxo.
.oUTTTTTvvvvyxo.
.oUTTTTTvvvvvyxo
.oUTTTTTvvvvvyxo
.oUTTTTTvvvvvyxo
oUTTTRTTyyyyyTRo
oUTTTRTTTTRTTTRo
oQQQQQQQQQQQQQQo
....oHHGooNMHo..
....oHHGooNMHo..
....oHGo.oNMHo..
....oHGo.oNMHo..
...oWXXooZYYXo..
...oWXXXoZYYYXo.
...oooooooooooo.
"""), (20, 50, """
.cd.
.cd.
oedo
oeeo
.oo.
"""), (18, 38, """
.oUUT
oUTTRQ
oUTTRQ
oUTTRQ
oUTTRQ
oUTTRQ
.oTRRQ
.oQQQo
..o433o
..o433o
..o433o
..o433o
...o32o
....oo
"""), 'HEAD', (11, 22, """
.AEFDAEDAAEFDAAEDAAEFDA.
AEFEDCDCBEDCBBDCBEFDCBA.
AEEDCBEDBCDCBEDCACA.ACA.
ACDDCBDCBEDBEDCB........
.ADDCBEFDBCDCB..........
AEFEDCDDCBEFDB..........
AEEDCBBCBEEDCB..........
ACDDCBEDBCDDCB..........
.AEDCBEDCBCCB...........
AEFEDCDDCBEDCB..........
AEEDDCBCBEFDCB..........
ACDDCBADBCDDCA..........
.ACCCA.ACACCA...........
..AAA...A.AA............
"""), (11, 11, """
......rrr..rrr.........
.....ruutrruttsr.......
......rutrrutsr........
.......rrutssrr........
.....rrrrusrrrrrr......
...rruuugttttgtssrr....
..ruuutttttgtttttssr...
.ruugttttttttttgttssr..
ruuttttgttttttttttgssr.
rutttttttttgtttttttssr.
rugttttttttttttgtttssr.
.rrsssssssssssssssssr..
""")]}
# CONSTANCE THRALE, 29, telegraphist: auburn hair in a roll low on her neck, round wire glasses, a white blouse to the chin, a checked jacket, a long navy skirt, a notebook
WOMEN['thrale'] = {
    'pal': {'1': '#a34a43', '2': '#df9684', '3': '#fdd8c4', '4': '#fff0e2', 'b': '#f6b2a4', 'p': '#d4767a', 'L': '#bc4654', '0': '#eaa79c', 'A': '#34130e', 'B': '#541f16',
    'C': '#7a3022', 'D': '#a24a30', 'E': '#c86f48', 'F': '#eca074', 'w': '#e2ecea', 'g': '#ffffff', 'i': '#1f5238', 'j': '#58a478', 'l': '#1f1d26', 'm': '#45414f',
    'n': '#8f8b98', 'q': '#dedce4', 'Q': '#8e8c9e', 'R': '#bebcca', 'T': '#e2e0ea', 'U': '#ffffff', 'k': '#121016', 'K': '#c8a85c', 'r': '#111a34', 's': '#1c2a50',
    't': '#2c4074', 'u': '#5570a8', 'd': '#8a6a3a', 'e': '#c4503a', 'f': '#f0c04a', 'x': '#7a2430', 'y': '#c6c2cc', 'v': '#f4f2f6', 'I': '#8a6832', 'O': '#8a6832',
    'G': '#23212b', 'H': '#383542', 'M': '#524e60', 'N': '#767186', 'W': '#17100d', 'X': '#2e201a', 'Y': '#4c352a', 'Z': '#765646'},
    'S': [(16, 37, """
ooooooUUTTRoooooo
onmmnUUTTTRmnnmmo
onmmnUUTdTRmnnmmo
.onnqqUTdTRnqqno.
.onnqqUTdTRnqqno.
..omnnmTdTmmnno..
..omnnmTdTmmnno..
..onqqnTfTnnqqo..
..onqqnTfTnnqqo..
..omnnmmenmmnno..
..omnnmmknmmnno..
..olllllllllllo..
.outttttttttttsso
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
"""), 'SL_EASY', 'SR_IN', (20, 42, """
oooooo
oxvvyo
oxvvyo
oxvvyo
oxyyyo
"""), (16, 33, """
.AAAA.......AAAA.
AEEDDCCCCCCDDDDCA
AEDDDCCCCCCCDDCCA
.ADDCCCCCCCCCCCA.
..AAA.......AAA..
"""), 'HEAD', (21, 35, """
oUUTTRo
.UTTTR.
"""), (16, 27, """
.O.............O
.O.....OOO.....O
.O.....O.O.....O
..O...O...O...O.
...OOO.....OOO..
"""), (12, 15, """
........AAAAAAAAA........
.....AAAEEFFEEDDAAA......
....AEEFFFFEEDDDDDCA.....
...AEFFFFEEEDDCDDDDDCA...
..AEFFFEEEDDDCBDDDDDDCA..
..AEFFEEEDDDCB.BDDDDDCA..
..AEFEEEDDDCB...BCDDDDCA.
..AEEEEDDDCB.....BCDDDCA.
..AEEEDDDCB.......BCDDCA.
..AEEDDDCB.........BCDCA.
..AEDDDCB...........BCCA.
..AEDDCB.............BCA.
...ADCB...............BA.
...ACB................A..
""")],
    'E': [(17, 37, """
..oooooUUTTo....
..onnmmnnUTTo...
..onnmmnnUTTTo..
..oqqnnqqUTTTo..
..oqqnnqqUTTTo..
..onnmmnnUTTo...
..onnmmnnmTTo...
..oqqnnqqnTTo...
..oqqnnqqnnTo...
..onnmmnnmmno...
..onnmmnnmmno...
..ollllllllllo..
.outttttttttttso
.outttsttttttsso
.outttsttttttsso
.outttsttttttsso
outttsttttsttsso
outttsttttsttsso
outttsttttsttsso
outttsttttsttsso
orrrrrrrrrrrrrro
....oXWo.oZYXo..
....oXWo.oZYXo..
....oXXWooZYYXo.
....ooooooooooo.
"""), (29, 41, """
..oooooo
..oxvvyo
..oxvvyo
ooxvvyyo
qnUT4yyo
mlTR32oo
oooooo..
"""), 'E_EASY', 'HEAD', (23, 35, """
.oUUTTo
.oUTTRo
"""), 'SPECS', (12, 15, """
.....AAAAAAAAAAA........
...AAEEFFFEEDDDDAA......
..AEEFFFFEEEDDDDDDAA....
.AEEFFFFEEEDDDCDDDDCA...
.AEFFFFEEEDDDCDDDDDDCA..
AEEFFFEEEDDDCCDDDDDDCA..
AEFFFEEEDDDCCDDDDDCC....
AEFFEEEDDDDCDDDDDCB.....
AEFFEEEDDDCCDDDDCB......
AEEEEEDDDDCDDDDCB.......
AEEEEEDDDCCDDDCB........
AEEEEDDDDCDDDCB.........
.AEEEDDDCCDDCB..........
.AEEDDDDCDDCC...........
.AEEDDDCCDDCC...........
..ADDDDCDDCC............
.AAEEDDDCCCA............
.AEFEEDDDCCA............
.AEEEDDDCCCA............
.ADDDDCCCCA.............
..AAACCCAA..............
.....AAA................
""")]}
# WINIFRED, 50, who does the floors: always on her knees; mouse-gray hair under a white cloth, a washed-out lilac overall, a sacking apron
WOMEN['winifred'] = {'age': 'mid', 'pal': dict(SKIN['fair'], **{'0': '#c98d74', '1': '#8d4f38', '2': '#c98a68', '3': '#ecbf98', '4': '#fbdcb8', 'b': '#dd9a80', 'L': '#a8504a', 'p': '#c4736a',
    'A': '#3f3a3a', 'B': '#5a5352', 'C': '#777069', 'D': '#978f86', 'E': '#b8b0a4', 'F': '#d6cfc2', 'w': '#ffffff', 'g': '#c6cdd4', 'i': '#77838f', 'j': '#333c46',
    'l': '#4b3f5c', 'm': '#8475a0', 'n': '#ac9cc4', 'q': '#d4c8e4', 'Q': '#6d5f88', 'R': '#8475a0', 'T': '#ac9cc4', 'U': '#d4c8e4', 'r': '#7e7a8e', 's': '#b4b1c2', 't': '#dcdae6', 'u': '#fbfafd',
    'x': '#6f5b3e', 'y': '#a18860', 'v': '#c9b183', 'c': '#6a4326', 'd': '#a0703e', 'e': '#d0a062', 'f': '#f2ead6', 'G': '#4a4038', 'H': '#6a5c50', 'M': '#8c7b6a', 'N': '#ab9984',
    'W': '#23180f', 'X': '#47301c', 'Y': '#76532f', 'Z': '#a87c4c'}),
    'S': [(14, 45, """
...ooooo22222ooooo
...oqnnvv222vvnnmo
...oqnnvvvvvvvnnmo
...oqnnvvvvvvynnmo
....oqnvvvvvvynmo
....oqnvvvvvyynmo
....oxxxxxxxxxxxo
...oqnvvvvvvyyynmo
..oqnnvvvvvvyyynnmo
.oqnnvvvvvvvyyyxnnmo
.oqnnvvvvvvvyyyxxnmo
oqnnnvvvvvvvyyyxxnnmo
oqnnnvvvvyxvyyyxxnnmo
oqnnvvvvyyxyyyyxxnnmo
ommnvvvvyyxyyyyxxxmmo
olmmxxxxxxxxxxxxxmmlo
ooooooooooooooooooooo
"""), (12, 46, """
..oqqq
.oqqnn
.oqnnm
.oqnnm
.oqnnm
.oQQRo
.o433o
..o433oo
...o4332o
....o322o
.....ooo
"""), (28, 46, """
...nnmo
...nnnmo
...onnmo
...onnmo
...onnmo
...oQRRo
...o322o
.oo322o
o3332o
o322o
.ooo
"""), ('HEAD', 0, 8), (13, 24, """
.......rrrrrrrrr
.....rruuuutttttrr
....ruuuuuttttttssr
...ruuuuustttttsttsr
..ruuuuusuttttttsttsr
.ruuuuussuutttttssttsr
.ruuusstttttttttttsssr
.rsssrrrrrrrrrrrrrsssr
.AEDDCDEDCCBCCDEDCDDCA
.AEDCDDCCBB.BBCCDDCDCA
.AEDCB...........BCDCA
.ADCB.............BCDA
..ACB.............BCA
""")],
    'E': [(14, 45, """
.....oooooo
....oqqnnnmo
....oqnnnnvvo
....oqnnnnvvyo
....oqnnnnvvyo
....oqnnnnvvyo
....oxxxxxxxxo
....oqnnnvvvyyoooo
...oqnnnvvvvvyyyyyoo
..oqnnnnvvvvvvvyyyyxo
..oqnnnnnvvvvvvyyyyxxo
..oqnnnnnnvvvvvyyyyxxo
..omnnnnnnnvvvyyyyxxxo
.oommmmmmmmmxxxxxxxxo
oZYoNMMMMMMMHHHHHHHo
oYYXoooooooooooooooo
oooo
"""), (19, 46, """
.oqqo
oqqnno
oqnnnmo
oqnnnmo
oqnnmo
oQQRRo
.o433o
.o4433oo
..o44332o
...oo322o
.....ooo
"""), ('HEAD', 0, 8), (11, 24, """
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
""")]}

# ---- the women who come home (ch. 12) ----
# SILENCE HALE, 27, of the founders' time: thin and upright, fair hair in a net, a gray dress with a high collar and a cameo, buttoned boots
WOMEN['silence'] = {'face': 'firm',
    'pal': {'0': '#eaa79c', '1': '#8f4c40', '2': '#df9684', '3': '#fbcfb6', '4': '#ffe9d6', 'b': '#f0a898', 'L': '#b8484a', 'p': '#d0706a', 'A': '#5a4122', 'B': '#84673a',
    'C': '#ab8c56', 'D': '#cdaf7a', 'E': '#e8d09e', 'F': '#fbedc8', 'w': '#ffffff', 'g': '#a8c4d6', 'i': '#5c7d96', 'j': '#26384a', 'l': '#2f323b', 'm': '#565b68',
    'n': '#7d8290', 'q': '#b0b5c1', 'Q': '#8f8c9e', 'R': '#bdbac8', 'T': '#dedce6', 'U': '#ffffff', 'r': '#7e7a8e', 's': '#b4b1c2', 't': '#dcdae6', 'u': '#fbfafd',
    'e': '#a8604a', 'f': '#f2d8c4', 'K': '#c9ccd8', 'G': '#3e3834', 'H': '#5c544e', 'M': '#7d736a', 'N': '#9f948a', 'W': '#0f0e13', 'X': '#201f27', 'Y': '#38363f',
    'Z': '#625f6b'},
    'S': [(16, 37, """
oooooo33221oooooo
oqqnnnnnnnnnnnmmo
oqnnnnnnnnnnnnnmo
.oqnnnnnmnnnnnmo
.oqnnnnnmnnnnnmo
.oqnnnnnmnnnnnmo
..oqnnnnmnnnnmo
..oqnnnnmnnnnmo
..oqnnnnKnnnnmo
..oqnnnnmnnnnmo
..oqnnnnKnnnnmo
..oqnnnnmnnnnmo
.oqnnnnnKnnnnnmo
.oqnnnnnmnnnnnmo
.oqnnnmnmnnmnnmo
.oqnnnmnmnnmnnmo
oqnnnnmnmnnmnnnmo
oqnnnnmnmnnmnnnmo
oqnnnnmnmnnmnnnmo
oqnnnmnnmnnnmnnmo
olllllllllllllllo
...oZYXo.oZYXo
...oZYXo.oZYXo
..oZYYXo.oZYYXo
..oooooo.oooooo
"""), 'SL_EASY', 'SR_EASY', 'HEAD', (20, 37, """
.uuutts
ouufftso
.suefts
..rssr
"""), (12, 16, """
........AAAAAAAAA
.....AAAEFFEDEFEEAAA
....AEEFFFEEDEEFFEDDA
...AEFFFFEEDCDEEEFEDDA
..AEFFFFEEDDCDDEEEFEDDA
..AEFFFEEDDCBCDDEEEEDDA
.AEFFFEEDDCB.BCDDEEEDDCA
.AEFFEEDDCB...BCDDEEDDCA
.AEFEEDDCB.....BCDDEDDCA
AEEFEDDCB.......BCDDEDCA
AEEEDDCB.........BCDDDCA
AEEEDCB...........BCDDCA
AEEDCB.............BCDCA
AEDDCB.............BCDCA
.ADCB...............BCCA
..ACB...............BCA
..AAA...............AAA
""")],
    'E': [(17, 37, """
..oooooooooo
..oqqnnnnnnmo
..oqnnnnnnnnmo
..oqnnnnnnnnmo
..oqnnnnnnnnmo
..oqnnnnnnnnmo
..oqnnnnnnnmo
..oqnnnnnnnmo
..oqnnnnnnnmo
..oqnnnnnnnKo
..oqnnnnnnnmo
..oqnnnnnnnKo
.oqnnnnnnnnnmo
.oqnnnmnnnnnKo
.oqnnnmnnnnnnmo
.oqnnnmnnnnnnmo
.oqnnnmnnnnnnmo
oqnnnmnnnnmnnnmo
oqnnnmnnnnmnnnmo
oqnnnmnnnnmnnnmo
ollllllllllllllo
....oXWo.oZYXo
....oXWo.oZYXo
....oXXWooZYYXo
....ooooooooooo
"""), 'E_EASY', 'HEAD', (24, 37, """
ouuuto
ouuutto
.sufts
..rss
"""), (11, 16, """
.........AAAAAAAAA
......AAAEFFEEDDDAAA
....AAEFFFFEEDDDDDDDA
...AEFFFFEEEDDDDDDDDCA
..AEFFFFEEEDDDCDDDDDDCA
..AEFFFEEEDDDCDDDDDDDCA
.AEFFFEEEDDDCDDDEDDDDCA
.AEFFFEEDDDCDDDEEDDDCB
.AEFFEEDDDCCDDEEDDDCB
.AEFFEEDDDCDDEEDDDCB
.AEFEEDDDCCDDEEDDCB
.AEFEEDDDCDDEEDDCB
.AEEEDDDCCDDEDDCB
.AEEDDDDCDDEDDCB
AADCCDDCCDDDDCB
AEDEDECCDDDDCCB
ADEDEDDACDDCCA
AEDEDEDCACCCA
ADEDEDCCAAAA
.ACDCCCA
..AAAAA
""")]}
# MERCY HOLLOW, 19, a grown woman of 1871: brown hair in one thick braid under a white cap, a dark blue homespun dress, its sleeves pushed up, a white apron
WOMEN['mercy'] = {'face': 'soft',
    'pal': {'0': '#e8a08e', '1': '#96523c', '2': '#d99074', '3': '#f7c6a2', '4': '#ffe2c4', 'b': '#eda088', 'L': '#b8484a', 'p': '#d0706a', 'A': '#2c1a12', 'B': '#472a1c',
    'C': '#653e28', 'D': '#86563a', 'E': '#ab7650', 'F': '#cf9c70', 'w': '#ffffff', 'g': '#aebf76', 'i': '#6a7a3c', 'j': '#2c3418', 'l': '#17213f', 'm': '#2a3b66',
    'n': '#3f5788', 'q': '#7089b8', 'Q': '#17213f', 'R': '#2a3b66', 'T': '#3f5788', 'U': '#7089b8', 'r': '#7e7a8e', 's': '#b4b1c2', 't': '#dcdae6', 'u': '#fbfafd',
    'K': '#c9ccd8', 'G': '#3e3834', 'H': '#5c544e', 'M': '#7d736a', 'N': '#9f948a', 'W': '#17100d', 'X': '#2e201a', 'Y': '#4c352a', 'Z': '#765646'},
    'S': [(16, 37, """
oooooo33222oooooo
oqqnnuu322uunnmmo
oqnnnuuuuuuunnnmo
.oqnnuuuuuuunnmo
.oqnnuuuuuutnnmo
.oqnnuuuuuutnnmo
..oqnuuuuuutnmo
..oqnuuuuuttnmo
..osssssssssrro
..oqnuuuuuutnmo
..oqnuuuuuutnmo
..oqnuuuuuutnmo
.oqnuuuuuuuttnmo
.oqnuuuutuuttnmo
.oqnuuuutuuttnmo
.oqnuuuutuuttnmo
oqnnuuuutuuttsnmo
oqnnuuuutuuttsnmo
oqnnuuutuuuttsnmo
oqnnssssssssssnmo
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
.....AAAEFFEDEFEEAAA
....AEEFFFEEDEEFFEDDA
...AEFFFFEEDCDEEEFEDDA
..AEFFFFEEDDCDDEEEFEDDA
..AEFFFEEDDCBCDDEEEEDDA
.AEFFFEEDDCB.BCDDEEEDDCA
.AEFFEEDDCB...BCDDEEDDCA
.AEFEEDDCB.....BCDDEDDCA
AEEFEDDCB.......BCDDEDCA
AEEEDDCB.........BCDDDCA
AEEEDCB...........BCDDCA
AEEDCB.............BCDCA
AEDDCB.............BCDCA
.ADCB...............BCCA
..ACB...............BCA
..AAA...............AAA
"""), (14, 13, """
......rrrrrrrrr
....rruuuuuutttrr
...ruuuuuutttttssr
..ruuuuuttttttttssr
.ruuuutttttttttttssr
.rsusususutstststssr
"""), (29, 32, """
.AAAA
AEFDCA
ADEFDA
AEDACA
.AEFDA
AEFDCA
ADEDCA
.AEFDA
AEFDCA
ADEDCA
.AEFDA
.AEDCA
.rssr
.AEDA
.AEDCA
..AAA
""")],
    'E': [(17, 37, """
..oooooooooo
..oqqnnnnuuo
..oqnnnnnuuto
..oqnnnnnuuuto
..oqnnnnnuuuto
..oqnnnnnuuuto
..oqnnnnnuutto
..oqnnnnnuuto
..osssssssssro
..oqnnnnuuuto
..oqnnnnuuuuto
..oqnnnnuuuuto
.oqnnnnnuuuutto
.oqnnnmnuuuutto
.oqnnnmnuuuutto
.oqnnnmnuuuuttso
.oqnnnmnuuuuttso
oqnnnmnnuuuuttso
oqnnnmnnuuuuttso
oqnnnmnnsssssrso
ollllllllllllllo
....oXWo.oZYXo
....oXWo.oZYXo
....oXXWooZYYXo
....ooooooooooo
"""), (18, 38, """
.oUUT
oUTTRQ
oUTTRQ
oUTTRQ
oUTTRQ
oUTTRQ
.oTRRQ
.oQQQo
..o433o
..ou33o
..o43uo
..ou33o
...ot2o
....oo
"""), 'HEAD', (11, 16, """
.........AAAAAAAAA
......AAAEFFEEDDDAAA
....AAEFFFFEEDDDDDDDA
...AEFFFFEEEDDDDDDDDCA
..AEFFFFEEEDDDCDDDDDDCA
..AEFFFEEEDDDCDDDDDDDCA
.AEFFFEEEDDDCDDDEDDDDCA
.AEFFFEEDDDCDDDEEDDDCB
.AEFFEEDDDCCDDEEDDDCB
.AEFFEEDDDCDDEEDDDCB
.AEFEEDDDCCDDEEDDCB
.AEFEEDDDCDDEEDDCB
.AEEEDDDCCDDEDDCB
.AEEDDDDCDDEDDCB
.ADDCDDCDDDDCB
..ADCCDDDDCCA
...AACCCCCAA
"""), (11, 13, """
.......rrrrrrrrr
.....rruuuuutttttrr
...rruuuuuuttttttttsr
..ruuuuuuuttttttttsusr
.ruuuuuuttttttttttsusr
.ruuuuuttttttttttsusr
.ruuuutttttttttssusr
.ruuuttttttttssusr
.rsuttttttsssusr
..rssssssssusr
...rrrrrrrrr
"""), (12, 31, """
.AAAA
AEFDCA
ADEFDA
AEDACA
.AEFDA
AEFDCA
ADEDCA
.AEFDA
AEFDCA
ADEDCA
.AEFDA
.AEDCA
.rssr
.AEDA
.AEDCA
..AAA
""")]}
# MARIAN BELL, 44, Ezra's mother: tall and calm, a dark plait pinned round her head, an ochre milking coat, a blue striped apron, rubber boots
WOMEN['marian'] = {'face': 'soft', 'age': 'mid',
    'pal': {'0': '#e8a08e', '1': '#96523c', '2': '#d99074', '3': '#f7c6a2', '4': '#ffe2c4', 'b': '#eda088', 'L': '#b8484a', 'p': '#d0706a', 'A': '#1f1410', 'B': '#33211a',
    'C': '#4b3226', 'D': '#684838', 'E': '#8b6650', 'F': '#b08a70', 'w': '#ffffff', 'g': '#b98a5a', 'i': '#6b4424', 'j': '#2a180c', 'l': '#573a16', 'm': '#96692a',
    'n': '#c99a44', 'q': '#ecc878', 'Q': '#573a16', 'R': '#96692a', 'T': '#c99a44', 'U': '#ecc878', 'r': '#27405f', 's': '#45658e', 't': '#6189b8', 'u': '#cddcec',
    'K': '#c9ccd8', 'G': '#3e3834', 'H': '#5c544e', 'M': '#7d736a', 'N': '#9f948a', 'W': '#10140f', 'X': '#232b22', 'Y': '#3c4a3a', 'Z': '#66785f'},
    'S': [(16, 37, """
oooooo33222oooooo
oqqnnn3322nnnnmmo
oqnnnnn32nnnnnnmo
.oqnnttuttuttnmo
.oqnnttuttutsnmo
.oqnnttuttutsnmo
..oqnttuttutsmo
..oqnttuttutsmo
..orrrrrrrrrrro
..oqnttuttutsmo
..oqnttuttutsmo
..oqnttuttutsmo
.oqnntuttuttsnmo
.oqnntuttuttsnmo
.oqnntuttuttsnmo
.oqnntuttuttsnmo
oqnnttuttuttusnmo
oqnnttuttuttusnmo
oqnnrrrrrrrrrrnmo
oqnnnnnnnnnnnnnmo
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
..AEDAEEDDDCDCDDDDAEDCA
.AEFAEFEEDDCBCDDEDDAEDCA
.AEDAEFEDDCB.BCDDEDDADCA
.ADCAEEDDCB...BCDDEDACCA
.AACEEDDCB.....BCDDEDCAA
..AEEDDCB.......BCDDDCA
..AEDDCB.........BCDDCA
..AEDCB...........BCDCA
..ADCB.............BCCA
...ACB.............BCA
""")],
    'E': [(17, 37, """
..oooooooooo
..oqqnnnnnno
..oqnnnnnntto
..oqnnnnnttuto
..oqnnnnnttuto
..oqnnnnnttuto
..oqnnnnnttuto
..oqnnnnnttuo
..orrrrrrrrrro
..oqnnnnttuto
..oqnnnnttutto
..oqnnnnttutto
.oqnnnnnttuttso
.oqnnnmnttuttso
.oqnnnmnttuttso
.oqnnnmnttuttuso
.oqnnnmnttuttuso
oqnnnmnnttuttuso
oqnnnmnnrrrrrrro
oqnnnmnnnnnnnnmo
ollllllllllllllo
....oXWo.oZYXo
....oXWo.oZYXo
....oXXWooZYYXo
....ooooooooooo
"""), 'E_EASY', 'HEAD', (11, 15, """
........AAAAAAAAAA
......AAEFDAEFDAEFDA
....AAEFDDAEFDDAEFDCA
...AEFDAEEDCAEEDCAEDCA
..AEFDAEEDACCAEEACCADCA
..AEDAEFFEEDDDDDDDDDCCA
.AEFAEFFEEDDDCDDDDDDDCA
.AEDAEFEEDDDCDDDEDDDCB
.ADCAEFEEDDCDDDEEDDCB
.AACEFEEDDCDDDEEDDCB
..AEFEEDDCDDDEEDDCB
..AEEEDDCDDDEEDDCB
..AEEDDCDDDEEDDCB
...AEDDCDDEEDDCB
...ACDDCDDEDDCB
....ACDCDDEDCB
....ACDCDDDCB
.....ACCDDCA
......ACCCA
.......AAA
""")]}
# HETTIE QUILL, 63, Orla's aunt: small and brown and bent forward, an iron-gray crop under a straw hat, a moss-green coat, a sack apron, a man's boots
WOMEN['hettie'] = {'face': 'firm', 'age': 'old',
    'pal': {'0': '#dd8f70', '1': '#8a4028', '2': '#cc7e58', '3': '#eeb48a', '4': '#fdd8ae', 'b': '#e8906c', 'p': '#cc6a56', 'L': '#b8443c', 'A': '#2c2e33', 'B': '#484b52',
    'C': '#666a72', 'D': '#898d95', 'E': '#aeb2b8', 'F': '#d6d9dd', 'w': '#ffffff', 'g': '#b08a50', 'i': '#6b4a22', 'j': '#2a1a0c', 'l': '#2b3a1f', 'm': '#46592f',
    'n': '#667c43', 'q': '#94a868', 'Q': '#2b3a1f', 'R': '#46592f', 'T': '#667c43', 'U': '#94a868', 'r': '#6b4f33', 's': '#957350', 't': '#b8966e', 'u': '#d8bc94',
    'c': '#6e4a1c', 'd': '#b88a3c', 'e': '#deb862', 'f': '#f8e2a0', 'K': '#c9ccd8', 'G': '#3e3834', 'H': '#5c544e', 'M': '#7d736a', 'N': '#9f948a', 'W': '#1c120c',
    'X': '#38251a', 'Y': '#5a3d2a', 'Z': '#86644a'},
    'S': [(16, 40, """
oooooo33221oooooo
oqqnnnl332lnnnmmo
oqnnnnluuulnnnnmo
.oqnnluuuutlnnmo
.oqnnluuuutlnnmo
.oqnnluuuutlnnmo
.oqnnlssssslnnmo
.oqnnluuuutlnnmo
.oqnluuuuuttlnmo
.oqnluuuuuttlnmo
oqnnluuuuuttlnnmo
oqnnluuuuuttlnnmo
oqnnluutuuttlnnmo
oqnnluutuuttlnnmo
oqnnlrrrrrrrlnnmo
oqnnnnnnnnnnnnnmo
olllllllllllllllo
...oZYXo.oZYXo
...oZYXo.oZYXo
...oZYXo.oZYXo
..oZYYXo.oZYYXo
..oooooo.oooooo
"""), ('SL_EASY', 0, 2), ('SR_EASY', 0, 2), ('HEAD', 0, 4), (12, 19, """
........AAAAAAAAA
.....AAAEFFEEDDDDAAA
....AEEFFEEDEEDDDDDDA
...AEFFEEDDEEDDEDDDDDA
..AEFFEEDDEEDDEEDDEDDCA
..AEFEEDDEEDDCEEDDEEDCA
.AEFEEDDEEDCCDEDCCDEDDCA
.AEEEDCDEDC.CDDC.CDEDDCA
.AEEDC.CDC...CC...CDEDCA
.AEDC...............CDCA
.AEDC...............CDCA
.ADC.................DCA
..AC.................CA
"""), (10, 13, """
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
    'E': [(16, 40, """
...oooooooooo
..oqqnnnnnnlo
..oqnnnnnnluto
..oqnnnnnnluuto
..oqnnnnnnluuto
..oqnnnnnnluuto
..oqnnnnnnlssso
..oqnnnnnnluuto
.oqnnnnnnnluuto
.oqnnnnnnnluuto
.oqnnnmnnnluutto
.oqnnnmnnnluutto
oqnnnmnnnnluutto
oqnnnmnnnnluutto
oqnnnmnnnnlrrrro
oqnnnmnnnnnnnnmo
ollllllllllllllo
....oXWo.oZYXo
....oXWo.oZYXo
....oXWo.oZYXo
....oXXWooZYYXo
....ooooooooooo
"""), ('E_EASY', 0, 2), ('HEAD', 2, 4), (14, 19, """
.....AAAEFFEEDDDAAA
....AEEFFFEEDDDDDDDCA
...AEFFFEEDDEEDDDDDDCA
..AEFFFEEDEEFEDDDDDDDCA
..AEFFEEDEEFEDDCDDDDDCA
.AEEFEEDEEFEDDCDDEDDDCA
.AEEFEDDEEEDDCDDEDDCDC
.AEEEEDDEEDDCDDEDC.C
.AEEEDDEEDDCCDDDC
.AEEEDDEEDDCDDCC
.ADEEDDEEDDCDC
..ADDDEDDCDC
...ACDDDDCC
....AACCAA
"""), (12, 13, """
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

# ---- Winifred on her feet: the way in and out of a car (women_nw_g.UP); at her place she is on her knees
WOMEN['winifred_up'] = {'age': 'mid', 'pal': WOMEN['winifred']['pal'],
    'S': [(16, 37, """
oooooo33222oooooo
oqqnnvv322vvnnmmo
oqnnnvvvvvvvnnnmo
.oqnnvvvvvvvnnmo
.oqnnvvvvvvynnmo
.oqnnvvvvvvynnmo
..oqnvvvvvvynmo
..oqnvvvvvyynmo
..oxxxxxxxxxxxo
..oqnvvvvvvynmo
..oqnvvvvvvynmo
..oqnvvvvvvynmo
.oqnvvvvvvvyynmo
.oqnvvvvyvvyynmo
.oqnvvvvyvvyynmo
.oqnvvvvyvvyynmo
oqnnvvvvyvvyyxnmo
oqnnvvvvyvvyyxnmo
oqnnvvvyvvvyyxnmo
oqnnxxxxxxxxxxnmo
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
"""), 'HEAD', (13, 16, """
.......rrrrrrrrr
.....rruuuutttttrr
....ruuuuuttttttssr
...ruuuuustttttsttsr
..ruuuuusuttttttsttsr
.ruuuuussuutttttssttsr
.ruuusstttttttttttsssr
.rsssrrrrrrrrrrrrrsssr
.AEDDCDEDCCBCCDEDCDDCA
.AEDCDDCCBB.BBCCDDCDCA
.AEDCB...........BCDCA
.ADCB.............BCDA
..ACB.............BCA
""")],
    'E': [(17, 37, """
..oooooooooo
..oqqnnnnvvo
..oqnnnnnvvyo
..oqnnnnnvvvyo
..oqnnnnnvvvyo
..oqnnnnnvvvyo
..oqnnnnnvvyyo
..oqnnnnnvvyo
..oxxxxxxxxxxo
..oqnnnnvvvyo
..oqnnnnvvvvyo
..oqnnnnvvvvyo
.oqnnnnnvvvvyyo
.oqnnnmnvvvvyyo
.oqnnnmnvvvvyyo
.oqnnnmnvvvvyyxo
.oqnnnmnvvvvyyxo
oqnnnmnnvvvvyyxo
oqnnnmnnvvvvyyxo
oqnnnmnnxxxxxxxo
ollllllllllllllo
....oXWo.oZYXo
....oXWo.oZYXo
....oXXWooZYYXo
....ooooooooooo
"""), (18, 38, """
.oUUT
oUTTRQ
oUTTRQ
oUTTRQ
oUTTRQ
oUTTRQ
.oTRRQ
.oQQQo
..o433o
..o433o
..o433o
..o433o
...o32o
....oo
"""), 'HEAD', (11, 16, """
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
""")]}
