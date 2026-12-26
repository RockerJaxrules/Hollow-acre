#!/usr/bin/env python3
"""ramps.py: Hollow Acre's master material ramps, one source for every generator (SH_PARITY_PLAN.md §6 F2).

Every ramp has six steps: outline, deep, shadow, base, light, highlight (STANDARD §3).

    from ramps import ramp, ramp_png, make_ramp
    ramp('cloth', 'oxblood')          -> [(r, g, b) x 6], outline first
    ramp_png('swatches.png')          -> a swatch sheet of every ramp (ours only: safe anywhere)
    make_ramp((r, g, b), 'cloth')     -> a ramp for any base colour, built the same way

    python3 -I ramps.py build                     rebuild ramps.json from sh_material_stats.json (no library needed)
    python3 -I ramps.py png --out swatches.png    the swatch sheet
    python3 -I ramps.py compat                    compare with the wardrobe's ramp2 (hd_index.ramp2 = wardrobe378.js rampV2)
    SH_LIB=<lib> python3 -I ramps.py calibrate    re-measure Sun Haven's materials into sh_material_stats.json

How the ramps are made:
 1. Sun Haven's value structure is MEASURED per material (calibrate): from each library piece of the right kind (skin from the
    busts' faces and the NPC sprites' heads, hair from the worn wigs and the busts' crowns, cloth from the worn clothing pieces
    and the busts' torsos, wood from wooden furniture, leaves from the mature trees and crops, stone from the rock nodes and
    stone floors, metals from the iron / copper / gold / rusty tools and bars, water and glass from bottles and potions) the
    material's colours are eyedropped (shcore.families_of) and its steps around the base are read: how far down the shadow
    steps go (a ratio of the base's value), how far up the lights go (a share of the way to white), and how the chroma
    changes per step. The medians per material are kept in sh_material_stats.json (numbers only, no pixels). Sun Haven
    publishes no soil sprite: soil borrows the earthy browns of wooden furniture and brown stone floors (a proxy).
 2. Our ramps keep those value steps and chroma ratios and put our own hues on them (STANDARD §3): shadows turn toward violet,
    lights toward warm yellow, no pure hues (chroma at most 85 % of what sRGB can show), cloth and skin stop at the light step
    (their highlight is listed but flagged unused), and every step stays at least MIN_DV apart in value so the steps survive
    the moon grade. The outline is Sun Haven's dark warm brown (#2e1a01) with a quarter of the material's deep tone mixed in.
 3. The bases are our dark autumn horror colours (brick red, ochre, moss, olive, bruised denim, oxblood, chestnut, auburn),
    their values placed inside Sun Haven's measured range for the material.
"""
import argparse, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import shcore as S  # noqa: E402

RAMPS = os.path.join(HERE, 'ramps.json')
STATS = os.path.join(HERE, 'sh_material_stats.json')
STEPS = ['outline', 'deep', 'shadow', 'base', 'light', 'highlight']
SH_OUTLINE = (0x2e, 0x1a, 0x01)
VIOLET_H = 305.0        # Lab hue of a violet: where shadows lean
WARM_H = 85.0           # Lab hue of a warm yellow: where lights lean
HUE_SHIFT = {'deep': 24, 'shadow': 12, 'light': 10, 'highlight': 16}     # degrees toward the target, at most
MIN_DV = {'deep': 5, 'shadow': 7, 'base': 7, 'light': 7, 'highlight': 6}  # L* above the step below
CHROMA_CAP = 0.85       # no pure hues: at most this share of the sRGB gamut's chroma at that value and hue
AUTUMN_C = 0.92         # our chroma against Sun Haven's (a touch quieter: horror, not candy)
STOP_AT_LIGHT = {'skin', 'cloth'}
FALLBACK = {'metal_rust': 'metal_copper', 'metal_iron': 'stone'}

# ---------------------------------------------------------------------------------------------- Sun Haven eyedrops
WOOD_WORDS = ['wood', 'wooden', 'oak', 'table', 'chair', 'shelf', 'crate', 'barrel', 'cabinet', 'dresser', 'bench', 'log',
              'stool', 'desk', 'bookshelf', 'bookcase', 'drawer', 'cupboard', 'plank', 'rustic', 'farm']
SOURCES = {
    'skin':   [{'cat': 'bust', 'pick': 'face'}, {'cat': 'npc_sprite', 'pick': 'head'}],
    'hair':   [{'cat': 'clothing_piece', 'folder': 'wigs', 'pick': 'main'}, {'cat': 'bust', 'pick': 'crown'}],
    'cloth':  [{'cat': 'clothing_piece', 'not_folder': 'wigs', 'pick': 'main'}, {'cat': 'bust', 'pick': 'torso'}],
    'wood':   [{'cat': 'furniture', 'words': WOOD_WORDS, 'pick': 'brown'}],
    'stone':  [{'cat': 'rock_ore', 'words': ['stone', 'rock', 'boulder'], 'pick': 'grey'},
               {'cat': 'floor_wall', 'words': ['stone', 'cobblestone', 'brick', 'castle'], 'pick': 'grey'}],
    'metal_iron':   [{'cat': 'item_icon', 'words': ['iron', 'steel'], 'pick': 'grey'}],
    'metal_copper': [{'cat': 'item_icon', 'words': ['copper'], 'pick': 'orange'}],
    'metal_gold':   [{'cat': 'item_icon', 'words': ['gold', 'golden'], 'pick': 'yellow'}],
    'metal_rust':   [{'cat': 'item_icon', 'words': ['rusty', 'rust', 'old', 'broken', 'scrap'], 'pick': 'rusty'}],
    'leaves': [{'cat': 'tree', 'pick': 'green'}, {'cat': 'crop_stage', 'pick': 'green'}],
    'soil':   [{'cat': 'furniture', 'words': WOOD_WORDS, 'pick': 'brown'},
               {'cat': 'floor_wall', 'words': ['brown', 'dirt', 'terracotta', 'cobblestone', 'log', 'rustic'], 'pick': 'brown'}],
    'water':  [{'cat': 'item_icon', 'words': ['water', 'potion', 'bottle', 'juice', 'ice', 'soda', 'tea', 'brine'], 'pick': 'blue'}],
    'glass':  [{'cat': 'item_icon', 'words': ['bottle', 'glass', 'jar', 'potion', 'vial'], 'pick': 'pale'}],
}


def _base(f):
    return max(f['colours'], key=lambda c: c[1])


def _skinlike(c):
    return 30 <= c[4] <= 80 and 8 <= c[3] <= 50 and 0.4 <= c[2] <= 0.93


def pick_family(fams, how, op):
    if not fams:
        return None
    ys = np.nonzero(op.any(1))[0]
    top, hf = ys.min(), ys.max() - ys.min() + 1

    def zone(f, a, b):
        return int(f['mask'][top + int(a * hf):top + int(b * hf) + 1].sum())
    big = [f for f in fams if f['share'] >= 0.04]
    filt = {
        'main': lambda f: True,
        'brown': lambda f: 35 <= _base(f)[4] <= 85 and 10 <= _base(f)[3] <= 50 and 0.2 <= _base(f)[2] <= 0.75,
        'grey': lambda f: _base(f)[3] < 14,
        'orange': lambda f: 30 <= _base(f)[4] <= 68 and _base(f)[3] >= 25,
        'yellow': lambda f: 68 <= _base(f)[4] <= 105 and _base(f)[3] >= 30,
        'rusty': lambda f: 25 <= _base(f)[4] <= 70 and 15 <= _base(f)[3] <= 50 and _base(f)[2] <= 0.6,
        'green': lambda f: 100 <= _base(f)[4] <= 170 and _base(f)[3] >= 12,
        'blue': lambda f: 195 <= _base(f)[4] <= 290 and _base(f)[3] >= 15 and _base(f)[2] >= 0.35,
        'pale': lambda f: _base(f)[2] >= 0.7 and _base(f)[3] < 20,
    }
    if how == 'face':
        c = [f for f in big if _skinlike(_base(f))]
        return max(c, key=lambda f: zone(f, .12, .40)) if c else None
    if how == 'head':
        c = [f for f in big if _skinlike(_base(f))]
        return max(c, key=lambda f: zone(f, .15, .45)) if c else None
    if how == 'crown':
        c = [f for f in big if not _skinlike(_base(f))]
        return max(c, key=lambda f: zone(f, 0, .12)) if c else None
    if how == 'torso':
        c = [f for f in big if not _skinlike(_base(f))]
        return max(c, key=lambda f: zone(f, .6, 1)) if c else None
    c = [f for f in big if filt[how](f)]
    return c[0] if c else None


def ramp_sample(f):
    """Sun Haven steps of one eyedropped material: value ratios, chroma ratios and hue turns around its base"""
    tot = sum(c[1] for c in f['colours'])
    sig = [c for c in f['colours'] if c[1] >= max(2, 0.03 * tot)]
    b = _base(f)
    Lb, Cb, hb = b[2] * 100, b[3], b[4]
    dark = sorted([c for c in sig if c[2] * 100 < Lb - 2], key=lambda c: -c[2])
    lite = sorted([c for c in sig if c[2] * 100 > Lb + 2], key=lambda c: c[2])
    s = {'L': Lb, 'C': Cb, 'h': hb, 'n_steps': len(sig)}

    def turn(c):
        d = (c[4] - hb + 540) % 360 - 180
        return d if (Cb >= 10 and c[3] >= 10) else None
    for k, (name, lst) in enumerate([('shadow', dark), ('light', lite)]):
        if lst:
            c = lst[0]
            s['r_' + name] = c[2] * 100 / Lb if name == 'shadow' else (c[2] * 100 - Lb) / max(1e-6, 100 - Lb)
            s['c_' + name] = c[3] / Cb if Cb >= 4 else None
            s['t_' + name] = turn(c)
        nm2 = 'deep' if name == 'shadow' else 'highlight'
        if len(lst) >= 2:
            c = lst[-1]
            s['r_' + nm2] = c[2] * 100 / Lb if name == 'shadow' else (c[2] * 100 - Lb) / max(1e-6, 100 - Lb)
            s['c_' + nm2] = c[3] / Cb if Cb >= 4 else None
            s['t_' + nm2] = turn(c)
    return s


def calibrate(lib, per_source=400, write=True):
    """eyedrop Sun Haven's materials. Returns the full result (with each sample, for the owner sheet's swatches, in memory
    only); writes sh_material_stats.json with the AGGREGATES only (medians and percentiles: no single piece's colour)."""
    from derive_targets import spread_sample
    out = {'_about': ('Sun Haven material steps, eyedropped by ramps.py calibrate from the reference library: aggregates only '
                      '(medians and percentiles over many pieces; no single piece\'s colour, no pixels). Per material: r_* value '
                      'ratios (shadow, deep: their L* over the base L*; light, highlight: the share of the way from the base to '
                      'white), c_* chroma over the base chroma, t_* hue turn in degrees (Sun Haven\'s own; ours replaces it), '
                      'and the bases\' spread (L* percentiles 10/25/50/75/90, median C*, chroma-weighted mean hue).'), 'classes': {}}
    for cls, srcs in SOURCES.items():
        samples = []
        for src in srcs:
            items = S.pool(lib, src['cat'], src.get('words'))
            if src.get('folder'):
                items = [it for it in items if '/' + src['folder'] + '/' in '/' + it[0]]
            if src.get('not_folder'):
                items = [it for it in items if '/' + src['not_folder'] + '/' not in '/' + it[0]]
            for rel, name in spread_sample(items, per_source, seed=5):
                a = S.load_piece(lib, rel, src['cat'])
                if a is None:
                    continue
                f = pick_family(S.families_of(a), src['pick'], a[..., 3] >= 128)
                if f is None or len(f['colours']) < 2:
                    continue
                sm = ramp_sample(f)
                sm['src'] = src['cat']
                sm['name'] = name
                samples.append(sm)
        out['classes'][cls] = summarise(samples)
        if write:
            print(f"{cls:13s} {len(samples):4d} samples  base L* {out['classes'][cls]['base']['L']}", flush=True)
    if write:
        agg = {'_about': out['_about'], 'classes': {k: {kk: vv for kk, vv in v.items() if kk != 'samples'} for k, v in out['classes'].items()}}
        json.dump(agg, open(STATS, 'w'), indent=1)
        print('wrote', STATS)
    return out


def _med(v):
    v = [x for x in v if x is not None]
    return round(float(np.median(v)), 3) if v else None


def _cmean(hs, w=None):
    hs = np.radians(np.asarray(hs, float))
    w = np.ones(len(hs)) if w is None else np.asarray(w, float)
    return round(float(np.degrees(np.arctan2((w * np.sin(hs)).sum(), (w * np.cos(hs)).sum())) % 360), 1)


def summarise(samples):
    steps = {}
    for k in ['r_deep', 'r_shadow', 'r_light', 'r_highlight', 'c_deep', 'c_shadow', 'c_light', 'c_highlight',
              't_deep', 't_shadow', 't_light', 't_highlight']:
        steps[k] = _med([s.get(k) for s in samples])
    L = [s['L'] for s in samples]
    return {'n': len(samples), 'steps': steps,
            'base': {'L': [round(float(np.percentile(L, q)), 1) for q in (10, 25, 50, 75, 90)] if L else None,
                     'C_median': _med([s['C'] for s in samples]),
                     'h_mean': _cmean([s['h'] for s in samples], [s['C'] for s in samples]) if samples else None},
            'n_steps_median': _med([s['n_steps'] for s in samples]),
            'samples': samples}


# ---------------------------------------------------------------------------------------------- our ramps
def toward(h, t, amt):
    d = (t - h + 540) % 360 - 180
    return t if abs(d) <= amt else (h + math.copysign(amt, d)) % 360


def _gamut_ok(L, C, h):
    rgb = S.lab_to_srgb(S.lch_to_lab(L, C, h))
    lab = S.lch_to_lab(L, C, h)
    back = S.srgb_to_lab(np.round(rgb))
    return float(np.sqrt(((back - lab) ** 2).sum())) < 1.5


def cmax(L, h):
    lo, hi = 0.0, 150.0
    for _ in range(22):
        mid = (lo + hi) / 2
        if _gamut_ok(L, mid, h):
            lo = mid
        else:
            hi = mid
    return lo


def lch_rgb(L, C, h):
    C = min(C, CHROMA_CAP * cmax(L, h))
    return tuple(int(v) for v in np.round(S.lab_to_srgb(S.lch_to_lab(L, max(0.0, C), h))))


def structure(cls, stats=None):
    """Sun Haven's measured step structure of a material class (medians), with fallbacks where a step was never seen"""
    stats = stats or load_stats()
    key = cls
    if stats['classes'].get(key, {}).get('n', 0) < 8:
        key = FALLBACK.get(cls, cls)                # too few Sun Haven samples: borrow a sibling's structure
    st = dict(stats['classes'].get(key, {}).get('steps', {}))
    fb = {'r_deep': 0.45, 'r_shadow': 0.72, 'r_light': 0.32, 'r_highlight': 0.6,
          'c_deep': 1.0, 'c_shadow': 1.05, 'c_light': 0.9, 'c_highlight': 0.75}
    for k, v in fb.items():
        if st.get(k) is None:
            st[k] = v
    # bound what a thin sample can do: a deep step at least 30 % of the base's value, chroma at most 1.6x the base's
    st['r_deep'] = max(0.3, st['r_deep'])
    for k in ('c_deep', 'c_shadow', 'c_light', 'c_highlight'):
        st[k] = min(1.6, st[k])
    return st


def make_ramp(base, cls, stats=None):
    """our six steps for a base colour (an (r, g, b) or a (L*, C*, h) tuple with 'lch' as a 4th item) of a material class:
    Sun Haven's value steps and chroma ratios, our hue shift (violet shadows, warm lights), no pure hues, steps kept apart"""
    if len(base) == 4 and base[3] == 'lch':
        L, C, h = base[:3]
    else:
        L, C, h = S.lch(S.srgb_to_lab(base)).tolist()
    st = structure(cls.split(':')[0], stats)
    C *= AUTUMN_C
    # lift a base too dark for its steps to part (as the wardrobe's ramp2 does), lower one too light for its lights to show
    need_low = 11.6 + MIN_DV['deep'] + MIN_DV['shadow'] + MIN_DV['base']
    L = max(L, need_low)
    L = min(L, 100 - MIN_DV['light'] - MIN_DV['highlight'] - 2)
    Ls = {'deep': L * st['r_deep'], 'shadow': L * st['r_shadow'], 'base': L,
          'light': L + (100 - L) * st['r_light'], 'highlight': L + (100 - L) * st['r_highlight']}
    # keep the steps apart: walk down from the base and up from it
    Ls['shadow'] = min(Ls['shadow'], L - MIN_DV['base'])
    Ls['deep'] = min(Ls['deep'], Ls['shadow'] - MIN_DV['shadow'])
    Ls['deep'] = max(Ls['deep'], 11.6 + MIN_DV['deep'])
    if Ls['shadow'] < Ls['deep'] + MIN_DV['shadow']:
        Ls['shadow'] = Ls['deep'] + MIN_DV['shadow']
    Ls['light'] = max(min(Ls['light'], 98.0 - MIN_DV['highlight']), L + MIN_DV['light'])
    Ls['highlight'] = min(98.0, max(Ls['highlight'], Ls['light'] + MIN_DV['highlight']))
    Cs = {'deep': C * st['c_deep'], 'shadow': C * st['c_shadow'], 'base': C, 'light': C * st['c_light'], 'highlight': C * st['c_highlight']}
    hs = {'base': h}
    for k in ('deep', 'shadow'):
        hs[k] = toward(h, VIOLET_H, HUE_SHIFT[k])
    for k in ('light', 'highlight'):
        hs[k] = toward(h, WARM_H, HUE_SHIFT[k])
    if C < 8:                       # a grey still leans: cool violet shadows, warm lights
        for k, c0 in (('deep', 5), ('shadow', 3.5), ('light', 3), ('highlight', 4)):
            Cs[k] = max(Cs[k], c0)
            hs[k] = VIOLET_H if k in ('deep', 'shadow') else WARM_H
    rgb = {k: lch_rgb(Ls[k], Cs[k], hs[k]) for k in Ls}
    # the outline: Sun Haven's warm dark brown, a quarter of the deep tone mixed in, at the brown's value
    ob = S.srgb_to_lab(SH_OUTLINE)
    dl = S.srgb_to_lab(rgb['deep'])
    dl = np.array([ob[0], dl[1] * 0.6, dl[2] * 0.6])
    ol = 0.75 * ob + 0.25 * dl
    rgb['outline'] = tuple(int(v) for v in np.round(S.lab_to_srgb(ol)))
    return [rgb[k] for k in STEPS]


# our bases: (L*, C*, Lab hue). Values sit inside Sun Haven's measured range for the material (see build()).
BASES = {
    'skin': {'fair': (86, 17, 62), 'light': (78, 22, 60), 'medium': (68, 27, 58), 'tan': (57, 30, 55),
             'brown': (45, 29, 52), 'deep': (33, 24, 50)},
    'hair': {'blonde': (72, 38, 82), 'light_brown': (52, 30, 66), 'brown': (38, 26, 60), 'black': (16, 5, 285),
             'auburn': (38, 42, 44), 'red': (46, 55, 42), 'grey': (62, 4, 250), 'white': (88, 5, 90),
             'pink': (66, 40, 355), 'blue': (42, 36, 265)},
    'cloth': {'red': (44, 46, 36), 'oxblood': (28, 36, 22), 'ochre': (60, 44, 74), 'mustard': (68, 48, 88),
              'moss': (46, 32, 115), 'olive': (42, 28, 102), 'green': (45, 38, 142), 'teal': (45, 26, 196),
              'denim': (46, 26, 256), 'navy': (28, 26, 272), 'purple': (38, 36, 306), 'plum': (30, 30, 332),
              'brown': (36, 26, 62), 'tan': (66, 24, 72), 'black': (18, 4, 285), 'white': (90, 5, 88), 'grey': (56, 4, 260)},
    'wood': {'light': (56, 30, 70), 'mid': (42, 30, 62), 'dark': (30, 24, 55)},
    'stone': {'grey': (56, 4, 255), 'warm': (56, 11, 72), 'mossy': (50, 15, 118)},
    'metal': {'iron': (50, 6, 255), 'copper': (46, 40, 52), 'gold': (72, 54, 86), 'rust': (38, 34, 46)},
    'leaves': {'spring': (62, 40, 122), 'summer': (45, 34, 136), 'autumn': (50, 44, 52), 'winter': (54, 12, 160)},
    'soil': {'dry': (50, 18, 72), 'wet': (28, 15, 62), 'tilled': (38, 22, 60)},
    'water': {'water': (45, 26, 232)},
    'glass': {'glass': (80, 9, 210)},
}
CLASS_OF = {'skin': 'skin', 'hair': 'hair', 'cloth': 'cloth', 'wood': 'wood', 'stone': 'stone', 'leaves': 'leaves',
            'soil': 'soil', 'water': 'water', 'glass': 'glass'}


def stats_class(family, name):
    if family == 'metal':
        return 'metal_' + name
    return CLASS_OF[family]


def load_stats():
    return json.load(open(STATS))


def build():
    stats = load_stats()
    out = {'_about': ('Hollow Acre master ramps (ramps.py build). Six steps each: outline, deep, shadow, base, light, highlight. '
                      'Values and chroma ratios from Sun Haven\'s measured steps per material (sh_material_stats.json), hues '
                      'ours: shadows toward violet (Lab hue %d), lights toward warm yellow (%d); no pure hues (chroma <= %d %% '
                      'of the gamut); cloth and skin stop at the light step ("stop": "light", the highlight listed but not '
                      'for use); steps at least %s L* apart.' % (VIOLET_H, WARM_H, CHROMA_CAP * 100, MIN_DV)),
           'steps': STEPS, 'families': {}}
    for fam, names in BASES.items():
        out['families'][fam] = {}
        for nm, b in names.items():
            cls = stats_class(fam, nm)
            R = make_ramp((*b, 'lch'), cls, stats)
            ent = {'ramp': [S.hx(c) for c in R], 'base_lch': list(b), 'class': cls,
                   'values': [round(float(S.value(c)), 3) for c in R]}
            if fam in STOP_AT_LIGHT:
                ent['stop'] = 'light'
            out['families'][fam][nm] = ent
    out['compat'] = compat(quiet=True)
    json.dump(out, open(RAMPS, 'w'), indent=1)
    print('wrote', RAMPS)


_CACHE = {}


def ramp(family, name):
    """the six steps (outline, deep, shadow, base, light, highlight) of a master ramp, as (r, g, b) tuples"""
    if 'R' not in _CACHE:
        _CACHE['R'] = json.load(open(RAMPS))
    return [S.unhex(h) for h in _CACHE['R']['families'][family][name]['ramp']]


def names():
    if 'R' not in _CACHE:
        _CACHE['R'] = json.load(open(RAMPS))
    return {f: list(v) for f, v in _CACHE['R']['families'].items()}


# ---------------------------------------------------------------------------------------------- the wardrobe
def _ramp2():
    sys.path.insert(0, os.path.dirname(HERE))
    import hd_index  # noqa: E402  (the wardrobe's ramp: hd_index.ramp2 = wardrobe378.js rampV2 / wdRamp2, test_ramp2.js)
    return hd_index


def compat(quiet=False):
    """our ramp builder against the wardrobe's ramp2 on the character maker's own swatches (custom.js) and on our skin, hair
    and cloth bases: mean L* difference per step (ours minus theirs) and mean dE76. The player ramps are not changed."""
    try:
        H = _ramp2()
    except Exception as e:  # the repo's hd_index is not there: skip
        return {'error': str(e)}
    import re
    src = open(os.path.join(os.path.dirname(os.path.dirname(HERE)), '..', 'src', 'custom.js')).read()
    sw = {k: re.findall(r"'#([0-9a-fA-F]{6})'", re.search(k + r":\[([^\]]*)\]", src).group(1)) for k in ('skin', 'hair', 'shirt')}
    res = {}
    for kind, cls, key in (('skin', 'skin', 'skin'), ('hair', 'hair', 'hair'), ('cloth', 'cloth', 'shirt')):
        dL = np.zeros(6)
        dE = np.zeros(6)
        dh = np.zeros(6)
        n = 0
        for h in sw[key] + [S.hx(lch_rgb(*b))[1:] for b in BASES[cls].values()]:
            c = S.unhex(h)
            ours = np.array(make_ramp(c, cls), float)
            theirs = np.array(H.ramp2(c, kind), float)
            lo, lt = S.srgb_to_lab(ours), S.srgb_to_lab(theirs)
            dL += lo[:, 0] - lt[:, 0]
            dE += np.sqrt(((lo - lt) ** 2).sum(-1))
            ho, ht = S.lch(lo)[:, 2], S.lch(lt)[:, 2]
            dh += [((a - b + 540) % 360 - 180) for a, b in zip(ho, ht)]
            n += 1
        res[kind] = {'n_colours': n, 'mean_dL_per_step': [round(float(x / n), 1) for x in dL],
                     'mean_dE_per_step': [round(float(x / n), 1) for x in dE],
                     'mean_hue_turn_per_step': [round(float(x / n), 1) for x in dh]}
    res['_note'] = ('ours minus the wardrobe ramp2, per step (outline, deep, shadow, base, light, highlight), over the character '
                    'maker\'s swatches and our bases. The player ramps are NOT changed: the master ramps are for world art, '
                    'portraits and new generators; the wardrobe keeps ramp2 so every dye and saved look stays as it is.')
    if not quiet:
        for k, v in res.items():
            if k.startswith('_'):
                continue
            print(f"{k:6s} n {v['n_colours']:2d}  dL* {v['mean_dL_per_step']}  dE {v['mean_dE_per_step']}  hue turn {v['mean_hue_turn_per_step']}")
        print(res['_note'])
    return res


# ---------------------------------------------------------------------------------------------- the swatch sheet
def ramp_png(out, cell=22, sh=None):
    """a swatch sheet of every master ramp (ours only). sh: optional {family: {name: [6 hex]}} drawn beside, labelled
    SUN HAVEN (used by the owner sheet, which lives in a gitignored judge folder)."""
    from PIL import Image, ImageDraw, ImageFont
    R = json.load(open(RAMPS))['families']
    try:
        f = ImageFont.load_default(size=12)
    except TypeError:
        f = ImageFont.load_default()
    rows = [(fam, nm, ent) for fam, d in R.items() for nm, ent in d.items()]
    lw = 150
    colw = lw + 6 * cell + 18 + ((6 * cell + 120) if sh else 0)
    ncol = 3
    per = math.ceil(len(rows) / ncol)
    H = 34 + per * (cell + 4) + 10
    im = Image.new('RGB', (ncol * colw + 10, H), (44, 42, 48))
    dr = ImageDraw.Draw(im)
    dr.text((10, 8), 'Hollow Acre master ramps: outline, deep, shadow, base, light, highlight' +
            ('   |   SUN HAVEN median eyedrop of the same material (study only)' if sh else ''), font=f, fill=(236, 232, 222))
    for i, (fam, nm, ent) in enumerate(rows):
        cx, cy = 10 + (i // per) * colw, 34 + (i % per) * (cell + 4)
        dr.text((cx, cy + 4), f'{fam}: {nm}', font=f, fill=(236, 232, 222))
        for k, hx_ in enumerate(ent['ramp']):
            x = cx + lw + k * cell
            dr.rectangle([x, cy, x + cell - 1, cy + cell - 1], fill=S.unhex(hx_))
        if ent.get('stop') == 'light':
            x = cx + lw + 5 * cell
            dr.line([x + 3, cy + cell - 4, x + cell - 4, cy + 3], fill=(40, 30, 30), width=2)
        if sh and sh.get(fam, {}).get(nm):
            x0 = cx + lw + 6 * cell + 10
            dr.text((x0, cy + 4), 'SH', font=f, fill=(255, 214, 140))
            for k, hx_ in enumerate(sh[fam][nm]):
                x = x0 + 22 + k * cell
                dr.rectangle([x, cy, x + cell - 1, cy + cell - 1], fill=S.unhex(hx_))
    im.save(out)
    return out


def sh_median_ramp(cls, near=None, stats=None, k=12):
    """a Sun Haven 'median eyedrop' ramp of a material, for showing beside ours: the median base (of the k samples nearest
    to `near`, an (L, C, h), when given) with Sun Haven's own median steps and hue turns. Synthesised from the measured
    numbers, so no library pixel is copied."""
    stats = stats or load_stats()
    C_ = stats['classes'][cls]
    sm = C_.get('samples') or []                    # the samples exist only in memory (calibrate(lib, write=False))
    if near is not None and sm:
        Lq, Cq, hq = near
        dist = lambda s: math.sqrt((s['L'] - Lq) ** 2 + (s['C'] - Cq) ** 2 + (min(abs(s['h'] - hq), 360 - abs(s['h'] - hq)) * max(s['C'], Cq) / 57.3) ** 2)
        sm = sorted(sm, key=dist)[:k]
    if not sm:                                      # no samples: the material's median base and steps
        b = C_['base']
        sm = [{'L': b['L'][2], 'C': b['C_median'], 'h': b['h_mean'], **C_['steps']}]
    L = float(np.median([s['L'] for s in sm]))
    C = float(np.median([s['C'] for s in sm]))
    h = _cmean([s['h'] for s in sm], [max(1, s['C']) for s in sm])
    st = {key: _med([s.get(key) for s in sm]) for key in ['r_deep', 'r_shadow', 'r_light', 'r_highlight', 'c_deep', 'c_shadow',
                                                        'c_light', 'c_highlight', 't_deep', 't_shadow', 't_light', 't_highlight']}
    for key, v in structure(cls, stats).items():
        if st.get(key) is None:
            st[key] = v
    out = {'outline': SH_OUTLINE}
    for nm in ('deep', 'shadow', 'light', 'highlight'):
        Ls = L * st['r_' + nm] if nm in ('deep', 'shadow') else L + (100 - L) * st['r_' + nm]
        t = st.get('t_' + nm) or 0.0
        out[nm] = tuple(int(v) for v in np.round(S.lab_to_srgb(S.lch_to_lab(Ls, C * st['c_' + nm], (h + t) % 360))))
    out['base'] = tuple(int(v) for v in np.round(S.lab_to_srgb(S.lch_to_lab(L, C, h))))
    return [S.hx(out[k]) for k in STEPS]


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('step', choices=['calibrate', 'build', 'png', 'compat'])
    ap.add_argument('--lib')
    ap.add_argument('--out', default='ramps_swatches.png')
    a = ap.parse_args()
    if a.step == 'calibrate':
        calibrate(S.lib_path(a.lib))
    elif a.step == 'build':
        build()
    elif a.step == 'png':
        print('wrote', ramp_png(a.out))
    else:
        compat()
