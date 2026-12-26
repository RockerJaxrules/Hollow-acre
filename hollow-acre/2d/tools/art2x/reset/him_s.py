"""him_s.py: the male player's quiet and story poses, typed by hand on his own body and head (him_f.py), so that no frame of his is
left to the old art: sitting (the sit clip, rows 25-28), the fright (hurt, row 20), the hand at his chest and both hands at his head
(spellcast, rows 21-24) and the push with bare hands (the plain thrust rows 12-15). him.py puts the frames together (pose_frame).

A frame: None (the standing figure) or a dict: legs (a name in LEGS[facing], or 'rest', or ('T', name) of him_t's), dy, lean, head as in
him_t.py; under and over: the arms, drawn before the legs or over the body; top: the arms drawn over his head; face: FACE parts, and
'lids' for shut eyes.
"""
import him_t as HT
import him_r as HR
import him_w as HW

LEGS_AT = {'E': 14, 'W': 14, 'S': 15, 'N': 15}        # the first column; the last row is y 61, the soles' outline
LEGS = {'E': {}, 'W': {}, 'S': {}, 'N': {}}
ARMS = {'E': {}, 'W': {}, 'S': {}, 'N': {}}
FACE = {'E': {}, 'W': {}, 'S': {}, 'N': {}}
LEGS['E']['sit'] = """
......oHHHHHHGGGo........
......oNMMMMMMMMHHHoo....
......oNNMMMMMMMMMHHHo...
.......oMMMMMMMMMMMHHo...
........oGGGGGooNMMHHo...
.........ooooo..oNMMHo...
................oNMHHo...
................oZYYXo...
................oZYYXo...
................oZYYYXo..
................oZYYYYXo.
................oooooooo.
"""
LEGS['W']['sit'] = """
........oHHHHHHHoo.......
....ooNMMMMMMMHHHGo......
...oNMMMMMMMMMMHHHo......
...oNMMMMMMMMMMHHo.......
...oNMMHHooGGGGGo........
...oNMMHo..ooooo.........
...oNMHHo................
...oZYYXo................
...oZYYXo................
..oZYYYXo................
.oZYYYYXo................
.oooooooo................
"""
LEGS['S']['sit'] = """
..oHHHHHHHHHHHGGGo...
.oNNMMMMHHHNMMMHHGo..
.oNMMMMMHHoNMMMHHHGo.
.oNMMMMMHHoNMMMHHHGo.
.oNMMMMHHGoNMMHHHGGo.
.ooGHHHHGooGHHHHGGoo.
..oNMMMHo..oNMHHHGo..
..oZYYXXo..oZYYXXWo..
..oZYYXXo..oZYYXXWo..
.oZYYYXXo..oZYYXXXWo.
.oZYYXXXo..oYYYXXXWo.
.oooooooo..ooooooooo.
"""
LEGS['N']['sit'] = """
.oHHHHHHHHHHHGGGGo.
oNMMMMMMMMHHHHHHHGo
oNMMMMMMMMHHHHHHHGo
oNMMMMMMMGHHHHHHHGo
oGNMMMMHHoGHHHHHGGo
.ooGGGGGo.oGGGGGoo.
..oMMMHHo.oHHHGGo..
..oZYYYXo.oZYXXWo..
..oZYYYXo.oZYXXWo..
..oZYYYXo.oZYXXWo..
.oZZYYXXo.oYYXXWWo.
.oooooooo.oooooooo.
"""
ARMS['E']['lap'] = (23, 38, """
QUUTQ.....
QUTTQ.....
QTTRQ.....
QTRRQ.....
ooooo.....
o2222o....
o43332oo..
.o443332o.
..oo43322o
....o3221o
.....oooo.
""")
ARMS['W']['lap'] = (17, 38, """
.....QUUTQ
.....QUTTQ
.....QTTRQ
.....QTRRQ
.....ooooo
....o2222o
..oo43332o
.o443332o.
o44332oo..
o4322o....
.oooo.....
""")
ARMS['S']['lapR'] = (12, 40, """
.oUUTo...
.oUTTo...
.oTTRo...
.ooooo...
.o4332o..
.o43332o.
..o44332o
...oo432o
.....ooo.
""")
ARMS['S']['lapL'] = (27, 40, """
....oTRQo
....oRRQo
....oRQQo
....ooooo
...o3322o
..o33322o
.o33322o.
.o332oo..
..ooo....
""")
ARMS['N']['lapL'] = (13, 40, """
oUUTo
oUTTo
oTTRo
ooooo
o433o
o432o
.o43o
..ooo
""")
ARMS['N']['lapR'] = (31, 40, """
oTRQo
oRRQo
oRQQo
ooooo
o332o
o322o
o32o.
ooo..
""")
# both hands at his head
ARMS['S']['headR'] = (4, 27, """
.......oooo...
......o4433o..
......o4332o..
.....o4332oo..
....o4432o....
...o4432o.....
..o4432o......
..o4332ooo....
.o4333oUUo....
.o4333oUUUo...
.oo333oUUUToo.
..oo32oUUTTTTo
...ooooUTTTTTo
......oUTTTTTo
......ooTTTTRo
.......ooTTRRo
........oTRRRo
........oooooo
""")
ARMS['S']['headL'] = (30, 27, """
...oooo.......
..o3322o......
..o3322o......
..oo3322o.....
....o3322o....
.....o3322o...
......o3322o..
....ooo3322o..
....oRQo3332o.
...oTRQo3332o.
.ooTRRQo332oo.
oTTRRRQo32oo..
oTTRRRQoooo...
oTTRRRQo......
oTRRRQoo......
oTRRQoo.......
oTRRQo........
oooooo........
""")
ARMS['N']['headL'], ARMS['N']['headR'] = ARMS['S']['headR'], ARMS['S']['headL']
ARMS['E']['head'] = (22, 29, """
.oooo.........
o44332o.......
o44332o.......
oo43332o......
...o4332o.....
....o4332o....
.....o4332o...
......o4332o..
.ooo...o4332o.
QUUTooo.o4332o
QUTTTTToo4332o
QUTTTTRRo3322o
.QTTRRRQo222oo
..oooRRQooooo.
.....ooo......
""")
ARMS['W']['head'] = (14, 29, """
.........oooo.
.......o44332o
.......o44332o
......o44332oo
.....o4332o...
....o4332o....
...o4332o.....
..o4332o......
.o4332o...ooo.
o4332o.oooUUTQ
o4332ooTTTTTRQ
o4322oUTTTTRRQ
oo222oUTTTRRQ.
.oooooTTRooo..
......ooo.....
""")
# the push: the near arm straight out as when he casts (him_t.py), the far one beside it
ARMS['E']['push'], ARMS['W']['push'] = HT.ARM_T['E']['cast'], HT.ARM_T['W']['cast']
ARMS['E']['pushfar'] = (27, 36, """
.............ooo.
ooooo.....ooo221o
RRRRRooooo333221o
RRRRQo3322222111o
RRRQQo2221111oooo
RRQQQoooooooo....
ooooo............
""")
ARMS['W']['pushfar'] = (6, 36, """
.ooo.............
o332ooo.....ooooo
o3322222oooooRRRR
o2222222221oRRRRQ
oooo2221111oRRRQQ
....ooooooooRRQQQ
............ooooo
""")
ARMS['E']['chest'], ARMS['W']['chest'] = HR.ARM_RUN_E['fwd2'], HR.ARM_RUN_W['fwd2']
ARMS['S'].update(chest=HR.ARM_RUN_SL['bust'], out=HT.ARM_T['S']['rodhold'], up=HT.ARM_T['S']['axhigh'], start=HT.ARM_T['S']['axcarry'],
                 clasp=HT.ARM_T['S']['hoeup'], guard=HT.ARM_T['S']['hoetop'], palms=HT.ARM_T['S']['hoehigh'],
                 restR=(HW.ARM_S['R']['mid'][0], 40, HW.ARM_S['R']['mid'][1]))
ARMS['N'].update(chest=HR.ARM_RUN_NL['pump'], restL=(HW.ARM_S['L']['mid'][0], 40, HW.ARM_S['L']['mid'][1]), shortL=HR.ARM_RUN_NL['short'], shortR=HR.ARM_RUN_NR['short'])
# his face in a fright: the eyes a row taller, the mouth open; and shut tight
FACE['S']['gasp'] = [(20, 30, "jj.....jj"), (23, 32, """
3pp3
poop
3pp3
""")]
FACE['S']['wince'] = [(23, 32, """
pppp
2332
""")]


def _p(legs='rest', dy=0, lean=(0, 0, 0), head=(0, 0), under=(), over=(), top=(), face=()):
    return {'legs': legs, 'dy': dy, 'lean': lean, 'head': head, 'under': under, 'over': over, 'top': top, 'face': face}


def _push(s):
    a = dict(under=('pushfar',), over=('push',))
    l = lambda n: (s * n, s * (n // 2), 0)
    ready = _p(('T', 'stance'), over=('chest',))
    return [ready, _p(('T', 'bend1'), 1, l(1), (s, 0), **a), _p(('T', 'bend2'), 2, l(2), (2 * s, 0), **a), _p(('T', 'bend3'), 3, l(2), (3 * s, 0), **a),
            _p(('T', 'bend2'), 2, l(2), (2 * s, 0), **a), _p(('T', 'bend1'), 1, l(1), (s, 0), **a), _p(('T', 'stance'), 0, **a), ready]


def _four(p):
    """a quiet pose's four frames, the last with his eyes shut"""
    return [p, p, p, dict(p, face=('lids',))]


_SN = {'S': {'over': ('palms',)}, 'N': {'over': ('shortL', 'shortR')}}
POSE = {
    'sit': {'E': _four(_p('sit', 5, over=('lap',))), 'W': _four(_p('sit', 5, over=('lap',))),
            'S': _four(_p('sit', 5, over=('lapR', 'lapL'))), 'N': _four(_p('sit', 5, over=('lapL', 'lapR')))},
    'head': {'E': [_p(over=('chest',)), None] + [_p(top=('head',), face=('lids',))] * 5,
             'W': [_p(over=('chest',)), None] + [_p(top=('head',), face=('lids',))] * 5,
             'S': [_p(over=('restR', 'chest')), None] + [_p(top=('headR', 'headL'), face=('lids',))] * 5,
             'N': [_p(over=('chest', 'restL')), None] + [_p(top=('headL', 'headR'))] * 5},
    'hurt': {'S': [_p(over=('start', 'out'), face=('gasp',)), _p(('T', 'tall'), -1, over=('up', 'out'), face=('gasp',)),
                   _p(('T', 'bend2'), 2, over=('clasp',), face=('lids', 'wince')), _p(('T', 'bend3'), 3, head=(0, 1), over=('guard',), face=('lids', 'wince')),
                   _p(over=('clasp',)), None]},
    'push': {'E': _push(1), 'W': _push(-1),
             'S': [_p(('T', 'stance'), **_SN['S'])] + [_p(('T', n), d, **_SN['S']) for n, d in (('bend1', 1), ('bend2', 2), ('bend3', 3), ('bend2', 2), ('bend1', 1))] + [_p(('T', 'stance'), **_SN['S'])] * 2,
             'N': [_p(('T', 'stance'), **_SN['N'])] + [_p(('T', n), d, **_SN['N']) for n, d in (('bend1', 1), ('bend2', 2), ('bend3', 3), ('bend2', 2), ('bend1', 1))] + [_p(('T', 'stance'), **_SN['N'])] * 2}}


def pose_frame(clip, f, k, hair=None):
    """frame k of a pose facing f, as him.py's parts"""
    import him as H
    C, HM, s = H.C, H.HM, POSE[clip][f][k]
    hair = hair or H.HAIR
    if s is None:
        return H.idle(f, 0, hair)
    dy, (a, b, c) = s['dy'], s['lean']

    def arm(n):
        x, y, rows = ARMS[f][n]
        return ('darm', C.part(rows), x + a, y + dy)
    if s['legs'] == 'rest':
        legs = [(i,) + H.part(HM.ITEMS[i][f]) for i in ('boots', 'trousers')]
    else:
        t = isinstance(s['legs'], tuple)
        g = C.part(HT.LEGS_T[f][s['legs'][1]] if t else LEGS[f][s['legs']])
        legs = [('legs', g, (HT.LEGS_T_AT if t else LEGS_AT)[f], 62 - len(g))]
    body = (HM.BODY[f][0], HM.BODY[f][1], '\n'.join(C.part(HM.BODY[f][2])[:9]))
    seq = [arm(n) for n in s['under']] + legs
    for name, g, bands in (('body', body, ((0, 5, a), (5, 7, b), (7, 9, c))), ('tee', HM.ITEMS['tee'][f], ((0, 5, a), (5, 7, b), (7, None, c)))):
        seq += [H.cut(name, g, n, dy, r0, r1) for r0, r1, n in bands]
    hx, hy = s['head'][0], dy + s['head'][1]
    head = H.head_parts(f, hx, hy, hair, blink='lids' in s['face'])
    marks = [('blink', C.part(g), x + hx, y + hy) for n in s['face'] if n != 'lids' for x, y, g in FACE[f][n]]
    if marks:
        i = [p[0] for p in head].index('hair') if hair else len(head)
        head = head[:i] + marks + head[i:]
    return seq + [arm(n) for n in s['over']] + head + [arm(n) for n in s['top']]
