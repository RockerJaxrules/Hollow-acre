#!/usr/bin/env python3
"""calibrate.py: do Sun Haven's own pieces pass their own targets? (Phase F1)

    SH_LIB=<scratchpad>/references/sunhaven_full python3 -I calibrate.py [--n 20] [--seed 11] [--out calibration.json]

Runs shmeasure (as --ref, scale 1) on --n Sun Haven natives per category (a seeded sample spread over different designs; all
of them when fewer exist) and prints the pass rate of every measure. The aim is about 90 % or better per measure: a target
Sun Haven itself misses is a wrong target. Writes calibration.json beside this script (names and numbers only, no pixels).

    --upscale 2   the F1 line-run check: each native blown up 2x (nearest, so a 1 px line is a true 2 px line, as at our
                  density) and measured at --scale 2 against the same band / 2. Only the line density is reported, by runs
                  (shmeasure.line_runs, the gate) and by raw dark pixels (the old count, which doubles on 2 px lines).
"""
import argparse, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shcore as S  # noqa: E402
import shmeasure as M  # noqa: E402
from derive_targets import spread_sample  # noqa: E402

MEASURES = ['size', 'palette', 'outline value', 'outline colour', 'outline gaps', 'tones (main material)', 'small clusters',
            'line density', 'value separation', 'eye width (approx.)']


def calibrate_up(lib, n, seed, cats, k=2):
    """Sun Haven natives at k x (nearest) measured at scale k: does the line-density band / k still pass them, counted by
    runs (the F1 fix) and by raw pixels (before it)?"""
    import numpy as np
    T = S.load_targets()
    out = {}
    for cat in cats:
        if cat == 'bust':
            continue                                           # busts are always measured 1:1
        l0, l1 = (v / k for v in T['categories'][cat]['target']['line_density'])
        runs, raw = [], []
        for rel, name in spread_sample(S.pool(lib, cat), 4 * n, seed=seed):
            a = S.load_piece(lib, rel, cat)
            if a is None:
                continue
            a = np.repeat(np.repeat(a, k, 0), k, 1)
            res, sc = M.measure(a, cat, k)
            if res.get('empty'):
                continue
            runs.append(l0 <= res['line_density'] <= l1)
            raw.append(l0 <= 1000.0 * res['line_px_raw'] / res['opaque'] <= l1)
            if len(runs) >= n:
                break
        out[cat] = {'n': len(runs), 'runs_pass': round(sum(runs) / max(1, len(runs)), 3),
                    'raw_px_pass': round(sum(raw) / max(1, len(raw)), 3)}
    return out


def calibrate(lib, n, seed, cats):
    T = S.load_targets()
    out = {}
    for cat in cats:
        items = spread_sample(S.pool(lib, cat), 4 * n, seed=seed)
        rows = []
        for rel, name in items:
            a = S.load_piece(lib, rel, cat)
            if a is None:
                continue
            res, sc = M.measure(a, cat, 1, ref=True)
            chk = M.check(res, cat, T, sc, ref=True)
            rows.append({'name': name, 'rel': rel, 'checks': {m: [str(v), st] for m, v, _, st in chk}})
            if len(rows) >= n:
                break
        rates = {}
        for m in MEASURES:
            st = [r['checks'][m][1] for r in rows if m in r['checks'] and r['checks'][m][1] != 'n/a']
            if st:
                rates[m] = {'pass': round(sum(s == 'PASS' for s in st) / len(st), 3), 'n': len(st)}
        allp = sum(all(v[1] != 'FAIL' for v in r['checks'].values()) for r in rows)
        out[cat] = {'n': len(rows), 'rates': rates, 'all_pass_share': round(allp / max(1, len(rows)), 3),
                    'fails': {r['name']: [m for m, v in r['checks'].items() if v[1] == 'FAIL'] for r in rows
                              if any(v[1] == 'FAIL' for v in r['checks'].values())}}
    return out


def table(out):
    short = ['size', 'pal', 'ol.val', 'ol.col', 'ol.gap', 'tones', 'small', 'lines', 'v.sep', 'eye']
    print(f"{'category':15s} {'n':>3s} " + ' '.join(f'{s:>6s}' for s in short) + '  all-pass')
    for cat, c in out.items():
        cells = []
        for m in MEASURES:
            r = c['rates'].get(m)
            cells.append(('%d%%' % round(r['pass'] * 100) + ('/%d' % r['n'] if r['n'] < c['n'] else '')).rjust(6) if r else '   n/a')
        print(f"{cat:15s} {c['n']:3d} " + ' '.join(cells) + f"  {int(round(c['all_pass_share'] * 100)):3d}%")
    allr = [r['pass'] for c in out.values() for r in c['rates'].values()]
    print(f'measures at 90 % or better: {sum(x >= 0.9 for x in allr)} of {len(allr)}; lowest {min(allr):.0%}'
          '   (x%/n: measured on n pieces only, the rest n/a: no outline on a full-square icon, one material, eye not found)')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--lib')
    ap.add_argument('--n', type=int, default=20)
    ap.add_argument('--seed', type=int, default=11)
    ap.add_argument('--cats', nargs='*', default=list(S.CATS))
    ap.add_argument('--confirm', type=int, default=100, help='a second, larger sample (0: none), as 20 pieces wobble by a few %%')
    ap.add_argument('--out', default=os.path.join(S.HERE, 'calibration.json'))
    ap.add_argument('--upscale', type=int, default=0, help='the F1 line-run check at this scale (2); see the notes above')
    a = ap.parse_args()
    lib = S.lib_path(a.lib)
    if a.upscale:
        up = calibrate_up(lib, a.n, a.seed, a.cats, a.upscale)
        print(f'-- line density of {a.n} Sun Haven natives per category blown up {a.upscale}x, at --scale {a.upscale}')
        print(f"{'category':15s} {'n':>3s} {'runs':>6s} {'raw px':>7s}")
        for cat, c in up.items():
            print(f"{cat:15s} {c['n']:3d} {c['runs_pass']:6.0%} {c['raw_px_pass']:7.0%}")
        rr = [c['runs_pass'] for c in up.values()]
        print(f'runs: {sum(x >= 0.9 for x in rr)} of {len(rr)} categories at 90 % or better; lowest {min(rr):.0%}')
        if os.path.exists(a.out):
            doc = json.load(open(a.out))
            doc['upscale_%d' % a.upscale] = {'_about': 'F1 line-run check: natives at %dx (nearest), line density at --scale %d, '
                                             'by runs (the gate) and raw dark pixels (before the fix); %d per category, seed %d'
                                             % (a.upscale, a.upscale, a.n, a.seed), 'categories': up}
            json.dump(doc, open(a.out, 'w'), indent=1)
            print('added to', a.out)
        sys.exit(0)
    res = calibrate(lib, a.n, a.seed, a.cats)
    print(f'-- {a.n} Sun Haven natives per category (seed {a.seed})')
    table(res)
    doc = {'_about': 'calibrate.py: Sun Haven natives measured against their own targets (sh_targets.json): "categories" %d per '
                     'category (seed %d), "confirm" up to %d per category (seed %d). Names and numbers only, no pixels.'
                     % (a.n, a.seed, a.confirm, a.seed + 12), 'categories': res}
    if a.confirm:
        conf = calibrate(lib, a.confirm, a.seed + 12, a.cats)
        print(f'-- confirm: up to {a.confirm} per category (seed {a.seed + 12})')
        table(conf)
        doc['confirm'] = {k: {'n': v['n'], 'rates': v['rates'], 'all_pass_share': v['all_pass_share']} for k, v in conf.items()}
    json.dump(doc, open(a.out, 'w'), indent=1)
    print('wrote', a.out)
