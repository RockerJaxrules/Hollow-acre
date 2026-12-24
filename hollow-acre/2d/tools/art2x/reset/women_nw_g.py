"""women_nw_g.py: the town's women from behind (N) and to the left (W), and how each part of them walks. Every pixel typed: W is drawn
over the E grids turned round and lit again from the top left of the screen.

FACE_W    women_g.FACE's changes on the bald head facing W
NW[id]    {'N': [parts back to front], 'W': [...]}, as WOMEN[id]['S']
WALK[id]  'shoe': (rows of shoe over the sole, the cuff's letter or None); 'arm': bare, rolled or long; per facing one role a part:
    body:n     the first n rows are the torso and the hips; the player's walking legs go under them
    L R near   an arm: the player's swinging arm takes its place (women.sleeved)
    head       goes with the head;  hair:n  the same, its rows from n on trail a row (side on a column too)
    tail:n     a ponytail: with the head, its rows from n on swing
    hip        hangs at the hip;  carry  her far hand with something in it, held in front of her;  drop  only standing
A '!' after an arm: the hand rests on something, so in the breath only the shoulder settles.
'out': a facing's arms (left, right) this much further out, clear of what hangs there.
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
NW, WALK, HOLD, BLACK = {}, {}, {}, {}
# the player's blink (grids_f.BLINK), a column wider on the left: nothing hides that corner of the lash here
BLINK_S = (17, 27, """
33333333333332
33333333333332
333ooo333ooo32
33o333333333o2
""")
# mourning. BLACK[id]: 'pal' the letters that change; a facing {part's place in the list: what is worn there instead, or None: left at home}.
# Every neckline is closed and every sleeve long (women.mourning)
_COAL = {'l': '#141218', 'm': '#211f29', 'n': '#35323e', 'q': '#6b6778'}
_TOP = {'Q': '#141218', 'R': '#211f29', 'T': '#35323e', 'U': '#6b6778'}
_LEGS = {'G': '#1f1d26', 'H': '#33303c', 'M': '#4a4654', 'N': '#777384'}
_SHOES = {'W': '#121015', 'X': '#1f1c24', 'Y': '#322e39', 'Z': '#5c5766'}
_METAL = {'k': '#17151a', 'K': '#c2bdc8', 'J': '#8a8694'}

# ---- CAITLYN -----------------------------------------------------------------------------------------------------------------
NW['mae'] = {
 'N': [(15, 37, """
.oooooo22222oooooo
.o433UT33333TU332o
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
..oNMMHoooNMMMHo..
..oNMMHo.oNMMMHo..
.oNMMHo...oNMMHo..
.oNMMHo...oNMMHo..
.oNMMHo...oNMMHo..
.oNMMMo...oNMMHo..
.oZYYXo..oNMMMHo..
.oZYYYXo.oZYYYXo..
.oooooooooZYYYYXo.
.........oooooooo.
"""), (12, 39, """
...o443
..o443o
..o443o
..o443o
.o4433o
.o443o
o443o
o432o
.o432o
..o3IIo
..o433o
..o43o
...oo
"""), (31, 39, """
.32o
o332o
o332o
o322o
.o32o
.o332o
..o32o
..o32o
..o32o
..o32o
.o332o
.o322o
.o32o
..oo
"""), 'HEAD', (9, 15, """
..........AAAAAAAAAA...........
.......AAAEEFFFEEDDDDAAA.......
......AEEFFFFEEDDCDDDDDCAA.....
.....AEEFFFEEDDCDDEEDDDDCCA....
....AEEFFFEEDDCDDEEEEDDDDCCA...
...AEEFFEEDDDCDDEEEEDDCDDDCCA..
...AEFFEEDDDCCDDEEEDDCDDDDDCA..
...AEFEEDDDCCDDEEEEDDCDDEDDCA..
..AEEEEDDDCCDDDEEEDDCCDEEDDCCA.
..AEEEDDDCCDDEEEEEDDCDDEEDDDCA.
..AEEDDDDCDDEEFEEDDCCDDEEDDDCA.
..AEEDDDCCDDEEFEEDDCDDEEEDDDCA.
..AEDDDDCCDDEFFEEDDCDDEEDDDCCA.
..AEDDDCCDDEEFEEDDCCDDEEDDCDCA.
..AEEDDCCDDEEFEEDDCDDEEEDDCDDCA
...AEDDCDDEEEFEEDDCDDEEDDDCDDCA
...AEDDCCDDEEEEDDCCDDEEDDCCDDCA
..AEEDDDCDDEEEEDDCDDEEEDDCDDCCA
..AEEEDDCCDDEEEDDCCDDEEDDCDDCA.
..AEEEDDCCDDEEEEDDCDDEEEDDCDCA.
...AEEDDDCCDDEEEDDCCDDEEDDCCCA.
...AEEEDDCCDDEEEEDDCDDEEDDCDCA.
....AEEDDDCCDDEEEDDCDDEEDDDCA..
....AEEDDDCCDDEEEDDCDDEEDDDCA..
...AEEDDDCCDDDEEDDCCDDEEDDCCA..
...AE7DDDC7DDDEE7DDCD7EDD7DCA..
...A88D7D775DD7E87DC5778D77D5..
....58877765588D877557888775...
....58987655588877765588775....
.....588765.589887655.588765...
......5765...58887765..57765...
.......555....588765....555....
...............5555............
""")],
 'W': [(26, 36, """
BCDEDDDCCDDDDCA
BCDDEDDCCDDDDCA
.BCDEEDDCCDDDCA
.BCDEEDCCDDDCA
.AEDEDCCDDDDCA
.AEDEDDCCDDDDCA
..AE7DCCDDED87A
...877D7CD7D875
...587787C78775
....5776778875
.....567788875
......5788765
.......58765
........555
"""), (17, 37, """
..oo3321oooooo..
..o433TU44333o..
.o433UTTT44333o.
oUUTTTTTTTTTRo..
oUTTTTTTTTTTRo..
.oUTTTTTTTTRRo..
..oUTTTTTTRQo...
...oUTTTTTRQo...
...oUTTTTTRQo...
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
"""), (25, 39, """
..o443o
..o443o
..o443o
..o432o
..o432o
..o43o
..o43o
.o432o
.o43o
.oIIo
.o43o
o433o
o332o
o32o
.oo
"""), 'HEAD', (14, 15, """
........AAAAAAAAA..........
......AAEEFFFEEDDDAAA......
....AEEEFFFEEDDCDDEDDAA....
...AEEFFFEEDDCDDEEEDDDCA...
..AEEFFFEEDDCDDEEEEDDDDCA..
..AEEEFEEDDCDDEEEEDDCDDDCA.
.AEEDEEEDDCCDDEEEDDCCDDDCA.
.AEEDCCDDCCDDEEEDDCCDDEDDCA
.AEDB.BCDDCCDDEEEDDCCDDEDCA
.AEB....BCDDCCDDEEDDCCDDDCA
.AB......BCDDDEEDDCCDDDEDCA
.........BCCDDDEEDDCCDDEDCA
..........BCDDDDEDDCCDDEDCA
..........BCCDDDEEDDCCDDDCA
...........BCDDDEEDDCCDDDCA
...........BCCDDDEEDCCDDDCA
...........BCCDDDEEDCCDDCA.
...........BCDDDEEDCCDDDCA.
...........BCCDDEEDCCDDDCA.
...........BCDDEEDDCCDDDDCA
...........BCDEEEDDCCCDDDCA
...........BCDEEEDDDCCDDDCA
"""), (16, 27, """
IIIIIIIO.
O....O...
O....O...
O....O...
.OOOO....
""")]}
WALK['mae'] = {'shoe': (3, None), 'arm': 'bare',
    'S': ['body:14', 'L', 'R', 'head', 'hair:23', 'head'], 'N': ['body:14', 'L', 'R', 'head', 'hair:23'],
    'E': ['hair:5', 'body:14', 'near', 'head', 'head', 'head'], 'W': ['hair:5', 'body:14', 'near', 'head', 'head', 'head']}

# ---- JUNE --------------------------------------------------------------------------------------------------------------------
NW['june'] = {
 'N': [(16, 37, """
ooooolnnnnmlooooo
oqqnnnlmmmlnnnmmo
oqnnnnnnnnnnnnmmo
.oqnnnnnnnnnnnmo.
.oqnnnnnmnnnnnmo.
.oqnnnnnmnnnnmlo.
..oqnnnnmnnnnmlo.
..oqnnnnmnnnmmlo.
..oKJmmmmmmmJKlo.
..oqnnnnmnnnnnmlo
.oqnnnnnmnnnnnmlo
.oqnnnnnmnnnnnmlo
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
"""), (29, 46, """
.kkkkkkk....
kk.....kk...
kk.......kk.
.oooooooooo.
oruuuuttttso
ortttttttsso
ortttttttsso
orrssssssrro
ortttttttsso
ortttttttsso
.orsttttssro
.oooooooooo.
"""), (7, 38, """
.........onn
........oqnn
.......oqnmo
.......oqnmo
.......oqnmo
......oqnmo.
......oqnmo.
......oqnmo.
......oqnmo.
.....oUTRo..
.....o433o..
.aaaao332o..
aeffeo32oa..
afefeeooefa.
affeffffefa.
affffffffea.
aaaaaaaaaaa.
"""), (30, 38, """
nmo
nnmo
onnmo
onnmo
onnmo
.onnmo
.onnmo
..onmo
..onmo
..oUTRo
..o332o
..o332o
..o322o
...ooo
"""), 'HEAD', (10, 19, """
...AA.....................AA...
..AEDA...................ACDA..
.AEFEDCCDDEEFFEEDDCCDDEEDDDDCA.
.AEFEDDCDDEEFFEEDDCDDEEEDDCDCA.
.AEFEDCDDEEEFEEDDCCDDEEEDDCDCA.
.AEEDDCDDEEFEEDDCCDDEEEDDCCDCA.
.AEEDCCDEEEEEDDCCDDEEEEDDCDDCA.
.AEEDCDDEEEEDDCCDDEEEEDDCCDDCA.
.AEDDCDDEEEDDDCDDEEEEDDDCDDDCA.
.AEDDCDEEEEDDCCDDEEEDDDCCDDDCA.
.AEDDCDEEEDDDCDDEEEEDDCCDDDCCA.
.AEDDCDEEEDDCCDDEEEDDDCCDDDCCA.
.AEEDCDEEEDDCCDEEEEDDCCDDDDCCA.
.AEEDCCDEEDDCCDEEEDDDCDDDDCCCA.
..AEEDCDEEEDDCDDEEEDDCDDDDCCA..
...AEEDCDEEDDCCDEEEDDCDDDDCCA..
....ACDDCDEEDDCDDEEEDDCDDDCA...
.....AAACCDEDDCCDDEEDDCDDCCA...
........AABCDDCCDDEEEDDCCCA....
..........AAACCCDDDDEDCCAA.....
.............AAAAACCCCAA.......
..................AAAA.........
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
 'W': [(15, 36, """
.AEDA
AEDBEA
ADBEFEA
ABEFEDA
AEFEDBA
AEEDBEA
.ADBEFA
.ABEFEA
..xyyx
..AEDA
...AA
"""), (26, 45, """
..oo.ooo....
.ofeoeffo...
.oooooooooo.
oruuuuttttso
orutttttttso
ortttttttsso
orsttttttsro
orrsssssssro
ortttttttsso
.orttttttsso
.orsttttssro
.oooooooooo.
"""), (17, 37, """
..oo3321oooooo..
..o433UUqqnnno..
.o433UTqnnnnmo..
oUTTTUqnnnnmlo..
oUTTTqnnnnnmlo..
.oUTTqnnnnnmlo..
..oUTqnnnnnmlo..
..oUTqnnnnnmo...
..oqnnnnnnmlo...
.oqnnnnnnnnmlo..
.oqnnnnnnnnmlo..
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
"""), (25, 38, """
..oqqo
.oqnnmo
.oqnnmo
.oqnnmo
.oqnmmo
.oqnnmo
.oqnnmo
oqnnmo
"""), 'HEAD', (14, 20, """
..................AAA......
................CDDDEAA....
..CEFDCDEEFEEDDCDDEEDDCA...
.AEFEDCDEEFEEDDCDDEEDDDCA..
.AEDB..BDEEFEEDCCDDEEDDCA..
.AB....BDEEEEEDDCDDEEDDCA..
.......BDDEEEEDCCDDEEDDDCA.
........BDDEEEDDCDDEEDDDCA.
........BCDDEEEDCCDDEDDDCA.
.........BDDDEEDCCDDEDDDCA.
.........BCDDEEDDCDDDDDCCA.
..........BDDDEDDCDDDDDCCA.
..........BCDDEDCCDDDDDCA..
...........BDDDDDCDDDDDCA..
...........BCDDDCCDDDCCA...
...........AEEDCCDDDCAA....
............ABDCDCBAA......
.............AAAAAA........
"""), (14, 14, """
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
.o43ooooooooqnnmo
o4433UTqnnnnnnmo.
o3322TRmnnnnnmo..
ooooooooooooo....
""")]}
WALK['june'] = {'shoe': (7, 'X'), 'arm': 'long', 'out': {'S': (-2, 0)},
    'S': ['body:14', 'hip', 'L!', 'R', 'head', 'hair:22', 'head'], 'N': ['body:14', 'hip', 'L', 'R', 'head', 'head', 'head'],
    'E': ['carry', 'carry', 'body:14', 'hip', 'near!', 'head', 'hair:22', 'head'], 'W': ['hair:4', 'hip', 'body:14', 'near!', 'head', 'head', 'head', 'drop', 'drop']}
_LETTER = """
aaaaaaaaa
afefffefa
affefeffa
afffyffea
affffffea
aaaaaaaaa
"""
_LETTER_N = _LETTER.replace('y', 'f')
HOLD['june'] = {'S': ('R', -1, -1, _LETTER), 'N': ('L', -7, -1, _LETTER_N), 'W': ('near', -6, -1, _LETTER)}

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
...oTTRTTTRTQo...
...oUTRTTTRTQo...
...oUTTRTTTRQo...
..okkkkkkkkkkko..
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
"""), (10, 38, """
......oUT
.....oUTT
....oUTTo
....oUTRo
....oUTRo
...oUTRo.
...oUUTo.
...o43o..
...o43o..
...o43o..
...o43o..
..oJ43Jo.
.o43332o.
.o32322o.
.oJ222Jo.
.oJJJJJo.
.oeffeo..
.aeffeo..
.oeffeo..
.aeffeo..
.offeo...
.affeo...
.oefeo...
..ooo....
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
........AAAEEFFFEEDDAAA........
......AACDEEFFFEEDDCDDEDAA.....
.....AEEvvvyyyyyyyyyyyyyDCA....
....AxvvyyyyyyyyyyyyyyyyyxCA...
...AxyyyyDDEEFEEDDCDDEExyyxA...
...AEDDCDDEEFFEEDCCDEEEDDxDA...
..AEEDDCDEEFFEEDDCDDEEEDDCDCA..
..AEEDCDDEEFEEDDCCDEEEDDCDDCA..
..AEEDCDEEFEEEDDCDDEEDDDCDDCA..
..AEDDCDEEFEEDDCCDEEEDDCDDDCA..
..AEDCDDEEEEDDDCDDEEDDCCDDDCA..
..AEDCDDEEEEDDCCDDEEDDCDDDCCA..
...AEDCDEEEEDDCDDEEDDCCDDDCA...
...AEDCDDEEDDDCDDEEDDCDDDCCA...
...AEEDCDEEDDCCDDEDDDCDDDCA....
....AEDCDDEDDCDDEDDDCDDDCCA....
....AEEDCDDDDCDDDDDCCDDCCA.....
.....AEDCCDDDCDDDDCCDDCCA......
.....AEEDCCDDCDDDCCDCCCDA......
......AEDCBCCCCCCCBBABDCA......
......AEDA.AAAAAAAA..ADCA......
.......AA.............AA.......
"""), (7, 13, """
.....AAAAA
....AEFFEDA
...AEFFEEDDA
..AEFFEEDDCDx
..AEFEEDCDDyx
.AEFEEDCBCDyx
.AEFEDA..BBx
.AEEEDA
AEFEDCA
AEFEDCA
AEFEDCA
AEFEEDCA
AEFEDDCA
AEEEDDCA
AEEEDDCA
AEEDDCA
AEEDDCA
AEFEDCA
AEEDDCA
AEEDCA
AEEDCA
.AEDCA
.AEDCA
.AEDA
.AEDA
..AA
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
..oo3321oooooo..
..o433UUTTTTRo..
.o433UUTTRTTRo..
oUTTUTTTRTTTRo..
oUTRTTTRTTTRRo..
.oUTTRTTTRTTRo..
..oTRTTTRTTRo...
..oUTTRTTTRQo...
..oUUTTRTTTRo...
.oUTU4333332o...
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
.................oUUo
................oUTTRo
................oUTTRo
................oURTRo
................oUTTRo
.................oUTRo
.................oUUTo
...............oo4332o
.............oo44332o
...........oo44332oo
.........oJJ4332oo
........oJJJ33oo
.......oaaJJoo
.....oaeffeo
...oaeffeeao
.oaeffeeao
oaeefeao
oooooo
"""), 'HEAD', (14, 15, """
........AAAAAAAAA..........
......AAEEFFFEEDDAAA.......
....AEEEFFFEEDDCDDDCA......
...AEDvvyyyyyyyyEDDDCA.....
..AyvvyyyyyyyyyyyyyyxxA....
..xyyyyEFFEEDDDEyyyyyyx....
..AxDEFFEEDDCDDEEEDDDCA....
.AEEDDEFFEEDDCDDEEDDDCA....
.AEDBBCDEEFEEDCCDDEDDCA....
.AEB..BCDEEEEDDCDDEDDCA....
.AB....BCDEEEEDCCDDEDCA....
........BCDEEEDDCDDEDCA....
.........BCDEEEDCDDEDCA....
.........BCDDEEDCDDDCA.....
.........BCDEEEDCCDDCA.....
.........BCDEEDCDDDDCA.....
.........BCDEDDCDDDCA......
..........BCDEDCDDCA.......
..........BCDEDCDCA........
..........BCDEDCAA.........
..........BCEDAA...........
..........AEDA.............
...........AA..............
""")]}
WALK['nell'] = {'shoe': (5, 'H'), 'arm': 'rolled',
    'S': ['tail:8', 'body:14', 'L!', 'R!', 'head', 'head'], 'N': ['body:14', 'L!', 'R!', 'head', 'head', 'tail:8'],
    'E': ['tail:7', 'carry', 'body:14', 'near!', 'head', 'head'], 'W': ['tail:7', 'body:14', 'near!', 'head', 'head']}
_SAW = """
..oooo..
.oJJJJo.
oJJJJJJo
oJJJJJJo
oJJJJJJo
.oeffeo.
.oeffea.
.oeffeo.
.oeffea.
..oeffo.
..oeffa.
..oefeo.
...ooo..
"""
_SAW_N = """
..oooo..
.oJJJJo.
oJJJJJJo
oJJJJJJo
oJJJJJJo
.oeffeo.
.aeffeo.
.oeffeo.
.aeffeo.
.offeo..
.affeo..
.oefeo..
..ooo...
"""
_SAW_W = """
........oooo.
.......oJJJJo
......oJJJJJo
....oaaJJJJJo
..oaeffeJJJo.
oaeffeeaooo..
aeffeeao.....
efeeao.......
oooo.........
"""
HOLD['nell'] = {'S': ('R', -3, -3, _SAW), 'N': ('L', -4, -3, _SAW_N), 'W': ('near', -10, -3, _SAW_W)}

BLACK['mae'] = {'pal': dict(_COAL, **_TOP, **_LEGS, **_SHOES, **_METAL)}
BLACK['june'] = {'pal': dict(_COAL, **_LEGS, **_SHOES, **_METAL, Q='#4a4654', R='#6b6778', T='#8d8999', U='#b4b0be', x='#1f1d26', y='#4a4654', f='#c2bdc8'),
    'S': {1: None, 3: 'SR_EASY'}, 'N': {1: None, 2: 'SL_EASY'}, 'E': {0: None, 1: None, 3: None}, 'W': {1: None, 3: 'W_EASY', 7: None, 8: None}}
BLACK['nell'] = {'pal': dict(_COAL, **_TOP, **_LEGS, **_SHOES, **dict(_METAL, J='#3b3844'), x='#1f1d26', y='#4a4654', v='#777384'),
    'S': {3: 'SR_EASY'}, 'N': {1: 'SL_EASY'}, 'E': {1: None}, 'W': {2: 'W_EASY'}}
