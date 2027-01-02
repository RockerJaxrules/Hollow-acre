#!/usr/bin/env python3
"""odds.py: odds_f.py's pieces, checked and handed over.   python3 odds.py check | export <dir>"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import odds_f as O
from touch import touch

SIZE = {'outhouse': (43, 85), 'outhouse_open': (43, 85), 'platform': (124, 150), 'stripe': (14, 116), 'cornleaf': (26, 9), 'clock': (25, 25), 'coat_post': (34, 54), 'coat_hook': (20, 30)}      # what the valley keeps for each
FLAT = ('stripe', 'cornleaf')
HUNG = ('clock', 'coat_hook')
NOTE = {'outhouse': "Agnes's: her boards, her shingles, a star in the door where other people cut a moon", 'outhouse_open': 'the door back, and the iron press in it (ch. 3: "It weighs more than I do")',
        'platform': 'the crop-watch. Whoever is up there stands at 88 px over the foot; the ladder is at x 72 to 89 of the picture; E.H. and E.H. are cut in the board under the rail', 'stripe': 'wet paint, flat on the road, running up the screen', 'cornleaf': 'flat on the grass',
        'clock': 'stopped at two; foot = its middle', 'coat_post': "Grandpa's coat on the last fence post", 'coat_hook': 'the same coat at home; foot = the hook'}


def check():
    P = {n: f() for n, f in O.MAKE.items()}
    bad = []

    def t(c, s):
        print(('ok    ' if c else 'FAIL  ') + s)
        c or bad.append(s)
    t(all((P[n].w, P[n].h) == SIZE[n] for n in P) and set(P) == set(SIZE), 'every piece is the size the valley keeps for it')
    t(all((P[n].a == O.MAKE[n]().a).all() for n in P), 'drawn twice, the same to the pixel')
    q = {n: len(np.unique(P[n].a[P[n].m][:, :3], axis=0)) for n in P}
    t(max(q.values()) <= 40, 'few colours: %d at most' % max(q.values()))
    t(all(set(np.unique(P[n].a[..., 3])) <= {0, 255} for n in P), 'nothing half clear')
    T_ = {n: touch(P[n], O.FEET[n]) for n in P if n not in FLAT + HUNG}
    t(all(T_.values()) and len(T_['platform']) >= 3, 'what stands touches the ground, the platform with both its legs and its ladder: %s' % T_['platform'])
    g = lambda n: P[n].a[..., :3].astype(float) @ np.array([.299, .587, .114])
    d = np.nonzero((P['outhouse'].a != P['outhouse_open'].a).any(-1))
    t(d[1].min() >= 12 and d[1].max() <= 32 and d[0].min() >= 39, 'the outhouse, shut and open: only the doorway is different')
    k = P['clock'].m & (np.hypot(*(np.mgrid[0:25, 0:25] - 12)) < 6.2)
    y, x = np.nonzero(k & (g('clock') < 60))
    up, two = ((x == 12) & (y < 9)).sum(), ((x > 14) & (y < 12) & (y > 8)).sum()
    t(up >= 2 and two >= 2 and not ((y > 14) | (x < 10)).any(), 'the clock says two: one hand up, one at two, nothing else dark in its face')
    e = g('platform')[O.DECK - 6:O.DECK + 6, 4:70].mean(), g('platform')[84:130, 10:16].mean()
    t(e[0] > 95 and (P['platform'].a[O.DECK, 4:119, 3] > 0).all(), 'there is a deck where the lookout stands, %d px over the foot' % (O.PF - O.DECK))
    t(g('stripe')[P['stripe'].m].min() > 140, 'the stripe is white all over')
    print('%s' % ('FAILED' if bad else '9 ok, 0 failed'))
    return not bad


def export(out):
    os.makedirs(out, exist_ok=True)
    J = {'about': '1 px = 1 game px, 32 px a pace. foot = the px of the picture that stands on the ground at (x, z); touch = [x0, x1, y] of everything that touches the ground', 'pieces': {}}
    for n, f in O.MAKE.items():
        c = f()
        Image.fromarray(c.a).save(os.path.join(out, n + '.png'))
        J['pieces'][n] = {'src': n + '.png', 'w': c.w, 'h': c.h, 'foot': list(O.FEET[n]), 'touch': [] if n in FLAT + HUNG else touch(c, O.FEET[n]), 'lies' if n in FLAT else 'hangs' if n in HUNG else 'stands': True, 'note': NOTE[n]}
    json.dump(J, open(os.path.join(out, 'odds.json'), 'w'), indent=1)
    print('%d pieces' % len(J['pieces']))


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        sys.exit(0 if check() else 1)
    export(sys.argv[2])
