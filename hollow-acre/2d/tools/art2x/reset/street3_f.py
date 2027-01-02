"""street3_f.py: the parsonage on Church Hill, where Ida Hale bakes, and Gideon Brannock's forge below the square.

1 art px = 1 game px, 32 px a pace. One warm outline on what stands, none on the ground; light from the upper left. Every shape is typed here.
FORM FIRST: the parsonage is a rose house under the church's own slates, one steep gable over its door, everything below the porch roof in shade, and the oven's
chimney standing against its end. The forge is a long low heap of dark stone with a chimney too big for it, and a mouth.
A slope is one tone (street2_f.laid); wear on it is a shape.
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
import street2_f as S2

Cv, M, OUT, poly, edge = Y.Cv, Y.M, Y.OUT, Y.poly, Y.edge
nz, grid, sod, rect, word, width = T.nz, T.grid, T.sod, T.rect, T.word, T.width
STN, IRN, MOS, BRS, OAK, CRM, GLS, LIT, RED, BRK, DCK, GRN, PUM = T.STN, T.IRN, T.MOS, T.BRS, T.OAK, T.CRM, T.GLS, T.LIT, T.RED, T.BRK, T.DCK, T.GRN, T.PUM
DIM, boards, under, shrub, slope = S.DIM, S.boards, S.under, S.shrub, S.slope
ell, shade, laid, barge = S2.ell, S2.shade, S2.laid, S2.barge
DRK, HAY, OXB = S2.DRK, S2.HAY, S2.OXB
SLT = ['#3d3b4b'] + F.SLT[1:]                                                                                    # what was left over from the church's roof
ROS = ['#54303a', '#8a5557', '#b17a70', '#ca9784', '#dcb29b', '#ecccb4']               # the parsonage: rose, limewashed every spring but the last few
ASH = ['#26252f', '#3d3c48', '#575661', '#74727a', '#939095', '#b3afae']               # the forge's stone: smoked
TER = ['#331b1c', '#5a2e28', '#82432f', '#a45c3d', '#c07b53', '#d89c74']               # and its roof: clay tile, the only one in the valley
FIR = ['#7a2a1e', '#c2491f', '#ee8428', '#ffc04e', '#fff0b0']                         # what's in the hearth
CRU = ['#5e3520', '#8f5629', '#c08340', '#dfae66', '#f2d79c']                         # crust


def few(c, n, d, but=()):
    """a colour with under n pixels to its name takes its nearest neighbour's, if there's one within d; not the ones in but, they're small on purpose"""
    cs, k = np.unique(c.a[c.m][:, :3], axis=0, return_counts=True)
    L_ = Y.lab(cs)
    src = c.a.copy()
    for i in np.nonzero(k < n)[0]:
        if '#%02x%02x%02x' % tuple(cs[i]) in but:
            continue
        q = np.linalg.norm(L_ - L_[i], axis=1)
        q[k < n] = 99
        j = int(q.argmin())
        if q[j] < d:
            c.a[(src[..., 3] > 0) & (src[..., :3] == cs[i]).all(-1), :3] = cs[j]


def quiet(R, a, b):
    """five steps for Y.shakes, close together: gap, butt, joint or damp, the slope itself, where it's worn"""
    return [R[0], M(R[a - 1], R[a], .25), M(R[a - 1], R[a], .75), M(R[a], R[b], .5), M(R[a], R[b], 1.0)]


def gothic(w, h, cx, y, hw, ht, g=0):
    """a pointed opening, hw to each side of cx, ht tall, drawn in by g"""
    ys, xs = grid(w, h)
    r = hw - g
    sp = y + g + r * 1.5
    k = (np.abs(xs - cx) <= r) & (ys >= sp) & (ys <= y + ht - 1 - g)
    R_ = r * 1.72
    return k | (ys < sp) & (ys >= y + g) & (np.hypot(xs - (cx - r + R_), ys - sp) <= R_ + .3) & (np.hypot(xs - (cx + r - R_), ys - sp) <= R_ + .3)


# ================================================================ the parsonage
PW, PH, PDX, PFT = 288, 230, 132, 222                                                          # the middle of the steps' foot: the house's foot point
WL0, DK0, DKF, GRD = 200, 200, 208, 217                                                        # where wall meets porch floor, the floor's back and front edges, the ground


RUF = ['#50535f', '#69727f', '#7f8993', '#959fa5']                                                 # four greys far enough apart to be told from one another


def slates(c, k, y0, courses, tone, seed, wd=11):
    """slates as a slater lays them: every course a straight line right across, every joint over the middle of the slate below. The lines carry the roof, the joints
    come second, and the light is tone(x, y), 1 to 3 in RUF, a slate at a time"""
    ys, xs = grid(c.w, c.h)
    y = y0
    for ci, ch in enumerate(courses):
        x = -(ci % 2) * (wd // 2) - seed % wd
        while x < c.w:
            b = k & (ys >= y) & (ys < y + ch) & (xs >= x) & (xs < x + wd)
            if b.any():
                t = tone(x + wd / 2, y + ch / 2)
                c.on(b, RUF[t])
                c.on(b & (xs == x) & (ys >= y + (0 if t > 1 else 3)), RUF[t - 1])
                c.on(b & (ys == y + ch - 1), RUF[max(0, t - 2 + (t == 3))])
            x += wd
        y += ch


def verge(c, ax, ay, half, fall, R, sh, wd=3.2):
    """the boards down the front edges of a steep gable, measured square to the slope, so no line of them breaks into dots. fall: how far the roof comes down"""
    ys, xs = grid(c.w, c.h)
    g = fall / half
    q = (ys - ay - g * np.abs(xs - ax)) / np.sqrt(1 + g * g)
    for s_ in (-1, 1):
        k = (np.abs(xs - ax) <= half) & ((xs < ax) if s_ < 0 else (xs >= ax))
        c.on(k & (q >= 0) & (q < 1.1), sh[5 if s_ < 0 else 2])
        c.on(k & (q >= 1.1) & (q < 2.1), OUT)
        c.on(k & (q >= 2.1) & (q < 2.1 + wd), R[3 if s_ < 0 else 2])
        c.on(k & (q >= 2.1) & (q < 3.1), R[4 if s_ < 0 else 3])
        c.on(k & (q >= 2.1 + wd) & (q < 3.1 + wd), OUT)


def cushions(c, k, foot_, spots, seed):
    """moss as it grows: round cushions heaped in the gutter (row foot_), light on their upper left.
    spots: (x, half-width, how high)"""
    ys, xs = grid(c.w, c.h)
    rng = np.random.default_rng(seed)
    L = []
    for (X, rx, hi) in spots:
        x = X - rx
        while x < X + rx:
            t = 1 - ((x - X) / rx) ** 2
            r = 2.2 + 2.4 * t * rng.uniform(.6, 1.1)
            for q in range(int(1 + t * hi / 4 * rng.uniform(.5, 1))):
                L.append((x + rng.uniform(-1.5, 1.5), foot_ - 1 - q * 3.4, r * (1 - .13 * q)))
            x += r * 1.25
    R = [M(m, '#6d7560', .25) for m in MOS]
    for (x, y, r) in sorted(L, key=lambda q: q[1]):
        d = np.hypot((xs - x) / 1.45, ys - y)
        b = k & (d < r)
        for (m, i_) in ((b, 1), (b & (np.hypot((xs - x + r * .5) / 1.45, ys - y + r * .4) < r * .74), 2), (b & (np.hypot((xs - x + r * .7) / 1.45, ys - y + r * .6) < r * .3) & (r > 2.6), 3)):
            c.on(m, R[i_])


def parsonage(lit_=False):
    """by day: loaves out on the porch, a pie on the sill. By night (lit_): the kitchen lit, and one plate under a cloth set out on the step"""
    c = _parsonage(lit_)
    ref = Cv(PW * 2, PH)
    ref.a[:, :PW], ref.a[:, PW:] = _parsonage(False).a, _parsonage(True).a
    Y.tidy(ref, [c], 8.0)
    few(c, 30, 16, ('#7f9cb0', '#54708c'))                                                              # the blue in her cloth and on the crock
    plant(c)
    return c


def plant(c):
    under(c, GRD, 38, 106)
    under(c, GRD, 158, 268)
    asters(c, 56, GRD + 1, 17, 13, 3)
    asters(c, 88, GRD + 1, 12, 10, 4)
    shrub(c, 180, GRD + 1, 13, 11, 41)
    shrub(c, 212, GRD + 1, 16, 14, 42)
    rose(c)
    shrub(c, 34, GRD + 1, 12, 20, 43)
    shrub(c, 266, GRD + 1, 9, 13, 44)
    sod(c, GRD, 71, 42, 104, tall=.6)
    sod(c, GRD, 72, 160, 262, tall=.6)


PX = (44, 98, 166, 220)                                                                               # the porch's posts


def spandrel(x):
    """how far the flat pointed arch between two posts comes down at x, or None outside the porch"""
    for x0, x1 in zip(PX, PX[1:]):
        if x0 + 3 <= x <= x1 - 3:
            return int(round(1 + 11 * (abs(x - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2.1))
    return None


def parsonage_front(lit_=False):
    """the same picture again, only what goes before somebody standing on the porch: posts, arches, the beam and all that's over it, the planting"""
    c = parsonage(lit_)
    ys, xs = grid(PW, PH)
    k = ys <= 149
    for x in range(PW):
        d = spandrel(x)
        if d is not None:
            k |= (xs == x) & (ys <= 149 + d)
    for x in PX:
        k |= rect(PW, PH, x - 3, 149, x + 3, DKF - 1) | rect(PW, PH, x - 4, 160, x + 4, 162) | rect(PW, PH, x - 4, 192, x + 4, 194)
    b = Cv(PW, PH)                                                                                      # the planting, on glass: whatever it touches is its own
    b.a[:] = c.a
    b.on(np.ones_like(k), '#ff00ff')
    g = b.a.copy()
    plant(b)
    k |= (b.a != g).any(-1)
    c.a[~k] = 0
    return c


def burns_parsonage():
    return rect(PW, PH, 176, 154, 208, 183) | rect(PW, PH, 122, 158, 142, 172) | rect(PW, PH, 238, 193, 258, 193) | rect(PW, PH, 260, 183, 260, 192)


def asters(c, cx, foot, rx, hi, sd):
    """Michaelmas daisies: a green mound with the mauve on its top side"""
    shrub(c, cx, foot, rx, hi, 60 + sd)
    rng = np.random.default_rng(sd)
    A = ['#5a4a74', '#806ca0', '#a996c4', '#d2c4e0']
    for _ in range(int(rx * 1.7)):
        a, b_ = rng.uniform(-1, 1), rng.uniform(.25, 1)
        if a * a + b_ * b_ > 1.05:
            continue
        x, y = int(cx + a * rx), int(foot - b_ * hi) - 2
        i = 1 if a - b_ < -.4 else 0
        c.grid(x - 1, y - 1, ".b.\nbyb\n.a.", {'a': A[i], 'b': A[i + 1 + (rng.random() < .4)], 'y': '#e8bf62'})


def rose(c):
    """the climbing rose at the porch's near corner, hips on it now: up the post and out along the gutter"""
    rng = np.random.default_rng(81)
    r = Cv(c.w, c.h)
    P = [(42 + 5 * np.sin(q * .55) + rng.uniform(-3, 3), 214 - q * 2.3) for q in range(30)]
    P += [(46 + q * 3.0 + rng.uniform(-1, 1), 146 + 2.5 * np.sin(q * .9) - (q < 5) * 2 + rng.uniform(-1, 2)) for q in range(12)]
    P += [(36 - q * 1.2, 150 + q * 3 + rng.uniform(-2, 2)) for q in range(5)]
    for n, (x, y) in enumerate(sorted(P, key=lambda q: -q[1])):
        g = (".cc..\ncbbc.\nbbbba\n.aba.", "..cc.\n.cbbb\ncbbba\n.aa..", ".c.c.\ncbbbc\n.bba.\n..a..")[int(rng.integers(0, 3))]
        i = 1 if x < 44 or y < 148 else 0
        q = Cv(c.w, c.h)
        q.grid(int(x) - 2, int(y) - 2, g, {'a': MOS[max(0, i - 1)], 'b': MOS[i], 'c': MOS[i + 1]})
        e = ndi.binary_dilation(q.m, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)) & ~q.m & r.m
        r.on(e & (grid(c.w, c.h)[0] > y), M(MOS[0], OUT, .5))
        r.over(q)
        if n % 3 == 0:
            r.grid(int(x) - 1 + n % 2, int(y) - 1, "rs\nrr", {'r': RED[2], 's': RED[4]})
    W.ring_out(r)
    c.over(r)


def loaf(c, x, y, v=0):
    """a round one with a cross cut in it, or a long one. x, y: its left foot. 11 px"""
    c.grid(x, y - 6, (".ooooooo...\noddeeddco..\nodcdedccbo.\nodddcddccbo\noccdcccbbbo\n.ooooooooo." if v == 0 else "..oooooooo.\n.oedeedeeco\noeddeddddco\noddcddcdcbo\nobccbccbbbo\n.ooooooooo."),
           {'o': OUT, 'b': CRU[1], 'c': CRU[2], 'd': CRU[3], 'e': CRU[4]})


def _parsonage(lit_):
    w, h = PW, PH
    c = Cv(w, h)
    ys, xs = grid(w, h)
    # ---------------------------------------------------------------- the oven's chimney, against the far end: shouldered, sooted, the oven's own door in its foot
    st = rect(w, h, 236, 34, 258, 142)
    bs = poly(w, h, [(228, GRD), (228, 154), (236, 138), (259, 138), (267, 154), (267, GRD)])
    k = st | bs
    T.brick(c, k, 34, 31)
    c.on(st & (xs < 241), M(BRK[4], BRK[5], .3))
    c.on(st & (xs < 241) & (ys % 4 == 3), BRK[3])
    shade(c, st & (xs > 251) | bs & (xs > 259 - (ys > 170) * 0), .70)
    shade(c, k & (ys < 70) & (nz(w, h, 9, 32) + (70 - ys) / 26 > .62), .62)                                      # soot, down from the top
    for q in range(17):                                                                                 # its shoulders, capped in stone
        for (x, s_) in ((236 - q // 2, 0), (258 + q // 2, 1)):
            c.r(x - (0 if s_ else 1), 138 + q, x + (1 if s_ else 0), 139 + q, STN[2 if s_ else 5])
    c.box(233, 40, 261, 45, BRK[4])                                                                        # its collar and cap, two pots
    c.r(234, 41, 260, 41, BRK[5])
    c.r(253, 42, 260, 44, BRK[2])
    c.box(234, 30, 260, 35, STN[3])
    c.r(235, 31, 259, 31, STN[5])
    c.r(252, 32, 259, 34, STN[2])
    for x in (239, 249):
        c.box(x, 22, x + 7, 30, RED[2])
        c.r(x + 1, 23, x + 2, 29, RED[4])
        c.r(x + 6, 23, x + 6, 29, RED[1])
        c.r(x + 1, 22, x + 6, 22, '#1d1512')
    a = (np.hypot((xs - 248) / 11, (ys - 184) / 10) <= 1) & (ys <= 184) | rect(w, h, 237, 184, 259, 193)                # the oven: a brick arch, one iron door with a handle, not quite shut
    ar = ndi.binary_dilation(a, iterations=4) & (ys < 194)
    c.on(ar, STN[4])
    c.on(ar & (xs > 252), STN[3])
    c.on(ar & (ys <= 184) & (np.degrees(np.arctan2(184 - ys, xs - 248)) % 30 < 5), STN[1])
    c.on(ar & (ys == 189), STN[1])
    c.on(ndi.binary_dilation(a), OUT)
    c.on(a, IRN[1])
    c.on(a & (np.hypot((xs - 248) / 11, (ys - 184) / 10) > .84) & (ys < 184) & (xs < 250), IRN[3])                              # its rim, where the light has it
    c.r(237, 184, 237, 193, IRN[3], a)
    for y in (181, 189):                                                                                 # two straps running to a point
        c.r(238, y, 249, y + 1, IRN[3], a)
        c.r(238, y, 247, y, IRN[4], a)
        c.r(238, y + 2, 248, y + 2, IRN[0], a)
    c.box(251, 183, 253, 190, OAK[4])                                                                      # the handle: a bar of wood, so it can be held
    c.r(251, 184, 251, 189, OAK[5])
    c.r(256, 178, 256, 193, OUT, a)
    c.r(257, 178, 258, 193, FIR[2], a)                                                                    # and the warm, down the open side of it
    c.r(257, 184, 257, 193, FIR[3], a)
    c.box(232, 194, 264, 198, STN[4])                                                                      # its hearthstone
    c.r(233, 195, 263, 195, STN[5])
    c.r(233, 197, 263, 197, STN[2])
    c.r(255, 195, 262, 196, '#d9a06a')
    shade(c, bs & (ys < 172) & (ys > 158) & (np.abs(xs - 248) < 5 + (ys - 158) * .3) & (nz(w, h, 5, 37) > -.5), .66)          # and what smoke gets out
    # ---------------------------------------------------------------- the house: its wall
    wl = rect(w, h, 40, 100, 226, WL0)
    boards(c, wl, ROS, 33, step=6)
    # ---- the main roof: one slope, slates from the church, a long worn tongue under the ridge
    rf = poly(w, h, [(62, 40), (204, 40), (232, 92), (240, 104), (26, 104), (34, 92)])
    slates(c, rf, 43, (9, 9, 9, 9, 8, 9, 8), lambda x, y: 2 if (x - 62) / 160 + (y - 43) / 78 < .62 else 1, 3)
    cushions(c, rf, 104, ((67, 24, 6), (196, 17, 5)), 12)
    c.r(62, 40, 204, 41, SLT[5])                                                                           # the ridge
    c.r(62, 42, 204, 42, SLT[1])
    shade(c, rf & poly(w, h, [(132, 43), (152, 43), (212, 104), (150, 104)]), .74)                                  # the gable's shade, thrown down it to the right
    c.on(edge(rf), OUT)
    c.r(28, 105, 238, 108, CRM[3])                                                                         # the eaves board
    c.r(28, 105, 238, 105, CRM[4])
    c.r(28, 108, 238, 108, CRM[1])
    c.r(27, 109, 239, 109, OUT)
    c.r(27, 104, 27, 109, OUT)
    c.r(239, 104, 239, 109, OUT)
    shade(c, wl & (ys > 109) & (ys < 116), .70)
    # ---- the gable over the door
    ax, ay, half = PDX, 26, 47
    fn = lambda d: slope(np.abs(d), half, 82)

    def gt(D):
        return 4.0 if D < 0 else 1.6
    gm = laid(c, ax, ay, half, fn, 12, SLT, 34, gt, step=7, moss=.5)
    c.on(gm & (np.abs(xs - ax) < 1.5), SLT[5])
    c.on(edge(gm), OUT)
    top = np.floor(ay + fn(xs - ax))
    gw = (np.abs(xs - ax) <= 41) & (ys >= top) & (ys <= 108)
    g_ = Cv(w, h)
    boards(g_, gw, ROS, 35, step=6, base=4)
    shade(g_, gw & (ys < top + 14), .78)
    c.over(g_)
    c.on(gw & (ys == 108), OUT)
    c.r(ax - 41, 104, ax + 41, 107, CRM[3])
    c.r(ax - 41, 104, ax + 41, 104, CRM[4])
    c.r(ax - 41, 107, ax + 41, 107, CRM[1])
    # its window: pointed, like the church's
    fr = gothic(w, h, ax, 54, 13, 46)
    c.on(ndi.binary_dilation(fr), OUT)
    c.on(fr, CRM[3])
    c.on(fr & (xs < ax - 9), CRM[4])
    c.on(fr & (xs > ax + 9), CRM[2])
    gl = gothic(w, h, ax, 54, 13, 46, 3)
    c.on(ndi.binary_dilation(gl) & fr, OUT)
    c.on(gl, GLS[0])
    c.on(gl & (ys < 66), GLS[1])
    for q in range(36):                                                                                 # white curtains, drawn; at night one is held back, by three fingers
        y = 62 + q
        d = 9 if not lit_ or y < 78 else 9 - min(5, (y - 76) // 2) if y < 89 else min(9, 4 + (y - 88))
        c.r(ax - 10, y, ax - 10 + d, y, CRM[2], gl)
        c.r(ax + 1, y, ax + 10, y, CRM[2], gl)
        for x in (ax - 8, ax - 5, ax + 3, ax + 6, ax + 9):
            if x > ax or x <= ax - 10 + d:
                c.px(x, y, CRM[1], gl)
        for x in (ax - 7, ax + 4):
            c.px(x, y, CRM[3], gl)
    if lit_:
        for y in (83, 85, 87):
            c.r(ax - 5, y, ax - 2, y, '#f0c4a0', gl)
            c.r(ax - 6, y + 1, ax - 5, y + 1, '#8a6a5c', gl)
    c.r(ax - 10, 76, ax + 10, 76, CRM[3], gl)
    c.r(ax - 10, 77, ax + 10, 77, CRM[1], gl)
    c.box(ax - 16, 99, ax + 16, 103, CRM[3])
    c.r(ax - 15, 100, ax + 15, 100, CRM[4])
    # its boards, cut in a row of drops; a spike on the point
    t = Cv(w, h)
    verge(t, ax, ay, half, 82, CRM, SLT)
    pn = gw & (ys < 49)                                                                                  # boarded across under the point, one round hole through it
    t.on(pn & ~t.m, CRM[2])
    t.on(pn & (ys == 47) & (t.a[..., 3] > 0) & (np.abs(xs - ax) < 11), CRM[1])
    t.on(gw & (ys == 48), OUT)
    t.on(ell(w, h, ax, 42, 2.6, 2.6), OUT)
    t.a[109:] = 0
    t.on(t.m & (ys == 108) & (np.abs(xs - ax) > 42), OUT)
    c.over(t)
    f = Cv(w, h)
    f.grid(ax - 4, ay - 24, "...aab...\n...aab...\n...aab...\naaaaaaaab\nbaabaabbb\n...aab...\n...aab...\n...aab...\n...aab...\n...aab...\n..aaabb..\n..aaabb..\n.aaaabbb.", {'a': CRM[4], 'b': CRM[2]})
    W.ring_out(f)
    f.a[ay - 11:] = 0
    c.over(f)
    # ---------------------------------------------------------------- under the porch: everything a step down
    sh = wl & (ys > 146)
    shade(c, sh, .84)
    # the study, its blind down
    casement(c, 56, 156, 84, 183, 0)
    g = rect(w, h, 59, 159, 81, 180)
    c.on(g, GLS[0])
    c.on(g & (ys < 172), CRM[1] if not lit_ else CRM[0])                                                      # the blind
    c.on(g & (ys % 4 == 0) & (ys < 172), CRM[0])
    c.r(69, 172, 71, 174, CRM[2])
    for (x, hh, K) in ((60, 6, RED[1]), (63, 5, GRN[2]), (66, 6, '#5a4a30'), (73, 5, '#3a3344'), (76, 6, RED[1])):                    # and books stood behind it
        c.r(x, 181 - hh, x + 1, 180, K, g)
    bars(c, 59, 159, 81, 180)
    # the kitchen: two casements, pans, a rack; a check frill along the top
    casement(c, 173, 154, 211, 184, 1)
    g = rect(w, h, 176, 157, 208, 181)
    if not lit_:
        c.on(g, DRK[1])
        c.on(g & (np.abs(xs + ys - 372) < 5), GLS[1])
        c.on(g & (np.abs(xs + ys - 358) < 2), GLS[1])
    else:
        q = np.clip(np.floor((np.hypot(xs - 186, (ys - 164) * 1.3) + nz(w, h, 4, 36) * 5) / 11), 0, 2).astype(int)
        for z in range(3):
            c.on(g & (q == z), LIT[(4, 3, 2)[z]])
    B_ = (OAK[2], OAK[4]) if not lit_ else (OAK[1], OAK[2])
    for x in (180, 187, 199):                                                                             # a shelf of plates, stood on edge, and the blue jug
        e = ell(w, h, x, 167, 3.2, 3.2)
        c.on(e & g, CRM[4] if not lit_ else CRM[2])
        c.on(e & g & (xs + ys > x + 169), CRM[2] if not lit_ else CRM[1])
    c.grid(203, 164, "bbb..\nbcb.b\nbcbbb\nbcb..\nbbb..\nbbb..\nbbb..", {'b': '#54708c' if not lit_ else '#8a4a2c', 'c': '#7f9cb0' if not lit_ else '#a8622e'}, g)
    c.r(176, 171, 208, 171, B_[1], g)
    c.r(176, 172, 208, 172, B_[0], g)
    c.r(176, 180, 208, 181, B_[1], g)                                                                       # the rack
    for x in (177, 187, 199):
        c.grid(x, 175, ".ddeed.\nddddddc\ncddccbb\nbbbbbbb\nbbbbbbb", {'b': CRU[1] if not lit_ else CRU[0], 'c': CRU[2] if not lit_ else CRU[1], 'd': CRU[3] if not lit_ else CRU[1], 'e': CRU[4] if not lit_ else CRU[2]}, g)
    for x in range(176, 209):
        for y in range(157, 162 + (x // 4) % 2):
            c.px(x, y, (RED[2], CRM[3])[(x // 3 + (y - 157) // 3) % 2] if not lit_ else (RED[3], LIT[3])[(x // 3 + (y - 157) // 3) % 2], g)
    c.r(191, 157, 193, 181, CRM[2])
    c.r(191, 157, 191, 181, CRM[3])
    # ---- the door: the church's red
    c.box(115, 150, 149, WL0, CRM[2])
    c.r(116, 151, 148, 151, CRM[3])
    c.r(116, 151, 117, WL0, CRM[3])
    c.r(147, 152, 148, WL0, CRM[1])
    c.box(119, 154, 145, WL0, RED[1])
    c.r(120, 155, 144, 155, RED[3])
    c.r(120, 155, 120, WL0, RED[2])
    fl = gothic(w, h, 132, 157, 9, 17)
    c.on(ndi.binary_dilation(fl), OUT)
    c.on(fl, GLS[1] if not lit_ else DIM[2])
    c.on(fl & (ys < 163), GLS[2] if not lit_ else DIM[1])
    c.r(131, 157, 132, 173, RED[1], fl)                                                                    # its bars make a cross; they were made to
    c.r(120, 164, 144, 165, RED[1], fl)
    for x0 in (122, 134):                                                                                # two tall panels
        c.r(x0, 178, x0 + 8, 195, RED[0])
        c.r(x0 + 1, 179, x0 + 8, 195, RED[2])
        c.r(x0 + 1, 179, x0 + 7, 194, M(RED[1], RED[2], .5))
    c.r(141, 180, 142, 183, BRS[2])
    c.px(141, 180, BRS[3])
    b = Cv(w, h)                                                                                         # by the door, the hymns for Sunday
    b.on(poly(w, h, [(103, 163), (107.5, 157), (108.5, 157), (113, 163), (113, 180), (103, 180)]), OAK[0])
    b.on(b.m & (xs == 103), OAK[2])
    b.on(b.m & (ys < 164) & (xs + ys < 268), OAK[2])
    N = {'1': ".a.aa..a..a.aaa", '2': "aa...a.a.a..aaa", '3': "aa...a.a...aaa.", '9': "aaaa.aaaa..aaa.", '0': "aaaa.aa.aa.aaaa", '7': "aaa..a.a..a..a."}
    for (t_, y) in (('23', 165), ('90', 173)):
        for q, z in enumerate(t_):
            b.grid(105 + q * 4, y, '\n'.join(N[z][i:i + 3] for i in range(0, 15, 3)), {'a': CRM[4]})
    W.ring_out(b)
    c.over(b)
    # ---- the floor, its front, the lattice
    c.r(34, DK0, 232, DKF, DCK[3])
    c.r(34, DK0, 232, DK0 + 1, DCK[1])
    c.r(34, DK0 + 2, 232, DK0 + 2, DCK[2])
    for x in range(41, 232, 11):
        c.r(x, DK0 + 1, x, DKF - 1, DCK[2])
    c.r(34, DKF - 1, 232, DKF, DCK[5])
    c.r(34, DKF + 1, 232, GRD, '#2b2024')
    for x in range(36, 232):
        for y in range(DKF + 2, GRD + 1):
            if (x + y) % 6 == 0 or (x - y) % 6 == 0:
                c.px(x, y, CRM[1] if x < 150 else CRM[0])
    c.r(34, DKF + 1, 232, DKF + 1, DCK[1])
    c.on(edge(rect(w, h, 33, DK0, 233, GRD + 1)) & (ys > DK0), OUT)
    # the porch's roof
    pr = poly(w, h, [(42, 118), (224, 118), (234, 142), (32, 142)])
    slates(c, pr, 119, (8, 8, 8), lambda x, y: 3 if x < 178 - (y - 119) * 1.6 else 2 if x < 220 else 1, 7)
    cushions(c, pr, 143, ((208, 15, 7), (150, 7, 3)), 15)
    c.r(42, 118, 224, 118, SLT[1])
    c.on(edge(pr), OUT)
    c.r(33, 143, 233, 148, CRM[3])                                                                         # its beam
    c.r(33, 143, 233, 144, CRM[4])
    c.r(33, 148, 233, 148, CRM[1])
    c.r(32, 149, 234, 149, OUT)
    c.r(32, 142, 32, 149, OUT)
    c.r(234, 142, 234, 149, OUT)
    # posts, and between them the flat pointed arches, cut out of board
    for x0, x1 in zip(PX, PX[1:]):
        m_, hf = (x0 + x1) / 2, (x1 - x0) / 2
        for x in range(x0 + 3, x1 - 2):
            d = spandrel(x)
            c.r(x, 149, x, 148 + d, CRM[3] if x < m_ else CRM[2])
            c.px(x, 149 + d, OUT)
            c.px(x, 148 + d, CRM[4] if x > m_ else CRM[1])
        for s_ in (-1, 1):                                                                              # a round hole in each spandrel
            x = int(m_ + s_ * (hf - 7))
            c.r(x - 1, 151, x + 1, 153, OUT)
    for x in PX:
        c.r(x - 3, 149, x + 3, DKF - 1, OUT)
        c.r(x - 2, 149, x + 2, DKF - 2, CRM[3])
        c.r(x - 2, 149, x - 1, DKF - 2, CRM[4])
        c.r(x + 2, 149, x + 2, DKF - 2, CRM[1])
        for y in (160, 192):
            c.r(x - 3, y, x + 3, y + 2, CRM[3])
            c.r(x - 3, y, x + 3, y, CRM[4])
            c.r(x - 3, y + 2, x + 3, y + 2, CRM[1])
            c.r(x - 4, y, x - 4, y + 2, OUT)
            c.r(x + 4, y, x + 4, y + 2, OUT)
    # ---- the steps: hers, scrubbed, their edges whitened; the middle one has a dip you learn about
    for q, (y, e) in enumerate(((DKF, 0), (DKF + 5, 2), (DKF + 10, 4))):
        x0, x1 = 110 - e, 154 + e
        c.r(x0 - 1, y - 1, x1 + 1, min(PFT, y + 6), OUT)
        c.r(x0, y, x1, y + 2, STN[4])
        c.r(x0, y, x1, y, STN[5])
        c.r(x0, y + 2, x1, y + 2, '#efe8d6')
        c.r(x0, y + 3, x1, min(PFT - 1, y + 5), STN[2])
        if q == 1:
            c.r(124, y, 140, y, STN[3])
            c.r(122, y + 2, 142, y + 2, STN[3])
            c.r(122, y + 3, 142, y + 3, '#efe8d6')
    c.r(105, PFT, 159, PFT, OUT)
    # ---------------------------------------------------------------- what's out on the boards
    t = Cv(w, h)                                                                                        # a trestle under the study window
    t.r(52, 190, 92, 192, OAK[4])
    t.r(52, 190, 92, 190, OAK[5])
    t.r(52, 192, 92, 192, OAK[2])
    for x in (55, 87):
        t.r(x, 193, x + 2, 205, OAK[2])
        t.r(x, 193, x, 205, OAK[3])
    t.r(58, 200, 86, 201, OAK[1])
    W.ring_out(t)
    for (x, y, L, K) in ((55, 187, 14, RED[1]), (56, 184, 12, '#3f5a50'), (55, 181, 11, '#4a4060')):                  # hymn books, waiting to go up the hill
        t.box(x, y, x + L, y + 3, CRM[3])
        t.r(x, y, x + L, y, K)
        t.r(x, y + 1, x + 1, y + 2, K)
        t.r(x + 2, y + 2, x + L - 1, y + 2, CRM[1])
    t.grid(72, 182, "...hhhhkkk...\n...hhkkkkk...\n...hkkkkkk...\n...hkkkkkk...\n...bbbbbbb...\nhhhhhkkkkkkkk\n.hkkkkkkkkkk.", {'h': '#6b6580', 'k': '#35303e', 'b': '#8a5a3c'})
    W.ring_out(t)
    c.over(t)
    p = Cv(w, h)                                                                                        # the one that's spoken for: on a plate by itself, under a cloth
    X, Y0 = (104, 191) if not lit_ else (137, 198)
    p.on(ell(w, h, X + 6.5, Y0 + 7, 6.6, 7.4) & (ys < Y0 + 7), '#fffaf0')
    u = (xs - X) // 2 % 2 + (ys - Y0) // 2 % 2
    p.on(p.m & (u == 1), '#e09a84')
    p.on(p.m & (u == 2), RED[3])
    p.on(p.m & (xs - X + (ys - Y0) * .4 > 11.4), RED[2])
    p.r(X, Y0 + 7, X + 13, Y0 + 7, '#c9d2d6')
    p.r(X + 2, Y0 + 8, X + 11, Y0 + 8, '#8a98a4')
    W.ring_out(p)
    c.over(p)
    if not lit_:                                                                                          # a pie, on the sill to cool
        p = Cv(w, h)
        p.grid(194, 178, "...edede...\n.deddddded.\ndcdedcdedcd\n.aaaaaaaab.\n..aaaaaab..", {'e': CRU[4], 'd': CRU[3], 'c': CRU[1], 'a': '#a9b2b8', 'b': '#6e7884'})
        W.ring_out(p)
        c.over(p)
    b = Cv(w, h)                                                                                        # the broom by the door
    b.r(155, 160, 156, 188, OAK[3])
    b.r(155, 160, 155, 188, OAK[5])
    b.on(poly(w, h, [(153, 188), (158, 188), (161, 203), (151, 203)]), HAY[2])
    b.on(poly(w, h, [(153, 188), (155, 188), (154, 203), (151, 203)]), HAY[3])
    b.r(153, 190, 158, 190, RED[2])
    for x in (153, 156, 159):
        b.r(x, 196, x, 203, HAY[1])
    W.ring_out(b)
    c.over(b)
    j = Cv(w, h)                                                                                        # a crock with a plate on it
    j.on(rect(w, h, 178, 193, 188, 204) | ell(w, h, 183, 194, 5.6, 2), CRM[2])
    j.r(178, 193, 180, 204, CRM[3])
    j.r(187, 194, 188, 204, CRM[1])
    j.r(178, 197, 188, 198, '#54708c')
    j.on(ell(w, h, 183, 192, 6.6, 1.8), CRM[4])
    W.ring_out(j)
    c.over(j)
    W.ring_out(c)
    c.a[:, :12] = 0
    return c


def casement(c, x0, y0, x1, y1, k=0):
    """a window's boards and sill"""
    c.box(x0 - 1, y0 - 1, x1 + 1, y1 + 1, CRM[2])
    c.r(x0, y0, x1, y0, CRM[4])
    c.r(x0, y0, x0 + 1, y1, CRM[3])
    c.r(x1, y0 + 1, x1, y1, CRM[1])
    c.r(x0 + 2, y0 + 2, x1 - 2, y1 - 2, OUT)
    c.box(x0 - 3, y1, x1 + 3, y1 + 4, CRM[3])
    c.r(x0 - 2, y1 + 1, x1 + 2, y1 + 1, CRM[4])
    c.r(x0 - 2, y1 + 3, x1 + 2, y1 + 3, CRM[1])


def bars(c, x0, y0, x1, y1):
    m = (x0 + x1) // 2
    c.r(m, y0, m + 1, y1, CRM[2])
    c.r(m, y0, m, y1, CRM[3])
    y = y0 + (y1 - y0) // 2
    c.r(x0, y, x1, y, CRM[2])


# ================================================================ the forge
RW, RH, RDX, RFT = 292, 214, 138, 200                                                          # the mouth's middle is where you go in


FIRE = {'day': 2, 'late': 2, 'night': 1, 'cold': 0}


def forge(state='day', fire=None):
    """Brannock's. day: both doors back. night: shut. fire: 0 out, the coals black; 1 banked, the coals orange; 2 up; 3 with the bellows on it.
    Shut, there's 0 and there's a line of it between the doors"""
    fire = FIRE[state] if fire is None else fire
    L = [('day', 2), ('day', 0), ('day', 1), ('day', 3), ('night', 1), ('night', 0)]
    ref = Cv(RW * len(L), RH)
    for q, k in enumerate(L):
        ref.a[:, RW * q:RW * (q + 1)] = _forge(*k).a
    c = _forge(state, fire)
    Y.tidy(ref, [c], 8.0)
    open_ = state in ('day', 'late')
    under(c, RFT, 20, 63 if open_ else 82)
    under(c, RFT, 213 if open_ else 194, 272)
    shrub(c, 24, RFT + 1, 10, 18, 51)
    shrub(c, 270, RFT + 1, 9, 12, 52)
    sod(c, RFT, 81, 26, 62 if open_ else 74, tall=.6)
    return c


def coals(fire, state='day'):
    """what the fire lights and nothing else, to lay over forge(state, 0) at the same foot"""
    c, o = forge(state, fire), forge(state, 0)
    c.a[(c.a == o.a).all(-1)] = 0
    return c


def fire_only(fire, state='day'):
    """of all that, the part that is fire: it stays as bright when the dark is laid over the rest"""
    c = coals(fire, state)
    L_ = Y.lab(c.a[..., :3].reshape(-1, 3)).reshape(RH, RW, 3)
    hot = np.min([np.linalg.norm(L_ - Y.lab(np.array([Y.rgb(q)]))[0], axis=-1) for q in FIR], axis=0) < 9
    c.a[~hot] = 0
    return c


def burns_forge(state='day'):
    return fire_only(FIRE[state], state).m


def rubble(c, k, R, seed, course=9, base=3):
    """dressed stone in rough courses, no two of a length: one tone, a joint a step and a half under it, a lip of light on the odd one"""
    ys, xs = np.nonzero(k)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    rng = np.random.default_rng(seed)
    f = nz(c.w, c.h, 40, seed)
    c.on(k, M(R[base - 1], R[base - 2], .5))
    y = y0
    while y <= y1:
        hh = course + int(rng.integers(-2, 3))
        x = x0 - int(rng.integers(0, 14))
        while x <= x1:
            L = int(rng.choice([9, 11, 13, 16, 19]))
            v = f[min(c.h - 1, y + 3), min(c.w - 1, max(0, x + 5))]
            t = M(R[base], R[base + 1], .45) if v > .22 else M(R[base], R[base - 1], .4) if v < -.24 else R[base]
            q = rng.random()
            t = M(t, R[base + 1], .35) if q < .12 else M(t, R[base - 1], .35) if q > .90 else t
            b = k & rect(c.w, c.h, max(0, x), y, min(c.w - 1, x + L - 2), min(c.h - 1, y + hh - 2)) if x + L - 2 >= 0 else np.zeros_like(k)
            c.on(b, t)
            if rng.random() < .45:
                c.r(x + 1, y, x + L - 4, y, M(t, R[base + 1], .7), k)
            for (X, V) in ((x, y), (x + L - 2, y), (x, y + hh - 2), (x + L - 2, y + hh - 2)):                    # corners knocked off
                if rng.random() < .4:
                    c.px(X, V, M(R[base - 1], R[base - 2], .5), k)
            x += L
        y += hh


def tiles(c, k, v, R, tone, seed, tw=9, ch=8):
    """plain clay tiles, each course half a tile on from the last, their feet rounded; tone(x, course) as in Y.shakes"""
    ys, xs = grid(c.w, c.h)
    rng = np.random.default_rng(seed)
    v = np.floor(v)
    c.on(k, R[1])
    for ci in range(int(v[k].max()) // ch + 1):
        x = -(ci % 2) * (tw // 2) - int(rng.integers(0, 2))
        while x < c.w:
            b = k & (v >= ci * ch) & (v < ci * ch + ch) & (xs >= x) & (xs < x + tw)
            if b.any():
                t = int(np.clip(tone(x + tw // 2, ci), 0, 4))
                q = v - ci * ch
                ft = ch - 1 - (np.abs(xs - x - tw / 2 + .5) > tw / 2 - 1.6)                                         # the foot, its corners off
                c.on(b & (q < ft), R[t])
                c.on(b & (q == 0), M(R[t], R[max(0, t - 1)], .8))
                c.on(b & (q >= ft), R[max(0, t - 2)])
                c.on(b & (xs == x) & (q < ft), R[max(0, t - 1)])
            x += tw


_FG = {}


def _forge(state, fire=0):
    k = (state in ('day', 'late'), fire)                                                               # it's asked for a good many times over
    if k not in _FG:
        _FG[k] = _forge_(state, fire).a
    c = Cv(RW, RH)
    c.a[:] = _FG[k]
    return c


def _forge_(state, fire):
    w, h = RW, RH
    c = Cv(w, h)
    ys, xs = grid(w, h)
    open_ = state in ('day', 'late')
    n = nz(w, h, 11, 42) + .5 * nz(w, h, 4, 43)
    # ---------------------------------------------------------------- the roof: clay tiles, the ridge sagging where its beam's tired, smoked black round the chimney
    top = 64 + 6 * np.exp(-((xs - 62) / 26.0) ** 2)
    rf = (ys >= top) & (ys <= 126) & (xs >= 38 - (ys - 62) * .40) & (xs <= 256 + (ys - 62) * .32)
    v = np.where(rf, (ys - top) / np.maximum(1, 127 - top) * 64, 0)
    Q_ = [TER[0], M(TER[0], TER[1], .5), M(TER[1], TER[2], .15), M(TER[1], TER[2], .62), M(TER[2], TER[3], .25)]
    tiles(c, rf, v, Q_, lambda x, ci: 4 if ci < 4.4 - abs(x - 62) / 12 else 3, 4)
    cushions(c, rf, 128, ((40, 24, 10),), 19)
    c.on(rf & (np.floor(ys - top) < 4), TER[4])                                                              # ridge tiles
    c.on(rf & (np.floor(ys - top) < 1), TER[5])
    c.on(rf & (np.floor(ys - top) < 4) & (xs % 13 == 4), TER[1])
    c.on(rf & (np.floor(ys - top) == 4), TER[0])
    shade(c, rf & (np.hypot((xs - 222) / 46, (ys - 74) / 40) + n * .10 < 1), .74)
    shade(c, rf & (np.hypot((xs - 224) / 36, (ys - 70) / 28) + n * .10 < 1), .72)
    c.on(edge(rf), OUT)
    # ---------------------------------------------------------------- the wall
    wl = rect(w, h, 26, 127, 268, RFT)
    rubble(c, wl, ASH, 41)
    shade(c, wl & (ys < 137), .66)                                                                        # the eave's shade
    shade(c, wl & (xs > 246 + (np.floor(ys / 9) % 2) * 6), .78)
    c.on(edge(wl | rf), OUT)
    c.r(24, 126, 270, 126, OUT)
    for x in range(30, 268, 20):
        c.box(x, 127, x + 5, 132, OAK[2])
        c.r(x + 1, 128, x + 4, 128, OAK[4])
    # ---- the chimney: it was here before the roof was
    st = poly(w, h, [(192, 126), (195, 62), (202, 38), (204, 14), (240, 14), (242, 38), (249, 62), (252, 126)])
    ch = Cv(w, h)
    rubble(ch, st, ASH, 44, course=10)
    for y in range(0, 127):                                                                               # turned from the light down its right side, lit down its left
        r = np.nonzero(st[y])[0]
        if len(r):
            z = (y // 10 % 2) * 4
            ch.r(int(r[0]), y, int(r[0]) + 4, y, M(ASH[4], ASH[5], .3), st)
            q = np.zeros_like(st)
            q[y, int(r[-1]) - 15 - z:] = True
            shade(ch, q & st, .60)
    shade(ch, st & (ys < 38), .60)                                                                         # the top of it black, and the black run down a little way, further in the middle
    shade(ch, st & (ys >= 38) & (ys < 50 + 10 * np.exp(-((xs - 220) / 12.0) ** 2) + nz(w, h, 7, 48) * 5), .74)
    for y, x0, x1 in ((38, 202, 242), (62, 195, 249)):
        ch.r(x0 - 2, y, x1 + 2, y + 3, ASH[4 if y > 40 else 3])
        ch.r(x0 - 2, y, x1 + 2, y, ASH[5 if y > 40 else 4])
        ch.r(x1 - 14, y + 1, x1 + 2, y + 3, ASH[2 if y > 40 else 1])
        ch.r(x0 - 2, y + 4, x1 + 2, y + 4, ASH[0], st)
    ch.r(200, 8, 244, 14, ASH[2])
    ch.r(200, 8, 244, 9, ASH[3])
    ch.r(228, 10, 244, 14, ASH[1])
    ch.r(207, 4, 237, 8, ASH[1])
    ch.r(209, 4, 235, 5, '#120e14')
    W.ring_out(ch)
    ch.a[106:] = 0
    k = rf & poly(w, h, [(250, 66), (270, 92), (270, 116), (258, 116), (250, 106)])                              # what it throws on the tiles
    shade(c, k, .66)
    for q in range(5):                                                                                   # lead: a step let in under each course of tile, up both sides of it
        y = 72 + q * 7
        for (x0, x1) in ((195 - (y - 62) // 21 - 5, 195 - (y - 62) // 21 - 1), (249 + (y - 62) // 21 + 1, 249 + (y - 62) // 21 + 5)):
            ch.r(x0, y, x1, y + 6, IRN[2 if x0 < 220 else 1])
            ch.r(x0, y, x1, y, IRN[4 if x0 < 220 else 2])
            ch.r(x0, y + 7, x1, y + 7, OUT)
    c.over(ch)
    for x in range(187, 257):                                                                            # and an apron of it over the tiles in front, dressed down into them
        e = 112 + (x // 9 % 2)
        c.r(x, 105, x, e, IRN[2] if x < 236 else IRN[1])
        c.px(x, e + 1, OUT)
    c.r(187, 105, 256, 105, OUT)
    c.r(187, 106, 235, 106, IRN[4])
    c.r(187, 105, 187, 112, OUT)
    c.r(256, 105, 256, 112, OUT)
    shade(c, rf & (ys > 112) & (ys < 118) & (xs > 188) & (xs < 262), .74)
    # ---------------------------------------------------------------- the gable over the mouth: stone, coped; its own bit of roof behind it
    ax, ay, half = RDX, 44, 58
    fn = lambda d: 84 * np.abs(d) / half
    gm = laid(c, ax, ay, half, fn, 13, TER, 46, lambda D: 3.4 if D < 0 else 1.6, step=8)
    c.on(gm & (np.abs(xs - ax) < 1.5), TER[5])
    c.on(edge(gm), OUT)
    edge_ = np.floor(ay + fn(xs - ax))
    gw = (np.abs(xs - ax) <= 54) & (ys >= edge_) & (ys <= RFT)
    g_ = Cv(w, h)
    rubble(g_, gw, ASH, 47)
    c.over(g_)
    c.r(ax - 54, 128, ax - 54, RFT, OUT)
    c.r(ax + 54, 128, ax + 54, RFT, OUT)
    shade(c, rect(w, h, ax + 55, 127, ax + 63, RFT) & (xs < ax + 63 - (ys < 140) * 0), .70)                            # it stands out a foot from the rest
    cp = Cv(w, h)
    g = 84 / half
    q = (ys - ay - g * np.abs(xs - ax)) / np.sqrt(1 + g * g)
    for s_ in (-1, 1):
        k = (np.abs(xs - ax) <= half) & ((xs < ax) if s_ < 0 else (xs >= ax)) & (q > -.8) & (q < 3.6)
        cp.on(k, ASH[4 if s_ < 0 else 2])
        cp.on(k & (q < .5), ASH[5 if s_ < 0 else 3])
        cp.on(k & (np.floor(np.abs(xs - ax)) % 12 == 7), ASH[2 if s_ < 0 else 1])
    for s_ in (-1, 1):                                                                                   # kneelers
        cp.r(ax + s_ * 57 - 5, 125, ax + s_ * 57 + 5, 132, ASH[4 if s_ < 0 else 2])
        cp.r(ax + s_ * 57 - 5, 125, ax + s_ * 57 + 5, 126, ASH[5 if s_ < 0 else 3])
    cp.r(ax - 4, ay - 6, ax + 4, ay + 2, ASH[4])
    cp.r(ax - 4, ay - 6, ax + 4, ay - 5, ASH[5])
    cp.r(ax + 2, ay - 4, ax + 4, ay + 2, ASH[2])
    W.ring_out(cp)
    c.over(cp)
    # ---------------------------------------------------------------- the mouth: a stone arch, low and wide
    a = (np.hypot((xs - RDX) / 40, (ys - 148) / 33) <= 1) & (ys <= 148) | rect(w, h, 98, 148, 178, RFT)
    vo = ((np.hypot((xs - RDX) / 49, (ys - 148) / 43) <= 1) & (ys <= 148) | rect(w, h, 89, 148, 187, RFT)) & ~a
    an = np.arctan2(148 - ys, xs - RDX)
    jt = (ys <= 148) & (np.floor(an / np.pi * 13 + .5) != np.floor((an + .055) / np.pi * 13 + .5)) | (ys > 148) & ((ys - 148) % 13 == 0)
    dk = (xs > RDX + 16) & (ys < 148) | (xs > 170)
    shade(c, gw & ~a & (np.abs(xs - RDX) < 34) & (ys > 97) & (ys < 112), .74)
    c.on(vo, M(ASH[3], ASH[4], .6))
    c.on(vo & dk, M(ASH[2], ASH[3], .6))
    c.on(vo & jt, ASH[1])
    shade(c, vo & (ys < 128 + n * 12), .58)                                                                    # smoke has come out under it for ninety years
    c.on((edge(vo | a) | edge(a)) & (ys < RFT), OUT)
    in_ = ndi.binary_erosion(a, np.ones((3, 3), bool), border_value=1)
    c.on(a, OUT)
    k = Cv(w, h)
    if open_:
        _hearth(k, in_, xs, ys, fire)
        c.over(k)
        warm(c, vo & ~edge(vo | a), n, fire)
    else:
        for (x0, s_) in ((99, 0), (138, 1)):                                                               # two leaves, plank and iron
            lf = in_ & (xs >= x0) & (xs <= x0 + 39)
            c.on(lf, OAK[2])
            for x in range(x0, x0 + 40, 7):
                c.r(x, 100, x, RFT, OAK[1], lf)
                c.r(x + 1, 100, x + 1, RFT, OAK[3], lf)
            shade(c, lf & (ys < 124), .74)
            for y in (142, 184):
                x_ = (x0, x0 + 29) if not s_ else (x0 + 10, x0 + 39)
                c.r(x_[0], y, x_[1], y + 2, IRN[1], lf)
                c.r(x_[0], y, x_[1], y, IRN[3], lf)
        if fire:
            near = lambda y: abs(y - 160)
            for y in range(116, RFT - 2):                                                                   # first what the seam throws on the boards either side
                z = 7 - near(y) / 7
                for x in range(int(137 - z), int(139 + z)):
                    if in_[y, x] and z > 1:
                        c.a[y, x, :3] = Y.rgb(M('#%02x%02x%02x' % tuple(int(q) for q in c.a[y, x, :3]), FIR[1], .42 if abs(x - 137.5) < z * .45 else .20))
            for y in range(124, RFT - 2):                                                                   # then the seam itself
                z = near(y)
                c.r(137 if z < 24 else 138, y, 138, y, FIR[4] if z < 7 else FIR[3] if z < 15 else FIR[2] if z < 25 else FIR[1] if z < 34 else FIR[0], in_)
            for x in range(100, 177):                                                                       # and under the doors, most of it in front of the hearth
                z = abs(x - 146)
                c.r(x, RFT - 2, x, RFT - 1, FIR[3] if z < 9 else FIR[2] if z < 19 else FIR[1] if z < 30 else FIR[0], in_)
            for (x, y0, y1, K) in ((152, 151, 167, 1), (159, 154, 163, 0), (127, 154, 166, 0)):                # joints that have opened, the nearest the brightest
                c.r(x, y0, x, y1, FIR[K], in_)
        for x in (130, 142):
            c.r(x, 160, x + 3, 169, IRN[2])
            c.r(x, 160, x, 169, IRN[4])
    if open_:                                                                                             # the leaves, folded back on the wall
        for (xh, s_) in ((87, -1), (189, 1)):                                                              # hung at xh, swung out toward us: as tall at every board as when they're shut
            f = np.clip((xs - xh) * s_ / 22, 0, 1)
            up = 148 - 33 * np.sqrt(np.clip(1 - (1 - f) ** 2, 0, 1)) + 8 * f
            lf = ((xs - xh) * s_ >= 0) & ((xs - xh) * s_ <= 22) & (ys >= up) & (ys <= RFT - 2 + 8 * f)
            c.on(ndi.binary_dilation(lf), OUT)
            c.on(lf, OAK[3 if s_ < 0 else 2])
            for q in range(3, 22, 4):
                c.on(lf & (xs == xh + s_ * q), OAK[1])
                c.on(lf & (xs == xh + s_ * q + 1), OAK[4 if s_ < 0 else 3])
            for y in (150, 188):                                                                        # this is the inside: two ledges and a brace, no iron
                b = lf & (ys >= y + 8 * f - 4 * (y < 160) * f) & (ys < y + 4 + 8 * f - 4 * (y < 160) * f)
                c.on(b, OAK[2 if s_ < 0 else 1])
                c.on(b & ~np.roll(b, 1, 0), OAK[4 if s_ < 0 else 3])
                c.on(~b & np.roll(b, 1, 0) & lf, OAK[0])
            b = lf & (np.abs(ys - (190 - 36 * f)) < 2.2) & (ys > 154 + 4 * f) & (ys < 188 + 8 * f)
            c.on(b, OAK[2 if s_ < 0 else 1])
            c.on(b & ~np.roll(b, 1, 0), OAK[4 if s_ < 0 else 3])
            c.on(lf & (f > .93), OAK[5 if s_ < 0 else 3])                                                       # the edge of it, near us
        brands(c, 68, 158)
    # ---- the name, and a shoe over it
    t = "BRANNOCK"
    b0 = RDX - width(t) // 2
    c.box(b0 - 6, 84, b0 + width(t) + 5, 98, OAK[1])
    c.r(b0 - 5, 85, b0 + width(t) + 4, 85, OAK[3])
    c.r(b0 - 5, 97, b0 + width(t) + 4, 97, OAK[0])
    word(c, b0, 88, t, CRM[3], OUT)
    f = Cv(w, h)
    f.grid(RDX - 6, 62, ".aab...cbb..\naabb...ccbb.\nabb.....cbb.\nabb.....cbb.\nakb.....ckb.\nabb.....cbb.\nakbb...cckb.\n.abbbccccb..\n..akbbbkb...\n....bbb.....", {'a': IRN[4], 'b': IRN[2], 'c': IRN[3], 'k': IRN[0]})
    W.ring_out(f)
    c.over(f)
    # ---- the board by the left-hand door: eight nails by five, and the wood still pale under each where something hung. Four of them hold something again
    c.box(29, 138, 60, 184, OAK[2])
    c.r(30, 139, 59, 139, OAK[4])
    c.r(30, 183, 59, 183, OAK[1])
    for y in (153, 168):
        c.r(30, y, 59, y, M(OAK[1], OAK[2], .5))
    for r_ in range(8):                                                                                  # still forty: a bright head and its shadow, and calm between
        for q in range(5):
            x, y = 32 + q * 6, 143 + r_ * 5
            c.px(x, y, '#d3dade')
            c.px(x + 1, y + 1, OAK[0])
    b = Cv(w, h)                                                                                       # and what he has made for them so far: a shoe, a ring, a hook, a hinge
    P_ = {'a': '#e6ecec', 'b': IRN[4], 'c': IRN[3], 'd': IRN[2]}
    b.grid(34, 145, "..aab..\n.aa.bb.\naa...cc\na.....c\na.....c\nb.....c\nbb...cd\n.b...d.", P_)
    b.grid(48, 143, ".aab.\na...b\na...c\nb...c\n.bcd.", P_)
    b.grid(47, 158, "..aa...\n.a..c..\n.a..c..\n..ac...\n..a....\n..a....\n..a...a\n..a...a\n..aa.ac\n...aac.\n...cc..", P_)
    b.grid(32, 164, "aa.........\nadaaaaaab..\nabbbbbbbbbc\nad.........\ncc.........", P_)
    c.on(np.roll(np.roll(b.m, 1, 0), 2, 1), OAK[0])
    c.over(b)
    # ---- the slate at the other end: what a thing costs, and when
    c.box(219, 142, 259, 176, OAK[3])
    c.r(220, 143, 258, 143, OAK[5])
    c.r(222, 145, 256, 173, '#1f2528')
    c.r(222, 145, 256, 146, '#161a1d')
    word(c, 239 - width('TUES') // 2, 149, 'TUES', '#d8dcd2')
    c.r(229, 158, 249, 158, '#a8b0a8')
    for q, (L, k_) in enumerate(((9, 3), (13, 5), (7, 4))):
        c.r(225, 162 + q * 4, 225 + L, 162 + q * 4, '#8a938c')
        for z in range(k_):
            c.r(243 + z * 2, 161 + q * 4, 243 + z * 2, 163 + q * 4, '#a8b0a8')
    W.ring_out(c)
    return c


def warm(c, k, n, fire):
    """the stones round the mouth, as far as the fire can see them: the inner edge of the arch and its two legs"""
    ys, xs = grid(c.w, c.h)
    far = (0, .52, 1, 1.3)[fire]
    if not far:
        return
    r = np.hypot(xs - 156, ys - 158)
    face = np.minimum(np.abs(np.hypot((xs - RDX) / 40, (ys - 148) / 33) - 1) * 34 * (ys <= 148) + 99 * (ys > 148), np.where(ys > 148, np.minimum(np.abs(xs - 98), np.abs(xs - 178)), 99))
    src = c.a.copy()
    for (d, w_, q) in ((99, 60, .13), (5.5, 74, .26), (3.0, 60, .42)):
        b = k & (face < d) & (r + n * 5 < w_ * far) & ~(src[..., :3] == np.array(Y.rgb(OUT))).all(-1)
        c.a[b, :3] = (src[b, :3] * (1 - q) + np.array(Y.rgb('#e88a3c')) * q).astype(np.uint8)


def brands(c, x, y):
    """where he tries an iron before he trusts it: burnt into the door"""
    K = '#2a1a18'
    c.grid(x + 9, y, "k...k\nk...k\n.k.k.\n..k..", {'k': K})
    c.grid(x, y + 12, ".kk.\nk..k\nk..k\nk..k", {'k': K})
    c.grid(x + 1, y + 20, "kkk\nk..\nkk.\nk..", {'k': K})


COALS = ("""
.........ddo.....dd...........
....dd..deeddo.deeddo..dd.....
...deeodeeodddodeoddddeedo....
..ddeodddoeedoddddoeedddodo...
.oddodeedodddodeedoddodeedoo..
.oooooooooooooooooooooooooo...
""", """
.........hhg.....hg...........
....gh..hiihgo.hiihgo..hg.....
...ghiogijihggogijhigohihg....
..oghighjjiohihijjihghihgho...
.ooghoghihioghhhihoghihogoo...
.oooooooooooooooooooooooooo...
""", """
..........h...................
.......h.hh......h............
......hh.hih.h..hh...h........
...h..hihhihhh..hih.hh........
...hhhhiihiihh.hhihhhi.h......
..ghihiijjiihhhhiiihiihh......
..ghhiijjjjiihiijjiiiihhg.....
.gghiijkkjjiiiijkkjjiiihhg....
.gghiijkkkjjjjjkkkkjjiihhgg...
ggghhijjkkkkjjkkkkkjjiihhhgg..
ogoghhiijjjjjjjjjjiiihhgogog..
oogoogohhihhohhihohhogogoooo..
.oooooooooooooooooooooooooo...
""", """
...............h..............
........h......i..............
........h.....hih.....h.......
...h....ih....hih.....h.......
...h...hih..h.iih....hi.......
...hh..hii..hhiiih...hih..h...
...ihh.iiih.hiijih..hiih..h...
..hiih.ijihhhijjihh.hiji.hh...
..hiiihijjihiijjjihhiijihih...
.h.iijiijjiiijjkjjiiijjiiih.h.
.hhijjijjkjiijkkkjiijjkjiiihh.
.hiijkjjkkjjjjkkkkjjjkkjjiiih.
.hiijkkjkkkjjkkkkkkjjkkkjjiih.
..hijkkkkkkkkkkkkkkkkkkkkjiih.
.hiijkkkkkkkkkkkkkkkkkkkkjjih.
.hiijjkkkkkkkkkkkkkkkkkkjjiihh
.ghijjkkkkkkkkkkkkkkkkkjjjihhg
hghiijjjkkkkkkkkkkkkkkjjjiihhg
ghhijjjjkkkkkkkkkkkkjjjjiiihgg
ogohhiijjjkkjjjjjkkjjjiiihgogo
oogohohiihhiohhiihohiihogogooo
.oooooooooooooooooooooooooo...
""")


def _hearth(c, a, xs, ys, fire):
    """inside: the hood, the fire on its table of stone, the bellows' handle, irons on a rail, everything lit from the one place"""
    far = (0, .54, 1, 1.24)[fire]
    K = ['#140f14', '#231a1e', '#3a2826', '#5b3a2c', '#8a5836']
    c.on(a, K[1])
    fx, fy = 156, 160
    r = np.hypot((xs - fx) / 1.35, ys - fy)
    rr = r + nz(c.w, c.h, 7, 71) * 3.2 + nz(c.w, c.h, 3, 72) * 1.6
    for (lim, K_) in ((max(24, 52 * far), K[2]), (41 * far, M(K[2], K[3], .5)), (31 * far, K[3]), (23 * far, M(K[3], K[4], .5)), (15 * far, K[4])):
        c.on(a & (rr < lim), K_)
    c.on(a & (ys > 186), K[2])
    if fire:
        c.on(a & (ys > 186) & (np.abs(xs - 146) < 40 * far - (ys - 186)), K[3])
    hd = poly(c.w, c.h, [(144, 104), (168, 104), (178, 140), (134, 140)])                                       # the hood
    c.on(hd & a, IRN[1])
    c.on(hd & a & (xs < 152), IRN[2])
    c.r(133, 138, 180, 141, IRN[2], a)
    c.r(133, 141, 180, 141, IRN[1] if not fire else FIR[0 if fire == 1 else 1 if fire == 2 else 2], a)
    c.r(134, 164, 180, 186, ASH[2], a)                                                                      # the hearth
    for y in range(164, 187, 7):
        c.r(134, y, 180, y, ASH[0], a)
    for x in (142, 156, 170):
        c.r(x, 165, x, 170, ASH[0], a)
        c.r(x - 6, 172, x - 6, 177, ASH[0], a)
    c.r(133, 161, 180, 164, ASH[4] if fire else ASH[3], a)
    c.r(133, 164, 180, 164, ASH[0], a)
    c.grid(141, 159 - len(COALS[fire].split()), COALS[fire], {'o': '#1b1418', 'd': '#2c2126', 'e': '#43343a', 'g': FIR[0], 'h': FIR[1], 'i': FIR[2], 'j': FIR[3], 'k': FIR[4]}, a)
    for (cx, cy, r_) in ((115, 132, 7),):                                                       # a wheel's tyre, hung on the wall
        e = ell(c.w, c.h, cx, cy, r_, r_) & ~ell(c.w, c.h, cx, cy, r_ - 1.6, r_ - 1.6)
        c.on(e & a, IRN[2])
        c.on(e & a & (xs + ys > cx + cy + 3), '#8a5a3c')
    t = Cv(c.w, c.h)                                                                                      # the bellows: two boards, leather between, its nose in the fire
    t.on(poly(c.w, c.h, [(101, 156), (108, 150), (126, 157), (134, 160), (134, 162), (126, 164), (108, 172), (101, 168)]), '#5a332a')
    for x in range(104, 126, 4):
        t.r(x, 150, x, 172, '#3c211e', t.m)
        t.r(x + 1, 150, x + 1, 172, '#7a4a3a', t.m)
    for q in range(26):
        t.r(102 + q, 151 + int(q * .24), 102 + q, 153 + int(q * .24), OAK[4])
        t.r(102 + q, 170 - int(q * .24), 102 + q, 172 - int(q * .24), OAK[2])
    t.r(126, 158, 134, 163, IRN[2])
    t.r(126, 158, 134, 158, IRN[4])
    W.ring_out(t)
    for x in (105, 119):
        c.r(x, 172, x + 2, 188, OAK[1], a)
        c.r(x, 172, x, 188, OAK[3], a)
    t.a[~a] = 0
    c.over(t)
    c.r(107, 141, 108, 151, OAK[3], a)
    c.r(101, 140, 124, 141, OAK[4], a)
    c.r(101, 142, 124, 142, OUT, a)


# ================================================================ what stands about by the parsonage
def clothesline():
    """Ida's wash: tea towels, an apron, and the pastor's black coat hung by its shoulders. Canvas 142 x 78, foot 72"""
    w, h, G = 142, 78, 72
    c = Cv(w, h)
    ys, xs = grid(w, h)
    ln = lambda x: 14 + 7 * (1 - ((x - 71) / 62.0) ** 2)
    for (x, s_) in ((9, 1), (131, -1)):                                                                    # two posts, each leaning away from the weight
        p = Cv(w, h)
        for y in range(10, G + 1):
            q = x - s_ * (G - y) // 26
            p.r(q - 1, y, q + 2, y, OAK[3])
            p.r(q - 1, y, q - 1, y, OAK[4])
            p.r(q + 2, y, q + 2, y, OAK[1])
        p.r(x - s_ * 2 - 6, 12, x - s_ * 2 + 7, 14, OAK[3])
        p.r(x - s_ * 2 - 6, 12, x - s_ * 2 + 7, 12, OAK[5])
        W.ring_out(p)
        c.over(p)
    t = Cv(w, h)
    for x in range(8, 134):
        t.px(x, int(ln(x)), '#d8cfb8')
        t.px(x, int(ln(x)) + 1, '#6a5a4c')
    c.over(t)

    def cloth(x0, x1, hh, K, pat, sway=2.0):
        t = Cv(w, h)
        for x in range(x0, x1 + 1):
            f = (x - x0) / (x1 - x0)
            y0 = int(ln(x)) - 1
            y1 = int(y0 + hh + sway * np.sin(f * 5 + x0))
            fold = np.sin(f * 11 + x0 * .7)
            for y in range(y0, y1 + 1):
                k = K[2] if fold > .35 else K[1] if fold > -.55 else K[0]
                if y < y0 + 3:
                    k = K[2]
                t.px(x, y, pat(x - x0, y - y0, k) if pat else k)
        W.ring_out(t)
        for x in (x0 + 2, x1 - 2):
            t.r(x, int(ln(x)) - 3, x, int(ln(x)) + 2, OAK[5])
            t.px(x, int(ln(x)) + 2, OAK[2])
        c.over(t)
    WH = (CRM[2], CRM[3], '#fbf5e4')
    cloth(16, 32, 25, WH, lambda x, y, k: '#7f9cb0' if y in (18, 19, 22) else k)                              # tea towels
    cloth(36, 50, 22, WH, lambda x, y, k: M(k, RED[2], .8) if (x // 3 + y // 3) % 2 else k)
    a = Cv(w, h)                                                                                        # the apron: bib, strings, flour still on it
    x0, y0 = 56, int(ln(62))
    a.on(poly(w, h, [(x0 + 3, y0), (x0 + 12, y0), (x0 + 12, y0 + 9), (x0 + 18, y0 + 12), (x0 + 17, y0 + 34), (x0 - 2, y0 + 34), (x0 - 3, y0 + 12), (x0 + 3, y0 + 9)]), '#8fa98a')
    a.r(x0 - 2, y0 + 12, x0, y0 + 33, '#aec4a4', a.m)
    a.r(x0 + 5, y0 + 1, x0 + 6, y0 + 33, '#aec4a4', a.m)
    a.r(x0 + 13, y0 + 12, x0 + 15, y0 + 34, '#6f8a70', a.m)
    a.r(x0 - 3, y0 + 11, x0 + 18, y0 + 12, '#6f8a70', a.m)
    a.r(x0 + 2, y0 + 18, x0 + 12, y0 + 25, '#a6bd9c')
    a.r(x0 + 2, y0 + 18, x0 + 12, y0 + 18, '#6f8a70')
    for (x, y) in ((x0 + 3, y0 + 28), (x0 + 7, y0 + 30), (x0 + 10, y0 + 15)):
        a.r(x, y, x + 2, y, '#e6ead8')
    W.ring_out(a)
    for q in range(12):
        a.px(x0 + 19 + q // 4, y0 + 12 + q, '#8fa98a')
    for x in (x0 + 4, x0 + 11):
        a.r(x, y0 - 3, x, y0 + 2, OAK[5])
    c.over(a)
    b = Cv(w, h)                                                                                        # the coat: pegged at the shoulders, its sleeves straight down
    K = ['#17151f', '#25232f', '#373545', '#4e4c5e']
    x, y = 100, int(ln(100))
    b.on(poly(w, h, [(x - 13, y + 1), (x - 5, y - 1), (x + 5, y - 1), (x + 13, y + 1), (x + 12, y + 30), (x + 15, y + 46), (x - 15, y + 46), (x - 12, y + 30)]), K[1])
    b.on(poly(w, h, [(x - 13, y + 1), (x - 9, y + 1), (x - 11, y + 33), (x - 17, y + 33)]), K[2])                                 # sleeves
    b.on(poly(w, h, [(x + 9, y + 1), (x + 13, y + 1), (x + 17, y + 33), (x + 11, y + 33)]), K[1])
    b.r(x - 17, y + 31, x - 11, y + 33, K[3], b.m)
    for q in range(33):
        b.px(x - 10 - q // 30, y + 1 + q, OUT, b.m)
        b.px(x + 9 + q // 16, y + 1 + q, OUT, b.m)
    b.on(poly(w, h, [(x - 4, y - 1), (x + 4, y - 1), (x, y + 12)]), K[0])                                         # the collar open on nothing
    b.r(x - 5, y, x - 4, y + 3, K[3])
    b.r(x + 4, y, x + 5, y + 3, K[2])
    b.r(x, y + 12, x, y + 46, K[0], b.m)
    for q in range(4):
        b.px(x + 2, y + 15 + q * 5, BRS[2])
    b.r(x - 8, y + 6, x - 7, y + 44, K[2], b.m)
    b.r(x - 4, y + 34, x - 3, y + 45, K[2], b.m)
    W.ring_out(b)
    for z in (x - 8, x + 8):
        b.r(z, y - 3, z, y + 2, OAK[5])
    c.over(b)
    c.a[G + 1:] = 0
    return c


def gourd(c, x, y, rx, ry, seed=0):
    """a pumpkin: ribs, a stalk, its light at the upper left"""
    ys, xs = grid(c.w, c.h)
    t = Cv(c.w, c.h)
    m = ell(c.w, c.h, x, y, rx, ry)
    t.on(m, PUM[2])
    f = (xs - x) / rx
    t.on(m & (f + (ys - y) / ry * .5 < -.15), PUM[3])
    t.on(m & (f + (ys - y) / ry * .8 < -.75), PUM[4])
    t.on(m & (f + (ys - y) / ry * .5 > .55), PUM[1])
    for q in (-.62, -.05, .5):
        k = m & (np.abs(f - q * np.sqrt(np.clip(1 - ((ys - y) / ry) ** 2, 0, 1))) < .55 / rx) & (ys > y - ry * .7)
        t.on(k, PUM[1] if q < .4 else PUM[0])
    t.grid(int(x) - 1 + seed % 2, int(y - ry) - 3, ".ab\nab.\nabb\n.bb", {'a': MOS[2], 'b': MOS[0]})
    W.ring_out(t)
    c.over(t)


def barrow(full=True):
    """Ida's wheelbarrow. full: six of them, for the Supper bread. Canvas 82 x 55, foot 49"""
    w, h, G = 82, 55, 49
    c = Cv(w, h)
    ys, xs = grid(w, h)
    t = Cv(w, h)                                                                                        # legs and handles
    for q in range(28):
        t.r(50 + q, G - 14 - q // 4, 50 + q, G - 12 - q // 4, OAK[3])
        t.px(50 + q, G - 14 - q // 4, OAK[5])
    t.r(74, G - 21, 79, G - 18, OXB[2])
    t.r(74, G - 21, 79, G - 21, OXB[4])
    t.r(54, G - 14, 56, G, OAK[2])
    t.r(54, G - 14, 54, G, OAK[4])
    t.r(52, G - 1, 58, G, OAK[1])
    W.ring_out(t)
    c.over(t)
    b = Cv(w, h)                                                                                        # the back edge of the tray
    b.on(poly(w, h, [(14, G - 25), (18, G - 30), (62, G - 30), (60, G - 25)]), OAK[1])
    b.r(18, G - 30, 62, G - 29, OAK[4])
    W.ring_out(b)
    c.over(b)
    if full:
        for (x, y, rx, ry, sd) in ((29, G - 33, 8, 6.4, 0), (47, G - 33, 8.6, 6.8, 1), (38, G - 39, 7.4, 6, 0), (21, G - 28, 7.4, 6, 1), (56, G - 28, 7, 5.6, 0), (39, G - 28, 9, 6.8, 1)):
            gourd(c, x, y, rx, ry, sd)
    s_ = Cv(w, h)                                                                                       # its side, boards flaring
    k = poly(w, h, [(10, G - 26), (63, G - 26), (55, G - 12), (21, G - 12)])
    s_.on(k, OAK[3])
    s_.on(k & (ys < G - 24), OAK[5])
    s_.on(k & (ys == G - 19), OAK[1])
    s_.on(k & (ys == G - 18), OAK[4])
    s_.on(k & (ys > G - 14), OAK[1])
    s_.on(k & (xs > 46) & (ys > G - 24), M(OAK[3], OAK[1], .5))
    for x in (24, 50):
        s_.r(x, G - 25, x + 2, G - 12, IRN[2], k)
        s_.r(x, G - 25, x, G - 12, IRN[4], k)
    W.ring_out(s_)
    c.over(s_)
    n = Cv(w, h)                                                                                        # the wheel
    r = np.hypot(xs - 15, ys - G + 8)
    n.on(r <= 8, IRN[2])
    n.on((r <= 8) & (xs + ys < G + 2), IRN[4])
    n.on(r <= 6, OAK[3])
    n.on((r <= 6) & (r > 2) & (np.abs(xs - 15) > .8) & (np.abs(ys - G + 8) > .8), OAK[1])
    n.on(r <= 1.6, IRN[4])
    W.ring_out(n)
    c.over(n)
    q = Cv(w, h)
    for x in range(15, 27):
        q.r(x, G - 9 - (x - 15) // 3, x, G - 7 - (x - 15) // 3, OAK[2 + (x < 22)])
    W.ring_out(q)
    q.a[:, 27:] = 0
    c.over(q)
    if not full:
        c.grid(28, G - 29, "..aa.....a..\n.a..bb.ab...", {'a': HAY[2], 'b': MOS[2]})
    return c


def herbs():
    """her bed by the path: two courses of brick to the front, and what's in it stood up: sage, chives, thyme over the edge, rosemary at the corner.
    Canvas 86 x 50, foot 44"""
    w, h, G = 86, 50, 44
    c = Cv(w, h)
    ys, xs = grid(w, h)
    c.on(rect(w, h, 4, 20, 80, G), OUT)
    for x in range(5, 80, 8):                                                                             # the back of the wall, its top only
        c.r(x, 21, min(79, x + 6), 23, BRK[4])
        c.r(x, 21, min(79, x + 6), 21, BRK[5])
    e = rect(w, h, 8, 24, 76, 32)
    c.on(e, '#5c4030')
    c.on(e & (nz(w, h, 6, 91) > .1), '#6e4d38')
    c.on(e & (ys < 26), '#3a2822')
    for y in (24, 28):
        c.r(5, y, 7, y + 2, BRK[4])
        c.r(77, y, 79, y + 2, BRK[3])
    P = Cv(w, h)
    rng = np.random.default_rng(92)
    SGE = ['#4c5c50', '#6f8272', '#97a894', '#bccab4']
    shrub(P, 17, 32, 9, 15, 95, SGE)                                                                       # sage: grey and soft
    for x in range(30, 45):                                                                                # chives: straight up, a few heads left
        L = int(rng.integers(9, 15))
        P.r(x, 32 - L, x, 32, MOS[1 + x % 2])
        if x % 3 == 0:
            P.r(x - 1, 31 - L, x + 1, 32 - L, '#a996c4')
            P.px(x, 30 - L, '#d2c4e0')
    shrub(P, 55, 33, 9, 8, 96, ['#36452c', '#4e6236', '#6f8442', '#94a052'])                                             # thyme
    shrub(P, 71, 32, 8, 21, 94, ['#2f4238', '#48604e', '#6c8468', '#94a886'])                                          # rosemary
    W.ring_out(P)
    c.over(P)
    c.r(4, 32, 80, 32, OUT)
    for (y, o) in ((33, 0), (38, 4)):                                                                      # the wall to us
        c.r(5, y, 79, y + 4, BRK[1])
        for x in range(5 - o, 80, 8):
            t = BRK[3 - ((x // 8 + y) % 5 == 2)]
            c.r(max(5, x), y, min(79, x + 6), y + 3, t)
            c.r(max(5, x), y, min(79, x + 6), y, BRK[4 if y < 35 else 3])
    c.r(5, 43, 79, 43, BRK[1])
    q = Cv(w, h)                                                                                         # and the thyme over the edge of it
    shrub(q, 54, 38, 7, 7, 97, ['#36452c', '#4e6236', '#6f8442', '#94a052'])
    c.over(q)
    return c


# ================================================================ and by the forge
def anvil(hammer=True):
    """his anvil on its elm block, the hammer left on it (indoors it's in his hand), tongs on a nail. Canvas 54 x 48, foot 43"""
    w, h, G = 54, 48, 43
    c = Cv(w, h)
    ys, xs = grid(w, h)
    b = rect(w, h, 14, G - 16, 38, G - 2) | ell(w, h, 26, G - 3, 12.6, 3.6)
    t = Cv(w, h)
    t.on(b, OAK[2])
    t.on(b & (xs < 21), OAK[3])
    t.on(b & (xs > 32), OAK[1])
    for x in (18, 24, 29, 35):
        t.r(x, G - 13, x, G - 2, OAK[1] if x < 33 else OAK[0], b)
    t.on(ell(w, h, 26, G - 16, 12.6, 3.8), OAK[4])
    t.on(ell(w, h, 26, G - 16, 9, 2.4) & ~ell(w, h, 26, G - 16, 7.6, 1.6), OAK[2])
    t.r(13, G - 9, 39, G - 7, IRN[2], b)
    t.r(13, G - 9, 24, G - 9, IRN[4], b)
    W.ring_out(t)
    c.over(t)
    a = Cv(w, h)
    a.grid(6, G - 32, """
.......aaaaaaaaaaaaaaaaaaaaaaaaa....
aaaaaaabbbbbbbbbbbbbbbbbbbbbbbbbbb..
.abbbbbccccccccccccccccccccccccccc..
...bccccccccccccccccccccccccccccc...
.....dccccccccccccccccccccddddd.....
.......ddddccccccccccccdddd.........
...........bcccccccccdd.............
............bccccccccd..............
............bccccccccd..............
...........bbcccccccddd.............
..........bbccccccccdddd............
.........aabbbbbbbbccccddd..........
........bbccccccccccccddddd.........
........bccccccccccccddddd..........
""", {'a': '#d3d7d6', 'b': IRN[4], 'c': IRN[2], 'd': IRN[1]})
    W.ring_out(a)
    c.over(a)
    if not hammer:
        return c
    m = Cv(w, h)                                                                                        # the hammer, across the face
    for q in range(17):
        m.r(24 + q, G - 35 - q // 6, 24 + q, G - 34 - q // 6, OAK[4] if q % 5 else OAK[5])
    m.r(17, G - 39, 23, G - 33, IRN[3])
    m.r(17, G - 39, 23, G - 38, '#d3d7d6')
    m.r(22, G - 37, 23, G - 33, IRN[1])
    W.ring_out(m)
    c.over(m)
    return c


def tub():
    """the slack tub: half a barrel, black water, a bar left in it. Canvas 42 x 42, foot 37"""
    w, h, G = 42, 42, 37
    c = Cv(w, h)
    ys, xs = grid(w, h)
    b = poly(w, h, [(5, G - 18), (37, G - 18), (34, G - 1), (8, G - 1)]) | ell(w, h, 21, G - 2, 13, 3.6)
    c.on(b, OAK[2])
    c.on(b & (xs < 13), OAK[3])
    c.on(b & (xs > 29), OAK[1])
    for x in (10, 16, 22, 28, 33):
        c.r(x, G - 17, x, G, OAK[1], b)
        c.r(x + 1, G - 17, x + 1, G, OAK[3] if x < 26 else OAK[2], b)
    for y in (G - 13, G - 5):
        c.on(b & (np.abs(ys - y - np.sqrt(np.clip(1 - ((xs - 21) / 16.5) ** 2, 0, 1)) * 2.6) < 1.2), IRN[2])
        c.on(b & (np.abs(ys - y - np.sqrt(np.clip(1 - ((xs - 21) / 16.5) ** 2, 0, 1)) * 2.6) < 1.2) & (xs < 20), IRN[4])
    c.on(ell(w, h, 21, G - 18, 16.4, 5), OAK[4])
    c.on(ell(w, h, 21, G - 17.6, 14, 3.6), OUT)
    c.on(ell(w, h, 21, G - 17, 13.2, 2.8), '#232c38')
    c.on(ell(w, h, 21, G - 17, 13.2, 2.8) & (np.abs(xs - 15 + (ys - G + 17) * 2) < 3), '#4f6272')
    W.ring_out(c)
    t = Cv(w, h)
    for q in range(20):
        t.r(24 + q // 3, G - 17 - q, 26 + q // 3, G - 17 - q, IRN[3])
        t.px(24 + q // 3, G - 17 - q, IRN[4])
    t.grid(29, 1, "aaa..\na..b.\n...b.", {'a': IRN[4], 'b': IRN[3]})
    W.ring_out(t)
    t.a[G - 16:] = 0
    c.over(t)
    return c


def coal():
    """the coal, in a bay of old sleepers, a shovel stood in it. Canvas 78 x 54, foot 48"""
    w, h, G = 78, 54, 48
    c = Cv(w, h)
    ys, xs = grid(w, h)
    b = Cv(w, h)                                                                                        # the back boards
    b.r(8, G - 28, 68, G - 10, OAK[1])
    for y in (G - 28, G - 19):
        b.r(8, y, 68, y + 1, OAK[4])
        b.r(8, y + 7, 68, y + 8, OAK[0])
    W.ring_out(b)
    c.over(b)
    K = ['#0f0d13', '#1d1b23', '#302e39', '#4a4854', '#74747f']
    m = ys > G - 30 + 20 * (np.abs(xs - 36) / 32.0) ** 1.5 + nz(w, h, 6, 95) * 3
    m &= (xs > 9) & (xs < 67) & (ys <= G - 3)
    t = Cv(w, h)
    t.on(m, K[1])
    rng = np.random.default_rng(96)
    P = [(float(rng.uniform(9, 66)), float(rng.uniform(G - 30, G - 3))) for _ in range(210)]
    for (x, y) in sorted(P, key=lambda q: q[1]):
        x, y = int(x), int(y)
        if not m[min(h - 1, y), min(w - 1, x)]:
            continue
        i = 1 if (x - 30) * .03 - (G - 18 - y) * .05 < 0 else 0
        t.grid(x - 2, y - 2, (".dd.\ncccb\nbccb\n.aa.", ".cdd.\nccccb\n.bba.", "dc.\nccb\n.a.")[int(rng.integers(0, 3))], {'a': K[0], 'b': K[1], 'c': K[1 + i], 'd': K[2 + i + (rng.random() < .25)]}, m | (ys < y))
    t.a[~ndi.binary_dilation(m, iterations=1)] = 0
    W.ring_out(t)
    c.over(t)
    e = Cv(w, h)                                                                                        # its ends and its front board
    for x in (4, 66):
        e.r(x, G - 32, x + 6, G, OAK[2])
        e.r(x, G - 32, x + 1, G, OAK[4])
        e.r(x, G - 32, x + 6, G - 31, OAK[5])
        e.r(x + 5, G - 30, x + 6, G, OAK[1])
    e.r(11, G - 8, 65, G, OAK[2])
    e.r(11, G - 8, 65, G - 7, OAK[4])
    e.r(11, G - 1, 65, G, OAK[1])
    for x in (24, 47):
        e.r(x, G - 6, x + 8, G - 6, OAK[1])
    W.ring_out(e)
    c.over(e)
    s_ = Cv(w, h)
    for q in range(22):
        s_.r(45 + q // 4, G - 22 - q, 46 + q // 4, G - 22 - q, OAK[4 if q % 2 else 3])
    s_.r(48, G - 47, 54, G - 45, OAK[4])
    s_.on(poly(w, h, [(40, G - 24), (49, G - 22), (47, G - 11), (39, G - 13)]), IRN[3])
    s_.on(poly(w, h, [(40, G - 24), (43, G - 23), (42, G - 12), (39, G - 13)]), IRN[4])
    W.ring_out(s_)
    c.over(s_)
    return c


def cartwheel():
    """a cart's wheel, its new tyre on, leaned on a trestle to cool. Canvas 60 x 62, foot 57"""
    w, h, G = 60, 62, 57
    c = Cv(w, h)
    ys, xs = grid(w, h)
    t = Cv(w, h)
    for q in range(34):                                                                                 # a strut behind
        t.r(40 + q // 3, G - 34 + q, 42 + q // 3, G - 34 + q, OAK[2])
    W.ring_out(t)
    c.over(t)
    n = Cv(w, h)
    cx, cy = 27, G - 24
    r = np.hypot((xs - cx) / .90, ys - cy)
    an = np.arctan2(ys - cy, (xs - cx) / .90)
    n.on((r <= 24) & (r > 21), IRN[2])
    n.on((r <= 24) & (r > 21) & (xs + ys < cx + cy - 8), IRN[4])
    n.on((r <= 24) & (r > 21) & (xs + ys > cx + cy + 16), IRN[1])
    n.on((r <= 21) & (r > 16), OAK[3])
    n.on((r <= 21) & (r > 16) & (xs + ys < cx + cy - 6), OAK[4])
    n.on((r <= 21) & (r > 16) & (xs + ys > cx + cy + 14), OAK[2])
    n.on((r <= 16.6) & (r > 15.4), OUT)
    for q in range(8):
        a_ = q * np.pi / 4 + .2
        n.on((r <= 21) & (r > 16.6) & (np.abs(np.angle(np.exp(1j * (an - a_ - .39)))) < .035), OAK[1])
        d = np.abs((xs - cx) / .9 * np.sin(a_) - (ys - cy) * np.cos(a_))
        on = ((xs - cx) / .9 * np.cos(a_) + (ys - cy) * np.sin(a_)) > 0
        n.on((d < 2.5) & on & (r <= 15.6) & (r > 4), OUT)
        n.on((d < 1.4) & on & (r <= 16.2) & (r > 4), OAK[4 if np.cos(a_ - 3.9) > .2 else 3])
    n.on(r <= 6, OUT)
    n.on(r <= 5, OAK[3])
    n.on((r <= 5) & (xs + ys < cx + cy - 1), OAK[5])
    n.on(r <= 2, IRN[1])
    W.ring_out(n)
    c.over(n)
    return c


def grindstone():
    """the grindstone: a wheel of yellow sandstone, thick as a hand is long, worn a hand smaller than its frame was built for; the crank on its axle, the rod, the treadle; a can with a
    nail hole over it to keep it wet. One drawing for the yard and for inside (forge_f.py). Canvas 60 x 62, foot (29, 56)"""
    w, h, F = 60, 62, 56
    c = Cv(w, h)
    ys, xs = grid(w, h)
    SND = ['#5a4632', '#86694a', '#ab8f63', '#c6ac7c', '#ddc698']
    FE = ['#17161d', '#2a2a34', '#42444f', '#626671', '#8c9299', '#c2c8c6']
    WD = ['#291812', '#46291d', '#66402b', '#875a3b', '#a97c50', '#cba271']

    def bar(p, q, k, a, b=None, d=None):
        n = max(abs(q[0] - p[0]), abs(q[1] - p[1]), 1)
        flat = abs(q[0] - p[0]) > abs(q[1] - p[1])
        P = [(int(round(p[0] + (q[0] - p[0]) * t / n)), int(round(p[1] + (q[1] - p[1]) * t / n))) for t in range(n + 1)]
        for x, y in P:
            c.r(x - (not flat), y - flat, x + (not flat) * k, y + flat * k, OUT)
        for x, y in P:
            for i in range(k):
                c.px(x + (not flat) * i, y + flat * i, b if b and i == 0 else d if d and i == k - 1 and k > 1 else a)
    # the far legs and rail
    bar((17, 28), (12, F - 7), 3, WD[1], WD[2]); bar((45, 28), (50, F - 7), 3, WD[1], WD[2])
    # the wheel: its rim going back to the right, then its near face
    cx, cy, R, TH = 24, 27, 15.6, 8
    for d in range(TH + 1, -1, -1):
        c.on(np.hypot(xs - cx - d, ys - cy) < R + 1.1, OUT)
    for d in range(TH, 0, -1):
        k = np.hypot(xs - cx - d, ys - cy) < R
        c.on(k, SND[1]); c.on(k & (ys < cy - 4), SND[2]); c.on(k & (ys < cy - 9), SND[3]); c.on(k & (ys < cy - 13), SND[4]); c.on(k & (ys > cy + 9), SND[0])
    c.on(np.hypot(xs - cx, ys - cy) < R + .9, SND[0])
    f = np.hypot(xs - cx, ys - cy) < R
    c.on(f, SND[4]); r = np.hypot(xs - cx, ys - cy)
    c.on(r < R - 1.6, SND[3]); c.on((r < R - 1.6) & (np.hypot(xs - cx + 2.5, ys - cy + 2.5) > R - 2.4), SND[2])
    c.on((r < 9.6) & (r > 8.5), SND[2])                                                                       # a ring it was turned to
    for (x, y) in ((15, 21), (29, 16), (14, 33), (33, 30), (28, 37), (19, 27), (31, 22)):
        c.r(x, y, x + 1, y, SND[2])
    c.r(25, 12, 26, 17, '#8f9464'); c.r(26, 18, 26, 21, '#8f9464')                                               # where the water runs
    # the frame: a rail this side of it, its bearing, the near legs
    c.r(3, 28, 53, 34, OUT); c.r(4, 29, 52, 33, WD[3]); c.r(4, 29, 52, 29, WD[5]); c.r(4, 33, 52, 33, WD[1]); c.r(12, 31, 20, 31, WD[2]); c.r(38, 31, 47, 31, WD[2])
    for (a, e) in (((8, 34), (4, F - 1)), ((44, 34), (48, F - 1))):
        bar(a, e, 4, WD[3], WD[5], WD[1])
    c.r(22, 26, 31, 32, OUT); c.r(23, 27, 30, 31, FE[2]); c.r(23, 27, 30, 27, FE[4])
    # the treadle, hinged at the left foot, and the crank and rod that turn the stone with it
    c.on(poly(w, h, [(9, 50), (38, 47), (40, 51), (10, 55)]), OUT); c.on(poly(w, h, [(10, 51), (37, 48), (39, 50), (11, 54)]), WD[3]); c.r(12, 51, 24, 51, WD[5]); c.r(26, 49, 36, 49, WD[5])
    c.r(33, 36, 36, 50, OUT); c.r(34, 37, 34, 50, FE[5]); c.r(35, 37, 35, 50, FE[3]); c.r(33, 47, 36, 50, OUT); c.r(34, 48, 35, 49, FE[4])
    c.r(25, 28, 28, 38, OUT); c.r(26, 29, 26, 37, FE[5]); c.r(27, 29, 27, 37, FE[3]); c.r(25, 35, 36, 38, OUT); c.r(26, 36, 35, 36, FE[5]); c.r(26, 37, 35, 37, FE[3]); c.r(27, 30, 27, 35, FE[3])
    # the can on its iron
    c.r(47, 8, 49, 29, OUT); c.r(48, 9, 48, 28, FE[4]); c.r(31, 6, 49, 8, OUT); c.r(32, 7, 48, 7, FE[4])
    c.on(poly(w, h, [(19, 1), (33, 1), (31, 9), (21, 9)]), OUT); c.on(poly(w, h, [(20, 2), (32, 2), (30, 8), (22, 8)]), '#8a9a98'); c.r(21, 2, 22, 7, '#c4d0c8'); c.r(29, 2, 30, 7, '#5c6c70'); c.r(23, 4, 28, 5, '#a4482e'); c.px(26, 10, '#a8c8cc')
    return c

