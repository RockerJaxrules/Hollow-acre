#!/usr/bin/env python3
"""clothes_judge.py: the critic folder for her bare base and clothing items (P1 B5), in the reset format.

    python3 -I clothes.py judge <folder>      (the folder: tools/art2x/judge/<name>, gitignored, or the scratchpad)

Round 8 (judge/her_clothes_r8). Writes, every view on a transparent ground (the critic's comparisons are transparent; an
opaque ground read as a border):
  clothes_f_1x.png / clothes_f_4x.png        rows: the three tops redrawn at round 8 (the polo, the raglan, the western),
                                             each under round 7's drawing as context, each with her trousers and boots;
                                             then the three new tops (the blouse and the pinafore with her trousers and
                                             boots, the robe alone over the bare base: it reaches her shins); columns S E N
                                             W; each cell her locked figure at rest (idle frame 0) wearing the look over the
                                             bare base, her locked bob over it
  clothes_f_grey_4x.png / _night_4x.png      the same, in grey and under the game's moon grade (core.grey, core.night)
  today_vs_new_1x.png / _4x.png              per top, ours S E N W beside TODAY's same item worn at rest S E N W (the
                                             shipped 1x sheets, read only), with today's trousers, riding boots and bob
  items_4x.png                               the six alone over the bare base
  bodies_8x.png                              the main sheet's looks cropped to the body (x6-42, y30-62), at 8x
  outlines_1x.png / outlines_4x.png          every everyday top in flat value (the six, then the turtleneck, the uniform, the
                                             hoodie, the tee, the long tee, the shirt, the sweater and the tank): her figure
                                             with her trousers, boots and bob one light grey, the top's layer one dark value;
                                             rows the tops, columns S E N W (told apart by shape alone)
Round 7's writer made judge/her_clothes_r7; round 6's judge/her_clothes_r6.
Her trousers, blouse and boots are her locked sample pieces as her parts draw them (under the apron where it covered them:
clothes.sample_whole); nothing is drawn here. Nothing from any reference library is copied here; the comparisons are
added by the coordinator. The brief is by hand.
"""
import os
import numpy as np
import core as C
import clothes as CL
import clothes_f as CF

REDRAWN = [('polo', 'polo'), ('raglan', 'raglan'), ('western', 'western')]
NEW = [('blouse', 'blousetop', 'blousetop_trousers_boots', ' + trousers, boots'),
       ('pinafore', 'pinafore', 'pinafore_trousers_boots', ' + trousers, boots'),
       ('robe', 'robe', 'robe', ' alone (over the bare base)')]
ROWS = []
for lab, i in REDRAWN:
    ROWS += [('%s round 7 + trousers, boots' % lab, '%s_r7_trousers_boots' % i),
             ('%s round 8 + trousers, boots' % lab, '%s_trousers_boots' % i)]
ROWS += [('%s round 1%s' % (lab, how), look) for lab, i, look, how in NEW]
# today's side wears today's bob, as ours wears her locked bob (the hair is its own item on both); in the game's order
_TB = ['pl_shoes_ridingboots', 'pl_bottom_trousers']
TODAY = [(lab, '%s_trousers_boots' % i, _TB + ['pl_top_%s' % i, 'pl_hair_bob']) for lab, i in REDRAWN] + \
        [(lab, look, _TB + ['pl_top_%s' % lab, 'pl_hair_bob']) for lab, i, look, how in NEW]
ALONE = [i for _, i in REDRAWN] + [i for _, i, _, _ in NEW]
# every everyday top for the outlines sheet: the six, then the locked tops
OUTLINE_TOPS = ALONE + ['turtleneck', 'uniform', 'hoodie', 'tee', 'longtee', 'shirt', 'sweater', 'tank']
# the polish rows: per item, the look it is worn in (as the main sheet) and alone
POLISH_LOOK = {'tank': ['trousers', 'boots'], 'shorts': ['blouse', 'boots'], 'skirt': ['blouse', 'boots'],
               'longtee': ['trousers', 'boots'], 'shirt': ['trousers', 'boots']}


def outline_frame(f, top):
    """a top worn with her trousers and boots in flat value: her figure light grey, the top's layer dark"""
    c, _ = CL.compose_chars(CL.layers_of(f, [top, 'trousers', 'boots']))
    a = np.zeros(c.shape + (4,), np.uint8)
    a[c != '.'] = (176, 176, 176, 255)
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
