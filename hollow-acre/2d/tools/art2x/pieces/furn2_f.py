"""furn2_f.py: what else comes off the carpenter's bench, the chests and the fittings that stand on the floor, each side the game turns it to"""
from base2 import *
ORG = ['#6e2a10', '#b04c18', '#dd7624', '#f39a3e', '#ffc878']


def tap(c, x, y, right=False):
    if right: c.r(x, y, x + 5, y + 3, OUT); c.r(x, y + 1, x + 4, y + 2, BRS[2]); c.r(x, y + 1, x + 4, y + 1, BRS[3]); c.r(x + 3, y + 3, x + 6, y + 6, OUT); c.r(x + 4, y + 3, x + 5, y + 5, BRS[2]); c.r(x + 1, y - 3, x + 4, y, OUT); c.r(x + 2, y - 2, x + 3, y, BRS[3])
    else: c.r(x - 3, y - 3, x + 3, y - 1, OUT); c.r(x - 2, y - 2, x + 2, y - 2, BRS[3]); c.r(x - 2, y - 1, x + 2, y + 6, OUT); c.r(x - 1, y - 1, x + 1, y + 5, BRS[2]); c.r(x - 1, y, x - 1, y + 4, BRS[3]); c.px(x, y + 5, BRS[0])


def keg(v='S'):
    """the brewing keg: it STANDS, pale oak, bright hoops, a glass airlock bubbling in its lid. Canvas 34 x 34, foot (17, 30)"""
    c = Cv(36, 34); ys, xs = grid(36, 34); k = poly(36, 34, [(6, 9), (28, 9), (31, 19), (28, 30), (6, 30), (3, 19)]) | ell(36, 34, 17, 29, 11, 2.4); staves(c, k, BEE, 7, 0, 3, 31); j = k & ~edge(k)
    for y in (12, 25): c.r(0, y, 35, y + 3, OUT, k); c.r(0, y + 1, 35, y + 2, STL[2], j); c.r(0, y + 1, 14, y + 1, STL[4], j); c.r(24, y + 1, 35, y + 2, STL[1], j)
    c.on(ell(36, 34, 17, 9, 12.4, 3.6), OUT); c.on(ell(36, 34, 17, 9, 11.4, 2.6), BEE[4]); c.on(ell(36, 34, 17, 9.4, 9.4, 1.6), BEE[3]); c.r(11, 9, 24, 9, BEE[2])
    c.r(14, 1, 20, 9, OUT); c.r(15, 2, 19, 7, GLA[1]); c.r(15, 2, 15, 7, GLA[2]); c.r(16, 5, 19, 7, BL5[2]); c.px(17, 3, '#ffffff'); c.px(18, 5, '#ffffff'); c.r(15, 8, 19, 8, RED[2])
    v == 'S' and tap(c, 17, 21); v == 'E' and tap(c, 29, 21, True); v == 'E' and c.r(9, 18, 14, 21, BEE[2]); v == 'N' and c.grid(13, 17, 'a.a.a\na.a.a\na.a.a', {'a': BEE[1]}); return c


APPLE = '''
......OOOO.
....OOgGGgO
....OtOggO.
..OOOtOOO..
.OrrrOrrrO.
OrRRrrrrrdO
OrRrrrrrrdO
OrRrrrrrrdO
OrrrrrrrrdO
.OrrrrrrdO.
..OOdOOdO..
....O..O...'''


def cider(v='S'):
    """the cider keg: it LIES on a cradle and shows its round head, a red apple painted on it, tap below, a mug under. From its side: long, short barrel. Canvas 34 x 34 / 46 x 36"""
    if v == 'E':
        c = Cv(50, 36); ys, xs = grid(50, 36); k = poly(50, 36, [(5, 7), (14, 4), (30, 4), (39, 7), (39, 24), (30, 27), (14, 27), (5, 24)]); staves(c, k, OAK, 7, 1, 4, 27); j = k & ~edge(k)
        for x in (8, 14, 29, 35): c.r(x, 0, x + 3, 35, OUT, k); c.r(x + 1, 0, x + 2, 35, IRN[3], j); c.r(x + 1, 0, x + 1, 12, IRN[5], j)
        c.r(20, 2, 24, 5, OUT); c.r(21, 3, 23, 4, OAK[4]); [bx(c, x, 24, x + 6, 33, OAK, 2) for x in (9, 29)]; bx(c, 5, 29, 40, 33, OAK, 3, 2); tap(c, 39, 17, True); return c
    c = Cv(36, 36); [bar(c, p, q, 3, OAK[2], OAK[4], OAK[1]) for (p, q) in (((5, 23), (11, 32)), ((29, 23), (23, 32)))]; bx(c, 2, 28, 32, 32, OAK, 2)
    c.on(ell(36, 36, 17, 15.5, 14.6, 14.6), OUT); c.on(ell(36, 36, 17, 15.5, 13.6, 13.6), IRN[3]); ys, xs = grid(36, 36); c.on(ell(36, 36, 17, 15.5, 13.6, 13.6) & (xs + ys < 26), IRN[5]); c.on(ell(36, 36, 17, 15.5, 12, 12), OUT); k = ell(36, 36, 17, 15.5, 11, 11); c.on(k, OAK[4])
    c.on(k & (xs > 21), OAK[3]); c.on(k & (xs + ys > 41), OAK[2]); [c.r(x, 0, x, 35, OAK[2], k) for x in (9, 13, 21, 25)]
    if v == 'S': c.grid(12, 5, APPLE, {'O': OUT, 'r': '#d8402e', 'R': '#ff9a78', 'd': RED[1], 't': WAL[2], 'g': LEF[2], 'G': LEF[3]}); tap(c, 17, 20); bx(c, 24, 24, 31, 32, STL, 3); c.r(25, 23, 30, 25, OUT); c.r(25, 24, 30, 25, CRM[4])
    else: bx(c, 8, 13, 26, 17, OAK, 3, 2)
    return c


def cask(W=54, u=0):
    """the ageing cask: big, lying along the wall, charred nearly black, six rusty hoops, the year in chalk, a bung on top, chocks. Canvas W x 40, foot (W/2, 36). u: so much lower, for the list"""
    c = Cv(W, 40); ys, xs = grid(W, 40); e = W - 3; D = ['#1c1216', '#38241e', '#573a2a', '#7a5238', '#9c6e4a', '#c09468']; k = poly(W, 40, [(2, 9), (W * .3, 4), (W * .7, 4), (e, 9), (e, 29 - u), (W * .7, 34 - u), (W * .3, 34 - u), (2, 29 - u)]); staves(c, k, D, 8 if not u else 5, 1, 4, 34 - u); j = k & ~edge(k)
    for x in (4, int(W * .2), W - 1 - int(W * .2) - 3, W - 8): c.r(x, 0, x + 3, 39, OUT, k); c.r(x + 1, 0, x + 2, 39, TER[1], j); c.r(x + 1, 0, x + 1, 14, TER[3], j); c.r(x + 1, 28 - u, x + 2, 39, TER[0], j)
    m = W // 2; c.r(m - 3, 1, m + 3, 5, OUT); c.r(m - 2, 2, m + 2, 4, PIN[4]); c.r(m - 2, 4, m + 2, 4, PIN[2]); c.grid(m - 5 if W > 40 else m - 4, 14 - u // 3, 'aaa.aaa\n..a.a.a\n.a..aaa\n.a....a\n.a..aaa', {'a': PAP[3]}); [P(c, [(x, 30 - u), (x + 6, 30 - u), (x + 8, 37 - u), (x - 2, 37 - u)], OAK[2]) for x in (int(W * .16), int(W * .84) - 6)]; bx(c, 3, 34 - u, W - 4, 38 - u, OAK, 2, 3); return c


def jar(c, x, y, R, h=9):
    c.r(x, y - h, x + 6, y, OUT); c.r(x + 1, y - h + 3, x + 5, y - 1, up(R, 2)); c.r(x + 1, y - h + 3, x + 1, y - 1, up(R, 4)); c.r(x + 5, y - h + 3, x + 5, y - 1, up(R, 1)); c.r(x + 1, y - h + 1, x + 5, y - h + 1, STL[3])


def shelf(v='S'):
    """a low open shelf of pine: books, preserves, a basket; an ivy that has started down the side. Canvas 70 x 72, foot (35, 66)"""
    Q = PIN
    if v == 'E':
        c = Cv(32, 88); bx(c, 4, 14, 26, 46, Q, 4, 4, v=1); bx(c, 4, 45, 26, 82, Q, 3, 5, v=1); bx(c, 3, 78, 27, 83, Q, 3); c.r(24, 50, 25, 76, DK); [c.r(24, a, 25, b, q) for (a, b, q) in ((52, 60, RED[2]), (66, 70, GRN[2]))]; [c.r(5, y, 23, y, Q[2]) for y in (58, 70)]
        bx(c, 8, 18, 20, 26, RED, 2); c.r(9, 22, 19, 24, PAP[2]); pot(c, 10, 40, 10, 9, 2); return c
    c = Cv(70, 72); bx(c, 5, 22, 64, 64, Q, 3); c.r(9, 25, 60, 62, DK)
    if v == 'N':
        for i, x in enumerate((6, 18, 29, 42, 53)): bx(c, x, 23, x + (12, 11, 13, 11, 11)[i], 62, Q, 3 - i % 2, 4, v=1)
        bx(c, 6, 40, 64, 45, Q, 3, 3); [c.px(x, 42, OUT) for x in (12, 24, 36, 48, 59)]
    else:
        x = 10
        for (a, b, q, d) in ((4, 11, RED, 1), (3, 10, TAN, 0), (4, 11, BL5, 3), (4, 9, GRN, 1), (3, 11, PLU, 0), (4, 10, MUS, 2)): x = book(c, x, 41, a, b, q, d)
        lying(c, 37, 41, 12, GRN, 3); lying(c, 38, 37, 10, RED, 2); jar(c, 52, 41, MUS)
        for (x, R) in ((11, RED), (18, MUS), (25, GRN), (32, PLU)): jar(c, x, 61, R, 11)
        bx(c, 42, 53, 59, 62, TAN, 3); [c.px(x, y, TAN[1]) for x in range(44, 58, 2) for y in range(55 + x // 2 % 2, 61, 2)]; c.r(44, 51, 57, 53, OUT); c.r(45, 52, 56, 53, BL5[3]); c.r(5, 41, 64, 45, OUT); c.r(6, 42, 63, 43, Q[4]); c.r(6, 42, 63, 42, Q[5]); c.r(6, 44, 63, 44, Q[2])
    bx(c, 3, 61, 66, 66, Q, 3, 3); bx(c, 2, 17, 67, 23, Q, 4, 5); X = (lambda a, b: a) if v == 'S' else (lambda a, b: 69 - a - b); lying(c, X(9, 15), 16, 15, BL5, 3); lying(c, X(11, 12), 12, 12, RED, 2); bx(c, X(31, 8), 7, X(31, 8) + 8, 17, STL, 3); pot(c, X(51, 11), 17, 11, 9, 2)
    for (x, y, q) in ((63, 13, 2), (65, 15, 3), (66, 18, 1), (65, 21, 2), (67, 24, 3), (66, 27, 2), (64, 29, 1), (66, 31, 3)): x = x if v == 'S' else 69 - x; c.r(x - 1, y - 1, x + 1, y + 2, OUT) if False else c.on(ell(70, 72, x, y, 2.2, 2.2), OUT)
    for (x, y, q) in ((63, 13, 2), (65, 15, 3), (66, 18, 2), (65, 21, 2), (67, 24, 3), (66, 27, 2), (64, 29, 2), (66, 31, 3)): x = x if v == 'S' else 69 - x; c.on(ell(70, 72, x, y, 1.2, 1.2), LEF[q]); c.px(x - 1, y - 1, LEF[4])
    return c


def rug(rx=43, ry=25):
    """rag braids wound into an oval: every round another shirt. Foot at its near edge"""
    w, h = rx * 2 + 4, ry * 2 + 4; c = Cv(w, h); ys, xs = grid(w, h); X, Y = (xs - w / 2 + .5) / rx, (ys - h / 2 + .5) / ry; d = np.hypot(X, Y); n = max(4, int(min(rx, ry) / 3)); R = [RED, CRM, GRN, MUS, PLU, CRM, BL5, RED, TAN, GRN, MUS, RED, BL5, CRM, PLU]
    c.on(d <= 1, OUT); 
    for i in range(n):
        lo, hi = i / n, (i + 1) / n - (.012 if i == n - 1 else 0); k = (d >= lo) & (d < hi); a = np.arctan2(Y, X); s = (a * (rx + ry) / 2 * (i + .7) / n + (d - lo) * n * 2.2) / 2.6; q = R[(n - 1 - i) % len(R)]; m = (np.floor(s).astype(int)) % 2 == 0; c.on(k, up(q, 2)); c.on(k & m, up(q, 3)); c.on(k & (np.abs(s % 1 - .06) < .13 if min(rx, ry) > 18 else k & False), up(q, 1)); c.on(k & (d > hi - .2 / n) & (Y > 0), up(q, 1))
    return c


def pumpkin(v='S'):
    """carved, and lit: one tooth more on the left. Canvas 34 x 32, foot (17, 28)"""
    c = Cv(34, 32); ys, xs = grid(34, 32); c.on(ell(34, 32, 17, 18, 14.6, 11), OUT)
    for (x, r) in ((7.5, 5), (26.5, 5), (11, 6), (23, 6), (17, 6)):
        k = ell(34, 32, x, 18, r, 10); c.on(ell(34, 32, x, 18, r + .9, 10), ORG[0]); c.on(k, ORG[2]); c.on(k & (xs < x - r * .2) & (ys < 22), ORG[3] if x < 20 else ORG[2]); c.on(k & (xs > x + r * .55), ORG[1]); c.on(k & (ys > 24), ORG[1]); c.on(ell(34, 32, x - 1.5, 12, 1.4, 2.4) & k, ORG[4] if x < 20 else ORG[3])
    P(c, [(15, 9), (15, 5), (13, 2), (17, 1), (19, 5), (20, 9)], LEF[2]); c.r(15, 3, 16, 7, LEF[3]); c.r(20, 8, 24, 8, OUT); c.on(ell(34, 32, 23, 7, 3, 1.6), LEF[1])
    F = {'O': '#7a2c0c', 'y': FIR[3], 'w': FIR[4], 'r': FIR[2]}
    if v == 'S': c.grid(7, 12, '...OO......OO...\n..OrrO....OrrO..\n.OryyO....OyyrO.\nOryyyyO..OyywwrO\nOOOOOOO..OOOOOOO\n.......OO.......\nOO....OyyO....OO\nOyOO...OO...OOyO\nOrywOOO..OOOwyrO\n.OrywwwOOwwwyrO.\n..OryOywwwyOrO..\n...OOOOyyyOOO...\n.......OOO......', F)
    if v == 'E': c.grid(19, 12, '...OO.....\n..OrrO..OO\n.OryyO.OyO\nOryyyyO.OO\nOOOOOOO...\n..........\n........OO\nOO....OOyO\nOyOOOOwwO.\n.OrywwwyO.\n..OryOyO..\n...OOOO...', F)
    return c


def crate(c, x, y, w, h, fill=0, Q=PIN, mark=0):
    """a slatted crate, its foot on y; fill 0 lid, 1 apples, 2 bottles in straw, 3 cloth"""
    d = 7; t = y - h; j = P(c, [(x + 2, t - d), (x + w - 2, t - d), (x + w, t), (x, t)], Q[4] if not fill else DK)
    if not fill: c.r(x + 2, t - d + 1, x + w - 3, t - d + 1, Q[5], j); c.r(x + 1, t - 4, x + w - 1, t - 4, Q[2], j)
    if fill == 1: [ov(c, x + 4 + (i * 5) % (w - 7), t - 4 - (i // ((w - 7) // 5 + 1)) * 2 + i % 2, 2.3, 2.3, RED if i % 4 else MUS, 2) for i in range((w - 7) // 5 * 2 + 2)]
    if fill == 2: c.on(j, MUS[3]); [c.px(x + 3 + (i * 7) % (w - 5), t - d + 2 + i % 5, MUS[1]) for i in range(14)]; [(c.r(a, t - 14, a + 3, t - 2, OUT), c.r(a + 1, t - 13, a + 2, t - 3, GRN[2]), c.r(a + 1, t - 13, a + 1, t - 3, GRN[4]), c.r(a + 1, t - 13, a + 2, t - 12, RED[2])) for a in (x + 4, x + 10)]
    if fill == 3: P(c, [(x + 3, t - 9), (x + w - 6, t - 10), (x + w - 2, t), (x + w - 6, t + 7), (x + w - 14, t + 4), (x + 3, t)], BL5[2]); c.r(x + 6, t - 7, x + w - 7, t - 7, BL5[3])
    c.r(x, t, x + w, y, OUT)
    n = max(2, h // 6)
    for i in range(n):
        a, b = t + 1 + i * (h - 1) // n, t + (i + 1) * (h - 1) // n - 1; fill == 3 and i == 0 or (c.r(x + 1, a, x + w - 1, b, Q[3 - (i == n - 1)]), c.r(x + 1, a, x + w - 1, a, Q[4]), grain(c, rect(c.w, c.h, x + 4, a + 1, x + w - 4, b), Q[2], 3, x + a))
    for a in (x + 1, x + w - 4): c.r(a, t, a + 3, y - 1, Q[4 if a == x + 1 else 3]); c.r(a + 3, t + 1, a + 3, y - 1, Q[1]); c.r(a, t, a, y - 1, Q[5 if a == x + 1 else 4]); c.px(a + 1, t + 3, OUT); c.px(a + 1, y - 4, OUT)
    mark and c.grid(x + w // 2 - 3, y - h // 2 - 3, 'a.a..a.\na.a.a.a\naaa.aaa\na.a.a.a\na.a.a.a', {'a': [0, RED[1], BL5[1]][mark]})


def crates(v='S'):
    """two stacked, one before them: apples on top, bottles in straw. Canvas 58 x 58"""
    c = Cv(60, 60); A = lambda x, y, m: (crate(c, x, y, 32, 21, 0, OAK, m), crate(c, x + 4, y - 24, 24, 14, 1, PIN)); C_ = lambda x, y, f=2: crate(c, x, y, 21, 14, f, BEE)
    if v == 'S': A(4, 50, 1); C_(34, 55)
    if v == 'N': C_(3, 44); A(22, 54, 2)
    if v == 'E': C_(34, 44); A(8, 54, 0)
    if v == 'W': A(20, 46, 0); C_(3, 55)
    return c


def chess():
    """a board let into a small round-footed table, a game standing in it; black is winning. Canvas 50 x 56, foot (25, 50)"""
    w, h, F, Q = 50, 56, 50, CHR; c = Cv(w, h); turned(c, 24, 32, F - 6, 5, Q, [(32, 3), (36, 2), (39, 5), (42, 3), (F - 6, 4)])
    for (a, b) in (((22, F - 7), (10, F)), ((26, F - 7), (38, F)), ((24, F - 6), (24, F + 2))): bar(c, a, b, 3, Q[3], Q[5], Q[2])
    slab(c, 7, 42, 13, 31, 3, 5, Q, 3); X = lambda i, t: 9 - 2 * t + i * (31 + 4 * t) / 8 + .5
    c.on(poly(w, h, [(8, 14), (41, 14), (43, 30), (6, 30)]), OUT)
    for r in range(5):
        for i in range(8): t = (r + .5) / 5; c.r(int(X(i, t)), 15 + r * 3, int(X(i + 1, t)) - 1, 17 + r * 3, PIN[5] if (r + i) % 2 else CHR[2])
    c.r(7, 30, 42, 30, OUT)
    for (x, y, l, W_) in ((12, 17, 6, 0), (20, 17, 9, 0), (34, 17, 7, 0), (29, 21, 5, 0), (17, 27, 5, 1), (26, 29, 9, 1), (36, 28, 6, 1)):
        q = (CRM[4], CRM[3]) if W_ else (IRN[2], IRN[0]); c.r(x - 1, y - l, x + 2, y, OUT); c.r(x, y - l + 1, x + 1, y - 1, q[1]); c.r(x, y - l + 1, x, y - 1, q[0]); clr(c, *(((x - 1, y - l, x - 1, y - l), (x + 2, y - l, x + 2, y - l)) if y - l < 13 else ()))
    return c


LAND = {'S': ((-5, -6, 5, 3), (-6, 1, 3, 4), (5, -3, 4, 3), (6, 5, 3, 4)), 'E': ((-3, -5, 7, 4), (3, 2, 4, 5), (-8, 4, 2, 3)), 'N': ((1, -6, 6, 3), (-7, -1, 3, 3), (7, 3, 3, 3), (-1, 8, 4, 1.6))}


def ball(c, x, y, r, v):
    ys, xs = grid(c.w, c.h); k = ov(c, x, y, r, r, BL5, 2); d = (xs - x + ys - y) / r
    for (a, b, p, q) in LAND[v]: e = ell(c.w, c.h, x + a * r / 13, y + b * r / 13, p * r / 13, q * r / 13) & k; c.on(e, MUS[3]); c.on(e & (d > .3), LEF[2]); c.on(e & (d < -.5), CRM[3])
    c.r(int(x - r * .5), int(y - r * .6), int(x - r * .3), int(y - r * .6), '#ffffff')


def globe(v='S', leg_=20):
    """the world in a brass ring on three turned legs; a pin where the valley should be. Canvas 42 x (36+leg), foot (21, 32+leg)"""
    w, h = 42, 38 + leg_; F = 32 + leg_; c = Cv(w, h); Q = CHR
    [bar(c, a, b, 2, Q[3], Q[5], Q[1]) for (a, b) in (((9, 24), (6, F)), ((32, 24), (35, F)), ((20, 30), (20, F + 2)))]; bx(c, 8, F - 8, 33, F - 5, Q, 3) if leg_ > 8 else None
    if v == 'E': ball(c, 21, 17, 12, v); c.on((ell(w, h, 21, 17, 14.6, 14.6) & ~ell(w, h, 21, 17, 0, 0)) & rect(w, h, 19, 0, 23, 40), OUT); c.on(ell(w, h, 21, 17, 13.6, 13.6) & rect(w, h, 20, 0, 22, 40), BRS[2]); c.on(ell(w, h, 21, 17, 13.6, 13.6) & rect(w, h, 20, 0, 20, 40), BRS[3])
    else: c.on(ell(w, h, 21, 17, 15.4, 15.4), OUT); c.on(ell(w, h, 21, 17, 14.4, 14.4), BRS[2]); c.on(ell(w, h, 21, 17, 14.4, 14.4) & (grid(w, h)[1] + grid(w, h)[0] < 34), BRS[3]); ball(c, 21, 17, 11, v)
    c.r(19, 0, 23, 3, OUT); c.r(20, 1, 22, 2, BRS[3]); c.r(3, 22, 39, 27, OUT); c.r(4, 23, 38, 24, Q[4]); c.r(4, 23, 38, 23, Q[5]); c.r(4, 25, 38, 26, Q[2]); v == 'S' and (c.px(24, 14, RED[2]), c.px(24, 13, RED[4])); return c


def cradle():
    """a hood at the head, a quilt of eight shirts, long rockers. Canvas 56 x 50, foot (28, 44)"""
    w, h, F, Q = 56, 50, 44, K.OAKS; c = Cv(w, h); ys, xs = grid(w, h); k = ell(w, h, 28, 26, 27, 20.5) & ~ell(w, h, 28, 22.5, 27, 20.5) & (ys > 35); c.on(k | (np.roll(k, 1, 0)), OUT); k = k & (ys > 36); c.on(k & ~edge(k), Q[3]); [bx(c, x, 34, x + 4, 42, Q, 3) for x in (13, 38)]
    j = P(c, [(20, 17), (49, 17), (50, 24), (20, 24)], CRM[3]); j = P(c, [(5, 22), (52, 22), (47, 38), (10, 38)], Q[3]); c.on(j & (ys == 23), Q[5]); [c.r(x, 24, x + (1 if x < 27 else -1), 36, Q[1], j) for x in (13, 20, 27, 34, 41)]; [c.r(x + 1, 25, x + 1, 36, Q[4], j) for x in (13, 20, 27, 34, 41)]; c.r(9, 35, 49, 37, Q[2], j)
    j = P(c, [(21, 15), (47, 17), (52, 21), (52, 27), (47, 31), (38, 28), (30, 31), (22, 27)], BL5[2])                                  # the quilt
    for iy, y in enumerate(range(15, 32, 4)):
        for ix, x in enumerate(range(21, 53, 5)): q = (RED, CRM, BL5, MUS, GRN)[(ix * 2 + iy) % 5]; c.r(x, y, x + 4, y + 3, up(q, 3), j); c.r(x, y + 3, x + 4, y + 3, up(q, 2), j)
    j = P(c, [(3, 10), (9, 4), (17, 3), (24, 8), (25, 24), (5, 24)], Q[3]); c.on(j & (ys < 8), Q[5]); c.on(j & (xs < 6), Q[4]); c.r(11, 5, 11, 22, Q[2], j); c.r(18, 5, 18, 22, Q[2], j); k = ell(w, h, 20, 20, 6, 8) & j & (xs > 14); c.on(k, OUT); c.on(k & ~edge(k), DK); ov(c, 21, 20, 4, 3, CRM, 3); c.grid(7, 11, '.a.\naaa\n.a.', {'a': RED[2]}); return c


def door(c, x0, y0, x1, y1, Q, q=3, knob=1):
    bx(c, x0, y0, x1, y1, Q, q); c.r(x0 + 3, y0 + 3, x1 - 3, y1 - 3, up(Q, q - 1)); c.r(x0 + 4, y0 + 4, x1 - 3, y1 - 3, up(Q, q)); c.r(x0 + 4, y1 - 3, x1 - 3, y1 - 3, up(Q, q + 1)); k = x1 - 2 if knob > 0 else x0 + 2; y = (y0 + y1) // 2; c.r(k - 1, y - 1, k + 1, y + 1, OUT); c.px(k, y, BRS[3])


def larder():
    """the food cupboard, cream paint: its upper door stands open on loaves, a cheese, jars; onions hang on its side, eggs on top. Canvas 72 x 102, foot (34, 96)"""
    w, h, F, Q = 72, 102, 96, CRM; c = Cv(w, h); bx(c, 7, 18, 61, F - 2, Q, 3); bx(c, 5, F - 7, 63, F, Q, 2); c.r(11, 23, 57, 60, OUT); c.r(12, 24, 56, 59, '#2c1a14')
    [(c.r(11, y, 57, y + 3, OUT), c.r(12, y + 1, 56, y + 1, PIN[4]), c.r(12, y + 2, 56, y + 2, PIN[2])) for y in (39, 58)]
    k = ell(w, h, 22, 33, 8, 7) & (grid(w, h)[0] < 39); c.on(k, OUT); j = k & ~edge(k); c.on(j, MUS[3]); c.on(j & (grid(w, h)[0] < 30), MUS[4]); P(c, [(22, 32), (30, 28), (31, 38), (22, 38)], MUS[4]); c.px(27, 34, MUS[2]); c.px(25, 36, MUS[2])              # cheese
    [jar(c, x, 38, R, 11) for (x, R) in ((34, RED), (41, GRN), (48, MUS))]
    for (x, y) in ((20, 54), (35, 54), (27, 49)): ov(c, x, y, 7, 3.4, OAK, 3); [c.r(x + d, y - 2, x + d + 1, y - 1, CRM[3]) for d in (-3, 0, 3)]
    bx(c, 46, 47, 55, 57, STL, 4); c.r(48, 50, 53, 53, BL5[1]); door(c, 10, 63, 33, F - 9, Q, 3); door(c, 34, 63, 58, F - 9, Q, 3, -1)
    j = P(c, [(57, 23), (68, 27), (68, 66), (57, 60)], Q[3]); k = poly(w, h, [(59, 28), (66, 31), (66, 60), (59, 56)]); c.on(k, Q[1]); [c.px(x, y, Q[4]) for x in range(60, 66, 2) for y in range(32 + x % 4 // 2, 57, 3)]                      # punched tin
    bx(c, 3, 12, 65, 19, Q, 3, 0); c.r(4, 17, 64, 17, Q[1]); [(c.r(a, 13, b, 13, OAK[4])) for (a, b) in ((3, 8), (44, 50))]
    j = P(c, [(12, 6), (34, 6), (31, 13), (15, 13)], TAN[3]); [c.px(x, y, TAN[1]) for x in range(15, 32, 2) for y in range(8 + x // 2 % 2, 12, 2)]; [ov(c, x, 5, 2.4, 2.4, CRM if i % 2 else PIN, 3) for i, x in enumerate((16, 21, 26, 30))]; bx(c, 44, 2, 55, 13, STL, 4); c.r(45, 6, 54, 7, BL5[1])
    c.r(5, 22, 5, 28, OUT); [ov(c, 4 + i % 2 * 2, 29 + i * 5, 2.6, 2.6, TER, 3) for i in range(5)]; return c


def dresser():
    """a low chest of three drawers and two, cherry, waxed: a lace runner, a photograph, asters in a jug; a sock keeps one drawer from shutting. (No glass on it: nobody here keeps one bare.) Canvas 74 x 68, foot (37, 62)"""
    w, h, F, Q = 74, 68, 62, CHR; c = Cv(w, h); [turned(c, x, F - 8, F, 4, Q, [(F - 8, 3), (F - 4, 3), (F, 2)]) for x in (11, 62)]; bx(c, 5, 27, 68, F - 6, Q, 2)
    for (x0, y0, x1, y1) in ((8, 29, 36, 37), (37, 29, 65, 37), (8, 38, 65, 46), (8, 47, 65, 55)): bx(c, x0, y0, x1, y1, Q, 3, 3); [(c.r(k - 2, y0 + 3, k + 2, y0 + 5, OUT), c.r(k - 1, y0 + 4, k + 1, y0 + 4, BRS[3])) for k in (((x0 + x1) // 2,) if x1 - x0 < 40 else (20, 53))]
    P(c, [(40, 36), (47, 36), (47, 43), (51, 45), (50, 48), (43, 47), (41, 44)], CRM[4]); c.r(42, 39, 46, 39, RED[2]); slab(c, 7, 66, 20, 26, 3, 3, Q, 4)
    j = P(c, [(20, 20), (55, 20), (57, 30), (18, 30)], CRM[4]); [c.px(x, 28 + x // 2 % 2, CRM[1]) for x in range(20, 56, 2)]; [clr(c, (x, 30, x, 30)) or c.px(x, 30, OUT) for x in range(20, 56, 3)]
    c.grid(12, 9, PHOTO, {'O': OUT, 'a': BRS[3], 'b': BRS[2], 'c': BRS[1], 'e': TAN[2], 'w': PAP[3], 's': WAL[3]}); bx(c, 44, 15, 54, 25, BL5, 3); c.r(54, 17, 56, 22, OUT)
    for (x, y, R) in ((43, 10, PLU), (49, 7, MUS), (55, 10, PLU), (47, 13, RED), (52, 13, PLU)): c.r(x, y, x, 15, LEF[1]) if y < 13 else 0; ov(c, x, y, 2.6, 2.6, R, 3); c.px(x, y, MUS[1] if R is not MUS else MUS[0])
    lying(c, 30, 24, 10, GRN, 2); return c


def seedcab():
    """thirty small drawers, every one with its label painted; one stands out with the packets in it. Scoop and scales on top. Canvas 68 x 92, foot (34, 86)"""
    w, h, F, Q = 68, 92, 86, OAK; c = Cv(w, h); bx(c, 5, 20, 62, F - 3, Q, 2); bx(c, 3, F - 7, 64, F, Q, 3, 4); bx(c, 2, 15, 65, 22, Q, 4, 6); S_ = (RED, MUS, GRN, PLU, TER, BL5, CRM)
    for r in range(6):
        for i in range(5): x, y = 7 + i * 11, 23 + r * 9; bx(c, x, y, x + 10, y + 9, Q, 3); c.r(x + 2, y + 2, x + 8, y + 5, PAP[3]); R = S_[(r * 3 + i * 2) % 7]; c.r(x + 4, y + 3, x + 6, y + 4, up(R, 2)); c.px(x + 5, y + 2, LEF[2]); c.px(x + 5, y + 7, BRS[3]); c.px(x + 5, y + 8, OUT)
    c.r(27, 47, 43, 62, OUT); [(c.r(x, 45 - x % 2, x + 3, 52, OUT), c.r(x + 1, 46 - x % 2, x + 2, 52, q)) for (x, q) in ((29, PAP[4]), (32, RED[3]), (35, PAP[4]), (38, MUS[3]))]; bx(c, 27, 52, 43, 63, Q, 4); c.r(30, 54, 40, 58, PAP[4]); c.r(34, 55, 36, 57, ORG[2]); c.px(35, 54, LEF[2]); c.r(33, 60, 37, 61, BRS[3])
    pot(c, 50, 15, 9, 8, 1); bar(c, (19, 3), (19, 14), 1, BRS[2], BRS[3]); bar(c, (9, 5), (30, 3), 1, BRS[3]); bx(c, 14, 12, 25, 16, BRS[:4], 2)
    for x in (9, 30): [c.px(x + d, 5 + abs(d) , OUT) for d in (-3, -2, -1, 1, 2, 3)]; c.r(x - 4, 9, x + 4, 11, OUT); c.r(x - 3, 10, x + 3, 10, BRS[3]); c.r(x - 2, 8, x + 2, 9, LEF[2] if x > 20 else MUS[3])
    return c


def chest(W=50, big=False):
    """chest: pine, rope handles, a tulip in old paint. big: oak with a round lid, banded with iron at the forge, a padlock. Canvas W x .., foot in the middle"""
    if not big:
        h = 38 if W > 40 else 32; F = h - 4; c = Cv(W, h); m = W // 2; Q = PIN; a = 12 if W > 40 else 9; j = P(c, [(5, 3), (W - 6, 3), (W - 2, a), (1, a)], Q[4]); c.r(6, 4, W - 7, 4, Q[5], j); lines(c, j, Q[3], ((9, m - 2, 7), (m + 4, W - 9, 6), (6, m - 8, 9), (m, W - 12, 10 if W > 40 else 8)))
        bx(c, 1, a, W - 2, a + 6, Q, 3, 3); bx(c, 3, a + 6, W - 4, F, Q, 3, 0); y = (a + 6 + F) // 2; c.r(4, y, W - 5, y, OUT); c.r(4, y + 1, W - 5, y + 1, Q[4]); c.r(4, a + 7, W - 5, a + 7, Q[1])
        for x in (3, W - 9): bx(c, x, a + 6, x + 5, F + 1, Q, 4 if x == 3 else 2)
        c.grid(m - 4, a + 9, 'r.r.r....'[:0] + '.r.r.r.\n.rrrrr.\ng.rrr.g\ngg.g.gg\n.ggggg.' if F - a > 16 else '.r.r.r.\n.rrrrr.\ngg.g.gg', {'r': RED[2], 'g': BL5[1]}) if False else None
        for x, g in ((m - 13, 1), (m + 7, 1)) if W > 40 else (): c.grid(x, a + 9, 'r.r.r\nrrrrr\n.rrr.\ng.g.g\n.ggg.', {'r': RED[2], 'g': BL5[1]})
        c.r(m - 3, a + 3, m + 3, a + 10, OUT); c.r(m - 2, a + 4, m + 2, a + 9, BRS[2]); c.r(m - 2, a + 4, m + 1, a + 4, BRS[3]); c.r(m, a + 6, m, a + 8, OUT); return c
    h = 50 if W > 40 else 32; F = h - 4; c = Cv(W, h); m = W // 2; Q = OAK; a = h * 40 // 100; ys, xs = grid(W, h); k = poly(W, h, [(1, a + 3), (2, 8), (6, 3), (W - 7, 3), (W - 3, 8), (W - 2, a + 3)]); staves(c, k, Q, 5 if W > 40 else 4, 1, 0, a + 4); bx(c, 1, a, W - 2, a + 5, Q, 3, 2); bx(c, 2, a + 5, W - 3, F, Q, 2, 0); c.r(3, a + 6, W - 4, a + 6, Q[1])
    [(c.r(3, y, W - 4, y, OUT), c.r(3, y + 1, W - 4, y + 1, Q[3])) for y in ((a + 13, a + 21) if W > 40 else (a + 11,))]; b = 5 if W > 40 else 3; X = (2, W // 4 + 1, W - 2 - W // 4 - b, W - 3 - b) if W > 40 else (2, W - 3 - b)
    for x in X: c.r(x, 2, x + b, F, OUT, c.m); c.r(x + 1, 4 if 6 < x < W - 12 else 7, x + b - 1, F - 1, IRN[3]); c.r(x + 1, 5 if 6 < x < W - 12 else 7, x + 1, F - 1, IRN[4]); [(c.px(x + 2, y, STL[5]), c.px(x + 2, y + 1, IRN[1])) for y in range(8, F - 1, 7 if W > 40 else 6)]
    bx(c, 1, F - 4, W - 2, F, IRN, 3); s = 1 if W > 40 else 0; c.r(m - 4 - s, a, m + 4 + s, a + 9 + s, OUT); c.r(m - 3 - s, a + 1, m + 3 + s, a + 8 + s, IRN[3]); c.r(m - 3 - s, a + 1, m + 2, a + 1, IRN[5]); k = ell(W, h, m, a + 8 + s, 2.6, 3) & ~ell(W, h, m, a + 8 + s, 1.4, 1.8); c.on(k, STL[4]); bx(c, m - 3, a + 9, m + 3, a + 15 if W > 40 else a + 14, BRS[:4], 2); c.r(m, a + 11, m, a + 12, OUT); return c


MAKE = {'keg': keg, 'keg_E': lambda: keg('E'), 'keg_N': lambda: keg('N'), 'cider': cider, 'cider_E': lambda: cider('E'), 'cider_N': lambda: cider('N'), 'cask': cask, 'shelf': shelf, 'shelf_E': lambda: shelf('E'), 'shelf_N': lambda: shelf('N'), 'rug': rug, 'rug_r': lambda: rug(26, 42), 'pumpkin': pumpkin, 'pumpkin_E': lambda: pumpkin('E'), 'pumpkin_N': lambda: pumpkin('N'),
        'crates': crates, 'crates_W': lambda: crates('W'), 'crates_N': lambda: crates('N'), 'crates_E': lambda: crates('E'), 'chess': chess, 'globe': globe, 'globe_E': lambda: globe('E'), 'globe_N': lambda: globe('N'), 'cradle': cradle, 'larder': larder, 'dresser': dresser, 'seedcab': seedcab, 'chest': chest, 'bigchest': lambda: chest(62, True)}
FEET = {'keg': (17, 30), 'keg_E': (17, 30), 'keg_N': (17, 30), 'cider': (17, 32), 'cider_E': (22, 33), 'cider_N': (17, 32), 'cask': (27, 37), 'shelf': (35, 66), 'shelf_E': (15, 83), 'shelf_N': (35, 66), 'rug': (45, 51), 'rug_r': (28, 85), 'pumpkin': (17, 28), 'pumpkin_E': (17, 28), 'pumpkin_N': (17, 28), 'crates': (29, 54), 'crates_W': (29, 54), 'crates_N': (29, 54), 'crates_E': (24, 54), 'chess': (25, 50),
        'globe': (21, 52), 'globe_E': (21, 52), 'globe_N': (21, 52), 'cradle': (28, 45), 'larder': (34, 96), 'dresser': (37, 62), 'seedcab': (34, 86), 'chest': (25, 35), 'bigchest': (31, 46)}
closed(MAKE, FEET)
