"""Max, the owner's morkie: every clip of the dog's sheet (48x40 a frame, feet on row 37, middle column 24), one letter a pixel.
His look is the approved draft. E, S and N are drawn; W is E turned round with the light put back to the upper left (relight)."""
import numpy as np

W_, H_ = 48, 40
PAL = {'o': '4a3530', 'O': '2e1c1a', 'W': 'fffdf6', 'w': 'f3eadf', 's': 'd9c9bd', 'd': 'b39d94', 'e': 'f0dfbe', 'f': 'd6bb92', 'g': 'a98a68', 'K': '1a1012', 'k': '76544c', 'q': '7c6257',
       'N': '5a322c', 'n': '8f5c50', 'Y': 'dfe67c', 'y': 'aebb4e', 'v': '7b8638', 'R': 'd63a34', 'P': '6b4aa6', 'T': '3aa08c', 'p': 'e58f8c'}
# l L the corn leaf; 1 2 3 the soil; i a tooth; x the inside of a mouth; u the soft line between white and white
PAL.update({'l': '56783a', 'L': '93ae50', '1': '2e211c', '2': '5a4032', '3': '7d5b43', 'i': 'fffdf6', 'x': '3a2024', 'u': 'b39d94'})
FUR = 'Wwsdu'; EARL = 'efg'; LINE = 'qoO'
rows = lambda g: g.strip('\n').split('\n')
FAR = str.maketrans({'W': 'w', 'w': 's', 's': 'd', 'q': 'o'})


def blank():
    return [['.'] * W_ for _ in range(H_)]


def put(c, g, x, y, far=False, cut=None):
    """lay a typed piece on the cell; ' ' and '.' are nothing, '_' rubs out"""
    for j, l in enumerate(rows(g) if isinstance(g, str) else g):
        if cut and not cut[0] <= j <= cut[1]:
            continue
        if far:
            l = l.translate(FAR)
        for i, k in enumerate(l):
            if k not in '. ' and 0 <= x + i < W_ and 0 <= y + j < H_:
                c[y + j][x + i] = '.' if k == '_' else k


def seal(c):
    """fur that meets the outside gets its outline there: lit from above and from the left, else in the shade"""
    n = []
    for y in range(H_):
        for x in range(W_):
            k = c[y][x]
            if k in FUR + EARL:
                at = lambda yy, xx: not (0 <= yy < H_ and 0 <= xx < W_) or c[yy][xx] == '.'
                up, dn, lf, rt = at(y - 1, x), at(y + 1, x), at(y, x - 1), at(y, x + 1)
                if up or dn or lf or rt:
                    n.append((x, y, 'q' if (up or lf) and not (dn or rt) else 'o'))
    for x, y, k in n:
        c[y][x] = k
    return n


def tidy(c):
    """where legs cross: a hole of one pixel is closed, a light pixel all alone among lines goes dark"""
    for y in range(28, 37):
        for x in range(1, 47):
            q = [c[y][x - 1], c[y][x + 1], c[y - 1][x], c[y + 1][x]]
            if c[y][x] == '.' and q.count('.') <= 1:
                c[y][x] = 'o'
            elif c[y][x] in FUR and not any(k in FUR for k in q) and q.count('.') == 0:
                c[y][x] = 'o'
    return c


def shear(g, cols):
    """columns moved up or down: cols = [(first, last, dy)]"""
    r = rows(g) if isinstance(g, str) else g
    w = max(map(len, r)); r = [l.ljust(w, '.') for l in r]
    lo = min(d for _, _, d in cols + [(0, 0, 0)]); hi = max(d for _, _, d in cols + [(0, 0, 0)])
    o = [['.'] * w for _ in range(len(r) + hi - lo)]
    for x in range(w):
        d = next((d for a, b, d in cols if a <= x <= b), 0)
        for y in range(len(r)):
            o[y + d - lo][x] = r[y][x]
    return [''.join(l) for l in o], lo


def relight(c):
    """the cell turned round, the light back to the upper left: each run of coat (and of ear) in a row is turned back, and the outline that
    faces up or left is the lit one"""
    m = [l[::-1] for l in c]
    for y in range(H_):
        x = 0
        while x < W_:
            for S in ('Wws', 'efg'):
                if m[y][x] in S:
                    e = x
                    while e < W_ and m[y][e] in S:
                        e += 1
                    if S == 'efg' or e - x < 40:
                        m[y][x:e] = m[y][x:e][::-1]
                    x = e - 1
                    break
            x += 1
    out = lambda y, x: not (0 <= y < H_ and 0 <= x < W_) or m[y][x] == '.'
    n = [l[:] for l in m]
    for y in range(H_):
        for x in range(W_):
            if m[y][x] in 'qo':
                up, dn, lf, rt = out(y - 1, x), out(y + 1, x), out(y, x - 1), out(y, x + 1)
                if (up or lf) and not (dn or rt) and y < 34:
                    n[y][x] = 'q'
                elif dn or rt:
                    n[y][x] = 'o'
    return n


def img(c, pal=PAL):
    a = np.zeros((H_, W_, 4), np.uint8)
    for y, l in enumerate(c):
        for x, k in enumerate(l):
            if k != '.':
                a[y, x] = [int(pal[k][q:q + 2], 16) for q in (0, 2, 4)] + [255]
    return a


# ================================================================================================ side on
HEAD = """
.....qqqqqq......
...qqWWWWWwoo....
..qWWWWWWWWWwo...
.qewWWWWWWWWwwo..
.qeewWWWWWWWWwo..
qeeewWWWkKwWwwo..
qefewWWWKKwwNNo..
qeefwwwwWwwWNNno.
qeeffwwsWWWWWWOOo
.efgswwWWWWWwso..
.ogoggswwWWwwo...
..o.ooosswwsoo...
"""
BLINK = """
.....qqqqqq......
...qqWWWWWwoo....
..qWWWWWWWWWwo...
.qewWWWWWWWWwwo..
.qeewWWWWWWWWwo..
qeeewWWWWwwWwwo..
qefewWWkKKkwNNo..
qeefwwwwWwwWNNno.
qeeffwwsWWWWWWOOo
.efgswwWWWWWwso..
.ogoggswwWWwwo...
..o.ooosswwsoo...
"""
HEADUP = """
.....qqqqqq......
...qqWWWWWwoo....
..qWWWWWWWWWwo...
.qewWWWWWWWWwwo..
.qeewWWWkKwWwwNo.
qeeewWWWKKwwWNNno
qefewWWWWwWWWWNOo
qeefwwwWWWWWWWOo.
qeeffwwsWWWWWwso.
.efgswwWWWWWwso..
.ogoggswwWWwwo...
..o.ooosswwsoo...
"""
# the ear blown back, a frame behind the head (2 px further left)
EARBACK = """
.......qqqqqq......
.....qqWWWWWwoo....
....qWWWWWWWWWwo...
..qqewWWWWWWWWwwo..
.qeeewwWWWWWWWWwo..
qeeeefwWWWkKwWwwo..
qfeeffwWWWKKwwNNo..
.ogffgwwwwWwwWNNno.
..oooswwwsWWWWWWOOo
....osswwWWWWWwso..
....osswswwWWwwo...
.....ooooosswwsoo..
"""
# and swung down and forward
EARFWD = """
.....qqqqqq......
...qqWWWWWwoo....
..qWWWWWWWWWwo...
.qwwWWWWWWWWwwo..
.qeewWWWWWWWWwo..
.qeewWWWkKwWwwo..
.qefewWWKKwwNNo..
.qeeffwwWwwWNNno.
.qeeffwsWWWWWWOOo
.qeffgswWWWWWwso.
..qegggswwWWwwo..
..oggoosswwssoo..
...oo............
"""
BODY = """
..qqqqqqqqq............
.qWWWWWWWWWqqqqqo......
qWWWWWwwwwwwwwwwwo.....
qWWWwwwwwwwwwwwwwwo....
qWwwwwwwwwwwwwwwwwo....
qwwwwwwwwwwwwwwwwwo....
owwwwswwwwwswwwwwwo....
owwsssswwssswwwwwo.....
.osssssssssssswwo......
..oooooooooooooo.......
"""
BODYLONG = """
..qqqqqqqqqqq............
.qWWWWWWWWWWWqqqqo.......
qWWWWWWwwwwwwwwwwwwo.....
qWWWwwwwwwwwwwwwwwwwo....
qWwwwwwwwwwwwwwwwwwwo....
owwwwswwwwwwwswwwwwwo....
owwsssswwwsssswwwwwo.....
.ossssssssssssssswo......
..oooooooooooooooo.......
"""
BODYARCH = """
...qqqqqqqqqq........
..qWWWWWWWWWWqqo.....
.qWWWWWWwwwwwwwwo....
qWWWWwwwwwwwwwwwwo...
qWWwwwwwwwwwwwwwwo...
qWwwwwwwwwwwwwwwwo...
qwwwwwwwwwwwwwwwwo...
owwwwswwwwwswwwwwo...
owwsssswwssswwwwo....
.ossssssssssswwo.....
..ooooooooooooo......
"""
BAND = """
YYosswwyyo
YRYYYYYyo.
.YYYPYyo..
..YRYyo...
...Yvo....
"""
BANDFLY = """
YYosswwyy
YRYYYYYy.
YYYPYYy..
YRYYy....
.Yv......
"""
LEG = """
WWww.
WWwwo
wWwso
wwwso
"""
PAW = """
qWWwo
oWWWo
ooooo
"""
TOES = """
qWWwo
.oWWo
..ooo
"""
TAILS = ["""
...qq.q....
..qWWqWqo..
.qWWWWWwwo.
qWWWwwWwwwo
qWWwssowwso
qWwsso.ooo.
.qWwso.....
.qWWso.....
..qWWs.....
""", """
.qq.q......
qWWqWqo....
WWWWWwwo...
WWwwWwwwo..
WWWsoowwso.
qWwwso.oo..
.qWWso.....
..qWWs.....
..qWWs.....
""", """
....qq.q...
...qWWqWqo.
..qWWWWWwwo
..qWWwwWwwo
.qWWwssowwo
.qWWso..oo.
.qWwso.....
.qWWso.....
..qWWs.....
"""]
# in the run the plume streams out behind him
TAILRUN = ["""
..qqqq......
.qWWWWqq....
qWWWWWWWq...
qWWwwWWWWq..
owwsswwWWWq.
.osoooswWWWq
..o...oswWWs
.......owwWs
""", """
............
.qqqq.......
qWWWWqqq....
qWWWWWWWqq..
owwwWWWWWWq.
.oswswwWWWWq
..ooooswwWWs
......oowwWs
"""]


def leg(c, x, y, h, dx, lift, far, toes=False):
    """a short leg from the body down: its top at x, the paw dx on, lifted by lift"""
    foot = y + h - 1 - lift
    n = max(1, foot - 2 - y)
    for j in range(n):
        q = x + round(dx * (j + 1) / (n + 1))
        r = rows(LEG)[min(j, 3)]
        if far:
            r = r.translate(FAR)
        for i, k in enumerate(('o' if far else 'q') + r):
            if k != '.' and 0 <= q - 1 + i < W_:
                c[y + j][q - 1 + i] = k
    put(c, TOES if toes else PAW, x + dx - 1, foot - 2, far)


def dog(legs, head=(0, 0), hd=HEAD, hx0=0, body=0, bd=BODY, bx=0, tail=TAILS[0], tx=-2, ty=-7, th=0, air=0, band=BAND, fore=0, hind=0, over=None):
    """standing or going, side on. legs: near hind, near fore, far hind, far fore: (dx, lift[, on his toes]). fore, hind: the legs' roots moved"""
    c = blank(); G = 37 - air; x0, yb = 13 + bx, G - 14 + body
    g = lambda l: (l + (False,))[:3]
    for x, l in zip((x0 + 4 + hind, x0 + 15 + fore), legs[2:]):
        dx, up, t = g(l); leg(c, x, yb + 7, G - yb - 6, dx, up, True, t)
    put(c, tail, x0 + tx, yb + ty + th)
    if isinstance(bd, tuple):
        put(c, bd[0], x0, yb + bd[1])
    else:
        put(c, bd, x0, yb)
    for x, l in zip((x0 + 1 + hind, x0 + 12 + fore), legs[:2]):
        dx, up, t = g(l); leg(c, x, yb + 7, G - yb - 6, dx, up, False, t)
    hx, hy = 13 + 10 + head[0], G - 14 - 8 + head[1]
    put(c, band, hx + 4, hy + 10); put(c, hd, hx + hx0, hy)
    if over:
        over(c, hx, hy)
    return tidy(c)


FOUR = [(0, 0)] * 4


def stand_E(h=0, tail=0, hd=HEAD, over=None):
    return dog(FOUR, head=(0, h), tail=TAILS[tail], hd=hd, over=over)


# the walk: a small dog's jog. Near hind and far fore together, then the other two; a paw is down four frames and goes back 3 px of ground a
# frame, then swings through. The head nods a frame after the body, the ear and the plume a frame after the head
JOG = [(4, 0), (1, 0), (-2, 0), (-5, 0, True), (-5, 2), (-1, 3), (3, 3), (5, 1)]


def walk_E(i, hd=None, back=False, **kw):
    j = -i % 8 if back else i
    a, b = JOG[j % 8], JOG[(j + 4) % 8]
    bob = [0, 1, 1, 0]
    ears = hd or [(HEAD, 0), (HEAD, 0), (EARFWD, 0), (EARFWD, 0)][i % 4]
    return dog([a, b, b, a], body=bob[i % 4], head=(0, bob[(i - 1) % 4]), hd=ears[0], hx0=ears[1], tail=TAILS[(0, 0, 1, 1)[i % 4]], th=(1, 0, 0, 0)[i % 4], **kw)


# the run: a bound. Hind paws land and push, he flies stretched, the forepaws land and pull through, he gathers. 7 px a frame
def run_E(i):
    up, _u = shear(BODY, [(0, 7, 1), (14, 30, -1)])
    dn, _d = shear(BODY, [(0, 7, -1), (14, 30, 1)])
    F = [dict(legs=[(3, 0), (1, 4), (5, 0), (3, 4)], bd=BODYARCH, body=-1, bx=1, head=(-1, 0), hd=EARFWD, tail=TAILRUN[1], tx=-6, ty=-5),
         dict(legs=[(-4, 0, True), (4, 3), (-2, 0, True), (6, 4)], bd=(up, _u), body=0, head=(1, -1), hd=HEAD, tail=TAILRUN[1], tx=-6, ty=-4),
         dict(legs=[(-6, 2, True), (5, 2), (-4, 3, True), (7, 3)], bd=BODYLONG, body=0, bx=-1, air=2, head=(1, 0), hd=EARBACK, hx0=-2, tail=TAILRUN[0], tx=-6, ty=-5),
         dict(legs=[(-3, 3, True), (4, 0), (-1, 4, True), (6, 0)], bd=(dn, _d), body=0, bx=-1, head=(1, 1), hd=EARBACK, hx0=-2, tail=TAILRUN[0], tx=-6, ty=-7),
         dict(legs=[(0, 4), (-3, 0, True), (3, 3), (-1, 0, True)], bd=(dn, _d), body=0, bx=0, head=(0, 1), hd=EARBACK, hx0=-2, tail=TAILRUN[0], tx=-6, ty=-7),
         dict(legs=[(3, 2), (-3, 3, True), (5, 2), (0, 3, True)], bd=BODYARCH, body=-1, bx=1, air=1, head=(-1, 0), hd=EARFWD, tail=TAILRUN[1], tx=-6, ty=-6)]
    return dog(**F[i])


# ================================================================================================ to us and away
HEAD_S = """
.....qqqqqqq.....
...qqWWWWWWwoo...
..qWWWWWWWWWwwo..
.qeWWWWWWWWWwweo.
qeewWWWWWWWWwwffo
qeewKKWWWKKWwwffo
qeewKKwWwKKwwsfgo
qeefwWNNNNWwwsfgo
qefewWWNnWWWwsfgo
qefsWWWOOWWWwoggo
ogeoWwwwwwwWwogo.
.oooosswwwssoooo.
"""
CHEST_S = """
..qwYYRYYYYyywo..
.qWWwYYYPYyywwwo.
.qWWwwYRYyywwwso.
.qWwwwwYyswwwsso.
.oswwwssssswwwso.
..osswosssoswso..
"""
FOOT_S = """
osWwso
qWWWwo
osWwso
.oooo.
"""
# lifted toward us: the paw's own front, a little bigger, and shade under it
LIFT_S = """
qwwwso
qWWWwo
osssso
.oooo.
"""
HEAD_N = """
.....qqqqqqq.....
...qqWWWWWWwoo...
..qWWWWWWWWwwwo..
.qeWWWWWWWwwwwfo.
qeewWWWWWwwwwsffo
qeewWWWWwwwwwsffo
qeewwWWwwwwwwsfgo
qeefwwwwwwwwssfgo
qefoswwwwwwwsoggo
ogoooYYYYyyyyogo.
.o.qsYYYyyyyoso..
"""
RUMP_N = """
...qwwwwwwwwsso..
..qWwwwwwwwwssso.
.qWwwwwwwwwwwsso.
.qWwwwssssswwsso.
.qWwwwssssswwsso.
.owwwwsossswwwso.
.oswwwsoooswwwso.
"""
PLUME_N = """
..oo...
.oWWoo.
oWWWWWo
oWWWWWo
oWWWWwo
oWWWWwo
oWWWwso
.oWWwo.
..owo..
...o...
"""
FOOT_N = """
osWwso
qWWWwo
osWwso
.oooo.
"""
# lifted going away: the pads show
LIFT_N = """
qWWwso
qwkkwo
oskkso
.oooo.
"""


def ears_S(g, dy):
    """the ears (the three columns at each side) a px up or down, a frame behind the head"""
    return shear(g, [(0, 2, dy), (14, 16, dy)]) if dy else (rows(g), 0)


STAND_S = """
.....qqqqqqq.....
...qqWWWWWWwoo...
..qWWWWWWWWWwwo..
.qeWWWWWWWWWwweo.
qeewWWWWWWWWwwffo
qeewKKWWWKKWwwffo
qeewKKwWwKKwwsfgo
qeefwWNNNNWwwsfgo
qefewWWNnWWWwsfgo
qefsWWWOOWWWwoggo
ogeoWwwwwwwWwogo.
.oooosswwwssoooo.
..qwYYRYYYYyywo..
.qWWwYYYPYyywwwo.
.qWWwwYRYyywwwso.
.qWwwwwYyswwwsso.
.oswwwossoswwwso.
..osWwosssoWwso..
..qWWWwo.oWWWwo..
..osWwso.osWwso..
...oooo...oooo...
"""
STAND_N = """
.....qqqqqqq.....
...qqWWWWWWwoo...
..qWWWWWWWWwwwo..
.qeWWWWWWWwwwwfo.
qeewWWWWWwwwwsffo
qeewWWWWwwwwwsffo
qeewwWWwwwwwwsfgo
qeefwwwwwwwwssfgo
qefoswwwqqwwsoggo
ogoooYYqWWqyyogo.
.o.qsYqWWWWoyso..
..qWwoWWWWwosswo.
.qWWwqWWWwwwowso.
.qWWwqWWwwwsowso.
.qWwwoWwwwwsowso.
.owwwwosWwsowwso.
.oswwwsoooswwwso.
..osWwsossoWwso..
..qWWWwo.oWWWwo..
..osWwso.osWwso..
...oooo...oooo...
"""


def front(feet=((0, 0), (0, 0)), b=0, h=0, ear=0, sway=0, hd=HEAD_S, over=None):
    """toward us. feet: (down the picture, lifted)"""
    c = blank()
    for x, (dy, up) in zip((18, 25), feet):
        for y in range(29 + b, 34 + dy):
            put(c, 'qWWwso', x, y)
        put(c, LIFT_S if up else FOOT_S, x, 34 + dy - 0)
    put(c, CHEST_S, 16 + sway, 28 + b)
    g, lo = ears_S(hd, ear)
    put(c, g, 16, 17 + h + lo)
    if over:
        over(c, 16, 17 + h)
    return c


def behind(feet=((0, 0), (0, 0)), b=0, h=0, ear=0, sway=0, wag=0, plume=PLUME_N, wy=0, hd=HEAD_N, over=None):
    c = blank()
    for x, (dy, up) in zip((18, 25), feet):
        for y in range(29 + b, 34 + dy):
            put(c, 'qWWwso', x, y)
        put(c, LIFT_N if up else FOOT_N, x, 34 + dy)
    if over:
        over(c, 16, 17 + h)
    g, lo = ears_S(hd, ear)
    put(c, g, 16, 17 + h + lo)
    put(c, RUMP_N, 16 + sway, 27 + b)
    if plume is PLUME_N:
        put(c, 'ssssss\nssssss\nssssss\n.ssss.'.replace('\\n', chr(10)), 22 + sway + wag, 28 + b)
    put(c, plume, 21 + sway + wag, 24 + b + wy)
    return c


# where a paw is, frame by frame: 3 px of ground a frame while it is down (0 to 2), then it swings
GO_S = [(1, 0), (-2, 0), (-3, 1), (-3, 1), (-2, 1), (-2, 1), (-1, 1), (0, 1)]
GO_N = [(-2, 0), (1, 0), (0, 1), (-1, 1), (-2, 1), (-3, 1), (-3, 1), (-3, 1)]


def stand_S(h=0, hd=None, over=None):
    c = blank()
    put(c, STAND_S, 16, 17, cut=(11, 20)); put(c, hd or rows(STAND_S)[:12], 16, 17 + h)
    if over:
        over(c, 16, 17 + h)
    return c


def stand_N(h=0, over=None, **k):
    c = blank()
    if over:
        over(c, 16, 17 + h)
    put(c, STAND_N, 16, 17, cut=(9, 20)); put(c, rows(STAND_N)[:10], 16, 17 + h)
    return c


def walk_S(i, back=False, **kw):
    j = -i % 8 if back else i
    return front([GO_S[j % 8], GO_S[(j + 4) % 8]], b=(0, 1, 0, 0)[i % 4], h=(-1, 0, 0, -1)[i % 4], ear=(0, -1, 0, 1)[i % 4], **kw)


def walk_N(i, back=False, **kw):
    j = -i % 8 if back else i
    kw.setdefault('wag', (-1, -1, 0, 1, 1, 1, 0, -1)[i % 8])
    return behind([GO_N[j % 8], GO_N[(j + 4) % 8]], b=(0, 1, 0, 0)[i % 4], h=(-1, 0, 0, -1)[i % 4], ear=(0, -1, 0, 1)[i % 4], **kw)


# ================================================================================================ sitting, lying, eating
PAL.update({'0': '2e1a01', '4': '3d2a26', '5': 'e4dccd', '6': 'b7862f', '7': '5b5661', '8': 'fffaf0', '9': '857c7a'})
SITBODY_E = """
..............qWWWwwwwwo....
.............qWWWwwwwwwwo...
............qWWWWwwwwwwwo...
...........qWWWWwwwwwwwwo...
..........qWWWWwwwwwwwwwo...
.........qWWWWWwwswwwswwo...
...qq...qWWWWwwsswwwwswso...
..qWWqq.qWWWwwsddsswwwwso...
.qWWWWWqWWWwwdWWWWdswqWwo...
qWWwwwWqWWWwdWWWWWWdsqWwso..
qWwwsswqWWWwdWWWWWWwdqWwso..
owwsoqwqwWWwdWWWWWwwdqWWso..
.osswwwwqwWwwdwWWwwsdqWWWwo.
..osssswoswwwwoWWWWWwoWWWwwo
...oooooooooooooooooooooooo.
"""
SITBODY_S = """
....qwYYRYYYYyywo....
...qWWwYYYPYyywwwo...
..qWWWwwYRYyywwwwso..
..qWWWwwwYyswwwwwso..
.qWWwqWWwwsWWwwowwso.
.qWWwqWWwwsWWwwowwso.
qWWWwqWWwwsWWwwowwwso
qWWwsqWWwwoWWwwosWwso
owWWwqWWWwoWWWwoWWwso
.oWWwooWWwooWWwooWWo.
..ooo..ooo..ooo..oo..
"""
HEAD_SU = """
.....qqqqqqq.....
...qqWWWWWWwoo...
..qWWWWWWWWWwwo..
.qeWWWWWWWWWwweo.
qeewKKWWWKKWwwffo
qeewKKwNwKKwwwffo
qeewWWNNNNWwwsfgo
qeefwWWNnWWWwsfgo
qefewWWOOWWWwsfgo
qefswWWWWWWwwoggo
ogeoWwwwwwwWwogo.
.oooosswwwssoooo.
"""
SITHALF_S = """
...qwYYRYYYYyywo...
..qWWwYYYPYyywwwo..
..qWWwwYRYyywwwso..
.qWWwwwwYyswwwwwso.
.qWWWwwwwwwwwwwwso.
.qWWwqWWwsWWwowwso.
.qWWwqWWwsWWwowwso.
.owWwqWWwoWWwoWwso.
.oWWwoWWwoWWwoWWwo.
..oooooooooooooooo.
"""
# lying side on, the plume laid along his rump
PLUMELAY = """
...qqq....
.qqWWWqq..
qWWWWWWWo.
qWWwwwWWwo
qWwwsddwwo
owwsddswwo
owwwsswwso
.osswwwso.
..oooooo..
"""
# digging: a foreleg stretched out past his chin, into the hole
FORE_OUT = """
qqqq........
WWWWqqqq....
wWWWWWWWqqo.
swwwWWWWWWwo
.oosswwWWWwo
....oooooooo
"""
# his head on one side, listening to you
HEAD_T = """
.......qqqqqq......
....qqqWWWWWWoo....
...qWWWWWWWWWwwo...
..qeWWWWWWWWWwwwo..
.qeewWWWWWWWWwwweo.
.qeewKKWWWWWWwwwffo
qeefwKKWWWKKWwwsffo
qeefwwWNNwKKWwwsfgo
qefgwWWNNNWWWwwsfgo
qefgswWWNnWWWwsffgo
.oggswwWOOWWWwsogo.
..ooosWwwwwWwwoogo.
.....osswwwwsoooo..
......ooosssoo.....
"""
# and against your shin, his eyes shut
HEAD_L = """
.......qqqqqq......
....qqqWWWWWWoo....
...qWWWWWWWWWwwo...
..qeWWWWWWWWWwwwo..
.qeewKKWWWWWWwwweo.
.qeeKWWKWWKKWwwwffo
qeefwWWWWKWWKwwsffo
qeefwwWNNWWWwwwsfgo
qefgwWWNNNWWWwwsfgo
qefgswWWNnWWWwsffgo
.oggswwWOOWWWwsogo.
..ooosWwwwwWwwoogo.
.....osswwwwsoooo..
......ooosssoo.....
"""
LEANBODY = """
....qwYYRYYYYyywwo...
...qWWwYYYPYyywwwwo..
..qWWWwwYRYyywwwwso..
..qWWWwwwYyswwwwwwso.
.qWWWwqWWwwsWWwwowwso
.qWWwwqWWwwsWWwwowwso
qWWWwqWWwwsWWwwowwwso
qWWwsqWWwwoWWwwoswwso
owWWwqWWWwoWWWwoWWwso
.oWWwooWWwooWWwooWWwo
..ooo..ooo..ooo..ooo.
"""
# asleep: a round heap of fur, his nose on his paws, the plume round him
HEAP = """
......qqqqqqqq............
....qqWWWWWWWWqqq.........
...qWWWWWWWWWWWWWqq.......
..qWWWWWWWWWWWWWWwwqqq....
.qWWWWWWWWWWWWWWwwwwwwq...
.qWWWWWWWWWWWwwwwwwwwwwo..
qWWWWWWwwwdddwwwwwwwwwwo..
qWWWWwwwwdWWWdwwwwwwwwwo..
qWWwwwwwdWWWWWdwwwwwwwso..
owwwwwwdWWWWWWdwwwwwwsso..
owwwwwwdWWWWWwdwwwwsssss..
.osssssoWWWWWWwossssssss..
..oooooooooooooooooooooo..
"""
PAWS = """
.qqqqqqqq..
qWWWwWWWWo.
owWWswWWWwo
.oooooooooo
"""
# lying, his head up
LOAF = """
...................qWWwwwo....
....qqqqqqq......qqWWwwwwwo...
..qqWWWWWWWqqqqqqWWwwwwwwwo...
.qWWWWWWWWWWWWwwwWwwwwwwwwso..
qWWWWWWWWWwwwwwwwwwwwwwwwwso..
qWWWWWwwwwwwwwwwwwwwwwwwwwso..
qWWWWwwwdddwwwwwwwwwwwwwwsso..
qWWwwwwdWWWddwwwwwwwwwwwsqqqq.
qwwwwwdWWWWWWdwwwwwwwwsqWWWWWo
owwwwwdWWWWWwdwwwwwwssqWWWwWWWo
.osssssoWWWWWWossssssowwwswwwo
..oooooooooooooooooooooooooooo.
"""
# flat on the boards, the plume behind him: down, and up
FLAT = """
.....qqqqqqqqqq............
...qqWWWWWWWWWWqqqqqq......
..qWWWWWWWWWWWWWwwwwwww....
.qWWWWWWWWWWwwwwwwwwwwww...
.qWWWWWwwwwwwwwwwwwwwwww...
.qWWWwwwwdddwwwwwwwwwwww...
.qWWwwwwdWWWddwwwwwwwwww...
.owwwwwdWWWWWWdwwwwwwsss...
.owwwwwdWWWWWwdwwwwsssss...
..osssssoWWWWWWossssssss...
...oooooooooooooooooooooo..
"""
PLUMEDOWN = """
...qqqq....
.qqWWWWqq..
qWWWwwWWWww
qWwwwwwwwww
owwsswwwssw
.ossoosssss
..oo..ooooo
"""
PLUMEUP = """
...qqq.....
.qqWWWqq...
qWWWWWWWq..
qWwwwWWWWq.
owwsswWWWWq
.osooswWWWw
..o..owWWWw
.....oswWWw
......owwww
.......osww
"""
# lying toward us: the body off to one side under one back line, his chin on his paws
HEAP_S = """
..........qqqqqq........
.......qqqWWWWWWqqq.....
.....qqWWWWWWWWWWWWqo...
....qWWWWWWWWWWWWWwwwo..
...qWWWWWWWWWWWWwwwwwwo.
...qWWWWWWWWwwwwwwwwwwo.
..qWWWWWWwwwwwdddwwwwwso
..qWWWWwwwwwddWWWddwwwso
..qWWwwwwwwdWWWWWWWdwwso
..qWwwwwwwwdWWWWWWWwdsso
..qwwwwwwwwdWWWWWWwwdsso
..owwwwwwssqwWWWWwwsdso.
...ossssssoWWWWWWwwosso.
....ooooooooooooooooooo.
"""
SLEEP_S = """
.....qqqqqqq.....
...qqWWWWWWwoo...
..qWWWWWWWWWwwo..
.qeWWWWWWWWWwweo.
qeewWWWWWWWWwwffo
qeekWWkWWkWWkwffo
qeewKKWWWWKKwsfgo
qeefwWWWWWWWwsfgo
qefewWNNNNWWwsfgo
qefswWWNnWWWwoggo
ogeowwWOOWWwwogo.
.ooosswwwwwsoooo.
"""
PAWS_S = """
.qWWWo.qWWwo.
qWWWWwoWWWWwo
osWsWsosWsWso
.oooooooooooo
"""
CHESTLIE_S = """
.qwYYRYYYYyywo.
qWWwYYYPYyywwwo
qWWwwYRYyywwwso
owwwwwYyswwwwso
.ossssssssssso.
"""
BOWLBACK = """
...000000000...
.0044444444400.
054466666664450
"""
BOWLEMPTY = """
...000000000...
.0044444444400.
054444777444450
"""
BOWLFRONT = """
05...........50
055555555555550
.0989999977770.
.0989999977770.
..09999777770..
...000000000...
"""
DRAPE = """
yYYYYYvo
.YYPYYvo
..yYYvo.
...yvo..
"""
# his nose in the bowl
HEADEAT = """
....qqqqqq......
..qqWWWWWWwo....
.qwWWWWWWWWwo...
.qeeWWWWWWWWwo..
qeeewWWWWWWWwwo.
qeefewWWWWWWWwo.
qeeffwWWWkkWWwwo
qfeffgwWWWKkkwwo
.qfffgswWWWWWwwo
.oggggoswWWWwNNo
..oooo.oswwWNNNo
........oswwWOO.
.........ooooo..
"""
HEADDOWN = """
.....qqqqqq......
...qqWWWWWwoo....
..qWWWWWWWWWwo...
.qewWWWWWWWWwwo..
.qeewWWWWWWWWwo..
qeeewWWWWwWWwwo..
qefewWWWkkwwwwo..
qeefwwwwKKwwNNo..
qeeffwwswWwWNNNo.
.efggswwWWWWNNOo.
.ogoggswwWWWWOo..
..o.ooosswwsoo...
"""


def sit_E(hd=HEADUP, h=0, drop=0, tail=True):
    """sitting side on; drop: rows taken out of him on the way down"""
    c = blank(); g = rows(SITBODY_E)
    if drop:
        g = g[:5] + g[5 + drop:]
    put(c, g, 8, 38 - len(g))
    put(c, BAND, 26, 24 + h + drop); put(c, hd, 22, 14 + h + drop)
    return c


def sit_S(hd=HEAD_SU, h=0, dx=0):
    c = blank(); put(c, SITBODY_S, 14, 27); put(c, hd, 16 + dx, 15 + h)
    return c


def half_S():
    c = blank(); put(c, SITHALF_S, 15, 28); put(c, rows(STAND_S)[:12], 16, 16)
    return c


def lean_E(h=0, half=False):
    c = blank()
    if half:
        put(c, SITBODY_S, 14, 27); put(c, HEAD_L, 16, 14)
    else:
        put(c, LEANBODY, 15, 27); put(c, HEAD_L, 18, 14 + h)
    return c


def lay(c, g, x, deep=False, at=4):
    """a lying body on the ground line; deep: he breathes in, one row more in his back"""
    g = rows(g)
    if deep:
        g = g[:at] + [g[at]] + g[at:]
    put(c, g, x, 38 - len(g))


def lie_E(deep=False):
    c = blank(); lay(c, HEAP, 8, deep); put(c, PLUMELAY, 5, 29); put(c, PAWS, 30, 34); put(c, BLINK, 23, 24 - deep)
    return c


def watch_E(deep=False, h=0, hd=HEAD):
    c = blank(); lay(c, LOAF, 8, deep, 5); put(c, PLUMELAY, 5, 29); put(c, BAND, 26, 27 + h); put(c, hd, 22, 17 + h)
    return c


def thump_E(up):
    c = blank(); lay(c, FLAT, 9)
    put(c, PLUMEUP if up else PLUMEDOWN, 1 if up else 0, 25 if up else 31)
    put(c, PAWS, 30, 34); put(c, HEAD, 23, 24)
    return c


def lie_S(deep=False):
    c = blank(); lay(c, HEAP_S, 19, deep, 5); put(c, PAWS_S, 12, 34); put(c, SLEEP_S, 10, 24 - deep)
    return c


DOWNHEAP = """
........qqqqq....
......qqWWWWWqo..
....qqWWWWWWwwwo.
...qWWWWWwwwwwwwo
...qWWWWwdddwwwso
...qWWWwdWWWdwwso
...qWwwdWWWWWdwso
...owwwdWWWWwdsso
....osssoWWWwosso
.....ooooooooooo.
"""


def down_S():
    """on the way down: his rump goes out to one side, the head over the other"""
    c = blank(); put(c, DOWNHEAP, 20, 28); put(c, CHESTLIE_S, 14, 30); put(c, PAWS_S, 15, 34); put(c, HEAD_SU, 13, 18)
    return c


def watch_S(deep=False, h=0):
    c = blank(); lay(c, HEAP_S, 19, deep, 5); put(c, CHESTLIE_S, 11, 30); put(c, PAWS_S, 12, 34); put(c, HEAD_SU, 10, 19 + h)
    return c


BOWL_X = 37      # the middle column of his bowl: 13 px before his feet's middle


def bowl_only(full=True):
    c = blank(); b = BOWLBACK if full else BOWLEMPTY
    put(c, b, BOWL_X - 7, 30); put(c, BOWLFRONT, BOWL_X - 7, 32)
    return c


def eat_E(kind, tail=0):
    """0, 1 his nose in it; 2 half up; 3, 4 he looks up"""
    c = blank(); dn, lo = shear(BODY, [(12, 30, 1)])
    for x in (17, 28):
        leg(c, x, 31, 7, 0, 0, True)
    put(c, TAILS[tail], 11, 16)
    put(c, dn if kind < 3 else BODY, 13, 23)
    for x in (14, 25):
        leg(c, x, 30, 8, 0, 0, False)
    put(c, BOWLBACK, BOWL_X - 7, 30)
    if kind < 2:
        put(c, DRAPE, 25, 29)
        put(c, HEADEAT, 25, 21 + kind)
    elif kind == 2:
        put(c, BAND, 27, 29); put(c, HEADDOWN, 23, 19)
    else:
        h = kind - 3
        put(c, BAND, 27, 25 - h); put(c, HEAD, 23, 15 - h)
    put(c, BOWLFRONT, BOWL_X - 7, 32)
    return c


# ================================================================================================ growling, wary, digging, the leaf
# he makes himself big: every hair stands out, his head comes down and forward, two small teeth. Brave, not wicked
BODYG = """
...q.qq.qq.qq.qq.........
.qqWqWWqWWqWWqWWqqq......
qWWWWWWWWWWWWWWWWWWqq....
.qWWWWWWWWwWWWwwWWwwwo...
qWWWwwwwwwwwwwwwwwwwwwo..
qWwwwwwwwwwwwwwwwwwwwwo..
.qwwwswwwwwswwwwswwwwwo..
owwssswwsswsswwssswwwso..
.owsosswsssosswsoswwso...
..o.ososososososoosoo....
"""
HEADG = """
.......qqqqqq......
.....qqWWWWWwoo....
...qqWWWWWWWWwwo...
.qqeewWWWWWWWWwwo..
qeeeewwWkWWWWWwwo..
qfeeffwWWkKWWwwNNo.
.ogffgwwWKKwWwWNNno
..ooowwwwWwwsWWWOOo
...qWwwwwwwOOOOiOo.
...owswwwwwwwwwwwo.
....oosswswwwwwso..
......ooosssssoo...
"""
TAILG = """
...qq.....
..qWWqq...
.qWWWWWo..
qWWWWWwso.
qWWWWwwso.
.qWWWwwso.
qWWWWwso..
.qWWwwso..
..qWWWso..
...qWWs...
"""
GROWL_S = """
.......qqqqqqqq.......
.....qqWWWWWWWWoo.....
....qWWWWWWWWWWWwo....
...qWWWWWWWWWWWWwwo...
..qewkWWWWWWWWkwwweo..
.qeefwkkWWWWkkwwwsffo.
.qeffwKKWWWWKKwwwsfgo.
.qfggwKKWNNWKKwwwsggo.
..ooqWWWNNNNWWwwsooo..
...qWWWWWNnWWWwwwso...
..qWWwwOiOOiOwwwwwso..
..qWWwwwwwwwwwwwwwso..
"""
GROWL_SB = """
.qWWWwYYswwwwsyywwwso.
.qWWWwyYYRYYYYyvwwwso.
qWWWWwwyYYYPYyvwwwwwso
qWWWwwwwyYRYyvwwwwwwso
.qWWwswwwyYyvwwwswwso.
qWWWwsowwswwswwosWwwso
qWWwso.osssssso.osWwso
qWWWwo..oooooo..oWWWwo
osWwso..........osWwso
.oooo............oooo.
"""
# his tail down
TAILLOW = """
....qq
..qqWW
.qWWWw
qWWWws
qWWwso
qWwwo.
owwso.
.oso..
..o...
"""
PLUMELOW_N = """
..WWw..
..WWwo.
.qWWwo.
qWWWwso
qWWWwso
qWWWwso
qWWwwso
.qWwso.
.owwso.
..ooo..
"""
HOLE = """
.1222222222221..
1221111111112221
.11111111111111.
"""
PILE1 = """
.122.
12331
11111
"""
PILE2 = """
..122..
.12332.
1233321
1111111
"""
CLODS1 = """
........
........
........
....33..
.33.31..
131.....
.1......
"""
CLODS2 = """
..33....
..31....
........
......3.
.33...1.
.31.....
"""
LEAF_S = """
....oooooooooooooo...
..ooLLLLLLLLlllllloo.
.oLLllllllllllllllllo
oLlooooooooooooooollo
oLo...qWWwwwo....olo.
oo.....ooooo.....olo.
..................o..
"""
LEAF_E = """
....ooo.
..ooLllo
.oLLLllo
oLLlooLo
oLlo.olo
oLlo.olo
oLlo..o.
olo.....
.o......
"""
LEAF_N = """
.oo................oo..
oLlo..............olLo.
oLlo..............ollo.
olo................olo.
.o..................o..
"""


def growl_E(i, legs=None, body=0):
    """still: the breath goes through his whole coat"""
    return dog(legs or [(-2, 0), (2, 0), (-1, 0), (3, 0)], bd=BODYG, bx=-1, body=body - 1 + i, head=(1, 3 + i), hd=HEADG, hx0=-2, tail=TAILG, tx=-3, ty=-8)


# going backward, growling: short steps, 2 px of ground a frame
CREEP = [(3, 0), (1, 0), (-1, 0), (-3, 0), (-3, 1), (-1, 2), (1, 2), (3, 1)]


def back_E(i):
    a, b = CREEP[-i % 8], CREEP[(4 - i) % 8]
    return growl_E((0, 0, 1, 1)[i % 4], [a, b, b, a])


def growl_S(i):
    c = blank(); put(c, GROWL_SB, 13, 28); put(c, GROWL_S, 13, 16 + i)
    return c


# from behind he is the dog of stand N, tense: head lower, legs apart, the coat on his shoulders and his plume on end
HEAD_GN = """
.....qqqqqqq.....
...qqWWWWWWwoo...
..qWWWWWWWWwwwo..
.qeWWWWWWWwwwwfo.
qeewWWWWWwwwwsffo
qeewWWWWwwwwwsffo
qeewwWWwwwwwwsfgo
qeefwwwwwwwwssfgo
qefoswwwwwwwsoggo
ogooYYYYYyyyyyogo
.oqsYYYYyyyyyvso.
"""
RUMP_GN = """
...qWwwwwwwwwwwsso...
..qWWwwwwwwwwwwwsso..
..qWWwwwwwwwwwwwsso..
..qWWwwwwwwwwwwwsso..
..qWWwwssssswwwwsso..
..qWwwsssssssswwsso..
..oWwwssoooossswsso..
"""
PLUME_GN = """
...o.o...
..oWoWo..
..oWWWo..
.oWWWWwo.
oWWWWWWwo
.oWWWWwo.
oWWWWWwwo
.oWWwwso.
..oWwso..
...ooo...
"""


def growl_N(i, feet=((0, 0), (0, 0)), wag=0):
    c = blank()
    for x, (dy, up) in zip((17, 26), feet):
        for y in range(30, 34 + dy):
            put(c, 'qWWwso', x, y)
        put(c, LIFT_N if up else FOOT_N, x, 34 + dy)
    put(c, RUMP_GN, 14, 27)
    # the hair on end: single points out of the line of his shoulders
    for x, y, q in ((15, 29, 'q'), (15, 31, 'q'), (33, 28, 'o'), (33, 30, 'o'), (33, 32, 'o')):
        put(c, q, x, y)
    put(c, HEAD_GN, 16, 18 + i)
    put(c, PLUME_GN, 20 + wag, 25 + i)
    return c


# 2 px of ground a frame, backward: a planted paw goes up the picture under him
CREEP_N = [(0, 0), (-2, 0), (-4, 0), (-4, 1), (-4, 1), (-3, 1), (-2, 1), (-1, 1)]


def back_N(i):
    return growl_N((0, 1, 1, 0)[i % 4], [CREEP_N[i], CREEP_N[(i + 4) % 8]], (-1, -1, 0, 0, 1, 1, 0, 0)[i])


def wary_E(h=0):
    dn, lo = shear(BODY, [(0, 5, 1), (13, 30, 1)])
    c = blank()
    leg(c, 16, 31, 7, 1, 0, True); leg(c, 27, 31, 7, 5, 0, True)
    put(c, TAILLOW, 9, 24); put(c, dn, 12, 23)
    leg(c, 13, 31, 7, 1, 0, False); leg(c, 24, 31, 7, 5, 0, False)
    put(c, BAND, 25, 28 + h); put(c, EARBACK, 19, 18 + h)
    return c


def wary_N(h=0):
    return behind(h=h, plume=PLUMELOW_N, wy=3)


def dig_E(i):
    """rump up, nose down over the hole: one forepaw out past his chin, the other raked back, and the soil goes out behind him. Last he stops, to listen"""
    a, stop = i % 2, i == 6
    c = blank(); bd, lo = shear(BODY, [(5, 8, 1), (9, 12, 2), (13, 16, 3), (17, 30, 4)])
    put(c, PILE2 if i > 2 else PILE1, 0, 35 if i > 2 else 36)
    put(c, HOLE, 29, 36)
    if not stop:
        put(c, CLODS2 if a else CLODS1, 0, 28)
    leg(c, 12, 29, 9, 0, 0, True)
    if a:
        put(c, FORE_OUT, 28, 31, far=True)
    else:
        leg(c, 23, 32, 6, 0, 1, True)
    put(c, TAILS[(0, 1, 2, 1, 0, 1, 0)[i]], 7, 14 + (a and not stop)); put(c, bd, 9, 21)
    leg(c, 9, 28, 10, -1, 0, False)
    if a or stop:
        leg(c, 21, 32, 6, 0, 0 if stop else 1, False)
    if stop:
        leg(c, 26, 32, 6, 2, 0, True); put(c, BAND, 26, 29); put(c, HEAD, 22, 19)
    else:
        put(c, DRAPE, 20, 31); put(c, HEADEAT, 20, 21 + a)
        if not a:
            put(c, FORE_OUT, 26, 32)
    return c


def leafed(kind, sway=0):
    """what he carries is in his mouth: over the lower lip, under the nose"""
    if kind == 'E':
        return lambda c, x, y: put(c, LEAF_E, x + 11, y + 8)
    if kind == 'S':
        return lambda c, x, y: (put(c, LEAF_S, x - 2, y + 9))
    return lambda c, x, y: put(c, LEAF_N, x - 3, y + 9)




# ================================================================================================ the clips, in the rows of the sheet
LS, LE, LN = leafed('S'), leafed('E'), leafed('N')
CLIPS = {
    'stand': {'S': [(stand_S(), 900), (stand_S(-1), 900)], 'E': [(stand_E(), 900), (stand_E(-1), 900)], 'N': [(stand_N(), 900), (stand_N(-1), 900)]},
    'tail': {'E': [(stand_E(tail=t), ms) for t, ms in ((1, 120), (0, 90), (2, 120), (0, 90))], 'N': [(behind(wag=w), ms) for w, ms in ((-2, 120), (0, 90), (2, 120), (0, 90))]},
    'walk': {'E': [(walk_E(i), 36) for i in range(8)], 'S': [(walk_S(i), 36) for i in range(8)], 'N': [(walk_N(i), 36) for i in range(8)]},
    'trot': {'E': [(run_E(i), 48) for i in range(6)]},
    'sit': {'E': [(stand_E(), 130), (sit_E(HEAD, drop=3), 130), (sit_E(HEADUP), 1200), (sit_E(HEAD), 1200)], 'S': [(stand_S(), 130), (half_S(), 130), (sit_S(), 1200), (sit_S(HEAD_T, -1, -1), 1200)]},
    'lie': {'E': [(sit_E(HEAD), 200), (sit_E(HEAD, drop=3), 150), (watch_E(), 240), (lie_E(), 1600), (lie_E(True), 1500)],
            'S': [(sit_S(), 200), (down_S(), 150), (watch_S(), 240), (lie_S(), 1600), (lie_S(True), 1500)]},
    'eat': {'E': [(eat_E(0), 170), (eat_E(1, 1), 140), (eat_E(0), 170), (eat_E(1, 1), 140), (eat_E(2), 130), (eat_E(3, 2), 700), (eat_E(4), 260), (eat_E(2), 130)]},
    'lean': {'E': [(sit_S(), 200), (lean_E(half=True), 200), (lean_E(), 1800), (lean_E(-1), 1500)]},
    'bowl': {'E': [(bowl_only(), 1000)]}, 'empty': {'E': [(bowl_only(False), 1000)]},
    'watch': {'E': [(watch_E(), 1600), (watch_E(True), 1500)], 'S': [(watch_S(), 1600), (watch_S(True), 1500)]},
    'leaf': {'S': [(stand_S(h, over=LS), 900) for h in (0, -1)], 'E': [(stand_E(h, over=LE), 900) for h in (0, -1)], 'N': [(stand_N(h, over=LN), 900) for h in (0, -1)]},
    'wary': {'E': [(wary_E(), 1100), (wary_E(-1), 900)], 'N': [(wary_N(), 1100), (wary_N(-1), 900)]},
    'back': {'E': [(back_E(i), 120) for i in range(8)], 'N': [(back_N(i), 120) for i in range(8)]},
    'thump': {'E': [(thump_E(0), 320), (thump_E(1), 220)]},
    'dig': {'E': [(dig_E(i), 700 if i == 6 else 95) for i in range(7)]},
    'growl': {'E': [(growl_E(0), 200), (growl_E(1), 140)], 'S': [(growl_S(0), 200), (growl_S(1), 140)], 'N': [(growl_N(0), 200), (growl_N(1), 140)]},
    'leafwalk': {'S': [(walk_S(i, over=LS), 36) for i in range(8)], 'E': [(walk_E(i, over=LE), 36) for i in range(8)], 'N': [(walk_N(i, over=LN), 36) for i in range(8)]},
}
PX = {'walk': 3, 'leafwalk': 3, 'back': 2, 'trot': 7}      # px of ground a frame
BY_ROW = ('walk', 'leafwalk', 'back')
CLOTH = 'YyvRPT'
# after dark: no red is left on him (a dark red mark at his throat could be taken for a wound), and the little tag on the cloth is bright
NIGHT = {'R': 'd9a441', 'P': '9a86d6', 't': 'ffd45e'}


def tag_of(c):
    """where the tag on his bandana catches the light: the lowest row of the cloth with the bright letter in it"""
    at = [(y, x) for y in range(H_) for x in range(W_) if c[y][x] in CLOTH]
    if len(at) < 9:
        return None
    y = max(y for y, x in at if c[y][x] in 'YyRPT' and sum(1 for b, a in at if b == y) >= 2)
    xs = [x for b, x in at if b == y]
    return xs[(len(xs) - 1) // 2], y


def eyes_of(c):
    """his eyes, left to right, their upper row"""
    at = sorted((x, y) for y in range(H_) for x in range(W_) if c[y][x] == 'K')
    g = []
    for x, y in at:
        if g and x - g[-1][-1][0] <= 1:
            g[-1].append((x, y))
        else:
            g.append([(x, y)])
    return [v for e in g for v in (int(np.mean([x for x, _ in e]) + .5), min(y for _, y in e))]


def build():
    """(day, night, the table's part, the tags, the cells by row)"""
    T, tags, R = {}, [], []
    for clip, fs in CLIPS.items():
        T[clip] = {'ms': [ms for _, ms in fs['E']], 'px': PX.get(clip, 0), 'row': {}}
        for f, fr in fs.items():
            for g in ('E', 'W') if f == 'E' else (f,):
                cells = []
                for c, _ in fr:
                    c = [l[:] for l in c]
                    seal(c)
                    if g == 'W':
                        c = relight(c); seal(c)
                    cells.append(c)
                T[clip]['row'][g] = [len(R), len(cells)] + ([PX[clip]] if clip in BY_ROW else [])
                row = []
                for c in cells:
                    q = tag_of(c) if clip not in ('bowl', 'empty', 'thump') and not (clip.startswith('leaf') and g == 'S') and g != 'N' and not (clip == 'lie' and len(row) > 2) else None
                    row.append(list(q) if q else 0)
                    if clip == 'watch':
                        row[-1] += eyes_of(c)
                tags.append(row); R.append((clip, g, cells))
    day = np.zeros((40 * len(R), 48 * 8, 4), np.uint8); dark = day.copy()
    for r, (clip, g, cells) in enumerate(R):
        for i, c in enumerate(cells):
            day[r * 40:r * 40 + 40, i * 48:i * 48 + 48] = img(c)
            n = [[k if k in 'RP' else '.' for k in l] for l in c]
            q = tags[r][i]
            if q:
                n[q[1]][q[0]] = 't'
            dark[r * 40:r * 40 + 40, i * 48:i * 48 + 48] = img(n, NIGHT)
    return day, dark, T, tags, R


def check(R):
    bad = []
    for clip, g, cells in R:
        for i, c in enumerate(cells):
            on = {(x, y) for y in range(H_) for x in range(W_) if c[y][x] != '.' and c[y][x] not in '0456789123'}
            left, parts = set(on), []
            while left:                                       # nothing of him comes off
                st = [left.pop()]; n = 0
                while st:
                    x, y = st.pop(); n += 1
                    for q in ((x + a, y + b) for a in (-1, 0, 1) for b in (-1, 0, 1)):
                        if q in left:
                            left.remove(q); st.append(q)
                parts.append(n)
            if len(parts) > 1 and clip not in ('bowl', 'empty') and not (clip.startswith('leaf') and g == 'N'):
                bad.append((clip, g, i, 'in pieces', sorted(parts)))
            lone = [(x, y, c[y][x]) for x, y in on if c[y][x] in 'WwsdeEfg' and not any(0 <= x + a < W_ and 0 <= y + b < H_ and c[y + b][x + a] in 'Wwsdefg' for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
            if len(lone) > 3:
                bad.append((clip, g, i, 'lone', lone[:8]))
            low = max([y for x, y in on] or [0])
            if clip in ('stand', 'tail', 'sit', 'lie', 'eat', 'lean', 'watch', 'leaf', 'wary', 'thump', 'growl') and low != 37:
                bad.append((clip, g, i, 'lowest row', low))
            if c in cells[max(0, i - 1):i]:
                bad.append((clip, g, i, 'same as the one before'))
            red = sum(k == 'R' for l in c for k in l); cloth = sum(k in CLOTH for l in c for k in l)
            if red and cloth < 6:
                bad.append((clip, g, i, 'red without its cloth', cloth))
    # a planted paw goes back by just the ground covered
    for nm, t, px in (('jog', [p[0] for p in JOG if p[1] == 0], 3), ('creep', [p[0] for p in CREEP if p[1] == 0], 2)):
        if any(a - b != px for a, b in zip(t, t[1:])):
            bad.append((nm, t))
    for nm, t, px in (('toward', GO_S, -3), ('away', GO_N, 3), ('back away', CREEP_N, -2)):
        t = [p[0] for p in t if p[1] == 0]
        if any(b - a != px for a, b in zip(t, t[1:])):
            bad.append((nm, t))
    return bad
