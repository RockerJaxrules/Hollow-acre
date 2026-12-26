#!/usr/bin/env python3
"""creatures_clips.py: the creatures' clips, put together from the parts typed in creatures_f.py.

    python3 -I creatures_clips.py check     every frame (lint, colours, lone pixels, no frame twice running) and every walk's planted feet
    python3 -I creatures_clips.py install     the game's pictures (spr/v3/creatures/*.png) and the table between the two marks in
                                              src/creatures3.js: where each picture is, the clips' times and ground, the candle
A frame is (parts, ms): parts as in creatures.py, each with an optional last dict: flip (the part mirrored in its cell, its lit and
half letters changing places so the light stays at the left), swap (letters for letters), lean (each row one pixel further over
than the last, up to that many), swing (row, row, n: hung from the first row, n pixels over by the second), drop (row, n: a sleeve seen
from the front, n rows longer at that row as the arm comes toward us, or shorter), lift (that many rows of the leg folded away above the paw). Where a leaned leg leaves a pixel
open to the outside, that pixel turns to outline (Tuck's legs, the Hollow's sleeves and hem: shut()).
TRACK: the ground covered from each frame to the next, in px. The engine plays a walk by the ground covered, so a planted foot
stays where it is put; check() measures it on the drawn legs.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import creatures as K
import creatures_f as G
import creatures_w as W

TAB = {'hollow': G.HOLLOW, 'crow': G.CROW, 'tuck': G.TUCK, 'hen': G.HEN, 'cow': G.COW, 'goat': G.GOAT, 'sheep': G.SHEEP, 'horse': G.HORSE, 'doe': G.DEER, 'stag': G.DEER}
TAB.update(W.PARTS)                            # the small ones: creatures_w.py, their drawings and their clips
K.CELL.update({k: a['cell'] for k, a in W.ANIMALS.items()})
K.GLINT.update({k: set(a['glint']) for k, a in W.ANIMALS.items()})
LR = {'w': 'v', 'v': 'w'}                      # a stick mirrored: the lit letter back to the left
FAR = {'w': 'v', 'v': 'u'}                     # the far stick, a step darker
NEAR = {'v': 'w', 'u': 'v'}


def draw(who, parts):
    w, h, _, _ = K.CELL[who]
    c = np.full((h, w), '.', dtype='<U1')
    for name, dx, dy, *rest in parts:
        clip = next((r for r in rest if isinstance(r, tuple)), None)
        op = next((r for r in rest if isinstance(r, dict)), {})
        segs = [(y, x, t) for y, x, t in K.read(TAB[who][name], name) if not clip or clip[0] <= y <= clip[1]]
        if op.get('flip'):
            segs = [(y, w - x - len(t), ''.join(LR.get(q, q) for q in t[::-1])) for y, x, t in segs]
        if op.get('lift'):                      # rows taken out just above the paw (its last three)
            ys = sorted({s[0] for s in segs})
            gone = ys[-3 - op['lift']:-3]
            segs = [(y - (op['lift'] if y > gone[-1] else 0), x, t) for y, x, t in segs if y not in gone]
        if op.get('drop'):                      # longer: that row again and again; shorter: the rows up to it left out
            y0, n = op['drop']
            segs = [(y + (n if y > y0 else 0), x, t) for y, x, t in segs if not y0 + n < y <= y0] + [(y + j, x, t) for y, x, t in segs if y == y0 for j in range(1, n + 1)]
        if op.get('lean'):
            n, y0, y1 = op['lean'], min(s[0] for s in segs), max(s[0] for s in segs) - 1
            most = max(1, abs(n) / (y1 - y0))       # (a longer reach than the leg has rows: more than a pixel a row)
            segs = [(y, x + (1 if n > 0 else -1) * min(int((y - y0) * most + .5), abs(n)), t) for y, x, t in segs]
        if op.get('swing'):
            y0, y1, n = op['swing']
            segs = [(y, x + int(round(n * min(1, max(0, (y - y0) / (y1 - y0))))), t) for y, x, t in segs]
        K.stamp(c, segs, dx, dy, swap=op.get('swap'))
    return c


def shut(c, top=29, edge=frozenset('o')):
    """an open pixel of a leaned leg, or of a swung sleeve or hem, becomes outline"""
    for _, x, y, ch in C.lint(c, edge_ok=set(edge)):
        if y >= top:
            c[y, x] = 'o'
    return c


# ================================================================================================ THE HOLLOW
# It walks as it hangs: the sticks do all the work, the coat and the head go along above them, one arm is held out as if the bar
# were still in it and only comes down as that side falls back. Eight frames, frame 0 the close step of the stills. One leg's round:
# 0 set down in front, 1 2 3 under the body and behind, 4 pushing off, 5 folded up behind, 6 passing, 7 reaching.
FOOT = (165, 172)                                # leg_E's own foot
SIDE = {0: [('stepleg_E', 0, 0), ('leg_E', 15, 0, FOOT)], 1: [('walk1_E', 0, 0), ('leg_E', 8, 0, FOOT)], 2: [('walk2_E', 0, 0), ('leg_E', 0, 0)],
        3: [('walk3_E', 0, 0), ('leg_E', -7, 0, FOOT)], 4: [('stepfar_E', 0, 0, {'swap': NEAR})], 5: [('walk5_E', 0, 0)],
        6: [('walk6_E', 0, 0), ('leg_E', 7, -6, FOOT)], 7: [('walk7_E', 0, 0), ('leg_E', 13, -4, FOOT)]}
FOOT_X = {0: 15, 1: 8, 2: 0, 3: -7, 4: -15}      # where the planted foot is, side on, phase by phase


def also(p, **more):
    """the part with more options"""
    op = dict(next((r for r in p if isinstance(r, dict)), {}))
    for k, v in more.items():
        op[k] = {**{a: v.get(b, b) for a, b in op.get(k, {}).items()}, **{a: b for a, b in v.items() if a not in op.get(k, {})}} if k == 'swap' else v
    return tuple(r for r in p if not isinstance(r, dict)) + (op,)


def side_leg(phase, f, far):
    L = SIDE[phase]
    if far:
        L = [also(p, swap=FAR) for p in L]
    if f == 'W':
        L = [(p[0], -p[1]) + also(p, flip=True)[2:] for p in L]
    return L


# the arms hang and swing against the legs, the hem comes after: ARM how far forward the near arm's hand is (the far one's goes the
# other way), HEM how far the coat's ragged edge hangs back, BOB how far the body sinks as a foot is set down
ARM = (-8, -6, 0, 5, 8, 6, 0, -5)
HEM = (0, -2, -3, -1) * 2
BOB = (1, 0, -1, 0) * 2
FAR_CLOTH = {'d': 'c', 'c': 'b', 'b': 'a'}
FAR_BONE = {'q': 't', 't': 's'}


def hollow_walk(i, f):
    if f in 'EW':
        e, arm, by = 1 if f == 'E' else -1, ARM[i], BOB[i]
        cloth, hand, x = 'arm_' + f, 'hand_' + f, 3 * e
        out = 9 if arm < -6 else -arm          # (the arm coming forward goes further than the one going back)
        far = [(hand, x + (4 + out) * e, by - 1 - (out > 6), {'swap': FAR_BONE}), (cloth, x + 3 * e, by - 1, {'swap': FAR_CLOTH, 'swing': (76, 126, (out + 1) * e)})]
        near = [(hand, x + arm * e, by - (abs(arm) > 6)), (cloth, x, by, {'swing': (76, 126, arm * e)})]
        return (side_leg((i + 4) % 8, f, True) + side_leg(i, f, False) + [('neck_' + f, (k - 3) * e, 0, (y0, y1)) for y0, y1, k in K.POLE] + far
                + [('coat_' + f, x, by, {'swing': (96, 142, HEM[i] * e)})] + near + [('head_' + f, 7 * e, by), ('stem_S' if f == 'E' else 'stem_N', 14 * e, by - 2)])
    if f == 'S':
        return hollow_walk_S(i)
    return hollow_walk_N(i)


# toward us and away the ground is foreshortened by nothing (the camera looks straight down on it), but a stick can only be so long: the
# feet cover 13 px from front to back, so the walk covers 26 px a round this way and 60 side on
FRONT = {0: ('stepleg_S', 0, 0), 1: ('stepleg_S', 0, -3), 2: ('leg_R', 0, -4), 3: ('stepfar_S', 0, 3), 4: ('stepfar_S', 0, 0), 5: ('stepfar_S', 0, -3), 6: ('leg_R', 0, -8), 7: ('stepleg_S', 0, -5)}


def front_leg(phase, right):
    """toward us. right: the stick at the viewer's right"""
    n, dx, dy = FRONT[phase]
    if n == 'stepfar_S':                         # typed at the viewer's left
        return (n, 0, dy, {'swap': NEAR, 'flip': right})
    if n == 'leg_R':
        return ('leg_R' if right else 'leg_L', 0, dy)
    return (n, 0, dy, {'flip': not right})


SWING = (3, 2, 0, -2, -3, -2, 0, 2)              # over: the arm across from the forward leg comes forward with it, in and down; the other out and up
DROP = (5, 4, 0, -4, -5, -4, 0, 4)               # and how much longer the sleeve that comes toward us is


def hollow_walk_S(i):
    k, d, late, by, sway = SWING[i], DROP[i], SWING[i - 1], BOB[i] + 1, (-1, -1, 0, 1, 1, 1, 0, -1)[i]      # the hem hears of it a frame later
    A, B = front_leg(i, True), front_leg((i + 4) % 8, False)
    return (([B, A] if i in (6, 7, 0, 1) else [A, B]) + [('collar_back', 0, by), ('neck', 0, 0), ('coat_S', 0, by, {'swing': (96, 142, -late)}),
            ('hand_L', k, by + d), ('hand_R', k, by + 2 - d), ('arm_L', 0, by, {'swing': (80, 126, k), 'drop': (120, d)}), ('arm_R', 0, by, {'swing': (80, 126, k), 'drop': (120, -d)}),
            ('head_S', sway, by), ('stem_S', sway, by)])


def hollow_reach_S(i):
    """the last steps toward us (i: 7, 0 or 1 of the walk): one shoulder down, the head low, and the claw coming: a drawing of the arm and the
    hand for each, longer, lower and bigger"""
    if i == 0:
        return K.hollow_parts('step', 'S')
    A, B = front_leg(i, True), front_leg((i + 4) % 8, False)
    return ([B, ('collar_back', -2, 4), ('neck', -2, 0, (54, 70)), ('coat_step_S', 0, 0), A, ('hand_R', 2, 8), ('arm_R', 2, 6),
             ('steparm_L%d' % i, 0, 0)] + [(n.replace('claw', 'claw%d' % i), x, y, *r) for n, x, y, *r in K.CLAW] + K.tilt('head_S', 'stem_S', -3, 8))


BACK = {0: ('stepfar_N', 0, 0), 1: ('stepfar_N', 0, 3), 2: ('leg_L', 0, -4), 3: ('stepleg_N', 0, -2), 4: ('stepleg_N', 0, 0), 5: ('stepleg_N', 0, -5), 6: ('leg_L', 0, -8), 7: ('stepfar_N', 0, -3)}


def back_leg(phase, right):
    """away from us. right: the stick at the viewer's right"""
    n, dx, dy = BACK[phase]
    if n == 'stepfar_N':                         # typed at the viewer's right
        return (n, 0, dy, {'swap': NEAR, 'flip': not right})
    if n == 'leg_L':
        return ('leg_R' if right else 'leg_L', 0, dy)
    return (n, 0, dy, {'flip': right})


def hollow_walk_N(i):
    k, d, late, by, sway = SWING[i], DROP[i], SWING[i - 1], BOB[i] + 1, (1, 1, 0, -1, -1, -1, 0, 1)[i]
    return ([back_leg(i, True), back_leg((i + 4) % 8, False), ('neck', 0, 0), ('coat_N', 0, by, {'swing': (96, 142, late)}),
             ('hand_L', k, by - d), ('hand_R', k, by + 2 + d), ('arm_L', 0, by, {'swing': (80, 126, k), 'drop': (120, -d)}), ('arm_R', 0, by, {'swing': (80, 126, k), 'drop': (120, d)}),
             ('head_N', sway, by - 2), ('stem_N', sway, by - 2)])


# standing: dead still. The hunt uses frame 0 and nothing else; the rest is for the story's scenes, never for the game's own
# standing: a finger draws in and lets go; much later the head goes over, one pixel at a time, and stays there, and comes back
HALF = ((0, 26, 1), (27, 60, 0))


def hollow_idle(i, f):
    still = K.hollow_parts('stand', f)
    if i == 1:
        n = {'S': 'hand_L', 'N': 'hand_L', 'E': 'hand_E', 'W': 'hand_W'}[f]
        return [((n + '2',) + p[1:] if p[0] == n else p) for p in still]
    if i in (2, 3):
        if f in 'SN':
            dy = 0 if f == 'S' else -2
            t = [(p if p[0].startswith('headtilt') is False else None) for p in K.tilt('head_' + f, 'stem_' + f, 0, dy, HALF if i == 2 else K.TILT)]
            return still[:-2] + (t if i == 2 else K.tilt('head_' + f, 'stem_' + f, 0, dy)) if i == 3 else still[:-2] + [p for p in t if p]
        e = 1 if f == 'E' else -1
        return still[:-2] + [('head_' + f, e * (i - 1), i - 1), (still[-1][0], still[-1][1] + e * (i - 1), still[-1][2] + i - 1)]
    return still


IDLE_MS = (2600, 260, 180, 1900)                 # still, the finger, the head going over, the head over

# off its post, for the story's scenes: the head comes up; the candle lights; one arm is out of its rope; it stands in front of the
# post; it steps. Going back on it is the same, backwards. The post it leaves is a drawing of its own
BARE = [('upright', 0, 0), ('mound', 0, 0), ('bare_top', 0, 0), ('bar', 0, 0), ('backpost', 0, 0, (73, 81)), ('ropes_loose', 0, 0)]


def hollow_off(i):
    if i == 0:
        return K.hollow_parts('post', 'S')
    if i in (1, 2):
        return K.hollow_parts('lane', 'S')
    if i == 3:                                   # its right arm down out of the rope, the other still tied
        L = [p for p in K.hollow_parts('lane', 'S') if p[0] not in ('posthand_L', 'sleeve_L', 'ropes_S')]
        k = [p[0] for p in L].index('coat_S') + 1
        return L[:k] + [('ropes_loose', 0, 0, (73, 89)), ('hand_L', 0, 0), ('arm_L', 0, 0)] + L[k:]
    if i == 4:
        return BARE + K.hollow_parts('stand', 'S')
    return BARE


OFF_MS = (900, 700, 500, 420, 600, 0)
OFF_DAY = (0, 1)                                 # the frames with the candle out

# ================================================================================================ the crow
CROW = {
    'perch': [([('legs', 0, 0), ('perch', 0, -1), ('head_R', 0, -1)], 900)],
    'look': [(K.CROW_POSES['turned'], 900)],
    'peck': [([('legs', 0, 0), ('perch', 0, -1), ('head_P', 0, 0)], 90), ([('peck', 0, 0)], 130), ([('legs', 0, 0), ('perch', 0, -1), ('head_P', 0, 0)], 90)],
    'hop': [([('legs', 0, 0), ('perch', 0, 0), ('head_R', 0, 0)], 80), ([('legs', 0, -4), ('perch', 0, -5), ('head_R', 0, -5)], 110), ([('legs', 0, 0), ('perch', 0, 0), ('head_R', 0, 0)], 80)],
    'fly': [(K.CROW_POSES[p], 100) for p in ('fly0', 'fly1', 'fly2', 'fly1')],
}
CROW['off'] = [([('crouch', 0, 0)], 140), ([('legs_push', 0, 0), ('perch', 0, -2), ('head_R', 0, -2), ('wing_half', 0, -2)], 80), (K.CROW_POSES['fly0'], 90), (K.CROW_POSES['fly2'], 100), (K.CROW_POSES['fly0'], 90)]
CROW_LIFT = {'off': (0, 0, 5, 12, 17), 'hop': (0, 0, 0)}        # how high the engine carries it, frame by frame
CROW_TRACK = {'hop': (0, 6, 0)}


def frames(who, clip, f):
    """[(letters, palette, ms)]"""
    if who == 'hollow':
        if clip == 'walk':
            return [(shut(draw(who, hollow_walk(i, f)), 70), G.HOLLOW_PAL, 170) for i in range(8)]
        if clip == 'reach':
            return [(draw(who, hollow_reach_S(i)), G.HOLLOW_PAL, 170) for i in (7, 0, 1)]
        if clip == 'idle':
            return [(draw(who, hollow_idle(i, f)), G.HOLLOW_PAL, IDLE_MS[i]) for i in range(4)]
        if clip == 'off':
            return [(draw(who, hollow_off(i)), G.HOLLOW_DAY if i in OFF_DAY else G.HOLLOW_PAL, OFF_MS[i]) for i in range(6)]
    if who == 'crow':
        return [(draw(who, p), G.CROW_PAL, ms) for p, ms in CROW[clip]]
    if who == 'hen':
        return [(draw(who, p), G.HEN_PAL, ms) for p, ms in HEN[clip][f]]
    if who == 'cow':
        return [(shut(draw(who, p), 36, G.COW_EDGE), G.COW_PAL, ms) for p, ms in COW[clip][f]]
    if who == 'goat':
        return [(shut(draw(who, p), 32, G.GOAT_EDGE), G.GOAT_PAL, ms) for p, ms in GOAT[clip][f]]
    if who == 'sheep':
        return [(shut(draw(who, p), 32, G.SHEEP_EDGE), G.SHEEP_PAL, ms) for p, ms in SHEEP[clip][f]]
    if who == 'horse':
        return [(seal(draw(who, p), G.HORSE_EDGE, 44, 44)[0], G.HORSE_PAL, ms) for p, ms in HORSE[clip][f]]
    if who in ('doe', 'stag'):
        return [(seal(draw(who, p), G.DEER_EDGE, 48, 56)[0], G.DEER_PAL, ms) for p, ms in {'doe': DOE, 'stag': STAG}[who][clip][f]]
    if who in W.ANIMALS:
        a = W.ANIMALS[who]
        return [(seal(draw(who, p), set(a['edge']), a['cell'][2] + 4, a['cell'][3] - 4)[0], a['pal'], ms) for p, ms in a['clips'][clip][f]]
    return [(draw(who, p) if clip in ('bowl', 'empty') else seal(draw(who, p))[0], G.TUCK_PAL, ms) for p, ms in TUCK[clip][f]]


# ================================================================================================ Tuck
# an old dog. Side on he walks on four beats (near hind, near fore, far hind, far fore), 2 px a frame; he trots on two, a pair of legs across the
# body at a time, 6 px a frame. Each leg is a drawing for each beat: 'pace' 0 to 4 on the ground, 5 to 7 lifted, 'trot' 0 to 2 on the ground, 3 to 5
# lifted. The ear and the tail follow a beat behind the head. Toward us and away he covers 2 px a frame too: a planted paw goes under him, up the
# picture or down it, a lifted one comes back; the chest or the rump stands in front of the tops of the legs
def ear(h, lag):
    return [('ear_E', 0, h, (15, 18)), ('ear_E', 0, lag, (18, 25))]


def tuck_E(tail='tail_E', h=0):
    """standing side on; h: the head up (-1)"""
    return [('troth1', 5, 0), ('trotf1', -2, 0), (tail, 0, -1), ('body_E', 0, -1), ('hip_E', 0, -1), ('trotH1', 0, 0), ('trotF1', 0, 0), ('bare_E', 0, 1 + h), ('ear_E', 0, 1 + h)]


def tuck_S(h=0):
    return [('wag_S', 0, 0), ('hindL_S', 0, 0), ('hindR_S', 0, 0), ('foreL_S', 0, 0), ('foreR_S', 0, 0), ('chest_S', 0, 0), ('face_S', 0, h)]


def tuck_N(tail='tailmid_N', h=0):
    return [('foreL_N', 0, 0), ('foreR_N', 0, 0), ('hindL_N', 0, 0), ('hindR_N', 0, 0), ('neck_N', 0, 0), ('head_N', 0, h), ('rump_N', 0, 0), (tail, 0, 0)]


def pace_E(i, body):
    """the walk's legs side on, under and over the body"""
    return [('paceh%d' % ((i + 4) % 8), 1, 0), ('pacef%d' % ((i + 2) % 8), 0, 0)] + body + [('paceH%d' % (i % 8), 0, 0), ('paceF%d' % ((i + 6) % 8), 0, 0)]


def walk_E(i):
    n = (0, 1, 1, 0)                                # the head nods, the ear and the tail a beat later
    return pace_E(i, [('tail_E', 0, (0, -1, -1, 0)[i % 4]), ('body_E', 0, -1), ('hip_E', 0, -1)]) + [('bare_E', 0, n[i % 4])] + ear(n[i % 4], n[i % 4 - 1])


def trot_E(i):
    b, s = (-1, 0, -2)[i % 3], (i + 3) % 6          # down over the planted pair, up off the ground between
    return [('troth%d' % i, -2, 0), ('trotf%d' % s, 1, 0), ('tail_E', 0, (-2, -1, 0)[i % 3]), ('body_E', 0, b), ('hip_E', 0, b), ('trotH%d' % s, 0, 0), ('trotF%d' % i, 0, 0),
            ('bare_E', 0, 1 + b), (('earback_E', 'ear_E', 'earfwd_E')[i % 3], 0, 1 + b)]


# where a paw is, beat by beat (px down the picture), and whether it is lifted
BEAT_S = [(2, 0), (0, 0), (-2, 0), (-4, 0), (-4, 1), (-2, 1), (1, 1), (3, 1)]
BEAT_N = [(-4, 0), (-2, 0), (0, 0), (2, 0), (1, 1), (-1, 1), (-3, 1), (-4, 1)]


def far_legs(names, gait, beats):
    """the pair further off: seen only low down, between the near ones"""
    return [(n, 0, max(-3, min(1, gait[b % 8][0] - 2 * gait[b % 8][1]))) for n, b in zip(names, beats)]


def near_leg(down, lifted, gait, b):
    d, up = gait[b % 8]
    return (lifted if up else down, 0, d)


def walk_S(i):
    b = (0, 0, -1, -1)[i % 4]
    return [('wag_S', (0, -1, -2, -1)[i // 2 % 4], b)] + far_legs(('hindL_S', 'hindR_S'), BEAT_S, (i + 5, i + 1)) + \
        [near_leg('foreL_S', 'liftL_S', BEAT_S, i), near_leg('foreR_S', 'liftR_S', BEAT_S, i + 4), ('chest_S', 0, b), ('face_S', 0, -1 if i % 4 == 0 else 0)]


def legs_N(i):
    return far_legs(('foreL_N', 'foreR_N'), BEAT_N, (i + 4, i)) + [near_leg('hindL_N', 'hliftL_N', BEAT_N, i), near_leg('hindR_N', 'hliftR_N', BEAT_N, i + 4)]


def walk_N(i):
    b = (0, 0, -1, -1)[i % 4]
    return legs_N(i) + [('neck_N', 0, b), ('head_N', 0, (-1, 0, 0, -1)[i % 4]), ('rump_N', 0, b), (('tail_N', 'tailmid_N', 'tailleft_N', 'tailmid_N')[i // 2 % 4], 0, b)]


SIT_E = [('sittail_E', 0, 0), ('sitfar_E', 0, 0), ('sit_E', 0, 0), ('head_E', -3, -3)]
SIT_S = [('sit_S', 0, 0), ('faceup_S', 0, -6)]
LIE = [('lie_E', 0, 0), ('liecollar_E', 0, 0), ('head_E', 0, 11), ('lid_E', 0, 11)]
BREATH_E = [('lie_E', 0, -1, (24, 30)), ('lie_E', 0, 0, (30, 37))]
UP_E = [('lie_E', 0, 0), ('watchneck_E', 0, 0), ('head_E', 0, 6)]                       # down, his head still up
# on the way down: the sitting dog with four rows out of his legs
CROUCH_E = [(p[0], p[1], p[2] + 4) + (({'drop': (33, -4)},) if p[0] in ('sit_E', 'sitfar_E') else ()) for p in SIT_E if p[0] != 'sittail_E'] + [('sittail_E', 0, 0)]
CROUCH_S = [('sit_S', 0, 4, {'drop': (33, -4)}), ('faceup_S', -2, -1)]
LIE_S = [('lie_S', 0, 0), ('liecollar_S', 0, 0), ('headlie_S', -6, 0)]
BREATH_S = [('lie_S', 0, -1, (18, 23)), ('lie_S', 0, 0, (23, 37))] + LIE_S[1:]


def awake(parts):
    """lying facing us, on watch: the head up off the paws, clear of the back, the collar across his chest"""
    return parts[:-2] + [('forelie_S', 0, 2, (29, 33)), ('forelie_S', 0, 0, (36, 37)), ('faceup_S', -6, 4)]


def nod(parts, d=1):
    return [((p[0], p[1], p[2] + d) if p[0].startswith(('head', 'face')) else p) for p in parts]


def eat(*head, wag='tail_E'):
    return tuck_E(wag)[:-2] + [('bowl_back', 0, 0)] + list(head) + [('bowl_front', 0, 0)]


LEAN = [('lean_S', 0, 0), ('headlean_S', 0, 0)]             # he sits against her leg, and his head tips over into her
LEAN_W = [('leanW_S', 0, 0), ('headleanW_S', 0, 0)]        # the other way: a drawing of its own, for the light
EAT, EAT2 = eat(('eat_E', 0, 0)), eat(('eat_E', 0, 0, (17, 22)), ('eat_E', 0, 1, (21, 22)), ('eat_E', 0, 2, (22, 33)), wag='tailmid_E')
HALFWAY = eat(('halfcollar_E', 0, 0), ('head_E', 0, 5), wag='tail_E')
LOOK, LOOK2 = eat(('head_E', 0, 2), wag='tailmid_E'), eat(('head_E', 0, 1))         # he stops, and looks up


def dig(i):
    """rump up, nose down in the hole: one forepaw out and the other raked back, and the soil goes out behind him"""
    a = i % 2
    return [('pile%d_E' % (1 + (i > 2)), 0, 0), ('hole_E', 0, 0), ('digfar_E', 0, 0), ('digback%d_E' % (a + 1), 0, 0), ('digbody_E', 0, 0), ('digfore%d_E' % (a + 1), 0, 0), ('dighead_E', 0, 0), ('clods%d_E' % (2 - a), 0, 0)]


def leaf(parts):
    """a long green corn leaf in his mouth: heads of their own, the jaw open round it. From behind only its two ends show"""
    out = []
    for p in parts:
        out += [('leafends_N',) + p[1:], p] if p[0] == 'head_N' else [('leafhead' + p[0][4:],) + p[1:]] if p[0] in ('bare_E', 'face_S') else [] if p[0] == 'ear_E' else [p]
    return out


# braced, his forelegs out in front of him, his weight back and his tail down: he won't go on. From behind it is only the tail
def wary(h=0):
    return [('waryfar_E', 0, 0), ('warytail_E', 1, 0), ('warybody_E', 0, 0), ('bare_E', 0, 5 + h), ('earback_E', 0, 5 + h)]


def growl_N(h, legs=()):
    return [('growlhead2_N', 0, h)] + list(legs) + [('growlrump_N', 0, 0, (13, 30)) if legs else ('growlrump_N', 0, 0), ('stiff_N', 0, 0)]


GROWL = [('growllow_E', 0, 0), ('spikes_E', 0, 0), ('growlheadlow_E', 0, 3)]
GROWL2 = [('growllow_E', 0, 0, (30, 37)), ('growllow_E', 0, 1, (12, 29)), ('spikes_E', 0, 1), ('growlheadlow_E', 0, 4)]


def back_E(i):
    """growling and going backward, a foot at a time: the walk's legs the other way round, 2 px a frame"""
    return pace_E(-i % 8, [('growllow_E', 0, 0, (12, 28)), ('gbelly_E', 0, 0)]) + [('gtag_E', 0, 0), ('spikes_E', 0, 0), ('growlheadlow_E', 0, 3)]


TUCK = {
    'stand': {'S': [(tuck_S(), 900), (tuck_S(-1), 900)], 'E': [(tuck_E(), 900), (tuck_E(h=-1), 900)], 'N': [(tuck_N('tail_N'), 900), (tuck_N('tail_N', -1), 900)]},
    'tail': {'E': [(tuck_E(t), ms) for t, ms in (('tail_E', 160), ('tailmid_E', 130), ('tailup_E', 160), ('tailmid_E', 130))],
             'N': [(tuck_N(t), ms) for t, ms in (('tail_N', 150), ('tailmid_N', 110), ('tailleft_N', 150), ('tailmid_N', 110))]},
    'walk': {'E': [(walk_E(i), 120) for i in range(8)], 'S': [(walk_S(i), 120) for i in range(8)], 'N': [(walk_N(i), 120) for i in range(8)]},
    'trot': {'E': [(trot_E(i), 90) for i in range(6)]},
    'sit': {'E': [(tuck_E(), 160), ([('farfore_E', 0, 0), ('tail_E', 1, 6), ('crouch_E', 0, 0), ('fore_E', 0, 0), ('head_E', -1, 0)], 160), (SIT_E, 1200), (nod(SIT_E), 1200)],
            'S': [(tuck_S(), 160), (SIT_S, 1200), ([('sitneck_S', 0, 0)] + nod(SIT_S, -1), 1200)]},
    'lie': {'E': [(SIT_E, 240), (CROUCH_E, 180), (UP_E, 240), (LIE, 1600), (BREATH_E + LIE[1:], 1500)],
            'S': [(SIT_S, 240), (CROUCH_S, 180), ([('lie_S', 0, 0), ('forelie_S', 0, 0), ('faceup_S', -6, 2)], 240), (LIE_S, 1600), (BREATH_S, 1500)]},
    'eat': {'E': [(EAT, 220), (EAT2, 180), (EAT, 220), (EAT2, 180), (HALFWAY, 150), (LOOK, 700), (LOOK2, 260), (HALFWAY, 150)]},
    'lean': {'E': [(SIT_S, 220), (SIT_S[:-1] + [('headlean_S', -4, -2)], 220), (LEAN, 1800), (LEAN[:1] + nod(LEAN[1:], -1), 1500)],
             'W': [(SIT_S, 220), (SIT_S[:-1] + [('headleanW_S', 4, -2)], 220), (LEAN_W, 1800), (LEAN_W[:1] + nod(LEAN_W[1:], -1), 1500)]},
    'bowl': {'E': [([('bowl_back', 0, 0), ('bowl_front', 0, 0)], 1000)]}, 'empty': {'E': [([('bowl_empty', 0, 0), ('bowl_front', 0, 0)], 1000)]},
    'watch': {'E': [(UP_E + [('awake_E', 0, 6)], 1600), (BREATH_E + UP_E[1:] + [('awake_E', 0, 6)], 1500)],
              'S': [(awake(LIE_S), 1600), (awake(BREATH_S), 1500)]},
    'leaf': {'S': [(leaf(tuck_S(h)), 900) for h in (0, -1)], 'E': [(leaf(tuck_E(h=h)), 900) for h in (0, -1)], 'N': [(leaf(tuck_N(h=h)), 900) for h in (0, -1)]},
    'wary': {'E': [(wary(), 1100), (wary(-1), 900)], 'N': [(tuck_N('warytail_N', 1), 1100), (tuck_N('warytail_N'), 900)]},
    'back': {'E': [(back_E(i), 120) for i in range(8)], 'N': [(growl_N((0, 0, 1, 1)[i % 4], legs_N(-i % 8)), 120) for i in range(8)]},
    'thump': {'E': [(LIE + [('lietail_E', 0, 0)], 460), (LIE + [('lietail2_E', 0, 0)], 300)]},      # flat, chin on his paws, the tail on the boards
    'dig': {'E': [(dig(i), 700 if i == 6 else 120) for i in range(7)]},      # and stops, to listen
    'growl': {'E': [(GROWL, 200), (GROWL2, 140)],      # the shoulders sink, the head comes on, the hackles rise
              'S': [([('growlbody_S', 0, 0), ('growl_S', 0, dy)], ms) for dy, ms in ((2, 200), (3, 140))],
              'N': [(growl_N(dy), ms) for dy, ms in ((0, 200), (1, 140))]},
}
TUCK['leafwalk'] = {f: [(leaf(p), ms) for p, ms in TUCK['walk'][f]] for f in 'SEN'}      # his walk, with the leaf


def seal(c, edge=G.TUCK_EDGE, right=30, low=28):
    """fur that meets the outside where two parts end gets its outline there: lit from above and from the left, else (and right of or below these) in the shade"""
    n = 0
    for _, x, y, _ in C.lint(c, edge_ok=edge):
        up, left = y == 0 or c[y - 1, x] == '.', x == 0 or c[y, x - 1] == '.'
        c[y, x] = 'q' if (up and x < right or left) and y < low else 'o'
        n += 1
    return c, n


# ================================================================================================ the hens
# they hold their heads still and step up to them. 'caught': stopped mid-step, one foot up, the neck stretched, her face to you; she has no back view
# of it, and going away she's caught side on. The script's hens move only when you aren't looking, and this is what you find when you do
def hen(f, legs, body=None, head=None, bx=0, by=0, hx=0, hy=0):
    """legs: [(part, dx)]; the body over them, the head over the body, except from behind, where the raised tail stands in front of her head"""
    b, h = [(body or 'body_' + f, bx, by)], [(head or 'head_' + f, bx + hx, by + hy)]
    return [(n, x, 0) for n, x in legs] + ([('cap', bx, by)] if f == 'E' and not body and (hx, hy) != (0, 0) and hx < 1 else []) + (h + b if f == 'N' else b + h)


STOOD, BOTH = [('farE', 12), ('nearE', 8)], [('footL_S', 0), ('footR_S', -1)]
WINDUP, BOW, LAND = hen('E', STOOD, hx=-2, hy=-1), [('farE', 10, 0), ('nearE', 7, 0), ('bow1', 0, 0)], [('tallFar', 11, 0), ('tall', 8, 0), ('bow2', 0, 0)]


def toward(f):
    """to us and away: a foot up, and all of her a pixel over the one that's down"""
    return [(hen(f, BOTH), 110), (hen(f, [('footL_S', 0), ('upR_S', -1)], bx=-1), 110), (hen(f, BOTH), 110), (hen(f, [('upL_S', 0), ('footR_S', -1)], bx=1), 110)]


HEN = {
    'stand': {f: [(hen(f, STOOD if f == 'E' else BOTH), 1600), (hen(f, STOOD if f == 'E' else BOTH, hy=-1), 260)] for f in 'ESN'},
    # her head stays where it is over the ground, 3 px back in 1 and 3, and is thrown forward again; a planted foot goes back 3 px a frame, as the ground does
    'walk': {'E': [(hen('E', [('farE', 7), ('nearE', 12)], hx=1), 110), (hen('E', [('farUp', 12), ('nearE', 9)], hx=-2), 110),
                   (hen('E', [('farE', 13), ('nearE', 6)], hx=1), 110), (hen('E', [('farE', 10), ('nearUp', 13)], hx=-2), 110)], 'S': toward('S'), 'N': toward('N')},
    'peck': {'E': [(WINDUP, 260), (BOW, 70), (LAND, 140), (BOW, 90), (LAND, 240)]},
    'caught': {'E': [(hen('E', [('raised', 14), ('tiptoe', 8)], head='alert_E', by=-2), 1000)], 'S': [(hen('S', [('tiptoe_S', 0), ('raised_S', 13)], head='alert_S', by=-2), 1000)]},
    'roost': {f: [([('roost_' + f, 0, 0), (h, 0, 0)], 1500), ([('roost_' + f, 0, 0), (h, 0, 1)], 1300)] for f, h in (('E', 'tuckhead_E'), ('S', 'doze_S'))},
}
# ================================================================================================ the cow
# side on only, both ways: it is how the pens show her. She walks on four beats, exactly one hoof off the ground at a time, 2 px a frame:
# a hoof is set down 5 px in front, goes back with the ground for six frames, is folded up past the other, and reaches
COWFAR = {'A': 'C', 'B': 'D', 'C': 'D', 'k': 'K', 'i': 'K'}


def cowleg(kind, ph, far=False):
    ph %= 8
    dx, dy, op = ({'hind': 4, 'fore': -2}[kind], -2, {'swap': COWFAR}) if far else (0, 0, {})
    if ph < 6:
        return (kind, dx, dy, dict(op, swing=(36, 46, 5 - 2 * ph)))
    if ph == 6:      # clear of the leg beside it
        return (kind + 'up', dx + (-2 if kind == 'hind' else -5 if far else 2), 1 if far else 0, op)
    return (kind + 'reach', dx, dy, op)


def cowwalk(i):
    """the hip and the shoulder rise by turns as their legs come under them, and her head nods after"""
    hip, wither = int(i % 4 in (1, 2)), int(i % 4 in (0, 3))
    return [cowleg('hind', i - 4, True), cowleg('fore', i - 6, True), ('body_E', 0, 0), ('udder', 0, 0), ('hip', 0, -hip), ('withers', 0, -wither), cowleg('hind', i), cowleg('fore', i - 2),
            ('tail_E', 0, -hip, {'swing': (20, 38, (0, 1, 1, 0, 0, -1, -1, 0)[i])}), ('head_E', 0, (0, 1, 2, 1)[i % 4] - wither)]


def cowhead(head, dx, dy):
    """turned to you, her jaw throws a shade on her neck"""
    return ([('under', dx, dy)] if head[:4] == 'face' else []) + [(head, dx, dy)]


def cow(head='head_E', tail=('tail_E', 0, 0), hx=0, hy=0):
    return [('hind', 8, -2, {'swap': COWFAR}), ('fore', -5, -2, {'swap': COWFAR}), ('body_E', 0, 0), ('udder', 0, 0), ('hind', 0, 0), ('fore', 0, 0), tail] + cowhead(head, hx, hy)


def cowlie(head='head_E', hy=12):
    return [('lie_E', 0, 0), ('lielegs', 0, 0), ('lielegf', 0, 0), ('lietail', 0, 0)] + cowhead(head, 0, hy)


SWISH, SWISH2, SWISHED = ('tail_E', 0, 0, {'swing': (19, 38, -3)}), ('tail2_E', 0, 0), ('tail3_E', 0, 0)
COW = {
    'stand': {'E': [(cow(), 1300), (cow('chew_E'), 240), (cow(), 240), (cow('chew_E'), 240), (cow(tail=SWISH), 110), (cow(tail=SWISH2), 110), (cow(tail=SWISHED), 200), (cow('chew_E', SWISH2), 120), (cow('chew_E', SWISH), 120)]},
    'look': {'E': [(cow('face'), 2200), (cow('faceflick'), 150), (cow('face'), 500), (cow('faceflick', SWISH), 150)]},      # round at you, and an ear at a fly
    'graze': {'E': [(cow('graze'), 460), (cow('graze', hx=-1), 110), (cow('graze', hx=-3, hy=-1), 170), (cow('graze', hx=-1, hy=-1), 130)]},      # takes hold, tears, and comes back
    'walk': {'E': [(cowwalk(i), 150) for i in range(8)]},
    'lie': {'E': [(cowlie(), 1500), (cowlie('chew_E'), 260), (cowlie(), 260), (cowlie('chew_E'), 260)]},
    'lielook': {'E': [(cowlie('face'), 2400), (cowlie('faceflick'), 150)]},
}
# ================================================================================================ the goat
# the cow's four beats on finer legs. She is the one who looks straight at you
GOATFAR = {'A': 'C', 'B': 'D', 'C': 'D', 'L': 'B', 'P': 'Q', 'p': 'Q', 'k': 'K'}


def goatleg(kind, ph, far=False):
    ph %= 8
    dx, dy, op = ({'hind': 3, 'fore': -2}[kind], -2, {'swap': GOATFAR}) if far else (0, 0, {})
    if ph < 6:
        return (kind, dx, dy, dict(op, swing=(32, 41, 5 - 2 * ph)))
    if ph == 6:
        return (kind + 'up', dx + (-1 if kind == 'hind' else -4 if far else 1), dy + (2 if far else 0), op)
    return (kind + 'reach', dx, dy, op)


def goatwalk(i):
    return [goatleg('hind', i - 4, True), goatleg('fore', i - 6, True), ('body', 0, 0), ('tail', 0, -int(i % 4 in (1, 2))), goatleg('hind', i), goatleg('fore', i - 2), ('head', 0, (0, 1, 1, 0)[i % 4])]


def goathead(head, dx=0, dy=0):
    return ([('neck', dx, dy)] if head[:4] == 'face' else []) + [(head, dx, dy)]


def goat(head='head', dx=0, dy=0, tail='tail'):
    return [('hind', 6, -2, {'swap': GOATFAR}), ('fore', -5, -2, {'swap': GOATFAR}), ('body', 0, 0), (tail, 0, 0), ('hind', 0, 0), ('fore', 0, 0)] + goathead(head, dx, dy)


def goatlie(head='head'):
    return [('liebody', 0, 0), ('lielegs', 0, 0), ('lielegf', 0, 0), ('lietail', 0, 0)] + goathead(head, 0, 12)


GOAT = {
    'stand': {'E': [(goat(), 1100), (goat('chew'), 190), (goat(), 190), (goat('chew'), 190), (goat(), 700), (goat(tail='tail2'), 110), (goat(), 110), (goat(tail='tail2'), 110)]},
    'look': {'E': [(goat('face'), 2600), (goat('faceflick'), 130), (goat('face'), 900), (goat('faceflick'), 130)]},
    'bleat': {'E': [(goat('bleat', 0, -2), 420), (goat('bleat', 0, -1, 'tail2'), 260), (goat(), 500)]},
    'graze': {'E': [(goat('graze'), 380), (goat('graze', -1), 90), (goat('graze', -2, -1), 150)]},      # or eats what she is given, or shouldn't
    'walk': {'E': [(goatwalk(i), 130) for i in range(8)]},
    'lie': {'E': [(goatlie(), 1300), (goatlie('chew'), 210), (goatlie(), 210), (goatlie('chew'), 210)]},
    'lielook': {'E': [(goatlie('face'), 2600), (goatlie('faceflick'), 130)]},
}
# ================================================================================================ the sheep
# the same four beats, all four legs coming out from under the fleece, which rides up and down on them
SHEEPFAR = {'P': 'Q', 'k': 'K', 'p': 'Q'}


def sheepleg(kind, ph, far=False):
    ph %= 8
    dx, dy, op = ({'hind': 1, 'fore': -1}[kind], -2, {'swap': SHEEPFAR}) if far else (0, 0, {})
    if ph < 6:
        return (kind, dx, dy, dict(op, swing=(32, 40, 5 - 2 * ph)))
    if ph == 6:
        return (kind + 'up', dx + (-1 if kind == 'hind' or far else 1), dy + (2 if far else 0), op)
    return (kind + 'reach', dx, dy, op)


def sheepwalk(i):
    b = int(i % 4 in (1, 2))
    return [sheepleg('hind', i - 4, True), sheepleg('fore', i - 6, True), sheepleg('hind', i), sheepleg('fore', i - 2), ('tail', 0, -b), ('body', 0, -b), ('head', 0, (0, 0, 1, 1)[i % 4] - b)]


def sheep(head='head', dx=0, dy=0, tail='tail'):
    return [('hind', 6, -2, {'swap': SHEEPFAR}), ('fore', -6, -2, {'swap': SHEEPFAR}), ('hind', 0, 0), ('fore', 0, 0), (tail, 0, 0), ('body', 0, 0)] + goathead(head, dx, dy)


def sheeplie(head='head'):
    return [('tail', 0, 9), ('liebody', 0, 0), ('lielegh', 0, 0), ('lielegf', 0, 0), ('liechest', 0, 0)] + goathead(head, 0, 8)


SHEEP = {
    'stand': {'E': [(sheep(), 1500), (sheep('chew'), 230), (sheep(), 230), (sheep('chew'), 230), (sheep(), 900), (sheep(tail='tail2'), 120), (sheep(), 120), (sheep(tail='tail2'), 120)]},
    'look': {'E': [(sheep('face'), 2800), (sheep('faceflick'), 140)]},
    'graze': {'E': [(sheep('graze'), 360), (sheep('graze', -1), 90), (sheep('graze', -2, -1), 140)]},
    'walk': {'E': [(sheepwalk(i), 140) for i in range(8)]},
    'lie': {'E': [(sheeplie(), 1700), (sheeplie('chew'), 250), (sheeplie(), 250), (sheeplie('chew'), 250)]},
    'lielook': {'E': [(sheeplie('face'), 3000), (sheeplie('faceflick'), 140)]},
}
# ================================================================================================ Ezra's horse
# the cow's four beats on longer legs: heel first, the knee brought up and the hoof folded back under it. Her head goes down as a forefoot takes her weight
HORSEFAR = {'q': 'o', 'L': 'B', 'A': 'C', 'B': 'C', 'W': 'v', 'w': 'x', 'v': 'x', 'h': 'H'}


def horseleg(kind, ph, far=False):
    ph %= 8
    dx, dy, op = ({'hind': 3, 'fore': -1}[kind], -2, {'swap': HORSEFAR}) if far else (0, 0, {})
    if ph < 6:
        return (kind, dx, dy, (46, 66), dict(op, swing=(48, 61, 5 - 2 * ph)))
    if ph == 6:
        return (kind + 'up', dx, dy + (1 if far else 0), op)
    return (kind + 'reach', dx, dy, op)


def horsewalk(i):
    b = int(i % 4 in (1, 2))
    return [horseleg('hind', i - 4, True), horseleg('fore', i - 6, True), ('tail', 0, 1 - b, {'swing': (30, 50, (0, 1, 1, 0, 0, -1, -1, 0)[i])}), ('body', 0, 1 - b), horseleg('hind', i), horseleg('fore', i - 2),
            ('head', 0, 1 + (0, 1, 1, 0)[i % 4] - b)]


def horse(head='head', tail=0, dx=0, dy=0):
    """tail: how far its end swings out behind her"""
    return [('hind', 5, -2, (48, 66), {'swap': HORSEFAR}), ('fore', -5, -2, (48, 66), {'swap': HORSEFAR}), ('tail', 0, 1, {'swing': (28, 50, -tail)} if tail else {}), ('body', 0, 1),
            ('hind', 0, 0, (47, 66)), ('fore', 0, 0, (47, 66))] + ([('neck', 0, 1)] if head[:4] == 'face' else []) + [(head, dx, 1 + dy)]


HORSE = {
    'stand': {'E': [(horse(), 1900), (horse('headback'), 130), (horse(), 900), (horse(tail=2), 100), (horse(tail=5), 170), (horse(tail=2), 100), (horse(), 1300), (horse(dy=1), 700)]},
    'look': {'E': [(horse('face'), 2600), (horse('faceflick'), 140), (horse('face'), 900), (horse('faceflick', 3), 140)]},      # round at you, as if she had an opinion
    'graze': {'E': [(horse('graze'), 520), (horse('graze', dx=-1), 120), (horse('graze', dx=-2, dy=-1), 190), (horse('graze', dx=-1, dy=-1), 140)]},
    'uneasy': {'E': [(horse('headback', dy=-1), 620), (horse('headback', 3, dy=-1), 90), (horse('headback', 6, dy=-1), 150), (horse('headback', 3), 90), (horse('headback'), 420), (horse(dy=-1), 360)]},      # she won't go on: ears back, her head up, her tail lashing
    'walk': {'E': [(horsewalk(i), 140) for i in range(8)]},
}
# ================================================================================================ the deer
# side on, both ways, and facing you: how she looks back out of the dark, and how she turns. She walks on four beats, 3 px a frame. She runs in bounds,
# 18 px a frame: down on her forelegs, over them with the hind legs coming through, down on those, the push, and two frames in the air. The stag's antlers go on her head
DEERFAR = {'q': 'o', 'L': 'B', 'A': 'B', 'B': 'C', 'k': 'K', 'w': 'v'}


def deerleg(kind, ph, far=False):
    ph %= 8
    dx, dy, op = ({'hind': 2, 'fore': -1}[kind], -1, {'swap': DEERFAR}) if far else (0, 0, {})
    if ph < 6:
        return (kind, dx, dy, dict(op, swing=(57, 73, 8 - 3 * ph)))
    if ph == 6:
        return (kind + 'up', dx, dy, op)
    return (kind + 'reach', dx + 1, dy, op)


def deerhead(head, dx, dy, stag):
    if head[:4] == 'face':
        return [('neck', 0, 0), (head, dx, dy)] + ([('antlers', dx, dy)] if stag else [])
    if head == 'graze':
        return ([('antlerg', dx - 3, dy - 2, {'swap': {'q': 'o', 'a': 'b', 'b': 'C'}})] if stag else []) + [(head, dx, dy)] + ([('antlerg', dx, dy)] if stag else [])
    return ([('antlerfar', dx, dy)] if stag else []) + [(head, dx, dy)] + ([('antler', dx, dy)] if stag else [])


def deer(stag, head='head', tail='tail', dx=0, dy=0, fore='fore'):
    return [('hind', 4, -1, {'swap': DEERFAR}), ('fore', -4, -1, {'swap': DEERFAR}), (tail, 0, 0), ('body', 0, 0), ('hind', 0, 0), (fore, 0, 0)] + deerhead(head, dx, dy, stag)


def deerwalk(i, stag):
    b = int(i % 4 in (1, 2))
    return [deerleg('hind', i - 4, True), deerleg('fore', i - 6, True), ('tail', 0, -b), ('body', 0, -b), deerleg('hind', i), deerleg('fore', i - 2)] + deerhead('head', 0, (0, 1, 1, 0)[i % 4] - b, stag)


# fore legs, hind legs, how far the body is off its height, and the head's own dx, dy on it
BOUND = [('fland', 'hback', 0, 0, 0), ('funder', 'htuck', 1, 1, 2), ('ffold', 'hplant', 0, 1, 1), ('ffold', 'hpush', -2, 1, 0), ('ffold', 'hback', -7, 1, 1), ('freach', 'hback', -5, 1, 2)]


def deerrun(i, stag):
    f, h, b, hx, hy = BOUND[i]
    fy, by = b if f in ('ffold', 'freach') else 0, b if h in ('hback', 'htuck') else 0
    return [(h, 3, by - 1, {'swap': DEERFAR}), (f, 3, fy - 1, {'swap': DEERFAR}), ('flag', 0, b), ('body', 0, b), (h, 0, by), (f, 0, fy)] + deerhead('headrun', hx, b + hy, stag)


def deerfront(stag, face='face', dy=0):
    return [('front', 0, 0), (face, -18, dy)] + ([('antlers', -18, dy)] if stag else [])


def deerclips(s):
    return {
        'stand': {'E': [(deer(s), 1500), (deer(s, 'headflick'), 170), (deer(s), 800), (deer(s, dy=1), 600)]},
        'look': {'E': [(deer(s, 'face'), 1700), (deer(s, 'faceflick'), 160), (deer(s, 'face'), 700), (deer(s, 'faceflick'), 160)]},
        'graze': {'E': [(deer(s, 'graze'), 480), (deer(s, 'graze', dx=-1), 110), (deer(s, 'graze', dx=-1, dy=-1), 180), (deer(s, 'graze', dy=-1), 120)]},
        'alarm': {'E': [(deer(s, tail='flag', dy=-1), 420), (deer(s, tail='flag', dy=-1, fore='foreup'), 150), (deer(s, tail='flag'), 130)]},      # her white tail up, and she stamps
        'walk': {'E': [(deerwalk(i, s), 110) for i in range(8)]},
        'run': {'E': [(deerrun(i, s), 80) for i in range(6)]},
        'front': {'S': [(deerfront(s), 2100), (deerfront(s, 'faceflick'), 170), (deerfront(s), 1200), (deerfront(s, dy=1), 900)]},
    }


DOE, STAG = deerclips(0), deerclips(1)
CLIPS = {'hollow': {'idle': 'NWSE', 'walk': 'NWSE', 'reach': 'S', 'off': 'S'}, 'crow': {k: 'E' for k in CROW}, 'tuck': {k: ''.join(v) for k, v in TUCK.items()}, 'hen': {k: ''.join(v) for k, v in HEN.items()},
         'cow': {k: ''.join(v) for k, v in COW.items()}, 'goat': {k: ''.join(v) for k, v in GOAT.items()}, 'sheep': {k: ''.join(v) for k, v in SHEEP.items()}, 'horse': {k: ''.join(v) for k, v in HORSE.items()},
         'doe': {k: ''.join(v) for k, v in DOE.items()}, 'stag': {k: ''.join(v) for k, v in STAG.items()}}
CLIPS.update({w: {k: ''.join(v) for k, v in a['clips'].items()} for w, a in W.ANIMALS.items()})
# ================================================================================================ the game's pictures
def on_post(body, head):
    """a body on the post with another head"""
    return [p for p in K.hollow_parts('post', body) if not p[0].startswith(('head', 'stem'))] + head


def post(v):
    """the post as the hunt asks for it (src/keep3.js, kp3FaceWant): S its everyday self, L the head up at the lane, N its back, NW NE SW SE the
    head turned (the body its back to us for the N ones); T, for a scene: its back to us and its head right round to face us"""
    if v in 'SN':
        return K.hollow_parts('post', v)
    return {'L': lambda: K.hollow_parts('lane', 'S'), 'NW': lambda: K.hollow_parts('house', 'N'), 'NE': lambda: on_post('N', [('head_house_NE', 0, 0)]),
            'SW': lambda: on_post('S', [('head_W', 5, 0), ('stem_N', -2, -2)]), 'SE': lambda: on_post('S', [('head_E', -5, 0), ('stem_S', 2, -2)]),
            'T': lambda: on_post('N', K.tilt('head_S', 'stem_S', 0, 0))}[v]()


POSTS = ('S', 'L', 'N', 'NW', 'NE', 'SW', 'SE', 'T')
GLOW = 'xyz'
# drawn, but not in the game until they pass: the engine gets the standing pose in their place. (who, clip, facing); none now. A clip of Tuck's with every
# facing held isn't in the table at all, and he stands instead
HOLD = set()


def hollow_sheet():
    """the game's sheet, 8 across: {(row, column): (letters, palette)}. Rows 0-3 walk N W S E; 4-7 standing N W S E (0 dead still, 1-3 the
    creak); 8 the post by day, 9 the same with the candle lit; 10 standing with the candle out (N W S E), the bare post, one arm loose, in
    front of its post; 16-19 the close step N W S E, where the hunt looks for it"""
    out = {}
    for r, f in enumerate('NWSE'):
        w, still = [c for c, _, _ in frames('hollow', 'walk', f)], draw('hollow', hollow_idle(0, f))
        for i in range(8):
            out[r, i] = (still if ('hollow', 'walk', f) in HOLD else w[i], G.HOLLOW_PAL)
        for i in range(4):
            out[4 + r, i] = (draw('hollow', hollow_idle(i, f)), G.HOLLOW_PAL)
            near = w if f != 'S' else {n: draw('hollow', hollow_reach_S(n)) for n in (7, 0, 1)}
            out[16 + r, i] = (still if ('hollow', 'step', f) in HOLD else near[(7, 0, 0, 1)[i]], G.HOLLOW_PAL)
        out[10, r] = (out[4 + r, 0][0], G.HOLLOW_DAY)
    for i, v in enumerate(POSTS):
        c = draw('hollow', post(v))
        out[8, i] = (c, G.HOLLOW_DAY)
        out[9, i] = (draw('hollow', post('L' if v == 'S' else v)), G.HOLLOW_PAL)
    out[10, 4] = (draw('hollow', hollow_off(5)), G.HOLLOW_DAY)
    out[10, 5] = (draw('hollow', hollow_off(3)), G.HOLLOW_PAL)
    out[10, 6] = (draw('hollow', hollow_off(4)), G.HOLLOW_PAL)
    return out


def candles(cells):
    """where the candle burns in each cell, from the feet: creatures_f.HOLLOW_CANDLE for the way it faces, moved as the lit holes moved"""
    def mid(c):
        ys, xs = np.nonzero(np.isin(c, list(GLOW)))
        return None if len(xs) == 0 else ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2)
    still = {f: mid(cells[4 + r, 0][0]) for r, f in enumerate('NWSE')}
    out = {}
    for (r, i), (c, pal) in cells.items():
        m = mid(c)
        if m is None or pal is not G.HOLLOW_PAL:
            continue
        f = {0: 'N', 1: 'W', 2: 'S', 3: 'E'}[r % 4] if r not in (9, 10) else 'S' if r == 10 else {'NW': 'W', 'SW': 'W', 'NE': 'E', 'SE': 'E'}.get(POSTS[i], 'S')
        x, y = G.HOLLOW_CANDLE[f][:2]
        out['%d/%d' % (r, i)] = [int(round(x + m[0] - still[f][0])), int(round(y + m[1] - still[f][1])), 'WSE'.index(f)]
    return out


SCARE = (('S',) * 4, ('N',) * 4, ('S', 'S', 'L', 'L1', 'L1', 'L1'))       # today's scarecrow.png: S and N dead still, and the head coming up
CROW_POSE = {'perch': CROW['perch'][0][0], 'peck': CROW['peck'][1][0], 'look': K.CROW_POSES['turned'], 'fly0': K.CROW_POSES['fly0'],
             'fly1': K.CROW_POSES['fly1'], 'fly2': K.CROW_POSES['fly2'], 'lean': CROW['peck'][0][0], 'hop': CROW['hop'][1][0], 'crouch': CROW['off'][0][0], 'push': CROW['off'][1][0]}


def sheet(cells, w, h, cols, rows):
    im = np.zeros((rows * h, cols * w, 4), np.uint8)
    for (r, i), a in cells.items():
        im[r * h:r * h + h, i * w:i * w + w] = a
    return im


def pictures():
    """{name: RGBA}, and the engine's table"""
    H = hollow_sheet()
    P, T = {}, {}
    P['hollow'] = sheet({k: C.render(c, pal) for k, (c, pal) in H.items()}, 96, 176, 8, 20)
    lit = {k: C.render(np.where(np.isin(c, list(GLOW)), c, '.'), pal) for k, (c, pal) in H.items() if pal is G.HOLLOW_PAL and np.isin(c, list(GLOW)).any()}
    P['hollow_lit'] = sheet(lit, 96, 176, 8, 20)
    day = lambda v: C.render(*((H[8, POSTS.index(v)]) if len(v) < 2 else H[9, POSTS.index(v[0])]))
    P['scarecrow'] = sheet({(r, i): day(v) for r, vs in enumerate(SCARE) for i, v in enumerate(vs)}, 96, 176, 6, 3)
    T['candle'] = candles(H)
    T['lights'] = {'candle': [list(G.HOLLOW_CANDLE[f][2:]) for f in 'WSE'], 'spill': [[G.HOLLOW_SPILL[f][0] - G.HOLLOW_CANDLE[f][0], G.HOLLOW_SPILL[f][1] - G.HOLLOW_CANDLE[f][1]]
                   + list(G.HOLLOW_SPILL[f][2:]) for f in 'WSE'], 'claw': None if ('hollow', 'step', 'S') in HOLD else list(G.HOLLOW_CLAW),
                   'body': [[list(p) for p in G.HOLLOW_BODY[f]] for f in 'WSE'], 'near': [list(p) for p in G.HOLLOW_NEAR], 'heat': [list(h) for h in G.HOLLOW_HEAT]}
    T['post'] = list(POSTS)
    P['crow'] = sheet({(0, i): C.render(draw('crow', p), G.CROW_PAL) for i, p in enumerate(CROW_POSE.values())}, 24, 20, len(CROW_POSE), 1)
    T['crow'] = list(CROW_POSE)
    cells, dark, T['tuck'], T['tag'], r = {}, {}, {}, [], 0
    for clip, fs in TUCK.items():
        T['tuck'][clip] = {'ms': [ms for _, _, ms in frames('tuck', clip, 'E' if 'E' in fs else fs[0])], 'px': (TRACK.get(('tuck', clip, 'E')) or [0])[0], 'row': {}}
        for f in fs:
            if ('tuck', clip, f) in HOLD:
                continue
            fr = rgba('tuck', clip, f)
            for g in ('E', 'W') if f == 'E' and 'W' not in fs else (f,):
                T['tag'].append([])
                for i, (a, (c, _, _)) in enumerate(zip(fr, frames('tuck', clip, f))):
                    turn = g != f
                    n = C.render(np.where(np.isin(c, list(G.TUCK_NIGHT)), c, '.'), G.TUCK_NIGHT)
                    cells[r, i], dark[r, i] = (a[:, ::-1], n[:, ::-1]) if turn else (a, n)
                    q = np.argwhere(c[:, ::-1] == 't' if turn else c == 't')       # where the tag is, for its glint in the dark
                    T['tag'][-1].append([int(q[:, 1].mean() + .5), int(q[:, 0].mean() + .5)] if len(q) else 0)
                    if clip == 'watch':                             # and his eyes, when he's on watch: they catch the light
                        for x in (range(48),) if f == 'E' else (range(24 - 6), range(24 - 6, 48)):
                            e = [(v[1], v[0]) for v in np.argwhere((c[:, ::-1] if turn else c) == 'w') if v[1] in x]
                            T['tag'][-1][-1] += [int(np.mean([v[0] for v in e]) + .5), e[0][1]]
                T['tuck'][clip]['row'][g] = [r, len(fr)] + ([TRACK['tuck', clip, f][0]] if clip in ('walk', 'leafwalk', 'back') else [])
                r += 1
        if not T['tuck'][clip]['row']:
            del T['tuck'][clip]
    P['tuck'] = sheet(cells, 48, 40, 8, r)
    P['tuck_night'] = sheet(dark, 48, 40, 8, r)
    # the hens, the cow, the goat and the sheep: the same rows once for each coat, one block under another. W is E turned round
    for who, table, coats in (('hen', HEN, G.HEN_COATS), ('cow', COW, G.COW_COATS), ('goat', GOAT, G.GOAT_COATS), ('sheep', SHEEP, G.SHEEP_COATS), ('horse', HORSE, G.HORSE_COATS), ('doe', DOE, G.DEER_COATS), ('stag', STAG, G.DEER_COATS)) + tuple((k, a['clips'], a.get('coats', {'plain': {}})) for k, a in W.ANIMALS.items()):
        if who in HOLD:
            continue
        cells, T[who], r = {}, {'coats': list(coats), 'px': TRACK.get((who, 'walk', 'E'), (0,))[0], 'clip': {}}, 0
        if who in W.ANIMALS:
            T[who]['cell'] = list(K.CELL[who])
        for clip, fs in table.items():
            T[who]['clip'][clip] = {'ms': [ms for _, ms in next(iter(fs.values()))], 'row': {}}
            for f in fs:
                if clip != 'walk' and (who, clip, f) in TRACK:
                    T[who]['clip'][clip]['px'] = TRACK[who, clip, f][0]
            for f in fs:
                for g in ('E', 'W') if f == 'E' else (f,):
                    T[who]['clip'][clip]['row'][g] = [r, len(fs[f])]
                    for i, (c, pal, _) in enumerate(frames(who, clip, f)):
                        for k, coat in enumerate(coats.values()):
                            a = C.render(c, dict(pal, **coat))
                            cells[r, i, k] = a[:, ::-1] if g != f else a
                    r += 1
        T[who]['rows'] = r
        P[who] = sheet({(y + k * r, i): a for (y, i, k), a in cells.items()}, *K.CELL[who][:2], max(i for _, i, _ in cells) + 1, r * len(coats))
    return P, T


GAME = os.path.join(K.REPO, 'spr', 'v3', 'creatures')
JS = os.path.join(K.REPO, 'src', 'creatures3.js')
MARK = ('/* made by tools/art2x/reset/creatures_clips.py install */ const CRT3_T=', '; /* end */')


def table(T):
    return json.dumps(T, separators=(',', ':'), default=lambda v: v.item())


def install():
    P, T = pictures()
    os.makedirs(GAME, exist_ok=True)
    for n, a in P.items():
        Image.fromarray(a).save(os.path.join(GAME, n + '.png'), optimize=True)
    s = open(JS).read()
    a, b = s.index(MARK[0]) + len(MARK[0]), s.index(MARK[1])
    open(JS, 'w').write(s[:a] + table(T) + s[b:])
    print('wrote', {n: a.shape[:2][::-1] for n, a in P.items()}, 'and the table (%d letters)' % len(table(T)))


def installed():
    """what differs between the game's own copies and the drawings"""
    if not os.path.exists(JS):
        return []
    P, T = pictures()
    bad = []
    for n, a in P.items():
        f = os.path.join(GAME, n + '.png')
        if not os.path.exists(f) or (np.array(Image.open(f).convert('RGBA')).shape != a.shape) or (np.array(Image.open(f).convert('RGBA')) != a).any():
            bad.append('spr/v3/creatures/%s.png is not the drawing' % n)
    if MARK[0] + table(T) + MARK[1] not in open(JS).read():
        bad.append('the table in src/creatures3.js is not the drawings\'')
    return bad


LOOPS = ('walk', 'run', 'trot', 'leafwalk', 'fly', 'tail', 'growl', 'back')      # played round and round: the last frame is followed by the first
# px of ground from frame i to the next. Tuck toward us and away lifts his paws in place: his ground there is a pace that looks right, not a held foot
TRACK = {('hollow', 'walk', 'E'): (7, 8, 7, 8) * 2, ('hollow', 'walk', 'W'): (7, 8, 7, 8) * 2, ('hollow', 'walk', 'S'): (3, 3, 4, 3) * 2,
         ('hollow', 'walk', 'N'): (3, 4, 3, 2) * 2, ('tuck', 'walk', 'E'): (2,) * 8, ('tuck', 'trot', 'E'): (6,) * 6,
         ('tuck', 'walk', 'S'): (2,) * 8, ('tuck', 'walk', 'N'): (2,) * 8, ('tuck', 'back', 'E'): (2,) * 8, ('tuck', 'back', 'N'): (2,) * 8, ('crow', 'hop', 'E'): (3, 3, 0), ('hen', 'walk', 'E'): (3,) * 4, ('cow', 'walk', 'E'): (2,) * 8, ('goat', 'walk', 'E'): (2,) * 8, ('sheep', 'walk', 'E'): (2,) * 8, ('horse', 'walk', 'E'): (2,) * 8,
         ('doe', 'walk', 'E'): (3,) * 8, ('stag', 'walk', 'E'): (3,) * 8, ('doe', 'run', 'E'): (18,) * 6, ('stag', 'run', 'E'): (18,) * 6}
TRACK.update({(w,) + k: v for w, a in W.ANIMALS.items() for k, v in a['track'].items()})
TRACK.update({('tuck', 'leafwalk', f): TRACK['tuck', 'walk', f] for f in 'ESN'})


def rgba(who, clip, f):
    return [C.render(c, pal) for c, pal, _ in frames(who, clip, f)]


def sole(who, parts, axis, side=1):
    """where a leg stands: side on, the first column of its lowest filled row (from the front of the foot when it faces left); to and fro, that row"""
    c = draw(who, parts)
    ys, xs = np.nonzero((c != '.') & (c != 'o'))
    if axis == 'y':
        return ys.max()
    row = xs[ys == ys.max()]
    return row.min() if side > 0 and axis != 'toe' else row.max()


def check():
    bad = 0

    def fail(*a):
        nonlocal bad
        bad += 1
        print('FAIL', *a)
    n = 0
    for who in CLIPS:
        w, h, _, _ = K.CELL[who]
        for clip, fs in CLIPS[who].items():
            for f in fs:
                fr = frames(who, clip, f)
                for i, (c, pal, ms) in enumerate(fr):
                    n += 1
                    miss = sorted({ch for ch in np.unique(c) if ch != '.'} - set(pal))
                    if miss:
                        fail(who, clip, f, i, 'letters with no colour', miss)
                        continue
                    e = C.lint(c, edge_ok={'tuck': G.TUCK_EDGE | ({'I', 'G'} if clip in ('bowl', 'empty') else set()), 'hen': G.HEN_EDGE, 'cow': G.COW_EDGE, 'goat': G.GOAT_EDGE, 'sheep': G.SHEEP_EDGE, 'horse': G.HORSE_EDGE, 'doe': G.DEER_EDGE, 'stag': G.DEER_EDGE}.get(who, set(W.ANIMALS[who]['edge']) if who in W.ANIMALS else {'o'}))
                    if e:
                        fail(who, clip, f, i, 'fill open to the outside:', [(int(x), int(y), str(ch)) for _, x, y, ch in e][:8])
                    ln = K.lone(c, K.GLINT[who])
                    if len(ln) > {'hollow': .01, 'tuck': .02, 'crow': .04, 'hen': .03, 'cow': .02, 'goat': .03, 'sheep': .03, 'horse': .02, 'doe': .03, 'stag': .04}.get(who, W.ANIMALS.get(who, {}).get('lone')) * (c != '.').sum():
                        fail(who, clip, f, i, len(ln), 'lone pixels')
                    ys, xs = np.nonzero(c != '.')
                    if clip == 'walk' and who == 'hollow' and not (xs.min() > 0 and xs.max() < w - 1):
                        fail(who, clip, f, i, 'too near the cell edge')
                same = [i for i in range(0 if clip in LOOPS else 1, len(fr)) if (fr[i][0] == fr[i - 1][0]).all() and fr[i][1] is fr[i - 1][1]]
                if len(fr) > 1 and same:
                    fail(who, clip, f, 'frames the same as the one before:', same)
    for v in POSTS:
        e = C.lint(draw('hollow', post(v)), edge_ok={'o'})
        if e:
            fail('hollow on its post', v, 'fill open to the outside:', [(int(x), int(y), str(ch)) for _, x, y, ch in e][:8])
    for t in installed():
        fail(t + ': run install')
    # the planted feet: from each phase on the ground to the next, the foot goes back by just the ground covered
    legs = [('hollow', 'walk', f, lambda p, f=f: side_leg(p, f, False), 'x', 4, 1 if f == 'E' else -1) for f in 'EW']
    legs += [('hollow', 'walk', 'S', lambda p: [front_leg(p, True)], 'y', 5, 1), ('hollow', 'walk', 'N', lambda p: [back_leg(p, True)], 'y', 5, -1)]
    legs += [('tuck', 'walk', 'E', lambda p, n=n_: [('pace%s%d' % (n, p), 0, 0)], 'x', 5, 1) for n_ in 'HFhf']
    legs += [('tuck', 'trot', 'E', lambda p, n=n_: [('trot%s%d' % (n, p), 0, 0)], 'toe', 3, 1) for n_ in 'HFhf']      # on the last beat only the toes are down
    legs += [('tuck', 'walk', 'S', lambda p, n=n_: [near_leg('fore%s_S' % n, '', BEAT_S, p)], 'y', 4, 1) for n_ in 'LR']
    legs += [('tuck', 'walk', 'N', lambda p, n=n_: [('hind%s_N' % n, 0, BEAT_N[p][0])], 'y', 4, -1) for n_ in 'LR']
    legs += [('horse', 'walk', 'E', lambda p, n=n_, far=far_: [horseleg(n, p, far)], 'x', 6, 1) for n_ in ('hind', 'fore') for far_ in (False, True)]
    legs += [('fox', 'walk', 'E', lambda p, n=n_, far=far_: [W.foxleg(n, p, far)], 'x', 3, 1) for n_ in ('hind', 'fore') for far_ in (False, True)]
    legs += [('doe', 'walk', 'E', lambda p, n=n_, far=far_: [deerleg(n, p, far)], 'x', 6, 1) for n_ in ('hind', 'fore') for far_ in (False, True)]
    for who, clip, f, leg, axis, k, sign in legs:
        at = [sole(who, leg(p), axis, sign) for p in range(k)]
        slip = [abs(sign * (at[p] - at[p + 1]) - TRACK[who, clip, f][p]) for p in range(k - 1)]
        if max(slip) > 0:
            fail(who, clip, f, 'a planted foot slips', [int(v) for v in slip], 'px:', [int(a) for a in at])
    print('creatures clips check: %d frames,' % n, 'clean' if not bad else '%d problem(s)' % bad)
    return 1 if bad else 0


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        sys.exit(check())
    if cmd == 'install':
        sys.exit(install())
    sys.exit(__doc__)
