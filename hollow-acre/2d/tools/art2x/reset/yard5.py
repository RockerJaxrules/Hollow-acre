#!/usr/bin/env python3
"""yard5.py: the farmhouse yard after round 4. What both critics preferred is locked; two pieces had one round more (yard5_f.py: the fence going
away, the woodpile); the rest are stand-ins, parked.

  python3 yard5.py lock | locks | check | show <dir> | export <dir>
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import yard2 as Q2
import yard3 as Q3
import yard4 as Q4
import yard_f as Y
import yard2_f as Z
import yard4_f as X4
import yard5_f as X5

arr = Q3.arr
_N = {}


def _night(mode):
    if not _N:
        _N.update(Q4.views())
    return np.dstack([np.asarray(_N[mode]), np.full((Q2.VH, Q2.VW), 255, np.uint8)])


LOCKS = {'yard_house_r4': (X4.house4, "the house, its rocker and boots where they stand: day 7.5 / 7.5, dusk 7.5 / 7.5, night 7.5 / 7.5, over its round 3 lock in both"),
         'yard_well_r4': (lambda: {'well': X4.well4()}, 'the well, its crank on the drum: 7 / 7'),
         'yard_block_r4': (lambda: {'block': X4.block3()}, 'the chopping block: 7 / 7'),
         'yard_fence_r4': (X4.fence_across, "the run across, its posts of different heights: 6.5 / 6"),
         'yard_shadows_r4': (lambda: {'shadows': Q4.shadows(False)}, 'how heavy things meet the ground: 6.5 / 6.5'),
         'yard_light_r4': (lambda: {'dusk': _night('dusk'), 'night': _night('night')}, "dusk and night as yard4.grade() lights them: 7.5 / 7.5 each. They hold round 4's stand-ins too, so they change when those do")}


def lock():
    for n, (f, note) in LOCKS.items():
        d = os.path.join(HERE, 'locked', n)
        if os.path.exists(d):
            print(n, 'is locked already')
            continue
        P = {k: arr(c) for k, c in f().items()}
        os.makedirs(d)
        for k, a in P.items():
            Image.fromarray(a).save(os.path.join(d, k + '.png'))
        json.dump({'piece': n, 'round': 4, 'scores': note, 'drawn_by': 'yard4.py' if n[5:] in ('shadows_r4', 'light_r4') else 'yard4_f.py', 'files': {k: [a.shape[1], a.shape[0]] for k, a in P.items()}},
                  open(os.path.join(d, 'item.json'), 'w'), indent=1)
        print(n, 'locked:', ', '.join(P))


def check_locks():
    out = Q4.check_locks()
    for n, (f, _) in LOCKS.items():
        df = 0
        for k, c in f().items():
            a, b = np.asarray(Image.open(os.path.join(HERE, 'locked', n, k + '.png')).convert('RGBA')), arr(c)
            df += int((np.where(a[..., 3:] > 0, a, 0) != np.where(b[..., 3:] > 0, b, 0)).any(-1).sum()) if a.shape == b.shape else 10 ** 6
        out.append((n, df))
    return out


class _New:
    """round 4's yard with this round's two pieces in it, for as long as the block lasts"""
    def __enter__(s):
        s.old = X4.fence_away, X4.woodpile, X4.FBAY, dict(Q4._R)
        X4.fence_away, X4.woodpile, X4.FBAY = X5.fence_away, X5.woodpile, X5.BAY
        Q4._R.clear()

    def __exit__(s, *a):
        X4.fence_away, X4.woodpile, X4.FBAY = s.old[:3]
        Q4._R.clear()
        Q4._R.update(s.old[3])


def views():
    with _New():
        return Q4.views()


def check():
    R = []

    def t(ok, s):
        R.append(bool(ok))
        print(('ok    ' if ok else 'FAIL  ') + s)
    L = check_locks()
    t(not any(d for _, d in L), '%d locks, 0 px differ %s' % (len(L), [q for q in L if q[1]] or ''))
    V = X5.fence_away()
    run = []
    for c in V.values():                                                                          # the high rail's left edge, row by row, between the posts
        rows = range(12, X5.BAY + 35 - 34)
        run.append({int(np.nonzero(c.m[y, 8:])[0].min()) + 8 for y in rows if y > 38})
        rail = {tuple(np.nonzero((c.a[y, 9:14, :3] != np.array(Y.rgb(Y.OUT))).any(1))[0]) for y in rows if y > 38}
        t(len(rail) == 1, 'going away: the rail is one width and never steps aside')
    t(all(len(r) == 1 for r in run), 'going away: its edge stays in one column %s' % run)
    lum = lambda a: a[..., :3].astype(float) @ np.array([.299, .587, .114])
    top = [lum(c.a[c.h - 38:c.h - 28, 8:16]).max() for c in V.values()]
    face = [np.median(lum(c.a[c.h - 20:c.h - 6, 8:16])) for c in V.values()]
    t(min(top) > 190 and min(a - b for a, b in zip(top, face)) > 90, "sawn tops %s against the posts' faces %s" % ([int(v) for v in top], [int(v) for v in face]))
    a, b = X5.woodpile(), X4.woodpile()
    inn = np.zeros_like(a.m)
    inn[8:44, 9:60] = True
    la, lb = lum(a.a)[inn & a.m], lum(b.a)[inn & b.m]
    t(np.percentile(la, 75) - np.percentile(la, 15) > 90, 'the woodpile, ends against the gaps: %.0f (round 4: %.0f)' % (np.percentile(la, 75) - np.percentile(la, 15), np.percentile(lb, 75) - np.percentile(lb, 15)))
    t((a.m == b.m).mean() > .99, 'every piece of wood lies where it lay')
    q = arr(X5.woodpile())
    t((q == arr(a)).all(), 'drawn twice, the same')
    print('%d ok, %d failed' % (sum(R), len(R) - sum(R)))
    return all(R)


def export(out):
    """round 4's export with what was adopted under its plain name, and this round's two pieces in place of round 4's"""
    with _New():
        Q4.export(out)
    p = os.path.join(out, 'yard.json')
    J = json.load(open(p))
    P = J['pieces']
    keys = ('src', 'moon')
    for b in [n for n in P if n.endswith('_b') and ('pending' in P[n]) and 'beside its lock' in P[n]['pending']] + [n for n in P if n.startswith('farmhouse_b_') and 'shadow' not in n]:
        a = b.replace('farmhouse_b_', 'farmhouse_') if b.startswith('farmhouse_b_') else b[:-2]
        if b not in P or a not in P:
            continue
        o, n = P[a], P.pop(b)
        for k in keys:
            if n.get(k):
                os.replace(os.path.join(out, n[k]), os.path.join(out, o.get(k) or n[k].replace(b, a)))
                n[k] = o.get(k) or n[k].replace(b, a)
        n.pop('pending', None)
        n['locked'] = 'round 4, adopted'
        P[a] = n
    for n, q in P.items():
        if n[:7] == 'fence_v' and 'shadow' not in n:
            q['pending'] = 'round 5'
            q['short_bay'] = 'yard5_f.fence_away(bay) draws any bay from 32 px up'
        elif n == 'woodpile':
            q['pending'] = 'round 5'
        elif n.startswith('oak_') and 'shadow' not in n:
            q['pending'] = "round 4, at its bar (7 / 7 against 7.5 / 7.5); being set beside today's"
        elif n == 'loose_log':
            q['pending'] = 'round 4, seen only in the yard'
        elif n.startswith('bush_') and 'shadow' not in n:
            q.pop('pending', None)
            q['stand_in'] = "round 4: better than today's, short of its bar"
    J['about'] = J['about'].replace('round 4', 'round 5').replace('; a name ending in _b is a correction beside its lock, not adopted yet', '')
    J['ground']['standing'] = "grass, its edge, the dirt and the soil are round 4's stand-ins: better than today's, short of their bar, parked"
    json.dump(J, open(p, 'w'), indent=1)
    F = [f for q in P.values() for f in (q['src'], q.get('moon')) if f]
    miss = [f for f in F if not os.path.exists(os.path.join(out, f))]
    assert not miss, miss
    print('%d pieces, %d files' % (len(P), len(os.listdir(out))))


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'locks'
    if c == 'lock':
        lock()
    elif c == 'check':
        sys.exit(0 if check() else 1)
    elif c == 'export':
        export(sys.argv[2])
    elif c == 'show':
        os.makedirs(sys.argv[2], exist_ok=True)
        for m, im in views().items():
            im.resize((im.width * 2, im.height * 2), 0).save(os.path.join(sys.argv[2], 'yard5_%s.png' % m))
    else:
        L = check_locks()
        for q in L:
            print('%s: %d px differ' % q)
        sys.exit(1 if any(d for _, d in L) else 0)
