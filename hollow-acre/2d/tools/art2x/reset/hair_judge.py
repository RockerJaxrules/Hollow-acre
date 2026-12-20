#!/usr/bin/env python3
"""hair_judge.py: the critic folder for her hair items (P1 B6), in the reset format.

    python3 -I hair.py judge <folder>        (the folder: tools/art2x/judge/<name>, gitignored, or the scratchpad)

Writes, every view on a transparent ground (the critic's comparisons are transparent; an opaque ground read as a border):
  hair_f_1x.png / hair_f_4x.png        rows: the items, then her bald head and her locked bob (context); columns S E N W;
                                       each cell her locked idle frame 0 wearing the item
  hair_f_grey_4x.png / _night_4x.png   the same, in grey and under the game's moon grade (core.grey, core.night)
  today_vs_new_1x.png / _4x.png        per item, ours S E N W beside TODAY's same item worn at rest (spr/lpc/pl, the shipped
                                       1x sheets: pl_base under pl_hair_<id>, idle frame 0; bald = today's base alone)
  heads_4x.png                         the heads alone, cropped (x4-43, y12-45), rows the items, columns S E N W

    python3 -I hair.py drill <folder>        the hair drill d1 (tools/art2x/judge/her_hair_d1):
  hair_d1_1x.png / hair_d1_4x.png      rows: the drill's variants A, B, C (hair_f.DRILL_D1), then round 2's short as context;
                                       columns S N; each cell her locked idle frame 0 wearing the item
  hair_d1_grey_4x.png / _night_4x.png  the same, in grey and under the game's moon grade
  heads_4x.png / heads_8x.png          the heads alone, cropped (x4-43, y12-45)
Nothing from any reference library is copied here; the comparisons are added by the coordinator. The brief is by hand.
"""
import os
import numpy as np
from PIL import Image
import core as C
import hair as H

ORDER_CONTEXT = ['bald', 'bob']


def items():
    return H.ids() + ORDER_CONTEXT


def frames(hid):
    return [H.rgba(C.compose(H.frame(hid, f))) for f in H.FACINGS]


def main(out):
    os.makedirs(out, exist_ok=True)
    ids = items()
    rows = [frames(h) for h in ids]
    labels = [('%s (context)' % h if h in ORDER_CONTEXT else h) for h in ids]
    cols = list(H.FACINGS)
    for s in (1, 4):
        H.label_sheet(rows, labels, cols, s, tw=84 if s > 1 else 84).save(os.path.join(out, 'hair_f_%dx.png' % s))
    for nm, fn in (('grey', C.grey), ('night', C.night)):
        H.label_sheet([[fn(a) for a in r] for r in rows], labels, cols, 4, tw=84).save(
            os.path.join(out, 'hair_f_%s_4x.png' % nm))
    # ours beside today's, per item
    tv, tl = [], []
    for h, r in zip(ids, rows):
        tv.append(r + [H.today_frame(h, f) for f in H.FACINGS])
        tl.append(h)
    tcols = ['new ' + f for f in cols] + ['today ' + f for f in cols]
    for s in (1, 4):
        H.label_sheet(tv, tl, tcols, s, tw=84).save(os.path.join(out, 'today_vs_new_%dx.png' % s))
    # the heads alone, cropped, at 4x
    x0, y0, x1, y1 = 4, 12, 44, 46
    heads = [[a[y0:y1, x0:x1] for a in r] for r in rows]
    H.label_sheet(heads, labels, cols, 4, tw=84).save(os.path.join(out, 'heads_4x.png'))
    print('wrote', sorted(os.listdir(out)))


def drill(out):
    """the hair drill's critic folder: variants A, B, C of one hair in S and N, round 2's same hair as context"""
    import hair_f as HF
    os.makedirs(out, exist_ok=True)
    ids = list(HF.DRILL_D1) + ['short']
    labels = ['variant %s' % h[-1] for h in HF.DRILL_D1] + ['round 2 (context)']
    cols = ['S', 'N']
    rows = [[H.rgba(C.compose(H.frame(h, f))) for f in cols] for h in ids]
    for s in (1, 4):
        H.label_sheet(rows, labels, cols, s, tw=110).save(os.path.join(out, 'hair_d1_%dx.png' % s))
    for nm, fn in (('grey', C.grey), ('night', C.night)):
        H.label_sheet([[fn(a) for a in r] for r in rows], labels, cols, 4, tw=110).save(
            os.path.join(out, 'hair_d1_%s_4x.png' % nm))
    x0, y0, x1, y1 = 4, 12, 44, 46
    heads = [[a[y0:y1, x0:x1] for a in r] for r in rows]
    for s in (4, 8):
        H.label_sheet(heads, labels, cols, s, tw=110).save(os.path.join(out, 'heads_%dx.png' % s))
    print('wrote', sorted(os.listdir(out)))
