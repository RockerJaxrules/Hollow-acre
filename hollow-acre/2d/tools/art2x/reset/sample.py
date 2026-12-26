#!/usr/bin/env python3
"""sample.py: compose the reset sample's frames from the hand-typed parts and write the judge files.

    python3 -I sample.py frames <outdir>          every frame as PNG (1x) plus strips, 4x zooms, grey, night, GIFs
    python3 -I sample.py check                    lint every frame (silhouette pixels, colours) and the motion rules

Frames (today's 1x player format: 48x64, anchor 24,60; the walk is today's 8-frame cycle, sheet columns 1-8):
    idle S W N E; walk S 1-8; walk E 1-8, for her ('f') and him ('m').
Composition only pastes hand-typed parts at hand-chosen offsets (the body's bob per frame); it draws nothing itself.
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import core as C
import grids_shared as G
import grids_f, grids_m

BODIES = {'f': grids_f, 'm': grids_m}


def own(m, name):
    """round 20 (the form-below-the-neck drill on him): a body may type its own copy of a shared part under the same
    name (an arm pose table, a leg set); without one it uses the shared part. Her parts all stay shared (locked)"""
    v = getattr(m, name, None)
    return v if v is not None else getattr(G, name)


def P(spec):
    x0, y0, rows = spec
    return C.part(rows), x0, y0


def layer(rows, x0, y0):
    return (rows if isinstance(rows, list) else C.part(rows)), x0, y0


def idle_S(b):
    m = BODIES[b]
    arms = [layer(arm(m, n), x, y) for n, x, y in m.IDLE_ARMS_S]      # round 5: the relaxed pose
    # round 18: a body may type its own idle S legs (his jeans' lit front edges)
    return [layer(getattr(m, 'LEGS_S_EASY', G.LEGS_S_EASY), 17, 48), P(m.TORSO_S)] + extra(m, 'S') + arms + neck(m) + [P(m.HEAD_S)] + hat(m, 'S')


def extra(m, facing, dx=0, dy=0):
    """the body's third layer for this facing where it has one (her apron), moved with the hips"""
    g = getattr(m, 'APRON_' + facing, None)
    return [layer(g[2], g[0] + dx, g[1] + dy)] if g else []


def rows_at(rows, a, b, x0, y0):
    """rows a..b-1 of a hand-typed part, pasted at the part's own place plus an offset (the hand-typed pixels unchanged)"""
    r = rows if isinstance(rows, list) else C.part(rows)
    return r[a:b], x0, y0 + a


def walk_S(b, k):
    m = BODIES[b]
    xl, xr = m.ARM_X['S']
    dy = G.BOB[k]
    al, ar = G.ARMS_S[k]
    sx = G.SWAY_S[k]
    tx, ty, tr = m.TORSO_S
    hx, hy, hrows = head_walk(m, 'S', k)
    # round 5 (critic: the shoulders and hips do not sway against each other): the shoulders, arms and head sway sx toward
    # the planted leg while the hips (the belt and hip rows, the apron, the thighs) sway the other way; the waist between
    # them stays, so each seam steps one px (a lean, never a two-px break)
    legs = C.part(own(m, 'LEGS_S')[k])
    return [rows_at(legs, 0, 5, 17 - sx, 48), rows_at(legs, 5, len(legs), 17, 48),
            rows_at(tr, 0, 6, tx + sx, ty + dy), rows_at(tr, 6, 10, tx, ty + dy), rows_at(tr, 10, 12, tx - sx, ty + dy)] + \
        extra(m, 'S', -sx, dy) + \
        [layer(arm(m, 'ARM_SL', al), xl + G.ARM_SL_DX.get(al, 0) + sx, 37 + dy),
         layer(arm(m, 'ARM_SR', ar), xr + G.ARM_SR_DX.get(ar, 0) + sx, 37 + dy)] + neck(m, sx, dy, HEM_LAG[k]) + \
        [layer(hrows, hx + sx, hy + dy)] + hat(m, 'S', sx, dy, HEM_LAG[k])


def hat(m, facing, dx=0, dy=0, lag=0):
    """round 14: his hat is its own hand-typed part pasted over the head. Round 15 (critic: the whole hat dipping read as a
    loose hat jumping): it moves with the skull; on the lag frames its brim-tip variant (HAT_<facing>_LAG) replaces it"""
    g = getattr(m, 'HAT_' + facing, None)
    if g and lag:
        g = getattr(m, 'HAT_%s_LAG' % facing, g)
    return [layer(g[2], g[0] + dx, g[1] + dy)] if g else []


def neck(m, dx=0, dy=0, lag=0):
    """round 16: his neckerchief (knot and tail) over the shirt facing S, its tail trailing on the lag frames"""
    g = getattr(m, 'NECK_S_LAG' if lag else 'NECK_S', None)
    return [layer(g[2], g[0] + dx, g[1] + dy)] if g else []


def arm(m, name, pose=None):
    """a shared arm part; round 15 (critic: his sleeves speckled): where the body types its own sleeve rows (SLEEVES,
    keyed by the part's name, or (name, pose) for a walk pose) they replace the part's top rows, the hand unchanged"""
    mine = getattr(m, name, None)
    base = mine if mine is not None else getattr(G, name)
    rows = C.part(base[pose] if pose else base)
    if mine is not None:     # round 20: a body's own whole arm, typed whole (no sleeve rows over it)
        return rows
    sl = getattr(m, 'SLEEVES', G.SLEEVES).get((name, pose) if pose else name)
    if sl:
        top = C.part(sl)
        assert len(top[0]) == len(rows[0]), (name, pose)
        rows = top + rows[len(top):]
    return rows


def idle_E(b):
    m = BODIES[b]
    # round 9: the relaxed side idle (the near hand on the hip, the weight on the far leg)
    ef, efx = own(m, 'ARM_EF'), own(m, 'ARM_EF_X')
    return [layer(ef['mid'], efx['mid'], 38), layer(own(m, 'LEGS_E_REST'), 14, 48), P(m.TORSO_E)] + extra(m, 'E') + \
        extra(m, 'E_PANEL') + \
        [layer(own(m, 'ARM_EN_REST'), *getattr(m, 'ARM_EN_REST_AT', (17, 38))), P(m.HEAD_E)] + hat(m, 'E')


def walk_legs(m, f, k):
    """her legs side on: the longer stride's (LEGS_<f>4, 25 columns from x 12) where the body has one"""
    long = getattr(m, 'LEGS_%s4' % f, None)
    return layer(long[k], 12, 48) if long else layer(own(m, 'LEGS_' + f)[k], 14, 48)


def walk_E(b, k):
    m = BODIES[b]
    dy = G.BOB[k]
    near, far = own(m, 'ARMS_E')[k]
    en, enx, ef, efx = own(m, 'ARM_EN'), own(m, 'ARM_EN_X'), own(m, 'ARM_EF'), own(m, 'ARM_EF_X')
    tx, ty, tr = m.TORSO_E
    hx, hy, hrows = head_walk(m, 'E', k)
    # round 6 (critic: a fixed tan box at the hip in all 8 frames read as a holster): the apron's front panel lags the near
    # thigh by a frame; the waistband and the bow hold
    apron = extra(m, 'E', 0, dy) + extra(m, 'E_PANEL', APRON_LAG_E[k], dy)
    # round 17 (measured: Sun Haven's far arm never shows behind the body side on; at most its hand peeks in front of the
    # chest a step darker): the far arm is pasted only on its forward swing; swung back it stays hidden behind the torso
    farm = [] if far.startswith('back') else [layer(ef[far], efx[far], 38 + dy)]
    return farm + [walk_legs(m, 'E', k), layer(tr, tx, ty + dy)] + \
        apron + [layer(en[near], enx[near], 38 + dy), layer(hrows, hx, hy + dy)] + hat(m, 'E', 0, dy, HEM_LAG_E[k])


APRON_LAG_E = [0, 1, 1, 0, 0, -1, -1, 0]


def frames(b):
    """name -> layer list, in sheet order"""
    m = BODIES[b]
    out = {'idle_S': idle_S(b)}
    for k in range(8):
        out['walk_S_%d' % (k + 1)] = walk_S(b, k)
    out['idle_E'] = idle_E(b)
    for k in range(8):
        out['walk_E_%d' % (k + 1)] = walk_E(b, k)
    for f in ('N', 'W'):
        out['idle_' + f] = idle_NW(b, f)
    out.update(frames_b1b2(b))
    out.update(frames_run(b))
    out.update(frames_b3a(b))
    return out


# ---- P1 B1 and B2 (P1_ROLLOUT §3.1): idle frames 1-3 (today's: 1 and 2 the breath, 3 the blink; facing N frame 3 is
# frame 0) and walk N and walk W frames 1-8. A body draws them only once it types their parts (her: grids_f.BREATH,
# BLINK, LEGS_N, LEGS_W, ARM_WN_WALK); until then its sheets keep today's art there (the loader's fallback)
def frames_b1b2(b):
    m = BODIES[b]
    out = {}
    if getattr(m, 'BREATH', None):
        for f in 'SWNE':
            for k in (1, 2, 3):
                out['idle_%s_%d' % (f, k)] = idle_more(b, f, k)
    if getattr(m, 'LEGS_N', None):
        for k in range(8):
            out['walk_N_%d' % (k + 1)] = walk_N(b, k)
    if getattr(m, 'LEGS_W', None):
        for k in range(8):
            out['walk_W_%d' % (k + 1)] = walk_W(b, k)
    return out


SWAY_N = [-s for s in G.SWAY_S]     # from behind the planted leg is on the other side of the screen


def walk_N(b, k):
    """walk N frame k (0-7), from behind, on walk S's own timing (BOB, HEM_LAG) and its arm table: from behind the arm
    swung back comes toward the camera, so it takes the S part that swings toward the camera (fwd) and the arm swung
    forward the one that swings away (back); with her right arm now on the screen's right, the two swaps cancel and the
    screen layout of the arms is walk S's own (ARMS_S). The legs are her own N drawings (LEGS_N): the leading foot lands
    high (away from the camera) and is carried DOWN the frame as the body walks up the screen, so the ground track holds
    it; the shoulders and hips sway as in walk S, mirrored (SWAY_N)"""
    m = BODIES[b]
    xl, xr = m.ARM_X['S']
    dy = G.BOB[k]
    al, ar = G.ARMS_S[k]
    sx = SWAY_N[k]
    tx, ty, tr = m.TORSO_N
    hx, hy, hrows = head_walk(m, 'N', k)
    legs = C.part(m.LEGS_N[k])
    return [rows_at(legs, 0, 5, 17 - sx, 48), rows_at(legs, 5, len(legs), 17, 48),
            rows_at(tr, 0, 6, tx + sx, ty + dy), rows_at(tr, 6, 10, tx, ty + dy), rows_at(tr, 10, 12, tx - sx, ty + dy)] + \
        extra(m, 'N', -sx, dy) + \
        [layer(arm_n(m, 'L', al), xl + G.ARM_SL_DX.get(al, 0) + sx, 37 + dy),
         layer(arm_n(m, 'R', ar), xr + G.ARM_SR_DX.get(ar, 0) + sx, 37 + dy)] + \
        [layer(hrows, hx + sx, hy + dy)]


def arm_n(m, side, pose):
    """walk N's arm: the body's own back-view pose (ARM_NL / ARM_NR: the hand at the side of the hip, round 1's critic)
    where it types one, else walk S's (ARM_SL / ARM_SR)"""
    own_n = getattr(m, 'ARM_N' + side, {}).get(pose)
    return C.part(own_n) if own_n else arm(m, 'ARM_S' + side, pose)


def walk_W(b, k):
    """walk W frame k (0-7): walk E's motion mirrored and lit again from the top left of the screen (the light does not
    turn with her): her own W legs and near arm (LEGS_W, ARM_WN_WALK, drafted over E mirrored, then each part's light
    put back on its screen-left side and its one-sided shapes redrawn), the far arm a step darker and shown only on its
    forward swing (as walk E), the torso, apron and head the locked W parts (the knot at the throat, the bow at the back,
    her long side and its flick), the apron's panel lagging the near thigh the other way (APRON_LAG_E mirrored)"""
    m = BODIES[b]
    dy = G.BOB[k]
    near, far = own(m, 'ARMS_E')[k]
    wn, wf = m.ARM_WN_WALK, m.ARM_WF_WALK
    tx, ty, tr = m.TORSO_W
    hx, hy, hrows = head_walk(m, 'W', k)
    apron = extra(m, 'W', 0, dy) + extra(m, 'W_PANEL', -APRON_LAG_E[k], dy)
    farm = [] if far.startswith('back') else [layer(wf[far][2], wf[far][0], wf[far][1] + dy)]
    return farm + [walk_legs(m, 'W', k), layer(tr, tx, ty + dy)] + apron + \
        [layer(wn[near][2], wn[near][0], wn[near][1] + dy), layer(hrows, hx, hy + dy)]


# ---- P1 B2: the run (P1_ROLLOUT §1.1: rows 4-7 N W S E, frames 1-8 the cycle, col 0 unused; main.js FPS_CLIP run [1,8,18]).
# A body draws it once it types its run parts (her: grids_f.LEGS_RUN_<F>, ARM_RUN_*); until then today's run stays
# round 2 (critic r1: the bob jumped 2 px from the low frame to the push and from flight to contact; at most 1 px between
# neighbouring frames): contact 0, down 1 lower (the lowest), push 0, flight 1 higher (the highest). Over a 4-frame step
# with 1 px moves no wider range is possible; the run reads by its legs' own poses (flight, tuck, lifted trailing boot)
RUN_BOB = [0, 1, 0, -1, 0, 1, 0, -1]
RUN_LAG = [0, 0, 1, 1, 0, 0, 1, 1]           # (sample.HEM_LAG) the hair's tips trail the rise (frames 3-4 and 7-8), as on the walk
# side on the lean: the torso's rows a..b forward by n px (the shoulders and bust 2, the waist 1, the hips 0; split under
# the bust so no edge opens), the arms and the head with the shoulders
RUN_LEAN_E = [(0, 5, 2), (5, 8, 1), (8, 12, 0)]
RUN_HEAD_LEAN = 3   # round 2 (critic r1: the 2 px lean barely showed; the owner dislikes heavy tilt): 1 px more, the head only
RUN_APRON_E = [1, 1, 1, 0, -1, -1, 0, 1]   # the apron's skirt a frame behind the near thigh, swinging 1 px each way
RUN_APRON_UP = [0, 0, 1, 0, 0, 0, 2, 1]     # round 2: the skirt's front hem lifted with the driving thigh (grids_f.APRON_E_PANEL_UP)


def frames_run(b):
    m = BODIES[b]
    out = {}
    for f in 'SWNE':
        if getattr(m, 'LEGS_RUN_' + f, None):
            for k in range(8):
                out['run_%s_%d' % (f, k + 1)] = RUN_FN[f](b, k)
    return out


def run_head(f, k):
    """the run's head per frame: (lag, dx, dy) from the head's own place"""
    return RUN_LAG[k], {'E': RUN_HEAD_LEAN, 'W': -RUN_HEAD_LEAN, 'S': G.SWAY_S[k], 'N': SWAY_N[k]}[f], RUN_BOB[k]


def leaned(tr, tx, ty, lean, sign=1):
    """the torso part split into its leaning bands (RUN_LEAN_E: shoulders, waist, hips), each band moved its own px"""
    return [rows_at(tr, a, b, tx + sign * n, ty) for a, b, n in lean]


def run_panel(m, f, dx, dy, up):
    """the apron's skirt on the run, its front hem lifted `up` px with the driving thigh (the body's APRON_<F>_PANEL_UP)"""
    x0, y0, rows = getattr(m, 'APRON_%s_PANEL' % f)
    if up:
        rows = getattr(m, 'APRON_%s_PANEL_UP' % f)[up]
    return [layer(rows, x0 + dx, y0 + dy)]


def run_E(b, k):
    """run E frame k (0-7): her near leg phase k over her far leg's phase k+4 (a step darker), the torso leaning 2 px
    at the shoulders with the arms and the head 3 (RUN_HEAD_LEAN), the arms bent and swinging higher (the walk's arm
    table, the far arm a step darker behind the torso), the bob RUN_BOB, the apron's skirt lagging the near thigh and
    its front hem lifting with the driving thigh (RUN_APRON_UP), the hair's tips trailing"""
    m = BODIES[b]
    dy = RUN_BOB[k]
    lag, hdx, _ = run_head('E', k)
    tx, ty, tr = m.TORSO_E
    hx, hy, hrows = head_rows(m, 'E', lag)
    near, far = G.ARMS_E[k]
    nb, nrows = m.LEGS_RUN_E[k]
    fb, frows = m.LEGS_RUN_E[(k + 4) % 8]
    lean = RUN_LEAN_E[0][2]
    ax, ay, ar = m.ARM_RUN_EN[near]
    # round 2 (critic r1: frame 5's arm behind read as a small wing; it must be bent with a hand): the far arm shows in
    # every pose, a step darker, behind the torso; swung back only its elbow, forearm and hand clear the back outline
    # round 3 (critic r2: the far arm's small hand at the apron bow read as noise): hidden in back1
    fx, fy, fr = m.ARM_RUN_EN[far]
    out = [] if far == 'back1' else [layer(fr.translate(G.FAR), fx + lean, fy + dy)]
    out += [layer(frows.translate(m._FAR_LEG), 12, 48 + dy), layer(nrows, 12, 48 + dy)]
    out += leaned(tr, tx, ty + dy, RUN_LEAN_E)
    out += extra(m, 'E', 0, dy) + run_panel(m, 'E', RUN_APRON_E[k], dy, RUN_APRON_UP[k])
    return out + [layer(ar, ax + lean, ay + dy), layer(hrows, hx + hdx, hy + dy)]


def run_W(b, k):
    """run W frame k (0-7): run E's motion mirrored and lit again (her own W parts, LEGS_RUN_W, ARM_RUN_WN), on the
    locked W torso, apron and head: the lean toward the screen's left, the apron's skirt lagging the other way"""
    m = BODIES[b]
    dy = RUN_BOB[k]
    lag, hdx, _ = run_head('W', k)
    tx, ty, tr = m.TORSO_W
    hx, hy, hrows = head_rows(m, 'W', lag)
    near, far = G.ARMS_E[k]
    nb, nrows = m.LEGS_RUN_W[k]
    fb, frows = m.LEGS_RUN_W[(k + 4) % 8]
    lean = RUN_LEAN_E[0][2]
    ax, ay, ar = m.ARM_RUN_WN[near]
    fx, fy, fr = m.ARM_RUN_WN[far]
    out = [] if far == 'back1' else [layer(fr.translate(G.FAR), fx - lean, fy + dy)]
    out += [layer(frows.translate(m._FAR_LEG), 12, 48 + dy), layer(nrows, 12, 48 + dy)]
    out += leaned(tr, tx, ty + dy, RUN_LEAN_E, -1)
    out += extra(m, 'W', 0, dy) + run_panel(m, 'W', -RUN_APRON_E[k], dy, RUN_APRON_UP[k])
    return out + [layer(ar, ax - lean, ay + dy), layer(hrows, hx + hdx, hy + dy)]


# round 4 (critic r3: both fists at the waist in every frame read as hands on hips, a JIG): the run S has its own arm
# table (screen-left, screen-right), no longer walk S's. The fist opposite the driving knee pumps up to the bust on the
# push and flight frames (3-4: the screen-right knee drives, so the screen-left fist; 7-8 the other). Round 5 (critic
# r4: a back fist fully visible beside the hip read as a hand on the hip): the other arm, swung back, shows only its
# sleeve to the elbow ('elbow', no skin) on 2-4 and 6-8; on contact (1, 5) the forward fist comes down to the
# bodice/apron seam ('seam', not the waist) while the back one rises beside the hip ('back'); on the down frames (2, 6)
# the rising fist passes the waist ('fwd')
RUN_ARMS_S = [('back', 'seam'), ('fwd', 'elbow'), ('bust', 'elbow'), ('bust', 'elbow'),
              ('seam', 'back'), ('elbow', 'fwd'), ('elbow', 'bust'), ('elbow', 'bust')]


def run_S(b, k):
    """run S frame k (0-7): her own run legs (LEGS_RUN_S) and bent front arms (ARM_RUN_SL, ARM_RUN_SR) on the run's
    own arm table (RUN_ARMS_S) and walk S's sway, the run's bob, the hair's tips trailing the rise"""
    m = BODIES[b]
    dy = RUN_BOB[k]
    sx = G.SWAY_S[k]
    al, ar = RUN_ARMS_S[k]
    xl, xr = m.ARM_X['S']
    tx, ty, tr = m.TORSO_S
    lag, _, _ = run_head('S', k)
    hx, hy, hrows = head_rows(m, 'S', lag)
    legs = C.part(m.LEGS_RUN_S[k][1])
    # round 2: the legs typed 23 wide at x 13 (a kicked-up boot shows out past the apron's side on the flight frames),
    # the apron's hem over a driving knee lifted (RUN_APRON_S)
    ax, ay, ar_ = m.APRON_S
    up = RUN_APRON_S[k]
    apron = [layer(m.APRON_S_UP[up] if up else ar_, ax - sx, ay + dy)]
    arms = [layer(m.ARM_RUN_SL[al], xl + sx, 37 + dy), layer(m.ARM_RUN_SR[ar], xr + sx, 37 + dy)]
    return [rows_at(legs, 0, 5, 13 - sx, 48 + dy), rows_at(legs, 5, len(legs), 13, 48 + dy),
            rows_at(tr, 0, 6, tx + sx, ty + dy), rows_at(tr, 6, 10, tx, ty + dy), rows_at(tr, 10, 12, tx - sx, ty + dy)] + \
        apron + arms + [layer(hrows, hx + sx, hy + dy)]


# round 3: frame 8 lifted so the raised right boot shows under the hem; round 4: each lift only the 3 px over the knee
# (grids_f.APRON_S_UP)
RUN_APRON_S = [None, 'R', 'R', None, None, 'L', 'L', 'R']


# round 5 (critic r4, BLOCKING: from behind the run read as walking away briskly, the torso and arms walk N's): run N
# has its own arm table (screen-left, screen-right), run S's turned round: from behind her left is on the screen's left.
# On the push and flight frames the arm on the driving knee's side (3-4 the left, 7-8 the right) pumps back toward the
# camera ('pump': the elbow 2 px out at the waist, a 2x2 fist past the hip) and its shoulder sits 1 px lower
# (RUN_SHOULDER_N), the other arm swung forward out of sight ('short'); on contact the arms come off the extremes, and
# on the down frames they pass. (The critic's note named the screen-right arm on 3-4; that pairs each arm with its own
# leg, a pace, and disagrees with run S, so the sides follow the legs: her left knee drives on 3, her left arm swings
# back)
RUN_ARMS_N = [('away', 'toward'), ('toward', 'away'), ('pump', 'short'), ('pump', 'short'),
              ('toward', 'away'), ('away', 'toward'), ('short', 'pump'), ('short', 'pump')]
RUN_SHOULDER_N = [(0, 0), (0, 0), (1, 0), (1, 0), (0, 0), (0, 0), (0, 1), (0, 1)]


def run_N(b, k):
    """run N frame k (0-7), from behind: her own run legs (LEGS_RUN_N) and arms (ARM_RUN_NL, ARM_RUN_NR) on the run's
    own arm table (RUN_ARMS_N; the arm swung back comes toward the camera), the sway mirrored (SWAY_N), the run's bob,
    the hair's tips trailing the rise"""
    m = BODIES[b]
    dy = RUN_BOB[k]
    sx = SWAY_N[k]
    al, ar = RUN_ARMS_N[k]
    dl, dr = RUN_SHOULDER_N[k]
    xl, xr = m.ARM_X['S']
    tx, ty, tr = m.TORSO_N
    lag, _, _ = run_head('N', k)
    hx, hy, hrows = head_rows(m, 'N', lag)
    legs = C.part(m.LEGS_RUN_N[k][1])
    # round 5: the apron's waistband row sits on the torso's waist band (unswayed), its tie on the hips (swayed): with
    # the arm on the hip's side swung forward out of sight, nothing covers a band row swayed past the waist
    ax, ay, arows = m.APRON_N
    apron = [rows_at(arows, 0, 1, ax, ay + dy), rows_at(arows, 1, len(C.part(arows)), ax - sx, ay + dy)]
    return [rows_at(legs, 0, 5, 17 - sx, 48 + dy), rows_at(legs, 5, len(legs), 17, 48 + dy),
            rows_at(tr, 0, 6, tx + sx, ty + dy), rows_at(tr, 6, 10, tx, ty + dy), rows_at(tr, 10, 12, tx - sx, ty + dy)] + \
        apron + \
        [layer(m.ARM_RUN_NL[al], xl + sx, 37 + dy + dl), layer(m.ARM_RUN_NR[ar], xr + sx, 37 + dy + dr),
         layer(hrows, hx + sx, hy + dy)]


RUN_FN = {'E': run_E, 'W': run_W, 'S': run_S, 'N': run_N}


# ---- P1 B3a: the thrust rows (12-15 N W S E, 8 frames) and the slash rows (16-19, 6 frames), today's clip table
# (spr/lpc/farmer.json). What the game plays on them (src/main.js, game.js): THRUST is the body under the five tools
# (each tool's own sheet replaces rows 12-15; the axe, the pick and the hoe share one grip shape, farmer_<tool>.json
# 'tool': frame 0 the ready grip at the hip, 1-3 the wind-up over the shoulder, 4 the down-swing, 5-6 the strike in
# front, 7 the recovery; timed by main.js TH [.08,.2,.34,.48,.55,.74,.86] over at least .72 s; the axe also plays the
# weapon swing). SLASH is grab, plant, harvest and the can's refill (main.js grabFrame, plantFx: frame 0 standing, 1 the
# bend, 2-3 the crouch with the hands at the ground, 4 rising, 5 standing; the seed and the sprinkler leave from
# farmer.json's hand points). A body draws them once it types their tables (her: grids_f.THRUST_<F>, SLASH_<F>); until
# then today's art stays there (the loader's fallback).
# A table holds one spec per frame, every part hand-typed in grids_f (nothing here draws):
#   legs   the leg part's name (B3A_LEGS_<F>: (x0, rows)), pasted with its last row (the soles' outline) on y61
#   dy     the body's drop (a knee bend): torso, apron, arms and head move down dy px
#   torso  [(first row, last row, dx[, rise]), ...] the torso in bands (a lean side on, the shoulders' counter facing S or
#          N); the shoulders band's dx carries the arms and the head, the hips band's the apron. Round 2 (the critic: only
#          the arms moved, a puppet): a band may also move up by 'rise' px (the shoulders on the wind-up), carrying the
#          arms and the head with the first band's; the band under it starts a row higher so a typed row is drawn twice
#          (the waist stretching), never a gap
#   arms   [(part name, z), ...] from B3A_ARMS_<F> ((x0, y0, rows) typed for the unbent, unleaned body); z 'back' under
#          the legs and torso, 'mid' over the torso under the apron, 'over' over the apron, 'top' over the head
#   head   (dx, dy) more for the head than the shoulders carry; hair: 0 at rest, 'lag' the tips trailing down
#          (HEM_<F>_LAG), 'up' the tips flung up (HEM_<F>_UP)
#   apron  the apron parts' names in B3A_APRON_<F> to wear in place of the standing apron (a crouch's), else the standing
#          one moved with the hips
#   rest   standing: the facing's idle frame 0 (her locked parts), only the head's hair key changed
B3A_CLIPS = (('thrust', 8), ('slash', 6), ('hurt', 6), ('sit', 4))
# P1 B3b: the hurt row (20, S only, 6 frames: the scare, main.js plays min(5, t/120 % 6), 120 ms a frame, looping while
# the scare lasts) and the sit rows (25-28 N W S E, 4 frames: 0 rest, 1 and 2 a breath, 3 the blink, facing N 3 = 0;
# FPS_CLIP sit [0,3,2], the blink one loop in three) take the same tables (her: grids_f.HURT_S, SIT_<F>), with:
#   face   a face overlay's name in B3A_FACE_<F> ((x0, y0, rows) at the head's rest place), pasted over the head with
#          the head's own offset (a wince, a gasp, the blink): skin, eye and outline letters only, so the hair's head
#          key is untouched
#   hair   also 'br1' and 'br' (the breath's hair tips, HEM_<F>_BR1 and HEM_<F>_BR: idle frames 1 and 2); round 2
#          'up2' the tips flicked up 2 rows (HEM_<F>_UP2: the hurt's knock)
#   arms   an entry may carry a third field, its own extra drop (the breath's shoulders settling a px)
B3A_HAIR = {'lag': 'LAG', 'up': 'UP', 'up2': 'UP2', 'br': 'BR', 'br1': 'BR1', 0: 'LAG'}


def frames_b3a(b):
    m = BODIES[b]
    out = {}
    for clip, n in B3A_CLIPS:
        for f in 'SWNE':
            tab = getattr(m, '%s_%s' % (clip.upper(), f), None)
            if tab:
                assert len(tab) == n, (clip, f, len(tab))
                for k in range(n):
                    out['%s_%s_%d' % (clip, f, k)] = b3a_frame(b, f, tab[k])
    return out


def b3a_head(m, f, s):
    """the head key a B3a frame wears and its offset from the key's own place: (lag kind or 0, dx, dy)"""
    bands = s.get('torso', [(0, 12, 0)])
    hdx, hdy = s.get('head', (0, 0))
    return s.get('hair', 0), bands[0][2] + hdx, s.get('dy', 0) + hdy - band_rise(bands[0])


def band_rise(band):
    """a torso band's rise (round 2): its 4th field, 0 when it has none"""
    return band[3] if len(band) > 3 else 0


def b3a_frame(b, f, s):
    m = BODIES[b]
    if s.get('rest'):
        # standing: the facing's idle frame 0 (its own locked parts), its head only taking the hair key
        L = idle_rest(b, f)
        kind = s.get('hair', 0)
        hx, hy, hrows = head_rows(m, f, 1 if kind else 0, B3A_HAIR[kind])
        assert L[-1][0] == C.part(getattr(m, 'HEAD_' + f)[2])
        return L[:-1] + [layer(hrows, hx, hy)]
    dy = s.get('dy', 0)
    bands = s.get('torso', [(0, 12, 0)])
    sh, hip = bands[0][2], bands[-1][2]
    up = band_rise(bands[0])
    arms = getattr(m, 'B3A_ARMS_' + f)
    tx, ty, tr = getattr(m, 'TORSO_' + f)

    def arm_layers(z):
        out = []
        for a in s.get('arms', []):
            name, zz, extra_dy = (a + (0,))[:3]
            if zz == z:
                x0, y0, rows = arms[name]
                out.append(layer(rows, x0 + sh, y0 + dy - up + extra_dy))
        return out

    lx, lrows = getattr(m, 'B3A_LEGS_' + f)[s['legs']]
    lrows = C.part(lrows)
    out = arm_layers('back') + [layer(lrows, lx, 62 - len(lrows))]
    out += [rows_at(tr, bd[0], bd[1], tx + bd[2], ty + dy - band_rise(bd)) for bd in bands]
    out += arm_layers('mid')
    if 'apron' in s:
        ap = getattr(m, 'B3A_APRON_' + f)
        for name in s['apron']:
            x0, y0, rows = ap[name]
            out.append(layer(rows, x0 + hip, y0 + dy))
    else:
        out += extra(m, f, hip, dy) + extra(m, f + '_PANEL', hip, dy)
    out += arm_layers('over')
    kind, hdx, hdy = b3a_head(m, f, s)
    hx, hy, hrows = head_rows(m, f, 1 if kind else 0, B3A_HAIR[kind])
    out.append(layer(hrows, hx + hdx, hy + hdy))
    if s.get('face'):
        fx, fy, frows = getattr(m, 'B3A_FACE_' + f)[s['face']]
        out.append(layer(frows, fx + hdx, fy + hdy))
    return out + arm_layers('top')


def idle_rest(b, f):
    return {'S': idle_S, 'E': idle_E}[f](b) if f in 'SE' else idle_NW(b, f)


# ---- P1 B4: the tools drawn per frame (P1_ROLLOUT §4.4 item 4; owner's plan: hand-drawn per frame, no rotation). A body's
# tools module (her: tools_f.py) holds, per tool, facing and thrust frame, the tool's BACK part (drawn before the body),
# its FRONT part (after the body) and its SMEAR (an effect part with its own z), in the tool's own letters (TOOL_PAL's
# keys, so the metal grade recolours them; the outline the reset's). The game's draw order (src/main.js d.player):
# toolOverlay back, the body, toolOverlay front, fistOverlay, hitFx at the tip. Here: back, body, front, then the smear
# ('back': under the body; 'top': over everything, as Sun Haven's smear lies over the crown)
TOOLS_MOD = {}


def tools_of(b):
    """the body's tools module (tools_<b>.py), or None"""
    if b not in TOOLS_MOD:
        try:
            TOOLS_MOD[b] = __import__('tools_' + b)
        except ImportError:
            TOOLS_MOD[b] = None
    return TOOLS_MOD[b]


def tool_parts(b, tool, f, k):
    """the tool's frame entry: {'origin', 'back', 'front', 'tip', 'smear'}, or None where the body draws no such tool"""
    m = tools_of(b)
    t = getattr(m, tool.upper(), None) if m else None
    return t[f][k] if t and f in t else None


def tool_cell_of(b, tool):
    """a tool kind's own cell for its per-frame parts: (w, h, the extra columns on each side). A kind may ask for a wider
    and a taller cell (tools_<b>.CELL = {kind: (w, h)}, absent = 48x64): the extra width lies half on each side of her 48
    columns and the extra rows at the bottom, so her anchor stays where it is"""
    m = tools_of(b)
    w, h = (getattr(m, 'CELL', {}) if m else {}).get(tool, (C.FW, C.FH))
    return w, h, (w - C.FW) // 2


def tool_rgba(b, rows, x0, y0, w=C.FW, h=C.FH):
    """one tool part (rows of the tool's letters) pasted at (x0, y0) in a frame, in the tool's palette"""
    m = tools_of(b)
    return C.render(C.compose([(C.part(rows), x0, y0)], w, h), m.PAL)


def over(dst, src):
    """src's opaque pixels over dst (no soft alpha anywhere in the reset art)"""
    o = src[..., 3] > 0
    dst[o] = src[o]
    return dst


def tool_table(b, tool, f):
    """P1 B4 pick round 3: the tool's own thrust body table for facing f (grids_<b>.THRUST_<TOOL>_<F>), or None where the
    tool swings on the shared one (THRUST_<F>)"""
    tab = getattr(BODIES[b], 'THRUST_%s_%s' % (tool.upper(), f), None) if tool else None
    if tab is not None:
        assert len(tab) == 8, (tool, f, len(tab))
    return tab


def thrust_frame(b, f, k, tool=None):
    """thrust frame k of facing f (its layer list) on the tool's own body table where the body types one, else on the
    shared THRUST_<F> (the same frame frames_b3a gives)"""
    tab = tool_table(b, tool, f) or getattr(BODIES[b], 'THRUST_' + f)
    return b3a_frame(b, f, tab[k])


def thrust_tool_rgba(b, f, k, tool='axe', smear=True, body=None):
    """thrust frame k of facing f with the tool drawn per frame, composed in the game's order. body: the body's RGBA
    (default: the sample's own composition of the thrust frame, on the tool's own body table where it has one)"""
    if body is None:
        body = C.render(C.compose(thrust_frame(b, f, k, tool)), C.PAL[b])
    e = tool_parts(b, tool, f, k)
    if not e:
        return body
    cw, chh, ex = tool_cell_of(b, tool)
    if (cw, chh) != (C.FW, C.FH):       # the kind's own cell: her frame at its place in it (the result is the cell's size)
        wide = np.zeros((chh, cw, 4), np.uint8)
        wide[:C.FH, ex:ex + C.FW] = body
        body = wide
    out = np.zeros_like(body)
    x0, y0 = e['origin']
    sm = e.get('smear') if smear else None
    if sm and sm[3] == 'back':
        over(out, tool_rgba(b, sm[2], sm[0] + ex, sm[1], cw, chh))
    if e.get('back'):
        over(out, tool_rgba(b, e['back'], x0 + ex, y0, cw, chh))
    over(out, body)
    if e.get('front'):
        over(out, tool_rgba(b, e['front'], x0 + ex, y0, cw, chh))
    if sm and sm[3] == 'top':
        over(out, tool_rgba(b, sm[2], sm[0] + ex, sm[1], cw, chh))
    return out


def thrust_axe_rgba(b, f, k, smear=True):
    return thrust_tool_rgba(b, f, k, 'axe', smear)


def check_tools(b):
    """the tool parts' own checks: in the frame, back and front typed in one box, only the tool's letters, every fill
    pixel open to the outside on the outline (the smear excepted: Sun Haven's smear has no outline), the tip on the tool"""
    m = tools_of(b)
    bad = 0
    for tool in getattr(m, 'TOOLS', ()) if m else ():
        T = getattr(m, tool.upper())
        for f, frs in T.items():
            assert len(frs) == 8, (tool, f, len(frs))
            for k, e in enumerate(frs):
                x0, y0 = e['origin']
                parts = [C.part(e[p]) for p in ('back', 'front') if e.get(p)]
                sizes = {(len(r), len(r[0])) for r in parts}
                if len(sizes) > 1:
                    bad += 1
                    print(b, tool, f, k, 'back and front not one box', sizes)
                cw, chh, ex = tool_cell_of(b, tool)       # the kind's own cell (absent = 48x64)
                for rows in parts:
                    h, w = len(rows), len(rows[0])
                    if x0 < -ex or y0 < 0 or x0 + w > C.FW + ex or y0 + h > chh:
                        bad += 1
                        print(b, tool, f, k, ('out of the %s\'s %dx%d cell' % (tool, cw, chh)) if ex else
                              'out of the 48x64 frame', (x0, y0, w, h))
                    for r in rows:
                        for ch in r:
                            if ch != '.' and ch not in m.PAL:
                                bad += 1
                                print(b, tool, f, k, 'letter %r not in the tool palette' % ch)
                both = C.compose([(r, x0 + ex, y0) for r in parts], cw, chh)      # (in the kind's own cell)
                # a haft may end against her fist (the fist holds it): a tool pixel is open only where the frame the
                # game composes (the body under and over the tool) is empty beside it
                body = C.compose(thrust_frame(b, f, k, tool)) if tool in ('axe', 'pick', 'hoe', 'can', 'rod') else None
                if body is not None and ex:
                    wide = np.full((chh, cw), '.', dtype=body.dtype)
                    wide[:C.FH, ex:ex + C.FW] = body
                    body = wide
                # free pixels (the outline o, and a tool's FREE_LETTERS: the hoe's soil clods) need no outline of their own
                pr = C.lint(both, edge_ok=set('o') | set(getattr(m, 'FREE_LETTERS', '')))
                if body is not None:
                    h_, w_ = body.shape
                    pr = [p for p in pr if any(0 <= p[2] + dy < h_ and 0 <= p[1] + dx < w_ and
                                               both[p[2] + dy, p[1] + dx] == '.' and body[p[2] + dy, p[1] + dx] == '.'
                                               for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)))]
                if pr:
                    bad += 1
                    print(b, tool, f, k, 'edge', [(x - ex, y, c) for _, x, y, c in pr][:12])
                tx, ty = e['tip'][0] + ex, e['tip'][1]
                near = both[max(0, ty - 1):ty + 2, max(0, tx - 1):tx + 2]
                if not (near != '.').any():
                    bad += 1
                    print(b, tool, f, k, 'tip', e['tip'], 'not on the tool')
                sm = e.get('smear')
                if sm:
                    rows = C.part(sm[2])
                    if sm[3] not in ('back', 'top') or sm[0] < 0 or sm[1] < 0 or sm[0] + len(rows[0]) > C.FW or \
                            sm[1] + len(rows) > C.FH:
                        bad += 1
                        print(b, tool, f, k, 'smear out of the frame or no z', sm[:2], sm[3])
                    if set(''.join(rows)) - set('.' + m.SMEAR_LETTERS):
                        bad += 1
                        print(b, tool, f, k, 'smear letters', set(''.join(rows)) - set('.' + m.SMEAR_LETTERS))
        # the tool's own body tables (P1 B4 pick round 3): their frames take the same edge lint as every body frame
        own = [f for f in 'SWNE' if tool_table(b, tool, f)]
        for f in own:
            for k in range(8):
                pr = C.lint(C.compose(thrust_frame(b, f, k, tool)))
                if pr:
                    bad += 1
                    print(b, tool, 'body', f, k, 'edge', [(x, y, c) for _, x, y, c in pr][:12])
        print(b, tool, 'facings', ''.join(sorted(T)), 'frames', sum(len(v) for v in T.values()),
              'own body tables', ''.join(own) or 'none')
    return bad


def idle_more(b, f, k):
    """idle frame k of facing f. The breath (k 1 and 2, today's one breath pose held two frames) is an exhale. Round 3
    (round 2's critic: the head and the chest dropping 1 px as one block made the face hop): the face, the collar and the
    bodice top hold frame 0's rows (the head and the torso are frame 0's), and the breath goes through the shoulder caps,
    the arms, the trailing hair tips and the free hand. On k 1 the shoulders settle: each arm drops 1 px (BREATH[f]['arms']
    names a typed variant where the whole arm can't: a hand on the hip stays on the hip, its cap dropping a row over an
    upper arm a row shorter). On k 2 the small parts come late (Sun Haven's breath strips, measured): the hair tips a row
    lower (the head's HEM_<F>_BR variant) and the free hand flared 1 px out. Side on the bust's front comes in 1 px on
    both frames (BREATH[f]['torso'], typed whole, the knot at the throat held). The hips, the apron and the legs hold.
    k 3 is the rest pose with the eyes shut (BLINK, locked at round 2); facing N, today's frame 3 is frame 0"""
    m = BODIES[b]
    if k == 3:
        g = m.BLINK.get(f)
        return idle_rest(b, f) + ([layer(g[2], g[0], g[1])] if g else [])
    br = m.BREATH[f]
    torso = [P(br['torso'] if 'torso' in br else getattr(m, 'TORSO_' + f))]
    # round 5 (critic r4: a tuft that moves on frame 2 only pops at 333 ms): the hair tip eased in, HEM_<F>_BR1 on frame 1
    # (the tip's last 2 px a row lower) and HEM_<F>_BR on frame 2 (two rows lower and 1 px out), the root held
    hx, hy, hr = head_rows(m, f, True, 'BR1' if k == 1 else 'BR')
    head = [layer(hr, hx, hy)]

    def arm_br(name, x, y, rows=None):
        """an idle arm on breath frame k: BREATH[f]['arms'][name][k] = (the typed part or None, dx, dy); by default the
        arm drops 1 px whole with its shoulder cap"""
        part, dx, dy = br.get('arms', {}).get(name, {}).get(k, (None, 0, 1))
        if part:
            return layer(getattr(m, part), x + dx, y + dy)
        return layer(rows if rows is not None else arm(m, name), x + dx, y + dy)

    if f == 'S':
        return [layer(getattr(m, 'LEGS_S_EASY', G.LEGS_S_EASY), 17, 48)] + torso + extra(m, 'S') + \
            [arm_br(n, x, y) for n, x, y in m.IDLE_ARMS_S] + head
    if f == 'E':
        ef, efx = own(m, 'ARM_EF'), own(m, 'ARM_EF_X')
        return [arm_br('ARM_EF', efx['mid'], 38, C.part(ef['mid'])), layer(own(m, 'LEGS_E_REST'), 14, 48)] + torso + \
            extra(m, 'E') + extra(m, 'E_PANEL') + \
            [arm_br('ARM_EN_REST', *getattr(m, 'ARM_EN_REST_AT', (17, 38)), C.part(own(m, 'ARM_EN_REST')))] + head
    # N and W: the body's own idle list (idle_NW), its torso, arms and head moved
    out = []
    rest = idle_NW(b, f)
    for g, L in zip(getattr(m, 'IDLE_' + f), rest):
        if g is getattr(m, 'TORSO_' + f):
            out += torso
        elif g is getattr(m, 'HEAD_' + f):
            out += head
        elif isinstance(g[0], str):
            out.append(arm_br(g[0], g[1], g[2], L[0]))
        else:
            out.append(L)
    return out


def idle_NW(b, f):
    """IDLE_N / IDLE_W lists: (x, y, None) = this facing's shared legs; ('NAME', x, y) = a shared part (the arm's
    hanging pose); a (x0, y0, rows) grid = the body's own part"""
    out = []
    for g in getattr(BODIES[b], 'IDLE_' + f):
        if g[2] is None:
            out.append(layer(own(BODIES[b], 'LEGS_%s_IDLE' % f), g[0], g[1]))
        elif isinstance(g[0], str):
            mine = getattr(BODIES[b], g[0], None)
            obj = mine if mine is not None else getattr(G, g[0])
            rows = C.part(obj['mid'] if isinstance(obj, dict) else obj)
            # round 19 (critic: his sleeves grey tubes): a body that types its own sleeve table (him) uses it here too;
            # round 20: a body's own whole arm part takes no sleeve rows over it
            sl = getattr(BODIES[b], 'SLEEVES', {}).get(g[0]) if mine is None else None
            if sl:
                top = C.part(sl)
                rows = top + rows[len(top):]
            out.append(layer(rows, g[1], g[2]))
        else:
            out.append(P(g))
    return out


HEM_LAG = [0, 0, 1, 1, 0, 0, 1, 1]     # 1: the hem's lagging variant; round 13: frames 3-4 and 7-8 in every facing
# round 12 (critic: the hair rigid through all 8 walk E frames): facing E the trailing tip lags too
HEM_LAG_E = HEM_LAG
# round 14 (critic: a 1 px tip lift is lost in the body's bob; it moved WITH the head): on frames 3-4 and 7-8 the head
# rises (BOB +1 on frame 2, 0 on 3, -1 on 4), so a lag holds the tips DOWN against it: her flick tips drop 2 px
# (HEM_*_LAG). Round 15: his hat stays on the skull and only its brim tips drop (grids_m.HAT_*_LAG)


def head_walk(m, facing, k):
    """the head's rows for walk frame k: the body's own head, with the hem's lagging variant where the body has one"""
    return head_rows(m, facing, (HEM_LAG_E if facing in 'EW' else HEM_LAG)[k])


def head_rows(m, facing, lag, kind='LAG'):
    """the head part at rest, or with its hem's lagging variant: HEM_<F>_LAG (the walk's) or HEM_<F>_BR (the breath's
    held ends) replaces the head's last rows; a (first row, rows) pair replaces the rows from that row on and may run
    longer than the head (a tip that hangs below the head part's last row)"""
    x0, y0, rows = getattr(m, 'HEAD_' + facing)
    rows = C.part(rows)
    hem = getattr(m, 'HEM_%s_%s' % (facing, kind), None)
    if hem and lag:
        if isinstance(hem, tuple):
            h = C.part(hem[1])
            # round 6: a tip that swings out past the head part's FIRST column (side on facing E, out behind her): the
            # variant names how many columns it is typed wider on the left (first row, rows, left columns); the head's
            # rows are padded on the left and the part placed that many columns left, so no pixel of the head moves
            if len(hem) > 2 and hem[2]:
                rows = ['.' * hem[2] + r for r in rows]
                x0 -= hem[2]
            # round 4: a tuft that swings out past the head part's last column (the variant typed wider): the head's
            # rows padded with empty columns on the right (x0 unchanged, so no pixel moves)
            if len(h[0]) > len(rows[0]):
                rows = [r + '.' * (len(h[0]) - len(r)) for r in rows]
            assert len(h[0]) == len(rows[0]), facing
            rows = rows[:hem[0]] + h
        else:
            h = C.part(hem)
            rows = rows[:len(rows) - len(h)] + h
    return x0, y0, rows


def chars_of(layers):
    return C.compose(layers)


def build(b):
    return {n: chars_of(L) for n, L in frames(b).items()}


def check():
    bad = 0
    for b in BODIES:
        fr = build(b)
        allc = set()
        for n, ch in fr.items():
            pr = C.lint(ch)
            allc |= set(C.colours(ch, C.PAL[b]))
            if pr:
                bad += 1
                print(b, n, 'edge', [(x, y, c) for _, x, y, c in pr][:12])
            ys, xs = np.nonzero(ch != '.')
            if ys.max() > 63 or ys.min() < 0:
                print(b, n, 'out of frame')
        print(b, 'frames', len(fr), 'colours (all frames)', len(allc))
        bad += check_tools(b)
    return bad


def gif(frames_rgba, path, ms=110, scale=4, bg=(58, 56, 62)):
    ims = []
    for a in frames_rgba:
        im = Image.new('RGB', (a.shape[1], a.shape[0]), bg)
        im.paste(Image.fromarray(a, 'RGBA'), (0, 0), Image.fromarray(a, 'RGBA'))
        ims.append(im.resize((im.width * scale, im.height * scale), Image.NEAREST))
    ims[0].save(path, save_all=True, append_images=ims[1:], duration=ms, loop=0, disposal=2)


def write(outdir):
    os.makedirs(outdir, exist_ok=True)
    for b in BODIES:
        fr = build(b)
        rgba = {n: C.render(ch, C.PAL[b]) for n, ch in fr.items()}
        for n, a in rgba.items():
            C.save(a, os.path.join(outdir, '%s_%s.png' % (b, n)))
        for f in ('S', 'E'):
            walk = [rgba['walk_%s_%d' % (f, k + 1)] for k in range(8)]
            C.sheet([rgba['idle_' + f]] + walk, 9).save(os.path.join(outdir, '%s_walk_%s_strip_1x.png' % (b, f)))
            C.sheet([rgba['idle_' + f]] + walk, 9, scale=4).save(os.path.join(outdir, '%s_walk_%s_strip_4x.png' % (b, f)))
            gif(walk, os.path.join(outdir, '%s_walk_%s.gif' % (b, f)))


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        sys.exit(1 if check() else 0)
    elif sys.argv[1] == 'frames':
        write(sys.argv[2])
