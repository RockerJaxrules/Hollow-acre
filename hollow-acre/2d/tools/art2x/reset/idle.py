#!/usr/bin/env python3
"""idle.py: what the player does with his own hands when nobody asks anything of him (OWNER_QUEUE 180): the breath, a small movement now and then, the
journal while the menu is open. Him and her from one table of joints: the arms are farm_m.py's (reach: never longer or thicker than their own, ruler.py),
in every garment that has the new sheets (him_clothes_m.py, farm_her.py). Nothing here is a second arm, nothing a second drawing of a side.

  CHIN   he rubs his chin; HAIR she strokes a lock back. (A wipe of the brow is not to be had: from the shoulder to the brow it is 13 px, an arm is 10.)
  JOURNAL one model (journal()), turned in space, seen by toolmodel.py's camera, so it is the same book from every side.
  breath  no drawing at all: a frame's rows, the head and then the shoulders a pixel lower (`settle`); the game does the same with two or three copies.
"""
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
import him_f as HM
import him_w as HW
import farm_m as FM
import farm_her as FH

# ------------------------------------------------------------------ the journal: px (32 to a metre, taken half as large again, as the tools are)
WIDE, TALL = 6.9, 9.0            # one half: from the spine to the edge, from foot to head
COVER, LEAF = .75, 1.5           # how thick a cover is; all its pages together
LEATHER = ('#2c0d14', '#4f1720', '#722430', '#9c464c')         # dark oxblood; its clasp brass
PAPER = ('#c9b48a', '#eadcb6', '#fbf3d9')
PAL = {'o': HM.PAL['o'], 'a': LEATHER[0], 'b': LEATHER[1], 'c': LEATHER[2], 'd': LEATHER[3], 'p': PAPER[0], 'q': PAPER[1], 'w': PAPER[2], 'y': '#e0ac3e', 'z': '#9a6a24'}
FACE = {'E': ((1, 0, 0), (0, 0, 1)), 'W': ((-1, 0, 0), (0, 0, -1)), 'S': ((0, 0, 1), (-1, 0, 0)), 'N': ((0, 0, -1), (1, 0, 0))}      # (straight ahead, to the right)


def mix(*vs):
    return tuple(sum(k * v[i] for k, v in vs) for i in range(3))


@functools.lru_cache(None)
def journal(f, at, left, right, tilt=78., page=None, leafs=.5, yaw=0., clasp=True, lift=0.):
    """the book with its spine's middle at `at` (the frame's px): left, right: the angle of each half from the reader's right (closed: both 0, open: 150 and 30);
    tilt: how upright; page: the angle of a leaf on its way over; leafs: how much of the pages lies on the right; yaw: turned
    round its spine to his right -> {pixel: letter}"""
    ahead, r = FACE[f]; yw = math.radians(yaw); ahead, r = mix((math.cos(yw), ahead), (math.sin(yw), r)), mix((math.cos(yw), r), (-math.sin(yw), ahead)); t = math.radians(tilt); up = (0, 1, 0)
    s = mix((math.sin(t), up), (math.cos(t), ahead)); n = mix((math.cos(t), up), (-math.sin(t), ahead))
    S = TM.Solid(*at); way = lambda a: mix((math.cos(a), r), (math.sin(a), n))
    aR, aL = math.radians(right), math.radians(left); shut = left - right < 30
    for a, g, thick in ((aR, 1, LEAF * (1 if shut else leafs)), (aL, -1, 0 if shut else LEAF * (1 - leafs))):
        c = way(a); m = mix((-math.sin(a) * g, r), (math.cos(a) * g, n))          # (m: the side the pages are on)
        if shut and g < 0:
            m = tuple(-v for v in m); off = LEAF + COVER * 1.5
        else:
            off = COVER / 2
        o = mix((off, m), (0, s)) if not shut else mix((off - (LEAF + 2 * COVER) / 2, mix((-math.sin(aR), r), (math.cos(aR), n))))
        S.slab(o, c, s, lambda x, y: COVER if 0 <= x <= WIDE and abs(y) <= TALL / 2 else 0, (0, WIDE, -TALL / 2, TALL / 2), 'cover', .16)
        if thick:
            k = mix((off + COVER / 2 + thick / 2 - ((LEAF + 2 * COVER) / 2 if shut else 0), m if not shut else mix((-math.sin(aR), r), (math.cos(aR), n))))
            x0 = .2 if shut else max(.2, (off + COVER / 2 + thick / 2) / math.tan(math.radians((left - right) / 2)))      # (the leaves begin where the two halves leave them room)
            S.slab(k, c, s, lambda x, y: thick if x0 <= x <= WIDE - .5 and abs(y) <= TALL / 2 - .3 else 0, (0, WIDE, -TALL / 2, TALL / 2), 'paper', .16)
    if clasp and not shut:            # open: the clasp hangs at the edge of the back cover, its catch sits at the edge of the front one
        for a, g, w in ((aR, 1, 2.1), (aL, -1, .8)):
            c = way(a); m = mix((-math.sin(a) * g, r), (math.cos(a) * g, n))
            S.slab(mix((-COVER / 2 - .1, m), (WIDE - w + .3, c), (.9, s)), c, s, lambda x, y: .4 if abs(x) <= w and abs(y) <= 1.1 else 0, (-2, 2, -2, 2), 'clasp', .16)
    if shut:        # the back, and the brass clasp at the edge
        c, m = way(aR), mix((-math.sin(aR), r), (math.cos(aR), n))
        S.slab((0, 0, 0), m, s, lambda x, y: COVER if abs(x) <= LEAF / 2 + COVER and abs(y) <= TALL / 2 else 0, (-2, 2, -TALL / 2, TALL / 2), 'cover', .16)
        if clasp:
            S.slab(mix((WIDE, c), (.9, s)), m, s, lambda x, y: .7 if abs(x) <= LEAF / 2 + COVER + .3 and abs(y) <= 1 else 0, (-2, 2, -1, 1), 'clasp', .16)
        for g in (1, -1) if clasp else ():
            S.slab(mix((g * ((LEAF + 2 * COVER) / 2 + .1), m), (WIDE - 1, c), (.9, s)), c, s, lambda x, y: .4 if abs(x) <= 1.3 and abs(y) <= 1.1 else 0, (-2, 2, -2, 2), 'clasp', .16)
    if page is not None:
        a = math.radians(page); S.slab(mix((COVER + LEAF / 2, n), (lift, s)), way(a), s, lambda x, y: .5 if 0 <= x <= WIDE - .6 and abs(y) <= TALL / 2 - .3 else 0, (0, WIDE, -TALL / 2, TALL / 2), 'paper', .16)
    cs = S.cells(need=7, love=('paper', 'clasp', 'plate', 'band')); px = {}
    for p, (k, l, _) in cs.items():
        px[p] = 'y' if k in ('clasp', 'plate') else 'a' if k == 'band' else 'pqw'[min(2, max(0, int((l + .35) * 2.2)))] if k == 'paper' else 'abcd'[min(3, max(0, int((l + .62) * 2.7)))]
    for q in B.outline(set(px)):
        px[q] = 'o'
    return px


def over(f, at, left, right, page=None, leafs=.5, yaw=0.):
    """the same book from his other side (W out of E, x' = 49 - x): the arguments of `journal`"""
    return ('W', (49 - at[0], at[1]), 180 - right, 180 - left, None if page is None else 180 - page, 1 - leafs, -yaw) if f == 'W' else (f, at, left, right, page, leafs, yaw)


def on(f, at, a, x, y, tilt=78.):
    """where a point of the open book is on the screen: x along the half at angle a, y up along the spine"""
    ahead, r = FACE[f]; t = math.radians(tilt)
    s = mix((math.sin(t), (0, 1, 0)), (math.cos(t), ahead)); n = mix((math.cos(t), (0, 1, 0)), (-math.sin(t), ahead)); a = math.radians(a)
    q = TM.scr(mix((x * math.cos(a), r), (x * math.sin(a), n), (y, s))); return at[0] + q[0], at[1] + q[1]


# ------------------------------------------------------------------ the poses: hands in the frame's px; l, r: the screen's left and right hand (E: near, far)
S0 = FM.state('stand', 0)
_s = lambda head=(0, 0), **k: dict(FM.state('stand', 0, head), **k)
# book: (spine's middle, left, right, page, leafs, yaw)
OPEN, TILT = {'S': (150, 30), 'E': (122, 58)}, {'S': 70., 'E': 84.}        # (from the side half shut toward him: a cover, over it the pages' edges)
SPOT = {'him': {'S': (24.4, 45.0), 'E': (36.8, 44.9)}, 'her': {'S': (24.2, 45.0), 'E': (36.4, 44.9)}}
LEAF_AT = {'S': (48, 88, 126), 'E': (66, 90, 114)}          # a leaf on its way over; toward us the hands lie still meanwhile; from the side the near hand takes the leaf by its top corner


def held(who, f, side, p):
    """the hand at p, or as near to it as his arm goes (1.6 px off at most, else the build stops)"""
    a = (FM if who == 'him' else FH.FM).ARMS[f][side]; d = math.dist(a, p); lim = (10 if who == 'him' else 11) - .3
    if d > lim + 1.6:
        raise ValueError('%s %s: the book is out of reach: %.1f px' % (who, f, d))
    return p if d <= lim else tuple(u + (v - u) * lim / d for u, v in zip(a, p))


def poses(who):
    him = who == 'him'; J = {}
    for f in 'SE':
        bent = (0, 1) if f == 'S' else (1, 1); low = lambda bent=bent, **k: dict(s=_s(bent, eyes='down'), **k)
        X, Y = SPOT[who][f]; P = lambda a, x, y, at=(X, Y): on(f, at, a, x, y, TILT[f])
        if f == 'S':
            hold, off = (X - 7.4, Y + 1.8), (X + 7.4, Y + 1.8); shut, half = ((X + 2.6, Y + .4), 0), ((X + 1.6, Y), 0)
            both = [((X - 5.2, Y + 2.2), 0), ((X - 6.0, Y + 2.2), (X + 5.0, Y + .6))]
        else:
            hold, off = (X - 5.7, Y + 1.9), P(122, 4.4, -3.6); shut, half = ((X - 3.4, Y + .6), 88), ((X - 1.6, Y + .4), 40)
            both = [((X - 5.8, Y + 1.7), None), ((X - 5.7, Y + 1.9), P(122, 3, -1, half[0]))]
        J[f] = [dict(s=_s((0, 0)), l=((18.2, 46.6) if f == 'S' else (21.4, 46.8)), wl=(-1, 0), r=None),                         # the hand at the pocket
                low(l=both[0][0], r=None, wl=((-1, 1) if f == 'S' else (0, 1)), book=(shut[0], 4, 0, None, 1, shut[1])),            # shut, in the hand that took it
                low(l=both[1][0], r=both[1][1], book=(half[0], 100, 20, None, .8, half[1]))]                                        # the cover goes over
        J[f] += [low(l=hold, r=off, book=((X, Y), *OPEN[f], v, .5, 0)) for v in (None,) + LEAF_AT[f]]                                 # reading, a leaf
        if f == 'E':         # (from the side a leaf hardly shows: he lifts it by its corner, the hand goes over with it)
            for q, (hx_, hy_), lift in zip(J[f][4:7], ((X - 2.2, Y - 2.6), (X - 3.8, Y - 3.4), (X - 5.0, Y - 1.4)), (1.6, 2.6, 1.6)):
                q.update(l=(hx_, hy_), lift=lift)
        J[f] += [dict(J[f][3], s=_s(bent, eyes='shut'))]                                                                          # a blink over the page
    if him:         # he rubs his chin
        G = {'S': [dict(s=_s((0, 0)), l=(18.6, 42.6), wl=(-1, 1), r=None),
                   dict(s=_s((0, 0)), l=(20.6, 36.2), wl=(-1, 1), r=None, top=1),
                   dict(s=_s((0, 0)), l=(22.0, 36.8), wl=(-1, 1), r=None, top=1)],
             'E': [dict(s=_s((0, 0)), l=(30.6, 42.6), wl=(1, 1), r=None),
                   dict(s=_s((0, 0)), l=(30.4, 36.0), wl=(1, 1), r=None, short=.8),
                   dict(s=_s((0, 0)), l=(31.4, 36.6), wl=(1, 1), r=None, short=.8)]}
    else:           # she strokes a lock back
        G = {'S': [dict(s=_s((0, 0)), l=(17.8, 41.6), wl=(-1, 1), r=None),
                   dict(s=_s((-1, 0)), l=(14.6, 31.6), wl=(-1, .6), r=None, raise_=1),
                   dict(s=_s((-1, 0), eyes='shut'), l=(11.4, 34.2), wl=(-1, .6), r=None, raise_=1)],
             'E': [dict(s=_s((0, 0)), l=(29.0, 39.0), wl=(1, 1), r=None, short=.8),
                   dict(s=_s((0, 0)), l=(25.4, 32.2), wl=(1, .6), r=None, raise_=.5, short=.72),
                   dict(s=_s((0, 0), eyes='shut'), l=(22.0, 34.4), wl=(1, .6), r=None, raise_=.5, short=.6)]}
    for f in 'SE':
        for q in J[f][1:]:
            q.update(l=held(who, f, 0, q['l']), r=q['r'] and held(who, f, 1, q['r']))
    for D in (J, G):          # (his other side: the same joints, x' = 49 - x)
        D['W'] = [turned(q) for q in D['E']]
    return {'journal': J, 'small': G}


def turned(q):
    m = lambda p: p and (49 - p[0], p[1]); s = q['s']; w = q.get('wl', (0, 1))
    return dict(q, l=m(q['l']), r=m(q['r']), wl=(-w[0], w[1]), s=dict(s, head=(-s['head'][0], s['head'][1]), lean=tuple(-v for v in s['lean'])))


POSE = {w: poses(w) for w in ('him', 'her')}
OWN = ('journal', 'small')


NUDGE = sorted(((i * .3, j * .3) for i in range(-4, 5) for j in range(-4, 5)), key=lambda p: p[0] ** 2 + p[1] ** 2)


def true(who, hand, draw, far=False):
    """the arm to the place nearest to `hand` (1.7 px at most) where it is neither longer nor thicker than his own by the ruler"""
    for dx, dy in NUDGE:
        try:
            a = draw((hand[0] + dx, hand[1] + dy))
        except ValueError:
            continue
        g = B.rows_of(a[0])[2].strip('\n').split('\n') if who == 'him' else B.rows_of(FH.sleeve(a, 'roll', far))[2].strip('\n').split('\n')
        if not Z.over(C.part('\n' + '\n'.join(g) + '\n') if who == 'him' else g, who):
            return a
    raise ValueError('%s: no arm of his own to %s' % (who, hand))


def whole(px):
    """without the crumbs of the book that look out beside a hand"""
    left, out = set(px), {}
    while left:
        todo, one = [left.pop()], set()
        while todo:
            x, y = todo.pop(); one.add((x, y))
            for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if q in left:
                    left.discard(q); todo.append(q)
        if len(one) > 12:
            out.update({p: px[p] for p in one})
    return out


@functools.lru_cache(None)
def frames(who, clip, f):
    """[(state, near arm or left, far arm or right, None, book behind, book before, {})] as farm_m.frames gives them"""
    M = FM if who == 'him' else FH.FM; out = []
    for q in POSE[who][clip][f]:
        s = q['s']; (lx, ly), (rx, ry) = M.ARMS[f] if f != 'W' else [(49 - x, y) for x, y in M.ARMS['E']]; k = q.get('raise_', 0); soft = M.tee(f, 0, 0, 0)
        if f == 'S' and q['r']:
            a, b = (true(who, h, lambda p, i=i: M.hands(f, s, *((p, q['r']) if not i else (q['l'], p)))[i]) for i, h in enumerate((q['l'], q['r'])))
        elif f == 'S':
            a, b = true(who, q['l'], lambda p: M.reach((lx, ly - k), p, q['wl'], 4., .9, soft=soft, flow=f)), None
        else:
            a = true(who, q['l'], lambda p: M.reach((lx, ly - k), p, q.get('wl', (0, 1)), short=q.get('short', .9), soft=soft))
            b = true(who, q['r'], lambda p: M.reach((rx, ry), p, (0, 1), short=.9, far=True), True) if q['r'] else None
        own = set(a[0]) | (set(b[0]) if b and f == 'S' else set())           # (side on the far hand holds it from behind)
        px = {}
        if 'book' in q:
            g, at, left, right, page, leafs, yaw = over(f, *q['book']); px = journal(g, at, left, right, tilt=TILT['E' if f == 'W' else f], page=page, leafs=leafs, yaw=yaw, lift=q.get('lift', 0.))
        out.append((s, a, b, None, {}, whole({p: c for p, c in px.items() if p not in own}), {}))
    return out


# ------------------------------------------------------------------ his: rows for him_t.py's tables, so that him_clothes_m.py dresses them like a swing
def use(T):
    for clip in OWN:
        for f in 'SEW':
            out = []
            for k, r in enumerate(frames('him', clip, f)):
                s, a, b = r[:3]; nm = 'farm_%s_%d' % (clip, k); s = dict(s, off=None, far=None, near=nm, top=POSE['him'][clip][f][k].get('top'))
                FM.pose(T.ARM_T, f, nm, a)
                if f in 'EW' and b:
                    FM.pose(T.FAR_T, f, nm + '_far', b); s['far'] = nm + '_far'
                if f == 'S':
                    if b:
                        FM.pose(T.ARM_T, f, nm + '_r', b); s['near'], s['off'] = nm + '_r', nm
                    else:
                        s['off'] = 'right'
                s['tool'] = FM.entry({}, r[5], {}, 'back', (24, 60)); out.append(s)
            T.SWING.setdefault(clip, {})[f] = out
    old = T.tool_frame

    def tool_frame(tool, f, k, hair=None):
        seq = old(tool, f, k, hair); s = T.SWING[tool][f][k]; e = s.get('eyes')
        if s.get('top'):
            i = max(n for n, p in enumerate(seq) if p[0] == 'darm'); seq.append(seq.pop(i))
        if e:
            i = [p[0] for p in seq].index('brows'); hx, hy = s['head'][0], s['head'][1] + s['dy']
            seq = seq[:i] + [('blink', C.part(g), x + hx, y + hy) for x, y, g in EYES['him'][e][f]] + seq[i:]
        return seq
    T.tool_frame = tool_frame


def her_blink(f):
    """what of her standing face her blink changes, as a piece"""
    a, b = FH.GM.base_layer('idle_' + f), FH.GM.base_layer('idle_%s_3' % f); ys, xs = np.nonzero(a != b); y, x = ys.min(), xs.min()
    return int(x), int(y), '\n'.join(''.join(b[j, i] if a[j, i] != b[j, i] else '.' for i in range(x, xs.max() + 1)) for j in range(y, ys.max() + 1))


# the eyes, lowered to the page and shut (the lid is his skin, the lashes a row lower)
EYES = {'him': {'down': {'S': [(19, 27, '\n3333...3333\noooo...oooo\nwiiw...wiiw\n')], 'E': [(28, 27, '\n333\nooo\nwij\n')], 'W': [(19, 27, '\n333\nooo\njiw\n')]}, 'shut': {f: [HW.BLINK[f]] for f in 'SEW'}},
        'her': {'down': {'S': [(17, 27, '\n33333...33333\n.oooo...oooo.\n.wiiw...wiiw.\n')], 'E': [(28, 27, '\n333\nooo\nwij\n')], 'W': [(19, 27, '\n333\nooo\njiw\n')]}, 'shut': {f: [her_blink(f)] for f in 'SEW'}}}


# ------------------------------------------------------------------ hers: farm_her.py draws them as it draws a swing
_FR = FH.FR
FH.FR = lambda clip, f: frames('her', clip, f) if clip in OWN else _FR(clip, f)
for _c in OWN:
    FH.FM.PLAN[_c] = {f: [dict() for _ in POSE['her'][_c][f]] for f in POSE['her'][_c]}
_cut = FH.cut.__wrapped__


@functools.lru_cache(None)
def cut(clip, f, k):
    out = _cut(clip, f, k)
    if clip not in OWN:
        return out
    s, a, b = FH.FR(clip, f)[k][:3]; hx, hy = s['head']
    if f == 'S' and b is None:          # (her other arm as she stands)
        st = _cut('can', f, 0)
        for i in out:
            if i != 'mask':
                out[i][37:, 24:] = st[i][37:, 24:]
    if s.get('eyes'):
        for x, y, g in EYES['her'][s['eyes']][f]:
            for j, r in enumerate(C.part(g)):
                for i, c in enumerate(r):
                    if c != '.' and not out['mask'][y + j + hy, x + i + hx]:
                        out['base'][y + j + hy, x + i + hx] = c
    return out


FH.cut = cut


# ------------------------------------------------------------------ the breath
def settle(a, stage, waist=43, neck=36):
    """a finished frame as he breathes out: 1 the head a pixel lower (the neck's row gone), 2 the shoulders and the chest with it (a row over the waist gone)"""
    o = a.copy()
    if stage:
        n = neck if stage == 1 else waist; o[1:n + 1] = a[:n]; o[0] = 0
    return o


use(HT)
