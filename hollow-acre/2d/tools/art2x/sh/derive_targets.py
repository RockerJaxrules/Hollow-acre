#!/usr/bin/env python3
"""derive_targets.py: measure the Sun Haven library per category and write sh_targets.json (Phase F1).

    SH_LIB=<scratchpad>/references/sunhaven_full python3 -I derive_targets.py survey --out <scratch>/survey.json [--n 600]
    python3 -I derive_targets.py write --survey <scratch>/survey.json            (writes sh_targets.json beside this script)

survey   measures up to --n native pieces per category (a seeded random sample spread over different designs) with
         shcore.analyse and keeps the raw numbers (names and numbers only, never pixels) in a scratch file.
write    turns the survey into the targets: the measured Sun Haven band of each measure (percentiles), the target each measure
         is checked against, and our palette range (2x world art: Sun Haven's median up to 1.5x it; busts compared 1:1).

The library is read, never copied: no pixel of it goes into the survey, the targets or the repo.
"""
import argparse, json, os, random, sys
import numpy as np
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shcore as S  # noqa: E402


def spread_sample(items, n, seed=7):
    """up to n items, at most a few per design family first, so one character's 30 busts don't fill the sample"""
    rnd = random.Random(seed)
    items = list(items)
    rnd.shuffle(items)
    by = {}
    for it in items:
        by.setdefault(S.base_name(it[1]), []).append(it)
    out, rounds = [], 0
    while len(out) < n and any(by.values()):
        for k in list(by):
            if by[k]:
                out.append(by[k].pop())
                if len(out) >= n:
                    break
        rounds += 1
    return out


def _measure(job):
    lib, cat, rel, name = job
    try:
        a = S.load_piece(lib, rel, cat)
        if a is None:
            return None
        r = S.analyse(a, scale=1, cat=cat)
        r.pop('_pairs', None)
        r.pop('families', None)
        return {'rel': rel, 'name': name, **r}
    except Exception as e:  # a broken file is skipped, not fatal
        return {'rel': rel, 'name': name, 'error': str(e)}


def survey(lib, n, out, cats):
    res = {}
    with Pool(4) as P:
        for cat in cats:
            items = spread_sample(S.pool(lib, cat), n * 2)
            rows = [r for r in P.map(_measure, [(lib, cat, rel, nm) for rel, nm in items], chunksize=8) if r and 'error' not in r]
            rows = rows[:n]
            res[cat] = rows
            print(f'{cat:15s} pool {len(S.pool(lib, cat)):5d}  measured {len(rows)}', flush=True)
    json.dump(res, open(out, 'w'))


def pct(v, q):
    v = [x for x in v if x is not None]
    return float(np.percentile(v, q)) if v else None


def band(v, lo=5, hi=95):
    return {'p5': rnd(pct(v, lo)), 'p10': rnd(pct(v, 10)), 'median': rnd(pct(v, 50)), 'p90': rnd(pct(v, 90)), 'p95': rnd(pct(v, hi)), 'n': len([x for x in v if x is not None])}


def rnd(x, k=3):
    return None if x is None else round(x, k)


def write(sv, path):
    T = {'_about': ('Sun Haven targets per category, MEASURED from the reference library by derive_targets.py (a survey of up to 600 '
                    'native-size pieces per category; soft-blended resamples left out) and checked by calibrate.py. Values are CIE '
                    'L*/100. "sh" is the measured Sun Haven band of each measure; "target" is what shmeasure.py checks at Sun Haven '
                    'density (--scale 1). Our 2x world art (--scale 2): sizes x2, line density /2, small-cluster rate /4 with the '
                    'smallest cluster 3 px instead of 2, one more tone in the main material (at most 4), the palette checked against '
                    'palette_ours. Busts are compared 1:1 (scale 1, palette_ours). A Sun Haven piece (shmeasure --ref) is checked '
                    'against palette_sh. No pixel of the library is stored here, only numbers.'),
         '_measures': {
             'size': 'the opaque box (w, h) in native px; target: Sun Haven p1.5..p98.5 of each side, x scale',
             'palette': 'opaque colours (alpha >= 128); palette_ours: world art at 2x [SH median, 1.5 x SH median], busts 1:1 '
                        '[SH p25, 1.5 x SH median]; palette_sh (--ref): SH p3..p97',
             'outline_value': 'value of the most common silhouette-edge colour, in [lo, hi] (SH p3..p96, at least .06-.20)',
             'outline_colour': 'that colour is not black or grey (Lab chroma >= 1.5) and is warm (Lab hue 20-110) or dark (value <= the '
                               'outline_value top): Sun Haven uses dark warm brown, with coloured dark outlines on some pieces',
             'outline_gaps': 'share of the silhouette edge darker than %.2f >= min (SH p4); the rest are gaps or lit-edge lightening' % S.DARK_V,
             'tones': 'value steps (colours closer than %.2f in value count once) of the main material (the biggest family of colours '
                      'that touch and sit close in Lab a-b); target >= min (SH p5); at 2x one more, at most 4' % S.TONE_DV,
             'clusters': 'runs of one colour (8-connected) under the smallest size, per 1000 opaque px, glints excepted; <= max (SH p97)',
             'line_density': 'inner line pixels (value <= %.2f and %.2f darker than the brightest 4-neighbour) per 1000 opaque px; '
                             'SH p1.5..p98.5 (a very dark material counts some of its own texture)' % (S.LINE_V, S.LINE_DROP),
             'value_sep': 'touching regions of different materials (also across a 1 px line): their median values apart, contact-'
                          'weighted median >= min (SH p5); n/a when the piece has a single material',
             'eye': 'busts only, APPROXIMATE (found on about two thirds of Sun Haven busts): the wider eye of the pair, px; SH p5..p95',
             'seam': 'floors and walls, ours only: a tile must wrap; the wrap edge may differ from the inside by at most 1.6x'},
         'categories': {}}
    for cat, rows in sv.items():
        if not rows:
            continue
        g = lambda f: [f(r) for r in rows]
        sw, sh_ = g(lambda r: r['size'][0]), g(lambda r: r['size'][1])
        pal = g(lambda r: r['palette'])
        ol = [r['outline'] for r in rows]
        tile = S.CATS[cat].get('tile', False)
        oval, ohue, ochr = [o['value'] for o in ol], [o['hue'] for o in ol], [o['chroma'] for o in ol]
        odark = [o.get('dark_share') for o in ol]
        tones = g(lambda r: r['tones_main'])
        srate, ld = g(lambda r: r['small_rate']), g(lambda r: r['line_density'])
        vs = g(lambda r: r['value_sep']['weighted_median'])
        med_pal = pct(pal, 50)
        C = {'library_folders': S.CATS[cat]['folders'], 'n_measured': len(rows),
             'sh': {'w': band(sw), 'h': band(sh_), 'palette': band(pal), 'outline_value': band(oval), 'outline_hue': band(ohue),
                    'outline_chroma': band(ochr), 'outline_dark_share': band(odark), 'tones_main': band(tones),
                    'small_rate': band(srate), 'line_density': band(ld), 'value_sep': band(vs),
                    'outline_top_colours': top_colours(ol)}}
        t = {'size': {'w': [int(np.floor(pct(sw, 1.5))), int(np.ceil(pct(sw, 98.5)))], 'h': [int(np.floor(pct(sh_, 1.5))), int(np.ceil(pct(sh_, 98.5)))]}}
        t['palette_ours'] = [int(round(pct(pal, 25))), int(round(1.5 * med_pal))] if cat == 'bust' else [int(round(med_pal)), int(round(1.5 * med_pal))]
        t['palette_sh'] = [int(np.floor(pct(pal, 3))), int(np.ceil(pct(pal, 97)))]
        if tile:
            t['size'] = None          # a swatch has no sprite size; ours are game tiles (32 units = 64 art px at 2x)
            t['outline'] = None
            t['seam_max'] = 1.6
        else:
            hi = max(0.20, np.ceil(pct(oval, 96) * 100) / 100)
            t['outline'] = {'value': [max(0.03, min(0.06, np.floor(pct(oval, 3) * 100) / 100)), round(float(hi), 2)], 'hue': [20, 110],
                            'chroma_min': 1.5, 'dark_share_min': round(float(min(0.9, np.floor(pct(odark, 4) * 100) / 100)), 2),
                            'colour': '#2e1a01'}
        t['tones_min'] = max(1, int(np.floor(pct(tones, 5))))
        t['tones_min_2x'] = max(t['tones_min'], min(4, t['tones_min'] + 1))
        t['small_rate_max'] = rnd(pct(srate, 97), 1)
        t['line_density'] = [rnd(pct(ld, 1.5), 1), rnd(pct(ld, 98.5), 1)]
        t['value_sep_min'] = rnd(pct(vs, 5), 3)
        t['min_cluster'] = {'1x': 2, '2x': 3}
        if cat == 'bust':
            ew = [r['eye']['near'] for r in rows if r.get('eye', {}).get('near')]
            C['sh']['eye_near'] = band(ew)
            C['sh']['eye_found_share'] = rnd(len(ew) / len(rows), 3)
            t['eye_width'] = [int(np.floor(pct(ew, 5))), int(np.ceil(pct(ew, 95)))]
        C['target'] = t
        T['categories'][cat] = C
    json.dump(T, open(path, 'w'), indent=1)
    print('wrote', path)


def top_colours(ol, k=4):
    from collections import Counter
    c = Counter(o['colour'] for o in ol)
    n = len(ol) or 1
    return [[col, round(m / n, 3)] for col, m in c.most_common(k)]


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('step', choices=['survey', 'write'])
    ap.add_argument('--lib')
    ap.add_argument('--out')
    ap.add_argument('--survey')
    ap.add_argument('--n', type=int, default=600)
    ap.add_argument('--cats', nargs='*', default=list(S.CATS))
    ap.add_argument('--targets', default=S.TARGETS)
    a = ap.parse_args()
    if a.step == 'survey':
        survey(S.lib_path(a.lib), a.n, a.out, a.cats)
    else:
        write(json.load(open(a.survey)), a.targets)
