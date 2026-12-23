#!/usr/bin/env python3
"""yard_f.py: the new world's first slice, the farmhouse yard, drawn at 1x (one art pixel = one game pixel, 32 px a tile).

What is here: the pieces' pixels and nothing else. yard.py composes the yard, lights it, measures it and exports the pieces;
yard_judge.py builds the critic's folder.
  house()      Grandpa's farmhouse front, as layers: back (the house and the porch floor), front (what stands before anyone on
               the porch: posts, rails, the steps' foot), lamp (the lit window, a glow layer), shadow (the ground shadow)
  fence()      the split-rail fence, as pieces
  well()       the well
  grass(), dirt(), soil()  the ground, seamless
The light comes from the top left. Objects carry one warm outline, #2e1a01; the ground carries none. Every colour is a step
of the master ramps (sh/ramps.json) or a stated mix of two. Small things are typed as grids; boards, shakes and courses are
laid by the functions below from typed lists of widths, flaws and patches.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import ndimage as ndi
import core as C

R, M = C.ramp, C.mix
OUT = C.OUTLINE


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


# ---------------------------------------------------------------- palettes (dark to light)
OCH, TAN, OXB, PLU = R('cloth', 'ochre'), R('cloth', 'tan'), R('cloth', 'oxblood'), R('cloth', 'plum')
WMID, WDRK, AUB = R('wood', 'mid'), R('wood', 'dark'), R('hair', 'auburn')
WHT, TEA, GRY, WRM, MOS = R('cloth', 'white'), R('cloth', 'teal'), R('stone', 'grey'), R('stone', 'warm'), R('cloth', 'moss')
IRN, RST, GLD, COP, AUT = R('metal', 'iron'), R('metal', 'rust'), R('metal', 'gold'), R('metal', 'copper'), R('leaves', 'autumn')
GLS, DEN, SMR = R('glass', 'glass'), R('cloth', 'denim'), R('leaves', 'summer')

# clapboard, once yellow: violet-brown seams to straw lights
WALL = [M(TAN[1], PLU[2], .45), M(OCH[2], PLU[3], .32), M(OCH[3], TAN[2], .35), M(OCH[4], TAN[5], .42), M(OCH[5], TAN[5], .45)]
# bare board where the paint has gone: silver grey, cool against the straw
BARE = [M(GRY[1], PLU[2], .3), M(WRM[2], GRY[2], .5), M(WRM[3], GRY[3], .35), M(WRM[4], GRY[4], .4)]
# shakes: a wine-dark roof, violet in the shade and copper where the sun is
ROOF = [M(PLU[1], OXB[1], .35), M(PLU[2], OXB[2], .55), M(PLU[3], OXB[3], .72), M(OXB[4], AUB[3], .45), M(COP[4], OXB[4], .35)]
# the porch's tin
TIN = [M(DEN[1], IRN[1], .5), M(M(TEA[2], DEN[2], .4), GRY[2], .5), M(TEA[3], GRY[3], .55), M(GRY[4], TEA[4], .35), M(GRY[5], TEA[5], .25)]
# trim: weathered on the house, fresh white round the lamp window
TRIM = [M(WRM[1], PLU[2], .3), M(WRM[2], TAN[2], .4), M(TAN[3], WRM[4], .5), M(TAN[4], TAN[5], .45), TAN[5]]
FRSH = [M(GLS[2], PLU[3], .4), M(GLS[2], WHT[2], .5), WHT[3], WHT[4], WHT[5]]
# boards underfoot, posts, rails
DECK = [M(WDRK[1], PLU[1], .35), M(WMID[2], OXB[2], .3), M(WMID[3], AUB[3], .35), M(WMID[4], COP[4], .3), M(WMID[5], OCH[4], .45)]
STON = [M(GRY[1], PLU[1], .35), M(GRY[2], PLU[3], .2), M(GRY[3], WRM[3], .4), M(GRY[4], WRM[4], .4), M(GRY[5], WRM[5], .4)]
BRIK = [M(OXB[1], PLU[1], .4), M(OXB[2], RST[2], .4), M(OXB[3], RST[3], .5), M(RST[4], OXB[4], .4), M(COP[4], RST[4], .4)]
DOOR = [M(TEA[1], PLU[1], .4), TEA[2], TEA[3], TEA[4], M(TEA[4], TEA[5], .5)]
LEAF = [M(OXB[1], AUT[1], .5), M(AUT[2], OXB[3], .4), AUT[3], AUT[4], AUT[5]]
MOSS = [MOS[2], MOS[3], MOS[4]]
DARK = M(PLU[1], OUT, .35)                         # the inside of things
GLASS = [M(DEN[1], PLU[1], .5), M(DEN[2], TEA[1], .5), M(DEN[3], GLS[2], .3), M(GLS[3], DEN[4], .3)]


class Cv:
    """a canvas; every fill is clipped to an optional mask"""

    def __init__(s, w, h):
        s.w, s.h = w, h
        s.a = np.zeros((h, w, 4), np.uint8)

    def on(s, mask, c):
        s.a[mask] = rgb(c) + (255,)

    def px(s, x, y, c, clip=None):
        if 0 <= x < s.w and 0 <= y < s.h and (clip is None or clip[y, x]):
            s.a[y, x] = rgb(c) + (255,)

    def r(s, x0, y0, x1, y1, c, clip=None):
        """a rectangle, both ends included"""
        x0, y0 = max(0, x0), max(0, y0)
        reg = s.a[y0:y1 + 1, x0:x1 + 1]
        if clip is None:
            reg[:] = rgb(c) + (255,)
        else:
            reg[clip[y0:y1 + 1, x0:x1 + 1]] = rgb(c) + (255,)

    def box(s, x0, y0, x1, y1, fill, line=OUT):
        s.r(x0, y0, x1, y1, line)
        s.r(x0 + 1, y0 + 1, x1 - 1, y1 - 1, fill)

    def grid(s, x, y, rows, pal, clip=None):
        for j, row in enumerate([q for q in rows.strip('\n').split('\n')]):
            for i, ch in enumerate(row):
                if ch not in '. ':
                    s.px(x + i, y + j, pal[ch], clip)

    def over(s, o, dx=0, dy=0):
        for (H, W) in [(o.h, o.w)]:
            ys, xs = np.nonzero(o.a[..., 3])
            Y, X = ys + dy, xs + dx
            k = (Y >= 0) & (Y < s.h) & (X >= 0) & (X < s.w)
            s.a[Y[k], X[k]] = o.a[ys[k], xs[k]]

    @property
    def m(s):
        return s.a[..., 3] > 0


def poly(w, h, pts):
    """pixels whose centres lie in a polygon, its edges included"""
    from PIL import Image, ImageDraw
    im = Image.new('1', (w, h))
    ImageDraw.Draw(im).polygon([tuple(p) for p in pts], fill=1, outline=1)
    return np.asarray(im).copy()


def edge(m):
    """the mask's outermost pixels, inside it"""
    p = np.pad(m, 1)
    return m & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])


def sh(cv, dys=None, dxs=None):
    """shift whole columns down by dys[x], or whole rows right by dxs[y] (sag and lean)"""
    a = np.zeros_like(cv.a)
    if dys is not None:
        for x in range(cv.w):
            d = int(dys(x))
            a[max(0, d):cv.h + min(0, d), x] = cv.a[max(0, -d):cv.h - max(0, d), x]
    else:
        for y in range(cv.h):
            d = int(dxs(y))
            a[y, max(0, d):cv.w + min(0, d)] = cv.a[y, max(0, -d):cv.w - max(0, d)]
    cv.a = a


# ---------------------------------------------------------------- materials
def shakes(cv, clip, v, tone, ramp, widths, courses, seed=0, lift=()):
    """a shake roof. v[y, x] = how far down the slope a pixel is; tone(x, course) = the plane's step at a shake's middle.
    Each course ends in one dark row, uneven by a pixel from shake to shake; joints are one step under the shake"""
    v = np.floor(v + 1e-6)
    v0 = 0
    for ci, ch in enumerate(courses):
        x = -(ci * 5 + seed * 3) % 9 - 9
        k = ci * 7 + seed
        while x < cv.w:
            w = widths[k % len(widths)]
            k += 1
            t = int(np.clip(tone(x + w // 2, ci), 0, 4))
            drop = (0, 1, 0, 0, 1, 0, 1)[(k * 3 + ci) % 7]
            sel = clip & (v >= v0) & (v < v0 + ch + 1)
            sel[:, :max(0, x)] = False
            sel[:, max(0, x + w):] = False
            body = sel & (v < v0 + ch - 1 + drop)
            cv.on(body, ramp[t])
            cv.on(sel & (v == v0 + ch - 1 + drop), ramp[max(0, t - 2)])                 # the butt's shadow
            if 0 <= x < cv.w:
                j = sel & (v < v0 + ch - 1)
                j[:, :x] = False
                j[:, x + 1:] = False
                cv.on(j, ramp[max(0, t - 1)])                                             # the joint
            x += w
        v0 += ch


def boards(cv, clip, y0, y1, h, ramp, joints=(), dark=(), light=()):
    """clapboard: a lit lip, a quiet face, one seam row"""
    for i, y in enumerate(range(y0, y1 + 1, h)):
        cv.r(0, y, cv.w - 1, y + h - 1, ramp[3], clip)
        cv.r(0, y, cv.w - 1, y, ramp[4], clip)
        cv.r(0, y + h - 1, cv.w - 1, y + h - 1, M(ramp[1], ramp[2], .45), clip)
        for (bi, xa, xb) in light:
            if bi == i:
                cv.r(xa, y + 1, xb, y + h - 3, ramp[4], clip)
        for (bi, xa, xb) in dark:
            if bi == i:
                cv.r(xa, y + 1, xb, y + h - 2, ramp[2], clip)
        for (bi, xj) in joints:
            if bi == i:
                cv.r(xj, y + 1, xj, y + h - 2, ramp[1], clip)


def courses(cv, clip, rows, ramp, lit=0, lips=True):
    """field stone or brick: typed rows [(y0, y1, [x edges], [tone per stone])]"""
    for (y0, y1, xs, ts) in rows:
        for (xa, xb), t in zip(zip(xs, xs[1:]), ts):
            cv.r(xa, y0, xb - 1, y1, ramp[0], clip)
            cv.r(xa, y0, xb - 2, y1 - 1, ramp[t], clip)
            if lips and t < 4:
                cv.r(xa, y0, xb - 3, y0, ramp[min(4, t + 1)], clip)


def drop(cv, mask, ramps, n=1):
    """a cast shadow: every colour of the given ramps goes n steps down its own ramp"""
    a = cv.a
    src = a.copy()
    for rp in ramps:
        cs = [rgb(c) for c in rp]
        for i in range(1, len(cs)):
            hit = mask & (src[..., 3] > 0) & (src[..., :3] == np.array(cs[i], np.uint8)).all(-1)
            a[hit] = cs[max(0, i - n)] + (255,)


# ================================================================ the farmhouse
HW, HH = 244, 222
FOOT = 206                                          # the row the walls stand on
WCX, WX0, WX1 = 181, 136, 226                       # the wing: its middle and its walls
RIDGE, EAVE = 32, 94                                # the main roof
PTOP, PEAVE = 97, 120                               # the porch roof
WALLF, DECKF = 172, 196                             # where the back wall meets the porch floor; the floor's front edge


def rake(x):
    return 42 + abs(x - WCX) * 1.236


def lab(c):
    c = np.asarray(c, float) / 255
    c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92)
    x = c @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / np.array([.9505, 1, 1.089])
    f = np.where(x > .008856, np.cbrt(x), 7.787 * x + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def tidy(ref, layers, d):
    """two colours the eye can't tell apart become one: the rarer takes the commoner's (Lab distance under d). Counted on the
    whole piece and done the same way on every layer of it"""
    cs, n = np.unique(ref.a[ref.m][:, :3], axis=0, return_counts=True)
    o = np.argsort(-n)
    cs, L_ = cs[o], lab(cs[o])
    keep, to = [], {}
    for i in range(len(cs)):
        near = [k for k in keep if np.linalg.norm(L_[k] - L_[i]) < d]
        if near and tuple(cs[i]) != rgb(OUT):
            to[tuple(cs[i])] = cs[min(near, key=lambda k: np.linalg.norm(L_[k] - L_[i]))]
        else:
            keep.append(i)
    for c in layers:
        src = c.a.copy()
        for a, b in to.items():
            c.a[(src[..., 3] > 0) & (src[..., :3] == np.array(a, np.uint8)).all(-1), :3] = b


def grid_of(w, h):
    return np.mgrid[0:h, 0:w].astype(float)


NOTE = """
ooooooo
oqqqqqo
oqmmmqo
oqqqqqo
oqmmqqo
oqqqqpo
ooooop.
"""
LAMP = """
.....oooo.....
....oghhgo....
....oghhgo....
....oghhgo....
...ogghhhgo...
..ogghffhhgo..
..oghffffhgo..
..oghfwwfhgo..
..oghfwwfhgo..
..ogghffhhgo..
...oghffhgo...
...obbbbbbo...
...ocdaabco...
....oaabco....
..oooaabcooo..
.odaaaabbbcco.
.oaeaaabbbcco.
.oaeaaabbbcco.
.obaaabbbbcco.
..obbbbbccco..
...ooobcooo...
....oabbco....
..oodaabbcoo..
..oaaabbbcco..
..oooooooooo..
"""
CHAIR = """
...oooooooooooo...
..oabbbbbbbbbbco..
..obooooooooooco..
..obo.oo.oo.ooco..
..obobcobcobcoco..
..obobcobcobcoco..
..obobcobcobcoco..
..obobcobcobcoco..
..obobcobcobcoco..
..obobcobcobcoco..
oooboooooooooocooo
oaabbbbbbbbbbbbbco
ooboooooooooooocoo
.obo..........oco.
.oboooooooooooooco
.obabbbbbbbbbbbco.
.oaaabbbbbbbbbbco.
.oooooooooooooooo.
..oco........oco..
..oco........oco..
.ooooooooooooooooo
oabbbbbbbbbbbbbbco
.oooooooooooooooo.
"""


def house():
    ys, xs = grid_of(HW, HH)
    L = {}
    # ------------------------------------------------ the main body
    b = Cv(HW, HH)
    # the back wall, in the porch's shade
    wall = np.zeros((HH, HW), bool)
    wall[92:WALLF + 1, 5:WX0 + 4] = True
    b.on(wall, WALL[3])
    boards(b, wall, 118, WALLF, 6, WALL, joints=((3, 58), (6, 120), (7, 20)), dark=((2, 6, 40), (7, 104, 130)))
    # its window, the curtains drawn since the funeral
    window_dark(b, 19, 133)
    door(b, 77, 125)
    hook(b, 119, 139)
    b.r(5, WALLF - 2, WX0, WALLF - 1, TRIM[1], wall)                                     # the skirting
    b.r(5, WALLF, WX0, WALLF, OUT, wall)
    sd = wall & (ys < 132)
    drop(b, sd, [WALL, TRIM, DOOR, BARE], 1)
    drop(b, wall & (ys < 128), [WALL, TRIM, DOOR, BARE], 1)
    drop(b, wall & (xs > WX0 - 12 + (ys - 124) * .12) & (ys >= 132), [WALL], 1)           # the corner by the wing
    # the porch floor, seen from above
    deck = np.zeros((HH, HW), bool)
    deck[WALLF + 1:DECKF + 1, 3:WX0 + 2] = True
    ybd = [(173, 176), (177, 181), (182, 186), (187, 191), (192, 195)]
    tb = [2, 3, 3, 3, 3]
    for (ya, yb), t in zip(ybd, tb):
        b.r(3, ya, WX0 + 1, yb, DECK[t], deck)
        b.r(3, yb, WX0 + 1, yb, DECK[1], deck)
    for (i, xj) in ((0, 44), (0, 104), (1, 24), (1, 88), (2, 60), (2, 118), (3, 36), (3, 98), (4, 16), (4, 126)):
        b.r(xj, ybd[i][0], xj, ybd[i][1] - 1, DECK[1], deck)
    for (i, xa, xb) in ((1, 78, 87), (2, 74, 100), (3, 76, 97), (3, 40, 52), (4, 74, 104)):       # worn pale by feet, door to steps
        b.r(xa, ybd[i][0], xb, ybd[i][1] - 1, DECK[4], deck)
    for (i, xa, xb) in ((1, 100, 112), (2, 10, 26), (4, 30, 41), (2, 121, 131)):
        b.r(xa, ybd[i][0] + 1, xb, ybd[i][0] + 2, DECK[2], deck)
    drop(b, deck & (ys < 175), [DECK], 1)
    drop(b, deck & (xs > WX0 - 8) & (ys < 190), [DECK], 1)
    # the main roof
    sag = 3.4 * np.sin(np.pi * np.clip((xs - 6) / 150, 0, 1)) ** 1.3
    rid, eav = RIDGE + sag + 2.4 * np.clip(xs / 160, 0, 1), EAVE + sag * .45
    v = (ys - rid) * (EAVE - RIDGE) / (eav - rid)
    lx = 7 - np.clip((v - 46) / 16, 0, 1) * 5
    roof = (v >= 0) & (v <= EAVE - RIDGE) & (xs >= lx) & (xs <= 160)

    def tone(x, c):
        t = 2
        if (c, x) and x < (74, 80, 86, 70, 58, 40, 0)[min(c, 6)] and x > (44, 30, 12, 14, 12, 10, 200)[min(c, 6)]:
            t = 3
        if c >= 6:
            t = 2
        if x > 112 + c * 2:
            t = 1
        return t
    shakes(b, roof & (v >= 5), v - 5, tone, ROOF, (9, 7, 11, 8, 10, 7, 12, 9, 8), (8, 8, 8, 8, 8, 8, 9), seed=1)
    # shakes a tone off their neighbours, in twos and threes, never a sprinkle
    # the mended place: a block of new cedar, a step lighter and warmer
    new = roof & (v >= 21) & (v < 37) & (xs >= 86) & (xs < 110) & ~((v >= 29) & (xs < 92))
    shakes(b, new, v - 21, lambda x, c: 3, [ROOF[1], BRIK[2], BRIK[3], M(COP[4], OCH[3], .4), COP[5]], (8, 7, 9), (8, 8), seed=4)
    # two shakes gone near the eave: the dark under them and a lit batten
    gone = roof & (v >= 45) & (v < 52) & (xs >= 56) & (xs < 70) & ~((v >= 49) & (xs > 64))
    b.on(gone, DARK)
    b.on(gone & (np.abs(v - 49) < .6), BARE[2])
    # moss where the water sits, low and on the shaded side
    for (cx, cv_, rx, ry) in ((16, 58, 9, 3), (28, 60, 7, 2), (104, 59, 12, 3), (118, 55, 7, 4), (94, 61, 8, 2)):
        blob(b, roof, xs, v, cx, cv_, rx, ry)
    # the ridge board
    cap = roof & (v < 5)
    b.on(cap, ROOF[3])
    b.on(cap & (v < 1.9), ROOF[4])
    b.on(cap & (v >= 4), ROOF[0])
    for xj in (47, 88, 121):
        b.on(cap & (xs == xj), ROOF[1])
    b.on(edge(roof), OUT)
    # the shadow the roof throws on the strip of wall over the porch
    strip = wall & (ys > 92) & (ys < 101) & ~roof
    b.on(strip, WALL[0])
    chimney(b)
    b.grid(63, 33, """
......ooo.
...ooodeo.
.oodeeeoo.
oeeeooo...
.oo.......
""", {'o': OUT, 'd': ROOF[3], 'e': ROOF[4]})
    # ------------------------------------------------ the porch roof: old standing-seam tin
    pr = Cv(HW, HH)
    pv = (ys - PTOP) / (PEAVE - PTOP)
    tin = (ys >= PTOP) & (ys <= PEAVE) & (xs >= 5 - pv * 5) & (xs <= WX0 + 3)
    pr.on(tin, TIN[2])
    pr.on(tin & (ys <= PTOP + 4), TIN[1])                                               # under the big roof's eave
    seams = [8, 22, 35, 49, 63, 76, 90, 104, 117, 130]
    for i, s0 in enumerate(seams):
        xx = np.round(s0 + (s0 - 70) * .055 * pv)
        w1 = seams[i + 1] if i + 1 < len(seams) else 142
        t = (3, 2, 3, 3, 2, 3, 2, 2, 1, 1)[i]
        pan = tin & (xs > xx) & (xs < np.round(w1 + (w1 - 70) * .055 * pv)) & (ys > PTOP + 4)
        pr.on(pan, TIN[t])
        if t == 3:
            pr.on(pan & (xs < xx + 4) & (ys > PTOP + 9), TIN[4] if i < 3 else TIN[3])
        pr.on(tin & (xs == xx), TIN[4] if i < 7 else TIN[3])
        pr.on(tin & (xs == xx + 1), TIN[0])
    # rust: it starts at the eave where the wet sits and climbs the seams, broad and low, its top edge uneven
    rust = [M(RST[2], OXB[2], .4), RST[3], RST[4]]
    for (xa, hs) in ((19, (2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 4, 4, 4, 3, 3, 3, 2, 2)), (90, (8, 8, 7, 6, 6, 5, 5, 5, 4, 4, 4, 5, 5, 4, 4, 3, 3, 3, 3, 2, 2, 2)),
                     (118, (7, 7, 6, 6, 5, 4, 4, 3, 3, 3, 2, 2))):
        for i, h in enumerate(hs):
            pr.r(xa + i, PEAVE - h, xa + i, PEAVE, rust[1], tin)
            pr.r(xa + i, PEAVE - h, xa + i, PEAVE - h, rust[0], tin) if i % 3 else None
            pr.r(xa + i, PEAVE - max(0, h - 3), xa + i, PEAVE, rust[2], tin) if 1 < i < len(hs) * .6 else None
    for s0 in seams:                                                                             # the ribs stand over the rust
        xx = np.round(s0 + (s0 - 70) * .055 * pv)
        pr.on(tin & (xs == xx + 1), TIN[0])
    pr.on(edge(tin), OUT)
    fas = np.zeros((HH, HW), bool)
    fas[PEAVE:PEAVE + 5, 1:WX0 + 3] = True
    pr.on(fas, TRIM[2])
    pr.r(1, PEAVE + 1, WX0 + 2, PEAVE + 1, TRIM[3], fas)
    pr.r(1, PEAVE + 3, WX0 + 2, PEAVE + 3, TRIM[1], fas)
    pr.on(edge(fas), OUT)
    # ------------------------------------------------ the front layer: posts, rails, steps
    fr = Cv(HW, HH)
    porch_front(fr)
    # ------------------------------------------------ the wing
    w = wing()
    back = Cv(HW, HH)
    back.over(b)
    front = Cv(HW, HH)
    front.over(fr)
    front.over(pr)
    chair = {'o': OUT, 'a': DECK[4], 'b': DECK[3], 'c': DECK[1]}
    back.grid(43, 158, CHAIR, chair)
    L['back'], L['front'], L['wing'] = back, front, w
    whole = Cv(HW, HH)
    whole.over(back)
    whole.over(front)
    whole.over(w)
    L['whole'] = whole
    tidy(whole, list(L.values()), 6.5)
    return L


def blob(cv, clip, xs, v, cx, cy, rx, ry):
    """moss: a low cushion, lit on its upper left"""
    e = ((xs - cx) / rx) ** 2 + ((v - cy) / ry) ** 2 + .28 * np.sin(xs * 1.9 + cx) * np.cos(v * 1.3)
    cv.on(clip & (e < 1), MOSS[0])
    e2 = ((xs - cx + 1) / rx) ** 2 + ((v - cy + 1) / ry) ** 2 + .28 * np.sin(xs * 1.9 + cx) * np.cos(v * 1.3)
    cv.on(clip & (e < 1) & (e2 < .62), MOSS[1])
    cv.on(clip & (e < 1) & (((xs - cx + rx * .4) / (rx * .45)) ** 2 + ((v - cy + 1) / 1.2) ** 2 < 1), MOSS[2])


def chimney(b):
    c = Cv(HW, HH)
    x0, x1, y0, y1 = 21, 42, 14, 58
    m = np.zeros((HH, HW), bool)
    m[y0:y1 + 1, x0:x1 + 1] = True
    c.on(m, BRIK[0])
    y, i = y0 + 5, 0
    rows = [((21, 28, 36, 43), (3, 2, 1)), ((21, 24, 32, 39, 43), (3, 3, 2, 1)), ((21, 29, 35, 43), (3, 2, 1)),
            ((21, 25, 33, 40, 43), (4, 3, 2, 1)), ((21, 28, 36, 43), (3, 2, 1)), ((21, 24, 31, 39, 43), (3, 3, 2, 1)),
            ((21, 29, 37, 43), (3, 2, 1)), ((21, 25, 32, 40, 43), (3, 2, 2, 1))]
    for xe, ts in rows:
        for xa, xb, t in zip(xe, xe[1:], ts):
            c.r(xa, y, xb - 2, y + 3, BRIK[t], m)
            c.r(xa, y, xb - 2, y, BRIK[min(4, t + 1)], m) if t >= 3 else None
        y += 5
    drop(c, m & (np.mgrid[0:HH, 0:HW][0] < y0 + 8), [BRIK], 1)
    c.on(edge(m), OUT)
    # the crown: a stone slab, the flue's dark mouth, one corner broken away
    c.box(18, 6, 45, 17, STON[2])
    c.r(19, 7, 44, 7, STON[4])
    c.r(19, 8, 20, 12, STON[4])
    c.r(19, 13, 44, 16, STON[1])
    c.r(19, 13, 34, 13, STON[3])
    c.r(43, 8, 44, 12, STON[1])
    c.box(23, 8, 40, 12, DARK)
    c.r(24, 9, 39, 9, OUT)
    c.r(27, 14, 27, 16, STON[0])
    c.r(38, 13, 38, 16, STON[0])
    c.grid(41, 5, """
.....
,,,,,
ooo,,
.xxo,
..xo,
""".replace(',', '_'), {'o': OUT, 'x': STON[1], '_': OUT})
    c.a[5:8, 44:46] = 0
    c.a[6, 43:46] = 0
    # it leans away from the wing
    sh(c, dxs=lambda yy: -int(round((58 - yy) * .055)))
    # lead at its foot, and its shadow on the shakes
    ys, xs = np.mgrid[0:HH, 0:HW]
    drop(b, (xs > 40) & (xs < 50) & (ys > 30 + (xs - 40)) & (ys < 62 + (xs - 40) * .6), [ROOF], 1)
    b.over(c)
    b.r(20, 58, 43, 59, STON[1])
    b.r(20, 60, 43, 60, ROOF[0])


def window_dark(b, x, y):
    """the front room's other window: curtains drawn, dark by day and by night"""
    b.box(x - 7, y - 1, x - 1, y + 25, DOOR[2])                                             # one shutter; the other has gone
    b.r(x - 6, y, x - 6, y + 24, DOOR[3])
    for yy in range(y + 3, y + 24, 4):
        b.r(x - 5, yy, x - 3, yy, DOOR[1])
    b.box(x, y - 3, x + 31, y + 27, TRIM[2])
    b.r(x + 1, y - 2, x + 30, y - 2, TRIM[4])
    b.r(x + 1, y - 1, x + 1, y + 25, TRIM[3])
    b.r(x + 30, y - 1, x + 30, y + 26, TRIM[1])
    b.box(x + 4, y + 1, x + 27, y + 24, GLASS[0])
    cur = [M(OXB[1], PLU[1], .4), M(OXB[2], PLU[2], .4), M(OXB[3], PLU[3], .3)]
    b.r(x + 5, y + 2, x + 26, y + 23, cur[1])
    for xx, t in ((5, 2), (6, 2), (9, 0), (12, 2), (15, 0), (16, 0), (18, 2), (21, 0), (24, 2), (26, 0)):
        b.r(x + xx, y + 2, x + xx, y + 23, cur[t])
    b.r(x + 5, y + 2, x + 26, y + 3, cur[0])
    b.r(x + 15, y + 2, x + 16, y + 24, TRIM[2])
    b.r(x + 5, y + 12, x + 26, y + 13, TRIM[2])
    b.r(x + 5, y + 14, x + 26, y + 14, cur[0])
    b.box(x - 2, y + 25, x + 33, y + 29, TRIM[3])
    b.r(x - 1, y + 28, x + 32, y + 28, TRIM[1])


def door(b, x, y):
    """the front door: old teal paint, a brass knob, his note"""
    b.box(x - 5, y - 4, x + 32, WALLF, TRIM[2])
    b.r(x - 4, y - 3, x + 31, y - 2, TRIM[3])
    b.r(x - 4, y - 1, x - 4, WALLF - 1, TRIM[3])
    b.r(x + 31, y, x + 31, WALLF - 1, TRIM[1])
    b.box(x - 1, y, x + 28, WALLF, DOOR[2])
    for (xa, xb, t) in ((0, 6, 3), (8, 13, 2), (15, 20, 2), (22, 27, 1)):
        b.r(x + xa, y + 1, x + xb, WALLF - 1, DOOR[t])
        b.r(x + xb + 1, y + 1, x + xb + 1, WALLF - 1, DOOR[0]) if xb < 27 else None
        b.r(x + xa, y + 1, x + xa, WALLF - 1, DOOR[min(4, t + 1)])
    # a small window of four panes
    b.box(x + 5, y + 6, x + 22, y + 19, DOOR[1])
    b.r(x + 6, y + 7, x + 12, y + 12, GLASS[1])
    b.r(x + 15, y + 7, x + 21, y + 12, GLASS[1])
    b.r(x + 6, y + 14, x + 12, y + 18, GLASS[0])
    b.r(x + 15, y + 14, x + 21, y + 18, GLASS[0])
    b.r(x + 6, y + 7, x + 9, y + 8, GLASS[2])
    b.r(x + 15, y + 7, x + 17, y + 8, GLASS[2])
    # paint worn off along the foot
    for (xa, xb, h) in ((1, 5, 3), (8, 12, 5), (16, 19, 2), (22, 26, 4)):
        b.r(x + xa, WALLF - h, x + xb, WALLF - 1, BARE[1])
    b.grid(x + 11, y + 22, NOTE, {'o': OUT, 'q': WHT[3], 'p': WHT[2], 'm': GRY[1]})
    b.r(x + 23, y + 26, x + 25, y + 29, OUT)
    b.r(x + 23, y + 26, x + 24, y + 28, GLD[3])
    b.px(x + 23, y + 26, GLD[5])


def hook(b, x, y):
    """his coat hook, empty; the boards under it are paler where the coat hung"""
    b.r(x + 2, y + 5, x + 12, y + 22, WALL[4])
    b.r(x + 4, y + 23, x + 11, y + 24, WALL[4])
    for yy in range(118 + 5, WALLF, 6):
        if y + 5 <= yy <= y + 22:
            b.r(x + 2, yy, x + 12, yy, WALL[2])
    b.box(x, y, x + 15, y + 4, DECK[2])
    b.r(x + 1, y + 1, x + 14, y + 1, DECK[4])
    for q in (3, 10):
        b.r(x + q, y + 3, x + q + 1, y + 6, OUT)
        b.px(x + q + 2, y + 6, OUT)
        b.px(x + q, y + 3, IRN[4])


def post(c, x, top, foot, wd=6):
    """a turned porch post: square head and foot, a round shaft"""
    c.box(x, top, x + wd - 1, foot, TRIM[3])
    c.r(x + 1, top + 1, x + 1, foot - 1, TRIM[4])
    c.r(x + wd - 2, top + 1, x + wd - 2, foot - 1, TRIM[1])
    c.box(x - 1, top, x + wd, top + 5, TRIM[3])
    c.r(x, top + 1, x + 1, top + 4, TRIM[4])
    c.r(x + wd - 1, top + 1, x + wd - 1, top + 4, TRIM[1])
    c.r(x + 1, top + 11, x + wd - 2, top + 11, TRIM[1])
    c.box(x - 1, foot - 7, x + wd, foot, TRIM[3])
    c.r(x, foot - 6, x, foot - 1, TRIM[4])
    c.r(x + wd - 1, foot - 6, x + wd - 1, foot - 1, TRIM[1])


def rail(c, x0, x1, gone=(), new=()):
    """a porch rail: a flat top seen from above, square balusters, one gone and one new"""
    y = DECKF - 19
    n = 0
    for x in range(x0 + 4, x1 - 3, 7):
        if n not in gone:
            rp = [DECK[1], COP[4], COP[5]] if n in new else [TRIM[1], TRIM[2], TRIM[3]]
            c.box(x - 1, y + 4, x + 2, DECKF - 3, rp[1])
            c.r(x, y + 5, x, DECKF - 4, rp[2])
        n += 1
    c.box(x0, y, x1, y + 5, TRIM[3])
    c.r(x0 + 1, y + 1, x1 - 1, y + 2, TRIM[4])
    c.r(x0 + 1, y + 4, x1 - 1, y + 4, TRIM[1])
    c.box(x0, DECKF - 5, x1, DECKF - 1, TRIM[2])
    c.r(x0 + 1, DECKF - 4, x1 - 1, DECKF - 4, TRIM[3])


def porch_front(c):
    # the floor's front board, its lit lip, and the dark under it
    c.r(2, DECKF, WX0 + 1, FOOT, OUT)
    c.r(3, DECKF, WX0, DECKF, DECK[4])
    c.r(3, DECKF + 1, WX0, DECKF + 3, DECK[2])
    c.r(3, DECKF + 3, WX0, DECKF + 3, DECK[1])
    c.r(3, DECKF + 4, WX0, DECKF + 4, OUT)
    x = 4
    for i, w in enumerate((7, 6, 8, 7, 6, 7, 8, 6, 7, 8, 7, 6, 8, 7, 7, 8)):            # the skirting boards, two of them gone
        if i not in (4, 14):
            c.r(x, DECKF + 5, min(WX0, x + w - 2), FOOT - 1 - (i % 3 == 1), DECK[(1, 1, 2, 1, 1, 2, 1)[i % 7]])
            c.r(x, DECKF + 5, x, FOOT - 1 - (i % 3 == 1), DECK[2])
        x += w
    # the steps: a mid tread, one bright nosing row, a dark riser
    xa, xb = 73, 109
    y = DECKF
    c.r(xa - 3, y, xb + 3, y + 17, OUT)
    ty = y
    for k in range(3):
        if k:
            c.r(xa, ty, xb, ty + 3, DECK[2])
            c.r((xa + 8, xa + 11)[k - 1], ty, (xb - 9, xb - 7)[k - 1], ty + 3, DECK[3])
            ty += 4
        c.r(xa, ty, xb, ty, M(DECK[4], OCH[5], .5))
        c.r(xa, ty + 1, xb, ty + 1, OUT)
        c.r(xa, ty + 2, xb, ty + 2, DECK[0])
        ty += 3
    for (x0, t) in ((xa - 3, 3), (xb + 1, 1)):                                            # the stringers, the left one lit
        c.box(x0 - 1, y - 1, x0 + 3, y + 17, DECK[t])
        c.r(x0, y, x0, y + 16, DECK[min(4, t + 1)])
    rail(c, 6, 66, gone=(5,), new=(3,))
    rail(c, 116, 134)
    post(c, 1, PEAVE + 4, DECKF + 1)
    post(c, 63, PEAVE + 4, DECKF + 1)
    post(c, 113, PEAVE + 4, DECKF + 1)


def lean(y):
    """the front room leans, three pixels in its height; each step hides behind a sill, a hood, a rake"""
    return 0 if y >= LW[3] - 3 else 1 if y >= LW[1] - 7 else 2 if y >= 60 else 3


def wing():
    """the front room, built out toward the field, and the window he kept a lamp in"""
    ys, xs = grid_of(HW, HH)
    w = Cv(HW, HH)
    rk = 42 + np.abs(xs - WCX) * 1.236
    # the wall
    wall = (xs >= WX0) & (xs <= WX1) & (ys >= rk + 4) & (ys <= FOOT)
    boards(w, wall, 47, 196, 6, WALL,
           joints=((9, 160), (11, 204), (13, 150), (15, 214), (17, 146), (21, 152), (23, 198), (24, 168)),
           dark=((10, 138, 150), (12, 196, 214), (18, 206, 224), (22, 170, 196), (24, 140, 158)),
           light=((9, 172, 190), (13, 156, 176), (14, 140, 150), (23, 142, 150)))
    # paint gone to bare board: low down where the rain splashes, and one run under the eave
    for (i, xa, xb) in ((22, 200, 219), (23, 196, 224), (24, 190, 224), (21, 208, 217), (24, 160, 172), (12, 140, 147), (13, 137, 149)):
        y = 47 + i * 6
        w.r(xa, y, xb, y + 4, BARE[2], wall)
        w.r(xa, y, xb, y, BARE[3], wall)
        w.r(xa, y + 5, xb, y + 5, BARE[0], wall)
        w.r(xa + 3, y + 2, xa + 9, y + 2, BARE[1], wall)
    # corner boards
    for (x0, t) in ((WX0, 3), (WX1 - 4, 2)):
        w.r(x0, 100, x0 + 4, FOOT - 11, TRIM[t], wall)
        w.r(x0 + 1, 100, x0 + 1, FOOT - 11, TRIM[t + 1], wall)
        w.r(x0 + 4, 100, x0 + 4, FOOT - 11, TRIM[1], wall)
    # the eaves' shadow, three rows dark, then one step
    drop(w, wall & (ys < rk + 18), [WALL, BARE, TRIM], 1)
    drop(w, wall & (ys < rk + 13), [WALL, BARE, TRIM], 1)
    # the foundation: field stones
    st = wall & (ys >= FOOT - 11)
    w.on(st, STON[0])
    courses(w, st, [(195, 200, (136, 146, 159, 168, 182, 191, 205, 214, 227), (3, 2, 3, 3, 2, 3, 2, 1)),
                    (201, 206, (136, 141, 153, 166, 175, 188, 199, 209, 219, 227), (2, 3, 2, 3, 3, 2, 2, 1, 1))], STON)
    w.r(WX0, 194, WX1, 194, OUT, wall)
    w.on(edge(wall), OUT)
    loft(w)
    lampwin(w)
    # the roof: two slopes, the left in the sun
    slab = (xs >= WCX - 55) & (xs <= WCX + 55) & (ys >= rk - 34) & (ys <= rk + 1)
    v = ys - (rk - 34)
    lt = slab & (xs < WCX)
    shakes(w, lt, v, lambda x, c: 3 if (c in (0, 1) and 146 < x < 176) or (c == 2 and 138 < x < 160) else 2, ROOF, (8, 7, 9, 6, 8), (9, 9, 9, 9), seed=2)
    shakes(w, slab & (xs >= WCX), v, lambda x, c: 1, ROOF, (7, 9, 8, 6, 8), (9, 9, 9, 9), seed=5)
    for (cx, cv_, rx, ry) in ((133, 29, 5, 4), (229, 27, 6, 5), (222, 31, 6, 3)):
        blob(w, slab, xs, v, cx, cv_, rx, ry)
    w.on(edge(slab), OUT)
    # the ridge, running back
    rd = (np.abs(xs - WCX) <= 3) & (ys >= rk - 35) & (ys <= 46)
    w.on(rd, ROOF[2])
    w.on(rd & (xs < WCX), ROOF[3])
    w.on(rd & (xs == WCX + 3), OUT)
    w.on(rd & (xs == WCX - 3), ROOF[1])
    w.on(rd & (ys < rk - 34), OUT)
    for y in (18, 31):
        w.r(WCX - 2, y, WCX + 2, y, ROOF[0], rd)
    # the rake boards
    rb = (xs >= WCX - 56) & (xs <= WCX + 56) & (ys >= rk) & (ys <= rk + 7)
    w.on(rb & (xs < WCX), TRIM[3])
    w.on(rb & (xs < WCX) & (ys < rk + 3), TRIM[4])
    w.on(rb & (ys > rk + 5), TRIM[1])
    w.on(rb & (xs >= WCX), TRIM[2])
    w.on(rb & (xs >= WCX) & (ys > rk + 4), TRIM[1])
    w.on(edge(rb), OUT)
    # the king post in the gable's point, and its drop
    w.box(WCX - 3, 44, WCX + 3, 60, TRIM[3])
    w.r(WCX - 2, 45, WCX - 2, 59, TRIM[4])
    w.r(WCX + 2, 45, WCX + 2, 59, TRIM[1])
    w.box(WCX - 2, 60, WCX + 2, 64, TRIM[2])
    creeper(w)
    # the whole wing leans, three pixels in its height
    sh(w, dxs=lean)
    return w


def loft(w):
    """the loft window: dark, its curtain parted a hand's width"""
    x, y = 170, 80
    w.box(x, y, x + 22, y + 26, TRIM[2])
    w.r(x + 1, y + 1, x + 21, y + 2, TRIM[3])
    w.r(x + 1, y + 1, x + 1, y + 25, TRIM[3])
    w.box(x + 3, y + 4, x + 19, y + 23, GLASS[0])
    w.r(x + 4, y + 5, x + 8, y + 22, GLASS[1])
    cur = [M(WHT[1], PLU[2], .3), M(WHT[2], PLU[3], .25)]
    for (xa, xb) in ((4, 8), (14, 18)):
        w.r(x + xa, y + 5, x + xb, y + 22, cur[1])
        w.r(x + xb - 1, y + 5, x + xb, y + 22, cur[0])
    w.r(x + 8, y + 16, x + 9, y + 22, cur[0])
    w.r(x + 11, y + 4, x + 11, y + 23, TRIM[2])
    w.r(x + 4, y + 13, x + 18, y + 13, TRIM[2])
    w.box(x - 2, y + 24, x + 24, y + 27, TRIM[3])
    # a shutter hanging by its lower hinge
    s = Cv(HW, HH)
    s.box(x + 24, y + 2, x + 31, y + 25, DOOR[2])
    s.r(x + 25, y + 3, x + 25, y + 24, DOOR[3])
    for yy in range(y + 6, y + 23, 4):
        s.r(x + 27, yy, x + 29, yy, DOOR[0])
    sh(s, dxs=lambda yy: int(round((yy - y - 2) * .17)))                                     # it hangs by its upper hinge
    sh(s, dys=lambda xx: 3 if x + 22 < xx else 0)
    w.over(s)
    w.box(x - 9, y + 1, x - 2, y + 24, DOOR[2])
    w.r(x - 8, y + 2, x - 8, y + 23, DOOR[3])
    for yy in range(y + 5, y + 22, 4):
        w.r(x - 6, yy, x - 4, yy, DOOR[0])


LW = (155, 133, 207, 186)                                                                 # the lamp window's frame


def lampwin(w, lit=False):
    """the lamp window: the one thing on the house with fresh paint. A wide middle pane with the lamp on its sill, a narrow
    pane each side, white curtains tied back, a shelf under it"""
    x0, y0, x1, y1 = LW
    f = FRSH
    # a small hood over it, shaked like the roof
    w.box(x0 - 4, y0 - 7, x1 + 4, y0, ROOF[2])
    w.r(x0 - 3, y0 - 6, x1 + 3, y0 - 5, ROOF[4])
    for xx in range(x0 + 3, x1 + 3, 8):
        w.r(xx, y0 - 6, xx, y0 - 2, ROOF[1])
    w.r(x0 - 3, y0 - 1, x1 + 3, y0 - 1, ROOF[0])
    w.box(x0, y0, x1, y1, f[3])
    w.r(x0 + 1, y0 + 1, x0 + 1, y1 - 1, f[4])
    w.r(x1 - 1, y0 + 1, x1 - 1, y1 - 1, f[1])
    w.r(x0 + 1, y0 + 1, x1 - 1, y0 + 2, f[1])                                                # under the hood
    glass(w, lit)
    w.box(x0 - 4, y1 - 3, x1 + 4, y1 + 2, f[3])
    w.r(x0 - 3, y1 - 2, x1 + 3, y1 - 1, f[4])
    w.r(x0 - 3, y1 + 1, x1 + 3, y1 + 1, f[1])
    for xx in (x0 + 1, x1 - 5):                                                              # its brackets
        w.box(xx, y1 + 2, xx + 4, y1 + 8, f[2])
        w.r(xx + 3, y1 + 3, xx + 3, y1 + 7, f[0])


def glass(w, lit=False, only=False):
    """the panes, the curtains and the lamp; by night this alone is the glow layer"""
    x0, y0, x1, y1 = LW
    if lit:
        g = ['#d9702a', '#f08e34', '#fbb04c', '#ffd27c', '#fff0c4']                          # picked by hand: the lamp, warmer than any ramp has
        cur = ['#d9772f', '#f2983f', '#ffbe64']
    else:
        g = GLASS
        cur = [FRSH[0], FRSH[1], FRSH[2]]
    panes = ((x0 + 3, x0 + 10), (x0 + 15, x1 - 15), (x1 - 10, x1 - 3))
    top, bot = y0 + 4, y1 - 4
    cx, cy = (x0 + x1) / 2, bot - 19
    for i, (a, b) in enumerate(panes):
        w.box(a - 1, top - 1, b + 1, bot, OUT) if not only else None
        for y in range(top, bot):
            for x in range(a, b + 1):
                if lit:
                    d = np.hypot((x - cx) * .92, y - cy)
                    c = g[4] if d < 7 else g[3] if d < 12 else g[2] if d < 18 else g[1] if d < 27 else g[0]
                else:
                    c = g[1] if y > top + 18 + (x - a) * .2 else g[0]
                w.px(x, y, c)
    if not lit:                                                                                # the sky in the glass, one slant on each side
        for (xa, ya, n) in ((x0 + 16, top + 14, 12), (x0 + 20, top + 14, 13), (x1 - 10, top + 30, 7)):
            for k in range(n):
                w.r(xa + k, ya - k, xa + k + (1 if xa != x0 + 20 else 0), ya - k, g[2])
    # curtains tied back: in the side panes, and a swag at the middle pane's corners
    a, b = panes[0]
    for y in range(top, bot):
        k = (y - top) / (bot - top)
        n = int(round(7 - 5 * np.sin(np.pi * min(1, k * 1.45)) if k < .69 else 3 + (k - .69) * 13))
        n = max(2, min(8, n))
        for (s, sx) in ((1, panes[0][0]), (-1, panes[2][1])):
            for q in range(n):
                w.px(sx + s * q, y, cur[1] if q < n - 2 else cur[2] if s == 1 else cur[0])
            w.px(sx + s * (n // 2), y, cur[0])
    for q in (0, 1):
        w.r(panes[0][0], top + 20 + q, panes[0][0] + 2, top + 20 + q, cur[0])
        w.r(panes[2][1] - 2, top + 20 + q, panes[2][1], top + 20 + q, cur[0])
    for x in range(panes[1][0], panes[1][1] + 1):                                               # the valance
        n = 3 + (1, 2, 2, 1, 0)[(x - panes[1][0]) % 5]
        for q in range(n):
            w.px(x, top + q, cur[2] if q < n - 1 else cur[0])
    brass = {'o': OUT, 'a': GLD[3], 'b': GLD[2], 'c': GLD[1], 'd': GLD[4], 'e': GLD[5], 'q': GLD[3]}
    if lit:
        brass.update({'o': M(OXB[1], OUT, .3), 'a': GLD[3], 'b': GLD[2], 'g': '#ffe9a8', 'h': '#fff3c4', 'f': '#fffbe4', 'w': '#ffffff',
                      'd': GLD[4], 'e': GLD[4]})
    else:
        brass.update({'g': GLASS[3], 'h': GLS[3], 'f': GLASS[2], 'w': GRY[2]})
    w.grid(int(cx) - 6, bot - 25, LAMP, brass)


LEAVES = ["""
.d..e.
deeedd
.dddcc
.ddcc.
..cb..
""", """
.e..d.
eedddc
dddcc.
.dccb.
..b...
""", """
..e...
.eedd.
eddddc
.dccc.
..cb..
""", """
.dd.
edcc
.cb.
"""]


def leafmass(w, blobs, n=60, seed=1, ramp=LEAF, big=(0, 1, 2, 3)):
    """a leaf mass: a dark body, then leaves of four typed shapes, back ones first, each with the dark of its own underside,
    each toned by where it sits on its clump: lit at the upper left, dark in the pockets"""
    rng = np.random.default_rng(seed)
    ys, xs = np.mgrid[0:w.h, 0:w.w].astype(float)
    layer = Cv(w.w, w.h)
    for (cx, cy, rx, ry) in blobs:
        layer.on(((xs - cx) / (rx - 1)) ** 2 + ((ys - cy) / (ry - 1)) ** 2 < 1, ramp[0])
    pts = []
    for (cx, cy, rx, ry) in blobs:
        k = 0
        got = []
        while k < 400 and len(got) < n * rx * ry / 60:
            k += 1
            t, r = rng.uniform(0, 6.283), rng.uniform(0, 1) ** .5
            x, y = cx + np.cos(t) * r * rx, cy + np.sin(t) * r * ry
            if all((x - q[0]) ** 2 + ((y - q[1]) * 1.25) ** 2 > 14 for q in got):
                got.append((x, y))
        for (x, y) in sorted(got, key=lambda q: -q[1]):                                       # each clump's leaves lap like shakes
            l = -.55 * (x - cx) / rx - .8 * (y - cy) / ry
            pts.append((x, y, l))
    for (x, y, l) in pts:
        t = 3 if l > .42 else 2 if l > -.2 else 1
        g = LEAVES[int(rng.choice(big))].strip('\n').split('\n')
        X, Y_ = int(round(x)) - 3, int(round(y)) - 3
        pal = {'e': ramp[min(4, t + 1)], 'd': ramp[t], 'c': ramp[t] if t > 1 else ramp[1], 'b': ramp[max(1, t - 1)]}
        for j, row in enumerate(g):                                                             # the dark under and right of it
            for i, ch in enumerate(row):
                if ch != '.':
                    layer.px(X + i + 1, Y_ + j + 1, ramp[0])
                    layer.px(X + i, Y_ + j + 1, ramp[0])
        layer.grid(X, Y_, '\n'.join(g), pal)
    g = layer.m
    p = np.pad(g, 1)
    ring = (p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]) & ~g
    layer.on(ring, OUT)
    w.over(layer)


def creeper(w):
    """Virginia creeper up the shaded corner, turned for the autumn, thick at the foot and thin where it feels for the roof"""
    runs = ((226, 106, 224, 200), (224, 150, 214, 141), (214, 141, 214, 132), (224, 122, 214, 115), (222, 178, 212, 170), (212, 170, 213, 160))
    for (xa, ya, xb, yb) in runs:                                                              # the bare vine
        n = max(abs(xb - xa), abs(yb - ya))
        for k in range(n + 1):
            w.px(xa + int(round((xb - xa) * k / n)), ya + int(round((yb - ya) * k / n)), DECK[0])
    warm = [LEAF[0], M(LEAF[1], RST[2], .4), M(LEAF[2], OCH[2], .25), M(LEAF[3], OCH[4], .35), M(LEAF[4], OCH[5], .5)]
    leafmass(w, [(219, 115, 6, 4), (228, 121, 6, 6)], seed=4, ramp=warm, n=74)
    leafmass(w, [(218, 138, 3, 4), (222, 143, 5, 4), (229, 145, 6, 8), (225, 155, 5, 5)], seed=9, ramp=warm, n=74)
    leafmass(w, [(217, 165, 3, 4), (221, 171, 6, 5), (230, 170, 5, 7)], seed=12, n=74)
    leafmass(w, [(228, 185, 8, 8), (219, 194, 7, 5), (208, 200, 8, 5), (222, 200, 10, 6), (232, 199, 6, 6)], seed=16, n=74)
    for (x, y, k, r) in ((213, 152, 3, warm), (215, 126, 3, warm), (214, 177, 3, LEAF), (222, 131, 3, warm)):      # single leaves feeling along the boards
        g = LEAVES[k].strip('\n').split('\n')
        t = Cv(w.w, w.h)
        t.grid(x, y, '\n'.join(g), {'e': r[4], 'd': r[3], 'c': r[2], 'b': r[1]})
        q = np.pad(t.m, 1)
        w.on((q[:-2, 1:-1] | q[2:, 1:-1] | q[1:-1, :-2] | q[1:-1, 2:]) & ~t.m, OUT)
        w.over(t)


# ================================================================ the ground
# Four flat tones each, no outline. Picked by hand: the master ramps have no grass this colour (an October hayfield, gold over
# green), and the ground must sit between the house's straw and the soil's red-brown in value.
GRASS = ['#5f6433', '#7a7838', '#948640', '#ac9a4c']            # core of a clump, blade, the field, a dry blade
DIRT = ['#80594a', '#a07652', '#b88d60', '#c09567']              # under a lip, crumb, the yard, trodden pale
SOIL = ['#583a34', '#75503d', '#8a6146', '#a27a55']      # the furrow, its side, the ridge, its lit lip
WET = ['#33232b', '#453033', '#573d39', '#6f5247', '#9c8c84']             # the same soaked, and a glint
TP = 192                                                         # the engine's ground texture size

V4 = ("""
a..a
aa.a
.aa.
.a..
""", """
a...a
.a.aa
.a.a.
..a..
""", """
.a..
.a.a
..aa
..a.
""", """
a..
aa.a
.aa.
""", """
..a
a.a
.a.
""")
BL = [((0, 0), (0, 1), (1, 2)), ((1, 0), (0, 1), (0, 2)), ((0, 0), (1, 1)), ((1, 0), (0, 1)), ((0, 0), (0, 1), (1, 2), (1, 3)),
      ((2, 0), (1, 1), (1, 2), (0, 3))]                              # short strokes, all leaning


def wput(a, x, y, c):
    a[y % a.shape[0], x % a.shape[1]] = rgb(c)


def scatter(rng, n, w, h, dmin, wrap=True, tries=4000):
    pts = []
    for _ in range(tries):
        if len(pts) >= n:
            break
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        ok = True
        for (a, b) in pts:
            dx, dy = abs(x - a), abs(y - b)
            if wrap:
                dx, dy = min(dx, w - dx), min(dy, h - dy)
            if dx * dx + dy * dy < dmin * dmin:
                ok = False
                break
        if ok:
            pts.append((x, y))
    return pts


def grass():
    """the field: one flat tone, and a few small tufts a tone darker or drier, loosely in twos and threes. 192 px, seamless.
    Clumps, dry patches and leaves are decals, placed by world position, so nothing big repeats"""
    a = np.zeros((TP, TP, 3), np.uint8)
    a[:] = rgb(GRASS[2])
    rng = np.random.default_rng(11)
    k = 0
    for (x, y) in scatter(rng, 11, TP, TP, 40):
        for m in range(1 + (k % 3 == 0) + (k % 4 == 1)):
            g = V4[(k * 3 + m) % 5].strip('\n').split('\n')
            c = GRASS[3] if (k + m) % 3 == 2 else GRASS[1]
            X, Y_ = int(x) + (0, 9, -6)[m], int(y) + (0, 5, 8)[m]
            for j, row in enumerate(g):
                for i, ch in enumerate(row):
                    if ch == 'a':
                        wput(a, X + i, Y_ + j, c)
        k += 1
    for (x, y) in scatter(rng, 9, TP, TP, 44):                       # a lone pair of strokes here and there
        for (dx, dy) in BL[2]:
            wput(a, int(x) + dx, int(y) + dy, GRASS[1])
            wput(a, int(x) + dx + 3, int(y) + dy - 1, GRASS[1])
    return a


def vnoise(rng, n, w):
    """smooth value noise on a wrapping w x w square with n cells"""
    g = rng.random((n, n))
    t = np.arange(w) * n / w
    i = t.astype(int)
    f = t - i
    f = f * f * (3 - 2 * f)
    a = g[i % n][:, i % n] * (1 - f)[None] + g[i % n][:, (i + 1) % n] * f[None]
    b = g[(i + 1) % n][:, i % n] * (1 - f)[None] + g[(i + 1) % n][:, (i + 1) % n] * f[None]
    return a * (1 - f)[:, None] + b * f[:, None]


def wrap_clean(m, k):
    """drop islands under k pixels, on a wrapping tile"""
    for v in (True, False):
        t = np.tile(m == v, (3, 3))
        lab, n = ndi.label(t)
        sz = np.bincount(lab.ravel())
        h, w = m.shape
        small = (sz[lab] < k) & t
        m = np.where(small[h:2 * h, w:2 * w], ~m, m)
    return m


def dirt():
    """the yard: one flat tone, pale lobes where feet have packed it, a few crumbs in twos. 192 px, seamless"""
    rng = np.random.default_rng(5)
    n = vnoise(rng, 7, TP) * .6 + vnoise(rng, 13, TP) * .3 + vnoise(rng, 44, TP) * .2
    a = np.zeros((TP, TP, 3), np.uint8)
    a[:] = rgb(DIRT[2])
    a[wrap_clean(n > np.quantile(n, .74), 30)] = rgb(DIRT[3])
    for (x, y) in scatter(rng, 15, TP, TP, 34):
        s = [((0, 0), (1, 0), (2, 0), (3, 1)), ((0, 0), (1, 0), (1, 1)), ((0, 1), (1, 1), (2, 0), (3, 0))][int(x) % 3]
        for (dx, dy) in s:
            wput(a, int(x) + dx, int(y) + dy, DIRT[1])
        if int(y) % 2:
            wput(a, int(x) + 6, int(y) + 2, DIRT[1])
            wput(a, int(x) + 7, int(y) + 2, DIRT[1])
    return a


def clump(w, h, seed, tones=(0, 1), core=True):
    """a drift of longer grass, a decal: solid blades at its heart, loose ones at its rim. No outline, no shadow ring"""
    rng = np.random.default_rng(seed)
    c = Cv(w + 12, h + 12)
    ys, xs = np.mgrid[0:c.h, 0:c.w].astype(float)
    f = np.zeros((c.h, c.w))
    lobes = [(rng.uniform(.28, .72), rng.uniform(.34, .66), rng.uniform(.24, .4), rng.uniform(.28, .44)) for _ in range(4)]
    lobes[0] = (.5, .52, .46, .4)
    for (cx, cy, rx, ry) in lobes:
        f = np.maximum(f, 1 - np.sqrt(((xs - 6 - cx * w) / (rx * w)) ** 2 + ((ys - 6 - cy * h) / (ry * h)) ** 2))
    body = f > .34 + .1 * np.sin(xs * 1.7) * np.cos(ys * 1.1)
    c.on(body, GRASS[tones[1]])
    for (x, y) in scatter(rng, int(w * h / 9), c.w - 4, c.h - 4, 1.9, wrap=False, tries=w * h):      # the ragged rim
        x, y = int(x), int(y)
        if .02 < f[y, x] < .46 and rng.random() < .25 + f[y, x] * 1.9:
            for (dx, dy) in BL[int(rng.integers(0, 6))]:
                c.px(x + dx, y + dy, GRASS[tones[1]])
    for (x, y) in scatter(rng, int(w * h / 26), c.w - 4, c.h - 4, 3, wrap=False, tries=w * h):       # the field showing through
        x, y = int(x), int(y)
        if .3 < f[y, x] < .55:
            for (dx, dy) in BL[int(rng.integers(0, 4))]:
                c.px(x + dx, y + dy, GRASS[2])
    if core:
        ox = rng.uniform(-.1, .14) * w
        g = f - .06 * np.abs((xs - 6 - w / 2 - ox) / (w * .2))
        for (x, y) in scatter(rng, int(w * h / 8), c.w - 4, c.h - 4, 1.7, wrap=False, tries=w * h):
            x, y = int(x), int(y)
            if g[y, x] > .56 and rng.random() < (g[y, x] - .5) * 3.2:
                for (dx, dy) in BL[int(rng.integers(0, 6))]:
                    c.px(x + dx, y + dy, GRASS[tones[0]])
    return c


STRAW = """
...d.....
.d..d..d.
..d.dd.d.d
d.dcdc.dd.
.dcdcdcdc.
..cdccdc.d
...ccbcc..
....bcb...
"""
STRAW2 = """
..d...d
d..d.d.
.d.dcd.d
.dcdcdc.
..ccbc..
...bcb..
"""


def tussock(k):
    """a standing tuft of dry grass, its own dark at the root"""
    c = Cv(12, 10)
    c.grid(1, 1, (STRAW, STRAW2)[k], {'d': M(GRASS[3], '#d9c27a', .45), 'c': GRASS[3], 'b': GRASS[0]})
    return c


LF = ("""
..d..
.ddc.
dddcb
.dcb.
..b..
""", """
dd...
.ddc.
.dccb
..bb.
""", """
.dd..
dddcb
.dcb.
""", """
.dc
dcb
.b.
""", """
dc
.b
""")


def leaves(seed, n=9, w=40, h=20):
    """a few fallen leaves in ochre and brown, big ones at the heart of the drift; never red"""
    rng = np.random.default_rng(seed)
    c = Cv(w, h)
    for (x, y) in scatter(rng, n, w - 5, h - 4, 4.4, wrap=False):
        r = np.hypot((x - w / 2) / (w / 2), (y - h / 2) / (h / 2))
        if r > 1:
            continue
        g = LF[int(rng.integers(0, 3)) if r < .5 else 3 if r < .75 else 4]
        t = int(rng.integers(0, 3))
        p = [(OCH[4], OCH[3], OCH[2]), (M(AUT[4], OCH[4], .45), M(AUT[3], OCH[3], .5), OCH[2]), (M(AUT[3], OCH[3], .4), OCH[2], DIRT[0])][t]
        c.grid(int(x), int(y), g, {'d': p[0], 'c': p[1], 'b': p[2]})
    return c


def paint_edges(a, mask, rng, wrap=False, keep=None):
    """where grass meets dirt (mask = dirt): the grass is a thumb higher. Above the dirt it hangs over in dark blades with the
    dirt shaded under them; below the dirt its blades stand up over it, lighter; at the sides they lean out. No line"""
    H, W = mask.shape
    s = ndi.gaussian_filter(mask.astype(float), 2.2, mode='wrap' if wrap else 'nearest')
    gy, gx = np.gradient(s)
    d = ndi.distance_transform_edt(mask)
    up = np.zeros_like(mask)
    for k in (1, 2):                                                                  # grass within two rows above
        up |= mask & ~np.roll(mask, k, 0) if wrap else mask & np.pad(~mask, ((k, 0), (0, 0)), constant_values=False)[:H]
    a[up] = rgb(DIRT[0])
    lf = mask & np.pad(~mask, ((0, 0), (1, 0)), constant_values=False)[:, :W]
    a[lf] = rgb(DIRT[1])
    bnd = ~mask & (ndi.binary_dilation(mask))
    ys, xs = np.nonzero(bnd)
    for i in np.argsort(rng.random(len(ys))):
        y, x = ys[i], xs[i]
        if rng.random() > .52 or keep and not (keep[0] <= x < keep[1] and keep[0] <= y < keep[1]):
            continue
        nx, ny = gx[y, x], gy[y, x]
        n = np.hypot(nx, ny) + 1e-6
        nx, ny = nx / n, ny / n
        L_ = int(rng.integers(2, 5))
        if ny > .5:                                                                   # the grass is above: blades hang
            dx, dy = (nx * .6 + rng.choice([-.5, .5]), .9)
            col = GRASS[1] if rng.random() < .7 else GRASS[0]
            L_ -= 1
        elif ny < -.35:                                                               # the grass is below: blades stand
            dx, dy = (nx * .5 + rng.uniform(-.5, .5), -1)
            col = GRASS[2] if rng.random() < .7 else GRASS[3] if rng.random() < .5 else GRASS[1]
        else:
            dx, dy = (np.sign(nx) * .8, -.7 if rng.random() < .7 else .3)
            col = GRASS[1] if nx > 0 else GRASS[2]
        for q in range(L_ + 1):
            X, Y_ = int(round(x + dx * q)), int(round(y + dy * q))
            if wrap:
                a[Y_ % H, X % W] = rgb(col)
            elif 0 <= X < W and 0 <= Y_ < H:
                a[Y_, X] = rgb(col)
    return a


def edge_tile(tl, tr, bl, br, var=0):
    """grass over dirt, 32 x 32, for the four corners of a square (1 = dirt): the grass and its blades opaque, the dirt clear, so
    it lies on the dirt texture. The line between them crosses a tile's side at its middle, so any two tiles meet"""
    v, u = (np.mgrid[-4:36, -4:36] + .5) / 32
    U, V_ = np.clip(u, 0, 1), np.clip(v, 0, 1)
    f = tl * (1 - U) * (1 - V_) + tr * U * (1 - V_) + bl * (1 - U) * V_ + br * U * V_
    s = var * 2.3 + tl + 2 * tr + 4 * bl + 8 * br
    f = f + np.sin(np.pi * U) * np.sin(np.pi * V_) * (.13 * np.sin(5.1 * U + s) + .11 * np.cos(6.3 * V_ + 2 * s) + .05 * np.sin(17 * U + 13 * V_ + s))
    m = f >= .5
    a = np.zeros((40, 40, 3), np.uint8)
    a[:] = rgb(GRASS[2])
    a[m] = (1, 2, 3)
    if m.any() and not m.all():
        a = paint_edges(a, m, np.random.default_rng(int(s * 10) + 1), keep=(7, 33))
    c = Cv(32, 32)
    t = a[4:36, 4:36]
    c.a[..., :3] = t
    c.a[..., 3] = np.where((t == (1, 2, 3)).all(-1), 0, 255)
    c.a[c.a[..., 3] == 0] = 0
    return c


# ---------------------------------------------------------------- tilled soil
CLODS = ("""
.ddd.
dcccb
.bbb.
""", """
.dd.
dccb
.bb.
""", """
ddcb
.bb.
""")


def _wob(r, x):
    """how far ridge r bows at world column x: three sines, whole cycles in 96 px, so the furrows run on from square to square"""
    p = (r * 37) % 96
    t = 2 * np.pi * (x + p) / 96
    return (0, 1, -1, 0, 1, 0, -1, 1)[r] * .8 + (1.0 + .3 * (r % 3)) * np.sin(t) * .8 + .7 * np.sin(2 * t + r * 1.7) + .5 * np.sin(5 * t + r) + .35 * np.sin(11 * t + r * 3)


def soil(i, j, up=True, dn=True, lf=True, rt=True, wn=None):
    """one square: tilled, and watered when wn (which of its neighbours are wet) is given"""
    c = tilled(i, j, up, dn, lf, rt)
    if wn is not None:
        w = wetlayer(i, j, *wn)
        k = w.m & c.m
        c.a[k] = w.a[k]
    return c


def wetlayer(i, j, up=True, dn=True, lf=True, rt=True):
    """the water in a watered square, laid over the dry one (and clipped to it). up/dn/lf/rt: that neighbour is wet too. It
    stops short of a dry neighbour or the plot's edge, unevenly"""
    c = tilled(i, j, wet=True)
    wx, wy = (i % 3) * 32 + np.arange(32), (j % 2) * 32 + np.arange(32)
    z = lambda s, n, ph: 3 + np.round(1.5 * np.sin(2 * np.pi * s / n * 2 + ph) + 1.2 * np.sin(2 * np.pi * s / n * 5 + ph))
    for q in range(32):
        if not up:
            c.a[:int(z(wx[q], 96, 0)), q] = 0
        if not dn:
            c.a[32 - int(z(wx[q], 96, 2)):, q] = 0
        if not lf:
            c.a[q, :int(z(wy[q], 64, 1))] = 0
        if not rt:
            c.a[q, 32 - int(z(wy[q], 64, 3)):] = 0
    return c


def tilled(i, j, up=True, dn=True, lf=True, rt=True, wet=False):
    """one tilled square, 32 x 32, for world square (i, j). up/dn/lf/rt: the neighbour on that side is tilled too. wet: watered.
    Repeats every 3 squares across
    and 2 down. Dug in: the top edge is in the shade of the bank, the foot of the plot catches the light"""
    c = Cv(32, 32)
    P = WET if wet else SOIL
    wx = (i % 3) * 32 + np.arange(32)
    lines = [8 * k + np.round(_wob(((j % 2) * 4 + k) % 8, wx)) for k in range(-1, 6)]
    e_t = 1 + np.round(.8 * np.sin(2 * np.pi * wx / 96 * 2 + 1) + .8 * np.sin(2 * np.pi * wx / 96 * 5))
    e_b = 1 + np.round(.8 * np.sin(2 * np.pi * wx / 96 * 3 + 2) + .7 * np.sin(2 * np.pi * wx / 96 * 7))
    wy = (j % 2) * 32 + np.arange(32)
    e_l = 1 + np.round(.8 * np.sin(2 * np.pi * wy / 64 * 2 + .5) + .7 * np.sin(2 * np.pi * wy / 64 * 5))
    e_r = 1 + np.round(.8 * np.sin(2 * np.pi * wy / 64 * 3) + .7 * np.sin(2 * np.pi * wy / 64 * 4 + 2))
    for y in range(32):
        for x in range(32):
            if (not up and y < e_t[x]) or (not dn and y > 31 - e_b[x]) or (not lf and x < e_l[y]) or (not rt and x > 31 - e_r[y]):
                continue
            if any(o and (X2 + Y2 < 7) for (o, X2, Y2) in ((not up and not lf, x, y), (not up and not rt, 31 - x, y), (not dn and not lf, x, 31 - y), (not dn and not rt, 31 - x, 31 - y))):
                continue                                                                 # the plot's corners are round
            k = max(q for q in range(6) if lines[q][x] <= y) if lines[0][x] <= y else 0
            p, n = y - lines[k][x], lines[k + 1][x] - lines[k][x]
            r = ((j % 2) * 4 + k - 1) % 8
            X_ = wx[x] // 2                                                            # crumbs are two pixels wide
            a_ = np.sin(2 * np.pi * (X_ + r * 17) / 48 * 5) + np.sin(2 * np.pi * (X_ + r * 31) / 48 * 11 + r)
            b_ = np.sin(2 * np.pi * (X_ + r * 23) / 48 * 4 + 1) + np.sin(2 * np.pi * (X_ + r * 7) / 48 * 13 + r * 2)
            if np.sin(2 * np.pi * X_ / 48 + r * 2.4) < -.35:                               # a stretch that broke fine: only a shade
                a_, b_ = a_ - 1.1, b_ - .75
            t = 2
            if p == 0 and a_ > .45 or p == 1 and a_ > 1.2:
                t = 3                                                                   # the crest, crumb by crumb
            elif p >= n - 3:
                t = 1
                if p == n - 2 and b_ > .3 or p == n - 1 and b_ > 1.3:
                    t = 0                                                                # the furrow's bed, broken
                elif p == n - 3 and b_ < .2 or b_ < -1.35:
                    t = 2                                                                 # crumbs fallen in it
            if not up and y < e_t[x] + 3:
                t = 0 if y < e_t[x] + 2 else min(t, 1)
            if not lf and x < e_l[y] + 1:
                t = min(t, 1)
            if not dn and y > 31 - e_b[x] - 1:
                t = 2
            c.a[y, x] = rgb(P[t]) + (255,)
    h = (i % 3) * 5 + (j % 2) * 3                                                    # a clod or two, each lit on top
    for q in range(2):
        X, Y_ = 4 + (h * 7 + q * 13) % 21, 5 + ((h * 3 + q * 17) % 3) * 8 + 2
        c.grid(X, Y_, CLODS[(h + q) % 3], {'d': P[3], 'c': P[2], 'b': P[0]})
    if wet:
        for q in range(2):                                                             # the shine, short, never two level
            X, Y_ = 5 + (h * 5 + q * 11) % 20, [8 * z + 5 for z in range(4)][(h + q * 2) % 4]
            for z in range(3 - q):
                if c.a[min(31, Y_), X + z, 3]:
                    c.a[Y_, X + z] = rgb(P[4]) + (255,)
    return c


def soil_rim(i, j, up=True, dn=True, lf=True, rt=True):
    """what grows over a tilled square's open edges, 40 x 40, drawn 4 px up and left of the square after the soil: grass hanging
    over the top edge, standing at the foot, leaning in at the sides; crumbs thrown out on the field"""
    c = Cv(40, 40)
    rng = np.random.default_rng((i % 3) * 7 + (j % 2) * 31 + 5)
    pick = lambda q: [v + 4 for v in range(1, 31) if rng.random() < q]
    for (open_, side) in ((not up, 0), (not dn, 1), (not lf, 2), (not rt, 3)):
        for v in pick(.34):
            n = int(rng.integers(2, 5))
            col = GRASS[(1, 2, 1, 1)[side]] if rng.random() < .75 else GRASS[(0, 3, 2, 2)[side]]
            lean_ = int(rng.integers(-1, 2))
            if not open_:
                continue
            for q in range(n):
                if side == 0:
                    c.px(v + (lean_ if q > 1 else 0), 3 + q, col)
                elif side == 1:
                    c.px(v + (lean_ if q > 1 else 0), 36 - q, col)
                elif side == 2:
                    c.px(3 + q, v - (q + 1) // 2, col)
                else:
                    c.px(36 - q, v - (q + 1) // 2, col)
        for q, v in enumerate(pick(.05)):
            if open_:
                o = (i + q + side) % 3
                X, Y_ = ((v, 2 - o // 2), (v, 36 + o), (o, v), (36 + o, v))[side]
                c.r(X, Y_, X + (q + j) % 2, Y_, SOIL[2 if o == 1 else 1])
    return c


# ================================================================ the split-rail fence
FEN = [M(WDRK[1], PLU[1], .4), M(WMID[2], PLU[3], .25), M(WMID[3], WRM[2], .35), M(WMID[4], WRM[4], .3), M(TAN[5], WRM[5], .3)]
POST = """
..oooooo..
.oeeeeddo.
oeeeeddcco
oedddccbbo
oddccbbabo
oodcccbboo
odcccbbbao
odccbbbbao
odccbbbbao
odccbcbbao
odccbcbbao
odcbbcbbao
odcbbcbbao
odcbbccbao
odccbbcbao
odcccbcbao
odcccbbbao
odcccbbbao
odccbbbbao
odccbbabao
odcbbbabao
odcbbbabao
odcbcbabao
odccccbbao
odcccbbbao
occcbbbbao
occbbbbaao
ocbbbbbaao
oobbbbaaoo
.oooooooo.
"""


def rail_h(c, x0, x1, y0, y1, seed=0, wd=4):
    """a split rail: heavier at one end, never quite straight, one long check along it"""
    n = x1 - x0
    for x in range(x0, x1 + 1):
        k = (x - x0) / n
        mid = y0 + (y1 - y0) * k + .8 * np.sin(k * 5.2 + seed * 2.1)
        t = int(round(mid))
        h = wd - (1 if (k < .12 or k > .9) else 0) + (1 if .3 + .1 * (seed % 3) < k < .55 + .1 * (seed % 2) else 0)
        c.r(x, t - 1, x, t + h, OUT)
        c.r(x, t, x, t, FEN[4] if k < .8 else FEN[3])
        c.r(x, t + 1, x, t + h - 2, FEN[3] if (k + .13 * seed) % 1 < .62 else FEN[2])
        c.r(x, t + h - 1, x, t + h - 1, FEN[1])
    a = x0 + int(n * (.2 + .13 * (seed % 4)))
    for x in range(a, a + 9 + seed % 5):                                             # the check
        k = (x - x0) / n
        t = int(round(y0 + (y1 - y0) * k + .8 * np.sin(k * 5.2 + seed * 2.1)))
        c.px(x, t + 2, FEN[1])


def post_f(c, x, foot, cut=0):
    c.grid(x, foot - 29 + cut, '\n'.join(POST.strip('\n').split('\n')[:30 - cut]), {'o': OUT, 'a': FEN[0], 'b': FEN[1], 'c': FEN[2], 'd': FEN[3], 'e': FEN[4]})


FFOOT = 35


def fence():
    """pieces, each with its foot on row 35. h_*: one post and the two rails to the next post, two squares (64 px). end: the last post.
    v: the run going away, one post and rails to the next, two squares up. The rails sit one each side of the posts, as they
    are split and stacked, so a run going away still shows two"""
    P = {}
    for name, (r1, r2, seed) in {'h_a': ((12, 11), (23, 24), 0), 'h_b': ((11, 13), (24, 22), 1), 'h_c': ((13, 11), (23, 23), 2)}.items():
        c = Cv(78, 38)
        rail_h(c, 5, 74, *r2, seed=seed + 3)
        rail_h(c, 3, 76, *r1, seed=seed)
        post_f(c, 0, FFOOT)
        P[name] = c
    c = Cv(78, 38)                                                                        # the one that has come down
    rail_h(c, 5, 74, 12, 12, seed=1)
    rail_h(c, 5, 58, 23, 34, seed=5)
    post_f(c, 0, FFOOT)
    P['h_down'] = c
    c = Cv(12, 38)
    post_f(c, 0, FFOOT)
    P['end'] = c
    for name, s in (('v_a', 0), ('v_b', 1)):
        c = Cv(16, 102)                                                                     # two squares up from its post; foot row 99
        for y in range(36, 82):                                                               # from the far post's foot to this post's head
            b = int(round(.8 * np.sin(y * .09 + s * 2.4)))
            for (x0, t, ya, yb) in ((8, 0, 36, 90), (4, 1, 36, 80)):                             # the low rail on the far side, the high one on the lit side
                if ya <= y <= yb:
                    X = x0 + (b if t else -b)
                    c.r(X, y, X + 5, y, OUT)
                    c.r(X + 1, y, X + 1, y, FEN[4 if t else 2])
                    c.r(X + 2, y, X + 3, y, FEN[3 if t else 1])
                    c.r(X + 4, y, X + 4, y, FEN[2 if t else 1])
                    if t and 44 + 14 * s < y < 60 + 10 * s:
                        c.px(X + 3, y, FEN[1])
        post_f(c, 3, 99)
        P[name] = c
    return P


# ================================================================ the well
BUCKET = """
.....o.....
....o.o....
...o...o...
..o.....o..
.o.......o.
ooooooooooo
oaaaaaaaaao
oxdcccbbbxo
.odcccbbao.
.oihhhggfo.
.odcccbbao.
.oihhhggfo.
..odccbao..
..ooooooo..
"""


def well():
    """the well: field stone, a sagging hood in the house's own shakes, the pail on its rope over the water"""
    W, H = 74, 92
    ys, xs = grid_of(W, H)
    c = Cv(W, H)
    cx, rx, ry, cy = 34, 28, 10, 56
    foot = 87
    u = np.clip((xs - cx) / rx, -1, 1)
    curve = np.floor(ry * np.sqrt(np.clip(1.0 - u * u, 0, 1)) * .97)
    # inside: the far wall, then the dark
    e_out = ((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2 <= 1
    ang = np.degrees(np.arcsin(u))
    # the drum below the coping
    fr = cy + curve
    drum = (np.abs(xs - cx) <= rx - 1.5) & (ys >= cy) & (ys <= foot - ry + curve)
    c.on(drum, STON[0])
    v = ys - fr - 5
    rows = [(0, 7, (-90, -58, -33, -8, 14, 38, 60, 90), (2, 3, 4, 3, 2, 1, 1)),
            (7, 14, (-90, -66, -45, -19, 3, 25, 50, 68, 90), (2, 3, 3, 3, 2, 2, 1, 1)),
            (14, 23, (-90, -52, -28, -4, 19, 43, 64, 90), (1, 2, 3, 2, 2, 1, 1))]
    for (va, vb, ed, ts) in rows:
        for a, b, t in zip(ed, ed[1:], ts):
            xa, xb = cx + rx * np.sin(np.radians(a)), cx + rx * np.sin(np.radians(b))
            st = drum & (v >= va) & (v < vb - 1) & (xs >= np.round(xa)) & (xs < np.round(xb) - 1)
            c.on(st, STON[t])
            if t >= 2:
                c.on(st & (v < va + 1), STON[min(4, t + 1)])
            if t >= 1:
                c.on(st & (v >= vb - 2) & (xs > xa + 2), STON[t - 1])
    # moss on the shaded foot
    for (mx, mv, r1, r2) in ((55, 19, 8, 4), (48, 21, 7, 3), (12, 21, 6, 2)):
        blob(c, drum, xs, v, mx, mv, r1, r2)
    c.on(edge(drum), OUT)
    # the coping: a ring of flat stones, its top lit, its front face a hand high
    face = (np.abs(xs - cx) <= rx) & (ys >= cy) & (ys <= fr + 5)
    c.on(face, STON[1])
    top = e_out
    c.on(top, STON[3])
    c.on(top & (u < -.1) & (ys < fr), STON[4])
    c.on(top & (u > .55), STON[2])
    for a in (-62, -34, -6, 24, 52):                                                        # joints, across the top and down the face
        x1 = cx + rx * np.sin(np.radians(a))
        for y in range(H):
            x = int(round(cx + (x1 - cx) * (.72 + .28 * min(1, max(0, (y - cy - 4) / 6)))))
            if y > cy + 2 and 0 <= x < W and (top[y, x] or face[y, x]):
                c.px(x, y, STON[1] if top[y, x] else STON[0])
    lip = face & ~top & (ys <= fr + 1.2)
    c.on(lip, STON[2])
    c.on(face & (ys > fr + 4), STON[0])
    c.on(edge(top | face), OUT)
    hole = ((xs - cx) / (rx - 7.5)) ** 2 + ((ys - cy) / (ry - 3.4)) ** 2 <= 1
    c.on(hole, OUT)
    inner = ((xs - cx) / (rx - 8.5)) ** 2 + ((ys - cy) / (ry - 4.4)) ** 2 <= 1
    c.on(inner, M(STON[0], PLU[1], .4))
    c.on(inner & (((xs - cx) / (rx - 8.5)) ** 2 + ((ys - cy - 4) / (ry - 4.4)) ** 2 <= 1), DARK)
    for (xa, xb, y) in ((22, 27, 57), (43, 45, 58)):
        c.r(xa, y, xb, y, STON[0], inner)
    # the posts
    for (x, t) in ((9, 2), (54, 1)):
        c.box(x, 20, x + 5, 60, DECK[t])
        c.r(x + 1, 21, x + 1, 59, DECK[t + 1])
        c.r(x + 4, 21, x + 4, 59, DECK[t - 1])
        c.r(x + 2, 40, x + 2, 50, DECK[t - 1])
    # the windlass, its rope and crank
    c.box(13, 32, 55, 37, DECK[2])
    c.r(14, 33, 54, 33, DECK[3])
    c.r(14, 36, 54, 36, DECK[1])
    rp = [M(TAN[2], WMID[2], .5), TAN[3], TAN[5]]
    for i, x in enumerate((28, 31, 34, 37)):
        c.box(x, 31 - (i == 1), x + 3, 38 + (i == 2), rp[1])
        c.r(x + 1, 32 - (i == 1), x + 1, 34, rp[2])
        c.r(x + 2, 35, x + 2, 37, rp[0])
    c.grid(59, 31, """
oooooo..
oijjjko.
ooooojo.
....oio.
....oio.
....oio.
....oiooo.
....oijdco
....ooooo.
""", {'o': OUT, 'i': IRN[2], 'j': IRN[3], 'k': IRN[4], 'd': DECK[4], 'c': DECK[2]})
    c.r(34, 39, 34, 41, rp[1])
    c.grid(29, 41, BUCKET, {'o': OUT, 'x': OUT, 'a': DARK, 'd': '#c4573f', 'c': '#a54238', 'b': '#7d2f38', 'i': IRN[2], 'h': IRN[1],
                            'g': IRN[1], 'f': PLU[1]})
    # the hood: one slope toward us, swaybacked like the house
    sag = 2.2 * np.sin(np.pi * np.clip((xs - 3) / 62, 0, 1))
    v = (ys - 2 - sag)
    lx, rx2 = 6 - v * .12, 62 + v * .12
    hd = (v >= 0) & (v <= 24) & (xs >= lx) & (xs <= rx2)
    shakes(c, hd & (v >= 4), v - 4, lambda x, q: 3 if x < (40, 32, 20)[min(q, 2)] and x > (16, 8, 3)[min(q, 2)] else 1 if x > 54 - q else 2, ROOF,
           (8, 10, 7, 9, 8, 11), (7, 7, 7), seed=3)
    c.on(hd & (v < 4), ROOF[3])
    c.on(hd & (v < 1.9), ROOF[4])
    c.on(hd & (v >= 3) & (v < 4), ROOF[0])
    blob(c, hd, xs, v, 54, 21, 7, 3)
    c.on(edge(hd), OUT)
    sd = (ys >= 26) & (ys <= 30) & (((xs >= 9) & (xs <= 14)) | ((xs >= 54) & (xs <= 59)))
    drop(c, sd, [DECK], 1)
    return c
