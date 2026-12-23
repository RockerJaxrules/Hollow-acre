#!/usr/bin/env python3
"""clothes_judge.py: the critic folder for her bare base and clothing items (P1 B5), in the reset format.

    python3 -I clothes.py judge <folder>      (the folder: tools/art2x/judge/<name>, gitignored, or the scratchpad)

Round 9 (judge/her_clothes_r9). Writes, every view on a transparent ground (the critic's comparisons are transparent; an
opaque ground read as a border):
  clothes_f_1x.png / clothes_f_4x.png        rows: the western and the blouse redrawn at round 9, each under round 8's
                                             drawing as context, with her trousers and boots; then the three new OUTERWEAR
                                             items, each over its top (the apron and the cardigan over the tee, the vest
                                             over the long tee) with her trousers and boots; columns S E N W; each cell her
                                             locked figure at rest (idle frame 0) wearing the look over the bare base, her
                                             locked bob over it
  clothes_f_grey_4x.png / _night_4x.png      the same, in grey and under the game's moon grade (core.grey, core.night)
  today_vs_new_1x.png / _4x.png              per item, ours S E N W beside TODAY's same item worn at rest S E N W (the
                                             shipped 1x sheets, read only), with today's trousers, riding boots and bob (and
                                             today's tee or long tee under an outer)
  items_4x.png                               the five alone over the bare base
  bodies_8x.png                              the main sheet's looks cropped to the body (x6-42, y30-62), at 8x
  outlines_1x.png / outlines_4x.png          the five and every passed top in flat value: her figure with her trousers,
                                             boots and bob one light grey, the item's layer one dark value, and under an
                                             outer its top a mid grey; rows the items, columns S E N W (told apart by shape)
Round 8's writer made judge/her_clothes_r8; round 7's judge/her_clothes_r7.
Her trousers, blouse and boots are her locked sample pieces as her parts draw them (under the apron where it covered them:
clothes.sample_whole); nothing is drawn here. Nothing from any reference library is copied here; the comparisons are
added by the coordinator. The brief is by hand.
"""
import os
import numpy as np
import core as C
import clothes as CL
import clothes_f as CF

REDRAWN = [('western', 'western', 'western'), ('blouse', 'blousetop', 'blouse')]
# the outerwear: (label, id, its look, how it is worn, today's top under it)
NEW = [('apron', 'apron', 'apron_tee_trousers_boots', ' over the tee + trousers, boots', 'tee'),
       ('cardigan', 'cardigan', 'cardigan_tee_trousers_boots', ' over the tee + trousers, boots', 'tee'),
       ('vest', 'vest', 'vest_longtee_trousers_boots', ' over the long tee + trousers, boots', 'longtee')]
ROWS = []
for lab, i, _ in REDRAWN:
    ROWS += [('%s round 8 + trousers, boots' % lab, '%s_r8_trousers_boots' % i),
             ('%s round 9 + trousers, boots' % lab, '%s_trousers_boots' % i)]
ROWS += [('%s round 1%s' % (lab, how), look) for lab, i, look, how, _ in NEW]
# today's side wears today's bob, as ours wears her locked bob (the hair is its own item on both); in the game's order
_TB = ['pl_shoes_ridingboots', 'pl_bottom_trousers']
TODAY = [(lab, '%s_trousers_boots' % i, _TB + ['pl_top_%s' % t, 'pl_hair_bob']) for lab, i, t in REDRAWN] + \
        [(lab, look, _TB + ['pl_top_%s' % top, 'pl_outer_%s' % lab, 'pl_hair_bob']) for lab, i, look, how, top in NEW]
ALONE = [i for _, i, _ in REDRAWN] + [i for _, i, _, _, _ in NEW]
# the five, then every passed top, for the outlines sheet
OUTLINE_TOPS = ALONE + ['polo', 'pinafore', 'robe', 'turtleneck', 'uniform', 'hoodie', 'tee', 'longtee', 'shirt',
                        'sweater', 'tank']
# the polish rows: per item, the look it is worn in (as the main sheet) and alone
POLISH_LOOK = {'tank': ['trousers', 'boots'], 'shorts': ['blouse', 'boots'], 'skirt': ['blouse', 'boots'],
               'longtee': ['trousers', 'boots'], 'shirt': ['trousers', 'boots']}


def outline_frame(f, top):
    """a top worn with her trousers and boots in flat value: her figure light grey, the top's layer dark; an outer worn over
    its top (clothes_f.OUTER_OVER), the top under it a mid grey"""
    under = getattr(CF, 'OUTER_OVER', {}).get(top)
    c, _ = CL.compose_chars(CL.layers_of(f, [top] + ([under] if under else []) + ['trousers', 'boots']))
    a = np.zeros(c.shape + (4,), np.uint8)
    a[c != '.'] = (176, 176, 176, 255)
    if under:
        ch, who = CL.paint(f, [top, under])
        a[who == under] = (112, 112, 112, 255)
    a[CL.item_layer(top, f) != '.'] = (40, 40, 40, 255)
    return a


def frames(look):
    if look in ('base_r1', 'base_r2'):
        with CL.base_round(int(look[-1])):
            return [CL.look_rgba(f, []) for f in CL.FACINGS]
    return [CL.look_rgba(f, CL.LOOKS[look]) for f in CL.FACINGS]


def frames_of(items):
    return [CL.look_rgba(f, items) for f in CL.FACINGS]


def main(out):
    os.makedirs(out, exist_ok=True)
    cols = list(CL.FACINGS)
    rows = [frames(k) for _, k in ROWS]
    labels = [l for l, _ in ROWS]
    for s in (1, 4):
        CL.label_sheet(rows, labels, cols, s, tw=170).save(os.path.join(out, 'clothes_f_%dx.png' % s))
    for nm, fn in (('grey', C.grey), ('night', C.night)):
        CL.label_sheet([[fn(a) for a in r] for r in rows], labels, cols, 4, tw=170).save(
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
    alone = ALONE
    CL.label_sheet([frames(i) for i in alone], ['%s alone' % i for i in alone], cols, 4, tw=200).save(
        os.path.join(out, 'items_4x.png'))
    # every everyday top in flat value, to be told apart by shape
    orows = [[outline_frame(f, t) for f in cols] for t in OUTLINE_TOPS]
    for s in (1, 4):
        CL.label_sheet(orows, OUTLINE_TOPS, cols, s, tw=120).save(os.path.join(out, 'outlines_%dx.png' % s))
    # the bodies, cropped
    x0, y0, x1, y1 = 6, 30, 42, 62
    CL.label_sheet([[a[y0:y1, x0:x1] for a in r] for r in rows], labels, cols, 8, tw=170).save(
        os.path.join(out, 'bodies_8x.png'))
    # the lock polish, beside the locks
    pol = [(it, v) for it, v in sorted(getattr(CF, 'POLISH', {}).items())]
    if pol:
        prow, plab = [], []
        for it, v in pol:
            for iid, tag in ((it, 'LOCK'), (v, 'polish')):
                prow.append(frames_of([iid] + POLISH_LOOK[it]))
                plab.append('%s %s + %s' % (it, tag, ', '.join(POLISH_LOOK[it])))
                prow.append(frames_of([iid]))
                plab.append('%s %s alone' % (it, tag))
        for s in (1, 4):
            CL.label_sheet(prow, plab, cols, s, tw=170).save(os.path.join(out, 'polish_%dx.png' % s))
        CL.label_sheet([[a[y0:y1, x0:x1] for a in r] for r in prow], plab, cols, 8, tw=170).save(
            os.path.join(out, 'polish_8x.png'))
    print('wrote', sorted(os.listdir(out)))
