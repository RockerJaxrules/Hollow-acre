#!/usr/bin/env python3
"""street.py: the houses either side of Coyle's, stood on Main Street: ROUND 1. Agnes's house at x 104 and the post office at x 128, each on its own
stretch of the street, laid out in the valley's own paces. The ground, the shade and the light are town.py's.

  python3 street.py show <dir> | check | export <dir>
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import yard as Q1
import yard_f as Y
import yard2_f as Z
import yard4_f as X4
import churchyard_f as F
import churchyard as CY
import town_f as T
import town as Q
import street_f as S

I, piece, put, foot = Q.I, Q.piece, Q.put, Q.foot
AG = Q.Place('agnes', 832, 560, 104, 20.6, 416, 300, (72, 50, 712, 410))
PO = Q.Place('post', 832, 560, 128, 20.6, 416, 300, (96, 58, 736, 418))
HER = {'agnes': (420, 366), 'post': (412, 366)}


def rows(p, sky='day', who=True):
    """(name, foot row, piece, canvas x, canvas y). sky: day, night"""
    lit_ = sky != 'day'
    A = []
    st = piece('store' + '_lit' * lit_, lambda: T.store(lit_))
    put(A, 'store', st, *p.at(116, 20.6), T.MID, T.TF)
    if p is AG:
        put(A, 'agnes', piece('agnes' + '_lit' * lit_, lambda: S.agnes(lit_)), p.x0, p.y0, S.ADX, S.AFT)
        put(A, 'pots', piece('pots', lambda: S.pots(0)), p.x0 - 38, p.y0 + 6, 23, 37)
        put(A, 'pots', piece('pots1', lambda: S.pots(1)), p.x0 + 42, p.y0 + 6, 23, 37)
        for x in (99.0, 108.7):                                                                        # clear of the house; out at night, both: hers is the light on this side
            put(A, 'lamp', piece('lamp', lambda: F.lamp(False)), *p.at(x, 22.5), F.LAMPX, F.LAMPF)
        put(A, 'sacks', piece('sacks', T.sacks), *p.at(110.92, 20.64), 26, 40)
        T_ = ((3, 186, 246), (5, 612, 206))
        B_ = (('gold', 1, 238, 276), ('gold', 3, 556, 272), ('gold', 2, 116, 280))
    else:
        put(A, 'post', piece('post' + '_lit' * lit_, lambda: S.post(lit_)), p.x0, p.y0, S.PDX, S.PFT)
        put(A, 'mailbox', piece('mailbox', S.mailbox), *p.at(131.7, 21.2), 15, 41)
        put(A, 'deadbox', piece('deadbox', S.deadbox), p.x0 + 66, p.y0 + 13, 24, 40)
        put(A, 'trolley', piece('trolley', S.trolley), p.x0 - 130, p.y0 + 12, 30, 49)
        put(A, 'planter', piece('planter', T.planter), *p.at(121.4, 21.5), piece('planter', T.planter).w // 2, foot(piece('planter', T.planter)))
        put(A, 'hydrant', piece('hydrant', T.hydrant), *p.at(123.4, 22.3), piece('hydrant', T.hydrant).w // 2, foot(piece('hydrant', T.hydrant)))
        for x in (133.4,):
            put(A, 'lamp', piece('lamp' + '_lit' * lit_, lambda: F.lamp(lit_)), *p.at(x, 22.5), F.LAMPX, F.LAMPF)
        T_ = ((5, 232, 222), (3, 664, 250))
        B_ = (('gold', 3, 268, 274), ('gold', 1, 576, 274), ('gold', 5, 750, 278))
    for (sd, x, y) in T_:
        put(A, 'oak', piece('oak%d' % sd, lambda: X4.oak(sd)), x, y, X4.OW // 2, X4.OH - 8)
    for (k, sd, x, y) in B_:
        put(A, 'bush', piece('bush%d' % sd, lambda: X4.bush(k, sd)), x, y, X4.BUW // 2, X4.BUH - 5)
    put(A, 'path', piece('path', S.path), p.x0 - (0 if p is PO else 1), p.y0 - 4, 28, 2)
    if who:
        x, y = HER[p.name]
        A.append(('her', y, CY._cv(np.asarray(Q1.her())), x - 24, y - 61))
        if lit_:
            A.append(('handlamp', y + .1, piece('handlamp', S.handlamp), x + 9, y - 22))
    return A


def lights(p, sky):
    x, y = p.at(116, 20.6)
    a, b = HER[p.name]
    A = [(a + 14, b, 14, 58, 34, .62, {'soft': 1})]                                                                    # her own lantern: she can always be seen
    A += [(x - 74, y - 6, 60, 108, 66, .74), (x + 73, y - 6, 60, 108, 66, .74), (x, y - 8, 74, 92, 78, .86)]
    if p is AG:
        A += [(p.x0 + 56, p.y0 - 6, 62, 108, 62, 1.0, {'under': p.y0 - S.AFT + 157}), (p.x0 - 66, p.y0 - 2, 44, 60, 36, .24)]
    else:
        A += [(p.x0 + 30, p.y0 - 2, 54, 66, 46, .74), (p.x0 - 62, p.y0 - 4, 46, 70, 42, .62)]
        A += [(x_ + F.LAMPX, y_, 72, 92, 46, .46, {'soft': 1}) for (n, y_, c, x_, yy) in rows(p, sky, False) if n == 'lamp']
    return A


# town.py's shade and light ask for these by name; for its own places it keeps its own
_rows, _lights = Q.rows, Q.lights
Q.rows = lambda p, sky='day', who=True: rows(p, sky, who) if p in (AG, PO) else _rows(p, sky, who)
Q.lights = lambda p, sky: lights(p, sky) if p in (AG, PO) else _lights(p, sky)
Q.UNLIT.update({'agnes': ('agnes_out', lambda: S.agnes(False, False)), 'post': ('post', lambda: S.post()), 'handlamp': ('handlamp_out', lambda: S.handlamp(False))})
Q.BURN.update({('post', 'lamp'): .55})
Q.EMIT.update({'agnes': S.burns(), 'post': S.burns_post()})
Q.HOUSE.update({'agnes': (20, 242), 'post': (14, 218)})
Q.LONG.update({'agnes': 44, 'post': 36})
Q.FEET.update({'pots': 5, 'mailbox': 6, 'deadbox': 9, 'trolley': 8, 'path': 0, 'handlamp': 0})


def GROUND(p):
    if p.name not in Q._G:
        Q._G[p.name] = Q.ground_store(p, 1000 if p is AG else 2000)
    return Q._G[p.name].copy()


_ground = Q.GROUND
Q.GROUND = lambda p: GROUND(p) if p in (AG, PO) else _ground(p)
FRAMES = ((AG, 'day'), (AG, 'night'), (PO, 'day'), (PO, 'night'))


def view(p, sky='day', who=True):
    return Q.grade(p, Q.compose(p, sky, who), sky, who)


def show(out):
    os.makedirs(out, exist_ok=True)
    for (p, sky) in FRAMES:
        view(p, sky).crop(p.frame).save(os.path.join(out, '%s_%s.png' % (p.name, sky)))


def pieces():
    """name: (piece, foot, note)"""
    a, b = (S.ADX, S.AFT), (S.PDX, S.PFT)
    return {'agnes': (S.agnes(), a, 'by day. Her porch light burns at every hour'), 'agnes_lit': (S.agnes(True), a, 'by night. Upstairs a night light, in the room kept as it was'),
            'agnes_out': (S.agnes(False, False), a, 'the porch light out: only if the story puts it out'),
            'post': (S.post(), b, ''), 'post_lit': (S.post(True), b, 'one lamp, over the boxes; the room with the parcels is dark'),
            'mailbox': (S.mailbox(), (15, 41), ''), 'deadbox': (S.deadbox(), (24, 40), "June's dead-letter box, full"), 'deadbox_empty': (S.deadbox(False), (24, 40), 'when the letters have gone out'),
            'trolley': (S.trolley(), (30, 49), ''), 'pots': (S.pots(0), (23, 37), ''), 'pots_b': (S.pots(1), (23, 37), ''),
            'path': (S.path(), (28, 2), 'flat: laid on the ground before anything that stands; its foot point goes at the front of the step')}


def check():
    R = []

    def t(ok, s):
        R.append(bool(ok))
        print(('ok    ' if ok else 'FAIL  ') + s)
    P, P2 = pieces(), pieces()
    t(all((P[n][0].a == P2[n][0].a).all() for n in P), '%d pieces, drawn twice, the same to the pixel' % len(P))
    bad, out = [], np.array(Y.rgb(F.OUT))
    for n, (c, ft, _) in P.items():
        if n == 'path':
            continue
        m = c.m
        if not (0 <= ft[0] < c.w and 0 <= ft[1] < c.h):
            bad.append(n + ' foot')
        if set(np.unique(c.a[..., 3])) - {0, 255}:
            bad.append(n + ' alpha')
        for q, e in (('top', c.a[0][m[0]]), ('left', c.a[:, 0][m[:, 0]]), ('right', c.a[:, -1][m[:, -1]]), ('foot', c.a[-1][m[-1]])):
            if len(e) and (e[:, :3] != out).any():
                bad.append(n + ' cut at the ' + q)
        e = Y.edge(m)
        e[ft[1] - 8:] = False
        s = (c.a[e][:, :3] == out).all(1).mean()
        if s < .93:
            bad.append('%s outline %.2f' % (n, s))
    t(not bad, 'feet, alpha, outlines, nothing cut off: %s' % (bad or 'all'))
    q = {n: len(np.unique(c.a[c.m][:, :3], axis=0)) for n, (c, _, _) in P.items()}
    big = {n: k for n, k in q.items() if k > (74 if n[:5] in ('agnes', 'post', 'post_') else 40)}
    t(not big, 'colours in a piece: %s %s' % (q, big and 'TOO MANY'))
    g = lambda c: c.a[..., :3] @ np.array([.299, .587, .114])
    a, p = g(P['agnes'][0]), g(P['post'][0])
    v = (a[60:88, 28:60].mean(), a[60:88, 72:104].mean(), p[40:54, 84:108].mean(), p[38:47, 124:150].mean())
    t(v[0] > 1.35 * v[1] and v[2] > 1.35 * v[3], 'each gable has a lit slope and a shaded one: Agnes %.0f, %.0f; the post office %.0f, %.0f' % v)
    n_ = np.asarray(view(AG, 'night', False).convert('RGB')).astype(float) @ np.array([.299, .587, .114])
    x, y = AG.x0 + 56, AG.y0 - S.AFT + 166
    top = n_[AG.y0 - S.AFT + 130:AG.y0 - S.AFT + 148, AG.x0 + 20:AG.x0 + 90].mean()
    lamp, up, yard_ = n_[y - 2:y + 3, x - 2:x + 3].mean(), n_[AG.y0 - S.AFT + 120:AG.y0 - S.AFT + 130, AG.x0 - 82:AG.x0 - 66].mean(), n_[440:500, 300:500].mean()
    bay = n_[AG.y0 - S.AFT + 170:AG.y0 - S.AFT + 200, AG.x0 - 90:AG.x0 - 57].mean()
    t(lamp > 170 and up < bay < .5 * lamp and yard_ < 24 and top < 40, "at night: her porch light %.0f, the bay %.0f, the child's window %.0f, the roof over the light %.0f, the road %.0f" % (lamp, bay, up, top, yard_))
    n2 = np.asarray(view(PO, 'night', False).convert('RGB')).astype(float) @ np.array([.299, .587, .114])
    lx, ly = PO.at(133.4, 22.5)
    st_, bx = n2[ly - 84:ly - 60, lx - 8:lx + 9].max(), n2[PO.y0 - S.PFT + 136:PO.y0 - S.PFT + 150, PO.x0 - S.PDX + 37:PO.x0 - S.PDX + 53].max()
    t(bx > st_, 'by the post office the lamp over the boxes is %.0f, the street lamp %.0f' % (bx, st_))
    for p_, hw in ((AG, S.ADX - 14), (PO, 104)):
        e = p_.pc(p_.x0 - hw, 0)[0], p_.pc(p_.x0 + (110 if p_ is AG else 104), 0)[0]
        t(not (e[1] > 111.6 and e[0] < 120.4), '%s stands on its own lot: %.1f to %.1f; Coyle\'s is 111.6 to 120.4' % (p_.name, e[0], e[1]))
    step = {}
    for p_ in (AG, PO):
        W_ = np.zeros((p_.h, p_.w), bool)
        for (n, y, c, x, yy) in rows(p_, 'day', False):
            if n in ('agnes', 'post', 'store', 'path') or y < p_.y0:
                continue
            xs = np.nonzero(c.m[max(0, y - yy - 6):y - yy + 1].any(0))[0]
            W_[y - 6:y + 1, x + xs.min():x + xs.max() + 1] = True
        step[p_.name] = int(W_[p_.y0 + 2:p_.y0 + 60, p_.x0 - 13:p_.x0 + 14].sum())
    t(not any(step.values()), 'nothing stands before either door: %s' % step)
    print('%d ok, %d failed' % (sum(R), len(R) - sum(R)))
    return all(R)


def export(out):
    os.makedirs(out, exist_ok=True)
    J = {'about': "Agnes's house and the post office on Main Street, after the critics' round: the four pictures passed, the pieces are stand-ins, behind ?v3=1. 1 px = 1 game px, 32 px a pace. foot = the point that stands at (x, z): the middle of the door. Places are in the valley's own paces.", 'pieces': {}, 'place': {}}
    for n, (c, ft, note) in pieces().items():
        I(c).save(os.path.join(out, n + '.png'))
        Image.fromarray(Z.moon(c, 1.0)).save(os.path.join(out, n + '_moon.png'))
        J['pieces'][n] = {'src': n + '.png', 'moon': n + '_moon.png', 'w': c.w, 'h': c.h, 'foot': list(ft), 'state': 'stand-in', **({'note': note} if note else {})}
    B = J['pieces']
    for n in ('agnes', 'agnes_lit', 'agnes_out'):
        B[n]['box'] = [-120, -60, -28, 0]
        B[n]['box2'] = [-28, -60, 102, -25]
        B[n]['porch'] = {'box': [-26, -25, 102, 0], 'rail': [26, -10, 102, 0], 'note': 'she can walk on it, in from the steps'}
        B[n]['light'] = {'at_px': [56, -66], 'pool': {'at_px': [56, -6], 'half_width_px': 108, 'half_depth_px': 62}, 'not_above_px': 157 - S.AFT, 'note': 'the porch lamp, lit at every hour and the strongest light here. It hangs under the porch roof: it must not light anything of the house above this row. The bay is turned low, about a quarter as strong'}
    for n in ('post', 'post_lit'):
        B[n]['box'] = [-102, -60, 102, 0]
        B[n]['light'] = [32, -54]
    for p in (AG, PO):
        J['place'][p.name] = [[{'pots1': 'pots_b'}.get(k, k)] + p.pc(x + B[{'pots1': 'pots_b'}.get(k, k)]['foot'][0], y) for (n, y, c, x, yy) in rows(p, 'day', False) if n in ('agnes', 'post', 'pots', 'mailbox', 'deadbox', 'trolley', 'path') for k in [next(a for a, b in Q._C.items() if b is c)]]
        GROUND(p).convert('RGB').save(os.path.join(out, 'ground_%s.png' % p.name))
    J['light'] = {'note': "at night the two street lamps by Agnes's (100.4 and 107.4 in valley3.js) are out, so hers is the light on that side; my picture has them at 99.0 and 108.7, clear of the house. The one at 133.4 is on, about half as strong as the others, its pool with no edge you can see", 'her': 'my night pictures have her own lantern in them, so that she can be read against the dark', 'how': 'street.lights() gives every source, as town.lights() does'}
    json.dump(J, open(os.path.join(out, 'street.json'), 'w'), indent=1)
    print('%d pieces, %d files' % (len(B), len(os.listdir(out))))


if __name__ == '__main__':
    if sys.argv[1] == 'show':
        show(sys.argv[2])
    elif sys.argv[1] == 'check':
        sys.exit(0 if check() else 1)
    else:
        export(sys.argv[2])
