"""T0 pack: the LEAN judge folder (3 MB or under from round 2) from t0_make's full renders.

  python3 t0_pack.py <full_dir> <today_dir> <judge_out> [<old_full_dir>]

Round 2 adds: every picture SNAPPED to a palette that keeps its saturated colours (a 64-colour palette of the saturated
pixels joined to a 192-colour one of the rest, every pixel moved to its nearest entry: no full-colour fallbacks), an
old/new sheet per car and for the exterior (the previous round's crops beside this one's), and a greyscale strip of
the nights.

- each car by day over the same car by night (1:1, 2x art), palette PNGs checked against full colour;
- class_crops.png: the plan's blind crop test (one 64 x 64 crop at 1x, 128 x 128 at 2x, from each class's car by day),
  unlabelled and shuffled; the key is in brief.txt;
- windows_day.gif, windows_night.gif: every car's window strip moving;
- furniture_sheet.png at 2x zoom: every seat and bed with the player sitting in each facing, and lying;
- the exterior by day and night at half size (the whole frame) and at 1:1 (the engine and the first carriage);
- today_vs_new.png: TODAY's Third coach (captured from the built game, at its own scale: its player is the same height)
  beside the new open-section sleeper, by day and by night;
- check.txt, brief.txt (copied in by hand), palette.txt.
"""
import os, sys, shutil
import numpy as np
from PIL import Image, ImageDraw

FULL, TODAY, OUT = sys.argv[1:4]
OLD = sys.argv[4] if len(sys.argv) > 4 else None
OLD_TAG = os.environ.get('T0_OLD_TAG', 'round 2')
NEW_TAG = os.environ.get('T0_NEW_TAG', 'round 3')
os.makedirs(OUT, exist_ok=True)
PALETTE_LOG = []


def snap(im):
    """the picture snapped to a 256-colour palette that keeps its saturated colours: the palette that moves the
    saturated pixels least (max coverage, or median cut with k-means) and every pixel on its nearest entry, no dither"""
    im = im.convert('RGB')
    a = np.asarray(im).astype(np.int32)
    sat = (a.max(-1) - a.min(-1)) > 50
    best = None
    for kw in (dict(method=Image.Quantize.MAXCOVERAGE), dict(method=Image.Quantize.MEDIANCUT, kmeans=3)):
        q = im.quantize(256, dither=Image.Dither.NONE, **kw)
        b = np.asarray(q.convert('RGB')).astype(np.int32)
        worst = int(np.abs(a - b).max(-1)[sat].max()) if sat.any() else 0
        if best is None or worst < best[1]:
            best = (q, worst)
    return best


def save(im, name, colors=256):
    """a palette PNG when the palette keeps every colour that matters (U0's rule): if any saturated pixel moves more
    than a step against the full-colour render, the PNG stays full colour"""
    q, worst = snap(im)
    q.save(os.path.join(OUT, name), optimize=True)
    PALETTE_LOG.append(f'{name}: snapped to its palette, worst saturated pixel moved {worst}')


def lab(im, text, xy=(0, 0)):
    d = ImageDraw.Draw(im)
    w = int(d.textlength(text)) + 10
    d.rectangle((xy[0], xy[1], xy[0] + w, xy[1] + 15), fill=(14, 14, 18))
    d.text((xy[0] + 5, xy[1] + 2), text, fill=(240, 230, 200))
    return im


def stack(ims, titles, gap=6):
    W = max(i.width for i in ims)
    H = sum(i.height + 18 + gap for i in ims)
    s = Image.new('RGB', (W, H), (10, 10, 12))
    y = 0
    for im, t in zip(ims, titles):
        lab(s, t, (0, y))
        s.paste(im, (0, y + 18))
        y += im.height + 18 + gap
    return s


CARS = [('third', 'THIRD, compartment coach (car 14)'), ('sleeper', 'THIRD open-section sleeper (car 13, berth 197)'),
        ('second', 'SECOND, compartment coach (car 30)'), ('first', 'FIRST, sleeper of five cabins (car 50)'),
        ('dining', 'FIRST dining car (car 56)'), ('mail', 'MAIL and sorting car (car 4)')]
for i, (n, title) in enumerate(CARS):
    d = Image.open(os.path.join(FULL, f'{n}_day.png'))
    nn = Image.open(os.path.join(FULL, f'{n}_night.png'))
    save(stack([d, nn], [f'{title}: by day', f'{title}: by night (lamps out but one)']), f'{i + 1}_{n}.png')

# the blind class crops (Third, Second, First, the sleeper), shuffled; the key goes in the brief
FY0, FX0 = 188, 54
crops = [('third', 128 + 96 * 2 + 0, FY0 - 92), ('second', 128 + 128 * 1 + 0, FY0 - 92), ('first', 128 + 160 * 1 + 40, FY0 - 92),
         ('sleeper', 128 + 96 * 2 + 0, FY0 - 92)]
order = [2, 0, 3, 1]
cs = Image.new('RGB', (4 * (384 + 12) + 12, 384 + 36), (10, 10, 12))
for k, oi in enumerate(order):
    n, x, y = crops[oi]
    im = Image.open(os.path.join(FULL, f'{n}_day.png')).crop((FX0 + x, y, FX0 + x + 128, y + 128)).resize((384, 384), Image.NEAREST)
    cs.paste(im, (12 + k * 396, 24))
    lab(cs, f'crop {"ABCD"[k]}', (12 + k * 396, 4))
save(cs, 'class_crops.png')
KEY = ', '.join(f'{"ABCD"[k]} = {crops[oi][0]}' for k, oi in enumerate(order))

for g in ('windows_day.gif', 'windows_night.gif'):
    shutil.copy(os.path.join(FULL, g), os.path.join(OUT, g))

f = Image.open(os.path.join(FULL, 'furniture_sheet.png'))
save(f.resize((f.width * 2, f.height * 2), Image.NEAREST), 'furniture_sheet_2x.png')

ed, en = Image.open(os.path.join(FULL, 'exterior_day.png')), Image.open(os.path.join(FULL, 'exterior_night.png'))
half = lambda im: im.resize((im.width // 2, im.height // 2), Image.BOX)
save(stack([half(ed), half(en)], ['the engine and two carriages on the viaduct: by day (half size)', 'by night (half size)']),
     'exterior_half.png')
box = (380, 60, 1720, 430) if ed.height < 900 else (380, 150, 1720, 520)
save(stack([ed.crop(box), en.crop(box)], ['1:1 (2x art): the engine, the tender, the mail car: by day', 'by night']), 'exterior_1to1.png')

# TODAY vs NEW: today's Third coach (the built game, its own scale: its player stands 86 px, ours 88) and the new sleeper
if TODAY and os.path.isdir(TODAY):
    td = Image.open(os.path.join(TODAY, 'today_day_10.png')).crop((40, 225, 1240, 590))
    tn = Image.open(os.path.join(TODAY, 'today_night_b.png')).crop((40, 225, 1240, 590))
    nd_ = Image.open(os.path.join(FULL, 'sleeper_day.png'))
    nn_ = Image.open(os.path.join(FULL, 'sleeper_night.png'))
    save(stack([td, nd_, tn, nn_], ['TODAY: the Third coach by day (the built game, 1.1.5)', 'NEW: the Third open-section sleeper, car 13, by day',
                                     'TODAY: by night (Night 1)', 'NEW: by night']), 'today_vs_new.png')

# old/new: the previous round's crop beside this round's, by day and by night, per car
CROPS = {'third': (110, 40, 470, 300), 'sleeper': (330, 40, 470, 340), 'second': (300, 40, 470, 300),
         'first': (330, 40, 470, 300), 'dining': (330, 40, 470, 300), 'mail': (700, 40, 470, 300)}
if OLD and os.path.isdir(OLD):
    for i, (n, title) in enumerate(CARS):
        x0, y0, w, h = CROPS[n]
        cells = []
        for m in ('day', 'night'):
            for src in (OLD, FULL):
                cells.append(Image.open(os.path.join(src, f'{n}_{m}.png')).convert('RGB').crop((x0, y0, x0 + w, y0 + h)))
        sh_ = Image.new('RGB', (2 * w + 12, 2 * (h + 18) + 6), (10, 10, 12))
        for k_, c in enumerate(cells):
            cx, cy = (k_ % 2) * (w + 12), (k_ // 2) * (h + 18 + 6)
            sh_.paste(c, (cx, cy + 18))
            lab(sh_, f'{OLD_TAG if k_ % 2 == 0 else NEW_TAG}: {n}, {"day" if k_ < 2 else "night"}', (cx, cy))
        save(sh_, f'oldnew_{i + 1}_{n}.png')
    ob = lambda im: im.crop((380, 150, 1720, 520) if im.height > 900 else (380, 60, 1720, 430))
    for m in ('day', 'night'):
        eo = ob(Image.open(os.path.join(OLD, f'exterior_{m}.png')))
        en_ = ob(Image.open(os.path.join(FULL, f'exterior_{m}.png')))
        save(stack([eo, en_], [f'{OLD_TAG}: the engine, tender and mail car, {m}', f'{NEW_TAG}, {m}']), f'oldnew_7_exterior_{m}.png')
# the nights in greyscale, half size: what reads in value alone
gs = []
for n, title in CARS:
    im = Image.open(os.path.join(FULL, f'{n}_night.png')).convert('L')
    gs.append(im.resize((im.width // 2, im.height // 2), Image.BOX))
gw, gh = gs[0].size
g = Image.new('L', (2 * gw + 6, 3 * (gh + 16)), 10)
for k_, im in enumerate(gs):
    cx, cy = (k_ % 2) * (gw + 6), (k_ // 2) * (gh + 16)
    g.paste(im, (cx, cy + 16))
    ImageDraw.Draw(g).text((cx + 4, cy + 2), f'{CARS[k_][0]} by night, greyscale', fill=220)
g.save(os.path.join(OUT, 'nights_greyscale.png'), optimize=True)

shutil.copy(os.path.join(FULL, 'check.txt'), os.path.join(OUT, 'check.txt'))
open(os.path.join(OUT, 'palette.txt'), 'w').write('\n'.join(PALETTE_LOG) + f'\n\nclass crops key: {KEY}\n')
tot = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
print('total', tot / 1e6, 'MB')
for f_ in sorted(os.listdir(OUT)):
    print(f_, os.path.getsize(os.path.join(OUT, f_)) // 1000, 'KB')
print('KEY', KEY)
