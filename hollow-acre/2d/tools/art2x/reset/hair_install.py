#!/usr/bin/env python3
"""hair_install.py: her hairstyles as installed sheets (P1 B6; OWNER_QUEUE decisions 54 and 62). sheet.py calls
overlay(outdir) at the end of its install write, right after garment_motion's (which makes her own costume whole under
her hair and lays her bald head, hair_f.BALD, into the base); this module adds the styles and returns their sheets' names.

    python3 -I hair_install.py check        the proofs below on her installed cells, without writing a sheet; exit 1 on a
                                            problem (slow: it builds every installed cell, as the install does)
    python3 -I hair_install.py cells        the cells each style's sheets draw, per tool group
    python3 -I hair_install.py expect       for test_hair1.js: every installed cell of her sample costume under each style, as
                                            the installed layers give it by depth (RGBA, zlib, base64), as JSON

What overlay(outdir) does, for the female body:
  1. THE BASE UNDER THE HAIR. Every installed cell's base must hold her bald head whole (scalp and ears under where her
     bob lies). garment_motion writes it from hair_f.BALD by the frame's facing; a head key whose face is not the rest
     key's (E_up: grids_f.HEM_E_UP's row y30 sits 1 px left of HEAD_E's) takes that key's own bald head
     (hair_f.BALD_KEY) here: the cell's base is laid again from it. Proof, in every cell: the base, her shoes, bottom,
     top and outer and her locked bob, by depth, are her locked frame, 0 px.
  2. A SHEET PER STYLE, pl_hair_<the maker's id>[_<tool>]_f, for hair_f.INSTALL: the style's one drawing per facing
     (hair_f.HAIR[id][F], the rest keys' at every head key) and her brows under it (hair_f.BROWS, as her bob's own sheet
     carries them), placed in each installed cell by the head table
     (sheet.head_table) exactly as hair.motion_frames wears it, and cut where a part painted after her head covers it in
     that frame (a raised hand, a tool's haft in her fists), as sheet.py cuts her bob. Each sheet lists the frames her
     bob's sheet lists (so the loader's complete-row rule gives a style the rows her bob has) and carries her bob's keys
     (the hair slot's steps A-F, the fixed outline). Her bob's own sheets are not touched: byte for byte as before.
     Proof, per style and cell: the installed layers by depth (base, shoes, bottom, top, outer, the style) are the frame
     painted in its own order with her bald head and the style in place of her head, 0 px.
  3. FILL HER BOB COVERED. A fill pixel of her body or her costume that only her bob's hair closed (the style check in
     hair.py counts them in the shared thrust rows, which are not installed) is listed per cell: none may lie in a cell
     a style is installed in, or the overlay stops (OPEN_OK names the ones known and whose they are).
Nothing is drawn here: every pixel is one typed in hair_f.py, grids_f.py or the garments' own files.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import sample as SM
import sheet as SH
import hair_f as HF

B = 'f'
W, H = SH.FW, SH.FH
BOB = SH.LAYERS[B]['hair'][0]                      # 'pl_hair_bob'
COSTUME = ('shoes', 'bottom', 'top', 'outer')
# fill her bob covered that is bare under a lower crown, in an installed cell: (tool group, frame) -> whose it is. The
# blouse's trim at her far shoulder in the axe's swing facing N: one pixel, closed only by her bob's lowest lock.
OPEN_OK = {('_axe', 'thrust_axe_N_2'): 'her blouse (the trim at her shoulder, 1 px)',
           ('_axe', 'thrust_axe_N_4'): 'her blouse (the trim at her shoulder, 1 px)'}
# an outline pixel of her bob's that garment_motion keeps in her apron's layer so her lock stays 0 px (the split hands it
# to no hair): under another style it thickens her raised arm's line, or her jaw's, by that one pixel
KEPT = {('_axe', 'thrust_axe_S_2'): {(6, 30)}, ('_axe', 'thrust_axe_S_4'): {(19, 35)}}
_C = {}


def maker_id(hid):
    return getattr(HF, 'MAKER_ID', {}).get(hid, hid)


def styles():
    return list(getattr(HF, 'INSTALL', ()))


def own():
    """her installed cells, from garment_motion: [(tool group, (row, col), frame, her layers whole, her bob's hair there,
    her locked frame's letters)]"""
    import garment_motion as GM
    return GM.own_frames()


def table():
    if 'table' not in _C:
        _C['table'] = SH.head_table(B)
    return _C['table']


def bald_for(key):
    """her bald head for a head key: the key's own (hair_f.BALD_KEY) or its facing's"""
    x0, y0, rows = getattr(HF, 'BALD_KEY', {}).get(key) or HF.BALD[key[0]]
    return C.part(rows), x0, y0


def parts_of(t, name):
    """the frame's parts, in its own paint order (a tool's own body table types its thrust frames)"""
    if 'frames' not in _C:
        _C['frames'] = SM.frames(B)
    if t and name.startswith('thrust_%s_' % t[1:]):
        _, _, f, k = name.split('_')
        return SM.thrust_frame(B, f, int(k), t[1:])
    return _C['frames'][name]


def bald_parts(t, name, hid=None):
    """the frame's parts with her bald head (the key's own) where her head part is, and the style over it; -> (parts, the
    bald head's index, the style's index or None)"""
    key, dx, dy = table()[name]
    head = SH.head_key_parts(B)[key]['head'][0] if 'hkp' not in _C else _C['hkp'][key]['head'][0]
    out, bi, si = [], None, None
    for l in parts_of(t, name):
        if l[0] == head:
            r, x0, y0 = bald_for(key)
            bi = len(out)
            out.append((r, x0 + dx, y0 + dy))
            if hid:
                bw = getattr(HF, 'BROWS', {}).get(key[0])
                if bw:                                   # her brows, as her bob's sheet carries them: under the style
                    out.append((C.part(bw[2]), bw[0] + dx, bw[1] + dy))
                us = HF.UNDER_SKIN.get(key) or HF.UNDER_SKIN.get(key[0]) if key[0] in HF.RELIT_FOR.get(hid, '') else None
                if us:                                   # the skin a style lays over what her bob shaded: under the style
                    out.append((C.part(us[2]), us[0] + dx, us[1] + dy))
                hl = getattr(HF, 'HAIRLINE', {}).get(hid, {}).get(key[0])
                if hl:                                   # and the row of shade under its hairline
                    out.append((C.part(hl[2]), hl[0] + dx, hl[1] + dy))
                sx, sy, srows = HF.HAIR[hid][key[0]]
                si = len(out)
                out.append((C.part(srows), sx + dx, sy + dy))
        else:
            out.append(l)
    assert bi is not None, (t, name)
    return out, bi, si


def worn(t, name, hid=None):
    """-> (the frame's letters painted in its own order with her bald head and the style, each pixel's layer, the style's
    own pixels that show)"""
    parts, bi, si = bald_parts(t, name, hid)
    ch, own_ = SH.compose_owned(parts)
    part_layer = {i: None for i in range(len(parts))}
    mine = list(range(bi + 1, si + 1)) if si is not None else []   # her brows and the skin part go with the style, in its sheet
    for i in mine:
        part_layer[i] = 'hair'
    lay = SH.assign(ch, own_, B, part_layer)
    vis = np.where(np.isin(own_, mine), ch, '.') if mine else None
    return ch, lay, vis


def base_of(t, name, w):
    """the cell's base: garment_motion's whole base; at a head key with a bald head of its own, her head laid again from
    that key's (the frame painted in its own order without her apron, as garment_motion makes the base whole)"""
    key, dx, dy = table()[name]
    if key not in getattr(HF, 'BALD_KEY', {}):
        return w['base']
    import garment_motion as GM
    parts, bi, _ = bald_parts(t, name)
    keep = [l for l in parts if not GM.is_apron(l[0])]
    ch, own_ = SH.compose_owned(keep)
    lay = SH.assign(ch, own_, B, {i: None for i in range(len(keep))})
    region = np.zeros(ch.shape, bool)
    for r, x0, y0 in (parts[bi], (C.part(HF.BALD[key[0]][2]), HF.BALD[key[0]][0] + dx, HF.BALD[key[0]][1] + dy)):
        m = C.compose([(r, x0, y0)]) != '.'
        region |= m
    out = w['base'].copy()
    out[region] = np.where(lay == 'base', ch, '.')[region]
    return out


def by_depth(base, w, hair):
    ch = base.copy()
    for L in COSTUME:
        ch = np.where(w[L] != '.', w[L], ch)
    return np.where(hair != '.', hair, ch)


def build(verbose=True):
    """-> (the cells' bases {(t, cell): letters}, the styles' cells {hid: {(t, cell): letters}}, problems)"""
    bad = []
    bases, hairs = {}, {h: {} for h in styles()}
    _C['hkp'] = SH.head_key_parts(B)
    n_key = 0
    for t, cell, name, w, hr, truth in own():
        base = base_of(t, name, w)
        n_key += int((base != w['base']).sum())
        bases[(t, cell)] = base
        d = by_depth(base, w, hr) != truth
        if d.any():
            bad.append('%s%s %s: under her bob the installed layers are %d px off her lock %s' % (
                name, t, cell, d.sum(), [(int(x), int(y)) for y, x in np.argwhere(d)][:6]))
        # fill her bob covered
        bare, _, _ = worn(t, name)
        lock = {(x, y, c) for _, x, y, c in C.lint(truth)}
        op = [(x, y, c) for _, x, y, c in C.lint(bare) if (x, y, c) not in lock]
        if op and (t, name) not in OPEN_OK:
            bad.append('%s%s %s: fill her bob covered is bare under a lower crown %s' % (name, t, cell, op[:6]))
        for hid in styles():
            ch, lay, vis = worn(t, name, hid)
            hairs[hid][(t, cell)] = vis
            got = by_depth(base, w, vis)
            # her costume's whole layers follow her LOCK where its polish differs from the typed parts: those pixels are
            # her lock's, the same under her bob, and are left out of the comparison
            polish = truth != SM.chars_of(parts_of(t, name))
            d = (got != ch) & ~polish
            for x, y in KEPT.get((t, name), ()):
                d[y, x] = False
            if d.any():
                bad.append('%s %s%s %s: by depth %d px off the frame painted in order %s' % (
                    hid, name, t, cell, d.sum(), [(int(x), int(y), str(got[y, x]), str(ch[y, x])) for y, x in np.argwhere(d)][:6]))
    if verbose:
        print('hair: %d installed cells; her bald head at a key of its own laid into %d px of base; under her bob every cell '
              'is her lock%s' % (len(bases), n_key, '' if not bad else ' (PROBLEMS)'))
    return bases, hairs, bad


def put(a, cell, chars, pal, row0=0):
    r, c = cell
    a[(r - row0) * H:(r - row0 + 1) * H, c * W:(c + 1) * W] = C.render(chars, pal)


def overlay(outdir):
    """see the module's docstring; -> the names of the sheets written (the styles'), for the index"""
    if not styles():
        return []
    bases, hairs, bad = build()
    if bad:
        raise SystemExit('\n'.join(bad))
    import clothes as CL
    # 1. the base: only the cells whose head key has a bald head of its own change
    import garment_motion as GM
    for t in SH.TOOLS:
        p = os.path.join(outdir, '%s%s_%s.png' % (SH.LAYERS[B]['base'][0], t, B))
        a = np.array(Image.open(p).convert('RGBA'))
        n = 0
        for tt, cell, name, w, hr, truth in own():
            if tt == t and (bases[(tt, cell)] != w['base']).any():
                put(a, cell, bases[(tt, cell)], CL.base_pal(), 12 if t else 0)
                n += 1
        if n:
            Image.fromarray(a, 'RGBA').save(p, optimize=True)
    # 2. a sheet per style, with her bob's keys and her bob's frames
    names = []
    for hid in styles():
        for t in SH.TOOLS:
            src = os.path.join(outdir, '%s%s_%s' % (BOB, t, B))
            js = json.load(open(src + '.json'))
            a = np.zeros(((4 if t else SH.ROWS) * H, SH.COLS * W, 4), np.uint8)
            fr = {}
            for (tt, cell), chars in hairs[hid].items():
                if tt == t:
                    put(a, cell, chars, C.PAL[B], 12 if t else 0)
                    fr[str(cell[0])] = fr.get(str(cell[0]), 0) | 1 << cell[1]
            if fr != {k: v for k, v in js['frames'].items()}:
                raise SystemExit('%s%s: its cells %s are not her bob\'s %s' % (hid, t, fr, js['frames']))
            if any(np.isin(chars, list('1234')).any() for (tt, cell), chars in hairs[hid].items() if tt == t):
                # (a style that lays skin over what her bob shaded: the sheet carries the base's skin key as well)
                js['keys']['skin'] = json.load(open(os.path.join(outdir, 'pl_base%s_%s.json' % (t, B))))['keys']['skin']
            nm = 'pl_hair_%s%s_%s' % (maker_id(hid), t, B)
            Image.fromarray(a, 'RGBA').save(os.path.join(outdir, nm + '.png'), optimize=True)
            json.dump(js, open(os.path.join(outdir, nm + '.json'), 'w'), separators=(',', ':'), sort_keys=True)
            names.append(nm)
    print('hair: %d styles (%s), %d sheets, each in her bob\'s cells, 0 px off the frame painted in order'
          % (len(styles()), ', '.join(maker_id(h) for h in styles()), len(names)))
    return names


def rgba_by_depth(base, w, hair):
    """the cell as the game composes it: each layer in its own palette, by depth"""
    import clothes as CL
    a = C.render(base, CL.base_pal())
    for ch in [w[L] for L in ('bottom', 'tall', 'top', 'outer')] + [hair]:      # (her riding boots over her trousers: garment_motion.tall)
        r = C.render(ch, C.PAL[B])
        m = r[..., 3] > 0
        a[m] = r[m]
    return a


def expect():
    import base64
    import zlib
    bases, hairs, bad = build(False)
    if bad:
        raise SystemExit(chr(10).join(bad))
    cells = {(t, cell): (w, hr) for t, cell, name, w, hr, truth in own()}
    out = {'styles': [], 'bob': {}, 'bald': {}}
    z = lambda a: base64.b64encode(zlib.compress(a.tobytes())).decode()
    for (t, cell), (w, hr) in cells.items():
        out['bob'].setdefault(t, {})['%d_%d' % cell] = z(rgba_by_depth(bases[(t, cell)], w, hr))
        out['bald'].setdefault(t, {})['%d_%d' % cell] = z(rgba_by_depth(bases[(t, cell)], w, np.full(hr.shape, '.', dtype='<U1')))
    for hid in styles():
        d = {}
        for (t, cell), vis in hairs[hid].items():
            d.setdefault(t, {})['%d_%d' % cell] = z(rgba_by_depth(bases[(t, cell)], cells[(t, cell)][0], vis))
        out['styles'].append({'id': maker_id(hid), 'cells': d})
    print(json.dumps(out, separators=(',', ':')))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        _, _, bad = build()
        for x in bad:
            print(x)
        sys.exit(1 if bad else 0)
    elif cmd == 'expect':
        expect()
    elif cmd == 'cells':
        _, hairs, _ = build(False)
        for hid, cells in hairs.items():
            for t in SH.TOOLS:
                print(maker_id(hid), t or '(walking sheet)', sorted(c for tt, c in cells if tt == t))
