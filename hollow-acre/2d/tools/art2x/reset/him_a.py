"""him_a.py: the male player's act pose (sowing, picking up, setting down), typed by hand in his four facings, on his own body and head
(him_f.py). Six frames, the game's slash clip: 0 he stands, 1 he goes down, 2 he is down with the closed hand at the ground, 3 the hand
opens, 4 he comes up, 5 he stands. Side on he goes down on the far knee; toward us and away he squats. The working hand is his left one
facing S and N (as hers), the near one side on. him.py puts the frames together (act_frame) and writes them into rows 16-19.

A frame: ACT[facing][k] = None (the standing figure) or a dict: legs, dy, lean, head as in him_t.py's swings; under and over the arms'
poses in ARMS[facing], drawn before the legs or last (facing N the arms are drawn before the head).
"""

LEGS_AT = {'E': 14, 'W': 14, 'S': 15, 'N': 15}        # the grid's first column; its last row is y 61, the soles' outline
LEGS = {'E': {}, 'W': {}, 'S': {}, 'N': {}}
ARMS = {'E': {}, 'W': {}, 'S': {}, 'N': {}}
LEGS['E']['dip'] = """
......oHHHHHHGGGo.....
.....oNMMMMMMHHGGo....
.....oNNMMMMMMMHHHo...
.....oHNNMMMMMMMHHHo..
....oGHHoNNMMMMMMHHo..
....oGHHGoooNMMMMHHo..
....oGHHGo..oNMMHHo...
...ooGHHo...oZYYXo....
..oWXGHo....oZYYXo....
..oXXXo.....oZYYYXo...
..ooXXXo....oZYYXXo...
....oooo....ooooooo...
"""
LEGS['E']['kneel'] = """
......oHHHHHHHGGGo....
.....oNMMMMMMMMMHHHo..
.....oNNNMMMMMMMMMHHo.
......oGGHoooNMMMMHHo.
..ooo.oGHHGooNMMMHHo..
.oWXXooGHHGooZYYXoo...
.oXXXXHHHHGooZYYYXo...
..ooXXHHHHoooZYYXXo...
....oooooo..ooooooo...
"""
ARMS['E']['down'] = (23, 38, """
oUUTo........
oUTTo........
oTTRo........
oTRRo........
ooooo........
o2222o.......
o44332oo.....
.oo43332ooo..
...oo233433o.
.....oo43322o
.......o3221o
........oooo.
""")
ARMS['E']['ground'] = (23, 38, """
oUUTo........
oUTTTo.......
.oTTTRo......
..oTRRRo.....
..oooooo.....
...o2222o....
...o44332o...
....o44332o..
.....o4332o..
......o4332o.
.......o4332o
.......o3322o
.......o3221o
........oooo.
""")
ARMS['E']['open'] = (23, 38, """
oUUTo.........
oUTTTo........
.oTTTRo.......
..oTRRRo......
..oooooo......
...o2222o.....
...o44332o....
....o44332o...
.....o4332o...
......o4332o..
.......o4332o.
.......o34333o
.......o32222o
........ooooo.
""")
ARMS['E']['up'] = (23, 38, """
oUUTo....
oUTTo....
oTTRo....
oTRRo....
ooooo....
o2222o...
o44332o..
.o44332o.
..o4332o.
...o4332o
...o3322o
...o3221o
....oooo.
""")
LEGS['S']['dip'] = """
..oHHHHHHHHHHGGGo....
..oNMMMMMMHHHHHGo....
.oNNMMMMMMHHHHHGGo...
.oNMMMMMHoNMMHHHGo...
.oNMMMMMHoNMMHHHGo...
.oNMMMMHoooNMHHHGo...
..oNMMHHo.oNMHHGGo...
..oZYYXXo.oZYYXXWo...
..oZYYXXo.oZYYXXWoo..
.oZZYYXXo.oZYYXXXXWo.
.oZYYXXXo.oYYYXXXXWWo
.oooooooo.ooooooooooo
"""
LEGS['S']['squat'] = """
..ooooo......ooooo...
.oNNNMMHoooooNMMMHo..
oNNMMMMHHGGGHNMMMHHo.
oNMMMMMHHGGGHNMMMHHGo
oNMMMMHHGGGGGNMMHHHGo
oHMMMHHGGoooGHMMHHGGo
.oHHHGGoo...ooHHHGGo.
.oZYYXXo.....oZYYXWo.
.oZYYXXXo....oYYXXXWo
.oZZYXXXo....oYYYXXXW
.oooooooo....oooooooo
"""
ARMS['S']['down'] = (30, 40, """
.oTRQo.
.oRRQo.
.oRQQo.
.ooooo.
.o332o.
..o332o
..o332o
..o332o
..o322o
..o322o
..o321o
...ooo.
""")
ARMS['S']['ground'] = (30, 40, """
.oTRQo...
.oRRQQo..
.oRRRQo..
..ooooo..
..o3322o.
...o332o.
...o3322o
....o332o
....o332o
....o322o
...o4332o
...o3321o
....oooo.
""")
ARMS['S']['open'] = (30, 40, """
.oTRQo...
.oRRQQo..
.oRRRQo..
..ooooo..
..o3322o.
...o332o.
...o3322o
....o332o
....o332o
...o4332o
..o44332o
..oo3321o
....oooo.
""")
ARMS['S']['off'] = (11, 40, """
..oUUTo.
.oUUTTo.
.oUTTRo.
.oooooo.
o4332o..
o43332oo
.o44332o
..ooooo.
""")
ARMS['S']['offdip'] = (13, 40, """
oUUTo.
oUTTo.
oTTRo.
ooooo.
o432o.
o432o.
.o432o
.o432o
.o332o
..ooo.
""")
LEGS['N']['dip'] = """
..oHHHHHHHHHHGGGo
..oNMMMMMMHHHHHGo
.oNNMMMMMMHHHHHGo
.oNMMMMMHoNMHHHGo
.oNMMMMMHoNMHHHGo
.oNMMMMHoooNMHHGo
.oNMMMMHo.oNMHHGo
.oZYYYXXo.oZYXXWo
.oZYYYXXo.oZYXXWo
.oZYYYXXo.oZYXXWo
oZZYYXXXo.oYYXWWo
ooooooooo.ooooooo
"""
LEGS['N']['squat'] = """
.oHHHHHHHHHHHGGGGo.
oNMMMMMMMMHHHHHHHGo
oNMMMMMMMMHHHHHHHGo
oNMMMMMMMGHHHHHHHGo
oGNMMMMHHoGHHHHHGGo
.oZGGGGGo.oGGGGGWo.
.oZYYYXXo.oZYXXWo..
.oZYYYXXo.oZYXXWo..
.oooooooo.ooooooo..
"""
ARMS['N']['down'] = (12, 40, """
.oUUTo
.oUTTo
.oTTRo
.ooooo
.o432o
o432o.
o432o.
o432o.
o432o.
o432o.
.ooo..
""")
ARMS['N']['ground'] = (11, 40, """
..oUUTo
..oUTTo
.oUTTRo
.ooooo.
.o432o.
o4332o.
o432o..
o432o..
o4332o.
o3322o.
.oooo..
""")
ARMS['N']['open'] = (9, 40, """
....oUUTo
....oUTTo
...oUTTRo
...ooooo.
...o432o.
..o4332o.
..o432o..
.oo432o..
o44332o..
o33322o..
.ooooo...
""")
ARMS['N']['off'] = (30, 40, """
oTRQo..
oRRQQo.
oRRQQo.
.ooooo.
..o321o
.oo321o
o3321o.
o221o..
.ooo...
""")
ARMS['N']['offdip'] = (30, 40, """
oTRQo.
oRRQo.
oRQQo.
ooooo.
.o321o
.o321o
.o321o
.o322o
.o221o
..ooo.
""")
LEGS['W']['dip'] = """
.....oHHHHHHGGGo......
....oNMMMMMMHHGGo.....
...oNMMMMMMMHHHGo.....
..oNNMMMMMMMHHHGo.....
..oNMMMMMMHHoHHGGo....
..oNMMMMHoooGHHGGo....
...oNMMHHo..oGHHGo....
....oZYYXo...oGHGoo...
....oZYYXo....oGHXWo..
...oZYYYXo.....oXXWo..
...oZYYXXo....oXXWoo..
...ooooooo....oooo....
"""
LEGS['W']['kneel'] = """
....oHHHHHHHGGGo......
..oNMMMMMMMMMHHHo.....
.oNNNMMMMMMMMMHHo.....
.oNMMMMHHoooHGGo......
..oNMMMHHooGHHGo.ooo..
...ooZYYXooGHHGooXXWo.
...oZYYYXooHHHHGXXXXo.
...oZYYXXoooHHHHXXoo..
...ooooooo..oooooo....
"""
ARMS['W']['down'] = (14, 38, """
........oUUTo
........oUTTo
........oTTRo
........oTRRo
........ooooo
.......o2222o
.....oo44332o
..ooo43332oo.
.o433332oo...
o43322oo.....
o3221o.......
.oooo........
""")
ARMS['W']['ground'] = (14, 38, """
........oUUTo
.......oUTTTo
......oTTTRo.
.....oTRRRo..
.....oooooo..
....o2222o...
...o44332o...
..o44332o....
..o4332o.....
.o4332o......
o4332o.......
o3322o.......
o3221o.......
.oooo........
""")
ARMS['W']['open'] = (13, 38, """
.........oUUTo
........oUTTTo
.......oTTTRo.
......oTRRRo..
......oooooo..
.....o2222o...
....o44332o...
...o44332o....
...o4332o.....
..o4332o......
.o4332o.......
o43333o.......
o32221o.......
.ooooo........
""")
ARMS['W']['up'] = (18, 38, """
....oUUTo
....oUTTo
....oTTRo
....oTRRo
....ooooo
...o2222o
..o44332o
.o44332o.
.o4332o..
o4332o...
o3322o...
o3221o...
.oooo....
""")


def _p(legs, dy, lean, head, under, over):
    return {'legs': legs, 'dy': dy, 'lean': lean, 'head': head, 'under': under, 'over': over}


ACT = {
    'E': [None, _p('dip', 4, (2, 1, 0), (2, 0), [], ['down']), _p('kneel', 8, (3, 2, 1), (3, 1), [], ['ground']),
          _p('kneel', 8, (3, 2, 1), (3, 1), [], ['open']), _p('dip', 4, (2, 1, 0), (2, 0), [], ['up']), None],
    'W': [None, _p('dip', 4, (-2, -1, 0), (-2, 0), [], ['down']), _p('kneel', 8, (-3, -2, -1), (-3, 1), [], ['ground']),
          _p('kneel', 8, (-3, -2, -1), (-3, 1), [], ['open']), _p('dip', 4, (-2, -1, 0), (-2, 0), [], ['up']), None],
    'S': [None, _p('dip', 4, (0, 0, 0), (0, 1), [], ['offdip', 'down']), _p('squat', 8, (0, 0, 0), (0, 2), [], ['off', 'ground']),
          _p('squat', 8, (0, 0, 0), (0, 2), [], ['off', 'open']), _p('dip', 4, (0, 0, 0), (0, 1), [], ['offdip', 'down']), None],
    'N': [None, _p('dip', 4, (0, 0, 0), (0, 0), [], ['down', 'offdip']), _p('squat', 7, (0, 0, 0), (0, 0), [], ['ground', 'off']),
          _p('squat', 7, (0, 0, 0), (0, 0), [], ['open', 'off']), _p('dip', 4, (0, 0, 0), (0, 0), [], ['down', 'offdip']), None]}


def act_frame(f, k, hair=None):
    """frame k (0-5) of the act facing f, as him.py's parts"""
    import him as H
    C, HM, s = H.C, H.HM, ACT[f][k]
    if s is None:
        return H.idle(f, 0, hair or H.HAIR)
    dy, (a, b, c) = s['dy'], s['lean']
    body = (HM.BODY[f][0], HM.BODY[f][1], '\n'.join(C.part(HM.BODY[f][2])[:9]))
    arm = lambda n: ('darm', C.part(ARMS[f][n][2]), ARMS[f][n][0] + a, ARMS[f][n][1] + dy)
    legs = C.part(LEGS[f][s['legs']])
    legs, front = [('legs', legs, LEGS_AT[f], 62 - len(legs))], f == 'S' and s['legs'] == 'squat'      # (toward us his knees come up before him)
    seq = [arm(n) for n in s['under']] + (legs if not front else [])
    for name, g, bands in (('body', body, ((0, 5, a), (5, 7, b), (7, 9, c))), ('tee', HM.ITEMS['tee'][f], ((0, 5, a), (5, 7, b), (7, None, c)))):
        seq += [H.cut(name, g, n, dy, r0, r1) for r0, r1, n in bands]
    head = H.head_parts(f, s['head'][0], dy + s['head'][1], hair or H.HAIR)
    over = (legs if front else []) + [arm(n) for n in s['over']]
    return seq + (over + head if f in 'SN' else head + over)
