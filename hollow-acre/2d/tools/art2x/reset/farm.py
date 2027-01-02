#!/usr/bin/env python3
"""farm.py: farm_f.py's and signs_f.py's pieces, checked and set in the game.   python3 farm.py check | install
install writes spr/v3/<name>.png and <name>_moon.png (its cold edge by night); src/swap3.js has the table that hangs them, touch.py writes where each touches the ground"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import yard_f as Y
import farm_f as F
import signs_f as G
import touch
import yard2_f as Z                                                                         # the night edge, as every piece of the valley has it

ROOT = os.path.abspath(os.path.join(HERE, '../../..'))
MAKE = dict(F.MAKE, **G.MAKE)
FEET = dict(F.FEET, **G.FEET)
BIG = ('barn', 'barn_open', 'shed', 'woodshed', 'silo')
HUNG = ('blades', 'sign_letters', 'sign_bits')


def check():
    P = {n: f() for n, f in MAKE.items()}
    bad = []

    def t(c, s):
        print(('ok    ' if c else 'FAIL  ') + s)
        c or bad.append(s)
    TB = touch.tables(os.path.join(ROOT, 'src'))
    TB['blades'][0] *= F.WHN
    w = [n for n in P if n in TB and tuple(TB[n]) != (P[n].w, P[n].h) + FEET[n]]
    t(not w and sum(n in TB for n in P) >= 20, 'the game\'s table and the pictures say the same sizes and feet %s' % w)
    t(all((P[n].a == MAKE[n]().a).all() for n in P), 'drawn twice, the same to the pixel')
    q = {n: len(np.unique(P[n].a[P[n].m][:, :3], axis=0)) for n in P}
    t(all(v <= (76 if n in BIG else 52) for n, v in q.items()), 'few colours: %s' % {n: v for n, v in q.items() if v > 44})
    t(all(set(np.unique(P[n].a[..., 3])) <= {0, 255} for n in P), 'nothing half clear')
    line = lambda v: v[v[:, 3] > 0][:, :3]
    e = [n for n in P if n not in HUNG and any((line(v) != Y.rgb(F.OUT)).any() for v in (P[n].a[0], P[n].a[:, 0], P[n].a[:, -1]))]
    t(not e, 'nothing cut off by its canvas %s' % e)
    T_ = {n: touch.touch(P[n], FEET[n]) for n in P if n not in HUNG}
    t(all(T_.values()), 'everything that stands touches the ground %s' % [n for n in T_ if not T_[n]])
    d = np.nonzero((P['barn'].a != P['barn_open'].a).any(-1))
    t(d[0].min() > 150, 'the barn, shut and open: only its doors are different (rows %d to %d)' % (d[0].min(), d[0].max()))
    b = P['blades'].a.reshape(F.WHL, F.WHN, F.WHL, 4).transpose(1, 0, 2, 3)
    k = [(b[i] != b[(i + 1) % F.WHN]).any(-1).mean() for i in range(F.WHN)]
    t(max(k) < 1.6 * min(k), 'the wheel goes round evenly, the last picture into the first (%.2f to %.2f of it changes)' % (min(k), max(k)))
    t(all(b[i][35:37, 35:37, 3].all() for i in range(F.WHN)), 'its hub stays where it is')
    print('FAILED' if bad else '9 ok, 0 failed')
    return not bad


def install():
    out = os.path.join(ROOT, 'spr/v3')
    for n, f in MAKE.items():
        c = f()
        Image.fromarray(c.a).save(os.path.join(out, n + '.png'), optimize=True)
        if n == 'sign_letters':
            continue
        if n == 'blades':                                                                   # each picture of the wheel has its own edge
            m = np.concatenate([Z.moon(cell(c, i), 1.0) for i in range(F.WHN)], 1)
            Image.fromarray(m).save(os.path.join(out, n + '_moon.png'), optimize=True)
        else:
            Image.fromarray(Z.moon(c, 1.0)).save(os.path.join(out, n + '_moon.png'), optimize=True)
    touch.write(ROOT)


def cell(c, i):
    t = F.Cv(F.WHL, F.WHL)
    t.a[:] = c.a[:, i * F.WHL:(i + 1) * F.WHL]
    return t


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        sys.exit(0 if check() else 1)
    install()
