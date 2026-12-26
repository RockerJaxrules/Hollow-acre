#!/usr/bin/env python3
"""him.py: the MALE PLAYER, started again on HER rig (OWNER_QUEUE decisions 90 and 107; grids in him_f.py). He is a body
that wears layers exactly as she does (skin, hair, top, bottom, shoes, tools), on her frame, anchor, head box, skull and
eyes, so the wardrobe can follow. Nothing here draws a pixel.

    python3 -I him.py check                 the grids (every row typed to its part's width), the letters, the body box,
                                            the lint of every look, his measures beside hers; exit 1 on a problem
    python3 -I him.py view <outdir>         step 1's pictures: him standing in the facings drawn, in a plain tee, trousers
                                            and boots, at 1x, 4x and 10x beside her in her own tee, trousers and boots; with
                                            --ref <folder of the reference's standing sprites> also beside three of the
                                            reference's young men (study only: those pictures stay in the scratchpad)
    python3 -I him.py measure               the table of his and her widths, row by row (facing S)
    python3 -I him.py show <facing>         his look as letters with a ruler

MEASURED FIRST (the reference's standing sprites at native size, study and measure only, nothing traced, copied or kept):
six young men (Claude, Liam, Arvel, Jun, Wesley, Vaan) beside six young women (Lynn, Lucia, Vivi, Anne, Catherine, Kitty).

  measure (px, facing the camera)        the six young men                         the young women             ours: she / he
  figure, crown to soles                 47, 47, 47, 48, 47, 52                    45-54                       46 / 46
  head with hair, tall x wide            28-29 x 27-31 (0.6 of the figure)         the same                    22 x 28 (0.48)
  body under the chin, rows              18-19                                     18-19                       25 / 25
  shoulders across, arms hanging         16, 16, 14-15, 16, 18-20, 20-24 (cloak)   13-14 (Lynn, Lucia, Vivi)   21 / 23-24
  upper arm, skin or sleeve              3 px                                      2 px                        3 / 3
  torso between the arms                 10-11, straight from armpit to hip        8 at the waist, hips wider  11 / 13 (a V: 17-15-13)
  neck showing                           0-1 row, as wide as the chin              0-1 row                     1 row, 5 / 7 px
  legs, each                             5-6 px, boots 7                           4-5 px                      4-5 / 6, 5 under the knee
  jaw                                    the cheek's width kept to the last row,   a point: 3-4 px             10-7-8 / 13-9-9
                                         a flat chin of 5-6 px
  brow                                   a dark stroke 3-4 px on the eye's top     a lash line, brows apart    2-3 px, 2 rows up /
                                                                                                               4 px on the eye
What it says: the reference's young men and women share one head and one height; the man is told by 2-3 px more
shoulder on 13-14 (a sixth to a fifth wider), arms a pixel thicker, a torso with no waist, a jaw that stays wide and
ends flat, and a brow on the eye. Our bodies are larger under the same head (style 2: the head 0.48 of the figure), so
the same step is 2 px on her 19 across the body and 2 px more of torso between the arms; a first try at 4 px (23
across, arms of 4 px) read as a block under a small head and was dropped.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
import core as C
import him_f as HM

FACINGS = [f for f in 'SENW' if f in HM.BODY]
LOOK = ('tee', 'trousers', 'boots')
HAIR = 'tousled'
BG = (92, 110, 84)


def part(g):
    x0, y0, rows = g
    return C.part(rows), x0, y0


def hair_part(f, hid=HAIR):
    """his own cut (him_f.HAIR), or one of hers by its id in hair_f (hair only, placed as it is on her skull)"""
    if hid in HM.HAIR:
        return part(HM.HAIR[hid][f])
    import hair_f as HF
    return part(HF.HAIR[hid][f])


def parts(f, look=LOOK, hair=HAIR):
    """his look in paint order: the body, the items' body parts by depth, his arms, the items' parts over his arms, his
    head, his brows, his hair -> [(name, rows, x0, y0)]"""
    seq = [('body',) + part(HM.BODY[f])]
    items = sorted(look, key=lambda i: HM.ITEM_Z[i])
    seq += [(i,) + part(HM.ITEMS[i][f]) for i in items]
    seq += [('arm',) + part(g) for g in HM.FRONT[f]]
    for i in items:
        seq += [(i,) + part(g) for g in HM.ITEM_FRONT.get(i, {}).get(f, [])]
    seq.append(('head',) + part(HM.HEAD[f]))
    if f in HM.BROWS:
        seq.append(('brows',) + part(HM.BROWS[f]))
    if hair:
        seq.append(('hair',) + hair_part(f, hair))
    return seq


def chars(f, look=LOOK, hair=HAIR):
    ch = np.full((C.FH, C.FW), '.', dtype='<U1')
    who = np.full((C.FH, C.FW), '', dtype='<U12')
    for name, rows, x0, y0 in parts(f, look, hair):
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                y, x = y0 + j, x0 + i
                if c == '.':
                    continue
                if not (0 <= y < C.FH and 0 <= x < C.FW):
                    raise ValueError('%s %s: a pixel at (%d, %d) is outside the frame' % (f, name, x, y))
                ch[y, x], who[y, x] = c, name
    return ch, who


def rgba(f, look=LOOK, hair=HAIR):
    return C.render(chars(f, look, hair)[0], HM.PAL)


def her_rgba(f, look='tee_trousers_boots'):
    import clothes as CL
    return CL.look_rgba(f, CL.LOOKS[look])


def spans(ch):
    """per row: (first, last) filled column, or None"""
    out = {}
    for y in range(C.FH):
        xs = np.nonzero(ch[y] != '.')[0]
        if len(xs):
            out[y] = (int(xs[0]), int(xs[-1]))
    return out


def measure():
    import clothes as CL
    f = 'S'
    his, who = chars(f)
    layers = CL.layers_of(f, CL.LOOKS['tee_trousers_boots'])
    hers = CL.compose_chars(layers)[0]
    a, b = spans(his), spans(hers)
    print('facing S, each row\'s first-last column and width: he | she')
    for y in range(14, 63):
        fa = '%2d-%2d %2d' % (a[y] + (a[y][1] - a[y][0] + 1,)) if y in a else '        '
        fb = '%2d-%2d %2d' % (b[y] + (b[y][1] - b[y][0] + 1,)) if y in b else '        '
        print('  %2d   %s | %s' % (y, fa, fb))


def show(f):
    ch = chars(f)[0]
    print('    ' + ''.join(str(x // 10) for x in range(C.FW)))
    print('    ' + ''.join(str(x % 10) for x in range(C.FW)))
    for y in range(12, 63):
        print('%2d  %s' % (y, ''.join(ch[y])))


def check():
    bad = 0
    allowed = set(HM.PAL) | {'.'}
    for f in FACINGS:
        try:
            ch, who = chars(f)
        except ValueError as e:
            print('FAULT', e)
            bad += 1
            continue
        extra = set(ch.flatten()) - allowed
        if extra:
            print('FAULT %s: letters with no colour %s' % (f, sorted(extra)))
            bad += 1
        ys, xs = np.nonzero(ch != '.')
        box = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
        pr = C.lint(ch, edge_ok=set('o'))
        n = len(pr) if hasattr(pr, '__len__') else int(bool(pr))
        print('%s: box x %d-%d, y %d-%d; lint %s' % (f, box[0], box[2], box[1], box[3], 'clean' if not n else pr[:6]))
        bad += 1 if n else 0
        if box[3] != 61:
            print('FAULT %s: his soles are on row %d, hers on 61' % (f, box[3]))
            bad += 1
    print('%d faults' % bad)
    return bad


def tile(a, sc):
    return Image.fromarray(a, 'RGBA').resize((a.shape[1] * sc, a.shape[0] * sc), Image.NEAREST)


def sheet(cols, sc, labels=None, bg=BG):
    """columns of RGBA figures side by side on the game's grass green, labelled"""
    gap = 6
    W = gap + sum(a.shape[1] * sc + gap for a in cols)
    H = max(a.shape[0] for a in cols) * sc + (14 if labels else 4) + 4
    out = Image.new('RGB', (W, H), bg)
    d = ImageDraw.Draw(out)
    x = gap
    for i, a in enumerate(cols):
        t = tile(a, sc)
        out.paste(t, (x, H - a.shape[0] * sc - 4), t)
        if labels:
            d.text((x + 2, 1), labels[i], fill=(255, 255, 255))
        x += a.shape[1] * sc + gap
    return out


def ref_tiles(folder, names):
    """the reference's standing sprites, native size, each on a 48x64 tile with its soles on row 61 (study only)"""
    out = []
    for n in names:
        p = os.path.join(folder, n + '_native.png')
        if not os.path.exists(p):
            p = os.path.join(folder, n + '_native_fit.png')
        a = np.array(Image.open(p).convert('RGBA'))
        al = a[..., 3] > 40
        ys, xs = np.nonzero(al)
        a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        t = np.zeros((C.FH, max(C.FW, a.shape[1]), 4), np.uint8)
        x0 = (t.shape[1] - a.shape[1]) // 2
        t[62 - a.shape[0]:62, x0:x0 + a.shape[1]] = a
        out.append(t)
    return out


def view(out, ref=None):
    os.makedirs(out, exist_ok=True)
    him = [rgba(f) for f in FACINGS]
    her = [her_rgba(f) for f in FACINGS]
    for sc in (1, 4, 10):
        cols, labels = [], []
        for f, a, b in zip(FACINGS, him, her):
            cols += [a, b]
            labels += ['he, ' + f, 'she, ' + f]
        sheet(cols, sc, labels if sc > 1 else None).save(os.path.join(out, 'him_and_her_%dx.png' % sc))
        sheet(him, sc, ['he, ' + f for f in FACINGS] if sc > 1 else None).save(os.path.join(out, 'him_%dx.png' % sc))
    if ref:
        names = ('Claude', 'Liam', 'Arvel')
        tiles = ref_tiles(ref, names)
        for sc in (4, 10):
            sheet([him[0], her[0]] + tiles, sc, ['he', 'she'] + ['reference: ' + n for n in names]).save(
                os.path.join(out, 'him_her_and_reference_%dx.png' % sc))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'check':
        sys.exit(1 if check() else 0)
    elif cmd == 'view':
        view(sys.argv[2], sys.argv[sys.argv.index('--ref') + 1] if '--ref' in sys.argv else None)
    elif cmd == 'measure':
        measure()
    elif cmd == 'show':
        show(sys.argv[2])
