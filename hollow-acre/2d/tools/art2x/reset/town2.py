#!/usr/bin/env python3
"""town2.py: town2_f.py's houses and road_f.py's roadside, checked and set in the game.   python3 town2.py check [name...] | install [name...]
install writes spr/v3/<name>.png, <name>_lit.png (its windows by night) and <name>_moon.png (its cold edge); src/swap3.js has the table that hangs them"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import yard_f as Y
import yard2_f as Z
import town2_f as H
import road_f as R
import civic_f as V
import homes_f as P
import country_f as C
import wick_f as I
import halt_f as J
import wayside_f as K
import bounds_f as B
import house3 as Q
import touch

MAKE = dict(H.MAKE, **R.MAKE, **V.MAKE, **P.MAKE, **C.MAKE, **I.MAKE, **J.MAKE, **K.MAKE, **B.MAKE)
FEET = dict(H.FEET, **R.FEET, **V.FEET, **P.FEET, **C.FEET, **I.FEET, **J.FEET, **K.FEET, **B.FEET)
# every house in the same light: warm where the sun is, blue violet where it isn't (house3.grade)
HOUSES = [n for n, (x, y) in FEET.items() if n not in ('dolltree', 'firewatch', 'minehead') and MAKE[n].__module__ in ('town2_f', 'road_f', 'civic_f', 'homes_f', 'country_f', 'wick_f', 'halt_f') and y >= 150 and n not in ('motelsign',)]


def _lit(f):
    def g(l):
        c = f(l)
        c.a = Q.grade(c.a)
        return c
    return g


for _n in HOUSES:
    MAKE[_n] = _lit(MAKE[_n])
ROOT = os.path.abspath(os.path.join(HERE, '../../..'))


RUNS_ON = ('drywall_a', 'drywall_b', 'dock', 'halt_deck', 'halt_deck_b', 'picket', 'picket_v')                 # laid edge to edge with the next: their sides are cut on purpose
TWO_POLES = ('nets', 'lanternline', 'rack', 'share')                                           # stand on their two ends only; the last lies flat


def check(names):
    bad = []

    def t(c, s):
        print(('ok    ' if c else 'FAIL  ') + s)
        c or bad.append(s)
    TB = touch.tables(os.path.join(ROOT, 'src'))
    for n in names:
        a, b = MAKE[n](False), MAKE[n](True)
        e = []
        if n == 'old_stone':                                                                 # chap7.js hangs it itself, from spr/v3/ch7
            TB[n] = [a.w, a.h, *FEET[n]]
        if n not in TB or tuple(TB[n]) != (a.w, a.h) + FEET[n]:
            e.append('the game has %s, the picture %s' % (TB.get(n), (a.w, a.h) + FEET[n]))
        if not (MAKE[n](False).a == a.a).all():
            e.append('drawn twice, not the same')
        q = len(np.unique(np.concatenate([a.a[a.m], b.a[b.m]])[:, :3], axis=0))
        if q > 96:
            e.append('%d colours' % q)
        if set(np.unique(a.a[..., 3])) - {0, 255}:
            e.append('something half clear')
        if (a.m != b.m).any():
            e.append('day and night have not the same outline')
        d = (a.a != b.a).any(-1)
        if d.any() and d.mean() > .35:
            e.append('the lamps change %.0f%% of it' % (100 * d.mean()))
        if n not in RUNS_ON and (a.a[0, :, 3].any() or any((v[v[:, 3] > 0][:, :3] != Y.rgb(H.OUT)).any() for v in (a.a[:, 0], a.a[:, -1]))):
            e.append('cut off by its canvas')
        tt = touch.touch(a, FEET[n])
        if n not in RUNS_ON + TWO_POLES and (not tt or sum(z - x for x, z, _ in tt) < .25 * (np.nonzero(a.m[-24:].any(0))[0].ptp() if hasattr(np.ndarray, 'ptp') else np.ptp(np.nonzero(a.m[-24:].any(0))[0]))):
            e.append('hardly touches the ground: %s' % tt)
        g = panes(n)
        if g != -1 and g < 24:
            e.append('its windows would stay dark in the game (%d px)' % g)
        # the door: something about 26 px wide and 50 high over the foot, where people go in
        t(not e, '%s: %d x %d, %d colours, stands on %s %s' % (n, a.w, a.h, q, tt, '; '.join(e)))
    print('FAILED' if bad else '%d ok, 0 failed' % len(names))
    return not bad


def lamplit(n):
    """a house by night: its glass a shade brighter than drawn, so that the game finds it (valley3.js lights every pane it finds: red over 150, 70 brighter than by day)"""
    b = MAKE[n](True)
    k = (b.a[..., :3] == (148, 96, 62)).all(-1) & (MAKE[n](False).a != b.a).any(-1)
    b.a[k, :3] = (168, 110, 70)
    return b


def panes(n):
    a, b = MAKE[n](False).a.astype(int), lamplit(n).a.astype(int)
    if (a == b).all():
        return -1
    return int(((b[..., 3] > 120) & (b[..., 0] > 150) & (b[..., 0] > b[..., 2] + 30) & (b[..., 0] + b[..., 1] > (a[..., 0] + a[..., 1]) * (a[..., 3] > 120) + 70)).sum())


def install(names):
    out = os.path.join(ROOT, 'spr/v3')
    for n in names:
        a = MAKE[n](False)
        if n == 'old_stone':
            Image.fromarray(a.a).save(os.path.join(out, 'ch7', n + '.png'), optimize=True)
            continue
        Image.fromarray(a.a).save(os.path.join(out, n + '.png'), optimize=True)
        b = lamplit(n)
        if (a.a != b.a).any():
            Image.fromarray(b.a).save(os.path.join(out, n + '_lit.png'), optimize=True)
        Image.fromarray(Z.moon(a, 1.0)).save(os.path.join(out, n + '_moon.png'), optimize=True)
    touch.write(ROOT)


if __name__ == '__main__':
    N = sys.argv[2:] or list(MAKE)
    if sys.argv[1] == 'check':
        sys.exit(0 if check(N) else 1)
    install(N)
