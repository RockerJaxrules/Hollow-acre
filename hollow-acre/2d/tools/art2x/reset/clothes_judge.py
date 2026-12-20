#!/usr/bin/env python3
"""clothes_judge.py: the critic folder for her bare base and clothing items (P1 B5), in the reset format.

    python3 -I clothes.py judge <folder>      (the folder: tools/art2x/judge/<name>, gitignored, or the scratchpad)

Round 6 (judge/her_clothes_r6). Writes, every view on a transparent ground (the critic's comparisons are transparent; an
opaque ground read as a border):
  clothes_f_1x.png / clothes_f_4x.png        rows: the six new tops (the turtleneck, the hoodie, the polo, the raglan, the
                                             western, the uniform), then the long tee's lock and its polish and the shirt's
                                             lock and its polish, each with her trousers and boots; columns S E N W; each
                                             cell her locked figure at rest (idle frame 0) wearing the look over the bare
                                             base, her locked bob over it
  clothes_f_grey_4x.png / _night_4x.png      the same, in grey and under the game's moon grade (core.grey, core.night)
  today_vs_new_1x.png / _4x.png              per new item, ours S E N W beside TODAY's same item worn at rest S E N W (the
                                             shipped 1x sheets, read only), today's tops with today's trousers and riding
                                             boots, each with today's pl_hair_bob as ours wear her locked bob
  items_4x.png                               the six new tops and the two polish variants alone over the bare base
  bodies_8x.png                              the main sheet's looks cropped to the body (x8-40, y30-62), at 8x
  outlines_1x.png / outlines_4x.png          the ten everyday tops (the six new, the four locked at round 5) in flat value:
                                             her figure with her trousers, boots and bob one light grey, the top's layer
                                             one dark value; rows the tops, columns S E N W (told apart by shape alone)
  polish_1x.png / polish_4x.png / polish_8x.png   each lock polish beside its lock (clothes_f.POLISH), worn and alone
After round 6's verdict the long tee and shirt polish are the items' own drawings (adopted, locked at round 6), so their
rows show the round 6 locks and POLISH is empty. Round 5's writer made judge/her_clothes_r5 (its rows: the nightgown,
round 4's as context, the tee, the long tee, the shirt and the sweater); round 4's judge/her_clothes_r4.
Her trousers, blouse and boots are her locked sample pieces as her parts draw them (under the apron where it covered them:
clothes.sample_whole); nothing is drawn here. Nothing from any reference library is copied here; the comparisons are
added by the coordinator. The brief is by hand.
"""
import os
import numpy as np
import core as C
import clothes as CL
import clothes_f as CF

NEW = [('turtleneck', 'turtleneck'), ('hoodie', 'hoodie'), ('polo', 'polo'), ('raglan', 'raglan'), ('western', 'western'),
       ('uniform', 'uniform')]
ROWS = [('%s (new) + trousers, boots' % lab, '%s_trousers_boots' % i) for lab, i in NEW] + [
    ('long tee LOCK (round 6) + trousers, boots', 'longtee_trousers_boots'),
    ('shirt LOCK (round 6) + trousers, boots', 'shirt_trousers_boots')]
# today's side wears today's bob, as ours wears her locked bob (the hair is its own item on both); in the game's order
_TB = ['pl_shoes_ridingboots', 'pl_bottom_trousers']
TODAY = [(lab, '%s_trousers_boots' % i, _TB + ['pl_top_%s' % i, 'pl_hair_bob']) for lab, i in NEW]
# the ten everyday tops for the outlines sheet: the six new, then the four locked at round 5
OUTLINE_TOPS = [i for _, i in NEW] + ['tee', 'longtee', 'shirt', 'sweater']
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
    alone = [i for _, i in NEW] + ['longtee', 'shirt']
    CL.label_sheet([frames(i) for i in alone], ['%s alone' % i.replace('_p', ' polish') for i in alone],
                   cols, 4, tw=200).save(os.path.join(out, 'items_4x.png'))
    # the ten tops in flat value, to be told apart by shape
    orows = [[outline_frame(f, t) for f in cols] for t in OUTLINE_TOPS]
    for s in (1, 4):
        CL.label_sheet(orows, OUTLINE_TOPS, cols, s, tw=120).save(os.path.join(out, 'outlines_%dx.png' % s))
    # the bodies, cropped
    x0, y0, x1, y1 = 8, 30, 40, 62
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
