#!/usr/bin/env python3
"""him_clothes_pop.py: does anything of what he wears underneath pop out? Every garment, every top x outer x bottom (and every shoe x bottom x outer), in
every frame of his sheets, laid the way the game lays them. Reads only the written sheets (spr/sh/pl/*_m.png), no browser; about a minute.

    python3 -I him_clothes_pop.py [<spr/sh/pl folder>] [items,...] [-v]        exit 1 when something pops
    python3 -I him_clothes_pop.py close [<spr/sh/pl folder>]                   crumbs that are left between two hems or beside a sleeve go into
           him_clothes_crumbs.json: the line of the garment on top closes over them (him_clothes_m.py write lays it; then close and write once more)

  STRIP    what shows of a top beside the coat over it shows in every step of a walk or run, or in none: its area never falls under half of its
           largest. (A strip that an arm covers in one step and frees in the next pops, side on most of all; not the open front of an open shirt, FRONT.)
  JUMP     no cell of an under-layer that shows in one step is gone in the next, unless an arm lies there: more than SLACK px of it is a fault.
  SPECK    no patch of one garment, or of his skin, smaller than 3 px stands alone.
  OUTSIDE  no cloth of an under-layer lies outside the outline of the coat over it (a longer top may hang out below the hem), and none shows through a
           closed one: no top below the collar, no trousers above the hem, no trousers at all under the overalls.
"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import him as H
import him_clothes_f as HC
import him_clothes_m as M

OPEN = ('overalls', 'jacket', 'openshirt', 'cardigan', 'vest', 'apron')     # what is worn under these may show in the front, seen from the front
BARE = ('overalls', 'apron', 'vest')                                        # no sleeves: the top's arms are its own
FRONT = ('openshirt',)       # worn open: side on two or three pixels of the top show down the whole front in every step; the arm that swings across them hides them, they don't pop
SLACK = 4
OWN = {'top': ('tee', 'pl_top_tee'), 'bottom': ('trousers', 'pl_bottom_trousers'), 'shoes': ('boots', 'pl_shoes_shoes')}
SKIN, HAIR = 5, 6
TOP = 28                        # (his clothes begin below this row: what lies above isn't read)
KIND = {'shoes': 1, 'bottom': 2, 'top': 3, 'outer': 4}
NAME = {v: k for k, v in KIND.items()}
NAME[SKIN] = 'skin'


def load(d):
    """{item: (frames, 64 - TOP, 48) uint8: 0 nothing, 1 outline, 2 cloth}, the frames' names"""
    ids, names = [], []
    for t in ('',) + tuple('_' + t for t in H.IN_SHEETS):
        for r, c, clip, f, k in M.cells(t[1:] or 'body'):
            ids.append((t, H.rows_in(t[1:]).index(r) if t else r, c))
            names.append((clip, f, k))

    def sheet(stem):
        a = {t: np.array(Image.open(os.path.join(d, stem + t + '_m.png')).convert('RGBA')) for t in {q[0] for q in ids}}
        a = np.stack([a[t][r * 64 + TOP:r * 64 + 64, c * 48:c * 48 + 48] for t, r, c in ids])
        o = np.array([int(H.HM.PAL['o'][i:i + 2], 16) for i in (1, 3, 5)], np.uint8)
        return np.where(a[..., 3] == 0, 0, np.where((a[..., :3] == o).all(-1), 1, 2)).astype(np.uint8)
    S = {i: sheet(HC.SLOT[i][1]) for i in M.ITEMS if os.path.exists(os.path.join(d, HC.SLOT[i][1] + '_m.png'))}
    for i, stem in OWN.values():
        S[i] = sheet(stem)
    S['base'], S['hair'] = sheet('pl_base'), sheet('pl_hair_shaggy')
    return S, names


def lay(S, look):
    """the frames of a look -> (who shows: KIND, SKIN, HAIR; is it cloth or outline)"""
    slot = lambda i: next((s for s, (n, _) in OWN.items() if n == i), None) or M.SLOT[i]
    order = sorted(look, key=lambda i: M.LAYERS.index(slot(i)) if i not in M.TALL else M.LAYERS.index('outer' if 'overalls' in look else 'bottom') + .5)
    who = np.where(S['base'] > 0, SKIN, 0).astype(np.uint8)
    fill = S['base'] == 2
    for i, k in [(i, KIND[slot(i)]) for i in order] + [('hair', HAIR)]:
        m = S[i] > 0
        who = np.where(m, np.uint8(k), who)
        fill = np.where(m, S[i] == 2, fill)
    return who, fill


def specks(who, fill):
    """the cells of patches of one or two pixels (eight neighbours count)"""
    c = np.where(fill, who, 0)[:, 30 - TOP:]
    p = np.pad(c, ((0, 0), (1, 1), (1, 1)))
    D = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]
    at = lambda q, a, b: q[:, 1 + a:q.shape[1] - 1 + a, 1 + b:q.shape[2] - 1 + b]
    same = [(at(p, a, b) == c) & (c > 0) for a, b in D]
    n = sum(s.astype(np.uint8) for s in same)
    pn = np.pad(n, ((0, 0), (1, 1), (1, 1)))
    two = np.zeros(c.shape, bool)
    for s, (a, b) in zip(same, D):
        two |= s & (n == 1) & (at(pn, a, b) == 1)
    out = np.zeros(who.shape, np.uint8)
    out[:, 30 - TOP:] = np.where((c > 0) & (n == 0), 1, np.where(two, 2, 0))
    return out


def rows_of(names):
    """[(clip, facing, the frames' places in order)]: one row of a sheet each"""
    out = {}
    for n, (clip, f, k) in enumerate(names):
        out.setdefault((clip, f), []).append((k, n))
    return [(c, f, [n for _, n in sorted(v)]) for (c, f), v in out.items()]


def arms(names):
    """where his arms lie in each frame, a pixel wider (a coat's sleeve), and how high his shoulders are"""
    A, dy = np.zeros((len(names), 64, 48), bool), np.zeros(len(names), int)
    for n, (clip, f, k) in enumerate(names):
        for name, rows, x, y in M.plain(clip, f, k):
            if name in ('darm', 'arm') or name == 'legs' and clip == 'act' and f == 'S':      # (on his haunches his thighs lie before him)
                for j, r in enumerate(rows):
                    for i, c in enumerate(r):
                        if c != '.':
                            A[n, y + j, x + i] = True
        t = [p[3] for p in M.plain(clip, f, k) if p[0] == 'tee']
        dy[n] = t[0] if t else 37
    return wide(A[:, TOP:]), dy


def wide(a):
    """a pixel more on every side"""
    p = np.pad(a, ((0, 0), (1, 1), (1, 1)))
    h, w = a.shape[1:]
    return np.any([p[:, 1 + i:1 + i + h, 1 + j:1 + j + w] for i in (-1, 0, 1) for j in (-1, 0, 1)], axis=0)


GAIT = ('walk', 'run')
RAISED = H.SWINGS['axe'] + H.SWINGS['pick']      # (JUMP: into and out of frame 2 of these, and nowhere else, what shows may stay at the belt)
WAIT = ()                         # (rows whose arms are being drawn again: counted apart until they are in, never closed)
ARMS = {'skin': ('rod',)}      # (single pixels of his own raised arms, him_t.py: the rod's are drawn again)


def near_air(who):
    """cells of the figure beside an empty one (eight neighbours)"""
    p = np.pad(who == 0, ((0, 0), (1, 1), (1, 1)), constant_values=True)
    h, w = who.shape[1:]
    return (who > 0) & np.any([p[:, 1 + a:1 + a + h, 1 + b:1 + b + w] for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b], axis=0)


def check(d, only=(), say=False, close=None):
    S, names = load(d)
    R = rows_of(names)
    of = lambda s: [i for i in M.ITEMS if M.SLOT[i] == s and i in S]
    tops, outs = ['tee'] + of('top'), [None] + of('outer')
    bottoms, shoes = ['trousers'] + of('bottom'), ['boots'] + of('shoes')
    A, dy = arms(names)
    looks = [(sh, b, t, o) for o in outs for t in tops for b in bottoms for sh in shoes if sh == 'boots' or t == 'tee']
    Y = np.arange(TOP, 64)[None, :, None]
    said, seen, bare, n = {}, set(), {}, 0

    later = [0]

    def fault(kind, key, where):
        if where.split()[0] in WAIT or where.startswith(ARMS.get(key, '-')):
            later[0] += 1
        elif (kind, key, where) not in seen:
            seen.add((kind, key, where))
            said.setdefault(kind, {}).setdefault(key, []).append(where)

    def shut(a, y, x, who, it, order):
        """the topmost garment beside this crumb takes it into its line; a crumb with nothing over it is its own garment's"""
        k = int(who[a, y, x])
        by = {int(q) for q in who[a, y - 1:y + 2, x - 1:x + 2].flatten()} & set(it) - {SKIN}
        by = [q for q in by if it[q] in M.ITEMS and (k == SKIN or order[q] > order[k])]
        q = max(by, key=lambda q: order[q]) if by else k
        if q != SKIN and it[q] in M.ITEMS and names[a][0] not in WAIT:
            close.setdefault(it[q], {}).setdefault(names[a], set()).add((int(y) + TOP, int(x)))
    for sh, b, t, o in looks:
        who, fill = lay(S, [i for i in (sh, b, t, o) if i])
        if only and o and not set(only) & {sh, b, t, o}:
            continue
        n += len(names)
        it = {1: sh, 2: b, 3: t, 4: o, SKIN: 'skin'}
        order = {1: 1, 2: 2, 3: 3, 4: 4, SKIN: 0}
        if sh in M.TALL:
            order[1] = 4.5 if o == 'overalls' else 2.5
        # SPECK
        sp = specks(who, fill)
        if not o:
            bare[(sh, b, t)] = sp > 0
        else:                                             # (what is there without the coat is the garment's own)
            sp = np.where(bare[(sh, b, t)], 0, sp)
        for a, y, x in zip(*np.nonzero(sp)):
            k = int(who[a, y, x])
            if k != HAIR and (k != SKIN or y + TOP > 35):
                if close is not None:
                    shut(a, y, x, who, it, order)
                fault('SPECK', it[k] + (' beside ' + o if o and k != 4 else ''), '%s %s %d (%d,%d)' % (names[a] + (x, y + TOP)) + (' in ' + sh if sh in M.TALL else ''))
        if not o:
            continue
        # STRIP, JUMP
        show = (who == 3) & fill
        body = show & (Y > dy[:, None, None] + 1)
        hem = np.where(((who == 4) & ~A & (np.arange(48) > 18) & (np.arange(48) < 30)).any(2), Y[..., 0], 0).max(1)[:, None, None]
        body &= Y <= hem
        for clip, f, q in R:
            if clip == 'idle':
                continue
            v = (show & (Y <= hem))[q].sum((1, 2))
            if o in FRONT and f in 'EW':                  # (his own arm over them counts as them: what the other steps show there)
                s = (show & (Y <= hem))[q]
                v = v + (s.any(0)[None] & A[q] & ~s).sum((1, 2))
            if clip in GAIT and o not in BARE and v.min() * 2 < v.max() and v.max() > SLACK:
                fault('STRIP', '%s under %s' % (t, o), '%s %s %s' % (clip, f, v.tolist()))
            w = q[1:] + q[:1] if clip in GAIT else q[1:]
            for one, two in list(zip(q, w)) + list(zip(w, q)):
                there = wide(np.roll(show[two], dy[one] - dy[two], 0)[None])[0] | np.roll(A[two], dy[one] - dy[two], 0) | A[one]
                if clip in RAISED and 2 in (names[one][2], names[two][2]):        # (wound up he stretches: the shoulders go up, the belt stays)
                    there |= wide(show[two][None])[0] | A[two]
                m = body[one] & ~there
                if m.sum() > SLACK:
                    y, x = [int(z[0]) for z in np.nonzero(m)]
                    fault('JUMP', '%s under %s' % (t, o), '%s %s %d to %d (%d,%d) %d px' % (clip, f, names[one][2], names[two][2], x, y + TOP, m.sum()))
        # OUTSIDE
        first = dy[:, None, None]                         # (the row of his shoulders)
        if o not in BARE:
            m = show & (Y > first + 2) & (Y <= hem) & near_air(who)
            if o in FRONT:                                # (side on the top is his front line: only what sticks out behind the shirt's edge counts)
                body = (who == 4) & ~A
                for a, (_, f, _) in enumerate(names):
                    if f in 'EW':
                        m[a] &= np.maximum.accumulate(body[a][:, ::-1], 1)[:, ::-1] if f == 'E' else np.maximum.accumulate(body[a], 1)
            for a in np.nonzero(m.any((1, 2)))[0]:
                y, x = [int(z[0]) for z in np.nonzero(m[a])]
                if close is not None and names[a][0] not in WAIT:
                    close.setdefault(o, {}).setdefault(names[a], set()).update((int(j) + TOP, int(i)) for j, i in zip(*np.nonzero(m[a])))
                fault('OUTSIDE', '%s outside %s' % (t, o), '%s %s %d (%d,%d) %d px' % (names[a] + (x, y + TOP, int(m[a].sum()))))
            if o not in OPEN:
                m = show & (Y > first + 6) & (Y <= hem)
                for a in np.nonzero(m.any((1, 2)))[0]:
                    y, x = [int(z[0]) for z in np.nonzero(m[a])]
                    fault('OUTSIDE', '%s through %s' % (t, o), '%s %s %d (%d,%d) %d px' % (names[a] + (x, y + TOP, int(m[a].sum()))))
        coat = (who == 4) & ~A
        m = (who == 2) & fill & np.maximum.accumulate(coat, 1) & np.maximum.accumulate(coat[:, ::-1], 1)[:, ::-1]
        if o not in OPEN or o == 'overalls':
            for a in np.nonzero(m.any((1, 2)))[0]:
                y, x = [int(z[0]) for z in np.nonzero(m[a])]
                fault('OUTSIDE', '%s through %s' % (b, o), '%s %s %d (%d,%d) %d px' % (names[a] + (x, y + TOP, int(m[a].sum()))))
    bad = 0
    for kind, v in said.items():
        c = sum(map(len, v.values()))
        bad += c
        print('FAULT %s %d' % (kind, c))
        for key, w in sorted(v.items(), key=lambda z: -len(z[1])):
            print('   %-28s %3d  %s' % (key, len(w), '; '.join(w if say else w[:4])))
    print('%d looks, %d frames laid, %d faults%s' % (len(looks), n, bad, ', and %d on arms that are drawn again' % later[0] if later[0] else ''))
    return bad


def shut_all(d):
    """close: writes the list of crumbs, on top of what it holds"""
    new = {}
    check(d, close=new)
    old = json.load(open(M.CRUMBS)) if os.path.exists(M.CRUMBS) else {}
    n = 0
    for i, fr in new.items():
        for (clip, f, k), cells in fr.items():
            key, h = '%s %s %d' % (clip, f, k), M.stamp(clip, f, k)
            was = old.get(i, {}).get(key, [0, []])
            cells |= {tuple(q) for q in was[1]} if was[0] == h else set()
            old.setdefault(i, {})[key] = [h, sorted(map(list, cells))]
    for i in sorted(old):
        c = sum(len(v[1]) for v in old[i].values())
        n += c
        print('   %-14s %4d cells in %3d frames, at most %d in one' % (i, c, len(old[i]), max(len(v[1]) for v in old[i].values())))
    with open(M.CRUMBS, 'w') as q:
        q.write('{\n' + ',\n'.join('%s: {\n%s}' % (json.dumps(i), ',\n'.join(' %s: %s' % (json.dumps(k), json.dumps(v, separators=(',', ':'))) for k, v in sorted(old[i].items()))) for i in sorted(old)) + '\n}\n')
    print('%d cells closed' % n)


if __name__ == '__main__':
    a = [q for q in sys.argv[1:] if q != '-v']
    t0 = time.time()
    if a[:1] == ['close']:
        shut_all(a[1] if len(a) > 1 else os.path.join(HERE, '..', '..', '..', 'spr', 'sh', 'pl'))
        sys.exit(0)
    r = check(a[0] if a else os.path.join(HERE, '..', '..', '..', 'spr', 'sh', 'pl'), a[1].split(',') if len(a) > 1 else (), '-v' in sys.argv)
    print('%.0f s' % (time.time() - t0))
    sys.exit(1 if r else 0)
