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
any arm in front of the body; the front glints a 2x2 white and the upper lids 1 px higher. Round 4c: the far leg's passing step
matches the near one (no limp, now checked), a bigger step and hand swing front and back, the far hand shows ahead of the chest,
and the axe swing redone as one arc up the front and back down it (owner: "you wouldn't do a whole 360 with the axe"), checked;
and every frame posed on a rig (owner: "use physics and logic with joints"): fixed bones, joint limits, grips, planted feet,
balanced holds and no joint jumping between frames, checked per clip (rig_check), with a smear where the axe crosses the head.

Same pipeline as the 2x standard: frame 96x128, anchor 48,120 (soles on row 121), one light from the top left, parts lit as
volumes and stepped into 6-step ramps, clusters melted, E drawn as W's geometry mirrored and lit again. The head is drawn at
whole-pixel offsets (no edge flicker); it only changes shape where it pitches on purpose (the axe's fall and impact).

  python3 style2x.py      -> style2/ : frames, sheets (idle S W N E, then the 8-frame walk W, S, N, E) for him (tee, jeans,
                             Swept), her (plaid shirt, jeans, bob) and her (crop top, shorts, bob); walk GIFs (in place, and at
                             the game's speed), axe sheets and GIFs
  python3 style2x.py check [-v]  the arm check and the tool's clearance on every axe frame (W, E) and walk frame (S W N E)
                             and the idles of every look, the rig check per clip, the limp check on every walk and the
                             swing-path check on the axe; exit code 1 on a failure (STANDARD.md 8: physics and joints, "no
                             arm clipping", the walk, tool swings)
"""
import os, sys, math, json
import numpy as np
from PIL import Image
if __name__ == '__main__' and sys.argv[1:2] == ['check']:
    os.environ.setdefault('ART2X_H', '168')   # the checks draw the tool frames whole (facing S the swing lands below the body's frame)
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
    's2_rod':   ['#1c1008', '#4a3018', '#7a5228', '#a8763c', '#d2a45a', '#e8c47a'],   # (the rod's shaft: varnished cane; in the game
    # the iron's five steps, which the engine swaps for the rod's level, pl2x.tool_ramps)
    's2_reel':  ['#0e1014', '#2a2e36', '#2a2e36', '#6e7682', '#c8ccd2', '#c8ccd2'],   # (the rod's reel: steel that never takes the rod's colour)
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
BLUSH = True   # her cheeks' blush (the game's base bodies leave it to the blush face item, which recolours with the skin)
# E is W's head mirrored and lit again. The back of the skull faces the light there, and with the head's centre on the face side
# two thirds of a bald head went to the light step; the normal's centre moved 6 px toward the back makes it a cap (with a
# little shadow under the jaw), and a small lift keeps the face out of shadow
HEAD_SHIFT_E = 6.0
HEAD_BIAS_E = 0.02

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
# A half cycle, the leading leg first; each leg (x from the mid-hip, + behind; the foot's pose; lift); each arm, on the leading
# leg's side (la, swinging back) and the trailing leg's (ta, swinging forward): the upper arm's swing from hanging at the SHOULDER
# (deg, + forward) and the elbow's bend (deg) (r4d critic: about 20 degrees each way, the elbow bent 20-30 on the forward swing and
# nearly straight on the back one, never swung from the elbow like carrying a tray):
WALK_HALF = [
    dict(dy=1, lead=(-8.6, 'heel', 0), trail=(9.8, 'toe', 0), la=(-20, 6), ta=(20, 28), lf=(1.6, 'heel', 0), tf=(-1.6, 'toe', 1.0),
         lfa=-1.5, tfa=1.5, sway=0),                                                                                        # contact
    dict(dy=2, lead=(-4.0, 'flat', 0), trail=(3.4, 'hang', 3.0), la=(-12, 8), ta=(14, 24), lf=(0.8, 'flat', 0), tf=(-0.8, 'hang', 2.6),
         lfa=-1.0, tfa=1.0, sway=1),                                                                                        # down
    dict(dy=0, lead=(0.6, 'flat', 0), trail=(-7.2, 'hang', 4.4), la=(-2, 10), ta=(2, 12), lf=(0.0, 'flat', 0), tf=(0.4, 'hang', 4.2),
         lfa=0.0, tfa=0.0, sway=1),                                                                                         # passing
    dict(dy=-1, lead=(5.2, 'toe', 0), trail=(-9.0, 'reach', 1.8), la=(12, 20), ta=(-12, 6), lf=(-0.8, 'toe', 1.0), tf=(1.0, 'reach', 1.4),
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
FRONT_LIFT = 1.4        # front and back the free foot lifts more than side on (about 6 px at passing: in S it is also nearer, so it shows 4 px
                        # over the planted foot), or it reads as a shuffle
FRONT_SWING_DEG = 22.0  # front and back the arms swing 33 degrees each way at contact (toward and away from the viewer): wider than side
                        # on (20), as the lift is, because the swing shows only through depth there (r4d critic: 3 px barely showed;
                        # r4e critic: still barely at game scale; this shows the hands 5 px apart in height in S, 6 in N)
FRONT_FLEX = 0.2        # front and back, the forward arm's elbow bends this much of its swing more (the back arm stays nearly straight;
                        # in S the bend lifts the forward hand against its drop toward the viewer, so more of it hides the swing)
FRONT_K = 0.2           # front and back, depth shows as height on the screen: a step of d px toward the viewer lowers the foot d/5
TWIST_K, TWIST_MAX = 0.16, 1.2   # side on, the pelvis turns toward the forward foot: each hip moves up to 1.2 px (r4c, replaces the
                                 # far knee's push, which stretched the leg's bones)
WALK_STEP = 4.6        # the planted foot's travel per frame (px at 2x)
GAME_SPEED = 192.0     # the player's speed in the game: 3 tiles a second, 64 px a tile at 2x

# the idle (STANDARD 8): a breath, the chest up a pixel and the head following a frame later, and a blink on the last frame (the
# game shows it one loop in three, the rest pose otherwise). st: the chest up (the torso stretched above the waist, the shoulders
# and arms with it); hd: the head held back down that much (so it lags the chest by a frame)
IDLE = [dict(st=0, hd=0), dict(st=1, hd=1), dict(st=1, hd=0), dict(st=0, hd=0, blink=True)]
IDLE_MS = 300

# the run (6 frames at RUN_MS): per step, contact, support (the lowest, the planted knee taking the weight while the free foot
# tucks up behind under the hips), flight (both feet off the ground, the highest: the back leg pushed off and pointed, the free
# knee driven forward); then the mirror. A held lean of RUN_LEAN degrees from the hips, the head kept level. The arms pump from the
# shoulder against the legs, the elbows bent near a right angle (more on the forward swing). Legs as the walk's (x from the
# mid-hip, + behind; the foot's pose; lift); 'point' is a foot in the air with its toe pointed down. Arms per side: (the upper
# arm's swing from hanging, deg, + forward; the elbow's bend, deg). Front and back every joint is the side view's, seen from the
# front: depth shows as height (FRONT_K), bones at the front view's lengths
RUN_HALF = [
    dict(dy=1, lead=(-6.0, 'flat', 0), trail=(10.0, 'hang', 6.0), la=(-66, 46), ta=(30, 70), sway=1),    # contact
    dict(dy=3, lead=(0.0, 'flat', 0), trail=(4.0, 'hang', 9.0), la=(-20, 80), ta=(-14, 70), sway=1),      # support (lowest)
    dict(dy=0, lead=(8.5, 'point', 3.0), trail=(-6.0, 'hang', 4.0), la=(28, 72), ta=(-64, 46), sway=0),   # flight (highest)
]
# (P1 critic: the back arm's elbow open to a 46 degree bend, swung 64-66 degrees back, so its hand trails 3.5-5 px behind the
# buttock like a runner's; folded to 75 it read as a hand on the hip. The forward forearm 10 degrees lower than level, so it
# does not read as a jab; at support each arm half way along its swing, so no hand jumps more than 20 px)
RUN_MS = 85
RUN_STEP = 6.0         # the planted foot's travel per frame (contact to support)
RUN_LEAN = 10.0        # deg forward from the hips
def _run(i):
    h = RUN_HALF[i % 3]; first = i < 3
    lead, trail = ('near', 'far') if first else ('far', 'near')
    w = dict(dy=h['dy'], hinge=RUN_LEAN, pitch=-2.0, run=True)
    w[lead], w[trail] = h['lead'], h['trail']; w[lead[0] + 'h'], w[trail[0] + 'h'] = h['la'], h['ta']
    fl, ft = ('L', 'R') if first else ('R', 'L')   # front and back the screen-left leg steps with the side view's near leg
    w['g' + fl], w['g' + ft] = h['lead'], h['trail']; w['fa' + fl], w['fa' + ft] = h['la'], h['ta']
    sg = -1 if fl == 'L' else 1
    w['hip'], w['sho'] = sg * h['sway'], -sg * h['sway']
    return w
RUN = {i: _run(i) for i in range(6)}
GAITS = {'walk': WALK, 'run': RUN}
GAIT_STEP = {'walk': WALK_STEP, 'run': RUN_STEP}
FRONT_LEG = (8.6, 8.8)          # front and back: thigh, shin (the idle's)
FRONT_ARM = (11.0, 9.2, 3.0)    # front and back: upper arm, forearm, hand (the idle's)
FRONT_FLARE = 2.6               # front and back, the run: the back-swung elbow flared out this far (px) at full swing
# The axe seen from the front and from behind (owner, P1: "the animations from all angles"; PIPELINE 10.3). It is the side view's
# swing (the same 3D arms: each joint's place in the swing plane and its depth across the body), turned to face the camera: the
# swing plane is the body's centre line, so the haft is always upright on the screen and the depth along the facing shows as
# height. The body and arms at the body's scale (FRONT_K), so the hands in front of the face sit on the face; the haft beyond
# the grip at the ground's (FRONT_KT: the squares are square on the screen), so it comes down onto the square in front rather
# than the feet; the head's own breadth at the body's again, so a blade pointing at the camera foreshortens. The head turned AXE_ROLL about the haft (the blade edge on reads as a stick) and given its thickness
# (AXE_THICK: the poll to the bit), so it foreshortens as it points at the camera.
FRONT_KT = 1.0
HOE_HAFT_SHOW = 4.0   # px of lit haft between the hoe's plate and the upper fist facing S (hoe4 polish)
HOE_NECK = 2.0        # px of the hoe's neck curving over the plate's spine facing S (P1e r2: a dark cord under it read as a pendant's)
HOE_BAR_HALF = 6.0    # from behind on the wind-up the blade edge on: a bar this far either side of the haft (P1e r2)
WRAP_LEN = 5.0   # px of leather wrap at a wooden haft's butt (P1e: materials that read)
PICK_ROLL = 24.0   # (pick2 critic: rolled 40 as the axe, its bar lay across as a crescent on some frames and snapped edge on on others.
# One CONSTANT roll in every frame: at 8 edge on it read as a pole; at 24 a hook or wedge, never a crescent; 70-90 gives a T over
# the crown but a crescent across the chest on the lift)
AXE_ROLL = 40.0   # (P1 b2: 26 showed the head nearly edge on as a narrow bar, a knife; at 40 its flared bit fans out to one side)
AXE_THICK = (5.4, 0.8)   # (P1e: a step thicker, as the pick's: against the big chibi heads the head was too thin front on)
FRONT_Z = {'S': dict(haft=53.0, arm=54.0, hand=55.0), 'N': dict(haft=12.0, arm=28.0, hand=29.0)}   # the tool in front of the
# body and under the hands facing S (over the hair: it is nearer); behind everything facing N, the arms behind the neck

# the axe: grip (the near hand), the haft's direction from the grip to the head, the upper body's lean (ox), drop (dy), the bend
# at the hips (hinge, deg forward, about the pelvis) and the hips pushed back (hb), the shoulders brought forward (pro: the
# collarbones swing forward) and raised (sr), the axe's depth, the arms' depth (az: far, near), the head's pitch (deg, + toward
# the target), its own shift (hdx), the follow-through (lag: the hair's x, y and the hem's y, px), how long the frame shows (ms).
# Two hands hold the haft at the body's MIDDLE (owner, r4d: "arms are coming from both sides ... how is it being held with both
# arms"): side on, the near arm reaches in from the near shoulder and the far arm from the far one, each spanning its
# shoulder's depth (the collarbone's length), so the haft can never cross the head's silhouette (it would go through the head)
# and never sits behind the neck. The swing is one arc, back and forth (owner, r4c: "you wouldn't do a whole 360"), and the
# owner's choice for every two-handed tool is RAISE IT IN FRONT: from the ready pose, the axe held out over the stump, the arms
# lift it up the front, the hands in front of the chin and clear of the face, to the wind-up, the haft upright over the head's
# front; then it tips forward and comes DOWN the front, along the same arc, onto the stump. Every pose is a real body (owner,
# r4c: "use physics and logic with joints"): the arms are the walk's bones (upper arm 10.4, forearm 9.0, the hand 2.6 in line
# with the grip), never stretched, so with its shoulder's depth a hand reaches about 17-19 px from its shoulder in the picture;
# the far hand holds the haft a fixed 4 px nearer the butt; the feet stay planted on the same spots; the legs only straighten
# to their length. At the hit (hit) the arms are near straight (the elbows open 140 degrees or more), the hands pushed down and
# forward, the haft carrying on from the arms' line into the stump's top, the body bent at the hips with the hips pushed back.
AXE_FEET = {'near': (-5.0, 0), 'far': (4.4, 0)}   # each foot's place from its hip, the same in every frame (planted)
AXE_FK = -4.0     # the far hand's place along the haft from the near hand's grip (toward the butt)
AXE = [dict(key='0', g=(37.0, 89.0), d=(-0.97, 0.24), ox=0.0, dy=1, z=47, az=(13, 47), fhz=13.5, pitch=6, ms=100),
            # 0 ready: knees soft, both hands at the waist, the axe held out in front, its head resting just over the stump's
            # top, the eyes on it
       dict(key='1', g=(33.0, 74.0), d=(-0.6157, -0.788), ox=0.5, dy=2, pro=3.0, z=47, az=(13, 47), fhz=13.5, pitch=6, ms=110),
            # 1 lift: the arms raise it up the front, the hands at the chin and in front of it, the haft rising, the knees
            # straightening, the eyes still on the stump
       dict(key='2', g=(32.0, 57.0), d=(0.0698, -0.9976), ox=0.0, dy=0, st=1, sr=1.0, hinge=-8.0, pro=8.0, z=47, az=(13, 47), fhz=13.5, pitch=-10, held=True, ms=160),
            # 2 wind-up, held: the haft upright over the head's front, both hands on it in front of the face, leant back a little,
            # loaded
       dict(key='3', g=(28.0, 62.0), d=(0.139, -0.990), ox=0.0, dy=0, st=1, hinge=-2.0, pro=8.0, z=47, az=(13, 47), fhz=13.5, pitch=0, hdx=1, ms=60),
            # 3 the lead: the hands start down the front, 4 px forward and 5 down, while the haft tips BACK 8 degrees (P1
            # rollout note), so the head trails and whips through; the body coming forward over the hips, the head held back
            # a pixel and level (so the tipped-back axe head keeps 2 px clear of the hair)
       dict(key='4', g=(30.0, 84.0), d=(-1.0, 0.0), ox=-2.0, dy=1, pro=5.0, z=47, az=(13, 47), fhz=13.5, pitch=8, lag=(1, -1, 0), smear=True, ms=50),
            # 4 the strike: past level, fast, drawn with the smear of the head's arc round the shoulders
       dict(key='5', g=(32.87, 90.24), d=(-0.8290, 0.5592), ox=0.0, dy=2, hinge=16.0, hb=4.5, pro={'near': 0.0, 'far': -3.5}, z=47, az=(13, 47), fhz=13.5,
            pitch=18, sink=True, lag=(-1, 1, 1), chips=1, held=True, hit=True, ms=150),
            # 5 impact, held (the hit): arms near straight, the hands pushed down and forward, the haft in their line into the
            # stump's top, bent at the hips, chips off the top
       dict(key='6', g=(32.87, 90.24), d=(-0.8290, 0.5592), ox=0.0, dy=3, hinge=16.0, hb=4.5, pro={'near': 0.0, 'far': -3.5}, z=47, az=(13, 47), fhz=13.5,
            pitch=18, sink=True, lag=(-1, 1, 1), chips=2, ms=90),
            # 6 settle: the body sinks 1 px more into the knees and stops; the hair and the shirt's hem still moving down
       dict(key='7', g=(35.0, 86.0), d=(-0.93, 0.37), ox=-1.6, dy=2, z=47, az=(13, 47), fhz=13.5, pitch=4, ms=120)]
            # 7 recover: pulled up out of the cut, rising back into the ready pose; the hair and hem settled
# Facing S and N (P1 b2 critic, 5/10: "from behind it's a person standing still with a nub on the crown"; facing S "praying
# hands with a stick through the face"): the BODY shows the swing, the hands and haft still on the centre line. Each frame
# changed for a facing is the swing's 3D pose solved again (the same bones, the rig check's), turned to the camera:
#   fk     the hands' spacing on the haft: front and back the fists sit 7.5 px apart on the lift, wind-up and tip, so the wood
#          shows between them (they slide together, 4 px, for the strike, as hands do on a chop)
#   butt   the haft's end past the upper hand: its end shows below the lower fist
#   aim    each elbow swung about the line from its shoulder to its hand toward a point (out from the middle, height): as far
#          out as the bones allow. The chibi's forearm (11.6 px with the hand) is shorter than the shoulders' half width
#          (13.6 px his, 11.2 hers), so with both hands on the centre line in front of the chin the elbows can come out to about
#          9 px from the middle, no further
#   sr     the shoulders raised (front and back the torso's top rises with them); fst a front-only stretch (+1 on the lift and
#          wind-up from behind)
#   hs     the axe head drawn larger as it comes toward the camera (S, the lift)
#   d      from behind the wind-up and tip lean the haft forward (35 and 27 degrees): seen from behind only its height shows,
#          and it lifts the head clear of the crown (the hands rise behind the head as side on)
#   hinge  the hit's bend at the hips, deeper front and back: facing S with the arms straight it reaches about 19 px past the
#          soles (side on's bend reached 9); facing N the squash, the head and shoulders dropping 3 px more
def _front_axe():
    F = {}
    for fac in 'SN':
        for i in range(8): F[(fac, i)] = dict(fk=-7.5 if i in (1, 2, 3) else -4.0, butt=-12.0)
    F[('S', 1)].update(hs=1.6, hd=(0.0698, -0.9976), hfs=0.5)
    for i, g in ((0, (37.0, 86.0)), (7, (35.0, 83.0))): F[('S', i)].update(g=g)
    # (b3: the haft tipped back 12 degrees, which facing S lifts the head over the hair, clear of the eyes; the fists on the
    # lower face, under the nose)
    F[('S', 2)].update(g=(38.0, 59.5), d=(0.2079, -0.9781), aim={'near': (10.0, 62.0), 'far': (10.0, 74.0)}, sr=2.0, pro=1.0)
    # (b3 critic: on the lead the blade reached the right brow; the hands drop 3 px and the haft tips back 8 degrees more,
    # to 20, so the head stays level with the wind-up's, and the face drops 1 px, the eyes on the stump)
    F[('S', 3)].update(g=(34.0, 62.5), d=(0.3420, -0.9397), aim={'near': (10.0, 65.0), 'far': (10.0, 77.0)}, sr=1.0, pro=1.0, fst=-1)
    for i in (5, 6): F[('S', i)].update(g=(31.0, 100.0), hinge=32.0, hb=3.0)
    for i in (0, 7): F[('N', i)].update(aim={'near': (14.0, 86.0), 'far': (14.0, 86.0)})
    F[('N', 1)].update(sr=2.0, fst=1, aim={'near': (14.0, 74.0), 'far': (14.0, 76.0)})
    F[('N', 2)].update(g=(39.5, 58.5), d=(-0.574, -0.819), aim={'near': (14.0, 66.0), 'far': (14.0, 70.0)}, sr=2.0, fst=1, pro=1.0)
    F[('N', 3)].update(g=(36.5, 63.0), d=(-0.454, -0.891), aim={'near': (14.0, 69.0), 'far': (14.0, 73.0)}, sr=2.0, pro=1.0)
    F[('N', 4)].update(fst=-1)
    for i in (5, 6): F[('N', i)].update(g=(37.0, 101.0), hinge=36.0, hb=4.5, armside=False)
    return F
AXE_FACING = _front_axe()
PICK_FACING = {   # (facing, frame): the pick's own changes on the axe's swing (its head differs: a bar, its point long):
    # dg moves the grip (px), the rest as AXE_FACING's
    ('E', 3): dict(dg=(-2.5, 1.5)),   # (on the lead facing E its bar touched his swept fringe: the hands further forward and down)
    ('S', 2): dict(hs=1.4),   # (the wind-up facing S: the head over the crown larger, nearer the camera, so the edge-on bar
    # still changes her outline from the ready pose: pick2)
    ('N', 1): dict(dg=(0.0, 9.0)),    # (pick2 critic: on the lift from behind its edge-on head poked over the crown as a topknot: the
    # hands 9 px lower keep it behind the head till the wind-up raises it clear)
    # (pick2b critic) the ready and recover facing S: the head hung along the right shin and curled under the foot (a hooked
    # stick, a scythe): the hands lower, the haft steeper and the head drawn smaller (a farther, edge-on thing), so it rests
    # on the rock's top with 2+ px of background between it and the shins and shoes
    ('S', 0): dict(d=(-0.6, 0.8), dg=(0.0, 7.0), hs=0.7), ('S', 7): dict(d=(-0.6, 0.8), dg=(0.0, 10.0), hs=0.7),
    ('S', 4): dict(hs=0.7),   # (the strike's 50 ms: a hooked blade beside the shins, a flash of sickle: compact)
    ('N', 3): dict(dg=(0.5, -1.0), hs=1.3),   # (the lead from behind: a grey nub on the crown, a topknot: lifted 3 px, a stub of haft under it)
    ('N', 2): dict(hinge=-12.0, dg=(2.0, 0.5), hs=1.3),   # (the body carries it from behind: a bigger lean back on the wind-up ...)
    ('N', 5): dict(dy=4, dg=(0.0, 2.0)),          # (... and more squash on the hit: the body-only check sat at 123-143, too near its floor)
}
# the hoe (PIPELINE 10.4): a shorter lift (the blade over the brow, not the crown's top), the blade biting the soil on the
# next square 3 px deep and dragging back a little, clods flying; the far hand further down the long haft
HOE_DRAG = (38.5, 97.0)   # the drag's grip: 5 px back of the bite's along the soil (and 1 px up with the body: hoe3)
HOE = [dict(key='0', g=(37.0, 90.0), d=(-0.78, 0.62), ox=0.0, dy=1, z=47, az=(13, 47), fhz=13.5, pitch=8, fk=-5.0, ms=90),
       dict(key='1', g=(34.0, 80.0), d=(-0.70, -0.71), ox=0.5, dy=2, pro=3.0, z=47, az=(13, 47), fhz=13.5, pitch=6, fk=-5.0, ms=110),
       # (hoe2 critic: it lifted as far as the axe: a hoe's lift is short, the blade at or under the crown, the haft 41 degrees
       # forward of upright, so the lift turns 20+ degrees less than the axe's; the lead tips it back 10)
       dict(key='2', g=(31.0, 68.0), d=(-0.66, -0.75), ox=0.0, dy=0, st=1, sr=1.0, hinge=-4.0, pro=7.0, z=47, az=(13, 47), fhz=13.5, pitch=-4,
            fk=-4.0, held=True, ms=120),
       dict(key='3', g=(28.5, 72.0), d=(-0.525, -0.851), ox=0.0, dy=0, st=1, hinge=-1.0, pro=6.0, z=47, az=(13, 47), fhz=13.5, pitch=0, hdx=1,
            fk=-4.0, ms=60),
       dict(key='4', g=(31.0, 87.0), d=(-0.88, 0.475), ox=-2.0, dy=1, pro=5.0, z=47, az=(13, 47), fhz=13.5, pitch=8, lag=(1, -1, 0), fk=-5.0,
            smear=True, ms=50),
       dict(key='5', g=(33.3, 100.1), d=(-0.78, 0.626), ox=0.0, dy=5, hinge=21.0, hb=3.0, pro={'near': 0.0, 'far': -3.5}, z=47, az=(13, 47),
            fhz=13.5, pitch=16, sink=True, lag=(-1, 1, 1), chips=1, held=True, hit=True, fk=-5.0, ms=140),
       # (hoe2 critic: the drag was the bite with the clods moved 1.4 px): the blade pulled back 5 px along the soil toward the
       # feet, out of the cut and in view on the soil, the hips back, the elbows bent, a dark furrow left behind it
       dict(key='6', g=(HOE_DRAG[0], HOE_DRAG[1]), d=(-0.785, 0.62), ox=0.0, dy=4, hinge=18.0, hb=5.5, pro={'near': -1.0, 'far': -4.5}, z=47, az=(13, 47),
            fhz=13.5, pitch=10, lag=(-1, 1, 1), chips=2, furrow=True, fk=-5.0, ms=110)]
HOE_NAMES = ['ready', 'lift', 'wind-up (held)', 'lead', 'strike (smear)', 'bite (hit, held)', 'drag back']
def _front_hoe():
    F = {}
    for fac in 'SN':
        for i in range(len(HOE)): F[(fac, i)] = dict(fk=-7.5 if i in (1, 2, 3) else -5.0, butt=-12.0)
    for i in (5, 6): F[('S', i)].update(hinge=22.0, hb=3.0); F[('N', i)].update(hinge=22.0, hb=3.0, armside=False)
    F[('N', 5)].update(hinge=46.0, dy=6, hb=6.0, g=(31.0, 107.0), sway=3.5, drop={'near': 1.5})
    # (hoe4 critic: from behind the tool can't show, so the BODY must change the outline, no exemption) the ready swayed to
    # the left with the elbows out at the sides; the wind-up leant back toward the camera, the head tipped back, the
    # shoulders up and the upper body swayed to the right, the right shoulder up; the bite a deep bend, the head dropped into
    # the shoulders, the hips back, swayed left; the drag's elbows flared past the waist. (The legs split apart broke the
    # planted feet and the hips' bones: the feet stay planted)
    F[('N', 0)].update(aim={'near': (20.0, 92.0), 'far': (20.0, 92.0)}, armside=True, sway=3.0)
    # (hoe3, the critic: S and N were the axe's chop with the hoe's head on. Each is its own hoe key pose, its lift 20+ degrees
    # less than the axe's in that facing (hoe-lift, every facing).) Facing S the hoe comes up toward the camera, not over the
    # head: the hands rise to the waist and the blade to the top of the chest, under the chin, the haft between them, the
    # shoulders up and leaning back (over the crown it was a T, over the face a mask): no higher than the brow
    F[('S', 1)].update(g=(35.0, 86.0), d=(-0.80, -0.10))
    # (tried and dropped: over the right shoulder the haft hid behind the arm and the blade by the cheek read as a phone; drawn
    # larger, the plate under the chin read as a tablet held up)
    # (hoe4 critic, option 2: tipped toward the soil, centred, under the chin) the arms UNCROSSED (crossed forearms said "hugging
    # a box"): the fists 7.5 px apart with wood between, the upper at the sternum and the lower at the navel, the elbows swung
    # out; the haft tipped about 35 degrees toward the camera, so wood shows above the upper fist and the butt below the
    # lower; the body leant back, the shoulders up, the head tipped down with the eyes on the soil
    F[('S', 2)].update(g=(34.5, 85.0), d=(-0.574, -0.819), sr=2.0, hinge=-4.0, pitch=6, plate='up', aim={'near': (18.0, 76.0), 'far': (18.0, 98.0)})
    F[('S', 3)].update(g=(32.5, 88.0), d=(-0.50, -0.866), sr=1.0, hinge=2.0, pitch=6, plate='up', aim={'near': (16.0, 82.0), 'far': (18.0, 100.0)})
    for i in (5, 6): F[('S', i)].update(plate='down')   # (the bite and the drag: the same wide, thin blade, not an upright plate)
    # from behind the haft held forward, near level, so the blade stays hidden behind the head (over the crown it was a
    # topknot), the hands at the chest, the shoulders raised and the elbows out as far as the bones allow (the chibi's head is
    # wider than the elbows can reach with both hands on a centred haft: about 11 px from the middle, the head 16)
    F[('N', 1)].update(g=(35.0, 84.0), d=(-0.92, 0.38))
    F[('N', 2)].update(g=(40.0, 62.0), d=(-0.99, -0.12), sr=3.0, fst=0, hinge=-12.0, pitch=-14, sway=-4.0, drop={'far': -2.0},
                       aim={'near': (26.0, 74.0), 'far': (26.0, 76.0)})
    F[('N', 3)].update(g=(37.0, 65.0), d=(-0.97, -0.22), sr=2.0, aim={'near': (26.0, 75.0), 'far': (26.0, 77.0)})
    for i in (2, 3): F[('N', i)]['plate'] = 'edge'   # (P1e r2 critic: the haft 3-4 px over the crown, the blade on it edge on: a T)
    # the drag (6) carried by the body in every facing: the hips back (a deeper hinge), the head and shoulders up 2 px, the
    # elbows out; facing S the blade comes 4+ px up the screen toward the feet, leaving the furrow; from behind the pull comes
    # back through the body, the shoulders and elbows, the clods flicked out past the hips
    F[('S', 6)].update(g=(41.5, 96.5), dy=3, hinge=24.0, aim={'near': (13.0, 84.0), 'far': (13.0, 86.0)})
    F[('N', 6)].update(dy=3, hinge=24.0, sr=1.0, sway=2.0, aim={'near': (18.0, 96.0), 'far': (18.0, 96.0)})
    for i in range(len(HOE)): F[('N', i)]['legs'] = {'near': {'spread': 2.0}, 'far': {'spread': 2.0}}   # (hoe4 polish: a stance planted
    # apart from frame 0, so from behind the legs have a shape and the feet never slide at the bite)
    return F
HOE_FACING = _front_hoe()
# the rod (P1d): two hands on the grip, the far one 6 px down it; the cast overhead and forward (the midline kept, as the axe's)
ROD_CAST_FLEX = -12.0   # the cast's whip: the rod's top third lagging behind the sweep (P1e polish)
ROD = [dict(key='0', g=(38.0, 88.0), d=(-0.62, -0.785), ox=0.0, dy=0, z=47, az=(13, 47), fhz=13.5, pitch=4, fk=-6.0, ms=200),
           # ready: the rod up in front, both hands at the waist
       dict(key='1', g=(34.0, 78.0), d=(-0.45, -0.893), ox=0.5, dy=1, pro=3.0, z=47, az=(13, 47), fhz=13.5, pitch=2, fk=-6.0, ms=120),
           # power 1: raised up the front, near upright
       dict(key='2', g=(33.0, 66.0), d=(0.04, -0.999), ox=0.0, dy=0, sr=1.0, hinge=-4.0, pro=6.0, z=47, az=(13, 47), fhz=13.5, pitch=-4,
            fk=-6.0, ms=120),
           # power 2: the hands up before the face, leaning back
       dict(key='3', g=(32.0, 59.0), d=(0.10, -0.995), ox=0.0, dy=0, st=1, sr=1.0, hinge=-8.0, pro=8.0, z=47, az=(13, 47), fhz=13.5, pitch=-10,
            fk=-6.0, held=True, ms=140),
           # power 3, full (held while the bar fills): loaded as the axe's wind-up, the rod tipped a little back
       dict(key='4', g=(33.5, 80.0), d=(-0.75, -0.66), ox=-2.0, dy=1, hinge=6.0, pro=5.0, z=47, az=(13, 47), fhz=13.5, pitch=6, lag=(1, -1, 0),
            fk=-6.0, smear=True, flex=ROD_CAST_FLEX, ms=70),
           # cast: whipped forward over the head, with the smear
       dict(key='5', g=(36.0, 84.0), d=(-0.78, -0.63), ox=-1.0, dy=2, hinge=10.0, hb=3.0, pro=4.0, z=47, az=(13, 47), fhz=13.5, pitch=10,
            lag=(-1, 1, 1), fk=-6.0, held=True, flex=10.0, ms=160),   # (flex: its top third whips 10 degrees, rod3 critic)
           # the release: pointed out forward and up a little; the line leaves from the tip, forward and low
       dict(key='6', g=(37.0, 90.0), d=(-0.90, 0.30), ox=0.0, dy=1, hinge=4.0, z=47, az=(13, 47), fhz=13.5, pitch=8, fk=-6.0, held=True, ms=400),
           # wait: the rod out, its tip low
       dict(key='7', g=(40.0, 91.0), d=(-0.80, 0.60), ox=2.0, dy=1, hinge=-4.0, z=47, az=(13, 47), fhz=13.5, pitch=4, fk=-6.0, flex=10.0, ms=110),
           # (the bite tugs the tip down and he leans back against it, P1d rod2)
           # bite: the tip dipped, the arms pulled
       dict(key='8', g=(39.0, 84.0), d=(-0.70, -0.714), ox=1.5, dy=0, hinge=-4.0, z=47, az=(13, 47), fhz=13.5, pitch=-2, fk=-6.0, crank=2.5, ms=90)]
           # (the reel: the upper hand on the reel's crank, turning it against the bite's frame, P1d rod2)
           # reel: the rod raised, leaning back
ROD_NAMES = ['ready', 'power 1', 'power 2', 'power 3 (held)', 'cast (smear)', 'release (line out)', 'wait (held)', 'bite', 'reel']
def _front_rod():
    F = {}
    for fac in 'SN':
        for i in range(len(ROD)): F[(fac, i)] = dict(fk=-7.5 if i in (1, 2, 3) else -6.0, butt=-12.0)
    # from behind the power frames raise the rod high and near upright over the crown, so it shows (as the axe's wind-up)
    F[('N', 2)].update(g=(37.0, 60.0), d=(-0.25, -0.968), sr=2.0, fst=1, aim={'near': (14.0, 66.0), 'far': (14.0, 70.0)})
    F[('N', 3)].update(g=(37.0, 57.0), d=(-0.30, -0.954), sr=2.0, fst=1, aim={'near': (14.0, 64.0), 'far': (14.0, 68.0)})
    # the body carries the cast from the front and behind (the body-only check): drawn back the upper body turns to the right
    # (the screen's left facing S, its right facing N), the right shoulder up; on the cast it swings through to the left, the
    # right shoulder let down, the hips following the other way
    for fac, sg in (('S', 1.0), ('N', -1.0)):
        F[(fac, 2)].update(sway=-1.5 * sg, hipx=int(sg), st=0, fst=0)   # (turned, not stretched: both made the spine too long)
        F[(fac, 3)].update(sway=-3.0 * sg, hipx=int(sg), drop={'far': -1.0}, st=0, fst=0)
        F[(fac, 4)].update(sway=1.0 * sg)
        F[(fac, 5)].update(sway=3.0 * sg, hipx=-2 * int(sg), drop={'far': 1.5})
        F[(fac, 6)].update(sway=1.0 * sg)
    # (P1d rod2, the coordinator: front and back the midline is broken for the rod, as a real cast goes over the dominant
    # shoulder. Both hands stay together on the grip at the butt, by the body's right side; the rod rises from it past the
    # right side of the head on the back-cast, whips forward on the cast, and points out and forward to the right on the
    # wait, bite and reel. On the centre line it hid behind the body or split the face)
    for fac in 'SN':
        for i, lz in enumerate(ROD_LZ): F[(fac, i)].update(gz=ROD_GZ[i], lz=lz)
        for i, g in ((1, (35.0, 82.0)), (2, (34.0, 77.0)), (3, (33.0, 75.0))): F[(fac, i)].update(g=g)
        F[(fac, 8)].update(crank=0.0)   # (front and back the reel is under the rod, out of sight: the crank turn shows side on)
        F[(fac, 7)].update(g=(42.0, 90.0))   # (the bite's grip 2 px nearer the body, so the left hand reaches it at the right side)
    # (rod3 critic) the rod clear of the head in every front and back frame (rod-head: from behind it rose out of the crown, an
    # antenna) and its full length on the screen (rod-size: stubs and stretches of 25-30%); one hand high and one low with
    # the elbows out (the left forearm straight across the chest read as folded arms): the right hand above the left (fk
    # +6-7), the grip 4.5-5.5 px to the right; each frame its own screen angle, the lean (lz) fitted to it
    for k, v in ROD_FRONT.items(): F[k].update(v)
    F[('E', 2)] = dict(g=(32.0, 66.0))   # (facing E on power 2 the thicker rod came within 1 px of his face: the hands 1 px forward)
    return F
ROD_GZ = (-4.5, -4.5, -3.5, -3.0, -4.5, -4.5, -4.5, -3.0, -4.5)   # front and back, the grip's depth per frame: at the body's right side (the left hand reaches no further across)
ROD_LZ = (-0.55, -0.70, -0.95, -1.0, -0.45, -0.80, -0.65, -0.70, -0.60)   # its lean out to the right along its length, per frame (on the
# back-cast enough to clear the side of the head)
ROD_FREE = (50.0, 90.0, 15.0)   # the left hand off the rod on the back-cast, let down at its side (W's x, y and the depth across)
ROD_BACKCAST = (2, 3)
AN_ = {'far': (20.0, 80.0), 'near': (14.0, 84.0)}   # (from behind the right elbow out past the back's edge, the left reaching across)
ROD_FRONT = {   # (facing, frame): the rod4 front and back poses (rod4 critic): the RIGHT hand on the grip at the right hip about 10 px
    # off centre, the LEFT low on the butt toward the middle, below the belt (hswap); the back-cast (2-3) raised in the right
    # hand alone, upright BESIDE the head with its tip over the crown, the left let down at its side (`free`: held in both
    # hands at one shoulder, tipped back behind the head, the left forearm crossed the chest to a hand at the chin and only
    # the tip showed, a stick out of the crown, rod4 cold read); each frame's lean fitted to its screen angle (degrees from
    # straight up toward the right, in the comments). From behind the release (5) low and nearly level, the wait (6) at 45,
    # the bite (7) pulled down to the water and bent, the reel (8) raised high at the right shoulder (rod3 critic: N5 and N8
    # one silhouette, N7's dip too small)
    ('S', 0): dict(hswap=True, d=(-0.25, -0.97), g=(40.0, 84.0), gz=-8.5, fk=-6.0, lz=-0.7),         # 45: ready, up and out at the hip
    ('S', 1): dict(hswap=True, d=(-0.2, -0.98), g=(36.0, 80.0), gz=-11.0, fk=-6.0, lz=-0.6),         # 38: power 1, rising
    ('S', 2): dict(hswap=True, d=(0.15, -0.989), g=(34.0, 64.0), gz=-23.0, fk=-4.0, lz=-0.16, free=ROD_FREE),   # 8: raised beside the head
    ('S', 3): dict(hswap=True, d=(0.2, -0.98), g=(33.0, 63.0), gz=-24.0, fk=-4.0, lz=-0.12, free=ROD_FREE),     # 6: loaded, its tip over the crown
    ('S', 4): dict(hswap=True, d=(-0.5, -0.866), g=(33.0, 80.0), gz=-10.0, fk=-6.0, lz=-1.0, flex=ROD_CAST_FLEX),   # 70: the cast past the right shoulder
    ('S', 5): dict(hswap=True, d=(-0.927, -0.375), g=(35.0, 90.0), gz=-11.0, fk=-6.0, lz=-1.0),       # 122: the release, down and out
    # toward the float, above the wait (P1e polish: level across the waist it read as a bar)
    ('S', 6): dict(hswap=True, d=(-0.9, 0.3), g=(37.0, 92.0), gz=-10.0, fk=-6.0, lz=-0.85),           # 145: the wait, down to the water
    ('S', 7): dict(hswap=True, d=(-0.8, 0.6), g=(40.0, 92.0), gz=-10.0, fk=-6.0, lz=-0.8, flex=18.0),   # 150: the bite, dipped further
    ('S', 8): dict(hswap=True, d=(-0.35, -0.937), g=(41.0, 83.0), gz=-8.0, fk=-5.0, lz=-0.7),         # 50: the reel, raised
    ('N', 0): dict(hswap=True, aim=AN_, d=(-0.62, -0.785), g=(38.0, 90.0), gz=-10.0, fk=-6.0, lz=-1.4),          # 45
    ('N', 1): dict(hswap=True, aim=AN_, d=(-0.45, -0.893), g=(36.0, 84.0), gz=-13.0, fk=-5.0, lz=-1.3),          # 44: rising toward the shoulder
    ('N', 2): dict(hswap=True, d=(0.08, -0.997), g=(34.0, 64.0), gz=-24.5, fk=-4.0, lz=-0.18, free=ROD_FREE),   # 11
    ('N', 3): dict(hswap=True, d=(0.05, -0.999), g=(33.0, 63.0), gz=-24.0, fk=-4.0, lz=-0.12, free=ROD_FREE),   # 7
    ('N', 4): dict(hswap=True, aim=AN_, d=(-0.985, 0.174), g=(33.0, 85.0), gz=-10.0, fk=-6.0, lz=-1.4, flex=ROD_CAST_FLEX),          # 60: the cast (at a lean
    # of 2.6 its butt reached across his back to the left shoulder, a pole under the smear)
    ('N', 5): dict(hswap=True, aim=AN_, d=(-0.899, 0.438), hinge=8.0, g=(35.0, 88.0), gz=-7.0, fk=-5.0, lz=-1.0),   # 70: the release, low
    ('N', 6): dict(hswap=True, aim=AN_, d=(-0.9, -0.436), g=(37.0, 92.0), gz=-10.0, fk=-6.0, lz=-1.45),          # 47: the wait
    ('N', 7): dict(hswap=True, aim=AN_, d=(-0.743, 0.669), hinge=-6.0, g=(40.0, 92.0), gz=-6.0, fk=-5.0, lz=-1.2, flex=25.0),   # 95: the bite, down to the water
    ('N', 8): dict(hswap=True, aim={'far': (20.0, 80.0)}, d=(-0.5, -0.866), hinge=-4.0, g=(36.0, 78.0), gz=-20.0, fk=-3.0, lz=-0.7,
                   free=(44.0, 86.0, -3.0)),   # 28: the reel, raised at the right shoulder; the left hand at the reel in front, hidden
}
ROD_FACING = _front_rod()
SWING_FRAMES = {'axe': AXE, 'pick': AXE, 'hoe': HOE, 'rod': ROD}
def axe_frame(fac, i):
    frames = SWING_FRAMES[HEAD[0]]; facing = {'hoe': HOE_FACING, 'rod': ROD_FACING}.get(HEAD[0], AXE_FACING)
    o = facing.get((fac, i)); t = dict(frames[i], **o) if o else frames[i]
    if HEAD[0] == 'pick' and (fac, i) in PICK_FACING:
        o2 = dict(PICK_FACING[fac, i]); dx, dy = o2.pop('dg', (0.0, 0.0)); t = dict(t, g=(t['g'][0] + dx, t['g'][1] + dy), **o2)
    return t
AXE_NAMES = ['ready', 'lift', 'wind-up (held)', 'tip', 'strike (smear)', 'impact (hit, held)', 'settle', 'recover']   # for the judge sheets
SWING_NAMES = {'axe': AXE_NAMES, 'pick': AXE_NAMES, 'hoe': HOE_NAMES, 'rod': ROD_NAMES}
AXE_LEN = 26.0   # grip to the haft's end at the head (the axe's and the pick's; TL() the tool's now)
def TL(): return TOOL_HEADS[HEAD[0]].get('len', AXE_LEN)
TARGET_TOP = (16.0, 107.5, 8.0, 3.5)   # the stump's top on the next square (W's coordinates): its middle (x, y) and half width,
                                       # half depth on the screen; the blade sinks through it on a hit (stump() draws it)

# ---------------------------------------------------------------- the rig (owner, r4c: physics and logic with joints)
ARM_L = (10.4, 9.0, 2.6)   # side on: upper arm, forearm, hand (the walk's arms; the axe's are the same)
JUMP_MAX = 24.0            # px a joint may move between two frames (about an arm's reach), unless the frame after is a smear

def axe_pose(t):
    """the axe's grip and direction in a frame (W's coordinates)"""
    gx, gy = t['g']
    if t.get('rel'): gx, gy = gx + int(round(t['ox'])) + t.get('hdx', 0), gy + t['dy'] - t.get('st', 0)
    return (gx, gy), t['d']

def axe_head_c(g, d):
    """the middle of the axe's head for a grip and direction"""
    ux, uy = d; nx, ny = uy, -ux; tx, ty = g[0] + TL() * ux, g[1] + TL() * uy; hu, hv = TOOL_HEADS[HEAD[0]]['hc']
    return tx + hu * ux + hv * nx, ty + hu * uy + hv * ny

class Fig:
    def __init__(s, body, fac, frame, outfit, hair):
        s.body, s.fac, s.frame, s.o, s.hair, s.oname = body, fac, frame, OUTFITS[outfit], hair, outfit
        s.mir = fac == 'E'; s.side = fac in ('W', 'E')
        s.parts, s.stamps, s.casts = [], [], []
        s.dy = 0; s.ox = 0.0; s.st = 0; s.pitch = 0.0   # ox: the upper body's lean, + backward, - forward (W's coordinates)
        s.hdx = 0                                         # the head's own shift over the shoulders (whole px; - forward)
        s.hinge = 0.0                                     # the upper body's bend at the hips (deg, + forward), about the pelvis
        s.hb = 0.0                                        # the hips pushed back (px, W's coordinates), the feet planted
        s.lag = (0, 0, 0)                                 # follow-through: the hair's offset from the head (x, y) and the hem's (y), px
        s.rig = dict(J={}, contact={}, abd={}, grip={}, depth={}, smear=False, held=False, hit=False)   # the joints (side on in W's coordinates)
        s.smear = None                                    # the axe head's smear (points, W's coordinates), drawn behind
        s.chips = None                                    # wood chips off the target at the hit (W's coordinates), drawn over
        s.slit = None                                     # a sunk blade's entry into the target (a mask), drawn dark on empty pixels
        s.lip = None                                      # the hoe's furrow's lit lip (a mask), the soil it turned up, on empty pixels
        s.hdy = 0                                         # the head held back a pixel (the idle's breath reaches it a frame later)
        s.blink = False                                   # the eyes shut (the idle's and sit's blink)
        s.anchor = {}                                     # the face's points as drawn (the eyes, the mouth), for the game's face items
    def TW(s, x, y):
        """a point on the torso (W's design coordinates) placed: the lean (ox), the stretch, then the bend at the hips (hinge)"""
        x1, y1 = x + s.ox + s.hb, s.TY(y)   # the hips pushed back carry the upper body with them
        if not s.hinge: return x1, y1
        a = math.radians(s.hinge); px, py = 49.6 + s.hb, HIP_Y + s.dy; rx, ry = x1 - px, y1 - py
        return px + rx * math.cos(a) + ry * math.sin(a), py - rx * math.sin(a) + ry * math.cos(a)
    def T(s, x, y):
        x1, y1 = s.TW(x, y); return s.X(x1), y1
    @property
    def dh(s):
        """the head carried by the bend at the hips (whole px)"""
        if not s.hinge and not s.hb: return (0, 0)
        x1, y1 = s.TW(*PIV); return int(round(x1 - PIV[0] - s.ox)), int(round(y1 - PIV[1] - (s.dy - s.st)))
    @property
    def PYl(s):
        """each pixel's height on the torso before the bend at the hips (the hem's and belt's rules follow the cloth)"""
        if not s.hinge: return PY
        a = math.radians(s.hinge); px, py = 49.6 + s.hb, HIP_Y + s.dy; xw = (W - PX) if s.mir else PX
        return py + (xw - px) * math.sin(a) + (PY - py) * math.cos(a)
    @property
    def hox(s): return int(round(s.ox)) + s.hdx + s.dh[0]   # the head moves in whole pixels only
    @property
    def hy(s): return s.dy - s.st + s.dh[1] + s.hdy
    def X(s, x): return W - x if s.mir else x
    def XU(s, x): return s.X(x + s.ox)
    def TY(s, y): return y + s.dy - s.st * float(np.clip((92.0 - y) / 17.4, 0, 1))   # the torso stretches above the waist
    def P(s, pts, dy=0): return [(s.X(x + s.ox), y + dy) for x, y in pts]
    def PT(s, pts): return [s.T(x, y) for x, y in pts]
    def rot(s, x, y):
        if not s.pitch: return x, y
        a = -math.radians(s.pitch); rx, ry = x - PIV[0], y - PIV[1]
        return PIV[0] + rx * math.cos(a) - ry * math.sin(a), PIV[1] + rx * math.sin(a) + ry * math.cos(a)
    def hpt(s, x, y):
        x2, y2 = s.rot(x, y); return s.X(x2 + s.hox), y2 + s.hy
    def HP(s, pts): return [s.hpt(x, y) for x, y in pts]
    def hstamp(s, x, y, rows, tag=None, at=None):
        """a face stamp at W's design position (x, y), carried by the head's offset and pitch in whole pixels. tag: record a
        point of it as a face anchor (at: the point in the stamp's own pixels, its middle by default)"""
        w, h = len(rows[0]), len(rows); cx, cy = x + w / 2.0, y + h / 2.0
        x2, y2 = s.rot(cx, cy); ddx, ddy = int(round(x2 - cx)), int(round(y2 - cy))
        xx = x + ddx + s.hox
        if s.mir: xx = W - xx - w
        s.stamps.append(('tok', xx, y + ddy + s.hy, rows, s.mir))
        if tag:
            ax, ay = at if at else (w / 2.0, h / 2.0)
            s.anchor[tag] = (xx + (w - ax if s.mir else ax), y + ddy + s.hy + ay)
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

def arm_part(F, which, S0, E0, W0, hc, z, sh, hz=None, hand=(2.6, 3.0, 2.9, 3.4), abias=0.0, fist=False):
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
    # a fist on a tool held in front (facing S): outlined against its own forearm too, so two stacked fists read as two hands
    # round the haft, not one lump with the forearms (P1 b2 critic)
    ph.nocontour = () if fist else ('arm_' + which,)
    pa.limb = ph.limb = which; pa.bones = ph.bones = [S0, E0, W0, hc]   # for the arm check

def arm_ik(S0, T, L1, L2, z=0.0, bend=-1):
    """the elbow between shoulder S0 and hand T (W's coordinates) on two fixed bones, never stretched. An arm turned out to the
    side (z: the elbow's depth, px) is seen foreshortened, both bones by the same depth. bend -1: the elbow flexes the right way
    in the picture's plane (the forearm folds to the front of the upper arm); out of reach the bones would stretch, which the
    rig check fails"""
    import game2x as G
    l1, l2 = math.sqrt(max(0.0, L1 * L1 - z * z)), math.sqrt(max(0.0, L2 * L2 - z * z))
    return G.two_bone(S0, T, l1, l2, bend)

def clav_len(body):
    """the collarbone's true length (the front view's neck to shoulder): side on, how far each shoulder sits from the body's middle"""
    return math.hypot(DIM[body]['arm_x'] - 1.8, 0.4)

def arm_ik3(S0, zs, T, zt, L1, L2, flare=0.0, bend=-1):
    """the elbow for an arm whose shoulder and hand lie at different depths (zs, zt: px toward the viewer, 0 the body's middle).
    The elbow's depth is on the straight line between them, pushed out from the middle by `flare`; each bone is seen
    foreshortened by its own depth, never stretched (out of reach the rig check fails). Returns the elbow (the picture's plane,
    W's coordinates) and its depth"""
    import game2x as G
    sg = 1.0 if zs >= 0 else -1.0
    ze = zs + (zt - zs) * L1 / (L1 + L2) + sg * flare
    l1 = math.sqrt(max(0.0, L1 * L1 - (ze - zs) ** 2)); l2 = math.sqrt(max(0.0, L2 * L2 - (zt - ze) ** 2))
    return G.two_bone(S0, T, l1, l2, bend), ze

def aim_elbow(S0, zs, T, zt, E0, ze, aim):
    """the elbow swung about the line from the shoulder to the hand (the bones keep their lengths and the elbow its bend: only
    the arm's plane turns) to where it comes nearest aim: (its distance out from the body's middle on the shoulder's side,
    its height). P1 b2 critic: facing S and N the elbows swing out, so the arms show beside the head and break the narrow V.
    Points in W's coordinates with their depth across the body; returns the elbow and its depth"""
    S_ = np.array([S0[0], S0[1], zs]); T_ = np.array([T[0], T[1], zt]); E_ = np.array([E0[0], E0[1], ze])
    u = T_ - S_; u = u / max(1e-9, np.linalg.norm(u)); v = E_ - S_; sg = 1.0 if zs >= 0 else -1.0
    best, bd = E_, None
    for deg in range(-180, 180, 2):
        a = math.radians(deg)
        e = S_ + v * math.cos(a) + np.cross(u, v) * math.sin(a) + u * np.dot(u, v) * (1 - math.cos(a))   # Rodrigues
        dd = (sg * e[2] - aim[0]) ** 2 + (e[1] - aim[1]) ** 2
        if bd is None or dd < bd: best, bd = e, dd
    return (float(best[0]), float(best[1])), float(best[2])

def rod_bend_dir(d, bend):
    """the rod's top third turned bend degrees in the swing plane, the way that dips its tip (down); a negative bend lifts it
    (the cast: its top lags behind the sweep, P1e polish)"""
    ux, uy = d; r = math.radians(abs(bend)); c, s = math.cos(r), math.sin(r)
    a, b = (ux * c - uy * s, ux * s + uy * c), (ux * c + uy * s, -ux * s + uy * c)
    return (a if a[1] > b[1] else b) if bend >= 0 else (a if a[1] < b[1] else b)

ROD_BEND_AT = 2.0 / 3.0   # the rod bends above this share of its length (its top third: rod3 critic, the release and the bite)
def axe_shape(F, g, d, bend=0.0):
    """the axe's masks at a grip and direction (W's coordinates, drawn in F's facing): its head, the head's edge, the haft; and
    the haft's two ends (bend: the rod's top third dipped, degrees; the end returned is the bent tip)"""
    X = F.X; (gx, gy), (ux, uy) = g, d
    nx, ny = uy, -ux   # n: the edge's side (the way the head travels)
    bb = TOOL_HEADS[HEAD[0]].get('butt', -5.0); tip = (gx + TL() * ux, gy + TL() * uy); butt = (gx + bb * ux, gy + bb * uy)
    P2 = lambda u, v: (X(tip[0] + u * ux + v * nx), tip[1] + u * uy + v * ny)
    H_ = TOOL_HEADS[HEAD[0]]
    head = poly_mask([P2(u, v) for u, v in H_['side']])
    edge = poly_mask([P2(u, v) for u, v in H_['edge']]) & head
    hr = TOOL_HEADS[HEAD[0]].get('haft_r', 1.8)
    if bend:
        aB = TL() * ROD_BEND_AT; B = (gx + aB * ux, gy + aB * uy); vx, vy = rod_bend_dir((ux, uy), bend); r1 = hr * 0.8
        tip = (B[0] + (TL() - aB) * vx, B[1] + (TL() - aB) * vy)
        haft = (cap_mask((X(butt[0]), butt[1]), (X(B[0]), B[1]), hr, r1) |
                cap_mask((X(B[0]), B[1]), (X(tip[0] + 0.8 * vx), tip[1] + 0.8 * vy), r1, max(0.6, hr * 0.6))) & ~head
        return head, edge, haft, tip, butt
    haft = cap_mask((X(butt[0]), butt[1]), (X(tip[0] + 0.8 * ux), tip[1] + 0.8 * uy), hr, max(0.6, hr * 0.6) if hr < 1.8 else hr) & ~head
    return head, edge, haft, tip, butt

def axe(F, t, dy):
    """the axe in both hands at the body's middle (side on the near arm reaches in from the near shoulder and the far arm from
    the far one, so each arm spans its shoulder's depth): the near hand on the grip, the far hand a fixed way down the haft
    (behind the near one). A shoulder may come forward (pro: the collarbone swings forward, so it sits nearer the middle)"""
    X = F.X
    (gx, gy), (ux, uy) = axe_pose(t)
    head, edge, haft, tip, butt = axe_shape(F, (gx, gy), (ux, uy), t.get('flex', 0.0))
    F.axe = dict(grip=(gx, gy), d=(ux, uy), tip=tip)   # in W's coordinates, for the swing-path check (the rod's: its bent tip)
    if t.get('sink'):   # the hit: the blade sinks into the target, so what lies under its top's middle line is hidden in the
        # wood (r4e critic; LESSONS, the hammer: the nail visibly sinking). The sprite leaves those pixels out, so the target
        # drawn under it shows through; a dark slit marks where the blade goes in
        cx, cy, rx, _ = TARGET_TOP; cx += TOP_DX[HEAD[0]]; cy = TOP_Y[HEAD[0]]; xw = (W - PX) if F.mir else PX
        wood = (PY > cy) & (np.abs(xw - cx) <= rx)
        cut = (head | haft) & wood
        F.slit = cut & (PY < cy + 1.0)   # the row just under the line, where it goes in
        head &= ~wood; edge &= ~wood; haft &= ~wood
    if t.get('furrow'):   # (hoe2 critic: the drag was the bite with the clods moved): the blade pulled back along the soil leaves a
        # dark furrow from where it bit to where it is now
        bu, bv = TOOL_HEADS[HEAD[0]]['bite']; nx_, ny_ = uy, -ux; bx = gx + (TL() + bu) * ux + bv * nx_
        hi = [i for i, t_ in enumerate(SWING_FRAMES[HEAD[0]]) if t_.get('hit')][0]   # (from where it bit on the hit, not the
        (g0x, _), (u0x, u0y) = axe_pose(axe_frame(F.fac, hi)); cx0 = g0x + (TL() + bu) * u0x + bv * u0y   # target's middle)
        cy = TOP_Y[HEAD[0]]
        # (hoe3 critic: a 2 px dark cut with a lit lip along its far side, the soil turned up, so it reads as a furrow, not a line)
        xa, xb = sorted((X(cx0), X(bx))); span = (PX >= xa - 0.5) & (PX <= xb + 0.5)
        F.slit = span & (PY >= cy - 0.5) & (PY < cy + 2.5) & ~head & ~haft   # (hoe4 critic: 3 px, the darkest brown, a strip
        F.lip = span & (PY >= cy - 1.5) & (PY < cy - 0.5) & ~head & ~haft    # turned, not a 2 px line)
    sx_, sy_ = PX - X(gx), PY - gy; ax_ = -ux if F.mir else ux
    sa_ = sx_ * ax_ + sy_ * uy; bb_ = TOOL_HEADS[HEAD[0]].get('butt', -5.0)   # (P1e: a leather wrap at the butt; r2 critic: its
    # bands and the grain's streaks were lost at 1x, so one clear dark band, no grain)
    wrap = haft & (sa_ >= bb_ - 1.0) & (sa_ < bb_ + WRAP_LEN); grain = np.where(wrap, -2, 0)
    z = t['z']
    mh, mt = TOOL_HEADS[HEAD[0]].get('mats', ('s2_wood', 's2_steel'))
    F.add('haft', haft, mh, n_cap((X(butt[0]), butt[1]), (X(tip[0]), tip[1]), 2.0, 2.0, 0.9), z, contour=2, pattern=grain if mh == 's2_wood' else None)
    hpat_ = np.where(edge, 2, 0)
    if HEAD[0] == 'hoe':   # (P1e r2 critic: at the hit, the blade edge on in the soil, rust and copper vanished W/E: its top
        # edge lit in the grade's glint, in every frame)
        hpat_ = np.where(head & ~np.concatenate([np.zeros((1, W), bool), head[:-1]]), 2, hpat_)
    F.add('axehead', head, mt, n_dome(head, R=2.8, f=0.9), z + 0.2, contour=2, pattern=hpat_).nocontour = ('haft',)
    az = t['az']; R = F.rig; flare = t.get('flare', {}); nk = F.TW(49.0, 77.0); C = clav_len(F.body)
    pro = t.get('pro', 0.0); pro = pro if isinstance(pro, dict) else {'near': pro, 'far': pro}
    kf, kn = (0.0, t.get('fk', AXE_FK)) if t.get('hswap') else (t.get('fk', AXE_FK), 0.0)   # (rod4: front and back the right hand on the
    # grip at the right hip and the left low on the butt: the far hand on the grip, the near one fk down it)
    for which, sx, kk, zz, sh in (('far', 50.6, kf, az[0], -1), ('near', 48.8, kn, az[1], 0)):
        s0 = F.TW(sx - pro[which], 77.4); s0 = (s0[0], s0[1] - t.get('sr', 0)); hc = (gx + kk * ux, gy + kk * uy)
        if which == 'near' and t.get('crank'):   # (the rod's reel: the upper hand off the grip on the reel's crank, turning it)
            hc = (hc[0] + t['crank'] * uy, hc[1] - t['crank'] * ux)
        free = which == 'near' and t.get('free')   # (rod4 cold read: front and back the back-cast and the cast one-handed, the left
        # hand off the rod and let down at its side: held at one shoulder in both hands, the left forearm crossed the chest to a
        # hand at the chin, rod3's folded arms; a light rod is cast in one hand)
        if free: hc = tuple(t['free'][:2])
        zs = (1.0 if which == 'near' else -1.0) * math.sqrt(max(0.0, C * C - math.dist(s0, nk) ** 2))   # the shoulder's depth
        gz = t.get('gz', 0.0) + t.get('lz', 0.0) * kk * (1.0 if t.get('hswap') else 0.0)   # the grip's depth across the body (0: the
        # centre line; the rod's front and back: its right side); a hand down a leaning rod at that point's own depth (rod4)
        if free: gz = t['free'][2]
        e0, ze = arm_ik3(s0, zs, hc, gz, ARM_L[0], ARM_L[1] + ARM_L[2], flare.get(which, 0.0), bend=t.get('bend', {}).get(which, -1))
        if t.get('aim', {}).get(which): e0, ze = aim_elbow(s0, zs, hc, gz, e0, ze, t['aim'][which])
        k = ARM_L[2] / (ARM_L[1] + ARM_L[2]); w0 = (hc[0] - (hc[0] - e0[0]) * k, hc[1] - (hc[1] - e0[1]) * k)   # the wrist in line
        w = which[0]; R['J'].update({'sho_' + w: s0, 'elb_' + w: e0, 'wri_' + w: w0, 'hand_' + w: hc})
        if not free: R['grip'][w] = hc
        R['depth'][w] = dict(sho=zs, elb=ze, wri=gz - (gz - ze) * k, hand=gz)
        if flare.get(which): R['abd'][w] = flare[which]
        hz = t.get('fhz', zz + 0.5) if which == 'far' else t.get('hz', zz + 0.5)
        arm_part(F, which, (X(s0[0]), s0[1]), (X(e0[0]), e0[1]), (X(w0[0]), w0[1]), (X(hc[0]), hc[1]), zz, sh, hz=hz, hand=(2.7, 2.9, 3.0, 3.2),
                 abias=0.18 if which == 'near' else 0.0)
    R['fk'] = abs(t.get('fk', AXE_FK))

# ---------------------------------------------------------------- the axe from the front and from behind
AXE_SINK = 3.0   # the bite's depth under the target's top at the hit (the side view's: its edge 3 px into the stump)

def front_st(t, back):
    """the torso's stretch (whole px) for a front or back axe frame: the side view's stretch, less the drop of the chest that
    the bend at the hips makes (see front()), plus a front-only stretch (fst: + the body stretched up on the wind-up, - the
    squash on the hit, so from the front and behind the body shows the swing)"""
    s_ = -1.0 if back else 1.0; th = math.radians(t.get('hinge', 0.0)); L = HIP_Y - 77.0
    drop = L * (1.0 - math.cos(th)) + s_ * FRONT_K * (L * math.sin(th) - t.get('hb', 0.0))
    return int(round(t.get('st', 0) - drop + t.get('fst', 0)))

def front_drop(t, back):
    """how much the bend at the hips shortens the spine as the front and back views show it (px): the rig check's allowance"""
    s_ = -1.0 if back else 1.0; th = math.radians(t.get('hinge', 0.0)); L = HIP_Y - 77.0
    return max(0.0, L * (1.0 - math.cos(th)) + s_ * FRONT_K * (L * math.sin(th) - t.get('hb', 0.0)))

def front_axe_kw(t):
    """a front or back frame's axe drawing: the head's scale (hs), where the haft ends past the lower hand, and the head's
    own lie (hd, hfs: see axe_front_shape)"""
    return dict(hs=t.get('hs', 1.0), butt=t.get('butt', -5.0), hd=t.get('hd'), hfs=t.get('hfs', 1.0), gz=t.get('gz', 0.0), lz=t.get('lz', 0.0),
                bend=t.get('flex', 0.0))   # (flex: the rod's top third dipped, degrees; 'bend' is the arms')

def side_pose(body, fac, i, outfit=None, kind='axe'):
    """a frame's pose for a facing solved side on (its 3D arms; front() turns it to the camera): the frame and the side figure"""
    HEAD[0] = kind if kind in SWINGS else HEAD[0]
    t = axe_frame(fac, i); Fw = Fig(body, 'W', (kind, i), outfit or ('tee_m' if body == 'm' else 'plaid_f'), None); Fw.tool = t; side(Fw)
    return t, Fw

def front_proj(Fw, t, back, cx, cdy):
    """the side view's swing plane turned to the camera: a joint at (x, y) in W's picture with depth z across the body (+ the
    character's left, W's near side) goes to the screen at the arms' scale, measured from the near shoulder, which sits on
    the front torso's shoulder line (raised by sr). Facing S the character's left is on the screen's right and the facing's
    depth (W's -x) shows lower; facing N the other way"""
    s_ = -1.0 if back else 1.0; sn = Fw.rig['J']['sho_n']; y0 = 77.4 + cdy - t.get('sr', 0)
    P = lambda p, z: (cx + s_ * z, y0 + (p[1] - sn[1]) + s_ * FRONT_K * (sn[0] - p[0]))
    return dict(P=P, s=s_)

# the head's profile (u along the haft from its end, v toward the edge), as side on; front and back the head is seen nearly
# edge on, so its bit is flared (the toe and heel reach further along the haft): the wedge widens to a fan at the edge and
# reads as an axe, not a knife (P1 b2 critic: "the edge-on head above the crown reads as a knife")
AXE_PROF = [(-7.0, -3.0), (1.0, -3.0), (1.2, 1.6), (3.2, 8.2), (1.8, 9.6), (-9.6, 9.6), (-10.8, 8.2), (-7.4, 1.6)]
AXE_PROF_FRONT = [(-6.6, -3.0), (0.6, -3.0), (0.8, 1.0), (4.6, 8.6), (3.2, 10.4), (-11.0, 10.4), (-12.6, 8.6), (-7.0, 1.0)]
AXE_EDGE_FRONT = [(5.0, 8.2), (3.2, 10.4), (-11.0, 10.4), (-13.0, 8.2)]   # (b3: the heel 2.4 px shorter, so on the wind-up it clears the eyes)
# the pick (P1d): the same swing (AXE's frames, AXE_FACING's per-facing poses) with its own head: a bar across the haft's
# end, its point toward the edge's side curving down toward the hands, a chisel behind; its point bites where the axe's
# edge does (u -4, v 9.6), so it lands on the same target's top and sinks the same 3 px
PICK_TK = 1.3   # (pick2 critic: against the big chibi heads the head was too thin: the bar a step thicker along the haft)
PICK_PROF = [(-1.0, -3.4), (0.6, -2.4), (1.4, -1.2), (1.4, 1.6), (0.4, 5.0), (-1.6, 7.8), (-4.0, 9.6), (-2.8, 6.8), (-1.6, 4.2),
             (-1.8, 1.6), (-1.8, -1.2), (-1.4, -2.4), (-2.4, -3.2), (-3.0, -3.6)]   # (its chisel short: long, on the lead it touched the hair)
PICK_PROF = [(u * PICK_TK, v) for u, v in PICK_PROF]
# front and back the bar seen across, larger (a nearer, longer head reads as a pick over the crown, not a nub)
# (pick2b critic: front on the curved head read as a wedge, a spade, or a hook along the shin: front and back it is drawn as a
# STRAIGHTER bar, longer across (PICK_VS), each arm thick at the haft and tapering to a 1 px point (`taper`), a dark collar
# where the haft goes through its middle (`collar`), and the leading point's tip lit. The constant roll stays 24)
PICK_VS = 2.2
PICK_PROF_FRONT = [(u * 1.25 * PICK_TK, v * PICK_VS) for u, v in [(0.0, -6.4), (0.5, -3.0), (0.9, -1.2), (0.9, 1.2), (0.5, 5.0), (0.0, 8.0),
                   (-0.5, 9.6), (-0.6, 7.0), (-0.6, 4.2), (-0.9, 1.4), (-0.9, -1.4), (-0.6, -3.6), (-0.4, -5.4)]]   # (thin along the haft:
# as thick as round two's it read as a hammer over the crown)
PICK_EDGE_FRONT = [(u * 1.25 * PICK_TK, v * PICK_VS) for u, v in [(0.4, 6.8), (0.0, 8.0), (-0.5, 9.6), (-0.6, 7.0), (-0.6, 6.0)]]
PICK_EDGE = [(u * PICK_TK, v) for u, v in [(0.0, 6.6), (-1.6, 7.8), (-4.0, 9.6), (-2.8, 6.8), (-2.2, 5.4)]]   # the point's bright steel
SWINGS = ('axe', 'pick', 'hoe', 'rod')   # the two-handed swings: each its own head; the axe and pick one swing, the hoe and
# the rod their own
ROD_REEL = [(-35.0, 0.8), (-31.0, 0.8), (-30.6, 3.8), (-35.4, 3.8)]   # the rod's reel, under it by the upper hand (u from its 38 px tip)
ROD_REEL_IN = [(-34.0, 1.8), (-32.0, 1.8), (-32.0, 2.8), (-34.0, 2.8)]   # (its spool's lit face)
# the hoe (P1d): a flat blade across the haft's end, angled back toward the hands, its edge down on the chop
HOE_PROF = [(1.0, -1.2), (1.0, 1.2), (-0.2, 8.2), (-2.6, 8.2), (-1.8, 1.2), (-1.2, -1.2)]
HOE_EDGE = [(-0.2, 6.8), (-0.2, 8.2), (-2.6, 8.2), (-2.4, 6.8)]
HEAD = ['axe']             # the head drawn now (build() sets it from the clip)
TOOL_HEADS = {
    'axe': dict(side=[(-7.0, -3.0), (1.0, -3.0), (1.2, 1.6), (3.2, 8.2), (1.8, 9.6), (-9.6, 9.6), (-10.8, 8.2), (-7.4, 1.6)],
                edge=[(3.4, 7.4), (1.8, 9.6), (-9.6, 9.6), (-11.0, 7.4)], front=AXE_PROF_FRONT, edge_front=AXE_EDGE_FRONT,
                thick=AXE_THICK, bite=(-4.0, 9.6), bite_front=(-4.0, 10.2), hc=(-3.7, 3.3)),
    'pick': dict(side=PICK_PROF, edge=PICK_EDGE, front=PICK_PROF_FRONT, edge_front=PICK_EDGE_FRONT, thick=(6.0, 3.6), bite=(-4.0 * PICK_TK, 9.6),
                 bite_front=(-0.5 * 1.25 * PICK_TK, 9.6 * PICK_VS), hc=(-0.6, 1.0), roll=PICK_ROLL, rim=2,
                 taper=(6.0, (9.6 * PICK_VS, -6.4 * PICK_VS)), collar=(-1.6, 1.6)),
}
TOP_DX = {'axe': 0.0, 'pick': 4.0, 'hoe': 0.0, 'rod': 0.0}   # side on, the target's top middle past the stump's: the pick's point lands 4 px further
# than the axe's blade's middle (its bar stands up from the point), so its rock sits under the point
TOP_Y = {'axe': TARGET_TOP[1], 'pick': TARGET_TOP[1], 'hoe': 121.0, 'rod': 121.0}   # the target's top: the stump's and the rock's; the hoe's
# the ground itself, on the same square
TOOL_HEADS['hoe'] = dict(side=HOE_PROF, edge=HOE_EDGE, front=HOE_PROF, edge_front=HOE_EDGE, thick=(11.0, 13.0), bite=(-1.4, 8.0),
                         bite_front=(-1.4, 8.0), hc=(-0.6, 4.0), len=30.0, roll=0.0)   # (front and back its blade's 10 px breadth,
# square to the camera: turned 40 degrees as the axe's its edge lay slanted, a diamond, hoe2 critic: wider than tall, a straight
# cutting edge across)
# the rod: 34 px, thin (its haft the rod), its 'head' the reel near the hands; its tip the business end (the line leaves from
# it), its sweep the rod's own on the cast
ROD_R = 1.7   # the rod's half-width at the grip, tapering to 0.6 of it at the tip: its own colour shows down the middle, with the
# outline either side and a dark tip (at 1.0 it was all outline, so its level's colour never showed)
TOOL_HEADS['rod'] = dict(side=ROD_REEL, edge=ROD_REEL_IN, front=ROD_REEL, edge_front=ROD_REEL_IN, thick=(3.0, 3.0), bite=(0.0, 0.0),
                         bite_front=(0.0, 0.0), hc=(0.0, 0.0), len=38.0, haft_r=ROD_R, mats=('s2_rod', 's2_reel'), butt=-6.0, smear=(0.0, 1.0))

def axe_front_shape(A, g, d, hs=1.0, butt=-5.0, hd=None, hfs=1.0, gz=0.0, lz=0.0, bend=0.0):
    """the axe at a grip and direction (W's coordinates: the swing plane) seen from the front or behind (A: front_proj's
    projection). Along the haft from the grip toward the butt it is at the arms' scale (the far hand holds it there), beyond
    the grip at the tool's (FRONT_KT); the head's breadth and thickness at the body's. The head turned AXE_ROLL about the
    haft, with its thickness: the poll AXE_THICK[0], the bit AXE_THICK[1], its bit flared (AXE_PROF_FRONT). hs: the head
    drawn larger when it is held out toward the camera (a nearer thing shows bigger); butt: where the haft ends past the
    grip (front and back the hands sit further apart on it, so the wood shows between the fists, and its end shows past
    the lower one). hd, hfs: the head drawn as it lies on a haft pointing hd, foreshortened hfs along it, hung on this
    haft's end (P1 b2r critic: on the lift the haft points at the camera and the head, seen turned 40 degrees across the
    mouth, flipped sideways between the near-upright ready and wind-up; held out toward the camera it should foreshorten,
    keeping their tilt). Returns its masks (the head's silhouette, the face toward the viewer, its edge, the haft) and the
    screen points (butt, tip, the head's middle, the bite: the edge's middle)"""
    G = A['P'](g, gz); ux, uy = d; nx, ny = uy, -ux; s_ = A['s']   # (gz: the grip's depth across the body; lz: the tool leaning
    # out across the body along its length beyond the grip, depth per px: the rod rising past the side of the head, P1d rod2)
    r = math.radians(TOOL_HEADS[HEAD[0]].get('roll', AXE_ROLL)); cr, sr = math.cos(r), math.sin(r)   # (the head's own roll: the
    # pick's bar held edge on, in the swing plane, in every frame, pick2 critic)
    def S3(a, b, c=0.0, dd=None):
        # the haft's length beyond the grip reaches out at the tool's scale; the head's own breadth (toward its edge) and
        # thickness at the body's, so a blade pointing at the camera foreshortens (PIPELINE 10.3) instead of stretching
        ux_, uy_ = dd if dd else (ux, uy); nx_, ny_ = uy_, -ux_
        b2, c2 = b * cr - c * sr, b * sr + c * cr   # turned about the haft: the edge's side leans across the body
        k = FRONT_K if a < 0 else FRONT_KT
        return (G[0] + s_ * (c2 + lz * (a if HEAD[0] == 'rod' else max(a, 0.0))), G[1] + a * uy_ + b2 * ny_ + s_ * (k * (-a * ux_) + FRONT_K * (-b2 * nx_)))
    if HEAD[0] == 'rod':   # (rod3 critic: the rod's length jumped 25-30% frame to frame; turned toward or away from the camera a held
        # tool may only SHORTEN): beyond the grip the rod's reach on the screen is never longer than the rod
        S3o = S3; e = S3o(TL(), 0.0); kc = min(1.0, TL() / max(1e-6, math.dist(e, G)))
        def S3(a, b, c=0.0, dd=None, S3o=S3o, kc=kc):
            p = S3o(a, b, c, dd)
            if a <= 0: return p
            if dd is not None:   # (the bent top: its own clamp, so it too is never longer than it is)
                e2 = S3o(TL(), 0.0, 0.0, dd); k2 = min(1.0, TL() / max(1e-6, math.dist(e2, G))); return (G[0] + (p[0] - G[0]) * k2, G[1] + (p[1] - G[1]) * k2)
            return (G[0] + (p[0] - G[0]) * kc, G[1] + (p[1] - G[1]) * kc)
    if hd:
        E, E2 = S3(TL(), 0.0), S3(TL(), 0.0, 0.0, hd)
        def H3(a, b, c=0.0):
            p = S3(TL() + (a - TL()) * hfs, b, c, hd); return (E[0] + p[0] - E2[0], E[1] + p[1] - E2[1])
        nx = hd[1]
    else: H3 = S3
    sc = lambda u, v: (TL() - 3.0 + (u + 3.0) * hs, v * hs)   # the head scaled about its eye
    H_ = TOOL_HEADS[HEAD[0]]; tk = H_['thick']
    th = lambda v: hs * (tk[0] + (tk[1] - tk[0]) * float(np.clip((v + 3.0) / 13.2, 0, 1)))
    if H_.get('taper'):   # (pick2b critic: front on the head read as a wedge, a spade: each arm thick at the haft and tapering to a
        # 1 px point, the point's arm and the chisel's alike)
        t0, (vp, vc) = H_['taper']
        th = lambda v: hs * (1.0 + (t0 - 1.0) * max(0.0, 1.0 - (v / vp if v >= 0 else v / vc)) ** 0.8)
    prof = H_['front']
    fp = [H3(*sc(u, v), th(v) / 2) for u, v in prof]; fm = [H3(*sc(u, v), -th(v) / 2) for u, v in prof]
    sil = poly_mask(fp) | poly_mask(fm)
    for i in range(len(prof)):
        j = (i + 1) % len(prof); sil |= poly_mask([fp[i], fp[j], fm[j], fm[i]])
    # the face toward the viewer: the + face's normal is the turned thickness direction; its share along the facing (toward the
    # viewer facing S) decides, and edge on, the face toward the light (the screen's left)
    toward = s_ * sr * nx
    near = (toward > 0) if abs(toward) >= 0.15 else (s_ * cr < 0)
    face = fp if near else fm; cap = poly_mask(face) & sil
    sgn_c = 1.0 if near else -1.0
    edge = poly_mask([H3(*sc(u, v), sgn_c * th(v) / 2) for u, v in H_['edge_front']]) & sil
    bt, tip = S3(butt, 0.0), S3(TL() + 0.8, 0.0)
    hr = H_.get('haft_r', 1.8); haft = cap_mask(bt, tip, hr, max(0.6, hr * 0.6) if hr < 1.8 else hr) & ~sil
    rtip = None
    if bend:   # (the rod's top third dipped: the bite tugging it, the release's whip)
        aB = TL() * ROD_BEND_AT; B = S3(aB, 0.0); d2 = rod_bend_dir((ux, uy), bend); v = S3(TL() - aB, 0.0, 0.0, d2)
        rtip = (B[0] + v[0] - G[0], B[1] + v[1] - G[1]); r1 = hr * 0.8
        tip = rtip; haft = (cap_mask(bt, B, hr, r1) | cap_mask(B, rtip, r1, max(0.6, hr * 0.6))) & ~sil
    collar = None
    if H_.get('collar'):   # (pick2b: a dark collar where the haft passes through the head's middle, the eye)
        v0, v1 = H_['collar']; us = [u for u, _ in prof]; ua, ub = min(us) - 1.0, max(us) + 1.0
        collar = (poly_mask([H3(*sc(u, v), c * th(v) / 2) for u, v, c in ((ua, v0, 1), (ub, v0, 1), (ub, v1, 1), (ua, v1, 1))]) |
                  poly_mask([H3(*sc(u, v), c * th(v) / 2) for u, v, c in ((ua, v0, -1), (ub, v0, -1), (ub, v1, -1), (ua, v1, -1))])) & sil
    return dict(head=sil, cap=cap, edge=edge, haft=haft, butt=bt, tip=tip, hc=H3(*sc(*H_['hc'])), bite=rtip or H3(*sc(*H_['bite_front'])), collar=collar)

_FTGT = {}
def axe_target(fac, kind='axe'):
    """where the swing lands (the middle of the target's top, PIPELINE 10.3): side on the stump on the next square; front and
    back where the hit's bite comes down, AXE_SINK over it (both bodies' grips are the same, so one target serves both)"""
    if fac in 'WE': x_ = TARGET_TOP[0] + TOP_DX[kind]; return (x_ if fac == 'W' else W - x_, TOP_Y[kind])
    if (fac, kind) not in _FTGT:
        h0 = HEAD[0]; HEAD[0] = kind; i = [k for k, t in enumerate(SWING_FRAMES[kind]) if t.get('hit')][0]; back = fac == 'N'
        t, Fw = side_pose('m', fac, i, kind=kind)
        cx_ = 48.0 + (int(round(t.get('sway', 0.0))) if kind in ('rod', 'hoe') else 0)   # (the upper body's sway carries the hands)
        A = front_proj(Fw, t, back, cx_, t['dy'] - front_st(t, back))
        sh = axe_front_shape(A, *axe_pose(t), **front_axe_kw(t)); bx, by = sh['bite']; ty = round((by - AXE_SINK) * 2) / 2
        # the blade turned about the haft lands its edge to one side of the centre line: the stump's middle under the blade as
        # it shows over the top, so the blade sits on the top's middle
        xs = np.nonzero(sh['head'] & (PY <= ty))[1]
        _FTGT[fac, kind] = (round((float(xs.mean()) + 0.5) * 2) / 2 if len(xs) else round(bx + 48.0) / 2, ty); HEAD[0] = h0
    return _FTGT[fac, kind]

def axe_front(F, t, Fw, back, cx, cdy):
    """the axe facing S or N: the side view's arms (each joint's place in the swing plane and its depth across the body, the same
    bones the side view's rig checks) turned to the camera, both hands on the haft at the body's centre line; the tool in front
    of the body and under the hands facing S, behind everything facing N"""
    A = front_proj(Fw, t, back, cx, cdy); F.afront = A; P = A['P']; Z = FRONT_Z['N' if back else 'S']
    Jw, dep = Fw.rig['J'], Fw.rig['depth']; R = F.rig; J = R['J']
    (gx, gy), (ux, uy) = axe_pose(t)
    A['kw'] = front_axe_kw(t); sh = axe_front_shape(A, (gx, gy), (ux, uy), **A['kw'])
    F.axe = dict(grip=(gx, gy), d=(ux, uy), tip=(gx + TL() * ux, gy + TL() * uy), hc=sh['hc'], bite=sh['bite'], gs=P((gx, gy), t.get('gz', 0.0)))
    head, cap, edge, haft = sh['head'], sh['cap'], sh['edge'], sh['haft']
    plate_pat = None
    if HEAD[0] == 'hoe' and t.get('plate'):
        # (hoe4 critic: facing S the blade read as a box hugged to the chest, then as an upright plate in the soil) drawn as the
        # plate it is seen as: about 12x5 px, its sides flaring a little toward the straight cutting edge, a dark spine along
        # its top, a dark 2 px neck joining it to the haft; held up ('up') it sits above the haft's end, its top just under
        # the chin; in the soil ('down') its edge is on the bite
        tx, ty = sh['tip']; bx, by = sh['bite']; plate_top = None; hr_ = TOOL_HEADS['hoe'].get('haft_r', 1.8)
        if t['plate'] == 'edge':   # (P1e r2 critic: from behind a centred box over the crown read as a hat or a hair clip) the
            # haft's end clear of the crown, the blade lying across it edge on: a 2 px bar lit on top, so it reads as a T
            cx, yb = tx, math.floor(ty); plate = np.zeros((H, W), bool); plate_pat = np.zeros((H, W), int)
            for r in range(2):
                row = (PY > yb - 1 + r) & (PY < yb + r) & (np.abs(PX - cx) <= HOE_BAR_HALF); plate |= row; plate_pat[row] = 1 if r == 0 else 0
            haft = cap_mask(sh['butt'], (cx, yb + 0.5), hr_, hr_) & ~plate
            head = plate; cap = head; edge = np.zeros((H, W), bool)
        else:
            if t['plate'] == 'up':   # (hoe4 critic: off the chin, with lit haft showing between it and the upper fist; at the chin it
                # read as a collar or a bow tie): placed from the upper fist, HOE_HAFT_SHOW px of haft, the plate; the haft runs on
                # behind it and its neck curves over the spine into it (P1e r2 critic: a dark cord under the plate read as a
                # pendant's: the neck joins the blade at its back, not its edge)
                Gs = A['P']((gx, gy), t.get('gz', 0.0)); nb = Gs[1] - 2.5 - HOE_HAFT_SHOW
                cx, ybot = tx, math.floor(nb) - 1; plate_top = (nb, Gs[1])
                nk = (PY > ybot - 4 - HOE_NECK) & (PY < ybot - 4)
            else: cx, ybot = bx, math.floor(by); nk = (PY > ybot - 6) & (PY < ybot - 4)
            plate = np.zeros((H, W), bool); plate_pat = np.zeros((H, W), int)
            for r in range(5):
                y = ybot - 4 + r; half = 5.0 + r * 0.375   # (a trapezoid: 10 px across its spine, 13 at its edge)
                row = (PY > y) & (PY < y + 1) & (np.abs(PX - cx) <= half); plate |= row
                if r == 0: plate_pat[row] = -1
                if r == 4: plate_pat[row] = 2
            if plate_top:   # the neck over the spine: its top row narrower, lit on top, the plate's own metal
                neck = nk & (np.abs(PX - cx) <= np.where(PY < ybot - 4 - HOE_NECK + 1, 1.0, 2.0)) & ~plate
            else: neck = nk & (np.abs(PX - cx) <= 1.0) & ~plate
            haft = cap_mask(sh['butt'], (cx, plate_top[0]) if plate_top else sh['tip'], hr_, hr_) & ~plate & ~neck
            head = plate | neck; cap = head; edge = np.zeros((H, W), bool)
            if plate_top: plate_pat[neck] = np.where(PY[neck] < ybot - 4 - HOE_NECK + 1, 1, 0)
            else: plate_pat[neck] = -2
    if t.get('sink') and HEAD[0] != 'hoe':   # the hit: what lies under the target's top inside the stump is in the wood (as side
        # on), on this tool's own target (on the axe's, the hoe's blade was cut away whole, a bare handle on the soil, hoe2 critic)
        tx, ty = axe_target(F.fac, HEAD[0]); wood = (PY > ty) & (np.abs(PX - tx) <= TARGET_TOP[2])
        F.slit = (head | haft) & wood & (PY < ty + 1.0)
        head &= ~wood; cap &= ~wood; edge &= ~wood; haft &= ~wood
        if HEAD[0] == 'pick':   # (pick2b note, P1e: at the bite the point keeps a lit tip where it goes into the rock, so it
            # reads as a point, not a spade's blade): its last 2 rows above the rock's top lit
            edge = edge | (head & (PY > ty - 2.5) & (PY < ty + 0.5))
    if t.get('furrow'):   # the drag's furrow, from where the blade bit on the hit to where it is now, 2 px wide, its lit lip on
        # the light's side (hoe3 critic)
        th_ = axe_frame(F.fac, [i for i, t_ in enumerate(SWING_FRAMES[HEAD[0]]) if t_.get('hit')][0])
        b0 = axe_front_shape(A, *axe_pose(th_), **front_axe_kw(th_))['bite']; bx, by = sh['bite']
        F.slit = cap_mask((b0[0], b0[1] + 0.5), (bx, by + 0.5), 1.8) & ~head & ~haft   # (3-4 px wide: at 1x the 2 px one was lost, hoe4)
        F.lip = np.concatenate([F.slit[:, 1:], np.zeros((H, 1), bool)], 1) & ~F.slit & ~head & ~haft
    # the haft its own outline and a lit edge (a step up on its lit side), so over the face it reads as a tool in front (P1 b2)
    mh, mt = TOOL_HEADS[HEAD[0]].get('mats', ('s2_wood', 's2_steel'))
    hpat = np.where(lit_edge(haft), 1, 0)
    if plate_pat is not None and plate_top: hpat = np.where(haft & (PY > plate_top[0]) & (PY < plate_top[1] - 1.5), 1, hpat)   # (lit)
    if mh == 's2_wood':   # (P1e: the leather wrap at the butt, as side on; and the grain's streaks along the haft)
        bx_, by_ = sh['butt']; tx_, ty_ = sh['tip']; Lh = max(1e-6, math.hypot(tx_ - bx_, ty_ - by_)); ex_, ey_ = (tx_ - bx_) / Lh, (ty_ - by_) / Lh
        sa_ = (PX - bx_) * ex_ + (PY - by_) * ey_; side_ = (PX - bx_) * ey_ - (PY - by_) * ex_
        hpat = np.where(haft & (sa_ < WRAP_LEN), -2, hpat)   # (one clear band, no grain: P1e r2 critic)
    hfz = {'behind': 12.0, 'over': 64.0}.get(t.get('rodz'), Z['haft'])   # (rod4: on the back-cast the rod is tipped back over the
    # right shoulder: facing S behind the head, from behind over it, toward the camera)
    F.add('haft', haft, mh, n_cap(sh['butt'], sh['tip'], 2.0, 2.0, 0.9), hfz, contour=2, pattern=hpat)
    band = np.where(head & ~cap, -1, 0)   # the thickness's band a step darker than the face toward the viewer
    # facing S a head held out toward the camera (the lift) is nearer than the hands: drawn over them
    fh = -((TL() - 3.7) * ux + 3.3 * uy)
    hz = Z['hand'] + 0.5 if (not back and fh > 4.0) else Z['haft'] + 0.2
    if t.get('rodz'): hz = hfz + 0.2
    if HEAD[0] == 'hoe':   # (hoe2 critic: lit as a dome its blade read as a rounded grey blob, a spade: a flat plate in one tone
        # with a pale cutting edge)
        sh_ = lambda m, k: np.concatenate([m[k:], np.zeros((k, W), bool)]) if k > 0 else np.concatenate([np.zeros((-k, W), bool), m[:k]])
        dn1, dn2, up1, up2 = sh_(head, 1), sh_(head, 2), sh_(head, -1), sh_(head, -2)
        pe = np.where(head & up1 & ~up2, -1, 0)   # (inside the outline: the back's top row dark, the cutting edge's row pale in
        # every column, so the plate's straight edge reads)
        for x in np.nonzero(head.any(0))[0]:
            ys = np.nonzero(head[:, x])[0]
            if len(ys) >= 3: pe[ys[-2], x] = 2
        if plate_pat is not None:   # (one mid tone on the flat, lit flat: no lit top band, which read as a lid or a screen)
            pe = plate_pat; nm_ = np.stack([np.full((H, W), -0.2), np.full((H, W), 0.1), np.ones((H, W))]) * head
        else: nm_ = n_ell(sh['hc'][0], sh['hc'][1], 60, 60, 0.3)
        F.add('axehead', head, mt, nm_, hz, contour=2, pattern=pe).nocontour = ('haft',)
    else:
        pat = band + np.where(edge, 2, 0)
        if sh.get('collar') is not None: pat = np.where(sh['collar'] & head, -2, pat)   # (the pick's dark collar at the eye)
        F.add('axehead', head, mt, n_dome(cap if cap.any() else head, R=2.4, f=0.9), hz, contour=2, pattern=pat).nocontour = ('haft',)
    R['grip'] = {}; R['p3'] = {}; R['proj'] = P
    G = P((gx, gy), t.get('gz', 0.0))
    fk = t.get('fk', AXE_FK)
    on_haft = {'n': G, 'f': (G[0], G[1] + fk * uy + A['s'] * FRONT_K * (-fk * ux))}   # where the drawn haft is under each hand
    if t.get('hswap'):   # (rod4: the far hand on the grip, the near one fk down the leaning rod)
        on_haft = {'f': G, 'n': (G[0] + A['s'] * t.get('lz', 0.0) * fk, G[1] + fk * uy + A['s'] * FRONT_K * (-fk * ux))}
    for w in 'nf':
        wl = 'R' if A['s'] * dep[w]['sho'] > 0 else 'L'   # the screen's side
        pts = [(Jw[k + '_' + w], dep[w][k]) for k in ('sho', 'elb', 'wri', 'hand')]
        S0, E0, W0, hc = [P(p, z) for p, z in pts]
        J.update({'sho_' + wl: S0, 'elb_' + wl: E0, 'wri_' + wl: W0, 'hand_' + wl: hc})
        if not (w == 'n' and t.get('free')): R['grip'][wl] = on_haft[w]   # (a free hand holds nothing)
        R['p3'].update({k + '_' + wl: (p[0], p[1], z) for k, (p, z) in zip(('sho', 'elb', 'wri', 'hand'), pts)})
        arm_part(F, wl, S0, E0, W0, hc, Z['arm'], 0, hz=Z['hand'], hand=(2.7, 2.9, 3.0, 3.2), fist=not back)
        if back and E0[1] > S0[1] + 2.0 and t.get('armside', True):
            # from behind, an arm reaching forward and down: its upper arm goes round the side of the back (the chibi's arms
            # are too short to clear the torso, so the elbow would sit inside it), and its outer side shows over the back's
            # edge, from the shoulder toward the elbow (P1 b2 critic: "the upper arms reaching forward at the sides of the
            # torso, not sleeve stubs"). Drawn as the arm's own sleeve, outlined, within 3 px of the back's edge
            from scipy import ndimage as ndi
            tor = [p for p in F.parts if p.name == 'torso'][0].mask; r0 = DIM[F.body]['arm_r'][0]
            band = cap_mask(S0, E0, r0 + 0.3, r0 - 0.2) & tor & ~ndi.binary_erosion(tor, iterations=3)
            sl = F.o['sleeve']
            F.add('armside_' + wl, band, (lambda m, s=S0, w=W0, sl=sl: mat_split([(seg_param(s, w)[0] > sl, 's2_skin')] if sl < 1 else [], F.o['top'])(m)),
                  n_limb([S0, E0], [r0 + 0.3, r0], 0.9), 41, contour=2)
    R['fk'] = math.dist(on_haft['n'], on_haft['f'])
    F.casts.append((('arm_L', 'hand_L', 'arm_R', 'hand_R'), 1, 1, ('torso', 'bust'), 1))
    if R['smear']:
        F.smear = smear_fan(F, axe_frame(F.fac, F.frame[1] - 1), t)
        if back and HEAD[0] == 'pick': F.smear['poses'] = []   # (pick2b critic: from behind the pick's sweep read as a puff on the
        # crown: the arms' sweep alone)
        # facing N the arms' sweep too, past the head and shoulders (b3 critic: with the axe's sweep alone hidden, the axe
        # just vanished after the lead; the band where its head was, faintest at the top, brightest at the crown, stays)
        if back: F.smear.update(arm_smear(F))
        if back and HEAD[0] == 'hoe': F.smear = None   # (hoe4 critic: from behind the arms' sweep at the shoulders read as ears or
        # steam: none, the body carries the strike)
    if t.get('chips'): F.chips = chips_of(F, t)

# ---------------------------------------------------------------- the other moves (P1c): reach, hurt, sit, spellcast
# Each frame is a pose like an axe frame (the body: dy, ox, st, pitch, hinge, hb, lag, sr, pro; held, hit, blink), with each
# hand's target in W's coordinates and its depth across the body (+ the near side, the character's left side on facing W;
# no target: the arm hangs as the idle's), solved on the same bones as the axe's arms (arm_ik3, aim_elbow) and turned to
# the front and back cameras the same way (pose_front). The feet stand where `feet` puts them (from each hip, as AXE_FEET);
# `sit` seats the figure: the hips down by the shin's length, the thighs level forward, the shins straight down.
IDLE_FEET = {'near': (0.0, 0), 'far': (1.2, 0)}    # side on, the idle's stance
IDLE_FEET0 = {'near': (0.0, 0), 'far': (0.0, 0)}   # front and back (the idle's feet side by side)
LAP = [3.6, 1.0, 0.8, 2.0, 2.0, 1.1]   # (the seated lap facing S: the knee's drop, its front edge, the bare knee's rows in shorts, the lit
# top's rows, the front edge's shadow rows on the shins, the knee cap's height)
SIT_THIGH = 9.4                                    # seated: the knee this far forward of the hip
HURT_CHEEK = (7.5, 5.5)   # facing S the hand at the cheek on 1 and the fist under the chin on 2: across, inside the jaw line
HURT_N = (2, 10, 5, 14)   # facing N the head's drop and pitch on 1 and on 2: tipped down (upright, it read as a stretch)
def _hurt(front=False, back=False):
    """the scare (LESSONS hurt rules): 0 the impact (the head and shoulders knocked back, the eyes wide, an O mouth, one
    forearm at the chin and the other flung out low: uneven, and nothing beside the head, which reads as a wave in any clip;
    the hair and hem trail the snap a frame); 1 the guard (the eyes clenched > <, the brows down, a grimace, the hands 6+ px
    apart in height); 2 the cower, held (the knees giving, the shoulders hunched up to the ears, the head ducked into them,
    the elbows out; the eyes open in fear with the brows up and the teeth set, so they do not pop open on the last frame);
    3 the release, one hand still at the chest and the other let down (not on the hips)"""
    if not front:   # side on: the guard's forearm angled up (level across the chest it read as folded arms), the hands clear
        # ahead of the face (short arms: in front of the chin, the head pulled back behind them)
        return [dict(key='0', dy=0, ox=2.0, st=1, sr=2.0, pitch=-10, face='wide', hands={'near': (37.0, 76.0, 5.0), 'far': (49.0, 95.0, -13.0)}, az=(15, 52), lag=(-1, 1, 1)),
                dict(key='1', dy=1, ox=2.0, st=1, sr=1.5, pitch=-4, face='clench', pro=3.0, az=(15, 52),
                     hands={'near': (33.0, 71.0, 4.0), 'far': (34.0, 78.0, -4.0)}),
                dict(key='2', dy=6, hinge=8.0, pitch=12, hdx=3, pro=4.0, face='fear', held=True, az=(15, 52),
                     hands={'near': (24.5, 71.0, -6.0), 'far': (25.5, 75.0, 6.0)}),
                dict(key='3', dy=2, pitch=2, hands={'near': (39.0, 84.0, 8.0), 'far': (40.0, 85.0, -8.0)})]
    if not back:   # facing S: the hands flung wide and uneven; the recoil, the hands up to the chin on their own sides; the
        # cower, a boxer's guard: the fists under the chin and at the chest (8 px apart, the face's > < and the grimace left
        # clear above them), the shoulders up, the head ducked and tipped down into them, the elbows out wide
        return [dict(key='0', dy=0, st=1, sr=2.0, face='wide', ftilt=-1, hands={'near': (37.0, 73.0, 3.0), 'far': (43.0, 93.0, -18.0)}, lag=(0, 1, 1)),
                dict(key='1', dy=1, st=1, sr=2.0, face='clench', pro=3.0, hands={'near': (36.0, 62.0, HURT_CHEEK[0]), 'far': (37.0, 80.0, -4.0)},
                     aim={'near': (16.0, 72.0), 'far': (14.0, 84.0)}),
                dict(key='2', dy=9, sr=4.0, hdy=3, pitch=10, ftilt=1, pro=4.0, face='fear', held=True,
                     hands={'near': (34.0, 77.0, HURT_CHEEK[1]), 'far': (35.0, 84.0, -6.0)}, aim={'near': (22.0, 90.0), 'far': (22.0, 94.0)}),
                dict(key='3', dy=2, hands={'near': (37.0, 84.0, 4.0)})]   # (one hand still at the chest, the other let down: at the
                # hips both read as hands on hips)
    # facing N: the shoulders hunched up to the ears, the head ducked, the hands clapped over the ears and the elbows out to
    # the sides (from behind the arms must clear the big head to show: out beside it, below it)
    return [dict(key='0', dy=0, st=1, sr=2.0, face='wide', hands={'near': (36.0, 78.0, 3.0), 'far': (43.0, 92.0, -18.0)}, lag=(0, 1, 1)),
            dict(key='1', dy=2, sr=3.0, hdy=HURT_N[0], pitch=HURT_N[1], face='clench', pro=3.0, hands={'near': (44.0, 67.0, 12.0), 'far': (43.5, 71.0, -13.0)},
                 aim={'near': (22.0, 76.0), 'far': (21.0, 80.0)}),
            dict(key='2', dy=7, sr=4.0, hdy=HURT_N[2], pitch=HURT_N[3], pro=4.0, face='fear', held=True, hands={'near': (46.0, 69.0, 14.5), 'far': (45.0, 71.0, -15.0)},
                 aim={'near': (24.0, 76.0), 'far': (24.0, 80.0)}),
            dict(key='3', dy=2, hands={'near': (37.0, 84.0, 4.0), 'far': (43.0, 86.0, -13.0)})]   # (from the ears, coming down)

# the reach facing S (the polish pass: a lopsided kneel, the hands on the soil between the knee and the foot): the lead leg's
# step out to the side, the kneeling knee's (alone: its foot stays where it stood), the hands' half-spread on the hit, their
# shift toward the lead foot, their drop, the far hand's extra drop, and how far toward its foot the lead knee goes (0.5: on
# the hip-to-foot line; past 0.7 it bends sideways past the rig's 1.5 px)
REACH_S = [6.5, 1.5, 1.0, 1.5, 0.5, 1.5, 0.70]
REACH_S2 = (5.5, (24.0, 108.0))   # facing S, the way down (frame 2): the hands' half-spread, the elbows' aim
TUCK = (2.4, 0.6, 2.2)   # a raised knee's tucked shoe facing S: its middle under the ankle, its half-width past the shin's, its half-height
def _reach(front=False, back=False):
    """the reach as a HALF-KNEEL (P1c critic: bent over from standing it stopped 3 px over the ground and would tip): 1 the lead
    foot (the left: W's near) steps forward; 2 it lands and the back knee drops to the ground, the hips going back and down,
    the back foot on its toes; 3 the hit: both hands on the soil past the lead toe, the weight between the feet; 4 the knee
    up and the lead foot back; 5 settled. From the front and behind the same kneel with the elbows out (the split legs read
    from behind), the head tipped down facing S (more of the crown)"""
    el = {'near': (17.5, 104.0), 'far': (17.5, 104.0)} if front else {}   # (front and back the elbows out, the hands spread on the soil)
    hz = 8.0 if front else 3.5
    hx, hy3, hd, dsr = 0.0, 118.5, 0, -3.0   # (dsr: the shoulders let down 3 px on the hit, the arms' last reach to the soil)
    if back:   # from behind: the hands nearer the knees and wider, so the elbows bend and stick out past the back; the head
        # ducked into the shoulders (the neck hidden: the back bent away from us)
        el = {'near': (22.0, 100.0), 'far': (22.0, 100.0)}; hz, hx, hy3, hd, dsr = 11.0, 5.0, 115.0, 3, 0.0
    tilt = 2 if (front and not back) else 0
    sp = {'near': 5.0} if back else ({'near': REACH_S[0]} if front else {})   # from behind the lead foot steps out to the side as well as forward (split legs; the
    # kneeling foot pivots where it stood: spread too, it slid sideways on the ground). Facing S the lead foot lands under
    # its knee (spread, its shoe read as a stone beside the knee), one knee up and one down
    fs = bool(front and not back); ks = REACH_S[1] if fs else 0.0
    hz2, el2 = (REACH_S2[0], {k: REACH_S2[1] for k in ('near', 'far')}) if fs else (hz + 0.5, el)   # (facing S on the way down the
    # hands nearer the middle and the elbows in: bowed out wide the arms read as a frame round the knees)
    hs3, hl3, hf3 = (REACH_S[3], REACH_S[4], REACH_S[5]) if fs else (0.0, 0.0, 0.0)   # (facing S on the hit the hands together in the
    # middle of the gap between the kneeling knee and the lead shin)
    hz3 = REACH_S[2] if (front and not back) else hz   # facing S on the hit the hands in front between the knees (at the corners
    # they merged with the feet)
    p2, p3 = (18, 22) if front else (10, 8)   # side on the face lifted toward the hands (pitched down with the bend it
    # overhung the toe by 20 px: a nose-dive)
    th = {'far': (41.0, 100.0, -9.0), 'near': (44.0, 99.0, 9.0)} if front else {'far': (38.0, 98.0, -6.0)}   # (front and
    # back on the thighs, apart: meeting over the groin they read as covering up)
    th4 = {'far': (39.0, 102.0, -9.0), 'near': (40.0, 101.0, 9.0)} if front else {'far': (36.0, 102.0, -5.0), 'near': (37.0, 101.0, 5.0)}
    return [dict(key='0', dy=1, ox=-1.0, pitch=8),
            dict(key='1', dy=3, hinge=14.0, pitch=12, legs={'near': {'foot_abs': (42.0, 3.0, 'hang')}}, hands=th, ftilt=tilt),
            dict(key='2', dy=10, hinge=40.0, pitch=p2, legs={'near': {'foot_abs': (33.0, 0.0, 'flat'), 'spread': sp.get('near', 0.0), 'kfrac': REACH_S[6] - 0.06 if fs else 0.5}, 'far': {'kneel': True, 'spread': sp.get('far', 0.0), 'kspread': ks}},
                 hands={'far': (29.0 + hx, 112.0, -hz2), 'near': (30.0 + hx, 111.0, hz2)}, aim=el2, ftilt=tilt + 1, hdy=hd, sr=dsr / 2),
            dict(key='3', dy=11, hinge=50.0, pitch=p3, legs={'near': {'foot_abs': (33.0, 0.0, 'flat'), 'spread': sp.get('near', 0.0), 'kfrac': REACH_S[6] if fs else 0.5}, 'far': {'kneel': True, 'spread': sp.get('far', 0.0), 'kspread': ks}},
                 hands={'far': (25.5 + hx, hy3 + hl3 + hf3, -hz3 + hs3), 'near': (26.5 + hx, hy3 + hl3, hz3 + hs3)}, aim=el, ftilt=tilt + 1, hit=True, hdy=hd, sr=dsr,
                 lag=(-1, 1, 1)),   # (the touch: the hair and hem carry on a frame, settling on 4)
            dict(key='4', dy=4, hinge=22.0, pitch=10, legs={'near': {'foot_abs': (42.0, 3.0, 'hang')}}, hands=th4, ftilt=tilt),
            dict(key='5', dy=1, hinge=4.0, pitch=4)]

RISE_Z = 3.5   # facing S the spellcast's rise: the fists' half-spread, in under the chin
CAST_LO = (35.0, 92.0, 15.0)   # facing S the cast's lower hand (forward, down, out): clear of the waist
def _spell(front=False, back=False):
    """0 ready; 1 the hands gather at the chest; 2 the dip (the anticipation: the knees giving, the hands low); 3 the rise to
    the chin; 4-5 the cast: forward at the shoulders' height, the hands staggered (one forward and higher), held on 5.
    Side on the hands push out ahead. Facing S and N the hands gather low at the hips' front, apart (meeting before the belly
    they read as folded arms), dip with them, rise to the chin with the forearms upright, and thrust forward in front of
    the chest, apart and staggered (level and wide they read as a shrug; one out past the shoulder read as a wave)"""
    if not front:
        up = {'near': (29.0, 68.0, 16.0), 'far': (31.0, 73.0, -16.0)}
        return [dict(key='0', dy=0),
                dict(key='1', dy=1, pitch=4, hands={'near': (38.0, 87.0, 2.0), 'far': (39.0, 88.0, -2.0)}),
                dict(key='2', dy=3, hinge=6.0, pitch=8, hands={'near': (38.0, 92.0, 1.5), 'far': (39.0, 93.0, -1.5)}),
                dict(key='3', dy=0, st=1, sr=1.0, pitch=-6, pro=2.0, hands={'near': (34.0, 72.0, 6.0), 'far': (35.0, 73.0, -6.0)}),
                dict(key='4', dy=1, ox=-0.5, hinge=4.0, sr=1.0, pitch=0, pro=3.0, hands={k: (x + 0.0, y + 2.0, z * 0.9) for k, (x, y, z) in up.items()}),
                dict(key='5', dy=1, ox=-1.0, hinge=7.0, sr=1.0, pitch=2, pro=3.0, held=True, hands={k: (x - 2.0, y + 3.0, z) for k, (x, y, z) in up.items()})]   # (onehand2: the body leant into the
                # cast, so the body, not only the arms, carries it)
    # the cast: both hands thrust forward IN FRONT, apart and staggered (move2 critic: out past the shoulders one hand read as
    # beside the head, a wave, on the held frames). Facing S over the chest, from behind at the back's edges
    # the elbows bowed out to the sides and the body leant into it, so the outline changes (the hands alone, in front of the
    # body, barely change it)
    if not back:
        up = {'near': (35.0, 78.0, 6.0), 'far': (36.0, 83.0, -6.0)}; lo = 1.0; ea = {'near': (22.0, 82.0), 'far': (22.0, 84.0)}
    else:
        up = {'near': (35.0, 81.0, 9.0), 'far': (36.0, 87.0, -9.0)}; lo = 1.2; ea = {'near': (22.0, 84.0), 'far': (22.0, 86.0)}
    # the rise: the hands up at the chin, apart, the forearms upright from elbows held down at the sides (across the chest
    # the forearms read as folded arms)
    rise = dict(hands={'near': (39.0, 73.0, 6.5), 'far': (40.0, 76.0, -6.5)}, aim={'near': (13.0, 92.0), 'far': (13.0, 92.0)})
    if not back:   # (polish: facing S the fists in under the chin, not at the jaw's outer edge)
        rise = dict(hands={'near': (38.0, 74.0, RISE_Z), 'far': (39.0, 76.5, -RISE_Z)}, aim={'near': (16.0, 90.0), 'far': (16.0, 90.0)})
        # (polish: the cast's lower hand clearly lower and further out, the other forward at the chest)
        up = {'near': (35.0, 78.0, 5.0), 'far': (CAST_LO[0], CAST_LO[1], -CAST_LO[2])}
    sw_ = -1.0 if not back else 1.0   # (the lean toward the right hand's side: the screen's left facing S, its right facing N)
    h4 = {k: (x + 1.5, y + 1.0, z * 0.9) for k, (x, y, z) in up.items()}
    if not back: h4['far'] = (up['far'][0] + 1.5, up['far'][1] - 1.0, up['far'][2] * 1.12)   # (the lower hand already out, clear of the
    # waist: drawn in to it, with the elbow out, it read as a hand on the hip)
    return [dict(key='0', dy=0),
            dict(key='1', dy=1, pitch=4, hands={'near': (40.0, 91.0, 8.5 * lo), 'far': (41.0, 93.0, -8.5 * lo)}),
            dict(key='2', dy=3, hinge=6.0, pitch=8, hands={'near': (40.0, 96.0, 9.0 * lo), 'far': (41.0, 98.0, -9.0 * lo)}),
            dict(key='3', dy=0, st=1, sr=1.0, pitch=-6, pro=2.0, **rise),
            dict(key='4', dy=1, hinge=6.0, ox=-1.0, sr=1.0, pitch=4, pro=3.0, sway=1.0 * sw_, hipx=-1 * int(sw_), hands=h4, aim=ea),
            dict(key='5', dy=2, hinge=10.0, ox=-1.0, sr=1.0, pitch=8, pro=3.0, sway=3.0 * sw_, hipx=-2 * int(sw_), drop={'far': 1.5}, held=True, hands=up, aim=ea)]   # (onehand2:
            # the body leans to the side of the lower hand as it throws, a shoulder let down: the body carries the cast)

POSES = {
    # reach (PIPELINE 10.4): plant, grab, the shove with no weapon: a half-kneel, the right hand leading
    'reach': {'side': _reach(), 'S': _reach(front=True), 'N': _reach(front=True, back=True)},
    'hurt': {'side': _hurt(), 'S': _hurt(front=True), 'N': _hurt(front=True, back=True)},
    # sit (seats, benches, the tractor): seated, the hands on the thighs (not meeting between them), a breath (1 px, as the
    # idle) and the blink on 3; front and back a lap wider than the hips with two knees and a cleft (lap=True)
    'sit': {'side': [dict(key=str(i), dy=8, sit=True, st=iv['st'], hdy=iv['hd'], blink=bool(iv.get('blink')), held=True,
                          hands={'near': (43.5, 103.5 - iv['st'], 7.5), 'far': (44.5, 104.0 - iv['st'], -7.5)}) for i, iv in enumerate(IDLE)],
            'S': [dict(key=str(i), dy=8, sit=True, lap=True, st=iv['st'], hdy=iv['hd'], blink=bool(iv.get('blink')), held=True,
                       hands={'near': (44.0, 103.5 - iv['st'], 9.5), 'far': (44.5, 104.0 - iv['st'], -9.5)}) for i, iv in enumerate(IDLE)]},
    'spellcast': {'side': _spell(), 'S': _spell(front=True), 'N': _spell(front=True, back=True)},
}
# sit from behind: the hands on the thighs a little wider, so each arm runs down the torso's side whole (not in and out of it)
POSES['sit']['N'] = [dict(t, hands={k: (x, y, z * 1.12) for k, (x, y, z) in t['hands'].items()}) for t in POSES['sit']['S']]
# ---- the one-handed tools (P1c): the can and the strike's weapons, held in the right hand on its own side (the centre-line
# rule is for two-handed tools; the physics rule holds: up the front, down the front, no wrap). Each is a profile in its own
# coordinates (a along its main axis from the grip, b across it on its edge side, the axe's convention: n = (uy, -ux)),
# parts in the wood's or the iron's ramp (TOOL_PAL in the game); `tip` the business point (the rose, the weapon's tip).
# The can's main axis runs from the handle down through it, its spout forward (-b); level it is u = (0, 1).
HELD = {
    'can': dict(parts=[('canbody', 'poly', [(3.4, -6.6), (2.6, 5.4), (4.2, 6.6), (13.4, 6.6), (14.8, 5.2), (14.8, -5.6), (13.4, -6.8)], 's2_steel', 0.0),
                       ('canspout', 'cap', ((12.4, -6.2), (3.4, -15.0), 1.5, 1.0), 's2_steel', -0.1),
                       ('canrose', 'ell', ((2.8, -15.8), 2.6, 1.7), 's2_steel', 0.1),
                       ('canhandle', 'cap', ((3.0, 4.8), (0.0, 0.8), 1.1, 1.1), 's2_steel', -0.2),
                       ('canback', 'cap', ((4.4, 8.8), (10.6, 8.8), 1.1, 1.1), 's2_steel', -0.2)],   # (its back handle, held to pour)
                tip=(2.6, -16.8), body=((3.2, 0.0), (14.4, 0.0), 6.2), kt=FRONT_K),   # body: front and back drawn as a can (round: its full width)
    'club': dict(parts=[('club', 'cap', ((-4.0, 0.0), (19.0, 0.4), 1.5, 3.3), 's2_wood', 0.0)], tip=(20.5, 0.4)),
    'sickle': dict(parts=[('grip', 'cap', ((-4.0, 0.0), (6.0, 0.0), 1.3, 1.3), 's2_wood', 0.0),
                          ('blade', 'poly', [(5.4, -1.0), (10.0, -3.0), (15.0, -2.6), (18.6, 0.6), (19.8, 5.0), (18.6, 9.6), (16.8, 9.4), (17.4, 5.2),
                                             (15.4, 1.8), (11.2, 0.6), (5.6, 1.2)], 's2_steel', 0.1)], tip=(18.4, 9.6), edge='in', roll=75.0,
                  roll_n=150.0),   # (from behind its hook turned to show: at 75 it was a thin edge-on line, onehand3 critic)
    'machete': dict(parts=[('grip', 'cap', ((-4.0, 0.0), (5.0, 0.0), 1.5, 1.5), 's2_wood', 0.0),
                           ('blade', 'poly', [(4.4, -1.8), (19.0, -2.4), (22.4, -2.2), (24.4, -0.4), (24.0, 2.2), (22.0, 4.4), (4.4, 2.2)], 's2_steel', 0.1)],
                    tip=(23.6, 1.6), edge='b', dark_grip=True, flat=True, roll=90.0,
                    edgeline=[(4.4, 1.2), (22.0, 3.4), (24.2, 1.4), (25.0, 2.4), (22.4, 5.2), (4.4, 2.8)],
                    spine=[(4.4, -2.6), (22.4, -3.2), (22.4, -1.6), (4.4, -1.0)]),   # (onehand3 critic: at the held roll, 40, its
                    # broad blade read as a rod from the front; onehand3b: still a grey bar or pipe at 75, so the blade widens to its
                    # belly, and is lit FLAT: one tone for the flat, a dark spine and a bright edge, not a rounded tube)
    'blade': dict(parts=[('grip', 'cap', ((-4.0, 0.0), (3.0, 0.0), 1.3, 1.3), 's2_wood', 0.0),
                         ('guard', 'poly', [(2.8, -3.8), (4.6, -3.8), (4.6, 3.8), (2.8, 3.8)], 's2_steel', 0.2),
                         ('blade', 'poly', [(4.4, -1.6), (19.6, -1.6), (23.2, 0.0), (19.6, 1.6), (4.4, 1.6)], 's2_steel', 0.1)], tip=(23.0, 0.0), edge='b'),
}
WEAPONS = ('club', 'sickle', 'machete', 'blade')
WEAPON = ['club']          # the weapon the strike frames draw (pl2x draws each in turn)
HELD_ROLL = 40.0           # front and back the flat of a blade turned this far toward the camera, as the axe's head
CAN_SIDE = (dict(h=(32.0, 80.0, -10.0), u=(0.88, 0.47, 0.0), hinge=12.0), dict(h=(32.5, 81.0, -10.0), u=(0.93, 0.37, 0.0), hinge=13.0))
CAN_GRIP = (7.5, 8.8)
# front and back (onehand3 critic): the can out at the right side and forward, held by its back handle and tipped so the spout is
# its lowest point; facing S its spout turned in toward the square's middle (out, the stream bent back against it), from
# behind turned out past the hip so it shows
# h: the back handle's middle, where the pouring hand holds the can. roll0 (S0/S4): the hanging can's spout out to the side,
# away from him (turned in it crossed his thigh toward the crotch, onehand3b cold read). N's roll: its spout turned out to the
# right where it shows, down to the rose (at -25 it hid behind the can, onehand3b)
CAN_FRONT = {'S': dict(h=((32.0, 78.0, -25.0), (32.5, 79.0, -25.0)), u=((0.88, 0.47, 0.0), (0.93, 0.37, 0.0)), roll=15.0, roll0=-60.0),
             'N': dict(h=((34.0, 85.0, -21.0), (34.5, 86.0, -21.0)), u=((0.88, 0.47, 0.0), (0.93, 0.37, 0.0)), roll=-40.0)}
# (side on, the pour: the hand out in front at the chest, the can on its side before it, the spout pointing 25-30 degrees below
# level, its rose 12-14 px ahead of the belly and above the knees; the bob tips it a little further and a pixel lower)
def _can(front=False, back=False):
    """the can (PIPELINE 10.4): 0 lifted from the right hip, 1-3 the pour (hit 1, the first pour frame: the engine runs the
    water from `tip` to the target), 4 back to the hip; the right hand (side on W's far one), the left a little out for
    balance. Each facing its own key pose: side on the can held forward at the waist, tipped so the rose points down at the
    square ahead. Facing S the can goes out at the right side (the screen's left), not over the body, its spout tipped at us
    and down; facing N out at the right side too (the screen's right), beside the hip where the body does not hide it, its
    spout tipped away from us"""
    if not front:
        # (onehand3 critic: the can at the crotch with the knees bent and the other hand on the hip read as a boy peeing. The arm
        # reaches FORWARD at the chest, the can out in front of the body and tipped so its spout points down, its rose well
        # ahead of the belly and above the knees; the legs straight, the bend at the hips; the other arm hangs relaxed)
        c1, c2 = CAN_SIDE; ft = {'near': (-5.0, 0), 'far': (3.0, 0)}   # (a step: the left foot ahead, so the reach stays balanced)
        return [dict(key='0', dy=0, pitch=6, hands={'far': (46.0, 98.0, -14.0), 'near': (47.0, 96.0, 13.0)}, tool=dict(u=(0.0, 1.0, 0.0)), feet=ft),
                dict(key='1', dy=0, hinge=c1['hinge'], pitch=12, hands={'far': c1['h']}, tool=dict(u=c1['u'], gofs=CAN_GRIP), hit=True, feet=ft),
                dict(key='2', dy=1, hinge=c2['hinge'], pitch=13, hands={'far': c2['h']}, tool=dict(u=c2['u'], gofs=CAN_GRIP), held=True, feet=ft),
                dict(key='3', dy=0, hinge=c1['hinge'], pitch=12, hands={'far': c1['h']}, tool=dict(u=c1['u'], gofs=CAN_GRIP), feet=ft),
                dict(key='4', dy=0, pitch=6, hands={'far': (44.0, 96.0, -13.0), 'near': (47.0, 96.0, 13.0)}, tool=dict(u=(0.17, 0.98, 0.0)), feet=ft)]
    zr = -19.0 if back else -20.0   # (out at the side, so the spout clears the body: facing S over the knee, the stream ran
    # down the shin)
    sw = -2.0 if not back else 2.0   # the body leant toward the can (its side: the screen's left facing S, its right facing N)
    # the can turned about its axis (roll) so its spout shows: facing S in toward the square's middle and down, across the
    # legs (pointed at us it was a stick); from behind up and out past the hip (in toward the middle the body hides it)
    rl = -60.0 if back else -40.0   # (facing S the spout out and down past the hip: in toward the middle it lay over the thigh)
    zt = -0.5 if back else 0.0      # (from behind the can tips out to the side, so the pour shows: tipped toward the square
    # beyond, it only foreshortens and hung upright)
    cf = CAN_FRONT['N' if back else 'S']; h1, h2 = cf['h']
    t0 = dict(u=(0.0, 1.0, 0.0), **({'roll': cf['roll0']} if 'roll0' in cf else {}))   # (facing S the hanging can turned so its spout
    # shows, as it does on the pour: its length the same in every frame, the can-length check)
    return [dict(key='0', dy=0, pitch=6, hands={'far': (46.0, 98.0, -14.0), 'near': (47.0, 96.0, 13.0)}, tool=t0),
            dict(key='1', dy=0, hinge=10.0, pitch=10, sway=sw, hipx=-int(sw / 2), drop={'far': 1.0}, hands={'far': h1},
                 tool=dict(u=cf['u'][0], roll=cf['roll'], gofs=CAN_GRIP), hit=True),
            dict(key='2', dy=1, hinge=11.0, pitch=11, sway=sw, hipx=-int(sw / 2), drop={'far': 1.5}, hands={'far': h2},
                 tool=dict(u=cf['u'][1], roll=cf['roll'], gofs=CAN_GRIP), held=True),   # (the pour's bob: tipped further, a pixel lower)
            dict(key='3', dy=0, hinge=10.0, pitch=10, sway=sw, hipx=-int(sw / 2), drop={'far': 1.0}, hands={'far': h1},
                 tool=dict(u=cf['u'][0], roll=cf['roll'], gofs=CAN_GRIP)),
            dict(key='4', dy=0, pitch=6, hands={'far': (44.0, 96.0, -14.0), 'near': (47.0, 96.0, 13.0)}, tool=dict(t0, u=(0.17, 0.98, 0.0)))]

# facing N: the strike's hand and weapon on the strike (3), the hit (4) and the follow-through (5)
STRIKE_S3 = ((33.0, 86.0, -9.0), (-0.78, 0.40, 0.48))
STRIKE_N = ((37.0, 84.0, -21.0), (-0.55, -0.80, 0.10), (25.0, 84.0, -22.0), (-0.92, 0.12, 0.10), (31.0, 96.0, 0.0), (-0.18, 0.45, 0.88))
# (onehand3 cold read: toward the middle the weapon went behind the head and the arm read as a hand on the shoulder: the hand out
# past the shoulder's edge and the weapon straight ahead, so from behind it rises beside the head toward the square beyond)
def _strike(front=False, back=False):
    """the strike (PIPELINE 10.4), the right hand, the weapon's axis u from the grip to its tip: 0 ready, low; 1 the wind-up,
    held, raised over the right shoulder, the body turned back and loaded; 2 the lead, the elbow first and the weapon lagging;
    3 the strike, diagonal down across the front, with the smear; 4 the hit, held, the arm extended at the mob's chest; 5
    recover. Each facing its own key pose: side on the weapon points ahead at the hit, and on the wind-up and lead it stays
    back below the line of the head and hair (the chibi head is big: pointed up it touched the bob). Facing S and N the swing comes ACROSS
    the body (from the right shoulder down to the left side) so it reads: pointed at the camera a weapon only hangs down
    (S) or vanishes behind the back (N); across, it lies over the body's front facing S and shows past the body's left side
    facing N"""
    if not front:
        ft = {'near': (-4.0, 0), 'far': (3.0, 0)}   # (a fighting stance, the left foot ahead: the hit's lean stays over the feet)
        return [dict(key='0', dy=1, pitch=4, hands={'far': (42.0, 90.0, -12.0)}, tool=dict(u=(-0.64, 0.77, 0.0)), feet=ft),
                dict(key='1', dy=0, ox=1.0, st=1, sr=1.0, pitch=-2, pro={'far': -3.0}, hands={'far': (61.0, 75.5, -17.0)}, aim={'far': (15.0, 88.0)}, tool=dict(u=(0.94, -0.26, -0.20)), held=True, feet=ft),
                dict(key='2', dy=0, pitch=0, hands={'far': (44.0, 82.0, -14.0)}, aim={'far': (15.0, 88.0)}, tool=dict(u=(0.97, 0.12, -0.10)), feet=ft),
                dict(key='3', dy=1, ox=-1.0, hinge=6.0, pitch=6, hands={'far': (31.0, 84.0, -4.0)}, tool=dict(u=(-0.92, 0.38, 0.0)), smear=True, feet=ft),
                dict(key='4', dy=2, ox=-0.5, hinge=8.0, pitch=8, hands={'far': (25.0, 88.0, -3.0)}, tool=dict(u=(-0.95, 0.30, 0.0)), hit=True, held=True, feet=ft),
                dict(key='5', dy=3, ox=-0.5, hinge=10.0, pitch=8, hands={'far': (29.0, 95.0, -4.0)}, tool=dict(u=(-0.72, 0.69, 0.0)), feet=ft)]   # (the
                # follow-through: the weapon carried on past the target, the body a pixel lower, then back to ready)
    if not back:
        # facing S (P1c onehand2 critic: the body never moved, the hit read as a sash across the chest): the torso turns with
        # the swing (the upper body sways toward it, the hips follow the other way, the right shoulder (the screen's left)
        # rises on the wind-up and drops on the strike and hit), the face turns toward the hit, the body bends into it, and
        # the arm extends across to the left hip with the weapon pointing out in front, toward the target
        return [dict(key='0', dy=1, pitch=4, hands={'far': (42.0, 90.0, -14.0)}, tool=dict(u=(-0.30, 0.95, -0.05))),
                dict(key='1', dy=0, sr=1.0, pitch=-2, pro={'far': -3.0}, sway=-2.0, hipx=1, drop={'far': -1.0}, hands={'far': (47.0, 72.0, -16.0)},
                     aim={'far': (18.0, 84.0)}, tool=dict(u=(0.45, -0.82, -0.36)), held=True),
                dict(key='2', dy=0, pitch=2, sway=-1.0, hands={'far': (42.0, 80.0, -11.0)}, aim={'far': (16.0, 90.0)}, tool=dict(u=(0.86, -0.36, -0.36))),
                dict(key='3', dy=1, hinge=6.0, pitch=6, sway=2.0, hipx=-1, drop={'far': 2.0}, fturn=1, hands={'far': STRIKE_S3[0]},
                     aim={'far': (20.0, 80.0)}, tool=dict(u=STRIKE_S3[1]), smear=True),   # (onehand3 critic: the arm and weapon lined up
                     # right shoulder to left hip, a sash: the elbow out, the weapon angled out toward us, away from the body)
                dict(key='4', dy=3, hinge=16.0, pitch=12, sway=3.0, hipx=-2, drop={'far': 2.0}, fturn=2, hands={'far': (30.0, 100.0, 5.0)},
                     tool=dict(u=(-0.80, 0.20, 0.57)), hit=True, held=True),   # (onehand3b: the tip out past the far foot, not down over
                     # the crotch)
                dict(key='5', dy=4, hinge=10.0, pitch=8, sway=1.0, hipx=-1, drop={'far': 0.5}, fturn=1, hands={'far': (36.0, 98.0, 12.0)},
                     tool=dict(u=(-0.10, -0.15, 0.98), roll=0.0))]   # (a real follow-through: carried on round past the left hip, the
                     # weapon out level to that side, not the hit repeated; the wrist turned so its flat faces us: edge on, a blade was a
                     # thin dark stick, onehand3b cold read)
    # facing N: the back carries it: the torso turns (the upper body sways toward the swing, the hips the other way), the right
    # shoulder (the screen's right) drops on the strike, the right upper arm shows over the back's edge, and the follow-through
    # crosses so the weapon shows well past the body's left side
    return [dict(key='0', dy=1, pitch=4, hands={'far': (42.0, 90.0, -14.0)}, tool=dict(u=(-0.30, 0.95, -0.05))),
            dict(key='1', dy=0, sr=1.0, pitch=-2, pro={'far': -3.0}, sway=2.0, hipx=-1, drop={'far': -1.0}, hands={'far': (54.0, 79.0, -19.0)},
                 aim={'far': (18.0, 84.0)}, tool=dict(u=(0.45, -0.82, -0.36)), held=True),
            dict(key='2', dy=0, pitch=2, sway=1.0, hands={'far': (44.0, 80.0, -15.0)}, aim={'far': (16.0, 90.0)}, tool=dict(u=(0.72, -0.60, -0.40))),
            # (N1-2: the hand behind the shoulder, not up at the ear, which read as a wave, onehand3 critic)
            # (onehand3 critic: swung sideways past the left hip, the hit landed beside him, not on the square ahead, and the arm
            # never showed. Now the weapon comes over the right shoulder and down FORWARD at the square beyond: the right arm
            # reaches out past the back's edge, elbow out, the forearm toward the target, the weapon's end showing above the
            # shoulders toward the middle; the follow-through then carries it down past the left hip, clear of it)
            dict(key='3', dy=1, hinge=6.0, pitch=6, sway=-1.5, hipx=1, drop={'far': 1.0}, armside=False, hands={'far': STRIKE_N[0]},
                 aim={'far': (18.0, 76.0)}, tool=dict(u=STRIKE_N[1]), smear=True),
            dict(key='4', dy=2, hinge=12.0, pitch=8, sway=-2.0, hipx=1, drop={'far': 2.0}, armside=False, hands={'far': STRIKE_N[2]},
                 aim={'far': (20.0, 84.0)}, tool=dict(u=STRIKE_N[3]), hit=True, held=True),
            dict(key='5', dy=3, hinge=10.0, pitch=8, sway=-2.0, hipx=1, drop={'far': 1.0}, armside=True, hands={'far': STRIKE_N[4]},
                 tool=dict(u=STRIKE_N[5]))]

POSES['can'] = {'side': _can(), 'S': _can(front=True), 'N': _can(front=True, back=True)}
POSES['strike'] = {'side': _strike(), 'S': _strike(front=True), 'N': _strike(front=True, back=True)}

def held_points(t, grip3, view, A=None, mir=False, roll=None):
    """a held tool's profile point (a, b) to the picture: side on in W's plane (the axis foreshortened by its depth), front
    and back by A's projection with the flat turned HELD_ROLL toward the camera (the grip at the body's scale, the tool's
    reach at the ground's, as the axe's haft)"""
    ux, uy, uz = t['u']; L = math.sqrt(ux * ux + uy * uy + uz * uz); ux, uy, uz = ux / L, uy / L, uz / L
    pl = math.hypot(ux, uy)
    nx, ny = (uy / pl, -ux / pl) if pl > 1e-6 else (1.0, 0.0)
    gx, gy, gz = grip3
    ga, gb = t.get('gofs', (0.0, 0.0))   # (held elsewhere than the profile's origin: the can's back handle when it pours)
    if view == 'side':
        X = (lambda x: W - x) if mir else (lambda x: x)
        return lambda a, b: (X(gx + (a - ga) * ux + (b - gb) * nx), gy + (a - ga) * uy + (b - gb) * ny)
    r = math.radians(HELD_ROLL if roll is None else roll); cr, sr_ = math.cos(r), math.sin(r)
    m = (uy * 0 - uz * ny, uz * nx - ux * 0, ux * ny - uy * nx)   # u x n: the flat's third axis
    G = A['P']((gx, gy), gz); s_ = A['s']
    def P(a, b):
        a, b = a - ga, b - gb
        qx = a * ux + b * (cr * nx + sr_ * m[0]); qy = a * uy + b * (cr * ny + sr_ * m[1]); qz = a * uz + b * sr_ * m[2]
        return (G[0] + s_ * qz, G[1] + qy + s_ * kt * (-qx))
    kt = t.get('kt', FRONT_KT)   # (the can: its depth at the body's camera, FRONT_K, so tipped toward or away from us it
    # foreshortens instead of stretching 40% longer, onehand3 critic)
    return P

def held_masks(t, P, kind, Pr=None):
    """the held tool's part masks through the point map P; returns [(name, mask, ramp, dz)] and the tip on the picture. Pr:
    front and back, the same map without the turn (a round tool, the can: its body drawn as a capsule of its full width along
    its axis, its spout and handle in the swing plane)"""
    out = []; H_ = HELD[kind]
    if Pr is not None and 'body' in H_: P = Pr
    for name, sh, geo, mat, dz in H_['parts']:
        if name == 'canback' and not t.get('gofs'): continue   # (the back handle only where the hand holds it: hanging by the top
        # handle it showed as a stray dark bar beside the can, onehand3b)
        if Pr is not None and name == 'canbody':
            (a0, b0), (a1, b1), r = H_['body']; m = cap_mask(P(a0, b0), P(a1, b1), r, r)
        elif sh == 'poly': m = poly_mask([P(a, b) for a, b in geo])
        elif sh == 'cap': (a0, b0), (a1, b1), r0, r1 = geo; m = cap_mask(P(a0, b0), P(a1, b1), r0, r1)
        else:
            (a0, b0), ra, rb = geo; c = P(a0, b0); pa = P(a0 + ra, b0); pb = P(a0, b0 + rb)
            rr = max(1.0, math.dist(c, pa)); rb_ = max(1.0, math.dist(c, pb)); m = ell_mask(c[0], c[1], max(rr, rb_), min(rr, rb_) + 0.6)
        out.append((name, m, mat, dz))
    return out, P(*HELD[kind]['tip'])

def held_draw(F, t, kind, P, z, Pr=None):
    """draw a held tool's parts at z (under the hand that holds it), lit as the axe's; the blade's edge a step up"""
    parts, tip = held_masks(t, P, kind, Pr)
    for name, m, mat, dz in parts:
        if not m.any(): continue
        pat = None
        if mat == 's2_steel' and HELD[kind].get('edge'):   # the edge a step brighter: the blade's outer ring on its edge side
            from scipy import ndimage as ndi
            ring = m & ~ndi.binary_erosion(m, iterations=1); pat = np.where(ring, 1, 0)
        nm = n_dome(m, R=2.4, f=0.9) if mat == 's2_steel' else n_dome(m, R=1.8, f=0.9)
        if name == 'blade' and HELD[kind].get('flat'):   # (a flat blade lit flat: one tone, no rounded pipe)
            nm = np.stack([np.full((H, W), -0.3), np.full((H, W), -0.4), np.ones((H, W))]) * m
        if name == 'grip' and HELD[kind].get('dark_grip'): pat = np.where(m, -1, 0)   # (a dark wrapped grip)
        if name == 'blade' and HELD[kind].get('edgeline'):   # (a bright line along the edge only)
            el = poly_mask([P(a, b) for a, b in HELD[kind]['edgeline']]) & m; pat = np.where(el, 2, 0)
            if HELD[kind].get('spine'):   # (and the back of the blade a step darker)
                sp = poly_mask([P(a, b) for a, b in HELD[kind]['spine']]) & m & ~el; pat = np.where(sp, -1, pat)
        p = F.add(name, m, mat, nm, z + dz, contour=2, pattern=pat)
        p.nocontour = tuple(n for n, *_ in HELD[kind]['parts'] if n != name)
    return tip

def held_kind(kind):
    return 'can' if kind == 'can' else WEAPON[0]

def held_side(F, t, kind):
    """side on, the tool in the hand that holds it (the right: W's far, E's near), under that hand"""
    w = 'f' if F.fac == 'W' else 'n'; J = F.rig['J']; dep = F.rig['depth'][w]
    hc = J['hand_' + w]; tt = dict(t['tool']); u = tt['u']
    if F.mir: tt['u'] = (u[0], u[1], -u[2])
    P = held_points(tt, (hc[0], hc[1], dep['hand']), 'side', mir=F.mir)
    az = t.get('az', (15, 46)); z = (az[1] if w == 'n' else az[0]) + 0.5
    tip = held_draw(F, tt, held_kind(kind), P, z)
    F.held = dict(grip=(F.X(hc[0]), hc[1]), tip=tip, u=tt['u'], z3=dep['hand'], g3=(hc[0], hc[1], dep['hand']))
    if t.get('smear'): F.smear = held_smear(F, kind)

def held_front(F, t, Fw, kind, A, back):
    """front and back, the tool in the right hand turned to the camera with the swing's 3D (its grip the hand's place in the
    swing plane and its depth across the body). In front of the body facing S (behind it facing N) where it reaches forward
    of the shoulders or hips, behind it facing S (in front facing N) where it is behind them, at the side over its edge"""
    Jw, dep = Fw.rig['J'], Fw.rig['depth']; w = 'f'
    hc = Jw['hand_' + w]; tt = dict(t['tool'])
    if 'kt' in HELD[held_kind(kind)]: tt['kt'] = HELD[held_kind(kind)]['kt']
    H_ = HELD[held_kind(kind)]
    P = held_points(tt, (hc[0], hc[1], dep[w]['hand']), 'front', A=A, roll=tt.get('roll', H_.get('roll_n' if back else 'roll', H_.get('roll'))))
    Pr = held_points(tt, (hc[0], hc[1], dep[w]['hand']), 'front', A=A, roll=tt.get('roll', 0.0))   # (a facing may turn
    # a round tool about its axis, roll: the can's spout toward the square's middle)
    ux, uy, uz = tt['u']; L = math.sqrt(ux * ux + uy * uy + uz * uz)
    cxw = hc[0] + 9.0 * ux / L   # the tool's middle, side on
    fwd = max(Jw['sho_n'][0], Jw['pelvis'][0]) - cxw
    if fwd > 4.0: z = 53 if not back else 12
    elif fwd < -4.0: z = 12 if not back else 53
    else: z = 45.5
    tip = held_draw(F, tt, held_kind(kind), P, z, Pr)
    F.held = dict(grip=A['P']((hc[0], hc[1]), dep[w]['hand']), tip=tip, u=tt['u'], z3=dep[w]['hand'], g3=(hc[0], hc[1], dep[w]['hand']))
    if t.get('smear'):
        F.smear = held_smear(F, kind)
        if back: F.smear.update(arm_smear(F))   # (from behind the arm's sweep too, as the axe's)

def held_smear(F, kind):
    """a held tool's strike smear: its in-between poses from the frame before to this one (the grip moving straight, the
    axis turning the short way), as the axe's. Returns dict(held=[(grip3, u, q)], kind)"""
    Fp = build(F.body, F.fac, (kind, F.frame[1] - 1), F.oname, F.hair)
    (g0, u0), (g1, u1) = (Fp.held['g3'], Fp.held['u']), (F.held['g3'], F.held['u'])
    nrm = lambda v: tuple(c / max(1e-9, math.sqrt(sum(d * d for d in v))) for c in v)
    u0, u1 = nrm(u0), nrm(u1); out = []
    for k in range(SMEAR_N + 1):
        q = k / SMEAR_N
        g = tuple(a + (b - a) * q for a, b in zip(g0, g1)); u = nrm(tuple(a + (b - a) * q for a, b in zip(u0, u1)))
        out.append((g, u, q))
    return dict(held=out, kind=held_kind(kind))

TRAIL = {'sickle': 0.55, 'blade': 0.35}   # the pointed weapons' smear: the point's path from this q of the sweep on
def held_sweep(F, dx=0):
    """the held smear's in-between poses as masks: [(q, the weapon's business part, its grip)], dx px right on the screen"""
    out = []
    for g, u, q in F.smear['held'][:-1]:   # (the last pose is the tool as drawn)
        if not F.side and F.fac == 'S' and q < 0.45: continue   # (facing S: not from the crown, over the face)
        if F.smear['kind'] in TRAIL and q < TRAIL[F.smear['kind']]: continue   # (the pointed weapons: a short trail off the point)
        if F.smear['kind'] in TRAIL and not F.side and F.fac == 'N': continue   # (from behind their trail beside the head read as a
        # grey puff, onehand3b: none, the arm's sweep carries it)
        if F.side: P0 = held_points(dict(u=u), g, 'side', mir=F.mir); Pr = None
        else: P0 = held_points(dict(u=u), g, 'front', A=F.afront); Pr = held_points(dict(u=u), g, 'front', A=F.afront, roll=0.0)
        P = lambda a, b, P0=P0: (P0(a, b)[0] + dx, P0(a, b)[1])
        Pr2 = (lambda a, b, P0=Pr: (P0(a, b)[0] + dx, P0(a, b)[1])) if Pr else None
        parts, tp = held_masks(dict(u=u), P, F.smear['kind'], Pr2)
        main = np.zeros((H, W), bool); grip = np.zeros((H, W), bool)
        for name, m, mat, dz in parts:
            if name == 'grip': grip |= m
            else: main |= m
        if F.smear['kind'] in TRAIL:   # (onehand3 critic: the sickle's swept hook still filled a half-oval, a shield, and the
            # blade's end left a speckled spray: a pointed weapon's smear is the path of its point, a clean band widening toward
            # the weapon as drawn)
            if out and out[-1][3] is not None:
                r = 0.8 + 1.6 * q; main = cap_mask(out[-1][3], tp, max(0.8, r - 0.4), r)
            else: main = np.zeros((H, W), bool)
            grip = np.zeros((H, W), bool)
        elif F.smear['kind'] != 'can':   # (the weapon's end: within 6 px of its tip, the rest of it fainter, as the haft)
            near = ell_mask(tp[0], tp[1], 6.0, 6.0); grip |= main & ~near; main &= near
        out.append((q, main, grip, tp))
    return [o[:3] for o in out]

MOVES = ('reach', 'hurt', 'sit', 'spellcast')   # the move group's pose clips (the can and strike are tool clips)
HELD_NAMES = {'can': ['lift', 'pour (hit)', 'pour', 'pour', 'back'], 'strike': ['ready', 'wind-up', 'lead', 'strike', 'hit', 'recover']}
_HTGT = {}
def held_target(kind, fac):
    """a one-handed clip's target per facing (PIPELINE 10.3), in the body frame's pixels: the can's, the middle of the watered
    square on the ground (side on the next square ahead, as the axe's stump; facing S below the feet, facing N beyond
    them); the strike's, where the club's tip is on the hit (the mob's chest: the engine jolts it there)"""
    if kind == 'can':
        return {'W': (TARGET_TOP[0], 121.0), 'E': (W - TARGET_TOP[0], 121.0), 'S': (48.0, 138.0), 'N': (48.0, 97.0)}[fac]
    if (kind, fac) not in _HTGT:
        w0 = WEAPON[0]; WEAPON[0] = 'club'
        try:
            i = [k for k, t in enumerate(pose_table(kind, fac)) if t.get('hit')][0]
            F = build('m', fac, (kind, i), 'tee_m', None); tx, ty = F.held['tip']
        finally: WEAPON[0] = w0
        _HTGT[kind, fac] = (round(tx * 2) / 2, round(ty * 2) / 2)
    return _HTGT[kind, fac]

POSE_FACING = {   # (clip, facing, frame): a frame changed for one facing, as AXE_FACING
    # (facing E his upper hand of the cower touched the face's edge: 1 px lower and forward)
    ('hurt', 'E', 2): dict(pro=6.0, hands={'near': (25.5, 75.0, -6.0), 'far': (24.5, 70.5, 6.0)}),
}
def pose_table(kind, fac):
    """a pose clip's frames for a facing: its own key poses where it has them (P1c critic: every facing its own key pose,
    designed for what it must read as from that angle; never the side pose projected), else the side view's"""
    P = POSES[kind]
    if isinstance(P, list): return P
    return P.get(fac) or P['side']

def pose_n(kind): return len(pose_table(kind, 'W'))

def pose_frame(kind, fac, i):
    """a pose clip's frame for a facing. Facing E (from the side view's table) it is W's with the hands and feet swapped (the
    near arm and leg take the far ones' places, their depth turned to the near side): side on facing E the character's
    right hand is the near one, so a right-handed move is never W's mirrored (owner: E is never a flipped W)"""
    src = pose_table(kind, fac); t = dict(src[i], ox=src[i].get('ox', 0.0))
    if fac == 'E' and (isinstance(POSES[kind], list) or 'E' not in POSES[kind]):
        sw = lambda d: {('near' if k == 'far' else 'far'): v for k, v in d.items()} if isinstance(d, dict) else d
        t['hands'] = {k: (x, y, -z) for k, (x, y, z) in sw(t.get('hands', {})).items()}
        for key in ('aim', 'flare', 'bend', 'pro', 'feet', 'legs'):
            if key in t: t[key] = sw(t[key])
    o = POSE_FACING.get((kind, fac, i))
    t = dict(t, **o) if o else t
    if t.get('legs'):
        # a kneel: the back foot pivots onto its toes where it stood (so it does not slide), the shin rises back from the knee on
        # the ground, and the hips sit the thigh's length over that knee: the hips' push (hb) follows from it
        legs = {k: dict(v) for k, v in t['legs'].items()}; hb = t.get('hb', 0.0)
        for which, lg in legs.items():
            hipx = 50.4 if which == 'far' else 48.8
            if lg.get('kneel'):
                toe = (hipx + IDLE_FEET[which][0] - 5.0, ANK_Y + 3.2); ank = (toe[0] + 4.4, toe[1] - 5.2)
                kn = (ank[0] - math.sqrt(max(0.0, 9.0 ** 2 - (117.4 - ank[1]) ** 2)), 117.4); hy_ = HIP_Y + t['dy']
                hb = kn[0] + math.sqrt(max(0.0, 9.4 ** 2 - (kn[1] - hy_) ** 2)) - hipx
                lg.update(kneel_knee=kn, kneel_ank=ank)
        for which, lg in legs.items():
            if 'foot_abs' in lg:
                x_, lift, pz = lg.pop('foot_abs'); hipx = 50.4 if which == 'far' else 48.8; lg['foot'] = (x_ - hipx, lift, pz)   # (the feet stay on their spots: not carried by hb)
        t = dict(t, legs=legs, hb=hb)
    return t

def pose_arms(F, t):
    """side on, a pose clip's arms: each hand at its target (with its depth across the body), the elbow between the
    shoulder's depth and the hand's on the walk's bones (arm_ik3), optionally swung (aim, as the axe's); with no target the
    arm hangs as the idle's"""
    X = F.X; R = F.rig; J = R['J']; nk = F.TW(49.0, 77.0); C = clav_len(F.body)
    pro = t.get('pro', 0.0); pro = pro if isinstance(pro, dict) else {'near': pro, 'far': pro}
    az = t.get('az', (15, 46)); hands = t.get('hands', {})
    # at a hit only the arm that strikes must be near straight (the axe's rule for both arms is for a two-handed chop)
    R['hit_arms'] = ['f' if F.fac == 'W' else 'n'] if (t.get('hit') and F.frame[0] == 'strike') else []
    for which, sx, zz, sh in (('far', 50.6, az[0], -1), ('near', 48.8, az[1], 0)):
        s0 = F.TW(sx - pro.get(which, 0.0), 77.4); s0 = (s0[0], s0[1] - t.get('sr', 0) + t.get('drop', {}).get(which, 0.0))   # (drop: a
        # shoulder let down with the torso's turn, P1c onehand2)
        zs = (1.0 if which == 'near' else -1.0) * math.sqrt(max(0.0, C * C - math.dist(s0, nk) ** 2))   # the shoulder's depth
        if which in hands:
            hx, hy, hz = hands[which]
            # the hand goes toward its target as far as the arm reaches (never stretched)
            reach = ARM_L[0] + ARM_L[1] + ARM_L[2] - 0.4; dd = math.sqrt((hx - s0[0]) ** 2 + (hy - s0[1]) ** 2 + (hz - zs) ** 2)
            if dd > reach:
                f_ = reach / dd; hx, hy, hz = s0[0] + (hx - s0[0]) * f_, s0[1] + (hy - s0[1]) * f_, zs + (hz - zs) * f_
            hc = (hx, hy)
            e0, ze = arm_ik3(s0, zs, hc, hz, ARM_L[0], ARM_L[1] + ARM_L[2], t.get('flare', {}).get(which, 0.0), bend=t.get('bend', {}).get(which, -1))
            if t.get('aim', {}).get(which):   # the elbow swung about the shoulder-to-hand line: the arm turned out of the picture's
                e0, ze = aim_elbow(s0, zs, hc, hz, e0, ze, t['aim'][which]); R['abd'][which[0]] = 1.0   # plane (its true bend tested)
            k = ARM_L[2] / (ARM_L[1] + ARM_L[2]); w0 = (hc[0] - (hc[0] - e0[0]) * k, hc[1] - (hc[1] - e0[1]) * k)
            R['depth'][which[0]] = dict(sho=zs, elb=ze, wri=hz + (ze - hz) * k, hand=hz)
        else:   # hanging, as the idle's (the arm straight down at its shoulder's depth)
            w0 = (s0[0], s0[1] + 19.4); e0 = arm_ik(s0, w0, ARM_L[0], ARM_L[1])
            L = max(1e-6, math.hypot(w0[0] - e0[0], w0[1] - e0[1])); hc = (w0[0] + (w0[0] - e0[0]) / L * ARM_L[2], w0[1] + (w0[1] - e0[1]) / L * ARM_L[2])
            R['depth'][which[0]] = dict(sho=zs, elb=zs, wri=zs, hand=zs)
        w = which[0]; J.update({'sho_' + w: s0, 'elb_' + w: e0, 'wri_' + w: w0, 'hand_' + w: hc})
        arm_part(F, which, (X(s0[0]), s0[1]), (X(e0[0]), e0[1]), (X(w0[0]), w0[1]), (X(hc[0]), hc[1]), zz, sh, abias=0.18 if which == 'near' else 0.0)
    if t.get('tool') and F.fac in ('W', 'E'): held_side(F, t, F.frame[0])

def pose_front(F, t, Fw, back, cx, cdy):
    """facing S or N, a pose clip's arms: the side view's arms turned to the camera (as axe_front: each joint's place in the
    swing plane and its depth across the body). An arm reaching forward of the shoulders is drawn in front of the body and
    head facing S, behind them facing N; one at the side over the torso's edge, as the idle's"""
    A = front_proj(Fw, t, back, cx, cdy); F.afront = A; P = A['P']
    Jw, dep = Fw.rig['J'], Fw.rig['depth']; R = F.rig; J = R['J']
    R['grip'] = {}; R['p3'] = {}; R['proj'] = P
    R['hit_arms'] = [('R' if A['s'] * dep['f']['sho'] > 0 else 'L')] if (t.get('hit') and F.frame[0] == 'strike') else []
    sn = Jw['sho_n']
    for w in 'nf':
        wl = 'R' if A['s'] * dep[w]['sho'] > 0 else 'L'   # the screen's side
        pts = [(Jw[k + '_' + w], dep[w][k]) for k in ('sho', 'elb', 'wri', 'hand')]
        S0, E0, W0, hc = [P(p, z) for p, z in pts]
        J.update({'sho_' + wl: S0, 'elb_' + wl: E0, 'wri_' + wl: W0, 'hand_' + wl: hc})
        R['p3'].update({k + '_' + wl: (p[0], p[1], z) for k, (p, z) in zip(('sho', 'elb', 'wri', 'hand'), pts)})
        # forward of the shoulders or of the hips (bent over, the shoulders come forward over hands that hang in front)
        fwd = max(sn[0], Jw['pelvis'][0]) - Jw['hand_' + w][0]
        if ('near' if w == 'n' else 'far') not in t.get('hands', {}): fwd = 0.0   # a hanging arm hangs at the side
        z = (54 if not back else 16) if fwd > 5.0 else 45   # (facing N behind the legs too: a hand at the ground in front)
        arm_part(F, wl, S0, E0, W0, hc, z, 0, hz=z + 1, hand=(2.7, 2.9, 3.0, 3.2) if fwd > 5.0 else (2.6, 3.0, 2.9, 3.4), fist=not back and fwd > 5.0)
        if back and fwd > 5.0 and t.get('armside'):
            # from behind, an arm swinging forward: its upper arm goes round the side of the back, its outer side showing over
            # the back's edge from the shoulder toward the elbow (as the axe's; P1c onehand2 critic: "armless from behind")
            from scipy import ndimage as ndi
            tor = [p for p in F.parts if p.name == 'torso'][0].mask; r0 = DIM[F.body]['arm_r'][0]
            band = cap_mask(S0, E0, r0 + 0.6, r0) & tor & ~ndi.binary_erosion(tor, iterations=4)
            sl = F.o['sleeve']
            F.add('armside_' + wl, band, (lambda m, s=S0, w=W0, sl=sl: mat_split([(seg_param(s, w)[0] > sl, 's2_skin')] if sl < 1 else [], F.o['top'])(m)),
                  n_limb([S0, E0], [r0 + 0.3, r0], 0.9), 41, contour=2)
    F.casts.append((('arm_L', 'hand_L', 'arm_R', 'hand_R'), 1, 1, ('torso', 'bust'), 1))
    if t.get('tool'): held_front(F, t, Fw, F.frame[0], A, back)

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
    wk = GAITS[kind][fi] if kind in GAITS else None
    tool = axe_frame(F.fac, fi) if kind in SWINGS else pose_frame(kind, F.fac, fi) if kind in POSES else None
    s_ = -1.0 if back else 1.0   # toward the facing is toward the viewer in S (lower on the screen), away in N (higher)
    hip = 0
    if wk: F.dy, F.ox, hip = wk['dy'], float(wk['sho']), wk['hip']   # the bob; the shoulders sway one way, the hips the other
    if kind == 'idle': iv = IDLE[fi]; F.st, F.hdy, F.blink = iv['st'], iv['hd'], bool(iv.get('blink'))
    Fw = None
    if tool:   # the side view's pose turned to the camera (its arms, grip and haft come from the side view's rig)
        Fw = Fig(b, 'W', F.frame, F.oname, None); Fw.tool = tool; side(Fw)
        # the bend at the hips: the chest drops, and comes toward the viewer facing S (away facing N); the hips pushed back go
        # away from the viewer. Front and back the torso shortens by that much above the waist (a negative stretch: front_st)
        F.dy, F.st = tool['dy'], front_st(tool, back)
        lg = tool.get('lag', (0, 0, 0)); F.lag = (0, lg[1], lg[2])   # the hair's and hem's follow-through (no sideways part)
        # (P1c onehand2 critic: from the front and behind the body must carry the move, not the tool alone) the upper body's
        # sway toward the swing (screen px), the hips following, a shoulder dropped (screen side L/R), the face turned
        if kind not in SWINGS or kind in ('rod', 'hoe'):
            F.ox = float(tool.get('sway', 0.0)); hip = tool.get('hipx', 0)
        F.blink, F.hdy, F.face, F.ftilt = bool(tool.get('blink')), tool.get('hdy', 0), tool.get('face'), tool.get('ftilt', 0)
        F.fturn = tool.get('fturn', 0)
    dy = F.dy; cx = 48.0 + F.hox; lx = 48.0 + hip                     # cx: the upper body's middle; lx: the hips'
    hy = F.hy; cdy = dy - F.st                                        # the head's drop; the chest's (the breath lifts it)
    if tool and (kind not in SWINGS or kind in ('rod', 'hoe')) and (tool.get('sway') or tool.get('hipx')):   # a lean to the side: the spine tips, keeping its
        L_ = HIP_Y - 77.0 + F.st; cdy += int(round(L_ - math.sqrt(max(0.0, L_ * L_ - (cx - lx) ** 2))))   # length, so the chest
        # comes down (in whole pixels, as the marks)
    n0 = len(F.stamps)
    prof = HEADF[b]
    hm = poly_mask([(cx - hw, y + hy) for y, hw in prof] + [(cx + hw, y + hy) for y, hw in prof[::-1]]); F.headmask = hm
    # lit from the top left: the left cheek stays in the light, the right turns away (round 1's lower face was shaded on both
    # sides, a pillow)
    F.add('head', hm, 's2_skin', n_ell(cx - 3.0, 54 + hy, 20, 30, 0.35) if not back else n_ell(cx - 3, 46 + hy, 19, 22, 0.55), 50, contour=2, bias=0.06)
    ex = max(hw for _, hw in prof)
    for sg in (-1, 1):
        F.add('ear', ell_mask(cx + sg * ex, 56 + hy, 2.2, 3.8) & ~hm, 's2_skin', n_ell(cx + sg * (ex - 0.8), 55.6 + hy, 2.8, 4.0, 0.6), 49, contour=2)
    nw = d['nw']
    F.add('neck', poly_mask([(cx - nw, 68 + hy), (cx + nw, 68 + hy), (cx + nw + 0.4, 77 + cdy), (cx - nw - 0.4, 77 + cdy)]), 's2_skin',
          n_cap((cx, 68 + hy), (cx, 77 + cdy), nw + 0.4, nw + 0.4, 0.6), 30, contour=0, bias=-0.3)
    tp = TORSOF[b]
    sx = lambda y: cx + (lx - cx) * float(np.clip((y - 84.0) / 12.0, 0, 1))   # the sway's shear from the chest to the hips
    # a tool's pose may raise the shoulders (sr: the shrug of the wind-up): the torso's top rises with them, its waist stays
    sr = tool.get('sr', 0.0) if tool else 0.0
    ty = lambda y: F.TY(y) - sr * float(np.clip((80.0 - y) / 5.4, 0, 1))
    dr_ = tool.get('drop', {}) if (tool and (kind not in SWINGS or kind in ('rod', 'hoe'))) else {}   # (per arm: the right is the far one; facing S on the
    # screen's left, facing N on its right)
    drop = {('L' if not back else 'R'): dr_.get('far', 0.0), ('R' if not back else 'L'): dr_.get('near', 0.0)}
    tyL = lambda y: ty(y) + drop.get('L', 0.0) * float(np.clip((80.0 - y) / 5.4, 0, 1))
    tyR = lambda y: ty(y) + drop.get('R', 0.0) * float(np.clip((80.0 - y) / 5.4, 0, 1))
    tm = poly_mask([(sx(y) - a, tyL(y)) for a, y in tp] + [(sx(y) + a, tyR(y)) for a, y in tp[::-1]])
    if o['bot'] == 'short' and not (tool and tool.get('sit')):   # the shorts' fork between the legs (seated, the lap closes it)
        fb = 102.0 + (dy if kind in POSES else 0)   # (polish: in the moves it drops with the hips: left at 102 under a crouch, the
        # fork turned over into a dark tick up the middle of the hem)
        tm &= ~poly_mask([(lx - 1.4, fb), (lx - 0.5, 98.6 + dy), (lx + 0.5, 98.6 + dy), (lx + 1.4, fb)])
    top, bot, hem = o['top'], o['bottom'], o['hem'] + dy + F.lag[2]
    rules = [(PY >= hem, bot)]
    if o['kind'] == 'crop': rules = [(PY >= hem, 's2_skin'), (PY >= 94.6 + dy, bot)]
    if o.get('belt'): rules.append(((PY >= hem) & (PY < hem + 2.0), o['belt']))
    neck = None
    if not back:
        if o['kind'] == 'crop':   # round 1's scoop neckline, unchanged
            neck = poly_mask([(cx - 7.0, 74.4 + cdy), (cx + 7.0, 74.4 + cdy), (cx + 5.8, 77.6 + cdy), (cx + 3.4, 79.8 + cdy),
                              (cx + 0.8, 80.8 + cdy), (cx - 0.8, 80.8 + cdy), (cx - 3.4, 79.8 + cdy), (cx - 5.8, 77.6 + cdy)])
        elif o['kind'] == 'tee': neck = poly_mask([(cx - 4.6, 74.4 + cdy), (cx + 4.6, 74.4 + cdy), (cx + 2.6, 77.4 + cdy), (cx - 2.6, 77.4 + cdy)])
        else: neck = poly_mask([(cx - 3.6, 74.4 + cdy), (cx + 3.6, 74.4 + cdy), (cx + 0.6, 79.2 + cdy), (cx - 0.6, 79.2 + cdy)])
        rules.insert(0, (neck, 's2_skin'))
    pat = plaid_pattern(cx - 0.5, 75 + cdy, tm & (PY < hem)) if o.get('plaid') else np.zeros((H, W), int)
    if o['kind'] == 'crop':
        pat = np.where(tm & (PY >= hem - 2) & (PY < hem), -1, 0)
        if not back:   # two clean folds: the shadow under the bust, and one pull from the lit armpit toward the middle
            fold = np.zeros((H, W), int)
            for sg in (-1, 1): fold[cap_mask((cx + sg * 8.4, 85.4 + cdy), (cx + sg * 1.2, 86.0 + cdy), 0.6)] = -1
            fold[cap_mask((cx - 11.0, 80.0 + cdy), (cx - 6.0, 83.4 + cdy), 0.5)] = 1
            pat = pat + np.where(tm & (PY < hem - 2), fold, 0)
    else:
        pat = pat + (tee_folds(cx, cdy, tm, hem, o['kind'], b) if not back else tee_folds(cx, cdy, tm, hem, 'back', b))
        if o['kind'] == 'tee' and neck is not None:   # the collar's rib: one shaded ring round the neckline
            from scipy import ndimage as ndi
            pat = pat + np.where(ndi.binary_dilation(neck, iterations=1) & ~neck & tm, -1, 0)
    if back and tool and kind in SWINGS and tool.get('hinge', 0.0) >= 30.0:
        # the hit's squash from behind (P1 b2 critic): the back hunched over the cut, rounded with the arms reaching forward
        # (P1 b2r critic: pointed shoulder corners and a dark V to the waist read as braces: one soft lit arc across the top
        # of the back, and a short spine under it)
        hb_ = np.zeros((H, W), int); inside = tm & (PY < hem)
        hb_[(ell_mask(cx, 82.6 + cdy, 9.0, 3.2) & ~ell_mask(cx, 83.8 + cdy, 8.0, 2.6)) & (PY < 82.6 + cdy) & inside] = 1
        hb_[cap_mask((cx, 82.0 + cdy), (cx, 86.0 + cdy), 0.5) & inside] = -1
        pat = pat + hb_
    jf = np.zeros((H, W), int)
    if o['bot'] == 'long':   # the jeans' seams under the belt (STANDARD 10b): the fly and the front pockets, from behind the pockets
        jb = hem + 2.0
        if not back:
            jf[cap_mask((lx - 0.6, jb + 0.4), (lx - 0.6, jb + 3.4), 0.45)] = -1
            for sg in (-1, 1): jf[cap_mask((lx + sg * 8.8, jb + 0.4), (lx + sg * 5.4, jb + 3.2), 0.45)] = -1
        else:
            for sg in (-1, 1): jf[cap_mask((lx + sg * 2.6, jb + 1.4), (lx + sg * 8.4, jb + 1.4), 0.45)] = -1
        pat = pat + np.where(tm & (PY >= jb), jf, 0)
    # the torso as a rounded volume lit from the top left: lit on the left shoulder, turning away on the right (no pillow rim)
    nt = nmix((0.65, n_ell(cx - 4.0, 82 + dy, 17, 28, 0.85)), (0.35, n_dome(tm, R=6, f=0.6)))
    F.add('torso', tm, mat_split(rules, top), nt, 40, contour=1, pattern=pat)
    if o['kind'] == 'shirt' and not back:   # collar wings
        for sg in (-1, 1):
            F.add('collar', poly_mask([(cx + sg * 0.6, 79.2 + cdy), (cx + sg * 4.8, 74.0 + cdy), (cx + sg * 6.6, 75.6 + cdy), (cx + sg * 2.4, 79.6 + cdy)]),
                  top, n_ell(cx + sg * 3.4, 76 + cdy, 5, 5, 0.4), 42, contour=2, bias=0.25)
        F.stamps.append(('tok', 48, 80 + cdy, [['1']] * 15, False))
    if b == 'f' and not back:   # round 1's modest bust, the fullness low, soft forms blended into the chest
        tn = n_dome(tm, R=6, f=0.6); tn = tn / np.maximum(1e-6, np.linalg.norm(tn, axis=0))
        for sg in (-1, 1):
            bx, by = cx + sg * 4.6, 82.4 + cdy
            bm = (ell_mask(bx, by, 4.8, 3.4) | ell_mask(bx - sg * 0.4, by - 1.8, 4.2, 2.6)) & tm
            nb = n_ell(bx - 1.0, by - 0.8, 5.0, 4.4, 0.8 if o['kind'] != 'crop' else 0.5); nb = nb / np.maximum(1e-6, np.linalg.norm(nb, axis=0))
            br = [(PY < 79.6 + cdy, 's2_skin')] if o['kind'] == 'crop' else []
            wb = o.get('bust_w', 0.7)   # (a soft knit: the form mostly the chest's, so a light cloth is one lit shape, not blobs)
            F.add('bust', bm, mat_split(br, top), wb * nb + (1 - wb) * tn, 41, contour=0, pattern=(plaid_pattern(cx - 0.5, 75 + cdy, bm) if o.get('plaid') else None))
        F.casts.append((('bust',), 0, 1, ('torso',), 1))
        if o['kind'] == 'crop': F.stamps.append(('tok', 47, 77 + cdy, [list(".2"), list(".2"), list("2.")], False))   # round 1's line
    R = F.rig; R['view'] = 'front'; R['held'] = kind == 'idle' if not tool else bool(tool.get('held')); J = R['J']
    if tool: R['smear'] = bool(tool.get('smear')); R['hit'] = bool(tool.get('hit')); R['bend_drop'] = front_drop(tool, back)
    if tool and tool.get('pitch', 0) >= 10: R['neck_drop'] = tool.get('hdy', 0)   # the head bowed: the neck pitched out of the
    # picture's plane (forward, or away from us from behind), so it shows shorter by the head's drop
    J['pelvis'] = (lx, HIP_Y + dy); J['neck'] = (cx, 77.0 + cdy); J['head'] = (cx, 68.0 + hy)
    if tool and tool.get('sit'): R['seat'] = (int(lx - 11), int(lx + 11))   # the seat under the hips
    proj = lambda L, th: L * (math.cos(th) + s_ * FRONT_K * math.sin(th))   # a hanging bone swung th forward, as the screen shows it
    if tool: (axe_front if kind in SWINGS else pose_front)(F, tool, Fw, back, cx, cdy)
    for sg in ((-1, 1) if not tool else ()):
        # the walk's arm swing: the arm turns forward and back at the shoulder (FRONT_SWING_DEG at contact), the elbow bending a
        # little more forward; as depth it foreshortens and shows a little lower toward the viewer. The hand nearer the viewer
        # is lit a little more, the far one shaded
        w = 'LR'[sg > 0]; az = 45
        if wk and ('fa' + w) in wk:   # the run: the side view's swing and bend, seen from the front
            ph, ep = wk['fa' + w]; phi = math.radians(ph); thf = math.radians(ph + ep); a = float(np.clip(ph / 26.0, -1.5, 1.5))
            dz = FRONT_ARM[0] * math.sin(phi) + (FRONT_ARM[1] + FRONT_ARM[2]) * math.sin(thf)   # the hand's depth (+ forward)
            if s_ * dz < -4.0: az = 35   # swung away from the viewer: behind the body where they cross
        else:
            a = wk['a' + w] if wk else 0.0; phi = math.radians(FRONT_SWING_DEG * a); thf = phi + FRONT_FLEX * max(0.0, phi)
        s0 = (cx + sg * (d['arm_x'] - 1.8), 77.4 + cdy)
        e0 = (s0[0] + sg * (1.6 - 0.3 * a), s0[1] + proj(FRONT_ARM[0], phi))
        w0 = (e0[0] + sg * (0.4 - 0.3 * a), e0[1] + proj(FRONT_ARM[1], thf)); hc = (w0[0], w0[1] + proj(FRONT_ARM[2], thf))
        if wk and ('fa' + w) in wk:   # pumping, the forearm swings in toward the chest's middle as it comes forward
            cin = 6.0 * max(0.0, math.sin(thf)) * float(np.clip((ph - 15.0) / 15.0, 0, 1))
            w0 = (w0[0] - sg * cin * 0.8, w0[1]); hc = (hc[0] - sg * cin, hc[1])
            # swung back, the elbow flares out a little and the forearm comes back in behind the hip, as a runner's does: from
            # the front that kink is what shows the bend (P1 critic: straight, the back arm hung to the hip like the idle's)
            fl = FRONT_FLARE * float(np.clip((-ph - 20.0) / 40.0, 0, 1))
            e0 = (e0[0] + sg * fl, e0[1]); w0 = (w0[0] + sg * fl * 0.35, w0[1])
            R.setdefault('twist', {})[w] = cin + fl   # the upper arm turned: the elbow's hinge leaves the picture's line by that much
        vb = s_ * a / 1.5   # + toward the viewer
        r0, r1 = d['arm_r']; am = cap_mask(s0, e0, r0 + 0.3, r0) | cap_mask(e0, w0, r0 - 0.2, r1)
        sl = o['sleeve']; t = seg_param(s0, w0)[0]
        apat = np.where(am & (t > sl - 0.09) & (t <= sl), -1, 0) if sl < 1 else None
        pa = F.add('arm', am, (lambda m, s=s0, w=w0, sl=sl: mat_split([(seg_param(s, w)[0] > sl, 's2_skin')] if sl < 1 else [], top)(m)),
                   n_limb([s0, e0, w0], [r0 + 0.3, r0, r1], 0.9), az, contour=2, pattern=apat, bias=0.21 * vb)
        ph = F.add('hand', ell_mask(hc[0], hc[1], 2.7, 3.1), 's2_skin', n_ell(hc[0], hc[1] - 0.4, 3.0, 3.4, 0.9), az + 1, contour=2, bias=0.15 * vb)
        ph.nocontour = ('arm',)
        pa.limb = ph.limb = w; pa.bones = ph.bones = [s0, e0, w0, hc]
        J.update({'sho_' + w: s0, 'elb_' + w: e0, 'wri_' + w: w0, 'hand_' + w: hc})
    for sg in (-1, 1):
        # the walk's steps, the side view's stride seen from the front: each foot's ground point lies FRONT_K of its depth lower
        # on the screen toward the viewer (S), higher away (N), and holds still in x (the hips sway over it); the free foot lifts
        # with its knee. The screen-left leg steps with the side view's near leg
        w = 'LR'[sg > 0]; sideleg = 'near' if sg < 0 else 'far'
        h0 = (lx + sg * d['leg_x'], HIP_Y + dy)
        if wk and wk.get('run'):
            # the run: the side view's leg (the same pose, lift and knee bend), seen from the front: its thigh and shin turned
            # by the side view's angles, depth showing as height; a planted foot stands on its ground point
            fx, pose, lift = wk['g' + w]
            ay_s = {'heel': ANK_Y - 0.2, 'toe': ANK_Y - 2.4, 'point': ANK_Y - 2.4 - lift}.get(pose, ANK_Y + 0.2 - lift)
            hs = (49.6, HIP_Y + dy); an_s = (49.6 + fx, ay_s); kn_s = leg_ik(hs, an_s, L1=9.4, L2=9.0, fwd=-1)
            th = math.atan2(-(kn_s[0] - hs[0]), kn_s[1] - hs[1]); tsn = math.atan2(-(an_s[0] - kn_s[0]), an_s[1] - kn_s[1])
            contact = pose in ('heel', 'flat', 'toe') and lift <= 0.5
            gy = ANK_Y + s_ * FRONT_K * (-fx)
            ax0 = 48.0 + sg * (d['leg_x'] + 0.4)
            ky_ = h0[1] + proj(FRONT_LEG[0], th)
            a0 = (ax0, gy if contact else ky_ + proj(FRONT_LEG[1], tsn))
            k0 = (h0[0] + (a0[0] - h0[0]) * FRONT_LEG[0] / (FRONT_LEG[0] + FRONT_LEG[1]), ky_)   # on the limb's line (no sideways bend)
            ay = a0[1]; lift = max(0.0, gy - ay) if not contact else 0.0
        elif tool and tool.get('legs') and Fw is not None and getattr(F, 'afront', None):
            # a pose that steps or kneels (the reach's half-kneel): its 3D legs (this facing's own key pose, solved side on)
            # turned to the camera: each joint at its leg's place across the hips (the character's left on the screen's right
            # facing S, its left facing N), depth showing as height
            sl = 'near' if (sg > 0) != back else 'far'; w2 = sl[0]; Jw = Fw.rig['J']; P0_ = F.afront['P']
            P = lambda p, z, P0_=P0_: (P0_(p, z)[0] - (cx - lx), P0_(p, z)[1])   # (the legs hang from the hips, not the swayed shoulders:
            # the hoe's sway with its planted stance broke the pelvis's bones, hoe4 polish)
            zl = (1.0 if sl == 'near' else -1.0) * (d['leg_x'] + 0.4)
            spr = (1.0 if sl == 'near' else -1.0) * tool['legs'].get(sl, {}).get('spread', 0.0)   # (a facing's own key pose: the legs out)
            h0, a0 = P(Jw['hip_' + w2], zl * 0.9), P(Jw['ank_' + w2], zl + spr * 1.3)
            lg_ = tool['legs'].get(sl, {}); ksp = (1.0 if sl == 'near' else -1.0) * lg_.get('kspread', 0.0)
            kf = lg_.get('kfrac', 0.5)
            k0 = P(Jw['knee_' + w2], zl * 0.9 + (zl + spr * 1.3 - zl * 0.9) * kf + ksp)   # (the knee on its leg's line across; kfrac: further
            # toward its foot, the shin nearer upright from the front; kspread: the knee alone out, its foot where it stood)
            # the front view's own bones (FRONT_LEG: the thigh and shin a little shorter than side on): each segment scaled
            k0 = (h0[0] + (k0[0] - h0[0]) * FRONT_LEG[0] / 9.4, h0[1] + (k0[1] - h0[1]) * FRONT_LEG[0] / 9.4)
            a0 = (k0[0] + (a0[0] - k0[0]) * FRONT_LEG[1] / 9.0, k0[1] + (a0[1] - k0[1]) * FRONT_LEG[1] / 9.0)
            pose = Fw.rig['contact'].get(w2) or 'hang'; contact = Fw.rig['contact'].get(w2) is not None
            gy = a0[1]; ay = a0[1]; lift = 0.0
            if contact:   # a planted foot on the ground's own point (as the walk's: its place forward of its hip showing as
                # height), not carried by the shoulders' projection; a foot that pivots onto its toe (the kneel) stays where
                # it stood (the ankle 1.5 px up over it), so neither slides between frames
                hipx = 50.4 if w2 == 'f' else 48.8
                xp = Jw['toe_' + w2][0] + 5.0 if pose == 'toe' else Jw['ank_' + w2][0]
                gy = ANK_Y + s_ * FRONT_K * (hipx - xp)
                a0 = (48.0 + s_ * (zl + spr * 1.3), gy - (1.5 if pose == 'toe' else 0.0)); ay = a0[1]
                L_ = math.dist(k0, a0)
                if L_ > FRONT_LEG[1]:   # (the knee follows the grounded ankle so the shin keeps its length)
                    k0 = (k0[0] + (a0[0] - k0[0]) * (1 - FRONT_LEG[1] / L_), k0[1] + (a0[1] - k0[1]) * (1 - FRONT_LEG[1] / L_))
            if w2 in Fw.rig.get('kneel', {}): F.rig.setdefault('kneel', {})[w] = k0
        else:
            fy, pose, lift = wk['f' + w] if wk else (0.0, 'flat', 0.0)
            depth = -wk[sideleg][0] if wk else 0.0
            if tool:   # the axe's planted stance: the left foot (the side view's near one) ahead, the right behind; the
                # character's left is on the screen's right facing S, its left facing N (a pose clip: its own stance)
                ft = tool.get('feet', AXE_FEET if kind in SWINGS else IDLE_FEET0)
                depth = -ft['near' if (sg > 0) != back else 'far'][0]
                if tool.get('sit'): depth += SIT_THIGH   # seated: the feet forward under the knees
            gy = ANK_Y + s_ * FRONT_K * depth; lift = FRONT_LIFT * lift
            contact = pose in ('heel', 'flat', 'toe')
            ay = gy - lift
            a0 = (48.0 + sg * (d['leg_x'] + 0.4), ay)
            ky = 107.6 + 0.5 * dy + 0.5 * (gy - ANK_Y) - lift
            ky = min(max(ky, a0[1] - 9.6), HIP_Y + dy + 9.4)   # where both bones fit (thigh 8.6, shin 8.8, each within 1 px)
            k0 = ((h0[0] + a0[0]) / 2.0, ky)
            if tool and tool.get('sit'):   # seated: the thigh level toward the facing, so the knee shows a fifth of it off the hip
                k0 = (h0[0] + sg * 0.4, h0[1] + s_ * FRONT_K * SIT_THIGH)
                if tool.get('lap'):   # (LESSONS sit: a lap wider than the hips, two knees together with a 1 px cleft, the shins
                    # below) the thighs spread to the lap's width, the knees in to meet at the middle
                    kx_ = 4.6 if back else 5.6   # (from behind the knees closer: their cleft showed at the seat as a hole)
                    k0 = (lx + sg * kx_, k0[1] if back else h0[1] + LAP[0]); a0 = (lx + sg * 5.2, a0[1])
        J.update({'hip_' + w: h0, 'knee_' + w: k0, 'ank_' + w: a0, 'gnd_' + w: (a0[0], gy)})
        R['contact'][w] = pose if contact else None
        kw = 0.5 if (lift > 1.5 and not contact) else 0.0   # the lifted knee comes toward the viewer: a little rounder, the shin under it foreshortened
        if tool and tool.get('legs') and getattr(F, 'afront', None) and w not in F.rig.get('kneel', {}) and k0[1] - h0[1] < 5.0:
            kw = 0.5   # (a kneel's raised knee, P1c move3: its lit cap over the crease, so one knee reads up and one down)
        lr = 2.2 if (tool and tool.get('lap')) else 0.0   # (the lap: the thighs seen from above-front, broad)
        thm = cap_mask(h0, k0, d['thigh'] + lr, d['thigh'] - 0.8 + kw + lr * 0.6)
        lapf = bool(tool and tool.get('lap') and not back)
        if lapf: thm &= PY <= k0[1] + LAP[1]   # (P1c move3: the lap ends at the knees' front edge, so the shins show below it)
        if tool and tool.get('lap') and back:   # from behind one seat: the thighs joined across the middle (no notch between)
            thm |= (np.abs(PX - lx) <= abs(k0[0] - lx)) & (PY >= h0[1] - 1.0) & (PY <= k0[1] + d['thigh'] + lr) & (np.sign(PX - lx + 0.01) == sg)
        lm = thm | cap_mask(k0, a0, d['shin'] + 0.2 + kw, d['shin'] - 0.6 - 0.4 * kw)
        tl, _, _ = seg_param(h0, a0)
        legmat = mat_split([] if o['bot'] == 'long' else [(tl > 0.34, 's2_skin')], bot)
        if lapf and o['bot'] == 'short':   # (polish: seated in shorts the knees are bare: the shorts end on the lap's top)
            legmat = mat_split([((PY >= k0[1] - LAP[2]) | ~thm, 's2_skin')], bot)
        lpat = np.where(lm & (tl > 0.27) & (tl <= 0.34), -1, 0) if (o['bot'] == 'short' and not lapf) else None
        if kw:   # the lifted knee: from the front its cap catches the light over a shadow where the shin swings back; from
            # behind, the bend's crease
            kn = np.zeros((H, W), int); kx, ky = k0
            if not back:
                kn[ell_mask(kx - 0.6, ky - 0.4, d['shin'] - 1.0, 1.3) & lm] = 1
                kn[(np.abs(PY - (ky + 1.6)) < 0.7) & (np.abs(PX - kx) < d['shin'] - 0.8) & lm] = -1
            else: kn[(np.abs(PY - ky) < 0.7) & (np.abs(PX - kx) < d['shin'] - 0.6) & lm] = -2
            lpat = kn if lpat is None else lpat + kn
        elif o['bot'] == 'long' and not lapf:   # a fold across the inside of the knee (STANDARD 10b): a lit ridge over its crease
            kn = np.where(cap_mask((k0[0] - sg * 0.2, k0[1] - 0.2), (k0[0] - sg * 3.0, k0[1] + 0.6), 0.45) & lm, 1, 0)
            kn[cap_mask((k0[0] + sg * 0.8, k0[1] + 1.0), (k0[0] - sg * 3.6, k0[1] + 2.0), 0.45) & lm] = -1
            lpat = kn if lpat is None else lpat + kn
        if o['bot'] == 'long': lpat = (lpat if lpat is not None else 0) + np.where(lm, jf, 0)   # the fly and pockets run onto the legs
        if lapf:   # seated facing us (move3 critic: it read as standing): the lap's top a flat lit surface, its front edge a
            # shadow over the shins
            lp = np.where(thm & (PY < h0[1] + LAP[3]), 1, 0) - np.where(lm & ~thm & (PY <= k0[1] + LAP[1] + LAP[4]), 1, 0) \
                - np.where(lm & ~thm & (PY <= k0[1] + LAP[1] + 1.0), 1, 0)   # (the front edge's shadow, darkest under it)
            # (polish, the lap reads without the bench: each knee a lit cap at the lap's front edge, the shins in its shadow)
            lp = lp + np.where(ell_mask(k0[0] - 0.4 * sg, k0[1] - 0.6, d['shin'] - 0.4, LAP[5]) & thm, 1, 0)
            if o['bot'] == 'short': lp = lp + np.where(thm & (np.abs(PY - (k0[1] - LAP[2])) < 0.6), -1, 0)   # (the shorts' hem over the knees)
            lpat = lp if lpat is None else lpat + lp
        pl = F.add('leg', lm, legmat, n_limb([h0, k0, a0], [d['thigh'], d['thigh'] - 0.8, d['shin'] - 0.6], 0.8), 20 + (1 if sg > 0 else 0), contour=2, pattern=lpat)
        if tool and tool.get('lap') and back: pl.nocontour = ('leg',)   # (seated, from behind: one seat, no seam between the
        # thighs: it read as a hole in the shorts)
        ax = a0[0]; oy = (gy if contact else ay) - ANK_Y
        # the shoe by the foot's pose: toe up toward the viewer (S heel strike) it looks a little longer; on its toe or hanging,
        # shorter; from behind (N) a raised heel shows its sole. A foot on the ground keeps its sole on the ground point (on its
        # toe, the heel and ankle rise over it)
        ry = {'heel': 3.4, 'toe': 2.5, 'hang': 2.6, 'point': 2.4}.get(pose, 3.0) if not back else {'heel': 2.6, 'toe': 3.2, 'hang': 3.0, 'point': 3.2}.get(pose, 3.0)
        bw = 0.6 if o.get('bare') else 0.0   # a bare foot is smaller than a shoe
        sm = ell_mask(ax + sg * 0.3, 121.4 + oy - ry, 4.4 - bw, ry - 0.5 * bw) | ell_mask(ax, 116.6 + oy - (lift if contact else 0.0), 3.4 - bw, 2.2 - 0.3 * bw)
        sr = 3 if (back and pose in ('toe', 'hang', 'reach', 'point')) else 2
        zsh = 19.5 if (w in F.rig.get('kneel', {}) and not back) else 25   # (a kneeling foot is behind its knee facing S)
        tuck = bool(tool and tool.get('legs') and F.rig.get('kneel') and w not in F.rig['kneel'] and not back and contact)
        if tuck:   # (polish: a kneel's raised knee facing S, its shoe tucked under its upright shin, the toe toward us: as wide as
            # the shin and drawn behind it, so no blob shows below the leg)
            sm = ell_mask(ax, a0[1] + TUCK[0], d['shin'] + TUCK[1], TUCK[2]); zsh = 19.5
        ps = F.add('shoe', sm, sole_mat(o['shoes'], sole=o.get('sole', 's2_sole'), rows=sr), n_ell(ax, 116.8 + oy, 5, 5, 0.9), zsh, contour=2)
        pl.side = ps.side = w   # for the limp check
    F.casts.append((('head', 'ear'), 1, 2, ('neck', 'torso', 'bust', 'collar'), 1))
    F.casts.append((('arm', 'hand'), 1, 1, ('torso', 'bust'), 1))
    if not back: face_front(F, 48.0)
    F.stamps[n0:] = [(st[0], st[1] + F.hox, st[2], st[3], st[4]) + tuple(st[5:]) for st in F.stamps[n0:]]   # the face and chest marks ride the shoulders' sway
    if F.anchor: F.anchor = {k: ([(x + F.hox, y) for x, y in v] if k == 'eyes' else (v[0] + F.hox, v[1])) for k, v in F.anchor.items()}

def face_front(F, cx):
    n0 = len(F.stamps); face_marks(F, cx)
    ft = int(getattr(F, 'fturn', 0))
    if ft:
        F.stamps[n0:] = [(st[0], st[1] + ft) + tuple(st[2:]) for st in F.stamps[n0:]]
        F.anchor = {k: ([(x + ft, y) for x, y in v] if k == 'eyes' else ((v[0] + ft, v[1]) if v else v)) for k, v in F.anchor.items()}
    # the head tipped down (ftilt) or an expression (P1c): the marks only where the head's skin shows, so a cheek's blush or a
    # raised brow never lands on the hair beside or over it (they rode onto her bob as the face tipped down)
    if getattr(F, 'ftilt', 0) or getattr(F, 'face', None) or getattr(F, 'fturn', 0):
        F.stamps[n0:] = [tuple(st[:5]) + ('head',) for st in F.stamps[n0:]]

def face_marks(F, cx):
    f = F.body == 'f'; ir = 'f' if f else 'm'; dy = F.hy + getattr(F, 'ftilt', 0)   # (ftilt: the head tipped down, more crown)
    m = {'a': ir + '1', 'b': ir + '2', 'c': ir + '3'}
    tok = lambda rows: [[(m[ch] if ch in m else ch) for ch in r] for r in rows]
    # round 1's eyes, the upper lid lifted 1 px (lower it read sleepy) so the iris shows one more row; the glint a 2x2 white
    # block set in the pupil's top, dark on two sides (2 px beside the lid and the eye's white it went grey at 1x)
    # her lid is level and its lash flicks out and DOWN at the outer corner (rising toward the temple it read as a scowl at 1x)
    # (r4d critic: her lid still sat heavy at 1x, so it rises 1 px more: the lid one row higher, the iris one row taller under it, its
    # new top row the mid green with the dark rim on the left as below it; the darkest green there read as a thicker lid)
    if f: g = ["LLLLLLL", ".WabbbL", ".WaGGPL", ".WaGGPw", ".WaPPbw", ".wbPPb.", "..cbc.."]
    else: g = [".LLLLL.", "LWaGGPL", ".WaGGPw", ".WaPPbw", ".wbPPb.", "..cbc.."]
    # the eye on the shaded side keeps its iris dark at the bottom (a pale rim under the lid there read as a tear)
    # (r4c: its bottom row darkest too; a mid-blue row there still read as a mark under his eye)
    g2 = g[:5] + [".wbPPb.", "..aaa.."] if f else g[:4] + ["..bPPb.", "..aaa.."]
    ey = 51 if f else 52   # her lid's row
    fs = getattr(F, 'face', None)
    if fs == 'clench':   # (P1c, the LESSONS hurt rule) shut in pain: a clenched > <, not the blink's flat lid (it read as dozing)
        cl = ["LL.....", ".LLL...", "...LLL.", ".LLL...", "LL....."]
        F.stamps.append(('tok', 36, ey + dy, cl, False)); F.stamps.append(('tok', 96 - 36 - 7, ey + dy, cl, True))
    elif F.blink:   # shut: the lid down over the eye, its lash line curving down at the outer corner and in at the inner one
        cl = [".......", ".......", "L.....L", ".LLLLL."] if not f else [".......", ".......", "L......", ".LLLLLL", "......."]
        F.stamps.append(('tok', 36, ey + 1 + dy, cl, False)); F.stamps.append(('tok', 96 - 36 - 7, ey + 1 + dy, cl, True))
    else:
        F.stamps.append(('tok', 36, ey + dy, tok(g), False)); F.stamps.append(('tok', 96 - 36 - 7, ey + dy, tok(g2), True))
    F.eyes = (ey + dy, ey + dy + len(g) - 1)
    F.anchor.update(eyes=[(39.5, ey + dy + 3.5), (56.5, ey + dy + 3.5)], mouth=(48.5, 64.5 + dy))   # (front() adds the sway)
    if f and fs != 'clench':   # her lash flick at each outer corner, out and down
        fy_ = ey + (3 if F.blink else 1) + dy
        F.stamps.append(('tok', 35, fy_, [['L']], False)); F.stamps.append(('tok', 96 - 35 - 1, fy_, [['L']], True))
    bL = ["..lll..", ".l...l."] if f else ["lllllll", "lllll.."]; by_ = 48
    if fs == 'clench': bL, by_ = ["ll.....", ".llll..", "....lll"], 48   # the brows down to the nose
    elif fs in ('wide', 'fear'): by_ = 46                                # the brows up (the impact; the cower's fear)
    F.stamps.append(('tok', 36, by_ + dy, tok(bL), False)); F.stamps.append(('tok', 96 - 36 - 7, by_ + dy, tok(bL), True))
    F.stamps.append(('tok', 48, 59 + dy, [list(".n"), list("nn")], False))
    if fs in ('clench', 'fear'): F.stamps.append(('tok', 45, 64 + dy, [list("rrrrrr"), list("rWWWWr"), list("rrrrrr")], False))   # a grimace, teeth set
    elif fs == 'wide': F.stamps.append(('tok', 46, 63 + dy, [list(".LLL."), list("LrrrL"), list("LrrrL"), list(".LLL.")], False))   # an O
    else: F.stamps.append(('tok', 45, 64 + dy, [list(".rrrrr")] + ([list("..RRR.")] if f else []), False))
    if f:
        k = 'kf'; bl = [[k, k, k], [k, k, '.']]
        if BLUSH: F.stamps.append(('tok', 35, 60 + dy, bl, False)); F.stamps.append(('tok', 96 - 35 - 3, 60 + dy, bl, True))
    else:
        F.stamps.append(('tok', 59, 58 + dy, [list("2."), list("22"), list(".2"), list(".2")], False))

def side(F):
    b = F.body; d = DIM[b]; o = F.o; X = F.X
    kind, fi = F.frame
    tool = getattr(F, 'tool', None) or (axe_frame(F.fac, fi) if kind in SWINGS else pose_frame(kind, F.fac, fi) if kind in POSES else None)
    wk = GAITS[kind][fi] if kind in GAITS else None
    if wk: F.dy, F.hinge, F.pitch = wk['dy'], wk.get('hinge', 0.0), wk.get('pitch', 0.0)
    elif kind == 'idle': iv = IDLE[fi]; F.st, F.hdy, F.blink = iv['st'], iv['hd'], bool(iv.get('blink'))
    elif tool:
        F.dy, F.ox, F.st, F.pitch, F.hdx = tool['dy'], tool['ox'], tool.get('st', 0), tool.get('pitch', 0.0), tool.get('hdx', 0)
        F.hinge, F.hb, F.lag = tool.get('hinge', 0.0), tool.get('hb', 0.0), tool.get('lag', (0, 0, 0))
        F.blink, F.hdy, F.face = bool(tool.get('blink')), tool.get('hdy', 0), tool.get('face')
    dy = F.dy
    hm = poly_mask(F.HP(HEADS[b])); F.headmask = hm
    hcx, hcy = F.hpt(46, 52)
    if F.mir: hcx -= HEAD_SHIFT_E
    F.add('head', hm, 's2_skin', n_ell(hcx, hcy, 21, 24, 0.4), 50, contour=2, bias=0.08 + (HEAD_BIAS_E if F.mir else 0))
    ecx, ecy = F.hpt(54.4, 56.4); ncx, ncy = F.hpt(53.8, 56)
    F.add('ear', ell_mask(ecx, ecy, 2.6, 3.8), 's2_skin', n_ell(ncx, ncy, 3.0, 4.2, 0.7), 51, contour=0)
    nb = [F.T(53.6, 77), F.T(44.2, 77)]; nx0 = 49 + F.ox + F.dh[0]
    nk = [(X(44.8 + F.hox), 68 + F.hy), (X(52.6 + F.hox), 68 + F.hy)] + nb
    F.add('neck', poly_mask(nk), 's2_skin', n_cap((X(nx0), 68 + F.hy), F.T(49, 77), 5, 5, 0.6), 30, contour=0, bias=-0.3)
    tm = poly_mask(F.PT(TORSOS[b]))
    top, bot, hem = o['top'], o['bottom'], o['hem'] + dy + F.lag[2]
    PYl = F.PYl   # the cloth's own height (before the bend at the hips)
    rules = [(PYl >= hem, bot)]
    if o['kind'] == 'crop':
        rules = [(PYl >= hem, 's2_skin'), (PYl >= 94.6 + dy, bot)]
        rules.insert(0, (poly_mask(F.PT([(44, 74.2), (49, 74.2), (46.4, 78.2), (42.4, 80.2), (40.0, 80.4), (40.8, 77.0)])), 's2_skin'))
    if o.get('belt'): rules.append(((PYl >= hem) & (PYl < hem + 2.0), o['belt']))
    po = F.T(48, 75) if (F.hinge or F.hb) else (F.XU(48), 75 + dy)
    pat = plaid_pattern(po[0] - 0.5, po[1], tm & (PYl < hem)) if o.get('plaid') else np.zeros((H, W), int)
    if o['kind'] == 'crop': pat = np.where(tm & (PYl >= hem - 2) & (PYl < hem), -1, 0)
    else:   # a pull from the front armpit to the waist, the shirt bloused over the belt
        def line(p0, p1, v, r=0.55):
            pat[cap_mask(F.T(*p0), F.T(*p1), r) & tm & (PYl < hem)] += v
        line((44.6, 79.4), (46.6, 87.4), -1); line((43.6, 79.8), (45.6, 87.8), 2 if o['kind'] == 'tee' else 1, 0.45)
        line((46.0, o['hem'] - 4.0), (46.4, o['hem'] - 1.0), -1, 0.5); line((51.4, o['hem'] - 3.6), (51.6, o['hem'] - 1.0), -1, 0.5)
        if o['kind'] == 'tee': line((53.4, 80.6), (51.6, 88.4), -1, 0.5)   # and one down the back from the shoulder blade (STANDARD 10b)
    nt = nmix((0.6, n_ell(*F.T(46.0, 82), 9.5, 26, 0.85)), (0.4, n_dome(tm, R=6, f=0.6)))   # round toward the light
    F.add('torso', tm, mat_split(rules, top), nt, 40, contour=1, pattern=pat)
    R = F.rig; R['view'] = 'side'; J = R['J']
    J['pelvis'] = (49.6 + F.hb, HIP_Y + dy); J['neck'] = F.TW(49.0, 77.0); J['head'] = (PIV[0] + F.hox, PIV[1] + F.hy)
    if tool and tool.get('sit'): R['seat'] = (int(F.X(49.6 + F.hb + 7.0)), int(F.X(49.6 + F.hb - 4.0)))   # the seat under the hips
    if tool:
        R['held'] = bool(tool.get('held')); R['smear'] = bool(tool.get('smear')); R['hit'] = bool(tool.get('hit'))
    else: R['held'] = kind == 'idle'
    # the walk's pelvis turns toward the forward foot (+: the near foot ahead), each hip moving up to TWIST_MAX; so at passing the
    # free hip comes forward and its knee clears the planted thigh, with every bone its own length
    twist = float(np.clip(TWIST_K * (wk['far'][0] - wk['near'][0]), -TWIST_MAX, TWIST_MAX)) if wk else 0.0
    for which, hipx, z, sh in (('far', 50.4 + twist, 18, -1), ('near', 48.8 - twist, 22, 0)):
        pose = 'flat'
        if wk: (fx, pose, lift) = wk[which]; ox_ = 49.6 + fx - hipx          # walk and run: placed from the mid-hip
        else: (ox_, lift) = (tool.get('feet', AXE_FEET) if kind in SWINGS else tool.get('feet', IDLE_FEET))[which] if tool else IDLE_FEET[which]
        if not wk and lift > 2.0: pose = 'hang'
        ay = {'heel': ANK_Y - 0.2, 'toe': ANK_Y - 2.4, 'point': ANK_Y - 2.4 - lift}.get(pose, ANK_Y + 0.2 - lift)
        hip = (hipx + F.hb, HIP_Y + dy); ank = (hipx + ox_, ay)   # the hips may push back (hb); the feet stay on their spots
        if tool and tool.get('sit'):   # seated: the thighs level forward to the knees, the shins straight down to the ground
            ank = (hip[0] - SIT_THIGH + ox_, ANK_Y + 0.2)
        lg = (tool.get('legs') or {}).get(which) if tool else None
        if lg and lg.get('kneel'):
            # kneeling (the reach's half-kneel, from pose_frame): the knee on the ground, the shin rising back to the ankle, the
            # foot on its toes where it stood; the hips the thigh's length over the knee
            kn, ank = lg['kneel_knee'], lg['kneel_ank']; pose = 'toe'; lift = 0
            F.rig.setdefault('kneel', {})[which[0]] = kn
        elif lg and 'foot' in lg:   # a step: this foot's place from its hip and its lift (as AXE_FEET), its pose
            ox_, lift, pose = lg['foot']; ay = {'heel': ANK_Y - 0.2, 'toe': ANK_Y - 2.4}.get(pose, ANK_Y + 0.2 - lift)
            ank = (hipx + ox_, ay); kn = leg_ik(hip, ank, L1=9.4, L2=9.0, fwd=-1)
        else: kn = leg_ik(hip, ank, L1=9.4, L2=9.0, fwd=-1)
        free_far = wk is not None and which == 'far' and lift > 2.0   # drawn a little lighter where it crosses in front
        h0, k0, a0 = (X(hip[0]), hip[1]), (X(kn[0]), kn[1]), (X(ank[0]), ank[1])
        th, sn = d['thigh'] - 0.4, d['shin']
        lm = cap_mask(h0, k0, th, th - 0.8) | cap_mask(k0, a0, sn, sn - 0.6)
        def legmat(m, h0=h0, k0=k0, a0=a0, th=th, sn=sn):
            t1, _, _ = seg_param(h0, k0); t2, _, _ = seg_param(k0, a0)
            on_shin = cap_mask(k0, a0, sn, sn - 0.6) & ~cap_mask(h0, k0, th, th - 0.8)
            tt = np.where(on_shin, 0.5 + 0.5 * t2, 0.5 * t1)
            return mat_split([] if o['bot'] == 'long' else [(tt > 0.34, 's2_skin')], bot)(m)
        lpat = None
        if o['bot'] == 'long':   # the jeans crease behind the knee (STANDARD 10b)
            lpat = np.where(cap_mask((X(kn[0] + 1.2), kn[1] - 0.2), (X(kn[0] + 3.4), kn[1] + 1.0), 0.45) & lm, -1, 0)
        F.add('leg_' + which, lm, legmat, n_limb([h0, k0, a0], [th, th - 0.8, sn - 0.6], 0.8), z, contour=2, shift=0 if free_far else sh, pattern=lpat)
        ax, ay = ank
        heel, toe = {'flat': ((ax + 2.0, ay + 2.4), (ax - 5.0, ay + 3.0)),
                     'heel': ((ax + 2.2, ay + 2.8), (ax - 4.4, ay + 0.0)),     # heel down, toe up (the front foot at contact)
                     'toe': ((ax + 1.8, ay + 1.4), (ax - 4.4, ay + 5.2)),      # heel up, on the toe (pushing off)
                     'point': ((ax + 1.8, ay + 1.4), (ax - 4.0, ay + 5.4)),    # in the air, the toe pointed down (the run's push-off)
                     'hang': ((ax + 2.0, ay + 0.8), (ax - 3.8, ay + 3.8)),     # in the air, the toe hanging
                     'reach': ((ax + 2.2, ay + 2.4), (ax - 4.6, ay + 1.4))}[pose]   # reaching forward, the toe up
        if not wk and 0.5 < lift <= 2.0: heel = (ax + 2.0, ay + 1.4); toe = (ax - 4.6, ay + 3.4)
        w = which[0]; J.update({'hip_' + w: hip, 'knee_' + w: kn, 'ank_' + w: ank, 'heel_' + w: heel, 'toe_' + w: toe})
        R['contact'][w] = pose if (pose in ('heel', 'flat', 'toe') and lift <= 0.5) else None
        bw = 0.4 if o.get('bare') else 0.0   # a bare foot is smaller than a shoe
        sm = cap_mask((X(heel[0]), heel[1]), (X(toe[0]), toe[1]), 2.7 - bw, 2.3 - bw) | ell_mask(X(ank[0]), ank[1] + 0.8, 2.8 - bw, 2.4 - bw)
        F.add('shoe_' + which, sm, sole_mat(o['shoes'], sole=o.get('sole', 's2_sole')), n_cap((X(heel[0]), heel[1] - 1.4), (X(toe[0]), toe[1] - 1.4), 3.6, 3.2, 0.9), z + 1, contour=2,
              shift=0 if free_far else sh)
    if o['bot'] == 'short' and not wk:
        # (polish, the base body: standing, the far leg showed a 1 px sliver of its shorts between the two legs' outlines at the
        # back of the hem, a 1x3 tick; the shorts are one garment, so that sliver joins the near leg's shorts)
        pn = [p for p in F.parts if p.name == 'leg_near'][0]; pf = [p for p in F.parts if p.name == 'leg_far'][0]
        vis = (pf.mat(pf.mask) == MAT_ID[bot]) & ~pn.mask
        for y in np.nonzero(vis.any(axis=1))[0]:
            xs = np.nonzero(vis[y])[0]; xn = np.nonzero(pn.mask[y])[0]
            if 0 < len(xs) <= 2 and len(xn) and min(abs(xs[0] - xn[-1]), abs(xn[0] - xs[-1])) <= 1: pn.mask[y, xs] = True
    if tool and kind not in SWINGS: pose_arms(F, tool)
    elif tool:
        axe(F, tool, dy)
        if R['smear']: F.smear = smear_fan(F, axe_frame(F.fac, fi - 1), tool)
        if tool.get('chips'): F.chips = chips_of(F, tool)
    else:
        for which, sx, z, sh in (('far', 50.6, 15, -1), ('near', 48.8, 46, 0)):
            s0 = F.TW(sx, 77.4)   # (the run's lean and the idle's breath carry the shoulders)
            if wk:   # the walk and run: swung at the shoulder, the elbow bending forward (W faces -x)
                ph, ep = (math.radians(v) for v in wk[which[0] + 'h'])
                e0 = (s0[0] - ARM_L[0] * math.sin(ph), s0[1] + ARM_L[0] * math.cos(ph))
                w0 = (e0[0] - ARM_L[1] * math.sin(ph + ep), e0[1] + ARM_L[1] * math.cos(ph + ep))
            else:
                w0 = (s0[0], s0[1] + 19.4)   # idle: round 1's arms, straight down
                e0 = arm_ik(s0, w0, ARM_L[0], ARM_L[1])   # the elbow points back
            L = max(1e-6, math.hypot(w0[0] - e0[0], w0[1] - e0[1])); hc = (w0[0] + (w0[0] - e0[0]) / L * ARM_L[2], w0[1] + (w0[1] - e0[1]) / L * ARM_L[2])
            J.update({'sho_' + which[0]: s0, 'elb_' + which[0]: e0, 'wri_' + which[0]: w0, 'hand_' + which[0]: hc})
            arm_part(F, which, (X(s0[0]), s0[1]), (X(e0[0]), e0[1]), (X(w0[0]), w0[1]), (X(hc[0]), hc[1]), z, sh, abias=0.18 if which == 'near' else 0.0)
    F.casts.append((('head', 'ear'), 1 if not F.mir else -1, 2, ('neck', 'torso'), 1))
    F.casts.append((('arm_near', 'hand_near'), 1 if not F.mir else -1, 1, ('torso',), 1))
    f = b == 'f'; ir = 'f' if f else 'm'
    m = {'a': ir + '1', 'b': ir + '2', 'c': ir + '3'}
    # round 1's profile eye; the glint is 2 px inside the iris (beside the white it vanished)
    g = (["L....", "LLLLL", "aGPW.", "aGPw.", "bPb..", "cb..."] if f else [".....", ".LLLL", "aGPW.", "aGPw.", "bPb..", "cb..."])
    if F.blink: g = ([".....", ".....", ".....", "LLLL.", "L....", "....."] if f else [".....", ".....", ".....", ".LLLL", "L....", "....."])
    fs = getattr(F, 'face', None)
    if fs == 'clench': g = [".....", "..LLL", "LL...", "..LLL", ".....", "....."]   # a clenched <, toward the nose
    F.hstamp(37, 52, [[(m[ch] if ch in m else ch) for ch in r] for r in g], tag='eye', at=(2.0, 3.5))
    if fs == 'clench': F.hstamp(37, 48, [list("...ll"), list(".lll."), list("ll...")])
    else: F.hstamp(37, 48 if fs not in ('wide', 'fear') else 46, [list(".lll."), list("l....")] if f else [list("lllll"), list("llll.")])
    if fs in ('clench', 'fear'): F.hstamp(37, 63, [list("rrrr"), list("rWWr"), list("rrrr")], tag='mouth', at=(2.0, 1.5))
    elif fs == 'wide': F.hstamp(37, 63, [list(".LL"), list("Lrr"), list("Lrr"), list(".LL")], tag='mouth', at=(1.5, 2.0))
    else: F.hstamp(38, 64, [list("rrr")] + ([list("RR.")] if f else []), tag='mouth', at=(1.5, 0.5))
    if f and BLUSH: F.hstamp(41, 60, [['kf', 'kf', 'kf'], ['kf', 'kf', '.']])

# ---------------------------------------------------------------- hair (round 1's styles), on the same lock machinery
class HC:
    """a hair context on a style-2 head (the hair2x helpers take any object with these); shapes follow the head's offset and pitch"""
    def __init__(s, F):
        # follow-through (F.lag): the hair drawn a whole pixel off the head (x in W's coordinates, + back; y + down), its skull
        # carried with it, while it settles a frame after the body stops
        lx, ly = int(F.lag[0]), int(F.lag[1]); s.lx, s.ly = (-lx if F.mir else lx), ly
        s.F = F; s.fac, s.mir, s.side, s.hy, s.ox = F.fac, F.mir, F.side, F.hy + ly, F.hox + lx
        s.skull = F.headmask if not (lx or ly) else np.roll(np.roll(F.headmask, ly, 0), s.lx, 1)
        s.parts = []; s.stamps = []; s.casts = []
        from scipy import ndimage as ndi
        s.dist = ndi.distance_transform_edt(~s.skull)
    def hp(s, x, y):
        x2, y2 = s.F.hpt(x, y); return x2 + s.lx, y2 + s.ly
    def X(s, x): return W - (x + s.ox) if s.mir else x + s.ox
    def P(s, pts, dy=0): return [s.hp(x, y + dy) for x, y in pts]
    def poly(s, pts): return poly_mask(s.P(pts))
    def ell(s, cx, cy, rx, ry): x, y = s.hp(cx, cy); return ell_mask(x, y, rx, ry)
    def nell(s, cx, cy, rx, ry, f=0.8): x, y = s.hp(cx, cy); return n_ell(x, y, rx, ry, f)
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
    if frame[0] in SWINGS: HEAD[0] = frame[0]
    F = Fig(body, fac, frame, outfit, hair)
    if F.side: side(F)
    else: front(F, back=fac == 'N')
    if hair: HAIRS[hair](F)
    return F

# a swing's smear (r4e critic: a hard steel crescent read as an object, a sickle blade standing up off the axe head): a soft fan
# of motion in pale, desaturated tones, never the tool's own colour and never a hard edge. It is the ground the axe swept since
# the frame before, so it trails BEHIND the head along its real path (with the haft level after a fall, it sweeps from above
# down to the head and the haft): the head's sweep a band as wide as the head, the haft's a fainter fan inside it, fading out
# toward the frame before and stepping down to nothing at every edge. Translucent, on empty pixels only (behind the figure),
# so it reads over any ground. A general rule for every tool (STANDARD 8)
SMEAR_RGB = ((206, 206, 198), (216, 216, 208), (226, 226, 218), (236, 236, 230))   # pale, desaturated: its tail to its brightest
SMEAR_A = (56, 100, 144, 188)                                                     # and how solid each step is (of 255)
SMEAR_N = 24        # the in-between poses sampled over the sweep
SMEAR_HAFT = 0.35   # the haft's sweep, against the head's

def smear_fan(F, t0, t1):
    """the strike's smear: the axe's in-between poses from the frame before (t0) to this one (t1), the grip moving straight and
    the haft turning the short way (as the swing check sees it). Returns dict(poses=[(grip, dir, s)], path=[the head's middle])
    in W's coordinates, s from 0 (the frame before) toward 1 (this frame)"""
    (g0, d0), (g1, d1) = axe_pose(t0), axe_pose(t1)
    a0 = math.atan2(d0[1], d0[0]); da = (math.atan2(d1[1], d1[0]) - a0 + math.pi) % (2 * math.pi) - math.pi
    poses = []
    for k in range(SMEAR_N + 1):
        q = k / SMEAR_N; a = a0 + da * q
        poses.append(((g0[0] + (g1[0] - g0[0]) * q, g0[1] + (g1[1] - g0[1]) * q), (math.cos(a), math.sin(a)), q))
    return dict(poses=poses, path=[axe_head_c(g, d) for g, d, _ in poses])

def arm_smear(F):
    """facing N the axe's sweep is behind the head (its pale trail read as a puff on the crown, P1 b2 critic): the strike's
    smear is the arms', the elbows sweeping down past the sides of the head and shoulders from the frame before to this one
    (each arm's in-between poses, its joints moving straight), behind the figure. Returns dict(v: each pixel's latest
    in-between, 0 to 1, cover: every pixel an in-between covers)"""
    i = F.frame[1]; Fp = build(F.body, F.fac, (F.frame[0], i - 1), F.oname, F.hair)
    J0, J1 = Fp.rig['J'], F.rig['J']; r0, r1 = DIM[F.body]['arm_r']; v = np.zeros((H, W)); cover = np.zeros((H, W), bool)
    lerp = lambda a, b, q: (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)
    for k in range(SMEAR_N):
        q = k / SMEAR_N
        for w in 'LR':
            s0, e0, w0 = [lerp(J0[n + '_' + w], J1[n + '_' + w], q) for n in ('sho', 'elb', 'wri')]
            m = cap_mask(s0, e0, r0 + 0.3, r0) | cap_mask(e0, w0, r0 - 0.2, r1)
            v = np.where(m, np.maximum(v, q ** 2.0), v); cover |= m
    return dict(v=v, cover=cover)

def smear_level(F, dx=0, vis=None):
    """each pixel's step of the smear: -1 none, 0 (the faintest) to 3: the latest in-between pose that covered it (the head
    fully, the haft at SMEAR_HAFT) fading out toward the frame before; its outermost ring a step fainter, so it has no edge.
    The frame is a window on the scene: where the smear runs past the frame's border it is cut, not ringed (the v2 tool cell
    has room past the body's frame: pl2x draws the rest there, with dx, the window moved so the smear shows dx px right).
    vis (front and back): where it can show. There the body hides much of the sweep (facing N all but its start, over the
    crown), so the fade runs over the part that shows: from the faintest step where it starts to the brightest where it goes
    out of sight (P1 axe: facing N the q-squared fade left 12 faint px, no smear to read)"""
    from scipy import ndimage as ndi
    lv = np.full((H, W), -1)
    if not F.smear: return lv
    v = np.zeros((H, W))
    if not F.side:
        P0 = F.afront['P']; A = dict(F.afront, P=lambda p, z: (P0(p, z)[0] + dx, P0(p, z)[1]))
    if 'held' in F.smear:   # a one-handed tool's sweep: its business part fully, its grip as the axe's haft
        for q, main, grip in held_sweep(F, dx):
            w = q ** 2.0; v = np.where(main, np.maximum(v, w), np.where(grip, np.maximum(v, w * SMEAR_HAFT), v))
    prev = None
    for g, d, q in F.smear.get('poses', [])[:-1]:   # (the last pose is the axe as drawn)
        if F.side: head, _, haft, tip_, butt_ = axe_shape(F, (g[0] + (-dx if F.mir else dx), g[1]), d); bt = ((F.X(butt_[0]), butt_[1]), (F.X(tip_[0]), tip_[1]))
        else:
            kw = dict(F.afront.get('kw', {}))
            # facing S the sweep comes down the face toward the camera: tapered, narrow where it starts at the crown and as
            # wide as the axe head where it ends (P1 b2 critic: an even pale band over the face read as glare or a veil)
            if F.fac == 'S': kw['hs'] = kw.get('hs', 1.0) * (0.3 + 0.7 * q)
            s = axe_front_shape(A, g, d, **kw); head, haft = s['head'], s['haft']; bt = (s['butt'], s['tip'])
            if F.fac == 'S': haft = haft & (cap_mask(s['butt'], s['tip'], 0.6 + 1.2 * q) | head)
        if F.frame[0] == 'rod':   # (P1e polish: the thin rod left a line per in-between pose, a striped paper fan: its sweep is
            # filled between one pose and the next, so it fades softly from the frame before to this one)
            if prev is not None: haft = haft | poly_mask([prev[0], prev[1], bt[1], bt[0]])
            prev = bt
        w = q ** 2.0; hw, fw = TOOL_HEADS[F.frame[0]].get('smear', (1.0, SMEAR_HAFT)) if F.frame[0] in SWINGS else (1.0, SMEAR_HAFT)
        v = np.where(head, np.maximum(v, w * hw), np.where(haft, np.maximum(v, w * fw), v))
    if not F.side and F.fac == 'S' and getattr(F, 'eyes', None):   # faintest over the eyes, so they read through it
        y0, y1 = F.eyes; v = np.where((PY >= y0 - 1) & (PY <= y1 + 1), v * 0.3, v)
    def fade(v):
        if vis is None: return v
        seen = (v > 0) & vis
        if not seen.any(): return v
        lo, hi = float(v[seen].min()), float(v[seen].max())
        return np.where(v > 0, 0.1 + 0.9 * (v - lo) / max(1e-6, hi - lo), 0.0)
    # the axe's sweep and (facing N) the arms', each faded over the part of it that shows
    v = fade(v)
    if 'v' in F.smear: v = np.maximum(v, fade(F.smear['v']))
    lv = np.where(v >= 0.1, np.minimum(3, (v * 4).astype(int)), -1)
    on = lv >= 0
    rim = on & ~ndi.binary_erosion(on, structure=np.ones((3, 3), bool), border_value=1)
    lv = np.where(rim, lv - 1, lv)
    if F.frame[0] in SWINGS and TOOL_HEADS[F.frame[0]].get('rim', 1) > 1:   # (pick2 critic: the pick's narrow point swept a thin bright
        # outer band that ended at its hook, a scythe: the next ring in steps down too, so the palest sits inside the head's band)
        rim2 = on & ~rim & ~ndi.binary_erosion(on, structure=np.ones((3, 3), bool), iterations=2, border_value=1)
        lv = np.where(rim2, np.maximum(lv - 1, 0), lv); lv = np.where(rim, np.minimum(lv, 1), lv)
    # and the ring that is then outermost is never the brightest step (the arms' sweep from behind can end at its brightest
    # where the figure cuts it)
    on = lv >= 0
    rim = on & ~ndi.binary_erosion(on, structure=np.ones((3, 3), bool), border_value=1)
    return np.where(rim, np.minimum(lv, 2), lv)

def smear_where(F, a):
    """the smear's steps and where it lies OVER the drawn figure (a: the frame drawn without it). Side on and facing N it
    is behind the figure (it shows only on empty pixels). Facing S the axe comes down in front of the body, so its trail
    lies over whatever is behind the tool (the face, the chest: not the arms and hands, nor the tool itself), still
    translucent, so the figure reads through it"""
    if F.side: return smear_level(F), np.zeros((H, W), bool)
    free = a[..., 3] == 0; cand = np.zeros((H, W), bool)
    if F.fac == 'S':
        zt = np.full((H, W), -1e9); tool = np.zeros((H, W), bool)
        for p in sorted(F.parts, key=lambda p: p.z):
            zt[p.mask] = p.z; tool = np.where(p.mask, p.name in TOOL_PARTS, tool)
        cand = (a[..., 3] > 0) & ~tool & (zt < FRONT_Z['S']['haft'])
        if 'held' in F.smear: cand[:] = False   # (onehand3 critic: a one-handed weapon's smear over the chest read as a pale patch on
        # the plaid and the crop top: it lies only where the figure doesn't)
        if 'held' in F.smear:   # (a one-handed swing's arm crosses the chest: the arms and their outlines stay solid)
            from scipy import ndimage as ndi
            arms = np.zeros((H, W), bool)
            for p in F.parts:
                if p.name.startswith(('arm', 'hand')): arms |= p.mask   # (and the other arm's, which it passes over)
            cand &= ~ndi.binary_dilation(arms, iterations=1)
    lv = smear_level(F, vis=free | cand)
    return lv, (lv >= 0) & cand

def smear_mask(F, level=0):
    """the smear's pixels at or above a step"""
    return smear_level(F) >= level

# wood chips off the cut at a hit (r4e critic: 1 px yellow specks read as sparks): 2 px chips in the target's own browns, thrown
# up and away from the cut, then further out and starting to fall a frame later
CHIP_RGB = {'HL': ((164, 124, 82), (164, 124, 82), (164, 124, 82), (110, 80, 52)),   # the hoe's clods: the soil's lit brown and its
            'HD': ((122, 90, 58), (92, 66, 42), (92, 66, 42), (26, 14, 8)),     # dark, a step brighter than the soil so they read on
            # olive ground (hoe2 critic, STANDARD 8 r4e item 2)
            'PS': ((255, 252, 236), (255, 236, 160), (255, 236, 160), (255, 252, 236)),   # the pick's spark on the hit (a step brighter: pick2b)
            'PL': ((150, 138, 116), (150, 138, 116), (150, 138, 116), (94, 84, 72)),   # the pick's: the rock's lit stone and its
            'PD': ((112, 100, 84), (74, 66, 58), (74, 66, 58), (24, 22, 26)),         # shade (a warm stone, so the steel point reads
            # against it: grey on grey it was lost, pick2 critic)
            'L': ((176, 140, 92), (176, 140, 92), (176, 140, 92), (128, 94, 58)),   # fresh-cut wood: lit, with one shaded pixel
            'D': ((128, 94, 58), (92, 62, 38), (92, 62, 38), (26, 14, 8))}        # bark: the stump's side, its dark edge, and its
            # lit pixel a step up (P1 rollout note: a dark chip read as a hole over dark ground)
CHIPS_HOE = {1: [(-12, -4, 'L'), (-9, -11, 'D'), (-4, -15, 'L'), (-13, -9, 'D'), (-6, -6, 'L')],   # the hoe's clods: thrown
             2: [(-11, -1, 'L'), (-12, -14, 'D'), (-5, -19, 'L'), (-14, -7, 'D'), (-7, -10, 'L')]}  # ahead, clear of its haft
CHIPS = {1: [(-15, -3, 'L'), (-14, -10, 'D'), (7, -5, 'L'), (11, -10, 'D'), (3, -16, 'L')],    # at the hit: off the cut (x, y
         2: [(-17, -1, 'L'), (-17, -14, 'D'), (10, -7, 'L'), (15, -10, 'D'), (5, -20, 'L')]}   # from it); a frame later: further
                                                                                              # out, the low ones falling
# front and back the chips fly out to the sides, clear of the legs (S) or of the body hiding the cut (N)
CHIPS_FRONT = {'S': {1: [(-16, -3, 'L'), (-13, -9, 'D'), (13, -5, 'L'), (17, -9, 'D'), (-4, 5, 'L')],
                     2: [(-20, -1, 'L'), (-17, -13, 'D'), (17, -3, 'L'), (21, -12, 'D'), (-5, 9, 'L')]},
               # facing N the cut is behind the body: the chips are thrown UP, past the shoulders and the head (P1 b2 critic), so
               # they read as coming off the stump in front of him
               'N': {1: [(-19, -22, 'L'), (21, -24, 'D'), (-23, -32, 'L'), (26, -36, 'D'), (-22, -12, 'L')],
                     2: [(-22, -26, 'L'), (25, -29, 'D'), (-26, -41, 'L'), (29, -44, 'D'), (-25, -8, 'L')]}}

# the hoe's clods front and back: facing S as the others; from behind (hoe3 critic: thrown up past the head as the axe's chips)
# flicked out past the hips, at shoulder height or lower
CHIPS_FRONT_HOE = {'S': CHIPS_FRONT['S'],
                   'N': {1: [(-23, -12, 'L'), (22, -13, 'D'), (-27, -5, 'L'), (26, -6, 'D'), (-22, 3, 'L')],
                         2: [(-26, -10, 'L'), (25, -11, 'D'), (-31, -1, 'L'), (30, -2, 'D'), (-25, 7, 'L')]}}   # (hoe4: wider,
# clear of the swayed body)

CHIP_SIZE = {'pick': 3, 'hoe': 3, 'axe': 3}   # a chip's side in px per tool (the axe's 3 too at P1e: 2 px specks vanished at play scale)
def chip_pixels(x, y, kind, cs=2):
    """a chip's pixels (x, y, q): q the step of its colours (0-2 lit, 3 the shade bottom right); the spark ('S') a 4 px plus
    of light, its middle the brightest (q 0) and its arms q 1"""
    x0 = int(math.floor(x - cs / 2.0)); y0 = int(math.floor(y - cs / 2.0))
    if kind == 'S':
        return [(x0 + i, y0 + j, 0) for i in (0, 1) for j in (0, 1)] + [(x0 - 1, y0, 1), (x0 + 2, y0 + 1, 1), (x0 + 1, y0 - 1, 1), (x0, y0 + 2, 1)]
    out = []
    for j in range(cs):
        for i in range(cs):
            out.append((x0 + i, y0 + j, 3 if (i == cs - 1 and j == cs - 1) else (0 if i < cs - 1 and j < cs - 1 else 2)))
    return out

def chips_of(F, t):
    """where the chips fly at a hit (r4e), from the cut: where the blade goes into the target's top (W's coordinates side on,
    the screen's front and back)"""
    if not F.side:
        tx, ty = axe_target(F.fac, HEAD[0])
        out = [(tx + x, ty - 0.5 + y, kind) for x, y, kind in (CHIPS_FRONT_HOE if HEAD[0] == 'hoe' else CHIPS_FRONT)[F.fac][t['chips']]]
        if HEAD[0] == 'pick': out.append((tx, ty - 3.0, 'S'))   # (the pick's spark on the hit and a frame longer: pick2b, at 1x it
        # barely showed)
        return out
    (gx, gy), (ux, uy) = axe_pose(t); nx, ny = uy, -ux
    bu, bv = TOOL_HEADS[HEAD[0]]['bite']; bx = gx + (TL() + bu) * ux + bv * nx; cy = TOP_Y[HEAD[0]] - 0.5
    sp = [(bx, cy - 3.0, 'S')] if HEAD[0] == 'pick' else []   # (the pick's spark on the hit and the frame after, at its point)
    return sp + [(bx + x, cy + y, kind) for x, y, kind in (CHIPS_HOE if HEAD[0] == 'hoe' else CHIPS)[t['chips']]]

def stamp_skip(F):
    """the parts the face and chest marks must not paint over: with a tool in the frame, the tool and the arms and hands that
    hold it (P1 axe: facing S the nose was drawn on the haft crossing the face, and the chest's middle line down the haft
    and the hands); none otherwise"""
    if not any(p.name in TOOL_PARTS for p in F.parts): return ()
    return tuple({p.name for p in F.parts if p.name in TOOL_PARTS or p.name.startswith(('arm', 'hand'))})

def draw(body, fac, frame, outfit, hair, F=None):
    F = F or build(body, fac, frame, outfit, hair)
    im = render(F.parts, [(st[1], st[2], st[3], st[4]) + tuple(st[5:6]) for st in F.stamps], F.casts + [(('hair',), 1 if not F.mir else -1, 2, ('head', 'ear'), 1)], bold=True,
                stamp_skip=stamp_skip(F))
    im = bolden(im)
    if F.smear or F.chips or F.slit is not None:
        a = np.array(im); free = a[..., 3] == 0
        if F.smear:   # behind the figure: translucent pale steps, no outline (facing S, over the body too: see smear_where)
            lv, over = smear_where(F, a)
            for k in range(4):
                sel = (lv == k) & free; a[sel] = SMEAR_RGB[k] + (SMEAR_A[k],)
                sel = (lv == k) & over; al = SMEAR_A[k] / 255.0
                a[sel, :3] = np.round(np.array(SMEAR_RGB[k]) * al + a[sel, :3] * (1 - al)).astype(np.uint8)
        if F.slit is not None:   # where a sunk blade goes into the target: the cut's shadow
            a[F.slit & free] = (26, 14, 8, 255)
            if F.lip is not None: a[F.lip & free] = CHIP_RGB['HL'][0] + (255,)
        if F.chips:   # chips over empty pixels: 2 px (the axe), 3 px for the pick's and hoe's (pick2 critic: 2 px specks vanished at
            # play scale); the pick's spark a 4 px flash
            pre = {'pick': 'P', 'hoe': 'H'}.get(F.frame[0], ''); cs = CHIP_SIZE.get(F.frame[0], 2)
            for x, y, kind in F.chips:
                rgb = CHIP_RGB[pre + kind]
                for xx, yy, q in chip_pixels(F.X(x), y, kind, cs):
                    if 0 <= xx < W and 0 <= yy < H and a[yy, xx, 3] == 0: a[yy, xx] = rgb[q] + (255,)
        im = Image.fromarray(a, 'RGBA')
    return im

# ---------------------------------------------------------------- the arm check (no arm clipping)
BODY_OCC = ('torso', 'bust', 'collar', 'neck', 'leg', 'shoe', 'leg_near', 'leg_far', 'shoe_near', 'shoe_far')   # may hide an arm's root
TOOL_PARTS = ('haft', 'axehead', 'canbody', 'canspout', 'canrose', 'canhandle', 'canback', 'grip', 'guard', 'blade', 'club')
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
        # facing N an arm reaching forward goes away from the camera: past the shoulder it may pass behind the head and the
        # body to the hand in front (the hand drawn behind them), which is cover, not clipping
        away = F.fac == 'N' and hasattr(F, 'afront') and parts[ih].z < 30
        if away and hand_vis.sum() >= 3 and __import__('re').fullmatch(r'[bn]*[vn]*[bhn]*[vn]*', sc):   # (and the hand showing again past them)
            pass
        elif hand_vis.sum() >= 3:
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
        # facing S an arm raised in front of the face lies over it, nearer than the head (and outlined, below): only an arm level
        # with the head or behind it may not touch the face. Facing N there is no face, and an arm reaching forward is behind
        # the head as it should be
        reach_n = F.fac == 'N' and hasattr(F, 'afront')   # (a tool held out in front, seen from behind)
        tq = vis_own if F.side else vis_own & np.isin(pid, [q for q in own if parts[q].z <= hz_])
        touch = int((tq & ndi.binary_dilation(face, structure=cross)).sum()) if not reach_n else 0
        behind = int((vis_own & ndi.binary_dilation(headm, structure=cross) & np.isin(pid, [q for q in own if parts[q].z < hz_])).sum()) if not reach_n else 0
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
    tm = np.zeros((H, W), bool); hm = np.zeros((H, W), bool); sm = np.zeros((H, W), bool); tf = np.zeros((H, W), bool)
    hv = np.zeros((H, W), bool)
    for i, p in enumerate(parts):
        if p.name in TOOL_PARTS: tm |= pid == i; tf |= p.mask   # the tool as it shows (not where a hand covers the grip), and whole
        elif p.name in ('head', 'ear', 'hair'): hm |= p.mask
        elif p.name.startswith('shoe'): sm |= p.mask
        elif p.name.startswith('hand'): hv |= pid == i
    if not tm.any(): return []
    if F.frame[0] not in SWINGS:
        # a one-handed tool (P1c): held on its own arm's side (the centre-line rule is for two-handed tools). Side on it keeps
        # 2 px of background from the head and hair, and 1 px from the shoes, as the axe does; front and back it may cross in
        # front of the body (S) or hide behind it (N)
        if not F.side: return []
        h1 = hm | np.roll(hm, 1, 1) | np.roll(hm, 1, 0); s1 = sm | np.roll(sm, 1, 1); out = []
        for what, m in (('head', h1), ('shoes', s1)):
            if not m.any(): continue
            d = ndi.distance_transform_edt(~m)[tm].min()
            out.append((F.frame[0] + '-' + what, 'PASS' if d >= 3.0 else 'FAIL', f'{max(0, d - 1):.1f} px of background (want 2+)'))
        return out
    if not F.side:
        # front and back the haft rises and falls on the body's centre line (owner, P1), the tool in front of the head, hair,
        # arms' roots and feet facing S (nearer: it may cross them) and behind all of it facing N. Facing S, at the hit the
        # blade lands past the feet: its bite 2+ px below the soles, so it reads as hitting the square in front, not the toes
        out = []; hm_ = [p.mask for p in parts if p.name == 'haft'][0]; xs = np.nonzero(hm_)[1] + 0.5
        cx = F.rig['J']['neck'][0]; off = abs(float(xs.mean()) - cx) if len(xs) else 0.0
        if F.frame[0] == 'rod':   # (the coordinator, P1d rod2: front and back the rod is held at the body's right side, a cast over the
            # dominant shoulder: its grip on that side, both hands on it, the rod leaning out past the head; not the centre line)
            g = F.rig['grip']; gx_ = float(np.mean([v[0] for v in g.values()]))
            sg_ = 1 if F.fac == 'N' else -1; ro = (float(xs.mean()) - cx) * sg_ if len(xs) else 0.0
            side_ok = (gx_ - cx) * sg_ >= 2.0 and ro >= 8.0
            out.append(('rod-side', 'PASS' if side_ok else 'FAIL', f'the grip {(gx_ - cx) * sg_:.1f} px to the right side of the centre line (want 2+), '
                        f'the rod {ro:.1f} px out to that side on average (want 8+)'))
        else:
            out.append(('axe-midline', 'PASS' if off <= 1.0 else 'FAIL', f'the haft {off:.1f} px off the body\'s centre line (want 1 or less)'))
        if F.fac == 'S' and F.rig.get('hit'):
            sole = int(np.nonzero(sm.any(1))[0].max()); by = F.axe['bite'][1]
            out.append(('axe-past-feet', 'PASS' if by >= sole + 2 else 'FAIL', f'the bite at y {by:.1f}, the soles\' row {sole} (want 2+ px below)'))
        return out
    h0 = hm.copy()
    hm |= np.roll(hm, 1, 1) | np.roll(hm, 1, 0); sm |= np.roll(sm, 1, 1)   # the bolder outline doubles to the right and below
    out = []
    dh = ndi.distance_transform_edt(~hm)
    for what, m, need in (('head', hm, 3.0), ('shoes', sm, 3.0)):
        if not m.any(): continue
        d = (dh if what == 'head' else ndi.distance_transform_edt(~m))[tm].min()
        out.append(('axe-' + what, 'PASS' if d >= need else 'FAIL', f'{max(0, d - 1):.1f} px of background (want {need - 1:.0f}+)'))
    if hv.any():   # both hands on the haft in front of the face, clear of it (owner, r4d)
        d = dh[hv].min()
        out.append(('hands-face', 'PASS' if d >= 3.0 else 'FAIL', f'{max(0, d - 1):.1f} px of background between the hands and the head or hair (want 2+)'))
    # the midline (owner, r4d): two hands hold the haft at the body's middle, so side on it can never cross the head's or hair's
    # silhouette (it would pass through the head), and it is never behind the neck
    if F.side:
        ov = int((tf & h0).sum()); a = F.axe; nx = F.rig['J']['neck'][0]
        hcx = axe_head_c(a['grip'], a['d'])[0]; back = [n for n, x in (('grip', a['grip'][0]), ('head', hcx)) if x > nx]
        why = ([f'overlaps the head or hair by {ov} px'] if ov else []) + ([f'the {" and ".join(back)} behind the neck'] if back else [])
        out.append(('axe-midline', 'FAIL' if why else 'PASS', '; '.join(why) or 'the tool off the head and hair, in front of the neck'))
    return out

SWING_MAX_TURN, SWING_MAX_STEP = 200.0, 110.0

HOE_LIFT_LESS, HOE_DRAG_MIN = 20.0, 4.0   # the hoe's lift turns at least this many degrees less than the axe's; its drag pulls the blade this far
def lift_turn(kind, fac='W'):
    """a swing's lift: how far the haft turns up the front from the ready pose (frame 0) to the held wind-up, in degrees"""
    fr = SWING_FRAMES[kind]; h0 = HEAD[0]; HEAD[0] = kind
    wi = [i for i, t in enumerate(fr) if t.get('held') and not t.get('hit')][0]
    a0, a1 = [math.degrees(math.atan2(axe_pose(axe_frame(fac, i))[1][1], axe_pose(axe_frame(fac, i))[1][0])) for i in (0, wi)]
    HEAD[0] = h0; return abs(((a1 - a0 + 180.0) % 360.0) - 180.0)

def hoe_check(body, fac, outfit, hair):
    """the hoe is not an axe chop (hoe2 critic: it lifted 140 degrees to the axe's 132, and its drag was the bite with the clods
    moved 1.4 px), in EVERY facing (hoe3 critic: S and N were left as the axe's): its lift turns at least HOE_LIFT_LESS
    degrees less than the axe's in that facing; its last frame drags the blade's edge HOE_DRAG_MIN+ px back toward the feet
    from where it bit, in the swing plane (side on along the soil; front and back the same pose turned), and facing S
    HOE_DRAG_MIN+ px up the screen (from behind the body hides the blade: the pull shows in the body); the body carries the
    drag: the head's top rises 2+ px from the bite"""
    lh, la = lift_turn('hoe', fac), lift_turn('axe', fac); out = []
    out.append(('hoe-lift', 'PASS' if lh <= la - HOE_LIFT_LESS else 'FAIL', f'the lift turns {lh:.0f} degrees, the axe\'s {la:.0f} (want {HOE_LIFT_LESS:.0f}+ less)'))
    HEAD[0] = 'hoe'; fr = SWING_FRAMES['hoe']; hi = [i for i, t in enumerate(fr) if t.get('hit')][0]; bu, bv = TOOL_HEADS['hoe']['bite']; last = len(fr) - 1
    def bite_x(i):
        (gx, gy), (ux, uy) = axe_pose(axe_frame(fac, i)); return gx + (TL() + bu) * ux + bv * uy
    dx = bite_x(last) - bite_x(hi); ok = dx >= HOE_DRAG_MIN; det = f'the drag pulls the blade {dx:.1f} px back toward the feet from the bite'
    Fh, Fl = build(body, fac, ('hoe', hi), outfit, hair), build(body, fac, ('hoe', last), outfit, hair)
    if fac == 'S':
        up = Fh.axe['bite'][1] - Fl.axe['bite'][1]; ok = ok and up >= HOE_DRAG_MIN; det += f', {up:.1f} px up the screen'
    top = lambda F_: int(np.nonzero(np.any([p.mask for p in F_.parts if p.name in ('head', 'hair')], 0).any(1))[0][0])
    rise = top(Fh) - top(Fl); ok = ok and rise >= 2
    out.append(('hoe-drag', 'PASS' if ok else 'FAIL', det + f' (want {HOE_DRAG_MIN:.0f}+); the head rises {rise} px (want 2+)'))
    return out

ROD_SIZE = (0.85, 1.05)   # the rod's length on the screen, grip to tip, against its own (34 px): at most 15% shorter (turned toward
# the camera), never longer (rod3 critic: it jumped 25-30% longer, and half as long, from frame to frame)
ROD_VIS = 0.6             # and at least this share of it in sight (from behind its part in front of the body is hidden: a stub)
ROD_HEAD_GAP = 2          # px of background between the rod and the head and hair, front and back (from behind it rose out of
# the crown, an antenna)
def rod_check(body, fac, outfit, hair):
    """the rod in every frame (rod3 critic): rod-size, its length on the screen within ROD_SIZE of its own and at least ROD_VIS
    of it showing (every facing); rod-head, ROD_HEAD_GAP+ px of background between it and the head and hair (front and back:
    side on it is in the swing plane, where the axe's tool clearance check covers it)"""
    from scipy import ndimage as ndi
    HEAD[0] = 'rod'; out = []; L0 = TL()
    for i in range(len(ROD)):
        F = build(body, fac, ('rod', i), outfit, hair)
        if F.side: g, t = (F.X(F.axe['grip'][0]), F.axe['grip'][1]), (F.X(F.axe['tip'][0]), F.axe['tip'][1])
        else: g, t = F.axe['gs'], F.axe['bite']
        L = math.dist(g, t)
        rod = np.zeros((H, W), bool); hz = None
        for p in F.parts:
            if p.name in ('haft', 'axehead'): rod |= p.mask; hz = p.z if hz is None else min(hz, p.z)
        cover = np.zeros((H, W), bool)
        for p in F.parts:
            if p.name not in TOOL_PARTS and p.z > hz: cover |= p.mask
        vis = rod & ~cover; ys, xs = np.nonzero(vis); ex, ey = (t[0] - g[0]) / max(L, 1e-6), (t[1] - g[1]) / max(L, 1e-6)
        pr = (xs + 0.5 - g[0]) * ex + (ys + 0.5 - g[1]) * ey   # (how much of its length shows: the span of the pixels in sight along it)
        reach = float(pr.max() - pr.min()) if len(xs) else 0.0
        behind = (not F.side) and axe_frame(fac, i).get('rodz') == 'behind'   # (the back-cast facing S: tipped back over the shoulder,
        # its middle behind the head; its butt at the hands and its tip over the crown show, and rod-head holds the tip)
        ok = ROD_SIZE[0] * L0 <= L <= ROD_SIZE[1] * L0 and (reach >= ROD_VIS * L0 or behind)
        out.append(('rod-size', 'PASS' if ok else 'FAIL', f'frame {i}: {L:.1f} px grip to tip (its own {L0:.0f}: want {ROD_SIZE[0] * L0:.1f}-'
                    f'{ROD_SIZE[1] * L0:.1f}), {reach:.1f} px of its length in sight (want {ROD_VIS * L0:.1f}+' + ('; behind the head on the back-cast, the tip held by rod-head)' if behind else ')')))
        if not F.side:
            hh = np.zeros((H, W), bool)
            for p in F.parts:
                if p.name in ('head', 'hair', 'ear'): hh |= p.mask
            gap = int(ndi.distance_transform_cdt(~hh, metric='chessboard')[rod].min()) - 1 if rod.any() else 99
            rz = axe_frame(fac, i).get('rodz')
            if rz:   # (rod4: the back-cast tipped back over the right shoulder, behind the head facing S and over it from behind:
                # its tip must clear the crown, so it reads as a rod raised over the shoulder, not a stub)
                crown = int(np.nonzero(hh.any(1))[0].min()); clr = crown - t[1]
                out.append(('rod-head', 'PASS' if clr >= ROD_HEAD_GAP else 'FAIL', f'frame {i}: the back-cast over the shoulder ({rz} the head), its tip '
                            f'{clr:.1f} px over the crown (want {ROD_HEAD_GAP}+)'))
            elif i in ROD_BACKCAST:   # (rod3 critic: on the back-cast the rod nearly upright beside the head, its tip 2+ px over the crown)
                crown = int(np.nonzero(hh.any(1))[0].min()); clr = crown - t[1]
                ok = gap >= ROD_HEAD_GAP and clr >= ROD_HEAD_GAP
                out.append(('rod-head', 'PASS' if ok else 'FAIL', f'frame {i}: the back-cast beside the head, {gap} px of background between the rod '
                            f'and the head and hair (want {ROD_HEAD_GAP}+), its tip {clr:.1f} px over the crown (want {ROD_HEAD_GAP}+)'))
            else:
                out.append(('rod-head', 'PASS' if gap >= ROD_HEAD_GAP else 'FAIL', f'frame {i}: {gap} px of background between the rod and the head and '
                            f'hair (want {ROD_HEAD_GAP}+)'))
    return out

HEAD_ROLL_STEP = 3.0   # px: front and back, a swing's head may change its width across the swing plane (at its drawn scale) by this much
def head_roll_check(body, fac, outfit, hair, kind):
    """front and back the head keeps one lie through the swing (pick2 critic: the pick's bar lay across as a crescent on some
    frames and snapped edge on on others, the owner's "pickaxe sideways"): its width on the screen, at the scale it is drawn
    (hs), changes by at most HEAD_ROLL_STEP px from one frame to the next, the loop included. Calibrated so the committed
    pick fails facing S and N (6 and 4 px) and the approved axe passes (1)"""
    if fac in 'WE' or kind == 'rod': return []   # (exempt, by reason: side on the head is in profile; the rod's 'head' is its reel, a
    # drum under the grip with no blade or lie to keep)
    HEAD[0] = kind; n = len(SWING_FRAMES[kind]); w = []
    for i in range(n):
        F = build(body, fac, (kind, i), outfit, hair); m = [p for p in F.parts if p.name == 'axehead'][0].mask
        xs = np.nonzero(m.any(0))[0]; hs = front_axe_kw(axe_frame(fac, i))['hs']
        w.append((xs.max() - xs.min() + 1) / hs if len(xs) else None)
    steps = [abs(w[(i + 1) % n] - w[i]) for i in range(n) if w[i] is not None and w[(i + 1) % n] is not None]
    big = max(steps) if steps else 0.0
    return [('head-roll', 'PASS' if big <= HEAD_ROLL_STEP else 'FAIL', 'the head\'s width across the swing plane ' +
             ', '.join('-' if v is None else f'{v:.1f}' for v in w) + f' px; the largest change {big:.1f} (want {HEAD_ROLL_STEP:.0f} or less)')]

def swing_check(body, fac, outfit, hair, frames=None, kind='axe'):
    """a tool swing makes physical sense (owner, r4c: "you wouldn't do a whole 360 with the axe"): the tool goes UP the front
    and comes back DOWN the same arc, never round the body. Per frame, the haft's angle (grip to head, W's coordinates, measured
    from the drawn frame): over the loop (the last frame back to the first) the turns one way and the other each add up to at
    most SWING_MAX_TURN degrees; no two frames in a row differ by more than SWING_MAX_STEP (a jump with no in-between); and the
    head never drops below the hips behind the body. Returns a list of (what, verdict, detail)."""
    HEAD[0] = kind; frames = frames or [axe_frame(fac, i) for i in range(len(SWING_FRAMES[kind]))]; ang = []; low = []
    for i in range(len(frames)):
        F = build(body, fac, (kind, i), outfit, hair); a = F.axe
        ang.append(math.degrees(math.atan2(a['d'][1], a['d'][0])))
        hip = HIP_Y + F.dy
        if a['tip'][1] > hip and a['tip'][0] > 56.0: low.append(i)   # W faces left: behind the back is x > 56
    steps = [((ang[(i + 1) % len(ang)] - ang[i] + 180.0) % 360.0) - 180.0 for i in range(len(ang))]
    up_ = sum(v for v in steps if v > 0); dn = -sum(v for v in steps if v < 0)
    big = max([abs(v) for i, v in enumerate(steps) if not frames[(i + 1) % len(frames)].get('smear')] or [0])   # a smear is the in-between
    seq = ' '.join(f'{v:+.0f}' for v in steps)
    return [('swing-turn', 'PASS' if max(up_, dn) <= SWING_MAX_TURN else 'FAIL', f'{up_:.0f} up, {dn:.0f} down over the loop (want each {SWING_MAX_TURN:.0f} or less): {seq}'),
            ('swing-step', 'PASS' if big <= SWING_MAX_STEP else 'FAIL', f'largest frame-to-frame turn {big:.0f} degrees (want {SWING_MAX_STEP:.0f} or less, unless onto a smear frame)'),
            ('swing-low-behind', 'PASS' if not low else 'FAIL', 'the head stays above the hips behind the body' if not low else f'below the hips behind the body in frames {low}')] \
        + head_roll_check(body, fac, outfit, hair, kind) + (hoe_check(body, fac, outfit, hair) if kind == 'hoe' else []) \
        + (rod_check(body, fac, outfit, hair) if kind == 'rod' else [])

def strike_check(body, fac, outfit, hair, frames=None, kind='axe'):
    """a two-handed chop reads as one (r4e critic), side on: the held wind-up is LOADED (the axe head's middle up at the crown,
    within 4 px of the top of the head and hair, the grip hand 2+ px above the chin and the other no lower); the next frame LEADS with the hands (they drop 3+
    px and come forward 2+ px while the haft stays within 10 degrees of upright, so the head lags); the smear is SOFT (every
    pixel pale and desaturated, translucent, never the tool's own colour, its outer ring never the brightest step); the hit
    SINKS on the target's top (the blade as it shows centred within 2 px of the top's middle, its edge 2-3.5 px under it); and
    4-6 CHIPS fly at the hit and the frame after, each a whole 2 px square in the target's browns. Returns (what, verdict,
    detail) rows"""
    HEAD[0] = kind; frames = frames or [axe_frame(fac, i) for i in range(len(SWING_FRAMES[kind]))]; out = []
    Fs = [build(body, fac, (kind, i), outfit, hair) for i in range(len(frames))]
    wi = [i for i, t in enumerate(frames) if t.get('held') and not t.get('hit')]
    if wi:
        i = wi[0]; F = Fs[i]
        hh = np.zeros((H, W), bool)
        for p in F.parts:
            if p.name in ('head', 'hair', 'ear'): hh |= p.mask
        crown = int(np.nonzero(hh.any(1))[0].min())
        hm = [p for p in F.parts if p.name == 'head'][0].mask; xw = (W - PX) if F.mir else PX
        J = F.rig['J']
        if F.side:
            chin = int(np.nonzero((hm & (xw < PIV[0] - 6)).any(1))[0].max())   # the face's lowest row in front of the jaw's corner
            hc = axe_head_c(*axe_pose(frames[i])); hn, hf = J['hand_n'][1], J['hand_f'][1]
        else:   # front and back: the head's lowest row, the axe head's middle on the screen, the hands; the crown is the skull's
            chin = int(np.nonzero(hm.any(1))[0].max()); hc = F.axe['hc']; crown = int(np.nonzero(hm.any(1))[0].min())
            hu, hl = sorted((J['hand_L'][1], J['hand_R'][1]))
        if F.side and kind == 'hoe':   # (hoe2 critic: the hoe's lift is the lower arc, its blade at or under the crown, not over it,
            # and the hands at the face)
            ok = crown - 1 <= hc[1] <= crown + 18 and hn <= chin + 2 and hf <= chin + 6
            out.append(('windup-load', 'PASS' if ok else 'FAIL', f'frame {frames[i]["key"]}: the blade at y {hc[1]:.1f} (the crown {crown}, want '
                        f'at or under it, within 18), the hands at y {hn:.1f} and {hf:.1f} (the chin {chin}: want the grip within 2 of it, the other within 6)'))
        elif kind == 'hoe' and F.fac == 'S':   # (hoe3 critic: from S the blade no higher than the brow, no T on the crown: it
            # comes up toward the camera, under the chin, the fists below it)
            am = [p for p in F.parts if p.name == 'axehead'][0].mask; btop = int(np.nonzero(am.any(1))[0].min()); brow = crown + 0.4 * (chin - crown)
            ok = btop >= brow and hu >= chin - 2
            out.append(('windup-load', 'PASS' if ok else 'FAIL', f'frame {frames[i]["key"]}: the blade\'s top at y {btop} (the brow {brow:.1f}: want at or '
                        f'under it), the fists at y {hu:.1f} and {hl:.1f} (the chin {chin}: want the upper 2 or less above it)'))
        elif kind == 'hoe':   # (P1e r2 critic: from behind a centred box over the crown read as a hat or a hair clip) the haft
            # rises clear of the crown, 3-4 px over the hair's (the bald base's crown is 3 lower), and the blade lies on it edge
            # on: a 2 px bar, centred over the head, a T
            top = int(np.nonzero(hh.any(1))[0].min()); am = [p for p in F.parts if p.name == 'axehead'][0].mask
            hf = [p for p in F.parts if p.name == 'haft'][0].mask; rows = np.nonzero(am.any(1))[0]
            gap = int(((hf & ~hh & (PY < top)).any(1) & ~am.any(1)).sum()); xs = np.nonzero(am.any(0))[0]; hx = np.nonzero(hh.any(0))[0]
            ok = len(rows) == 2 and rows.max() < top and 3 <= gap <= 9 and xs.min() >= hx.min() and xs.max() <= hx.max()
            out.append(('windup-load', 'PASS' if ok else 'FAIL', f'frame {frames[i]["key"]}: the blade a bar {len(rows)} rows thick (want 2), '
                        f'{gap} rows of haft between it and the crown (want 3-9: 3-4 over the hair), the bar x {xs.min()}-{xs.max()} '
                        f'within the head and hair\'s {hx.min()}-{hx.max()}'))
        elif F.side:
            ok = hc[1] <= crown + 4 and hn <= chin - 2 and hf <= chin
            out.append(('windup-load', 'PASS' if ok else 'FAIL', f'frame {frames[i]["key"]}: the axe head at y {hc[1]:.1f} (the crown {crown}, want '
                        f'within 4), the hands at y {hn:.1f} and {hf:.1f} (the chin {chin}: want the grip 2+ px above it, the other no lower)'))
        elif F.fac == 'S':
            # facing S (owner, P1: the tool head above the middle of the head, it may overlap the hair; P1 b2 critic: the two
            # fists stacked at the lower face and chin, not steepled at the nose): the axe head's middle 6+ px above the head's
            # middle row, the upper fist on the lower face or the chin (under the nose), the lower one at most 9 px under the chin
            mid = (crown + chin) / 2.0; nose = 60 + F.hy
            ok = hc[1] <= mid - 6 and nose <= hu <= chin and hl <= chin + 9
            out.append(('windup-load', 'PASS' if ok else 'FAIL', f'frame {frames[i]["key"]}: the axe head at y {hc[1]:.1f} (the head\'s middle {mid:.1f}: '
                        f'want 6+ px above it), the fists at y {hu:.1f} and {hl:.1f} (the nose {nose}, the chin {chin}: want the upper between them, the '
                        f'lower 9 or less under the chin)'))
        else:   # facing N (owner, P1: its head over the crown): the axe head's middle at most 4 px under the crown, and clear of
            # it: 6+ px of the head above the head and hair (P1 b2 critic: "a nub on the crown")
            top = int(np.nonzero(hh.any(1))[0].min()); am = [p for p in F.parts if p.name == 'axehead'][0].mask
            above = int((am & (PY < top)).any(1).sum())
            ok = hc[1] <= crown + 4 and above >= 6
            out.append(('windup-load', 'PASS' if ok else 'FAIL', f'frame {frames[i]["key"]}: the axe head at y {hc[1]:.1f} (the crown {crown}, want '
                        f'within 4), {above} rows of it over the head and hair (want 6+)'))
        if i + 1 < len(frames):
            # the lead: the hands drop 3+ px and come forward 2+ while the haft tips back up to 10 degrees from the wind-up's
            # (the head lags: P1 rollout note); side on the haft also stays within 10 degrees of upright
            (g0, d0), (g1, d1) = axe_pose(frames[i]), axe_pose(frames[i + 1])
            t0, t1 = (math.degrees(math.atan2(d[0], -d[1])) for d in (d0, d1))   # from upright, + back
            up_ = 35.0 if kind == 'hoe' else 10.0   # (the hoe's lower arc: its lead leans further from upright, hoe2)
            ok = g1[1] - g0[1] >= 3.0 and g0[0] - g1[0] >= 2.0 and 0.0 <= t1 - t0 <= 10.0 and (abs(t1) <= up_ or not F.side)
            out.append(('swing-lead', 'PASS' if ok else 'FAIL', f'frame {frames[i + 1]["key"]}: the hands {g1[1] - g0[1]:.1f} px down, {g0[0] - g1[0]:.1f} '
                        f'forward (want 3+, 2+), the haft tipped {t1 - t0:.0f} degrees back from the wind-up\'s, {abs(t1):.0f} from upright (want 0-10' +
                        (f', and {up_:.0f} or less from upright)' if F.side else ')')))
    tool_cols = {X2.hx(c)[:3] for nm in ('s2_steel', 's2_wood') for c in RAMPS[nm]}   # (the ramps in use: pl2x draws the tool in TOOL_PAL)
    for i, t in enumerate(frames):
        F = Fs[i]
        if F.smear:
            a = np.array(draw(body, fac, (kind, i), outfit, hair, F))
            F0 = build(body, fac, (kind, i), outfit, hair); F0.smear = None   # the figure alone: the smear shows where it is empty
            a0 = np.array(draw(body, fac, (kind, i), outfit, hair, F0))
            lv, over = smear_where(F, a0); m = (lv >= 0) & (a0[..., 3] == 0)   # (facing S also over the body, translucent)
            px_ = a[m][:, :3].astype(int); al = a[m][:, 3]
            pale = (px_.min(1) >= 190).all() and ((px_.max(1) - px_.min(1)) <= 16).all()
            own = any(tuple(int(v) for v in c) in tool_cols for c in px_)
            from scipy import ndimage as ndi
            on = lv >= 0; rim = on & ~ndi.binary_erosion(on, structure=np.ones((3, 3), bool), border_value=1)   # (the frame's border cuts it)
            ok = (m.any() or over.any()) and pale and not own and (al.max() < 255 if m.any() else True) and not (lv[rim] >= 3).any()
            out.append(('smear-soft', 'PASS' if ok else 'FAIL', f'frame {t["key"]}: {int(m.sum())} px behind the figure' + (f', {int(over.sum())} over it' if over.any() else '') +
                        f', pale and desaturated {pale}, the tool\'s colour {own}, alpha {al.min() if m.any() else 0}-{al.max() if m.any() else 0}, the rim at most step 2 {not (lv[rim] >= 3).any()}'))
        if t.get('hit'):
            hm = [p for p in F.parts if p.name == 'axehead'][0].mask; xs = np.nonzero(hm)[1] + 0.5
            if F.side:
                (gx, gy), (ux, uy) = axe_pose(t); bu, bv = TOOL_HEADS[kind]['bite']; by = gy + (TL() + bu) * uy - bv * ux   # the bite
                cx, cy = TARGET_TOP[0] + TOP_DX[kind], TOP_Y[kind]; mx = float(((W - xs) if F.mir else xs).mean())
                if kind != 'axe': mx = gx + (TL() + bu) * ux + bv * uy   # (the pick: its point, under its bar)
            else: by = F.axe['bite'][1]; cx, cy = axe_target(fac, kind); mx = float(xs.mean()) if len(xs) else F.axe['bite'][0]
            sunk = by - cy
            ok = abs(mx - cx) <= 2.0 and 2.0 <= sunk <= 3.5 and bool(t.get('sink'))
            out.append(('hit-sink', 'PASS' if ok else 'FAIL', f'frame {t["key"]}: the blade as it shows {mx - cx:+.1f} px from the top\'s middle (want '
                        f'within 2), its edge {sunk:.1f} px sunk under the top (want 2-3.5)'))
        if F.chips:   # (pick2 critic: the label said the wood's browns for every target; each target's own palette now)
            a = np.array(draw(body, fac, (kind, i), outfit, hair, F)); whole = 0
            pre = {'pick': 'P', 'hoe': 'H'}.get(kind, ''); cs = CHIP_SIZE.get(kind, 2)
            pal = {c for k_, v in CHIP_RGB.items() if k_ in (pre + 'L', pre + 'D') for c in v}
            pname = {'pick': "the rock's greys", 'hoe': "the soil's browns"}.get(kind, "the stump's browns")
            for x, y, ck in F.chips:
                if ck == 'S': continue
                whole += all(0 <= xx < W and 0 <= yy < H and tuple(int(v) for v in a[yy, xx, :3]) in pal and a[yy, xx, 3] == 255
                             for xx, yy, _ in chip_pixels(F.X(x), y, ck, cs))
            ok = 4 <= whole <= 6
            out.append(('hit-chips', 'PASS' if ok else 'FAIL', f'frame {t["key"]}: {whole} whole {cs} px chips in {pname} (want 4-6)'))
    return out

SIL_MIN = 130   # px (2x) of the figure's outline that must change between the ready pose and the wind-up, and the wind-up and the hit
SIL_PAIRS = {'reach': [(0, 3, 'ready to the hit')], 'hurt': [(0, 2, 'ready to the cower')], 'spellcast': [(0, 5, 'ready to the cast')],
             'strike': [(0, 1, 'ready to wind-up'), (1, 4, 'wind-up to hit')], 'can': [(0, 2, 'ready to the pour')],
             'rod': [(0, 3, 'ready to the full power'), (3, 5, 'the full power to the cast')]}
# the shape's minimum per move (see SHAPE_MIN): a move of the whole body (the axe, the reach's kneel) wants SHAPE_MIN; a
# flinch that pulls the arms in over the body (hurt) or an arm move (spellcast) changes less of the outline, size aside, so
# those want less. Calibrated on the committed P1c moves (move2: the old static cower from behind and in front 90-123 fails
# hurt's 200; the old reach from behind, which only sank, 209-286 fails the reach's 300)
SIL_SHAPE = {'reach': 300, 'hurt': 200, 'spellcast': 150, 'can': 200, 'pick': 200}   # (the pick: its head a bar seen across
# over the crown, where the axe's broad bit fans out: from the front its ready to wind-up changes the outline's shape less)   # (the can: an arm move, the tool beside the body)

def silhouette_check(body, fac, outfit, hair, frames=None, kind='axe'):
    """a swing never looks static in any facing (P1 b2 critic: from behind the axe read as "a person standing still with a nub
    on the crown"): the figure's silhouette (the body and the tool, without the smear or chips) changes by SIL_MIN px or more
    between the ready pose and the held wind-up, and between the wind-up and the hit, counting only pixels more than 1 px
    from the other frame's silhouette (a 1 px bob or stretch does not count). Returns (what, verdict, detail) rows"""
    from scipy import ndimage as ndi
    if kind in SWINGS and kind != 'rod':
        HEAD[0] = kind; frames = frames or [axe_frame(fac, i) for i in range(len(SWING_FRAMES[kind]))]
        wi = [i for i, t in enumerate(frames) if t.get('held') and not t.get('hit')][0]; hi = [i for i, t in enumerate(frames) if t.get('hit')][0]
        pairs = [(0, wi, 'ready to wind-up'), (wi, hi, 'wind-up to hit')]
    else: pairs = SIL_PAIRS[kind]   # (the other moves: the ready pose against the frame the move is for)
    sil = {}
    for i in sorted({i for a, b, _ in pairs for i in (a, b)}):
        F = build(body, fac, (kind, i), outfit, hair); F.smear = F.chips = None; F.slit = F.lip = None
        sil[i] = np.array(draw(body, fac, (kind, i), outfit, hair, F))[..., 3] > 0
    def chg(a, b):
        st = np.ones((3, 3), bool)
        return int((a & ~ndi.binary_dilation(b, st)).sum() + (b & ~ndi.binary_dilation(a, st)).sum())
    out = []; smin = SIL_SHAPE.get(kind, SHAPE_MIN)
    for a, b, what in pairs:
        n = chg(sil[a], sil[b]); sh = shape_change(sil[a], sil[b])
        ok = n >= SIL_MIN and sh >= smin
        out.append(('silhouette', 'PASS' if ok else 'FAIL', f'{what}: {n} px of the outline change (want {SIL_MIN}+), the shape {sh:.0f} '
                    f'(size aside; want {smin}+)'))
    return out

# the BODY-only silhouette (P1c onehand2 critic: "the body carries the move in every facing; the tool alone never does"):
# the figure without the tool, the arms and the hands (the torso, shoulders, hips, legs and head) must change its outline's
# shape, size aside (shape_change), by BODY_SHAPE between the frame before the move and the move's own frame (a swing's
# wind-up and hit, a pose clip's ready and its key frame). Calibrated so the committed one-handed strike fails from the
# front and behind (its body's shape 71-92 there; side on 469+) and the approved axe passes everywhere (123+)
BODY_SHAPE = 110
BODY_PAIRS = {'strike': [(1, 4, 'wind-up to hit')], 'can': [(0, 2, 'ready to the pour')], 'reach': [(0, 3, 'ready to the hit')],
              'hurt': [(0, 2, 'ready to the cower')], 'spellcast': [(0, 5, 'ready to the cast')], 'rod': [(3, 5, 'the full power to the cast')]}
def body_mask(F):
    """the figure's body without the tool and the arms (the torso, shoulders, hips, legs and head)"""
    m = np.zeros((H, W), bool)
    for p in F.parts:
        if p.name not in TOOL_PARTS and not p.name.startswith(('arm', 'hand')): m |= p.mask
    return m

def body_silhouette_check(body, fac, outfit, hair, kind):
    """the body carries the move (BODY_SHAPE): rows (what, verdict, detail)"""
    if kind in SWINGS and kind != 'rod':
        HEAD[0] = kind; fr = SWING_FRAMES[kind]
        wi = [i for i, t in enumerate(fr) if t.get('held') and not t.get('hit')][0]; hi = [i for i, t in enumerate(fr) if t.get('hit')][0]
        pairs = [(wi, hi, 'wind-up to hit')]
    else: pairs = BODY_PAIRS[kind]
    ms = {}
    for a, b_, _ in pairs:
        for i in (a, b_):
            if i not in ms: ms[i] = body_mask(build(body, fac, (kind, i), outfit, hair))
    out = []
    for a, b_, what in pairs:
        sh = shape_change(ms[a], ms[b_])
        out.append(('body-silhouette', 'PASS' if sh >= BODY_SHAPE else 'FAIL', f'{what}: the body alone (no tool or arms) changes its shape '
                    f'{sh:.0f} (size aside; want {BODY_SHAPE}+)'))
    return out

SHAPE_MIN = 300   # P1c critic: a figure that only sinks or squashes reads static. The shape, size aside: each outline's rows
# from its top to its bottom set on 64 rows, its left and right edges from its own middle; the edges' change summed (px).
# The committed reach and hurt from behind scored 90-286 (static); the approved axe 385-521, side on 1300+

def shape_change(a, b, n=64):
    """how much the outline's shape changes between two silhouettes, size and place aside (see SHAPE_MIN)"""
    def prof(m):
        ys = np.nonzero(m.any(1))[0]; y0, y1 = ys.min(), ys.max(); xa = np.nonzero(m)[1]; mid = (xa.min() + xa.max()) / 2.0
        Lf, Rt = [], []
        for k in range(n):
            xs = np.nonzero(m[int(round(y0 + (y1 - y0) * k / (n - 1)))])[0]
            Lf.append(mid - xs.min() if len(xs) else 0.0); Rt.append(xs.max() - mid if len(xs) else 0.0)
        return np.array(Lf), np.array(Rt)
    (La, Ra), (Lb, Rb) = prof(a), prof(b)
    return float(np.abs(La - Lb).sum() + np.abs(Ra - Rb).sum())

def limp_check(body, fac, outfit, hair, kind='walk'):
    """a walk's two passing frames (2 and 6, one per leg) match, so neither step limps: the free foot's lift (its shoe's bottom
    above the planted shoe's), and side on the free foot's lead over the planted foot as they show and the free knee's lead, all
    within 1 px (the knee's lead is over its own hip, from the rig). Front and back the free foot is at least 3 px up. Returns a
    list of (what, verdict, detail)."""
    # the walk's passing frames; the run's flights (the free knee driven forward, as the walk's passing; at its support the
    # free foot tucks behind the planted leg, so how much of it shows is the 3/4 view's, not the step's)
    meas = []; half = len(GAITS[kind]) // 2; pair = (2, 6) if kind == 'walk' else (2, 2 + half)
    for i in pair:
        F = build(body, fac, (kind, i), outfit, hair)
        pid = np.full((H, W), -1)
        for j in sorted(range(len(F.parts)), key=lambda j: F.parts[j].z): pid[F.parts[j].mask] = j
        free, plant = (('far', 'near') if i < half else ('near', 'far')) if F.side else (('R', 'L') if i < half else ('L', 'R'))
        def sel(kind, who, shown):
            m = np.zeros((H, W), bool)
            for j, p in enumerate(F.parts):
                if (p.name == f'{kind}_{who}') if F.side else (p.name == kind and getattr(p, 'side', '') == who): m |= (pid == j) if shown else p.mask
            return m
        bottom = lambda m: np.nonzero(m.any(1))[0].max() if m.any() else -99
        lift = int(bottom(sel('shoe', plant, False)) - bottom(sel('shoe', free, False)))
        if F.side:
            lead = lambda m: (int(np.nonzero(m)[1].max()) if F.mir else -int(np.nonzero(m)[1].min())) if m.any() else -99
            J = F.rig['J']; fw = free[0]   # the knee's lead over its own hip, from the rig: the same joint motion both steps (seen
            # in a 3/4 profile the near hip sits 1.6 px ahead of the far one, so the near knee SHOWS that much further forward)
            meas.append(dict(lift=lift, foot=lead(sel('shoe', free, True)) - lead(sel('shoe', plant, True)),
                             knee=round(J['hip_' + fw][0] - J['knee_' + fw][0], 1)))
        else: meas.append(dict(lift=lift))
    out = []
    for k in meas[0]:
        a, b = meas[0][k], meas[1][k]
        out.append((f'limp-{k}', 'PASS' if abs(a - b) <= 1 else 'FAIL', f'passing frames {pair[0]} / {pair[1]}: {a} / {b} px (within 1)'))
    if fac in 'SN' and kind == 'walk':
        lo = min(m['lift'] for m in meas)
        out.append(('free-foot-lift', 'PASS' if lo >= 3 else 'FAIL', f'{lo} px up at passing (want 3+)'))
    elif kind != 'walk' and fac in 'WE':   # the run side on: in flight both soles 2+ px off the ground (row 121)
        air = []
        for i in range(2, len(GAITS[kind]), half):
            F = build(body, fac, (kind, i), outfit, hair)
            air.append(min(121 - np.nonzero(p.mask.any(1))[0].max() for p in F.parts if p.name.startswith('shoe')))
        out.append(('flight', 'PASS' if min(air) >= 2 else 'FAIL', f'both soles {min(air)} px off the ground at least (want 2+)'))
    elif fac in 'SN':   # the run: at support the free foot tucks up 3+ px over the planted one; in flight both feet are off the
        # ground, each shoe's sole 2+ px over its own ground point (depth shows as height)
        tuck, air = [], []
        for i in range(len(GAITS[kind])):
            F = build(body, fac, (kind, i), outfit, hair); J = F.rig['J']
            sole = {p.side: np.nonzero(p.mask.any(1))[0].max() for p in F.parts if p.name == 'shoe'}
            gnd = {w: J['gnd_' + w][1] + (121.4 - ANK_Y) for w in 'LR'}   # where a planted sole's bottom row sits
            if i % half == 1:
                free, plant = ('R', 'L') if i < half else ('L', 'R'); tuck.append(int(sole[plant] - sole[free]))
            if i % half == 2: air.append(min(gnd[w] - sole[w] for w in 'LR'))
        out.append(('free-foot-tuck', 'PASS' if min(tuck) >= 3 else 'FAIL', f'{min(tuck)} px up at support (want 3+)'))
        out.append(('flight', 'PASS' if min(air) >= 2 else 'FAIL', f'both soles {min(air):.1f} px off the ground at least (want 2+)'))
    return out

# ---------------------------------------------------------------- the rig check (owner, r4c: physics and logic with joints)
RIG_SIDES = {'side': ('n', 'f'), 'front': ('L', 'R')}
# (P1c: a reach to the ground bends at the hips to 60 degrees with the knees deep: hip flexion to 135, the spine's lean to 60)
LIMITS = dict(knee=(0, 150), elbow=(0, 150), hip=(-30, 150), shoulder=(-60, 190), neck=30, pitch=30, pitch_up=45, lean=60, shrug=2.0)
# (P1c move3: bent over, the face lifts toward the hands: the neck extends further than it bows, to 45)
# (P1c move2: the half-kneel folds the lead hip to about 148 with its knee up and the chest over it: the rig's torso is one
# straight bone, so its hip angle carries the lower back's curl as well, about 30 of it)
BEND_TOL = 5.0   # degrees a hinge may read past straight (pixel rounding)
HIT_ELBOW = 140.0   # at a tool's hit frame both elbows open to at least this (degrees inside the joint: near straight)

def rig_bones(view):
    """(bone, joint, joint, kind): p in the picture's plane (its length within 1 px of the rest pose's), l a limb (side on in the
    plane unless its arm is turned out; front and back its swing is depth, so it may only foreshorten), d a depth bone (side on
    the hips' and shoulders' width: never longer than its true length, seen from the front)"""
    out = [('spine', 'pelvis', 'neck', 'p'), ('neck', 'neck', 'head', 'p')]
    for w in RIG_SIDES[view]:
        out += [('upper_' + w, 'sho_' + w, 'elb_' + w, 'l'), ('fore_' + w, 'elb_' + w, 'wri_' + w, 'l'), ('hand_' + w, 'wri_' + w, 'hand_' + w, 'l'),
                ('thigh_' + w, 'hip_' + w, 'knee_' + w, 'l'), ('shin_' + w, 'knee_' + w, 'ank_' + w, 'l'),
                ('pelvis_' + w, 'pelvis', 'hip_' + w, 'd' if view == 'side' else 'p'), ('clav_' + w, 'neck', 'sho_' + w, 'd' if view == 'side' else 'p')]
    return out

_REST = {}
def rig_rest(body, view):
    """the bones' rest lengths: the idle pose of that view (side on W, front S)"""
    if (body, view) not in _REST:
        F = build(body, 'W' if view == 'side' else 'S', ('idle', 0), 'tee_m' if body == 'm' else 'plaid_f', None)
        _REST[(body, view)] = {nm: math.dist(F.rig['J'][a], F.rig['J'][b]) for nm, a, b, _ in rig_bones(view)}
    return _REST[(body, view)]

def _ang(u, v):
    """signed angle (deg) from u to v; + clockwise on the screen"""
    return math.degrees(math.atan2(u[0] * v[1] - u[1] * v[0], u[0] * v[0] + u[1] * v[1]))
def _sub(p, q): return (p[0] - q[0], p[1] - q[1])

def rig_frame(F, body):
    """one frame's bones and joint limits from its rig: a list of (test, problem)"""
    R = F.rig; v = R['view']; J = R['J']; rest = rig_rest(body, v); bad = []; dep = R.get('depth', {})
    zof = lambda w, q: 0.0 if q == 'neck' else dep[w][q.split('_')[0]]
    for nm, a, b, kind in rig_bones(v):
        if a not in J or b not in J: continue
        L = math.dist(J[a], J[b]); L0 = rest[nm]; w = nm.split('_')[-1]; arm = nm.split('_')[0] in ('upper', 'fore', 'hand')
        if kind == 'd': L0 = rig_rest(body, 'front')[nm[:-1] + {'n': 'L', 'f': 'R'}[w]]
        if v == 'side' and w in dep and (arm or nm.startswith('clav')):   # the joints' depths are known: the bone's true length
            L = math.sqrt(L * L + (zof(w, b) - zof(w, a)) ** 2); ok = abs(L - L0) <= 1.0
        elif kind == 'd' or (nm.startswith('clav') and 'p3' in R): ok = L <= L0 + 1.0   # (a tool's pose brings the shoulders
            # forward: from the front the collarbones shorten)
        elif kind == 'l' and (v == 'front' or (arm and w in R['abd'])): ok = L <= L0 + 1.0   # foreshortened only
        elif nm == 'spine' and v == 'front' and R.get('bend_drop'):   # bent at the hips: from the front and behind the spine
            ok = L0 - R['bend_drop'] - 1.0 <= L <= L0 + 1.0              # shows shorter by the bend's drop
        elif nm == 'neck' and v == 'front' and R.get('neck_drop'):     # (and the bowed head's neck by its drop)
            ok = L0 - R['neck_drop'] - 1.0 <= L <= L0 + 1.0
        else: ok = abs(L - L0) <= 1.0
        if not ok: bad.append(('bones', f'{nm} {L:.1f} px (rest {L0:.1f})'))
    for w in R['abd']:   # an arm turned out: both its bones foreshortened by the same depth
        if w in dep: continue   # (with the joints' depths known, the true lengths above already test it)
        zu = math.sqrt(max(0.0, rest['upper_' + w] ** 2 - math.dist(J['sho_' + w], J['elb_' + w]) ** 2))
        l2 = rest['fore_' + w] + rest['hand_' + w]; zf = math.sqrt(max(0.0, l2 ** 2 - math.dist(J['elb_' + w], J['hand_' + w]) ** 2))
        if abs(zu - zf) > 2.0: bad.append(('bones', f'arm {w} turned out unevenly (elbow depth {zu:.1f} / {zf:.1f})'))
    if v == 'side':
        down = _sub(J['pelvis'], J['neck'])
        lean = _ang((0, -1), _sub(J['neck'], J['pelvis']))
        if abs(lean) > LIMITS['lean']: bad.append(('limits', f'spine leans {lean:.0f} deg'))
        nk = _ang(_sub(J['neck'], J['pelvis']), _sub(J['head'], J['neck']))
        if abs(nk) > LIMITS['neck']: bad.append(('limits', f'neck bends {nk:.0f} deg'))
        rp = F.pitch - F.hinge   # (the head's pitch to the chest: bowed to LIMITS['pitch'], lifted back to LIMITS['pitch_up'])
        if rp > LIMITS['pitch'] or -rp > LIMITS['pitch_up']: bad.append(('limits', f'head pitch {rp:.0f} deg to the chest'))
        for w in RIG_SIDES[v]:
            th, sn = _sub(J['knee_' + w], J['hip_' + w]), _sub(J['ank_' + w], J['knee_' + w])
            kf = -_ang(th, sn)   # + : the knee bends backward (the right way)
            if not (LIMITS['knee'][0] - BEND_TOL <= kf <= LIMITS['knee'][1]): bad.append(('limits', f'knee {w} {kf:.0f} deg'))
            hf = _ang(down, th)   # + : the thigh forward of the body
            if not (LIMITS['hip'][0] <= hf <= LIMITS['hip'][1]): bad.append(('limits', f'hip {w} {hf:.0f} deg'))
            up, fo = _sub(J['elb_' + w], J['sho_' + w]), _sub(J['wri_' + w], J['elb_' + w])
            ef = _ang(up, fo)   # + : the elbow bends forward (the right way)
            if w in dep:   # its true bend, with the joints' depths
                u3 = up + (dep[w]['elb'] - dep[w]['sho'],); f3 = fo + (dep[w]['wri'] - dep[w]['elb'],)
                c = sum(p * q for p, q in zip(u3, f3)) / max(1e-6, math.hypot(*u3) * math.hypot(*f3))
                ef3 = math.degrees(math.acos(max(-1.0, min(1.0, c))))
            else: ef3 = abs(ef)
            if R.get('hit') and w in R.get('hit_arms', RIG_SIDES[v]) and ef3 > 180 - HIT_ELBOW:   # the tool lands with the arms near straight
                bad.append(('limits', f'elbow {w} at {180 - ef3:.0f} deg at the hit (want {HIT_ELBOW:.0f}+)'))
            if w in R['abd']:   # turned out to the side: its bend and the shoulder's angle are out of the picture's plane
                if ef3 > LIMITS['elbow'][1]: bad.append(('limits', f'elbow {w} {ef3:.0f} deg'))
            else:
                if not (LIMITS['elbow'][0] - BEND_TOL <= ef and ef3 <= LIMITS['elbow'][1]): bad.append(('limits', f'elbow {w} {ef:.0f} deg'))
                sa = _ang(down, up); sa = sa + 360 if sa < LIMITS['shoulder'][0] else sa
                if sa > LIMITS['shoulder'][1]: bad.append(('limits', f'shoulder {w} {sa:.0f} deg'))
            if J['neck'][1] - J['sho_' + w][1] > LIMITS['shrug']: bad.append(('limits', f'shoulder {w} raised {J["neck"][1] - J["sho_" + w][1]:.1f} px'))
    else:   # front and back the knees and elbows bend in depth: they only have to stay near the line of their limb
        for w in RIG_SIDES[v]:
            for a_, b_, c_, tol in (('hip_', 'knee_', 'ank_', 1.5), ('sho_', 'elb_', 'hand_', 2.0 + R.get('twist', {}).get(w, 0.0))):
                # depth shows only as height, so a bend in depth moves the joint up or down; sideways is across: the joint's x
                # against where a straight limb's would be (by the bones' rest lengths)
                if a_ == 'sho_' and 'p3' in R: continue   # (a tool's arms are known in 3D: tested below)
                p0, p1, p2 = J[a_ + w], J[b_ + w], J[c_ + w]
                L1_, L2_ = (rest['thigh_' + w], rest['shin_' + w]) if a_ == 'hip_' else (rest['upper_' + w], rest['fore_' + w] + rest['hand_' + w])
                off = abs(p1[0] - (p0[0] + (p2[0] - p0[0]) * L1_ / (L1_ + L2_)))
                if off > tol: bad.append(('limits', f'{b_[:-1]} {w} bent sideways {off:.1f} px'))
        P3 = R.get('p3', {})
        for w in RIG_SIDES[v]:   # an arm turned from the side view's swing: its true bones, its bend, and the picture its projection
            if 'sho_' + w not in P3: continue
            q = [P3[k + '_' + w] for k in ('sho', 'elb', 'wri', 'hand')]
            for nm, i_, L0 in (('upper', 0, ARM_L[0]), ('fore', 1, ARM_L[1]), ('hand', 2, ARM_L[2])):
                L = math.dist(q[i_], q[i_ + 1])
                if abs(L - L0) > 1.0: bad.append(('bones', f'{nm}_{w} {L:.1f} px in 3D (rest {L0:.1f})'))
            for k, p in zip(('sho', 'elb', 'wri', 'hand'), q):
                e = math.dist(J[k + '_' + w], R['proj']((p[0], p[1]), p[2]))
                if e > 0.5: bad.append(('bones', f'{k}_{w} {e:.1f} px off the swing\'s projection'))
            u3, f3 = [b - a for a, b in zip(q[0], q[1])], [b - a for a, b in zip(q[1], q[2])]
            c = sum(x * y for x, y in zip(u3, f3)) / max(1e-6, math.hypot(*u3) * math.hypot(*f3))
            ef3 = math.degrees(math.acos(max(-1.0, min(1.0, c))))
            if ef3 > LIMITS['elbow'][1]: bad.append(('limits', f'elbow {w} {ef3:.0f} deg'))
            if R.get('hit') and w in R.get('hit_arms', RIG_SIDES[v]) and ef3 > 180 - HIT_ELBOW: bad.append(('limits', f'elbow {w} at {180 - ef3:.0f} deg at the hit (want {HIT_ELBOW:.0f}+)'))
    if R['grip']:   # the hands on the haft, the far one a fixed way along it
        for w, g in R['grip'].items():
            e = math.dist(J['hand_' + w], g)
            if e > 1.0: bad.append(('grip', f'hand {w} {e:.1f} px off its grip'))
        gw = sorted(R['grip']); sp = math.dist(J['hand_' + gw[0]], J['hand_' + gw[-1]])
        if len(gw) == 2 and abs(sp - R['fk']) > 1.0: bad.append(('grip', f'hands {sp:.1f} px apart on the haft (want {R["fk"]:.1f})'))
    return bad

def _support(F, im):
    """the x range the planted feet stand on (their shoes' bottom 2 rows) and the figure's centre of mass (its drawn area)"""
    pid = np.full((H, W), -1)
    for j in sorted(range(len(F.parts)), key=lambda j: F.parts[j].z): pid[F.parts[j].mask] = j
    xs = []
    for j, p in enumerate(F.parts):
        w = (p.name.split('_')[1][0] if '_' in p.name else None) if F.side else getattr(p, 'side', None)
        if not p.name.startswith('shoe') or not F.rig['contact'].get(w): continue
        ys, xx = np.nonzero(p.mask)
        xs += list(xx[ys >= ys.max() - 1])
    # a kneeling knee on the ground holds weight too; seated, the seat under the hips does (P1c)
    for w, kp in F.rig.get('kneel', {}).items():
        kx = F.X(kp[0]) if F.side else kp[0]; xs += [int(kx - 2), int(kx + 2)]
    if F.rig.get('seat'): xs += list(F.rig['seat'])
    al = np.array(im)[..., 3] > 0
    return (min(xs), max(xs)) if xs else None, float(np.nonzero(al)[1].mean())

def hair_drift(Fs, ims):
    """the anti-flicker check (STANDARD 6, hair2x's drift line) for a style-2 clip in one facing: each frame's hair against the
    clip's first frame at the same head pitch, moved by the head's whole-pixel offset and the hair's follow-through (F.lag), counted
    only where neither frame has another part on top. Expect 0: the hair rides the head and never re-forms. Returns the drift in
    px and the frames that drift"""
    def vis(F, im):
        pid = np.full((H, W), -1)
        for i in sorted(range(len(F.parts)), key=lambda i: F.parts[i].z): pid[F.parts[i].mask] = i
        hr = np.isin(pid, [i for i, p in enumerate(F.parts) if p.name == 'hair'])
        return hr, (pid >= 0) & ~hr, np.array(im)
    def off(F):
        sx = -1 if F.mir else 1
        return sx * (F.hox + int(F.lag[0])), F.hy + int(F.lag[1])
    def smear_cover(F):   # every pixel an in-between pose of the smear covers (the drawn smear lies inside it)
        if not F.smear: return np.zeros((H, W), bool)
        v = F.smear['cover'].copy() if 'cover' in F.smear else np.zeros((H, W), bool)
        if 'held' in F.smear:
            for q, main, grip in held_sweep(F): v |= main | grip
        for g, d_, q in F.smear.get('poses', [])[:-1]:
            if F.side: head, _, haft, _, _ = axe_shape(F, g, d_)
            else: sh = axe_front_shape(F.afront, g, d_, **F.afront.get('kw', {})); head, haft = sh['head'], sh['haft']
            v |= head | haft
        return v
    ref, refF, tot, bad = {}, {}, 0, []
    for i, (F, im) in enumerate(zip(Fs, ims)):
        cur = vis(F, im) + (off(F),)
        if F.pitch not in ref: ref[F.pitch] = cur; refF[F.pitch] = F; continue
        h0, o0, a0, (x0, y0) = ref[F.pitch]; hm, om, a, (x, y) = cur
        dx, dy = int(round(x - x0)), int(round(y - y0))
        mv = lambda m: np.roll(np.roll(m, dy, 0), dx, 1)
        rh, ra, ro = mv(h0), mv(a0), mv(o0)
        d = (hm != rh) | (hm & rh & (a != ra).any(-1))
        d &= ~(om & rh) & ~(ro & hm)   # covered by another part in one of the two frames
        # and beside something that moved (a tool crossing the hair facing S, or rising past it facing N): there the hair's
        # outline and contour answer their new neighbour, and its small clusters, cut by the tool, melt into others (seen up to
        # 5 px away), which is not the hair moving
        from scipy import ndimage as ndi
        d &= ~ndi.binary_dilation(om ^ ro, iterations=6)
        d &= ~smear_cover(F) & ~mv(smear_cover(refF[F.pitch]))   # under a smear (facing S it lies over the face and hair, translucent)
        n = int(d.sum()); tot += n
        if n: bad.append(f'{i}:{n}')
    return tot, bad

NO_WRAP = ('hurt', 'spellcast')   # one-shots that end on a held or released pose, not back in the first frame

def rig_check(Fs, ims, body, kind, fac):
    """the rig through a clip (every frame, then frame to frame, looping): bones, joint limits, the grip, planted feet locked,
    the centre of mass over the feet on held frames, no joint jumping more than JUMP_MAX between frames unless the frame it
    lands on is drawn with a smear. Returns a list of (test, verdict, detail), one per test."""
    found = {k: [] for k in ('bones', 'limits', 'grip', 'feet', 'balance', 'jumps')}
    n = len(Fs); key = lambda i: SWING_FRAMES[kind][i]['key'] if kind in SWINGS else str(i)
    for i, F in enumerate(Fs):
        for t, msg in rig_frame(F, body): found[t].append(f'{key(i)}: {msg}')
        if F.rig['held'] or F.rig.get('hit'):   # (every held frame and every hit: P1c critic)
            sup, com = _support(F, ims[i])
            if sup is None or not (sup[0] <= com <= sup[1]): found['balance'].append(f'{key(i)}: centre of mass x {com:.1f} outside the feet {sup}')
    v = Fs[0].rig['view']; s_ = -1.0 if fac == 'N' else 1.0
    if kind in GAITS: st_ = GAIT_STEP[kind]; want = (st_, 0.0) if v == 'side' else (0.0, -s_ * FRONT_K * st_)
    else: want = (0.0, 0.0)
    pts = {'heel': ('heel_',), 'flat': ('heel_', 'toe_'), 'toe': ('toe_',)} if v == 'side' else {'heel': ('gnd_',), 'flat': ('gnd_',), 'toe': ('gnd_',)}
    big = (0.0, '')
    wrap = kind not in NO_WRAP   # (a clip whose last frame leads back into its first: loops, the swings, the reach)
    for i in range((n if wrap else n - 1) if n > 1 else 0):
        j = (i + 1) % n; A, B = Fs[i].rig, Fs[j].rig
        for w in RIG_SIDES[v]:   # a planted foot holds the ground: it moves only with the ground under it
            ca, cb = A['contact'].get(w), B['contact'].get(w)
            if not (ca and cb): continue
            common = [p + w for p in pts[ca] if p in pts[cb]]
            if not common: continue
            err = min(math.dist(_sub(B['J'][q], A['J'][q]), want) for q in common)
            if err > 1.0: found['feet'].append(f'{key(i)}->{key(j)}: foot {w} slides {err:.1f} px')
        for q in A['J']:
            if q not in B['J']: continue
            dd = math.dist(A['J'][q], B['J'][q])
            if dd > big[0]: big = (dd, f'{q} {key(i)}->{key(j)}')
            if dd > JUMP_MAX and not B['smear']: found['jumps'].append(f'{key(i)}->{key(j)}: {q} jumps {dd:.0f} px')
    ok_note = {'bones': 'every bone its rest length (or foreshortened)', 'limits': 'every joint within its limits, bending the right way',
               'grip': 'the hands on the haft', 'feet': 'planted feet hold the ground', 'balance': 'held frames balanced over the feet',
               'jumps': f'largest joint move {big[0]:.0f} px ({big[1]})' if big[1] else 'one frame'}
    out = []
    for k, lst in found.items():
        if k == 'grip' and kind not in SWINGS: continue
        if k == 'balance' and not any(F.rig['held'] for F in Fs): continue
        out.append(('rig-' + k, 'FAIL' if lst else 'PASS', '; '.join(lst[:4]) + (f' (+{len(lst) - 4} more)' if len(lst) > 4 else '') if lst else ok_note[k]))
    return out

def check(sets=None):
    """the arm check on every axe and walk frame (and the idles) of every look, the tool's clearance in every axe frame, the rig
    check on every clip, the limp check on every walk (S W N E) and the swing-path check on the axe (W, E); exit code 1 on any
    failure. The rig check's verdict is printed per clip"""
    fails = 0; verbose = '-v' in sys.argv
    def report(rows, tag, always=False):
        nonlocal fails
        for lb, v, det in rows:
            fails += v == 'FAIL'
            if v == 'FAIL' or verbose: print(f'{v} {tag} {lb}: {det}')
        if always and not verbose:
            bad = [lb for lb, v, _ in rows if v == 'FAIL']
            print(f'rig {tag}: ' + ('PASS' if not bad else 'FAIL (' + ', '.join(bad) + ')'))
    for name, body, outfit, hair in (sets or SETS):
        clips = [(sw, f, len(SWING_FRAMES[sw])) for sw in SWINGS for f in 'SWNE'] + [(k, f, len(GAITS[k])) for k in ('walk', 'run') for f in 'WSNE'] + [('idle', f, len(IDLE)) for f in 'SWNE'] + \
                [(k, f, pose_n(k)) for k in MOVES + ('can', 'strike') for f in 'SWNE']
        for kind, fac, n in clips:
            Fs, ims = [], []
            for i in range(n):
                F = build(body, fac, (kind, i), outfit, hair); im = draw(body, fac, (kind, i), outfit, hair, F)
                Fs.append(F); ims.append(im)
                report(arm_check(F, im) + tool_check(F), f'{name} {kind} {fac}{SWING_FRAMES[kind][i]["key"] if kind in SWINGS else i}')
            report(rig_check(Fs, ims, body, kind, fac), f'{name} {kind} {fac}', always=True)
            if kind in SIL_PAIRS: report(silhouette_check(body, fac, outfit, hair, kind=kind), f'{name} {kind} {fac}')
            if kind in BODY_PAIRS or kind in SWINGS: report(body_silhouette_check(body, fac, outfit, hair, kind), f'{name} {kind} {fac}')
            dr, bad = hair_drift(Fs, ims)
            report([('drift', 'PASS' if not dr else 'FAIL', f'{dr} px' + (' (frames ' + ', '.join(bad) + ')' if bad else ''))], f'{name} {kind} {fac} hair')
        for k in ('walk', 'run'):
            for fac in 'WSNE': report(limp_check(body, fac, outfit, hair, k), f'{name} {k} {fac}')
        for sw in SWINGS:
            for fac in 'SWNE': report(swing_check(body, fac, outfit, hair, kind=sw) + (strike_check(body, fac, outfit, hair, kind=sw) if sw != 'rod' else [])
                                      + silhouette_check(body, fac, outfit, hair, kind=sw), f'{name} {sw} {fac}')
    print('checks (arms, tool clearance, limp, swing path, strike, silhouette, rig, hair drift):', 'PASS' if not fails else f'FAIL ({fails})')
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
    """the walk in place over ground that scrolls by the planted foot's travel (WALK_STEP a frame side on; FRONT_K of it front
    and back, where the step is depth), so the planted foot can be seen to hold the ground"""
    from PIL import ImageDraw
    rng = np.random.RandomState(3); out = []
    side = fac in 'WE'; step = WALK_STEP if side else WALK_STEP * FRONT_K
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
