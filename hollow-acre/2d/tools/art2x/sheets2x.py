"""Side-by-side sheets for the owner and the judge: the OLD player (48x64 frames) next to the NEW 2x sample (96x128),
at the same on-screen size (old pixels doubled), at 1x and 3x, by day and by night (moonlight, and by a lamp).

  python3 sheets2x.py [round]     -> sample/compare_*.png and judge/r<round>/
"""
import os, sys, shutil
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
TWO_D = os.path.normpath(os.path.join(HERE, '..', '..'))
PL = os.path.join(TWO_D, 'spr', 'lpc', 'pl')
SAMPLE = os.path.join(HERE, 'sample')

def old_sheet(layers):
    im = None
    for l in layers:
        L = Image.open(os.path.join(PL, l + '.png')).convert('RGBA')
        if im is None: im = Image.new('RGBA', L.size)
        im.alpha_composite(L)
    return im

OLD = {   # the nearest look the game has today, built from its own layers
    'plaid': lambda: Image.open(os.path.join(TWO_D, 'spr', 'lpc', 'farmer.png')).convert('RGBA'),
    'crop': lambda: old_sheet(['pl_base', 'pl_shoes_sneakers', 'pl_bottom_shorts', 'pl_top_tank', 'pl_hair_lowtail']),
    'hawk': lambda: old_sheet(['pl_base', 'pl_shoes_shoes', 'pl_bottom_trousers', 'pl_top_tee', 'pl_hair_fauxhawk']),
}
NEW = {'plaid': 'f_plaid', 'crop': 'f_crop', 'hawk': 'm_hawk'}
# old sheet rows: walk N0 W1 S2 E3, idle N8 W9 S10 E11; the new sheet columns: idle S W N E, walk W 0-3
OLD_CELLS = [(10, 0), (9, 0), (8, 0), (11, 0), (1, 1), (1, 3), (1, 5), (1, 7)]

def old_frames(key):
    sh = OLD[key](); out = []
    for r, c in OLD_CELLS:
        f = sh.crop((c * 48, r * 64, c * 48 + 48, r * 64 + 64)).resize((96, 128), Image.NEAREST); out.append(f)
    return out

def new_frames(key):
    sh = Image.open(os.path.join(SAMPLE, NEW[key] + '_sheet.png')).convert('RGBA')
    return [sh.crop((i * 96, 0, i * 96 + 96, 128)) for i in range(8)]

def new_frames_named(n):
    sh = Image.open(os.path.join(SAMPLE, n + '_sheet.png')).convert('RGBA')
    return [sh.crop((i * 96, 0, i * 96 + 96, 128)) for i in range(8)]

GROUND = (78, 74, 52, 255)   # autumn field dirt-grass

def strip(frames, bg=GROUND):
    im = Image.new('RGBA', (96 * len(frames), 128), bg)
    for i, f in enumerate(frames):
        # a soft drop shadow at the feet, as the game draws it
        d = ImageDraw.Draw(im); d.ellipse([i * 96 + 34, 116, i * 96 + 62, 124], fill=(40, 30, 30, 255))
        im.alpha_composite(f, (i * 96, 0))
    return im

def night(im, lamp=None):
    """the game's night (night362.js): what no light reaches is moonlit only, colour mostly gone and shifted blue,
    low contrast; what a lamp reaches keeps its colour, warmed"""
    px = im.load(); w, h = im.size; out = Image.new('RGBA', im.size); po = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            l = 0.3 * r + 0.59 * g + 0.11 * b
            mr, mg, mb = (l * 0.75 + r * 0.25) * 0.34 + 6, (l * 0.75 + g * 0.25) * 0.40 + 8, (l * 0.75 + b * 0.25) * 0.56 + 14
            if lamp:
                lx, ly, rad = lamp; lx = (x // 96) * 96 + lx; dd = ((x - lx) ** 2 + (y - ly) ** 2) ** 0.5; k = max(0.0, 1 - dd / rad) ** 1.4
                lr, lg, lb = r * 1.02, g * 0.86, b * 0.64
                mr, mg, mb = mr + (lr - mr) * k, mg + (lg - mg) * k, mb + (lb - mb) * k
            po[x, y] = (int(min(255, mr)), int(min(255, mg)), int(min(255, mb)), a)
    return out

def label(im, text, h=14):
    out = Image.new('RGBA', (im.width, im.height + h), (24, 22, 26, 255)); out.alpha_composite(im, (0, h))
    ImageDraw.Draw(out).text((4, 2), text, fill=(220, 214, 200, 255)); return out

def stack(ims, gap=4, bg=(24, 22, 26, 255)):
    w = max(i.width for i in ims); h = sum(i.height for i in ims) + gap * (len(ims) - 1)
    out = Image.new('RGBA', (w, h), bg); y = 0
    for i in ims: out.alpha_composite(i, (0, y)); y += i.height + gap
    return out

def up(im, k): return im.resize((im.width * k, im.height * k), Image.NEAREST)

def main(rnd='1'):
    keys = ['plaid', 'crop', 'hawk']
    old_rows = {k: strip(old_frames(k)) for k in keys}; new_rows = {k: strip(new_frames(k)) for k in keys}
    cols = 'idle S, W, N, E | walk W x4'
    # owner sheets: old above new for each look
    day = stack([stack([label(old_rows[k], f'OLD  {k}   ({cols})'), label(new_rows[k], f'NEW  {k}')]) for k in keys], gap=10)
    day.save(os.path.join(SAMPLE, 'compare_day_1x.png')); up(day, 3).save(os.path.join(SAMPLE, 'compare_day_3x.png'))
    nights = []
    for k in keys:
        for name, rows in (('OLD', old_rows), ('NEW', new_rows)):
            moon = night(rows[k]); lamp = night(rows[k], lamp=(-6, 62, 120))
            nights.append(label(moon, f'{name}  {k}  moonlight')); nights.append(label(lamp, f'{name}  {k}  lamp at left'))
    nt = stack(nights, gap=6); nt.save(os.path.join(SAMPLE, 'compare_night_1x.png')); up(nt, 3).save(os.path.join(SAMPLE, 'compare_night_3x.png'))
    # the base bodies, new only (there is no female body today)
    bases = stack([label(strip(new_frames_named(n)), f'NEW base body {n}   ({cols})') for n in ('f_base', 'm_base')])
    bases.save(os.path.join(SAMPLE, 'bases_1x.png')); up(bases, 3).save(os.path.join(SAMPLE, 'bases_3x.png'))
    # judge folder: a = old, b = new, no labels that say which is which
    J = os.path.join(HERE, 'judge', 'r' + rnd); os.makedirs(J, exist_ok=True)
    for tag, rows in (('a', old_rows), ('b', new_rows)):
        sheet = stack([rows[k] for k in keys], gap=8)
        sheet.save(os.path.join(J, f'{tag}_day_1x.png')); up(sheet, 3).save(os.path.join(J, f'{tag}_day_3x.png'))
        n = stack([stack([night(rows[k]), night(rows[k], lamp=(-6, 62, 120))], gap=4) for k in keys], gap=8)
        n.save(os.path.join(J, f'{tag}_night_1x.png')); up(n, 3).save(os.path.join(J, f'{tag}_night_3x.png'))
    up(bases, 3).save(os.path.join(J, 'b_bases_3x.png')); bases.save(os.path.join(J, 'b_bases_1x.png'))
    print('ok', J)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '1')
