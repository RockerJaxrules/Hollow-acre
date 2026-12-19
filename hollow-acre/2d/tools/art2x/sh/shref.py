#!/usr/bin/env python3
"""shref.py: pull Sun Haven reference pieces of a category into one sheet for the artist and the blind critic
(SH_PARITY_PLAN.md §4 step 1; Phase F1).

    SH_LIB=<scratchpad>/references/sunhaven_full python3 -I shref.py <category> [--query words ...] [--n 4] [--scale 1]
            [--control] [--ours a.png b.png ...] [--seed S] --out <judge folder>/sh_ref.png

    <category>   bust, npc_sprite, clothing_piece, item_icon, crop_stage, tree, rock_ore, furniture, house, floor_wall,
                 creature, ui_icon (the library folders behind each are in shcore.CATS), and animation: the NPC
                 animation strips of world_sprites/npc_animations (shcore.ANIM_CATS), each shown whole, its frames in a
                 row (--query walk, --query Lynn pickaxe, --query breath)
    --query      filename words to match (any of them; e.g. --query crate barrel box). None: any piece of the category.
    --n          how many references (default 4), spread over different designs
    --scale      always 1 (STANDARD §0b, the reset: our art is at Sun Haven's own density and comparisons are 1:1). The old
                 default, 2, showed Sun Haven at twice our size beside ours at 1x; any other value is refused. Zoom the
                 finished sheet as a whole (both sides alike) if it is needed bigger
    --control    also write control.png beside --out: ONE more Sun Haven piece of the category, not in sh_ref, unlabelled,
                 for the critic's calibration (its name goes to stdout and to --control-key if given, never into the folder)
    --ours       our pieces to paste beside the references, labelled OURS, at the same scale (1:1)
    --out        the sheet. It holds Sun Haven pixels, so it may only go to the scratchpad or a gitignored judge/ folder:
                 the tool refuses any other place in the repo.

Study only: the references are shown to be looked at and measured beside, never traced, copied or recoloured.
"""
import argparse, os, random, sys, zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402
import shcore as S  # noqa: E402
from derive_targets import spread_sample  # noqa: E402

BG = (58, 56, 62, 255)
INK = (236, 232, 222, 255)
SH_INK = (255, 214, 140, 255)
OURS_INK = (150, 220, 255, 255)


def font(size=13):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def pick(lib, cat, words, n, seed, exclude=()):
    anim = cat in S.ANIM_CATS
    pool = (lambda w=None: S.anim_pool(lib, cat, w)) if anim else (lambda w=None: S.pool(lib, cat, w))
    items = [it for it in pool(words) if it[1] not in exclude]
    if words and len(items) < n:
        print(f'only {len(items)} pieces match {words}; topping up with other {cat} pieces', file=sys.stderr)
        items += [it for it in spread_sample(pool(), 8 * n, seed=seed) if it not in items and it[1] not in exclude]
    out = []
    for rel, name in spread_sample(items, 6 * n, seed=seed):
        a = S.load_strip(lib, rel, cat) if anim else S.load_piece(lib, rel, cat)
        if a is not None and anim:
            nf, fw = S.anim_frames(lib, rel)
            if nf:
                fw = a.shape[1] // nf if a.shape[1] % nf == 0 else None
                name = f'{name} ({nf} frames' + (f' of {fw} px)' if fw else ')')
        if a is not None:
            out.append((name, a))
        if len(out) >= n:
            break
    return out


def sheet(cells, title, max_w=1800, pad=14):
    """cells: [(label, ink, rgba array)] -> one PIL image, rows wrapped at max_w"""
    f, ft = font(13), font(15)
    d0 = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    tw = lambda s, fo=f: int(d0.textlength(s, font=fo))
    rows, row, x = [], [], pad
    for lab, ink, a in cells:
        w = max(a.shape[1], tw(lab))
        if row and x + w + pad > max_w:
            rows.append(row); row, x = [], pad
        row.append((lab, ink, a, w))
        x += w + pad
    if row:
        rows.append(row)
    lh = 20
    H = pad + 24 + sum(max(c[2].shape[0] for c in r) + lh + pad for r in rows)
    W = max(pad + sum(c[3] + pad for c in r) for r in rows)
    W = max(W, tw(title, ft) + 2 * pad)
    im = Image.new('RGBA', (W, H), BG)
    dr = ImageDraw.Draw(im)
    dr.text((pad, pad - 4), title, font=ft, fill=INK)
    y = pad + 24
    for r in rows:
        x = pad
        rh = max(c[2].shape[0] for c in r)
        for lab, ink, a, w in r:
            dr.text((x, y), lab, font=f, fill=ink)
            tile = Image.fromarray(a, 'RGBA')
            im.alpha_composite(tile, (x, y + lh + rh - a.shape[0]))     # bottoms aligned, as they stand in the world
            x += w + pad
        y += rh + lh + pad
    return im


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('category', choices=list(S.CATS) + list(S.ANIM_CATS))
    ap.add_argument('--query', nargs='*', default=None)
    ap.add_argument('--n', type=int, default=4)
    ap.add_argument('--scale', type=int, default=1)
    ap.add_argument('--control', action='store_true')
    ap.add_argument('--control-key')
    ap.add_argument('--ours', nargs='*', default=[])
    ap.add_argument('--seed', type=int, default=None)
    ap.add_argument('--lib')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    lib = S.lib_path(a.lib)
    cat = a.category
    if a.scale != 1:
        raise SystemExit('--scale is always 1 (STANDARD §0b: Sun Haven beside ours at the same zoom, 1:1)')
    scale = 1
    seed = a.seed if a.seed is not None else zlib.crc32((cat + ' '.join(a.query or [])).encode()) % 10000
    out = S.guard_out(a.out)
    refs = pick(lib, cat, a.query, a.n, seed)
    if not refs:
        raise SystemExit(f'no {cat} pieces found in the library')
    cells = [(f'SUN HAVEN (reference) {name}', SH_INK, S.upscale(arr, scale)) for name, arr in refs]
    our_scale = scale
    for p in a.ours:
        arr = S.load_rgba(p)
        if cat in S.ANIM_CATS or not S.CATS[cat].get('tile'):
            arr = S.trim(arr)
        cells.append((f'OURS {os.path.splitext(os.path.basename(p))[0]}', OURS_INK, S.upscale(arr, our_scale)))
    title = (f'{cat}: Sun Haven references at x{scale}' + (f', ours at x{our_scale}' if a.ours else '') +
             '  (study and measure only: never trace, copy or recolour)')
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    sheet(cells, title).save(out)
    print('wrote', out, '-', ', '.join(n for n, _ in refs))
    if a.control:
        ctl = pick(lib, cat, None, 1, seed + 7919, exclude={n.split(' (')[0] for n, _ in refs})
        if ctl:
            name, arr = ctl[0]
            big = S.upscale(arr, scale)
            pad = 16
            im = Image.new('RGBA', (big.shape[1] + 2 * pad, big.shape[0] + 2 * pad), BG)
            im.alpha_composite(Image.fromarray(big, 'RGBA'), (pad, pad))
            cp = S.guard_out(os.path.join(os.path.dirname(out), 'control.png'))
            im.save(cp)
            print('wrote', cp, '- the control is', name, '(keep this out of the critic folder)')
            if a.control_key:
                open(a.control_key, 'w').write(f'{cat} control: {name}\n')


if __name__ == '__main__':
    main()
