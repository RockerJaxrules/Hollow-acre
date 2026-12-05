#!/usr/bin/env python3
"""Check every 2x sheet in 2d/spr/hd/ and write 2d/spr/hd/index.json, the list the game reads with ?hd=1 (see PIPELINE.md).

    python3 hd_index.py            check and write the index
    python3 hd_index.py --check    check only (exit 1 on an error)

For each spr/hd/<name>.png it finds the 1x sprite <name> (spr/lpc/<name>, spr/lpc/pl/<name>, or spr/lpc/objects.json) and checks:
  - the sheet is exactly twice the 1x sheet each way (so every frame is exactly twice the 1x frame, anchor included);
  - which rows are drawn: a row counts only when every frame the 1x row has is drawn, so no frame can go missing in the game;
  - the feet sit where the 1x feet do (the lowest solid pixel of each frame within 2 px of twice the 1x one);
  - soft pixels (alpha other than 0 and 255) and, for player layers, colours outside the layer's 1x palette (those can't be
    recoloured by the character maker): warnings.
For each player layer it also writes spr/hd/pack/<name>.png, the packed copy the game loads (see pack() below).
A sheet for one body is the layer's name plus _f or _m (pl_base_f, pl_top_shirt_m): it is checked against the layer without the
suffix and listed with "of" naming it. An optional spr/hd/<name>.json beside the sheet adds fields to its entry, e.g.
{"placeholder": true, "note": "..."}; for a sprite
the game makes at runtime (no 1x file), it must give "fw" and "fh" (the 2x frame size)."""
import json, os, sys
import numpy as np
from PIL import Image

D2 = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
HD = os.path.join(D2, 'spr', 'hd')
LPC = os.path.join(D2, 'spr', 'lpc')
ROWS_PL = 29                          # the player's sheets: 9 frames of 48x64, 29 rows (tool sheets hold only rows 12-15)
_objs = None


def one_x(name):
    """(png path, fw, fh) of the 1x sprite, or None."""
    global _objs
    for d in (LPC, os.path.join(LPC, 'pl')):
        p = os.path.join(d, name + '.png')
        if os.path.exists(p):
            j = os.path.join(d, name + '.json')
            m = json.load(open(j)) if os.path.exists(j) else {}
            if name.startswith('pl_'):
                return p, 48, 64
            if 'fw' in m:
                return p, m['fw'], m['fh']
            w, h = Image.open(p).size
            return p, w, h
    if _objs is None:
        _objs = json.load(open(os.path.join(LPC, 'objects.json')))
    m = _objs.get(name)
    if m and m.get('src', '').endswith('.png') and os.path.exists(os.path.join(D2, m['src'])):
        return os.path.join(D2, m['src']), m['fw'], m['fh']
    return None


def rgba(p):
    return np.array(Image.open(p).convert('RGBA'))


# ---- the colours a player layer may use: each recolourable slot's five ramp steps (rampRGB) and their outlines (outlineRGB),
# worked out exactly as custom.js does, from the slot base colours in wardrobe378.js (WD_BASE) and custom.js (SHIRT_BASES)
def _hsv(c):
    r, g, b = (v / 255 for v in c)
    mx, mn = max(r, g, b), min(r, g, b)
    d = mx - mn
    h = 0.0
    if d:
        h = ((g - b) / d) % 6 if mx == r else (b - r) / d + 2 if mx == g else (r - g) / d + 4
        h *= 60
        if h < 0:
            h += 360
    return h, (d / mx if mx else 0), mx


def _rgb(h, s, v):
    c = v * s
    x = c * (1 - abs((h / 60) % 2 - 1))
    m = v - c
    r, g, b = [(c, x, 0), (x, c, 0), (0, c, x), (0, x, c), (x, 0, c), (c, 0, x)][min(5, int(h // 60))]
    return tuple(int((q + m) * 255 + .5) for q in (r, g, b))


def _toward(h, t, a):
    d = ((t - h + 540) % 360) - 180
    return t if abs(d) < a else (h + (1 if d > 0 else -1) * a + 360) % 360


def ramp(c):
    h, s, v = _hsv(c)
    cl = lambda x: max(0.0, min(1.0, x))
    mk = lambda t, a, ks, kv, add: _rgb(_toward(h, t, a), cl(s * ks + (.04 if ks > 1 else 0)), cl(v * kv + add))
    return [mk(265, 26, 1.22, .3, 0), mk(265, 16, 1.14, .56, 0), mk(265, 7, 1.06, .79, 0), tuple(c), mk(55, 12, .78, 1.1, .07)]


def outline(c):
    h, s, v = _hsv(c)
    return _rgb(_toward(h, 250, 30), max(0.0, min(1.0, s * 1.15 + .15)), max(.07, v * .26))


def _slots():
    import re
    src = open(os.path.join(D2, 'src', 'wardrobe378.js')).read()
    blk = src[src.index('const WD_BASE={'):]
    blk = blk[:blk.index('};')]
    slots = re.findall(r"(\w+):'#([0-9a-fA-F]{6})'", blk)
    cus = open(os.path.join(D2, 'src', 'custom.js')).read()
    shirt = re.findall(r"'#([0-9a-fA-F]{6})'", cus[cus.index('const SHIRT_BASES='):].split(';')[0])
    return slots + [(f'top_phase{i}', h) for i, h in enumerate(shirt)]


def slot_colours():
    out = set()
    for _, h in _slots():
        R = ramp(tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)))
        out |= set(R) | {outline(x) for x in R}
    return out


def ramps():
    slots = _slots()
    hx = lambda c: '#%02x%02x%02x' % c
    print('slot          deep     shadow   mid      base     light    | outlines of the same five')
    for name, h in slots:
        c = tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
        R = ramp(c)
        print(f'{name:13s} ' + ' '.join(hx(x) for x in R) + ' | ' + ' '.join(hx(outline(x)) for x in R))


# ---- the packed copy the game loads for a player layer: each row's frames cropped to the box all of that row's frames fit in,
# laid side by side, the rows stacked (spr/hd/pack/<name>.png, made here: never edit it). The game puts the full rows back
# together while composing, so a hair sheet decodes to about a tenth of its full size. The full sheet stays the art.
PACK = os.path.join(HD, 'pack')


def pack(n, a, FW, FH, rows, row0, write=True):
    strips, box, ay = [], {}, 0
    for r in rows:
        band = a[(r - row0) * FH:(r - row0 + 1) * FH]
        fr = band[..., 3].reshape(FH, band.shape[1] // FW, FW).any(axis=1)
        ys, xs = np.nonzero(fr.any(axis=1))[0], np.nonzero(fr.any(axis=0))[0]
        if not len(ys):
            continue
        x0, y0, w, h = int(xs.min()), int(ys.min()), int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)
        strip = np.concatenate([band[y0:y0 + h, c * FW + x0:c * FW + x0 + w] for c in range(band.shape[1] // FW)], axis=1)
        strips.append(strip)
        box[str(r)] = [x0, y0, w, h, ay]
        ay += h
    W = max(s_.shape[1] for s_ in strips)
    out = np.zeros((ay, W, 4), np.uint8)
    y = 0
    for s_ in strips:
        out[y:y + s_.shape[0], :s_.shape[1]] = s_
        y += s_.shape[0]
    if write:
        os.makedirs(PACK, exist_ok=True)
        Image.fromarray(out).save(os.path.join(PACK, n + '.png'), optimize=True)
    return {'src': f'spr/hd/pack/{n}.png', 'box': box}


def main():
    if '--ramps' in sys.argv:
        return ramps()
    check = '--check' in sys.argv
    errs, warns, index = [], [], {}
    names = sorted(f[:-4] for f in os.listdir(HD) if f.endswith('.png')) if os.path.isdir(HD) else []
    for n in names:
        side = os.path.join(HD, n + '.json')
        extra = json.load(open(side)) if os.path.exists(side) else {}
        a2 = rgba(os.path.join(HD, n + '.png'))
        H2, W2 = a2.shape[:2]
        ox = one_x(n)
        of = extra.get('of')
        if not ox and not of and n[-2:] in ('_f', '_m') and one_x(n[:-2]):
            of = n[:-2]                   # a body's own sheet: pl_base_f is the female body's 2x pl_base
        if not ox and of:
            ox = one_x(of)
        if ox:
            p1, fw, fh = ox
            a1 = rgba(p1)
            H1, W1 = a1.shape[:2]
            if (W2, H2) != (W1 * 2, H1 * 2):
                errs.append(f'{n}: the sheet is {W2}x{H2}; it must be exactly twice the 1x sheet, {W1*2}x{H1*2}')
                continue
        elif 'fw' in extra and 'fh' in extra:
            a1, fw, fh = None, extra['fw'] // 2, extra['fh'] // 2
        else:
            errs.append(f'{n}: no 1x sprite of that name (spr/lpc, spr/lpc/pl or objects.json) and no fw/fh in {n}.json')
            continue
        FW, FH = fw * 2, fh * 2
        if W2 % FW or H2 % FH:
            errs.append(f'{n}: {W2}x{H2} is not a whole number of {FW}x{FH} frames')
            continue
        row0 = 12 if n.startswith('pl_') and a1 is not None and a1.shape[0] < ROWS_PL * 64 else 0
        rows, partial = [], []
        for r in range(H2 // FH):
            drawn = need = 0
            feet = []
            for c in range(W2 // FW):
                f2 = a2[r * FH:(r + 1) * FH, c * FW:(c + 1) * FW, 3]
                has1 = True if a1 is None else bool(a1[r * fh:(r + 1) * fh, c * fw:(c + 1) * fw, 3].any())
                if not has1:
                    continue
                need += 1
                if f2.any():
                    drawn += 1
                    if a1 is not None:
                        y1 = np.nonzero(a1[r * fh:(r + 1) * fh, c * fw:(c + 1) * fw, 3].any(axis=1))[0].max()
                        y2 = np.nonzero(f2.any(axis=1))[0].max()
                        if y1 >= fh * .85 and abs(y2 - (2 * y1 + 1)) > 2:   # (only where the 1x frame reaches the feet)
                            feet.append(f'frame {c}: lowest pixel {y2}, the 1x frame says {2*y1+1}')
            if drawn and drawn == need:
                rows.append(r + row0)
                if feet:
                    warns.append(f'{n} row {r+row0}: the feet move ({"; ".join(feet[:3])})')
            elif drawn:
                partial.append(r + row0)
        if partial:
            warns.append(f'{n}: rows {partial} are only partly drawn, so the game keeps them 1x until every frame is drawn')
        soft = int(((a2[..., 3] > 0) & (a2[..., 3] < 255)).sum())
        if soft:
            warns.append(f'{n}: {soft} soft (semi-transparent) pixels; keep edges solid unless it is glass, gauze or a soft shadow')
        if n.startswith('pl_') and a1 is not None:
            pal1 = {tuple(c) for c in a1[a1[..., 3] > 0][:, :3]} | slot_colours()
            pal2 = {tuple(c) for c in a2[a2[..., 3] > 0][:, :3]}
            off = pal2 - pal1
            if off:
                warns.append(f'{n}: {len(off)} colours neither in the 1x layer nor in any slot\'s ramp (the character maker cannot recolour them): '
                             + ', '.join('#%02x%02x%02x' % c for c in sorted(off)[:6]))
        if not rows:
            warns.append(f'{n}: no complete row yet, so nothing of it is drawn')
        e = {'src': f'spr/hd/{n}.png', 'scale': 2, 'fw': FW, 'fh': FH, 'rows': rows}
        if of:
            e['of'] = of
        if row0:
            e['row0'] = row0
        e.update({k: v for k, v in extra.items() if k not in ('src', 'scale', 'rows', 'row0')})
        if n.startswith('pl_') and rows:
            e['pack'] = pack(n, a2, FW, FH, rows, row0, write=not check)
        index[n] = e
    for w in warns:
        print('warning:', w)
    for e in errs:
        print('ERROR:', e)
    print(f'{len(index)} sheet(s) ok, {len(errs)} error(s), {len(warns)} warning(s)')
    if not check and os.path.isdir(HD):
        with open(os.path.join(HD, 'index.json'), 'w') as f:
            json.dump(index, f, indent=1, sort_keys=True)
            f.write('\n')
        print('wrote spr/hd/index.json and the packed layers in spr/hd/pack/')
        # packed copies of sheets no longer listed go
        if os.path.isdir(PACK):
            for f in os.listdir(PACK):
                if f.endswith('.png') and f[:-4] not in index:
                    os.remove(os.path.join(PACK, f))
    sys.exit(1 if errs else 0)


if __name__ == '__main__':
    main()
