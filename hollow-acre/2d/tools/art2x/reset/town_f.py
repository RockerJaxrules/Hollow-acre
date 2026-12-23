"""town_f.py: the town's pixels, ROUND 1: Coyle's General Store, and the square where the Harvest Supper is laid.

1 art px = 1 game px, 32 px a pace. One warm outline on what stands, none on the ground; light from the upper left. Every shape is typed
here. The lamp posts and benches are the churchyard's (churchyard_f.py), so the town has one set of iron.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from scipy import ndimage as ndi
import yard_f as Y
import yard3_f as W
import churchyard_f as F

Cv, M, OUT, poly, edge = Y.Cv, Y.M, Y.OUT, Y.poly, Y.edge
nz, grid, sod, lit, tones, standing = F.nz, F.grid, F.sod, F.lit, F.tones, F.standing
STN, IRN, MOS, BRS, OAK, CLB = F.STN, F.IRN, F.MOS, F.BRS, F.OAK, F.CLB

BRK = ['#331b22', '#552a2c', '#743b36', '#8d4f43', '#a56755', '#bd8468']               # the store's brick, a century of weather on it
GRN = ['#15211f', '#20382f', '#2e5142', '#457058', '#699277', '#9cba98']               # its paint: bottle green
CRM = ['#6b5a55', '#a4937e', '#cbbb9b', '#e5d8b6', '#f6eed4']                          # awning, letters, sashes
SHK = ['#271d21', '#40312e', '#594740', '#735d50', '#8f7762', '#a9917a']               # shakes, brown gone grey
DCK = ['#33282a', '#544543', '#75625a', '#947f6f', '#b09a84', '#c9b59c']               # the boardwalk
GLS = ['#161c2a', '#243247', '#3a5168', '#5f7f93', '#9dbac2']                          # glass by day: the sky and the street in it
LIT = ['#8a4a2c', '#c8783a', '#e8a64c', '#fbd27a', '#fff0b4']                          # by lamplight
RED = ['#4a1c22', '#7a2a2c', '#a83c34', '#cb5a42', '#e58460']
PUM = ['#5c2a1c', '#9a4a20', '#cf6f28', '#e99440', '#f7bd68']
GLD = ['#5e4120', '#97702c', '#cfa445', '#f2da8a']

LET = dict(F.FONT)
LET.update({'C': """
.bb.
b..b
b...
b...
b...
b..b
.bb.
""", 'Y': """
b..b
b..b
b..b
.bbb
...b
b..b
.bb.
""", 'E': """
bbbb
b...
b...
bbb.
b...
b...
bbbb
""", "'": """
b
b
.
.
.
.
.
""", 'S': """
.bbb
b...
b...
.bb.
...b
...b
bbb.
""", 'G': """
.bb.
b..b
b...
b.bb
b..b
b..b
.bbb
""", 'N': """
b..b
bb.b
bb.b
b.bb
b.bb
b..b
b..b
""", 'T': """
bbbbb
..b..
..b..
..b..
..b..
..b..
..b..
"""})


LET.update({'U': """
b..b
b..b
b..b
b..b
b..b
b..b
.bb.
""", 'P': """
bbb.
b..b
b..b
bbb.
b...
b...
b...
"""})


def word(c, x, y, s, ink, under=None, gap=1):
    """cast or painted letters, 7 px tall"""
    for ch in s:
        if ch == ' ':
            x += 4
            continue
        w = len(LET[ch].strip('\n').split('\n')[0])
        if under:
            c.grid(x + 1, y + 1, LET[ch], {'b': under})
        c.grid(x, y, LET[ch], {'b': ink})
        x += w + gap
    return x - gap


def width(s, gap=1):
    return sum(4 if ch == ' ' else len(LET[ch].strip('\n').split('\n')[0]) + gap for ch in s) - gap


def rect(w, h, x0, y0, x1, y1):
    m = np.zeros((h, w), bool)
    m[y0:y1 + 1, x0:x1 + 1] = True
    return m


def brick(c, k, y0, seed, dark=0):
    """brick four rows to a course: a face, a joint one step under it, a few burnt or pale; it stays quiet at 1x"""
    ys, xs = np.nonzero(k)
    x0, x1, y1 = xs.min(), xs.max(), ys.max()
    rng = np.random.default_rng(seed)
    B = [BRK[max(0, q - dark)] for q in range(6)]
    c.on(k, M(B[2], B[1], .45))
    n = nz(c.w, c.h, 22, seed)
    for i, y in enumerate(range(y0, y1 + 1, 4)):
        for x in range(x0 - 8 + (i % 2) * 4 - x0 % 8, x1 + 1, 8):
            r = rng.random()
            v = n[min(c.h - 1, y), min(c.w - 1, max(0, x))]
            t = B[4] if r < .07 + .10 * (v > .12) else B[2] if r > .90 - .14 * (v < -.12) else M(B[3], B[4], .3) if r < .34 else B[3]
            c.r(x, y, x + 6, y + 2, t, k)
            if r < .5:
                c.r(x, y, x + 5, y, M(t, B[4], .5), k)


# ================================================================ Coyle's
TW, TH = 288, 252
WF, DF, TF = 204, 228, 236                            # where the wall meets the boardwalk, the boardwalk's front edge, the ground it stands on
MID = 144                                             # the door's middle: the store's foot point is (MID, TF)
SX0, SX1 = 40, 247                                    # the timber shopfront between the two brick piers


GOODS = {'jar': ("""
.ooo.
oaaao
obcbo
obbbo
obbbo
.ooo.
""", 5), 'tin': ("""
oooo
ocbo
odbo
ocbo
obbo
oooo
""", 4), 'pump': ("""
....g...
.oobgoo.
obcbbbao
obcbcbao
obbbcbao
.oaaaao.
""", 8), 'loaf': ("""
..oooo..
.occbco.
obbbbbbo
oaaaaaao
.oooooo.
""", 8), 'bolt': ("""
oooooooo
occccbbo
obbbbbao
oooooooo
""", 8), 'lamp': ("""
..o..
.occ.
.ocbo
.obbo
ooooo
.oao.
ooooo
""", 5)}
GP = [('#24344a', '#3f5f7c', '#7fa3b4'), ('#6e2a28', '#a8433a', '#d9785a'), ('#4b5a2c', '#75883c', '#adb964'), ('#7c5222', '#c08a34', '#ecc872'), ('#5a3a4c', '#87597a', '#b98cab')]


def put(c, k, x, foot, pal, clip=None):
    g, w = GOODS[k]
    R = g.strip('\n').split('\n')
    a, b, d = pal
    c.grid(x, foot - len(R) + 1, g, {'o': '#1b1620', 'a': a, 'b': b, 'c': d, 'd': CRM[3], 'g': '#5d7440'}, clip)


def shop_window(c, x0, y0, x1, y1, seed, lit_):
    """a display window: three tall panes, what's for sale standing in it, the street's light across the glass"""
    rng = np.random.default_rng(seed)
    c.box(x0 - 3, y0 - 3, x1 + 3, y1 + 3, GRN[3])
    c.r(x0 - 2, y0 - 2, x1 + 2, y0 - 2, GRN[4])
    c.r(x0 - 2, y0 - 2, x0 - 2, y1 + 2, GRN[4])
    c.r(x0 - 1, y0 - 1, x1 + 1, y1 + 1, OUT)
    g = rect(c.w, c.h, x0, y0, x1, y1)
    ys, xs = grid(c.w, c.h)
    c.on(g, '#54423f' if not lit_ else LIT[2])                                                       # the shop behind the glass, brown and dim
    c.on(g & (ys < y0 + 15), '#3d3036' if not lit_ else LIT[1])
    c.on(g & (ys < y0 + 3), '#241c26' if not lit_ else LIT[0])
    if lit_:
        c.on(g & (np.hypot((xs - (x0 + x1) / 2) / 30, (ys - y0 - 8) / 13) < 1), LIT[3])
    sh = y0 + 14                                                                                # a shelf across, and the window's own floor
    c.r(x0, sh, x1, sh + 1, '#4a352c' if not lit_ else LIT[0], g)
    x = x0 + 2
    q = seed
    while x < x1 - 4:
        k = ('jar', 'tin', 'jar', 'loaf', 'tin', 'lamp', 'jar', 'bolt')[q % 8]
        w = GOODS[k][1]
        if x + w <= x1:
            put(c, k, x, sh - 1, GP[(q * 3 + 1) % 5], g)
        x += w + 1 + (q * 5) % 3
        q += 1
    x = x0 + 3
    while x < x1 - 5:                                                                             # a second row on a step behind
        k = ('tin', 'jar', 'tin', 'bolt', 'jar', 'lamp')[q % 6]
        if x + GOODS[k][1] <= x1:
            put(c, k, x, y1 - 7, GP[(q * 2 + 1) % 5], g)
        x += GOODS[k][1] + 1 + q % 2
        q += 1
    c.r(x0, y1 - 6, x1, y1 - 5, '#6d5446' if not lit_ else LIT[1], g)
    x = x0 + 1
    while x < x1 - 7:
        k = ('pump', 'pump', 'loaf', 'pump', 'bolt')[q % 5]
        put(c, k, x, y1 - (q % 2), (PUM[1], PUM[2], PUM[3]) if k == 'pump' else GP[(q * 2) % 5], g)
        x += GOODS[k][1] + (q % 3)
        q += 1
    w3 = (x1 - x0 + 1) // 3
    for i in (1, 2):
        c.r(x0 + w3 * i, y0, x0 + w3 * i + 1, y1, GRN[2])
        c.r(x0 + w3 * i, y0, x0 + w3 * i, y1, GRN[3])
    if not lit_:                                                                                 # one slanting pane of sky on each light of glass, broken where the goods are dark
        for i in range(3):
            a = x0 + w3 * i + 4
            for y in range(y0 + 1, y0 + 13):
                X = a + 12 - (y - y0)
                c.r(X, y, X + 2, y, GLS[3], g & (np.abs(xs - x0 - w3 * i - w3 / 2) < w3 / 2 - 1) & (y % 3 > 0))
                c.px(X + 5, y, GLS[3], g & (np.abs(xs - x0 - w3 * i - w3 / 2) < w3 / 2 - 1))
    c.box(x0 - 5, y1 + 2, x1 + 5, y1 + 6, GRN[4])                                                    # the sill
    c.r(x0 - 4, y1 + 5, x1 + 4, y1 + 5, GRN[2])


def sash(c, x, y, w, h, lit_, seed=0, cur=RED):
    """an upstairs window: a cream frame, two sashes, curtains"""
    c.box(x - 3, y - 4, x + w + 2, y + h + 1, CRM[2])
    c.r(x - 2, y - 3, x + w + 1, y - 2, CRM[4])
    c.r(x - 2, y - 3, x - 2, y + h, CRM[3])
    c.r(x + w + 1, y - 2, x + w + 1, y + h, CRM[1])
    c.r(x - 1, y - 1, x + w, y + h, OUT)
    g = rect(c.w, c.h, x, y, x + w - 1, y + h - 1)
    c.on(g, GLS[1] if not lit_ else LIT[3])
    if not lit_:
        for q in range(h // 2):
            c.r(x + w - 4 - q, y + q, x + w - 2 - q, y + q, GLS[2], g)
    C = cur if not lit_ else [RED[1], RED[2], RED[3], PUM[3], PUM[4]]
    for q in range(h):                                                                            # tied back halfway
        d = int(4 - 2.6 * np.sin(min(1, q / (h * .7)) * np.pi / 2)) + (2 if q > h * .72 else 0)
        c.r(x, y + q, x + d, y + q, C[2], g)
        c.px(x + d, y + q, C[1], g)
        c.r(x + w - 1 - d, y + q, x + w - 1, y + q, C[1], g)
    c.r(x, y + h // 2, x + w - 1, y + h // 2, CRM[3])
    c.r(x, y + h // 2 + 1, x + w - 1, y + h // 2 + 1, CRM[1])
    c.r(x + w // 2, y, x + w // 2, y + h // 2, CRM[2])
    c.box(x - 5, y + h, x + w + 4, y + h + 4, CRM[3])
    c.r(x - 4, y + h + 3, x + w + 3, y + h + 3, CRM[1])


def store(lit_=False):
    """Coyle's General Store: brick, a shake roof with the Coyles' own two windows in it, a green shopfront between brick piers, a striped awning
    let down over a boardwalk. The door's middle is x 144"""
    c = Cv(TW, TH)
    ys, xs = grid(TW, TH)
    EV, RG = 104, 34                                                                              # eave and ridge
    # ---- the walls
    w = rect(TW, TH, 15, EV, 272, WF)
    brick(c, w & (xs < 208), EV, 3)
    brick(c, w & (xs >= 208), EV, 3, dark=1)                                                       # the end away from the light
    c.r(15, EV, 15, WF, BRK[5])
    e_ = rect(TW, TH, 15, EV, 272, EV + 13) & w & (ys < EV + 13 - (xs.astype(int) % 8 == 7))              # the eave stands out a foot and a half, and its shade says so
    Y.drop(c, e_, [BRK], 1)
    c.on(e_ & (c.a[..., :3] == np.array(Y.rgb(M(BRK[3], BRK[4], .3)))).all(-1), BRK[2])
    c.on(rect(TW, TH, 15, EV, 272, EV + 7) & w, M(BRK[1], BRK[0], .3))
    c.on(rect(TW, TH, 15, WF - 7, 272, WF) & w, STN[2])                                              # a stone foot
    for q, x in enumerate(range(15, 273, 19)):
        c.r(x, WF - 7, x + 17, WF - 7, STN[4], w)
        c.r(x + 18, WF - 7, x + 18, WF, STN[0], w)
        c.r(x, WF - 1, x + 17, WF, STN[1], w)
    # a patch where a window was bricked up, and the tin sign nailed by it
    c.grid(16, 158, """
ooooooooooooo
ossssssssssso
oswwwwwwwwwpo
oswrrwrwrrwpo
oswwwwwwwwwpo
oswwwwgwwwwpo
oswwtugutwwpo
oswtuvuuutwpo
oswtuvuvutwpo
oswtuuuuutwpo
oswwttttt.wpo
oswwwwwwwwwpo
oswrrwrrrrwpo
oswwwwwwwwwpo
oppppppppppqo
ooooooooooooo
""".replace('.', 'w'), {'o': OUT, 's': CRM[4], 'w': CRM[3], 'p': CRM[2], 'q': '#8a4a2c', 'r': RED[2], 'u': PUM[2], 'v': PUM[3], 't': PUM[1], 'g': '#5d7440'})
    c.px(18, 160, '#8a4a2c')
    c.r(27, 174, 27, 178, M(BRK[2], '#8a4a2c', .5))
    # ---- the roof: shakes, one plane, the two hips its silhouette
    rf = poly(TW, TH, [(4, EV + 1), (44, RG), (243, RG), (283, EV + 1)])
    v = np.where(rf, ys - RG, 0)
    def tone(x, ci):
        n_ = (np.sin(x * .045 + ci * .9) + np.sin(x * .11 - ci * 1.7)) * .5
        j = (ci * 37 % 5) * 5
        big = (x < 104 - ci * 5 + j) - (x > 196 + ci * 4 + j) - (x > 236 + ci * 4 + j)                            # the light goes across the whole roof, left to right, in three breadths
        return np.clip(2.6 + big + .5 * (ci == 0) + .6 * (n_ > .66) - .6 * (n_ < -.66) + .5, 0, 4)
    Y.shakes(c, rf, v, tone, SHK[:5], (9, 7, 11, 8, 10, 7, 12), (6, 7, 7, 8, 8, 8, 9, 9, 10, 10), 2)
    c.on(rf & (ys < RG + 3), SHK[4])                                                                 # the ridge board
    c.on(rf & (ys < RG + 1), SHK[5])
    c.on(rf & (ys == RG + 3), SHK[1])
    for x in range(56, 240, 23):
        c.r(x, RG, x, RG + 2, SHK[2], rf)
    mo = ndi.binary_opening(rf & (nz(TW, TH, 15, 70) + .7 * nz(TW, TH, 4, 71) + (ys - EV) / 34 > .10), np.ones((1, 2)))    # moss along the eave
    c.on(mo, MOS[1])
    c.on(mo & ~np.roll(mo, 1, 0), MOS[2])
    c.on(mo & (nz(TW, TH, 3, 72) < -.15), MOS[0])
    c.on(edge(rf), OUT)
    c.box(3, EV, 284, EV + 5, CRM[2])                                                                 # the gutter board
    c.r(4, EV + 1, 283, EV + 1, CRM[4])
    c.r(4, EV + 4, 283, EV + 4, CRM[1])
    for x in range(40, 280, 48):
        c.r(x, EV + 2, x, EV + 4, CRM[1])
    # ---- the chimney
    ch = Cv(TW, TH)
    q = rect(TW, TH, 216, 12, 236, 52)
    brick(ch, q, 12, 9)
    Y.drop(ch, q & (xs > 230), [BRK], 1)
    ch.box(213, 7, 239, 14, STN[3])
    ch.r(214, 8, 238, 8, STN[5])
    ch.r(214, 13, 238, 13, STN[1])
    ch.r(219, 9, 233, 11, '#1b1620')
    ch.on(edge(q) & ~rect(TW, TH, 0, 0, TW - 1, 14), OUT)
    c.on(rect(TW, TH, 237, 40, 246, 58) & (ys > 32 + (xs - 237)) & rf, SHK[1])
    c.over(ch)
    c.r(214, 52, 239, 53, STN[1])
    c.r(214, 54, 239, 54, SHK[0])
    # ---- the dormer: where they live
    dx = MID
    c.on(poly(TW, TH, [(dx + 36, 62), (dx + 50, 70), (dx + 50, 101), (dx + 36, 101)]) & rf, SHK[1])      # its shade on the roof
    d = Cv(TW, TH)
    wl = poly(TW, TH, [(dx - 35, 101), (dx - 35, 64), (dx, 38), (dx + 35, 64), (dx + 35, 101)])
    for i, y in enumerate(range(38, 102, 6)):
        d.r(0, y, TW - 1, y + 5, CLB[3], wl)
        d.r(0, y, TW - 1, y, CLB[4], wl)
        d.r(0, y + 5, TW - 1, y + 5, M(CLB[1], CLB[2], .5), wl)
        for j in range(2):
            a = dx - 34 + (i * 23 + j * 37) % 62
            d.r(a, y + 1, a + 9, y + 3, M(CLB[2], CLB[3], .4) if (i + j) % 2 else CLB[4], wl)
    d.on(wl & (xs > dx + 28), CLB[2])
    d.on(wl & (ys < 48 + np.abs(xs - dx) * .74) & (ys > 30), CLB[1])                                    # the gable board's shade
    sash(d, dx - 25, 72, 16, 22, lit_, cur=['#2c3a4a', '#45586c', '#6a8296', '#93a9b4', '#b9c8cc'])
    sash(d, dx + 9, 72, 16, 22, False, cur=['#2c3a4a', '#45586c', '#6a8296', '#93a9b4', '#b9c8cc'])
    d.box(dx - 5, 51, dx + 5, 60, GLS[0], CRM[1])
    d.r(dx, 52, dx, 59, CRM[2])
    d.r(dx - 4, 55, dx + 4, 55, CRM[2])
    for s_ in (-1, 1):                                                                              # two rakes: shakes on top of a cream board
        P = [(dx, 30), (dx + s_ * 43, 62), (dx + s_ * 43, 71), (dx, 39)]
        g = poly(TW, TH, P)
        d.on(g, SHK[4 if s_ < 0 else 2])
        r0 = 30 + np.abs(xs - dx) * (32 / 43)
        d.on(g & (ys > r0 + 5), CRM[3 if s_ < 0 else 2])
        d.on(g & (np.floor(ys - r0) == 5), OUT)
        d.on(g & (ys < r0 + 1.4), SHK[5 if s_ < 0 else 3])
        d.on(g & (np.floor(np.abs(xs - dx)) % 9 == 6) & (ys < r0 + 5), SHK[1 if s_ > 0 else 3])
    W.ring_out(d)
    d.a[102:] = 0
    c.over(d)
    c.r(dx - 37, 101, dx + 37, 102, STN[1])
    # ---- the shopfront
    s = rect(TW, TH, SX0, 146, SX1, WF)
    c.on(s, GRN[2])
    for x in (SX0, 111, 170, SX1 - 7):                                                             # pilasters
        c.box(x - 1, 146, x + 8, WF, GRN[3])
        c.r(x, 147, x, WF - 1, GRN[4])
        c.r(x + 7, 147, x + 7, WF - 1, GRN[1])
        c.r(x + 3, 156, x + 4, WF - 12, GRN[2])
        c.box(x - 2, WF - 8, x + 9, WF, GRN[3])
        c.r(x - 1, WF - 7, x + 8, WF - 7, GRN[4])
    for (a, b, sd) in ((54, 104, 3), (184, 234, 12)):
        shop_window(c, a, 156, b, 187, sd, lit_)
        for q in range(2):                                                                        # panels under it
            x = a - 4 + q * 30
            c.box(x, 196, x + 28, WF - 1, GRN[2])
            c.r(x + 2, 198, x + 26, WF - 3, GRN[1])
            c.r(x + 2, WF - 3, x + 26, WF - 3, GRN[4])
    # the doors, set back, two leaves, a card in one
    c.r(119, 146, 169, WF, OUT)
    c.r(120, 147, 168, WF, GRN[1])
    for q, x in enumerate((121, 145)):
        c.box(x, 151, x + 22, WF, GRN[3])
        c.r(x + 1, 152, x + 21, 152, GRN[4])
        c.r(x + 1, 152, x + 1, WF - 1, GRN[5] if q == 0 else GRN[4])
        c.r(x + 21, 153, x + 21, WF - 1, GRN[2])
        g = rect(TW, TH, x + 5, 156, x + 17, 183)
        c.box(x + 4, 155, x + 18, 184, GLS[1] if not lit_ else LIT[2])
        if lit_:
            c.on(g & (ys > 160) & (ys < 172), LIT[3])
        else:
            for z in range(14):
                c.r(x + 15 - z, 157 + z, x + 17 - z, 157 + z, GLS[2], g)
        c.r(x + 5, 170, x + 17, 170, GRN[3])
        c.r(x + 11, 156, x + 11, 183, GRN[3])
        c.box(x + 4, 188, x + 18, WF - 4, GRN[2])
        c.r(x + 5, WF - 5, x + 17, WF - 5, GRN[4])
    c.box(125, 172, 139, 180, CRM[3])                                                                  # the card: open
    c.r(126, 173, 138, 173, CRM[4])
    c.r(128, 176, 136, 176, RED[2])
    c.r(129, 178, 135, 178, CRM[1])
    for x in (141, 147):
        c.r(x, 184, x + 1, 191, BRS[2])
        c.px(x, 184, BRS[3])
        c.r(x, 192, x + 1, 192, BRS[0])
    c.r(120, WF, 168, WF, STN[3])
    # the awning's shade over the top of it all
    shade = rect(TW, TH, 34, 146, 262, 165) & (ys < 163 + np.abs((xs - 34) % 12 - 6) * .5)
    if not lit_:
        Y.drop(c, shade, [GRN, CRM, BRK, GLS], 1)
        Y.drop(c, rect(TW, TH, 208, 146, SX1 + 1, WF), [GRN], 1)
    # ---- the sign
    t = "COYLE'S GENERAL STORE"
    wd = width(t)
    a = MID - wd // 2
    c.box(a - 12, 111, a + wd + 11, 128, GRN[2])
    c.r(a - 11, 112, a + wd + 10, 112, GRN[4])
    c.r(a - 11, 127, a + wd + 10, 127, GRN[1])
    for y in (114, 125):
        c.r(a - 9, y, a + wd + 8, y, GLD[2])
    for x in (a - 9, a + wd + 8):
        c.r(x, 114, x, 125, GLD[2])
    word(c, a, 116, t, CRM[4], GRN[0])
    for x in (a - 6, a + wd + 4):
        c.r(x, 119, x + 1, 120, GLD[3])
    # ---- the awning
    aw = Cv(TW, TH)
    T0, T1 = 129, 145
    for x in range(26, 262):
        for y in range(T0, T1 + 1):
            f = (y - T0) / (T1 - T0)
            xl, xr = 38 - 8 * f, 249 + 8 * f
            if not xl <= x <= xr:
                continue
            u = (x - xl) / (xr - xl) * 19
            k = int(u) % 2
            R = CRM if k == 0 else GRN
            t_ = (4, 3) if k == 0 else (4, 3)
            b_ = 0 if f < .16 else 1 if f < .52 else 0 if f < .80 else -1                                       # it bellies: lit along its shoulder, turning under toward the edge
            b_ -= u >= 14                                                                                 # the breadths change at a stripe's own edge
            q_ = (3, 4, 2, 1) if k == 0 else (3, 4, 2, 1)
            aw.px(x, y, R[q_[0] + b_] if b_ >= 0 else R[2] if b_ == -1 else R[1])
            if u % 1 < .09 and x > xl + 1:
                aw.px(x, y, R[2 if x < 206 else 1])
    for x in range(30, 258):                                                                     # its scalloped edge, hanging
        u = (x - 30) / 227 * 19
        k = int(u) % 2
        h = 4 + int(round(3 * np.sin((u % 1) * np.pi)))
        R = CRM if k == 0 else GRN
        aw.r(x, T1 + 1, x, T1 + h, R[2])
        aw.px(x, T1 + 1, R[1])
        aw.px(x, T1 + h, R[1])
    aw.on(rect(TW, TH, 0, T0, TW - 1, T0) & aw.m, CRM[2])
    aw.on(aw.m & (nz(TW, TH, 5, 80) > .43) & (ys < T1), M(CRM[2], MOS[1], .35))                         # weather in the cloth
    W.ring_out(aw)
    c.over(aw)
    # ---- the boardwalk
    dk = poly(TW, TH, [(12, WF + 1), (275, WF + 1), (279, DF), (8, DF)])
    c.on(dk, DCK[3])
    for i, (ya, yb) in enumerate(((WF + 1, WF + 4), (WF + 5, WF + 9), (WF + 10, WF + 14), (WF + 15, WF + 19), (WF + 20, DF))):
        b = dk & (ys >= ya) & (ys <= yb)
        c.on(b, DCK[(1, 2, 3, 4, 4)[i]])
        c.on(b & (ys == yb), DCK[1])
        c.on(b & (ys == ya) & (i > 0), DCK[(2, 3, 4, 5, 5)[i]])
        for q in range(9):
            x = 10 + (q * 67 + i * 41) % 262
            L = 6 + (q * 5 + i * 3) % 13
            c.r(x, ya + 1 + q % 3, x + L, ya + 1 + q % 3, DCK[(0, 1, 2, 3, 3)[i]], b & (ys < yb))
        for x in ((80, 190), (42, 150, 236), (100, 210), (60, 172), (128, 246))[i]:
            c.r(x, ya, x, yb, DCK[1], b)
            c.px(x - 2, ya + 2, DCK[0], b)
            c.px(x + 2, ya + 2, DCK[0], b)
    c.on(dk & (np.abs(xs - MID) < 22) & (ys > WF + 5) & (nz(TW, TH, 5, 81) + nz(TW, TH, 14, 82) > (np.abs(xs - MID) - 16) * .06) & np.isin(ys.astype(int) - WF, (12, 13, 17, 18, 22, 23)), DCK[5])       # worn pale to the door
    c.on(edge(dk) & ((xs < 14) | (xs > 273)), OUT)
    fr = rect(TW, TH, 8, DF + 1, 279, TF)
    c.on(fr, DCK[1])
    c.r(8, DF + 1, 279, DF + 2, DCK[4], fr)
    c.r(8, DF + 3, 279, DF + 3, DCK[0], fr)
    for x in range(14, 279, 11):
        c.r(x, DF + 4, x, TF, DCK[0], fr)
        c.r(x + 1, DF + 4, x + 1, TF, DCK[2], fr)
    c.on(edge(fr) & (ys > DF + 1), OUT)
    for (y, x0, x1) in ((DF + 1, MID - 28, MID + 28), (DF + 8, MID - 32, MID + 32)):                    # two steps
        c.box(x0, y, x1, y + 7, DCK[4])
        c.r(x0 + 1, y + 1, x1 - 1, y + 1, DCK[5])
        c.r(x0 + 1, y + 4, x1 - 1, y + 4, DCK[2])
        c.r(x0 + 1, y + 5, x1 - 1, y + 6, DCK[1])
        c.r(MID - 9, y + 2, MID + 7, y + 3, DCK[5])
    # ---- the posts that carry the awning
    po = Cv(TW, TH)
    for x in (31, 104, 179, 252):
        po.r(x, 150, x + 4, DF - 2, GRN[3])
        po.r(x, 150, x, DF - 2, GRN[4])
        po.r(x + 4, 150, x + 4, DF - 2, GRN[1])
        po.r(x - 1, 151, x + 5, 153, GRN[4])
        po.r(x - 1, 154, x + 5, 154, GRN[1])
        po.r(x - 1, DF - 9, x + 5, DF - 2, GRN[3])
        po.r(x - 1, DF - 9, x + 5, DF - 9, GRN[5])
        po.r(x + 5, DF - 8, x + 5, DF - 2, GRN[1])
        for q in range(3):                                                                         # paint worn where hands go
            po.px(x + 1, 184 + q * 3, DCK[4])
    W.ring_out(po)
    c.over(po)
    # the porch light, on its bracket by the door
    c.grid(109, 156, """
..ooooo..
.oiiihgo.
.ooooooo.
..owvwo..
..ovuvo..
..ovuvo..
..owvwo..
..ooooo..
...oho...
""", {'o': OUT, 'i': IRN[4], 'h': IRN[3], 'g': IRN[1], 'w': GLS[3] if not lit_ else LIT[2], 'v': GLS[4] if not lit_ else LIT[3], 'u': CRM[4] if not lit_ else LIT[4]})
    # the downpipe, and ivy up it
    c.r(263, EV + 6, 267, WF, OUT)
    c.r(264, EV + 6, 266, WF - 1, IRN[2])
    c.r(264, EV + 6, 264, WF - 1, IRN[3])
    for y in (128, 160, 190):
        c.r(262, y, 268, y + 2, OUT)
        c.r(263, y + 1, 267, y + 1, IRN[3])
    rng = np.random.default_rng(12)
    for i in range(300):
        t_ = rng.random() ** 1.3
        x, y = int(268 + rng.normal(0, 2 + 5 * (1 - t_))), int(WF - 2 - t_ * 78)
        if 256 <= x <= 273:
            c.grid(x, y, ('.b\nab', 'bc\nab', 'ab.\n.a.', 'b\na')[int(rng.integers(0, 4))], {'a': MOS[0], 'b': MOS[1], 'c': MOS[2]})
    # the outline of the whole
    W.ring_out(c)
    Y.tidy(c, [c], 5.2)
    sod(c, TF, 90, 9, 108, tall=.7)
    sod(c, TF, 91, 180, 278, tall=.7)
    return c


# ================================================================ the square
def ell(w, h, cx, cy, rx, ry):
    ys, xs = grid(w, h)
    return ((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2 <= 1


def fountain():
    """the fountain that hasn't run in years: a round basin of dressed stone, leaves in it and a dark stain where the water stood, a stem, a bowl, and a
    stone pine cone on top. Canvas 132 x 128"""
    w, h, cx = 132, 128, 66
    c = Cv(w, h)
    ys, xs = grid(w, h)
    cy, rx, ry, wl = 80, 60, 26, 14
    top = ell(w, h, cx, cy, rx, ry)
    body = np.zeros_like(top)
    for q in range(wl + 5):
        body |= ell(w, h, cx, cy + q, rx, ry)
    body &= ys < cy + wl + 4 + ry
    ft = body.copy()
    ang = np.degrees(np.arctan2((ys - cy) / ry, (xs - cx) / rx)) % 360
    fr = body & ~top
    lt = np.clip((180 - np.abs(ang - 150)) / 180, 0, 1)                                                # which way the wall faces: brightest at the left front
    dn = ys - (cy + ry * np.sqrt(np.clip(1 - ((xs - cx) / rx) ** 2, 0, 1)))                              # how far down the wall
    c.on(fr, STN[2])
    a18 = ang + np.where(dn < 8, 0, 9)
    k_ = np.floor(a18 / 18).astype(int)
    for q in range(-1, 22):
        t = STN[4] if q * 18 > 124 else STN[3] if q * 18 > 88 else STN[2] if q * 18 > 50 else M(STN[1], STN[2], .35)               # a drum: it turns from the light in four broad faces
        g = fr & (k_ == q)
        c.on(g, t)
        c.on(g & (np.floor(dn) == (1)), M(t, STN[4], .5))
        c.on(g & ((q * 7) % 5 == 1), M(t, STN[2], .5))
    c.on(fr & (a18 % 18 < 1.3), STN[1])
    c.on(fr & (np.floor(dn) == 8), STN[1])
    c.on(fr & (dn > 14), STN[4])                                                                        # a plinth course
    c.on(fr & (np.floor(dn) == 14), STN[1])
    c.on(fr & (dn > 14) & (ang < 88), STN[3])
    c.on(fr & (dn > 14) & (ang < 50), STN[2])
    c.on(fr & (dn > 14) & (ang % 24 < 1), STN[1])
    # the rim, from above
    inn = ell(w, h, cx, cy - 1, rx - 9, ry - 6)
    c.on(top, STN[4])
    c.on(top & ((ang > 200) & (ang < 330)), STN[5])
    c.on(top & (ang < 60), M(STN[3], STN[4], .6))
    c.on(top & ((ang + 5) % 20 < 1.2), STN[2])
    e = top & ~np.roll(top, -1, 0)
    c.on(e, STN[5])
    # inside: the back wall, the stain, the floor
    c.on(inn, STN[1])
    c.on(inn & ~np.roll(inn, 1, 0), STN[0])
    c.on(inn & (nz(w, h, 7, 21) > .1), M(STN[1], STN[2], .5))
    fl = inn & np.roll(inn, 8, 0)
    c.on(inn & np.roll(inn, 6, 0) & ~fl, M(STN[1], MOS[0], .6))
    c.on(fl, '#6a5d50')
    c.on(fl & (nz(w, h, 9, 22) + .5 * nz(w, h, 3, 23) > .1), '#7a6b5a')
    c.on(fl & (nz(w, h, 9, 24) < -.2), '#574b44')
    c.on(fl & (xs < cx - 6) & (np.abs(ys - cy - 6) < 6) & (nz(w, h, 4, 25) > .22), '#4d4442')
    rng = np.random.default_rng(31)
    for i in range(80):                                                                                  # leaves drifted against the near side
        t_ = rng.uniform(.2, 2.6)
        q = 1 - abs(rng.normal(0, .22))
        x, y = int(cx + np.cos(t_) * (rx - 14) * q), int(cy + 3 + np.sin(t_) * (ry - 12) * q)
        L = [('#7a3a24', '#b5602c', '#d98a3c'), ('#7d5a24', '#c09238', '#e4bd5e'), ('#5e2a28', '#93402f', '#bf5c3c')][int(rng.integers(0, 3))]
        c.grid(x, y, Y.LF[int(rng.integers(0, 5))], dict(zip('dcb', L)), fl)
    # the stem and the bowl
    p = Cv(w, h)
    def col(x0, x1, y0, y1):
        p.r(x0, y0, x1, y1, STN[3])
        n = x1 - x0 + 1
        p.r(x0, y0, x0 + max(1, n // 5), y1, STN[5])
        p.r(x0 + max(1, n // 5) + 1, y0, x0 + n // 2 - 1, y1, STN[4])
        p.r(x1 - n // 3, y0, x1, y1, STN[2])
        p.r(x1, y0, x1, y1, STN[1])
    for y in range(74, 90):                                                                             # its foot, spreading
        d = int((y - 74) ** 1.5 / 9)
        col(cx - 9 - d, cx + 8 + d, y, y)
    p.on(p.m & np.isin(ys, (76, 82)), STN[1])
    col(cx - 6, cx + 5, 50, 74)
    for x in (cx - 3, cx, cx + 3):                                                                       # fluted
        p.r(x, 53, x, 72, STN[2])
    col(cx - 8, cx + 7, 60, 62)
    p.r(cx - 8, 63, cx + 7, 63, STN[1])
    bw = ell(w, h, cx, 42, 27, 8)
    un = np.zeros_like(bw)
    for q in range(10):
        un |= ell(w, h, cx, 42 + q, 27 - q * 2.1, 8 - q * .35)
    p.on(un, STN[3])
    p.on(un & (xs < cx - 8), STN[4])
    p.on(un & (xs > cx + 8), STN[2])
    p.on(un & (xs > cx + 16), STN[1])
    for x in range(cx - 24, cx + 26, 8):
        p.on(un & (np.abs(xs - (cx + (x - cx) * (1 - (ys - 42) / 24))) < .6), STN[1])
    p.on(bw, STN[4])
    p.on(bw & (ys < 41), STN[5])
    bi = ell(w, h, cx, 42, 22, 5.4)
    p.on(bi, STN[1])
    p.on(bi & (ys > 43), M(STN[1], STN[2], .6))
    p.on(bi & ~np.roll(bi, 1, 0), STN[0])
    p.on(un & ~bw & (xs > cx + 3) & (xs < cx + 11) & (ys > 44), M(STN[2], MOS[1], .55))                      # where it used to spill
    c.over(p)
    s_ = Cv(w, h)                                                                                         # a stone pine cone, plump, its scales in rows
    ky = 22
    con = (((xs - cx + .5) / (9.6 - np.clip(ky - ys, 0, 14) * .42)) ** 2 + ((ys - ky) / 14.5) ** 2 <= 1) & (ys < 34)
    s_.on(con, STN[3])
    f_ = (xs - cx) + (ys - ky) * .35
    s_.on(con & (f_ < -1), STN[4])
    s_.on(con & (f_ < -5), STN[5])
    s_.on(con & (f_ > 3), STN[2])
    s_.on(con & (f_ > 7), STN[1])
    sc = (np.floor((ys + np.abs((xs + 3 * (np.floor(ys / 5) % 2)) % 6 - 3)) % 5) == 0) & con
    s_.on(sc & (f_ < 3), STN[2])
    s_.on(sc & (f_ >= 3), STN[1])
    s_.r(cx - 6, 34, cx + 5, 35, STN[4])
    s_.r(cx - 3, 36, cx + 3, 38, STN[3])
    s_.r(cx + 1, 34, cx + 5, 38, STN[2])
    c.over(s_, 0, 6)
    m = (nz(w, h, 8, 26) + .5 * nz(w, h, 3, 27) > .20) & (fr & (dn > 6) & (ang < 100) | top & ~inn & (ang < 45))
    c.on(m, MOS[1])
    c.on(m & ~np.roll(m, 1, 0), MOS[2])
    for q, (x, y) in enumerate(((22, 96), (23, 97), (23, 98), (24, 99), (24, 100), (25, 101), (25, 102), (24, 103), (25, 104))):      # one long crack
        c.px(x, y, STN[0])
    W.ring_out(c)
    return c


FOOD = {'bird': ("""
.......oooo........
.....oobbbboo......
....obddcbbbboo....
...obddcbbbbaabo...
..obdccbbbbaaabbo..
..obccbbbbaaaoobbo.
.oebbbbbbaaaoeoowwo
oeeobbbaaaaoeeeooo.
oheeoooooooeeeeeo..
.ohheeeeeeeeeeeo...
..oooooooooooooo...
""", {'a': '#7a3f20', 'b': '#a8602c', 'c': '#cf8a3e', 'd': '#f0bd6c', 'e': '#c9d3d6', 'h': '#eef2ee', 'w': '#f6eed4'}), 'pie': ("""
....oooooooo....
..oobcbbcbbcoo..
.obcrrbcrrbrrbo.
obcrrbcrrbrrbcbo
obbcbbcbbcbbcbao
.obbrrbcrrbbbao.
.oeobbbbbbbaaeo.
..oeeooooooeeo..
....oooooooo....
""", {'a': '#8a5426', 'b': '#cf9a54', 'c': '#f0cd8c', 'r': '#a83c34', 'e': '#9aa8ae'}), 'bread': ("""
......ooo.......
...ooobdbooo....
..obdbobbobdbo..
.obdbbbobobbbbo.
.obbbaoobboabbo.
oeooooeeooeeooeo
oheeeheeeheeeheo
oeheheheheheheao
.oeheheheheheao.
..oooooooooooo..
""", {'a': '#8a5426', 'b': '#c9853f', 'd': '#ecb870', 'e': '#8a6a44', 'h': '#b8935e'}), 'squash': ("""
.......kk..........
......ok...oo......
...ooobkoo.ogo.....
..obdbbobbooggoo...
.obdbbabbbaogddgo..
.obdbbabbbaogdggfo.
.obbbbabbaaogdggfo.
.obbbaabbaaoggggfo.
..obbaabaaoogggfo..
...ooooooo..oooo...
""", {'a': PUM[1], 'b': PUM[2], 'd': PUM[4], 'k': '#577540', 'g': '#7f9a55', 'f': '#3a5230'}), 'jug': ("""
..oooo..
.ohhheo.
..oeao..
.ohheaoo
.oheeaoo
ohheeaao
oheeeaao
oheeeaao
.oeeaao.
..oooo..
""", {'a': '#5d707c', 'e': '#8fa3ac', 'h': '#d3dcdd'}), 'corn': ("""
.g...oooooooo..
gfgooddcddcdcoo
.gfgdcddcddcdbo
ggfgdddcddcdbbo
.gggooooooooooo
""", {'c': '#cfa445', 'd': '#f2da8a', 'b': '#97702c', 'g': '#7f9a55', 'f': '#577540'})}
CLOTH = ((CRM, RED[2]), (['#57604e', '#7d8a68', '#a2ae86', '#bfc99f', '#d6ddb8'], CRM[4]), (['#7a6238', '#b0904e', '#d2b56c', '#e7cf8e', '#f3e3b2'], '#8a5426'))
SPREAD = ((('jug', 16), ('bird', 53), ('bread', 90)), (('pie', 18), ('squash', 54), ('jug', 92), ('corn', 101)), (('bread', 14), ('corn', 37), ('pie', 58), ('squash', 88)))


def table(state='bare', v=0):
    """a long table for eight: planks on two trestles. bare (with what nobody carried home); laid (a cloth, places, the food down the middle, candles out); lit (the candles burning).
    v: 0 to 2, three cloths and three spreads, so no two side by side are the same. 108 px long. Canvas 128 x 68, foot 62"""
    w, h, FT = 128, 68, 62
    c = Cv(w, h)
    ys, xs = grid(w, h)
    y0, y1 = 14, 42                                                                                      # the top, seen from above
    for x in (24, 98):                                                                                 # trestles
        c.on(poly(w, h, [(x - 6, FT), (x - 1, 40), (x + 3, 40), (x - 2, FT)]), OAK[2])
        c.on(poly(w, h, [(x + 4, FT), (x - 1, 40), (x + 3, 40), (x + 8, FT)]), OAK[3])
        c.r(x - 3, 53, x + 5, 54, OAK[1])
    c.r(10, y0, 117, y1, OAK[4])
    c.r(76, y0, 117, y1, M(OAK[3], OAK[4], .5))
    for q, y in enumerate((14, 21, 28, 35)):
        c.r(10, y, 117, y, OAK[5])
        c.r(10, y + 6, 117, y + 6, OAK[2])
        for z in range(6):
            a = 13 + (z * 29 + q * 13) % 90
            c.r(a, y + 1 + (z + q) % 4, a + 9 + z % 4, y + 1 + (z + q) % 4, OAK[3 if (z + q) % 2 else 5])
    c.r(10, y1 + 1, 117, y1 + 5, OAK[2])
    c.r(10, y1 + 1, 117, y1 + 1, OAK[1])
    c.r(10, y1 + 5, 117, y1 + 5, OAK[1])
    for x in (10, 113):                                                                                # the cleats that hold the planks together
        c.r(x, y0, x + 4, y1, OAK[3])
        c.r(x, y0, x, y1, OAK[5])
        c.r(x + 4 if x < 50 else x, y0, x + 4 if x < 50 else x, y1, OAK[1])
    if state != 'bare':
        K, hem = CLOTH[v]
        cl = rect(w, h, 14, y0 - 1, 113, y1 + 1)
        c.on(cl, K[4])
        c.on(cl & (xs > 78 + (ys - y0) * .5), M(K[3], K[4], .45))                                                # the far end of it, a breath darker
        for x in (39, 64, 89):                                                                         # ironed folds
            c.r(x, y0 - 1, x, y1 + 1, K[3])
        hang = np.zeros_like(cl)
        for x in range(14, 114):
            d = 9 + int(round(1.5 * np.sin(x * .33 + v) + 1.2 * np.sin(x * .13 + 1 + v)))
            hang[y1 + 2:y1 + 2 + d, x] = True
        f = np.sin(xs * .33 + v) + .5 * np.sin(xs * .71 + 1) - (xs > 84) * .4
        c.on(hang, K[2])
        c.on(hang & (f > .5), K[3])
        c.on(hang & (f < -.75), K[1])
        c.on(hang & ~np.roll(hang, 1, 0), K[3])
        c.on(hang & ~np.roll(hang, -3, 0) & np.roll(hang, -1, 0), hem)
        c.on(cl & (ys == y0), M(hem, K[4], .35))
        for i, x in enumerate((17, 42, 67, 92)):                                                          # eight places, the near ones not set quite straight
            for (py, u) in ((y0 + 2, 0), (y1 - 8, 3)):
                if (i + v * 3 + u) % 11 == 5:
                    continue
                c.grid(x + u, py, """
...ooooo...
.oohhhhhoo.
ohhbbbbbhho
ohbbbbbbbao
ohhbbbbbhao
.oohhhhaoo.
...ooooo...
""", {'o': K[1], 'a': '#b9c0c4', 'h': '#e3e7e4', 'b': '#f8f8f3'})
                c.r(x + u - 2, py + 1, x + u - 2, py + 5, STN[2])
                c.r(x + u + 12, py + 1, x + u + 12, py + 5, STN[2])
        for (n, x) in SPREAD[v]:
            x = 13 + int(round((x - 14) * .87))
            g, P = FOOD[n]
            hgt = len(g.strip('\n').split('\n'))
            wd = max(len(q) for q in g.strip('\n').split('\n'))
            c.on(rect(w, h, x + 1, 32, x + wd, 33) & cl, K[2])                                                  # what it stands in
            c.grid(x, 33 - hgt, g, {'o': OUT, **P})
    if state == 'bare':                                                                                  # what nobody carried home, different on each: the cloth folded, a jug, plates in a pile
        X = (78, None, 22)[v]
        if X:
            c.r(X + 2, 34, X + 26, 35, OAK[2])
            c.box(X, 20, X + 23, 33, CLOTH[v][0][4])
            c.r(X + 1, 29, X + 22, 32, CLOTH[v][0][2])
            c.r(X + 1, 28, X + 22, 28, CLOTH[v][0][1])
            c.r(X + 1, 31, X + 22, 31, CLOTH[v][1])
            c.r(X + 14, 21, X + 22, 27, CLOTH[v][0][3])
        if v != 1:
            X = (52, 0, 88)[v]
            c.r(X + 2, 33, X + 9, 34, OAK[2])
            c.grid(X, 23, FOOD['jug'][0], {'o': OUT, **FOOD['jug'][1]})
        else:
            c.r(28, 35, 43, 36, OAK[2])
            for q in range(4):
                c.grid(26, 29 - q * 2, "...oooooooo...\n.oohhhhhhhhoo.\nohhbbbbbbbbhao\n.oohhhhhhaaoo.\n...oooooooo...", {'o': OUT if q == 0 else '#6f757c', 'a': '#b9c0c4', 'h': '#e3e7e4', 'b': '#f8f8f3'})
    for x in ((40, 72), (41, 74), (102, 72))[v] if state != 'bare' else ((38,), (84,), ())[v]:                                  # candles
        c.r(x - 1, 20, x + 2, 30, OUT)
        c.r(x, 21, x + 1, 28, CRM[4])
        c.r(x + 1, 21, x + 1, 28, CRM[2])
        c.r(x - 3, 29, x + 4, 32, OUT)
        c.r(x - 2, 30, x + 3, 31, BRS[1])
        c.r(x - 2, 30, x + 1, 30, BRS[3])
        c.px(x, 19, OUT)
        if state == 'lit':
            c.grid(x - 1, 14, ".uv.\n.vv.\nuvvu\nuwwu\n.wu.", {'u': LIT[2], 'v': LIT[3], 'w': LIT[4]})
    W.ring_out(c)
    return c


def form():
    """the long bench that goes with it, 100 px. Canvas 120 x 24, foot 20"""
    w, h, FT = 120, 24, 20
    c = Cv(w, h)
    for x in (17, 97):
        c.r(x, 9, x + 5, FT, OAK[2])
        c.r(x, 9, x + 1, FT, OAK[3])
        c.r(x + 5, 9, x + 5, FT, OAK[1])
    c.r(10, 4, 109, 9, OAK[4])
    c.r(10, 4, 109, 4, OAK[5])
    c.r(10, 10, 109, 12, OAK[2])
    c.r(10, 12, 109, 12, OAK[1])
    for z in range(9):
        a = 13 + (z * 31) % 84
        c.r(a, 6 + z % 3, a + 8 + z % 5, 6 + z % 3, OAK[3])
    W.ring_out(c)
    return c


def lanterns(lit_=False):
    """two poles and a string of paper lamps between them. Canvas 164 x 128, feet at row 122, the poles 144 px apart at x 10 and 154"""
    w, h, FT = 164, 128, 122
    c = Cv(w, h)
    for x in (10, 154):
        c.r(x - 3, 8, x + 2, FT, OUT)
        c.r(x - 2, 9, x - 1, FT - 1, OAK[4])
        c.r(x, 9, x, FT - 1, OAK[3])
        c.r(x + 1, 9, x + 1, FT - 1, OAK[1])
        c.r(x - 4, FT - 7, x + 3, FT, OUT)
        c.r(x - 3, FT - 6, x + 2, FT - 1, STN[3])
        c.r(x - 3, FT - 6, x + 2, FT - 6, STN[5])
        c.r(x + 1, FT - 5, x + 2, FT - 1, STN[1])
        c.box(x - 3, 5, x + 2, 9, OAK[4])
        for q in range(4):
            c.r(x - 2, 30 + q * 21, x + 1, 30 + q * 21, OAK[1])
    y = lambda x: 13 + 22 * (1 - ((x - 82) / 72) ** 2)
    for x in range(12, 153):
        c.r(x, int(round(y(x))), x, int(round(y(x))) + (abs(x - 82) > 40), OUT)
    C = [(CRM[1], CRM[2], CRM[3], CRM[4]), (RED[0], RED[1], RED[2], RED[3]), (PUM[0], PUM[1], PUM[2], PUM[3])]
    L = [(LIT[1], LIT[2], LIT[3], LIT[4]), (RED[2], '#e0703c', PUM[3], LIT[3]), (PUM[1], PUM[2], LIT[2], LIT[3])]
    for i, x in enumerate(range(22, 146, 15)):
        a, b, d, e = (L if lit_ else C)[i % 3]
        Y0 = int(round(y(x))) + 1
        c.grid(x - 5, Y0, """
....o......
...ooooo...
..obbdbbo..
.obddeddbo.
oabdeeedbao
oabdeeedbao
oabdeeedbao
.oabdedbao.
..oabdbao..
...ooooo...
....o.o....
""", {'o': OUT, 'a': a, 'b': b, 'd': d, 'e': e})
    return c


def chalkboard():
    """the seating, chalked: a slate on an easel, the six tables drawn on it with a mark at every place, and one place ringed. Canvas 76 x 84, foot 78"""
    w, h, FT = 76, 84, 78
    c = Cv(w, h)
    for (a, b) in ((14, 6), (60, 68)):
        c.on(poly(w, h, [(a, 6), (a + 4, 6), (b + 4, FT), (b, FT)]), OAK[3])
        c.on(poly(w, h, [(a + 3, 6), (a + 4, 6), (b + 4, FT), (b + 2, FT)]), OAK[1])
    c.box(6, 8, 69, 60, OAK[3])
    c.r(7, 9, 68, 9, OAK[5])
    c.r(7, 9, 7, 59, OAK[4])
    c.r(7, 58, 68, 59, OAK[1])
    sl = rect(w, h, 10, 12, 65, 55)
    c.on(sl, '#2a3331')
    c.on(sl & (nz(w, h, 12, 50) > .1), '#313c39')                                                        # where it's been wiped
    c.on(sl & (nz(w, h, 9, 51) > .27), '#3b4744')
    c.on(edge(sl), OUT)
    K, K2 = '#e9ebe2', '#a9b4ac'
    word(c, 38 - width('SUPPER') // 2, 15, 'SUPPER', K)
    c.r(16, 24, 59, 24, K2)
    for x in (13, 31, 49):
        for y in (29, 42):
            c.r(x, y, x + 13, y + 5, K)
            c.r(x + 1, y + 1, x + 12, y + 4, '#2a3331')
            for q in range(3):
                c.r(x + 1 + q * 5, y - 2, x + 2 + q * 5, y - 2, K2)
                c.r(x + 1 + q * 5, y + 8, x + 2 + q * 5, y + 8, K2)
    c.grid(35, 48, ".kkkk.\nk....k\nk....k\nk....k\n.kkkk.", {'k': PUM[3]})                                      # yours
    c.r(8, 61, 67, 63, OAK[4])                                                                          # the ledge, chalk on it
    c.r(8, 63, 67, 63, OAK[1])
    c.r(20, 60, 24, 61, '#f4f4ec')
    c.r(44, 60, 47, 61, PUM[3])
    W.ring_out(c)
    return c


FRUIT = {'round': """
..bbb..
.bddbb.
bdddbba
bbdbbba
bbbbbaa
.bbbaa.
..aaa..
""", 'pump': """
....kk.....
..bbkbbb...
.bdbabbbab.
bddbabdbaba
bddbabdbaba
bdbbabbbaba
.bbbabbaaa.
..baaaaaa..
""", 'long': """
...bbbbbbb.kk
.bbdddddbbbk.
bbddbbbbbbbb.
bbbbbbbbbbaa.
.bbbbbbaaaa..
...aaaaaa....
"""}


def mound(c, x0, x1, base, hi, ramp, seed=0, kind='round'):
    """round things piled in a crate, each one whole, with the dark of the next one's shade round it. The pile turns too: its upper left takes the light, its
    right end and what lies low doesn't. ramp: dark to light, five"""
    rng = np.random.default_rng(900 + seed)
    g = FRUIT[kind].strip('\n').split('\n')
    w, h = max(map(len, g)), len(g)
    step = {'round': 5.6, 'pump': 9.0, 'long': 11.0}[kind]
    mid, hw = (x0 + x1) / 2, (x1 - x0) / 2
    R = []
    for r_ in range(6):
        y = base - h + 1 - r_ * (h - (3 if kind == 'round' else 4))
        room = 2 * hw * np.sqrt(max(0, 1 - (r_ * (h - 3.2) / (hi + 3.0)) ** 2)) if r_ else 2 * hw + 1
        n = int(room // step)
        if n < 1 or base - y - h + 1 > hi:
            break
        for q in range(n):
            x = mid + (q - (n - 1) / 2) * step - w / 2 + rng.uniform(-.5, .5)
            R.append((r_, x, y + int(rng.integers(0, 2)) * (r_ > 0)))
    for (r_, x, y) in sorted(R, key=lambda t: -t[0]):                                                       # the far ones first
        f = (x + w / 2 - mid) / hw - r_ * .55 + .1
        k = 0 if f > .62 else 1
        t = Cv(c.w, c.h)
        t.grid(int(round(x)), y, FRUIT[kind], {'a': ramp[k], 'b': ramp[k + 1], 'd': ramp[k + 2 + (k and f < -.2)], 'k': '#4f5a34'})
        e = ndi.binary_dilation(t.m, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)) & ~t.m & c.m
        c.on(e, M(OUT, ramp[0], .45))
        c.over(t)


HEAPS = {'apple': RED, 'green': ['#33401f', '#566a2c', '#7f973c', '#a6b953', '#d3da84'], 'russet': ['#4a1c22', '#8a3a28', '#bd5c36', '#dc8450', '#f2b57e'], 'squash': PUM, 'gold': ['#5e4120', '#97702c', '#cfa445', '#e6c263', '#f7e6a4'],
         'marrow': ['#223222', '#3a5230', '#577540', '#7f9a55', '#b0bf7c'], 'potato': ['#4a352a', '#74553c', '#a17d5c', '#bf9a74', '#dcbf9a']}


def stall(kind='apples'):
    """a market stall: four posts, a striped cloth, a counter with crates tipped toward you. Canvas 108 x 112, foot 104"""
    w, h, FT = 108, 112, 104
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.r(12, 34, 95, FT - 30, '#2b1f22')                                                                    # the dark at the back of it
    for x in (22, 80):
        c.r(x, 34, x + 3, FT - 30, OAK[1])
    for q in range(3):                                                                                  # what hangs there
        c.grid(34 + q * 14, 40, "..k..\n..k..\n.uvu.\nuvvvu\nuuvuu\n.uuu.", {'k': OAK[3], 'u': ('#9a6a3a', RED[1], '#7c8a4a')[q], 'v': ('#cf9a54', RED[2], '#a4b064')[q]})
    c.r(8, FT - 34, 99, FT - 24, OAK[4])                                                                  # the counter from above
    c.r(8, FT - 34, 99, FT - 34, OAK[5])
    R = {'apples': ('apple', 'green', 'russet'), 'squash': ('squash', 'gold', 'marrow')}[kind]
    for i, x in enumerate((11, 41, 71)):
        c.box(x, FT - 46, x + 26, FT - 27, OAK[1])
        t = Cv(w, h)
        mound(t, x + 1, x + 25, FT - 31, 12, HEAPS[R[i]], 10 * len(kind) + i, {'squash': 'pump', 'marrow': 'long'}.get(R[i], 'round'))
        W.ring_out(t)
        c.over(t)
        c.r(x + 1, FT - 32, x + 25, FT - 28, OAK[3])
        c.r(x + 1, FT - 32, x + 25, FT - 32, OAK[5])
        c.r(x + 1, FT - 28, x + 25, FT - 28, OAK[1])
        c.box(x + 8, FT - 33, x + 18, FT - 28, CRM[3])
        c.r(x + 10, FT - 31, x + 16, FT - 31, OUT)
    for i, x in enumerate(range(8, 100, 12)):                                                              # its front
        k = 0 if x < 40 else 1 if x < 76 else 2                                                       # the front turns from the light in three breadths
        c.r(x, FT - 23, min(99, x + 11), FT - 2, OAK[3 - (k == 2)] if k != 1 else M(OAK[2], OAK[3], .55))
        c.r(x, FT - 23, x, FT - 2, OAK[4 - (k == 2)])
        c.r(min(99, x + 11), FT - 23, min(99, x + 11), FT - 2, OAK[1])
        c.r(x + 4, FT - 18 + (i * 5) % 7, x + 4, FT - 9 + (i * 5) % 7, OAK[1])
    c.r(8, FT - 23, 99, FT - 20, OAK[1])
    c.r(8, FT - 9, 99, FT - 7, OAK[2])
    c.r(8, FT - 9, 74, FT - 9, OAK[4])
    for x in (6, 97):
        c.r(x, 28, x + 4, FT, OAK[3])
        c.r(x, 28, x + 1, FT, OAK[4])
        c.r(x + 4, 28, x + 4, FT, OAK[1])
        c.r(x - 1, 28, x - 1, FT, OUT)
        c.r(x + 5, 28, x + 5, FT, OUT)
    a = Cv(w, h)
    C2 = {'apples': RED, 'squash': PUM}[kind]
    for y in range(6, 28):
        f = (y - 6) / 21
        xl, xr = 12 - 9 * f, 95 + 9 * f
        for x in range(int(np.ceil(xl)), int(xr) + 1):
            u = (x - xl) / (xr - xl) * 11
            k = int(u) % 2
            b_ = (1 if f < .16 else 2 if f < .54 else 1 if f < .82 else 0) - (u >= 7) - (u >= 9) * (f < .54)               # it bellies: brightest along its shoulder, turning under at the edge, its right end from the light
            a.px(x, y, (CRM if k == 0 else C2)[max(1, (2 if k == 0 else 1) + b_)])
    for x in range(3, 105):
        u = (x - 3) / 101 * 11
        k = int(u) % 2
        d = 4 + int(round(3 * np.sin((u % 1) * np.pi)))
        a.r(x, 28, x, 27 + d, (CRM if k == 0 else C2)[(2 if k == 0 else 1) + (x < 80) * (k == 0) * 0])
        a.px(x, 28, (CRM if k == 0 else C2)[1])
    a.on(rect(w, h, 0, 6, w - 1, 6) & a.m, CRM[2])
    W.ring_out(a)
    c.r(11, 34, 96, 38, '#1b1419')
    W.ring_out(c)
    c.over(a)
    return c


# ================================================================ what stands about
def barrel(v=0):
    """a stave barrel; v 1: open, full of apples. Canvas 32 x 38, foot 34"""
    w, h, FT = 32, 38, 34
    c = Cv(w, h)
    ys, xs = grid(w, h)
    t = (ys - 7) / 27
    hw = 10.4 + 2.6 * np.sin(np.clip(t, 0, 1) * np.pi)
    m = (np.abs(xs - 15.5) <= hw) & (ys >= 8) & (ys <= FT) & ~((ys > FT - 2) & (np.abs(xs - 15.5) > 9.4))
    u = (xs - 15.5) / hw
    for q in range(7):
        k = m & (u >= -1 + q * 2 / 7) & (u < -1 + (q + 1) * 2 / 7)
        c.on(k, OAK[(4, 4, 3, 3, 3, 2, 1)[q]])
        c.on(k & ~np.roll(k, 1, 1) & (q > 0), OAK[(3, 3, 2, 2, 1, 1, 0)[q]])
    c.on(m & (np.floor(u * 3.5 + 3.5) == 1) & (nz(w, h, 4, 3) > .1), OAK[5])
    for (a, b) in ((12, 14), (28, 30)):
        k = m & (ys >= a) & (ys <= b)
        c.on(k, IRN[2])
        c.on(k & (u < -.25) & (ys < b), IRN[4])
        c.on(k & (u > .55), IRN[1])
        c.on(k & (ys == b), IRN[0])
    top = ell(w, h, 15.5, 8, 10.6, 4)
    c.on(top, OAK[4])
    c.on(top & (ys < 6), OAK[5])
    i = ell(w, h, 15.5, 8, 8.6, 2.8)
    if v == 0:
        c.on(i, OAK[3])
        c.on(i & (xs.astype(int) % 5 == 0), OAK[1])
        c.on(i & ~np.roll(i, 1, 0), OAK[1])
    else:
        c.on(i, '#2b1f22')
        for q, (x, y) in enumerate(((8, 6), (12, 4), (16, 5), (20, 6), (10, 8), (14, 7), (18, 8))):
            a, b, d = ((RED[1], RED[2], RED[4]), (RED[1], RED[3], RED[4]), ('#5c7030', '#8ca044', '#c2cc74'))[q % 3]
            c.grid(x - 1, y - 2, ".bb.\nbdbb\nbbba\n.aa.", {'a': a, 'b': b, 'd': d})
    W.ring_out(c)
    return c


def crate(fill='apples'):
    """a slatted crate, tipped enough to see in. Canvas 38 x 34, foot 30"""
    w, h, FT = 38, 34, 30
    c = Cv(w, h)
    c.box(3, 7, 34, 18, '#2b1f22')
    g = rect(w, h, 5, 5, 32, 17)
    t = Cv(w, h)
    mound(t, 4, 33, 19, 11, HEAPS[{'apples': 'apple', 'potatoes': 'potato'}[fill]], 40 + len(fill))
    W.ring_out(t)
    c.over(t)
    c.box(2, 16, 35, FT, OAK[2])
    for y in (17, 22, 27):
        c.r(3, y, 34, y + 3 - (y == 27), OAK[4 if y < 27 else 3])
        c.r(24, y, 34, y + 3 - (y == 27), OAK[3 if y < 27 else 2])
        c.r(3, y, 23, y, OAK[5])
        c.r(3, y + 4, 34, y + 4, OUT) if y < 27 else None
        c.r(12 + y % 7, y + 2, 22 + y % 5, y + 2, OAK[3])
    for x in (3, 31):
        c.r(x, 17, x + 3, FT - 1, OAK[3])
        c.r(x, 17, x, FT - 1, OAK[5])
        c.r(x + 3, 17, x + 3, FT - 1, OAK[1])
        for y in (19, 24, 28):
            c.px(x + 1, y, OAK[0])
    W.ring_out(c)
    return c


def sacks():
    """three sacks of feed leaning together: fat, slumped at the foot, two tied at the neck with their ears up, one open on its grain. Each turns from the
    light in one lit side and one dark. Canvas 52 x 44, foot 40"""
    w, h, FT = 52, 44, 40
    c = Cv(w, h)
    ys, xs = grid(w, h)
    S = ['#4e3b36', '#7d6350', '#a88b6b', '#cbb08a', '#e4d0aa', '#f3e6c8']
    for (x, y, hw, ht, tie, sd) in ((35, 39, 12, 32, 1, 3), (14, 39, 12, 29, 1, 1), (26, 40, 13, 19, 0, 2)):
        t = Cv(w, h)
        u = (y - ys) / ht
        prof = np.interp(u, [0, .05, .22, .5, .68, .76, .80, .88, 1.0], [.84, .96, 1.0, .90, .60, .30, .28, .46, .52] if tie else [.86, .97, 1.0, .98, .92, .90, .88, .86, .80])
        lean = (sd - 2) * 1.2 * u
        q = (xs - x - lean) / (hw * prof)
        m = (np.abs(q) <= 1) & (u >= 0) & (u <= 1)
        if tie:
            m &= ~((u > .86) & (np.abs(q) < .28) & (u > .92))                                        # the notch between its ears
        n = nz(w, h, 8, 60 + sd) * .5
        f = q * .9 - (u - .45) * .55 + n
        t.on(m, S[3])
        t.on(m & (f < -.42), S[4])
        t.on(m & (f < -.95), S[5])
        t.on(m & (f > .22), S[2])
        t.on(m & (f > .72), S[1])
        t.on(m & (u < .07), S[1])
        for (a, b, k) in ((-.45, .30, 1), (.10, -.25, 1), (.52, .12, 1)):                                 # creases, down from the neck
            ln = m & (np.abs(q - a - b * (.7 - u)) < .055) & (u > .40) & (u < (.72 if tie else .80))
            t.on(ln, S[1] if a > 0 else S[2])
        if tie:
            t.on(m & (u > .735) & (u < .80), '#6e4a34')
            t.on(m & (u > .77) & (u < .80) & (q < .2), '#a87a4c')
        else:
            e = ((xs - x) / (hw * .80)) ** 2 + ((ys - (y - ht)) / 4.2) ** 2 <= 1
            t.on(e, S[4])
            g = ((xs - x) / (hw * .60)) ** 2 + ((ys - (y - ht) - .5) / 2.6) ** 2 <= 1
            t.on(g, '#c08a34')
            t.on(g & (nz(w, h, 2, 66) > .05), '#ecc872')
            t.on(g & (xs > x + 3), '#7c5222')
            t.r(x - 7, y - 11, x + 5, y - 11, RED[2])
            t.r(x - 5, y - 8, x + 3, y - 8, RED[2])
        W.ring_out(t)
        c.over(t)
    return c


def pumpkins():
    """three pumpkins on the ground, one split and one still with its vine. Canvas 50 x 34, foot 30"""
    w, h = 50, 34
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for (x, y, rx, ry, q) in ((35, 20, 10, 8, 2), (15, 19, 12, 10, 0), (28, 25, 7, 5.5, 1)):
        t = Cv(w, h)
        m = ((xs - x) / rx) ** 2 + ((ys - y) / ry) ** 2 <= 1
        t.on(m, PUM[2])
        u = (xs - x) / np.maximum(rx * np.sqrt(np.clip(1 - ((ys - y) / ry) ** 2, .02, 1)), 1)
        t.on(m & (u < -.15), PUM[3])
        t.on(m & (u > .5), PUM[1])
        for z in (-.62, -.22, .22, .62):
            t.on(m & (np.abs(u - z) < .7 / rx), PUM[1 if z < .5 else 0])
        t.on(m & (u > -.55) & (u < -.3) & (ys < y - ry * .15) & (ys > y - ry * .75), PUM[4])
        t.on(m & (ys > y + ry * .72), PUM[1])
        W.ring_out(t)
        t.grid(x - 2, int(y - ry) - 3, ".oo..\no21o.\n.o21o\n.o21o\n..oo.", {'o': OUT, '2': '#8ca044', '1': '#5c7030'})
        c.over(t)
    return c


def planter():
    """half a barrel planted with asters. Canvas 38 x 40, foot 36"""
    w, h, FT = 38, 40, 36
    c = Cv(w, h)
    b = barrel(0)
    c.a[18:37, 3:35] = b.a[16:35]
    c.a[:18] = 0
    rng = np.random.default_rng(8)
    pts = sorted([(int(rng.normal(18, 7)), int(rng.normal(13, 4))) for _ in range(95)], key=lambda p: p[1])
    for (x, y) in pts:
        if 3 < x < 33 and 4 < y < 21:
            c.grid(x, y, ('.b\nab', 'b.\nba', 'bc\nab')[int(rng.integers(0, 3))], {'a': MOS[0], 'b': MOS[1], 'c': MOS[2]})
    for q, (x, y) in enumerate(((7, 9), (12, 5), (18, 3), (24, 6), (29, 10), (10, 13), (16, 10), (22, 12), (27, 15), (14, 16), (20, 17), (7, 16))):
        a, b_ = (('#8d6a9a', '#c4a0cc'), (RED[2], RED[4]), (PUM[3], PUM[4]))[(q * 2) % 3 if q % 4 else 0]
        c.grid(x, y, ".b.\nbyb\n.a.", {'a': a, 'b': b_, 'y': GLD[2]})
    W.ring_out(c)
    return c


def hydrant():
    """Canvas 24 x 34, foot 30"""
    c = Cv(24, 34)
    c.grid(3, 3, """
......ooo.......
.....obbdo......
....obccbdo.....
...ooooooooo....
...obccbbddo....
..oooooooooooo..
...obcbbddo.....
...obcbbddo.....
.oooobbbdoooo...
obcoobgbdoobdo..
obcobggbdoobdo..
.ooooobbdoooo...
...obcbbddo.....
...obcbbddo.....
...obcbbddo.....
...obcbbddo.....
...obcbbddo.....
...obcbbddo.....
...obcbbddo.....
..oooooooooooo..
..obccbbbbddo...
..ooooooooooo...
.obccbbbbbdddo..
.ooooooooooooo..
""", {'o': OUT, 'b': RED[2], 'c': RED[4], 'd': RED[1], 'g': IRN[3]})
    sod(c, 27, 98, 5, 15, tall=.6)
    return c


def memorial():
    """the names of those the town sent away: an obelisk on three steps, a bronze plate gone green. Canvas 56 x 116, foot 110"""
    w, h, FT = 56, 116, 110
    c = Cv(w, h)
    for q, (hw, y0, y1) in enumerate(((23, FT - 7, FT), (19, FT - 15, FT - 8), (15, FT - 24, FT - 16))):
        b = standing(w, h, rect(w, h, 28 - hw, y0, 27 + hw, y1), 5, STN, 700 + q, y1 + 1, .6 if q == 0 else 0, wet=q == 0)
        W.ring_out(b)
        c.over(b)
    ys, xs = grid(w, h)
    sh = poly(w, h, [(17, FT - 27), (21, 18), (28, 6), (35, 18), (39, FT - 27)])
    t = Cv(w, h)
    t.on(sh, STN[4])
    t.on(sh & (xs > 27 + (ys - 6) * .02), STN[3])
    e = 28 + (ys - 18) * (11 / 65)
    t.on(sh & (xs > e - 3 + (ys < 18) * 0), STN[2])
    t.on(sh & ~np.roll(sh, 1, 1), STN[5])
    n = nz(w, h, 8, 44)
    t.on(sh & (n > .22) & (xs < 30), STN[5])
    t.on(sh & (n < -.24), M(STN[3], STN[2], .5))
    t.on(sh & (ys > 17) & (ys < 19), STN[2])
    W.ring_out(t)
    c.over(t)
    c.box(19, 50, 36, 74, '#4c6a5a')
    c.r(20, 51, 35, 51, '#86a48c')
    c.r(20, 51, 20, 73, '#6b8a76')
    rng = np.random.default_rng(6)
    F.carve(c, rect(w, h, 21, 52, 34, 73), 22, 34, (54, 57, 60, 63, 66, 69), '#22352f', '#6b8a76', rng, jit=2)
    sod(c, FT, 99, 5, 50, tall=.7)
    return c
