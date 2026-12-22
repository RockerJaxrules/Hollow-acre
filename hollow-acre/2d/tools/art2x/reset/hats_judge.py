#!/usr/bin/env python3
"""hats_judge.py: the critic folder for her hats (P1 B7), in the reset format.

    python3 -I hats.py judge <folder>        (the folder: tools/art2x/judge/<name>, gitignored, or the scratchpad)

Writes, every view on a transparent ground (the critic's comparisons are transparent; an opaque ground read as a border):
  hats_f_1x.png / hats_f_4x.png        rows: the cap, the straw hat, the beanie and the bucket hat on her locked bob, then
                                       the same four on her bald head (context: how each sits on the skull), then round 1's
                                       four on her bob (context: hats_f.HAT_R1 as the critics scored it, hats.py rnd=1);
                                       columns S E N W; each cell her locked idle frame 0 wearing the hat
  hats_f_grey_4x.png                   the same, in grey (core.grey)
  hats_f_night_4x.png                  the same, each frame standing on the game's own tilled soil under the moon grade
                                       (hair_judge.on_soil_night: the hat at night on the game's dark ground)
  heads_8x.png                         the heads alone with their brims, cropped (x2-45, y6-45), rows and columns as above
  today_vs_new_1x.png / _4x.png        per hat, ours S E N W beside TODAY's same hat worn at rest S E N W (spr/lpc/pl, the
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
NAMES = {'cap': 'cap', 'straw': 'straw hat', 'beanie': 'beanie', 'bucket': 'bucket hat'}


def frames(hid, hair, rnd=None):
    return [HS.frame_rgba(hid, hair, f, rnd=rnd) for f in HS.FACINGS]


def today_frame(hid, f, hair='bob'):
    """today's same hat worn at rest: today's base, today's bob cut by today's rule for these hats (hatTop: the hair above
    the hat's top row plus two in each column is left out), the hat over both"""
    r = TODAY_ROW[f]
    crop = lambda nm: np.array(Image.open(os.path.join(TODAY, nm + '.png')).convert('RGBA').crop((0, r * 64, 48, r * 64 + 64)))
    base, hat = crop('pl_base'), crop('pl_hat_' + hid)
    out = Image.fromarray(base)
    if hair == 'bob':
        hr = crop('pl_hair_bob')
        for x in range(48):
            ys = np.nonzero(hat[:, x, 3])[0]
            if len(ys):
                hr[:ys[0] + 2, x] = 0
        out.alpha_composite(Image.fromarray(hr))
    out.alpha_composite(Image.fromarray(hat))
    return np.array(out)


def main(out):
    os.makedirs(out, exist_ok=True)
    ids = HS.ids()
    rows, labels = [], []
    for hair in ('bob', 'bald'):
        for h in ids:
            rows.append(frames(h, hair))
            labels.append(NAMES[h] if hair == 'bob' else '%s, bald (context)' % NAMES[h])
    if HS.RND > 1:
        for h in ids:
            rows.append(frames(h, 'bob', rnd=HS.RND - 1))
            labels.append('%s, round %d (context)' % (NAMES[h], HS.RND - 1))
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
    tv = [frames(h, 'bob') + [today_frame(h, f) for f in HS.FACINGS] for h in ids]
    tcols = ['new ' + f for f in cols] + ['today ' + f for f in cols]
    for s in (1, 4):
        HS.label_sheet(tv, [NAMES[h] for h in ids], tcols, s, tw=tw).save(os.path.join(out, 'today_vs_new_%dx.png' % s))
    print('wrote', sorted(os.listdir(out)))
