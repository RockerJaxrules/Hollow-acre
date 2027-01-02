#!/usr/bin/env python3
"""sideher.py: the player's woman from the side (OWNER_QUEUE 192, 220), on her finished sheets, all layers alike, so that every haircut and garment keeps fitting:
  face   a small nose, lips, a round chin, the jaw soft to the ear (her head's own rows, wherever a step has moved it)
  body   the box becomes a figure: the shoulder rounds into the chest, the waist goes in, the hips come out a pixel; every garment follows by the same rows
  arm    standing, the near arm hangs at her side, as in her own walk, instead of the elbow stuck out behind her
Done once over freshly written sheets (sheet.py's install does it, after act_her.py and before head_lay.py); sheets that have it are left alone.
  python3 -I sideher.py [spr/sh/pl]                          her sheets there and the sets of poses beside them
  python3 -I sideher.py add <spr/sh/pl> top_x outer_y ...    garments installed later; then head_lay.py and sh_index.py
  python3 -I sideher.py poses <spr/sh/sit> <spr/sh/pl>       a set of poses written later (alive_sheets.py, hands_sheets.py); then head_lay.py
  python3 -I sideher.py lock <spr/sh/pl>                     her side as it is there becomes the lock (locked/side_f.png)"""
import sys, os, re, json, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
MEASURE = os.path.join(HERE, 'sideher.json')                                # where her lines lie in every frame, for what is drawn later
WAS = os.path.join(HERE, 'sideher_was.png')                                 # her standing base from before, E and W: what the sets of poses are drawn with
LINE = (46, 26, 1, 255); CLEAR = (0, 0, 0, 0)
SKIN = {1: '85383a', 2: 'de7e6e', 3: 'fcc49c', 4: 'fedca7'}
def rgba(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
# the new profile, facing E, her head standing: row: (first x, letters). 1-4 skin, o line, s the soft line, L lip, l lip in the light, . nothing, - as it is
FACE = {25: (32, 'n'), 26: (33, 'n'), 27: (33, 'n'), 28: (31, '3n..'), 29: (31, '33n.'), 30: (31, '34s.'), 31: (31, '3s..'), 32: (29, '33lL..'), 33: (27, '33333s.'), 34: (27, '23333n.'), 35: (27, '11nnn..')}
JAW = {32: (21, '3222333'), 33: (22, '2')}            # the shade that ran across her cheek like a second mouth stays under the ear
# what her face has beside her skin's four steps, made from them, so every skin has its own: letter: [step, towards, how far]. n the line round her face, s where it's soft
MADE = {'n': [1, '2e1a01', .45], 's': [1, 'c08058', .4], 'L': [2, 'b8324a', .5], 'l': [3, 'd9606a', .45]}
def mix(a, b, t): a, b = rgba(a), rgba(b); return '#%02x%02x%02x' % tuple(int(a[i] + (b[i] - a[i]) * t + .5) for i in range(3))
EXTRA = {k: mix(SKIN[n], to, t) for k, (n, to, t) in MADE.items()}
WALK_DY = [0, 0, 1, 0, -1, 0, 1, 0, -1]; RUN_DY = [0, 0, 1, 0, -1, 0, 1, 0, -1]
# the front line of her body by the row under the neck (0 is the neck's foot): how far it moves. bust at 5 and 6, waist 8 to 10
FRONT = {2: -1, 3: -1, 4: 0, 5: 1, 6: 1, 7: 0, 8: -1, 9: -1, 10: -1}
BACK = {7: 1, 8: 1, 9: 1}


class Sheet:
    def __init__(s, path):
        s.path, s.a = path, np.array(Image.open(path).convert('RGBA')); s.j = json.load(open(path[:-4] + '.json')); R = s.j.get('rows') or [0, 29]; s.r0 = R[0]; s.at = {r: i for i, r in enumerate(r for k in range(0, len(R), 2) for r in range(R[k], R[k + 1]))}
        s.up, s.dn = {}, {}
        for k in s.j.get('keys', {}).values():
            st = sorted([[c, n] for c, n in k['steps']] + ([[k['first'], 3]] if not any(c == k['first'] for c, _ in k['steps']) else []), key=lambda q: q[1])
            for (a, _), (b, _) in zip(st, st[1:]): s.up[rgba(a)] = rgba(b); s.dn[rgba(b)] = rgba(a)
    def has(s, row): return row in s.at and (s.at[row] + 1) * 64 <= s.a.shape[0] and s.a[s.at[row] * 64:(s.at[row] + 1) * 64, :, 3].any()
    def cell(s, row, col, west):
        y = s.at[row] * 64; return Cell(s.a[y:y + 64, col * 48:col * 48 + 48], west)


class Cell:
    """one frame in E's places: x counts from the back, whichever way she faces"""
    def __init__(s, a, west): s.a, s.w = a, west
    def X(s, x): return 49 - x if s.w else x
    def get(s, x, y): X = s.X(x); return tuple(int(v) for v in s.a[y, X]) if 0 <= X < 48 and 0 <= y < 64 else CLEAR
    def set(s, x, y, c):
        X = s.X(x)
        if 0 <= X < 48 and 0 <= y < 64: s.a[y, X] = c
    def on(s, x, y): return s.get(x, y)[3] > 127
    def copy(s): return Cell(s.a.copy(), s.w)


def shade(sh, c, d):
    t = sh.up if d > 0 else sh.dn
    return t.get(c, c)


def neck(ref, row, col, west):
    """where her body stands in this frame: (dx, dy) from standing, by the blouse's shoulder line; None when she bends down"""
    c = ref.cell(row, col, west)
    for y in range(30, 47):
        xs = [x for x in range(8, 40) if c.get(x, y) == LINE]
        if len(xs) >= 3: return min(xs) - 19, y - 37
    return None


def fronts(t, b, dx, dy):
    """the front line of her body, row by row, from a close garment t over the base b: {row: x}; only where nothing of an arm lies on it or beside it"""
    F = {}
    for r in range(1, 12):
        y = 37 + dy + r; xs = [x for x in range(14, 42) if t.on(x, y)]
        if not xs: continue
        f = max(xs)
        if t.get(f, y) != LINE or not 27 + dx <= f <= 34 + dx: continue
        if any(b.on(x, y) for x in range(f + 1, f + 5)) and not (r >= 8 and b.get(f + 1, y) == LINE and not b.on(f, y)): continue
        F[r] = f
    return F


def backs(t, b, dx, dy):
    return [r for r in BACK if t.get(19 + dx, 37 + dy + r) == LINE and not t.on(18 + dx, 37 + dy + r) and not b.on(18 + dx, 37 + dy + r) and t.get(20 + dx, 37 + dy + r) not in (LINE, CLEAR)]


def body(sh, c, dx, dy, F, B, skin):
    """one layer's rows: the chest out, the waist in, the small of the back in. skin: this is the base, which has the far arm beside the garment's line"""
    for r, f0 in F.items():
        y = 37 + dy + r
        xs = [x for x in range(f0 - 3, f0 + 3) if c.get(x, y) == LINE and (skin or not c.on(x + 1, y))]
        if skin:
            # what the garment gives up is air, or the far arm a pixel further in
            to = FRONT1 if r == 1 else FRONT.get(r, 0)
            if r == 1:
                for x in range(30 + dx, f0 + 1): c.set(x, y, CLEAR)
            elif to < 0:
                if c.get(f0 + 1, y) == LINE: c.set(f0, y, LINE); c.set(f0 + 1, y, c.get(f0 + 2, y)) if c.on(f0 + 2, y) and c.get(f0 + 2, y) != LINE else None
                else: c.set(f0, y, CLEAR)
            continue
        if not xs: continue
        f = max(xs)
        if r == 1:                                            # the shoulder no longer stands out in front as a shelf
            e = 30 + dx + max(0, f - f0)
            if f > e and c.get(f - 1, y) == LINE and c.get(f - 2, y) == LINE:
                for x in range(e + 1, f + 1): c.set(x, y, CLEAR)
                c.set(e, y, LINE)
            elif f > e:
                k = f - e
                for x in range(e - 2, e): c.set(x, y, c.get(x + k, y))
                c.set(e, y, LINE)
                for x in range(e + 1, f + 1): c.set(x, y, CLEAR)
            continue
        d = FRONT.get(r, 0)
        if c.get(f - 1, y) in (LINE, CLEAR): continue
        if d < 0: c.set(f - 2, y, c.get(f - 2, y)); c.set(f - 1, y, LINE); c.set(f, y, CLEAR)
        if d > 0: c.set(f + 1, y, LINE); c.set(f, y, c.get(f - 1, y)); c.set(f - 1, y, c.get(f - 2, y))
        n = f + d
        if r in (4, 5) and not c.w: c.set(n - 2, y, shade(sh, c.get(n - 2, y), 1)); c.set(n - 3, y, shade(sh, c.get(n - 3, y), 1))
        if r == 7:
            for x in (n - 1, n - 2, n - 3): c.set(x, y, shade(sh, c.get(x, y), -1))
        if r == 8 and not c.w: c.set(n - 1, y, shade(sh, c.get(n - 1, y), -1))
    if not skin:
        for r in B:
            y = 37 + dy + r
            if c.get(19 + dx, y) == LINE and not c.on(18 + dx, y): c.set(20 + dx, y, LINE); c.set(19 + dx, y, CLEAR)
    else:
        for r in B:
            if c.on(19 + dx, 37 + dy + r): c.set(19 + dx, 37 + dy + r, CLEAR)


FRONT1 = -2


def face(sh, c, dx, dy, fr=None):
    pal = {str(k): rgba(v) for k, v in SKIN.items()}; pal['o'] = LINE; pal.update({k: rgba(v) for k, v in EXTRA.items()})
    for T in (JAW, FACE):
        for y, (x0, row) in T.items():
            for i, k in enumerate(row):
                if k == '-': continue
                x = x0 + i + dx
                if fr is not None and 0 <= c.X(x) < 48 and 0 <= y + dy < 64 and fr[y + dy, c.X(x)]: continue      # a hand, a sleeve before her face
                c.set(x, y + dy, CLEAR if k == '.' else pal[k])


def head_at(c):
    """where the old profile stands: its line down the nose and the lip"""
    SIG = [(33, 28), (34, 29), (34, 30), (33, 31), (33, 32), (33, 33)]
    for dy in sorted(range(-8, 18), key=abs):
        for dx in sorted(range(-10, 15), key=abs):
            if all(c.get(x + dx, y + dy) == LINE for x, y in SIG): return dx, dy
    return None


def stand(S, west, E, W):
    """her arm at rest: the near arm of her own passing step (walk 3), at the back of her side; the chest beside it from the step with that arm behind her (walk 1)"""
    row, wk = (9, 1) if west else (11, 3); base = S['pl_base_f.png']; b1, b3 = base.cell(wk, 1, west), base.cell(wk, 3, west)
    for n, sh in S.items():
        if not sh.has(row): continue
        c1, c3 = (sh.cell(wk, 1, west).copy(), sh.cell(wk, 3, west).copy()) if sh.has(wk) else (None, None)
        for col in range(4):
            c = sh.cell(row, col, west)
            if not c.a[..., 3].any(): continue
            if 'bottom' in n:                                  # the old elbow's hole is cloth again, the new hand's is open
                for y in range(49, 54):
                    xs = [x for x in range(15, 34) if c.on(x, y)]
                    for x in range(min(xs), max(xs)) if xs else []:
                        if not c.on(x, y): c.set(x, y, c.get(x - 1, y) if c.get(x - 1, y) != LINE else c.get(x + 1, y))
                for y in range(44, 52):
                    x0, k = HAND.get(y, (ARM(y - 37), 4))
                    for x in range(x0, x0 + k): c.set(x - 4, y, CLEAR)
                continue
            if c1 is None: continue
            base_ = 'base' in n
            for y in range(36, 52):
                r = y - 37
                if r < 2:
                    for x in range(14, 31): c.set(x, y, c3.get(x, y))
                    for x in range(31, 40): c.set(x, y, CLEAR if base_ else c3.get(x, y))
                    continue
                a = ARM(r); cuff = not base_ and not c3.on(a + 1, y)          # the arm is bare in this row: her skin comes from the base
                bare = base_ or cuff
                x0, k = HAND.get(y, (a, 4))
                if r >= 12:                                                    # the hand, over what hangs there
                    if base_:
                        for x in range(18, 30):
                            if x0 - 4 <= x < x0 - 4 + k: c.set(x, y, b3.get(x + 4, y))
                            elif c.get(x, y) == LINE and 22 < x < 29: c.set(x, y, c.get(30, y) if c.on(30, y) else c.get(21, y))
                    elif any(c1.on(x, y) or c3.on(x, y) for x in range(22, 30)):      # a long hem (sweater, hoodie, apron)
                        for x in range(14, 40): c.set(x, y, CLEAR if x0 - 4 <= x < x0 - 4 + k else c1.get(x, y))
                    continue
                if hood(n) and r < 6:
                    for x in range(12, 40): c.set(x, y, c3.get(x, y))
                    continue
                if hood(n) and not bare:
                    for x in range(12, 40): c.set(x, y, CLEAR if x < 18 else LINE if x == 18 else c3.get(x + 3, y) if x < 25 else c1.get(x, y))
                    continue
                for x in range(12, 40):
                    if x < 18: v = CLEAR
                    elif bare and r >= 5:
                        s0 = a - 4; v = (c1.get(25, y) if x == s0 - 1 and r >= 9 and x == 19 else CLEAR) if x < s0 else c3.get(x + 4, y) if x < s0 + 4 else c1.get(max(x, 25), y)
                        if not base_ and x == 19 and x < s0: v = LINE
                    else:
                        v = CLEAR if x == 18 else LINE if x == 19 else c3.get(x + 3, y) if x < 26 else c1.get(x, y)
                        if base_ and x > 19 and not v[3]: v = c3.get(28, y)
                    if base_ and x > 29: v = CLEAR if x > 30 else c3.get(x, y)
                    c.set(x, y, v)
            for y in (37,):
                if c.get(19, y) == LINE and not c.on(18, y): c.set(19, y, CLEAR)


def hood(n): return 'hoodie' in n
HAND = {49: (23, 5), 50: (24, 4), 51: (25, 2)}
def ARM(r): return 24 if r >= 9 else 23


HEADS = {}
OLDLINE = [(33, 26), (33, 27), (33, 28), (34, 29), (34, 30), (33, 31), (33, 32), (33, 33), (32, 32), (33, 29), (33, 30)]
# the hair that runs behind her ear to the nape: 1 dark, 2, 3 (the cuts that left that side of her head bare)
NAPE = {'ponytail': {26: (19, '12'), 27: (18, '122'), 28: (18, '122'), 29: (18, '122'), 30: (18, '122'), 31: (18, '1122'), 32: (18, 'o112'), 33: (19, 'oo')}}
LOCK = {'ponytail': {26: (24, '2'), 27: (24, '2'), 28: (24, '2'), 29: (24, '1')}}


def hairface(sh, c, dx, dy, skins, n, west):
    for T in (JAW, FACE):
        for y, (x0, row) in T.items():
            for i, k in enumerate(row):
                x = x0 + i + dx
                if c.get(x, y + dy) in skins: c.set(x, y + dy, CLEAR)
    for x, y in OLDLINE:
        if c.get(x + dx, y + dy) == LINE and y >= 28: c.set(x + dx, y + dy, CLEAR)
    cut = re.match(r'pl_hair_([a-z]+)_', n).group(1); k = [q for q in sh.j['keys'].values() if q.get('kind') != 'skin'][0]
    ramp = [rgba(q[0]) for q in sorted(k['steps'] + [[k['first'], 3]], key=lambda q: q[1])]
    for T in (NAPE, LOCK):
        for y, (x0, row) in T.get(cut, {}).items():
            for i, l in enumerate(row): c.set(x0 + i + dx, y + dy, LINE if l == 'o' else ramp[min(int(l), len(ramp) - 1)])


GROUPS = [('', {3: range(9), 7: range(1, 9), 11: range(4), 19: range(6)}, {1: range(9), 5: range(1, 9), 9: range(4), 17: range(6)})] + [('_' + t, {15: range(8)}, {13: range(8)}) for t in ('hoe', 'can')] + [('_pick', {15: range(8), 7: range(8)}, {13: range(8), 5: range(8)})] + [('_' + t, {15: range(8), 7: range(8), 19: range(8)}, {13: range(8), 5: range(8), 17: range(8)}) for t in ('axe', 'rod')]


def main(src, out):
    if any(d[0] == EXTRA['n'] for d in json.load(open(src + '/pl_base_f.json')).get('derive', [])): print('sideher: done before, left alone'); return []
    os.makedirs(out, exist_ok=True); done = []; M = {}; b_ = Sheet(src + '/pl_base_f.png'); Image.fromarray(np.concatenate([b_.cell(11, 0, False).a, b_.cell(9, 0, False).a], 1)).save(WAS)
    import head_lay                                                    # (where her head is in each frame: looked for, not listed)
    P, lost = head_lay.cells(head_lay.Sheets(src), 'f'); PLACE = {(t, r, c): (-dx if f == 'W' else dx, dy, fr) for t, L in P.items() for at, r, c, f, dx, dy, fr in L if f in 'EW'}
    for tool, E, W in GROUPS:
        names = [os.path.basename(p) for p in glob.glob(src + '/pl_*_f.png')]
        mine = [n for n in names if (not re.search(r'_(hoe|can|pick|axe|rod)_f.png$', n) if not tool else n.endswith(tool + '_f.png')) and not n.startswith('pl_tool')]
        S = {n: Sheet(src + '/' + n) for n in mine if re.match(r'pl_(base|top|outer|bottom)', n)}
        base, tee, blouse = S[f'pl_base{tool}_f.png'], S.get(f'pl_top_tee{tool}_f.png'), S[f'pl_top_blouse{tool}_f.png']
        for west, rows in ((False, E), (True, W)):
            for row, cols in rows.items():
                for col in cols:
                    b = base.cell(row, col, west)
                    if not b.a[..., 3].any(): continue
                    at, nk = PLACE.get((tool, row, col)), neck(blouse, row, col, west)
                    if at: face(base, b, *at); at = at[:2]; HEADS[(tool, row, col)] = at
                    else: print('no head', tool, row, col)
                    if not tool and row in (17, 19) and col in (1, 2, 3, 4): continue
                    if nk is None: continue
                    dx, dy = nk; t = (tee if tee and tee.has(row) else blouse).cell(row, col, west)
                    if tool in ('_pick', '_axe') and col == 2: dx, dy = 0, 0
                    b0 = b.copy(); F, B = fronts(t, b0, dx, dy), backs(t, b0, dx, dy); M['%s %d %d' % (tool, row, col)] = [dx, dy, F, B]
                    for n, sh in S.items():
                        if 'bottom' in n: hips(sh.cell(row, col, west), dx, dy) if sh.has(row) else None; continue
                        if sh.has(row): body(sh, sh.cell(row, col, west), dx, dy, F, B, 'base' in n)
        if not tool:
            for west in (False, True):
                stand(S, west, E, W)
                for n, sh in S.items():                                # she begins and ends a reach as she stands
                    for c in (0, 5):
                        if sh.has(17 if west else 19): sh.cell(17 if west else 19, c, False).a[:] = sh.cell(9 if west else 11, 0, False).a
        for n in mine:
            if not n.startswith('pl_hair_'): continue
            sh = Sheet(src + '/' + n); skins = {rgba(c) for k in sh.j.get('keys', {}).values() if k.get('kind') == 'skin' for c, _ in k['steps'] + [[k['first'], 3]]} | {rgba(c) for c, *_ in sh.j.get('derive', [])}
            for west, rows in ((False, E), (True, W)):
                for row, cols in rows.items():
                    if not sh.has(row): continue
                    for col in cols:
                        at = HEADS.get((tool, row, col))
                        if at: hairface(sh, sh.cell(row, col, west), *at, skins, n, west)
            S[n] = sh
        D = base.j.setdefault('derive', [])
        for k, (st, to, t) in MADE.items():
            if not any(d[0] == EXTRA[k] for d in D): D.append([EXTRA[k], 'skin', st, '#' + to, t])
        for n, sh in S.items(): Image.fromarray(sh.a).save(out + '/' + n); done.append(n)
        json.dump(base.j, open(out + f'/pl_base{tool}_f.json', 'w'), separators=(',', ':'))
    json.dump(M, open(MEASURE, 'w'), separators=(',', ':')); print('sideher: %d sheets' % len(done)); return [n[:-4] for n in done]


def add(d, names):
    """garments drawn after her side was (top_cardigan, outer_trench ...): their sheets, drawn over the body as it was, get the rows of the others"""
    M = json.load(open(MEASURE))
    for tool, E, W in GROUPS:
        S = {f'pl_{n}{tool}_f.png': Sheet(f'{d}/pl_{n}{tool}_f.png') for n in names if os.path.exists(f'{d}/pl_{n}{tool}_f.png')}; own = list(S)
        for n, sh in S.items():
            for west, rows in ((False, E), (True, W)):
                for row, cols in rows.items():
                    for col in cols:
                        m = M.get('%s %d %d' % (tool, row, col))
                        if not m or not sh.has(row): continue
                        if 'bottom' in n: hips(sh.cell(row, col, west), m[0], m[1])
                        else: body(sh, sh.cell(row, col, west), m[0], m[1], {int(r): f for r, f in m[2].items()}, m[3], False)
        if not tool and S:
            S['pl_base_f.png'] = Sheet(d + '/pl_base_f.png')
            for west in (False, True):
                stand(S, west, E, W)
                for n in own:
                    for c in (0, 5):
                        if S[n].has(17 if west else 19): S[n].cell(17 if west else 19, c, False).a[:] = S[n].cell(9 if west else 11, 0, False).a
        for n in own: Image.fromarray(S[n].a).save(d + '/' + n)
    print('sideher: %s' % ' '.join(names))


def hips(c, dx, dy):
    for r in (12, 13):
        y = 37 + dy + r
        xs = [x for x in range(15 + dx, 36 + dx) if c.on(x, y)]
        if not xs: continue
        if min(xs) == 20 + dx and c.get(20 + dx, y) == LINE and c.get(21 + dx, y) != LINE: c.set(19 + dx, y, LINE); c.set(20 + dx, y, c.get(21 + dx, y))
        if max(xs) == 29 + dx and c.get(29 + dx, y) == LINE and c.get(28 + dx, y) != LINE: c.set(30 + dx, y, LINE); c.set(29 + dx, y, c.get(28 + dx, y))


def poses(src, out, pl):
    """the same on a set of poses (spr/sh/hands, spr/sh/alive ...): hands.json says which way she faces in each row and where her head is. pl: her sheets"""
    os.makedirs(out, exist_ok=True); S = {}; T = json.load(open(src + '/hands.json'))['f']; k0 = {k: rgba(v) for k, v in EXTRA.items()}
    import head_lay
    for p in sorted(glob.glob(src + '/*_f.png')):
        n = os.path.basename(p)
        if not re.match(r'(base|bottom|top|outer|hair)_', n): continue
        sh = Sheet.__new__(Sheet); own = Sheet(pl + '/pl_' + n); sh.a, sh.j, sh.up, sh.dn, sh.r0 = np.array(Image.open(p).convert('RGBA')), own.j, own.up, own.dn, 0; sh.at = {r: r for r in range(sh.a.shape[0] // 64)}; S[n] = sh
    base, tee, blouse = S['base_f.png'], S['top_tee_f.png'], S['top_blouse_f.png']
    if (base.a == k0['n']).all(2).any(): print('sideher: %s done before, left alone' % src); return
    o = np.array(Image.open(WAS).convert('RGBA')); std = {False: Cell(o[:, :48], False), True: Cell(o[:, 48:], True)};                                   # her head as the set was drawn with
    sl = [S[q] for q in ('top_%s_f.png' % t for t in head_lay.SLEEVES) if q in S]
    for i, h in enumerate(T['head']):
        row, col = divmod(i, 9); f = T['rows'][row]; west = f == 'W'; b = base.cell(row, col, west)
        if f not in 'EW' or not h or not b.a[..., 3].any(): continue
        at, nk = (-h[0] if west else h[0], h[1]), neck(blouse, row, col, west)
        fr = head_lay.before(b.a, std[west].a, f, h[0], h[1], [q.cell(row, col, west).a for q in sl]); face(base, b, *at, fr)
        for n, sh in S.items():
            if n.startswith('hair_'): hairface(sh, sh.cell(row, col, west), *at, {rgba(c) for k in sh.j['keys'].values() if k.get('kind') == 'skin' for c, _ in k['steps'] + [[k['first'], 3]]}, 'pl_' + n, west)
        if nk is None or at[1] > 2: continue
        dx, dy = nk; t = tee.cell(row, col, west); b0 = b.copy(); F, B = fronts(t, b0, dx, dy), backs(t, b0, dx, dy)
        for n, sh in S.items():
            if n.startswith('bottom'): hips(sh.cell(row, col, west), dx, dy)
            elif n.startswith(('base', 'top', 'outer')): body(sh, sh.cell(row, col, west), dx, dy, F, B, n.startswith('base'))
    for n, sh in S.items(): Image.fromarray(sh.a).save(out + '/' + n)
    print('sideher: %s, %d sheets' % (src, len(S)))


def overlay(pl):
    """called by sheet.py's install write, after act_her and before head_lay; and the sets of poses beside the sheets"""
    root = os.path.dirname(os.path.abspath(pl)); n = main(pl, pl)
    if n and os.path.exists(root + '/index.json'):
        for s in sorted(os.listdir(root)):
            if os.path.exists(f'{root}/{s}/hands.json'): poses(f'{root}/{s}', f'{root}/{s}', pl)
    return n


LOOK = ('base', 'bottom_trousers', 'shoes_ridingboots', 'top_blouse', 'outer_apron', 'hair_bob')


def look(pl, tool, row, col):
    """her sample look in one frame, its layers over one another"""
    o = np.zeros((64, 48, 4), np.uint8)
    for n in LOOK:
        p = f'{pl}/pl_{n}{tool}_f.png'
        if p not in OPEN: OPEN[p] = Sheet(p)
        if OPEN[p].has(row): c = OPEN[p].cell(row, col, False).a; m = c[..., 3] > 127; o[m] = c[m]
    return o


OPEN = {}


def lock(pl):
    """locked/side_f.png and .json: her sample look from the side as it passed (decision 220), a frame after another, for tools/art2x/test_sh1.js, which holds the game's composer to
    it: her older locks show these frames as they were before"""
    L = []
    for tool, E, W in GROUPS:
        for rows in (E, W):
            for row, cols in rows.items():
                for col in cols:
                    if look(pl, tool, row, col).any(): L.append([tool, row, col])
    n = 24; o = np.zeros((64 * -(-len(L) // n), 48 * n, 4), np.uint8)
    for i, (t, r, c) in enumerate(L): o[i // n * 64:i // n * 64 + 64, i % n * 48:i % n * 48 + 48] = look(pl, t, r, c)
    Image.fromarray(o).save(HERE + '/locked/side_f.png', optimize=True); json.dump(dict(across=n, cells=L), open(HERE + '/locked/side_f.json', 'w'), separators=(',', ':')); print('locked/side_f: %d frames' % len(L))


if __name__ == '__main__':
    if sys.argv[1:2] == ['add']: add(sys.argv[2], sys.argv[3:])
    elif sys.argv[1:2] == ['poses']: poses(sys.argv[2], sys.argv[2], sys.argv[3])
    elif sys.argv[1:2] == ['lock']: lock(sys.argv[2])
    else: overlay(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '..', 'spr', 'sh', 'pl'))
