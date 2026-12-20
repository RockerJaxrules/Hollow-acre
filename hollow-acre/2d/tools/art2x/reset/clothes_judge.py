#!/usr/bin/env python3
"""clothes_judge.py: the critic folder for her bare base and clothing items (P1 B5), in the reset format.

    python3 -I clothes.py judge <folder>      (the folder: tools/art2x/judge/<name>, gitignored, or the scratchpad)

Writes, every view on a transparent ground (the critic's comparisons are transparent; an opaque ground read as a border):
  clothes_f_1x.png / clothes_f_4x.png        rows: the bare base; the tank with her trousers and boots; the shorts with her
                                             blouse and boots; the tank and the shorts together (with her boots); columns
                                             S E N W; each cell her locked figure at rest (idle frame 0) wearing the look,
                                             her locked bob over it
  clothes_f_grey_4x.png / _night_4x.png      the same, in grey and under the game's moon grade (core.grey, core.night)
  today_vs_new_1x.png / _4x.png              per item, ours S E N W beside TODAY's same item worn at rest S E N W (the
                                             shipped 1x sheets, read only: today's pl_base; pl_base under pl_top_tank;
                                             pl_base under pl_bottom_shorts; each with today's pl_hair_bob, as ours
                                             wear her locked bob); ours each over her bare base
  items_4x.png                               the tank alone and the shorts alone over her bare base (where the shorts'
                                             waistband shows), S E N W
  bodies_8x.png                              the looks cropped to the body (x8-40, y30-62), at 8x
Her trousers, blouse and boots are her locked sample pieces as her parts draw them (under the apron where it covered them:
clothes.sample_whole); nothing is drawn here. Nothing from any reference library is copied here; the comparisons are
added by the coordinator. The brief is by hand.
"""
import os
import numpy as np
import core as C
import clothes as CL

ROWS = [('bare base', 'base'), ('tank + her trousers, boots', 'tank_trousers_boots'),
        ('shorts + her blouse, boots', 'shorts_blouse_boots'), ('tank + shorts, boots', 'tank_shorts_boots')]
# today's side wears today's bob, as ours wears her locked bob (the hair is its own item on both)
TODAY = [('bare base', 'base', ['pl_hair_bob']), ('tank', 'tank', ['pl_top_tank', 'pl_hair_bob']),
         ('shorts', 'shorts', ['pl_bottom_shorts', 'pl_hair_bob'])]


def frames(look):
    return [CL.look_rgba(f, CL.LOOKS[look]) for f in CL.FACINGS]


def main(out):
    os.makedirs(out, exist_ok=True)
    cols = list(CL.FACINGS)
    rows = [frames(k) for _, k in ROWS]
    labels = [l for l, _ in ROWS]
    for s in (1, 4):
        CL.label_sheet(rows, labels, cols, s, tw=150).save(os.path.join(out, 'clothes_f_%dx.png' % s))
    for nm, fn in (('grey', C.grey), ('night', C.night)):
        CL.label_sheet([[fn(a) for a in r] for r in rows], labels, cols, 4, tw=150).save(
            os.path.join(out, 'clothes_f_%s_4x.png' % nm))
    # ours beside today's, per item
    tv, tl = [], []
    for lab, look, today in TODAY:
        tv.append(frames(look) + [CL.today_frame(f, today) for f in CL.FACINGS])
        tl.append(lab)
    tcols = ['new ' + f for f in cols] + ['today ' + f for f in cols]
    for s in (1, 4):
        CL.label_sheet(tv, tl, tcols, s, tw=96).save(os.path.join(out, 'today_vs_new_%dx.png' % s))
    # the items alone over the bare base
    CL.label_sheet([frames('tank'), frames('shorts')], ['tank alone', 'shorts alone'], cols, 4, tw=110).save(
        os.path.join(out, 'items_4x.png'))
    # the bodies, cropped
    x0, y0, x1, y1 = 8, 30, 40, 62
    CL.label_sheet([[a[y0:y1, x0:x1] for a in r] for r in rows], labels, cols, 8, tw=150).save(
        os.path.join(out, 'bodies_8x.png'))
    print('wrote', sorted(os.listdir(out)))
