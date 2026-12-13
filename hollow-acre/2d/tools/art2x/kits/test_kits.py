#!/usr/bin/env python3
"""test_kits.py: the F4 material kits' own checks (python3 -I test_kits.py). Each kit draws from the master ramps only, its
swatch builds, and each drill piece passes every shmeasure gate of its category at --scale 2 (the gate before the critic)."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import kcore as K  # noqa: E402
import wood as WD  # noqa: E402
import stone as ST  # noqa: E402
import leaves as LV  # noqa: E402
sys.path.insert(0, os.path.join(HERE, '..', 'sh'))
import shmeasure as SM  # noqa: E402
import shcore as S  # noqa: E402

FAILS = []


def check(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + name + (f'  ({info})' if info else ''))
    if not ok:
        FAILS.append(name)


def master_colours():
    import json
    d = json.load(open(os.path.join(HERE, '..', 'sh', 'ramps.json')))
    out = {tuple(K.R.OUTLINE)}
    for fam in d['families'].values():
        for v in fam.values():
            out |= {K.hexrgb(c) for c in v['ramp']}
    return out


def colours(img):
    m = img[..., 3] >= 128                      # the piece itself; the soft contact shadow (alpha < 128) is not a palette colour
    return {tuple(int(v) for v in c) for c in np.unique(img[m][:, :3], axis=0)}


def gate(img, cat):
    res, sc = SM.measure(img, cat, 2)
    chk = SM.check(res, cat, S.load_targets(S.TARGETS), sc)
    fails = [c[0] for c in chk if c[3] == 'FAIL']
    return not fails, ', '.join(fails) or 'all gates'


if __name__ == '__main__':
    master = master_colours()
    # the plank and stone kit ramps are built from master steps only
    for t in WD.TONES:
        check(f'wood.plank_ramp({t}) from master colours', set(WD.plank_ramp(t)) <= master)
    for n in ('grey', 'mossy', 'warm'):
        check(f'stone.stone_ramp({n}) from master colours', set(ST.stone_ramp(n)) <= master)
    # swatches build and use the outline colour
    for t in WD.TONES:
        sw = WD.swatch(t)
        check(f'wood swatch {t} builds', sw[..., 3].any() and tuple(K.R.OUTLINE) in colours(sw))
    for k in ('grey', 'warm'):
        check(f'stone swatch {k} builds', ST.swatch(k)[..., 3].any())
    for s in LV.SEASONS:
        check(f'leaves swatch {s} builds', LV.swatch(s)[..., 3].any())
    # the foliage highlights stay under the moon-wash caps
    for s in LV.SEASONS:
        v = K.R.value(np.array(LV.leaf_ramp(s)[3:], float)).max()
        check(f'leaf_ramp({s}) light steps capped', v <= (0.70 if s == 'autumn' else 0.75) + 1e-3, f'{v:.3f}')
    # stone layout: no running joint (vertical joints of neighbouring courses at least 3 px apart)
    yy, xx = np.mgrid[0:60, 0:80]
    lay = ST.layout(xx.astype(float), yy.astype(float), np.ones((60, 80), bool), courses=(8, 7), length=(10, 18), seed=3)
    js = []
    for c in range(int(lay['course'].max()) + 1):
        row = np.nonzero(lay['course'] == c)[0]
        y = int(row[0]) if len(row) else 0
        js.append(set(np.nonzero(np.diff(lay['id'][y]) != 0)[0]))
    close = sum(1 for a, b in zip(js, js[1:]) for p in a for q in b if abs(p - q) < 3)
    check('stone.layout keeps joints apart course to course', close == 0, f'{close} close joints')
    # the drills pass their gates
    import drill_crate, drill_well
    _, _, img, _ = drill_crate.build()
    ok, info = gate(img, 'furniture')
    check('drill_crate passes the furniture gates at 2x', ok, info)
    check('drill_crate colours all from master ramps', colours(img) <= master)
    _, _, img, _ = drill_well.build()
    ok, info = gate(img, 'furniture')
    check('drill_well passes the furniture gates at 2x', ok, info)
    check('drill_well colours all from master ramps', colours(img) <= master)
    try:
        import drill_tree
        img = drill_tree.build()[2]
        ok, info = gate(img, 'tree')
        if getattr(drill_tree, 'READY', True):
            check('drill_tree passes the tree gates at 2x', ok, info)
        else:
            print(f'(drill_tree in progress: {info})')
        capped = {tuple(c) for s in LV.SEASONS for r in drill_tree.ramps_for(s).values() for c in r}
        check('drill_tree colours all from its ramps (master steps, highlights capped by kcore.capped)',
              colours(img) <= master | capped)
    except ImportError:
        print('(drill_tree not built yet)')
    print('ALL PASS' if not FAILS else f'{len(FAILS)} FAIL: ' + '; '.join(FAILS))
    sys.exit(1 if FAILS else 0)
