"""int2x: the interiors kit at the 2x standard (I0), in W0's approved style (STANDARD 12): code-drawn, lit from the top
left in six-step ramps, outlined in the darkest step, every piece composed from parts by its own seed.

A room is seen as the valley is: the back wall shows its face 2.5 tiles tall, the side and front walls show only as thick
dark bands, and the room floats in black (INTERIOR_STUDY.md). A tile is 64 art px; the style-2 player stands 88 px.

Furniture comes in its facings (S faces the camera, N faces away, E and W side on), each with its seat line for sitting:
the sitter's hips go on the seat. For N-facing seats the chair's back is a separate layer drawn over the sitter.
"""
import math
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from wk import Sprite, RAMPS, hx, poly, ellipse, soft_ellipse, hash2, shifted_ramp, vnoise
import house2x  # noqa: registers board, slate, trim, lit, paper
import pc2x     # noqa: registers cobble, brass-like ramps, canvas, feather

T = 64
for k, v in {
    'floor': ['#140c08', '#2c1c12', '#46301e', '#5e4228', '#765636', '#906c46'],
    'plush': ['#1c0a10', '#3c1820', '#5e2a2e', '#7e3e3a', '#9c5648', '#b87460'],       # faded rose velvet
    'plushg': ['#0e120a', '#1e2614', '#323e22', '#46562e', '#5e703c', '#7c8c52'],      # moss-green velvet
    'quilt': ['#18090a', '#3c1614', '#642820', '#883c2c', '#a65840', '#c27a58'],
    'quiltb': ['#0a0e16', '#16223a', '#263856', '#3a5070', '#54688a', '#7488a2'],
    'quiltc': ['#14120a', '#36301a', '#5a5026', '#7c6e34', '#9c8c48', '#b8aa68'],
    'linen': ['#18161a', '#3a3838', '#6a6660', '#928c80', '#b4ac9c', '#d4cab6'],
    'wallp': ['#161410', '#302c24', '#4c4636', '#665e46', '#7e7656', '#988e6c'],      # faded wallpaper
    'wainsc': ['#120c08', '#261a10', '#3c2a1a', '#523a24', '#684c30', '#806040'],
    'storewall': ['#0e120e', '#1e261c', '#30402c', '#42563a', '#566c4a', '#728a62'],
    'castiron': ['#08080a', '#141418', '#202026', '#2e2e36', '#42424c', '#5c5c66'],
    'brass': ['#281806', '#56380e', '#86601a', '#b0842a', '#d0a846', '#eacc78'],
    'enamel': ['#16181a', '#3a3e40', '#6a6e6c', '#94968e', '#b6b6aa', '#d6d4c6'],
    'cork': ['#1c1008', '#3e2814', '#644222', '#865c30', '#a47842', '#bc9458'],
    'jarg': ['#0a120e', '#16261e', '#244032', '#345a46', '#4c7a5e', '#78a68a'],
    'jara': ['#1e0e04', '#46200a', '#743a12', '#a05a1e', '#c47e32', '#e0a85a'],
    'jarr': ['#1a0608', '#3e1014', '#661c1c', '#8e2c26', '#b04434', '#cc6a50'],
    'can': ['#101216', '#262a32', '#40464e', '#5e646a', '#7e8486', '#a6aaa6'],
    'book1': ['#120808', '#2e1210', '#4c1e18', '#6a2c22', '#86402e', '#a05a40'],
    'book2': ['#080c12', '#121c2c', '#1e2e46', '#2c425e', '#3e5878', '#587494'],
    'book3': ['#0c1008', '#1a2412', '#2a381c', '#3c4e28', '#526636', '#6c804a'],
}.items():
    RAMPS[k] = [hx(c) for c in v]


def R_(x, y, x0, y0, x1, y1):
    return (x >= x0) & (x < x1) & (y >= y0) & (y < y1)


def box(S, x, y, x0, x1, ytop, yfront, ybot, mat, top=4, front=3):
    """a block seen from the front and above: its top plane (ytop..yfront), lit, highlight on its back and left edges; its
    front face (yfront..ybot), left edge lit, right edge and foot a step dark"""
    tp = R_(x, y, x0, ytop, x1, yfront)
    fr = R_(x, y, x0, yfront, x1, ybot)
    st = np.full(x.shape, top, np.int8)
    st[(y < ytop + 2) | (x < x0 + 2)] = min(5, top + 1)
    S.put(tp, mat, st)
    st = np.full(x.shape, front, np.int8)
    st[x < x0 + 2] = min(5, front + 1)
    st[x >= x1 - 3] = max(1, front - 1)
    st[y >= ybot - 2] = max(1, front - 1)
    st[(y >= yfront) & (y < yfront + 1)] = max(1, front - 1)
    S.put(fr, mat, st)
    return tp, fr


def dome(S, x, y, m, cx, cy, rx, ry, mat, base=0.0):
    """shade a mask as a soft dome lit from the top left (cushions, quilts, pillows)"""
    nx, ny = (x - cx) / max(rx, 1), (y - cy) / max(ry, 1)
    nz = np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1))
    b = -.45 * nx - .62 * ny + .64 * nz + base
    st = np.where(b > .82, 5, np.where(b > .5, 4, np.where(b > .12, 3, np.where(b > -.3, 2, 1))))
    S.put(m, mat, st)


def leg(S, x, y, x0, y0, y1, w, mat):
    m = R_(x, y, x0, y0, x0 + w, y1)
    S.put(m, mat, np.where(x < x0 + max(1, w // 3), 4, np.where(x >= x0 + w - 1, 2, 3)))
    return m


def finish(S, shadow=None):
    S.outline(lit_step=None)
    if shadow:
        cx, cy, rx, ry = shadow
        S.under.append((soft_ellipse(S.w, S.h, cx, cy, rx, ry, a=.42), 0, 0))
    return S


# ---------------------------------------------------------------- seats: a chair, an armchair, a sofa, a bench
def chair(seed=0, facing='S'):
    """a ladder-back wooden chair, its wood and wear its own. Seat 24 px off the floor (the player's hip), back to 60."""
    rng = np.random.RandomState(seed)
    mat = shifted_ramp('wood', seed, hue=5, val=.08)
    side = facing in ('E', 'W')
    W, H = (52, 84) if not side else (50, 84)
    S = Sprite(W, H)
    x, y = S.grid()
    if facing == 'W':
        x = W - x
    F = H - 4                     # the floor line
    over = Sprite(W, H)           # the back, drawn over a sitter facing away
    if not side:
        sy0, sy1 = F - 38, F - 24             # the seat's top plane, then its 4 px apron
        if facing == 'S':
            for px in (9, 39):                  # back posts behind the seat
                leg(S, x, y, px, 6, sy0 + 2, 5, mat)
            for k, sly in enumerate((12, 21, 30)):
                S.put(R_(x, y, 13, sly, 40, sly + 4), mat, np.where(y < sly + 1, 4, 3))
            S.put(R_(x, y, 9, 3, 15, 7) | R_(x, y, 38, 3, 44, 7), mat, 5)        # turned finials
            for px in (11, 37):
                leg(S, x, y, px, sy1, F - 6, 4, mat)                         # back legs, half hidden
            box(S, x, y, 6, 46, sy0, sy1, sy1 + 5, mat)
            for px in (7, 41):
                leg(S, x, y, px, sy1 + 5, F, 5, mat)
            S.put(R_(x, y, 9, F - 12, 44, F - 10), mat, 2)                    # a stretcher
            seat_y, hip_x = sy0 + 6, W // 2
        else:
            for px in (11, 37):
                leg(S, x, y, px, sy1, F - 6, 4, mat)
            box(S, x, y, 6, 46, sy0 - 4, sy1 - 4, sy1 + 1, mat)
            for px in (7, 41):
                leg(S, x, y, px, sy1 + 1, F, 5, mat)
            xo, yo = over.grid()
            for px in (8, 39):
                leg(over, xo, yo, px, sy0 - 32, sy1, 5, mat)
            for sly in (sy0 - 26, sy0 - 17, sy0 - 8):
                over.put(R_(xo, yo, 12, sly, 40, sly + 4), mat, np.where(yo < sly + 1, 4, 2))
            over.put(R_(xo, yo, 8, sy0 - 35, 14, sy0 - 31) | R_(xo, yo, 38, sy0 - 35, 44, sy0 - 31), mat, 5)
            seat_y, hip_x = sy0 + 2, W // 2
    else:
        sy0 = F - 28
        leg(S, x, y, 6, 4, F, 6, mat)                                         # the back post, to the floor
        for sly in (10, 19, 28):
            S.put(R_(x, y, 4, sly, 14, sly + 4), mat, 4)
        S.put(R_(x, y, 5, 1, 13, 5), mat, 5)
        box(S, x, y, 6, 42, sy0, sy0 + 5, sy0 + 10, mat)
        leg(S, x, y, 36, sy0 + 10, F, 5, mat)
        leg(S, x, y, 30, sy0 + 10, F - 2, 4, mat)                            # the far front leg
        S.put(R_(x, y, 8, F - 12, 38, F - 10), mat, 2)
        seat_y, hip_x = sy0 + 2, (24 if facing == 'E' else W - 24)
    # wear: a few scuffs on the seat's top, by the seed
    for k in range(2 + rng.randint(3)):
        xx, yy = int(10 + rng.rand() * (W - 20)), int(seat_y - 4 + rng.rand() * 6)
        if 0 <= yy < H and 0 <= xx < W and S.mat[yy, xx] >= 0:
            S.st[yy, xx] = max(1, S.st[yy, xx] - 1)
    finish(S, (W / 2 + 4, F, W * .42, 5))
    if over.alpha().any():
        over.outline(lit_step=None)
    return S, (W, H, W // 2, F), dict(seat_y=seat_y, hip_x=hip_x, over=over if over.alpha().any() else None, facing=facing)


def armchair(seed=0, facing='S', mat='plush', w=92):
    """a deep, soft armchair: a tall rounded back with buttoned tufts, rolled arms with scrolled fronts, a fat seat cushion
    with a piped front edge, a skirt and turned feet. Every soft part shaded as a dome, so it reads plush"""
    rng = np.random.RandomState(seed)
    mat = shifted_ramp(mat, seed, hue=5, val=.06)
    wood = shifted_ramp('wood', seed + 1)
    side = facing in ('E', 'W')
    W, H = (w, 100) if not side else (78, 100)
    S = Sprite(W, H)
    x, y = S.grid()
    if facing == 'W':
        x = W - x
    F = H - 4
    over = Sprite(W, H)
    xo, yo = over.grid()
    if facing == 'W':
        xo = W - xo
    if not side:
        aw = 20                                  # arm width
        if facing == 'S':
            back = ((x - W / 2) / (W / 2 - 8)) ** 2 + ((y - 30) / 26) ** 2 <= 1
            back &= y < 60
            back |= R_(x, y, 10, 30, W - 10, 60)
            dome(S, x, y, back, W / 2 - 6, 22, W / 2 - 8, 30, mat)
            if W > 140:                                         # a sofa: three back cushions, each its own dome
                cw_ = (W - 2 * aw) / 3
                for c in range(3):
                    cx0 = aw + c * cw_
                    cm = R_(x, y, cx0 + 2, 14, cx0 + cw_ - 2, 58) & back
                    dome(S, x, y, cm, cx0 + cw_ * .42, 26, cw_ * .55, 26, mat, base=.05)
                    S.put(R_(x, y, cx0 + cw_ - 2, 16, cx0 + cw_, 58) & back, mat, 1)
            for bx_ in np.linspace(24, W - 24, 3):                      # tufts
                for by_ in (22, 38):
                    S.put(ellipse(x, y, bx_, by_, 1.6, 1.4), mat, 1)
            for (ax0, sgn) in ((2, 1), (W - aw - 2, -1)):              # rolled arms
                arm = R_(x, y, ax0, 40, ax0 + aw, F - 16)
                dome(S, x, y, arm, ax0 + aw / 2 - 3, 46, aw / 2 + 2, 18, mat, base=-.05)
                scroll = ellipse(x, y, ax0 + aw / 2, 48, aw / 2, 7)
                dome(S, x, y, scroll, ax0 + aw / 2 - 2, 46, aw / 2, 7, mat, base=.15)
                S.put(ellipse(x, y, ax0 + aw / 2, 49, 3, 2.5), mat, 1)
            cush = R_(x, y, aw, 52, W - aw, 66)
            dome(S, x, y, cush, W / 2 - 8, 56, W / 2 - aw + 4, 16, mat, base=.15)
            front = R_(x, y, aw, 66, W - aw, 76)
            S.put(front, mat, np.where(y < 68, 4, np.where(x > W - aw - 6, 2, 3)))
            S.put(R_(x, y, aw, 66, W - aw, 67), mat, 5)                 # piping
            skirt = R_(x, y, 4, 76, W - 4, F - 6)
            S.put(skirt, mat, np.where(x < 10, 3, 2))
            S.put(skirt & ((x.astype(int) % 9) == 0), mat, 1)            # the skirt's pleats
            for fx in (8, W - 14):
                leg(S, x, y, fx, F - 6, F, 6, wood)
            seat_y, hip_x = 60, W // 2
        else:
            seatm = R_(x, y, aw, 34, W - aw, 50)
            dome(S, x, y, seatm, W / 2, 36, W / 2 - aw, 14, mat)
            for (ax0, sgn) in ((2, 1), (W - aw - 2, -1)):
                arm = R_(x, y, ax0, 30, ax0 + aw, 46)
                dome(S, x, y, arm, ax0 + aw / 2 - 3, 32, aw / 2 + 2, 12, mat)
            for fx in (8, W - 14):
                leg(S, x, y, fx, F - 6, F, 6, wood)
            back = ((xo - W / 2) / (W / 2 - 6)) ** 2 + ((yo - 50) / 26) ** 2 <= 1
            back |= R_(xo, yo, 6, 50, W - 6, F - 6)
            dome(over, xo, yo, back, W / 2 - 10, 44, W / 2 - 4, 40, mat, base=-.1)
            nseg = 3 if W > 140 else 2
            for c in range(1, nseg):                                              # seams down the back's panels
                sx_ = int(6 + c * (W - 12) / nseg)
                over.put(R_(xo, yo, sx_ - 1, 30, sx_ + 1, F - 8) & back, mat, 1)
            over.put(back & (np.abs(yo - (F - 20)) < 1.2), mat, 2)               # the welt above the skirt
            for bx_ in np.linspace(18, W - 18, 2 * nseg):
                over.put(ellipse(xo, yo, bx_, 44, 1.6, 1.4) & back, mat, 1)
            seat_y, hip_x = 44, W // 2
    else:
        backm = R_(x, y, 4, 10, 22, F - 8) | (((x - 13) / 10) ** 2 + ((y - 14) / 10) ** 2 <= 1)
        dome(S, x, y, backm, 10, 24, 12, 40, mat, base=-.05)
        cush = R_(x, y, 20, 52, W - 10, 64)
        dome(S, x, y, cush, 34, 54, 24, 10, mat, base=.15)
        armm = R_(xo, yo, 18, 42, W - 4, F - 10)
        dome(over, xo, yo, armm, 36, 46, 30, 18, mat)
        over.put(ellipse(xo, yo, W - 10, 52, 7, 10), mat, 4)
        over.put(ellipse(xo, yo, W - 10, 53, 2.5, 3.5), mat, 1)
        S.put(R_(x, y, 4, F - 10, W - 4, F - 6), mat, 2)
        for fx in (6, W - 12):
            leg(S, x, y, fx, F - 6, F, 6, wood)
        seat_y, hip_x = 58, (34 if facing == 'E' else W - 34)
    finish(S, (W / 2 + 4, F, W * .46, 6))
    if over.alpha().any():
        over.outline(lit_step=None)
    return S, (W, H, W // 2, F), dict(seat_y=seat_y, hip_x=hip_x, over=over if over.alpha().any() else None, facing=facing)


def sofa(seed=0, facing='S'):
    if facing in ('E', 'W'):
        return armchair(seed, facing, mat='plushg')
    return armchair(seed, facing, mat='plushg', w=186)


def bench(seed=0, facing='S', w=150):
    """a plain backless plank bench: a thick top worn pale where people sit, splayed legs with a through-stretcher"""
    mat = shifted_ramp('wood', seed, hue=5, val=.08)
    side = facing in ('E', 'W')
    W, H = (w, 46) if not side else (42, 46)
    S = Sprite(W, H)
    x, y = S.grid()
    F = H - 4
    if not side:
        box(S, x, y, 2, W - 2, F - 30, F - 22, F - 16, mat)
        S.put(R_(x, y, 20, F - 29, W - 20, F - 24) & ((x.astype(int) // 30) % 2 == 0), mat, 5)       # worn pale
        for fx in (10, W - 18):
            S.put(poly(x, y, [(fx, F - 16), (fx + 8, F - 16), (fx + 10 if fx > W / 2 else fx + 6, F), (fx - 2 if fx < W / 2 else fx + 2, F)]), mat, 3)
        S.put(R_(x, y, 14, F - 9, W - 14, F - 6), mat, 2)
        seat_y, hip_x = F - 26, W // 2
    else:
        box(S, x, y, 4, W - 4, F - 30, F - 22, F - 16, mat)
        for fx in (8, W - 14):
            leg(S, x, y, fx, F - 16, F, 6, mat)
        seat_y, hip_x = F - 26, W // 2
    finish(S, (W / 2 + 4, F, W * .46, 5))
    return S, (W, H, W // 2, F), dict(seat_y=seat_y, hip_x=hip_x, over=None, facing=facing)


# ---------------------------------------------------------------- the bed (head to the wall), and lying in it
def bed(seed=0, quilt='quiltv', W=112, L=170, made=True, lying=False):
    """a wooden bed seen from the foot: the headboard against the wall, two pillows, a patchwork quilt (every patch its own
    tone, stitched), turned down at the top, a folded blanket at the foot, the low footboard. Returns the bed, its meta, and
    a quilt-over layer (the quilt redrawn over a sleeper, with the body's shape under it)"""
    rng = np.random.RandomState(seed)
    wood = shifted_ramp('wood', seed, hue=5, val=.08)
    H = L + 40
    S = Sprite(W, H)
    x, y = S.grid()
    F = H - 4
    # headboard with posts
    S.put(R_(x, y, 4, 6, W - 4, 44), wood, np.where(y < 10, 4, 3))
    S.put(R_(x, y, 10, 14, W - 10, 40) & ((x.astype(int) % 12) < 2), wood, 2)
    for px in (2, W - 10):
        leg(S, x, y, px, 0, 52, 8, wood)
        S.put(R_(x, y, px - 1, 0, px + 9, 4), wood, 5)
    # mattress edge and quilt
    q0, q1 = 40, F - 22
    S.put(R_(x, y, 6, q0, W - 6, q1), 'linen', 4)
    S.put(R_(x, y, 6, q1, W - 6, q1 + 8), 'linen', 2)
    for (cx, c) in ((W * .3, 0), (W * .7, 1)):                     # pillows
        pm = ellipse(x, y, cx, 52, W * .2, 9)
        dome(S, x, y, pm, cx - 4, 48, W * .2, 10, 'linen', base=.3)
    quilt_rows = (60, q1 - 26)

    def quilt_on(SS, xx, yy, ytop, body=False):
        qm = R_(xx, yy, 4, ytop, W - 4, q1 + 2)
        px = ((xx - 4) // 12).astype(int)
        py = ((yy - ytop) // 12).astype(int)
        mats = [quilt, 'quiltm', quilt, 'quiltv', 'quiltc']
        pick = (hash2(px, py, seed) * len(mats)).astype(int)
        base = np.where(((xx - 4) // 12 + (yy - ytop) // 12) % 2 == 0, 3, 2) + np.where(xx < W * .3, 1, 0)
        if body:          # the sleeper's shape under it: a long dome down the middle
            bm = ((xx - W / 2) / (W * .26)) ** 2 + ((yy - (ytop + (q1 - ytop) * .45)) / ((q1 - ytop) * .55)) ** 2 <= 1
            nx = (xx - W / 2) / (W * .26)
            base = np.where(bm, np.where(nx < -.3, 5, np.where(nx < .25, 4, 2)), np.where(xx < W / 2, 3, 2))
        for i, m in enumerate(mats):
            SS.put(qm & (pick == i), m, base)
        seam = qm & ((((xx - 4) % 12) < 1) | (((yy - ytop) % 12) < 1))
        SS.put(seam, quilt, 1)
        SS.put(R_(xx, yy, 4, ytop, W - 4, ytop + 5), 'linen', 5)          # the sheet turned down
        SS.put(R_(xx, yy, 4, q1 - 22, W - 4, q1 - 6), 'quiltc', np.where(yy < q1 - 19, 4, 2))   # the folded blanket at the foot
        SS.put(R_(xx, yy, 4, q1 - 10, W - 4, q1 - 9), 'quiltc', 1)
    quilt_on(S, x, y, quilt_rows[0])
    for (x0_, x1_) in ((0, 7), (W - 7, W)):                      # the quilt hanging over both sides, its hem uneven
        hang = R_(x, y, x0_, quilt_rows[0] + 6, x1_, q1 + 10 + 3 * np.sin(y * .3))
        S.put(hang, quilt, np.where(x < W / 2, 3, 1))
        S.put(hang & (((y.astype(int) - quilt_rows[0]) % 12) < 1), quilt, 1)
    # footboard
    box(S, x, y, 2, W - 2, q1 + 4, q1 + 10, F, wood)
    for px in (2, W - 10):
        leg(S, x, y, px, q1 + 2, F, 8, wood)
    finish(S, (W / 2 + 6, F, W * .5, 6))
    over = Sprite(W, H)
    xo, yo = over.grid()
    quilt_on(over, xo, yo, 66, body=True)
    over.put(R_(xo, yo, 4, 62, W - 4, 72), 'linen', np.where(yo < 65, 5, 3))           # the sheet turned over at the shoulders
    over.put(R_(xo, yo, 4, 71, W - 4, 73), 'linen', 1)
    over.outline(lit_step=None)
    return S, (W, H, W // 2, F), dict(over=over, pillow=(W // 2, 50))


# ---------------------------------------------------------------- tables
def table(seed=0, w=150, d=60, round_=False):
    """a kitchen table: a scrubbed top lit along its back edge, end grain and a knot or two, an apron, turned legs"""
    rng = np.random.RandomState(seed)
    mat = shifted_ramp('wood', seed, hue=6, val=.08)
    H = d + 46
    S = Sprite(w, H)
    x, y = S.grid()
    F = H - 4
    if round_:
        top = ellipse(x, y, w / 2, d / 2 + 2, w / 2 - 2, d / 2)
        S.put(top, mat, np.where((x - w / 2) * .45 + (y - d / 2) * .62 < -8, 5, 4))
        rim = ellipse(x, y, w / 2, d / 2 + 6, w / 2 - 2, d / 2) & ~top & (y > d / 2)
        S.put(rim, mat, 2)
        leg(S, x, y, w // 2 - 5, d + 4, F - 4, 10, mat)
        S.put(R_(x, y, w // 2 - 22, F - 5, w // 2 + 22, F), mat, 3)
    else:
        box(S, x, y, 2, w - 2, 2, d, d + 8, mat)
        S.put(R_(x, y, 6, 6, w - 6, d - 2) & (((y.astype(int) - 2) % 14) == 0), mat, 3)      # the boards' joints
        for k in range(2):
            kx, ky = 20 + rng.rand() * (w - 40), 10 + rng.rand() * (d - 20)
            S.put(ellipse(x, y, kx, ky, 3, 1.6), mat, 2)
        for fx in (6, w - 14):
            leg(S, x, y, fx, d + 8, F, 8, mat)
            S.put(R_(x, y, fx - 1, d + 18, fx + 9, d + 21), mat, 4)
    finish(S, (w / 2 + 6, F, w * .48, 6))
    return S, (w, H, w // 2, F), dict(top_y=(2, d))


# ---------------------------------------------------------------- the stove, the lamp, shelves, a rug, crates
def stove(seed=0, night=False):
    """a cast-iron cookstove: a black top with two lids and a kettle, a warming shelf at the back, the oven door with a brass
    handle and dial, the firebox door with its grate (glowing at night), nickel trim, short legs; the flue pipe up the wall"""
    W, H = 136, 210
    S = Sprite(W, H)
    x, y = S.grid()
    F = H - 4
    S.put(R_(x, y, 92, 0, 108, 78), 'castiron', np.where(x < 96, 4, 2))         # the flue pipe up the wall
    S.put(R_(x, y, 90, 30, 110, 34) | R_(x, y, 90, 60, 110, 64), 'castiron', 5)  # its collars
    box(S, x, y, 8, W - 8, 70, 82, 90, 'castiron', top=3, front=2)               # the warming shelf
    S.put(R_(x, y, 8, 70, W - 8, 72), 'enamel', 5)
    box(S, x, y, 4, W - 4, 90, 128, F - 10, 'castiron', top=3, front=2)          # the body
    for (lx, ly) in ((36, 106), (78, 108)):
        S.put(ellipse(x, y, lx, ly, 16, 8), 'castiron', 2)
        S.put(ellipse(x, y, lx, ly, 13, 6), 'castiron', 4)
        S.put(ellipse(x, y, lx, ly, 3, 1.5), 'castiron', 1)
    S.put(R_(x, y, 4, 126, W - 4, 130), 'enamel', 4)                             # nickel trim
    # the kettle on the back lid
    S.put(ellipse(x, y, 80, 98, 14, 10), 'enamel', np.where(x < 76, 5, np.where(x > 88, 2, 3)))
    S.put(R_(x, y, 72, 86, 88, 90), 'castiron', 3)
    S.put(poly(x, y, [(92, 98), (104, 88), (106, 90), (94, 102)]), 'enamel', 3)
    # oven door (right), firebox door (left) with a grate
    S.put(R_(x, y, 62, 136, W - 12, F - 18), 'castiron', np.where(x < 66, 4, 3))
    S.put(R_(x, y, 66, 140, W - 16, F - 22), 'castiron', 2)
    S.put(R_(x, y, 80, 150, 104, 154), 'brass', 4)
    S.put(ellipse(x, y, 92, 166, 5, 5), 'enamel', 4)
    S.put(R_(x, y, 14, 136, 54, F - 18), 'castiron', np.where(x < 18, 4, 3))
    gr = R_(x, y, 20, 146, 48, 168)
    if night:
        S.put(gr, 'ember', 1)
        S.put(gr & (y > 160), 'ember', 3)                                                   # coals
        for k, fx in enumerate((25, 31, 37, 43)):                                           # flame tongues
            S.put(poly(x, y, [(fx - 3, 162), (fx, 148 + (k % 2) * 5), (fx + 3, 162)]), 'ember', 5 if k in (1, 2) else 4)
        S.put(gr & ((x.astype(int) % 7) == 0), 'castiron', 1)                               # the grate's bars, thin
    else:
        S.put(gr, 'castiron', 1)
        S.put(gr & ((x.astype(int) % 7) == 0), 'castiron', 3)
    S.put(R_(x, y, 22, 174, 46, 178), 'brass', 4)
    for fx in (8, W - 16):
        leg(S, x, y, fx, F - 10, F, 8, 'castiron')
    finish(S, (W / 2 + 6, F, W * .5, 6))
    return S, (W, H, W // 2, F), dict(fire=(34, 158))


def oil_lamp(seed=0, lit=False, scale=1.0, font_mat='glass', shade=None, tall=0):
    """a glass oil lamp: a brass foot, a glass font with the oil in it, the wick's collar and a tall chimney; its own
    font glass (clear, green, amber), and a shade on some"""
    W, H = 34, 64 + tall
    S = Sprite(W, H)
    x, y = S.grid()
    t = tall
    S.put(ellipse(x, y, 17, 58 + t, 13, 4), 'brass', 3)
    S.put(R_(x, y, 13, 46, 21, 56 + t), 'brass', np.where(x < 16, 5, 3))
    font = ellipse(x, y, 17, 40, 11, 8)
    S.put(font, font_mat, np.where(x < 13, 5, 3))
    S.put(font & (y > 41), 'jara', 3)
    S.put(R_(x, y, 13, 29, 21, 33), 'brass', 4)
    chim = ellipse(x, y, 17, 18, 7, 11) & (y < 30)
    S.put(chim, 'glass', np.where(x < 15, 5, 4))
    if lit:
        S.put(ellipse(x, y, 17, 20, 2.5, 5), 'lit', 5)
    if shade:
        S.put(poly(x, y, [(2, 14), (10, 2), (24, 2), (32, 14)]), shade, np.where(x < 14, 5, 3))
    S.outline(lit_step=None)
    return S, (W, H, 17, 61 + t), dict(light=(17, 20))


def candlestick(seed=0, lit=False):
    W, H = 22, 40
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(ellipse(x, y, 11, 36, 9, 3), 'brass', 4)
    S.put(R_(x, y, 9, 22, 13, 36), 'brass', np.where(x < 11, 5, 3))
    S.put(R_(x, y, 8, 8, 14, 22), 'enamel', np.where(x < 10, 5, 4))
    S.put(R_(x, y, 8, 20, 14, 23) & ((x.astype(int) % 3) == 0), 'enamel', 3)               # wax run down
    if lit:
        S.put(ellipse(x, y, 11, 5, 2, 4), 'lit', 5)
    S.outline(lit_step=None)
    return S, (W, H, 11, 38), dict(light=(11, 5))


def shelves(seed=0, w=112, h=176, kind='pantry'):
    """open shelves against the wall: four boards, each carrying its own row of things (jars of preserves in three colours,
    tins, books lying and standing, a crock), a few gaps, the boards lit on their front edges"""
    rng = np.random.RandomState(seed)
    wood = shifted_ramp('wood', seed, hue=5, val=.06)
    S = Sprite(w, h)
    x, y = S.grid()
    F = h - 4
    S.put(R_(x, y, 4, 2, w - 4, F), wood, 1)                                    # the back, in shadow
    for px in (2, w - 9):
        leg(S, x, y, px, 0, F, 7, wood)
    levels = [F - 6 - k * (F - 10) / 4 for k in range(5)]
    for k, ly in enumerate(levels):
        ly = int(ly)
        S.put(R_(x, y, 4, ly - 4, w - 4, ly), wood, np.where(y < ly - 3, 5, 4))
        if k == 4:
            continue
        top = int(levels[k + 1]) if k + 1 < len(levels) else 4
        xx = 9
        while xx < w - 16:
            what = rng.rand()
            if kind == 'store':
                what = .3 + .7 * what
            if what < .12:
                xx += 8 + int(rng.rand() * 10)                               # a gap
                continue
            if what < .55:                                                   # a jar
                jw, jh = 10 + rng.randint(4), 16 + rng.randint(6)
                jm = ['jarr', 'jara', 'jarg'][rng.randint(3)]
                m = R_(x, y, xx, ly - 4 - jh, xx + jw, ly - 4)
                S.put(m, jm, np.where(x < xx + 3, 5, np.where(x > xx + jw - 3, 2, 3)))
                S.put(R_(x, y, xx + 1, ly - 7 - jh, xx + jw - 1, ly - 3 - jh), 'brass' if rng.rand() < .5 else 'canvas', 4)
                xx += jw + 2
            elif what < .78:                                                 # a tin
                jw, jh = 11, 14
                m = R_(x, y, xx, ly - 4 - jh, xx + jw, ly - 4)
                S.put(m, 'can', np.where(x < xx + 3, 5, 3))
                S.put(R_(x, y, xx, ly - 12, xx + jw, ly - 8), ['jarr', 'book2', 'jarg'][rng.randint(3)], 4)
                xx += jw + 2
            elif kind == 'store':                                            # cartons and bottles
                if rng.rand() < .5:
                    bw, bh = 18 + rng.randint(8), 14 + rng.randint(8)
                    cm = ['jarr', 'book2', 'quiltc', 'jarg'][rng.randint(4)]
                    S.put(R_(x, y, xx, ly - 4 - bh, xx + bw, ly - 4), cm, np.where(x < xx + 3, 4, 3))
                    S.put(R_(x, y, xx + 3, ly - 4 - bh + 4, xx + bw - 3, ly - 4 - bh + 8), 'paper', 4)
                    xx += bw + 2
                else:
                    for b in range(3):
                        S.put(R_(x, y, xx, ly - 22, xx + 6, ly - 4) | R_(x, y, xx + 2, ly - 28, xx + 4, ly - 22), 'jarg' if b % 2 else 'glass', np.where(x < xx + 2, 5, 3))
                        xx += 8
                    xx += 2
            else:                                                            # books
                n = 2 + rng.randint(4)
                for b in range(n):
                    bw, bh = 4 + rng.randint(3), 16 + rng.randint(8)
                    if bh > ly - 6 - top:
                        bh = ly - 6 - top
                    S.put(R_(x, y, xx, ly - 4 - bh, xx + bw, ly - 4), ['book1', 'book2', 'book3'][rng.randint(3)], np.where(x < xx + 1, 5, 3))
                    xx += bw
                xx += 3
    finish(S, (w / 2 + 6, F, w * .5, 5))
    return S, (w, h, w // 2, F), {}


def braided_rug(seed=0, w=230, h=130, mats=('quiltv', 'quiltm', 'quiltc', 'quiltv', 'linen')):
    """a braided rug: ONE braid coiled in a spiral from the middle out, its rings of uneven width, its colour changing
    gradually along it (a few turns of one colour, then the next, mixed where they meet); each turn a rope of strands"""
    S = Sprite(w, h)
    x, y = S.grid()
    rng = np.random.RandomState(seed)
    nx, ny = (x - w / 2) / (w / 2 - 2), (y - h / 2) / (h / 2 - 2)
    th = np.arctan2(ny, nx)
    r = np.sqrt(nx * nx + ny * ny) * (1 + .03 * np.sin(th * 3 + seed))
    m = r <= 1
    turns = 9
    wob = 1 + .25 * np.sin(np.arange(40) * 1.7 + seed)                 # uneven ring widths
    cum = np.cumsum(wob) / np.sum(wob[:turns])
    s_ = r * turns + th / (2 * np.pi)                                  # the position along the spiral, in turns
    ring = np.floor(s_)
    frac = s_ - ring
    col_pos = s_ / 2.2                                                 # the colour changes every couple of turns
    ci = np.floor(col_pos).astype(int)
    mix = (col_pos - ci) > .82                                         # where two colours meet, a mixed turn
    strand = ((th / (2 * np.pi) * (30 + ring * 14) + frac * 2) % 1)
    for k in range(int(ci.max()) + 2):
        mk = m & (ci == k)
        mat = mats[k % len(mats)]
        S.put(mk, mat, np.where(strand < .22, 4, np.where(strand < .82, 3, 2)))      # mostly mid tone: a quiet rope
        mk2 = mk & mix & (strand < .5)
        S.put(mk2, mats[(k + 1) % len(mats)], 3)
    S.put(m & (frac < .08), mats[0], 1)
    S.outline(lit_step=None)
    return S, (w, h, w // 2, h // 2), {}


def crate(seed=0, apples=True):
    """a crate: its own size and slat count, a stencil on some; open with apples, potatoes or straw, or nailed shut"""
    rng = np.random.RandomState(seed)
    W, H = int(64 + rng.rand() * 26), int(56 + rng.rand() * 16)
    S = Sprite(W, H)
    x, y = S.grid()
    mat = shifted_ramp('wood', seed, hue=6, val=.12)
    lid_h = int(20 + rng.rand() * 8)
    box(S, x, y, 2, W - 2, 4, 4 + lid_h, H - 4, mat)
    open_ = apples and rng.rand() < .85
    if open_:
        S.put(R_(x, y, 7, 8, W - 7, 2 + lid_h), mat, 1)
        what = ['apple', 'turnip', 'straw', 'apple'][rng.randint(4)]
        for k in range(int(W / 5)):
            ax_, ay_ = 11 + rng.rand() * (W - 22), 10 + rng.rand() * (lid_h - 10)
            S.put(ellipse(x, y, ax_, ay_, 4.5, 4), what, np.where((x - ax_) + (y - ay_) < -1, 5, 3))
    else:
        S.put(R_(x, y, 2, 4, W - 2, 4 + lid_h) & ((x.astype(int) % 16) < 1), mat, 2)
    nsl = 2 + rng.randint(3)
    for k in range(nsl):
        yy = int(6 + lid_h + (k + 1) * (H - 10 - lid_h) / (nsl + 1))
        S.put(R_(x, y, 2, yy, W - 2, yy + 1), mat, 1)
    mark = rng.randint(4)
    if mark == 1:                                                    # a paper label
        S.put(R_(x, y, W // 2 - 12, lid_h + 12, W // 2 + 12, lid_h + 22), 'paper', 4)
    elif mark == 2:                                                  # a burnt brand: a ring
        S.put(ellipse(x, y, W // 2, lid_h + 17, 6, 5) & ~ellipse(x, y, W // 2, lid_h + 17, 4, 3), 'band', 2)
    finish(S, (W / 2 + 4, H - 4, W * .5, 5))
    return S, (W, H, W // 2, H - 4), {}


def barrel(seed=0, lid=True, contents=None):
    rng = np.random.RandomState(seed)
    W, H = 60, int(66 + rng.rand() * 18)
    S = Sprite(W, H)
    x, y = S.grid()
    mat = shifted_ramp('wood', seed, hue=5, val=.12)
    bw_ = 20 + rng.rand() * 5
    body = (np.abs(x - W / 2) <= bw_ - ((y - H * .58) / (H * .4)) ** 2 * 5) & (y >= 14) & (y <= H - 4)
    S.put(body, mat, np.where(x < 18, 4, np.where(x > 44, 2, 3)))
    S.put(body & ((x.astype(int) % 8) == 0), mat, 2)
    for hy in ((22, H - 22) if rng.rand() < .6 else (20, H * .55, H - 16)):
        S.put(body & (np.abs(y - hy) < 2), 'iron', np.where(x < 20, 4, 2))
    top = ellipse(x, y, W / 2, 14, 22, 9)
    if contents:
        S.put(top, mat, 1)
        rng = np.random.RandomState(seed)
        for k in range(9):
            ax_, ay_ = W / 2 + (rng.rand() - .5) * 30, 14 + (rng.rand() - .5) * 10
            S.put(ellipse(x, y, ax_, ay_, 5, 4) & top, contents, np.where((x - ax_) + (y - ay_) < -1, 5, 3))
    else:
        S.put(top, mat, np.where((x - W / 2) * .45 + (y - 14) * .62 < -3, 5, 4))
    finish(S, (W / 2 + 4, H - 4, 26, 5))
    return S, (W, H, W // 2, H - 4), {}


# ---------------------------------------------------------------- the small things that say who lives here
def wall_clock(seed=0):
    W, H = 44, 92
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(R_(x, y, 6, 4, 38, 88), 'wood', np.where(x < 10, 4, np.where(x > 33, 2, 3)))
    S.put(ellipse(x, y, 22, 24, 13, 13), 'enamel', np.where(x < 18, 5, 4))
    S.put(R_(x, y, 21, 14, 23, 25) | R_(x, y, 22, 23, 30, 25), 'iron', 1)       # stopped at two
    S.put(R_(x, y, 14, 44, 30, 80), 'glass', 1)
    S.put(R_(x, y, 21, 46, 23, 66), 'brass', 3)
    S.put(ellipse(x, y, 22, 68, 5, 5), 'brass', 4)
    S.put(poly(x, y, [(4, 6), (22, 0), (40, 6)]), 'wood', 4)
    S.outline(lit_step=None)
    return S, (W, H, W // 2, H - 2), {}


def coat_hooks(seed=0, coats=('cloth', None, 'canvas')):
    """a board of hooks: a coat on some, and one hook empty (his)"""
    W, H = 150, 110
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(R_(x, y, 4, 8, W - 4, 18), 'wood', np.where(y < 10, 5, 3))
    for i, c in enumerate(coats):
        hx_ = 24 + i * 50
        S.put(R_(x, y, hx_ - 2, 14, hx_ + 2, 24), 'brass', 4)
        if c:
            coat = poly(x, y, [(hx_ - 6, 20), (hx_ + 6, 20), (hx_ + 18, 40), (hx_ + 20, 100), (hx_ - 20, 100), (hx_ - 18, 40)])
            S.put(coat, c, np.where(x < hx_ - 8, 4, np.where(x > hx_ + 8, 2, 3)))
            S.put(coat & (np.abs(x - hx_) < 1.5) & (y > 30), c, 1)
            S.put(R_(x, y, hx_ - 18, 60, hx_ - 8, 70), c, 2)
    S.outline(lit_step=None)
    return S, (W, H, W // 2, H - 2), {}


def frame_pic(seed=0, w=40, h=50, kind='couple'):
    """a framed picture, its subject its own: 'couple' (a wedding portrait in an oval mat), 'dog' (a dog on a porch step),
    'house' (the farmhouse, years ago)"""
    S = Sprite(w, h)
    x, y = S.grid()
    S.put(R_(x, y, 0, 0, w, h), 'wood', np.where((x < 3) | (y < 3), 4, 2))
    S.put(R_(x, y, 4, 4, w - 4, h - 4), 'paper', 3)
    if kind == 'couple':
        S.put(R_(x, y, 4, 4, w - 4, h - 4) & ~ellipse(x, y, w / 2, h / 2, w / 2 - 7, h / 2 - 7), 'linen', 4)
        S.put(ellipse(x, y, w * .4, h * .38, 3.5, 4) | R_(x, y, w * .4 - 5, h * .48, w * .4 + 5, h - 9), 'paper', 1)
        S.put(ellipse(x, y, w * .62, h * .36, 3.5, 4) | poly(x, y, [(w * .62 - 6, h - 9), (w * .62, h * .46), (w * .62 + 6, h - 9)]), 'linen', 5)
    elif kind == 'dog':
        S.put(R_(x, y, 4, h * .62, w - 4, h - 4), 'paper', 2)
        S.put(ellipse(x, y, w * .5, h * .55, 8, 5) | ellipse(x, y, w * .36, h * .42, 4, 4), 'paper', 1)
        S.put(poly(x, y, [(w * .3, h * .34), (w * .34, h * .28), (w * .36, h * .36)]), 'paper', 1)
    else:
        S.put(poly(x, y, [(8, h * .5), (w / 2, h * .25), (w - 8, h * .5)]), 'paper', 1)
        S.put(R_(x, y, 10, h * .5, w - 10, h - 8), 'paper', 2)
        S.put(R_(x, y, w / 2 - 3, h * .62, w / 2 + 3, h - 8), 'paper', 1)
    S.outline(lit_step=None)
    return S, (w, h, w // 2, h - 1), {}


def calendar(seed=0):
    S = Sprite(34, 44)
    x, y = S.grid()
    S.put(R_(x, y, 0, 0, 34, 44), 'paper', 4)
    S.put(R_(x, y, 0, 0, 34, 10), 'jarr', 3)
    for r in range(5):
        for c in range(6):
            S.put(R_(x, y, 3 + c * 5, 13 + r * 6, 6 + c * 5, 16 + r * 6), 'paper', 2)
    S.put(R_(x, y, 13, 19, 19, 23), 'jarr', 2)          # a day circled
    S.outline(lit_step=None)
    return S, (34, 44, 17, 43), {}


def nightstand(seed=0):
    W, H = 56, 70
    S = Sprite(W, H)
    x, y = S.grid()
    mat = shifted_ramp('wood', seed)
    box(S, x, y, 2, W - 2, 8, 20, H - 10, mat)
    S.put(R_(x, y, 8, 26, W - 8, 40), mat, 2)
    S.put(R_(x, y, 24, 31, 32, 34), 'brass', 4)
    for fx in (4, W - 10):
        leg(S, x, y, fx, H - 10, H - 4, 6, mat)
    S.put(R_(x, y, 10, 4, 26, 14), 'book1', np.where(y < 6, 5, 3))           # a book left open
    S.put(R_(x, y, 17, 4, 19, 14), 'paper', 5)
    finish(S, (W / 2 + 4, H - 4, W * .45, 4))
    return S, (W, H, W // 2, H - 4), {}


def woodbox(seed=0):
    W, H = 70, 62
    S = Sprite(W, H)
    x, y = S.grid()
    rng = np.random.RandomState(seed)
    box(S, x, y, 2, W - 2, 18, 30, H - 4, 'wood')
    for k in range(6):
        lx, ly = 8 + k * 9 + rng.randint(3), 12 + (k % 2) * 6
        S.put(ellipse(x, y, lx, ly, 6, 5), 'bark', np.where((x - lx) + (y - ly) < -1, 4, 2))
        S.put(ellipse(x, y, lx, ly, 3, 2.5), 'wood', 5)
    finish(S, (W / 2 + 4, H - 4, W * .45, 4))
    return S, (W, H, W // 2, H - 4), {}


def dog_bed(seed=0):
    """a round wicker basket, its rim woven in a coil, a worn brown blanket inside with the dent where a dog lay, a chewed
    rope toy: empty (Tuck, if the owner says yes)"""
    W, H = 100, 64
    S = Sprite(W, H)
    x, y = S.grid()
    outer = ellipse(x, y, W / 2, 36, 46, 24)
    rim = outer & ~ellipse(x, y, W / 2, 33, 37, 16)
    weave = ((np.arctan2(y - 36, x - W / 2) * 14).astype(int) % 2 == 0)
    S.put(outer, 'straw', 2)
    S.put(rim, 'straw', np.where(weave, 4, 3))
    S.put(rim & (y > 44), 'straw', np.where(weave, 3, 2))
    inner = ellipse(x, y, W / 2, 33, 36, 15)
    S.put(inner, 'quiltm', np.where(x < W / 2 - 10, 4, 3))
    dent = ellipse(x, y, W / 2 + 4, 34, 18, 8)
    S.put(dent & inner, 'quiltm', 2)
    S.put(inner & (np.abs(y - 30 - (x - W / 2) * .25) < 1.1), 'quiltm', 1)                   # a fold
    S.put(R_(x, y, 66, 26, 80, 30), 'rope', 4)
    S.put(R_(x, y, 64, 25, 67, 31) | R_(x, y, 79, 25, 82, 31), 'rope', 2)
    S.outline(lit_step=None)
    return S, (W, H, W // 2, H - 4), {}


def boots(seed=0):
    S = Sprite(46, 36)
    x, y = S.grid()
    for (bx, by) in ((8, 6), (26, 8)):
        S.put(R_(x, y, bx, by, bx + 10, by + 20) | R_(x, y, bx, by + 14, bx + 16, by + 24), 'wood', np.where(x < bx + 3, 4, 2))
        S.put(R_(x, y, bx, by + 22, bx + 16, by + 24), 'band', 2)
    S.outline(lit_step=None)
    return S, (46, 36, 23, 33), {}


def order_book(seed=0):
    """the order book, open: two cream pages of lines, the last line written over and over"""
    S = Sprite(56, 30)
    x, y = S.grid()
    S.put(R_(x, y, 2, 4, 54, 28), 'book1', 2)
    S.put(R_(x, y, 4, 2, 27, 26) | R_(x, y, 29, 2, 52, 26), 'paper', 5)
    S.put(R_(x, y, 27, 2, 29, 26), 'paper', 2)
    for r in range(6):
        S.put(R_(x, y, 7, 6 + r * 3, 24, 7 + r * 3) & ((x.astype(int) % 5) != 0), 'paper', 1)
        if r < 3:
            S.put(R_(x, y, 32, 6 + r * 3, 49, 7 + r * 3) & ((x.astype(int) % 4) != 0), 'paper', 1)
    S.put(R_(x, y, 32, 18, 50, 23), 'paper', 0)            # the line struck out and written over
    S.outline(lit_step=None)
    return S, (56, 30, 28, 28), {}


def cup(seed=0):
    S = Sprite(18, 18)
    x, y = S.grid()
    S.put(R_(x, y, 3, 6, 13, 16), 'enamel', np.where(x < 6, 5, 3))
    S.put(ellipse(x, y, 8, 6, 5, 2), 'jara', 1)            # cold tea, a skin on it
    S.put(R_(x, y, 13, 8, 16, 13) & ~R_(x, y, 13, 9, 15, 12), 'enamel', 3)
    S.outline(lit_step=None)
    return S, (18, 18, 9, 16), {}


def jar_flowers(seed=0):
    S = Sprite(28, 40)
    x, y = S.grid()
    S.put(R_(x, y, 8, 22, 20, 38), 'glass', np.where(x < 11, 5, 3))
    for k, (fx, fy, c) in enumerate(((8, 8, 'jara'), (16, 4, 'straw'), (22, 10, 'jarr'), (12, 14, 'straw'))):
        S.put(R_(x, y, 13 + (k % 2), fy + 4, 15 + (k % 2), 24), 'leaf', 2)
        S.put(ellipse(x, y, fx, fy + 4 + k * 2, 4, 3), c, 2 if k % 2 else 3)       # heads drooping, going brown
    S.outline(lit_step=None)
    return S, (28, 40, 14, 38), {}


def card(seed=0):
    S = Sprite(22, 14)
    x, y = S.grid()
    S.put(R_(x, y, 1, 1, 21, 13), 'paper', 5)
    S.put(R_(x, y, 1, 1, 21, 3), 'band', 2)
    S.put(R_(x, y, 5, 6, 17, 7) | R_(x, y, 7, 9, 15, 10), 'paper', 2)
    S.outline(lit_step=None)
    return S, (22, 14, 11, 13), {}


# ---------------------------------------------------------------- the store's things
def counter(seed=0, w=300, d=56):
    """a shop counter: a worn top lit on its back edge, a panelled front facing the customer, goods on it"""
    mat = shifted_ramp('wood', seed, hue=5, val=.06)
    H = d + 60
    S = Sprite(w, H)
    x, y = S.grid()
    F = H - 4
    box(S, x, y, 2, w - 2, 2, d, F, mat)
    S.put(R_(x, y, 10, 6, w - 10, d - 4) & ((x.astype(int) // 40 + (y.astype(int) // 8)) % 7 == 0), mat, 5)   # worn bright patches
    for k in range(int((w - 20) // 56)):
        px0 = 12 + k * 56
        S.put(R_(x, y, px0, d + 8, px0 + 46, F - 8), mat, 2)
        S.put(R_(x, y, px0 + 2, d + 10, px0 + 44, F - 10), mat, 3)
        S.put(R_(x, y, px0, d + 8, px0 + 46, d + 9), mat, 1)
    finish(S, (w / 2 + 8, F, w * .5, 6))
    return S, (w, H, w // 2, F), {'top': (2, d)}


def till(seed=0):
    """a brass cash register: the keys in rows, the number flags, a cast crest, the drawer"""
    W, H = 70, 66
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(poly(x, y, [(6, 30), (64, 30), (68, 60), (2, 60)]), 'brass', np.where(x < 14, 5, np.where(x > 56, 2, 3)))
    for r in range(3):
        for c in range(6):
            S.put(ellipse(x, y, 13 + c * 9, 38 + r * 7, 2.6, 2.2), 'enamel', 4)
    S.put(R_(x, y, 14, 8, 56, 30), 'brass', np.where(x < 18, 5, 3))
    S.put(R_(x, y, 20, 12, 50, 24), 'enamel', 5)
    S.put(R_(x, y, 24, 15, 30, 21) | R_(x, y, 33, 15, 39, 21) | R_(x, y, 42, 15, 46, 21), 'band', 2)
    S.put(poly(x, y, [(20, 8), (35, 0), (50, 8)]), 'brass', 4)
    S.outline(lit_step=None)
    return S, (W, H, W // 2, H - 4), {}


def corkboard(seed=0):
    """a notice board on legs by the door: cork, pinned notes, and under them the MISSING posters, one for each year,
    each a plain sheet with a grey photo box and lines of type; none of them graphic"""
    rng = np.random.RandomState(seed)
    W, H = 150, 170
    S = Sprite(W, H)
    x, y = S.grid()
    for px in (12, W - 20):
        leg(S, x, y, px, 90, H - 4, 8, 'wood')
    S.put(R_(x, y, 2, 2, W - 2, 106), 'wood', np.where((x < 6) | (y < 6), 4, 2))
    S.put(R_(x, y, 8, 8, W - 8, 100), 'cork', np.where(((x * 7 + y * 13) % 11) < 3, 4, 3))
    for k in range(9):
        px0, py0 = 12 + (k % 4) * 32 + rng.randint(4), 12 + (k // 4) * 30 + rng.randint(4)
        if k in (1, 3, 5, 6):
            S.put(R_(x, y, px0, py0, px0 + 26, py0 + 34), 'paper', 5)
            S.put(R_(x, y, px0 + 2, py0 + 2, px0 + 24, py0 + 7), 'paper', 1)          # MISSING, as a dark heading
            S.put(R_(x, y, px0 + 7, py0 + 9, px0 + 19, py0 + 20), 'linen', 2)          # the photo box
            S.put(ellipse(x, y, px0 + 13, py0 + 13, 2.5, 2.5) | R_(x, y, px0 + 9, py0 + 16, px0 + 17, py0 + 20), 'linen', 3)
            for r in range(3):
                S.put(R_(x, y, px0 + 4, py0 + 23 + r * 3, px0 + 22 - r * 3, py0 + 24 + r * 3), 'paper', 2)
        else:
            S.put(R_(x, y, px0, py0, px0 + 24, py0 + 18), ['paper', 'linen', 'quiltc'][k % 3], 4)
            for r in range(3):
                S.put(R_(x, y, px0 + 3, py0 + 4 + r * 4, px0 + 20, py0 + 5 + r * 4), 'paper', 2)
        S.put(ellipse(x, y, px0 + 12, py0 + 2, 1.6, 1.6), 'jarr', 4)
    S.outline(lit_step=None)
    return S, (W, H, W // 2, H - 4), {}


def stairs(steps=7, w=96, rise=22, tread=26):
    """a straight stair against the right wall, climbing toward the back: each tread lit, each riser dark; on the open
    (room) side the stringer with every step's profile, and a banister on turned posts"""
    H = steps * rise + 70
    W = w + 30
    S = Sprite(W, H)
    x, y = S.grid()
    F = H - 4
    X0 = 22
    for k in range(steps):
        yb = F - k * rise
        S.put(R_(x, y, X0, yb - rise, W - 2, yb - rise + 9), 'wood', np.where(y < yb - rise + 2, 5, 4))      # the tread
        S.put(R_(x, y, X0, yb - rise + 9, W - 2, yb), 'band', np.where(x < X0 + 4, 3, 2))                   # the riser
    S.put(R_(x, y, W - 4, 0, W, F), 'wood', 2)
    side = np.zeros(x.shape, bool)                                   # the stringer, stepped
    for k in range(steps):
        yb = F - k * rise
        side |= R_(x, y, X0 - 10, yb - rise, X0, yb + 14)
    S.put(side, 'wood', np.where(((y.astype(int) - F) % rise) < 5, 4, 2))
    for k in range(0, steps, 2):                                     # posts
        yb = F - k * rise
        leg(S, x, y, X0 - 10, yb - rise - 40, yb - rise + 4, 5, 'wood')
        S.put(R_(x, y, X0 - 11, yb - rise - 42, X0 - 4, yb - rise - 38), 'wood', 5)
    S.put(poly(x, y, [(X0 - 13, F - 46), (X0 - 3, F - 46), (X0 - 3, F - steps * rise - 40), (X0 - 13, F - steps * rise - 40)]), 'wood', np.where(x < X0 - 9, 5, 3))   # the rail
    S.outline(lit_step=None)
    return S, (W, H, W // 2, F), {}


def hanging_lamp(seed=0, lit=False, chain=18):
    rng = np.random.RandomState(seed)
    chain = chain + rng.randint(10)
    sw = 12 + rng.randint(4)
    W, H = 40, chain + 44
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(R_(x, y, 19, 0, 21, chain), 'iron', 3)
    shade = ['enamel', 'door', 'jarg', 'enamel'][rng.randint(4)]
    S.put(poly(x, y, [(20 - sw, chain + 14), (20, chain), (20 + sw, chain + 14)]), shade, np.where(x < 20, 5, 3))
    if rng.rand() < .5:
        S.put(R_(x, y, 20 - sw, chain + 12, 20 + sw, chain + 15), 'brass', 4)
    S.put(ellipse(x, y, 20, chain + 24, 8, 10), 'lit' if lit else 'glass', 4 if lit else 3)
    S.put(R_(x, y, 14, chain + 34, 26, chain + 38), 'brass', 3)
    S.outline(lit_step=None)
    return S, (W, H, 20, H - 2), {'light': (20, chain + 24)}


def sacks(seed=0, n=3):
    """sacks of feed and flour: each its own height, girth, lean and burlap tone, one slumped, a stencil on some, never
    lined up in a row"""
    rng = np.random.RandomState(seed)
    W, H = 46 * n + 10, 96
    S = Sprite(W, H)
    x, y = S.grid()
    mats = ['canvas', 'straw', 'linen', 'canvas']
    spots = [(W * .5, H - 18), (W * .28, H - 6), (W * .7, H - 4)] if n >= 3 else [(W * .38, H - 12), (W * .66, H - 5)]
    for k in range(n):
        cx = spots[k % len(spots)][0] + rng.randint(-5, 6)
        base = spots[k % len(spots)][1] - rng.randint(4)
        rw, rh = 15 + rng.rand() * 8, 18 + rng.rand() * 10
        slump = rng.rand() < .35
        if slump:
            rh *= .7
            rw *= 1.2
        lean = (rng.rand() - .5) * 8
        m = ellipse(x, y, cx, base - rh, rw, rh) | poly(x, y, [(cx - 8 + lean, base - 2 * rh), (cx + 8 + lean, base - 2 * rh), (cx + 5 + lean, base - 2 * rh - 12), (cx - 5 + lean, base - 2 * rh - 12)])
        mat = mats[rng.randint(len(mats))]
        dome(S, x, y, m, cx - 4, base - rh - 6, rw + 2, rh + 4, mat)
        S.put(R_(x, y, cx - 7 + lean, base - 2 * rh - 3, cx + 7 + lean, base - 2 * rh), 'rope', 2)
        mark = rng.randint(4)
        if mark == 1:                                              # a ring stencil
            S.put(ellipse(x, y, cx, base - rh, 6, 6) & ~ellipse(x, y, cx, base - rh, 4, 4), 'band', 2)
        elif mark == 2:                                            # a painted band round it
            S.put(m & (np.abs(y - (base - rh - 4)) < 2), 'jarr', 2)
    finish(S, (W / 2 + 4, H - 4, W * .5, 5))
    return S, (W, H, W // 2, H - 4), {}


def display_table(seed=0, w=170, goods=('apple', 'pumpkin', 'turnip')):
    """a display table: a pile of each kind of produce, every pile a mound lit on its top and shaded underneath, the
    round shapes of the top layer on it, a price card stuck in it"""
    rng = np.random.RandomState(seed)
    S0, meta, info = table(seed, w=w, d=54)
    S = S0
    x, y = S.grid()
    n = max(2, int(w // 52))
    for k in range(n):
        cx = (k + .5) * w / n + (rng.rand() - .5) * 6
        g = goods[k % len(goods)]
        mound = ellipse(x, y, cx, 30, w / n * .42, 15)
        dome(S, x, y, mound, cx - 6, 24, w / n * .42, 15, g)
        S.put(mound & (y > 36), g, 1)
        for j in range(6):
            ax_, ay_ = cx + (rng.rand() - .5) * w / n * .6, 20 + rng.rand() * 12
            S.put(ellipse(x, y, ax_, ay_, 4.5, 4), g, np.where((x - ax_) + (y - ay_) < -1, 5, 3))
        S.put(R_(x, y, cx + 6, 8, cx + 16, 16), 'paper', 5)
    S.outline(lit_step=None)
    return S, meta, info


def stool(seed=0):
    S = Sprite(34, 44)
    x, y = S.grid()
    mat = shifted_ramp('wood', seed)
    S.put(ellipse(x, y, 17, 12, 15, 6), mat, 4)
    S.put(R_(x, y, 2, 12, 32, 16), mat, 3)
    for fx in (5, 25):
        leg(S, x, y, fx, 16, 40, 4, mat)
    finish(S, (19, 40, 14, 4))
    return S, (34, 44, 17, 40), {'seat_y': 12, 'hip_x': 17}


def candy_jars(seed=0):
    S = Sprite(70, 40)
    x, y = S.grid()
    for k, m in enumerate(('jarr', 'jarg', 'jara')):
        cx = 12 + k * 22
        S.put(R_(x, y, cx - 8, 12, cx + 8, 36), 'glass', np.where(x < cx - 5, 5, 3))
        S.put(R_(x, y, cx - 7, 20, cx + 7, 35) & (((x + y) % 4) < 2), m, 4)
        S.put(R_(x, y, cx - 6, 8, cx + 6, 12), 'brass', 4)
    S.outline(lit_step=None)
    return S, (70, 40, 35, 38), {}


def scales(seed=0):
    S = Sprite(54, 50)
    x, y = S.grid()
    S.put(R_(x, y, 10, 38, 44, 46), 'castiron', 3)
    S.put(R_(x, y, 25, 14, 29, 40), 'brass', 4)
    S.put(ellipse(x, y, 14, 14, 11, 4), 'brass', 5)
    S.put(ellipse(x, y, 40, 16, 11, 4), 'brass', 4)
    S.put(R_(x, y, 12, 10, 42, 12), 'brass', 3)
    S.outline(lit_step=None)
    return S, (54, 50, 27, 46), {}


def side_table(seed=0, lamp=True, lit=False):
    W, H = 50, 96
    S = Sprite(W, H)
    x, y = S.grid()
    mat = shifted_ramp('wood', seed)
    S.put(ellipse(x, y, 25, 50, 21, 8), mat, np.where(x < 20, 5, 4))
    S.put(R_(x, y, 4, 50, 46, 55), mat, 2)
    leg(S, x, y, 22, 55, H - 6, 6, mat)
    S.put(R_(x, y, 12, H - 7, 38, H - 3), mat, 3)
    S.put(R_(x, y, 30, 44, 40, 48), 'band', 3)                 # a pipe
    if lamp:
        S.put(R_(x, y, 12, 30, 24, 48), 'brass', np.where(x < 15, 5, 3))
        S.put(ellipse(x, y, 18, 22, 8, 9), 'glass', 4)
        if lit:
            S.put(ellipse(x, y, 18, 23, 2, 4), 'lit', 5)
    S.outline(lit_step=None)
    S.under.append((soft_ellipse(W, H, 28, H - 4, 18, 4, a=.4), 0, 0))
    return S, (W, H, 25, H - 4), {'light': (18, 22)}


def trunk_box(seed=0):
    W, H = 104, 62
    S = Sprite(W, H)
    x, y = S.grid()
    mat = shifted_ramp('wood', seed)
    box(S, x, y, 2, W - 2, 4, 22, H - 4, mat)
    S.put(R_(x, y, 2, 4, W - 2, 22) & ((x.astype(int) % 26) < 3), 'iron', 3)
    S.put(R_(x, y, 2, 22, W - 2, H - 4) & ((x.astype(int) % 26) < 3), 'iron', 2)
    S.put(R_(x, y, 46, 22, 58, 32), 'brass', 4)
    finish(S, (W / 2 + 4, H - 4, W * .5, 5))
    return S, (W, H, W // 2, H - 4), {}


def small_rug(seed=0, w=120, h=56, mat='quiltb'):
    S = Sprite(w, h)
    x, y = S.grid()
    m = R_(x, y, 2, 2, w - 2, h - 2)
    S.put(m, mat, np.where(((x // 4 + y // 4) % 2) == 0, 3, 2))
    S.put(m & ((x < 8) | (x >= w - 8) | (y < 6) | (y >= h - 6)), 'linen', 3)
    for k in range(0, w, 6):                                    # fringe
        S.put(R_(x, y, k, 0, k + 2, 2) | R_(x, y, k, h - 2, k + 2, h), 'linen', 4)
    S.outline(lit_step=None)
    return S, (w, h, w // 2, h // 2), {}


def broom_bucket(seed=0):
    W, H = 60, 130
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(poly(x, y, [(14, 4), (18, 4), (22, 96), (18, 96)]), 'wood', 3)
    S.put(poly(x, y, [(12, 92), (28, 92), (34, 124), (6, 124)]), 'straw', np.where(x < 14, 5, 3))
    S.put(R_(x, y, 8, 100, 32, 103), 'rope', 2)
    S.put(R_(x, y, 34, 96, 56, 124), 'iron', np.where(x < 38, 5, 3))
    S.put(ellipse(x, y, 45, 96, 11, 3), 'iron', 1)
    S.outline(lit_step=None)
    return S, (W, H, W // 2, H - 4), {}


def basket(seed=0, contents='turnip'):
    W, H = 56, 46
    S = Sprite(W, H)
    x, y = S.grid()
    rng = np.random.RandomState(seed)
    S.put(ellipse(x, y, 28, 30, 24, 13), 'straw', np.where(((x + y) % 5) < 2, 4, 3))
    for k in range(6):
        ax_, ay_ = 16 + rng.rand() * 24, 20 + rng.rand() * 8
        S.put(ellipse(x, y, ax_, ay_, 6, 5), contents, np.where((x - ax_) + (y - ay_) < -1, 5, 3))
    S.put(ellipse(x, y, 28, 14, 20, 4) & ~ellipse(x, y, 28, 14, 17, 2.5), 'straw', 4)
    S.outline(lit_step=None)
    return S, (W, H, W // 2, H - 4), {}


# ---------------------------------------------------------------- I0 r2: the store's own fixtures, each a different kind
RAMPS['quiltv'] = [hx(c) for c in ['#140a10', '#2e1622', '#4a2430', '#62343a', '#7a4a48', '#94665c']]     # violet-brown
RAMPS['quiltm'] = [hx(c) for c in ['#120c0c', '#2c1e1a', '#46302a', '#5e4436', '#765a46', '#90745a']]     # mulberry-brown
RAMPS['floorF'] = [hx(c) for c in ['#140c08', '#2a1a10', '#4e3622', '#563c26', '#5e432a', '#765836']]     # two close plank tones
RAMPS['floorS'] = [hx(c) for c in ['#121214', '#26262a', '#45423e', '#524e48', '#5c5850', '#78726a']]     # grey-painted boards, worn
RAMPS['floorW'] = [hx(c) for c in ['#141210', '#2c2822', '#5a5246', '#6a6254', '#756c5c', '#8e8470']]     # raw wood where the paint wore off: paler, warmer grey
RAMPS['flannel'] = [hx(c) for c in ['#140808', '#2e1212', '#4e1e1a', '#6e2e24', '#8a4232', '#a45e48']]


def can_shelf(seed=0, w=112, h=180):
    """a fixture of canned goods: tins in rows with paper labels in their own colours and small white price tags hanging
    from the shelf edges"""
    rng = np.random.RandomState(seed)
    wood = shifted_ramp('wood', seed)
    S = Sprite(w, h)
    x, y = S.grid()
    F = h - 4
    S.put(R_(x, y, 4, 2, w - 4, F), wood, 1)
    for px in (2, w - 9):
        leg(S, x, y, px, 0, F, 7, wood)
    levels = [int(F - 6 - k * (F - 10) / 4) for k in range(5)]
    labs = ['jarr', 'book2', 'jarg', 'quiltc', 'jara', 'quiltv']
    for k, ly in enumerate(levels):
        S.put(R_(x, y, 4, ly - 4, w - 4, ly), wood, np.where(y < ly - 3, 5, 4))
        if k == 4:
            continue
        xx = 9
        lab = labs[rng.randint(len(labs))]
        while xx < w - 18:
            cw_, ch_ = 10, 14 + (k % 2) * 4
            S.put(R_(x, y, xx, ly - 4 - ch_, xx + cw_, ly - 4), 'can', np.where(x < xx + 3, 5, 3))
            S.put(R_(x, y, xx, ly - 4 - ch_ + 4, xx + cw_, ly - 8), lab, np.where(x < xx + 3, 4, 3))
            if rng.rand() < .18:
                lab = labs[rng.randint(len(labs))]
            xx += cw_ + 1
        tx = 14 + rng.randint(w - 40)
        S.put(R_(x, y, tx, ly, tx + 9, ly + 6), 'paper', 5)                    # a price tag
        S.put(R_(x, y, tx + 2, ly + 2, tx + 7, ly + 3), 'paper', 2)
    finish(S, (w / 2 + 6, F, w * .5, 5))
    return S, (w, h, w // 2, F), {}


def bin_unit(seed=0, w=124, h=150):
    """open bins in tiers, tipped toward you: beans, oats, flour, nails, each with a scoop and a chalked price"""
    rng = np.random.RandomState(seed)
    wood = shifted_ramp('wood', seed)
    S = Sprite(w, h)
    x, y = S.grid()
    F = h - 4
    S.put(R_(x, y, 4, 4, w - 4, F), wood, 1)
    goods = [('turnip', 2), ('straw', 4), ('linen', 5), ('iron', 3), ('apple', 3), ('jara', 3)]
    rng.shuffle(goods)
    for row in range(3):
        y0 = 10 + row * 46
        for col in range(2):
            x0 = 8 + col * ((w - 16) // 2)
            bw = (w - 16) // 2 - 4
            box(S, x, y, x0, x0 + bw, y0, y0 + 18, y0 + 40, wood)
            g, st = goods[row * 2 + col]
            fill = R_(x, y, x0 + 3, y0 + 2, x0 + bw - 3, y0 + 16)
            S.put(fill & (hash2((x // 2).astype(int), (y // 2).astype(int), seed + row * 2 + col) > .3), g, st)
            S.put(fill & (hash2((x // 2).astype(int), (y // 2).astype(int), seed + row * 2 + col) <= .3), g, max(1, st - 1))
            S.put(R_(x, y, x0 + 6, y0 + 24, x0 + bw - 6, y0 + 32), 'slate', 1)        # a chalked price on a slate
            S.put(R_(x, y, x0 + 9, y0 + 27, x0 + bw - 12, y0 + 28), 'paper', 4)
    finish(S, (w / 2 + 6, F, w * .5, 5))
    return S, (w, h, w // 2, F), {}


def tool_rail(seed=0, w=130, h=170):
    """a rail of tools and boots: a board on the wall with pegs, a shovel, a rake, a saw, a coil of rope and a lantern
    hanging; a low shelf of boots under it"""
    S = Sprite(w, h)
    x, y = S.grid()
    F = h - 4
    S.put(R_(x, y, 4, 14, w - 4, 22), 'wood', np.where(y < 16, 5, 3))
    S.put(poly(x, y, [(14, 22), (18, 22), (20, 104), (16, 104)]), 'wood', 4)                     # the shovel
    S.put(poly(x, y, [(10, 102), (26, 102), (24, 122), (12, 122)]), 'iron', np.where(x < 15, 5, 3))
    S.put(poly(x, y, [(40, 22), (44, 22), (44, 112), (40, 112)]), 'wood', 4)                     # the rake
    S.put(R_(x, y, 30, 108, 56, 112), 'iron', 3)
    for k in range(7):
        S.put(R_(x, y, 31 + k * 4, 112, 33 + k * 4, 120), 'iron', 3)
    S.put(poly(x, y, [(64, 24), (92, 24), (94, 34), (66, 60)]), 'enamel', np.where(x < 70, 5, 3))    # the saw
    S.put(R_(x, y, 60, 22, 70, 36), 'wood', 3)
    S.put(ellipse(x, y, 106, 46, 13, 16) & ~ellipse(x, y, 106, 46, 7, 10), 'rope', np.where(x < 102, 4, 2))   # rope
    S.put(R_(x, y, 76, 66, 92, 92), 'castiron', 2)                                              # a lantern
    S.put(R_(x, y, 79, 70, 89, 88), 'glass', 4)
    S.put(R_(x, y, 80, 60, 88, 66), 'castiron', 3)
    box(S, x, y, 4, w - 4, F - 36, F - 28, F, 'wood')                                          # the boot shelf
    for k, bx in enumerate((10, 34, 58, 84, 106)):
        if k == 3:
            continue
        c = ['wood', 'band', 'wood', 'band', 'wood'][k]
        S.put(R_(x, y, bx, F - 62, bx + 12, F - 36) | R_(x, y, bx, F - 46, bx + 18, F - 36), c, np.where(x < bx + 3, 4, 2))
    finish(S, (w / 2 + 6, F, w * .5, 5))
    return S, (w, h, w // 2, F), {}


def cloth_shelf(seed=0, w=112, h=176):
    """bolts of cloth lying on deep shelves: rolled ends showing their spiral, each bolt its own colour; a measuring
    stick and shears on the cutting board at the bottom"""
    rng = np.random.RandomState(seed)
    wood = shifted_ramp('wood', seed)
    S = Sprite(w, h)
    x, y = S.grid()
    F = h - 4
    S.put(R_(x, y, 4, 2, w - 4, F), wood, 1)
    for px in (2, w - 9):
        leg(S, x, y, px, 0, F, 7, wood)
    mats = ['quilt', 'quiltb', 'quiltc', 'flannel', 'linen', 'jarg', 'quiltv', 'plush']
    levels = [int(F - 40 - k * (F - 46) / 3) for k in range(4)]
    for k, ly in enumerate(levels):
        S.put(R_(x, y, 4, ly - 4, w - 4, ly), wood, np.where(y < ly - 3, 5, 4))
        if k == 3:
            continue
        xx = 9
        while xx < w - 26:
            m = mats[rng.randint(len(mats))]
            r = 9 + rng.randint(3)
            cy_ = ly - 4 - r
            S.put(ellipse(x, y, xx + r, cy_, r, r), m, np.where((x - xx - r) + (y - cy_) < -3, 5, 3))
            S.put(ellipse(x, y, xx + r, cy_, r * .55, r * .55) & ~ellipse(x, y, xx + r, cy_, r * .3, r * .3), m, 2)
            S.put(ellipse(x, y, xx + r, cy_, 2.5, 2.5), 'wood', 1)
            xx += 2 * r + 2
    S.put(R_(x, y, 6, F - 34, w - 6, F - 24), wood, 4)                                      # the cutting board
    S.put(R_(x, y, 12, F - 32, w - 30, F - 30), 'brass', 4)                                  # a measuring stick
    S.put(poly(x, y, [(w - 26, F - 34), (w - 12, F - 28), (w - 26, F - 26)]), 'iron', 4)      # shears
    finish(S, (w / 2 + 6, F, w * .5, 5))
    return S, (w, h, w // 2, F), {}


def pot_stove(seed=0, night=False):
    """a pot-bellied stove: a round iron belly on a squat base and three bowed legs, a door with a mica window that glows
    at night (coals and flame tongues behind it), a flat top with a coffee pot, the pipe going up"""
    W, H = 96, 200
    S = Sprite(W, H)
    x, y = S.grid()
    F = H - 4
    S.put(R_(x, y, 42, 0, 54, 92), 'castiron', np.where(x < 46, 4, 2))
    S.put(R_(x, y, 40, 40, 56, 44), 'castiron', 5)
    S.put(ellipse(x, y, 48, 96, 30, 8), 'castiron', 4)                                       # the top
    belly = ellipse(x, y, 48, 132, 36, 38) & (y > 100)
    dome(S, x, y, belly, 40, 120, 38, 40, 'castiron')
    S.put(R_(x, y, 14, 100, 82, 104), 'enamel', 4)
    door = ellipse(x, y, 48, 134, 15, 13)
    S.put(door, 'castiron', 1)
    win = ellipse(x, y, 48, 134, 11, 9)
    if night:
        S.put(win, 'ember', 1)
        S.put(win & (y > 136), 'ember', 3)                                               # coals
        for k, fx in enumerate((42, 48, 54)):                                           # flame tongues
            S.put(poly(x, y, [(fx - 3, 140), (fx + 1, 126 - (k % 2) * 4), (fx + 3, 140)]) & win, 'ember', 5 if k == 1 else 4)
    else:
        S.put(win, 'glass', 2)
    S.put(R_(x, y, 20, 168, 76, 176), 'castiron', 3)
    for (lx, dx) in ((24, -4), (48, 0), (70, 4)):
        S.put(poly(x, y, [(lx - 3, 174), (lx + 3, 174), (lx + 3 + dx, F), (lx - 3 + dx, F)]), 'castiron', 2)
    S.put(R_(x, y, 34, 78, 54, 94), 'enamel', np.where(x < 38, 5, 3))                      # the coffee pot
    S.put(poly(x, y, [(54, 84), (62, 80), (62, 82), (54, 88)]), 'enamel', 3)
    finish(S, (W / 2 + 4, F, 40, 6))
    return S, (W, H, W // 2, F), {'fire': (48, 134)}


def washstand(seed=0):
    W, H = 70, 92
    S = Sprite(W, H)
    x, y = S.grid()
    mat = shifted_ramp('wood', seed + 3)
    box(S, x, y, 2, W - 2, 34, 44, H - 6, mat)
    S.put(R_(x, y, 8, 50, W - 8, 74), mat, 2)
    for fx in (4, W - 10):
        leg(S, x, y, fx, H - 6, H - 2, 6, mat)
    S.put(ellipse(x, y, 30, 38, 20, 6), 'enamel', np.where(x < 24, 5, 3))                 # the basin
    S.put(ellipse(x, y, 30, 38, 15, 4), 'water', 3)
    S.put(R_(x, y, 46, 10, 58, 36) | ellipse(x, y, 52, 22, 8, 12), 'enamel', np.where(x < 49, 5, 3))   # the pitcher
    S.put(R_(x, y, 4, 2, 66, 6), 'linen', 4)                                                # a towel over the rail
    S.put(R_(x, y, 4, 6, 14, 30), 'linen', 3)
    finish(S, (W / 2 + 4, H - 2, W * .45, 4))
    return S, (W, H, W // 2, H - 2), {}


def sewing_basket(seed=0):
    W, H = 50, 36
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(ellipse(x, y, 25, 22, 22, 11), 'straw', np.where(((x + y) % 5) < 2, 4, 3))
    for k, (cx, m) in enumerate(((16, 'quilt'), (26, 'quiltc'), (34, 'linen'))):
        S.put(ellipse(x, y, cx, 16, 5, 4), m, np.where(x < cx - 1, 5, 3))
    S.put(R_(x, y, 20, 8, 40, 9), 'iron', 4)
    S.outline(lit_step=None)
    return S, (W, H, W // 2, H - 4), {}


def framed_photo(seed=0):
    """Caitlyn's own thing by the till: a brass frame with a bevelled edge and a stand behind it, slightly turned, and in it
    two girls side by side, one taller (her and her sister)"""
    W, H = 34, 40
    S = Sprite(W, H)
    x, y = S.grid()
    fr = poly(x, y, [(3, 4), (29, 2), (31, 32), (5, 34)])
    S.put(fr, 'brass', 3)
    S.put(fr & ((x < 6) | (y < 6)), 'brass', 5)
    inner = poly(x, y, [(7, 7), (26, 6), (27, 28), (8, 29)])
    S.put(inner, 'paper', 4)
    S.put(inner & (y > 22), 'paper', 3)
    for (cx, top, hair) in ((13, 11, 'flannel'), (21, 13, 'quiltc')):
        S.put(ellipse(x, y, cx, top + 3, 2.5, 3), 'paper', 5)
        S.put(R_(x, y, cx - 3, top - 1, cx + 3, top + 2), hair, 2)
        S.put(R_(x, y, cx - 3, top + 6, cx + 3, 28), 'paper', 1)
    S.put(poly(x, y, [(22, 30), (30, 38), (27, 38), (20, 32)]), 'brass', 2)             # the stand behind
    S.outline(lit_step=None)
    return S, (W, H, W // 2, H - 2), {}


def bracket_lamp(seed=0, lit=False):
    """an oil lamp on an iron bracket fixed to the wall: a curled arm, a smoke bell over the chimney, a tin reflector"""
    W, H = 56, 84
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(R_(x, y, 4, 30, 10, 70), 'iron', 3)                                        # the wall plate
    S.put(R_(x, y, 8, 46, 34, 50), 'iron', 2)                                        # the arm
    S.put(ellipse(x, y, 14, 56, 6, 6) & ~ellipse(x, y, 14, 56, 3, 3), 'iron', 2)      # its curl
    rng = np.random.RandomState(seed)
    S.put(ellipse(x, y, 30, 26, 14, 18) & (x > 22), ['enamel', 'brass'][seed % 2], 4)   # the reflector, tin or brass
    if rng.rand() < .5:
        S.put(R_(x, y, 4, 70, 10, 80), 'iron', 2)                                      # a hook for a cloth
    S.put(ellipse(x, y, 34, 50, 9, 3), 'brass', 4)
    S.put(ellipse(x, y, 34, 40, 6, 7), 'glass', 4)
    S.put(ellipse(x, y, 34, 26, 4, 8) & (y < 34), 'glass', 5)
    if lit:
        S.put(ellipse(x, y, 34, 28, 2, 4), 'lit', 5)
    S.put(poly(x, y, [(26, 12), (34, 6), (42, 12)]), 'iron', 3)                        # the smoke bell
    S.outline(lit_step=None)
    return S, (W, H, 8, 70), {'light': (34, 28)}


def counter_lamp(seed=0, lit=False):
    """the store's big lamp on the counter: a tall brass column, a wide green glass shade"""
    W, H = 64, 110
    S = Sprite(W, H)
    x, y = S.grid()
    S.put(ellipse(x, y, 32, 104, 16, 5), 'brass', 3)
    S.put(R_(x, y, 28, 44, 36, 104), 'brass', np.where(x < 31, 5, 3))
    S.put(ellipse(x, y, 32, 70, 9, 7), 'brass', 4)
    S.put(ellipse(x, y, 32, 40, 8, 8), 'glass', 4)
    shade = poly(x, y, [(6, 40), (18, 16), (46, 16), (58, 40)])
    S.put(shade, 'jarg', np.where(x < 26, 5, np.where(x > 44, 2, 3)))
    S.put(R_(x, y, 6, 38, 58, 42), 'jarg', 1)
    if lit:
        S.put(R_(x, y, 12, 42, 52, 46), 'lit', 5)
    S.outline(lit_step=None)
    return S, (W, H, W // 2, H - 4), {'light': (32, 42)}


def beam(w, seed=0):
    """a ceiling beam seen from below and the side: a dark timber band, its lit lower edge, the iron hooks for the lamps"""
    S = Sprite(w, 12)
    x, y = S.grid()
    S.put(R_(x, y, 0, 0, w, 9), 'band', np.where(y < 2, 3, 2))
    S.put(R_(x, y, 0, 7, w, 9), 'wood', 3)
    rng = np.random.RandomState(seed)
    S.put(R_(x, y, 0, 0, w, 9) & (((x.astype(int) + rng.randint(97)) % (90 + rng.randint(20))) < 2), 'band', 1)   # its joints, its own
    for k in range(3 + rng.randint(3)):
        kx = rng.randint(w)
        S.put(ellipse(x, y, kx, 4, 3, 1.5), 'band', 1)                                       # knots
    S.outline(lit_step=None)
    return S, (w, 18, 0, 0), {}
