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


# ==================================================================================================================
# MOTION (him_w.py): the frames the game plays, each a list of parts in paint order
import him_w as HW

# the sheet layer a part's pixels belong to; a dressed part ('legs', 'darm': trousers and boots, a sleeve and its arm, in
# one typed grid) goes by its letters, an outline pixel of it with the nearest fill pixel of the same part
PART_LAYER = {'body': 'base', 'arm': 'base', 'head': 'base', 'blink': 'base', 'brows': 'hair', 'hair': 'hair',
              'tee': 'top', 'trousers': 'bottom', 'boots': 'shoes'}
LETTER_LAYER = {c: l for l, cs in (('base', '1234wgijpb5678'), ('hair', 'ABCDEF'), ('top', 'QRTU'), ('bottom', 'GHMN'),
                                   ('shoes', 'WXYZ')) for c in cs}
LAYERS = ('base', 'shoes', 'bottom', 'top', 'hair')
MOVING = [('walk', f, k) for f in 'NWSE' for k in range(1, 9)]


def cut(name, g, dx=0, dy=0, r0=0, r1=None):
    """rows r0..r1 of a part, moved"""
    rows, x0, y0 = part(g)
    return (name, rows[r0:r1], x0 + dx, y0 + r0 + dy)


def head_parts(f, dx=0, dy=0, hair=HAIR, blink=False):
    seq = [cut('head', HM.HEAD[f], dx, dy)]
    if blink and f in HW.BLINK:
        seq.append(cut('blink', HW.BLINK[f], dx, dy))
    if f in HM.BROWS:
        seq.append(cut('brows', HM.BROWS[f], dx, dy))
    if hair:
        rows, x0, y0 = hair_part(f, hair)
        seq.append(('hair', rows, x0 + dx, y0 + dy))
    return seq


def walk(f, k, hair=HAIR):
    """walk frame k (0-7) facing f in his plain clothes: the legs hold the ground, everything over them bobs; facing S
    and N the shoulders, the arms and the head sway a pixel toward the planted leg over hips that hold"""
    dy = HW.BOB[k]
    lx, ly = HW.LEGS_AT[f]
    legs = ('legs', C.part(HW.LEGS[f][k]), lx, ly)
    tee = HM.ITEMS['tee'][f]
    if f in 'SN':
        sx = (HW.SWAY_S if f == 'S' else HW.SWAY_N)[k]
        seq = [legs, cut('body', HM.BODY[f], sx, dy, 0, 6), cut('body', HM.BODY[f], 0, dy, 6, 9),
               cut('tee', tee, sx, dy, 0, 6), cut('tee', tee, 0, dy, 6)]
        for side, pose in zip('RL', HW.ARMS_S[k]):
            x, rows = HW.ARM_S[side][pose]
            seq.append(('darm', C.part(rows), x + sx, 40 + dy))
        return seq + head_parts(f, sx, dy, hair)
    near, far = HW.ARMS_E[k]
    A, FAR = (HW.ARM_E, HW.FAR_E) if f == 'E' else (HW.ARM_W, HW.FAR_W)
    seq = [('darm', C.part(FAR[far][1]), FAR[far][0], 38 + dy)] if far in FAR else []
    seq += [legs, cut('body', HM.BODY[f], 0, dy, 0, 9), cut('tee', tee, 0, dy),
            ('darm', C.part(A[near][1]), A[near][0], 38 + dy)]
    return seq + head_parts(f, 0, dy, hair)


def idle(f, k=0, hair=HAIR):
    """idle frame k: 0 the standing figure, 1 and 2 the same held (his breath is not drawn yet), 3 the blink"""
    seq = [p for p in parts(f, LOOK, hair) if p[0] not in ('head', 'brows', 'hair')]
    return seq + head_parts(f, 0, 0, hair, blink=(k == 3))


def frames(hair=HAIR):
    """name -> parts, the names the women's sample uses: idle_<F> (frame 0), idle_<F>_<1-3>, walk_<F>_<1-8>"""
    out = {}
    for f in 'SWNE':
        out['idle_' + f] = idle(f, 0, hair)
        for k in (1, 2, 3):
            out['idle_%s_%d' % (f, k)] = idle(f, k, hair)
        for k in range(8):
            out['walk_%s_%d' % (f, k + 1)] = walk(f, k, hair)
    return out


_NEAR = {}


def near_layer(rows, i, j):
    """a dressed part's outline pixel: the layer of its nearest fill pixel"""
    key = id(rows)
    if key not in _NEAR:
        _NEAR[key] = (rows, [(x, y, LETTER_LAYER[c]) for y, r in enumerate(rows) for x, c in enumerate(r) if c not in 'o.'])
    best = min(_NEAR[key][1], key=lambda q: ((q[0] - i) ** 2 + (q[1] - j) ** 2, abs(q[1] - j)))
    return best[2]


def compose(seq):
    """parts -> (letters, layers): each pixel's letter and the sheet layer that shows it"""
    ch = np.full((C.FH, C.FW), '.', dtype='<U1')
    lay = np.full((C.FH, C.FW), '', dtype='<U8')
    for name, rows, x0, y0 in seq:
        pl = PART_LAYER.get(name)
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                if c == '.':
                    continue
                y, x = y0 + j, x0 + i
                if not (0 <= y < C.FH and 0 <= x < C.FW):
                    raise ValueError('%s: a pixel at (%d, %d) is outside the frame' % (name, x, y))
                ch[y, x] = c
                lay[y, x] = pl or (LETTER_LAYER[c] if c != 'o' else near_layer(rows, i, j))
    return ch, lay


def frame_rgba(seq):
    return C.render(compose(seq)[0], HM.PAL)


def feet_track():
    """the motion fix pass's foot test (reset/feet_track.py once it is committed; until then HIM_FEET names its file)"""
    import importlib.util
    for p in (os.path.join(HERE, 'feet_track.py'), os.environ.get('HIM_FEET', '')):
        if p and os.path.exists(p):
            spec = importlib.util.spec_from_file_location('feet_track', p)
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            return m
    return None


def check_motion(verbose=False):
    bad = 0
    allowed = set(HM.PAL) | {'.'}
    fr = frames()
    for name, seq in fr.items():
        try:
            ch, lay = compose(seq)
        except ValueError as e:
            print('FAULT %s: %s' % (name, e))
            bad += 1
            continue
        extra = set(ch.flatten()) - allowed
        pr = C.lint(ch, edge_ok=set('o'))
        if extra or len(pr):
            print('FAULT %s: %s %s' % (name, 'letters with no colour %s' % sorted(extra) if extra else '', list(pr)[:5]))
            bad += 1
    FT = feet_track()
    if FT is None:
        print('feet_track.py not found: the foot test was NOT run')
        bad += 1
    else:
        for f in 'EWSN':
            m, out = FT.judge([frame_rgba(fr['walk_%s_%d' % (f, k)]) for k in range(1, 9)], f, HW.PX[f])
            print('his walk %s: %s' % (f, 'feet ok' if not out else 'FAULT ' + '; '.join(out)))
            if verbose or out:
                print('    ' + FT.line(m))
            bad += len(out)
    print('%d frames, %d faults' % (len(fr), bad))
    return bad


def strips(out, sc=2):
    """one sheet: a row a facing, the standing frame, the blink, then walk 1-8, on the game's grass green"""
    os.makedirs(out, exist_ok=True)
    fr = frames()
    cols = ['idle_%s', 'idle_%s_3'] + ['walk_%%s_%d' % k for k in range(1, 9)]
    im = Image.new('RGB', (len(cols) * C.FW * sc, 4 * C.FH * sc), BG)
    for r, f in enumerate('SENW'):
        for c, n in enumerate(cols):
            t = tile(frame_rgba(fr[n % f]), sc)
            im.paste(t, (c * C.FW * sc, r * C.FH * sc), t)
    p = os.path.join(out, 'him_motion_%dx.png' % sc)
    im.save(p)
    return p


def gif(out, f, sc=4, ms=125, beside=None):
    """his walk facing f as the game plays it (8 frames, 125 ms each), on the grass green; beside: her frames beside him"""
    os.makedirs(out, exist_ok=True)
    fr = frames()
    ims = []
    for k in range(1, 9):
        cols = [frame_rgba(fr['walk_%s_%d' % (f, k)])] + ([beside[k - 1]] if beside else [])
        im = Image.new('RGB', (len(cols) * C.FW * sc, C.FH * sc), BG)
        for c, a in enumerate(cols):
            t = tile(a, sc)
            im.paste(t, (c * C.FW * sc, 0), t)
        ims.append(im)
    p = os.path.join(out, 'him_walk_%s_%dx.gif' % (f, sc))
    ims[0].save(p, save_all=True, append_images=ims[1:], duration=ms, loop=0)
    return p


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'motion':
        sys.exit(1 if check_motion('-v' in sys.argv) else 0)
    if cmd == 'strips':
        print(strips(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 2))
        sys.exit(0)
    if cmd == 'check':
        sys.exit(1 if check() else 0)
    elif cmd == 'view':
        view(sys.argv[2], sys.argv[sys.argv.index('--ref') + 1] if '--ref' in sys.argv else None)
    elif cmd == 'measure':
        measure()
    elif cmd == 'show':
        show(sys.argv[2])
