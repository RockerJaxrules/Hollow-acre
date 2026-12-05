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
# the head: TALL for the style (about 40-45% of the height with the hair) but NARROW, an adult skull clearly inside the shoulders:
# 24 px wide in her 31 px shoulders, 25 in his 35; a jaw corner and a chin (hers narrow, his square), never a round baby face
HEADF = {'f': [(37.0, 0), (37.4, 3.6), (38.4, 6.4), (40, 8.8), (42, 10.4), (44.5, 11.4), (47, 11.9), (50, 12.0), (53, 11.9), (56, 11.5),
               (59, 10.8), (61.5, 9.8), (63.6, 8.4), (65.6, 6.6), (67.4, 4.8), (68.8, 3.2), (69.8, 1.6), (70.2, 0.4)],
         'm': [(37.0, 0), (37.4, 3.8), (38.4, 6.6), (40, 9.0), (42, 10.6), (44.5, 11.6), (47, 12.2), (50, 12.4), (53, 12.4), (56, 12.2),
               (59, 11.8), (61.6, 11.2), (63.4, 10.4), (65.0, 9.0), (66.6, 7.4), (68.2, 6.2), (69.6, 5.4), (70.8, 4.4), (71.4, 2.6)]}
# side profiles (facing left): a brow, a small nose, lips, a chin forward of them, the jaw's corner under the ear (his marked)
HEADS = {'f': [(50, 37.0), (55.6, 37.8), (59.6, 40.6), (61.8, 45), (62.6, 50), (62.2, 55), (60.8, 59.6), (58.8, 62.8), (56.4, 65.0),
               (53.4, 66.4), (50.0, 67.8), (46.6, 69.2), (43.4, 70.2), (41.4, 69.8), (40.2, 68.6), (39.8, 67.4), (39.0, 66.4), (39.4, 65.4),
               (38.4, 64.4), (38.4, 63.2), (36.6, 62.6), (35.8, 61.4), (36.8, 59.6), (37.6, 57.4), (38.0, 55.2), (37.6, 52.2), (38.0, 48.2),
               (39.8, 43.4), (43.0, 39.6), (46.4, 37.6)],
         'm': [(50, 37.0), (55.6, 37.8), (59.6, 40.6), (61.8, 45), (62.6, 50), (62.2, 55), (61.0, 59.8), (60.0, 63.4), (58.6, 65.8),
               (55.0, 67.4), (50.6, 68.8), (46.4, 70.2), (42.8, 71.0), (40.6, 70.6), (39.6, 69.2), (39.2, 67.8), (38.4, 66.8), (38.8, 65.8),
               (37.8, 64.8), (37.8, 63.4), (35.8, 62.8), (35.0, 61.4), (36.2, 59.6), (37.0, 57.4), (37.4, 55.2), (37.0, 52.2), (37.4, 48.2),
               (39.4, 43.4), (42.8, 39.6), (46.4, 37.6)]}
# the torso: her shoulders 31, waist 20, hips 27; his shoulders 35, straight
TORSOF = {'f': [(7.2, 74.6), (12.4, 75.2), (15.0, 76.8), (15.4, 79.0), (14.4, 82), (12.8, 85), (10.8, 88), (10.0, 90), (10.8, 92.4), (12.6, 95),
                (13.6, 97.4), (13.6, 100.4)],
          'm': [(8.6, 74.6), (15.0, 75.0), (17.4, 76.6), (17.6, 79.4), (16.6, 83), (15.0, 87), (13.6, 91), (13.2, 95), (13.2, 100.4)]}
TORSOS = {'f': [(44, 75), (51.6, 74.6), (54.6, 76.4), (55.6, 80), (54.8, 85.6), (53.8, 90), (55.4, 94.6), (55.6, 100.4), (42.0, 100.4),
                (42.2, 95.4), (42.8, 91.6), (42.8, 89.0), (41.6, 88.2), (40.0, 87.0), (39.2, 85.2), (39.0, 83.2), (39.6, 81.0), (40.8, 78.8), (42.6, 76.4)],
          'm': [(42.6, 75), (52.6, 74.6), (56.0, 76.4), (57.0, 81), (56.0, 87.6), (55.2, 93), (55.6, 100.4), (41.8, 100.4), (42.0, 94.6),
                (41.2, 88.0), (40.6, 82.0), (41.4, 77.4)]}
DIM = {'f': dict(arm_x=15.0, arm_r=(2.9, 2.4), leg_x=6.0, thigh=5.0, shin=4.0, nw=3.8),
       'm': dict(arm_x=17.4, arm_r=(3.4, 2.9), leg_x=6.4, thigh=5.4, shin=4.3, nw=4.8)}
HIP_Y, ANK_Y = 99.0, 116.4
OUTFITS = {
    'tee_m':   dict(top='s2_tee', kind='tee', hem=96.6, sleeve=0.40, bottom='s2_denim', bot='long', shoes='s2_shoe', belt='s2_belt'),
    'plaid_f': dict(top='s2_plaid', kind='shirt', hem=96.4, sleeve=1.0, bottom='s2_denim', bot='long', shoes='s2_shoe', belt='s2_belt', plaid=True),
    'crop_f':  dict(top='s2_moss', kind='crop', hem=88.6, sleeve=0.18, bottom='s2_wash', bot='short', shoes='s2_canv', belt=None),
}
WALK = {   # body bob, near/far ankle (x offset from the hip, lift), near/far arm swing; the stride of a shorter adult leg
    0: dict(dy=2, nl=(-6.4, 0), fl=(6.2, 1.2), na=1, fa=-1),
    1: dict(dy=0, nl=(-1.6, 0), fl=(4.8, 3.4), na=0.25, fa=-0.25),
    2: dict(dy=2, nl=(6.2, 1.2), fl=(-6.4, 0), na=-1, fa=1),
    3: dict(dy=0, nl=(4.8, 3.4), fl=(-1.6, 0), na=-0.25, fa=0.25),
}

# grip (the near hand), the haft's direction from the grip to the head, the upper body's lean (ox) and drop (dy), the feet, depth
AXE = [dict(g=(42.0, 96.0), d=(-0.30, 0.95), ox=0.0, dy=0, nl=(-3.4, 0), fl=(3.6, 0), z=47, ms=100),    # 0 ready: the head resting by the feet
       dict(g=(50.0, 85.0), d=(0.85, -0.53), ox=1.6, dy=3, nl=(-3.8, 0), fl=(4.0, 0), z=47, ms=120),    # 1 anticipation: drawn back at the hip, the knees give
       dict(g=(56.0, 60.0), d=(0.70, 0.71), ox=3.0, dy=-3, nl=(-4.0, 0), fl=(4.2, 0), z=14, ms=170),   # 2 wind-up, held: behind the back, stretched tall
       dict(g=(31.0, 66.0), d=(-0.34, -0.94), ox=-1.0, dy=0, nl=(-4.6, 0), fl=(4.2, 0), z=52, ms=60),  # 3 the strike: overhead, ahead of the face
       dict(g=(31.0, 80.0), d=(-0.97, -0.10), ox=-3.0, dy=2, nl=(-5.2, 0), fl=(4.4, 0), z=47, ms=50),  # 4 in-between: level at the chest, dropping
       dict(g=(33.4, 91.0), d=(-0.70, 0.71), ox=-4.0, dy=4, nl=(-5.8, 0), fl=(4.6, 0), z=47, ms=150),  # 5 impact: crouched, held (the hit frame)
       dict(g=(37.4, 92.0), d=(-0.55, 0.83), ox=-2.0, dy=2, nl=(-5.0, 0), fl=(4.4, 0), z=47, ms=130)]  # 6 follow-through and recover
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
    tip = (gx + 28 * ux, gy + 28 * uy); butt = (gx - 5.0 * ux, gy - 5.0 * uy)   # a big, chunky tool (the style's): 33 px
    P2 = lambda u, v: (X(tip[0] + u * ux + v * nx), tip[1] + u * uy + v * ny)
    head = poly_mask([P2(u, v) for u, v in [(-7.6, -3.2), (1.0, -3.2), (1.2, 1.8), (3.4, 8.8), (2.0, 10.4), (-10.4, 10.4), (-11.6, 8.8), (-8.0, 1.8)]])
    edge = poly_mask([P2(u, v) for u, v in [(3.6, 8.0), (2.0, 10.4), (-10.4, 10.4), (-11.8, 8.0)]]) & head
    haft = cap_mask((X(butt[0]), butt[1]), (X(tip[0] + 0.8 * ux), tip[1] + 0.8 * uy), 2.0) & ~head
    sx_, sy_ = PX - X(gx), PY - gy; along = (sx_ * (-ux if F.mir else ux) + sy_ * uy)
    grain = np.where(haft & ((np.floor(along) % 7) < 2) & ((sx_ * uy - sy_ * (-ux if F.mir else ux)) > 0.2), -1, 0)   # wood grain along the haft
    z = t['z']
    F.add('haft', haft, 's2_wood', n_cap((X(butt[0]), butt[1]), (X(tip[0]), tip[1]), 2.2, 2.2, 0.9), z, contour=2, pattern=grain)
    F.add('axehead', head, 's2_steel', n_dome(head, R=3.0, f=0.9), z + 0.2, contour=2, pattern=np.where(edge, 2, 0)).nocontour = ('haft',)
    d = DIM[F.body]; r0, r1 = d['arm_r']
    for which, sx, hand, zz, sh in (('far', 50.6, (gx + 5.0 * ux, gy + 5.0 * uy), 15 if z > 20 else 13, -1), ('near', 48.8, (gx, gy), 46 if z < 50 else 53, 0)):
        S0 = (X(sx + F.ox), 77.4 + dy); T = (X(hand[0]), hand[1])
        e1 = G.two_bone(S0, T, 10.4, 9.6, 1); e2 = G.two_bone(S0, T, 10.4, 9.6, -1)
        E0 = e1 if e1[1] > e2[1] else e2   # the elbow hangs low
        W0 = (T[0] - (T[0] - E0[0]) * 0.22, T[1] - (T[1] - E0[1]) * 0.22)
        am = cap_mask(S0, E0, r0 + 0.3, r0) | cap_mask(E0, W0, r0 - 0.2, r1)
        sl = F.o['sleeve']
        F.add('arm_' + which, am, (lambda m, s=S0, w=W0, sl=sl: mat_split([(seg_param(s, w)[0] > sl, 's2_skin')] if sl < 1 else [], F.o['top'])(m)),
              n_limb([S0, E0, W0], [r0 + 0.3, r0, r1], 0.9), zz, contour=2, shift=sh)
        hz = (z + 1.0) if (which == 'far' and z > 20) else zz + 1.5   # the far hand is on the haft, in front of the body like the axe
        F.add('hand_' + which, ell_mask(T[0], T[1], 2.8, 3.0), 's2_skin', n_ell(T[0], T[1] - 0.4, 3.0, 3.2, 0.9), hz, contour=2, shift=0 if hz > 20 else sh).nocontour = ('arm_' + which,)

def front(F, back=False):
    b = F.body; d = DIM[b]; o = F.o; dy = F.dy; cx = 48.0
    prof = HEADF[b]
    hm = poly_mask([(cx - hw, y + dy) for y, hw in prof] + [(cx + hw, y + dy) for y, hw in prof[::-1]]); F.headmask = hm
    F.add('head', hm, 's2_skin', n_ell(cx + 2.0, 52 + dy, 17, 24, 0.42) if not back else n_ell(cx - 3, 46 + dy, 15, 22, 0.55), 50, contour=2, bias=0.06)
    ex = max(hw for _, hw in prof)
    for sg in (-1, 1):
        F.add('ear', ell_mask(cx + sg * ex, 55.6 + dy, 2.0, 3.6) & ~hm, 's2_skin', n_ell(cx + sg * (ex - 0.8), 55.2 + dy, 2.6, 3.8, 0.6), 49, contour=0)
    nw = d['nw']
    F.add('neck', poly_mask([(cx - nw, 66 + dy), (cx + nw, 66 + dy), (cx + nw + 0.6, 77 + dy), (cx - nw - 0.6, 77 + dy)]), 's2_skin',
          n_cap((cx, 66 + dy), (cx, 77 + dy), nw + 0.4, nw + 0.4, 0.6), 30, contour=0, bias=-0.3)
    tp = TORSOF[b]
    tm = poly_mask([(cx - a, y + dy) for a, y in tp] + [(cx + a, y + dy) for a, y in tp[::-1]])
    if o['bot'] == 'short': tm &= ~poly_mask([(cx - 1.4, 102), (cx - 0.5, 98.6 + dy), (cx + 0.5, 98.6 + dy), (cx + 1.4, 102)])
    top, bot, hem = o['top'], o['bottom'], o['hem'] + dy
    rules = [(PY >= hem, bot)]
    if o['kind'] == 'crop': rules = [(PY >= hem, 's2_skin'), (PY >= 94.6 + dy, bot)]
    if o.get('belt'): rules.append(((PY >= hem) & (PY < hem + 2.0), o['belt']))
    if not back:
        if o['kind'] == 'crop':   # a scoop neckline: a subtle line at the bust, never a hard streak
            rules.insert(0, (poly_mask([(cx - 6.6, 74.4 + dy), (cx + 6.6, 74.4 + dy), (cx + 5.4, 77.0 + dy), (cx + 3.0, 78.6 + dy),
                                        (cx + 0.8, 79.2 + dy), (cx - 0.8, 79.2 + dy), (cx - 3.0, 78.6 + dy), (cx - 5.4, 77.0 + dy)]), 's2_skin'))
        elif o['kind'] == 'tee': rules.insert(0, (poly_mask([(cx - 4.6, 74.4 + dy), (cx + 4.6, 74.4 + dy), (cx + 2.6, 77.4 + dy), (cx - 2.6, 77.4 + dy)]), 's2_skin'))
        else: rules.insert(0, (poly_mask([(cx - 3.6, 74.4 + dy), (cx + 3.6, 74.4 + dy), (cx + 0.6, 79.2 + dy), (cx - 0.6, 79.2 + dy)]), 's2_skin'))
    pat = plaid_pattern(cx - 0.5, 75 + dy, tm & (PY < hem)) if o.get('plaid') else None
    if o['kind'] == 'crop': pat = np.where(tm & (PY >= hem - 2) & (PY < hem), -1, 0)
    fold = np.zeros((H, W), int)
    for sg in (-1, 1):   # a pull from each shoulder and a crease above the waistband, locked to the torso
        fold[cap_mask((cx + sg * 10.6, 79.0 + dy), (cx + sg * 6.4, 85.0 + dy), 0.55) & tm & (PY < hem)] = -1
        fold[cap_mask((cx + sg * 8.4, 91.0 + dy), (cx + sg * 5.0, 93.4 + dy), 0.55) & tm & (PY < hem)] = -1
    pat = fold if pat is None else pat + fold
    F.add('torso', tm, mat_split(rules, top), n_dome(tm, R=8, f=0.85), 40, contour=1, pattern=pat)
    if o['kind'] == 'shirt' and not back:   # collar wings
        for sg in (-1, 1):
            F.add('collar', poly_mask([(cx + sg * 0.6, 79.2 + dy), (cx + sg * 4.8, 74.0 + dy), (cx + sg * 6.6, 75.6 + dy), (cx + sg * 2.4, 79.6 + dy)]),
                  top, n_ell(cx + sg * 3.4, 76 + dy, 5, 5, 0.4), 42, contour=2, bias=0.25)
        F.stamps.append(('tok', int(cx), 80 + dy, [['1']] * 15, False))
    if b == 'f' and not back:   # a modest bust, the fullness low, soft forms blended into the chest
        tn = n_dome(tm, R=6, f=0.6); tn = tn / np.maximum(1e-6, np.linalg.norm(tn, axis=0))
        for sg in (-1, 1):
            bx, by = cx + sg * 5.0, 82.0 + dy   # natural: the fullness low, a soft under-shadow
            bm = (ell_mask(bx, by, 5.4, 3.8) | ell_mask(bx - sg * 0.4, by - 2.0, 4.6, 2.8)) & tm
            nb = n_ell(bx, by - 0.8, 5.0, 4.4, 0.8); nb = nb / np.maximum(1e-6, np.linalg.norm(nb, axis=0))
            br = [(PY < 78.6 + dy, 's2_skin')] if o['kind'] == 'crop' else []
            F.add('bust', bm, mat_split(br, top), 0.7 * nb + 0.3 * tn, 41, contour=0, pattern=(plaid_pattern(cx - 0.5, 75 + dy, bm) if o.get('plaid') else None))
        if o['kind'] != 'crop': F.casts.append((('bust',), 0, 1, ('torso',), 1))
        else: F.stamps.append(('tok', int(cx), 76 + dy, [list("2"), list("2"), list("2"), list("2")], False))   # one soft 1 px line, 4 long, no fork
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
    # big adult eyes, almond (wider than tall): a heavy upper lid, the iris dark at the top, a 2 px glint that survives at 1x, no
    # light pixels under the eye (they read as a tear)
    if f: g = ["LL.....", ".LLLLLL", ".WaGGaL", ".WaPPaw", "..bbbb."]
    else: g = [".......", ".LLLLL.", "LWaGGaL", ".WaPPaw", "..bbbb."]
    F.stamps.append(('tok', 37, 51 + dy, tok(g), False)); F.stamps.append(('tok', 96 - 37 - 7, 51 + dy, tok(g), True))
    bL = ["..lll..", ".l....."] if f else ["lllllll", "llllll."]   # hers arched and fine, his straight and heavy
    F.stamps.append(('tok', 37, 48 + dy, tok(bL), False)); F.stamps.append(('tok', 96 - 37 - 7, 48 + dy, tok(bL), True))
    F.stamps.append(('tok', 48, 58 + dy, [list(".n"), list("nn")], False))                                     # the nose
    F.stamps.append(('tok', 45, 63 + dy, [list(".rrrrr")] + ([list("..RRR.")] if f else []), False))          # the mouth
    if f:
        k = 'kf'; bl = [[k, k, k], [k, k, '.']]
        F.stamps.append(('tok', 36, 59 + dy, bl, False)); F.stamps.append(('tok', 96 - 36 - 3, 59 + dy, bl, True))
    else:   # his cheekbone's shadow under the eye on the shaded side, and the jaw's corner
        F.stamps.append(('tok', 57, 57 + dy, [list("2."), list("22"), list(".2")], False))
        F.stamps.append(('tok', 56, 64 + dy, [list("..2"), list(".22"), list("22.")], False))

def side(F):
    b = F.body; d = DIM[b]; o = F.o; X = F.X
    kind, fi = F.frame
    tool = AXE[fi] if kind == 'axe' else None
    wk = WALK[fi] if kind == 'walk' else dict(dy=tool['dy'], nl=tool['nl'], fl=tool['fl'], na=0, fa=0) if tool else dict(dy=0, nl=(0.0, 0), fl=(1.2, 0), na=0, fa=0)
    dy = wk['dy']; F.dy = dy
    if tool: F.ox = tool['ox']
    elif kind == 'walk': F.ox = -1.0   # a walk leans into the step
    hm = poly_mask(F.P(HEADS[b], dy)); F.headmask = hm
    XU = F.XU
    F.add('head', hm, 's2_skin', n_ell(XU(46), 52 + dy, 21, 24, 0.4), 50, contour=2, bias=0.08 + (0.06 if F.mir else 0))
    F.add('ear', ell_mask(XU(52.6), 56.0 + dy, 2.4, 3.6), 's2_skin', n_ell(XU(52.0), 55.6 + dy, 2.8, 4.0, 0.7), 51, contour=0)   # solid: a ringed ear reads as a 0
    F.add('neck', poly_mask(F.P([(45.4, 66), (52.4, 66), (53.4, 77), (44.8, 77)], dy)), 's2_skin', n_cap((XU(49), 66 + dy), (XU(49), 77 + dy), 4.6, 4.6, 0.6), 30, contour=0, bias=-0.3)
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
    g = (["L....", "LLLLL", "aGGW.", "aPPw.", "bbb.."] if f else [".....", ".LLLL", "aGGW.", "aPPw.", "bbb.."])
    tok = [[(m[ch] if ch in m else ch) for ch in r] for r in g]
    sx = (lambda x, w: W - x - w) if F.mir else (lambda x, w: x)
    sx = (lambda x, w: W - x - w - int(round(F.ox))) if F.mir else (lambda x, w: x + int(round(F.ox)))
    F.stamps.append(('tok', sx(38, 5), 51 + dy, tok, F.mir))
    F.stamps.append(('tok', sx(38, 5), 48 + dy, [list(".lll."), list("l....")] if f else [list("lllll"), list("llll.")], F.mir))
    F.stamps.append(('tok', sx(39, 3), 63 + dy, [list("rrr")] + ([list("RR.")] if f else []), F.mir))
    if f: F.stamps.append(('tok', sx(41, 3), 58 + dy, [['kf', 'kf', 'kf'], ['kf', 'kf', '.']], F.mir))
    else: F.stamps.append(('tok', sx(55, 3), 63 + dy, [list("..2"), list(".22"), list("22.")], F.mir))   # his jaw's corner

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

def hmass(c, m, origin, dtheta, swirl, keep, mat, seed, z=51, taper=2.6, tjit=2.0, R=3.2, glob=None, rscale=14.0):
    lk, r, th = HX.locks_of(c, m, origin, dtheta, swirl, seed=seed, rscale=rscale)
    lk = HX.tips(c, lk, r, m, keep, taper, tjit, seed + 5, th)
    mm = HX.union(lk)
    cx = 47 if c.fac == 'S' else 49 if c.fac == 'N' else 50
    band = HX.shine(c, cx, 52, 16, 19, 0.62, 0.86, mm) * 2   # one broad, bright shine band on the crown's upper left
    g = glob if glob is not None else c.nell(cx, 50, 18, 23, 0.8)
    HX.add_locks(c, lk, z, g, R=R, mat=mat, band=band, lb=0.03, seed=seed, bias=0.06)
    return mm

def hole_front(c, line): return c.poly(line + [(line[-1][0], 128), (line[0][0], 128)])
def hole_side(c, line): return c.poly(line + [(line[-1][0], 128), (20, 128), (20, line[0][1])])

def hair_swept(F):
    """swept from a part on his right across the brow, kept 2-3 px off the brows; the sides cover the ear tops, ending above the
    jaw; a soft nape"""
    c = HC(F)
    if F.fac == 'S':
        m = c.shell(3.4, 1.8) & c.above(53.4)
        m &= ~hole_front(c, [(31, 53.4), (34.6, 52.6), (35.4, 49.4), (36.8, 46.6), (39.2, 45.2), (42.0, 45.4), (45.0, 44.0), (48.0, 45.0), (51.0, 44.2),
                             (54.0, 45.4), (56.8, 45.8), (59.0, 47.8), (60.6, 51.0), (61.4, 52.8), (65, 53.4)])
        hmass(c, m, (36, 22), 21, 0.45, c.above(42), 's2_hairm', 4)
    elif F.fac == 'N':
        m = c.shell(3.4, 1.8) & ~hole_front(c, [(30, 56), (33, 60.6), (37, 63.6), (41, 65.2), (44.6, 66.0), (48, 66.4), (51.4, 66.0), (55, 65.2),
                                                (59, 63.6), (63, 60.6), (66, 56)])
        hmass(c, m, (50, -8), 7.5, 0.0, c.above(58), 's2_hairm', 2, rscale=40.0)   # locks hanging from high above: no pinwheel
    else:
        m = c.shell(3.4, 1.8) | c.ell(39.0, 42.4, 3.4, 2.6)
        m &= ~hole_side(c, [(33.0, 45.8), (36.6, 46.4), (40.0, 45.8), (43.2, 46.8), (45.2, 49.2), (46.2, 52.8), (47.0, 55.6), (48.8, 55.8), (49.6, 52.6),
                            (51.6, 51.8), (55.0, 52.2), (56.6, 54.4), (57.4, 58.4), (58.8, 61.4), (61.4, 63.0), (66, 63.2)])
        hmass(c, m, (58, 30), 21, -0.35, c.above(42), 's2_hairm', 5)
    F.parts += c.parts

def hair_bob(F):
    """a chin-length bob from a side part on her left, no fringe (the forehead shows), its ends tucked BEHIND the jaw corner"""
    c = HC(F)
    if F.fac == 'S':
        side = c.poly([(33.4, 54), (32.6, 61), (33.2, 66.4), (35.4, 69.2), (39.0, 69.6), (40.0, 64)]) | c.poly([(62.6, 54), (63.4, 61), (62.8, 66.4), (60.6, 69.2), (57.0, 69.6), (56.0, 64)])
        m = c.shell(3.0, 2.2) | side
        m &= ~(hole_front(c, [(34.6, 58), (35.0, 53.6), (36.2, 49.8), (38.6, 46.8), (42.0, 45.0), (45.6, 44.6), (49.6, 43.2), (52.8, 43.8), (56.0, 45.6),
                              (58.6, 48.8), (60.4, 53.0), (60.8, 58)]) & c.above(58))
        lk, r, th = HX.locks_of(c, m, (53, 28), 21, 0.25, seed=11)
        lk = HX.tips(c, lk, r, m, c.above(66), 1.6, 1.0, 16, th)
        mm = HX.union(lk); band = HX.shine(c, 47, 52, 16, 19, 0.62, 0.86, mm) * 2
        g = c.nell(47, 50, 18, 23, 0.8)
        for i, q in enumerate(lk):   # on the head above the ear; below it, behind the jaw
            for part, z in ((q & c.above(58), 51), (q & c.below(58), 49.5)):
                if part.sum():
                    p = Part('hair', part, 's2_hairf', HX.n_dome(q, R=3.2, f=0.9) + g, z + i * 0.001, contour=1, mincl=4, pattern=np.where(part, band, 0), bias=0.06)
                    p.nocontour = ('hair',); c.parts.append(p)
    elif F.fac == 'N':
        m = c.shell(3.0, 2.2) | c.poly([(33.0, 52), (63.0, 52), (64.2, 62), (63.2, 67.6), (58.6, 69.8), (48, 70.4), (37.4, 69.8), (32.8, 67.6), (31.8, 62)])
        hmass(c, m, (46, -8), 7.5, 0.0, c.above(66), 's2_hairf', 12, taper=1.6, tjit=1.0, rscale=40.0)
    else:
        m = c.shell(3.0, 2.2) | c.poly([(50, 44), (62, 40), (65.8, 50), (66.0, 59), (65.0, 65.4), (62.0, 69.2), (57.0, 69.6), (53.8, 68.4)])
        m &= ~hole_side(c, [(33.4, 46.6), (37.0, 46.0), (40.4, 45.2), (43.4, 46.4), (45.6, 49.4), (46.6, 53.6), (48.4, 57.8), (51.4, 60.8), (54.4, 63.0),
                            (56.6, 65.4), (57.8, 68.4), (58.6, 128)])
        hmass(c, m, (57, 32), 21, -0.2, c.above(66), 's2_hairf', 13, taper=1.6, tjit=1.0)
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

def stump(im):
    """the target on the next square (half a square, 32 px at 2x, ahead of the feet): for judging the swing only, not part of
    the sprite"""
    from PIL import ImageDraw
    g = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.rectangle((8, 108, 24, 121), fill=(92, 62, 38, 255), outline=(26, 14, 8, 255)); d.ellipse((8, 104, 24, 111), fill=(176, 140, 92, 255), outline=(26, 14, 8, 255))
    g.alpha_composite(im); return g

def track(frames, step=6):
    """a ground track under an in-place walk, scrolled one stride share a frame, so a planted foot can be seen not to slide"""
    from PIL import ImageDraw
    out = []
    for i, f in enumerate(frames):
        g = Image.new('RGBA', f.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
        d.line((0, f.height - 4, f.width, f.height - 4), fill=(40, 32, 20, 255))
        for x in range(-24, f.width + 24, 12): xx = x + (i * step) % 12; d.line((xx, f.height - 4, xx - 2, f.height - 1), fill=(40, 32, 20, 255))
        g.alpha_composite(f); out.append(g)
    return out

def gif(frames, path, ms, k=3, bg=(78, 74, 52, 255)):
    fr = [Image.alpha_composite(Image.new('RGBA', f.size, bg), f).resize((f.width * k, f.height * k), Image.NEAREST).convert('P', palette=Image.ADAPTIVE) for f in frames]
    fr[0].save(path, save_all=True, append_images=fr[1:], duration=ms, loop=0)

def main():
    os.makedirs(os.path.join(OUT, 'frames'), exist_ok=True)
    for name, body, outfit, hair in SETS[:2]:
        walk = [draw(body, 'W', ('walk', i), outfit, hair) for i in range(4)]
        gif(track([f.crop((8, 24, 88, 126)) for f in walk]), os.path.join(OUT, f'{name}_walk_W.gif'), WALK_MS)
        sw = [draw(body, 'W', ('axe', i), outfit, hair) for i in range(len(AXE))]
        strip = Image.new('RGBA', (96 * len(sw), 128), (0, 0, 0, 0))
        for i, f in enumerate(sw): strip.alpha_composite(stump(f), (i * 96, 0)); f.save(os.path.join(OUT, 'frames', f'{name}_axe_W{i}.png'))
        strip.save(os.path.join(OUT, f'{name}_axe_W_sheet.png'))
        gif([stump(f).crop((0, 24, 96, 126)) for f in sw], os.path.join(OUT, f'{name}_axe_W.gif'), [t['ms'] for t in AXE])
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
