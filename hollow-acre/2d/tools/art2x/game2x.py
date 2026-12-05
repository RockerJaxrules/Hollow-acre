"""The player's 2x BASE BODY layers for the game (phase 1a): female and male, every clip and facing of today's sheets, in
the slot base colours so skin tone and recolouring keep working.

Motion: every frame is posed from today's 1x frame (pose1x.py) so frame counts, timing and poses stay exactly as they are:
  - hands and feet at body level land on twice their 1x points (tools, the ground and the 1x layers still meet them);
  - a hand raised to the head is mapped into the adult head's space (the 2x head is smaller and higher);
  - the head and torso move by twice their 1x offsets (bob, crouch, flinch); arms and legs are two-bone limbs.
Drawing: the art standard (STANDARD.md) through player2x's renderer: one top-left light, volumes, ramps, clean clusters.

  python3 game2x.py [f|m] [--rows 8,9,10,11]     -> game/pl_base_{f,m}[_tool].png
  python3 game2x.py install                         -> spr/hd/ (male = pl_base, female = pl_basef: see the notes)
"""
import os, sys, json
import numpy as np
from PIL import Image
import player2x as X2
from player2x import (H, W, PX, PY, poly_mask, ell_mask, cap_mask, seg_param, n_ell, n_cap, n_dome, n_limb, Part, render, hx, RAMPS,
                      MAT_ID, MAT_NAME, FACE, CAP)
import pose1x

HERE = os.path.dirname(os.path.abspath(__file__))
GAME = os.path.join(HERE, 'game')
TOOLS = ['axe', 'can', 'hoe', 'pick', 'rod']
TOOL2_ADJ = {'axe': {'W': {1: [8, -3, 15], 5: [0, 0, -26], 6: [0, 0, -26]}, 'E': {1: [-8, -3, -15], 5: [0, 0, 26], 6: [0, 0, 26]}},
             'pick': {'W': {1: [8, -3, 25]}, 'E': {1: [-8, -3, -25]}}}   # keep in step with toolfx.js TOOL2_ADJ
TOOLROW = False

# ---------------------------------------------------------------- slot palettes (the character maker recolours these exactly)
S = pose1x.SLOTS
def slot_ramp(s):
    f, o = S[s]['fill'], S[s]['out']
    # standard steps -> slot steps: deep->shadow, shadow->mid, base->base, light->light, highlight->light
    return [o[3], f[1], f[2], f[3], f[4], f[4]], [o[3], o[1], o[2], o[3], o[4], o[4]]
SLOT_OUT = {}
for s in ('skin', 'hand', 'wrist', 'ankle', 'shin', 'knee'):
    r, o = slot_ramp(s); RAMPS[('skin_s' if s == 'skin' else 'skin_' + s)] = r
# the base's plain tee and shorts: today's fixed greys (not a slot)
RAMPS['undl'] = ['#1a1520', '#3a3348', '#51495e', '#6e6a72', '#8c8884', '#8c8884']
RAMPS['undl2'] = ['#130f18', '#262032', '#352e42', '#48444e', '#5e5a5c', '#5e5a5c']
for k in list(RAMPS):
    if k not in MAT_ID: MAT_ID[k] = len(MAT_NAME); MAT_NAME.append(k)
for k in ('skin_s', 'skin_hand', 'skin_wrist', 'skin_ankle', 'skin_shin', 'skin_knee', 'undl', 'undl2'): CAP[k] = 4
X2.FLOOR.update({'undl': 2, 'undl2': 2})   # plain cloth: no deep blots inside
X2.MINCL.update({k: 5 for k in ('skin_s', 'skin_hand', 'skin_wrist', 'skin_ankle', 'skin_shin', 'skin_knee')})
X2.MINCL.update({'skin_hand': 3, 'skin_wrist': 3, 'skin_knee': 3, 'skin_ankle': 3})   # small joint bands
# face colours: brows and iris in their slots, lash/sclera/glint fixed (as today), lips in the skin slot
e = S['eye']['fill']; b = S['brow']['fill']; sk = S['skin']['fill']
FACE.update({'L': '#201918', 'l': b[1], 'W': '#eeeae2', 'w': '#c8c0b4', 'P': e[0], 'G': '#ffffff',
             'f1': e[1], 'f2': e[3], 'f3': e[4], 'm1': e[1], 'm2': e[3], 'm3': e[4], 'r': sk[1], 'R': sk[2]})

# ---------------------------------------------------------------- body geometry (shared with player2x's sample)
HEAD = {'f': [(32.6, 0), (33, 3.3), (34, 5.8), (35, 7.5), (36, 8.7), (38, 10.2), (40, 11.2), (42, 11.8), (44, 12.2), (46, 12.4), (48, 12.4),
              (50, 12.2), (52, 11.8), (54, 11.1), (56, 10.1), (58, 8.7), (60, 6.9), (61.5, 5.2), (62.6, 3.6), (63.3, 1.8)],
        'm': [(32.6, 0), (33, 3.4), (34, 5.9), (35, 7.6), (36, 8.8), (38, 10.4), (40, 11.3), (42, 11.8), (44, 12.0), (46, 12.1), (48, 12.0),
              (50, 11.8), (52, 11.6), (54, 11.3), (56, 11.0), (58, 10.5), (59.5, 9.8), (60.8, 8.7), (62, 7.4), (63, 6.2), (63.8, 5.3),
              (64.4, 4.9), (64.8, 3.0)]}
HEAD_UP = {'f': 0, 'm': -2}
TORSO_F = {'f': [(7.6, 64.6), (12.4, 65.4), (15.0, 67.0), (15.2, 69.4), (14.0, 72), (12.8, 75), (11.0, 78.4), (10.0, 80.6), (10.6, 83), (12.4, 86),
                 (13.6, 89), (13.8, 92.4)],
           'm': [(9.0, 64.6), (14.6, 65.2), (17.2, 67.0), (17.4, 69.6), (16.4, 73), (15.0, 77), (13.4, 81), (13.0, 85), (13.0, 92.4)]}
TORSO_S = {'f': [(43, 65), (51.5, 64.6), (54.6, 66.6), (55.6, 71), (54.8, 77), (54, 82), (55.8, 86.5), (56, 92.4), (41.6, 92.4), (41.8, 87),
                 (42.6, 83), (42.4, 80.6), (40.6, 79.6), (38.8, 78.2), (37.8, 75.8), (38.1, 73.2), (39.4, 70.4), (41.4, 67.4)],
           'm': [(42.4, 65), (52, 64.6), (55.6, 66.6), (56.4, 72), (55.2, 79), (54.6, 85), (55.2, 92.4), (41.6, 92.4), (41.8, 86), (41.2, 79),
                 (40.6, 72), (41.2, 67.4)]}
HEAD_S = {   # profiles facing left: a brow, a nose 3 px out, lips, a chin forward of the lips, the jaw's corner under the ear
    'f': [(48, 32.6), (54.6, 33.4), (59.2, 36), (61.8, 40), (62.8, 45), (62.4, 50), (61.4, 54.4), (59.8, 57.8), (57.6, 60.4), (55.6, 61.2),
          (51.4, 62.4), (47.0, 63.6), (43.2, 64.4), (41.0, 64.0), (39.6, 62.8), (38.8, 61.0), (38.6, 59.8), (37.8, 58.6), (38.4, 57.6),
          (37.4, 56.8), (37.6, 55.8), (35.4, 55.4), (34.4, 54.2), (35.4, 52.4), (36.6, 50.6), (37.6, 49.2), (37.2, 47.0), (37.6, 43.0),
          (39.8, 38.2), (43.4, 34.6)],
    'm': [(48, 32.6), (54.2, 33.4), (58.8, 36), (61.4, 40), (62.4, 45), (62.0, 50), (61.2, 54.6), (60.0, 58.4), (58.6, 61.6), (56.8, 62.6),
          (51.6, 63.6), (46.6, 64.6), (42.6, 65.2), (40.4, 64.8), (39.0, 63.4), (38.6, 61.6), (38.4, 60.2), (37.6, 59.0), (38.2, 58.0),
          (37.2, 57.2), (37.4, 56.0), (34.8, 55.6), (33.8, 54.2), (35.0, 52.4), (36.4, 50.6), (37.0, 49.0), (36.4, 46.6), (37.0, 43.0),
          (39.6, 38.2), (43.4, 34.6)]}
ARM = {'f': dict(sh_x=14.6, r=(3.0, 2.6), L1=14.8, L2=12.8, hand=(3.0, 3.5)), 'm': dict(sh_x=16.2, r=(3.5, 3.1), L1=15.2, L2=13.2, hand=(3.4, 3.8))}
LEG = {'f': dict(x=6.4, thigh=5.8, shin=4.6, L1=14.2, L2=13.9), 'm': dict(x=6.8, thigh=6.0, shin=4.9, L1=14.2, L2=13.9)}
HIP_Y = 87.5
REF = {}   # 1x idle reference per facing (frame 0 of the idle rows)

def two_bone(a, t, L1, L2, bend):
    """joint between a and t; bend +1/-1 picks the side (screen: +1 = the joint goes clockwise of a->t)"""
    dx, dy = t[0] - a[0], t[1] - a[1]; D = max(1e-3, np.hypot(dx, dy))
    if D >= L1 + L2 - 0.05:   # out of reach: straight, scaled to reach
        k = L1 / (L1 + L2); return (a[0] + dx * k, a[1] + dy * k)
    D2 = max(D, abs(L1 - L2) + 0.05)
    p = (L1 * L1 - L2 * L2 + D2 * D2) / (2 * D2); h = np.sqrt(max(0, L1 * L1 - p * p))
    mx, my = a[0] + p * dx / D, a[1] + p * dy / D
    return (mx - bend * h * dy / D, my + bend * h * dx / D)

def map_target(pt, P, ref, fac, body, hy, dxh, dyh):
    """a 1x hand/wrist point -> 2x: exact 2x at body level, head-relative near the head, blended across the neck"""
    x1, y1 = pt
    ex = (2 * x1, 2 * y1)
    # 1x head: top..torso_top, half width ~9.5 around head_cx
    ht, tt = P['top'], P.get('torso_top', P['top'] + 20)
    u = (x1 - P['head_cx']) / 9.5; v = min(1.05, (y1 - ht) / max(1, (tt - ht)))
    cx2 = 48 + dxh
    hd = (cx2 + u * 13.0, 33 + hy + dyh + v * 31.0)
    if y1 >= tt + 5: return ex
    if y1 <= tt + 1: return hd   # at or above the 1x chin: the hand is at the face (a chibi chin sits at chest height)
    k = (y1 - (tt + 1)) / 4.0
    return (hd[0] * (1 - k) + ex[0] * k, hd[1] * (1 - k) + ex[1] * k)

class Fig2(X2.Fig):
    pass

def leg_mats(F, h0, k0, a0, fall):
    """materials along a leg: grey shorts to above the knee, then the knee, shin and ankle slots (as today's base)"""
    skin = F.skin
    def f(m):
        t1, _, _ = seg_param(h0, k0); t2, _, _ = seg_param(k0, a0)
        L1 = np.hypot(k0[0] - h0[0], k0[1] - h0[1]); L2 = np.hypot(a0[0] - k0[0], a0[1] - k0[1])
        d1 = np.hypot(PX - (h0[0] + t1 * (k0[0] - h0[0])), PY - (h0[1] + t1 * (k0[1] - h0[1])))
        d2 = np.hypot(PX - (k0[0] + t2 * (a0[0] - k0[0])), PY - (k0[1] + t2 * (a0[1] - k0[1])))
        s = np.where(d1 <= d2, t1 * L1, L1 + t2 * L2)
        out = np.where(m, MAT_ID['undl2'], -1)
        out = np.where(m & (s > L1 - 2.6), MAT_ID['skin_knee'], out)
        out = np.where(m & (s > L1 + 2.4), MAT_ID['skin_shin'], out)
        out = np.where(m & (s > L1 + L2 - 3.8), MAT_ID['skin_ankle'], out)
        return out
    return f

def arm_mats(S0, E0, W0):
    def f(m):
        t2, _, _ = seg_param(E0, W0); t1, _, _ = seg_param(S0, E0)
        d1 = np.hypot(PX - (S0[0] + t1 * (E0[0] - S0[0])), PY - (S0[1] + t1 * (E0[1] - S0[1])))
        d2 = np.hypot(PX - (E0[0] + t2 * (W0[0] - E0[0])), PY - (E0[1] + t2 * (W0[1] - E0[1])))
        on_fore = d2 < d1
        out = np.where(m, MAT_ID['skin_s'], -1)
        out = np.where(m & ~on_fore & (t1 < 0.36), MAT_ID['undl'], out)          # the tee's short sleeve
        out = np.where(m & on_fore & (t2 > 0.74), MAT_ID['skin_wrist'], out)
        return out
    return f

def build(body, fac, P, ref, tool_row=False, hands_only=False):
    global TOOLROW
    TOOLROW = tool_row
    """one posed 2x frame"""
    F = X2.Fig(body, fac, ('idle', 0), X2.OUTFITS['base_' + body], None)
    F.skin = 'skin_s'; F.hy = HEAD_UP[body]
    mir = fac == 'E'; F.mir = mir
    side = fac in ('W', 'E')
    Xf = (lambda x: W - x) if mir else (lambda x: x)
    dyh = 2 * (P['top'] - ref['top']); dyt = 2 * (P.get('torso_top', ref['torso_top']) - ref['torso_top'])
    dxh = 2 * (P['head_cx'] - ref['head_cx']); dxt = 2 * (P.get('torso_cx', ref['torso_cx']) - ref['torso_cx'])
    hy = F.hy
    if P.get('clip') == 'sit':   # adult legs are longer than today's: the seat stays, so the hips drop to it
        drop = max(0.0, 2 * P.get('torso_bot', ref['torso_bot']) + 1 - 5 - (HIP_Y + dyt)); dyt += drop; dyh += drop
    lean = dxh / max(20.0, HIP_Y + dyt - 45) if side and (P.get('clip') == 'slash' or abs(dxh) >= 6) else 0.0   # only a real crouch leans (a walk's sway sheared the shirt's light)
    hip_dy = 0.0 if P.get('clip') == 'idle' else dyt   # a breath moves the chest, the legs stay locked
    # the head is one rigid block, placed on whole pixels (STANDARD 6.1): a fractional offset re-rasterised its outline frame to
    # frame; the face stamps were already on round(offset)
    hdx, hdy = int(round(dxh)), int(round(dyh))
    # ---- head
    if not side:
        prof = HEAD[body]
        pts = [(48 - hw + hdx, y + hy + hdy) for y, hw in prof] + [(48 + hw + hdx, y + hy + hdy) for y, hw in prof[::-1]]
        hm = poly_mask(pts)
        nrm = n_ell(48 + 2 + hdx, 47 + hy + hdy, 17, 21, 0.55) if fac == 'S' else n_ell(45 + hdx, 40 + hy + hdy, 15, 18, 0.55)
        F.add('head', hm, 'skin_s', nrm if fac == 'S' else n_ell(48 + 1 + hdx, 44 + hy + hdy, 16, 20, 0.35), 50, contour=2, bias=-0.04 if fac == 'S' else 0.04, cap=3)
        F.stamps.append(('tok', 40 + int(round(hdx)), 36 + int(round(hy + hdy)), [list('.44.'), list('4444'), list('.44.')], False, 'head'))
        ex = max(hw for _, hw in prof)
        for sgn in (-1, 1):
            em = ell_mask(48 + hdx + sgn * ex, 49.6 + hy + hdy, 1.9, 3.3) & ~hm
            F.add('ear', em, 'skin_s', n_ell(48 + hdx + sgn * (ex - 0.6), 49.4 + hy + hdy, 2.4, 3.4, 0.6), 49, contour=0)
    else:
        pts = [(Xf(x + (hdx if not mir else -hdx)), y + hy + hdy) for x, y in HEAD_S[body]]
        hm = poly_mask(pts)
        F.add('head', hm, 'skin_s', n_ell(Xf(45) + (hdx), 47 + hy + hdy, 17, 21, 0.5), 50, contour=2, bias=0.0, cap=3)
        hx0 = int(round(Xf(44) + hdx)) - (4 if mir else 0); F.stamps.append(('tok', hx0, 36 + int(round(hy + hdy)), [list('.44.'), list('4444')], mir, 'head'))
        # the ear: a solid shape, its rim lit, its bowl a step down (a ring or a tick reads as a mark)
        ex0 = int(round(Xf(51.4) + hdx)) - 2; ey0 = int(round(46.6 + hy + hdy))
        F.stamps.append(('tok', ex0, ey0, [list('.33.'), list('3333'), list('3223'), list('3223'), list('3323'), list('.33.')] if not mir else [list('.33.'), list('3333'), list('3223'), list('3223'), list('3233'), list('.33.')], False, 'head'))
    F.headmask = hm
    # ---- neck (between the head and the torso, whatever the bob)
    ncx = 48 + (dxh + dxt) / 2 if not side else Xf(48.5) + (dxh + lean * (HIP_Y - 64)) / 2
    nw = (3.9 if body == 'f' else 5.0) + (0.6 if side else 0)
    nm = poly_mask([(ncx - nw, 57 + dyh + hy), (ncx + nw, 57 + dyh + hy), (ncx + nw + 0.4, 67 + dyt), (ncx - nw - 0.4, 67 + dyt)])
    F.add('neck', nm, 'skin_s', n_cap((ncx, 57 + dyh), (ncx, 67 + dyt), nw + 0.4, nw + 0.4, 0.6), 30, contour=0, bias=-0.3)
    # ---- torso (plain grey tee and shorts)
    if not side:
        tp = TORSO_F[body]
        tm = poly_mask([(48 - a + dxt, y + dyt) for a, y in tp] + [(48 + a + dxt, y + dyt) for a, y in tp[::-1]])
    else:
        tm = poly_mask([(Xf(x) + dxt * 0 + lean * (HIP_Y - y), y + dyt) for x, y in TORSO_S[body]])
    neckline = None
    if fac == 'S': neckline = poly_mask([(48 + dxt - 5, 64.2 + dyt), (48 + dxt + 5, 64.2 + dyt), (48 + dxt + 2.8, 67.4 + dyt), (48 + dxt - 2.8, 67.4 + dyt)])
    def tmat(m, nl=neckline, sh_y=84 + dyt):
        out = np.where(m, MAT_ID['undl'], -1)
        out = np.where(m & (PY >= sh_y + 1.2), MAT_ID['undl2'], out)   # the shorts below the waistband
        if nl is not None: out = np.where(m & nl, MAT_ID['skin_s'], out)
        return out
    # cloth folds: a soft pull from the shoulders and a crease at the waistband, locked to the torso
    fold = np.zeros((H, W), int)
    wb = tm & (PY >= 84 + dyt) & (PY < 85.2 + dyt); fold[wb] = -1
    if not side:
        for sgn in (-1, 1):
            fl = cap_mask((48 + dxt + sgn * 11.0, 69.5 + dyt), (48 + dxt + sgn * 6.5, 75.5 + dyt), 0.55) & tm
            fl |= cap_mask((48 + dxt + sgn * 9.8, 79.0 + dyt), (48 + dxt + sgn * 8.2, 82.5 + dyt), 0.55) & tm
            fold[fl & (PY < 84 + dyt)] = -1
    F.add('torso', tm, tmat, n_dome(tm, R=7, f=0.55), 40, contour=1, pattern=fold)
    if body == 'f' and fac == 'S':
        tn = n_dome(tm, R=7, f=0.55); tn = tn / np.maximum(1e-6, np.linalg.norm(tn, axis=0))
        for sgn in (-1, 1):
            bx, by = 48 + dxt + sgn * 5.2, 74.4 + dyt
            bm = (ell_mask(bx, by, 5.8, 4.3) | ell_mask(bx - sgn * 0.5, by - 2.2, 5.0, 3.2)) & tm
            nb = n_ell(bx, by - 1.0, 6.0, 5.4, 0.55); nb = nb / np.maximum(1e-6, np.linalg.norm(nb, axis=0))
            F.add('bust', bm, 'undl', 0.6 * nb + 0.4 * tn, 41, contour=0)
        F.casts.append((('bust',), 0, 1, ('torso',), 1))
    # ---- legs
    lg = LEG[body]
    ank = sorted(P['ankle'], key=lambda d: d['x'])
    if len(ank) > 2:   # a leg crossing in front can cut the other ankle in two: keep the grounded one and the farthest other
        lo = max(ank, key=lambda d: (d['y'], d['n'])); rest = [d for d in ank if d is not lo]
        ank = sorted([lo, max(rest, key=lambda d: abs(d['x'] - lo['x']) + 0.1 * d['n'])], key=lambda d: d['x'])
    # split a joined front pair at the axis
    if not side and len(ank) == 1 and ank[0]['x1'] - ank[0]['x0'] > 6:
        a0 = ank[0]; ank = [dict(a0, x=(a0['x0'] + a0['x'] - 0.5) / 2 + 0.25), dict(a0, x=(a0['x1'] + a0['x'] + 0.5) / 2 + 0.25)]
    if side:
        hips = {'far': (Xf(50.2), HIP_Y + hip_dy), 'near': (Xf(48.6), HIP_Y + hip_dy)}
        # near leg = the brighter ankle (today's far leg is a step darker)
        if len(ank) >= 2:
            near = max(ank, key=lambda d: d['lum']); far = min(ank, key=lambda d: d['lum'])
            tgt = {'near': (2 * near['x'], 2 * near['y'] + 0.5), 'far': (2 * far['x'], 2 * far['y'] + 0.5)}
        elif len(ank) == 1:
            t = (2 * ank[0]['x'], 2 * ank[0]['y'] + 0.5); tgt = {'near': t, 'far': (t[0] + (1.6 if not mir else -1.6), t[1])}
        else:
            tgt = {'near': (hips['near'][0], 114.5), 'far': (hips['far'][0], 114.5)}
        fwd = -1 if not mir else 1
        for which, z, sh in (('far', 18, -1), ('near', 22, 0)):
            h0 = hips[which]; a0 = tgt[which]
            k0 = two_bone(h0, a0, lg['L1'], lg['L2'], bend=-fwd)
            th, sn = lg['thigh'] - 0.4, lg['shin']
            lm = cap_mask(h0, k0, th, th - 1.2) | cap_mask(k0, a0, sn - 0.2, sn - 1.6)
            F.add('leg_' + which, lm, leg_mats(F, h0, k0, a0, fwd), n_limb([h0, k0, a0], [th, th - 1.2, sn - 1.6], 0.8), z, contour=1, shift=sh)
            foot(F, a0, h0, fwd, z + 1, sh, side=True)
    else:
        sgns = (-1, 1)
        for i, sgn in enumerate(sgns):
            h0 = (48 + dxt + sgn * lg['x'], HIP_Y + hip_dy)
            a0 = (2 * ank[i]['x'], 2 * ank[i]['y'] + 0.5) if i < len(ank) else (48 + sgn * (lg['x'] + 0.5), 114.5)
            a0 = (min(a0[0], 48 + dxt - 2.6) if sgn < 0 else max(a0[0], 48 + dxt + 2.6), a0[1])
            squat = P.get('clip') == 'slash' and dyt >= 8 and np.hypot(a0[0] - h0[0], a0[1] - h0[1]) < lg['L1'] + lg['L2'] - 6   # only when the hips drop
            k0 = two_bone(h0, a0, lg['L1'], lg['L2'], bend=-sgn) if squat else ((h0[0] + a0[0]) / 2 + sgn * 0.6, (h0[1] + a0[1]) / 2)
            lm = cap_mask(h0, k0, lg['thigh'], lg['thigh'] - 1.2) | cap_mask(k0, a0, lg['shin'], lg['shin'] - 1.6)
            F.add('leg', lm, leg_mats(F, h0, k0, a0, 0), n_limb([h0, k0, a0], [lg['thigh'], lg['thigh'] - 1.2, lg['shin'] - 1.6], 0.8), 20 + i, contour=1)
            foot(F, a0, h0, sgn, 25, 0, side=False, back=(fac == 'N'))
    # ---- arms
    ar = ARM[body]
    hands = sorted(P['hand'], key=lambda d: d['x']); wrs = sorted(P['wrist'], key=lambda d: d['x'])
    pts1 = [((d['x'], d['y']), d['lum'], 'hand') for d in hands]
    if len(pts1) < 2:   # a hand behind the head or body: use its wrist
        for d in wrs:
            if all(abs(d['x'] - q[0][0]) > 3 for q in pts1): pts1.append(((d['x'], d['y']), d['lum'], 'wrist'))
    pts1 = sorted(pts1, key=lambda q: q[0][0])
    if side:
        sh = {'far': (Xf(50.4) + lean * (HIP_Y - 67.8), 67.8 + dyt), 'near': (Xf(48.8) + lean * (HIP_Y - 67.8), 67.8 + dyt)}
        if len(pts1) >= 2:
            nr = max(pts1, key=lambda q: q[1]); fr = min(pts1, key=lambda q: q[1])
            if nr is fr: fr = pts1[0] if pts1[1] is nr else pts1[1]
            tg = {'near': nr, 'far': fr}
        elif len(pts1) == 1: tg = {'near': pts1[0], 'far': None}
        else: tg = {'near': None, 'far': None}
        fwd = -1 if not mir else 1
        G = P.get('grip')
        for which, z, shf in (('far', 15, -1), ('near', 46, 0)):
            S0 = sh[which]
            if G is not None:   # the tool's grip for this frame: the near hand on it, the far hand a little up the haft
                gx, gy, ang = 2 * G[0] + 1, 2 * G[1] + 1, np.radians(G[2])
                T = (gx, gy) if which == 'near' else (gx + 3.6 * np.cos(ang), gy + 3.6 * np.sin(ang))
                arm(F, S0, T, ar, z if not G[4] or which == 'near' else 15, shf, elbow=fwd, side=True, name=which, tool=True, sgn=0)
                continue
            if tg[which] is None:
                T = (S0[0] + (0.6 if not mir else -0.6), S0[1] + ar['L1'] + ar['L2'] + 2.6)
            else:
                T = map_target(tg[which][0], P, ref, fac, body, hy, dxh, dyh)
                if tg[which][2] == 'wrist': T = (T[0], T[1] + 2.6)
            arm(F, S0, T, ar, z, shf, elbow=fwd, side=True, name=which, tool=TOOLROW)
    else:
        G = P.get('grip')
        for i, sgn in enumerate((-1, 1)):
            S0 = (48 + dxt + sgn * ar['sh_x'], 67.8 + dyt)
            if G is not None:   # the hand on the grip's side holds the handle's end; the other a little up the handle, never across the body
                gx, gy, ang = 2 * G[0] + 1, 2 * G[1] + 1, np.radians(G[2])
                cx0 = 48 + dxt; main = 1 if gx >= cx0 else -1
                if sgn == main: T = (gx, gy)
                else:
                    T = (gx + 3.4 * np.cos(ang), gy + 3.4 * np.sin(ang))
                    if (T[0] - cx0) * sgn < 1.0 and gy > 66 + dyt:   # it would cross: it rests, bent, at its own hip
                        T = (cx0 + sgn * 9.5, 90.0 + dyt)
                    elif (T[0] - cx0) * sgn < 1.0:                     # raised: it rises on its own side, tucked behind the head
                        T = (cx0 + sgn * 6.5, max(T[1], 50.0 + hy + dyh))
                inside_head = abs(T[0] - (48 + dxh)) < 12.5 and T[1] < 67 + hy + dyh
                raised = gy < 72 + dyt
                if fac == 'N' and (G[4] or gy < 66 + dyt): zf = 15   # from behind, a raised tool and its hands are past the head
                elif fac == 'S' and raised and (sgn != main or inside_head): zf = 12  # raised behind the head: both arms go up behind the body and head
                elif (G[4] or raised) and inside_head: zf = 49      # raised behind the head
                else: zf = 45
                arm(F, S0, T, ar, zf, 0, elbow=-sgn, side=False, name='a%d' % i, behind_head=False, tool=True, front=(zf == 45), sgn=sgn)
                continue
            if P.get('clip') == 'spellcast' and len([q for q in pts1 if q[2] == 'hand']) == 0 and len(pts1) == 2:
                T = (48 + dxh + sgn * 7.0, 37 + hy + dyh)   # arms raised beside the head (not hands over the ears)
                arm(F, S0, T, ar, 45, 0, elbow=-sgn, side=False, name='a%d' % i, behind_head=False, tool=True)
                continue
            q = None
            if len(pts1) == 2: q = pts1[i]
            elif len(pts1) == 1:
                if (pts1[0][0][0] < 24) == (sgn < 0): q = pts1[0]
            if q is None: T = (S0[0] + sgn * 1.4, S0[1] + ar['L1'] + ar['L2'] + 2.6); hidden = True
            else:
                T = map_target(q[0], P, ref, fac, body, hy, dxh, dyh); hidden = False
                cx0 = 48 + dxt
                T = (min(T[0], cx0 - 3.5) if sgn < 0 else max(T[0], cx0 + 3.5), T[1])
                if q[2] == 'wrist': T = (T[0] + sgn * 0.5, T[1] - 6.0)
            at_head = q is not None and q[0][1] <= P.get('torso_top', 39) + 1
            arm(F, S0, T, ar, 52 if (at_head and q[2] == 'hand' and fac == 'S') else 45, 0, elbow=-sgn, side=False, name='a%d' % i, front=True, sgn=sgn,
                behind_head=(at_head and (q[2] == 'wrist' or fac == 'N')), tool=TOOLROW)
    F.casts.append((('head', 'ear'), 1 if not mir else -1, 2, ('neck', 'torso', 'bust'), 1))
    # ---- face
    if fac != 'N': face(F, body, fac, P, dxh, dyh)
    if hands_only:   # the fists over a tool's handle: the hands alone, drawn by the game after the tool
        keep = [p for p in F.parts if p.name.startswith('hand_')]
        return render(keep, [], [])
    return render(F.parts, [(st[1], st[2], st[3], st[4]) + tuple(st[5:]) for st in F.stamps], F.casts)

def arm(F, S0, T, ar, z, sh, elbow, side, name, behind_head=False, tool=False, front=False, sgn=0):
    L1, L2 = ar['L1'], ar['L2']; r0, r1 = ar['r']
    dx, dy = T[0] - S0[0], T[1] - S0[1]; D = max(1e-3, np.hypot(dx, dy))
    reach = (L1 + L2 + 2.6) * (1.45 if tool else 1.0)   # a swing never stretches the arm; a tool grip is always met
    if D > reach: T = (S0[0] + dx / D * reach, S0[1] + dy / D * reach); dx, dy = T[0] - S0[0], T[1] - S0[1]; D = reach
    # the wrist sits 2.6 px back from the hand's centre, along the forearm
    W0 = (T[0] - dx / D * 3.2, T[1] - dy / D * 3.2)
    E0 = two_bone(S0, W0, L1, L2, bend=elbow)
    if front and W0[1] > S0[1] + 4 and np.hypot(W0[0] - S0[0], W0[1] - S0[1]) < (L1 + L2) * 0.86:
        # a bent arm seen from the front: the upper arm hangs by the body, the forearm comes forward (foreshortened)
        E0 = (S0[0] + sgn * 0.4, S0[1] + min(L1 * 0.88, max(4.0, W0[1] - S0[1] + 3.0)))
    # the shoulder flows into the arm: the tube starts inside the torso, a little higher
    S1 = (S0[0], S0[1] - 1.2)
    am = cap_mask(S1, E0, r0 + 0.4, r0) | cap_mask(E0, W0, r0 - 0.1, r1) | ell_mask(E0[0], E0[1], r0 + 0.25, r0 + 0.25)   # an elbow you can see
    zz = 49 if behind_head else z
    F.add('arm_' + name, am, arm_mats(S1, E0, W0), n_limb([S1, E0, W0], [r0 + 0.4, r0, r1], 0.9), zz, contour=1, shift=sh)
    # the hand: a palm wider than the wrist along the forearm, a thumb on its inner/front side, a knuckle line side on
    hw, hl = ar['hand']
    d = np.array([T[0] - W0[0], T[1] - W0[1]]); d = d / max(1e-6, np.linalg.norm(d)); n = np.array([-d[1], d[0]])
    c = np.array(W0) + d * (hl - 0.4)
    u = (PX - c[0]) * d[0] + (PY - c[1]) * d[1]; v = (PX - c[0]) * n[0] + (PY - c[1]) * n[1]
    palm = (u / hl) ** 2 + (v / hw) ** 2 <= 1.0
    tside = 0.0
    if front and not side: tside = -sgn if F.facing == 'S' else 0.0          # facing you: thumbs point in toward the body
    elif side: tside = (-1 if not F.mir else 1)                                   # side on: the thumb leads, toward the facing
    hm = palm.copy()
    if tside:
        tv = np.array([tside, 0.0]); tn = tv - d * (tv @ d); tn = tn / max(1e-6, np.linalg.norm(tn))
        tc = c - d * 0.9 + tn * (hw + 0.5)
        thumb = ell_mask(tc[0], tc[1], 1.9, 2.1) & ~palm
        hm |= thumb
    pat = np.zeros((H, W), int)
    if tside:   # the crease between the thumb and the palm
        tv2 = np.array([tside, 0.0]); tn2 = tv2 - d * (tv2 @ d); tn2 = tn2 / max(1e-6, np.linalg.norm(tn2))
        crease = palm & ((v * np.sign(tn2 @ n if abs(tn2 @ n) > 1e-6 else 1)) > hw - 1.3) & (u < 0.6)
        pat[crease] = -1
    if side:   # the knuckle band across the back of the hand, and the fingers' tips a step lighter
        pat[palm & (np.abs(u - 0.8) < 0.9)] = -1
        pat[palm & (u > hl - 1.4)] = 1
    hp = F.add('hand_' + name, hm, 'skin_hand', n_ell(c[0], c[1] - 0.4, hw + 0.4, hl + 0.4, 0.9), zz + (0.5 if zz >= 49 else 1), contour=1, shift=sh, pattern=pat)   # behind the head stays behind it
    hp.nocontour = ('arm_' + name,)
    F.casts.append((('arm_' + name, 'hand_' + name), 1, 1, ('torso', 'bust'), 1))

def foot(F, a0, h0, sgn, z, sh, side, back=False):
    """bare feet (shoes are their own layer): side = heel at the ankle, toes forward; front = a short rounded foot"""
    ax, ay = a0
    if side:
        fwd = sgn
        lift = 115.0 - ay
        # the sole lands 9.5 px under the ankle, where today's sole is (1x row 61 = 2x rows 122-123)
        heel = (ax - fwd * 2.2, ay + 6.6); toe = (ax + fwd * 6.4, ay + 7.4)
        if lift > 2.5 and (ax - h0[0]) * fwd < 0: heel = (ax - fwd * 2.2, ay + 5.0); toe = (ax + fwd * 4.8, ay + 8.2)
        elif (ax - h0[0]) * fwd > 6: heel = (ax - fwd * 1.8, ay + 7.0); toe = (ax + fwd * 6.4, ay + 6.0)
        fm = cap_mask(heel, toe, 2.4, 2.0) | cap_mask((ax, ay + 1.0), (ax - fwd * 0.6, ay + 5.6), 2.6, 2.6)
        F.add('foot', fm, 'skin_s', n_cap((heel[0], heel[1] - 1.2), (toe[0], toe[1] - 1.2), 3.4, 3.0, 0.9), z, contour=2, shift=sh)
    else:
        fm = ell_mask(ax, ay + 6.9, 3.8, 2.6) | cap_mask((ax, ay + 1.0), (ax, ay + 5.6), 2.7, 2.9)
        F.add('foot', fm, 'skin_s', n_ell(ax, ay + 4.5, 4.4, 5.5, 0.9), z, contour=2)

def face(F, body, fac, P, dxh, dyh):
    f = body == 'f'; ir = 'f' if f else 'm'; closed = P['eye_px'] == 0 and P.get('clip') in ('idle', 'hurt', 'spellcast', 'sit')
    m = {'a': ir + '1', 'b': ir + '2', 'c': ir + '3'}
    tok = lambda rows: [[(m[ch] if ch in m else ch) for ch in r] for r in rows]
    y0 = int(round(F.hy + dyh)); x0 = int(round(dxh))
    if fac == 'S':
        if closed: g = [".....", "LLLL.", ".LLL."] if f else [".....", ".LLL.", "....."]
        else: g = ["LLLL.", "WaPGL", ".bcb."] if f else [".LLL.", "WaPGL", ".bcb."]   # adult eyes: 5x3, not a child's
        F.stamps.append(('tok', 40 + x0, 48 + y0, tok(g), False, 'head')); F.stamps.append(('tok', 96 - 40 - 5 + x0, 48 + y0, tok(g), True, 'head'))
        if f:   # her lashes flick out at each eye's outer corner: a 2 px cue that survives at 1x
            F.stamps.append(('tok', 38 + x0, 47 + y0, [list("L."), list(".L")], False, 'head')); F.stamps.append(('tok', 96 - 38 - 2 + x0, 47 + y0, [list("L."), list(".L")], True, 'head'))
        bL = [".lll.", "l...."] if f else ["lllll", "lllll"]
        by = 45 if f else 44
        F.stamps.append(('tok', 40 + x0, by + y0, tok(bL), False, 'head')); F.stamps.append(('tok', 96 - 40 - 5 + x0, by + y0, tok(bL), True, 'head'))
        F.stamps.append(('tok', 48 + x0, 51 + y0, [list(".2"), list(".2"), list("22")], False, 'head'))
        F.stamps.append(('tok', 46 + x0, 57 + y0, [list("rrrr")] + ([list("RRRR")] if f else []), False, 'head'))   # her lower lip fuller
        if not f: F.stamps.append(('tok', 57 + x0, 55 + y0, [list("2."), list("22"), list(".2")], False, 'head'))
    else:
        mir = F.mir
        def sx(x, w): return (W - x - w) if mir else x
        g = (["....", "LLL.", "...."] if closed else (["LLLL", "PaW.", "bc.."] if f else [".LLL", "PaW.", "bc.."]))
        F.stamps.append(('tok', sx(39, 4) + x0, 47 + y0, tok(g), mir, 'head'))
        if f: F.stamps.append(('tok', sx(43, 2) + x0, 46 + y0, [list(".L"), list("L.")], mir, 'head'))   # the lash flick behind the eye
        br = [".lll"] if f else ["llll", "llll"]
        F.stamps.append(('tok', sx(38, 4) + x0, 45 + y0 - (1 if not f else 0), [list(r) for r in br], mir, 'head'))
        F.stamps.append(('tok', sx(39, 2) + x0, 58 + y0, [list("rr")] + ([list("R.")] if f else []), mir, 'head'))

# ---------------------------------------------------------------- sheets
def fists(body, tool):
    """pl_toolf_<tool> at 2x: the hands on the grip in the frames where the tool is in front (rows 12-15)"""
    P = pose1x.poses('pl_base_' + tool, row0=12)
    base = pose1x.poses('pl_base', rows={8, 9, 10, 11}); ref = {'NWSE'[i]: base[8 + i][0] for i in range(4)}
    grips = json.load(open(os.path.join(pose1x.TWO_D, 'spr', 'lpc', 'farmer_' + tool + '.json'))).get('tool') or {}
    out = Image.new('RGBA', (9 * 96, 4 * 128), (0, 0, 0, 0))
    for R in sorted(P):
        clip, fac = pose1x.ROWS[R]
        for c, p in enumerate(P[R]):
            if p is None or fac not in grips or c >= len(grips[fac]) or grips[fac][c][4]: continue
            if fac == 'N' and 2 * grips[fac][c][1] + 1 < 66: continue
            g0 = list(grips[fac][c]); a = TOOL2_ADJ.get(tool, {}).get(fac, {}).get(c)
            if a: g0[0] += a[0]; g0[1] += a[1]; g0[2] += a[2]
            p['clip'] = clip; p['grip'] = g0
            out.alpha_composite(build(body, fac, p, ref[fac], tool_row=True, hands_only=True), (c * 96, (R - 12) * 128))
    return out

def sheet(body, src='pl_base', row0=0, rows=None):
    P = pose1x.poses(src, rows=rows, row0=row0)
    grips = None
    if src != 'pl_base':
        meta = json.load(open(os.path.join(pose1x.TWO_D, 'spr', 'lpc', 'farmer_' + src.split('_')[-1] + '.json')))
        grips = meta.get('tool')
    base = pose1x.poses('pl_base', rows={8, 9, 10, 11})
    ref = {'NWSE'[i]: base[8 + i][0] for i in range(4)}
    nrows = 29 if row0 == 0 else 4
    out = Image.new('RGBA', (9 * 96, nrows * 128), (0, 0, 0, 0))
    for R in sorted(P):
        clip, fac = pose1x.ROWS[R]
        for c, p in enumerate(P[R]):
            if p is None: continue
            p['clip'] = clip
            if grips and fac in grips and c < len(grips[fac]):
                g0 = list(grips[fac][c]); a = TOOL2_ADJ.get(src.split('_')[-1], {}).get(fac, {}).get(c)
                if a: g0[0] += a[0]; g0[1] += a[1]; g0[2] += a[2]
                p['grip'] = g0
            im = build(body, fac, p, ref[fac], tool_row=(row0 == 12 or clip == 'thrust'))
            out.alpha_composite(im, (c * 96, (R - row0) * 128))
    return out

def main(args):
    os.makedirs(GAME, exist_ok=True)
    bodies = [a for a in args if a in ('f', 'm')] or ['f', 'm']
    rows = None
    if '--rows' in args: rows = set(int(v) for v in args[args.index('--rows') + 1].split(','))
    only_tools = '--tools' in args
    for b in bodies:
        if not only_tools:
            sh = sheet(b, rows=rows); sh.save(os.path.join(GAME, f'pl_base_{b}.png')); print('wrote', b)
        if rows is None or only_tools:
            for t in TOOLS:
                sh = sheet(b, 'pl_base_' + t, row0=12); sh.save(os.path.join(GAME, f'pl_base_{b}_{t}.png'))
                fists(b, t).save(os.path.join(GAME, f'pl_toolf_{b}_{t}.png')); print('wrote', b, t)

if __name__ == '__main__':
    main(sys.argv[1:])
