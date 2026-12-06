"""c0: the CROPS style sample at 2x, in the approved W0 style (STANDARD 12), with the player for scale.

    python3 c0.py <out dir>

Five of the game's crops (src/crops2.js and the base turnip, pumpkin and corn): turnip, pumpkin, corn, grapes (a trellis
crop) and cabbage, each through every stage: the seed in its hole, then the game's stages 0-3 (sprout, young, growing,
ripe). Every plant is composed from parts and seeded by its place in the field, so no two of a stage are alike (the
owner's no-stamping rule, STANDARD 12.1). Also: dry and watered tilled soil (W0's), a withered crop (a turnip left
thirsty, a pumpkin vine gone over), the story's blight (the corn on the Acre turns black overnight, ch. 11), each
harvest's 32 px inventory icon (64 px at 2x) in the P1e tool icons' style, the seed packets, and an apple tree in fruit.

The crop lessons hold (LESSONS "Crops"): the turnip is the standard; a full value range (lights near 210 lum); a soft
contact shadow, never a soil dish; a dark line where one leaf overlaps another; corn stalks in the leaves' shade tone with
a lit edge, leaves of varied length, ears in straw husks with old-gold kernels in 2x2 clusters; a trellis post straight
and planed with its crossbar's ends clear; hanging bunches that never touch.
"""
import os, sys, math, copy
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from wk import Sprite, RAMPS, hx, poly, ellipse, soft_ellipse, shifted_ramp, hash2, vnoise, poisson, step_of, ell_normal, bright, LIGHT, lum
import crops2x as C2
from crops2x import stem, spoon, lobed

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, AX, AY = 64, 128, 32, 116            # every crop frame at 2x (today's 32x64, anchor 16,58; corn grows to it)

# ---------------------------------------------------------------- ramps (outline, deep, shadow, base, light, highlight)
RAMPS['cornb'] = [hx(c) for c in ['#0a180c', '#163a16', '#20601c', '#348424', '#52ac30', '#94d45a']]      # young corn, bolder
RAMPS['leafb'] = [hx(c) for c in ['#0a180a', '#183c12', '#286418', '#3a8a20', '#5cb02c', '#9cd858']]      # young leaves, bolder
RAMPS['ghostk'] = [hx(c) for c in ['#10141c', '#323a4a', '#5e6a7e', '#8e9cb2', '#bcc8da', '#eaf0f8']]     # cold blue-white
RAMPS['cornleaf'] = [hx(c) for c in ['#0c160e', '#18321a', '#285024', '#3c6e2c', '#5e9438', '#9cc45c']]
RAMPS['kernel'] = [hx(c) for c in ['#1e1406', '#4a3410', '#80601c', '#b48a2c', '#d8b04a', '#f0d27a']]     # old gold
RAMPS['husk'] = [hx(c) for c in ['#1a160a', '#3e3418', '#6a5a2c', '#948240', '#baa85a', '#dccc84']]
RAMPS['grape'] = [hx(c) for c in ['#0e0a16', '#22163a', '#3a2458', '#56347a', '#7a5296', '#a88cbc']]      # with its bloom
RAMPS['vine'] = [hx(c) for c in ['#140c08', '#2c1a10', '#46301c', '#5e4228', '#7a5a38', '#9a7a50']]
RAMPS['post'] = [hx(c) for c in ['#16100a', '#34261a', '#58442c', '#7a6040', '#9c8058', '#c0a476']]
RAMPS['cabbage'] = [hx(c) for c in ['#0a1612', '#163028', '#264c40', '#3c6c5a', '#5e9278', '#a2c8a6']]
RAMPS['cabhead'] = [hx(c) for c in ['#101a12', '#26402c', '#46684a', '#6e9068', '#9cba8a', '#d2e2b4']]
RAMPS['dryleaf'] = [hx(c) for c in ['#16120a', '#34281a', '#5a4428', '#806436', '#a6884c', '#c8ae6c']]
RAMPS['blight'] = [hx(c) for c in ['#060608', '#0e0e12', '#18181c', '#24242a', '#363440', '#5a5068']]    # black, an oily violet sheen
RAMPS['blightk'] = [hx(c) for c in ['#040406', '#0c0a10', '#16121c', '#22182c', '#3a2848', '#6a4c80']]
RAMPS['seedpale'] = [hx(c) for c in ['#1e1a10', '#4a4228', '#7c7048', '#aca070', '#d2c696', '#eee4bc']]
RAMPS['appleleaf'] = [hx(c) for c in ['#0c160c', '#1a2e14', '#26421a', '#325418', '#3c6418', '#46741a']]
RAMPS['apple'] = [hx(c) for c in ['#1c0606', '#4a0e0c', '#7e1a14', '#a8281c', '#c8442a', '#e07a4a']]
RAMPS['appleg'] = [hx(c) for c in ['#14140a', '#323414', '#56581e', '#7a7c2a', '#a0a03c', '#c8c464']]
RAMPS['rotap'] = [hx(c) for c in ['#140c08', '#2e1a10', '#4a2c18', '#664020', '#80582c', '#9c7440']]
RAMPS.setdefault('linen', [hx(c) for c in ['#18161a', '#3a3838', '#6a6660', '#928c80', '#b4ac9c', '#d4cab6']])
RAMPS['paperp'] = [hx(c) for c in ['#1e1a14', '#4a4232', '#7e7458', '#aca080', '#d0c6a4', '#ece4c8']]

for _k in ('leaf', 'soil', 'turnip', 'root', 'pumpkin', 'pumpkg', 'straw', 'bark'):
    assert _k in RAMPS


def rng_of(seed):
    return np.random.RandomState(int(seed) % (2 ** 31))


def shadow(S, rx, ry=4.0, a=.45, dx=2):
    S.under.append((soft_ellipse(S.w, S.h, AX + dx, AY + 1, rx, ry, a=a), 0, 0))


def finish(S, mats=('leaf',)):
    S.melt(2, mats=list(mats))
    S.outline(lit_step=1)
    return S


def ribbon(S, pts, w0, w1, mat, top_step=4, under_step=2, lock=False, leaf=False, rib=False):
    """a tapering ribbon leaf along a polyline (corn, grass): its upper face lit, its underside a step darker, and a darker
    fold where it turns down"""
    x, y = S.grid()
    M = np.zeros((S.h, S.w), bool)
    upper = np.zeros((S.h, S.w), bool)
    L = [0.0]
    for i in range(len(pts) - 1):
        L.append(L[-1] + math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]))
    tot = L[-1] or 1
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        seg = math.hypot(x1 - x0, y1 - y0) or 1
        ux, uy = (x1 - x0) / seg, (y1 - y0) / seg
        t = np.clip(((x - x0) * ux + (y - y0) * uy) / seg, 0, 1)
        sd = (x - x0) * uy - (y - y0) * ux
        d = np.hypot(x - (x0 + ux * t * seg), y - (y0 + uy * t * seg))
        along = (L[i] + t * seg) / tot
        if leaf:                                  # broad soon after its base, then tapering to a point
            w = w0 / 2 * np.clip(along * 5 + .45, 0, 1) * (1 - along) ** .75 + w1 / 2 * along
        else:
            w = (w0 + (w1 - w0) * along) / 2
        m = d <= w
        M |= m
        # the side whose normal faces up is the upper face
        up_side = (sd < 0) if (uy * 0 - ux) < 0 or True else (sd > 0)
        nxv, nyv = uy, -ux                 # right-hand normal
        upper |= m & (((sd > 0) & (nyv < 0)) | ((sd < 0) & (nyv > 0)) | (np.abs(sd) < .6))
    st = np.where(upper, top_step, under_step)
    prev = S.alpha().copy()
    S.put(M, mat, st, lock=lock)
    if rib:                                       # a pale midrib along the upper face's middle
        cl = np.zeros((S.h, S.w), bool)
        for i in range(len(pts) - 1):
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            n_ = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
            for k in range(n_):
                t = k / n_
                cl[int(round(y0 + (y1 - y0) * t)) % S.h, int(round(x0 + (x1 - x0) * t)) % S.w] = True
        S.st[cl & M & upper & (S.st >= top_step)] = min(5, top_step + 1)
    overlap_line(S, M, prev)
    return M


def overlap_line(S, m, prev):
    """a dark line where a part just drawn lies over one drawn before it (the crop lessons' separation line)"""
    e = m & ~nd.binary_erosion(m, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]])) & prev
    S.st[e] = 1


def seed_hole(kind, seed):
    """the seed stage: a little raked mound with the dibble's hole in it and two or three seeds showing at its lip, each
    crop's own seed (turnip: tiny brown rounds; pumpkin: flat pale ovals; corn: gold kernels; grapes: dark pips; cabbage:
    small dark rounds)"""
    r = rng_of(seed)
    S = Sprite(W, H)
    x, y = S.grid()
    shadow(S, 11, 3, a=.3)
    mx = AX + (r.rand() - .5) * 4
    mound = ellipse(x, y, mx, AY - 1, 10 + r.rand() * 3, 4)
    S.put(mound, 'soil', np.where(y < AY - 2.5, 4, np.where(y < AY - .5, 3, 2)))
    slot_ang = (r.rand() - .5) * .6
    hole = ellipse(x, y, mx + 1, AY - 2, 4.2, 1.0, rot=slot_ang)
    S.put(hole, 'soil', 1)
    mat, rr, kind_r = {'turnip': ('bark', 1.4, 1.4), 'pumpkin': ('seedpale', 2.4, 1.4), 'corn': ('kernel', 1.8, 1.6),
                       'grapes': ('vine', 1.3, 1.3), 'cabbage': ('bark', 1.2, 1.2)}[kind]
    if kind == 'pumpkin':
        rr, kind_r = 1.8, 1.0
    for k in range(2 + r.randint(2)):
        sx_ = mx + 1 + (k - .5) * 3.4 + (r.rand() - .5) * 2 + (7 if k == 2 else 0)
        sy_ = AY - 2 + (r.rand() - .5) * 1.2 + (1.5 if k == 2 else 0)
        sm = ellipse(x, y, sx_, sy_, rr, kind_r, rot=r.rand() * 3)
        S.put(sm, mat, np.where((x - sx_) + (y - sy_) < 0, 5, 3))
    S.outline(lit_step=1)
    return S


# ================================================================ turnip
def turnip(stage, seed=0):
    r = rng_of(seed * 7 + 1)
    lf = shifted_ramp('leaf' if stage >= 2 else 'leafb', seed + 11, hue=5, val=.06, sat=.06)
    S = Sprite(W, H)
    x, y = S.grid()
    j = lambda a: a + (r.rand() - .5) * .3
    k = lambda v: v * (.88 + r.rand() * .24)
    if stage == 0:
        shadow(S, 9, 3)
        stem(S, [(AX, AY - 1), (AX + (r.rand() - .5) * 2, AY - 10)], 1.2, mat=lf, step=4)
        spoon(S, AX, AY - 9, j(-2.6), k(15), 5.4, mat=lf, crinkle=False)
        spoon(S, AX, AY - 9, j(-.5), k(15), 5.4, mat=lf, crinkle=False)
    elif stage == 1:
        shadow(S, 11, 3)
        for (a, l, w, b) in [(-2.0, 20, 5.0, True), (-1.15, 22, 5.2, True), (-2.7, 16, 4.6, False), (-.4, 17, 4.8, False)]:
            spoon(S, AX, AY - 2, j(a), k(l), w, mat=lf, back=b)
    elif stage == 2:
        shadow(S, 14, 3.5)
        sh = ellipse(x, y, AX, AY - 1, k(7), 4) & (y < AY)
        n, _ = ell_normal(x, y, AX, AY, 7, 6)
        S.put(sh, 'turnip', step_of(bright(n) + .08))
        for (a, l, w, b) in [(-1.75, 26, 5.4, True), (-1.25, 27, 5.2, True), (-2.35, 22, 5.0, False), (-.75, 23, 5.0, False),
                             (-2.85, 16, 4.6, False), (-.2, 17, 4.6, False)]:
            spoon(S, AX, AY - 4, j(a), k(l), w, mat=lf, back=b)
    else:
        shadow(S, 16, 4)
        rx, ry = 10 + r.rand() * 4.5, 9 + r.rand() * 3
        cy = AY - ry + 2 - r.rand() * 1.5
        bulb = ellipse(x, y, AX, cy, rx, ry) & (y < AY + 1)
        n, _ = ell_normal(x, y, AX, cy, rx, ry)
        st = step_of(bright(n) + .1)
        line_y = AY - 6 + (r.rand() - .5) * 3
        purple = y < (line_y + np.sin((x - AX) * (.35 + r.rand() * .2) + r.rand() * 3) * 1.4)
        S.put(bulb & ~purple, 'root', st)
        S.put(bulb & purple, 'turnip', st)
        S.put(ellipse(x, y, AX - rx * .45, cy - ry * .55, 1.6, 1.2) & bulb, 'turnip', 5)
        # its own silhouette: five to eight leaves in a fan of its own width, each its own length
        n_ = 5 + r.randint(4)
        spread = .9 + r.rand() * .65
        L0 = 27 + r.rand() * 10
        lean = (r.rand() - .5) * .35
        angs = sorted([-math.pi / 2 + lean + spread * (2 * (i + r.rand() * .6) / n_ - 1) for i in range(n_)],
                      key=lambda a: -abs(a + math.pi / 2))
        angs = sorted(angs, key=lambda a: abs(a + math.pi / 2) > .45)
        for a in angs:
            bk = abs(a + math.pi / 2) < .45
            ln = L0 * (.72 + r.rand() * .5) * (1.0 if bk else .85)
            spoon(S, AX + (1 if a > -1.5 else -1), cy - ry + 2, a, ln, 6.0 + r.rand() * 1.4, mat=lf, back=bk)
        if r.rand() < .4:                       # an old outer leaf yellowing at its tip
            a = -2.95 if r.rand() < .5 else -.15
            m = spoon(S, AX, cy - ry + 4, a, 24, 5.5, mat='dryleaf', back=False)
    return finish(S, ['leaf', lf])


# ================================================================ pumpkin
def pumpkin(stage, seed=0):
    r = rng_of(seed * 7 + 2)
    lf = shifted_ramp('leaf' if stage >= 2 else 'leafb', seed + 21, hue=6, val=.06, sat=.06)
    S = Sprite(W, H)
    x, y = S.grid()
    jx = lambda: (r.rand() - .5) * 4
    if stage == 0:
        shadow(S, 9, 3)
        stem(S, [(AX, AY - 1), (AX, AY - 8)], 1.0, mat=lf, step=4)
        for a in (-2.7 + (r.rand() - .5) * .3, -.45 + (r.rand() - .5) * .3):
            m = ellipse(x, y, AX + math.cos(a) * 8, AY - 11 + math.sin(a) * 3, 7.6, 5.0, rot=a)
            S.put(m, lf, np.where(a < -1.5, 5, 4))
            S.put(m & (y > AY - 11 + math.sin(a) * 3 + 1.5), lf, 3)
    elif stage == 1:
        shadow(S, 14, 3.5)
        side = 1 if r.rand() < .5 else -1
        stem(S, [(AX - 2 * side, AY), (AX - 6 * side, AY - 3), (AX - 14 * side, AY - 2)], .8, mat=lf, step=3)
        lobed(S, AX + 7 + jx(), AY - 14, 9.5 * (.9 + r.rand() * .2), -1.4, mat=lf, back=True)
        lobed(S, AX - 7 + jx(), AY - 9, 10, -1.9, mat=lf)
        lobed(S, AX + 10 + jx(), AY - 6, 8.5 * (.9 + r.rand() * .2), -.9, mat=lf)
        for i in range(14):
            t = i / 13
            S.px(int(AX - (14 + t * 6) * side), int(AY - 2 - math.sin(t * 3.2) * 4), lf, 4, lock=False)
    elif stage == 2:
        shadow(S, 18, 4.5)
        lobed(S, AX - 9 + jx(), AY - 22, 10, -2.2, mat=lf, back=True)
        lobed(S, AX + 9 + jx(), AY - 22, 10, -1.0, mat=lf, back=True)
        px_ = AX + 3 + jx()
        fr = ellipse(x, y, px_, AY - 7, 8.5, 6.5)
        n, _ = ell_normal(x, y, px_, AY - 7, 8.5, 6.5)
        S.put(fr, 'pumpkg', step_of(bright(n) + .08))
        for gx in (-3.5, 0, 3.5):
            gm = fr & (np.abs((x - px_) - gx * np.sqrt(np.clip(1 - ((y - AY + 7) / 6.5) ** 2, 0, 1))) < .6) & (y > AY - 12)
            S.st[gm] = np.maximum(1, S.st[gm] - 2)
        S.put(ellipse(x, y, px_ - 1, AY - 14, 1.5, 2.2), 'bark', 3)
        lobed(S, AX - 12 + jx(), AY - 9, 9, -2.6, mat=lf)
        if r.rand() < .7:
            fx, fy = AX + 14 + jx(), AY - 15 + jx()
            fl = ellipse(x, y, fx, fy, 3.6, 2.8) | ellipse(x, y, fx, fy - 2, 1.6, 2.2)
            S.put(fl, 'straw', np.where(((x - fx) + (y - fy)) < 0, 5, 4))
            S.px(int(fx), int(fy), 'pumpkin', 1)
    else:
        shadow(S, 20, 5)
        # its own silhouette: the fruit's size, squat and place, and the leaves behind it (one to three, each its size)
        rx, ry = 19 + r.rand() * 8, 13 + r.rand() * 5
        cx, cy = AX + (r.rand() - .5) * 10, AY - ry + 2
        backs = [(-12, -22, 11, -2.3), (11, -24, 10.5, -.9), (0, -30, 9.5, -1.6), (-18, -14, 9, -2.7), (18, -15, 9, -.4)]
        r.shuffle(backs)
        for (dx_, dy_, rr_, a_) in backs[:1 + r.randint(3)]:
            lobed(S, cx + dx_ * (rx / 22) + jx(), AY + dy_ * (ry / 16) + jx() * .5, rr_ * (.8 + r.rand() * .4), a_, mat=lf, back=True)
        pm = shifted_ramp('pumpkin', seed + 22, hue=7, val=.05, sat=.05)
        fr = ellipse(x, y, cx, cy, rx, ry)
        fr &= ~((y < cy - ry + 1.5) & (np.abs(x - cx) < 2.5))
        n, _ = ell_normal(x, y, cx - 1, cy - 1, rx, ry)
        S.put(fr, pm, step_of(bright(n) + .12))
        ng = 3 + r.randint(3)
        gxs = np.sort(np.clip(np.linspace(-.62, .62, ng) + (r.rand(ng) - .5) * .28, -.8, .8))
        for gx in gxs:
            xs = cx + gx * rx * np.sqrt(np.clip(1 - ((y - cy) / ry) ** 2, 0, 1))
            short = (ry - 1.5) * (.6 + r.rand() * .4)
            gm = fr & (np.abs(x - xs) < .7) & (y - cy > -(ry - 1.5)) & (y - cy < short)
            S.st[gm] = np.maximum(1, S.st[gm] - 2)
        S.put(ellipse(x, y, cx - rx * .33, cy - ry * .35, 3.2, 2.0) & fr, pm, 5)
        if r.rand() < .35:                    # a pale scar where it lay on the soil, low on the right
            S.put(ellipse(x, y, cx + rx * .4, cy + ry * .55, 4, 2) & fr, 'seedpale', 2)
        lean = (r.rand() - .5) * 4
        stem(S, [(cx, cy - ry + 1), (cx + 1 + lean * .3, cy - ry - 3), (cx + 3 + lean, cy - ry - 5)], 1.6, mat='bark', step=3)
        if r.rand() < .7:
            fs = 1 if r.rand() < .5 else -1
            lobed(S, cx + fs * (rx - 6) + jx(), AY - 6, 7.5 + r.rand() * 2, -2.9 if fs < 0 else -.25, mat=lf)
        side = 1 if r.rand() < .6 else -1
        for i in range(16):
            t = i / 15
            S.px(int(cx + side * (rx - 4 + t * 9)), int(cy - 2 + math.sin(t * 3.4) * 3), lf, 3, lock=False)
    return finish(S, ['leaf', lf])


# ================================================================ cabbage
def blunt(S, bx, by, ang, ln, wd, mat, back=False, rib=True):
    """a cabbage leaf: a blunt superellipse blade (^2.6) with a gently waved rim, one body tone (the half facing the light
    a step up), ONLY a pale midrib"""
    x, y = S.grid()
    ux, uy = math.cos(ang), math.sin(ang)
    cx, cy = bx + ux * ln * .55, by + uy * ln * .55
    u = ((x - cx) * ux + (y - cy) * uy) / (ln * .55)
    v = ((x - cx) * uy - (y - cy) * ux) / (wd / 2)
    wave = 1 + .06 * np.sin(np.arctan2(v, u) * 7)
    m = (np.abs(u) ** 2.6 + np.abs(v) ** 2.6) <= wave
    nxv, nyv = uy, -ux
    lit_side = (nxv * LIGHT[0] + nyv * LIGHT[1]) > 0
    side_lit = (v > 0) if lit_side else (v < 0)
    st = np.where(side_lit, 4, 3)
    st = np.where(u > .7, np.minimum(st, 4), st)
    if back:
        st = np.maximum(2, st - 1)
    prev = S.alpha().copy()
    S.put(m, mat, st)
    if rib:
        S.put(m & (np.abs(v) < .12) & (u < .7) & (u > -.85), mat, 5 if not back else 4)
    overlap_line(S, m, prev)
    return m


def cabbage(stage, seed=0):
    r = rng_of(seed * 7 + 3)
    cm = shifted_ramp('cabbage', seed + 31, hue=5, val=.05, sat=.06)
    S = Sprite(W, H)
    x, y = S.grid()
    j = lambda a: a + (r.rand() - .5) * .35
    k = lambda v: v * (.88 + r.rand() * .24)
    if stage == 0:
        shadow(S, 8, 3)
        stem(S, [(AX, AY - 1), (AX, AY - 6)], 1.0, mat=cm, step=3)
        blunt(S, AX - 1, AY - 6, j(-2.7), k(11), 8.5, cm)
        blunt(S, AX + 1, AY - 6, j(-.45), k(11), 8.5, cm)
    elif stage == 1:
        # a low rosette seen from above at a slant: back leaves up, side leaves out, front leaves toward you, drawn back to
        # front so each overlaps the one behind with a dark line
        shadow(S, 13, 3.2)
        for (a, l, w, b) in [(-1.9, 13, 10.5, True), (-1.2, 13, 10.5, True), (-2.9, 16, 11.5, False), (-.25, 16, 11.5, False),
                             (2.5, 10.5, 9.5, False), (.7, 10.5, 9.5, False)]:
            blunt(S, AX, AY - 4, j(a), k(l), w, cm, back=b)
    elif stage == 2:
        shadow(S, 18, 4)
        fw = .85 + r.rand() * .35                            # how wide this rosette spreads
        for (a, l, w, b) in [(-1.57, 17, 14, True), (-2.25, 19, 15, True), (-.9, 19, 15, True), (-3.0, 20 * fw, 15, False),
                             (-.12, 20 * fw, 15, False), (2.45, 13, 13, False), (.7, 13, 13, False), (-1.9, 9, 9, False), (-1.25, 9, 9, False)]:
            if not b and r.rand() < .18:
                continue                                     # a leaf lost or not yet out
            blunt(S, AX, AY - 6, j(a), k(l), w, cm, back=b)
    else:
        shadow(S, 21, 4.5)
        # its own rosette: four to seven outer leaves, the back ones bigger and a step darker, the side ones reaching as
        # wide as this plant spreads; the head its own size and a little off centre
        fw = .8 + r.rand() * .45
        back_ = [(-1.57, 21, 18), (-2.3, 23, 19), (-.85, 23, 19)]
        sides = [(-3.05, 22 * fw, 16), (-.08, 22 * fw, 16), (-2.7, 18 * fw, 15), (-.45, 18 * fw, 15)]
        keep = 1 + r.randint(4)
        r.shuffle(sides)
        for (a, l, w) in back_[:2 + r.randint(2)]:
            blunt(S, AX, AY - 7, j(a), k(l), w * (.9 + r.rand() * .2), cm, back=True)
        for (a, l, w) in sides[:keep]:
            blunt(S, AX, AY - 7, j(a), k(l), w, cm, back=False)
        hr = 9.5 + r.rand() * 4.5
        hx_ = AX + (r.rand() - .5) * 5
        hc = AY - 9 - hr * .7 - r.rand() * 2
        hm = shifted_ramp('cabhead', seed + 32, hue=5, val=.04, sat=.05)
        head = ellipse(x, y, hx_, hc, hr, hr * (.78 + r.rand() * .14))
        n, _ = ell_normal(x, y, hx_ - 1, hc - 1, hr, hr * .86)
        prev = S.alpha().copy()
        S.put(head, hm, step_of(bright(n) + .14))
        overlap_line(S, head, prev)
        for (d, s_) in ((-1, 1), (1, -1)):
            seam = head & (np.abs((x - hx_) * d - hr * .35 - (y - hc) * .25 * s_) < .7) & (y > hc - hr * .5)
            S.st[seam] = np.maximum(1, S.st[seam] - 1)
        for (a, l, w) in [(2.5, 15, 14), (.65, 15, 14)][:1 + (r.rand() < .7)]:
            blunt(S, AX, AY - 5, j(a), k(l), w, cm, back=False)
        if r.rand() < .45:                       # a slug's ragged bite out of one outer leaf
            bx_, by_ = AX + (r.rand() - .5) * 30, AY - 6 - r.rand() * 6
            bite = ellipse(x, y, bx_, by_, 2.6, 2) & (S.mat == S.mid(cm))
            S.mat[bite] = -1
    return finish(S, [cm])


# ================================================================ corn
def ear(S, ex, ey, sd_e, scale, blight=False):
    """a ripe ear angled out from the stalk, its husk parted down both sides and peeled back at the tip, the kernels in
    2x2 blocks with dark seams between rows, a silk tuft at the tip (white on a blighted ear) and, blighted, a lit violet
    rim on the kernels' lit side"""
    x, y = S.grid()
    a = sd_e * .55
    dx, dy = math.sin(a), -math.cos(a)
    nx, ny = -dy, dx
    u = (x - ex) * dx + (y - ey) * dy
    v = (x - ex) * nx + (y - ey) * ny
    L, R = 16 * scale, 6.2 * scale
    body = (u / L) ** 2 + (v / R) ** 2 <= 1
    hk = 'husk' if not blight else 'blight'
    kn = 'kernel' if not blight else 'blightk'
    lit = ((x - ex) * -.6 + (y - ey) * -.8) > 0
    prev = S.alpha().copy()
    S.put(body, hk, np.where(lit, 4, 3))
    kw = 4.4 * scale * np.sqrt(np.clip(1 - (u / L) ** 2, 0, 1))
    kern = body & (u > -L * .35) & (np.abs(v) < kw)
    seam = ((np.floor(u) % 3) == 2) | ((np.floor(v + 30) % 3) == 2)
    if blight:
        S.put(kern, kn, np.where(seam, 1, np.where(lit, 3, 2)))
        rim = kern & ~nd.binary_erosion(kern) & lit
        S.put(rim, kn, 5)                                    # the lit violet rim
    else:
        S.put(kern, kn, np.where(seam, 2, np.where(lit, 5, 4)))
    # the husk's two parted flaps along the sides, peeling outward at the top
    for sgn in (-1, 1):
        flap = body & (np.abs(v - sgn * kw * .95) < 1.6 * scale) & (u > -L * .4)
        S.put(flap, hk, 5 if (sgn < 0) == (sd_e > 0) else 3)
        tipx, tipy = ex + dx * L * .55 + nx * sgn * R * 1.3, ey + dy * L * .55 + ny * sgn * R * 1.3
        ribbon(S, [(ex + dx * L * .1 + nx * sgn * R * .9, ey + dy * L * .1 + ny * sgn * R * .9), (tipx, tipy)],
               2.6 * scale, .8, hk, top_step=4, under_step=3)
    # the silk at the tip
    for k_ in range(4):
        ang = a + (k_ - 1.5) * .35
        sx0, sy0 = ex + dx * L * .95, ey + dy * L * .95
        ln = 5 + k_ % 2 * 3
        ribbon(S, [(sx0, sy0), (sx0 + math.sin(ang) * ln, sy0 - math.cos(ang) * ln + 2)], 1.4, .8,
               'linen' if blight else 'bark', top_step=5 if blight else 3, under_step=4 if blight else 2)
    overlap_line(S, body, prev)
    return body


def corn(stage, seed=0, blight=False):
    """corn, seeded by its square. Every random number is drawn in a fixed order, so the blighted plant on a square is
    built from the same numbers as the healthy one (its height, lean, leaf count, lengths and widths), then blackened,
    every leaf swung one way and let droop"""
    r = rng_of(seed * 7 + 4)
    lf = ('blight' if blight else shifted_ramp('cornleaf' if stage >= 2 else 'cornb', seed + 41, hue=5, val=.05, sat=.06))
    S = Sprite(W, H)
    x, y = S.grid()
    height = [22, 52, 98, 110][stage] * (.9 + r.rand() * .16)
    lean = (r.rand() - .5) * .08
    if blight:
        lean = lean * .5 + .02                      # bowed back from the way its leaves hang
    off = 13 if blight else 0                       # a blighted stalk stands to one side of its square, its blades across it
    sx = lambda yy: AX + off + (AY - yy) * lean
    shadow(S, 8 + stage * 3, 3)
    top = AY - height
    n_leaves = [2, 4, 7, 5][stage] + r.randint(3)
    gaps = .45 + r.rand(n_leaves)
    pos = np.cumsum(gaps) / gaps.sum()
    bases = [AY - 5 - (height - 16) * p_ * .92 for p_ in pos]
    side = 1 if r.rand() < .5 else -1
    draws = [r.rand(6) for _ in range(n_leaves)]
    sw = [1.0, 1.6, 2.2, 2.6][stage]
    stalk = np.zeros((H, W), bool)
    for yy in range(int(top), AY + 1):
        stalk |= (np.abs(x - sx(yy)) <= sw) & (np.abs(y - yy) < .6)
    S.put(stalk, lf, 2)
    S.put(stalk & (x < sx(y) - sw + 1.2), lf, 4)
    for i, by in enumerate(bases):
        lnf, upf, drf, wf, dryf, flip = draws[i]
        if flip < .72:
            side = -side
        sd_ = -1 if blight else side
        ln = (13 + stage * 7) * (.75 + lnf * .55) * (1.0 if i < n_leaves - 1 else .7)
        bx = sx(by)
        room = (W - 4 - bx) if sd_ > 0 else (bx - 4)
        reach = min(ln, room / 1.02)
        up = (.5 + upf * .5) * reach
        droop = (.5 + drf * .9) * ln * (1.6 if blight else 1.0)
        # a long blade: up and out, over, and hanging down (its length along the curve can be more than its reach)
        pts = [(bx, by), (bx + sd_ * reach * .35, by - up * .6), (bx + sd_ * reach * .72, by - up * .62 + droop * .1),
               (bx + sd_ * reach * .92, by - up * .25 + droop * .45), (bx + sd_ * reach * 1.0, by + droop * .7)]
        if blight:
            # long blades all swung one way: each arcs up and out to its own reach (the healthy leaf's length), then hangs
            # limp to its own depth; a few short and broken, a few long enough to trail near the ground
            reach = room * (.35 + lnf * .65)
            up_ = 4 + upf * 14
            hang = 8 + drf * 42
            pts = [(bx, by), (bx + sd_ * reach * .3, by - up_), (bx + sd_ * reach * .68, by - up_ * .8),
                   (bx + sd_ * reach * .95, by + hang * .3), (bx + sd_ * reach * 1.0, by + hang * .7),
                   (bx + sd_ * reach * .94, by + hang)]
            pts = [(px_, min(py_, AY - 2)) for (px_, py_) in pts]
        if stage < 2 and not blight:
            pts = pts[:4]
        wmax = [5.0, 7.5, 10.0, 11.0][stage] * (.85 + wf * .3)
        ribbon(S, pts, wmax, .6, lf, top_step=4, under_step=2, leaf=True, rib=stage >= 2)
        if stage == 3 and not blight and (dryf < .3 or i == 0):         # the lowest leaf and a few others drying at the tip
            ribbon(S, pts[-3:], wmax * .5, .6, 'dryleaf', top_step=3, under_step=2, leaf=True)
    if stage >= 2:
        # the tassel: green and small while it grows; gold and full when the corn is ripe
        tx_ = sx(top)
        nt = 4 if stage == 2 else 7
        tm = (lf if stage == 2 else 'kernel') if not blight else 'blight'
        for k_ in range(nt):
            a = -math.pi / 2 + (k_ - (nt - 1) / 2) * (.3 if stage == 2 else .36) + (r.rand() - .5) * .2
            ln = (7 if stage == 2 else 11) + r.rand() * 6
            ribbon(S, [(tx_, top + 2), (tx_ + math.cos(a) * ln * .6, top + 2 + math.sin(a) * ln * .6),
                       (tx_ + math.cos(a) * ln, top + 4 + math.sin(a) * ln * .7)], 1.8 if stage == 3 else 1.4, 1.0, tm,
                   top_step=5 if not blight else 4, under_step=3)
    if stage == 3:
        sd_e = 1 if r.rand() < .5 else -1
        two = r.rand() < .55
        e1 = AY - height * (.36 + r.rand() * .08)
        if blight:
            sd_e = 1                                 # on the bare side, where the eye finds it: black, its silk white
        ear(S, sx(e1) + sd_e * (4 if blight else 8), e1, sd_e, .85 if blight else 1.0, blight)
        if two:
            e2 = AY - height * (.56 + r.rand() * .06)
            sd2 = 1 if blight else -sd_e
            ear(S, sx(e2) + sd2 * (4 if blight else 7), e2, sd2, .75 if blight else .85, blight)
    if stage == 0:
        S.put(ellipse(x, y, AX, AY, 6, 2.2), 'soil', np.where(y < AY - .5, 4, 2))
    return finish(S, [lf])


# ================================================================ grapes on a trellis
def bunch(S, bx, by, r0, rows, seed, mat='grape'):
    """a hanging bunch: round berries of different sizes, overlapping, in a loose cone that is wide at the shoulders and
    narrows to one or two at the tip (never a grid); each berry a body with its shaded lower right and a dark line where
    it lies over another; ONE highlight for the whole cluster, on its upper left"""
    x, y = S.grid()
    r = rng_of(seed + 700)
    berries = []
    yy = by
    for k in range(rows):
        t = k / max(1, rows - 1)
        half = r0 * (2.6 - 2.0 * t ** 1.2) * (.85 + r.rand() * .3)
        n_ = max(1, int(round(half * 2 / (r0 * 1.45))))
        for c in range(n_):
            gx = bx + (c - (n_ - 1) / 2) * r0 * 1.45 + (r.rand() - .5) * r0 * .5 + (k % 2) * r0 * .3
            gy = yy + (r.rand() - .5) * r0 * .5
            berries.append((gx, gy, r0 * (.78 + r.rand() * .42)))
        yy += r0 * (1.2 + r.rand() * .3)
    berries.sort(key=lambda b: b[1])
    allm = np.zeros((S.h, S.w), bool)
    for (gx, gy, rr) in berries:
        m = ellipse(x, y, gx, gy, rr, rr)
        prev = S.alpha().copy()
        d = (x - gx) + (y - gy)
        S.put(m, mat, np.where(d > rr * .55, 2, np.where(d < -rr * .6, 4, 3)))
        overlap_line(S, m, prev)
        allm |= m
    # the cluster's one highlight: a soft bloom on its upper left
    ys_, xs_ = np.nonzero(allm)
    if len(xs_):
        hx_, hy_ = xs_.min() + (xs_.max() - xs_.min()) * .3, ys_.min() + (ys_.max() - ys_.min()) * .2
        S.put(allm & ellipse(x, y, hx_, hy_, r0 * .9, r0 * .7), mat, 5)
    return allm


def grapes(stage, seed=0):
    r = rng_of(seed * 7 + 5)
    lf = shifted_ramp('leaf', seed + 51, hue=6, val=.05, sat=.05)
    S = Sprite(W, H)
    x, y = S.grid()
    shadow(S, 10 + stage * 2, 3)
    post_h = [14, 60, 96, 96][stage] + (r.rand() - .5) * 12
    px_ = AX - 2 + (r.rand() - .5) * 3
    ptop = AY - post_h
    if stage == 0:
        # a stake to mark it and the sprout at its foot
        lfb = shifted_ramp('leafb', seed + 52, hue=5, val=.05, sat=.05)
        S.put((x >= px_ - 1) & (x < px_ + 2) & (y > ptop) & (y < AY + 1), 'post', np.where(x < px_, 4, 3))
        stem(S, [(px_ + 6, AY - 1), (px_ + 7, AY - 7), (px_ + 9, AY - 11)], 1.2, mat=lfb, step=3)
        lobed(S, px_ + 4, AY - 8, 4.5, -2.4, mat=lfb, back=True)
        lobed(S, px_ + 11, AY - 14, 7.5, -1.3, mat=lfb)                      # its first true leaf
        return finish(S, [lfb, 'post'])
    # the post: straight and planed, lit on its left face; the crossbar on top with its ends clear and a lit top face
    post = (x >= px_ - 2) & (x < px_ + 2) & (y > ptop) & (y < AY + 1)
    S.put(post, 'post', np.where(x < px_ - 1, 5, np.where(x >= px_ + 1, 2, 3)))
    if stage >= 2:
        bw = 22 + r.rand() * 8
        bar = (x > px_ - bw) & (x < px_ + bw) & (y > ptop - 1) & (y < ptop + 4)
        S.put(bar, 'post', np.where(y < ptop + 1, 5, np.where(y >= ptop + 3, 2, 3)))
    # the vine: up the post in a loose spiral, then out along the bar
    vh = [0, post_h * .7, post_h, post_h][stage]
    for i in range(int(vh)):
        yy = AY - i
        xx = px_ + 3.2 * math.sin(i * .16 + r.rand() * .1)
        S.put(ellipse(x, y, xx, yy, 1.4, 1.0), 'vine', 3 if math.sin(i * .16) > 0 else 2)
    if stage >= 2:
        for sd_ in (-1, 1):
            for i in range(22):
                S.put(ellipse(x, y, px_ + sd_ * (3 + i), ptop + 6 + 1.6 * math.sin(i * .5), 1.1, .9), 'vine', 3)
    # the leaves: in uneven clumps along the bar and down the post, back ones a step darker
    if stage == 1:
        spots = [(px_ + 5, AY - 20, 6, False), (px_ - 6, AY - 34, 6.5, True), (px_ + 6, AY - 46, 5.5, False)]
    else:
        spots = []
        for k_ in range(13 + r.randint(4)):
            t = r.rand()
            bx_ = px_ + (t - .5) * 56
            by_ = ptop + 2 + r.rand() * 16 + (abs(t - .5) * 12)
            spots.append((bx_, by_, 7.5 + r.rand() * 3, r.rand() < .45))
        for k_ in range(4):
            spots.append((px_ + (r.rand() - .5) * 14, ptop + 28 + k_ * 14 + r.rand() * 8, 6.5 + r.rand() * 2.5, r.rand() < .5))
    spots.sort(key=lambda s_: (not s_[3], s_[1]))
    for (bx_, by_, rr, back) in spots:
        lobed(S, min(max(bx_, rr + 3), W - rr - 3), by_, rr, -1.6 + (r.rand() - .5) * 1.4, mat=lf, back=back)
    if stage == 3:
        # three bunches hanging clear of each other, each its own size and length
        xs_ = sorted([px_ - 17 - r.rand() * 3, px_ + 1 + (r.rand() - .5) * 4, px_ + 19 + r.rand() * 3])
        for bi, bx_ in enumerate(xs_):
            by_ = ptop + 12 + r.rand() * 6
            S.put((np.abs(x - bx_) < .7) & (y > by_ - 6) & (y < by_), 'vine', 3)
            bunch(S, bx_, by_ + 1, 2.4 + r.rand() * .5, 4 + r.randint(3), seed * 3 + bi)
    return finish(S, [lf, 'vine'])


# ================================================================ withered and blighted
def withered_turnip(seed=0):
    """a turnip left thirsty for days: its leaves gone limp and straw-brown, lying out on the soil, the tips curled and
    crisp; the shoulder shrunk and dull"""
    r = rng_of(seed * 7 + 6)
    S = Sprite(W, H)
    x, y = S.grid()
    shadow(S, 15, 3.2, a=.35)
    sh = ellipse(x, y, AX, AY - 2, 6.5, 4) & (y < AY)
    S.put(sh, 'turnip', np.where(x < AX - 2, 3, 2))
    for (a, l, w) in [(-3.0, 24, 5.2), (-.12, 23, 5.2), (-2.55, 18, 4.6), (-.55, 19, 4.6), (-1.7, 12, 4.0)]:
        a += (r.rand() - .5) * .2
        spoon(S, AX, AY - 4, a, l * (.9 + r.rand() * .2), w, mat='dryleaf', back=a < -1.5 and a > -2.0)
    # the tips curled up and crisp: a darker hook at the end of the two long leaves
    for (a, l) in [(-3.0, 24), (-.12, 23)]:
        tx_, ty_ = AX + math.cos(a) * l, AY - 4 + math.sin(a) * l
        S.put(ellipse(x, y, tx_, ty_ - 2, 2.2, 2.2) & ~ellipse(x, y, tx_ + .8, ty_ - 1.2, 1.2, 1.2), 'dryleaf', 1)
    return finish(S, ['dryleaf'])


def withered_pumpkin(seed=0):
    """a pumpkin vine gone over: leaves brown and collapsing at the edges, the fruit small and sagging, a grey bloom of
    mould on its lower side"""
    r = rng_of(seed * 7 + 7)
    S = Sprite(W, H)
    x, y = S.grid()
    shadow(S, 18, 4, a=.35)
    lobed(S, AX - 12, AY - 16, 10, -2.4, mat='dryleaf', back=True)
    lobed(S, AX + 12, AY - 14, 9, -.8, mat='dryleaf', back=True)
    cx, cy, rx, ry = AX + 2, AY - 8, 13, 8.5
    fr = ellipse(x, y, cx, cy, rx, ry) & ~((y < cy - ry + 1.5) & (np.abs(x - cx) < 2))
    n, _ = ell_normal(x, y, cx - 1, cy - 1, rx, ry)
    S.put(fr, 'rotap', step_of(bright(n) + .05))
    for gx in (-.5, 0, .5):
        xs = cx + gx * rx * np.sqrt(np.clip(1 - ((y - cy) / ry) ** 2, 0, 1))
        S.st[fr & (np.abs(x - xs) < .7)] = 1
    mould = fr & (y > cy + 2) & (vnoise(W, H, 4, seed + 77, wrap=False) > .45)
    S.put(mould, 'seedpale', 2)
    stem(S, [(cx, cy - ry + 1), (cx - 2, cy - ry - 3)], 1.4, mat='bark', step=2)
    lobed(S, AX - 14, AY - 4, 8, -2.9, mat='dryleaf')
    return finish(S, ['dryleaf'])


def blight_corn(seed=0, stage=3):
    """the story's blight (ch. 11): overnight the corn on the Acre turns black. Generated per square: the SAME seeded plant
    that grew there (its height, lean, leaf count and lengths), black to the root, an oily violet sheen, every leaf swung
    the same way and hanging limp, the ears black with a violet rim, the silk gone white"""
    return corn(stage, seed, blight=True)


# ================================================================ the apple tree
def apple_tree(seed=0, night=False):
    """an old apple tree in fruit (today's apple_tree, 91x130 -> 182x260, anchor 86,218): a short leaning trunk with a
    split, three limbs, a broad rounded crown of clumps, red apples on the lit and middle clumps (never in the deep step),
    a few windfalls on the grass, some gone brown"""
    import nature2x as N
    r = rng_of(seed + 900)
    W_, H_, AX_, AY_ = 182, 260, 86, 218
    S = Sprite(W_, H_)
    x, y = S.grid()
    N.blob_shadow(S, AX_ + 14, AY_ + 1, 70, 15, a=.5)
    bark = shifted_ramp('bark', seed + 901, hue=5, val=.06)
    tm = N.trunk(S, AX_, AY_ - 2, 140, 11, 16, mat=bark, seed=seed + 3, lean=-.06, flare=1.4)
    N.bark_texture(S, tm, seed=seed + 4)
    for pts, w0, w1 in [([(AX_ - 4, 150), (AX_ - 24, 126), (AX_ - 46, 110)], 6, 3), ([(AX_ + 6, 148), (AX_ + 26, 124), (AX_ + 50, 114)], 6, 3),
                        ([(AX_, 136), (AX_ + 2, 110), (AX_ + 6, 88)], 6, 3)]:
        N.limb(S, pts, w0, w1, mat=bark)
    # the crown's own ramp: saturated greens whose lit step stays darker than the moonlit grass blades (lum 92 against the
    # blades' 99), so under the moon the crown sits below the ground's highlights instead of turning to snow
    mat = shifted_ramp('appleleaf', seed + 902, hue=5, val=.03, sat=.04)
    Cs = [(60, 66, 36, 28, -.24, 1), (118, 58, 38, 28, -.22, 2), (36, 104, 28, 24, -.18, 3), (146, 100, 28, 24, -.28, 4),
          (84, 84, 40, 32, -.04, 5), (64, 126, 32, 20, -.08, 6), (116, 124, 32, 20, -.16, 7), (88, 44, 30, 22, .06, 8)]
    Cs = [(90 + (cx - 90) * 1.14 + (r.rand() - .5) * 10, cy + 14 + (r.rand() - .5) * 8, rx * (1.0 + r.rand() * .2), ry * (1.0 + r.rand() * .2), b, sd + seed * 13)
          for (cx, cy, rx, ry, b, sd) in Cs]
    Cs = [(min(max(cx, rx + 4), W_ - rx - 4), max(cy, ry + 4), rx, ry, b, sd) for (cx, cy, rx, ry, b, sd) in Cs]
    back = np.zeros((H_, W_), bool)
    for (cx, cy, rx, ry, b, sd) in Cs:
        back |= ellipse(x, y, cx, cy, rx * .92, ry * .92)
    S.put(back, mat, 1)
    N.crown_clumps(S, Cs, mat, crown=(90, 90, 80, 62), bias=.16, leaf=(4.4, 3.2), gap=5.0)
    crown = S.is_mat(mat)
    below = np.zeros_like(crown); below[:-3] = crown[3:]
    S.st[crown & ~below & (y > 100)] = 1
    N.fill_holes(S, mat, 1)
    S.melt(6, mats=[mat])
    # the apples: on lit and middle leaves only, each a ball lit on its upper left with a pale point and a stalk
    pts = []
    for k_ in range(120):
        ax_, ay_ = 10 + r.rand() * 162, 30 + r.rand() * 125
        if not crown[int(ay_), int(ax_)] or S.st[int(ay_), int(ax_)] < 3:
            continue
        if any(math.hypot(ax_ - p[0], ay_ - p[1]) < 11 for p in pts):
            continue
        pts.append((ax_, ay_))
        if len(pts) >= 19:
            break
    for (ax_, ay_) in pts:
        rr = 3.6 + r.rand() * 1.0
        am = ellipse(x, y, ax_, ay_, rr, rr * .92)
        n, _ = ell_normal(x, y, ax_ - .5, ay_ - .5, rr, rr)
        apm = 'apple' if r.rand() < .8 else 'appleg'
        S.put(am, apm, np.clip(step_of(bright(n) + .15), 2, 5))
        S.px(int(ax_ - 1), int(ay_ - 2), apm, 5)
        S.px(int(ax_), int(ay_ - rr - .5), 'bark', 2)
    # windfalls on the grass under the crown, two gone brown
    for k_ in range(5):
        fx, fy = AX_ - 40 + r.rand() * 90, AY_ - 4 + r.rand() * 12
        rr = 3.6 + r.rand()
        am = ellipse(x, y, fx, fy, rr, rr * .85)
        apm = 'rotap' if k_ < 2 else 'apple'
        n, _ = ell_normal(x, y, fx - .5, fy - .5, rr, rr)
        S.put(am, apm, np.clip(step_of(bright(n) + .1), 2, 5))
    S.outline(lit_step=1)
    return S, (W_, H_, AX_, AY_)


# ================================================================ the inventory icons (32 px; 64 at 2x), the P1e style
def icon_finish(S):
    """the P1e tool icons' rules: one dark outline all round, a top-left light, a few flat steps per material"""
    S.melt(3)
    S.outline(lit_step=None)
    return S


def icon(kind, seed=0):
    S = Sprite(64, 64)
    x, y = S.grid()
    if kind == 'turnip':
        cx, cy = 32, 38
        bulb = ellipse(x, y, cx, cy, 15, 14)
        n, _ = ell_normal(x, y, cx - 2, cy - 2, 15, 14)
        st = np.clip(step_of(bright(n) + .12), 2, 5)
        purple = y < cy - 1 + 2 * np.sin((x - cx) * .4)
        S.put(bulb & purple, 'turnip', st)
        S.put(bulb & ~purple, 'root', np.clip(st + 1, 3, 5))             # the white root stays pale, shaded a step at most
        S.put(ellipse(x, y, cx - 6, cy - 7, 3, 2) & bulb, 'turnip', 5)
        S.put(poly(x, y, [(cx - 1.5, cy + 13), (cx + 1.5, cy + 13), (cx + 1, cy + 22), (cx, cy + 23)]), 'root', 3)      # taproot
        for (a, l, wd) in [(-2.1, 20, 7), (-1.45, 22, 7.5), (-.95, 19, 7)]:
            spoon(S, cx + 1, cy - 12, a, l, wd, mat='leaf', crinkle=False)
    elif kind == 'pumpkin':
        cx, cy, rx, ry = 32, 38, 25, 18
        fr = ellipse(x, y, cx, cy, rx, ry) & ~((y < cy - ry + 2) & (np.abs(x - cx) < 3))
        n, _ = ell_normal(x, y, cx - 2, cy - 2, rx, ry)
        S.put(fr, 'pumpkin', np.clip(step_of(bright(n) + .12), 2, 5))
        for gx in (-.6, -.2, .2, .6):
            xs = cx + gx * rx * np.sqrt(np.clip(1 - ((y - cy) / ry) ** 2, 0, 1))
            S.st[fr & (np.abs(x - xs) < .8) & (np.abs(y - cy) < ry - 2)] = 2
        S.put(ellipse(x, y, cx - 10, cy - 7, 4, 2.4) & fr, 'pumpkin', 5)
        stem(S, [(cx, cy - ry + 1), (cx + 1, cy - ry - 5), (cx + 4, cy - ry - 8)], 2.2, mat='bark', step=3)
        S.put(ellipse(x, y, cx - 1, cy - ry - 3, 1.2, 2) , 'bark', 4)
        lobed(S, cx - 14, cy - ry - 1, 7, -2.4, mat='leaf')
    elif kind in ('corn', 'ghostcorn', 'blackcorn'):
        # a cob lying on the diagonal like the tools, its husk peeled back from the kernels
        kn = {'corn': 'kernel', 'ghostcorn': 'ghostk', 'blackcorn': 'blightk'}[kind]
        hk = {'corn': 'husk', 'ghostcorn': 'linen', 'blackcorn': 'blight'}[kind]
        ang = -math.pi / 4
        cx, cy = 34, 30
        cob = ellipse(x, y, cx - (2 if kind == 'blackcorn' else 0), cy + (2 if kind == 'blackcorn' else 0), 25, 9.5, rot=ang)
        u = ((x - cx) * math.cos(ang) + (y - cy) * math.sin(ang))
        v = (-(x - cx) * math.sin(ang) + (y - cy) * math.cos(ang))
        seam = ((np.floor(u + 40) % 4) == 3) | ((np.floor(v + 40) % 4) == 3)        # rows of kernels, 3 px each, a dark seam
        lit = v < -2
        if kind == 'blackcorn':
            st = np.where(seam, 1, np.where(lit, 3, 2))
        else:
            st = np.where(seam, 2, np.where(lit, 5, 4))
            st = np.where((v > 5) & ~seam, st - 1, st)
        S.put(cob, kn, st)
        if kind == 'blackcorn':
            rim = cob & ~nd.binary_erosion(cob, iterations=2) & (v < 0)
            S.put(rim, kn, 5)                                                          # a lit violet rim on its upper side
            tx_, ty_ = cx + 25 * math.cos(ang), cy + 25 * math.sin(ang)
            for k_ in range(5):                                                        # the silk gone white
                a_ = ang + (k_ - 2) * .3
                ribbon(S, [(tx_ - 4, ty_ + 4), (tx_ + math.cos(a_) * 6, ty_ + math.sin(a_) * 6), (tx_ + math.cos(a_) * 10 + 1, ty_ + math.sin(a_) * 10 + 2)],
                       2.4, 1.2, 'linen', top_step=5, under_step=4)
        for (sgn, a2) in ((1, .5), (-1, -.4)):
            hus = poly(x, y, [(cx - 14, cy + 22), (cx - 24 + sgn * 4, cy + 30), (cx - 4 + sgn * 12, cy + 12 + sgn * 3)]) | \
                  ellipse(x, y, cx - 10 + sgn * 6, cy + 14 + sgn * 2, 10, 4.5, rot=ang + a2)
            S.put(hus & ~cob | (hus & (u < -14)), hk, 3 if sgn > 0 else 4)
        S.put(ellipse(x, y, cx - 22, cy + 24, 3, 3), hk, 2)
    elif kind == 'grapes':
        S.put(poly(x, y, [(31, 6), (34, 6), (35, 14), (32, 15)]), 'vine', 3)
        lobed(S, 42, 12, 8, -1.0, mat='leaf')
        bunch(S, 30, 17, 5.8, 6, 11)
    elif kind == 'cabbage':
        for (a, l, w, b) in [(-2.75, 27, 24, True), (-.4, 27, 24, True), (2.55, 21, 22, False), (.6, 21, 22, False)]:
            blunt(S, 32, 38, a, l, w, 'cabbage', back=b)
        head = ellipse(x, y, 32, 31, 18, 16)
        n, _ = ell_normal(x, y, 30, 29, 18, 16)
        S.put(head, 'cabhead', np.clip(step_of(bright(n) + .16), 2, 5))
        for d in (-1, 1):
            S.st[head & (np.abs((x - 32) * d - 6 - (y - 32) * .3) < .8) & (y > 26)] = 2
    elif kind == 'apple':
        cx, cy = 32, 36
        cy = 38
        am = ellipse(x, y, cx - 9, cy, 16, 19) | ellipse(x, y, cx + 9, cy, 16, 19)
        am &= ~ellipse(x, y, cx, cy - 20, 4, 4)
        n, _ = ell_normal(x, y, cx - 3, cy - 3, 25, 20)
        S.put(am, 'apple', np.clip(step_of(bright(n) + .12), 2, 5))
        S.put(ellipse(x, y, cx - 9, cy - 7, 3.5, 2.4) & am, 'apple', 5)
        stem(S, [(cx, cy - 15), (cx + 2, cy - 25)], 1.6, mat='bark', step=3)
        S.put(ellipse(x, y, cx + 10, cy - 23, 8, 3.8, rot=-.4), 'leaf', np.where(y < cy - 23, 5, 3))
    return icon_finish(S)


PACKET = {'turnip': ('turnip', 0), 'pumpkin': ('pumpkin', 1), 'corn': ('kernel', 2), 'grapes': ('grape', 3), 'cabbage': ('cabbage', 4)}


def seed_packet(kind):
    """a paper seed packet, upright: its top folded over and crimped, the crop drawn on its face, a coloured band with the
    maker's marks (no text), each packet worn its own way (a torn corner, a crease, a stain)"""
    band, k = PACKET[kind]
    r = rng_of(k + 300)
    S = Sprite(64, 64)
    x, y = S.grid()
    X0, X1, Y0, Y1 = 14, 50, 6, 60
    tilt = (k - 2) * .02
    xx = x - (y - 32) * tilt
    body = (xx >= X0) & (xx < X1) & (y >= Y0 + 6) & (y < Y1)
    S.put(body, 'paperp', np.where(xx < X0 + 3, 5, np.where(xx >= X1 - 3, 3, 4)))
    flap = (xx >= X0) & (xx < X1) & (y >= Y0) & (y < Y0 + 7)
    S.put(flap, 'paperp', np.where(y < Y0 + 2, 5, 3))
    S.put(flap & (((xx.astype(int)) % 4) == 0) & (y < Y0 + 2), 'paperp', 3)                 # the crimp
    S.put((xx >= X0) & (xx < X1) & (np.abs(y - (Y0 + 7)) < .8), 'paperp', 2)               # the fold's shadow
    S.put((xx >= X0 + 2) & (xx < X1 - 2) & (y >= Y1 - 12) & (y < Y1 - 3), band, np.where(y < Y1 - 10, 4, 3))
    for i in range(5):
        S.put((np.abs(xx - (X0 + 7 + i * 5.5)) < 1.2) & (np.abs(y - (Y1 - 7)) < 1), 'paperp', 5)
    # wear: each its own
    if k % 3 == 1:
        S.put(body & (np.abs((xx - X0) - (y - Y0) * .4 - 18) < .6), 'paperp', 3)              # a crease
    if k == 3:
        S.put(body & ellipse(x, y, X0 + 9, Y0 + 30, 5, 4), 'paperp', 3)                       # a water stain
    # the crop on the face, over any crease
    mini = icon(kind)
    sm = Image.fromarray(mini.rgba(), 'RGBA').resize((30, 30), Image.NEAREST)
    a_ = np.asarray(sm)
    # draw it as material pixels by sampling the icon's own sprite at half size
    sub_m = mini.mat[1::2, 1::2]
    sub_s = mini.st[1::2, 1::2]
    oy, ox = Y0 + 9, 32 - 16
    for j_ in range(sub_m.shape[0]):
        for i_ in range(sub_m.shape[1]):
            if sub_m[j_, i_] >= 0:
                st_ = int(sub_s[j_, i_])
                st_ = 0 if st_ == 0 else (2 if st_ <= 2 else (4 if st_ >= 4 else 3))      # three steps at this size
                S.px(int(ox + i_ + (oy + j_ - 32) * tilt), oy + j_, mini.mats[sub_m[j_, i_]], st_, lock=False)
    if k % 2 == 0:
        S.mat[(xx >= X1 - 5) & (y >= Y1 - 5) & ((xx - (X1 - 5)) + (y - (Y1 - 5)) > 4)] = -1     # a torn corner
    return icon_finish(S)


# ================================================================ the field at play scale, and the sheets
import ground2x as G
import pc2x as P
import w0
import today2x as T

FW, FH = 1280, 720                          # one desktop screen at 2x
TILE = 64
I0, J0 = 5, 4                               # the plot's top-left tile; 8 x 4 tiles (today's W0 plot, so TODAY's soil fits)
PLOT = [(I0 + c, J0 + r) for r in range(4) for c in range(8)]
WET = {(i, j) for (i, j) in PLOT if i <= I0 + 3}
LAYOUT = {   # row by row, back to front: what grows in each square (a stage 0-3, 'seed' or 'withered'); the tall corn and
    # grapes share the back row, so nothing in front hides their feet
    J0: [('corn', 3), ('corn', 3), ('corn', 2), ('corn', 3), ('corn', 1), ('grapes', 3), ('grapes', 2), ('grapes', 3)],
    J0 + 1: [('cabbage', 3), ('cabbage', 2), ('cabbage', 3), ('cabbage', 1), ('cabbage', 0), ('cabbage', 3), ('cabbage', 2), ('cabbage', 'seed')],
    J0 + 2: [('pumpkin', 3), ('pumpkin', 3), ('pumpkin', 2), ('pumpkin', 1), ('pumpkin', 0), ('pumpkin', 'seed'), ('pumpkin', 3), ('pumpkin', 'withered')],
    J0 + 3: [('turnip', 'seed'), ('turnip', 0), ('turnip', 1), ('turnip', 2), ('turnip', 3), ('turnip', 3), ('turnip', 2), ('turnip', 'withered')],
}
TREE = (1060, 470)
PLAYER_DAY, PLAYER_NIGHT = (250, 560), (604, 572)
KINDS = ['turnip', 'pumpkin', 'corn', 'grapes', 'cabbage']


def plant(kind, stage, seed, blight=False):
    if blight and kind == 'corn' and isinstance(stage, int):
        return blight_corn(seed, stage)
    if stage == 'seed':
        return seed_hole(kind, seed)
    if stage == 'withered':
        return withered_turnip(seed) if kind == 'turnip' else withered_pumpkin(seed)
    if stage == 'blight':
        return blight_corn(seed)
    return {'turnip': turnip, 'pumpkin': pumpkin, 'corn': corn, 'grapes': grapes, 'cabbage': cabbage}[kind](stage, seed)


def field_ground():
    layers = [('path', lambda x, y: 26 - np.abs(y - (650 + 8 * np.sin(x * .006))), 5),
              ('dirt', lambda x, y: P.ell_f(x, y, 250, 580, 120, 40), 8)]
    g = G.Ground(FW, FH, layers, set(PLOT), WET, seed=21, drift=vnoise(FW, FH, 140, 31, wrap=False))
    g.render()
    return g


def field(night=False, blight=False):
    """the planted plot on one screen: corn at the back (two blighted at the end), grapes on their trellises and
    cabbages, pumpkins, turnips in front; the watered half on the left; the apple tree; the player"""
    g = field_ground()
    card = P.Card(FW, FH)
    plants = []
    for j, row in LAYOUT.items():
        for c, (kind, stage) in enumerate(row):
            i = I0 + c
            sd = int(hash2(i, j, 77) * 1e6)
            S = plant(kind, stage, sd, blight)
            card.add(S, (W, H, AX, AY), i * TILE + 32, j * TILE + 46, f'{kind}:{stage}')
            plants.append((kind, stage, i, j, S))
    St, mt = apple_tree(3)
    card.add(St, mt, *TREE, 'tree')
    # tufts in drifts on the grass, kept off the plot and the path
    tufts = {k: [G.tuft(k, seed=k * 7 + s_) for s_ in range(4)] for k in range(4)}
    df = vnoise(FW, FH, 140, 61, wrap=False)
    for (x, y) in poisson(FW, FH, 22, seed=7, dens=lambda x, y: min(1, max(0, (df[int(y), int(x)] - .42) * 3))):
        if g.L[int(y), int(x)] != 0:
            continue
        S = tufts[int(hash2(int(x), int(y), 2) * 4)][int(hash2(int(x), int(y), 3) * 4)]
        card.sc.decal(S, x - S.w / 2, y - S.h + 2)
    pp = PLAYER_NIGHT if night else PLAYER_DAY
    im = Image.open(w0.PL_DAY if hasattr(w0, 'PL_DAY') else os.path.join(w0.STYLE2, 'm_tee_swept_idle_S.png')).convert('RGBA')
    card.add_img(im, pp[0], pp[1], 48, 120, 'player')
    card.sc.shadows.append((int(pp[0]) - 18, int(pp[1]) - 4, Image.fromarray(soft_ellipse(36, 9, 18, 4.5, 15, 3.6, a=.5), 'RGBA')))
    base = card.compose(g.img)
    if night:
        out = night_grade(base, pp)
    else:
        out = base * (np.array(w0.AMBS['day'], np.float32) / 255)
    return P.to_img(out), dict(card=card, plants=plants, ground=g, player=pp)


def night_grade(base, pp):
    """W0's night: the moon wash, and the lantern at the player's hip (ten paces, a flame's fall)"""
    H_, W_ = base.shape[:2]
    ys, xs = np.mgrid[0:H_, 0:W_].astype(np.float32)
    FALL = [(0, 1), (.05, .95), (.1, .85), (.17, .68), (.25, .5), (.33, .36), (.42, .24), (.5, .16), (.6, .095),
            (.7, .055), (.8, .03), (.9, .012), (1, 0)]
    LCOL = [(0, (255, 206, 140)), (.13, (255, 172, 92)), (.38, (255, 140, 60)), (.7, (224, 108, 42)), (1, (188, 84, 32))]
    u = np.sqrt(((xs - pp[0] - 8) / 640) ** 2 + ((ys - pp[1] + 10) / (640 * .78)) ** 2)
    f = np.interp(u, [p_[0] for p_ in FALL], [p_[1] for p_ in FALL])
    col = np.stack([np.interp(u, [c[0] for c in LCOL], [c[1][k] for c in LCOL]) for k in range(3)], -1) / 255
    Lm = (f * 1.15)[..., None] * col
    return base * Lm + w0.moon_wash((np.clip(base, 0, 1) * 255).astype(np.uint8))


TODAY_SPR = {'corn': lambda s: f'corn_{min(s, 2)}', 'turnip': lambda s: f'turnip_{s}', 'pumpkin': lambda s: f'pumpkin_{s}',
             'grapes': lambda s: f'grapes_{s}', 'cabbage': lambda s: f'cabbage_{s}'}


def today_field(night=False):
    """the same plot drawn with TODAY's art, doubled pixel for pixel: the grass texture, the tilled squares as the game
    paints them (W0's captures), today's crop stages (no seed, withered or blight drawings exist), today's apple tree and
    player"""
    a = np.zeros((FH, FW, 3), np.uint8)
    tex = T.tex('grass')
    yy, xx = np.mgrid[0:FH, 0:FW]
    a[:] = tex[yy % 384, xx % 384]
    bg = Image.fromarray(a).convert('RGBA')
    for (i, j) in PLOT:
        p = os.path.join(T.SOIL_DIR, f'{19 + i - I0}_{9 + j - J0}.png')
        if os.path.exists(p):
            t = Image.open(p).convert('RGBA').resize((64, 64), Image.NEAREST)
            bg.alpha_composite(t, (i * TILE, j * TILE))
    items = []
    for j, row in LAYOUT.items():
        for c, (kind, stage) in enumerate(row):
            if not isinstance(stage, int):
                continue
            im, ax, ay = T.spr(TODAY_SPR[kind](stage))
            items.append((j * TILE + 46, im, (I0 + c) * TILE + 32 - ax, j * TILE + 46 - ay))
    im, ax, ay = T.spr('apple_tree')
    items.append((TREE[1], im, TREE[0] - ax, TREE[1] - ay))
    pl = Image.open(os.path.join(w0.REPO2D, 'spr', 'lpc', 'farmer.png')).convert('RGBA').crop((0, 640, 48, 704)).resize((96, 128), Image.NEAREST)
    pp = PLAYER_NIGHT if night else PLAYER_DAY
    items.append((pp[1], pl, pp[0] - 48, pp[1] - 120))
    for (_, im, x0, y0) in sorted(items, key=lambda t: t[0]):
        bg.alpha_composite(im, (int(x0), int(y0)))
    if night:
        base = np.asarray(bg.convert('RGB')).astype(np.float32) / 255
        return P.to_img(night_grade(base, pp))
    return bg.convert('RGB')


def label(im, text, xy=(6, 4)):
    d = ImageDraw.Draw(im)
    x, y = xy
    d.rectangle((x - 3, y - 2, x + 7 * len(text) + 8, y + 12), fill=(16, 14, 18))
    d.text((x, y), text, fill=(232, 222, 200))
    return im


def side(ims, gap=20, bg=(12, 12, 14)):
    s = Image.new('RGB', (sum(i.width for i in ims) + gap * (len(ims) - 1), max(i.height for i in ims)), bg)
    x = 0
    for i in ims:
        s.paste(i.convert('RGB'), (x, 0))
        x += i.width + gap
    return s


def stack(ims, gap=20, bg=(12, 12, 14)):
    s = Image.new('RGB', (max(i.width for i in ims), sum(i.height for i in ims) + gap * (len(ims) - 1)), bg)
    y = 0
    for i in ims:
        s.paste(i.convert('RGB'), (0, y))
        y += i.height + gap
    return s


def zoom(im, k):
    return im.resize((im.width * k, im.height * k), Image.NEAREST)


def soil_strip(n, wet=False, j=0):
    """a strip of n tilled squares (W0's soil) to stand a row of stages on"""
    tl = {(i, j) for i in range(n)}
    img = np.zeros((TILE, n * TILE, 3), np.uint8)
    for i in range(n):
        t, st = G.soil_tile((i - 1, j) in tl and False, False, (i + 1, j) in tl, (i - 1, j) in tl, wet, i, j, steps=True)
        a_ = t[..., 3] > 0
        sub = img[:, i * TILE:(i + 1) * TILE]
        sub[a_] = t[..., :3][a_]
    return Image.fromarray(img).convert('RGBA')


def stage_row(kind, seeds=(11, 12, 13)):
    """one crop's stages on a strip of soil: the seed, 0, 1, 2, 3, then two more ripe ones of other seeds, the player at
    the start for scale"""
    cols = [('seed', seeds[0])] + [(s_, seeds[0]) for s_ in range(4)] + [(3, seeds[1]), (3, seeds[2])]
    n = len(cols) + 2
    strip = soil_strip(n)
    canvas = Image.new('RGBA', (n * TILE, 150), (70, 88, 46, 255))
    canvas.alpha_composite(strip, (0, 150 - TILE))
    pl = Image.open(os.path.join(w0.STYLE2, 'm_tee_swept_idle_S.png')).convert('RGBA')
    canvas.alpha_composite(pl, (32 + 16 - 48, 150 - 18 - 120))
    for k, (st, sd) in enumerate(cols):
        S = plant(kind, st, sd)
        im = S.image()
        canvas.alpha_composite(im, ((k + 2) * TILE + 32 - AX, 150 - 18 - AY))
    return canvas


def stages_sheet(out):
    rows = []
    for kd in KINDS:
        rows.append(label(stage_row(kd), f'{kd}: the seed, stages 0-3, two more ripe of other seeds (1:1, 2x art; the player for scale)'))
    ex = Image.new('RGBA', (6 * TILE, 150), (70, 88, 46, 255))
    ex.alpha_composite(soil_strip(6), (0, 150 - TILE))
    for k, S in enumerate([withered_turnip(5), withered_pumpkin(5), corn(3, 9), blight_corn(9), blight_corn(10)]):
        ex.alpha_composite(S.image(), ((k + 1) * TILE + 32 - AX, 150 - 18 - AY))
    rows.append(label(ex, 'withered: a turnip, a pumpkin vine | the ripe corn, then the blight (ch. 11: black overnight)'))
    s = stack(rows, gap=8)
    s.save(os.path.join(out, 'C0_stages.png'))
    zoom(s, 2).save(os.path.join(out, 'C0_stages_2x.png'))


def today_vs_new_stages(out):
    rows = []
    for kd in KINDS:
        olds = []
        for s_ in range(4):
            try:
                im, ax, ay = T.spr(f'{kd}_{s_}')
                olds.append(im)
            except KeyError:
                olds.append(Image.new('RGBA', (64, 128), (0, 0, 0, 0)))
        o = Image.new('RGBA', (4 * 66, 132), (84, 48, 32, 255))
        for k, im in enumerate(olds):
            o.alpha_composite(im, (k * 66 + 32 - im.width // 2, 128 - im.height))
        n = Image.new('RGBA', (4 * 66, 132), (84, 48, 32, 255))
        for k in range(4):
            n.alpha_composite(plant(kd, k, 11).image(), (k * 66, 128 - H + (H - AY) - 8))
        rows.append(side([label(zoom(o, 2), f'TODAY {kd} 0-3 (1x art doubled, then 2x)'), label(zoom(n, 2), f'NEW {kd} 0-3 (2x art, then 2x)')]))
    stack(rows, gap=10).save(os.path.join(out, 'today_vs_new_stages.png'))


ICONS = ['turnip', 'pumpkin', 'corn', 'grapes', 'cabbage', 'apple', 'ghostcorn', 'blackcorn']
TODAY_ICON = {'turnip': 'icon32_turnip', 'pumpkin': 'icon32_pumpkin', 'corn': 'icon32_corn', 'grapes': 'icon32_grapes',
              'cabbage': 'icon32_cabbage', 'apple': None, 'ghostcorn': 'icon32_it_ghostcorn', 'blackcorn': None}
P1E = os.path.join(HERE, '..', 'judge', 'pl2_p1e_tools')


def slot(im, k=1):
    """an inventory slot as P1e shows its icons: a dark wood frame, the icon centred"""
    s = Image.new('RGBA', (64 * k + 12, 64 * k + 12), (58, 36, 22, 255))
    d = ImageDraw.Draw(s)
    d.rectangle((1, 1, s.width - 2, s.height - 2), outline=(150, 96, 54, 255), width=2)
    s.alpha_composite(im.resize((64 * k, 64 * k), Image.NEAREST) if im.width == 64 else im, (6, 6))
    return s


def icons_sheet(out, new_icons, packets):
    rows = []
    for kd in ICONS:
        ims = []
        t = TODAY_ICON[kd]
        if t:
            ti, _, _ = T.spr(t)
            ims.append(label(slot(ti), 'TODAY'))
        else:
            ims.append(label(Image.new('RGBA', (76, 76), (30, 24, 20, 255)), 'none'))
        ims += [label(slot(new_icons[kd]), f'NEW {kd}'), slot(new_icons[kd], 2)]
        rows.append(side(ims, gap=10))
    prow = []
    for kd in KINDS:
        ti, _, _ = T.spr(f'icon32_seed_{kd}')
        prow.append(side([label(slot(ti), 'TODAY'), label(slot(packets[kd]), f'NEW {kd} seed'), slot(packets[kd], 2)], gap=6))
    tools = []
    for n in ('icon32_hoe', 'icon32_can', 'icon32_it_sickle'):
        p = os.path.join(P1E, n + '.png')
        if os.path.exists(p):
            tools.append(slot(Image.open(p).convert('RGBA')))
    setrow = side([label(side(tools, gap=6), "P1e's tool icons (the set's style)")] +
                  [slot(new_icons[k]) for k in ('turnip', 'pumpkin', 'corn', 'grapes')], gap=6) if tools else None
    parts = [stack(rows, gap=6), stack(prow, gap=6)] + ([setrow] if setrow else [])
    stack(parts, gap=24).save(os.path.join(out, 'C0_icons.png'))


def soil_sheet(out):
    dry, wet = soil_strip(3), soil_strip(3, wet=True)
    olds = []
    for n in ('19_10', '25_10'):
        p = os.path.join(T.SOIL_DIR, n + '.png')
        if os.path.exists(p):
            olds.append(Image.open(p).convert('RGBA').resize((64, 64), Image.NEAREST))
    rows = [side([label(zoom(dry, 3), 'NEW dry tilled soil (3x)'), label(zoom(wet, 3), 'NEW watered (3x)')])]
    if olds:
        rows.append(side([label(zoom(o, 3), f'TODAY {"watered" if k == 0 else "dry"} (3x)') for k, o in enumerate(olds)]))
    stack(rows).save(os.path.join(out, 'C0_soil.png'))


def tree_sheet(out):
    S, m = apple_tree(3)
    im = S.image()
    ti, ax, ay = T.spr('apple_tree')
    pl = Image.open(os.path.join(w0.STYLE2, 'm_tee_swept_idle_S.png')).convert('RGBA')
    pt = Image.open(os.path.join(w0.REPO2D, 'spr', 'lpc', 'farmer.png')).convert('RGBA').crop((0, 640, 48, 704)).resize((96, 128), Image.NEAREST)
    def plate(tree, ax_, ay_, player):
        c = Image.new('RGBA', (320, 300), (70, 88, 46, 255))
        c.alpha_composite(tree, (int(150 - ax_), int(270 - ay_)))
        c.alpha_composite(player, (230, 270 - 120))
        return c
    a = plate(ti, ax, ay, pt)
    b = plate(im, m[2], m[3], pl)
    bn = Image.fromarray((np.clip(night_grade(np.asarray(b.convert('RGB')).astype(np.float32) / 255, (278, 270)), 0, 1) * 255).astype(np.uint8))
    side([label(a, 'TODAY apple_tree (1x doubled)'), label(b, 'NEW apple tree, 2x'), label(bn, 'NEW at night, by the lantern')]).save(os.path.join(out, 'C0_apple_tree.png'))


def checks(out, res, new_icons, packets):
    lines = []
    ok = lambda c: 'PASS' if c else 'FAIL'
    CHt = 88
    # scale against the player: the ripe heights
    want = {'turnip': (.3, .72), 'pumpkin': (.25, .6), 'cabbage': (.25, .6), 'corn': (1.05, 1.4), 'grapes': (.95, 1.3)}
    for kd, (lo, hi) in want.items():
        S = plant(kd, 3, 11)
        ys_ = np.nonzero(S.alpha().any(1))[0]
        h_ = AY + 1 - ys_.min()
        lines.append(f'{ok(lo <= h_ / CHt <= hi)} {kd}: ripe stands {h_} px, {h_ / CHt:.2f} of the player (want {lo}-{hi})')
    # each stage taller or wider than the one before
    for kd in KINDS:
        sizes = []
        for st in range(4):
            A = plant(kd, st, 11).alpha()
            sizes.append((int(A.sum()), int(AY + 1 - np.nonzero(A.any(1))[0].min())))
        lines.append(f'{ok(all(b > a or hb > ha for (a, ha), (b, hb) in zip(sizes, sizes[1:])))} {kd}: every stage bigger or taller than the one before ({", ".join(f"{a} px, {h_} tall" for a, h_ in sizes)})')
    # a full value range on every ripe crop (lights near 210 lum, the crop lessons)
    for kd in KINDS:
        im = np.asarray(plant(kd, 3, 11).image()).astype(np.float32)
        a_ = im[..., 3] > 0
        L = (.299 * im[..., 0] + .587 * im[..., 1] + .114 * im[..., 2])[a_]
        lines.append(f'{ok(L.max() >= 170 and L.min() <= 45)} {kd}: full value range on the ripe crop (lum {L.min():.0f}-{L.max():.0f}, want <=45 and >=170)')
    # nothing stamped: no two plants of a kind and stage in the field alike
    groups = {}
    for (kind, stage, i, j, S) in res['plants']:
        groups.setdefault((kind, str(stage)), []).append(np.asarray(S.image()).astype(np.float32))
    worst = (1e9, None)
    for key, ims in groups.items():
        for a in range(len(ims)):
            for b in range(a + 1, len(ims)):
                A_, B_ = ims[a], ims[b]
                m = (A_[..., 3] > 0) | (B_[..., 3] > 0)
                d = np.abs(A_[..., :3] * (A_[..., 3:] > 0) - B_[..., :3] * (B_[..., 3:] > 0))[m].mean()
                if d < worst[0]:
                    worst = (d, key)
    lines.append(f'{ok(worst[0] >= 6)} no two plants of a kind and stage alike in the field (the closest pair, {worst[1][0]} {worst[1][1]}, differs by {worst[0]:.1f} on average over its pixels; at least 6)')
    # the variation shows in the OUTLINE: the silhouettes of any two ripe plants of a kind overlap 85% at most
    def iou(A_, B_):
        return (A_ & B_).sum() / max(1, (A_ | B_).sum())
    for kd in KINDS:
        sil = [S.alpha() for (kind, stage, i, j, S) in res['plants'] if kind == kd and stage == 3]
        sil += [plant(kd, 3, sd).alpha() for sd in (12, 13)]
        worst = max(iou(sil[a], sil[b]) for a in range(len(sil)) for b in range(a + 1, len(sil)))
        lines.append(f'{ok(worst <= .85)} {kd}: ripe silhouettes differ ({len(sil)} plants, the most alike pair overlaps {worst * 100:.0f}%; at most 85%)')
    # the blight: generated per square from the plant that grew there; no two alike
    bl = [(i, j, S) for (kind, stage, i, j, S) in res['blight_plants'] if kind == 'corn']
    hl = {(i, j): S for (kind, stage, i, j, S) in res['plants'] if kind == 'corn'}
    worst = max(iou(bl[a][2].alpha(), bl[b][2].alpha()) for a in range(len(bl)) for b in range(a + 1, len(bl)))
    lines.append(f'{ok(worst <= .8)} the blight is not stamped: {len(bl)} blighted plants, the most alike pair overlaps {worst * 100:.0f}% (at most 80%)')
    dh = []
    for (i, j, S) in bl:
        hb = AY + 1 - np.nonzero(S.alpha().any(1))[0].min()
        hh = AY + 1 - np.nonzero(hl[(i, j)].alpha().any(1))[0].min()
        dh.append(abs(hb - hh))
    lines.append(f'{ok(max(dh) <= 6)} each blighted plant is built from its own square\'s corn (its height within {max(dh)} px of the healthy plant there; at most 6)')
    # ripe corn is a reward: its ears are big, and it is plainly not stage 2
    S3, S2 = plant('corn', 3, 11), plant('corn', 2, 11)
    earpx = int(sum(((S3.mat == S3.mid(m_)) if m_ in S3.mats else 0).sum() for m_ in ('kernel', 'husk')))
    lines.append(f'{ok(earpx >= 300 and iou(S3.alpha(), S2.alpha()) <= .75)} ripe corn reads as ripe: {earpx} px of ear and tassel (300+), {iou(S3.alpha(), S2.alpha()) * 100:.0f}% like stage 2 (at most 75%)')
    # the apple crown under the moon: its lit step darker than the moonlit grass blades around it (measured on the night
    # field: the crown's brightest 1% against the grass's brightest 1% in a ring round the tree)
    St, mt_ = apple_tree(3)
    At = St.alpha()
    x0t, y0t = TREE[0] - mt_[2], TREE[1] - mt_[3]
    crown = np.zeros((FH, FW), bool)
    crown[y0t:y0t + At.shape[0], x0t:x0t + At.shape[1]] = At & (np.arange(At.shape[0])[:, None] < 150)
    Ln = np.asarray(res['night_img']).astype(np.float32) @ [.299, .587, .114]
    yy_, xx_ = np.mgrid[0:FH, 0:FW]
    ring = (np.hypot(xx_ - TREE[0], yy_ - (TREE[1] - 60)) < 220) & ~crown & (res['ground_L'] == 0)
    cl, gl = np.percentile(Ln[crown], 99), np.percentile(Ln[ring], 99)
    lines.append(f'{ok(cl < gl)} under the moon the apple crown\'s lit step sits below the moonlit grass blades round it (lum {cl:.1f} against {gl:.1f})')
    gi = np.asarray(new_icons['ghostcorn'].rgba()).astype(np.float32)
    ci = np.asarray(new_icons['corn'].rgba()).astype(np.float32)
    gk = gi[(gi[..., 3] > 0)][:, :3].mean(0)
    lines.append(f'{ok(gk[2] > gk[0])} ghost corn is cold blue-white, not corn yellow (its mean colour {tuple(int(v) for v in gk)})')
    # outlines and no dither, on every sprite drawn
    allspr = [(f'{k}_{s}', plant(k, s, 11)) for k in KINDS for s in ['seed', 0, 1, 2, 3]] + \
             [('withered_turnip', withered_turnip(5)), ('withered_pumpkin', withered_pumpkin(5)), ('blight_corn', blight_corn(9))]
    worst_o, worst_d = (1.01, ''), (0, '')
    for n, S in allspr:
        im = np.asarray(S.rgba()).astype(np.float32)
        A = S.alpha()
        edge = A & ~nd.binary_erosion(A)
        L = (.299 * im[..., 0] + .587 * im[..., 1] + .114 * im[..., 2])[edge]
        frac = (L < 70).mean() if L.size else 1
        if frac < worst_o[0]:
            worst_o = (frac, n)
        st, mt = S.st.astype(int), S.mat.astype(int)
        same = (mt[:-1, :-1] == mt[:-1, 1:]) & (mt[:-1, :-1] == mt[1:, :-1]) & (mt[:-1, :-1] == mt[1:, 1:]) & (mt[:-1, :-1] >= 0)
        chk = same & (st[:-1, :-1] == st[1:, 1:]) & (st[:-1, 1:] == st[1:, :-1]) & (st[:-1, :-1] != st[:-1, 1:])
        f3 = int((chk[:-1, :-1] & chk[:-1, 1:] & chk[1:, :-1] & chk[1:, 1:]).sum())
        if f3 > worst_d[0]:
            worst_d = (f3, n)
    lines.append(f'{ok(worst_o[0] >= .9)} every crop outlined in a dark step (the least: {worst_o[1]}, {worst_o[0] * 100:.0f}% of its edge)')
    lines.append(f'{ok(worst_d[0] <= 4)} no dithered fields in any crop (the most 3x3 checkerboards: {worst_d[0]}{" in " + worst_d[1] if worst_d[1] else ""})')
    # the icons and packets: P1e's rules
    for n, S in list(new_icons.items()) + [(f'seed_{k}', v) for k, v in packets.items()]:
        A = S.alpha()
        ys_, xs_ = np.nonzero(A)
        long_ = max(xs_.max() - xs_.min() + 1, ys_.max() - ys_.min() + 1)
        margin = min(xs_.min(), ys_.min(), 63 - xs_.max(), 63 - ys_.max())
        im = np.asarray(S.rgba())
        edge = A & ~nd.binary_erosion(A)
        dark = (S.st[edge] == 0).mean()
        ncol = len({tuple(c) for c in im[A][:, :3].tolist()})
        lines.append(f'{ok(long_ >= 48 and margin >= 1 and dark >= .9 and ncol <= 16)} icon {n}: {long_} px on its long side (48+), margin {margin} (1+), outline {dark * 100:.0f}% dark (90%+), {ncol} colours (16 or fewer)')
    # watered soil a value step darker than dry
    d_, w_ = np.asarray(soil_strip(3).convert('RGB')).astype(np.float32), np.asarray(soil_strip(3, True).convert('RGB')).astype(np.float32)
    ld, lw = (d_ @ [.299, .587, .114]).mean(), (w_ @ [.299, .587, .114]).mean()
    lines.append(f'{ok(ld - lw >= 10)} watered soil reads darker than dry (lum {lw:.0f} against {ld:.0f}; at least 10 apart)')
    # at night the crops by the lantern still read (the W0 lesson: keep the leaves' light steps high)
    nimg = np.asarray(res['night_img']).astype(np.float32)
    pp = res['night_player']
    near = []
    for (kind, stage, i, j, S) in res['plants']:
        if math.hypot(i * TILE + 32 - pp[0], j * TILE + 46 - pp[1]) < 2 * TILE and stage == 3:
            x0, y0 = i * TILE + 32 - AX, j * TILE + 46 - AY
            A = S.alpha()
            sub = nimg[y0:y0 + H, x0:x0 + W][A[:min(H, FH - y0), :min(W, FW - x0)]]
            near.append((sub @ [.299, .587, .114]).max())
    if near:
        lines.append(f'{ok(min(near) >= 100)} at night the ripe crops within two paces of the lantern still read (their brightest lum {min(near):.0f} at least, want 100+)')
    nf = sum(l.startswith('FAIL') for l in lines)
    lines.append(f'{nf} FAIL, {len(lines) - nf} PASS')
    open(os.path.join(out, 'check.txt'), 'w').write('\n'.join(lines) + '\n')
    print(lines[-1])
    return lines


def main(out):
    os.makedirs(out, exist_ok=True)
    day, rd = field(False)
    night, rn = field(True)
    day.save(os.path.join(out, 'C0_field_day.png'))
    night.save(os.path.join(out, 'C0_field_night.png'))
    a = np.asarray(night.convert('RGB')).astype(np.float32) / 255
    label(Image.fromarray((np.clip(a ** .45 * 1.1, 0, 1) * 255).astype(np.uint8)), 'NIGHT lifted (gamma .45) for inspection only').save(os.path.join(out, 'C0_field_night_lifted.png'))
    td, tn = today_field(False), today_field(True)
    stack([side([label(td, 'TODAY: the same plot in today\'s art (1x doubled), today\'s player'), label(day.copy(), 'NEW 2x, the style-2 player')]),
           side([label(tn, 'TODAY at night'), label(night.copy(), 'NEW at night (W0\'s moon and lantern)')])]).save(os.path.join(out, 'today_vs_new_field.png'))
    stages_sheet(out)
    today_vs_new_stages(out)
    new_icons = {k: icon(k) for k in ICONS}
    packets = {k: seed_packet(k) for k in KINDS}
    icons_sheet(out, {k: Image.fromarray(v.rgba(), 'RGBA') for k, v in new_icons.items()}, {k: Image.fromarray(v.rgba(), 'RGBA') for k, v in packets.items()})
    soil_sheet(out)
    tree_sheet(out)
    # the ch. 11 morning: the same plot, every corn plant blackened where it stood (each built from its own square's seed)
    bm, rb = field(False, blight=True)
    side([label(day.copy(), 'the evening before'), label(bm, 'the ch. 11 morning: the corn on the Acre black overnight')], gap=12).save(os.path.join(out, 'C0_blight_morning.png'))
    per = []
    for (kind, stage, i, j, S) in rd['plants']:
        if kind != 'corn':
            continue
        sd = int(hash2(i, j, 77) * 1e6)
        cell = Image.new('RGBA', (2 * (W + 6), H + 4), (84, 48, 32, 255))
        cell.alpha_composite(S.image(), (0, 2))
        cell.alpha_composite(blight_corn(sd, stage).image(), (W + 12, 2))
        per.append(cell)
    label(zoom(side(per, gap=14, bg=(40, 26, 20)), 2), 'each corn square, healthy and blighted (2x): the blight is built from the plant that grew there').save(os.path.join(out, 'C0_blight_per_square.png'))
    crops = [('the corn and the grapes at the back', (300, 70, 860, 330)), ('cabbages, pumpkins', (300, 280, 860, 470)),
             ('turnips, the withered and the seed holes', (300, 400, 860, 530))]
    stack([label(zoom(day.crop(b), 2), f'{n} (2x)') for n, b in crops]).save(os.path.join(out, 'details_2x.png'))
    res = dict(plants=rd['plants'], night_img=night, night_player=rn['player'], blight_plants=rb['plants'], ground_L=rn['ground'].L)
    checks(out, res, new_icons, packets)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'judge', 'crops_c0'))
