#!/usr/bin/env python3
"""concepts_fb.py: concept-first STAGING thumbnails for HER front and back tool swings (facing S and N), the axe first.

    python3 -I concepts_fb.py check                 every frame drawn, every layer in the frame and in B, T, M only;
                                                    prints each frame's body, axe and smear pixels and the heads' metal
    python3 -I concepts_fb.py review <folder>       the critic's folder: the strips (48x64 frames) at 1x and 4x, the
                                                    swing at the game's timing as GIFs at 1x and 4x
    python3 -I concepts_fb.py review2 <folder>      round 2's critic folder (B1, B2: all 8 frames, S and N): the sheet and
                                                    a strip per version at 1x and 4x, the GIFs at the game's timing;
                                                    check also prints, round the loop, what changes frame to frame
    python3 -I concepts_fb.py review3 <folder>      round 3's critic folder (C1, C2: all 8 frames, S and N): as round 2's,
                                                    and every sheet, strip and GIF again on the game's dark ground (_dark);
                                                    check also prints the axe's path round the loop: the moves after the
                                                    hit (6 -> 7 -> 0) and how far 4 swings out from the line 3-5 (the arc)
    python3 -I concepts_fb.py review4 <folder>      round 4's critic folder (D1, D2: all 8 frames, S and N): as round 3's,
                                                    every frame now the SHOT, her frame and 32 rows of ground under it with
                                                    the TARGET (the stump) where the game puts it; check also prints where
                                                    the target lies and how each hit meets it
    python3 -I concepts_fb.py review5 <folder>      round 5's critic folder (E1, E2: all 8 frames, S and N): as round 4's,
                                                    the stump now in its OWN colours (today's PNG, pasted where the game
                                                    puts it under decision 17), her body, the axe and the smear still flat
    python3 -I concepts_fb.py review6 <folder>      round 6's critic folder (F1, F2, F3: facing N only, all 8 frames, the
                                                    stump 8, 12 and 16 px east of her, shots 64 wide; round 5's E2
                                                    facing S beside them for context, unchanged); check prints how much
                                                    of the cut top shows, the hit on it and the arc
    python3 -I concepts_fb.py verify <judge dir>    rebuild every round's critic folder (r1-r6) and compare it byte for byte
                                                    with <judge dir>/her_fb_concepts_r<n> (the hand-written brief left out)
    python3 -I concepts_fb.py show <id> <S|N> <k>   one frame printed as text with a ruler (for typing the layers)

Round 6 (after the round 5 critic: E2 S 7.0, ready to pixel; N 3.5, the stump's top never seen): facing N only. Under
the test flag she stands off to one side of what she chops (decision 17, refined), so the stump's cut top shows past her
right side and the axe on her right lands on it; F1, F2 and F3 find the offset (ROUND6 below).

Round 5 (after the round 4 critic: D2 S 4.5 / N 2.5, D1 S 4.0 / N 3.0; the axe never reached the stump): decision 17
walks her 8-10 px closer facing S (the stump's base 15 px under her feet) and draws her axe over it on the hit; facing N
the hit is restaged behind her hair onto the stump's cut top, with chips thrown up. E1 takes the coordinator's rulings
literally, E2 is my own answer (ROUND5 below). The stump is drawn in its own colours (flat, its flanks read as a skirt);
two flat marks join the three values: the slit where the blade goes into the wood (K) and the chips (C, D). From behind
the 1 px gaps between her bob's tips and her neck are closed (close_gaps): the stump's lit cut top showed through them
as two eyes.

Round 4(after the round 3 critic: C2 S 5.5 / N 4.0, C1 S 4.0 / N 3.0; C2's S0-S4 and N0-N3 kept): the hit from behind
(N4-N6) and the landing from the front (S5-S6) redrawn two ways, D1 the coordinator's rulings literally, D2 my own, with
the stump she chops in every frame at the game's own spot (ROUND4 below says how it was found). The head keeps its side
lie from 4 into the hit (S4, kept, shows its side). Facing S the stump's top lies 4 rows past her frame, out of the
axe's reach; facing N it stands behind her, only its flanks showing.

Round 3 (after the round 2 critic: B2 S 5.5 / N 4.5, B1 S 5.0 / N 2.5; B2's wind-up kept): B2's S0, S1, S4, N0 and N1
are kept as they are (the same frames); the hit and the raised head are redrawn two ways (ROUND3). C1 follows the
coordinator's rulings literally: the raised head a new flat view (the side of the head tilted back, a lopsided wedge
whose bit and poll leave the silhouette) on an upright handle with 15 rows of handle under it; S5's comet straight down
the handle's line from where the head was on 4, widening steadily to the head's width; S6 the fists down the handle to
the head; S7 halfway back up her right side; N4 further out; N5 the comet down her right outline into the head, which
sits half over her outline with the handle from her fist under it; N6 the head down, nothing left of the comet. C2 is
my own: the same wedge square to a handle leaning in toward her crown; the whole hit on her right side facing S as it
is facing N (the head in front of her right boot, the comet bowing down outside her outline the whole way into it), and
from behind the head wholly outside her outline. Every sheet is also shown on the game's dark ground (the tilled soil).

Round 2 (after the round 1 critic picked B): two versions of B, every frame 0-7 with no stand-ins (ROUND2 below). B1
follows the critic's frame-by-frame for B; B2 is my own variation (the axe rests on her shoulder, her elbow rather than
a fist leaves her outline on the wind-up, and from behind the chop comes down her right side so the head never crosses
her back). The chop's smear is a COMET in both: 1 px where the head was on 4, widening steadily to the head's width
over its last third, curved toward her shoulders, outside her outline but for its last rows, into the head with no gap.
The one new drawing is the head END ON (facing S on the chop, the edge down, lopsided), typed once as a flat silhouette.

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
        'M': '#bab2a7',             # the smear, L* about 73
        'X': '#9b9389'}             # round 4: the TARGET (the stump she chops), L* about 62, judging only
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
    # facing S kept as AXE_S_R4 once the finished S replaced it, facing N as AXE_N_R4 once the finished N did
    e = (TF.AXE_S_R4 if f == 'S' else TF.AXE_N_R4 if f == 'N' else TF.AXE[f])[k]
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
        if x < 0 or y < 0:      # tools_f._put would wrap a negative place round to the box's far side
            raise ValueError('an axe part placed at a negative offset (%d, %d): move the head over in its box' % (x, y))
        w, h = max(w, x + max(len(r) for r in rows)), max(h, y + len(rows))
    return '\n'.join(as_tone_rows(TF._put(w, h, parts), 'T'))


STAGINGS = {}     # filled below: {id: {'line': ..., 'S': {k: frame spec}, 'N': {...}}}


def is_smear(rows):
    return set(''.join(C.part(rows))) <= set('M.')


def body_holes(chars):
    """the empty pixels of a composed frame that the frame's border cannot reach (4-connected) and whose every
    neighbour outside the hole is her body (B): gaps inside her figure, never a loop closed by the axe"""
    h, w = chars.shape
    seen = np.zeros((h, w), bool)
    todo = [(y, x) for y in range(h) for x in range(w) if (y in (0, h - 1) or x in (0, w - 1)) and chars[y, x] == '.']
    for y, x in todo:
        seen[y, x] = True
    while todo:
        y, x = todo.pop()
        for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= yy < h and 0 <= xx < w and not seen[yy, xx] and chars[yy, xx] == '.':
                seen[yy, xx] = True
                todo.append((yy, xx))
    holes = []
    left = (chars == '.') & ~seen
    while left.any():
        ys, xs = np.nonzero(left)
        comp, todo = [], [(ys[0], xs[0])]
        left[ys[0], xs[0]] = False
        rim = set()
        while todo:
            y, x = todo.pop()
            comp.append((y, x))
            for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if left[yy, xx]:
                    left[yy, xx] = False
                    todo.append((yy, xx))
                elif chars[yy, xx] != '.':
                    rim.add(chars[yy, xx])
        if rim == {'B'}:
            holes.append(comp)
    return holes


NECK = range(17, 32)     # the columns of her neck and the tips of her bob beside it, from behind


def close_gaps(chars):
    """fill body_holes with her body, and the 1 px slots beside her neck (body left, right and above, in NECK) that
    open into the notch at her shoulder; in place, returns how many px"""
    n = 0
    for comp in body_holes(chars):
        for y, x in comp:
            chars[y, x] = 'B'
            n += 1
    for y in range(1, C.FH):
        for x in NECK:
            if chars[y, x] == '.' and chars[y, x - 1] == chars[y, x + 1] == chars[y - 1, x] == 'B':
                chars[y, x] = 'B'
                n += 1
    return n


def frame(sid, f, k, smear=True):
    """a staging's frame k facing f: (chars) composed as back layers, her body, then top layers; smear=False leaves the
    smear out (the GIFs' stand-in for the follow-through, 6)"""
    spec = (STAGINGS[sid] if sid in STAGINGS else ROUND2[sid] if sid in ROUND2 else ROUND3[sid] if sid in ROUND3
            else ROUND4[sid] if sid in ROUND4 else ROUND5[sid] if sid in ROUND5 else ROUND6[sid])[f][k]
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
    if (sid in ROUND5 or sid in ROUND6) and f == 'N':
        close_gaps(out)             # round 5: the gaps her back view leaves at her neck showed the stump as two eyes
    return out


def rgba(chars):
    return C.render(chars, TONE)


def on_ground(a, ground=None):
    """a flat frame on the plain ground (opaque); round 3 also on the game's dark ground (GROUND_DARK)"""
    g = np.zeros_like(a)
    g[..., :3] = C.hexrgb(ground or GROUND)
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


# ==================================================================================================================
# ROUND 2: staging B refined on the round 1 critic's frame-by-frame notes, two versions, ALL EIGHT frames (0-7) facing S
# and N, at the game's timing. The method is round 1's: three flat values, her locked figure changed only where the pose
# changes (the arms typed here in B), the axe the locked side-on drawings placed (never redrawn), its outline left out.
# One new drawing: the head END ON (coming at the camera, the edge down), typed once here as a flat silhouette.
# ==================================================================================================================
ROUND2 = {}       # {'B1': {'line': ..., 'S': {k: spec}, 'N': {...}}, 'B2': ...}
ALL = tuple(range(8))

# the head end on, the edge down (facing S on the chop): lopsided, so it says axe and not a bell or a stone: the eye on
# top where the handle goes in, the butt standing 2 px out on the side it came from (the screen's left), the cheek's
# left side straight, the bit flaring the other way only, its edge a convex crescent 7 px across. A NEW view: the locked
# side-on views stay for the side-on frames
_END_S = """
...TTTT....
.TTTTTTT...
TTTTTTTTT..
...TTTTTTT.
...TTTTTTTT
..TTTTTTTTT
.TTTTTTTTTT
..TTTTTTTT.
.....TTT...
"""

# ---- B1: the critic's frame-by-frame for B, exactly ---------------------------------------------------------------
ROUND2['B1'] = {'line': 'B1, over the shoulder (the critic\'s notes)', 'S': {}, 'N': {}}
_B1 = ROUND2['B1']
_FIST_R = """
.BBBB.   | her right arm down her side, the fist out from the hip holding the handle (the haft runs under it)
BBBBBB
BBBBBB
.BBBBB
..BBBB
..BBBB
.BBBBB
BBBBB.
BBBBB.
BBBB..
BBBB..
BBBB..
"""
_B1['S'][0] = {'base': lambda: body('S', 0),       # the rest: the axe held upright at her right side, the head up beside
               'layers': [tool('top', 0, 19, [(TF._H45, 0, 0)] + H(3, 11, 26, 1, 3)),     # her hair, clear of the boot,
                          lay('top', 11, 37, _FIST_R)]}                                     # the handle down past the fist
_B1['S'][1] = {'base': lambda: body('S', 1),       # the lift: the fists come up to her chest, the head rises
               'layers': [tool('top', 0, 13, [(TF._H45, 0, 0)] + H(3, 11, 20, 1, 4)),
                          lay('top', 8, 35, """
..BBBB...   | both fists at her right breast, the right one 1 px past the hair's flick
.BBBBBB..
BBBBBBBB.
BBBBBBBBB
.BBBBBBBB
..BBBBBBB
...BBBBBB
""")]}
_B1['S'][2] = {'base': lambda: body('S', 2),       # the wind-up: the right fist 2-3 px outside the hair's left edge at
               'layers': [tool('top', 0, 7, [(TF._H45, 0, 0)] + H(3, 11, 16, 1, 5)),      # shoulder height, the head
                          lay('top', 4, 32, """
.BBBB....   | the right fist out past the hair at shoulder height, the left under it
BBBBBB...
BBBBBBB..
BBBBBBBB.
.BBBBBBBB
..BBBBBBB
...BBBBBB
""")]}
_B1['S'][3] = {'base': lambda: body('S', 3),       # the top: the head 4 px higher, the handle upright
               'layers': [tool('top', 1, 3, [(TF._H45, 0, 0)] + H(3, 11, 17, 0, 1)),
                          lay('top', 3, 30, """
.BBBB....   | the fists 2 px higher
BBBBBB...
BBBBBBB..
BBBBBBBB.
.BBBBBBBB
..BBBBBBB
...BBBBBB
""")]}
_B1['S'][4] = {'base': lambda: body('S', 4),       # the strike starts: the fists drop to her right hip 2 px outside her
               'layers': [tool('top', 0, 19, [(TF._H45, 0, 0)] + H(3, 11, 15, 1, 1)),     # side, the head trails at
                          lay('top', 15, 37, """
..BBBB   | her right arm down her side to both fists at the hip
.BBBBB
.BBBBB
.BBBBB
.BBBBB
..BBBB
.BBBBB
BBBBBB
BBBBBB
BBBBBB
.BBBB.
""")]}
_B1_COMET_S5 = """
......M.................   | the tail where the head was on 4 (ear height, outside her hair), 1 px
......M.................
......M.................
.....M..................
.....M..................
.....M..................
.....M..................
.....M..................
....M...................
....M...................
....M...................
....M...................
....M...................   | past the hair's flick, a px clear of it
...MM...................
...MM...................
...MM...................
...MM...................
...MMM..................
...MMM..................
...MMM..................
....MMM.................
....MMM.................
....MMMM................
.....MMM................
.....MMMM...............
.....MMMMM..............   | the last third: widening steadily, curving in toward her shoulders' side
......MMMMM.............
......MMMMMM............
.......MMMMMM...........
.......MMMMMMMM.........   | over her hem
........MMMMMMMMM.......
.........MMMMMMMMMM.....
..........MMMMMMMMMMM...
............MMMMMMMMMM..   | into the head with no gap (the head is laid over its end)
..............MMMMMMMMM.
................MMMMMMM.
...................MMMM.
"""
_FISTS_RB = """
.BBB.   | both fists at the right of her belly, 1-2 px past her waist (the arms inside her outline)
BBBBB
BBBBB
.BBBB
"""
_B1['S'][5] = {'base': lambda: body('S', 5),       # the chop: the fists at her belly, the handle slanting down from them
               'layers': [lay('top', 0, 24, _B1_COMET_S5),     # (never straight down her middle) into the head end on,
                          lay('top', 16, 45, _FISTS_RB),       # centred in front of her boots (columns 19-29, rows 55-63)
                          tool('top', 18, 47, H(0, 0, 8, 1, 2)),
                          lay('top', 19, 55, _END_S)]}
_B1['S'][6] = {'base': lambda: body('S', 6),       # the follow-through: the head still in the bite, she rises a px, the
               'layers': [lay('top', 13, 52, """
.....M..   | what is left of the comet: its last rows, narrowed, still touching the head
...MMMM.
.MMMMMMM
..MMMMMM
....MMMM
"""),                                               # fists a px up the handle
                          lay('top', 16, 44, _FISTS_RB),
                          tool('top', 18, 46, H(0, 0, 9, 1, 2)),
                          lay('top', 19, 55, _END_S)]}
_B1['S'][7] = {'base': lambda: body('S', 7),       # the recovery: the head out of the bite and swinging back up her right
               'layers': [tool('top', 0, 34, [(TF._H45, 0, 0)] + H(3, 11, 5, 2, 1)),     # side, the fists at her hip
                          lay('top', 14, 38, """
..BBBB   | her right arm down her side to both fists at the hip
.BBBBB
.BBBBB
.BBBBB
.BBBBB
..BBBB
.BBBBB
BBBBBB
BBBBBB
BBBBBB
.BBBB.
""")]}

_FIST_RN = """
.BBBB.   | from behind her right arm down her side, the fist out from the hip holding the handle (the haft under it)
BBBBBB
BBBBBB
BBBBB.
BBBB..
BBBB..
BBBBB.
.BBBBB
.BBBBB
..BBBB
..BBBB
..BBBB
"""
_B1['N'][0] = {'base': lambda: body('N', 0),       # the rest from behind: the same upright hold at her right side
               'layers': [tool('top', 34, 19, [(TF._H45_W, 0, 0)] + H(9, 11, 26, -1, 3)),
                          lay('top', 31, 37, _FIST_RN)]}
_B1['N'][1] = {'base': lambda: body('N', 1),       # the lift: the fists up to her right shoulder, the head rises
               'layers': [tool('top', 34, 13, [(TF._H45_W, 0, 0)] + H(9, 11, 20, -1, 4)),
                          lay('top', 30, 35, """
...BBBB..   | her right arm bent, the fists by her right shoulder, past it
..BBBBBB.
.BBBBBBBB
BBBBBBBBB
BBBBBBBB.
BBBBBBB..
BBBBBB...
""")]}
_B_ELBOW_N2 = """
BBBB....   | from behind her right elbow out from the shoulder, past her outline (the fists are in front of her)
BBBBBBB.
BBBBBBBB
.BBBBBBB
..BBBBB.
...BBB..
"""
_B1['N'][2] = {'base': lambda: body('N', 2),       # the wind-up: the head up over her right shoulder, the elbow out
               'layers': [tool('top', 27, 7, [(TF._H45_W, 8, 0)] + H(14, 11, 17, -1, 2)),
                          lay('top', 30, 34, _B_ELBOW_N2)]}
_B1['N'][3] = {'base': lambda: body('N', 3),       # the top: the head 4 px higher, the handle more upright, the elbow up
               'layers': [tool('top', 28, 3, [(TF._H45_W, 8, 0)] + H(14, 11, 18, -1, 6)),
                          lay('top', 30, 32, _B_ELBOW_N2)]}
_B1['N'][4] = {'base': lambda: body('N', 4),       # the strike starts: the fists come forward over her right shoulder
               'layers': [tool('back', 7, 0, [(TF._H45CW_W, 0, 0)] + H(12, 7, 14, 1, 1)),  # (the elbow drops), the head
                          lay('top', 29, 35, """
BBBB.   | her right upper arm, the elbow in, a px past the shoulder
BBBBB
.BBBB
..BB.
""")]}                                              # trails over her crown on its way down her left side
_B1_COMET_N5 = """
..............M   | the tail where the head was on 4 (over her crown), 1 px
.............M.
............M..
...........M...
..........M....
.........M.....
........M......
.......M.......
......M........
......M........
.....M.........
.....M.........
....M..........
....M..........
....M..........
...M...........
...M...........
...MM..........   | down her left outline, clear of her hair
...MM..........
...MM..........
...MM..........
...MM..........
...MMM.........
...MMM.........
...MMM.........
...MMMM........
...MMMM........   | the last third: widening steadily to the head's width
...MMMMM.......
...MMMMMM......
...MMMMMMM.....
....MMMMMMM....
....MMMMMMMM...
.....MMMMMMM...   | into the head, under her flick
"""
_B1['N'][5] = {'base': lambda: body('N', 5),       # the chop lands away from the camera at her left hip, 3-4 px further
               'layers': [lay('back', 2, 9, _B1_COMET_N5),      # in than round 1: her left fist and 3-4 px of handle
                          tool('back', 7, 42, [(TF._HEAD_UP_W, 0, 0)] + H(8, 10, 2, 0), 13, 12),   # show outside her
                          lay('top', 14, 52, """
.BBB.   | her left fist past her waist, on the handle
BBBBB
BBBBB
.BBB.
""")]}                                              # outline, the head beside her hip, the comet up her left outline
_B1['N'][6] = {'base': lambda: body('N', 6),       # the follow-through: the axe comes back up her left side, the head
               'layers': [tool('top', 0, 25, [(TF._H45_W, 0, 0)] + H(9, 11, 6, 1, 1)),    # at her shoulder, the fists
                          lay('top', 14, 40, """
.BBB.   | both fists at her left side, past her waist
BBBBB
BBBBB
BBBB.
""")]}                                              # past her left side
_B1['N'][7] = {'base': lambda: body('N', 7),       # the recovery: the head passes back over her crown on its way to the
               'layers': [tool('back', 9, 0, [(TF._H45CW, 10, 0)] + H(9, 7, 14, -1, 2))]}  # rest at her right side

# ---- B2: my own variation: the axe rests on her shoulder, her ELBOW (not a fist) leaves her outline on the wind-up, and
# from behind the chop comes down her right side, so the head never crosses her back ---------------------------------
ROUND2['B2'] = {'line': 'B2, over the shoulder (the elbow; one side from behind)', 'S': {}, 'N': {}}
_B2 = ROUND2['B2']
_ARM_CHEST = """
..BBBB.   | both fists at her right breast, a px past the hair's flick, the forearms inside her outline
.BBBBBB
BBBBBBB
BBBBBBB
.BBBBBB
..BBBBB
"""
_B2['S'][0] = {'base': lambda: body('S', 0),       # the rest: the axe on her right shoulder, the head up beside her hair,
               'layers': [tool('top', 0, 11, [(TF._H45, 0, 0)] + H(3, 11, 17, 1, 2)),     # the handle down to her
                          lay('top', 11, 36, _ARM_CHEST)]}                                  # fists at her breast
_B2['S'][1] = {'base': lambda: body('S', 1),       # the lift: the head off the shoulder, 3 px up, the elbow starts out
               'layers': [tool('top', 0, 8, [(TF._H45, 0, 0)] + H(3, 11, 16, 1, 3)),
                          lay('top', 6, 32, """
...BBBB..   | the fists come up to her shoulder, the elbow 1-2 px past the flick
..BBBBBB.
.BBBBBBBB
BBBBBBBBB
BBBBBBBB.
.BBBBBB..
""")]}
_ELBOW_S = """
.....BBBB   | her right arm raised: the fists by her ear (in her hair's edge), the forearm down to the ELBOW out past
....BBBBB   | her outline at shoulder height, the upper arm back in to her shoulder
...BBBBB.
..BBBBB..
.BBBBB...
BBBBBB...
BBBBBBB..
BBBBBBBBB
.BBBBBBBB
..BBBBBBB
"""
_B2['S'][2] = {'base': lambda: body('S', 2),       # the wind-up: the elbow out, the head high over her right shoulder
               'layers': [tool('top', 2, 2, [(TF._H45, 0, 0)] + H(3, 11, 13, 1, 6)),
                          lay('top', 1, 26, _ELBOW_S)]}
_B2['S'][3] = {'base': lambda: body('S', 3),       # the top: the head 2 px higher and the handle upright, the elbow up
               'layers': [tool('top', 3, 0, [(TF._H45, 0, 0)] + H(3, 11, 13, 0, 1)),
                          lay('top', 1, 23, _ELBOW_S)]}
_B2['S'][4] = {'base': lambda: body('S', 4),       # the strike starts: the elbow drops in, the fists to her right
               'layers': [tool('top', 0, 20, [(TF._H45, 0, 0)] + H(3, 11, 8, 1, 1)),      # shoulder, the head trails
                          lay('top', 9, 35, """
..BBBB...   | both fists at the front of her right shoulder, past the flick; the elbow in at her side
.BBBBBB..
BBBBBBBB.
BBBBBBBBB
.BBBBBBBB
..BBBBBBB
...BBBBBB
.....BBBB
""")]}                                              # down outside her hair to ear height, the handle steep
_B2_COMET_S5 = """
......M.................   | the tail where the head was on 4, 1 px
......M.................
.....M..................
.....M..................
.....M..................
.....M..................
.....M..................
....M...................
....M...................
....M...................
....M...................
....M...................
...MM...................   | past the hair's flick, a px clear of it
...MM...................
...MM...................
...MM...................
...MMM..................
...MMM..................
...MMM..................
....MMM.................
....MMMM................
.....MMMM...............
.....MMMMM..............   | the last third: widening steadily, curving in toward her shoulders' side
......MMMMM.............
......MMMMMM............
.......MMMMMMM..........
.......MMMMMMMM.........   | over her hem
........MMMMMMMMM.......
.........MMMMMMMMMM.....
..........MMMMMMMMMMM...
............MMMMMMMMMM..   | into the head with no gap
..............MMMMMMMMM.
................MMMMMMM.
...................MMMM.
"""
_B2['S'][5] = {'base': lambda: body('S', 5),       # the chop: as B1 (the head end on, centred in front of her boots)
               'layers': [lay('top', 0, 27, _B2_COMET_S5),
                          lay('top', 16, 45, _FISTS_RB),
                          tool('top', 18, 47, H(0, 0, 8, 1, 2)),
                          lay('top', 19, 55, _END_S)]}
_B2['S'][6] = {'base': lambda: body('S', 6),
               'layers': [lay('top', 13, 52, """
.....M..   | what is left of the comet, touching the head
...MMMM.
.MMMMMMM
..MMMMMM
....MMMM
"""),
                          lay('top', 16, 44, _FISTS_RB),
                          tool('top', 18, 46, H(0, 0, 9, 1, 2)),
                          lay('top', 19, 55, _END_S)]}
_B2['S'][7] = {'base': lambda: body('S', 7),       # the recovery: the head swings back up her right side toward the
               'layers': [tool('top', 0, 27, [(TF._H45, 0, 0)] + H(3, 11, 7, 1, 1)),      # shoulder, the fists at her
                          lay('top', 9, 37, """
..BBBB...
.BBBBBB..
BBBBBBBB.
BBBBBBBBB
.BBBBBBBB
..BBBBBBB
""")]}                                              # right breast

# facing N (her right is the screen's right): the same on her right side; the chop comes down her right side and lands
# away from the camera past her right hip, her right fist and the handle showing; the comet down her right outline
_ARM_CHEST_N = """
.BBBB..   | from behind: her right arm bent, the fists at her right shoulder in front of her, the arm a px past it
BBBBBB.
BBBBBBB
BBBBBBB
BBBBBB.
BBBBB..
"""
_B2['N'][0] = {'base': lambda: body('N', 0),
               'layers': [tool('top', 34, 11, [(TF._H45_W, 0, 0)] + H(9, 11, 17, -1, 2)),
                          lay('top', 29, 35, _ARM_CHEST_N)]}
_B2['N'][1] = {'base': lambda: body('N', 1),
               'layers': [tool('top', 34, 8, [(TF._H45_W, 0, 0)] + H(9, 11, 16, -1, 3)),
                          lay('top', 30, 32, """
..BBBB...
.BBBBBB..
BBBBBBBB.
BBBBBBBBB
.BBBBBBBB
..BBBBBB.
""")]}
_ELBOW_N = """
BBBB.....   | from behind her right elbow out past her outline at shoulder height (the fists are in front of her)
BBBBB....
.BBBBB...
..BBBBB..
...BBBBB.
...BBBBBB
..BBBBBBB
BBBBBBBBB
BBBBBBBB.
BBBBBBB..
"""
_B2['N'][2] = {'base': lambda: body('N', 2),
               'layers': [tool('top', 32, 2, [(TF._H45_W, 0, 0)] + H(9, 11, 13, -1, 6)),
                          lay('top', 38, 26, _ELBOW_N)]}
_B2['N'][3] = {'base': lambda: body('N', 3),
               'layers': [tool('top', 31, 0, [(TF._H45_W, 0, 0)] + H(9, 11, 13, 0, 1)),
                          lay('top', 38, 23, _ELBOW_N)]}
_B2['N'][4] = {'base': lambda: body('N', 4),
               'layers': [tool('top', 34, 20, [(TF._H45_W, 0, 0)] + H(9, 11, 8, -1, 1)),
                          lay('top', 30, 35, """
...BBBB..   | the elbow drops in, both fists at the front of her right shoulder, past it
..BBBBBB.
.BBBBBBBB
BBBBBBBBB
BBBBBBBB.
BBBBBBB..
BBBBBB...
BBBB.....
""")]}
_B2_COMET_N5 = """
......M...   | the tail where the head was on 4 (ear height, outside her hair), 1 px
......M...
......M...
.......M..
.......M..
.......M..
.......M..
.......M..
.......M..
.......M..   | down her right outline, clear of her hair and shoulder
......MM..
......MM..
......MM..
.....MMM..
.....MMMM.   | the last third, widening steadily, curving in toward her
....MMMMM.
...MMMMMM.
..MMMMMMM.
..MMMMMMM.   | into the head beside her hip (the head laid over its end)
..MMMMMM..
...MMMM...
"""
_B2['N'][5] = {'base': lambda: body('N', 5),       # the chop lands away from the camera past her right hip
               'layers': [lay('back', 34, 25, _B2_COMET_N5),
                          tool('back', 30, 40, [(TF._HEAD_UP, 0, 0)] + H(0, 10, 2, 0), 13, 12),
                          lay('top', 30, 52, """
.BBB.   | her right fist past her waist, on the handle
BBBBB
BBBBB
.BBB.
""")]}
_B2['N'][6] = {'base': lambda: body('N', 6),
               'layers': [lay('back', 37, 38, """
.MM...   | what is left of the comet, touching the head
.MMMM.
MMMMMM
MMMMM.
"""),
                          tool('back', 30, 40, [(TF._HEAD_UP, 0, 0)] + H(0, 10, 2, 0), 13, 12),
                          lay('top', 30, 51, """
.BBB.
BBBBB
BBBBB
.BBB.
""")]}
_B2['N'][7] = {'base': lambda: body('N', 7),
               'layers': [tool('top', 34, 27, [(TF._H45_W, 0, 0)] + H(9, 11, 7, -1, 1)),
                          lay('top', 30, 37, """
...BBBB..
..BBBBBB.
.BBBBBBBB
BBBBBBBBB
BBBBBBBB.
BBBBBB...
""")]}

# ==================================================================================================================
# ROUND 3: B2 won round 2 (S 5.5, N 4.5); its wind-up is kept (S0, S1, S4 and N0, N1 are B2's own frames, the same
# objects). This round redraws the HIT and the raised head, two versions, C1 (the coordinator's rulings, literally) and
# C2 (my own answer to the same misreads), all 8 frames facing S and N, every sheet on the light ground and on the
# game's dark ground (the tilled soil's base tone).
# ==================================================================================================================
ROUND3 = {}
GROUND_DARK = '#704a2e'             # the game's tilled soil, its base tone (main.js soilTile, judge.py soil_tile): L* 35

# the head RAISED (2-3), a new flat view typed once: the side of the head, tilted back so the bit points up and out,
# a lopsided wedge (the bit's convex edge 7-8 px from the top horn down to the beard, the cheek narrowing to the eye,
# the poll a 2-3 px stub past the handle on the other side, a notch between the beard and the eye), so its edge and
# poll leave the silhouette as an axe's and it is never a round cap. The handle (2 px) enters the eye from below at
# columns 7-8. _RAISE_N is its mirror (facing N the swing is on the screen's right)
_RAISE_S = """
.TT.........
TTTT........
TTTTT..TT...
TTTTTTTTTTT.
TTTTTTTTTTTT
TTTTTTTTTTT.
TTTTT..TT...
TTTT...TT...
.TT....TT...
"""
_RAISE_N = '\n'.join(r[::-1] for r in _RAISE_S.strip('\n').split('\n'))


def rows_of(text):
    return text.strip('\n').split('\n')


def haft(x, y, n, dx=0, every=1, w=2):
    """a handle in T: n rows from (x, y) (its left column), stepping dx columns every `every` rows, w px wide; a layer's
    rows (hand-chosen staircase, as tools_f._steps, in the flat tone)"""
    xs = [x + dx * (k // every) for k in range(n)]
    x0 = min(xs)
    W = max(xs) - x0 + w
    rows = []
    for k in range(n):
        r = ['.'] * W
        for i in range(w):
            r[xs[k] - x0 + i] = 'T'
        rows.append(''.join(r))
    return ('top', x0, y, '\n'.join(rows))


def at(z, x0, y0, text):
    return (z, x0, y0, text)


ROUND3['C1'] = {'line': 'C1, the hit redrawn (the rulings)', 'S': {}, 'N': {}}
ROUND3['C2'] = {'line': 'C2, the hit redrawn (my own)', 'S': {}, 'N': {}}
_C1, _C2 = ROUND3['C1'], ROUND3['C2']
for _v in (_C1, _C2):
    for _k in (0, 1, 4):
        _v['S'][_k] = _B2['S'][_k]          # kept: B2's rest on the shoulder, the lift, the start of the strike
    for _k in (0, 1):
        _v['N'][_k] = _B2['N'][_k]

# ---- C1 -------------------------------------------------------------------------------------------------------------
# S2-3: the elbow kept (B2's arm), the fists by her ear; the handle upright, 14 rows of it between the fists and the
# head's beard (B2 showed 11), the head raised as the wedge, slanted on it: the bit up and out past the handle's top,
# the poll toward her
_C1['S'][2] = {'base': lambda: body('S', 2),
               'layers': [lay('top', 1, 26, _ELBOW_S), haft(7, 12, 14), at('top', 0, 3, _RAISE_S)]}
_C1['S'][3] = {'base': lambda: body('S', 3),
               'layers': [lay('top', 1, 23, _ELBOW_S), haft(7, 9, 14), at('top', 0, 0, _RAISE_S)]}
_C1['N'][2] = {'base': lambda: body('N', 2),
               'layers': [lay('top', 38, 26, _ELBOW_N), haft(39, 12, 14), at('top', 36, 3, _RAISE_N)]}
_C1['N'][3] = {'base': lambda: body('N', 3),
               'layers': [lay('top', 38, 23, _ELBOW_N), haft(39, 9, 14), at('top', 36, 0, _RAISE_N)]}

# S5: the chop lands where B2's did (the head end on, centred in front of her boots, the handle slanting from both fists
# at the right of her belly a column every 2 rows); the comet runs from where the head was on 4 (ear height, outside her
# hair) straight down ALONG THE HANDLE'S LINE, 1 px for its first third, then widening steadily (2, 3, ... 8 px across,
# about 7 across the stroke) under the fists and the handle into the head with no gap: no curl at its end, no hem
_C1_COMET_S5 = """
.M.....................   | the tail where the head was on 4 (ear height, outside her hair), 1 px
.M.....................
..M....................
..M....................
...M...................
...M...................
....M..................
....M..................   | over the lower left of her hair, on the handle's line
.....M.................
......M................
......MM...............   | widening steadily: 2 px
.......MM..............
.......MM..............
........MM.............
........MM.............
........MMM............   | 3 px
.........MMM...........
.........MMM...........
..........MMM..........
..........MMMM.........   | 4 px, past her waist
...........MMMM........
...........MMMM........
...........MMMMM.......   | 5 px, under the fists
............MMMMM......
............MMMMM......
............MMMMMM.....   | 6 px, under the handle
.............MMMMMM....
.............MMMMMMM...   | 7 px
.............MMMMMMM...
.............MMMMMMMM..   | the head's full width (about 7 across the stroke)
..............MMMMMMMM.
..............MMMMMMMM.   | into the head (laid over its end)
"""
_C1['S'][5] = {'base': lambda: body('S', 5),
               'layers': [lay('top', 5, 24, _C1_COMET_S5),
                          lay('top', 16, 45, _FISTS_RB),
                          tool('top', 18, 47, H(0, 0, 8, 1, 2)),
                          lay('top', 19, 55, _END_S)]}
# S6: the head stays in the bite; the fists come down the handle to just over it (2 rows of handle show, joined to the
# head's eye), so no slant stands alone over her apron; nothing is left of the comet
_C1['S'][6] = {'base': lambda: body('S', 6),
               'layers': [lay('top', 17, 49, _FISTS_RB),
                          tool('top', 20, 53, H(0, 0, 2, 0)),
                          lay('top', 19, 55, _END_S)]}
# S7: out of the bite and back up her right side, halfway to the rest: the fists at her right hip past her side, the
# head trailing out beside her waist on a shallow handle
_ARM_RHIP7 = """
..BBBBB   | her right arm down her side to both fists at the hip, past her outline
.BBBBBB
BBBBBBB
BBBBBBB
.BBBBB.
"""
_C1['S'][7] = {'base': lambda: body('S', 7),
               'layers': [tool('top', 2, 37, [(TF._H45_W, 0, 0)] + H(8, 11, 3, 2, 1)),
                          lay('top', 14, 47, _ARM_RHIP7)]}

# N4: the head swung OUT, at ear height outside her hair, 2 px further out than B2's and turned so its bit faces out
# (the 45 degree view whose handle runs down toward her, as its lie asks); B2's fists at the front of her right shoulder
_ARM_SHOULDER_N = """
...BBBB..   | the elbow drops in, both fists at the front of her right shoulder, past it
..BBBBBB.
.BBBBBBBB
BBBBBBBBB
BBBBBBBB.
BBBBBBB..
BBBBBB...
BBBB.....
"""
_C1['N'][4] = {'base': lambda: body('N', 4),
               'layers': [tool('top', 32, 20, [(TF._H45, 4, 0)] + H(6, 11, 5, -1, 1)),
                          lay('top', 30, 35, _ARM_SHOULDER_N)]}
# N5: the comet from where the head was on 4, 1 px, down outside her right outline, widening to the head's full width
# over its last third and into the head with no gap; the head (end on, the edge down) sits half over her outline at her
# hip, the half over her drawn whole (seen past her side); the handle from her fist under it runs up across it to its
# eye (in front of it, nearer the camera)
_C1_COMET_N5 = """
...........M   | the tail where the head was on 4 (ear height, outside her hair), 1 px
...........M
...........M
...........M
...........M
...........M
...........M
..........M.
..........MM   | down her right outline, clear of her hair: 2 px
..........MM
.........MM.
.........MM.
........MMM.   | the last third, widening steadily
........MMM.
.......MMMM.
......MMMMM.
.....MMMMMM.
....MMMMMMM.   | the head's full width
...MMMMMMM..
..MMMMMMM...
.MMMMMMM....   | into the head's top (the head laid over it)
.MMMMMM.....
..MMMMM.....
"""
_N5_FIST = """
.BBBB.   | her right fist past her hip, on the handle
BBBBBB
BBBBBB
.BBBB.
"""
_ARM_DOWN_N = """
BBBBBBB   | from behind her right arm down her side from the shoulder (filling the notch the bare body leaves) to the hip
BBBBBBB
..BBBB.
..BBBB.
..BBBB.
..BBBB.
..BBBB.
..BBBB.
..BBBB.
..BBBB.
..BBBB.
..BBBB.
..BBBB.
..BBBB.
"""
_C1['N'][5] = {'base': lambda: body('N', 5),
               'layers': [lay('back', 31, 22, _C1_COMET_N5),
                          lay('top', 28, 39, _ARM_DOWN_N),
                          lay('top', 27, 42, _END_S),
                          tool('top', 30, 42, H(0, 0, 11, 0)),
                          lay('top', 30, 53, _N5_FIST)]}
# N6: the head stays down; the fist a row lower on the handle; nothing is left of the comet (no stub)
_C1['N'][6] = {'base': lambda: body('N', 6),
               'layers': [lay('top', 28, 40, _ARM_DOWN_N),
                          lay('top', 27, 42, _END_S),
                          tool('top', 30, 42, H(0, 0, 12, 0)),
                          lay('top', 30, 54, _N5_FIST)]}
# N7: back up her right side (B2's), the head out beside her shoulder
_C1['N'][7] = _B2['N'][7]

# ---- C2: my own answer to the same misreads --------------------------------------------------------------------------
# The whole swing stays on her RIGHT side facing S as it does facing N: the head lands in front of her right boot, so the
# comet runs down outside her outline the whole way (it never crosses her hair or her body, where a light band read as a
# sash or a sword in round 1) and into the head along the handle's line, bowing out only past her hair; from behind
# the head lands wholly outside her right outline at her hip, every pixel of it seen, the handle in view from her fist to
# it. The raised head is the same wedge, but SQUARE to a handle that leans in toward her crown (one lie, as a real axe),
# so the wind-up's head starts inward, swings out on 4 and comes back in on 5: an arc both ways
_C2['S'][2] = {'base': lambda: body('S', 2),
               'layers': [lay('top', 1, 26, _ELBOW_S), haft(11, 13, 13, -1, 3), at('top', 4, 4, _RAISE_S)]}
_C2['S'][3] = {'base': lambda: body('S', 3),
               'layers': [lay('top', 1, 23, _ELBOW_S), haft(11, 10, 13, -1, 3), at('top', 4, 1, _RAISE_S)]}
_C2['N'][2] = {'base': lambda: body('N', 2),
               'layers': [lay('top', 38, 26, _ELBOW_N), haft(35, 13, 13, 1, 3), at('top', 32, 4, _RAISE_N)]}
_C2['N'][3] = {'base': lambda: body('N', 3),
               'layers': [lay('top', 38, 23, _ELBOW_N), haft(35, 10, 13, 1, 3), at('top', 32, 1, _RAISE_N)]}

# S5: the fists at her right hip, past her outline; the handle slanting down from them into the head end on in front of
# her right boot (half on the ground beside it); the comet from where the head was on 4, outside her hair and her side,
# 1 px, widening steadily to the head's width over its last third, into the head along the handle's line
_C2_COMET_S5 = """
...M............   | the tail where the head was on 4 (ear height, outside her hair), 1 px
...M............
...M............
..M.............
..M.............
..M.............
..M.............
..M.............
..M.............
MM..............   | 2 px, bowing out past the flick of her hair, a px clear of it
MM..............
MM..............
MM..............
.MM.............
.MMM............   | 3 px
..MMM...........
...MMM..........
...MMM..........
...MMMM.........   | 4 px, the last third: widening steadily, outside her fists
....MMMM........
....MMMM........
....MMMMM.......   | 5 px, along the handle's line
.....MMMMM......
.....MMMMM......
.....MMMMMM.....   | 6 px
......MMMMMM....
......MMMMMMM...   | 7 px
.......MMMMMMM..
.......MMMMMMMM.   | the head's full width (about 7 across the stroke)
........MMMMMMMM   | into the head (laid over its end)
........MMMMMMMM
........MMMMMMMM
"""
_FISTS_RH = """
.BBBBB   | both fists at her right hip, a px or two past her outline (the arms inside it)
BBBBBB
BBBBBB
.BBBBB
"""
_C2['S'][5] = {'base': lambda: body('S', 5),
               'layers': [lay('top', 3, 25, _C2_COMET_S5),
                          lay('top', 14, 44, _FISTS_RH),
                          tool('top', 13, 48, H(0, 0, 7, 1, 3)),
                          lay('top', 11, 55, _END_S)]}
# S6: the follow-through holds the bite: the head, the handle and the fists as they landed (the handle on the ground
# outside her outline, never over her apron), she rises a px; nothing is left of the comet
_C2['S'][6] = {'base': lambda: body('S', 6),
               'layers': [lay('top', 14, 44, _FISTS_RH),
                          tool('top', 13, 48, H(0, 0, 7, 1, 3)),
                          lay('top', 11, 55, _END_S)]}
# S7: out of the bite and back up her right side, halfway to the rest (the bite is nearer her right side here, so the
# head rises higher on 7 and the moves either side of it are even): the fists at her right hip, the head beside her waist
_C2['S'][7] = {'base': lambda: body('S', 7),
               'layers': [tool('top', 0, 33, [(TF._H45_W, 0, 0)] + H(8, 11, 3, 2, 1)),
                          lay('top', 12, 43, _ARM_RHIP7)]}

# N5: the head lands wholly outside her right outline at her hip (end on, the edge down, every pixel seen); her right fist
# at her hip under it, the handle running up out of it to the head's eye beside her; the comet from where the head was on
# 4 straight down outside her outline into the head's top
_C2_COMET_N5 = """
.......M..   | the tail where the head was on 4 (ear height, outside her hair), 1 px
.......M..
.......M..
.......M..
.......M..
.......M..
.......M..
.......M..
.......MM.   | down outside her right outline: 2 px
.......MM.
......MM..
......MM..
......MMM.   | the last third, widening steadily
.....MMMM.
.....MMMM.
....MMMMM.
...MMMMMM.
..MMMMMMM.   | the head's full width
..MMMMMMM.
.MMMMMMMM.   | into the head's top
.MMMMMMM..
"""
_C2['N'][5] = {'base': lambda: body('N', 5),
               'layers': [lay('back', 33, 21, _C2_COMET_N5),
                          lay('top', 28, 39, _ARM_DOWN_N),
                          lay('top', 32, 41, _END_S),
                          tool('top', 33, 44, H(0, 0, 9, 0)),
                          lay('top', 31, 53, _N5_FIST)]}
_C2['N'][6] = {'base': lambda: body('N', 6),
               'layers': [lay('top', 28, 40, _ARM_DOWN_N),
                          lay('top', 32, 41, _END_S),
                          tool('top', 33, 44, H(0, 0, 10, 0)),
                          lay('top', 31, 54, _N5_FIST)]}
_C2['N'][4] = _C1['N'][4]
_C2['N'][7] = _C1['N'][7]

# ==================================================================================================================
# ROUND 4: C2 won round 3 (S 5.5, N 4.0); its S0-S4 and N0-N3 are kept (the same objects). This round redraws the hit
# from behind (N4-N6), nudges S5-S6, and puts the TARGET in the shot: two versions, D1 (the coordinator's rulings,
# literally) and D2 (my own answer to the same misreads), all 8 frames facing S and N, on the light and the dark ground.
#
# THE TARGET, where the game puts it (src, read only): a felled tree leaves stump_of_<tree> (econ.js treeChop; the farm's
# trees are maples, spr/lpc/obj/stump_of_maple_orange.png, 36x28, anchor 18,18), its collision circle 0.3 m round a point
# 0.1 m north of its base (econ.js: col z - 0.1, r = max(0.3, foot * 0.85)). 'Chop' walks her in to 0.3 + 0.34 m from
# that point, facing it (game.js, the startAnim wrapper), and both are drawn at 32 px a metre (world.js PPM) with
# y = z * PPM (engine.js sz), her frame anchored at (24, 60), the stump at its own anchor, the nearer one drawn last.
#   facing S: the stump's base 0.74 m south of her feet, 24 px down: its anchor at (24, 84), its footprint rows 68-91.
#             Its top is 4 rows under her frame's last row (63) and 7 under her soles; drawn in front of her.
#   facing N: its base 0.54 m north of her feet, 17 px up: its anchor at (24, 43), its footprint rows 27-50, drawn
#             BEHIND her. Its cut top (rows 27-35) lies behind her hair; only its flanks show beside her waist.
# The target is a flat fourth value X (L* about 62: clear of the axe's 50, the smear's 73, and both grounds), its outline
# left out as the axe's is. The shot is her 48x64 frame and 32 rows of ground under it (TILE_H), where facing S the stump
# stands; the axe stays inside her frame.
# ==================================================================================================================
ROUND4 = {}
TILE_H = 96

# the stump's flat footprint: today's stump_of_maple_orange without its outline (its rows 2-25, every column), typed
_STUMP = """
................XXXX................
............XXXXXXXXXXXX............
...........XXXXXXXXXXXXXX...........
..........XXXXXXXXXXXXXXXX..........
.........XXXXXXXXXXXXXXXXXX.........
.........XXXXXXXXXXXXXXXXXX.........
.........XXXXXXXXXXXXXXXXXX.........
........XXXXXXXXXXXXXXXXXXXX........
.......XXXXXXXXXXXXXXXXXXXXX........
.......XXXXXXXXXXXXXXXXXXXXXX.......
......XXXXXXXXXXXXXXXXXXXXXXXX......
.....XXXXXXXXXXXXXXXXXXXXXXXXX......
.....XXXXXXXXXXXXXXXXXXXXXXXXXX.....
....XXXXXXXXXXXXXXXXXXXXXXXXXXXX....
...XXXXXXXXXXXXXXXXXXXXXXXXXXXXX....
...XXXXXXXXXXXXXXXXXXXXXXXXXXXXXX...
..XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX...
..XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX..
..XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX..
..XXXX...XXXXXXXXXXXXXXXXX...XXXXX..
............XXXXXXXXXXXX......XXX...
................XXXXXX..............
.................XXXX...............
..................XXX...............
"""
STUMP_PNG = 'spr/lpc/obj/stump_of_maple_orange.png'     # (under hollow-acre/2d; check compares the footprint with it)
STUMP_ANCHOR = {'S': (24, 60 + round(0.74 * 32)), 'N': (24, 60 - round(0.54 * 32))}   # (24, 84) and (24, 43)


def stump_layer(f):
    """the target's footprint in a TILE_H x 48 shot, in X: the sprite's (0, 0) at the anchor less (18, 18)"""
    out = np.full((TILE_H, C.FW), '.', dtype='<U1')
    ax, ay = STUMP_ANCHOR[f]
    C.paste(out, C.part(_STUMP), ax - 18, ay - 18 + 2)
    return out


def shot(sid, f, k, smear=True):
    """a frame in the shot: her 48x64 frame and the 32 rows of ground under it, with the target where the game puts
    it, drawn under her facing N (it is further away) and over her facing S"""
    fr = frame(sid, f, k, smear)
    st = stump_layer(f)
    out = np.full((TILE_H, C.FW), '.', dtype='<U1')
    if f == 'N':
        out[st != '.'] = 'X'
        top = out[:C.FH]
        top[fr != '.'] = fr[fr != '.']
    else:
        out[:C.FH] = fr
        out[st != '.'] = 'X'
    return out


def spans(rows):
    """a smear typed one span a row, [(y, first column, last column), ...] in frame px -> (x0, y0, rows)"""
    xa, xb = min(a for _, a, _ in rows), max(b for _, _, b in rows)
    return xa, rows[0][0], '\n'.join('.' * (a - xa) + 'M' * (b - a + 1) + '.' * (xb - b) for _, a, b in rows)


def smear_layer(z, rows):
    x0, y0, text = spans(rows)
    return (z, x0, y0, text)


ROUND4['D1'] = {'line': 'D1, the hit from behind redrawn (the rulings)', 'S': {}, 'N': {}}
ROUND4['D2'] = {'line': 'D2, the hit from behind redrawn (my own)', 'S': {}, 'N': {}}
_D1, _D2 = ROUND4['D1'], ROUND4['D2']
for _v in (_D1, _D2):
    for _k in range(5):
        _v['S'][_k] = _C2['S'][_k]          # kept: C2's S0-S4 (B2's 0, 1, 4; C2's raised head on 2, 3)
    for _k in range(4):
        _v['N'][_k] = _C2['N'][_k]          # kept: C2's N0-N3
    _v['S'][7] = _C2['S'][7]
    _v['N'][7] = _C2['N'][7]

# THE LIE, 4 to 5 (lesson axe r4): S4 is kept, and it shows the head's SIDE (the locked 45 degree view), so the hit keeps
# that lie in both versions and both facings: the head at the hit is a locked side view, never the end-on view. Facing
# S it is the side-on strike's own head (tools_f _STRIKE_E: the edge down, the haft stub to the left, where the handle
# comes down from her fists); facing N the 45 degree views turned edge down (_H45CW_W, the edge down and in, the stub
# down and out, toward her fist; _H45CW, its mirror)
_STRIKE_S = axe([(TF._STRIKE_E, 0, 0)])
_H45CW_W = axe([(TF._H45CW_W, 0, 0)])
_H45CW = axe([(TF._H45CW, 0, 0)])
_FIST_HIP_N = """
.BBBB.   | her right fist past her outline at the hip, on the handle
BBBBBB
BBBBBB
.BBBB.
"""

# ---- D1, the rulings literally -----------------------------------------------------------------------------------------
# S5: the head 3 px in from C2's, in front of her right boot (over it), in its side lie, the edge on the frame's last row;
# C2's fists at her right hip and C2's handle; the comet C2's path, its last third moved in with the head
_D1_COMET_S5 = [(25, 6, 6), (26, 6, 6), (27, 6, 6), (28, 5, 5), (29, 5, 5), (30, 5, 5), (31, 5, 5), (32, 5, 5),
                (33, 5, 5), (34, 3, 4), (35, 3, 4), (36, 3, 4), (37, 3, 4), (38, 4, 5), (39, 4, 6), (40, 5, 7),
                (41, 6, 8), (42, 6, 9), (43, 7, 10), (44, 7, 11), (45, 8, 12), (46, 8, 13), (47, 9, 14), (48, 9, 15),
                (49, 10, 16), (50, 11, 17), (51, 12, 19), (52, 13, 20), (53, 14, 21), (54, 15, 22), (55, 15, 22),
                (56, 15, 22)]
_D1['S'][5] = {'base': lambda: body('S', 5),
               'layers': [smear_layer('top', _D1_COMET_S5),
                          lay('top', 14, 44, _FISTS_RH),
                          tool('top', 13, 48, H(0, 0, 6, 1, 3)),
                          at('top', 15, 53, _STRIKE_S)]}
# S6: the bite held; she rises a px and her fists with her, so 7 rows of handle show from the fists into the head
_D1['S'][6] = {'base': lambda: body('S', 6),
               'layers': [lay('top', 14, 43, _FISTS_RH),
                          tool('top', 13, 47, H(0, 0, 7, 1, 3)),
                          at('top', 15, 53, _STRIKE_S)]}
# N4: the right edge caps the swing out, so the arc gets its room by height: the head 4 rows HIGHER than C2's (its widest
# point earlier, rows 17-27, beside the top of her hair), on 9 rows of handle to the same fists; with N5 coming in toward
# her spine, 4 lies further out from the line 3-5
_N4_HIGH = {'base': lambda: body('N', 4),
            'layers': [tool('top', 32, 16, [(TF._H45, 4, 0)] + H(6, 11, 9, -1, 2)),
                       lay('top', 30, 35, _ARM_SHOULDER_N)]}
_D1['N'][4] = _N4_HIGH
# N5: the head in toward her spine until its inner half is behind her right hip (a back layer: her body over it), its
# edge into the stump's right flank; her right arm down her side to her fist past her hip, 3 rows of handle from the fist
# up into the head; the comet from where the head was on 4, bowing out a px or two, then running down and in on a
# diagonal, widening steadily over its last third to the head's width (8 px) into the head, no hook at its end (a back
# layer too, so her hair and body stay over it)
_D1_COMET_N5 = [(22, 42, 42), (23, 43, 43), (24, 43, 43), (25, 44, 44), (26, 44, 44), (27, 44, 44), (28, 44, 45),
                (29, 44, 45), (30, 43, 45), (31, 43, 45), (32, 42, 45), (33, 42, 45), (34, 41, 45), (35, 40, 45),
                (36, 39, 45), (37, 38, 45), (38, 37, 44), (39, 36, 43), (40, 35, 42), (41, 34, 41), (42, 33, 40)]
_D1['N'][5] = {'base': lambda: body('N', 5),
               'layers': [smear_layer('back', _D1_COMET_N5),
                          at('back', 27, 38, _H45CW_W),
                          lay('top', 28, 39, _ARM_DOWN_N),
                          haft(35, 50, 3),
                          lay('top', 33, 53, _FIST_HIP_N)]}
# N6: the head stays in the bite; she rises a px, her fist a row lower on the handle, so 4 rows of it show
_D1['N'][6] = {'base': lambda: body('N', 6),
               'layers': [at('back', 27, 38, _H45CW_W),
                          lay('top', 28, 40, _ARM_DOWN_N),
                          haft(35, 50, 4),
                          lay('top', 33, 54, _FIST_HIP_N)]}

# ---- D2, my own ----------------------------------------------------------------------------------------------------
# S5: the head lands further in, about 6 px in from C2's (its middle over her right boot's inner half, as near the
# stump's middle as the frame lets it), on a handle slanting a column every 2 rows from C2's fists; the comet bows out
# past her hair as C2's and comes in across her right shin over its last rows into the head
_D2_COMET_S5 = [(25, 6, 6), (26, 6, 6), (27, 6, 6), (28, 5, 5), (29, 5, 5), (30, 5, 5), (31, 5, 5), (32, 5, 5),
                (33, 5, 5), (34, 3, 4), (35, 3, 4), (36, 3, 4), (37, 3, 4), (38, 4, 5), (39, 4, 6), (40, 5, 7),
                (41, 6, 8), (42, 6, 8), (43, 6, 9), (44, 7, 10), (45, 7, 10), (46, 7, 11), (47, 8, 12), (48, 8, 12),
                (49, 9, 14), (50, 10, 15), (51, 11, 17), (52, 12, 19), (53, 13, 21), (54, 15, 23), (55, 17, 25),
                (56, 18, 26)]
_D2['S'][5] = {'base': lambda: body('S', 5),
               'layers': [smear_layer('top', _D2_COMET_S5),
                          lay('top', 14, 44, _FISTS_RH),
                          tool('top', 15, 48, H(0, 0, 6, 1, 2)),
                          at('top', 18, 53, _STRIKE_S)]}
_D2['S'][6] = {'base': lambda: body('S', 6),
               'layers': [lay('top', 14, 43, _FISTS_RH),
                          tool('top', 15, 47, H(0, 0, 7, 1, 2)),
                          at('top', 18, 53, _STRIKE_S)]}
_D2['N'][4] = _N4_HIGH
# N5: C2's visibility on the target: the head seen past her waist (all but its inner edge), its edge down and out into the stump's right
# flank, 2 px in from C2's and 4 rows higher (on the flank, where the stump shows beside her, not on the ground);
# its haft runs from the eye into her side, toward her hands, which are in front of her and hidden; the comet as D1's,
# shorter, into the head's top
_D2_COMET_N5 = [(22, 42, 42), (23, 43, 43), (24, 43, 43), (25, 44, 44), (26, 44, 44), (27, 44, 44), (28, 44, 45),
                (29, 44, 45), (30, 43, 45), (31, 43, 45), (32, 42, 45), (33, 41, 45), (34, 40, 45), (35, 39, 45),
                (36, 38, 44), (37, 37, 43), (38, 36, 42)]
_D2['N'][5] = {'base': lambda: body('N', 5),
               'layers': [smear_layer('back', _D2_COMET_N5),
                          at('back', 28, 36, _H45CW),
                          lay('top', 28, 39, _ARM_DOWN_N)]}
_D2['N'][6] = {'base': lambda: body('N', 6),
               'layers': [at('back', 28, 36, _H45CW),
                          lay('top', 28, 40, _ARM_DOWN_N)]}


# ==================================================================================================================
# ROUND 5: neither round 4 version hit the stump (D2 S 4.5 / N 2.5, D1 S 4.0 / N 3.0). The coordinator's decision 17:
# facing S the game walks her 0.25-0.3 m (8-10 px) closer to what she chops, and her drawn tool is drawn over the target
# on the hit frames; facing N she stays where she is and the hit is restaged behind her hair onto the stump's cut top,
# with chips thrown up from behind her head (a game effect). Two versions, E1 (the coordinator's round 5 rulings,
# literally) and E2 (my own answer), all 8 frames facing S and N, on the light and the dark ground.
#
# THE TARGET in its own colours: today's stump_of_maple_orange PNG (our own art) pasted at its anchor (18, 18), never
# flattened (flat, its flanks read as a skirt or a cape); her body, the axe and the smear stay flat values over and
# behind it. Facing S its base is STUMP5_DS px under her feet (decision 17: 14-16; anchor (24, 75)), drawn over her, but
# her axe, the smear and the effects on S5-S6 are drawn over it. Its cut top is the PNG's rows 1-10 (the lit ring and the
# lip), rows 58-67 of the shot, columns 14-33, the middle row 62.5. Facing N as the game places it, base 17 px above her
# feet (anchor (24, 43)), drawn behind her: its cut top rows 26-35, behind her hair.
# Two more flat marks: K, the slit where the blade goes into the wood (the axe's own dark outline: the 2-3 rows of the
# blade past the top's middle are left out and the stump shows there, LESSONS r4e 'a blade that sinks'), and C, the
# chips (the game's effect, drawn here as one flat mark in the cut top's light wood).
# ==================================================================================================================
ROUND5 = {}
STUMP5_DS = 15
STUMP5_ANCHOR = {'S': (24, 60 + STUMP5_DS), 'N': STUMP_ANCHOR['N']}       # (24, 75) and (24, 43)
TONE5 = dict(TONE, K=TONE['B'], C='#c4a066', D='#6e4e3c')   # K the slit (the axe's own outline dark); C and D the
                                                            # chips, the cut top's light wood and the bark's mid brown
OVER_S = (5, 6)                                 # facing S the axe, the smear and the effects go over the stump on these
_STUMP_PX = {}


def stump_rgba():
    """today's stump_of_maple_orange as it is (RGBA, 28 x 36), read once"""
    if 'a' not in _STUMP_PX:
        here = os.path.dirname(os.path.abspath(__file__))
        _STUMP_PX['a'] = np.array(Image.open(os.path.join(here, '..', '..', '..', STUMP_PNG)).convert('RGBA'))
    return _STUMP_PX['a']


def shot5(sid, f, k, smear=True, ds=None):
    """a round 5 shot (RGBA, TILE_H x 48, clear where nothing is): her flat frame and the stump in its own colours where
    the game puts it; facing N the stump behind her; facing S over her, but on OVER_S the axe, the smear, the slit and
    the chips over it. ds: the stump's base under her feet facing S (decision 17's range, for check5)"""
    fr = frame(sid, f, k, smear)
    a = np.zeros((TILE_H, C.FW, 4), np.uint8)
    a[:C.FH] = C.render(fr, TONE5)
    st = stump_rgba()
    ax, ay = (24, 60 + ds) if (f == 'S' and ds is not None) else STUMP5_ANCHOR[f]
    x0, y0 = ax - 18, ay - 18
    sa = np.zeros_like(a)
    sa[y0:y0 + st.shape[0], x0:x0 + st.shape[1]] = st
    on = sa[..., 3] > 0
    if f == 'N':
        mine = a[..., 3] > 0
        out = sa.copy()
        out[mine] = a[mine]
        return out
    out = a.copy()
    out[on] = sa[on]
    if k in OVER_S:
        fx = np.zeros((TILE_H, C.FW), bool)
        fx[:C.FH] = np.isin(fr, list('TMKCD'))
        out[fx] = a[fx]
    return out


def behind(layer):
    """a layer (haft() makes 'top' ones) moved behind her body"""
    return ('back',) + tuple(layer[1:])


def spans_layer(z, rows, letter='M'):
    """a mark typed one span a row, [(y, first column, last column), ...] in frame px, in one flat letter"""
    x0, y0, text = spans(rows)
    return (z, x0, y0, text.replace('M', letter))


CHIP = ('CC', 'CD')      # a chip: a 2 px square of light wood, its bottom right pixel shaded (LESSONS r4e, chips)


def dots(z, pts):
    """the chips: [(x, y), ...] the top left of each 2 x 2 chip, in frame px"""
    xa, ya = min(x for x, _ in pts), min(y for _, y in pts)
    w = max(x for x, _ in pts) - xa + 2
    h = max(y for _, y in pts) - ya + 2
    g = [['.'] * w for _ in range(h)]
    for x, y in pts:
        for j in range(2):
            for i in range(2):
                g[y - ya + j][x - xa + i] = CHIP[j][i]
    return (z, xa, ya, '\n'.join(''.join(r) for r in g))


ROUND5['E1'] = {'line': 'E1, the hit on the stump (the rulings)', 'S': {}, 'N': {}}
ROUND5['E2'] = {'line': 'E2, the hit on the stump (my own)', 'S': {}, 'N': {}}
_E1, _E2 = ROUND5['E1'], ROUND5['E2']
for _v in (_E1, _E2):
    for _k in (1, 2, 3, 7):
        _v['S'][_k] = _D2['S'][_k]          # kept: D2's S1-S3 (C2's) and S7
    for _k in range(5):
        _v['N'][_k] = _D1['N'][_k]          # kept: D1's N0-N4 (C2's N0-N3 and the high N4); the neck gaps closed
    _v['N'][7] = _D1['N'][7]

# ---- E1, the rulings literally -----------------------------------------------------------------------------------------
# S0 (shown 460 ms): an AXE on her shoulder, not a shovel: the raised wedge (_RAISE_S, the view the critic read as a
# hatchet on 2-3: the bit's convex edge out to the left, the poll a stub toward her hair) on a handle laid up from her
# fists at her breast; the head beside the top of her hair. S1 is kept as it is (the ruling names S0 only)
_E1['S'][0] = {'base': lambda: body('S', 0),
               'layers': [haft(7, 20, 17, 1, 4), at('top', 0, 11, _RAISE_S), lay('top', 11, 36, _ARM_CHEST)]}
# S4 (50 ms): no lozenge by her ear. The same wedge, the bit out, trails at ear height outside her hair, and the handle
# runs from it into her fists at the front of her right shoulder: 10 rows of handle from the eye to the fists
_ARM_SHOULDER_S = """
..BBBB...   | both fists at the front of her right shoulder, past the flick; the elbow in at her side (B2's S4 arm)
.BBBBBB..
BBBBBBBB.
BBBBBBBBB
.BBBBBBBB
..BBBBBBB
...BBBBBB
.....BBBB
"""
_E1['S'][4] = {'base': lambda: body('S', 4),
               'layers': [haft(7, 27, 8, 1, 4), at('top', 0, 18, _RAISE_S), lay('top', 9, 35, _ARM_SHOULDER_S)]}
# S5, the hit: the head lands ON the cut top, the blade's middle over the top's middle (column 23.5), the side-on strike
# head (S4 shows the head's side, so the hit keeps it) with its edge on row 65, 2.5 rows past the top's middle (62.5): the
# rows past 62 are left out (in the wood) and the slit K is the row where the blade goes in. Both fists at her right hip,
# the handle from them down into the head's haft stub. The comet: 1 px where the head was on 4 (ear height outside her
# hair), bowing out past the flick, down outside her side, widening steadily to the head's height into it from the left
# over the ground and the stump's top: never over her legs
_STRIKE_SUNK = '\n'.join(rows_of(_STRIKE_S)[:8])           # the strike head's rows 0-7: what shows over the wood
_SLIT_E1 = [(63, 20, 27)]                                   # the slit: row 63, columns 20-27 (the blade's row 8)
_E1_COMET_S5 = [(22, 4, 4), (23, 4, 4), (24, 4, 4), (25, 3, 3), (26, 3, 3), (27, 3, 3), (28, 3, 3), (29, 3, 3),
                (30, 2, 3), (31, 2, 3), (32, 2, 3), (33, 2, 3), (34, 2, 3), (35, 2, 4), (36, 2, 4), (37, 2, 4),
                (38, 2, 4), (39, 3, 5), (40, 3, 5), (41, 3, 6), (42, 4, 7), (43, 4, 7), (44, 5, 8), (45, 5, 9),
                (46, 6, 10), (47, 6, 11), (48, 7, 12), (49, 7, 13), (50, 8, 14), (51, 8, 15), (52, 9, 15),
                (53, 10, 16), (54, 10, 17), (55, 11, 18), (56, 12, 19), (57, 12, 19), (58, 13, 22), (59, 14, 21),
                (60, 15, 20), (61, 16, 20), (62, 17, 19)]         # its last rows run up to the head's left edge
_E1['S'][5] = {'base': lambda: body('S', 5), 'head': (19, 55),
               'layers': [spans_layer('top', _E1_COMET_S5),
                          lay('top', 14, 44, _FISTS_RH),
                          haft(16, 48, 8, 1, 3),
                          at('top', 19, 55, _STRIKE_SUNK),
                          spans_layer('top', _SLIT_E1, 'K')]}
# S6: the bite held; she rises a px and her fists with her, so 9 rows of handle show from the fists to the head's stub
_E1['S'][6] = {'base': lambda: body('S', 6), 'head': (19, 55),
               'layers': [lay('top', 14, 43, _FISTS_RH),
                          haft(16, 47, 9, 1, 3),
                          at('top', 19, 55, _STRIKE_SUNK),
                          spans_layer('top', _SLIT_E1, 'K')]}

# N5, restaged: her fists go forward (in front of her, out of sight), her right elbow 3-4 px past her back at shoulder
# height; the head goes in BEHIND HER HAIR onto the stump's cut top (a back layer, every px of it under her hair: the
# 45 degree view turned edge down, as round 4's, its edge on the top's middle), the handle from it toward her hidden
# fists behind her too; the comet from N4's head bows out and curves in over her right shoulder, widest where her hair
# hides it; nothing at her hip; the chips thrown up from behind her hair, just clear of it
_ELBOW_BACK_N = """
BBBBB..   | from behind her right upper arm, from the shoulder (filling the notch the bare back view leaves under the
BBBBBB.   | flick of her hair) out to the elbow 4 px past her back at shoulder height; the forearm goes forward, in
.BBBBBB   | front of her, out of sight
.BBBBBB
..BBBB.
"""
_E1_COMET_N5 = [(17, 42, 42), (18, 42, 42), (19, 43, 43), (20, 43, 43), (21, 44, 44), (22, 44, 44), (23, 44, 45),
                (24, 44, 45), (25, 44, 45), (26, 44, 46), (27, 43, 46), (28, 42, 46), (29, 41, 46), (30, 40, 46),
                (31, 39, 46), (32, 38, 45), (33, 37, 45), (34, 36, 44), (35, 35, 43), (36, 34, 42), (37, 33, 41),
                (38, 32, 39)]
_E1['N'][5] = {'base': lambda: body('N', 5),
               'layers': [smear_layer('back', _E1_COMET_N5),
                          at('back', 19, 21, _H45CW_W),
                          behind(haft(29, 33, 6, 0)),
                          lay('top', 28, 39, _ELBOW_BACK_N),
                          dots('top', [(14, 18), (11, 21), (32, 17), (36, 20)])]}
_E1['N'][6] = {'base': lambda: body('N', 6),
               'layers': [at('back', 19, 21, _H45CW_W),
                          behind(haft(29, 33, 6, 0)),
                          lay('top', 28, 38, _ELBOW_BACK_N),
                          dots('top', [(10, 12), (6, 19), (35, 10), (41, 17)])]}

# ---- E2, my own ----------------------------------------------------------------------------------------------------
# One lie from the rest to the hit facing S: the wedge on S0 AND S1 (E1 keeps S1's 45 degree head, so its head turns
# for 90 ms between two wedges), the same wedge trailing on S4, the side-on strike head on the stump. The hit sinks 2
# rows past the top's middle, not 2.5, so the first row of the flaring bit shows over the wood. The game's chips are on
# BOTH hits (S5-S6 too): two leave the cut on 5, four are further out and up a frame later, the low ones falling, always
# off the stump's own light wood. From behind: the elbow 6 px past her back, out from under the flick of her hair with
# the stump showing between them, so it reads as an arm and not as more hair; a shorter, fuller comet (2 px from the
# middle of N4's head, full width over its last half) so what shows is a swing into her shoulder, not a long horn
_E2['S'][0] = _E1['S'][0]
_E2['S'][1] = {'base': lambda: body('S', 1),
               'layers': [haft(7, 17, 15, 1, 6), at('top', 0, 8, _RAISE_S),
                          _D2['S'][1]['layers'][1]]}                # the lift's own arm (B2's), the same object
_E2['S'][4] = _E1['S'][4]
_SLIT_E2 = [(63, 20, 27)]
# the strike head's rows 0-8 (the bit's first full row shows, rows 9-10 sunk), WITHOUT its level haft stub (rows 1-2,
# columns 0-3, the haft's own px): the handle comes down steeply from her fists, so it runs on its own line into the
# socket at the head's top left instead of bending level into it (that dog-leg made a Z of the head on the stump)
_STRIKE_SUNK2 = '\n'.join(('....' + r[4:]) if j in (1, 2) else r for j, r in enumerate(rows_of(_STRIKE_S)[:9]))
_E2_CHIPS_S5 = [(28, 55), (25, 51)]
# E1's comet to row 54, then up to her boot's edge and into the BIT (the head's lower rows), which led the swing
_E2_COMET_S5 = _E1_COMET_S5[:33] + [(55, 11, 18), (56, 12, 18), (57, 12, 18), (58, 13, 21), (59, 14, 20), (60, 15, 20),
                                    (61, 16, 19), (62, 17, 19)]
_E2_CHIPS_S6 = [(13, 52), (30, 49), (33, 55), (24, 46)]
_E2['S'][5] = {'base': lambda: body('S', 5), 'head': (19, 54),
               'layers': [spans_layer('top', _E2_COMET_S5),
                          lay('top', 15, 44, _FISTS_RH),
                          haft(18, 48, 7, 1, 2),
                          at('top', 19, 54, _STRIKE_SUNK2),
                          spans_layer('top', _SLIT_E2, 'K'),
                          dots('top', _E2_CHIPS_S5)]}
_E2['S'][6] = {'base': lambda: body('S', 6), 'head': (19, 54),
               'layers': [lay('top', 15, 43, _FISTS_RH),
                          haft(17, 47, 8, 1, 2),
                          at('top', 19, 54, _STRIKE_SUNK2),
                          spans_layer('top', _SLIT_E2, 'K'),
                          dots('top', _E2_CHIPS_S6)]}
_ELBOW_OUT_N = """
BBBB.....   | from behind her right upper arm out from the shoulder, under the flick of her hair, to the elbow 6 px past
BBBBBBB..   | her back, pointing out and down (the forearm goes forward, out of sight); a row of the stump shows
.BBBBBBBB   | between the flick and the arm
..BBBBBBB
....BBBB.
"""
_E2_COMET_N5 = [(22, 43, 44), (23, 44, 45), (24, 44, 45), (25, 44, 46), (26, 43, 46), (27, 42, 46), (28, 41, 46),
                (29, 40, 46), (30, 39, 46), (31, 38, 46), (32, 37, 45), (33, 36, 45), (34, 35, 44), (35, 35, 43),
                (36, 34, 42), (37, 33, 41), (38, 32, 39)]
_E2['N'][5] = {'base': lambda: body('N', 5),
               'layers': [smear_layer('back', _E2_COMET_N5),
                          at('back', 19, 21, _H45CW_W),
                          behind(haft(29, 33, 6, 0)),
                          lay('top', 28, 40, _ELBOW_OUT_N),
                          dots('top', [(14, 18), (11, 21), (32, 17), (36, 20)])]}
_E2['N'][6] = {'base': lambda: body('N', 6),
               'layers': [at('back', 19, 21, _H45CW_W),
                          behind(haft(29, 33, 6, 0)),
                          lay('top', 28, 39, _ELBOW_OUT_N),
                          dots('top', [(10, 12), (6, 19), (35, 10), (41, 17)])]}


# ==================================================================================================================
# ROUND 6, FACING N ONLY: round 5's E2 won facing S (7.0, ready to pixel); facing N it scored 3.5, the cold read never
# named the stump (its cut top behind her hair) and N6 showed only specks. The coordinator (decision 17, refined):
# under the test flag she stands OFF TO ONE SIDE of what she chops facing N, so its cut top shows past her right side
# and the axe on her right lands on it. Three versions, one per offset, the same staging:
#   F1  she stands 8 px west of the stump's centre line (its anchor at (32, 43));
#   F2  12 px (anchor (36, 43));
#   F3  16 px (anchor (40, 43)).
# The stump stays at the game's height for facing N (its base 17 px above her feet, behind her). A step back was tried
# (STUMP6_BACK, check6's table) and does not help: her bob is widest on rows 21-31, so a stump moved up the screen hides
# MORE of its top behind her hair (a step toward it would show more, but that is not the game's height); none is used.
# The shot is 64 wide (her 48 px frame and 16 columns of ground on her right, where the stump reaches); everything she
# draws stays inside her frame.
#   N0, N1  E2's own frames (kept: they still read with the stump beside her).
#   N2, N3  the raised arm moved OFF her hair: the fists 3-4 px clear of it at ear height, the forearm straight up from
#           an elbow out at shoulder height, the upper arm down to her shoulder under the flick, a gap of what is
#           behind her (ground or stump) between the arm and her hair all the way up (round 5: a loop on her head);
#           the handle stepped a column every 2 rows so it clears her hair too. The head is round 5's, in place.
#   N4      the head on its arc, nothing like N0: the hands lead (the fists at her right temple, the elbow out) and the
#           head trails back over the right of her crown, tilted (TILT_N: the wedge turned so its bit points up and out
#           and its handle runs down and out to her fists), 3 px clear of her hair.
#   N5      the hit, per offset: the head lands ON the visible cut top, tilted (BITE: the bit down and out into the
#           wood, the eye up and in, the handle leaving it down and in toward her), its bit's lower rows sunk past the
#           top's middle with the slit K under it; the handle runs down from the eye to her fist past her right
#           shoulder, under the flick; the comet from where N4's head was, on an arc out and down into the head,
#           FADED: its tail in a light smear at low opacity (u, v, w: 30, 55, 80 %), its edges a step fainter than its
#           middle, never a hard crescent; two chips leave the bite in one narrow fan, straight up past the head.
#   N6      the axe held in the wood, the handle showing from her fist; the chips higher in the same narrow fan.
#   N7      out of the bite, the head lifted back toward the rest, the fists at the front of her right shoulder.
# Per offset the head goes where the top shows: F3 at its place (the bite on the top's right half, the whole handle
# between her hair and the head), F2 1 px in (the bite on the top's right edge, most of the handle seen), F1 5 px in
# (the top shows only a sliver past her hair, so the head is half behind it and the handle and fist are hidden).
# ==================================================================================================================
ROUND6 = {}
STUMP6_DX = {'F1': 8, 'F2': 12, 'F3': 16}       # she stands this far west of the stump's centre line facing N
STUMP6_BACK = 0                                 # the step back used (px; check6 prints what 2 and 4 would show)
SHOT6_W = 64
TONE6 = dict(TONE5, u=TONE['M'], v=TONE['M'], w=TONE['M'])
ALPHA6 = {'u': 77, 'v': 140, 'w': 204}          # the comet's fade: 30, 55, 80 % of the smear's light grey
_HIT6 = {'F1': -5, 'F2': -1, 'F3': 0}           # the hit's place per offset: columns from F3's

# N2, N3: the arm off her hair (spans, frame px): the fists at the handle's foot, the forearm straight up from the
# elbow, the upper arm down and in to her shoulder under the flick; every row clear of her hair by 2 px or more down to
# the flick, where the arm leaves her shoulder
_ARM6_N2 = [(24, 42, 44), (25, 41, 45), (26, 41, 45), (27, 41, 45), (28, 42, 45), (29, 42, 45), (30, 42, 46),
            (31, 42, 46), (32, 41, 46), (33, 39, 46), (34, 37, 46), (35, 35, 45), (36, 32, 43), (37, 30, 40),
            (38, 30, 37), (39, 30, 34)]
_ARM6_N3 = [(21, 42, 44), (22, 41, 45), (23, 41, 45), (24, 41, 45), (25, 42, 45), (26, 42, 45), (27, 42, 46),
            (28, 42, 46), (29, 42, 46), (30, 41, 46), (31, 40, 46), (32, 38, 46), (33, 37, 45), (34, 35, 44),
            (35, 31, 42), (36, 30, 39), (37, 30, 36), (38, 30, 33)]
# N4: the head trailing back over the right of her crown, tilted: the wedge (_RAISE_N's head, the same face) turned so
# its bit points up and out and its handle runs down and out from the eye at its foot; typed once over a turned
# underlay (planning only), every pixel then placed by hand
TILT_N = """
...TTTT....   | the bit, its edge up and out (to the top right)
....TTTT...
...TTTTTT..
...TTTTTTT.
...TTTTTTTT
..TTTTTTTTT
.TTTTTTTT..   | the cheek narrowing to the eye
.TTTTT.....
TTTTTT.....   | the poll, a stub down and in
.TTTTTT....
..T..TT....   | the handle leaves the eye down and out
"""
_ARM6_N4 = [(17, 38, 40), (18, 37, 41), (19, 37, 41), (20, 38, 42), (21, 39, 43), (22, 40, 44), (23, 41, 45),
            (24, 41, 45), (25, 41, 45), (26, 41, 45), (27, 41, 45), (28, 40, 44), (29, 39, 43), (30, 38, 42),
            (31, 37, 41), (32, 37, 40), (33, 36, 39), (34, 35, 38), (35, 30, 37), (36, 30, 35), (37, 30, 33)]
# N5-N6, F3's place (the others move it _HIT6 columns in): BITE, the head tilted on the top: the poll a stub up and in,
# the eye where the handle meets it, a narrow cheek, the bit flaring down and out to its edge with a horn at each end
# (the upper one past a notch, the beard), the rows of the bit past the slit left out (in the wood); the slit K under
# it, 1.5 rows past the top's middle (30.5); the handle (2 px) from the eye down and in to her fist; the fist past her
# shoulder under the flick
_BITE6 = [(23, 38, 39), (24, 38, 40), (25, 39, 41), (25, 46, 46), (26, 40, 42), (26, 45, 47), (27, 40, 47),
          (28, 41, 47), (29, 42, 47), (30, 42, 46), (31, 43, 46)]
_SLIT6 = [(32, 43, 47)]
_HANDLE6 = [(27, 40, 41), (28, 39, 40), (29, 39, 40), (30, 38, 39), (31, 38, 39), (32, 37, 38), (33, 37, 38),
            (34, 36, 37), (35, 36, 37), (36, 35, 36), (37, 35, 36)]
_FIST6 = [(38, 33, 37), (39, 30, 37), (40, 30, 37), (41, 30, 36), (42, 31, 34)]
# the chips (the game's effect): one narrow fan straight up from the bite's outer half, clear of the comet; on 6 higher
_CHIPS6 = {'F3': {5: [(45, 22), (46, 17)], 6: [(45, 14), (43, 9), (46, 5)]},
           'F2': {5: [(44, 22), (45, 17)], 6: [(44, 14), (42, 9), (45, 5)]},
           'F1': {5: [(41, 22), (42, 17)], 6: [(41, 14), (39, 9), (42, 5)]}}
# the comets, typed per offset (y, first, last, letter): 1 px where N4's head led (its bit, over the right of her
# crown), on an arc out to the right and down, widening to the head's width over its last third and running into the
# head's bit from above (the bit led the swing); u v w the fade from the tail (30, 55, 80 %), M full; the full rows'
# edges a step fainter than their middle
_COMET6 = {
    'F3': [(6, 31, 33, 'u'), (7, 33, 35, 'u'), (8, 35, 36, 'u'), (9, 36, 37, 'u'), (10, 37, 38, 'v'), (11, 38, 39, 'v'),
           (12, 38, 40, 'v'), (13, 39, 41, 'v'), (14, 39, 39, 'v'), (14, 40, 41, 'w'), (14, 42, 42, 'v'),
           (15, 40, 40, 'v'), (15, 41, 42, 'w'), (15, 43, 43, 'v'), (16, 40, 40, 'v'), (16, 41, 43, 'w'),
           (16, 44, 44, 'v'), (17, 40, 40, 'v'), (17, 41, 43, 'w'), (17, 44, 44, 'v')]
          + [(y, 39, 39, 'w') for y in range(18, 23)] + [(y, 40, 43, 'M') for y in range(18, 23)]
          + [(y, 44, 44, 'w') for y in range(18, 23)]
          + [(23, 40, 40, 'w'), (23, 41, 44, 'M'), (24, 41, 41, 'w'), (24, 42, 44, 'M'), (25, 42, 44, 'M'),
             (26, 43, 44, 'M')],
    'F2': [(6, 31, 33, 'u'), (7, 33, 35, 'u'), (8, 35, 36, 'u'), (9, 36, 37, 'u'), (10, 37, 38, 'v'), (11, 38, 39, 'v'),
           (12, 38, 40, 'v'), (13, 39, 41, 'v'), (14, 38, 38, 'v'), (14, 39, 40, 'w'), (14, 41, 41, 'v'),
           (15, 39, 39, 'v'), (15, 40, 41, 'w'), (15, 42, 42, 'v'), (16, 39, 39, 'v'), (16, 40, 42, 'w'),
           (16, 43, 43, 'v'), (17, 39, 39, 'v'), (17, 40, 42, 'w'), (17, 43, 43, 'v')]
          + [(y, 38, 38, 'w') for y in range(18, 23)] + [(y, 39, 42, 'M') for y in range(18, 23)]
          + [(y, 43, 43, 'w') for y in range(18, 23)]
          + [(23, 39, 39, 'w'), (23, 40, 43, 'M'), (24, 40, 40, 'w'), (24, 41, 43, 'M'), (25, 41, 43, 'M'),
             (26, 42, 43, 'M')],
    'F1': [(6, 31, 33, 'u'), (7, 33, 35, 'u'), (8, 34, 36, 'u'), (9, 35, 36, 'u'), (10, 35, 37, 'v'), (11, 36, 37, 'v'),
           (12, 36, 38, 'v'), (13, 36, 38, 'v'), (14, 36, 36, 'v'), (14, 37, 38, 'w'), (14, 39, 39, 'v'),
           (15, 36, 36, 'v'), (15, 37, 38, 'w'), (15, 39, 39, 'v'), (16, 36, 36, 'v'), (16, 37, 39, 'w'),
           (16, 40, 40, 'v'), (17, 36, 36, 'v'), (17, 37, 39, 'w'), (17, 40, 40, 'v')]
          + [(y, 35, 35, 'w') for y in range(18, 23)] + [(y, 36, 39, 'M') for y in range(18, 23)]
          + [(y, 40, 40, 'w') for y in range(18, 23)]
          + [(23, 36, 36, 'w'), (23, 37, 40, 'M'), (24, 37, 37, 'w'), (24, 38, 40, 'M'), (25, 38, 40, 'M'),
             (26, 39, 40, 'M')]}


def marks_layer(z, rows):
    """a mark typed as spans with their own letters, [(y, first column, last column, letter), ...] in frame px"""
    xa, xb = min(a for _, a, _, _ in rows), max(b for _, _, b, _ in rows)
    ya, yb = min(y for y, _, _, _ in rows), max(y for y, _, _, _ in rows)
    g = [['.'] * (xb - xa + 1) for _ in range(yb - ya + 1)]
    for y, a, b, t in rows:
        for x in range(a, b + 1):
            g[y - ya][x - xa] = t
    return (z, xa, ya, '\n'.join(''.join(r) for r in g))


def moved(rows, d):
    return [(y, a + d, b + d) + tuple(t) for y, a, b, *t in rows]


def _hit6(sid, k):
    d = _HIT6[sid]
    L = [marks_layer('back', _COMET6[sid])] if k == 5 else []
    L += [marks_layer('back', [r + ('T',) for r in moved(_BITE6, d)]), spans_layer('back', moved(_SLIT6, d), 'K'),
          spans_layer('back', moved(_HANDLE6, d), 'T'), spans_layer('top', moved(_FIST6, d), 'B'),
          dots('top', _CHIPS6[sid][k])]
    return {'base': lambda: body('N', k), 'layers': L}


_N6_KEEP = {0: _E2['N'][0], 1: _E2['N'][1]}
_N6_SHARED = {
    2: {'base': lambda: body('N', 2),
        'layers': [at('top', 32, 4, _RAISE_N), haft(35, 13, 12, 1, 2), haft(41, 24, 2, 0),
                   spans_layer('top', _ARM6_N2, 'B')]},
    3: {'base': lambda: body('N', 3),
        'layers': [at('top', 32, 1, _RAISE_N), haft(35, 10, 12, 1, 2), haft(41, 21, 2, 0),
                   spans_layer('top', _ARM6_N3, 'B')]},
    4: {'base': lambda: body('N', 4),
        'layers': [at('top', 26, 3, TILT_N), haft(32, 14, 5, 1, 1), spans_layer('top', _ARM6_N4, 'B')]},
    7: {'base': lambda: body('N', 7),
        'layers': [tool('top', 32, 17, [(TF._H45, 4, 0)] + H(6, 11, 9, -1, 2)),
                   lay('top', 30, 36, _ARM_SHOULDER_N)]}}
for _sid, _dx in STUMP6_DX.items():
    ROUND6[_sid] = {'line': '%s, she stands %d px west of the stump' % (_sid, _dx), 'dx': _dx,
                    'N': {**_N6_KEEP, **_N6_SHARED, 5: _hit6(_sid, 5), 6: _hit6(_sid, 6)}}


def render6(chars):
    """her flat frame as RGBA, the comet's fade letters at their own opacity"""
    a = C.render(chars, TONE6)
    for ch, al in ALPHA6.items():
        a[chars == ch, 3] = al
    return a


def over(top, under):
    """RGBA top over RGBA under (straight alpha)"""
    ta = top[..., 3:4].astype(float) / 255
    ua = under[..., 3:4].astype(float) / 255
    oa = ta + ua * (1 - ta)
    rgb = np.where(oa > 0, (top[..., :3] * ta + under[..., :3] * ua * (1 - ta)) / np.maximum(oa, 1e-6), 0)
    return np.concatenate([np.round(rgb), np.round(oa * 255)], axis=-1).astype(np.uint8)


def shot6(sid, k, back=None, dx=None):
    """a round 6 shot (RGBA, TILE_H x SHOT6_W): her flat frame N k at the left, the stump in its own colours behind
    her, its anchor dx px east of hers (the version's offset) and `back` px up the screen (a step back)"""
    fr = frame(sid, 'N', k)
    a = np.zeros((TILE_H, SHOT6_W, 4), np.uint8)
    a[:C.FH, :C.FW] = render6(fr)
    st = stump_rgba()
    ax = 24 + (ROUND6[sid]['dx'] if dx is None else dx)
    ay = STUMP5_ANCHOR['N'][1] - (STUMP6_BACK if back is None else back)
    sa = np.zeros_like(a)
    sa[ay - 18:ay - 18 + st.shape[0], ax - 18:ax - 18 + st.shape[1]] = st
    return over(a, sa)


def ground6(a, ground):
    g = np.zeros_like(a)
    g[..., :3] = C.hexrgb(ground)
    g[..., 3] = 255
    return over(a, g)


# ---- checks and the critic's folder ---------------------------------------------------------------------------------
HEADS = ('_HEAD_UP', '_HEAD_UP_W', '_READY_E', '_READY_W', '_H45', '_H45_W', '_H45CW', '_H45CW_W')


def check():
    """every typed layer inside the frame and in B, T or M only; every frame drawn; the axe the locked head's size"""
    bad = 0
    metal = {n: sum(ch in 'smble' for ch in getattr(TF, n)) for n in HEADS}
    for sid, st, drawn in ([(i, v, DRAWN) for i, v in STAGINGS.items()] + [(i, v, ALL) for i, v in ROUND2.items()]
                           + [(i, v, ALL) for i, v in ROUND3.items()] + [(i, v, ALL) for i, v in ROUND4.items()]):
        for f in 'SN':
            for k in drawn:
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
    print('the end-on head (round 2), its flat px:', sum(ch == 'T' for ch in _END_S))
    stub = sum(r[7:9].count('T') for r in rows_of(_RAISE_S)[6:])      # its last 3 rows carry the handle at columns 7-8
    print('the raised head (round 3): %d flat px of head and %d of handle stub' % (_RAISE_S.count('T') - stub, stub))
    return bad + check2() + check3() + check4() + check5() + check6()


def check2():
    """round 2: every frame changes. Per version and facing, round the loop (0-7 and back to 0): the pixels that differ
    from the frame before, and how far the axe (its T pixels' middle) moves; a frame the same as the one before, or one
    where neither she nor the axe moves, fails"""
    bad = 0
    for sid in sorted(ROUND2) + sorted(ROUND3) + sorted(ROUND4):
        for f in 'SN':
            fr = [frame(sid, f, k) for k in ALL]
            line = []
            for k in ALL:
                a, b = fr[k - 1], fr[k]
                d = int((a != b).sum())
                ya, xa = np.nonzero(a == 'T')
                yb, xb = np.nonzero(b == 'T')
                mv = ((xb.mean() - xa.mean()) ** 2 + (yb.mean() - ya.mean()) ** 2) ** .5
                line.append('%d:%3dpx %4.1f' % (k, d, mv))
                if d < 12:
                    print(sid, f, k, 'hardly changes from', (k - 1) % 8, d, 'px'); bad += 1
            print('%s %s  changed px and the axe\'s move (px) from the frame before: %s' % (sid, f, '  '.join(line)))
    return bad


def check3():
    """round 3: the kept frames are B2's own (the same objects); the axe's path round the loop (the middle of its T
    pixels, as check2): the moves after the hit (6 -> 7 -> 0: round 2's critic saw a 25 px snap from 6 to 7) and how
    far 4 lies out from the line from 3 to 5 (the arc: round 2's N moved along one vertical line and pumped); 4 within
    2 px of that line fails"""
    bad = 0
    for sid in sorted(ROUND3):
        v = ROUND3[sid]
        for f, keep in (('S', (0, 1, 4)), ('N', (0, 1))):
            for k in keep:
                if v[f][k] is not ROUND2['B2'][f][k]:
                    print(sid, f, k, 'is not B2\'s kept frame'); bad += 1
        for f in 'SN':
            mid = []
            for k in ALL:
                ys, xs = np.nonzero(frame(sid, f, k) == 'T')
                mid.append((xs.mean(), ys.mean()))
            mv = [((mid[k][0] - mid[k - 1][0]) ** 2 + (mid[k][1] - mid[k - 1][1]) ** 2) ** .5 for k in ALL]
            (x3, y3), (x4, y4), (x5, y5) = mid[3], mid[4], mid[5]
            # the signed distance of 4 from the line 3-5, positive outward (her right: the screen's left facing S)
            d = ((x5 - x3) * (y4 - y3) - (y5 - y3) * (x4 - x3)) / (((x5 - x3) ** 2 + (y5 - y3) ** 2) ** .5)
            out = d if f == 'S' else -d
            print('%s %s  the axe\'s middle: %s;  6->7 %.1f px, 7->0 %.1f px;  4 lies %.1f px out from the line 3-5'
                  % (sid, f, ' '.join('%d(%d,%d)' % (k, round(x), round(y)) for k, (x, y) in enumerate(mid)),
                     mv[7], mv[0], out))
            if out < 2:
                print(sid, f, 'the strike does not arc out (4 within 2 px of the line from 3 to 5)'); bad += 1
    return bad


def check4():
    """round 4: the kept frames are C2's own objects (S0-S4, N0-N3, and S7, N7); the target: its footprint against the
    game's own stump (if the art is there), where it lies against her frame, and for each version how the hit meets it
    (facing S the rows of ground between the head's lowest px and the stump's top; facing N the head's px over the
    stump's footprint and how many of them show); the head's place on 5 against C2's; the axe's path as check3 (the arc
    on 4 and the moves after the hit)"""
    bad = 0
    here = os.path.dirname(os.path.abspath(__file__))
    png = os.path.join(here, '..', '..', '..', STUMP_PNG)
    fp = np.array([[ch == 'X' for ch in r] for r in C.part(_STUMP)])
    if os.path.exists(png):
        a = np.array(Image.open(png).convert('RGBA'))[..., 3] > 10
        inner = a.copy()
        inner[1:-1, 1:-1] = a[1:-1, 1:-1] & a[:-2, 1:-1] & a[2:, 1:-1] & a[1:-1, :-2] & a[1:-1, 2:]
        inner[0, :] = inner[-1, :] = False
        inner[:, 0] = inner[:, -1] = False
        same = inner[2:2 + fp.shape[0], :fp.shape[1]].shape == fp.shape and (inner[2:2 + fp.shape[0], :fp.shape[1]] == fp).all()
        print('the target: today\'s %s without its outline, %d px: %s' % (STUMP_PNG, fp.sum(),
              'the footprint typed here matches it' if same else 'DIFFERS from the footprint typed here'))
        bad += 0 if same else 1
    for f in 'SN':
        st = stump_layer(f)
        ys, xs = np.nonzero(st == 'X')
        print('the target facing %s: anchor %s, footprint rows %d-%d, columns %d-%d (her frame rows 0-%d)'
              % (f, STUMP_ANCHOR[f], ys.min(), ys.max(), xs.min(), xs.max(), C.FH - 1))
    for sid in sorted(ROUND4):
        v = ROUND4[sid]
        for f, keep in (('S', (0, 1, 2, 3, 4, 7)), ('N', (0, 1, 2, 3, 7))):
            for k in keep:
                if v[f][k] is not ROUND3['C2'][f][k]:
                    print(sid, f, k, 'is not C2\'s kept frame'); bad += 1
        for f in 'SN':
            st = stump_layer(f)[:C.FH]
            mid = []
            for k in ALL:
                ys, xs = np.nonzero(frame(sid, f, k) == 'T')
                mid.append((xs.mean(), ys.mean()))
            mv = [((mid[k][0] - mid[k - 1][0]) ** 2 + (mid[k][1] - mid[k - 1][1]) ** 2) ** .5 for k in ALL]
            (x3, y3), (x4, y4), (x5, y5) = mid[3], mid[4], mid[5]
            d = ((x5 - x3) * (y4 - y3) - (y5 - y3) * (x4 - x3)) / (((x5 - x3) ** 2 + (y5 - y3) ** 2) ** .5)
            out = d if f == 'S' else -d
            c2 = np.nonzero(frame('C2', f, 5) == 'T')
            print('%s %s  the axe\'s middle: %s;  on 5 %+.1f px across and %+.1f px down from C2\'s;  6->7 %.1f px, '
                  '7->0 %.1f px;  4 lies %.1f px out from the line 3-5' % (
                      sid, f, ' '.join('%d(%d,%d)' % (k, round(x), round(y)) for k, (x, y) in enumerate(mid)),
                      x5 - c2[1].mean(), y5 - c2[0].mean(), mv[7], mv[0], out))
            if out < 2:
                print(sid, f, 'the strike does not arc out (4 within 2 px of the line from 3 to 5)'); bad += 1
            for k in (5, 6):
                fr = frame(sid, f, k)
                full = np.zeros_like(fr, dtype=bool)        # the axe's px before her body covers any (its back layers)
                for z, x0, y0, rows in ROUND4[sid][f][k]['layers']:
                    r = C.part(rows)
                    for j, row in enumerate(r):
                        for i, ch in enumerate(row):
                            if ch == 'T':
                                full[y0 + j, x0 + i] = True
                if f == 'S':
                    low = np.nonzero(fr == 'T')[0].max()
                    top = np.nonzero(stump_layer(f) == 'X')[0].min()
                    print('   %s S%d: the head\'s lowest px on row %d, the stump\'s top on row %d: %d rows of ground '
                          'between (the frame ends on row %d)' % (sid, k, low, top, top - low - 1, C.FH - 1))
                else:
                    on = full & (st == 'X')
                    print('   %s N%d: the axe %d px (%d seen), %d of them over the stump (%d seen)' % (
                        sid, k, full.sum(), (fr == 'T').sum(), on.sum(), (on & (fr == 'T')).sum()))
    return bad


def full_axe(sid, f, k):
    """every px the axe's layers lay down in frame k (T and the slit K), before her body covers any (back layers)"""
    out = np.zeros((C.FH, C.FW), bool)
    spec = ROUND5[sid][f][k] if sid in ROUND5 else ROUND4[sid][f][k]
    for z, x0, y0, rows in spec.get('layers', []):
        for j, row in enumerate(C.part(rows)):
            for i, ch in enumerate(row):
                if ch in 'TK':
                    out[y0 + j, x0 + i] = True
    return out


def check5():
    """round 5: the kept frames are D2's (S) and D1's (N) own objects; every frame drawn, every layer in the frame and in
    B, T, M, K, C, D; every frame changes. The stump in its own colours: its cut top facing S for decision 17's 14, 15
    and 16 px (rows, middle) and, per version, how the hit meets it: the edge's row against the top's middle, the blade's
    middle against the top's, the px of the head that show over the wood. The comet facing S: px over her body (none
    wanted) and its width into the head. Facing N: how much of the head shows (none wanted: it is behind her hair), its
    middle against the cut top's; nothing of the axe or the smear at her hip; how far the elbow leaves her back; the
    neck gaps closed (no body-bounded hole left, and no stump px inside her outline); the chips inside the frame. The
    arc (4 out from the line 3-5, on the axe's full layers, hidden px too) and the moves after the hit"""
    bad = 0
    keep = {'E1': {'S': (1, 2, 3, 7), 'N': (0, 1, 2, 3, 4, 7)}, 'E2': {'S': (2, 3, 7), 'N': (0, 1, 2, 3, 4, 7)}}
    src = {'S': ROUND4['D2']['S'], 'N': ROUND4['D1']['N']}
    st = stump_rgba()
    a = st[..., 3] > 0
    top_rows = list(range(1, 11))                               # the cut top: the PNG's rows 1-10 (ring and lip)
    for sid in sorted(ROUND5):
        v = ROUND5[sid]
        for f in 'SN':
            for k in keep[sid][f]:
                if v[f][k] is not src[f][k]:
                    print(sid, f, k, 'is not the kept frame'); bad += 1
            for k in ALL:
                if k not in v[f]:
                    print(sid, f, k, 'not drawn'); bad += 1
                    continue
                for z, x0, y0, rows in v[f][k].get('layers', []):
                    r = C.part(rows)
                    odd = set(''.join(r)) - set('BTMKCD.')
                    if odd or z not in ('back', 'top'):
                        print(sid, f, k, 'letters or z', odd, z); bad += 1
                    ys = [y0 + j for j, row in enumerate(r) if row.strip('.')]
                    xs = [x0 + i for row in r for i, ch in enumerate(row) if ch != '.']
                    if ys and (min(ys) < 0 or max(ys) > 63 or min(xs) < 0 or max(xs) > 47):
                        print(sid, f, k, 'a layer leaves the frame', (min(xs), min(ys), max(xs), max(ys))); bad += 1
            fr = [frame(sid, f, k) for k in ALL]
            line = []
            for k in ALL:
                d = int((fr[k - 1] != fr[k]).sum())
                line.append('%d:%3dpx' % (k, d))
                if d < 12:
                    print(sid, f, k, 'hardly changes from', (k - 1) % 8, d, 'px'); bad += 1
            print('%s %s  changed px from the frame before: %s' % (sid, f, '  '.join(line)))
    # the target facing S, decision 17's range
    for ds in (14, 15, 16):
        y0 = 60 + ds - 18
        print('the stump facing S at %d px under her feet: anchor (24, %d), its cut top rows %d-%d, middle %.1f, columns '
              '%d-%d%s' % (ds, 60 + ds, y0 + 1, y0 + 10, y0 + 5.5, 6 + np.nonzero(a[6])[0].min(),
                          6 + np.nonzero(a[6])[0].max(), '  (the shots)' if ds == STUMP5_DS else ''))
    ya = STUMP5_ANCHOR['N'][1] - 18
    print('the stump facing N: anchor %s, its cut top rows %d-%d (behind her hair), middle %.1f'
          % (STUMP5_ANCHOR['N'], ya + 1, ya + 10, ya + 5.5))
    for sid in sorted(ROUND5):
        v = ROUND5[sid]
        for k in OVER_S:
            hx, hy = v['S'][k]['head']
            edge = hy + 10                                      # the strike head's edge row (its box's row 10)
            fr = frame(sid, 'S', k)
            seen = np.nonzero(fr == 'T')
            sy0 = 60 + STUMP5_DS - 18
            over = int(sum(1 for y, x in zip(*seen) if y >= sy0 + 1 and a[y - sy0, x - 6]))
            slit = sorted(set(int(y) for y in np.nonzero(fr == 'K')[0]))
            print('   %s S%d: the head\'s edge on row %d (%s past the top\'s middle at 14/15/16 px: %s); its lowest '
                  'px drawn on row %d, the slit on row %s; the blade\'s middle at column %.1f (the top\'s 23.5); %d px '
                  'of the axe over the wood' % (sid, k, edge, 'rows', ', '.join('%.1f' % (edge - (60 + ds - 18 + 5.5))
                                                                                   for ds in (14, 15, 16)),
                                               seen[0].max(), slit, hx + 4.5, over))
            if not (1.5 <= edge - (sy0 + 5.5) <= 3):
                print('   %s S%d: the edge does not sink 1.5-3 rows past the top\'s middle' % (sid, k)); bad += 1
        # the comet facing S: over her body?
        spec = v['S'][5]
        body5 = spec['base']()
        com = np.zeros_like(body5, dtype=bool)
        for z, x0, y0, rows in spec['layers']:
            if is_smear(rows):
                for j, row in enumerate(C.part(rows)):
                    for i, ch in enumerate(row):
                        if ch == 'M':
                            com[y0 + j, x0 + i] = True
        ys = np.nonzero(com)[0]
        last = [int(com[y].sum()) for y in range(ys.min(), ys.max() + 1)]
        print('   %s S5: the comet %d px, rows %d-%d, %d of them over her body (her boot, by its last rows); widest '
              '%d px in its last third' % (sid, com.sum(), ys.min(), ys.max(), int((com & (body5 != '.')).sum()),
                                           max(last[2 * len(last) // 3:])))
        # facing N: the head behind her hair, the hip, the elbow, the gaps, the chips
        for k in (5, 6):
            fr = frame(sid, 'N', k)
            full = full_axe(sid, 'N', k)
            yy, xx = np.nonzero(full)
            hip = int((np.isin(fr[40:, 30:], list('TM'))).sum())
            bare = body('N', k)
            back = max(np.nonzero(bare[r] != '.')[0].max() for r in range(41, 45))
            arm = max(np.nonzero(fr[r] != '.')[0].max() for r in range(39, 47) if (fr[r] == 'B').any())
            chips = np.nonzero(np.isin(fr, ['C', 'D']))
            print('   %s N%d: the axe %d px, %d of them seen; its middle (%.1f, %.1f), the cut top\'s (23.5, %.1f); %d px '
                  'of the axe or the smear at her hip (rows 40+, columns 30+); her back at shoulder height to column %d, '
                  'her arm to %d (%d px past); the chips %d px, columns %d-%d, rows %d-%d' % (
                      sid, k, full.sum(), int((fr == 'T').sum()), xx.mean(), yy.mean(), ya + 5.5, hip, back, arm,
                      arm - back, len(chips[0]), chips[1].min(), chips[1].max(), chips[0].min(), chips[0].max()))
            if (fr == 'T').sum() or hip:
                print('   %s N%d: the axe shows, or something lands at her hip' % (sid, k)); bad += 1
            if chips[1].min() < 2 or chips[1].max() > 45 or chips[0].min() < 2:
                print('   %s N%d: a chip within 2 px of the frame\'s edge' % (sid, k)); bad += 1
        for k in ALL:
            fr = frame(sid, 'N', k)
            sh = shot5(sid, 'N', k)
            raw = (STAGINGS.get(sid) or ROUND5[sid])['N'][k]
            left = body_holes(fr)
            # stump px inside her outline: a clear px of her frame with her figure on both sides in its row and column
            mine = fr != '.'
            inside = 0
            for y in range(C.FH):
                for x in range(C.FW):
                    if not mine[y, x] and sh[y, x, 3] and mine[y, :x].any() and mine[y, x + 1:].any() \
                            and mine[:y, x].any() and mine[y + 1:, x].any() and (fr[y, max(0, x - 3):x + 4] == 'B').sum() >= 6:
                        inside += 1
            if left or inside:
                print('   %s N%d: %d gaps left inside her, %d stump px framed by her body' % (sid, k, len(left), inside))
                bad += 1 if left else 0
        print('   %s N: no body-bounded gap left in any frame (the neck gaps that showed the stump as two eyes closed)' % sid)
        # the arc and the moves after the hit, on the axe's full layers (hidden px too)
        for f in 'SN':
            mid = []
            for k in ALL:
                spec = ROUND5[sid][f][k]
                full = np.zeros((C.FH, C.FW), bool)
                for z, x0, y0, rows in spec.get('layers', []):
                    for j, row in enumerate(C.part(rows)):
                        for i, ch in enumerate(row):
                            if ch == 'T':
                                full[y0 + j, x0 + i] = True
                ys, xs = np.nonzero(full)
                mid.append((xs.mean(), ys.mean()))
            mv = [((mid[k][0] - mid[k - 1][0]) ** 2 + (mid[k][1] - mid[k - 1][1]) ** 2) ** .5 for k in ALL]
            (x3, y3), (x4, y4), (x5, y5) = mid[3], mid[4], mid[5]
            d = ((x5 - x3) * (y4 - y3) - (y5 - y3) * (x4 - x3)) / (((x5 - x3) ** 2 + (y5 - y3) ** 2) ** .5)
            out = d if f == 'S' else -d
            print('%s %s  the axe\'s middle (hidden px too): %s;  4->5 %+.1f across, %+.1f down;  6->7 %.1f px, '
                  '7->0 %.1f px;  4 lies %.1f px out from the line 3-5' % (
                      sid, f, ' '.join('%d(%d,%d)' % (k, round(x), round(y)) for k, (x, y) in enumerate(mid)),
                      x5 - x4, y5 - y4, mv[7], mv[0], out))
            if out < 2:
                print(sid, f, 'the strike does not arc out (4 within 2 px of the line from 3 to 5)'); bad += 1
            if f == 'N' and abs(x5 - x4) < 4:
                print(sid, f, '4 -> 5 drops straight down (a pump)'); bad += 1
    return bad


def full_layers6(sid, k, letters='TK'):
    """every px round 6's layers lay down in N frame k in `letters`, before her body covers any (back layers)"""
    out = np.zeros((C.FH, C.FW), bool)
    for z, x0, y0, rows in ROUND6[sid]['N'][k].get('layers', []):
        for j, row in enumerate(C.part(rows)):
            for i, ch in enumerate(row):
                if ch in letters:
                    out[y0 + j, x0 + i] = True
    return out


def top_seen6(sid, k, back=0, dx=None):
    """px of the stump's cut top (the PNG's rows 1-10) and of its light ring (b, d) that show in round 6's shot"""
    st = stump_rgba()
    fr = frame(sid, 'N', k)
    ax = 24 + (ROUND6[sid]['dx'] if dx is None else dx)
    ay = STUMP5_ANCHOR['N'][1] - back
    x0, y0 = ax - 18, ay - 18
    light = {(0xc4, 0xa0, 0x66), (0xa8, 0x80, 0x4e)}
    top = ring = 0
    for j in range(1, 11):
        for i in range(st.shape[1]):
            if not st[j, i, 3]:
                continue
            y, x = y0 + j, x0 + i
            hidden = 0 <= y < C.FH and 0 <= x < C.FW and fr[y, x] != '.' and ALPHA6.get(fr[y, x], 255) == 255
            if not hidden:
                top += 1
                ring += tuple(st[j, i, :3]) in light
    return top, ring


def check6():
    """round 6 (facing N, three offsets): the kept frames are E2's own objects (N0, N1) and N2-N4, N7 one object for
    every version; every frame drawn, every layer in the frame and in B, T, M, K, C, D and the fade u, v, w; every frame
    changes. The stump: where it stands per offset, how much of its cut top shows past her in every frame (some must),
    and what a step back would show. N2-N3 the arm off her hair (the gap per row). N4 against N0. The hit (N5, N6): the
    slit against the top's middle and on the top, how much of the head, the handle and her fist shows, the head's
    middle against the top's. The comet: its fade by thirds (the tail faded), its px over her, its widest third. The
    chips: in her frame, one narrow fan over the bite. The arc on the axe's full layers: 4 off the line 3-5, 4 -> 5
    across (no pump), and the moves after the hit"""
    bad = 0
    st = stump_rgba()
    for sid in sorted(ROUND6):
        v = ROUND6[sid]['N']
        for k in (0, 1):
            if v[k] is not ROUND5['E2']['N'][k]:
                print(sid, 'N%d' % k, 'is not E2\'s kept frame'); bad += 1
        for k in (2, 3, 4, 7):
            if v[k] is not _N6_SHARED[k]:
                print(sid, 'N%d' % k, 'is not the shared frame'); bad += 1
        for k in ALL:
            if k not in v:
                print(sid, 'N%d' % k, 'not drawn'); bad += 1
                continue
            for z, x0, y0, rows in v[k].get('layers', []):
                r = C.part(rows)
                odd = set(''.join(r)) - set('BTMKCDuvw.')
                if odd or z not in ('back', 'top'):
                    print(sid, 'N%d' % k, 'letters or z', odd, z); bad += 1
                ys = [y0 + j for j, row in enumerate(r) if row.strip('.')]
                xs = [x0 + i for row in r for i, ch in enumerate(row) if ch != '.']
                if ys and (min(ys) < 0 or max(ys) > 63 or min(xs) < 0 or max(xs) > 47):
                    print(sid, 'N%d' % k, 'a layer leaves her frame', (min(xs), min(ys), max(xs), max(ys))); bad += 1
        fr = [frame(sid, 'N', k) for k in ALL]
        line = []
        for k in ALL:
            d = int((fr[k - 1] != fr[k]).sum())
            line.append('%d:%3dpx' % (k, d))
            if d < 12:
                print(sid, 'N%d' % k, 'hardly changes from', (k - 1) % 8, d, 'px'); bad += 1
        print('%s N  changed px from the frame before: %s' % (sid, '  '.join(line)))
    # the stump per offset, and the step back
    ya = STUMP5_ANCHOR['N'][1] - 18
    print('the stump facing N, behind her at the game\'s height: its cut top rows %d-%d, middle %.1f' % (ya + 1, ya + 10,
                                                                                                         ya + 5.5))
    tot = int(sum((st[j, :, 3] > 0).sum() for j in range(1, 11)))
    for sid in sorted(ROUND6):
        dx = ROUND6[sid]['dx']
        cols = np.nonzero(st[6, :, 3])[0]
        print('%s: she stands %d px west of its centre line: anchor (%d, %d), the cut top columns %d-%d (middle %.1f); '
              'the top %d px' % (sid, dx, 24 + dx, ya + 18, 24 + dx - 18 + cols.min(), 24 + dx - 18 + cols.max(),
                                 23.5 + dx, tot))
        print('   a step back (the stump up the screen), cut top px seen (light ring px) at N0 / N5:  %s' % '  '.join(
            'back %+d: %d (%d) / %d (%d)' % ((b,) + top_seen6(sid, 0, b) + top_seen6(sid, 5, b)) for b in (0, 2, 4, -2, -4)))
        seen = [top_seen6(sid, k) for k in ALL]
        print('   the cut top seen in each frame (light ring): %s' % '  '.join('%d:%d(%d)' % ((k,) + s)
                                                                           for k, s in enumerate(seen)))
        if min(t for t, _ in seen) == 0 or min(r for _, r in seen) == 0:
            print('   %s: the cut top (or its light ring) hidden in a frame' % sid); bad += 1
    # N2, N3: the arm off her hair; N4 against N0
    for k, arm in ((2, _ARM6_N2), (3, _ARM6_N3), (4, _ARM6_N4)):
        bare = body('N', k)
        close_gaps(bare)
        gaps = []
        for y, a, b in arm:
            hair = np.nonzero(bare[y] != '.')[0]
            if len(hair) and hair.max() >= 31:          # above the shoulder: her hair (the bob) reaches past column 30
                gaps.append(a - hair.max() - 1)
        print('N%d: the arm\'s gap to her hair, rows above her shoulder: %s px (fewest %d)' % (k, gaps, min(gaps)))
        if min(gaps[:-1]) < 1:
            print('N%d: the arm touches her hair above the shoulder' % k); bad += 1
    f0, f4 = frame('F3', 'N', 0), frame('F3', 'N', 4)
    a0, a4 = np.nonzero(f0 == 'T'), np.nonzero(f4 == 'T')
    print('N4 against N0: %d px differ; the axe\'s middle (%.1f, %.1f) against (%.1f, %.1f); N0 %d axe px over rows '
          '%d-%d, N4 %d over rows %d-%d' % (int((f0 != f4).sum()), a4[1].mean(), a4[0].mean(), a0[1].mean(),
                                            a0[0].mean(), len(a0[0]), a0[0].min(), a0[0].max(), len(a4[0]),
                                            a4[0].min(), a4[0].max()))
    for sid in sorted(ROUND6):
        v = ROUND6[sid]['N']
        dx, d = ROUND6[sid]['dx'], _HIT6[sid]
        x0, y0 = 24 + dx - 18, ya
        for k in (5, 6):
            fr = frame(sid, 'N', k)
            bare = body('N', k)
            close_gaps(bare)
            head = np.zeros_like(fr, dtype=bool)
            for y, a, b in moved(_BITE6, d):
                head[y, a:b + 1] = True
            hand = np.zeros_like(head)
            for y, a, b in moved(_HANDLE6, d):
                hand[y, a:b + 1] = True
            fist = np.zeros_like(head)
            for y, a, b in moved(_FIST6, d):
                fist[y, a:b + 1] = True
            slit = [(y, x) for y, a, b in moved(_SLIT6, d) for x in range(a, b + 1)]
            on = sum(1 for y, x in slit if 1 <= y - y0 <= 10 and 0 <= x - x0 < st.shape[1] and st[y - y0, x - x0, 3]
                     and fr[y, x] == 'K')
            hy, hx = np.nonzero(head)
            print('   %s N%d: the slit on row %d (%.1f rows past the top\'s middle), %d of its %d px on the cut top; the '
                  'head %d px, %d seen, its middle (%.1f, %.1f) against the top\'s (%.1f, %.1f); the handle %d seen of '
                  '%d; her fist %d px past her bare outline' % (
                      sid, k, slit[0][0], slit[0][0] - (ya + 5.5), on, len(slit), head.sum(),
                      int((head & (fr == 'T')).sum()), hx.mean(), hy.mean(), 23.5 + dx, ya + 5.5,
                      int((hand & (fr == 'T')).sum()), hand.sum(), int((fist & (bare == '.')).sum())))
            if on < len(slit) - 1:
                print('   %s N%d: the slit is not on the cut top' % (sid, k)); bad += 1
            if not (head & (fr == 'T')).any():
                print('   %s N%d: none of the head shows' % (sid, k)); bad += 1
            ch = np.nonzero(np.isin(fr, ['C', 'D']))
            cx, cy = np.mean([x for _, x in slit]), slit[0][0]
            ang = [np.degrees(np.arctan2(x - cx, cy - y)) for y, x in zip(*ch)]
            print('   %s N%d: the chips %d px, columns %d-%d, rows %d-%d, all above the bite: %s; the fan %.0f to %.0f '
                  'degrees from straight up (%.0f wide)' % (sid, k, len(ch[0]), ch[1].min(), ch[1].max(), ch[0].min(),
                                                           ch[0].max(), bool(ch[0].max() < cy), min(ang), max(ang),
                                                           max(ang) - min(ang)))
            if max(ang) - min(ang) > 40 or ch[0].max() >= cy:
                print('   %s N%d: the chips are not one narrow fan over the bite' % (sid, k)); bad += 1
        # the comet: its fade, over her, its widest third
        com = full_layers6(sid, 5, 'Muvw')
        fr5 = frame(sid, 'N', 5)
        rows = sorted(set(np.nonzero(com)[0]))
        n3 = len(rows) // 3
        thirds = [[fr5[y, x] for y in rows[i * n3:(i + 1) * n3 if i < 2 else len(rows)] for x in range(C.FW)
                   if com[y, x]] for i in range(3)]
        # what a hidden px would have been: read the layer, not the frame
        lay5 = np.full((C.FH, C.FW), '.', dtype='<U1')
        for z, x0_, y0_, rr in ROUND6[sid]['N'][5]['layers']:
            for j, row in enumerate(C.part(rr)):
                for i, c in enumerate(row):
                    if c in 'Muvw':
                        lay5[y0_ + j, x0_ + i] = c
        thirds = [''.join(sorted(''.join(lay5[y][lay5[y] != '.']) for y in rows[i * n3:(i + 1) * n3 if i < 2 else
                                                                                   len(rows)])) for i in range(3)]
        widths = [int(com[y].sum()) for y in rows]
        tail = full_layers6(sid, 4, 'T')
        ty, tx = rows[0], np.nonzero(com[rows[0]])[0]
        near = min(abs(ty - y) + abs(int(tx.min()) - x) for y, x in zip(*np.nonzero(tail)))
        print('   %s N5 comet: %d px, rows %d-%d; by thirds from the tail: %s; %d px hidden by her; widest %d px in its '
              'last third; its tail %d px from N4\'s head' % (
                  sid, com.sum(), rows[0], rows[-1], ' | '.join(
                      '%s' % {c: t.count(c) for c in 'uvwM' if t.count(c)} for t in thirds),
                  int((com & np.isin(fr5, list('BT'))).sum()), max(widths[2 * len(widths) // 3:]), near))
        if set(thirds[0]) - set('uv'):
            print('   %s N5: the comet\'s tail is not faded' % sid); bad += 1
        # the arc and the moves after the hit, on the axe's full layers
        mid = []
        for k in ALL:
            if k in (0, 1):
                ys, xs = np.nonzero(full_axe('E2', 'N', k))
            else:
                ys, xs = np.nonzero(full_layers6(sid, k))
            mid.append((xs.mean(), ys.mean()))
        mv = [((mid[k][0] - mid[k - 1][0]) ** 2 + (mid[k][1] - mid[k - 1][1]) ** 2) ** .5 for k in ALL]
        (x3, y3), (x4, y4), (x5, y5) = mid[3], mid[4], mid[5]
        dd = ((x5 - x3) * (y4 - y3) - (y5 - y3) * (x4 - x3)) / (((x5 - x3) ** 2 + (y5 - y3) ** 2) ** .5)
        print('%s N  the axe\'s middle (hidden px too): %s;  4 lies %.1f px off the line 3-5 (%s);  4->5 %+.1f across, '
              '%+.1f down;  6->7 %.1f px, 7->0 %.1f px' % (
                  sid, ' '.join('%d(%d,%d)' % (k, round(x), round(y)) for k, (x, y) in enumerate(mid)), abs(dd),
                  'in, over her crown' if dd > 0 else 'out', x5 - x4, y5 - y4, mv[7], mv[0]))
        if abs(dd) < 2:
            print(sid, 'N: the strike does not arc (4 within 2 px of the line from 3 to 5)'); bad += 1
        if abs(x5 - x4) < 4:
            print(sid, 'N: 4 -> 5 drops straight down (a pump)'); bad += 1
    return bad


def verify(judge):
    """rebuild every round's critic folder into a scratch folder and compare it byte for byte with judge/<folder>
    (brief.txt is written by hand and left out)"""
    import tempfile, filecmp
    bad = 0
    for n, fn in ((1, review), (2, review2), (3, review3), (4, review4), (5, review5), (6, review6)):
        have = os.path.join(judge, 'her_fb_concepts_r%d' % n)
        if not os.path.isdir(have):
            print('r%d: no folder %s' % (n, have)); bad += 1
            continue
        with tempfile.TemporaryDirectory() as tmp:
            fn(tmp)
            mine = sorted(os.listdir(tmp))
            theirs = sorted(x for x in os.listdir(have) if x != 'brief.txt')
            diff = [x for x in mine if x not in theirs or not filecmp.cmp(os.path.join(tmp, x), os.path.join(have, x),
                                                                          shallow=False)]
            extra = [x for x in theirs if x not in mine]
            print('r%d: %d files rebuilt, %s' % (n, len(mine), 'all the same byte for byte' if not diff and not extra
                                                  else 'DIFFERENT %s, not rebuilt %s' % (diff, extra)))
            bad += len(diff) + len(extra)
    return bad


def tiles_of(frames, scale, ground=GROUND):
    return [Image.fromarray(on_ground(rgba(c), ground), 'RGBA').resize((C.FW * scale, C.FH * scale), Image.NEAREST)
            for c in frames]


def row_sheet(rows, labels, scale, split=5, gap=2, mid=10, ground=None):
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
        for i, im in enumerate(tiles_of(r, scale, ground or GROUND)):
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


def review2(out):
    """round 2's critic folder: the sheet (B1 and B2, a row each: S 0-7, then N 0-7) and a strip per version at 1x and
    4x, and each version's swing at the game's timing as GIFs at 1x and 4x (all 8 frames drawn, no stand-ins)"""
    os.makedirs(out, exist_ok=True)
    rows, labels = [], []
    durs = [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:]
    for sid in sorted(ROUND2):
        r = [frame(sid, 'S', k) for k in ALL] + [frame(sid, 'N', k) for k in ALL]
        rows.append(r)
        labels.append('%s    S 0-7                N 0-7' % sid)
        for sc in (1, 4):
            row_sheet([r], [labels[-1]], sc, split=8).save(os.path.join(out, 'version_%s_strip_%dx.png' % (sid, sc)))
        for f in 'SN':
            fr = [on_ground(rgba(frame(sid, f, k))) for k in ALL]
            for sc in (1, 4):
                ims = [Image.fromarray(a, 'RGBA').convert('RGB').resize((C.FW * sc, C.FH * sc), Image.NEAREST)
                       for a in fr]
                ims[0].save(os.path.join(out, 'version_%s_%s_gametiming_%dx.gif' % (sid, f, sc)), save_all=True,
                            append_images=ims[1:], duration=durs, loop=0, disposal=2)
    for sc in (1, 4):
        row_sheet(rows, labels, sc, split=8).save(os.path.join(out, 'versions_all_%dx.png' % sc))


def review3(out):
    """round 3's critic folder: as round 2's (the sheet, C1 and C2 a row each: S 0-7, then N 0-7, and a strip per
    version, at 1x and 4x; each version's swing at the game's timing as GIFs at 1x and 4x), every sheet and GIF on the
    light ground and again on the game's dark ground (_dark)"""
    os.makedirs(out, exist_ok=True)
    durs = [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:]
    for tag, ground in (('', GROUND), ('_dark', GROUND_DARK)):
        rows, labels = [], []
        for sid in sorted(ROUND3):
            r = [frame(sid, 'S', k) for k in ALL] + [frame(sid, 'N', k) for k in ALL]
            rows.append(r)
            labels.append('%s    S 0-7                N 0-7' % sid)
            for sc in (1, 4):
                row_sheet([r], [labels[-1]], sc, split=8, ground=ground).save(
                    os.path.join(out, 'version_%s_strip%s_%dx.png' % (sid, tag, sc)))
            for f in 'SN':
                fr = [on_ground(rgba(frame(sid, f, k)), ground) for k in ALL]
                for sc in (1, 4):
                    ims = [Image.fromarray(a, 'RGBA').convert('RGB').resize((C.FW * sc, C.FH * sc), Image.NEAREST)
                           for a in fr]
                    ims[0].save(os.path.join(out, 'version_%s_%s_gametiming%s_%dx.gif' % (sid, f, tag, sc)),
                                save_all=True, append_images=ims[1:], duration=durs, loop=0, disposal=2)
        for sc in (1, 4):
            row_sheet(rows, labels, sc, split=8, ground=ground).save(os.path.join(out, 'versions_all%s_%dx.png' % (tag, sc)))


def tiles4(frames_, scale, ground):
    return [Image.fromarray(on_ground(rgba(c), ground), 'RGBA').resize((C.FW * scale, TILE_H * scale), Image.NEAREST)
            for c in frames_]


def row_sheet4(rows, labels, scale, ground, split=8, gap=2, mid=10):
    """as row_sheet, for the round 4 shots (her frame and the ground under it, TILE_H rows): a short dark tick in the
    gap left of every shot marks her frame's last row (63), so the frame's edge shows without drawing on the ground"""
    fw, fh = C.FW * scale, TILE_H * scale
    n = max(len(r) for r in rows)
    W = 6 + n * (fw + gap * scale) + mid * scale
    lab = 12 if scale >= 2 else 10
    Hh = 4 + len(rows) * (fh + gap * scale + lab)
    out = Image.new('RGBA', (W, Hh), (150, 146, 140, 255))
    d = ImageDraw.Draw(out)
    y = 4
    for r, t in zip(rows, labels):
        d.text((6, y - 1), t, fill=(20, 18, 24, 255))
        y += lab
        x = 6
        for i, im in enumerate(tiles4(r, scale, ground)):
            if i == split:
                x += mid * scale
            out.alpha_composite(im, (x, y))
            ty = y + C.FH * scale - max(1, scale // 2)
            d.rectangle((x - gap * scale, ty, x - 1, ty + max(1, scale // 2) - 1), fill=(20, 18, 24, 255))
            x += fw + gap * scale
        y += fh + gap * scale
    return out


def review4(out):
    """round 4's critic folder: as round 3's (the sheet, D1 and D2 a row each: S 0-7, then N 0-7, and a strip per
    version, at 1x and 4x; each version's swing at the game's timing as GIFs at 1x and 4x; everything on the light and
    the dark ground), every frame now the SHOT: her frame and the ground under it, with the stump where the game puts it"""
    os.makedirs(out, exist_ok=True)
    durs = [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:]
    for tag, ground in (('', GROUND), ('_dark', GROUND_DARK)):
        rows, labels = [], []
        for sid in sorted(ROUND4):
            r = [shot(sid, 'S', k) for k in ALL] + [shot(sid, 'N', k) for k in ALL]
            rows.append(r)
            labels.append('%s    S 0-7                N 0-7' % sid)
            for sc in (1, 4):
                row_sheet4([r], [labels[-1]], sc, ground).save(
                    os.path.join(out, 'version_%s_strip%s_%dx.png' % (sid, tag, sc)))
            for f in 'SN':
                fr = [on_ground(rgba(shot(sid, f, k)), ground) for k in ALL]
                for sc in (1, 4):
                    ims = [Image.fromarray(a, 'RGBA').convert('RGB').resize((C.FW * sc, TILE_H * sc), Image.NEAREST)
                           for a in fr]
                    ims[0].save(os.path.join(out, 'version_%s_%s_gametiming%s_%dx.gif' % (sid, f, tag, sc)),
                                save_all=True, append_images=ims[1:], duration=durs, loop=0, disposal=2)
        for sc in (1, 4):
            row_sheet4(rows, labels, sc, ground).save(os.path.join(out, 'versions_all%s_%dx.png' % (tag, sc)))


def row_sheet5(rows, labels, scale, ground, split=8, gap=2, mid=10):
    """as row_sheet4, for the round 5 shots (RGBA arrays: the stump in its own colours under or over her flat frame)"""
    fw, fh = C.FW * scale, TILE_H * scale
    n = max(len(r) for r in rows)
    W = 6 + n * (fw + gap * scale) + mid * scale
    lab = 12 if scale >= 2 else 10
    Hh = 4 + len(rows) * (fh + gap * scale + lab)
    out = Image.new('RGBA', (W, Hh), (150, 146, 140, 255))
    d = ImageDraw.Draw(out)
    y = 4
    for r, t in zip(rows, labels):
        d.text((6, y - 1), t, fill=(20, 18, 24, 255))
        y += lab
        x = 6
        for i, a in enumerate(r):
            if i == split:
                x += mid * scale
            im = Image.fromarray(on_ground(a, ground), 'RGBA').resize((fw, fh), Image.NEAREST)
            out.alpha_composite(im, (x, y))
            ty = y + C.FH * scale - max(1, scale // 2)
            d.rectangle((x - gap * scale, ty, x - 1, ty + max(1, scale // 2) - 1), fill=(20, 18, 24, 255))
            x += fw + gap * scale
        y += fh + gap * scale
    return out


def review5(out):
    """round 5's critic folder: as round 4's (the sheet, E1 and E2 a row each: S 0-7, then N 0-7, and a strip per
    version, at 1x and 4x; each version's swing at the game's timing as GIFs at 1x and 4x; everything on the light and
    the dark ground), every shot with the stump in its own colours where the game puts it under decision 17"""
    os.makedirs(out, exist_ok=True)
    durs = [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:]
    for tag, ground in (('', GROUND), ('_dark', GROUND_DARK)):
        rows, labels = [], []
        for sid in sorted(ROUND5):
            r = [shot5(sid, 'S', k) for k in ALL] + [shot5(sid, 'N', k) for k in ALL]
            rows.append(r)
            labels.append('%s    S 0-7                N 0-7' % sid)
            for sc in (1, 4):
                row_sheet5([r], [labels[-1]], sc, ground).save(
                    os.path.join(out, 'version_%s_strip%s_%dx.png' % (sid, tag, sc)))
            for f in 'SN':
                fr = [on_ground(shot5(sid, f, k), ground) for k in ALL]
                for sc in (1, 4):
                    ims = [Image.fromarray(a, 'RGBA').convert('RGB').resize((C.FW * sc, TILE_H * sc), Image.NEAREST)
                           for a in fr]
                    ims[0].save(os.path.join(out, 'version_%s_%s_gametiming%s_%dx.gif' % (sid, f, tag, sc)),
                                save_all=True, append_images=ims[1:], duration=durs, loop=0, disposal=2)
        for sc in (1, 4):
            row_sheet5(rows, labels, sc, ground).save(os.path.join(out, 'versions_all%s_%dx.png' % (tag, sc)))


def row_sheet6(rows, labels, scale, ground, gap=2):
    """rows of RGBA shots (any width, TILE_H tall) on the ground, a label over each row; a short dark tick left of every
    shot at her frame's last row (63) and, under a shot wider than her frame, one at her frame's right edge"""
    W = 6 + max(sum(a.shape[1] * scale + gap * scale for a in r) for r in rows)
    lab = 12 if scale >= 2 else 10
    Hh = 4 + len(rows) * (TILE_H * scale + gap * scale + lab)
    out = Image.new('RGBA', (W, Hh), (150, 146, 140, 255))
    d = ImageDraw.Draw(out)
    t = max(1, scale // 2)
    y = 4
    for r, txt in zip(rows, labels):
        d.text((6, y - 1), txt, fill=(20, 18, 24, 255))
        y += lab
        x = 6
        for a in r:
            im = Image.fromarray(ground6(a, ground), 'RGBA').resize((a.shape[1] * scale, TILE_H * scale), Image.NEAREST)
            out.alpha_composite(im, (x, y))
            ty = y + C.FH * scale - t
            d.rectangle((x - gap * scale, ty, x - 1, ty + t - 1), fill=(20, 18, 24, 255))
            if a.shape[1] > C.FW:
                tx = x + C.FW * scale
                d.rectangle((tx - t, y + TILE_H * scale, tx - 1, y + TILE_H * scale + gap * scale - 1),
                            fill=(20, 18, 24, 255))
            x += a.shape[1] * scale + gap * scale
        y += TILE_H * scale + gap * scale
    return out


def review6(out):
    """round 6's critic folder (facing N only, F1, F2, F3: she stands 8, 12, 16 px west of the stump): the sheet (round
    5's E2 facing S for context, unchanged, then a row per version, N 0-7) and a strip per version at 1x and 4x; each
    version's swing at the game's timing as GIFs at 1x and 4x, and E2's facing S for context; everything on the light
    and the dark ground"""
    os.makedirs(out, exist_ok=True)
    durs = [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:]
    ctx = [shot5('E2', 'S', k) for k in ALL]
    ctx_label = 'for context, facing S (unchanged): S 0-7'
    for tag, ground in (('', GROUND), ('_dark', GROUND_DARK)):
        rows, labels = [ctx], [ctx_label]
        for sid in sorted(ROUND6):
            r = [shot6(sid, k) for k in ALL]
            rows.append(r)
            labels.append('%s    N 0-7    she stands %d px west of the stump' % (sid, ROUND6[sid]['dx']))
            for sc in (1, 4):
                row_sheet6([r], [labels[-1]], sc, ground).save(
                    os.path.join(out, 'version_%s_strip%s_%dx.png' % (sid, tag, sc)))
        for sc in (1, 4):
            row_sheet6(rows, labels, sc, ground).save(os.path.join(out, 'versions_all%s_%dx.png' % (tag, sc)))
            row_sheet6([ctx], [ctx_label], sc, ground).save(os.path.join(out, 'context_S_strip%s_%dx.png' % (tag, sc)))
        for name, shots in [('version_%s_N' % sid, [shot6(sid, k) for k in ALL]) for sid in sorted(ROUND6)] \
                + [('context_S', ctx)]:
            for sc in (1, 4):
                ims = [Image.fromarray(ground6(a, ground)[..., :3], 'RGB').resize((a.shape[1] * sc, TILE_H * sc),
                                                                                 Image.NEAREST) for a in shots]
                ims[0].save(os.path.join(out, '%s_gametiming%s_%dx.gif' % (name, tag, sc)), save_all=True,
                            append_images=ims[1:], duration=durs, loop=0, disposal=2)


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        sys.exit(1 if check() else 0)
    elif sys.argv[1] == 'review':
        review(sys.argv[2])
    elif sys.argv[1] == 'review2':
        review2(sys.argv[2])
    elif sys.argv[1] == 'review3':
        review3(sys.argv[2])
    elif sys.argv[1] == 'review4':
        review4(sys.argv[2])
    elif sys.argv[1] == 'review5':
        review5(sys.argv[2])
    elif sys.argv[1] == 'review6':
        review6(sys.argv[2])
    elif sys.argv[1] == 'verify':
        sys.exit(1 if verify(sys.argv[2]) else 0)
    elif sys.argv[1] == 'show':
        show(frame(sys.argv[2], sys.argv[3], int(sys.argv[4])))
