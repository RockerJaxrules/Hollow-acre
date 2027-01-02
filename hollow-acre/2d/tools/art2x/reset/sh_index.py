#!/usr/bin/env python3
"""sh_index.py: the reset art's index (P1_ROLLOUT.md §4.2 and §4.5), the 1x twin of ../hd_index.py.

    python3 -I sh_index.py            check every sheet in spr/sh/pl and write spr/sh/index.json
    python3 -I sh_index.py --check    check only (exit 1 on any error)
    python3 -I sh_index.py --dir <folder> --check    check another folder of layer sheets (his, in the scratchpad)
    python3 -I sh_index.py --strict   also count a frame today's layer has and this one lacks as an error (a finished
                                      piece; while a piece is part-drawn its missing frames fall back to today's art)

A sheet is spr/sh/pl/pl_<part>_<id>[_<tool>]_<f|m>.png with its JSON (the layer's keys: each slot's colours by step, the
outline, the fixed colours, the derived ones; {"rows":[12,16]} on a tool sheet, and [12,16,4,8] or [12,16,4,8,16,20] on one
whose tool has another swing for what is low (rows 4-7) or tall (16-19; the rod: waiting, bite and landing, and winding in), the file's blocks in that order: nothing plays the
walking sheet's rows there). Each sheet is checked:
  - its size: 432x1856, or 432 by 64 a row it holds for a tool sheet;
  - its frames: each drawn frame is one of today's clip table (spr/lpc/farmer.json: a clip's row holds its frame count),
    and (with --strict) every frame today's plain 1x layer (spr/lpc/pl, the same name without _f/_m) draws is drawn;
  - the feet: a shoe layer's frame ends on the row today's shoe layer's frame ends on (the soles on row 61, the anchor
    on row 60);
  - its colours: only the layer's keys, its fixed and derived colours and the outline;
  - #ff00ff (a hat's cut mark) and the hat's "brim" colour (its brim's shade) only in hats;
  - no soft alpha.
The index lists each sheet with its source, its rows, the frames it draws (a 9-bit mask per row) and its keys, and each
body's data file (body_<f|m>.json). The loader (src/sh1.js) reads only the index; with no sheets listed nothing changes.

P1 B4: the per-frame tool sheets, pl_tool_<kind>_<back|front|smear>_<f|m> (sheet.py from the tool locks), are checked too:
  - their size and rows (432x256, rows 12-15), their frames only the clip table's thrust frames, no soft alpha, no #ff00ff;
  - their colours: only their keys (TOOL_PAL's letters, each at TOOL_PAL's own colour in src/toolfx.js, so the grade's recolour
    finds them), the outline and the fixed colours their JSON lists (the haft's lit edge; the hoe's clods, furrow and pale smear;
    the can's rose greys; the rod's grip and reel greys), which never recolour: the grade's recolour (src/sh1.js) maps only the
    colours of the sheet's keys, so a fixed colour must be no key's colour (it may be one of TOOL_PAL's other colours, as the
    can's rose greys are); and the rod's shaft, its lit edge and dark side ("shaft", exactly toolfx.js ROD_COL's first pair,
    recoloured by the rod's level, no key's, fixed or outline colour; every rod sheet lists it, no other tool's may);
  - a kind's set is whole for its body: back, front and smear, each listing the same frames; and (the axe) its bite,
    pl_tool_<kind>_bite_<f|m>, the cut and the chips the game draws only on the stump they were painted for, listing the same
    frames, present exactly when the body's data gives the kind a "bite";
  - the smear's z: 'top' or 'back' for each frame it draws pixels in (null for a frame with none); the bite's z: 'front' or
    'back' (the part it goes with) for each frame it draws pixels in (null for a frame with none);
  - the body's data (body_<f|m>.json "tools") has a tip [x, y] inside the frame for every frame the set lists, and the anchors;
  - each row the set lists is listed by every one of that body's layer sheets of that tool that lists any frame there
    (a noted mismatch only: the loader's complete-row rule then keeps the row today's, whole);
  - (the axe S and N) where the swing was drawn to stand, in the body's data: "target" per row the set lists ([dx, dy], the
    target's anchor from hers, px), "over" per row with a target (the frames drawn over it, 0-7), "bite" the stump sprites the
    bite fits (each one of spr/lpc/objects.json's stumps).
Their index entries add the tool's kind, the part, (the smear and the bite) z and (the rod) its shaft.
"""
import glob, json, os, re, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
G2D = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SHDIR = os.path.join(G2D, 'spr', 'sh')
PLDIR = os.path.join(SHDIR, 'pl')
TODAY = os.path.join(G2D, 'spr', 'lpc', 'pl')
FW, FH = 48, 64
NAME = re.compile(r'^pl_(base|hair|beard|top|bottom|outer|shoes|hat|glasses|acc)(_[a-z0-9_]+?)??(_hoe|_can|_pick|_axe|_rod)?_(f|m)$')
TOOLNAME = re.compile(r'^pl_tool_(hoe|can|pick|axe|rod)_(back|front|smear|bite)_(f|m)$')
TOOL_PARTS = ('back', 'front', 'smear')
# (P1 B4 axe S and N) a kind's optional part: the bite, drawn only on the stump it was painted for, with the part its z names
OPT_PARTS = ('bite',)
Z_OF = {'smear': ('top', 'back'), 'bite': ('front', 'back')}


def toolfx_pal():
    """src/toolfx.js's TOOL_PAL: letter -> (r, g, b)"""
    js = open(os.path.join(G2D, 'src', 'toolfx.js')).read()
    m = re.search(r'const TOOL_PAL=\{(.*?)\};', js)
    return {k: tuple(int(v) for v in re.findall(r'\d+', c)) for k, c in re.findall(r'(\w):\[([^\]]*)\]', m.group(1))}


def toolfx_rodcol():
    """src/toolfx.js's ROD_COL: per rod level [(light r, g, b), (dark r, g, b)]"""
    js = open(os.path.join(G2D, 'src', 'toolfx.js')).read()
    m = re.search(r'const ROD_COL=(\[.*?\]);', js)
    return [[tuple(c) for c in pr] for pr in json.loads(m.group(1))]


# the tools whose shaft recolours by the tool's own level (the rod: toolfx.js ROD_COL by S.rod), listed on its sheets as "shaft"
SHAFT_KINDS = ('rod',)


def hexrgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def mix(a, b, t):
    pa, pb = hexrgb(a), hexrgb(b)
    return '#%02x%02x%02x' % tuple(int(round(x + (y - x) * t)) for x, y in zip(pa, pb))


def drawn(a, r0, nrows, FW=FW, FH=FH):
    """row -> 9-bit mask of the frames with any opaque pixel (a tool kind's own cell: FW, FH)"""
    out = {}
    for r in range(nrows):
        m = 0
        for c in range(9):
            if a[r * FH:(r + 1) * FH, c * FW:(c + 1) * FW, 3].any():
                m |= 1 << c
        if m:
            out[r0 + r] = m
    return out


def clip_masks():
    """row -> the 9-bit mask of the frames today's clip table has in that row"""
    farmer = json.load(open(os.path.join(G2D, 'spr', 'lpc', 'farmer.json')))
    out = {}
    for clip in farmer['clips'].values():
        for row, n in clip.values():
            out[row] = out.get(row, 0) | (1 << n) - 1
    return out


VALID = clip_masks()


# (OWNER_QUEUE 152) the blocks of rows a tool sheet may hold, in the file's order: the swing, the low one, the tall one
BLOCKS = {None: ([12, 16],), 'hoe': ([12, 16],), 'can': ([12, 16],), 'rod': ([12, 16, 4, 8, 16, 20],), 'pick': ([12, 16], [12, 16, 4, 8]), 'axe': ([12, 16], [12, 16, 4, 8, 16, 20])}
rows_in = lambda b: [r for i in range(0, len(b), 2) for r in range(b[i], b[i + 1])]
THRUST = {r: VALID[12 + r % 4] for b in BLOCKS['axe'] for r in rows_in(b)}         # (every swing has the frames of today's)


def low_row(a, r, c):
    ys = np.nonzero(a[r * FH:(r + 1) * FH, c * FW:(c + 1) * FW, 3].any(1))[0]
    return int(ys.max()) if len(ys) else None


def check_sheet(n, strict):
    errs, notes = [], []
    m = NAME.match(n)
    if not m:
        return None, ['%s: not a layer sheet name (pl_<part>_<id>[_<tool>]_<f|m>)' % n], []
    part, tool = m.group(1), m.group(3) or ''
    js = json.load(open(os.path.join(PLDIR, n + '.json')))
    im = Image.open(os.path.join(PLDIR, n + '.png'))
    rows = js.get('rows')
    if rows and rows not in BLOCKS[tool[1:] or None]:
        errs.append('%s: rows %s (a tool sheet holds rows 12-15: [12,16], the axe and the pick their low and tall swings after them)' % (n, rows))
        return None, errs, notes
    want = (432, FH * len(rows_in(rows))) if rows else (432, 1856)
    if im.size != want:
        errs.append('%s: %dx%d, wanted %dx%d' % (n, im.size[0], im.size[1], *want))
        return None, errs, notes
    a = np.array(im.convert('RGBA'))
    at = rows_in(rows) if rows else list(range(29))
    px = {at[r]: v for r, v in drawn(a, 0, a.shape[0] // FH).items()}
    valid = THRUST if rows else VALID
    # the frames the sheet says it draws (sheet.py writes them: a frame whose layer is all covered is drawn, and empty)
    fr = {int(r): v for r, v in js['frames'].items()} if 'frames' in js else px
    for r, v in px.items():
        if v & ~fr.get(r, 0):
            errs.append('%s: row %d has pixels in frames it does not list (%s)' % (n, r, bin(v & ~fr.get(r, 0))))
    for r in fr:
        if r not in at:
            errs.append('%s: lists row %d, outside its rows' % (n, r))
        elif fr[r] & ~valid.get(r, 0):
            errs.append('%s: row %d draws frames the clip table does not have (%s)' % (n, r, bin(fr[r] & ~valid.get(r, 0))))
    al = a[..., 3]
    if ((al > 0) & (al < 255)).any():
        errs.append('%s: soft alpha in %d px' % (n, int(((al > 0) & (al < 255)).sum())))
    # colours
    ok = {hexrgb(js.get('outline', '#2e1a01'))}
    for k in js.get('keys', {}).values():
        ok |= {hexrgb(c) for c, _ in k['steps']}
    ok |= {hexrgb(c) for c in js.get('fixed', [])}
    ok |= {hexrgb(d[0]) for d in js.get('derive', [])}
    op = al > 0
    cols = {tuple(int(v) for v in p) for p in a[op][:, :3]}
    if part == 'hat':
        ok.add((255, 0, 255))
        if js.get('brim'):
            ok.add(hexrgb(js['brim']))      # the brim's shade, a mark the composer never draws (src/sh1.js shRows)
    elif (255, 0, 255) in cols:
        errs.append('%s: #ff00ff (the hat cut mark) outside a hat' % n)
    bad = cols - ok - {(255, 0, 255)}
    if bad:
        errs.append('%s: %d colours not in its keys: %s' % (n, len(bad), ['#%02x%02x%02x' % c for c in sorted(bad)][:8]))
    # against today's plain layer
    base = n[:-2]
    tp = os.path.join(TODAY, base + '.png')
    if not os.path.exists(tp):
        notes.append('%s: today has no %s (a new item)' % (n, base))
    else:
        t = np.array(Image.open(tp).convert('RGBA'))
        if rows and t.shape[0] == 29 * FH:
            t = t[12 * FH:16 * FH]          # today's older head items keep a whole sheet for a tool: its rows 12-15 count
        if t.shape[:2] != ((4 * FH, a.shape[1]) if rows else a.shape[:2]):         # (a low and a tall swing are his own: today has none)
            errs.append('%s: today\'s %s is %dx%d' % (n, base, t.shape[1], t.shape[0]))
        else:
            tf = drawn(t, at[0], t.shape[0] // FH)
            miss = sum(bin(tf.get(r, 0) & ~fr.get(r, 0)).count('1') for r in tf)
            have = sum(bin(v & tf.get(r, 0)).count('1') for r, v in fr.items() if r in tf)
            (errs if strict and miss else notes).append('%s: %d of today\'s %d frames drawn (%d more)' % (
                n, have, have + miss, sum(bin(v).count('1') for v in fr.values()) - have))
            if part == 'shoes':
                # standing (idle, sit, walk col 0) and side-on walks (rows 1, 3, 5, 7: W and E) stand on the anchor row:
                # the sole's outline on row 61. Walking S or N the planted foot rises up the frame through the stance as
                # the body passes over it (perspective: the ground moves up the frame), so those rows are only noted
                for r, mk in fr.items():
                    for c in range(9):
                        if not mk >> c & 1 or rows and not 12 <= r < 16:
                            continue
                        lo = low_row(a, r - at[0], c)
                        moving = r < 8 and c > 0
                        # P1 B2: a run's flight frame (both feet off the ground) may end above the anchor row where
                        # today's run frame does too (today's side-on run: frames 4 and 8 end on row 59)
                        tlo = low_row(t, r - at[0], c)
                        flight = 4 <= r < 8 and c > 0 and tlo is not None and tlo < 61 and lo is not None and lo < 61
                        if moving and r % 2 == 0:
                            notes.append('%s: row %d col %d ends on row %s (today\'s %s)' % (n, r, c, lo, low_row(t, r - at[0], c)))
                        elif flight:
                            notes.append('%s: row %d col %d ends on row %s, off the ground on a run\'s flight frame (today\'s %s)'
                                         % (n, r, c, lo, tlo))
                        elif r < 12 or r >= 16:
                            if lo != 61:
                                errs.append('%s: row %d col %d ends on row %s, not 61 (the soles under the anchor row 60)' % (n, r, c, lo))
    entry = {'src': 'spr/sh/pl/%s.png' % n, 'rows': rows or [0, 29], 'frames': {str(r): v for r, v in sorted(fr.items())},
             'keys': js.get('keys', {}), 'outline': js.get('outline', '#2e1a01'), 'fixed': js.get('fixed', []),
             'derive': js.get('derive', [])}
    if js.get('brim'):
        entry['brim'] = js['brim']
    return entry, errs, notes


def check_tool_sheet(n):
    """a per-frame tool sheet (P1 B4): -> (index entry, errors, notes)"""
    errs, notes = [], []
    kind, part, b = TOOLNAME.match(n).groups()
    js = json.load(open(os.path.join(PLDIR, n + '.json')))
    im = Image.open(os.path.join(PLDIR, n + '.png'))
    if js.get('rows') not in BLOCKS[kind]:
        errs.append('%s: rows %s (a tool sheet holds rows 12-15: [12,16], the axe and the pick their low and tall swings after them)' % (n, js.get('rows')))
        return None, errs, notes
    at = rows_in(js['rows'])
    if js.get('tool') != kind or js.get('part') != part:
        errs.append('%s: its JSON says tool %r, part %r' % (n, js.get('tool'), js.get('part')))
    # a kind's own cell ("cell": [w, h], absent = 48x64): wider by an even number of columns (half on each side of her 48),
    # taller by rows at the bottom; never smaller. The sheet is 9 x 4 of them
    cell = js.get('cell')
    if cell is not None and not (isinstance(cell, list) and len(cell) == 2 and all(isinstance(v, int) for v in cell)
                                 and cell[0] >= FW and cell[1] >= FH and (cell[0] - FW) % 2 == 0 and cell != [FW, FH]):
        errs.append('%s: cell %r (a tool kind\'s own cell is [w, h], w 48 or more by an even number, h 64 or more; absent for 48x64)'
                    % (n, cell))
        return None, errs, notes
    cw, chh = cell or (FW, FH)
    if im.size != (9 * cw, len(at) * chh):
        errs.append('%s: %dx%d, wanted %dx%d' % (n, im.size[0], im.size[1], 9 * cw, len(at) * chh))
        return None, errs, notes
    a = np.array(im.convert('RGBA'))
    px = {at[r]: v for r, v in drawn(a, 0, len(at), cw, chh).items()}
    fr = {int(r): v for r, v in js.get('frames', {}).items()}
    for r, v in px.items():
        if v & ~fr.get(r, 0):
            errs.append('%s: row %d has pixels in frames it does not list (%s)' % (n, r, bin(v & ~fr.get(r, 0))))
    for r, v in fr.items():
        if r not in at:
            errs.append('%s: lists row %d, outside its rows' % (n, r))
        elif v & ~THRUST.get(r, 0):
            errs.append('%s: row %d draws frames the clip table does not have (%s)' % (n, r, bin(v & ~THRUST.get(r, 0))))
    al = a[..., 3]
    if ((al > 0) & (al < 255)).any():
        errs.append('%s: soft alpha in %d px' % (n, int(((al > 0) & (al < 255)).sum())))
    keys = js.get('keys', {})
    pal = toolfx_pal()
    for k, h in keys.items():
        if k not in pal:
            errs.append('%s: key %r is not one of toolfx.js TOOL_PAL\'s' % (n, k))
        elif hexrgb(h) != pal[k]:
            errs.append('%s: key %s drawn %s, TOOL_PAL has %s (the grade recolour would miss it)' % (n, k, h, pal[k]))
    fixed = {hexrgb(c) for c in js.get('fixed', [])}
    if len({hexrgb(h) for h in keys.values()}) != len(keys) or fixed & {hexrgb(h) for h in keys.values()} or hexrgb(js.get('outline', '#2e1a01')) in fixed | {hexrgb(h) for h in keys.values()}:
        errs.append('%s: a colour is both a key and fixed, or two keys share one' % n)
    # (the rod) its shaft: [lit edge, dark side] as drawn, ROD_COL's first pair, recoloured by the rod's level; none of the other colours
    shaft = js.get('shaft')
    sh = set()
    if shaft is not None:
        rc = toolfx_rodcol()
        if kind not in SHAFT_KINDS:
            errs.append('%s: a shaft on the %s (only the %s recolours a shaft by its level)' % (n, kind, '/'.join(SHAFT_KINDS)))
        elif not (isinstance(shaft, list) and len(shaft) == 2 and [hexrgb(h) for h in shaft] == rc[0]):
            errs.append('%s: shaft %r, not toolfx.js ROD_COL\'s first pair %s (the level\'s recolour would miss it)' % (n, shaft, rc[0]))
        else:
            sh = {hexrgb(h) for h in shaft}
            if len(sh) != 2 or sh & (fixed | {hexrgb(h) for h in keys.values()} | {hexrgb(js.get('outline', '#2e1a01'))}):
                errs.append('%s: a shaft colour is a key\'s, a fixed colour or the outline' % n)
    elif kind in SHAFT_KINDS:
        errs.append('%s: no shaft listed (the %s\'s shaft recolours by its level)' % (n, kind))
    ok = {hexrgb(js.get('outline', '#2e1a01'))} | {hexrgb(h) for h in keys.values()} | fixed | sh
    cols = {tuple(int(v) for v in p) for p in a[al > 0][:, :3]}
    if (255, 0, 255) in cols:
        errs.append('%s: #ff00ff (the hat cut mark) in a tool sheet' % n)
    bad = cols - ok
    if bad:
        errs.append('%s: %d colours not in its keys: %s' % (n, len(bad), ['#%02x%02x%02x' % c for c in sorted(bad)][:8]))
    z = js.get('z')
    if part in Z_OF:
        z = z or {}
        for r, v in fr.items():
            zr = z.get(str(r))
            if not isinstance(zr, list) or len(zr) != 8:
                errs.append('%s: row %d has no z for its 8 frames' % (n, r))
                continue
            for c in range(8):
                has = px.get(r, 0) >> c & 1
                if has and zr[c] not in Z_OF[part]:
                    errs.append('%s: row %d frame %d draws a %s with z %r (%s)' % (n, r, c, part, zr[c], ' or '.join(Z_OF[part])))
                if not has and zr[c] is not None:
                    errs.append('%s: row %d frame %d has z %r and no %s' % (n, r, c, zr[c], part))
    elif z is not None:
        errs.append('%s: z on a %s part (only the smear and the bite have a z)' % (n, part))
    entry = {'src': 'spr/sh/pl/%s.png' % n, 'rows': js['rows'], 'frames': {str(r): v for r, v in sorted(fr.items())},
             'keys': keys, 'outline': js.get('outline', '#2e1a01'), 'fixed': js.get('fixed', []), 'tool': kind, 'part': part}
    if shaft is not None:
        entry['shaft'] = shaft
    if part in Z_OF:
        entry['z'] = z
    if cell:
        entry['cell'] = cell
    return entry, errs, notes


def check_staging(kind, b, T, rows):
    """(P1 B4 axe S and N) where a kind's swing was drawn to stand, in body_<b>.json tools._<kind>: "target" {row: [dx, dy]} for rows
    the set lists, "over" {row: [frames 0-7]} for rows with a target, "bite" [stump sprites of spr/lpc/objects.json]"""
    errs = []
    tg, ov, bt = T.get('target'), T.get('over'), T.get('bite')
    w = 'body_%s.json: tools._%s' % (b, kind)
    if tg is not None and not (isinstance(tg, dict) and all(r in rows and isinstance(v, list) and len(v) == 2 and all(isinstance(q, int) for q in v)
                                                            for r, v in tg.items())):
        errs.append('%s: target %r (per row the set lists, [dx, dy] in px)' % (w, tg))
    if ov is not None and not (isinstance(ov, dict) and all((r in (tg or {}) or r in (T.get('stand') or {})) and isinstance(v, list) and all(isinstance(q, int) and 0 <= q < 8 for q in v)
                                                            for r, v in ov.items())):
        errs.append('%s: over %r (per row with a target, frames 0-7)' % (w, ov))
    if bt is not None:
        O = json.load(open(os.path.join(G2D, 'spr', 'lpc', 'objects.json')))
        if not (isinstance(bt, list) and bt and all(isinstance(n, str) and n.startswith('stump') and n in O for n in bt)) or tg is None:
            errs.append('%s: bite %r (the stump sprites it fits, with a target)' % (w, bt))
    # (the can S and N) a row's own water: "stream" {row: [dx, dy]} from the tip (dy null: the row the game aims at) and "water"
    # {row: [8 frames of 'first', 'full', 'last' or null]} for the rows with a stream
    st, wa = T.get('stream'), T.get('water')
    if st is not None and not (isinstance(st, dict) and all(r in rows and isinstance(v, list) and len(v) == 2 and isinstance(v[0], int)
                                                            and (v[1] is None or isinstance(v[1], int)) for r, v in st.items())):
        errs.append('%s: stream %r (per row the set lists, [dx, dy] from the tip; dy null = the row the game aims at)' % (w, st))
    if (wa is not None or st is not None) and not (isinstance(wa, dict) and set(wa) == set(st or {}) and all(
            isinstance(v, list) and len(v) == 8 and all(q in (None, 'first', 'full', 'last') for q in v) for v in wa.values())):
        errs.append('%s: water %r (per row with a stream, 8 frames of first, full, last or null)' % (w, wa))
    return errs


def check_tool_sets(idx, bodies):
    """each kind's per-frame tool sheets are a whole set with one frame list, and the body's data has their tips and anchors"""
    errs, notes = [], []
    sets = {}
    for n, e in idx.items():
        m = TOOLNAME.match(n)
        if m:
            sets.setdefault((m.group(1), m.group(3)), {})[m.group(2)] = e
    for (kind, b), S in sorted(sets.items()):
        miss = [p for p in TOOL_PARTS if p not in S]
        if miss:
            errs.append('pl_tool_%s_*_%s: no %s sheet' % (kind, b, '/'.join(miss)))
            continue
        frs = {p: S[p]['frames'] for p in TOOL_PARTS + OPT_PARTS if p in S}
        if len({json.dumps(v, sort_keys=True) for v in frs.values()}) > 1:
            errs.append('pl_tool_%s_*_%s: %s list different frames %s' % (kind, b, ', '.join(frs), frs))
        d = bodies.get(b)
        T = ((d or {}).get('tools') or {}).get('_' + kind) or {}
        # (the axe S and N) the bite sheet exactly when the body's data gives the kind a bite, and the staging's form
        if ('bite' in S) != ('bite' in T):
            errs.append('pl_tool_%s_*_%s: %s' % (kind, b, 'a bite sheet, and body_%s.json gives the %s no bite' % (b, kind) if 'bite' in S
                                                   else 'body_%s.json gives the %s a bite, and there is no bite sheet' % (b, kind)))
        errs += check_staging(kind, b, T, frs['back'])
        for r, m in frs['back'].items():
            tip = (T.get('tip') or {}).get(r)
            anc = (T.get('anc') or {}).get(r) or {}
            for c in range(9):
                if not m >> c & 1:
                    continue
                t = tip[c] if isinstance(tip, list) and c < len(tip) else None
                cw, chh = S['front'].get('cell') or (FW, FH)        # (the kind's own cell: the tip lies in it, counted from her frame)
                ex = (cw - FW) // 2
                if not (isinstance(t, list) and len(t) == 2 and -ex <= t[0] < FW + ex and 0 <= t[1] < chh):
                    errs.append('body_%s.json: tools._%s has no tip inside the %s for row %s frame %d (%r)' % (
                        b, kind, 'frame' if not ex and chh == FH else 'kind\'s %dx%d cell' % (cw, chh), r, c, t))
                a = anc.get(str(c))
                if not (isinstance(a, list) and len(a) == 4):
                    errs.append('body_%s.json: tools._%s has no face anchor for row %s frame %d' % (b, kind, r, c))
            # the body's own sheets of this tool: a row the set lists, listed whole by each that lists it at all
            for n, e in idx.items():
                mm = NAME.match(n)
                if mm and mm.group(3) == '_' + kind and mm.group(4) == b:
                    v = int(e['frames'].get(r, 0))
                    if v and v & m != m:
                        notes.append('%s: row %s lists %s, its tool set %s (the row stays today\'s, whole)' % (n, r, bin(v), bin(m)))
        notes.append('pl_tool_%s_*_%s: rows %s per frame (%s), tips and anchors%s in body_%s.json' % (
            kind, b, ', '.join('%s %s' % (r, bin(m)) for r, m in sorted(frs['back'].items())), ', '.join(frs),
            ', target, over and bite' if 'bite' in T else '', b))
    return errs, notes


def main():
    global PLDIR
    if '--dir' in sys.argv:
        PLDIR = os.path.abspath(sys.argv[sys.argv.index('--dir') + 1])
        if '--check' not in sys.argv:
            raise SystemExit('--dir checks only (--check): the index lists spr/sh/pl alone')
    check_only = '--check' in sys.argv
    strict = '--strict' in sys.argv
    if not os.path.isdir(PLDIR):
        print('no spr/sh/pl: nothing to index')
        if not check_only:
            os.makedirs(SHDIR, exist_ok=True)
            json.dump({'v': 1, 'pl': {}, 'body': {}}, open(os.path.join(SHDIR, 'index.json'), 'w'))
        return 0
    names = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(PLDIR, 'pl_*.json')))
    idx, errs, notes = {}, [], []
    for n in names:
        if not os.path.exists(os.path.join(PLDIR, n + '.png')):
            errs.append('%s: JSON without its PNG' % n)
            continue
        e, er, no = check_tool_sheet(n) if TOOLNAME.match(n) else check_sheet(n, strict)
        errs += er
        notes += no
        if e:
            idx[n] = e
    for p in glob.glob(os.path.join(PLDIR, 'pl_*.png')):
        if not os.path.exists(p[:-4] + '.json'):
            errs.append('%s: PNG without its JSON' % os.path.basename(p))
    # a body's layer set is whole: each sheet has its five tool sheets
    for n in idx:
        m = NAME.match(n)
        if not m or m.group(3):
            continue
        for t in ('_hoe', '_can', '_pick', '_axe', '_rod'):
            tn = n[:-2] + t + n[-2:]
            if tn not in idx:
                errs.append('%s: no %s' % (n, tn))
    body = {}
    for b in 'fm':
        p = os.path.join(PLDIR, 'body_%s.json' % b)
        if os.path.exists(p):
            d = json.load(open(p))
            if d.get('body') != b:
                errs.append('body_%s.json: its body is %r' % (b, d.get('body')))
            body[b] = 'spr/sh/pl/body_%s.json' % b
    for b in {n[-1] for n in idx}:
        if b not in body:
            errs.append('sheets for body %s without body_%s.json' % (b, b))
    bd = {b: json.load(open(os.path.join(PLDIR, 'body_%s.json' % b))) for b in body}
    er, no = check_tool_sets(idx, bd)
    errs += er
    notes += no
    for x in notes:
        print('note', x)
    for x in errs:
        print('ERROR', x)
    print('%d sheets, %d bodies, %d errors' % (len(idx), len(body), len(errs)))
    if not check_only and not errs:
        out = {'v': 1, 'fw': FW, 'fh': FH, 'pl': idx, 'body': body}
        json.dump(out, open(os.path.join(SHDIR, 'index.json'), 'w'), separators=(',', ':'), sort_keys=True)
        print('wrote spr/sh/index.json')
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main())
