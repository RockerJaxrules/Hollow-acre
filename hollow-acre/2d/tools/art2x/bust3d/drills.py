#!/usr/bin/env python3
"""The drills (plan F5): small pieces from the kit judged beside the MATCHING crop of a Sun Haven bust (study only, never committed).

    python3 drills.py preview <cid> <out.png> [grid]     the head crop at 1x and 3x (with a head-units grid to design clumps)
    python3 drills.py hair <judge folder> [round note]   the hair drill folder: sh_ref.png, ours at 1x/3x, measures.json, brief.txt
"""
import sys, os, json
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bust3d, kit   # noqa: E402

SHB = '/tmp/claude-0/s/888419612130/scratchpad/references/sunhaven_full/portraits/busts'


def sh_img(name, season='Spring'):
    p = os.path.join(SHB, season, '%s_Bust_%s-default_native.png' % (season, name))
    return np.array(Image.open(p).convert('RGBA'))


def head_box(cid, img, pad=6):
    """the head-and-hair crop: from the top of the figure to just under the chin, the hair's width"""
    b = bust3d.bust(cid)
    cu, cv, r = __import__('kit_clumps').head_frame(b)
    y1 = int(min(kit.CH, cv + 2.0 * r)); x0 = int(max(0, cu - 2.0 * r)); x1 = int(min(kit.CW, cu + 2.0 * r))
    return x0, 0, x1, y1, (cu, cv, r)


def preview(cid, out, grid=False, expr='neutral'):
    img = bust3d.cell(cid, expr, 'day')
    x0, y0, x1, y1, (cu, cv, r) = head_box(cid, img)
    c = bust3d.on_bg(img)[y0:y1, x0:x1]
    big = Image.fromarray(bust3d.scale(c, 4))
    if grid:
        d = ImageDraw.Draw(big)
        for g in np.arange(-2, 2.01, .25):
            X = (cu + g * r - x0) * 4; Y = (cv + g * r - y0) * 4
            col = (255, 255, 255) if abs(g) < 1e-6 else ((90, 200, 255) if abs(g * 2 - round(g * 2)) < 1e-6 else (60, 90, 110))
            d.line([(X, 0), (X, big.height)], fill=col, width=1); d.line([(0, Y), (big.width, Y)], fill=col, width=1)
            if abs(g * 2 - round(g * 2)) < 1e-6:
                d.text((X + 2, 2), '%.1f' % g, fill=(255, 255, 0)); d.text((2, Y + 1), '%.1f' % g, fill=(255, 255, 0))
    sm = Image.fromarray(c).convert('RGB')
    o = Image.new('RGB', (sm.width + 6 + big.width, big.height), (40, 30, 24)); o.paste(sm, (0, 0)); o.paste(big, (sm.width + 6, 0))
    o.save(out); print(out, o.size, 'frame', round(cu, 1), round(cv, 1), round(r, 1))


def measures(cid):
    """the drill's numbers before anyone looks: the head-and-hair jaggedness (parity's rule), face width at the eyes, colours"""
    img = bust3d.cell(cid); a = img[..., 3] > 0
    hp = bust3d.head_props(cid)
    return dict(jag=bust3d.jag(a, int(kit.CH * .42)), face_w=hp['face_w'], head_w=hp['head_w'],
                colours=len({tuple(c) for c in img[a][:, :3]}), lines=round(float(bust3d.line_density(img)), 1))


HAIR = [('mae_d1', 'mae', 'Caitlyn: long, wavy, fading to pink', ('Lucia', 'Spring', (8, 0, 140, 118))),
        ('pip_d1', 'pip', 'Everett: a short messy side-swept fringe', ('Liam', 'Spring', (4, 0, 136, 118))),
        ('gideon_d1', 'gideon', 'Gideon: a matte buzz edge', ('Nathaniel', 'Spring', (50, 0, 182, 118)))]


def tile(img, box, label_txt, k=3):
    c = bust3d.on_bg(img)[box[1]:box[3], box[0]:box[2]]
    return bust3d.label(bust3d.scale(c, k), label_txt, h=14)


def hair_folder(out, note=''):
    """the hair drill folder: each of ours (head crop) beside the matching Sun Haven head crop at the same scale (3x), TODAY (round 3b)
    beside, the 1x crops, and the numbers"""
    os.makedirs(out, exist_ok=True)
    rows, rows1, M = [], [], {}
    for cid, old, what, (shn, season, sbox) in HAIR:
        img = bust3d.cell(cid); x0, y0, x1, y1, fr = head_box(cid, img)
        box = (x0, 0, x1, min(y1, 118))
        sh = sh_img(shn, season)
        r3 = bust3d.cell(old)
        rows.append([tile(sh, sbox, 'SUN HAVEN (reference) %s' % shn), tile(img, box, 'OURS %s' % what), tile(r3, box, 'round 3b (before the drill)')])
        rows1.append([tile(sh, sbox, 'SH %s' % shn, 1), tile(img, box, 'ours', 1)])
        M[cid] = dict(measures(cid), before=measures(old) if old else None)
        Image.fromarray(img).save(os.path.join(out, 'cell_%s.png' % cid))
        Image.fromarray(img[box[1]:box[3], box[0]:box[2]]).save(os.path.join(out, 'crop_%s.png' % cid))
    Image.fromarray(bust3d.sheet(rows, gap=6)).save(os.path.join(out, 'sh_ref.png'))
    Image.fromarray(bust3d.sheet(rows1, gap=6)).save(os.path.join(out, 'drill_1x.png'))
    M['targets'] = dict(jag='>= 1.3 (SH median 1.32-1.33)', note='a buzz tight to the skull is smooth by design; Gideon\'s breaks come from the beard tufts')
    with open(os.path.join(out, 'measures.json'), 'w') as f: json.dump(M, f, indent=1)
    print(json.dumps(M, indent=1))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'preview': preview(sys.argv[2], sys.argv[3], len(sys.argv) > 4 and sys.argv[4] == 'grid')
    elif cmd == 'hair': hair_folder(sys.argv[2], ' '.join(sys.argv[3:]))
