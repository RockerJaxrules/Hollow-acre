"""street2_f.py: Main Street's pixels, the second pair: Hollis Pruitt's garage where Route 9 comes in, and Ezra Bell's feed shop at the far end.

1 art px = 1 game px, 32 px a pace. One warm outline on what stands, none on the ground; light from the upper left. Every shape is typed
here. FORM FIRST: the garage has a barrel of old tin over its bay, turning from the light as it goes round, and a low shingled office beside it; the feed
shop is a barn with a broken-backed roof, four planes, no two in the same light.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from scipy import ndimage as ndi
import yard_f as Y
import yard3_f as W
import churchyard_f as F
import town_f as T
import street_f as S

Cv, M, OUT, poly, edge = Y.Cv, Y.M, Y.OUT, Y.poly, Y.edge
nz, grid, sod, rect, word, width = T.nz, T.grid, T.sod, T.rect, T.word, T.width
STN, IRN, MOS, BRS, OAK, CLB, CRM, GLS, LIT, RED, BRK, SHK, DCK = T.STN, T.IRN, T.MOS, T.BRS, T.OAK, T.CLB, T.CRM, T.GLS, T.LIT, T.RED, T.BRK, T.SHK, T.DCK
DIM, boards, under, shrub = S.DIM, S.boards, S.under, S.shrub
WSH = ['#5a4a48', '#87756b', '#ab9a86', '#cbbb9d', '#e2d5b5', '#f1e8cd']               # whitewash over brick, a good few winters of it
OXB = ['#32191f', '#54242a', '#783432', '#974a3e', '#b4654f', '#cf8a6c']               # its red, on the doors and round the foot
TIN = ['#34323e', '#4c4a57', '#6b6974', '#8d8b92', '#b0adac', '#d2cdc2']
RST = ['#4a2a28', '#75402e', '#9c5a36', '#be7d4a']
SAG = ['#2b3530', '#43524a', '#5e7060', '#7b8c74', '#9aa98a', '#bbc6a4']               # Bell's boards: sage, chalky
BRN = ['#2a1e1f', '#47322c', '#68493a', '#886349', '#a6805c', '#c4a077']               # and its roof, cedar
YEL = ['#3a2410', '#6e4a18', '#a8741e', '#cc9632', '#e8bf62', '#f6dc96']               # Hollis's truck
HAY = ['#5e4422', '#8c6a2e', '#b8923f', '#d8b75a', '#efd888']
DRK = ['#17131a', '#241c20', '#3a2c2a', '#54402f', '#7a5c3a']                          # inside, by day
T.LET.update({'B': "bbb.\nb..b\nb..b\nbbb.\nb..b\nb..b\nbbb.", 'D': "bbb.\nb..b\nb..b\nb..b\nb..b\nb..b\nbbb.", 'K': "b..b\nb..b\nb.b.\nbb..\nb.b.\nb..b\nb..b",
              '&': ".bb..\nb..b.\nb.b..\n.b...\nb.b.b\nb..b.\n.bb.b"})


def ell(w, h, cx, cy, rx, ry):
    """an ellipse with no single px left standing on its poles"""
    m = T.ell(w, h, cx, cy, rx, ry)
    if rx > 3 and ry > 2.4:
        for (n, ax) in ((m.sum(1), 0), (m.sum(0), 1)):
            for q in np.nonzero((n > 0) & (n < 3))[0]:
                if ax:
                    m[:, q] = False
                else:
                    m[q] = False
    return m


def shade(c, k, deep=.70):
    """a cast shade: what is there, darker and cooler; the outline stays"""
    a = c.a[..., :3].astype(float)
    k = k & c.m & ~(c.a[..., :3] == np.array(Y.rgb(OUT))).all(-1)
    c.a[k, :3] = np.clip(a[k] * np.array([deep, deep * .95, deep]) + np.array([4, 2, 6]), 0, 255).astype(np.uint8)


def mossy(c, k, y0, courses, R, seed, amt=.5):
    """moss on a shake roof, a shake at a time, thickest toward the gutter"""
    ys, xs = grid(c.w, c.h)
    g = nz(c.w, c.h, 16, seed)
    rng = np.random.default_rng(seed)
    y = y0
    for ci, ch in enumerate(courses):
        x = -(ci * 5) % 9
        while x < c.w:
            w_ = int(rng.integers(6, 11))
            if g[min(c.h - 1, y + 3), min(c.w - 1, x + 4)] > .55 - amt * ci / len(courses) and rng.random() < .75:
                b = k & (ys >= y) & (ys < y + ch) & (xs >= x) & (xs < x + w_)
                for q in range(6):
                    c.on(b & (c.a[..., :3] == np.array(Y.rgb(R[q]))).all(-1), M(R[q], MOS[min(3, q)], .5))
            x += w_
        y += ch


def laid(c, ax, ay, half, fn, deep, R, seed, tone, step=7, moss=0.0):
    """a shingle roof seen from its gable end, whatever its line: fn(d) is how far it has come down at d from the ridge, tone(D, v) its light there. A shingle
    at a time from the eave up, no butt or joint in line with the next, bleached here, mossed there, one gone. See street_f.gable_roof"""
    ys, xs = grid(c.w, c.h)
    D = xs - ax
    d = np.abs(D)
    u = np.floor(ay + fn(d) - ys)
    m = (d <= half) & (u >= 0) & (u <= deep)
    rng = np.random.default_rng(seed)
    n = nz(c.w, c.h, 24, seed) + .5 * nz(c.w, c.h, 9, seed + 1)
    g = nz(c.w, c.h, 13, seed + 2)
    for s_ in (-1, 1):
        k = m & ((D < 0) if s_ < 0 else (D >= 0))
        c.on(k, R[1 if s_ < 0 else 0])
        E = [0]
        while E[-1] < half:
            E.append(E[-1] + step + (-1, 0, 1, 0)[len(E) % 4])
        for q in range(len(E) - 2, -1, -1):
            d0, d1 = E[q], E[q + 1]
            u0 = -int(rng.integers(0, 8))
            while u0 <= deep:
                L = int(rng.choice([5, 6, 7, 8, 10]))
                o = int(rng.choice([-1, 0, 0, 1, 2]))
                b = k & (u >= u0) & (u < u0 + L) & (d >= d0) & (d < d1 + o)
                if b.any():
                    v = float(n[b].mean())
                    t = int(np.clip(round(tone(s_ * (d0 + d1) / 2, v) + (rng.random() < .08) - (rng.random() < .10)), 0, 5))
                    if moss and float(g[b].mean()) > .30 - .22 * moss * (d0 / half) and rng.random() < .8:
                        K = [M(R[q_], MOS[min(3, q_)], .62) for q_ in range(6)]
                    else:
                        K = R
                    c.on(b, K[t] if rng.random() > .02 or q in (0, len(E) - 2) else R[0])
                    if s_ < 0 and v > .28:
                        c.on(b & (d < d0 + 3), M(K[t], K[min(5, t + 1)], .55))
                    c.on(b & (u == u0), K[max(0, t - 1)])
                    c.on(b & (np.floor(d) == d1 + o - 1) & (u > u0), K[max(0, t - 2)])
                u0 += L
    return m


def barge(c, ax, ay, half, fn, wd, R, sh):
    """the boards along the front edge of a roof of any line, and the edge of the roof itself over them"""
    ys, xs = grid(c.w, c.h)
    r0 = np.floor(ay + fn(np.abs(xs - ax)))
    for s_ in (-1, 1):
        k = (np.abs(xs - ax) <= half) & ((xs < ax) if s_ < 0 else (xs >= ax))
        c.on(k & (ys >= r0) & (ys < r0 + 2), sh[5 if s_ < 0 else 2])
        c.on(k & (ys == r0 + 2), OUT)
        c.on(k & (ys > r0 + 2) & (ys <= r0 + 2 + wd), R[3 if s_ < 0 else 1])
        c.on(k & (ys == r0 + 3), R[4 if s_ < 0 else 2])
        c.on(k & (ys == r0 + 3 + wd), OUT)


def battens(c, k, R, seed, step=8, base=3):
    """boards on end with a strip over each joint: the strip lit on its left, its shade on its right; the paint thinner toward the foot"""
    ys, xs = np.nonzero(k)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    rng = np.random.default_rng(seed)
    for x in range(x0, x1 + 1, step):
        t = float(rng.uniform(-1, 1))
        c.r(x, y0, x + step - 1, y1, M(R[base], R[base + (1 if t > 0 else -1)], .28 * abs(t)), k)
        for _ in range(3):
            a, L = int(rng.uniform(y0, y1)), int(rng.integers(6, 20))
            c.r(x + 3 + int(rng.integers(0, step - 4)), a, x + 3 + int(rng.integers(0, step - 4)), a + L, M(R[base], R[base - 1], .45), k)
        c.r(x, y0, x, y1, R[base + 1], k)
        c.r(x + 1, y0, x + 1, y1, R[base], k)
        c.r(x + 2, y0, x + 2, y1, R[base - 1], k)


def wash(c, k, seed, dark=0):
    """whitewashed brick: the courses just showing, and the brick itself where it has come off"""
    ys, xs = np.nonzero(k)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    rng = np.random.default_rng(seed)
    n = nz(c.w, c.h, 15, seed) + .6 * nz(c.w, c.h, 6, seed + 1)
    f = nz(c.w, c.h, 34, seed + 2)
    W_ = [WSH[max(0, q - dark)] for q in range(6)]
    B_ = [BRK[max(0, q - dark)] for q in range(6)]
    c.on(k, W_[4])
    for i, y in enumerate(range(y0, y1 + 1, 4)):
        for x in range(x0 - 8 + (i % 2) * 4, x1 + 1, 8):
            X, V = min(c.w - 1, max(0, x + 3)), min(c.h - 1, y + 1)
            if n[V, X] > .56:
                t, j = B_[3 if rng.random() < .6 else 4], B_[1]
            else:
                t = W_[4] if f[V, X] > -.12 else M(W_[4], W_[3], .55)
                t = M(t, W_[5], .5) if rng.random() < .08 else M(t, W_[3], .5) if rng.random() < .16 else t
                j = M(W_[4], W_[3], .75)
            c.r(x, y, x + 7, y + 3, j, k)
            c.r(x, y, x + 6, y + 2, t, k)


def tin_sheets(c, m, u, D, half, seed, tone, wd=20, ln=12):
    """old roofing tin over a curve, laid in rows from the front back, no lap in line with the next row's; its ribs run over with the roof, and rust starts at a
    lap and runs down from it, the way the rain goes"""
    rng = np.random.default_rng(seed)
    n = nz(c.w, c.h, 26, seed) + .6 * nz(c.w, c.h, 9, seed + 1)
    d = np.abs(D)
    for row in range(-1, 6):
        u0 = row * ln + 5
        X = int(-half) - int(rng.integers(0, wd))
        while X < half:
            w_ = wd + int(rng.integers(-5, 6))
            k = m & (D >= X) & (D < X + w_) & (u >= u0) & (u < u0 + ln)
            if k.any():
                a = rng.random()
                bias = .8 if a < .12 else -.6 if a > .86 else 0
                t = np.clip(np.round(tone(D) + bias + n * .7 - .4 * ((u % 4) == 0)), 0, 5).astype(int)
                for z in range(6):
                    c.on(k & (t == z), TIN[z])
                old = rng.random()
                L = np.zeros(ln + 1)                                                                   # how far each streak has run
                if old < .62:
                    for q in range(ln + 1):
                        L[q] = rng.uniform(0, 1) ** 1.6 * w_ * (1.3 if old < .22 else .55)
                    L = np.convolve(np.pad(L, 1, mode='edge'), [.25, .5, .25], 'valid')
                run = (d - (X if X >= 0 else -(X + w_))) if X >= 0 or X + w_ <= 0 else d
                rs = k & (run < L[np.clip(u - u0, 0, ln).astype(int)])
                deep = rs & (run < L[np.clip(u - u0, 0, ln).astype(int)] * .45)
                for z in range(6):
                    c.on(rs & (t == z), M(RST[min(3, max(0, z - 1))], TIN[z], .35))
                    c.on(deep & (t == z), RST[min(3, max(0, z - 1 - ((z > 1) & False)))])
                tl = np.clip(t - 2, 0, 5)
                e = k & (u == u0)
                lap = k & (np.floor(D) == X)
                for z in range(6):
                    c.on((e | lap) & (tl == z), TIN[z])
            X += w_


# ================================================================ the garage
GW, GH, GDX, GFT = 304, 216, 154, 202                                                          # the office door's middle is x 154: she goes in there
AX, AR = 76, 58                                                                                # the barrel's middle, and half its width


def arch(d):
    """how far the barrel's edge has come down at d from its top"""
    t = np.clip(np.abs(d) / AR, 0, 1.05) * 1.22
    return 34 * (1 - np.cos(t)) / (1 - np.cos(1.22))


def garage(lit_=False):
    """Pruitt's by day with the bay open, by night (lit_) shut, a light on inside and somebody standing behind the doors"""
    c = _garage(lit_)
    ref = Cv(GW * 2, GH)
    ref.a[:, :GW], ref.a[:, GW:] = _garage(False).a, _garage(True).a
    Y.tidy(ref, [c], 8.0)
    under(c, GFT, 18, 32)
    under(c, GFT, 118, 140)
    under(c, GFT, 168, 288)
    shrub(c, 16, GFT, 9, 20, 21)
    shrub(c, 28, GFT + 1, 6, 9, 22)
    shrub(c, 283, GFT + 1, 11, 26, 23)
    shrub(c, 268, GFT + 1, 8, 10, 24)
    sod(c, GFT, 31, 122, 138, tall=.6)
    sod(c, GFT, 32, 172, 286, tall=.6)
    return c


def burns_garage():
    return rect(GW, GH, 34, 135, 118, 152) | rect(GW, GH, 34, GFT - 2, 118, GFT) | rect(GW, GH, 70, 86, 84, 93)


def _garage(lit_):
    w, h = GW, GH
    c = Cv(w, h)
    ys, xs = grid(w, h)
    # ---------------------------------------------------------------- the office: low, set back, its roof laid in old shingles
    wl = rect(w, h, 128, 124, 287, GFT)
    wash(c, wl, 72)
    k = rect(w, h, 124, 82, 292, 124)
    v = np.where(k, ys - 82, 0)
    n = nz(w, h, 30, 5)

    def tone(x, ci):
        return np.clip(3 + 1.0 * (n[min(h - 1, 86 + ci * 7), min(w - 1, max(0, x))] > .10) - 1.0 * (n[min(h - 1, 86 + ci * 7), min(w - 1, max(0, x))] < -.24) - (x > 262 - ci * 4) + .2, 0, 4)
    Y.shakes(c, k, v, tone, SHK[:5], (8, 10, 7, 9, 11, 8), (6, 7, 7, 7, 8, 8), 5)
    mossy(c, k, 82, (6, 7, 7, 7, 8, 8), SHK, 9)
    Y.drop(c, k & (xs < 156 + (ys - 82) * .5), [SHK[:5]], 1)                                                   # the barrel stands in its light
    c.r(124, 82, 292, 83, SHK[5])
    c.r(124, 84, 292, 84, SHK[1])
    c.box(124, 124, 293, 129, TIN[3])                                                                   # its gutter, sagging where the bracket went
    c.r(125, 125, 292, 125, TIN[5])
    c.r(125, 128, 292, 128, TIN[1])
    c.on(edge(k | rect(w, h, 124, 82, 292, 129)) & (ys < 124), OUT)
    p = Cv(w, h)                                                                                        # the stove
    p.r(250, 60, 257, 100, IRN[2])
    p.r(250, 60, 251, 100, IRN[3])
    p.r(252, 60, 252, 100, IRN[4])
    p.r(256, 60, 257, 100, IRN[1])
    p.r(249, 72, 258, 73, IRN[1])
    p.on(poly(w, h, [(246, 58), (253, 51), (262, 58)]), IRN[2])
    p.on(poly(w, h, [(246, 58), (253, 51), (253, 58)]), IRN[4])
    W.ring_out(p)
    p.a[97:] = 0
    c.over(p)
    c.r(247, 96, 260, 97, SHK[0])
    # ---- its wall
    sh = wl & (ys > 129)
    fr = sh & (ys > GFT - 26)
    c.on(fr, OXB[2])                                                                                   # the painted foot
    b = nz(w, h, 7, 41) + .5 * nz(w, h, 3, 42)
    c.on(fr & (ys < GFT - 24), OXB[3])
    c.on(fr & (ys % 4 == 1), M(OXB[2], OXB[1], .55))
    c.on(fr & (b > .5), BRK[3])
    c.on(fr & (ys > GFT - 5) & (b > -.3), M(OXB[1], '#4a4030', .5))
    shade(c, sh & (ys < 135), .78)
    shade(c, wl & (ys > 129) & (xs < 140 - (ys - 130) * .12), .74)                                             # the bay stands out from it
    # the window, its goods, the seat out of somebody's Ford under it
    x0, x1 = 186, 234
    c.box(x0 - 5, 146, x1 + 5, 178, OXB[3])
    c.r(x0 - 4, 147, x1 + 4, 147, OXB[5])
    c.r(x0 - 4, 147, x0 - 4, 177, OXB[4])
    c.r(x1 + 3, 148, x1 + 4, 177, OXB[1])
    c.r(x0 - 1, 150, x1 + 1, 175, OUT)
    gl = rect(w, h, x0, 151, x1, 174)
    c.on(gl, GLS[0])
    c.on(gl & (ys > 158), DRK[1])
    if not lit_:
        for (x, q) in ((189, 0), (196, 1), (203, 0)):                                                         # fan belts on their nails
            e = ell(w, h, x + 2, 158 + q, 3, 6) & ~ell(w, h, x + 2, 158 + q, 2, 5)
            c.on(e & gl, IRN[2 + q])
        for (x, y, i) in ((212, 168, 0), (218, 168, 1), (224, 168, 0), (230, 168, 2), (215, 161, 1), (221, 161, 0), (227, 161, 1), (218, 154, 0), (224, 154, 2)):   # oil, stacked
            K = ((OXB[2], OXB[4], CRM[3]), ('#7a5a20', '#c08a34', '#ecc872'), ('#2f4a4c', '#507a76', '#8fb2a4'))[i]
            c.r(x, y, x + 4, y + 6, K[0], gl)
            c.r(x, y, x + 2, y + 6, K[1], gl)
            c.r(x, y + 3, x + 4, y + 4, CRM[3], gl)
            c.r(x, y, x + 4, y, K[2], gl)
        c.r(188, 169, 208, 174, OAK[2], gl)
        c.r(188, 169, 208, 169, OAK[4], gl)
        c.box(190, 162, 201, 169, IRN[2])                                                                 # the till
        c.r(191, 163, 200, 163, IRN[4])
        c.r(192, 165, 199, 166, CRM[2])
        c.on(gl & (np.abs(xs + ys - 372) < 2.4), GLS[2])
        c.on(gl & (np.abs(xs + ys - 379) < 1.0), GLS[3])
    else:
        c.on(gl & (ys > 164) & (xs > 210), DRK[0])
        c.on(gl & (np.abs(xs + ys - 372) < 1.4), GLS[1])
    c.r(210, 151, 210, 174, OXB[3])
    c.r(211, 151, 211, 174, OXB[1])
    c.box(x0 - 7, 178, x1 + 7, 182, OXB[3])
    c.r(x0 - 6, 179, x1 + 6, 179, OXB[5])
    # ---- the door: the middle of it all
    c.box(138, 142, 170, GFT, OXB[1])
    c.r(139, 143, 169, 143, OXB[4])
    c.r(139, 143, 140, GFT, OXB[4])
    c.r(168, 144, 169, GFT, OXB[1])
    c.box(142, 146, 166, GFT, WSH[3])
    c.r(143, 147, 165, 147, WSH[5])
    c.r(143, 147, 143, GFT - 1, WSH[5])
    c.r(164, 148, 165, GFT - 1, WSH[2])
    c.box(146, 150, 162, 174, GLS[0])
    g_ = rect(w, h, 147, 151, 161, 173)
    if not lit_:
        c.on(g_, GLS[1])
        c.on(g_ & (xs + ys < 312), GLS[2])
        c.on(g_ & (np.abs(xs + ys - 315) < 1), GLS[3])
    for x in (154,):
        c.r(x, 151, x, 173, WSH[3])
    c.box(148, 160, 160, 167, CRM[3] if not lit_ else CRM[2])
    c.r(150, 163, 158, 163, RED[2])
    for (y0, y1) in ((179, 186), (189, 197)):
        c.r(147, y0, 161, y1, WSH[2])
        c.r(148, y0 + 1, 161, y1, WSH[4])
        c.r(148, y0 + 1, 160, y1 - 1, WSH[3])
    c.r(163, 178, 164, 181, BRS[2])
    c.px(163, 178, BRS[3])
    c.r(143, GFT - 3, 165, GFT - 1, BRS[1])
    c.r(143, GFT - 3, 165, GFT - 3, BRS[2])
    # ---- what hangs on the end of it: enamel
    e = ell(w, h, 263, 152, 11, 11)
    c.on(e, OUT)
    c.on(ell(w, h, 263, 152, 10, 10), CRM[4])
    c.on(ell(w, h, 263, 152, 8.4, 8.4), RED[2])
    c.on(ell(w, h, 263, 152, 8.4, 8.4) & (xs + ys < 408), RED[3])
    c.r(252, 148, 274, 156, OUT)
    c.r(253, 149, 273, 155, CRM[4])
    c.r(253, 155, 273, 155, CRM[2])
    word(c, 263 - width('OIL') // 2, 149, 'OIL', T.GRN[2])
    c.px(270, 145, RST[2])
    c.r(271, 157, 271, 161, RST[2])
    e = ell(w, h, 262, 174, 7, 7) & ~ell(w, h, 262, 174, 3, 3)                                                  # and a hose, coiled
    c.on(e, IRN[1])
    c.on(e & (np.floor(np.hypot(xs - 262, ys - 174)) == 5) & (xs + ys < 438), IRN[3])
    c.r(261, 165, 263, 167, IRN[4])
    c.r(268, 175, 269, 190, IRN[1])
    # ---- a tin hood over the door and the window, on three struts; what's under it is out of the sun
    if not lit_:
        shade(c, wl & (ys > 142) & (ys < 162) & (xs > 131 + (ys - 142) * .5) & (xs < 252 + (ys - 142) * .5), .74)
    hd = poly(w, h, [(136, 128), (246, 128), (250, 142), (131, 142)])
    H = Cv(w, h)
    hx = 190 + (xs - 190) * (1 - (ys - 128) / 14 * .06)
    t = 4 - (hx > 214) - (hx > 236) + (nz(w, h, 12, 77) > .3)
    for q in range(6):
        H.on(hd & (t == q), TIN[q])
    H.on(hd & (np.floor(hx) % 5 == 0), TIN[2])
    H.on(hd & (np.floor(hx) % 5 == 1) & (ys < 139), TIN[5])
    H.on(hd & (nz(w, h, 9, 78) > .30) & (ys > 132), RST[2])
    H.on(hd & (nz(w, h, 9, 78) > .30) & (ys > 132) & (np.floor(hx) % 5 == 0), RST[1])
    H.on(hd & (ys == 141), TIN[1])
    W.ring_out(H)
    c.over(H)
    for x in (133, 246):
        for q in range(13):
            c.px(x + (q // 3 if x < 200 else -(q // 3)), 156 - q, OUT)
            c.px(x + 1 + (q // 3 if x < 200 else -(q // 3)), 156 - q, IRN[3])
    # the seat
    s = Cv(w, h)
    s.r(190, 177, 230, 189, OXB[2])
    for x in range(190, 231, 7):
        s.r(x, 178, x + 5, 187, OXB[3])
        s.r(x + 1, 178, x + 4, 178, OXB[4])
        s.r(x, 178, x, 187, M(OXB[3], OXB[4], .5))
    s.r(188, 188, 232, 193, OXB[3])
    s.r(188, 188, 232, 189, OXB[5])
    s.r(188, 193, 232, 194, OXB[1])
    s.grid(214, 188, "ww.\n.www\n..w", {'w': WSH[4]})                                                      # where it's split
    s.r(192, 195, 194, GFT - 1, IRN[1])
    s.r(226, 195, 228, GFT - 1, IRN[1])
    s.r(192, 195, 228, 195, IRN[1])
    W.ring_out(s)
    c.over(s)
    # ---------------------------------------------------------------- the barrel of tin over the bay
    D = xs - AX
    ay = 76
    u = np.floor(ay + arch(np.abs(D)) - ys)
    m = (np.abs(D) <= AR) & (u >= 0) & (u <= 48)
    R_ = Cv(w, h)
    tin_sheets(R_, m, u, D, AR, 15, lambda d: 4.7 - 1.0 * np.abs(d / AR + .42) - 3.1 * np.clip(d / AR + .05, 0, 1) ** 1.15)
    R_.on(m & (u >= 47) & (D < 10), TIN[5])
    vt = Cv(w, h)                                                                                       # the turning vent on its back
    e = ell(w, h, 84, 32, 8, 8)
    vt.on(e, TIN[3])
    for q in range(5):
        vt.on(e & (np.floor((xs - 76 + (ys - 32) ** 2 * .04) / 3.4) == q), TIN[(5, 4, 3, 2, 1)[q]])
        vt.on(e & (np.abs((xs - 76 + (ys - 32) ** 2 * .04) - q * 3.4) < .6), TIN[1])
    vt.r(79, 39, 89, 44, TIN[2])
    vt.r(79, 39, 81, 44, TIN[4])
    vt.r(87, 39, 89, 44, TIN[1])
    W.ring_out(vt)
    R_.on(edge(m), OUT)
    R_.over(vt)
    R_.on(rect(w, h, 78, 45, 90, 46), TIN[1])
    c.over(R_)
    # ---- its front
    top = np.floor(ay + arch(np.abs(D)))
    wl = (np.abs(D) <= AR) & (ys >= top) & (ys <= GFT)
    f = Cv(w, h)
    wash(f, wl, 81)
    shade(f, wl & (D > 40 + (np.floor(ys / 4) % 2) * 4), .84)
    fr = wl & (ys > GFT - 26)
    f.on(fr, OXB[2])
    f.on(fr & (ys < GFT - 24), OXB[4])
    f.on(fr & (ys % 4 == 1), M(OXB[2], OXB[1], .55))
    f.on(fr & (b > .45), BRK[3])
    f.on(fr & (ys > GFT - 5) & (b > -.3), M(OXB[1], '#4a4030', .5))
    shade(f, fr & (D > 40), .84)
    d_ = ys - top
    f.on(wl & (d_ < 6), OXB[3])
    f.on(wl & (d_ < 6) & (D > 12), OXB[2])
    f.on(wl & (d_ < 6) & (D > 40), OXB[1])
    f.on(wl & (d_ < 2) & (D <= 24), OXB[5])
    f.on(wl & (d_ < 2) & (D > 24), OXB[3])
    f.on(wl & (d_ == 6), OUT)
    shade(f, wl & (d_ > 6) & (d_ < 11), .76)
    W.ring_out(f)
    c.over(f)
    # ---- the board, a lamp on a neck over it
    c.box(41, 95, 111, 121, OXB[2])
    c.r(42, 96, 110, 96, OXB[4])
    c.r(42, 120, 110, 120, OXB[1])
    c.r(42, 96, 42, 120, OXB[4])
    for (a_, b_, c_, d__) in ((44, 98, 108, 98), (44, 118, 108, 118), (44, 98, 44, 118), (108, 98, 108, 118)):
        c.r(a_, b_, c_, d__, YEL[4])
    word(c, AX - width("PRUITT'S") // 2, 100, "PRUITT'S", CRM[4], OXB[0])
    word(c, AX - width('GARAGE') // 2, 110, 'GARAGE', YEL[4], OXB[0])
    c.grid(68, 82, """
......oooo.......
.....oaaaao......
.....ao..oao.....
.....o....oao....
.........ooaoo...
.......oobbbccoo.
......obbbccccddo
......ooooooooooo
........wwwwwww..
.........vvvvv...
""", {'o': OUT, 'a': IRN[3], 'b': T.GRN[4], 'c': T.GRN[3], 'd': T.GRN[2], 'w': '#fff6d0' if lit_ else CRM[2], 'v': LIT[3] if lit_ else CRM[1]})
    # ---- the beam over the bay
    c.box(26, 126, 126, 132, IRN[2])
    c.r(27, 127, 125, 127, IRN[4])
    c.r(27, 131, 125, 131, IRN[1])
    for x in range(30, 125, 8):
        c.px(x, 129, IRN[4])
        c.px(x + 1, 130, IRN[0])
    c.on(rect(w, h, 34, 133, 118, GFT), OUT)
    B = rect(w, h, 34, 133, 118, GFT)
    if not lit_:
        _bay(c, B, xs, ys)
        for (x, s_) in ((26, 0), (119, 1)):                                                              # its doors, folded back against the piers
            c.box(x, 133, x + 7, GFT, OXB[3 - s_])
            c.r(x + 1, 134, x + 1, GFT - 1, OXB[5 - 2 * s_])
            c.r(x + 4, 134, x + 4, GFT - 1, OXB[1])
            c.box(x + 1, 138, x + 6, 150, GLS[1])
            c.r(x + 2, 139, x + 3, 142, GLS[3 - s_])
            for y in (156, 190):
                c.r(x, y, x + 7, y + 1, IRN[1])
    else:
        for q in range(4):                                                                                # shut: four leaves, each with its panes
            x = 34 + q * 21 + (q > 1)
            c.r(x, 133, x + 20, GFT - 3, OXB[2])
            for z in range(x, x + 21, 5):
                c.r(z, 133, z, GFT - 3, OXB[1])
            c.r(x + 1, 133, x + 1, GFT - 3, OXB[3])
            c.r(x + 20, 133, x + 20, GFT - 3, OUT)
            c.box(x + 2, 136, x + 18, 151, DIM[1])
            for (gx, gy) in ((x + 3, 137), (x + 11, 137), (x + 3, 144), (x + 11, 144)):
                c.r(gx, gy, gx + 6, gy + 6, DIM[(3 if q in (1, 2) else 2)])
                c.r(gx, gy, gx + 6, gy + 1, DIM[2 if q in (1, 2) else 1])
            c.r(x + 2, 143, x + 18, 143, OXB[1])
            c.r(x + 10, 136, x + 10, 151, OXB[1])
            for y in (157, 190):
                c.r(x + 1, y, x + 12, y + 1, IRN[1])
                c.r(x + 1, y, x + 12, y, IRN[3])
        hd = T.ell(w, h, 86, 144, 3.6, 4.6) | T.ell(w, h, 86, 152, 7.4, 4.6)                                         # someone the other side of the glass, his back to it
        for (gx, gy) in ((80, 137), (88, 137), (80, 144), (88, 144)):
            c.on(hd & rect(w, h, gx, gy, gx + 6, gy + 6), DRK[1])
        c.r(34, GFT - 2, 118, GFT - 1, DIM[4])                                                                # and the light under the doors, with two feet in it
        for x in (82, 91):
            c.r(x, GFT - 2, x + 5, GFT - 1, DRK[0])
        c.r(73, 172, 79, 174, IRN[3])
        c.r(75, 175, 77, 179, IRN[4])
    c.r(34, GFT, 118, GFT, STN[1])
    c.r(140, GFT, 168, GFT, STN[1])
    W.ring_out(c)
    return c


def _bay(c, B, xs, ys):
    """the bay by day: a bench along the back with a lamp over it, spanners on their board, an engine on a chain, the light lying in across the floor"""
    c.on(B, DRK[1])
    c.on(B & (ys < 140), DRK[0])
    c.on(B & (np.hypot((xs - 64) / 36, (ys - 160) / 24) < 1), DRK[2])                                         # what the lamp reaches
    c.on(B & (np.hypot((xs - 64) / 25, (ys - 158) / 17) < 1), DRK[3])
    c.box(42, 145, 88, 161, DRK[3])                                                                        # the board
    c.on(rect(c.w, c.h, 43, 146, 87, 160) & (np.hypot((xs - 64) / 20, (ys - 150) / 13) < 1), DRK[4])
    P = {'a': IRN[4], 'b': IRN[2], 'r': RED[2], 'o': OAK[3], 'k': DRK[0]}
    for (x, y, g) in ((45, 147, "a.a\naaa\n.a.\n.a.\n.a.\n.a.\naaa\na.a"), (50, 147, "a.a\naaa\n.a.\n.a.\naaa\na.a"), (55, 147, "aa\n.a\n.a\naa"), (72, 147, "aaaa\n.oo.\n.oo.\n.oo.\n.oo.\n.oo."),
                      (78, 147, "aaaaaaa\n.aaaaaa\n..aaaa.\noo.....\noo....."), (59, 156, "rrrr\nr..r\nr..r"), (66, 154, "b\nb\nb\nr\nr\nr"), (50, 156, "bbb\nb.b\nbbb")):
        c.grid(x, y, g, P)
    c.r(63, 133, 63, 137, OUT)                                                                            # the lamp
    c.grid(58, 137, "...ooooo...\n..oggggdo..\n.ogggggddo.\nooooooooooo\n..vwwwwwv..\n...vwwwv...", {'o': OUT, 'g': T.GRN[4], 'd': T.GRN[2], 'w': '#fff6d0', 'v': LIT[3]})
    c.box(38, 170, 92, 175, OAK[3])                                                                        # the bench, everything on it, everything under it
    c.r(39, 171, 91, 171, OAK[5])
    c.r(39, 174, 91, 174, OAK[1])
    for x in (41, 86):
        c.box(x, 175, x + 4, 190, OAK[2])
    c.box(48, 178, 62, 190, OXB[1])                                                                        # drawers
    for y in (179, 183, 187):
        c.r(49, y, 61, y + 2, OXB[2])
        c.r(53, y + 1, 57, y + 1, IRN[4])
    c.r(66, 177, 82, 189, DRK[0])
    c.grid(66, 178, "..oooooo....\n.occccco....\nocooooccooo.\noco..occccco\nocooooccooco\n.occccco.oo.\n..oooooo....", {'o': OUT, 'c': IRN[2]})
    c.grid(76, 162, "ooooooooo..\n.oaabbbbbo.\n..oobbooo..\n...obbo....\n..obbbbo...\n.oooooooo..\n...........", {'o': OUT, 'a': IRN[4], 'b': IRN[3]})   # the vice
    for (x, y, K) in ((41, 163, (RED[1], RED[3])), (47, 165, ('#7a5a20', '#c08a34')), (53, 164, (IRN[1], IRN[3]))):
        c.box(x, y, x + 5, 170, K[0])
        c.r(x + 1, y + 1, x + 2, 169, K[1])
    for y in range(133, 151):                                                                             # the chain, and what's on it
        c.px(105 + y % 2, y, IRN[3 + y % 2])
    c.grid(97, 150, """
......ooo.......
.....oa.ao......
......oaao......
..ooooooooooo...
.obbbbbbbbbcco..
.oabaabaabaccoo.
oobbbbbbbbbccdco
ocbcccccccccddco
ooccdcdcdcdcdooo
.ocddddddddddo..
.oodcccccccdoo..
...oddddddooo...
....oooooo......
""", {'o': OUT, 'a': IRN[4], 'b': IRN[3], 'c': IRN[2], 'd': IRN[1]})
    fl = B & (ys > 189)
    c.on(fl, DRK[2])
    c.on(fl & (ys > 192), M(DRK[3], STN[2], .4))
    c.on(fl & (ys > 196 - (xs - 34) * .02), STN[2])
    c.on(fl & (ys > 192) & (xs + (ys - 192) * 2 < 96) & (xs > 40), M(STN[3], CRM[2], .3))                          # the sun, let in at an angle
    c.on(fl & (np.hypot((xs - 104) / 9, (ys - 197) / 2.6) < 1), DRK[1])                                       # and what the engine has dropped
    c.on(B & (xs < 36), DRK[0])


def towtruck(boots=True):
    """Hollis's tow truck, nose to the west, its front up on a church pew and two hymn boxes. boots: Hollis, under it. Canvas 192 x 116, foot 104"""
    w, h, G = 192, 116, 104
    ys, xs = grid(w, h)
    t = Cv(w, h)                                                                                        # level, first; it is tipped after
    b = 92                                                                                             # where its wheels would stand
    t.r(18, b - 22, 160, b - 17, IRN[1])                                                                   # the frame
    # the deck and its side
    t.r(98, b - 40, 160, b - 33, IRN[2])
    for x in range(98, 161, 8):
        t.r(x, b - 40, x + 6, b - 34, IRN[3])
        t.r(x, b - 40, x + 6, b - 40, IRN[4])
    t.r(98, b - 33, 162, b - 18, YEL[2])
    t.r(98, b - 33, 162, b - 32, YEL[4])
    t.r(98, b - 20, 162, b - 18, YEL[0])
    t.r(98, b - 26, 162, b - 26, YEL[1])
    t.r(160, b - 31, 162, b - 26, RED[3])
    # the cab
    cab = poly(w, h, [(58, b - 20), (58, b - 40), (68, b - 66), (75, b - 70), (92, b - 70), (98, b - 66), (99, b - 20)])
    t.on(cab, YEL[3])
    t.on(cab & (xs > 88), YEL[2])
    t.on(cab & (ys < b - 65), YEL[5])
    t.on(cab & (ys >= b - 65) & (ys < b - 62), YEL[4])
    t.on(cab & (ys == b - 62), YEL[1])
    t.on(poly(w, h, [(61, b - 41), (69, b - 60), (72, b - 60), (72, b - 41)]), GLS[2])                              # windscreen, seen from the side
    t.on(poly(w, h, [(61, b - 41), (69, b - 60), (70, b - 60), (64, b - 41)]), GLS[4])
    t.r(76, b - 60, 92, b - 42, OUT)
    t.r(77, b - 59, 91, b - 43, GLS[1])
    g = rect(w, h, 77, b - 59, 91, b - 43)
    t.on(g & (np.abs(xs + ys - (83 + b - 54)) < 2.6), GLS[3])
    t.on(g & (np.abs(xs + ys - (92 + b - 54)) < 1), GLS[2])
    t.r(73, b - 60, 73, b - 21, YEL[1])                                                                    # the door
    t.r(95, b - 60, 95, b - 21, YEL[1])
    t.r(74, b - 40, 94, b - 40, YEL[4])
    t.r(88, b - 37, 92, b - 36, IRN[4])
    # the bonnet: round, its top to the sky
    bn = poly(w, h, [(16, b - 20), (15, b - 36), (18, b - 42), (30, b - 45), (59, b - 46), (59, b - 20)])
    t.on(bn, YEL[3])
    t.on(bn & (ys < b - 37), YEL[4])
    t.on(bn & (ys < b - 42), YEL[5])
    t.on(bn & (ys > b - 28), YEL[2])
    t.r(30, b - 38, 56, b - 38, YEL[2])
    for x in range(40, 56, 4):
        t.r(x, b - 35, x + 1, b - 30, YEL[1])
    t.r(13, b - 38, 16, b - 20, IRN[3])                                                                    # the grille, the lamp, the bumper
    t.r(13, b - 38, 13, b - 20, IRN[4])
    for y in range(b - 36, b - 20, 3):
        t.r(14, y, 16, y, IRN[1])
    # wings over the wheels, and the board between
    for (cx, r0) in ((36, 17), (128, 16)):
        k = (np.hypot(xs - cx, ys - (b - 13)) <= r0) & (ys < b - 12)
        t.on(k, YEL[3])
        t.on(k & (np.hypot(xs - cx, ys - (b - 13)) > r0 - 4) & (xs < cx + 5), YEL[5 if cx < 60 else 4])
        t.on(k & (xs > cx + 7), YEL[2])
        t.on((np.hypot(xs - cx, ys - (b - 13)) <= r0 - 5) & (ys < b - 8), '#1b1620')
        t.on(k & (np.abs(np.hypot(xs - cx, ys - (b - 13)) - r0 + 5) < .6), YEL[1])
    t.r(53, b - 17, 111, b - 14, IRN[2])
    t.r(53, b - 17, 111, b - 17, IRN[4])
    t.r(53, b - 14, 111, b - 14, IRN[0])
    e = ell(w, h, 21, b - 31, 5, 5)
    t.on(e, OUT)
    t.on(ell(w, h, 21, b - 31, 4, 4), IRN[4])
    t.on(ell(w, h, 20, b - 31, 2.6, 3.2), CRM[4])
    t.r(7, b - 21, 22, b - 17, IRN[3])
    t.r(7, b - 21, 22, b - 21, STN[5])
    t.r(7, b - 17, 22, b - 17, IRN[1])
    word(t, 80 - width("PRUITT'S") // 2, b - 33, "PRUITT'S", CRM[4], YEL[0])
    # the lamp on its roof, the winch, the boom
    t.box(78, b - 78, 88, b - 70, '#c65a14')
    t.r(79, b - 77, 82, b - 71, '#ff9a24')
    t.r(79, b - 77, 80, b - 75, '#ffe0a0')
    t.box(102, b - 54, 117, b - 39, IRN[1])
    for q in range(4):
        t.r(104 + q * 3, b - 52, 105 + q * 3, b - 41, IRN[4] if q % 2 else OAK[3])
    for (P, k, l) in ((((108, b - 42), (156, b - 74)), RED[1], RED[2]), (((112, b - 38), (160, b - 71)), RED[2], RED[4])):
        (xa, ya), (xb, yb) = P
        for q in range(97):
            x, y = xa + (xb - xa) * q / 96, ya + (yb - ya) * q / 96
            t.r(int(x), int(y), int(x) + 3, int(y) + 3, k)
        for q in range(97):
            x, y = xa + (xb - xa) * q / 96, ya + (yb - ya) * q / 96
            t.px(int(x), int(y), l)
    for q in range(40):                                                                                 # its strut
        t.r(140 - q // 14, b - 58 + q // 2, 142 - q // 14, b - 58 + q // 2, RED[1])
    t.r(156, b - 77, 163, b - 69, IRN[2])
    t.r(157, b - 76, 160, b - 72, IRN[4])
    t.r(162, b - 69, 162, b - 48, IRN[1])
    t.grid(159, b - 48, "..aa.\n..aa.\n...a.\na..a.\naaaa.\n.aa..", {'a': IRN[4]})
    # tip it: a column at a time, about the back wheel
    O_ = 14                                                                                            # and stand it this far along, clear of the pew's end
    c = Cv(w, h)
    c.on(poly(w, h, [(40, G - 9), (150, G - 9), (156, G - 4), (150, G), (40, G)]), '#1f1a20')                                                                   # the dark under it
    n = Cv(w, h)
    bx, by = 128 + O_, G - 12
    n.on(ell(w, h, bx, by, 12.6, 12.6), '#221d24')                                                          # the back wheel, on the ground
    n.on(ell(w, h, bx, by, 12.6, 12.6) & ~ell(w, h, bx, by, 10.6, 10.6) & (xs + ys < bx + by - 2), '#55505a')
    n.on(ell(w, h, bx, by, 7, 7), OXB[2])
    n.on(ell(w, h, bx, by, 7, 7) & (xs + ys < bx + by - 2), OXB[4])
    n.on(ell(w, h, bx, by, 3, 3), IRN[4])
    n.px(bx + 1, by + 1, IRN[1])
    W.ring_out(n)
    r_ = Cv(w, h)
    for x in range(w - O_):
        s = 12 - int(round((128 - x) * .25))
        col = t.a[:, x]
        for y in range(h):
            if col[y, 3] and 0 <= y + s < h:
                r_.a[y + s, x + O_] = col[y]
    W.ring_out(r_)
    # ---- what holds it up: a pew, end on end with us, the seat toward us
    p = Cv(w, h)
    p.r(12, G - 34, 88, G - 20, OAK[1])
    p.r(12, G - 34, 88, G - 33, OAK[3])
    p.r(12, G - 15, 88, G - 1, OAK[1])
    for x in range(14, 88, 9):
        p.r(x, G - 12, x + 7, G - 3, OAK[2])
        p.r(x, G - 12, x + 7, G - 12, OAK[3])
        p.r(x, G - 12, x, G - 3, OAK[3])
    p.r(10, G - 19, 90, G - 15, OAK[4])
    p.r(10, G - 19, 90, G - 18, OAK[5])
    p.r(10, G - 14, 90, G - 14, OAK[1])
    W.ring_out(p)
    E_ = []
    for (x, d) in ((3, 0), (84, 1)):                                                                       # its ends, carved: a finial on top, a cross cut in the side
        q = Cv(w, h)
        q.grid(x, G - 46, """
....oooo....
...oeedco...
..oeedddco..
..oeddddco..
...oeddco...
....oddo....
..ooeddcoo..
.oeeddddcco.
oeeddddddcco
oeddddddddco
oedddoodddco
oedddoodddco
oedooooooddo
oedddoodddco
oedddoodddco
oedddoodddco
oedddoodddco
oeddddddddco
""", {'o': OUT, 'c': OAK[2 - d], 'd': OAK[4 - d], 'e': OAK[5 - d]})
        q.r(x, G - 28, x + 11, G, OUT)
        q.r(x + 1, G - 28, x + 10, G - 1, OAK[4 - d])
        q.r(x + 1, G - 28, x + 1, G - 1, OAK[5 - d])
        q.r(x + 9, G - 28, x + 10, G - 1, OAK[2 - d])
        q.r(x + 1, G - 5, x + 10, G - 4, OAK[1])
        q.r(x + 1, G - 3, x + 10, G - 1, OAK[3 - d])
        E_.append(q)
    c.over(p)
    c.over(E_[1])
    c.over(r_)
    c.over(n)
    k = r_.m & (np.hypot(xs - bx, ys - by - 1) > 11.2) & (ys < by + 2) & (xs > bx - 20) & (xs < bx + 20)                 # the back wing comes down over the top of its wheel
    c.a[k] = r_.a[k]
    x_ = Cv(w, h)
    x_.on(ell(w, h, 50, G - 42, 6.5, 6.5), IRN[1])                                                           # the bare hub, and under it two hymn boxes
    x_.on(ell(w, h, 50, G - 42, 6.5, 6.5) & (xs + ys < G + 6), IRN[3])
    x_.on(ell(w, h, 50, G - 42, 2.4, 2.4), IRN[0])
    W.ring_out(x_)
    for (x, y, wd, hh, k) in ((38, G - 38, 26, 8, 1), (34, G - 30, 34, 11, 0)):
        x_.box(x, y, x + wd, y + hh, (OXB[2], T.GRN[2])[k])
        x_.r(x + 1, y + 1, x + wd - 1, y + 1, (OXB[4], T.GRN[4])[k])
        x_.r(x + 1, y + hh - 1, x + wd - 1, y + hh - 1, (OXB[1], T.GRN[1])[k])
        if not k:
            word(x_, x + wd // 2 + 1 - width('HYMNS') // 2, y + 2, 'HYMNS', CRM[4])
        else:
            x_.r(x + 9, y + 3, x + 17, y + 5, BRS[2])
            x_.r(x + 10, y + 4, x + 16, y + 4, BRS[0])
    c.over(x_)
    c.over(E_[0])
    if boots:
        o = Cv(w, h)
        o.r(102, G - 10, 108, G - 4, '#3a4a5c')
        o.r(112, G - 10, 118, G - 4, '#3a4a5c')
        o.r(102, G - 10, 103, G - 4, '#587089')
        o.r(112, G - 10, 113, G - 4, '#587089')
        for (x, s_) in ((100, 1), (111, -1)):                                                                 # soles to us, toes out
            o.grid(x, G - 7, """
..oooooo.
.obbbbcco
obbaaabco
obaaaaaco
obaeaeaco
obaaaaaco
obaeaeaco
.obaaabo.
.occcddo.
..ooooo..
""" if s_ > 0 else """
.oooooo..
obbbbcco.
obbaaabco
obaaaaaco
obaeaeaco
obaaaaaco
obaeaeaco
.obaaabo.
.occcddo.
..ooooo..
""", {'o': OUT, 'a': '#7a5a42', 'b': '#9c7656', 'c': '#543a2e', 'd': '#3e2a26', 'e': '#4a3228'})
        c.over(o)
    c.a[G + 5:] = 0
    return c


def pump(lit_=False):
    """the pump: a white globe on a red one, its clock face, the hose hung up. Canvas 40 x 92, foot 86"""
    w, h, G = 40, 92, 86
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.box(3, G - 6, 36, G, STN[3])                                                                          # a kerb of its own
    c.r(4, G - 5, 35, G - 4, STN[5])
    c.r(26, G - 3, 35, G - 1, STN[2])
    b = rect(w, h, 9, 32, 29, G - 7) | ell(w, h, 19, 33, 10.4, 7)
    c.on(b, RED[2])
    c.on(b & (xs < 14), RED[3])
    c.on(b & (xs < 11), RED[4])
    c.on(b & (xs > 24), RED[1])
    c.on(b & (ys < 32) & (xs < 23), RED[3])
    c.on(b & (ys < 29) & (xs < 20), RED[4])
    c.r(9, 58, 29, 58, RED[0])
    c.r(9, 59, 29, 59, RED[3])
    c.r(9, G - 10, 29, G - 7, IRN[1])
    c.r(9, G - 10, 20, G - 10, IRN[3])
    c.on(ell(w, h, 19, 43, 8, 8), OUT)                                                                      # the dial
    c.on(ell(w, h, 19, 43, 7, 7), CRM[4])
    c.on(ell(w, h, 19, 43, 7, 7) & (xs + ys > 66), CRM[3])
    for (x, y) in ((19, 37), (25, 43), (19, 49), (13, 43), (23, 39), (15, 39), (23, 47), (15, 47)):
        c.px(x, y, OUT)
    c.r(19, 39, 19, 43, OUT)
    c.r(19, 43, 22, 45, RED[2]) if False else [c.px(19 + q, 43 + q // 2, RED[2]) for q in range(4)]
    c.box(11, 61, 27, 71, CRM[3])
    c.r(12, 62, 26, 62, CRM[4])
    word(c, 20 - width('GAS') // 2, 63, 'GAS', T.GRN[2])
    c.r(15, 22, 23, 26, IRN[2])                                                                            # the neck, the globe
    c.r(15, 22, 17, 26, IRN[4])
    e = ell(w, h, 19, 13, 9.6, 9.6)
    K = [CRM[1], CRM[2], CRM[3], CRM[4], '#fffaf0'] if not lit_ else [LIT[1], LIT[2], LIT[3], '#ffe9b0', '#fff6d0']
    r = np.hypot(xs - 15.5, ys - 9.5)
    c.on(e, K[2])
    c.on(e & (r > 11.5), K[1])
    c.on(e & (r < 8), K[3])
    c.on(e & (r < 3.2), K[4])
    c.grid(15, 10, "rr.rr.\n.rrrr.\n.rrrr.\n..rr..\n..rr..", {'r': RED[2]}) if False else None
    c.grid(14, 9, "..rrr......\n.rrrrr.....\nrrrrrrrrrrr\nrrwrrrrwrr.\n..w....w...", {'r': RED[2], 'w': OUT})                                            # the brand: a little car
    W.ring_out(c)
    o = Cv(w, h)                                                                                         # the hose, in one loop, its nozzle on the hook
    for q in range(60):
        a = q / 59
        x, y = 30 + 5.5 * np.sin(a * np.pi) + 1 * a, 46 + 30 * np.sin(a * np.pi * .5) if a < .5 else 46 + 21.2 + 9 * np.sin((a - .5) * 2 * np.pi)
        x = 30 + 6 * np.sin(a * np.pi)
        y = 44 + 34 * (1 - (2 * a - 1) ** 2) + 10 * (1 - a)
        o.r(int(x), int(y), int(x) + 1, int(y) + 1, IRN[1])
        if 8 < q < 40:
            o.px(int(x), int(y), IRN[2])
    o.grid(29, 38, "bb.\nbbbb\nbabb\nbbb.\n.bb.\n.bb.", {'a': IRN[4], 'b': IRN[2]})
    W.ring_out(o)
    c.over(o)
    return c


def tyres():
    """three laid flat and one that has leaned there so long there's grass in it. Canvas 58 x 46, foot 41"""
    w, h, G = 58, 46, 41
    c = Cv(w, h)
    ys, xs = grid(w, h)
    K = ['#17131a', '#2a262e', '#403b44', '#5b5560', '#7b7480']
    for q, dx in enumerate((0, 2, -1)):
        y = G - 7 - q * 8
        x = 20 + dx
        t = Cv(w, h)
        b = ell(w, h, x, y, 16, 6.4) | (np.abs(xs - x) <= 16) & (ys >= y) & (ys <= y + 2) | ell(w, h, x, y + 2, 16, 5.6)
        t.on(b, K[1])
        t.on(b & (xs < x - 5), K[2])
        t.on(b & (xs < x + 9) & (xs > x - 13) & (ys > y + 3) & (xs.astype(int) % 3 == 0), K[0])
        t.on(b & (xs < x - 4) & (ys > y + 3) & (xs.astype(int) % 3 == 1), K[3])
        a = ell(w, h, x, y - 1, 15, 5.4)
        t.on(a, K[2])
        t.on(a & (xs + ys * 2 < x + 2 * y - 5), K[3])
        t.on(a & ~ell(w, h, x, y - .6, 13.4, 4.4) & (xs < x), K[4])
        t.on(ell(w, h, x, y - 1, 8.4, 2.8), K[1])
        t.on(ell(w, h, x, y - .4, 7.6, 2.2), '#0e0b12')
        W.ring_out(t)
        c.over(t)
    t = Cv(w, h)                                                                                         # the leaner
    a = ell(w, h, 43, G - 13, 11, 13.5)
    t.on(a, K[1])
    t.on(a & (xs + ys < 43 + G - 15), K[2])
    r = np.hypot((xs - 43) / 11, (ys - G + 13) / 13.5)
    t.on(a & (r > .86) & (xs + ys < 43 + G - 20), K[4])
    t.on(a & (np.abs(r - .72) < .05), K[0])
    i = ell(w, h, 43.5, G - 13, 5.4, 7.4)
    t.on(i, '#5d5a3a')
    t.on(i & (xs < 41), '#2d2a24')
    t.on(i & (r < .5) & (r > .43), OUT)
    W.ring_out(t)
    for (x, n_, d) in ((40, 11, -.2), (42, 14, 0), (44, 12, .2), (46, 10, .3), (43, 8, -.3)):
        for q in range(n_):
            t.px(int(x + d * q), G - 6 - q, MOS[1 + (q > 4) + (q > 9)])
    c.over(t)
    sod(c, G, 14, 3, 54, tall=.8)
    return c


def drums():
    """two oil drums: one Wes sits on, one that has let its bottom go. Canvas 50 x 46, foot 41"""
    w, h, G = 50, 46, 41
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for (x, y, K, sd) in ((34, G - 4, ['#22383a', '#35565a', '#4e7a78', '#74a096', '#a9c8b4'], 3), (15, G, OXB, 5)):
        t = Cv(w, h)
        hh = 27
        b = (np.abs(xs - x) <= 11) & (ys >= y - hh) & (ys <= y - 3) | ell(w, h, x, y - 3, 11.4, 3.6)
        t.on(b, K[2])
        t.on(b & (xs < x - 4), K[3])
        t.on(b & (xs < x - 8), K[2])
        t.on(b & (np.abs(xs - x + 6) < 1), K[4])
        t.on(b & (xs > x + 5), K[1])
        n = nz(w, h, 7, sd) + .5 * nz(w, h, 3, sd + 1)
        rs = b & (n > .5 - .9 * np.clip((ys - y + 10) / 10, 0, 1))
        t.on(rs, RST[2])
        t.on(rs & (xs > x + 2), RST[1])
        t.on(rs & (xs > x + 7), RST[0])
        for q in (9, 18):
            cy = y - hh + q + np.sqrt(np.clip(1 - ((xs - x) / 11.6) ** 2, 0, 1)) * 3 - 1
            t.on(b & (np.abs(ys - cy) < .6), K[4])
            t.on(b & (np.abs(ys - cy - 1) < .6), K[1])
        a = ell(w, h, x, y - hh, 11.4, 4)
        t.on(a, K[4])
        t.on(ell(w, h, x, y - hh + .4, 9.8, 2.9), K[2])
        t.on(ell(w, h, x, y - hh + .4, 9.8, 2.9) & (xs < x), K[3])
        t.r(x + 3, y - hh, x + 5, y - hh + 1, OUT)
        W.ring_out(t)
        c.over(t)
    sod(c, G, 24, 3, 28, tall=.8)
    return c


# ================================================================ the feed shop
FW, FH, FDX, FFT = 272, 266, 136, 250


def gambrel(d):
    """a barn's roof: slack over the loft, then steep, and flicked out at the eave"""
    d = np.abs(d)
    return np.where(d < 70, 30 * d / 70, np.where(d < 108, 30 + 50 * (d - 70) / 38, 80 + 6 * (d - 108) / 10))


def feed(lit_=False):
    """Bell's Feed & Stock"""
    c = _feed(lit_)
    ref = Cv(FW * 2, FH)
    ref.a[:, :FW], ref.a[:, FW:] = _feed(False).a, _feed(True).a
    Y.tidy(ref, [c], 7.4)
    under(c, FFT, 84, 112)
    under(c, FFT, 162, 250)
    creeper(c)
    shrub(c, 252, FFT + 1, 9, 15, 31)
    shrub(c, 178, FFT + 1, 8, 9, 32)
    shrub(c, 96, FFT + 1, 8, 10, 33)
    for (x, y, l_, s_) in ((27, 180, -.03, 1), (18, 198, -.09, 0)):
        sunflower(c, x, FFT, y, l_, s_)
    shrub(c, 21, FFT + 1, 13, 12, 34)
    sod(c, FFT, 51, 88, 110, tall=.7)
    sod(c, FFT, 52, 164, 250, tall=.7)
    return c


def burns_feed():
    return rect(FW, FH, 113, 191, 159, 246) | rect(FW, FH, 200, 194, 238, 224)


def sunflower(c, x, foot, top, lean, sd):
    """past its best: the head hung down, black in the middle, looking at the ground"""
    t = Cv(c.w, c.h)
    n = foot - top
    for q in range(n):
        X = x + lean * q
        t.r(int(X), foot - q, int(X) + 1, foot - q, MOS[1])
        t.px(int(X), foot - q, MOS[2])
    X = int(x + lean * n)
    for (q, s_) in ((.35, 1), (.52, -1), (.68, 1), (.24, -1)):
        lx, ly = int(x + lean * n * q), int(foot - n * q)
        t.grid(lx + (1 if s_ > 0 else -8), ly - 2, ".cccb...\nccbbbba.\n.aabbbba\n....aaa." if s_ > 0 else "...cccb.\n.bccbbbb\nabbbbaa.\n.aaa....", {'a': MOS[0], 'b': MOS[1], 'c': MOS[2]})
    t.grid(X - 1, top - 5, "..aaa..\n.aabbaa\naab..ba\nab....a", {'a': MOS[1], 'b': MOS[2]})                              # the neck, bent right over
    t.grid(X - 1 + sd % 2, top - 3, """
....aabba...
..aabbbbaa..
.aybbaabbya.
.yxxkkkkxxy.
yzxkkjkkkxzy
.zxkkkkjkxz.
.yxxkjkkxxy.
.y.xxkkxx.y.
...zyxxyz...
...y.zy..y..
.....y...y..
""", {'y': HAY[2], 'z': HAY[1], 'x': '#6a4024', 'k': '#2b1b1c', 'j': '#5a3a2a', 'a': MOS[0], 'b': MOS[1]})
    W.ring_out(t)
    c.over(t)


def creeper(c):
    """Virginia creeper, turned: up the end of the wall, over the barge board, and along it"""
    rng = np.random.default_rng(77)
    R = ['#4a1c22', '#7d2a2a', '#ad4030', '#d2693c', '#eb9d55']
    r = Cv(c.w, c.h)
    P = [(244 + 5 * np.sin(q * .6) + rng.uniform(-5, 4), 248 - q * 2.5, q / 36) for q in range(36)]
    P += [(236 - q * 2.2 + rng.uniform(-2, 2), 168 - q * 1.0 + rng.uniform(-3, 3), .9) for q in range(13)]
    P += [(228 + rng.uniform(-5, 14), 236 - q * 4, .3) for q in range(11)]
    P += [(222 - q * 3, 192 + rng.uniform(-2, 2), 1) for q in range(4)]
    for (x, y, t_) in sorted(P, key=lambda q: -q[1]):
        if rng.random() < .10:
            continue
        i = int(np.clip(round(1.6 + rng.uniform(-1.1, 1.3) + .6 * (x < 238)), 0, 2))
        g = ("..c....\n.bcb.c.\ncbbbcb.\n.bbbba.\n..aba..\n...a...", ".c..c..\n.bcbb..\nbbbbbbc\n.abbba.\n..a.a..", "..cc.\n.cbbb\nbbbba\n.aaa.")[int(rng.integers(0, 3))]
        q = Cv(c.w, c.h)
        K = R if rng.random() < .82 else [MOS[0], MOS[0], MOS[1], MOS[2], MOS[3]]
        q.grid(int(x) - 3, int(y) - 3, g, {'a': K[i], 'b': K[i + 1], 'c': K[i + 2]})
        e = ndi.binary_dilation(q.m, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)) & ~q.m & r.m
        r.on(e & (ys_(c) > y), M(R[0], OUT, .45))
        r.over(q)
    r.a[FFT:] = 0
    W.ring_out(r)
    c.over(r)


def ys_(c):
    return grid(c.w, c.h)[0]


def _feed(lit_):
    w, h = FW, FH
    c = Cv(w, h)
    ys, xs = grid(w, h)
    D = xs - FDX
    ay, half, deep = 82, 118, 44

    def tone(D_, v):
        f = abs(D_) / half
        base = (4.1 if f < .59 else 3.0) if D_ < 0 else (2.0 if f < .59 else 1.0)
        return base + 1.0 * (v > .20) - .9 * (v < -.24)
    m = laid(c, FDX, ay, half, gambrel, deep, BRN, 61, tone, step=8, moss=1.0)
    u = np.floor(ay + gambrel(D) - ys)
    for s_ in (-1, 1):
        kn = m & (np.floor(np.abs(D)) == 70) & ((D < 0) if s_ < 0 else (D > 0))
        c.on(kn, BRN[1 if s_ < 0 else 0])
        c.on(m & (np.floor(np.abs(D)) == 69) & ((D < 0) if s_ < 0 else (D > 0)), BRN[5 if s_ < 0 else 3])
        ev = m & (np.floor(np.abs(D)) >= half - 2) & ((D < 0) if s_ < 0 else (D > 0))
        c.on(ev, BRN[4 if s_ < 0 else 1])
    c.on(m & (np.abs(D) < 1.5), BRN[5])
    c.on(m & (np.floor(D) == 2), BRN[0])
    c.on(edge(m), OUT)
    # the vane: a hen, and she points at the corn
    v = Cv(w, h)
    v.r(135, 14, 136, 42, IRN[1])
    v.r(135, 14, 135, 42, IRN[3])
    v.r(125, 25, 147, 25, IRN[2])
    v.grid(122, 22, "..a\n.aa\naaa\naaa\naaa\n.aa\n..a", {'a': IRN[3]})
    v.grid(146, 22, "a..a\naa.a\n.aaa\n.aaa\n.aaa\naa.a\na..a", {'a': IRN[2]})
    v.grid(126, 4, """
..rr..........aa.
.rrr.........aab.
.aaa........aabb.
yakaa......aabbb.
.raaaa...aaabbbb.
.raaaaaaaaaabbb..
..aaaaaaaaabbbb..
..aaaaaaaabbbb...
...aaaaaabbbb....
....aaaabbbb.....
......bbbb.......
""", {'a': IRN[3], 'b': IRN[1], 'r': RED[2], 'y': BRS[2], 'k': OUT})
    W.ring_out(v)
    v.a[40:] = 0
    c.over(v)
    # ---------------------------------------------------------------- the front
    top = np.floor(ay + gambrel(D))
    wl = (np.abs(D) <= 112) & (ys >= top) & (ys <= FFT)
    battens(c, wl, SAG, 62)
    n = nz(w, h, 9, 64)
    for x in range(24, 249, 8):                                                                             # damp, up from the ground, each board as it likes
        c.on(wl & (xs >= x + 3) & (xs < x + 8) & (ys > FFT - 5 - (x * 7 // 8 * 5) % 7), M(SAG[2], '#5a5238', .4))
    shade(c, wl & (ys > top + 7) & (ys < top + 15), .74)                                                       # the roof's own shade, down both sides of the loft
    shade(c, wl & (D > 58) & (np.floor((xs - 24) / 8) * 8 + 24 > 188 + (ys - 90) * .10), .84)
    c.on(edge(wl), OUT)
    barge(c, FDX, ay, half, gambrel, 5, CRM, BRN)
    c.a[(np.abs(D) > 113) & (ys > top + 2)] = 0                                                                 # the eave runs on past the wall, and the board stops at it
    c.on((np.abs(D) > 112) & (np.abs(D) <= half) & (ys == top + 3), OUT)
    # ---- the loft: its door back, hay to the sill; the beam, the rope, a sack halfway up
    c.box(121, 110, 151, 150, CRM[2])
    c.r(122, 111, 150, 111, CRM[4])
    c.r(122, 111, 122, 149, CRM[3])
    lf = rect(w, h, 125, 114, 147, 149)
    c.on(lf, '#1a151a')
    hy = lf & (ys > 137 + 3 * np.sin(xs * .5) - (xs - 125) * .25)
    if not lit_:
        c.on(lf & (ys < 120), OUT)
        c.on(hy, HAY[1])
        c.on(hy & (nz(w, h, 3, 66) > 0), HAY[2])
        c.on(hy & (nz(w, h, 2, 67) > .25), HAY[3])
    else:
        c.on(hy, HAY[0])
        c.grid(126, 133, """
...eeeee....
..ennnnnee..
.enwwnwwnee.
.nwwwwwwwne.
.nwkkwkkwne.
.nwwkwkwwne.
.enwwywwnee.
.eennwnneee.
ennnnnnneee.
eennwnneeeen
eennnnneeeen
eeennnneeenn
.eennnneeen.
.eeennneeen.
..eyenyeen..
""", {'w': '#dcc496', 'n': '#c8a06c', 'e': '#94693f', 'k': '#241a1c', 'y': '#e0b468'})                                     # who lives there, on the sill
    c.on(edge(lf), OUT)
    for (x0, s_) in ((106, 0), (152, 1)):                                                                      # its shutters
        c.box(x0, 110, x0 + 14, 150, OXB[3 - s_])
        for z in range(x0 + 1, x0 + 14, 4):
            c.r(z, 111, z, 149, OXB[2 - s_])
        c.r(x0 + 1, 111, x0 + 1, 149, OXB[5 - s_])
        for y in (114, 143):
            c.r(x0 + 1, y, x0 + 13, y + 3, OXB[4 - s_])
            c.r(x0 + 1, y + 3, x0 + 13, y + 3, OXB[1])
        for q in range(26):
            X = x0 + 2 + int(q * 10 / 25) if s_ == 0 else x0 + 12 - int(q * 10 / 25)
            c.r(X, 117 + q, X + 1, 117 + q, OXB[4 - s_])
    c.box(130, 95, 141, 104, OAK[3])                                                                       # the beam's end, coming at us
    c.r(131, 96, 140, 97, OAK[5])
    c.r(139, 98, 140, 103, OAK[1])
    c.grid(132, 104, "oooooooo\noaabbbco\noaboobco\n.obbbco.\n..oooo..", {'o': OUT, 'a': IRN[4], 'b': IRN[3], 'c': IRN[1]})
    for y in range(109, 124 if not lit_ else 109):
        c.px(135 + (y // 2) % 2, y, HAY[3])
        c.px(136 + (y // 2) % 2, y, HAY[1])
    if not lit_:
        s = Cv(w, h)
        s.grid(126, 122, """
.......oooo.......
......oeddco......
.......orro.......
.....ooeddcoo.....
...ooeeddddccoo...
..oeeedddddddcco..
..oeeddddddddccbo.
.oeedddddddddccbo.
.oeedrrrrrrrdccbo.
.oeedddddddddccbo.
.oeedrrrrrddccbbo.
.oeddddddddddccbo.
.oedddddddddcccbo.
.oedddddddddccbbo.
..oddddddddcccbo..
..occcccccccbbbo..
...ooobbbbbooo....
......ooooo.......
""", {'o': OUT, 'b': '#7d6350', 'c': '#a88b6b', 'd': '#cbb08a', 'e': '#ead9b4', 'r': RED[2]})
        c.over(s)
    # ---- the belt between loft and shop
    c.box(23, 164, 249, 169, CRM[3])
    c.r(24, 165, 248, 165, CRM[4])
    c.r(24, 168, 248, 168, CRM[1])
    c.r(196, 166, 248, 167, CRM[2])
    shade(c, wl & (ys > 169) & (ys < 176), .74)
    for (x0, k_) in ((24, 0), (241, 1)):
        c.r(x0, 170, x0 + 6, FFT, CRM[3 - k_])
        c.r(x0, 170, x0, FFT, CRM[4 - k_])
        c.r(x0 + 6, 170, x0 + 6, FFT, CRM[1])
        c.r(x0 + (7 if not k_ else -1), 170, x0 + (7 if not k_ else -1), FFT, OUT)
    c.on(edge(wl) & (ys > 169) & (ys < FFT - 2), OUT)
    # the sign
    t = "BELL'S FEED & STOCK"
    a = FDX - width(t) // 2
    c.box(a - 12, 171, a + width(t) + 11, 187, OXB[2])
    c.r(a - 11, 172, a + width(t) + 10, 172, OXB[4])
    c.r(a - 11, 186, a + width(t) + 10, 186, OXB[1])
    for y in (174, 184):
        c.r(a - 9, y, a + width(t) + 8, y, HAY[2])
    word(c, a, 176, t, CRM[4], OXB[0])
    # ---- the doorway
    c.box(111, 189, 161, FFT, CRM[3])
    c.r(112, 190, 160, 190, CRM[4])
    c.r(112, 190, 112, FFT, CRM[4])
    c.r(158, 190, 160, FFT, CRM[2])
    dr = rect(w, h, 114, 192, 157, FFT)
    c.on(dr, OUT)
    dr = rect(w, h, 115, 193, 156, FFT - 1)
    _shop(c, dr, xs, ys, lit_)
    # the half gate, and shut it behind you
    c.box(114, 226, 157, 230, CRM[3])
    c.r(115, 227, 156, 227, CRM[4])
    c.box(114, 243, 157, 247, CRM[2])
    c.r(115, 244, 156, 244, CRM[3])
    for x in range(116, 155, 6):
        c.box(x, 230, x + 3, 243, CRM[3])
        c.r(x + 1, 231, x + 1, 242, CRM[4])
    c.r(150, 228, 154, 229, IRN[2])
    c.r(112, FFT - 2, 160, FFT, STN[3])
    c.r(112, FFT - 2, 160, FFT - 2, STN[5])
    c.r(111, FFT + 1, 161, FFT + 1, OUT)
    c.r(111, FFT - 2, 111, FFT, OUT)
    c.r(161, FFT - 2, 161, FFT, OUT)
    # its two doors, run back along their rail
    c.box(76, 187, 196, 190, IRN[2])
    c.r(77, 188, 195, 188, IRN[4])
    for (x0, s_) in ((80, 0), (163, 1)):
        c.box(x0, 191, x0 + 29, FFT - 3, OXB[3 - s_])
        for z in range(x0 + 1, x0 + 29, 5):
            c.r(z, 192, z, FFT - 4, OXB[2 - s_])
        br = rect(w, h, x0 + 1, 192, x0 + 28, FFT - 4)
        fx = (xs - x0 - 3) / 23
        fy = (ys - 196) / 22 % 1.0
        P = [(x0 + 1, 192, x0 + 4, FFT - 4), (x0 + 25, 192, x0 + 28, FFT - 4), (x0 + 1, 192, x0 + 28, 195), (x0 + 1, 218, x0 + 28, 221), (x0 + 1, FFT - 7, x0 + 28, FFT - 4)]
        dg = br & (((np.abs(fx - (ys - 195) / 23) < .075) | (np.abs(1 - fx - (ys - 195) / 23) < .075)) & (ys > 195) & (ys < 218) | ((np.abs(fx - (ys - 221) / 22) < .075) | (np.abs(1 - fx - (ys - 221) / 22) < .075)) & (ys > 221) & (ys < FFT - 7))
        c.on(dg, CRM[2 - s_ * 1 + (s_ == 0)])
        for (xa, ya, xb, yb) in P:
            c.r(xa, ya, xb, yb, CRM[3 - s_])
            c.r(xa, yb, xb, yb, CRM[1]) if yb - ya < 5 else c.r(xb, ya, xb, yb, CRM[1])
            c.r(xa, ya, xb, ya, CRM[4 - s_]) if yb - ya < 5 else c.r(xa, ya, xa, yb, CRM[4 - s_])
        c.on(edge(rect(w, h, x0, 191, x0 + 29, FFT - 3)), OUT)
        for z in (x0 + 5, x0 + 23):
            c.box(z, 186, z + 3, 194, IRN[3])
    # ---- the window
    x0, x1 = 200, 238
    c.box(x0 - 4, 190, x1 + 4, 226, CRM[2])
    c.r(x0 - 3, 191, x1 + 3, 191, CRM[3])
    c.r(x0 - 3, 191, x0 - 3, 225, CRM[3])
    c.r(x0 - 1, 193, x1 + 1, 224, OUT)
    gl = rect(w, h, x0, 194, x1, 223)
    c.on(gl, GLS[0] if not lit_ else DIM[1])
    if lit_:
        c.on(gl & (np.hypot(xs - 200, (ys - 204) * 1.3) < 26), DIM[2])
    for i, y in enumerate((203, 213)):                                                                      # seed, in packets
        c.r(x0, y + 7, x1, y + 7, OAK[2])
        for j, x in enumerate(range(x0 + 1, x1 - 3, 6)):
            K = ('#a83c34', '#c08a34', '#5c7a44', '#507a76', '#8f5a78')[(i * 2 + j * 3) % 5]
            if lit_:
                K = M(K, DIM[0], .45)
            c.r(x, y, x + 4, y + 6, CRM[3] if not lit_ else DIM[3 - (j > 2)], gl)
            c.r(x + 1, y + 2, x + 3, y + 4, K, gl)
            c.r(x, y, x + 4, y, CRM[1] if not lit_ else DIM[1], gl)
    if not lit_:
        c.on(gl & (np.abs(xs + ys * .8 - 372) < 2.6) & (ys < 211), GLS[2])
        c.on(gl & (np.abs(xs + ys * .8 - 380) < 1.0) & (ys < 208), GLS[3])
    c.r(219, 194, 219, 223, CRM[2])
    c.r(220, 194, 220, 223, CRM[1])
    c.r(x0, 201, x1, 201, CRM[2])
    c.box(x0 - 6, 226, x1 + 6, 230, CRM[2])
    c.r(x0 - 5, 227, x1 + 5, 227, CRM[3])
    # ---- the loading boards at the other end, and what came in this morning
    c.box(20, 232, 78, FFT, DCK[2])
    for x in range(21, 78, 8):
        c.r(x, 238, x + 6, FFT - 1, DCK[2])
        c.r(x, 238, x, FFT - 1, DCK[3])
        c.r(x + 7, 238, x + 7, FFT - 1, DCK[0])
    c.r(19, 230, 79, 236, DCK[4])
    c.r(19, 230, 79, 231, DCK[5])
    c.r(19, 236, 79, 236, DCK[1])
    for x in range(30, 78, 13):
        c.r(x, 231, x, 235, DCK[2])
    c.on(edge(rect(w, h, 19, 230, 79, 237)), OUT)
    for (x, y, sd) in ((43, 226, 0), (62, 227, 1), (47, 217, 2), (64, 218, 0), (55, 208, 1)):
        c.over(_flat(w, h, x, y, sd))
    return c


def _flat(w, h, x, y, sd):
    """one full sack laid flat: a pillow, its corners tied off, its middle in the light"""
    t = Cv(w, h)
    ys, xs = grid(w, h)
    S_ = ['#4e3b36', '#7d6350', '#a88b6b', '#cbb08a', '#e4d0aa', '#f3e6c8']
    q = np.abs((xs - x) / 12.5) ** 3.2 + np.abs((ys - y) / 5.6) ** 2.6
    m = q <= 1
    f = (xs - x) / 13 * .5 + (ys - y) / 5.6
    t.on(m, S_[3])
    t.on(m & (f < -.35), S_[4])
    t.on(m & (f < -.80), S_[5])
    t.on(m & (f > .45), S_[2])
    t.on(m & (f > .95), S_[1])
    if sd != 1:
        t.r(x - 6, y - 1, x + 4, y - 1, RED[2])
        t.r(x - 4, y + 1, x + 2, y + 1, RED[2])
    else:
        t.r(x - 5, y, x + 5, y, '#5c7030')
    t.grid(x - 14, y - 2, "ab\nbb\n.b", {'a': S_[4], 'b': S_[3]})
    t.grid(x + 12, y - 1, "bb\nbc\nc.", {'b': S_[2], 'c': S_[1]})
    W.ring_out(t)
    return t


def _shop(c, k, xs, ys, lit_):
    """what you can see of the shop over its gate: a lamp, shelves, sacks stood in a row, and a hen on the counter"""
    K = DRK if not lit_ else [DIM[0], DIM[1], DIM[2], DIM[3], DIM[4]]
    c.on(k, K[1])
    c.on(k & (np.hypot((xs - 136) / 24, (ys - 208) / 20) < 1), K[2])
    c.on(k & (np.hypot((xs - 136) / 15, (ys - 206) / 13) < 1), K[3])
    for y in (203, 212):
        c.r(116, y, 126, y, OAK[3] if not lit_ else OAK[4], k)
        for x in (117, 121, 124):
            c.r(x, y - 5, x + 2, y - 1, ('#7a3430', '#8c7440', '#4a645c')[(x + y) % 3], k)
    c.r(136, 193, 136, 197, OUT, k)
    c.grid(131, 197, "...ooooo...\n..oggggdo..\n.ogggggddo.\nooooooooooo\n..vwwwwwv..\n...vwwwv...", {'o': OUT, 'g': T.GRN[4], 'd': T.GRN[2], 'w': '#fff6d0', 'v': LIT[3]}, k)
    c.r(130, 219, 156, 226, OAK[3], k)                                                                      # the counter
    c.r(130, 219, 156, 219, OAK[5], k)
    c.r(130, 221, 156, 226, OAK[2], k)
    c.r(129, 219, 129, 226, OUT, k)
    if not lit_:
        c.grid(138, 207, """
....rr.........
...orro.....o..
...oeeo....oeo.
..yoekeo..oeeo.
...oreeo.oeedo.
....oeeeoeeddo.
....oeeeeeeddo.
....oeeddeeddo.
.....oeeddddo..
......odddoo...
.......y.y.....
......yy.yy....
""", {'o': OUT, 'r': RED[3], 'e': '#d9a05c', 'd': '#a8683a', 'k': OUT, 'y': BRS[2]}, k)
    else:
        c.grid(144, 212, ".aa.\nabba\nabba\nabba\n.aa.", {'a': IRN[3], 'b': '#fff0b4'}, k)
    for x in (116, 123):
        c.grid(x, 215, ".cc..c\n..cc..\n.bbbb.\nbccbba\nbcbbba\nbcbbba\nbcbbba\nbbbbba\nbbbbba\nbbbbba\nbbbbba", {'a': '#7d6350', 'b': '#a88b6b', 'c': '#cbb08a'}, k)


def feedcart(full=True):
    """Ezra's handcart. One wheel has opinions. full: the two sacks that are paid for. Canvas 78 x 66, foot 60"""
    w, h, G = 78, 66, 60
    c = Cv(w, h)
    ys, xs = grid(w, h)
    for q in range(34):                                                                                 # the shafts, down on the ground in front
        x, y = 48 + q * .82, G - 19 + q * .42
        c.r(int(x), int(y), int(x) + 1, int(y) + 2, OAK[3])
        c.px(int(x), int(y), OAK[5])
    c.r(74, G - 6, 76, G - 3, OAK[4])
    c.r(62, G - 11, 63, G, OAK[2])                                                                        # its prop
    if full:
        s = Cv(w, h)
        for (x, t_) in ((17, 0), (38, 1)):
            p = Cv(w, h)
            S_ = ['#4e3b36', '#7d6350', '#a88b6b', '#cbb08a', '#e4d0aa', '#f3e6c8']
            ht, hw, y = 36, 13, G - 17
            uu = (y - ys) / ht
            prof = np.interp(uu, [0, .05, .22, .5, .68, .76, .80, .88, 1.0], [.84, .96, 1.0, .92, .62, .30, .28, .46, .52])
            qx = (xs - x - (t_ * 2 - 1) * uu * 1.5) / (hw * prof)
            m = (np.abs(qx) <= 1) & (uu >= 0) & (uu <= 1) & ~((uu > .92) & (np.abs(qx) < .28))
            f = qx * .9 - (uu - .45) * .55
            p.on(m, S_[3])
            p.on(m & (f < -.42), S_[4])
            p.on(m & (f < -.95), S_[5])
            p.on(m & (f > .22), S_[2])
            p.on(m & (f > .72), S_[1])
            for (a, b_, z) in ((-.45, .30, 2), (.10, -.25, 2), (.52, .12, 1)):
                p.on(m & (np.abs(qx - a - b_ * (.7 - uu)) < .055) & (uu > .46) & (uu < .72), S_[z])
            p.on(m & (uu > .735) & (uu < .80), '#6e4a34')
            W.ring_out(p)
            s.over(p)
        c.over(s)
        c.box(9, G - 32, 45, G - 21, CRM[3])                                                                 # one label round the pair of them
        c.r(10, G - 31, 44, G - 31, CRM[4])
        c.r(10, G - 22, 44, G - 22, CRM[1])
        word(c, 27 - width('HOLLOW') // 2, G - 30, 'HOLLOW', RED[1])
    c.box(4, G - 19, 52, G - 12, OAK[3])                                                                    # the bed
    c.r(5, G - 18, 51, G - 18, OAK[5])
    c.r(5, G - 13, 51, G - 13, OAK[1])
    for x in (6, 27, 48):
        c.box(x, G - 23 + (x == 27) * 3, x + 3, G - 12, OAK[4])
        c.r(x + 2, G - 21, x + 2, G - 13, OAK[2])
    W.ring_out(c)
    for (cx, tilt, k) in ((40, .10, 1), (18, -.22, 0)):                                                       # two wheels: a true one behind, and this
        t = Cv(w, h)
        X, Y_ = (xs - cx), (ys - G + 11)
        X = X - Y_ * tilt
        r = np.hypot(X / (.86 if not k else .95), Y_)
        ring = (r <= 11) & (r > 7.6)
        t.on(ring, OAK[4 - k])
        t.on(ring & (r > 9.6), IRN[2])
        t.on(ring & (r > 9.6) & (X + Y_ < -5), IRN[4])
        t.on(ring & (r <= 9.6) & (X + Y_ < -3), OAK[5 - k])
        for q in range(4):
            a = q * np.pi / 3 + .5
            sp = (np.abs(X * np.sin(a) - Y_ * np.cos(a)) < .8) & (r <= 8.4)
            if q < 3:
                t.on(sp & ((Y_ < 0) | (q != 1) | (k == 1)), OAK[4 - k])                                              # a spoke short
        t.on(r <= 2.6, IRN[2])
        t.on(r <= 1.4, IRN[4])
        W.ring_out(t)
        c.over(t)
    return c


def bales(v=0):
    """hay, squared and tied. 0: three; 1: one, with a bite out of it. Canvas 70 x 50, foot 44"""
    w, h, G = 70, 50, 44
    c = Cv(w, h)
    for (x, y, sd) in (((4, G, 1), (35, G - 1, 2), (18, G - 17, 3)) if v == 0 else ((18, G, 4),)):
        t = Cv(w, h)
        ys, xs = grid(w, h)
        f = rect(w, h, x, y - 14, x + 30, y)
        p = poly(w, h, [(x, y - 14), (x + 5, y - 20), (x + 33, y - 20), (x + 30, y - 14)])
        e = poly(w, h, [(x + 30, y - 14), (x + 33, y - 20), (x + 33, y - 6), (x + 30, y)])
        rng = np.random.default_rng(90 + sd)
        t.on(f, HAY[2])
        t.on(p, HAY[4])
        t.on(e, HAY[1])
        for _ in range(110):                                                                             # straw, each stroke its own way
            a, b_, L = int(rng.integers(x, x + 30)), int(rng.integers(y - 13, y + 1)), int(rng.integers(2, 6))
            s_, k_ = rng.uniform(-.35, .35), HAY[int(rng.choice([1, 3, 3, 1, 4]))]
            for q in range(L):
                t.px(a + q, int(b_ + s_ * q), k_, f)
        for _ in range(26):
            a, b_, L = int(rng.integers(x + 2, x + 30)), int(rng.integers(y - 20, y - 14)), int(rng.integers(3, 7))
            t.r(a, b_, a + L, b_, HAY[3], p)
        t.r(x, y - 14, x + 30, y - 14, HAY[4], f)
        t.r(x, y - 1, x + 30, y, HAY[1], f)
        for q in (8, 21):
            t.r(x + q, y - 14, x + q, y, '#7a4a34')
            t.r(x + q + 1, y - 14, x + q + 1, y, HAY[1])
            for z in range(6):
                t.px(x + q + z * 5 // 6, y - 14 - z, '#7a4a34')
        W.ring_out(t)
        for _ in range(3):                                                                                # ends that wouldn't be tucked in
            a, s_ = int(rng.integers(x, x + 30)), rng.uniform(-.8, .8)
            for q in range(3):
                t.px(int(a + s_ * q), y - 20 - q + (3 if q == 0 else 1), HAY[3 if q else 2])
        c.over(t)
    rng = np.random.default_rng(97 + v)
    for _ in range(26):
        a, b_ = int(rng.integers(3, w - 8)), int(rng.integers(G, G + 4))
        c.r(a, b_, a + int(rng.integers(2, 5)), b_, HAY[int(rng.integers(1, 4))])
    return c


def dogbed(full=True):
    """by Bell's door: an old quilt rolled round and sewn for a dog, the shape of him worn in it, and his bowl, full since the funeral. Canvas 60 x 28, foot 23"""
    w, h, G = 60, 28, 23
    c = Cv(w, h)
    ys, xs = grid(w, h)
    K = ['#32191f', '#5c282c', '#863a36', '#a85043', '#c66f58']
    a_ = np.arctan2((ys - 14) * 1.9, xs - 20)
    r = np.hypot(xs - 20, (ys - 14) * 1.9)
    o = (r < 17.4 + .8 * np.sin(a_ * 6 + .6)) & (ys <= G)
    i_ = np.hypot(xs - 20, (ys - 12.4) * 2.2) < 10.6
    c.on(o, K[2])
    c.on(o & (ys < 9 - (xs - 20) * .10), K[4])                                                               # the roll, round: its top to the light, its front turned from it
    c.on(o & (ys >= 9 - (xs - 20) * .10) & (ys < 17 - (xs - 20) * .10), K[3])
    c.on(o & (ys > 20 - (xs - 20) * .06), K[1])
    c.on(o & (np.abs(np.sin(a_ * 5 + .6)) < .16) & ~i_, K[1])                                               # its check: dark bands over the roll and a pale thread round it
    c.on(o & (np.abs(r - 13.9) < .5) & ~i_, CRM[2])
    c.on(i_, CRM[2])                                                                                    # lined with fleece, flat where he lies
    c.on(i_ & (ys < 11), CRM[1])
    c.on(i_ & (ys < 9), CRM[0])
    c.on(i_ & (ys > 14), CRM[3])
    for (x, y) in ((16, 14), (23, 13), (26, 14), (19, 15)):
        c.px(x, y, '#8a5a3a')
    W.ring_out(c)
    t = Cv(w, h)
    b = poly(w, h, [(41, 17), (57, 17), (54, G), (44, G)])
    t.on(b, IRN[3])
    t.r(41, 17, 46, G, IRN[4], b)
    t.r(53, 17, 57, G, IRN[2], b)
    t.on(T.ell(w, h, 49, 17, 7.6, 2.4), IRN[4])
    t.on(T.ell(w, h, 49, 17, 6.4, 1.6), IRN[1])
    if full:
        k = T.ell(w, h, 49, 15.8, 5.8, 2.6)
        t.on(k, '#7a4a30')
        t.on(k & (nz(w, h, 2, 9) > .05), '#a8703f')
        t.on(k & (nz(w, h, 2, 9) > .4), '#c8925a')
    W.ring_out(t)
    c.over(t)
    return c


def trough():
    """a stone trough, filled to the lip. Canvas 66 x 34, foot 29"""
    w, h, G = 66, 34, 29
    c = Cv(w, h)
    ys, xs = grid(w, h)
    f = rect(w, h, 4, 14, 60, G)
    c.on(f, STN[3])
    n = nz(w, h, 8, 21) + .5 * nz(w, h, 3, 22)
    c.on(f & (n > .2), M(STN[3], STN[4], .6))
    c.on(f & (n < -.3), STN[2])
    c.on(f & (xs > 48), STN[2])
    c.r(4, 14, 60, 15, STN[5])
    c.r(4, 15, 4, G, STN[4])
    c.on(f & (ys > G - 6 + n * 3), M(STN[1], MOS[1], .6))
    p = poly(w, h, [(4, 14), (8, 5), (62, 5), (60, 14)])
    c.on(p, STN[4])
    c.on(p & (ys < 7), STN[5])
    q = poly(w, h, [(9, 13), (12, 7), (57, 7), (56, 13)])
    c.on(q, GLS[1])
    c.on(q & (ys < 9), GLS[0])
    c.on(q & (ys > 10) & (xs < 34) & (xs > 14), GLS[3])
    c.r(38, 11, 48, 11, GLS[2])
    c.r(20, 12, 24, 12, GLS[4])
    c.grid(46, 10, "b.aab\n.abb.\nb.b..", {'a': '#a8743a', 'b': '#74492c'})                                       # one leaf, brown
    c.r(16, 11, 26, 11, GLS[4])
    W.ring_out(c)
    sod(c, G, 61, 5, 58, tall=.8)
    return c
