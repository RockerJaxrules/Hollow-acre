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
    python3 -I hair.py b1 <folder>           the breadth round, group 1 (tools/art2x/judge/her_hair_b1): hair_f.GROUP_B1
  hair_b1_1x.png / hair_b1_4x.png      rows: the group's six styles, then (extra) the swept short, then her bald head and her
                                       locked bob as context; columns S E N W; each cell her locked idle frame 0 wearing it
                                       (4x: cropped to her head, shoulders and the longest hair)
  today_vs_new_1x.png / _4x.png        per style, ours S E N W beside TODAY's whole sprite of the same style at rest
                                       (spr/lpc/pl: today's base under today's pl_hair_<maker's id>, idle frame 0, whole figure)
  hair_b1_grey_4x.png / _night_4x.png  the styles in grey; and standing on the game's tilled soil under the moon grade
  colours_day_3x.png / _night_3x.png   each style facing S and N in five hair colours (black, blonde, red, grey, a dyed
                                       blue), recoloured as the game does (hair.dyed_pal: v2's hair ramp on the keys A-F,
                                       the outline never), by day and on the soil at night
  walk_S_3x.png, walk_E_3x.png, walk_N_3x.png   each style through her locked walk's eight frames, the bald head and the
                                       style placed by the head table (hair.motion_frames), so the critic sees it hold
  parked_4x.png                        the parked round 3 versions of the styles that have one (context, not scored)
    python3 -I hair.py blind <folder> <which> [key file]   a BLIND folder for hair_f.GROUP_<which> (b1b: the four redraws):
  every style twice, ours and TODAY's whole sprite of the same style, as pieces lettered in a shuffled order, with no
  name and nothing that tells which is which (the key goes to the key file, outside the folder, or is printed):
  pieces_1x.png / pieces_4x.png        rows the pieces, columns S E N W (4x: her head, her shoulders, the longest hair)
  piece_<L>_1x.png / piece_<L>_4x.png  each piece alone, for the cold read
  pieces_grey_4x.png / pieces_night_4x.png   in grey; standing on the game's tilled soil under the moon grade
  colours_day_3x.png / colours_night_3x.png  each piece facing S and N in five hair colours, each recoloured the way the
                                       game recolours that sheet (ours: v2's hair ramp on the keys A-F; today's: today's
                                       ramp of the hair slot, step for step)
  skins_day_3x.png / skins_night_3x.png      each piece facing S in three pale hair colours on three skins
  walk_S_3x.png, walk_E_3x.png, walk_N_3x.png   each piece through the eight frames of its walk
Nothing from any reference library is copied here; the comparisons are added by the coordinator. The brief is by hand.
"""
import os
import numpy as np
from PIL import Image
import core as C
import hair as H

ORDER_CONTEXT = ['bald', 'bob']


def items():
    return H.round_ids() + ORDER_CONTEXT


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


def b1(out, which='b1'):
    """the breadth round's critic folder (group 1): see the module's docstring"""
    import hair_f as HF
    os.makedirs(out, exist_ok=True)
    grp, extra = list(getattr(HF, 'GROUP_' + which.upper())), list(getattr(HF, 'EXTRA_' + which.upper(), ()))
    name = lambda h: HF.MAKER_ID.get(h, h)
    ids = grp + extra + ORDER_CONTEXT
    labels = [name(h) for h in grp] + ['extra: %s' % name(h) for h in extra] + ['%s (context)' % h for h in ORDER_CONTEXT]
    cols = list(H.FACINGS)
    rows = [frames(h) for h in ids]
    x0, y0, x1, y1 = 2, 8, 46, 52                       # her head, her shoulders and the longest hair
    crop = lambda r: [a[y0:y1, x0:x1] for a in r]
    H.label_sheet(rows, labels, cols, 1, tw=96).save(os.path.join(out, 'hair_%s_1x.png' % which))
    H.label_sheet([crop(r) for r in rows], labels, cols, 4, tw=96).save(os.path.join(out, 'hair_%s_4x.png' % which))
    H.label_sheet([crop([C.grey(a) for a in r]) for r in rows], labels, cols, 4, tw=96).save(
        os.path.join(out, 'hair_%s_grey_4x.png' % which))
    H.label_sheet([crop([on_soil_night(a) for a in r]) for r in rows], labels, cols, 4, tw=96).save(
        os.path.join(out, 'hair_%s_night_4x.png' % which))
    # ours beside today's whole sprite of the same style (the maker's id)
    st = grp + extra
    tv = [frames(h) + [H.today_frame(h, f) for f in H.FACINGS] for h in st]
    tcols = ['new ' + f for f in cols] + ['today ' + f for f in cols]
    for s in (1, 4):
        H.label_sheet(tv, [name(h) for h in st], tcols, s, tw=96).save(os.path.join(out, 'today_vs_new_%dx.png' % s))
    # five hair colours, facing S and N, by day and by night
    ccols = ['%s %s' % (n, f) for f in 'SN' for n, _ in H.HAIR_COLOURS]
    day = [[H.frame_dyed(h, f, hx)[y0:y1, x0:x1] for f in 'SN' for _, hx in H.HAIR_COLOURS] for h in st]
    H.label_sheet(day, [name(h) for h in st], ccols, 3, tw=96).save(os.path.join(out, 'colours_day_3x.png'))
    ngt = [[on_soil_night(H.frame_dyed(h, f, hx))[y0:y1, x0:x1] for f in 'SN' for _, hx in H.HAIR_COLOURS] for h in st]
    H.label_sheet(ngt, [name(h) for h in st], ccols, 3, tw=96).save(os.path.join(out, 'colours_night_3x.png'))
    # through the walk, by the head table
    mf = {h: H.motion_frames(h) for h in st}
    for f in 'SEN':
        names = ['walk_%s_%d' % (f, k) for k in range(1, 9)]
        wr = [[H.rgba(mf[h][n][0]) for n in names] for h in st]
        H.label_sheet(wr, [name(h) for h in st], [str(k) for k in range(1, 9)], 3, tw=96).save(
            os.path.join(out, 'walk_%s_3x.png' % f))
    pk = [h for h in st if h in HF.PARKED_OF]
    H.label_sheet([crop(frames(HF.PARKED_OF[h])) for h in pk], ['%s, round 3 (parked)' % name(h) for h in pk], cols, 4,
                  tw=150).save(os.path.join(out, 'parked_4x.png'))
    print('wrote', sorted(os.listdir(out)))


# ---- a blind folder: ours and today's of the same styles as lettered pieces
PALE = (('blonde', '#d8c27a'), ('grey', '#9a9aa0'), ('platinum', '#e8e4dc'))
SKINS = (('pale', '#f6d8c0'), ('mid', '#d49a70'), ('deep', '#5e3a26'))


def _hd():
    import sys
    sys.path.insert(0, os.path.abspath(os.path.join(H.HERE, '..')))
    import hd_index as HD
    return HD


def _hexs(c):
    return '#%02x%02x%02x' % tuple(int(v) for v in c)


def _remap(a, old, new):
    """every pixel of RGBA a in a colour of today's ramp of old (or that step's outline) to the same step of new's"""
    HD = _hd()
    R0, R1 = HD.ramp(C.hexrgb(old)), HD.ramp(C.hexrgb(new))
    pairs = [(tuple(int(v) for v in x), tuple(int(v) for v in y)) for x, y in zip(R0, R1)]
    pairs += [(tuple(int(v) for v in HD.outline(x)), tuple(int(v) for v in HD.outline(y))) for x, y in zip(R0, R1)]
    out = a.copy()
    for x, y in pairs:
        m = (a[..., 0] == x[0]) & (a[..., 1] == x[1]) & (a[..., 2] == x[2]) & (a[..., 3] > 0)
        out[m, :3] = y
    return out


TODAY_WALK = {'N': 0, 'W': 1, 'S': 2, 'E': 3}        # today's walk rows (spr/lpc/farmer.json: frame 0 a standing step, 1-8 the walk)


def today_piece(hid, f, k=0, hair=None, skin=None):
    """TODAY's whole sprite of a style, frame k of the facing's row (0 at rest, 1-8 its walk): the shipped base under the
    shipped hair; hair / skin: recoloured as today's game does (the slot's ramp, step for step)"""
    import hair_f as HF
    slots = dict(_hd()._slots())
    r = H.TODAY_ROW[f] if k == 0 else TODAY_WALK[f]                       # (its rest is its idle row's frame 0, its steps the walk row's 1-8)
    box = (k * 48, r * 64, k * 48 + 48, r * 64 + 64)
    base = np.array(Image.open(os.path.join(H.TODAY, 'pl_base.png')).convert('RGBA').crop(box))
    hr = np.array(Image.open(os.path.join(H.TODAY, 'pl_hair_%s.png' % HF.MAKER_ID.get(hid, hid))).convert('RGBA').crop(box))
    if skin:
        base = _remap(base, '#' + slots['skin'], skin)
    if hair:
        hr = _remap(hr, '#' + slots['hair'], hair)
    im = Image.fromarray(base, 'RGBA')
    im.alpha_composite(Image.fromarray(hr, 'RGBA'))
    return np.array(im)


def new_piece(hid, f, hair=None, skin=None):
    """ours at rest: her idle frame 0 under the style; hair: the style's own pixels in the game's v2 ramp of that colour;
    skin: her skin keys 1-4 in the v2 skin ramp of that colour"""
    P = dict(C.PAL[H.B])
    if skin:
        for key, c in zip('1234', _hd().ramp2(C.hexrgb(skin), 'skin')[1:5]):
            P[key] = _hexs(c)
    fr = C.compose(H.frame(hid, f))
    a = C.render(fr, P)
    if hair:
        D = H.dyed_pal(hair)
        for key in '1234':
            D[key] = P[key]
        # her brows lie in the style's own sheet, keyed as hair: they take the dye with it, as in the game
        m = C.compose(([H.brows(f)] if hid != 'bob' and H.brows(f) else []) + [H.item(hid, f)]) != '.'
        a[m] = C.render(fr, D)[m]
    return a


def blind(out, which, keyfile=None):
    """see the module's docstring"""
    import random
    import hair_f as HF
    os.makedirs(out, exist_ok=True)
    grp = list(getattr(HF, 'GROUP_' + which.upper()))
    pieces = [(h, 'new') for h in grp] + [(h, 'today') for h in grp]
    random.Random('her hair ' + which).shuffle(pieces)
    L = [chr(65 + i) for i in range(len(pieces))]
    key = '\n'.join('%s  %s  %s' % (l, HF.MAKER_ID.get(h, h), w) for l, (h, w) in zip(L, pieces)) + '\n'
    if keyfile:
        open(keyfile, 'w').write(key)
    else:
        print(key)
    rest = lambda p, f, **kw: new_piece(p[0], f, **kw) if p[1] == 'new' else today_piece(p[0], f, 0, **kw)
    cols = list(H.FACINGS)
    x0, y0, x1, y1 = 2, 8, 46, 52
    crop = lambda r: [a[y0:y1, x0:x1] for a in r]
    rows = [[rest(p, f) for f in cols] for p in pieces]
    H.label_sheet(rows, L, cols, 1, tw=20).save(os.path.join(out, 'pieces_1x.png'))
    H.label_sheet([crop(r) for r in rows], L, cols, 4, tw=20).save(os.path.join(out, 'pieces_4x.png'))
    H.label_sheet([crop([C.grey(a) for a in r]) for r in rows], L, cols, 4, tw=20).save(os.path.join(out, 'pieces_grey_4x.png'))
    H.label_sheet([crop([on_soil_night(a) for a in r]) for r in rows], L, cols, 4, tw=20).save(
        os.path.join(out, 'pieces_night_4x.png'))
    for l, r in zip(L, rows):
        H.label_sheet([r], [l], cols, 1, tw=20).save(os.path.join(out, 'piece_%s_1x.png' % l))
        H.label_sheet([crop(r)], [l], cols, 4, tw=20).save(os.path.join(out, 'piece_%s_4x.png' % l))
    ccols = ['%s %s' % (n, f) for f in 'SN' for n, _ in H.HAIR_COLOURS]
    day = [[rest(p, f, hair=hx) for f in 'SN' for _, hx in H.HAIR_COLOURS] for p in pieces]
    H.label_sheet([crop(r) for r in day], L, ccols, 3, tw=20).save(os.path.join(out, 'colours_day_3x.png'))
    H.label_sheet([crop([on_soil_night(a) for a in r]) for r in day], L, ccols, 3, tw=20).save(
        os.path.join(out, 'colours_night_3x.png'))
    scols = ['%s, %s skin' % (n, sn) for sn, _ in SKINS for n, _ in PALE]
    sk = [[rest(p, 'S', hair=hx, skin=sx) for _, sx in SKINS for _, hx in PALE] for p in pieces]
    H.label_sheet([crop(r) for r in sk], L, scols, 3, tw=20).save(os.path.join(out, 'skins_day_3x.png'))
    H.label_sheet([crop([on_soil_night(a) for a in r]) for r in sk], L, scols, 3, tw=20).save(
        os.path.join(out, 'skins_night_3x.png'))
    mf = {h: H.motion_frames(h) for h in grp}
    for f in 'SEN':
        wr = [[H.rgba(mf[p[0]]['walk_%s_%d' % (f, k)][0]) if p[1] == 'new' else today_piece(p[0], f, k) for k in range(1, 9)]
              for p in pieces]
        H.label_sheet(wr, L, [str(k) for k in range(1, 9)], 3, tw=20).save(os.path.join(out, 'walk_%s_3x.png' % f))
    print('wrote', sorted(os.listdir(out)))
