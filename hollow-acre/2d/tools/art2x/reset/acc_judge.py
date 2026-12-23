#!/usr/bin/env python3
"""acc_judge.py: the critic folder for her glasses and head accessories (P1 B8), in the reset format.

    python3 -I acc.py judge <folder>         (the folder: tools/art2x/judge/<name>, gitignored, or the scratchpad)

Writes, every view on a transparent ground (the critic's comparisons are transparent; an opaque ground read as a border):
  acc_f_1x.png / acc_f_4x.png          one row per piece (the round glasses, the shades, the eyepatch, the hoop earrings,
                                       the scarf, the hair bow), columns S E N W; each cell her locked idle frame 0
                                       wearing the piece over her locked bob
  acc_f_grey_4x.png                    the same, in grey (core.grey)
  acc_f_night_4x.png                   the same, each frame standing on the game's own tilled soil under the moon grade
                                       (hair_judge.on_soil_night: the piece at night on the game's dark ground)
  heads_8x.png                         the heads alone with the neck and the scarf's tails, cropped (acc.HEAD_CROP), rows
                                       and columns as above
  today_vs_new_1x.png / _4x.png        per piece, ours S E N W beside TODAY's same piece worn at rest S E N W (spr/lpc/pl,
                                       the shipped 1x sheets, read only: pl_base, pl_hair_bob and the piece's own sheet,
                                       idle frame 0, in their key colours; laid in today's own order: the piece over the
                                       hair, the hoops under it in the row facing N, wardrobe378.js 'underHairN')
  bald_context_4x.png                  context, not scored: the pieces that fit any head (the round glasses, the shades,
                                       the hoops, the scarf) over her bald head, where the parts her bob hides show whole
                                       (the temple arms back to the ears, the hoops from behind, the scarf's own edge)
Nothing from any reference library is copied here; the comparisons are added by the coordinator. The brief is by hand.
"""
import os
import numpy as np
from PIL import Image
import core as C
import acc as A
import acc_f as AF
import hair_judge as HJ

TODAY = A.H.TODAY
TODAY_ROW = A.H.TODAY_ROW
NAMES = {'round': 'round glasses', 'shades': 'shades', 'eyepatch': 'eyepatch', 'hoops': 'hoop earrings',
         'scarf': 'scarf', 'bow': 'hair bow'}
TODAY_UNDER_N = ('hoops',)         # today's flag underHairN: the rows facing N drawn under the hair
BALD_CONTEXT = ('round', 'shades', 'hoops', 'scarf')


def frames(aid, hair='bob'):
    return [A.frame_rgba(aid, hair, f) for f in A.FACINGS]


def today_frame(aid, f):
    """today's same piece worn at rest: today's base, today's bob and the piece's own sheet, in today's own order"""
    r = TODAY_ROW[f]
    crop = lambda nm: Image.open(os.path.join(TODAY, nm + '.png')).convert('RGBA').crop((0, r * 64, 48, r * 64 + 64))
    out, hair, item = crop('pl_base'), crop('pl_hair_bob'), crop(AF.SHEET[aid])
    if aid in TODAY_UNDER_N and f == 'N':
        out.alpha_composite(item)
        out.alpha_composite(hair)
    else:
        out.alpha_composite(hair)
        out.alpha_composite(item)
    return np.array(out)


def main(out):
    os.makedirs(out, exist_ok=True)
    ids = A.ids()
    rows = [frames(a) for a in ids]
    labels = [NAMES[a] for a in ids]
    cols = list(A.FACINGS)
    tw = 96
    for s in (1, 4):
        A.label_sheet(rows, labels, cols, s, tw=tw).save(os.path.join(out, 'acc_f_%dx.png' % s))
    A.label_sheet([[C.grey(a) for a in r] for r in rows], labels, cols, 4, tw=tw).save(
        os.path.join(out, 'acc_f_grey_4x.png'))
    A.label_sheet([[HJ.on_soil_night(a) for a in r] for r in rows], labels, cols, 4, tw=tw).save(
        os.path.join(out, 'acc_f_night_4x.png'))
    x0, y0, x1, y1 = A.HEAD_CROP
    A.label_sheet([[a[y0:y1, x0:x1] for a in r] for r in rows], labels, cols, 8, tw=tw).save(
        os.path.join(out, 'heads_8x.png'))
    tv = [frames(a) + [today_frame(a, f) for f in A.FACINGS] for a in ids]
    tcols = ['new ' + f for f in cols] + ['today ' + f for f in cols]
    for s in (1, 4):
        A.label_sheet(tv, labels, tcols, s, tw=tw).save(os.path.join(out, 'today_vs_new_%dx.png' % s))
    A.label_sheet([frames(a, 'bald') for a in BALD_CONTEXT], ['%s, bald (context)' % NAMES[a] for a in BALD_CONTEXT],
                  cols, 4, tw=150).save(os.path.join(out, 'bald_context_4x.png'))
    print('wrote', sorted(os.listdir(out)))
