"""a0: the ANIMALS and CREATURES style sample at 2x, in the approved W0 style (STANDARD 12), with the player for scale.

    python3 a0.py <out dir>

Every moving animal is a small rig drawn in code, so each facing (S, N, E, W) and each frame is drawn, never flipped (a
flipped sprite is lit from the wrong side). The joint and physics logic (the brief has it in full):
  - quadrupeds (the cows, Tuck, the deer) walk in the lateral-sequence gait every four-legged walker uses: left hind,
    left fore, right hind, right fore, a quarter cycle apart. Each foot is planted for 60% of the cycle (it slides back
    under the body at the ground line, so it never skates or floats) and swings forward for 40%, lifted on an arc. The
    legs are solved as joints, not bent pictures: a foreleg's elbow and knee fold back, a hind leg's stifle points forward
    and its hock back. The body rises a little twice a cycle (on each pair of planted legs), the head nods with the
    stride, the tail swings a quarter cycle behind the hips;
  - the hens walk heel-to-toe on two legs, their heads holding still in space and then jerking forward (a bird's head
    bob), the body swaying;
  - the Hollow and the ghoul walk on two legs: hips swing the legs, the knee bends only in the swing, the foot stays on
    the ground through the stance; the arms swing against the legs; cloth (the Hollow's coat) lags behind the body and
    settles.
Gore (the rules): nothing tied to children, nothing sexual, implied rather than shown.
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from wk import Sprite, RAMPS, hx, poly, ellipse, soft_ellipse, shifted_ramp, hash2, vnoise, poisson, step_of, ell_normal, bright, LIGHT
import nature2x as N

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- ramps (outline, deep, shadow, base, light, highlight)
R = {
    'cowwhite': ['#1a1818', '#3e3a3a', '#7c7670', '#aaa298', '#cac2b4', '#e2dccc'],
    'cowblack': ['#08080a', '#141418', '#202026', '#2e2e36', '#42424c', '#5c5c66'],
    'cowtan': ['#1a0e08', '#3e2414', '#64391e', '#8a5428', '#aa7034', '#c69050'],
    'snout': ['#24100e', '#4e2420', '#7a3a32', '#a45a4c', '#c47c6a', '#dea08a'],
    'hoof': ['#0a0808', '#1a1414', '#2a2220', '#3a302c', '#4e423c', '#6a5c52'],
    'horn': ['#1c1810', '#46402e', '#7a6e52', '#a89a76', '#c8bc98', '#e2dabc'],
    'dogcoat': ['#140c08', '#2e1a10', '#4c2c18', '#6a4022', '#88582e', '#a4723e'],
    'dogtan': ['#1a1008', '#3e2814', '#644220', '#8c602c', '#ae803c', '#c8a050'],
    'doggrey': ['#16161a', '#36363c', '#5a5a60', '#828088', '#a6a2a8', '#c6c2c4'],
    'collar': ['#160808', '#3a1010', '#5e1a16', '#82281e', '#a03c28', '#b85a3a'],
    'deer': ['#160c08', '#38200f', '#5e3a1a', '#845428', '#a46e36', '#c08a4c'],
    'cream': ['#1c1a14', '#4a4434', '#7a7058', '#a69a7a', '#c8bc9a', '#e2d8b8'],
    'henbrown': ['#160a06', '#3a1c0e', '#5e2e16', '#82441e', '#a25e2a', '#c07c3a'],
    'henwhite': ['#1a1816', '#3e3a36', '#8a8478', '#c0b9aa', '#dcd6c6', '#f0ebdc'],
    'comb': ['#1c0606', '#480c0c', '#781616', '#a42420', '#c43c2c', '#de6446'],
    'beak': ['#1c1406', '#4a3410', '#7c5a1a', '#aa8226', '#cca03a', '#e6c05a'],
    'fur': ['#141010', '#322a24', '#544638', '#76644e', '#968268', '#b4a084'],
    'feather': ['#060608', '#101016', '#1c1c26', '#2a2a38', '#3c3c50', '#5a5a74'],
    'heron': ['#14161a', '#363a42', '#5c626c', '#848a94', '#a8aeb6', '#c8ccd2'],
    'frog': ['#0c1008', '#1c2a12', '#2e4418', '#44601e', '#5e7e28', '#82a03a'],
    'fishsc': ['#0e1212', '#28322e', '#46544c', '#687868', '#90a088', '#c0ccb0'],
    'water': ['#0a1014', '#16222a', '#223440', '#304858', '#46647a', '#7a98aa'],
    'hcoat': ['#0b090d', '#15121a', '#221e29', '#363040', '#4c4558', '#6a6084'],
    'hcoatl': ['#0b090d', '#1a1622', '#2a2436', '#3e3650', '#5f5881', '#837ab3'],
    'hpump': ['#1a0806', '#4e1e12', '#723418', '#8e4a22', '#b06a34', '#c8661c'],
    'glow': ['#3a1806', '#7a3a10', '#c07028', '#eeb050', '#fcd888', '#fcecb0'],
    'stick': ['#120c08', '#261a12', '#3a2a1c', '#4e3a26', '#664e34', '#806646'],
    'bone': ['#16141a', '#3e3a44', '#6a6470', '#948c98', '#b8b0b8', '#d8d0d4'],
    'gskin': ['#1a1418', '#3a2e34', '#5e4c52', '#8a7476', '#b09896', '#d0bcb0'],
    'gshirt': ['#0c0c12', '#1e1c28', '#2e2a3a', '#433d55', '#574a68', '#706488'],
    'gtrous': ['#0c0a0a', '#1e1816', '#2e2624', '#3b3230', '#4e4440', '#665a52'],
    'blood': ['#1a0406', '#3c0a10', '#5e0c1a', '#8a1820', '#c63d33', '#e8665a'],          # today's ghoul's reds (full gore)
    'stain': ['#0c0406', '#22080c', '#360c12', '#4a1018', '#5e141c', '#702024'],
    'hair': ['#060608', '#0e0e12', '#18181e', '#24242c', '#34343e', '#4a4a56'],
    'linen': ['#18161a', '#3a3838', '#6a6660', '#928c80', '#b4ac9c', '#d4cab6'],
    'eye': ['#060404', '#100a08', '#1a1210', '#2a1e18', '#3c2c22', '#e8dcc8'],
}
for k, v in R.items():
    RAMPS[k] = [hx(c) for c in v]
for k in ('leaf', 'moss', 'bark', 'wood', 'straw', 'iron', 'stone'):
    assert k in RAMPS, k


def lit_ell(S, m, cx, cy, rx, ry, mat, bias=.1, lo=1, hi=5):
    """a volume lit from the top left (STANDARD 5): its steps from the surface's turn to the light"""
    n, _ = ell_normal(S.grid()[0], S.grid()[1], cx - rx * .1, cy - ry * .15, rx * 1.1, ry * 1.1)
    S.put(m, mat, np.clip(step_of(bright(n) + bias), lo, hi))


def tube(S, pts, w0, w1, mat, dark=0, clip=None):
    """a limb as a tapered tube along a polyline, lit on its upper left edge, shaded on its lower right; dark=1 for the far
    limbs (a step darker)"""
    x, y = S.grid()
    M = np.zeros((S.h, S.w), bool)
    side = np.zeros((S.h, S.w), np.float32)
    L = [0.0]
    for i in range(len(pts) - 1):
        L.append(L[-1] + math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]))
    tot = L[-1] or 1
    best = np.full((S.h, S.w), 1e9, np.float32)
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        seg = math.hypot(x1 - x0, y1 - y0) or 1
        ux, uy = (x1 - x0) / seg, (y1 - y0) / seg
        t = np.clip(((x - x0) * ux + (y - y0) * uy) / seg, 0, 1)
        px_, py_ = x0 + ux * t * seg, y0 + uy * t * seg
        d = np.hypot(x - px_, y - py_)
        w = (w0 + (w1 - w0) * (L[i] + t * seg) / tot) / 2
        m = d <= w
        # which side of the axis the pixel is on, against the light: its outward normal dotted with the light
        nxv, nyv = (x - px_) / np.maximum(d, 1e-3), (y - py_) / np.maximum(d, 1e-3)
        sd = (nxv * LIGHT[0] + nyv * LIGHT[1]) * np.clip(d / np.maximum(w, .5), 0, 1)
        upd = m & (d < best)
        side[upd] = sd[upd]
        best = np.where(upd, d, best)
        M |= m
    if clip is not None:
        M &= clip
    st = np.where(side > .35, 4, np.where(side < -.35, 2, 3)) - dark
    S.put(M, mat, np.clip(st, 1, 5))
    return M


def ik(hx_, hy_, fx_, fy_, a, b, bend):
    """two-bone IK: the joint between a hip at (hx_, hy_) and a foot at (fx_, fy_), bones a and b, bending to the side
    `bend` (+1: the joint goes to the right of the hip-to-foot line as seen down it)"""
    dx, dy = fx_ - hx_, fy_ - hy_
    d = max(1e-3, min(math.hypot(dx, dy), a + b - 1e-3))
    ca = (a * a + d * d - b * b) / (2 * a * d)
    ang = math.atan2(dy, dx) + bend * math.acos(max(-1, min(1, ca)))
    return hx_ + math.cos(ang) * a, hy_ + math.sin(ang) * a


def gait(p, stance=.6):
    """where a foot is in its cycle: (forward offset -1..1, lift 0..1). Planted for `stance` of the cycle, sliding from
    front to back under the body; then swung forward on an arc"""
    p %= 1
    if p < stance:
        return 1 - 2 * p / stance, 0.0
    q = (p - stance) / (1 - stance)
    return -1 + 2 * q, math.sin(math.pi * q)


def shadow(S, cx, cy, rx, ry, a=.45):
    S.under.append((soft_ellipse(S.w, S.h, cx, cy, rx, ry, a=a), 0, 0))


def finish(S, props=()):
    S.melt(2)
    for m in props:
        e = m & ~nd.binary_erosion(m, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]))
        S.st[e & (S.mat >= 0)] = 0
    S.outline(lit_step=1)
    return S


# ================================================================ the quadruped rig: cows, Tuck, deer
COW = dict(W=136, H=104, AX=68, AY=96, L=60, bh=34, leg=19, legw=8.5, neck=(13, -9), head=(13, 12), muzzle=(9, 8),
           coat='cowwhite', patch='cowblack', snout='snout', hoof='hoof', horn='horn', ear=(6, 7), tail=24, udder=True,
           bob=1.2, stride=12, lift=5, hock=8, knee=7, kind='cow')
def scaled(sp, k):
    out = dict(sp)
    for key in ('L', 'bh', 'leg', 'legw', 'tail', 'stride', 'lift', 'hock', 'knee'):
        out[key] = sp[key] * k
    for key in ('neck', 'head', 'muzzle', 'ear'):
        out[key] = (sp[key][0] * k, sp[key][1] * k)
    out['W'], out['H'] = int(sp['W'] * k), int(sp['H'] * k)
    out['AX'], out['AY'] = int(sp['AX'] * k), int(sp['AY'] * k)
    return out


COW = scaled(COW, 1.25)                       # a cow outweighs the farmer: about nine tenths of the player's height
JERSEY = dict(COW, coat='cowtan', patch=None, kind='cow')
DOG = dict(W=92, H=76, AX=46, AY=70, L=36, bh=19, leg=14, legw=6.0, neck=(9, -8), head=(10, 9), muzzle=(7, 5),
           coat='dogcoat', patch='dogtan', snout='hoof', hoof='dogcoat', horn=None, ear=(5, 8), tail=16,
           udder=False, bob=1.0, stride=9, lift=4, hock=6, knee=5, kind='dog')
DEER = dict(W=110, H=118, AX=55, AY=110, L=40, bh=22, leg=32, legw=5.0, neck=(14, -22), head=(9, 8), muzzle=(8, 4.5),
            coat='deer', patch='cream', snout='hoof', hoof='hoof', horn=None, ear=(5, 9), tail=8, udder=False, bob=1.4,
            stride=12, lift=7, hock=12, knee=11, kind='deer')


def part(S, m, mat, st):
    """draw a part over what is there, with a dark line where its edge lies over something drawn before it"""
    prev = S.alpha().copy()
    S.put(m, mat, st)
    e = m & ~nd.binary_erosion(m, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]])) & prev
    S.st[e] = np.minimum(S.st[e], 1)
    return m


def tube_mask(S, pts, w0, w1):
    x, y = S.grid()
    M = np.zeros((S.h, S.w), bool)
    side = np.zeros((S.h, S.w), np.float32)
    best = np.full((S.h, S.w), 1e9, np.float32)
    L = [0.0]
    for i in range(len(pts) - 1):
        L.append(L[-1] + math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]))
    tot = L[-1] or 1
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        seg = math.hypot(x1 - x0, y1 - y0) or 1
        ux, uy = (x1 - x0) / seg, (y1 - y0) / seg
        t = np.clip(((x - x0) * ux + (y - y0) * uy) / seg, 0, 1)
        px_, py_ = x0 + ux * t * seg, y0 + uy * t * seg
        d = np.hypot(x - px_, y - py_)
        w = (w0 + (w1 - w0) * (L[i] + t * seg) / tot) / 2
        m = d <= w
        sd = ((x - px_) * LIGHT[0] + (y - py_) * LIGHT[1]) / np.maximum(w, .5)
        upd = m & (d < best)
        side[upd] = sd[upd]
        best = np.where(upd, d, best)
        M |= m
    return M, side


def limb(S, pts, w0, w1, mat, dark=0, clip=None):
    M, side = tube_mask(S, pts, w0, w1)
    if clip is not None:
        M &= clip
    st = np.where(side > .35, 4, np.where(side < -.35, 2, 3)) - dark
    return part(S, M, mat, np.clip(st, 1, 5))


def vol(S, m, cx, cy, rx, ry, mat, bias=.12, lo=1, hi=5):
    x, y = S.grid()
    n, _ = ell_normal(x, y, cx - rx * .12, cy - ry * .2, rx * 1.15, ry * 1.15)
    return part(S, m, mat, np.clip(step_of(bright(n) + bias), lo, hi))


def quad(sp, facing='E', t=0.0, clip='walk', pose='stand', seed=0):
    """one frame of a four-legged animal. facing S/N/E/W; clip 'walk' (t in 0..1 of the cycle) or 'idle' (t breathes);
    pose 'stand', 'graze' (head down), 'alert' (head up, ears out), 'lie' (Tuck, waiting)"""
    S = Sprite(sp['W'], sp['H'])
    x, y = S.grid()
    AX, AY = sp['AX'], sp['AY']
    kind = sp['kind']
    coat = shifted_ramp(sp['coat'], seed + 1, hue=4, val=.04, sat=.05)
    patch = sp['patch']
    walking = clip == 'walk'
    bob = -sp['bob'] * abs(math.cos(2 * math.pi * t)) if walking else -.6 * math.sin(2 * math.pi * t)
    L, bh, leg = sp['L'], sp['bh'], sp['leg']
    lie = pose == 'lie'
    if facing in ('E', 'W'):
        d = 1 if facing == 'E' else -1
        by = AY - leg - bh * .5 + bob
        if lie:
            by = AY - bh * .45
        cx = AX
        shadow(S, AX + 3, AY + 1, L * .62, 4.5)
        sh = (cx + d * L * .3, by + bh * .15)
        hp = (cx - d * L * .3, by + bh * .05)
        off = {'LH': 0.0, 'LF': .25, 'RH': .5, 'RF': .75}
        near = ('RF', 'RH') if d > 0 else ('LF', 'LH')
        # the body's mask first, so the near legs can come out of it seamlessly
        body = ellipse(x, y, cx, by, L * .5, bh * .5) | ellipse(x, y, cx + d * L * .27, by - bh * .04, bh * .5, bh * .54) | \
               ellipse(x, y, cx - d * L * .3, by - bh * .1, bh * .48, bh * .52)
        if lie:
            body = ellipse(x, y, cx - d * 2, by, L * .5, bh * .48)

        def leg_pts(k):
            fore = k.endswith('F')
            base = sh if fore else hp
            if walking:
                fo, lift = gait(t + off[k])
            else:
                fo, lift = (.18 if k in ('LF', 'RH') else -.12), 0.0
            fx_ = base[0] + d * fo * sp['stride'] * .5 + (d * 2 if fore else -d * 1)
            fy_ = AY - lift * sp['lift']
            # bones sized from the standing pose, so a standing leg is nearly straight and only bends as the foot moves
            if fore:
                kx = fx_ + d * lift * sp['knee'] * .6
                ky = fy_ - sp['knee'] * (1 - .3 * lift)
                rest = (AY - sp['knee']) - base[1]
                ex, ey = ik(base[0], base[1], kx, ky, rest * .53, rest * .53, -d)
                return [base, (ex, ey), (kx, ky), (fx_, fy_)]
            hk = (fx_ - d * (2 + lift * 3), fy_ - sp['hock'] * (1 - .2 * lift))
            rest = math.hypot(3, (AY - sp['hock']) - base[1])
            st_x, st_y = ik(base[0], base[1], hk[0], hk[1], rest * .56, rest * .56, d)
            return [base, (st_x, st_y), hk, (fx_, fy_)]

        def draw_leg(k, dark, clip_):
            pts = leg_pts(k)
            fore = k.endswith('F')
            w0 = sp['legw'] * (1.45 if not fore else 1.25)
            mat = coat
            limb(S, pts[:2], w0, sp['legw'], mat, dark=dark, clip=clip_)
            pts = pts[:-1] + [(pts[-1][0], pts[-1][1] - sp['legw'] * .4)]
            limb(S, pts[1:], sp['legw'], sp['legw'] * .8, mat, dark=dark, clip=clip_)
            if kind == 'dog':                                         # tan socks
                limb(S, pts[2:], sp['legw'] * .9, sp['legw'] * .8, 'dogtan', dark=dark, clip=clip_)
            fx_, fy_ = pts[-1]
            hoof = ellipse(x, y, fx_ + d * (1 if kind == 'dog' else 0), fy_ - 1.6, sp['legw'] * (.62 if kind == 'dog' else .52), 2.3)
            part(S, hoof, sp['hoof'] if kind != 'dog' else 'dogtan', 2 if dark else 3)
        far = [k for k in off if k not in near]
        if not lie:
            for k in far:
                draw_leg(k, 1, None)
        # the tail (behind the body for a cow; a dog's carried up)
        tsw = (math.sin(2 * math.pi * (t - .25)) * 4 if walking else math.sin(2 * math.pi * t) * 2)
        tb = (cx - d * L * .48, by - bh * .3)
        if kind == 'cow':
            tl = sp['tail']
            tpts = [tb, (tb[0] - d * 4, tb[1] + tl * .35), (tb[0] - d * (5 + tsw * .4), tb[1] + tl * .75), (tb[0] - d * (4 + tsw), tb[1] + tl)]
            limb(S, tpts, 3.2, 2.2, coat)
            part(S, ellipse(x, y, tpts[-1][0], tpts[-1][1] + 2, 2.6, 3.6), patch or 'cowblack', 2)
        # the neck, under the body's front
        nx_, ny_ = sp['neck']
        if pose == 'graze':
            nx_, ny_ = nx_ * 1.1, bh * .55
        if pose == 'alert':
            ny_ *= 1.4
        if lie:
            nx_, ny_ = nx_ * .9, -bh * .1
        nod = math.sin(2 * math.pi * t * 2) * 1.2 if walking else 0
        n0 = (cx + d * L * .36, by - bh * .12)
        hcx, hcy = n0[0] + d * nx_, n0[1] + ny_ + nod
        if lie:                       # the head resting on the forepaws
            hcx, hcy = cx + d * (L * .48), AY - sp['head'][1] * .78
        neckm, _ = tube_mask(S, [n0, (hcx - d * 3, hcy + 2)], bh * .78, sp['head'][1] * 1.3)
        vol(S, neckm, (n0[0] + hcx) / 2, (n0[1] + hcy) / 2, abs(hcx - n0[0]) + bh * .4, abs(hcy - n0[1]) / 2 + bh * .45, coat, .1)
        # the body: one lit mass, top left
        vol(S, body, cx - d * 4, by - bh * .1, L * .58, bh * .7, coat, .14)
        if patch and kind == 'cow':
            pz = (vnoise(sp['W'], sp['H'], 10, seed + 7, wrap=False) > .56) & (body | neckm)
            n2, _ = ell_normal(x, y, cx - L * .12, by - bh * .3, L * .66, bh * .8)
            S.put(pz, patch, np.clip(step_of(bright(n2) + .14), 1, 5))
        if kind == 'dog':          # the saddle: the coat a step darker along the back
            S.st[body & (y < by - bh * .1) & (S.mat == S.mid(coat))] = np.maximum(1, S.st[body & (y < by - bh * .1) & (S.mat == S.mid(coat))] - 1)
            part(S, ellipse(x, y, cx + d * L * .36, by + bh * .1, bh * .3, bh * .35) & body, 'dogtan', 3)     # the tan chest
            tl = sp['tail']
            tpts = [tb, (tb[0] - d * 6, tb[1] - 4), (tb[0] - d * (11 + tsw * .3), tb[1] - 8 + tsw), (tb[0] - d * (14 + tsw * .6), tb[1] - 6 + tsw * 1.5)]
            if lie:
                tpts = [tb, (tb[0] - d * 8, AY - 3), (tb[0] - d * 2, AY - 1)]
            limb(S, tpts, 4.2, 2.4, coat)
        if kind == 'deer':
            S.put(body & (y > by + bh * .36), 'cream', 3)
            S.put(ellipse(x, y, cx - d * L * .46, by - bh * .12, 4, 6) & body, 'cream', 5)
            limb(S, [tb, (tb[0] - d * 4, tb[1] - 2 + tsw * .2)], 5, 4, coat)
        if sp['udder'] and not lie:
            part(S, ellipse(x, y, cx - d * L * .16, by + bh * .5, 6.5, 4.2), sp['snout'], 3)
        if not lie:
            for k in near:
                draw_leg(k, 0, ~body | (y > by + bh * .3))
        else:
            # lying down: the forepaws out in front along the ground, the near hind leg folded against the haunch
            limb(S, [(cx + d * L * .28, AY - bh * .25), (cx + d * (L * .55 + 6), AY - 3)], sp['legw'] * 1.2, sp['legw'], coat)
            part(S, ellipse(x, y, cx + d * (L * .55 + 8), AY - 2.5, sp['legw'] * .8, 2.4), 'dogtan', 3)
            part(S, ellipse(x, y, cx - d * L * .26, by + bh * .05, bh * .42, bh * .4), coat, 3)
            part(S, ellipse(x, y, cx - d * L * .05, AY - 2.5, sp['legw'] * .9, 2.4), 'dogtan', 3)
        # the head: big (style 2 leans chibi), lit top left
        hrx, hry = sp['head']
        mz_x = hcx + d * hrx * .85
        mz_y = hcy + hry * (.4 if pose != 'graze' else .62)
        head = ellipse(x, y, hcx, hcy, hrx, hry)
        muz = ellipse(x, y, mz_x, mz_y, sp['muzzle'][0], sp['muzzle'][1])
        vol(S, head | muz, hcx, hcy, hrx * 1.4, hry * 1.25, coat, .16)
        if kind == 'cow':
            if patch:
                pz = (vnoise(sp['W'], sp['H'], 7, seed + 11, wrap=False) > .62) & head & ~muz
                S.put(pz, patch, 3)
            part(S, muz, sp['snout'], np.where(y < mz_y - 1, 4, 3))
            S.put(ellipse(x, y, mz_x + d * 3.5, mz_y, 1.3, 1.5), sp['snout'], 1)
        elif kind == 'dog':
            part(S, muz, 'doggrey', np.where(y < mz_y, 4, 3))                       # the grey muzzle: an old dog
            S.put(ellipse(x, y, mz_x + d * sp['muzzle'][0] * .75, mz_y - 1.5, 2.2, 1.8), 'hoof', 1)
            S.put(ellipse(x, y, hcx + d * hrx * .25, hcy - hry * .55, 2.2, 1.4), 'doggrey', 3)   # a grey brow
        else:
            S.put(ellipse(x, y, mz_x + d * sp['muzzle'][0] * .7, mz_y - .5, 1.8, 1.5), 'hoof', 1)
        ex_, ey_ = hcx + d * hrx * .25, hcy - hry * .2
        if lie and kind == 'dog':
            S.put((np.abs(y - ey_) < .7) & (np.abs(x - ex_) < 2.4), 'hoof', 1)
        else:
            S.put(ellipse(x, y, ex_, ey_, 1.9, 2.2), 'eye', 1)
            S.px(int(ex_ - .5), int(ey_ - 1.2), 'eye', 5)
        ew, el = sp['ear']
        outside = ~(head | muz)
        for far_ in (True, False):
            sgn = -1 if far_ else 1
            if kind == 'dog':
                ep = [(hcx - d * hrx * .35 + sgn * 2, hcy - hry * .65), (hcx - d * hrx * .85 + sgn * 2, hcy - hry * .05 + (1.5 * math.sin(2 * math.pi * t) if walking else 0))]
                limb(S, ep, ew * 1.2, ew * .9, coat, dark=1 if far_ else 0)
            elif kind == 'deer' or pose == 'alert':
                ep = [(hcx - d * hrx * .3 + sgn * 2, hcy - hry * .6), (hcx - d * (hrx * .5 + el * .3) + sgn * 3, hcy - hry - el * .8)]
                limb(S, ep, ew, ew * .55, coat, dark=1 if far_ else 0, clip=outside | (y < hcy - hry * .3))
            else:
                ep = [(hcx - d * hrx * .45, hcy - hry * .45 + sgn * 2.5), (hcx - d * (hrx * .55 + el), hcy - hry * .4 + sgn * 3)]
                limb(S, ep, ew, ew * .6, coat, dark=1 if far_ else 0, clip=outside)
            if sp['horn'] and not far_:
                limb(S, [(hcx - d * hrx * .05, hcy - hry * .75), (hcx + d * 1, hcy - hry - 4), (hcx + d * 4, hcy - hry - 6)], 3.4, 1.8, sp['horn'], clip=outside)
        if sp.get('kind') == 'dog' and not lie:
            limb(S, [(n0[0] + d * nx_ * .55, n0[1] + ny_ * .55 - 5), (n0[0] + d * nx_ * .45, n0[1] + ny_ * .55 + 5)], 3.4, 3.4, 'collar')
    else:
        front = facing == 'S'
        bw = bh * 1.2
        cx = AX + (math.sin(2 * math.pi * t) * .8 if walking else 0)
        by = AY - leg - bh * .45 + bob
        if lie:
            by = AY - bh * .4
        shadow(S, AX + 2, AY + 1, bw * .8, 5)
        # seen from the front or back at the game's slant, the back shows: the body reaches up beyond the near end
        bry = bh * .52 + L * .16
        bcy = by - L * .12

        def pair(yb, xs, dark, ph, clip_):
            for i_, lx in enumerate(xs):
                fo, lift = gait(t + ph[i_]) if walking else (0, 0)
                fy_ = AY - lift * sp['lift']
                kx = lx + (i_ - .5) * .6
                limb(S, [(lx, yb), (kx, (yb + fy_) / 2 - lift * 2), (lx, fy_ - sp['legw'] * .42)], sp['legw'] * 1.3, sp['legw'] * .82, coat, dark=dark, clip=clip_)
                part(S, ellipse(x, y, lx, fy_ - 1.6, sp['legw'] * .55, 2.1), sp['hoof'] if kind != 'dog' else 'dogtan', 3 - dark)
        body = ellipse(x, y, cx, bcy, bw * .55, bry)
        if lie:
            body = ellipse(x, y, cx, by, bw * .64, bh * .55)
        if not lie:
            if front:
                pair(by, [cx - bw * .27, cx + bw * .27], 1, [0, .5], None)
            else:
                pair(by - bh * .15, [cx - bw * .25, cx + bw * .25], 1, [.25, .75], None)
        vol(S, body, cx - bw * .1, bcy - bry * .2, bw * .7, bry * 1.1, coat, .14)
        if patch and kind == 'cow':
            pz = (vnoise(sp['W'], sp['H'], 9, seed + (7 if front else 9), wrap=False) > .58) & body
            n2, _ = ell_normal(x, y, cx - bw * .1, bcy - bry * .3, bw * .7, bry)
            S.put(pz, patch, np.clip(step_of(bright(n2) + .14), 1, 5))
        if kind == 'dog':
            S.st[body & (y < bcy) & (S.mat == S.mid(coat))] = np.maximum(1, S.st[body & (y < bcy) & (S.mat == S.mid(coat))] - 1)
        if not lie:
            nb = ~body | (y > by + bh * .15)
            if front:
                pair(by + bh * .25, [cx - bw * .3, cx + bw * .3], 0, [.25, .75], nb)
            else:
                pair(by + bh * .25, [cx - bw * .3, cx + bw * .3], 0, [0, .5], nb)
        if not front:
            tsw = math.sin(2 * math.pi * (t - .25)) * 3 if walking else math.sin(2 * math.pi * t) * 1.5
            ty0 = bcy + bry * .55
            if kind == 'dog':
                limb(S, [(cx, ty0 - 4), (cx + tsw, ty0 - 14), (cx + tsw * 1.6, ty0 - 20)], 4.4, 2.6, coat)
            elif kind == 'deer':
                part(S, ellipse(x, y, cx, ty0 - 2, 7, 8), 'cream', 5)
                limb(S, [(cx, ty0 - 9), (cx, ty0 - 3)], 5, 4, coat)
            else:
                limb(S, [(cx, ty0 - 5), (cx + tsw * .5, ty0 + 6), (cx + tsw, ty0 + 14)], 3.2, 2.2, coat)
                part(S, ellipse(x, y, cx + tsw, ty0 + 16, 2.6, 3.6), patch or 'cowblack', 2)
            if sp['udder'] and not lie:
                part(S, ellipse(x, y, cx, by + bh * .55, 6, 3.6) & ~body, sp['snout'], 3)
        hrx, hry = sp['head']
        nod = math.sin(2 * math.pi * t * 2) * 1.0 if walking else 0
        if front:
            hcy = by + bh * .05 + nod + (bh * .5 if pose == 'graze' else 0) - (6 if pose == 'alert' else 0)
        else:
            hcy = bcy - bry * .95 + nod + (bh * .2 if pose == 'graze' else 0) - (6 if pose == 'alert' else 0)
        if lie:
            hcy = AY - hry * (1.1 if front else 2.4)
        hcx = cx
        ew, el = sp['ear']
        if front:
            head = ellipse(x, y, hcx, hcy, hrx * 1.02, hry * 1.05)
            mz_y = hcy + hry * .7
            muz = ellipse(x, y, hcx, mz_y, sp['muzzle'][1] * 1.5, sp['muzzle'][1] * 1.1)
            # ears out to the sides, behind the head
            for sgn in (-1, 1):
                if kind == 'dog':
                    ep = [(hcx + sgn * hrx * .6, hcy - hry * .6), (hcx + sgn * (hrx + 2.5), hcy + 2)]
                    limb(S, ep, ew * 1.2, ew * .9, coat)
                elif kind == 'deer' or pose == 'alert':
                    limb(S, [(hcx + sgn * hrx * .5, hcy - hry * .6), (hcx + sgn * (hrx * .6 + el * .5), hcy - hry - el * .6)], ew, ew * .55, coat)
                else:
                    limb(S, [(hcx + sgn * hrx * .7, hcy - hry * .35), (hcx + sgn * (hrx + el * .9), hcy - hry * .25)], ew, ew * .6, coat)
                if sp['horn']:
                    limb(S, [(hcx + sgn * hrx * .4, hcy - hry * .75), (hcx + sgn * (hrx * .5 + 3), hcy - hry - 4), (hcx + sgn * (hrx * .5 + 1), hcy - hry - 8)], 3.4, 1.8, sp['horn'])
            vol(S, head | muz, hcx, hcy, hrx * 1.3, hry * 1.3, coat, .16)
            if kind == 'cow':
                if patch:
                    S.put((vnoise(sp['W'], sp['H'], 7, seed + 13, wrap=False) > .62) & head & ~muz, patch, 3)
                part(S, muz, sp['snout'], np.where(y < mz_y - 1, 4, 3))
                for sx_ in (-2.8, 2.8):
                    S.put(ellipse(x, y, hcx + sx_, mz_y + 1, 1.2, 1.4), sp['snout'], 1)
            elif kind == 'dog':
                part(S, muz, 'doggrey', np.where(y < mz_y, 4, 3))
                S.put(ellipse(x, y, hcx, mz_y - 1.5, 2.4, 1.8), 'hoof', 1)
            else:
                S.put(ellipse(x, y, hcx, mz_y + 1, 2, 1.5), 'hoof', 1)
            for ex_ in (-hrx * .45, hrx * .45):
                if lie and kind == 'dog':
                    S.put((np.abs(y - (hcy - hry * .1)) < .7) & (np.abs(x - (hcx + ex_)) < 2), 'hoof', 1)
                else:
                    S.put(ellipse(x, y, hcx + ex_, hcy - hry * .1, 1.7, 2.0), 'eye', 1)
                    S.px(int(hcx + ex_ - .5), int(hcy - hry * .1 - 1), 'eye', 5)
            if kind == 'dog' and not lie:
                limb(S, [(hcx - hrx * .8, hcy + hry * 1.15), (hcx + hrx * .8, hcy + hry * 1.15)], 3.2, 3.2, 'collar')
        else:
            # from behind: the head beyond the shoulders, only the poll, the ears and the horns over the back
            head = ellipse(x, y, hcx, hcy, hrx, hry)
            for sgn in (-1, 1):
                if kind == 'dog':
                    limb(S, [(hcx + sgn * hrx * .6, hcy - hry * .5), (hcx + sgn * (hrx + 2), hcy + 3)], ew * 1.2, ew * .9, coat)
                elif kind == 'deer' or pose == 'alert':
                    limb(S, [(hcx + sgn * hrx * .5, hcy - hry * .5), (hcx + sgn * (hrx * .6 + el * .5), hcy - hry - el * .6)], ew, ew * .55, coat)
                else:
                    limb(S, [(hcx + sgn * hrx * .7, hcy - hry * .2), (hcx + sgn * (hrx + el * .9), hcy - hry * .1)], ew, ew * .6, coat)
                if sp['horn']:
                    limb(S, [(hcx + sgn * hrx * .4, hcy - hry * .6), (hcx + sgn * (hrx * .5 + 3), hcy - hry - 4), (hcx + sgn * (hrx * .5 + 1), hcy - hry - 8)], 3.4, 1.8, sp['horn'])
            vol(S, head & ~body, hcx, hcy, hrx * 1.3, hry * 1.2, coat, .1)
    return finish(S)


# ================================================================ the hens: two legs, the head-bob
def hen(facing='E', t=0.0, clip='walk', seed=0, peck=False):
    """a hen (today's 16x16 -> 44x44 at 2x): a round lit body, the wing folded on it, the tail feathers up, the comb and
    wattle red, yellow legs. Walking, the head holds still in space while the body passes under it, then thrusts forward
    (a bird keeps its eyes steady); the body sways on the planted leg"""
    rng = np.random.RandomState(seed)
    S = Sprite(44, 44)
    x, y = S.grid()
    AX, AY = 22, 40
    coat = shifted_ramp('henwhite' if seed % 2 else 'henbrown', seed + 3, hue=5, val=.05, sat=.05)
    walking = clip == 'walk'
    shadow(S, AX + 1, AY + .5, 10, 2.6)
    f = (2 * t) % 1
    bob = -abs(math.sin(2 * math.pi * t * 2)) * .8 if walking else 0
    if walking:
        hoff = 3 - 6 * (f / .7) if f < .7 else -3 + 6 * ((f - .7) / .3)
    else:
        hoff = 0
    if facing in ('E', 'W'):
        d = 1 if facing == 'E' else -1
        by = AY - 11 + bob
        for (k, ph) in ((0, 0.0), (1, .5)):
            fo, lift = gait(t + ph) if walking else (.3 if k else -.2, 0)
            hx_ = AX - d * 1 + (k - .5) * 1.5
            fx_ = hx_ + d * fo * 3.5
            fy_ = AY - lift * 3
            kx_, ky_ = ik(hx_, by + 5, fx_, fy_ - 1, 4, 4.5, -d)
            limb(S, [(hx_, by + 5), (kx_, ky_), (fx_, fy_ - 1)], 2.2, 1.6, 'beak', dark=1 if k == 0 else 0)
            for toe in (-1, 0, 1):
                limb(S, [(fx_, fy_ - .5), (fx_ + d * 3 + toe * 1.2 - (1.5 if toe < 0 else 0) * d, fy_ + .3)], 1.3, 1.0, 'beak', dark=1 if k == 0 else 0)
        # the tail, up and back
        for (a_, ln) in ((-.6, 9), (-.9, 10), (-1.2, 8)):
            limb(S, [(AX - d * 6, by - 2), (AX - d * (6 + math.cos(a_) * ln * .5), by - 2 + math.sin(a_) * ln * .9)], 5, 2.5, coat, dark=1)
        body = ellipse(x, y, AX, by, 10, 8)
        vol(S, body, AX, by, 10, 8, coat, .16)
        wing = ellipse(x, y, AX - d * 1.5, by + 1, 6.5, 4.5, rot=-d * .25)
        part(S, wing, coat, np.where(y > by + 3, 2, 3))
        S.put(wing & (np.abs(y - (by + 1.5)) < .6), coat, 2)
        # the head: on a short neck, the bob
        hx_, hy_ = AX + d * 7 + d * hoff, by - 8 + bob * .5
        if peck:
            hx_, hy_ = AX + d * 11, AY - 4
        limb(S, [(AX + d * 5, by - 3), (hx_, hy_ + 2)], 6.5, 5, coat)
        head = ellipse(x, y, hx_, hy_, 4.4, 4.2)
        vol(S, head, hx_, hy_, 4.4, 4.2, coat, .18)
        part(S, poly(x, y, [(hx_ + d * 3.5, hy_ - 1), (hx_ + d * 7.5, hy_ + .5), (hx_ + d * 3.5, hy_ + 1.8)]), 'beak', 4)
        for k in range(3):                       # the comb: three rounded points
            part(S, ellipse(x, y, hx_ - d * 1.5 + d * k * 1.8, hy_ - 4.2 - (k == 1) * .6, 1.4, 2.0), 'comb', 4)
        part(S, ellipse(x, y, hx_ + d * 3, hy_ + 3.2, 1.2, 2), 'comb', 3)          # the wattle
        S.put(ellipse(x, y, hx_ + d * 1, hy_ - .8, 1, 1.1), 'eye', 1)
    else:
        front = facing == 'S'
        sway = math.sin(2 * math.pi * t) * 1.0 if walking else 0
        by = AY - 11 + bob
        cx = AX + sway
        for (k, ph) in ((0, 0.0), (1, .5)):
            fo, lift = gait(t + ph) if walking else (0, 0)
            lx = cx + (k - .5) * 6
            limb(S, [(lx, by + 5), (lx, AY - 1 - lift * 3)], 2.2, 1.6, 'beak')
            limb(S, [(lx - 2, AY - lift * 3), (lx + 2, AY - lift * 3)], 1.4, 1.2, 'beak')
        if not front:
            for (dx_, ln) in ((-3, 10), (0, 12), (3, 10)):
                limb(S, [(cx + dx_ * .5, by - 1), (cx + dx_, by - ln)], 5, 3, coat, dark=1)
        body = ellipse(x, y, cx, by, 9, 8.5)
        vol(S, body, cx, by, 9, 8.5, coat, .16)
        hy_ = by - 8 + (hoff * .3 if walking else 0)
        head = ellipse(x, y, cx, hy_, 4.6, 4.4)
        for k in range(3):
            part(S, ellipse(x, y, cx - 1.8 + k * 1.8, hy_ - 4.6 - (k == 1) * .6, 1.3, 2.0), 'comb', 4)
        vol(S, head, cx, hy_, 4.6, 4.4, coat, .18)
        if front:
            part(S, poly(x, y, [(cx - 1.8, hy_ + .5), (cx + 1.8, hy_ + .5), (cx, hy_ + 4)]), 'beak', 4)
            part(S, ellipse(x, y, cx, hy_ + 4.8, 1.3, 1.8), 'comb', 3)
            for ex_ in (-2.3, 2.3):
                S.put(ellipse(x, y, cx + ex_, hy_ - .8, .9, 1.0), 'eye', 1)
    return finish(S)


# ================================================================ rabbits: sit, hop
def rabbit(facing='E', t=0.0, clip='sit', seed=0):
    """a wild rabbit (today's 20x20 -> 48x44): sitting as a loaf with its ears up and the white scut, or hopping: the hind
    legs push off together, the body stretches, the forelegs reach and land first, the body gathers again"""
    S = Sprite(48, 44)
    x, y = S.grid()
    AX, AY = 24, 40
    fur = shifted_ramp('fur', seed + 5, hue=4, val=.05, sat=.05)
    hop = clip == 'hop'
    ph = t % 1
    air = math.sin(math.pi * min(1, ph / .6)) if (hop and ph < .6) else 0
    stretch = (math.sin(math.pi * min(1, ph / .6)) if hop and ph < .6 else 0)
    shadow(S, AX + 1, AY + .5, 9 - air * 2, 2.6)
    lift = air * 8
    if facing in ('E', 'W'):
        d = 1 if facing == 'E' else -1
        by = AY - 8 - lift
        blen = 10 + stretch * 4
        # hind legs: folded under when sitting; trailing straight back in the push and the flight
        if hop and stretch > .2:
            limb(S, [(AX - d * 5, by + 3), (AX - d * (11 + stretch * 3), by + 6 + stretch * 2)], 4.5, 2.5, fur, dark=1)
        else:
            part(S, ellipse(x, y, AX - d * 4, AY - 3, 6, 3.4), fur, 3)
        body = ellipse(x, y, AX - d * 1, by, blen, 7.5 - stretch * 1.5, rot=-d * stretch * .15)
        vol(S, body, AX - d * 1, by, blen, 7, fur, .16)
        part(S, ellipse(x, y, AX - d * (blen - 1), by - 2, 2.8, 2.6), 'cream', 5)                 # the white scut
        # forelegs
        fl = [(AX + d * 5, by + 4), (AX + d * (7 + stretch * 5), AY - 1 - lift * (1 - stretch) * .5)]
        limb(S, fl, 2.6, 2.0, fur)
        hx_, hy_ = AX + d * (blen * .7 + 2), by - 4 - (1 - stretch) * 1
        head = ellipse(x, y, hx_, hy_, 5.2, 4.6)
        vol(S, head, hx_, hy_, 5.2, 4.6, fur, .16)
        S.put(ellipse(x, y, hx_ + d * 1.5, hy_ - 1, 1.2, 1.3), 'eye', 1)
        S.px(int(hx_ + d * 1.5 - .5), int(hy_ - 2), 'eye', 5)
        S.put(ellipse(x, y, hx_ + d * 4.6, hy_ + .8, .9, .9), 'snout', 3)
        for k in (0, 1):                                       # the ears, back when it runs
            back = stretch * .9
            ea = -math.pi / 2 - d * (.25 + back) + (k - .5) * .2
            limb(S, [(hx_ - d * 1 + (k - .5) * 1.5, hy_ - 3), (hx_ - d * 1 + math.cos(ea) * 10, hy_ - 3 + math.sin(ea) * 10)], 3.2, 2.2, fur, dark=1 - k)
    else:
        front = facing == 'S'
        by = AY - 8 - lift
        body = ellipse(x, y, AX, by, 8, 8)
        vol(S, body, AX, by, 8, 8, fur, .16)
        if not front:
            part(S, ellipse(x, y, AX, by + 3, 3, 2.8), 'cream', 5)
        hy_ = by - 8
        for k in (-1, 1):
            limb(S, [(AX + k * 2, hy_ - 2), (AX + k * 3.5, hy_ - 13)], 3.4, 2.2, fur)
            if front:
                S.put(ellipse(x, y, AX + k * 3.2, hy_ - 8, .8, 3), 'snout', 3)
        head = ellipse(x, y, AX, hy_, 5.4, 4.8)
        vol(S, head, AX, hy_, 5.4, 4.8, fur, .16)
        if front:
            for ex_ in (-2.4, 2.4):
                S.put(ellipse(x, y, AX + ex_, hy_ - .5, 1.1, 1.2), 'eye', 1)
            S.put(ellipse(x, y, AX, hy_ + 2.2, .9, .8), 'snout', 3)
            part(S, ellipse(x, y, AX - 3, AY - 2, 2.2, 1.6) | ellipse(x, y, AX + 3, AY - 2, 2.2, 1.6), fur, 4)
    return finish(S)


# ================================================================ crows: perched, hopping, flying
def crow(pose='perch', t=0.0, facing='E', seed=0):
    """a crow, side on: perched (hunched), hopping (both feet off together), or flying: the wings beat through up,
    level and down, the primaries spread like fingers on the downstroke, the tail fanned; a cold blue sheen on the back"""
    S = Sprite(72, 56)
    x, y = S.grid()
    d = 1 if facing == 'E' else -1
    AX, AY = 36, 50
    fl = 'feather'
    if pose == 'fly':
        cy = 26 + math.sin(2 * math.pi * t) * 2
        body = ellipse(x, y, AX, cy, 11, 5.5)
        tail = poly(x, y, [(AX - d * 9, cy - 1), (AX - d * 20, cy - 4), (AX - d * 21, cy + 4), (AX - d * 9, cy + 2)])
        part(S, tail, fl, 2)
        wang = math.sin(2 * math.pi * t) * 1.05            # the beat: up (+) to down (-)
        for far_ in (True, False):
            sgn = -1 if far_ else 1
            root = (AX + d * 1, cy - 2)
            tipy = cy - 2 - math.sin(wang) * 20 * (1 if not far_ else .8)
            tipx = AX - d * 4 + sgn * 2
            elb = (AX + d * 2, cy - 2 - math.sin(wang) * 10)
            wing = poly(x, y, [root, elb, (tipx - d * 6, tipy), (tipx - d * 12, tipy + 3), (AX - d * 6, cy + 1)])
            part(S, wing, fl, 2 if far_ else 3)
            if wang < 0 and not far_:                       # fingered primaries on the downstroke
                for k in range(4):
                    S.put((np.abs(x - (tipx - d * (5 + k * 2.2))) < .6) & (np.abs(y - (tipy + 1 + k * .6)) < 2.5), fl, 0)
        vol(S, body, AX, cy, 11, 5.5, fl, .2)
        S.put(body & (y < cy - 2), fl, 4)                  # the cold sheen on the back
        head = ellipse(x, y, AX + d * 11, cy - 1, 4.5, 4)
        vol(S, head, AX + d * 11, cy - 1, 4.5, 4, fl, .2)
        part(S, poly(x, y, [(AX + d * 14, cy - 2), (AX + d * 21, cy), (AX + d * 14, cy + 1.5)]), 'iron', 4)
        S.px(int(AX + d * 12), int(cy - 2), 'linen', 5)
        return finish(S)
    hop = pose == 'hop'
    lift = math.sin(math.pi * (t % 1)) * 6 if hop else 0
    cy = AY - 14 - lift
    shadow(S, AX, AY + .5, 8 - lift * .4, 2.2)
    for k in (0, 1):
        lx = AX - d * 1 + (k - .5) * 3
        limb(S, [(lx, cy + 6), (lx + d * (2 if hop and lift > 2 else 0), AY - 1 - lift)], 1.6, 1.4, 'iron', dark=1 - k)
        limb(S, [(lx - d * 2, AY - lift), (lx + d * 3, AY - lift)], 1.3, 1.2, 'iron', dark=1 - k)
    tail = poly(x, y, [(AX - d * 7, cy + 1), (AX - d * 19, cy + 9), (AX - d * 18, cy + 12), (AX - d * 6, cy + 5)])
    part(S, tail, fl, 2)
    hunch = pose == 'perch'
    body = ellipse(x, y, AX, cy, 11, 8 if hunch else 7, rot=-d * .3)
    vol(S, body, AX, cy, 11, 8, fl, .2)
    S.put(body & (y < cy - 3) & (S.mat == S.mid(fl)), fl, 4)
    wing = ellipse(x, y, AX - d * 2, cy + 1, 8, 4.8, rot=-d * .35)
    part(S, wing, fl, 2)
    hx_, hy_ = AX + d * 9, cy - (5 if hunch else 8)
    head = ellipse(x, y, hx_, hy_, 5, 4.6)
    vol(S, head, hx_, hy_, 5, 4.6, fl, .2)
    part(S, poly(x, y, [(hx_ + d * 3.5, hy_ - 2), (hx_ + d * 11, hy_ + .5), (hx_ + d * 3.5, hy_ + 2)]), 'iron', 4)
    S.px(int(hx_ + d * 1.5), int(hy_ - 1.5), 'linen', 5)
    return finish(S)


# ================================================================ the heron
def heron(pose='stand', facing='E', t=0.0, seed=0):
    """a grey heron, side on: standing in the shallows (the neck folded into an S, the head on the shoulders), stepping
    (one leg lifted, the foot curled, set down slowly), or striking (the neck shot out straight, the dagger bill down)"""
    S = Sprite(84, 112)
    x, y = S.grid()
    d = 1 if facing == 'E' else -1
    AX, AY = 42, 106
    hm = 'heron'
    shadow(S, AX, AY + .5, 10, 2.4)
    step = pose == 'step'
    by = AY - 46
    for (k, lift) in ((0, 0), (1, 10 * math.sin(math.pi * (t % 1)) if step else 0)):
        hx_ = AX - d * 1 + (k - .5) * 2
        fx_ = hx_ + (d * 6 * math.sin(math.pi * (t % 1)) if (step and k) else 0)
        kx_, ky_ = ik(hx_, by + 8, fx_, AY - 1 - lift, 20, 20, -d)
        limb(S, [(hx_, by + 8), (kx_, ky_), (fx_, AY - 1 - lift)], 2.4, 1.8, 'hoof', dark=1 - k)
        if lift > 2:
            limb(S, [(fx_, AY - 1 - lift), (fx_ - d * 3, AY + 2 - lift)], 1.6, 1.2, 'hoof')
        else:
            limb(S, [(fx_ - d * 3, AY - .5), (fx_ + d * 5, AY - .5)], 1.6, 1.2, 'hoof', dark=1 - k)
    body = ellipse(x, y, AX, by, 15, 9, rot=-d * .35)
    tail = poly(x, y, [(AX - d * 10, by + 2), (AX - d * 20, by + 10), (AX - d * 12, by + 8)])
    part(S, tail, hm, 2)
    vol(S, body, AX, by, 15, 9, hm, .18)
    part(S, ellipse(x, y, AX - d * 3, by + 1, 11, 5.5, rot=-d * .35), hm, 2)                  # the folded wing, darker
    S.put(ellipse(x, y, AX - d * 6, by + 3, 6, 2.5, rot=-d * .35), 'cowblack', 2)              # the dark flight feathers
    if pose == 'strike':
        neck = [(AX + d * 10, by - 6), (AX + d * 22, by - 4), (AX + d * 30, by + 2)]
        hx_, hy_ = AX + d * 32, by + 4
        bill = [(hx_ + d * 3, hy_ - 1), (hx_ + d * 16, hy_ + 10), (hx_ + d * 2, hy_ + 3)]
    else:
        neck = [(AX + d * 9, by - 7), (AX + d * 4, by - 16), (AX + d * 10, by - 24), (AX + d * 8, by - 30)]
        hx_, hy_ = AX + d * 9, by - 33
        bill = [(hx_ + d * 3, hy_ - 1.5), (hx_ + d * 17, hy_ + 1), (hx_ + d * 3, hy_ + 2)]
    limb(S, neck, 5.5, 4.2, hm)
    S.put((np.abs(x - (AX + d * 7)) < .8) & (y > by - 24) & (y < by - 8) & (S.mat == S.mid(hm)), 'cowblack', 2)   # the streak down the neck
    head = ellipse(x, y, hx_, hy_, 4.6, 4)
    vol(S, head, hx_, hy_, 4.6, 4, 'linen', .2)
    limb(S, [(hx_ - d * 2, hy_ - 2), (hx_ - d * 10, hy_ - 3)], 2.2, 1, 'cowblack')                # the crest
    part(S, poly(x, y, bill), 'beak', 4)
    S.put(ellipse(x, y, hx_ + d * 1.5, hy_ - 1, 1, 1), 'eye', 1)
    return finish(S)


# ================================================================ a frog, a fish
def frog(pose='sit', facing='E', seed=0):
    """a frog: sitting (the hind legs folded in a Z, the throat puffed) or leaping (the hind legs out straight)"""
    S = Sprite(48, 36)
    x, y = S.grid()
    d = 1 if facing == 'E' else -1
    AX, AY = 24, 32
    fm = shifted_ramp('frog', seed + 9, hue=6, val=.06, sat=.06)
    leap = pose == 'leap'
    lift = 7 if leap else 0
    shadow(S, AX, AY + .5, 8, 2.2)
    cy = AY - 6 - lift
    if leap:
        limb(S, [(AX - d * 4, cy + 1), (AX - d * 12, cy + 4), (AX - d * 19, cy + 6)], 3.6, 2.2, fm, dark=1)
        limb(S, [(AX + d * 5, cy + 2), (AX + d * 11, cy + 5)], 2.4, 1.8, fm)
    else:
        part(S, ellipse(x, y, AX - d * 4, AY - 3, 5.5, 3.2), fm, 3)                 # the folded haunch
        limb(S, [(AX - d * 1, AY - 1), (AX - d * 8, AY - .5)], 2.0, 1.8, fm, dark=1)
        limb(S, [(AX + d * 5, cy + 2), (AX + d * 6, AY - .5)], 2.2, 1.8, fm)
    body = ellipse(x, y, AX, cy, 9, 5.5, rot=-d * (.2 if not leap else .05))
    vol(S, body, AX, cy, 9, 5.5, fm, .18)
    for k in range(3):                                # dark spots on the back
        S.put(ellipse(x, y, AX - d * (4 - k * 3), cy - 2 + (k % 2), 1.3, 1) & body, fm, 2)
    ex_, ey_ = AX + d * 5, cy - 4
    part(S, ellipse(x, y, ex_, ey_, 2.4, 2.2), fm, 4)
    S.put(ellipse(x, y, ex_ + d * .5, ey_, 1.2, 1.2), 'eye', 1)
    S.px(int(ex_), int(ey_ - 1), 'eye', 5)
    if not leap:
        part(S, ellipse(x, y, AX + d * 6, cy + 3, 3.2, 2.2), 'cream', 3)            # the throat
    return finish(S)


def fish_jump(t=0.0, seed=0):
    """a fish leaping clear of the pond: up out of its ring, arched at the top, back in head first; the water it throws
    off as a few drops, the rings spreading where it went in"""
    S = Sprite(80, 64)
    x, y = S.grid()
    WY = 54
    fm = shifted_ramp('fishsc', seed + 11, hue=6, val=.05, sat=.05)
    p = t % 1
    if p < .8:
        q = p / .8
        fx_, fy_ = 22 + q * 36, WY - math.sin(math.pi * q) * 30
        ang = -math.cos(math.pi * q) * .9
        L = 19
        rot = -ang
        body = ellipse(x, y, fx_, fy_, L * .55, 4.8, rot=rot)
        tail = poly(x, y, [(fx_ - math.cos(rot) * L * .5, fy_ - math.sin(rot) * L * .5), (fx_ - math.cos(rot) * L * .95 - math.sin(rot) * 4, fy_ - math.sin(rot) * L * .95 + math.cos(rot) * 4),
                           (fx_ - math.cos(rot) * L * .95 + math.sin(rot) * 4, fy_ - math.sin(rot) * L * .95 - math.cos(rot) * 4)])
        part(S, tail, fm, 2)
        vol(S, body, fx_, fy_, L * .55, 4.8, fm, .2)
        S.put(body & (y > fy_ + .5), fm, 2)
        S.px(int(fx_ + math.cos(rot) * 4), int(fy_ + math.sin(rot) * 4 - 1), 'eye', 1)
        for k in range(3):                           # drops thrown off
            dx_ = fx_ - math.cos(rot) * (10 + k * 4)
            dy_ = fy_ + 2 + k * 2
            part(S, ellipse(x, y, dx_, dy_, 1, 1.2), 'water', 5)
    # the rings: where it left the water and where it went back in
    for (rx_, age) in ((22, p), (58, max(0, p - .8))):
        if age <= 0 and rx_ == 58:
            continue
        r_ = 3 + age * 14
        ring = (np.abs(np.hypot((x - rx_) / 1.0, (y - WY) / .35) - r_) < .8)
        S.put(ring, 'water', 5 if age < .4 else 4)
    return S


# ================================================================ THE HOLLOW: the same creature, the same look, at 2x
HW, HH, HAX, HAY = 192, 352, 96, 342           # today's 96x176 frame, anchor 48,171, doubled


def pumpkin_head(S, cx, cy, rx, ry, facing, night, seed=0, tilt=0.0):
    """its head: a pumpkin lit as a ball (top left), its ribs as grooves bowing with the form, the stem curled; the carved
    face (two triangle eyes, a nose, a ragged grin) lit from inside, the carved edge showing its thickness on the lower
    right. Facing S the face; E/W the face turned to the side; N only the back and the stem"""
    x, y = S.grid()
    head = ellipse(x, y, cx, cy, rx, ry)
    n, _ = ell_normal(x, y, cx - rx * .15, cy - ry * .2, rx * 1.1, ry * 1.1)
    part(S, head, 'hpump', np.clip(step_of(bright(n) + .1), 1, 5))
    off = 0 if facing in ('S', 'N') else (.35 if facing == 'E' else -.35)
    for g in (-.62, -.25, .12, .5, .82):
        gx = g + off
        if abs(gx) > .95:
            continue
        xs = cx + gx * rx * np.sqrt(np.clip(1 - ((y - cy) / ry) ** 2, 0, 1))
        S.st[head & (np.abs(x - xs) < .8) & (np.abs(y - cy) < ry - 2)] = 1
    # the stem
    limb(S, [(cx + 1, cy - ry + 3), (cx + 3, cy - ry - 6), (cx + 9, cy - ry - 9)], 6, 3, 'stick')
    if facing == 'N':
        return head
    lit = 5 if night else 4
    fx = cx + off * rx * 1.4
    faces = []
    if facing == 'S':
        eyes = [(cx - rx * .38, cy - ry * .2), (cx + rx * .38, cy - ry * .2)]
    else:
        d = 1 if facing == 'E' else -1
        eyes = [(cx + d * rx * .55, cy - ry * .2)]
    for (ex_, ey_) in eyes:
        faces.append(poly(x, y, [(ex_ - 6, ey_ + 5), (ex_ + 6, ey_ + 5), (ex_ + tilt * 6, ey_ - 7)]))
    if facing == 'S':
        faces.append(poly(x, y, [(cx - 3, cy + 4), (cx + 3, cy + 4), (cx, cy - 1)]))           # the nose
        gx0, gx1 = cx - rx * .62, cx + rx * .62
    else:
        gx0, gx1 = (cx + rx * .1, cx + rx * .85) if facing == 'E' else (cx - rx * .85, cx - rx * .1)
    gy = cy + ry * .38
    xs_ = np.linspace(gx0, gx1, 9)
    top = [(xx, gy - 3 - (4 if i % 2 else 0) * (1 if 0 < i < 8 else 0)) for i, xx in enumerate(xs_)]
    bot = [(xx, gy + 6 - (3 if i % 2 == 0 and 0 < i < 8 else 0) + 3 * math.sin((i / 8) * math.pi)) for i, xx in enumerate(xs_)][::-1]
    faces.append(poly(x, y, top + bot))
    for fm in faces:
        fm &= head
        S.put(fm, 'glow', np.where(y < cy, lit, lit - 1))
        rim = fm & ~nd.binary_erosion(fm) 
        lower = rim & (((x - cx) * .5 + (y - cy)) > 0)
        S.put(lower, 'hpump', 1)                       # the cut's thickness, lower right
    return head


def hollow(facing='S', t=0.0, clip='idle', night=False, seed=0):
    S = Sprite(HW, HH)
    x, y = S.grid()
    AX, AY = HAX, HAY
    walking = clip == 'walk'
    bob = -2 * abs(math.cos(2 * math.pi * t)) if walking else -1.0 * math.sin(2 * math.pi * t)
    sway = math.sin(2 * math.pi * t) * (3 if walking else 1.2)
    shadow(S, AX + 4, AY + 1, 34, 6, a=.5)
    side = facing in ('E', 'W')
    d = 1 if facing in ('E', 'S') else -1
    hip_y = 246 + bob
    sh_y = 104 + bob
    coat_l = shifted_ramp('hcoat', 3, hue=3, val=.03, sat=.03)
    # the legs: sticks from the hips, a knot at the knee, ending in a point; the knee bends only in the swing
    legs = []
    for (k, ph) in ((0, 0.0), (1, .5)):
        fo, lift = gait(t + ph) if walking else ((.12 if k else -.12), 0)
        if side:
            hx_ = AX + (k - .5) * 4
            fx_ = hx_ + d * fo * 22
        else:
            hx_ = AX + (k - .5) * 22
            fx_ = hx_ + (k - .5) * 4
        fy_ = AY - lift * (10 if side else 7) - (0 if side else (1 - abs(fo)) * 0)
        if not side and walking:
            fy_ = AY - lift * 9
        kx_, ky_ = ik(hx_, hip_y, fx_, fy_, 50, 50, d if side else 0)
        if not side:
            kx_, ky_ = hx_ + (k - .5) * 3, (hip_y + fy_) / 2 - lift * 4
        legs.append(((hx_, hip_y), (kx_, ky_), (fx_, fy_), k))
    for (hp_, kn_, ft_, k) in sorted(legs, key=lambda l: l[3] if not side else (0 if (l[3] == 0) else 1)):
        dark = 1 if (side and k == 0) else 0
        limb(S, [hp_, kn_], 7, 6, 'stick', dark=dark)
        limb(S, [kn_, (ft_[0], ft_[1] - 4)], 6, 4.5, 'stick', dark=dark)
        part(S, poly(x, y, [(ft_[0] - 2.5, ft_[1] - 5), (ft_[0] + 2.5, ft_[1] - 5), (ft_[0], ft_[1])]), 'stick', 2 - dark)
        part(S, ellipse(x, y, kn_[0], kn_[1], 4.5, 3.5), 'stick', 3 - dark)                     # the knot at the knee
    # the arms: thin sticks in coat sleeves, swinging against the legs; long pale claws
    def arm(sgn, far_):
        swing = (-gait(t + (0 if sgn > 0 else .5))[0] * 12 if walking else math.sin(2 * math.pi * t + sgn) * 1.5)
        if side:
            sx_ = AX + d * (-3 if far_ else 3)
            hx_ = sx_ + d * swing
        else:
            sx_ = AX + sgn * 36
            hx_ = sx_ + sgn * 12 + swing * .15
        sh = (sx_, sh_y + 10)
        el = (sx_ + (hx_ - sx_) * .5 + (sgn * 3 if not side else -d * 2), sh_y + 68)
        hd = (hx_, sh_y + 128)
        dark = 1 if far_ else 0
        limb(S, [sh, el], 15, 13, coat_l, dark=dark)                                                 # the sleeve
        cuff = el
        part(S, poly(x, y, [(cuff[0] - 8, cuff[1] - 2), (cuff[0] + 8, cuff[1] - 2), (cuff[0] + 9, cuff[1] + 8), (cuff[0] + 3, cuff[1] + 4),
                            (cuff[0], cuff[1] + 10), (cuff[0] - 4, cuff[1] + 4), (cuff[0] - 9, cuff[1] + 7)]), coat_l, 2 - dark)
        limb(S, [(cuff[0], cuff[1] + 4), hd], 5, 4, 'stick', dark=dark)
        # the claws: four long pale fingers, curled a little, the knuckles lit
        for f_ in range(4):
            ang = math.pi / 2 + (f_ - 1.5) * .28 + (math.sin(2 * math.pi * t * 2 + f_) * .06 if clip == 'idle' else 0)
            ln = 22 + (f_ % 2) * 6
            p1 = (hd[0] + math.cos(ang) * ln * .5, hd[1] + math.sin(ang) * ln * .5)
            p2 = (hd[0] + math.cos(ang) * ln + (2.5 if f_ < 2 else -2.5), hd[1] + math.sin(ang) * ln - 2)
            limb(S, [hd, p1, p2], 4.0, 1.8, 'bone', dark=dark)
        part(S, ellipse(x, y, hd[0], hd[1], 6.5, 5.5), 'bone', 3 - dark)
    if side:
        arm(1, True)
    # the coat: hung from narrow shoulders, widening to a ragged hem; lit on the left; long folds; its hem lags the walk
    lag = -d * (3 if walking else 0) + sway * .5
    hem_y = 262 + bob
    rng = np.random.RandomState(seed + 5)
    if side:
        hw0, hw1 = 22, 44
        cxo = AX
    else:
        hw0, hw1 = 30, 56                                 # flared like today's: narrow at the shoulders, wide and torn at the hem
        cxo = AX
    pts = [(cxo - hw0, sh_y), (cxo + hw0, sh_y)]
    n_pt = 13
    hem = []
    for i in range(n_pt + 1):
        tt = i / n_pt
        hx_ = cxo + hw1 - 2 * hw1 * tt + lag * (1 - abs(tt - .5))
        hy_ = hem_y + ((8 + rng.rand() * 16) if i % 2 == 0 else rng.rand() * 4) + (math.sin(2 * math.pi * t + i) * 2 if walking else 0)
        hem.append((hx_, hy_))
    coat = poly(x, y, pts + [(cxo + hw1 + lag * .3, hem_y - 10)] + hem + [(cxo - hw1 + lag * .3, hem_y - 10)])
    xn = (x - cxo) / np.maximum(hw0 + (hw1 - hw0) * np.clip((y - sh_y) / (hem_y - sh_y), 0, 1), 1)
    st = np.where(xn < -.45, 4, np.where(xn > .4, 2, 3))
    for fx_ in (-.55, -.15, .3, .7):                   # long folds, darker, bowing with the walk
        st = np.where(np.abs(xn - fx_ - lag * .004 * (y - sh_y) / 10) < .05, np.minimum(st, 2), st)
    part(S, coat, coat_l, st)
    # torn: a few ragged holes and a split up from the hem, the dark showing through
    for (hx0, hy0, rx_, ry_) in [(cxo - hw1 * .55, hem_y - 30, 4, 7), (cxo + hw1 * .4, hem_y - 62, 3, 5), (cxo - hw1 * .2, hem_y - 12, 3, 8)]:
        hole = coat & ellipse(x, y, hx0 + lag * .3, hy0, rx_, ry_) & (vnoise(HW, HH, 3, seed + int(hx0), wrap=False) > .3)
        S.put(hole, coat_l, 0)
    if facing == 'S':
        # the front hangs open on its dark inside and the stick spine
        opening = coat & (np.abs(x - (cxo + lag * (y - sh_y) / 200)) < 4 + (y - sh_y) * .08) & (y > sh_y + 30)
        S.put(opening, coat_l, 0)
        S.put(opening & (np.abs(x - cxo) < 2.5), 'stick', 2)
        for by_ in (sh_y + 40, sh_y + 62, sh_y + 84):        # two buttons left, one gone
            if by_ != sh_y + 62:
                part(S, ellipse(x, y, cxo - 9, by_, 2.4, 2.4), 'bone', 3)
    patch = coat & ellipse(x, y, cxo + (14 if facing != 'N' else -12), sh_y + 90, 9, 11)
    S.put(patch, 'hcoatl', np.where(((x.astype(int) + y.astype(int)) % 5) == 0, 1, 3))     # a patch sewn on, stitched
    if side:
        arm(1, False)
    else:
        arm(-1, False)
        arm(1, False)
    # the neck: a stick up from the collar; the head
    hx_ = AX + (d * 4 if side else 0) + sway * .4
    hy_ = 56 + bob
    limb(S, [(AX, sh_y + 4), (hx_, hy_ + 24)], 7, 6, 'stick')
    part(S, poly(x, y, [(AX - 16, sh_y - 2), (AX + 16, sh_y - 2), (AX + 12, sh_y + 10), (AX - 12, sh_y + 10)]), coat_l, 3)   # the collar
    pumpkin_head(S, hx_, hy_, 30, 26, facing, night, seed, tilt=(.25 if clip == 'idle' else 0) * math.sin(2 * math.pi * t))
    return finish(S)


# ================================================================ THE GHOUL (the No. 9's keeper): its locked look, at 2x
GW, GH, GAX, GAY = 108, 128, 54, 122            # today's 54x64 cells, anchor 27,61, doubled


def ghoul(facing='S', t=0.0, clip='idle', seed=0, gore='low'):
    """the ghoul keeps its look: a man gone wrong, hunched, the neck long and pushed forward, the jaw hanging too low,
    lank black hair, grey skin, a torn blue-grey shirt, dark trousers, bare feet, arms too long with long dark claws.
    Two gore levels (the owner's ruling: gore is allowed on adult creatures; the game has gore levels). gore='full' is
    its LOCKED look: the shirt torn off an open, bleeding chest, the ribs showing, blood down the shirt, a red mouth and
    red-tipped claws. gore='low' (the lower setting) implies it: the shirt torn and stained dark, the mouth a dark
    hollow, no open wound, no bright blood. Walking it lurches: the step drags (a short stance push, a long low swing), the arms hang and swing
    late, the head bobs a beat behind the body"""
    S = Sprite(GW, GH)
    x, y = S.grid()
    AX, AY = GAX, GAY
    walking = clip == 'walk'
    bob = -1.6 * abs(math.cos(2 * math.pi * t)) if walking else -.8 * math.sin(2 * math.pi * t)
    side = facing in ('E', 'W')
    d = 1 if facing in ('E', 'S') else -1
    shadow(S, AX + 2, AY + 1, 18, 4, a=.5)
    hip_y = AY - 44 + bob
    sh_y = AY - 82 + bob
    lean = 12 if side else 0                      # the hunch: the shoulders pushed forward of the hips
    shx = AX + d * lean if side else AX
    # legs
    legs = []
    for (k, ph) in ((0, 0.0), (1, .5)):
        fo, lift = gait(t + ph, stance=.5) if walking else ((.15 if k else -.15), 0)
        if side:
            hx_ = AX + (k - .5) * 3
            fx_ = hx_ + d * fo * 14
        else:
            hx_ = AX + (k - .5) * 16
            fx_ = hx_ + (k - .5) * 2
        fy_ = AY - lift * 5
        kx_, ky_ = ik(hx_, hip_y, fx_, fy_ - 3, 23, 23, d) if side else (hx_ + (k - .5) * 2, (hip_y + fy_) / 2 - lift * 3)
        legs.append(((hx_, hip_y), (kx_, ky_), (fx_, fy_), k))
    for (hp_, kn_, ft_, k) in legs:
        dark = 1 if (side and k == 0) else 0
        limb(S, [hp_, kn_, (ft_[0], ft_[1] - 3)], 10, 7, 'gtrous', dark=dark)
        part(S, ellipse(x, y, ft_[0] + (d * 3 if side else 0), ft_[1] - 2, 5 if side else 3.6, 2.6), 'gskin', 3 - dark)
    # the torso, hunched: a lit mass from the hips up and forward to the shoulders
    torso, _ = tube_mask(S, [(AX, hip_y), ((AX + shx) / 2, (hip_y + sh_y) / 2), (shx, sh_y + 4)], 16 if side else 18, 20 if side else 27)
    if not side:                                  # bony shoulders wider than the starved ribs
        torso |= ellipse(x, y, AX, sh_y + 6, 16, 6)
    part(S, torso, 'gshirt', np.where(x - AX < -4, 4, np.where(x - AX > 6, 2, 3)) if not side else np.where((x - AX) * d < -2, 2, 3))
    # the tear across the shirt: dark, its edges ragged; the stain spreading under it (implied)
    if facing != 'N':
        # the shirt torn open down the front, its ragged edges; a dark stain soaked into the cloth round it (implied)
        cxs, cys = (AX + shx) / 2 + (d * 2 if side else 0), (hip_y + sh_y) / 2 + 2
        nz = vnoise(GW, GH, 4, seed + 21, wrap=False)
        stain = torso & ellipse(x, y, cxs, cys + 3, 8, 13) & (nz > .38)
        if gore == 'full':
            # the locked look: the chest open under the torn shirt, the ribs across it, blood soaked down the shirt
            S.put(stain, 'blood', np.where(nz > .62, 3, 2))
            wound = torso & ellipse(x, y, cxs, cys, 5.5 if side else 7, 10)
            S.put(wound, 'blood', np.where(y < cys - 2, 4, 3))
            for ry_ in (-5, -1, 3, 7):
                S.put(wound & (np.abs(y - (cys + ry_ + (x - cxs) * .15)) < .8), 'bone', 4)
            S.put(wound & ~nd.binary_erosion(wound), 'blood', 1)
            drip = torso & (vnoise(GW, GH, 2, seed + 31, wrap=False) > .55) & (y > cys + 8) & (np.abs(x - cxs) < 6)
            S.put(drip, 'blood', 3)
        else:
            S.put(stain, 'stain', np.where(nz > .62, 1, 2))
            tear = torso & poly(x, y, [(cxs - 2, cys - 9), (cxs + 3, cys - 4), (cxs + 1, cys + 2), (cxs + 4, cys + 8), (cxs - 1, cys + 6), (cxs - 3, cys)])
            S.put(tear, 'gskin', 1)
            S.put(tear & ~nd.binary_erosion(tear), 'gshirt', 0)
    part(S, (x > AX - 15) & (x < AX + 15) & (np.abs(y - hip_y) < 3) & torso, 'gtrous', 2)      # the waistband
    # the arms: too long, hanging forward of the body, swinging late; long dark claws
    def arm(sgn, far_):
        sw = -gait(t + (0 if sgn > 0 else .5) - .1, stance=.5)[0] * 8 if walking else math.sin(2 * math.pi * t + sgn) * 1.2
        if side:
            s0 = (shx - d * 2 + (2 if far_ else -2), sh_y + 6)
            hd = (shx + d * (8 + sw), AY - 30)
        else:
            s0 = (AX + sgn * 16, sh_y + 6)
            hd = (AX + sgn * 20, AY - 30 + sw * .3)
        el = ((s0[0] + hd[0]) / 2 + (-d * 3 if side else sgn * 3), (s0[1] + hd[1]) / 2)
        dark = 1 if far_ else 0
        limb(S, [s0, el], 8, 6, 'gshirt', dark=dark)
        limb(S, [el, hd], 6, 4.5, 'gskin', dark=dark)
        for f_ in range(3):
            ang = math.pi / 2 + (f_ - 1) * .3 - (d * .25 if side else 0)
            ln = 13 + (f_ == 1) * 3
            tip = (hd[0] + math.cos(ang) * ln, hd[1] + math.sin(ang) * ln)
            limb(S, [hd, ((hd[0] + tip[0]) / 2, (hd[1] + tip[1]) / 2), tip], 2.6, 1.2, 'gskin', dark=dark)
            S.put(ellipse(x, y, tip[0], tip[1], 1.2, 2), 'blood' if gore == 'full' else 'hair', 2)   # the claws
    if side:
        arm(1, True)
    # the neck pushed forward, the head hanging from it
    if side:
        hx_, hy_ = shx + d * 14, sh_y - 8 + (math.sin(2 * math.pi * (t - .15)) * 1.5 if walking else 0)
        limb(S, [(shx, sh_y + 2), (hx_ - d * 4, hy_ + 4)], 9, 7, 'gskin')
    else:
        hx_, hy_ = AX, sh_y - 14 + (math.sin(2 * math.pi * (t - .15)) * 1.2 if walking else 0)
        limb(S, [(AX, sh_y + 2), (AX, hy_ + 6)], 9, 7, 'gskin')
    head = ellipse(x, y, hx_, hy_, 9, 10)
    if facing == 'N':
        vol(S, head, hx_, hy_, 9, 10, 'hair', .1)
        for k in range(5):
            limb(S, [(hx_ - 7 + k * 3.5, hy_ - 2), (hx_ - 8 + k * 4, hy_ + 16 + (k % 2) * 4)], 3, 1.6, 'hair')
    else:
        vol(S, head, hx_, hy_, 9, 10, 'gskin', .12)
        # the jaw, hanging far too low: a long dark mouth, the lower jaw a narrow lit plate
        mx_ = hx_ + (d * 3 if side else 0)
        mouth = ellipse(x, y, mx_, hy_ + 9, 4.2 if not side else 3.4, 9)
        part(S, mouth, 'stain' if gore != 'full' else 'blood', 1)
        S.put(mouth & (y > hy_ + 14), 'stain', 0)
        if gore == 'full':
            S.put(mouth & (y < hy_ + 7), 'blood', 3)
        part(S, ellipse(x, y, mx_, hy_ + 18, 4.4 if not side else 3.6, 2.2), 'gskin', 3)
        for ex_ in ((-3.6, 3.6) if not side else (d * 3.5,)):
            S.put(ellipse(x, y, hx_ + ex_, hy_ - 2, 1.8, 1.5), 'eye', 1)
            S.px(int(hx_ + ex_), int(hy_ - 3), 'eye', 5)                                       # a pale point in each
        # lank black hair: a cap over the crown, hanging in two curtains beside the face (one behind it, side on)
        hair = ellipse(x, y, hx_ - (d * 2 if side else 0), hy_ - 5, 10.5, 7) & (y < hy_ - 2)
        if side:
            hair |= poly(x, y, [(hx_ - d * 2, hy_ - 8), (hx_ - d * 11, hy_ - 4), (hx_ - d * 12, hy_ + 14), (hx_ - d * 6, hy_ + 10), (hx_ - d * 3, hy_ + 2)])
        else:
            for sgn in (-1, 1):
                hair |= poly(x, y, [(hx_ + sgn * 5, hy_ - 7), (hx_ + sgn * 11, hy_ - 4), (hx_ + sgn * 12, hy_ + 15), (hx_ + sgn * 8, hy_ + 12), (hx_ + sgn * 6, hy_ + 2)])
        part(S, hair, 'hair', np.where(x < hx_ - 3, 4, 3))
        strand = hair & (((x.astype(int) * 3 + y.astype(int) // 3) % 7) == 0) & (y > hy_ - 2)
        S.put(strand, 'hair', 2)
    if side:
        arm(1, False)
    else:
        arm(-1, False)
        arm(1, False)
    return finish(S)


# ================================================================ the plates, the sheets, the checks
import ground2x as G
import pc2x as P
import w0
import pcsprites as SP
import props2x as Pp
import today2x as T

FW, FH = 1280, 720
PL = os.path.join(w0.STYLE2, 'm_tee_swept_idle_S.png')
CH = 88                                            # the style-2 player's character height


def night_grade(base, pp):
    H_, W_ = base.shape[:2]
    ys, xs = np.mgrid[0:H_, 0:W_].astype(np.float32)
    FALL = [(0, 1), (.05, .95), (.1, .85), (.17, .68), (.25, .5), (.33, .36), (.42, .24), (.5, .16), (.6, .095),
            (.7, .055), (.8, .03), (.9, .012), (1, 0)]
    LCOL = [(0, (255, 206, 140)), (.13, (255, 172, 92)), (.38, (255, 140, 60)), (.7, (224, 108, 42)), (1, (188, 84, 32))]
    u = np.sqrt(((xs - pp[0] - 8) / 640) ** 2 + ((ys - pp[1] + 10) / (640 * .78)) ** 2)
    f = np.interp(u, [p_[0] for p_ in FALL], [p_[1] for p_ in FALL])
    col = np.stack([np.interp(u, [c[0] for c in LCOL], [c[1][k] for c in LCOL]) for k in range(3)], -1) / 255
    return base * (f * 1.15)[..., None] * col + w0.moon_wash((np.clip(base, 0, 1) * 255).astype(np.uint8))


def ground():
    layers = [('forest', lambda x, y: (150 + 18 * np.sin(x * .006) + 10 * np.sin(x * .02)) - y, 14),
              ('water', lambda x, y: P.ell_f(x, y, 250, 585, 210, 105), 9),
              ('path', lambda x, y: 22 - P.seg_dist(x, y, [(420, 720), (440, 520), (600, 470), (1280, 455)]), 5)]
    g = G.Ground(FW, FH, layers, set(), set(), seed=33, drift=vnoise(FW, FH, 140, 31, wrap=False))
    g.render()
    return g


def scene(night=False):
    g = ground()
    card = P.Card(FW, FH)
    em = []

    def put(S, meta, x_, y_, name, emissive=None):
        x0, y0 = card.add(S, meta, x_, y_, name)
        if emissive:
            em.append((x0, y0, S, emissive))
        return x0, y0
    # the wood along the top: each tree its own (STANDARD 12.1)
    for (tx, ty) in poisson(FW, 150, 96, seed=5, dens=lambda x, y: .8):
        sd = int(hash2(int(tx), int(ty), 9) * 1e6)
        S_, m_ = (N.pine(seed=sd, variant=sd % 3) if hash2(int(tx), int(ty), 4) < .45 else N.oak('russet' if sd % 3 == 0 else 'olive', seed=sd))
        card.add(S_, m_, tx, ty + 70, 'tree')
    for k in range(3):
        Sf, mf = Pp.fence_h(variant=k % 2)
        card.add(Sf, mf, 760 + k * 144, 300 + Pp.FAY, 'fence')
    plp = (640, 520) if night else (430, 470)
    # the farm animals: by day out on the grass; at night the hens are roosting, the cows lying close
    cow_y = 420
    if not night:
        put(quad(COW, 'E', 0, 'idle', pose='graze', seed=3), (COW['W'], COW['H'], COW['AX'], COW['AY']), 880, cow_y, 'cow')
        put(quad(JERSEY, 'W', .33, 'walk', seed=4), (COW['W'], COW['H'], COW['AX'], COW['AY']), 1110, 520, 'cow')
        for k, (hx_, hy_, fac, ph, pk) in enumerate([(560, 470, 'E', .1, False), (610, 520, 'W', 0, True), (680, 470, 'S', .4, False), (640, 590, 'E', .7, False)]):
            put(hen(fac, ph, 'idle' if pk else 'walk', seed=k + 1, peck=pk), (44, 44, 22, 40), hx_, hy_, 'hen')
        put(quad(DOG, 'W', 0, 'idle', pose='lie', seed=2), (DOG['W'], DOG['H'], DOG['AX'], DOG['AY']), 520, 480, 'dog')
        put(quad(DEER, 'E', 0, 'idle', pose='graze', seed=5), (DEER['W'], DEER['H'], DEER['AX'], DEER['AY']), 660, 200, 'deer')
        put(quad(DEER, 'S', 0, 'idle', pose='alert', seed=6), (DEER['W'], DEER['H'], DEER['AX'], DEER['AY']), 800, 190, 'deer')
        put(rabbit('E', 0, 'sit', seed=1), (48, 44, 24, 40), 1190, 250, 'rabbit')
        put(rabbit('W', .3, 'hop', seed=2), (48, 44, 24, 40), 330, 300, 'rabbit')
        for k, (cx_, pose_, fac) in enumerate([(790, 'perch', 'E'), (850, 'perch', 'W'), (960, 'hop', 'E'), (1080, 'perch', 'E')]):
            put(crow(pose_, .5, fac, seed=k), (72, 56, 36, 50), cx_, 300 - 18, 'crow')
        put(crow('fly', .25, 'W'), (72, 56, 36, 50), 1000, 120, 'crow')
        put(heron('stand', 'E'), (84, 112, 42, 106), 170, 560, 'heron')
        put(frog('sit', 'E', 1), (48, 36, 24, 32), 360, 650, 'frog')
        put(frog('leap', 'W', 2), (48, 36, 24, 32), 110, 660, 'frog')
        put(fish_jump(.4), (80, 64, 40, 54), 300, 590, 'fish')
    else:
        put(quad(COW, 'E', 0, 'idle', pose='stand', seed=3), (COW['W'], COW['H'], COW['AX'], COW['AY']), 880, cow_y, 'cow')
        put(quad(DOG, 'E', 0, 'idle', pose='alert', seed=2), (DOG['W'], DOG['H'], DOG['AX'], DOG['AY']), 700, 540, 'dog')
        hw_ = hollow('S', .2, 'idle', night=True)
        put(hw_, (HW, HH, HAX, HAY), 1020, 470, 'hollow', emissive='glow')
        wt, mt = SP.watcher(5, h=236)
        put(wt, mt, 150, 240, 'watcher')
    im = Image.open(PL).convert('RGBA')
    card.add_img(im, plp[0], plp[1], 48, 120, 'player')
    card.sc.shadows.append((plp[0] - 18, plp[1] - 4, Image.fromarray(soft_ellipse(36, 9, 18, 4.5, 15, 3.6, a=.5), 'RGBA')))
    base = card.compose(g.img)
    if night:
        out = night_grade(base, plp)
        pts = []
        for (x0, y0, S, mat) in em:
            m = S.is_mat(mat)
            ys_, xs_ = np.nonzero(m)
            sub = base[y0:y0 + S.h, x0:x0 + S.w]
            o = out[y0:y0 + S.h, x0:x0 + S.w]
            o[m] = np.maximum(o[m], sub[m] * .95)
            if len(xs_):
                pts.append((x0 + xs_.mean(), y0 + ys_.mean(), (255, 200, 120), .55, 18))
        out = out + P.glow_points(FH, FW, pts + [(150 - 3.5 + 0, 240 - 236 + 26, (230, 220, 170), .3, 3)])
    else:
        out = base * (np.array(w0.AMBS['day'], np.float32) / 255)
    return P.to_img(out), dict(card=card, g=g, player=plp)


def label(im, text, xy=(6, 4)):
    d_ = ImageDraw.Draw(im)
    x_, y_ = xy
    d_.rectangle((x_ - 3, y_ - 2, x_ + 7 * len(text) + 8, y_ + 12), fill=(16, 14, 18))
    d_.text((x_, y_), text, fill=(232, 222, 200))
    return im


def row(ims, gap=6, bg=(70, 88, 46, 255)):
    H_ = max(i.height for i in ims)
    s_ = Image.new('RGBA', (sum(i.width for i in ims) + gap * (len(ims) - 1), H_), bg)
    x_ = 0
    for i in ims:
        s_.alpha_composite(i, (x_, H_ - i.height))
        x_ += i.width + gap
    return s_


def col(ims, gap=8, bg=(12, 12, 14, 255)):
    s_ = Image.new('RGBA', (max(i.width for i in ims), sum(i.height for i in ims) + gap * (len(ims) - 1)), bg)
    y_ = 0
    for i in ims:
        s_.alpha_composite(i, (0, y_))
        y_ += i.height + gap
    return s_


def zoom(im, k):
    return im.resize((im.width * k, im.height * k), Image.NEAREST)


NFR = 6                                            # walk frames shown per facing (the game can take 6 or 8)
RIGS = {
    'cow': (lambda f, t, c: quad(COW, f, t, c, seed=3), 'Holstein cow (cow_1)'),
    'jersey': (lambda f, t, c: quad(JERSEY, f, t, c, seed=4), 'Jersey cow (cow_2)'),
    'tuck': (lambda f, t, c: quad(DOG, f, t, c, seed=2), 'Tuck, Grandpa\'s dog (a proposal)'),
    'deer': (lambda f, t, c: quad(DEER, f, t, c, seed=5), 'deer (wild_doe)'),
    'hen_brown': (lambda f, t, c: hen(f, t, c, seed=2), 'brown hen (chicken)'),
    'hen_white': (lambda f, t, c: hen(f, t, c, seed=1), 'white hen'),
    'rabbit': (lambda f, t, c: rabbit(f, t, 'hop' if c == 'walk' else 'sit'), 'rabbit: sit, then the hop'),
    'hollow': (lambda f, t, c: hollow(f, t, c), 'THE HOLLOW'),
    'ghoul': (lambda f, t, c: ghoul(f, t, c), 'the ghoul (the No. 9)'),
}


def walk_sheet(name, out):
    fn, title = RIGS[name]
    rows_ = []
    for fac in ('S', 'N', 'E', 'W'):
        ims = [fn(fac, 0, 'idle').image(), fn(fac, .5, 'idle').image()] + [fn(fac, k / NFR, 'walk').image() for k in range(NFR)]
        rows_.append(label(row(ims), f'{fac}: idle x2, walk x{NFR}'))
    extra = []
    if name == 'tuck':
        extra = [label(row([quad(DOG, f, 0, 'idle', pose=p_, seed=2).image() for f in ('E', 'W', 'S', 'N') for p_ in ('lie',)] +
                           [quad(DOG, 'E', 0, 'idle', pose='alert', seed=2).image()]), 'lying (waiting) in four facings; alert')]
    if name == 'deer':
        extra = [label(row([quad(DEER, 'E', 0, 'idle', pose=p_, seed=5).image() for p_ in ('stand', 'graze', 'alert')] +
                           [quad(DEER, 'S', 0, 'idle', pose=p_, seed=5).image() for p_ in ('graze', 'alert')]), 'three poses: stand, graze, alert')]
    if name in ('hen_brown', 'hen_white'):
        extra = [label(row([hen(f, 0, 'idle', seed=2 if name == 'hen_brown' else 1, peck=True).image() for f in ('E', 'W')]), 'pecking')]
    if name == 'hollow':
        extra = [label(row([hollow(f, 0, 'idle', night=True).image() for f in ('S', 'E', 'W')], bg=(14, 16, 24, 255)), 'its carved face, lit at night (unlit art; the night grade is on the plates)')]
    pl = Image.open(PL).convert('RGBA')
    s_ = col([label(row([pl]), 'the player, for scale')] + rows_ + extra)
    k = 2 if name not in ('hollow',) else 1
    zoom(s_, k).save(os.path.join(out, f'A0_{name}.png'))


def gifs(out):
    for name in ('cow', 'tuck', 'deer', 'hen_brown', 'rabbit', 'hollow', 'ghoul'):
        fn, _ = RIGS[name]
        frames = []
        for k in range(12):
            t = k / 12
            a_ = fn('E', t, 'walk').image()
            b_ = fn('S', t, 'walk').image()
            fr = row([a_, b_], gap=12)
            frames.append(zoom(fr, 2 if name != 'hollow' else 1).convert('RGB').quantize(255, method=Image.MEDIANCUT))
        frames[0].save(os.path.join(out, f'walk_{name}.gif'), save_all=True, append_images=frames[1:], duration=90, loop=0)
    # the crow's wingbeat and the fish's leap
    frames = [zoom(row([crow('fly', k / 8, 'E').image(), fish_jump(k / 8).image()]), 3).convert('RGB').quantize(255, method=Image.MEDIANCUT) for k in range(8)]
    frames[0].save(os.path.join(out, 'fly_crow_fish.gif'), save_all=True, append_images=frames[1:], duration=100, loop=0)


def wildlife_sheet(out):
    pl = Image.open(PL).convert('RGBA')
    r1 = label(row([pl] + [quad(DEER, 'E', 0, 'idle', pose=p_, seed=5).image() for p_ in ('stand', 'graze', 'alert')]), 'deer: stand, graze, alert (the walk in A0_deer.png)')
    r2 = label(row([rabbit(f, 0, 'sit', seed=1).image() for f in ('E', 'W', 'S', 'N')] + [rabbit('E', k / 6, 'hop', seed=2).image() for k in range(6)]), 'rabbits: sitting in four facings, then the hop')
    r3 = label(row([crow('perch', 0, 'E', 1).image(), crow('perch', 0, 'W', 2).image()] + [crow('hop', k / 4, 'E', 3).image() for k in range(4)] + [crow('fly', k / 4, 'E').image() for k in range(4)]), 'crows: perched, hopping, flying (the wingbeat)')
    r4 = label(row([heron(p_, 'E', .5).image() for p_ in ('stand', 'step', 'strike')] + [heron('stand', 'W').image()]), 'the heron: standing, stepping, striking')
    r5 = label(row([frog('sit', 'E', 1).image(), frog('leap', 'E', 1).image(), frog('sit', 'W', 2).image()] + [fish_jump(k / 6).image() for k in range(6)]), 'frogs: sit, leap; a fish jumping')
    zoom(col([r1, r2, r3, r4, r5]), 2).save(os.path.join(out, 'A0_wildlife.png'))


def horror_sheet(out):
    pl = Image.open(PL).convert('RGBA')
    wt, mt = SP.watcher(5, h=236)
    day_ = row([pl, hollow('S', 0, 'idle').image(), hollow('E', 0, 'idle').image(), wt.image(), ghoul('S', 0, 'idle').image(), ghoul('E', 0, 'idle').image()], gap=10)
    a_ = np.asarray(day_.convert('RGB')).astype(np.float32) / 255
    ng = night_grade(a_, (40, day_.height - 10))
    night_im = Image.fromarray((np.clip(ng, 0, 1) * 255).astype(np.uint8))
    col([label(day_, 'by day: the player, the Hollow (S, E), the watcher, the ghoul (S, E)'),
         label(night_im.convert('RGBA'), 'the same at night, by the player\'s lantern (the Hollow\'s face stays lit on the plates)')]).save(os.path.join(out, 'A0_horror.png'))


def today_vs_new(out):
    R2 = w0.REPO2D
    def today_cell(path, fw, fh, r, c):
        im = Image.open(os.path.join(R2, path)).convert('RGBA').crop((c * fw, r * fh, c * fw + fw, r * fh + fh))
        return im.resize((fw * 2, fh * 2), Image.NEAREST)
    pt = Image.open(os.path.join(R2, 'spr', 'lpc', 'farmer.png')).convert('RGBA').crop((0, 640, 48, 704)).resize((96, 128), Image.NEAREST)
    pn = Image.open(PL).convert('RGBA')
    pairs = [
        ('cow_1', T.spr('cow_1')[0], quad(COW, 'E', 0, 'idle', seed=3).image()),
        ('cow_2', T.spr('cow_2')[0], quad(JERSEY, 'W', 0, 'idle', seed=4).image()),
        ('chicken', T.spr('chicken')[0], hen('E', 0, 'idle', seed=1).image()),
        ('wild_doe', today_cell('spr/lpc/obj/wild_doe.png', 54, 50, 3, 0), quad(DEER, 'E', 0, 'idle', pose='alert', seed=5).image()),
        ('wild_rabbit', today_cell('spr/lpc/obj/wild_rabbit.png', 20, 20, 0, 0), rabbit('E', 0, 'sit').image()),
        ('hollow', today_cell('spr/lpc/hollow.png', 96, 176, 6, 0), hollow('S', 0, 'idle').image()),
        ('ghoul', today_cell('spr/lpc/obj/n9n/ghoul.png', 54, 64, 2, 0), ghoul('S', 0, 'idle').image()),
    ]
    rows_ = []
    for (n_, old, new) in pairs:
        rows_.append(label(row([row([pt, old]), Image.new('RGBA', (24, 8), (0, 0, 0, 0)), row([pn, new])], gap=10), f'{n_}: TODAY (1x doubled, today\'s player) | NEW 2x (the style-2 player)'))
    col(rows_).save(os.path.join(out, 'today_vs_new.png'))


def checks(out):
    lines = []
    ok = lambda c: 'PASS' if c else 'FAIL'
    def height(S):
        rows_ = np.nonzero(S.alpha().any(1))[0]
        return rows_.max() - rows_.min() + 1
    want = {'cow': (.75, 1.0), 'jersey': (.75, 1.0), 'tuck': (.4, .7), 'deer': (.9, 1.25), 'hen_brown': (.25, .45), 'rabbit': (.25, .5),
            'hollow': (3.4, 3.9), 'ghoul': (1.1, 1.4)}
    for name, (lo, hi) in want.items():
        fn, _ = RIGS[name]
        h_ = height(fn('E', 0, 'idle'))
        lines.append(f'{ok(lo <= h_ / CH <= hi)} {name}: stands {h_} px, {h_ / CH:.2f} of the player (want {lo}-{hi})')
    for name in ('cow', 'jersey', 'tuck', 'deer', 'hen_brown', 'hollow', 'ghoul'):
        fn, _ = RIGS[name]
        for fac in ('E', 'S'):
            frames = [fn(fac, k / 12, 'walk') for k in range(12)]
            AYk = {'cow': COW['AY'], 'jersey': COW['AY'], 'tuck': DOG['AY'], 'deer': DEER['AY'], 'hen_brown': 40, 'hollow': HAY, 'ghoul': GAY}[name]
            lows = [np.nonzero(f_.alpha().any(1))[0].max() for f_ in frames]
            grounded = all(abs(lo_ - AYk) <= 2 for lo_ in lows)
            tops = [np.nonzero(f_.alpha().any(1))[0].min() for f_ in frames]
            a0_, a1_ = fn(fac, 0, 'walk').rgba().astype(np.float32), fn(fac, 1.0, 'walk').rgba().astype(np.float32)
            loops = np.abs(a0_ - a1_).mean() < .5
            diffs = [np.abs(frames[i].rgba().astype(np.float32) - frames[(i + 1) % 12].rgba().astype(np.float32)).mean() for i in range(12)]
            moving = min(diffs) > .05
            lines.append(f'{ok(grounded and loops and moving)} {name} {fac} walk: a foot always on the ground (lowest pixel {min(lows)}-{max(lows)}, ground {AYk}), '
                         f'the cycle closes ({"yes" if loops else "no"}), every frame moves; the top bobs {max(tops) - min(tops)} px')
        e_ = fn('E', .25, 'walk').rgba()
        w_ = fn('W', .25, 'walk').rgba()
        flipped = np.abs(e_[:, ::-1].astype(np.float32) - w_.astype(np.float32)).mean()
        lines.append(f'{ok(flipped > 1)} {name}: W is drawn, not E flipped (they differ by {flipped:.1f}; the light stays top left)')
    allspr = [(n_, RIGS[n_][0](f_, 0, 'idle')) for n_ in RIGS for f_ in ('S', 'N', 'E', 'W')] + [('heron', heron()), ('crow', crow()), ('frog', frog())]
    worst_o, worst_d = (1.01, ''), (0, '')
    for n_, S in allspr:
        im = S.rgba().astype(np.float32)
        A = S.alpha()
        edge = A & ~nd.binary_erosion(A)
        L = (im[..., :3] @ [.299, .587, .114])[edge]
        fr = (L < 70).mean() if L.size else 1
        if fr < worst_o[0]:
            worst_o = (fr, n_)
        st, mt = S.st.astype(int), S.mat.astype(int)
        same = (mt[:-1, :-1] == mt[:-1, 1:]) & (mt[:-1, :-1] == mt[1:, :-1]) & (mt[:-1, :-1] == mt[1:, 1:]) & (mt[:-1, :-1] >= 0)
        chk = same & (st[:-1, :-1] == st[1:, 1:]) & (st[:-1, 1:] == st[1:, :-1]) & (st[:-1, :-1] != st[:-1, 1:])
        f3 = int((chk[:-1, :-1] & chk[:-1, 1:] & chk[1:, :-1] & chk[1:, 1:]).sum())
        if f3 > worst_d[0]:
            worst_d = (f3, n_)
    lines.append(f'{ok(worst_o[0] >= .9)} every sprite outlined in a dark step (the least: {worst_o[1]}, {worst_o[0] * 100:.0f}% of its edge)')
    lines.append(f'{ok(worst_d[0] <= 4)} no dithered fields (the most 3x3 checkerboards: {worst_d[0]}{" in " + worst_d[1] if worst_d[1] else ""})')
    # the Hollow keeps its look: its coat and its head in today's colours
    today = np.asarray(Image.open(os.path.join(w0.REPO2D, 'spr', 'lpc', 'hollow.png')).convert('RGBA').crop((0, 6 * 176, 96, 7 * 176))).astype(np.float32)
    new = hollow('S', 0, 'idle').rgba().astype(np.float32)
    def hues(a_):
        px_ = a_[a_[..., 3] > 0][:, :3]
        import colorsys
        h_ = np.array([colorsys.rgb_to_hsv(*(p_ / 255)) for p_ in px_[::7]])
        coat_ = h_[(h_[:, 1] < .4) & (h_[:, 2] > .12) & (h_[:, 2] < .5)]
        pump_ = h_[(h_[:, 1] > .55) & (h_[:, 0] < .12) & (h_[:, 2] > .3)]
        return np.median(coat_[:, 0]) if len(coat_) else 0, np.median(pump_[:, 0]) if len(pump_) else 0
    tc, tp = hues(today)
    nc, np_ = hues(new)
    lines.append(f'{ok(abs(tc - nc) < .06 and abs(tp - np_) < .04)} the Hollow keeps its look: coat hue {nc * 360:.0f} against today\'s {tc * 360:.0f}, pumpkin hue {np_ * 360:.0f} against {tp * 360:.0f}')
    # gore implied: no bright blood on any creature
    worst = 0
    for n_, S in [('hollow', hollow('S')), ('ghoul', ghoul('S')), ('ghoul_e', ghoul('E'))]:
        a_ = S.rgba().astype(np.float32)
        red = (a_[..., 3] > 0) & (a_[..., 0] > 120) & (a_[..., 0] > a_[..., 1] * 2.2) & (a_[..., 0] > a_[..., 2] * 2.2)
        worst = max(worst, int(red.sum()))
    lines.append(f'{ok(worst == 0)} gore implied, not shown: no bright blood on the creatures ({worst} px of bright red)')
    nf = sum(l.startswith('FAIL') for l in lines)
    lines.append(f'{nf} FAIL, {len(lines) - nf} PASS')
    open(os.path.join(out, 'check.txt'), 'w').write('\n'.join(lines) + '\n')
    print(lines[-1])


def main(out):
    os.makedirs(out, exist_ok=True)
    day, _ = scene(False)
    night, rn = scene(True)
    day.save(os.path.join(out, 'A0_day.png'))
    night.save(os.path.join(out, 'A0_night.png'))
    a_ = np.asarray(night.convert('RGB')).astype(np.float32) / 255
    label(Image.fromarray((np.clip(a_ ** .45 * 1.1, 0, 1) * 255).astype(np.uint8)).convert('RGBA'), 'NIGHT lifted (gamma .45) for inspection only').save(os.path.join(out, 'A0_night_lifted.png'))
    for name in RIGS:
        walk_sheet(name, out)
    wildlife_sheet(out)
    horror_sheet(out)
    today_vs_new(out)
    gifs(out)
    checks(out)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'judge', 'animals_a0'))
