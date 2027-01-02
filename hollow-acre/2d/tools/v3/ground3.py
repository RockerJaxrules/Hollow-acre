#!/usr/bin/env python3
"""The valley's ground, drawn: ground3.py <out dir>. Two big seamless pictures of quiet tone shapes (grass, trodden earth) and one sheet of drawn
clusters (tufts, sprigs, blades over an edge, leaves, stones, marks in the earth) that terrain3.js lays over them by a fixed seed.
The sheet's colours are codes: T3G.K in terrain3.js says what each becomes (the grass codes take the district's hue, 1 is the ground's own tone there)."""
import sys, math, random
from PIL import Image
OUT = sys.argv[1] if len(sys.argv) > 1 else 'spr/v3'
# ---------------------------------------------------------------- the codes (sheet colour, what it stands for)
C = {'.': None,
     'b': (117, 135, 64),   # 1 the grass's own tone at that spot
     'd': (89, 114, 67),   # 2 grass, a step down
     'k': (68, 94, 62),    # 3 grass, two steps down
     'l': (138, 151, 76),   # 4 grass, a step up
     'y': (170, 156, 90),   # 5 dry blade
     's': (0, 0, 0),        # 6 shade on whatever lies there
     'e': (160, 126, 92),   # 7 earth, a step down
     'f': (139, 106, 78),   # 8 earth, two steps down
     'g': (190, 157, 119),  # 9 earth, a step up
     'r': (142, 82, 50),    # 10 leaf, rust
     'o': (166, 104, 56),   # 11 leaf, orange
     'm': (182, 142, 76),   # 12 leaf, gold
     'n': (108, 74, 50),    # 13 leaf, brown
     'w': (156, 150, 140),  # 14 stone, lit
     'v': (124, 117, 112),  # 15 stone
     'u': (88, 81, 82),     # 16 stone, shaded
     'q': (196, 188, 160),  # 17 seed heads
     'z': (178, 144, 106),  # 18 the trodden earth's own tone
     'a': (158, 142, 172),  # 19 an aster's petals
     'c': (112, 126, 70),   # 20 a broad leaf's lit side
     'M': (98, 108, 54),    # 21 moss
     'N': (76, 88, 48),     # 22 moss, shaded
     'B': (80, 72, 50),     # 23 the forest floor, a step down
     'H': (124, 102, 64),   # 24 old leaves, a step up
     'T': (84, 60, 44),     # 25 twig, needles
     'U': (142, 112, 76),   # 26 twig, lit
     'R': (124, 78, 48),    # 27 old leaf, red brown
     'x': (164, 154, 135),  # 28 gravel, lit
     'X': (110, 101, 89)}   # 29 gravel, shaded
# ---------------------------------------------------------------- small drawn shapes: how a patch frays into leafy dashes at its rim
DASH = ["## /.##", "#../##./.##", ".#/#.", "##../.###", ".##/##.", "#./#./.#", "..#/.##/##.", "###", ".##./##.#", "#.#/.##", "##/.#", "#../.#./.##"]
DASH = [[[c == '#' for c in r.strip()] for r in d.split('/')] for d in DASH]

BIG = ["##....../.####.../...####", "..##/.###/###./#...", "#...../###.../.####./...###", ".#.#../####../.#####/...##.", "....##/..####/####../.#....", "###.../..###./....##", "..#./.##./###./.##.", "#.#./###./.###/..#."]
BIG = [[[c == '#' for c in r] for r in d.split('/')] for d in BIG]
CRUMB = [[[c == '#' for c in r] for r in d.split('/')] for d in ('.##./####/.##.', '##./###', '.##/###/##.', '.###./#####/.###.', '##/##', '###./.###', '.#/##', '##/#.', '####./.####/..##.')]
BITS_ = [[[c == '#' for c in r] for r in d.split('/')] for d in ('##', '#', '##/#.', '#/#', '.#/##')]
def clods(M, W, H, rng): return leafy(M, W, H, rng, 8, CRUMB, BITS_, .5, .4)
def leafy(M, W, H, rng, far=9, BIG=BIG, DASH=DASH, p=.42, lo=.34):
    """fray the rim of the shape M (it runs on over the picture's edge): leafy dashes stand off it, bites go into it, a few lie loose outside"""
    rim = []
    for y in range(H):
        for x in range(W):
            if M[y][x]:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    if not M[(y + dy) % H][(x + dx) % W]: rim.append((x, y, dx, dy)); break
    rng.shuffle(rim); used = set(); todo = []
    for x, y, dx, dy in rim:
        k = (x // 6, y // 4)
        if k in used: continue
        used.add(k); r = rng.random()
        if r < p: todo.append((x + dx * rng.randint(1, 4), y + dy * rng.randint(1, 2), 1, BIG))
        elif r < .8: todo.append((x - dx * rng.randint(1, 5), y - dy * rng.randint(0, 2), 0, BIG))
        if rng.random() < lo: todo.append((x + dx * rng.randint(5, far) + rng.randint(-3, 3), y + dy * rng.randint(4, 7) + rng.randint(-2, 2), 1, DASH))
        if rng.random() < .2: todo.append((x - dx * rng.randint(6, far) + rng.randint(-3, 3), y - dy * rng.randint(4, 7), 0, DASH))
    for x, y, v, K in todo:
        d = rng.choice(K); fx = rng.random() < .5
        for j, row in enumerate(d):
            for i, c in enumerate(row[::-1] if fx else row):
                if c: M[(y + j - 1) % H][(x + i - 2) % W] = v
    return M

def patch(W, H, cx, cy, rx, ry, rng, n=6):
    """a quiet shape: a loose row of lobes, big ones at the heart and small ones at the ends, wider than high, never an oval"""
    M = [bytearray(W) for _ in range(H)]; tilt = rng.uniform(-.35, .35); P = []
    for i in range(n * 2):
        t = (i + rng.random()) / (n * 2) * 2 - 1; big = 1 - abs(t) * .62
        P.append((cx + t * rx, cy + t * rx * tilt + rng.gauss(0, ry * .3), rx * rng.uniform(.16, .3) * big, ry * rng.uniform(.3, .62) * big))
    for ex, ey, sx, sy in P:
        sy = min(sy, 15); sx = max(sx, sy * 1.9); ex += rng.uniform(-3, 3)
        lean = rng.uniform(-.9, .9); ph = rng.random() * 6   # (no lobe is an oval: it leans, and its rim goes in and out)
        for y in range(int(ey - sy), int(ey + sy) + 1):
            t = 1 - abs((y - ey) / sy) ** 1.7
            if t <= 0: continue
            w = sx * t ** .62; a = w * (1 + .22 * math.sin(y * .9 + ph)); b = w * (1 + .22 * math.sin(y * .7 + ph * 2)); m = ex + lean * (y - ey)
            for x in range(int(m - a), int(m + b) + 1): M[y % H][x % W] = 1
    return M

def tones(W, H, seed, darks, lights, pal, name, fray=True, deep=()):
    rng = random.Random(seed); T = [bytearray(W) for _ in range(H)]
    for v, L in ((2, lights), (1, darks), (3, deep)):
        for cx, cy, rx, ry, n in L:
            M = patch(W, H, cx, cy, rx, ry, rng, n)
            M = leafy(M, W, H, rng) if fray else crumble(M, W, H, rng)
            for y in range(H):
                for x in range(W):
                    if M[y][x] and not (v == 2 and T[y][x] == 1): T[y][x] = v
    im = Image.new('P', (W, H)); im.putpalette([c for p in pal for c in p]); im.putdata([c for r in T for c in r])
    im.save(f'{OUT}/{name}.png', optimize=True, bits=2); return im

def crumble(M, W, H, rng):
    """the rim of bare earth: steps of two pixels, small bays and crumbs, no blades"""
    for _ in range(2):
        N = [bytearray(r) for r in M]
        for y in range(0, H, 2):
            for x in range(0, W, 3):
                s = sum(M[(y + b * 3) % H][(x + a * 4) % W] for a in (-1, 0, 1) for b in (-1, 0, 1))
                if 2 < s < 7 and rng.random() < .42:
                    v = 1 if s > 4 else 0; w = rng.choice((3, 4, 6)); h = rng.choice((2, 2, 3))
                    for j in range(h):
                        for i in range(w): N[(y + j) % H][(x + i) % W] = v
        M = N
    return M

# ---------------------------------------------------------------- one blade, drawn from its root: a curve that leans, thick at the root if asked
def blade(G, x, y, dx, h, c, w=1, bend=.5, tip=None):
    pts = []; n = max(2, int(h * 2.2 + abs(dx)))
    for i in range(n + 1):
        t = i / n; px = x + dx * (t ** (1 + bend)); py = y - h * (t if h >= 0 else t) + (abs(dx) * .22 * t ** 3 if abs(dx) > h * .7 else 0)
        p = (int(math.floor(px + .5)), int(math.floor(py + .5)))
        if not pts or pts[-1][:2] != p: pts.append((*p, t))
    for X, Y, t in pts:
        for q in range(w if t < .45 else 1): put(G, X + q, Y, (tip if tip and t > .62 else c))
def put(G, x, y, c):
    if 0 <= y < len(G) and 0 <= x < len(G[0]): G[y][x] = c
def grid(w, h): return [['.'] * w for _ in range(h)]

def tuft(w, h, rng, dry=0, **_):
    """a patch where the grass stands thicker: three to six feet of long grass thrown down loosely, the further ones first, so that its lower rim is as broken as its top"""
    G = grid(w, h); n = 6 if w > 50 else 5 if w > 44 else 4 if w > 34 else 3; F = []
    for _ in range(200):
        if len(F) == n: break
        x, y = rng.gauss(0, 1) * w * .17, rng.uniform(-.24, .24) * h
        if abs(x) < w * .3 and (x / w / .34) ** 2 + (y / h / .28) ** 2 < 1 and all(abs(x - a) > 6 or abs(y - b) > 3 for a, b in F) and all(abs(y - b) > 1 for a, b in F): F.append((x, y))
    for i, (x, y) in enumerate(sorted(F, key=lambda f: f[1])):
        a, b = rng.randint(16, 23), rng.randint(14, 19); lay(G, fan(a, b, rng, 1 if dry and i % 2 else 0), round(w / 2 + x - a / 2), max(0, round(h / 2 + y - b / 2)))
    for _ in range(max(2, w // 12)): lay(G, rng.choice(NIB), int(w / 2 + rng.choice((-1, 1)) * w * rng.uniform(.3, .42)), int(h / 2 + rng.uniform(-.1, .3) * h))
    return G

# ---- the small rhythm of open turf: a few drawn blades out of one foot, three to six such feet in a loose slanting row
NIB = ["..l/d.d/.dd/.k.", "l..d/.ld./.dk.", "d..l./.d.d./..dk.", "l.d/dd./k..", ".d./ld./.k.", "d.l.d/.ddd./..k..", "..d/.d./dk.", "l../.d./.dk", "..l.d/d.dd./.dk..", "d.d/.dd/.k.", "d...d/.d.d./..k..", ".l.../..d.d/d.dd./.dkk."]
NIB = [[list(r) for r in s.split('/')] for s in NIB]
def blades(rng, w=30, h=16):
    """two or three small feet thrown down loosely, one nearer, one further off: never a row"""
    G = grid(w, h); n = rng.choice((2, 2, 3)); P = [(rng.uniform(5, 9), rng.uniform(5, 10))]
    for _ in range(60):
        if len(P) == n: break
        a = rng.uniform(0, 6.28); r = rng.uniform(7, 14); x, y = P[0][0] + abs(math.cos(a)) * r, P[0][1] + math.sin(a) * r * .55
        if 2 < x < w - 6 and 2 < y < h - 3 and all(abs(x - p) > 5 or abs(y - q) > 4 for p, q in P) and (len(P) < 2 or abs((P[1][0] - P[0][0]) * (y - P[0][1]) - (P[1][1] - P[0][1]) * (x - P[0][0])) > 30): P.append((x, y))
    for x, y in P: lay(G, rng.choice(NIB), int(x), max(0, int(y) - 2))
    return G

def fan(w, h, rng, dry=0):
    """long grass out of one foot, bent over to both sides: the lit blades to the left, the foot in shade, and the turf's own blades standing before it"""
    G = grid(w, h); cx, y = w / 2, h - 5; n = w // 3 + rng.randint(1, 4)
    for x in range(int(cx - w * .2), int(cx + w * .2) + 1):
        for q in range(rng.choice((2, 3, 3))): put(G, x, y - q + (abs(x - cx) > w * .13), 'k')
    for i in sorted(range(n), key=lambda i: -abs(i - (n - 1) / 2)):
        u = (i - (n - 1) / 2) / ((n - 1) / 2); H = (h - 7) * (1 - .45 * u * u) * rng.uniform(.72, 1)
        blade(G, cx + u * w * .17, y, u * w * .3 * rng.uniform(.7, 1.1), H, 'k' if rng.random() < .22 else 'l' if u < .1 and rng.random() < .42 else 'd', 2 if rng.random() < .3 else 1, .75, 'y' if dry and rng.random() < .5 else None)
    before(G, w, y + 1, cx, w * .24, rng); return G

def before(G, w, y, cx, r, rng):
    """blades of the turf's own tone run up over the foot of a clump, so that it grows out of the ground"""
    x = cx - r
    while x < cx + r:
        blade(G, round(x), min(len(G) - 1, y + rng.randint(-1, 1)), rng.uniform(-1.6, 1.6), rng.choice((3, 4, 4, 5, 6)), 'b', rng.choice((1, 2)), .5); x += rng.choice((2, 3, 3, 4, 6))

LOBE = [".##/###/.#.", "##./###/.##", ".#./###/##.", "##/##", ".##/##.", "##./.##"]
def mat(w, h, rng, bloom=0):
    """a low mat of clover seen from above: small round leaves in handfuls, each with its lit side up and left, the turf showing through"""
    G = grid(w, h); cx, cy = w / 2, h / 2; done = []; n = w * h // 13
    for _ in range(n * 6):
        if len(done) >= n: break
        a = rng.uniform(0, 6.28); r = rng.random() ** .6; x, y = int(cx + math.cos(a) * r * w * .4 - 1), int(cy + math.sin(a) * r * h * .38 - 1)
        if any(abs(x - p) < 3 and abs(y - q) < 3 for p, q in done): continue
        done.append((x, y)); s = rng.choice(LOBE).split('/')
        for j, row in enumerate(s):
            for i, c in enumerate(row):
                if c == '#': put(G, x + i, y + j, 'k' if j == len(s) - 1 and r < .8 else 'd' if r < .86 or rng.random() < .5 else 'b')
        if rng.random() < .5: put(G, x + s[0].index('#'), y, 'c' if r > .5 else 'b')
    for _ in range(bloom):
        x, y = int(cx + rng.gauss(0, w * .17)), int(cy + rng.gauss(0, h * .14)); put(G, x, y, 'q'); put(G, x + 1, y, 'q'); put(G, x, y + 1, 'a' if rng.random() < .4 else 'q')
    return G

def sprig(w, h, rng, n, tone='d', hi='l', dry=False):
    """a single tuft: thin blades out of one foot, the lit ones to the left"""
    G = grid(w, h); cx, y = w // 2, h - 2
    for i in sorted(range(n), key=lambda i: -abs(i - (n - 1) / 2)):
        u = (i - (n - 1) / 2) / max(1, (n - 1) / 2); H = (h - 3) * (1 - .38 * abs(u)) * rng.uniform(.8, 1)
        c = hi if u < -.1 and rng.random() < .75 else tone
        blade(G, cx + round(u * 2), y, u * (w / 2 - 2) * rng.uniform(.75, 1), H, c, 1, .7, 'y' if dry and rng.random() < .6 else None)
    for i in range(-2, 3):
        if rng.random() < .75: put(G, cx + i, y, 'k')
    put(G, cx, y - 1, 'k'); put(G, cx + 1, y - 1, 'k')
    if rng.random() < .8:
        for i in range(0, 4): put(G, cx + 2 + i, y + 1, 's') if G[min(h - 1, y + 1)][min(w - 1, cx + 2 + i)] == '.' else None
    return G

# ---- grass over an edge. Row 'E' of a piece is the first row of bare earth (hang) or the last (stand); columns the same for the sides
def reach(n, rng, top):
    """how far the blades of one piece of fringe reach: a group that swells and falls off, never two alike; now and then one long overhang"""
    m = rng.choice((1, 2, 2, 3, 3, 4, top)); c = rng.uniform(0, n); s = rng.uniform(.18, .5) * n; o = []
    for x in range(n): o.append(m * math.exp(-((x - c) / s) ** 2) + rng.choice((-.6, 0, 0, .6, 1)))
    return o
def fringe(n, rng, top):
    """wedges one beside the other over n pixels: [where, how wide at the root, how far, lean]"""
    R = reach(n, rng, top); x = 0; o = []
    while x < n:
        b = min(n - x, rng.choice((2, 3, 3, 4, 5, 6))); L = max(0, round(max(R[x:x + b]) + (b > 4) * .6))
        if min(x, n - x - b) < 2: L = min(L, 2)
        o.append((x, b, L, rng.choice((-1, -.5, 0, .5, 1)) if L > 2 else 0)); x += b
    return o
def hang(w, rng):
    """turf that ends over a path lying below it in the picture: wedges of grass hang down over the earth, the shade under them"""
    G = grid(w, 15)
    for x, bw, L, lean in fringe(w, rng, 7):
        for j in range(-3, L + 1):
            t = max(0, j) / (L + .01); ww = max(1, round(bw * (1 - t ** 1.3))); x0 = x + round(lean * t * L * .4) + (bw - ww) // 2
            for i in range(ww): put(G, x0 + i, 3 + j, 'b')
            if j > 0: put(G, x0 + ww - 1, 3 + j, 'd')
            if L > 4 and j > 1 and ww > 2: put(G, x0 + ww - 2, 3 + j, 'd')
    for x in range(w):   # shade on the earth below, thrown a little to the right
        ys = [y for y in range(15) if G[y][x] in 'bdkl']
        if ys and 0 < x < w - 1:
            for q in range(1, 3):
                if ys[-1] + q < 15 and G[ys[-1] + q][x] == '.': G[ys[-1] + q][x] = 's'
    return G
def stand(w, rng):
    """turf that begins below a path: blades stand up against the earth in groups, low or nothing between them"""
    G = grid(w, 15)
    for x, n, L, lean in fringe(w, rng, 7):
        for j in range(-2, L + 1):
            t = max(0, j) / (L + .01); ww = max(1, round(n * (1 - t))); x0 = x + round(lean * t * L * .4) + (n - ww) // 2
            for i in range(ww): put(G, x0 + i, 11 - j, 'b')
            if L > 2 and 0 < j and ww > 1: put(G, x0 + ww - 1, 11 - j, 'd')
        if L > 3 and rng.random() < .5: X = x + round(lean * L * .4) + n // 2; put(G, X, 11 - L, 'l'); put(G, X, 12 - L, 'l')
        if L > 2 and rng.random() < .5: put(G, x + n - 1, 12, 'd'); put(G, x + n - 1, 11, 'd')
    return G
def side(h, rng, right=True):
    """turf beside a path: wedges that lean out over the earth. right: the earth lies to the right"""
    G = grid(13, h)
    for y, bw, L, _ in fringe(h, rng, 6):
        up = rng.choice((0, 1, 1, 2, 3)) if L > 2 else 0
        for i in range(-3, L + 1):
            t = max(0, i) / (L + .01); hh = max(1, round(bw * (1 - t))); y0 = y + (bw - hh) // 2 - round(up * t)
            for q in range(hh): put(G, 3 + i, y0 + q, 'b')
            if i > 0: put(G, 3 + i, y0 + hh - 1, 'd')
    if right:   # shade falls to the lower right
        for y in range(h - 1, 0, -1):
            for x in range(12, 2, -1):
                if G[y][x] == '.' and (G[y - 1][x] in 'bd' or G[y][x - 1] in 'bd'): G[y][x] = 's'
    else: G = [r[::-1] for r in G]
    return G

def bare(w, h, rng):
    """a bald spot in the turf near a path: earth shows, its rim in crumbs, the far one in the turf's shade"""
    G = grid(w, h); cx, cy = w / 2, h / 2; n = 3 if w > 22 else 2
    L = [(cx + ((i + .5) / n * 2 - 1) * w * .22, cy + rng.uniform(-.12, .12) * h, w * rng.uniform(.15, .24), h * rng.uniform(.22, .32)) for i in range(n)]
    for y in range(h):
        for x in range(w):
            if any(abs((x + .5 - a) / p) ** 2.2 + abs((y + .5 - b) / q) ** 2 < 1 for a, b, p, q in L): G[y][x] = 'z'
    I = [(x, y) for y in range(1, h - 1) for x in range(1, w - 1) if G[y][x] == 'z' and '.' in (G[y - 1][x], G[y + 1][x], G[y][x - 1], G[y][x + 1])]; rng.shuffle(I)
    for x, y in I[:w // 2]:
        m = rng.choice((2, 3, 4)); u = rng.choice((-2, -1, 0, 1)); v = 'z' if rng.random() < .7 else '.'
        for i in range(m): put(G, x + u + i, y, v); (m > 3 and 0 < i < 3 and put(G, x + u + i, y + (1 if y > cy else -1), v))
    for x in range(w):
        ys = [y for y in range(h) if G[y][x] == 'z']
        if ys: G[ys[0]][x] = 'f' if rng.random() < .6 else 'e'; len(ys) > 3 and put(G, x, ys[0] + 1, 'e')
    return G

def bare(w, h, rng):
    """a bald spot in the turf near a path: earth shows, the grass hangs over its far rim"""
    G = grid(w, h); rx, ry = w / 2 - 2, h / 2 - 2; ph = rng.random() * 6
    for y in range(h):
        for x in range(w):
            a = math.atan2((y - h / 2) / ry, (x - w / 2) / rx); k = .72 + .26 * math.sin(a * 2 + ph) + .16 * math.sin(a * 5 + ph * 2) + .1 * math.sin(a * 9 + ph)
            if ((x // 2 * 2 - w / 2) / rx) ** 2 + ((y - h / 2) / ry) ** 2 < k: G[y][x] = 'z'
    for x in range(w):
        ys = [y for y in range(h) if G[y][x] == 'z']
        if ys:
            G[ys[0]][x] = 'e'
            if rng.random() < .3: G[ys[0]][x] = '.'
            if rng.random() < .5 and len(ys) > 3: G[ys[1]][x] = 'e'
    return G

# ---- hand-set small things
LEAF = ["""
.oo..
rooo.
.rom.
..rn.""", """
..m.
mmom
.omo
..n.""", """
.o.o.
ooomo
.rrr.
..n..""", """
mm..
.mmo
..on""", """
.rr.
rrro
nrr.
.n..""", """
..oo
.oom
roo.
n...""", """
.nn.
nrrn
.nn.""", """
m.m
omo
.o.
.n.""", """
oom
.ro
..n"""]
STONE = ["""
.www..
wwwvv.
wvvvvu
.uuuus
..sss.""", """
.ww..
wwvv.
vvvuu
.uuss""", """
.www.
wvvvu
uuuus
.sss.""", """
ww.
vvu
uus""", """
.w.
wvu
uus""", """
wwv
vuu
.ss""", """
.wwww..
wwwwvvv
wwvvvvu
vvvvvuu
.uuuuss
..ssss."""]
def art(s): r = s.strip('\n').split('\n'); w = max(map(len, r)); return [list(q.ljust(w, '.')) for q in r]
def lay(G, A, x, y):
    for j, r in enumerate(A):
        for i, c in enumerate(r):
            if c != '.' and not (c == 's' and 0 <= y + j < len(G) and 0 <= x + i < len(G[0]) and G[y + j][x + i] != '.'): put(G, x + i, y + j, c)
def stones(rng, w=22, h=13):
    G = grid(w, h); big = art(STONE[rng.choice((0, 1, 2, 6))]); x, y = rng.randint(4, 9), rng.randint(3, 5); lay(G, big, x, y)
    for _ in range(rng.randint(1, 4)):
        s = art(STONE[rng.choice((3, 4, 5))]); a = rng.choice((0, 0, 1, 3.1, 2.7, .5)); lay(G, s, int(x + 2 + math.cos(a) * rng.randint(6, 9)), int(y + 2 + math.sin(a) * 4 + rng.randint(-1, 2)))
    return G
def fallen(rng, n, w=30, h=20):
    G = grid(w, h)
    for _ in range(n): lay(G, art(rng.choice(LEAF)), int(w / 2 - 2 + rng.gauss(0, w * .17)), int(h / 2 - 2 + rng.gauss(0, h * .17)))
    for y in range(h - 1, 0, -1):
        for x in range(w - 1, 0, -1):
            if G[y][x] == '.' and G[y - 1][x] in 'romn' and rng.random() < .55: G[y][x] = 's'
    return G
def spill(rng, w=26, h=14, k=0):
    """earth and stones that have come down off a bank and lie out on the grass: a tongue of clods, thin at its lower end, each clod lit from above left"""
    G = grid(w, h); cx = w / 2; r = rng.uniform(5, 9); d = rng.randint(4, 8)
    for y in range(d):
        m = r * (1 - y / d) ** .7
        for x in range(round(cx - m + rng.choice((-1, 0, 1))), round(cx + m + rng.choice((-1, 0, 1)))): put(G, x, y, 'T' if y < d * .6 or rng.random() < .5 else 'B')
    for _ in range(rng.randint(4, 7)):
        y = rng.randint(0, d); m = r * max(.1, 1 - y / (d + 2)); x = int(cx + rng.uniform(-m, m)); put(G, x, y, 'f'); put(G, x + 1, y, 'f'); put(G, x + 1, y + 1, 'B'); put(G, x + 2, y + 1, 'B')
    for i in range(k): lay(G, art(STONE[rng.choice((0, 1, 2, 6)) if i == 0 and k > 1 else rng.choice((3, 4, 5))]), int(cx + rng.uniform(-9, 5)), rng.randint(1, 7))
    for _ in range(3):
        x, y = int(cx + rng.uniform(-10, 9)), rng.randint(4, 11); put(G, x, y, 'f'); put(G, x + 1, y, 'T')
    return G
def blot(rng, w=30, h=16):
    """damp earth: a crumbled spot a step down, its heart one step more"""
    G = grid(w, h); cx, cy = w / 2, h / 2; n = rng.choice((1, 2, 2, 3)); L = [(cx + ((i + .5) / n * 2 - 1) * w * .2 * (n > 1), cy + rng.uniform(-1.5, 1.5), rng.uniform(3.5, 7), rng.uniform(2, 3.6)) for i in range(n)]
    for k, c in ((1, 'e'), (.45, 'f')):
        for a, b, p, q in L:
            for y in range(h):
                hw = 1 - ((y + .5 - b) / (q * k)) ** 2
                if hw <= 0: continue
                m = p * k * hw ** .5; x0, x1 = round(a - m + rng.choice((-2, -1, 0, 0, 1))), round(a + m + rng.choice((-1, 0, 0, 1, 2)))
                for x in range(x0, x1): put(G, x, y, c)
    for _ in range(rng.choice((1, 2, 2))):
        x, y = int(cx + rng.choice((-1, 1)) * rng.uniform(8, 11)), int(cy + rng.uniform(-4, 4)); [put(G, x + i, y, 'e') for i in range(rng.choice((2, 3)))]
    return G
def dint(rng, w=26, h=14):
    """a dint: the far rim lit, the near wall in the dark"""
    G = grid(w, h); rx, ry = rng.uniform(4.5, 8), rng.uniform(2.2, 3.4); cx, cy = w / 2, h / 2; ph = rng.random() * 6
    for y in range(h):
        for x in range(w):
            u, v = (x + .5 - cx) / rx, (y + .5 - cy) / ry; a = math.atan2(v, u); k = 1 + .16 * math.sin(a * 2 + ph) + .1 * math.sin(a * 5 + ph * 2); q = (u * u + v * v) ** .5 / k
            if q < 1: G[y][x] = 'f' if v > .12 and q > .42 else 'e'
            elif q < 1 + 1.1 / ry and v < -.25: G[y][x] = 'g'
    return G
def crumbs(rng, w=26, h=14):
    """clods and grit in one handful"""
    G = grid(w, h)
    for _ in range(rng.randint(3, 6)):
        x, y = int(w / 2 + rng.gauss(0, 4.6)), int(h / 2 + rng.gauss(0, 2.4)); ww = rng.choice((2, 2, 3))
        for i in range(ww): put(G, x + i, y, 'g'); put(G, x + i + (i == ww - 1), y + 1, 'f')
    return G
def straw(rng, w=26, h=14):
    G = grid(w, h)
    for _ in range(rng.randint(2, 4)):
        x, y = int(w / 2 + rng.gauss(0, 5)), int(h / 2 + rng.gauss(0, 2.5)); s = rng.choice((-1, 1)); L = rng.randint(4, 7)
        for i in range(L): put(G, x + i, y + s * (i // rng.choice((2, 3))), 'y')
    return G
def comma(rng):
    G = grid(8, 6); d = rng.choice(DASH); c = 'd'
    for j, r in enumerate(d):
        for i, q in enumerate(r):
            if q: put(G, 2 + i, 1 + j, c)
    if rng.random() < .5:
        for j, r in enumerate(rng.choice(DASH)[:2]):
            for i, q in enumerate(r):
                if q: put(G, 4 + i, 3 + j, c)
    return G
def seedheads(rng, w=20, h=18):
    G = sprig(w, h, rng, 5, 'd', 'l')
    for _ in range(rng.randint(3, 5)):
        x = w // 2 + rng.randint(-5, 5); y = rng.randint(2, 6); L = h - 3 - y
        for q in range(L): put(G, round(x + (w // 2 - x) * (q / L) ** 1.5), y + q, 'd') if q > 1 else None
        put(G, x, y, 'q'); put(G, x + 1, y, 'q'); put(G, x, y + 1, 'y'); put(G, x - 1, y + 1, 'q')
    return G

# ---- weeds, by hand: late asters, plantain lying flat, a dock gone to seed, a pair of pale mushrooms, sorrel
WEED = ["""
...aa......
..aama.aa..
...aa.aama.
.aa..k.aa..
aama.k.k...
.aa.dkdk.d.
..k.dkkdd..
..dkdkkd...
...dkkk....
....sss....""", """
....aa...
...aama..
.aa.aa...
aama.k...
.aa.kk.d.
..kdkkd..
.d.dkd...
..dkk....
...sss...""", """
.....cc....
.cc..cck.cc
ccck.ck.cck
.cckkkkcck.
...kkkkkk..
.ccckkkccck
ccckk.k.cck
.....cck...
....scckss.
.....sss...""", """
...cc...
cc.ck.cc
.cckkcck
..kkkk..
cccckkcc
.kk.cckk
...scks.""", """
...nr.....
...rn.....
..nrr..n..
...rn..rn.
...nr.nr..
....n.rn..
.cc.n.n...
ccck.kn.c.
.cckkkkcck
..kckkcck.
....sssss.""", """
.qqq....
qqqqy...
yyyyy.q.
..qy.qqy
..qy..q.
..yks.ys
...ss.s.""", """
......r..
.r....r..
.rn..rn..
..n..n.r.
..n.nn.n.
c.nckn.n.
cckkkkcc.
.ckkkck..
...sss...""", """
.aa...aa...
aama.aama..
.aa.a.aa...
..k.k.k.aa.
..kkk.kaama
.d.kkkk.aa.
..dkkkkkk..
.ddkkkkd...
...kkk.....
....ssss..."""]
# ---------------------------------------------------------------- the forest floor's clusters
def lobes(w, h, rng, n=3, fill='H', kx=(.16, .24), ky=(.2, .3)):
    """a low heap seen from above: lobes side by side, leafy dashes round its rim"""
    G = grid(w, h); cx, cy = w / 2, h / 2; L = []
    for i in range(n):
        u = (i + .5) / n * 2 - 1; L.append((cx + u * w * .22 + rng.uniform(-1, 1), cy + rng.uniform(-.1, .1) * h, w * rng.uniform(*kx), h * rng.uniform(*ky)))
    for y in range(h):
        for x in range(w):
            if any(((x + .5 - a) / p) ** 2 + ((y + .5 - b) / q) ** 2 < 1 for a, b, p, q in L): G[y][x] = fill
    rim = [(x, y) for y in range(1, h - 1) for x in range(1, w - 1) if G[y][x] == fill and '.' in (G[y - 1][x], G[y + 1][x], G[y][x - 1], G[y][x + 1])]
    rng.shuffle(rim)
    for x, y in rim[:w // 3]:
        u = 1 if x > cx else -1; v = 1 if y > cy else -1
        for j, r in enumerate(rng.choice(DASH)):
            for i, q in enumerate(r):
                if q: put(G, x + u * rng.choice((1, 2, 3)) + i - 1, y + v + j - 1, fill)
    return G
def litter(rng, w=36, h=20):
    """a drift of old leaves: brown on brown, a few that still have their colour, the shade under each"""
    G = lobes(w, h, rng, rng.choice((2, 3, 3)), 'H'); I = [(x, y) for y in range(2, h - 3) for x in range(2, w - 4) if G[y][x] == 'H']; I.sort(key=lambda p: ((p[0] - w / 2) / w) ** 2 * 5 + ((p[1] - h / 2) / h) ** 2 * 5 + rng.random() * 1.1); done = []
    for x, y in I:
        if len(done) > 6: break
        if any(abs(x - a) < 4 and abs(y - b) < 3 for a, b in done): continue
        done.append((x, y)); A = art(rng.choice(LEAF)); k = rng.random(); m = {'o': 'R', 'm': 'U', 'r': 'R', 'n': 'T'} if k < .62 else {'o': 'T', 'm': 'R', 'r': 'T', 'n': 'B'} if k < .84 else {}
        for j, r in enumerate(A):
            for i, c in enumerate(r):
                if c != '.': put(G, x + i - 1, y + j - 1, m.get(c, c))
                elif j and A[j - 1][i] != '.' and 0 < y + j - 1 < h and x + i - 1 < w and G[y + j - 1][x + i - 1] == 'H': put(G, x + i - 1, y + j - 1, 'B')
    return G
def moss(rng, w=30, h=18):
    G = lobes(w, h, rng, rng.choice((2, 3)), 'M', (.15, .22), (.22, .3)); H = [r[:] for r in G]
    for y in range(h):
        for x in range(w):
            if G[y][x] == 'M' and (y + 1 >= h or G[y + 1][x] == '.' or y + 2 < h and G[y + 2][x] == '.' and (x // 3) % 2): H[y][x] = 'N'
    I = [(x, y) for y in range(2, h - 3) for x in range(2, w - 4) if G[y][x] == 'M']; rng.shuffle(I)
    for x, y in I[:w // 5]:
        for j, r in enumerate(rng.choice(DASH)[:2]):
            for i, q in enumerate(r):
                if q and G[min(h - 1, y + j)][min(w - 1, x + i)] == 'M': H[y + j][x + i] = 'c' if y < h * .5 else 'N'
    return H
def twig(rng, w=30, h=16):
    """a fallen branch with its forks: lit from the upper left, its shade under it"""
    G = grid(w, h); s = rng.choice((-1, 1)); x, y = 3 if s > 0 else 3, h / 2 + s * rng.uniform(1.5, 3.5); L = w - rng.randint(7, 14); k = -s * rng.uniform(.12, .34); P = []
    for i in range(L): P.append((x + i, round(y + k * i + math.sin(i * .45) * .7)))
    for X, Y in P: put(G, X, Y, 'T')
    for X, Y in P[2:L * 2 // 3]:
        if rng.random() < .8: put(G, X, Y - 1, 'U' if rng.random() < .75 else 'T')
    for q in (.3, .55, .78)[:rng.choice((2, 3, 3))]:
        X, Y = P[int(L * q)]; u = rng.choice((-1, 1)); m = rng.randint(3, 5)
        for i in range(1, m + 1): put(G, X + i, Y + u * ((i + 1) // 2 if m > 3 else i), 'T')
    for Y in range(h - 1, 0, -1):
        for X in range(w - 1, 0, -1):
            if G[Y][X] == '.' and G[Y - 1][X - 1] in 'TU': G[Y][X] = 's'
    return G
def needles(rng, w=30, h=16):
    """dropped needles in a swept heap: short strokes that cross, thick in the middle"""
    G = grid(w, h); cx, cy = w / 2, h / 2
    for _ in range(rng.randint(11, 17)):
        x, y = cx + rng.gauss(0, w * .17), cy + rng.gauss(0, h * .15); s = rng.choice((-1, 1, 1)); m = rng.choice((3, 4, 4, 5)); c = rng.choice('RRTTHU')
        for i in range(m): put(G, round(x + i), round(y + s * i * .5), c)
    for _ in range(rng.choice((0, 1, 1, 2))): lay(G, art(CONE[rng.randrange(len(CONE))]), int(cx + rng.gauss(0, 6)), int(cy + rng.gauss(0, 2)))
    return G
CONE = [".UU.\nURTT\nTRTT\n.TT.\n..ss", ".UUR.\nURTRT\n.TTT.\n..sss"]
SHROOM = ["""
..qqq...
.qqwww..
.qwwwu..
...qu.qq
...qukqw
..kqukuk
...sss..""", """
..oo....
.oroo...
orrrrr..
..qu.oo.
..qu.rrr
.kqukqk.
..sss...""", """
.....HH..
.HH.HHRR.
HHRR.qu..
.qu..qu..
.qukkquk.
..ssss...""", """
.qq.....
qqww.qq.
.qu.qqww
.qu..qu.
kqukkquk
..ssss.."""]
# ---------------------------------------------------------------- where one ground ends in leaves on another: a square of numbers, drawn as leafy dashes that each
# have one number. A shape that fades out over it goes dash by dash, never pixel by pixel
CRUMB = ["###/###", ".##/###/##.", "####/.###", "##/##", "#####/####.", ".###/#####/.##.", "###/####/.##", "####"]
CRUMB = [[[c == '#' for c in r] for r in d.split('/')] for d in CRUMB]
def stampmap(kinds, n, rng):
    T = [bytearray(n) for _ in range(n)]
    for k in range(n * n // 5):
        d = rng.choice(kinds[k % len(kinds)]); v = rng.randrange(16); x0, y0 = rng.randrange(n), rng.randrange(n); fx = rng.random() < .5
        for j, r in enumerate(d):
            for i, c in enumerate(r[::-1] if fx else r):
                if c: T[(y0 + j) % n][(x0 + i) % n] = v
    for _ in range(3): T = scraps(T, n, n, 6)
    return T
def scraps(T, W, H, m):
    """what is smaller than m pixels goes to its neighbour"""
    seen = [bytearray(W) for _ in range(H)]
    for y in range(H):
        for x in range(W):
            if seen[y][x]: continue
            v = T[y][x]; Q = [(x, y)]; seen[y][x] = 1; i = 0; nb = {}
            while i < len(Q):
                X, Y = Q[i]; i += 1
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    a, b = (X + dx) % W, (Y + dy) % H
                    if T[b][a] == v:
                        if not seen[b][a]: seen[b][a] = 1; Q.append((a, b))
                    else: nb[T[b][a]] = nb.get(T[b][a], 0) + 1
            if len(Q) < m and nb:
                k = max(nb, key=nb.get)
                for X, Y in Q: T[Y][X] = k
    return T
MAPS = {}
def leafmap(n=256, seed=21):
    rng = random.Random(seed); A = MAPS['leaf'] = stampmap((BIG, BIG, DASH), n, rng); B = MAPS['crumb'] = stampmap((CRUMB,), n, rng)
    im = Image.new('L', (n, n * 2)); im.putdata([c * 16 + 8 for r in A + B for c in r]); im.save(f'{OUT}/g_leaf.png', optimize=True)
def slow(W, H, cx, cy, seed, turn=0):
    """a slow noise that runs on over the picture's edge: cells of about cx by cy pixels"""
    r = random.Random(seed); a, b = max(2, round(W / cx)), max(2, round(H / cy)); V = [[r.random() for _ in range(a)] for _ in range(b)]
    e = lambda t: t * t * (3 - 2 * t)
    def f(x, y):
        u = x / W * a + turn * math.sin(y / H * 2 * math.pi * 2 + seed); v = y / H * b + turn * .6 * math.sin(x / W * 2 * math.pi * 2 + seed * 2); i, j = math.floor(u), math.floor(v); p, q = e(u - i), e(v - j)
        return (V[j % b][i % a] * (1 - p) + V[j % b][(i + 1) % a] * p) * (1 - q) + (V[(j + 1) % b][i % a] * (1 - p) + V[(j + 1) % b][(i + 1) % a] * p) * q
    return f
def cut(W, H, name, pal, fn, rim, soft):
    """a picture of a few flat tones: fn(x, y, l) gives the tone, l -0.5 to 0.5 from the drawn dashes"""
    M = MAPS[rim]; T = [bytearray(fn(x, y, (M[y & 255][x & 255] / 15 - .5) * soft) for x in range(W)) for y in range(H)]; T = scraps(T, W, H, 5)
    im = Image.new('P', (W, H)); im.putpalette([c for p in pal for c in p]); im.putdata([c for r in T for c in r]); im.save(f'{OUT}/{name}.png', optimize=True)
    n = [0] * len(pal)
    for r in T:
        for c in r: n[c] += 1
    print(name, [round(100 * c / W / H, 1) for c in n], file=sys.stderr)
def islands(T, W, H, least):
    """a light patch too small to be a clearing goes: it reads as a spill"""
    S = [bytearray(W) for _ in range(H)]
    for y0 in range(H):
        for x0 in range(W):
            if S[y0][x0] or T[y0][x0] != 2: continue
            Q = [(x0, y0)]; S[y0][x0] = 1
            for x, y in Q:
                for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    X, Y = (x + a) % W, (y + b) % H
                    if not S[Y][X] and T[Y][X] == 2: S[Y][X] = 1; Q.append((X, Y))
            if 60 < len(Q) < least and W > 600:
                for x, y in Q: T[y][x] = 0
def flat(T, W, H):
    """small dark shapes that stand upright go: earth lies in level smears"""
    S = [bytearray(W) for _ in range(H)]
    for y0 in range(H):
        for x0 in range(W):
            if S[y0][x0] or T[y0][x0] not in (1, 3): continue
            Q = [(x0, y0)]; S[y0][x0] = 1
            for x, y in Q:
                for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    X, Y = x + a, y + b
                    if not S[Y % H][X % W] and T[Y % H][X % W] in (1, 3): S[Y % H][X % W] = 1; Q.append((X, Y))
            w = max(x for x, y in Q) - min(x for x, y in Q) + 1; h = max(y for x, y in Q) - min(y for x, y in Q) + 1
            if h > w * .95 and len(Q) > 12:
                for x, y in Q: T[y % H][x % W] = 0
    return T
def drawn(W, H, name, pal, fray, light, dark, deep, rng, rim=0):
    """the same, for a picture whose shapes all end alike: the shape is cut hard, then frayed into dashes. rim: a worn light place has a line of shade on its lower right side"""
    T = [bytearray(W) for _ in range(H)]; F, k = dark; V = [[F(x, y) for x in range(W)] for y in range(H)]
    for v, M in ((2, [bytearray(light[0](x, y) > light[1] for x in range(W)) for y in range(H)]), (1, [bytearray(q > k for q in r) for r in V]), (3, [bytearray(deep(x, y, q) for x, q in enumerate(r)) for y, r in enumerate(V)])):
        fray(M, W, H, rng); M = scraps(M, W, H, 5)
        for y in range(H):
            for x in range(W):
                if M[y][x]: T[y][x] = v
    islands(T, W, H, 1500)
    if rim:
        flat(T, W, H)
        N = [(x, y) for y in range(H) for x in range(W) if T[y][x] == 0 and (T[y - 1][x] == 2 or T[y - 1][x - 1] == 2 or T[y][x - 1] == 2)]
        for x, y in N: T[y][x] = 1
    im = Image.new('P', (W, H)); im.putpalette([c for p in pal for c in p]); im.putdata([c for r in T for c in r]); im.save(f'{OUT}/{name}.png', optimize=True)
    print(name, [round(100 * sum(r.count(i) for r in T) / W / H, 1) for i in range(len(pal))], file=sys.stderr)
# ---------------------------------------------------------------- gravel: a quiet bed with drawn stones in loose handfuls, each lit from the upper left
PEB = ["ab/bc", "aab/bbc/.cc", ".aa./abbc/bbcc/.cc.", "aab/bbc", ".ab/abc/.c.", "aaab/abbc/.cc.", "ab/bc/.c", ".aab./aabbc/bbbcc/.ccc."]
def gravel(n=256, seed=9):
    rng = random.Random(seed); T = [bytearray(n) for _ in range(n)]   # 0 bed, 1 a shade down, 2 a shade up, 3 stone lit, 4 stone, 5 stone shaded
    for v, m in ((1, 9), (2, 7)):
        for _ in range(m):
            M = crumble(patch(n, n, rng.randrange(n), rng.randrange(n), rng.uniform(22, 44), rng.uniform(8, 16), rng, 4), n, n, rng)
            for y in range(n):
                for x in range(n):
                    if M[y][x]: T[y][x] = v
    H = [(rng.randrange(n), rng.randrange(n), rng.uniform(5, 13)) for _ in range(46)]; done = []
    for k in range(620):
        if k < 470: a, b, r = H[k % 46]; x, y = int(a + rng.gauss(0, r)), int(b + rng.gauss(0, r * .6))
        else: x, y = rng.randrange(n), rng.randrange(n)
        p = rng.choice(PEB if k % 5 else PEB[2:3] + PEB[5:6] + PEB[7:]).split('/'); w, h = len(p[0]), len(p)
        if any(abs((x - q + n // 2) % n - n // 2) < (w + s) / 2 + 1 and abs((y - e + n // 2) % n - n // 2) < (h + t) / 2 + 1 for q, e, s, t in done): continue
        done.append((x, y, w, h))
        for j, r in enumerate(p):
            for i, c in enumerate(r):
                if c != '.': T[(y - h // 2 + j) % n][(x - w // 2 + i) % n] = {'a': 3, 'b': 4, 'c': 5}[c]
    P = GRAVEL; im = Image.new('P', (n, n)); im.putpalette([c for p in P for c in p]); im.putdata([c for r in T for c in r]); im.save(f'{OUT}/g_grit.png', optimize=True); return im
GRAVEL = [(134, 125, 110), (125, 116, 102), (142, 133, 117), (161, 151, 133), (144, 135, 121), (108, 100, 89)]
# ---------------------------------------------------------------- the low bank: broken earth under a lip of turf, with stones in it and roots out of the turf.
# Rows 0 to 19 are a bank of one step, 20 to 59 one of two
BANK = [(70, 52, 44), (96, 70, 51), (121, 90, 62), (145, 112, 79), (62, 56, 58), (92, 87, 84), (124, 117, 109), (156, 149, 136), (84, 58, 44), (138, 104, 72)]   # earth dark to lit, stone dark to lit, root and its light
CLOD = ["..22../.2333./223321/.2211./..11..", ".222./23332/22221/.111.", "..222/.23332/222321/.12211/..111.", ".23./2332/2221/.11.", "..2222../.233332./22333221/12222211/.111111.", ".22/2332/1221/.11.", ".2222./233321/222211/.1111."]
ROCKY = [".777./77666/76665/.5554", "..77../.77666/776665/666554/.5554.", ".77./7665/.554", "..777../.776666/7766665/6666554/.555544"]
def bank(n=256, seed=17):
    rng = random.Random(seed); C = MAPS['crumb']; T = []
    for h in (20, 40):
        G = [[1] * n for _ in range(h)]
        def stamp(A, x, y, lo=0):
            for j, r in enumerate(A.split('/')):
                for i, c in enumerate(r):
                    if c != '.' and lo <= y + j < h: G[y + j][(x + i) % n] = int(c)
        for y in range(h):
            for x in range(n):
                c = C[y & 255][x & 255] / 15; G[y][x] = 0 if y < 3 + c * 3.4 or y > h - 2.5 - c * 3 else 1
        H = [(rng.randrange(n), rng.uniform(h * .3, h * .72)) for _ in range(n * h // 640)]; done = []
        for k in range(n * h // 9):   # clods in groups, tallest at the foot
            a, b = rng.choice(H); x, y = int(a + rng.gauss(0, 11)) % n, int(b + rng.gauss(0, h * .2)); A = rng.choice(CLOD)
            if not 4 <= y < h - 5 or any(abs((x - p + n // 2) % n - n // 2) < 6 and abs(y - q) < 4 for p, q in done): continue
            done.append((x, y)); stamp(A, x, y, 3)
        for k in range(n * h // 1300):   # stones
            stamp(rng.choice(ROCKY), rng.randrange(n), rng.randint(5, h - 6), 3)
        for k in range(n // 22):   # roots hang out of the turf
            x = rng.randrange(n); y = 0; m = rng.randint(6, min(h - 5, 17)); s = rng.choice((-1, 1)); q = x
            while y < m:
                G[y][q % n] = 8; G[y][(q - 1) % n] = 9 if y > 3 and rng.random() < .7 else G[y][(q - 1) % n]
                if rng.random() < .4: q += s
                if rng.random() < .16: s = -s
                y += 1
        T += [bytearray(r) for r in G]
    im = Image.new('P', (n, 60)); im.putpalette([c for p in BANK for c in p]); im.putdata([c for r in T for c in r]); im.save(f'{OUT}/g_bank.png', optimize=True)
# ---------------------------------------------------------------- the sheet: rows of [name, cell w, cell h, foot x, foot y, pieces]
def sheet(seed=5):
    R = random.Random(seed); rows = []
    rows.append(('tuft', 56, 36, 28, 20, [tuft(w, h, R, dry=q) for w, h, q in ((56, 30, 0), (48, 28, 0), (56, 26, 2), (40, 24, 0), (54, 32, 2), (32, 20, 0), (46, 24, 1), (56, 28, 0), (28, 18, 0), (50, 26, 0), (38, 22, 1), (52, 34, 0), (44, 30, 0), (26, 18, 0), (56, 24, 1), (36, 26, 0), (50, 30, 0), (30, 22, 1), (54, 28, 0), (42, 22, 0), (34, 18, 0), (56, 34, 1), (24, 16, 0), (46, 28, 0))]))
    rows.append(('fan', 34, 26, 17, 21, [fan(w, h, R, q) for w, h, q in ((30, 24, 0), (24, 20, 0), (32, 22, 1), (22, 18, 0), (28, 25, 1), (34, 24, 0), (20, 17, 0), (26, 22, 1), (30, 20, 0), (24, 23, 0))]))
    rows.append(('mat', 44, 22, 22, 11, [mat(w, h, R, q) for w, h, q in ((40, 20, 0), (32, 16, 2), (44, 22, 3), (26, 14, 0), (36, 18, 0), (42, 20, 2), (30, 18, 0), (24, 12, 1))]))
    rows.append(('sprig', 22, 18, 11, 16, [sprig(w, h, R, n, dry=q) for w, h, n, q in ((18, 12, 6, 0), (14, 10, 5, 0), (20, 14, 7, 0), (12, 8, 4, 0), (18, 10, 6, 1), (16, 13, 5, 0), (20, 12, 7, 1), (10, 8, 4, 0), (14, 12, 5, 1), (18, 14, 6, 0), (12, 10, 5, 0), (16, 9, 5, 0), (20, 16, 7, 0), (14, 9, 4, 1))] + [seedheads(R) for _ in range(4)]))
    rows.append(('blades', 30, 16, 15, 9, [blades(R) for _ in range(24)]))
    rows.append(('weed', 12, 12, 6, 10, [art(s) for s in WEED]))
    rows.append(('comma', 8, 6, 4, 3, [comma(R) for _ in range(20)]))
    rows.append(('hang', 24, 15, 12, 3, [hang(R.choice((9, 12, 15, 18, 21, 23)), R) for _ in range(28)]))
    rows.append(('stand', 24, 15, 12, 11, [stand(R.choice((9, 12, 15, 18, 21, 23)), R) for _ in range(28)]))
    rows.append(('west', 13, 24, 3, 12, [side(R.choice((9, 12, 15, 18, 22)), R, True) for _ in range(24)]))
    rows.append(('east', 13, 24, 9, 12, [side(R.choice((9, 12, 15, 18, 22)), R, False) for _ in range(24)]))
    rows.append(('leaf', 7, 6, 3, 3, [art(s) for s in LEAF]))
    rows.append(('leaves', 30, 20, 15, 10, [fallen(R, n) for n in (3, 4, 6, 5, 8, 3, 7, 10)]))
    rows.append(('stones', 22, 13, 11, 7, [stones(R) for _ in range(12)]))
    rows.append(('spill', 26, 14, 13, 1, [spill(R, k=q) for q in (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 4)]))
    rows.append(('bare', 34, 18, 17, 9, [bare(w, h, R) for w, h in ((30, 15), (22, 12), (34, 17), (24, 13), (28, 14), (32, 16))]))
    rows.append(('earth', 30, 16, 15, 8, [blot(R) for _ in range(4)] + [crumbs(R) for _ in range(12)] + [straw(R) for _ in range(2)]))
    rows.append(('litter', 36, 20, 18, 10, [litter(R) for _ in range(12)]))
    rows.append(('moss', 30, 18, 15, 9, [moss(R) for _ in range(8)]))
    rows.append(('twig', 30, 16, 15, 9, [twig(R) for _ in range(9)]))
    rows.append(('needle', 30, 16, 15, 8, [needles(R) for _ in range(9)]))
    rows.append(('shroom', 10, 8, 4, 7, [art(s) for s in SHROOM]))
    W = 20 * 28; H = 0; T = {}
    rows = [(n, *r, sorted(P, key=lambda G: sum(q in 'bdl' for g in G for q in g) / max(1, sum(any(q != '.' for q in g) for g in (G if n in ('west', 'east') else zip(*G))))) if n in ('hang', 'stand', 'west', 'east') else P) for n, *r, P in rows if n not in ('mat', 'bare')]
    for n, cw, ch, ax, ay, P in rows:
        per = W // cw; T[n] = [H, cw, ch, ax, ay, len(P), per]; H += ch * -(-len(P) // per)
    im = Image.new('P', (W, H), 0); K = list(C); im.putpalette([255, 0, 255] + [c for k in K[1:] for c in C[k]])
    px = im.load()
    for n, cw, ch, ax, ay, P in rows:
        y0, *_ , per = T[n]
        for i, G in enumerate(P):
            ox = (i % per) * cw + (cw - len(G[0])) // 2; oy = y0 + (i // per) * ch + ((ch - len(G)) if n in ('sprig', 'weed', 'shroom') else (ch - len(G)) // 2 if n in ('tuft', 'fan', 'mat', 'west', 'east') else 0)
            if n in ('west',): ox = (i % per) * cw
            for y, r in enumerate(G):
                for x, c in enumerate(r):
                    if c != '.': px[ox + x, oy + y] = K.index(c)
    im.save(f'{OUT}/g_bits.png', optimize=True, transparency=0); return im, T

if __name__ == '__main__':
    R = random.Random(11)
    leafmap(); gravel(); bank()
    a, b, c, d = slow(768, 768, 128, 64, 5, .35), slow(768, 768, 48, 27, 6, .3), slow(768, 768, 110, 58, 12, .35), slow(768, 768, 40, 22, 13, .3)
    h2 = slow(768, 768, 60, 34, 14, .35)
    drawn(768, 768, 'g_grass', [(117, 135, 64), (100, 122, 70), (133, 148, 71), (88, 111, 72)], leafy, (lambda x, y: c(x, y) * .74 + d(x, y) * .26 - .3 * max(0, 1 - ((x - 700) / 50) ** 2 - ((y - 240) / 40) ** 2), .655), (lambda x, y: a(x, y) * .74 + b(x, y) * .26, .6), lambda x, y, q: q > .64 and h2(x, y) > .56, R)
    e, f, g, h3 = slow(512, 512, 46, 30, 31, .3), slow(512, 512, 17, 12, 32, .3), slow(512, 512, 56, 36, 33, .3), slow(512, 512, 26, 16, 34, .3)
    drawn(512, 512, 'g_dirt', [(178, 144, 106), (167, 134, 98), (189, 156, 118), (155, 122, 89)], clods, (lambda x, y: g(x, y) * .62 + f(x + 97, y + 41) * .38, .67), (lambda x, y: e(x, y) * .62 + f(x, y) * .38, .7), lambda x, y, q: q > .72 and h3(x, y) > .6, R, rim=1)
    m, o, q = slow(512, 512, 64, 38, 41, .35), slow(512, 512, 24, 15, 42, .3), slow(512, 512, 84, 50, 43, .35)
    def floor(x, y, l):
        u = m(x, y) * .7 + o(x, y) * .3 + l; w = q(x, y) * .72 + o(x + 60, y + 90) * .28 + l
        return 2 if u > .64 else 3 if w > .67 else 1 if u < .35 else 0
    cut(512, 512, 'g_wood', [(98, 88, 56), (84, 77, 52), (112, 94, 60), (88, 97, 54)], floor, 'leaf', .16)
    im, T = sheet(); print('T3G.S=' + str({k: v for k, v in T.items()}).replace("'", '').replace(' ', ''), im.size)
