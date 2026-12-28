"""what the drawings of the benches and the made furniture share: canvas, ramps, small tools (the painted rooms' own kit, ../reset)"""
import os, sys
S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, S + '/../reset'); sys.path.insert(0, S)
import numpy as np
import roomkit_f as K
from garage_f import bar, disc
from carp_f import P, stamp, grain, curl, BEE, OAK, CHR, WAL, IRN, STL, RED, GRN, PAP, BLU, SHV
Cv, M, OUT, grid, rect, ell, poly, edge, BRS = K.Cv, K.M, K.OUT, K.grid, K.rect, K.ell, K.poly, K.C.Y.edge, K.BRS
COP = ['#4a2014', '#7c3a22', '#b05c34', '#d6824c', '#f0ac74', '#ffd8ac']                        # copper
EBN = ['#17121a', '#241c24', '#352a30', '#4b3c40', '#6d5a58', '#98847a']                        # ebonised pear
PIN = ['#4a2c1a', '#7c5230', '#a97a48', '#cc9f66', '#e4c18a', '#f4dcae']                        # pine, planed
OLD = ['#2b1a14', '#4a3024', '#664636', '#83604a', '#a07c60', '#c0a080']                        # old oak, grey with handling


def clr(c, *R):
    for (x0, y0, x1, y1) in R:
        c.a[y0:y1 + 1, x0:x1 + 1] = 0


SAWGRIP = '''
....OOOOOOO......
..OOaaaaaabOO....
.OabbbbbbbbbbO...
OOabOOOOOObbbcO..
OabO.....ObbbcO..
OOO.......ObbcO..
..........ObbcO..
.OOOOOOOOObbbcO..
OabbbbbbbbbbbccOO
ObbpbbbbbpbbbccbO
OSSbbbbbbbbbcOOO.
OSSSSbbbbbbcO....
.OSSSSSSbbcO.....'''
TAILS = '''
OOOOO.OOOOOO.OOOOO
OaaaO.OabbbO.ObbcO
OaaaO.OabbbO.ObbcO
OaaaO.OabbbO.ObbcO
OaaO...OabO...ObcO
OaaO...OabO...ObcO
OaabOOOabbbOOObbcO
Oaabbbbbbbbbbbbbcc'''
HSAW = '''
.........................OOOOOO.
OOOOOOOOOOOOOOOOOOOOOOOOOabbbbbO
OwwwwwwwwwwwwwwwwwwwwwwwwabOOObO
OssssssssssssssssssssssssbO..ObO
.OOssssssssssssssssssssssbO..ObO
...OOszszszszszszszszszszbbOObcO
.....OOOOOOOOOOOOOOOOOOOOObbbccO
..........................OOOOO.'''
HAMMER = '''
.OOOOOO..
OwssssOO.
OsszOssO.
.OOaOOOO.
..OaO....
..OaO....
..OaO....
..ObO....
..ObO....
..ObO....
..ObO....
.OabO....
.OabO....
.OabO....
.OccO....
..OO.....'''
SPANNER = '''
OO..OO
OwO.OsO
OssOssO
.OsssO.
..OsO..
..OwO..
..OsO..
..OsO..
..OsO..
..OwO..
..OsO..
.OsssO.
.OsOsO.
.OsssO.
..OOO..'''
BRACE = '''
..OOOO...
.OabbcO..
..OOOO...
...OO....
..OssOOO.
...OOOwsO
......OsO
.....OabO
.....OabO
.....ObcO
......OsO
...OOOssO
..OwsOOO.
..OssO...
..OzzO...
...OO....
...OO....
...OO....'''
HATCHET = '''
oo.....oooo.
ofoo...offo.
offfooofffoo
offffffffffo
offffffffffo
offffffffffo
offfooofffoo
ofoo...offo.
oo.....offo.
.......offo.
.......offo.
.......offo.
.......offo.
......offo..
......offo..
......offo..
......oooo..'''
PHOTO = '''
...OOOOOOOOOOOO
..OaaaaaaaaaabO
..OaOOOOOOOOObO
.OaOeeeeeeeOObO
.OaOeewwweeObO.
.OaOewssswOObO.
.OaOeessseeObO.
.OaOewwwwwOObO.
OaOwwwwwwwObO..
OaOOOOOOOOObO..
ObbbbbbbbbbcO..
OOOOOOOOOOOO...'''
LEAN = '''
OOO......
OpqO.....
OpqO.....
.OggO....
.OpqO....
.OpqO....
..OpqO...
..OpqO...
..OggO...
...OpqO..
...OpqO..
...OOOO..'''
METRO = '''
......OOO......
.....OabbO.....
.....OaeeO.O...
....OakkkcOwO..
....OakkkcwO...
....OabkkwcO...
...OaakkOOOcO..
...OabkkOyyOO..
...OabkkwkkcO..
..OaabkwkkkbcO.
..OabbkwkkkbcO.
..OabbbwbbbbcO.
.OOOOOOOOOOOOOO
.OaaaaaaaaaaacO
.OOOOOOOOOOOOOO'''
DRIED = '''
......OOO......
..OO.OrRrO.OO..
.OyYOOrrrOOrRO.
OyyyO.OOO.OrrrO
.OyO..OgO..OOO.
OO.OgO.gO.gO.OO
OtOOOgOgOgO.OyO
OttO.OgggO.OyYO
.OO.OOOOOOO.OO.
....OwbbbdO....
...OwbbbbbdO...
...OwbbbbbdO...
...OcccccccO...
...OwbbbbbdO...
....OwbbbdO....
....OOOOOOO....'''
QUILL = '''
.......OO.
......OwwO
.....OwwwO
....OwwvO.
....OwwvO.
...OwwvO..
...OwvvO..
...OwvO...
..OwvO....
..OqO.....
..OqO.....
.OqO......
.OqO......'''
SKULL = '''
..OOOOO...
.OaaaabO..
OaaaaabbO.
OaOOabbbO.
OaOOabbcO.
.OaaObbO..
..OabbbO..
..OaOaOO..
...OOOO...'''
PLANE = '''
.........OOO...............
........OsSSO......OO......
........OsSSO.....OrRO.....
........OsSzO.....OrRRO....
...OO...OsSzO.....OrORRO...
..OrRO..OsSzO.....OrO.ORO..
..ORRO..OsSzOO...OrRO..O...
.OORROOOOsSzwwOOOOrRROOOOO.
OlllllllOsSzOlllllllllllllO
OttttttttOOOttttttttttttteO
OttttttttttttttttttttttteeO
OdddddddddddddddddddddddeeO
.OOOOOOOOOOOOOOOOOOOOOOOOO.'''
SHAVE = '''
...ooooo....
.oocccbboo..
ocbooooocbo.
obo.ooo.obco
obo.obco.oco
ocboobo..obo
.occbo..ocbo
..ooo..ocbo.
......ocbo..
.....ocbo...'''


MUS = ['#4f3414', '#8a5f1e', '#b8842c', '#dcac4c', '#f0d080']
PLU = ['#2a1a30', '#4c3050', '#724868', '#9a7090', '#c4a0b4']
TAN = ['#5a4230', '#8a6a4a', '#b8966a', '#dcc094', '#f2e0ba']


def book(c, x, y, w, h, q, band=0):
    """a book standing on y: its spine lit on the left, bound at the head, bands of its own"""
    h = min(h, 11); c.r(x, y - h, x + w, y, OUT); c.r(x + 1, y - h + 1, x + w - 1, y, q[2]); c.r(x + 1, y - h + 1, x + 1, y, q[3]); w > 3 and c.r(x + w - 1, y - h + 1, x + w - 1, y, q[1]); c.r(x + 1, y - h + 1, x + w - 1, y - h + 1, q[4])
    if band == 1:
        c.r(x + 1, y - h + 4, x + w - 1, y - h + 4, q[0]); c.r(x + 1, y - 3, x + w - 1, y - 3, q[0])
    elif band == 2:
        c.r(x + 1, y - h + 4, x + w - 1, y - h + 6, PAP[2] if q is not PAP else RED[2])
    elif band == 3:
        c.r(x + 1, y - h + 3, x + w - 1, y - h + 3, BRS[3]); c.r(x + 1, y - h + 6, x + w - 1, y - h + 6, BRS[3])
    return x + w


def lying(c, x, y, w, q, n=3):
    """a book on its side, its fore edge to the right"""
    c.r(x, y - n - 1, x + w, y, OUT); c.r(x + 1, y - n, x + w - 1, y - 1, q[2]); c.r(x + 1, y - n, x + w - 1, y - n, q[3]); n > 2 and c.r(x + w - 4, y - n + 1, x + w - 1, y - 2, PAP[2])
    return y - n - 1


def lines(c, k, col, ys):
    for (x0, x1, y) in ys:
        for x in range(x0, x1 + 1):
            c.px(x, y, col, k)


def turned(c, x, y0, y1, w, K_, rings=()):
    """a leg off the lathe, w wide at its thickest: rings = [(y, half width)...] read between"""
    ks = sorted(rings)
    for y in range(y0, y1 + 1):
        a = [r for r in ks if r[0] <= y][-1]; b = [r for r in ks if r[0] >= y][0]
        h = a[1] if a[0] == b[0] else a[1] + (b[1] - a[1]) * (y - a[0]) / (b[0] - a[0])
        h = int(round(h)); c.r(x - h - 1, y, x + h + 1, y, OUT); c.r(x - h, y, x + h, y, K_[3]); c.px(x - h, y, K_[5] if h > 1 else K_[4]); h > 0 and c.px(x + h, y, K_[1]); h > 1 and c.px(x + h - 1, y, K_[2])


def heap(c, x, y, rx, ry, seed=1):
    """shavings swept together: a low mound of ribbons, no two alike"""
    k = ell(c.w, c.h, x, y, rx, ry) & (grid(c.w, c.h)[0] <= y + 1); c.on(k, SHV[0]); c.on(k & ~edge(k), SHV[1])
    rng = np.random.default_rng(seed); q = np.argwhere(k)
    for i in range(int(rx * ry / 7)):
        b, a = q[int(rng.integers(0, len(q)))]; curl(c, int(a) - 2, int(b) - 2, i)


BARE = [K.C.Y.rgb(q) for q in SHV + ['#ffb84c', '#fff6d8', '#ffeec0']]                          # shavings and flames have no dark line round them


def closed(MAKE, FEET, k=2):
    """a rim of two clear pixels round every drawing, and its line closed wherever a corner or the picture's edge had left it open"""
    for n in list(MAKE):
        def g(f=MAKE[n]):
            o = f(); c = Cv(o.w + 2 * k, o.h + 2 * k); c.over(o, k, k); rgb = c.a[..., :3].astype(int); no = (rgb == np.array(K.C.Y.rgb(OUT))).all(-1)
            for q in BARE:
                no |= (rgb == np.array(q)).all(-1)
            b = np.pad(c.m & ~no, 1); c.on((b[:-2, 1:-1] | b[2:, 1:-1] | b[1:-1, :-2] | b[1:-1, 2:]) & ~c.m, OUT); return c
        MAKE[n] = g
        if n in FEET: FEET[n] = (FEET[n][0] + k, FEET[n][1] + k)


def to_im(c):
    from PIL import Image
    return Image.fromarray(c.a, 'RGBA')
