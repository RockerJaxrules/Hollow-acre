#!/usr/bin/env python3
"""women.py: the town's women on the player's rig (women_g.py types them facing S and E, women_nw_g.py facing N and W and how they walk)

    python3 -I women.py check [id ...]
    python3 -I women.py install <dir> <id> ...      <id>.png and <id>_black.png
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

FACE = dict(G.FACE, W=NW.FACE_W)
NAMED = ('GLASSES', 'SPECS', 'BROW', 'AGE')


def part(rows):
    """a typed part: its rows may stop at their last pixel; a blank inside a row is empty"""
    rows = [r.replace(' ', '.') for r in (rows.strip('\n').split('\n') if isinstance(rows, str) else rows)]
    w = max(map(len, rows))
    return [r.ljust(w, '.') for r in rows]


def palette(who, look='day'):
    return {'o': C.OUTLINE, **G.WOMEN[who]['pal'], **(NW.BLACK[who]['pal'] if look == 'black' else {})}


def typed(who, f):
    """her typed parts for a facing, back to front"""
    return G.WOMEN[who].get(f) or NW.NW.get(who, {}).get(f)


def placed(p, f):
    """a typed entry -> [(rows, x, y), ...]"""
    name, dx, dy = p if isinstance(p[0], str) and len(p) == 3 and not isinstance(p, str) else (p, 0, 0)
    if name == 'HEAD':
        got = [G.PROFILE[f]] if f in 'EW' else [HF.BALD[f]] + ([FACE[f]] if f in FACE else [])
    elif name in NAMED:
        got = [getattr(G, name)[f]]
    else:
        got = [G.ARMS[name]] if isinstance(name, str) else [name]
    return [(part(rows), x + dx, y + dy) for x, y, rows in got]


def mourning(role, rows, n, kind, edge='o'):
    """her mourning clothes: the neckline closed, the sleeves long"""
    if role == 'body':
        rows = [r.replace(edge, 'o') for r in rows]
        return rows[:1] + [r.translate(CLOSED) if i < n else r for i, r in enumerate(rows[1:], 1)]
    return sleeved(rows, 'long', edge=edge) if role in ('L', 'R', 'near') and kind != 'long' and not any('q' in r for r in rows) else rows


def parts(who, f, look='day'):
    """[(role, held, n, [(rows, x, y), ...]), ...]: her parts for a facing with what each does when she moves (women_nw_g.WALK)"""
    W = NW.WALK.get(who)
    out = []
    for i, p in enumerate(typed(who, f)):
        role, _, n = (W[f][i] if W else 'head').partition(':')
        held, role, n = role.endswith('!'), role.rstrip('!'), int(n or 0)
        if look == 'black':
            p = NW.BLACK[who].get(f, {}).get(i, p)
            if p is None:
                continue
        got = placed(p, f)
        if look == 'black':
            got = [(mourning(role, rows, n, W['arm'], W.get('edge', 'o')), x, y) for rows, x, y in got]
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
CALM = {'back2': 'mid', 'back1': 'mid', 'fwd2': 'fwd1'}     # an arm that carries a tool swings half as far
LONG = str.maketrans('UTRQ4321', 'qnmlnnml')
BARE = str.maketrans('UTRQ', '4332')
LIGHTER = str.maketrans('21', '32')
DARKER = str.maketrans('UTR4321qnm', 'TRQ3221nml')
SOLE = str.maketrans('e', 'X')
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
    if kind == 'bare':
        return [r.translate(BARE).replace('o', edge) for r in rows]
    if kind == 'long':
        rows = [r.replace(edge, 'o') for r in rows]
        n = max(i for i, r in enumerate(rows) if set(r) & set('4321')) + 1
        cuff = n - 4
        return [r.translate(LONG) if i < cuff else r.translate(str.maketrans('4321', 'UTTR')) if i == cuff else r for i, r in enumerate(rows)]
    return rows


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


def walk(who, f, k, look='day'):
    """walk frame k (0-7)"""
    W, P = NW.WALK[who], parts(who, f, look)
    kind = W['arm'] if look == 'day' else 'long'
    edge = W.get('edge', 'o')
    dy, front, side = GS.BOB[k], f in 'SN', {'E': -1, 'W': 1}.get(f, 0)
    sx = {'S': GS.SWAY_S[k], 'N': -GS.SWAY_S[k]}.get(f, 0)
    legs = shod(C.part({'S': GS.LEGS_S, 'N': GF.LEGS_N, 'E': GF.LEGS_E, 'W': GF.LEGS_W}[f][k]), *W['shoe'], front)
    arms = {}
    if front:
        for i, (s, pose) in enumerate(zip('LR', GS.ARMS_S[k])):
            rows = sleeved(NW.ARM_S[s][pose], kind, s == 'R' or pose.startswith('back'), edge)
            arms[s] = (rows, GF.ARM_X['S'][i] + sx + W.get('out', {}).get(f, (0, 0))[i], 37 + dy)
    else:
        near, far = GS.ARMS_E[k]
        if look == 'day' and W.get('calm') == f:
            near = CALM.get(near, near)
        at = lambda p: (GF.ARM_EN_X[p], 38, GF.ARM_EN[p]) if f == 'E' else GF.ARM_WN_WALK[p]
        x, y, rows = at(near)
        arms['near'] = (sleeved(rows, kind, edge=edge), x, y + dy)
        if not far.startswith('back') and not any(role == 'carry' for role, *_ in P):
            x, y, rows = at(far)
            arms['far'] = ([r.translate(DARKER) for r in sleeved(rows, kind, edge=edge)], x, y + dy)
    tied = W.get('tie', {}).get(f)
    if look == 'day' and tied in arms:                  # her hair tie, on the wrist
        rows, x, y = arms[tied]
        n = max(i for i, r in enumerate(rows) if set(r) & set('4321')) - 3
        arms[tied] = (rows[:n] + [''.join('I' if c in '4321' else c for c in rows[n])] + rows[n + 1:], x, y)
    out = [arms['far']] if 'far' in arms else []
    for role, _, n, got in P:
        for rows, x, y in got:
            if role == 'body':
                b = rows[:n]
                if front:
                    out += [(legs[:5], 17 - sx, 48), (legs[5:], 17, 53)]
                    out += [(b[10:], x - sx, y + 10 + dy), (b[6:10], x, y + 6 + dy), (b[:6], x + sx, y + dy)]
                else:
                    out += [(legs, 14, 48), (b, x, y + dy)]
            elif role in arms:
                hold = look == 'day' and NW.HOLD.get(who, {}).get(f)
                if hold and hold[0] == role:
                    hx, hy = hand(*arms[role])
                    out.append((part(hold[3]), hx + hold[1], hy + hold[2]))
                out.append(arms[role])
            elif role in ('head', 'HEAD'):
                out.append((rows, x + sx, y + dy))
            elif role == 'hair':
                out += moved(rows, x + sx, y + dy, n, side * LAG[k], LAG[k])
            elif role == 'tail':
                out += moved(rows, x + sx, y + dy, n, SWING[k] if front else side * LAG[k], LAG[k])
            elif role == 'carry':
                out.append((rows, x + CARRY[k][0], y + CARRY[k][1] + dy))
            elif role == 'hip':
                out.append((rows, x + (-sx if front else HIPS[k]), y + dy + (LAG[k] if front else 0)))
    return out


def idle(who, f, k, look='day'):
    """idle frame k: 0 rest, 1 and 2 the breath (the shoulders settle a px, then the hair's ends), 3 the blink (facing N as frame 0)"""
    out = []
    for role, held, n, got in parts(who, f, look):
        for rows, x, y in got:
            if role in ('L', 'R', 'near') and k in (1, 2):
                out.append((rows[:3] + rows[4:], x, y + 1) if held else (rows, x, y + 1))
            elif role in ('hair', 'tail') and k == 2:
                out += moved(rows, x, y, n, 0, 1)
            else:
                out.append((rows, x, y))
        if role == 'HEAD' and k == 3 and f != 'N':
            x, y, rows = NW.BLINK_S if f == 'S' else GF.BLINK[f]
            if who in NW.BLINK:
                continue
            out.append((part(rows), x, y + got[0][2] - (G.PROFILE.get(f) or HF.BALD[f])[1]))
    if who in NW.BLINK and k == 3 and f != 'N':         # her own lids, over everything on her face
        x, y, rows = NW.BLINK[who][f]
        out.append((part(rows), x, y))
    return out


def frame(who, name, k, look='day'):
    """the sheet's frames: ('walk' or 'idle', facing), column k; the walk's column 0 is the standing frame"""
    kind, f = name
    return C.compose(idle(who, f, k, look) if kind == 'idle' else walk(who, f, k - 1, look) if k else layers(who, f, look))


def sheet(who, look):
    """spr/v3/people/<id>.png: 48x64 frames, rows walk N W S E (standing, then eight steps), then idle N W S E (rest, breath, breath, blink)"""
    im = Image.new('RGBA', (9 * 48, 8 * 64), (0, 0, 0, 0))
    for r, (kind, f) in enumerate([(kind, f) for kind in ('walk', 'idle') for f in 'NWSE']):
        for k in range(9 if kind == 'walk' else 4):
            im.paste(Image.fromarray(C.render(frame(who, (kind, f), k, look), palette(who, look))), (k * 48, r * 64))
    return im


def check(who):
    bad = []
    names = [('stand', f, None, 'day') for f in 'SENW' if typed(who, f)]
    if who in NW.WALK:
        names += [(kind, f, k, look) for look in ('day', 'black') for kind, n in (('walk', 9), ('idle', 4)) for f in 'NWSE' for k in range(n)]
    for kind, f, k, look in names:
        c = chars(who, f) if k is None else frame(who, (kind, f), k, look)
        at = '%s %s %s %s%s' % (who, look, kind, f, '' if k is None else ' %d' % k)
        miss = {str(v) for v in np.unique(c)} - set(palette(who, look)) - {'.'}
        if miss:
            bad.append('%s: letters with no colour %s' % (at, sorted(miss)))
        ys, xs = np.where(c != '.')
        if (not (kind == 'walk' and k) and ys.max() != 61) or xs.min() < 1 or xs.max() > 46 or ys.min() < 1 or ys.max() > 63:
            bad.append('%s: past the frame or off the ground: x %d-%d, y %d-%d' % (at, xs.min(), xs.max(), ys.min(), ys.max()))
    return bad


if __name__ == '__main__':
    a = sys.argv[1:] or ['check']
    if a[0] == 'check':
        bad = [b for w in (a[1:] or G.WOMEN) for b in check(w)]
        print('\n'.join(bad) or 'women check: clean')
        sys.exit(bool(bad))
    if a[0] == 'install':
        os.makedirs(a[1], exist_ok=True)
        for w in a[2:]:
            for look, name in (('day', ''), ('black', '_black')):
                sheet(w, look).save(os.path.join(a[1], w + name + '.png'), optimize=True)
            print('wrote', w)
