#!/usr/bin/env python3
"""yard3.py: the farmhouse yard, ROUND 3. Round 2's files (yard2_f.py, yard2.py) stay as they were judged: what it passed or had
adopted is locked from them here (the polished house and its shadow, the well, the chopping block, the shipping box).

    python3 yard3.py lock               writes locked/yard_{house,house_shadow,well,block,box}_r2 (never over one)
    python3 yard3.py locks              compares every lock of the yard with a fresh drawing
Nothing here writes into spr/."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import yard as Q1
import yard_f as Y
import yard2 as Q2
import yard2_f as Z

I = Q2.I
arr = lambda c: c if isinstance(c, np.ndarray) else c.a

# ---------------------------------------------------------------- round 2's locks
LOCKS = {'yard_house_r2': (lambda: {**Z.house2(), 'lamp': Q1.glowlayer()}, 'the polished house beside round 1: day 7 (6) / 7.5 (6.5), night 6.5 (5.5) / 7 (6); better in both'),
         'yard_house_shadow_r2': (lambda: {'shadow': Z.gable_shadow()}, "the house's shadow in its own shape: 6.5 (5.5) / 6 (5.5); better in both"),
         'yard_well_r2': (lambda: {'well': Z.well2()}, 'the well under two slopes: 7 (6.5) / 7 (6.5); the hidden well 5.5 / 5.5; better in both'),
         'yard_block_r2': (lambda: {'block': Z.block()}, 'the chopping block: 6.5 / 7; the hidden logs 6.5 / 7'),
         'yard_box_r2': (lambda: {'box': Z.box()}, 'the shipping box: 6.5 / 6.5; the hidden crate 7 / 7')}


def lock():
    for n, (f, note) in LOCKS.items():
        d = os.path.join(HERE, 'locked', n)
        if os.path.exists(d):
            print(n, 'is locked already')
            continue
        os.makedirs(d)
        P = {k: arr(c) for k, c in f().items()}
        for k, a in P.items():
            Image.fromarray(a).save(os.path.join(d, k + '.png'))
        json.dump({'piece': n, 'round': 2, 'scores': note, 'drawn_by': 'yard2_f.py', 'files': {k: [a.shape[1], a.shape[0]] for k, a in P.items()}}, open(os.path.join(d, 'item.json'), 'w'), indent=1)
        print(n, 'locked:', ', '.join(P))


def check_locks():
    out = Q2.check_locks()
    for n, (f, _) in LOCKS.items():
        df = 0
        for k, c in f().items():
            a, b = np.asarray(Image.open(os.path.join(HERE, 'locked', n, k + '.png')).convert('RGBA')), arr(c)
            df += int((np.where(a[..., 3:] > 0, a, 0) != np.where(b[..., 3:] > 0, b, 0)).any(-1).sum()) if a.shape == b.shape else 10 ** 6
        out.append((n, df))
    return out


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'locks'
    if c == 'lock':
        lock()
    else:
        L = check_locks()
        for q in L:
            print('%s: %d px differ' % q)
        sys.exit(1 if any(d for _, d in L) else 0)
