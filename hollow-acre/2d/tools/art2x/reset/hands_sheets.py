#!/usr/bin/env python3
"""hands_sheets.py: the player's small movements (idle.py, hands.py) as the game's sheets, him and her, every garment and every haircut that has the new art.

  python3 -I hands_sheets.py write [m|f]     spr/sh/hands/<layer>_<m|f>.png, things_<m|f>.png and hands.json (both bodies if none is named)
  python3 -I hands_sheets.py check [m|f]     are the written sheets still what the drawing gives? (draws them again beside them and compares)

A sheet has 9 frames of 48 x 64 a row, every row one facing (hands.json "rows": N, E, W, S), the same frames in the same place for every layer of a body. Frames
whose every layer is the same are kept once (a book and the journal are held alike), so hands.json says for each movement, facing and picture:
[frame, thing or -1, glow], and for each frame how far the head is from where it stands idle ("head": the places of the face, for what is painted on it). The things in the hands lie on a sheet
of their own (cell 64 x 72, his 48 from its column 8), already cut out where a hand lies over them. The colours follow the plain sheets' own keys
(spr/sh/index.json): the game (src/hands3.js) reads both."""
import functools, io, json, os, sys, contextlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import core as C
import limb as B
import ruler as Z
import him as HI
import him_t as HT
import idle as I
import hands as HD
import farm_her as FH
import him_clothes_f as HC
import him_clothes_m as CM
import him_clothes_pop as POP
import garment_motion as GM

OUT = os.path.join(HERE, '..', '..', '..', 'spr', 'sh', 'hands')
PL = os.path.join(HERE, '..', '..', '..', 'spr', 'sh', 'pl')
W, H, TW, TH, TX = 48, 64, 64, 72, 8
CLIPS = {'small': 'NESW', 'journal': 'NESW', 'book': 'NESW', 'note': 'NESW', 'knock': 'NESW', 'lantern': 'NESW'}
WHO = {'m': 'him', 'f': 'her'}
src = lambda clip: I if clip in I.OWN else HD
CLIPS = {c: ''.join(f for f in fs if f in src(c).POSE['him'][c]) for c, fs in CLIPS.items()}
FRAMES = [(c, f, k) for c, fs in CLIPS.items() for f in fs for k in range(len(src(c).POSE['him'][c][f]))]


def parts_of(clip, f, k):
    """which of his standing pixels a frame keeps as they stand: his legs, an arm that hangs (what a movement doesn't touch must not jump when it begins)"""
    s, a, b = src(clip).frames('him', clip, f)[k][:3]; box = []
    if s['legs'] == 'stand' and not any(s['lean']):
        box.append((slice(52, 64), slice(0, 48)))
    if clip == 'knock' and k < 3:                          # (he leans from the shoulders: his legs stay where they stand)
        box.append((slice(52, 64), slice(0, 48)))
    elif box:
        if f in 'SN':
            if a is None:
                box.append((slice(37, 64), slice(0, 48 if b is None else 23)))
            if b is None:
                box.append((slice(37, 64), slice(25, 48)))
    return box


# ------------------------------------------------------------------ his layers
def plain(clip, f, k, hair=HI.HAIR):
    """{layer: letters} of his plain look"""
    seq = HI.idle(f, 0, hair) if clip == 'idle' else HT.tool_frame(clip, f, k, hair)
    ch, lay = HI.compose(seq); bch, blay = HI.bare(seq); un = HI.under(seq); out = {}
    for L in HI.SHEETS:
        g = np.where(lay == L, ch, '.')
        if L == 'base':
            g = np.where(g == '.', np.where(ch == '.', '.', un), g)
        elif L != 'hair':
            g = np.where((g == '.') & (lay == 'hair') & (blay == L), bch, g)
        out[L] = g
    return out


def his():
    """{sheet's stem: [letters of each frame]}, the crumbs closed"""
    L = {}; items = list(CM.ITEMS); own = {'top': 'tee', 'bottom': 'trousers', 'shoes': 'boots'}
    def kept(clip, f, k, g, st):
        g = g.copy()
        for y, x in parts_of(clip, f, k):
            g[y, x] = st[y, x]
        return g
    for l, (stem, _, _) in HI.SHEETS.items():
        L[stem] = []
    st = {f: plain('idle', f, 0) for f in 'SENW'}
    for c, f, k in FRAMES:
        q = plain(c, f, k)
        for l in q:
            L[HI.SHEETS[l][0]].append(kept(c, f, k, q[l], st[f][l]))
    for cut, hid in list(HI.CUTS.items())[1:]:
        s2 = {f: plain('idle', f, 0, hid)['hair'] for f in 'SENW'}
        L['pl_hair_' + cut] = [kept(c, f, k, plain(c, f, k, hid)['hair'], s2[f]) for c, f, k in FRAMES]
    for i in items:
        s2 = {f: CM.layered('idle', f, 0, (i,))[2][i] for f in 'SENW'}
        L[HC.SLOT[i][1]] = [kept(c, f, k, CM.layered(c, f, k, (i,))[2][i], s2[f]) for c, f, k in FRAMES]
    code = lambda a: np.where(a == '.', 0, np.where(a == 'o', 1, 2)).astype(np.uint8)
    stem = dict({i: HC.SLOT[i][1] for i in items}, base='pl_base', hair='pl_hair_shaggy', **{own[l]: HI.SHEETS[l][0] for l in own})
    left = {}
    for n in range(9):
        S = {i: np.stack([code(a[POP.TOP:]) for a in L[s]]) for i, s in stem.items()}; new = {}; old = POP.load
        POP.load = lambda d: (S, list(FRAMES)); say = io.StringIO()
        try:
            with contextlib.redirect_stdout(say):
                bad = POP.check(None, close=new, say=True)
        finally:
            POP.load = old
        left = say.getvalue(); m = 0
        for i, fr in new.items():
            for key, cells in fr.items():
                j = FRAMES.index(key)
                for y, x in cells:
                    if L['pl_hair_shaggy'][j][y, x] == '.' and L[stem[i]][j][y, x] != 'o':
                        L[stem[i]][j][y, x] = 'o'; m += 1
        print('him: round %d, %d faults, %d cells closed' % (n, bad, m), flush=True)
        if not m:
            break
    his.left = left
    return L


# ------------------------------------------------------------------ hers
def hers():
    styles = sorted(n[len('pl_hair_'):-len('_f.png')] for n in os.listdir(PL) if n.startswith('pl_hair_') and n.endswith('_f.png') and n[:-6].split('_')[-1] not in ('hoe', 'can', 'axe', 'pick', 'rod', 'uh'))
    L = {FH.SHEET[i]: [FH.layers(c, f, k)[i].copy() for c, f, k in FRAMES] for i in ('base',) + tuple(FH.ITEMS)}
    for v in L.values():                                   # (knocking she leans from the shoulders: her legs stay where they stand)
        for j, (c, f, k) in enumerate(FRAMES):
            if c == 'knock' and k < 3:
                v[j][50:] = v[FRAMES.index((c, f, 3))][50:]
    return L, {'pl_hair_' + h: [FH.hair(h, c, f, k) for c, f, k in FRAMES] for h in styles}


# ------------------------------------------------------------------ the things in the hands
def things(who):
    """[(behind, before)] as pictures of TW x TH, one a frame of FRAMES, None where there is nothing"""
    out = []
    for c, f, k in FRAMES:
        r = src(c).frames(who, c, f)[k]; p = []
        for px in (r[4], r[5]):
            a = np.zeros((TH, TW, 4), np.uint8)
            for (x, y), v in px.items():
                v = I.PAL[v] if len(v) == 1 else v; v = v if isinstance(v, str) else '#%02x%02x%02x' % tuple(v[:3])
                if not (0 <= x + TX < TW and 0 <= y < TH):
                    raise SystemExit('%s %s %s %d: a thing leaves its cell at %d,%d' % (who, c, f, k, x, y))
                a[y, x + TX] = tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
            p.append(a if a.any() else None)
        out.append(p)
    return out


def glow(c, who, f, k):
    return HD.POSE[who][c][f][k].get('glow', 0) if c == 'lantern' else 0


def write(bodies='mf', out=OUT):
    os.makedirs(out, exist_ok=True); P = os.path.join(out, 'hands.json')
    T = json.load(open(P)) if os.path.exists(P) else {'v': 1, 'fw': W, 'fh': H, 'tw': TW, 'th': TH, 'tx': TX}
    for bd in bodies:
        who = WHO[bd]
        if bd == 'm':
            L = {s: [C.render(g, HI.HM.PAL) for g in v] for s, v in his().items()}
        else:
            a, b = hers(); name = {v: i for i, v in FH.SHEET.items()}; L = {s: [C.render(g, FH.PAL(name[s])) for g in v] for s, v in a.items()}; L.update(b)
        # the frames that are really different
        seen, order = {}, []
        for j in range(len(FRAMES)):
            key = (FRAMES[j][1], b''.join(L[s][j].tobytes() for s in sorted(L))); order.append(seen.setdefault(key, len(seen)))
        first = [order.index(i) for i in range(len(seen))]; dirs, cell = '', {}
        for f in 'NEWS':                                   # every row one facing
            mine = [n for n, j in enumerate(first) if FRAMES[j][1] == f]
            cell.update((n, len(dirs) * 9 + i) for i, n in enumerate(mine)); dirs += f * -(-len(mine) // 9)
        rows = len(dirs); order = [cell[n] for n in order]; at = {cell[n]: j for n, j in enumerate(first)}; heads = [None] * (rows * 9)
        for i, j in at.items():
            c, f, k = FRAMES[j]; q = src(c).frames(who, c, f)[k][0]; heads[i] = [int(q['head'][0]), int(q['head'][1] + q['dy'])]
        for s, v in L.items():
            a = np.zeros((rows * H, 9 * W, 4), np.uint8)
            for i, j in at.items():
                a[i // 9 * H:i // 9 * H + H, i % 9 * W:i % 9 * W + W] = v[j]
            Image.fromarray(a, 'RGBA').save(os.path.join(out, '%s_%s.png' % (s[3:], bd)), optimize=True)
        th = things(who); tseen, tk = {}, []
        for behind, before in th:
            tk.append([-1 if a is None else tseen.setdefault(a.tobytes(), len(tseen)) for a in (behind, before)])
        pics = [np.frombuffer(k, np.uint8).reshape(TH, TW, 4) for k in tseen]; tr = -(-len(pics) // 9); a = np.zeros((tr * TH, 9 * TW, 4), np.uint8)
        for i, p in enumerate(pics):
            a[i // 9 * TH:i // 9 * TH + TH, i % 9 * TW:i % 9 * TW + TW] = p
        Image.fromarray(a, 'RGBA').save(os.path.join(out, 'things_%s.png' % bd), optimize=True)
        table = {}
        for j, (c, f, k) in enumerate(FRAMES):
            if tk[j][0] >= 0:
                raise SystemExit('a thing behind the body: hands.json has no place for it yet')
            g = glow(c, who, f, k); table.setdefault(c, {}).setdefault(f, []).append([order[j], tk[j][1]] + ([g] if g else []))
        T[bd] = {'rows': dirs, 'head': heads, 'layers': sorted(s[3:] for s in L), 'clips': table}
        if bd == 'm':
            print(his.left[-1500:])
        print('%s: %d sheets of %d rows (%d frames for %d pictures), %d things' % (who, len(L), rows, len(first), len(FRAMES), len(pics)))
    with open(P, 'w') as q:
        json.dump(T, q, separators=(',', ':'), sort_keys=True); q.write('\n')
    print('%d KB in %s' % (sum(os.path.getsize(os.path.join(out, n)) for n in os.listdir(out)) // 1024, os.path.relpath(out, os.path.join(HERE, '..', '..', '..'))))


if __name__ == '__main__':
    bodies = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] in 'mf' else 'mf'
    if sys.argv[1] == 'write':
        write(bodies)
    elif sys.argv[1] == 'check':
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            write(bodies, d); bad = []
            for n in sorted(os.listdir(d)):
                q = os.path.join(OUT, n)
                same = os.path.exists(q) and (all(json.load(open(q)).get(b) == v for b, v in json.load(open(os.path.join(d, n))).items()) if n.endswith('.json')
                                              else np.array_equal(np.array(Image.open(q).convert('RGBA')), np.array(Image.open(os.path.join(d, n)).convert('RGBA'))))
                if not same:
                    bad.append(n)
        print('%d faults %s' % (len(bad), ' '.join(bad))); sys.exit(bool(bad))
