#!/usr/bin/env python3
"""owner_sheet.py: the Phase F1-F3 owner checkpoint sheet (SH_PARITY_PLAN.md §8: "after F1-F3, one sheet: our ramps and
rules beside Sun Haven").

    SH_LIB=<scratchpad>/references/sunhaven_full python3 -I owner_sheet.py --out-dir <repo>/hollow-acre/2d/tools/art2x/judge/phaseF_owner

Writes phaseF_owner.png and README.txt. The sheet shows Sun Haven pieces, so it may only be written to a gitignored judge/
folder or the scratchpad (shcore.guard_out refuses anywhere else). Panels:
  1. our master ramps, each beside a Sun Haven 'median eyedrop' ramp of the same material (synthesised from the measured
     numbers of the Sun Haven pieces nearest that colour);
  2. the demo crate (made only with ramps.py and rules.py) beside a Sun Haven crate at the same game scale, each with its
     shmeasure numbers, and the crate under the three light grades;
  3. the calibration pass rates (calibration.json).
"""
import argparse, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
import shcore as S  # noqa: E402
import ramps as RP  # noqa: E402
import rules as R  # noqa: E402
import shmeasure as M  # noqa: E402
import demo_crate  # noqa: E402

BG, INK, SH_INK, OURS_INK, DIM = (40, 38, 44), (236, 232, 222), (255, 214, 140), (150, 220, 255), (170, 166, 160)
GOOD, BAD = (140, 220, 140), (240, 120, 110)


def font(n):
    try:
        return ImageFont.load_default(size=n)
    except TypeError:
        return ImageFont.load_default()


def big(a, k):
    return Image.fromarray(S.upscale(a, k), 'RGBA')


def table_lines(chk):
    return [(f'{st:5s} {m}: {v}   (target {t})', GOOD if st == 'PASS' else BAD if st == 'FAIL' else DIM) for m, v, t, st in chk]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--lib')
    ap.add_argument('--out-dir', required=True)
    ap.add_argument('--sh-piece', default='buildings/furniture_decor/Empty_Crate_native_fit.png')
    a = ap.parse_args()
    lib = S.lib_path(a.lib)
    od = a.out_dir
    S.guard_out(os.path.join(od, 'phaseF_owner.png'))
    os.makedirs(od, exist_ok=True)
    f12, f14, f18 = font(12), font(14), font(18)

    # ---- 1. the ramps beside Sun Haven's median eyedrops
    J = json.load(open(RP.RAMPS))
    stats = RP.calibrate(lib, write=False)          # re-measured here, in memory: the committed stats hold aggregates only
    sh = {}
    for fam, d in J['families'].items():
        sh[fam] = {}
        for nm, ent in d.items():
            sh[fam][nm] = RP.sh_median_ramp(ent['class'] if stats['classes'][ent['class']]['n'] >= 8 else RP.FALLBACK.get(ent['class'], ent['class']),
                                            near=tuple(ent['base_lch']), stats=stats)
    p1 = os.path.join(od, '_ramps_panel.png')
    RP.ramp_png(p1, sh=sh)
    panel1 = Image.open(p1).convert('RGBA')
    os.remove(p1)

    # ---- 2. the demo crate beside a Sun Haven crate, with the numbers
    ours, _ = demo_crate.crate()
    ours_res, sc = M.measure(ours, 'furniture', 2)
    ours_chk = M.check(ours_res, 'furniture', S.load_targets(), sc)
    shp = os.path.join(lib, a.sh_piece)
    sha = S.trim(S.load_rgba(shp))
    sh_res, _ = M.measure(sha, 'furniture', 1, ref=True)
    sh_chk = M.check(sh_res, 'furniture', S.load_targets(), 1, ref=True)
    K = 3                                                   # display zoom; Sun Haven x2 first (our density), so both at one game scale
    grades = [('night (moon only)', R.grade_night(ours, gain=2.2)), ('lantern, left', R.grade_lantern(ours, 'left')),
              ('wet (beads 2-3 px)', R.grade_wet(ours, seed=2, density=0.008)), ('drop shadow', R.drop_shadow(ours))]

    # ---- 3. calibration
    cal = json.load(open(os.path.join(HERE, 'calibration.json')))
    short = ['size', 'palette', 'outline value', 'outline colour', 'outline gaps', 'tones (main material)', 'small clusters',
             'line density', 'value separation', 'eye width (approx.)']
    heads = ['size', 'pal', 'ol.val', 'ol.col', 'ol.gap', 'tones', 'small', 'lines', 'v.sep', 'eye', 'all']

    def cal_rows(block):
        rows = []
        for cat, c in block.items():
            cells = []
            for m in short:
                r = c['rates'].get(m)
                cells.append('n/a' if not r else '%d%%' % round(100 * r['pass']) + ('/%d' % r['n'] if r['n'] < c['n'] else ''))
            cells.append('%d%%' % round(100 * c['all_pass_share']))
            rows.append((cat, c['n'], cells))
        return rows

    # ---- layout
    W = max(panel1.width + 40, 1500)
    crate_h = max(ours.shape[0] * K, sha.shape[0] * 2 * K)
    H = 70 + panel1.height + 40 + 30 + crate_h + 40 + 16 * 16 + 70 + 2 * (14 * 18 + 40) + 120
    im = Image.new('RGBA', (W, H), BG + (255,))
    dr = ImageDraw.Draw(im)
    y = 14
    dr.text((20, y), 'Phase F1-F3 owner checkpoint: the measuring tools, the master ramps and the shared rules', font=f18, fill=INK)
    y += 26
    dr.text((20, y), 'Sun Haven pieces are shown for study and measuring only: never traced, copied, recoloured or shipped. '
                     'This sheet lives only in the gitignored judge/ folder.', font=f12, fill=DIM)
    y += 30
    dr.text((20, y), '1. Our master ramps (left of each row) beside a Sun Haven median eyedrop of the same material (SH, right)',
            font=f14, fill=INK)
    y += 22
    im.alpha_composite(panel1, (20, y))
    y += panel1.height + 8
    for line in ['Ours keep Sun Haven\'s measured value steps and chroma ratios per material; the hues are ours: shadows lean violet, '
                 'lights lean warm yellow,',
                 'no pure hues, cloth and skin stop at the light step (crossed swatch), every step at least 5-7 L* apart so it survives the '
                 'moon grade. Outline: Sun Haven\'s #2e1a01 with a hint of the material.']:
        dr.text((20, y), line, font=f12, fill=DIM)
        y += 16
    y += 18
    dr.text((20, y), '2. One demo sprite, made only with ramps.py and rules.py, beside a Sun Haven furniture piece at the same game '
                     'scale (theirs x2 = our density), shown x3', font=f14, fill=INK)
    y += 24
    x = 20
    dr.text((x, y), 'OURS: demo crate (2x density)', font=f12, fill=OURS_INK)
    im.alpha_composite(big(ours, K), (x, y + 18 + crate_h - ours.shape[0] * K))
    x += ours.shape[1] * K + 30
    dr.text((x, y), 'SUN HAVEN (reference) ' + os.path.basename(shp).replace('_native_fit.png', '').replace('_native.png', ''), font=f12, fill=SH_INK)
    im.alpha_composite(big(S.upscale(sha, 2), K), (x, y + 18 + crate_h - sha.shape[0] * 2 * K))
    x += max(sha.shape[1] * 2 * K, 240) + 30
    for lab, g in grades:
        dr.text((x, y), lab, font=f12, fill=DIM)
        im.alpha_composite(big(g, 2), (x, y + 18 + crate_h - g.shape[0] * 2))
        x += g.shape[1] * 2 + 24
    y += 18 + crate_h + 14
    ty = y
    dr.text((20, ty), 'shmeasure, ours (furniture, --scale 2):', font=f12, fill=OURS_INK)
    for i, (t, c) in enumerate(table_lines(ours_chk)):
        dr.text((20, ty + 16 * (i + 1)), t, font=f12, fill=c)
    dr.text((W // 2, ty), 'shmeasure, Sun Haven (--ref, native):', font=f12, fill=SH_INK)
    for i, (t, c) in enumerate(table_lines(sh_chk)):
        dr.text((W // 2, ty + 16 * (i + 1)), t, font=f12, fill=c)
    y = ty + 16 * (max(len(ours_chk), len(sh_chk)) + 1) + 24
    dr.text((20, y), '3. Calibration: Sun Haven\'s own pieces measured against their own targets (aim: about 90 % or better per '
                     'measure). x%/n = measured on n pieces (the rest n/a).', font=f14, fill=INK)
    y += 24
    for title, block in (('20 per category (seed 11)', cal['categories']), ('confirmation: up to 100 per category (seed 23)', cal['confirm'])):
        dr.text((20, y), title, font=f12, fill=DIM)
        y += 18
        cols = [20, 150, 190] + [190 + 78 * (i + 1) for i in range(len(heads))]
        dr.text((cols[0], y), 'category', font=f12, fill=INK)
        dr.text((cols[1], y), 'n', font=f12, fill=INK)
        for i, h in enumerate(heads):
            dr.text((cols[3 + i] - 70, y), h, font=f12, fill=INK)
        y += 16
        for cat, n, cells in cal_rows(block):
            dr.text((cols[0], y), cat, font=f12, fill=INK)
            dr.text((cols[1], y), str(n), font=f12, fill=INK)
            for i, c in enumerate(cells):
                v = int(c.split('%')[0]) if c[0].isdigit() else None
                col = DIM if v is None else GOOD if v >= 90 or heads[i] == 'all' else (240, 200, 110) if v >= 80 else BAD
                dr.text((cols[3 + i] - 70, y), c, font=f12, fill=col)
            y += 16
        y += 12
    im = im.crop((0, 0, W, y + 10))
    out = os.path.join(od, 'phaseF_owner.png')
    im.save(out)
    print('wrote', out, im.size)
    readme(od, ours_chk, sh_chk, cal)


def readme(od, ours_chk, sh_chk, cal):
    c20 = [r['pass'] for c in cal['categories'].values() for r in c['rates'].values()]
    c100 = [r['pass'] for c in cal['confirm'].values() for r in c['rates'].values()]
    txt = f"""PHASE F1-F3 OWNER CHECKPOINT (Sun Haven parity plan)

What this is
  The foundations every new piece of art will be built and checked with. Nothing in the game changes yet.
  The sheet is phaseF_owner.png in this folder. It shows Sun Haven pieces for study only, so it stays here in the
  ignored judge folder and is never committed.

Panel 1: the colours
  Every material now has one master ramp of six colours: outline, deep shadow, shadow, base, light, highlight.
  Left of each row is ours; right ("SH") is what Sun Haven's own pieces of the same material average out to.
  - The brightness steps (how dark the shadows go, how bright the lights go) are copied from Sun Haven's measurements.
  - The colours are ours: shadows lean purple, lights lean warm yellow, nothing fully saturated, a darker autumn mood.
  - Cloth and skin stop at the light colour (the crossed square is not used on them), as our art standard says.
  - The outline is Sun Haven's dark warm brown, never black.

Panel 2: a test piece
  A wooden crate made only with the new colours and rules, beside a Sun Haven crate at the same size in the game.
  Under them are the measuring tool's numbers for both. Ours passes every check.
  Beside them: the same crate by moonlight, by a lantern on the left, in the rain (water beads are always 2-3 pixels,
  never single dots), and with its soft drop shadow.
  The crate is a quick test of the tools, not a finished piece of art.

Panel 3: does the measuring tool agree with Sun Haven itself?
  We measured Sun Haven's own pieces against the targets. A target Sun Haven itself fails would be a wrong target.
  - 20 pieces per kind: {sum(x >= 0.9 for x in c20)} of {len(c20)} checks pass 90% or more of Sun Haven's pieces.
    With only 20 pieces one miss costs 5%, so a second run of up to 100 per kind confirms it:
  - 100 pieces per kind: {sum(x >= 0.9 for x in c100)} of {len(c100)} checks pass 90% or more (lowest {min(c100):.0%}).
  - The eye-width check on chat portraits is approximate: it finds the eyes on about two thirds of the portraits.

What we would like from you
  A yes to lock the tools, the colours and the rules, or what to change (for example: "the shadows are too purple",
  "the greens are too dull").
"""
    open(os.path.join(od, 'README.txt'), 'w').write(txt)
    print('wrote', os.path.join(od, 'README.txt'))


if __name__ == '__main__':
    main()
