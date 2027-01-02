"""Her tee, shirt, sweater, hoodie, shorts and skirt when she takes something up (rows 16 to 19), decision 219. The bend itself is her blouse's, which has
been in the game all along: where its sleeve runs, this arm runs; every garment keeps its own sleeve, hem, hood, pocket and ribs.
The sheets are garment_motion.py's and sheet.py's own; these rows are laid into them last (sheet.py write --install calls overlay()).
    python3 -I act_her.py [folder]      lay them (spr/sh/pl) and check: no loose pixel, no skin that only a garment's gap shows, all 24 frames"""
import sys, os, json, math
import numpy as np
from PIL import Image
LINE = (46, 26, 1)
TOPS = {'tee': 4.6, 'shirt': 6.2, 'sweater': 99, 'hoodie': 99}
SKIN = {1: '#85383a', 2: '#de7e6e', 3: '#fcc49c', 4: '#fedca7'}
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


class Sh:
    def __init__(s, d, n):
        s.n = n; s.a = np.array(Image.open(f'{d}/{n}.png').convert('RGBA')); s.j = json.load(open(f'{d}/{n}.json')); s.step = {}; s.ramp = {}
        for slot, k in s.j['keys'].items():
            for h, st in [[k['first'], 3]] + k['steps']: s.step.setdefault(rgb(h), (slot, max(1, min(4, st)))); s.ramp.setdefault((slot, max(1, min(4, st))), rgb(h))
    def grow(s, rows):
        if s.a.shape[0] < rows * 64: s.a = np.concatenate([s.a, np.zeros((rows * 64 - s.a.shape[0], s.a.shape[1], 4), np.uint8)])
    def cell(s, r, c): return s.a[r * 64:r * 64 + 64, c * 48:c * 48 + 48]


def px(c, x, y): return tuple(int(v) for v in c[y, x, :3]) if 0 <= x < 48 and 0 <= y < 64 and c[y, x, 3] > 127 else None
def put(c, x, y, v):
    if 0 <= x < 48 and 0 <= y < 64: c[y, x] = (*v, 255) if v else (0, 0, 0, 0)


def parts(c):
    """the pieces of a garment that its own lines divide"""
    seen, out = set(), []
    for y in range(64):
        for x in range(48):
            p = px(c, x, y)
            if p is None or p == LINE or (x, y) in seen: continue
            q, S = [(x, y)], set()
            while q:
                u = q.pop()
                if u in S: continue
                S.add(u)
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    v = (u[0] + dx, u[1] + dy); t = px(c, *v)
                    if t and t != LINE and v not in S: q.append(v)
            seen |= S; out.append(S)
    return out


def arms(blouse, c, b, side):
    """[(sleeve pixels with their lines, shoulder, tip, the arm's pixels below it in the base)]"""
    skin = [S for S in parts(b) if min(y for _, y in S) > 40 and len(S) > 3]; A = []
    P = [S for S in parts(c) if {blouse.step.get(px(c, *q), ('', 0))[0] for q in S} <= {'top2'}]
    if not side:                                                       # towards us or away: everything of the sleeve on that side of her
        for left in (True, False):
            S = set().union(*[q for q in P if (sum(x for x, _ in q) / len(q) < 18.5) == left and (left or sum(x for x, _ in q) / len(q) > 28.6)] or [set()])
            if not left: S = S | {q for q in set().union(*parts(c)) if q[0] >= 30 and blouse.step[px(c, *q)][0] == 'top2'}     # (bent low, no line parts that sleeve from her back)
            H = set().union(*[q for q in skin if (sum(x for x, _ in q) / len(q) < 23.5) == left] or [set()])
            if not S or not H: continue
            y0 = min(y for _, y in S); T = [x for x, y in S if y <= y0 + 1]; sh = (sum(T) / len(T), y0 - .5); A.append((S, sh, max(H, key=lambda q: math.hypot(q[0] - sh[0], q[1] - sh[1])), H))
        return A
    for H in skin:
        hx, hy = min(H, key=lambda q: q[1]); best = None
        for S in P:
            if len(S) < 8: continue
            d = min(math.hypot(x - hx, y - hy) for x, y in S)
            if d < 4.5 and (best is None or d < best[0]): best = (d, S)
        if best is None: continue
        S = best[1]; y0 = min(y for _, y in S); sh = (sum(x for x, y in S if y <= y0 + 1) / sum(1 for x, y in S if y <= y0 + 1), y0 - .5)
        tip = max(H, key=lambda q: math.hypot(q[0] - sh[0], q[1] - sh[1])); A.append((S, sh, tip, H))
    return A


def lines(c, S): return {(x + dx, y + dy) for x, y in S for dx in (-1, 0, 1) for dy in (-1, 0, 1) if px(c, x + dx, y + dy) == LINE}


def holes(cells):
    o = np.zeros((64, 48), bool)
    for q in cells: o |= q[..., 3] > 127
    p = np.pad(o, 1); h = ~o & p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
    return [(int(x), int(y)) for y, x in zip(*np.nonzero(h)) if y < 56]    # (lower it is the gap between her boots)


def main(src, out):
    os.makedirs(out, exist_ok=True); G = {n: Sh(src, f'pl_{n}_f') for n in ['base', 'top_blouse', 'bottom_trousers', 'bottom_shorts', 'bottom_skirt'] + ['top_' + t for t in TOPS]}
    for g in G.values(): g.grow(20)
    base, bl, tr = G['base'], G['top_blouse'], G['bottom_trousers']; say = []
    for row, st in ((16, 8), (17, 9), (18, 10), (19, 11)):
        side = row in (17, 19)
        for n, g in G.items():
            if n in ('base', 'top_blouse', 'bottom_trousers'): continue
            for c in range(6): g.cell(row, c)[:] = g.cell(st, 0) if c in (0, 5) else 0
        for c in (0, 5):                                               # she begins and ends as she stands
            if not (base.cell(row, c) == base.cell(st, 0)).all(): say.append(f'{row}.{c} base is not the standing one'); base.cell(row, c)[:] = base.cell(st, 0); bl.cell(row, c)[:] = bl.cell(st, 0); tr.cell(row, c)[:] = tr.cell(st, 0)
        y0 = min(y for y in range(64) for x in range(48) if px(bl.cell(st, 0), x, y))
        for c in range(1, 5):
            B, L, T = base.cell(row, c), bl.cell(row, c), tr.cell(row, c); dy = min(y for y in range(64) for x in range(48) if px(L, x, y)) - y0
            if row == 18 and c in (2, 3): dy = 8
            seen = B.copy(); seen[(L[..., 3] > 127) | (T[..., 3] > 127)] = 0      # (what this file has put under her clothes before is no hand: a second run is the first again)
            A = arms(bl, L, seen, side); say.append(f'{row}.{c} dy {dy} arms {len(A)}'); sleeve = set().union(*[a[0] | lines(L, a[0]) for a in A]) if A else set()
            low = max(y for y in range(64) for x in range(48) if px(L, x, y) and (bl.step.get(px(L, x, y), ('', 0))[0] == 'top'))
            bare = B.copy()
            for S, sh, tip, H in A:                                    # her arm under the sleeve: only a short sleeve shows it
                for q in S | lines(L, S):
                    if px(B, *q) is None:
                        p = px(L, *q); put(bare, *q, LINE if p == LINE else rgb(SKIN[3 if bl.step[p][1] > 2 else 2]))
            legs = {(x, y) for y in range(64) for x in range(48) if px(T, x, y)}
            for q in legs:
                if px(B, *q) is None: p = px(T, *q); put(bare, *q, LINE if p == LINE else rgb(SKIN[2 if q[1] > 57 else max(2, min(3, tr.step[p][1]))]))
            for t, L0 in TOPS.items():
                g = G['top_' + t]; C = g.cell(row, c); R = lambda k: g.ramp[('top', k)]
                # the body: turned to us or away it is the standing one, lower and, deep down, shorter; from the side it is the blouse's
                hem = max(y for y in range(64) for x in range(20, 28) if px(g.cell(st, 0), x, y))
                if not side:
                    rows = list(range(36 if t == 'hoodie' else y0, hem + 1)); room = low + (1 if px(g.cell(st, 0), 24, hem) == LINE else 1) - (rows[0] + dy) + 1
                    while len(rows) > room: rows.pop(max(4, len(rows) // 2))
                    for i, r in enumerate(rows):
                        Y = rows[0] + dy + i
                        for x in range(12, 37):
                            if (x, Y) in sleeve and not (t == 'hoodie' and r < 38): continue
                            if 18 <= x <= 29 or r <= y0 + 1 and px(L, x, Y): put(C, x, Y, px(g.cell(st, 0), x, r))
                            if px(L, x, Y) == LINE and px(C, x, Y) is None and Y <= low: put(C, x, Y, LINE)
                else:
                    for y in range(64):
                        for x in range(48):
                            p = px(L, x, y)
                            if p is None or (x, y) in sleeve: continue
                            put(C, x, y, LINE if p == LINE else R(bl.step[p][1]))
                    xs = [x for x in range(48) if px(L, x, low) not in (None, LINE)]
                    if t in ('tee', 'shirt'):
                        for x in range(min(xs), max(xs) + 1): put(C, x, low + 1, LINE)
                    else:
                        for x in range(min(xs), max(xs) + 1):
                            k = bl.step[px(L, x, low)][1]; put(C, x, low, R(max(1, k - 1))); put(C, x, low + 1, R(max(1, min(4, k + (x % 2)))) if x % 2 else R(max(1, k - 1)))
                    if t == 'hoodie':                                  # the hood lies on her shoulders
                        s0 = g.cell(st, 0); E = row == 19; n1 = [x for x in range(48) if px(L, x, y0 + dy) == LINE]; n0 = [x for x in range(48) if px(bl.cell(st, 0), x, y0) == LINE]
                        ddx = (min(n1) - min(n0)) if E else (max(n1) - max(n0))
                        for y in range(34, 43):
                            for x in range(48):
                                if (x < 21 if E else x > 28) and px(s0, x, y): put(C, x + ddx, y + dy, px(s0, x, y))
                for S, sh, tip, H in A:
                    ax, ay = tip[0] - sh[0], tip[1] - sh[1]; n_ = math.hypot(ax, ay); ax /= n_; ay /= n_
                    along = lambda q: (q[0] - sh[0]) * ax + (q[1] - sh[1]) * ay
                    if L0 < 50:
                        for q in S:
                            a = along(q)
                            if a < L0: put(C, *q, R(bl.step[px(L, *q)][1]))
                            elif a < L0 + 1: put(C, *q, LINE)
                        for q in lines(L, S):
                            if along(q) < L0 + 1 or px(C, *q): put(C, *q, LINE)
                    else:
                        for q in S: put(C, *q, R(bl.step[px(L, *q)][1]))
                        for q in lines(L, S): put(C, *q, LINE)
                        far = along(tip)
                        for q in H | lines(seen, H):
                            d = far - along(q)
                            if d > 3.6: p = px(B, *q); put(C, *q, LINE if p == LINE else R({1: 1, 2: 2, 3: 3, 4: 4}[base.step.get(p, ('', 2))[1]]))
            # shorts end above the knee, the skirt hangs from the waist and lies wider the lower she is
            top = min(y for _, y in legs); S_ = G['bottom_shorts']; C = S_.cell(row, c)
            for x, y in legs:
                p = px(T, x, y); cut = top + 4
                if y < cut: put(C, x, y, LINE if p == LINE else S_.ramp[('bottom', tr.step[p][1])])
                elif y == cut: put(C, x, y, LINE)
            K = G['bottom_skirt']; C = K.cell(row, c); s0 = K.cell(st, 0); rs = [y for y in range(64) if any(px(s0, x, y) for x in range(48))]; a = low + 1
            want = min(len(rs), 60 - a); bx = [x for x in range(48) if px(L, x, low) not in (None, LINE)] + [x for x, y in legs if y <= a + 1]
            while len(rs) > want: rs.pop(len(rs) // 2)
            s0 = s0.copy()
            for y in rs:                                               # (the hand that lies on it as she stands is not in the way here)
                X = [x for x in range(48) if px(s0, x, y)]; cl = [x for x in X if px(s0, x, y) != LINE]
                for x in range(min(X) + 1, max(X)):
                    if px(s0, x, y) is None: put(s0, x, y, px(s0, min(cl, key=lambda k: abs(k - x)), y) if cl else LINE)
            X0 = lambda r: [x for x in range(48) if px(s0, x, r)]
            w0 = X0(rs[1]); mid = (min(bx) + max(bx)) / 2; ddx = round(mid - (min(w0) + max(w0)) / 2) if side else 0
            for i, r in enumerate(rs):
                sx = X0(r); p, q = min(sx) + ddx, max(sx) + ddx
                if side: p, q = min(p, min(bx) - 1 - min(2, i // 2)), max(q, max(bx) + 1 + min(2, i // 2))
                elif i < len(rs) - 1:
                    lx = [x for x, y in legs if y == a + i]; p, q = min([p] + [x for x in lx]), max([q] + [x for x in lx])
                for x in range(p, q + 1):
                    u = min(sx) + round((x - p) * (max(sx) - min(sx)) / (q - p)); v = px(s0, u, r)
                    if v: put(C, x, a + i, v)
            for S, sh, tip, H in A:                                    # her hand is before it
                for q in H | lines(seen, H):
                    for g in (K, S_): put(g.cell(row, c), *q, None)
            B[:] = bare
            for t in TOPS:                                             # a gap of one pixel between arm and side is a line
                C = G['top_' + t].cell(row, c)
                for x, y in holes([B, T, C]): put(C, x, y, LINE)
    for n, g in G.items():
        if n.startswith(('top_', 'bottom_')) and n not in ('top_blouse', 'bottom_trousers'):
            for r in range(16, 20): g.j['frames'][str(r)] = 63
        if n in ('top_blouse', 'bottom_trousers') and out == src:
            continue                                                   # (they have had these rows from the start)
        Image.fromarray(g.a).save(f'{out}/{g.n}.png'); json.dump(g.j, open(f'{out}/{g.n}.json', 'w'), separators=(',', ':'), sort_keys=True)
    return say


def check(d):
    """every look of her garments in every frame of these rows: nothing see-through inside her, no pixel alone"""
    bad = []; G = {n: Sh(d, f'pl_{n}_f') for n in ['base', 'bottom_trousers', 'bottom_shorts', 'bottom_skirt', 'shoes_ridingboots', 'top_blouse'] + ['top_' + t for t in TOPS]}
    for row in range(16, 20):                                          # her hands are seen in every garment (a long sleeve takes her forearm)
        for c in range(1, 5):
            L, T, B = (G[n].cell(row, c) for n in ('top_blouse', 'bottom_trousers', 'base')); seen = B.copy(); seen[(L[..., 3] > 127) | (T[..., 3] > 127)] = 0
            for H in [a[3] for a in arms(G['top_blouse'], L, seen, row in (17, 19))]:
                for n in ['bottom_shorts', 'bottom_skirt'] + ['top_' + t for t in TOPS]:
                    k = sum(px(G[n].cell(row, c), *q) is not None for q in H)
                    if k > len(H) * .62: bad.append(f'{n} {row}.{c}: {k} of her hand\'s {len(H)} pixels are covered')
    for t in ['blouse'] + list(TOPS):
        for b in ('trousers', 'shorts', 'skirt'):
            L = ['base'] + (['shoes_ridingboots', 'bottom_' + b] if b == 'skirt' else ['bottom_' + b, 'shoes_ridingboots']) + ['top_' + t]
            for row in range(16, 20):
                for c in range(6):
                    o = np.zeros((64, 48), bool)
                    for l in L: o |= G[l].cell(row, c)[..., 3] > 127
                    p = np.pad(o, 1); alone = o & ~(p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:])
                    for y, x in zip(*np.nonzero(alone)): bad.append(f'{t}/{b} {row}.{c}: a pixel alone at {x},{y}')
                    for x, y in holes([G[l].cell(row, c) for l in L]): bad.append(f'{t}/{b} {row}.{c}: a hole of one pixel at {x},{y}')
    return bad


def hairs(d):
    """bent down and facing away her hair falls unbroken over her back: the standing cut, lowered, as his is (it was cut in two along a shoulder line). The bob has frames of its own"""
    import glob, re
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import head_lay as H
    S = H.Sheets(d); P, _ = H.cells(S, 'f'); skin = [rgb(c) for c in SKIN.values()] if isinstance(SKIN, dict) else [rgb(c) for c in SKIN if c]
    for p in sorted(glob.glob(f'{d}/pl_hair_*_f.png')):
        n = os.path.basename(p)[:-4]
        if re.search('_(hoe|can|pick|axe|rod)_', n) or '_bob_' in n: continue
        a = S(n)[0].copy(); st = H.cut(a, 8, 0).copy()
        for at, r, c, f, dx, dy, fr in P['']:
            if r != 16 or not 1 <= c <= 4: continue
            q = H.cut(a, 16, c); m = H.moved(st, dx, dy); m[59:] = 0; e = (m[58, :, 3] > 127) & (st[59 - dy, :, 3] > 127); m[58, e] = (*LINE[:3], 255)
            nape = np.zeros((64, 48), bool)
            for k in skin: nape |= (m[..., :3] == k[:3]).all(2)
            m[nape & (q[..., 3] < 128)] = 0; q[:] = m                    # (the nape goes under her collar)
        Image.fromarray(a).save(p)


def overlay(outdir):
    main(outdir, outdir); hairs(outdir); return []


if __name__ == '__main__':
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'spr', 'sh', 'pl')
    overlay(d); B = check(d); print(f'{len(B)} faults in 15 looks of 24 frames'); print('\n'.join(B[:30])); sys.exit(1 if B else 0)
