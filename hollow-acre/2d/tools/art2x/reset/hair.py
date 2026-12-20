#!/usr/bin/env python3
"""hair.py: her hair items (hair_f.py) worn on her locked idle frame 0, their checks and the critic folder (P1 B6).

    python3 -I hair.py check                 the bald heads and every hair item (below); exit 1 on a problem
    python3 -I hair.py judge <folder>        the critic folder: 1x and 4x sheets (rows: the items, the bald head and her
                                             locked bob; columns S E N W), each item beside today's same item worn at
                                             rest, grey and night views. Write it to judge/ (gitignored) or the scratchpad
    python3 -I hair.py view <outdir> [ids]   working views (1x, 4x, grey, night) of the given items
    python3 -I hair.py drill <folder> [d3]   the hair drill's critic folder (hair_judge.drill): d3 (the default) short_dG,
                                             short_dH, S and N, with d2's short_dE as context; d2 short_dE, short_dF with
                                             d1's short_dA as context (d2 and d3: the night view on the game's soil); d1
                                             short_dA, short_dB, short_dC with round 2's short as context

The checks:
  - the bald head keeps every pixel of her head part that is not her bob (the face, the eyes, the neck): 0 px changed;
  - the bald head under her bob's hair (sheet.key_drawing, as the sheet writer splits it) gives her head part again: 0 px,
    at every head key her body has (so the bald base can lie under her locked bob in every clip);
  - each hair item: only the hair letters A-F and the outline o; no soft alpha (letters only); nothing outside her head
    part's box (a drill item in hair_f.RISE_OF may stand that many rows over its top: drill d3's taller short_dH); no
    fill pixel open to the outside (the outline only on the silhouette), checked on the composed head,
    except the selective outline (round 2): the hair's deep step B may stand for the outline on a lit edge, a pixel open
    only upward or leftward (the light is top left in every facing); open downward or rightward (the shadow side, the
    base) it must be the outline o;
  - each hair item on the bald head: no gap (a transparent pixel inside the item's silhouette over the head) and no
    doubled outline (an outline pixel of the item beside an outline pixel of the bald head with no fill between them
    along the item's edge: two dark rows), and the item never covers her eyes (w g i j) or her mouth (p);
  - her idle frame 0 in each facing, worn with each item, passes core.lint (no fill open to the outside).
The drill items (hair_f.FACINGS_OF) are checked in their own facings only, and an item with its own outline letter
(hair_f.OUTLINE_OF: the drill's short_dC to short_dH and, from round 3, the four round items outline their silhouette
in the hair's darkest step A, as Sun Haven outlines a hair in its own dark; the coordinator's ruling for every hair
from d2 on) may put that letter anywhere on its silhouette, as 'o'.
Nothing is drawn here: every pixel is one typed in hair_f.py or grids_f.py.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
import core as C
import sample as SM
import sheet as SH
import grids_f as F
import hair_f as HF

B = 'f'
FACINGS = 'SENW'
HAIR_LETTERS = set('ABCDEF')
FACE_LETTERS = set('wgijp')
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
TODAY = os.path.join(ROOT, 'spr', 'lpc', 'pl')
TODAY_ROW = {'N': 8, 'W': 9, 'S': 10, 'E': 11}       # today's idle rows (spr/lpc/farmer.json), frame 0
BG = (58, 56, 62, 255)


# ---- her head key at rest, split as the sheet writer splits it (sheet.key_drawing): her bob is the hair layer
def head_split(f, key=None):
    """(letters, layer per pixel) of her head part for a head key (default: the facing at rest), in frame space"""
    parts = SH.head_key_parts(B)[key or f]
    rows, x0, y0 = parts['head']
    ch, own = SH.compose_owned([(rows, x0, y0)])
    return ch, SH.assign(ch, own, B, {0: None}), (x0, y0, len(rows[0]), len(rows))


def head_box(f):
    x0, y0, rows = getattr(F, 'HEAD_' + f)
    rows = C.part(rows)
    return x0, y0, len(rows[0]), len(rows)


def bald(f):
    x0, y0, rows = HF.BALD[f]
    return C.part(rows), x0, y0


def bob(f, key=None):
    """her locked bob's hair at a head key, as a part (rows, x0, y0) in her head part's box"""
    ch, lay, (x0, y0, w, h) = head_split(f, key)
    rows = [''.join(ch[y, x] if lay[y, x] == 'hair' else '.' for x in range(x0, x0 + w)) for y in range(y0, y0 + h)]
    return rows, x0, y0


def item(hid, f):
    """a hair item's part at facing f (rest): 'bob' is her locked bob, 'bald' none"""
    if hid == 'bald':
        return None
    if hid == 'bob':
        return bob(f)
    x0, y0, rows = HF.HAIR[hid][f]
    return C.part(rows), x0, y0


def head_layers(hid, f):
    """the head as worn: the bald head, then the item over it (Z base 10 < hair 65)"""
    out = [bald(f)]
    it = item(hid, f)
    return out + ([it] if it else [])


def frame(hid, f):
    """her idle frame 0 facing f (her locked parts, sample.idle_rest) with her head part replaced by the bald head and
    the item. With 'bob' it is her locked idle frame 0 again (check)"""
    L = SM.idle_rest(B, f)
    head = C.part(getattr(F, 'HEAD_' + f)[2])
    i = [k for k, l in enumerate(L) if l[0] == head]
    assert len(i) == 1, (f, i)
    return L[:i[0]] + head_layers(hid, f) + L[i[0] + 1:]


def rgba(chars):
    return C.render(chars, C.PAL[B])


def today_frame(hid, f):
    """today's same item worn at rest (the shipped 1x sheets, read only): pl_base under pl_hair_<id>, idle frame 0;
    'bald' is the base alone; 'bob' today's bob"""
    r = TODAY_ROW[f]
    base = Image.open(os.path.join(TODAY, 'pl_base.png')).convert('RGBA').crop((0, r * 64, 48, r * 64 + 64))
    if hid != 'bald':
        hair = Image.open(os.path.join(TODAY, 'pl_hair_%s.png' % hid)).convert('RGBA').crop((0, r * 64, 48, r * 64 + 64))
        base.alpha_composite(hair)
    return np.array(base)


# ---- checks
def ids():
    """the round items (drawn in all four facings); the drill items are drill_ids()"""
    return [h for h in getattr(HF, 'HAIR', {}) if h not in getattr(HF, 'FACINGS_OF', {})]


def drill_ids():
    return [h for h in getattr(HF, 'HAIR', {}) if h in getattr(HF, 'FACINGS_OF', {})]


def facings_of(hid):
    return getattr(HF, 'FACINGS_OF', {}).get(hid, FACINGS)


def outline_of(hid):
    return getattr(HF, 'OUTLINE_OF', {}).get(hid, 'o')


def check_bald():
    bad = 0
    for f in FACINGS:
        rows, x0, y0 = bald(f)
        if (x0, y0, len(rows[0]), len(rows)) != head_box(f):
            print('bald', f, 'box', (x0, y0, len(rows[0]), len(rows)), 'is not her head part\'s', head_box(f))
            bad += 1
            continue
        b = C.compose([(rows, x0, y0)])
        if set(np.unique(b)) - set('.o1234') - FACE_LETTERS - set('b'):
            print('bald', f, 'letters outside the base', set(np.unique(b)) - set('.o1234wgijpb'))
            bad += 1
        # every key of her body at this facing (rest, lag, the breath's, the flung-up tips): the face kept, and bald +
        # the bob's hair == the head part. Round 1 draws the rest keys, so only the rest key must pass; a key whose face
        # differs from the rest key's (grids_f.HEM_E_UP's row y30 is typed 1 px left of HEAD_E's) needs a bald key of
        # its own when the animation rounds draw the other keys: reported, not failed
        keys = [k for k in SH.head_key_parts(B) if k.split('_')[0] == f]
        ok = []
        for key in keys:
            ch, lay, _ = head_split(f, key)
            base = lay == 'base'
            moved = int((b[base] != ch[base]).sum())
            comp = b.copy()
            comp[lay == 'hair'] = ch[lay == 'hair']
            diff = int((comp != ch).sum())
            if moved or diff:
                print('bald %s under key %s: %d of its face pixels differ from the rest key\'s, bald + bob against the '
                      'head part %d px%s' % (f, key, moved, diff, '' if key != f else ' (FAIL)'))
                bad += key == f
            else:
                ok.append(key)
        print('bald %s: her face kept, bald + bob = her head part, 0 px, at %d of %d keys (%s)'
              % (f, len(ok), len(keys), ' '.join(ok)))
    return bad


def check_item(hid):
    bad = 0
    ol = outline_of(hid)
    for f in facings_of(hid):
        it = item(hid, f) if f in HF.HAIR.get(hid, {}) or hid in ('bob', 'bald') else None
        if it is None:
            print(hid, f, 'not drawn')
            bad += 1
            continue
        rows, x0, y0 = it
        bx, by, bw, bh = head_box(f)
        rise = getattr(HF, 'RISE_OF', {}).get(hid, 0)
        if x0 < bx or y0 < by - rise or x0 + len(rows[0]) > bx + bw or y0 + len(rows) > by + bh:
            print(hid, f, 'outside her head part\'s box', (x0, y0, len(rows[0]), len(rows)), (bx, by, bw, bh),
                  'rising %d' % rise if rise else '')
            bad += 1
        own = C.compose([(rows, x0, y0)])
        letters = set(np.unique(own)) - {'.'}
        if letters - HAIR_LETTERS - {'o'}:
            print(hid, f, 'letters that are not the hair\'s or the outline', sorted(letters - HAIR_LETTERS - {'o'}))
            bad += 1
        head = C.compose(head_layers(hid, f))
        bl = C.compose([bald(f)])
        m = own != '.'
        # the outline only on the silhouette of the head as worn; round 2's selective outline: the hair's deep step B may
        # stand for the outline on a LIT edge (open only upward or leftward, the light being top left in every facing),
        # never on the shadow side or the base (open rightward or downward: the full outline there)
        pr = [p for p in C.lint(head, edge_ok={'o', ol}) if m[p[2], p[1]] and not lit_deep(head, p[1], p[2])]
        if pr:
            print(hid, f, 'fill open to the outside', [(x, y, c) for _, x, y, c in pr][:12])
            bad += 1
        # never over her eyes or her mouth
        cov = [(x, y) for y, x in zip(*np.nonzero(m)) if bl[y, x] in FACE_LETTERS]
        if cov:
            print(hid, f, 'covers her eyes or mouth at', cov[:8])
            bad += 1
        # gaps: an empty pixel with the item on both sides of it in a row or a column, over the head's silhouette
        gaps = []
        for y in range(head.shape[0]):
            for x in range(head.shape[1]):
                if head[y, x] != '.':
                    continue
                row = m[y, :x].any() and m[y, x + 1:].any()
                col = m[:y, x].any() and m[y + 1:, x].any()
                near = any(0 <= y + dy < head.shape[0] and 0 <= x + dx < head.shape[1] and m[y + dy, x + dx]
                           for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)))
                if near and row and col:
                    gaps.append((x, y))
        if gaps:
            print(hid, f, 'gaps (empty pixels inside the item)', gaps[:8])
            bad += 1
        # doubled outline: an outline pixel of the item and an outline pixel of the bald head that shows beside it, on
        # the silhouette (both open to the outside): two dark pixels side by side round the edge
        dbl = []
        for y, x in zip(*np.nonzero((own == 'o') | (own == ol))):
            for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                yy, xx = y + dy, x + dx
                if 0 <= yy < head.shape[0] and 0 <= xx < head.shape[1] and own[yy, xx] == '.' and bl[yy, xx] == 'o' \
                        and doubled(head, own, bl, (x, y, xx, yy)):
                    dbl.append((x, y, xx, yy))
        if dbl:
            print(hid, f, 'doubled outline', dbl[:8])
            bad += 1
        fr = C.compose(frame(hid, f))
        pr = C.lint(fr)
        if pr:
            print(hid, f, 'idle frame 0: fill open to the outside', [(x, y, c) for _, x, y, c in pr][:12])
            bad += 1
    if not bad:
        rise = getattr(HF, 'RISE_OF', {}).get(hid, 0)
        print('%s: %s in her head box%s, hair letters and the outline only%s, no gap, no doubled outline, clear of the '
              'eyes and mouth, idle frame 0 lint clean' % (hid, ' '.join(facings_of(hid)),
                                                           ' (standing %d rows over its top, the drill\'s rise)' % rise
                                                           if rise else '',
                                                           '' if ol == 'o' else ' (its own outline %s)' % ol))
    return bad


def lit_deep(head, x, y):
    """a silhouette pixel in the hair's deep step B that is open to the outside only upward or leftward (a lit edge, the
    light top left): round 2's selective outline. Open downward or rightward it is the shadow side or the base, which keep
    the full outline"""
    if head[y, x] != 'B':
        return False
    H_, W_ = head.shape

    def open_(dy, dx):
        yy, xx = y + dy, x + dx
        return not (0 <= yy < H_ and 0 <= xx < W_) or head[yy, xx] == '.'
    return (open_(-1, 0) or open_(0, -1)) and not open_(1, 0) and not open_(0, 1)


def doubled(head, own, bl, d):
    """an item outline pixel (x, y) beside a bald outline pixel (xx, yy) that shows: two dark pixels side by side along the
    silhouette are one edge; a doubled line is an outline lying INSIDE the silhouette right behind the other (one of the
    two not open to the outside), a 2 px dark border"""
    x, y, xx, yy = d
    H, W = head.shape

    def open_(py, px):
        return any(not (0 <= py + a < H and 0 <= px + c < W) or head[py + a, px + c] == '.'
                   for a in (-1, 0, 1) for c in (-1, 0, 1))
    return not (open_(y, x) and open_(yy, xx))


def check():
    bad = check_bald()
    # her locked bob through the same composition is her locked idle frame 0
    for f in FACINGS:
        a = rgba(C.compose(frame('bob', f)))
        t = rgba(C.compose(SM.idle_rest(B, f)))
        n = int((a != t).any(-1).sum())
        print('bob %s: bald + her bob on her idle frame 0 against her locked idle frame 0: %d px different' % (f, n))
        bad += n > 0
    for hid in ids() + drill_ids():
        bad += check_item(hid)
    return bad


# ---- views
def label_sheet(rows, labels, cols, scale, pad=4, tw=64):
    """rows of 48x64 RGBA arrays -> a labelled sheet on a transparent ground (the critic's comparisons are transparent)"""
    fh, fw = rows[0][0].shape[:2]
    W = tw + len(rows[0]) * (fw * scale + pad) + pad
    H = 14 + len(rows) * (fh * scale + pad) + pad
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    x = tw + pad
    for c in cols:
        d.text((x + 2, 2), c, fill=(236, 232, 222, 255))
        x += fw * scale + pad
    y = 14 + pad
    for r, lab in zip(rows, labels):
        d.text((2, y + 2), lab, fill=(236, 232, 222, 255))
        x = tw + pad
        for a in r:
            out.alpha_composite(Image.fromarray(a, 'RGBA').resize((fw * scale, fh * scale), Image.NEAREST), (x, y))
            x += fw * scale + pad
        y += fh * scale + pad
    return out


def view(outdir, hids):
    os.makedirs(outdir, exist_ok=True)
    rows = [[rgba(C.compose(frame(h, f))) for f in FACINGS] for h in hids]
    for nm, fn in (('', None), ('_grey', C.grey), ('_night', C.night)):
        rr = [[fn(a) if fn else a for a in r] for r in rows]
        for s in (1, 4):
            label_sheet(rr, hids, list(FACINGS), s).save(os.path.join(outdir, 'view%s_%dx.png' % (nm, s)))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        sys.exit(1 if check() else 0)
    elif cmd == 'view':
        view(sys.argv[2], sys.argv[3].split(',') if len(sys.argv) > 3 else ['bald', 'bob'] + ids())
    elif cmd == 'judge':
        import hair_judge
        hair_judge.main(sys.argv[2])
    elif cmd == 'drill':
        import hair_judge
        hair_judge.drill(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'd3')
