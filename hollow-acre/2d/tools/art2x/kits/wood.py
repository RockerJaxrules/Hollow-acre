#!/usr/bin/env python3
"""wood.py: the WOOD material kit (Phase F4): planks with grain, knots, plank ends, nail heads and a lit top edge, in light,
mid and dark wood, at our 2x world density, from the master palette (ramps.json) and the shared rules.

    plank_ramp(tone)                                        the kit's plank ramp for 'light', 'mid' or 'dark' wood
    planks(pc, mask, mat, axis='h', sizes=(10, 7, 9), ...)  boards as lit volumes at a 2 px weight: a warm lip, the base, a
                                                            red-violet underside, the seam in the outline colour
    grain(pc, board, mat, seed, ...)                        streaks along the board: one or two long ones, never scratches
    knot(pc, y, x, mat)                                     a knot: a 4x3 dark oval with a lit lower lip
    split(pc, board, mat, x_open, x_end, y)                 a board broken open (the one focal flaw): a jagged hole
    end_grain(pc, mask, mat, ...)                           a sawn end: light face, growth-ring arcs, a shaded lower edge
    nail(pc, y, x, mat_iron)                                a 2x2 nail head with a glint and its cast shadow
    swatch(tone)                                            the kit's preview board

Steps (STANDARD §5): 1 deep, 2 shadow, 3 base, 4 light, 5 highlight.
Sun Haven's wood, measured (not copied): every board is a chunky lit volume, a warm lit top lip (about +.13 in value over
the base, hue near 65), the base, a dark underside at the seam, in 2-3 px clusters with few marks; the seams are drawn in the
outline colour; a frame or brace a step darker than the boards it holds; a lid a full step lighter than the front.
The critic on round 1 (5.5): planks drawn as flat fields scratched with 1 px lines read as ruled by code, and shading that
only gets darker (chestnut seams, no plum) reads dull; round 2 (6.0): a separate plum ran as violet stripes, and 1 px lips
and undersides are hairlines beside Sun Haven. Hence plank_ramp(): one six-step ramp per tone, the master wood steps with a
red-violet dark (master oxblood / autumn-leaf darks) under them and a warm lip (master copper / ochre) over them, and
planks() at a 2 px weight.

    python3 -I wood.py --out wood_kit.png     the swatch sheet (light, mid, dark; at 1x and 4x)
"""
import argparse, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
import kcore as K  # noqa: E402

TONES = ('light', 'mid', 'dark')
# the kit's plank ramps, every colour a master-ramp step: (family, name, step) for deep, shadow, base, light, highlight
# round 2 (6.0): a separate plum (hue 320 against the wood's 58) ran as violet stripes; the wood's OWN darkest step leans
# red-violet instead, one six-step ramp per tone
# round 3 lock polish: the oxblood still measured as its own hue family, so the darkest step is the master wood ramp's own
# deep (hue 32-47 against the base's 58-69: it leans red-violet within the wood family)
PLANK = {
    'light': (('wood', 'light', 1), ('wood', 'mid', 3), ('wood', 'mid', 4), ('cloth', 'ochre', 3), ('wood', 'mid', 5)),
    'mid': (('wood', 'mid', 1), ('wood', 'mid', 2), ('wood', 'mid', 3), ('metal', 'copper', 4), ('wood', 'mid', 5)),
    'dark': (('wood', 'dark', 1), ('wood', 'dark', 2), ('wood', 'dark', 3), ('wood', 'dark', 4), ('wood', 'dark', 5)),
}


def plank_ramp(tone):
    """the plank ramp for a tone, one six-step ramp: the shared outline colour, a red-violet dark (the shade under a board,
    a hue step toward violet as STANDARD §3 asks, without leaving the wood's family), the wood's shadow and base, a warm
    lip and the wood's highlight"""
    return [tuple(K.R.OUTLINE)] + [K.ramp(f, n)[i] for f, n, i in PLANK[tone]]


def board_masks(mask, axis, sizes):
    """split a mask into boards across `axis` ('h' boards run left-right, stacked down; 'v' boards run up-down, side by
    side). sizes cycle until the mask is used up; the last board takes the remainder."""
    ys, xs = np.nonzero(mask)
    lo, hi = (ys.min(), ys.max() + 1) if axis == 'h' else (xs.min(), xs.max() + 1)
    cuts, p, k = [], lo, 0
    while p < hi:
        n = sizes[k % len(sizes)]
        q = p + n if hi - (p + n) >= 3 else hi
        cuts.append((p, q))
        p, k = q, k + 1
    H, W = mask.shape
    yy, xx = np.mgrid[0:H, 0:W]
    c = yy if axis == 'h' else xx
    return [mask & (c >= a) & (c < b) for a, b in cuts]


def planks(pc, mask, mat, axis='h', sizes=(10, 7, 9), part0=100, tone_jitter=(0,), seed=0, knots=(), streaks=(1, 2),
           lip=None, under=None, seam=K.OUTLINE, light_streak=0.4, lit=True, gap=True, vary=True, warp=True):
    """lay boards over a region whose body step is already in pc.step (from the concept). Each board is a lit volume drawn
    at a 2 px weight (KIT RULE for our 2x density: one Sun Haven pixel is two of ours, so 1 px lips and undersides read as
    hairlines beside Sun Haven): a `lip` (default 2 px on boards 7+ px, else 1) one step up, the body, an `under` (default
    2 px, else 1: a row a step down over a row of the ramp's red-violet dark), and the seam (`seam`, the outline colour) at its bottom (or right) edge;
    then one or two long streaks (`streaks`, a light one with chance light_streak) and the knots [(board index, fraction
    along)]. tone_jitter steps whole boards darker or lighter (one darker plank in a run). vary: each board's lip and
    underside a px wider or narrower (round 3: boards that repeat the same bands at the same heights read as ruled); warp:
    one stretch of each seam, 8-16 px, a row higher (a board is never quite straight). Returns the boards."""
    boards = board_masks(mask, axis, sizes)
    r = K.rng(seed)
    ax = 0 if axis == 'h' else 1
    for i, b in enumerate(boards):
        pc.mat[b] = mat
        pc.part[b] = part0 + i
        d = tone_jitter[i % len(tone_jitter)]
        if d:
            pc.nudge(b, d, lo=K.SHADOW, hi=K.LIGHT)
        ys, xs = np.nonzero(b)
        n = (ys.max() - ys.min() + 1) if axis == 'h' else (xs.max() - xs.min() + 1)
        c = (np.indices(b.shape)[ax] - (ys.min() if axis == 'h' else xs.min()))
        nl = lip if lip is not None else (2 if n >= 7 else 1)
        nu = under if under is not None else (2 if n >= 7 else 1)
        if vary and n >= 8:
            nl = int(np.clip(nl + r.choice((-1, 0, 0, 1)), 1, 3))
            nu = int(np.clip(nu + r.choice((-1, 0, 0)), 1, 2))
        if warp and gap and n >= 6:
            lo_, hi_ = (xs.min(), xs.max()) if axis == 'h' else (ys.min(), ys.max())
            if hi_ - lo_ > 24:
                a0 = int(r.integers(lo_ + 4, hi_ - 20))
                L = int(r.integers(8, 17))
                along = np.indices(b.shape)[1 - ax]
                c = np.where((along >= a0) & (along < a0 + L), c + 1, c)
        if lit:
            m = b & (c < nl)
            pc.step[m] = np.clip(pc.step[m] + 1, K.BASE, K.LIGHT)
        if gap:
            pc.step[b & (c == n - 1)] = seam
            pc.step[b & (c == n - 2)] = K.DEEP
            if nu >= 2:                                 # a shaded row over the red-violet: the underside turns, 2 px heavy,
                m = b & (c >= n - 1 - nu) & (c < n - 2)  # while only the seam counts as a drawn line (shmeasure)
                pc.step[m] = np.clip(pc.step[m] - 1, K.SHADOW, K.LIGHT)
        body = b & (c >= nl) & (c < n - 1 - nu)
        k = int(r.integers(streaks[0], streaks[1] + 1))
        grain(pc, body, axis, int(r.integers(1 << 30)), count=k, light=light_streak, length=(10, 22))
    for bi, f in knots:
        b = boards[bi]
        ys, xs = np.nonzero(b)
        if axis == 'h':
            x = int(xs.min() + f * (xs.max() - xs.min()))
            y = int(ys.min() + (ys.max() - ys.min()) * 0.45)
        else:
            y = int(ys.min() + f * (ys.max() - ys.min()))
            x = int((xs.min() + xs.max()) // 2)
        knot(pc, y, x, mat, axis)
    return boards


def edges(b, axis):
    """a board's lit edge (top row for 'h', left column for 'v') and its gap edge (bottom row / right column)"""
    up = np.zeros_like(b)
    dn = np.zeros_like(b)
    if axis == 'h':
        up[1:] = b[1:] & ~b[:-1]
        up[0] = b[0]
        dn[:-1] = b[:-1] & ~b[1:]
        dn[-1] = b[-1]
    else:
        up[:, 1:] = b[:, 1:] & ~b[:, :-1]
        up[:, 0] = b[:, 0]
        dn[:, :-1] = b[:, :-1] & ~b[:, 1:]
        dn[:, -1] = b[:, -1]
    return up, dn


def grain(pc, area, axis, seed, amount=1.0, light=0.3, count=None, length=(4, 12)):
    """streaks along the grain: one row thick, `length` px long, one step under what is there (a share `light` one step
    up instead), spaced so no two touch, a few with a one-row jog (grain wanders). `count` places exactly that many
    (the plank's one or two long streaks); otherwise about one per 34 px x amount. Clusters, never speckle."""
    r = K.rng(seed)
    if not area.any():
        return
    ys, xs = np.nonzero(area)
    n = count if count is not None else int(round(amount * area.sum() / 34))
    taken = np.zeros_like(area)
    for _ in range(max(1, n) * 40):
        if n <= 0:
            break
        k = int(r.integers(len(ys)))
        y, x = int(ys[k]), int(xs[k])
        L = int(r.integers(length[0], length[1] + 1))
        jog = r.random() < 0.35
        pts = []
        for t in range(L):
            j = 1 if jog and t >= L // 2 else 0
            pts.append((y + j, x + t) if axis == 'h' else (y + t, x + j))
        if not all(0 <= a < pc.h and 0 <= c < pc.w and area[a, c] for a, c in pts):
            continue
        if any(taken[max(0, a - 1):a + 2, max(0, c - 1):c + 2].any() for a, c in pts):
            continue
        up = r.random() < float(light)
        for a, c in pts:
            pc.step[a, c] = np.clip(pc.step[a, c] + (1 if up else -1), K.SHADOW, K.LIGHT)
            taken[a, c] = True
        n -= 1


KNOT_H = ['.dd.',
          'dddd',
          '.ll.']
KNOT_V = ['.d.',
          'ddd',
          'ddd',
          '.dl']


def knot(pc, y, x, mat, axis='h'):
    """a knot (the critic: 'a 3-4 px dark oval with a lit lower lip'): a 4x3 oval in the outline's warm dark (the plum
    deep read as a purple stain inside a board), the row under it one step lighter than the board (the hollow's far lip
    catching the top-left light)"""
    st = KNOT_H if axis == 'h' else KNOT_V
    h, w = len(st), len(st[0])
    y0, x0 = y - h // 2, x - w // 2
    base = int(np.median(pc.step[max(0, y0):y0 + h, max(0, x0):x0 + w]))
    for j, rowc in enumerate(st):
        for i, ch in enumerate(rowc):
            yy, xx = y0 + j, x0 + i
            if ch == '.' or not (0 <= yy < pc.h and 0 <= xx < pc.w) or pc.mat[yy, xx] != mat:
                continue
            pc.step[yy, xx] = K.OUTLINE if ch == 'd' else min(K.LIGHT, base + 1)


def split(pc, board, mat, x_open, x_end, y, seed=0, open_px=4, cave=True):
    """a board broken open, the run-down piece's one focal flaw (lock polish: a thin crack read as a scribble): from x_open
    (an end of the board, at the frame) to x_end a piece of the board is broken away, `open_px` px tall, its far end jagged
    (a stepped break, not a straight cut); the inside shows in the outline's dark with the deep step along its upper edge
    (the board above's shadow); pale splinters stand along the broken lower lip and at the jagged end; with cave=True the
    board under the hole is pushed in a step darker"""
    r = K.rng(seed)
    sx = 1 if x_end > x_open else -1
    L = abs(x_end - x_open)
    hole = np.zeros_like(board)
    for i in range(L + 1):
        x = x_open + i * sx
        f = i / max(1, L)
        taper = open_px if f < 0.6 else max(1, int(round(open_px * (1 - (f - 0.6) / 0.4))))   # jagged, narrowing end
        jag = int(r.integers(0, 2)) if f > 0.4 else 0
        y0 = y - taper // 2 + jag
        for yy in range(y0, y0 + taper):
            if board[yy, x]:
                hole[yy, x] = True
    pc.step[hole] = K.OUTLINE
    up = hole & ~np.vstack([np.zeros((1, hole.shape[1]), bool), hole[:-1]])
    pc.step[up] = K.DEEP
    below = np.vstack([np.zeros((1, hole.shape[1]), bool), hole[:-1]]) & ~hole & board
    pc.step[below] = K.LIGHT                                      # the broken lower lip catches the light
    ys, xs = np.nonzero(hole)
    # two splinters, unevenly placed (three even ones on the lip read as teeth): a pale one rising from the lower lip near
    # the jagged end, a shaded one hanging from the upper lip
    x = x_open + int(L * 0.72) * sx
    col = np.nonzero(hole[:, x])[0]
    if len(col) >= 3:
        pc.step[col.max(), x] = K.HI
        pc.step[col.max(), x + sx] = K.LIGHT
        pc.step[col.max() - 1, x + sx] = K.LIGHT
        pc.glint[col.max(), x] = True
    x = x_open + int(L * 0.3) * sx
    col = np.nonzero(hole[:, x])[0]
    if len(col) >= 3:
        pc.step[col.min() + 1, x] = K.BASE
        pc.step[col.min() + 1, x + sx] = K.BASE
    if cave:
        for x in set(xs):
            col = np.nonzero(hole[:, x])[0]
            for yy in range(col.max() + 2, pc.h):
                if not board[yy, x] or pc.step[yy, x] <= K.DEEP:
                    break
                pc.step[yy, x] = max(K.SHADOW, pc.step[yy, x] - 1)
    return hole


def end_grain(pc, mask, mat, part=None, rings=2, seed=0, face=K.BASE):
    """a sawn board end: the face at `face` (round 2: a light, saturated end-grain band was the loudest thing on the crate;
    the base keeps it calm), growth-ring arcs one step down centred below and off the board (the pith is rarely inside a
    board), the lower edge a step down"""
    r = K.rng(seed)
    ys, xs = np.nonzero(mask)
    if not len(ys):
        return
    pc.mat[mask] = mat
    if part is not None:
        pc.part[mask] = part
    pc.step[mask] = face
    cy = ys.max() + (ys.max() - ys.min() + 1) * (0.6 + 0.4 * r.random())
    cx = (xs.min() + xs.max()) / 2 + (xs.max() - xs.min()) * (r.random() - 0.5) * 0.6
    yy, xx = pc.yx()
    d = np.hypot((yy - cy) * 1.6, xx - cx)
    span = d[mask].max() - d[mask].min()
    for k in range(1, rings + 1):
        rr = d[mask].min() + span * k / (rings + 1)
        arc = mask & (np.abs(d - rr) < 0.55)
        pc.step[arc] = face - 1
    _, dn = edges(mask, 'h')
    pc.step[dn] = face - 1


def nail(pc, y, x, iron, cast=True):
    """a 2x2 nail head: the glint top-left (protected), light, base and shadow; its cast shadow one step down on the wood
    below and right"""
    under = [(y + 2, x + 1), (y + 1, x + 2), (y + 2, x + 2)]
    if cast:
        for a, c in under:
            if 0 <= a < pc.h and 0 <= c < pc.w and pc.mat[a, c] >= 0 and pc.mat[a, c] != iron:
                pc.step[a, c] = max(K.DEEP, pc.step[a, c] - 1)
    for (a, c), st in zip(((y, x), (y, x + 1), (y + 1, x), (y + 1, x + 1)), (K.HI, K.LIGHT, K.BASE, K.SHADOW)):
        if 0 <= a < pc.h and 0 <= c < pc.w:
            pc.mat[a, c] = iron
            pc.step[a, c] = st
            pc.glint[a, c] = True


def swatch(tone, w=44, h=34, seed=3):
    """a preview of the kit in one tone: horizontal boards (lit lip, base, red-violet underside, seam), a knot and nails, beside a
    vertical board pair with a sawn end on top"""
    pc = K.Piece(w + 18, h + 6)
    wood = pc.add(0, plank_ramp(tone))
    iron = pc.add(1, K.ramp('metal', 'iron'))
    yy, xx = pc.yx()
    face = (yy >= 1) & (yy < h + 1) & (xx >= 1) & (xx < w + 1)
    pc.fill(face, wood, K.BASE)
    planks(pc, face, wood, 'h', (10, 7, 9, 8), seed=seed, knots=[(1, 0.62)])
    for b, x in ((6, 4), (14, 39), (22, 5), (30, 38)):
        if b + 2 < h:
            nail(pc, b, x, iron)
    side = (yy >= 6) & (yy < h + 5) & (xx >= w + 3) & (xx < w + 17)
    pc.fill(side, wood, K.BASE)
    planks(pc, side, wood, 'v', (8, 6), part0=200, seed=seed + 1, lip=1, under=1)
    end_grain(pc, (yy >= 1) & (yy < 6) & (xx >= w + 3) & (xx < w + 17), wood, part=300, seed=seed)
    return K.finish(pc, z={300: 1})


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='wood_kit.png')
    a = ap.parse_args()
    sw = [swatch(t) for t in TONES]
    one = K.row([K.on_bg(s, pad=4) for s in sw])
    big = K.row([K.on_bg(s, pad=4, scale=4) for s in sw])
    K.save(K.row([one, big], gap=16), a.out)
    print('wrote', a.out)
