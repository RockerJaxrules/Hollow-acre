"""U0 pack: the LEAN judge folder (5 MB or under) from the full renders.

  python3 u0_pack.py <full_dir> <today_dir> <judge_out>

- every desktop screen at 1:1 (1280x720) and every phone screen at its css size (390x844, taken from the DPR 2 render
  by every second pixel), as palette PNGs (the UI's own colours are few; the world behind is under a scrim);
- TODAY vs NEW for the HUD and the bag, desktop and phone (TODAY captured from the built game);
- the kit sheet (frames, buttons, slots, icons) at 2x;
- check.txt and brief.txt.
"""
import os, sys, shutil
from PIL import Image, ImageDraw

FULL, TODAY, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)


import numpy as np
PALETTE_LOG = []


def save(im, name, colors=256):
    """a palette PNG when the palette keeps every colour that matters; checked against the full-colour render (r2: the
    night shots' purple icons went grey-green): if any saturated pixel moves more than a step, the PNG stays full colour"""
    im = im.convert('RGB')
    q = im.quantize(colors, method=Image.FASTOCTREE, dither=Image.NONE)
    a = np.asarray(im).astype(np.int16)
    b = np.asarray(q.convert('RGB')).astype(np.int16)
    mx, mn = a.max(-1), a.min(-1)
    sat = (mx - mn) > 60
    err = np.abs(a - b).max(-1)
    worst = int(err[sat].max()) if sat.any() else 0
    if worst > 24:
        im.save(os.path.join(OUT, name), optimize=True)
        PALETTE_LOG.append(f'{name}: full colour (the palette moved a saturated pixel {worst})')
    else:
        q.save(os.path.join(OUT, name), optimize=True)
        PALETTE_LOG.append(f'{name}: palette, worst saturated pixel moved {worst}')


def phone(f):
    im = Image.open(os.path.join(FULL, f)).convert('RGB')
    return im.resize((im.width // 2, im.height // 2), Image.NEAREST) if im.width > 400 else im


def lab(im, text):
    d = ImageDraw.Draw(im)
    w = int(d.textlength(text)) + 10
    d.rectangle((0, 0, w, 15), fill=(14, 14, 18))
    d.text((5, 2), text, fill=(240, 230, 200))
    return im


def side(a, b, ta, tb, gap=12):
    s = Image.new('RGB', (a.width + b.width + gap, max(a.height, b.height) + 18), (12, 12, 14))
    s.paste(a, (0, 18)); s.paste(b, (a.width + gap, 18))
    d = ImageDraw.Draw(s)
    d.text((4, 3), ta, fill=(200, 196, 186)); d.text((a.width + gap + 4, 3), tb, fill=(240, 230, 200))
    return s


if __name__ == '__main__':
    for f in sorted(os.listdir(FULL)):
        if not f.endswith('.png'):
            continue
        if '_p_' in f:
            save(phone(f), f)
        else:
            save(Image.open(os.path.join(FULL, f)), f)
    T = lambda f: Image.open(os.path.join(TODAY, f)).convert('RGB')
    N = lambda f: Image.open(os.path.join(FULL, f)).convert('RGB')
    save(side(T('desktop_hud_day.png'), N('hud_d_day.png'), 'TODAY (the built game, desktop)', 'NEW (U0)'), 'today_vs_new_hud_desktop.png')
    save(side(T('desktop_bag.png'), N('bag_d_day.png'), 'TODAY', 'NEW (U0)'), 'today_vs_new_bag_desktop.png')
    save(side(T('phone_hud_day.png'), phone('hud_p_day.png'), 'TODAY (phone)', 'NEW'), 'today_vs_new_hud_phone.png')
    save(side(T('phone_bag.png'), phone('bag_p_day.png'), 'TODAY (phone)', 'NEW'), 'today_vs_new_bag_phone.png')
    # the kit, 2x
    kit = os.path.join(os.path.dirname(FULL), 'kit')
    parts = [f for f in sorted(os.listdir(kit)) if f.endswith('.png') and (f.startswith(('frame_', 'btn_', 'slot', 'i_', 'portrait', 'face')))]
    ims = [Image.open(os.path.join(kit, f)).convert('RGBA') for f in parts]
    rows, row, w = [], [], 0
    for im in ims:
        if w + im.width + 6 > 640 and row:
            rows.append(row); row, w = [], 0
        row.append(im); w += im.width + 6
    rows.append(row)
    H = sum(max(i.height for i in r) + 6 for r in rows)
    s = Image.new('RGBA', (640, H), (40, 46, 40, 255))
    y = 0
    for r in rows:
        x = 0
        for im in r:
            s.alpha_composite(im, (x, y)); x += im.width + 6
        y += max(i.height for i in r) + 6
    save(s.resize((1280, H * 2), Image.NEAREST), 'U0_kit_2x.png')
    # round 1 beside round 2, cropped to what the critic named
    OLD = os.environ.get('U0_OLD')
    if OLD:
        for (f, box, t) in [('craft_d_day.png', (30, 16, 1250, 704), 'the bench: the Chest card and its buttons from its have/need'),
                            ('map_d_day.png', (20, 10, 920, 710), 'the map: real 20 px labels, markers that match the legend'),
                            ('hud_p_day.png', None, 'the phone HUD slimmed: two rows, the Keeper folded, the meters labelled'),
                            ('settings_p_day.png', None, 'settings on the phone: a scrolling list with its cue (all of it in _full)')]:
            a = Image.open(os.path.join(OLD, f)).convert('RGB')
            b = Image.open(os.path.join(FULL, f)).convert('RGB')
            if '_p_' in f:
                a, b = a.resize((390, 844), Image.NEAREST), b.resize((390, 844), Image.NEAREST)
            elif box:
                a, b = a.crop(box), b.crop(box)
            save(side(a, b, 'OLD (U0 r1)', 'NEW (r2): ' + t), 'old_vs_new_' + f)
    for f in ('check.txt',):
        shutil.copy(os.path.join(FULL, f), os.path.join(OUT, f))
    open(os.path.join(OUT, 'palette.txt'), 'w').write('\n'.join(PALETTE_LOG) + '\n')
    tot = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
    print(len(os.listdir(OUT)), 'files', round(tot / 1024 / 1024, 2), 'MB')
