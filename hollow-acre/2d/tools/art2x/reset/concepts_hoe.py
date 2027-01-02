#!/usr/bin/env python3
"""concepts_hoe.py: concept-first STAGING thumbnails for HER HOE swing facing S (toward the camera) and facing N (seen
from behind). OWNER_QUEUE decisions 16 and 26: front and back tool swings go concept-first, as the axe did
(concepts_fb.py, the pattern this file is modelled on; nothing there is edited or imported).

    python3 -I concepts_hoe.py check                every frame drawn, in the frame and in its letters; every frame changes;
                                                    the blade's path; where each landing lies against the tile she tills
    python3 -I concepts_hoe.py check2               round 2's checks (the grip, the face, the landing at today's spot)
    python3 -I concepts_hoe.py review2 <folder>     round 2's critic folder (ROUND2 below; neutral names, today's spot only):
                                                    per option a flat strip, a soil strip, a contact sheet of stills that
                                                    show the motion, a tool-path picture and a game-timing GIF
    python3 -I concepts_hoe.py review <folder>      round 1's critic folder (ROUND1 below): per option a flat strip, a soil
                                                    strip and a game-timing GIF on the farm's ground (the square at
                                                    TODAY's spot and at the option's PLACED spot) and a tool-path picture
    python3 -I concepts_hoe.py verify <judge dir>   rebuild every round's folder and compare it byte for byte with
                                                    <judge dir>/her_hoe_concepts_r1 and <judge dir>/concept_e2 (the
                                                    hand-written brief left out)
    python3 -I concepts_hoe.py notes                the written note per option: the path, where the blade lands against
                                                    the square, and what the engine would need
    python3 -I concepts_hoe.py show <id> <k>        one frame printed as text with a ruler (for typing the layers)

Round 2 (after round 1's critic: SB 4.0 and NA 3.5 picked, neither ready; OWNER_QUEUE decision 30: no placement and
no step for the hoe): two options per facing at today's spot, two hands everywhere (ROUND2 below says what each is).

Round 1: three options per facing, every frame 0-7 of the swing, flat values.
  SA  front and centre, two hands: the plate on its face, landing in front of her boots
  SB  across her front, two hands: the locked side-on views, landing in front of and outside her right boot, a 3 px drag
  SC  beside her, one hand: the locked side-on hoe out to her right, a 5 px pull
  NA  near, two hands: the "7" up beside her shoulder, the rest's view down beside her right knee
  NB  far, one hand: the "7" raised over her right shoulder (the passed axe's path), landing beside her hair
  NC  the long pull, two hands: the "7" set down beside her shoulder and dragged 9 px down her side to her hip

What a thumbnail is: FLAT VALUES on a plain light ground, her 48x64 frame, anchor (24, 60), soles on row 61.
  B  her body (every pixel of her figure, arms included, one dark tone; her outline counts as body)
  T  the hoe (its steel and wood in one mid tone; its outline is left out, as the axe's was: it is the same near-black
     as hers, so at 1x it joins her dark mass where the hoe lies over her and is a thin rim on the ground)
  the ground mark, the third value group: what the blade does to the soil on the hit and the drag (5-6)
     K  the cut (the trough's dark floor)
     C  turned soil, lit (the locked hoe's own clod tone, tools_f PAL c)
     D  turned soil, shaded (PAL d)
No smear is drawn this round (every front and back smear of the axe drew a misread, and the axe facing N passed with
none): the staging has to carry the chop first.

Her body is her LOCKED figure, read through sample.py and never edited: the legs, torso bands, apron, head, hair and the
rise and squash per frame come from the thrust tables in grids_f (the passed axe S and N bodies THRUST_AXE_S and
THRUST_AXE_N; frames 2-3 from the shared tables' loaded knees, as the hoe's side-on wind-up loads them), with the table's
arms left out. Only the arms are typed here, in B: blocks beside her torso and bands between typed joints (what lies in
front of her, inside her outline, is one dark mass in flat values, so only what leaves her outline is typed). The gaps
of 6 px or fewer that her figure encloses are closed (they read as eyes).
The hoe is ONE RIGID HOE at one size: the locked side-on hoe's own drawings (tools_f _HB27, the rest and the chop, the
plate hung upright under the handle's end; _HBR, its "7", the plate hung forward off the top of a leaning handle; their
W mirrors) and the parked front view of the same plate on its face (tools_f _HBF's plate, 9 wide at its edge), placed
here, never redrawn, turned or scaled. The handle between her fists and the drawing's own socket is a 2 px staircase
between two typed end points (as concepts_fb.haft lays the axe's), drawn nowhere else.

Frames: the thrust's 8 at the game's timing (main.js TH over 0.72 s: 60, 90, 100, 100, 50, 140, 90, 100 ms; 400 ms at
the ready between swings). The till fires at 0.55 of the swing, the first moment of frame 5 (game.js: a.t > a.dur *
.55; main.js TH[4] = .55), so the square turns to tilled soil as frame 5 appears.

THE TILE (found in the engine, read only; LESSONS has the measurements):
  - game.js targetTile: the square holding the point 0.8 m ahead of her, 0.1 m south (32 px a metre, a square 32 px).
    Walking with the keys she may stand anywhere, so the square's middle lies 13-45 px ahead of her feet (facing S
    below them on screen, facing N above them) and anywhere within 16 px either side of her.
  - tapact.js tapStand: a tap or click on a square walks her to stand 0.78 m (25 px) from its middle, straight N, S, W
    or E of it. That spot is drawn here as TODAY: the square's middle 25 px ahead on her own column.
  - main.js: the tilled square is painted in code (soilTile), the untilled field is the farm's own dirt texture
    (spr/lpc/obj/tex_dirt.png, read here in its own colours, never copied into the sprite), and the square she faces
    wears the game's pale marker (hlTile). The soil views below draw all three as the game does.
  - facing S her 48x64 frame ends 3 rows under her feet (row 63), so a blade kept inside the frame lands within 3 px of
    her soles: at TODAY's spot the square starts on row 69, 6 rows past the frame. Facing N the square lies behind her
    body (rows 19-50, columns 8-39): the only part of it that shows past her is a 5-9 px margin beside her hips.
  - PLACED (a proposal, never assumed: each option is shown with and without): the engine's own walk-in to a spot per
    facing, which it already has behind the reset flag for the axe (sh1.js, body_<f|m>.json tools._axe.target).
    Facing S she stands with the square's near edge at her heels (its middle 14 px under her feet) and, for SB and
    SC, 13 and 19 px to her right; facing N she stands 18 px WEST of the square's middle line, as she does for the
    axe's stump (16 px), with its middle 22 px ahead, so the square shows past her right side. 'place', per option.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import core as C
import grids_f as G
import sample
import tools_f as TF

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))   # hollow-acre/2d

# ---- the flat values (the axe concepts' own: neutral greys a value step apart) and the ground mark's three -----------
GROUND = '#e4dfd6'                  # a plain light ground, L* about 89
TONE = {'B': '#2a2530',             # her body, L* about 15
        'T': '#7c7479',             # the hoe, L* about 50
        'K': '#3a2a22',             # the cut: the trough's dark floor
        'C': TF.PAL['c'],           # turned soil, lit (#c4a27a)
        'D': TF.PAL['d']}           # turned soil, shaded (#866444)
THRUST_MS = [60, 90, 100, 100, 50, 140, 90, 100]      # judge.py THRUST_MS (main.js TH over 0.72 s)
THRUST_REST_MS = 400
DURS = [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:]
ALL = tuple(range(8))
FIRE = 5                            # the square turns as this frame appears (0.55 of the swing)


# ---- her locked figure, flat ------------------------------------------------------------------------------------
def body(f, tab, k, over=None):
    """her locked body for a thrust frame, in B: table tab's frame k (legs, torso bands, apron, head, hair, rise and
    squash) with the table's own arms left out (the option types its arms). over (round 2): the table's own fields
    set for this frame (the torso bands' lean, as the tables themselves lean her)"""
    s = dict(getattr(G, tab)[k])
    s.update(over or {})
    s['arms'] = []
    ch = C.compose(sample.b3a_frame('f', f, s))
    out = ch.copy()
    out[ch != '.'] = 'B'
    return out


# the body each frame stands on: the passed axe rows, and the shared tables' loaded knees on the wind-up (2-3)
BODY = {'S': [('THRUST_AXE_S', 0), ('THRUST_AXE_S', 1), ('THRUST_S', 2), ('THRUST_S', 3), ('THRUST_AXE_S', 4),
              ('THRUST_AXE_S', 5), ('THRUST_AXE_S', 6), ('THRUST_AXE_S', 7)],
        'N': [('THRUST_AXE_N', 0), ('THRUST_AXE_N', 1), ('THRUST_N', 2), ('THRUST_N', 3), ('THRUST_AXE_N', 4),
              ('THRUST_AXE_N', 5), ('THRUST_AXE_N', 6), ('THRUST_AXE_N', 7)]}
NECK = range(17, 32)     # from behind: the columns of her neck and the tips of her bob beside it


def close_gaps(chars, neck=True):
    """fill the gaps inside her figure (concepts_fb's rule: what stands behind her showed through them as two eyes):
    holes of 6 px or fewer that only her body bounds and, from behind (neck), the 1 px slots in NECK
    between the tips of her bob and her neck, with body left, right and above. In place; returns how many px"""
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
    n = 0
    left = (chars == '.') & ~seen
    while left.any():
        ys, xs = np.nonzero(left)
        comp, todo, rim = [], [(ys[0], xs[0])], set()
        left[ys[0], xs[0]] = False
        while todo:
            y, x = todo.pop()
            comp.append((y, x))
            for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if left[yy, xx]:
                    left[yy, xx] = False
                    todo.append((yy, xx))
                elif chars[yy, xx] != '.':
                    rim.add(chars[yy, xx])
        if rim == {'B'} and len(comp) <= 6:
            for y, x in comp:
                chars[y, x] = 'B'
            n += len(comp)
    for y in range(1, h) if neck else ():
        for x in NECK:
            if chars[y, x] == '.' and chars[y, x - 1] == chars[y, x + 1] == chars[y - 1, x] == 'B':
                chars[y, x] = 'B'
                n += 1
    return n


# ---- the hoe's own drawings, flat (placed, never redrawn) --------------------------------------------------------------
def flat(text, rows=None):
    """a locked tool drawing -> its footprint in T, the outline o left out (rows: a slice of its rows)"""
    r = C.part(text)
    r = r[rows] if rows is not None else r
    return [''.join('T' if ch not in '.,o' else '.' for ch in row) for row in r]


SIDE_E = flat(TF._HB27)                     # the rest and the chop, side on: the handle in from the upper left, the plate
SIDE_W = flat(TF._HB27_W)                   # hung upright under its end; W its mirror
SEVEN_E = flat(TF._HBR)                     # the "7": the plate hung forward off the top of a handle running down and
SEVEN_W = flat(TF._HBR_W)                   # left; W its mirror
FACE = [r[1:10] for r in flat(TF._HBF, slice(3, 9))]    # the plate on its face (9 wide at its edge) under its socket
VIEWS = {'SIDE_E': SIDE_E, 'SIDE_W': SIDE_W, 'SEVEN_E': SEVEN_E, 'SEVEN_W': SEVEN_W, 'FACE': FACE}
# where the handle leaves each drawing (its own last step), from the drawing's corner
SOCKET = {'SIDE_E': (2, 1), 'SIDE_W': (7, 1), 'SEVEN_E': (0, 7), 'SEVEN_W': (13, 7), 'FACE': (3, 0)}
# the middle of the plate's edge (the blade's path is drawn through it), from the drawing's corner
EDGE = {'SIDE_E': (5, 8), 'SIDE_W': (4, 8), 'SEVEN_E': (10, 8), 'SEVEN_W': (3, 8), 'FACE': (4, 5)}


# ---- layers: (z, letter, [(y, x0, x1)]) -----------------------------------------------------------------------------
def line(x0, y0, x1, y1, w=2):
    """a staircase band between two typed end points: one step a row where the run is steep (w px wide), one a column
    where it is shallow (w px tall). Places a band; draws no shape of its own"""
    out = []
    dx, dy = x1 - x0, y1 - y0
    if abs(dy) >= abs(dx):
        n = abs(dy)
        for i in range(n + 1):
            x = x0 + (int(np.floor(dx * i / n + .5)) if n else 0)
            out.append((y0 + (i if dy >= 0 else -i), x, x + w - 1))
    else:
        n = abs(dx)
        for i in range(n + 1):
            y = y0 + int(np.floor(dy * i / n + .5))
            x = x0 + (i if dx >= 0 else -i)
            out += [(y + j, x, x) for j in range(w)]
    return out


def rect(x, y, w, h):
    return [(y + j, x, x + w - 1) for j in range(h)]


def typed(rows, x, y):
    out = []
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch != '.':
                out.append((y + j, x + i, x + i))
    return out


def hoe(view, x, y, grip=None, z='top'):
    """the hoe: a locked drawing placed at (x, y) and, where grip is given, the handle from it to the drawing's socket"""
    L = [(z, 'T', typed(VIEWS[view], x, y))]
    if grip:
        sx, sy = SOCKET[view]
        L.append((z, 'T', line(grip[0], grip[1], x + sx, y + sy)))
    return L


def arm(z, *pts, w=3):
    """an arm in B: bands between typed joints (shoulder, elbow, wrist)"""
    out = []
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        out += line(ax, ay, bx, by, w)
    return [(z, 'B', out)]


def fist(x, y, z='top'):
    return [(z, 'B', rect(x, y, 4, 3))]


def mark(letter, *spans, z='top'):
    return [(z, letter, list(spans))]


def clod(x, y, z='top'):
    """a clod of turned soil: 2 px of lit soil over 2 px of shaded"""
    return [(z, 'C', [(y, x, x + 1)]), (z, 'D', [(y + 1, x, x + 1)])]


ROUND2 = {}       # round 2's options, the same form (filled below ROUND1's)
ROUND1 = {}       # {id: {'f': facing, 'line': ..., 'hands': ..., 'place': (dx, dy), 'frames': [spec x 8]}}
#                   spec: {'L': layers, 'view': the drawing on this frame, 'at': its corner} (the blade's path reads these)


def F(view, x, y, *layers):
    L = []
    for part in layers:
        L += part
    return {'L': L, 'view': view, 'at': (x, y)}


def option(oid):
    return ROUND1[oid] if oid in ROUND1 else ROUND2[oid]


def frame(oid, k):
    """an option's frame k, composed: the back layers, her body, the top layers"""
    o = option(oid)
    f = o['f']
    sp = o['frames'][k]
    base = body(f, *sp.get('bk', BODY[f][k]), sp.get('body'))
    out = np.full((C.FH, C.FW), '.', dtype='<U1')

    def lay(zz):
        for z, letter, spans in o['frames'][k]['L']:
            if z == zz:
                for y, x0, x1 in spans:
                    if not (0 <= y < C.FH and 0 <= x0 and x1 < C.FW):
                        raise ValueError('%s frame %d: a %s span (%d, %d-%d) leaves the frame' % (oid, k, letter, y, x0, x1))
                    out[y, x0:x1 + 1] = letter
    lay('back')
    out[base != '.'] = 'B'
    lay('top')
    close_gaps(out, f == 'N')
    return out


def tool_only(oid, k):
    """the hoe's own pixels on frame k, hidden ones too (for the path and the landing)"""
    out = np.zeros((C.FH, C.FW), bool)
    for z, letter, spans in option(oid)['frames'][k]['L']:
        if letter == 'T':
            for y, x0, x1 in spans:
                out[y, x0:x1 + 1] = True
    return out


def edge_at(oid, k):
    s = option(oid)['frames'][k]
    ex, ey = EDGE[s['view']]
    return s['at'][0] + ex, s['at'][1] + ey


def show(chars, y0=0, y1=64):
    print('    ' + ''.join(str(x // 10) for x in range(C.FW)))
    print('    ' + ''.join(str(x % 10) for x in range(C.FW)))
    for y in range(y0, y1):
        print('%2d  %s' % (y, ''.join(chars[y])))


# ==================================================================================================================
# FACING S. The square is nearer the camera, below her feet on screen; her frame ends 3 rows under her soles. Nothing
# rises above her chin (the handle never crosses her face): the hoe's lift is low and in front, as its side-on swing's
# is lower than the axe's. Her right is the picture's left.
# ==================================================================================================================
def _s_arms(dy, lx=15, rx=31, lh=7, rh=7):
    """her upper arms beside her torso facing S (the forearms lie in front of her, inside her outline)"""
    return [('top', 'B', rect(lx, 40 + dy, 18 - lx, lh)), ('top', 'B', rect(31, 40 + dy, rx - 28, rh))]


# SA, FRONT AND CENTRE (two hands): the honest front view. Both fists at her belly, the plate on its FACE under a
# handle slanting down from the right of her belly. The plate lifts up her right side to hang under a level handle
# beside her chest, comes down in an arc and lands centred IN FRONT OF HER BOOTS, its edge on the frame's last row. It
# rocks back 2 px and leaves the turned soil in front of it.
ROUND1['SA'] = {'f': 'S', 'line': 'SA  front and centre, two hands', 'place': (0, 14), 'frames': [
    F('FACE', 20, 57, hoe('FACE', 20, 57, (19, 46)), fist(17, 44), _s_arms(0)),
    F('FACE', 18, 53, hoe('FACE', 18, 53, (19, 44)), fist(17, 42), _s_arms(0, lx=14)),
    F('FACE', 13, 46, hoe('FACE', 13, 46, (19, 43)), fist(17, 41), _s_arms(1, lx=13, lh=5)),
    F('FACE', 8, 41, hoe('FACE', 8, 41, (19, 40)), fist(17, 38), _s_arms(1, lx=12, rx=32, lh=4)),
    F('FACE', 14, 49, hoe('FACE', 14, 49, (19, 44)), fist(17, 42), _s_arms(0, lx=14)),
    F('FACE', 19, 58, hoe('FACE', 19, 58, (20, 51)), fist(18, 49), _s_arms(3, lx=14, rx=32, lh=8, rh=8),
      clod(13, 57), clod(31, 56), mark('K', (63, 15, 18), (63, 28, 31))),
    F('FACE', 19, 56, hoe('FACE', 19, 56, (20, 49)), fist(18, 47), _s_arms(2, lx=14, rx=32),
      mark('K', (62, 18, 28)), mark('C', (63, 17, 29)), clod(12, 60), clod(32, 60)),
    F('FACE', 20, 54, hoe('FACE', 20, 54, (19, 46)), fist(17, 44), _s_arms(1)),
]}

# SB, ACROSS HER FRONT (two hands): the locked side-on hoe's own views, staged in front of her. Her left fist holds the
# handle's end at her belly, her right fist further down it; the shallow handle crosses her apron to the plate, hung
# upright under its end, IN FRONT OF AND OUTSIDE her right boot, clear of both boots. The wind-up is the hoe's "7"
# beside her right arm (2 lower, 3 higher, under the tip of her bob); the chop comes down, and the blade is DRAGGED 3 px
# in toward her boot, leaving a trough where it bit.
ROUND1['SB'] = {'f': 'S', 'line': 'SB  across her front, two hands', 'place': (-13, 14), 'frames': [
    F('SIDE_W', 5, 54, hoe('SIDE_W', 5, 54, (25, 49)), fist(23, 47), fist(15, 51), _s_arms(0, lh=9)),
    F('SIDE_W', 4, 50, hoe('SIDE_W', 4, 50, (25, 45)), fist(23, 43), fist(15, 47), _s_arms(0, lx=14)),
    F('SEVEN_W', 1, 42, hoe('SEVEN_W', 1, 42, (20, 55)), fist(19, 53), fist(14, 48), _s_arms(1, lx=14, lh=9)),
    F('SEVEN_W', 0, 38, hoe('SEVEN_W', 0, 38, (20, 52)), fist(19, 50), fist(13, 44), _s_arms(1, lx=14, lh=6)),
    F('SIDE_W', 3, 46, hoe('SIDE_W', 3, 46, (24, 41)), fist(22, 39), fist(14, 43), _s_arms(0, lx=13, lh=5)),
    F('SIDE_W', 5, 55, hoe('SIDE_W', 5, 55, (25, 50)), fist(23, 48), fist(15, 52), _s_arms(3, lx=14, rx=32, lh=9, rh=8),
      clod(1, 55), clod(16, 59), mark('K', (63, 2, 5))),
    F('SIDE_W', 8, 55, hoe('SIDE_W', 8, 55, (28, 50)), fist(26, 48), fist(18, 52), _s_arms(2, lx=14, rx=32, lh=9),
      mark('K', (61, 5, 8), (62, 3, 8), (63, 4, 8)), mark('C', (60, 4, 7), (61, 2, 4), (62, 1, 2), (63, 2, 3)),
      clod(0, 57)),
    F('SIDE_W', 6, 52, hoe('SIDE_W', 6, 52, (26, 47)), fist(24, 45), fist(16, 49), _s_arms(1, lh=9)),
]}

# SC, BESIDE HER, SIDE ON (one hand, her right; her left hangs): the locked side-on hoe, the plate hung upright under
# the end of a shallow handle from her fist at her right hip, standing on the ground out to her right, level with her
# toes. It rises by translation to her shoulder, chops down, and is PULLED 5 px toward her boot: the long drag that
# makes it a hoe. It lands beside her rather than in front of her.
def _sc_left(dy):
    return [('top', 'B', rect(31, 40 + dy, 4, 11))]


ROUND1['SC'] = {'f': 'S', 'line': 'SC  beside her, side on, one hand', 'place': (-19, 14), 'frames': [
    F('SIDE_W', 0, 54, hoe('SIDE_W', 0, 54, (14, 51)), fist(13, 49), _s_arms(0, lx=14, rx=28, lh=10), _sc_left(0)),
    F('SIDE_W', 0, 50, hoe('SIDE_W', 0, 50, (13, 47)), fist(12, 45), _s_arms(0, lx=13, rx=28, lh=7), _sc_left(0)),
    F('SIDE_W', 1, 45, hoe('SIDE_W', 1, 45, (14, 43)), fist(13, 41), _s_arms(1, lx=13, rx=28, lh=4), _sc_left(1)),
    F('SIDE_W', 3, 41, hoe('SIDE_W', 3, 41, (16, 39)), fist(14, 38), _s_arms(1, lx=14, rx=28, lh=3), _sc_left(1)),
    F('SIDE_W', 1, 47, hoe('SIDE_W', 1, 47, (14, 44)), fist(13, 42), _s_arms(0, lx=13, rx=28, lh=5), _sc_left(0)),
    F('SIDE_W', 0, 55, hoe('SIDE_W', 0, 55, (14, 52)), fist(13, 50), _s_arms(3, lx=14, rx=28, lh=9),
      [('top', 'B', rect(32, 43, 4, 11))], clod(11, 58), clod(5, 50)),
    F('SIDE_W', 5, 55, hoe('SIDE_W', 5, 55, (18, 53)), fist(16, 51), _s_arms(2, lx=15, rx=28, lh=10),
      [('top', 'B', rect(32, 42, 4, 11))],
      mark('K', (62, 0, 5), (63, 1, 5)), mark('C', (61, 0, 4)), clod(0, 57)),
    F('SIDE_W', 2, 52, hoe('SIDE_W', 2, 52, (15, 50)), fist(14, 48), _s_arms(1, lx=14, rx=28, lh=9), _sc_left(1)),
]}

# ==================================================================================================================
# FACING N. The square lies beyond her, above her feet on screen and behind her body: everything in front of her is
# drawn UNDER her figure ('back'), so the hoe shows only where it leaves her outline, on her right (the picture's
# right; the frame leaves 10-12 columns there). Up the screen is away from the camera: the locked "7" (the plate hung
# off the top end of a handle rising out of her fist) is the hoe reaching forward and to her right with its blade down
# on the ground ahead, and the locked rest view (the plate hung under the end of a shallow handle) is the blade down
# beside her.
# ==================================================================================================================
def _n_arms(dy, two=True, lh=6, rh=4):
    """her upper arms from behind: the right one down to her fist; the left one forward to the handle (two hands,
    short) or hanging with its fist (one hand)"""
    L = [('back', 'B', rect(31, 41 + dy, 3, rh))]
    if two:
        return L + [('back', 'B', rect(14, 41 + dy, 4, lh))]
    return L + [('back', 'B', rect(14, 41 + dy, 4, 10))]


# NA, NEAR, BESIDE HER RIGHT HIP (two hands): a short low chop. The hoe's "7" rises beside her right shoulder; the
# blade comes down as the rest's own view, the plate hung under a shallow handle from her fist at her waist, and lands
# beside her right knee, 8 px ahead of her feet on the ground; it is drawn 3 px back toward her.
ROUND1['NA'] = {'f': 'N', 'line': 'NA  near, beside her right hip, two hands', 'place': (18, -22), 'frames': [
    F('SIDE_E', 37, 50, hoe('SIDE_E', 37, 50, (34, 49), 'back'), fist(32, 47, 'back'), _n_arms(0, rh=7)),
    F('SIDE_E', 37, 44, hoe('SIDE_E', 37, 44, (34, 43), 'back'), fist(32, 41, 'back'), _n_arms(0, rh=2)),
    F('SEVEN_E', 35, 34, hoe('SEVEN_E', 35, 34, (34, 43), 'back'), fist(32, 43, 'back'), _n_arms(1, rh=2)),
    F('SEVEN_E', 34, 28, hoe('SEVEN_E', 34, 28, (32, 38), 'back'), fist(31, 38, 'back'), _n_arms(1, rh=1, lh=4),
      [('back', 'B', rect(31, 40, 6, 3))]),
    F('SIDE_E', 38, 36, hoe('SIDE_E', 38, 36, (36, 35), 'back'), fist(34, 34, 'back'), _n_arms(0, rh=1),
      [('back', 'B', rect(31, 37, 5, 3))]),
    F('SIDE_E', 38, 44, hoe('SIDE_E', 38, 44, (36, 43), 'back'), fist(34, 41, 'back'), _n_arms(3, rh=1),
      clod(36, 51, 'back'), clod(45, 43, 'back'), mark('K', (53, 40, 46), z='back')),
    F('SIDE_E', 35, 46, hoe('SIDE_E', 35, 46, (33, 45), 'back'), fist(31, 43, 'back'), _n_arms(2, rh=2),
      mark('K', (51, 45, 47), (52, 44, 47), (53, 44, 47), z='back'), mark('C', (50, 45, 47), (54, 44, 46), z='back'),
      clod(34, 55, 'back')),
    F('SIDE_E', 37, 47, hoe('SIDE_E', 37, 47, (34, 46), 'back'), fist(32, 44, 'back'), _n_arms(1, rh=4)),
]}

# NB, FAR, PAST HER RIGHT SHOULDER (one hand, her right; her left hangs): the passed axe's path from behind. The "7" is
# raised over her right shoulder, its handle running in behind her hair, her elbow out and her forearm up beside her
# hair; the chop comes down and out and the blade lands beside her hair on the "7", its handle running down and in under
# the tip of her bob to her fist, 24 px ahead of her feet on the ground; it is drawn 3 px back.
ROUND1['NB'] = {'f': 'N', 'line': 'NB  far, past her right shoulder, one hand', 'place': (18, -22), 'frames': [
    F('SIDE_E', 37, 50, hoe('SIDE_E', 37, 50, (34, 49), 'back'), fist(32, 47, 'back'), _n_arms(0, False, rh=7)),
    F('SIDE_E', 37, 40, hoe('SIDE_E', 37, 40, (34, 39), 'back'), fist(32, 37, 'back'), _n_arms(0, False, rh=1),
      [('back', 'B', rect(31, 38, 5, 3))]),
    F('SEVEN_E', 31, 11, hoe('SEVEN_E', 31, 11, (28, 21), 'back'), _n_arms(1, False, rh=1),
      arm('back', (31, 41), (38, 40), (35, 35))),
    F('SEVEN_E', 30, 6, hoe('SEVEN_E', 30, 6, (26, 17), 'back'), _n_arms(1, False, rh=1),
      arm('back', (31, 41), (39, 39), (35, 33))),
    F('SEVEN_E', 34, 15, hoe('SEVEN_E', 34, 15, (31, 25), 'back'), _n_arms(0, False, rh=1),
      arm('back', (31, 40), (38, 39), (35, 34))),
    F('SEVEN_E', 34, 28, hoe('SEVEN_E', 34, 28, (32, 38), 'back'), fist(31, 38, 'back'),
      [('back', 'B', rect(31, 43, 6, 3) + rect(14, 44, 4, 4) + rect(11, 47, 4, 5))],
      clod(38, 38, 'back'), clod(44, 26, 'back'), mark('K', (37, 41, 46), z='back')),
    F('SEVEN_E', 33, 31, hoe('SEVEN_E', 33, 31, (31, 41), 'back'), fist(30, 41, 'back'),
      [('back', 'B', rect(31, 42, 6, 3) + rect(14, 43, 4, 5) + rect(12, 47, 4, 5))],
      mark('K', (35, 45, 47), (36, 44, 47), (37, 44, 47), z='back'), mark('C', (34, 45, 47), (38, 44, 46), z='back'),
      clod(36, 42, 'back')),
    F('SIDE_E', 37, 42, hoe('SIDE_E', 37, 42, (34, 41), 'back'), fist(32, 39, 'back'), _n_arms(1, False, rh=1),
      [('back', 'B', rect(31, 40, 5, 3))]),
]}

# NC, THE LONG PULL (two hands): a low lift, the "7" set down beside her shoulder, then DRAGGED 9 px back down her right
# side to her hip, leaving a furrow the length of the pull beside her. The pull is the hoe's own motion.
ROUND1['NC'] = {'f': 'N', 'line': 'NC  the long pull down her right side, two hands', 'place': (18, -22), 'frames': [
    F('SIDE_E', 37, 50, hoe('SIDE_E', 37, 50, (34, 49), 'back'), fist(32, 47, 'back'), _n_arms(0, rh=7)),
    F('SIDE_E', 37, 43, hoe('SIDE_E', 37, 43, (34, 42), 'back'), fist(32, 40, 'back'), _n_arms(0, rh=1)),
    F('SEVEN_E', 35, 33, hoe('SEVEN_E', 35, 33, (34, 42), 'back'), fist(32, 42, 'back'), _n_arms(1, rh=2)),
    F('SEVEN_E', 33, 26, hoe('SEVEN_E', 33, 26, (31, 36), 'back'), _n_arms(1, rh=1, lh=4),
      [('back', 'B', rect(31, 39, 7, 3))]),
    F('SEVEN_E', 34, 28, hoe('SEVEN_E', 34, 28, (32, 38), 'back'), fist(31, 38, 'back'), _n_arms(0, rh=1),
      [('back', 'B', rect(31, 39, 6, 3))]),
    F('SEVEN_E', 34, 31, hoe('SEVEN_E', 34, 31, (33, 41), 'back'), fist(31, 41, 'back'), _n_arms(3, rh=1),
      [('back', 'B', rect(31, 43, 6, 3))],
      clod(38, 41, 'back'), clod(44, 29, 'back'), mark('K', (40, 41, 46), z='back')),
    F('SEVEN_E', 33, 40, hoe('SEVEN_E', 33, 40, (31, 49), 'back'), fist(30, 48, 'back'), _n_arms(2, rh=5),
      mark('K', (37, 44, 47), (38, 43, 47), (39, 43, 47), (40, 46, 47), (41, 46, 47), (42, 46, 47), (43, 46, 47),
           (44, 46, 47), z='back'), mark('C', (36, 44, 47), (37, 42, 43), (38, 42, 42), z='back'),
      clod(37, 51, 'back')),
    F('SIDE_E', 37, 47, hoe('SIDE_E', 37, 47, (34, 46), 'back'), fist(32, 44, 'back'), _n_arms(1, rh=4)),
]}


# ==================================================================================================================
# ROUND 2 (after round 1's blind critic: SA 2.0, SB 4.0, SC 3.5; NA 3.5, NB 2.5, NC 3.0; picks SB and NA, neither ready:
# no option landed inside the square at today's spot). OWNER_QUEUE decision 30: NO placement and no step for the hoe;
# everything is drawn and judged where a tap stands her TODAY. Two hands in every option. The handle never crosses her
# face. Two options per facing, under neutral names (the critic's folder names no tool):
#   S1  the critic's own path for SB: the blade hanging at ONE angle throughout (the rest view, never the "7": the "7"
#       read as the hoe flipping its angle and as a hook), a rigid handle so the grip never jumps, the pull going UP the
#       screen toward her, her upper body 2 px to her left on the strike
#   S2  bolder, mine: the same rigid hoe reaching further out, landing 4 px clear of her boot, then a LONG pull up the
#       screen and in beside her knee while she straightens, a trough left the length of the pull; she leans INTO it
#   N1  the critic's own staging for NA: on 4-6 her upper body leans 4 px to her left, feet planted, which opens a
#       pocket between her waist and the square's right edge; her right fist shows at her waist, the "7" rises out of
#       it and its blade lands in columns 34-40, INSIDE the square; the hit comes in toward her spine from the right
#       (no pump), and the pull toward her is NC's longer one, 8 px, inside the square
#   N2  mine: no "7" at all (it read as a hook at her shoulder): the rest view rises beside her and comes down into the
#       same pocket under a short handle from her fist, with a 2 px lean, then is pulled in toward her heel
# Facing S the square starts on row 69 and her frame ends on row 63: the blade lands up to 6 rows short of it, outside
# her right boot, never on or under her feet. The install will throw the engine's soil burst from the square's near
# edge, so the hit and the tilled ground join up: the soil views draw the burst that way (burst_px below).
# What the critic's S path asks and the frame cannot give: its top of the wind-up (the edge at row 44) would run the
# handle, at the blade's one angle, across her jaw; the top here is row 50, where the upper fist is under her chin.
# ==================================================================================================================
def _lean(dx, rise=0):
    """torso bands for an upper body leaning dx px (the shoulders and head by dx, the ribs by half, the hips still)"""
    top = (0, 5, dx, rise) if rise else (0, 5, dx)
    return [top, (5, 9, dx // 2 if dx > 0 else -((-dx) // 2)), (9, 12, 0)]


def _s2(x, y, dy, sh=0, body=None, bk=None, extra=(), grip=(9, 15)):
    """a facing S frame of round 2: the rest view at (x, y) and its handle on up and right at the blade's own angle (2
    columns a row) through her right fist to her left fist at its end. grip: how many columns along the handle each
    fist sits (on the ground 9 and 15, so 12 px of handle show ahead of her right fist; on the lift the handle swings
    toward the camera and shortens, the fists closing to 5 and 10 at the top, where the upper fist is under her chin);
    her upper arms beside her torso, shifted with her shoulders (sh)"""
    sx, sy = x + SOCKET['SIDE_W'][0], y + SOCKET['SIDE_W'][1]
    gr, gl = grip
    L = hoe('SIDE_W', x, y, (sx + gl + 1, sy - (gl + 1) // 2))
    L += [('top', 'B', rect(sx + gr - 1, sy - gr // 2 - 2, 4, 3)), ('top', 'B', rect(sx + gl - 1, sy - gl // 2 - 2, 4, 3))]
    L += [('top', 'B', rect(14 + sh, 40 + dy, 4, max(3, sy - 2 - (40 + dy)))),
          ('top', 'B', rect(31 + sh, 40 + dy, 3, 7))]
    for part in extra:
        L += part
    sp = {'L': L, 'view': 'SIDE_W', 'at': (x, y)}
    if body:
        sp['body'] = body
    if bk:
        sp['bk'] = bk
    return sp


ROUND2['S1'] = {'f': 'S', 'line': 'S1', 'frames': [
    _s2(9, 54, 0),
    _s2(7, 49, 0, grip=(8, 13)),
    _s2(5, 45, 1, grip=(6, 11)),
    _s2(4, 42, 1, grip=(5, 10)),
    _s2(7, 46, 0, sh=1, body={'torso': _lean(1)}, grip=(7, 12)),
    _s2(9, 55, 3, sh=2, body={'torso': _lean(2, -1)},
        extra=(clod(6, 57), clod(2, 60), mark('K', (63, 6, 9)))),
    _s2(9, 52, 2, sh=2, body={'torso': _lean(2, -1)},
        extra=(mark('K', (61, 10, 15), (62, 10, 16), (63, 10, 16)), mark('C', (61, 8, 9), (62, 7, 9), (63, 8, 9)),
               clod(4, 61))),
    _s2(8, 51, 1),
]}

ROUND2['S2'] = {'f': 'S', 'line': 'S2', 'frames': [
    _s2(9, 54, 0),
    _s2(6, 48, 0, grip=(8, 13)),
    _s2(4, 46, 1, grip=(7, 12)),
    _s2(2, 42, 1, sh=1, body={'torso': _lean(1)}, grip=(5, 10)),
    _s2(2, 48, 0, sh=-1, body={'torso': _lean(-1)}, grip=(8, 14)),
    _s2(5, 55, 3, sh=-2, body={'torso': _lean(-2, -1)},
        extra=(clod(2, 56), clod(14, 60), mark('K', (63, 2, 5)))),
    _s2(8, 48, 1, bk=('THRUST_AXE_S', 7),
        extra=(mark('K', (57, 10, 13), (58, 9, 13), (59, 8, 12), (60, 7, 11), (61, 6, 10), (62, 6, 9), (63, 6, 9)),
               mark('C', (58, 7, 8), (59, 6, 7), (60, 5, 6), (61, 4, 5), (62, 4, 5), (63, 4, 5)),
               clod(1, 59), clod(13, 61))),
    _s2(9, 51, 1),
]}


def _n2(view, x, y, dy, sh=0, body=None, extra=(), right=None):
    """a facing N frame of round 2 (the hoe under her figure): a locked view at (x, y) and its handle on into her right
    fist, at the blade's own angle (the "7": 3 px down and left; the rest view: 8 columns up and left); her right upper
    arm down to the fist and her left forward to the handle, shifted with her shoulders (sh)"""
    sx, sy = x + SOCKET[view][0], y + SOCKET[view][1]
    if view == 'SEVEN_E':
        L = hoe(view, x, y, (sx - 3, sy + 3), 'back') + [('back', 'B', rect(sx - 4, sy + 2, 4, 3))]
        fy = sy + 2
    else:
        L = hoe(view, x, y, (sx - 8, sy - 4), 'back') + [('back', 'B', rect(sx - 10, sy - 5, 4, 3))]
        fy = sy - 5
    L += [('back', 'B', rect(31 + sh, 41 + dy, 3, right if right is not None else max(1, min(8, fy - (41 + dy))))),
          ('back', 'B', rect(14 + sh, 41 + dy, 4, 6))]
    for part in extra:
        L += part
    sp = {'L': L, 'view': view, 'at': (x, y)}
    if body:
        sp['body'] = body
    return sp


ROUND2['N1'] = {'f': 'N', 'line': 'N1', 'frames': [
    _n2('SIDE_E', 37, 50, 0, right=7),
    _n2('SIDE_E', 37, 43, 0, right=2),
    _n2('SEVEN_E', 34, 28, 1),
    _n2('SEVEN_E', 33, 19, 1, extra=([('back', 'B', rect(31, 39, 6, 3))],)),
    _n2('SEVEN_E', 32, 26, 0, sh=-3, body={'torso': _lean(-3)}, extra=([('back', 'B', rect(28, 38, 6, 3))],)),
    _n2('SEVEN_E', 28, 34, 3, sh=-4, body={'torso': _lean(-4, -1)},
        extra=(clod(41, 38, 'back'), clod(33, 45, 'back'), mark('K', (43, 34, 39), z='back'))),
    _n2('SEVEN_E', 26, 42, 2, sh=-4, body={'torso': _lean(-4, -1)},
        extra=(mark('K', (43, 37, 39), (44, 37, 39), (45, 38, 39), (46, 39, 39), z='back'),
               mark('C', (42, 37, 39), (43, 35, 36), (44, 35, 36), z='back'), clod(40, 48, 'back'))),
    _n2('SIDE_E', 34, 49, 1, sh=-1, body={'torso': _lean(-1)}, right=4),
]}

ROUND2['N2'] = {'f': 'N', 'line': 'N2', 'frames': [
    _n2('SIDE_E', 37, 50, 0, right=7),
    _n2('SIDE_E', 37, 43, 0, right=2),
    _n2('SIDE_E', 37, 37, 1, right=1, extra=([('back', 'B', rect(31, 39, 5, 3))],)),
    _n2('SIDE_E', 38, 32, 1, right=1, extra=([('back', 'B', rect(31, 38, 6, 3))],)),
    _n2('SIDE_E', 35, 35, 0, sh=-1, body={'torso': _lean(-1)}, right=1, extra=([('back', 'B', rect(30, 38, 6, 3))],)),
    _n2('SIDE_E', 31, 37, 3, sh=-2, body={'torso': _lean(-2, -1)}, right=1,
        extra=([('back', 'B', rect(29, 43, 5, 3))], clod(41, 42, 'back'), clod(30, 47, 'back'),
               mark('K', (46, 33, 38), z='back'))),
    _n2('SIDE_E', 29, 42, 2, sh=-2, body={'torso': _lean(-2, -1)}, right=3,
        extra=(mark('K', (45, 36, 39), (46, 37, 39), (47, 38, 39), z='back'),
               mark('C', (44, 36, 39), (45, 34, 35), z='back'), clod(40, 49, 'back'))),
    _n2('SIDE_E', 35, 46, 1, right=4),
]}


# ==================================================================================================================
# THE SHOT: her frame on the farm's own ground, with the square she tills where the game puts it
# ==================================================================================================================
PAD = 16                            # columns of ground either side of her frame
SHOT_W = C.FW + 2 * PAD             # 80
SHOT_ROWS = {'S': (0, 104), 'N': (-8, 72)}      # the rows shown (from her frame's top row): S 40 under it, N 8 over it
TODAY = {'S': (0, 25), 'N': (0, -25)}           # the square's middle from her anchor at the tap's stand (tapact.js)
TILE_IJ = (4, 1)                    # a square of the patch Grandpa kept clear (world.js FSTART), FIELD.x0 = -5
TEX_DIRT = os.path.join(ROOT, 'spr', 'lpc', 'obj', 'tex_dirt.png')
_TEX = {}


def _i32(v):
    v &= 0xffffffff
    return v - (1 << 32) if v & 0x80000000 else v


def soil_hash(x, z):
    """src/world.js hash(x, z), exactly (as judge.py ports it; Math.imul is a 32-bit multiply)"""
    h = _i32(((int(x) * 374761393 + int(z) * 668265263) & 0xffffffff) * 1274126177)
    h = _i32(h ^ ((h & 0xffffffff) >> 13))
    h = _i32((h & 0xffffffff) * 1103515245)
    return ((h & 0xffffffff) & 0xffff) / 65535


def tilled_square(i, j):
    """src/main.js soilTile(i, j) for a dry square with NO tilled neighbour (the first square she tills): 32x32 RGBA,
    ragged at its edges, the bank's shade along its top, a lighter crumb rim along its bottom, four loose clods"""
    base, dark, light = (112, 74, 46), (84, 54, 32), (140, 98, 62)
    D = np.zeros((32, 32, 4), np.uint8)
    for y in range(32):
        for x in range(32):
            wx, wy = i * 32 + x, j * 32 + y
            e = int(soil_hash(wx, wy * 3) * 3)
            if y < e or y > 31 - e or x < e or x > 31 - e:
                continue
            n = soil_hash(wx >> 1, wy >> 1)
            col = light if n > .82 else dark if n < .18 else base
            fy = (wy + ((wx >> 3) & 1)) % 11
            if fy == 0:
                col = dark
            elif fy == 1:
                col = tuple(c * .92 for c in col)
            elif fy == 2:
                col = light
            if y < e + 4:
                col = tuple(c * (.62 + .09 * (y - e)) for c in col)
            if x < e + 2:
                col = tuple(c * .82 for c in col)
            if y > 31 - e - 2:
                col = (min(255, col[0] * 1.12 + 8), min(255, col[1] * 1.1 + 6), min(255, col[2] * 1.08 + 4))
            D[y, x] = [int(np.floor(c + .5)) for c in col] + [255]
    for k2 in range(4):
        h = soil_hash(i * 13 + k2, j * 7 + k2 * 3)
        cx, cy = 3 + int((h * 97) % 26), 4 + int((h * 61) % 23)
        D[cy, cx:cx + 2] = light + (255,)
        D[cy + 1, cx:cx + 2] = dark + (255,)
    return D


def tile_xy(f, place):
    """the square's top left corner in the shot (x from the shot's left, y from her frame's top row)"""
    return PAD + 24 + place[0] - 16, 60 + place[1] - 16


def soil_shot(oid, k, place, tilled=None):
    """frame k on the farm's ground as the game draws it: the dirt, the square (tilled from the hit on), the game's pale
    marker on the square she faces, then her flat figure, the hoe and the ground mark. RGB"""
    f = option(oid)['f']
    if 'd' not in _TEX:
        _TEX['d'] = np.array(Image.open(TEX_DIRT).convert('RGB'))
        _TEX['t'] = tilled_square(*TILE_IJ)
    y0, y1 = SHOT_ROWS[f]
    tx, ty = tile_xy(f, place)
    wx0, wy0 = (TILE_IJ[0] - 5) * 32 - tx, TILE_IJ[1] * 32 - ty           # the world's pixel at the shot's (0, 0)
    ys = (np.arange(y0, y1) + wy0) % 192
    xs = (np.arange(SHOT_W) + wx0) % 192
    out = _TEX['d'][ys][:, xs].astype(np.float64)
    if tilled if tilled is not None else k >= FIRE:
        t = _TEX['t']
        for y in range(32):
            for x in range(32):
                if t[y, x, 3] and y0 <= ty + y < y1 and 0 <= tx + x < SHOT_W:
                    out[ty + y - y0, tx + x] = t[y, x, :3]

    def stroke(x, y, w, h, rgb, a):
        for yy in range(y, y + h + 1):
            for xx in range(x, x + w + 1):
                if (yy in (y, y + h) or xx in (x, x + w)) and y0 <= yy < y1 and 0 <= xx < SHOT_W:
                    out[yy - y0, xx] = out[yy - y0, xx] * (1 - a) + np.array(rgb) * a
    stroke(tx + 1, ty + 1, 29, 29, (0, 0, 0), .35)            # main.js hlTile: strokeRect(X+1.5, Y+1.5, 29, 29)
    stroke(tx, ty, 31, 31, (255, 240, 200), .75)              #                 strokeRect(X+.5, Y+.5, 31, 31)
    out = np.floor(out + .5).astype(np.uint8)
    ch = frame(oid, k)
    for y in range(max(0, y0), min(C.FH, y1)):
        for x in range(C.FW):
            if ch[y, x] != '.':
                out[y - y0, PAD + x] = C.hexrgb(TONE[ch[y, x]])
    if oid in ROUND2 and k >= FIRE:
        out = out.astype(np.float64)
        for x, y, a in burst_px(oid, k):
            for yy in (y, y + 1):
                for xx in (PAD + x, PAD + x + 1):
                    if y0 <= yy < y1 and 0 <= xx < SHOT_W:
                        out[yy - y0, xx] = out[yy - y0, xx] * (1 - a) + np.array(BURST_RGB) * a
        out = np.floor(out + .5).astype(np.uint8)
    return out


BURST_RGB = (106, 74, 48)           # game.js doTill: burst(t.x, t.z, 14, '#6a4a30', 1.6, .6, 2), 2 px crumbs
BURST_T = {5: .07, 6: .18, 7: .27}  # seconds after the till fires, at the middle of frames 5, 6 and 7 (a 0.72 s swing)


def burst_origin(oid):
    """where round 2 throws the engine's soil burst from (frame px): the square's NEAR edge, at the blade's column (the
    coordinator's ruling: the install moves the burst there from the square's middle, so the hit and the tilled ground
    join up). Facing S that is the square's top row, in front of the blade; facing N its bottom row, where the pull ends"""
    f = option(oid)['f']
    ex, ey = edge_at(oid, 5)
    ex = min(max(ex, 24 - 16), 24 + 15)
    return (ex, 60 + TODAY['S'][1] - 16) if f == 'S' else (ex, 60 + TODAY['N'][1] + 15)


def burst_px(oid, k):
    """engine.js burst and partsUpdate, as partsDraw shows them at frame k's middle: 14 crumbs flung from one point, each
    (x, y, alpha) in frame px. The game draws its numbers with Math.random; here each crumb takes fixed ones from the
    world's own hash, so a picture rebuilds the same"""
    ox, oy = burst_origin(oid)
    t = BURST_T[k]
    out = []
    for i in range(14):
        r = [soil_hash(i * 7 + j, 31 + j * 5) for j in range(4)]
        a = r[0] * 2 * np.pi
        sp = 1.6 * (.3 + r[1] * .7)
        vy = 2 * (1 + r[2])
        life = .6 * (.6 + r[3] * .6)
        if t > life:
            continue
        x = ox + np.cos(a) * sp * t * 32
        z = oy + np.sin(a) * sp * .6 * t * 32
        h = max(0.0, vy * t - 2 * t * t) * 32
        out.append((int(np.floor(x + .5)), int(np.floor(z - h + .5)), 1 - t / life))
    return out


def flat_rgb(chars):
    """a flat frame on the plain light ground, 48x64 RGB"""
    out = np.zeros((C.FH, C.FW, 3), np.uint8)
    out[:] = C.hexrgb(GROUND)
    for letter, hexc in TONE.items():
        out[chars == letter] = C.hexrgb(hexc)
    return out


SHEET_BG = (150, 146, 140)
INK = (20, 18, 24)


def row_sheet(rows, labels, scale, gap=2):
    """rows of RGB pictures (one size a row), a label over each row"""
    lab = 12 if scale >= 2 else 10
    W = 6 + max(sum(a.shape[1] * scale + gap * scale for a in r) for r in rows)
    W = max(W, 6 + max(len(t) for t in labels) * 6)
    Hh = 4 + sum(r[0].shape[0] * scale + gap * scale + lab for r in rows)
    out = Image.new('RGB', (W, Hh), SHEET_BG)
    d = ImageDraw.Draw(out)
    y = 4
    for r, t in zip(rows, labels):
        d.text((6, y - 1), t, fill=INK)
        y += lab
        x = 6
        for a in r:
            out.paste(Image.fromarray(a, 'RGB').resize((a.shape[1] * scale, a.shape[0] * scale), Image.NEAREST), (x, y))
            x += a.shape[1] * scale + gap * scale
        y += r[0].shape[0] * scale + gap * scale
    return out


def save_gif(frames, path, scale):
    ims = [Image.fromarray(a, 'RGB').resize((a.shape[1] * scale, a.shape[0] * scale), Image.NEAREST) for a in frames]
    ims[0].save(path, save_all=True, append_images=ims[1:], duration=DURS, loop=0, disposal=2)


def path_picture(oid, scale=6):
    """the tool-path picture: her frame 5 body pale, the hoe of every frame laid over it (a frame's hoe darker the
    later it comes, frame 5's the darkest), the middle of the blade's edge joined 0-1-...-7 by a line and numbered, and
    the square's outline at TODAY's spot (thin) and at the option's PLACED spot (dashed). On the plain light ground"""
    o = option(oid)
    f = o['f']
    y0, y1 = SHOT_ROWS[f]
    a = np.zeros((y1 - y0, SHOT_W, 3), np.float64)
    a[:] = C.hexrgb(GROUND)
    pale = np.array((184, 178, 172.0))
    b = frame(oid, 5)
    for y in range(max(0, y0), min(C.FH, y1)):
        for x in range(C.FW):
            if b[y, x] == 'B':
                a[y - y0, PAD + x] = pale
    tone = np.array(C.hexrgb(TONE['T']), np.float64)
    for k in (0, 1, 2, 3, 4, 7, 6, 5):
        m = tool_only(oid, k)
        al = 1.0 if k == 5 else .4
        for y, x in zip(*np.nonzero(m)):
            if y0 <= y < y1:
                a[y - y0, PAD + x] = a[y - y0, PAD + x] * (1 - al) + tone * al
    im = Image.fromarray(np.floor(a + .5).astype(np.uint8), 'RGB').resize((SHOT_W * scale, (y1 - y0) * scale),
                                                                          Image.NEAREST)
    d = ImageDraw.Draw(im)

    def box(place, dash):
        tx, ty = tile_xy(f, place)
        X0, Y0, X1, Y1 = tx * scale, (ty - y0) * scale, (tx + 32) * scale - 1, (ty + 32 - y0) * scale - 1
        if not dash:
            d.rectangle((X0, Y0, X1, Y1), outline=(110, 104, 98))
            return
        for s in range(0, 32 * scale, 8):
            for (p, q) in (((X0 + s, Y0), (X0 + s + 3, Y0)), ((X0 + s, Y1), (X0 + s + 3, Y1)),
                           ((X0, Y0 + s), (X0, Y0 + s + 3)), ((X1, Y0 + s), (X1, Y0 + s + 3))):
                d.line((p, q), fill=(60, 40, 30), width=2)
    box(TODAY[f], False)
    if 'place' in o:
        box(o['place'], True)
    pts = [((PAD + x) * scale + scale // 2, (y - y0) * scale + scale // 2) for x, y in (edge_at(oid, k) for k in ALL)]
    d.line(pts + [pts[0]], fill=(176, 40, 40), width=1)
    for k, (x, y) in enumerate(pts):
        d.rectangle((x - 2, y - 2, x + 2, y + 2), fill=(176, 40, 40))
        d.text((x + 6, y - 5) if k % 2 else (x - 11, y - 5), str(k), fill=(120, 20, 20))
    return im


def review(out):
    """round 1's critic folder. Per option: its flat strip (frames 0-7 on the plain light ground, her 48x64 frame) at 1x
    and 4x; its soil strip and its swing at the game's timing on the farm's ground with the square where the game puts
    it TODAY, and again with the square where the option would have the game stand her (PLACED), at 1x and 4x; and its
    tool-path picture at 6x. Per facing: every option's flat strip on one sheet, and every soil strip on one sheet"""
    os.makedirs(out, exist_ok=True)
    for f in 'SN':
        flats, soils, flabels, slabels = [], [], [], []
        for oid in sorted(o for o in ROUND1 if ROUND1[o]['f'] == f):
            o = ROUND1[oid]
            r = [flat_rgb(frame(oid, k)) for k in ALL]
            flats.append(r)
            flabels.append('%s    frames 0-7' % o['line'])
            for sc in (1, 4):
                row_sheet([r], [flabels[-1]], sc).save(os.path.join(out, 'option_%s_strip_%dx.png' % (oid, sc)))
            for tag, place, txt in (('today', TODAY[f], 'the square where a tap stands her TODAY'),
                                    ('placed', o['place'], 'the square where this option would stand her (PLACED)')):
                s = [soil_shot(oid, k, place) for k in ALL]
                soils.append(s)
                slabels.append('%s    %s' % (oid, txt))
                for sc in (1, 4):
                    row_sheet([s], [slabels[-1]], sc).save(os.path.join(out, 'option_%s_soil_%s_%dx.png' % (oid, tag, sc)))
                    save_gif(s, os.path.join(out, 'option_%s_gametiming_%s_%dx.gif' % (oid, tag, sc)), sc)
            path_picture(oid).save(os.path.join(out, 'option_%s_path_6x.png' % oid))
        for sc in (1, 4):
            row_sheet(flats, flabels, sc).save(os.path.join(out, 'facing_%s_strips_%dx.png' % (f, sc)))
            row_sheet(soils, slabels, sc).save(os.path.join(out, 'facing_%s_soil_%dx.png' % (f, sc)))


# ---- the written note per option (for the coordinator; not in the critic's folder) ----------------------------------
NOTES = {
    'SA': ('PATH: the plate, on its face, lifts from the ground in front of her boots up her right side to hang beside '
           'her chest (16 px up, 12 px out), and comes back down the same arc. LANDS centred in front of her boots, its '
           'edge on row 63, its upper rows over her toes. ENGINE: nothing new in the art\'s reach; to land ON the square '
           'she must stand with its near edge at her heels (its middle 14 px under her feet: the walk-in the axe has, a '
           'new spot); at TODAY\'s spot the square starts 6 rows past the blade. The hoe is all front part (drawn over '
           'her); the ground mark belongs in the front part on 5-6 (SH_OWNHIT is already set for the hoe).'),
    'SB': ('PATH: the locked side-on views. The plate lifts out from in front of her right boot to the "7" beside her '
           'right arm (16 px up, 6 px out), chops back down and is dragged 3 px in toward her boot. LANDS in front of '
           'and outside her right boot, 4 px clear of it, its edge on row 63. ENGINE: the walk-in to a spot with the '
           'square\'s near edge at her heels and its middle 13 px to her right (so she tills the square at her front '
           'right, standing on its corner); without it the blade lands 6 rows short and half off the square\'s left '
           'side. The handle crosses her apron: a front part over her body, her two fists over the handle.'),
    'SC': ('PATH: the locked rest view rises by translation from the ground at her right to her shoulder (13 px), '
           'chops down and is pulled 5 px toward her boot. LANDS beside her, 16-23 px to her right, its edge on row 63: '
           'level with her toes, not in front of them. ENGINE: the walk-in to a spot with the square\'s near edge at '
           'her heels and its middle 19 px to her right; at TODAY\'s spot the blade is off the square altogether (left '
           'of it and 6 rows short). One arm: her left hangs, as in the passed axe facing S.'),
    'NA': ('PATH: the rest view lifts beside her right boot, turns to the "7" beside her shoulder (2-3), and comes '
           'down as the rest view to land beside her right knee; drawn 3 px back. LANDS 8 px ahead of her feet and 19 px '
           'to her right, wholly in view. ENGINE: at TODAY\'s spot it lands just past the square\'s right edge (none '
           'of the plate on it); with the axe\'s kind of side offset (she stands 18 px west of the square\'s middle '
           'line, its middle 22 px ahead) the whole plate is on it. The hoe is all back part (drawn under her).'),
    'NB': ('PATH: the passed axe\'s path from behind: the "7" raised over her right shoulder, its handle in behind her '
           'hair, out on 4 and down on 5 to land beside her hair; drawn 3 px back. LANDS 24 px ahead of her feet and 20 px '
           'to her right; 22 of the plate\'s 25 px show (her hair covers the handle\'s lower end and her fist). '
           'ENGINE: the same side offset (18 px west, 22 px ahead); at TODAY\'s spot a fifth of the plate is on the '
           'square\'s right edge. All back part.'),
    'NC': ('PATH: a low lift of the "7" beside her shoulder, set down there, then dragged 9 px down her right side to '
           'her hip, a furrow left the length of the pull. LANDS 21 px ahead of her feet, ends 12 px ahead. ENGINE: the '
           'same side offset; the furrow is 8 rows long on frame 6 only, so the square\'s own repaint has to carry it '
           'after that. All back part.'),
}


NOTES2 = {
    'S1': ('The critic\'s path for round 1\'s SB. PATH: the rest view at one angle in every frame; the blade lifts from '
           'beside her right boot up and out to her right hip (13 px up, 5 px out), comes down and in, and is pulled 3 px '
           'UP the screen toward her. LANDS outside her right boot, 1 px clear of it, its edge on row 63, 5 rows of '
           'ground short of the square; no px on her figure. Her upper body 2 px to her left on 4-6. ENGINE: no '
           'placement; the soil burst from the square\'s near edge; the hoe all front part, the ground mark in it.'),
    'S2': ('Mine, bolder. PATH: the same rigid hoe reaches further out (the top 7 px out from the rest), lands 4 px '
           'clear of her boot and is pulled 7 px up the screen and 3 px in, to beside her knee, while she straightens; a '
           'trough the length of the pull. She leans 2 px INTO the strike. LANDS 5 rows short of the square, 4 px left '
           'of S1\'s landing. ENGINE: as S1; the trough is drawn on frame 6 only.'),
    'N1': ('The critic\'s staging for round 1\'s NA, with NC\'s longer pull. PATH: the rest view lifts, the "7" beside '
           'her shoulder (2) and beside her hair (3), then IN toward her spine: 4 with her upper body 3 px to her left, 5 '
           'with it 4 px left and the blade down in the pocket beside her waist, 6 pulled 8 px toward her. LANDS in '
           'columns 34-40 on 5 and 32-38 on 6, inside the square (columns 8-39, rows 19-50) but for its last column on '
           '5. ENGINE: no placement; the hoe all back part; the burst from the square\'s near edge.'),
    'N2': ('Mine. PATH: the rest view in every frame (no "7": it read as a hook at her shoulder), risen beside her to '
           'shoulder height and brought down and in to the same pocket with a 2 px lean, then pulled in toward her heel. '
           'LANDS in columns 33-39 on 5 and 31-37 on 6, wholly inside the square. Less of a lean than N1, a shorter '
           'handle showing on the hit. ENGINE: as N1.'),
}


def notes():
    for oid in sorted(ROUND1):
        print('%s\n  %s\n' % (ROUND1[oid]['line'], NOTES[oid]))
    for oid in sorted(ROUND2):
        print('round 2, %s\n  %s\n' % (oid, NOTES2[oid]))


def check2():
    """round 2: every frame drawn, in the frame, in its letters, changing; the views used (one blade angle); how far
    her right fist moves frame to frame (the grip never jumping); no hoe pixel over her face facing S; and on the hit
    and the pull (5, 6), at TODAY's spot: the plate's px over her figure (facing S: none, never on her feet), the rows
    of ground between the blade and the square facing S, and how much of the plate lies inside the square and shows
    facing N"""
    bad = 0
    for oid in sorted(ROUND2):
        o = ROUND2[oid]
        f = o['f']
        fr = [frame(oid, k) for k in ALL]
        print('%s (%s): views %s' % (oid, f, ' '.join(sp['view'] for sp in o['frames'])))
        fists = []
        for k in ALL:
            b = [sp for z, l, sp in o['frames'][k]['L'] if l == 'B'][0]
            fists.append((b[0][1], b[0][0]))
        for k in ALL:
            letters = set(''.join(''.join(r) for r in fr[k])) - set('.')
            ch = int((fr[k] != fr[k - 1]).sum())
            (ex, ey), (px, py) = edge_at(oid, k), edge_at(oid, k - 1)
            fm = float(np.hypot(fists[k][0] - fists[k - 1][0], fists[k][1] - fists[k - 1][1]))
            print('  %d: %3d px change, the edge at (%2d, %2d) moves %4.1f, her right fist moves %4.1f'
                  % (k, ch, ex, ey, float(np.hypot(ex - px, ey - py)), fm))
            if not letters <= set('BTKCD') or ch < 40 or fm > 9.5:
                print('     FAULT: letters %s, a hold or a jumping grip' % sorted(letters)); bad += 1
            if f == 'S':
                sp = o['frames'][k]
                tab, kk = sp.get('bk', BODY[f][k])
                st = dict(getattr(G, tab)[kk])
                st.update(sp.get('body') or {})
                kind, hdx, hdy = sample.b3a_head(G, f, st)       # her head's place on this frame
                top = [sp2 for z, l, sp2 in o['frames'][k]['L'] if l in 'TB' and z == 'top']
                face = sum(1 for spans in top[:3] for y, x0, x1 in spans for x in range(x0, x1 + 1)
                           if y <= 36 + hdy and 15 + hdx <= x <= 33 + hdx)
                if face:
                    print('     FAULT: %d px of the hoe or her fists over her face (rows to %d)' % (face, 36 + hdy))
                    bad += 1
        tx, ty = 24 + TODAY[f][0] - 16, 60 + TODAY[f][1] - 16
        for k in (5, 6):
            sp = o['frames'][k]
            rows = VIEWS[sp['view']]
            plate = [(sp['at'][0] + i, sp['at'][1] + j) for j, r in enumerate(rows) for i, c in enumerate(r)
                     if c == 'T' and j >= 4 and (sp['view'] != 'SEVEN_E' or i >= 6)]
            base = body(f, *sp.get('bk', BODY[f][k]), sp.get('body'))
            on_her = sum(1 for x, y in plate if base[y, x] == 'B')
            inside = sum(1 for x, y in plate if tx <= x < tx + 32 and ty <= y < ty + 32)
            seen = sum(1 for x, y in plate if fr[k][y, x] == 'T')
            ey = edge_at(oid, k)[1]
            if f == 'S':
                print('  %d: the plate (%d px) columns %d-%d, %d px over her figure, %d rows of ground to the square'
                      % (k, len(plate), min(x for x, y in plate), max(x for x, y in plate), on_her, ty - ey - 1))
                if on_her or ty - ey - 1 > 6 and k == 5:
                    print('     FAULT: on her figure, or more than 6 rows short'); bad += 1
            else:
                print('  %d: the plate (%d px) columns %d-%d, rows %d-%d: %d px inside the square, %d seen'
                      % (k, len(plate), min(x for x, y in plate), max(x for x, y in plate), min(y for x, y in plate),
                         max(y for x, y in plate), inside, seen))
                if inside < len(plate) - 5 or seen < len(plate) - 6:
                    print('     FAULT: off the square, or hidden'); bad += 1
    return bad


WORDS = ('ready', 'lift', 'wind-up', 'top', 'strike', 'chop', 'drag', 'recover')


def contact_sheet(oid, scale=4):
    """round 2: an option's 8 frames as stills that show the motion without a GIF. Top row: the flat frames on the plain
    ground, each with a red tick from where the middle of the blade's edge was on the frame before to where it is now.
    Bottom row: the same frames on the farm's ground at today's spot. Over each column its frame number, its name and
    how long the game shows it"""
    f = option(oid)['f']
    y0, y1 = SHOT_ROWS[f]
    gap, lab = 2 * scale, 14
    cw = SHOT_W * scale
    H1, H2 = C.FH * scale, (y1 - y0) * scale
    out = Image.new('RGB', (6 + 8 * (cw + gap), 4 + lab + H1 + gap + H2 + gap), SHEET_BG)
    d = ImageDraw.Draw(out)
    for k in ALL:
        x = 6 + k * (cw + gap)
        d.text((x, 3), '%d  %s  %d ms' % (k, WORDS[k], DURS[k]), fill=INK)
        fl = np.zeros((C.FH, SHOT_W, 3), np.uint8)
        fl[:] = C.hexrgb(GROUND)
        fl[:, PAD:PAD + C.FW] = flat_rgb(frame(oid, k))
        out.paste(Image.fromarray(fl, 'RGB').resize((cw, H1), Image.NEAREST), (x, 4 + lab))
        (ax, ay), (bx, by) = edge_at(oid, k - 1), edge_at(oid, k)
        P = lambda px, py: (x + (PAD + px) * scale + scale // 2, 4 + lab + py * scale + scale // 2)
        d.line((P(ax, ay), P(bx, by)), fill=(176, 40, 40), width=2)
        qx, qy = P(bx, by)
        d.rectangle((qx - 3, qy - 3, qx + 3, qy + 3), fill=(176, 40, 40))
        so = soil_shot(oid, k, TODAY[f])
        out.paste(Image.fromarray(so, 'RGB').resize((cw, H2), Image.NEAREST), (x, 4 + lab + H1 + gap))
    return out


def review2(out):
    """round 2's critic folder (neutral names: no tool is named in a file). Everything at today's spot; no placed views.
    Per option: its flat strip at 1x and 4x, its soil strip at 1x and 4x, its contact sheet at 4x (the stills that show
    the motion), its tool-path picture at 6x, and the swing at the game's timing as GIFs at 1x and 4x. Per facing: both
    options' flat strips on one sheet and both soil strips on one sheet, at 1x and 4x"""
    os.makedirs(out, exist_ok=True)
    for f in 'SN':
        flats, soils, labels = [], [], []
        for oid in sorted(o for o in ROUND2 if ROUND2[o]['f'] == f):
            r = [flat_rgb(frame(oid, k)) for k in ALL]
            sl = [soil_shot(oid, k, TODAY[f]) for k in ALL]
            flats.append(r)
            soils.append(sl)
            labels.append('%s    frames 0-7' % oid)
            for sc in (1, 4):
                row_sheet([r], [labels[-1]], sc).save(os.path.join(out, '%s_strip_%dx.png' % (oid, sc)))
                row_sheet([sl], [labels[-1]], sc).save(os.path.join(out, '%s_soil_%dx.png' % (oid, sc)))
                save_gif(sl, os.path.join(out, '%s_gametiming_%dx.gif' % (oid, sc)), sc)
            contact_sheet(oid).save(os.path.join(out, '%s_contact_4x.png' % oid))
            path_picture(oid).save(os.path.join(out, '%s_path_6x.png' % oid))
        for sc in (1, 4):
            row_sheet(flats, labels, sc).save(os.path.join(out, 'facing_%s_strips_%dx.png' % (f, sc)))
            row_sheet(soils, labels, sc).save(os.path.join(out, 'facing_%s_soil_%dx.png' % (f, sc)))


ROUNDS = ((1, review, 'her_hoe_concepts_r1'), (2, review2, 'concept_e2'))


def verify(judge):
    """rebuild every round's critic folder into a scratch folder and compare it byte for byte with judge/<folder>
    (round 1 her_hoe_concepts_r1, round 2 concept_e2; brief.txt is written by hand and left out)"""
    import tempfile, filecmp
    bad = 0
    for n, fn, folder in ROUNDS:
        have = os.path.join(judge, folder)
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


def check():
    """every option: 8 frames drawn, in the frame, in B, T, K, C, D only; the drawings are the locked hoe's own
    footprints; every frame changes from the one before; the hoe one size in every frame it is whole; the blade's path;
    the landing against the square TODAY and PLACED"""
    bad = 0
    foot = {'SIDE_E': 45, 'SIDE_W': 45, 'SEVEN_E': 52, 'SEVEN_W': 52, 'FACE': 43}
    for v, rows in VIEWS.items():
        n = sum(r.count('T') for r in rows)
        w = max(len(r) for r in rows)
        print('view %-8s %2d x %2d, %d px flat' % (v, w, len(rows), n))
        if n != foot[v]:
            print('  DIFFERENT: the locked drawing has changed (was %d px)' % foot[v]); bad += 1
    if [r for r in FACE] != ['...TT....', '.TTTTTTT.', '.TTTTTTT.', 'TTTTTTTTT', 'TTTTTTTTT', 'TTTTTTTTT']:
        print('FACE is not the parked plate on its face'); bad += 1
    for oid in sorted(ROUND1):
        o = ROUND1[oid]
        f = o['f']
        if len(o['frames']) != 8:
            print('%s: %d frames' % (oid, len(o['frames']))); bad += 1
            continue
        fr = [frame(oid, k) for k in ALL]
        print('%s (%s)' % (o['line'], f))
        for k in ALL:
            letters = set(''.join(''.join(r) for r in fr[k])) - set('.')
            if not letters <= set('BTKCD'):
                print('  frame %d: letters %s' % (k, sorted(letters))); bad += 1
            ch = int((fr[k] != fr[k - 1]).sum())
            ex, ey = edge_at(oid, k)
            px, py = edge_at(oid, k - 1)
            seen = int((fr[k] == 'T').sum())
            whole = int(tool_only(oid, k).sum())
            print('  %d: body %4d  hoe %3d seen of %3d  mark %2d  | %3d px change from %d, the edge at (%2d, %2d) moves %4.1f'
                  % (k, (fr[k] == 'B').sum(), seen, whole, np.isin(fr[k], list('KCD')).sum(), ch, (k - 1) % 8, ex, ey,
                     float(np.hypot(ex - px, ey - py))))
            if ch < 40:
                print('     a HOLD: under 40 px change'); bad += 1
            if ey > 63 or ex < 0 or ex > 47:
                print('     the edge leaves the frame'); bad += 1
        # the landing (frame 5's plate rows, hidden px too) against the square
        s = o['frames'][5]
        rows = VIEWS[s['view']]
        plate = [(s['at'][0] + i, s['at'][1] + j) for j, r in enumerate(rows) for i, ch in enumerate(r)
                 if ch == 'T' and j >= len(rows) - 5]
        vis = sum(1 for x, y in plate if fr[5][y, x] == 'T')
        for tag, place in (('TODAY ', TODAY[f]), ('PLACED', o['place'])):
            tx, ty = 24 + place[0] - 16, 60 + place[1] - 16
            inside = sum(1 for x, y in plate if tx <= x < tx + 32 and ty <= y < ty + 32)
            ex, ey = edge_at(oid, 5)
            print('  landing %s square (%+d, %+d): columns %d-%d, rows %d-%d; %d of the plate\'s %d px on it (%d seen); '
                  'the edge\'s middle %s' % (tag, place[0], place[1], tx, tx + 31, ty, ty + 31, inside, len(plate), vis,
                                             'on it' if tx <= ex < tx + 32 and ty <= ey < ty + 32 else
                                             'off it by %d px' % max(tx - ex, ex - tx - 31, ty - ey, ey - ty - 31)))
    return bad


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        sys.exit(1 if check() else 0)
    elif sys.argv[1] == 'review':
        review(sys.argv[2])
    elif sys.argv[1] == 'review2':
        review2(sys.argv[2])
    elif sys.argv[1] == 'verify':
        sys.exit(1 if verify(sys.argv[2]) else 0)
    elif sys.argv[1] == 'notes':
        notes()
    elif sys.argv[1] == 'show':
        show(frame(sys.argv[2], int(sys.argv[3])))
    elif sys.argv[1] == 'check2':
        sys.exit(1 if check2() else 0)
