"""farm_m.py: his five tools, in four facings (OWNER_QUEUE 142, 148, 150, 151): the tool works on the square in front of him.

Frame coordinates are the sheet's: 48 wide, his soles on row 60, his anchor on column 24; the tool may reach past the frame on every side
(him_t.CELL). A swing has two poses of the body and no more: A, both fists together under the chin, the tool over a shoulder; B, both
fists at the belly, elbows bent. The hoe, the axe and the pick, frame by frame: 0 standing, 1 A, 2 B with the tool still behind his head, 3 the
blow, an arc in the blade's greys and no tool, 4 the arc's end, 5 the head in the ground (the wood, the stone), held, 6 the tug, 7 standing. The
can: 0 and 7 standing, 1 held level by the handle in one hand, the other arm at rest, 2-5 the pour, 6 level again. The rod (src/toolfx.js
rodFrame): 1-3 A, further back as the cast gathers, 4 the cast, 5-6 the fish pulling, 0 and 7 held at the belly: the rod does the reaching.
Head, hair and feet stay as they stand but for a pixel of shift.

  - The tools are toolmodel.py's: one model each, turned in space. Here only how it is held: G the near hand on the screen, `grip` how far from
    the handle's butt it holds, `el` and `az` the handle's way. No tool is drawn here; model_faults() measures every frame against its model.
  - No arm is ever longer than his own (ruler.py): a hand out of reach stops the build. All reach comes from the tool.
  - His arms are drawn here from their joints (limb.py), in the sheet's letters, lit from the upper left. Facing N both hands are before him,
    hidden; his elbows show at his ribs. No pixel of an arm may leave his 48 columns. Side on W is E mirrored about his axis (x' = 49 - x).
  - STAND: his feet from the square's middle, px, worked out from where the model lands. The game walks him there first (src/sh1.js shFarm). MS:
    the frames' times. HIT: when the square changes, ms into the swing. POUR: the rose's mouth; the water goes from it to the square's middle
    (src/sh1.js shPour), FLOW ms after the start and how long.
  - WHO: the same swings in her hands (farm_her.py loads this file a second time with WHO = 'her'): her shoulders, her arms, her top.
him_t.py takes the tables (use), him.py draws them into the sheets and body_m.json carries STAND, MS, HIT, POUR and FLOW to the game."""
import functools, math
import numpy as np
import limb as B
import ruler as Z
import toolmodel as TM
import tools_f as TF
import him_f as HM
import him_w as HW

WHO = globals().get('WHO', 'him')
# where the shoulders are (E: the near and the far one; S, N: the screen's left and right one); an arm's own radii: sleeve, forearm, fist
ARMS = {'him': {'E': ((25, 39.5), (28, 40)), 'S': ((15, 40), (33, 40)), 'N': ((15, 40), (33, 40))},
        'her': {'E': ((24.5, 39.5), (28, 40)), 'S': ((16, 40), (32, 40)), 'N': ((16, 40), (32, 40))}}[WHO]
THICK = {'him': {}, 'her': dict(rs=1.6, rf=1.3, fist=1.9)}[WHO]
TOP = {'him': HM.ITEMS['tee'], 'her': globals().get('HER_TOP')}[WHO]
TOOLS = ('hoe', 'can', 'axe', 'axe_low', 'axe_tall', 'pick', 'pick_low', 'rod', 'rod_low', 'rod_tall')       # the swings whose sheets are cut from here (axe, pick: what lies on the ground)
MS = {'hoe': [0, 133, 67, 50, 67, 83, 167, 60], 'axe': [0, 167, 117, 50, 33, 267, 133, 60], 'pick': [0, 183, 83, 50, 50, 117, 133, 60], 'can': [0, 240, 150, 150, 150, 150, 60, 0]}
MS.update(axe_low=MS['axe'], axe_tall=[0, 167, 117, 50, 33, 267, 133, 60], pick_low=MS['pick'])
FLOW = [240, 600]        # the can's water: when it starts, how long it runs, ms
HIT = {t: sum(m[:4]) for t, m in MS.items()}         # (the axe and the pick: as the head goes in; the hoe: the square turns while it is pulled; the
HIT.update(hoe=sum(MS['hoe'][:6]) + 50, can=560)     # can: the water is down 110 ms into the pour, the soil dark 210 after)
OVER = [3, 4, 5, 6]     # (axe and pick facing S: the frames whose tool is drawn over the thing he strikes)
CELL = {'hoe': (96, 86), 'can': (64, 86), **{a + b: (96, 86) for a in ('axe', 'pick', 'rod') for b in ('', '_low', '_tall')}}       # a tool's own cell (w, h): her 48 in the middle
LIP = """
.o..........o.
odoooooooooodo
odccfffffffcdo
.oddcccccccdo.
..oooooooooo..
"""
TRAIL = """
.oooooooooo.
offfffffuffo
offuffffffuo
odcfffuffcdo
oddccccccddo
.oooooooooo.
"""
CL, CLT, CLS = TF._CL, TF._CLT, TF._CLS


def put(*what):
    """pieces (grid, x, y) or pixels, one over the other -> {(x, y): letter}"""
    px = {}
    for w in what:
        px.update(w if isinstance(w, dict) else B.stamp({}, *w))
    return px


def tee(f, dx=0, dy=0, bow=0):
    x0, y0, g = TOP[f]
    return {(x0 + dx + i, y0 + dy + j + (bow if j < 5 else 0)) for j, r in enumerate(g.strip('\n').split('\n')) for i, c in enumerate(r) if c != '.'}


def state(legs, dy, head=(0, 0), lean=(0, 0, 0), bow=0):
    """bow: how far the shoulders come down over the waist (px)"""
    return dict(legs=legs, dy=dy, lean=lean, head=head, bow=bow)


# ------------------------------------------------------------------ how the tools are held
A_E, B_E = ('stand', 0, (-1, 0), (-1, 0, 0)), ('stand', 0, (1, 0), (1, 1, 0))
BODY, NOD = state('stand', 0), state('stand', 0, (0, 1))


def sweep(pts, u0=0., u1=1., thick=5.5, inner=1):
    """the blow: a broad arc through pts in the blade's greys, thin at both ends, its light half outside (inner: the side of the curve its
    middle lies on), and within it a thin stroke in the haft's brown; the part u0..u1 of it"""
    P = [pts[0]] + list(pts) + [pts[-1]]; C = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        for i in range(40):
            t = i / 40
            C.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    run = [0.]
    for p, q in zip(C, C[1:]):
        run.append(run[-1] + math.dist(p, q))
    px = {}
    A = np.array(C[1:-1]); X, Y = A[:, 0], A[:, 1]
    for x in range(int(X.min()) - 9, int(X.max()) + 10):
        near = ((np.arange(int(Y.min()) - 9, int(Y.max()) + 10)[:, None] - Y) ** 2 + (X - x) ** 2).argmin(1) + 1
        for y, i in enumerate(near.tolist(), int(Y.min()) - 9):
            u = run[i] / run[-1]
            tx, ty = C[i + 1][0] - C[i - 1][0], C[i + 1][1] - C[i - 1][1]; n = math.hypot(tx, ty) or 1
            along = abs((x - C[i][0]) * tx + (y - C[i][1]) * ty) / n
            d = inner * (tx * (y - C[i][1]) - ty * (x - C[i][0])) / n           # how far inside the curve
            w = thick * min(1., (max(0., math.sin(math.pi * u)) * 1.15)) ** .8
            if not u0 <= u <= u1 or along > 1.2:
                continue
            if -.5 <= d <= w - .5:
                px[(x, y)] = 'q' if w < 2 else 'l' if d < w * .55 else 'p'
            elif .22 < u < .86 and w + 1.2 <= d <= w + 1.2 + 1.7 * math.sin(math.pi * (u - .22) / .64):
                px[(x, y)] = 'M'
    n4 = lambda x, y: ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))
    return {p: c for p, c in px.items() if any(q in px for q in n4(*p))}


def arm(*a, **k):
    """(an arm's pixels, its fist's, the arm in a long sleeve's)"""
    k = dict(THICK, **k)
    return B.limb(*a, **k) + (B.limb(*a, long=True, **k)[0] if WHO == 'him' else dict(k, pts=a[0]),)


def reach(sh, hand, way, sleeve=4., short=1., **k):
    """an arm from its shoulder to its fist, the elbow where his own arm's lengths put it"""
    e = Z.bend(sh, hand, way, WHO, short)
    return arm([sh, e, hand], sleeve, **k)


@functools.lru_cache(None)
def tool_at(tool, f, G, el, az=0, grip=8, sag=0., roll=0.):
    return TM.can(f, G, -el, az) if tool == 'can' else TM.draw(of(tool), f, G, el, az, grip, sag, roll)


of = lambda clip: clip.split('_')[0]           # the tool of a swing: 'axe_tall' -> 'axe'


def side(tool, f, q):
    """(the body's state, near arm, far arm or None, the tool, back, front, smear) of one side-on frame, all in frame px. q: b: legs, dy, head, lean of
    chest, waist and hem; G, el, az, grip: the tool; F: how far on the far fist holds; cut: the last row of the tool over the ground"""
    W = f == 'W'
    m = (lambda p: (49 - p[0], p[1])) if W else (lambda p: p)
    legs, dy, hd, lean = q['b']
    s = state(legs, dy, (-hd[0], hd[1]) if W else hd, tuple(-v for v in lean) if W else lean)
    fx = lambda L: put(*[(g, 50 - x - max(map(len, g.split('\n'))) if W else x, y) for g, x, y in L])
    d = look(tool, f, q)
    near = reach(m((ARMS['E'][0][0] + lean[0], ARMS['E'][0][1] + dy)), m(q['G']), (0, 1), short=.9, soft=tee(f, s['lean'][0], dy))
    far = reach(m((ARMS['E'][1][0] + lean[0], 40 + dy)), d['at'](q['F']), (0, 1), short=.9, far=True) if 'F' in q else None
    t = {} if 'arc' in q and q['arc'][0] == 0 and tool != 'rod' else {p: c for p, c in d['px'].items() if p[1] <= q.get('cut', 999)}
    own = set(near[0]) | (set(far[1]) if far else set())
    front = {p: c for p, c in t.items() if p not in own}
    back = fx(q.get('under', []))
    if 'behind' in q:       # (over his far shoulder: behind his head)
        back, front = front, {}
    front.update(fx(q.get('fx', [])))
    return s, near, far, d, back, front, q.get('arc')


def hands(f, s, l, r, hang=False):
    """the arms of a frame facing S or N from the middles of the two fists (l the screen's left one; None: that arm hangs at rest), elbows down at
    the ribs. Facing N the forearms go before his chest: what they pass behind is left out here (hang: not an arm held out at his side)"""
    a, dy, w0 = s['lean'][0], s['dy'], s['bow']
    body = tee(f, a, dy, w0) | {(x, y) for x in range(16 + a, 33 + a) for y in range(46 + dy, 62)} if f == 'N' else None
    return tuple(h and reach((x + a, 40 + dy + w0), h, (w, 1.2), 4. if f == 'S' else 6., .9, soft=tee(f, a, dy, w0), gone=None if hang else body, flow=f) for x, h, w in ((ARMS[f][0][0], l, -1), (ARMS[f][1][0], r, 1)))


def back_of(s):
    """his back facing away, from the line of his shoulders down"""
    a, dy = s['lean'][0], s['dy']; T = tee('N', a, dy, s['bow']); top = {x: min(p[1] for p in T if p[0] == x) for x in {p[0] for p in T}}
    return {(x, y) for x, t in top.items() for y in range(t, 62)}


def held(tool, f, q):
    """(the tool of a two-handed frame facing S or N, the hands swapped?): the grip as near G as lets both hands hold it within their arms' own length"""
    s = q['s']; h = TM.scr(TM.axes(f, q['el'], q.get('az', 0))[0]); L, R = ((x + s['lean'][0], 40 + s['dy']) for x in (ARMS[f][0][0], ARMS[f][1][0])); best = None
    for i in range(-9, 10):
        for j in range(-9, 10):
            G = (q['G'][0] + i * .3, q['G'][1] + j * .3); H = (G[0] + h[0] * q['F'], G[1] + h[1] * q['F'])
            for sw, (l, r) in enumerate(((G, H), (H, G))):
                c = (abs(i) + abs(j), sw, G)
                if (best is None or c < best) and math.dist(l, L) <= 9.98 and math.dist(r, R) <= 9.98:
                    best = c
    return tool_at(tool, f, best[2], q['el'], q.get('az', 0), q.get('grip', 8), q.get('sag', 0)), best[1]


def look(tool, f, q):
    """the tool alone of a frame"""
    if f in 'EW' or tool == 'can':
        G = (49 - q['G'][0], q['G'][1]) if f == 'W' else q['G']
        return tool_at(tool, f, G, q['el'], q.get('az', 0), q.get('grip', 8), q.get('sag', 0))
    return held(tool, f, q)[0]


def eyes(s):
    """his eyes and brows facing us, with a pixel round them"""
    dx, dy = s['head'][0], s['head'][1] + s['dy']
    return {(x + dx, y + dy) for x in range(18, 31) for y in range(25, 32)}


def front(tool, f, q):
    """the same for a frame facing S or N. q: s the body's state; G, el, az, grip the tool; F: how far on the other fist holds (none: one hand);
    lift: over the shoulder; fx, under: what flies and what lies (S before him, N beyond him)"""
    s = q['s']
    if tool == 'can':
        d = tool_at(tool, f, q['G'], q['el'], q['az']); an = hands(f, s, *((q['G'], None) if f == 'S' else (None, q['G'])), hang=True)
    else:
        d, sw = held(tool, f, q); at = (d['G'], d['at'](q['F'])); an = hands(f, s, *at[::-1 if sw else 1])
    t = {} if 'arc' in q and q['arc'][0] == 0 and tool != 'rod' else {p: c for p, c in d['px'].items() if p[1] <= q.get('cut', 999)}
    hide = {p for a in an if a for p in a[0]}
    if f == 'N' and tool != 'can':      # (both hands are before his chest: his back hides the tool up to the line of his shoulders)
        hide = hide | back_of(s) if q.get('lift') else set()
        hide |= {p for p in t if p[0] < 24} if not q.get('lift') else set()        # (nor does the butt look out at his other side)
    t = {p: c for p, c in t.items() if p not in hide}
    low, up = put(*q.get('under', [])), put(*q.get('fx', []))
    ahead = f == 'S' or q.get('lift') or tool == 'can'
    back, fr = ({**low, **up, **t}, {}) if not ahead else ({}, {**low, **t, **up}) if f == 'S' else (low, {**t, **up})
    return s, an[0], an[1], d, back, fr, q.get('arc')


# ------------------------------------------------------------------ the swings (OWNER_QUEUE 152)
# One motion in space for each row of the table of what is struck, seen from his four sides (W is E mirrored, as all of him is). at: the near hand
# before him, to his right, above the ground (px; his shoulders are 23.8 up, his belt 14); el, az: where the handle points, up from level and from
# straight ahead to his right; roll: the edge from below (0) to his left (90); grip: the near hand from the butt; far: the other one along the handle;
# knee, bow: how far knees and back give way (bow under 0: he leans back, shrug: his shoulders up); twist: his shoulders to his left; turn: how far he
# stands turned to the thing in a facing, lift: the handle's angle there, E: what is his own in that facing (his body is only drawn from four sides). up: his right hand at his cheek, the elbow out, the left one coming
# across. Frames: 1 lifted, 2 wound up, 3 on the way (the head a smear), 4 it lands, 5 it holds, 6 loose
_N = lambda E=0, S=0, N=0: {'E': E, 'S': S, 'N': N}
_lift = dict(at=(6, 3, 24), el=48, az=62, turn=_N(E=-40), grip=8, far=-4)
_top = dict(at=(1, 8.6, 38), el=132, az=-44, turn=_N(E=34), grip=11, far=-8, up=1, bow=-1, shrug=2, E=dict(el=202, grip=7, far=-4))
_way = dict(at=(8, 1, 23), el=45, az=60, turn=_N(E=-35), grip=6, far=-3, bow=1)
_low = dict(at=(9, -1, 14), el=10, az=-28, turn=_N(E=18, N=-16), grip=3, far=3, knee=1, bow=2)
_flat = dict(_low, at=(9, -1, 14.6), el=-24, grip=6, far=-3, knee=2)
_rock = dict(_low, at=(9, -1, 17), el=0, knee=0)
_side = dict(at=(6, 0, 15.5), el=3, lift=_N(E=9), az=-22, turn=_N(E=46, N=-14), roll=90, grip=4, far=3, knee=1, bow=1, twist=1)
_hoe = dict(at=(9, 0, 14.6), el=-26, az=-24, turn=_N(E=18, N=-26), grip=9, far=-4, knee=1, bow=2)
_m = lambda q, **k: dict(q, **k)
SWING = {
    # lifted no higher than his shoulder and before him, chopped into the far half of the square, pulled 5 px towards him
    'hoe': [dict(at=(6, 1, 18), el=22, az=40, turn=_N(E=-26, N=20), grip=8, far=-4), dict(at=(4, 1, 22), el=48, az=46, turn=_N(E=-30, N=24), grip=6, far=-4, bow=-1),
            dict(at=(7, 0, 18), el=14, az=14, turn=_N(E=-10, N=-34), grip=8, far=-4, bow=1), _hoe, _hoe, _m(_hoe, at=(4, 0, 14.6), bow=1)],
    # both hands up beside his head, straight down: into the wood it sticks, then he works it loose
    'axe': [_lift, _top, _way, _flat, _flat, _m(_flat, at=(7, -1, 15), el=-16, bow=1)],
    'axe_low': [_lift, _top, _way, _low, _low, _m(_low, at=(7, 0, 15), el=17, bow=1)],
    # level from his right side at the hip: hips, shoulders, hands, the edge flat into the side of the trunk that faces him
    'axe_tall': [dict(at=(4, 3, 16), el=14, az=88, turn=_N(E=56), lift=_N(E=16), roll=90, grip=7, far=-4, bow=0, twist=-1, E=dict(roll=40)), dict(at=(3, 4, 17), el=16, az=112, turn=_N(E=56), lift=_N(E=10), roll=90, grip=6, far=-4, bow=-1, twist=-2, E=dict(roll=40)),
                 dict(at=(5, 2, 16), el=8, az=62, turn=_N(E=12), lift=_N(E=14), roll=90, grip=5, far=3, bow=0), _side, _side, _m(_side, at=(4, 1, 15.5), az=-10, bow=0, twist=0)],
    # one point leads, the stone throws it back
    'pick': [_m(_lift, el=24, az=70), _top, _way, _flat, _m(_flat, el=-12), _m(_flat, at=(8, 0, 15), el=-9, bow=1)],
    'pick_low': [_m(_lift, el=24, az=70), _top, _way, _rock, _m(_rock, el=12), _m(_rock, at=(8, 0, 17.5), el=14, bow=1)],
}
if WHO == 'her':          # (her shoulders are a pixel closer together: facing us the stone throws the pick back as far as his)
    SWING['pick'][4]['S'], SWING['pick_low'][4]['S'] = dict(el=4), dict(el=18)
AX = {'E': 26, 'S': 24, 'N': 24}            # the column of his own middle


def scr(f, p):
    """a point before him, to his right, above the ground -> the screen's (E, S, N)"""
    F, R, U = p; x, z = {'E': (F, R), 'S': (-R, F), 'N': (R, -F)}[f]
    return AX[f] + x, 60 - TM.CAM[0] * U + TM.CAM[1] * z


def blow(tool):
    """the eight frames of a swing in every facing"""
    out = {}
    for f in 'ESNW':
        L = [None]; g = 'E' if f == 'W' else f
        for q in SWING[tool]:
            q = dict(q, **q.get(g, {})); v = q.get('turn', {}).get(g, 0); a, (F, R, U) = math.radians(v), q['at']
            q = dict(q, az=q['az'] + v, el=q['el'] + q.get('lift', {}).get(g, 0), at=(F * math.cos(a) - R * math.sin(a), R * math.cos(a) + F * math.sin(a), U))
            kn, bow, tw = q.get('knee', 0), q.get('bow', 0), q.get('twist', 0); w = max(0, bow)
            s = dict(E=lambda: state('stance', kn, (bow + (kn > 1), w // 2), (bow, bow // 2 if bow > 0 else 0, 0), w // 2),
                     S=lambda: state('stance', kn, (tw, w), (tw, 0, 0), w), N=lambda: state('stance', kn, (-tw, w // 2), (-tw, 0, 0), 0))[g]()
            if q.get('up'):
                s.update(bow=-q['shrug'], over=1, head=(s['head'][0] + {'S': 2, 'N': -2, 'E': 1}[g], s['head'][1]))
            s['legs'] = ('stance', 'bend1', 'bend2')[kn]
            if f == 'W':
                s.update(head=(-s['head'][0], s['head'][1]), lean=tuple(-v for v in s['lean']))
            L.append(dict(s=s, at=scr(g, q['at']), el=q['el'], az=q.get('az', 0) * (-1 if f == 'S' else 1), R=q.get('az', 0), roll=q.get('roll', 0), grip=q['grip'], F=q['far'], p=q['at'], up=q.get('up', 0)))
        out[f] = L + [None]
    return out


def shoulders(f, q):
    """his two shoulders in a frame (E: near, far; S, N: the screen's left and right one). With both hands up his body turns: the left one comes in"""
    s = q['s']; a, b = ((x + s['lean'][0], y + s['dy'] + s['bow']) for x, y in ARMS[f])
    if q['up'] and f in 'SN':
        a, b = (a, (b[0] - 5, b[1])) if f == 'S' else ((a[0] + 5, a[1]), b)
    return a, b


_o = np.array(sorted(((i * .4, j * .4) for i in range(-30, 31) for j in range(-30, 31)), key=lambda p: p[0] ** 2 + p[1] ** 2))


@functools.lru_cache(None)
def fit(tool, f, k):
    """(where the near hand is, are the screen's left and right hand swapped?, el, az) in the facings E, S, N: the hands as near their place in space as
    lets both hold the handle within their arms' own length, and the handle turned so that its head is where the motion has it, whatever the arms allow"""
    q = PLAN[tool][f][k]; s = q['s']; L = TM.MODEL[of(tool)]['handle'] - q['grip']; way = lambda el, az: TM.scr(TM.axes(f, el, az, q['roll'])[0])
    (ax, ay), (bx, by) = shoulders(f, q); h = way(q['el'], q['az']); end = (q['at'][0] + h[0] * L, q['at'][1] + h[1] * L)
    P = _o + q['at']; best = None; ok = lambda A, B_: (np.hypot(A[:, 0] - ax, A[:, 1] - ay) <= 9.95) & (np.hypot(B_[:, 0] - bx, B_[:, 1] - by) <= 9.95)
    for de in range(-45, 46, 3):
        for da in range(-18, 19, 3):
            h = way(q['el'] + de, q['az'] + da); H = P + (h[0] * q['F'], h[1] * q['F'])
            for sw, good in enumerate((ok(P, H), ok(H, P))[:1 if f == 'E' else 2]):
                if good.any() and not (q['up'] and sw != (f == 'N')):
                    n = int(good.argmax()); G = P[n]; c = math.hypot(*_o[n]) + 2.2 * math.dist((G[0] + h[0] * L, G[1] + h[1] * L), end) + .07 * abs(de) + .1 * abs(da) + .1 * sw
                    if best is None or c < best[0]:
                        best = c, (float(G[0]), float(G[1])), sw, q['el'] + de, q['az'] + da
    if f == 'E':        # (the place a hair's breadth on where neither arm is thicker than his own)
        (gx, gy), _, el, az = best[1:]; h = way(el, az); e, y = s['lean'][0], s['dy'] + s['bow']; soft = tee('E', e, s['dy'], s['bow'])
        for i, j in sorted(((i * .4, j * .4) for i in range(-6, 7) for j in range(-6, 7)), key=lambda p: p[0] ** 2 + p[1] ** 2):
            G = (gx + i, gy + j); H = (G[0] + h[0] * q['F'], G[1] + h[1] * q['F'])
            if math.dist(G, (ax, ay)) <= 9.95 and math.dist(H, (bx, by)) <= 9.95 and not any(
                    Z.over(HM.C.part(B.rows_of(a[0])[2]) if hasattr(HM, 'C') else B.rows_of(a[0])[2].strip('\n').split('\n'), WHO) for a in (reach((ax, ay), G, (-1, .3) if q['up'] else (0, 1), short=.9, soft=soft), reach((bx, by), H, (0, 1), short=.9, far=True))):
                return G, 0, el, az
    return best[1:]


def struck_tool(tool, f, k):
    """the tool alone in a frame of a swing"""
    q = PLAN[tool][f][k]; G, _, el, az = fit(tool, 'E' if f == 'W' else f, k)
    return tool_at(tool, f, (49 - G[0], G[1]) if f == 'W' else G, el, az, q['grip'], 0., q['roll'])


def deep(f, q, d, p):
    """is this pixel of the tool behind him? (from where on its handle it lies)"""
    h = d['h']; n = h[0] ** 2 + h[1] ** 2; t = ((p[0] - d['G'][0]) * h[0] + (p[1] - d['G'][1]) * h[1]) / n if n > .02 else 0
    t = max(-q['grip'], min(t, 40)); e, a = math.radians(q['el']), math.radians(q['R'])
    F, R = q['p'][0] + t * math.cos(e) * math.cos(a), q['p'][1] + t * math.cos(e) * math.sin(a)
    return F < 0 if f == 'S' else F > -1 if f == 'N' else R < -9


def struck(tool, f, k):
    """(the body's state, near arm or left, far arm or right, the tool, what of it lies behind him, what before him, the arc) of a swing's frame"""
    q = PLAN[tool][f][k]; s = q['s']; W = f == 'W'; g = 'E' if W else f; m = (lambda p: (49 - p[0], p[1])) if W else (lambda p: p)
    G, sw = fit(tool, g, k)[:2]; d = struck_tool(tool, f, k); H = d['at'](q['F']); a, y = s['lean'][0], s['dy'] + s['bow']
    if f in 'EW':
        m2 = lambda q: ((1 if W else -1), .3) if q['up'] else (0, 1)
        e = -a if W else a; soft = tee(f, a, s['dy'], s['bow'])
        b = reach(m((ARMS['E'][1][0] + e, 40 + y)), H, (0, 1), short=.9, far=True)
        an = (reach(m((ARMS['E'][0][0] + e, ARMS['E'][0][1] + y)), d['G'], m2(q), short=.9, soft=soft), b); own = set(an[0][0]) | set(an[1][1])
    else:
        l, r_ = (H, G) if sw else (G, H)
        if not q['up']:
            an = hands(f, s, l, r_)
        else:       # (his right hand at his cheek, the elbow out)
            A, B_ = shoulders(f, q); soft = tee(f, a, s['dy'], s['bow']); k_ = dict(soft=soft)
            an = (reach(A, l, (-1, .25) if f == 'S' else (0, 1), 4., .9, flow=f, **k_), reach(B_, r_, (1, .25) if f == 'N' else (0, 1), 4., .9, flow=f, **k_))
        own = {p for v in an for p in v[0]}
    t = {p: c for p, c in (d['wood'] if k == 3 else d['px']).items() if p not in own}
    if k in (4, 5) and tool != 'hoe' and f != 'N':
        x, z = TIP[(tool, f)]; e = TM.scr(TM.axes(f, q['el'], q['az'], q['roll'])[1]); n = math.hypot(*e) or 1; deep_in = 3.4 if tool == 'axe_tall' else 2.2 if 'axe' in tool else 1.2 if k == 4 else -9       # (the edge is in the wood, the point in the stone)
        t = {p: c for p, c in t.items() if ((p[0] - x) * e[0] + (p[1] - z) * e[1]) / n <= -deep_in or p in d['wood']}
    back = {p: c for p, c in t.items() if deep(f, q, d, p)}; fr = {p: c for p, c in t.items() if p not in back}
    if tool == 'hoe' and k in (5, 6):
        x, z = TIP[(tool, f)]; x = 49 - x if W else x; fx = lambda L: put(*[(g_, 50 - u - max(map(len, g_.split('\n'))) if W else u, v) for g_, u, v in L])
        z -= 0 if f in 'EW' else 3 if f == 'S' else -1; dirt = [(CL, x - 14, z - 6), (CLT, x + 5, z - 10), (CLS, x - 11, z - 13), (CLS, x + 9, z - 4)] if k == 6 else []
        low, up = fx([(LIP, x - 7, z - 1 + (f == 'S')) if k == 5 else (TRAIL, x - 7, z - 2)]), fx(dirt)
        if f == 'N':
            back = {**low, **back, **up}
        else:
            fr = {**({} if f == 'S' else {}), **low, **fr, **up}
    return s, an[0], an[1], d, back, fr, trail(tool, f, {3: (0, 1), 4: (.62, 1)}[k]) if k in (3, 4) else {}


TIP = {}


def body_of(f, s):
    """the shape he fills, roughly: head, trunk, legs"""
    a, y = s['lean'][0], s['dy']; hx, hy = 24.5 + s['head'][0], 25 + y + s['head'][1]
    return tee(f, a, y, s['bow']) | {(x, v) for x in range(int(hx) - 13, int(hx) + 14) for v in range(int(hy) - 13, int(hy) + 15) if ((x - hx) / 13) ** 2 + ((v - hy) / 13.5) ** 2 <= 1} | {(x, v) for x in range(17, 33) for v in range(46 + y, 62)}


def face(f, s):
    """his face, facing us or side on: nothing passes over it"""
    x, y = 24 + s['head'][0], s['dy'] + s['head'][1]
    if f == 'S':
        return {(x + i, y + j) for i in range(-9, 11) for j in range(21, 36)}
    return {(x + (i if f == 'E' else 1 - i), y + j) for i in range(4, 11) for j in range(23, 36)} if f in 'EW' else set()


def trail(tool, f, u):
    """the blow's arc: the way of the head's middle in space from where it was wound up (2) to where it lands (4), slow first, then fast"""
    W = f == 'W'; g = 'E' if W else f; K = [(PLAN[tool][f][k], fit(tool, g, k)) for k in (2, 3, 4)]; P, D = [], []
    L = TM.MODEL[of(tool)]['handle']; mid = {'hoe': 5, 'axe': 5, 'pick': 0}[of(tool)]
    for i in range(13):
        v = i / 6; (A, a_), (Z_, z_) = K[min(1, int(v))], K[min(1, int(v)) + 1]; v -= min(1, int(v)); mix = lambda a, b: a + (b - a) * v
        el, az, ro = mix(a_[2], z_[2]), mix(a_[3], z_[3]) * (-1 if f == 'S' else 1), mix(A['roll'], Z_['roll']); G = tuple(mix(a, b) for a, b in zip(a_[0], z_[0])); t = L - mix(A['grip'], Z_['grip'])
        h, n, _ = TM.axes(g, el, -az if f == 'S' else az, ro); q = TM.scr(tuple(a * t + b * mid for a, b in zip(h, n))); p = (G[0] + q[0], G[1] + q[1])
        if A['up']:         # (from above his crown round his head, not over his face)
            c = (24.5, 26); n = math.dist(p, c) or 1; w = ({'E': 8, 'S': 11.5, 'N': 0} if mid else {'E': 10, 'S': 17, 'N': 0})[g] * math.sin(math.pi * v); p = (p[0] + (p[0] - c[0]) / n * w, p[1] + (p[1] - c[1]) / n * w)
        P.append(p)
        e, a = math.radians(el), math.radians(az); F, R = mix(A['p'][0], Z_['p'][0]) + t * math.cos(e) * math.cos(a), mix(A['p'][1], Z_['p'][1]) + t * math.cos(e) * math.sin(a)
        D.append(F < 0 if f == 'S' else F > -1 if f == 'N' else R < -9)
    ga, gz = K[0][1][0], K[2][1][0]
    c = (sum(p[0] for p in (ga, gz)) / 2, sum(p[1] for p in (ga, gz)) / 2); turn = sum((q[0] - p[0]) * (c[1] - p[1]) - (q[1] - p[1]) * (c[0] - p[0]) for p, q in zip(P, P[1:]))
    if W:
        P, turn = [(49 - x, y) for x, y in P], -turn
    px = sweep(P, *u, inner=1 if turn > 0 else -1); own = body_of(f, PLAN[tool][f][3]['s'])
    near = lambda p: min(range(len(P)), key=lambda i: (P[i][0] - p[0]) ** 2 + (P[i][1] - p[1]) ** 2)
    px = {p: c for p, c in px.items() if not (p in own and D[near(p)])}; mine = face(f, PLAN[tool][f][3]['s']); px = {p: c for p, c in px.items() if p not in mine}        # (past his cheek)
    n8 = lambda x, y: [(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j]
    out = {}
    while px:       # (what looks out behind him in a few pixels is left out)
        todo = [next(iter(px))]; part = {}
        while todo:
            p = todo.pop()
            if p in px:
                part[p] = px.pop(p); todo += [q for q in n8(*p) if q in px]
        if len(part) > (30 if f == 'N' else 14):
            out.update(part)
    return out


def pour(f):
    """the can's eight frames"""
    if f in 'EW':
        lvl = dict(b=('stand', 0, (0, 0), (0, 0, 0)), G=(33, 44.5), el=0); tip = dict(b=('stand', 0, (1, 0), (1, 0, 0)), G=(35, 42.6), el=-24)
    elif f == 'S':
        lvl = dict(s=BODY, G=(10.5, 45.5), el=0, az=42); tip = dict(s=NOD, G=(10.5, 45), el=-28, az=42)
        if WHO == 'her':        # (it hangs from her arm)
            lvl['G'], tip['G'] = (11.4, 47.6), (11.2, 46.4)
    else:
        lvl = dict(s=BODY, G=(37.5, 46), el=0, az=40); tip = dict(s=NOD, G=(38, 44), el=-20, az=40)
        if WHO == 'her':
            lvl['G'], tip['G'] = (36.6, 47.6), (37, 46)
    return [None, lvl, tip, tip, tip, tip, lvl, None]


# ------------------------------------------------------------------ the rod (OWNER_QUEUE 185, 184)
# Both hands on it in every frame: his left one at the butt, his right one at the reel (its handle, while he winds). One motion in space again, as for the
# swings above: at: the LEFT hand, before him, to his right, above the ground; el, az: where the rod points; bend, pull: how far its tip gives way and to
# where; lean: how far chest and waist go to the water (under 0: back), knee, bow, head as above; wind: the reel's handle, degrees round (none: his right hand holds
# the rod over the reel); up: both hands over his right shoulder; out: the near elbow a
# little up, so that the left hand is seen under it; E, S, N: what is his own in that facing.
#   rod       0 he holds it, 1-3 back over his right shoulder as the cast gathers, his weight on the back foot (3 is held), 4 the snap, 5 it goes through, 6 back, 7 as 0
#   rod_low   0 he waits, 1 a breath, 2 the tip dips, 3 deeper, 4 a bite: it is pulled down, 5 he leans back, 6 the catch leaves the water, 7 it is at his right hand
#   rod_tall  he winds it in: 0-3 straight before him, 4-5 it pulls to his left, 6-7 to his right; the reel a quarter round from frame to frame
_wait = dict(at=(3, 0, 16.4), el=48, az=0, bend=10, lean=0, S=dict(at=(4, -3, 18), el=33, az=56), N=dict(at=(4, -1, 18), el=22, az=62))
_back = dict(at=(3, 4, 27), el=150, az=0, bend=-8, lean=-2, up=1, bow=-1, S=dict(at=(5, 4, 25), el=138, az=-50), N=dict(at=(5, 4, 27), el=147, az=-52))
_fight = dict(at=(.6, 1, 16.6), el=66, az=0, bend=62, lean=-2, knee=1, wind=0, S=dict(at=(4, -3, 18), el=47, az=80), N=dict(at=(4, 0, 18), el=44, az=72))


def _rq(q, **k):
    """a frame like q but for k, in its own facings too (E, S, N given again are laid over q's)"""
    r = dict(q); r.update({a: v for a, v in k.items() if a not in ('E', 'S', 'N')})
    for g in 'ESN':
        r[g] = dict(q.get(g, {}), **{a: v for a, v in k.get(g, {}).items()})
    return r


ROD = {
    'rod': [_wait,
            _rq(_wait, at=(6, 0, 21), el=66, bend=4, lean=0, S=dict(at=(4, -1, 21), el=42, az=85), N=dict(at=(4, 0, 22), el=46, az=80)),
            _rq(_back, at=(4, 3, 26), el=122, bend=-4, lean=-1, S=dict(at=(5, 3, 23), el=120, az=-80), N=dict(el=112, az=-75)),
            _back,
            _rq(_wait, at=(4, 0, 17.4), el=34, bend=-26, lean=2, bow=1, out=1, S=dict(at=(6, -2, 21), el=24), N=dict(at=(6, 0, 21), el=14)),
            _rq(_wait, at=(4, 0, 16.4), el=20, bend=16, lean=2, knee=1, bow=1, out=1, S=dict(at=(6, -2, 18), el=4), N=dict(at=(6, -1, 18), el=2)),
            _rq(_wait, el=36, lean=1, S=dict(el=20), N=dict(el=14, lean=0)),
            _wait],
    'rod_low': [_wait,
                _rq(_wait, bow=-1, head=(0, -1), still=1),
                _rq(_wait, bend=26, still=1),
                _rq(_wait, bend=44, still=1),
                _rq(_wait, at=(4, 0, 16.4), el=36, bend=62, lean=1, bow=1, S=dict(el=20), N=dict(el=14, lean=0)),
                _rq(_wait, el=62, bend=72, lean=-1, knee=1, S=dict(el=44, az=76), N=dict(el=40, az=70)),
                _rq(_wait, at=(3, 1, 20), el=78, bend=44, lean=-2, S=dict(at=(5, 3, 22), el=57, az=88, up=1), N=dict(at=(4, 2, 21), el=58, az=86)),
                _rq(_wait, at=(5, 1, 20), el=72, bend=10, lean=0, S=dict(at=(5, 3, 22), el=61, az=88, up=1), N=dict(at=(4, 2, 21), el=62, az=86))],
    'rod_tall': [_rq(_fight, wind=a, bend=62 - 4 * (a == 180)) for a in (0, 90, 180, 270)] + [_rq(_fight, wind=a, az=-18, pull=(.4, -.9, -.6), lean=-2, twist=1, S=dict(at=(4, -1, 19), el=54, az=93, bend=40, pull=(.6, -.5, -.6)), N=dict(el=54, az=79)) for a in (0, 180)]
                + [_rq(_fight, wind=a, az=18, pull=(.4, .9, -.6), lean=-2, twist=-1, S=dict(el=42, az=94), N=dict(el=38, az=88)) for a in (0, 180)],
}
ROD_MS = dict(rod=[0, 150, 130, 220, 70, 110, 130, 400], rod_low=[620, 620, 140, 200, 110, 260, 200, 500], rod_tall=[110] * 8)


def weight(rows, d):
    """his legs with the hips a pixel over one foot, the soles where they are"""
    g = rows.strip('\n').split('\n'); sh = lambda r, k: ('.' + r[:-1]) if k > 0 else r[1:] + '.'
    return '\n' + '\n'.join(sh(r, d) if j < 5 else r for j, r in enumerate(g)) + '\n'


def angler(tool):
    """the eight frames of the rod in every facing: the body and where the rod is"""
    out = {}
    for f in 'ESNW':
        L = []; g = 'E' if f == 'W' else f
        for q in ROD[tool]:
            q = dict(q, **q.get(g, {})); le, kn, bow, tw = q.get('lean', 0), q.get('knee', 0), q.get('bow', 0), q.get('twist', 0); hx, hy = q.get('head', (0, 0)); half = int(le / 2)
            legs = ('stance', 'bend1')[kn]
            if g == 'E':
                legs += '_back' if le < 0 else '_fore' if le > 1 else ''; hip = -1 if le < 0 else 1 if le > 1 else 0
                s = state(legs, kn, (le + hx, max(0, bow) // 2 + hy + (bow < 0) * bow * (hy == 0)), (le, half, hip), bow)
            else:       # (to the water is down the screen facing us, up it facing away)
                v = max(-1, min(1, le)) * (1 if g == 'S' else -1); s = state(legs, kn, (tw * (1 if g == 'S' else -1), hy or v), (tw * (1 if g == 'S' else -1), 0, 0), v if not bow or g == 'N' and le else bow)
            if q.get('up'):
                s.update(over=1, head=(s['head'][0] + {'S': 2, 'N': -2, 'E': 1}[g], s['head'][1]))
            if f == 'W':
                s.update(head=(-s['head'][0], s['head'][1]), lean=tuple(-v for v in s['lean']))
            L.append(dict(q, s=s, G=scr(g, q['at']), p=q['at'], R=q['az'], az=q['az'] * (-1 if f == 'S' else 1), up=q.get('up', 0)))
        out[f] = L
    return out


@functools.lru_cache(None)
def grasp(tool, f, k):
    """(the left hand, the right hand, the rod) of a frame facing E, S or N: the rod as near its place as lets both hands hold it, elbows bent"""
    q = PLAN[tool][f][k]; M = TM.MODEL['rod']; a, b = shoulders(f, q); right, left = (b, a) if f == 'N' else (a, b); full = Z.TRUE[WHO]['up'] + Z.TRUE[WHO]['fore']; C = []
    if q.get('still'):          # (his hands stay where they are)
        G = grasp(tool, f, 0)[0]; d = rod_at(f, G, q); return G, d['at'](M['reel'] - M['butt']), d, 0.
    d0 = rod_at(f, (0., 0.), q); h2 = d0['crank'](q['wind']) if 'wind' in q else d0['at'](M['reel'] - M['butt']); gx, gy = q['G']
    for i in range(-20, 21):
        for j in range(-20, 21):
            G = (gx + i * .4, gy + j * .4); H = (G[0] + h2[0], G[1] + h2[1]); l, r = math.dist(G, left), math.dist(H, right)
            if max(l, r) <= full - .05:
                C.append((math.hypot(i, j) * .4 + 1.6 * sum(max(0., v - full * .86) for v in ((r,) if f == 'N' and not q['up'] else (l, r))), G, H))
    if not C:
        raise ValueError('%s %s %d: his arms do not reach the rod: %s' % (tool, f, k, [round(math.dist(p, s), 1) for p, s in ((q['G'], left), ((gx + h2[0], gy + h2[1]), right))]))
    C.sort()
    for c, G, H in C[:120]:            # (the nearest place where neither arm, folded, is thicker than his own)
        if not any(Z.over(B.rows_of(v[0])[2], WHO) for v in arms_at(f, q, G, H)):
            break
    else:
        c, G, H = C[0]
    return G, H, rod_at(f, G, q), round(c, 1)


def arms_at(f, q, left, right):
    """his arms to the two hands: E: (near, far), S and N: (the screen's left one, the right one)"""
    s = q['s']; A, B_ = shoulders(f, q); soft = tee(f, s['lean'][0], s['dy'], s['bow'])
    if f == 'E':
        return reach(A, right, (-1, .3) if q['up'] else (0, -1 if q.get('out') else 1), short=.9, soft=soft), reach(B_, left, (0, 1), short=.9, far=True)
    l, r = (right, left) if f == 'S' else (left, right)
    if not q['up']:
        return hands(f, s, l, r)
    return reach(A, l, (-1, .25) if f == 'S' else (0, 1), 4., .9, flow=f, soft=soft), reach(B_, r, (1, .25) if f == 'N' else (0, 1), 4., .9, flow=f, soft=soft)


def rod_at(f, G, q):
    return TM.draw('rod', f, G, q['el'], q['az'], TM.MODEL['rod']['butt'], q.get('bend', 0), 0., q.get('pull', (.5, 0, -.87)))


def fishing(tool, f, k):
    """(the body's state, near arm or left, far arm or right, the rod, what of it lies behind him, what before him, the snap's arc) of a frame with the rod"""
    q = PLAN[tool][f][k]; s = q['s']; W = f == 'W'; g = 'E' if W else f; m = (lambda p: (49 - p[0], p[1])) if W else (lambda p: p)
    GL, GR, d, _ = grasp(tool, g, k)
    if W:
        d = rod_at('W', m(GL), dict(q, az=q['R']))
    if f in 'EW':
        A, B_ = shoulders('E', dict(q, s=dict(s, lean=tuple(-v for v in s['lean']))) if W else q); x = lambda v: -v if W else v; soft = tee(f, s['lean'][0], s['dy'], s['bow'])
        near = reach(m(A), m(GR), (x(-1), .3) if q['up'] else (0, -1 if q.get('out') else 1), short=.9, soft=soft); far = reach(m(B_), m(GL), (0, 1), short=.9, far=True)
        an = near, far; own = set(near[0]) | set(far[1])
    else:
        an = arms_at(f, q, GL, GR)
        own = {p for v in an for p in v[1]}
    t = {p: c for p, c in d['px'].items() if p not in own}
    if f == 'N' and not q['up']:         # (his back hides it up to the line of his shoulders)
        hide = back_of(s) | body_of('N', s); back, fr = t, {}
    else:
        back = {p: c for p, c in t.items() if deep_rod(f, q, d, p)}; fr = {p: c for p, c in t.items() if p not in back}
    return s, an[0], an[1], d, back, fr, whip(tool, f) if tool == 'rod' and k == 4 and f != 'N' else {}        # (facing away the way there and back lie on each other: no arc)


def deep_rod(f, q, d, p):
    """is this pixel of the rod behind him?"""
    if f in 'EW' or not q['up']:
        return False
    i = min(range(len(d['line'])), key=lambda i: (d['line'][i][0] - p[0]) ** 2 + (d['line'][i][1] - p[1]) ** 2); t = i * .25 - TM.MODEL['rod']['butt']; e, a = math.radians(q['el']), math.radians(q['R'])
    F_ = q['p'][0] + t * math.cos(e) * math.cos(a)
    return F_ < 0 if f == 'S' else F_ > 1


def aim(q):
    """where the rod points: before him, to his right, up"""
    e, a = math.radians(q['el']), math.radians(q['R']); return math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)


def whip(tool, f):
    """the way of the rod's tip in the snap, from over his shoulder to before him"""
    A, Z_ = PLAN[tool][f][3], PLAN[tool][f][4]; g = 'E' if f == 'W' else f; ga, gz = grasp(tool, g, 3)[0], grasp(tool, g, 4)[0]; P = []; mix = lambda a, b, v: a + (b - a) * v
    A, Z_ = PLAN[tool][g][3], PLAN[tool][g][4]
    for i in range(9):
        v = i / 8; (t0, r0), (t1, r1) = ((math.atan2(d[2], d[0]), d[1]) for d in map(aim, (A, Z_))); t, r = mix(t0, t1, v), mix(r0, r1, v) - (.12 if g == 'S' else 0) * math.sin(math.pi * v); c = math.sqrt(1 - r * r); el, az = math.degrees(math.asin(c * math.sin(t))), math.degrees(math.atan2(r, c * math.cos(t)))
        q = dict(A, el=el, az=az * (-1 if g == 'S' else 1), bend=mix(A['bend'], Z_['bend'], v) - 30 * math.sin(math.pi * v)); G = tuple(mix(a, b, v) for a, b in zip(ga, gz)); P.append(rod_at(g, G, q)['end'])
    if f == 'W':
        P = [(49 - x, y) for x, y in P]
    c = (sum(p[0] for p in P) / 9, sum(p[1] for p in P) / 9 + 6); turn = sum((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) for a, b in zip(P, P[1:]))
    return {p: c for p, c in sweep(P, .2, 1, thick=2.4, inner=1 if turn > 0 else -1).items() if c != 'M'}


PLAN = {t: blow(t) for t in SWING}
PLAN['can'] = {f: pour(f) for f in 'SENW'}
PLAN.update({t: angler(t) for t in ROD})
for _t in SWING:
    for _f in 'SENW':
        TIP[(_t, _f)] = tuple(round(v) for v in struck_tool(_t, _f, 4)['foot'])
# what each swing is for: how high over the thing's own foot in the picture the head goes in (S and N: the edge of its top nearest to him), and how
# far in from its side; the hoe a little past the square's middle, so that the pull ends before it
LAND = {'hoe': {'E': (-3, 0), 'W': (3, 0), 'S': (-2, -3), 'N': (3, 3)}, 'axe': {f: (0, -3) for f in 'SENW'}, 'pick': {f: (0, -1) for f in 'SENW'},
       'axe_low': {'E': (-4, -13), 'W': (4, -13), 'S': (0, -17), 'N': (0, -9)}, 'pick_low': {'E': (-4, -13), 'W': (4, -13), 'S': (0, -16), 'N': (0, -10)},
       'axe_tall': {'E': (-6, -14), 'W': (6, -14), 'S': (-6, -17), 'N': (6, -17)}}
STAND = {t: {f: (24 - TIP[(t, f)][0] + LAND[t][f][0], 60 - TIP[(t, f)][1] + LAND[t][f][1]) for f in 'SENW'} for t in SWING}
POUR = {f: tuple(round(v) for v in look('can', f, PLAN['can'][f][3])['foot']) for f in 'SENW'}
FALL = {'S': (0, 22), 'N': (-5, -9), 'E': (10, 8), 'W': (-10, 8)}            # the water from the rose to the plant's middle, px
STAND['can'] = {f: (24 - POUR[f][0] - FALL[f][0], 60 - POUR[f][1] - FALL[f][1]) for f in 'SENW'}


def frames(tool, f):
    """[(state, near arm or left, far arm or right, the tool, back, front, smear) or None] of a swing"""
    L = PLAN[tool][f]; get = side if f in 'EW' else front
    if of(tool) in ('hoe', 'axe', 'pick'):
        return [q and struck(tool, f, k) for k, q in enumerate(L)]
    if of(tool) == 'rod':
        return [fishing(tool, f, k) for k in range(8)]
    return [q and get(tool, f, q)[:6] + ({},) for q in L]


def entry(back, front, smear, z, tip):
    """a frame's tool as him_t.tool_entry gives it: the parts as rows from one origin"""
    al = list(back) + list(front) or [(0, 0)]
    x0, y0 = min(p[0] for p in al), min(p[1] for p in al); x1, y1 = max(p[0] for p in al), max(p[1] for p in al)
    rows = lambda px: [''.join(px.get((x, y), '.') for x in range(x0, x1 + 1)) for y in range(y0, y1 + 1)] if px else None
    sm = None
    if smear:
        x, y, r = B.rows_of(smear)
        sm = [x, y, r.strip('\n').split('\n'), z]
    return {'origin': [x0, y0], 'back': rows(back), 'front': rows(front), 'tip': list(tip), 'smear': sm}


# a pixel of his sleeve left alone between dark lines where an arm crosses it: closed (`lone` finds them)
CLOSE = {('axe', 'S', 1): [(29, 45), (30, 45)],
         ('axe_low', 'S', 1): [(29, 45), (30, 45)],
         ('axe_low', 'E', 4): [(33, 44)],
         ('axe_low', 'E', 5): [(33, 44)],
         ('axe_low', 'E', 6): [(32, 43)],
         ('axe_low', 'W', 4): [(16, 44)],
         ('axe_low', 'W', 5): [(16, 44)],
         ('axe_low', 'W', 6): [(17, 43)],
         ('axe_tall', 'E', 4): [(32, 44)],
         ('axe_tall', 'E', 5): [(32, 44)],
         ('axe_tall', 'N', 2): [(18, 45), (32, 43), (33, 44), (33, 45)],
         ('axe_tall', 'S', 1): [(30, 45)],
         ('axe_tall', 'S', 2): [(30, 45)],
         ('axe_tall', 'S', 3): [(30, 45)],
         ('axe_tall', 'S', 4): [(18, 46)],
         ('axe_tall', 'S', 5): [(18, 46)],
         ('axe_tall', 'S', 6): [(30, 46)],
         ('axe_tall', 'W', 4): [(17, 44)],
         ('axe_tall', 'W', 5): [(17, 44)],
         ('hoe', 'E', 1): [(32, 41)],
         ('hoe', 'S', 1): [(30, 45)],
         ('hoe', 'S', 2): [(30, 45)],
         ('hoe', 'W', 1): [(17, 41)],
         ('pick_low', 'E', 4): [(34, 42)],
         ('pick_low', 'E', 6): [(32, 42)],
         ('pick_low', 'W', 4): [(15, 42)],
         ('pick_low', 'W', 6): [(17, 42)]}
CLOSE.update({('rod', 'W', 3): [(30, 37), (31, 38)],
         ('rod_low', 'S', 5): [(24, 46)],
         ('rod_low', 'S', 7): [(20, 45)],
         ('rod_low', 'N', 5): [(29, 38)],
         ('rod_tall', 'S', 7): [(18, 46)],
         ('rod_tall', 'E', 0): [(29, 45)],
         ('rod_tall', 'E', 3): [(29, 45)],
         ('rod_tall', 'E', 4): [(29, 45)],
         ('rod_tall', 'E', 6): [(29, 45)],
         ('rod_tall', 'W', 0): [(20, 45)],
         ('rod_tall', 'W', 3): [(20, 45)],
         ('rod_tall', 'W', 4): [(20, 45)],
         ('rod_tall', 'W', 6): [(20, 45)]})
OPEN = {('rod', 'N', 5): [(19, 42)],
         ('rod_low', 'N', 1): [(20, 41), (30, 41)]}         # (the same the other way: a dot of line left alone in his sleeve's cloth)
if WHO == 'him':          # (dots of his skin and his tee that stood alone beside the rod: him_clothes_pop.py SPECK)
    for q, p in {('rod', 'N', 5): [(28, 42)], ('rod_low', 'N', 7): [(29, 36)], ('rod_tall', 'N', 3): [(29, 37), (29, 38)], ('rod_low', 'S', 1): [(18, 45), (19, 45)],
                 ('rod_tall', 'S', 2): [(18, 46), (19, 46)], **{('rod_tall', f, k): [(x, 46)] for f, x in (('E', 23), ('W', 26)) for k in (2, 3, 5, 7)}}.items():
        CLOSE[q] = CLOSE.get(q, []) + p
# a long sleeve's cloth at its edge with no line outside it: the line
EDGE = {('hoe', 'E', 4): [(32, 44)], ('hoe', 'E', 5): [(32, 44)], ('hoe', 'W', 4): [(17, 44)], ('hoe', 'W', 5): [(17, 44)],
        ('axe_tall', 'S', 2): [(16, 45)], ('pick', 'E', 6): [(31, 44)], ('pick', 'W', 6): [(18, 44)]}
SLEEVES = {}            # (facing, pose) -> the arm in a long sleeve, on its grid a pixel larger all round


def pose(A, f, name, a, dx=0, dy=0):
    """an arm into a table as a pose, moved back by the frame's lean and bend"""
    x, y, r = B.rows_of(a[0])
    A[f][name] = (x - dx, y - dy, r)
    if a[2]:
        g = r.strip('\n').split('\n')
        SLEEVES[(f, name)] = '\n' + '\n'.join(''.join(a[2].get((x - 1 + i, y - 1 + j), '.') for i in range(len(g[0]) + 2)) for j in range(len(g) + 2)) + '\n'


def stand(T, f):
    """him standing, nothing in his hands: his own arms at rest (him_w.py)"""
    s = dict(BODY, far=None, off=None, near='stand')
    x, g = getattr(HW, 'ARM_' + f)['mid'][0::len(getattr(HW, 'ARM_' + f)['mid']) - 1] if f in 'EW' else HW.ARM_S['L']['mid'][0::len(HW.ARM_S['L']['mid']) - 1]
    T.ARM_T[f]['stand'] = (x, 38 if f in 'EW' else 40, '\n' + '\n'.join(g if not isinstance(g, str) else g.strip('\n').split('\n')) + '\n')
    if f in 'SN':
        s['off'] = 'mid'
    s['tool'] = entry({}, {}, {}, 'back', (24, 60))
    return s


def use(T):
    """his rows into him_t.py's tables: the arms as poses 'farm_<tool>_<frame>', the swings, each frame's tool"""
    for f in 'SENW':        # his standing legs, from the waistband down
        px = {}
        for it in ('trousers', 'boots'):
            x, y, g = HM.ITEMS[it][f]
            px.update(B.stamp({}, g, x, y))
        x0 = T.LEGS_T_AT[f]
        for n, d in (('back', -1), ('fore', 1)) if f in 'EW' else ():        # (his weight on the back foot, on the front one)
            for nm in ('stance', 'bend1'):
                T.LEGS_T[f][nm + '_' + n] = weight(T.LEGS_T[f][nm], d if f == 'E' else -d)
        T.LEGS_T[f]['stand'] = '\n' + '\n'.join(''.join(px.get((x, y), '.') for x in range(x0, max(p[0] for p in px) + 1)) for y in range(46, 62)) + '\n'
    for tool in TOOLS:
        for f in 'SENW':
            out = []
            for k, r in enumerate(frames(tool, f)):
                if r is None:
                    out.append(stand(T, f)); continue
                s, a, b, d, back, fr, sm = r; nm = 'farm_%s_%d' % (tool, k); s = dict(s, off=None, far=None, ahead=of(tool) == 'rod' and f in 'EW')
                for p in CLOSE.get((tool, f, k), ()):
                    h = a if f in 'EW' or not b or a and p[0] < 24 else b
                    for g in (h[0], h[2]):
                        if g:
                            g[p] = 'o'
                for p in OPEN.get((tool, f, k), ()):
                    for g, c in ((h_[i], c) for h_ in (a, b) if h_ for i, c in ((0, 'T'), (2, 't')) if h_[i] and h_[i].get(p) == 'o'):
                        g[p] = c
                for p in EDGE.get((tool, f, k), ()):
                    a[2][p] = 'o'
                if f in 'EW':
                    pose(T.ARM_T, f, nm, a, s['lean'][0], s['dy'] + s['bow']); s['near'] = nm
                    if b:
                        pose(T.FAR_T, f, nm + '_far', b, s['lean'][0], s['dy'] + s['bow']); s['far'] = nm + '_far'
                else:       # (the arm at rest: him_w.ARM_S, 'right' the one on the screen's right, 'mid' the left one)
                    for h, n in ((a, nm), (b, nm + '_r')):
                        if h:
                            pose(T.ARM_T, f, n, h, s['lean'][0], s['dy'] + s['bow'])
                    s.update(near=nm + '_r' if b else nm, off=nm if a and b else 'right' if a else 'mid')
                sm = {p: c for p, c in sm.items() if p not in fr}
                tip = POUR[f] if tool == 'can' else d['foot'] if of(tool) == 'rod' else TIP[(tool, f)] if k in (4, 5, 6) else (24, 60)
                s['tool'] = entry(back, fr, sm, 'top', [round(v) for v in tip])
                out.append(s)
            T.SWING.setdefault(tool, {})[f] = out


def reel_hand(tool, f, k):
    # (the right hand on the rod, in the cell of his 48; W the mirror of E)
    x, y = grasp(tool, 'E' if f == 'W' else f, k)[1]
    return [round(49 - x if f == 'W' else x), round(y)]


def staging(tool, row):
    """what the game is told of a tool: where he stands, the frames' times, when the square changes, where the water leaves the rose"""
    if of(tool) == 'rod':           # (the reel hand of every frame: where the catch comes in to)
        return {'hand': {str(row[f]): [reel_hand(tool, f, k) for k in range(8)] for f in 'NWSE'}}
    if tool not in MS:
        return {}
    out = {'stand': {str(row[f]): list(STAND[tool][f]) for f in 'NWSE'}, 'ms': MS[tool], 'hit': HIT[tool]}
    if of(tool) in ('axe', 'pick'):
        out['over'] = {str(row['S']): OVER}
    if tool == 'can':
        out['flow'] = FLOW
        out['pour'] = {str(row[f]): list(POUR[f]) for f in 'NWSE'}
    return out


def lone():
    """no pixel of his sleeve stands alone between dark lines (no 4-neighbour but outline and ground). Returns how many do"""
    import him_t as T
    bad = 0
    for tool in TOOLS:
        for f in 'SENW':
            for k in range(8):
                g = {}
                for _, rows_, x, y in T.tool_frame(tool, f, k):
                    g.update({(x + i, y + j): c for j, r in enumerate(rows_) for i, c in enumerate(r) if c != '.'})
                for (x, y), c in g.items():
                    if c in 'TRQU' and 37 <= y <= 50 and all(g.get(p, 'o') == 'o' for p in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))):
                        print('LONE %s_%s_%d: a pixel of his sleeve at %d, %d' % (tool, f, k, x, y)); bad += 1
    return bad


def handle_seen(tool, k):
    """facing away: how many px of the handle show between him and the head of the tool"""
    q = PLAN[tool]['N'][k]; d = struck_tool(tool, 'N', k); him = body_of('N', q['s']); L = TM.MODEL[of(tool)]['handle'] - q['grip']; P = []
    for i in range(int(L * 4)):
        p = tuple(math.floor(v + .5) for v in d['at'](i / 4))
        if p not in him and p not in d['head'] and p in d['wood']:
            P.append(d['at'](i / 4))
    return math.dist(P[0], P[-1]) if P else 0


def landings():
    """OWNER_QUEUE 152: the head stays where it landed, the wood holding it, or the stone throws it 2 to 6 px back; his feet stand still from the first
    frame to the last. Returns how many swings fail"""
    import him_t as T
    bad = 0; feet = lambda f, s: tuple(i for i, c in enumerate(T.LEGS_T[f][s['legs']].strip('\n').split('\n')[-1]) if c != '.')
    for tool in [t for t in SWING if t in TOOLS]:
        for f in 'SENW':
            d = math.dist(*(struck_tool(tool, f, k)['foot'] for k in (4, 5))); lo, hi = (2, 6) if of(tool) == 'pick' else (0, 1); n = len({feet(f, PLAN[tool][f][k]['s']) for k in range(1, 7)})
            if not lo <= d <= hi or n > 1:
                print('LANDING %s_%s: the head %.1f px on, his feet in %d places' % (tool, f, d, n)); bad += 1
        if tool == 'hoe':       # (facing away the plate never floats: its handle is seen)
            for k in (1, 2, 4, 5, 6):
                if handle_seen(tool, k) < 4.5:
                    print('HANDLE %s_N_%d: %.1f px of it seen' % (tool, k, handle_seen(tool, k))); bad += 1
    return bad


def model_faults():
    """OWNER_QUEUE 151: every frame of every swing against the tool's one model. The handle as long as the model shows from there, 1 px at most off,
    never thicker than its two pixels; the head's box the model's, 1 px off at most; the can's spout and body as large as the model's seen
    from there, and the spout never longer than side on by more than 1 px; one hand on the can. Facing away nothing he holds before his chest lies
    over his back; facing us nothing lies over his eyes and brows. Returns how many frames fail"""
    bad = 0
    for tool in TOOLS:
        for f in 'SENW':
            for k, r in enumerate(frames(tool, f)):
                if r is None:
                    continue
                for what in TM.check(of(tool), r[3]) + (['the tool lies over his eyes'] if f == 'S' and eyes(r[0]) & set(r[5]) else []) + (['the smear lies over his face, %d px' % len(face(f, r[0]) & set(r[6]))] if of(tool) in ('hoe', 'axe', 'pick') and face(f, r[0]) & set(r[6]) else []) + (['the tool lies over his back'] if f == 'N' and tool != 'can' and len(back_of(r[0]) & set(r[5]) & set(r[3]['wood'])) > 6 else []) + (['two hands on the can'] if tool == 'can' and f in 'SN' and r[1] and r[2] or tool == 'can' and f in 'EW' and r[2] else []):
                    print('NOT ITS MODEL %s_%s_%d: %s' % (tool, f, k, what)); bad += 1
    return bad + landings() + lone()
