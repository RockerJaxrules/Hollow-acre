#!/usr/bin/env python3
"""stump_views.py: her axe S and N swings with the stump in the shot, as judge.py staged them for the critics (P1 B4), from the tool
lock folders (sheet.py TOOL_LOCKS), her riding boots over her trousers as she wears them now (tallboot.py): for test_sh1.js, which checks that the game draws exactly these in the world.

    python3 -I stump_views.py [--body f]      JSON: [[facing, frame, width, height, [her cell's x, y in the canvas], [r, g, b, a, ...]], ...]

Facing S: her composed lock frame, the stump (judge.STUMP_PNG) over her at its spot (judge.stump_shot: its base STUMP_DS['new'] px
under her feet), then on the hit frames (STUMP_OVER) the lock's front part and 'top' smear over the stump again. Facing N: the stump
first, at its spot (judge.stump_shot_n: STUMP_N_DX['new'] px east of her anchor, STUMP_N_DY px north of her feet), her whole frame over
it. The canvases are judge.py's own (STUMP_PAD and STUMP_BOTTOM; STUMP_N_PAD); nothing is drawn here that judge.py did not draw.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import judge, sample, sheet, tallboot


def fx_mask(b, e):
    """the pixels of a lock frame's front part and 'top' smear (what the game draws over the stump on the hit)"""
    m = np.zeros((64, 48), bool)
    x0, y0 = e['origin']
    if e.get('front'):
        m |= sample.tool_rgba(b, e['front'], x0, y0)[..., 3] > 0
    sm = e.get('smear')
    if sm and sm[3] == 'top':
        m |= sample.tool_rgba(b, sm[2], sm[0], sm[1])[..., 3] > 0
    return m


def views(b):
    out, boots = [], tallboot.expected() if b == 'f' else {}
    for (tool, f), folder in sorted(sheet.TOOL_LOCKS.get(b, {}).items()):
        if tool != 'axe' or f not in 'SN':
            continue
        d = os.path.join(HERE, 'locked', folder)
        T = json.load(open(os.path.join(d, 'tools.json')))
        for k, e in enumerate(T['frames']):
            p = os.path.join(d, 'f_thrust_axe_%s_%d.png' % (f, k))
            a = np.array(Image.open(p).convert('RGBA'))
            for x, y, *c in boots.get(os.path.relpath(p, HERE), ()):
                a[y, x] = c + [255]
            if f == 'S':
                c = judge.stump_shot(a, judge.STUMP_DS['new'], fx_mask(b, e) if k in judge.STUMP_OVER else None)
                at = list(judge.STUMP_PAD)
            else:
                c = judge.stump_shot_n(a, judge.STUMP_N_DX['new'])
                at = [judge.STUMP_N_PAD[0], judge.STUMP_N_PAD[1]]
            out.append([f, k, int(c.shape[1]), int(c.shape[0]), at, c.reshape(-1).tolist()])
    return out


if __name__ == '__main__':
    b = sys.argv[sys.argv.index('--body') + 1] if '--body' in sys.argv else 'f'
    print(json.dumps(views(b), separators=(',', ':')))
