#!/usr/bin/env python3
"""sheet.py: lay the reset sample's frames into today's player sheet layout, per layer and per body (P1_ROLLOUT.md §3.0,
§4.2 and §4.5).

    python3 -I sheet.py write <outdir> [--body f|m|both]   the layer sheets, their JSONs and body_<f|m>.json
    python3 -I sheet.py write <outdir> --install           the same, with only the frames the game gets (spr/sh): her locks
                                                           and her idle frame 0 held over the breath's frames 1-2 (INSTALL)
    python3 -I sheet.py check [--body f|m|both]            the split, put back together in Python, gives every frame
    python3 -I sheet.py installed [--body f]               the installed cells as JSON: [row, col, frame, its lock, held]
    python3 -I sheet.py installed --tools [--body f]       the tool locks' installed cells as JSON: [tool group, facing, row,
                                                           col, body lock, composed lock, tip, smear z]

Today's layout (spr/lpc/farmer.json): the full sheet 432x1856 (9 columns by 29 rows of 48x64 frames, the feet on row 60)
and the five tool sheets 432x256 (rows 12-15, JSON {"rows":[12,16]}). One sheet per layer per tool group:
    pl_<part>_<id>[_<tool>]_<f|m>.png, each with its JSON (its keys: the colours each slot is drawn in, by step).

What it does:
  - takes each frame the sample has: the locked PNGs for her (P1_ROLLOUT §2: her idles S W N E, walk S 1-8 and walk E
    1-8; walk col 0 is idle col 0, as today), the sample's own composition for him (his figure is not approved);
  - reads every pixel's letter (core.body_palette); the letters name the layer: skin, face and hands the base, hair the
    hair, and so on (LAYERS below). Sleeves are the letters of the garment that has them, so they go with it;
  - splits each frame by letter, with pre-occlusion: a garment keeps only the pixels it shows in that frame, so where a
    front arm, the hair or the head covers it, it has nothing (as LPC sheets are drawn). An outline pixel goes with the
    part it was typed in (the sample's own parts): to the layer of the nearest non-outline pixel of that part;
  - head items (hair, hats, neckwear) are drawn once per HEAD KEY (a facing at rest, or its lagging variant) and placed
    per clip, facing and frame by the head table (HEAD_TABLE); a key's pixels that a higher layer covers stay in it (the
    hat or the neckerchief lies over them), so a key is one whole drawing;
  - frames with no art yet stay empty (the loader's fallback uses today's art there, src/sh1.js).
No pixel is drawn here: every pixel is one the sample typed.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import sample as SM
import grids_shared as G

FW, FH, COLS, ROWS = 48, 64, 9, 29
TOOLS = ['', '_hoe', '_can', '_pick', '_axe', '_rod']
# today's clip rows (farmer.json): walk N W S E 0-3, idle 8-11
WALK_ROW = {'N': 0, 'W': 1, 'S': 2, 'E': 3}
IDLE_ROW = {'N': 8, 'W': 9, 'S': 10, 'E': 11}
RUN_ROW = {'N': 4, 'W': 5, 'S': 6, 'E': 7}      # P1 B2: the run, frames 1-8 (col 0 unused, as today)
# P1 B3a: the thrust rows (the body under the tools, frames 0-7) and the slash rows (grab, plant, harvest: frames 0-5)
B3A_ROW = {'thrust': {'N': 12, 'W': 13, 'S': 14, 'E': 15}, 'slash': {'N': 16, 'W': 17, 'S': 18, 'E': 19},
           # P1 B3b: the hurt row (S only) and the sit rows
           'hurt': {'S': 20}, 'sit': {'N': 25, 'W': 26, 'S': 27, 'E': 28}}
# the tools whose own sheets take the thrust rows' body for now: the axe, the pick and the hoe share one swing (their grip
# tables, farmer_<tool>.json, have one shape); the can's pour and the rod's cast are other poses, drawn with the tools in
# B4, so their rows 12-15 stay empty (the loader's fallback keeps today's there)
SWING_TOOLS = ('_hoe', '_pick', '_axe')
# P1 B4 can (round 1 lock): the can's pour stays out of SWING_TOOLS (the sample's write keeps its rows empty), but its locks were
# drawn on its own body table (grids_<b>.THRUST_CAN_<F>), so the head table places that table's frames too (thrust_can_<F>_<k>):
# the install splits each can lock on it (lock_split), its moved head into the can's own head items (her bob's _can sheet)
TABLE_TOOLS = SWING_TOOLS + ('_can',)
# P1 B4 rod (round 2 lock, E): the rod's cast stays out of SWING_TOOLS too, and its lock was drawn on its own body table
# (grids_<b>.THRUST_ROD_<F>), so the head table places that table's frames as well (thrust_rod_<F>_<k>), for the split of its
# lock (its moved head into the rod's own head items: her bob's _rod sheet, at install)
TABLE_TOOLS += ('_rod',)
# the drawing order (wardrobe378.js WD_Z)
Z = {'base': 10, 'shoes': 20, 'bottom': 30, 'top': 40, 'outer': 50, 'hair': 65, 'neck': 70, 'hat': 80}

# each body's costume: layer -> (registry sheet name, its letters, the slots its letters are keyed in)
# a slot: (look colour key, ramp kind, {letter: step}); steps are wdRamp2's: 0 outline-dark, 1 deep, 2 shadow, 3 base,
# 4 light, 5 highlight. 'fixed' letters never recolour (the eyes' whites and glints, a boot's glint)
LAYERS = {
    'f': {
        'base': ('pl_base', {'skin': ('skin', 'skin', {'1': 1, '2': 2, '3': 3, '4': 4}),
                             'eye': ('eye', 'cloth', {'i': 2, 'j': 4})},
                 {'fixed': 'wg', 'derive': {'b': ('skin', 3, ('cloth', 'red', 4), 0.38), 'p': ('skin', 2, ('cloth', 'red', 2), 0.42)}}),
        'hair': ('pl_hair_bob', {'hair': ('hair', 'hair', {'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5})}, {}),
        'top': ('pl_top_blouse', {'top2': ('top2', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4, 'c': 2}),
                                  'top': ('top', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4}),
                                  'metal': ('metal', 'cloth', {'x': 2, 'y': 3, 'v': 4})}, {}),
        'outer': ('pl_outer_apron', {'outer': ('outer', 'cloth', {'r': 1, 's': 2, 't': 3, 'u': 4})}, {}),
        'bottom': ('pl_bottom_trousers', {'bottom': ('bottom', 'cloth', {'G': 1, 'H': 2, 'M': 3, 'N': 4})}, {}),
        'shoes': ('pl_shoes_ridingboots', {'shoes': ('shoes', 'cloth', {'W': 1, 'X': 2, 'Y': 3, 'Z': 4, 'e': 5})}, {'fixed': 'z'}),
    },
    # his figure is redesigned concept-first (P1_ROLLOUT §2); these are the sample's pieces, for the tools and checks only
    'm': {
        'base': ('pl_base', {'skin': ('skin', 'skin', {'1': 1, '2': 2, '3': 3, '4': 4}),
                             'eye': ('eye', 'cloth', {'i': 2, 'j': 4})},
                 {'fixed': 'wg', 'derive': {'b': ('skin', 3, ('cloth', 'red', 4), 0.38), 'p': ('skin', 2, ('cloth', 'red', 2), 0.42)}}),
        'hair': ('pl_hair_short', {'hair': ('hair', 'hair', {'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5})}, {}),
        'top': ('pl_top_shirt', {'top': ('top', 'cloth', {'Q': 1, 'R': 2, 'T': 3, 'U': 4, 'c': 2})}, {}),
        # (his third layer, l m n q h, and a fourth, r s t u, where his concept gives him one: its lining and trim)
        'outer': ('pl_outer_vest', {'outer': ('outer', 'cloth', {'l': 1, 'm': 2, 'n': 3, 'q': 4, 'h': 5}),
                                    'outer2': ('outer2', 'cloth', {'r': 1, 's': 2, 't': 3, 'u': 4})}, {}),
        'bottom': ('pl_bottom_worktrousers', {'bottom': ('bottom', 'cloth', {'G': 1, 'H': 2, 'M': 3, 'N': 4, 'd': 5}),
                                              'bottom2': ('bottom2', 'cloth', {'k': 2}),
                                              'metal': ('metal', 'cloth', {'J': 2, 'K': 3, 'v': 4})}, {}),
        'shoes': ('pl_shoes_ridingboots', {'shoes': ('shoes', 'cloth', {'W': 1, 'X': 2, 'Y': 3, 'Z': 4})}, {'fixed': 'z'}),
        'neck': ('pl_acc_bandana', {'neck': ('neck', 'cloth', {'x': 2, 'y': 3, 'v': 4})}, {}),
        'hat': ('pl_hat_straw', {'hat': ('hat', 'cloth', {'I': 1, 'L': 2, 'O': 3, 'P': 4, 'S': 5}),
                                 'hat2': ('hat2', 'cloth', {'k': 2})}, {}),
    },
}
# letters a part may carry for a layer whose slot table has none of them (his hat band and belt share 'k'): the part decides
HEAD_ITEMS = ('hair', 'hat')      # the plan's head items the sample has (beards, glasses, head accessories: none yet)
# the first picks: the look colour of each slot is the art's own base step, so at the first picks it draws as drawn
FIRST = {'skin': '3', 'eye': None, 'hair': 'D', 'top2': 'T', 'top': None, 'metal': None, 'outer': None, 'outer2': 't', 'bottom': 'M',
         'bottom2': 'k', 'shoes': 'Y', 'neck': 'y', 'hat': 'O', 'hat2': 'k'}


def letter_layer(b):
    """letter -> layer for body b (the outline 'o' is decided per pixel; 'k' on him by the part)"""
    out = {}
    for lay, (_, slots, extra) in LAYERS[b].items():
        for key, kind, steps in slots.values():
            for ch in steps:
                out.setdefault(ch, set()).add(lay)
        for ch in extra.get('fixed', '') + ''.join(extra.get('derive', {})):
            out.setdefault(ch, set()).add(lay)
    return out


def first_pick(b, key):
    """a slot's first-pick colour: the art's base step in that slot (an iris, the bodice: their own base)"""
    P = C.PAL[b]
    if key == 'eye':
        return C.ramp('cloth', 'green' if b == 'f' else 'denim')[3]
    if key == 'top' and b == 'f':
        return C.BODICE_F[3]
    if key == 'top' and b == 'm':
        return P['T']
    if key == 'outer':
        return P['t'] if b == 'f' else P['n']
    if key == 'metal':
        return P['y'] if b == 'f' else P['K']
    return P[FIRST[key]]


# ---- the frames: name -> (sheet cells, the sample's layer list, the truth PNG or None)
def frame_specs(b):
    """[(name, [(row, col), ...], truth png path or None)]: every frame the sample has, and where it goes on the sheet"""
    L = os.path.join(HERE, 'locked')
    out = []
    for f in 'SWNE':
        cells = [(IDLE_ROW[f], 0), (WALK_ROW[f], 0)]      # walk col 0 is idle col 0 (today's rule)
        out.append(('idle_' + f, cells, lock_png(f, 'idle_' + f) if b == 'f' else None))
    for k in range(1, 9):
        out.append(('walk_S_%d' % k, [(WALK_ROW['S'], k)], lock_png('S', 'walk_S_%d' % k) if b == 'f' else None))
        out.append(('walk_E_%d' % k, [(WALK_ROW['E'], k)], lock_png('E', 'walk_E_%d' % k) if b == 'f' else None))
    # P1 B1 and B2 (sample.frames_b1b2): idle frames 1-3 and walk N and W 1-8, where the body has them. Her blink passed
    # in round 2 (7.5 against a bar of 8.0) and is locked (locked/her_blink_r2: idle frame 3 facing S, W and E); facing N
    # frame 3 is frame 0, so its truth is the locked idle N. The rest are new: no truth yet
    for name in SM.frames_b1b2(b):
        clip, f, k = name.split('_')
        # walk N and walk W passed under the same-round rule (SH_PARITY_PLAN §1: rounds 5 and 6 each within 0.5 of the
        # best hidden walk) and are locked at round 6 (locked/walk_N_r6, walk_W_r6); the idle breath stays parked
        locked = clip == 'idle' and k == '3' or clip == 'walk'
        truth = lock_png(f, name) if b == 'f' and locked else None
        out.append((name, [((IDLE_ROW if clip == 'idle' else WALK_ROW)[f], int(k))], truth))
    # P1 B2: her run (sample.frames_run), rows 4-7, frames 1-8. Run E and run W passed under the same-round rule (rounds
    # 2 and 3 each within 0.5 of the best hidden walk), locked at round 3; run S passed (rounds 4 and 5), run N passed
    # (rounds 5 and 6); all four locked at round 6, their round 6 polish kept (locked/run_<F>_r6)
    for name in SM.frames_run(b):
        clip, f, k = name.split('_')
        out.append((name, [(RUN_ROW[f], int(k))], lock_png(f, name) if b == 'f' else None))
    # P1 B3a: her thrust and slash rows (sample.frames_b3a). Slash E and slash W passed under the same-round rule (rounds 1
    # and 2 each within 0.5 of the best hidden piece, and both beat today's) and are locked at round 2
    # (locked/slash_E_r2, slash_W_r2), then again at round 3 with its polish adopted (locked/slash_E_r3, slash_W_r3); the
    # rest are new: no truth yet (the thrust is parked at round 3, its working version, until B4 judges it with its tools).
    # Slash S and slash N (the act rows facing the camera and away) are STAND-INS at round 1: two blind critics put them
    # over today's in both facings (judge/act_SN_r1: S 5.5 and 6 against 3 and 3, N 4.5 and 5 against 2 and 2), so they
    # are installed from locked/slash_S_r1 and slash_N_r1 (the round's frames after one pass on the critics' notes) and
    # the slash row is the reset art in all four facings; they have not passed the same-round rule
    for name in SM.frames_b3a(b):
        clip, f, k = name.split('_')
        locked = clip == 'slash'
        out.append((name, [(B3A_ROW[clip][f], int(k))], lock_png(f, name) if b == 'f' and locked else None))
    # lock polish: a locked frame opened for one fix takes its pixels from the parts (no truth), and the check holds its
    # difference from the lock to the opened regions (locks())
    return [(n, c, None if (b, n) in POLISH else t) for n, c, t in out]


# P1 B1/B2 round 4 (the coordinator's lock polish, scored this round and reverted if it scores lower): her walk E's and
# idle E's back flick (walk W's curled flick, mirrored and lit from the top left) and walk E's planted-boot creep (held
# as walk W's was). The regions each may change in, x0, y0, x1, y1 (exclusive): the flick over the head's bob, the legs
# Round 4's polish was KEPT (the critic, comparing directly: walk E narrowly better, idle E slightly better, the blink
# not worse): her walk E 1-8, idle E frame 0 and blink E are locked again at round 4 (walk_E_r4h, her_r4h_idle_E,
# her_blink_r4h; a fresh render matched judge/her_b1b2_r4, 0 px)
# Round 5 lock polish (the coordinator, critic r4, blocking for us: the swung-back cream sleeve across the whole bodice
# read as a sash, [repeated]): walk E's near arm swung back (back2 on frame 1, back1 on frames 2 and 8) opened inside the
# sleeve box (the arm part's place over the bob); scored this round, reverted if it scores lower. Round 6 (critic r5: the
# swung-back sleeve a flat, cool block with no elbow): the same three frames opened again in the same box, for the sleeve
# in the cream's base with a lit back edge, the elbow 1 px past the back outline and the hand clear of it (grids_f.ARM_EN,
# ARM_EN_X); the round 4 lock stays until the critic scores it
# Round 6's polish was KEPT (the critic, comparing directly: walk E better than its round 4 lock, 7.0): walk E 1-8 locked
# again at round 6 (walk_E_r6h; a fresh render matched judge/her_b1b2_r6, its sheets and its strip, 0 px); no frame open
# P1 B2 run round 4 lock polish (the critic, round 3): run E and run W frames 4 and 8 (the rear shin folded up behind,
# its boot 5 px over the front sole: grids_f.LEGS_RUN_E / LEGS_RUN_W P4), every frame's boots a 1 px lit top edge, inside
# 'run_legs' (12, 44, 38, 61); run W frames 4-6 the forward sleeve under a 1 px shade line, inside 'run_shoulder'.
# Round 4's polish was KEPT (the critic, blind: run E 6.0 and run W 6.0, the round 3 version 5.5 in both): run E and run
# W locked again at round 4 (locked/run_E_r4, run_W_r4; a fresh render matched judge/her_run_r4's 1x strip and its
# round 4 sheets, 0 px); no frame open
# Round 5 lock polish (the critic, round 4; scored this round, reverted to locked/run_E_r4 and run_W_r4 if it scores
# lower): run E and run W's push frames 3 and 7 (P3 the planted boot 3 px behind the hip, its heel a row up; P7 the free
# knee 2 px forward), inside 'run_legs' (its foot now y61, the old P3 outline's row); run W's forward forearm and fist a
# row lower (ARM_RUN_WN fwd1, fwd2) on 4-6, and as the far arm (a step darker, peeking past the chest) on 1, 2 and 8,
# inside 'run_forearm'
POLISH_BOX = {'flick': (6, 28, 13, 39), 'legs': (14, 48, 36, 63), 'sleeve': (14, 36, 30, 54),
              'run_legs': (12, 44, 38, 62), 'run_shoulder': (20, 36, 30, 42), 'run_forearm': (12, 36, 26, 48)}
# Round 5's polish was KEPT (the critic, blind: run E 6.0 and run W 6.0, each better than its round 4 lock): run E and
# run W locked again at round 5 (locked/run_E_r5, run_W_r5); run S passed (5.5 against 6.0 in round 4, 5.5 against 5.5
# in round 5, and beats today's run) and is locked at round 5 (locked/run_S_r5); each after a fresh render matched
# judge/her_run_r5's 1x strip (E and W its polish sheet too) and its round 5 sheets, 0 px; no frame open
# Round 6 lock polish on the round 5 locks (the critic, round 5; scored this round, reverted to locked/run_S_r5, run_E_r5
# and run_W_r5 if it scores lower): every facing's run legs lifted in value (critic r5: trousers, boots and outline three
# dark values side by side, one dark mass at 1x and at night): the trousers' deep step gone, their shadow step a step up
# (the shaded edge kept), the boots' body a step up, the far leg (E, W) losing only its lit edges (grids_f._FAR_LEG):
# E and W 1-8 inside 'run_legs', S 1-8 inside 'run_legs_s'. E's forward forearm and fist a row lower with its two top
# sleeve rows in the sleeve's shadow (grids_f.ARM_RUN_EN fwd1, fwd2; the far arm too, on 1, 2 and 8) inside
# 'run_forearm_e'; W's first cream sleeve row in the sleeve's shadow on 4-6 (ARM_RUN_WN fwd1, fwd2) inside
# 'run_forearm'; S's swung-back sleeve ('elbow', frames 2-4 and 6-8) a tone darker than the forward one on the
# screen-left side and slanting its lower 2 rows 1 px in toward the hip on both, inside 'run_sleeve_s'
POLISH_BOX.update({'run_legs_s': (13, 48, 36, 64), 'run_sleeve_s': (12, 36, 37, 47), 'run_forearm_e': (22, 36, 38, 48)})
# Round 6's verdict (blind: run S 5.5, run E 6.0, run N 5.5, run W 6.0; hidden walks S 5.5/5.0, E 6.0/5.5, N 4.5/5.0,
# W 6.0/5.5): the S, E and W polish better than the round 5 locks and KEPT; run N passes (rounds 5 and 6 each 5.5
# against a best hidden 5.0, and it beats today's run): HER RUN PASSES in all four facings. All four locked at round 6
# (locked/run_S_r6, run_E_r6, run_W_r6, run_N_r6) after a fresh render matched judge/her_run_r6's 1x strip (S, E and W
# its polish sheet too) and the round 6 sheets, 0 px; no frame open
POLISH = {}
# P1 B3a round 3 lock polish on slash E and W (the critic, round 2; scored this round, reverted to locked/slash_E_r2 and
# slash_W_r2 if it scores lower): the back boot held on frame 0's column on 1-4 (it slid back), the back knee down a
# shin's length ahead of it as a 2 px lit kneecap on 2-3. Only the legs' box may change
POLISH_BOX.update({'slash_legs': (12, 50, 38, 64)})
# Round 3's verdict (blind: slash E 5.5 and slash W 5.5, the polish better than the round 2 lock, the back boot now
# holding its column): the round 3 polish is ADOPTED and slash E and W are locked again at round 3 (locked/slash_E_r3,
# slash_W_r3) after a fresh render matched judge/her_b3a_r3's 1x strip and the round 3 sheets, 0 px
# Round 4 lock polish on the round 3 locks (the critic, round 3; scored this round, reverted to locked/slash_E_r3 and
# slash_W_r3 if it scores lower): the kneel on frames 2-3 (the kneecap lost at 1x, the lower body a dark knot): an
# outline row between the back boot and the thigh over it, the kneecap 3 px lit (two over one), the back thigh a value
# step up (grids_f.B3A_LEGS_E / B3A_LEGS_W 'kneel'). Only the legs' box may change
# Round 4's verdict (blind: slash E 5.5 and slash W 5.5, the polish THE SAME as the round 3 lock, invisible at 1x): a
# polish that doesn't show at 1x is NOT ADOPTED. Slash E and W frames 2-3 are back on the round 3 locks (grids_f 'kneel'
# reverted) and the slash_legs polish box is closed; no frame open


# P1 B4: her AXE swing E and W passed under the same-round rule (rounds 3 and 4: 5.0 and 6.0 against a hidden swing of
# 5.5 each round, and both beat today's) and are locked at round 4 (locked/thrust_axe_E_r4, thrust_axe_W_r4) after a
# fresh render matched judge/her_axe_r4 (every file, 0 px). A tool lock holds, per thrust frame: the body
# (f_thrust_<F>_<k>.png, the parts' composition), the frame with its tool composed in the game's order
# (f_thrust_axe_<F>_<k>.png: the back part, the body, the front part, the smear on its z) and the tool's data
# (tools.json: origin, back, front, tip and smear, as tools_<b>.py types them). check() holds them with check_tool_locks().
# They ARE installed (P1 B4 hookup, behind ?sh=1), from the lock folders alone: the body into the tool's own sheets, the tool
# into its per-frame tool sheets (tool_install() and tool_sheets() below); locks() and the walking sheet's install leave them out
TOOL_LOCKS = {'f': {('axe', 'E'): 'thrust_axe_E_r4', ('axe', 'W'): 'thrust_axe_W_r4'}}
# P1 B4: her PICK swing E and W passed under the same-round rule (rounds 1 and 2: 5.0 and 5.0 against a hidden swing of 4.5
# and 3.5, both beat today's, nothing BLOCKING on them) and are locked at round 2 (locked/thrust_pick_E_r2,
# thrust_pick_W_r2) after a fresh render matched judge/her_pick_r2 (every file, 0 px). Their body frames are the axe E
# and W locks' body frames, pixel for pixel (one shared thrust body side on)
TOOL_LOCKS['f'].update({('pick', 'E'): 'thrust_pick_E_r2', ('pick', 'W'): 'thrust_pick_W_r2'})
# tool lock polish: (body, tool, facing, frame) -> [box names]: inside the boxes (x0, y0, x1, y1, exclusive) the body and
# the tool may change and the frame's tool data is not held; outside them every pixel stays as locked
TOOL_POLISH = {}
TOOL_POLISH_BOX = {}
# Round 5 lock polish on the axe E and W locks (the coordinator, critic r4; scored this round, reverted to the round 4
# locks if it scores lower): frame 5's smear head-wide (6-7 px) over its last third, filled toward her shoulder, so it
# blends into the head (only the band's lower front may change); frame 4 three rows of the haft laid in front over the
# collar just above the fists (no handle showed between the fists and the head: a sign on a pole)
# Round 5's verdict (blind: S 5.0, E 6.0, N 4.5, W 6.0; hidden swing 6.5): the E and W polish THE SAME as the round 4
# locks, so NOT ADOPTED. tools_f.py is back on the round 4 art (git 2078fee3), the polish boxes are closed and no axe
# frame is open; axe S and N are PARKED at round 4 as working versions
# Pick round 3 lock polish on the pick E and W locks (the coordinator, critic r2; scored this round, reverted to the round
# 2 locks if the critic does not call it better): frame 3 the head back and down behind her shoulders on a near level
# handle, the torso a px further back (grids_f THRUST_PICK_E/W 3: the shoulders, the head and the arms move, the hips
# hold), inside 'pick_wind'; frame 5 the smear faded from its tail, inside 'pick_smear'; frames 5-6 the ground slit a dark
# 2 px gap a px clear of the head, inside 'pick_bite'; frame 6 no streak, inside 'pick_streak'. Each box was sized on the
# measured difference from the lock (E 3: body x 2-31 y 16-45, the pick x 0-31 y 6-45; E 5: x 29-47 y 7-61; E 6: x 37-47
# y 36-61; W its mirror)
# (the boxes: pick_wind_e (0, 6, 33, 47), pick_smear_e (28, 6, 48, 47), pick_streak_e (42, 35, 48, 45), pick_bite_e (36, 59,
# 48, 64); W pick_wind_w (15, 6, 48, 47), pick_smear_w (0, 6, 22, 47), pick_streak_w (0, 35, 8, 45), pick_bite_w (0, 59, 14, 64))
# Round 3's verdict (blind: E 6.0, W 6.0, NEW narrowly BETTER than the round 2 lock in both, frame 3 now travelling and the
# stray streak gone, nothing BLOCKING; S 4.5 and N 4.0 BLOCKING; hidden swing 4.0): the polish is ADOPTED. Before the lock,
# the critic's one fix (its one regression: frame 5's broken smear start read as a dotted line) went in inside the open
# pick_smear boxes as a pure gap fill at the tail (8 px of m each in E 5 and W 5, every other pixel as judged; a fresh
# render had matched judge/her_pick_r3, every file 0 px). Pick E and W are locked again at round 3
# (locked/thrust_pick_E_r3, thrust_pick_W_r3: the bodies from grids_f THRUST_PICK_E/W, the frames composed with the pick
# and the tool data); the pick_* boxes are closed and no pick frame is open. Pick S and N are PARKED at round 3 as working
# versions (the coordinator: front and back tool swings have plateaued on both tools)
TOOL_LOCKS['f'].update({('pick', 'E'): 'thrust_pick_E_r3', ('pick', 'W'): 'thrust_pick_W_r3'})
# P1 B4: her HOE swing E and W passed under the same-round rule (round 5, two blind critics on the same art, the second the
# confirmation: A E 5.5, W 5.5 against a hidden swing of 4.0; B E 6.0, W 6.0 against 5.5; both beat today's, nothing BLOCKING)
# and are locked at round 5 (locked/thrust_hoe_E_r5, thrust_hoe_W_r5: the bodies from grids_f THRUST_HOE_E/W with the hoe's
# own arm parts, the frames composed with the hoe in the game's order and the tool data, its smear on 'top' on frame 5) after
# a fresh render matched judge/her_hoe_r5 (every file, 0 px). Hoe S and N are PARKED at round 1 as working versions, as the
# axe's and the pick's S and N are: front and back tool swings wait for a dedicated drill
TOOL_LOCKS['f'].update({('hoe', 'E'): 'thrust_hoe_E_r5', ('hoe', 'W'): 'thrust_hoe_W_r5'})
# P1 B4: her WATERING CAN E and W passed under the same-round rule (round 1, two blind critics on the same art, the second the
# confirmation: A E 6.0, W 6.0 against a hidden piece of 4.0; B E 6.0, W 6.0 against 5.0; both beat today's, nothing BLOCKING)
# and are locked at round 1 (locked/thrust_can_E_r1, thrust_can_W_r1: the bodies from grids_f THRUST_CAN_E/W with the can's
# own arm parts, the frames composed with the can in the game's order and the tool data: every frame a front part, no back
# part, no smear, its tip the rose's mouth, where the engine's water starts) after a fresh render matched judge/her_can_r1
# (every file, 0 px). Can S and N are PARKED at round 1 as working versions, as the other tools' S and N are
TOOL_LOCKS['f'].update({('can', 'E'): 'thrust_can_E_r1', ('can', 'W'): 'thrust_can_W_r1'})
# P1 B4: her FISHING ROD E passed under the same-round rule (round 2, two blind critics on the same art, the second the
# confirmation: A E 6.0 against a hidden piece of 6.0; B E 5.5 against 6.0; both beat today's, nothing BLOCKING on E in
# either) and is locked at round 2 (locked/thrust_rod_E_r2: the bodies from grids_f THRUST_ROD_E with the rod's own arm
# parts, the frames composed with the rod in the game's order and the tool data: every frame a front part, no back part, no
# smear, its tip the rod's last pixel, where the engine's line starts) after a fresh render matched judge/her_rod_r2 (every
# file, 0 px). Rod W did NOT pass (critic A: BLOCKING on W 2-3, the sleeve a strip up her side hairline and the forearm level
# along her crown) and stays open for round 3; rod S and N are PARKED at round 1 as working versions, as the other tools' S
# and N are
TOOL_LOCKS['f'].update({('rod', 'E'): 'thrust_rod_E_r2'})
# P1 B4: her FISHING ROD W passed under the same-round rule (round 3, W judged with the locked E as context, two blind critics
# on the same art, the second the confirmation: A W 6.0 against a hidden best of 5.0; B W 5.5 against a hidden best of 6.0;
# both beat today's, nothing BLOCKING) and is locked at round 3 (locked/thrust_rod_W_r3: the bodies from grids_f THRUST_ROD_W
# with the rod's own arm parts, W's own wind-up arm 'rodwind' on 2 and 3, the frames composed with the rod in the game's order
# and the tool data: every frame a front part, no back part, no smear, its tip the rod's last pixel, where the engine's line
# starts) after a fresh render matched judge/her_rod_r3 (every file, 0 px). Rod E stays locked at round 2; rod S and N are
# PARKED at round 1 as working versions, as the other tools' S and N are
TOOL_LOCKS['f'].update({('rod', 'W'): 'thrust_rod_W_r3'})
# P1 B4: her AXE swing facing S passed at round 4 (the finished front swing, two blind critics on the same art, the second the
# confirmation: round 3 A 6.0 against a hidden swing of 4.0, nothing BLOCKING; round 4 A 6.0 against 5.5 and B 6.0 against 3.5,
# both beat today's, nothing BLOCKING) and is locked at round 4 (locked/thrust_axe_S_r4: the bodies from grids_f THRUST_AXE_S
# with the axe's own S arm parts, the frames composed with the axe in the game's order and the tool data: every frame a front
# part, its smear 'top' on frame 5, the bite on 5-6 (the slit f in the stump's cut top, the chips' light y, shaded z and bark f)
# typed into the front part for the maple stump at its spot, its base 15 px under her feet) after a fresh render matched
# judge/her_axe_S_r4's S row (every file, 0 px)
# P1 B4: her AXE swing facing N passed at round 5 (the last targeted round, frames 5-6 only; two blind critics on the same art: A
# 6.0 against a hidden swing of 5.0, B 6.0 against 5.5, both beat today's and both better than round 4, nothing BLOCKING) and is
# locked at round 5 (locked/thrust_axe_N_r5: the bodies from grids_f THRUST_AXE_N with the axe's own N arm parts, the frames
# composed in the game's order and the tool data: every frame a back part, no smear, the bite on 5-6 (the cut V, z lit wood and
# f slit, and the 3x2 slivers z, u, f) typed into the back part for the maple stump at its spot, 16 px east of her anchor and
# 17 px north of her feet) after a fresh render matched judge/her_axe_N_r5 (every file, 0 px). Round 4 is kept as AXE_N_R4F /
# THRUST_AXE_N_R4F. The axe's four facings are now locked; its S and N rows are installed by the S/N install below
TOOL_LOCKS['f'].update({('axe', 'S'): 'thrust_axe_S_r4', ('axe', 'N'): 'thrust_axe_N_r5'})
# Her frames facing N opened and locked again for ONE reason, the bob from behind (grids_f.HEAD_N and the HEM_N_ blocks: the
# old hem left her neck bare; passed after two blind critics, judge/her_bob_N_r1): her_r22_idle_N, walk_N_r7, run_N_r8 and
# the axe N's body at round 6 (its tool and data as round 5's). Only the hair's rows (from y28 down at rest) differ from the locks before
TOOL_LOCKS['f'].update({('axe', 'N'): 'thrust_axe_N_r6'})
# P1 B4: her WATERING CAN facing S and N as a STAND-IN (pixel round 3, the fix pass on round 2's two critics: new S 6/7 and 7/6,
# new N 8/6 and 7/5 for read and finish, against today's 3/4, 4/4 and 2/3, 2/3; not passed, so spr/v3/standin.json names it), so the
# old player is gone from those rows: locked/thrust_can_S_r3 and thrust_can_N_r3, written by can_judge.py lock: the bodies from grids_f THRUST_CAN_S/N with the can's own arm
# parts, the frames composed with the locked side view of the can in the can's own 64x64 tool cell (tools.json "cell"), every
# frame a front part, its tip the rose's mouth, and the row's own water ("stream": where it ends from the tip; "water": what it
# does on each pour frame), which tool_staging() hands to body_<b>.json for src/sh1.js
TOOL_LOCKS['f'].update({('can', 'S'): 'thrust_can_S_r3', ('can', 'N'): 'thrust_can_N_r3'})


def tool_entry(e):
    """a tool frame entry (tools_<b>.py) as plain data: what a tool lock's tools.json holds"""
    sm = e.get('smear')
    return {'origin': list(e['origin']), 'back': C.part(e['back']) if e.get('back') else None,
            'front': C.part(e['front']) if e.get('front') else None, 'tip': list(e['tip']),
            'smear': [sm[0], sm[1], C.part(sm[2]), sm[3]] if sm else None}


def check_tool_locks(b):
    """each tool lock's frames, composed again from the parts, against the lock: the body, the frame with its tool and
    the tool's data; a frame open for polish only inside its boxes"""
    bad, comp = 0, None
    for (tool, f), folder in sorted(TOOL_LOCKS.get(b, {}).items()):
        d = os.path.join(HERE, 'locked', folder)
        frames = json.load(open(os.path.join(d, 'tools.json')))['frames']
        comp = comp or SM.frames_b3a(b)
        for k, want in enumerate(frames):
            name = 'thrust_%s_%d' % (f, k)
            opened = TOOL_POLISH.get((b, tool, f, k))
            body = np.array(Image.open(os.path.join(d, 'f_%s.png' % name)).convert('RGBA'))
            with_tool = np.array(Image.open(os.path.join(d, 'f_thrust_%s_%s_%d.png' % (tool, f, k))).convert('RGBA'))
            # the working art is composed in the KIND's cell (tools_<b>.CELL), the lock in its OWN (an older lock of a kind that
            # since asked for a wider cell is still 48x64): the lock's frame at its place in the kind's cell, nothing outside it
            now = SM.thrust_tool_rgba(b, f, k, tool)
            kindc, lockc = (now.shape[1], now.shape[0]), (with_tool.shape[1], with_tool.shape[0])
            ex = (kindc[0] - FW) // 2                   # (her frame lies ex columns into the kind's cell)
            inside = np.zeros(now.shape[:2], bool)
            for o in opened or []:
                x0, y0, x1, y1 = TOOL_POLISH_BOX[o]
                inside[y0:y1, x0 + ex:x1 + ex] = True
            db = (C.render(C.compose(SM.thrust_frame(b, f, k, tool)), C.PAL[b]) != body).any(axis=2)
            fits = kindc[0] >= lockc[0] and kindc[1] >= lockc[1]
            dt = (now != in_cell_of(with_tool, lockc, kindc)).any(axis=2) if fits else np.ones(now.shape[:2], bool)
            ob, ot = int((db & ~inside[:FH, ex:ex + FW]).sum()), int((dt & ~inside).sum())
            same = tool_entry(SM.tool_parts(b, tool, f, k)) == want
            bad += (ob > 0) + (ot > 0) + (not same and not opened)
            print('%s %-11s %s lock %s: body %d px, with the %s %d px different%s; its data %s' % (
                b, name, tool, folder, ob, tool, ot,
                ' outside the opened %s (%d and %d inside, lock polish)' % ('+'.join(opened), int((db & inside).sum()),
                                                                          int((dt & inside).sum())) if opened else '',
                'the same' if same else ('changed (lock polish)' if opened else 'CHANGED')))
    return bad


# ---- P1 B4: the tools installed per frame (P1_ROLLOUT §4.4 item 4), FROM THE LOCKS ONLY (no working tools module is read: tools_f.py
# may be mid-edit). For each tool lock (TOOL_LOCKS: the axe E and W at round 4, S at round 4 and N at round 5, the pick's at round
# 3, the hoe's at round 5, the can's at round 1, the rod's E at round 2 and W at round 3):
#   - its body frames, split into the layers by their letters (the parts say only which layer a pixel goes to, as for every lock), at
#     that facing's thrust row (rows 12-15: N W S E) of that tool's OWN layer sheets (pl_<part>_<id>_<tool>_<b>), never the other
#     tools' or the walking sheet's. The facings with no lock (every tool's S and N but the axe's) stay empty there, so their rows
#     are today's, whole;
#   - its parts, in three per-frame tool sheets in the tool layout (432x256, rows 12-15, JSON {"rows":[12,16]}):
#         pl_tool_<kind>_back_<b>    drawn before the body (src/main.js d.player: toolOverlay 'back')
#         pl_tool_<kind>_front_<b>   drawn after it (toolOverlay 'front')
#         pl_tool_<kind>_smear_<b>   the swing's smear, on its own z per frame (the JSON's "z": 'top' after the front part, over the
#                                    crown as Sun Haven's smear lies; 'back' before the back part; null where the frame has none)
#     each listing the frames it draws (a whole row: a frame with no such part is drawn, and empty), its keys (TOOL_PAL's letters at
#     the colours the art is drawn in: the game recolours them by the metal grade), the outline and the fixed colours its tool's locks
#     draw (tool_fixed(): the haft's lit edge h; the hoe's clods, furrow and smear too; the can's rose greys; the rod's grip and
#     reel greys), which never recolour, and the rod's its shaft ("shaft": its lit edge and dark side as drawn, recoloured by the
#     rod's own level through toolfx.js ROD_COL, SHAFT_TOOLS). The can's and the rod's back and smear sheets list their frames and
#     draw nothing (every can and rod frame is its front part), as the hoe's smear sheet does on the frames with no smear;
#         pl_tool_<kind>_bite_<b>    (the axe S and N) the bite: the cut and the chips typed into a part for the stump at the spot
#                                    the swing was drawn for, split out of that part by its letters (BITE) and drawn only when the
#                                    swing hits such a stump there; its "z" per frame says which part it goes with ('front': after
#                                    the front part, before a 'top' smear; 'back': after the back part; null where it has none);
#   - each frame's tip (where hitFx throws its chips; the can's, the rose's mouth, where the engine's water starts; the rod's, its
#     last pixel, where the engine's line and float start), with the frames' face anchors and head tops, in body_<b>.json "tools";
#     and (the axe S and N) where the swing was drawn to stand: "target" (per row, the target's anchor from hers, px), "over" (per
#     row, the frames her front part, bite and 'top' smear draw over the target) and "bite" (the stump sprites the bite fits).
# The game draws a tool row per frame only when the body's row and the tool's are both whole (src/sh1.js, the complete-row rule).
# The colours as the locks were drawn (tools_f.py at the axe's round 4 lock, git 2078fee3): TOOL_PAL's keys at TOOL_PAL's colours
# (src/toolfx.js; tool_keys_check() holds them to it), the reset's outline o and the haft's lit edge h. Pinned here, and each lock's
# parts in them over its body must give its composed frames, 0 px (tool_lock_frames())
TOOL_RGB = {'D': (84, 52, 28), 'M': (124, 82, 46), 'L': (176, 126, 76),
            's': (60, 64, 76), 'b': (92, 98, 112), 'm': (150, 156, 170), 'l': (204, 210, 222), 'e': (244, 248, 252)}
TOOL_KEYS = {k: '#%02x%02x%02x' % v for k, v in TOOL_RGB.items()}
TOOL_FIXED = {'h': '#cc9e62'}
# P1 B4 hoe (round 5 lock): the hoe's free pixels and its smear are fixed colours too, as tools_f.PAL types them, never recoloured
# by the metal grade: the clods c #c4a27a and d #866444 (toolfx.js HIT_FX.hoe's brighter clod), the furrow u #6e5034 (its darkest
# clod tone), the smear's pale steps p #aca6a0 and q #7a7674. None of the five letters is a TOOL_PAL letter, none of the colours
# is a TOOL_PAL colour or the outline, and no axe or pick lock draws them; what must hold for every fixed colour is narrower
# (tool_keys_check()): not a recoloured key's colour, nor the outline. Each tool's per-frame sheets list only the fixed colours
# its own locks draw (tool_fixed()), so the axe's and the pick's still list h alone
TOOL_FIXED.update({'c': '#c4a27a', 'd': '#866444', 'u': '#6e5034', 'p': '#aca6a0', 'q': '#7a7674'})
# P1 B4 can (round 1 lock): the rose's greys, as tools_f.PAL types them, fixed, never recoloured by the can's grade (today's
# stamped can keeps its rose grey at every grade too): its dark g #464953, its mid r #868a93 and its light face i #d7d8da. They
# ARE TOOL_PAL's g, h and i colours (its rose greys, which no grade recolours), and that is allowed: the grade's recolour maps
# only the colours of the sheet's keys (TOOL_KEYS), and none of the three is a key's colour or the outline. The letters are
# their own: r, as tools_f.PAL types the mid grey, since h is the haft's lit edge here; g, r and i clash with no key's letter
# nor any fixed letter before them (h c d u p q), and no axe, pick or hoe lock draws them, so those tools' sheets still list
# only their own (tool_fixed())
TOOL_FIXED.update({'g': '#464953', 'r': '#868a93', 'i': '#d7d8da'})
# P1 B4 rod (round 2 lock, E): the grip's charcoal k #3a363c and its lit edge a #5c565c, as tools_f.PAL types them (today's
# drawRod grip, which keeps its greys at every rod), fixed, never recoloured. Neither is a key's colour or the outline, the letters
# clash with no key's or earlier fixed letter, and no axe, pick, hoe or can lock draws them. The reel draws the can's g and i
TOOL_FIXED.update({'k': '#3a363c', 'a': '#5c565c'})
# P1 B4 axe S and N (round 4 and round 5 locks): the bite's colours, as tools_f.PAL types them, fixed, never recoloured by the
# axe's grade: the slit in the stump's cut top f #2a1c26 (the stump's own dark wood; the chips' bark corner and the slivers' dark
# end too), a chip's light wood y #ecd29c (HIT_FX.axe's first chip) and its shaded side z #b08a52 (the N cut's lit wood and the
# slivers' lit face too). The N slivers' underside is the hoe's furrow u #6e5034, already fixed. None of f, y, z is a key's letter
# or colour or the outline, and they clash with no fixed letter before them; no lock but the axe's S and N draws them
TOOL_FIXED.update({'f': '#2a1c26', 'y': '#ecd29c', 'z': '#b08a52'})
# The rod's shaft, v #e8c470 (its lit edge) and w #a67c34 (its dark side), is drawn and judged in toolfx.js ROD_COL's first rod
# (bamboo). Today's drawRod colours the shaft by the rod's own level (S.rod, through ROD_COL), not by TOOL_TIER's metal grade,
# so the shaft is neither a recoloured key nor a fixed colour. TOOL_SHAFT gives the two letters their judged colours (TOOL_HEX,
# so the lock check composes the rod lock); tool_fixed() does not list them
TOOL_SHAFT = {'v': '#e8c470', 'w': '#a67c34'}
# P1 B4 rod (the install): the shaft RECOLOURS BY THE ROD'S LEVEL, never pinned (pinned, every rod would be bamboo). The rod's
# per-frame sheets list the shaft's two colours as drawn, "shaft": [lit edge v, dark side w] (SHAFT_TOOLS), and src/sh1.js
# shToolCv takes each to toolfx.js ROD_COL's pair for the rod in hand (S.rod: bamboo, ash, greenheart, Hollow-glass), the lit edge
# to the pair's light, the dark side to its dark, as today's drawRod takes them; the grip's k and a, the reel's g and i and the
# outline stay fixed. tool_keys_check() holds TOOL_SHAFT to ROD_COL's first pair and clear of every key, fixed colour and the
# outline (sh_index.py holds each sheet's listing the same way)
SHAFT_TOOLS = ('rod',)
SHAFT_ORDER = ('v', 'w')
TOOL_HEX = dict(TOOL_KEYS, o=C.OUTLINE, **TOOL_FIXED, **TOOL_SHAFT)
TOOL_PARTS = ('back', 'front', 'smear')
TOOL_ROW = B3A_ROW['thrust']
# P1 B4 can (the install): the tools whose tip starts the engine's water. The game draws the stream from the tip a layer returns, and
# src/sh1.js (SH_TIPAT) has the drawn can return it from its front part alone, so the stream is drawn once, after the front part, as
# judge.py drew it for the critics. That holds only while each of their lock frames has a front part and no smear (a 'top' smear would
# lie over the stream in the judge and under it in the game): tool_lock_frames() holds it
WATER_TOOLS = ('can',)
# P1 B4 axe S and N (the install): THE BITE. The S and N hit frames (5-6) carry the bite typed into the axe's part (S into its front
# part, N into its back part): the slit, the fresh wood and the chips, painted for the farm's felled maple stump at the spot the swing
# was drawn for. Over another target, or with none (a swing at a tree, at another stump, a weapon swing), those pixels would float as
# tan bits under the head, so the install splits them into their own part, pl_tool_<kind>_bite_<b>, which the game draws only when the
# swing hits a stump the bite fits at that spot (src/sh1.js). The bite is its letters: f (the slit, the bark corner, a sliver's dark
# end), y and z (a chip's light and shaded wood, the cut's lit wood) and u (a sliver's underside). No head or haft pixel is typed in
# them, and no bite pixel was typed over a head or haft pixel (measured on the locks' parts), so the part without them is exactly the
# head and the haft, and the part plus the bite at its z is the lock again (check(), 0 px)
BITE = {'axe': 'fyzu'}
# where the swing was drawn to stand, as judge.py staged it for the critics (held to judge.py's own constants by check()): the target's
# anchor from hers in px (facing S the stump's base 15 px under her feet, on her anchor's column: judge STUMP_DS['new']; facing N 16
# px east of her anchor and 17 px north of her feet: STUMP_N_DX['new'], STUMP_N_DY), and the frames on which, facing S, her front
# part, its bite and its 'top' smear are drawn over the stump, which is nearer the camera and otherwise draws over her (STUMP_OVER)
TOOL_TARGET = {('axe', 'S'): (0, 15), ('axe', 'N'): (16, -17)}
TOOL_OVER = {('axe', 'S'): (5, 6)}
# the stump the bite was painted on (judge.py STUMP_PNG: the farm's felled maple, spr/lpc/obj, drawn at its anchor); the bite fits it
# and every stump sprite the same in size, anchor and the place of every pixel (bite_targets(): today stump_of_maple_red too)
BITE_ON = 'stump_of_maple_orange'


def tool_keys_check():
    """TOOL_KEYS against src/toolfx.js's TOOL_PAL (the keys the game recolours by grade): -> list of mismatches; and each fixed
    colour (TOOL_FIXED) held clear of them: not a recoloured key's letter or colour, not the outline. The grade's recolour
    (src/sh1.js shToolCv) maps only the colours of the sheet's keys, TOOL_KEYS, so a fixed colour may equal one of TOOL_PAL's
    other colours (the can's rose greys are its g, h and i) and still never recolour; and a fixed letter may be one of
    TOOL_PAL's other letters (the haft's h is TOOL_PAL's h, a grey no sheet lists as a key): the sheets carry colours"""
    import re
    js = open(os.path.join(ROOT, 'src', 'toolfx.js')).read()
    m = re.search(r'const TOOL_PAL=\{(.*?)\};', js)
    pal = {k: tuple(int(v) for v in re.findall(r'\d+', c)) for k, c in re.findall(r'(\w):\[([^\]]*)\]', m.group(1))}
    out = ['%s: %s here, %s in toolfx.js' % (k, v, pal.get(k)) for k, v in TOOL_RGB.items() if pal.get(k) != v]
    rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
    for ch, hx in sorted(TOOL_FIXED.items()):
        if ch in TOOL_KEYS or ch == 'o':
            out.append('fixed %s is a recoloured key\'s letter' % ch)
        hit = ['key ' + k for k, v in TOOL_RGB.items() if v == rgb(hx)] + (['the outline'] if hx.lower() == C.OUTLINE.lower() else [])
        if hit:
            out.append('fixed %s %s is the colour of %s (the grade would recolour it)' % (ch, hx, ', '.join(hit)))
    # (P1 B4 rod) the shaft: drawn in ROD_COL's first pair (light, dark), so the level's recolour finds it; its letters and colours
    # no key's, no fixed colour's and not the outline's (a shaft colour that were one would be recoloured twice, or not at all)
    m = re.search(r'const ROD_COL=(\[.*?\]);', js)
    rc = json.loads(m.group(1)) if m else None
    first = [tuple(rc[0][i]) for i in range(2)] if rc else None
    if [rgb(TOOL_SHAFT[ch]) for ch in SHAFT_ORDER] != first:
        out.append('shaft %s: %s here, ROD_COL\'s first pair %s in toolfx.js' % (
            '/'.join(SHAFT_ORDER), [TOOL_SHAFT[ch] for ch in SHAFT_ORDER], first))
    for ch, hx in sorted(TOOL_SHAFT.items()):
        if ch in TOOL_KEYS or ch in TOOL_FIXED or ch == 'o':
            out.append('shaft %s is a key\'s or a fixed letter' % ch)
        if rgb(hx) in set(TOOL_RGB.values()) | {rgb(h) for h in TOOL_FIXED.values()} | {rgb(C.OUTLINE)}:
            out.append('shaft %s %s is a key\'s, a fixed or the outline\'s colour' % (ch, hx))
    return out


def tool_fixed(T, tool):
    """the fixed colours (TOOL_FIXED) a tool's locks draw in any of their parts, sorted: what each of its per-frame sheets lists"""
    used = set()
    for (t, f), fr in T.items():
        if t == tool:
            for e, bp, cp in fr:
                for rows in (e.get('back'), e.get('front'), (e.get('smear') or [None] * 3)[2]):
                    used |= set(''.join(rows or []))
    return sorted(TOOL_FIXED[ch] for ch in used if ch in TOOL_FIXED)


def rgba_png(p, cell=(FW, FH)):
    """a lock frame: her 48x64 frame, or a frame composed in a tool kind's own cell"""
    a = np.array(Image.open(p).convert('RGBA'))
    assert a.shape == (cell[1], cell[0], 4) and set(np.unique(a[..., 3])) <= {0, 255}, (p, a.shape)
    return a


# A TOOL KIND'S OWN CELL (the coordinator's ruling for the can and the hoe): a kind may ask for a wider and a taller cell for
# its per-frame tool sheets, and only for them: a lock's tools.json says "cell": [w, h] (absent = 48x64). The extra columns lie
# half on each side of her 48 (so her anchor and the mirror stay: x + (w - 48) / 2) and the extra rows at the BOTTOM (her anchor
# row stays). A kind's sheets take the largest cell its locks ask for; a lock's composed frames are its own cell's size, her
# body frame at its place in it. Read here (folder_cell) and nowhere else; the sheet's JSON carries it to index.json.
_CELLS = {}


def folder_cell(d):
    """a lock folder's own tool cell: its tools.json "cell" (absent = 48x64)"""
    if d not in _CELLS:
        _CELLS[d] = tuple(json.load(open(os.path.join(d, 'tools.json'))).get('cell', (FW, FH)))
    return _CELLS[d]


def tool_cell(rows, x0, y0, cell=(FW, FH)):
    """one tool part (rows of the tool's letters) at (x0, y0) of her 48x64 frame, in a cell (default her frame), in the locks'
    colours"""
    return C.render(C.compose([(C.part(rows), x0 + (cell[0] - FW) // 2, y0)], cell[0], cell[1]), TOOL_HEX)


def tool_parts_rgba(e, cell=(FW, FH)):
    """{part: RGBA of the cell's size, or None} of one lock frame entry (tools.json)"""
    x0, y0 = e['origin']
    sm = e.get('smear')
    return {'back': tool_cell(e['back'], x0, y0, cell) if e.get('back') else None,
            'front': tool_cell(e['front'], x0, y0, cell) if e.get('front') else None,
            'smear': tool_cell(sm[2], sm[0], sm[1], cell) if sm else None}


def in_cell(body, cell):
    """her 48x64 frame at its place in a tool cell"""
    if tuple(cell) == (FW, FH):
        return body
    out = np.zeros((cell[1], cell[0], 4), np.uint8)
    ex = (cell[0] - FW) // 2
    out[:FH, ex:ex + FW] = body
    return out


def in_cell_of(a, cell, kind):
    """a frame composed in a lock's own cell, at its place in its kind's (larger or equal) cell"""
    if tuple(cell) == tuple(kind):
        return a
    out = np.zeros((kind[1], kind[0], 4), np.uint8)
    ex = (kind[0] - cell[0]) // 2
    out[:cell[1], ex:ex + cell[0]] = a
    return out


def tool_compose(e, body, cell=(FW, FH)):
    """a lock frame composed in the game's order: a 'back' smear, the back part, the body, the front part, a 'top' smear"""
    P, z = tool_parts_rgba(e, cell), (e.get('smear') or [None] * 4)[3]
    body = in_cell(body, cell)
    out = np.zeros_like(body)
    for a in ([P['smear']] if z == 'back' else []) + [P['back'], body, P['front']] + ([P['smear']] if z == 'top' else []):
        if a is not None:
            o = a[..., 3] > 0
            out[o] = a[o]
    return out


def tool_lock_frames(b):
    """(tool, facing) -> [(frame entry, body PNG, composed PNG)] for each tool lock of body b, from the lock folders alone; every
    frame held: its parts in the pinned colours over its locked body, in the game's order, give its locked composed frame (0 px),
    its smear's z is 'top' or 'back', and every part lies inside the 48x64 cell"""
    out = {}
    for (tool, f), folder in sorted(TOOL_LOCKS.get(b, {}).items()):
        d = os.path.join(HERE, 'locked', folder)
        J = json.load(open(os.path.join(d, 'tools.json')))
        if J.get('tool') != tool or J.get('facing') != f or len(J.get('frames', [])) != 8:
            raise SystemExit('%s: tools.json is not the %s %s swing in 8 frames' % (folder, tool, f))
        fr = []
        for k, e in enumerate(J['frames']):
            bp = os.path.join(d, 'f_thrust_%s_%d.png' % (f, k))
            cp = os.path.join(d, 'f_thrust_%s_%s_%d.png' % (tool, f, k))
            sm = e.get('smear')
            if sm and sm[3] not in ('top', 'back'):
                raise SystemExit('%s frame %d: smear z %r' % (folder, k, sm[3]))
            if tool in WATER_TOOLS and (not e.get('front') or sm):
                raise SystemExit('%s frame %d: the water starts at its tip after the front part, so it needs a front part and no smear'
                                 % (folder, k))
            cell = folder_cell(d)
            ex = (cell[0] - FW) // 2
            for rows, x0, y0 in [(e[p], *e['origin']) for p in ('back', 'front') if e.get(p)] + ([(sm[2], sm[0], sm[1])] if sm else []):
                g = C.part(rows)
                if x0 < -ex or y0 < 0 or x0 + len(g[0]) > FW + ex or y0 + len(g) > cell[1]:
                    raise SystemExit('%s frame %d: a part outside the %dx%d cell' % (folder, k, cell[0], cell[1]))
            want = np.array(Image.open(cp).convert('RGBA'))
            got = tool_compose(e, rgba_png(bp), cell)
            if got.shape != want.shape:
                raise SystemExit('%s frame %d: its composed lock is %dx%d, its cell %dx%d' % (folder, k, want.shape[1], want.shape[0],
                                                                                         cell[0], cell[1]))
            n = int((got != want).any(axis=2).sum())
            if n:
                raise SystemExit('%s frame %d: its parts over its body are %d px from its composed lock' % (folder, k, n))
            fr.append((e, bp, cp))
        out[(tool, f)] = fr
    return out


def tool_install(b, keys, table, T=None):
    """the tool locks' bodies as installed: {tool group: {layer: {cell: chars}}} and {tool group: {frame name: (letters, cells)}}"""
    T = tool_lock_frames(b) if T is None else T
    frames = SM.frames(b) if T else {}
    lay, letters = {}, {}
    for (tool, f), fr in sorted(T.items()):
        t = '_' + tool
        for k, (e, bp, cp) in enumerate(fr):
            cell = (TOOL_ROW[f], k)
            name, ch, chars = lock_split(b, tool, f, k, bp, keys, table, frames)
            letters.setdefault(t, {})[name] = (ch, [cell])
            for L, c2 in chars.items():
                lay.setdefault(t, {}).setdefault(L, {})[cell] = c2
    return lay, letters


def lock_split(b, tool, f, k, bp, keys, table, frames):
    """a tool lock's body frame (its PNG: every pixel comes from it) split into the layers: (frame name, letters, {layer:
    chars}). The parts say only which layer a pixel goes to and the head table where the head key lies, so they must be the
    table the lock was drawn on: the tool's own table (thrust_<tool>_<F>_<k>) or the shared one (thrust_<F>_<k>), the one whose
    parts compose to the lock first; a table that places the head elsewhere (a lock drawn before its tool had a table, or
    one whose table is open for polish) fails the head table's check and the next is taken"""
    truth = letters_of(bp, b)
    cands = ([('thrust_%s_%s_%d' % (tool, f, k), SM.thrust_frame(b, f, k, tool))] if SM.tool_table(b, tool, f) else []) + \
        [('thrust_%s_%d' % (f, k), frames['thrust_%s_%d' % (f, k)])]
    cands.sort(key=lambda c: not (SM.chars_of(c[1]) == truth).all())
    why = []
    for name, parts in cands:
        try:
            ch, own = split_frame(b, name, parts, bp)
            assert (ch == truth).all(), name
            return name, ch, frame_layer_chars(b, name, ch, own, keys, table)
        except AssertionError as e:
            why.append('%s: %s' % (name, e))
    raise SystemExit('%s %s %d: its lock %s splits on no table (%s)' % (tool, f, k, os.path.relpath(bp, HERE), '; '.join(why)))


def tool_own_install(b, keys, table):
    """the swing tools' own thrust body tables, from the parts (the sample's write, not the install): {tool group: {layer:
    {cell: chars}}} and {tool group: {frame name: (letters, cells)}}"""
    lay, letters = {}, {}
    for name, t, f, k in tool_own_frames(b):
        cell = (TOOL_ROW[f], k)
        ch, own = split_frame(b, name, SM.thrust_frame(b, f, k, t[1:]), None)
        letters.setdefault(t, {})[name] = (ch, [cell])
        for L, c2 in frame_layer_chars(b, name, ch, own, keys, table).items():
            lay.setdefault(t, {}).setdefault(L, {})[cell] = c2
    return lay, letters


def tool_install_diff(b, tlay, tlet, verbose=False):
    """the tool locks' installed layers laid over each other in the game's order, against their body locks: px different"""
    bad = 0
    for t, F in sorted(tlet.items()):
        for name, (ch, cells) in sorted(F.items()):
            for cell in cells:
                out = np.full((FH, FW), '.', dtype='<U1')
                for L in sorted(tlay[t], key=lambda l: Z[l]):
                    c = tlay[t][L].get(cell)
                    if c is not None:
                        out[c != '.'] = c[c != '.']
                d = int((out != ch).sum())
                bad += d
                if verbose:
                    print('%s install %s: %-11s cell %s: %d px different from its body lock' % (b, t, name, cell, d))
    return bad


def bite_of(tool, e):
    """(the lock frame entry with the bite's letters taken out of its parts, the bite's rows, the part they came from) for a tool with
    a bite (BITE); (e, None, None) for a frame without one. A bite in the smear, or in both parts, is refused"""
    L = BITE.get(tool)
    if not L:
        return e, None, None
    has = lambda rows: rows and any(ch in L for r in C.part(rows) for ch in r)
    if e.get('smear') and has(e['smear'][2]):
        raise SystemExit('%s: a bite letter in a smear (the bite goes with the back or the front part)' % tool)
    out, bite, z = dict(e), None, None
    for p in ('back', 'front'):
        if has(e.get(p)):
            if bite is not None:
                raise SystemExit('%s: bite letters in both parts of a frame' % tool)
            g = C.part(e[p])
            out[p] = [''.join('.' if ch in L else ch for ch in r) for r in g]
            bite, z = [''.join(ch if ch in L else '.' for ch in r) for r in g], p
    return out, bite, z


def tool_part_names(tool):
    """a tool's per-frame parts: back, front, smear, and the bite where the tool has one (BITE)"""
    return TOOL_PARTS + (('bite',) if tool in BITE else ())


def tool_sheets(T):
    """the per-frame tool sheets of the tool locks: {(kind, part): [RGBA rows 12-15, {row: frames}, {row: [z per frame]} or None]}
    and the tips {tool group: {row: [[x, y] per frame]}}. The bite (BITE) is taken out of its part into its own sheet, its z the part
    it goes with"""
    out, tips, kc = {}, {}, {}
    for (tool, f), fr in T.items():         # a kind's own cell: the largest its locks ask for (default 48x64)
        c, k0 = folder_cell(os.path.dirname(fr[0][1])), kc.get(tool, (FW, FH))
        kc[tool] = (max(k0[0], c[0]), max(k0[1], c[1]))
    for (tool, f), fr in sorted(T.items()):
        r = TOOL_ROW[f]
        cell = kc[tool]                     # its sheets are 9 x 4 of them
        cw, chh = cell
        for k, (e, bp, cp) in enumerate(fr):
            e2, bite, bz = bite_of(tool, e)
            P = tool_parts_rgba(e2, cell)
            P['bite'] = tool_cell(bite, *e['origin'], cell) if bite else None
            for part in tool_part_names(tool):
                S = out.setdefault((tool, part), [np.zeros((4 * chh, COLS * cw, 4), np.uint8), {}, {} if part in ('smear', 'bite') else None])
                S[1][r] = S[1].get(r, 0) | 1 << k
                if part == 'smear':
                    S[2].setdefault(r, [None] * 8)[k] = e['smear'][3] if e.get('smear') else None
                if part == 'bite':
                    S[2].setdefault(r, [None] * 8)[k] = bz
                if P[part] is not None:
                    S[0][(r - 12) * chh:(r - 11) * chh, k * cw:(k + 1) * cw] = P[part]
            tips.setdefault('_' + tool, {}).setdefault(r, [None] * 8)[k] = list(e['tip'])
    return out, tips


def tool_sheet_names(b, T):
    return ['pl_tool_%s_%s_%s' % (tool, part, b) for tool in sorted({t for t, _ in T}) for part in tool_part_names(tool)]


def bite_targets():
    """the stump sprites the bite fits: BITE_ON and every stump sprite (spr/lpc/objects.json) the same in size, anchor and the place
    of every pixel (its PNG's alpha), sorted"""
    O = json.load(open(os.path.join(ROOT, 'spr', 'lpc', 'objects.json')))
    geo = lambda n: (O[n].get('fw'), O[n].get('fh'), O[n].get('ax'), O[n].get('ay'))
    mask = lambda n: np.array(Image.open(os.path.join(ROOT, O[n]['src'])).convert('RGBA'))[..., 3] > 0
    ref, rm = geo(BITE_ON), mask(BITE_ON)
    return sorted(n for n in O if n.startswith('stump') and geo(n) == ref and mask(n).shape == rm.shape and (mask(n) == rm).all())


def tool_staging(T, tool):
    """(the axe S and N) where the tool's locked swings were drawn to stand, for body_<b>.json "tools": "target" (per row, the target's
    anchor from hers, px), "over" (per row, the frames drawn over the target) and "bite" (the stump sprites the bite fits); {} for a
    tool with none"""
    out = {}
    for (t, f) in sorted(T):
        if t == tool and (t, f) in TOOL_TARGET:
            out.setdefault('target', {})[str(TOOL_ROW[f])] = list(TOOL_TARGET[(t, f)])
            if (t, f) in TOOL_OVER:
                out.setdefault('over', {})[str(TOOL_ROW[f])] = list(TOOL_OVER[(t, f)])
    if out and tool in BITE:
        out['bite'] = bite_targets()
    # (the can S and N) a row's own water, from its lock's tools.json: "stream" [dx, dy] (dy null: the row the game aims at)
    # and "water" {frame: 'first' | 'full' | 'last'}, given per row with a phase or null for each of the 8 frames
    for (t, f), fr in sorted(T.items()):
        if t == tool:
            J = json.load(open(os.path.join(os.path.dirname(fr[0][1]), 'tools.json')))
            if J.get('stream'):
                out.setdefault('stream', {})[str(TOOL_ROW[f])] = list(J['stream'])
                out.setdefault('water', {})[str(TOOL_ROW[f])] = [J.get('water', {}).get(str(k)) for k in range(8)]
    return out


def lock_png(f, name):
    """her lock PNG for a frame: idle frame 0 and walk S/E at their lock rounds, the blink (idle frame 3; facing N
    frame 3 is frame 0; all that faces N relocked for the bob from behind, her_bob_N_r1), walk N/W at round 6, the run (all four facings) at round 6, slash E and W at round 3, slash S
    and N (stand-ins) at round 1"""
    L = os.path.join(HERE, 'locked')
    if name == 'idle_N_3':
        return os.path.join(L, 'her_r22_idle_N.png')
    if name.startswith('idle') and name.endswith('_3'):
        return os.path.join(L, 'her_blink_r4h' if f == 'E' else 'her_blink_r2', 'f_%s.png' % name)
    if name.startswith('idle'):
        return os.path.join(L, 'her_r4h_idle_E.png' if f == 'E' else 'her_%s_idle_%s.png' % ('r22' if f == 'N' else 'r21', f))
    if name.startswith('run'):
        return os.path.join(L, 'run_%s_%s' % (f, 'r8' if f == 'N' else 'r7'), 'f_%s.png' % name)
    if name.startswith('slash'):
        return os.path.join(L, 'slash_%s_r%d' % (f, 3 if f in 'EW' else 1), 'f_%s.png' % name)
    return os.path.join(L, {'E': 'walk_E_r8', 'S': 'walk_S_r21', 'N': 'walk_N_r7', 'W': 'walk_W_r8'}[f], 'f_%s.png' % name)


def locks(b):
    """[(frame name, lock PNG, opened regions or None)]: every frame that has a lock"""
    if b != 'f':
        return []
    names = ['idle_' + f for f in 'SWNE'] + ['walk_%s_%d' % (f, k) for k in range(1, 9) for f in 'SE'] + \
        ['idle_%s_3' % f for f in 'SWNE'] + ['walk_%s_%d' % (f, k) for k in range(1, 9) for f in 'NW'] + \
        ['run_%s_%d' % (f, k) for k in range(1, 9) for f in 'SEWN'] + \
        ['slash_%s_%d' % (f, k) for k in range(6) for f in 'EW'] + \
        ['slash_%s_%d' % (f, k) for k in range(6) for f in 'SN']
    return [(n, lock_png(n.split('_')[1], n), POLISH.get((b, n))) for n in names]


# ---- the install (spr/sh, P1_ROLLOUT §4.2 and §4.5). INSTALL: the game gets only the frames that passed, and every one of
# them is a lock (locks() names them all: her idles at rest and the blink, the walk, the run, slash E and W, and the
# stand-ins slash S and N). A clip row
# takes the reset art only when every frame of it is installed (src/sh1.js, the complete-row rule), so the idle's breath
# (frames 1-2, not passed) is installed as her locked frame 0 held, an exact copy of it in every layer: a still idle with
# the blink, the passed frame held and no new art under the bar. The thrust, the hurt and the sit stay out
# (their rows are today's, whole), and so does all of his
HOLD = {'idle_' + f: [(IDLE_ROW[f], 1), (IDLE_ROW[f], 2)] for f in 'SWNE'}
ROW_CLIP = {r: (c, f) for c, R in (('walk', WALK_ROW), ('run', RUN_ROW), ('idle', IDLE_ROW), *B3A_ROW.items())
            for f, r in R.items()}     # sheet row -> (clip, facing)


def install_cells(b):
    """frame name -> the cells it is installed at: every locked frame at its own cells (idle frame 0 at idle col 0 and walk
    col 0), idle frame 0 also over the breath's cells 1-2 (HOLD)"""
    specs = {n: c for n, c, _ in frame_specs(b)}
    out = {}
    for n, png, opened in locks(b):
        if opened:
            raise SystemExit('%s is open for lock polish (POLISH): the parts no longer draw its lock; close it before '
                             'installing' % n)
        out[n] = list(specs[n]) + HOLD.get(n, [])
    return out


def install_only(b, lay, letters):
    """build()'s layers and letters cut to the installed cells, each held cell a copy of its frame's own drawing in every
    layer"""
    cells = install_cells(b)
    keep = {c for cs in cells.values() for c in cs}
    out = {}
    for L, d in lay.items():
        o = {c: v for c, v in d.items() if c in keep}
        for n in cells:
            for c in HOLD.get(n, []):
                o[c] = d[letters[n][1][0]].copy()
        out[L] = o
    return out, {n: (letters[n][0], cs) for n, cs in cells.items()}


def compose_owned(layers):
    """the sample's paste (core.paste), keeping which part each pixel came from"""
    ch = np.full((FH, FW), '.', dtype='<U1')
    own = np.full((FH, FW), -1, dtype=int)
    for idx, (rows, x0, y0) in enumerate(layers):
        for j, r in enumerate(rows):
            y = y0 + j
            if not 0 <= y < FH:
                continue
            for i, c in enumerate(r):
                x = x0 + i
                if c == '.' or not 0 <= x < FW:
                    continue
                if c == ',':
                    ch[y, x], own[y, x] = '.', -1
                else:
                    ch[y, x], own[y, x] = c, idx
    return ch, own


_USED = {}


def used_letters(b):
    """the letters body b's own drawing uses. Its whole drawing is built for this, so once a run is enough"""
    if b not in _USED:
        _USED[b] = set().union(*(np.unique(v) for v in SM.build(b).values())) - {'.'}
    return _USED[b]


def letters_of(png, b):
    """a locked PNG back to letters (her palette has one letter per colour among the letters she uses)"""
    a = np.array(Image.open(png).convert('RGBA'))
    inv = {}
    used = used_letters(b)
    for ch, hx in C.PAL[b].items():
        if ch in used:
            assert C.hexrgb(hx) not in inv or inv[C.hexrgb(hx)] == ch, ('two letters share a colour', ch, inv.get(C.hexrgb(hx)))
            inv[C.hexrgb(hx)] = ch
    out = np.full((FH, FW), '.', dtype='<U1')
    assert a.shape == (FH, FW, 4), (png, a.shape)
    assert set(np.unique(a[..., 3])) <= {0, 255}, ('soft alpha in a locked frame', png)
    for y, x in zip(*np.nonzero(a[..., 3])):
        c = tuple(int(v) for v in a[y, x, :3])
        if c not in inv:
            raise KeyError('%s: colour %s at %d,%d is no letter of the palette' % (png, c, x, y))
        out[y, x] = inv[c]
    return out


def fill_owner(ch, own):
    """pixels whose part is unknown (a locked frame that differs from today's grids) take the nearest known part's"""
    from collections import deque
    own = own.copy()
    unk = [(y, x) for y, x in zip(*np.nonzero(ch != '.')) if own[y, x] < 0]
    if not unk:
        return own
    q = deque((y, x) for y, x in zip(*np.nonzero(own >= 0)))
    seen = own.copy()
    while q:
        y, x = q.popleft()
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                yy, xx = y + dy, x + dx
                if 0 <= yy < FH and 0 <= xx < FW and seen[yy, xx] < 0 and ch[yy, xx] != '.':
                    seen[yy, xx] = seen[y, x]
                    q.append((yy, xx))
    for y, x in unk:
        own[y, x] = seen[y, x]
    return own


def assign(ch, own, b, part_layer=None):
    """every opaque pixel -> its layer. A letter names its layer; an outline pixel takes the layer of the nearest
    non-outline pixel typed in the same part (8-neighbour steps inside the part), ties to the one drawn higher"""
    LL = letter_layer(b)
    lay = np.full((FH, FW), '', dtype='<U8')
    for y, x in zip(*np.nonzero(ch != '.')):
        c = ch[y, x]
        if c == 'o':
            continue
        cands = LL.get(c)
        if not cands:
            raise KeyError('letter %r (%d,%d) belongs to no layer of body %s' % (c, x, y, b))
        if len(cands) > 1:     # a shared letter (his 'k': the hat band or the belt): the part's own layer
            pl = part_layer.get(own[y, x]) if part_layer else None
            if pl not in cands:
                pl = shared(b, c, ch, y, x, cands)
            if pl not in cands:
                raise KeyError('letter %r (%d,%d) could be %s; its part names none' % (c, x, y, sorted(cands)))
            lay[y, x] = pl
        else:
            lay[y, x] = next(iter(cands))
    for y, x in zip(*np.nonzero(ch == 'o')):
        lay[y, x] = outline_layer(ch, own, lay, y, x)
    return lay


def shared(b, c, ch, y, x, cands):
    """a letter two layers share, in a part that is neither's own (his torso part carries the neckerchief's band at the
    collar and the belt's buckle, both in the gold accent): beside the buckle's brass (K, J) or the belt's leather (k) it
    is the belt's, else the neckwear's"""
    if 'bottom' in cands and 'neck' in cands:
        near = {ch[y + dy, x + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if 0 <= y + dy < FH and 0 <= x + dx < FW}
        return 'bottom' if near & set('KJk') else 'neck'
    if 'bottom' in cands and 'hat' in cands:
        return 'bottom'
    return None


def outline_layer(ch, own, lay, y0, x0):
    k = own[y0, x0]
    for same in (True, False):
        frontier, seen, d = [(y0, x0)], {(y0, x0)}, 0
        while frontier and d < 12:
            d += 1
            nxt, hits = [], []
            for y, x in frontier:
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        yy, xx = y + dy, x + dx
                        if (yy, xx) in seen or not (0 <= yy < FH and 0 <= xx < FW) or ch[yy, xx] == '.':
                            continue
                        if same and own[yy, xx] != k:
                            continue
                        seen.add((yy, xx))
                        if ch[yy, xx] == 'o':
                            nxt.append((yy, xx))
                        else:
                            hits.append(lay[yy, xx])
            if hits:
                cnt = {}
                for h in hits:
                    cnt[h] = cnt.get(h, 0) + 1
                best = max(cnt.values())
                return max((h for h in cnt if cnt[h] == best), key=lambda h: Z[h])
            frontier = nxt
    raise ValueError('outline at %d,%d touches no drawn pixel' % (x0, y0))


# ---- the head table: which head key each frame wears, and where
def head_key_parts(b):
    """key -> {item: (rows, x0, y0)}: each head item's part for each head key, at its own place (the frame's offsets come
    from the table). Her hair is in her head part; his hair is in his head part and his hat and neckerchief are parts"""
    m = SM.BODIES[b]
    out = {}
    for f in 'SENW':
        for lag in (0, 1, 'br', 'br1', 'up', 'up2'):
            if lag == 1 and f in 'NW' and not getattr(m, 'LEGS_' + f, None):
                continue                              # walk N and W not drawn for this body yet: their keys come with them
            if lag in ('br', 'br1', 'up', 'up2') and not getattr(m, 'HEM_%s_%s' % (f, lag.upper()), None):
                continue                              # the breath's hair tips (idle frames 2 and 1), the tips flung up
                                                      # (P1 B3a; 'up2' 2 rows, the hurt's knock, B3b round 2), where the
                                                      # body has them
            key = f + {0: '', 1: '_lag', 'br': '_br', 'br1': '_br1', 'up': '_up', 'up2': '_up2'}[lag]
            x0, y0, rows = SM.head_rows(m, f, 1, lag.upper()) if lag in ('br', 'br1', 'up', 'up2') else SM.head_rows(m, f, lag)
            d = {'head': (rows, x0, y0)}
            hat = getattr(m, 'HAT_' + f, None)
            if hat:
                g = getattr(m, 'HAT_%s_LAG' % f, hat) if lag else hat
                d['hat'] = (C.part(g[2]), g[0], g[1])
            if f == 'S':
                g = getattr(m, 'NECK_S_LAG' if lag else 'NECK_S', None)
                if g:
                    d['neck'] = (C.part(g[2]), g[0], g[1])
            out[key] = d
    return out


def head_table(b):
    """frame name -> (key, dx, dy): the head key and its offset from the key's own place, per clip, facing and frame
    (sample.py's walk_S / walk_E / idle: the bob, the shoulders' sway, the lag frames)"""
    t = {}
    for f in 'SWNE':
        t['idle_' + f] = (f, 0, 0)
    for k in range(8):
        t['walk_S_%d' % (k + 1)] = ('S_lag' if SM.HEM_LAG[k] else 'S', G.SWAY_S[k], G.BOB[k])
        t['walk_E_%d' % (k + 1)] = ('E_lag' if SM.HEM_LAG_E[k] else 'E', 0, G.BOB[k])
    # P1 B1 and B2 (sample.idle_more, walk_N, walk_W): round 3, the breath's head holds frame 0's place (the face still);
    # on frame 2 its hair tips are a row lower (the _br key); the blink's head is at rest; walk N sways as walk S
    # mirrored, walk W bobs as walk E
    for name in SM.frames_b1b2(b):
        clip, f, k = name.split('_')
        k = int(k)
        if clip == 'idle':
            kind = {1: 'BR1', 2: 'BR'}.get(k)
            br = kind and getattr(SM.BODIES[b], 'HEM_%s_%s' % (f, kind), None)
            t[name] = (f + '_' + kind.lower() if br else f, 0, 0)
        elif f == 'N':
            t[name] = ('N_lag' if SM.HEM_LAG[k - 1] else 'N', SM.SWAY_N[k - 1], G.BOB[k - 1])
        else:
            t[name] = ('W_lag' if SM.HEM_LAG_E[k - 1] else 'W', 0, G.BOB[k - 1])
    # P1 B2, the run: the head at rest or its lag key, moved by the run's lean (side on) or sway (S, N) and its bob
    for name in SM.frames_run(b):
        clip, f, k = name.split('_')
        lag, dx, dy = SM.run_head(f, int(k) - 1)
        t[name] = (f + '_lag' if lag else f, dx, dy)
    # P1 B3a: the thrust and slash heads, at rest, trailing (lag) or flung up, moved by the frame's drop and lean
    m = SM.BODIES[b]
    for name in SM.frames_b3a(b):
        clip, f, k = name.split('_')
        kind, dx, dy = SM.b3a_head(m, f, getattr(m, '%s_%s' % (clip.upper(), f))[int(k)])
        t[name] = (f + ('_' + kind if kind else ''), dx, dy)
    # P1 B4: a swing tool's own thrust body table (grids_<b>.THRUST_<TOOL>_<F>) places its head itself: thrust_<tool>_<F>_<k>;
    # the can's own table too (TABLE_TOOLS), for the split of its locks
    for name, tg, f, k in tool_own_frames(b, TABLE_TOOLS):
        kind, dx, dy = SM.b3a_head(m, f, SM.tool_table(b, tg[1:], f)[k])
        t[name] = (f + ('_' + kind if kind else ''), dx, dy)
    return t


def tool_own_frames(b, tools=SWING_TOOLS):
    """P1 B4: the swing tools' own thrust body frames, [(name, tool group, facing, k)] named thrust_<tool>_<F>_<k>, for each
    facing whose body types a table of its own for that tool (grids_<b>.THRUST_<TOOL>_<F>, sample.thrust_frame); every other
    facing swings on the shared THRUST_<F>. tools: the tool groups to take (the head table takes TABLE_TOOLS, the can too)"""
    return [('thrust_%s_%s_%d' % (t[1:], f, k), t, f, k) for t in tools for f in 'SWNE'
            if SM.tool_table(b, t[1:], f) for k in range(8)]


def facing_of(name):
    """a frame name's facing (idle_S, walk_E_3, thrust_pick_W_5)"""
    return next(p for p in name.split('_')[1:] if p in ('S', 'W', 'N', 'E'))


def key_drawing(b, parts):
    """one head key's items as one drawing each: item -> (chars, layer-of-pixel) in frame space at the key's own place.
    The head part splits into the base (face, neck) and the hair; a hat or neckerchief part is its own item"""
    out = {}
    names = list(parts)
    for item in HEAD_ITEMS:
        if item not in LAYERS[b]:
            continue
        # the item's own part only (a hat's pixels from the hat part, the hair from the head part)
        src = {'hair': 'head', 'hat': 'hat', 'neck': 'neck'}[item]
        if src not in names:
            continue
        # each item part on its own, so pixels another part covers stay in the key (the whole drawing)
        rows, x0, y0 = parts[src]
        c1, o1 = compose_owned([(rows, x0, y0)])
        l1 = assign(c1, o1, b, {0: src if src in ('hat', 'neck') else None})
        mask = l1 == item
        out[item] = (np.where(mask, c1, '.'), mask)
    return out


# ---- the split of one frame
def split_frame(b, name, layers, truth):
    """-> (letters, layer per pixel) of the frame, checked against the truth PNG (her locked frames)"""
    ch, own = compose_owned(layers)
    exp = SM.chars_of(layers)
    assert (ch == exp).all(), name
    if truth is not None:
        t = letters_of(truth, b)
        diff = t != ch
        own = np.where(diff & (t != '.') & (ch == '.'), -1, own)
        ch = t
        own = fill_owner(ch, own)
    # a part's layer where the letters alone cannot say ('k' on him: the hat band in the hat part)
    m = SM.BODIES[b]
    part_layer = {}
    for i, (rows, x0, y0) in enumerate(layers):
        for nm in ('HAT_S', 'HAT_E', 'HAT_N', 'HAT_W', 'HAT_S_LAG', 'HAT_E_LAG'):
            g = getattr(m, nm, None)
            if g is not None and rows == C.part(g[2]):
                part_layer[i] = 'hat'
        for nm in ('NECK_S', 'NECK_S_LAG'):
            g = getattr(m, nm, None)
            if g is not None and rows == C.part(g[2]):
                part_layer[i] = 'neck'
        part_layer.setdefault(i, None)
    return ch, assign(ch, own, b, part_layer)


def build(b):
    """-> {layer: {(row, col): (chars, mask)}}, the head table, and the frames' letters (for the checks)"""
    frames = SM.frames(b)
    keys = {k: key_drawing(b, p) for k, p in head_key_parts(b).items()}
    table = head_table(b)
    out = {lay: {} for lay in LAYERS[b]}
    letters = {}
    for name, cells, truth in frame_specs(b):
        ch, lay = split_frame(b, name, frames[name], truth)
        letters[name] = (ch, cells)
        for L, c2 in frame_layer_chars(b, name, ch, lay, keys, table).items():
            for c in cells:
                out[L][c] = c2
    return out, table, keys, letters


def frame_layer_chars(b, name, ch, lay, keys, table):
    """{layer: chars} of one split frame: each layer's own pixels; a head item drawn from its head key, placed by the table"""
    key, dx, dy = table[name]
    out = {}
    for L in LAYERS[b]:
        if L in HEAD_ITEMS and L in keys[key]:
            kc, km = keys[key][L]
            c2 = np.full((FH, FW), '.', dtype='<U1')
            ys, xs = np.nonzero(km)
            for y, x in zip(ys, xs):
                yy, xx = y + dy, x + dx
                if 0 <= yy < FH and 0 <= xx < FW:
                    c2[yy, xx] = kc[y, x]
            # pre-occlusion: the key keeps its pixels where this frame shows it or a higher layer covers it, and leaves out
            # the ones a lower layer shows over it in this frame (his chin over the neckerchief's knot)
            mine = lay == L
            above = np.vectorize(lambda l: bool(l) and Z[l] > Z[L])(lay)
            c2 = np.where(mine | above, c2, '.')
            # the table's drawing gives exactly the pixels the split gives this layer
            assert (c2[mine] == ch[mine]).all() and (c2 != '.')[mine].all(), (b, name, L, 'head table != frame')
            out[L] = c2
        else:
            out[L] = np.where(lay == L, ch, '.')
    return out


# ---- the sheets
def keys_json(b, L):
    sheet, slots, extra = LAYERS[b][L]
    P = C.PAL[b]
    k = {}
    for sk, (look, kind, steps) in slots.items():
        if not all(ch in P for ch in steps):
            continue                                  # a slot this body's palette has no letters for (yet)
        k[sk] = {'look': look, 'kind': kind, 'first': first_pick(b, look),
                 'steps': [[P[ch], st] for ch, st in sorted(steps.items(), key=lambda t: (t[1], t[0]))]}
    o = {'keys': k, 'outline': C.OUTLINE, 'fixed': sorted({P[ch] for ch in extra.get('fixed', '')})}
    if extra.get('derive'):
        o['derive'] = [[P[ch], sk, st, C.ramp(rr[0], rr[1])[rr[2]], t] for ch, (sk, st, rr, t) in extra['derive'].items()]
    return o


def rgba_of(chars, b):
    return C.render(chars, C.PAL[b])


def write(outdir, b, install=False):
    if install and not locks(b):
        print('%s: no locked frame, nothing to install' % b)
        return []
    os.makedirs(outdir, exist_ok=True)
    lay, table, keys, letters = build(b)
    if install:
        lay, letters = install_only(b, lay, letters)
    # P1 B4: the tool locks, from their folders alone (the body into the tool's own sheets, the tool into its per-frame sheets)
    T = tool_lock_frames(b)
    tlay, tlet = tool_install(b, keys, table, T)
    bad = tool_install_diff(b, tlay, tlet)
    if bad:
        raise SystemExit('%s: the tool locks\' layers give %d px different from their body locks' % (b, bad))
    if not install:
        # the sample's write: each swing tool's rows 12-15 are the shared thrust rows, then its own table's frames where its
        # body types one (sample.thrust_frame), then its locks' frames, but a lock frame open for polish (TOOL_POLISH) shows
        # its table's working version, as frame_specs() does for an opened body lock
        for (tool, f), fr in T.items():
            t = '_' + tool
            for k in range(len(fr)):
                if (b, tool, f, k) in TOOL_POLISH:
                    cell = (TOOL_ROW[f], k)
                    for L in tlay.get(t, {}):
                        tlay[t][L].pop(cell, None)
                    tlet[t] = {n: v for n, v in tlet.get(t, {}).items() if cell not in v[1]}
        olay, olet = tool_own_install(b, keys, table)
        for t, LL in olay.items():
            for L, cells in LL.items():
                for cell, c2 in cells.items():
                    tlay.setdefault(t, {}).setdefault(L, {}).setdefault(cell, c2)
        for t, F in olet.items():
            tlet[t] = dict(F, **tlet.get(t, {}))
    names = []
    for L, cells in lay.items():
        sheet = LAYERS[b][L][0]
        full = np.zeros((ROWS * FH, COLS * FW, 4), np.uint8)
        for (r, c), chars in cells.items():
            full[r * FH:(r + 1) * FH, c * FW:(c + 1) * FW] = rgba_of(chars, b)
        kj = keys_json(b, L)
        # the frames this sheet draws (a frame the layer shows nothing of, all of it covered, is still drawn: the
        # loader's fallback goes by these, not by its pixels)
        fr = {}
        for (r, c) in cells:
            fr[str(r)] = fr.get(str(r), 0) | 1 << c
        n = '%s_%s' % (sheet, b)
        Image.fromarray(full, 'RGBA').save(os.path.join(outdir, n + '.png'), optimize=True)
        json.dump(dict(kj, frames=fr), open(os.path.join(outdir, n + '.json'), 'w'), separators=(',', ':'), sort_keys=True)
        names.append(n)
        # the five tool sheets: rows 12-15. P1 B3a: the swing tools (SWING_TOOLS) take the thrust rows' body (the tools
        # themselves are B4's); the can and the rod keep their rows empty, so the loader falls back to today's there.
        # P1 B4: a tool lock's body frames go into its own tool's sheet at their cells (the install: only those; the rest of
        # rows 12-15 empty, today's)
        for t in TOOLS[1:]:
            tn = '%s%s_%s' % (sheet, t, b)
            ts = full[12 * FH:16 * FH].copy()
            tfr = {k: v for k, v in fr.items() if 12 <= int(k) < 16}
            if install or t not in SWING_TOOLS:
                ts[:] = 0
                tfr = {}
            for (r, c), chars in tlay.get(t, {}).get(L, {}).items():
                ts[(r - 12) * FH:(r - 11) * FH, c * FW:(c + 1) * FW] = rgba_of(chars, b)
                tfr[str(r)] = tfr.get(str(r), 0) | 1 << c
            Image.fromarray(ts, 'RGBA').save(os.path.join(outdir, tn + '.png'), optimize=True)
            json.dump(dict(kj, rows=[12, 16], frames=tfr), open(os.path.join(outdir, tn + '.json'), 'w'), separators=(',', ':'), sort_keys=True)
            names.append(tn)
    # P1 B4: the per-frame tool sheets (back, front, smear), each with its keys, outline, fixed colours and (the smear) z per frame
    sheets, tips = tool_sheets(T)
    for (tool, part), (a, fr, z) in sorted(sheets.items()):
        n = 'pl_tool_%s_%s_%s' % (tool, part, b)
        Image.fromarray(a, 'RGBA').save(os.path.join(outdir, n + '.png'), optimize=True)
        js = {'rows': [12, 16], 'frames': {str(r): m for r, m in sorted(fr.items())}, 'tool': tool, 'part': part,
              'keys': TOOL_KEYS, 'outline': C.OUTLINE, 'fixed': tool_fixed(T, tool)}
        if (a.shape[1] // COLS, a.shape[0] // 4) != (FW, FH):
            js['cell'] = [a.shape[1] // COLS, a.shape[0] // 4]      # the kind's own cell (absent = 48x64): src/sh1.js reads it
        if tool in SHAFT_TOOLS:
            js['shaft'] = [TOOL_SHAFT[ch] for ch in SHAFT_ORDER]     # (the rod: recoloured by its level, src/sh1.js shToolCv)
        if z is not None:
            js['z'] = {str(r): v for r, v in sorted(z.items())}
        json.dump(js, open(os.path.join(outdir, n + '.json'), 'w'), separators=(',', ':'), sort_keys=True)
        names.append(n)
    tools = {t: {'letters': tlet[t], 'tip': tips.get(t, {}), 'staging': tool_staging(T, t[1:])} for t in tlet}
    json.dump(body_json(b, letters, table, tools), open(os.path.join(outdir, 'body_%s.json' % b), 'w'), separators=(',', ':'))
    if install and b == 'f':
        # P1 B5 in motion: her garments' sheets, and her own costume's pieces made whole under them (garment_motion.py; her
        # locked frames stay 0 px)
        import garment_motion
        names += garment_motion.overlay(outdir)
        # P1 B6: her hairstyles' sheets, and her bald head at a head key of its own (hair_install.py; her locked frames stay 0 px)
        import hair_install
        names += hair_install.overlay(outdir)
        # her hoe, can, axe, pick and rod (farm_her.py: his swings and tool models in her hands), over the locked frames of before
        import farm_her
        names = [n for n in names if n != 'pl_tool_axe_bite_f']
        names += [n for n in farm_her.overlay(outdir) if n not in names]
        # what she takes up, in every garment (rows 16-19: act_her.py, decision 219), and what both wear on their heads: the hats that passed, glasses,
        # scarf, hoops, bow, eyepatch (head_lay.py)
        import act_her
        act_her.overlay(outdir)
        # her side view (sideher.py, decision 220): face, chest, waist, back, the arm at rest, on all her sheets at once
        import sideher
        sideher.overlay(outdir)
        import head_lay
        names += [n for n in head_lay.overlay(outdir) if n not in names]
    return names


# ---- per-body data (P1_ROLLOUT §4.2): what today lives in farmer*.json and the code, for this body's frames
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))


def body_json(b, letters, table, tools=None):
    """the face anchors in WD_ANC's form ([cx, hy, flags, torso top] per row and column) for the frames this body has
    art for, found from the eye letters (cx the column left of the eyes' middle, hy the eyes' top row, as today's anchors
    sit on today's base); the head top per frame (holdDraw); the HUD crop box around idle S frame 0's face. Frames
    without art keep today's (the loader reads today's where this has none). P1 B4: "tools", per tool group drawn per
    frame ({group: {'letters', 'tip'}}): that group's own anchors and head tops for its rows 12-15 (as WD_ANC keeps 4 rows
    a tool), and each frame's tip [x, y] in frame px (hitFx's chips; the water and the line later); the axe's also where its S and N
    swings were drawn to stand (tool_staging(): target, over, bite)"""
    farmer = json.load(open(os.path.join(ROOT, 'spr', 'lpc', 'farmer.json')))
    anc, top = anchors_of(b, letters, table)
    ch = letters['idle_S'][0]
    ys, xs = np.nonzero(np.isin(ch, list('wgij')))
    cx, ey = (int(xs.min()) + int(xs.max())) // 2, int(ys.min())
    # the sample's costume as a look (P1_ROLLOUT §5.6: the default look under the flag), every slot at its first pick
    it, col = {}, {}
    for L, (sheet, slots, _) in LAYERS[b].items():
        if L != 'base':
            it[{'neck': 'neck'}.get(L, L)] = sheet.split('_', 2)[2]
        for look, kind, steps in slots.values():
            if all(ch in C.PAL[b] for ch in steps):
                col[look] = first_pick(b, look)
    out = {'v': 1, 'body': b, 'anc': anc, 'headTop': top, 'hud': [cx - 13, ey - 9, 28, 24],
           'hands': farmer['hands'], 'look': {'v': 1, 'it': it, 'pat': {}, 'c': col},
           'note': 'anc/headTop: only the frames this body has art for; the rest are today\'s'}
    if tools:
        out['tools'] = {}
        for t, d in sorted(tools.items()):
            ta, tt = anchors_of(b, d['letters'], table)
            out['tools'][t] = dict({'anc': ta, 'headTop': tt, 'tip': {str(r): v for r, v in sorted(d['tip'].items())}},
                                   **d.get('staging', {}))     # (the axe: its target, over and bite, tool_staging())
    return out


def anchors_of(b, letters, table):
    """{row: {col: anchor}} and {row: {col: head top}} of frames {name: (letters, cells)}"""
    anc, top = {}, {}
    for name, (ch, cells) in letters.items():
        f = facing_of(name)
        eyes = np.isin(ch, list('wgij'))
        ys, xs = np.nonzero(eyes)
        tors = np.nonzero(np.isin(ch, list('QRTUlmnq')).any(1))[0]
        tt = int(tors.min()) if len(tors) else 39
        if not len(ys) and f != 'N':
            # the blink, a wince (eyes shut, no eye letters): the eyes of the head part at rest, moved by the head
            # table's offset for this frame (the idle's blink: 0, 0; a sit or hurt frame: the body's drop)
            key, dx, dy = table[name]
            hx, hy, hr = SM.head_rows(SM.BODIES[b], f, 0)
            hy_, hx_ = np.nonzero(np.isin(np.array([list(r) for r in hr]), list('wgij')))
            ys, xs = hy_ + hy + dy, hx_ + hx + dx
        if f == 'N' or not len(ys):
            a = [23, 30, 2, tt]
        else:
            # today's base: facing S cx is the column left of the eyes' middle (eyes x19-28, cx 23); side on it is the
            # head's axis 4 px behind the eye (eye x27, cx 23); hy is the lid row over the eyes (eyes from y31, hy 30)
            if f == 'S':
                cx = (int(xs.min()) + int(xs.max())) // 2
            else:
                cx = int(xs.min()) - 4 if f == 'E' else int(xs.max()) + 4
            a = [cx, int(ys.min()) - 1, 0, tt]
        op = np.nonzero((ch != '.').any(1))[0]
        for r, c in cells:
            anc.setdefault(str(r), {})[str(c)] = a
            top.setdefault(str(r), {})[str(c)] = int(op.min())
    return anc, top


# ---- the check: the layers, laid over each other in the game's order, give every frame
def check(b):
    lay, table, keys, letters = build(b)
    bad = 0
    # a locked frame (her 24 locked cells, her blink) must also come out of the parts as it was locked: the sample's own
    # composition against the lock's PNG (the split below takes the lock's pixels, so it alone would not see a change)
    comp = SM.build(b)
    for name, truth, opened in locks(b):
        dm = letters_of(truth, b) != comp[name]
        if opened:
            inside = np.zeros_like(dm)
            for o in opened:
                x0, y0, x1, y1 = POLISH_BOX[o]
                inside[y0:y1, x0:x1] = True
            out_ = int((dm & ~inside).sum())
            if out_:
                bad += 1
            print('%s %-9s composed against its lock %s: %d px different outside the opened %s, %d inside (lock polish)' %
                  (b, name, os.path.relpath(truth, HERE), out_, '+'.join(opened), int((dm & inside).sum())))
            continue
        d = int(dm.sum())
        if d:
            bad += 1
        print('%s %-9s composed against its lock %s: %d px different' % (b, name, os.path.relpath(truth, HERE), d))
    # P1 B4: the tool locks (TOOL_LOCKS: the axe swing E and W), held with their tools' data
    bad += check_tool_locks(b)
    for name, (ch, cells) in letters.items():
        for cell in cells:
            out = np.full((FH, FW), '.', dtype='<U1')
            for L in sorted(lay, key=lambda l: Z[l]):
                c = lay[L].get(cell)
                if c is None:
                    continue
                m = c != '.'
                out[m] = c[m]
            d = int((out != ch).sum())
            if d:
                bad += 1
            print('%s %-9s cell %s: %d px different' % (b, name, cell, d))
    nk = sum(len(v) for v in keys.values())
    print('%s: %d head keys (%d item drawings), %d frames placed by the table' % (b, len(keys), nk, len(table)))
    # the install: the layers cut to the installed cells, laid over each other, give each cell its lock (a held cell its
    # frame 0's lock), and draw nothing anywhere else
    if locks(b):
        il, ilet = install_only(b, lay, letters)
        lk = {n: png for n, png, _ in locks(b)}
        cells_all = {c for _, cs in ilet.values() for c in cs}
        d_all, per = 0, {}
        for name, (ch, cells) in ilet.items():
            t = letters_of(lk[name], b)
            for cell in cells:
                out = np.full((FH, FW), '.', dtype='<U1')
                for L in sorted(il, key=lambda l: Z[l]):
                    c = il[L].get(cell)
                    if c is not None:
                        out[c != '.'] = c[c != '.']
                d = int((out != t).sum())
                d_all += d
                bad += d > 0
                per.setdefault('%s %s' % ROW_CLIP[cell[0]], []).append(cell[1])
        stray = sum(1 for L in il for c in il[L] if c not in cells_all)
        bad += stray > 0
        print('%s install: %d frames at %d cells, composed from the installed layers against their locks: %d px different; '
              '%d cells drawn outside the install' % (b, len(ilet), len(cells_all), d_all, stray))
        for k in sorted(per):
            print('%s install: %-9s %d cells, cols %s' % (b, k, len(per[k]), sorted(per[k])))
    # P1 B4: the tool locks as installed, from their folders alone: their bodies split into the tool's own sheets give each
    # cell its body lock, and the per-frame tool sheets over them in the game's order give each its composed lock; TOOL_KEYS
    # are toolfx.js's TOOL_PAL
    T = tool_lock_frames(b)
    if T:
        tlay, tlet = tool_install(b, keys, table, T)
        d = tool_install_diff(b, tlay, tlet)
        sheets, tips = tool_sheets(T)
        dt = db = nb = 0
        cellch = {(t, c): ch for t, F in tlet.items() for ch, cs in F.values() for c in cs}
        for (tool, f), fr in sorted(T.items()):
            t, r = '_' + tool, TOOL_ROW[f]
            cw, chh = sheets[(tool, 'front')][0].shape[1] // COLS, sheets[(tool, 'front')][0].shape[0] // 4      # the kind's own cell
            lc = folder_cell(os.path.dirname(fr[0][1]))                                                          # and this lock's
            for k, (e, bp, cp) in enumerate(fr):
                body = in_cell(rgba_of(cellch[(t, (r, k))], b), (cw, chh))
                cell = lambda part: sheets[(tool, part)][0][(r - 12) * chh:(r - 11) * chh, k * cw:(k + 1) * cw]
                z = sheets[(tool, 'smear')][2][r][k]
                bz = sheets[(tool, 'bite')][2][r][k] if (tool, 'bite') in sheets else None
                out = np.zeros_like(body)
                # the game's order: a 'back' smear, the back part, a 'back' bite, the body, the front part, a 'front' bite, a 'top' smear
                for a in ([cell('smear')] if z == 'back' else []) + [cell('back')] + ([cell('bite')] if bz == 'back' else []) + \
                        [body, cell('front')] + ([cell('bite')] if bz == 'front' else []) + ([cell('smear')] if z == 'top' else []):
                    out[a[..., 3] > 0] = a[a[..., 3] > 0]
                dt += int((out != in_cell_of(rgba_png(cp, lc), lc, (cw, chh))).any(axis=2).sum())
                dt += tips[t][r][k] != list(e['tip'])
                # (the bite) drawn on no frame but its own (its z set exactly where it has pixels), and its part without it the
                # head and the haft alone: the part with the bite left off over the body, then the bite, gives the lock again (above)
                if (tool, 'bite') in sheets:
                    has = bool(cell('bite')[..., 3].any())
                    db += has != (bz is not None)
                    nb += has
        kb = tool_keys_check()
        # P1 B4 axe S and N: the staging written to body_<b>.json is judge.py's own (where the critics saw the stump, the frames drawn
        # over it, the stump the bite was painted on), and the bite fits BITE_ON and the sprites the same as it
        import judge as J
        stg = TOOL_TARGET == {('axe', 'S'): (0, J.STUMP_DS['new']), ('axe', 'N'): (J.STUMP_N_DX['new'], -J.STUMP_N_DY)} and \
            TOOL_OVER == {('axe', 'S'): tuple(J.STUMP_OVER)} and os.path.basename(J.STUMP_PNG) == BITE_ON + '.png'
        bt = bite_targets()
        bad += (d > 0) + (dt > 0) + len(kb) + db + (not stg) + (BITE_ON not in bt)
        print('%s install tools: the bite (%s) on %d frames, drawn on no other: %s; the staging (target %s, over %s, the bite on %s) '
              'judge.py\'s own: %s' % (b, ', '.join('%s %s' % (t, L) for t, L in sorted(BITE.items())), nb, 'yes' if not db else 'NO (%d)' % db,
                                       {'%s %s' % k: v for k, v in sorted(TOOL_TARGET.items())}, {'%s %s' % k: v for k, v in sorted(TOOL_OVER.items())},
                                       ', '.join(bt), 'yes' if stg else 'NO'))
        print('%s install tools: %s at %d cells (rows %s), composed from the installed layers against their body locks: %d px '
              'different; with the per-frame tool sheets against their composed locks: %d px different; tool keys against '
              'toolfx.js TOOL_PAL: %s' % (b, ', '.join('%s %s' % k for k in sorted(T)), sum(len(cs) for F in tlet.values() for _, cs in F.values()),
                                          sorted({TOOL_ROW[f] for _, f in T}), d, dt, kb or 'the same'))
        for t, F in sorted(tlet.items()):
            own = sorted(n for n in F if n.startswith('thrust_' + t[1:] + '_'))
            print('%s install tools: %s lock frames split on the tool\'s own table: %s; on the shared one: %d' % (
                b, t, ', '.join(n.split('_', 2)[2] for n in own) or 'none', len(F) - len(own)))
    # P1 B4: the swing tools' own thrust body tables (the sample's write), laid over each other, give each frame
    olay, olet = tool_own_install(b, keys, table)
    if olet:
        d2 = tool_install_diff(b, olay, olet)
        bad += d2 > 0
        print('%s tools\' own thrust tables: %s, %d frames, composed from their layers: %d px different' % (
            b, ', '.join(sorted({n.rsplit('_', 1)[0] for F in olet.values() for n in F})), sum(len(F) for F in olet.values()), d2))
    return bad


if __name__ == '__main__':
    cmd = sys.argv[1]
    bodies = 'fm'
    if '--body' in sys.argv:
        v = sys.argv[sys.argv.index('--body') + 1]
        bodies = 'fm' if v == 'both' else v
    if cmd == 'check':
        sys.exit(1 if sum(check(b) for b in bodies) else 0)
    elif cmd == 'write':
        for b in bodies:
            print(b, len(write(sys.argv[2], b, '--install' in sys.argv)), 'sheets')
    elif cmd == 'installed' and '--tools' in sys.argv:
        # the tool locks' installed cells: [tool group, facing, row, col, body lock, composed lock, tip, smear z]
        b = bodies if bodies in ('f', 'm') else 'f'
        print(json.dumps([['_' + tool, f, TOOL_ROW[f], k, os.path.relpath(bp, HERE), os.path.relpath(cp, HERE), list(e['tip']),
                           e['smear'][3] if e.get('smear') else None]
                          for (tool, f), fr in sorted(tool_lock_frames(b).items()) if b == 'm'        # (hers: farm_her.py swings)
                          for k, (e, bp, cp) in enumerate(fr)]))
    elif cmd == 'installed':
        b = bodies if bodies in ('f', 'm') else 'f'
        lk = {n: png for n, png, _ in locks(b)}
        print(json.dumps(sorted([r, c, n, os.path.relpath(lk[n], HERE), (r, c) in HOLD.get(n, [])]
                                for n, cs in install_cells(b).items() for r, c in cs)))
