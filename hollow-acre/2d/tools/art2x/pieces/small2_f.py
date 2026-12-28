"""small2_f.py: lamps, bell, chimes, candles, rattle, what hangs at a window or over a glass. The tall ones take a height, so the list shows the very same thing on a shorter stem"""
from base2 import *


def lantern(c, x, y, lit=False):
    """four panes under a copper roof, 23 high; x its middle, y its ring"""
    c.on(ell(c.w, c.h, x, y + 1.5, 2.6, 2.4) & ~ell(c.w, c.h, x, y + 1.5, 1, .9), OUT); j = P(c, [(x - 7, y + 9), (x - 3, y + 3), (x + 3, y + 3), (x + 7, y + 9)], COP[2]); c.r(x - 3, y + 4, x, y + 5, COP[4], j); c.r(x - 5, y + 7, x - 1, y + 8, COP[3], j); c.r(x + 4, y + 7, x + 6, y + 8, COP[1], j)
    k = poly(c.w, c.h, [(x - 6, y + 9), (x + 6, y + 9), (x + 5, y + 20), (x - 5, y + 20)]); c.on(k, OUT); i = k & ~edge(k); c.on(i, '#ffd078' if lit else BL5[2]); c.on(i & (grid(c.w, c.h)[1] < x - 1), '#ffe6a4' if lit else BL5[4])
    c.r(x - 1, y + 15, x + 1, y + 19, CRM[3]); (c.r(x - 1, y + 12, x + 1, y + 14, '#fffbe8'), c.px(x, y + 11, '#fffbe8')) if lit else c.px(x, y + 14, OUT)
    c.r(x - 3, y + 10, x - 3, y + 19, IRN[1], i); c.r(x + 3, y + 10, x + 3, y + 19, IRN[1], i); bx(c, x - 6, y + 19, x + 6, y + 22, COP, 2)


def oillamp(lit=False):
    """the lamp on its little three-legged table, a doily under it. Canvas 38 x 66, foot (19, 60)"""
    c = Cv(38, 66); [bar(c, a, b, 2, WAL[3], WAL[4], WAL[2]) for (a, b) in (((17, 48), (8, 60)), ((21, 48), (29, 60)), ((18, 49), (18, 62)))]; turned(c, 19, 40, 52, 3, WAL, [(40, 2), (43, 1), (47, 3), (52, 1)])
    c.on(ell(38, 66, 19, 38.5, 15, 5), OUT); c.on(ell(38, 66, 19, 38.5, 14, 4), WAL[2]); c.on(ell(38, 66, 19, 37, 14, 4), WAL[4]); c.on(ell(38, 66, 19, 37, 9, 2.4), CRM[4]); oil(c, 19, 38, lit); return c


def walllamp(lit=False):
    c = Cv(24, 32); bx(c, 1, 4, 5, 22, IRN, 3); c.px(3, 7, IRN[5]); c.px(3, 19, IRN[5]); bar(c, (5, 5), (15, 5), 1, IRN[3], IRN[4]); bar(c, (5, 14), (11, 7), 1, IRN[3]); disc(c, 17, 5, 1, 1, IRN[4]); lantern(c, 15, 6, lit); return c


def post(H=92, lit=False):
    """an oak post in a ring of field stones, the lantern on an iron arm. foot (11, H-4)"""
    c = Cv(34, H); s = H < 50; x = 5 if s else 7; bx(c, x, 2, x + (5 if s else 6), H - 4, OAK, 3, 0 if s else 6, v=1); c.r(x - 1, 1, x + (6 if s else 7), 4, OUT); c.r(x, 2, x + (5 if s else 6), 3, IRN[3]); bar(c, (x + 6, 5), (24, 5), 1, IRN[3], IRN[5]); bar(c, (x + 6, 14), (17, 7), 1, IRN[3]); lantern(c, 23, 6, lit)
    [ov(c, a, H - 4 - b, 4, 3, STN, 3) for (a, b) in (((3.5, 0), (13, 0), (8, 1)) if s else ((4, 0), (17, 1), (10, 2), (12, -1)))]
    if not s: c.r(x + 1, 40, x + 5, 42, IRN[2]); c.r(x + 1, 40, x + 5, 40, IRN[4])
    return c


def candle(c, x, y, l, lit):
    c.r(x - 2, y - l, x + 1, y, OUT); c.r(x - 1, y - l + 1, x, y, CRM[4]); c.r(x, y - l + 1, x, y, CRM[2]); c.px(x - 2, y - l + 3, CRM[3]); c.px(x - 1, y - l - 1, OUT)
    if lit: c.r(x - 1, y - l - 4, x - 1, y - l - 1, FIR[3]); c.r(x - 2, y - l - 3, x, y - l - 2, FIR[2]); c.r(x - 1, y - l - 2, x - 1, y - l - 1, FIR[4])


def candles(H=54, lit=False, v='S'):
    """three branches of black iron from the forge, the middle one higher; wax has run. foot (17, H-4)"""
    c = Cv(36, H); m = 17; F = H - 4; s = H < 40; o = 6 if s else 0; d = 11 if v == 'S' else 4; A = [(m - d, 18 - o), (m + d, 18 - o)]
    bar(c, (m - 1, 12 - o), (m - 1, F), 2, IRN[3], IRN[5]); bx(c, m - 5, F - 5, m + 5, F - 2, IRN, 3); bx(c, m - 9, F - 3, m + 9, F, IRN, 3); [c.r(m - 1, y, m + 1, y, IRN[1]) for y in range(25, F - 5, 4)]
    if v == 'S': [bar(c, a, b, 1, IRN[3], IRN[4]) for (a, b) in (((m, 25 - o), (m - 6, 25 - o)), ((m - 6, 25 - o), (m - d, 18 - o)), ((m, 25 - o), (m + 6, 25 - o)), ((m + 6, 25 - o), (m + d, 18 - o)))]
    disc(c, m, 25 - o, 2, 2, IRN[4])
    for (x, y) in [(m, 13 - o)] + (A if v == 'S' else [(m + 2, 19)]): c.r(x - 5, y, x + 4, y + 3, OUT); c.r(x - 4, y + 1, x + 3, y + 2, IRN[3]); c.r(x - 4, y + 1, x, y + 1, IRN[5]); candle(c, x, y, 5 if s else 7 if y > 14 else 8, lit)
    return c


def bell():
    c = Cv(26, 34); bx(c, 1, 1, 5, 14, IRN, 3); bar(c, (5, 3), (15, 3), 1, IRN[3], IRN[5]); bar(c, (5, 11), (11, 5), 1, IRN[3]); c.r(13, 4, 16, 8, OUT); c.r(14, 5, 15, 8, BRS[3]); ys, xs = grid(26, 34)
    k = poly(26, 34, [(11, 8), (18, 8), (21, 13), (21, 18), (24, 22), (24, 24), (5, 24), (5, 22), (8, 18), (8, 13)]); c.on(k, OUT); j = k & ~edge(k); t = (xs - 5) / 19
    for (a, q) in ((0, BRS[3]), (.28, '#ffe9b0'), (.42, BRS[3]), (.55, BRS[2]), (.85, BRS[1])): c.on(j & (t >= a), q)
    c.r(6, 22, 23, 22, BRS[1], j); c.r(6, 23, 23, 23, BRS[3], j); disc(c, 14.5, 26, 1.6, 1.6, IRN[3]); c.r(14, 28, 15, 30, RED[2]); c.r(13, 28, 13, 31, OUT); c.r(16, 28, 16, 31, OUT); c.r(13, 31, 16, 32, OUT); c.r(14, 31, 15, 31, RED[3]); return c


def chimes(H=62):
    """five copper pipes off a slice of oak, a feather for the wind to catch, on a stake by the fence"""
    c = Cv(34, H); s = H < 40; bx(c, 2, 1, 6, H - 3, OAK, 3, v=1); bar(c, (6, 4), (28, 4), 1, OAK[4], OAK[5]); bar(c, (6, 12), (12, 6), 1, OAK[3]); c.r(20, 6, 20, 9, CRM[2]); c.r(12, 8, 30, 11, OUT); c.r(13, 9, 29, 10, OAK[4]); c.r(13, 10, 29, 10, OAK[2])
    for (x, l) in ((13, 10), (17, 14), (21, 17 if s else 20), (25, 13), (28, 9)): c.r(x, 11, x, 12, CRM[2]); c.r(x - 1, 13, x + 2, 13 + l, OUT); c.r(x, 14, x + 1, 12 + l, COP[3]); c.r(x, 14, x, 12 + l, COP[5]); c.r(x + 1, 11 + l, x + 1, 12 + l, COP[1])
    s or (c.r(21, 34, 21, 38, CRM[2]), c.grid(18, 38, '..OO..\n.OwwO.\nOwqvO.\nOwqvO.\n.OqvO.\n.OqO..\n..O...', {'O': OUT, 'w': PAP[4], 'q': PAP[2], 'v': GLA[1]})); return c


def rattle(H=56):
    """tin lids and a can strung on a crossed stick; a red rag so the crows see it"""
    c = Cv(38, H); bx(c, 16, 1, 20, H - 3, OLD, 3, v=1); s = H < 40; bar(c, (6 if s else 4, 8), (30 if s else 32, 5), 2, OLD[4], OLD[5], OLD[2]); [c.r(16, y, 20, y, CRM[2]) for y in (5, 7, 9)]
    for (x, y, r) in (((9, 18, 4), (27, 16, 4)) if s else ((7, 18, 5), (28, 16, 5))): c.r(x, 9, x, y - r, CRM[2]); ov(c, x, y, r, r, STL, 3); c.on(ell(38, H, x, y, r - 1.6, r - 1.6) & ~ell(38, H, x, y, r - 2.6, r - 2.6), STL[1]); c.px(x, y - r + 1, OUT)
    c.r(12, 9, 12, 13, CRM[2]); bx(c, 9, 20, 15, 28, STL, 3); c.r(10, 23, 14, 26, RED[2]); c.r(10, 23, 10, 26, RED[4]); c.r(12, 13, 12, 19, CRM[2]); c.r(23, 9, 23, 20, CRM[2]); ov(c, 24, 24, 3.6, 3.6, COP, 3); c.px(24, 24, OUT)
    P(c, [(20, 2), (30, 0), (27, 4), (31, 7), (20, 6)], RED[2]); c.r(21, 3, 26, 3, RED[4]); return c


def curtains(W=58, H=48):
    """Iris's cloth: blue with a white sprig, tied back; the lamp shows between"""
    c = Cv(W, H); ys, xs = grid(W, H); m = W // 2; g = W // 7; tie = H * 6 // 10
    for s in (0, 1):
        k = poly(W, H, [(2, 3), (m, 3), (m - g // 2, H * 3 // 10), (g + 3, tie), (g + 5, H - 3), (2, H - 3)]); k = k[:, ::-1] if s else k; c.on(k, OUT); j = k & ~edge(k); c.on(j, BL5[2])
        n = 4 if W > 40 else 3
        for i in range(n): t = (i + .5) / n; X = 3 + t * np.where(ys < tie, m - 4 - (m - g - 6) * (ys / tie) ** 1.6, g + 2); X = W - 1 - X if s else X; c.on(j & (np.abs(xs - X) < .8), BL5[1]); c.on(j & (np.abs(xs - X + 1.6) < .7), BL5[3])
        for y in range(7, H - 6, 6): [c.px(x + (y // 6 % 2) * 3, y, PAP[4], ) for x in range(4 if not s else m + 3, (m - 2) if not s else W - 4, 6) if j[y, min(W - 1, x + (y // 6 % 2) * 3)]]
        c.r(*((2, tie - 1, g + 4, tie + 1) if not s else (W - 5 - g, tie - 1, W - 3, tie + 1)), RED[2]); c.r(2, H - 5, W - 3, H - 5, PAP[4], j)
    c.r(1, 1, W - 2, 4, OUT); c.r(2, 2, W - 3, 3, BRS[2]); c.r(2, 2, W - 3, 2, BRS[3]); [disc(c, x, 2.5, 1.4, 1.4, BRS[3]) for x in (2, W - 3)]; [c.r(x, 1, x, 5, OUT) for x in range(7, W - 5, 6)]; return c


def shutters(W=58, H=46):
    """a pair of slatted shutters, green, a heart cut in each, an iron bar to drop across"""
    c = Cv(W, H); m = W // 2; big = W > 40
    for (a, b) in ((1, m - 1), (m, W - 2)):
        bx(c, a, 1, b, H - 2, GRN, 2); y = 15 if big else 10; c.r(a + 3, 4, b - 3, H - 5, OUT); x = (a + b) // 2
        c.r(a + 4, 5, b - 4, y - 1, GRN[3]); c.grid(x - 3, 6 if big else 5, 'OO.OO\nOOOOO\n.OOO.\n..O..' if not big else '.OO.OO.\nOOOOOOO\nOOOOOOO\n.OOOOO.\n..OOO..\n...O...', {'O': DK}); c.r(a + 3, y, b - 3, y, OUT)
        for t in range(y + 1, H - 6, 4): c.r(a + 4, t, b - 4, t + 2, GRN[2]); c.r(a + 4, t, b - 4, t, GRN[4]); c.r(a + 4, t + 2, b - 4, t + 2, GRN[1])
    for y in (5, H - 9): [c.r(*q, OUT) for q in ((0, y - 1, 6, y + 2), (W - 7, y - 1, W - 1, y + 2))]; c.r(0, y, 5, y + 1, IRN[3]); c.r(W - 6, y, W - 1, y + 1, IRN[3]); c.px(4, y, IRN[5]); c.px(W - 5, y, IRN[5])
    y = H * 6 // 10; bx(c, 3, y, W - 4, y + 4, OAK, 3, 2); [bx(c, x, y - 1, x + 3, y + 5, IRN, 3) for x in (6, W - 10)]; return c


def mcloth():
    """the mirror cloth: a linen sheet hung over a looking glass, one corner not quite down, the glass dark where it shows. Canvas 32 x 34"""
    c = Cv(32, 34); ys, xs = grid(32, 34); k = ell(32, 34, 15.5, 15, 13, 14.4); c.on(k, OUT); c.on(k & ~edge(k), BRS[2]); c.on(ell(32, 34, 15.5, 15, 10.6, 12), OUT); c.on(ell(32, 34, 15.5, 15, 9.6, 11), '#1c2438'); c.on(ell(32, 34, 15.5, 15, 9.6, 11) & (abs(xs - ys + 4) < 1.2) & (ys > 18), BL5[1])
    c.r(12, 28, 19, 31, OUT); c.r(13, 29, 18, 30, BRS[2]); c.r(13, 29, 16, 29, BRS[3])
    j = P(c, [(4, 6), (9, 1), (16, 0), (23, 1), (28, 6), (30, 18), (30, 28), (26, 27), (22, 22), (17, 24), (13, 20), (8, 26), (4, 28), (1, 27), (2, 16)], CRM[3]); c.on(j & (ys < 4), CRM[4]); c.on(j & (xs > 26), CRM[2])
    for (a, b) in (((7, 6), (5, 26)), ((13, 5), (12, 19)), ((19, 5), (21, 22)), ((25, 6), (27, 26))):
        for i in range(21): t = i / 20; x, y = int(a[0] + (b[0] - a[0]) * t), int(a[1] + (b[1] - a[1]) * t); c.px(x, y, CRM[1], j); c.px(x - 1, y, CRM[4], j)
    c.on(j & np.roll(edge(j), 0) & (ys > 17), RED[2]); return c


MAKE = {'oillamp': oillamp, 'walllamp': walllamp, 'post': post, 'candles': candles, 'candles_E': lambda: candles(v='E'), 'bell': bell, 'chimes': chimes, 'rattle': rattle, 'curtains': curtains, 'shutters': shutters, 'mcloth': mcloth}
LIT = {'oillamp_n': lambda: oillamp(True), 'walllamp_n': lambda: walllamp(True), 'post_n': lambda: post(lit=True), 'candles_n': lambda: candles(lit=True), 'candles_E_n': lambda: candles(lit=True, v='E')}
FEET = {'oillamp': (19, 60), 'walllamp': (3, 30), 'post': (10, 89), 'candles': (17, 50), 'candles_E': (17, 50), 'bell': (3, 30), 'chimes': (4, 59), 'rattle': (18, 53), 'curtains': (29, 46), 'shutters': (29, 44), 'mcloth': (16, 32)}
closed(MAKE, FEET); closed(LIT, {})
