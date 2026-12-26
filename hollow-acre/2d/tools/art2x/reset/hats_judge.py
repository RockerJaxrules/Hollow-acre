#!/usr/bin/env python3
"""hats_judge.py: the critic folder for her hats (P1 B7), in the reset format.

    python3 -I hats.py judge <folder>        (the folder: tools/art2x/judge/<name>, gitignored, or the scratchpad)

Writes, every view on a transparent ground (the critic's comparisons are transparent; an opaque ground read as a border):
  hats_f_1x.png / hats_f_4x.png        rows (round 4): the cap, the beanie, the witch hat and the beret on her locked bob,
                                       each over its round 3 row (context: hats_f.HAT_R3 as the critics scored it, hats.py
                                       rnd=3); the fedora, the top hat and the hardhat (new); the straw hat as locked at
                                       round 2 and the cowboy hat as locked at round 3 (context); the seven judged hats on
                                       her bald head (context: how each sits on the skull); columns S E N W; each cell her
                                       locked idle frame 0 wearing the hat (the bucket hat is parked at round 3: not shown)
  hats_f_grey_4x.png                   the same, in grey (core.grey)
  hats_f_night_4x.png                  the same, each frame standing on the game's own tilled soil under the moon grade
                                       (hair_judge.on_soil_night: the hat at night on the game's dark ground)
  heads_8x.png                         the heads alone with their brims, cropped (x2-45, y0-45: the witch hat's tip),
                                       rows and columns as above
  today_vs_new_1x.png / _4x.png        per judged hat, ours S E N W beside TODAY's same hat worn at rest S E N W (spr/lpc/pl, the
                                       shipped 1x sheets, read only: pl_base, pl_hair_bob and pl_hat_<id>, idle frame 0, in
                                       their key colours; the hair cut as today's composer cuts it for these hats, above
                                       the hat's top row plus two, wardrobe378.js 'hatTop')
Nothing from any reference library is copied here; the comparisons are added by the coordinator. The brief is by hand.
"""
import os
import numpy as np
from PIL import Image
import core as C
import hats as HS
import hair_judge as HJ

TODAY = HS.H.TODAY
TODAY_ROW = HS.H.TODAY_ROW
NAMES = {'cap': 'cap', 'straw': 'straw hat', 'beanie': 'beanie', 'bucket': 'bucket hat', 'cowboy': 'cowboy hat',
         'beret': 'beret', 'witch': 'witch hat', 'fedora': 'fedora', 'top': 'top hat', 'hardhat': 'hardhat'}


def frames(hid, hair, rnd=None):
    return [HS.frame_rgba(hid, hair, f, rnd=rnd) for f in HS.FACINGS]


def today_frame(hid, f, hair='bob'):
    """today's same hat worn at rest: today's base, today's bob cut by today's rule for these hats (hatTop: the hair above
    the hat's top row plus two in each column is left out), the hat over both"""
    r = TODAY_ROW[f]
    crop = lambda nm: np.array(Image.open(os.path.join(TODAY, nm + '.png')).convert('RGBA').crop((0, r * 64, 48, r * 64 + 64)))
    base, hat = crop('pl_base'), crop('pl_hat_' + hid)
    out = Image.fromarray(base)
    cut = (hat[..., :3] == (255, 0, 255)).all(-1) & (hat[..., 3] > 0)      # today's newer hats mark the hair they cut in #ff00ff
    hat[cut] = 0
    if hair == 'bob':
        hr = crop('pl_hair_bob')
        hr[cut] = 0
        for x in range(48 if not cut.any() else 0):
            ys = np.nonzero(hat[:, x, 3])[0]
            if len(ys):
                hr[:ys[0] + 2, x] = 0
        out.alpha_composite(Image.fromarray(hr))
    out.alpha_composite(Image.fromarray(hat))
    return np.array(out)


# round 4's folder (P1 B7 round 4 rulings): the four redrawn hats each over its round 3 row (context), the three new
# hats in their own rows, the straw and the cowboy as locked context rows, then the seven judged hats on her bald head
# (context); today_vs_new for all seven. The bucket hat is parked at round 3 (the plateau rule) and is not shown.
REDRAWN = ('cap', 'beanie', 'witch', 'beret')
NEW = ('fedora', 'top', 'hardhat')
LOCKED = ('straw', 'cowboy')


def main(out):
    os.makedirs(out, exist_ok=True)
    rows, labels = [], []
    for h in REDRAWN:
        rows.append(frames(h, 'bob'))
        labels.append(NAMES[h])
        rows.append(frames(h, 'bob', rnd=HS.RND - 1))
        labels.append('%s, round %d (context)' % (NAMES[h], HS.RND - 1))
    for h in NEW:
        rows.append(frames(h, 'bob'))
        labels.append(NAMES[h])
    for h in LOCKED:
        rows.append(frames(h, 'bob'))
        labels.append('%s, locked (context)' % NAMES[h])
    for h in REDRAWN + NEW:
        rows.append(frames(h, 'bald'))
        labels.append('%s, bald (context)' % NAMES[h])
    cols = list(HS.FACINGS)
    tw = 140
    for s in (1, 4):
        HS.label_sheet(rows, labels, cols, s, tw=tw).save(os.path.join(out, 'hats_f_%dx.png' % s))
    HS.label_sheet([[C.grey(a) for a in r] for r in rows], labels, cols, 4, tw=tw).save(
        os.path.join(out, 'hats_f_grey_4x.png'))
    HS.label_sheet([[HJ.on_soil_night(a) for a in r] for r in rows], labels, cols, 4, tw=tw).save(
        os.path.join(out, 'hats_f_night_4x.png'))
    x0, y0, x1, y1 = HS.HEAD_CROP
    HS.label_sheet([[a[y0:y1, x0:x1] for a in r] for r in rows], labels, cols, 8, tw=tw).save(
        os.path.join(out, 'heads_8x.png'))
    judged = REDRAWN + NEW
    tv = [frames(h, 'bob') + [today_frame(h, f) for f in HS.FACINGS] for h in judged]
    tcols = ['new ' + f for f in cols] + ['today ' + f for f in cols]
    for s in (1, 4):
        HS.label_sheet(tv, [NAMES[h] for h in judged], tcols, s, tw=tw).save(os.path.join(out, 'today_vs_new_%dx.png' % s))
    print('wrote', sorted(os.listdir(out)))
