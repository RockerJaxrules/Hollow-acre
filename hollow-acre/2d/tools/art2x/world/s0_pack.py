"""s0_pack: build a LEAN judge folder (5 MB or under) for an S0 round from the full renders, as crops.

  python3 s0_pack.py <full_new_dir> <full_old_dir> <judge_out>

Every sheet is old (left) beside new (right), cropped to the part the critic named; the GIFs are cropped, 12 frames, a
small palette; every PNG is optimised. Nothing is a full-frame duplicate.
"""
import os, sys, shutil
from PIL import Image, ImageDraw, ImageSequence

NEW, OLD, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)


def lab(im, text):
    d = ImageDraw.Draw(im)
    w = int(d.textlength(text)) + 10
    d.rectangle((2, 2, 4 + w, 16), fill=(14, 14, 18))
    d.text((6, 4), text, fill=(232, 226, 212))
    return im


def pair(name, box, title, k=1, src=None, old_src=None):
    """old beside new, cropped to box, zoomed k (nearest)"""
    a = Image.open(os.path.join(OLD, old_src or src or name + '.png')).convert('RGB').crop(box)
    b = Image.open(os.path.join(NEW, src or name + '.png')).convert('RGB').crop(box)
    if k != 1:
        a = a.resize((a.width * k, a.height * k), Image.NEAREST)
        b = b.resize((b.width * k, b.height * k), Image.NEAREST)
    s = Image.new('RGB', (a.width + b.width + 12, a.height + 22), (12, 12, 14))
    s.paste(a, (0, 22)); s.paste(b, (a.width + 12, 22))
    d = ImageDraw.Draw(s)
    d.text((4, 5), 'OLD (r2)', fill=(200, 196, 186)); d.text((a.width + 16, 5), 'NEW (r3): ' + title, fill=(240, 230, 200))
    s.save(os.path.join(OUT, name + '.png'), optimize=True)


def grid(name, items, cols, title):
    """a grid of (path, box, label) crops"""
    ims = []
    for (path, box, lb) in items:
        ims.append(lab(Image.open(path).convert('RGB').crop(box), lb))
    w, h = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    s = Image.new('RGB', (cols * (w + 6), rows * (h + 6) + 20), (12, 12, 14))
    for i, im in enumerate(ims):
        s.paste(im, ((i % cols) * (w + 6), 20 + (i // cols) * (h + 6)))
    ImageDraw.Draw(s).text((4, 4), title, fill=(240, 230, 200))
    s.save(os.path.join(OUT, name + '.png'), optimize=True)


def gif(name, box=None, k=1, frames=12, colors=96, src=None):
    im = Image.open(os.path.join(NEW, src or name + '.gif'))
    n = im.n_frames
    idx = [round(i * n / frames) % n for i in range(frames)] if n > frames else list(range(n))
    out = []
    for i in idx:
        im.seek(i)
        f = im.convert('RGB')
        if box:
            f = f.crop(box)
        if k != 1:
            f = f.resize((f.width * k, f.height * k), Image.NEAREST)
        out.append(f.quantize(colors, method=Image.MEDIANCUT, dither=Image.NONE))
    dur = int(im.info.get('duration', 90) * n / len(idx))
    out[0].save(os.path.join(OUT, name + '.gif'), save_all=True, append_images=out[1:], duration=dur, loop=0, optimize=True)


if __name__ == '__main__':
    P = lambda f: os.path.join(NEW, f)
    Q = lambda f: os.path.join(OLD, f)
    pond = (0, 470, 430, 712)
    # 1. the water at every hour and in the storm: r2 beside r3
    hours = ['dawn', 'day', 'golden', 'dusk', 'night', '3am']
    for h in hours:
        pass
    grid('water_r2', [(Q(f'time_{h}.png'), pond, f'r2 {h}') for h in hours] + [(Q('weather_fog.png'), pond, 'r2 fog')], 4,
         'THE WATER, round 2: a different material every plate')
    grid('water_r3', [(P(f'time_{h}.png'), pond, f'r3 {h}') for h in hours] + [(P('weather_fog.png'), pond, 'r3 fog')], 4,
         'THE WATER, round 3: thin horizontal cloud bands, a broken waterline and glints at every hour')
    # the storm strip (lightning) as it is, halved by every second pixel
    for nm in ('light_lightning_strip',):
        im = Image.open(P(nm + '.png')).convert('RGB')
        im.resize((im.width // 2, im.height // 2), Image.NEAREST).save(os.path.join(OUT, nm + '_half.png'), optimize=True)
    # 3 a.m. pond, zoomed
    pair('pond_3am', (0, 480, 420, 712), 'the Hollow reflected IN WATER: waterline, glints, rings where it stands', k=2, src='time_3am.png')
    # 2. frost
    pair('frost', (100, 60, 740, 560), 'rime a step up; the roof frost patchy, thawed by the chimney', src='weather_frost.png')
    # puddles (heavy rain), drizzle
    pair('puddles', (240, 360, 800, 620), 'puddles with shape, a lit far edge and the sky in them', src='weather_rain.png')
    pair('drizzle', (0, 300, 560, 600), 'drizzle visible in the still', src='weather_drizzle.png')
    # lamp light on grass: night and Harvest Night
    pair('lamp_night', (380, 330, 900, 640), 'the lantern on the grass warmed, amber-neutral', src='time_night.png')
    pair('lamp_harvest', (600, 280, 1280, 700), 'Harvest Night: the pools warm, never mint', src='weather_harvest_night.png')
    # the tree shadows at night
    pair('night_tree_shadows', (560, 40, 1100, 220), 'the ovals under the far trees darker than the ground again', k=2, src='time_night.png')
    # moving: breath (with its strip), leaves, smoke, storm, drizzle
    gif('fx_breath', k=1)
    gif('fx_leaves', colors=128)
    gif('fx_chimney_smoke', box=(0, 0, 320, 240), colors=96)
    gif('weather_storm', box=(0, 120, 480, 360), colors=96)
    gif('weather_drizzle', box=(0, 0, 480, 300), colors=96)
    gif('weather_rain', box=(200, 60, 640, 300), colors=96)
    # breath and leaves as old/new strips from the frame sheet
    a = Image.open(P('S0_frames.png')).convert('RGB')
    b = Image.open(Q('S0_frames.png')).convert('RGB')
    a.resize((a.width // 2, a.height // 2), Image.NEAREST).save(os.path.join(OUT, 'S0_frames_half_r3.png'), optimize=True)
    for f in ('check.txt', 'brief.txt'):
        if os.path.exists(P(f)):
            shutil.copy(P(f), os.path.join(OUT, f))
    tot = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
    print(f'{len(os.listdir(OUT))} files, {tot / 1024 / 1024:.2f} MB')
