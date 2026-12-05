"""Style 2 (owner, Dec 5): the player in a chibi-leaning style, toward Sun Haven's feel in our own designs: a bigger head, big
expressive adult eyes, a bold dark outline all round, saturated hue-shifted colour and crisp shine; every figure still an ADULT
within the style (STANDARD 2b): an adult face (a jaw, cheekbones, almond eyes), a waist, hips and a modest bust for her, broad
shoulders for him, adult clothes.

Same pipeline as the 2x standard: frame 96x128, anchor 48,120 (soles on row 121), one light from the top left, parts lit as
volumes and stepped into 6-step ramps, clusters melted, E drawn as W's geometry mirrored and lit again.

  python3 style2x.py      -> style2/ : frames, sheets (idle S W N E + walk W 0-3) for him (tee, jeans, Swept), her (plaid shirt,
                             jeans, bob) and her (crop top, shorts, bob)
"""
import os, sys, math, json
import numpy as np
from PIL import Image
import player2x as X2
from player2x import (H, W, PX, PY, poly_mask, ell_mask, cap_mask, seg_param, n_ell, n_cap, n_limb, n_dome, Part, render, RAMPS, MAT_ID,
                      MAT_NAME, CAP, FACE, plaid_pattern, mat_split, leg_ik)
import hair2x as HX

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'style2')

# ---------------------------------------------------------------- saturated ramps: outline, deep, shadow, base, light, highlight
S2 = {
    's2_skin':  ['#2a0e0c', '#9c4838', '#ca6e56', '#eea078', '#fac49a', '#ffdcb8'],
    's2_hairm': ['#140806', '#33150c', '#522412', '#74381a', '#9a5426', '#c8823e'],
    's2_hairf': ['#100808', '#26140f', '#3a2016', '#52301e', '#74482a', '#a8704a'],   # espresso: two value steps under the red plaid
    's2_wood':  ['#160a04', '#3a2010', '#5a3418', '#7c4c22', '#a06a32', '#c08a46'],
    's2_steel': ['#0e1014', '#2a2e36', '#4a505a', '#6e7682', '#9aa2ac', '#e8eef2'],
    's2_plaid': ['#220610', '#4a0e18', '#741a1e', '#9c2a22', '#c4462c', '#de6a3c'],
    's2_denim': ['#0a0e22', '#16203e', '#22345e', '#2e4a80', '#4468a4', '#6a8cc2'],
    's2_moss':  ['#0c1808', '#1a3012', '#28481a', '#3a6424', '#568434', '#78a248'],
    's2_wash':  ['#10142a', '#222c4e', '#323f6e', '#45588e', '#6076aa', '#8296c4'],
    's2_tee':   ['#1e0e04', '#42240a', '#6c3e0e', '#985e14', '#c28422', '#dca63a'],
    's2_shoe':  ['#120604', '#2a120a', '#442210', '#64341a', '#844e28', '#a06a3a'],
    's2_sole':  ['#0a0404', '#1a0c08', '#2a160e', '#3a2014', '#4a2c1c', '#5a3824'],
    's2_canv':  ['#2a2024', '#6a5c58', '#9a8a80', '#c4b6a4', '#e0d4c0', '#f0e8d8'],
    's2_belt':  ['#100604', '#26120a', '#3e1e10', '#5a2e18', '#764222', '#90582e'],
}
for k, v in S2.items():
    RAMPS[k] = v
    if k not in MAT_ID: MAT_ID[k] = len(MAT_NAME); MAT_NAME.append(k)
    CAP[k] = 5 if k.startswith('s2_hair') or k == 's2_steel' else 4
X2.MINCL.update({'s2_skin': 5})
FACE.update({'L': '#1a0a0c', 'l': '#3a1c16', 'W': '#f4eee4', 'w': '#cfc4b8', 'P': '#0e0608', 'G': '#ffffff',
             'f1': '#22401c', 'f2': '#3e7a2c', 'f3': '#7cb04a',      # her eyes: moss green
             'm1': '#1a2c48', 'm2': '#33608e', 'm3': '#6e9ac0',      # his: cold blue
             'r': '#a24440', 'R': '#c8645a', 'kf': '#f08a78', 'n': '#c8705a'})

# ---------------------------------------------------------------- the build (front: half-widths by row; side: profiles facing left)
HEADF = {'f': [(36.0, 0), (36.4, 4.2), (37.4, 7.8), (39, 10.6), (41, 12.8), (44, 14.6), (47, 15.6), (50, 16.0), (53, 16.0), (56, 15.6),
               (59, 14.6), (61.6, 13.2), (64, 11.4), (66.4, 9.2), (68.4, 6.8), (69.8, 4.6), (70.8, 2.6), (71.2, 0.8)],
         'm': [(36.0, 0), (36.4, 4.4), (37.4, 8.0), (39, 11.0), (41, 13.2), (44, 15.0), (47, 16.0), (50, 16.4), (53, 16.4), (56, 16.2),
               (59, 15.6), (61.6, 14.6), (64, 13.2), (66, 11.6), (67.8, 9.8), (69.4, 7.8), (70.6, 5.8), (71.4, 3.4), (71.8, 1.0)]}
# side profiles (facing left): a brow, a small nose, lips, a chin forward of them, the jaw's corner under the ear
HEADS = {'f': [(50, 36.0), (56.6, 36.8), (61.8, 39.6), (64.8, 44), (66.0, 50), (65.6, 56), (64.0, 61), (61.6, 64.6), (58.6, 67.0),
               (55.2, 68.4), (51.0, 69.8), (46.8, 71.0), (43.0, 71.4), (40.8, 70.6), (39.6, 69.0), (39.2, 67.6), (38.4, 66.6), (38.8, 65.6),
               (37.8, 64.6), (37.8, 63.4), (35.6, 62.8), (34.8, 61.6), (35.8, 59.8), (36.8, 57.6), (37.4, 55.6), (37.0, 52.6), (37.4, 48.4),
               (39.4, 43.0), (43.0, 38.8), (46.4, 36.8)],
         'm': [(50, 36.0), (56.6, 36.8), (61.8, 39.6), (64.8, 44), (66.0, 50), (65.6, 56), (64.4, 61.4), (62.6, 65.4), (60.0, 68.0),
               (55.6, 69.6), (51.0, 70.8), (46.6, 71.8), (42.6, 72.2), (40.4, 71.4), (39.2, 69.6), (38.8, 68.0), (38.0, 67.0), (38.4, 66.0),
               (37.4, 65.0), (37.4, 63.6), (35.0, 63.0), (34.2, 61.6), (35.4, 59.8), (36.4, 57.6), (37.0, 55.6), (36.6, 52.6), (37.0, 48.4),
               (39.2, 43.0), (43.0, 38.8), (46.4, 36.8)]}
TORSOF = {'f': [(7.4, 74.6), (11.6, 75.4), (13.2, 77.0), (13.0, 79.4), (12.2, 82), (11.0, 85), (9.6, 88), (9.2, 90), (10.0, 92.4), (11.6, 95),
                (12.4, 97.4), (12.4, 100.4)],
          'm': [(8.6, 74.6), (14.0, 75.2), (15.8, 77.0), (15.8, 79.6), (15.0, 83), (13.6, 87), (12.6, 91), (12.4, 95), (12.4, 100.4)]}
TORSOS = {'f': [(44, 75), (51.6, 74.6), (54.4, 76.4), (55.2, 80), (54.4, 85.6), (53.6, 90), (55.0, 94.6), (55.2, 100.4), (42.4, 100.4),
                (42.6, 95.4), (43.2, 91.6), (43.0, 89.0), (41.4, 88.0), (39.8, 86.4), (39.0, 84.2), (39.4, 81.6), (40.8, 79.0), (42.4, 76.6)],
          'm': [(43.0, 75), (52.0, 74.6), (55.4, 76.4), (56.2, 81), (55.2, 87.6), (54.6, 93), (55.0, 100.4), (42.2, 100.4), (42.4, 94.6),
                (41.6, 88.0), (41.0, 82.0), (41.8, 77.4)]}
DIM = {'f': dict(arm_x=13.0, arm_r=(2.8, 2.3), leg_x=5.2, thigh=4.8, shin=3.6, nw=4.2),
       'm': dict(arm_x=15.4, arm_r=(3.3, 2.8), leg_x=5.8, thigh=5.0, shin=3.9, nw=5.2)}
HIP_Y, ANK_Y = 99.0, 116.4
OUTFITS = {
    'tee_m':   dict(top='s2_tee', kind='tee', hem=96.6, sleeve=0.40, bottom='s2_denim', bot='long', shoes='s2_shoe', belt='s2_belt'),
    'plaid_f': dict(top='s2_plaid', kind='shirt', hem=96.4, sleeve=1.0, bottom='s2_denim', bot='long', shoes='s2_shoe', belt='s2_belt', plaid=True),
    'crop_f':  dict(top='s2_moss', kind='crop', hem=88.6, sleeve=0.18, bottom='s2_wash', bot='short', shoes='s2_canv', belt=None),
}
WALK = {   # body bob, near/far ankle (x offset from the hip, lift), near/far arm swing; the stride of a shorter adult leg
    0: dict(dy=1, nl=(-6.4, 0), fl=(6.2, 1.2), na=1, fa=-1),
    1: dict(dy=-1, nl=(-1.6, 0), fl=(4.8, 3.4), na=0.25, fa=-0.25),
    2: dict(dy=1, nl=(6.2, 1.2), fl=(-6.4, 0), na=-1, fa=1),
    3: dict(dy=-1, nl=(4.8, 3.4), fl=(-1.6, 0), na=-0.25, fa=0.25),
}

# grip (the near hand), the haft's direction from the grip to the head, the upper body's lean (ox) and drop (dy), the feet, depth
AXE = [dict(g=(41.0, 97.0), d=(-0.35, 0.94), ox=0.0, dy=0, nl=(-3.2, 0), fl=(3.4, 0), z=47, ms=100),    # 0 ready: head resting by the feet
       dict(g=(49.0, 84.0), d=(0.72, -0.69), ox=1.2, dy=1, nl=(-3.6, 0), fl=(3.8, 0), z=14, ms=120),    # 1 anticipation: drawn back, knees give
       dict(g=(54.6, 60.0), d=(0.80, 0.60), ox=2.2, dy=-1, nl=(-3.8, 0), fl=(4.0, 0), z=14, ms=170),   # 2 wind-up held: behind the back, stretched
       dict(g=(38.0, 67.0), d=(-0.62, -0.78), ox=-1.0, dy=0, nl=(-4.4, 0), fl=(4.0, 0), z=52, ms=60),  # 3 the strike: up ahead of the brow, fast
       dict(g=(37.0, 92.0), d=(-0.74, 0.67), ox=-3.0, dy=2, nl=(-5.2, 0), fl=(4.4, 0), z=47, ms=150),  # 4 impact: crouched, held (the hit frame)
       dict(g=(40.0, 94.0), d=(-0.55, 0.83), ox=-1.6, dy=1, nl=(-4.6, 0), fl=(4.2, 0), z=47, ms=130)]  # 5 follow-through and recover
WALK_MS = 125   # the new walk: four frames (contact, passing, contact, passing) at 125 ms, a 2 px bob down on each contact

class Fig:
    def __init__(s, body, fac, frame, outfit, hair):
        s.body, s.fac, s.frame, s.o, s.hair = body, fac, frame, OUTFITS[outfit], hair
        s.mir = fac == 'E'; s.side = fac in ('W', 'E')
        s.parts, s.stamps, s.casts = [], [], []
        s.dy = 0; s.ox = 0.0   # ox: the upper body's lean (head, torso, arms), + backward, - forward, in W's coordinates
    def X(s, x): return W - x if s.mir else x
    def XU(s, x): return s.X(x + s.ox)
    def P(s, pts, dy=0): return [(s.X(x + s.ox), y + dy) for x, y in pts]
    def add(s, *a, **k):
        p = Part(*a, **k); s.parts.append(p); return p

def sole_mat(name, sole='s2_sole'):
    def f(m):
        out = np.where(m, MAT_ID[name], -1)
        for x in range(W):
            ys = np.nonzero(m[:, x])[0]
            if len(ys): out[ys[ys >= ys.max() - 1], x] = MAT_ID['s2_canv' if name == 's2_canv' and False else sole]
        return out
    return f

def axe(F, t, d, dy):
    """the axe in both hands (the near hand on the grip, the far one at the butt), arms by two bones from the leaning shoulders"""
    import game2x as G
    X = F.X
    gx, gy = t['g']; ux, uy = t['d']; nx, ny = uy, -ux   # n: the edge's side (the way the head travels)
    tip = (gx + 24 * ux, gy + 24 * uy); butt = (gx - 5.0 * ux, gy - 5.0 * uy)   # a big, chunky tool (the style's)
    P2 = lambda u, v: (X(tip[0] + u * ux + v * nx), tip[1] + u * uy + v * ny)
    head = poly_mask([P2(u, v) for u, v in [(-6.4, -2.8), (0.8, -2.8), (1.0, 1.6), (2.8, 7.6), (1.6, 9.0), (-8.8, 9.0), (-9.8, 7.6), (-6.8, 1.6)]])
    edge = poly_mask([P2(u, v) for u, v in [(2.8, 7.2), (1.6, 9.0), (-8.8, 9.0), (-9.8, 7.2)]]) & head
    haft = cap_mask((X(butt[0]), butt[1]), (X(tip[0] + 0.8 * ux), tip[1] + 0.8 * uy), 1.6) & ~head
    z = t['z']
    F.add('haft', haft, 's2_wood', n_cap((X(butt[0]), butt[1]), (X(tip[0]), tip[1]), 1.8, 1.8, 0.9), z, contour=2)
    F.add('axehead', head, 's2_steel', n_dome(head, R=2.6, f=0.9), z + 0.2, contour=2, pattern=np.where(edge, 1, 0)).nocontour = ('haft',)
    d = DIM[F.body]; r0, r1 = d['arm_r']
    for which, sx, hand, zz, sh in (('far', 50.6, (gx - 3.8 * ux, gy - 3.8 * uy), 15 if z > 20 else 13, -1), ('near', 48.8, (gx, gy), 46 if z < 50 else 53, 0)):
        S0 = (X(sx + F.ox), 77.4 + dy); T = (X(hand[0]), hand[1])
        e1 = G.two_bone(S0, T, 10.4, 9.6, 1); e2 = G.two_bone(S0, T, 10.4, 9.6, -1)
        E0 = e1 if e1[1] > e2[1] else e2   # the elbow hangs low
        W0 = (T[0] - (T[0] - E0[0]) * 0.22, T[1] - (T[1] - E0[1]) * 0.22)
        am = cap_mask(S0, E0, r0 + 0.3, r0) | cap_mask(E0, W0, r0 - 0.2, r1)
        sl = F.o['sleeve']
        F.add('arm_' + which, am, (lambda m, s=S0, w=W0, sl=sl: mat_split([(seg_param(s, w)[0] > sl, 's2_skin')] if sl < 1 else [], F.o['top'])(m)),
              n_limb([S0, E0, W0], [r0 + 0.3, r0, r1], 0.9), zz, contour=2, shift=sh)
        F.add('hand_' + which, ell_mask(T[0], T[1], 2.7, 2.9), 's2_skin', n_ell(T[0], T[1] - 0.4, 3.0, 3.2, 0.9), zz + 1.5, contour=2, shift=sh).nocontour = ('arm_' + which,)

def front(F, back=False):
    b = F.body; d = DIM[b]; o = F.o; dy = F.dy; cx = 48.0
    prof = HEADF[b]
    hm = poly_mask([(cx - hw, y + dy) for y, hw in prof] + [(cx + hw, y + dy) for y, hw in prof[::-1]]); F.headmask = hm
    F.add('head', hm, 's2_skin', n_ell(cx + 2.5, 52 + dy, 21, 24, 0.42) if not back else n_ell(cx - 3, 46 + dy, 19, 22, 0.55), 50, contour=2, bias=0.06)
    ex = max(hw for _, hw in prof)
    for sg in (-1, 1):
        F.add('ear', ell_mask(cx + sg * ex, 56 + dy, 2.2, 3.8) & ~hm, 's2_skin', n_ell(cx + sg * (ex - 0.8), 55.6 + dy, 2.8, 4.0, 0.6), 49, contour=2)
    nw = d['nw']
    F.add('neck', poly_mask([(cx - nw, 68 + dy), (cx + nw, 68 + dy), (cx + nw + 0.4, 77 + dy), (cx - nw - 0.4, 77 + dy)]), 's2_skin',
          n_cap((cx, 68 + dy), (cx, 77 + dy), nw + 0.4, nw + 0.4, 0.6), 30, contour=0, bias=-0.3)
    tp = TORSOF[b]
    tm = poly_mask([(cx - a, y + dy) for a, y in tp] + [(cx + a, y + dy) for a, y in tp[::-1]])
    if o['bot'] == 'short': tm &= ~poly_mask([(cx - 1.4, 102), (cx - 0.5, 98.6 + dy), (cx + 0.5, 98.6 + dy), (cx + 1.4, 102)])
    top, bot, hem = o['top'], o['bottom'], o['hem'] + dy
    rules = [(PY >= hem, bot)]
    if o['kind'] == 'crop': rules = [(PY >= hem, 's2_skin'), (PY >= 94.6 + dy, bot)]
    if o.get('belt'): rules.append(((PY >= hem) & (PY < hem + 2.0), o['belt']))
    if not back:
        if o['kind'] == 'crop':   # a scoop neckline: a subtle line at the bust, never a hard streak
            rules.insert(0, (poly_mask([(cx - 7.0, 74.4 + dy), (cx + 7.0, 74.4 + dy), (cx + 5.8, 77.6 + dy), (cx + 3.4, 79.8 + dy),
                                        (cx + 0.8, 80.8 + dy), (cx - 0.8, 80.8 + dy), (cx - 3.4, 79.8 + dy), (cx - 5.8, 77.6 + dy)]), 's2_skin'))
        elif o['kind'] == 'tee': rules.insert(0, (poly_mask([(cx - 4.6, 74.4 + dy), (cx + 4.6, 74.4 + dy), (cx + 2.6, 77.4 + dy), (cx - 2.6, 77.4 + dy)]), 's2_skin'))
        else: rules.insert(0, (poly_mask([(cx - 3.6, 74.4 + dy), (cx + 3.6, 74.4 + dy), (cx + 0.6, 79.2 + dy), (cx - 0.6, 79.2 + dy)]), 's2_skin'))
    pat = plaid_pattern(cx - 0.5, 75 + dy, tm & (PY < hem)) if o.get('plaid') else None
    if o['kind'] == 'crop': pat = np.where(tm & (PY >= hem - 2) & (PY < hem), -1, 0)
    F.add('torso', tm, mat_split(rules, top), n_dome(tm, R=6, f=0.6), 40, contour=1, pattern=pat)
    if o['kind'] == 'shirt' and not back:   # collar wings
        for sg in (-1, 1):
            F.add('collar', poly_mask([(cx + sg * 0.6, 79.2 + dy), (cx + sg * 4.8, 74.0 + dy), (cx + sg * 6.6, 75.6 + dy), (cx + sg * 2.4, 79.6 + dy)]),
                  top, n_ell(cx + sg * 3.4, 76 + dy, 5, 5, 0.4), 42, contour=2, bias=0.25)
        F.stamps.append(('tok', int(cx), 80 + dy, [['1']] * 15, False))
    if b == 'f' and not back:   # a modest bust, the fullness low, soft forms blended into the chest
        tn = n_dome(tm, R=6, f=0.6); tn = tn / np.maximum(1e-6, np.linalg.norm(tn, axis=0))
        for sg in (-1, 1):
            bx, by = cx + sg * 4.6, 82.4 + dy
            bm = (ell_mask(bx, by, 4.8, 3.4) | ell_mask(bx - sg * 0.4, by - 1.8, 4.2, 2.6)) & tm
            nb = n_ell(bx, by - 0.8, 5.0, 4.4, 0.8); nb = nb / np.maximum(1e-6, np.linalg.norm(nb, axis=0))
            br = [(PY < 79.6 + dy, 's2_skin')] if o['kind'] == 'crop' else []
            F.add('bust', bm, mat_split(br, top), 0.7 * nb + 0.3 * tn, 41, contour=0, pattern=(plaid_pattern(cx - 0.5, 75 + dy, bm) if o.get('plaid') else None))
        F.casts.append((('bust',), 0, 1, ('torso',), 1))
        if o['kind'] == 'crop': F.stamps.append(('tok', int(cx) - 1, 77 + dy, [list(".2"), list(".2"), list("2.")], False))   # one soft neckline line
    for sg in (-1, 1):
        s0 = (cx + sg * (d['arm_x'] - 1.8), 77.4 + dy); e0 = (cx + sg * (d['arm_x'] - 0.2), 88.4 + dy); w0 = (cx + sg * (d['arm_x'] + 0.2), 97.6 + dy)
        r0, r1 = d['arm_r']; am = cap_mask(s0, e0, r0 + 0.3, r0) | cap_mask(e0, w0, r0 - 0.2, r1)
        sl = o['sleeve']
        F.add('arm', am, (lambda m, s=s0, w=w0, sl=sl: mat_split([(seg_param(s, w)[0] > sl, 's2_skin')] if sl < 1 else [], top)(m)),
              n_limb([s0, e0, w0], [r0 + 0.3, r0, r1], 0.9), 45, contour=2)
        F.add('hand', ell_mask(w0[0], 100.6 + dy, 2.7, 3.1), 's2_skin', n_ell(w0[0], 100.2 + dy, 3.0, 3.4, 0.9), 46, contour=2).nocontour = ('arm',)
    for sg in (-1, 1):
        h0 = (cx + sg * d['leg_x'], HIP_Y + dy); k0 = (cx + sg * (d['leg_x'] + 0.1), 107.6); a0 = (cx + sg * (d['leg_x'] + 0.4), ANK_Y)
        lm = cap_mask(h0, k0, d['thigh'], d['thigh'] - 0.8) | cap_mask(k0, a0, d['shin'] + 0.2, d['shin'] - 0.6)
        tl, _, _ = seg_param(h0, a0)
        legmat = mat_split([] if o['bot'] == 'long' else [(tl > 0.34, 's2_skin')], bot)
        lpat = np.where(lm & (tl > 0.27) & (tl <= 0.34), -1, 0) if o['bot'] == 'short' else None
        F.add('leg', lm, legmat, n_limb([h0, k0, a0], [d['thigh'], d['thigh'] - 0.8, d['shin'] - 0.6], 0.8), 20 + (1 if sg > 0 else 0), contour=2, pattern=lpat)
        ax = a0[0]
        sm = ell_mask(ax + sg * 0.3, 118.4, 4.4, 3.0) | ell_mask(ax, 116.6, 3.4, 2.2)
        F.add('shoe', sm, sole_mat(o['shoes']), n_ell(ax, 116.8, 5, 5, 0.9), 25, contour=2)
    F.casts.append((('head', 'ear'), 1, 2, ('neck', 'torso', 'bust', 'collar'), 1))
    F.casts.append((('arm', 'hand'), 1, 1, ('torso', 'bust'), 1))
    if not back: face_front(F, cx)

def face_front(F, cx):
    f = F.body == 'f'; ir = 'f' if f else 'm'; dy = F.dy
    m = {'a': ir + '1', 'b': ir + '2', 'c': ir + '3'}
    tok = lambda rows: [[(m[ch] if ch in m else ch) for ch in r] for r in rows]
    # big adult eyes: almond (wider than tall), a heavy upper lid, the iris dark at the top and light below, one glint
    if f: g = ["LL.....", ".LLLLLL", ".WaaPGL", ".WaPPaw", ".wbPPb.", "..cbc.."]
    else: g = [".......", ".LLLLL.", "LWaaPGL", ".WaPPaw", ".wbPPb.", "..cbc.."]
    F.stamps.append(('tok', 36, 52 + dy, tok(g), False)); F.stamps.append(('tok', 96 - 36 - 7, 52 + dy, tok(g), True))
    bL = ["..lll..", ".l...l.", "l......"][:2] if f else ["lllllll", "lllll.."]   # hers arched and fine, his straight and heavy
    F.stamps.append(('tok', 36, 48 + dy if f else 48 + dy, tok(bL), False)); F.stamps.append(('tok', 96 - 36 - 7, 48 + dy, tok(bL), True))
    F.stamps.append(('tok', 48, 59 + dy, [list(".n"), list("nn")], False))                                    # the nose: a shade on the right
    F.stamps.append(('tok', 45, 64 + dy, [list(".rrrrr")] + ([list("..RRR.")] if f else []), False))          # the mouth
    if f:
        k = 'kf'; bl = [[k, k, k], [k, k, '.']]
        F.stamps.append(('tok', 35, 60 + dy, bl, False)); F.stamps.append(('tok', 96 - 35 - 3, 60 + dy, bl, True))
    else:   # his cheekbone's shadow on the shaded side, and a heavier jaw shade
        F.stamps.append(('tok', 59, 58 + dy, [list("2."), list("22"), list(".2"), list(".2")], False))

def side(F):
    b = F.body; d = DIM[b]; o = F.o; X = F.X
    kind, fi = F.frame
    tool = AXE[fi] if kind == 'axe' else None
    wk = WALK[fi] if kind == 'walk' else dict(dy=tool['dy'], nl=tool['nl'], fl=tool['fl'], na=0, fa=0) if tool else dict(dy=0, nl=(0.0, 0), fl=(1.2, 0), na=0, fa=0)
    dy = wk['dy']; F.dy = dy
    if tool: F.ox = tool['ox']
    hm = poly_mask(F.P(HEADS[b], dy)); F.headmask = hm
    XU = F.XU
    F.add('head', hm, 's2_skin', n_ell(XU(46), 52 + dy, 21, 24, 0.4), 50, contour=2, bias=0.08 + (0.06 if F.mir else 0))
    F.add('ear', ell_mask(XU(54.4), 56.4 + dy, 2.6, 3.8), 's2_skin', n_ell(XU(53.8), 56 + dy, 3.0, 4.2, 0.7), 51, contour=0)   # solid: a ringed ear reads as a 0
    F.add('neck', poly_mask(F.P([(44.8, 68), (52.6, 68), (53.6, 77), (44.2, 77)], dy)), 's2_skin', n_cap((XU(49), 68 + dy), (XU(49), 77 + dy), 5, 5, 0.6), 30, contour=0, bias=-0.3)
    tm = poly_mask(F.P(TORSOS[b], dy))
    top, bot, hem = o['top'], o['bottom'], o['hem'] + dy
    rules = [(PY >= hem, bot)]
    if o['kind'] == 'crop':
        rules = [(PY >= hem, 's2_skin'), (PY >= 94.6 + dy, bot)]
        rules.insert(0, (poly_mask(F.P([(44, 74.2), (49, 74.2), (46.4, 78.2), (42.4, 80.2), (40.0, 80.4), (40.8, 77.0)], dy)), 's2_skin'))
    if o.get('belt'): rules.append(((PY >= hem) & (PY < hem + 2.0), o['belt']))
    pat = plaid_pattern(XU(48) - 0.5, 75 + dy, tm & (PY < hem)) if o.get('plaid') else None
    if o['kind'] == 'crop': pat = np.where(tm & (PY >= hem - 2) & (PY < hem), -1, 0)
    F.add('torso', tm, mat_split(rules, top), n_dome(tm, R=6, f=0.6), 40, contour=1, pattern=pat)
    for which, hipx, (ox, lift), z, sh in (('far', 50.4, wk['fl'], 18, -1), ('near', 48.8, wk['nl'], 22, 0)):
        hip = (hipx, HIP_Y + dy); ank = (hip[0] + ox, ANK_Y + 0.2 - lift)
        kn = leg_ik(hip, ank, L1=9.4, L2=9.0, fwd=-1)
        h0, k0, a0 = (X(hip[0]), hip[1]), (X(kn[0]), kn[1]), (X(ank[0]), ank[1])
        th, sn = d['thigh'] - 0.4, d['shin']
        lm = cap_mask(h0, k0, th, th - 0.8) | cap_mask(k0, a0, sn, sn - 0.6)
        def legmat(m, h0=h0, k0=k0, a0=a0, th=th, sn=sn):
            t1, _, _ = seg_param(h0, k0); t2, _, _ = seg_param(k0, a0)
            on_shin = cap_mask(k0, a0, sn, sn - 0.6) & ~cap_mask(h0, k0, th, th - 0.8)
            tt = np.where(on_shin, 0.5 + 0.5 * t2, 0.5 * t1)
            return mat_split([] if o['bot'] == 'long' else [(tt > 0.34, 's2_skin')], bot)(m)
        F.add('leg_' + which, lm, legmat, n_limb([h0, k0, a0], [th, th - 0.8, sn - 0.6], 0.8), z, contour=2, shift=sh)
        heel = (ank[0] + 2.0, ank[1] + 2.4); toe = (ank[0] - 5.0, ank[1] + 3.0)
        if lift > 2.0: heel = (ank[0] + 2.0, ank[1] + 0.8); toe = (ank[0] - 3.8, ank[1] + 3.8)
        elif lift > 0.5: heel = (ank[0] + 2.0, ank[1] + 1.4); toe = (ank[0] - 4.6, ank[1] + 3.4)
        sm = cap_mask((X(heel[0]), heel[1]), (X(toe[0]), toe[1]), 2.7, 2.3) | ell_mask(X(ank[0]), ank[1] + 0.8, 2.8, 2.4)
        F.add('shoe_' + which, sm, sole_mat(o['shoes']), n_cap((X(heel[0]), heel[1] - 1.4), (X(toe[0]), toe[1] - 1.4), 3.6, 3.2, 0.9), z + 1, contour=2, shift=sh)
    if tool:
        axe(F, tool, d, dy)
        arms = ()
    else:
        arms = (('far', wk['fa'], 15, -1, 50.6), ('near', wk['na'], 46, 0, 48.8))
    for which, swing, z, sh, sx in arms:
        s0 = (sx + F.ox, 77.4 + dy); ang = swing * 0.42
        e0 = (s0[0] + np.sin(ang) * 10.4, s0[1] + np.cos(ang) * 10.4)
        ang2 = ang * 1.25 + (-0.18 if swing < 0 else 0.0)
        w0 = (e0[0] + np.sin(ang2) * 9.0, e0[1] + np.cos(ang2) * 9.0)
        S0, E0, W0 = (X(s0[0]), s0[1]), (X(e0[0]), e0[1]), (X(w0[0]), w0[1])
        r0, r1 = d['arm_r']
        am = cap_mask(S0, E0, r0 + 0.3, r0) | cap_mask(E0, W0, r0 - 0.2, r1)
        sl = o['sleeve']
        F.add('arm_' + which, am, (lambda m, s=S0, w=W0, sl=sl: mat_split([(seg_param(s, w)[0] > sl, 's2_skin')] if sl < 1 else [], top)(m)),
              n_limb([S0, E0, W0], [r0 + 0.3, r0, r1], 0.9), z, contour=2, shift=sh)
        hc = (w0[0] + np.sin(ang2) * 2.6, w0[1] + np.cos(ang2) * 2.6)
        F.add('hand_' + which, ell_mask(X(hc[0]), hc[1], 2.6, 3.0), 's2_skin', n_ell(X(hc[0]), hc[1] - 0.4, 2.9, 3.4, 0.9), z + 1, contour=2, shift=sh).nocontour = ('arm_' + which,)
    if b == 'f':   # side on the bust is a soft rounded slope from the collarbone, fullest low (rows ~80-86), back into the ribs
        pass
    F.casts.append((('head', 'ear'), 1 if not F.mir else -1, 2, ('neck', 'torso'), 1))
    F.casts.append((('arm_near', 'hand_near'), 1 if not F.mir else -1, 1, ('torso',), 1))
    f = b == 'f'; ir = 'f' if f else 'm'
    m = {'a': ir + '1', 'b': ir + '2', 'c': ir + '3'}
    g = (["L....", "LLLLL", "aPGW.", "aPPw.", "bPb..", "cb..."] if f else [".....", ".LLLL", "aPGW.", "aPPw.", "bPb..", "cb..."])
    tok = [[(m[ch] if ch in m else ch) for ch in r] for r in g]
    sx = (lambda x, w: W - x - w) if F.mir else (lambda x, w: x)
    sx = (lambda x, w: W - x - w - int(round(F.ox))) if F.mir else (lambda x, w: x + int(round(F.ox)))
    F.stamps.append(('tok', sx(37, 5), 52 + dy, tok, F.mir))
    F.stamps.append(('tok', sx(37, 5), 48 + dy, [list(".lll."), list("l....")] if f else [list("lllll"), list("llll.")], F.mir))
    F.stamps.append(('tok', sx(38, 3), 64 + dy, [list("rrr")] + ([list("RR.")] if f else []), F.mir))
    if f: F.stamps.append(('tok', sx(41, 3), 60 + dy, [['kf', 'kf', 'kf'], ['kf', 'kf', '.']], F.mir))

# ---------------------------------------------------------------- hair for the sample (one style each), on the same lock machinery
class HC:
    """a hair context on a style-2 head (the hair2x helpers take any object with these)"""
    def __init__(s, F):
        s.fac, s.mir, s.side, s.hy, s.ox = F.fac, F.mir, F.side, F.dy, F.ox
        s.skull = F.headmask; s.parts = []; s.stamps = []; s.casts = []
        from scipy import ndimage as ndi
        s.dist = ndi.distance_transform_edt(~s.skull)
    def X(s, x): return W - (x + s.ox) if s.mir else x + s.ox
    def P(s, pts, dy=0): return [(s.X(x), y + s.hy + dy) for x, y in pts]
    def poly(s, pts): return poly_mask(s.P(pts))
    def ell(s, cx, cy, rx, ry): return ell_mask(s.X(cx), cy + s.hy, rx, ry)
    def nell(s, cx, cy, rx, ry, f=0.8): return n_ell(s.X(cx), cy + s.hy, rx, ry, f)
    def above(s, y): return PY < y + s.hy
    def below(s, y): return PY >= y + s.hy
    def shell(s, top, side, y_side=54.0):
        y = PY - s.hy
        t = np.where(y < y_side, side + (top - side) * np.clip((y_side - y) / 16.0, 0, 1), side)
        return s.skull | (s.dist <= t)

def hmass(c, m, origin, dtheta, swirl, keep, mat, seed, z=51, taper=2.6, tjit=2.0, R=3.0, glob=None):
    lk, r, th = HX.locks_of(c, m, origin, dtheta, swirl, seed=seed)
    lk = HX.tips(c, lk, r, m, keep, taper, tjit, seed + 5, th)
    mm = HX.union(lk)
    cx = 47 if c.fac == 'S' else 49 if c.fac == 'N' else 50
    band = HX.shine(c, cx, 52, 19, 19, 0.70, 0.86, mm)   # one bold shine arc on the crown's upper left
    g = glob if glob is not None else c.nell(cx, 50, 21, 23, 0.8)
    HX.add_locks(c, lk, z, g, R=R, mat=mat, band=band, lb=0.05, seed=seed, bias=0.14)
    return mm

def hole_front(c, line): return c.poly(line + [(line[-1][0], 128), (line[0][0], 128)])
def hole_side(c, line): return c.poly(line + [(line[-1][0], 128), (20, 128), (20, line[0][1])])

def hair_swept(F):
    c = HC(F)
    if F.fac == 'S':
        m = c.shell(3.6, 2.2) & c.above(56.0)
        m &= ~hole_front(c, [(29, 56), (31.6, 55.0), (32.6, 50.6), (34.6, 46.8), (37.4, 44.8), (40.6, 45.6), (43.4, 44.2), (46.6, 45.2), (49.6, 44.0),
                             (52.8, 45.4), (55.8, 45.0), (58.6, 46.4), (61.2, 48.6), (63.2, 51.4), (64.4, 55.0), (67, 56)])
        hmass(c, m, (37, 26), 17, 0.4, c.above(42), 's2_hairm', 4)
    elif F.fac == 'N':
        m = c.shell(3.6, 2.2) & ~hole_front(c, [(28, 58), (31, 62.4), (35, 65.6), (40, 67.6), (44, 68.4), (48, 68.8), (52, 68.4), (56, 67.6),
                                                (61, 65.6), (65, 62.4), (68, 58)])
        hmass(c, m, (50, 40), 26, 0.25, c.above(58), 's2_hairm', 2)
    else:
        m = c.shell(3.6, 2.2) | c.ell(38.0, 42.6, 3.8, 2.8)
        m &= ~hole_side(c, [(32.6, 46.2), (36.2, 46.6), (39.6, 45.8), (42.8, 46.6), (45.4, 49.0), (46.8, 52.6), (47.4, 56.4), (49.2, 56.6), (50.4, 53.8),
                            (53.0, 52.6), (56.6, 52.8), (58.4, 55.0), (59.4, 59.0), (61.0, 61.6), (63.8, 62.8), (67, 63)])
        hmass(c, m, (59, 32), 19, -0.35, c.above(42), 's2_hairm', 5)
    F.parts += c.parts

def hair_bob(F):
    """a chin-length bob from a side part on the left, no fringe, the ends tucked behind the jaw corner (the jaw always shows)"""
    c = HC(F)
    if F.fac == 'S':
        side = c.poly([(30.6, 52), (29.6, 60), (30.2, 66.4), (32.6, 69.6), (36.6, 70.4), (38.0, 64)]) | c.poly([(65.4, 52), (66.4, 60), (65.8, 66.4), (63.4, 69.6), (59.4, 70.4), (58.0, 64)])
        m = c.shell(3.2, 2.4) | side
        m &= ~(hole_front(c, [(31.8, 58), (32.4, 53.6), (34.0, 49.4), (37.0, 46.4), (41.0, 44.6), (45.4, 44.0), (49.6, 42.6), (53.0, 43.0), (56.8, 45.0),
                              (60.0, 48.6), (62.0, 53.2), (62.4, 58)]) & c.above(58))
        lk, r, th = HX.locks_of(c, m, (53, 30), 17, 0.25, seed=11)
        lk = HX.tips(c, lk, r, m, c.above(66), 1.6, 1.0, 16, th)
        mm = HX.union(lk); band = HX.shine(c, 47, 52, 19, 19, 0.70, 0.86, mm)
        g = c.nell(47, 50, 21, 23, 0.8)
        for i, q in enumerate(lk):   # on the head above the ear; below it, behind the jaw
            for part, z in ((q & c.above(58), 51), (q & c.below(58), 49.5)):
                if part.sum():
                    p = Part('hair', part, 's2_hairf', HX.n_dome(q, R=3.0, f=0.9) + g, z + i * 0.001, contour=1, mincl=4, pattern=np.where(part, band, 0), bias=0.14)
                    p.nocontour = ('hair',); c.parts.append(p)
    elif F.fac == 'N':
        m = c.shell(3.2, 2.4) | c.poly([(30.4, 52), (65.6, 52), (66.6, 62), (65.4, 68.6), (60.0, 70.8), (48, 71.4), (36.0, 70.8), (30.6, 68.6), (29.4, 62)])
        hmass(c, m, (44, 38), 18, -0.15, c.above(66), 's2_hairf', 12, taper=1.6, tjit=1.0)
    else:
        m = c.shell(3.2, 2.4) | c.poly([(50, 44), (64, 40), (68.4, 50), (68.6, 60), (67.4, 66.4), (64.0, 70.2), (58.0, 70.6), (54.4, 69.4)])
        m &= ~hole_side(c, [(33.0, 46.8), (36.6, 46.4), (40.0, 45.6), (43.2, 46.8), (45.6, 49.6), (46.8, 53.8), (48.8, 58.4), (52.0, 61.6), (55.4, 64.0),
                            (57.8, 66.4), (59.0, 69.4), (59.8, 128)])
        hmass(c, m, (58, 34), 18, -0.2, c.above(66), 's2_hairf', 13, taper=1.6, tjit=1.0)
    F.parts += c.parts

HAIRS = {'swept': hair_swept, 'bob': hair_bob}

def draw(body, fac, frame, outfit, hair):
    F = Fig(body, fac, frame, outfit, hair)
    if F.side: side(F)
    else: front(F, back=fac == 'N')
    if hair: HAIRS[hair](F)
    return render(F.parts, [(st[1], st[2], st[3], st[4]) for st in F.stamps], F.casts + [(('hair',), 1 if not F.mir else -1, 2, ('head', 'ear'), 1)], bold=True)

SETS = [('m_tee_swept', 'm', 'tee_m', 'swept'), ('f_plaid_bob', 'f', 'plaid_f', 'bob'), ('f_crop_bob', 'f', 'crop_f', 'bob')]
COLS = [('idle', 'S', 0), ('idle', 'W', 0), ('idle', 'N', 0), ('idle', 'E', 0), ('walk', 'W', 0), ('walk', 'W', 1), ('walk', 'W', 2), ('walk', 'W', 3)]

def gif(frames, path, ms, k=3, bg=(78, 74, 52, 255)):
    fr = [Image.alpha_composite(Image.new('RGBA', f.size, bg), f).resize((f.width * k, f.height * k), Image.NEAREST).convert('P', palette=Image.ADAPTIVE) for f in frames]
    fr[0].save(path, save_all=True, append_images=fr[1:], duration=ms, loop=0)

def main():
    os.makedirs(os.path.join(OUT, 'frames'), exist_ok=True)
    for name, body, outfit, hair in SETS[:2]:
        walk = [draw(body, 'W', ('walk', i), outfit, hair) for i in range(4)]
        gif([f.crop((8, 24, 88, 126)) for f in walk], os.path.join(OUT, f'{name}_walk_W.gif'), WALK_MS)
        sw = [draw(body, 'W', ('axe', i), outfit, hair) for i in range(len(AXE))]
        strip = Image.new('RGBA', (96 * len(sw), 128), (0, 0, 0, 0))
        for i, f in enumerate(sw): strip.alpha_composite(f, (i * 96, 0)); f.save(os.path.join(OUT, 'frames', f'{name}_axe_W{i}.png'))
        strip.save(os.path.join(OUT, f'{name}_axe_W_sheet.png'))
        gif([f.crop((0, 24, 96, 126)) for f in sw], os.path.join(OUT, f'{name}_axe_W.gif'), [t['ms'] for t in AXE])
    for name, body, outfit, hair in SETS:
        sh = Image.new('RGBA', (W * len(COLS), H), (0, 0, 0, 0))
        for i, (kind, fac, fi) in enumerate(COLS):
            im = draw(body, fac, (kind, fi), outfit, hair)
            sh.alpha_composite(im, (i * W, 0)); im.save(os.path.join(OUT, 'frames', f'{name}_{kind}_{fac}{fi if kind == "walk" else ""}.png'))
        sh.save(os.path.join(OUT, name + '_sheet.png'))
        json.dump({'fw': W, 'fh': H, 'ax': 48, 'ay': 120, 'cols': [f'{k}_{f}{i if k == "walk" else ""}' for k, f, i in COLS]},
                  open(os.path.join(OUT, name + '_sheet.json'), 'w'))
        print('wrote', name)

if __name__ == '__main__':
    main()
