#!/usr/bin/env python3
"""clothes.py: her bare base and clothing items (clothes_f.py) worn on her locked figure at rest, their checks, working
views and the critic folder (P1 B5).

    python3 -I clothes.py check                 the base and every item (below); exit 1 on a problem
    python3 -I clothes.py view <outdir>         working views (1x, 4x, grey, night) of the looks
    python3 -I clothes.py judge <folder> [b1|b2|b3|b4|b5|b6|b7|r10]  the critic folder (clothes_judge.py; batch b1 unless named). Write it to
                                                judge/ (gitignored) or the scratchpad
    python3 -I clothes.py night                 the night and grey value gaps of every item's first pick (nightcheck)
    python3 -I clothes.py lock <id> <round>     write the item's lock folder (locked/clothes_<id>_r<round>; never over one)

The looks are composed two ways, and the checks hold that they agree:
  - in her PAINT ORDER (as her sample pastes its parts): the base's back parts, its body, the items by depth (bottom 30,
    top 40, outer 50), the base's front arms, the items' parts over her arms (sleeves: clothes_f.ITEM_FRONT), her head
    (the bald scalp, hair_f.BALD), the items' parts over her neck (a collar up the neck: clothes_f.ITEM_NECK), her hair;
  - by DEPTH, as the game composes its layer sheets: the base layer (all its parts in paint order), then each item's
    layer, then the hair. An item's layer is what of its drawing survives in the paint order (pre-occlusion by her front
    arms, her head and her hair, never by another garment; a part over her neck lies over her head's neck, under her hair).
Her own sample pieces are shown in the views WHOLE (as her parts draw them under the apron: sample_whole), split by
letter (sheet.assign) from her locked idle frame composed without the apron. Nothing here draws a pixel.

The checks:
  - letters: the base only her skin 1-4, the underclothes 5-8, the outline and her face's letters; an item only its own
    slot's letters and the outline (no soft alpha: every pixel a letter), and every letter of its palette keyed in one of
    its slots (a trim ramp is its own slot, 'top2');
  - the 0 px condition (P1_ROLLOUT §2): the base layer under her six sample pieces, as sheet.py splits her locked idle
    frame 0 into layers, composed by depth, gives that locked frame, 0 px, in every facing;
  - every part and item in her body box (the bounding box of her locked idle frame 0 in that facing);
  - the depth composition equals the paint order for every look of the base and the items, 0 px;
  - every look (the base alone; each item alone; the items together; the tank with her trousers and boots; the shorts
    with her blouse and boots) passes core.lint (no fill pixel open to the outside; the base and these items with the
    outline on EVERY edge, as skin always keeps its outline, her locked pixels and pieces by the sample's own rule), has
    no gap (an empty pixel enclosed by an item within 2 px on all four sides) and no doubled outline (a line of two or
    more pairs of an item's outline beside the base body's outline, with fill behind each);
  - modesty (STANDARD §2b): in a look with a top and a bottom, no underclothes pixel shows; with a top, no camisole
    pixel shows above the waistband; with a bottom, no underwear pixel shows below it; a one-piece (clothes_f.ONE_PIECE:
    the dress, the nightgown) is both;
  - the hem (check_hem): under a dress's, skirt's or nightgown's hem two separate legs, and the hem past both legs'
    outlines (the cloth stands off the legs: not a stake);
  - the base never past her own pieces: in a look with her trousers, blouse or boots, no base fill (skin or underclothes,
    her locked pixels left out) shows within 2 px of the piece in its own rows (her locked silhouette has the apron, so
    a base inside it can still poke out of a trouser leg);
  - the keyed regions (clothes_f.REGIONS) mark skin only, and every region is present in every facing;
  - night (STANDARD §3, §9; CLOTHES2's night rule): each item's median moonlit luma is 0.08 or more from her skin's, and
    from her hair's where they touch (or a lit edge along it); the bare base's underclothes, their light end (90th
    percentile), 0.15 or more under her skin's median (two steps; base_night);
  - the item locks (ITEM_LOCKS, check_item_locks): each locked item's drawing, data and palette as locked, 0 px, and its
    composed look the same wherever the item shows (a redrawn base may change what shows around it).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import sample as SM
import sheet as SH
import grids_f as F
import hair as HR
import hair_f as HF
import clothes_f as CF

B = 'f'
FACINGS = 'SENW'
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
TODAY = os.path.join(ROOT, 'spr', 'lpc', 'pl')
TODAY_ROW = {'N': 8, 'W': 9, 'S': 10, 'E': 11}
UNDER = set(CF.UNDER)
SKIN = set('1234')
FACE = set('wgijpb')
BASE_LETTERS = {'o'} | SKIN | UNDER | FACE
Z = {'base': 10, 'shoes': 20, 'bottom': 30, 'top': 40, 'outer': 50, 'hair': 65}
WAIST = {'S': 46, 'E': 46, 'N': 46, 'W': 46}        # the underwear's waistband row: the camisole above, the underwear below


# ---- which base round is drawn (the current one; round 1's only for the critic's context, base_round)
CUR = {'base': CF.BASE, 'under': CF.UNDER}


class base_round:
    """with base_round(1): ... composes every look over round 1's base (clothes_f.BASE_R1, UNDER_R1); 2 round 2's"""
    def __init__(self, r):
        self.r = r

    def __enter__(self):
        self.old = dict(CUR)
        CUR.update({1: {'base': CF.BASE_R1, 'under': CF.UNDER_R1}, 2: {'base': CF.BASE_R2, 'under': CF.UNDER_R2}}.get(
            self.r, {'base': CF.BASE, 'under': CF.UNDER}))

    def __exit__(self, *a):
        CUR.update(self.old)


# ---- palettes
def base_pal():
    p = dict(C.PAL[B])
    p.update(CUR['under'])
    return p


def item_pal(iid):
    p = {'o': C.OUTLINE}
    p.update(CF.ITEM_PAL[iid])
    return p


def item_z(iid):
    return Z[CF.ITEM_SLOT[iid][0]]


# ---- the base
def base_parts(f):
    """[(name, rows, x0, y0)] in her paint order: back, body, front, head"""
    d = CUR['base'][f]
    out = [('back%d' % i, C.part(r), x, y) for i, (x, y, r) in enumerate(d['back'])]
    x, y, r = d['body']
    out.append(('body', C.part(r), x, y))
    out += [('front%d' % i, C.part(r), x, y) for i, (x, y, r) in enumerate(d['front'])]
    x, y, r = HF.BALD[f]
    out.append(('head', C.part(r), x, y))
    return out


def base_chars(f):
    return C.compose([(r, x, y) for _, r, x, y in base_parts(f)])


def base_owner(f):
    """which base part each pixel of the base layer came from (its name, '' where empty)"""
    ch = np.full((C.FH, C.FW), '.', dtype='<U1')
    own = np.full((C.FH, C.FW), '', dtype='<U8')
    for name, rows, x0, y0 in base_parts(f):
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                y, x = y0 + j, x0 + i
                if c == '.' or not (0 <= y < C.FH and 0 <= x < C.FW):
                    continue
                if c == ',':
                    ch[y, x], own[y, x] = '.', ''
                else:
                    ch[y, x], own[y, x] = c, name
    return ch, own


def regions(f):
    """the keyed regions: {region: bool mask} over the base layer's skin pixels"""
    ch, own = base_owner(f)
    out = {}
    for reg, spans in CF.REGIONS[f].items():
        m = np.zeros(ch.shape, bool)
        for part, y0, y1 in spans:
            band = np.zeros(ch.shape, bool)
            band[y0:y1] = True
            m |= band & (own == part) & np.isin(ch, list(SKIN))
        out[reg] = m
    return out


# ---- the items
def item_part(iid, f):
    x0, y0, rows = CF.ITEMS[iid][f]
    return C.part(rows), x0, y0


def item_front(iid, f):
    """the item's parts over her front arms (sleeves: clothes_f.ITEM_FRONT), [(rows, x0, y0)], painted after the base's
    front arms and before her head"""
    return [(C.part(r), x, y) for x, y, r in getattr(CF, 'ITEM_FRONT', {}).get(iid, {}).get(f, [])]


def item_neck(iid, f):
    """the item's parts over her neck (clothes_f.ITEM_NECK: a collar standing up the neck, a hood bunched at the nape),
    [(rows, x0, y0)], painted after her head (her locked neck under the jaw) and before her hair. The game draws the item's
    layer over the base's, so cloth in front of the neck covers it; the jaw and the hair stay over it"""
    return [(C.part(r), x, y) for x, y, r in getattr(CF, 'ITEM_NECK', {}).get(iid, {}).get(f, [])]


def item_parts(iid, f):
    """every part of the item's drawing in a facing: the body, the parts over her arms, the parts over her neck"""
    return [item_part(iid, f)] + item_front(iid, f) + item_neck(iid, f)


def hair_part(f):
    return HR.bob(f)


def paint(f, items, hair=True):
    """a look in her paint order -> (chars, which layer each pixel shows: 'base', an item id or 'hair')"""
    parts = base_parts(f)
    seq = [(p, 'base') for p in parts if not p[0].startswith(('front', 'head'))]
    for iid in sorted(items, key=item_z):
        r, x, y = item_part(iid, f)
        seq.append((('item', r, x, y), iid))
    seq += [(p, 'base') for p in parts if p[0].startswith('front')]
    for iid in sorted(items, key=item_z):
        seq += [(('item', r, x, y), iid) for r, x, y in item_front(iid, f)]
    seq += [(p, 'base') for p in parts if p[0].startswith('head')]
    for iid in sorted(items, key=item_z):
        seq += [(('item', r, x, y), iid) for r, x, y in item_neck(iid, f)]
    if hair:
        r, x, y = hair_part(f)
        seq.append((('hair', r, x, y), 'hair'))
    ch = np.full((C.FH, C.FW), '.', dtype='<U1')
    who = np.full((C.FH, C.FW), '', dtype='<U16')
    for (_, rows, x0, y0), lay in seq:
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                y, x = y0 + j, x0 + i
                if c == '.' or not (0 <= y < C.FH and 0 <= x < C.FW):
                    continue
                ch[y, x], who[y, x] = c, lay
    return ch, who


def item_layer(iid, f):
    """the item's sheet layer at rest: its pixels that show in the paint order over the base and her hair (pre-occluded
    by her front arms, her head and her hair, never by another garment)"""
    ch, who = paint(f, [iid])
    return np.where(who == iid, ch, '.')


def hair_layer(f):
    r, x, y = hair_part(f)
    return C.compose([(r, x, y)])


# ---- her sample pieces, whole (her parts without the apron), split by letter as sheet.py splits
def sample_whole(f):
    """{layer: chars} of her locked idle frame 0 composed WITHOUT her apron (her parts as they lie under it), split by
    letter (sheet.assign): her blouse, her trousers and her boots whole"""
    lay = SM.idle_rest(B, f)
    ap = [C.part(getattr(F, nm)[2]) for nm in ('APRON_' + f, 'APRON_%s_PANEL' % f) if getattr(F, nm, None)]
    keep = [l for l in lay if l[0] not in ap]
    ch, own = SH.compose_owned(keep)
    L = SH.assign(ch, own, B, {i: None for i in range(len(keep))})
    return {k: np.where(L == k, ch, '.') for k in ('top', 'bottom', 'shoes', 'base', 'hair')}


def sample_split(f):
    """{layer: chars} of her locked idle frame 0 as sheet.py splits it (her six pieces and the base), and the frame"""
    name = 'idle_' + f
    frames = SM.frames(B)
    specs = {n: t for n, c, t in SH.frame_specs(B)}
    ch, L = SH.split_frame(B, name, frames[name], specs[name])
    keys = {k: SH.key_drawing(B, p) for k, p in SH.head_key_parts(B).items() if k == f}
    table = {name: (f, 0, 0)}
    out = SH.frame_layer_chars(B, name, ch, L, keys, table)
    return out, ch


_LOCKED = {}


def locked_base(f):
    """the pixels her locked idle frame 0 shows of the base layer (her face, neck and hands, as locked)"""
    if f not in _LOCKED:
        split, _ = sample_split(f)
        _LOCKED[f] = split['base'] != '.'
    return _LOCKED[f]


# ---- composing by depth, as RGBA (each layer in its own palette)
SAMPLE_PAL = C.PAL[B]


def layers_of(f, look):
    """a look -> [(z, chars, palette)]: look is a list of names: item ids (clothes_f.ITEMS) or 'trousers', 'blouse',
    'boots' (her sample pieces, whole); the base and her bob are always there"""
    out = [(10, base_chars(f), base_pal())]
    whole = None
    for n in look:
        if n in CF.ITEMS:
            out.append((item_z(n), item_layer(n, f), item_pal(n)))
        else:
            whole = whole or sample_whole(f)
            k = {'trousers': 'bottom', 'blouse': 'top', 'boots': 'shoes'}[n]
            out.append((Z[k], whole[k], SAMPLE_PAL))
    out.append((65, hair_layer(f), SAMPLE_PAL))
    return sorted(out, key=lambda t: t[0])


def compose_rgba(layers):
    a = np.zeros((C.FH, C.FW, 4), np.uint8)
    for _, ch, pal in layers:
        r = C.render(ch, pal)
        o = r[..., 3] > 0
        a[o] = r[o]
    return a


def compose_chars(layers):
    """the letters of the composed look (for the lint: a letter's role, not its colour)"""
    c = np.full((C.FH, C.FW), '.', dtype='<U1')
    src = np.full((C.FH, C.FW), -1, int)
    for i, (_, ch, _) in enumerate(layers):
        m = ch != '.'
        c[m] = ch[m]
        src[m] = i
    return c, src


def look_rgba(f, look):
    return compose_rgba(layers_of(f, look))


def today_frame(f, items):
    """today's same items worn at rest (the shipped 1x sheets, read only): pl_base under the given layers, idle frame 0"""
    r = TODAY_ROW[f]
    base = Image.open(os.path.join(TODAY, 'pl_base.png')).convert('RGBA').crop((0, r * 64, 48, r * 64 + 64))
    for it in items:
        im = Image.open(os.path.join(TODAY, it + '.png')).convert('RGBA').crop((0, r * 64, 48, r * 64 + 64))
        base.alpha_composite(im)
    return np.array(base)


# ---- checks
def body_box(f):
    lk = np.array(Image.open(SH.lock_png(f, 'idle_' + f)).convert('RGBA'))
    ys, xs = np.nonzero(lk[..., 3])
    return xs.min(), ys.min(), xs.max(), ys.max()


def in_box(ch, box):
    ys, xs = np.nonzero(ch != '.')
    x0, y0, x1, y1 = box
    return not len(xs) or (xs.min() >= x0 and xs.max() <= x1 and ys.min() >= y0 and ys.max() <= y1)


def check_letters(f):
    bad = 0
    b = base_chars(f)
    extra = set(np.unique(b)) - {'.'} - BASE_LETTERS
    if extra:
        print('base', f, 'letters outside the base', sorted(extra))
        bad += 1
    for iid in CF.ITEMS:
        if f not in CF.ITEMS[iid]:
            continue
        own = set(''.join(''.join(r) for r, x, y in item_parts(iid, f))) - {'.'}
        if own - set(CF.ITEM_PAL[iid]) - {'o'}:
            print(iid, f, 'letters not its own', sorted(own - set(CF.ITEM_PAL[iid]) - {'o'}))
            bad += 1
        # every letter of its palette keyed in one of its slots (a trim ramp is its own slot, 'top2', as her blouse's)
        keyed = set().union(*(set(v[2]) for v in CF.ITEM_SLOT[iid][2].values()))
        if set(CF.ITEM_PAL[iid]) - keyed:
            print(iid, 'palette letters keyed in no slot', sorted(set(CF.ITEM_PAL[iid]) - keyed))
            bad += 1
    return bad


def check_zero(f):
    """the base layer under her six sample pieces (sheet.py's split of her locked idle frame 0), by depth == the lock"""
    split, truth = sample_split(f)
    c = base_chars(f).copy()
    for L in sorted((k for k in split if k != 'base'), key=lambda k: SH.Z[k]):
        m = split[L] != '.'
        c[m] = split[L][m]
    n = int((c != truth).sum())
    if n:
        ys, xs = np.nonzero(c != truth)
        print('base', f, '+ her six pieces against her locked idle frame 0: %d px different' % n,
              [(int(x), int(y), str(c[y, x]), str(truth[y, x])) for y, x in zip(ys, xs)][:14])
    # the same through PNGs: rendered, against the locked PNG itself
    lk = np.array(Image.open(SH.lock_png(f, 'idle_' + f)).convert('RGBA'))
    a = C.render(c, base_pal())
    m = (a != lk).any(-1)
    if m.sum() and not n:
        print('base', f, 'renders %d px off the locked PNG' % int(m.sum()))
    return n or int(m.sum())


LOOKS = {
    'base': [],
    'tank': ['tank'],
    'shorts': ['shorts'],
    'tank_shorts': ['tank', 'shorts'],
    'tank_shorts_boots': ['tank', 'shorts', 'boots'],
    'tank_trousers_boots': ['tank', 'trousers', 'boots'],
    'shorts_blouse_boots': ['shorts', 'blouse', 'boots'],
    # round 3: the dress, the skirt and the nightgown (and the skirt as the critic sees it, with her blouse and boots)
    'dress': ['dress'],
    'dress_boots': ['dress', 'boots'],
    'skirt': ['skirt'],
    'skirt_blouse_boots': ['skirt', 'blouse', 'boots'],
    'tank_skirt_boots': ['tank', 'skirt', 'boots'],
    'nightgown': ['nightgown'],
    # round 4: the dress and the nightgown redrawn; round 3's kept as the critic's context
    'dress_r3': ['dress_r3'],
    'nightgown_r3': ['nightgown_r3'],
    # round 4's lock polish of the skirt (clothes_f.POLISH), alone and as the critic sees the skirt
    'skirt_p': ['skirt_p'],
    'skirt_p_blouse_boots': ['skirt_p', 'blouse', 'boots'],
    # round 5: the nightgown redrawn (round 4's kept as the critic's context); the four everyday tops, alone over the bare
    # base and as the critic sees them, with her trousers and boots
    'nightgown_r4': ['nightgown_r4'],
    'tee': ['tee'],
    'tee_trousers_boots': ['tee', 'trousers', 'boots'],
    'longtee': ['longtee'],
    'longtee_trousers_boots': ['longtee', 'trousers', 'boots'],
    'shirt': ['shirt'],
    'shirt_trousers_boots': ['shirt', 'trousers', 'boots'],
    'sweater': ['sweater'],
    'sweater_trousers_boots': ['sweater', 'trousers', 'boots'],
    'tee_shorts_boots': ['tee', 'shorts', 'boots'],
    'sweater_skirt_boots': ['sweater', 'skirt', 'boots'],
    # round 6: six new everyday tops, alone over the bare base and as the critic sees them, with her trousers and boots
    'turtleneck': ['turtleneck'],
    'turtleneck_trousers_boots': ['turtleneck', 'trousers', 'boots'],
    'hoodie': ['hoodie'],
    'hoodie_trousers_boots': ['hoodie', 'trousers', 'boots'],
    'polo': ['polo'],
    'polo_trousers_boots': ['polo', 'trousers', 'boots'],
    'raglan': ['raglan'],
    'raglan_trousers_boots': ['raglan', 'trousers', 'boots'],
    'western': ['western'],
    'western_trousers_boots': ['western', 'trousers', 'boots'],
    'uniform': ['uniform'],
    'uniform_trousers_boots': ['uniform', 'trousers', 'boots'],
    # round 7: the five redrawn; round 6's drawings kept as the critic's context
    'turtleneck_r6_trousers_boots': ['turtleneck_r6', 'trousers', 'boots'],
    'polo_r6_trousers_boots': ['polo_r6', 'trousers', 'boots'],
    'raglan_r6_trousers_boots': ['raglan_r6', 'trousers', 'boots'],
    'western_r6_trousers_boots': ['western_r6', 'trousers', 'boots'],
    'uniform_r6_trousers_boots': ['uniform_r6', 'trousers', 'boots'],
    # round 8: the polo, the raglan and the western redrawn (round 7's kept as the critic's context); three new tops, the
    # blouse ('blousetop': 'blouse' in a look is her own sample blouse) and the pinafore with her trousers and boots, the
    # robe alone over the bare base (it reaches her shins)
    'polo_r7_trousers_boots': ['polo_r7', 'trousers', 'boots'],
    'raglan_r7_trousers_boots': ['raglan_r7', 'trousers', 'boots'],
    'western_r7_trousers_boots': ['western_r7', 'trousers', 'boots'],
    'blousetop': ['blousetop'],
    'blousetop_trousers_boots': ['blousetop', 'trousers', 'boots'],
    'pinafore': ['pinafore'],
    'pinafore_trousers_boots': ['pinafore', 'trousers', 'boots'],
    'robe': ['robe'],
    # round 9: the western and the blouse redrawn (round 8's kept as the critic's context); three new OUTERWEAR items, each
    # worn over its top (clothes_f.OUTER_OVER: the apron and the cardigan the tee, the vest the long tee) with her trousers and boots, and alone over the bare base
    'western_r8_trousers_boots': ['western_r8', 'trousers', 'boots'],
    'blousetop_r8_trousers_boots': ['blousetop_r8', 'trousers', 'boots'],
    'apronwear': ['apronwear'],
    'apronwear_tee_trousers_boots': ['apronwear', 'tee', 'trousers', 'boots'],
    'cardigan': ['cardigan'],
    'cardigan_tee_trousers_boots': ['cardigan', 'tee', 'trousers', 'boots'],
    'vest': ['vest'],
    'vest_longtee_trousers_boots': ['vest', 'longtee', 'trousers', 'boots'],
    # round 10: the apron (now over the long tee), the cardigan and the vest redrawn (round 9's kept as the critic's
    # context, each over its round 9 top); three new outerwear items over their tops
    'apron_r9_tee_trousers_boots': ['apron_r9', 'tee', 'trousers', 'boots'],
    'cardigan_r9_tee_trousers_boots': ['cardigan_r9', 'tee', 'trousers', 'boots'],
    'vest_r9_longtee_trousers_boots': ['vest_r9', 'longtee', 'trousers', 'boots'],
    'apronwear_longtee_trousers_boots': ['apronwear', 'longtee', 'trousers', 'boots'],
    'jacket': ['jacket'],
    'jacket_tee_trousers_boots': ['jacket', 'tee', 'trousers', 'boots'],
    'barncoat': ['barncoat'],
    'barncoat_tee_trousers_boots': ['barncoat', 'tee', 'trousers', 'boots'],
    'overalls': ['overalls'],
    'overalls_longtee_trousers_boots': ['overalls', 'longtee', 'trousers', 'boots'],
}
# batch b1 (breadth before depth): the maker's coats with no new drawing yet, each alone and over the top it is drawn for
B1 = ['puffer', 'peacoat', 'shawl', 'openshirt', 'trench', 'raincoat']
for _i in B1:
    LOOKS[_i] = [_i]
    LOOKS['%s_%s_trousers_boots' % (_i, CF.OUTER_OVER[_i])] = [_i, CF.OUTER_OVER[_i], 'trousers', 'boots']
# round 1's puffer and shawl, the critics' context for their round 2
for _i in ('puffer_r1', 'shawl_r1'):
    LOOKS['%s_%s_trousers_boots' % (_i, CF.OUTER_OVER[_i])] = [_i, CF.OUTER_OVER[_i], 'trousers', 'boots']
# batch b3: the low-cut top and its cleavage option, alone and with her trousers and boots
B3_TOPS = ['lowcut', 'lowcut_cl']
for _i in B3_TOPS:
    LOOKS[_i] = [_i]
    LOOKS['%s_trousers_boots' % _i] = [_i, 'trousers', 'boots']
# batch b3's long coat, alone and over the tee (clothes_f.OUTER_OVER)
LOOKS['longcoat'] = ['longcoat']
LOOKS['longcoat_tee_trousers_boots'] = ['longcoat', 'tee', 'trousers', 'boots']
# batch b4: three bottoms, alone and with the tee and her boots
B4_BOTTOMS = ['worktrousers', 'longskirt', 'miniskirt']
for _i in B4_BOTTOMS:
    LOOKS[_i] = [_i]
    LOOKS['tee_%s_boots' % _i] = ['tee', _i, 'boots']
# batch b5: two more bottoms, the same way
B5_BOTTOMS = ['pleated', 'shortshorts']
for _i in B5_BOTTOMS:
    LOOKS[_i] = [_i]
    LOOKS['tee_%s_boots' % _i] = ['tee', _i, 'boots']
# batch b6: her shoes (slot 'shoes', under every bottom), alone, with the tee and the shorts, and under the jeans
B6_SHOES = ['shoes', 'sneakers', 'wellies']
for _i in B6_SHOES:
    LOOKS[_i] = [_i]
    LOOKS['tee_shorts_%s' % _i] = ['tee', 'shorts', _i]
    LOOKS['tee_worktrousers_%s' % _i] = ['tee', 'worktrousers', _i]
# batch b7: the crop top, always over a bottom (alone the game never shows it): with her trousers, the jeans, the short shorts, a skirt
LOOKS['crop_trousers_boots'] = ['crop', 'trousers', 'boots']
for _i in ('worktrousers', 'shortshorts', 'shorts', 'longskirt', 'pleated', 'miniskirt', 'skirt'):
    LOOKS['crop_%s_boots' % _i] = ['crop', _i, 'boots']
# the items with a hem over bare legs: the legs must part from it cleanly (check_hem)
HEMMED = ('dress', 'skirt', 'nightgown', 'dress_r3', 'nightgown_r3', 'skirt_p', 'nightgown_r4', 'pinafore', 'robe',
          'trench', 'raincoat', 'longcoat', 'longskirt', 'miniskirt', 'pleated')


def gaps(c, m):
    """empty pixels inside a garment's own silhouette: with the garment (mask m) on both sides in the row AND in the
    column, and beside it"""
    H, W = c.shape
    out = []
    for y in range(H):
        for x in range(W):
            if c[y, x] != '.':
                continue
            # enclosed: the garment within 2 px on all four sides (the background between her arm and her waist, or
            # between her legs, is open on at least one side)
            if not (m[y, max(0, x - 2):x].any() and m[y, x + 1:x + 3].any() and m[max(0, y - 2):y, x].any() and
                    m[y + 1:y + 3, x].any()):
                continue
            if any(0 <= y + dy < H and 0 <= x + dx < W and m[y + dy, x + dx]
                   for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1))):
                out.append((x, y))
    return out


_BARE_GAPS = {}


def bare_gaps(f):
    """the empty pixels her bare figure (the base and her bob) encloses itself, as gaps() finds them"""
    if f not in _BARE_GAPS:
        c, _ = compose_chars(layers_of(f, []))
        _BARE_GAPS[f] = set(gaps(c, c != '.'))
    return _BARE_GAPS[f]


def check_look(f, name, look):
    bad = 0
    layers = layers_of(f, look)
    c, src = compose_chars(layers)
    # the lint: her own pieces keep the sample's rule (a lit edge may be a deep step, core.EDGE_OK); the base and these
    # items keep the outline on every edge (skin always keeps the dark outline, STANDARD §4)
    # (her locked pixels, the hands and the face, keep the sample's rule: they are hers as locked)
    ours = (src == 0) | np.isin(src, [i for i, (z, ch, pal) in enumerate(layers) if pal is not SAMPLE_PAL])
    ours &= ~locked_base(f)
    pr = [p for p in C.lint(c) if not ours[p[2], p[1]]] + \
        [p for p in C.lint(c, edge_ok={'o'}) if ours[p[2], p[1]]]
    if pr:
        print(f, name, 'fill open to the outside', [(x, y, ch) for _, x, y, ch in pr][:12])
        bad += 1
    # gaps: inside one of these items (her own sample pieces are judged as locked)
    garm = (src > 0) & (src < len(layers) - 1)
    mine = np.zeros(c.shape, bool)
    for i, (z, ch, pal) in enumerate(layers):
        if 0 < i < len(layers) - 1 and pal is not SAMPLE_PAL:
            mine |= src == i
    g = gaps(c, mine)
    # a fitted garment may bare her own silhouette's gaps (round 6: the bare base's own empty pixel between her waist and
    # her hanging arm, enclosed in the bare look too): those are her figure's, not a hole in the garment
    g = [p for p in g if p not in bare_gaps(f)]
    if g:
        print(f, name, 'gaps', g[:10])
        bad += 1
    # doubled outline: a garment outline pixel beside an outline pixel of the base's body (her arms and head are their
    # own forms, outlined apart from what they lie beside), with fill behind each: a 2 px dark line
    dbl = []
    _, bown = base_owner(f)
    for y, x in zip(*np.nonzero(garm & (c == 'o'))):
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            yy, xx = y + dy, x + dx
            # two dark pixels side by side make a doubled line only between two fills: the garment's fill on the far
            # side of its outline and the base's fill on the far side of the base's (a line meeting a line is a join)
            fy, fx, by, bx = y - dy, x - dx, yy + dy, xx + dx
            if 0 <= yy < C.FH and 0 <= xx < C.FW and src[yy, xx] == 0 and c[yy, xx] == 'o' and \
                    bown[yy, xx] == 'body' and 0 <= fy < C.FH and 0 <= fx < C.FW and 0 <= by < C.FH and 0 <= bx < C.FW and \
                    garm[fy, fx] and c[fy, fx] != 'o' and src[by, bx] == 0 and c[by, bx] not in ('o', '.') and \
                    not allowed_double(f, name, (x, y, xx, yy)):
                dbl.append((int(x), int(y), int(xx), int(yy)))
    # a doubled LINE: two such pairs side by side along it (a corner or a join makes one pair)
    pairs = set(dbl)
    dbl = [d for d in dbl if any((d[0] + a, d[1] + b, d[2] + a, d[3] + b) in pairs
                                 for a, b in (((0, 1), (0, -1)) if d[0] != d[2] else ((1, 0), (-1, 0))))]
    if dbl:
        print(f, name, 'doubled outline (garment o beside base o, inside the figure)', dbl[:10])
        bad += 1
    # modesty
    one = getattr(CF, 'ONE_PIECE', set())
    tops = [n for n in look if n == 'blouse' or (n in CF.ITEMS and CF.ITEM_SLOT[n][0] == 'top')]
    bots = [n for n in look if n == 'trousers' or (n in CF.ITEMS and CF.ITEM_SLOT[n][0] == 'bottom') or n in one]
    shows = (src == 0) & np.isin(c, list(UNDER))
    rows = np.arange(C.FH)[:, None] * np.ones((1, C.FW), int)
    if tops and (shows & (rows < WAIST[f])).any():
        ys, xs = np.nonzero(shows & (rows < WAIST[f]))
        print(f, name, 'MODESTY: the camisole shows past the top at', list(zip(xs.tolist(), ys.tolist()))[:8])
        bad += 1
    if bots and (shows & (rows >= WAIST[f])).any():
        ys, xs = np.nonzero(shows & (rows >= WAIST[f]))
        print(f, name, 'MODESTY: the underwear shows past the bottom at', list(zip(xs.tolist(), ys.tolist()))[:8])
        bad += 1
    if tops and bots and shows.any():
        print(f, name, 'MODESTY: underclothes show in a dressed look')
        bad += 1
    # the base never pokes out of her own pieces: no base fill (skin or underclothes; her locked pixels and the outline
    # left out) shows within 2 px of a whole piece in its own rows (round 2's first side-on knee lay inside her locked
    # silhouette, which has the apron, and poked a px out past her trouser leg's front)
    whole = None
    for n in look:
        if n in CF.ITEMS:
            continue
        whole = whole or sample_whole(f)
        m = whole[{'trousers': 'bottom', 'blouse': 'top', 'boots': 'shoes'}[n]] != '.'
        m = m | np.roll(m, 1, 1) | np.roll(m, -1, 1) | np.roll(m, 2, 1) | np.roll(m, -2, 1)     # its rows, 2 px each side
        out = []
        for y, x in zip(*np.nonzero(m)):
            if src[y, x] == 0 and c[y, x] not in ('o', '.') and not locked_base(f)[y, x]:
                out.append((int(x), int(y), str(c[y, x])))
        if out:
            print(f, name, 'the base shows inside her %s' % n, out[:10])
            bad += 1
    bad += check_hem(f, name, look, c, src, layers)
    return bad


def check_hem(f, name, look, c, src, layers):
    """a hemmed item (HEMMED) parts from the legs cleanly: in the first row under its hem two separate runs of leg (her
    bare skin, or her boots), never one block (a stake), and the hem standing past both legs' outlines by 1 px or more
    each side (the cloth stands off the legs)"""
    bad = 0
    for n in look:
        if n not in HEMMED:
            continue
        lay = item_layer(n, f) != '.'
        ys, xs = np.nonzero(lay)
        yh = ys.max()
        row = c[yh + 1]
        leg = [(x) for x in range(C.FW) if src[yh + 1, x] >= 0 and row[x] not in ('o', '.') and not
               (src[yh + 1, x] > 0 and layers[src[yh + 1, x]][2] is not SAMPLE_PAL and layers[src[yh + 1, x]][1][yh + 1, x] != '.'
                and n == [k for k in look][0] and False)]
        runs = []
        for x in leg:
            if runs and x == runs[-1][1] + 1:
                runs[-1][1] = x
            else:
                runs.append([x, x])
        hx = np.nonzero(lay[yh - 1:yh + 1].any(0))[0]       # a hem that rounds up at its sides: its last two rows
        figure = np.nonzero(row != '.')[0]
        ok = len(runs) >= 2 and hx.min() < figure.min() and hx.max() > figure.max()
        if not ok:
            print(f, name, 'HEM: under the %s\'s hem (row %d) the legs: %d runs %s, the hem x%d-%d, the legs and their '
                  'outline x%d-%d' % (n, yh, len(runs), runs, hx.min(), hx.max(), figure.min(), figure.max()))
            bad += 1
    return bad


# pairs a look may legitimately draw two dark pixels side by side inside the figure (none yet)
ALLOWED_DOUBLE = {}


def allowed_double(f, name, d):
    return d in ALLOWED_DOUBLE.get((f, name), ())


def check_paint_equals_depth(f):
    bad = 0
    for name, look in LOOKS.items():
        mine = [n for n in look if n in CF.ITEMS]
        if len(mine) != len(look):
            continue
        ch, who = paint(f, mine)
        # the paint order rendered in each pixel's own layer's palette
        pa = np.zeros((C.FH, C.FW, 4), np.uint8)
        for lay, pal in [('base', base_pal()), ('hair', SAMPLE_PAL)] + [(i, item_pal(i)) for i in mine]:
            m = who == lay
            r = C.render(np.where(m, ch, '.'), pal)
            pa[m] = r[m]
        d = look_rgba(f, mine)
        n = int((pa != d).any(-1).sum())
        if n:
            print(f, name, 'depth composition against the paint order: %d px different' % n)
            bad += 1
    return bad


def check_regions(f):
    bad = 0
    R = regions(f)
    for reg in ('hand', 'wrist', 'knee', 'shin', 'ankle'):
        if reg not in R or not R[reg].any():
            print(f, 'region', reg, 'missing')
            bad += 1
    allm = np.zeros((C.FH, C.FW), int)
    for m in R.values():
        allm += m
    if (allm > 1).any():
        print(f, 'regions overlap at', [(int(x), int(y)) for y, x in zip(*np.nonzero(allm > 1))][:8])
        bad += 1
    return bad


def check_box(f):
    bad = 0
    box = body_box(f)
    if not in_box(base_chars(f), box):
        print('base', f, 'outside her body box', box)
        bad += 1
    for iid in CF.ITEMS:
        if f in CF.ITEMS[iid]:
            if not in_box(C.compose(item_parts(iid, f)), box):
                print(iid, f, 'outside her body box', box)
                bad += 1
    return bad


def check():
    bad = 0
    for f in FACINGS:
        if f not in CF.BASE:
            print(f, 'not drawn yet')
            bad += 1
            continue
        b = check_letters(f) + check_box(f)
        z = check_zero(f)
        if not z:
            print('base %s + her six pieces (sheet.py split, by depth) = her locked idle frame 0: 0 px' % f)
        b += bool(z)
        b += check_paint_equals_depth(f)
        for name, look in LOOKS.items():
            if all(n not in CF.ITEMS or f in CF.ITEMS[n] for n in look):
                b += check_look(f, name, look)
        b += check_regions(f)
        if not b:
            print('%s: letters, box, depth = paint order, %d looks lint clean (no gap, no doubled outline, modest, the '
                  'base never past her own pieces), regions' % (f, len(LOOKS)))
        bad += b
    bad += nightcheck(quiet=True)
    bad += check_item_locks()
    return bad


# ---- the item locks. An item that passes is locked AT REST as its DRAWING (clothes_f.ITEMS[<id>], every facing), in a
# folder modelled on the tool locks (sheet.TOOL_LOCKS): locked/clothes_<id>_r<round>/ holds
#   item.json                       the item's data: its slot, sheet, depth and step keys, its first-pick palette, and per
#                                   facing its origin and rows (the letters as typed)
#   f_clothes_<id>_<F>.png          the drawing alone in its first picks, at its place in the 48x64 frame
#   f_clothes_<id>_look_<F>.png     its composed look (by depth, as the views and the critic folder) over the base, with
#                                   her other pieces (LOCK_LOOK) and her bob
# check_item_locks() holds the drawing, its data and its palette at 0 px. The base under it may change (round 2 redraws
# it), so the look may differ AROUND the item, never on it: every pixel where the item shows now must be as locked.
# P1 B5 round 1: the TANK (at rest) passed under the same-round rule (critic A 6.0 against the best hidden top 6.0, critic
# B 6.0 against 5.5; nothing BLOCKING; both beat today's) and the SHORTS (at rest) passed (A 5.5 against 5.5, B 6.0
# against 5.0; nothing BLOCKING; both beat today's); a fresh render matched judge/her_clothes_r1, every file 0 px. Locked
# at round 1. The bare base did not pass (BLOCKING in both) and is redrawn in round 2.
# Round 2: both critics scored the lock polish BETTER (tank 6.5 against 6.0, shorts 6.0 against 5.5, in both); adopted
# and locked again at round 2 (clothes_tank_r2, clothes_shorts_r2) after the adopted drawings rendered judge/her_clothes_r2's
# polish sheets 0 px. The look of a lock is composed with the lock's own drawing in the item's place (lock_look).
# Round 3: the shorts' side-on far-cuff tick (critic B) fixed as a pixel fix on the locked drawing and locked again
# (clothes_shorts_r3; clothes_f._SHORTS_R3_E, _W); round 2's drawing is 'shorts_r2'.
# Round 3's verdict: the SKIRT (at rest) passed under the same-round rule (critic A 5.5 against the best hidden skirt 6.0,
# critic B 6.0 against 6.0; nothing BLOCKING; both beat today's); a fresh render matched judge/her_clothes_r3, every file
# 0 px. Locked at round 3 (clothes_skirt_r3), its look as the critics saw it: with her blouse and boots.
# Round 4's verdict: the DRESS (at rest) passed under the same-round rule (critic A 6.0 against the best hidden dress 6.5,
# critic B 6.5 against 7.0; nothing BLOCKING; both beat today's); a fresh render matched judge/her_clothes_r4, every file
# 0 px. Locked at round 4 (clothes_dress_r4), its look as the critics saw it on the main sheet: alone over the bare base.
# Its trim ramp (top2) is recorded as keys2.
# Round 5's verdict: ALL FIVE passed under the same-round rule (within 0.5 of the best piece of their kind in both
# critiques: tops A best 6.0, B best 6.5; dresses for the nightgown A best 6.5, B best 7.5; nothing BLOCKING; all beat
# today's): the NIGHTGOWN (A 6.0, B 7.0), the TEE (6.0, 6.5), the LONG TEE (5.5, 6.0), the SHIRT (5.5, 6.0) and the SWEATER
# (6.0, 6.0); a fresh render matched judge/her_clothes_r5, every file 0 px. Locked at round 5, each look as the critics
# saw it on the main sheet: the nightgown alone over the bare base, the four tops with her trousers and boots.
# Round 6's verdict: the HOODIE (at rest) passed under the same-round rule (critic A 6.5 against the best hidden top 7.0,
# critic B 6.5 against 6.0; nothing BLOCKING; both beat today's); both critics scored the LONG TEE and SHIRT polish BETTER
# (A 6.0 and 6.0, B 6.5 and 6.5), so they are adopted ('longtee' and 'shirt' are round 6's polish drawings; round 5's are
# 'longtee_r5' and 'shirt_r5', which their round 5 locks still hold). A fresh render matched judge/her_clothes_r6, every
# file 0 px, and the adopted drawings render its polish rows 0 px. Locked at round 6, each look as the critics saw it: with
# her trousers and boots.
# Round 7's verdict: the TURTLENECK (critic A 6.0, B 6.0) and the UNIFORM (A 6.0, B 5.0) passed against the bar (the best
# hidden top less 0.5: A 6.0, B 5.0; nothing BLOCKING; both beat today's). A fresh render matched judge/her_clothes_r7,
# every file 0 px. Locked at round 7, each look as the critics saw it: with her trousers and boots.
# Round 8's verdict: the POLO (critic A 6.0, B 6.0), the PINAFORE (6.0, 6.0) and the ROBE (6.0, 6.5) passed against the bar
# (the best hidden top less 0.5: 6.0 in both; nothing BLOCKING; all beat today's). A fresh render from a clean export of HEAD
# matched judge/her_clothes_r8, every file 0 px. Locked at round 8, each look as the critics saw it: the polo and the
# pinafore with her trousers and boots, the robe alone over the bare base. The RAGLAN plateaued (5.5 in both for three
# rounds) and is PARKED at round 8 as the working version (no lock).
# Round 9's verdict: the WESTERN (critic A 6.0, B 6.0) and the BLOUSE (6.0, 6.0) passed against the bar (6.0 in both;
# nothing BLOCKING; both beat today's). A fresh render from a clean export of HEAD matched judge/her_clothes_r9, every file
# 0 px. Locked at round 9 with her trousers and boots; the blouse's lock folder takes its wardrobe id (clothes_blouse_r9,
# drawing 'blousetop'). The everyday tops are done (the raglan parked).
LOCKED = os.path.join(HERE, 'locked')
# round 2's ruling (OWNER_QUEUE decision 18): the polish variants were adopted and locked again at round 2; round 1's
# locks stay for the record. Each lock folder -> the drawing (clothes_f.ITEMS id) it holds; the folder and item.json name
# the wardrobe item (clothes_f.GAME_ID)
ITEM_LOCKS = {'clothes_tank_r1': 'tank_r1', 'clothes_shorts_r1': 'shorts_r1', 'clothes_tank_r2': 'tank',
              'clothes_shorts_r2': 'shorts_r2', 'clothes_shorts_r3': 'shorts', 'clothes_skirt_r3': 'skirt',
              'clothes_dress_r4': 'dress', 'clothes_nightgown_r5': 'nightgown', 'clothes_tee_r5': 'tee',
              'clothes_longtee_r5': 'longtee_r5', 'clothes_shirt_r5': 'shirt_r5', 'clothes_sweater_r5': 'sweater',
              'clothes_hoodie_r6': 'hoodie', 'clothes_longtee_r6': 'longtee', 'clothes_shirt_r6': 'shirt',
              'clothes_turtleneck_r7': 'turtleneck', 'clothes_uniform_r7': 'uniform',
              'clothes_polo_r9': 'polo', 'clothes_pinafore_r8': 'pinafore', 'clothes_robe_r8': 'robe',
              'clothes_western_r9': 'western', 'clothes_blouse_r9': 'blousetop'}
# the six outers of round 10 are STAND-INS, not passes (OWNER_QUEUE 64, breadth before depth): each beat today's in both
# critiques and went in after one fix pass with no judging round. Locked so the walk can be drawn from them; a later round
# toward the bar locks again under a new round, as the polish variants did.
ITEM_LOCKS.update({'clothes_apron_r10': 'apronwear', 'clothes_cardigan_r10': 'cardigan', 'clothes_vest_r10': 'vest',
                   'clothes_jacket_r10': 'jacket', 'clothes_barncoat_r10': 'barncoat', 'clothes_overalls_r10': 'overalls'})
STAND_IN_LOCKS = {'clothes_apron_r10', 'clothes_cardigan_r10', 'clothes_vest_r10', 'clothes_jacket_r10',
                  'clothes_barncoat_r10', 'clothes_overalls_r10'}
# batch b1's peacoat, open shirt, trench coat and raincoat: stand-ins too (each beat today's in both critiques at its round 1
# and went in after one fix pass with no judging round)
ITEM_LOCKS.update({'clothes_peacoat_r1': 'peacoat', 'clothes_openshirt_r1': 'openshirt', 'clothes_trench_r1': 'trench',
                   'clothes_raincoat_r1': 'raincoat'})
STAND_IN_LOCKS |= {'clothes_peacoat_r1', 'clothes_openshirt_r1', 'clothes_trench_r1', 'clothes_raincoat_r1'}
# the puffer (its round 2) and the shawl (its round 1, the better of its two rounds), each after one fix pass
ITEM_LOCKS.update({'clothes_puffer_r2': 'puffer', 'clothes_shawl_r1': 'shawl'})
STAND_IN_LOCKS |= {'clothes_puffer_r2', 'clothes_shawl_r1'}
# batch b3: the long coat PASSED (6.0 and 6.0, within half a point of the best hidden coat) and is locked after its fix
# pass; the low-cut top and its lower-neckline option are stand-ins after one fix pass
ITEM_LOCKS.update({'clothes_longcoat_r1': 'longcoat', 'clothes_lowcut_r1': 'lowcut', 'clothes_lowcut_cl_r1': 'lowcut_cl'})
STAND_IN_LOCKS |= {'clothes_lowcut_r1', 'clothes_lowcut_cl_r1'}
# batch b4: the jeans PASSED (6 and 6, level with the best hidden trousers) and are locked after their fix pass; the long skirt (7 and
# 6 against 6 and 7) and the mini skirt (5 and 5, ahead of today's) went in after one fix pass, the mini skirt to be judged again
ITEM_LOCKS.update({'clothes_worktrousers_r1': 'worktrousers', 'clothes_longskirt_r1': 'longskirt', 'clothes_pleated_r1': 'pleated', 'clothes_wellies_r1': 'wellies',
                   'clothes_miniskirt_r1': 'miniskirt'})
STAND_IN_LOCKS |= {'clothes_longskirt_r1', 'clothes_miniskirt_r1'}
LOCK_LOOK = {'tank': ['tank', 'trousers', 'boots'], 'shorts': ['shorts', 'blouse', 'boots'],
             'skirt': ['skirt', 'blouse', 'boots'], 'dress': ['dress'], 'nightgown': ['nightgown'],
             'tee': ['tee', 'trousers', 'boots'], 'longtee': ['longtee', 'trousers', 'boots'],
             'shirt': ['shirt', 'trousers', 'boots'], 'sweater': ['sweater', 'trousers', 'boots'],
             'hoodie': ['hoodie', 'trousers', 'boots'], 'turtleneck': ['turtleneck', 'trousers', 'boots'],
             'uniform': ['uniform', 'trousers', 'boots'], 'polo': ['polo', 'trousers', 'boots'],
             'pinafore': ['pinafore', 'trousers', 'boots'], 'robe': ['robe'],
             'western': ['western', 'trousers', 'boots'], 'blouse': ['blouse', 'trousers', 'boots'],
             # an outer's look is the outer over the top it was drawn for (clothes_f.OUTER_OVER)
             'apron': ['apron', 'longtee', 'trousers', 'boots'], 'cardigan': ['cardigan', 'tee', 'trousers', 'boots'],
             'vest': ['vest', 'longtee', 'trousers', 'boots'], 'jacket': ['jacket', 'tee', 'trousers', 'boots'],
             'barncoat': ['barncoat', 'tee', 'trousers', 'boots'],
             'overalls': ['overalls', 'longtee', 'trousers', 'boots'],
             'peacoat': ['peacoat', 'longtee', 'trousers', 'boots'], 'openshirt': ['openshirt', 'tee', 'trousers', 'boots'],
             'trench': ['trench', 'tee', 'trousers', 'boots'], 'raincoat': ['raincoat', 'longtee', 'trousers', 'boots'],
             'puffer': ['puffer', 'tee', 'trousers', 'boots'], 'shawl': ['shawl', 'longtee', 'trousers', 'boots'],
             'longcoat': ['longcoat', 'tee', 'trousers', 'boots'], 'lowcut': ['lowcut', 'trousers', 'boots'],
             'lowcut_cl': ['lowcut_cl', 'trousers', 'boots'], 'worktrousers': ['worktrousers', 'tee', 'boots'],
             'longskirt': ['longskirt', 'tee', 'boots'], 'pleated': ['pleated', 'tee', 'boots'], 'wellies': ['wellies', 'shorts', 'tee'],
                  'miniskirt': ['miniskirt', 'tee', 'boots']}


def game_id(iid):
    return getattr(CF, 'GAME_ID', {}).get(iid, iid)


def item_rgba(iid, f):
    """the item's drawing alone, in its first picks, at its place in the frame"""
    return C.render(C.compose(item_parts(iid, f)), item_pal(iid))


def lock_data(iid, rnd):
    slot, sheet, keys = CF.ITEM_SLOT[iid]
    g = game_id(iid)
    # an item with a second ramp (a trim: the dress's collar and sash, the nightgown's binding and ruffle, as her blouse's
    # cream is its 'top2') records that slot's keys too; a one-ramp item's data is as round 1 wrote it
    extra = {'keys2': {k: v[2] for k, v in keys.items() if k != slot}} if len(keys) > 1 else {}
    return dict({'item': g, 'round': rnd, 'slot': slot, 'sheet': sheet, 'z': item_z(iid),
                 'keys': keys[slot][2], 'palette': item_pal(iid), 'look': LOCK_LOOK[g],
                 'facings': {f: dict({'origin': list(CF.ITEMS[iid][f][:2]), 'rows': C.part(CF.ITEMS[iid][f][2])},
                                     **({'front': [{'origin': [x, y], 'rows': r} for r, x, y in item_front(iid, f)]}
                                        if item_front(iid, f) else {}),
                                     **({'neck': [{'origin': [x, y], 'rows': r} for r, x, y in item_neck(iid, f)]}
                                        if item_neck(iid, f) else {}))
                             for f in FACINGS if f in CF.ITEMS[iid]}}, **extra)


def lock_look(iid, look):
    """a lock's look with its drawing in place of the item's name"""
    g = game_id(iid)
    return [iid if n == g else n for n in look]


def write_lock(iid, rnd):
    """write locked/clothes_<item>_r<round>/ from the drawing as it is now; never over an existing lock"""
    import json
    g = game_id(iid)
    d = os.path.join(LOCKED, 'clothes_%s_r%d' % (g, rnd))
    if os.path.exists(d):
        raise SystemExit('%s exists: a lock is never written over' % d)
    os.makedirs(d)
    with open(os.path.join(d, 'item.json'), 'w') as fh:
        json.dump(lock_data(iid, rnd), fh, indent=1, sort_keys=True)
        fh.write('\n')
    for f in FACINGS:
        if f in CF.ITEMS[iid]:
            Image.fromarray(item_rgba(iid, f)).save(os.path.join(d, 'f_clothes_%s_%s.png' % (g, f)))
            Image.fromarray(look_rgba(f, lock_look(iid, LOCK_LOOK[g]))).save(
                os.path.join(d, 'f_clothes_%s_look_%s.png' % (g, f)))
    print('wrote', d, sorted(os.listdir(d)))


def check_item_locks(quiet=False):
    """each item lock: the drawing, its data and its palette as locked (0 px); its look the same wherever the item shows"""
    import json
    bad = 0
    for folder, iid in sorted(ITEM_LOCKS.items()):
        d = os.path.join(LOCKED, folder)
        J = json.load(open(os.path.join(d, 'item.json')))
        rnd, g = J['round'], J['item']
        same = lock_data(iid, rnd) == J
        if not same:
            print(iid, 'lock', folder, ': its DATA CHANGED (the rows, the origin, the palette or the slot)')
            bad += 1
        for f in FACINGS:
            if f not in J['facings']:
                continue
            want = SH.rgba_png(os.path.join(d, 'f_clothes_%s_%s.png' % (g, f)))
            nd = int((item_rgba(iid, f) != want).any(-1).sum())
            # the item's own drawing in the lock's data, rendered in the lock's palette, against the lock's PNG
            e = J['facings'][f]
            parts = [(e['rows'], *e['origin'])] + [(q['rows'], *q['origin']) for q in e.get('front', []) + e.get('neck', [])]
            nj = int((C.render(C.compose(parts), J['palette']) != want).any(-1).sum())
            lk = SH.rgba_png(os.path.join(d, 'f_clothes_%s_look_%s.png' % (g, f)))
            now = look_rgba(f, lock_look(iid, J['look']))
            diff = (now != lk).any(-1)
            on = diff & (item_layer(iid, f) != '.')
            bad += (nd > 0) + (nj > 0) + (int(on.sum()) > 0)
            if nd or nj or on.any() or not quiet:
                print('%-9s %s lock %-17s: the drawing %d px different (the lock\'s data %d px off its PNG); the look (%s) '
                      '%d px different, %d of them on the %s%s' % (
                          iid, f, folder, nd, nj, ('+ ' + ', '.join(J['look'][1:])) if J['look'][1:] else 'alone',
                          int(diff.sum()), int(on.sum()), g,
                          '' if not (nd or nj or on.any()) else '  FAIL'))
    return bad


# ---- night: moonlit luma gaps (core.night), garment against her skin and her hair
def luma(a):
    return (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0


def dilate(m, r):
    out = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            out |= np.roll(np.roll(m, dy, 0), dx, 1)
    return out


# looked at by day and by night and allowed under 0.08 (the base: under BASE_NIGHT_GAP), by item and facing: from behind her
# bob closes over the neck and lies on the cloth, dark hair on dark cloth. Anything that is not in this list still fails.
NIGHT_ALLOWED = {
    ('apronwear', 'N'): 'near-black straps and band: the dark outline between hair and cloth parts them, grey on brown',
    ('overalls', 'N'): 'blue denim straps on brown hair: another hue, the outline between them',
    ('vest', 'N'): 'a dark vest: the outline between them, the lighter sleeves beside it',
    ('peacoat', 'N'): 'navy on brown: another hue, the outline between them',
    ('shawl', 'N'): 'a dark knit: another hue, the outline between them',
    ('base', 'N'): 'most of her bare neck is under the hair now, the light straps weigh more in what is left',
}


def live(iid):
    """False for an old round of an item (its id ends in _r<n> and the item itself is drawn): nobody wears it"""
    import re
    m = re.match(r'(.+)_r\d+$', iid)
    return not (m and m.group(1) in CF.ITEMS)


def nightcheck(quiet=False):
    bad = 0
    for iid in filter(live, CF.ITEMS):
        for f in FACINGS:
            if f not in CF.ITEMS[iid] or f not in CF.BASE:
                continue
            layers = layers_of(f, [iid])
            a = compose_rgba(layers)
            n = luma(C.night(a))
            g = luma(C.grey(a))
            # her own skin in a garment's layer (a 'skin' slot: a low neckline, the crop top's waist) counts as skin, not as cloth
            own = list(CF.ITEM_SLOT[iid][2].get('skin', (0, 0, {}))[2])
            il = item_layer(iid, f)
            lay = (il != '.') & ~np.isin(il, own)
            ch, who = paint(f, [iid])
            skin = ((who == 'base') & np.isin(ch, list(SKIN))) | ((who == iid) & np.isin(ch, own))
            hair = who == 'hair'
            gi, gs = np.median(n[lay]), np.median(n[skin])
            gap = abs(gi - gs)
            # where the item meets the hair: the item's fill and the hair's fill within 2 px of each other (the outline
            # between them left out)
            hg = None
            near_h, near_i = dilate(hair, 2), dilate(lay, 2)
            ti, th = lay & near_h & (ch != 'o'), hair & near_i & (ch != 'o')
            if ti.sum() >= 3 and th.sum() >= 3:
                hg = abs(np.median(n[ti]) - np.median(n[th]))
            ok = gap >= 0.08 and (hg is None or hg >= 0.08)
            if not quiet or not ok:
                print('night %s %s: item %.3f skin %.3f gap %.3f%s; grey item %.3f skin %.3f%s' % (
                    iid, f, gi, gs, gap, '' if hg is None else ', against the hair where they touch %.3f' % hg,
                    np.median(g[lay]), np.median(g[skin]),
                    '' if ok else '  allowed: ' + NIGHT_ALLOWED[iid, f] if (iid, f) in NIGHT_ALLOWED else '  FAIL'))
            bad += not ok and (iid, f) not in NIGHT_ALLOWED
    return bad + outer_night(quiet) + base_night(quiet)


def outer_night(quiet=False):
    """an outerwear item (clothes_f.OUTER_OVER) against the top it is worn over, where they touch: the outer's fill and the
    top's fill within 2 px of each other (the outlines left out), medians 0.08 or more apart by moonlight (round 9's ruling:
    night apart from the top under it as well as her skin and hair)"""
    bad = 0
    for iid, top in sorted(getattr(CF, 'OUTER_OVER', {}).items()):
        for f in FACINGS:
            if f not in CF.ITEMS[iid]:
                continue
            ch, who = paint(f, [iid, top])
            n = luma(C.night(look_rgba(f, [iid, top])))
            o, t = (who == iid) & (ch != 'o'), (who == top) & (ch != 'o')
            a, b = o & dilate(t, 2), t & dilate(o, 2)
            if a.sum() < 3 or b.sum() < 3:
                continue
            gap = abs(np.median(n[a]) - np.median(n[b]))
            ok = gap >= 0.08
            if not quiet or not ok:
                print('night %s %s over the %s where they touch: %.3f against %.3f, gap %.3f%s' % (
                    iid, f, top, np.median(n[a]), np.median(n[b]), gap, '' if ok else '  FAIL'))
            bad += not ok
    return bad


# the bare base at night: round 1's underclothes were 0.146-0.203 under her skin by medians, yet both critics saw them
# about a step off it, since its LIGHT step (0.315 by moonlight) sat on her skin's shade step (0.305). So the measure is
# her skin's median against the underclothes' light end (their 90th percentile), held at two steps' worth
BASE_NIGHT_GAP = 0.15


def base_night(quiet=False):
    bad = 0
    for f in FACINGS:
        a = look_rgba(f, [])
        n = luma(C.night(a))
        ch, who = paint(f, [])
        skin = (who == 'base') & np.isin(ch, list(SKIN))
        und = (who == 'base') & np.isin(ch, list(UNDER))
        gs, gu, gm = np.median(n[skin]), np.percentile(n[und], 90), np.median(n[und])
        ok = gs - gu >= BASE_NIGHT_GAP
        if not quiet or not ok:
            print('night base %s: skin %.3f, underclothes median %.3f and light end %.3f: gap %.3f%s' % (
                f, gs, gm, gu, gs - gu, '' if ok else '  allowed: ' + NIGHT_ALLOWED['base', f] if ('base', f) in NIGHT_ALLOWED
                else '  FAIL (under %.2f)' % BASE_NIGHT_GAP))
        bad += not ok and ('base', f) not in NIGHT_ALLOWED
    return bad


# ---- views
def label_sheet(rows, labels, cols, scale, tw=96):
    return HR.label_sheet(rows, labels, cols, scale, tw=tw)


def view(outdir, looks=None):
    os.makedirs(outdir, exist_ok=True)
    looks = looks or list(LOOKS)
    facings = [f for f in FACINGS if f in CF.BASE]
    rows = []
    for nm in looks:
        lk = LOOKS[nm]
        rows.append([look_rgba(f, lk) if all(n not in CF.ITEMS or f in CF.ITEMS[n] for n in lk)
                     else np.zeros((C.FH, C.FW, 4), np.uint8) for f in facings])
    for sfx, fn in (('', None), ('_grey', C.grey), ('_night', C.night)):
        rr = [[fn(a) if fn else a for a in r] for r in rows]
        for s in (1, 4):
            label_sheet(rr, looks, facings, s).save(os.path.join(outdir, 'view%s_%dx.png' % (sfx, s)))
    print('wrote', outdir)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        sys.exit(1 if check() else 0)
    elif cmd == 'view':
        view(sys.argv[2], sys.argv[3].split(',') if len(sys.argv) > 3 else None)
    elif cmd == 'night':
        sys.exit(1 if nightcheck() else 0)
    elif cmd == 'lock':
        write_lock(sys.argv[2], int(sys.argv[3]))
    elif cmd == 'judge':
        import clothes_judge
        clothes_judge.main(sys.argv[2], *sys.argv[3:4])
