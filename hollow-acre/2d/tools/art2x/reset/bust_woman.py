#!/usr/bin/env python3
"""WHAT THE WOMEN'S BUSTS SHARE (docs/PORTRAITS_NEW.md): nothing of anybody's looks, only the way from typed rows to the sheets.

  look_px(rows, faces, look)   a face's rows: the neutral ones with a mood's own brows, eyes and mouth in their place
  stripe(t, points, mat, by)   a woven line or a seam: it lifts or lowers the cloth it runs over by steps, so folds stay
  crook(t, ..)                 fingers one after the other, each of its own length
  run(M)                       the command line of a person's file M: ID, SHEETS {'' or '_mourning': wear}, LINE_, BOX, bust(look, wear),
                               night(a)
        one <out.png> [look] [wear] | bare <out.png> | install <folder> | judge <folder>
"""
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bust_agnes import MOODS, _split  # noqa: E402
from bust_kit import judge, line, moon  # noqa: E402,F401
from bust_typed import CW  # noqa: E402


def look_px(rows, faces, look):
    p = _split(rows)
    p.update(faces.get(look, {}))
    return '\n'.join(p[k].strip('\n') for k in ('rest', 'brows', 'eyes', 'mouth'))


def stripe(t, pts, mat, by, w=1.0):
    m = line(pts, w) & (t.mat == t.mats.index(mat))
    t.step[m] = np.clip(t.step[m] + by, 0, len(t.ramps[mat]) - 1)
    t._show(m)


def crook(t, seq, steps=(5, 4, 2), tip=6, mat='skin'):
    for a, b, ra, rb in seq:
        t.finger(a, b, ra, rb, steps=steps, tip=tip, mat=mat)


def faces(M, wear='day'):
    return np.concatenate([M.bust(m, wear) for m in MOODS], axis=1)


def run(M):
    a = sys.argv[1:]
    if len(a) > 1 and a[0] == 'one':
        Image.fromarray(M.bust(*a[2:4])).save(a[1])
    elif len(a) > 1 and a[0] == 'bare':
        Image.fromarray(M.bare()).save(a[1])
    elif len(a) > 1 and a[0] == 'install':
        for n, wear in M.SHEETS.items():
            f = faces(M, wear)
            Image.fromarray(f).save(os.path.join(a[1], M.ID + n + '.png'), optimize=True)
            Image.fromarray(M.night(f)).save(os.path.join(a[1], M.ID + n + '_night.png'), optimize=True)
    elif len(a) > 1 and a[0] == 'judge':
        f = faces(M)
        b = f[:, :CW].copy()
        judge(a[1], b, M.night(b), f, M.ID, M.NAME, M.LINE_, head=M.BOX)
    else:
        print(M.__doc__)
