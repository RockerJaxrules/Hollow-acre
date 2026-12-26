"""people_sit_f.py: Caitlyn and Agnes sitting, and their own right hand for whatever a scene gives them, typed (people.py puts them together).

SIT[who][facing]   the seat's layers, back to front: (part, x, y, rows), or (part,) for the standing one, DOWN px lower
POSE[who][pose][facing]   the right arm: (x, y, rows, the box its hand is in: x0 y0 x1 y1, the part it goes in after: '' behind everybody)
The poses are the town's (people_t.py, Gideon): hold, a fist before the chest; lift, half way up; raise, up beside the head; give, the open hand out,
palm up; lamp, raised with something hanging from the fist (it hangs plumb, so the forearm leans out of its way). The arm that hung there isn't drawn. The letters are people_f.RAMPS'."""


def R(t):
    rows = t.strip('\n').split('\n')
    w = max(len(r) for r in rows)
    return '\n'.join(r.ljust(w, '.') for r in rows)


POSES = ('hold', 'lift', 'raise', 'give')                     # the clips use and sup (seated)
POSES2 = ('lamp',)                                             # and use2, sup2
BEHIND = {('hold', 'N'), ('hold', 'W'), ('give', 'N')}         # the hand past the body: the thing is drawn before the person
PALM = {('mae', 'give', 'S'): (23, 47), ('agnes', 'give', 'S'): (23, 52)}                        # an open hand, palm up: where what lies on it stands
RIGHT = {'mae': {'S': 'arml', 'N': 'armr', 'E': 'arm'}}       # the right arm's part, by facing: not drawn while the arm is at work
NOD = {1: {'head', 'neck', 'body', 'lockl', 'tuck'}, 2: {'head', 'neck', 'body', 'tail', 'lockl', 'tuck'}}      # what sinks a px with a breath: the head, then the lengths after it
DOWN, SIT, POSE = {'mae': 3, 'agnes': 2}, {}, {}              # BODY: the front with that arm gone, where it is drawn on it

# ---- CAITLYN: the knees together, both hands on them ---------------------------------------------------------------------------
SIT['mae'] = {
    'S': [('torso',),
          ('lap', 12, 50, R("""
.GGGGGGMMHlGGGGGMMHGl
GNNNMMMMMMHlNMMMMMHHGl
GNNMMMMMMMHlNMMMMMHHGl
GNMMMMMMMHGlNMMMMMHHGl
GHHMMMMHHGl.GHHMMHHGGl
.GNNMMHGl...GNMMHHGl
.GNNMMHGl...GNMMHHGl
.GnnnNMHl...GnnNNMHl
.GMMHHHGl...GMHHHGGl
.WZZZYYXo...WZZYYXXo
WZZZZYYXXo.WZZZYYYXXo
oooooooooo.oooooooooo
""")),
          ('armr', 25, 41, R("""
......332m
......3332m
.......e332m
........e32m
........e32m
........e32m
.......e432m
......e432m
.....e432m
...ee332m
.e44332m
e44332m
e3322m
.mmmm
"""), (25, 50, 32, 54)),
          ('tuck',),
          ('arml', 11, 41, R("""
..e44
.e443
.e443m
.e43m
.e43m
.e443m
..e443m
...e443m
....ekk3m
.....ekkm3m
......e4433m
.......e4332m
.......e3322m
........mmmm
"""), (18, 49, 24, 54)),
          ('lockl',), ('head',)],
    'E': [('far', 22, 55, R("""
lGHHHGl
lGHHHGl
lHMMNHl
lGHHGGl
WXYYXXo
WXYYYXXo
oooooooo
""")),
          ('torso',),
          ('lap', 16, 50, R("""
GNNNNNMMMMMMMGG
GNNNNNMMMMMMMMMGG
GNNMMMMMMMMMMMMMHGGl
GHMMMMMMMMMMMMMMMHGl
GGHHHHHHHHHHMMMMMHGl
.llllllllllGNNMMMHGl
...........GNNMMHHGl
...........GnnnNMHHl
...........GMMHHHGGl
...........WZZZYYYXXo
...........WZZZZYYYXXo
...........ooooooooooo
""")),
          ('head',), ('tail',),
          ('arm', 18, 40, R("""
.eee
e443m
e443m
e443m
e43m
e43m
e443m
.e443m
..e443mm
...e4433kkee
...mmee33kk44em
.......mmek4332m
.........e33222m
..........mmmmm
"""), (28, 49, 34, 53))],
    'N': [('arml', 13, 41, R("""
.e43
e443
e443m
e43m
e43m
e43m
e443m
.e443m
..e443m
...mmmm
"""), (99, 99, 99, 99)),
          ('armr', 31, 40, R("""
mmm
3332m
33332m
.e432m
..e43m
..e43m
..e43m
.e432m
e432m
332m
mmm
"""), (99, 99, 99, 99)),
          ('torso',),
          ('lap', 16, 50, R("""
.GNNMMMMMlMMMMMHGl
GNNNMMMMMlNMMMMMHGl
GNNMMMMMMlNMMMMMHGl
GNMMMMMMHlMMMMMHHGl
GGHHHHHHGlGHHHHHGGl
.lllllllllllllllll
.GNMMHGl..GNMMHGl
.GnnNMHl..GnnNMHl
.GMHHHGl..GMHHHGl
.WYYXXWo..WYYXXWo
.WZYXXWo..WZYXXWo
.ooooooo..ooooooo
""")),
          ('head',), ('tail',)],
    'W': [('far', 19, 55, R("""
.lGHHHGl
.lGHHHGl
.lHMMNHl
.lGHHGGl
.WXYYXXo
WXYYYXXo
oooooooo
""")),
          ('torso',),
          ('lap', 11, 50, R("""
......GNMMMMMMMMHHHGl
....GGNMMMMMMMMMHHHGl
..GGNMMMMMMMMMMMMHHGl
..GNMMMMMMMMMMMMHHHGl
..GNMMMMMHHHHHHHHHGGl
..GNNMMHHGlllllllllll
..GNNMMHHGl
..GnnnNMHHl
..GMMHHHGGl
..WZZZYYXXo
WWZZZYYYXXo
ooooooooooo
""")),
          ('head',), ('tail',),
          ('arm', 16, 40, R("""
.........eee
........e443m
........e443m
........e443m
.........e43m
.........e43m
........e443m
.......e443m
.....me443m
....e4433m
..ee4433m
.e4433mm
.e4332m
..mmmm
"""), (16, 50, 21, 53))],
}
# in mourning: the cardigan's skirts over the seat; its upper half is the standing one (people_f.DRESS)
SKIRT = {'mae': {'funeral': {
    'S': (10, 49, R("""
...............PP
...............
..OP................PPOI
.OPPq..............qPPPOI
OPPPq..............qPPPPOI
OPPPq..............qPPPPOI
SPPq................qPPPOI
SPOI................qPPOI
IIII................IIII
""")),
    'E': (15, 49, R("""
.OPPPPPPPPq
OPPPPPPPPPPq
OPPPPPPPPPPPPq
OPPPOPPPPPPPPPq
SPPPOPPPPPPPPPPq
OPPPPOPPPPPPPPOI
SPPPPOOPPPOIIII
SPPOIOPPPOI
IIIIIIIIIII
""")),
    'N': (15, 49, R("""
..OSPPPPPPPPPPPOI
.OSPPPPPPPPPPPPPOI
OSPPPPPPPPPPPPPPPOI
OSPPPPPPPPPPPPPPPOI
OSPPPOPPPPPPPOPPPOI
OSPPPOPPPPPPPOPPPOI
OSPPPIPPPPPPPIPPPOI
OSPPOIPPPPPPOIPPPOI
IIIIIIIIIIIIIIIIIII
""")),
    'W': (17, 49, R("""
...qPPPPPPPPOI
..qPPPPPPPPPPOI
qPPPPPPPPPPPPOI
qPPPPPPPPPOPPOI
SPPPPPPPPPOPPOI
.IPPPPPPPOPPPOI
..IIIIOPPOPPPOI
......IPPPIPPOI
......IIIIIIIII
"""))}}}
POSE['mae'] = {
    'hold': {
        'S': (10, 38, R("""
...e44
..e443
..e443m
..e43m
.e443m
.e443m.....ee
.e43m.....e443m
e443meee3ke4432m
e44333333ke3322mm
e44333332k.e432m
.e333222mm..mmmm
..mmmmmm
"""), (19, 43, 25, 48), 'lockl'),
        'E': (18, 37, R("""
.eee
e443m
e443m
e443m
e43m
e43m.......ee
e443m.....e44em
.e443m...ke4432m
.e44433333ke3322m
..e3333332ke432m
...m2222mm.mmmm
....mmmm
"""), (28, 42, 34, 47), 'arm'),
        'N': (31, 37, R("""
mmm
3332m
33332m
.e432m
..e43m
..e43m
..e433m
.e4432m
e4332m
4322m
mmmm
"""), (31, 42, 36, 47), ''),
        'W': (12, 41, R("""
..ee
.e44em
e4432mk
e3322mkk222
.e432mk3322
..mmmm.e2222
.......mmmm
"""), (12, 41, 17, 46), ''),
    },
    'lift': {
        'S': (4, 28, R("""
.eee
e443m
e4432m
e3322m
.e432m
.ekkm
.e43m
.e43m
.e43m......e4
.e43m....ee44
.e43m...e4443
.e43m..e4443m
.e443me4443m
.e4433e443m
..e444433m
...e3333m
....mmmm
"""), (4, 28, 9, 32), 'torso'),
        'E': (18, 30, R("""
...................eee
..................e443m
..................e4432m
..................e3322m
..................e432m
..................ekkm
.................e43m
.eee............e43m
e4443m.........e443m
e44433m.......e443m
.e44433mmm..ee443m
..e4443333344433m
...ee333333333mm
.....mm22222mm
.......mmmmm
"""), (36, 30, 41, 34), 'arm'),
        'N': (31, 28, R("""
.......eee
......e443m
.....e4432m
.....e3322m
......e432m
.......ekkm
.......e43m
.......e43m
mm.....e43m
3332m..e43m
33332m.e43m
.e4432me43m
..e443e443m
...e4e4433m
....e3333m
.....e22m
......mm
"""), (36, 28, 41, 32), ''),
        'W': (5, 30, R("""
..eee
.e443m
e4432m
e3322m
.e432m
..ekkm
...e33m
....e33m
....e332m
.....e332m
......e332mmm
.......e333222
........mm2222
..........mmmm
"""), (5, 30, 10, 34), ''),
    },
    'raise': {
        'S': (4, 20, R("""
.eee
e443m
e4432m
e3322m
.e432m
.ekkm
.e43m
.e43m
.e43m
.e43m
.e43m
.e43m
.e443m
.e4433m
.e44433mm
..e444333mm
...ee443333mm
.....ee443333
.......ee3333
.........mmmm
"""), (4, 20, 9, 24), 'torso'),
        'E': (18, 20, R("""
....................eee
...................e443m
...................e4432m
...................e3322m
...................e432m
...................ekkm
...................e43m
...................e43m
..................e43m
..................e43m
.................e43m
.................e43m
................e443m
................e443m
...............e443m
...............e443m
..............e443m
.eee.........e443m
e4443m......e443m
e44433m...ee443m
.e444333344443m
..e444444433mm
...mm33332mm
.....mmmm
"""), (37, 20, 42, 24), 'arm'),
        'N': (31, 20, R("""
.........eee
........e443m
.......e4432m
.......e3322m
........e432m
.........ekkm
.........e43m
.........e43m
.........e43m
.........e43m
.........e43m
.........e43m
........e443m
.......e4443m
.....ee4443m
...ee44433m
.ee444433m
44443333m
33333mmm
333mm
mmm
"""), (38, 20, 43, 24), ''),
        'W': (5, 20, R("""
..eee
.e443m
e4432m
e3322m
.e432m
..ekkm
..e33m
..e33m
...e33m
...e33m
....e33m
....e33m
.....e33m
.....e33m
......e33mm
......e332m
.......e332m
........e332m
.........e332m
..........e332
...........e33
............mm
"""), (5, 20, 10, 24), ''),
    },
    'give': {
        'S': (10, 38, R("""
...e44
..e443
..e443m
..e43m
.e443m
.e443m...ee.mmmmm
.e4433m..e43e3333m
..e4443mk44432223m
...e4443k44333333m
....eemmke4242423m
.......mme4e4e4e4m
.........e3e3e3e3m
..........m.m.m.m
"""), (19, 43, 27, 50), 'lockl'),
        'E': (18, 37, R("""
.eee
e4443m
e44433m.............ee
.e44433mmm..........e4m
..e44433mmmeeeekk.ee43mmmm
...e444433344433kk33444433m
....ee3333333332kk33333322m
......mm222222mmkke2222mmm
........mmmmmm...mmmmmm
"""), (36, 39, 44, 45), 'arm'),
        'N': (31, 32, R("""
......e.e.e
.....e3434m
.....e44443m
.....e3443m
......ekkm
mmm...e43m
3332m.e43m
33332me43m
.33334433m
..e333333m
...e2222m
....mmmm
"""), (36, 32, 42, 35), ''),
        'W': (2, 39, R("""
......ee
.....e4m
.mmmme34mmmkkeeeee
m3444444333kk333332
.m3333333322kk222222
..mmm2222mmkkmmmmmmm
.....mmmm
"""), (2, 39, 12, 45), ''),
    },
}

# ---- AGNES: the skirt spread over her knees, her hands folded in it as they are when she stands --------------------------------
# Her arms are under the shawl, so a reaching one comes out of it: the shawl over the upper arm, her plum sleeve, the pale cuff, a small hand
SIT['agnes'] = {
    'S': [('neck',),
          ('lap', 13, 53, R("""
..mqqnnnnnnnnnnnnnnnl..
.mhqqqnnnnnnnnnnnnnnnl.
mhqqqnnnnnnmmnnqnnnnnnl
mhqqnnnnnnnmnnqnnnnnnnl
mmmmmmmmmmllllllllllll.
...BDCB.......BDCB.....
..WZYYXo.....WZYYXo....
..WZYYXo.....WZYYXo....
..oooooo.....oooooo....
""")),
          ('body',), ('head',)],
    'E': [('far', 27, 58, R("""
.BCCB..
WXXXWW.
WXXXXWo
ooooooo
""")),
          ('neck',),
          ('lap', 15, 53, R("""
.qqqnnnnnnnnnnnnqnnl...
mhqqnnnnnnnnnnnnnqqnll.
mhqnnnnnnnnnnnnnnnnqnnl
.mmmmmmmmmmmmnnnnnnqnnl
............mmmmlllllll
...............BDCB....
..............WZYYWW...
..............WZZYYXo..
..............ooooooo..
""")),
          ('body',), ('head',)],
    'N': [('head',),
          ('lap', 13, 53, R("""
..mqqnnnnnnnnnnnnnnnl..
.mhqqnnnnnnnnnnnnnnnnl.
mhqqnnnnnnnnnnnnnnnnnnl
mhqnnnnmnnnnnnnmnnnnnnl
.mmmmmmmmmllllllllllll.
....BDCB......BDCB.....
...WYXXWo....WYXXWo....
...WYXXWo....WYXXWo....
...oooooo....oooooo....
""")),
          ('body',)],
    'W': [('far', 15, 58, R("""
..BCCB
.WWXXW
WXXXXW
oooooo
""")),
          ('neck',),
          ('lap', 11, 53, R("""
...mqnnnnnnnnnnnnnnl..
.mqqnnnnnnnnnnnnnnnnl.
mhqqnnnnnnnnnnnnnnnnnl
mhqnqnnnnnnlllllllllll
mmmmmmlllll...........
....BDCB..............
..WWZYXo..............
.WZZYYXo..............
.ooooooo..............
""")),
          ('body',), ('head',)],
}
# her front with the left hand alone in it: her right arm is at work
BODY = {'agnes': {'S': (15, 41, R("""
..c.............a..
.cfdd.........ddda.
cffdd........ddddca
ffdddyyyyyyyyydddca
cfddcyyyyyyyyxfddca
cfdddcyyyyyyxfdddca
cfdddccyuufddddddca
cfddddccuvfddddddca
cfddccfffddddcdddca
cfcffddddddcddddcca
cffddddddaaaaddddca
.acddddar443yxadda.
.maaaaammsssmaaaal.
"""))}}
POSE['agnes'] = {
    'hold': {
        'S': (12, 50, R("""
.......rrr
..mmmyr443s
.mhqqyr4432s
mhqnnxr3322s
mnnnnxr332s
.llllmsss
"""), (18, 50, 23, 55), 'body'),
        'E': (22, 48, R("""
.............rrr
..cccc......r443s
.cfdddammmmyr4432s
.cfdddanhqqxr3322s
..cdddannnnxr332s
...aaammlllmssss
"""), (34, 48, 39, 53), 'body'),
        'N': (31, 47, R("""
.mm
nnnm
nnqnl
nnnnl
nnnl
nll
"""), (31, 48, 36, 53), ''),
        'W': (9, 48, R("""
..rrr
.r443s
r4432smmmm
r3322syqnnn
.r332sxnnnn
..sssmllll
"""), (9, 48, 14, 53), ''),
    },
    'lift': {
        'S': (4, 38, R("""
.rrr
r443s
r4432s
r3322s
.r332s
.myyl
.mhqnl
.mhqnl....ccc
.mhqnl..ccffdd
.mhqnnccfddddd
.mqnncfddddddd
..mnncfdddddd
...maacdddda
.....aaaaaa
"""), (4, 38, 9, 42), 'body'),
        'E': (22, 37, R("""
.................rrr
................r443s
................r4432s
................r3322s
................r332s
...............mmyyl
...............mhqnl
..............mhqnl
.............mhqnl
............mhqnl
...........mhqnl
..cccccc..mhqnl
.cfdddddccqqnl
.cdfdddddanqnl
..cddddddannl
...aaaaaaaml
"""), (38, 37, 43, 41), 'body'),
        'N': (30, 38, R("""
..........rrr
.........r443s
........r4432s
........r3322s
.........r332s
.........myyl
.........mhqnl
..cc.....mhqnl
.dffcc...mhqnl
ddddddcccmqnnl
.dddddddccqnnl
..adddddddnnl
...aaddddaml
.....aaaaa
"""), (38, 38, 43, 42), 'body'),
        'W': (5, 37, R("""
..rrr
.r443s
r4432s
r3322s
.r332s
..myyl
..mqnnl
...mqnnl
....mqnnl
.....mqnnl
......mqnnl
.......mqnnl
........mnnnn
.........mllll
"""), (5, 37, 10, 41), ''),
    },
    'raise': {
        'S': (4, 29, R("""
.rrr
r443s
r4432s
r3322s
.r332s
.myyl
.mhqnl
.mhqnl
.mhqnl
.mhqnl
.mhqnl
.mhqnnl
.mhqnnccc
..mqncffddcc
..mncfddddddd
...acdddddddd
....aacdddddd
......aacddd
........aac
"""), (4, 29, 9, 33), 'body'),
        'E': (22, 28, R("""
..................rrr
.................r443s
.................r4432s
.................r3322s
.................r332s
.................myyl
.................mhqnl
.................mhqnl
.................mhqnl
.................mhqnl
.................mhqnl
.................mhqnl
.................mhqnl
................mhqnl
................mhqnl
...............mhqnnl
..............mhqnnl
............ccmqnnnl
...ccccccccfdcqnnnl
.ccfffffdddddcnnnl
.cfdddddddddddall
..acddddddddaa
....aaaaaaaa
"""), (39, 28, 44, 32), 'body'),
        'N': (30, 29, R("""
..........rrr
.........r443s
........r4432s
........r3322s
.........r332s
.........myyl
.........mhqnl
.........mhqnl
.........mhqnl
.........mhqnl
.........mhqnl
........mhqnnl
......cccqnnnl
....cffddcqnnl
ccccffdddcnnl
dddddddddcal
ddddddddca
dddddcaa
ddcaa
"""), (38, 29, 43, 33), 'body'),
        'W': (5, 28, R("""
..rrr
.r443s
r4432s
r3322s
.r332s
..myyl
..mqnnl
..mqnnl
..mqnnl
..mqnnl
..mqnnl
..mqnnl
..mqnnl
..mqnnnl
...mqnnnl
....mqnnnl
.....mqnnnl
......mqnnnl
.......mqnnnl
........mnnnnn
.........mllnnn
...........llll
"""), (5, 28, 10, 32), ''),
    },
    'give': {
        'S': (12, 49, R("""
.......rr.rrrrr
..mmmmyr4r33333s
.mhhqqyr4433223s
mhqnnnxr4443333ss
.mnnnlxr4242424s
..llll.r4r4r4r4s
........s.s.s.s
"""), (19, 49, 27, 55), 'body'),
        'E': (22, 45, R("""
................r
..cccccc.......r4s
.cfddddcmmmmmrrr43rr
.cdddddanhqqxr334443s
..addddannnnxs233322s
...aaaalllllm.ssssss
"""), (35, 45, 42, 50), 'body'),
        'N': (30, 41, R("""
..........r.r.r
.........r4r4r4s
.........r44433s
.........r433ss
.........myyl
.dffcc...mhqnl
ddddddcccmqnnl
.dddddddccqnnl
..adddddddnnl
...aaddddaml
.....aaaaa
"""), (39, 41, 45, 44), 'body'),
        'W': (7, 45, R("""
....r
...r4s
.rrr43rrmmmmm
r3444433xqqqqq
s2233332xnnnnn
.sssssssmllll
"""), (7, 45, 14, 50), ''),
    },
}
POSE['mae']['lamp'] = {
    'S': (2, 26, R("""
.eee
e443m
e4432m
e3322m
.e432mm
..mmekkm
.....e43m
.....e43m
......e43m
......e43m
......e43m
.......e43m
.......e43m..e4
.......e43m.e443
.......e443e443m
.......e444443m
........e4443m
.........e33m
..........mm
"""), (2, 26, 7, 30), 'torso'),
    'E': (18, 31, R("""
......................eee
.....................e443m
.....................e4432m
.....................e3322m
.....................e432m
...................ekkmmm
.eee..............e43m
e4443m...........e43m
e44433m.........e43m
.e44433mmm.....e43m
..e44433334444443m
...ee3333333333mm
.....mm222222mm
.......mmmmmm
"""), (39, 31, 44, 35), 'arm'),
    'N': (31, 26, R("""
...........eee
..........e443m
.........e4432m
.........e3322m
.........e432m
.......ekkmmm
......e43m
......e43m
.....e43m
.....e43m
.....e43m
m...e43m
32m.e43m
332me43m
4332e443m
.e443443m
..e44433m
...e333m
....mmm
"""), (40, 26, 45, 30), ''),
    'W': (3, 31, R("""
..eee
.e443m
e4432m
e3322m
.e432m
..mmekkm
.....e33m
......e33m
.......e33m
........e33mmmm
.........e333222
..........mm2222
............mmmm
"""), (3, 31, 8, 35), ''),
}
POSE['agnes']['lamp'] = {
    'S': (2, 36, R("""
.rrr
r443s
r4432s
r3322s
.r332ss
..ssmyyl
.....mhqll
......mhqnl..ccc
.......mhqnl.cffd
.......mhqnlccfddd
........mhqnccfdddd
........mqnncfdddd
.........mnncfddd
..........maacddd
............aaaa
"""), (2, 36, 7, 40), 'body'),
    'E': (22, 36, R("""
...................rrr
..................r443s
..................r4432s
..................r3322s
.................rr332s
................myylss
...............mhqnl
..............mhqnl
.............mhqnl
............mhqnl
...........mhqnl
..........mhqnl
..cccccc.mhqnl
.cfdddddccqnnl
.cdfdddddanqnl
..cddddddannl
...aaaaaaaml
"""), (40, 36, 45, 40), 'body'),
    'N': (30, 36, R("""
...........rrr
..........r443s
..........r4432s
..........r3322s
.........rr332s
........myylss
......mmqnl
.....mhqnl
cc...mhqnl
ffcc.mhqnl
ddfcccmqnnl
.ddddddcqnnl
.ddddddacnnl
..adddddanl
...aaaaaal
"""), (40, 36, 45, 40), 'body'),
    'W': (3, 36, R("""
..rrr
.r443s
r4432s
r3322s
.r332ss
..ssmyyl
.....mqnll
......mqnnl
.......mqnnl
........mqnnl
.........mqnnl
..........mqnnl
...........mnnnn
............mnnnn
.............mllll
"""), (3, 36, 8, 40), ''),
}
