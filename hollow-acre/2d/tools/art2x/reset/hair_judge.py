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

    python3 -I hair.py drill <folder> d1     the hair drill d1 (tools/art2x/judge/her_hair_d1):
  hair_d1_1x.png / hair_d1_4x.png      rows: the drill's variants A, B, C (hair_f.DRILL_D1), then round 2's short as context;
                                       columns S N; each cell her locked idle frame 0 wearing the item
  hair_d1_grey_4x.png / _night_4x.png  the same, in grey and under the game's moon grade
  heads_4x.png / heads_8x.png          the heads alone, cropped (x4-43, y12-45)
    python3 -I hair.py drill <folder> [d2]   the hair drill d2 (tools/art2x/judge/her_hair_d2), the same views:
  hair_d2_1x.png / hair_d2_4x.png      rows: variants E, F (hair_f.DRILL_D2), then d1's variant A as context; columns S N
  hair_d2_grey_4x.png                  the same in grey
  hair_d2_night_4x.png                 each frame standing on the game's own tilled soil (judge.soil_tile, ported from
                                       src/main.js), frame and ground graded together under the moon grade: her hair at
                                       night on the game's dark ground, not on white
  heads_4x.png / heads_8x.png          the heads alone, cropped (x4-43, y12-45)
    python3 -I hair.py drill <folder> [d3]   the hair drill d3 (tools/art2x/judge/her_hair_d3), the same views as d2:
  hair_d3_1x.png / hair_d3_4x.png      rows: variants G, H (hair_f.DRILL_D3), then d2's variant E as context; columns S N
  hair_d3_grey_4x.png                  the same in grey
  hair_d3_night_4x.png                 each frame on the game's own tilled soil under the moon grade, as d2's
  heads_4x.png / heads_8x.png          the heads alone, cropped (x4-43, y12-45; H's taller top starts at y13)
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


DRILLS = {
    # which: (items, labels, the sheets' name)
    'd1': (lambda HF: list(HF.DRILL_D1) + ['short'],
           lambda HF: ['variant %s' % h[-1] for h in HF.DRILL_D1] + ['round 2 (context)'], 'hair_d1'),
    'd2': (lambda HF: list(HF.DRILL_D2) + ['short_dA'],
           lambda HF: ['variant %s' % h[-1] for h in HF.DRILL_D2] + ['d1 variant A (context)'], 'hair_d2'),
    'd3': (lambda HF: list(HF.DRILL_D3) + ['short_dE'],
           lambda HF: ['variant %s' % h[-1] for h in HF.DRILL_D3] + ['d2 variant E (context)'], 'hair_d3'),
}


def on_soil_night(a):
    """a 48x64 frame standing on the game's own tilled soil (judge.soil_tile, the farm field's squares), frame and ground
    graded together under the moon grade (core.night): the night view on the game's dark ground"""
    import judge as J
    h, w = a.shape[:2]
    g = np.zeros((h, w, 4), np.uint8)
    for ty in range(h // 32 + 1):
        for tx in range(w // 32 + 1):
            t = J.soil_tile(J.SOIL_I0 + tx, J.SOIL_J0 + ty)
            g[ty * 32:ty * 32 + 32, tx * 32:tx * 32 + 32] = t[:h - ty * 32, :w - tx * 32]
    im = Image.fromarray(g, 'RGBA')
    im.alpha_composite(Image.fromarray(a, 'RGBA'))
    return C.night(np.array(im))


def drill(out, which='d3'):
    """the hair drill's critic folder: the drill's variants of one hair in S and N, with a context row last (d1: variants
    A, B, C and round 2's short; d2: variants E, F and d1's variant A; d3: variants G, H and d2's variant E)"""
    import hair_f as HF
    os.makedirs(out, exist_ok=True)
    items, labs, name = DRILLS[which]
    ids, labels = items(HF), labs(HF)
    cols = ['S', 'N']
    rows = [[H.rgba(C.compose(H.frame(h, f))) for f in cols] for h in ids]
    for s in (1, 4):
        H.label_sheet(rows, labels, cols, s, tw=110).save(os.path.join(out, '%s_%dx.png' % (name, s)))
    night = C.night if which == 'd1' else on_soil_night
    for nm, fn in (('grey', C.grey), ('night', night)):
        H.label_sheet([[fn(a) for a in r] for r in rows], labels, cols, 4, tw=110).save(
            os.path.join(out, '%s_%s_4x.png' % (name, nm)))
    x0, y0, x1, y1 = 4, 12, 44, 46
    heads = [[a[y0:y1, x0:x1] for a in r] for r in rows]
    for s in (4, 8):
        H.label_sheet(heads, labels, cols, s, tw=110).save(os.path.join(out, 'heads_%dx.png' % s))
    print('wrote', sorted(os.listdir(out)))
