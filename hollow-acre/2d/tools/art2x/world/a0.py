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
    'jersey': ['#160c06', '#3a2210', '#62401e', '#8a5e2c', '#a87a3e', '#c49656'],
    'jerseyd': ['#100806', '#2a160c', '#422414', '#5a321c', '#704226', '#865434'],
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
    'henbrown': ['#1a0c06', '#46200c', '#743816', '#a05420', '#c4742e', '#e09a4c'],
    'henwhite': ['#1e1c1a', '#3a3632', '#9c9688', '#d2cbba', '#ede7d6', '#fefaee'],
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
    'pstem': ['#0e1408', '#1e2a10', '#2e4018', '#425a22', '#587430', '#6e8c3e'],
    'lily': ['#08140c', '#123020', '#1e4a2c', '#2c6438', '#3e7e46', '#58985a'],
    'hpump': ['#1a0806', '#4e1e12', '#723418', '#8e4a22', '#b06a34', '#c8661c'],
    'glow': ['#3a1806', '#7a3a10', '#c07028', '#eeb050', '#fcd888', '#fcecb0'],
    'stick': ['#120c08', '#261a12', '#3a2a1c', '#4e3a26', '#664e34', '#806646'],
    'bone': ['#16141a', '#3e3a44', '#6a6470', '#948c98', '#b8b0b8', '#d8d0d4'],
    'gskin': ['#14130f', '#2e2b24', '#4c473c', '#6e6857', '#938b75', '#b5ad95'],      # sallow, dead grey (r2b: its own)
    'gshirt': ['#08090b', '#14161a', '#202429', '#2e343a', '#40484f', '#576169'],     # black slate, never the Hollow's violet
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
        if isinstance(w0, (list, tuple)):           # a width at every point: a thigh that tapers to the cannon, in one piece
            w = (w0[i] + (w0[i + 1] - w0[i]) * t) / 2
        else:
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
JERSEY = dict(COW, coat='jersey', points='jerseyd', patch=None, kind='cow', jersey=True, udder=True)
JERSEY.update(L=COW['L'] * .9, bh=COW['bh'] * .82, legw=COW['legw'] * .8, leg=COW['leg'] * 1.06, horn=None,
              head=(COW['head'][0] * .9, COW['head'][1] * .86), stride=COW['stride'] * .9)   # a smaller, finer, hornless cow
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
        if isinstance(w0, (list, tuple)):           # a width at every point: a thigh that tapers to the cannon, in one piece
            w = (w0[i] + (w0[i + 1] - w0[i]) * t) / 2
        else:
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
    """a volume shaded in masses, never in stripes (METHOD 5): the base, one lit shape toward the upper left with a small
    highlight inside it, and a shade crescent on the lower right"""
    x, y = S.grid()
    st = np.full(m.shape, 3, np.int8)
    st[ellipse(x, y, cx - rx * .2, cy - ry * .25, rx * .74, ry * .64)] = 4
    st[ellipse(x, y, cx - rx * .36, cy - ry * .44, rx * .26, ry * .2)] = 5
    rim = ~ellipse(x, y, cx - rx * .08, cy - ry * .1, rx * .98, ry * .92) & (((x - cx) * .55 + (y - cy)) > 0)
    st[rim] = 2
    return part(S, m, mat, np.clip(st, lo, hi))


def quad(sp, facing='E', t=0.0, clip='walk', pose='stand', seed=0):
    """one frame of a four-legged animal. facing S/N/E/W; clip 'walk' (t in 0..1 of the cycle) or 'idle' (t breathes);
    pose 'stand', 'graze' (head down), 'alert' (head up, ears out), 'lie' (Tuck, waiting). The S and N views are their
    own key poses (never the side pose turned): the head raised off the chest on its neck, the legs lifting in pairs,
    the body swaying and rolling"""
    S = Sprite(sp['W'], sp['H'])
    x, y = S.grid()
    AX, AY = sp['AX'], sp['AY']
    kind = sp['kind']
    jersey = sp.get('jersey', False)
    coat = shifted_ramp(sp['coat'], seed + 1, hue=4, val=.04, sat=.05)
    pts_mat = sp.get('points', coat)                # the darker points (a Jersey's face and legs)
    patch = sp['patch']
    walking = clip == 'walk'
    bob = -sp['bob'] * abs(math.cos(2 * math.pi * t)) if walking else -.6 * math.sin(2 * math.pi * t)
    L, bh, leg = sp['L'], sp['bh'], sp['leg']
    lie = pose == 'lie'
    hrx, hry = sp['head']
    ew, el = sp['ear']

    def eye(ex_, ey_, d_=0, shut=False, droop=False, big=False):
        """an eye with character: a dark bead with its catchlight, an upper lid line over it (a heavy, sad lid on old
        Tuck), lashes on a cow"""
        if shut:
            S.put((np.abs(y - ey_) < .7) & (np.abs(x - ex_) < 2.4), 'hoof', 1)
            return
        r_ = 2.3 if big else 1.9
        S.put(ellipse(x, y, ex_, ey_, r_, r_ * 1.1), 'eye', 1)
        S.px(int(ex_ - .5), int(ey_ - 1.2), 'eye', 5)
        if droop:                                   # old Tuck: a heavy lid low over the eye
            lid = (np.abs(y - (ey_ - r_ * .4)) < .7) & (np.abs(x - ex_) < r_ + .8)
        else:                                       # a soft arched lid, never a flat brow (a flat one reads as a scowl)
            lid = ellipse(x, y, ex_, ey_ + .3, r_ + 1.0, r_ * 1.1 + 1.0) & ~ellipse(x, y, ex_, ey_ + .3, r_ + .1, r_ * 1.1 + .1) & (y < ey_ - r_ * .3)
        S.put(lid, 'hoof', 1)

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
        body = ellipse(x, y, cx, by, L * .5, bh * .5) | ellipse(x, y, cx + d * L * .27, by - bh * .04, bh * .5, bh * .54) | \
               ellipse(x, y, cx - d * L * .3, by - bh * .1, bh * .48, bh * .52)
        if kind == 'cow':                              # the hook bones and the straight back of a dairy cow
            body |= ellipse(x, y, cx - d * L * .3, by - bh * .36, bh * .3, bh * .2)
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
            if fore:
                kx = fx_ + d * lift * sp['knee'] * .6
                ky = fy_ - sp['knee'] * (1 - .3 * lift)
                rest = (AY - sp['knee']) - base[1]
                ex, ey = ik(base[0], base[1], kx, ky, rest * .53, rest * .53, -d)
                return [base, (ex, ey), (kx, ky), (fx_, fy_)], lift
            hk = (fx_ - d * (2 + lift * 3), fy_ - sp['hock'] * (1 - .2 * lift))
            rest = math.hypot(3, (AY - sp['hock']) - base[1])
            st_x, st_y = ik(base[0], base[1], hk[0], hk[1], rest * .56, rest * .56, d)
            return [base, (st_x, st_y), hk, (fx_, fy_)], lift

        def draw_leg(k, dark, clip_):
            pts, lift = leg_pts(k)
            fore = k.endswith('F')
            pts = pts[:-1] + [(pts[-1][0], pts[-1][1] - sp['legw'] * .4)]
            lw = sp['legw']
            # a thigh (hind) or a forearm (fore) that tapers down to a slim cannon and the hoof, drawn as one piece
            m_ = limb(S, pts, [lw * (1.5 if fore else 2.0), lw * 1.0, lw * .76, lw * .66], None, coat, dark=dark, clip=clip_)
            if jersey or kind == 'dog':                 # darker points (a Jersey), tan socks (Tuck) below the knee
                low = m_ & (y > pts[2][1] - 1)
                S.mat[low] = S.mid(pts_mat if jersey else 'dogtan')
            fx_, fy_ = pts[-1][0], pts[-1][1] + sp['legw'] * .4
            hoof = ellipse(x, y, fx_ + d * (1 if kind == 'dog' else 0), fy_ - 1.6, sp['legw'] * (.62 if kind == 'dog' else .5), 2.3)
            part(S, hoof, sp['hoof'] if kind != 'dog' else 'dogtan', (1 if lift > .3 else 2) if dark else (2 if lift > .3 else 3))
        far = [k for k in off if k not in near]
        if not lie:
            for k in far:
                draw_leg(k, 1, None)
        tsw = (math.sin(2 * math.pi * (t - .25)) * 4 if walking else math.sin(2 * math.pi * t) * 2)
        tb = (cx - d * L * .48, by - bh * .3)
        if kind == 'cow':
            tl = sp['tail']
            tpts = [tb, (tb[0] - d * 4, tb[1] + tl * .35), (tb[0] - d * (5 + tsw * .4), tb[1] + tl * .75), (tb[0] - d * (4 + tsw), tb[1] + tl)]
            limb(S, tpts, 3.2, 2.2, coat)
            part(S, ellipse(x, y, tpts[-1][0], tpts[-1][1] + 2, 2.6, 3.6), patch or pts_mat, 2)
        nx_, ny_ = sp['neck']
        if pose == 'graze':
            nx_, ny_ = nx_ * 1.1, bh * .55
        if pose == 'alert':
            ny_ *= 1.4
        nod = math.sin(2 * math.pi * t * 2) * 1.2 if walking else 0
        n0 = (cx + d * L * .36, by - bh * .12)
        hcx, hcy = n0[0] + d * nx_, n0[1] + ny_ + nod
        if lie:
            hcx, hcy = cx + d * (L * .48), AY - hry * .78
        neckm, _ = tube_mask(S, [n0, (hcx - d * 3, hcy + 2)], bh * .78, hry * 1.3)
        vol(S, neckm, (n0[0] + hcx) / 2, (n0[1] + hcy) / 2, abs(hcx - n0[0]) + bh * .4, abs(hcy - n0[1]) / 2 + bh * .45, coat)
        vol(S, body, cx - d * 4, by - bh * .1, L * .58, bh * .7, coat)
        if patch and kind == 'cow':
            pz = (vnoise(sp['W'], sp['H'], 10, seed + 7, wrap=False) > .56) & (body | neckm)
            S.put(pz, patch, np.where(S.st >= 4, 4, np.where(S.st <= 2, 2, 3)))
        if kind == 'dog':
            sel = body & (y < by - bh * .1) & (S.mat == S.mid(coat))
            S.st[sel] = np.maximum(1, S.st[sel] - 1)
            part(S, ellipse(x, y, cx + d * L * .36, by + bh * .1, bh * .3, bh * .35) & body, 'dogtan', 3)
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
            limb(S, [(cx + d * L * .28, AY - bh * .25), (cx + d * (L * .55 + 6), AY - 3)], sp['legw'] * 1.2, sp['legw'], coat)
            part(S, ellipse(x, y, cx + d * (L * .55 + 8), AY - 2.5, sp['legw'] * .8, 2.4), 'dogtan', 3)
            part(S, ellipse(x, y, cx - d * L * .26, by + bh * .05, bh * .42, bh * .4), coat, 3)
            part(S, ellipse(x, y, cx - d * L * .05, AY - 2.5, sp['legw'] * .9, 2.4), 'dogtan', 3)
        # the head: a cow's is long (the cranium, then the face running down to a broad muzzle); a dog's and a deer's
        # rounder, with a narrower muzzle
        cran = ellipse(x, y, hcx, hcy, hrx * (.82 if kind == 'cow' else 1), hry)
        if kind == 'cow':
            mz_x, mz_y = hcx + d * hrx * .95, hcy + hry * (.55 if pose != 'graze' else .7)
            muz = ellipse(x, y, mz_x, mz_y, hrx * .7, hry * .62)
            face, _ = tube_mask(S, [(hcx, hcy), (mz_x, mz_y)], hry * 1.6, hry * 1.2)
            headm = cran | muz | face
            if jersey:          # the Jersey's DISHED face: the bridge dips between the brow and the muzzle
                headm &= ~ellipse(x, y, (hcx + mz_x) / 2 + d * hrx * .1, hcy - hry * 1.02, hrx * .42, hry * .42)
        else:
            mz_x, mz_y = hcx + d * hrx * .85, hcy + hry * (.4 if pose != 'graze' else .62)
            muz = ellipse(x, y, mz_x, mz_y, sp['muzzle'][0], sp['muzzle'][1])
            headm = cran | muz
        vol(S, headm, hcx + d * hrx * .2, hcy, hrx * 1.5, hry * 1.3, coat)
        if kind == 'cow':
            if patch:
                pz = (vnoise(sp['W'], sp['H'], 7, seed + 11, wrap=False) > .62) & cran
                S.put(pz, patch, 3)
            tip = muz & (((x - mz_x) * d) > -hrx * .15)
            if jersey:
                # a Jersey's face: a dark, rounded muzzle with a soft pale ring of hair wrapping round it (above it and
                # under the chin: a crescent, never a stroke), and a darker shading round its big dark eyes
                mzc = (mz_x + d * hrx * .28, mz_y + hry * .05)
                dark_m = ellipse(x, y, mzc[0], mzc[1], hrx * .52, hry * .5) & headm
                ring = ellipse(x, y, mzc[0] - d * hrx * .06, mzc[1], hrx * .66, hry * .7) & ~dark_m & headm & (((x - mzc[0]) * d) > -hrx * .55)
                S.put(ring, 'cream', np.where(y < mzc[1] - hry * .1, 3, 2))           # soft: a value step, not a stroke
                S.put(dark_m, 'jerseyd', np.where(y < mzc[1] - hry * .15, 3, 1))
                S.put(ellipse(x, y, hcx + d * hrx * .15, hcy - hry * .25, 4.2, 3.6) & headm, 'jerseyd', 3)
            else:
                part(S, tip, sp['snout'], np.where(y < mz_y - 1, 4, 3))
            S.put(ellipse(x, y, mz_x + d * hrx * .5, mz_y - .5, 1.3, 1.5), 'hoof', 1)
            S.put((np.abs(y - (mz_y + hry * .38)) < .6) & (np.abs(x - (mz_x + d * hrx * .1)) < hrx * .35), 'hoof', 1)   # the mouth line
        elif kind == 'dog':
            part(S, muz, 'doggrey', np.where(y < mz_y, 4, 3))
            S.put(ellipse(x, y, mz_x + d * sp['muzzle'][0] * .75, mz_y - 1.5, 2.2, 1.8), 'hoof', 1)
            S.put(ellipse(x, y, hcx + d * hrx * .25, hcy - hry * .55, 2.4, 1.4), 'doggrey', 3)
        else:
            S.put(ellipse(x, y, mz_x + d * sp['muzzle'][0] * .7, mz_y - .5, 2.0, 1.6), 'hoof', 1)
            S.put(ellipse(x, y, hcx + d * hrx * .1, hcy + hry * .55, 3, 2) & headm, 'cream', 4)      # the pale throat
        ex_, ey_ = hcx + d * hrx * (.15 if kind == 'cow' else .25), hcy - hry * .25
        eye(ex_, ey_, d, shut=(lie and kind == 'dog'), droop=(kind == 'dog'), big=(kind == 'deer' or jersey))
        outside = ~headm
        for far_ in (True, False):
            sgn = -1 if far_ else 1
            if kind == 'dog':
                ep = [(hcx - d * hrx * .35 + sgn * 2, hcy - hry * .65), (hcx - d * hrx * .85 + sgn * 2, hcy - hry * .05 + (1.5 * math.sin(2 * math.pi * t) if walking else 0))]
                limb(S, ep, ew * 1.2, ew * .9, coat, dark=1 if far_ else 0)
            elif kind == 'deer' or pose == 'alert':
                ep = [(hcx - d * hrx * .3 + sgn * 2, hcy - hry * .6), (hcx - d * (hrx * .5 + el * .3) + sgn * 3, hcy - hry - el * .8)]
                limb(S, ep, ew, ew * .55, coat, dark=1 if far_ else 0, clip=outside | (y < hcy - hry * .3))
            else:
                ep = [(hcx - d * hrx * .45, hcy - hry * .45 + sgn * 2.5), (hcx - d * (hrx * .55 + el), hcy - hry * .3 + sgn * 3)]
                limb(S, ep, ew, ew * .6, pts_mat if jersey else coat, dark=1 if far_ else 0, clip=outside)
            if sp['horn'] and not far_:
                limb(S, [(hcx - d * hrx * .15, hcy - hry * .75), (hcx + d * 1, hcy - hry - 4), (hcx + d * 4, hcy - hry - 6)], 3.4, 1.8, sp['horn'], clip=outside)
        if kind == 'dog' and not lie:
            limb(S, [(n0[0] + d * nx_ * .55, n0[1] + ny_ * .55 - 5), (n0[0] + d * nx_ * .45, n0[1] + ny_ * .55 + 5)], 3.4, 3.4, 'collar')
        return finish(S)

    # ---------------------------------------------------------------- S and N: their own key poses
    front = facing == 'S'
    bw = bh * 1.2
    sway = math.sin(2 * math.pi * t) * 1.6 if walking else 0           # the side-to-side of the walk
    roll = math.sin(2 * math.pi * t) * 1.4 if walking else 0           # and the roll over the planted legs
    cx = AX + sway
    by = AY - leg - bh * .45 + bob
    if lie:
        by = AY - bh * .4
    shadow(S, AX + 2, AY + 1, bw * .85, 5)
    bry = bh * .5 + L * .15
    bcy = by - L * .1
    xr = x - roll * (bcy - y) / max(bry, 1)            # rolled: the top swings further than the belly

    S.feet = []

    def legs(xs, yb, dark, ph, clip_, lift_amp):
        for i_, lx in enumerate(xs):
            fo, lift = gait(t + ph[i_]) if walking else (0, 0)
            lift *= lift_amp
            fy_ = AY - lift
            S.feet.append((lx, fy_))
            kx = lx + (1 if lx > cx else -1) * lift * .25
            ky = (yb + fy_) / 2 - lift * .6
            lw = sp['legw']
            m_ = limb(S, [(lx, yb), (kx, ky), (lx, fy_ - lw * .4)], [lw * 1.6, lw * 1.0, lw * .72], None, coat, dark=dark, clip=clip_)
            if jersey or kind == 'dog':
                low = m_ & (y > ky + 1)
                S.mat[low] = S.mid(pts_mat if jersey else 'dogtan')
            hm = sp['hoof'] if kind != 'dog' else 'dogtan'
            part(S, ellipse(x, y, lx, fy_ - 1.6, sp['legw'] * .55, 2.1), hm, (1 if lift > 2 else 3) - (dark if lift <= 2 else 0))

    amp = max(6.5, sp['lift'])
    if lie:
        body = ellipse(xr, y, cx, by, bw * .68, bh * .52)
    else:
        body = ellipse(xr, y, cx, bcy, bw * .56, bry)
        if not front and kind == 'cow':            # from behind, the rump: the hook bones and the pin bones
            for sgn in (-1, 1):
                body |= ellipse(xr, y, cx + sgn * bw * .36, bcy - bry * .52, bw * .2, bry * .3)
    if not lie:
        if front:
            legs([cx - bw * .4, cx + bw * .4], by - bh * .05, 1, [0, .5], None, amp)                 # the hind legs, wide behind
        else:
            legs([cx - bw * .3, cx + bw * .3], by - bh * .25, 1, [.25, .75], None, amp)         # the forelegs, beyond
    vol(S, body, cx - bw * .1, bcy - bry * .25, bw * .7, bry * 1.05, coat)
    if patch and kind == 'cow':
        pz = (vnoise(sp['W'], sp['H'], 9, seed + (7 if front else 9), wrap=False) > .58) & body
        S.put(pz, patch, np.where(S.st >= 4, 4, np.where(S.st <= 2, 2, 3)))
    if kind == 'dog':
        sel = body & (y < bcy) & (S.mat == S.mid(coat))
        S.st[sel] = np.maximum(1, S.st[sel] - 1)
    if lie:
        if front:                                           # Tuck lying, facing you: forepaws out, his head down on them
            for sx_ in (-5, 5):
                part(S, ellipse(x, y, cx + sx_, AY - 2.5, 3.6, 2.6), 'dogtan', 3)
        else:                                               # from behind: the curled back, the tail along the ground
            limb(S, [(cx + bw * .3, AY - 4), (cx + bw * .65, AY - 2), (cx + bw * .4, AY - 1)], 4.2, 2.4, coat)
    else:
        nb = ~body | (y > by + bh * .2)
        if front:
            # the chest under the raised neck, and the forelegs out of it
            part(S, ellipse(xr, y, cx, by + bh * .1, bw * .42, bh * .38) & ~body, coat, 2)
            legs([cx - bw * .2, cx + bw * .2], by + bh * .15, 0, [.25, .75], nb, amp)
        else:
            legs([cx - bw * .3, cx + bw * .3], by + bh * .2, 0, [0, .5], nb, amp)
            tsw = math.sin(2 * math.pi * (t - .25)) * 3 if walking else math.sin(2 * math.pi * t) * 1.5
            ty0 = bcy + bry * .55
            if kind == 'dog':                       # an old dog's tail: low, hanging over the rump, swinging as he goes
                limb(S, [(cx, ty0 - 8), (cx + tsw * .6, ty0 + 2), (cx + tsw * 1.4, ty0 + 9)], [5.0, 4.0, 2.6], None, coat)
                S.put(ellipse(x, y, cx + tsw * 1.4, ty0 + 9.5, 1.6, 1.6), 'dogtan', 4)
            elif kind == 'deer':
                part(S, ellipse(x, y, cx, ty0 - 2, 7, 8), 'cream', 5)
                limb(S, [(cx, ty0 - 9), (cx, ty0 - 3)], 5, 4, coat)
            else:
                limb(S, [(cx, ty0 - 5), (cx + tsw * .5, ty0 + 6), (cx + tsw, ty0 + 14)], 3.2, 2.2, coat)
                part(S, ellipse(x, y, cx + tsw, ty0 + 16, 2.6, 3.6), patch or pts_mat, 2)
            if sp['udder']:
                part(S, ellipse(x, y, cx, by + bh * .55, 6, 3.6) & ~body, sp['snout'], 3)
    # the head and neck
    nod = math.sin(2 * math.pi * t * 2) * 1.0 if walking else 0
    hx_ = cx + roll * .8
    if front:
        if lie:
            hcy = AY - hry * 1.0
        elif pose == 'graze':
            hcy = by + bh * .55
        else:
            # raised off the chest on the neck: the poll level with the back (a cow), well above it (a deer, Tuck)
            hcy = bcy - bry + hry * {'cow': .55, 'dog': .1, 'deer': -.7}[kind] + nod - (6 if pose == 'alert' else 0)
        if not lie and pose == 'graze':        # grazing: the neck runs down from the chest to the head in the grass
            neckm, _ = tube_mask(S, [(hx_, by - bh * .2), (hx_, hcy - hry * .2)], bw * .42, hry * 1.3)
            vol(S, neckm, hx_, (by + hcy) / 2, bw * .4, abs(hcy - by) / 2 + 4, coat)
        if not lie and pose != 'graze':
            neckm, _ = tube_mask(S, [(hx_, by), (hx_, hcy + hry * .5)], bw * .5, hry * 1.5)
            vol(S, neckm, hx_, (by + hcy) / 2, bw * .4, (by - hcy) / 2 + 4, coat)
            if kind == 'deer':
                S.put(neckm & ellipse(x, y, hx_, hcy + hry * 1.4, 4, 5), 'cream', 5)             # the white throat
        for sgn in (-1, 1):                                    # ears (behind the head), horns
            if kind == 'dog':
                limb(S, [(hx_ + sgn * hrx * .6, hcy - hry * .6), (hx_ + sgn * (hrx + 2.5), hcy + 3)], ew * 1.25, ew * .9, coat)
            elif kind == 'deer' or pose == 'alert':
                e0, e1 = (hx_ + sgn * hrx * .55, hcy - hry * .55), (hx_ + sgn * (hrx * .75 + el * .85), hcy - hry - el * .45)
                limb(S, [e0, e1], [ew * 1.1, ew * 1.5], None, coat)
                S.put(ellipse(x, y, (e0[0] + e1[0] * 2) / 3, (e0[1] + e1[1] * 2) / 3 + 1, ew * .42, ew * .36), 'cream', 3)
            else:
                limb(S, [(hx_ + sgn * hrx * .6, hcy - hry * .45), (hx_ + sgn * (hrx + el * .9), hcy - hry * .3)], ew, ew * .6, coat)
            if sp['horn']:
                limb(S, [(hx_ + sgn * hrx * .45, hcy - hry * .75), (hx_ + sgn * (hrx * .85 + 2), hcy - hry * .95), (hx_ + sgn * (hrx * .85 + 4), hcy - hry - 3)], [4.2, 3.2, 2.0], None, sp['horn'])
        if kind == 'cow':
            cran = ellipse(x, y, hx_, hcy - hry * .2, hrx * .95, hry * .8)
            mz_y = hcy + hry * .95
            muz = ellipse(x, y, hx_, mz_y, hrx * .72, hry * .55)
            face = (np.abs(x - hx_) < hrx * (.85 - .15 * np.clip((y - hcy) / hry, 0, 1))) & (y > hcy - hry * .2) & (y < mz_y)
            headm = cran | muz | face
        elif kind == 'deer':                            # a long wedge of a face, the eyes on its sides
            cran = ellipse(x, y, hx_, hcy, hrx * 1.05, hry * .85)
            mz_y = hcy + hry * 1.55
            tt = np.clip((y - hcy) / (mz_y - hcy), 0, 1)
            face = (np.abs(x - hx_) < hrx * (1.0 - .6 * tt)) & (y >= hcy) & (y <= mz_y)
            muz = ellipse(x, y, hx_, mz_y, hrx * .42, hry * .38)
            headm = cran | face | muz
        else:
            headm = ellipse(x, y, hx_, hcy, hrx, hry * 1.05)
            mz_y = hcy + hry * .7
            muz = ellipse(x, y, hx_, mz_y, sp['muzzle'][1] * 1.5, sp['muzzle'][1] * 1.1)
            headm |= muz
        vol(S, headm, hx_, hcy, hrx * 1.3, hry * 1.4, coat)
        if kind == 'cow':
            if patch:
                S.put((vnoise(sp['W'], sp['H'], 7, seed + 13, wrap=False) > .62) & cran, patch, 3)
            tip = muz & (y > mz_y - hry * .15)
            if jersey:
                # a Jersey's face, from the front: the dished brow paler down its middle, darker round the big eyes; a
                # dark rounded muzzle with the pale ring arching over and round it (never a bar)
                S.put(headm & (np.abs(x - hx_) < hrx * .28) & (y > hcy - hry * .7) & (y < mz_y - hry * .6), coat, 4)
                dark_m = ellipse(x, y, hx_, mz_y + hry * .12, hrx * .6, hry * .42) & headm
                ring = ellipse(x, y, hx_, mz_y - hry * .02, hrx * .8, hry * .62) & ~dark_m & headm
                S.put(ring, 'cream', np.where(y < mz_y, 4, 3))
                S.put(dark_m, 'jerseyd', np.where(y < mz_y, 3, 1))
                for sgn in (-1, 1):
                    S.put(ellipse(x, y, hx_ + sgn * hrx * .58, hcy - hry * .3, 4.2, 3.8) & headm, 'jerseyd', 3)
            else:
                part(S, tip, sp['snout'], np.where(y < mz_y + 1, 4, 3))
            for sx_ in (-hrx * .3, hrx * .3):
                S.put(ellipse(x, y, hx_ + sx_, mz_y + hry * .15, 1.2, 1.4), 'hoof', 1)
            for sgn in (-1, 1):
                eye(hx_ + sgn * hrx * .58, hcy - hry * .35, sgn, big=jersey)
        elif kind == 'dog':
            part(S, muz, 'doggrey', np.where(y < mz_y, 4, 3))
            S.put(ellipse(x, y, hx_, mz_y - 1.5, 2.4, 1.8), 'hoof', 1)
            for sgn in (-1, 1):
                S.put(ellipse(x, y, hx_ + sgn * hrx * .45, hcy - hry * .5, 2.2, 1.3), 'doggrey', 3)
                eye(hx_ + sgn * hrx * .45, hcy - hry * .12, shut=lie, droop=True)
            if not lie:
                limb(S, [(hx_ - hrx * .8, hcy + hry * 1.15), (hx_ + hrx * .8, hcy + hry * 1.15)], 3.2, 3.2, 'collar')
        else:
            part(S, muz & (y > mz_y - hry * .5), 'cream', 4)                  # the pale band over the nose
            S.put(ellipse(x, y, hx_, mz_y + .5, 2.4, 1.7), 'hoof', 1)
            S.put((np.abs(x - hx_) < .6) & (y > mz_y + 1) & (y < mz_y + 3), 'hoof', 1)
            for sgn in (-1, 1):
                S.put(ellipse(x, y, hx_ + sgn * hrx * .8, hcy + hry * .05, 2.6, 2.4) & headm, 'cream', 4)   # the pale eye ring
                eye(hx_ + sgn * hrx * .8, hcy + hry * .05, big=True)
    else:
        # from behind: the head at the far end of the raised neck, the poll, ears and horns over the back
        hcy = bcy - bry * .95 + nod - (4 if pose == 'alert' else 0) + (bh * .25 if pose == 'graze' else 0)
        if lie:
            hcy = by - bh * .55
        neckm, _ = tube_mask(S, [(hx_, bcy - bry * .55), (hx_, hcy + hry * .4)], bw * .45, hry * 1.4)
        neckm &= ~body
        vol(S, neckm, hx_, hcy + hry, bw * .4, hry * 1.5, coat)
        for sgn in (-1, 1):
            if kind == 'dog':
                limb(S, [(hx_ + sgn * hrx * .6, hcy - hry * .5), (hx_ + sgn * (hrx + 2), hcy + 3)], ew * 1.25, ew * .9, coat)
            elif kind == 'deer' or pose == 'alert':
                limb(S, [(hx_ + sgn * hrx * .5, hcy - hry * .5), (hx_ + sgn * (hrx * .75 + el * .85), hcy - hry - el * .45)], [ew * 1.1, ew * 1.5], None, coat)
            else:
                limb(S, [(hx_ + sgn * hrx * .7, hcy - hry * .2), (hx_ + sgn * (hrx + el * .9), hcy - hry * .1)], ew, ew * .6, coat)
            if sp['horn']:
                limb(S, [(hx_ + sgn * hrx * .45, hcy - hry * .55), (hx_ + sgn * (hrx * .85 + 2), hcy - hry * .8), (hx_ + sgn * (hrx * .85 + 4), hcy - hry - 2)], [4.2, 3.2, 2.0], None, sp['horn'])
        head = ellipse(x, y, hx_, hcy, hrx, hry) & ~body
        vol(S, head, hx_, hcy, hrx * 1.3, hry * 1.2, coat)
        if lie:      # Tuck lying, from behind: the haunches either side and his tail curled round on the ground before them
            for sgn in (-1, 1):
                part(S, ellipse(x, y, cx + sgn * bw * .4, AY - bh * .32, bw * .27, bh * .3), coat, 3 if sgn < 0 else 2)
            limb(S, [(cx - 2, AY - bh * .3), (cx + bw * .2, AY - 2.5), (cx + bw * .55, AY - 3), (cx + bw * .72, AY - 8)], [5, 4.4, 3.4, 2.4], None, coat)
            S.put(ellipse(x, y, cx + bw * .72, AY - 9, 1.6, 1.6), 'dogtan', 4)
    return finish(S)


# ================================================================ the hens: two legs, the head-bob
HEN_K = 1.28
HENM = (56, 56, 28, 51)                         # the hen's canvas and anchor: 1.28x the r1 hen


def hen(facing='E', t=0.0, clip='walk', seed=0, peck=False):
    """a hen (today's 16x16 -> 44x44 at 2x): a round lit body, the wing folded on it, the tail feathers up, the comb and
    wattle red, yellow legs. Walking, the head holds still in space while the body passes under it, then thrusts forward
    (a bird keeps its eyes steady); the body sways on the planted leg"""
    rng = np.random.RandomState(seed)
    S = Sprite(HENM[0], HENM[1])
    gx_, gy_ = Sprite.grid(S)
    hx0, hy0 = (gx_ - HENM[2]) / HEN_K + 22, (gy_ - HENM[3]) / HEN_K + 40
    S.grid = lambda: (hx0, hy0)                    # draw in the old 44 px hen space, rasterised 1.28x finer
    x, y = S.grid()
    AX, AY = 22, 40
    coat = shifted_ramp('henwhite' if seed % 2 else 'henbrown', seed + 3, hue=5, val=.05, sat=.05)
    walking = clip == 'walk'
    shadow(S, HENM[2] + HEN_K, HENM[3] + .5, 10 * HEN_K, 2.6 * HEN_K)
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
        # the folded wing: one mass with a lit shoulder, and the primaries fanned at its back end as separate tips
        # (r2b: never parallel stripes along it)
        for k in range(3):
            a_ = -d * (.15 + k * .28)
            tx, ty = AX - d * 7.5, by + 2.6 + k * .5
            tip = poly(x, y, [(tx + d * 3, ty - 1.6), (tx - d * 4.2 * math.cos(a_), ty + 4.2 * math.sin(abs(a_)) * .6 + k * .4), (tx + d * 3, ty + 1.4)])
            part(S, tip, coat, 2)
        wing = ellipse(x, y, AX - d * 1.5, by + 1, 6.5, 4.5, rot=-d * .25)
        part(S, wing, coat, 3)
        S.put(wing & ellipse(x, y, AX - d * .2, by - .6, 4.6, 2.4, rot=-d * .25), coat, 4)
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
        # r2b: never a ball on a ball. The body is a pear, broad and low at the hips; the neck's hackles run up into the
        # head in one shape; the wings fold at the sides; from behind the tail fans up as the nearest thing
        hy_ = by - 9.5 + (hoff * .3 if walking else 0)
        body = ellipse(x, y, cx, by + 1, 9.5, 7.8) | ellipse(x, y, cx, by - 4, 6.8, 6)
        neck = poly(x, y, [(cx - 6, by - 3), (cx + 6, by - 3), (cx + 3.6, hy_ + 1), (cx - 3.6, hy_ + 1)])
        vol(S, body | neck, cx, by - 2, 9.5, 11, coat, .16)
        for sgn in (-1, 1):                                    # the folded wings on the sides
            part(S, ellipse(x, y, cx + sgn * 7.2, by + 1.5, 3.2, 5.6, rot=sgn * .2), coat, 3 if sgn < 0 else 2)
        head = ellipse(x, y, cx, hy_, 4.4, 4.2)
        for k in range(3):
            part(S, ellipse(x, y, cx - 1.8 + k * 1.8, hy_ - 4.4 - (k == 1) * .6, 1.3, 2.0), 'comb', 4)
        vol(S, head, cx, hy_, 4.4, 4.2, coat, .18)
        if front:
            part(S, poly(x, y, [(cx - 1.8, hy_ + .5), (cx + 1.8, hy_ + .5), (cx, hy_ + 4)]), 'beak', 4)
            part(S, ellipse(x, y, cx, hy_ + 4.8, 1.3, 1.8), 'comb', 3)
            for ex_ in (-2.4, 2.4):
                S.put(ellipse(x, y, cx + ex_, hy_ - .8, 1.0, 1.1), 'eye', 1)
        else:
            for k, (a_, ln) in enumerate(((-.62, 10), (-.3, 12.5), (0, 13.5), (.3, 12.5), (.62, 10))):   # the tail, fanned up
                tip = (cx + math.sin(a_) * ln, by + 3 - math.cos(a_) * ln)
                limb(S, [(cx + a_ * 2, by + 3), ((cx + tip[0]) / 2, (by + 3 + tip[1]) / 2 - 1), tip], [4.2, 4.6, 2.2], None, coat, dark=1 if k in (0, 4) else 0)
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
        S.put(ellipse(x, y, hx_ + d * 1.5, hy_ - 1, 2.2, 2.2) & head, 'cream', 4)                 # the pale ring round a big eye
        S.put(ellipse(x, y, hx_ + d * 1.5, hy_ - 1, 1.5, 1.6), 'eye', 1)
        S.px(int(hx_ + d * 1.5 - .5), int(hy_ - 2), 'eye', 5)
        S.put(ellipse(x, y, hx_ + d * 4.6, hy_ + .8, .9, .9), 'snout', 3)
        for k in (0, 1):                                       # the ears, back when it runs
            back = stretch * .9
            ea = -math.pi / 2 - d * (.25 + back) + (k - .5) * .2
            limb(S, [(hx_ - d * 1 + (k - .5) * 1.5, hy_ - 3), (hx_ - d * 1 + math.cos(ea) * 10, hy_ - 3 + math.sin(ea) * 10)], 3.2, 2.2, fur, dark=1 - k)
    else:
        front = facing == 'S'
        by = AY - 8 - lift
        for k in (-1, 1):                    # the haunches either side, the long hind feet flat on the ground under them
            part(S, ellipse(x, y, AX + k * 5.5, by + 3.5, 4.4, 4.6), fur, 3 if k < 0 else 2)
            part(S, ellipse(x, y, AX + k * 5.2, AY - 1.6 - lift, 3.0, 1.7), fur, 4 if k < 0 else 3)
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
            part(S, ellipse(x, y, AX - 2.6, AY - 1.8 - lift, 2.0, 1.6) | ellipse(x, y, AX + 2.6, AY - 1.8 - lift, 2.0, 1.6), fur, 4)   # the forepaws, planted
    return finish(S)


# ================================================================ crows: perched, hopping, flying
def crow(pose='perch', t=0.0, facing='E', seed=0):
    """a crow. On a perch (the rail, a post) or the ground, side on: 'perch' (hunched, the toes hooked over the rail),
    'call' (stretched up, the beak open), 'preen' (the head turned back into the wing), 'peck' (tipped forward, the bill
    to the ground), 'hop' (both feet off together). Flying it is seen FROM ABOVE, the way the camera sees it: the wings
    beat through up, level and down, at the level frame fully spread, the primaries spread like fingers, the tail fanned;
    a cold blue sheen on the back"""
    S = Sprite(72, 56)
    x, y = S.grid()
    d = 1 if facing == 'E' else -1
    AX, AY = 36, 50
    fl = shifted_ramp('feather', seed + 17, hue=3, val=.03, sat=.03)
    if pose == 'fly':
        ph = 2 * math.pi * t
        cy = 28 + math.sin(ph) * 1.5
        a = math.sin(ph) * .95                           # the wing's elevation: + raised, - lowered, 0 level
        tail = poly(x, y, [(AX - d * 7, cy - 1.5), (AX - d * 18, cy - 6.5), (AX - d * 20, cy - 2), (AX - d * 20, cy + 2), (AX - d * 18, cy + 6.5), (AX - d * 7, cy + 1.5)])
        part(S, tail, fl, 2)
        for k in (-1, 0, 1):
            S.put(tail & (np.abs((y - cy) - k * 3 * np.abs(x - AX + d * 7) / 12) < .5) & (np.abs(x - AX) > 10), fl, 1)
        for far_ in (True, False):
            sgn = -1 if far_ else 1                      # the far wing reaches up the screen, the near one down it
            span = 23
            tipx = AX - d * 3
            tipy = cy + sgn * span * math.cos(a) - span * math.sin(a) * .65
            wrx, wry = AX + d * 4, cy + sgn * span * .48 * math.cos(a) - span * .48 * math.sin(a) * .65
            # r2b: a BROAD blade, the arm a wide plank of secondaries (its trailing edge scalloped), the hand fingered
            hb = tipy - sgn * 6 * math.cos(a)                                  # where the hand's fingers begin
            inner = poly(x, y, [(AX + d * 5, cy + sgn * 2), (wrx + d * 2, wry), (AX + d * 4, hb), (AX - d * 9, hb + sgn * .5),
                                (AX - d * 11, wry), (AX - d * 10, cy + sgn * 3)])
            for k in range(3):                           # the secondaries' scalloped trailing edge
                sy = cy + sgn * 3 + (wry - cy - sgn * 3) * (k + .5) / 3
                inner |= ellipse(x, y, AX - d * 11, sy, 2.2, abs(wry - cy) / 6 + .8)
            st_w = 2 if far_ else 3
            part(S, inner, fl, st_w)
            for f_ in range(5):                          # the primaries spread like fingers, the leading one longest
                fx0 = AX + d * (3 - f_ * 2.7)
                ln_ = (tipy - hb) * (1.15 - f_ * .1)
                limb(S, [(fx0, hb - sgn * 1), (fx0 + d * (1.2 - f_ * .5), hb + ln_)], [3.2, 1.6], None, fl, dark=1 if far_ else 0)
            lead = inner & (((x - (AX + d * 5)) * d) > -2.2) & (((y - cy) * sgn) > 1)
            S.put(lead, fl, st_w + 1)                    # the leading edge catches the light
        body = ellipse(x, y, AX, cy, 10.5, 4.3)
        vol(S, body, AX, cy, 10.5, 4.3, fl, .2)
        S.put(body & (y < cy - 1) & (np.abs(x - AX) < 7), fl, 4)        # the cold sheen on the back
        hx_ = AX + d * 11
        head = ellipse(x, y, hx_, cy, 4.2, 3.6)
        vol(S, head, hx_, cy, 4.2, 3.6, fl, .2)
        part(S, poly(x, y, [(hx_ + d * 3, cy - 1.6), (hx_ + d * 9, cy + .2), (hx_ + d * 3, cy + 1.6)]), 'iron', 4)
        for sgn in (-1, 1):
            S.px(int(hx_ + d * 1), int(cy + sgn * 2.2), 'linen', 4)
        return finish(S)
    hop = pose == 'hop'
    lift = math.sin(math.pi * (t % 1)) * 6 if hop else 0
    upright = {'perch': .3, 'call': .75, 'preen': .35, 'peck': -.25, 'hop': .3}[pose]
    cy = AY - 13 - lift - (2 if pose == 'call' else 0) + (2 if pose == 'peck' else 0)
    if pose in ('peck', 'hop'):
        shadow(S, AX, AY + .5, 8 - lift * .4, 2.2)
    for k in (0, 1):                                     # the legs; the toes hooked over a rail, flat on the ground
        lx = AX - d * 1 + (k - .5) * 3
        limb(S, [(lx, cy + 6), (lx + d * (2 if hop and lift > 2 else 0), AY - 1 - lift)], 1.7, 1.4, 'iron', dark=1 - k)
        limb(S, [(lx - d * 2.5, AY - lift), (lx + d * 3.5, AY - lift)], 1.3, 1.2, 'iron', dark=1 - k)
        if pose in ('perch', 'call', 'preen'):
            limb(S, [(lx + d * 3.5, AY - .5), (lx + d * 4.2, AY + 1.2)], 1.3, 1.1, 'iron', dark=1 - k)
    tang = -d * (upright * 1.3)
    tail = poly(x, y, [(AX - d * 7, cy + 1), (AX - d * 18, cy + 9 + upright * 6), (AX - d * 16, cy + 12 + upright * 6), (AX - d * 5, cy + 5)])
    part(S, tail, fl, 2)
    body = ellipse(x, y, AX, cy, 11, 7.5, rot=-d * upright)
    vol(S, body, AX, cy, 11, 8, fl, .2)
    S.put(body & (y < cy - 3) & (S.mat == S.mid(fl)), fl, 4)
    wing = ellipse(x, y, AX - d * 2.5, cy + 1, 8.5, 4.8, rot=-d * (upright + .05))
    part(S, wing, fl, 2)
    if pose == 'call':
        hx_, hy_ = AX + d * 8, cy - 11
    elif pose == 'peck':
        hx_, hy_ = AX + d * 12, AY - 5
    elif pose == 'preen':
        hx_, hy_ = AX + d * 4, cy - 7
    else:
        hx_, hy_ = AX + d * 9, cy - 5
    limb(S, [(AX + d * 6, cy - 2), (hx_, hy_ + 1)], 7, 6, fl)
    head = ellipse(x, y, hx_, hy_, 5, 4.6)
    vol(S, head, hx_, hy_, 5, 4.6, fl, .2)
    bd = -d if pose == 'preen' else d                   # preening, the bill turns back into the wing
    if pose == 'call':                                  # the bill open on the caw
        part(S, poly(x, y, [(hx_ + d * 3, hy_ - 2.5), (hx_ + d * 11, hy_ - 4.5), (hx_ + d * 3.5, hy_ + .2)]), 'iron', 4)
        part(S, poly(x, y, [(hx_ + d * 3, hy_ + .8), (hx_ + d * 10, hy_ + 2.5), (hx_ + d * 3, hy_ + 2.4)]), 'iron', 3)
    elif pose == 'peck':
        part(S, poly(x, y, [(hx_ + d * 2.5, hy_ - .5), (hx_ + d * 7, hy_ + 5), (hx_ + d * .5, hy_ + 2.5)]), 'iron', 4)
    else:
        part(S, poly(x, y, [(hx_ + bd * 3.5, hy_ - 2), (hx_ + bd * 11, hy_ + .5 + (3 if pose == 'preen' else 0)), (hx_ + bd * 3.5, hy_ + 2)]), 'iron', 4)
    S.px(int(hx_ + bd * 1.5), int(hy_ - 1.5), 'linen', 5)                                        # the bright, knowing eye
    return finish(S)


# ================================================================ the heron
def heron(pose='stand', facing='E', t=0.0, seed=0, wade=False):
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
            if not wade:
                limb(S, [(fx_ - d * 3, AY - .5), (fx_ + d * 5, AY - .5)], 1.6, 1.2, 'hoof', dark=1 - k)
            else:                                   # wading: the feet under the water, a ring round each leg
                S.put((y > AY - 2.5) & (np.abs(x - fx_) < 2), 'water', 3)
                for r_, st_ in ((4.5, 5), (8.5, 4)):
                    S.put(np.abs(np.hypot(x - fx_, (y - (AY - 1.5)) / .38) - r_) < .7, 'water', st_)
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
    S.put(poly(x, y, [(hx_ + d * 1.5, hy_ - 2.2), (hx_ - d * 6, hy_ - 3.6), (hx_ - d * 6, hy_ - 1.8), (hx_ + d * 1.5, hy_ - .6)]), 'cowblack', 2)   # the black stripe back to the crest
    S.put(ellipse(x, y, hx_ + d * 1.6, hy_ - 1, 1.3, 1.2), 'beak', 5)                                # the pale yellow eye, cold
    S.px(int(hx_ + d * 1.6), int(hy_ - 1), 'eye', 1)
    return finish(S)


# ================================================================ a frog, a fish
def frog(pose='sit', facing='E', seed=0, pad=False):
    """a frog: sitting (the hind legs folded in a Z, the throat puffed) or leaping (the hind legs out straight)"""
    S = Sprite(48, 36)
    x, y = S.grid()
    d = 1 if facing == 'E' else -1
    AX, AY = 24, 32
    fm = shifted_ramp('frog', seed + 9, hue=6, val=.06, sat=.06)
    leap = pose == 'leap'
    lift = 7 if leap else 0
    if pad:                                         # a lily pad on the pond, its notch and veins, a ring of ripple round it
        S.put(np.abs(np.hypot(x - AX, (y - (AY - 1)) / .36) - 17) < .7, 'water', 4)
        lp = ellipse(x, y, AX, AY - 1, 14, 5) & ~poly(x, y, [(AX, AY - 1), (AX + d * 14, AY - 4), (AX + d * 14, AY + 1)])
        ang = np.arctan2((y - (AY - 1)) / .36, x - AX)
        st_ = np.where(((x - AX) * .5 + (y - AY)) < -2, 4, 3)
        part(S, lp, 'lily', st_)
        for va in (-2.4, -1.2, 0.3, 1.6, 2.7):
            S.put(lp & (np.abs(ang - va) < .05) & (np.hypot(x - AX, (y - (AY - 1)) / .36) > 2.5), 'lily', 2)
    else:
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
    S.put(ellipse(x, y, ex_ + d * .5, ey_, 1.5, 1.3), 'beak', 4)                 # a gold eye, the pupil a dark bar
    S.put((np.abs(y - ey_) < .6) & (np.abs(x - (ex_ + d * .5)) < 1.4), 'eye', 1)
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
        rot = math.atan2(-math.pi * 30 * math.cos(math.pi * q), 36)     # the head leads: up out of the water, over, down in
        L = 26
        body = ellipse(x, y, fx_, fy_, L * .55, 6, rot=rot)
        tail = poly(x, y, [(fx_ - math.cos(rot) * L * .5, fy_ - math.sin(rot) * L * .5), (fx_ - math.cos(rot) * L * .95 - math.sin(rot) * 4, fy_ - math.sin(rot) * L * .95 + math.cos(rot) * 4),
                           (fx_ - math.cos(rot) * L * .95 + math.sin(rot) * 4, fy_ - math.sin(rot) * L * .95 - math.cos(rot) * 4)])
        part(S, tail, fm, 2)
        vol(S, body, fx_, fy_, L * .55, 6, fm, .2)
        nrm = (-(x - fx_) * math.sin(rot) + (y - fy_) * math.cos(rot))     # across the body: the back dark, the belly pale
        S.put(body & (nrm < -1.5), fm, 2)
        S.put(body & (nrm > 2.5), fm, 5)
        fin = poly(x, y, [(fx_ - math.sin(rot) * -5, fy_ + math.cos(rot) * -5), (fx_ - math.cos(rot) * 5 + math.sin(rot) * 9, fy_ - math.sin(rot) * 5 - math.cos(rot) * 9), (fx_ - math.cos(rot) * 7 + math.sin(rot) * 5, fy_ - math.sin(rot) * 7 - math.cos(rot) * 5)])
        part(S, fin, fm, 2)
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
    """its head, as TODAY's: a wide pumpkin lit as a ball, its ribs as grooves bowing with the form, a short dark stem; the
    carved face lit from inside: two tall narrow eyes slanted DOWN toward the middle (the inner corner low, a scowl, never
    '^^'), the right a little higher than the left (the head is cocked), and a wide jagged grin low on the pumpkin, turned
    up at its ends, with teeth hanging into it. The cut's thickness shows on its lower right. N: the back and the stem"""
    x, y = S.grid()
    head = ellipse(x, y, cx, cy, rx, ry)
    # TODAY's values (A0 r2b): a brown-orange rind in masses: base step 2, a lit shape (3) at the upper left, one small
    # highlight (4: #b06a34, value .69, never over .70), a shade crescent (1) on the lower right. The carved cuts are
    # the brightest thing on it.
    st = np.full(head.shape, 2, np.int8)
    st[ellipse(x, y, cx - rx * .3, cy - ry * .3, rx * .55, ry * .45)] = 3
    st[ellipse(x, y, cx - rx * .45, cy - ry * .48, rx * .18, ry * .12)] = 4
    st[~ellipse(x, y, cx - rx * .15, cy - ry * .15, rx * .9, ry * .82) & (((x - cx) * .5 + (y - cy)) > -ry * .2)] = 1
    mot = vnoise(S.w, S.h, 5, seed + 31, wrap=False)                 # an old, mottled rind (blotches, never a dither)
    st = np.where((mot > .68) & (st > 1), st - 1, st)
    part(S, head, 'hpump', st)
    off = 0 if facing in ('S', 'N') else (.38 if facing == 'E' else -.38)
    for g in (-.7, -.36, 0.0, .36, .7):
        gx = g + off
        if abs(gx) > .95:
            continue
        xs = cx + gx * rx * np.sqrt(np.clip(1 - ((y - cy) / ry) ** 2, 0, 1))
        gm = head & (np.abs(x - xs) < .8) & (np.abs(y - cy) < ry - 3)
        S.st[gm] = np.maximum(1, S.st[gm] - 1)
    limb(S, [(cx - 1, cy - ry + 3), (cx + 1, cy - ry - 5), (cx + 7, cy - ry - 8)], [9, 7, 4], None, 'pstem')   # the stem
    if facing == 'N':
        return head
    lit = 5 if night else 4
    faces = []

    def tri(ax_, ay_, ox_, oy_, ix_, iy_):
        return poly(x, y, [(ax_, ay_), (ox_, oy_), (ix_, iy_)])
    c = math.cos(tilt)
    if facing == 'S':
        # today's eyes, doubled: apex top and a little outward, the base running DOWN to the inner corner
        faces.append(tri(cx - 21, cy - 7, cx - 28, cy + 10, cx - 5, cy + 17))
        faces.append(tri(cx + 19, cy - 10, cx + 26, cy + 7, cx + 4, cy + 15))
        top = [(-28, 17), (-21, 19), (-15, 19), (-12, 25), (-7, 25), (-4, 19), (5, 19), (8, 24), (11, 17), (17, 15), (22, 12), (27, 7)]
        bot = [(26, 13), (21, 21), (13, 27), (4, 30), (-3, 30), (-6, 27), (-9, 30), (-15, 29), (-22, 26), (-27, 21)]
        faces.append(poly(x, y, [(cx + a_, cy + b_) for a_, b_ in top + bot]))
    else:
        d = 1 if facing == 'E' else -1
        ex_ = cx + d * rx * .5
        faces.append(poly(x, y, [(ex_ - d * 4, cy - 5), (ex_ - d * 6, cy + 10), (ex_ + d * 9, cy + 13)]))
        top = [(.05, 21), (.25, 23), (.38, 23), (.45, 27), (.55, 22), (.7, 19), (.86, 12)]
        bot = [(.84, 16), (.7, 24), (.5, 28), (.3, 29), (.1, 26), (.02, 23)]
        faces.append(poly(x, y, [(cx + d * rx * a_, cy + b_) for a_, b_ in top + bot]))
    allf = np.zeros_like(head)
    for fm in faces:
        allf |= fm & head
    # the candle shows through the thin rind round the cuts: a warm halo below and beside them
    halo = nd.binary_dilation(allf, iterations=3) & ~allf & head & (y > cy - ry * .4)
    S.st[halo] = np.maximum(S.st[halo], 4 if night else 3)            # the candle through the rind, never over step 4
    for fm in faces:
        fm &= head
        core = nd.binary_erosion(fm)
        S.put(fm, 'glow', lit - 1)
        S.put(core, 'glow', lit)                               # a bright core, the cut edge a step down
        rim = fm & ~core
        lower = rim & (((x - cx) * .5 + (y - cy)) > 0)
        S.put(lower, 'glow', 2)                                # the cut wall, lower right, lit orange by the candle
    return head


def hollow(facing='S', t=0.0, clip='idle', night=False, seed=0):
    """THE HOLLOW, same creature, same look as TODAY's (spr/lpc/hollow.png, doubled): a wide pumpkin on a bare stick neck;
    a shroud hung from a NARROW neck point, the shoulders sagging steeply into it, flaring to a torn hem of rags of varied
    length; long sleeves along its sides with pale claws out of them; stick legs under the hem. S/N walks swing the arms
    and lift the legs; the shroud lags and swings behind the body"""
    S = Sprite(HW, HH)
    x, y = S.grid()
    AX, AY = HAX, HAY
    walking = clip == 'walk'
    ph = 2 * math.pi * t
    bob = -2.5 * abs(math.cos(ph)) if walking else -1.0 * math.sin(ph)
    sway = math.sin(ph) * (2.4 if walking else .8)
    shadow(S, AX + 4, AY + 1, 36, 6, a=.5)
    side = facing in ('E', 'W')
    d = 1 if facing in ('E', 'S') else -1
    rng = np.random.RandomState(seed + (5 if facing != 'N' else 16))       # from behind, its own rags
    coat_l = shifted_ramp('hcoat', 3, hue=3, val=.03, sat=.03)
    cxo = AX + sway
    neck_y = 128 + bob                  # where the shroud hangs from the stick neck
    hem_y = 268 + bob
    lag = (-d * 5 if (walking and side) else 0) - math.sin(ph - .9) * (3.5 if walking else 1.0)   # the cloth trails the body
    # ---- the legs: bare sticks under the hem, a knot at the knee; the swing leg lifts and bends
    legs = []
    for (k, phs) in ((0, 0.0), (1, .5)):
        fo, lift = gait(t + phs) if walking else ((.12 if k else -.12) * (1 if side else 0), 0)
        if side:
            hx_ = AX + (k - .5) * 5
            fx_ = hx_ + d * fo * 26
            fy_ = AY - lift * 10
            kx_, ky_ = ik(hx_, 250 + bob, fx_, fy_ - 6, 48, 48, d)
        else:
            hx_ = AX + (k - .5) * 20 + sway * .5
            fx_ = AX + (k - .5) * 21 + sway * .2
            fy_ = AY - lift * 9
            kx_, ky_ = (hx_ + fx_) / 2 + (k - .5) * lift * 2, (250 + bob + fy_) / 2 - lift * 3
        legs.append(((hx_, 250 + bob), (kx_, ky_), (fx_, fy_), k, lift))
    S.feet = [(l_[2][0], l_[2][1]) for l_ in legs]
    for (hp_, kn_, ft_, k, lift) in legs:
        dark = 1 if ((side and k == 0) or (not side and lift > .3)) else 0
        limb(S, [hp_, kn_, (ft_[0], ft_[1] - 3)], [8, 7, 6], None, 'stick', dark=dark)
        part(S, ellipse(x, y, kn_[0], kn_[1], 4.5, 3.5), 'stick', 3 - dark)                     # the knot at the knee
        if side:                                                                               # today's L-shaped foot
            limb(S, [(ft_[0], ft_[1] - 3), (ft_[0] + d * 9, ft_[1] - 2)], 6, 5, 'stick', dark=dark)
        else:
            part(S, poly(x, y, [(ft_[0] - 3.5, ft_[1] - 5), (ft_[0] + 3.5, ft_[1] - 5), (ft_[0], ft_[1])]), 'stick', 2 - dark)

    # ---- the arms: long sleeves hung from the sagging shoulders, the claws out of the cuffs
    def arm(sgn, far_):
        if walking:
            sw = math.sin(ph + (0 if sgn > 0 else math.pi))        # opposite the leg on its side
        else:
            sw = math.sin(ph + sgn) * .25
        if side:
            sh = (AX + d * (-4 if far_ else 4), 150 + bob)
            hd = (sh[0] + d * sw * 16, 258 + bob - abs(sw) * 4)
        else:
            sh = (cxo + sgn * 15, 158 + bob)
            hd = (cxo + sgn * (50 + sw * 3), 258 + bob - sw * 5)
        mid_ = ((sh[0] + hd[0]) / 2 + (sgn * 3 if not side else -d * 2), (sh[1] + hd[1]) / 2)
        dark = 1 if far_ else 0
        cuff = (hd[0] + (hd[0] - mid_[0]) * -.12, hd[1] - 8)
        sleeve, _ = tube_mask(S, [sh, mid_, cuff], [14, 18, 21], None)
        if not side:      # the sleeve never rises out of the shroud's sloping shoulder: no square shoulders
            hw_s = np.interp(y - neck_y, [0, 8, 16, 24, 32, 40, 48, 56, 64], [12, 15, 20, 27, 32, 36, 40, 43, 45])
            sleeve &= (np.abs(x - cxo) <= hw_s + 2) | (y > neck_y + 70)
        # a ragged cuff: the sleeve's end torn into two or three tongues of different length
        tongues = np.zeros_like(sleeve)
        for j, (dx_, ln) in enumerate(((-7, 10), (0, 15), (7, 7))):
            tongues |= poly(x, y, [(cuff[0] + dx_ - 4, cuff[1] - 2), (cuff[0] + dx_ + 4, cuff[1] - 2), (cuff[0] + dx_ + sgn * 1, cuff[1] + ln + 2 * math.sin(ph + j))])
        sl = sleeve | tongues
        xn_ = (x - mid_[0]) * (1 if not side else 1)
        st_ = np.where(xn_ < -4, 3, np.where(xn_ > 4, 1, 2)) - dark
        part(S, sl, coat_l, np.clip(st_, 1, 5))
        # the claws: four long pale fingers, curled a little, the knuckles lit
        part(S, ellipse(x, y, hd[0], hd[1] + 1, 5.5, 5), 'bone', 3 - dark)
        for f_ in range(4):                       # long fingers fanned and hooked at the tips, the knuckles lit
            ang = math.pi / 2 + (f_ - 1.5) * .34 + (math.sin(ph * 2 + f_) * .06 if clip == 'idle' else 0) + (-sgn * .12 if not side else 0)
            ln = 26 + (f_ % 2) * 6 - (5 if f_ in (0, 3) else 0)
            p0 = (hd[0] + math.cos(ang) * 3, hd[1] + 2 + math.sin(ang) * 3)
            p1 = (hd[0] + math.cos(ang) * ln * .55, hd[1] + math.sin(ang) * ln * .55)
            hook = 1 if math.cos(ang) <= 0 else -1
            p2 = (hd[0] + math.cos(ang) * ln + hook * 3, hd[1] + math.sin(ang) * ln - 3)
            limb(S, [p0, p1, p2], [4.4, 3.4, 1.8], None, 'bone', dark=dark)
            part(S, ellipse(x, y, p1[0], p1[1], 2.2, 2.0), 'bone', 5 - dark)
        S.put(sl & (y < cuff[1] + 6) & (y > cuff[1] - 14), coat_l, np.clip(st_, 1, 5))         # the cuff over the wrist

    if side:
        arm(1, True)
    # ---- the shroud: TODAY's profile (half-widths doubled), from a narrow neck point, steep sagging shoulders, a torn hem
    prof_y = np.array([0, 8, 16, 24, 32, 40, 48, 56, 64, 72, 88, 104, 120, 140])
    prof_w = np.array([12, 15, 20, 27, 32, 36, 40, 43, 45, 46, 47, 49, 51, 54], float)
    if side:
        prof_w = prof_w * .7
    yy = y - neck_y
    tt_ = np.clip(yy / (hem_y - neck_y), 0, 1)
    shift = lag * tt_ ** 1.6                                   # the lower cloth trails more than the top
    hw = np.interp(yy, prof_y, prof_w)
    if side:
        cxs = cxo - d * 6 * tt_
    else:
        cxs = cxo
    xl = x - cxs - shift
    body = (np.abs(xl) <= hw) & (yy >= 0) & (y <= hem_y + 4)
    # rags of varied length and spacing, never an even sawtooth
    xs_ = np.cumsum(np.r_[0, 6 + rng.rand(9) * 12])
    xs_ = xs_ / xs_[-1] * 2 - 1
    hem_m = np.zeros_like(body)
    xsn = xl / np.maximum(hw, 1)
    for i in range(len(xs_) - 1):
        a_, b_ = xs_[i], xs_[i + 1]
        ln = 8 + rng.rand() ** 1.2 * 28 + (12 if i in (1, 7) else 0)
        tip = a_ + (b_ - a_) * (.35 + rng.rand() * .3)
        wig = math.sin(ph + i * 1.7) * (2.2 if walking else .8)
        sel = (xsn >= a_) & (xsn < b_)
        prof = np.where(xsn < tip, (xsn - a_) / max(tip - a_, 1e-3), (b_ - xsn) / max(b_ - tip, 1e-3))
        prof = np.clip(prof, 0, 1)
        hem_m |= sel & (y > hem_y) & (y <= hem_y + 2 + ln * prof ** 1.6 + wig * prof)      # a broad rag to a ragged point
    shroud = (body & (y <= hem_y)) | (hem_m & (np.abs(xl) <= hw + 2))
    # soft curved folds: darker tapering shapes that rise from the notches of the hem to varied heights, bowing with the lag
    # TODAY's values (A0 r2b): near-black indigo (base step 2, #221e29), the shade side 1; violet ONLY on the lit rim
    st = np.full(shroud.shape, 2, np.int8)
    st[xsn < -.3] = 3
    st[xsn > .45] = 1
    rim_ = shroud & ~nd.binary_erosion(shroud, iterations=2) & (xsn < -.5) & (yy > 6)
    back = facing == 'N'
    folds = ((-.45, .35), (-.08, .55), (.3, .2), (.62, .5), (-.7, .7)) if not back else ((-.55, .5), (-.25, .25), (.2, .4), (.5, .6), (.05, .75))
    for i, (fx_, top_) in enumerate(folds):
        ft = np.clip((yy / (hem_y - neck_y) - top_) / (1 - top_), 0, 1)
        cxf = fx_ + .05 * math.sin(ph + i) * ft + .04 * np.sin(yy / 30 + i)
        fold = (np.abs(xsn - cxf) < .015 + .05 * ft) & (ft > 0)
        st[fold] = np.minimum(st[fold], 1)
        st[fold & (np.abs(xsn - cxf) < .015 + .02 * ft) & (ft > .5)] = 0
    if facing == 'S':
        st[(np.abs(xl - 1.5 * np.sin(yy / 40)) < .8) & (yy > 10)] = 0                  # the parting down the front
    if back:
        # its own back: the stick spine presses a ridge down from the neck, and the cloth hangs off the shoulder
        # blades in two sagging drapes toward the middle
        sp_ = (np.abs(xl - 1.2 * np.sin(yy / 30)) < 1.2) & (yy > 6) & (yy < 104)
        st[sp_] = 3
        st[(np.abs(xl - 1.2 * np.sin(yy / 30) - 1.8) < .7) & (yy > 6) & (yy < 104)] = 1
        for sgn in (-1, 1):
            dr = np.abs((yy - 40) - .018 * (xl - sgn * 18) ** 2) < 1.0
            st[dr & (np.abs(xl - sgn * 14) < 16) & (yy > 24)] = 1
    part(S, shroud, coat_l, st)
    S.put(rim_, 'hcoatl', np.where(xsn < -.85, 5, 4))          # today's violet catch-light, on the lit rim only
    # tears: a few irregular slits with the dark beyond, and one rip climbing from the hem; no round holes
    tears = ((-.42, .62, 22, .25), (.38, .4, 14, -.3), (.1, .78, 30, .1)) if facing != 'N' else ((.45, .66, 26, -.2), (-.2, .45, 12, .35), (-.6, .82, 20, .05), (.15, .9, 14, -.1))
    for (tx_, ty_, ln_, ang_) in tears:
        t0 = (tx_, ty_)
        ccx = cxo + t0[0] * np.interp(t0[1] * (hem_y - neck_y), prof_y, prof_w) + lag * t0[1] ** 1.6
        ccy = neck_y + t0[1] * (hem_y - neck_y)
        u = (x - ccx) * math.cos(ang_) - (y - ccy) * math.sin(ang_)
        v = (x - ccx) * math.sin(ang_) + (y - ccy) * math.cos(ang_)
        wv = 2.0 * np.clip(1 - (v / (ln_ / 2)) ** 2, 0, 1) ** .7 * (1 + .25 * np.sin(v * .5 + tx_ * 9))
        slit = shroud & (np.abs(u) < wv) & (np.abs(v) < ln_ / 2)
        S.put(slit, coat_l, 0)
        S.put(shroud & (np.abs(u - wv - .8) < .8) & (np.abs(v) < ln_ / 2 - 1), coat_l, 3)   # the torn edge catches the light
    if side:
        arm(1, False)
    else:
        arm(-1, False)
        arm(1, False)
    # ---- the neck: a bare stick out of the shroud; the head on it, cocked
    hx_ = AX + (d * 3 if side else 0) + sway * .6
    hy_ = 54 + bob
    limb(S, [(cxo, neck_y + 8), (hx_, hy_ + 26)], [11, 10], None, 'stick')
    if facing != 'N':                                          # the clasp gathering the shroud at the neck (front only)
        part(S, poly(x, y, [(cxo - 12, neck_y), (cxo + 12, neck_y), (cxo + 9, neck_y + 8), (cxo - 9, neck_y + 8)]), coat_l, 2)
    else:                                                      # from behind: the cloth bunched round the stick, creases fanning
        for a_ in (-.9, -.35, .35, .9):
            S.put(shroud & (np.abs((x - cxo) - a_ * (y - neck_y) * .9) < .7) & (y > neck_y + 2) & (y < neck_y + 16), coat_l, 0)
    pumpkin_head(S, hx_, hy_, 39, 29, facing, night, seed, tilt=(.25 if clip == 'idle' else 0) * math.sin(ph))
    return finish(S)


# ================================================================ THE GHOUL (the No. 9's keeper): its locked look, at 2x
GAX0, GAY0 = 54, 122                             # the rig's own space: today's 54x64 cell, anchor 27,61, doubled
GHOUL_K = 1.3                                    # r2b: drawn 1.3x finer, a brute of TODAY's stature (1.42 of the player)
GW, GH, GAX, GAY = 140, 166, 70, 159             # the frame it is rasterised into


def ghoul(facing='S', t=0.0, clip='idle', seed=0, gore='low'):
    """the ghoul keeps its look: a man gone wrong, hunched, the neck long and pushed forward, the jaw hanging too low,
    lank black hair, sallow grey skin, a torn black shirt, dark trousers, bare feet, arms too long with long claws. Its
    own palette (r2b): black, sallow grey and red, never the Hollow's violet.
    It THREATENS (r2b): it leans in toward you and reaches, the elbows out, the forearms raised, the hands open at chest
    height with the claws spread and flexing; the head hangs forward, off to one side and cocked.
    Two gore levels (the owner's ruling: gore is allowed on adult creatures; the game has gore levels):
      gore='full' (the FULL gore setting) is its LOCKED look: a D-shaped hole torn in the chest beside the breastbone, its
        edge ragged, the shirt's torn teeth hanging over it, ribs curving out in the wet dark, blood run down the shirt in
        drips; a red mouth and red-tipped claws.
      gore='low' (the LOW gore setting) implies it: the shirt torn in the same D and soaked dark, a grey glimpse of skin,
        the mouth a dark hollow, no wound, no bright blood.
    Facing S and N the hunch holds: the head dropped forward into high rounded shoulders; from behind a hump, the elbows
    out. Walking it lurches: a short stance push and a long low swing, the body rolling over the planted leg, the reach
    held, the head a beat behind the body"""
    S = Sprite(GW, GH)
    gx_, gy_ = Sprite.grid(S)
    X0, Y0 = (gx_ - GAX) / GHOUL_K + GAX0, (gy_ - GAY) / GHOUL_K + GAY0
    S.grid = lambda: (X0, Y0)                     # draw in the rig's own space, rasterised GHOUL_K finer
    x, y = S.grid()
    AX, AY = GAX0, GAY0
    to_px = lambda xo, yo: (GAX + (xo - GAX0) * GHOUL_K, GAY + (yo - GAY0) * GHOUL_K)
    S_px = lambda xo, yo, m_, st_: S.px(int(to_px(xo, yo)[0]), int(to_px(xo, yo)[1]), m_, st_)
    walking = clip == 'walk'
    ph = 2 * math.pi * t
    bob = -1.6 * abs(math.cos(ph)) if walking else -.9 * math.sin(ph)
    side = facing in ('E', 'W')
    d = 1 if facing in ('E', 'S') else -1
    sway = (math.sin(ph) * 2.0 if walking else math.sin(ph) * .5) if not side else 0
    shadow(S, GAX + 2 * GHOUL_K, GAY + GHOUL_K, 19 * GHOUL_K, 4 * GHOUL_K, a=.5)
    hip_y = AY - 44 + bob
    sh_y = AY - 82 + bob + (0 if side else 8)       # facing you it leans in: the torso shortens toward the camera
    lean = 16 if side else 0
    bx = AX + sway
    shx = AX + d * lean if side else bx + sway * .5
    legs = []
    for (k, phs) in ((0, 0.0), (1, .5)):
        fo, lift = gait(t + phs, stance=.5) if walking else ((.2 if k else -.2), 0)
        if side:
            hx_ = AX + (k - .5) * 3
            fx_ = hx_ + d * fo * 14
            fy_ = AY - lift * 6
            kx_, ky_ = ik(hx_, hip_y, fx_, fy_ - 3, 23, 23, d)
        else:
            hx_ = bx + (k - .5) * 16
            fx_ = AX + (k - .5) * 20
            fy_ = AY - lift * 7
            kx_, ky_ = (hx_ + fx_) / 2 + (k - .5) * 3 * (1 + lift), (hip_y + fy_) / 2 - lift * 3
        legs.append(((hx_, hip_y), (kx_, ky_), (fx_, fy_), k))
    S.feet = [to_px(l_[2][0], l_[2][1]) for l_ in legs]
    for (hp_, kn_, ft_, k) in legs:
        dark = 1 if (k == 0 if side else k == 1) else 0
        limb(S, [hp_, kn_, (ft_[0], ft_[1] - 3)], [11, 9, 7], None, 'gtrous', dark=dark)
        part(S, ellipse(x, y, ft_[0] + (d * 3 if side else 0), ft_[1] - 2, 5 if side else 3.8, 2.6), 'gskin', 3 - dark)
    claw = 'blood' if gore == 'full' else 'hair'

    def arm(sgn, far_):
        # the reach: the elbow out, the forearm raised toward its prey, the hand open, the claws spread and flexing
        flex = math.sin(ph * (1 if walking else 2) + sgn) * .12
        sw = -gait(t + (0 if sgn > 0 else .5) - .1, stance=.5)[0] * 3 if walking else math.sin(ph + sgn) * 1.0
        dark = 1 if far_ else 0
        if side:
            s0 = (shx - d * 2 + (2 if far_ else -2), sh_y + 6)
            el = (shx + d * (4 if far_ else 7), sh_y + 21 + sw * .3)
            hd = (shx + d * (20 + sw - (4 if far_ else 0)), sh_y + 13 + (3 if far_ else 0) - sw * .4)
            base_a = 0.0 if d > 0 else math.pi
            fan = [(base_a + d * (.15 + i * .28 + flex), 12 + (i == 1) * 3) for i in range(4)]
        elif facing == 'S':
            s0 = (shx + sgn * 17, sh_y + 6)
            el = (bx + sgn * 29, sh_y + 25 + sw * .5)                   # the elbows low and out,
            hd = (bx + sgn * 23 + sw * .3, sh_y + 13 - sw * .6)          # the forearms up: the hands raised at its chest
            base_a = math.pi / 2 + sgn * .7
            fan = [(base_a + (i - 1.5) * (.36 + flex), 13 + (i in (1, 2)) * 3) for i in range(4)]
        else:                                                              # from behind, reaching away: the elbows out
            s0 = (shx + sgn * 17, sh_y + 6)
            el = (bx + sgn * 28, sh_y + 21)
            hd = (bx + sgn * 12, sh_y + 14)
            base_a = -math.pi / 2 + sgn * .4
            fan = [(base_a + (i - 1.5) * .3, 9) for i in range(4)]
        limb(S, [s0, el], [8.5, 6.5], None, 'gshirt', dark=dark)
        limb(S, [el, hd], [6.5, 5], None, 'gskin', dark=dark)
        part(S, ellipse(x, y, hd[0], hd[1], 4.2, 3.6), 'gskin', 3 - dark)
        for (a_, ln) in fan:
            p1 = (hd[0] + math.cos(a_) * ln * .55, hd[1] + math.sin(a_) * ln * .55)
            tip = (hd[0] + math.cos(a_ + .25 * (1 if math.cos(a_) >= 0 else -1)) * ln, hd[1] + math.sin(a_ + .25) * ln)
            limb(S, [hd, p1, tip], [3.0, 2.2, 1.2], None, 'gskin', dark=dark)
            S.put(ellipse(x, y, tip[0], tip[1], 1.1, 1.6), claw, 2)                                 # the claws
    if facing == 'N':                       # from behind the forearms reach away, under the body's hump
        arm(-1, False)
        arm(1, False)
    # the torso, hunched
    if side:
        torso, _ = tube_mask(S, [(AX, hip_y), ((AX + shx) / 2, (hip_y + sh_y) / 2), (shx, sh_y + 4)], 16, 21)
        torso |= ellipse(x, y, shx - d * 7, sh_y + 2, 12, 9)                               # the hump of the back
        tst = np.where((x - AX) * d < -2, 2, 3)
    else:
        torso, _ = tube_mask(S, [(bx, hip_y), (bx + sway * .3, (hip_y + sh_y) / 2), (shx, sh_y + 4)], 18, 28)
        for sgn in (-1, 1):
            torso |= ellipse(x, y, shx + sgn * 11, sh_y + 3, 9.5, 8)
        if facing == 'N':
            torso |= ellipse(x, y, shx, sh_y - 1, 13, 10)
        tst = np.where(x - bx < -4, 4, np.where(x - bx > 6, 2, 3))
    part(S, torso, 'gshirt', tst)
    if facing != 'N':
        nz = vnoise(GW, GH, 4, seed + 21, wrap=False)
        if side:                # side on, the D's straight edge is the chest's front, its curve back over the ribs
            x_e, cys, wd, hh, sg = (AX + shx) / 2 + d * 6, (hip_y + sh_y) / 2 + 1, 6.5, 10, -d
        else:                   # facing you, the straight edge down the breastbone, the curve out over its left ribs
            x_e, cys, wd, hh, sg = bx + 1, (hip_y + sh_y) / 2 + 3, 9.5, 11.5, 1
        u = (x - x_e) * sg
        ang = np.arctan2((y - cys) / hh, u / wd)
        rag = 1 + .13 * np.sin(ang * 7 + seed * 1.3 + 1) + .07 * np.sin(ang * 15 + 2)
        hole = torso & (u >= .8 * np.sin(y * 1.7 + seed)) & ((u / wd) ** 2 + ((y - cys) / hh) ** 2 <= rag ** 2)
        soak = torso & ~hole & (((u - wd * .4) / (wd + 2.5)) ** 2 + ((y - cys - 5) / (hh + 5)) ** 2 <= 1) & (nz > .45)
        if gore == 'full':
            # FULL GORE (the locked look)
            S.put(soak, 'blood', 2)                                                         # one soaked mass, no speckle
            S.put(hole, 'blood', 1)                                                         # the wet dark inside
            S.put(hole & (u < wd * .45) & (y < cys), 'blood', 3)                            # wet red catching the light
            for i in range(3):                                                              # ribs curving out and down
                yr = cys + (-.5 + i * .45) * hh + (np.clip(u, 0, None) / wd) ** 1.5 * hh * .3
                rib = hole & (np.abs(y - yr) < .8) & (u > 1.5) & (u < wd * (.95 - .1 * i))
                S.put(rib, 'bone', np.where(u < wd * .4, 4, 3))
                S.put(hole & (np.abs(y - yr - 1.3) < .5) & (u > 1.5) & (u < wd * .9), 'blood', 0)
            for (wx, wy) in ((1.5, -6), (3, 1)):
                S_px(x_e + sg * wx, cys + wy, 'blood', 5)
            # the shirt's torn teeth hang over the curved edge
            for a_ in (-1.1, -.4, .3, 1.0):
                ex, ey = x_e + sg * wd * math.cos(a_) * 1.05, cys + hh * math.sin(a_) * 1.05
                tooth = poly(x, y, [(ex - 2.2, ey - 1.5), (ex + 2.2, ey - 1.5), (ex - sg * wd * .25 * math.cos(a_), ey + 2.5)])
                S.put(tooth & torso, 'gshirt', 2)
            for j, (dx_, ln) in enumerate(((1, 14), (4, 8), (6.5, 17))):                   # drips down the shirt
                x0 = x_e + sg * dx_
                y0 = cys + hh * .85
                drip = torso & (np.abs(x - x0 - .3 * np.sin((y - y0) / 3)) < (1.1 if j % 2 else .8)) & (y > y0) & (y < y0 + ln)
                S.put(drip, 'blood', 2)
                S.put(torso & ellipse(x, y, x0, y0 + ln, 1.3, 1.6), 'blood', 3)
        else:
            # LOW GORE: the shirt torn in the same D and soaked dark; a grey glimpse of skin; no wound, no red
            S.put(soak, 'stain', np.where(nz > .62, 1, 2))
            S.put(hole, 'gskin', 1)
            S.put(hole & (u < wd * .5) & (y < cys), 'gskin', 2)
            S.put(hole & ~nd.binary_erosion(hole), 'gshirt', 0)
    wx0 = AX if side else bx
    part(S, (x > wx0 - 15) & (x < wx0 + 15) & (np.abs(y - hip_y) < 3) & torso, 'gtrous', 2)      # the waistband
    if side:
        arm(1, True)
    # the neck pushed forward, the head hanging from it, cocked, off to one side
    nodb = math.sin(ph - 1.0) * 1.5 if walking else math.sin(ph - .6) * .6
    if side:
        hx_, hy_ = shx + d * 16, sh_y - 5 + nodb
        limb(S, [(shx, sh_y + 2), (hx_ - d * 4, hy_ + 4)], 9, 7, 'gskin')
    else:
        hx_, hy_ = shx - 4 + sway * .4, sh_y - 2 + nodb
        if facing == 'S':
            limb(S, [(shx + 3, sh_y + 3), (hx_ + 1, hy_ + 5)], 9, 7, 'gskin')
    head = ellipse(x, y, hx_, hy_, 9, 10)
    if facing == 'N':
        hang = poly(x, y, [(hx_ - 9, hy_ - 4), (hx_ + 9, hy_ - 4), (hx_ + 10, hy_ + 7), (hx_ + 6, hy_ + 12), (hx_ + 3, hy_ + 8),
                           (hx_ + 1, hy_ + 14), (hx_ - 3, hy_ + 9), (hx_ - 6, hy_ + 12), (hx_ - 10, hy_ + 6)])
        hm = (head & (y < sh_y - 3)) | hang
        part(S, hm, 'hair', np.where(x < hx_ - 3, 4, np.where(x > hx_ + 5, 2, 3)))
        for sx_ in (-3.5, 2.5):
            S.put(hm & (np.abs(x - (hx_ + sx_ + (y - hy_) * .08)) < .6) & (y > hy_ - 2), 'hair', 1)
    else:
        vol(S, head, hx_, hy_, 9, 10, 'gskin', .12)
        tilt_ = .12 if not side else 0                                      # the head cocked
        mx_ = hx_ + (d * 3 if side else 1)
        mouth = ellipse(x, y, mx_, hy_ + 9, 4.2 if not side else 3.4, 9, rot=tilt_)
        part(S, mouth, 'stain' if gore != 'full' else 'blood', 1)
        S.put(mouth & (y > hy_ + 14), 'stain', 0)
        if gore == 'full':
            S.put(mouth & (y < hy_ + 7), 'blood', 3)
        for k in range(3):                                                  # broken teeth on the upper jaw
            S_px(mx_ - 2 + k * 2, hy_ + 2 + (k % 2), 'bone', 4)
        part(S, ellipse(x, y, mx_ + tilt_ * 9, hy_ + 18, 4.4 if not side else 3.6, 2.2), 'gskin', 3)
        for ex_ in ((-3.6, 3.6) if not side else (d * 3.5,)):
            ey_ = hy_ - 2 + (ex_ * tilt_ if not side else 0)
            S.put(ellipse(x, y, hx_ + ex_, ey_, 1.9, 1.6), 'eye', 1)
            S_px(hx_ + ex_, ey_ - 1, 'eye', 5)                                                 # a pale point in each
            S.put((np.abs(y - (ey_ - 2.6 + (ex_ * .25 if not side else 0))) < .6) & (np.abs(x - (hx_ + ex_)) < 2.6), 'gskin', 1)   # a heavy brow
        hair = ellipse(x, y, hx_ - (d * 2 if side else 0), hy_ - 5, 10.5, 7) & (y < hy_ - 2)
        if side:
            hair |= poly(x, y, [(hx_ - d * 2, hy_ - 8), (hx_ - d * 11, hy_ - 4), (hx_ - d * 12, hy_ + 14), (hx_ - d * 6, hy_ + 10), (hx_ - d * 3, hy_ + 2)])
        else:
            for sgn in (-1, 1):
                hair |= poly(x, y, [(hx_ + sgn * 5, hy_ - 7), (hx_ + sgn * 11, hy_ - 4), (hx_ + sgn * 12, hy_ + 15 + sgn * 2), (hx_ + sgn * 8, hy_ + 12), (hx_ + sgn * 6, hy_ + 2)])
        part(S, hair, 'hair', np.where(x < hx_ - 3, 4, 3))
        for sx_ in (-5, -1.5, 3, 6.5):                                      # strands as a few partings, never a pattern
            S.put(hair & (np.abs(x - (hx_ + sx_ + (y - hy_) * .1)) < .55) & (y > hy_ - 1), 'hair', 1)
    if side:
        arm(1, False)
    elif facing == 'S':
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


CROWS = [(806, 309, 'perch', 'E'), (911, 302, 'call', 'W'), (1003, 309, 'preen', 'W'), (1092, 376, 'peck', 'E')]   # x, feet y, pose, facing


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
            put(hen(fac, ph, 'idle' if pk else 'walk', seed=k + 1, peck=pk), HENM, hx_, hy_, 'hen')
        put(quad(DOG, 'W', 0, 'idle', pose='lie', seed=2), (DOG['W'], DOG['H'], DOG['AX'], DOG['AY']), 520, 480, 'dog')
        put(quad(DEER, 'E', 0, 'idle', pose='graze', seed=5), (DEER['W'], DEER['H'], DEER['AX'], DEER['AY']), 660, 200, 'deer')
        put(quad(DEER, 'S', 0, 'idle', pose='alert', seed=6), (DEER['W'], DEER['H'], DEER['AX'], DEER['AY']), 800, 190, 'deer')
        put(rabbit('E', 0, 'sit', seed=1), (48, 44, 24, 40), 1190, 250, 'rabbit')
        put(rabbit('W', .3, 'hop', seed=2), (48, 44, 24, 40), 330, 300, 'rabbit')
        # the crows ON the fence (feet on the top rail at y 309, one up on a post cap at 302) and one down in the grass:
        # each its own pose, height and facing (STANDARD 12.1, 12.5)
        for k, (cx_, cy_, pose_, fac) in enumerate(CROWS):
            put(crow(pose_, .5, fac, seed=k), (72, 56, 36, 50), cx_, cy_, 'crow')
        put(crow('fly', 0.0, 'W'), (72, 56, 36, 50), 560, 262, 'crow')                       # over the open grass, wings spread
        put(heron('stand', 'E', wade=True), (84, 112, 42, 106), 170, 560, 'heron')
        put(frog('sit', 'E', 1, pad=True), (48, 36, 24, 32), 330, 642, 'frog')                # on a lily pad
        put(frog('sit', 'W', 3), (48, 36, 24, 32), 488, 652, 'frog')                          # on the bank
        put(frog('leap', 'W', 2), (48, 36, 24, 32), 462, 612, 'frog')                         # off the bank, into the pond
        put(fish_jump(.4), (80, 64, 40, 54), 300, 590, 'fish')
    else:
        put(quad(COW, 'E', 0, 'idle', pose='stand', seed=3), (COW['W'], COW['H'], COW['AX'], COW['AY']), 880, cow_y, 'cow')
        put(quad(DOG, 'E', 0, 'idle', pose='alert', seed=2), (DOG['W'], DOG['H'], DOG['AX'], DOG['AY']), 700, 540, 'dog')
        hw_ = hollow('S', .2, 'idle', night=True)
        put(hw_, (HW, HH, HAX, HAY), 1020, 470, 'hollow', emissive='glow')
        wt, mt = SP.watcher(5, h=236)
        wpos = put(wt, mt, 150, 240, 'watcher')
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
        # the watcher: never a lamp, but its pale mask shows faintly in the dark, the two hollows darker than the night
        x0, y0 = wpos
        fm_ = wt.is_mat('linen') & (np.arange(wt.h)[:, None] < 60)
        o = out[y0:y0 + wt.h, x0:x0 + wt.w]
        o[fm_] = np.maximum(o[fm_], base[y0:y0 + wt.h, x0:x0 + wt.w][fm_] * .3)
        out = out + P.glow_points(FH, FW, pts)
    else:
        out = base * (np.array(w0.AMBS['day'], np.float32) / 255)
    return P.to_img(out), dict(card=card, g=g, player=plp, watcher=(wpos, wt) if night else None, base=base, out=out)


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
    'ghoul': (lambda f, t, c: ghoul(f, t, c, gore='low'), 'the ghoul (the No. 9), LOW gore setting'),
    'ghoul_full': (lambda f, t, c: ghoul(f, t, c, gore='full'), 'the ghoul (the No. 9), FULL gore setting: its locked look'),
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
    for name in ('cow', 'jersey', 'tuck', 'deer', 'hen_brown', 'rabbit', 'hollow', 'ghoul', 'ghoul_full'):
        fn, _ = RIGS[name]
        frames = []
        for k in range(12):
            t = k / 12
            fr = row([fn(f_, t, 'walk').image() for f_ in ('E', 'S', 'N')], gap=12)      # side, front and back
            frames.append(zoom(fr, 2 if name != 'hollow' else 1).convert('RGB').quantize(255, method=Image.MEDIANCUT))
        frames[0].save(os.path.join(out, f'walk_{name}.gif'), save_all=True, append_images=frames[1:], duration=90, loop=0)
    # the crow's wingbeat and the fish's leap
    frames = [zoom(row([crow('fly', k / 8, 'E').image(), fish_jump(k / 8).image()]), 3).convert('RGB').quantize(255, method=Image.MEDIANCUT) for k in range(8)]
    frames[0].save(os.path.join(out, 'fly_crow_fish.gif'), save_all=True, append_images=frames[1:], duration=100, loop=0)


def wildlife_sheet(out):
    pl = Image.open(PL).convert('RGBA')
    r1 = label(row([pl] + [quad(DEER, 'E', 0, 'idle', pose=p_, seed=5).image() for p_ in ('stand', 'graze', 'alert')]), 'deer: stand, graze, alert (the walk in A0_deer.png)')
    r2 = label(row([rabbit(f, 0, 'sit', seed=1).image() for f in ('E', 'W', 'S', 'N')] + [rabbit('E', k / 6, 'hop', seed=2).image() for k in range(6)]), 'rabbits: sitting in four facings, then the hop')
    r3 = label(row([crow(p_, 0, f_, k_).image() for k_, (p_, f_) in enumerate((('perch', 'E'), ('call', 'W'), ('preen', 'E'), ('peck', 'W')))] + [crow('hop', k / 4, 'E', 3).image() for k in range(3)]),
               'crows: perched, calling, preening, pecking, hopping')
    r3b = label(row([crow('fly', k / 8, 'E').image() for k in range(8)]), 'crow flight, seen from above as the camera sees it: level (wings fully spread), up, level, down')
    r4 = label(row([heron(p_, 'E', .5).image() for p_ in ('stand', 'step', 'strike')] + [heron('stand', 'W').image(), heron('stand', 'E', wade=True).image()]), 'the heron: standing, stepping, striking; wading (rings round its legs)')
    r5 = label(row([frog('sit', 'E', 1, pad=True).image(), frog('sit', 'W', 2).image(), frog('leap', 'E', 1).image()] + [fish_jump(k / 6).image() for k in range(6)]),
               'frogs: on a lily pad, on the bank, leaping; a fish jumping (the head leads the arc)')
    zoom(col([r1, r2, r3, r3b, r4, r5]), 2).save(os.path.join(out, 'A0_wildlife.png'))


def horror_sheet(out):
    pl = Image.open(PL).convert('RGBA')
    wt, mt = SP.watcher(5, h=236)
    sprs = [hollow('S', 0, 'idle'), hollow('E', 0, 'idle'), wt, ghoul('S', 0, 'idle'), ghoul('E', 0, 'idle')]
    day_ = row([pl] + [S_.image() for S_ in sprs], gap=10)
    a_ = np.asarray(day_.convert('RGB')).astype(np.float32) / 255
    ng = night_grade(a_, (40, day_.height - 10))
    # the carved face on the GLOW layer, as the engine must draw it at night (PIPELINE 11): the night grade never dims it
    def glow_only(S_):
        im_ = np.array(S_.image())
        im_[~S_.is_mat('glow')] = 0
        return Image.fromarray(im_)
    em_ = np.asarray(row([Image.new('RGBA', pl.size)] + [glow_only(S_) for S_ in sprs], gap=10, bg=(0, 0, 0, 0)))[..., 3] > 0
    ng[em_] = np.maximum(ng[em_], a_[em_] * .95)
    night_im = Image.fromarray((np.clip(ng, 0, 1) * 255).astype(np.uint8))
    gore_ = row([ghoul(f_, 0, 'idle', gore='low').image() for f_ in ('S', 'E', 'N')] + [Image.new('RGBA', (30, 8))] +
                [ghoul(f_, 0, 'idle', gore='full').image() for f_ in ('S', 'E', 'N')], gap=10)
    col([label(day_, 'by day: the player, the Hollow (S, E), the watcher, the ghoul (S, E; low gore)'),
         label(night_im.convert('RGBA'), 'the same at night, by the player\'s lantern; the Hollow\'s carved face on the glow layer (PIPELINE 11)'),
         label(zoom(gore_, 2), 'the ghoul at both gore settings: LOW (left: the shirt torn and stained dark, no wound)  |  FULL (right: the locked look, the open chest)')]).save(os.path.join(out, 'A0_horror.png'))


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
        ('ghoul, LOW gore', today_cell('spr/lpc/obj/n9n/ghoul.png', 54, 64, 2, 0), ghoul('S', 0, 'idle', gore='low').image()),
        ('ghoul, FULL gore (its locked look)', today_cell('spr/lpc/obj/n9n/ghoul.png', 54, 64, 2, 0), ghoul('S', 0, 'idle', gore='full').image()),
    ]
    rows_ = []
    for (n_, old, new) in pairs:
        rows_.append(label(row([row([pt, old]), Image.new('RGBA', (24, 8), (0, 0, 0, 0)), row([pn, new])], gap=10), f'{n_}: TODAY (1x doubled, today\'s player) | NEW 2x (the style-2 player)'))
    col(rows_).save(os.path.join(out, 'today_vs_new.png'))


def checks(out, night_meta=None):
    lines = []
    ok = lambda c: 'PASS' if c else 'FAIL'
    def height(S):
        rows_ = np.nonzero(S.alpha().any(1))[0]
        return rows_.max() - rows_.min() + 1
    want = {'cow': (.75, 1.0), 'jersey': (.75, 1.0), 'tuck': (.4, .7), 'deer': (.9, 1.25), 'hen_brown': (.25, .45), 'rabbit': (.25, .5),
            'hollow': (3.4, 3.9), 'ghoul': (1.25, 1.6)}
    for name, (lo, hi) in want.items():
        fn, _ = RIGS[name]
        h_ = height(fn('E', 0, 'idle'))
        lines.append(f'{ok(lo <= h_ / CH <= hi)} {name}: stands {h_} px, {h_ / CH:.2f} of the player (want {lo}-{hi})')
    for name in ('cow', 'jersey', 'tuck', 'deer', 'hen_brown', 'hollow', 'ghoul', 'ghoul_full'):
        fn, _ = RIGS[name]
        for fac in ('E', 'S'):
            frames = [fn(fac, k / 12, 'walk') for k in range(12)]
            AYk = {'cow': COW['AY'], 'jersey': COW['AY'], 'tuck': DOG['AY'], 'deer': DEER['AY'], 'hen_brown': HENM[3], 'hollow': HAY, 'ghoul': GAY, 'ghoul_full': GAY}[name]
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
    # the gore levels: LOW shows no bright blood; FULL (the locked look) shows the open chest
    def reds(S):
        a_ = S.rgba().astype(np.float32)
        return int(((a_[..., 3] > 0) & (a_[..., 0] > 120) & (a_[..., 0] > a_[..., 1] * 2.2) & (a_[..., 0] > a_[..., 2] * 2.2)).sum())
    worst = max(reds(S) for S in [hollow('S'), ghoul('S', gore='low'), ghoul('E', gore='low'), ghoul('S', .3, 'walk', gore='low')])
    full = min(reds(ghoul(f_, gore='full')) for f_ in ('S', 'E'))
    lines.append(f'{ok(worst == 0)} LOW gore setting: no bright blood on the Hollow or the low-gore ghoul ({worst} px of bright red)')
    lines.append(f'{ok(full > 30)} FULL gore setting: the ghoul\'s locked look shows its open, bleeding chest ({full}+ px of blood red, S and E)')
    # every S/N walk: the feet lift 5+ px (each foot, somewhere in the cycle) and the body sways (like the player's walk checks)
    for name in ('cow', 'jersey', 'tuck', 'deer', 'hollow', 'ghoul', 'ghoul_full'):
        fn, _ = RIGS[name]
        AYk = {'cow': COW['AY'], 'jersey': COW['AY'], 'tuck': DOG['AY'], 'deer': DEER['AY'], 'hollow': HAY, 'ghoul': GAY, 'ghoul_full': GAY}[name]
        for fac in ('S', 'N'):
            frames = [fn(fac, k / 12, 'walk') for k in range(12)]
            nf_ = len(frames[0].feet)
            lifts = [max(AYk - f_.feet[i][1] for f_ in frames) for i in range(nf_)]
            cxs = []
            for f_ in frames:
                A = f_.alpha()
                rows_ = np.nonzero(A.any(1))[0]
                top, bot = rows_.min(), rows_.max()
                up = A.copy()
                up[int(top + (bot - top) * .55):] = False             # the body above the legs
                cxs.append(np.nonzero(up)[1].mean())
            sw = max(cxs) - min(cxs)
            lines.append(f'{ok(min(lifts) >= 5 and sw >= 1.5)} {name} {fac} walk: every foot lifts 5+ px (lifts {", ".join(f"{l_:.0f}" for l_ in lifts)}), '
                         f'the body sways {sw:.1f} px')
    # THE HOLLOW against TODAY's (today's S idle frame doubled, feet on the same ground line)
    td = Image.open(os.path.join(w0.REPO2D, 'spr', 'lpc', 'hollow.png')).convert('RGBA').crop((0, 6 * 176, 96, 7 * 176)).resize((192, 352), Image.NEAREST)
    tdc = Image.new('RGBA', (HW, HH))
    tdc.alpha_composite(td, (HAX - 96, HAY - 350))
    T_ = np.asarray(tdc).astype(np.int32)
    Sn = hollow('S', 0, 'idle')
    N_ = Sn.rgba().astype(np.int32)
    At, An = T_[..., 3] > 0, Sn.alpha()
    iou = (At & An).sum() / max((At | An).sum(), 1)
    yy_ = np.arange(HH)[:, None] + np.zeros((1, HW), int)
    def face(glow, lit, pump):
        # the eyes: the two biggest bright cuts above the pumpkin's middle; the grin: every lit cut below the eyes
        prow = np.nonzero(pump.any(1))[0]
        pmid = (prow.min() + prow.max()) / 2
        lab, n_ = nd.label(glow)
        comps = sorted([(int((lab == i).sum()), i) for i in range(1, n_ + 1) if np.nonzero(lab == i)[0].mean() < pmid + 8], reverse=True)[:2]
        eyes = []
        for _, i in comps:
            ys, xs = np.nonzero(lab == i)
            eyes.append((ys.mean(), xs.mean(), ys, xs))
        eyes.sort(key=lambda c_: c_[1])
        eye_bot = max(e_[2].max() for e_ in eyes)
        my, mx = np.nonzero(lit & (yy_ > eye_bot + 1))
        mouth = (my.mean(), mx.mean(), my, mx)
        pw = np.nonzero(pump.any(0))[0]
        pwid = pw.max() - pw.min() + 1
        out_ = []
        for side_, (cy_, cx_, ys, xs) in zip((1, -1), eyes):        # +1: the left eye, whose inner side is +x
            low = ys >= np.percentile(ys, 80)
            lean = (xs[low].mean() - cx_) * side_                    # > 0: its base runs down toward the middle
            out_.append((lean, (ys.max() - ys.min() + 1) / (xs.max() - xs.min() + 1)))
        mw = (mouth[3].max() - mouth[3].min() + 1) / pwid
        return out_, mw, abs(eyes[1][0] - eyes[0][0])
    tglow = (T_[..., 0] > 200) & (T_[..., 1] > 140) & At & (yy_ < 110)
    tpump = (T_[..., 0] > T_[..., 2] + 30) & At & (yy_ < 110)
    nglow = Sn.is_mat('glow') & (yy_ < 110)
    npump = (Sn.is_mat('hpump') | Sn.is_mat('glow')) & (yy_ < 110)
    tlit = (T_[..., 0] > 170) & (T_[..., 1] > 100) & At & (yy_ < 110)
    te, tm, _ = face(tglow, tlit, tpump)
    ne, nm, _ = face(nglow, nglow, npump)
    same_slant = all(a_[0] > 0 for a_ in te) and all(a_[0] > 0 for a_ in ne)
    tall = all(a_[1] >= .8 for a_ in ne)
    lines.append(f'{ok(same_slant and tall)} the Hollow\'s eyes as TODAY\'s: tall (h/w {", ".join(f"{a_[1]:.2f}" for a_ in ne)}; today {", ".join(f"{a_[1]:.2f}" for a_ in te)}), '
                 f'their bases running down to the inner corner (lean {", ".join(f"{a_[0]:.1f}" for a_ in ne)} px; today {", ".join(f"{a_[0]:.1f}" for a_ in te)})')
    lines.append(f'{ok(abs(tm - nm) <= .1)} the Hollow\'s grin as wide as TODAY\'s: {nm:.2f} of the pumpkin\'s width (today {tm:.2f})')
    def coat_w(A_rgba, A):
        cm = (A_rgba[..., 2] > A_rgba[..., 0]) & (A_rgba[..., 2] >= A_rgba[..., 1]) & A & (yy_ > 100) & (yy_ < 300)
        rows_ = np.nonzero(cm.any(1))[0]
        ny = rows_.min()
        ws = []
        for dy in (8, 16, 24, 40, 56, 72):
            xs = np.nonzero(cm[ny + dy])[0]
            ws.append((xs.max() - xs.min() + 1) / 2 if len(xs) else 0)
        return ny, ws
    tny, tws = coat_w(T_, At)
    nny, nws = coat_w(N_, An)
    dmax = max(abs(a_ - b_) for a_, b_ in zip(tws, nws))
    lines.append(f'{ok(abs(tny - nny) <= 6 and dmax <= 8)} the Hollow\'s shoulder line as TODAY\'s: the shroud hangs from y {nny} (today {tny}); '
                 f'half-widths down from there {", ".join(f"{w_:.0f}" for w_ in nws)} (today {", ".join(f"{w_:.0f}" for w_ in tws)}; worst {dmax:.0f} px)')
    lines.append(f'{ok(iou >= .6)} the Hollow\'s silhouette over TODAY\'s doubled: IoU {iou:.2f}')
    # the Hollow's VALUES against TODAY's (r2b: the hue matched but the values did not): the shroud near-black with
    # violet only on the rim, the rind brown-orange with its highlight under 70% value, the cuts the brightest thing
    lum = lambda a_: a_[..., :3] @ np.array([.299, .587, .114])
    tcoat = (T_[..., 2] > T_[..., 0]) & At & (yy_ > 130) & (yy_ < 270)
    ncoat = (N_[..., 2] > N_[..., 0]) & An & (yy_ > 130) & (yy_ < 270)
    tq, nq = np.percentile(lum(T_)[tcoat], [25, 50, 75]), np.percentile(lum(N_)[ncoat], [25, 50, 75])
    lines.append(f'{ok(np.abs(tq - nq).max() <= 10)} the Hollow\'s shroud has TODAY\'s values: lum quartiles {", ".join(f"{v_:.0f}" for v_ in nq)} '
                 f'(today {", ".join(f"{v_:.0f}" for v_ in tq)})')
    rind = Sn.is_mat('hpump')
    vmax = (N_[..., :3][rind].max(1) / 255).max()
    trind = tpump & ~tlit
    tmed, nmed = np.median(lum(T_)[trind]), np.median(lum(N_)[rind])
    cut_lo = np.percentile(lum(N_)[nglow & nd.binary_erosion(nglow)], 10)
    rind_hi = lum(N_)[rind].max()
    lines.append(f'{ok(vmax <= .70 and abs(tmed - nmed) <= 15 and cut_lo > rind_hi)} the Hollow\'s rind has TODAY\'s values: brightest value {vmax:.2f} '
                 f'(under .70), median lum {nmed:.0f} (today {tmed:.0f}); the cuts are the brightest thing (their dimmest tenth {cut_lo:.0f} over the rind\'s brightest {rind_hi:.0f})')
    # the crows sit ON the fence: feet on the rail or a post cap, or down in the grass; each its own pose, height, facing
    Sf, _ = Pp.fence_h(variant=0)
    Af = Sf.alpha()
    rail_top = 300 + int(np.nonzero(Af[:, 70])[0].min())
    post_top = 300 + int(np.nonzero(Af[:, 6])[0].min())
    seated = []
    for (cx_, cy_, pose_, fac) in CROWS:
        A = crow(pose_, .5, fac).alpha()
        foot = cy_ - 50 + int(np.nonzero(A.any(1))[0].max())
        if pose_ != 'peck':
            seated.append(min(abs(foot - rail_top), abs(foot - post_top)) <= 2)
    vary = len({c_[2] for c_ in CROWS}) == len(CROWS) and len({c_[3] for c_ in CROWS}) == 2 and len({c_[1] for c_ in CROWS}) >= 3
    lines.append(f'{ok(all(seated) and vary)} the crows sit ON the fence (feet within 2 px of the rail top {rail_top} or a post cap {post_top}), '
                 f'one in the grass; poses {", ".join(c_[2] for c_ in CROWS)}, both facings, {len({c_[1] for c_ in CROWS})} heights')
    if night_meta is not None and night_meta.get('watcher'):
        (x0, y0), wt = night_meta['watcher']
        o = night_meta['out'][y0:y0 + wt.h, x0:x0 + wt.w]
        L_ = o @ np.array([.299, .587, .114], np.float32)
        L_ = L_ * (255 if L_.max() <= 1.5 else 1)
        rr = np.arange(wt.h)[:, None]
        fm_ = wt.is_mat('linen') & (rr < 60)
        cm_ = wt.is_mat('feather') & (rr > 70) & (rr < 140)
        fl_, cl_ = L_[fm_].mean(), L_[cm_].mean()
        lines.append(f'{ok(fl_ - cl_ >= 5 and fl_ < 90)} the watcher at night: a faint mask shows (face {fl_:.0f} over its coat {cl_:.0f}; never a lamp, under 90)')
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
    checks(out, rn)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'judge', 'animals_a0_r2b'))
