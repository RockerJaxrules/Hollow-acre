"""limb.py: arms, hafts and plates drawn into the sheet's letters from a few points (frame px), lit from the upper left; used by farm_m.py"""
import math
L = (-.55, -.84)


def rows_of(px):
    """{(x, y): letter} -> (x0, y0, rows)"""
    x0, x1 = min(p[0] for p in px), max(p[0] for p in px); y0, y1 = min(p[1] for p in px), max(p[1] for p in px)
    return x0, y0, '\n' + '\n'.join(''.join(px.get((x, y), '.') for x in range(x0, x1 + 1)) for y in range(y0, y1 + 1)) + '\n'


def near(p, pts):
    """the nearest point of a polyline: (distance, length along it, foot)"""
    best, run = None, 0.
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        dx, dy = bx - ax, by - ay; n = math.hypot(dx, dy) or 1e-6
        t = max(0., min(1., ((p[0] - ax) * dx + (p[1] - ay) * dy) / n / n))
        f = (ax + t * dx, ay + t * dy); d = math.hypot(p[0] - f[0], p[1] - f[1])
        if best is None or d < best[0] - 1e-9:
            best = (d, run + t * n, f)
        run += n
    return best + (run,)


def tidy(m):
    """no lone pixel out of a mask, no lone notch in it"""
    n4 = lambda x, y: ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))
    for _ in range(3):
        m = {p for p in m if sum(q in m for q in n4(*p)) > 1}
        cand = {q for p in m for q in n4(*p)} - m
        m |= {p for p in cand if sum(q in m for q in n4(*p)) > 2}
    return m


def outline(m):
    return {q for x, y in m for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))} - m


def tone(p, foot, r, ramp):
    v = ((p[0] - foot[0]) * L[0] + (p[1] - foot[1]) * L[1]) / r
    i = 0 if v > .42 else 1 if v > -.12 else 2 if v > -.62 else 3
    return ramp[i]


def limb(pts, sleeve, far=False, soft=False, rs=1.6, rf=1.5, fist=2., long=False, gone=None, flow=False):
    """an arm: pts shoulder .. hand, `sleeve` its sleeve's length along them. far: in the shade of the body. soft: the pixels of the tee under it: there the
    sleeve's line is the cloth's dark step, not the outline.
    long: the same arm in a sleeve to the wrist, in the jacket's letters (him_clothes_m.py SLEEVE), its cuff two pixels long.
    gone: the pixels of his body the forearm goes behind.
    flow: 'S' or 'N', his arms raised before him facing us or away. In a long sleeve no line runs over the upper arm where it leaves the shoulder, and facing us
    the upper arm lies in the shade of the shoulder, the forearm before it in the light (lined and lit it was a pad on his shoulder).
    Returns (px letters, the fist's pixels)"""
    skin = '4321' if not far else '3221'
    cloth = 'UTTR' if not far else 'RRQQ'
    tot = near(pts[-1], pts)[3]
    if long:
        cloth, sleeve, rf, rs = 'utsr' if not far else 'ssrr', tot - 3 if fist else tot + 9, rs, rs + .15
    X = [p[0] for p in pts]; Y = [p[1] for p in pts]
    m, info = set(), {}
    for x in range(int(min(X)) - 5, int(max(X)) + 7):
        for y in range(int(min(Y)) - 5, int(max(Y)) + 7):
            d, s, f, _ = near((x, y), pts)
            hd = math.hypot(x - pts[-1][0], y - pts[-1][1])
            r = rs if s < sleeve else rf
            if d <= r or (fist and hd <= fist):
                m.add((x, y)); info[(x, y)] = (d, s, f, r if d <= r else fist)
    m = tidy(m)
    if gone:
        up = math.dist(pts[0], pts[1])
        m = {p for p in m if near(p, pts)[1] <= up + .5 or p not in gone and pts[-1][1] < pts[0][1]}
    px = {}
    for p in m:
        d, s, f, r = info.get(p) or near(p, pts)[:3] + (rf,)
        lit = 'tssr' if flow == 'S' and long and s < math.dist(pts[0], pts[1]) else cloth
        px[p] = tone(p, f, r, lit if s < sleeve - 2 or s < sleeve and not long else 'nnml' if s < sleeve else skin)
    # the cuff: the first skin pixels against the sleeve
    for p in m:
        s = near(p, pts)[1]
        if sleeve and sleeve <= s < sleeve + 1.0:
            px[p] = 'o'
    for p in outline(m):
        _, s, f, _ = near(p, pts)
        x, y = p
        if gone and p in gone and s > up + .5:
            continue
        if flow and long and soft and y <= f[1] and s < math.dist(pts[0], pts[1]) and all(q in soft or q in m for q in (p, (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))):
            continue
        px[p] = ('r' if long else 'Q') if soft and s < sleeve and all(q in soft or q in m for q in (p, (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))) else 'o'
    own = {p for p in px if math.hypot(p[0] - pts[-1][0], p[1] - pts[-1][1]) <= (fist or 0) + 1.2}
    return px, own & set(px)


def haft(a, b, cap=(True, False)):
    """the hoe's haft from its butt a to its neck b: outline, lit edge h, base M, outline, in rows when it stands, in columns when it lies"""
    (ax, ay), (bx, by) = a, b
    px = {}
    steep = abs(by - ay) >= abs(bx - ax)
    n = int(round(abs(by - ay) if steep else abs(bx - ax)))
    for i in range(n + 1):
        t = i / n
        if steep:
            y = round(ay + (by - ay) * t); x = math.floor(ax + (bx - ax) * t + .5)
            for k, c in enumerate('ohMo'):
                q = (x - 1 + k, y)
                if px.get(q) not in ('h', 'M'):
                    px[q] = c
        else:
            x = round(ax + (bx - ax) * t); y = math.floor(ay + (by - ay) * t + .5)
            for k, c in enumerate('ohMo'):
                q = (x, y - 1 + k)
                if px.get(q) not in ('h', 'M'):
                    px[q] = c
    core = {p for p, c in px.items() if c in 'hM'}
    line = outline(core)
    return {**{p: 'o' for p in line}, **{p: px[p] for p in core}}


def stamp(px, rows, x, y):
    for j, r in enumerate(rows.strip('\n').split('\n')):
        for i, c in enumerate(r):
            if c != '.':
                px[(x + i, y + j)] = c
    return px
