#!/usr/bin/env python3
"""him_clothes_judge.py: the critics' folder for the male player's clothes in motion (him_clothes_m.py), each piece twice: as he wears it and as the
game's present sheets draw it, called A and B by lot. The key goes to a file outside the folder. The folder is never committed.

    python3 -I him_clothes_judge.py <judge folder> <key file> <seed> <2d folder with the present sheets> [pieces,]
"""
import os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import him as H
import him_clothes_m as M

J = 'worktrousers'
SETS = [('cardigan', ('cardigan', 'shirt', J), {}), ('openshirt', ('openshirt', J), {}), ('vest', ('vest', 'shirt', J), {}), ('longcoat', ('longcoat', J), {}),
        ('raincoat', ('raincoat', J), {}), ('peacoat', ('peacoat', J), {}), ('puffer', ('puffer', J), {}), ('trench', ('trench', J), {}), ('apron', ('apron', J), {}),
        ('turtleneck', ('turtleneck', J), {}), ('hoodie', ('hoodie', J), {}),
        ('polo', ('polo', J), {}), ('raglan', ('raglan', J), {}), ('western', ('western', J), {}), ('uniform', ('uniform', J), {})]
COLS = [('idle', 0), ('walk', 1), ('walk', 3), ('walk', 5), ('walk', 7), ('run', 1), ('run', 3), ('run', 5), ('hoe', 2), ('hoe', 5), ('act', 3)]
BOX = (2, 2, 46, 64)
TODAY = {'shoes': 'pl_shoes_shoes', 'bottom': 'pl_bottom_trousers', 'top': 'pl_top_tee'}


def new(look, clip, f, k):
    return C.render(M.layered(clip, f, k, look)[0], H.HM.PAL)


def today(X, look, clip, f, k):
    s = dict(TODAY, **{M.SLOT[i]: M.HC.SLOT[i][1] for i in look})
    r = {'idle': H.IDLE_ROW, 'walk': H.WALK_ROW, 'run': H.RUN_ROW, 'act': H.ACT_ROW}.get(clip, H.TOOL_ROW)[f]
    a = Image.new('RGBA', (C.FW, C.FH))
    for n in ['pl_base'] + [s[l] for l in ('shoes', 'bottom', 'top', 'outer') if l in s] + ['pl_hair_shaggy']:
        p = os.path.join(X, 'spr', 'lpc', 'pl', n + ('_' + clip if clip in H.IN_SHEETS else '') + '.png')
        im = Image.open(p if os.path.exists(p) else os.path.join(X, 'spr', 'lpc', 'pl', n + '.png')).convert('RGBA')
        r2 = r - 12 if im.height <= 4 * C.FH else r
        a.alpha_composite(im.crop((k * C.FW, r2 * C.FH, (k + 1) * C.FW, (r2 + 1) * C.FH)))
    return np.array(a)


def board(rows, sc, night=False):
    w, h = BOX[2] - BOX[0], BOX[3] - BOX[1]
    o = Image.new('RGBA', (w * len(rows[0]), h * len(rows)), (44, 58, 60, 255) if night else (110, 132, 100, 255))
    for j, r in enumerate(rows):
        for i, a in enumerate(r):
            o.alpha_composite(Image.fromarray(C.night(a) if night else a).crop(BOX), (i * w, j * h))
    return o.resize((o.width * sc, o.height * sc), 0).convert('RGB')


def main(out, key, seed, X, only=''):
    os.makedirs(out, exist_ok=True)
    rnd, said = random.Random(int(seed)), []
    for n, (name, look, _) in enumerate([q for q in SETS if not only or q[0] in only.split(',')], 1):
        draw = [('new', lambda *q: new(look, *q)), ('present', lambda *q: today(X, look, *q))]
        rnd.shuffle(draw)
        for letter, (who, fn) in zip('AB', draw):
            said.append('piece %d (%s) %s = %s' % (n, name, letter, who))
            rows = [[fn(c, f, k) for c, k in COLS] for f in 'SENW']
            p = os.path.join(out, 'piece%d_%s_' % (n, letter))
            board(rows, 4).save(p + 'day_4x.png')
            board(rows, 4, True).save(p + 'night_4x.png')
            board(rows, 1).save(p + 'day_1x.png')
            for clip, ms in (('walk', 96), ('run', 70)):
                fr = [board([[fn(clip, f, k) for f in 'SENW']], 4) for k in range(1, 9)]
                fr[0].save(p + clip + '.gif', save_all=True, append_images=fr[1:], duration=ms, loop=0)
    with open(key, 'w') as fh:
        fh.write('\n'.join(said) + '\n')
    print(len(os.listdir(out)), 'files; the key lies in', key)


if __name__ == '__main__':
    main(*sys.argv[1:6])
