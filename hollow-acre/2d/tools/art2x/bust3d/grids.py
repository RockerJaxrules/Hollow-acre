#!/usr/bin/env python3
"""Hand-placed pixel grids over the 3D bust (the drills' method change, hair r4 / hands r3 on).

The 3D render is only the underlay (placement, form, light direction); the hair and the hands are typed pixel by pixel as
`.pxg` grids (tools/px/grid.py's format, so `grid.py view` shows one on its own) and written into the bust's material and step
arrays, so the night and wet grades still work. Every finished grid is a kit asset in `bust3d/grids/`.

Extra lines in a .pxg (grid.py skips them):
    at X Y                    the grid's top-left in the cell (176 x 224)
    ramp <mat> <7 chars>      those chars are the material's steps 0-6 (outline, deep/wedge, shadow 2, shadow, base, light,
                              highlight); the bust's material takes their pal colours, so the grid's palette IS the ramp
    map <ch> <mat> <step>     a char drawn in another material's existing step (skin in a cast shadow, a cloth under a hand)
    erase <ch>                that char clears the pixel (a cut in the underlay's silhouette)
    remap <mat> <from> <to> <part>   the underlay's own steps of a material moved within one body part (a forearm onto the skin's
                              middle tones): each step in <from> becomes the step at the same place in <to>
    front x0 y0 x1 y1         (grid coords, inclusive) here the grid paints over the body too; elsewhere the torso, neck, arms
                              and garments (and their outline) stay in front of it: hair hangs BEHIND them by default
    '.'                       leaves the underlay as it is (skin through a stubble edge, the face under a gap)
A char with a pal colour and no ramp or map is written as a fixed colour (s.extra).

    python3 grids.py under <cid> <out.png> x0,y0,x1,y1    the underlay (the variant with its grids off) at 4x with a cell grid
    python3 grids.py view  <cid> <out.png> x0,y0,x1,y1    the finished crop at 1x, 4x (cell grid) and grey
    python3 grids.py ascii <cid> x0,y0,x1,y1              the underlay as letters (h skin, b body, o outline, g glasses, . empty)
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
GRIDS = os.path.join(HERE, 'grids')
sys.path.insert(0, os.path.normpath(os.path.join(HERE, '..', '..', 'px')))
import grid as pxg   # noqa: E402

BODY = ('torso', 'armR', 'armL', 'apron', 'kerch', 'rollR', 'rollL', 'collar')


def load(path):
    if not os.path.isabs(path): path = os.path.join(GRIDS, path)
    meta = pxg.parse(path)
    g = dict(meta=meta, at=(0, 0), ramps={}, maps={}, erase=set(), fronts=[], remaps=[], path=path)
    for raw in open(path):
        t = raw.split('#', 1)[0].split()
        if not t: continue
        if t[0] == 'at': g['at'] = (int(t[1]), int(t[2]))
        elif t[0] == 'ramp': g['ramps'][t[1]] = t[2]
        elif t[0] == 'map': g['maps'][t[1]] = (t[2], int(t[3]))
        elif t[0] == 'erase': g['erase'] |= set(t[1:])
        elif t[0] == 'front': g['fronts'].append(tuple(int(v) for v in t[1:5]))
        elif t[0] == 'remap': g['remaps'].append((t[1], t[2], t[3], t[4]))
    g['chars'] = compose(meta)
    return g


def compose(meta):
    """the grid and its stamps as chars (grid.py's render, one level down: modules over the grid in order, flips, shade on digits)"""
    rows = [list(r) for r in meta['grid']]; h = len(rows); w = len(rows[0]) if h else 0
    for name, sx, sy, fl, vf, sh in meta['stamps']:
        if name.startswith('__'): raise SystemExit('grids: masses and auto outlines are not hand-placed; type the pixels')
        m = meta['mods'][name][::-1] if vf else meta['mods'][name]
        for y, row in enumerate(m):
            r = row[::-1] if fl else row
            for x, ch in enumerate(r):
                if ch in '. ' or not (0 <= sx + x < w and 0 <= sy + y < h): continue
                if sh and ch.isdigit() and ch != '0': ch = str(max(1, min(6, int(ch) + sh)))
                rows[sy + y][sx + x] = ch
    return [''.join(r) for r in rows]


def apply(s, path):
    """write one grid into a finished bust (called after the hand touches, before the face)"""
    import kit
    from px import shift
    g = load(path); X0, Y0 = g['at']; pal = g['meta']['pal']
    look = {}
    for mat, chs in g['ramps'].items():
        mt = s.mats[s.mid[mat]]
        mt.cols = [tuple(pal[c][:3]) for c in chs]; mt.outline = mt.cols[0]
        for i, c in enumerate(chs): look[c] = (s.mid[mat], i)
    for c, (mat, st) in g['maps'].items(): look[c] = (s.mid[mat], st)
    for mat, fr, to, part in g['remaps']:
        sel = (s.M == s.mid[mat]) & s.ids(part) & s.alpha & ~s.keep; S0 = s.S.copy()
        for a, b in zip(fr, to): s.S[sel & (S0 == int(a))] = int(b)
    H, W = s.M.shape
    body = s.ids(*BODY) & s.alpha
    near = shift(body, 0, 1, False) | shift(body, 0, -1, False) | shift(body, 1, 0, False) | shift(body, -1, 0, False)
    guard = body | (near & ~s.alpha & (s.outside > 0))
    front = np.zeros_like(guard)
    for x0, y0, x1, y1 in g['fronts']: front[max(0, Y0 + y0):Y0 + y1 + 1, max(0, X0 + x0):X0 + x1 + 1] = True
    hair = {s.mid[n] for n, m in s.C['mats'].items() if m.get('kind') == 'hair'}
    n = 0
    for y, row in enumerate(g['chars']):
        Y = Y0 + y
        if not 0 <= Y < H: continue
        for x, ch in enumerate(row):
            X = X0 + x
            if ch in '. ' or not 0 <= X < W or (guard[Y, X] and not front[Y, X]): continue
            s.extra.pop((Y, X), None); s.outside[Y, X] = 0; s.line[Y, X] = 0; s.keep[Y, X] = True; n += 1
            if ch in g['erase']:
                s.M[Y, X] = 0; s.alpha[Y, X] = False; continue
            s.alpha[Y, X] = True
            if ch in look:
                s.M[Y, X], s.S[Y, X] = look[ch]
                if s.M[Y, X] in hair: s.id[Y, X] = kit.ID['hairbase']
            else:
                s.M[Y, X] = 0; s.extra[(Y, X)] = tuple(pal[ch][:3])
    return n


# ---------------------------------------------------------------- looking
def _crop(img, box):
    import bust3d
    x0, y0, x1, y1 = box
    return bust3d.on_bg(img)[y0:y1, x0:x1]


def _gridded(c, box, k=4, step=8):
    """k x, a thin line every px of the cell's own coordinates and a labelled one every `step`"""
    from PIL import Image, ImageDraw
    x0, y0 = box[:2]
    im = Image.fromarray(np.repeat(np.repeat(c, k, 0), k, 1)); d = ImageDraw.Draw(im)
    for X in range(x0, box[2] + 1):
        if X % step == 0:
            d.line([((X - x0) * k, 0), ((X - x0) * k, im.height)], fill=(0, 255, 255)); d.text(((X - x0) * k + 1, 1), str(X), fill=(255, 255, 0))
    for Y in range(y0, box[3] + 1):
        if Y % step == 0:
            d.line([(0, (Y - y0) * k), (im.width, (Y - y0) * k)], fill=(0, 255, 255)); d.text((1, (Y - y0) * k + 1), str(Y), fill=(255, 255, 0))
    return im


def cell_without(cid):
    import bust3d, chars
    C = chars.CHARS[cid]; gs = C.get('grids'); C['grids'] = []
    try: return bust3d.cell(cid)
    finally: C['grids'] = gs


def under(cid, out, box):
    _gridded(_crop(cell_without(cid), box), box).save(out); print(out)


def view(cid, out, box, k=4):
    import bust3d
    from PIL import Image
    img = bust3d.cell(cid); c = _crop(img, box)
    big = _gridded(c, box, k)
    g = (bust3d.grey(c) if hasattr(bust3d, 'grey') else c)
    g = np.asarray(g); g = g if g.ndim == 3 else np.stack([g] * 3, -1)
    o = Image.new('RGB', (c.shape[1] * 2 + 12 + big.width, max(big.height, c.shape[0])), (40, 30, 24))
    o.paste(Image.fromarray(c), (0, 0)); o.paste(Image.fromarray(g.astype(np.uint8)[..., :3]), (c.shape[1] + 6, 0)); o.paste(big, (c.shape[1] * 2 + 12, 0))
    o.save(out); print(out, o.size)


def ascii_under(cid, box):
    import bust3d, chars
    C = chars.CHARS[cid]; gs = C.get('grids'); C['grids'] = []
    try: b = bust3d.bust(cid)
    finally: C['grids'] = gs
    x0, y0, x1, y1 = box
    skin = {b.mid[n] for n, m in b.C['mats'].items() if m.get('kind') == 'skin'}
    body = b.ids(*BODY)
    for y in range(y0, y1):
        r = []
        for x in range(x0, x1):
            if (y, x) in b.extra: r.append('g')
            elif b.M[y, x] in skin and not body[y, x]: r.append('o' if b.S[y, x] == 0 else 'h')
            elif b.alpha[y, x]: r.append('b')
            elif b.outside[y, x]: r.append('o')
            else: r.append('.')
        print('%3d %s' % (y, ''.join(r)))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'under': under(sys.argv[2], sys.argv[3], tuple(int(v) for v in sys.argv[4].split(',')))
    elif cmd == 'view': view(sys.argv[2], sys.argv[3], tuple(int(v) for v in sys.argv[4].split(',')))
    elif cmd == 'ascii': ascii_under(sys.argv[2], tuple(int(v) for v in sys.argv[3].split(',')))
