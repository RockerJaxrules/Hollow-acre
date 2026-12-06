"""sheets_w0: the W0 judge sheets (judge/world_w0_r1/ by default).

    python3 sheets_w0.py <out dir>

Writes the full vignettes (NEW day, dusk, night, rain; TODAY day and night), the 1:1 screen side by side, the four lights
of one screen, a night sheet lifted for inspection, 3x detail crops, every new sprite beside today's, and short GIFs of the
falling leaves, the fireflies and the rain. Never downscaled: every sheet is at 1x, 2x or 3x of the art pixels.
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw
import w0

SCREEN = (180, 380, 1460, 1100)          # one desktop screen at 2x (1280 x 720 art px), on the shack, the oak and the lane
SCREEN_N = (640, 420, 1920, 1140)        # at night the screen follows the player to the plot with his lantern


def label(im, text, xy=(6, 4)):
    d = ImageDraw.Draw(im)
    x, y = xy
    w = 7 * len(text) + 8
    d.rectangle((x - 3, y - 2, x + w, y + 12), fill=(16, 14, 18))
    d.text((x, y), text, fill=(232, 222, 200))
    return im


def zoom(im, k):
    return im.resize((im.width * k, im.height * k), Image.NEAREST)


def side(ims, gap=20, bg=(12, 12, 14)):
    W = sum(i.width for i in ims) + gap * (len(ims) - 1)
    H = max(i.height for i in ims)
    s = Image.new('RGB', (W, H), bg)
    x = 0
    for i in ims:
        s.paste(i.convert('RGB'), (x, 0))
        x += i.width + gap
    return s


def stack(ims, gap=20, bg=(12, 12, 14)):
    W = max(i.width for i in ims)
    H = sum(i.height for i in ims) + gap * (len(ims) - 1)
    s = Image.new('RGB', (W, H), bg)
    y = 0
    for i in ims:
        s.paste(i.convert('RGB'), (0, y))
        y += i.height + gap
    return s


def sprite_sheet(out):
    """every new sprite beside today's at 2x (art px doubled), on a plain ground, the player for scale"""
    import nature2x as N, house2x as Hs, crops2x as C, props2x as Pp, today2x as T
    rows = []
    pl = Image.open(os.path.join(w0.STYLE2, 'm_tee_swept_idle_S.png')).convert('RGBA')
    pl_t = Image.open(os.path.join(w0.REPO2D, 'spr', 'lpc', 'farmer.png')).convert('RGBA').crop((0, 640, 48, 704)).resize((96, 128), Image.NEAREST)
    pairs = [('cabin_s0', Hs.shack()[0].image()), ('oak_russet', N.oak('russet', 0)[0].image()),
             ('bush_red', N.bush()[0].image()), ('rock_1', N.rock()[0].image()), ('ore_copper', N.ore()[0].image()),
             ('fence_h', Pp.fence_h(1)[0].image()), ('pine_0', N.pine(41)[0].image()), ('oak_green', N.oak('olive', 7)[0].image())]
    for name, new in pairs:
        old = T.spr(name)[0]
        H = max(new.height, old.height, 128)
        cell = lambda im, p: (lambda c: (c.alpha_composite(im, (0, H - im.height)), c.alpha_composite(p, (im.width + 8, H - 128)), c)[2])(
            Image.new('RGBA', (im.width + 112, H), (84, 100, 50, 255)))
        rows.append(label(side([cell(old, pl_t), cell(new, pl)], gap=24), f'{name}: TODAY (1x art doubled) | NEW 2x'))
    cr = []
    for kind in ('turnip', 'pumpkin'):
        for s in range(4):
            new = (C.turnip(s) if kind == 'turnip' else C.pumpkin(s)).image()
            old = T.spr(f'{kind}_{s}')[0]
            c = Image.new('RGBA', (140, 128), (78, 52, 34, 255))
            c.alpha_composite(old, (0, 0))
            c.alpha_composite(new, (72, 0))
            cr.append(c)
    rows.append(label(side(cr, gap=8), 'crops: each pair TODAY | NEW, turnip 0-3 then pumpkin 0-3'))
    s = stack(rows)
    zoom(s, 2).save(os.path.join(out, 'sprites_today_vs_new_2x.png'))


def details(res, out):
    day = res['day']
    crops = [('the shack', (520, 380, 930, 740)), ('the oak', (140, 520, 470, 800)), ('the plot and fence', (1190, 520, 1560, 860)),
             ('the pond bank', (180, 1020, 560, 1260)), ('rocks and ore', (1880, 1100, 2120, 1290)),
             ('the woods edge', (60, 120, 520, 330))]
    ims = [label(zoom(day.crop(b), 3), f'{n} (3x)') for n, b in crops]
    stack([side(ims[:2]), side(ims[2:4]), side(ims[4:])]).save(os.path.join(out, 'details_day_3x.png'))


def gifs(sc_day, g, out):
    import fx2x as F
    base = w0.unlit(sc_day, g.img)
    for mode, box, frames in [('day', (80, 520, 880, 970), 12), ('dusk', (180, 950, 980, 1400), 12), ('rain', (420, 560, 1220, 1010), 10)]:
        amb = np.array(w0.AMBS[mode], np.float32) / 255
        fr = []
        for k in range(frames):
            t = k / frames
            im = base.copy()
            if mode == 'day':
                F.falling_leaves(im, w0.leaf_trees(), n=40, t=t * 2)
            if mode == 'rain':
                F.rain(im, g.L == 4, t=t)
            c = np.asarray(im.crop(box).convert('RGB')).astype(np.float32) / 255 * amb
            c = Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
            if mode == 'dusk':
                full = Image.new('RGBA', base.size, (0, 0, 0, 0))
                F.fireflies(full, w0.POND_FIREFLIES, n=38, t=t * 3)
                c.alpha_composite(full.crop(box))
            fr.append(c.convert('RGB').quantize(255, method=Image.MEDIANCUT))
        fr[0].save(os.path.join(out, f'fx_{mode}.gif'), save_all=True, append_images=fr[1:], duration=100, loop=0)


def main(out):
    os.makedirs(out, exist_ok=True)
    g, day, night, res = w0.main(out)
    side([label(res['today_day'].crop(SCREEN), 'TODAY (the game now): one desktop screen, 1:1'),
          label(res['day'].crop(SCREEN), 'NEW 2x: the same screen, 1:1')]).save(os.path.join(out, 'screen_today_vs_new_day.png'))
    side([label(res['today_night'].crop(SCREEN_N), 'TODAY at night'), label(res['night'].crop(SCREEN_N), 'NEW at night (the same night rules)')]
         ).save(os.path.join(out, 'screen_today_vs_new_night.png'))
    side([label(res['dusk_flat'].crop(SCREEN), "DUSK as the engine draws it now (one flat amber multiply)"),
          label(res['dusk'].crop(SCREEN), 'DUSK, the split grade proposed (warm lit planes, violet shadows)')]).save(os.path.join(out, 'dusk_flat_vs_split.png'))
    tl = [label(res[m].crop(SCREEN_N if m == 'night' else SCREEN), f'NEW {m.upper()}' + (' (by the plot)' if m == 'night' else '')) for m in ('day', 'dusk', 'night', 'rain')]
    stack([side(tl[:2]), side(tl[2:])]).save(os.path.join(out, 'screen_four_lights.png'))
    a = np.asarray(res['night'].convert('RGB')).astype(np.float32) / 255
    lift = Image.fromarray((np.clip(a ** .45 * 1.1, 0, 1) * 255).astype(np.uint8))
    label(lift, 'NIGHT lifted (gamma .45) for inspection only: the game shows NEW_night.png').save(os.path.join(out, 'NEW_night_lifted.png'))
    details(res, out)
    sprite_sheet(out)
    tag = os.path.basename(os.path.normpath(out)).split('_r')[-1]
    rn = int(tag[:1] or 2)
    prev = f'world_w0_r{rn}' if len(tag) > 1 else f'world_w0_r{rn - 1}'
    pn, cn = (f'r{rn}', f'r{tag}') if len(tag) > 1 else (f'r{rn - 1}', f'r{rn}')
    p1 = os.path.join(out, '..', prev, 'NEW_day.png')
    if os.path.exists(p1):
        a1 = Image.open(p1)
        boxes = [('grass and lane', (700, 860, 1180, 1140)), ('grass right of the plot', (1720, 560, 2200, 860)),
                 ('the shack', (520, 380, 930, 740)), ('the woods edge', (60, 60, 700, 330)), ('the right woods', (2160, 420, 2560, 760)),
                 ('plot, fence, bush', (1100, 480, 1600, 860)), ('rocks and ore', (1880, 1100, 2120, 1290)), ('the pond', (180, 1040, 760, 1300))]
        rows = [side([label(zoom(a1.crop(b), 2), f'{pn}: {n} (2x)'), label(zoom(res['day'].crop(b), 2), f'{cn}: {n} (2x)')]) for n, b in boxes]
        stack(rows).save(os.path.join(out, f'{pn}_vs_{cn}_2x.png'))
        # the woods, before and after (owner, Dec 6: every tree its own, knotholes rare)
        stack([label(a1.crop((0, 0, 2560, 400)), f'{pn}: the woods along the top, 1:1'), label(res['day'].crop((0, 0, 2560, 400)), f'{cn}: the same, 1:1'),
               side([label(a1.crop((2100, 280, 2560, 1536)), f'{pn}: the right woods'), label(res['day'].crop((2100, 280, 2560, 1536)), f'{cn}: the right woods')])
               ]).save(os.path.join(out, f'woods_{pn}_vs_{cn}.png'))
        n1 = os.path.join(out, '..', prev, 'NEW_night_lifted.png')
        if os.path.exists(n1):
            nb = [('moonlit grass right of the plot', (1720, 560, 2240, 900)), ('moonlit grass under the crossroads', (1000, 960, 1520, 1300)),
                  ('the pond at night', (160, 1020, 980, 1460))]
            n2 = Image.open(os.path.join(out, 'NEW_night_lifted.png'))
            rows = [side([label(Image.open(n1).crop(b), f'{pn} {n} (lifted)'), label(n2.crop(b), f'{cn} {n} (lifted)')]) for n, b in nb]
            stack(rows).save(os.path.join(out, f'{pn}_vs_{cn}_night_lifted.png'))
            side([label(Image.open(os.path.join(out, '..', prev, 'NEW_night.png')).crop(SCREEN_N), f'{pn} NIGHT'),
                  label(res['night'].crop(SCREEN_N), f'{cn} NIGHT')]).save(os.path.join(out, f'{pn}_vs_{cn}_night.png'))
    gifs(day, g, out)
    return g, day, night, res


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(w0.HERE, '..', 'judge', 'world_w0_r3b'))
