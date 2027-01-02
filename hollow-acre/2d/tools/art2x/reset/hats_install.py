#!/usr/bin/env python3
"""hats_install.py: her hats as the game's layer sheets behind ?sh=1 (P1 B7).

    python3 -I hats_install.py sheets <outdir>   pl_hat_<id>[_<tool>]_f.png and their JSON, for spr/sh/pl
    python3 -I hats_install.py truth <file>      a hash of every installed frame of her body wearing each hat over each
                                                 installed hair, as the game's layers must compose it (test_hat1.js)
    python3 -I hats_install.py frames [-v]       the same frames linted: no hair past the crown, no fill open to the outside
    python3 -I hats_install.py strip <id> <hair> <png>   those frames in rows, at 2x

Every hat here passed and comes from its LOCK (hats.HAT_LOCKS: locked/hat_<id>_r<round>/item.json). Nothing is drawn here.
A hat is drawn once a facing: her head holds still under every head key (only her hair's tips move), so the rest drawing
goes where the head table puts her head, in every cell her installed body draws (acc.installed_cells: the walking sheet
and the five tool sheets). An arm or a hand raised in front of her head stays in front of the hat, its marks too.
The marks go into the sheets as the game reads them:
  - #ff00ff, the cut: no hair and no beard is drawn there (src/wardrobe378.js wdComposeRows);
  - #00ffff, the brim's shade (the JSON's "brim"): the skin or hair under it one step down its own ramp, never into a deep
    step (src/sh1.js shRows, with hats.STEP's steps by number: skin 4>3>2, hair 5>4>3>2, the blush to 2).
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import sheet as SH
import acc as A
import hats as HA

B = 'f'
NONE = np.full((C.FH, C.FW), '.', dtype='<U1')


def locks():
    """{hat: its lock's data}, in the order of the folder names"""
    return {hid: json.load(open(os.path.join(HA.LOCKED, d, 'item.json'))) for d, hid in sorted(HA.HAT_LOCKS.items())}


LOCK = locks()


def key_chars(hid, key):
    """the lock's drawing with its marks; the cut carried on to the frame's edge (a lock marks it inside her bob's box: a
    fuller cut, an afro, stands past that): every empty pixel above the hat in its own columns, and beside it down to the
    row its end stops on"""
    e = LOCK[hid]['facings'][key.split('_')[0]]
    k = C.compose([(e['rows'], *e['origin'])])
    cols = HA.hat_cols(k)
    xl, xr = min(cols), max(cols)
    for x in range(C.FW):
        y1 = cols[x][0] if x in cols else cols[xl][1] + 1 if x < xl else cols[xr][1] + 1
        m = k[:y1, x] == '.'
        k[:y1, x][m] = HA.CUT
    # and the open air beside a crown that is narrower than its top or its brim (an opening in the hat has the hat on both sides)
    hat = ~np.isin(k, ['.', HA.CUT, HA.SHADE])
    for x, (y0, y1) in cols.items():
        for y in range(y0, y1):
            if k[y, x] == '.' and not (hat[y, :x].any() and hat[y, x + 1:].any()):
                k[y, x] = HA.CUT
    return k


def placed(hid, key, dx, dy, front):
    """the hat's letters and marks in a frame: moved with her head, an arm in front of her head left in front; where the frame's
    edge cuts it (the witch's tip under the raised axe, the lamp as she squats) the outline runs along the edge"""
    k = A.shift(key_chars(hid, key), dx, dy)
    edge = np.ones(k.shape, bool)
    edge[1:-1, 1:-1] = False
    k[edge & ~np.isin(k, ['.', HA.CUT, HA.SHADE])] = 'o'
    return np.where(front, '.', k)


def pal(hid):
    J = LOCK[hid]
    p = dict(J['palette'])
    p.update({'o': C.OUTLINE, HA.CUT: J['cut'], HA.SHADE: J['brim_mark']})
    return p


def keys_json(hid):
    J = LOCK[hid]
    p = J['palette']
    k = {'hat': {'look': 'hat', 'kind': 'cloth', 'first': p['O'], 'steps': [[p[c], s] for c, s in sorted(J['keys'].items(), key=lambda t: t[1])]}}
    if J.get('keys2'):
        k['hat2'] = {'look': 'hat2', 'kind': 'cloth', 'first': p['f'], 'steps': [[p[c], s] for c, s in sorted(J['keys2'].items(), key=lambda t: t[1])]}
    return {'keys': k, 'outline': C.OUTLINE, 'fixed': [], 'brim': J['brim_mark']}


def sheets(outdir, hats=None):
    os.makedirs(outdir, exist_ok=True)
    cells, names = A.installed_cells(), []
    for hid in hats or LOCK:
        kj = keys_json(hid)
        for t in A.TOOLS:
            r0, nrows = (12, 4) if t else (0, 29)
            full, fr = np.zeros((nrows * C.FH, 9 * C.FW, 4), np.uint8), {}
            for name, cs, key, dx, dy, front in cells.get(t, []):
                a = C.render(placed(hid, key, dx, dy, front), pal(hid))
                for r, c in cs:
                    full[(r - r0) * C.FH:(r - r0 + 1) * C.FH, c * C.FW:(c + 1) * C.FW] = a
                    fr[str(r)] = fr.get(str(r), 0) | 1 << c
            n = '%s%s_%s' % (LOCK[hid]['sheet'], t, B)
            Image.fromarray(full, 'RGBA').save(os.path.join(outdir, n + '.png'), optimize=True)
            js = dict(kj, frames=fr)
            if t:
                js['rows'] = [12, 16]
            json.dump(js, open(os.path.join(outdir, n + '.json'), 'w'), separators=(',', ':'), sort_keys=True)
            names.append(n)
    print('hats: %d sheets (%s)' % (len(names), ', '.join(hats or LOCK)))
    return names


def overlay(outdir):
    """called by sheet.py's install write, after the head items'. Refused while a lock is not its drawing"""
    if HA.check_hat_locks():
        raise SystemExit('hats: a lock has changed, nothing laid')
    return sheets(outdir)


# ---- the truth: her layers by depth (sheet.Z), the hair cut by the hat's marks, the hat over it and the brim's shade
def hairs(pl):
    """the installed hair styles in a sheets folder: {id: sheet name without the body}; '' her bald head"""
    out = {'': None}
    for n in sorted(os.listdir(pl)):
        if n.startswith('pl_hair_') and n.endswith('_%s.png' % B) and not any(n.endswith(t + '_%s.png' % B) for t in A.TOOLS if t):
            out[n[8:-6]] = n[:-6]
    return out


def shade_map(pl, sheet):
    """raw colour -> the colour one step down, for a sheet's skin and hair keys"""
    J = json.load(open(os.path.join(pl, '%s_%s.json' % (sheet, B))))
    m = {}
    for k in J['keys'].values():
        st = {s: h for h, s in k['steps']}
        if k['kind'] == 'skin':
            m.update({st[4]: st[3], st[3]: st[2]})
            for d in J.get('derive', []):
                if d[2] == 3:
                    m[d[0]] = st[2]
        elif k['kind'] == 'hair':
            m.update({st[s]: st[s - 1] for s in (5, 4, 3) if s in st and s - 1 in st})
    return {tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)): tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)) for h, v in m.items()}


def cell_of(pl, sheet, t, r, c, cache={}):
    p = os.path.join(pl, '%s%s_%s.png' % (sheet, t, B))
    r0 = 12
    if not t or not os.path.exists(p):
        p, r0 = os.path.join(pl, '%s_%s.png' % (sheet, B)), 0
    if p not in cache:
        cache[p] = np.array(Image.open(p).convert('RGBA'))
    return cache[p][(r - r0) * C.FH:(r - r0 + 1) * C.FH, c * C.FW:(c + 1) * C.FW]


def frames_worn(hid, hair, pl):
    """{(tool, row, col): (rgba, name, hat chars)} of every installed cell; hid None: no hat"""
    lay = [SH.LAYERS[B][k][0] for k in sorted(SH.LAYERS[B], key=lambda l: SH.Z[l]) if k != 'hair']
    sty = hairs(pl)[hair]
    down = {}
    for s in [lay[0]] + ([sty] if sty else []):
        down.update(shade_map(pl, s))
    out = {}
    for t, L in A.installed_cells().items():
        for name, cs, key, dx, dy, front in L:
            k = placed(hid, key, dx, dy, front) if hid else NONE
            for r, c in cs:
                f = np.zeros((C.FH, C.FW, 4), np.uint8)
                for s in lay:
                    a = cell_of(pl, s, t, r, c)
                    f[a[..., 3] > 0] = a[a[..., 3] > 0]
                if sty:
                    a = cell_of(pl, sty, t, r, c)
                    m = (a[..., 3] > 0) & (k != HA.CUT)
                    f[m] = a[m]
                if hid:
                    for y, x in zip(*np.nonzero(k == HA.SHADE)):
                        q = down.get(tuple(int(v) for v in f[y, x, :3]))
                        if f[y, x, 3] and q:
                            f[y, x, :3] = q
                    m = ~np.isin(k, ['.', HA.CUT, HA.SHADE])
                    f[m] = C.render(k, pal(hid))[m]
                out[(t, r, c)] = (f, name, k)
    return out


def truth(path, pl):
    out = {}
    for hid in LOCK:
        for hair in hairs(pl):
            out['%s|%s' % (hid, hair)] = {'%s|%d|%d' % k: A.fnv(v[0]) for k, v in frames_worn(hid, hair, pl).items()}
    json.dump(out, open(path, 'w'))
    print('wrote', path, len(out), 'looks')


def lint_frames(pl, verbose=False):
    """each hat over each installed hair in every frame: no pixel of hair or scalp above the hat's top in its own columns
    (but an arm in front), and no fill pixel of the hat open to the outside"""
    bad = 0
    out_c = tuple(int(C.OUTLINE[i:i + 2], 16) for i in (1, 3, 5))
    for hid in LOCK:
        deep = tuple(int(LOCK[hid]['palette']['I'][i:i + 2], 16) for i in (1, 3, 5))
        for hair in hairs(pl):
            L, n = [], 0
            for (t, r, c), (f, name, k) in frames_worn(hid, hair, pl).items():
                n += 1
                hat = ~np.isin(k, ['.', HA.CUT, HA.SHADE])
                op, q = f[..., 3] > 0, 0
                bare = frames_worn.__dict__.setdefault('bare', {}).get((hair, pl)) or frames_worn.__dict__['bare'].setdefault((hair, pl), frames_worn(None, '', pl))
                body = bare[(t, r, c)][0][..., 3] > 0
                for x in np.nonzero(hat.any(0))[0]:
                    y0 = np.nonzero(hat[:, x])[0][0]
                    q += int((op[:y0, x] & ~body[:y0, x]).sum())
                e = 0
                for y, x in zip(*np.nonzero(hat)):
                    if tuple(int(v) for v in f[y, x, :3]) in (out_c, deep):
                        continue
                    if any(not (0 <= y + v < C.FH and 0 <= x + u < C.FW) or not op[y + v, x + u] for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                        e += 1
                if q or e:
                    L.append((name, 'hair above the hat %d' % q if q else '', 'open fill %d' % e if e else ''))
            print('%s over %s: %d frames, %s' % (hid, hair or 'her bald head', n, 'clean' if not L else '%d with a fault' % len(L)))
            for q in L[:None if verbose else 4]:
                print('   ', *q)
            bad += len(L)
    return bad


def strip(hid, hair, png, pl):
    T = frames_worn(hid, hair, pl)
    rows = [x for x in sorted({(t, r) for t, r, c in T}) if x[0] in ('', '_hoe', '_axe')]
    im = Image.new('RGBA', (9 * 88, len(rows) * 112), (104, 112, 100, 255))
    for j, (t, r) in enumerate(rows):
        for c in range(9):
            if (t, r, c) in T:
                im.alpha_composite(Image.fromarray(T[(t, r, c)][0][6:62, 2:46]).resize((88, 112), Image.NEAREST), (c * 88, j * 112))
    im.save(png)
    print(png, im.size)


if __name__ == '__main__':
    PL = os.environ.get('SH_PL') or os.path.join(HERE, '..', '..', '..', 'spr', 'sh', 'pl')
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'frames'
    if cmd == 'sheets':
        sheets(sys.argv[2])
    elif cmd == 'truth':
        truth(sys.argv[2], PL)
    elif cmd == 'frames':
        sys.exit(1 if lint_frames(PL, '-v' in sys.argv) else 0)
    elif cmd == 'strip':
        strip(sys.argv[2], sys.argv[3], sys.argv[4], PL)
