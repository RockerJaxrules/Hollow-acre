"""Style 2 (owner, Dec 5): the player in a chibi-leaning style, toward Sun Haven's feel in our own designs: a bigger head, big
expressive eyes, a bold dark outline all round, saturated hue-shifted colour and crisp shine. The owner's ruling: round 1's
shapes are the design (young adults drawn cute, as a pixel game is meant to look; STANDARD 2b). Round 3 keeps round 1's head,
face, hair and body exactly and polishes inside those shapes: 2 px eye glints, her lash flick, a broad hair shine band, cloth
folds and volume lit from the top left (no pillow shading), his tee apart from his hair in value, a slightly bolder outline on
the shadow side; and the redesigned motion (an overhead axe swing, a walk with mirrored contacts and planted feet). Round 4
fixes the arms clipping through the body (owner): every arm one connected limb from the shoulder to the hand, drawn on top
and outlined where it crosses in front, raised up and back beside the head, never through it (the arm check, below).
Round 4b redoes the walk (owner: "the legs weren't actually doing the full movement"): 8 frames in every facing, a full stride
side on, stepping feet, lifting knees and a counter-sway front and back; the axe clears the head and the shoes; a lit edge on
any arm in front of the body; the front glints a 2x2 white and the upper lids 1 px higher.

Same pipeline as the 2x standard: frame 96x128, anchor 48,120 (soles on row 121), one light from the top left, parts lit as
volumes and stepped into 6-step ramps, clusters melted, E drawn as W's geometry mirrored and lit again. The head is drawn at
whole-pixel offsets (no edge flicker); it only changes shape where it pitches on purpose (the axe's fall and impact).

  python3 style2x.py      -> style2/ : frames, sheets (idle S W N E, then the 8-frame walk W, S, N, E) for him (tee, jeans,
                             Swept), her (plaid shirt, jeans, bob) and her (crop top, shorts, bob); walk GIFs (in place, and at
                             the game's speed), axe sheets and GIFs
  python3 style2x.py check [-v]  the arm check and the tool's clearance on every axe frame (W, E) and walk frame (S W N E)
                             and the idles of every look; exit code 1 on a failure (STANDARD.md 8, "no arm clipping")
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
    's2_denim': ['#0c0e1e', '#1a2138', '#283454', '#384872', '#50628e', '#7484ac'],   # dusk blue (was a sunny royal blue)
    's2_moss':  ['#0c1808', '#1a3012', '#28481a', '#3a6424', '#568434', '#78a248'],
    's2_wash':  ['#10142a', '#222c4e', '#323f6e', '#45588e', '#6076aa', '#8296c4'],
    # his tee: a deep pine green, well under his orange hair in value (round 1's mustard merged with it in greyscale)
    's2_tee':   ['#040c08', '#0a1e14', '#123424', '#1d4a34', '#2c6a4a', '#468c64'],
    's2_shoe':  ['#120604', '#2a120a', '#442210', '#64341a', '#844e28', '#a06a3a'],
    's2_sole':  ['#0a0404', '#1a0c08', '#2a160e', '#3a2014', '#4a2c1c', '#5a3824'],
    's2_canv':  ['#2a2024', '#6a5c58', '#9a8a80', '#c4b6a4', '#e0d4c0', '#f0e8d8'],
    's2_belt':  ['#100604', '#26120a', '#3e1e10', '#5a2e18', '#764222', '#90582e'],
}
for k, v in S2.items():
    RAMPS[k] = v
    if k not in MAT_ID: MAT_ID[k] = len(MAT_NAME); MAT_NAME.append(k)
    CAP[k] = 5 if k.startswith('s2_hair') or k in ('s2_steel', 's2_tee', 's2_plaid', 's2_denim', 's2_wash') else 4   # cloth may catch a highlight
X2.MINCL.update({'s2_skin': 5, 's2_moss': 9})   # the crop top: big clean shapes, no camouflage blotches
FACE.update({'L': '#1a0a0c', 'l': '#3a1c16', 'W': '#f4eee4', 'w': '#cfc4b8', 'P': '#0e0608', 'G': '#ffffff',
             'f1': '#22401c', 'f2': '#3e7a2c', 'f3': '#7cb04a',      # her eyes: moss green
             'm1': '#1a2c48', 'm2': '#33608e', 'm3': '#6e9ac0',      # his: cold blue
             'r': '#a24440', 'R': '#c8645a', 'kf': '#f08a78', 'n': '#c8705a'})

# ---------------------------------------------------------------- the build: ROUND 1's shapes, unchanged
HEADF = {'f': [(36.0, 0), (36.4, 4.2), (37.4, 7.8), (39, 10.6), (41, 12.8), (44, 14.6), (47, 15.6), (50, 16.0), (53, 16.0), (56, 15.6),
               (59, 14.6), (61.6, 13.2), (64, 11.4), (66.4, 9.2), (68.4, 6.8), (69.8, 4.6), (70.8, 2.6), (71.2, 0.8)],
         'm': [(36.0, 0), (36.4, 4.4), (37.4, 8.0), (39, 11.0), (41, 13.2), (44, 15.0), (47, 16.0), (50, 16.4), (53, 16.4), (56, 16.2),
               (59, 15.6), (61.6, 14.6), (64, 13.2), (66, 11.6), (67.8, 9.8), (69.4, 7.8), (70.6, 5.8), (71.4, 3.4), (71.8, 1.0)]}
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
PIV = (50.0, 66.0)   # the head pitches about the top of the neck

# ---------------------------------------------------------------- motion
# the walk (owner, r4b: "the legs weren't actually doing the full movement"): 8 frames, contact, down, passing, up, then the
# mirror, at WALK_MS. Side on (W, E drawn mirrored and lit again) the stride comes from the angles, not longer legs: at contact
# the front leg swings about 28 degrees forward of the hip, heel down and toe up, and the back leg about 34 degrees behind on
# its toe, the feet about a leg's length apart; down, the front knee bends to take the weight and the body drops; passing, the
# free knee lifts forward and its foot hangs 4-5 px off the ground, toe down, ahead of the planted foot (never stacked on it);
# up, the planted leg pushes off on its toe and the body rises. The planted foot moves back 4.6 px a frame, so it holds the
# ground in the in-place GIF; at the game's speed (192 px/s at 2x) it slides, as in every 2D farm game, because a cadence that
# matched the speed would scurry. The arms swing opposite the legs. Front and back (S, N): the feet alternate stepping (the
# forward foot a little lower on the screen in S, higher in N), the free knee lifts, the hips sway 1 px over the planted leg
# and the shoulders 1 px the other way, with the same bob.
# A half cycle, the leading leg first; each leg (x from the mid-hip, + behind; the foot's pose; lift):
WALK_HALF = [
    dict(dy=1, lead=(-8.6, 'heel', 0), trail=(9.8, 'toe', 0), la=(8.0, 16.0), ta=(-7.0, 15.6), lf=(1.6, 'heel', 0), tf=(-1.6, 'toe', 1.0),
         lfa=-1.5, tfa=1.5, sway=0),                                                                                        # contact
    dict(dy=2, lead=(-4.0, 'flat', 0), trail=(4.0, 'hang', 3.0), la=(6.2, 17.0), ta=(-5.0, 16.8), lf=(0.8, 'flat', 0), tf=(-0.8, 'hang', 2.6),
         lfa=-1.0, tfa=1.0, sway=1),                                                                                        # down
    dict(dy=0, lead=(0.6, 'flat', 0), trail=(-6.0, 'hang', 4.4), la=(1.0, 19.0), ta=(0.4, 19.0), lf=(0.0, 'flat', 0), tf=(0.4, 'hang', 4.2),
         lfa=0.0, tfa=0.0, sway=1),                                                                                         # passing
    dict(dy=-1, lead=(5.2, 'toe', 0), trail=(-8.0, 'reach', 1.8), la=(-4.0, 17.6), ta=(6.4, 17.0), lf=(-0.8, 'toe', 1.0), tf=(1.0, 'reach', 1.4),
         lfa=1.0, tfa=-1.0, sway=1),                                                                                        # up
]
def _walk(i):
    h = WALK_HALF[i % 4]; first = i < 4   # frames 0-3: the near leg (side) / the screen-left leg (front) leads
    lead, trail = ('near', 'far') if first else ('far', 'near')
    w = dict(dy=h['dy'])
    w[lead], w[trail] = h['lead'], h['trail']; w[lead[0] + 'h'], w[trail[0] + 'h'] = h['la'], h['ta']
    fl, ft = ('L', 'R') if first else ('R', 'L')
    w['f' + fl], w['f' + ft] = h['lf'], h['tf']; w['a' + fl], w['a' + ft] = h['lfa'], h['tfa']
    sg = -1 if fl == 'L' else 1   # the hips sway over the planted (leading) leg, the shoulders the other way
    w['hip'], w['sho'] = sg * h['sway'], -sg * h['sway']
    return w
WALK = {i: _walk(i) for i in range(8)}
WALK_MS = 100
WALK_STEP = 4.6        # the planted foot's travel per frame (px at 2x)
GAME_SPEED = 192.0     # the player's speed in the game: 3 tiles a second, 64 px a tile at 2x

# the axe: grip (the near hand; rel: measured from the head, so it keeps its place by the head as the body moves), the haft's
# direction from the grip to the head, the upper body's lean (ox), drop (dy), stretch (st: the chest and head rise over the
# hips), shoulder raise (sr), feet (from each hip), the axe's depth, the arms' depth (az: far, near), the far hand's place along
# the haft (fk) and depth (fhz), which way the elbows bend (eb), the head's pitch toward the target (deg).
# No arm ever passes through the head or the body (the arm check): raised, the arms go up and BACK beside the back of the head,
# the near arm in front and outlined, the far one behind it; in the fall the arms reach forward under the chin.
AXE = [dict(g=(38.0, 90.0), d=(-0.50, 0.866), ox=0.0, dy=0, nl=(-3.4, 0), fl=(3.6, 0), z=47, az=(13, 46), fk=4.0, fhz=13.5, ms=100),  # 0 ready
       dict(g=(57.0, 90.0), d=(0.90, -0.44), ox=1.6, dy=2, nl=(-3.8, 0), fl=(4.0, 0), z=47, az=(13, 47), fk=4.0, fhz=13.5, eb='back',
            ms=120),                                                                                       # 1 drawn back to the near hip
       dict(g=(70.5, 64.0), rel=True, el=(61.8, 74.5), fel=(63.6, 73.1), d=(0.788, -0.616), ox=4.0, dy=-2, st=2, sr=1.5, hdx=-1, nl=(-6.0, 0),
            fl=(3.0, 0), z=52, az=(13, 53), fk=4.0, fhz=13.5, pitch=3, ms=170),                     # 2 wind-up, held: leant back, loaded
       dict(g=(72.0, 62.0), rel=True, el=(62.4, 72.4), fel=(64.0, 71.2), d=(0.454, -0.891), ox=0.6, dy=-1, st=1, sr=1.2, hdx=-2,
            nl=(-4.6, 0), fl=(4.2, 0), z=52, az=(13, 53), fk=4.0, fhz=13.5, pitch=2, ms=60),        # 3 the pass, behind the hair
       dict(g=(30.5, 77.0), d=(-0.97, -0.24), ox=-2.4, dy=1, nl=(-5.2, 0), fl=(4.4, 0), z=47, az=(13, 47), fk=4.0, fhz=13.5, pitch=4,
            ms=50),                                                                                        # 4 the fall: forward under the chin
       dict(g=(31.6, 84.0), d=(-0.85, 0.53), ox=-4.0, dy=4, nl=(-5.8, 0), fl=(4.6, 0), z=47, az=(13, 47), fk=4.0, fhz=13.5, pitch=7,
            ms=150),                                                                                       # 5 impact, held (hit)
       dict(g=(37.0, 89.0), d=(-0.48, 0.88), ox=-2.0, dy=2, nl=(-5.0, 0), fl=(4.4, 0), z=47, az=(13, 47), fk=4.0, fhz=13.5, pitch=3,
            ms=130)]                                                                                       # 6 recover
AXE_LEN = 26.0   # grip to the haft's end at the head

class Fig:
    def __init__(s, body, fac, frame, outfit, hair):
        s.body, s.fac, s.frame, s.o, s.hair = body, fac, frame, OUTFITS[outfit], hair
        s.mir = fac == 'E'; s.side = fac in ('W', 'E')
        s.parts, s.stamps, s.casts = [], [], []
        s.dy = 0; s.ox = 0.0; s.st = 0; s.pitch = 0.0   # ox: the upper body's lean, + backward, - forward (W's coordinates)
        s.hdx = 0                                         # the head's own shift over the shoulders (whole px; - forward)
    @property
    def hox(s): return int(round(s.ox)) + s.hdx      # the head moves in whole pixels only
    @property
    def hy(s): return s.dy - s.st
    def X(s, x): return W - x if s.mir else x
    def XU(s, x): return s.X(x + s.ox)
    def TY(s, y): return y + s.dy - s.st * float(np.clip((92.0 - y) / 17.4, 0, 1))   # the torso stretches above the waist
    def P(s, pts, dy=0): return [(s.X(x + s.ox), y + dy) for x, y in pts]
    def PT(s, pts): return [(s.X(x + s.ox), s.TY(y)) for x, y in pts]
    def rot(s, x, y):
        if not s.pitch: return x, y
        a = -math.radians(s.pitch); rx, ry = x - PIV[0], y - PIV[1]
        return PIV[0] + rx * math.cos(a) - ry * math.sin(a), PIV[1] + rx * math.sin(a) + ry * math.cos(a)
    def hpt(s, x, y):
        x2, y2 = s.rot(x, y); return s.X(x2 + s.hox), y2 + s.hy
    def HP(s, pts): return [s.hpt(x, y) for x, y in pts]
    def hstamp(s, x, y, rows):
        """a face stamp at W's design position (x, y), carried by the head's offset and pitch in whole pixels"""
        w, h = len(rows[0]), len(rows); cx, cy = x + w / 2.0, y + h / 2.0
        x2, y2 = s.rot(cx, cy); ddx, ddy = int(round(x2 - cx)), int(round(y2 - cy))
        xx = x + ddx + s.hox
        if s.mir: xx = W - xx - w
        s.stamps.append(('tok', xx, y + ddy + s.hy, rows, s.mir))
    def add(s, *a, **k):
        p = Part(*a, **k); s.parts.append(p); return p

def nmix(*pairs):
    out = 0
    for w, n in pairs: out = out + w * n / np.maximum(1e-6, np.linalg.norm(n, axis=0))
    return out

def sole_mat(name, sole='s2_sole', rows=2):
    def f(m):
        out = np.where(m, MAT_ID[name], -1)
        for x in range(W):
            ys = np.nonzero(m[:, x])[0]
            if len(ys): out[ys[ys >= ys.max() - (rows - 1)], x] = MAT_ID[sole]
        return out
    return f

def lit_edge(m):
    """the ring just inside a part's outline on its lit side (top and left, the light's side on the screen in every facing)"""
    from scipy import ndimage as ndi
    edge = m & ~ndi.binary_erosion(m, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool))
    up = np.zeros_like(edge); up[1:] = edge[:-1]; left = np.zeros_like(edge); left[:, 1:] = edge[:, :-1]
    return m & ~edge & (up | left)

def arm_part(F, which, S0, E0, W0, hc, z, sh, hz=None, hand=(2.6, 3.0, 2.9, 3.4), abias=0.0):
    """an arm (upper arm and forearm as one tube, the sleeve and its hem line) and its hand. An arm in front of the body (the near
    arm side on, either arm raised in front) has a lit edge inside its outline, one step up, so a sleeve over the same cloth (her
    plaid) and a bare forearm over bare skin (the crop top's midriff) still part from the body at 1x"""
    d = DIM[F.body]; r0, r1 = d['arm_r']; o = F.o; sl = o['sleeve']
    am = cap_mask(S0, E0, r0 + 0.3, r0) | cap_mask(E0, W0, r0 - 0.2, r1)
    t = seg_param(S0, W0)[0]
    pat = np.where(am & (t > sl - 0.09) & (t <= sl), -1, 0) if sl < 1 else np.zeros((H, W), int)   # the sleeve's hem
    if z > 40: pat = pat + np.where(lit_edge(am), 1, 0)
    pa = F.add('arm_' + which, am, (lambda m, s=S0, w=W0, sl=sl: mat_split([(seg_param(s, w)[0] > sl, 's2_skin')] if sl < 1 else [], o['top'])(m)),
               n_limb([S0, E0, W0], [r0 + 0.3, r0, r1], 0.9), z, contour=2, shift=sh, pattern=pat, bias=abias)
    hz = z + 1 if hz is None else hz
    ph = F.add('hand_' + which, ell_mask(hc[0], hc[1], hand[0], hand[1]), 's2_skin', n_ell(hc[0], hc[1] - 0.4, hand[2], hand[3], 0.9), hz, contour=2,
               shift=sh if hz < 50 else 0)
    ph.nocontour = ('arm_' + which,)
    pa.limb = ph.limb = which; pa.bones = ph.bones = [S0, E0, W0, hc]   # for the arm check

def ik_arm(S0, T, L1=10.4, L2=9.6, prefer=lambda e: e[1], stretch=True):
    """shoulder to wrist by two bones; past their reach the bones stretch a little (raised, the short arms need it)"""
    import game2x as G
    D = math.hypot(T[0] - S0[0], T[1] - S0[1])
    if stretch and D > 0.96 * (L1 + L2): k = D / (0.96 * (L1 + L2)); L1, L2 = L1 * k, L2 * k
    e1 = G.two_bone(S0, T, L1, L2, 1); e2 = G.two_bone(S0, T, L1, L2, -1)
    return e1 if prefer(e1) > prefer(e2) else e2

def axe(F, t, dy):
    """the axe in both hands: the near hand on the grip, the far hand further up the haft (behind the near one)"""
    X = F.X
    gx, gy = t['g']
    if t.get('rel'): gx, gy = gx + F.hox, gy + F.hy
    ux, uy = t['d']; nx, ny = uy, -ux   # n: the edge's side (the way the head travels)
    tip = (gx + AXE_LEN * ux, gy + AXE_LEN * uy); butt = (gx - 5.0 * ux, gy - 5.0 * uy)
    P2 = lambda u, v: (X(tip[0] + u * ux + v * nx), tip[1] + u * uy + v * ny)
    head = poly_mask([P2(u, v) for u, v in [(-7.0, -3.0), (1.0, -3.0), (1.2, 1.6), (3.2, 8.2), (1.8, 9.6), (-9.6, 9.6), (-10.8, 8.2), (-7.4, 1.6)]])
    edge = poly_mask([P2(u, v) for u, v in [(3.4, 7.4), (1.8, 9.6), (-9.6, 9.6), (-11.0, 7.4)]]) & head
    haft = cap_mask((X(butt[0]), butt[1]), (X(tip[0] + 0.8 * ux), tip[1] + 0.8 * uy), 1.8) & ~head
    sx_, sy_ = PX - X(gx), PY - gy; ax_ = -ux if F.mir else ux
    grain = np.where(haft & ((np.floor(sx_ * ax_ + sy_ * uy) % 7) < 2) & ((sx_ * uy - sy_ * ax_) > 0.2), -1, 0)   # wood grain
    z = t['z']
    F.add('haft', haft, 's2_wood', n_cap((X(butt[0]), butt[1]), (X(tip[0]), tip[1]), 2.0, 2.0, 0.9), z, contour=2, pattern=grain)
    F.add('axehead', head, 's2_steel', n_dome(head, R=2.8, f=0.9), z + 0.2, contour=2, pattern=np.where(edge, 2, 0)).nocontour = ('haft',)
    az = t['az']; fk = t.get('fk', 5.0)
    eb = t.get('eb', 'down')
    pref = (lambda e: X(e[0])) if eb == 'back' else (lambda e: e[1])   # the elbow behind, or below
    for which, sx, hand, zz, sh in (('far', 50.6, (gx + fk * ux, gy + fk * uy), az[0], -1), ('near', 48.8, (gx, gy), az[1], 0)):
        S0 = (X(sx + F.ox), F.TY(77.4) - t.get('sr', 0)); T = (X(hand[0]), hand[1])
        el = t.get('el' if which == 'near' else 'fel')
        if el is not None:   # the elbow placed by hand (raised: back and down, clear of the head)
            E0 = (X(el[0] + (F.hox if t.get('rel') else 0)), el[1] + (F.hy if t.get('rel') else 0))
        else: E0 = ik_arm(S0, T, prefer=pref)
        W0 = (T[0] - (T[0] - E0[0]) * 0.22, T[1] - (T[1] - E0[1]) * 0.22)
        hz = t.get('fhz', zz + 0.5) if which == 'far' else t.get('hz', zz + 0.5)
        arm_part(F, which, S0, E0, W0, T, zz, sh, hz=hz, hand=(2.7, 2.9, 3.0, 3.2), abias=0.18 if which == 'near' else 0.0)

# ---------------------------------------------------------------- cloth: volume lit from the top left, folds locked to the torso
def tee_folds(cx, dy, tm, hem, kind, b):
    fold = np.zeros((H, W), int); inside = tm & (PY < hem)
    def line(p0, p1, v, r=0.55):
        fold[cap_mask(p0, p1, r) & inside] = v
    for sg in (-1, 1):   # a pull from each armpit toward the waist: a valley with its lit ridge on the left (two steps up on
        # the lit shoulder of the dark tee, so the fold still shows at 1x)
        line((cx + sg * 11.4 - 1.0, 79.6 + dy), (cx + sg * 6.6 - 1.0, 86.0 + dy), 2 if (sg < 0 and kind == 'tee') else 1, 0.5)
        line((cx + sg * 11.4, 80.2 + dy), (cx + sg * 6.6, 86.6 + dy), -1)
    if kind == 'tee':
        line((cx + 3.4, 85.4 + dy), (cx + 9.4, 84.6 + dy), -1)   # the chest's lower edge, on the shaded side
        for x0 in (-7.2, -1.6, 4.4):   # the tee bloused over the belt: short creases
            line((cx + x0, hem - 4.2), (cx + x0 + 0.6, hem - 1.0), -1, 0.5)
    elif kind == 'shirt':
        for x0 in (-6.4, 5.0):
            line((cx + x0, hem - 3.6), (cx + x0 + 0.5, hem - 1.0), -1, 0.5)
    return fold

def front(F, back=False):
    b = F.body; d = DIM[b]; o = F.o
    kind, fi = F.frame
    wk = WALK[fi] if kind == 'walk' else None
    hip = 0
    if wk: F.dy, F.ox, hip = wk['dy'], float(wk['sho']), wk['hip']   # the bob; the shoulders sway one way, the hips the other
    dy = F.dy; cx = 48.0 + F.hox; lx = 48.0 + hip                     # cx: the upper body's middle; lx: the hips'
    n0 = len(F.stamps)
    prof = HEADF[b]
    hm = poly_mask([(cx - hw, y + dy) for y, hw in prof] + [(cx + hw, y + dy) for y, hw in prof[::-1]]); F.headmask = hm
    # lit from the top left: the left cheek stays in the light, the right turns away (round 1's lower face was shaded on both
    # sides, a pillow)
    F.add('head', hm, 's2_skin', n_ell(cx - 3.0, 54 + dy, 20, 30, 0.35) if not back else n_ell(cx - 3, 46 + dy, 19, 22, 0.55), 50, contour=2, bias=0.06)
    ex = max(hw for _, hw in prof)
    for sg in (-1, 1):
        F.add('ear', ell_mask(cx + sg * ex, 56 + dy, 2.2, 3.8) & ~hm, 's2_skin', n_ell(cx + sg * (ex - 0.8), 55.6 + dy, 2.8, 4.0, 0.6), 49, contour=2)
    nw = d['nw']
    F.add('neck', poly_mask([(cx - nw, 68 + dy), (cx + nw, 68 + dy), (cx + nw + 0.4, 77 + dy), (cx - nw - 0.4, 77 + dy)]), 's2_skin',
          n_cap((cx, 68 + dy), (cx, 77 + dy), nw + 0.4, nw + 0.4, 0.6), 30, contour=0, bias=-0.3)
    tp = TORSOF[b]
    sx = lambda y: cx + (lx - cx) * float(np.clip((y - 84.0) / 12.0, 0, 1))   # the sway's shear from the chest to the hips
    tm = poly_mask([(sx(y) - a, y + dy) for a, y in tp] + [(sx(y) + a, y + dy) for a, y in tp[::-1]])
    if o['bot'] == 'short': tm &= ~poly_mask([(lx - 1.4, 102), (lx - 0.5, 98.6 + dy), (lx + 0.5, 98.6 + dy), (lx + 1.4, 102)])
    top, bot, hem = o['top'], o['bottom'], o['hem'] + dy
    rules = [(PY >= hem, bot)]
    if o['kind'] == 'crop': rules = [(PY >= hem, 's2_skin'), (PY >= 94.6 + dy, bot)]
    if o.get('belt'): rules.append(((PY >= hem) & (PY < hem + 2.0), o['belt']))
    neck = None
    if not back:
        if o['kind'] == 'crop':   # round 1's scoop neckline, unchanged
            neck = poly_mask([(cx - 7.0, 74.4 + dy), (cx + 7.0, 74.4 + dy), (cx + 5.8, 77.6 + dy), (cx + 3.4, 79.8 + dy),
                              (cx + 0.8, 80.8 + dy), (cx - 0.8, 80.8 + dy), (cx - 3.4, 79.8 + dy), (cx - 5.8, 77.6 + dy)])
        elif o['kind'] == 'tee': neck = poly_mask([(cx - 4.6, 74.4 + dy), (cx + 4.6, 74.4 + dy), (cx + 2.6, 77.4 + dy), (cx - 2.6, 77.4 + dy)])
        else: neck = poly_mask([(cx - 3.6, 74.4 + dy), (cx + 3.6, 74.4 + dy), (cx + 0.6, 79.2 + dy), (cx - 0.6, 79.2 + dy)])
        rules.insert(0, (neck, 's2_skin'))
    pat = plaid_pattern(cx - 0.5, 75 + dy, tm & (PY < hem)) if o.get('plaid') else np.zeros((H, W), int)
    if o['kind'] == 'crop':
        pat = np.where(tm & (PY >= hem - 2) & (PY < hem), -1, 0)
        if not back:   # two clean folds: the shadow under the bust, and one pull from the lit armpit toward the middle
            fold = np.zeros((H, W), int)
            for sg in (-1, 1): fold[cap_mask((cx + sg * 8.4, 85.4 + dy), (cx + sg * 1.2, 86.0 + dy), 0.6)] = -1
            fold[cap_mask((cx - 11.0, 80.0 + dy), (cx - 6.0, 83.4 + dy), 0.5)] = 1
            pat = pat + np.where(tm & (PY < hem - 2), fold, 0)
    else:
        pat = pat + (tee_folds(cx, dy, tm, hem, o['kind'], b) if not back else tee_folds(cx, dy, tm, hem, 'back', b))
        if o['kind'] == 'tee' and neck is not None:   # the collar's rib: one shaded ring round the neckline
            from scipy import ndimage as ndi
            pat = pat + np.where(ndi.binary_dilation(neck, iterations=1) & ~neck & tm, -1, 0)
    # the torso as a rounded volume lit from the top left: lit on the left shoulder, turning away on the right (no pillow rim)
    nt = nmix((0.65, n_ell(cx - 4.0, 82 + dy, 17, 28, 0.85)), (0.35, n_dome(tm, R=6, f=0.6)))
    F.add('torso', tm, mat_split(rules, top), nt, 40, contour=1, pattern=pat)
    if o['kind'] == 'shirt' and not back:   # collar wings
        for sg in (-1, 1):
            F.add('collar', poly_mask([(cx + sg * 0.6, 79.2 + dy), (cx + sg * 4.8, 74.0 + dy), (cx + sg * 6.6, 75.6 + dy), (cx + sg * 2.4, 79.6 + dy)]),
                  top, n_ell(cx + sg * 3.4, 76 + dy, 5, 5, 0.4), 42, contour=2, bias=0.25)
        F.stamps.append(('tok', 48, 80 + dy, [['1']] * 15, False))
    if b == 'f' and not back:   # round 1's modest bust, the fullness low, soft forms blended into the chest
        tn = n_dome(tm, R=6, f=0.6); tn = tn / np.maximum(1e-6, np.linalg.norm(tn, axis=0))
        for sg in (-1, 1):
            bx, by = cx + sg * 4.6, 82.4 + dy
            bm = (ell_mask(bx, by, 4.8, 3.4) | ell_mask(bx - sg * 0.4, by - 1.8, 4.2, 2.6)) & tm
            nb = n_ell(bx - 1.0, by - 0.8, 5.0, 4.4, 0.8 if o['kind'] != 'crop' else 0.5); nb = nb / np.maximum(1e-6, np.linalg.norm(nb, axis=0))
            br = [(PY < 79.6 + dy, 's2_skin')] if o['kind'] == 'crop' else []
            F.add('bust', bm, mat_split(br, top), 0.7 * nb + 0.3 * tn, 41, contour=0, pattern=(plaid_pattern(cx - 0.5, 75 + dy, bm) if o.get('plaid') else None))
        F.casts.append((('bust',), 0, 1, ('torso',), 1))
        if o['kind'] == 'crop': F.stamps.append(('tok', 47, 77 + dy, [list(".2"), list(".2"), list("2.")], False))   # round 1's line
    for sg in (-1, 1):
        # the walk's arm swing (+ forward): forward the hand comes in a little and toward the viewer (lower in S, higher in N)
        a = 1.3 * (wk['a' + 'LR'[sg > 0]] if wk else 0.0); vy = -a if back else a
        s0 = (cx + sg * (d['arm_x'] - 1.8), 77.4 + dy); e0 = (cx + sg * (d['arm_x'] - 0.2 - 0.15 * a), 88.4 + dy + 0.45 * vy)
        w0 = (cx + sg * (d['arm_x'] + 0.2 - 0.4 * a), 97.6 + dy + vy)
        r0, r1 = d['arm_r']; am = cap_mask(s0, e0, r0 + 0.3, r0) | cap_mask(e0, w0, r0 - 0.2, r1)
        sl = o['sleeve']; t = seg_param(s0, w0)[0]
        apat = np.where(am & (t > sl - 0.09) & (t <= sl), -1, 0) if sl < 1 else None
        pa = F.add('arm', am, (lambda m, s=s0, w=w0, sl=sl: mat_split([(seg_param(s, w)[0] > sl, 's2_skin')] if sl < 1 else [], top)(m)),
                   n_limb([s0, e0, w0], [r0 + 0.3, r0, r1], 0.9), 45, contour=2, pattern=apat)
        ph = F.add('hand', ell_mask(w0[0], w0[1] + 3.0, 2.7, 3.1), 's2_skin', n_ell(w0[0], w0[1] + 2.6, 3.0, 3.4, 0.9), 46, contour=2)
        ph.nocontour = ('arm',)
        pa.limb = ph.limb = 'LR'[sg > 0]; pa.bones = ph.bones = [s0, e0, w0, (w0[0], w0[1] + 3.0)]
    for sg in (-1, 1):
        # the walk's steps: the forward foot lower on the screen in S (nearer), higher in N; the free foot lifts with its knee
        fy, pose, lift = wk['f' + 'LR'[sg > 0]] if wk else (0.0, 'flat', 0.0)
        ay = ANK_Y + 0.8 * (-fy if back else fy) - lift
        h0 = (lx + sg * d['leg_x'], HIP_Y + dy); a0 = (lx + sg * (d['leg_x'] + 0.4), ay)
        k0 = (lx + sg * (d['leg_x'] + 0.1), 107.6 + 0.5 * dy + 0.5 * (ay - ANK_Y) - 0.4 * lift)
        kw = 0.5 if lift > 1.5 else 0.0   # the lifted knee comes toward the viewer: a little rounder, the shin under it foreshortened
        lm = cap_mask(h0, k0, d['thigh'], d['thigh'] - 0.8 + kw) | cap_mask(k0, a0, d['shin'] + 0.2 + kw, d['shin'] - 0.6 - 0.4 * kw)
        tl, _, _ = seg_param(h0, a0)
        legmat = mat_split([] if o['bot'] == 'long' else [(tl > 0.34, 's2_skin')], bot)
        lpat = np.where(lm & (tl > 0.27) & (tl <= 0.34), -1, 0) if o['bot'] == 'short' else None
        if lift > 1.5:   # the lifted knee: from the front its cap catches the light over a shadow where the shin swings back; from
            # behind, the bend's crease
            kn = np.zeros((H, W), int); kx, ky = k0
            if not back: kn[ell_mask(kx - 0.4, ky - 0.8, d['shin'] - 0.6, 1.4) & lm] = 1; kn[(np.abs(PY - (ky + 1.4)) < 0.6) & (np.abs(PX - kx) < d['shin'] - 0.8) & lm] = -1
            else: kn[(np.abs(PY - ky) < 0.6) & (np.abs(PX - kx) < d['shin'] - 0.8) & lm] = -1
            lpat = kn if lpat is None else lpat + kn
        F.add('leg', lm, legmat, n_limb([h0, k0, a0], [d['thigh'], d['thigh'] - 0.8, d['shin'] - 0.6], 0.8), 20 + (1 if sg > 0 else 0), contour=2, pattern=lpat)
        ax = a0[0]; oy = ay - ANK_Y
        # the shoe by the foot's pose: toe up toward the viewer (S heel strike) it looks a little longer; on its toe or hanging, shorter;
        # from behind (N) a raised heel shows its sole
        ry = {'heel': 3.4, 'toe': 2.5, 'hang': 2.6}.get(pose, 3.0) if not back else {'heel': 2.6, 'toe': 3.2, 'hang': 3.0}.get(pose, 3.0)
        sm = ell_mask(ax + sg * 0.3, 118.4 + oy - (3.0 - ry) * 0.5, 4.4, ry) | ell_mask(ax, 116.6 + oy, 3.4, 2.2)
        sr = 3 if (back and pose in ('toe', 'hang', 'reach')) else 2
        F.add('shoe', sm, sole_mat(o['shoes'], rows=sr), n_ell(ax, 116.8 + oy, 5, 5, 0.9), 25, contour=2)
    F.casts.append((('head', 'ear'), 1, 2, ('neck', 'torso', 'bust', 'collar'), 1))
    F.casts.append((('arm', 'hand'), 1, 1, ('torso', 'bust'), 1))
    if not back: face_front(F, 48.0)
    F.stamps[n0:] = [(st[0], st[1] + F.hox, st[2], st[3], st[4]) for st in F.stamps[n0:]]   # the face and chest marks ride the shoulders' sway

def face_front(F, cx):
    f = F.body == 'f'; ir = 'f' if f else 'm'; dy = F.dy
    m = {'a': ir + '1', 'b': ir + '2', 'c': ir + '3'}
    tok = lambda rows: [[(m[ch] if ch in m else ch) for ch in r] for r in rows]
    # round 1's eyes, the upper lid lifted 1 px (lower it read sleepy) so the iris shows one more row; the glint a 2x2 white
    # block set in the pupil's top, dark on two sides (2 px beside the lid and the eye's white it went grey at 1x)
    # her lid is level and its lash flicks out and DOWN at the outer corner (rising toward the temple it read as a scowl at 1x)
    if f: g = ["LLLLLLL", ".WaGGPL", ".WaGGPw", ".WaPPbw", ".wbPPb.", "..cbc.."]
    else: g = [".LLLLL.", "LWaGGPL", ".WaGGPw", ".WaPPbw", ".wbPPb.", "..cbc.."]
    # the eye on the shaded side keeps its iris dark at the bottom (a pale rim under the lid there read as a tear)
    g2 = g[:4] + [".wbPPb.", "..bbb.."] if f else g[:4] + ["..bPPb.", "..bbb.."]
    F.stamps.append(('tok', 36, 52 + dy, tok(g), False)); F.stamps.append(('tok', 96 - 36 - 7, 52 + dy, tok(g2), True))
    if f:   # her lash flick at each outer corner, out and down
        F.stamps.append(('tok', 35, 53 + dy, [['L']], False)); F.stamps.append(('tok', 96 - 35 - 1, 53 + dy, [['L']], True))
    bL = ["..lll..", ".l...l."] if f else ["lllllll", "lllll.."]
    F.stamps.append(('tok', 36, 48 + dy, tok(bL), False)); F.stamps.append(('tok', 96 - 36 - 7, 48 + dy, tok(bL), True))
    F.stamps.append(('tok', 48, 59 + dy, [list(".n"), list("nn")], False))
    F.stamps.append(('tok', 45, 64 + dy, [list(".rrrrr")] + ([list("..RRR.")] if f else []), False))
    if f:
        k = 'kf'; bl = [[k, k, k], [k, k, '.']]
        F.stamps.append(('tok', 35, 60 + dy, bl, False)); F.stamps.append(('tok', 96 - 35 - 3, 60 + dy, bl, True))
    else:
        F.stamps.append(('tok', 59, 58 + dy, [list("2."), list("22"), list(".2"), list(".2")], False))

def side(F):
    b = F.body; d = DIM[b]; o = F.o; X = F.X
    kind, fi = F.frame
    tool = AXE[fi] if kind == 'axe' else None
    wk = WALK[fi] if kind == 'walk' else None
    if wk: F.dy = wk['dy']
    elif tool: F.dy, F.ox, F.st, F.pitch, F.hdx = tool['dy'], tool['ox'], tool.get('st', 0), tool.get('pitch', 0.0), tool.get('hdx', 0)
    dy = F.dy
    hm = poly_mask(F.HP(HEADS[b])); F.headmask = hm
    hcx, hcy = F.hpt(46, 52)
    F.add('head', hm, 's2_skin', n_ell(hcx, hcy, 21, 24, 0.4), 50, contour=2, bias=0.08 + (0.06 if F.mir else 0))
    ecx, ecy = F.hpt(54.4, 56.4); ncx, ncy = F.hpt(53.8, 56)
    F.add('ear', ell_mask(ecx, ecy, 2.6, 3.8), 's2_skin', n_ell(ncx, ncy, 3.0, 4.2, 0.7), 51, contour=0)
    nk = [(X(44.8 + F.hox), 68 + F.hy), (X(52.6 + F.hox), 68 + F.hy), (X(53.6 + F.ox), F.TY(77)), (X(44.2 + F.ox), F.TY(77))]
    F.add('neck', poly_mask(nk), 's2_skin', n_cap((F.XU(49), 68 + F.hy), (F.XU(49), F.TY(77)), 5, 5, 0.6), 30, contour=0, bias=-0.3)
    tm = poly_mask(F.PT(TORSOS[b]))
    top, bot, hem = o['top'], o['bottom'], o['hem'] + dy
    rules = [(PY >= hem, bot)]
    if o['kind'] == 'crop':
        rules = [(PY >= hem, 's2_skin'), (PY >= 94.6 + dy, bot)]
        rules.insert(0, (poly_mask(F.PT([(44, 74.2), (49, 74.2), (46.4, 78.2), (42.4, 80.2), (40.0, 80.4), (40.8, 77.0)])), 's2_skin'))
    if o.get('belt'): rules.append(((PY >= hem) & (PY < hem + 2.0), o['belt']))
    pat = plaid_pattern(F.XU(48) - 0.5, 75 + dy, tm & (PY < hem)) if o.get('plaid') else np.zeros((H, W), int)
    if o['kind'] == 'crop': pat = np.where(tm & (PY >= hem - 2) & (PY < hem), -1, 0)
    else:   # a pull from the front armpit to the waist, the shirt bloused over the belt
        def line(p0, p1, v, r=0.55):
            pat[cap_mask((F.XU(p0[0]), F.TY(p0[1])), (F.XU(p1[0]), F.TY(p1[1])), r) & tm & (PY < hem)] += v
        line((44.6, 79.4), (46.6, 87.4), -1); line((43.6, 79.8), (45.6, 87.8), 2 if o['kind'] == 'tee' else 1, 0.45)
        line((46.0, o['hem'] - 4.0), (46.4, o['hem'] - 1.0), -1, 0.5); line((51.4, o['hem'] - 3.6), (51.6, o['hem'] - 1.0), -1, 0.5)
    nt = nmix((0.6, n_ell(F.XU(46.0), F.TY(82), 9.5, 26, 0.85)), (0.4, n_dome(tm, R=6, f=0.6)))   # round toward the light
    F.add('torso', tm, mat_split(rules, top), nt, 40, contour=1, pattern=pat)
    for which, hipx, z, sh in (('far', 50.4, 18, -1), ('near', 48.8, 22, 0)):
        pose = 'flat'
        if wk: (fx, pose, lift) = wk[which]; ox_ = 49.6 + fx - hipx          # walk: placed from the mid-hip
        else: (ox_, lift) = (tool['nl'] if which == 'near' else tool['fl']) if tool else ((0.0, 0) if which == 'near' else (1.2, 0))
        if not wk and lift > 2.0: pose = 'hang'
        ay = {'heel': ANK_Y - 0.2, 'toe': ANK_Y - 2.4}.get(pose, ANK_Y + 0.2 - lift)
        hip = (hipx, HIP_Y + dy); ank = (hip[0] + ox_, ay)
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
        ax, ay = ank
        heel, toe = {'flat': ((ax + 2.0, ay + 2.4), (ax - 5.0, ay + 3.0)),
                     'heel': ((ax + 2.2, ay + 2.8), (ax - 4.4, ay + 0.0)),     # heel down, toe up (the front foot at contact)
                     'toe': ((ax + 1.8, ay + 1.4), (ax - 4.4, ay + 5.2)),      # heel up, on the toe (pushing off)
                     'hang': ((ax + 2.0, ay + 0.8), (ax - 3.8, ay + 3.8)),     # in the air, the toe hanging
                     'reach': ((ax + 2.2, ay + 2.4), (ax - 4.6, ay + 1.4))}[pose]   # reaching forward, the toe up
        if not wk and 0.5 < lift <= 2.0: heel = (ax + 2.0, ay + 1.4); toe = (ax - 4.6, ay + 3.4)
        sm = cap_mask((X(heel[0]), heel[1]), (X(toe[0]), toe[1]), 2.7, 2.3) | ell_mask(X(ank[0]), ank[1] + 0.8, 2.8, 2.4)
        F.add('shoe_' + which, sm, sole_mat(o['shoes']), n_cap((X(heel[0]), heel[1] - 1.4), (X(toe[0]), toe[1] - 1.4), 3.6, 3.2, 0.9), z + 1, contour=2, shift=sh)
    if tool: axe(F, tool, dy)
    else:
        for which, sx, z, sh in (('far', 50.6, 15, -1), ('near', 48.8, 46, 0)):
            s0 = (sx + F.ox, 77.4 + dy)
            if wk: hx_, hy_ = wk[which[0] + 'h']; w0 = (49.7 + F.ox + hx_, 77.4 + dy + hy_)
            else: w0 = (s0[0], s0[1] + 19.4)   # idle: round 1's arms, straight down
            e0 = ik_arm(s0, w0, 10.4, 9.0, prefer=lambda e: e[0], stretch=False)   # the elbow points back
            L = max(1e-6, math.hypot(w0[0] - e0[0], w0[1] - e0[1])); hc = (w0[0] + (w0[0] - e0[0]) / L * 2.6, w0[1] + (w0[1] - e0[1]) / L * 2.6)
            arm_part(F, which, (X(s0[0]), s0[1]), (X(e0[0]), e0[1]), (X(w0[0]), w0[1]), (X(hc[0]), hc[1]), z, sh, abias=0.18 if which == 'near' else 0.0)
    F.casts.append((('head', 'ear'), 1 if not F.mir else -1, 2, ('neck', 'torso'), 1))
    F.casts.append((('arm_near', 'hand_near'), 1 if not F.mir else -1, 1, ('torso',), 1))
    f = b == 'f'; ir = 'f' if f else 'm'
    m = {'a': ir + '1', 'b': ir + '2', 'c': ir + '3'}
    # round 1's profile eye; the glint is 2 px inside the iris (beside the white it vanished)
    g = (["L....", "LLLLL", "aGPW.", "aGPw.", "bPb..", "cb..."] if f else [".....", ".LLLL", "aGPW.", "aGPw.", "bPb..", "cb..."])
    F.hstamp(37, 52, [[(m[ch] if ch in m else ch) for ch in r] for r in g])
    F.hstamp(37, 48, [list(".lll."), list("l....")] if f else [list("lllll"), list("llll.")])
    F.hstamp(38, 64, [list("rrr")] + ([list("RR.")] if f else []))
    if f: F.hstamp(41, 60, [['kf', 'kf', 'kf'], ['kf', 'kf', '.']])

# ---------------------------------------------------------------- hair (round 1's styles), on the same lock machinery
class HC:
    """a hair context on a style-2 head (the hair2x helpers take any object with these); shapes follow the head's offset and pitch"""
    def __init__(s, F):
        s.F = F; s.fac, s.mir, s.side, s.hy, s.ox = F.fac, F.mir, F.side, F.hy, F.hox
        s.skull = F.headmask; s.parts = []; s.stamps = []; s.casts = []
        from scipy import ndimage as ndi
        s.dist = ndi.distance_transform_edt(~s.skull)
    def X(s, x): return W - (x + s.ox) if s.mir else x + s.ox
    def P(s, pts, dy=0): return [s.F.hpt(x, y + dy) for x, y in pts]
    def poly(s, pts): return poly_mask(s.P(pts))
    def ell(s, cx, cy, rx, ry): x, y = s.F.hpt(cx, cy); return ell_mask(x, y, rx, ry)
    def nell(s, cx, cy, rx, ry, f=0.8): x, y = s.F.hpt(cx, cy); return n_ell(x, y, rx, ry, f)
    def above(s, y): return PY < y + s.hy
    def below(s, y): return PY >= y + s.hy
    def shell(s, top, side, y_side=54.0):
        y = PY - s.hy
        t = np.where(y < y_side, side + (top - side) * np.clip((y_side - y) / 16.0, 0, 1), side)
        return s.skull | (s.dist <= t)

def band_of(c, cx, mm):
    """the hair's shine: one broad, crisp band on the crown's upper left, lifted to the top steps with a hard edge (no soft step)"""
    return 3 * HX.shine(c, cx, 52, 19, 19, 0.66, 0.86, mm)

def hmass(c, m, origin, dtheta, swirl, keep, mat, seed, z=51, taper=2.6, tjit=2.0, R=3.0, glob=None):
    lk, r, th = HX.locks_of(c, m, origin, dtheta, swirl, seed=seed)
    lk = HX.tips(c, lk, r, m, keep, taper, tjit, seed + 5, th)
    mm = HX.union(lk)
    cx = 47 if c.fac == 'S' else 49 if c.fac == 'N' else 50
    band = band_of(c, cx, mm)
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
        hmass(c, m, (48, 2), 8.0, 0.05, c.above(58), 's2_hairm', 2)   # the locks hang from above (not a pinwheel round the crown)
    else:
        m = c.shell(3.6, 2.2) | c.ell(38.0, 42.6, 3.8, 2.8)
        m &= ~hole_side(c, [(32.6, 46.2), (36.2, 46.6), (39.6, 45.8), (42.8, 46.6), (45.4, 49.0), (46.8, 52.6), (47.4, 56.4), (49.2, 56.6), (50.4, 53.8),
                            (53.0, 52.6), (56.6, 52.8), (58.4, 55.0), (59.4, 59.0), (61.0, 61.6), (63.8, 62.8), (67, 63)])
        hmass(c, m, (59, 32), 19, -0.35, c.above(42), 's2_hairm', 5)
    F.parts += c.parts

def hair_bob(F):
    """round 1's chin-length bob from a side part on the left, its ends tucked behind the jaw corner"""
    c = HC(F)
    if F.fac == 'S':
        side = c.poly([(30.6, 52), (29.6, 60), (30.2, 66.4), (32.6, 69.6), (36.6, 70.4), (38.0, 64)]) | c.poly([(65.4, 52), (66.4, 60), (65.8, 66.4), (63.4, 69.6), (59.4, 70.4), (58.0, 64)])
        m = c.shell(3.2, 2.4) | side
        m &= ~(hole_front(c, [(31.8, 58), (32.4, 53.6), (34.0, 49.4), (37.0, 46.4), (41.0, 44.6), (45.4, 44.0), (49.6, 42.6), (53.0, 43.0), (56.8, 45.0),
                              (60.0, 48.6), (62.0, 53.2), (62.4, 58)]) & c.above(58))
        lk, r, th = HX.locks_of(c, m, (53, 30), 17, 0.25, seed=11)
        lk = HX.tips(c, lk, r, m, c.above(66), 1.6, 1.0, 16, th)
        mm = HX.union(lk); band = band_of(c, 47, mm)
        g = c.nell(47, 50, 21, 23, 0.8)
        for i, q in enumerate(lk):
            for part, z in ((q & c.above(58), 51), (q & c.below(58), 49.5)):
                if part.sum():
                    p = Part('hair', part, 's2_hairf', HX.n_dome(q, R=3.0, f=0.9) + g, z + i * 0.001, contour=1, mincl=4, pattern=np.where(part, band, 0), bias=0.14)
                    p.nocontour = ('hair',); c.parts.append(p)
    elif F.fac == 'N':
        m = c.shell(3.2, 2.4) | c.poly([(30.4, 52), (65.6, 52), (66.6, 62), (65.4, 68.6), (60.0, 70.8), (48, 71.4), (36.0, 70.8), (30.6, 68.6), (29.4, 62)])
        hmass(c, m, (46, 2), 6.0, -0.05, c.above(66), 's2_hairf', 12, taper=1.6, tjit=1.0)   # hanging from above
    else:
        m = c.shell(3.2, 2.4) | c.poly([(50, 44), (64, 40), (68.4, 50), (68.6, 60), (67.4, 66.4), (64.0, 70.2), (58.0, 70.6), (54.4, 69.4)])
        m &= ~hole_side(c, [(33.0, 46.8), (36.6, 46.4), (40.0, 45.6), (43.2, 46.8), (45.6, 49.6), (46.8, 53.8), (48.8, 58.4), (52.0, 61.6), (55.4, 64.0),
                            (57.8, 66.4), (59.0, 69.4), (59.8, 128)])
        hmass(c, m, (58, 34), 18, -0.2, c.above(66), 's2_hairf', 13, taper=1.6, tjit=1.0)
    F.parts += c.parts

HAIRS = {'swept': hair_swept, 'bob': hair_bob}

def bolden(im):
    """a slightly bolder outline for the figure's size: the silhouette's outline doubled on the shadow side (right and below),
    never closing a 1 px gap, never below the soles' row"""
    a = np.array(im); al = a[..., 3] > 0; out = a.copy()
    lum = a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114
    dark = al & (lum < 70)
    for y in range(H - 1):
        for x in range(1, W - 1):
            if al[y, x] or y > 121: continue
            if dark[y, x - 1] and not al[y, x + 1]: out[y, x] = a[y, x - 1]
            elif y > 0 and dark[y - 1, x] and not al[y + 1, x] and y <= 121: out[y, x] = a[y - 1, x]
    return Image.fromarray(out, 'RGBA')

def build(body, fac, frame, outfit, hair):
    F = Fig(body, fac, frame, outfit, hair)
    if F.side: side(F)
    else: front(F, back=fac == 'N')
    if hair: HAIRS[hair](F)
    return F

def draw(body, fac, frame, outfit, hair, F=None):
    F = F or build(body, fac, frame, outfit, hair)
    im = render(F.parts, [(st[1], st[2], st[3], st[4]) for st in F.stamps], F.casts + [(('hair',), 1 if not F.mir else -1, 2, ('head', 'ear'), 1)], bold=True)
    return bolden(im)

# ---------------------------------------------------------------- the arm check (no arm clipping)
BODY_OCC = ('torso', 'bust', 'collar', 'neck', 'leg', 'shoe', 'leg_near', 'leg_far', 'shoe_near', 'shoe_far')   # may hide an arm's root
TOOL_PARTS = ('haft', 'axehead')
OUTLINE_COLS = {X2.hx(v[0]) for v in S2.values()}

def arm_check(F, im):
    """every arm one connected limb from the shoulder to the hand, never through the head or the body, and outlined where it
    crosses in front of the body. Per arm (its sleeve and its hand), from the parts' own masks and depth:
      through:   no part both hides some of the arm and is covered by another bit of it (a hand on the chest whose arm is behind
                 the chest; a forearm out of the face);
      connected: walking the bone line from the shoulder to the hand, the arm may start hidden behind the body (torso, neck, legs),
                 then stays visible to the hand (visible = the arm itself, or covered only by the other arm or the tool); and the
                 visible pixels joined to the hand reach that first visible point. A hand that shows alone fails;
      outline:   where the arm shows over a part behind it, its edge pixels are the outline step (at least 90%).
    Returns a list of (arm, verdict, detail)."""
    from scipy import ndimage as ndi
    parts = F.parts; pid = np.full((H, W), -1)
    for i in sorted(range(len(parts)), key=lambda i: parts[i].z): pid[parts[i].mask] = i
    a = np.array(im); rgb = [tuple(int(v) for v in a[y, x][:3]) for y in range(H) for x in range(W)]
    limbs = {}
    for i, p in enumerate(parts):
        if hasattr(p, 'limb'): limbs.setdefault(p.limb, []).append(i)
    tools = {i for i, p in enumerate(parts) if p.name in TOOL_PARTS}
    res = []
    for lb, own in limbs.items():
        own = set(own); ia = [i for i in own if not parts[i].name.startswith('hand')][0]; ih = [i for i in own if parts[i].name.startswith('hand')][0]
        others = {i for k, v in limbs.items() if k != lb for i in v}
        bridge = own | others | tools
        A = parts[ia].mask | parts[ih].mask
        vis_own = np.isin(pid, list(own))
        vis = A & np.isin(pid, list(bridge))
        hand_vis = parts[ih].mask & (pid == ih)
        bad = []
        # through: a part (by name) both in front of some of the arm and behind another bit of it
        names = {}
        for q, p in enumerate(parts):
            if q in bridge: continue
            names.setdefault(p.name, []).append(q)
        for nm, qs in names.items():
            qm = np.zeros((H, W), bool); hid = 0
            for q in qs: qm |= parts[q].mask; hid += int((A & (pid == q)).sum())
            cov = int((vis_own & qm).sum())
            if hid >= 2 and cov >= 2: bad.append(f'through {nm} (hidden {hid} px, over it {cov} px)')
        # connected: along the bones
        S0, E0, W0, hc = parts[ia].bones
        pts = []
        for p0, p1 in ((S0, E0), (E0, W0), (W0, hc)):
            n = max(2, int(math.hypot(p1[0] - p0[0], p1[1] - p0[1]) * 2))
            pts += [(p0[0] + (p1[0] - p0[0]) * k / n, p0[1] + (p1[1] - p0[1]) * k / n) for k in range(n)]
        seq = []
        for x, y in pts:
            xi, yi = int(round(x)), int(round(y))
            if not (0 <= xi < W and 0 <= yi < H): seq.append('o'); continue
            q = pid[yi, xi]
            seq.append('v' if q in own else 'n' if q in bridge else 'b' if q >= 0 and parts[q].name in BODY_OCC else 'h' if q >= 0 else 'o')
        s = ''.join(seq)
        sc = __import__('re').sub(r'(?<=(.))([^vn])(?=\1)', r'\1', s) if len(s) > 2 else s   # one-sample blips at an edge
        if hand_vis.sum() >= 3:
            if 'h' in sc or 'o' in sc: bad.append(f'arm behind the head or off the frame ({s})')
            elif not __import__('re').fullmatch(r'[bn]*[vn]*', sc): bad.append(f'arm hidden part way ({s})')
            first = s.find('v')   # where it leaves cover: the visible pixels joined to the hand reach it
            if first >= 0:
                lab, _ = ndi.label(vis)
                hl = set(np.unique(lab[hand_vis])) - {0}
                fx, fy = int(round(pts[first][0])), int(round(pts[first][1]))
                if lab[fy, fx] not in hl: bad.append('the hand is not joined to the visible arm')
        # the face: an arm or hand never lies against the face (the head's skin in front of the ear), nor tucked behind the
        # head's edge (out of the chin); in front of the back of the head it is drawn on top and outlined (above)
        headm = np.zeros((H, W), bool); hz_ = 50
        for q, p in enumerate(parts):
            if p.name in ('head', 'ear'): headm |= pid == q; hz_ = p.z if p.name == 'head' else hz_
        face = headm.copy()
        if F.side:
            ex = [p for p in parts if p.name == 'ear'][0].mask; exc = np.nonzero(ex)[1].mean()
            face &= (PX < exc) if not F.mir else (PX > exc)
        cross = ndi.generate_binary_structure(2, 1)
        touch = int((vis_own & ndi.binary_dilation(face, structure=cross)).sum())
        behind = int((vis_own & ndi.binary_dilation(headm, structure=cross) & np.isin(pid, [q for q in own if parts[q].z < hz_])).sum())
        if touch > 1: bad.append(f'against the face ({touch} px)')
        if behind > 2: bad.append(f'tucked behind the head ({behind} px)')
        # outline: arm pixels over a part behind it
        edge = 0; lined = 0
        for y, x in zip(*np.nonzero(vis_own)):
            zo = parts[pid[y, x]].z
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= ny < H and 0 <= nx < W:
                    q = pid[ny, nx]
                    if q >= 0 and q not in bridge and parts[q].z < zo:
                        edge += 1; lined += rgb[y * W + x] in OUTLINE_COLS; break
        if edge and lined < 0.9 * edge: bad.append(f'outline over the body {lined}/{edge}')
        res.append((lb, 'FAIL' if bad else 'PASS', '; '.join(bad) or (f'outlined {lined}/{edge}' if edge else 'clear of the body')))
    return res

def tool_check(F):
    """the tool keeps clear: 2 px of background between it and the head or hair (an axe touching the hair flashes as one
    sprouting from the skull), 1 px between it and the shoes. Returns a list of (what, verdict, detail)."""
    from scipy import ndimage as ndi
    parts = F.parts; pid = np.full((H, W), -1)
    for i in sorted(range(len(parts)), key=lambda i: parts[i].z): pid[parts[i].mask] = i
    tm = np.zeros((H, W), bool); hm = np.zeros((H, W), bool); sm = np.zeros((H, W), bool)
    for i, p in enumerate(parts):
        if p.name in TOOL_PARTS: tm |= pid == i   # the tool as it shows (not where a hand covers the grip)
        elif p.name in ('head', 'ear', 'hair'): hm |= p.mask
        elif p.name.startswith('shoe'): sm |= p.mask
    if not tm.any(): return []
    hm |= np.roll(hm, 1, 1) | np.roll(hm, 1, 0); sm |= np.roll(sm, 1, 1)   # the bolder outline doubles to the right and below
    out = []
    for what, m, need in (('head', hm, 3.0), ('shoes', sm, 3.0)):
        if not m.any(): continue
        d = ndi.distance_transform_edt(~m)[tm].min()
        out.append(('axe-' + what, 'PASS' if d >= need else 'FAIL', f'{max(0, d - 1):.1f} px of background (want {need - 1:.0f}+)'))
    return out

def check(sets=None):
    """the arm check on every axe and walk frame (and the idles) of every look, and the tool's clearance in every axe frame;
    exit code 1 on any failure"""
    fails = 0
    for name, body, outfit, hair in (sets or SETS):
        frames = [('axe', 'W', i) for i in range(len(AXE))] + [('axe', 'E', i) for i in range(len(AXE))]
        frames += [('walk', f, i) for f in 'WSNE' for i in range(len(WALK))] + [('idle', f, 0) for f in 'SWNE']
        for kind, fac, i in frames:
            F = build(body, fac, (kind, i), outfit, hair); im = draw(body, fac, (kind, i), outfit, hair, F)
            for lb, v, det in arm_check(F, im) + tool_check(F):
                fails += v == 'FAIL'
                if v == 'FAIL' or '-v' in sys.argv: print(f'{v} {name} {kind} {fac}{i} {lb}: {det}')
    print('arm check:', 'PASS' if not fails else f'FAIL ({fails})')
    return fails

SETS = [('m_tee_swept', 'm', 'tee_m', 'swept'), ('f_plaid_bob', 'f', 'plaid_f', 'bob'), ('f_crop_bob', 'f', 'crop_f', 'bob')]
COLS = [('idle', f, 0) for f in 'SWNE'] + [('walk', f, i) for f in 'WSNE' for i in range(8)]   # idle, then the 8-frame walk per facing

def stump(im):
    """the target on the next square (half a square, 32 px at 2x, ahead of the feet): for judging the swing only, not part of
    the sprite"""
    from PIL import ImageDraw
    g = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.rectangle((8, 108, 24, 121), fill=(92, 62, 38, 255), outline=(26, 14, 8, 255)); d.ellipse((8, 104, 24, 111), fill=(176, 140, 92, 255), outline=(26, 14, 8, 255))
    g.alpha_composite(im); return g

def walk_inplace(frames, fac, cycles=2):
    """the walk in place over ground that scrolls by the planted foot's travel (WALK_STEP a frame side on; a third of it front
    and back, where the step is mostly depth), so the planted foot can be seen to hold the ground"""
    from PIL import ImageDraw
    rng = np.random.RandomState(3); out = []
    side = fac in 'WE'; step = WALK_STEP if side else WALK_STEP / 3.0
    sgn = {'W': 1, 'E': -1, 'S': -1, 'N': 1}[fac]   # which way the ground runs past
    marks = [(rng.randint(0, 96), rng.randint(104, 126)) for _ in range(9)]
    for i in range(len(frames) * cycles):
        g = Image.new('RGBA', (96, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g); off = sgn * step * i
        if side:
            d.line((0, 121, 96, 121), fill=(40, 32, 20, 255))
            for x, _ in marks: xx = int(round(x + off)) % 112 - 8; d.line((xx, 122, xx + 2, 122), fill=(40, 32, 20, 255)); d.point((xx + 5, 123), fill=(40, 32, 20, 255))
        else:
            for x, y in marks: yy = 100 + int(round(y - 100 + off)) % 28; d.line((x, yy, x + 2, yy), fill=(40, 32, 20, 255))
        g.alpha_composite(frames[i % len(frames)]); out.append(g)
    return out

def walk_game(frames, fac, cycles=2):
    """the walk as the owner will see it: carried at the game's speed (GAME_SPEED) at WALK_MS a frame over still ground"""
    from PIL import ImageDraw
    n = len(frames) * cycles; v = GAME_SPEED * WALK_MS / 1000.0; span = int(round(v * (n - 1)))
    side = fac in 'WE'; wd, ht = (96 + span, H) if side else (96, H + span)
    rng = np.random.RandomState(5); marks = [(rng.randint(0, wd), rng.randint(0, ht)) for _ in range(14 if side else 18)]
    out = []
    for i in range(n):
        g = Image.new('RGBA', (wd, ht), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
        if side:
            d.line((0, 121, wd, 121), fill=(40, 32, 20, 255))
            for x, _ in marks: d.line((x, 122, x + 2, 122), fill=(40, 32, 20, 255))
            pos = (span - int(round(v * i)) if fac == 'W' else int(round(v * i)), 0)
        else:
            for x, y in marks: d.line((x, y, x + 2, y), fill=(40, 32, 20, 255))
            pos = (0, int(round(v * i)) if fac == 'S' else span - int(round(v * i)))
        g.alpha_composite(frames[i % len(frames)], pos); out.append(g)
    return out

def gif(frames, path, ms, k=3, bg=(78, 74, 52, 255)):
    fr = [Image.alpha_composite(Image.new('RGBA', f.size, bg), f).resize((f.width * k, f.height * k), Image.NEAREST).convert('P', palette=Image.ADAPTIVE) for f in frames]
    fr[0].save(path, save_all=True, append_images=fr[1:], duration=ms, loop=0)

def main():
    os.makedirs(os.path.join(OUT, 'frames'), exist_ok=True)
    for name, body, outfit, hair in SETS:
        walks = {fac: [draw(body, fac, ('walk', i), outfit, hair) for i in range(8)] for fac in 'SWNE'}
        ip = {fac: walk_inplace(walks[fac], fac) for fac in 'SWNE'}
        both = []
        for i in range(len(ip['S'])):
            g = Image.new('RGBA', (96 * 4, H), (0, 0, 0, 0))
            for j, fac in enumerate('SWNE'): g.alpha_composite(ip[fac][i], (96 * j, 0))
            both.append(g.crop((0, 18, 96 * 4, 126)))
        gif(both, os.path.join(OUT, f'{name}_walk_inplace.gif'), WALK_MS, k=2)
        for fac in 'WS': gif(walk_game(walks[fac], fac), os.path.join(OUT, f'{name}_walk_{fac}_game.gif'), WALK_MS, k=2)
        sw = [draw(body, 'W', ('axe', i), outfit, hair) for i in range(len(AXE))]
        strip = Image.new('RGBA', (96 * len(sw), 128), (0, 0, 0, 0))
        for i, f in enumerate(sw): strip.alpha_composite(stump(f), (i * 96, 0)); f.save(os.path.join(OUT, 'frames', f'{name}_axe_W{i}.png'))
        strip.save(os.path.join(OUT, f'{name}_axe_W_sheet.png'))
        gif([stump(f).crop((0, 0, 96, 126)) for f in sw], os.path.join(OUT, f'{name}_axe_W.gif'), [t['ms'] for t in AXE])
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
    if len(sys.argv) > 1 and sys.argv[1] == 'check': sys.exit(1 if check() else 0)
    elif len(sys.argv) > 1 and sys.argv[1] == 'one':   # python3 style2x.py one m_tee_swept W axe 2 -> scratch preview
        name = sys.argv[2]; s = [q for q in SETS if q[0] == name][0]
        im = draw(s[1], sys.argv[3], (sys.argv[4], int(sys.argv[5])), s[2], s[3]); im.save(sys.argv[6] if len(sys.argv) > 6 else '/tmp/one.png')
    else:
        main()
