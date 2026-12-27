#!/usr/bin/env python3
"""tallboot.py: tall boots (the wellies, the riding boots) are worn OVER the trousers, the leg tucked in, for him and for her; every other shoe
stays under the hem. A pair is drawn as a boot at his or her ankle in every frame; its shaft is laid here, up the trouser leg from that boot,
whichever way the shin points, as wide as the cloth it holds: lit from the left (a level shin from above), its rim in the light, and one dark
line where the leg goes in. him_clothes_m.py and garment_motion.py use it; the game lays the sheet over the trousers (src/sh1.js).

    python3 -I tallboot.py expect        her locked frames with the shafts on, for test_sh1.js: {lock file: [[x, y, r, g, b], ..]}
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

ROWS = 3                      # rows of shaft above the ankle boot; the line of its mouth is one more: 8 to 9 rows from the sole
LIFT = {'W': 'X', 'X': 'Y', 'Y': 'Z', 'Z': 'Z'}


def around(y, x):
    return (y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)


def shaft(leg, boot, near, edge, solid, sheen=False, rim=None, level_mouth=False, more=0):
    """leg, boot, near, edge: sets of (y, x): the trouser legs' cells, the boots', those of them in the light, the outline's;
    solid: every cell of the figure; rim: three letters for a turned-over top, lit to dark; level_mouth: a lifted boot (seen from the front or behind)
    whose foot swings off to one side keeps its whole shaft, level across the leg; more: rows added on a level shin
    -> {(y, x): one of W X Y Z, q (a rubber boot's sheen) or o}"""
    left, dist, lit, flat, reach, out = set(boot), {}, {}, {}, {}, {}
    while left:
        foot, todo = set(), [left.pop()]
        while todo:
            q = todo.pop()
            foot.add(q)
            for n in around(*q):
                if n in left:
                    left.discard(n)
                    todo.append(n)
        todo, d = sorted(foot), {q: 0 for q in foot}
        while todo:
            q = todo.pop(0)
            if d[q] <= ROWS + more:
                for n in around(*q):
                    if n not in d and n in leg:
                        d[n] = d[q] + 1
                        todo.append(n)
        far = [q for q, v in d.items() if v >= ROWS] or [q for q, v in d.items() if v] or list(foot)
        dy, dx = (abs(sum(q[i] for q in far) / len(far) - sum(q[i] for q in foot) / len(foot)) for i in (0, 1))
        light = bool(foot & near)
        if level_mouth and max(y for y, _ in foot) < max(y for y, _ in boot) - 2:      # (off the ground)
            low = max((y for (y, x), v in d.items() if v == 1), default=None)
            if low is not None:
                wide, todo = {q for q, v in d.items() if v == 1}, [q for q, v in d.items() if v == 1]
                while todo:
                    for n in around(*todo.pop()):
                        if n in leg and n not in wide and low - ROWS <= n[0] <= low:
                            wide.add(n)
                            todo.append(n)
                d = {**{q: 0 for q in foot}, **{(y, x): low - y + 1 for y, x in wide}}
                dx = 0
        for q, v in d.items():
            if v and v < dist.get(q, 99):
                dist[q], lit[q], flat[q] = v, light, dx > dy
                reach[q] = ROWS + (more if dx > dy else 0)
    for (y, x), v in dist.items():
        top = reach[(y, x)]
        if v > top:
            if v == top + 1:
                out[(y, x)] = 'o'
            continue
        level = flat[(y, x)]
        at = lambda i: (i, x) if level else (y, i)        # across the shin
        a = b = i = y if level else x
        while dist.get(at(a - 1), 99) <= top:
            a -= 1
        while dist.get(at(b + 1), 99) <= top:
            b += 1
        n, i = b - a + 1, i - a
        c = ('ZYX' if lit[(y, x)] else 'XXW')[0 if i == 0 and n > 1 else 2 if i >= n - 1 - (n > 5) and n > 1 else 1]
        if sheen and lit[(y, x)] and not level and i == 1 and n > 3 and v < ROWS:
            c = 'q'
        out[(y, x)] = 'o' if any(n not in solid for n in around(y, x)) else rim[min(2, i * 3 // n + (not lit[(y, x)]))] if rim and v == top else LIFT[c] if v == top and c != 'q' else c
    for q in [q for q, v in dist.items() if v <= reach[q]]:   # its own edge, for a bare leg or a slimmer one
        for n in around(*q):
            if n not in out and n in edge:
                out[n] = 'o'
    return out


def expected():
    """her locked frames as she wears her riding boots now: what changes of each, the walking sheet's locks and the tools' (body and composed)"""
    import numpy as np
    import core as C
    import garment_motion as GM
    import sheet as SH
    out = {}

    def said(path, was, now):
        d = (was != now).any(-1)
        px = [[int(x), int(y)] + [int(v) for v in now[y, x][:3]] for y, x in zip(*np.nonzero(d))]
        out[os.path.relpath(path, HERE)] = px

    def worn(w, hair):
        ch = np.full(hair.shape, '.', dtype='<U1')
        for L in ('base', 'bottom', 'tall', 'top', 'outer'):
            ch = np.where(w[L] != '.', w[L], ch)
        return C.render(np.where(hair != '.', hair, ch), C.PAL['f'])
    lk = {n: p for n, p, _ in SH.locks('f')}
    tools = {('_' + t, (SH.TOOL_ROW[f], k)): (e, bp, cp) for (t, f), fr in SH.tool_lock_frames('f').items() for k, (e, bp, cp) in enumerate(fr)}
    for t, cell, name, w, hair, truth in GM.own_frames():
        now = worn(w, hair)
        if not t:
            said(lk[name], C.render(truth, C.PAL['f']), now)
            continue
        e, bp, cp = tools[(t, cell)]
        was = C.render(truth, C.PAL['f'])
        said(bp, was, now)
        from PIL import Image
        cw = Image.open(cp).size
        said(cp, SH.tool_compose(e, was, cw), SH.tool_compose(e, now, cw))
    return out


if __name__ == '__main__':
    if sys.argv[1:] == ['expect']:
        print(json.dumps(expected(), separators=(',', ':')))
