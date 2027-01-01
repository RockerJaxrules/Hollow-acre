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
    python3 -I him.py motion [-v]           the moving frames (him_w.py): lint and the foot test
    python3 -I him.py write <outdir>        his sheets for the game (pl_*_m.png and .json, body_m.json); `truth <png> [cut]`: the frames
                                            finished on one sheet and `cells` where they lie, for the tests; `hold`: his free hand's place in each frame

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
import hair_m
CUTS = {'shaggy': 'tousled', 'crop': 'crop', 'short': 'short', 'long': 'long', 'bald': 'bald', 'sidepart': 'sidepart', 'buzz': 'buzz', 'slick': 'slick', 'curly': 'curly', 'spiky': 'spiky', 'topknot': 'topknot', 'mullet': 'mullet', 'afro': 'afro', 'wavy': 'wavy', 'lob': 'lob', 'ponytail': 'ponytail', 'bun': 'bun', 'bangs': 'bangs', 'mohawk': 'mohawk', 'bob': 'bob', 'pigtails': 'pigtails', 'spacebuns': 'spacebuns', 'braids': 'braids', 'pixie': 'pixie', 'swoop': 'swoop'}   # the maker's hair (src/custom.js) -> his drawing of it (him_f.HAIR, hair_m.HAIR); the first is his own costume's
HM.HAIR.update({k: v for k, v in hair_m.HAIR.items() if k not in HM.HAIR})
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


def chest_faults(name, parts, f, wide=None):
    """The test of his chest from the side: a man's front is one straight line from the collar to the belt, no breast and no belly.
    parts: [(name, rows, x, y)] of ONE thing (his body, or one garment without its sleeve) in one frame facing E or W; its place
    on him is read from the first part (his body's and the garments' grids all begin on BODY's top row), its lean from how
    far its bands are shifted against each other. The foremost pixel of rows 38-45 may vary by 1 px, by the lean more if he
    leans, and no row may stand more than 1 px before both the collar and the belt. wide: (least, most) px with the outline"""
    y0 = parts[0][3] + 1
    ch = compose([('body', C.part(r) if isinstance(r, str) else r, x, y) for _, r, x, y in parts])[0][y0:min(y0 + 8, max(y + len(r) for _, r, _, y in parts))]        # (fewer rows where his shoulders come down over the waist)
    if not (ch != '.').any(1).all():
        return ['%s: no pixel in some row between collar and belt' % name]
    xs = [np.nonzero(r != '.')[0] for r in ch]
    front = [int(x.max()) if f == 'E' else -int(x.min()) for x in xs]
    lean = max(p[2] for p in parts) - min(p[2] for p in parts)
    out = []
    if max(front) - min(front) > 1 + lean or max(front) > max(front[0], front[-1]) + 1:
        out.append('%s: the front line is not straight, collar to belt %s' % (name, [abs(v) for v in front]))
    if wide and not all(wide[0] <= int(x.max() - x.min()) + 1 <= wide[1] for x in xs[1:6]):
        out.append('%s: %s px wide, not %d to %d' % (name, [int(x.max() - x.min()) + 1 for x in xs], wide[0], wide[1]))
    return out


def check_chest():
    """chest_faults of his body and every top at rest, and of the body and the tee in every side frame"""
    bad = []
    for f in 'EW':
        bad += chest_faults('BODY_' + f, [('body', C.part(HM.BODY[f][2]), HM.BODY[f][0], HM.BODY[f][1])], f, (12, 13))
        x, y, g = HM.ITEMS['tee'][f]
        bad += chest_faults('TEE_' + f, [('tee', C.part(g), x, y)], f, (12, 13))
    fr = frames()
    for tool in HT.SWING:
        fr.update(tool_cells(tool)[1])
    for name, seq in fr.items():
        if name.split('_')[1] in 'EW':
            for n in ('body', 'tee'):
                bad += chest_faults('%s %s' % (name, n), [p for p in seq if p[0] == n], name.split('_')[1])
    for b in bad:
        print('FAULT ' + b)
    return len(bad)


def check():
    bad = check_chest() + HT.arms_faults()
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
import him_r as HR
import him_t as HT
import him_a as HA
import him_s as HS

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


def leaned(name, g, dy, sign):
    """a part of the body side on, split into the run's leaning bands"""
    return [cut(name, g, sign * n, dy, a, b) for a, b, n in HR.LEAN]


def run(f, k, hair=HAIR):
    """run frame k (0-7) facing f in his plain clothes: the legs, the body and the head go up and down together; facing S
    and N the shoulders sway as on the walk, side on he leans forward"""
    dy = HR.BOB[k]
    lx, ly = HR.LEGS_RUN_AT[f]
    legs = ('legs', C.part(HR.LEGS_RUN[f][k]), lx, ly + dy)
    tee = HM.ITEMS['tee'][f]

    def arm(side, dx=0):
        x, y, rows = HR.ARMS[f][side][k]
        return ('darm', C.part(rows), x + dx, y + dy)
    if f in 'SN':
        sx = (HW.SWAY_S if f == 'S' else HW.SWAY_N)[k]
        seq = [legs, cut('body', HM.BODY[f], sx, dy, 0, 6), cut('body', HM.BODY[f], 0, dy, 6, 9),
               cut('tee', tee, sx, dy, 0, 6), cut('tee', tee, 0, dy, 6), arm('L', sx), arm('R', sx)]
        return seq + head_parts(f, sx, dy, hair)
    sg = 1 if f == 'E' else -1
    seq = [arm('far'), legs] + leaned('body', (HM.BODY[f][0], HM.BODY[f][1], '\n'.join(C.part(HM.BODY[f][2])[:9])), dy, sg) + leaned('tee', tee, dy, sg)
    return seq + [arm('near')] + head_parts(f, sg * HR.HEAD_LEAN, dy, hair)


def idle(f, k=0, hair=HAIR):
    """idle frame k: 0 the standing figure, 1 and 2 the same held (his breath is not drawn yet), 3 the blink"""
    seq = [p for p in parts(f, LOOK, hair) if p[0] not in ('head', 'brows', 'hair')]
    return seq + head_parts(f, 0, 0, hair, blink=(k == 3))


def frames(hair=HAIR):
    """name -> parts, the names the women's sample uses: idle_<F> (frame 0), idle_<F>_<1-3>, walk_<F>_<1-8>,
    run_<F>_<1-8>"""
    out = {}
    for f in 'SWNE':
        out['idle_' + f] = idle(f, 0, hair)
        for k in (1, 2, 3):
            out['idle_%s_%d' % (f, k)] = idle(f, k, hair)
        for k in range(8):
            out['walk_%s_%d' % (f, k + 1)] = walk(f, k, hair)
            out['run_%s_%d' % (f, k + 1)] = run(f, k, hair)
        for k in range(6):
            out['act_%s_%d' % (f, k)] = HA.act_frame(f, k, hair)
        for clip in HS.POSE:
            for k in range(len(HS.POSE[clip].get(f, ()))):
                out['%s_%s_%d' % (clip, f, k)] = HS.pose_frame(clip, f, k, hair)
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
    for tool in HT.SWING:
        fr.update(tool_cells(tool)[1])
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
            for clip, px in (('walk', HW.PX[f]), ('run', HR.PX[f])):
                m, out = FT.judge([frame_rgba(fr['%s_%s_%d' % (clip, f, k)]) for k in range(1, 9)], f, px, run=clip == 'run')
                print('his %s %s: %s' % (clip, f, 'feet ok' if not out else 'FAULT ' + '; '.join(out)))
                if verbose or out:
                    print('    ' + FT.line(m))
                bad += len(out)
    print('%d frames, %d faults' % (len(fr), bad))
    return bad


def strips(out, sc=2, clip='walk'):
    """one sheet: a row a facing, the standing frame, the blink, then the clip's 1-8, on the game's grass green"""
    os.makedirs(out, exist_ok=True)
    fr = frames()
    cols = ['idle_%s', 'idle_%s_3'] + [clip + '_%%s_%d' % k for k in range(1, 9)]
    im = Image.new('RGB', (len(cols) * C.FW * sc, 4 * C.FH * sc), BG)
    for r, f in enumerate('SENW'):
        for c, n in enumerate(cols):
            t = tile(frame_rgba(fr[n % f]), sc)
            im.paste(t, (c * C.FW * sc, r * C.FH * sc), t)
    p = os.path.join(out, 'him_%s_%dx.png' % (clip, sc))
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


# ==================================================================================================================
# THE SHEETS the game reads behind ?sh=1 (src/sh1.js): spr/sh/pl/pl_*_m, each layer the pixels it shows of the finished frame
# (so the layers laid over each other give the frame exactly), the base with what it has under the clothes as well; and
# body_m.json, his face anchors and his sample look, which the maker of a new game puts on the male body. A tool's rows
# have no frames yet: those rows stay today's, whole, until his own are drawn.
WALK_ROW = {'N': 0, 'W': 1, 'S': 2, 'E': 3}
RUN_ROW = {'N': 4, 'W': 5, 'S': 6, 'E': 7}
IDLE_ROW = {'N': 8, 'W': 9, 'S': 10, 'E': 11}
ACT_ROW = {'N': 16, 'W': 17, 'S': 18, 'E': 19}       # (the game's slash clip, six frames: sowing, picking up, setting down; him_a.py)
TOOL_ROW = {'N': 12, 'W': 13, 'S': 14, 'E': 15}
# a tool's other swings, by the height of what is struck: in the same sheet's rows that nothing plays there (the walking sheet's run and act are
# never drawn from a tool's sheet): the low one on 4-7, the tall one on 16-19. The file holds the rows it has art for, block after block
SWING_ROW = {'low': 4, 'tall': 16}
SWINGS = {'rod': ('rod', 'rod_low', 'rod_tall'), 'axe': ('axe', 'axe_low', 'axe_tall'), 'pick': ('pick', 'pick_low')}
swings_of = lambda tool: SWINGS.get(tool, (tool,))
base_of = lambda clip: SWING_ROW.get(clip.partition('_')[2], 12)              # the first row of a swing
row_of = lambda clip: {f: r - 12 + base_of(clip) for f, r in TOOL_ROW.items()}
blocks = lambda tool: [r for c in swings_of(tool) for r in (base_of(c), base_of(c) + 4)]      # a tool sheet's rows as its JSON gives them: [12, 16, 4, 8, 16, 20]
rows_in = lambda tool: [r for c in swings_of(tool) for r in range(base_of(c), base_of(c) + 4)]  # the sheet's rows in the file's order
SWING_H = 88                         # (swings: every tool's cell fits)
POSE_ROW = {'push': TOOL_ROW, 'hurt': {'S': 20}, 'head': {'N': 21, 'W': 22, 'S': 23, 'E': 24}, 'sit': {'N': 25, 'W': 26, 'S': 27, 'E': 28}}   # (him_s.py)
IN_SHEETS = ('hoe', 'can', 'axe', 'pick', 'rod')          # the tools of him_t.py whose rows `write` puts into the game's sheets (the others stay today's, whole rows)
TOOLS = ('_hoe', '_can', '_pick', '_axe', '_rod')
CLOTH = lambda first, steps, look: {look: {'look': look, 'kind': 'cloth', 'first': HM.PAL[first], 'steps': [[HM.PAL[c], n] for c, n in steps]}}
# layer -> (today's item it is, its keys, its fixed letters)
SHEETS = {
    'base': ('pl_base', dict({'skin': {'look': 'skin', 'kind': 'skin', 'first': HM.PAL['3'], 'steps': [[HM.PAL[c], int(c)] for c in '1234']},
                              'eye': {'look': 'eye', 'kind': 'cloth', 'first': '#437293', 'steps': [[HM.PAL['i'], 2], [HM.PAL['j'], 4]]}}), 'wg5678'),
    'hair': ('pl_hair_shaggy', {'hair': {'look': 'hair', 'kind': 'hair', 'first': HM.PAL['D'], 'steps': [[HM.PAL[c], n] for n, c in enumerate('ABCDEF')]}}, ''),
    'top': ('pl_top_tee', CLOTH('T', (('Q', 1), ('R', 2), ('T', 3), ('U', 4)), 'top'), ''),
    'bottom': ('pl_bottom_trousers', CLOTH('M', (('G', 1), ('H', 2), ('M', 3), ('N', 4)), 'bottom'), ''),
    'shoes': ('pl_shoes_shoes', CLOTH('Y', (('W', 1), ('X', 2), ('Y', 3), ('Z', 4)), 'shoes'), ''),
}
# the lip: his skin's shadow step mixed with a warm brown, again when the skin is another
DERIVE = {'base': [[HM.PAL['p'], 'skin', 2, '#865d4a', 0.42]]}


def cells(hair=HAIR):
    """[(row, col, frame's name)] of every frame the sheets draw; walk col 0 is the standing frame"""
    fr, out = frames(hair), []
    for f in 'NWSE':
        out += [(WALK_ROW[f], 0, 'idle_' + f)] + [(WALK_ROW[f], k, 'walk_%s_%d' % (f, k)) for k in range(1, 9)]
        out += [(RUN_ROW[f], k, 'run_%s_%d' % (f, k)) for k in range(1, 9) if 'run_%s_%d' % (f, k) in fr]
        out += [(IDLE_ROW[f], k, 'idle_' + f + ('_%d' % k if k else '')) for k in range(4)]
        out += [(ACT_ROW[f], k, 'act_%s_%d' % (f, k)) for k in range(6)]
        out += [(POSE_ROW[c][f], k, '%s_%s_%d' % (c, f, k)) for c in HS.POSE if f in HS.POSE[c] for k in range(len(HS.POSE[c][f]))]
    return sorted(out), fr


def bare(seq):
    """the same frame without his hair: what a closer cut shows"""
    return compose([p for p in seq if p[0] != 'hair'])


def under(seq):
    """the base's own pixels, covered or not: what shows when a shorter sleeve or a lower collar is worn"""
    ch = np.full((C.FH, C.FW), '.', dtype='<U1')
    for name, rows, x0, y0 in seq:
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                if c != '.' and (PART_LAYER.get(name) or (LETTER_LAYER[c] if c != 'o' else near_layer(rows, i, j))) == 'base':
                    ch[y0 + j, x0 + i] = c
    return ch


def truth(hair=HAIR):
    """the finished frames on one sheet, for the tests"""
    a = np.zeros((29 * C.FH, 9 * C.FW, 4), np.uint8)
    cs, fr = cells(hair)
    for r, c, n in cs:
        a[r * C.FH:(r + 1) * C.FH, c * C.FW:(c + 1) * C.FW] = frame_rgba(fr[n])
    return a


def face_anchor(seq, f):
    """the face's anchor as her body's (sheet.py anchors_of): the column of the face's axis, the row over the eyes, the top of
    the tee; and the crown's row"""
    ch = compose([p for p in seq if p[0] != 'blink'])[0]
    ys, xs = np.nonzero(np.isin(ch, list('wgij')))
    tee = compose([p for p in seq if p[0] == 'tee'])[0]
    tt = int(np.nonzero(np.isin(tee, list('QRTU')).any(1))[0].min())
    if f == 'N':
        a = [23, 30, 2, tt]
    else:
        cx = (int(xs.min()) + int(xs.max())) // 2 if f == 'S' else int(xs.min()) - 4 if f == 'E' else int(xs.max()) + 4
        a = [cx, int(ys.min()) - 1, 0, tt]
    return a, int(np.nonzero((ch != '.').any(1))[0].min())


def lay_out(cs, fr, rows):
    """({layer: the sheet's pixels}, {row: its frames}, the anchors, the head tops) of the cells [(row, col, name)]; rows: the file's rows in order"""
    full = {L: np.zeros((len(rows) * C.FH, 9 * C.FW, 4), np.uint8) for L in SHEETS}
    mask, anc, top = {}, {}, {}
    for r, c, n in cs:
        ch, lay = compose(fr[n])
        bch, blay = bare(fr[n])
        mask[str(r)] = mask.get(str(r), 0) | 1 << c
        for L in SHEETS:
            g = np.where(lay == L, ch, '.')
            if L == 'base':
                g = np.where(g == '.', np.where(ch == '.', '.', under(fr[n])), g)
            elif L != 'hair':      # (and his clothes run on under the hair: a cut that hangs less far shows them)
                g = np.where((g == '.') & (lay == 'hair') & (blay == L), bch, g)
            y = rows.index(r) * C.FH
            full[L][y:y + C.FH, c * C.FW:(c + 1) * C.FW] = C.render(g, HM.PAL)
        a, t = face_anchor(fr[n], n.split('_')[1])
        anc.setdefault(str(r), {})[str(c)] = a
        top.setdefault(str(r), {})[str(c)] = t
    return full, mask, anc, top


def tool_cells(tool, hair=HAIR):
    """[(row, col, name)] and the frames of a tool's rows (him_t.py): all its swings, the facings drawn"""
    cs, fr = [], {}
    for t in swings_of(tool):
        for f in 'NWSE':
            for k in range(8 if f in HT.SWING[t] else 0):
                n = '%s_%s_%d' % (t.replace('_', ''), f, k)
                fr[n] = HT.tool_frame(t, f, k, hair)
                cs.append((row_of(t)[f], k, n))
    return cs, fr


def tool_parts(tool, T):
    """sheet.py's sheets of a tool's own drawing for all its swings: {part: [the pixels, {row: frames}, {row: z} or None]}, the rows as in the file. T:
    {(swing, facing): the frames as tool_sheets takes them}"""
    import sheet as SH
    out = {}
    for t in swings_of(tool):
        for (_, p), (a, frs, z) in SH.tool_sheets({(tool, f): v for (c, f), v in T.items() if c == t})[0].items():
            if p == 'bite' and not a.any():       # (hers alone: his axe has no drawn bite)
                continue
            to, o = (lambda r: r - 12 + base_of(t)), out.setdefault(p, [[], {}, None if z is None else {}])
            o[0].append(a)
            o[1].update({to(r): m for r, m in frs.items()})
            if z is not None:
                o[2].update({to(r): v for r, v in z.items()})
    return {p: (np.concatenate(o[0]), o[1], o[2]) for p, o in out.items()}


def write(out):
    import json
    import sheet as SH
    import tools_f as TF
    if HT.arms_faults():            # (no stretched arm goes into a sheet: OWNER_QUEUE 148)
        sys.exit(1)
    os.makedirs(out, exist_ok=True)
    cs, fr = cells()
    full, mask, anc, top = lay_out(cs, fr, range(29))
    names, tools, T = [], {}, {}
    dump = lambda o, p: json.dump(o, open(os.path.join(out, p), 'w'), separators=(',', ':'), sort_keys=True)
    png = lambda a, n: Image.fromarray(a, 'RGBA').save(os.path.join(out, n + '.png'), optimize=True)
    meta = {L: dict({'keys': k, 'outline': HM.PAL['o'], 'fixed': sorted(HM.PAL[c] for c in fx)}, **({'derive': DERIVE[L]} if L in DERIVE else {}))
            for L, (sheet, k, fx) in SHEETS.items()}
    for L, (sheet, _, _) in SHEETS.items():
        png(full[L], sheet + '_m')
        dump(dict(meta[L], frames=mask), sheet + '_m.json')
        names.append(sheet + '_m')
    for t in TOOLS:
        tool = t[1:]
        tcs, tfr = tool_cells(tool) if tool in IN_SHEETS else ([], {})
        tf, tm, ta, tt = lay_out(tcs, tfr, rows_in(tool))
        for L, (sheet, _, _) in SHEETS.items():
            png(tf[L], sheet + t + '_m')
            dump(dict(meta[L], frames=tm, rows=blocks(tool)), sheet + t + '_m.json')
            names.append(sheet + t + '_m')
        if not tcs:
            continue
        # the tool itself, her drawing of it in his hands (him_t.tool_entry), on sheets of its own as hers (sheet.py tool_sheets)
        cell = HT.CELL.get(tool, (C.FW, C.FH))
        SH._CELLS['him/' + tool] = cell
        ents = {(c, f): [HT.tool_entry(c, f, k) for k in range(8)] for c in swings_of(tool) for f in HT.SWING[c]}
        T.update({q: [(e, 'him/%s/body' % tool, '') for e in es] for q, es in ents.items()})
        tools[t] = {'anc': ta, 'headTop': tt, 'tip': {str(row_of(c)[f]): [list(e['tip']) for e in es] for (c, f), es in ents.items()}}
        for c in swings_of(tool):       # (where he stands and what is drawn over the thing, a row each; the times are the tool's own)
            for key, v in HT.staging(c).items():
                if isinstance(v, dict):
                    tools[t].setdefault(key, {}).update(v)
                elif tools[t].setdefault(key, v) != v:
                    sys.exit('%s: its swings have not one %s' % (tool, key))
    for e in (e for v in T.values() for e, _, _ in v):      # (colours of hers sheet.py doesn't know yet, the pick's stone chips facing S and N: fixed)
        for ch in set(''.join((e['back'] or []) + (e['front'] or []) + ((e['smear'] or [0, 0, []])[2]))) - set(SH.TOOL_HEX) - {'.'}:
            SH.TOOL_FIXED[ch] = SH.TOOL_HEX[ch] = TF.PAL[ch]
    sheets = {(tool, p): v for tool in IN_SHEETS for p, v in tool_parts(tool, T).items()}
    for (tool, p), (a, frs, z) in sorted(sheets.items()):
        n = 'pl_tool_%s_%s_m' % (tool, p)
        js = {'rows': blocks(tool), 'frames': {str(r): m for r, m in frs.items()}, 'tool': tool, 'part': p, 'keys': SH.TOOL_KEYS,
              'outline': C.OUTLINE, 'fixed': SH.tool_fixed({(tool, c + f): v for (c, f), v in T.items() if c in swings_of(tool)}, tool)}
        if HT.CELL.get(tool):
            js['cell'] = list(HT.CELL[tool])
        if tool in SH.SHAFT_TOOLS:
            js['shaft'] = [SH.TOOL_SHAFT[ch] for ch in SH.SHAFT_ORDER]       # (the rod's shaft, recoloured by its level)
        if z is not None:
            js['z'] = {str(r): v for r, v in z.items()}
        png(a, n)
        dump(js, n + '.json')
        names.append(n)
    s = anc['10']['0']
    its = {L: v[0].split('_', 2)[2] for L, v in SHEETS.items() if L != 'base'}
    col = {k['look']: k['first'] for _, keys, _ in SHEETS.values() for k in keys.values()}
    farmer = json.load(open(os.path.join(HERE, '..', '..', '..', 'spr', 'lpc', 'farmer.json')))
    dump({'v': 1, 'body': 'm', 'anc': anc, 'headTop': top, 'hud': [s[0] - 13, s[1] + 1 - 9, 28, 24], 'hands': farmer['hands'],
          'look': {'v': 1, 'it': its, 'pat': {}, 'c': col}, 'tools': tools,
          'note': "anc/headTop: only the frames this body has art for; the rest are today's"}, 'body_m.json')
    # his other cuts: the hair layer alone, a sheet each and one for each tool, the frames of the first
    for cut_id, hid in list(CUTS.items())[1:]:
        sheet = 'pl_hair_' + cut_id
        ccs, cfr = cells(hid)
        for t in ('',) + TOOLS:
            tcs, tfr = (ccs, cfr) if not t else tool_cells(t[1:], hid) if t[1:] in IN_SHEETS else ([], {})
            cf, cm, _, _ = lay_out(tcs, tfr, rows_in(t[1:]) if t else range(29))
            png(cf['hair'], sheet + t + '_m')
            dump(dict(meta['hair'], frames=cm, **({'rows': blocks(t[1:])} if t else {})), sheet + t + '_m.json')
            names.append(sheet + t + '_m')

    # the sheets laid over each other give every frame, and with the tool's sheets every working frame
    def laid(t, cut_id=None):
        a = None
        for L in LAYERS:
            b = np.array(Image.open(os.path.join(out, ('pl_hair_' + cut_id if cut_id and L == 'hair' else SHEETS[L][0]) + t + '_m.png')).convert('RGBA'))
            a = b.copy() if a is None else a
            a[b[..., 3] > 0] = b[b[..., 3] > 0]
        return a
    d = int((laid('') != truth()).any(2).sum())
    n = len(cs)
    for cut_id, hid in list(CUTS.items())[1:]:
        d += int((laid('', cut_id) != truth(hid)).any(2).sum())
        n += len(cs)
        for tool in IN_SHEETS:
            a, (tcs, tfr) = laid('_' + tool, cut_id), tool_cells(tool, hid)
            for r, c, m in tcs:
                y = rows_in(tool).index(r) * C.FH
                d += int((a[y:y + C.FH, c * C.FW:(c + 1) * C.FW] != frame_rgba(tfr[m])).any(2).sum())
                n += 1
    for clip, f in sorted(T):
        tool, row = clip.split('_')[0], row_of(clip)[f]
        a, r, (cw, chh) = laid('_' + tool), rows_in(tool).index(row), HT.CELL.get(tool, (C.FW, C.FH))
        for k in range(8):
            g = np.zeros((chh, 96, 4), np.uint8)
            P = {p: sheets[(tool, p)][0][r * chh:(r + 1) * chh, k * cw:(k + 1) * cw] for t2, p in sheets if t2 == tool}
            z = {p: sheets[(tool, p)][2].get(row, [None] * 8)[k] for p in P if p in ('smear', 'bite')}
            x = 48 - cw // 2
            at = lambda p, *q: [(P[p], x, cw)] if p in P and z.get(p) in q else []
            for b, x0, w in (at('smear', 'back') + [(P['back'], x, cw)] + at('bite', 'back') + [(a[r * C.FH:(r + 1) * C.FH, k * C.FW:(k + 1) * C.FW], 24, C.FW),
                                                                                                (P['front'], x, cw)] + at('bite', 'front') + at('smear', 'top')):
                v = g[:b.shape[0], x0:x0 + w]
                v[b[..., 3] > 0] = b[b[..., 3] > 0]
            want = np.zeros_like(g)
            wt = HT.with_tool(clip, f, k)[0]
            want[:wt.shape[0]] = wt
            d += int((g != want).any(2).sum())
            n += 1
    print('%d sheets, %d frames, %d px different from the drawn frames' % (len(names), n, d))
    return d


def swings(out, hair=HAIR):
    """for the test: every working frame with the tool in his hands (him_t.with_tool, at iron, the axe's bite with it) on one sheet, cells
    96 wide and SWING_H tall, a column per frame 0-7, a row per swing and facing; returns [[swing, facing, sheet row, [the 8 tips]], ...] in the rows' order"""
    rows = [(c, f) for t in IN_SHEETS or HT.SWING for c in swings_of(t) for f in 'NWSE' if f in HT.SWING[c]]
    a = np.zeros((len(rows) * SWING_H, 8 * 96, 4), np.uint8)
    for j, (t, f) in enumerate(rows):
        for k in range(8):
            q = HT.with_tool(t, f, k, hair)[0]
            a[j * SWING_H:j * SWING_H + q.shape[0], k * 96:(k + 1) * 96] = q
    Image.fromarray(a, 'RGBA').save(out)
    return [[t, f, row_of(t)[f], [HT.tool_entry(t, f, k)['tip'] for k in range(8)]] for t, f in rows]


def hold():
    """the free hand's fist in each frame, for the lantern (src/sh1.js SH_HOLD): the end of the arm part drawn over his body,
    [x0, y0, x1, y1]; facing S the screen's right hand, facing N the screen's left, side on the near one"""
    cs, fr = cells()
    out = {}
    for r, c, n in cs:
        f = n.split('_')[1]
        if n.startswith('run_'):              # (the run's arms by their joints; from behind the hand swung forward is before him: where it is)
            k = int(n.split('_')[2]) - 1
            pts, dx, dy = HR.JOINTS[f][{'S': 'R', 'N': 'L'}.get(f, 'near')][k], {'S': HW.SWAY_S, 'N': HW.SWAY_N}.get(f, [0] * 8)[k], HR.BOB[k]
            hx, hy = [int(v + .5) for v in pts[-1]]
            out.setdefault(r, {})[c] = [hx + dx - 2, hy + dy - 2, hx + dx + 2, hy + dy + 2] if len(pts) > 2 else [19 + dx, 44 + dy]
            continue
        arms = [p for p in fr[n] if p[0] in ('arm', 'darm')]
        name, rows, x0, y0 = arms[0] if f == 'N' else arms[-1]
        q = [(x0 + i, y0 + j) for j in range(len(rows) - 4, len(rows)) for i, ch in enumerate(rows[j]) if ch != '.']
        out.setdefault(r, {})[c] = [min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)]
    print('the working hand in the act rows (src/sh1.js SH_ACT):')
    for f, r in sorted(ACT_ROW.items(), key=lambda q: q[1]):
        b = []
        for k in range(6):
            arms = [p for p in fr['act_%s_%d' % (f, k)] if p[0] in ('arm', 'darm')]
            _, rows, x0, y0 = arms[0] if f == 'N' else arms[-1]
            q = [(x0 + i, y0 + j) for j in range(len(rows) - 4, len(rows)) for i, ch in enumerate(rows[j]) if ch in '1234']
            b.append([min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)])
        print('%d:%s,' % (r, str(b).replace(' ', '')))
    print('the free hand (SH_HOLD):')
    for r in sorted(out):
        print('%d:[%s],' % (r, ','.join(str(out[r].get(c, 0)).replace(' ', '') for c in range(max(out[r]) + 1))))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'write':
        sys.exit(1 if write(sys.argv[2]) else 0)
    if cmd == 'truth':
        Image.fromarray(truth(*[CUTS[c] for c in sys.argv[3:4]]), 'RGBA').save(sys.argv[2])
        sys.exit(0)
    if cmd == 'swings':
        import json
        print(json.dumps(swings(sys.argv[2], *[CUTS[c] for c in sys.argv[3:4]])))
        sys.exit(0)
    if cmd == 'cells':
        import json
        print(json.dumps(cells()[0]))
        sys.exit(0)
    if cmd == 'arms':       # (the limb ruler alone: him_t.py arms)
        sys.exit(1 if HT.arms_faults() else 0)
    if cmd == 'cuts':
        print(' '.join(CUTS))
        sys.exit(0)
    if cmd == 'hold':
        hold()
        sys.exit(0)
    if cmd == 'motion':
        sys.exit(1 if check_motion('-v' in sys.argv) else 0)
    if cmd == 'strips':
        print(strips(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 2, sys.argv[4] if len(sys.argv) > 4 else 'walk'))
        sys.exit(0)
    if cmd == 'check':
        sys.exit(1 if check() else 0)
    elif cmd == 'view':
        view(sys.argv[2], sys.argv[sys.argv.index('--ref') + 1] if '--ref' in sys.argv else None)
    elif cmd == 'measure':
        measure()
    elif cmd == 'show':
        show(sys.argv[2])
