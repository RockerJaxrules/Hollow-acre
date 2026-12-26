#!/usr/bin/env python3
"""clothes_judge.py: the critic folder for her bare base and clothing items (P1 B5), in the reset format.

    python3 -I clothes.py judge <folder>      (the folder: tools/art2x/judge/<name>, gitignored, or the scratchpad)

    python3 -I clothes.py judge <folder> r10  round 10's folder again

Batch b1 (judge/her_clothes_b1; breadth before depth, OWNER_QUEUE 54, 62, 64): six of the maker's coats with no new drawing
yet, round 1 of each, the puffer, the peacoat, the shawl, the open shirt, the trench coat and the raincoat. Round 10
(judge/her_clothes_r10): the apron, the cardigan and the vest redrawn under round 9's, then the jacket, the barn coat and
the overalls. Writes, every view on a transparent ground (the critic's comparisons are transparent;
an opaque ground read as a border):
  clothes_f_1x.png / clothes_f_4x.png        rows: the batch's items (round 10: the three redrawn each under round 9's drawing
                                             as context, then the three new), each over its top (clothes_f.OUTER_OVER) with her
                                             trousers and boots; columns S E N W; each cell her locked figure at rest (idle
                                             frame 0) wearing the look over the bare base, her locked bob over it
  clothes_f_grey_4x.png / _night_4x.png      the same, in grey and under the game's moon grade (core.grey, core.night)
  today_vs_new_1x.png / _4x.png              per item, ours S E N W beside TODAY's same item worn at rest S E N W (the
                                             shipped 1x sheets, read only) over today's same top, with today's trousers,
                                             riding boots and bob
  items_4x.png                               the six alone over the bare base
  bodies_8x.png                              the main sheet's looks cropped to the body (x6-42, y30-62), at 8x
  outlines_1x.png / outlines_4x.png          the batch's six with the other coats (b1) or every passed top (r10), in flat value: her figure with her trousers,
                                             boots and bob one light grey, the item's layer one dark value, and under an
                                             outer its top a mid grey; rows the items, columns S E N W (told apart by shape)
Round 9's writer made judge/her_clothes_r9; round 8's judge/her_clothes_r8.
Her trousers, blouse and boots are her locked sample pieces as her parts draw them (under the apron where it covered them:
clothes.sample_whole); nothing is drawn here. Nothing from any reference library is copied here; the comparisons are
added by the coordinator. The brief is by hand.
"""
import os
import numpy as np
import core as C
import clothes as CL
import clothes_f as CF

def _over(i):
    return CF.OUTER_OVER.get(i)


_HOW = {'tee': 'the tee', 'longtee': 'the long tee'}
_LAB = {'barncoat': 'barn coat', 'apronwear': 'apron', 'openshirt': 'open shirt', 'trench': 'trench coat'}
_TOPS = ['western', 'blousetop', 'polo', 'pinafore', 'robe', 'turtleneck', 'uniform', 'hoodie', 'tee', 'longtee', 'shirt',
         'sweater', 'tank']
R10_COATS = ['apronwear', 'cardigan', 'vest', 'jacket', 'barncoat', 'overalls']
# per batch: the items redrawn (each under its previous round's drawing), the new ones, and the outlines sheet's rows
B1_COATS = ['puffer', 'peacoat', 'shawl', 'openshirt', 'trench', 'raincoat']
BATCHES = {'r10': (['apronwear', 'cardigan', 'vest'], ['jacket', 'barncoat', 'overalls'], R10_COATS + _TOPS),
           'b1': ([], B1_COATS, B1_COATS + R10_COATS),
           # round 2 of the puffer and the shawl, each under its round 1 drawing ('<id>_r1')
           'b2': (['puffer', 'shawl'], [], B1_COATS + R10_COATS),
           # the low-cut top, its cleavage option and the long coat, round 1
           'b3': ([], ['lowcut', 'lowcut_cl', 'longcoat'],
                  ['lowcut', 'lowcut_cl', 'tank', 'tee', 'longtee', 'blousetop', 'longcoat', 'trench', 'raincoat', 'peacoat']),
           # three bottoms, round 1: the work trousers as jeans, the long skirt, the mini skirt
           'b4': ([], ['worktrousers', 'longskirt', 'miniskirt'],
                  ['worktrousers', 'longskirt', 'miniskirt', 'skirt', 'shorts']),
           # two bottoms, round 1: the pleated skirt, the short shorts
           'b5': ([], ['pleated', 'shortshorts'], ['pleated', 'shortshorts', 'skirt', 'miniskirt', 'longskirt', 'shorts']),
           # her shoes, round 1, with the tee and the shorts
           'b6': ([], ['shoes', 'sneakers', 'wellies'], ['shoes', 'sneakers', 'wellies']),
           # the crop top, round 1, with her trousers
           'b7': ([], ['crop'], ['crop', 'tank', 'tee', 'lowcut'])}
# the maker shows today's tank in place of a top it has no art for (src/clothes2.js STAND)
TODAY_STAND = {'lowcut': 'tank', 'lowcut_cl': 'tank', 'crop': 'tank', 'miniskirt': 'skirt', 'shortshorts': 'shorts'}


def _bottom(i):
    return CF.ITEM_SLOT[i][0] == 'bottom'


def _shoe(i):
    return CF.ITEM_SLOT[i][0] == 'shoes'


# per batch: the previous drawings' suffix and the two rounds' numbers
PREV = {'r10': ('_r9', 9, 10), 'b2': ('_r1', 1, 2)}
# the sheets the critics read cold carry no row labels (the critics could read them); the brief gives the row order
COLD = {'b2', 'b3', 'b4', 'b5', 'b6', 'b7'}
# today's piece hidden among ours, unnamed (the coordinator's rule from b2 on): per item its rows in a fixed shuffled order,
# no today-vs-new sheet; the key (which row is which) is written beside the folder, never in it
HIDE = {'b2', 'b3', 'b4', 'b5', 'b6', 'b7'}
_ORDERS = [(1, 2, 0), (2, 0, 1), (0, 2, 1)]
# today's side wears today's bob, as ours wears her locked bob (the hair is its own item on both); in the game's order
_TB = ['pl_shoes_ridingboots', 'pl_bottom_trousers']


def batch(name):
    """(ROWS, TODAY, ALONE, OUTLINE_TOPS) for a batch"""
    redrawn, new, outl = BATCHES[name]
    rows = []
    suf, r0, r1 = PREV.get(name, ('_r9', 9, 10))
    for i in redrawn:
        for r, iid in ((r0, CL.game_id(i) + suf), (r1, i)):
            t = _over(iid)
            rows.append(('%s round %d over %s + trousers, boots' % (_LAB.get(i, i), r, _HOW[t]),
                         '%s_%s_trousers_boots' % (iid, t)))
    rows += [('%s round 1 over %s + trousers, boots' % (_LAB.get(i, i), _HOW[_over(i)]),
              '%s_%s_trousers_boots' % (i, _over(i))) if _over(i) else
             ('%s round 1 + the tee, boots' % _LAB.get(i, i), 'tee_%s_boots' % i) if _bottom(i) else
             ('%s round 1 + the tee, shorts' % _LAB.get(i, i), 'tee_shorts_%s' % i) if _shoe(i) else
             ('%s round 1 + trousers, boots' % _LAB.get(i, i), '%s_trousers_boots' % i) for i in new]
    today = [(_LAB.get(i, i), '%s_%s_trousers_boots' % (i, _over(i)),
              _TB + ['pl_top_%s' % _over(i), 'pl_outer_%s' % CL.game_id(i), 'pl_hair_bob']) if _over(i) else
             (_LAB.get(i, i), 'tee_%s_boots' % i,
              ['pl_shoes_ridingboots', 'pl_bottom_%s' % TODAY_STAND.get(i, i), 'pl_top_tee', 'pl_hair_bob']) if _bottom(i) else
             (_LAB.get(i, i), 'tee_shorts_%s' % i,
              ['pl_shoes_%s' % i, 'pl_bottom_shorts', 'pl_top_tee', 'pl_hair_bob']) if _shoe(i) else
             (_LAB.get(i, i), '%s_trousers_boots' % i,
              _TB + ['pl_top_%s' % TODAY_STAND.get(CL.game_id(i), CL.game_id(i)), 'pl_hair_bob']) for i in redrawn + new]
    return rows, today, redrawn + new, outl


# the polish rows: per item, the look it is worn in (as the main sheet) and alone
POLISH_LOOK = {'tank': ['trousers', 'boots'], 'shorts': ['blouse', 'boots'], 'skirt': ['blouse', 'boots'],
               'longtee': ['trousers', 'boots'], 'shirt': ['trousers', 'boots']}


def outline_frame(f, top):
    """a top worn with her trousers and boots in flat value: her figure light grey, the top's layer dark; an outer worn over
    its top (clothes_f.OUTER_OVER), the top under it a mid grey"""
    under = getattr(CF, 'OUTER_OVER', {}).get(top)
    if _bottom(top) or _shoe(top):
        # a bottom: the tee over it in the mid grey, her boots; shoes: the shorts and the tee
        c, _ = CL.compose_chars(CL.layers_of(f, [top, 'tee', 'boots' if _bottom(top) else 'shorts']))
        a = np.zeros(c.shape + (4,), np.uint8)
        a[c != '.'] = (176, 176, 176, 255)
        ch, who = CL.paint(f, [top, 'tee'])
        a[who == 'tee'] = (112, 112, 112, 255)
        a[CL.item_layer(top, f) != '.'] = (40, 40, 40, 255)
        return a
    c, _ = CL.compose_chars(CL.layers_of(f, [top] + ([under] if under else []) + ['trousers', 'boots']))
    a = np.zeros(c.shape + (4,), np.uint8)
    a[c != '.'] = (176, 176, 176, 255)
    if under:
        ch, who = CL.paint(f, [top, under])
        a[who == under] = (112, 112, 112, 255)
    il = CL.item_layer(top, f)                    # (her own skin in its layer, the crop top's waist, is not cloth)
    a[(il != '.') & ~np.isin(il, list(CF.ITEM_SLOT[top][2].get('skin', (0, 0, {}))[2]))] = (40, 40, 40, 255)
    return a


def frames(look):
    if isinstance(look, tuple):
        kind, v = look
        return [CL.today_frame(f, v) for f in CL.FACINGS] if kind == 'today' else frames(v)
    if look in ('base_r1', 'base_r2'):
        with CL.base_round(int(look[-1])):
            return [CL.look_rgba(f, []) for f in CL.FACINGS]
    return [CL.look_rgba(f, CL.LOOKS[look]) for f in CL.FACINGS]


def frames_of(items):
    return [CL.look_rgba(f, items) for f in CL.FACINGS]


def main(out, name='b1'):
    ROWS, TODAY, ALONE, OUTLINE_TOPS = batch(name)
    key = []
    if name in HIDE:
        # per item: its earlier drawing, its new one and today's, in a fixed shuffled order
        redrawn, new = BATCHES[name][0], BATCHES[name][1]
        hidden = []
        for k, i in enumerate(redrawn + new):
            n = 2 if i in redrawn else 1
            mine = [r for r in ROWS if r[1].startswith(CL.game_id(i) + '_r') or r[1].startswith(i + '_')
                    or r[1] == i][:n] if n == 2 else [r for r in ROWS if r[1] in ('%s_trousers_boots' % i,
                    '%s_%s_trousers_boots' % (i, _over(i)), 'tee_%s_boots' % i, 'tee_shorts_%s' % i)][:1]
            today = [t for t in TODAY if t[1] == mine[-1][1]][0]
            cand = [('mine', m) for m in mine] + [('today', today)]
            order = _ORDERS[k % len(_ORDERS)] if n == 2 else [(1, 0), (0, 1)][k % 2]
            for j in order:
                kind, r = cand[j]
                hidden.append(('today', r[2]) if kind == 'today' else ('look', r[1]))
                key.append('row %d: %s' % (len(hidden), 'TODAY\'s %s' % _LAB.get(i, i) if kind == 'today' else r[0]))
        ROWS = [('', h) for h in hidden]
        TODAY = []
    if name in COLD:
        _cold = lambda xs: [''] * len(xs)
        ROWS = [('', k) for _, k in ROWS]
        TODAY = [('', look, today) for _, look, today in TODAY]
    else:
        _cold = lambda xs: xs
    os.makedirs(out, exist_ok=True)
    cols = list(CL.FACINGS)
    rows = [frames(k) for _, k in ROWS]
    labels = [l for l, _ in ROWS]
    for s in (1, 4):
        CL.label_sheet(rows, labels, cols, s, tw=170).save(os.path.join(out, 'clothes_f_%dx.png' % s))
    for nm, fn in (('grey', C.grey), ('night', C.night)):
        CL.label_sheet([[fn(a) for a in r] for r in rows], labels, cols, 4, tw=170).save(
            os.path.join(out, 'clothes_f_%s_4x.png' % nm))
    # ours beside today's, per item (not when today's is hidden among ours)
    if TODAY:
        tv, tl = [], []
        for lab, look, today in TODAY:
            tv.append(frames(look) + [CL.today_frame(f, today) for f in CL.FACINGS])
            tl.append(lab)
        tcols = ['new ' + f for f in cols] + ['today ' + f for f in cols]
        for s in (1, 4):
            CL.label_sheet(tv, tl, tcols, s, tw=96).save(os.path.join(out, 'today_vs_new_%dx.png' % s))
    if key:
        with open(out.rstrip('/') + '.key.txt', 'w') as fh:
            fh.write('the key to %s (for the coordinator; not in the folder)\n' % os.path.basename(out.rstrip('/')) +
                     '\n'.join(key) + '\n')
    # the items alone over the bare base
    alone = [i for i in ALONE if i in CL.LOOKS]   # (a crop top is never worn alone: no look of its own, no sheet)
    if alone:
        CL.label_sheet([frames(i) for i in alone], _cold(['%s alone' % _LAB.get(i, i) for i in alone]), cols, 4, tw=200).save(
            os.path.join(out, 'items_4x.png'))
    # every everyday top in flat value, to be told apart by shape
    orows = [[outline_frame(f, t) for f in cols] for t in OUTLINE_TOPS]
    for s in (1, 4):
        CL.label_sheet(orows, _cold([_LAB.get(t, t) for t in OUTLINE_TOPS]), cols, s, tw=120).save(
            os.path.join(out, 'outlines_%dx.png' % s))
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
