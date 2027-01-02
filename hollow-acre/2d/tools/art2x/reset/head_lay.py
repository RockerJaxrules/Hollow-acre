#!/usr/bin/env python3
"""head_lay.py: what is worn on the head, on him and on her, as the game's sheets (decision 219): the hats that passed (hats_install.LOCK) and the glasses,
eyepatch, scarf, hoops and bow (acc_f.ACC), each drawn once a facing (hers as they are; on him him_head.py's changes). A head holds still: in every frame of
the body's sheets it is the standing one, moved. So each frame's head is looked for in the sheet itself, and the piece is laid where it is found; a hand or a
sleeve before the head stays before the piece. New frames of the body (a new swing) need nothing but this run again.

    python3 -I head_lay.py [folder]      lay them all (spr/sh/pl, and the sets of poses beside it), both bodies; exit 1 if a frame's head isn't found
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import hats as HA, hats_install as HI, acc as A, acc_f as AF, him_head as HH

FACES = 'NWSE'
TOOLS = ('', '_hoe', '_can', '_pick', '_axe', '_rod')
W, H = 48, 64
SLEEVES = ('sweater', 'hoodie', 'tee', 'shirt', 'blouse')


def drawn(b, i, f):
    """(over, under): the piece's letters on the standing head, facing f"""
    if i in HI.LOCK:
        o = HI.key_chars(i, f).copy()
    elif b == 'm':
        o = HH.grid(HH.OVER.get(i, AF.ACC.get(i, {})).get(f))
    else:
        o = HH.grid(AF.ACC.get(i, {}).get(f))
    if b == 'm' and (i, f) in HH.CLOSE:
        x, y = HH.CLOSE[i, f]
        o[y, x] = 'o'
    u = HH.grid(((HH.UNDER.get(i) if b == 'm' else None) or AF.ACC_U.get(i, {})).get(f)) if i not in HI.LOCK else HH.grid(None)
    return o, u


class Sheets:
    def __init__(s, d):
        s.d, s.c = d, {}
    def __call__(s, n):
        if n not in s.c:
            p = os.path.join(s.d, n)
            s.c[n] = (np.array(Image.open(p + '.png').convert('RGBA')), json.load(open(p + '.json'))) if os.path.exists(p + '.png') else None
        return s.c[n]


def blocks(rows, tool):
    """the sheet's rows in the clip table, in the order the file holds them"""
    R = rows or ([12, 16] if tool else [0, 29])
    return [r for k in range(0, len(R), 2) for r in range(R[k], R[k + 1])]


def cut(a, at, c):
    return a[at * H:at * H + H, c * W:c * W + W]


def moved(a, dx, dy):
    o = np.zeros_like(a) if a.dtype != '<U1' else np.full_like(a, '.')
    y0, y1, x0, x1 = max(0, dy), min(H, H + dy), max(0, dx), min(W, W + dx)
    o[y0:y1, x0:x1] = a[y0 - dy:y1 - dy, x0 - dx:x1 - dx]
    return o


def find(cell, heads, first):
    """the facing and the place of the standing head in a frame: (facing, dx, dy, the share of it that is there)"""
    best = (None, 0, 0, 0)
    key = lambda a: np.where(a[..., 3] > 127, (a[..., 0].astype(int) << 16) | (a[..., 1].astype(int) << 8) | a[..., 2], -1)
    k = key(cell)
    for f in [first] + [q for q in FACES if q != first]:
        h = heads[f]; ys, xs = np.nonzero(h >= 0); v = h[ys, xs]
        for dy in range(-6, 30):
            for dx in range(-14, 15):
                y, x = ys + dy, xs + dx; ok = (y >= 0) & (y < H) & (x >= 0) & (x < W)
                n = (k[y[ok], x[ok]] == v[ok]).sum() / len(v)
                if n > best[3]:
                    best = (f, dx, dy, n)
        if best[3] > .8:
            break
    return best


def before(cell, std, f, dx, dy, sleeves):
    """what lies before the head in a frame: a hand or an arm of the body, the sleeves"""
    fr = np.zeros((H, W), bool)
    if f == 'N':
        return fr
    hd = moved(std, dx, dy); hd[35 + dy:] = 0
    box = np.zeros((H, W), bool); box[max(0, 8 + dy):max(0, 35 + dy)] = True
    arm = (cell[..., 3] > 127) & ((hd[..., 3] < 128) | (np.abs(cell.astype(int) - hd).sum(2) > 0)) & box
    # (a blink, a mouth: what differs inside her face only is no arm: an arm comes in from outside it)
    stack = [(y, x) for y, x in zip(*np.nonzero(arm & (hd[..., 3] < 128)))]
    while stack:
        y, x = stack.pop()
        if fr[y, x]:
            continue
        fr[y, x] = True
        stack += [(y + i, x + k) for i in (-1, 0, 1) for k in (-1, 0, 1) if 0 <= y + i < H and 0 <= x + k < W and arm[y + i, x + k] and not fr[y + i, x + k]]
    for g in sleeves:
        fr |= (g[..., 3] > 127) & box & (np.arange(H)[:, None] < 31 + dy)
    return fr


def cells(S, b):
    """{tool: [(block, row, col, facing, dx, dy, what lies before the head)]} for every frame the body's sheets draw"""
    a0, _ = S('pl_base_' + b); key = lambda a: np.where(a[..., 3] > 127, (a[..., 0].astype(int) << 16) | (a[..., 1].astype(int) << 8) | a[..., 2], -1)
    st = {f: cut(a0, 8 + k, 0) for k, f in enumerate(FACES)}; heads = {}
    for f in FACES:
        h = key(st[f]); h[35:] = -1; heads[f] = h
    hair = {f: cut(S('pl_hair_bob_' + b)[0], 8 + k, 0)[..., 3] > 127 for k, f in enumerate(FACES)}
    out, lost = {}, []
    for t in TOOLS:
        q = S('pl_base' + t + '_' + b)
        if not q:
            continue
        a, j = q; L = out[t] = []; bob = S('pl_hair_bob' + t + '_' + b)
        for at, r in enumerate(blocks(j.get('rows'), t)):
            for c in range(9):
                if not j['frames'].get(str(r), 0) >> c & 1:
                    continue
                cell = cut(a, at, c); f, dx, dy, n = find(cell, heads, FACES[r % 4])
                if n < .5:
                    lost.append('%s%s %d.%d %.2f' % (b, t, r, c, n)); continue
                tops = [S('pl_top_%s%s_%s' % (q_, t, b)) for q_ in SLEEVES]
                fr = before(cell, st[f], f, dx, dy, [cut(g[0], at, c) for g in tops if g and g[1]['frames'].get(str(r), 0) >> c & 1])
                L.append((at, r, c, f, dx, dy, fr))
    return out, lost


def piece(g, dx, dy, front, pal):
    ch = moved(g, dx, dy); edge = np.ones((H, W), bool); edge[1:-1, 1:-1] = False
    ch[edge & ~np.isin(ch, ['.', HA.CUT, HA.SHADE])] = 'o'; ch[front] = '.'          # (the frame's edge cuts it: the outline runs along)
    return np.asarray(C.render(ch, pal))


def sets(root):
    """the same on the sets of poses beside the sheets (spr/sh/hands, spr/sh/alive ...: hands.json says where the head is in each of their frames). A look with
    a piece a set hasn't got does without the set's poses"""
    S, n = Sheets(os.path.join(root, 'pl')), 0
    for st in sorted(os.listdir(root)):
        d = os.path.join(root, st); js = os.path.join(d, 'hands.json')
        if not os.path.exists(js):
            continue
        J = json.load(open(js)); im = lambda q: np.array(Image.open(os.path.join(d, q + '.png')).convert('RGBA')) if os.path.exists(os.path.join(d, q + '.png')) else None
        for b in 'fm':
            T = J[b]; a0 = S('pl_base_' + b)[0]; base = im('base_' + b); tops = [q for q in (im('top_%s_%s' % (s, b)) for s in SLEEVES) if q is not None]; L = []
            for k, h in enumerate(T['head']):
                r, c = divmod(k, 9); f = T['rows'][r]; cell = cut(base, r, c)
                if h and cell[..., 3].any():
                    L.append((r, c, f, h[0], h[1], before(cell, cut(a0, 8 + FACES.index(f), 0), f, h[0], h[1], [cut(q, r, c) for q in tops])))
            for i in list(HI.LOCK) + list(AF.ACC):
                hat = i in HI.LOCK; pal = HI.pal(i) if hat else dict(AF.ACC_PAL[i], o=C.OUTLINE); D = {f: drawn(b, i, f) for f in FACES}
                for part in (0, 1):
                    if part and not any((D[f][1] != '.').any() for f in FACES):
                        continue
                    full = np.zeros_like(base); name = (HI.LOCK[i]['sheet'] if hat else AF.SHEET[i])[3:] + ('_uh' if part else '')
                    for r, c, f, dx, dy, front in L:
                        full[r * H:r * H + H, c * W:c * W + W] = piece(D[f][part], dx, dy, front, pal)
                    Image.fromarray(full, 'RGBA').save(os.path.join(d, name + '_' + b + '.png'), optimize=True); n += 1
                    if name not in T['layers']:
                        T['layers'] = sorted(T['layers'] + [name])
        json.dump(J, open(js, 'w'), separators=(',', ':'))
    print('head_lay: %d sheets of poses' % n)


def lay(d):
    S, names, bad = Sheets(d), [], []
    for b in 'fm':
        if not S('pl_base_' + b) or not S('pl_hair_bob_' + b):
            continue
        P, lost = cells(S, b); bad += lost
        for i in list(HI.LOCK) + list(AF.ACC):
            hat = i in HI.LOCK; pal = HI.pal(i) if hat else dict(AF.ACC_PAL[i], o=C.OUTLINE); kj = HI.keys_json(i) if hat else A.keys_json(i)
            base = HI.LOCK[i]['sheet'] if hat else AF.SHEET[i]; D = {f: drawn(b, i, f) for f in FACES}
            for part in (0, 1):
                if part and not any((D[f][1] != '.').any() for f in FACES):
                    continue
                for t, L in P.items():
                    q = S('pl_base' + t + '_' + b); full = np.zeros_like(q[0]); fr = {}
                    for at, r, c, f, dx, dy, front in L:
                        full[at * H:at * H + H, c * W:c * W + W] = piece(D[f][part], dx, dy, front, pal); fr[str(r)] = fr.get(str(r), 0) | 1 << c
                    n = base + ('_uh' if part else '') + t + '_' + b
                    Image.fromarray(full, 'RGBA').save(os.path.join(d, n + '.png'), optimize=True)
                    js = dict(kj, frames=fr)
                    if q[1].get('rows'):
                        js['rows'] = q[1]['rows']
                    json.dump(js, open(os.path.join(d, n + '.json'), 'w'), separators=(',', ':'), sort_keys=True); names.append(n)
    print('head_lay: %d sheets, %d frames whose head was not found %s' % (len(names), len(bad), ' '.join(bad[:40])))
    return names, bad


def overlay(outdir):
    """called by sheet.py's install write, after both bodies' own sheets"""
    n = lay(outdir)[0]
    root = os.path.dirname(os.path.abspath(outdir))
    if os.path.exists(os.path.join(root, 'index.json')):
        sets(root)
    return n


if __name__ == '__main__':
    D_ = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '..', 'spr', 'sh', 'pl')
    bad_ = lay(D_)[1]
    sets(os.path.dirname(os.path.abspath(D_)))
    sys.exit(1 if bad_ else 0)
