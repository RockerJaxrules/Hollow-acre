#!/usr/bin/env python3
"""women.py: the town's women on the player's rig (women_g.py types them facing S and E, women_nw_g.py facing N and W and how they walk)

    python3 -I women.py check [id ...]
    python3 -I women.py install <dir> <id> ...      <id>.png and <id>_black.png
    python3 -I women.py table [id ...]              her line for src/people3.js
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import core as C
import grids_shared as GS
import grids_f as GF
import hair_f as HF
import women_g as G
import women_nw_g as NW
import garment_motion_run_f as MR

FACE = dict(G.FACE, W=NW.FACE_W)
SKINLINE = '#5c2b1f'            # the outline of bare skin: a warm dark brown
NAMED = ('OLD', 'GLASSES', 'SPECS', 'BROW', 'AGE')


def part(rows):
    """a typed part: its rows may stop at their last pixel; a blank inside a row is empty"""
    rows = [r.replace(' ', '.') for r in (rows.strip('\n').split('\n') if isinstance(rows, str) else rows)]
    w = max(map(len, rows))
    return [r.ljust(w, '.') for r in rows]


def palette(who, look='day'):
    return {'o': C.OUTLINE, 'S': SKINLINE, **G.WOMEN[who]['pal'], **(NW.BLACK[who]['pal'] if look == 'black' else {})}


def typed(who, f):
    """her typed parts for a facing, back to front"""
    return G.WOMEN[who].get(f) or NW.NW.get(who, {}).get(f)


def profile(who, f):
    """her side face: the player's, or one of the two others (women_g.NOSES) by her 'face' """
    x, y, rows = G.PROFILE[f]
    rows, own = part(rows), G.NOSES.get(G.WOMEN.get(who, {}).get('face'), {}).get(f, {})
    return x - (f == 'W'), y, [own.get(i, ('.' if f == 'W' else '') + r) for i, r in enumerate(rows)]


def placed(p, f, who=None):
    """a typed entry -> [(rows, x, y), ...]"""
    name, dx, dy = p if isinstance(p[0], str) and len(p) == 3 and not isinstance(p, str) else (p, 0, 0)
    if name == 'HEAD':
        got = [profile(who, f)] if f in 'EW' else [HF.BALD[f]] + ([FACE[f]] if f in FACE else [])
        got += [G.AGES[G.WOMEN[who]['age']][f]] if f in G.AGES.get(G.WOMEN.get(who, {}).get('age'), {}) else []
    elif name in NAMED:
        got = [getattr(G, name)[f]]
    else:
        got = [G.ARMS.get(name) or NW.LOW[name]] if isinstance(name, str) else [name]
    return [(part(rows), x + dx, y + dy) for x, y, rows in got]


def mourning(role, rows, n, kind, edge='o', skirt=None):
    """her mourning clothes: the neckline closed, the sleeves long"""
    if role == 'body':
        rows = [r.replace(edge, 'o') for r in rows]
        return rows[:1] + [r.translate(CLOSED) if i < (5 if skirt else n) else r.translate(STOCKINGS) if skirt and i > skirt else r for i, r in enumerate(rows[1:], 1)]
    return sleeved(rows, 'long', edge=edge) if role in ('L', 'R', 'near') and kind != 'long' and not any('q' in r for r in rows) else rows


def parts(who, f, look='day'):
    """[(role, held, n, [(rows, x, y), ...]), ...]: her parts for a facing with what each does when she moves (women_nw_g.WALK)"""
    W, empty = NW.WALK.get(who), NW.EMPTY.get(who, {}).get(f, {})
    out = []
    for i, p in enumerate(typed(who, f)):
        role, _, n = (W[f][i] if W else 'head').partition(':')
        held, role, n = role.endswith('!'), role.rstrip('!'), int(n or 0)
        was, p = p, empty.get(i, p)
        if look == 'black':
            p = NW.BLACK[who].get(f, {}).get(i, p)
        if p is None:
            continue
        if role in ('hold', 'carry') and isinstance(p, str) and (look == 'black' or p is not was):        # nothing in it: the arm hangs and swings
            role = {'SL': 'L', 'SR': 'R'}.get(p[:2], 'near')
        got = placed(p, f, who)
        if i in empty and W.get('gloves'):
            got = [(gloved(W, rows), x, y) for rows, x, y in got]
        if look == 'black':
            got = [(mourning(role, rows, n, W['arm'], W.get('edge', 'o'), W.get('skirt')), x, y) for rows, x, y in got]
        out.append(('HEAD' if p == 'HEAD' or p[0] == 'HEAD' else role, held, n, got))
    return out


def layers(who, f, look='day'):
    return [L for _, _, _, got in parts(who, f, look) for L in got]


def chars(who, f, look='day'):
    return C.compose(layers(who, f, look))


# ---- the walk: the player's own passed walk (grids_shared, grids_f, sample.py): her legs, swinging arms, bob and sway -------------
LAG = [0, 0, 1, 1, 0, 0, 1, 1]          # sample.HEM_LAG: the hair's ends come a row late
SWING = [0, 1, 1, 1, 0, -1, -1, -1]     # a ponytail's lower half
HIPS = [0, 1, 1, 0, 0, -1, -1, 0]       # sample.APRON_LAG_E: what hangs at the hip, side on
CARRY = [(1, -1), (1, 0), (0, 0), (-1, 0), (-2, 0), (-1, 1), (0, 0), (1, 0)]     # a hand that holds something in front of her swings a little
CALM = {'back2': 'back1', 'fwd2': 'fwd1'}     # an arm that carries a tool doesn't swing as far
LONG = str.maketrans('UTRQ4321', 'qnmlnnml')
BARE = str.maketrans('UTRQ', '4332')
LIGHTER = str.maketrans('21', '32')
DARKER = str.maketrans('UTR4qnm', 'TRQ3nml')               # the far arm's sleeve lies in shade; its skin keeps its colour
SOLE = str.maketrans('e', 'X')
UNDER = {'boots': str.maketrans('NMHG', 'ZYXW'), 'bare': str.maketrans('NMHG', '3322')}     # what shows under a hem, if not stockings
STOCKINGS = str.maketrans('4321', 'NMHG')
LIT = str.maketrans('GHMWXY', 'HMNXYZ')
CLOSED = str.maketrans('4321b', 'TTRRR')


def shod(rows, high, cuff, front=False):
    """the player's walking legs in her own shoes: each leg's lowest `high` rows are shoe and the rest is trouser; the shoe's top row takes the
    cuff's letter. A leg that is off the ground (facing S and N) takes a step more light, so its knee and shoe show"""
    g = np.array([list(r.translate(SOLE)) for r in rows])
    todo = {(y, x) for y in range(4, g.shape[0]) for x in range(g.shape[1]) if g[y, x] not in '.o'}
    up, down = dict(zip('ZYXW', 'NMHG')), dict(zip('NMHG', 'ZYXW'))
    low = max(y for y, x in todo)
    while todo:
        leg, edge = set(), [todo.pop()]
        while edge:
            y, x = edge.pop()
            leg.add((y, x))
            for q in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if q in todo:
                    todo.discard(q)
                    edge.append(q)
        top = max(y for y, x in leg) - high + 1
        for y, x in leg:
            c = str(g[y, x])
            g[y, x] = up.get(c, c) if y < top else cuff if cuff and y == top else down.get(c, c)
            if front and top + high - 1 < low - 2:
                g[y, x] = str(g[y, x]).translate(LIT)
    return [''.join(r) for r in g]


def sleeved(rows, kind, shade=False, edge='o'):
    """the player's arm in her own sleeve: rolled = the player's, bare = skin all the way, long = her jacket down to a cuff over the hand;
    edge = the outline of bare skin"""
    rows = part(rows)
    if shade:
        rows = [r.translate(LIGHTER) for r in rows]
    rows = [r.replace('P', '2' if kind == 'bare' or set(r) & set('4321') else {'long': 'l'}.get(kind, 'Q')) for r in rows]
    if kind == 'bare':
        return [r.translate(BARE).replace('o', edge) for r in rows]
    if kind == 'long':
        rows = [r.replace(edge, 'o') for r in rows]
        n = max([i for i, r in enumerate(rows) if set(r) & set('4321')] or [len(rows) + 3]) + 1      # no hand to be seen: sleeve to the end
        cuff = n - 4
        return [r.translate(LONG) if i < cuff else r.translate(str.maketrans('4321', 'UTTR')) if i == cuff else r for i, r in enumerate(rows)]
    return rows


def trimmed(rows, cut):
    """an arm for somebody shorter: so many rows out of the sleeve"""
    rows = part(rows)
    return rows[:3] + rows[3 + cut:]


def moved(rows, x, y, n, dx, dy):
    """a part whose rows from n on hang loose: they go dx, dy further (the row over them is held where they leave a gap)"""
    out = [(rows[:n], x, y), (rows[n:], x + dx, y + n + dy)]
    return ([(rows[n - 1:n], x + dx, y + n)] if dy > 0 else []) + out


def hand(rows, x, y):
    """the middle column and the last row of an arm's hand"""
    got = [(x + i, y + j) for j, r in enumerate(rows) for i, c in enumerate(r) if c in '4321']
    low = max(j for _, j in got)
    xs = [i for i, j in got if j >= low - 1]
    return (min(xs) + max(xs)) // 2, low


def walk(who, f, k, look='day', bag=True):
    """walk frame k (0-7); bag False: without what hangs at her hip"""
    W, P = NW.WALK[who], parts(who, f, look)
    P = P if bag else [p for p in P if p[0] != 'hip']
    kind = W['arm'] if look == 'day' else 'long'
    edge = W.get('edge', 'o')
    dy, front, side = GS.BOB[k], f in 'SN', {'E': -1, 'W': 1}.get(f, 0)
    sx = {'S': GS.SWAY_S[k], 'N': -GS.SWAY_S[k]}.get(f, 0)
    legs = C.part({'S': GS.LEGS_S, 'N': GF.LEGS_N, 'E': GF.LEGS_E, 'W': GF.LEGS_W}[f][k])
    if W.get('skirt') and k in NW.FEET_SIDE.get(f, {}):       # under a hem only the feet show: typed so that both can be told apart
        legs = legs[:6] + part(NW.FEET_SIDE[f][k])
    legs = shod(legs, *W['shoe'], front)
    under = UNDER.get(W.get('under') if look == 'day' or W.get('under') == 'boots' else None, {})
    legs = [r.translate(under) for r in legs]
    low, cut = W.get('low', 0), W.get('cut', 0)          # a shorter person: her shoulders sit lower and her arms are rows shorter
    arms = {}
    laden = NW.HOLD.get(who, {}) if look == 'day' and who not in NW.EMPTY else {}
    holds = laden.get(f, (None,))[0]
    if front:
        for i, (s, pose) in enumerate(zip('LR', GS.ARMS_S[k])):
            if s == holds and f in W.get('calm', ''):
                pose = CALM.get(pose, pose)
            pose = W.get('swing', {}).get(f, {}).get(pose, pose)
            rows = sleeved(trimmed(NW.ARM_S[s][pose], cut), kind, s == 'R' or pose.startswith('back'), edge)
            arms[s] = (rows, NW.ARM_X[s] + sx + W.get('out', {}).get(f, (0, 0))[i], NW.ARM_Y + low + dy)
    else:
        near, far = GS.ARMS_E[k]
        if holds == 'near' and f in W.get('calm', ''):
            near = CALM.get(near, near)
        near = W.get('swing', {}).get(f, {}).get(near, near)
        x, rows = {'E': NW.ARM_E, 'W': NW.ARM_W}[f][near]
        arms['near'] = (sleeved(trimmed(rows, cut), kind, edge=edge), x, NW.ARM_Y + low + dy)
        busy = any(role in ('carry', 'hold') for role, *_ in P) and f not in W.get('free', '') or f in W.get('hidden', '')
        if far in NW.FAR[f] and not busy and not W.get('folded'):
            x, y, rows = NW.FAR[f][far]
            ax, ay = W.get('far', {}).get(f, (0, 0))
            arms['far'] = ([r.translate(DARKER) for r in sleeved(rows, kind, edge=edge)], x + ax, y + ay + dy)
    if W.get('pushed') and look == 'day':                # her sleeves are pushed to the elbow: the blouse under them down to the hand
        for a, (rows, x, y) in arms.items():
            n = min(i for i, r in enumerate(rows) if set(r) & set('4321')) - 1
            arms[a] = (rows[:n // 2] + [r.translate(str.maketrans('qnml', 'UTRQ')) if i < n - n // 2 else r for i, r in enumerate(rows[n // 2:])] + [], x, y)
    if who in NW.EMPTY and W.get('gloves'):
        arms = {a: (gloved(W, rows), x, y) for a, (rows, x, y) in arms.items()}
    tied = W.get('tie', {}).get(f)
    if look == 'day' and tied in arms:                  # her hair tie, on the wrist
        rows, x, y = arms[tied]
        n = max(i for i, r in enumerate(rows) if set(r) & set('4321')) - 3
        arms[tied] = (rows[:n] + [''.join('I' if c in '4321' else c for c in rows[n])] + rows[n + 1:], x, y)
    out = [arms['far']] if 'far' in arms else []
    for role, _, n, got in P:
        for rows, x, y in got:
            if role == 'body':
                b, h = rows[:n], W.get('skirt')
                if h and front:
                    for foot in (0, 1) if k in (3, 4, 5, 6) else (1, 0):
                        back = k in NW.FEET_BACK[f][foot]
                        a = [r.translate(under) for r in part(NW.FEET[f][back])]
                        out.append((a, (17, 25)[foot], max(NW.FEET_AT[f][foot][k], y + h + 2) - len(a) + 1))
                    late = {'S': GS.SWAY_S[k - 1], 'N': -GS.SWAY_S[k - 1]}[f]
                    out += [(b[h - 3:], x - late, y + h - 3 + dy), (b[10:h - 3], x - sx, y + 10 + dy), (b[6:10], x, y + 6 + dy), (b[:6], x + sx, y + dy)]
                elif h and W.get('short'):
                    for (what, fx, fy), dark in ((NW.STEPS[f][k][1], str.maketrans('ZYX', 'XXW')), (NW.STEPS[f][k][0], {})):
                        out.append(([r.translate(dark) for r in part(NW.FOOT[f][what])], fx, fy))
                    out += [(b[h - 4:], x + side * (k % 4 == 3), y + h - 4 + dy), (b[:h - 4], x, y + dy)]
                elif h:
                    hem = [r[:len(r) // 2] + r[len(r) // 2] + r[len(r) // 2:] for r in b[h - 4:]] if k % 4 < 2 else b[h - 4:]
                    out += [(legs[y + h - 48:], 14, y + h), (hem, x + side * (k % 4 == 3) - (k % 4 < 2) * (f == 'W'), y + h - 4 + dy), (b[:h - 4], x, y + dy)]
                elif front:
                    out += [(legs[:5], 17 - sx, 48), (legs[5:], 17, 53)]
                    out += [(b[10:], x - sx, y + 10 + dy), (b[6:10], x, y + 6 + dy), (b[:6], x + sx, y + dy)]
                else:
                    out += [(legs, 14, 48), (b, x, y + dy)]
            elif role in arms:
                hold = laden.get(f)
                got = [arms[role]]
                if hold and hold[0] == role:
                    hx, hy = hand(*arms[role])
                    got.insert(len(hold) - 4, (part(hold[3]), hx + hold[1], hy + hold[2]))     # under the fist; a fifth entry: over the wrist
                out += got
            elif role in ('head', 'HEAD', 'eyes'):
                out.append((rows, x + sx, y + dy))
            elif role == 'hair':
                out += moved(rows, x + sx, y + dy, n, side * LAG[k], LAG[k])
            elif role == 'tail':
                out += moved(rows, x + sx, y + dy, n, SWING[k] if front else side * LAG[k], LAG[k])
            elif role == 'hold':                        # both arms, or an arm and what lies in it: they go with the chest and settle a row late
                out.append((rows, x + (sx if front else (0, 1, 1, 0, 0, -1, -1, 0)[k] * -side), y + dy + (k in (2, 6))))
            elif role == 'carry':
                out.append((rows, x + max(CARRY[k][0], W.get('reach', -2)), y + CARRY[k][1] + dy))
            elif role == 'hip':
                out.append((rows, x + (-sx if front else HIPS[k]), y + dy + (LAG[k] if front else 0)))
    return out


RUNS = ('mae',)          # who has the hurried step
FAR_LEG = str.maketrans('NMHZYX', 'MHGYXW')


def run(who, f, k, look='day'):
    """frame k (0-7) of her hurried step: the player's own passed run (sample.run_S, run_E, run_N, run_W: legs, bent arms, lean, bob) in her clothes;
    for somebody in trousers"""
    import sample as SM
    W, dy, front, sign = NW.WALK[who], SM.RUN_BOB[k], f in 'SN', -1 if f == 'W' else 1
    kind, edge = W['arm'] if look == 'day' else 'long', W.get('edge', 'o')
    sx = {'S': GS.SWAY_S[k], 'N': -GS.SWAY_S[k]}.get(f, 0)
    out, arms = [], {}
    if front:
        table, sides, drop = (SM.RUN_ARMS_S, 'S', [(0, 0)] * 8) if f == 'S' else (SM.RUN_ARMS_N, 'N', SM.RUN_SHOULDER_N)
        for i, s in enumerate('LR'):
            pose = table[k][i]
            rows = sleeved(getattr(GF, 'ARM_RUN_' + sides + s)[pose], kind, s == 'R' or pose in ('elbow', 'back'), edge)
            arms[s] = (rows, GF.ARM_X['S'][i] + sx + W.get('out', {}).get(f, (0, 0))[i], 37 + dy + drop[k][i])
        legs, x = shod(C.part(getattr(GF, 'LEGS_RUN_' + f)[k][1]), *W['shoe'], True), {'S': 13, 'N': 17}[f]
        out += [(legs[:5], x - sx, 48 + dy), (legs[5:], x, 53 + dy)]
    else:
        near, far = GS.ARMS_E[k]
        A, L, lean = getattr(GF, 'ARM_RUN_%sN' % f), getattr(GF, 'LEGS_RUN_' + f), sign * SM.RUN_LEAN_E[0][2]
        x, y, rows = A[near]
        arms['near'] = (sleeved(rows, kind, edge=edge), x + lean, y + dy)
        if far != 'back1':
            x, y, rows = A[far]
            out.append(([r.translate(DARKER) for r in sleeved(rows, kind, edge=edge)], x + lean, y + dy))
        legs = C.compose([([r.translate(FAR_LEG) for r in shod(C.part(L[(k + 4) % 8][1]), *W['shoe'])], 12, 48 + dy), (shod(C.part(L[k][1]), *W['shoe']), 12, 48 + dy)])
        x, y, rows = MR.UNDER_APRON.get((f, k), (0, 0, ''))      # a driven knee as it is without the player's apron over it
        for j, r in enumerate(C.part(rows) if rows else []):
            legs[y + j, x:x + len(r)] = list(r)
        out.append(([''.join(r) for r in legs[48:]], 0, 48))
    head = 0 if front else sign * SM.RUN_HEAD_LEAN
    for role, _, n, got in parts(who, f, look):
        for rows, x, y in got:
            if role == 'body':
                b = rows[:n]
                out += [(b[10:], x - sx, y + 10 + dy), (b[6:10], x, y + 6 + dy), (b[:6], x + sx, y + dy)] if front else [
                    (b[i:j if j < 12 else n], x + sign * q, y + i + dy) for i, j, q in SM.RUN_LEAN_E]
            elif role in arms:
                out.append(arms[role])
            elif role in ('head', 'HEAD', 'eyes'):
                out.append((rows, x + sx + head, y + dy))
            elif role in ('hair', 'tail'):                       # its ends stream a little behind her
                out += moved(rows, x + sx + head, y + dy, n, SWING[k] if front and role == 'tail' else -(head > 0) - LAG[k] * (head > 0) or (head < 0) * (1 + LAG[k]), LAG[k])
    return out


def scrub(who, f, k):
    """on her knees with the brush, stroke k: out (0), and home again (1): arm and brush 3 px, her shoulders and head one"""
    if f not in NW.SCRUB[who]:
        return layers(who, f)
    body, (_, dx, dy), cloth, arm = NW.SCRUB[who][f]
    s = (1 if f == 'E' else -1) * (1 - k)
    return [(part(body[2]), *body[:2])] + [(rows, x + s, y) for rows, x, y in placed(('HEAD', dx, dy), f, who)] + [
        (part(cloth[2]), cloth[0] + s, cloth[1]), (part(arm[2]), arm[0] + 3 * s, arm[1])]


def unladen(who, f, k):
    """walk frame k (1-8) for feet_track.py: her legs and feet as they go under a skirt, her body cut short, nothing in her hands; None: her own frame will do"""
    W, k = NW.WALK[who], k - 1
    if not W.get('skirt'):
        return C.render(C.compose(walk(who, f, k, bag=False)), palette(who)) if any(p[0] == 'hip' for p in parts(who, f)) else None
    dy, out = GS.BOB[k], []
    if W.get('short') and f in 'EW':
        out = [(part(NW.FOOT[f][what]), x, y) for what, x, y in NW.STEPS[f][k]]
    elif f in 'EW':
        legs = C.part((GF.LEGS_E if f == 'E' else GF.LEGS_W)[k])
        out = [(legs[:6] + part(NW.FEET_SIDE[f][k]) if k in NW.FEET_SIDE[f] else legs, 14, 48)]
    else:
        for foot in (0, 1):
            a = part(NW.FEET[f][k in NW.FEET_BACK[f][foot]])
            out.append((a, (17, 25)[foot], NW.FEET_AT[f][foot][k] - len(a) + 1))
    for role, _, n, got in parts(who, f):
        out += [(rows[:10] if role == 'body' else rows, x, y + dy) for rows, x, y in got if role in ('body', 'HEAD')]
    return C.render(C.compose(out), palette(who))


def idle(who, f, k, look='day'):
    """idle frame k: 0 rest, 1 and 2 the breath (the shoulders settle a px, then the hair's ends), 3 the blink (facing N as frame 0)"""
    out = []
    for role, held, n, got in parts(who, f, look):
        if role == 'eyes' and k == 3:
            continue
        for rows, x, y in got:
            if role in ('L', 'R', 'near', 'hold') and k in (1, 2):
                out.append((rows[:3] + rows[4:], x, y + 1) if held else (rows, x, y + 1))
            elif role in ('hair', 'tail') and k == 2:
                out += moved(rows, x, y, n, 0, 1)
            else:
                out.append((rows, x, y))
        if role == 'HEAD' and k == 3 and f != 'N':
            x, y, rows = NW.BLINK_S if f == 'S' else GF.BLINK[f]
            if who in NW.BLINK:
                continue
            bx, by = (G.PROFILE.get(f) or HF.BALD[f])[:2]
            out.append((part(rows), x + got[0][1] - bx, y + got[0][2] - by))
    if who in NW.BLINK and k == 3 and f != 'N':         # her own lids, over everything on her face
        x, y, rows = NW.BLINK[who][f]
        out.append((part(rows), x, y))
    return out


# ---- a hand for whatever a scene gives them (OWNER_QUEUE 87: nobody's arm is ever drawn by a scene): women_nw_g.USE in her own sleeve
POSES = {'use': ('hold', 'lift', 'raise', 'give'), 'use2': ('lamp',)}
POSED = {'rolled': str.maketrans('87695P', '43243Q'), 'bare': str.maketrans('UTRQ87695P', '4332432432'), 'long': str.maketrans('UTRQ87695P', 'qnmlqnmUTl')}


def armed(who, f, pose):
    """the pose arm as typed, where it sits on her"""
    x, y, rows = NW.USE[f][pose]
    dx, dy = NW.FREE.get(who, {}).get('at', {}).get(f, (0, NW.WALK[who].get('low', 0)))
    return x + dx, y + dy, rows


def gloved(W, rows):
    """an arm's rows, its hand in the glove's letters for somebody who wears them (WALK's 'gloves')"""
    return [r.translate(str.maketrans('4321S', 'UTRQo')) for r in rows] if W.get('gloves') else rows


def use(who, f, pose, look='day'):
    """(the layers of her with that arm in the pose, the arm's place among them): what that hand held is put away, the rest stays"""
    W, P, mine = NW.WALK[who], parts(who, f, look), {'S': 'L', 'N': 'R'}.get(f, 'near')
    kind, edge = W['arm'] if look == 'day' else 'long', W.get('edge', 'o')
    free = NW.FREE.get(who, {})
    has = any(role == mine for role, *_ in P)
    out, at = [], None
    for role, _, _, got in P:
        if role == mine or role == 'hold' and not has:
            if at is None and f == 'S' and not has:             # both hands were full: the other arm hangs
                out.append((gloved(W, sleeved(NW.ARM_S['R']['mid'], kind, True, edge)), NW.ARM_X['R'], NW.ARM_Y))
            at = len(out) if at is None else at
        elif role == 'body' and f in free:
            x, y, rows = free[f]
            out.append((part(rows), x, y))
        elif not (role == 'drop' and look == 'day' and NW.HOLD.get(who, {}).get(f, '-')[0] == mine):
            out += got
    x, y, rows = armed(who, f, pose)
    rows = [r.translate(str.maketrans('UTRQ87695P', free['arm']) if free else POSED[kind]) for r in part(rows)]
    if kind == 'bare' and look == 'day':
        rows = [r.replace('o', edge) for r in rows]
    rows = gloved(W, rows)
    if at is None:                                              # hands folded into her body: the free arm comes right over it
        at = next(i for i, L in enumerate(out) if L[0] and i) if f == 'N' else 1
    at = {'S': len(out), 'N': 0 if pose == 'hold' else at}.get(f, at)
    out.insert(at, (rows, x, y))
    return out, at


def fingers(who, f, pose, look='day'):
    """that arm's hand alone, where it shows, to lie over the thing it holds"""
    out, at = use(who, f, pose, look)
    x, y, rows = armed(who, f, pose)
    raw, c = part(rows), C.compose(out)
    skin = {(x + i, y + j) for j, r in enumerate(raw) for i, ch in enumerate(r) if ch in '4321'}
    keep = {(x + i, y + j) for j, r in enumerate(raw) for i, ch in enumerate(r) if (x + i, y + j) in skin or
            ch == 'o' and any((x + i + dx, y + j + dy) in skin for dx in (-1, 0, 1) for dy in (-1, 0, 1))}
    over = C.compose(out[at + 1:]) if out[at + 1:] else np.full_like(c, '.')
    for yy in range(c.shape[0]):
        for xx in range(c.shape[1]):
            if (xx, yy) not in keep or over[yy, xx] != '.':
                c[yy, xx] = '.'
    return c


BEHIND = {('hold', 'N'), ('give', 'N')}      # that hand is on her far side: the thing first, then she


def grip(who, f, pose, hang=False):
    """where the thing is, px from her feet (24, 60), as people_t.grip has it: in the fist [x, y], its middle, or the palm it stands on; hanging (a
    lantern, a bag) [x, y, y2], the plumb line, the row the wire lies on over the knuckles, the row the thing's top is in. A 1 at the end: BEHIND"""
    x, y, rows = armed(who, f, pose)
    at = [(x + i, y + j) for j, r in enumerate(part(rows)) for i, ch in enumerate(r) if ch in '4321']
    if not at:                                               # from behind her body hides that hand: it is where it is seen from the front
        (sx, sy, rows), y = armed(who, 'S', pose), y - NW.USE[f][pose][1]
        sy = NW.USE['S'][pose][1] + y
        at = [(47 - sx - i, sy + j) for j, r in enumerate(part(rows)) for i, ch in enumerate(r) if ch in '4321']
    a, c = min(p[0] for p in at), max(p[0] for p in at)
    b, d = min(p[1] for p in at), max(p[1] for p in at)
    mid, last = (a + c) // 2 - 24, [1] * ((pose, f) in BEHIND)
    if hang:
        return [mid, b - 60, d + 1 - 60] + last
    return [mid, b - 60 if (pose, f) == ('give', 'S') else (b + d) // 2 - 60] + last


# frames a second where the ground isn't known, frames a metre up and down the screen (2 px a frame; side on 3 px but for Agnes's short steps), and how
# fast she walks, metres a second: never over 20 frames a second (people3.js pe3Top)
PACE = {'agnes': 'fps:12,fpm:16,ns:16,v:.8', **{w: 'fps:%d,ns:16,v:%s' % (n, v) for w, n, v in (
    ('mae', 13, '1.25'), ('june', 13, '1.25'), ('nell', 13, '1.2'), ('iris', 12, '1.15'), ('maud', 12, '1.1'), ('cora', 12, '1.1'), ('tess', 11, '1.05'),
    ('ida', 11, 1), ('orla', 10, '.95'), ('della', 10, '.95'), ('nan', 10, '.95'), ('vera', 13, '1.25'),
    ('hester', 11, '.95'), ('rand', 10, '.9'), ('jean', 13, '1.2'), ('thrale', 12, '1.1'), ('winifred', 11, 1),
    ('hettie', 10, '.85'), ('marian', 11, 1), ('silence', 11, 1), ('mercy', 13, '1.2'))}, 'ada': 'fps:12,fpm:16,ns:16,v:.8', 'ruth': 'fps:12,ns:16,v:1.1'}


def resting(who, f):
    """the hand that holds things in the standing frame, px from her feet: her right one, from the side the near one"""
    P = parts(who, f)
    if who in NW.FREE and f in NW.FREE[who]:                    # folded hands are typed into the body: its skin below the breast
        P = [('hold', 0, 0, [([r if j > 7 else '.' for j, r in enumerate(rows)], x, y)]) for role, _, _, got in P if role == 'body' for rows, x, y in got]
    for want in ({'S': 'L', 'N': 'R'}.get(f, 'near'), 'hold'):
        bare = lambda rows: [r.translate(str.maketrans('UTRQ', '4321')) if NW.WALK[who].get('gloves') else r for r in rows]
        H = [hand(bare(L[0]), *L[1:]) for role, _, _, got in P if role == want for L in got if any(set(r) & set('4321') for r in bare(L[0]))]
        if H:
            return [round(sum(h[0] for h in H) / len(H)) - 24, max(h[1] for h in H) - 60]
    return [0, -10]


def table(who):
    """her line in src/people3.js (pe3Row): height, pace, where the night finds her eyes, the bob, her hand, and her poses (pe3Use)"""
    js = lambda names, hang: ','.join('%s:%s' % (p, str([grip(who, f, p, hang) for f in 'SNEW']).replace(' ', '')) for p in names)
    tall = 62 - int(np.where((chars(who, 'S') != '.').any(1))[0].min())
    dx, dy = next((p[1:] for p in typed(who, 'E') if p[0] == 'HEAD' and p != 'HEAD'), (0, 0))
    eye = [-31 + dy - 2 * (who == 'mae'), -5 - dx, 5 + dx, -4, 3]
    bob = [[0] + [int(b) for b in GS.BOB], [0] + [int(b) for b in GS.SWAY_S]]
    more = ',clips:{run:{N:[16,8],W:[17,8],S:[18,8],E:[19,8]}}' if who in RUNS else ''       # after the poses' rows
    more = more or ',clips:{scrub:{N:[16,2],W:[17,2],S:[18,2],E:[19,2]}},poses:{scrub:[\'scrub\',[0,1],.35]}' * (who in NW.SCRUB)
    fast = ',run:[[0,1,0,-1,0,1,0,-1],%s,[3,3,3,3,3,3,3,3]]' % [int(b) for b in GS.SWAY_S] if who in RUNS else ''
    text = "  %s:pe3Row('%s',{h:%d,%s,eye:%s,bob:{walk:%s%s},hand:{%s}%s,\n    use:{row:8,row2:12,%s,hang:{%s}}%s})," % (
        who, who, tall, PACE.get(who, 'fps:12,ns:16,v:1.15'), eye, bob, fast, ','.join('%s:%s' % (f, resting(who, f)) for f in 'SNEW'), '',
        js(POSES['use'] + POSES['use2'], False), js(('hold', 'give', 'lamp'), True), more)
    return text.replace(', ', ',')


def frame(who, name, k, look='day'):
    """the sheet's frames: ('walk', 'idle', 'use' or 'use2', facing), column k; the walk's column 0 is the standing frame"""
    kind, f = name
    if kind == 'scrub':
        return C.compose(scrub(who, f, k))
    if kind == 'walk' and who in NW.UP:                       # she works on her knees and gets up to go
        return frame(NW.UP[who], name, k, look)
    if kind == 'walk' and NW.WALK[who].get('still'):
        return chars(who, f, look)
    if kind == 'run':
        return C.compose(run(who, f, k, look))
    if kind in POSES:
        n = POSES[kind]
        return np.full((64, 48), '.') if k % 4 >= len(n) else fingers(who, f, n[k % 4], look) if k > 3 else C.compose(use(who, f, n[k], look)[0])
    return C.compose(idle(who, f, k, look) if kind == 'idle' else walk(who, f, k - 1, look) if k else layers(who, f, look))


CLIPS = {'walk': 9, 'idle': 4, 'use': 8, 'use2': 8}


def clips(who):
    return dict(CLIPS, run=8) if who in RUNS else dict(CLIPS, scrub=2) if who in NW.SCRUB else CLIPS


def sheet(who, look):
    """spr/v3/people/<id>.png: 48x64 frames, rows walk N W S E (standing, then eight steps), idle N W S E (rest, breath, breath, blink), then her
    poses (POSES) use and use2, N W S E: the page's poses, and four columns on the same hands alone, to lie over the thing; then, for RUNS, eight steps in a hurry, N W S E"""
    im = Image.new('RGBA', (9 * 48, 4 * len(clips(who)) * 64), (0, 0, 0, 0))
    for r, (kind, f) in enumerate([(kind, f) for kind in clips(who) for f in 'NWSE']):
        for k in range(clips(who)[kind]):
            im.paste(Image.fromarray(C.render(frame(who, (kind, f), k, look), palette(who, look))), (k * 48, r * 64))
    return im


def check(who):
    bad = []
    names = [('stand', f, None, 'day') for f in 'SENW' if typed(who, f)]
    if who in NW.WALK:
        names += [(kind, f, k, look) for look in ('day', 'black') for kind, n in clips(who).items() for f in 'NWSE' for k in range(n)]
    for kind, f, k, look in names:
        c = chars(who, f) if k is None else frame(who, (kind, f), k, look)
        if kind in POSES and (c == '.').all() and k >= len(POSES[kind]):     # no such pose, or a hand that is behind her
            continue
        at = '%s %s %s %s%s' % (who, look, kind, f, '' if k is None else ' %d' % k)
        miss = {str(v) for v in np.unique(c)} - set(palette(who, look)) - {'.'}
        if miss:
            bad.append('%s: letters with no colour %s' % (at, sorted(miss)))
        ys, xs = np.where(c != '.')
        if (not (kind == 'walk' and k or kind == 'run' or kind in POSES and k > 3) and ys.max() != 61) or xs.min() < 1 or xs.max() > 46 or ys.min() < 1 or ys.max() > 63:
            bad.append('%s: past the frame or off the ground: x %d-%d, y %d-%d' % (at, xs.min(), xs.max(), ys.min(), ys.max()))
    return bad


if __name__ == '__main__':
    a = sys.argv[1:] or ['check']
    if a[0] == 'check':
        bad = [b for w in (a[1:] or G.WOMEN) for b in check(w)]
        print('\n'.join(bad) or 'women check: clean')
        sys.exit(bool(bad))
    if a[0] == 'table':
        for w in a[1:] or G.WOMEN:
            print(table(w))
    if a[0] == 'install':
        os.makedirs(a[1], exist_ok=True)
        for w in a[2:]:
            for look, name in (('day', ''), ('black', '_black')):
                sheet(w, look).save(os.path.join(a[1], w + name + '.png'), optimize=True)
            print('wrote', w)
