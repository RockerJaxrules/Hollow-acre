#!/usr/bin/env python3
"""The male player's judging pack: judge/him_r1 (gitignored). He and a second man of the same sheet layout, standing, walking and
running, four facings, no labels in the pictures; the key is printed, never written into the folder.
  python3 him_judge.py <the second man's sheet, 432 x 1856> <his sheet rows: 'him' or a sheet>  [folder]"""
import os
import sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import him as H                       # noqa: E402

BG = (92, 112, 84, 255)
ROW = {'N': 0, 'W': 1, 'S': 2, 'E': 3}


def cell(a, r, c):
    return Image.fromarray(a[r * 64:r * 64 + 64, c * 48:c * 48 + 48].copy(), 'RGBA')


def board(cells, w, h, box, sc, night=False):
    """rows of cells, each cropped to box, scaled sc, on the grass colour"""
    cw, ch = box[2] - box[0], box[3] - box[1]
    o = Image.new('RGBA', (cw * w, ch * h), BG)
    for j, row in enumerate(cells):
        for i, im in enumerate(row):
            o.alpha_composite(im.crop(box), (i * cw, j * ch))
    if night:
        a = np.array(o).astype(float)
        a[..., :3] = a[..., :3] * [.42, .5, .72]
        o = Image.fromarray(a.astype(np.uint8), 'RGBA')
    return o.resize((o.width * sc, o.height * sc), 0).convert('RGB')


def main(other, out):
    os.makedirs(out, exist_ok=True)
    men = [np.array(Image.open(other).convert('RGBA')), H.truth()]
    st = [[cell(a, 8 + ROW[f], 0) for f in 'SENW'] for a in men]
    box = (4, 6, 44, 64)
    for sc in (1, 4):
        board(st, 4, 2, box, sc).save(os.path.join(out, 'stand_%dx.png' % sc))
    board(st, 4, 2, box, 4).convert('L').save(os.path.join(out, 'stand_grey_4x.png'))
    board(st, 4, 2, box, 4, True).save(os.path.join(out, 'stand_night_4x.png'))
    for n, a in enumerate(men, 1):
        for clip, r0 in (('walk', 0), ('run', 4)):
            rows = [[cell(a, r0 + ROW[f], c) for c in range(1, 9)] for f in 'SENW']
            for sc in (1, 3):
                board(rows, 8, 4, (4, 4, 44, 64), sc).save(os.path.join(out, '%s_%d_%dx.png' % (clip, n, sc)))
    print('KEY (not in the folder): man 1 = %s, man 2 = the new male player' % os.path.basename(other))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, '..', 'judge', 'him_r1'))
