"""The kit of everything that lies on the screen: old farm joinery. Walnut rails, iron straps, a sign painter's green board, brass pins, paper, and a lamp for whatever is chosen.
Every piece at 1x, light from the upper left. Letters: letters.py. K[name] = picture; NINE[name] = the size of its corners (left, top, right, bottom) for stretching.
    python3 kit.py <folder> [out folder for the pieces]"""
import sys, os
from PIL import Image
from letters import draw, width, TEXT, SIGN
P = dict(zip('o123456', '1f130c 3a2420 5c3a2a 80543a a2724a c2925f deb780'.split()))           # outline, walnut
P.update(zip('abcde', '142c27 204438 2d5c4a 437862 6fa286'.split()))                           # the painted green of Coyle's counter
P.update(zip('qrst', '5a3a18 97702c cfa445 f2da8a'.split()))                                   # brass
P.update(zip('ABCDE', '1d1a24 34333f 50525f 777b86 a3a8ad'.split()))                           # iron
P.update(zip('uvwxy', '8d7350 b89a6c d3b987 e6d3a6 f3e9cf'.split()))                           # paper
P.update(zip('mMNRS', '4a1f1c 7a2f2c a23a30 c4593f e08a5c'.split())); P['Q'] = '8f342c'      # barn red
P.update(zip('FGHIJ', '8a4a1c c0762a f0a040 ffcf70 fff0b4'.split()))                           # the lamp
P.update(zip('7890', '191214 231917 2e211d 3b2b24'.split()))                                   # the dark ground
P.update(zip('fhjl', '2c3f5a 466784 7fa3b8 cfe0e4'.split()))                                   # water, moon
P.update(zip('gknp', '3c4a22 6b7a34 a3b04e d6da8c'.split()))                                   # leaf, and what strength is drawn in
P.update(zip('VWXYZ', '5a2a18 96502c c87a4a e8a878 ffdcb8'.split()))                           # copper
C = {k: tuple(int(v[i:i + 2], 16) for i in (0, 2, 4)) + (255,) for k, v in P.items()}; C['.'] = (0, 0, 0, 0); C[','] = (12, 7, 5, 110); C[';'] = (12, 7, 5, 60)
K, NINE = {}, {}
def new(w, h, c='.'): return Image.new('RGBA', (w, h), C[c])
def dot(im, c, *q):
    for x, y in q:
        if 0 <= x < im.width and 0 <= y < im.height: im.putpixel((x, y), C[c])
def h(im, c, x, y, n): dot(im, c, *[(x + i, y) for i in range(n)])
def v(im, c, x, y, n): dot(im, c, *[(x, y + i) for i in range(n)])
def box(im, c, x, y, w, hh):
    for j in range(hh): h(im, c, x, y + j, w)
def grid(s):
    r = s.strip('\n').split('\n'); w = max(map(len, r)); im = new(w, len(r))
    for y, l in enumerate(r):
        for x, ch in enumerate(l):
            if ch in C: im.putpixel((x, y), C[ch])
    return im
def nine(name, w, hh):
    """a piece stretched to w x h: corners as drawn, the sides and the middle repeated"""
    s = K[name]; l, t, r, b = NINE[name]; o = new(w, hh); W, H = s.size
    def lay(sx, sy, sw, sh, x, y, ww, h2):
        if min(sw, sh, ww, h2) <= 0: return
        p = s.crop((sx, sy, sx + sw, sy + sh))
        for j in range(0, h2, sh):
            for i in range(0, ww, sw): o.paste(p.crop((0, 0, min(sw, ww - i), min(sh, h2 - j))), (x + i, y + j))
    lay(l, t, W - l - r, H - t - b, l, t, w - l - r, hh - t - b)
    lay(l, 0, W - l - r, t, l, 0, w - l - r, t); lay(l, H - b, W - l - r, b, l, hh - b, w - l - r, b)
    lay(0, t, l, H - t - b, 0, t, l, hh - t - b); lay(W - r, t, r, H - t - b, w - r, t, r, hh - t - b)
    for sx, sy, sw, sh, x, y in [(0, 0, l, t, 0, 0), (W - r, 0, r, t, w - r, 0), (0, H - b, l, b, 0, hh - b), (W - r, H - b, r, b, w - r, hh - b)]: lay(sx, sy, sw, sh, x, y, sw, sh)
    return o

# ---------------------------------------------------------------- the large panel: four rails, four iron straps
def strap(im, cells, nails, rust=()):
    cells = set(cells)
    for x, y in cells:
        up, le, dn, ri = (x, y - 1) in cells, (x - 1, y) in cells, (x, y + 1) in cells, (x + 1, y) in cells
        dot(im, 'A' if not dn or not ri else 'D' if not up or not le else 'C', (x, y))
    for x, y in cells:   # the shadow it lays on the wood
        for q in ((x + 1, y + 1),):
            if q not in cells and im.getpixel(q)[:3] in (C['3'][:3], C['4'][:3], C['2'][:3]): dot(im, '1', q)
    for x, y in nails: dot(im, 'B', (x, y + 1), (x + 1, y + 1), (x + 1, y)); dot(im, 'E', (x, y))
    dot(im, 'M', *rust[:len(rust) // 2 + 1]); dot(im, 'F', *rust[len(rust) // 2 + 1:])
def grain(put, n, seed, rows, lo=30, hi=None):
    """the wood's own marks along a rail: long and short by turns, never the same step twice. put(c, at, across, length)"""
    import random
    r = random.Random(seed); at, last, hi = lo + r.randrange(9), None, hi or n - 30
    while at < hi - 8:
        row, c = r.choice([q for q in rows if q[0] != last]); last = row; l = min(r.choice((3, 5, 6, 9, 13, 18, 24)), hi - at); put(c, at, row, l); at += l + r.choice((4, 7, 11, 17, 26, 38))
def panel():
    n = 480; im = new(n, n, '9')
    top, left, bot, right = 'o5433322o', 'o4433321o', 'o5433322o', 'o4333322o'
    for i, c in enumerate(left): v(im, c, i, 0, n)
    for i, c in enumerate(right): v(im, c, n - 9 + i, 0, n)
    for i, c in enumerate(top): h(im, c, i if c == 'o' and i == 8 else 0, i, n - (16 if c == 'o' and i == 8 else 0))
    for i, c in enumerate(bot): h(im, c, 8 if i == 0 else 0, n - 9 + i, n - (16 if i == 0 else 0))
    v(im, 'o', 0, 0, n); v(im, 'o', n - 1, 0, n); h(im, 'o', 0, 0, n); h(im, 'o', 0, n - 1, n)
    v(im, '5', 1, 1, 7); v(im, '1', n - 2, 1, 7); v(im, '4', 1, n - 8, 7); v(im, '1', n - 2, n - 8, 7)
    h(im, '7', 9, 9, n - 18); h(im, '8', 9, 10, n - 18); v(im, '7', 9, 9, n - 18); v(im, '8', 10, 10, n - 19); h(im, '0', 11, n - 10, n - 21); v(im, '0', n - 10, 11, n - 21)
    W = [(2, '4'), (3, '2'), (4, '2'), (5, '4'), (5, '2')]
    grain(lambda c, p, q, l: h(im, c, p, q, l), n, 3, W); grain(lambda c, p, q, l: h(im, c, p, n - 9 + q, l), n, 11, W)
    grain(lambda c, p, q, l: v(im, c, q, p, l), n, 5, W); grain(lambda c, p, q, l: v(im, c, n - 9 + q, p, l), n, 8, W)
    for x, y in ((143, 4), (331, n - 5)): dot(im, '1', (x, y), (x + 1, y), (x, y + 1)); dot(im, '2', (x - 1, y), (x + 2, y), (x - 1, y + 1), (x + 1, y - 1), (x, y - 1))      # two knots
    dot(im, '1', (4, 205), (4, 206), (5, 206)); dot(im, '2', (4, 204), (5, 205), (4, 207))
    L = lambda a, b, fx, fy: [(n - 1 - x if fx else x, n - 1 - y if fy else y) for x, y in {(x, y) for x in range(2, a) for y in range(2, 8)} | {(x, y) for x in range(2, 8) for y in range(2, b)}
                              if (x, y) not in ((a - 1, 2), (a - 1, 7), (2, b - 1), (7, b - 1))]
    strap(im, L(24, 21, 0, 0), [(4, 4), (18, 4), (4, 15)], ((13, 6), (12, 6), (14, 5)))
    strap(im, L(22, 25, 1, 0), [(n - 6, 4), (n - 19, 4), (n - 6, 19)], ((n - 4, 12), (n - 4, 13), (n - 5, 13)))
    strap(im, L(22, 22, 0, 1), [(4, n - 6), (16, n - 6), (4, n - 18)], ((6, n - 11), (6, n - 10), (5, n - 11), (6, n - 9)))
    strap(im, L(24, 22, 1, 1), [(n - 6, n - 6), (n - 19, n - 6), (n - 6, n - 17)], ((n - 12, n - 4), (n - 13, n - 4), (n - 11, n - 5)))
    return im
K['panel'] = panel(); NINE['panel'] = (28, 28, 28, 28)

# ---------------------------------------------------------------- the small panel (bars, clock, cards, words over a head): a plain board edge with two pegs
def small(g='9', g2='7'):
    n = 160; im = new(n, n, g); W = 'o5332o'
    for i, c in enumerate(W): h(im, c, 0, i, n)
    for i, c in enumerate('o4332o'): v(im, c, i, i if i < 1 else 1, n)
    for i, c in enumerate('o43321o'[1:]): v(im, c, n - 6 + i, 1, n) if i else v(im, 'o', n - 6, 5, n - 10)
    for i, c in enumerate('o43321o'[1:]): h(im, c, 1, n - 6 + i, n - 2) if i else h(im, 'o', 5, n - 6, n - 10)
    for q in ((0, 0), (n - 1, 0), (0, n - 1), (n - 1, n - 1)): dot(im, '.', q)
    v(im, 'o', 0, 1, n - 2); v(im, 'o', n - 1, 1, n - 2); h(im, 'o', 1, 0, n - 2); h(im, 'o', 1, n - 1, n - 2)
    h(im, g2, 6, 6, n - 12); v(im, g2, 6, 6, n - 12)
    for x, y in ((2, 2), (n - 4, n - 4)): dot(im, '6', (x, y)); dot(im, '1', (x + 1, y + 1)); dot(im, '4', (x + 1, y), (x, y + 1))
    R = [(2, '4'), (3, '2'), (2, '2')]; grain(lambda c, p, q, l: h(im, c, p, q, l), n, 21, R, 13, n - 13); grain(lambda c, p, q, l: h(im, c, p, n - 6 + q, l), n, 22, R, 13, n - 13); grain(lambda c, p, q, l: v(im, c, q, p, l), n, 23, R, 13, n - 13); grain(lambda c, p, q, l: v(im, c, n - 6 + q, p, l), n, 24, R, 13, n - 13)
    return im
K['panel_small'] = small(); NINE['panel_small'] = (12, 12, 12, 12)
def card(a, b, c, d, e):
    """a tray let into the panel: dark at the top and left, a lit lip below"""
    im = new(24, 24, a); h(im, b, 0, 0, 24); v(im, b, 0, 0, 24); h(im, c, 1, 1, 22); v(im, c, 1, 1, 22); h(im, d, 0, 23, 24); v(im, d, 23, 0, 24)
    for q in ((0, 0), (23, 0), (0, 23), (23, 23)): dot(im, e, q)
    return im
K['tray'] = card('8', 'o', '7', '0', '9'); NINE['tray'] = (6, 6, 6, 6)

# ---------------------------------------------------------------- the title plate: a painted board hung on two hooks over the top rail
def plate(green=True):
    w, hh = 96, 40; im = new(w, hh); a, b, c, d, e = 'abcde' if green else '12345'
    box(im, 'o', 2, 6, w - 4, hh - 8); box(im, c, 3, 7, w - 6, hh - 10); h(im, e, 3, 7, w - 6); h(im, d, 3, 8, w - 6); v(im, d, 3, 8, hh - 12)
    h(im, b, 3, hh - 5, w - 6); h(im, a, 3, hh - 4, w - 6); v(im, b, w - 4, 8, hh - 12)
    for q in ((2, 6), (w - 3, 6), (2, hh - 3), (w - 3, hh - 3)): dot(im, '.', q)
    h(im, ',', 4, hh - 2, w - 6); h(im, ';', 5, hh - 1, w - 7)
    h(im, 's', 8, 10, w - 16); h(im, 'r', 8, hh - 8, w - 16); v(im, 's', 7, 11, hh - 19); v(im, 'r', w - 8, 11, hh - 19)          # the painter's thin line
    dot(im, 'r', (8, 10), (w - 9, 10)); dot(im, c, (7, 10), (w - 8, 10), (7, hh - 8), (w - 8, hh - 8))
    h(im, b, w - 25, hh - 6, 11); h(im, d, 12, hh - 6, 7); dot(im, '3', (3, 24), (3, 25), (4, 25), (w - 9, 7), (w - 10, 7), (w - 9, 8))     # where the paint has gone
    for x in (14, w - 17):   # the hooks
        v(im, 'B', x + 1, 0, 9); v(im, 'D', x, 0, 9); v(im, 'A', x + 2, 1, 8); dot(im, 'E', (x, 1), (x, 2)); h(im, 'A', x, 9, 3); dot(im, 'C', (x, 8), (x + 1, 8))
    return im
K['title'] = plate(); NINE['title'] = (26, 12, 26, 12); K['name'] = plate(False); NINE['name'] = (26, 12, 26, 12)

# ---------------------------------------------------------------- tabs: cards standing behind the rail; the chosen one is pulled up into the light
def tab(on):
    w, hh = 40, 40; im = new(w, hh); y = 0 if on else 4; g, l, s, d = ('x', 'y', 'w', 'v') if on else ('2', '3', '1', '1')
    box(im, 'o', 0, y + 2, w, hh - y); box(im, 'o', 2, y, w - 4, 3); box(im, g, 1, y + 2, w - 2, hh); box(im, g, 3, y + 1, w - 6, 2)
    h(im, l, 3, y + 1, w - 6); dot(im, l, (2, y + 2), (1, y + 3)); v(im, l, 1, y + 3, hh); v(im, s, w - 2, y + 3, hh); dot(im, s, (w - 3, y + 2)); dot(im, 'o', (1, y + 1), (w - 2, y + 1)); dot(im, g, (2, y + 3))
    if not on: h(im, 'o', 0, hh - 1, w); h(im, '1', 1, hh - 2, w - 2); h(im, '1', 1, hh - 3, w - 2)
    return im
K['tab_on'], K['tab'] = tab(1), tab(0); NINE['tab'] = NINE['tab_on'] = (6, 10, 6, 6)

# ---------------------------------------------------------------- buttons: a block of wood; the red one that does the thing (one a window); iron to close; lit = chosen
TONE = {'button': (('3', '5', '4', '2', '1'), ('4', '6', '5', '3', '2'), ('2', '1', '1', '2', '3')), 'go': (('Q', 'R', 'N', 'M', 'm'), ('N', 'S', 'R', 'M', 'm'), ('M', 'm', 'm', 'M', 'N')),
        'iron': (('B', 'D', 'C', 'A', '0'), ('C', 'E', 'D', 'B', 'A'), ('A', '0', '0', 'A', 'B')), 'lit': (('3', 'I', 'H', 'G', 'F'), ('3', 'J', 'I', 'H', 'G'), ('2', 'F', 'F', '2', 'H'))}
def button(kind, st, cut=0):
    """st: 0 at rest, 1 the pointer is over it, 2 pressed, 3 not now. cut: which of the three pieces of wood; its marks stay in the rim, three rows from the edge at most"""
    import random
    w, hh = 96, 40; im = new(w, hh); g, l1, l2, s1, s2 = TONE[kind][st] if st < 3 else ('0', '1', '1', '9', '8'); y = 2 if st == 2 else 0; r = random.Random(cut * 7 + 2)
    box(im, 'o', 1, y, w - 2, hh - y); box(im, 'o', 0, y + 1, w, hh - y - 2); box(im, g, 1, y + 1, w - 2, hh - y - 2)
    if st == 2: h(im, l1, 1, y + 1, w - 2); h(im, l2, 1, y + 2, w - 2); v(im, l1, 1, y + 1, hh - y - 2); h(im, s2, 2, hh - 2, w - 3); return im
    h(im, l1, 2, 1, w - 4); h(im, l2, 1, 2, w - 2); v(im, l2, 1, 2, hh - 6); v(im, s1, w - 2, 3, hh - 7); box(im, s1, 1, hh - 5, w - 2, 2); box(im, s2, 1, hh - 3, w - 2, 2)
    if kind == 'lit': v(im, l1, 1, 2, hh - 6); v(im, s1, w - 2, 3, hh - 7); box(im, '1', 1, hh - 3, w - 2, 2); return im
    if st < 3 and kind != 'iron':
        for row, c in ((2, l1), (3, l2), (hh - 6, s1), (hh - 4, s2)):     # the grain where the block was planed: the lit edge and the shaded one grow and shrink by a row
            x = 7 + r.randrange(20)
            while x < w - 12: n = r.choice((4, 7, 11, 16)); h(im, c, x, row, min(n, w - 8 - x)); x += n + r.choice((9, 14, 23, 31))
    return im
for k in ('button', 'go', 'iron', 'lit'):
    for i, s_ in enumerate(('', '_over', '_down', '_off')):
        for cut in range(3 if k in ('button', 'go') and i < 2 else 1): n_ = k + s_ + ('' if not cut else str(cut + 1)); K[n_] = button(k, i, cut); NINE[n_] = (6, 6, 6, 8)
def wide(over=0):
    """for the thumb: the same red wood, standing as high as the stick's knob"""
    n = 64; im = new(n, n); g, l1, l2, s1, s2 = TONE['go'][over]
    box(im, 'o', 2, 0, n - 4, n); box(im, 'o', 1, 1, n - 2, n - 2); box(im, 'o', 0, 2, n, n - 4); box(im, s2, 1, 2, n - 2, n - 4); box(im, s2, 2, 1, n - 4, n - 2); box(im, s1, 1, 2, n - 2, n - 9); h(im, s1, 2, 1, n - 4)
    box(im, g, 3, 3, n - 6, n - 13); h(im, l2, 3, 1, n - 6); h(im, l1, 3, 2, n - 6); h(im, l1, 2, 3, n - 4); v(im, l2, 1, 3, n - 12); v(im, l1, 2, 3, n - 13); h(im, s2, 2, n - 8, n - 4); h(im, l2, 8, 4, 22); h(im, l2, 38, 4, 9)
    h(im, s1, 4, n - 10, n - 8); h(im, 'o', 2, n - 7, n - 4); h(im, s1, 2, n - 6, n - 4); h(im, s2, 9, n - 6, 13); h(im, s2, 40, n - 6, 8); return im
K['act'], K['act_down'] = wide(), wide(1); NINE['act'] = NINE['act_down'] = (10, 10, 10, 12)

# ---------------------------------------------------------------- slots: 44 px, a 32 px picture in the middle
def slot(st):
    n = 44; im = new(n, n)
    if st == 'empty':
        box(im, 'o', 1, 0, n - 2, n); box(im, 'o', 0, 1, n, n - 2); box(im, '8', 1, 1, n - 2, n - 2); h(im, '7', 1, 1, n - 2); v(im, '7', 1, 1, n - 2); h(im, '7', 2, 2, n - 3); h(im, '0', 1, n - 2, n - 2); v(im, '0', n - 2, 2, n - 3); return im
    lit = st == 'on'; F1, F2, F3 = ('I', 'H', 'G') if lit else ('5', '3', '2'); g, gl, gs = ('y', 'J', 'x') if lit else ('w', 'x', 'v')
    box(im, 'o', 1, 0, n - 2, n); box(im, 'o', 0, 1, n, n - 2); box(im, F2, 1, 1, n - 2, n - 2); h(im, F1, 1, 1, n - 2); v(im, F1, 1, 1, n - 2); h(im, F3, 1, n - 2, n - 2); v(im, F3, n - 2, 1, n - 2)
    a = 4 if lit else 3; box(im, 'o', a, a, n - 2 * a, n - 2 * a); box(im, g, a + 1, a + 1, n - 2 * a - 2, n - 2 * a - 2)
    h(im, gs, a + 1, a + 1, n - 2 * a - 2); v(im, gs, a + 1, a + 1, n - 2 * a - 2)
    if not lit: h(im, gl, 6, n - 5, n - 11); v(im, gl, n - 5, 6, n - 11); h(im, 'v', 27, 9, 6); h(im, 'x', 9, 33, 8); dot(im, 'v', (33, 30), (34, 30), (34, 31), (8, 14))
    else: box(im, F2, 2, 2, 2, n - 4); h(im, F2, 2, 2, n - 4); h(im, F2, 2, n - 4, n - 4); dot(im, 'J', (1, 1), (2, 1), (1, 2), (3, 1)); h(im, 'J', a + 2, n - a - 2, n - 2 * a - 4)
    if st == 'locked':   # nailed shut: two boards across a dark hole
        box(im, '7', 4, 4, n - 8, n - 8)
        for y0, sl, c in ((9, 3, 0), (25, -4, 1)):
            for x in range(1, n - 1):
                y = y0 + (x * sl) // n
                for k, t in enumerate(('o', '4', '3', '2', '2', '2', '2', '1', 'o')): dot(im, t, (x, y + k))
            for x in (1, n - 2): v(im, 'o', x, y0 + (x * sl) // n, 9)
            h(im, '1', 12 + 5 * c, y0 + (14 * sl) // n + 4, 9); h(im, '3', 24, y0 + (26 * sl) // n + 3, 6)
            for x in (5, n - 7): y = y0 + (x * sl) // n + 3; dot(im, 'D', (x, y)); dot(im, 'B', (x + 1, y), (x, y + 1)); dot(im, 'o', (x + 1, y + 1))
        dot(im, '7', (20, 9), (21, 9), (20, 10)); dot(im, 'o', (19, 9), (22, 10), (21, 10))
    return im
for s in ('rest', 'on', 'empty', 'locked'): K['slot_' + s] = slot(s); NINE['slot_' + s] = (8, 8, 8, 8)
K['slot'] = K.pop('slot_rest'); NINE['slot'] = NINE.pop('slot_rest')

# ---------------------------------------------------------------- bars: a glass tube in an iron trough, the cap at its head
def bar(w, k, f):
    """k: which (red the body, straw the strength, lamp the oil, blue the water). f: how full, 0 to 1"""
    im = new(w, 14); a, b, c, d = {'red': 'mNRS', 'straw': 'gknp', 'lamp': 'FGHI', 'blue': 'fhjl', 'fear': '7BCE'}[k]
    box(im, 'o', 1, 0, w - 2, 14); box(im, 'o', 0, 1, w, 12); h(im, 'D', 1, 1, w - 2); v(im, 'D', 1, 1, 12); box(im, 'C', 2, 2, w - 4, 10); h(im, 'B', 1, 12, w - 2); v(im, 'B', w - 2, 2, 11)
    box(im, 'o', 3, 3, w - 6, 8); box(im, '8', 4, 4, w - 8, 6); h(im, '7', 4, 4, w - 8); n = max(0, round((w - 8) * f))
    if n: box(im, b, 4, 4, n, 6); h(im, d, 4, 5, n); h(im, c, 4, 6, n); h(im, c, 4, 4, n); h(im, a, 4, 9, n); v(im, d, 3 + n, 4, 5) if f < 1 else None
    dot(im, 'E', (2, 1), (3, 1)); return im
for k, f in (('red', .8), ('straw', .55), ('lamp', .35), ('blue', .65)): K['bar_' + k] = bar(96, k, f)

# ---------------------------------------------------------------- scroll, tick, slider
def scroll():
    im = new(14, 64); box(im, 'o', 3, 0, 8, 64); box(im, '7', 4, 1, 6, 62); v(im, '0', 9, 1, 62)
    box(im, 'o', 1, 12, 12, 26); box(im, '3', 2, 13, 10, 24); h(im, '5', 2, 13, 10); v(im, '4', 2, 13, 24); v(im, '2', 11, 14, 23); h(im, '1', 2, 36, 10); h(im, '2', 3, 35, 8)
    for y in (21, 24, 27): h(im, '1', 4, y, 6); h(im, '5', 4, y + 1, 6)
    return im
K['scroll'] = scroll()
def tick(on):
    im = new(22, 22); box(im, 'o', 1, 0, 20, 22); box(im, 'o', 0, 1, 22, 20); box(im, '3', 1, 1, 20, 20); h(im, '5', 1, 1, 20); v(im, '4', 1, 1, 20); h(im, '2', 1, 20, 20); v(im, '2', 20, 2, 19)
    box(im, 'o', 4, 4, 14, 14); box(im, 'w' if on else '8', 5, 5, 12, 12); h(im, 'v' if on else '7', 5, 5, 12); v(im, 'v' if on else '7', 5, 5, 12)
    if on:   # a carpenter's pencil: two thick, inside the box
        for x, y in ((6, 11), (7, 12), (8, 13), (9, 14), (10, 13), (11, 12), (12, 10), (13, 9), (14, 7), (15, 6)): dot(im, 'M', (x, y), (x, y + 1)); dot(im, 'N', (x, y - 1), (x, y))
    return im
K['tick'], K['tick_on'] = tick(0), tick(1)
def slider(w, f):
    im = new(w, 22); box(im, 'o', 0, 8, w, 6); h(im, 'D', 1, 9, w - 2); h(im, 'C', 1, 10, w - 2); h(im, 'B', 1, 11, w - 2); h(im, 'A', 1, 12, w - 2); n = int((w - 14) * f)
    h(im, 'I', 1, 9, n); h(im, 'H', 1, 10, n); h(im, 'G', 1, 11, n); h(im, 'F', 1, 12, n)
    for i in range(5): v(im, 'o', 6 + (w - 13) * i // 4, 15, 3)
    x = n; box(im, 'o', x + 1, 1, 12, 20); box(im, 'o', x, 3, 14, 16); box(im, '3', x + 1, 3, 12, 16); box(im, '3', x + 2, 2, 10, 18); h(im, '6', x + 2, 2, 10); v(im, '5', x + 1, 3, 15); v(im, '1', x + 12, 4, 15); h(im, '1', x + 2, 19, 10); h(im, '2', x + 2, 18, 10); v(im, 'o', x + 6, 6, 9); v(im, '5', x + 7, 6, 9)
    return im
K['slider'] = slider(110, .6)

# ---------------------------------------------------------------- marks on small blocks: close, arrows, more and less
MARK = {'close': ['##....##', '###..###', '.######.', '..####..', '..####..', '.######.', '###..###', '##....##'], 'left': ['....##..', '...###..', '..####..', '.#####..', '.#####..', '..####..', '...###..', '....##..'],
        'right': ['..##....', '..###...', '..####..', '..#####.', '..#####.', '..####..', '..###...', '..##....'], 'up': ['........', '...##...', '..####..', '.######.', '########', '########', '........', '........'],
        'down': ['........', '........', '########', '########', '.######.', '..####..', '...##...', '........'], 'more': ['...##...', '...##...', '...##...', '########', '########', '...##...', '...##...', '...##...'], 'less': ['........'] * 3 + ['########'] * 2 + ['........'] * 3}
def mark(k, n=28):
    """a mark on a block of n px (28 for the mouse, 44 for a thumb)"""
    im = nine('iron' if k == 'close' else 'button', n, n); o = n // 2 - 4
    for dx, dy, c in ((1, 1, 'o' if k == 'close' else '1'), (0, 0, 'y')):
        for j, r in enumerate(MARK[k]): dot(im, c, *[(o + i + dx, o - 1 + j + dy) for i, q in enumerate(r) if q == '#'])
    return im
for k in MARK: K[k] = mark(k)

# ---------------------------------------------------------------- a key to press; a page of a letter
def key(s):
    w = max(24, width(s) + 14); im = new(w, 26); box(im, 'o', 1, 0, w - 2, 26); box(im, 'o', 0, 1, w, 24); box(im, 'v', 1, 1, w - 2, 24); box(im, 'u', 1, 21, w - 2, 4); h(im, '3', 1, 24, w - 2)
    box(im, 'x', 3, 2, w - 6, 17); h(im, 'y', 3, 2, w - 6); v(im, 'y', 3, 2, 16); h(im, 'w', 3, 18, w - 6); v(im, 'w', w - 4, 3, 16); h(im, 'u', 2, 20, w - 4); dot(im, 'x', (2, 3), (2, 4), (2, 5)); draw(im, (w - width(s)) // 2, 5, s, C['1']); return im
for s in ('E', 'Esc', 'Space'): K['key_' + s] = key(s)
def sheet():
    n = 128; im = new(n, n)
    for y in range(n):
        for x in range(n): dot(im, 'x', (x, y))
    # the edge: never straight for long. (depth of the bite at each place along the side)
    E = [0] * 20 + [1] * 14 + [0] * 9 + [1] * 5 + [2] * 3 + [1] * 12 + [0] * 26 + [1] * 17 + [0] * 22
    for i in range(n):
        a, b, c, d = E[i], E[(i + 37) % n], E[(i * 1 + 71) % n], E[(i + 97) % n]
        for k in range(a): dot(im, '.', (i, k))
        for k in range(b): dot(im, '.', (i, n - 1 - k))
        for k in range(c): dot(im, '.', (k, i))
        for k in range(d): dot(im, '.', (n - 1 - k, i))
        dot(im, 'y', (i, a + 1)); dot(im, 'y', (c + 1, i)); dot(im, 'w', (i, n - 2 - b), (i, n - 3 - b)); dot(im, 'w', (n - 2 - d, i))
        dot(im, 'u', (i, a)); dot(im, 'u', (i, n - 1 - b)); dot(im, 'u', (c, i)); dot(im, 'u', (n - 1 - d, i))
    for x, y, l in ((40, 5, 14), (70, 122, 18), (52, 4, 6)): h(im, 'w', x, y, l)
    for i in range(18):      # the corner somebody turned down, lower right
        h(im, '.', n - 18 + i, n - 1 - i, 18 - i)
    for i in range(17): h(im, 'v', n - 18, n - 18 + i, 17 - i); dot(im, 'u', (n - 2 - i, n - 18 + i)); dot(im, 'w', (n - 18, n - 18 + i), (n - 18 + i, n - 18))
    dot(im, 'u', *[(n - 19, n - 18 + i) for i in range(17)]); dot(im, 'u', *[(n - 18 + i, n - 19) for i in range(17)])
    for y, l in enumerate((3, 5, 4, 2)): h(im, '.', 0, y, l)                         # and the one that tore, upper left
    dot(im, 'u', (3, 0), (4, 0), (5, 1), (4, 2), (3, 2), (2, 3), (1, 4), (0, 4)); dot(im, 'w', (4, 3), (5, 3), (3, 4), (2, 5), (1, 5))
    for x, y in ((6, 108), (7, 106), (9, 105), (12, 105), (15, 106), (17, 109), (18, 112), (17, 116), (14, 118), (11, 119)): dot(im, 'w', (x, y), (x + 1, y), (x, y + 1))      # where a cup stood
    return im
K['sheet'] = sheet(); NINE['sheet'] = (24, 24, 24, 24)
def fold(w):
    im = new(w, 3); h(im, 'w', 0, 0, w); h(im, 'v', 0, 1, w); h(im, 'y', 0, 2, w); return im
K['fold'] = fold(96)

# ---------------------------------------------------------------- a counter's shelf, a paper tag on a thread, the stick for a thumb
def shelf():
    w = 160; im = new(w, 16); h(im, 'o', 0, 0, w); h(im, '6', 0, 1, w); h(im, '5', 0, 2, w); h(im, '4', 0, 3, w); h(im, 'o', 0, 4, w); box(im, '3', 0, 5, w, 4); h(im, '4', 0, 5, w); h(im, '2', 0, 8, w); h(im, 'o', 0, 9, w); h(im, '7', 0, 10, w); h(im, '7', 0, 11, w); h(im, '8', 0, 12, w); h(im, '8', 0, 13, w)
    for x, y, l in ((12, 3, 16), (50, 2, 9), (88, 3, 24), (130, 2, 12), (20, 6, 8), (66, 7, 14), (108, 6, 10), (140, 7, 9)): h(im, '4' if y == 2 else '3' if y == 3 else '2', x, y, l)
    return im
K['shelf'] = shelf()
def tag(s, bad=False, L=TEXT):
    b = 4 if L is SIGN else 0; w = width(s, L) + 23; im = new(w, 20 + b); box(im, 'o', 1, 4, w - 2, 16 + b); box(im, 'o', 0, 5, w, 14 + b); box(im, 'x', 1, 5, w - 2, 14 + b); h(im, 'y', 1, 5, w - 2); h(im, 'v', 1, 18 + b, w - 2); v(im, 'w', w - 2, 6, 12 + b); v(im, 'w', w // 2, 0, 5); dot(im, 'o', (w // 2, 5), (w // 2, 6)); draw(im, 17, 7, s, C['N' if bad else '1'], L)
    for y, r in enumerate(('..ooo..', '.ottso.', 'otssrqo', 'ossrsqo', 'osrssqo', '.osrqo.', '..ooo..')): [dot(im, q, (5 + x, 8 + b // 2 + y)) for x, q in enumerate(r) if q != '.']
    return im
def stick():
    n = 116; im = new(n, n); r = n / 2 - .5
    for y in range(n):
        for x in range(n):
            d = ((x - r) ** 2 + (y - r) ** 2) ** .5; s = (x - r) + (y - r)
            if d < 57.5: im.putpixel((x, y), C['o'] if d > 56.4 else C['D' if s < -30 else 'C' if s < 34 else 'B'] if d > 53.4 else C['o'] if d > 52.4 else (25, 18, 20, 120) if d > 49 else (25, 18, 20, 84))
    for t, (x, y) in {'up': (54, 10), 'down': (54, 98), 'left': (10, 54), 'right': (98, 54)}.items():
        for j, q in enumerate(MARK[t]): dot(im, 'v', *[(x + i, y + j) for i, c in enumerate(q) if c == '#'])
    return im
def knob():
    n = 52; im = new(n, n); r = n / 2 - .5
    for y in range(n):
        for x in range(n):
            d = ((x - r) ** 2 + (y - r) ** 2) ** .5; s = (x - r) + (y - r); e = ((x - r + 7) ** 2 + (y - r + 8) ** 2) ** .5
            if d < 25.6: dot(im, 'o' if d > 24.4 else ('5' if s < -20 else '4' if s < 4 else '2' if s < 24 else '1') if d > 22 else '5' if e < 8 else '4' if e < 16 else '3' if e < 27 else '2', (x, y))
    for x, y, l in ((14, 30, 12), (22, 36, 9), (28, 18, 7)): h(im, '2', x, y, l)
    return im
K['stick'], K['knob'] = stick(), knob()
