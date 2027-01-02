#!/usr/bin/env python3
"""shmeasure.py: measure one sprite against its category's Sun Haven targets (sh_targets.json), before anyone looks at it
(SH_PARITY_PLAN.md §4 step 3; Phase F1).

    python3 -I shmeasure.py <png> --cat <category> [--scale 2] [--json out.json] [--crop x,y,w,h] [--compare <sh_png>] [--ref]

    <png>        the piece (RGBA). A sheet? measure one frame with --crop x,y,w,h.
    --cat        bust, npc_sprite, clothing_piece, item_icon, crop_stage, tree, rock_ore, furniture, house, floor_wall,
                 creature, ui_icon
    --scale      our density against Sun Haven's: 2 for our world art (the default), 1 for busts (always) or 1x art
    --json       where to write the measures (default ./measures.json)
    --compare    a Sun Haven native of the same kind: its numbers are printed beside ours (measured as --ref, scale 1).
                 Pass a path inside the scratchpad library; nothing of it is copied anywhere.
    --ref        the piece IS a Sun Haven native (calibration): scale 1, palette checked against the Sun Haven band
    --targets    another targets file (default: sh_targets.json beside this script)

Prints PASS / FAIL / n/a per measure with the target beside it, and an overall verdict (exit code 1 on any FAIL).
What each measure means: see "_measures" in sh_targets.json, and shcore.py's notes.
"""
import argparse, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
import shcore as S  # noqa: E402


def prepare(a, cat, ref):
    """trim to the opaque box; a floor or wall: one tile (a Sun Haven swatch: its repeating tile or a 96 px patch)"""
    if S.CATS[cat].get('tile'):
        if ref:
            t = S.periodic_tile(a)
            return t[0] if t is not None and min(t[1]) >= 16 else a[:96, :96]
        return a
    return S.trim(a)


def line_mask(a, depth=1):
    """shcore.analyse's inner line pixels, again: dark (value <= LINE_V), at least LINE_DROP under the brightest
    4-neighbour, and not on the silhouette's outline, taken `depth` px deep (at our 2x density Sun Haven's 1 px outline
    is 2 px, and its inner half is not an inner line)"""
    from scipy import ndimage as ndi
    op = a[..., 3] >= 128
    V = np.where(op, S.srgb_to_lab(a[..., :3].astype(np.int32))[..., 0] / 100, -1.0)
    vmax = np.full(op.shape, -1.0)
    for dy, dx in S.N4:
        vmax = np.maximum(vmax, S._shift(V, dy, dx, -1.0))
    if op.all():
        ring = np.zeros_like(op)
    else:
        core = ndi.binary_erosion(np.pad(op, depth), iterations=depth)[depth:-depth, depth:-depth]
        ring = op & ~core
    return op & ~ring & (V <= S.LINE_V) & (vmax - V >= S.LINE_DROP)


def run_len(m, axis):
    """per pixel of m, the length of the run of m it sits in along `axis` (1: across, 0: down)"""
    mm = m if axis == 1 else m.T
    out = np.zeros(mm.shape, int)
    for i in np.nonzero(mm.any(1))[0]:
        d = np.diff(np.concatenate([[0], mm[i].astype(int), [0]]))
        for s0, e0 in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
            out[i, s0:e0] = e0 - s0
    return out if axis == 1 else out.T


def line_runs(a, width=2):
    """F1 fix (F4 wood and stone): line density counted as dark line RUNS, not dark pixels. At our 2x density Sun Haven's
    1 native px line is 2 of our px, so a true 2 px joint or seam counted every pixel twice (the first 2 px crate measured
    185 against a band of 143). Each line pixel counts 1 / its stroke's width (the shorter of its across and down runs in
    the line mask, at most `width`): a stroke counts its LENGTH, so a 1 px and a 2 px line of the same length read the
    same and Sun Haven's band / 2 (its line length per area at 2x) holds for both. The outline is taken 2 px deep (a 2 px
    outline's inner half is outline, not an inner line). Checked by calibrate.py --upscale 2 (Sun Haven's natives blown up
    2x, a true 2 px line art, measured at --scale 2). Returns (runs, the line mask)."""
    m = line_mask(a, depth=width)
    w = np.minimum(np.minimum(run_len(m, 1), run_len(m, 0)), width)
    return float((1.0 / np.maximum(w, 1))[m].sum()), m


def measure(a, cat, scale=2, ref=False):
    if cat == 'bust' or ref:
        scale = 1
    a = prepare(a, cat, ref)
    res = S.analyse(a, scale=scale, cat=cat)
    if scale >= 2 and not res.get('empty'):
        n, _ = line_runs(a)                 # the F1 fix: runs, not pixels (scale 1 and Sun Haven's own natives unchanged)
        res['line_px_raw'] = res.get('line_px')
        res['line_px'] = round(n, 1)
        res['line_density'] = round(1000.0 * n / res['opaque'], 1)
        res['line_measure'] = 'runs (px / stroke width)'
    if S.CATS[cat].get('tile') and not ref:
        res['seam'] = round(S.seam_ratio(a), 2)
    return res, scale


def _in(v, lo, hi):
    return v is not None and lo <= v <= hi


def check(res, cat, T, scale, ref=False):
    """[(measure, value, target, status)] for one measured piece"""
    t = T['categories'][cat]['target']
    out = []
    if res.get('empty'):
        return [('opaque pixels', res.get('opaque', 0), '>= 4', 'FAIL')]
    s = scale
    if t.get('size'):
        w, h = res['size']
        (w0, w1), (h0, h1) = t['size']['w'], t['size']['h']
        out.append(('size', f'{w}x{h}', f'w {w0 * s}-{w1 * s}, h {h0 * s}-{h1 * s}',
                    'PASS' if _in(w, w0 * s, w1 * s) and _in(h, h0 * s, h1 * s) else 'FAIL'))
    else:
        out.append(('size', f"{res['size'][0]}x{res['size'][1]}", 'none (a tile)', 'n/a'))
    use_sh = ref or (scale == 1 and cat != 'bust')
    lo, hi = t['palette_sh'] if use_sh else t['palette_ours']
    out.append(('palette', res['palette'], f'{lo}-{hi}' + (' (Sun Haven band)' if use_sh else ' (ours)'),
                'PASS' if _in(res['palette'], lo, hi) else 'FAIL'))
    o, ot = res.get('outline', {}), t.get('outline')
    if ot and not o.get('tile'):
        v0, v1 = ot['value']
        out.append(('outline value', f"{o['value']:.3f} ({o['colour']})", f'{v0:.2f}-{v1:.2f}', 'PASS' if _in(o['value'], v0, v1) else 'FAIL'))
        warm = ot['hue'][0] <= o['hue'] <= ot['hue'][1]
        ok = o['chroma'] >= ot['chroma_min'] and (warm or o['value'] <= v1)
        out.append(('outline colour', f"hue {o['hue']:.0f}, chroma {o['chroma']:.1f}",
                    f"chroma >= {ot['chroma_min']:.1f}, warm (hue {ot['hue'][0]}-{ot['hue'][1]}) or dark; ideal {ot['colour']}", 'PASS' if ok else 'FAIL'))
        out.append(('outline gaps', f"dark {o['dark_share']:.2f}, {o['gap_runs']} gap runs ({o['gap_px']} px)",
                    f"dark share >= {ot['dark_share_min']:.2f}", 'PASS' if o['dark_share'] >= ot['dark_share_min'] else 'FAIL'))
    else:
        out.append(('outline', f"darkest common colour {o.get('colour')} ({o.get('value')})", 'none (a tile)', 'n/a'))
    tm = t['tones_min'] if scale <= 1 else t['tones_min_2x']
    out.append(('tones (main material)', f"{res['tones_main']} (major materials {res['tones_major']})", f'>= {tm}',
                'PASS' if res['tones_main'] >= tm else 'FAIL'))
    mx = t['small_rate_max'] / (s * s)
    out.append(('small clusters', f"{res['small_rate']:.1f}/1000 ({res['small_clusters']} under {res['min_cluster']} px)", f'<= {mx:.1f}/1000',
                'PASS' if res['small_rate'] <= mx else 'FAIL'))
    l0, l1 = t['line_density'][0] / s, t['line_density'][1] / s
    out.append(('line density', f"{res['line_density']:.1f}/1000", f'{l0:.1f}-{l1:.1f}', 'PASS' if _in(res['line_density'], l0, l1) else 'FAIL'))
    vs = res['value_sep']
    if vs['weighted_median'] is None:
        out.append(('value separation', 'one material only', f">= {t['value_sep_min']:.3f}", 'n/a'))
    else:
        out.append(('value separation', f"{vs['weighted_median']:.3f} (min {vs['min']:.3f}, {vs['pairs']} pairs)", f">= {t['value_sep_min']:.3f}",
                    'PASS' if vs['weighted_median'] >= t['value_sep_min'] else 'FAIL'))
    if cat == 'bust':
        e = res.get('eye', {})
        e0, e1 = t['eye_width']
        if e.get('near'):
            out.append(('eye width (approx.)', f"{e['near']} (far eye {e['far']})", f'{e0}-{e1}', 'PASS' if _in(e['near'], e0, e1) else 'FAIL'))
        else:
            out.append(('eye width (approx.)', 'not found', f'{e0}-{e1}', 'n/a'))
    if 'seam' in res:
        out.append(('seam (tile wrap)', f"{res['seam']:.2f}", f"<= {t['seam_max']}", 'PASS' if res['seam'] <= t['seam_max'] else 'FAIL'))
    return out


def run(path, cat, scale=2, ref=False, crop=None, targets=S.TARGETS):
    T = S.load_targets(targets)
    a = S.load_rgba(path)
    if crop:
        x, y, w, h = crop
        a = a[y:y + h, x:x + w]
    res, sc = measure(a, cat, scale, ref)
    res.pop('_pairs', None)
    return res, sc, check(res, cat, T, sc, ref)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('png')
    ap.add_argument('--cat', required=True, choices=list(S.CATS))
    ap.add_argument('--scale', type=int, default=2)
    ap.add_argument('--json', default='measures.json')
    ap.add_argument('--crop')
    ap.add_argument('--compare')
    ap.add_argument('--ref', action='store_true')
    ap.add_argument('--targets', default=S.TARGETS)
    a = ap.parse_args()
    crop = tuple(int(v) for v in a.crop.split(',')) if a.crop else None
    res, sc, chk = run(a.png, a.cat, a.scale, a.ref, crop, a.targets)
    cmp_ = None
    if a.compare:
        cres, _, cchk = run(a.compare, a.cat, 1, True, None, a.targets)
        cmp_ = {'file': os.path.basename(a.compare), 'measures': cres, 'checks': [list(c) for c in cchk]}
    who = 'SUN HAVEN (ref)' if a.ref else 'OURS'
    print(f'{os.path.basename(a.png)}  [{a.cat}, scale {sc}{", Sun Haven native" if a.ref else ""}]')
    if cmp_:
        print(f"{'measure':24s} {who:38s} {'SUN HAVEN ' + cmp_['file'][:24]:38s} target (ours)")
        cm = {c[0]: c for c in cmp_['checks']}
        for m, v, t, st in chk:
            c = cm.get(m)
            cv = f'{c[1]} [{c[3]}]' if c else '-'
            print(f'{m:24s} {str(v)[:30]:30s} {st:7s} {cv[:38]:38s} {t}')
    else:
        for m, v, t, st in chk:
            print(f'  {st:5s} {m:24s} {str(v):44s} target {t}')
    fails = [c[0] for c in chk if c[3] == 'FAIL']
    verdict = 'PASS' if not fails else 'FAIL (' + ', '.join(fails) + ')'
    print('VERDICT:', verdict)
    out = {'file': os.path.abspath(a.png), 'category': a.cat, 'scale': sc, 'sun_haven_native': a.ref, 'crop': crop,
           'checks': [{'measure': m, 'value': str(v), 'target': t, 'status': st} for m, v, t, st in chk],
           'pass': not fails, 'measures': res}
    if cmp_:
        out['compare'] = cmp_
    json.dump(out, open(a.json, 'w'), indent=1, default=lambda x: x.tolist() if hasattr(x, 'tolist') else str(x))
    print('wrote', a.json)
    return 0 if not fails else 1


if __name__ == '__main__':
    sys.exit(main())
