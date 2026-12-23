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
""", 8), 'pail': ("""
..ooo..
.o...o.
ooooooo
ocbbbao
.ocbao.
.obbao.
.ooooo.
""", 7), 'boot': ("""
.oooo..
.ocbo..
.ocbo..
.obbo..
.obbooo
.obbbbo
.oooooo
""", 7), 'hat': ("""
...oooo...
..occbbo..
..obbbao..
oooaaaaooo
ocbbbbbbao
.oooooooo.
""", 10), 'kettle': ("""
..oooo...
.o....o..
.oooooo..
ocbbbaooo
ocbbbaaao
obbbbaoo.
.ooooo...
""", 9), 'broom': ("""
.oo.
.oo.
.oo.
.oo.
occo
ocbo
obbo
oooo
""", 4), 'lamp': ("""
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


STOCK = {'food': (('jar', 'tin', 'jar', 'loaf', 'jar', 'tin', 'jar'), ('tin', 'jar', 'bolt', 'jar', 'tin', 'jar'), ('pump', 'loaf', 'pump', 'loaf', 'pump')),
         'dry': (('kettle', 'lamp', 'hat', 'lamp', 'pail'), ('boot', 'boot', 'broom', 'pail', 'broom', 'boot', 'boot'), ('bolt', 'pump', 'bolt', 'bolt', 'pump'))}


def shop_window(c, x0, y0, x1, y1, stock, lit_):
    """a display window: three tall panes, what's for sale standing in it, the street's light across the glass"""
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
    c.r(x0, y1 - 6, x1, y1 - 5, '#6d5446' if not lit_ else LIT[1], g)
    for row, (L, foot) in enumerate(zip(STOCK[stock], (sh - 1, y1 - 7, y1))):                               # each window has its own things in it
        free = (x1 - x0 + 1) - sum(GOODS[k][1] for k in L)
        step = free / (len(L) + 1)
        x = x0 + step
        for q, k in enumerate(L):
            pal = (PUM[1], PUM[2], PUM[3]) if k == 'pump' else ('#7c4a22', '#c08a44', '#ecc88a') if k in ('loaf', 'hat', 'broom') else ('#4a2c22', '#7a4a34', '#a87450') if k == 'boot' else ('#5d707c', '#8fa3ac', '#d3dcdd') if k in ('pail', 'kettle') else GP[(q * 2 + row) % 5]
            put(c, k, int(round(x)), foot, pal, g)
            x += GOODS[k][1] + step
    w3 = (x1 - x0 + 1) // 3
    for i in (1, 2):
        c.r(x0 + w3 * i, y0, x0 + w3 * i + 1, y1, GRN[2])
        c.r(x0 + w3 * i, y0, x0 + w3 * i, y1, GRN[3])
    if not lit_:                                                                                 # one glint to a window, right across it, broken by the bars and the shelf
        for y in range(y0 + 1, y1):
            X = x0 + 40 - (y - y0)
            if (y - y0) in (9, 10, 14, 15, 16, 23):
                continue
            k_ = g & (np.abs((xs - x0) % w3 - .5) > 1)
            c.r(X, y, X + 3, y, GLS[3] if y < y0 + 12 else GLS[2], k_)
            c.px(X + 6, y, GLS[2], k_)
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
    hm = np.clip(nz(TW, TH, 26, 70)[0] * 13 + nz(TW, TH, 7, 71)[0] * 5 + (xs[0] > 196) * 2.2 + .6, 0, 7)           # moss: one low cushion lying along the eave, thicker where the sun doesn't reach
    mo = rf & (ys > EV - hm) & (hm > 1.2)
    c.on(mo, MOS[1])
    c.on(mo & ~np.roll(mo, 1, 0) & (nz(TW, TH, 5, 72) > -.2), MOS[2])
    c.on(mo & (ys >= EV - 1), MOS[0])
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
    for (a, b, sd) in ((54, 104, 'food'), (184, 234, 'dry')):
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
    for (u, a, b) in ((2.35, 2, 9), (2.7, 1, 5), (8.4, 3, 12), (12.6, 1, 6), (16.3, 2, 8)):                     # rain has run down it here and there, on the pale stripes
        for y in range(T0 + a, T0 + b):
            f = (y - T0) / (T1 - T0)
            xl, xr = 38 - 8 * f, 249 + 8 * f
            aw.px(int(xl + (xr - xl) * u / 19), y, M(CRM[1], CRM[2], .6))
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
    Y.tidy(c, [c], 6.4)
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
    th = np.degrees(np.arccos(np.clip((xs - cx) / rx, -1, 1)))                                             # how far round the drum, whatever the height: its joints stand upright and close up at the sides
    a18 = th + np.where(dn < 8, 0, 9)
    k_ = np.floor(a18 / 18).astype(int)
    for q in range(-1, 22):
        t = STN[4] if q * 18 > 124 else STN[3] if q * 18 > 88 else STN[2] if q * 18 > 50 else M(STN[1], STN[2], .35)               # a drum: it turns from the light in four broad faces
        g = fr & (k_ == q)
        c.on(g, t)
        c.on(g & (np.floor(dn) == (1)), M(t, STN[4], .5))
        c.on(g & ((q * 7) % 5 == 1), M(t, STN[2], .5))
    c.on(fr & (k_ != np.roll(k_, 1, 1)), STN[1])
    c.on(fr & (np.floor(dn) == 8), STN[1])
    c.on(fr & (dn > 14), STN[4])                                                                        # a plinth course
    c.on(fr & (np.floor(dn) == 14), STN[1])
    c.on(fr & (dn > 14) & (ang < 88), STN[3])
    c.on(fr & (dn > 14) & (ang < 50), STN[2])
    c.on(fr & (dn > 14) & (np.floor((th + 5) / 15) != np.roll(np.floor((th + 5) / 15), 1, 1)), STN[1])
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
    for (t0, sd, n, wd) in ((.62, .20, 62, .17), (1.25, .30, 26, .10), (2.45, .10, 9, .06)):                      # leaves gone brown, blown into one corner and thin everywhere else
        for i in range(n):
            t_ = rng.normal(t0, sd)
            q = 1 - abs(rng.normal(0, wd))
            x, y = int(cx + np.cos(t_) * (rx - 14) * q), int(cy + 3 + np.sin(t_) * (ry - 12) * q)
            L = [('#4e3226', '#7a4c30', '#a06c40'), ('#5c4228', '#8c6a3a', '#b08e52'), ('#4a2a26', '#74402f', '#985a3c'), ('#6a3a22', '#a5612f', '#c98a48')][int(rng.integers(0, 4 if i % 3 == 0 else 3))]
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
""", {'a': '#5d707c', 'e': '#8fa3ac', 'h': '#d3dcdd'}), 'cheese': ("""
....oooooooo....
..ooddddddddoo..
.oddddddddddddo.
odddddddoddddddo
ocdddddoeoddddco
obccccoeefocccbo
obbbboeeeffobbbo
.oobboeeeffobo..
...ooooooooooo..
""", {'a': '#7a3f20', 'b': '#b5602c', 'c': '#d9a03c', 'd': '#f2cf74', 'e': '#fbe9b0', 'f': '#cfa445'}), 'bowl': ("""
...orroro..
..orsrrsro.
.oooooooooo
.ohbbbbbbao
..ohbbbbao.
...obbbao..
....oooo...
""", {'r': RED[2], 's': RED[4], 'h': '#d3dcdd', 'b': '#8fa3ac', 'a': '#5d707c'})}
CLOTH = ((['#8a7466', '#b5a084', '#d6c5a2', '#efe4c6', '#fdf7e4'], RED[2]), (['#4f5a4a', '#74836a', '#98a882', '#cbd6b0', '#e9efd2'], '#3f5a44'), (['#735528', '#a37f3e', '#c9a656', '#edd894', '#fcf0c4'], '#8a5426'))
# what stands on each: (food, its left edge, its foot row). Two spreads to a cloth. Nothing stands on a plate: the big things have the middle, the small ones the gaps
SPREAD = (((('jug', 55, 32), ('bird', 60, 39), ('pie', 14, 37), ('bowl', 32, 47), ('cheese', 86, 38)), (('bread', 14, 38), ('jug', 55, 32), ('bird', 64, 39), ('bowl', 82, 47), ('pie', 92, 38))),
          ((('cheese', 13, 37), ('jug', 34, 47), ('pie', 43, 38), ('squash', 63, 39), ('bread', 90, 37)), (('squash', 13, 38), ('bird', 40, 39), ('bowl', 57, 47), ('cheese', 65, 37), ('jug', 84, 47), ('pie', 94, 38))),
          ((('bread', 13, 37), ('jug', 55, 32), ('cheese', 36, 39), ('pie', 63, 37), ('bowl', 82, 47), ('squash', 88, 38)), (('pie', 13, 38), ('bowl', 32, 47), ('cheese', 40, 37), ('squash', 63, 39), ('jug', 84, 47), ('bread', 91, 37))))
WICKS = (33, 84)
PLACES = (17, 42, 67, 92)


def candle(c, x, foot, lit_, cream=True):
    """one in a brass stick, tall enough that its flame stands clear of the table"""
    c.r(x - 3, foot - 2, x + 4, foot, OUT)
    c.r(x - 2, foot - 1, x + 3, foot - 1, BRS[1])
    c.r(x - 2, foot - 1, x, foot - 1, BRS[3])
    c.r(x - 1, foot - 14, x + 2, foot - 2, OUT)
    c.r(x, foot - 5, x + 1, foot - 2, BRS[2])
    c.px(x, foot - 4, BRS[3])
    c.r(x, foot - 13, x, foot - 6, '#fffdf2')
    c.r(x + 1, foot - 13, x + 1, foot - 6, CRM[2])
    c.r(x, foot - 16, x, foot - 14, OUT)                                                                 # the wick, black from last time
    if lit_:
        c.grid(x - 2, foot - 23, "..oo..\n..oo..\n.ouvo.\nouvvo.\nouwwuo\nouwwuo\n.owwo.\n..oo..", {'o': '#a83c1c', 'u': '#f08a2c', 'v': '#ffd45c', 'w': '#fffbe0'})


def table(state='bare', v=0, gap=False, two=False):
    """a long table for eight: planks on two trestles. bare (with what nobody carried home); laid (a cloth, places, the food down the middle, candles out); lit
    (the candles burning). v: 0 to 2, three cloths; two: the second of that cloth's two spreads. gap: the one table with a place not laid, the second on the near side: the place
    ringed on the board. 108 px long. Canvas 128 x 76, foot 70: the top is lit from above, its near edge is in shade"""
    w, h, FT = 128, 76, 70
    c = Cv(w, h)
    ys, xs = grid(w, h)
    y0, y1 = 18, 49                                                                                      # the top, seen from above
    for x in (24, 98):                                                                                  # trestles
        c.on(poly(w, h, [(x - 6, FT), (x - 1, 46), (x + 3, 46), (x - 2, FT)]), OAK[1])
        c.on(poly(w, h, [(x + 4, FT), (x - 1, 46), (x + 3, 46), (x + 8, FT)]), OAK[2])
        c.r(x - 3, 61, x + 5, 62, OAK[0])
    c.r(10, y0, 117, y1, OAK[5])
    c.r(78, y0, 117, y1, M(OAK[4], OAK[5], .6))
    for q, y in enumerate((18, 26, 34, 42)):
        c.r(10, y + 7, 117, y + 7, OAK[2])
        for z in range(5):
            a = 13 + (z * 29 + q * 13) % 90
            c.r(a, y + 2 + (z + q) % 4, a + 9 + z % 4, y + 2 + (z + q) % 4, OAK[4] if (z + q) % 3 else OAK[3])
    for x in (10, 113):                                                                                # the cleats that hold the planks together
        c.r(x, y0, x + 4, y1, OAK[4])
        c.r(x, y0, x, y1, OAK[5])
        c.r(x + 4 if x < 50 else x, y0, x + 4 if x < 50 else x, y1, OAK[2])
    c.r(10, y1 + 1, 117, y1 + 6, OAK[1])                                                                 # its edge, from the light
    c.r(10, y1 + 1, 117, y1 + 1, OAK[0])
    c.r(10, y1 + 2, 74, y1 + 2, OAK[2])
    if state != 'bare':
        K, hem = CLOTH[v]
        cl = rect(w, h, 14, y0 - 1, 113, y1)
        top = np.full((h, w), 2)
        if state == 'lit':                                                                               # each candle has its own round of light, and the cloth goes back to dusk beyond it
            d = np.minimum(*[np.hypot(xs - x - .5, (ys - 30) * 1.35) for x in WICKS]) + nz(w, h, 6, 60 + v) * 5
            top = np.select([d < 10, d < 19, d < 31], [4, 3, 2], 1)
        for q in range(1, 5):
            c.on(cl & (top == q), K[q])
        if state == 'laid':
            c.on(cl & (xs > 80 + (ys - y0) * .5), M(K[1], K[2], .6))                                              # the far end of it, a breath darker
            c.on(cl & (ys < y0 + 2) & (xs < 80), K[3])
        for x in (39, 64, 89):                                                                         # ironed folds
            c.on(cl & (xs == x), M(K[1], K[2], .45) if state == 'laid' else K[1])
        hang = np.zeros_like(cl)
        for x in range(14, 114):
            d = 9 + int(round(1.5 * np.sin(x * .33 + v) + 1.2 * np.sin(x * .13 + 1 + v)))
            hang[y1 + 1:y1 + 1 + d, x] = True
        f = np.sin(xs * .33 + v) + .5 * np.sin(xs * .71 + 1) - (xs > 80) * .5
        c.on(hang, M(K[0], K[1], .55))                                                                     # the fall of it is in shade: the top lies flat
        c.on(hang & (f > .6), K[1])
        c.on(hang & (f < -.7), K[0])
        c.on(hang & ~np.roll(hang, 1, 0), K[0])
        c.on(hang & ~np.roll(hang, -3, 0) & np.roll(hang, -1, 0), M(hem, OUT, .15))
        c.on(cl & (ys == y0), M(hem, K[2], .35))
        for i, x in enumerate(PLACES):                                                                    # four a side, the near ones not set quite straight
            for (py, u) in ((y0 + 2, 0), (y1 - 9, 3)):
                if gap and u and i == 1:
                    continue
                q = x + u
                c.r(q + 3, py + 7, q + 10, py + 7, K[0])                                                      # what the plate throws: down, and to the right
                c.r(q + 10, py + 3, q + 11, py + 6, K[0])
                c.grid(q, py, """
...ooooo...
.oohhhhhoo.
ohhbbbbbeao
ohbbbbbbbao
ohbbbbbbeao
.oehbbeaao.
...ooooo...
""", {'o': '#6c7681', 'a': '#93a0aa', 'e': '#c3cbcc', 'h': '#ffffff', 'b': '#eef0ea'})
                c.r(q - 2, py + 1, q - 2, py + 3, '#e3e7e4')                                                         # the knife: a blade, and a dark handle
                c.r(q - 2, py + 4, q - 2, py + 6, '#4a3a3a')
        for (n, x, ft) in SPREAD[v][two]:
            g, P = FOOD[n]
            G_ = g.strip('\n').split('\n')
            hgt, wd = len(G_), max(map(len, G_))
            c.on(rect(w, h, x + 2, ft - 1, x + wd, ft) & cl, K[0])
            c.grid(x, ft - hgt, g, {'o': OUT, **P})
        for x in WICKS:
            candle(c, x, 31, state == 'lit')
    else:                                                                                                # what nobody carried home, different on each: the cloth folded, a jug, plates in a pile
        X = (76, None, 22)[v]
        if X:
            c.r(X + 2, 38, X + 26, 40, OAK[3])
            c.box(X, 24, X + 23, 38, CLOTH[v][0][4])
            c.r(X + 1, 34, X + 22, 37, CLOTH[v][0][2])
            c.r(X + 1, 33, X + 22, 33, CLOTH[v][0][1])
            c.r(X + 1, 36, X + 22, 36, CLOTH[v][1])
            c.r(X + 14, 25, X + 22, 32, CLOTH[v][0][3])
        if v != 1:
            X = (50, 0, 88)[v]
            c.r(X + 2, 43, X + 10, 44, OAK[3])
            c.grid(X, 34, FOOD['jug'][0], {'o': OUT, **FOOD['jug'][1]})
        else:
            c.r(28, 42, 43, 43, OAK[3])
            for q in range(4):
                c.grid(26, 36 - q * 2, "...oooooooo...\n.oohhhhhhhhoo.\nohhbbbbbbbbhao\n.oohhhhhhaaoo.\n...oooooooo...", {'o': OUT if q == 0 else '#6f757c', 'a': '#93a0aa', 'h': '#e3e7e4', 'b': '#f8f8f3'})
            candle(c, 84, 38, False)
    Y.tidy(c, [c], 7.8)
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


def lanterns(lit_=False, v=0):
    """two poles and a string of paper lamps between them, tied on with a turn of rope. v: 0 or 1, two strings that aren't the same. Canvas 164 x 128, feet at row 122, the poles 144 px apart at x 10 and 154"""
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
        c.r(x - 3, FT + 1, x + 7, FT + 1, '#3a3438')                                                           # where it stands on the stones
        c.r(x + 4, FT, x + 6, FT, '#3a3438')
    L = (((24, 0, 0), (43, 1, 1), (63, 2, 0), (82, 0, 1), (101, 1, 0), (121, 2, 1), (140, 0, 0)), ((25, 2, 0), (45, 0, 1), (66, 1, 0), (85, 2, 0), (105, 1, 1), (125, 0, 0), (141, 2, 0)))[v]       # (where, which paper, big)
    sag = (20, 17)[v]
    y = lambda x: 12 + sag * (1 - ((x - 82) / 72) ** 2) + (0, 1.5)[v] * np.sin((x - 10) / 144 * 2 * np.pi)
    rope = Cv(c.w, c.h)
    for x in range(14, 151):
        rope.px(x, int(round(y(x))) + 1, '#a07c54' if x < 100 and x % 5 else '#6a4c36')
    for (x, _, _) in L:
        rope.r(x, int(round(y(x))) + 1, x, int(round(y(x))) + 2, '#6a4c36')
    W.ring_out(rope)
    c.over(rope)
    for (x, s_) in ((10, 1), (154, -1)):                                                                  # two turns round the pole, a knot, a tail
        k = Cv(c.w, c.h)
        k.r(x - 3, 13, x + 2, 13, '#c29a68')
        k.r(x - 3, 15, x + 2, 15, '#a07c54')
        k.r(x + (1 if s_ > 0 else -4), 13, x + (3 if s_ > 0 else -2), 16, '#c29a68')
        k.px(x + (3 if s_ > 0 else -2), 16, '#6a4c36')
        k.r(x + (2 if s_ > 0 else -3), 17, x + (2 if s_ > 0 else -3), 20, '#a07c54')
        W.ring_out(k)
        c.over(k)
    for (x, hue, big) in L:
        lamp_(c, x, int(round(y(x))) + 2, big, hue, lit_)
    return c


PAPER = (['#7d6852', '#b59a74', '#dcc79a', '#f3e7c4', '#fffbe8'], ['#4a1c22', '#7f2b2c', '#b04236', '#d5664a', '#f0a07a'], ['#5c2a1c', '#a0501f', '#d67a2c', '#eea04a', '#fbd08a'])
GLOW = (['#c98a3c', '#eab558', '#fbd984', '#fff0b4', '#fffcd8'], ['#93301f', '#cf4f2a', '#ee7f3e', '#fbb45c', '#ffe9a4'], ['#a8521c', '#e07e28', '#f6a840', '#fdd272', '#fff2b8'])


def lamp_(c, x, y, big, hue, lit_):
    """one paper lamp on its loop: a dark cap, a fat body of paper over hoops, a cap below and a tassel. By day the light is on its left cheek; lit, it burns
    from the middle and its hoops show"""
    R = (GLOW if lit_ else PAPER)[hue]
    rx, ry = (7.6, 7.4) if big else (5.6, 5.2)
    H = int(round(ry * 2))
    cw = 3 if big else 2
    ys, xs = grid(c.w, c.h)
    cy = y + 4 + ry - .5
    m = ((np.abs(xs - x) / rx) ** 2.3 + (np.abs(ys - cy) / ry) ** 2.3) <= 1
    m &= (ys >= y + 4) & (ys < y + 4 + H)
    o = ndi.binary_dilation(m, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)) & ~m
    c.on(o, OUT)
    u = (xs - x) / rx
    v = (ys - cy) / ry
    if lit_:
        f = np.hypot(u + .12, v * .9)
        t = np.select([f < .34, f < .62, f < .86], [4, 3, 2], 1)
    else:
        f = u * .95 + v * .35
        t = np.select([f < -.62, f < -.12, f < .42, f < .80], [4, 3, 2, 1], 0)
        t = np.where((u < -.8) & (t == 4), 3, t)
    hoop = np.floor(ys - y - 4 - (3.2 if big else 2.4) * np.sqrt(np.clip(1 - u ** 2, 0, 1)) + 8) % 3 == 0                 # the hoops go round the ball: seen a little from above, each hangs lowest in its middle
    t = np.where(hoop, np.maximum(0, t - 1), t)
    for q in range(5):
        c.on(m & (t == q), R[q])
    for (a, b) in ((y + 1, y + 3), (y + 4 + H - 1, y + 4 + H + 1)):                                          # the caps
        c.r(x - cw - 1, a, x + cw + 1, b, OUT)
        c.r(x - cw, a + 1, x + cw, a + 1, '#7a5636')
        c.r(x - cw, a + 1, x - 1, a + 1, '#b98a54')
    e = y + 4 + H + 2
    c.r(x - 1, e, x + 1, e + (3 if big else 2), OUT)
    c.r(x, e, x, e + (2 if big else 1), RED[3] if hue != 1 else GLD[2])


def chalkboard():
    """the seating, chalked: a slate on an easel, the six tables drawn on it as they stand, four marks a side, and one place ringed by hand. Canvas 76 x 84, foot 78"""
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
    word(c, 38 - width('SUPPER') // 2, 14, 'SUPPER', K)
    c.r(16, 22, 59, 22, K2)
    for x in (12, 30, 48):
        for y in (27, 41):
            c.r(x, y, x + 15, y + 5, K)
            c.r(x + 1, y + 1, x + 14, y + 4, '#2a3331')
            for q in range(4):                                                                              # four a side, as the tables are laid
                c.r(x + 1 + q * 4, y - 2, x + 2 + q * 4, y - 2, K2)
                c.r(x + 1 + q * 4, y + 7, x + 2 + q * 4, y + 7, K2)
    c.grid(30, 44, """
....kkkkk..k
..kk.....kk.
.k.......kk.
k..........k
k..........k
k.........k.
.kk......k..
...kkkkkk...
""", {'k': '#ffb347'})                                                                                    # yours: the middle table of the near row, the second seat on its near side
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


SPUDS = ("""
..bbbb..
.bddbbb.
bddbbbbb
bbbbebba
.bbbbaa.
...aa...
""", """
.bbb....
bddbbb..
bdbbbbbb
bbebbbba
.bbbbaa.
...aaa..
""", """
..bbb.
.bddbb
bddbeb
bbbbba
bbbba.
.baa..
""", """
.bbb.
bddbb
bbbea
.baa.
""")


def spuds(c, x0, x1, base, ramp, seed=0):
    """potatoes: no two alike, tipped in anyhow, the heap lower on one side"""
    rng = np.random.default_rng(seed)
    mid, hw = (x0 + x1) / 2, (x1 - x0) / 2
    R = []
    for (row, n) in ((2, 2), (1, 4), (0, 5)):
        for q in range(n):
            g = SPUDS[(q * 3 + row * 2 + seed) % 4]
            G_ = g.strip('\n').split('\n')
            x = mid + (q - (n - 1) / 2) * (6.3 if n > 2 else 9) - (3 if row == 2 else 0) + rng.uniform(-1, 1) - len(G_[1]) / 2
            R.append((row, x, base - row * 4 - len(G_) + 1 + int(rng.integers(-1, 2)) * (row > 0), g, bool(rng.random() < .5)))
    for (row, x, y, g, flip) in R:
        k = 0 if (x + 3 - mid) / hw > .45 else 1
        t = Cv(c.w, c.h)
        t.grid(int(round(np.clip(x, x0, x1 - 6))), y, g, {'a': ramp[k], 'b': ramp[k + 1], 'd': ramp[k + 2], 'e': ramp[k]})
        e = ndi.binary_dilation(t.m, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)) & ~t.m & c.m
        c.on(e, M(OUT, ramp[0], .45))
        c.over(t)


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
    if kind == 'squash':                                                                                # maize in braids, herbs drying, a lantern
        for (x, n) in ((31, 4), (42, 3)):
            c.r(x + 2, 38, x + 2, 42, OAK[3])
            for q in range(n):
                c.grid(x, 42 + q * 4, ".gg..\ncdcd.\ndcdbo\n.cbo.", {'c': GLD[2], 'd': GLD[3], 'b': GLD[1], 'g': '#7f9a55', 'o': '#4a3a24'})
        for x in (56, 68):
            c.grid(x, 38, "...k...\n..kkk..\n..gkg..\n.gghgg.\n.ghggf.\nghggfgf\ng.gff.f\n..g.f..", {'k': OAK[3], 'g': '#64803f', 'h': '#94ab5c', 'f': '#3a5230'})
    for q in range(3 if kind != 'squash' else 0):                                                        # what hangs there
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
    if kind == 'squash':                                                                                # this one's front is planks laid long, a sack cloth hung over it with a gourd on it, and a basket left at its foot
        for q, y in enumerate((FT - 23, FT - 16, FT - 9)):
            c.r(8, y, 99, y + 6 - (q == 2), OAK[3])
            c.r(66, y, 99, y + 6 - (q == 2), OAK[2])
            c.r(8, y, 65, y, OAK[4])
            c.r(8, y + 6 - (q == 2), 99, y + 6 - (q == 2), OAK[1])
            for z in range(4):
                a = 12 + (z * 23 + q * 17) % 78
                c.r(a, y + 3, a + 8, y + 3, OAK[2] if a < 60 else OAK[1])
        c.r(8, FT - 23, 99, FT - 21, OAK[1])
        k = rect(w, h, 34, FT - 25, 73, FT - 5) & (ys < FT - 6 + np.round(1.3 * np.sin(xs * .5)))
        B_ = ['#5a463a', '#8a7058', '#b2977a', '#cfb898', '#e6d5b6']
        c.on(k, B_[3])
        c.on(k & (np.sin(xs * .42) > .75), B_[4])
        c.on(k & (np.sin(xs * .42) < -.7), B_[2])
        c.on(k & (xs > 62), B_[2])
        c.on(k & (xs > 62) & (np.sin(xs * .42) < -.3), B_[1])
        c.on(k & (ys < FT - 22), B_[4])
        c.on(edge(k), OUT)
        c.grid(44, FT - 21, FOOD['squash'][0], {'o': OUT, **FOOD['squash'][1]})
    else:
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
    if fill == 'potatoes':
        spuds(t, 4, 33, 18, HEAPS['potato'], 3)
    else:
        mound(t, 4, 33, 19, 11, HEAPS['apple'], 40 + len(fill))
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
    ys, xs = grid(w, h)
    n = nz(w, h, 4, 8) * 3
    m = ((xs - 18.5) / (15 + n)) ** 2 + ((ys - 15) / (10 + n * .7)) ** 2 <= 1                                      # one round mass of leaf, its left shoulder in the light
    m &= ys < 22
    f = (xs - 18) / 15 + (ys - 13) / 11 * .7 + nz(w, h, 3, 9) * .5
    c.on(m, MOS[1])
    c.on(m & (f < -.35), MOS[2])
    c.on(m & (f < -.8), M(MOS[2], '#c2cc74', .4))
    c.on(m & (f > .35), MOS[0])
    c.on(m & (f > .9), M(MOS[0], OUT, .4))
    rng = np.random.default_rng(8)
    for q in range(26):                                                                                 # leaves over its edges and one by one in it
        x, y = int(rng.uniform(5, 31)), int(rng.uniform(6, 20))
        if m[y, x]:
            v = float(f[y, x])
            c.grid(x, y, ('.b\nba', 'b.\nab', 'bb\n.a')[q % 3], {'a': MOS[1] if v < 0 else MOS[0], 'b': MOS[2] if v < .3 else MOS[1]})
    for (x, y, k) in ((5, 9, 0), (14, 3, 1), (23, 8, 2), (14, 13, 0)):                                        # four blooms you can count
        a, b_, d = (('#8a4f92', '#b67fc0', '#dfb4e0'), ('#b0762c', '#ecb44c', '#fbe39a'), (RED[1], RED[3], RED[4]))[k]
        c.grid(x, y, """
..ooooo..
.oddodbo.
oddbbbbbo
odbbyybbo
oobyzybao
obbbyybao
.obaobao.
..ooooo..
""", {'o': M(OUT, MOS[0], .5), 'a': a, 'b': b_, 'd': d, 'y': GLD[1], 'z': GLD[3]})
    W.ring_out(c)
    return c


def hydrant():
    """a hydrant, its big outlet to the front and a small one each side. Canvas 28 x 36, foot 32"""
    c = Cv(28, 36)
    c.grid(3, 2, """
.........ooo..........
........oddeo.........
......ooooooooo.......
.....obddccbbaao......
....obddcccbbbaao.....
....ooooooooooooo.....
...oddcccccbbbbaao....
...ooooooooooooooo....
.....oddccbbbaao......
.....oddccbbbaao......
..ooooddccbbbaaoooo...
.obdooddooooobaoobao..
.odcooooeeeeeoaoobao..
.odcooooeghhgeooobao..
.obdoodoehffheoaobao..
..ooooodehffheoaoooo..
.....oddeghhgeoao.....
.....oddoeeeeoaao.....
.....oddcooooaaao.....
.....oddccbbbaao......
.....oddccbbbaao......
.....oddccbbbaao......
.....oddccbbbaao......
.....oddccbbbaao......
....ooooooooooooo.....
...oddcccccbbbbaao....
...obbbbbbbaaaaaao....
...ooooooooooooooo....
..oddcccccccbbbbaao...
..obbbbbbbbaaaaaaao...
..ooooooooooooooooo...
""", {'o': OUT, 'a': RED[1], 'b': RED[2], 'c': RED[3], 'd': RED[4], 'e': IRN[2], 'g': IRN[3], 'h': IRN[4], 'f': IRN[1]})
    return c


def memorial():
    """the names of those the town sent away: an obelisk on three steps, a bronze plate gone green, flowers somebody keeps up. Canvas 56 x 116, foot 110"""
    w, h, FT = 56, 116, 110
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for q, (hw, y0, y1) in enumerate(((23, FT - 7, FT), (19, FT - 15, FT - 8), (15, FT - 24, FT - 16))):
        b = Cv(w, h)
        k = rect(w, h, 28 - hw, y0, 27 + hw, y1)
        edge_ = 27 + hw - int(hw * .5)                                                                       # the corner: front to the light, end from it
        b.on(k, STN[4])
        b.on(k & (nz(w, h, 9, 700 + q) > .16), M(STN[4], STN[3], .5))
        b.on(k & (xs > edge_), STN[2])
        b.on(k & (ys < y0 + 2), STN[5])
        b.on(k & (ys < y0 + 2) & (xs > edge_), STN[3])
        b.on(k & (ys == y1), STN[2])
        b.on(k & (ys == y1) & (xs > edge_), STN[1])
        W.ring_out(b)
        c.over(b)
    top, bot = 17, FT - 25                                                                               # the shaft: straight sides, one hard corner from the cap to the step
    k_ = np.clip((ys - top) / (bot - top), 0, 1)
    xl, xr, xe = 21 - 5 * k_, 34 + 5 * k_, 30 + 2.6 * k_
    sh = (ys >= top) & (ys <= bot) & (xs >= np.round(xl)) & (xs <= np.round(xr))
    cap = (ys < top) & (ys >= 5) & (xs >= np.round(29.5 - (ys - 5) * .75)) & (xs <= np.round(29.5 + (ys - 5) * .42))
    t = Cv(w, h)
    t.on(sh | cap, STN[4])
    n = nz(w, h, 11, 44)
    t.on(sh & (n > .2), M(STN[4], STN[5], .5))
    t.on(sh & (n < -.24), M(STN[4], STN[3], .5))
    t.on(sh & (xs > xe), STN[2])
    t.on(sh & (xs > xe) & (n < -.1), M(STN[1], STN[2], .55))
    t.on(sh & (xs == np.round(xl)), STN[5])
    t.on(cap & (xs <= 30), STN[5])
    t.on(cap & (xs > 30), STN[3])
    t.on(sh & (ys == top), STN[2])
    W.ring_out(t)
    c.over(t)
    c.box(20, 48, 31, 73, '#4c6a5a')
    c.r(21, 49, 30, 49, '#86a48c')
    c.r(21, 49, 21, 72, '#6b8a76')
    for q, y in enumerate((52, 55, 58, 61, 64, 67)):
        for (a, b) in (((23, 25), (27, 29)), ((23, 26), (28, 29)), ((23, 24), (26, 29)))[q % 3]:
            c.r(a, y, b, y, '#22352f')
    m = (nz(w, h, 7, 45) + .5 * nz(w, h, 3, 46) > .16) & c.m & ((ys > FT - 6) | (ys > FT - 14) & (xs > 38))
    c.on(m & (c.a[..., :3] != np.array(Y.rgb(OUT))).any(-1), MOS[1])
    c.on(m & ~np.roll(m, 1, 0) & (c.a[..., :3] != np.array(Y.rgb(OUT))).any(-1), MOS[2])
    for (x, y, a, b) in ((8, 91, RED[2], RED[4]), (12, 88, CRM[3], '#ffffff'), (16, 92, '#c98a2c', '#fbd98a'), (20, 89, RED[2], RED[4]), (13, 95, CRM[3], '#ffffff')):      # flowers, standing in a jar's worth of green on the step
        c.r(x + 1, y + 3, x + 1, FT - 8, '#3a5230')
        c.px(x, y + 6, '#64803f')
        c.px(x + 2, y + 5, '#64803f')
        c.grid(x - 1, y - 1, ".ooo.\nobbao\nobyao\noaaao\n.ooo.", {'o': OUT, 'a': a, 'b': b, 'y': GLD[2]})
    sod(c, FT, 99, 5, 50, tall=.7)
    return c


