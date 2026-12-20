#!/usr/bin/env python3
"""concepts_fb.py: concept-first STAGING thumbnails for HER front and back tool swings (facing S and N), the axe first.

    python3 -I concepts_fb.py check                 every frame drawn, every layer in the frame and in B, T, M only;
                                                    prints each frame's body, axe and smear pixels and the heads' metal
    python3 -I concepts_fb.py review <folder>       the critic's folder: the strips (48x64 frames) at 1x and 4x, the
                                                    swing at the game's timing as GIFs at 1x and 4x
    python3 -I concepts_fb.py show <A-D> <S|N> <k>  one frame printed as text with a ruler (for typing the layers)

Why: her side-on swings (E and W) of all five tools passed; facing S and N every tool parked (the axe over five rounds,
the pick over three, the hoe, the can, the rod), each time with the tool overhead or in front of her misread (a finial,
a halo, a lamp, a candle, a pennant, a sword, a bowstring, an ornament, a hook, a helmet). Polishing pixels did not fix
it, so the STAGING is judged first, as flat silhouettes, the way the man's costume was (concepts_m.py): four stagings
of the axe swing, each a different idea for how a long-handled tool reads from the front and from behind at 48x64, and
a blind critic picks the clearest read before any pixel is polished.

What a thumbnail is: FLAT VALUES ONLY on a plain ground.
  B  her body (every pixel of her figure, arms included, in one dark tone; the outline counts as body)
  T  the tool (the axe's steel and wood in one mid tone; its outline is left out: it is the same near-black as hers, so
     at 1x it joins her dark mass where the axe lies over her and is a thin rim on the ground, and what reads as the
     tool is the light part)
  M  the smear (one light-mid tone)
Her body is her LOCKED figure (grids_f, read through sample.py: the thrust table's legs, torso bands, apron, head and the
rise and squash per frame), changed only where the pose changes: the arms are typed here per staging (in B), and staging
C's wind-up is her locked side-on swing itself (the passed E/W axe frames, body and axe, read the same way). The axe is
the locked side-on axe's own drawings (tools_f _HEAD_UP and its hand-typed turns and 45 degree views), placed here,
never redrawn, rotated or scaled, so every staging shows the same axe; the haft is tools_f's own staircase. Nothing here
touches the locked sample, the parked S and N axe, or any lock: grids_f, tools_f, sample and core are only read. The
parked axe's ready grip (tools_f.AXE S and N 0, round 4's working version) is A's and C's frame 0.

Frames: the thrust's 8 at the game's timing (60, 90, 100, 100, 50, 140, 90, 100 ms; 400 ms at the ready between swings).
This round draws 0 (the ready), 2 (the wind-up), 3 (its top), 4 (the start of the strike, 50 ms) and 5 (the chop) facing
S, and 0, 2, 3, 4, 5 facing N; the GIFs stand 2 in for 1, 5 without its smear for 6, and 0 for 7.

Layers: per staging, facing and frame, a list of (z, x0, y0, rows): z 'back' under her body (a tool in front of her seen
from behind), 'top' over it; rows typed in B, T and M ('.' clear, ',' erases what lies under, for a pose change).
Margin notes after '|'.

Measured first (Sun Haven's front- and back-facing actions with raised arms, npc_animations, native 1x; STUDY AND
MEASURE ONLY, nothing traced, copied or kept here; the library has no front- or back-facing tool swing):
  strip (facing)               figure   what moves                          where it goes
  Lucia_wave (S, 11 x 40x52)   y 5-49   one hand and a glow                 from the waist (y 47) up to eye level (y 18-22)
                                                                            and out to the frame's edge (x 0-2) past the
                                                                            hair; the forearm level across the chest, the
                                                                            upper arm hidden under the hair; never over
                                                                            the crown
  Spring_Claude_snowball       y 4-49   the throwing arm, the whole body    the ball (5 px, pale) held at the hip beside the
    _throw (N, 6 x 40x52)               rises 3 px (y 4 -> 1) on the throw  body, 1 px past its outline (0-1); on the throw
                                                                            the fist crosses to the other side at shoulder
                                                                            height, 1-2 px past the outline (2-3); never
                                                                            over the head
  *_Claude_clap (S, 12)        y 3-49   both hands                          in front of the chest, inside the outline, read
                                                                            by value (the hands lighter than the coat)
  Spring_Claude_drinking (S)   y 2-48   both hands and a cup                the cup raised in front of the mouth and chin,
                                                                            over the face: an object of its own colour
                                                                            and shape held in front of the head
  Rex_scratch (S, 9)           y 6-49   one hand                            at the chest, inside the outline
What it says: at this size Sun Haven keeps every front and back action UNDER THE CROWN and mostly under the chin: the
head is 0.4 of the figure, so anything above it becomes part of the head (a hat, a bun, an ornament), and the actions
read where the limb or the object leaves the body's outline at the SIDE, between the hip and the eyes. Something held
over the face is a big, distinct shape of its own colour. The study gives B (the axe beside her head, over the shoulder)
and D (never above the shoulders), and predicts A (straight over the crown) reads as headwear.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import core as C
import grids_f as G
import sample
import tools_f as TF

# ---- the flat values: neutral greys a value step apart, so the critic judges shape and staging, never colour --------
GROUND = '#e4dfd6'                  # L* about 89: a plain light ground
TONE = {'B': '#2a2530',             # her body, L* about 15
        'T': '#7c7479',             # the axe, L* about 50
        'M': '#bab2a7'}             # the smear, L* about 73
THRUST_MS = [60, 90, 100, 100, 50, 140, 90, 100]      # judge.py THRUST_MS (main.js TH over 0.72 s)
THRUST_REST_MS = 400
DRAWN = (0, 2, 3, 4, 5)


def as_tone(chars, letter):
    """a composed frame or part (any letters) -> the same footprint in one flat letter"""
    out = chars.copy()
    out[chars != '.'] = letter
    return out


def body(f, k, arms=()):
    """her locked body for thrust frame k facing f, in B: legs, torso bands, apron and head with the frame's rise and
    squash (THRUST_<F>[k]). arms: 'table' keeps the table's own arms (the parked pose); a list of (part, z) wears her
    LOCKED arm parts (grids_f B3A_ARMS_<F>) placed by the frame's own rules; () none (the staging types its own)"""
    s = dict(getattr(G, 'THRUST_' + f)[k])
    if arms != 'table':
        s['arms'] = list(arms)
    return as_tone(C.compose(sample.b3a_frame('f', f, s)), 'B')


def parked(f, k):
    """the PARKED axe frame (round 4's working version, tools_f.AXE[f][k] on her thrust table): body in B, axe in T, no
    smear. Only its rest (frame 0) is used here, as stagings A's and C's ready grip"""
    e = TF.AXE[f][k]
    x0, y0 = e['origin']
    out = np.full((C.FH, C.FW), '.', dtype='<U1')
    if e.get('back'):
        C.paste(out, as_tone_rows(e['back'], 'T'), x0, y0)
    b = body(f, k, 'table')
    out[b != '.'] = 'B'
    if e.get('front'):
        C.paste(out, as_tone_rows(e['front'], 'T'), x0, y0)
    return out


def side_swing(f, k):
    """her LOCKED side-on axe swing, frame k facing f (E or W): the body (her thrust table, arms and all) in B, the axe's
    back and front parts (tools_f.AXE, the locked round 4 art) in T, in the game's order; no smear (the wind-up has none)"""
    e = TF.AXE[f][k]
    x0, y0 = e['origin']
    out = np.full((C.FH, C.FW), '.', dtype='<U1')
    if e.get('back'):
        C.paste(out, as_tone_rows(e['back'], 'T'), x0, y0)
    b = as_tone(C.compose(sample.thrust_frame('f', f, k)), 'B')
    out[b != '.'] = 'B'
    if e.get('front'):
        C.paste(out, as_tone_rows(e['front'], 'T'), x0, y0)
    return out


def as_tone_rows(rows, letter, drop='o'):
    """a typed part -> its footprint in one flat letter. The tool drops its outline o: the finished axe's outline is the
    same near-black as hers, so at 1x what reads as the tool is its light steel and wood, the outline joining her dark
    mass where it lies over her and a thin rim on the ground (drop='' keeps it)"""
    return [''.join('.' if ch in drop else (letter if ch not in '.,' else ch) for ch in r) for r in C.part(rows)]


# ---- the axe: the locked head drawings, placed (never redrawn), in T ------------------------------------------------
def axe(parts, w=0, h=0):
    """lay the locked head drawings and the haft's rows (tools_f's own) into a box, as tools_f._put does, in T; the box
    grows to hold every part (w and h are the least size)"""
    for text, x, y in parts:
        rows = text.strip('\n').split('\n')
        w, h = max(w, x + max(len(r) for r in rows)), max(h, y + len(rows))
    return '\n'.join(as_tone_rows(TF._put(w, h, parts), 'T'))


STAGINGS = {}     # filled below: {id: {'line': ..., 'S': {k: frame spec}, 'N': {...}}}


def is_smear(rows):
    return set(''.join(C.part(rows))) <= set('M.')


def frame(sid, f, k, smear=True):
    """a staging's frame k facing f: (chars) composed as back layers, her body, then top layers; smear=False leaves the
    smear out (the GIFs' stand-in for the follow-through, 6)"""
    spec = STAGINGS[sid][f][k]
    base = spec['base']()
    out = np.full((C.FH, C.FW), '.', dtype='<U1')
    layers = [L for L in spec.get('layers', []) if smear or not is_smear(L[3])]
    for z, x0, y0, rows in layers:
        if z == 'back':
            C.paste(out, C.part(rows), x0, y0)
    out[base != '.'] = base[base != '.']
    for z, x0, y0, rows in layers:
        if z == 'top':
            C.paste(out, C.part(rows), x0, y0)
    return out


def rgba(chars):
    return C.render(chars, TONE)


def on_ground(a):
    """a flat frame on the plain ground (opaque)"""
    g = np.zeros_like(a)
    g[..., :3] = C.hexrgb(GROUND)
    g[..., 3] = 255
    o = a[..., 3] > 0
    g[o] = a[o]
    return g


def show(chars, y0=0, y1=64):
    print('    ' + ''.join(str(x // 10) for x in range(C.FW)))
    print('    ' + ''.join(str(x % 10) for x in range(C.FW)))
    for y in range(y0, y1):
        print('%2d  %s' % (y, ''.join(chars[y])))


def lay(z, x0, y0, rows):
    return (z, x0, y0, rows)


def tool(z, x0, y0, parts, w=0, h=0):
    """an axe layer: the locked heads and haft rows placed in a w x h box at (x0, y0), in T"""
    return (z, x0, y0, axe(parts, w, h))


H = TF._steps        # the haft's rows: (x, y, n, dx, every)


# ==================================================================================================================
# STAGING A, STRAIGHT OVERHEAD (the classic): the swing's plane points at the camera, as the side-on swing's turned to
# face it. 2-3 both fists in a knot over the crown (her locked overhead grip), the axe straight up out of it, its head
# in profile (the readable view, not the edge-on projection) clear above her head; 4 the knot drops onto the crown, the
# head trailing; 5 straight down in front: the fists at the belly, the haft straight down, the head standing on the
# ground in front of her boots, the smear straight down her front from over the crown. From behind the same: overhead
# the head above the crown; on the chop everything goes away in front of her and only the smear over the crown shows.
# ==================================================================================================================
STAGINGS['A'] = {'line': 'A, straight overhead', 'S': {}, 'N': {}}
_A = STAGINGS['A']
_A['S'][0] = {'base': lambda: parked('S', 0)}
_A['S'][2] = {'base': lambda: body('S', 2, [('overhead', 'top')]),
              'layers': [tool('back', 22, 1, [(TF._HEAD_UP, 0, 0)], 12, 10)]}
_A['S'][3] = {'base': lambda: body('S', 3, [('overhead', 'top')]),
              'layers': [tool('back', 22, 0, [(TF._HEAD_UP, 0, 0)], 12, 10)]}
_A['S'][4] = {'base': lambda: body('S', 4, [('come', 'top')]),
              'layers': [tool('back', 22, 0, [(TF._HEAD_UP, 0, 0)] + H(0, 10, 1, 0), 12, 11)]}
_A['S'][5] = {'base': lambda: body('S', 5, [('ready', 'over')]),
              'layers': [tool('top', 25, 53, [(TF._READY_E, 0, 0)], 12, 10),
                         lay('top', 26, 4, """
..M.....   | the tail over the crown (where the head was on 4)
..M.....
..M.....
..M.....
..M.....
..M.....
..M.....
..M.....
..M.....
..M.....
..M.....
..MM....   | 2 px down her face
..MM....
..MM....
..MM....
..MM....
..MM....
..MM....
..MM....
..MM....
..MM....
..MM....
..MM....
..MM....
..MM....
..MMM...   | 3 px over the collar and the fists
..MMM...
..MMM...
..MMM...
..MMMM..
..MMMM..
..MMMM..
..MMMM..
.MMMMM..
.MMMMMM.   | the head's width over the last third, into the head
.MMMMMM.
.MMMMMMM
.MMMMMMM
.MMMMMMM
.MMMMMMM
.MMMMMMM
.MMMMMMM
.MMMMMMM
.MMMMMMM
..MMMMMM
..MMMMMM
..MMMMMM
...MMMMM
...MMMMM
....MMMM
""")]}
_A['N'][0] = {'base': lambda: parked('N', 0)}
_A['N'][2] = {'base': lambda: body('N', 2, [('overhead_n', 'top')]),
              'layers': [tool('back', 14, 1, [(TF._HEAD_UP_W, 0, 0)], 12, 10)]}
_A['N'][3] = {'base': lambda: body('N', 3, [('overhead_n', 'top')]),
              'layers': [tool('back', 14, 0, [(TF._HEAD_UP_W, 0, 0)], 12, 10)]}
_A['N'][4] = {'base': lambda: body('N', 4, [('come_n', 'top')]),
              'layers': [tool('back', 14, 0, [(TF._HEAD_UP_W, 0, 0)] + H(8, 10, 1, 0), 12, 11)]}
_A['N'][5] = {'base': lambda: body('N', 5, [('hang', 'over')]),
              'layers': [lay('back', 21, 2, """
...MM.....   | the smear over the crown: the head went up and away over her head, the rest hidden in front of her
.MMMMMM...
MMMMMMMMM.
.....MMMMM
.......MMM
........MM
........MM
........MM
........MM
........MM
.........M
.........M
.........M
.........M
.........M
.........M
.........M
.........M
.........M
""")]}


def strip_frames(sid):
    """the staging's row: S 0, 2, 3, 4, 5, then N 2, 3, 4, 5"""
    return [frame(sid, 'S', k) for k in DRAWN] + [frame(sid, 'N', k) for k in DRAWN[1:]]


def draft(sid, path, scale=4):
    """a quick look while drafting: the staging's row on the ground at 1x and at `scale`, and N 0"""
    fr = strip_frames(sid) + [frame(sid, 'N', 0)]
    tiles = [on_ground(rgba(c)) for c in fr]
    s1 = C.sheet(tiles, len(tiles), bg=(150, 146, 140, 255), pad=2, scale=1)
    sN = C.sheet(tiles, len(tiles), bg=(150, 146, 140, 255), pad=2, scale=scale)
    out = Image.new('RGBA', (sN.width, sN.height + s1.height + 8), (150, 146, 140, 255))
    out.paste(s1, (0, 0))
    out.paste(sN, (0, s1.height + 8))
    out.save(path)

# the ready grip with the axe at her RIGHT side (the screen's left facing S, its right facing N): the parked rest's
# placement mirrored about her axis (x' = 49 - x), the head on the ground left of her right boot. Stagings B and D start
# from it, since both swing on her right side
_RREST_S = tool('top', 7, 49, H(11, 0, 3, -1) + [(TF._READY_W, 0, 3)], 15, 13)
_RREST_N = tool('back', 29, 48, H(0, 0, 4, 1) + [(TF._READY_E, 4, 4)], 16, 14)


# ==================================================================================================================
# STAGING B, OVER THE SHOULDER: the swing's plane tilted across her body. 2-3 both fists on her right shoulder (the
# screen's left), the axe slanted up and back over it, the head up and out beside the top of her hair, clear of it,
# showing its side; 4 the fists come across to her chest, the head trailing over the shoulder; 5 a diagonal chop across
# her front: the fists at her left hip, the head biting the ground in front of her left boot; the smear down her right
# side and across in front of her shins into the head. From behind the same over her right shoulder (the screen's
# right): the axe's near end shows over the hair, the chop lands away from the camera past her left hip.
# ==================================================================================================================
STAGINGS['B'] = {'line': 'B, over the shoulder', 'S': {}, 'N': {}}
_B = STAGINGS['B']
_B_ARM_S2 = """
.BBBB.....   | her right fist on top, the left under it, on her right shoulder
BBBBBB....
BBBBBB....
.BBBBBB...
.BBBBBBB..
..BBBBBBB.   | the forearm down to the shoulder cap
...BBBBBBB
....BBBBBB
....BBBBBB
....BBBBBB
.....BBBB.
"""
_B_CAP_L = """
BBBBB.   | her left shoulder cap (the screen's right); the forearm goes in across her chest to the fists
BBBBBB
BBBBBB
.BBBB.
"""
_B['S'][0] = {'base': lambda: body('S', 0, [('ready', 'over')]), 'layers': [_RREST_S]}
_B['S'][2] = {'base': lambda: body('S', 2),
              'layers': [tool('top', 0, 7, [(TF._H45, 0, 0)] + H(3, 11, 15, 1, 2), 14, 26),
                         lay('top', 9, 31, _B_ARM_S2), lay('top', 30, 38, _B_CAP_L)]}
_B['S'][3] = {'base': lambda: body('S', 3),
              'layers': [tool('top', 0, 5, [(TF._H45, 0, 0)] + H(3, 11, 15, 1, 2), 14, 26),
                         lay('top', 9, 30, _B_ARM_S2), lay('top', 30, 37, _B_CAP_L)]}
_ARM_RHIP = """
..BBBBB.   | her right arm down her side to both fists at her right hip (the left forearm in across her belly)
.BBBBBBB
.BBBBBBB
.BBBBBB.
.BBBBBB.
BBBBBB..
BBBBBBB.
BBBBBBB.
BBBBBBB.
BBBBBBB.
.BBBBB..
"""
_B['S'][4] = {'base': lambda: body('S', 4),     # the fists drop to her right hip, the head trailing over the shoulder
              'layers': [tool('top', 0, 10, [(TF._H45, 0, 0)] + H(3, 11, 20, 1, 2)),
                         lay('top', 11, 36, _ARM_RHIP), lay('top', 30, 38, _B_CAP_L)]}
_B['S'][5] = {'base': lambda: body('S', 5),
              'layers': [tool('top', 32, 50, H(0, 0, 3, 1) + [(TF._READY_E, 3, 3)]),
                         lay('top', 29, 40, """
.BBBBB.   | her left arm down her side to both fists at her left hip
BBBBBBB
BBBBBBB
.BBBBBB
.BBBBBB
..BBBBB
.BBBBBB
BBBBBBB
BBBBBBB
BBBBBBB
.BBBBB.
"""), lay('top', 13, 40, """
.BBBB.   | her right shoulder cap; the arm goes across her front to the fists
BBBBBB
BBBBBB
.BBBBB
..BBBB
...BBB
"""), lay('top', 7, 22, """
M....................................   | the tail where the head was on 4, over her right shoulder
M....................................
M....................................
.M...................................
.M...................................
.M...................................
..M..................................
..MM.................................   | 2 px across her right shoulder
..MM.................................
...MM................................
...MM................................
....MM...............................
....MM...............................
.....MM..............................
.....MMM.............................   | 3-4 px across her front, bowing down toward the camera
......MMM............................
.......MMM...........................
.......MMMM..........................
........MMMM.........................
.........MMMM........................
.........MMMMM.......................
..........MMMMM......................
...........MMMMM.....................
............MMMMMM...................
.............MMMMMMM.................   | the head's width over the last third, into the head
...............MMMMMMM...............
.................MMMMMMMM............
...................MMMMMMMMM.........
.....................MMMMMMMMMM......
........................MMMMMMMMMM...
...........................MMMMMMMMM.
..............................MMMMMMM
................................MMMMM
""")]}
_B_ELBOW_N = """
BBBB..   | from behind her right elbow out from the shoulder; both fists are on her shoulder in front of her, hidden
BBBBBB
BBBBBB
.BBBBB
..BBB.
"""
_B['N'][0] = {'base': lambda: body('N', 0, 'table'), 'layers': [_RREST_N]}
_B['N'][2] = {'base': lambda: body('N', 2),
              'layers': [tool('top', 27, 7, [(TF._H45_W, 8, 0)] + H(14, 11, 17, -1, 2)),
                         lay('top', 33, 35, _B_ELBOW_N)]}
_B['N'][3] = {'base': lambda: body('N', 3),
              'layers': [tool('top', 27, 5, [(TF._H45_W, 8, 0)] + H(14, 11, 17, -1, 2)),
                         lay('top', 33, 34, _B_ELBOW_N)]}
_B['N'][4] = {'base': lambda: body('N', 4, [('lift', 'over')]),
              'layers': [tool('top', 24, 10, [(TF._H45_W, 11, 0)] + H(17, 11, 12, -1))]}
_B['N'][5] = {'base': lambda: body('N', 5, [('hit_n', 'over')]),
              'layers': [tool('back', 3, 36, [(TF._HEAD_UP_W, 0, 0)] + H(8, 10, 2, 1), 13, 12),
                         lay('back', 1, 20, """
.......M.   | the smear's last third outside her left side, into the head (the rest is hidden in front of her)
......MM.
.....MMM.
.....MMM.
....MMMM.
...MMMMM.
...MMMMM.
..MMMMMM.
..MMMMMMM
.MMMMMMMM
.MMMMMMMM
.MMMMMMMM
.MMMMMMMM
.MMMMMMMM
.MMMMMMM.
.MMMMMMM.
""")]}


# ==================================================================================================================
# STAGING C, TURN INTO PROFILE: she turns to her right for the wind-up, so the axe shows in its side view, and squares
# to the camera for the chop. Her head has no three-quarter view (it is locked), so the turn is a whole quarter: 2, 3 and
# 4 ARE her locked side-on swing's frames, facing W from the front (her right) and E from behind (her right), body and
# axe as they passed; 0 the parked ready grip; 5 square again: the fists at the belly, the head biting the ground in
# front of her left boot, the smear from over her head down the right of the hair into it. From behind: 5 the head lands
# away from the camera past her left hip, her left fist and the haft showing.
# ==================================================================================================================
STAGINGS['C'] = {'line': 'C, turn into profile', 'S': {}, 'N': {}}
_C = STAGINGS['C']
_C['S'][0] = {'base': lambda: parked('S', 0)}
for _k in (2, 3, 4):
    _C['S'][_k] = {'base': (lambda k: lambda: side_swing('W', k))(_k)}
    _C['N'][_k] = {'base': (lambda k: lambda: side_swing('E', k))(_k)}
_C['S'][5] = {'base': lambda: body('S', 5, [('ready', 'over')]),
              'layers': [tool('top', 28, 52, H(0, 0, 3, 1) + [(TF._READY_E, 3, 3)], 15, 13),
                         lay('top', 30, 6, """
..M...........   | the tail over her head, where the head was on 4
...M..........
....M.........
.....M........
......M.......
......MM......
.......MM.....
........MM....
.........MM...
.........MM...
..........MM..
..........MM..
..........MMM.
..........MMM.   | down the right of her hair
..........MMM.
..........MMM.
..........MMM.
..........MMM.
..........MMM.
..........MMM.
..........MMMM
..........MMMM
..........MMMM
..........MMMM
.........MMMMM
.........MMMMM
.........MMMMM
........MMMMMM
........MMMMMM
.......MMMMMMM
.......MMMMMMM   | the head's width over the last third, into it
......MMMMMMMM
......MMMMMMMM
.....MMMMMMMMM
.....MMMMMMMMM
.....MMMMMMMMM
.....MMMMMMMMM
.....MMMMMMMMM
.....MMMMMMMM.
......MMMMMMM.
.......MMMMM..
.........MM...
""")]}
_C['N'][0] = {'base': lambda: parked('N', 0)}
_C['N'][5] = {'base': lambda: body('N', 5, [('hit_n', 'over')]),
              'layers': [tool('back', 3, 38, [(TF._HEAD_UP_W, 0, 0)] + H(8, 10, 1, 1), 13, 11),
                         lay('back', 4, 3, """
.............MMM......   | from over her head (where the head was on 4) round her left side, behind her
..........MMMMMMM.....
........MMMMM...MM....
......MMMM............
.....MMM..............
....MMM...............
...MMM................
...MMM................
..MMM.................
..MMM.................
.MMMM.................
.MMMM.................
.MMMM.................
.MMMM.................
MMMMM.................
MMMMM.................
MMMMM.................
MMMMMM................
MMMMMM................
MMMMMMM...............
MMMMMMM...............
MMMMMMMM..............
MMMMMMMM..............
MMMMMMMMM.............
MMMMMMMMM.............
.MMMMMMMMM............
.MMMMMMMMM............
..MMMMMMMM............
...MMMMMMM............
....MMMMMM............
.....MMMMM............
.......MMM............
""")]}


# ==================================================================================================================
# STAGING D, LOW: no overhead at all; the axe never rises above her shoulders and the swing stays on her right side,
# where Sun Haven's figures act (beside the body, under the head). 0 the ready grip at her right side; 2 the axe drawn
# back at her right hip, the head out beside her waist; 3 a little higher and further back; 4 the fists swing forward to
# her belly, the head trailing beside her; 5 the chop down in front of her right boot, the smear down her right side
# into it. From behind the same on her right side (the screen's right): drawn back toward the camera, chopped away.
# ==================================================================================================================
STAGINGS['D'] = {'line': 'D, low', 'S': {}, 'N': {}}
_D = STAGINGS['D']
_D_CAP_L = """
BBBBB.   | her left shoulder cap; the forearm goes in across her belly to the fists
BBBBBB
BBBBBB
.BBBBB
..BBB.
"""
_D['S'][0] = {'base': lambda: body('S', 0, [('ready', 'over')]), 'layers': [_RREST_S]}
_D['S'][2] = {'base': lambda: body('S', 2),
              'layers': [tool('top', 0, 30, [(TF._H45CW_W, 0, 0)] + H(11, 7, 6, 1, 2)),
                         lay('top', 11, 37, _ARM_RHIP), lay('top', 30, 38, _D_CAP_L)]}
_D['S'][3] = {'base': lambda: body('S', 3),
              'layers': [tool('top', 0, 28, [(TF._H45CW_W, 0, 0)] + H(11, 7, 7, 1, 2)),
                         lay('top', 11, 36, _ARM_RHIP), lay('top', 30, 37, _D_CAP_L)]}
_D['S'][4] = {'base': lambda: body('S', 4, [('ready', 'over')]),
              'layers': [tool('top', 0, 36, [(TF._H45CW_W, 0, 0)] + H(11, 7, 5, 1))]}
_D['S'][5] = {'base': lambda: body('S', 5, [('ready', 'over')]),
              'layers': [tool('top', 6, 51, H(11, 0, 3, -1) + [(TF._READY_W, 0, 3)]),
                         lay('top', 0, 38, """
...M..........   | the tail where the head was on 4, beside her hip
...M..........
...MM.........
...MM.........
...MMM........
...MMM........
...MMMM.......
...MMMMM......
...MMMMMM.....   | the head's width over the last third, into it
...MMMMMMM....
....MMMMMMM...
....MMMMMMMM..
.....MMMMMMMM.
.....MMMMMMMMM
......MMMMMMMM
.......MMMMMMM
.........MMMM.
""")]}
_D_ARM_N2 = """
.BBBBB..   | from behind her right arm down her side to both fists at her right hip, past her outline
.BBBBBB.
.BBBBBB.
..BBBBB.
..BBBBBB
..BBBBBB
...BBBBB
..BBBBBB
..BBBBBB
..BBBBBB
...BBBB.
"""
_D['N'][0] = {'base': lambda: body('N', 0, 'table'), 'layers': [_RREST_N]}
_D['N'][2] = {'base': lambda: body('N', 2, [('ready', 'over')]),
              'layers': [tool('top', 29, 30, [(TF._H45CW, 4, 0)] + H(4, 7, 7, -1, 2)),
                         lay('top', 29, 37, _D_ARM_N2)]}
_D['N'][3] = {'base': lambda: body('N', 3, [('ready', 'over')]),
              'layers': [tool('top', 29, 27, [(TF._H45CW, 4, 0)] + H(4, 7, 8, -1, 2)),
                         lay('top', 29, 36, _D_ARM_N2)]}
_D['N'][4] = {'base': lambda: body('N', 4, [('lift', 'over')]),
              'layers': [tool('top', 29, 36, [(TF._H45CW, 4, 0)] + H(4, 7, 2, -1))]}
_D['N'][5] = {'base': lambda: body('N', 5, [('hang', 'over')]),
              'layers': [tool('back', 28, 44, [(TF._READY_E, 2, 0)], 14, 10),
                         lay('back', 33, 34, """
.......MMMM...   | the smear on her right side, from beside her hip (4) away to the head in front of her foot
.....MMMMMM...
....MMMMMMM...
...MMMMMMMM...
...MMMMMMM....
..MMMMMMM.....
..MMMMMM......
..MMMMM.......
..MMMM........
..MMM.........
..MM..........
""")]}


# ---- checks and the critic's folder ---------------------------------------------------------------------------------
HEADS = ('_HEAD_UP', '_HEAD_UP_W', '_READY_E', '_READY_W', '_H45', '_H45_W', '_H45CW', '_H45CW_W')


def check():
    """every typed layer inside the frame and in B, T or M only; every frame drawn; the axe the locked head's size"""
    bad = 0
    metal = {n: sum(ch in 'smble' for ch in getattr(TF, n)) for n in HEADS}
    for sid, st in STAGINGS.items():
        for f in 'SN':
            for k in DRAWN:
                if k not in st[f]:
                    print(sid, f, k, 'not drawn'); bad += 1
                    continue
                for z, x0, y0, rows in st[f][k].get('layers', []):
                    r = C.part(rows)
                    odd = set(''.join(r)) - set('BTM.')
                    if odd or z not in ('back', 'top'):
                        print(sid, f, k, 'letters or z', odd, z); bad += 1
                    ys = [y0 + j for j, row in enumerate(r) if row.strip('.')]
                    xs = [x0 + i for row in r for i, ch in enumerate(row) if ch != '.']
                    # a tool box may hang past the frame only by rows its own drawing leaves empty (none here)
                    if ys and (min(ys) < 0 or max(ys) > 63 or min(xs) < 0 or max(xs) > 47):
                        print(sid, f, k, 'a layer leaves the frame', (min(xs), min(ys), max(xs), max(ys))); bad += 1
                ch = frame(sid, f, k)
                n = {t: int((ch == t).sum()) for t in 'BTM'}
                print('%s %s%d  body %4d  axe %3d  smear %3d' % (sid, f, k, n['B'], n['T'], n['M']))
    print('the locked heads, metal px each (one size):', metal)
    return bad


def tiles_of(frames, scale):
    return [Image.fromarray(on_ground(rgba(c)), 'RGBA').resize((C.FW * scale, C.FH * scale), Image.NEAREST)
            for c in frames]


def row_sheet(rows, labels, scale, split=5, gap=2, mid=10):
    """rows of frames on the plain ground, a label over each row, a wider gap between S (first `split`) and N"""
    fw, fh = C.FW * scale, C.FH * scale
    n = max(len(r) for r in rows)
    W = 6 + n * (fw + gap * scale) + mid * scale
    lab = 12 if scale >= 2 else 10
    H = 4 + len(rows) * (fh + gap * scale + lab)
    out = Image.new('RGBA', (W, H), (150, 146, 140, 255))
    d = ImageDraw.Draw(out)
    y = 4
    for r, t in zip(rows, labels):
        d.text((6, y - 1), t, fill=(20, 18, 24, 255))
        y += lab
        x = 6
        for i, im in enumerate(tiles_of(r, scale)):
            if i == split:
                x += mid * scale
            out.alpha_composite(im, (x, y))
            x += fw + gap * scale
        y += fh + gap * scale
    return out


def gif_frames(sid, f):
    """the swing's 8 frames at the game's timing: 2 stands in for 1, 5 without its smear for 6, 0 for 7"""
    order = [(0, True), (2, True), (2, True), (3, True), (4, True), (5, True), (5, False), (0, True)]
    return [on_ground(rgba(frame(sid, f, k, sm))) for k, sm in order]


def review(out):
    os.makedirs(out, exist_ok=True)
    rows, labels = [], []
    for sid in sorted(STAGINGS):
        r = strip_frames(sid)
        rows.append(r)
        labels.append('%s    S 0, 2, 3, 4, 5        N 2, 3, 4, 5' % sid)
        for s in (1, 4):
            row_sheet([r], [labels[-1]], s).save(os.path.join(out, 'staging_%s_strip_%dx.png' % (sid, s)))
        for f in 'SN':
            fr = gif_frames(sid, f)
            durs = [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:]
            for s in (1, 4):
                ims = [Image.fromarray(a, 'RGBA').convert('RGB').resize((C.FW * s, C.FH * s), Image.NEAREST)
                       for a in fr]
                ims[0].save(os.path.join(out, 'staging_%s_%s_gametiming_%dx.gif' % (sid, f, s)), save_all=True,
                            append_images=ims[1:], duration=durs, loop=0, disposal=2)
    for s in (1, 4):
        row_sheet(rows, labels, s).save(os.path.join(out, 'stagings_all_%dx.png' % s))


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        sys.exit(1 if check() else 0)
    elif sys.argv[1] == 'review':
        review(sys.argv[2])
    elif sys.argv[1] == 'show':
        show(frame(sys.argv[2], sys.argv[3], int(sys.argv[4])))
