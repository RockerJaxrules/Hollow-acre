#!/usr/bin/env python3
"""hands.py: what the player's hands do with small things (OWNER_QUEUE 186): a book out of the shelf and back, a note taken, read and pocketed, three raps on
a door, the lantern filled. Built like idle.py: joints only, the arms are farm_m.py's (ruler.py: never longer or thicker than their own), him and her from one
table, every garment follows. Things: idle.journal (a book: one model, turned in space), sheet() (the note), flask() (one model, as its icon), the lantern as
it hangs at the hip (src/lantern.js), its lid on a hinge.

A pose: s: farm_m.state (legs, dy, lean, head), l, r: the fists (S, N: the screen's left and right one; E: near and far) or None: at rest;
back, front: things behind the body and before it, {pixel: '#rrggbb'}."""
import functools, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
import core as C
import limb as B
import ruler as Z
import toolmodel as TM
import him_t as HT
import him_a as HA
import him as HI
import farm_m as FM
import farm_her as FH
import idle as I

LINE = I.PAL['o']; hx = lambda c: c if isinstance(c, str) else '#%02x%02x%02x' % tuple(c[:3])
CLIPS = {'book': 'NESW', 'note': 'EW', 'knock': 'N', 'lantern': 'EW'}
SIDE = ['E']          # ('W' while the poses of his other side are made: the same joints and the same things, x' = 49 - x)


# ------------------------------------------------------------------ the things
CLOTHBOUND = {'a': '#14302a', 'b': '#1f4a3c', 'c': '#2f6a52', 'd': '#4f8c6a'}      # a book out of a shelf: the journal's shape in green cloth, no clasp


def coloured(px, over=()):
    p = dict(I.PAL, **dict(over)); return {q: hx(p[c]) for q, c in px.items()}


def tome(f, at, left, right, tilt, page=None, leafs=.5, yaw=0.):
    if f == 'E':
        f, at, left, right, page, leafs, yaw = I.over(SIDE[0], at, left, right, page, leafs, yaw)
    return coloured(I.whole(I.journal(f, at, left, right, tilt=tilt, page=page, leafs=leafs, yaw=yaw, clasp=False)), CLOTHBOUND)


INK, PAPER = '#8a7a68', ('#cdbb94', '#efe3c2', '#fdf6e0')


def sheet(f, at, bend=0., tilt=62., yaw=20., half=False):
    if f == 'E' and SIDE[0] == 'W':
        f, at, yaw = 'W', (49 - at[0], at[1]), -yaw
    return _sheet(f, at, bend, tilt, yaw, half)


@functools.lru_cache(None)
def _sheet(f, at, bend, tilt, yaw, half, w=7.4, h=9.4):
    """the note, held by its lower half: bend: how far its upper half is folded down toward the reader (0 open, 175 folded), half: folded once more"""
    ahead, r = I.FACE[f]; yw = math.radians(yaw); ahead, r = I.mix((math.cos(yw), ahead), (math.sin(yw), r)), I.mix((math.cos(yw), r), (-math.sin(yw), ahead))
    S = TM.Solid(*at); w = w * (.55 if half else 1)
    way = lambda t: I.mix((math.sin(t), (0, 1, 0)), (math.cos(t), ahead)); t = math.radians(tilt); u = way(t)
    S.slab(I.mix((h / 4, u)), r, u, lambda x, y: .5 if abs(x) <= w / 2 and abs(y) <= h / 4 else 0, (-w / 2, w / 2, -h / 4, h / 4), 'low', .16)
    v = way(t + math.radians(bend)); S.slab(I.mix((h / 2, u), (h / 4, v)), r, v, lambda x, y: .5 if abs(x) <= w / 2 and abs(y) <= h / 4 else 0, (-w / 2, w / 2, -h / 4, h / 4), 'high', .16)
    px = {}; cs = S.cells(need=6)
    for p, (k, l, (a, b)) in cs.items():
        px[p] = PAPER[min(2, max(0, int((l + .35) * 2.2)))]
        if bend < 30 and not half and p[1] % 2 == 0 and abs(a) < w / 2 - 1.1 and (k == 'low' or b < h / 4 - 1):
            px[p] = INK if (p[0] + p[1]) % 5 else px[p]
    for q in B.outline(set(px)):
        px[q] = LINE
    return px


FLASK = [(0, 1.9), (.8, 3.0), (2.2, 3.5), (3.6, 3.2), (4.8, 2.0), (5.4, 1.3), (7., 1.3)]          # (up its axis, radius); the cork over it


def flask(at, turn=0., cork=True, grip=4.6):
    return _flask((49 - at[0], at[1]), -turn, cork, grip) if SIDE[0] == 'W' else _flask(at, turn, cork, grip)


@functools.lru_cache(None)
def _flask(at, turn, cork, grip):
    """the oil flask with the point `grip` up its axis in the hand at `at`, turned to the right by `turn` degrees -> ({pixel: colour}, its mouth)"""
    t = math.radians(turn); d = (math.sin(t), math.cos(t), 0); S = TM.Solid(*at); P = lambda h: tuple(c * (h - grip) for c in d)
    for (a, ra), (b, rb) in zip(FLASK, FLASK[1:]):
        S.tube(P(a), P(b), ra, rb, 'neck' if a >= 4.8 else 'oil')
    if cork:
        S.tube(P(7.), P(8.7), 1.5, 1.5, 'cork')
    R = {'oil': ('#7c400e', '#c87a18', '#f0a42c', '#ffd66e'), 'neck': ('#46545a', '#73858a', '#a9b8b6', '#d5e0da'), 'cork': ('#5c3820', '#8a5a32', '#ab7644', '#c89058')}
    px = {p: R[k][min(3, max(0, int((l + .55) * 2.7)))] for p, (k, l, _) in S.cells(need=7, love=('cork', 'neck')).items()}
    for q in B.outline(set(px)):
        px[q] = LINE
    m = TM.scr(P(7.4)); return px, (at[0] + m[0], at[1] + m[1])


LAMP = ('...k...', '..k.k..', '..kbk..', '.kbBbk.', 'kbBBBbk', 'kgfFfgk', 'kgFWFgk', 'kgfFfgk', 'kgffegk', 'kbBBBbk', '.kbbbk.', '..kkk..')     # (src/lantern.js)
LIT = dict(k='#24160c', b='#8a6428', B='#c8a050', g='#e8b860', f='#ff9a2a', F='#ffd060', W='#fff6d0', e='#c86a18')
DARK = dict(k='#24160c', b='#6a4c22', B='#9a7c44', g='#3c4048', f='#4a4c54', F='#585a62', W='#6a6c74', e='#44464e')
LOW = dict(DARK, f='#a85a1c', F='#ff9a2a', W='#ffd060', e='#7a4416', g='#5a4a38')        # the wick just caught


def lamp(x, y, pal=DARK, lid=0):
    if SIDE[0] == 'W':
        return {(49 - a, b): c for (a, b), c in _lamp(x, y, pal, lid).items()} if lid else _lamp(49 - x, y, pal, 0)
    return _lamp(x, y, pal, lid)


def _lamp(x, y, pal, lid):
    """the lantern, its top (the bail) at the middle x, y; lid: 1 half up on its hinge, 2 laid open to the right -> {pixel: colour}"""
    px = {}; x -= 3
    put = lambda rows, a, b: px.update({(a + i, b + j): pal[c] for j, r in enumerate(rows) for i, c in enumerate(r) if c != '.'})
    if not lid:
        put(LAMP, x, y); return px
    put(LAMP[5:], x, y + 5); put(('kbkkkbk',), x, y + 4)
    if lid == 1:
        put(('....kk.', '...kbbk', '.k.kbBk', 'k.kbBBk', '.kkbBbk', '...kbk.', '....k..'), x + 2, y - 2)
    else:
        put(('kk...', 'bbkk.', 'BBbk.', 'BBBbk', 'BBbk.', 'bbkk.', 'kk...'), x + 7, y + 4); put(('kk.', 'k.k', 'kk.'), x + 11, y + 6)
    return px


def stream(a, y1, k):
    """oil: one thin thread straight down from the mouth"""
    x, y0 = round(a[0]), round(a[1]) + 1
    return {(x, y): ('#ffd66e', '#f0a42c', '#c87a18')[(y + k * 2) % 3] for y in range(y0, y1 + 1)}


# ------------------------------------------------------------------ the poses
_s = lambda legs='stand', dy=0, head=(0, 0), lean=(0, 0, 0), bow=0, eyes=None: dict(FM.state(legs, dy, head, lean, bow), eyes=eyes)
REST = dict(l=None, r=None)
SLOT = (38, 33)          # (him and her facing the shelf: the middle of the book's back in its row)


def book(who):
    him = who == 'him'; up = (38.4, 33.6) if him else (38.0, 33.4); st = _s(head=(0, 0))
    spine = lambda x, y: tome('N', (x, y), -86, -90, 86.)
    N = [dict(s=st, l=None, r=(36.6, 38.4), slot=1),                                       # the hand on its way up
         dict(s=st, l=None, r=up, slot=1),                                                 # at its back
         dict(s=st, l=None, r=(up[0], up[1] + 1.6), front=spine(SLOT[0], SLOT[1] + 2)),    # it comes out
         dict(s=st, l=None, r=(36.8, 39.6), front=spine(37.4, 39.6))]                      # down with it
    look = lambda bend, **k: _s(head=bend, eyes='down', **k)
    X, Y = I.SPOT[who]['E']; E = [dict(s=look((1, 1)), l=(X - 5.8, Y + 1.7), r=None, front=tome('E', (X - 3.4, Y + .6), 4, 0, 84., leafs=1, yaw=88))]
    S = []
    for q in I.POSE[who]['journal']['S'][1:7]:
        b = q['book']; S.append(dict(s=q['s'], l=q['l'], r=q['r'], front=tome('S', b[0], b[1], b[2], I.TILT['S'], b[3], b[4], b[5])))
    return {'N': N, 'E': E, 'S': S}


TOP = 45                 # (the table's top: the row its near edge starts on)


def note(who):
    him = who == 'him'; x = 0 if him else -.4
    hold, off = (32.4 + x, 46.0), (34.6 + x, 42.6)
    down = lambda **k: _s(head=(1, 1), eyes='down', **k)
    at = (35.6 + x, 45.8)
    return {'E': [
        dict(s=_s(head=(1, 1), lean=(1, 1, 0), eyes='down'), l=(33.0, 43.0), r=None, lies=1),                       # reaching
        dict(s=_s(head=(2, 1), lean=(2, 1, 0), eyes='down'), l=(35.6, 43.6), r=None, lies=1),                       # on it
        dict(s=down(), l=(33.4 + x, 43.8), r=None, front=sheet('E', (35.2 + x, 43.4), 174, 66., -40., half=True)),       # up with it
        dict(s=down(), l=hold, r=off, front=sheet('E', at, 150, 66., -40.)),                                          # both hands: it falls open
        dict(s=down(), l=hold, r=off, front=sheet('E', at, 70, 66., -40.)),
        dict(s=down(), l=hold, r=off, front=sheet('E', at, 0, 66., -40.)),                                            # he reads
        dict(s=_s(head=(1, 1), eyes='shut'), l=hold, r=off, front=sheet('E', at, 0, 66., -40.)),
        dict(s=_s(head=(0, 1), eyes='down'), l=(25.8 + x, 48.4), r=None, front=sheet('E', (25.8 + x, 46.6), 174, 80., -70., half=True)),      # to the pocket
        dict(s=_s(head=(0, 0)), l=(24.6 + x, 48.6), r=None)]}


def knock(who):
    him = who == 'him'; a = (37.6, 32.6) if him else (38.8, 32.8)
    st = lambda **k: _s(lean=(1, 0, 0), head=k.pop('head', (1, 0)), **k)
    return {'N': [dict(s=st(), l=None, r=(37.8, 38.6)),                                    # his weight on one foot, the arm comes up
                  dict(s=st(), l=None, r=(a[0] + 1.4, a[1] + 2.0)),                         # drawn back: the fist a little lower and nearer
                  dict(s=st(), l=None, r=(a[0] - .8, a[1] - 1.4)),                         # the knuckles on the wood
                  dict(s=_s(head=(0, -1)), l=None, r=None)]}                               # he waits and looks up


def lantern(who):
    him = who == 'him'
    dip = _s('dip', 4, (2, 0), (2, 1, 0), eyes='down') if him else _s('dip', 3, (2, 0), (2, 1, 0), eyes='down')
    d_ = 8 if him else 7; kn = lambda far=0: _s('kneel', d_, (3 + far, 1 if far >= 0 else 0), (3 + far, 2 + far, 1 + far // 2), eyes='down')
    G = (39, 51) if him else (39, 50); rest = (34.0, 53.6) if him else (33.8, 52.6); belt = (27.4, 55.4) if him else (26.8, 54.6)
    q = []; k = lambda l, front, r=rest, far=0, **e: q.append(dict(s=kn(far), l=l, r=r, front=front, **e))
    A = lambda *ds: {p: c for d in ds for p, c in d.items()}
    st = (30.6, 47.0) if him else (30.4, 46.8)
    dp = (34.0, 49.0) if him else (33.6, 48.6)
    q.append(dict(s=_s(), l=st, r=None, front=lamp(round(st[0]), round(st[1]) + 1)))                                       # 0 dark, in the hand
    q.append(dict(s=dip, l=dp, r=None, front=lamp(round(dp[0]), round(dp[1]) + 1)))                                        # 1 down with it
    k((38.8, 50.4) if him else (38.8, 49.6), lamp(*G), far=2)                                                                     # 2 on the ground
    k((39.2, 49.0) if him else (39.0, 48.4), lamp(*G, lid=1), far=2)                                                              # 3 the lid up
    k(belt, A(flask((belt[0], belt[1] + .4), 0, grip=5.4)[0], lamp(*G, lid=2)), far=-1)                                              # 4 the flask from the belt
    f1, f2 = ((35.4, 52.2), (37.8, 46.2)) if him else ((35.4, 51.2), (37.6, 45.2))
    k(f1, A(flask((f1[0] + 2.0, f1[1] - 1.2), 4, grip=2.8)[0], lamp(*G, lid=2)), r=f2, far=-1)                                                      # 5 the cork out
    t = (35.0, 50.6) if him else (35.0, 49.7)          # (under his chin: higher it looked as if he drank; lower the thread of oil was too short to see)
    fl, m = flask((t[0] + 1.4, t[1] - 2.2), 66, False, 3.); k(t, A(fl, lamp(*G, lid=2)), far=-1)                                              # 6 tilted
    fl, m = flask((t[0] + 1.4, t[1] - 2.2), 104, False, 3.)
    for i in range(3):                                                                                                     # 7 8 9 it runs
        k(t, A(lamp(*G, lid=2), stream(m, G[1] + 4, i), fl), far=-1)
    k((38.8, 50.4) if him else (38.8, 49.6), lamp(*G), far=2, glow=0)                                                             # 10 the lid down
    k((36.0, 54.6) if him else (36.0, 53.8), lamp(*G, pal=LOW), far=2, glow=1)                                                    # 11 the wick
    k((34.0, 52.6) if him else (33.8, 51.8), lamp(*G, pal=LIT), glow=2)                                                    # 12 it burns
    q.append(dict(s=dip, l=dp, r=None, front=lamp(round(dp[0]), round(dp[1]) + 1, pal=LIT), glow=3))                       # 13
    q.append(dict(s=_s(), l=st, r=None, front=lamp(round(st[0]), round(st[1]) + 1, pal=LIT), glow=3))                      # 14
    return {'E': q}


def poses(who):
    P = {'book': book(who), 'note': note(who), 'knock': knock(who), 'lantern': lantern(who)}; SIDE[0] = 'W'
    try:
        for c, fn in (('book', book), ('note', note), ('lantern', lantern)):
            P[c]['W'] = [I.turned(q) for q in fn(who)['E']]
    finally:
        SIDE[0] = 'E'
    return P


POSE = {w: poses(w) for w in ('him', 'her')}


@functools.lru_cache(None)
def frames(who, clip, f):
    """[(state, near arm or left, far arm or right, None, things behind, things before, {})] as farm_m.frames gives them"""
    M = FM if who == 'him' else FH.FM; out = []; lim = (10 if who == 'him' else 11) - .25
    for n, q in enumerate(POSE[who][clip][f]):
        s = q['s']; dx, dy = s['lean'][0], s['dy'] + s['bow']; H = []
        for i, h in enumerate((q['l'], q['r'])):
            if not h:
                H.append(None); continue
            sh = M.ARMS['E' if f == 'W' else f][i]; sh = ((49 - sh[0] if f == 'W' else sh[0]) + dx, sh[1] + dy); d = math.dist(sh, h)
            if d > lim + 1.7:
                raise ValueError('%s %s %s %d: out of reach, %.1f px of %.1f' % (who, clip, f, n, d, lim))
            if d > lim:
                h = tuple(u + (v - u) * lim / d for u, v in zip(sh, h))
            if f in 'EW':
                draw = lambda p, i=i, sh=sh: M.reach(sh, p, (0, 1), short=.9, **({'far': True} if i else {'soft': M.tee(f, dx, dy)}))
            else:
                draw = lambda p, i=i: M.hands(f, s, *((p, None) if not i else (None, p)))[i]
            H.append(I.true(who, h, draw, f in 'EW' and i == 1))
        a, b = H; own = set(a[0]) if a else set()
        if b and f == 'S':
            own |= set(b[0])
        if b and f == 'N':
            own |= set(b[0])
        out.append((s, a, b, None, q.get('back', {}), {p: c for p, c in q.get('front', {}).items() if p not in own}, {}))
    return out


# ------------------------------------------------------------------ his
def use(T):
    for f in 'EW':
        T.LEGS_T[f].update({k: HA.LEGS[f][k] for k in ('dip', 'kneel')})
    for clip, fs in CLIPS.items():
        for f in fs:
            out = []
            for k, r in enumerate(frames('him', clip, f)):
                s, a, b = r[:3]; nm = 'farm_%s_%d' % (clip, k); s = dict(s, off=None, far=None, near=nm); dx, dy = s['lean'][0], s['dy'] + s['bow']
                if a:
                    FM.pose(T.ARM_T, f, nm, a, dx, dy)
                if f in 'EW':
                    if b:
                        FM.pose(T.FAR_T, f, nm + '_far', b, dx, dy); s['far'] = nm + '_far'
                    if not a:
                        s['near'] = 'stand'
                else:
                    if b:
                        FM.pose(T.ARM_T, f, nm + '_r', b, dx, dy)
                    s.update(near=nm + '_r' if b else nm if a else 'stand', off=nm if a and b else 'right' if a else 'mid')
                s['tool'] = FM.entry({}, {}, {}, 'back', (24, 60)); out.append(s)
            T.SWING.setdefault(clip, {})[f] = out
    old = T.tool_frame

    def tool_frame(tool, f, k, hair=None):
        seq = old(tool, f, k, hair)
        if tool in CLIPS:           # (the soles stay on their row)
            seq = [(p[0], p[1], p[2], 62 - len(p[1])) if p[0] == 'legs' and len(p) == 4 and T.SWING[tool][f][k]['legs'] in ('dip', 'kneel') else p for p in seq]
        return seq
    T.tool_frame = tool_frame


# ------------------------------------------------------------------ hers: one knee down. Trousers and boots, a skirt over boots, the apron over the thigh
FH.KNEE[3] = (50, 52, 55)
KN = {'legs': (14, 53, """
......oHHHHHHGGGo.....
.....oNMMMMMMMMHHGo...
.....oNNMMMMMMMMMHHo..
......oGGHoooZZYYXo...
..oo..oGHHGooZYYYXo...
.oYXooWXHHGooZYYXo....
.oXXXXXXXXWooZYYXoo...
..ooXXXXXWWooZYYYXXo..
....ooooooo..ooooooo..
"""), 'skirt': (14, 52, """
.......oooooooooo.....
......oNNMMNMMMMHGo...
.....oNMMHMNMMMMHGGo..
....oNMMHMMMNMMMMHGGo.
...oNMMHMMMMNMMMMMHGo.
...oNMHMMMMMMNMMMMHGo.
..oNNNNoNNNNNoNNNNNGo.
..oooooooooooooooooo..
"""), 'apron': (18, 53, """
.ooutttttttttso.
outo.rttttttttso
.oro..rrutttttso
..o....orrutttso
.........oorrrro
""")}


def _kn(name, f, keep=None):
    x, y, g = KN[name]; ch = FH.put(FH.blank(), C.part(g), x, y)
    if f == 'W':
        ch = np.concatenate([np.full((ch.shape[0], 2), '.', ch.dtype), ch[:, :1:-1]], 1)          # (x' = 49 - x)
    if keep:
        own = np.isin(ch, list(keep)); near = np.zeros_like(own)
        for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            near |= np.roll(own, (a, b), (0, 1))
        ch = np.where(own | (ch == 'o') & near, ch, '.')
    return ch


_low, _cloth, _layers, _FR, _cut = FH.low, FH.cloth, FH.layers, FH.FR, FH.cut
FH.low = lambda ch, s: FH.blank() if s['legs'] == 'kneel' else _low(ch, s)


def cloth(iid, f, s):
    if s['legs'] != 'kneel' or iid not in ('boots', 'trousers', 'skirt', 'apron', 'shorts'):
        return _cloth(iid, f, s)
    ch = _kn('legs', f, 'WXYZ') if iid == 'boots' else _kn('legs', f, 'GHMN') if iid in ('trousers', 'shorts') else _kn(iid, f)
    if iid in ('trousers', 'shorts'):
        for r, x, y in FH.bands(*FH.torso('trousers', f), s):
            FH.put(ch, [q for j, q in enumerate(r) if y + j < 53], x, y)
    return ch


FH.cloth = cloth
FH.FR = lambda clip, f: frames('her', clip, f) if clip in CLIPS else _FR(clip, f)
for _c, _fs in CLIPS.items():
    FH.FM.PLAN[_c] = {f: [dict() for _ in POSE['her'][_c][f]] for f in _fs}
_LOOKS = list(FH.LOOKS)


@functools.lru_cache(None)
def layers(clip, f, k):
    if clip in CLIPS and FH.FR(clip, f)[k][0]['legs'] == 'kneel':
        FH.LOOKS[:] = [l for l in _LOOKS if 'shorts' not in l]
        try:
            L = _layers(clip, f, k)
            for look in FH.LOOKS:               # (kneeling, a gap of a pixel between her arm and her thigh lies lower than farm_her.py looks)
                for x, y in FH.hole(FH.stacked(clip, f, k, look, L)[1] > 0):
                    if y < 50 + FH.FR(clip, f)[k][0]['dy']:
                        L['base'][y, x] = 'o'
            return L
        finally:
            FH.LOOKS[:] = _LOOKS
    return _layers(clip, f, k)


@functools.lru_cache(None)
def cut(clip, f, k):
    out = _cut(clip, f, k)
    if clip not in CLIPS:
        return out
    s, a, b = FH.FR(clip, f)[k][:3]; hx_, hy = s['head']; hy += s['dy']
    if s['legs'] == 'dip':
        out['skirt'][51, 32 if f == 'E' else 17] = 'o'            # (between her knee and the hem)
    if f == 'N' and b:
        for x, y in FH.fore(b):
            if x >= 33 and 0 <= x < 48 and out['base'][y, x] != '.':
                out['mask'][y, x] = True
    if f in 'SN' and (a is None or b is None) and not s['dy']:          # (her other arm as she stands)
        st = _cut('can', f, 0); dx = s['lean'][0]
        for i in out:
            if i != 'mask':
                for no, box in ((a is None, slice(0, 24 if b else 48)), (b is None, slice(24 if a else 0, 48))):
                    if no:
                        v = np.roll(st[i], dx, 1); out[i][38:, box] = v[38:, box]
    if s.get('eyes') and f in 'SEW':
        for x, y, g in I.EYES['her'][s['eyes']][f]:
            for j, r in enumerate(C.part(g)):
                for i, c in enumerate(r):
                    if c != '.' and not out['mask'][y + j + hy, x + i + hx_]:
                        out['base'][y + j + hy, x + i + hx_] = c
    return out


FH.layers, FH.cut = layers, cut
# his lowered eyes (idle.py draws them for its own clips and asks only for 'eyes')
use(HT)
