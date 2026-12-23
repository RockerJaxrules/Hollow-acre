#!/usr/bin/env python3
"""yard4.py: the farmhouse yard, ROUND 4. Round 3's files (yard3_f.py, yard3.py) stay as they were judged: what the critics adopted is
locked from them here (the house, the well, the block, the box and the run across with their polish, and the night as it is lit).

    python3 yard4.py lock               writes locked/yard_{house,well,block,box,fence,night}_r3 (never over one)
    python3 yard4.py locks              compares every lock of the yard with a fresh drawing
Nothing here writes into spr/."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import yard as Q1
import yard_f as Y
import yard2 as Q2
import yard2_f as Z
import yard3 as Q3
import yard3_f as W

I, arr = Q2.I, Q3.arr

# ---------------------------------------------------------------- round 3's locks
LOCKS = {'yard_house_r3': (lambda: {**W.house3(), 'lamp': Q1.glowlayer()}, "the house with its small polish, beside round 2's: day 7.5 (7) / 7.5 (7.5), night 7 (5.5) / 7 (5)"),
         'yard_well_r3': (lambda: {'well': W.well3()}, 'the well, its crank clear of the eave: 7 (6.5) / 7 (6.5)'),
         'yard_block_r3': (lambda: {'block': W.block2()}, 'the chopping block: 6.5 (6) / 6.5 (6)'),
         'yard_box_r3': (lambda: {'box': W.box2()}, 'the shipping box: 7 (6.5) / 6.5 (6)'),
         'yard_fence_r3': (W.fence_across, "the run across, its posts told apart: 6.5 (6) / 6 (6)"),
         'yard_night_r3': (lambda: {'night': np.dstack([np.asarray(Q3.views()['night']), np.full((Q2.VH, Q2.VW), 255, np.uint8)])},
                           "the night as lit by yard3.py (moon_crisp, edge_of, lamp_light, grade): edges 6.5 (4.5) / 6.5 (4.5), lamp 6.5 (5.5) / 6.5 (5), the old ones BLOCKING in both. The rules are in yard3.export()'s 'night'")}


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
        json.dump({'piece': n, 'round': 3, 'scores': note, 'drawn_by': 'yard3.py' if 'night' in n else 'yard3_f.py', 'files': {k: [a.shape[1], a.shape[0]] for k, a in P.items()}}, open(os.path.join(d, 'item.json'), 'w'), indent=1)
        print(n, 'locked:', ', '.join(P))


def check_locks():
    out = Q3.check_locks()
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
