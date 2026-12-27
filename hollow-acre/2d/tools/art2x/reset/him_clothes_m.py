#!/usr/bin/env python3
"""him_clothes_m.py: the male player's clothes IN MOTION: the shirt, the jeans, the overalls and the jacket (at rest: him_clothes_f.py) on every
frame he has: idle and blink, walk and run (him_w, him_r), the five tools (him_t), the act (him_a), in four facings.

HOW THE CLOTH FOLLOWS. Nothing is animated twice: a frame of his plain look (him.py's list of parts) is dressed part by part.
  body     the typed rest piece, cut into the frame's own bands: it sways with the shoulders, leans with the run, sits still over the hips.
  sleeve   his arms are typed bare under a tee's sleeve; the hem line in each arm grid says where the elbow side begins and which way the arm
           goes. The SHIRT's roll (a dark line, a lit band of two rows) is laid on along the arm from there; the JACKET's sleeve runs on to the
           wrist, a pixel wider on the outside, with its two pale cuff rows, and leaves the hand. It is the same arm: no second one is drawn.
  legs     the JEANS and the OVERALLS are his trouser legs in their own cloth, with the pockets, fly and bib of the rest piece on the hips; the
           jeans' turn-up and its shadow sit where the leg meets the boot, whichever way the shin points.
A pose the rule can't dress well is typed by hand in SLEEVE (see there).

    python3 -I him_clothes_m.py check                  letters, lint, modesty, one arm each, his feet; the layers laid over the plain look
    python3 -I him_clothes_m.py view <out.png> <item,...> <clip:frames,...> [facings] [scale]     e.g. shirt walk:1,3,5;run:1,3;hoe:2,5 SENW 3
    python3 -I him_clothes_m.py write <outdir> [items] his sheets for the game: <sheet>_m, <sheet>_<tool>_m (.png, .json)
"""
import functools, json, math, os, re, sys, zlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import him as H
import him_f as HM
import him_a as HA
import him_t as HT
import limb
try:
    import him_s as HS          # sitting, the fright, the hands at his head, the push
except ImportError:
    HS = None
import him_clothes_f as HC
import tallboot as TB

ITEMS = ('shirt', 'worktrousers', 'overalls', 'jacket', 'sneakers', 'wellies', 'ridingboots', 'longtee', 'sweater', 'turtleneck', 'hoodie', 'barncoat', 'cardigan', 'openshirt', 'vest', 'longcoat', 'raincoat', 'peacoat',
         'puffer', 'trench', 'apron', 'polo', 'raglan', 'western', 'uniform')
SHORT = ('polo',)                 # his tee's own sleeves in another cloth
SLOT = {i: HC.SLOT[i][0] for i in ITEMS}
UPPER, LOWER = set('QRTU'), set('GHMN')
SKIN = set('1234')

# every item's letters get a sign of their own, so that a frame holds all the clothes at once: COD[item][letter] -> sign
COD, BACK = {}, {}
for _n, _i in enumerate(ITEMS):
    COD[_i] = {c: chr(0xE000 + 64 * _n + j) for j, c in enumerate(sorted(HC.PAL[_i]))}
    for _c, _s in COD[_i].items():
        BACK[_s] = (_i, _c)
        HM.PAL[_s] = HC.PAL[_i][_c]
        H.LETTER_LAYER[_s] = SLOT[_i]
LAYERS = ('base', 'shoes', 'bottom', 'top', 'outer', 'hair')


def at(g):
    """a typed piece (x, y, rows) with its rows as a list"""
    return g[0], g[1], C.part(g[2])


def code(rows, item):
    return [''.join(COD[item].get(c, c) for c in r) for r in rows]


# ==================================================================================================================
# SLEEVES
UPSTEP, DOWNSTEP = {'Q': 'R', 'R': 'T', 'T': 'U', 'U': 'U', 'r': 's', 's': 't', 't': 'u', 'u': 'u'}, {'U': 'T', 'T': 'R', 'R': 'Q', 'Q': 'Q', 'u': 't', 't': 's', 's': 'r', 'r': 'r',
                    'q': 'n', 'n': 'm', 'm': 'l', 'l': 'l'}
# typed: (item, facing, pose of him_t.ARM_T) -> rows in the item's letters and his skin's, on the arm's own place (the jacket's a pixel further out
# all round). An arm raised beside his head bends at the shoulder, so its hem line runs up the forearm and the rule finds no elbow.
SLEEVE = {
    ('shirt', 'N', 'axhigh'): """
........oooo..
.......o3332o.
.......o3332o.
.......o3332o.
.......o332oo.
.......o332o..
.......o332o..
......o3332o..
......o33322o.
......o33322o.
......o33322o.
......o33322o.
.....ooo3322o.
....oRUTo332o.
...oTQUTo332o.
.ooTRQUTo32oo.
oTTRRQUTo2oo..
oTTRRQTRooo...
oTTRRRQo......
oTRRRQoo......
oTRRQoo.......
oTRRQo........
oooooo........
""",
    ('shirt', 'S', 'axhigh'): """
..oooo........
.o4332o.......
.o4322o.......
.o3321o.......
.oo332o.......
..o432o.......
..o432o.......
.o4332o.......
.o44332o......
.o44332o......
.o43332o......
.o43332o......
.o4333ooo.....
.o433oUURo....
.o433oUTRUo...
.oo33oUTRUToo.
..oo3oUTRTTTTo
...oooUTRTTTTo
......oUTTTTTo
......ooTTTTRo
.......ooTTRRo
........oTRRRo
........oooooo
""",
    ('jacket', 'N', 'axhigh'): """
................
.........oooo...
........o3332o..
........o3332o..
........oooooo..
.......oqnnnmo..
.......onnmmlo..
.......ottssro..
.......ottssro..
.......ottsssro.
.......ottsssro.
.......ottsssro.
.......ottsssro.
......oottsssro.
.....otttssssro.
....otttsssssro.
..oottttssssrro.
.otttttsssssrro.
.otttttssssrrro.
.otttttsssrroo..
.otttttssrroo...
.ottttssroo.....
.otttssroo......
.ottssro........
.oooooo.........
""",
    ('jacket', 'S', 'axhigh'): """
................
...oooo.........
..o4332o........
..o4322o........
..oooooo........
..oqnnnmo.......
..onnmmlo.......
..ouuttso.......
..ouuttso.......
.ouuuttso.......
.ouuuttso.......
.ouuuttso.......
.ouuuttso.......
.ouuutttoo......
.ouuuttttto.....
.ouuutttttto....
.ouuuuttttttoo..
..ouuutttttttso.
...oouuttttttso.
.....oouuttttso.
.......outtttso.
........ottttso.
.........otttso.
.........oooooo.
................
""",
    ('jacket', 'N', 'axcarry'): """
..............
........oooo..
..oooo.o3332o.
.ottsroo3332o.
.ottsroooooo..
.ottssoqnnnmo.
.ottssonnmmlo.
.otttsottssro.
.otttttssssro.
.ottttsssrro..
..otssssroo...
...ooooooo....
""",
}
SLEEVE.update({('jacket', f, n): g for (f, n), g in HT.farm_m.SLEEVES.items()})       # (the hoe's and the can's arms: from their joints, limb.py)


# HIS RUN's arms stand at every slant: how far along the arm each cell lies is told by the joints (him_r.JOINTS), not read from the hem line
RUN = {(f, tuple(C.part(g[2]))): (g[0], g[1], H.HR.JOINTS[f][w][k], H.HR.SLEEVE_END[f]) for f, A in H.HR.ARMS.items() for w, gs in A.items() for k, g in enumerate(gs)}


def reach(rows, f):
    """an arm of the run: {cell of cloth, hem or skin: rows along the arm from the tee's hem line, which is 0}, and whether his hand is seen; else None"""
    if (f, tuple(rows)) not in RUN:
        return None
    x0, y0, pts, end = RUN[(f, tuple(rows))]
    d = {(y, x): math.floor(limb.near((x0 + x, y0 + y), pts)[1] - end) for y, r in enumerate(rows) for x, c in enumerate(r) if c != '.'}
    n = lambda y, x: sum((y + a, x + b) in d for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    return {q: 0 if rows[q[0]][q[1]] == 'o' else min(v, -1) if rows[q[0]][q[1]] in UPPER else max(v, 1) for q, v in d.items()
            if rows[q[0]][q[1]] in UPPER | SKIN or v == 0 and rows[q[0]][q[1]] == 'o' and n(*q) == 4}, len(pts) > 2


def hems(g):
    """the hem lines of an arm grid: [(way the arm goes on (dy, dx), {cell: its cloth neighbour})], one per arm in the grid"""
    h, w = len(g), len(g[0])
    cell = lambda y, x: g[y][x] if 0 <= y < h and 0 <= x < w else '.'
    found = {}
    for y in range(h):
        for x in range(w):
            if g[y][x] == 'o':
                for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    if cell(y - d[0], x - d[1]) in UPPER and cell(y + d[0], x + d[1]) in SKIN:
                        found.setdefault(d, {})[(y, x)] = (y - d[0], x - d[1])
    out = []
    for d, cells in found.items():
        left = set(cells)
        while left:
            grp, todo = set(), [left.pop()]
            while todo:
                y, x = todo.pop()
                grp.add((y, x))
                for q in [q for q in left if abs(q[0] - y) + abs(q[1] - x) == 1]:
                    left.discard(q)
                    todo.append(q)
            out.append((d, {q: cells[q] for q in grp}))
    return [h for h in out if len(h[1]) > 1]      # (a single pixel is a hand held before a sleeve, no elbow: see `short`)


def short(rows):
    """an arm that comes toward us or goes from us, no elbow to be seen: {cloth cell: -1, -2, .. from the hand back}"""
    skin = [(y, x) for y, r in enumerate(rows) for x, c in enumerate(r) if c in SKIN]
    d = {(y, x): min(abs(y - a) + abs(x - b) for a, b in skin) for y, r in enumerate(rows) for x, c in enumerate(r) if c in UPPER} if skin else {}
    return {q: min(d.values()) - v - 1 for q, v in d.items()}


def along(g, d, cells, sign, n, kind):
    """the rows of cells beyond a hem line (sign 1: on along the arm, -1: back up the sleeve), n steps, each no more than a pixel wider"""
    out, prev = [], sorted(cells)
    k = 1 if d[0] else 0                          # the coordinate across the arm
    for s in range(1, n + 1):
        a, b = min(q[k] for q in prev) - 1, max(q[k] for q in prev) + 1
        base = prev[0][1 - k] + sign * (d[0] or d[1])
        row = [(base, c) if k else (c, base) for c in range(a, b + 1)]
        row = [q for q in row if 0 <= q[0] < len(g) and 0 <= q[1] < len(g[0]) and g[q[0]][q[1]] in kind]
        if not row:
            break
        out.append(row)
        prev = row
    return out


def meets(rows):
    """an arm from its joints (limb.py) has no hem line: the cells of cloth that meet the skin, with a line between them or none"""
    cell = lambda y, x: rows[y][x] if 0 <= y < len(rows) and 0 <= x < len(rows[0]) else '.'
    return {(y, x) for y, r in enumerate(rows) for x, c in enumerate(r) if c in UPPER and any(
        cell(y + a, x + b) in SKIN or cell(y + a, x + b) == 'o' and cell(y + 2 * a, x + 2 * b) in SKIN for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))}


def shirt_sleeve(rows, side, f=''):
    """an arm in the shirt: the roll at the elbow (a lit fold, no dark bar over it), the forearm bare. side on the tee's sleeve is a row longer than facing S and N"""
    g = [list(r) for r in rows]
    G = COD['shirt']
    new, run = {}, reach(rows, f)
    if run:                                           # (the lit fold, its second row where the hem line lay, then the line)
        cloth = [(q, rows[q[0]][q[1]]) for q in run[0] if rows[q[0]][q[1]] in UPPER]
        for (y, x), v in run[0].items():
            if v == 1:
                new[(y, x)] = 'o'
            elif v in (-1, 0):
                c = min(cloth, key=lambda t: abs(t[0][0] - y) + abs(t[0][1] - x))[1]
                new[(y, x)] = G[UPSTEP[c] if v else c]
    for d, cells in [] if run else hems(rows):
        up = along(rows, d, cells, -1, 3, UPPER)
        dn = along(rows, d, cells, 1, 6, SKIN)
        long = 1 if side or len(dn) < 5 else 2
        ring = up[:1] + [sorted(cells)] if long == 1 else [sorted(cells)] + dn[:1]
        tone = {}
        k = 1 if d[0] else 0
        src = {q[k]: rows[q[0]][q[1]] for q in (up[0] if up else cells.values())}
        near = lambda c: src[min(src, key=lambda q: abs(q - c))]
        for n, row in enumerate(ring):
            for q in row:
                c = near(q[k])
                new[q] = G[UPSTEP[c] if n == 0 else c]
        for q in (dn[long - 1] if len(dn) >= long else []):
            new[q] = 'o'
    if not run and not hems(rows):
        new.update({(y, x): G[UPSTEP[rows[y][x]]] for y, x in meets(rows)})
    for y, r in enumerate(g):
        for x, c in enumerate(r):
            g[y][x] = new.get((y, x), G.get(c, c) if c in UPPER else c)
    return [''.join(r) for r in g]


def short_sleeve(rows, item, f=''):
    """his tee's sleeve in the item's cloth, a rib at its hem"""
    run = reach(rows, f)
    rib = {q for q, v in run[0].items() if v == -1} if run else {q for d, cells in hems(rows) for r in along(rows, d, cells, -1, 1, UPPER) for q in r} or meets(rows)
    return code([''.join(DOWNSTEP[c] if (y, x) in rib else c for x, c in enumerate(r)) for y, r in enumerate(rows)], item)


# the sleeves that go to the wrist: wide (a pixel wider on the outside), the cloth's letters from lit to dark on a lit, a turned and a far arm, the cuff
_T = {'lit': 'UUTTRQ', 'mid': 'TTRRQQ', 'far': 'RRQQQQ'}
_C = {'lit': 'uuttss', 'mid': 'ttssrr', 'far': 'ssrrrr'}
_L = {'lit': 'uuutts', 'mid': 'uuttss', 'far': 'tssrrr'}          # (a dark coat: its sleeve in more light than its body)
_N = {'lit': 'qqnnmm', 'mid': 'nnmmll', 'far': 'mmllll'}
COVER = {'jacket': dict(wide=1, tone=_C, cuff='pale'), 'barncoat': dict(wide=1, tone=_C, cuff='pale'),
         'cardigan': dict(wide=1, tone=_C, cuff='rib'), 'openshirt': dict(wide=1, tone=_C, cuff='hem'), 'longcoat': dict(wide=1, tone=_L, cuff='hem'),
         'raincoat': dict(wide=1, tone=_C, cuff='hem'), 'peacoat': dict(wide=1, tone=_C, cuff='hem'), 'trench': dict(wide=1, tone=_C, cuff='pale'),
         'puffer': dict(wide=1, tone=_C, cuff='rib', quilt=4),
         'raglan': dict(wide=0, tone=_N, cuff='dark'), 'western': dict(wide=0, tone=_T, cuff='pale'), 'uniform': dict(wide=0, tone=_T, cuff='hem'),
         'longtee': dict(wide=0, tone=_T, cuff='hem'), 'turtleneck': dict(wide=0, tone=_T, cuff='fine'),
         'sweater': dict(wide=0, tone=_T, cuff='rib'), 'hoodie': dict(wide=1, tone=_T, cuff='rib')}


def long_sleeve(rows, f, far=False, out=None, hair=(), item='jacket'):
    """an arm in a long sleeve: cloth to the wrist (COVER: how wide, which tones), two rows of cuff, the hand bare -> (rows, how far the grid grew left).
    hair: the cells of the arm's grid his hair shows in; the sleeve doesn't widen there, the game lays his hair over every coat"""
    G, K = COD[item], COVER[item]
    run = reach(rows, f)
    hs = [] if run else hems(rows)
    rows = ['.' + r + '.' for r in rows]
    hs = [(d, {(y, x + 1): (a, b + 1) for (y, x), (a, b) in cells.items()}) for d, cells in hs]
    h, w = len(rows), len(rows[0])
    cloth = {(y, x) for y in range(h) for x in range(w) if rows[y][x] in UPPER}
    dist = short(rows)
    if hs:
        dist = {q: 0 for _, cells in hs for q in cells}
        for kind, step in ((SKIN, 1), (UPPER, -1)):
            todo = [q for _, cells in hs for q in cells]
            while todo:
                nxt = []
                for y, x in todo:
                    for a, b in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                        if 0 <= a < h and 0 <= b < w and (a, b) not in dist and rows[a][b] in kind:
                            dist[(a, b)] = dist[(y, x)] + step
                            nxt.append((a, b))
                todo = nxt
        for d, cells in hs:                       # (an arm raised straight up: its rows count, the cuff lies level)
            if d == (-1, 0) and len(hs) == 1:
                y0 = min(y for y, _ in cells)
                dist = {q: y0 - q[0] if v > 0 else v for q, v in dist.items()}
    if run:
        dist = {(y, x + 1): v for (y, x), v in run[0].items()}
    D = max(dist.values(), default=0)
    wrist = max(D - (3 if D >= 7 else 2), 0)      # the row where the cuff's outline runs; beyond it the hand
    if run and not run[1]:                        # (his forearm is out of sight: cloth to the elbow, no cuff)
        wrist = 99
    F = {q: dist.get(q, -9) for q in cloth | {q for q, v in dist.items() if v < wrist}}
    if not F:
        return rows, 1
    # the outside
    mid = sum(x for _, x in F) / len(F)
    many = len(hs) > 1
    grown = dict(F)
    for (y, x), v in F.items():
        s = 0 if far or not K['wide'] else (-1 if (x < w / 2 if many else out == 'left') else 1)
        q = (y, x + s)
        if hair and s and ({(y - e, x + s * n - 1) for n in (1, 2) for e in (-1, 0, 1)} & hair):
            continue
        if s and 0 <= q[1] < w and q not in F and rows[y][q[1]] in 'o.' and not (0 < q[1] + s < w and rows[y][q[1] + s] in SKIN):
            grown[q] = v
    g = [list(r) for r in rows]
    ed = {q for q, v in dist.items() if v == wrist}
    first = ''.join(rows[y][x] for y, x in sorted(cloth))[:3]
    tone = K['tone']['far' if far else 'lit' if 'U' in first else 'mid']
    for (y, x), v in grown.items():
        a = x
        while (y, a - 1) in grown:
            a -= 1
        b = x
        while (y, b + 1) in grown:
            b += 1
        n, i = b - a + 1, x - a
        if n >= 6:
            c = 0 if (y - 1, x) not in grown or not i else 5 if (y + 1, x) not in grown or i == n - 1 else 2
        else:
            c = {1: (2,), 2: (1, 4), 3: (0, 2, 4), 4: (0, 1, 3, 4), 5: (0, 1, 2, 3, 4)}[n][i]
        if v >= wrist - 2:
            last = v == wrist - 1
            if K['cuff'] == 'pale':
                g[y][x] = G['nnmmll'[min(5, c + last + (2 if far else 0))]]
            elif K['cuff'] == 'dark':                 # the sleeve's own cloth, a step darker
                g[y][x] = G[DOWNSTEP[tone[c]]]
            elif K['cuff'] == 'fine':                 # a fine rib
                g[y][x] = G[tone[c] if (x + y * (n >= 6)) % 2 else DOWNSTEP[tone[c]]]
            elif K['cuff'] == 'hem':                  # a dark seam, then the hem in the light
                g[y][x] = G[tone[c] if last else DOWNSTEP[tone[c]]]
            else:                                     # ribs
                g[y][x] = G[tone[c] if (x + y * (n >= 6)) % 2 else DOWNSTEP[DOWNSTEP[tone[c]]]]
        else:
            q = (wrist - 3 - v) % K['quilt'] if 'quilt' in K else 1      # (quilted: a seam round the arm)
            g[y][x] = G[DOWNSTEP[tone[c]] if q == 0 else tone[c]]
    for y, x in ed:
        g[y][x] = 'o'
    pad = [['.'] * w] + g + [['.'] * w]
    for y in range(len(pad)):
        for x in range(w):
            if pad[y][x] in BACK:
                for a, b in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= b < w and pad[a][b] == '.':
                        pad[a][b] = 'o'
    return [''.join(r) for r in pad], 1


# ==================================================================================================================
# LEGS
HIPS = {'worktrousers': 5, 'overalls': 6}
OVERLEG = {'N': 'u', 'M': 't', 'H': 's', 'G': 'r'}


def broad(rows):
    """side on in a long step his legs part and each is drawn slim: the cloth fills them out by a pixel on the inside, from under the hips to the shin"""
    g = [list(r) for r in rows]
    boot = min((y for y, r in enumerate(rows) if set(r) & set('WXYZ')), default=len(rows))
    for y, r in enumerate(rows[:boot - 1]):
        m = re.search(r'([GHMN])o(\.{4,})o([GHMN])', r)
        if m:
            a, b = m.start() + 1, m.end() - 2           # the inner outlines of the two legs
            g[y][a], g[y][a + 1], g[y][b], g[y][b - 1] = 'G' if r[a - 1] in 'GH' else 'H', 'o', 'H' if r[b + 1] in 'NM' else 'G', 'o'
    for y in range(1, len(g) - 1):                      # (no row stands out alone by that pixel)
        for x, c in enumerate(g[y]):
            if c == 'o' and rows[y][x] == '.' and g[y - 1][x] == '.' == g[y + 1][x]:
                i = x - 1 if rows[y][x - 1] == 'o' else x + 1
                g[y][x], g[y][i] = '.', 'o'
    h, w = len(g), len(g[0])
    for y in range(h):                                  # (closed again where a row above or below isn't filled out)
        for x in range(w):
            if g[y][x] in LOWER and rows[y][x] == 'o':
                for a in (y - 1, y + 1):
                    if 0 <= a < h and g[a][x] == '.':
                        g[a][x] = 'o'
    return [''.join(r) for r in g]


def legs(rows, f, item):
    """his trouser legs in the item's cloth: the rest piece's hips, the turn-up where the leg meets the boot"""
    if f in 'EW':
        rows = broad(rows)
    G = COD[item]
    g = [[(G[c] if item == 'worktrousers' else G[OVERLEG[c]]) if c in LOWER else c for c in r] for r in rows]
    x0, y0, rest = at(HC.ITEMS[item][f])
    rest = rest[46 - y0:]
    j0 = next(j for j, r in enumerate(rows) if set(r) & LOWER)
    dx = rows[j0].index('o') - rest[0].index('o') if set(rest[0]) - {'.'} else 0
    for j in range(HIPS[item]):
        for i, c in enumerate(rest[j]):
            y, x = j0 + j, i + dx
            if c not in '.o' and y < len(rows) and 0 <= x < len(rows[0]) and rows[y][x] in LOWER and (f in 'SN' or j < 3) and (item == 'overalls' or f == 'N' or j < 4):
                g[y][x] = G[c]
    dist, todo = {}, [(y, x) for y, r in enumerate(rows) for x, c in enumerate(r) if c in 'WXYZ']
    for q in todo:
        dist[q] = 0
    while todo:
        nxt = []
        for y, x in todo:
            for a, b in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= a < len(rows) and 0 <= b < len(rows[0]) and (a, b) not in dist and rows[a][b] in LOWER:
                    dist[(a, b)] = dist[(y, x)] + 1
                    nxt.append((a, b))
        todo = nxt
    for (y, x), v in dist.items():
        if item == 'worktrousers' and 0 < v < 4:
            c = rows[y][x]
            g[y][x] = G['G' if v == 1 else {'N': 'N', 'M': 'N', 'H': 'M', 'G': 'H'}[c]]
        elif item == 'overalls' and 0 < v < 3:      # (one row turned up, its shadow on the boot)
            g[y][x] = G['r' if v == 1 else {'N': 'u', 'M': 'u', 'H': 't', 'G': 's'}[rows[y][x]]]
    return [''.join(r) for r in g]


# ==================================================================================================================
# SHOES
def shoe(rows, f, item):
    """his boots in another make: the sole along the side of the foot that looks away from the shin (down when he stands on it, back when it swings up
    behind him), the upper's light and shade kept; then the laces, the glint or the strap"""
    G, h, w = COD[item], len(rows), len(rows[0])
    cell = lambda y, x: rows[y][x] if 0 <= y < h and 0 <= x < w else '.'
    leg = lambda c: c in LOWER or BACK.get(c, ('', ''))[0] in ('worktrousers', 'overalls')
    g = [list(r) for r in rows]
    left = {(y, x) for y in range(h) for x in range(w) if rows[y][x] in 'WXYZ'}
    around = lambda y, x: ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1))
    while left:
        foot, todo = set(), [left.pop()]
        while todo:
            q = todo.pop()
            foot.add(q)
            for n in around(*q):
                if n in left:
                    left.discard(n)
                    todo.append(n)
        top = [q for q in foot if any(leg(cell(*n)) for n in around(*q))]
        hem = {n for q in top for n in around(*q) if leg(cell(*n))}
        d = (1, 0)
        if hem:
            dy = sum(y for y, _ in top) / len(top) - sum(y for y, _ in hem) / len(hem)
            dx = sum(x for _, x in top) / len(top) - sum(x for _, x in hem) / len(hem)
            if abs(dx) > abs(dy):
                d = (0, 1 if dx > 0 else -1)
        sole = {(y, x) for y, x in foot if cell(y + d[0], x + d[1]) in 'o.'}
        near = any(rows[y][x] in 'YZ' for y, x in foot)
        y0 = min(y for y, _ in foot)
        at_row = lambda n: sorted(x for y, x in foot if y == y0 + n and (y, x) not in sole)
        for y, x in foot:
            c = rows[y][x]
            if (y, x) in sole:
                c = {'sneakers': {'Z': 'q', 'Y': 'q', 'X': 'n', 'W': 'm'}, 'wellies': {'Z': 'l', 'Y': 'l', 'X': 'l', 'W': 'W'},
                     'ridingboots': {'Z': 'X', 'Y': 'X', 'X': 'W', 'W': 'W'}}[item][c]
            g[y][x] = G[c]
        if d != (1, 0):
            continue
        r0, r1, r2 = at_row(0), at_row(1), at_row(2)
        if item == 'sneakers' and f == 'S' and max(y for y, _ in foot) - y0 < 3:      # (lifted, its toe toward us: red over it, the sole a dim line)
            for y, x in foot:
                g[y][x] = G[{'Z': 'n', 'Y': 'n', 'X': 'm', 'W': 'l'}[rows[y][x]] if (y, x) in sole else {'Z': 'Y'}.get(rows[y][x], rows[y][x])]
            continue
        fwd = 1 if f == 'E' else -1
        if item == 'sneakers' and near:
            if f == 'S':
                for n, r in ((0, r0), (2, r2)):
                    if len(r) > 2:
                        g[y0 + n][r[len(r) // 2]] = G['q']
            elif f == 'N' and len(r0) > 2:
                g[y0][r0[len(r0) // 2]] = G['n']
            elif f in 'EW':
                if len(r0) > 2:
                    g[y0][(r0[::-1] if fwd > 0 else r0)[1]] = G['q']
                if len(r1) > 2:
                    g[y0 + 1][(r1[::-1] if fwd > 0 else r1)[0]] = G['q']
        elif item == 'wellies' and near:
            r = r2 if len(r2) > 2 else r1
            if len(r) > 2:
                g[y0 + (2 if r is r2 else 1)][r[1] if f in 'SN' else (r[::-1] if fwd > 0 else r)[2 if len(r) > 3 else 1]] = G['q']
        elif item == 'ridingboots':
            for i, x in enumerate(r1):
                g[y0 + 1][x] = G['n' if i * 3 < len(r1) and near else 'm' if i * 3 < 2 * len(r1) and near else 'l']
            for n in (0, 1):                          # drawn in at the ankle, on its shadow side
                r = at_row(n)
                if f in 'SN' and len(r) > 4 and cell(y0 + n, r[-1] + 2) in '.' and cell(y0 + n, r[-1] + 1) == 'o':      # (not where his other leg stands right beyond)
                    g[y0 + n][r[-1]] = 'o'
            b = sorted(x for y, x in foot if y == max(y for y, _ in foot))
            if f in 'EW' and len(b) > 3:              # the heel stands off from the sole
                g[max(y for y, _ in foot)][(b if fwd > 0 else b[::-1])[1 if len(b) < 5 else 2]] = 'o'
    return [''.join(r) for r in g]


TALL = ('wellies', 'ridingboots')      # worn over the trousers, the leg tucked in (tallboot.py)


def shaft(seq, f, item):
    """the shaft of a tall boot over the trouser leg of this frame -> a part of the whole frame"""
    ch = H.compose([p for p in seq if p[0] in LEGPARTS])[0]
    legs_, boot, near, edge = set(), set(), set(), set()
    for (y, x), c in np.ndenumerate(ch):
        i, b = BACK.get(c, ('', ''))
        if c in LOWER or i in ('worktrousers', 'overalls'):
            legs_.add((y, x))
        elif i == item:
            boot.add((y, x))
            if b in 'YZ':
                near.add((y, x))
        elif c == 'o':
            edge.add((y, x))
    g = [['.'] * ch.shape[1] for _ in range(ch.shape[0])]
    for (y, x), c in TB.shaft(legs_, boot, near, edge, legs_ | boot | edge, item == 'wellies', 'nml' if item == 'ridingboots' else None, f in 'SN', 1).items():
        g[y][x] = COD[item].get(c, c)
    for y, r in enumerate(g):                         # (its mouth goes right across the leg: no crumb of the trousers at the shin)
        for x in range(48):
            for d in (1, -1):
                if r[x] == 'o' and (y, x) in legs_:
                    i = x + d
                    while (y, i) in legs_ and r[i] == '.' and ((y + 1, i) not in legs_ or g[y + 1][i] != '.'):
                        r[i] = 'o'
                        i += d
    return ('shaft', [''.join(r) for r in g], 0, 0)


# ==================================================================================================================
# A FRAME
LEGPARTS = ('legs', 'boots', 'trousers', 'worktrousers', 'overalls')
H.PART_LAYER['shaft'] = 'shoes'


def body_piece(item, f, bands, dy, out_=()):
    """the item's body in the frame's bands: [(first row on his tee, last, sideways, down)]; out_: rows that are taken in"""
    x0, y0, rows = at(HC.ITEMS[item][f])
    rows = [r for j, r in enumerate(rows) if j not in out_]
    if item == 'overalls':
        rows = rows[:46 - y0 + 2]                 # the bib and the hips' first two rows; the legs below are `legs`
    out = []
    for n, (a, b, dx, w) in enumerate(bands):
        r0 = 0 if n == 0 else 37 + a - y0
        r1 = len(rows) if n == len(bands) - 1 else 37 + b - y0
        if r1 > r0:
            out.append((item, code(rows[r0:r1], item), x0 + dx, y0 + r0 + dy + w))
    return out


def skirt(parts, seq, f, dy):
    """what hangs below the belt: side on it widens a pixel a row with the thigh under it, so that no thigh cuts through the cloth"""
    item, rows, x0, y0 = parts[-1]
    low = 62
    if f in 'EW' and dy > 5 and y0 + len(rows) - dy < 54:      # he squats, seen from the side: a hip-length coat ends over the knee; shins and boots show
        low = 58
    deep = y0 + len(rows) - low                      # he squats: a long hem lies on the ground, it doesn't go through it
    if deep > 0:
        rows = rows[:-3 - deep] + rows[-3:]
        parts = parts[:-1] + [(item, rows, x0, y0)]
    belt = 47 + dy                                   # the first row below his belt
    if y0 + len(rows) <= belt + 2 or f in 'SN':
        return parts
    ext = {}
    for n, r, x, y in seq:
        if n in ('legs', 'trousers'):
            for j, q in enumerate(r):
                xs = [i for i, c in enumerate(q) if c in LOWER]
                if xs:
                    a, b = ext.get(y + j, (99, -9))
                    ext[y + j] = (min(a, x + xs[0]), max(b, x + xs[-1]))
    out, L, R = [], None, None
    pad = 8
    for j, q in enumerate(rows):
        y, n = y0 + j, len(q)
        xs = [i for i, c in enumerate(q) if c != '.']
        if not xs:
            out.append('.' * (n + 2 * pad))
            continue
        a, b = xs[0], xs[-1]
        if item == 'apron':                          # (its front only; what hangs behind him stays)
            z = max(re.finditer(r'[^.]+', q), key=lambda z: len(z.group()))
            a, b = z.start(), z.end() - 1
        if y < belt or j == len(rows) - 1:
            na, nb = (a, b) if L is None or y < belt else (L + 1, R - 1)
        else:
            t = ext.get(y, (99, -9))
            na, nb = max(min(a, t[0] - 1 - x0), L - 1), min(max(b, t[1] + 1 - x0), R + 1)
            na, nb = min(na, a), max(nb, b)
            if item == 'apron':
                na, nb = (a, nb) if f == 'E' else (na, b)
            if item == 'openshirt':                  # (open: it widens behind him, his front thigh shows before it as his chest does)
                na, nb = (na, b) if f == 'E' else (a, nb)
        L, R = (na, nb) if j < len(rows) - 1 else (L, R)
        if j == len(rows) - 1:
            r = 'o' * (nb - na + 1)
        elif not (na < a or nb > b):
            r = q[a:b + 1]
        else:
            m = q[a + 1:b]
            k = len(m) // 2                          # (it widens in the middle: its edges, buttons and light stay where they are)
            r = q[a] + m[:k] + max(sorted(set(m)), key=m.count) * (a - na + nb - b) + m[k:] + q[b]
        r = '.' * (pad + na) + r + '.' * (n - 1 - nb + pad)
        out.append(''.join(q[i - pad] if c == '.' and 0 <= i - pad < n and not a <= i - pad <= b else c for i, c in enumerate(r)))
    return parts[:-1] + [(item, out, x0 - pad, y0)]


# a long coat while he squats toward us: it falls over his thighs, a knee pushing up on either side, its front sagging between them (from col 14)
LAP = """
...tuuutt..ttuutss...
..tuuuuts..stuuutssr.
.ttuuutts..sttuuttssr
.tttttssr..rsttttsssr
"""


TAKEN = {'uniform': range(5, 9)}                  # a top with a belt, on his haunches toward us: the rows over the belt are taken in
SKIRT = {'uniform': (14, 43, '''
...ommmmmmymmmmmmo...
..oUTTTTTTUQTTRRRQo..
..oUUUTTTTUQTTRRRQo..
..ooooooooooooooooo..
''')}                    # and what hangs under the belt lies over his thighs
STAYS = {'trench': (10, 12), 'peacoat': (7, 9)}      # the belt round his waist, a pair of buttons: they show while he crouches too


def lap(parts, dy):
    """the coat of `body_piece` laid over his lap: as it is down to his belt, then the thighs (LAP), further down its own rows, its own hem"""
    item = parts[-1][0]
    x0, y0, rows = at(HC.ITEMS[item]['S'])
    below = y0 + len(rows) - 48                      # how far it hangs below his belt when he stands
    if below < 3:
        return None
    end, top, G = min(52 + below, 60), 52, COD[item]      # the row its hem's line comes to; the first row of the lap
    n = top - dy - y0
    out = rows[:n]
    a, b = STAYS.get(item, (0, 0))                   # (the rows between his lapels and these are taken in)
    if n < b:
        out = rows[:n - (b - a)] + rows[a:b]
    mask = C.part(LAP)
    for j in range(end - top - 1):
        r = rows[min((n if len(rows) < 16 else 12) + j, len(rows) - 3)]      # (a belt stays round his waist)
        a, b = (2, 18) if j == 0 or item == 'apron' else (1, 19) if j == 1 else (0, 20)
        m = mask[min(j, len(mask) - 1)]
        out.append(''.join('.' if i < a or i > b else 'o' if i in (a, b) else m[i] if m[i] in 'rstu' else r[i] if r[i] not in '.o' else 's' for i in range(21)))
    h = rows[-2]
    out.append('o' + ''.join(h[min(max(i, 2), 18)] if 1 < i < 19 else h[2] if i < 2 else h[18] for i in range(1, 20)) + 'o')
    out.append('.' + 'o' * 19 + '.')
    return [(item, code(out, item), x0, y0 + dy)]


def standing(f, item):
    """his standing legs in the item's cloth -> (x, y, rows). Facing S and N the typed rest piece; side on `legs` on the trousers and boots he stands
    in (him_f.py), so the cloth goes with his stance: both feet planted, one before the other"""
    if f in 'SN':
        x, y, rows = at(HC.ITEMS[item][f])
        return x, 46, code(rows[46 - y:], item)
    parts = [at(HM.ITEMS[i][f]) for i in ('boots', 'trousers')]
    x0, y0 = min(p[0] for p in parts), min(p[1] for p in parts)
    w, h = max(p[0] + len(p[2][0]) for p in parts) - x0, max(p[1] + len(p[2]) for p in parts) - y0
    g = [['.'] * w for _ in range(h)]
    for x, y, rows in parts:
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                if c != '.':
                    g[y + j - y0][x + i - x0] = c
    return x0, y0, legs([''.join(r) for r in g], f, item)


def dress(seq, f, look):
    foot = next((i for i in look if SLOT.get(i) == 'shoes'), None)
    out = clothe(seq, f, [i for i in look if i != foot])
    if not foot:
        return out
    out = [(n, shoe(r, f, foot), x, y) if n in ('legs', 'boots') else (n, r, x, y) for n, r, x, y in out]
    if foot in TALL:
        last = max(n for n, p in enumerate(out) if p[0] in LEGPARTS)
        out.insert(last + 1, shaft([(n, broad(r) if n == 'legs' and f in 'EW' else r, x, y) for n, r, x, y in out], f, foot))
    return out


def clothe(seq, f, look):
    """the parts of a plain frame -> the same frame in `look` (item names; his own tee, trousers and boots where nothing else is named)"""
    top = next((i for i in look if SLOT.get(i) == 'top'), None)
    bottom = 'worktrousers' if 'worktrousers' in look else None
    outer = next((i for i in look if SLOT.get(i) == 'outer'), None)
    if not any(p[0] == 'darm' for p in seq):
        return rest(seq, f, look)
    T = HM.ITEMS['tee'][f]
    tees = [p for p in seq if p[0] == 'tee']
    end = len(C.part(T[2]))                           # his tee's bands: shoulders, waist, hem; bowed, the shoulders come down (or up) over the waist
    dy, bands = tees[-1][3] - T[1] - end + len(tees[-1][1]), []
    bow = tees[0][3] - T[1] - dy
    for n, p in reversed(list(enumerate(tees))):
        a = end - len(p[1]) if n else 0
        bands.insert(0, (a, a + len(p[1]), p[2] - T[0], 0 if n else bow))
        end = a
    order = [n for n, p in enumerate(seq) if p[0] == 'darm']
    last = max(n for n, p in enumerate(seq) if p[0] == 'tee')
    arms = {}
    for t in ARM_NAMES[f]:
        arms.setdefault(tuple(t[1]), t[0])
    out = []
    hair = {(int(a), int(b)) for a, b in zip(*np.nonzero(H.compose(seq)[1] == 'hair'))} if {top, outer} & set(COVER) else ()
    over = None                                       # (a long coat over his lap: after the legs)
    for n, p in enumerate(seq):
        name, rows, x, y = p
        if name == 'tee':
            if n == last:
                down = f == 'S' and any(p[0] == 'legs' for p in seq[n:])       # (on his haunches toward us: his thighs lie before him)
                out += body_piece(top, f, bands, dy, TAKEN.get(top, ()) if down else ()) if top else tees
                if top in SKIRT and down and not outer:
                    x2, y2, r2 = at(SKIRT[top])
                    over = [(top, code(r2, top), x2 + bands[-1][2], y2 + dy)]
                if outer:
                    coat = body_piece(outer, f, bands, dy)
                    over = lap(coat, dy) if f == 'S' and outer != 'overalls' and any(p[0] == 'legs' for p in seq[n:]) else None
                    out += [] if over else skirt(coat, seq, f, dy)
        elif name == 'legs':
            if bottom:
                rows = legs(rows, f, bottom)
            out.append((name, rows, x, y))
            if outer == 'overalls':
                out.append((name, legs(p[1], f, 'overalls'), x, y))
            if over:
                out += over
        elif name == 'trousers':          # (a pose on his standing legs)
            for i in (bottom, outer if outer == 'overalls' else None):
                if i:
                    x2, y2, r2 = standing(f, i)
                    out.append(('legs' if f in 'EW' else i, r2, x2, y2))
            if not bottom:
                out.insert(len(out) - (outer == 'overalls'), p)
        elif name == 'darm':
            nm = arms.get(tuple(rows))
            far = f in 'EW' and n == order[0] and len(order) > 1
            left = f == 'E' or f in 'SN' and x + len(rows[0]) / 2 < 23.5
            side = 'left' if left else 'right'
            cover = {(a - y, b - x) for a, b in hair}
            if not top:
                out += [] if outer in COVER else [p]      # (his tee's sleeve would lie over the jacket's)
            elif top in SHORT:
                out.append((name, short_sleeve(rows, top, f), x, y))
            elif top == 'shirt':
                key = ('shirt', f, nm)
                out.append((name, code(C.part(SLEEVE[key]), 'shirt') if key in SLEEVE else shirt_sleeve(rows, f in 'EW', f), x, y))
            else:
                out.append((name, covered(rows, f, nm, far, side, cover, top), x - 1, y - 1))
            if outer in COVER:
                out.append((name, covered(rows, f, nm, far, side, cover, outer), x - 1, y - 1))
        else:
            out.append(p)
    out = shoulder(out, f, bands[0][2], dy + bow) if top == 'raglan' and not outer else out
    return collar(collar(out, f, top, bands[0][2], dy + bow), f, outer, bands[0][2], dy + bow)


def collar(parts, f, top, dx, dy):
    """a roll neck, a coat's collar, a hood on his back go round his neck, which his head brings: painted after the head, under his hair"""
    if f not in HC.ITEM_NECK.get(top, {}):
        return parts
    x, y, rows = at(HC.ITEM_NECK[top][f])
    if f == 'S':                                      # (down on his haunches his head sinks between his shoulders: the roll stays below the chin)
        chin = max(q[3] + j for q in parts if q[0] in ('head', 'blink') for j, r in enumerate(q[1]) if len(r.replace('.', '')) > 9)
        dy = max(dy, chin + 1 - y)
    n = max(n for n, p in enumerate(parts) if p[0] in ('head', 'blink', 'neck')) + 1
    return parts[:n] + [('neck', code(rows, top), x + dx, y + dy)] + parts[n:]


def shoulder(parts, f, dx, dy):
    """the raglan's sleeve is one piece from the neckband to the wrist: where its dark cloth lies on both sides of the line between shoulder and arm, the
    line is a soft fold (dx, dy: his shoulders')"""
    G, own = COD['raglan'], {COD['raglan'][c] for c in 'lmnq'}
    mine = lambda r: any(BACK.get(c, ('',))[0] == 'raglan' for q in r for c in q)
    last = max(n for n, p in enumerate(parts) if p[0] != 'neck' and mine(p[1]))
    g, who = {}, {}
    for n, (_, r, x, y) in enumerate(parts):
        for j, q in enumerate(r):
            for i, c in enumerate(q):
                if c != '.':
                    g[(y + j, x + i)], who[(y + j, x + i)] = c, n
    xs = list(range(14, 21)) + list(range(28, 35)) if f in 'SN' else range(20, 31)
    new = {}
    for y in range(38 + dy, (44 if f in 'SN' else 42) + dy):
        for x in (q + dx for q in xs):
            if g.get((y, x)) == 'o' and who[(y, x)] <= last and any(g.get((y + a, x + b)) in own and g.get((y - a, x - b)) in own for a, b in ((0, 1), (1, 0), (1, 1), (1, -1))):
                new[(y, x)] = G['n' if f in 'EW' else 'm' if (g.get((y - 1, x)) in own and g.get((y + 1, x)) in own) else 'l']
    if not new:
        return parts
    y0, x0 = min(y for y, _ in new), min(x for _, x in new)
    r = [''.join(new.get((y, x), '.') for x in range(x0, max(x for _, x in new) + 1)) for y in range(y0, max(y for y, _ in new) + 1)]
    return parts[:last + 1] + [(parts[last][0], r, x0, y0)] + parts[last + 1:]


def covered(rows, f, name, far, side, hair, item):
    """an arm in a long sleeve, on a grid a pixel larger all round: typed (SLEEVE; one drawing serves every cloth, the jacket's letters turned into the
    item's) or by rule"""
    key = ('jacket', f, name)
    if key in SLEEVE:
        r = C.part(SLEEVE[key])
        if SLOT[item] == 'top':
            r = [''.join(({'u': 'q', 't': 'n', 's': 'm', 'r': 'l', 'q': 'n', 'n': 'm', 'm': 'l', 'l': 'l'} if item == 'raglan' else {'u': 'U', 't': 'T', 's': 'R', 'r': 'Q', 'q': 'T', 'n': 'Q', 'm': 'R', 'l': 'Q'}).get(c, c) for c in q) for q in r]
        else:                                        # (a coat with no cuff of another cloth)
            r = [''.join(c if c in COD[item] else {'q': 't', 'n': 's', 'm': 'r', 'l': 'r'}.get(c, c) for c in q) for q in r]
            if COVER[item]['tone'] is _L:            # (the dark coat's sleeve in more light, here as by rule)
                r = [''.join({'t': 'u', 's': 't'}.get(c, c) for c in q) for q in r]
        return code(r, item)
    r, g = long_sleeve(rows, f, far, side, hair, item)
    return r if g and len(r) == len(rows) + 2 else [''.join('.' for _ in r[0])] + r + [''.join('.' for _ in r[0])]


def resting(f, item):
    """his hanging arms at rest in a long sleeve: the bare arm and the tee's sleeve over it make one dressed arm, then as in motion"""
    out = []
    for n, (a, b) in enumerate(zip(HM.FRONT[f], HM.ITEM_FRONT['tee'][f])):
        (xa, ya, ra), (xb, yb, rb) = at(a), at(b)
        x0, y0 = min(xa, xb), min(ya, yb)
        w, h = max(xa + len(ra[0]), xb + len(rb[0])) - x0, max(ya + len(ra), yb + len(rb)) - y0
        g = [['.'] * w for _ in range(h)]
        for x, y, r in ((xa, ya, ra), (xb, yb, rb)):
            for j, q in enumerate(r):
                for i, c in enumerate(q):
                    if c != '.':
                        g[y + j - y0][x + i - x0] = c
        side = 'left' if f == 'E' or f in 'SN' and x0 + w / 2 < 23.5 else 'right'
        out.append((item, covered([''.join(q) for q in g], f, None, False, side, (), item), x0 - 1, y0 - 1))
    return out


def rest(seq, f, look):
    """a standing frame (idle, blink): the typed rest pieces under the frame's own head"""
    import him_clothes as HK
    its = list(look) + [i for i, s in HK.OWN.items() if s not in [HK.slot(q) for q in look]]
    head = [p for p in seq if p[0] in ('head', 'blink', 'brows', 'hair')]
    out = []
    for n, r, x, y in HK.seq(f, its, None):
        if n in ('worktrousers', 'overalls') and f in 'EW':      # (the bib is the typed piece, the legs stand as he does)
            x2, y2, r2 = standing(f, n)
            if n == 'worktrousers':
                out.append(('legs', r2, x2, y2))
                continue
            out += [('legs', r2, x2, y2), (n, code(r[:46 - y + 2], n), x, y)]
        elif n not in ('head', 'brows'):
            out.append((n, code(r, n) if n in COD else r, x, y))
    top = next((i for i in look if SLOT.get(i) == 'top'), None)
    if top in COVER:
        n = max(n for n, p in enumerate(out) if p[0] == 'arm') + 1
        out = out[:n] + resting(f, top) + out[n:]
    outer = next((i for i in look if SLOT.get(i) == 'outer'), None)
    if outer in COVER and outer not in HC.ITEM_FRONT:
        out += resting(f, outer)
    out = shoulder(out, f, 0, 0) if top == 'raglan' and not outer else out
    return collar(collar(out + head, f, top, 0, 0), f, outer, 0, 0)


ARM_NAMES = {f: [(n, C.part(v[2])) for n, v in list(HT.ARM_T[f].items()) + [q for q in HT.FAR_T[f].items() if q[0].startswith('farm_')]] for f in 'SENW'}
QUIET = tuple(HS.POSE) if HS else ()
SWINGS = tuple(c for t in H.IN_SHEETS for c in H.swings_of(t))        # every tool's swings (the axe and the pick: one for each height)
CLIPS = ('idle', 'walk', 'run', 'act') + QUIET + SWINGS


def plain(clip, f, k):
    """the frame as him.py makes it: idle 0-3, walk and run 1-8, a tool 0-7, the act 0-5"""
    if clip == 'idle':
        return H.idle(f, k)
    if clip in ('walk', 'run'):
        return getattr(H, clip)(f, k - 1)
    if clip in QUIET:
        return HS.pose_frame(clip, f, k)
    return HA.act_frame(f, k) if clip == 'act' else HT.tool_frame(clip, f, k)


NUM = {'idle': range(4), 'walk': range(1, 9), 'run': range(1, 9), 'act': range(6)}


def frames(clip, f='S'):
    if clip in QUIET:
        return range(len(HS.POSE[clip].get(f, ())))
    return NUM.get(clip, range(8))


def worn(look):
    """the items in the order the game lays them: by depth, but a tall boot right over the trousers, and over the overalls' legs (src/sh1.js)"""
    z = lambda i: LAYERS.index(SLOT[i]) if i not in TALL else LAYERS.index('outer' if 'overalls' in look else 'bottom') + .5
    return sorted(look, key=z)


CRUMBS = os.path.join(HERE, 'him_clothes_crumbs.json')
_crumbs = {}


@functools.lru_cache(None)
def stamp(clip, f, k):
    """his plain look in this frame in one number, from the neck down: another cut or face changes nothing about his clothes"""
    return zlib.crc32(''.join(H.compose([p for p in plain(clip, f, k) if p[0] not in ('head', 'hair', 'brows', 'blink')])[0].flatten()).encode())


def crumbs(item, clip, f, k):
    """the cells where this item's own line closes over a crumb of what is worn under it: a patch of one or two pixels between two hems, a point
    beside a sleeve (him_clothes_pop.py close writes the list). They hold for the pose they were found in and lapse when his plain frame changes"""
    if not _crumbs:
        _crumbs.update(json.load(open(CRUMBS)) if os.path.exists(CRUMBS) else {'': {}})
    h, cells = _crumbs.get(item, {}).get('%s %s %d' % (clip, f, k), (None, ()))
    return cells if cells and h == stamp(clip, f, k) else ()


@functools.lru_cache(None)
def laid(clip, f, k):
    """a plain frame once: its parts, its letters, whose they are, his body under it"""
    p = plain(clip, f, k)
    ch, lay = H.compose(p)
    return p, ch, lay, H.under(p)


def layered(clip, f, k, look):
    """the frame as the game lays it: the plain look, over it each item's own layer -> (letters, layers, {item: letters of its sheet})"""
    p, ch, lay, un = laid(clip, f, k)
    sheets = {}
    for i in worn(look):
        c2, l2 = H.compose(dress(p, f, (i,)))
        m = (l2 == SLOT[i]) & (lay != 'hair')          # (his hair lies over everything he wears)
        if SLOT[i] != 'outer':                         # (the line of the fist in a long sleeve where his own frame shows cloth: his bare body has nothing there)
            m |= (l2 == 'base') & (c2 != '.') & (lay == SLOT[i]) & (un == '.')
        for y, x in crumbs(i, clip, f, k):
            if lay[y, x] != 'hair':
                c2[y, x], m[y, x] = 'o', True
        sheets[i] = np.where(m, c2, '.')
        # the wearer's other layers stay: his sheet goes over them, and what he wears instead of (tee for shirt, trousers for jeans) leaves
        if SLOT[i] != 'outer':
            gone = (lay == SLOT[i]) & ~m
            ch = np.where(gone, un, ch)
            lay = np.where(gone, np.where(un == '.', '', 'base'), lay)
        ch, lay = np.where(m, c2, ch), np.where(m, SLOT[i], lay)
    return ch, lay, sheets


# ==================================================================================================================
def cells(rows='body'):
    """[(row, column, clip, facing, frame)] of the sheets: the body's 29 rows, or a tool's: four for each of its swings"""
    R = {'walk': H.WALK_ROW, 'run': H.RUN_ROW, 'idle': H.IDLE_ROW, 'act': H.ACT_ROW}
    R.update({c: H.POSE_ROW[c] for c in QUIET})
    if rows != 'body':
        return [(H.row_of(c)[f], k, c, f, k) for c in H.swings_of(rows) for f in 'NWSE' for k in range(8)]
    return [(R['walk'][f], 0, 'idle', f, 0) for f in 'NWSE'] + [(R[c][f], k, c, f, k) for c in R for f in 'NWSE' for k in frames(c, f) if f in R[c]]


def write(out, items=ITEMS):
    """each item's own sheets: the pixels it shows of the finished frame"""
    import json
    os.makedirs(out, exist_ok=True)
    n = 0
    for i in items:
        _, sheet, keys = HC.SLOT[i]
        P = HC.PAL[i]
        meta = {'fixed': [], 'outline': HM.PAL['o'], 'keys': {k: {'look': lk, 'kind': kind, 'first': P[max(st, key=lambda c: (st[c] == 3, st[c]))],
                                                                 'steps': [[P[c], s] for c, s in sorted(st.items(), key=lambda q: q[1])]} for k, (lk, kind, st) in keys.items()}}
        if i in HC.WAS:
            for k in meta['keys'].values():
                k['was'] = [{P[c]: w for c, w in HC.WAS[i].items()}[h] for h, _ in k['steps']]
        for t in ('',) + tuple('_' + t for t in H.IN_SHEETS):
            at = H.rows_in(t[1:]) if t else range(29)
            a, mask = np.zeros((len(at) * C.FH, 9 * C.FW, 4), np.uint8), {}
            for r, c, clip, f, k in cells(t[1:] or 'body'):
                g = layered(clip, f, k, (i,))[2][i]
                y = at.index(r) * C.FH
                a[y:y + C.FH, c * C.FW:(c + 1) * C.FW] = C.render(g, HM.PAL)
                mask[str(r)] = mask.get(str(r), 0) | 1 << c
            Image.fromarray(a, 'RGBA').save(os.path.join(out, sheet + t + '_m.png'), optimize=True)
            json.dump(dict(meta, frames=mask, **({'rows': H.blocks(t[1:])} if t else {})), open(os.path.join(out, sheet + t + '_m.json'), 'w'), separators=(',', ':'), sort_keys=True)
            n += 1
    print('%d sheets' % n)


LOOKS = (('polo',), ('polo', 'worktrousers', 'vest'), ('raglan', 'worktrousers', 'sneakers'), ('western', 'worktrousers', 'ridingboots'), ('uniform', 'ridingboots'), ('uniform', 'peacoat'), ('western', 'apron'), ('raincoat', 'wellies'), ('peacoat', 'worktrousers'), ('puffer', 'sweater'), ('trench', 'longtee', 'ridingboots'), ('apron',), ('apron', 'shirt', 'worktrousers', 'wellies'), ('apron', 'sweater'), ('cardigan', 'shirt'), ('openshirt',), ('openshirt', 'worktrousers', 'sneakers'), ('vest', 'shirt'), ('vest', 'sweater', 'worktrousers'), ('longcoat', 'turtleneck'), ('longcoat', 'worktrousers', 'wellies'), ('cardigan',), ('barncoat',), ('barncoat', 'turtleneck', 'worktrousers', 'ridingboots'), ('longtee',), ('sweater',), ('turtleneck',), ('hoodie',), ('hoodie', 'worktrousers', 'sneakers'), ('turtleneck', 'jacket'), ('longtee', 'overalls'), ('sneakers',), ('wellies',), ('ridingboots',), ('worktrousers', 'sneakers'), ('overalls', 'wellies'), ('worktrousers', 'wellies'), ('worktrousers', 'ridingboots'), ('shirt',), ('worktrousers',), ('overalls',), ('jacket',), ('shirt', 'worktrousers'), ('shirt', 'overalls'), ('worktrousers', 'jacket'), ('shirt', 'worktrousers', 'jacket'))


def night(items):
    """by moonlight, standing, as the game lays it: each piece 0.08 from his skin, an outer 0.08 from its own top where the two touch"""
    import clothes as CL
    luma = lambda a: (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0
    out = []
    for i in items:
        own = HC.OUTER_OVER.get(i) if i != 'overalls' else None
        for f in 'SENW':
            ch, lay, _ = layered('idle', f, 0, tuple(q for q in (i, own) if q in COD))
            v = luma(C.night(C.render(ch, HM.PAL)))
            who = np.vectorize(lambda c: BACK.get(c, ('', ''))[0] or ('tee' if c in UPPER else ''))(ch)
            skin = np.isin(ch, list(SKIN))
            gap = abs(np.median(v[who == i]) - np.median(v[skin]))
            if gap < 0.08:
                out.append('%s %s %.3f from his skin' % (i, f, gap))
            if own:
                a, b = who == i, who == own
                a, b = a & CL.dilate(b, 2), b & CL.dilate(a, 2)
                if a.sum() >= 3 and b.sum() >= 3 and abs(np.median(v[a]) - np.median(v[b])) < 0.08:
                    out.append('%s %s %.3f against %.3f of the %s where they touch' % (i, f, np.median(v[a]), np.median(v[b]), own))
    return out


def check(items=ITEMS):
    bad, n = 0, 0
    said = {}

    def fault(kind, where, what=''):
        said.setdefault(kind, []).append(where + (' ' + str(what) if what else ''))
    for m in night(items):
        fault('NIGHT', m)
    for look in [q for q in LOOKS if set(q) <= set(items)]:
        fr = {}
        for clip in CLIPS:
            for f in 'SENW':
                for k in frames(clip, f):
                    ch, lay, _ = layered(clip, f, k, look)
                    where = '%s %s %s %d' % ('+'.join(look), clip, f, k)
                    n += 1
                    fr[(clip, f, k)] = ch
                    old = {tuple(p[1:]) for p in C.lint(H.compose(plain(clip, f, k))[0], edge_ok=set('o'))}
                    if np.isin(H.compose(dress(plain(clip, f, k), f, look))[1], list(set(SLOT.values()))).any() and ((H.compose(plain(clip, f, k))[1] == 'hair') & np.isin(H.compose(dress(plain(clip, f, k), f, look))[1], ['top', 'bottom', 'outer'])).any():
                        fault('CLOTH where the game lays his hair over it', where, int(((H.compose(plain(clip, f, k))[1] == 'hair') & np.isin(H.compose(dress(plain(clip, f, k), f, look))[1], ['top', 'bottom', 'outer'])).sum()))
                    pr = [p[1:] for p in C.lint(ch, edge_ok=set('o')) if tuple(p[1:]) not in old]
                    if pr:
                        fault('LINT fill open to the outside', where, pr[:3])
                    if np.isin(ch, list('5678')).any():
                        fault('MODESTY underclothes show', where)
                    gone = set(ch.flatten()) & (UPPER if any(SLOT[i] == 'top' for i in look) else set()) | set(ch.flatten()) & (LOWER if {'worktrousers', 'overalls'} & set(look) else set())
                    if gone:
                        fault('OLD CLOTH of the plain look shows', where, [(int(x), int(y)) for y, x in zip(*np.nonzero(np.isin(ch, list(gone))))][:4])
                    if any(SLOT[i] == 'outer' and i in COVER for i in look):         # its sleeve covers the top's: nothing of the top beside the opening
                        p = [q for q in dress(plain(clip, f, k), f, look) if q[0] == 'darm' and any(SLOT.get(BACK.get(c, ('', ''))[0]) == 'top' or c in UPPER for r in q[1] for c in r)]
                        if p and len(look) == 1:
                            fault('SLEEVE of the top over the jacket', where)
                    # what he wears must not lose his hands: the skin a sleeve may cover is the arm's, never the hand's last rows
                    a, b = (np.isin(q, list('1234')).sum() for q in (H.compose(plain(clip, f, k))[0], ch))
                    if b > a:
                        fault('MORE SKIN than in the plain look', where, int(b - a))
        FT = H.feet_track()
        for f in 'EWSN':
            for clip, px in (('walk', H.HW.PX[f]), ('run', H.HR.PX[f])):
                m, o = FT.judge([C.render(fr[(clip, f, k)], HM.PAL) for k in range(1, 9)], f, px, run=clip == 'run')
                for q in o:
                    fault('FEET', '+'.join(look) + ' ' + clip + ' ' + f, q)
    for k, v in said.items():
        print('FAULT', k, len(v), '|', '; '.join(v[:6]))
        bad += len(v)
    print('%d frames, %d faults' % (n, bad))
    return bad


def view(out, items, clips, facings='SENW', sc=3):
    """a row for each look, facing after facing the frames asked for"""
    looks = [tuple(l.split('+')) for l in items.split(',')]
    want = [(c.split(':')[0], int(k)) for c in clips.split(';') for k in c.split(':')[1].split(',')]
    W, HH = 48, 60
    img = Image.new('RGB', (W * len(want) * (1 if len(facings) > 2 else len(facings)), HH * len(looks) * (len(facings) if len(facings) > 2 else 1)), H.BG)
    for j, look in enumerate(looks):
        for m, f in enumerate(facings):
            for n, (c, k) in enumerate(want):
                a = C.render(layered(c, f, k, [i for i in look if i in ITEMS])[0], HM.PAL)
                t = Image.fromarray(a).crop((0, 4, 48, 64))
                x, y = (n, j * len(facings) + m) if len(facings) > 2 else (m * len(want) + n, j)
                if c in SWINGS:      # the tool in his hands, where the game lays it
                    t = with_tool(c, f, k, a).crop((24, 4, 72, 64))
                img.paste(t, (x * W, y * HH), t)
    img.resize((img.width * sc, img.height * sc), Image.NEAREST).save(out)


def with_tool(tool, f, k, me):
    keep = H.frame_rgba
    H.frame_rgba = lambda seq: me
    try:
        return Image.fromarray(HT.with_tool(tool, f, k)[0])
    finally:
        H.frame_rgba = keep


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        sys.exit(1 if check(sys.argv[2].split(',') if len(sys.argv) > 2 else ITEMS) else 0)
    if sys.argv[1] == 'write':
        write(sys.argv[2], sys.argv[3].split(',') if len(sys.argv) > 3 else ITEMS)
    if sys.argv[1] == 'view':
        view(*sys.argv[2:6], **({'sc': int(sys.argv[6])} if len(sys.argv) > 6 else {}))
