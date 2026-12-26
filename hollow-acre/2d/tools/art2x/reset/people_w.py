#!/usr/bin/env python3
"""people_w.py: the town's women and Everett on the reset's body, one careful round each (P3, breadth; artist A).

    python3 -I people_w.py check [who,who]            every frame: letters, the line, specks, soles, copies, looks; exit 1 on any problem
    python3 -I people_w.py view <out.png> [who,who]   working view: standing S E N W by day and in mourning, 6x, and at 1x on grass
    python3 -I people_w.py walk <out.png> <who> [SENW] [black]   the walk's frames
    python3 -I people_w.py review <folder> who,who    the critics' folder for a group (the brief is by hand)
    python3 -I people_w.py install <dir> [who,who]    spr/v3/people/<id>.png and <id>_black.png (rows: walk N W S E, idle N W S E, then rows_of: sit, poses, acts)
    python3 -I people_w.py table who,who              the poses' grip points and the acts' rows, for src/people3.js

Grids: people_w_g.py, every pixel typed there. One alphabet for everybody (SLOTS), so a colour ramp is a person's and a letter is a material's step;
mourning names other colours for the same px, and what is drawn over them. Scripted, not typed: W is E turned round, each cloth's and each
lock's px laid from the left again so the light stays top left (what differs is typed over it: FIX); a limb swings by moving its rows; the far limb is the near one a
step darker; a px left open to the air where two parts meet takes its own material's line. The gait is a table of a foot's place on the ground."""
import importlib.util
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import people as Q
import people_w_g as D
import people_w_p as P
from people_m_w import STEP, glow                          # facing us and away: the sole's row, the town's one table; the night's eyes

FW, FH, SOLE = 48, 64, 61
WHO = [w for w in D.WHO if w in D.GRIDS]
# ---- the alphabet: a material's steps, its shaded line first and its lit line second --------------------------------------
SLOTS = {'skin': 're1234pL', 'hair': 'ABCDEF', 'main': 'GHIJK', 'second': 'MNPQ', 'light': 'TUVW', 'low': 'acdf', 'shoe': 'XRYZ',
         'eye': 'kwijb', 'rim': 'qz', 'pin': 'vu', 'odd': 'hts'}
LINES = set('oreABGHMNTUacXRkqvh')
LIT = set('34CDEIJKPQVWdfYZFuts')
INKED = {}                                                  # a fill open to the air on the wrong side -> its line
for _s in SLOTS.values():
    for _c in _s:
        INKED[_c] = 'k' if _s[0] == 'k' else _s[0]
SHADE = str.maketrans('4321pQPNKJIHWVUfdcZYREDCsu', '3211PPNMJIHGVUTdcaYRXDCBtv')     # the far limb: every step one darker


BOX = {}                                                    # (who, pose, facing) -> the box the hand is in


def grids(text, who=None):
    """'@S head x y' and its rows -> {'S head': (x, y, rows)}; a pose's name line goes on with its hand's box"""
    out = {}
    for block in text.split('@')[1:]:
        first, *rows = block.strip('\n').split('\n')
        *name, x, y = first.split()
        if who:
            f, pose, x, y, *box = first.split()
            name, BOX[who, pose, f] = [f, pose], tuple(map(int, box))
        out[' '.join(name)] = (int(x), int(y), [r.rstrip() for r in rows if r.strip()])
    return out


GR = {w: grids(D.GRIDS[w]) for w in WHO}
PO, SE, AC = {w: grids(P.POSE[w], w) for w in P.POSE}, {w: grids(P.SEAT[w]) for w in P.SEAT}, {w: grids(P.ACT[w]) for w in P.ACT}


def full(p):
    x, y, rows = p
    return 0, y, [('.' * x + r).ljust(FW, '.')[:FW] for r in rows]


def moved(p, dx=0, dy=0):
    x, y, rows = full(p)
    return 0, y + dy, [('.' * dx + r)[:FW] if dx >= 0 else r[-dx:] + '.' * -dx for r in rows]


KIND = {c: s for s, v in SLOTS.items() for c in v}
RELIT = ('hair', 'main', 'second', 'light', 'low', 'shoe')


def west(p, pivot=48):
    """E turned round: every px at pivot - x; then each run of one cloth, hair or leather keeps E's order from the left, so it is lit from there"""
    _, y, rows = full(p)
    out = []
    for r in rows:
        r = r.ljust(pivot + 1, '.')[:pivot + 1][::-1].ljust(FW, '.')[:FW]
        new, i = list(r), 0
        while i < FW:
            j = i
            while j < FW and KIND.get(r[j]) == KIND.get(r[i]):
                j += 1
            if KIND.get(r[i]) in RELIT:
                new[i:j] = r[i:j][::-1]
            i = j
        s = ''.join(new)
        out.append(s.translate(str.maketrans('re', 'er')))
    return 0, y, out


def over(p, fix):
    """typed px laid over a part ('.' leaves what is there, '_' clears it)"""
    _, y, rows = full(p)
    _, y1, top = full(fix)
    d = {y + i: list(r) for i, r in enumerate(rows)}
    for i, r in enumerate(top):
        row = d.setdefault(y1 + i, ['.'] * FW)
        for x, c in enumerate(r):
            if c != '.':
                row[x] = '.' if c == '_' else c
    lo, hi = min(d), max(d)
    return 0, lo, [''.join(d.get(k, '.' * FW)) for k in range(lo, hi + 1)]


def part(who, f, name):
    """a part as typed for the facing, or for W E's turned round with what was typed over it"""
    G = GR[who]
    p = G.get('%s %s' % (f, name))
    if p is None and f == 'W' and 'E ' + name in G:
        p = west(G['E ' + name])
        fix = G.get('W FIX ' + name)
        p = over(p, fix) if fix else p
    return p


def bend(p, offs, drop=()):
    """a limb swung: every row goes offs[row] px sideways (the last value holds on); the rows in drop are taken out"""
    _, y, rows = full(p)
    out = []
    for j, r in enumerate(rows):
        if j not in drop:
            d = offs[min(j, len(offs) - 1)]
            out.append(('.' * d + r)[:FW] if d >= 0 else r[-d:] + '.' * -d)
    return 0, y, out


def cut(p, a, b):
    _, y, rows = full(p)
    a, b = max(a, y), min(b, y + len(rows) - 1)
    return 0, a, rows[a - y:b - y + 1] if b >= a else []


CLOTH = {ord(c): SHADE[ord(c)] for c in 'KJIHQPN'}


def dim(p, by=SHADE):
    return p[0], p[1], [r.translate(by) for r in p[2]]


def sealed(c):
    """where two parts leave a fill open to the air on the wrong side, or for more than two px, it is its material's line"""
    c = c.copy()
    for _ in range(3):
        bad = [e for e in Q.line('w', c)]
        if not bad:
            break
        for what, x, y, ch in bad:
            c[y, x] = INKED.get(ch, 'o')
    return c


def compose(L):
    return sealed(C.compose([(rows, x, y) for x, y, rows in L if rows]))


Q.LINE['w'], Q.BREAK['w'] = LINES, LIT

# ---- standing --------------------------------------------------------------------------------------------------------------
ORDER = {'S': 'back legl legr low body bag arml armr head hat', 'N': 'arml armr legl legr low body bag armo head hat',
         'E': 'back armf legf leg low body bag arm head hat', 'W': 'back armf legf leg low body bag arm head hat'}


def names(who, f, look):
    order = D.ORDER.get(who, {}).get(f, ORDER[f]).split()
    skip = D.BLACK_SKIP.get(who, ()) if look != 'day' else ()
    return [n for n in order if n not in skip]


def worn(who, f, n, look):
    """a part, or the one drawn for mourning in its place, with what mourning lays over it"""
    if look != 'day':
        p = part(who, f, 'BLACK ' + n)
        if p is not None:
            return p
    return part(who, f, n)


def going(who, f, n, look):
    """a part as it is worn on the walk: a hand that rests on a hip comes off it (typed as 'WALK part')"""
    return (look != 'day' and part(who, f, 'BLACK ' + n)) or part(who, f, 'WALK ' + n) or worn(who, f, n, look)


def idle(who, f, k=0, look='day'):
    """0 rest, 1 and 2 a breath (the arms settle a px, then the hair or the cloth that hangs), 3 the blink"""
    L = []
    for n in names(who, f, look):
        if n in ('legf', 'armf'):
            continue
        if n == 'leg':
            L += side_leg(who, f, None, look)
            continue
        p = worn(who, f, n, look)
        if p is None:
            continue
        if k in (1, 2) and n == 'held':
            L.append(moved(p, 0, 1))
        elif k in (1, 2) and n.startswith('arm'):
            L += [moved(p, 0, 1), (p[0], p[1], p[2][:4])]
        else:
            L.append(p)
    if k == 2:
        p = part(who, f, 'breath')
        L += [p] if p else []
    b = part(who, f, 'blink')
    if k == 3 and b:
        L.append(b)
    return compose(L)


# ---- sitting, and the right arm at work (people_w_p.py) ------------------------------------------------------------------------
SIT_ORDER = {'S': 'back tail body low bag held lap armr arml braid head hat', 'N': 'arml armr lap body low bag held braid head hat tail',
             'E': 'back tail lapf body low bag lap held arm braid head hat', 'W': 'back tail lapf body low bag lap held arm braid head hat'}
BEHIND = {('hold', 'N'), ('hold', 'W'), ('give', 'N')}         # the hand past the body: the thing is drawn before the person


def standing(who, f, look):
    """[(name, part)] of the standing frame, back to front"""
    L = []
    for n in names(who, f, look):
        if n == 'leg':
            L += [('leg', p) for p in side_leg(who, f, None, look)]
        elif n not in ('legf', 'armf'):
            p = worn(who, f, n, look)
            L += [(n, p)] if p else []
    return L


def sitting(who, f, k=0, look='day'):
    """[(name, part)] of the seat: 0 rest, 1 and 2 a breath (the head and what hangs from it a px lower, then the arms), 3 the blink"""
    G, dy, L = SE[who], P.DOWN[who], []
    skip = D.BLACK_SKIP.get(who, ()) if look != 'day' else ()
    for n in P.ORDER.get(who, {}).get(f, SIT_ORDER[f]).split():
        if n in skip:
            continue
        p = next((G[t] for t in ('%s BLACK %s' % (f, n),) * (look != 'day') + ('%s %s' % (f, n),) if t in G), None)
        if p is None and f == 'W':
            p = next((west(G[t]) for t in ('E BLACK ' + n,) * (look != 'day') + ('E ' + n,) if t in G), None)
        if p is None and n == 'arml' and f == 'S':
            p = west(G.get('S BLACK armr') if look != 'day' and 'S BLACK armr' in G else G['S armr'], 47)
        if p is None and n == 'armr' and f == 'N':
            p = west(G['N arml'], 47)
        if p is None:
            p = worn(who, f, n, look)
            if p is None:
                continue
            p = moved(cut(p, 0, P.WAIST[who]) if n == 'body' else p, 0, dy)
        if n in ('head', 'hat', 'braid') and k in (1, 2):
            p = moved(p, 0, 1)
        L.append((n, p))
    b = part(who, f, 'blink')
    if k == 3 and b:
        L.append(('blink', moved(b, 0, dy)))
    return L


def seat(who, f, k=0, look='day'):
    return compose([p for _, p in sitting(who, f, k, look)])


def reach(who, f, pose, look='day'):
    """the right arm in a pose, standing, and the box its hand is in"""
    G = PO[who]
    for g in (f, {'N': 'S', 'W': 'E'}.get(f)):
        for t in ('%s BLACK_%s' % (g, pose),) * (look != 'day') + ('%s %s' % (g, pose),):
            if t in G:
                p, (a, b, c, d) = G[t], BOX[who, t.split()[1], g]
                if g == f:
                    return p, (a, b, c, d)
                w = 47 if f == 'N' else 48
                p = west(p, w)
                return dim(p, CLOTH) if f == 'W' else p, (w - c, b, w - a, d)
    raise KeyError((who, f, pose))


def posed(who, f, pose, seated=False, look='day'):
    """(the whole person with the right arm in a pose, the hand alone); the arm that hung or lay there isn't drawn"""
    L = sitting(who, f, 0, look) if seated else standing(who, f, look)
    arm, (a, b, c, d) = reach(who, f, pose, look)
    dy = P.DOWN[who] if seated else 0
    arm, b, d = moved(arm, 0, dy), b + dy, d + dy
    was, rest = {'S': 'armr', 'N': 'armr', 'E': 'arm'}.get(f), P.REST.get(who, {})
    L = [(n, GR[who][rest[f + ' ' + n]] if rest.get(f + ' ' + n) else p) for n, p in L if rest.get(f + ' ' + n, 1) != '']
    at = 0 if f == 'W' or (pose, f) == ('hold', 'N') else next((i for i, (n, _) in enumerate(L) if n in ('head', 'braid')), len(L))
    under, over_ = [p for n, p in L[:at] if n != was], [p for n, p in L[at:] if n != was]
    whole = compose(under + [arm] + over_)
    mine = C.compose([(arm[2], arm[0], arm[1])]) != '.'
    if over_:
        mine &= C.compose([(rows, x, y) for x, y, rows in over_ if rows]) == '.'
    box = np.zeros(mine.shape, bool)
    box[b:d + 1, a:c + 1] = True
    return whole, np.where(mine & box, whole, '.')


def hand_box(who, f, pose, seated=False):
    a, b, c, d = reach(who, f, pose)[1]
    dy = P.DOWN[who] if seated else 0
    return a, b + dy, c, d + dy


def grip(who, f, pose, seated=False, hang=False):
    """as people.grip and people_t.grip: px from the feet (24, 60). In the fist or on the open palm: [x, y]; hanging, plumb below the fist: [x, y, y2], the
    plumb line, the row the wire lies on over the knuckles, the row the thing's top is in. A 1 at the end: drawn before the person"""
    a, b, c, d = hand_box(who, f, pose, seated)
    mid, last = (a + c) // 2, [1] * ((pose, f) in BEHIND)
    if hang:
        return [mid - 24, b - 60, d + 1 - 60] + last
    if pose == 'give' and f in P.PALM.get(who, {}):
        x, y = P.PALM[who][f]
        return [x - 24, y + (P.DOWN[who] if seated else 0) - 60]
    return [mid - 24 + (pose == 'give' and f == 'E'), (b + d) // 2 - 60 + (pose == 'give')] + last


def rows_of(who):
    """[(clip, facing, frames, picture)] of the sheet's rows under the idle: the seat, the poses with their hands 4 frames on, the acts"""
    R = [('sit', f, 4, lambda f, k, look: seat(who, f, k, look)) for f in 'NWSE'] if who in SE else []
    for clip, poses, seated in (('use', P.POSES, 0), ('sup', P.POSES, 1), ('use2', P.POSES2, 0), ('sup2', P.POSES2, 1)):
        if who in PO and (not seated or who in SE):
            R += [(clip, f, 8, lambda f, k, look, poses=poses, seated=seated: posed(who, f, poses[k % 4], seated, look)[k // 4] if k % 4 < len(poses) else None) for f in 'NWSE']
    return R + [(clip, f, n, lambda f, k, look, clip=clip: act(who, clip, f, k, look)) for clip, f, n in ACTS.get(who, [])] + [
        ('run', f, 8, lambda f, k, look: trot(who, f, k, look)) for f in 'NWSE' if 'E RUN fwd' in GR[who]]


def table(who):
    """what src/people3.js needs to know: eye and bob (people_m_w.glow), use:{...} as in people_t.table, and clips:{...} for the acts"""
    eyes = glow(lambda f, k, clip: seat(who, f, k) if clip == 'sit' else frame(who, f, k, clip if k else 'idle'), who in SE)
    if who not in PO:
        return eyes
    first = {}
    for i, (clip, *_ ) in enumerate(rows_of(who)):
        first.setdefault(clip, 8 + i)
    js = lambda poses, hang: ','.join('%s:%s' % (p, str([grip(who, f, p, False, hang) for f in 'SNEW']).replace(' ', '')) for p in poses)
    names_ = {'use': 'row', 'sup': 'sit', 'use2': 'row2', 'sup2': 'sit2'}
    out = eyes + ', use:{%s,dy:%d,%s,hang:{%s}}' % (','.join('%s:%d' % (names_[c], first[c]) for c in ('use', 'sup', 'use2', 'sup2') if c in first), P.DOWN.get(who, 0),
                                           js(P.POSES + P.POSES2, False), js([p for p in ('hold', 'lamp') if hand_box(who, 'S', p)[3] <= 50], True))
    acts = {}
    for i, (clip, f, n, _) in enumerate(rows_of(who)):
        if clip not in ('sit', *names_):
            acts.setdefault(clip, []).append('%s:[%d,%d]' % (f, 8 + i, n))
    return out + (', clips:{%s}' % ','.join('%s:{%s}' % (c, ','.join(v)) for c, v in acts.items()) if acts else '')


# one person's own work. write: Everett and his notebook, the pencil goes along the line and back; the 4th frame he looks up, the pencil off the page
ACTS = {'pip': [('write', f, 4) for f in 'WSE']}


def act(who, clip, f, k, look='day'):
    G, g = AC[who], 'E' if f == 'W' else f
    take = lambda n: G['%s %s' % (g, n)]
    dx, dy = ((0, 0), (2, 0), (4, 1), (3, -2))[k]
    turned = (lambda p: west(p)) if f == 'W' else (lambda p: p)
    gone = ('armr', 'arml', 'arm', 'head', 'hat')
    mine = [take('armf')] if '%s armf' % g in G else []
    body = [p for n, p in standing(who, f, look) if n not in gone]
    head = [moved(p, 0, int(k < 3)) for n, p in standing(who, f, look) if n in ('head', 'hat')]
    arms = [take('book')] + [take(n) for n in ('armr', 'arml', 'arm') if '%s %s' % (g, n) in G] + [moved(take('hand'), dx if g == 'S' else dx // 2, dy)]
    return compose([turned(p) for p in mine] + body + head + [turned(p) for p in arms])


# ---- the walk: one table for a foot's place on the ground, a stride, a bob and a swing for each ------------------------------
# facing E: how far each row of the leg has gone, hip to ankle (in eighths of its length), and the shoe under it: 1 the heel lands, 2 the weight
# comes on, 3 under her, 4 behind, 5 the heel up with the toe still down, 6 to 8 through the air (7 under the hip)
PATH = [((0, 1, 2, 3, 4, 5, 6, 6), 'heel', 0), ((0, 1, 2, 3, 3, 4, 4, 4), 'flat', 0), ((0, 0, 0, 1, 1, 1, 1, 1), 'flat', 0),
        ((0, 0, 0, -1, -1, -2, -2, -2), 'flat', 0), ((0, 0, 0, -1, -2, -3, -4, -5), 'toe', 0), ((0, 0, 0, -1, -3, -5, -6, -6), 'hang', 1),
        ((0, 0, 1, 1, 1, 0, 0, 0), 'hang', 1), ((0, 1, 2, 3, 4, 4, 4, 4), 'flat', 1)]
SWING = {'mid': ((0,), ()), 'fwd1': ((0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4), ()), 'fwd2': ((0, 0, 0, 1, 2, 3, 4, 5, 5, 6, 6), (6,)),
         'back1': ((0, 0, 0, 0, -1, -1, -2, -2, -3, -3, -4), ()), 'back2': ((0, 0, 0, -1, -2, -3, -4, -4, -5, -5, -5), (6,))}
SIDE = ['back2', 'back1', 'mid', 'fwd1', 'fwd2', 'fwd1', 'mid', 'back1']
FRONT = ['back', 'back', 'mid', 'fwd', 'fwd', 'fwd', 'mid', 'back']
CARRY = (-1, -1, 0, 1, 1, 1, 0, -1)                           # side on, a hand with something in it: px ahead of where it hangs (it and the thing)
GAIT = {'fps': 10, 'bob': (1, 0, -1, 0), 'roll': (0, 0, 0, 0, 0, 0, 0, 0), 'sway': (0, 0, 0, 0, 0, 0, 0, 0), 'reach': 3, 'drop': (5, 7), 'small': 0, 'low': 0}


def gait(who):
    return dict(GAIT, **D.GAIT.get(who, {}))


def side_leg(who, f, i, look='day', dark=False, steps=PATH):
    """one leg side on, at step i (None: standing)"""
    G = GR[who]
    leg = G['E leg']
    path, shoe, lift = steps[i] if i is not None else ((0,) * 8, 'flat', 0)
    if i == 6 and steps is PATH and gait(who).get('pass'):                    # the foot in the air is still behind the other as they pass: both are seen
        path = (0, 1, 1, 1, 0, -1, -2, -2)
    foot = G.get('E ' + shoe) or G['E flat']
    _, y0, rows = full(leg)
    top, end = gait(who).get('hip', y0), y0 + len(rows) - 1
    out = []
    for j, r in enumerate(rows):
        d = path[max(0, min(int(round((y0 + j - top) * 7.0 / max(1, end - top))), 7))]
        out.append(('.' * d + r)[:FW] if d >= 0 else r[-d:] + '.' * -d)
    p = [(0, y0 - lift, out), moved(foot, path[-1], -lift)]
    if dark:
        p = [dim(q) for q in p]
    return [west(q) if f == 'W' else q for q in p]


def swung(p, pose, t, g, held=False):
    """facing us or away: (the arm at this pose, how far its hand has gone). 't' is the side the body is on"""
    if pose == 'mid':
        return p, (0, 0)
    if not g.get('swing'):
        return (bend(p, (0, 0, 0, 0, 0) + (t,) * 12), (t, 0)) if pose == 'fwd' else (bend(p, (0,), g['drop']), (0, -len(g['drop'])))
    if pose == 'back':
        return bend(p, (0,), g['drop']), (0, -len(g['drop']))
    x, y, rows = p                                            # nearer to us: a row longer, and in across the hip
    far = 1 if held else 2
    return bend((x, y, rows[:5] + [rows[4]] + rows[5:]), [t * min(far, max(0, j - 2) // 3) for j in range(24)]), (t * far, 1)


def front_leg(who, f, side, i, steps=None):
    """a leg facing us or away at step i, on the viewer's left ('l') or right"""
    G = GR[who]
    row = max((steps or STEP)[f][i if side == 'l' else (i + 4) % 8], gait(who)['low'])      # (low: a hem hides a foot that is lifted higher)
    leg = part(who, f, 'WALK leg' + side) or part(who, f, 'leg' + side) or part(who, 'S', 'leg' + side)
    air = part(who, f, 'air' + side) if row < 59 else None
    p = full(air or leg)
    y = row - len(p[2]) + 1
    head = [p[2][0]] * 6
    return (0, y - 6, head + p[2]), row


def walk(who, f, k, look='day'):
    i, g, L = k - 1, gait(who), []
    still = {n for n in g.get('still', ()) if look == 'day' or part(who, f, 'BLACK ' + n) is None}      # (what an arm carries stays home in mourning: it swings)
    up, roll, sway = g['bob'][i % 4], g['roll'][i], g['sway'][i]
    todo = names(who, f, look)
    carry = 'W arm' in GR[who] and (look == 'day' or 'bag' not in D.BLACK_SKIP.get(who, ()))      # (typed for W with what it carries, and still)
    hold = g.get('held', {}).get(f) if 'held' in todo else None      # the arm whose hand has the thing: the part 'held' goes where the hand goes
    if f in 'EW':
        s = 1 if f == 'E' else -1
        small = lambda a: a.replace('2', '1') if g['small'] else a
        near, back = small(SIDE[i]), small(SIDE[(i + 4) % 8])
        arm = going(who, 'E', 'arm', look)
        turn = (lambda p: west(p)) if f == 'W' else (lambda p: p)
        for n in todo:
            if hold and n in (hold, 'held'):
                d, p = s * CARRY[i if hold == 'arm' else (i + 4) % 8], part(who, f, n)
                L.append(moved(p, d, up) if n == 'held' else moved(bend(p, [int(round(d * min(j, 9) / 9.0)) for j in range(24)]), 0, up))
                continue
            if n == 'armf' and (hold == 'armb' or not hold and f == 'E' and carry or not arm):
                continue
            if n == 'armf' and n not in still:
                ahead = g['reach'] * back.startswith('fwd')
                far = dim(bend(arm, *SWING[back]))
                L.append(moved(turn(moved(dim(far, CLOTH) if g.get('far') else far, ahead)), 0, up))
            elif n == 'legf':
                L += side_leg(who, f, (i + 4) % 8, look, True)
            elif n == 'leg':
                L += side_leg(who, f, i, look)
            elif n == 'arm' and (hold or not (f == 'W' and carry)) and n not in still:
                L.append(moved(turn(bend(arm, *SWING[near])), 0, up))
            else:
                p = part(who, f, '%s%d' % (n, i % 4 + 1)) or going(who, f, n, look)
                if p:
                    L.append(moved(p, s * g.get('lean', 0) * (n in ('head', 'hat')), up))
        return compose(L)
    legs = [front_leg(who, f, q, i) for q in 'lr']
    legs = [p for p, _ in sorted(legs, key=lambda q: q[1])]
    side = {'arml': 'r', 'armr': 'l'}                          # S: armr is her right arm, on the viewer's left
    for n in todo:
        if n == 'legl':
            L += legs
        elif n == 'legr':
            continue
        elif (n in side or n == 'held') and n not in still:
            q = hold if n == 'held' else n
            left = (side[q] == 'l') != (f == 'N')               # on the viewer's left (seen from behind that is arml): it goes against the foot under it
            pose = FRONT[i if (left if g.get('swing') else side[q] == 'l') else (i + 4) % 8]
            if not hold and 'bag' in todo and carry and n == 'arml':
                pose = 'mid'
            if f == 'N':
                pose = {'back': 'fwd', 'fwd': 'back', 'mid': 'mid'}[pose]
            p = going(who, f, n, look)
            if p:
                t = (1 if left else -1) if g.get('swing') else 1 if side[n] == 'l' else -1
                arm, d = swung(p, pose, t, g, q == hold)
                L.append(moved(p, sway + d[0], up + d[1]) if n == 'held' else moved(arm, sway, up))
        else:
            p = part(who, f, '%s%d' % (n, i % 4 + 1)) or going(who, f, n, look)
            if p:
                L.append(moved(p, sway + roll * (n in ('head', 'hat')), up))
    return compose(L)


# ---- the trot of somebody who has to keep up: a foot stays down for three frames, 4 px of ground each side on, 3 facing us and away, and there is
# air between the steps; the arms are bent (typed as 'E RUN fwd', mid and back), and the hand on a satchel holds on to it
TROT = [((0, 1, 2, 3, 3, 4, 4, 4), 'flat', 0), ((0, 0, 1, 1, 1, 0, 0, 0), 'flat', 0), ((0, 0, 0, -1, -1, -2, -3, -4), 'toe', 0),
        ((0, 0, -1, -2, -3, -5, -6, -7), 'hang', 2), ((0, 0, 0, 0, -2, -4, -5, -6), 'hang', 4), ((0, 1, 2, 2, 1, 0, -1, -2), 'hang', 5),
        ((0, 1, 3, 4, 4, 4, 3, 3), 'hang', 4), ((0, 1, 2, 4, 5, 6, 6, 6), 'heel', 2)]
TROT_STEP = {'S': [62, 59, 56, 54, 53, 54, 57, 60], 'N': [56, 59, 62, 59, 56, 54, 53, 54]}
TROT_BOB, TROT_SWAY = (0, 1, 0, -1), (0, 1, 1, 0, 0, -1, -1, 0)
TROT_ARM = ['back', 'back', 'mid', 'fwd', 'fwd', 'fwd', 'mid', 'back']


def trot(who, f, k, look='day'):
    """frame k (0-7) of the trot"""
    up, L, side = TROT_BOB[k % 4], [], f in 'EW'
    turn = (lambda p: west(p)) if f == 'W' else (lambda p: p)
    s, sway = 1 if f == 'E' else -1, 0 if side else TROT_SWAY[k] * (1 if f == 'S' else -1)
    if not side:
        legs = [front_leg(who, f, q, k, TROT_STEP) for q in 'lr']
        legs = [cut(p, 47, 63) for p, _ in sorted(legs, key=lambda q: q[1])]      # (a knee this high stays under the jumper)
    for n in names(who, f, look):
        if n in ('legf', 'leg'):
            L += side_leg(who, f, (k + 4) % 8 if n == 'legf' else k, look, n == 'legf', TROT)
        elif n == 'legl':
            L += legs
        elif n in ('armf', 'arm'):
            p = part(who, 'E', 'RUN ' + TROT_ARM[(k + 4 * (n == 'armf')) % 8])
            L.append(moved(turn(dim(p, CLOTH) if n == 'armf' else p), (3 if n == 'armf' else 2) * s, up))
        elif n == 'armr':
            L.append(moved(part(who, f, 'RUN ' + TROT_ARM[(k + 4 * (f == 'S')) % 8]), sway, up))
        elif n != 'legr':
            p = going(who, f, n, look)
            if p and side:                                      # he leans into it, from the hip
                p = moved(p, 2 * s) if n in ('head', 'hat') else bend(p, [2 * s] * 5 + [s] * 4 + [0]) if n == 'body' else p
            if p:                                               # what hangs at the hip comes down a frame late
                L.append(moved(p, sway, TROT_BOB[(k - 1) % 4] if n == 'bag' else up))
    return compose(L)


def frame(who, f, k=0, clip='idle', look='day'):
    if clip == 'run':
        return trot(who, f, k, look)
    return walk(who, f, k, look) if clip == 'walk' and k else idle(who, f, k, look)


def palette(who, look='day'):
    pal = {'o': D.OUTLINE}
    pal.update(D.COLOURS[who])
    if look != 'day':
        pal.update(D.BLACK[who])
    return pal


def rgba(who, f, k=0, clip='idle', look='day'):
    return C.render(frame(who, f, k, clip, look), palette(who, look))


# ---- checks ------------------------------------------------------------------------------------------------------------------
def rows_check(who, pal):
    """the seat, the poses and the acts, by day and in mourning: the letters, the line, copies, the ground, the margins, a hand to every pose"""
    bad = []
    for look in ('day', 'black'):
        for clip, f, n, draw in rows_of(who):
            seen = {}
            for k in range(n):
                c, tag = draw(f, k, look), '%s %s %s %d %s' % (who, clip, f, k, look)
                if c is None:
                    continue
                miss = {str(v) for v in np.unique(c)} - set(pal) - {'.'}
                if miss:
                    bad.append('%s: letters with no colour %s' % (tag, sorted(miss)))
                if clip[:3] in ('use', 'sup') and k > 3:             # the hand alone
                    pose = (P.POSES2 if clip[-1] == '2' else P.POSES)[k - 4]
                    if (c != '.').sum() < 9 and (pose, f) not in BEHIND:
                        bad.append('%s: %d px of hand' % (tag, (c != '.').sum()))
                    continue
                bad += ['%s: %s, %s at %d,%d' % (tag, e[0], e[3], e[1], e[2]) for e in Q.line('w', c)]
                if c.tobytes() in seen and not (clip == 'sit' and (k == 2 or f == 'N')):
                    bad.append('%s: the same picture as %s' % (tag, seen[c.tobytes()]))
                seen[c.tobytes()] = tag
                x0, y0, x1, y1 = Q.box(c)
                if (y1 != SOLE if clip != 'run' else not SOLE - 7 <= y1 <= SOLE + 1) or x0 < 1 or x1 > FW - 2 or y0 < 1:
                    bad.append('%s: past the frame, or off the ground (%d-%d, %d-%d)' % (tag, x0, x1, y0, y1))
    return bad


def check(who):
    bad, used, pal = [], set(), palette(who)
    for look in ('day', 'black'):
        for f in 'SENW':
            seen = {}
            for clip, k in [('idle', 0), ('idle', 1), ('idle', 3)] + [('walk', k) for k in range(1, 9)]:
                c, tag = frame(who, f, k, clip, look), '%s %s %s %d %s' % (who, f, clip, k, look)
                miss = {str(v) for v in np.unique(c)} - set(pal) - {'.'}
                if miss:
                    bad.append('%s: letters with no colour %s' % (tag, sorted(miss)))
                used |= {str(v) for v in np.unique(c)} - {'.'}
                bad += ['%s: %s, %s at %d,%d' % (tag, e[0], e[3], e[1], e[2]) for e in Q.line('w', c)]
                if c.tobytes() in seen and not (f == 'N' and k == 3):
                    bad.append('%s: the same picture as %s' % (tag, seen[c.tobytes()]))
                seen[c.tobytes()] = tag
                x0, y0, x1, y1 = Q.box(c)
                if clip == 'idle' and y1 != SOLE or not SOLE - 3 <= y1 <= SOLE + 1:
                    bad.append('%s: the soles on row %d' % (tag, y1))
                if x0 < 1 or x1 > FW - 2 or y0 < 1:
                    bad.append('%s: past the frame (%d-%d, top %d)' % (tag, x0, x1, y0))
                m = c != '.'
                n = np.pad(m, 1)
                for y, x in zip(*np.where(m)):
                    if n[y:y + 3, x:x + 3].sum() == 1:
                        bad.append('%s: a px on its own at %d,%d' % (tag, x, y))
    bad += rows_check(who, pal)
    if set(pal) - used:
        bad.append('%s: letters never drawn %s' % (who, sorted(set(pal) - used)))
    x0, y0, x1, y1 = Q.box(frame(who, 'S'))
    print('%-6s %d px tall, %d wide; colours %s; near-black contour %s' % (who, y1 - y0 + 1, x1 - x0 + 1, {f: len(np.unique(frame(who, f))) - 1 for f in 'SENW'},
          {f: round(Q.dark(rgba(who, f)), 2) for f in 'SENW'}))
    for b in bad[:14]:
        print('  BAD', b)
    if len(bad) > 14:
        print('  and %d more' % (len(bad) - 14))
    return not bad


def grass(items, step=36, h=66, night=False):
    import creatures as K
    g = K.farm_ground(step * len(items) + 12, h)
    for i, a in enumerate(items):
        x = 6 + step // 2 + i * step
        K.foot_shadow(g, x, h - 5, 9)
        K.over(g, a, x - 24, h - 65)
    g = g.astype(np.uint8)
    return C.night(np.dstack([g, np.full(g.shape[:2], 255, np.uint8)]))[..., :3] if night else g


def view(out, who):
    rows = [np.hstack([grass([rgba(w, f, 0, 'idle', look) for f in 'SENW'], 40) for look in ('day', 'black')]) for w in who]
    a = np.vstack(rows)
    im = Image.fromarray(a).resize((a.shape[1] * 5, a.shape[0] * 5), Image.NEAREST)
    line = [Q.her('S'), Q.rgba('mae', 'S')] + [rgba(w, f) for f in 'SE' for w in who]
    s = np.vstack([grass(line), grass(line, night=True)])
    s = Image.fromarray(s).resize((s.shape[1] * 2, s.shape[0] * 2), Image.NEAREST)
    o = Image.new('RGB', (max(im.width, s.width), im.height + s.height), (60, 60, 60))
    o.paste(im, (0, 0))
    o.paste(s, (0, im.height))
    o.save(out)


def walks(out, who, faces='SENW', look='day', s=4):
    a = np.vstack([grass([rgba(who, f, k, 'walk', look) for k in range(9)], 40) for f in faces])
    Image.fromarray(a).resize((a.shape[1] * s, a.shape[0] * s), Image.NEAREST).save(out)


def sheet(who, look):
    more, pal = rows_of(who), palette(who, look)
    im = Image.new('RGBA', (9 * FW, (8 + len(more)) * FH), (0, 0, 0, 0))
    for r, (_, f, n, draw) in enumerate(more):
        for k in range(n):
            c = draw(f, k, look)
            if c is not None:
                im.paste(Image.fromarray(C.render(c, pal)), (k * FW, (8 + r) * FH))
    for r, f in enumerate('NWSE'):
        for k in range(9):
            im.paste(Image.fromarray(rgba(who, f, k, 'walk', look)), (k * FW, r * FH))
        for k in range(4):
            im.paste(Image.fromarray(rgba(who, f, k, 'idle', look)), (k * FW, (4 + r) * FH))
    return im


def install(out, who):
    os.makedirs(out, exist_ok=True)
    for w in who:
        sheet(w, 'day').save(os.path.join(out, w + '.png'), optimize=True)
        sheet(w, 'black').save(os.path.join(out, w + '_black.png'), optimize=True)
        print('wrote', w)


if __name__ == '__main__':
    a = sys.argv[1:] or ['check']
    pick = lambda i: a[i].split(',') if len(a) > i else WHO
    if a[0] == 'check':
        ok = [check(w) for w in pick(1)]
        print('people_w check: %s' % ('clean' if all(ok) else 'problems'))
        sys.exit(0 if all(ok) else 1)
    elif a[0] == 'view':
        view(a[1], pick(2))
    elif a[0] == 'walk':
        walks(a[1], a[2], a[3] if len(a) > 3 else 'SENW', 'black' if 'black' in a else 'day')
    elif a[0] == 'table':
        print('\n'.join('%s %s' % (w, table(w)) for w in pick(1)))
    elif a[0] == 'install':
        install(a[1], pick(2))
    elif a[0] == 'review':
        import people_w_judge
        people_w_judge.main(a[1], a[2].split(','))
