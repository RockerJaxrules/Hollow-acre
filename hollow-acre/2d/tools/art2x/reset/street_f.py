"""street_f.py: Main Street's pixels, ROUND 1: the houses either side of Coyle's. Agnes Abernathy's house to the west, its porch light on for
thirty years, and June Pruitt's post office to the east, with the letters that can't leave.

1 art px = 1 game px, 32 px a pace. One warm outline on what stands, none on the ground; light from the upper left. Every shape is typed
here. FORM FIRST: each house has one plane turned to the light and one turned from it before it has any detail: a gable that comes
toward us, the left of its roof lit, the right of it in shade.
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

Cv, M, OUT, poly, edge = Y.Cv, Y.M, Y.OUT, Y.poly, Y.edge
nz, grid, sod, rect, word, width = T.nz, T.grid, T.sod, T.rect, T.word, T.width
STN, IRN, MOS, BRS, OAK, CLB, CRM, GLS, LIT, RED, PUM, DCK, BRK = T.STN, T.IRN, T.MOS, T.BRS, T.OAK, T.CLB, T.CRM, T.GLS, T.LIT, T.RED, T.PUM, T.DCK, T.BRK
PLM = ['#291c2e', '#43303f', '#634656', '#83606c', '#a27f82', '#c2a19d']               # Agnes's shingles: plum, gone dusty
HNT = ['#22383f', '#3a5d66', '#5d8890', '#8db4b5', '#c0d9d3']                          # her door: the blue that keeps the dead from coming in
YLW = ['#4a3024', '#70502c', '#9a7236', '#bf9348', '#d8b064', '#ecd094']               # the post office's boards
BLU = ['#1b2236', '#2b3a58', '#40597e', '#6381a2', '#9ab4c6']                          # and its paint
SLT = ['#24232e', '#393a47', '#525461', '#6e717c', '#8f9196', '#b0afad']               # its slates
T.LET.update({'F': "bbbb\nb...\nb...\nbbb.\nb...\nb...\nb...", 'I': "bbb\n.b.\n.b.\n.b.\n.b.\n.b.\nbbb"})


def boards(c, k, R, seed, step=6, base=3):
    """clapboard: each board lit along its top, dark under its foot; a few newer or greyer than the rest. Quiet at 1x"""
    ys, xs = np.nonzero(k)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    rng = np.random.default_rng(seed)
    for i, y in enumerate(range(y0, y1 + 1, step)):
        c.r(x0, y, x1, y + step - 1, R[base], k)
        for j in range(max(1, (x1 - x0) // 46)):
            a = int(x0 + rng.uniform(0, x1 - x0))
            L = int(rng.integers(8, 22))
            c.r(a, y + 1, a + L, y + step - 2, M(R[base], R[base - 1 if (i + j) % 2 else base + 1], .4), k)
        c.r(x0, y, x1, y, R[base + 1], k)
        c.r(x0, y + step - 1, x1, y + step - 1, R[base - 1], k)
        a = int(x0 + rng.uniform(0, x1 - x0))
        c.r(a, y + 1, a, y + step - 2, R[base - 1], k)


def slope(d, half, fall):
    """how far a roof has come down at d from its ridge: steep at the top, easing out over the eave"""
    t = d / half
    return fall * (1.18 * t - .18 * t * t)


CALM = 1.0                                  # how many shingles go their own way: town2_f.py asks for few


def gable_roof(c, ax, ay, half, fall, deep, R, seed, tl=4, tr=1, step=7, worn=.5):
    """a roof seen from its gable end: the ridge runs away from us, up the picture; one slope is turned to the light, the other from it. Its courses lie
    along the ridge, so they stand upright here. Every shingle is its own: its butt a px or two long or short, its joint never in line with the next course's,
    bleached in patches where the sun lies, slipped or gone here and there. Laid from the eave up, as a roofer does. (ax, ay): the front of the ridge"""
    ys, xs = grid(c.w, c.h)
    d = np.abs(xs - ax)
    u = np.floor(ay + slope(d, half, fall) - ys)                                                    # how far back from the front edge
    m = (d <= half) & (u >= 0) & (u <= deep)
    rng = np.random.default_rng(seed)
    n = nz(c.w, c.h, 22, seed) + .5 * nz(c.w, c.h, 9, seed + 1)
    for s_ in (-1, 1):
        k = m & ((xs < ax) if s_ < 0 else (xs >= ax))
        t0 = tl if s_ < 0 else tr
        c.on(k, R[max(0, t0 - 2)])
        E = [0]
        while E[-1] < half:
            E.append(E[-1] + step + (-1, 0, 1, 0)[len(E) % 4])
        for q in range(len(E) - 2, -1, -1):
            d0, d1 = E[q], E[q + 1]
            u0 = -int(rng.integers(0, 8))
            while u0 <= deep:
                L = int(rng.choice([5, 6, 7, 8, 10]))
                o = int(rng.choice([-1, 0, 0, 1, 2]))
                a = k & (u >= u0) & (u < u0 + L)
                b = a & (d >= d0) & (d < d1 + o)
                if b.any():
                    v = float(n[b].mean())
                    f = (d0 + d1) / 2 / half
                    t = t0 + (v > .20) - (v < -.24) - (f > .72) * (s_ < 0) + (f > .62) * (s_ > 0) * (v > -.05) + (rng.random() < .08 * CALM) - (rng.random() < .12 * CALM)
                    t = int(np.clip(t, 0, 5))
                    gone = rng.random() < .025 * worn * 2 and 0 < q < len(E) - 2
                    c.on(b, R[t] if not gone else R[0])
                    if s_ < 0 and v > .30:                                                                  # bleached along its upper edge
                        c.on(b & (d < d0 + 3), M(R[t], R[min(5, t + 1)], .55))
                    c.on(b & (u == u0), R[max(0, t - 1)])
                    c.on(b & (np.floor(d) == d1 + o - 1) & (u > u0), R[max(0, t - 2)])
                u0 += L
        c.on(k & (np.floor(d) == 1), R[min(5, t0 + 1)])
    c.on(m & (d < 1), R[5])
    c.on(m & (xs == ax + 2), R[max(0, tr - 1)])
    return m


def rakes(c, ax, ay, half, fall, wd, R, sh):
    """the two boards along the front of a gable, and the line of roof over them"""
    ys, xs = grid(c.w, c.h)
    r0 = np.floor(ay + slope(np.abs(xs - ax), half, fall))
    for s_ in (-1, 1):
        k = (np.abs(xs - ax) <= half) & ((xs < ax) if s_ < 0 else (xs >= ax))
        c.on(k & (ys >= r0) & (ys < r0 + 2), sh[5 if s_ < 0 else 2])
        c.on(k & (ys == r0 + 2), OUT)
        c.on(k & (ys > r0 + 2) & (ys <= r0 + 2 + wd), R[3 if s_ < 0 else 1])
        c.on(k & (ys == r0 + 3), R[4 if s_ < 0 else 2])
        c.on(k & (ys == r0 + 3 + wd), OUT)


DIM = ['#4a2f34', '#6e4336', '#94603e', '#bd8448', '#dcae68']                          # a room with its lamp turned down


def pane(c, x0, y0, x1, y1, lit_, hue=1):
    """glass: the dark of the room, or its light turned low"""
    g = rect(c.w, c.h, x0, y0, x1, y1)
    if lit_:
        c.on(g, DIM[2])
        c.r(x0, y0, x1, y0 + 4, DIM[1], g)
    else:
        c.on(g, GLS[hue])
        c.r(x0, y0, x1, y0 + 1, GLS[0], g)
        w = x1 - x0 + 1
        for y in range(y0, y1 + 1):
            X = x0 + int(w * .8) - (y - y0)
            c.r(X, y, X + max(1, w // 6), y, GLS[2], g & rect(c.w, c.h, x0, y0, x1, y0 + int((y1 - y0) * .72)))
    return g


def under(c, foot, x0, x1):
    """the dark where a wall meets the ground: earth, damp, no light"""
    ys, xs = grid(c.w, c.h)
    n = nz(c.w, c.h, 5, x0) * 3
    k = (xs >= x0) & (xs <= x1) & (ys > foot - 3 + n) & (ys <= foot + 1)
    c.on(k, '#33301f')
    c.on(k & (ys > foot), '#4a4a2a')


def shrub(c, cx, foot, rx, hi, seed, R=MOS):
    """something growing against the wall and over it: sprig on sprig, its upper left in the sun, its foot in its own shade"""
    rng = np.random.default_rng(300 + seed)
    ys, xs = grid(c.w, c.h)
    t = Cv(c.w, c.h)
    P = [(rng.uniform(-1, 1), rng.uniform(0, 1)) for _ in range(int(rx * hi / 5))]
    for (a, b) in sorted(P, key=lambda q: -q[1]):
        if abs(a) > np.sqrt(max(0, 1 - b * b)) + .12:
            continue
        x, y = int(cx + a * rx) - 3, int(foot - b * hi) - 4
        f = a * .8 - b * .9 + .25
        i = 0 if f > .55 else 1 if f > -.2 else 2
        q = Cv(c.w, c.h)
        q.grid(x, y, (".cc.b..\nccbbba.\n.bbaba.\n..aa...", "..c....\n.cdcb..\ncbbbba.\n.aaba..", ".dc..\ncbbba\n.aba.")[int(rng.integers(0, 3))], {'a': R[max(0, i - 1)], 'b': R[i], 'c': R[min(3, i + 1)], 'd': R[min(3, i + 1)]})
        e = ndi.binary_dilation(q.m, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)) & ~q.m & t.m
        t.on(e & (ys > y + 2), M(R[0], OUT, .45))
        t.over(q)
    t.a[foot + 1:] = 0
    W.ring_out(t)
    c.over(t)


AW, AH, ADX, AFT = 252, 252, 140, 236                                                         # Agnes's: her door's middle is x 140, and that is the house's foot point


def agnes(lit_=False, lamp=True):
    """her house, its colours thinned the same way whatever is burning"""
    c = _agnes(lit_, lamp)
    under(c, AFT, 100, 118)
    under(c, AFT, 162, 244)
    shrub(c, 105, AFT, 9, 13, 5)
    shrub(c, 241, AFT + 1, 8, 15, 6)
    shrub(c, 172, AFT + 2, 9, 8, 7)
    ref = Cv(AW * 2, AH)                                                                               # counted over the day's and the night's together
    ref.a[:, :AW], ref.a[:, AW:] = _agnes(False, True).a, _agnes(True, True).a
    Y.tidy(ref, [c], 8.0)
    sod(c, AFT, 93, 100, 116, tall=.7)
    sod(c, AFT, 94, 166, 243, tall=.6)
    return c


def burns():
    """the parts of Agnes's house that give light: the porch lamp and the panes, not the wall they fall on"""
    return rect(AW, AH, 189, 160, 203, 172) | rect(AW, AH, 56, 104, 76, 132) | rect(AW, AH, 32, 160, 100, 203) | rect(AW, AH, 131, 166, 149, 182) | rect(AW, AH, 170, 163, 190, 195)


def burns_post():
    """and of the post office: the boxes under their lamp, the door's glass, the lamp on its bracket"""
    return rect(PW, PH, 36, 134, 72, 167) | rect(PW, PH, 98, 139, 133, 147) | rect(PW, PH, 105, 157, 126, 175) | rect(PW, PH, 144, 141, 153, 151)


def _agnes(lit_, lamp):
    """a white house with a gable to the street, a bay under it, and a porch along its wing. The porch light burns at every hour. Upstairs a child's window,
    a paper star in it"""
    w, h = AW, AH
    c = Cv(w, h)
    ys, xs = grid(w, h)
    # ---- the wing, set back: wall, roof
    wall = rect(w, h, 108, 112, 241, 212)
    boards(c, wall, CLB, 21)
    boards(c, wall & (ys >= 148), CLB, 22, base=2)                                                  # under the porch it is always shade, deepest up under its roof
    Y.drop(c, wall & (ys >= 148) & (ys < 186), [CLB], 1)
    k = rect(w, h, 100, 64, 243, 116)
    v = np.where(k, ys - 64, 0)

    def tone(x, ci):
        return np.clip(3 - (x > 214 - ci * 2) + .5 * (np.sin(x * .07 + ci) > .8) + .4, 0, 4)
    Y.shakes(c, k, v, tone, PLM[:5], (9, 8, 10, 7, 11, 8), (6, 7, 7, 8, 8, 8, 9), 3)
    Y.drop(c, poly(w, h, [(100, 60), (166, 60), (138, 117), (100, 117)]) & k, [PLM[:5]], 1)                        # the gable's shade lies across this end of it, on a slant
    c.r(100, 64, 243, 65, PLM[5])
    c.r(100, 66, 243, 66, PLM[4])
    c.r(100, 67, 243, 67, PLM[1])
    c.box(108, 117, 244, 122, CRM[2])                                                                  # its gutter
    c.r(109, 118, 243, 118, CRM[4])
    c.r(109, 121, 243, 121, CRM[1])
    Y.drop(c, wall & (ys > 122) & (ys < 127), [CLB], 1)
    # ---- the chimney: a stone one, round-shouldered with age
    ch = Cv(w, h)
    q = rect(w, h, 200, 30, 219, 84)
    ch.on(q, STN[3])
    for i, y in enumerate(range(30, 85, 6)):
        x = 200 - (i * 5) % 9
        while x < 220:
            L = (8, 10, 7, 9)[(i + x) % 4]
            ch.r(x, y, x + L - 1, y + 5, STN[(4, 3, 4, 3, 5)[(i * 3 + x) % 5]], q)
            ch.r(x + L - 1, y, x + L - 1, y + 5, STN[1], q)
            ch.r(x, y, x + L - 2, y, STN[5], q)
            x += L
        ch.r(200, y + 5, 219, y + 5, STN[1], q)
    Y.drop(ch, q & (xs > 211), [STN], 1)
    Y.drop(ch, q & (xs > 216), [STN], 1)
    W.ring_out(ch)
    ch.box(197, 24, 222, 31, STN[4])
    ch.r(198, 25, 221, 25, STN[5])
    ch.r(198, 30, 221, 30, STN[2])
    ch.r(212, 26, 221, 29, STN[3])
    ch.r(203, 26, 216, 27, '#1b1620')
    c.on(poly(w, h, [(221, 72), (231, 82), (231, 98), (221, 90)]) & k, PLM[1])
    c.over(ch)
    c.r(198, 85, 221, 86, STN[1])
    # ---- the gable that comes forward: its walls
    wl = poly(w, h, [(20, 230), (20, 104), (66, 60), (112, 104), (112, 230)])
    g = Cv(w, h)
    boards(g, wl & (ys >= 92), CLB, 23)
    fs = wl & (ys < 92)                                                                           # fish-scale shingles in the peak
    g.on(fs, PLM[3])
    for i, y in enumerate(range(56, 94, 5)):
        for x in range(16 + (i % 2) * 4, 116, 8):
            g.grid(x, y, "bbbbbbbd\nbbbbbbbd\nbbbbbbbd\ndbbbbbda\nadddddaa", {'a': PLM[2], 'b': PLM[4] if (x * 3 + i * 5) % 11 else PLM[5], 'd': PLM[2]}, fs)
    g.box(18, 91, 114, 95, CRM[3])
    g.r(19, 92, 113, 92, CRM[4])
    g.r(19, 94, 113, 94, CRM[1])
    g.a[~wl] = 0
    sh = wl & (ys < 60 + np.abs(xs - 66) * .957 + 14)                                               # the roof stands out a foot, and shades the wall
    Y.drop(g, sh, [CLB, PLM, CRM], 1)
    Y.drop(g, wl & (xs > 96), [CLB], 1)                                                             # the end away from the light
    for (x0, x1, a, b) in ((20, 24, 4, 3), (108, 112, 2, 1)):                                         # corner boards
        g.r(x0, 104, x1, 224, CRM[a - 1], wl)
        g.r(x0, 104, x0, 224, CRM[a], wl)
        g.r(x1, 104, x1, 224, CRM[b - 1], wl)
    g.r(20, 223, 112, 230, STN[3], wl)                                                               # its stone foot
    for q, x in enumerate(range(20, 113, 16)):
        g.r(x, 223, x + 14, 223, STN[5], wl)
        g.r(x + 15, 223, x + 15, 230, STN[1], wl)
    Y.drop(g, rect(w, h, 78, 223, 112, 230), [STN], 1)
    g.r(20, 222, 112, 222, OUT, wl)
    W.ring_out(g)
    c.over(g)
    m = gable_roof(c, 66, 52, 56, 53.5, 44, PLM, 31)
    c.on(edge(m) & (ys < 52 + slope(np.abs(xs - 66), 56, 53.5) - 1), OUT)
    rakes(c, 66, 52, 56, 53.5, 5, CRM, PLM)
    c.box(62, 62, 70, 76, CRM[3])                                                                    # the king post in the peak
    c.r(63, 63, 63, 75, CRM[4])
    c.r(69, 63, 69, 75, CRM[1])
    # ---- Ruth's window
    x0, y0, x1, y1 = 56, 104, 76, 132
    c.box(x0 - 5, y0 - 5, x1 + 5, y1 + 2, CRM[3])
    c.r(x0 - 4, y0 - 4, x1 + 4, y0 - 3, CRM[4])
    c.r(x1 + 3, y0 - 2, x1 + 4, y1 + 1, CRM[1])
    c.r(x0 - 1, y0 - 1, x1 + 1, y1 + 1, OUT)
    gl = pane(c, x0, y0, x1, y1, False, 1)
    if lit_:                                                                                       # a night light, low down in the room
        c.on(gl, '#33263a')
        c.on(gl & (np.hypot((xs - 66) / 11, (ys - 133) / 17) < 1), '#5a3a3c')
        c.on(gl & (np.hypot((xs - 66) / 7, (ys - 133) / 8) < 1), '#7e4e3a')
    for y in range(y0, y1 + 1):                                                                       # curtains with a child's pink left in them
        d = int(6 - 4 * np.sin(min(1, (y - y0) / 18) * np.pi / 2)) + (1 if y > y0 + 20 else 0)
        c.r(x0, y, x0 + d, y, '#c98d8c' if not lit_ else '#62404a')
        c.px(x0 + d, y, '#93606a' if not lit_ else '#43303f')
        c.r(x1 - d, y, x1, y, '#a87078' if not lit_ else '#4e3440')
    c.r(x0, y0 + 14, x1, y0 + 15, CRM[3])
    c.r(x0, y0 + 15, x1, y0 + 15, CRM[1])
    c.grid(61, y0 + 1, """
.....s.....
.....s.....
.....y.....
....yyy....
yyyyyyyyyyy
.yyyyyyyyo.
..yyyyyyo..
..yyyyyyy..
.yyyo.oyyy.
.yo.....oo.
""", {'s': CRM[1], 'y': '#b9a47c' if not lit_ else '#74523e', 'o': '#8f7c5c' if not lit_ else '#5a3c34'})
    c.box(x0 - 7, y1 + 2, x1 + 7, y1 + 6, CRM[3])
    c.r(x0 - 6, y1 + 3, x1 + 6, y1 + 3, CRM[4])
    c.r(x0 - 6, y1 + 5, x1 + 6, y1 + 5, CRM[1])
    # ---- the bay: three faces, one to the light, one to us, one away
    X = (32, 46, 86, 100)
    b = Cv(w, h)
    L_, C_, R_ = poly(w, h, [(X[0], 158), (X[1], 162), (X[1], 236), (X[0], 229)]), rect(w, h, X[1], 162, X[2], 236), poly(w, h, [(X[2], 162), (X[3], 158), (X[3], 229), (X[2], 236)])
    for (k_, i) in ((L_, 4), (C_, 3), (R_, 2)):
        b.on(k_, CLB[i])
    low = np.where(xs < X[1], (xs - X[1]) * .5, np.where(xs > X[2], (X[2] - xs) * .5, 0))                # how much higher the ground line is on the two slanting faces
    yy = ys - low
    b.on((L_ | R_ | C_) & (yy >= 228), STN[3])
    b.on(R_ & (yy >= 228), STN[1])
    b.on(L_ & (yy >= 228), STN[4])
    b.on((L_ | R_ | C_) & (np.floor(yy) == 227), OUT)
    for (k_, i) in ((L_, 4), (C_, 3), (R_, 2)):                                                       # the panels under the glass
        p = k_ & (yy >= 206) & (yy < 227)
        b.on(p, CLB[i])
        b.on(k_ & (np.floor(yy) == 205), OUT)
        b.on(k_ & (yy >= 202) & (yy < 205), CRM[min(4, i)])
        b.on(k_ & (np.floor(yy) == 204), CRM[i - 1])
    for x in (50, 69):
        b.r(x, 210, x + 14, 222, CLB[2])
        b.r(x, 210, x + 14, 210, CLB[1])
        b.r(x, 210, x, 222, CLB[1])
        b.r(x, 222, x + 14, 222, CLB[5])
    for (a, z) in ((50, 65), (68, 83)):                                                               # two sashes to the front
        b.r(a - 1, 167, z + 1, 201, OUT)
        gl = pane(b, a, 168, z, 200, lit_)
        for y in range(168, 201):                                                                   # lace, to the sill on one side of each
            d = 4 if y < 192 else 3
            (b.r(a, y, a + d, y, CRM[4] if not lit_ else DIM[4]), b.px(a + d, y, CRM[2] if not lit_ else DIM[1])) if a == 50 else (b.r(z - d, y, z, y, CRM[3] if not lit_ else DIM[4]), b.px(z - d, y, CRM[1] if not lit_ else DIM[1]))
        b.r(a, 183, z, 184, CRM[3])
        b.r(a, 184, z, 184, CRM[1])
    b.r(66, 168, 67, 200, CRM[3])
    b.r(67, 168, 67, 200, CRM[1])
    if 1:                                                                                           # her table lamp stands in it
        if lit_:                                                                                     # turned low: the lamp on the porch is the one she keeps
            b.on(rect(w, h, 50, 168, 83, 200) & (np.hypot(xs - 75, ys - 192) > 19) & (np.abs(xs - 66.5) > 1) & (np.abs(ys - 183.5) > 1), DIM[1])
        P = {'o': OUT, 'a': '#7e4f4c' if not lit_ else DIM[2], 'b': '#a87068' if not lit_ else DIM[3], 'c': BRS[1], 'd': BRS[2]}
        b.grid(70, 186, """
..ooooooo..
..obbbbao..
..obbbbao..
.obbbbbbao.
.obbbbbbao.
.ooooooooo.
....oco....
....oco....
...odcco...
..odcccco..
..ooooooo..
""", P, rect(w, h, 68, 185, 83, 200))
    for (x0_, x1_, k_, lt) in ((35, 42, L_, 1), (90, 97, R_, 0)):                                         # and one in each slanting face: glass, with lace at its inner side and the street in it
        e = k_ & (xs >= x0_ - 1) & (xs <= x1_ + 1) & (yy >= 167) & (yy < 202)
        g_ = k_ & (xs >= x0_) & (xs <= x1_) & (yy >= 168) & (yy < 201)
        b.on(e, OUT)
        if not lit_:
            b.on(g_, GLS[1 if lt else 0])
            b.on(g_ & (yy < 182 - (xs - x0_)), GLS[3 if lt else 1])                                             # the sky, high in it
            b.on(g_ & (yy > 192) & (yy < 197), GLS[2 if lt else 1])                                             # and the far kerb
        else:
            b.on(g_, DIM[2 if lt else 1])
            b.on(g_ & (yy < 174), DIM[1 if lt else 0])
        lace = g_ & ((xs >= x1_ - 1) if lt else (xs <= x0_ + 1))
        b.on(lace, (CRM[3 if lt else 1]) if not lit_ else DIM[3 if lt else 2])
        b.on(g_ & (np.floor(yy) == 183), CRM[4 if lt else 1])
        b.on(g_ & (np.floor(yy) == 184), CRM[2 if lt else 0])
    for x in (X[1], X[2]):
        b.r(x, 163, x, 227, CRM[4] if x == X[1] else CRM[1])
        b.r(x + 1, 163, x + 1, 227, CRM[2] if x == X[1] else CLB[1])
    W.ring_out(b)
    sd = poly(w, h, [(101, 160), (111, 170), (111, 222), (101, 226)])                                      # what it throws on the wall, the boards still showing in it
    c.on(sd, M(CLB[1], CLB[2], .5))
    c.on(sd & ((ys - 92) % 6 == 0), CLB[2])
    c.on(sd & ((ys - 92) % 6 == 5), CLB[1])
    c.over(b)
    r = Cv(w, h)                                                                                     # its roof: three planes too
    PL, PC, PR = poly(w, h, [(28, 158), (46, 146), (47, 165)]), poly(w, h, [(46, 146), (86, 146), (90, 165), (43, 165)]), poly(w, h, [(86, 146), (104, 158), (88, 165)])
    r.on(PL, PLM[5])
    r.on(PR, PLM[1])
    r.on(PC, PLM[3])
    r.on(PC & (ys % 6 == 4), PLM[2])
    r.on(PC & (ys < 148), PLM[4])
    for i, y in enumerate((147, 153, 159)):
        for x in range(44 + i * 4, 90, 9):
            r.r(x, y, x, y + 4, PLM[2], PC)
            if (x + i) % 4 == 0:
                r.r(x + 1, y, x + 8, y + 3, PLM[4], PC & (xs < 74))
    W.ring_out(r)
    c.over(r)
    c.r(44, 166, 88, 167, CRM[4])
    c.r(74, 166, 88, 167, CRM[2])
    # ---- the porch floor
    dk = rect(w, h, 114, 212, 243, 228)
    for i, (a, z) in enumerate(((212, 214), (215, 218), (219, 222), (223, 228))):
        c.r(114, a, 243, z, DCK[(1, 2, 3, 4)[i]])
        c.r(114, z, 243, z, DCK[(0, 1, 1, 2)[i]])
        for q in range(5):
            x = 118 + (q * 31 + i * 17) % 118
            c.r(x, a + 1, x + 7 + q, a + 1, DCK[(0, 1, 2, 5)[i]])
    c.r(114, 223, 243, 223, DCK[5])
    fr = rect(w, h, 114, 229, 243, AFT)                                                                # lattice under it
    c.on(fr, '#2b2028')
    c.on(fr & (((xs + ys) % 6 < 2) | ((xs - ys) % 6 < 2)), CLB[1])
    c.on(fr & ((xs + ys) % 6 < 1), CLB[2])
    c.r(114, 229, 243, 229, OUT)
    for x in (114, 160, 241):
        c.r(x, 230, x + 3, AFT, CLB[2])
        c.r(x, 230, x, AFT, CLB[3])
    c.on(edge(dk | fr) & (xs > 240), OUT)
    # ---- her door, haint blue, and the window beside it
    c.box(ADX - 18, 156, ADX + 18, 212, CRM[2])
    c.r(ADX - 17, 157, ADX - 17, 211, CRM[3])
    c.r(ADX + 15, 157, ADX + 17, 211, CRM[1])
    c.box(ADX - 14, 161, ADX + 14, 212, HNT[2])
    c.r(ADX - 13, 162, ADX - 13, 211, HNT[4])
    c.r(ADX - 12, 162, ADX + 12, 162, HNT[3])
    c.r(ADX + 13, 162, ADX + 13, 211, HNT[1])
    c.box(ADX - 9, 166, ADX + 9, 182, GLS[1])
    gl = rect(w, h, ADX - 8, 167, ADX + 8, 181)
    c.on(gl, GLS[1] if not lit_ else DIM[2])
    c.r(ADX - 8, 167, ADX - 3, 181, (CRM[3] if not lit_ else DIM[4]))
    c.r(ADX + 4, 167, ADX + 8, 181, (CRM[2] if not lit_ else DIM[4]))
    c.r(ADX - 3, 167, ADX - 3, 181, CRM[1] if not lit_ else DIM[1])
    c.r(ADX + 4, 167, ADX + 4, 181, CRM[1] if not lit_ else DIM[1])
    for x in (ADX - 9, ADX + 2):
        c.box(x, 187, x + 7, 207, HNT[2])
        c.r(x + 1, 188, x + 6, 188, HNT[1])
        c.r(x + 1, 206, x + 6, 206, HNT[3])
    c.grid(ADX + 9, 188, ".oo.\nocbo\nobbo\n.oo.", {'o': OUT, 'c': BRS[3], 'b': BRS[2]})
    c.r(ADX - 14, 212, ADX + 14, 213, STN[4])
    x0, x1 = 170, 190
    c.box(x0 - 4, 159, x1 + 4, 199, CRM[2])
    c.r(x0 - 3, 160, x1 + 3, 160, CRM[3])
    c.r(x1 + 2, 161, x1 + 3, 198, CRM[1])
    c.r(x0 - 1, 162, x1 + 1, 196, OUT)
    gl = pane(c, x0, 163, x1, 195, lit_, 1)
    for y in range(163, 196):
        d = int(7 - 4 * np.sin(min(1, (y - 163) / 20) * np.pi / 2))
        c.r(x0, y, x0 + d, y, CRM[3] if not lit_ else DIM[4])
        c.px(x0 + d, y, CRM[1] if not lit_ else DIM[1])
        c.r(x1 - d, y, x1, y, CRM[2] if not lit_ else DIM[4])
        c.px(x1 - d, y, CRM[0] if not lit_ else DIM[1])
    c.r(x0, 179, x1, 180, CRM[2])
    c.box(x0 - 6, 199, x1 + 6, 202, CRM[2])
    # ---- the rocking chair, under the light
    c.grid(207, 186, """
.ooo..........ooo.
.odo..........oao.
.oddooooooooooaao.
.odcccccccccccbao.
.odooooooooooobao.
.odo.do.do.do.bao.
.odo.do.do.do.bao.
.odo.do.do.do.bao.
.odo.do.do.do.bao.
.odo.do.do.do.bao.
.odo.do.do.do.bao.
.odooooooooooobao.
.odcccccccccccbao.
ooooooooooooooooooo
odccccccccccccccbao
ooooooooooooooooooo
.odrrrrrrrrrrrrbao.
.odrsrrsrrsrrsrbao.
.odqqqqqqqqqqqqbao.
.ooooooooooooooooo.
.odo...........bao.
.odo...........bao.
.odo...........bao.
.odo...........bao.
.odo...........bao.
oodooo.......ooboao
.oddddoooooooccbao.
..oooooddddddooooo.
.......oooooo......
""", {'o': OUT, 'a': OAK[1], 'b': OAK[2], 'c': OAK[4], 'd': OAK[5], 'r': RED[2], 's': CRM[3], 'q': RED[1]})
    # ---- the porch roof, pale tin, and what holds it up
    pr = poly(w, h, [(114, 128), (242, 128), (250, 152), (112, 152)])
    c.on(rect(w, h, 114, 157, 243, 163), M(CLB[1], CLB[0], .35))                                                 # the deep of its shade
    c.on(rect(w, h, 114, 157, 243, 161), HNT[1])                                                        # the ceiling, the same blue
    p = Cv(w, h)
    TIN = ['#4a4856', '#6d6b78', '#918f97', '#b3b0b0', '#d0ccc4']
    p.on(pr, TIN[3])
    p.on(pr & (ys < 132), TIN[2])
    p.on(pr & (xs < 142 - (ys - 128) * .6), TIN[1])                                                      # the gable's shade again
    p.on(pr & (xs > 222), TIN[2])
    for q in range(12):                                                                            # seams
        for y in range(128, 153):
            f = (y - 128) / 24
            x = int(114 - 2 * f + (128 + 10 * f) * (q + .5) / 12)
            p.px(x, y, TIN[1] if x > 146 else TIN[0], pr)
            p.px(x + 1, y, TIN[4] if 146 < x < 222 else TIN[2], pr)
    for (x, a) in ((158, 9), (159, 5), (180, 6), (191, 11), (192, 7), (213, 5), (224, 8)):                              # rust runs down from the nails, beside a seam
        p.r(x, 152 - a, x, 151, M(TIN[2], '#8a5a44', .55), pr)
    W.ring_out(p)
    c.over(p)
    c.box(112, 152, 250, 157, CRM[3])
    c.r(113, 153, 249, 153, CRM[4])
    c.r(113, 156, 249, 156, CRM[1])
    # railing, then posts
    c.r(166, 206, 240, 206, OUT)
    c.r(166, 207, 240, 208, CRM[4])
    c.r(166, 209, 240, 209, CRM[1])
    c.r(166, 210, 240, 210, OUT)
    c.r(166, 223, 240, 223, OUT)
    c.r(166, 224, 240, 225, CRM[3])
    c.r(166, 226, 240, 226, OUT)
    for x in range(170, 238, 7):
        c.r(x - 1, 211, x + 2, 222, OUT)
        c.r(x, 211, x, 222, CRM[4])
        c.r(x + 1, 211, x + 1, 222, CRM[2])
    for x in (115, 160, 239):                                                                         # turned posts: a square foot, a round shaft, a ring
        o = Cv(w, h)
        for y in range(158, 229):
            hw = 3 if y < 164 or y > 206 else (3 if y in (170, 171, 200, 201) else 2)
            o.r(x - hw + 1, y, x + hw, y, CRM[3])
            o.r(x - hw + 1, y, x - hw + 1, y, CRM[4])
            o.r(x + hw - (hw > 2), y, x + hw, y, CRM[1])
        for (s_, q) in ((-1, 0), (1, 1)):                                                             # its bracket
            for z in range(7):
                if x + s_ * (3 + z) + q > 113 and x + s_ * (3 + z) < 246:
                    o.r(x + s_ * (3 + z) + q, 158, x + s_ * (3 + z) + q, 158 + 6 - z, CRM[3 if s_ < 0 else 2])
        W.ring_out(o)
        c.over(o)
    # ---- two steps
    for (y, a, z) in ((226, ADX - 16, ADX + 13), (233, ADX - 19, ADX + 16)):
        c.box(a, y, z, y + 7, DCK[4])
        c.r(a + 1, y + 1, z - 1, y + 1, DCK[5])
        c.r(a + 1, y + 4, z - 1, y + 4, DCK[2])
        c.r(a + 1, y + 5, z - 1, y + 6, DCK[1])
    # ---- the porch light. It is on
    lx = ADX + 56
    if lamp:
        glow = np.hypot(xs - lx, (ys - 172) * .95) + nz(w, h, 3, 50) * 2
        k = (ys > 161) & (ys < 212) & (xs > 163) & (xs < 237) & c.m & ~((ys > 205) & (xs > 165))
        for (r_, t_) in ((36, .13), (25, .16), (17, .16), (11, .20)):
            z = k & (glow < r_)
            c.a[z, :3] = np.round(c.a[z, :3] * (1 - t_) + np.array(Y.rgb('#ffcf7a')) * t_).astype(np.uint8)
    c.grid(lx - 6, 156, """
......oo......
......oo......
......oo......
.....oioo.....
....oihhgo....
...oihhhhgo...
..oooooooooo..
...ouvvvvuo...
...ovwwwwvo...
...ovwxxwvo...
...ovwxxwvo...
...ovwxxwvo...
...ovwwwwvo...
...ouvvvvuo...
..oooooooooo..
...oihhhhgo...
....oooooo....
""", {'o': OUT, 'i': IRN[4], 'h': IRN[3], 'g': IRN[1], **({'u': LIT[1], 'v': LIT[2], 'w': LIT[3], 'x': '#fff6d0'} if lamp else {'u': GLS[1], 'v': GLS[2], 'w': GLS[3], 'x': GLS[2]})})
    # ---- a rose up the corner of the gable, its last few flowers and its hips
    LEAF = ("""
...bccb....
..bcddcbb..
.bcdccbcbb.
bccbbcbbbba
bcbbabbabba
.bbabbabaa.
..aabaaaa..
""", """
..bcb..
.bcdcb.
bcdcbbb
bcbbabb
.babbaa
..aaa..
""", """
.cd....
ccb.dc.
.bbbcba
..ab.ba
...aa..
""", """
..d..
.dcb.
ccbba
.bba.
..a..
""")                                                                                                  # one sprig: its upper left in the sun, its underside in its own shade
    rng = np.random.default_rng(12)
    ro = Cv(w, h)
    runs = [(int(17 + 4 * np.sin(q * .55) + rng.uniform(-2.5, 2.5)), int(113 + q * 4.1 + rng.uniform(-2, 2)), q / 27) for q in range(28)]
    runs += [(int(20 + rng.uniform(0, 7)), int(158 + q * 6.5), .5 + q / 24) for q in range(11)]
    runs += [(24 + q * 5, int(141 - 5 * np.sin(q * .8) + rng.uniform(-1, 1)), .1) for q in range(5)]                         # one long shoot, out along the wall over the bay
    runs += [(8 + q * 3, int(214 + rng.uniform(-3, 3)), .9) for q in range(5)]
    for (x, y, t_) in sorted(runs, key=lambda v: v[1]):                                                       # sprig over sprig, no two the same, with the wall showing through where it's young
        if rng.random() < .16:
            continue
        g_ = LEAF[int(rng.choice([1, 2, 3])) if t_ < .35 or rng.random() < .45 else 0]
        if rng.random() < .5:
            g_ = '\n'.join(l.ljust(11, '.')[::-1] for l in g_.strip('\n').split('\n'))
        dk_ = x > 20 and t_ > .3
        t = Cv(w, h)
        t.grid(x, y, g_, {'a': MOS[0], 'b': MOS[0] if dk_ and rng.random() < .5 else MOS[1], 'c': MOS[1] if dk_ else MOS[2], 'd': MOS[2] if dk_ else MOS[3]})
        e = ndi.binary_dilation(t.m, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)) & ~t.m & ro.m
        ro.on(e & (ys > y + 2), M(MOS[0], OUT, .45))
        ro.over(t)
    ro.a[:, 32:][156:] = 0
    ro.a[AFT:] = 0
    W.ring_out(ro)
    c.over(ro)
    for (x, y) in ((13, 209), (24, 188), (14, 171), (26, 150), (17, 129), (38, 139)):
        c.grid(x, y, ".ooo.\nocbbo\nobabo\nobbao\n.ooo.", {'o': M(OUT, MOS[0], .4), 'a': RED[1], 'b': RED[3], 'c': '#f0a98c'})
    W.ring_out(c)
    return c


PW, PH, PDX, PFT = 232, 212, 116, 200                                                          # the post office: its door's middle is x 116


def post(lit_=False):
    """the post office, its colours thinned the same way by day and by night"""
    c = _post(lit_)
    ref = Cv(PW * 2, PH)
    ref.a[:, :PW], ref.a[:, PW:] = _post(False).a, _post(True).a
    Y.tidy(ref, [c], 5.4)
    return c


def _post(lit_):
    """the post office: a false front with a letter over it, a porch box that stands out to the street, brass boxes in one window and what couldn't be sent in
    the other"""
    w, h = PW, PH
    c = Cv(w, h)
    ys, xs = grid(w, h)
    # ---- the roof behind the front: its ridge runs away from us
    m = gable_roof(c, PDX, 66, 107, 48, 48, SLT, 51, tl=4, tr=1, step=8, worn=1)
    q_ = np.floor(np.abs(xs - PDX))                                                                   # its eaves stand out past the walls: a thick edge of slate along each, bright to the light
    c.on(m & (q_ >= 105) & (xs < PDX), SLT[5])
    c.on(m & (q_ >= 105) & (xs > PDX), SLT[2])
    c.on(m & (q_ == 104), SLT[0])
    c.on(edge(m), OUT)
    p = Cv(w, h)                                                                                    # the stove's pipe, round
    p.r(164, 22, 173, 66, IRN[2])
    p.r(164, 22, 165, 66, IRN[3])
    p.r(166, 22, 167, 66, IRN[4])
    p.r(171, 22, 173, 66, IRN[1])
    for y in (34, 50):
        p.r(163, y, 174, y + 1, IRN[1])
        p.r(163, y, 168, y, IRN[4])
    p.on(poly(w, h, [(159, 18), (168, 10), (178, 18)]), IRN[2])
    p.on(poly(w, h, [(159, 18), (168, 10), (168, 18)]), IRN[4])
    p.r(159, 18, 178, 18, IRN[1])
    p.a[19:22] = 0
    p.r(166, 19, 171, 21, '#1b1620')
    W.ring_out(p)
    p.a[62:] = 0
    c.over(p)
    c.r(160, 61, 177, 63, IRN[1])
    c.r(160, 61, 170, 61, IRN[3])
    # ---- the front
    top = np.where(np.abs(xs - PDX) < 42, 76 - np.sqrt(np.clip(1 - ((xs - PDX) / 42) ** 2, 0, 1)) * 26, 84)
    top = np.round(top)       # flat at the sides, a half round in the middle
    wl = (xs >= 14) & (xs <= 217) & (ys >= top) & (ys <= 194)
    f = Cv(w, h)
    boards(f, wl, YLW, 52)
    Y.drop(f, wl & (xs > 172 + (np.floor(ys / 6) * 5 % 4) * 4), [YLW], 1)                                    # its far end turns from the light, a board at a time
    f.on(wl & (ys <= 86) & (np.abs(xs - PDX) >= 42), CRM[3])
    d_ = ys - top                                                                                    # the coping follows the front's line
    f.on(wl & (d_ < 6) & (ys < 90), CRM[3])
    f.on(wl & (d_ < 6) & (ys < 90) & (xs > PDX + 14), CRM[2])
    f.on(wl & (d_ < 2) & (ys < 90), CRM[4])
    f.on(wl & (d_ >= 5) & (d_ < 6) & (ys < 90), CRM[1])
    f.on(wl & (d_ >= 6) & (d_ < 7) & (ys < 91), OUT)
    f.on(wl & (d_ >= 7) & (d_ < 10) & (ys < 95), YLW[1])                                               # and its shade
    W.ring_out(f)
    c.over(f)
    # the letter in the half round
    c.grid(103, 63, """
ooooooooooooooooooooooooooo
occcccccccccccccccccccccbbo
ocdccccccccccccccccccccbdbo
occddccccccccccccccccbbddbo
occccddcccccccccccccbddbbbo
occcccccddccccccccbbddbbbbo
occcccccccddccccbbddbbbbbbo
occcccccccccddrrddbbbbbbbbo
occcccccccccrrssrrbbbbbbbbo
occcccccccccrsrrrrbbbbbbbbo
occccccccccbrrrrqrbbbbbbbbo
occcccccccbbbrqqrbbbbbbbbao
occcccccbbbbbbbbbbbbbbbbaao
ocbbbbbbbbbbbbbbbbbbbaaaaao
ooooooooooooooooooooooooooo
""", {'o': OUT, 'a': CRM[1], 'b': CRM[3], 'c': CRM[4], 'd': CRM[1], 'r': RED[2], 's': RED[4], 'q': RED[1]})
    # the board with its name
    t = 'POST OFFICE'
    a = PDX - width(t) // 2
    c.box(a - 14, 90, a + width(t) + 13, 107, BLU[1])
    c.r(a - 13, 91, a + width(t) + 12, 91, BLU[3])
    c.r(a - 13, 106, a + width(t) + 12, 106, BLU[0])
    for y in (93, 104):
        c.r(a - 11, y, a + width(t) + 10, y, BRS[2])
    word(c, a, 95, t, CRM[4], BLU[0])
    # the lower cornice, on brackets
    c.box(10, 112, 221, 118, CRM[3])
    c.r(11, 113, 220, 113, CRM[4])
    c.r(11, 117, 220, 117, CRM[1])
    c.r(158, 114, 220, 116, CRM[2])
    sh = rect(w, h, 15, 119, 216, 126)
    c.on(sh, YLW[1])
    c.on(sh & (ys > 124), YLW[2])
    for x in list(range(20, 84, 15)) + list(range(152, 214, 15)):
        c.box(x, 118, x + 5, 125, CRM[2] if x < 150 else CRM[1])
        c.r(x + 1, 119, x + 1, 124, CRM[3])
    for (x0, k_) in ((14, 0), (210, 1)):                                                                # end boards
        c.r(x0, 119, x0 + 7, 186, CRM[3 - k_])
        c.r(x0, 119, x0, 186, CRM[4 - k_])
        c.r(x0 + 7, 119, x0 + 7, 186, CRM[1])
        c.r(x0 + (8 if not k_ else -1), 119, x0 + (8 if not k_ else -1), 186, OUT)
    ft = rect(w, h, 14, 187, 217, 194)
    c.on(ft, STN[3])
    for x in range(14, 218, 17):
        c.r(x, 187, x + 15, 187, STN[5], ft)
        c.r(x + 16, 187, x + 16, 194, STN[1], ft)
        c.r(x, 193, x + 15, 194, STN[2], ft)
    Y.drop(c, ft & (xs > 158), [STN], 1)
    c.r(14, 186, 217, 186, OUT)
    # ---- the windows
    lit0 = lit_
    for (x0, x1, k_) in ((36, 72, 0), (162, 198, 1)):
        lit_ = lit0 and not k_                                                                         # at night one lamp, over the boxes. The room with what couldn't be sent is dark
        c.box(x0 - 5, 129, x1 + 5, 170, CRM[3 - k_])
        c.r(x0 - 4, 130, x1 + 4, 130, CRM[4])
        c.r(x0 - 4, 130, x0 - 4, 169, CRM[4 - k_])
        c.r(x1 + 3, 131, x1 + 4, 169, CRM[1])
        c.r(x0 - 1, 133, x1 + 1, 168, OUT)
        gl = rect(w, h, x0, 134, x1, 167)
        c.on(gl, GLS[1] if not lit_ else LIT[3])
        if not k_:                                                                                  # a wall of little brass doors
            c.on(gl, '#3a2a24' if not lit_ else '#2e1c1a')
            LMP = (44, 141)                                                                              # one lamp on a cord, and what it reaches
            for i, y in enumerate(range(135, 160, 6)):
                for j, x in enumerate(range(x0 + 1, x1, 6)):
                    v = (i * 7 + j * 3) % 11
                    f = np.hypot(x + 2 - LMP[0], (y + 2 - LMP[1]) * 1.1)
                    q = 1 if not lit_ else 3 if f < 9 else 2 if f < 17 else 1 if f < 25 else 0
                    B_ = ['#4a3226', *BRS[:3]] if lit_ else BRS
                    if v in (0, 4, 8):                                                                    # an open hole, with letters in it or without
                        c.r(x, y, x + 4, y + 4, '#1d1716', gl)
                        if v:
                            for z in range(3):                                                        # filed on edge, all one height
                                c.r(x + 1 + z, y + 1, x + 1 + z, y + 4, (CRM[(3, 1, 2)[z]] if not lit_ else [CRM[0], CRM[1], CRM[3], CRM[4]][max(0, q - z % 2)]), gl)
                        continue
                    c.r(x, y, x + 4, y + 4, B_[q] if lit_ else BRS[1], gl)
                    c.r(x, y, x + 4, y, (B_[min(3, q + 1)] if q < 3 else BRS[3]) if lit_ else BRS[2], gl)
                    c.px(x + 2, y + 2, '#3a2a24', gl)
            if lit_:
                c.r(LMP[0], 134, LMP[0], 137, OUT, gl)
                c.grid(LMP[0] - 3, 137, "..ooo..\n.ogggo.\nogggggo\n.lwwwl.\n..www..", {'o': OUT, 'g': '#46705a', 'l': LIT[3], 'w': '#fff6d0'}, gl)
            c.r(x0, 164, x1, 167, OAK[2] if not lit_ else OAK[3])
            c.r(x0, 164, x1, 164, OAK[4])
        else:                                                                                       # parcels nobody came for, up to the middle bar
            c.r(x0, 134, x1, 135, GLS[0] if not lit_ else LIT[2])
            for (x, y, W_, H_, i) in ((163, 156, 15, 12, 0), (179, 159, 19, 9, 1), (166, 148, 11, 8, 1), (181, 151, 12, 8, 2)):
                K = (['#6b4a34', '#97714f', '#bd9468'], ['#7a6a52', '#a4937e', '#cbbb9b'], ['#5e4334', '#87603f', '#ad8355'])[i]
                if lit_:
                    K = [M(q, LIT[1], .35) for q in K]
                c.box(x, y, x + W_ - 1, y + H_ - 1, K[1])
                c.r(x + 1, y + 1, x + W_ - 2, y + 1, K[2])
                c.r(x + W_ // 2, y + 1, x + W_ // 2, y + H_ - 2, CRM[3])
                c.r(x + 1, y + H_ // 2, x + W_ - 2, y + H_ // 2, K[0])
        c.r((x0 + x1) // 2, 134, (x0 + x1) // 2, 167, CRM[3 - k_])
        c.r((x0 + x1) // 2 + 1, 134, (x0 + x1) // 2 + 1, 167, CRM[1])
        c.r(x0, 145, x1, 145, CRM[3 - k_])
        c.r(x0, 146, x1, 146, CRM[1])
        if not lit0:                                                                                 # a different sky in each: here a broad band high up, there two thin strokes low down
            bar = gl & (np.abs(xs - (x0 + x1) // 2 - .5) > 1.2) & (np.abs(ys - 145.5) > 1)
            if not k_:
                c.on(bar & (np.abs(xs + ys - (x0 + 151)) < 4) & (ys < 146), M(GLS[2], BRS[1], .25))
            else:
                c.on(bar & (np.abs(xs - x0 - 27 + (ys - 148) * .8) < 1.4) & (ys > 146) & (ys < 160), GLS[3])
                c.on(bar & (np.abs(xs - x0 - 32 + (ys - 148) * .8) < .7) & (ys > 146) & (ys < 157), GLS[2])
                c.on(bar & (ys < 141) & (xs > x0 + 20), GLS[2])
        c.box(x0 - 7, 170, x1 + 7, 174, CRM[3 - k_])
        c.r(x0 - 6, 171, x1 + 6, 171, CRM[4 - k_])
        c.r(x0 - 6, 173, x1 + 6, 173, CRM[1])
    lit_ = lit0
    # ---- the porch box: it stands out from the wall, and throws its shade to the right
    Y.drop(c, poly(w, h, [(141, 122), (160, 140), (160, 194), (141, 194)]) & (xs < 157), [YLW, STN], 1)
    v = Cv(w, h)
    bx = rect(w, h, 90, 130, 142, 198)
    v.on(bx, BLU[2])
    v.r(90, 130, 95, 198, BLU[3])
    v.r(90, 130, 90, 198, BLU[4])
    v.r(136, 130, 142, 198, BLU[1])
    v.r(96, 138, 96, 198, BLU[1])
    v.r(135, 138, 135, 198, BLU[1])
    v.r(97, 138, 134, 198, OUT)
    v.r(98, 139, 133, 147, GLS[1] if not lit_ else DIM[3])                                               # the light over the door
    v.r(98, 139, 133, 140, GLS[0] if not lit_ else DIM[2])
    for x in (109, 121):
        v.r(x, 139, x + 1, 147, BLU[3])
    v.r(98, 148, 133, 150, BLU[2])
    v.r(98, 148, 133, 148, BLU[4])
    v.r(100, 152, 131, 198, BLU[2])
    v.r(100, 152, 100, 198, BLU[4])
    v.r(100, 152, 131, 152, BLU[3])
    v.r(130, 153, 131, 198, BLU[1])
    v.box(104, 156, 127, 176, GLS[1])
    gl = pane(v, 105, 157, 126, 175, lit_)
    if not lit_:                                                                                      # the door has only the dark of the hall, and the top of a lamp in it
        v.on(gl, GLS[0])
        v.on(gl & (xs > 121), GLS[1])
        v.r(105, 157, 126, 158, GLS[1])
    v.box(107, 168, 124, 174, CRM[3])                                                                    # SHUT, some days
    v.r(108, 169, 123, 169, CRM[4])
    v.r(110, 171, 121, 171, RED[2])
    v.box(105, 181, 126, 194, BLU[2])
    v.r(106, 182, 125, 182, BLU[0])
    v.r(106, 193, 125, 193, BLU[4])
    v.box(110, 184, 121, 188, BRS[2])                                                                   # the slot
    v.r(111, 185, 120, 185, BRS[3])
    v.r(112, 186, 119, 187, '#241a18')
    v.grid(127, 177, ".o.\nobo\nobo\n.o.", {'o': OUT, 'b': BRS[3]})
    W.ring_out(v)
    c.over(v)
    q = Cv(w, h)                                                                                     # its own little roof, three planes
    q.on(poly(w, h, [(84, 131), (97, 116), (99, 131)]), SLT[5])
    q.on(poly(w, h, [(97, 116), (135, 116), (139, 131), (93, 131)]), SLT[3])
    q.on(poly(w, h, [(135, 116), (148, 131), (136, 131)]), SLT[1])
    for i, y in enumerate((117, 122, 127)):
        pc = poly(w, h, [(97, 116), (135, 116), (139, 131), (93, 131)])
        q.r(92, y + 4, 140, y + 4, SLT[1], pc)
        for x in range(92 + (i % 2) * 4, 140, 8):
            q.r(x, y, x, y + 3, SLT[2], pc)
        q.r(92, y, 116 - i * 4, y, SLT[4], pc)
    q.r(84, 131, 148, 134, CRM[3])
    q.r(84, 131, 148, 131, CRM[4])
    q.r(84, 134, 148, 134, CRM[1])
    W.ring_out(q)
    c.over(q)
    c.r(91, 136, 141, 137, BLU[0])
    # the step
    c.box(86, 199, 146, 205, STN[4])
    c.r(87, 200, 145, 201, STN[5])
    c.r(87, 204, 145, 204, STN[2])
    # a lamp on a bracket by the door
    c.grid(144, 141, """
ooo......
ohhoooo..
oooihhgo.
..ooooooo
..owvvwo.
..ovuuvo.
..ovuuvo.
..owvvwo.
..ooooooo
...ohho..
""", {'o': OUT, 'i': IRN[4], 'h': IRN[3], 'g': IRN[1], 'w': GLS[3] if not lit_ else LIT[2], 'v': GLS[4] if not lit_ else LIT[3], 'u': CRM[4] if not lit_ else LIT[4]})
    # notices
    for (x, y, W_, H_, i) in ((22, 137, 8, 11, 0), (22, 152, 7, 9, 1)):
        c.box(x, y, x + W_, y + H_, CRM[4 - i])
        for z in range(y + 3, y + H_ - 1, 2):
            c.r(x + 2, z, x + W_ - 2 - (z // 2) % 2, z, CRM[1])
        c.px(x + W_ // 2, y + 1, RED[2])
    W.ring_out(c)
    under(c, 195, 13, 84)
    under(c, 195, 148, 218)
    sod(c, 196, 95, 14, 82, tall=.7)
    sod(c, 196, 96, 150, 217, tall=.7)
    shrub(c, 21, 197, 13, 25, 8)
    shrub(c, 38, 198, 9, 11, 9)
    shrub(c, 212, 197, 11, 17, 10)
    return c


# ================================================================ what stands before them
def mailbox():
    """a cast-iron box on four feet, its top a half round, a flap in its face. Canvas 30 x 46, foot 41"""
    c = Cv(30, 46)
    ys, xs = grid(30, 46)
    b = ((xs >= 5) & (xs <= 24) & (ys >= 12) & (ys <= 36)) | (((xs - 14.5) / 10) ** 2 + ((ys - 12.5) / 9.5) ** 2 <= 1)
    u = (xs - 14.5) / 10
    c.on(b, BLU[2])
    c.on(b & (u < -.45), BLU[3])
    c.on(b & (u < -.80), BLU[2])
    c.on(b & (u > .42), BLU[1])
    c.on(b & (np.hypot((xs - 11) / 6, (ys - 7) / 3.4) < 1), BLU[4])
    c.r(5, 13, 24, 13, BLU[1])
    c.r(5, 14, 18, 14, BLU[3])
    c.box(8, 16, 21, 21, BLU[1])
    c.r(9, 17, 20, 17, BLU[4])
    c.r(12, 19, 17, 19, OUT)
    c.box(9, 24, 20, 31, CRM[3])
    c.r(10, 25, 19, 25, CRM[4])
    c.r(11, 27, 18, 27, BLU[1])
    c.r(11, 29, 16, 29, RED[2])
    c.r(4, 35, 25, 37, BLU[1], ndi.binary_dilation(b, iterations=1))
    c.r(5, 35, 16, 35, BLU[3])
    for x in (5, 21):
        c.r(x, 38, x + 3, 41, BLU[1])
        c.r(x, 38, x, 41, BLU[3])
    W.ring_out(c)
    return c


def deadbox(full=True):
    """June's dead-letter box: a bin in the post office's blue, UNSENT painted on it. full: the lid lies on the letters, askew. Canvas 48 x 46, foot 40"""
    c = Cv(48, 46)
    ys, xs = grid(48, 46)
    if full:
        c.r(8, 14, 39, 20, '#1b1620')
        for (x, y, a, k) in ((5, 13, 0, 1), (17, 11, 0, 0), (31, 9, 1, 0), (10, 15, 1, 0), (24, 14, 0, 1), (33, 15, 0, 0), (3, 17, 1, 0)):
            c.grid(x, y, ("oooooooooo\noccccccccbo\nocdccccdcbo\noccddddccbo\nobbbbbbbbbo\nooooooooooo", ".ooooooooo.\nocccccccbo.\nocccrrcccbo\n.occrrcccbo\n.obbbbbbbbo\n..ooooooooo")[a], {'o': OUT, 'b': CRM[1 + (k == 0)], 'c': CRM[4 - k], 'd': CRM[1], 'r': RED[2]})
    dy = np.round((42 - xs) * .16) if full else np.zeros_like(xs)                                          # the lid rides up on its right
    y0 = 6 if full else 14
    ld = (xs >= 5) & (xs <= 42) & (ys >= y0 + dy) & (ys <= y0 + dy + 6)
    c.on(ld, BLU[2])
    c.on(ld & (ys == y0 + dy + 1), BLU[4])
    c.on(ld & (ys == y0 + dy + 5), BLU[1])
    c.on(ld & (ys >= y0 + dy + 2) & (ys <= y0 + dy + 3) & (xs > 15) & (xs < 32), OUT)
    c.on(ld & ((ys == y0 + dy) | (ys == y0 + dy + 6) | (xs == 5) | (xs == 42)), OUT)
    c.box(7, 20, 40, 40, BLU[2])
    c.r(8, 21, 39, 21, BLU[1 if full else 3])
    c.r(8, 22, 10, 39, BLU[3])
    c.r(8, 22, 8, 39, BLU[4])
    c.r(36, 22, 39, 39, BLU[1])
    c.r(8, 38, 39, 39, BLU[1])
    word(c, 24 - width('UNSENT') // 2, 26, 'UNSENT', CRM[4], BLU[0])
    W.ring_out(c)
    return c


def trolley():
    """a two-wheeled hand cart: two bags of mail and a parcel with string round it. Canvas 64 x 54, foot 49"""
    c = Cv(64, 54)
    ys, xs = grid(64, 54)
    ys = ys - 4
    xs = xs - 1
    c.on(poly(64, 54, [(48, 36), (58, 16), (60, 17), (51, 39)]), OAK[4])                                   # the handle
    c.on(poly(64, 54, [(50, 38), (60, 17), (60, 19), (52, 40)]), OAK[2])
    for (cx, cy, rx, ry, k) in ((17, 21, 11, 12, 0), (34, 19, 11, 14, 1)):                                   # the bags: full, tied at the neck
        b = (((xs - cx) / rx) ** 2 + ((ys - cy - 1) / ry) ** 2 <= 1) & (ys < 33) | (np.abs(xs - cx) <= rx - 1) & (ys >= cy + 2) & (ys < 33)
        t = Cv(64, 54)
        S_ = ['#544a40', '#7a6a52', '#a4937e', '#c2b190', '#dccfae']
        u = (xs - cx) / rx + (ys - cy) / ry * .35
        t.on(b, S_[2])
        t.on(b & (u < -.15), S_[3])
        t.on(b & (u < -.62), S_[4])
        t.on(b & (u > .5), S_[1])
        t.on(b & (np.abs(xs - cx - 3 + (ys - cy) * .2) < .8) & (ys < cy + 2) & (ys > cy - ry + 3), S_[1])
        t.grid(cx - 3, cy - ry - 1, ".dd..cc.\n.ddccbb.\n..dcbb..\n.rrrrrr.\n..dcbb..", {'b': S_[1], 'c': S_[2], 'd': S_[4], 'r': RED[2]})
        t.r(cx - 3, cy + 8, cx + 5, cy + 9, BLU[2])
        t.r(cx - 3, cy + 11, cx + 3, cy + 11, BLU[2])
        W.ring_out(t)
        c.over(t)
    c.box(3, 36, 52, 40, OAK[3])
    c.r(4, 37, 51, 37, OAK[5])
    c.r(4, 39, 51, 39, OAK[1])
    c.box(41, 25, 51, 36, '#97714f')
    c.r(42, 26, 50, 26, '#bd9468')
    c.r(46, 26, 46, 35, CRM[3])
    c.r(42, 31, 50, 31, CRM[2])
    for cx in (15, 39):                                                                                # iron-shod wheels
        d = np.hypot(xs - cx, ys - 38.5)
        c.on(d < 7.4, OUT)
        c.on((d < 6.4) & (d > 4.6), IRN[3])
        c.on((d < 6.4) & (d > 4.6) & (xs + ys < cx + 36), IRN[4])
        c.on((d < 6.4) & (d > 4.6) & (xs + ys > cx + 42), IRN[1])
        c.on((d < 4.6) & ((np.abs(xs - cx) < .6) | (np.abs(ys - 38.5) < .6)), OAK[4])
        c.on(d < 1.6, BRS[2])
    W.ring_out(c)
    return c


def pots(v=0):
    """asters and marigolds in clay: loose heads on their stalks, no two at one height, leaves over the rim, earth in the pot. Canvas 46 x 42, foot 37"""
    c = Cv(46, 42)
    ys, xs = grid(46, 42)
    H = (['#8a3a22', '#d9742e', '#f6b45e', '#5c3420'], ['#a87420', '#e6b944', '#fbe08a', '#6a3e1c'], ['#74304e', '#bd5f7e', '#eaa9b4', '#c99a3c'])
    HD = (".b.b.\nbbcbb\n.cyc.\nbbcbb\n.b.b.", ".bcb.\nbcbcb\nababa\n.yy..", ".c.\ncba\n.a.")                       # a head from the front, its petals apart; one from the side; a bud
    for (cx, F_, W2, k, L) in (((33, 30, 7, 1, ((-6, -12, 0), (1, -17, 1), (3, -9, 0))), (13, 34, 9, 0, ((-9, -13, 1), (-3, -20, 0), (4, -15, 0), (-1, -11, 2), (7, -9, 1))), (34, 37, 6, 2, ((-5, -11, 0), (2, -13, 2), (3, -8, 1)))) if v == 0 else
                               ((12, 32, 7, 2, ((-7, -11, 0), (-1, -18, 0), (4, -12, 1), (5, -16, 2))), (31, 36, 9, 1, ((-9, -12, 0), (-2, -19, 1), (4, -15, 0), (8, -10, 2), (-3, -10, 0))))):
        t = Cv(46, 42)
        hp = int(W2 * 1.15)
        y0 = F_ - hp
        for y in range(y0, F_ + 1):
            q = int((y - y0) * .30)
            a, z = cx - W2 + q, cx + W2 - 1 - q
            t.r(a, y, z, y, '#a85a3a')
            t.r(a, y, a + 2, y, '#cf8058')
            t.r(z - 2, y, z, y, '#7a3c2c')
        t.r(cx - W2 - 1, y0 - 2, cx + W2, y0 + 1, '#b9683f')
        t.r(cx - W2 - 1, y0 + 1, cx + W2, y0 + 1, '#7a3c2c')
        t.r(cx - W2 - 1, y0 - 2, cx + 1, y0 - 2, '#dd9468')
        t.r(cx - W2 + 1, y0 - 3, cx + W2 - 2, y0 - 1, '#2e1f1c')                                               # earth, seen over the rim
        t.r(cx - W2 + 2, y0 - 2, cx - 1, y0 - 2, '#54382c')
        W.ring_out(t)
        c.over(t)
        g = Cv(46, 42)
        for (dx, dy, _) in L:                                                                         # stalks, out of the middle of the pot
            n = max(1, abs(dy))
            for q in range(n):
                g.px(int(round(cx + dx * .3 + (dx + 3 - dx * .3) * q / n)), y0 - 2 - int(q * abs(dy + 2) / n), MOS[1 if q % 3 else 2])
        rng = np.random.default_rng(40 + k + v * 7)
        for q in range(7):
            x, y = int(cx + rng.uniform(-W2, W2 - 4)), int(y0 - 3 - rng.uniform(1, 8))
            g.grid(x, y, (".cc.\ncbba\n.aa.", "cc..\n.bba\n..a.", "..cc\n.bb.\na...")[q % 3], {'a': MOS[0], 'b': MOS[1], 'c': MOS[2 + (x < cx - 2)]})
        g.grid(cx - W2 - 2, y0 - 2, "..cb.\n.cb..\ncba..\nba...\na....", {'a': MOS[0], 'b': MOS[1], 'c': MOS[3]})                            # and leaves hanging over the rim
        g.grid(cx + W2 - 3, y0 - 2, "bc..\n.bb.\n..ba\n...a", {'a': MOS[0], 'b': MOS[1], 'c': MOS[2]})
        W.ring_out(g)
        c.on(g.m & ~t.m, OUT)
        c.over(g)
        for (dx, dy, i) in sorted(L, key=lambda q: -q[2]):
            h_ = Cv(46, 42)
            R = H[k]
            h_.grid(cx + dx, y0 + dy, HD[i], {'a': R[0], 'b': R[1], 'c': R[2], 'y': R[3]})
            W.ring_out(h_)
            c.over(h_)
    return c


def handlamp(lit_=True):
    """the lantern she carries. Canvas 9 x 14, foot 13"""
    c = Cv(9, 14)
    c.grid(0, 0, """
...ooo...
..o...o..
..o...o..
.ooooooo.
.oihhhgo.
.ooooooo.
.ouvvvuo.
.ovwwwvo.
.ovwwwvo.
.ovwwwvo.
.ouvvvuo.
.ooooooo.
.ohhhggo.
.ooooooo.
""", {'o': OUT, 'i': IRN[4], 'h': IRN[3], 'g': IRN[1], **({'u': LIT[1], 'v': LIT[3], 'w': '#fff6d0'} if lit_ else {'u': GLS[1], 'v': GLS[2], 'w': GLS[3]})})
    return c


def path():
    """old slabs from the footway to a step, sunk and grown between. Flat on the ground: it goes under everything. Canvas 56 x 22, its middle the door's"""
    c = Cv(56, 22)
    ys, xs = grid(56, 22)
    S_ = ['#676160', '#7d7671', '#8d867e', '#9d968b', '#b0a99b']
    for (P, i) in (([(8, 1), (26, 0), (27, 9), (6, 10)], 2), ([(29, 0), (48, 1), (50, 9), (30, 10)], 3), ([(4, 12), (20, 12), (21, 20), (2, 20)], 3), ([(23, 12), (39, 11), (40, 21), (24, 21)], 2), ([(42, 11), (52, 11), (54, 19), (43, 20)], 1)):
        k = poly(56, 22, P)
        c.on(k, S_[i])
        c.on(k & ~np.roll(k, 1, 0), S_[4])
        c.on(k & ~np.roll(k, 1, 1), S_[min(4, i + 1)])
        c.on(k & ~np.roll(k, -1, 0), S_[0])
        c.on(k & (nz(56, 22, 5, 90 + i) > .2), S_[i - 1])
    return c
