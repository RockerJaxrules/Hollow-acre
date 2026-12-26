#!/usr/bin/env python3
"""tools_f.py: her held tools drawn per frame (P1 B4; P1_ROLLOUT §4.4 item 4). Every pixel is hand-typed; nothing is
rotated or scaled (STANDARD §7 allows no rotation but 90 degrees): each angle of the swing is its own drawing.

THE DATA (what the engine reads later, the per-frame tool sheets pl_tool_<kind>_<back|front>_<f|m> and an effect sheet):

    AXE = {facing: [entry for thrust frames 0-7]}         facing in 'SWNE', the thrust rows 12-15 (N W S E)
    entry = {
        'origin': (x, y),     where the top-left of the back and front grids sits in the 48x64 frame (anchor 24,60)
        'back':   grid|None,  drawn BEFORE the body (src/main.js d.player: toolOverlay 'back')
        'front':  grid|None,  drawn AFTER the body ('front'); back and front are typed in the same box
        'tip':    (x, y),     the cutting edge's middle, in frame px: where hitFx throws its chips (frames 5-6)
        'smear':  (x0, y0, grid, z)|None   the swing's smear, its own effect part: z 'top' drawn after the fists
                              (over the hair, as Sun Haven's smear lies over the crown) or 'back' before the body
    }
A grid is rows of the tool's letters ('.' empty). Every part fits inside the 48x64 cell, so the parts lay straight into
today's tool layout (432x256, rows 12-15, 9 columns of 48x64) as three sheets: back, front and the smear.

THE COLOURS: the tool's own letters are TOOL_PAL's keys (src/toolfx.js), at TOOL_PAL's colours, so the game's grade
recolour (METAL[grade] by key) works on them unchanged:
    wood  D M L        the haft (deep, base, light); never recoloured
          h            round 2: the haft's lit edge, a pale worn wood over L (the coordinator: at night the hafts went
                       dark and the heads looked detached); never recoloured, a reset-only colour beside TOOL_PAL's keys
    metal s b m l e    the head: deep, shadow, base, light, the honed edge (METAL replaces these five by grade)
    o                  the outline: the reset's single near-black (core.OUTLINE #2e1a01, as her body's), never
                       recoloured. TOOL_PAL's own outline K (#1a100c) is not used: one outline on the whole sprite
The smear is drawn in the head's own light and base (l, m), so it recolours with the grade (Sun Haven's pick smears in
its own greens), with no outline. The hoe's (round 5) is drawn in two pale low-saturation tones of its own (p, q), fixed
and never recoloured (a smear in the steel's tones read as a fin on the blade).

THE FISTS: the front part never covers her fist. Where the haft passes through a hand the grid leaves the fist's pixels
empty and the body's own fist (hand-typed in grids_f's arm parts, in the look's skin) shows, gripping it; so no fist
overlay sheet is needed for these frames (today's fistOverlay is for the rotated stamps).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core as C

TOOL_PAL = {'D': (84, 52, 28), 'M': (124, 82, 46), 'L': (176, 126, 76),
            's': (60, 64, 76), 'b': (92, 98, 112), 'm': (150, 156, 170), 'l': (204, 210, 222), 'e': (244, 248, 252)}
PAL = {k: '#%02x%02x%02x' % v for k, v in TOOL_PAL.items()}
PAL['o'] = C.OUTLINE
PAL['h'] = '#cc9e62'      # round 2: the haft's lit edge (a pale worn wood, L* about 67), never recoloured
SMEAR_LETTERS = 'lm'
TOOLS = ('axe', 'pick', 'hoe')
# a kind's own tool cell, for a tool that does not fit beside or under her in 48x64: {kind: (w, h)}, absent = 48x64. The
# extra columns lie half on each side of her frame and the extra rows at the bottom, so her anchor stays (24, 60) and a
# part's origin may be negative by up to (w - 48) / 2. Only the kind's per-frame tool sheets grow (sample.tool_cell_of,
# sheet.py folder_cell from the lock's tools.json "cell", sh_index.py, src/sh1.js shToolDraw)
CELL = {}

AXE = {}
# ---- the axe, her thrust rows 12-15 (P1 B4). Rounds 1-3 (measured first: LESSONS "P1 B4 axe, measured first"; the
# rulings on the blind rounds 1-3 are in PRACTICE_LOG) are kept in the git history.
# Round 4 (the coordinator's rulings on the blind round 3: S 4.5, E 5.0, N 4.5, W 5.0; hidden swing 5.5):
#   - ONE HEAD, a FLARED CRESCENT BIT (the critic: side on frame 4's smaller head read as a hammer or hoe, facing S and N
#     the edge-on head on a stick as a candle or pennant): the head is drawn once side on (_HEAD_UP: the eye on the haft,
#     a narrow cheek, the bit flaring past it top and bottom, the edge a convex crescent in e), about 10x8 of metal, and
#     every other view is that drawing hand-typed again at a quarter turn or a mirror (STANDARD §7: no rotation but 90
#     degrees), relit from the top left by hand: the strike (_STRIKE_E, the bit down), the rest on the ground (_READY_E,
#     the haft up out of the eye), and their W mirrors. The two views between the quarter turns, 45 degrees (_H45: the
#     lift and the wind-up side on) and the haft tilted 27 degrees (_H27: facing S and N overhead), were drawn over a
#     nearest-neighbour turn of _HEAD_UP as an underlay (planning only) and every pixel then retyped and relit by hand;
#     _H45CW is _H45 at a quarter turn, retyped and relit. Facing S and N on the hit the head comes at the camera, seen
#     end on in 8 rows under the fists (_EDGE_S), its crescent bit flared toward the lit side.
#   - THE SMEAR (frame 5): ONE tapered band over the path the head travelled from frame 4 to frame 5 only, in the steel's
#     two light steps (l outside, m inside), no outline: 1 px at the tail, widening to the head's width over its last
#     third. Side on about 120 degrees from over the crown down the front into the head (the back half gone); facing S
#     from the crown down the right of the hair into the head centred under the boots' hem (rows 56-63); facing N down
#     the left of the hair into the head 5 px above the sole line. The bands were laid over an ellipse underlay (planning
#     only) and every pixel cleaned by hand.
#   - frame 6 a short tapered streak in the mid tone m along the travel, no outline (round 3's 3 px bar read as a bottle).
#   - facing S and N 2-4 the haft tilted (2-3 a 1:2 step, about 27 degrees; 4 the head trailing, tilted back to 45
#     degrees while the knot drops), the knot held by a little forearm (grids_f 'overhead', 'come').


def _put(w, h, parts):
    """lay hand-typed grids into a w x h box at hand-chosen places, in order (a later grid's letters over an earlier
    one's, its '.' left clear): a head and the haft's steps per frame. Nothing is drawn here, only placed"""
    g = [['.'] * w for _ in range(h)]
    for text, x, y in parts:
        rows = [r for r in text.strip('\n').split('\n')]
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch != '.':
                    g[y + j][x + i] = ch
    return '\n' + '\n'.join(''.join(r) for r in g)


_H = 'ohMo'      # one row of the haft: outline, the lit edge h, the base M, outline (lit on its left, as the light)


def _steps(x, y, n, dx, every=1):
    """the haft's rows: n rows from (x, y), stepping dx columns every `every` rows (a hand-chosen staircase)"""
    return [(_H, x + dx * (k // every), y + k) for k in range(n)]


# the head side on, upright: the haft down out of the eye, the bit to the right. The eye (cols 0-3) over the haft with a
# socket (s) where the haft enters; the cheek narrow; the bit flaring a row above the top edge and 3 rows into a beard
# below, the edge a convex crescent (e); the top face lit (l), the beard's underside in shade (b)
_HEAD_UP = """
.......ooo..
ooooooolleo.
olllllmmlleo
olmmmmmmmmeo
ommmmmmmmmeo
ossbmmmmmmeo
ohMobmmmmbeo
ohMoobbmbeo.
ohMo.oobeeo.
ohMo...ooo.."""
# its mirror (the bit to the left), relit: the haft's lit edge kept on its left, the socket over the haft
_HEAD_UP_W = """
..ooo.......
.oellooooooo
oellmmlllllo
oelmmmmmmmmo
oemmmmmmmmmo
oemmmmmmbsso
oebmmmmbohMo
.oebmbboohMo
.oeeboo.ohMo
..ooo...ohMo"""
# the head resting on the ground: _HEAD_UP upside down (the haft up out of the eye, the bit forward), relit: the beard
# now on top and lit, the flat top edge lying on the ground in shade
_READY_E = """
ohMo...ooo..
ohMo.ooleeo.
ohMoollmleo.
ohMolmmmmleo
ossmmmmmmmeo
olmmmmmmmmeo
ommmmmmmmbeo
obbbbbbbbbeo
ooooooobbeo.
.......ooo.."""
_READY_W = """
..ooo...ohMo
.oeeloo.ohMo
.oelmlloohMo
oelmmmmlohMo
oemmmmmmmsso
oelmmmmmmmmo
oebmmmmmmmmo
oebbbbbbbbbo
.oebbooooooo
..ooo......."""
# the strike side on: _HEAD_UP a quarter turn clockwise (the haft level out of the eye on the left, the blade hanging,
# the crescent bit down), relit: the poll's top lit, the face lit on its left, the right side in shade, the beard
# flaring back toward the haft
_STRIKE_E = """
ooooooooo.
hhhhsllmo.
MMMMsmmbo.
oooolmmbo.
..olmmmbo.
.olmmmmbo.
.olmmmmbo.
olmmmmmmbo
oelmmmmbeo
oeelmmmbeo
.ooeeeeeo.
...ooooo.."""
_STRIKE_W = """
.ooooooooo
.ollmshhhh
.olmmsMMMM
.olmmboooo
.olmmmbo..
.olmmmmbo.
.olmmmmbo.
olmmmmmmbo
oelmmmmbeo
oelmmmbeeo
.oeeeeeoo.
..ooooo..."""
# 45 degrees (the lift and the wind-up side on): the haft down and right out of the eye (rows 9-10, then the frame's own
# steps), the bit up and right, its top horn up, its beard hooking down at the right
_H45 = """
......ooo....
.....oleeo...
....ollmleo..
....olmmmleo.
...olmmmmmeo.
..olmmmmmmeo.
.olmmmmmmmmeo
osmmmmmmmmbeo
ossbbmmmmbbeo
.oohMobbbbeo.
..ohMoooobeo.
.........oeo.
..........o.."""
_H45_W = """
....ooo......
...oeelo.....
..oelmllo....
.oelmmmlo....
.oelmmmmmo...
.oelmmmmmmo..
oelmmmmmmmmo.
oebmmmmmmmmso
oebbmmmmbbsso
.oebbbbohMoo.
.oeboooohMo..
.oeo.........
..o.........."""
# the haft tilted about 27 degrees (facing S overhead, 2-3): the haft down and left out of the eye a column every two
# rows, the head to the right of it, the bit facing right and down
_H27 = """
......ooo.......
.....ollloo.....
....ollmmlloo.o.
....olmmmmmlloeo
...osmmmmmmmmleo
...ossmmmmmmmmeo
..ohMobbmmmmmeo.
..ohMooobmmmmeo.
.ohMo...obmmeeo.
.ohMo....obbeo..
ohMo......oeeo..
ohMo.......oo..."""
# facing N (from behind) the same, mirrored: the haft down and right, the head to the left of it
_H27_W = """
.......ooo......
.....oolllo.....
.o.oollmmllo....
oeollmmmmmlo....
oelmmmmmmmmso...
oemmmmmmmmsso...
.oemmmmmbbohMo..
.oemmmmbooohMo..
.oeemmbo...ohMo.
..oebbo....ohMo.
..oeeo......ohMo
...oo.......ohMo"""
# _H45 a quarter turn clockwise (facing S 4, the head trailing tilted back, and S 1): the haft down and left out of the
# eye at 45 degrees (rows 4-6, then the frame's steps), the bit down and right, its top horn at the right
_H45CW = """
......ooo......
.....ollmo.....
....oslmmlo....
...ossmmmmlo...
..ohMbmmmmmloo.
.ohMobmmmmmmleo
ohMo.obmmmmmmeo
.....obmmmmmmeo
....obbmmmmmeo.
...obbbmmmmeeo.
..oeebbbmmeeo..
...oooeeeeoo...
......oooo....."""
_H45CW_W = """
......ooo......
.....ollmo.....
....ollmmso....
...olmmmmsso...
.oolmmmmmbhMo..
oelmmmmmmbohMo.
oemmmmmmbo.ohMo
oemmmmmmbo.....
.oemmmmmbbo....
.oeemmmmbbbo...
..oeemmbbbeeo..
...ooeeeeooo...
.....oooo......"""
# facing S and N on the hit the head comes at the camera: end on under the fists, 8 rows, the eye on top (the haft
# hidden in the fists), the cheek a lit sliver on its left, the crescent bit flaring wider than the eye at the bottom
_EDGE_S = """
.oooooooo.
.olmmmmbo.
.olmmmmbo.
olmmmmmmbo
oelmmmmbeo
oeelmmmbeo
.ooeeeeeo.
...ooooo.."""
_EDGE_N = """
.oooooooo.
.olmmmmbo.
.olmmmmbo.
olmmmmmmbo
oelmmmmbeo
oelmmmbeeo
.oeeeeeoo.
..ooooo..."""

# ---- the smears (frame 5) and the streaks (frame 6): no outline, in the head's light l (outside) and mid m (inside), so
# they recolour with the grade. Each band covers only the path the head took from frame 4 to frame 5: its tail (1 px)
# where frame 4's head was, 2 px through the middle third, widening to the head's width (5-6 px) over the last third
# and running into the head with no gap. Side on: from over the crown (frame 4's head) down the front into the strike
# head, about 120 degrees, nothing behind her. Facing S: from frame 4's head down the right of the hair, bowing out and
# hooking in to the head under the fists; facing N the same down the left, behind her (z back). Typed row by row over
# an ellipse and a curve underlay (planning only), every pixel then placed by hand.
_E_SMEAR5 = """
mmm................
...mm..............
.....mm............
.......mm..........
.........m.........
..........m........
...........m.......
............m......
............m......
.............m.....
.............m.....
..............m....
..............mm...
..............mm...
...............mm..
...............mm..
...............mm..
................mm.
................mm.
................mm.
................mm.
.................mm
.................mm
.................mm
.................mm
.................mm
.................mm
................mml
................mml
................mml
...............mmml
...............mmml
...............mmml
..............mmmll
..............mmmll
.............mmmmll
.............mmmmll
.............mmmmll
.............mmmmll
.............mmmmll
.............mmmmll
............mmmmll.
............mmmmll.
............mmmmll."""
_W_SMEAR5 = """
................mmm
..............mm...
............mm.....
..........mm.......
.........m.........
........m..........
.......m...........
......m............
......m............
.....m.............
.....m.............
....m..............
...mm..............
...mm..............
..mm...............
..mm...............
..mm...............
.mm................
.mm................
.mm................
.mm................
mm.................
mm.................
mm.................
mm.................
mm.................
mm.................
lmm................
lmm................
lmm................
lmmm...............
lmmm...............
lmmm...............
llmmm..............
llmmm..............
llmmmm.............
llmmmm.............
llmmmm.............
llmmmm.............
llmmmm.............
llmmmm.............
.llmmmm............
.llmmmm............
.llmmmm............"""
_S_SMEAR5 = """
..........m....
..........m....
...........m...
...........m...
...........m...
............m..
............m..
............m..
.............m.
.............m.
.............m.
.............m.
............mm.
............mm.
.............mm
.............mm
.............mm
.............mm
.............mm
.............mm
.............mm
............mml
............mml
............mml
...........mml.
...........mml.
..........mmml.
..........mmml.
.........mmml..
.........mmml..
........mmmll..
........mmmll..
.......mmmll...
.......mmmll...
......mmmmll...
......mmmll....
.....mmmmll....
.....mmmmll....
.....mmmll.....
....mmmmll.....
...mmmmll......
..mmmmll.......
..mmmmll.......
.mmmmll........
mmmmll.........
mmmll..........
mml............"""
_N_SMEAR5 = """
....m......
....m......
...m.......
...m.......
...m.......
..m........
..m........
..m........
.m.........
.m.........
.m.........
.m.........
.mm........
.mm........
mm.........
mm.........
mm.........
mm.........
mm.........
mm.........
mm.........
lmm........
lmm........
lmm........
.lmm.......
.lmm.......
.lmmm......
.lmmm......
..lmmm.....
..lmmm.....
..llmmm....
..llmmm....
...llmmm...
...llmmm...
...llmmmm..
....llmmmm.
.....llmmmm"""
# frame 6: a short streak in the mid tone along the end of the travel, 1-2 px, into the head (round 3's 3 px bar as wide
# as the haft read as a bottle or a post)
_E_STREAK6 = """
..m
..m
..m
.mm
.mm
.mm
mm.
mm."""
_W_STREAK6 = """
m..
m..
m..
mm.
mm.
mm.
.mm
.mm"""
_S_STREAK6 = """
........m
.......mm
......mm.
.....mm..
....mm...
...mm....
..mm.....
mm......."""
_N_STREAK6 = """
m....
m....
mm...
.m...
.mm..
..mm.
...mm"""

# ---- E (side on, facing right; the swing clockwise on screen: up and back, over, down in front)
#    0 ready: the fist at the front of the hip, the haft stepping down to the head resting on the ground ahead of the toe
#    1 lift: the haft up past her head on the near side, the head (45 degrees) up behind the crown
#    2-3 wind-up: the head up and back behind her head (back part), the edge up; 3 a px further back and down
#    4 the start of the strike: the fists lead (in front of the bust), the head trails above the crown, side on and upright,
#      its bit facing forward, on a steep haft behind her head (back part)
#    5 strike: the haft level out of the low fist, the head chopping down onto the log's line ahead of her, the bit down;
#      the smear (z top) from where the head was on 4, over the front and down into the head
#    6 follow-through: the same a px higher with the body; a short streak above the head
#    7 recovery: the fist a px lower, the head on the same ground
AXE['E'] = [
    dict(origin=(31, 48), back=None, front=_put(14, 14, _steps(0, 0, 3, 1) + [(_H, 2, 3), (_READY_E, 2, 4)]),
         tip=(43, 56), smear=None),   # 0
    dict(origin=(13, 7), back=None, front=_put(14, 27, [(_H45, 0, 0)] + _steps(3, 11, 16, 1, 2)),
         tip=(23, 12), smear=None),   # 1
    dict(origin=(1, 2), back=_put(17, 22, [(_H45, 0, 0)] + _steps(3, 11, 11, 1)), front=None,
         tip=(11, 7), smear=None),   # 2
    dict(origin=(0, 3), back=_put(16, 21, [(_H45, 0, 0)] + _steps(3, 11, 10, 1)), front=None,
         tip=(10, 8), smear=None),   # 3
    dict(origin=(25, 2), back=_put(12, 38, [(_HEAD_UP, 0, 0)] + _steps(0, 10, 3, 0) + _steps(1, 13, 3, 0) +
                                   _steps(2, 16, 3, 0) + _steps(3, 19, 4, 0) + _steps(4, 23, 4, 0) + _steps(5, 27, 4, 0) +
                                   _steps(6, 31, 4, 0) + _steps(7, 35, 3, 0)), front=None,
         tip=(35, 6), smear=None),   # 4
    dict(origin=(38, 51), back=None, front=_STRIKE_E, tip=(43, 61), smear=(28, 7, _E_SMEAR5, 'top')),   # 5
    dict(origin=(38, 50), back=None, front=_STRIKE_E, tip=(43, 60), smear=(43, 42, _E_STREAK6, 'top')),   # 6
    dict(origin=(32, 49), back=None, front=_put(13, 13, _steps(0, 0, 2, 1) + [(_H, 1, 2), (_READY_E, 1, 3)]),
         tip=(43, 56), smear=None),   # 7
]

# ---- W: E's placements mirrored about her axis (x' = 49 - x; her own W fists sit there), the heads the hand-relit W
#    drawings, the haft's steps mirrored (the lit edge kept on the haft's left); 2 and 3 a px or two in from the mirror,
#    where E's head touches the frame's left edge
AXE['W'] = [
    dict(origin=(5, 48), back=None, front=_put(14, 14, _steps(10, 0, 3, -1) + [(_H, 8, 3), (_READY_W, 0, 4)]),
         tip=(6, 56), smear=None),   # 0
    dict(origin=(23, 7), back=None, front=_put(14, 27, [(_H45_W, 1, 0)] + _steps(7, 11, 16, -1, 2)),
         tip=(26, 12), smear=None),   # 1
    dict(origin=(31, 2), back=_put(17, 22, [(_H45_W, 4, 0)] + _steps(10, 11, 11, -1)), front=None,
         tip=(37, 7), smear=None),   # 2
    dict(origin=(32, 3), back=_put(16, 21, [(_H45_W, 3, 0)] + _steps(9, 11, 10, -1)), front=None,
         tip=(37, 8), smear=None),   # 3
    dict(origin=(13, 2), back=_put(12, 38, [(_HEAD_UP_W, 0, 0)] + _steps(8, 10, 3, 0) + _steps(7, 13, 3, 0) +
                                   _steps(6, 16, 3, 0) + _steps(5, 19, 4, 0) + _steps(4, 23, 4, 0) + _steps(3, 27, 4, 0) +
                                   _steps(2, 31, 4, 0) + _steps(1, 35, 3, 0)), front=None,
         tip=(14, 6), smear=None),   # 4
    dict(origin=(2, 51), back=None, front=_STRIKE_W, tip=(6, 61), smear=(3, 7, _W_SMEAR5, 'top')),   # 5
    dict(origin=(2, 50), back=None, front=_STRIKE_W, tip=(6, 60), smear=(4, 42, _W_STREAK6, 'top')),   # 6
    dict(origin=(5, 49), back=None, front=_put(13, 13, _steps(9, 0, 2, -1) + [(_H, 8, 2), (_READY_W, 0, 3)]),
         tip=(6, 56), smear=None),   # 7
]

# ---- S, the PARKED round 4 working version, kept as AXE_S_R4 for the record (concept round 1's stagings A and C take
#    its ready grip, concepts_fb.parked); AXE['S'] is round 1 of the finished front swing, at the end of this file.
#    (from the front; the swing toward the camera, straight at the log in front of her)
#    0 ready: the haft stepping down and out from the knot's lower right to the head on the ground right of her left boot
#    1 the start of the lift: the fists at the belly heft the axe up across her left arm, the head beside her hair
#    2-3 wind-up: the knot over the crown held by a little forearm (grids_f), the haft out of it tilted a column every two
#      rows (about 27 degrees), the head up and right of the crown showing its side, its crescent bit facing out and
#      down (back part); 3 the body and the knot a px higher, the head a px further out
#    4 the start of the strike: the knot drops 2 px onto the crown (the hands leading), the head trails up and out,
#      tilted back to 45 degrees
#    5 strike: the head end on under the fists, centred under the boots' hem, its crescent edge on row 62; the smear (z
#      top) from where the head was on 4 down the right of the hair and in to the head
#    6 follow-through: a px higher with the body, a short streak; 7 = 0 with the knot a px lower
AXE_S_R4 = [
    dict(origin=(28, 49), back=None, front=_put(15, 13, _steps(0, 0, 3, 1) + [(_READY_E, 3, 3)]),
         tip=(41, 56), smear=None),   # 0
    dict(origin=(28, 31), back=None, front=_put(20, 13, [(_H45CW, 5, 0)] + _steps(4, 7, 5, -1)),
         tip=(46, 38), smear=None),   # 1
    dict(origin=(22, 0), back=_H27, front=None, tip=(36, 6), smear=None),   # 2
    dict(origin=(23, 0), back=_H27, front=None, tip=(37, 6), smear=None),   # 3
    dict(origin=(22, 0), back=_put(20, 13, [(_H45CW, 5, 0)] + _steps(4, 7, 5, -1)), front=None,
         tip=(40, 7), smear=None),   # 4
    dict(origin=(21, 56), back=None, front=_EDGE_S, tip=(26, 62), smear=(30, 12, _S_SMEAR5, 'top')),   # 5
    dict(origin=(21, 55), back=None, front=_EDGE_S, tip=(26, 61), smear=(30, 48, _S_STREAK6, 'top')),   # 6
    dict(origin=(29, 50), back=None, front=_put(14, 12, _steps(0, 0, 2, 1) + [(_READY_E, 2, 2)]),
         tip=(41, 56), smear=None),   # 7
]

# ---- N, the PARKED round 4 working version, kept as AXE_N_R4 for the record (concept round 1's stagings A and C take
#    its ready grip, concepts_fb.parked); AXE['N'] is round 1 of the finished back swing, just below.
#    (from behind): S's swing turned round, away from the camera. The axe is in front of her, so every part is the
#    BACK part and her body hides what it covers.
#    0 and 7: the head on the ground past her left boot, the haft going up into her hip
#    1: her left fist past her outline (grids_f lift_n), the haft up and out to the head (45 degrees) beside her hair
#    2-3: the knot over the crown, the head up and left of it showing its side (S's mirrored); 4 the knot drops, the head
#      trails tilted back
#    5: her left arm doing the hit (hit_n): the fist past her hip's outline, the head end on under it, its edge 6 px over
#      the sole line (in front of her, away from the camera); the smear (z back) down the left of the hair into the head
#    6: a px higher with the body, a short streak
AXE_N_R4 = [
    dict(origin=(5, 48), back=_put(16, 14, _steps(12, 0, 4, -1) + [(_READY_W, 0, 4)]), front=None,
         tip=(6, 56), smear=None),   # 0
    dict(origin=(0, 22), back=_put(16, 22, [(_H45, 0, 0)] + _steps(3, 11, 11, 1, 2)), front=None,
         tip=(10, 27), smear=None),   # 1
    dict(origin=(10, 0), back=_H27_W, front=None, tip=(11, 6), smear=None),   # 2
    dict(origin=(9, 0), back=_H27_W, front=None, tip=(10, 6), smear=None),   # 3
    dict(origin=(6, 0), back=_put(20, 13, [(_H45CW_W, 0, 0)] + _steps(12, 7, 5, 1)), front=None,
         tip=(7, 7), smear=None),   # 4
    dict(origin=(10, 49), back=_EDGE_N, front=None, tip=(14, 55), smear=(4, 12, _N_SMEAR5, 'back')),   # 5
    dict(origin=(10, 48), back=_EDGE_N, front=None, tip=(14, 54), smear=(7, 41, _N_STREAK6, 'back')),   # 6
    dict(origin=(5, 48), back=_put(16, 14, _steps(12, 0, 4, -1) + [(_READY_W, 0, 4)]), front=None,
         tip=(6, 56), smear=None),   # 7
]


# ==================================================================================================================
# THE AXE FACING N, round 1 of the finished back swing, kept as AXE_N_R1 (on grids_f THRUST_AXE_N_R1) for the record and
# as round 2's context in the critic's views; AXE['N'] is round 2, just below it. (P1 B4, drill 18: concept round 6's F3
# scored 6.0, "ready to pixel", nothing BLOCKING; concepts_fb.py ROUND6 F3 is the blueprint: its positions, the arm off
# her hair, the head trailing over her crown on 4, the hit on the right half of the stump's cut top with the whole
# handle in view). Under the test flag she stands 16 px (0.50 m) west of the stump's centre line facing N, the game's
# facing-N distance kept (the stump's base 17 px north of her feet, drawn BEHIND her, so all of her and her axe lie over
# it). The swing is on her RIGHT side (the screen's right from behind) the whole way and ONE-HANDED, as facing S: her
# right arm swings (grids_f B3A_ARMS_N 'axn*', on the axe's own body table THRUST_AXE_N), her left hangs as in her
# idle. From behind the axe is in front of her (away from the camera), so every part is the BACK part: her hair, her
# shoulder and her fist cover what lies behind them.
#   - ONE HEAD, ONE LIE: the side-on hatchet (S's _HX_L seen from her other side: a mirror, relit from the top left, the
#     handle's lit edge h on its left again), the blade out to her right with its horn, its long beard and the notch under
#     it, the eye and the 1 px poll in toward her, the handle through the eye's side (a row of it above the eye). Upright
#     on 0-3, 5-7 (concept round 6's critic: 0, 1 and 7 a ladle on the 45 degree view; the fix the flat side-on angle of
#     2-3); on 4, trailing back over her crown, the same drawing at 45 degrees (_TILTN: typed over a planning turn and
#     relit; its handle runs down and out to her fist at her temple). One size: 55 px of steel (_TILTN 52). Never rotated.
#   - 0 the rest: the head beside the top of her hair, the handle straight down its side to her fist past the flick; 1
#     lifted 3 rows, her elbow out; 2-3 raised high over her right shoulder on a handle leaning in a column every 3 rows,
#     the fist and forearm 3 px clear of her hair (background between), 3 three rows higher; 4 the head trails back over
#     the right of her crown, the fist leads up at her temple; 5 the chop: the head ON the cut top's right half, its rows
#     past the slit sunk in the wood, the handle down and in from the eye to her fist under the flick's tip, all of it in
#     view; 6 held in the wood, she rises a px; 7 lifted back up beside her hair.
#   - THE SMEAR (5, z back): from where the bit was on 4 (over the right of her crown) on an arc out to the right and down
#     into the head's top, widening to the head's width over its last third. Faded in opaque steps, no soft alpha: its
#     tail a sparse dither of the pale p, solid p through its body, its outer (leading) strand the steel's mid m a px of
#     ground in from the body (a speed streak), never the lit l (the head's l and e stay the brightest, its outline where
#     they meet).
#   - THE SLIT AND THE CHIPS (S's fixed colours, free pixels): f the slit across the bit's first row in the wood, from the
#     handle to the frame's edge; 2 x 2 chips of light wood, the light row over the shaded row (y y over z z), thrown out
#     to her right of the bite: on 5 one up past the head's horn and one low off the cut, on 6 further out and up, the low
#     one falling down the stump's flank. Her frame's right edge (the bite on columns 37-47) caps how far right they go.
#   - THE TIP on the edge's middle every frame (hitFx): the upright head's edge column, row 6 of its 11; on 4 the tilted
#     edge's middle; on 5-6 the edge's middle over the wood (46, 29).
_HXN = """
.......oo..
......oleo.
..oo.omlleo
.ohMommmleo
ollllmmmmeo
ommmmmmmmeo
obssbmmmmeo
.ohMobbmmeo
.ohMoobbmeo
.ohMoobbbeo
.ohMo.obbeo
.ohMo..oeo.
.ohMo...o.."""
# 4: the same head turned 45 degrees (the bit up and out, the poll down and in, the handle leaving the eye down and out)
_TILTN = """
....ooo......
...olleo.....
...olmmeo....
...ommmmeo...
.oooommmmeo..
.ohllmmmmmeo.
ollllmmmbbeo.
ommmssbbbbeo.
.obbshMobbeo.
..oooohMoeo..
......ohMoo..
.......ohMo..
........ohMo.
.........ohMo"""
# 5-6: the head's rows 0-8 over the wood (the bit's first eight rows); its rows 9-12 are in the wood, the slit over them
_HXN_SUNK = '\n'.join(C.part(_HXN)[:9])
_N_SLIT = 'ffffff'
_N_CHIP = 'yy\nzz'                  # a chip: its light row over its shaded row (axe S r2: y y over y z showed as a speck)
# the comet (5), typed at (30, 6): the tail's dither where the bit was on 4, the arc out and down, the body p, the
# leading strand m a px of ground out from it, into the head's top
_N_COMET5 = """
..p.p.............
.....p............
......p.p.........
.........p........
.........pp.......
..........pp......
..........ppp.....
..........pppm....
..........pp.m....
.........ppp.m....
.........pppp.m...
.........pppp.m...
........p.ppp.m...
........p.pppp.m..
.........ppppp.m..
.........ppppp.m..
.........pppppp.m.
.........ppppp....
.........pppp.....
...........p......"""
AXE_N_R1 = [
    dict(origin=(36, 11), back=_put(11, 25, [(_HXN, 0, 0)] + _steps(1, 13, 12, 0)), front=None,
         tip=(45, 17), smear=None),   # 0
    dict(origin=(36, 8), back=_put(11, 25, [(_HXN, 0, 0)] + _steps(1, 13, 12, 0)), front=None,
         tip=(45, 14), smear=None),   # 1
    dict(origin=(36, 3), back=_put(11, 22, [(_HXN, 0, 0)] + _steps(2, 13, 3, 0) + _steps(3, 16, 3, 0) +
                                   _steps(4, 19, 3, 0)), front=None,
         tip=(45, 9), smear=None),   # 2
    dict(origin=(36, 0), back=_put(11, 22, [(_HXN, 0, 0)] + _steps(2, 13, 3, 0) + _steps(3, 16, 3, 0) +
                                   _steps(4, 19, 3, 0)), front=None,
         tip=(45, 6), smear=None),   # 3
    dict(origin=(25, 2), back=_put(14, 15, [(_TILTN, 0, 0), (_H, 10, 14)]), front=None,
         tip=(35, 7), smear=None),   # 4
    dict(origin=(34, 16), back=_put(14, 21, [(_HXN_SUNK, 3, 7), (_N_SLIT, 8, 16), (_H, 4, 16), (_H, 3, 17), (_H, 3, 18),
                                             (_H, 3, 19), (_H, 2, 20), (_N_CHIP, 12, 1), (_N_CHIP, 12, 18)]), front=None,
         tip=(46, 29), smear=(30, 6, _N_COMET5, 'back')),   # 5
    dict(origin=(34, 10), back=_put(14, 28, [(_HXN_SUNK, 3, 13), (_N_SLIT, 8, 22), (_H, 4, 22), (_H, 3, 23),
                                             (_H, 3, 24), (_H, 3, 25), (_N_CHIP, 11, 1), (_N_CHIP, 12, 11),
                                             (_N_CHIP, 12, 26)]), front=None,
         tip=(46, 29), smear=None),   # 6
    dict(origin=(36, 17), back=_put(11, 19, [(_HXN, 0, 0)] + _steps(1, 13, 6, 0)), front=None,
         tip=(45, 23), smear=None),   # 7
]


# ==================================================================================================================
# THE AXE FACING N, ROUND 2 (P1 B4; round 1's two critics, both BLOCKING on the same thing: the hit was the rest pose
# lowered, the head upright in its one column with its flat to the stroke, so the axe looked SET on the stump, not driven
# in; and the smear's thin tail rising off the head's top read as smoke, in grey with the head as a halberd). The
# coordinator's round 2 rulings, typed by hand at _HXN's size, the same stand (16 px west of the stump, its base 17 px north
# of her feet, the stump behind her, every part the BACK part):
#   - THE BITE ITS OWN SILHOUETTE (5-6): _HXN_B, _HXN ROLLED 45 degrees clockwise by hand (typed over a planning turn and
#     relit from the top left; LESSONS 560 allows the roll as the strike's lie): the bit fans down and right into the cut
#     top, its bright edge e a diagonal facing down and right, the toe lowest, the poll and the eye up and left, the top
#     face lit, the beard's inner side in shade. Its x kept (the horn on the frame's last column), 2 px lower than round 1's;
#     the slit f across the stump's top on row 34, the head's rows past it (its lower third, the beard and the toe) in the
#     wood. The handle leaves the eye down and to the left, 1 column every 2 rows (1:1 would run behind her hair at once:
#     her bob reaches column 37 down to row 33), to her fist under the flick's tip, 4 rows lower than on 0 and 4 columns
#     left of where the handle leaves the eye, the forearm showing (grids_f 'an2r5').
#   - THE SMEAR (5, z back, _N_BAND5): a band from where the head was on 4, over the right of her crown, straight down into
#     the head's upper-left side (its poll), as wide as the head over its last third, opaque: a dither of the pale p where
#     it starts, the body p, its outer edge the darker pale q; her hair covers its lower left; nothing above the head's
#     top face and no thin tail.
#   - CHIPS 2 x 2 (y y over z z) from the bite: on 5 one up off the horn and one off the cut; on 6 further out, one falling
#     down the stump's flank, none more than 7 rows above the head.
#   - 1 a real start of the lift: the head 5 rows higher than on 0 and a column in, the handle leaning in (as on 2-3), the
#     elbow out past the flick's tip; 2-4 the axe as round 1 (grids_f: the raised arm redrawn short); 7 the recovery: the
#     rolled head lifted whole off the top, 7 rows up, the handle still leaning, the fist rising to the front of her
#     shoulder.
#   - THE TIP on the edge's middle: 1 (44, 12); 5-6 (44, 32) on the sunk edge over the wood; 7 (44, 25).
_HXN_B = """
..oo.......
.olloooo...
olmmllllooo
olmmmmmmleo
.ossmmmmmeo
..obmmmmeo.
..obmmmbeo.
..obmmbeo..
..obmbeo...
..obbeo....
..obeo.....
..oeo......
...o......."""
_HXN_B_SUNK = '\n'.join(C.part(_HXN_B)[:9])    # what shows over the wood on 5-6: its rows 0-8 (row 9 lies on the slit)
_N_BAND5 = """
..p.p..........
.p.p.pq........
..p.p.pq.......
...p.pppq......
...ppppppqq....
...pppppppq....
....pppppppq...
....ppppppppq..
.....ppppppppq.
......ppppppppq
......pppppppp.
.......pppppp..
........pppp...
.........p....."""
_N_SLIT2 = 'fffffff'
# round 2 is kept as AXE_N_R2 (on grids_f THRUST_AXE_N_R2) for the record and as round 3's context in the critic's views;
# AXE['N'] is round 3, just below it
AXE_N_R2 = [
    AXE_N_R1[0],   # 0
    dict(origin=(35, 6), back=_put(11, 22, [(_HXN, 0, 0)] + _steps(1, 13, 2, 0) + _steps(2, 15, 3, 0) + _steps(3, 18, 4, 0)),
         front=None, tip=(44, 12), smear=None),   # 1
    AXE_N_R1[2], AXE_N_R1[3], AXE_N_R1[4],   # 2-4
    dict(origin=(34, 22), back=_put(14, 18, [(_HXN_B_SUNK, 3, 3), (_N_SLIT2, 5, 12), (_N_CHIP, 11, 0), (_N_CHIP, 12, 14)]
                                    + _steps(4, 8, 1, 0) + _steps(3, 9, 2, 0) + _steps(2, 11, 2, 0) + _steps(1, 13, 2, 0)
                                    + _steps(0, 15, 3, 0)), front=None,
         tip=(44, 32), smear=(28, 14, _N_BAND5, 'back')),   # 5
    dict(origin=(34, 18), back=_put(14, 22, [(_HXN_B_SUNK, 3, 7), (_N_SLIT2, 5, 16), (_N_CHIP, 12, 0), (_N_CHIP, 7, 2),
                                             (_N_CHIP, 11, 20)]
                                    + _steps(4, 12, 1, 0) + _steps(3, 13, 2, 0) + _steps(2, 15, 2, 0) + _steps(1, 17, 2, 0)
                                    + _steps(0, 19, 2, 0)), front=None,
         tip=(44, 32), smear=None),   # 6
    dict(origin=(36, 18), back=_put(12, 14, [(_HXN_B, 1, 0)] + _steps(2, 5, 2, 0) + _steps(1, 7, 4, 0) + _steps(0, 11, 3, 0)),
         front=None,
         tip=(44, 25), smear=None),   # 7
]


# ==================================================================================================================
# THE AXE FACING N, ROUND 3 (P1 B4; round 2's critics: A 5.0, BLOCKING the smear, its dark diagonal stripes a fork or rake
# in grey and at night, a feather or whisk on the light ground; B 5.0, nothing blocking. Both: the bit on the stump's far
# rim with no slit at 1x, the lift a column creep, the chips sparks). The coordinator's round 3 rulings, typed by hand at
# _HXN's size, the same stand (16 px west of the stump, its base 17 px north of her feet, the stump behind her, every part
# the BACK part):
#   - THE SMEAR (5, z back, _N_ARC5): ONE SOLID BAND along the swing's arc, from where the head was on 4 (over the right of
#     her crown) out and down into the hit head's upper-left side: its body the one pale tone p, no streak, strand or
#     dither inside it; one continuous 1 px rim of the darker q on its outer (upper-right) edge; a 1-2 px tapered tip
#     widening to the head's width (8 px) over its last third, under the head's own outline and her hair; the head's l and
#     e stay the brightest. Straight bands tried and dropped: from a 2 px tip to the poll at 45 or 53 degrees a blade or a
#     spear tip on the axe, steeper a fin; the arc reads as the head's travel.
#   - THE BITE (5-6): _HXN_B a row higher than round 2's, its bit's lower corner INSIDE the stump's cut top: its rows 0-8
#     over the wood (9 rows, its last 4 sunk), the slit f on row 33 in the cut face, from a px right of the handle to a px
#     past the edge, the lit lip under it, the lit right rim beside it and a px of the cut face between it and the handle
#     (on row 34, round 2's, the slit lay on the lip over the flank and the head covered the whole top: on the far rim).
#     The handle from the eye down and to the left about 1:2 to her fist under the flick's tip.
#   - THE LIFT (0-4) AN ARC, not a column: 1 as round 2 (up and a column in); 2 up and OUT, the head on the frame's top row
#     and last column on a handle straight down to the fist high beside her crown; 3 COCKED BACK toward her crown, a new
#     view _HXN_C (the head turned 22 degrees back, between 2's upright and 4's 45, typed over a planning turn and relit:
#     55 px of steel and 14 of handle, as _HXN), the fist where it was; 4 as round 2, the head 45 degrees back over her
#     crown. The head's path: up, out, back over the crown, then down and out onto the stump.
#   - CHIPS 2 x 2, a light row over a shaded row with a dark bark corner (y y over z f, _N_CHIP3): on 5 one off the horn and
#     one low off the cut; on 6 further out, one up and to the left, one falling down the stump's flank.
#   - 7 the recovery: the rolled head lifted whole off the top, 8 rows up, the handle still leaning into the fist.
#   - THE TIP on the edge's middle: 2 (46, 6); 3 (42, 5); 5-6 (44, 31) on the sunk edge over the wood; 7 (44, 23).
_HXN_C = """
......oo.....
.....oleo....
.....olleo...
.....ommleo..
..ooommmleo..
.ohMlmmmmmeo.
.ollmmmmmmeo.
.ommmmmmmmmeo
.obssbobbmmeo
..oohMoobbbeo
...ohMo.oobeo
...oohMo..oo.
....ohMo.....
....ohMo.....
.....ohMo...."""
_N_ARC5 = """
pqqq..........
.pppqqq.......
..pppppqq.....
...ppppppq....
....ppppppq...
....pppppppq..
.....ppppppq..
.....pppppppq.
.....pppppppq.
.....ppppppppq
.....ppppppppq
.....ppppppppq
.....ppppppppq
......ppppppp.
.......pppp...
........pp...."""
_N_SLIT3 = 'fffff'
_N_CHIP3 = 'yy\nzf'                 # a chip: its light row over its shaded row, a dark bark corner (S r3's _CHIP3)
_N_CHIP3R = 'yy\nfz'
# round 3 is kept as AXE_N_R3 (on grids_f THRUST_AXE_N_R3) for the record and as round 4's context in the critic's views;
# AXE['N'] is round 4, just below it
AXE_N_R3 = [
    AXE_N_R2[0], AXE_N_R2[1],   # 0-1 (grids_f: the fist and the cuff a step down)
    dict(origin=(37, 0), back=_put(11, 17, [(_HXN, 0, 0)] + _steps(1, 13, 4, 0)), front=None,
         tip=(46, 6), smear=None),   # 2
    dict(origin=(32, 0), back=_put(13, 16, [(_HXN_C, 0, 0)] + _steps(5, 15, 1, 0)), front=None,
         tip=(42, 5), smear=None),   # 3
    AXE_N_R2[4],   # 4
    dict(origin=(34, 21), back=_put(14, 19, [(_HXN_B_SUNK, 3, 3), (_N_SLIT3, 7, 12), (_N_CHIP3, 11, 0), (_N_CHIP3, 12, 15)]
                                    + _steps(4, 8, 2, 0) + _steps(3, 10, 2, 0) + _steps(2, 12, 3, 0) + _steps(1, 15, 1, 0)
                                    + _steps(0, 16, 3, 0)), front=None,
         tip=(44, 31), smear=(27, 11, _N_ARC5, 'back')),   # 5
    dict(origin=(34, 17), back=_put(14, 24, [(_HXN_B_SUNK, 3, 7), (_N_SLIT3, 7, 16), (_N_CHIP3, 11, 0), (_N_CHIP3R, 6, 3),
                                             (_N_CHIP3, 12, 22)]
                                    + _steps(4, 12, 2, 0) + _steps(3, 14, 2, 0) + _steps(2, 16, 3, 0) + _steps(1, 19, 1, 0)
                                    + _steps(0, 20, 2, 0)), front=None,
         tip=(44, 31), smear=None),   # 6
    dict(origin=(36, 16), back=_put(12, 15, [(_HXN_B, 1, 0)] + _steps(2, 5, 2, 0) + _steps(1, 7, 6, 0) + _steps(0, 13, 2, 0)),
         front=None,
         tip=(44, 23), smear=None),   # 7
]


# ==================================================================================================================
# THE AXE FACING N, ROUND 4, a TARGETED round on frames 5 and 6 only (P1 B4; round 3's critics: A 5.5, nothing blocking;
# B 5.0, BLOCKING the smear on 5: thickest mid-arc with a dark outer rim and narrowing into the head, in grey and at night a
# crescent moon or a sickle over her head; both: at 1x the slit merges with the stump's dark side, so the bit looks lodged
# on the rim, and the chips are specks). Frames 0-4 and 7 are round 3's entries unchanged (and grids_f's body table is
# round 3's); the coordinator's round 4 rulings, typed by hand at _HXN's size, the same stand:
#   - THE SMEAR (5, z TOP, _N_WEDGE5): a WEDGE, a fan off the head, never a crescent: widest AT the head, along its whole
#     upper-left edge from the poll (row 22, over it) down to the top of the beard by the handle (row 28), 6-7 px across,
#     the head's and the handle's outline left between them; tapering in straight edges back to a 1 px tip over the right
#     of her crown (27, 23). Nothing of it above the top of her hair (her hair's top is row 21, the wedge's row 22): the
#     part of the arc above her head is gone, so the tail lies OVER her crown (z top), as only her crown is left for it;
#     behind her (z back) her hair hid all but a sliver narrowing toward the head. Its inner (crown-side) edge straight from
#     the tip to the beard, its outer edge straight from the tip to over the poll: the two long edges do not bow (round 3's
#     both bowed the same way: a moon). One solid pale p, no rim, no strand, no dither; the head's l and e the brightest.
#   - THE BITE (5-6): _HXN_B a row higher than round 3's (its top on row 23, its rows 0-8 over the wood, 4 sunk) and the
#     cut drawn as a V in lit fresh wood (_N_BITE4, S's fixed colours): the slit f across the cut face's row 32 under the
#     bit's last row, from a px right of the handle to a px past the edge, and its point (3 px) on row 33; lit wood z on
#     both sides of it, the fresh wood y as a lip under the point, then the stump's own lit lip (rows 34-35) before its
#     dark side; lit wood z right of the bit's lower corner (rows 30-31), where the stump's dark ring sat. The handle a row
#     longer, about 1:2 from the eye to her fist under the flick's tip (on row 32 her hair's outline covers its lit edge:
#     a px of wood stays between it and the slit).
#   - CHIPS 3 x 3, wood chunks (_N_CHUNK4: the light face y up toward the light, the shaded side z, a 3 px dark bark corner
#     f; S round 4's chips): on 5 one up off the horn and one low against the stump's dark flank, on 6 one higher, one up
#     and to the left over the head and one further down the flank; all on open ground or the dark bark.
#   - THE TIP on the edge's middle over the wood: 5-6 (44, 30).
_N_BITE4 = """
......zz
.....zzz
zfffff..
zzfffzz.
.zyyyz.."""
_N_CHUNK4 = """
.yy
yzf
zff"""
_N_CHUNK4R = """
yy.
fzy
ffz"""
_N_WEDGE5 = """
.......ppppppp
pppppppppppp..
..ppppppppp...
...ppppppp....
.....ppppp....
.......pppp...
.........pp..."""
# round 4 is kept as AXE_N_R4F (on grids_f THRUST_AXE_N_R4F) for the record and as round 5's context in the critic's
# views: the name AXE_N_R4 is the PARKED working version from before the finished swing (concepts_fb.parked reads it).
# AXE['N'] is round 5, just below it
AXE_N_R4F = AXE_N_R3[:5] + [
    dict(origin=(34, 19), back=_put(14, 21, [(_HXN_B_SUNK, 3, 4), (_N_BITE4, 6, 11), (_N_CHUNK4, 11, 0), (_N_CHUNK4R, 11, 17)]
                                    + _steps(4, 9, 2, 0) + _steps(3, 11, 2, 0) + _steps(2, 13, 3, 0) + _steps(1, 16, 2, 0)
                                    + _steps(0, 18, 3, 0)), front=None,
         tip=(44, 30), smear=(27, 22, _N_WEDGE5, 'top')),   # 5
    dict(origin=(34, 14), back=_put(14, 30, [(_HXN_B_SUNK, 3, 9), (_N_BITE4, 6, 16), (_N_CHUNK4, 10, 0), (_N_CHUNK4R, 5, 4),
                                             (_N_CHUNK4, 11, 27)]
                                    + _steps(4, 14, 2, 0) + _steps(3, 16, 2, 0) + _steps(2, 18, 3, 0) + _steps(1, 21, 2, 0)
                                    + _steps(0, 23, 3, 0)), front=None,
         tip=(44, 30), smear=None),   # 6
] + AXE_N_R3[7:]   # 7


# ==================================================================================================================
# THE AXE FACING N, ROUND 5, the last TARGETED round on frames 5 and 6 only (P1 B4; round 4's critics: A 5.5, BLOCKING the
# wedge on 5: as a still a grey kerchief or hood on her hair, in grey fused with the steel into one oversized cleaver; B
# 5.5, nothing blocking, the wedge a kerchief corner or a flag as a still; both: at 1x the V and the fresh wood a 2-4 px
# tan smudge on the top's right edge, the chips pale specks). Frames 0-4 and 7 are round 4's entries unchanged (round 3's,
# and grids_f's body table is round 3's); the coordinator's round 5 rulings, typed by hand at _HXN's size, the same stand:
#   - NO SMEAR on 5. Every N smear drew a misread (round 2 a rake, round 3 a crescent moon, round 4 a kerchief): from
#     behind the only room for one is over her hair, where any pale shape reads as something worn. The hit is carried by
#     the 3 px drop, the bob's flick, the free arm swinging out, the rolled head and the leaning handle; no motion arc
#     (frame 5 does not read as the axe resting).
#   - THE BITE (5-6), the head and the handle where round 4 put them: the cut a darker V (_N_BITE5), the slit f a px wider
#     where it meets the bit (row 32, columns 41-46, a px right of the handle to past the bit's outline; round 4's 41-45)
#     over its 4 px point (row 33; round 4's 3 px); lit wood z only where the stump's own top is dark (between the handle
#     and the slit, each side of the point, and right of the bit's lower corner on rows 30-31); no pale y lip: under the
#     point the stump's own lit lip (rows 34-35) before its dark side.
#   - CHIPS 3 x 2 wood SLIVERS (_N_SLIVER5: a lit face z on top, the underside u, a dark end f; S's and the hoe's fixed
#     browns, no pale yellow), darker than the light ground: on 5 one up off the horn and one against the stump's dark
#     flank, on 6 one higher, one up and to the left over the head and one further down the flank.
#   - THE TIP on the edge's middle over the wood: 5-6 (44, 30).
_N_BITE5 = """
......zz
.....zzz
zffffff.
.zffffz."""
_N_SLIVER5 = 'zzf\nuuf'
_N_SLIVER5R = 'fzz\nfuu'
AXE['N'] = AXE_N_R4F[:5] + [
    dict(origin=(34, 19), back=_put(14, 21, [(_HXN_B_SUNK, 3, 4), (_N_BITE5, 6, 11), (_N_SLIVER5, 11, 0),
                                             (_N_SLIVER5R, 11, 18)]
                                    + _steps(4, 9, 2, 0) + _steps(3, 11, 2, 0) + _steps(2, 13, 3, 0) + _steps(1, 16, 2, 0)
                                    + _steps(0, 18, 3, 0)), front=None,
         tip=(44, 30), smear=None),   # 5
    dict(origin=(34, 14), back=_put(14, 29, [(_HXN_B_SUNK, 3, 9), (_N_BITE5, 6, 16), (_N_SLIVER5, 10, 0),
                                             (_N_SLIVER5R, 5, 4), (_N_SLIVER5, 11, 27)]
                                    + _steps(4, 14, 2, 0) + _steps(3, 16, 2, 0) + _steps(2, 18, 3, 0) + _steps(1, 21, 2, 0)
                                    + _steps(0, 23, 3, 0)), front=None,
         tip=(44, 30), smear=None),   # 6
] + AXE_N_R4F[7:]   # 7


PICK = {}
# ---- the PICK, her thrust rows 12-15 (P1 B4, pick round 1). The pick swings on the SAME thrust body as the axe (grids_f
# THRUST_<F>): today's pick sheet draws its own body rows (a higher wind-up, a lower strike than today's axe), but her
# reset thrust body already winds up over the crown and strikes down to the ground, so it serves both; the axe E and W
# body locks hold it. Measured first (LESSONS "P1 B4 pick, measured first"): Lynn's pickaxe (npc_animations, STUDY AND
# MEASURE ONLY) is a crescent 26 rows tip to tip, 3-5 px thick with its outline, its two points curving toward the
# handle, in four tones (light on the outer edge, mid, dark, the darkest on the inner edge by the handle), on a short
# handle mostly hidden in her hands; never rotated: hanging behind her, in front on the hit, lowered edge on.
#   - ONE HEAD, hand-typed per angle (no rotation but quarter turns and mirrors, STANDARD §7): side on upright
#     (_P_UP: the haft up into an eye boss, two horns arching out and drooping to points, 17 px tip to tip, 3 px of metal
#     at the eye tapering to 1 at the points; the top lit l, the underside b, the socket s, the striking point honed e);
#     its quarter turn for the strike (_P_STRIKE_E: the haft level from the fists, the head upright, the striking point
#     down into the ground); a steep view (_P_H27: the haft 1 column every 2 rows, the head across it) and a 45 degree
#     view (_P_H45), drawn over a geometric underlay of the same arch (planning only) and every pixel then typed and lit
#     by hand; the rest (_P_REST_S: _P_H45 turned twice a quarter, the striking point resting on the ground, the haft
#     up to the hands); end on (_P_END_S: the swing straight at the camera, the striking point down under the fists, a
#     narrow spike lit on its left, not a round knob). Each W/N view is its mirror relit from the top left by hand.
#   - ONE LIE through the move: the striking point (e, where the tip is) leads the swing in every frame: up and forward
#     on the wind-up, forward over the crown on 4, down into the ground on the hit.
#   - the haft lit on its left (h, a fixed colour), the metal in TOOL_PAL's s b m l e, the wood D M L (here M).
#   - the smear (frame 5): the axe's band over the same path, ended above the head's top point with the head's outline
#     kept where they meet, its last rows in the mid tone m only so the head (lit l, honed e) stays brighter than the
#     smear's end; frame 6 a short streak above the head.
#   - the fists over the handle: the front part never covers a fist; the tip on the striking point.
#   - E and W first; S and N as working versions on the axe's round 4 placements (the knot over the crown, end on at
#     the hit).


# side on, upright (E 4): the haft up into the eye boss, the striking point (e) at the right, forward
_P_UP = """
.......oooo......
.....oolllmoo....
...oollmmmmmmoo..
..ollbbbbbbbbmmo.
.olbboosssoobbmo.
olboo.ohMo..oobmo
omo...ohMo....oeo
.o....ohMo.....o."""
_P_UP_W = """
......oooo.......
....oolllmoo.....
..oollmmmmmmoo...
.ollbbbbbbbbmmo..
.olbboosssoobbmo.
olboo..ohMo.oobmo
oeo....ohMo...omo
.o.....ohMo....o."""
# the strike side on (E 5-6): _P_UP a quarter turn clockwise, relit: the haft level from the left into the socket, the
# head upright, its convex back to the right, the upper horn lit on its left, the striking point down into the ground
_P_STRIKE_E = """
.oo.....
olmo....
.olmo...
..olmo..
..olmo..
...olmo.
oooolmo.
hhhslmbo
MMMsmmbo
ooosmbbo
...ombbo
...ombo.
..ombbo.
..ombo..
.ombbo..
oeboo...
.oo....."""
_P_STRIKE_W = """
.....oo.
....olmo
...olmo.
..olmo..
..olmo..
.olmo...
.olmoooo
olmmshhh
olmmsMMM
olmbsooo
ommbo...
.ombo...
.ombbo..
..ombo..
..ommbo.
...oobeo
.....oo."""
# the haft steep (1 column every 2 rows) down and right out of the eye (E 1-3, N 2-3): the head across it, the
# striking point up and right (leading the swing), the back point down and left
_P_H27 = """
......ooooooo...
.....olllllmmoo.
....olmmmmmmbbeo
...olmmmbbbboooo
..olmmbbssoo....
.olmbboohMo.....
olmboo.ohMo.....
ombo....ohMo....
omo.....ohMo....
.o.......ohMo..."""
_P_H27_W = """
...ooooooo......
.oollllllmo.....
oelmmmmmmmbo....
oooobbbbmmmbo...
....oossbbmmbo..
.....ohMoobbmmo.
.....ohMo.oobmmo
....ohMo....obmo
....ohMo.....omo
...ohMo.......o."""
# 45 degrees, the haft down and right out of the eye (N 1 and 4): the striking point up and right
_P_H45 = """
.........oooo.
......ooollleo
....oolllmbboo
...olmmmbboo..
..olmmmbbo....
..olmmbbso....
.olmbbsso.....
.olbbohMo.....
olbbo.ohMo....
olbo...ohMo...
omo.....ohMo..
omo......ohMo.
.o........ohMo"""
_P_H45_W = """
.oooo.........
oelllooo......
oobbmllloo....
..oobbmmmmo...
....obbmmmmo..
....osbbmmmo..
.....ossbbmmo.
.....ohMobbmo.
....ohMo.obbmo
...ohMo...obmo
..ohMo.....omo
.ohMo......omo
ohMo........o."""
# the rest (0 and 7): _P_H45 turned twice a quarter and relit: the haft up and left to the hands, the striking point
# resting on the ground at the lower left, the back point raised up and right; the inner edge (toward the haft) lit
_P_REST_S = """
ohMo........o.
.ohMo......olo
..ohMo.....omo
...ohMo...olbo
....ohMo.olbbo
.....ohMolbbo.
.....osslmmbo.
....oslmmmbo..
....olmmmbbo..
..oolmmmmbo...
oollmmbboo....
oebbbooo......
.oooo........."""
_P_REST_N = """
.o........ohMo
olo......ohMo.
omo.....ohMo..
olbo...ohMo...
olbbo.ohMo....
.olbbohMo.....
.olmmbsso.....
..olmmmbso....
..olmmmbbo....
...olmmmmboo..
....oollmmbboo
......ooobbbeo
.........oooo."""
# end on (S and N 5-6): the swing straight at the camera; the eye in the fists, the striking point down under them, a
# narrow spike lit on its left
_P_END_S = """
olmmbo
olmmbo
.olmbo
.olmbo
..olbo
..oeo.
..oeo.
...o.."""
# the haft's end under the fist at rest, closed by a cap of outline (E 0)
_CAP = 'o'
# the haft run on 2 px from the fist to the strike head (E 5-6)
_HAFT2 = """
oo
hh
MM
oo"""
# the smears: the axe's bands over the same paths (the axe's own hand-typed rows), side on ended above the head's top
# point (the head's outline kept where they meet) with its last five rows retyped in the mid tone only, so the head stays
# brighter than the smear's end
_PE_SMEAR5 = '\n' + '\n'.join(C.part(_E_SMEAR5)[:33] + """
..............mmmmm
..............mmmmm
.............mmmmmm
.............mmmmmm
..............mmmmm""".strip('\n').split('\n'))
_PW_SMEAR5 = '\n' + '\n'.join(C.part(_W_SMEAR5)[:33] + """
mmmmm..............
mmmmm..............
mmmmmm.............
mmmmmm.............
mmmmm..............""".strip('\n').split('\n'))


# ---- pick round 2 (the coordinator's rulings on the blind round 1: S 4.0, N 4.5, E 5.0, W 5.0; hidden swing 4.5):
#   - S and N 2-6 the head END ON (one lie: the swing plane never twists): over the crown a 5 px wedge, the lit point up, a
#     3 px eye, the back point hidden by the hair (_P_WEDGE); 4 dropped behind the crown as it tips back
#   - S 5-6 the hands at the BELLY (grids_f THRUST_S 5-6 hold the ready grip's knot), the head end on biting the ground in
#     front of her left boot (off the gap between the boots, so nothing runs down between the legs) (_P_BITE_S: the eye, the wedge, a dark slit on the ground line, the point 2 px under it)
#   - E/W 5-6 the handle tilted about 30 degrees down from the fists into the bite (_P_BITE_E: _P_H27 given a quarter turn
#     and a mirror, every pixel retyped and relit by hand), the point 2 px under the ground line with a dark slit; the smear's
#     last third 3-5 px and stopped clear of the head's top point, in m only (the head brighter)
#   - E/W 4 the head tilted back (_P_H27 on a haft leaning back from the fists): lopsided, the striking point leading
#   - N 5-6 no head at the hip: a stub of handle from her fist in behind her, the smear head-wide behind the hair
# end on, over the crown (S and N 2-4): the striking point up, lit and honed, a 5 px wedge over a 3 px eye on the haft
_P_WEDGE = """
...o...
..oeo..
..olo..
.olmbo.
.olmbo.
olmmmbo
oosssoo
..ohMo.
..ohMo."""
# end on, biting (S 5-6): the haft down from the knot at the belly, the eye, the wedge down through a dark slit on the
# ground line, the point 2 px under it in shade
_P_BITE_S = """
..ohMo...
..ohMo...
..ohMo...
..ohMo...
.oosssoo.
.olmmmbo.
..olmbo..
..olmbo..
...olo...
ooooboooo
...oso...
...oso..."""
# side on, biting (E 5-6): the haft from the fists down and right at about 27 degrees into the eye, the head square to
# it, the back point up and right, the striking point down and back under the ground line; round 3: the slit a dark 2 px
# gap in the ground line beside the point, a px clear of the head's outline (round 2's run of outline through the head
# read as part of it), the box a column wider for it
_P_BITE_E = """
.......oo..
.......olo.
.......olo.
.o.....olmo
.hoo..olmbo
.Mhhooolmbo
.oMMhhslmbo
..ooMMslmbo
....oommmbo
.....ommbbo
....ommbbo.
....ombbo..
oo.ombbo...
..ombboo...
.oebso....."""
_P_BITE_W = """
..oo.......
.olo.......
.olo.......
olmo.....o.
olmbo..ooh.
olmbooohhM.
olmbshhMMo.
olmbsMMoo..
olmmmoo....
ollmmo.....
.ollmmo....
..ollmo....
...olbmo.oo
...oobbmo..
.....osbeo."""


# ---- pick round 3 (the coordinator's rulings on the blind round 2: S 4.0, E 5.0, W 5.0, N 3.5; hidden swing 3.5):
#   - E/W 3 (lock polish: 2-4 read as a hold): the head BACK AND DOWN behind her shoulders, hanging at the end of a near
#     level handle (the strike drawing turned upside down and relit: the honed striking point up, leading the swing up
#     and over on 4; the back point down at her shoulders), the torso a px further back (grids_f THRUST_PICK_E/W 3)
#   - E/W 5: the smear faded from its tail (the first rows broken, l and m), its end clear of the head
#   - E/W 5-6: the ground slit a dark 2 px gap in the ground line beside the point, clear of the head's outline (round 2's
#     run of outline through the head read as part of it); E/W 6 no streak (a detached tick)
# hanging behind her (E 3): _P_STRIKE_W upside down (the haft level from the right into the socket, the convex back to
# the left), relit from the top left: the striking point up and honed, the haft's lit edge on top
_P_HANG_E = """
.....oo.
...oobeo
..olmbo.
..olbo..
.olbbo..
.olbo...
olmbo...
olmbsooo
olmmshhh
olmmsMMM
.olmoooo
.olmo...
..olmo..
..olmo..
...olmo.
....olmo
.....oo."""
# its mirror (W 3), relit: _P_STRIKE_E upside down, the haft from the left, the striking point up at the left
_P_HANG_W = """
.oo.....
oeboo...
.olbbo..
..olbo..
..olbbo.
...olbo.
...olmbo
ooosmbbo
hhhsmmbo
MMMslmbo
oooolmo.
...olmo.
..olmo..
..olmo..
.olmo...
olmo....
.oo....."""
# the haft from the eye up a row into her fist at the back of her head, laid over the hair's back strip (the fist holds
# it there): E 3's front rows, 3 columns. W 3 needs none: the frame's edge sets its head 2 px nearer her, its own haft
# stub reaching the fist
_P_HANG_HAFT = """
..o
.oh
ohM
hMo
Mo.
o.."""


def _mirror_parts(w, parts):
    """E's placements in a box w wide, placed for W: each part at the mirrored column (a head swapped for its own W
    drawing, typed by hand above; the haft's rows keep the lit edge on their left). Only places, draws nothing"""
    W_OF = {_P_UP: _P_UP_W, _P_STRIKE_E: _P_STRIKE_W, _P_H27: _P_H27_W, _P_H45: _P_H45_W, _P_REST_S: _P_REST_N,
            _HAFT2: _HAFT2, _H: _H, _CAP: _CAP, _P_BITE_E: _P_BITE_W}
    out = []
    for text, x, y in parts:
        pw = len(C.part(text)[0])
        out.append((W_OF[text], w - x - pw, y))
    return out


# ---- E (side on, facing right; the swing clockwise on screen)
#    0 rest: the striking point on the ground by her front toe, the haft up and back into her fist at the hip
#    1 lift: the haft steep past her head on the near side, the head up behind the crown, the striking point up and
#      forward
#    2-3 wind-up: the head up and back over her head (back part), the haft steep into her fists behind the head; 3 a px
#      lower with the fists a px back
#    4 the start of the strike: the fists lead (in front of the bust), the head trails above the crown upright on a steep
#      haft, the striking point forward; three rows of the haft in front over the collar just above the fists
#    5 the hit: the haft level out of the low fist, the head upright, the striking point down into the ground ahead of her;
#      the smear from over the crown down the front, ended above the head's top point
#    6 follow-through: a px higher with the body; a short streak above the head
#    7 recovery: the rest a px lower with the fist
_PE = {
    0: ((32, 47), 14, 14, [(_CAP, 2, 0), (_P_REST_S, 0, 1)], [], 'front', (33, 59)),
    1: ((8, 11), 19, 23, [(_P_H27, 0, 0), (_H, 9, 10)] + _steps(10, 11, 12, 1, 2), [], 'front', (22, 13)),
    2: ((2, 5), 17, 19, [(_P_H27, 0, 0), (_H, 9, 10)] + _steps(10, 11, 8, 1, 2), [], 'back', (16, 7)),
    # round 3: hanging behind her shoulders on a near level haft, the striking point up (lock polish)
    3: ((0, 18), 10, 17, [(_P_HANG_E, 0, 0)], [(_P_HANG_HAFT, 7, 5)], 'back', (6, 19)),
    4: ((10, 4), 26, 36, [(_P_H27, 0, 0), (_H, 9, 10)] + _steps(10, 11, 25, 1, 2),
        [(_H, 20, 31), (_H, 20, 32), (_H, 21, 33)], 'back', (24, 6)),
    5: ((37, 49), 11, 15, [(_P_BITE_E, 0, 0)], [], 'front', (40, 62)),
    6: ((37, 49), 11, 15, [(_P_BITE_E, 0, 0)], [], 'front', (40, 62)),
    7: ((32, 49), 14, 13, [(_P_REST_S, 0, 0)], [], 'front', (33, 60)),
}
# round 2: the band's last third 3-5 px, in m only, stopped 3 rows clear of the head's top point (the axe's rows 0-25, then
# rows 26-38 retyped by hand)
_PE_SMEAR5B = '\n' + '\n'.join(C.part(_E_SMEAR5)[:26] + """
................mmm
................mmm
................mml
................mml
...............mmml
...............mmml
...............mmml
..............mmmmm
..............mmmmm
..............mmmmm
.............mmmmm.
.............mmmmm.
..............mmm..""".strip('\n').split('\n'))
_PW_SMEAR5B = '\n' + '\n'.join(C.part(_W_SMEAR5)[:26] + """
mmm................
mmm................
lmm................
lmm................
lmmm...............
lmmm...............
lmmm...............
mmmmm..............
mmmmm..............
mmmmm..............
.mmmmm.............
.mmmmm.............
..mmm..............""".strip('\n').split('\n'))
# round 3 (the critic: a crisp unfaded mid-tone band read as a bowstring): the same path, the light l coming in along the
# outside through the middle third only, the last third m (the head brighter), its end narrowing to a px 4 rows clear of
# the head's top point; typed row by row. Its start was broken into single m pixels with gaps; the round 3 critic read
# that as a dotted line, so before the lock its gaps were filled (only m added, every pixel kept: the axe's own 1-2 px
# staircase, rows 0-11), one continuous band from its tail
_PE_SMEAR5C = """
mmm................
...mm..............
.....mm............
.......mm..........
.........m.........
..........m........
...........m.......
............m......
............m......
.............m.....
.............m.....
..............m....
..............mm...
..............mm...
...............mm..
...............ml..
...............mm..
................ml.
................ml.
................mm.
................ml.
.................ml
.................ml
.................ml
................mml
................mml
................mml
................mml
...............mmml
...............mmmm
...............mmmm
..............mmmm.
..............mmmm.
.............mmmm..
.............mmm...
..............mm...
..............m...."""
_PW_SMEAR5C = '\n' + '\n'.join(r[::-1] for r in C.part(_PE_SMEAR5C))
# round 3: no streak on 6 (round 2's detached 1x4 tick read as a stray)
_PE_SMEAR = {5: (28, 7, _PE_SMEAR5C, 'top')}
_PW_SMEAR = {5: (2, 7, _PW_SMEAR5C, 'top')}
# W 3 typed for W (no mirror): the frame's edge puts the hanging head 2 px nearer her than E's mirror, its own haft stub
# straight into her fist (x 39), a row higher than E's (her W fist's lowest skin row is 25)
_PW_OWN = {3: dict(origin=(40, 17), back=_P_HANG_W, front=None, tip=(41, 18), smear=None)}


def _side(spec, smears, mirror=False, own=None):
    """one facing's 8 entries from its placements: the main part ('back' or 'front') and any front rows over the body;
    own: {frame: entry} typed for this facing as it stands"""
    out = []
    for k in range(8):
        if own and k in own:
            out.append(own[k])
            continue
        (x0, y0), w, h, main, over, z, tip = spec[k]
        if mirror:
            x0, main, over, tip = 50 - x0 - w, _mirror_parts(w, main), _mirror_parts(w, over), (49 - tip[0], tip[1])
        g = _put(w, h, main)
        o = _put(w, h, over) if over else None
        back, front = (g, o) if z == 'back' else (None, g)
        out.append(dict(origin=(x0, y0), back=back, front=front, tip=tip, smear=smears.get(k)))
    return out


PICK['E'] = _side(_PE, _PE_SMEAR)
# ---- W: E's placements mirrored about her axis (x' = 49 - x; her own W fists sit there), the heads the hand-relit W
#    drawings, the haft's steps mirrored
PICK['W'] = _side(_PE, _PW_SMEAR, mirror=True, own=_PW_OWN)

# ---- pick round 3, facing S and N (the coordinator's rulings on the blind round 2; every grid typed by hand). Round 3's
#   verdict (blind: S 4.5, N 4.0, both BLOCKING: 2-4 an ornament or small hook over the crown, S5's smear a bow stave,
#   N5's band a halo or helmet): S and N are PARKED at round 3 as working versions (the coordinator: front and back tool
#   swings plateau on both tools); they come back in a dedicated drill with the critic's fixes (LESSONS, P1 B4 pick r3)
#   - 2-4 (BLOCKING: an end-on wedge centred over the ring of hands read as a finial on her head): the head slanted over
#     her left shoulder (facing S screen right, facing N screen left) on a handle leaning out of the knot, seen
#     foreshortened and lopsided: the eye on the handle's top, the leading horn curving up and out to a honed point that
#     droops, HIGHER than the eye; the back horn a short stub drooping on the other side (_P_WIND_S, its relit mirror
#     _P_WIND_N). The head travels every frame: 2 the handle a column every 2-3 rows; 3 (the top of the wind-up) the head
#     2 px further over the shoulder and a row lower as the body rises, the handle at 45 degrees; 4 the knot drops 2 px
#     (the hands lead) and the head trails back over the crown on a near upright handle
#   - S 5-6 (BLOCKING, the first fix: a handle straight down from the belly to a dark tip read as an arrow or a stake): the
#     handle runs down and right at 45 degrees from the belly hands (grids_f THRUST_PICK_S) into a new foreshortened head
#     with BOTH horns showing (_P_FORE_S: a drooping ^ seen from its convex face, 9 px of metal across, the socket at its
#     apex where the handle comes in), landing in front of her left boot; lopsided: the back horn droops to the boot's
#     top, the striking horn a row lower and longer, honed, its point under the ground line in shade; a dark 2 px slit in
#     the ground line beside the point, a px clear of the head; 2 dark dirt chips (outline o, so they never recolour and
#     need no outline of their own) thrown up from the bite on 5, falling on 6; no streak on 6
#   - S 5 (BLOCKING: the smear bowed past the hair and swelled at the bottom, a scythe brighter than the head): one band
#     from where the head was on 4, broken at its tail, running straight down beside the hair (x 38-40), the light l only
#     along its outside through the middle, ending in the mid tone m 6 rows above the head, which stays the brightest
#   - N 5 (BLOCKING: a narrow cone out of the crown read as a horn or antenna): a band 5 rows tall and head wide over the
#     crown behind the hair, broken and faint at its top, brightest (l) at the hairline; the handle stub already goes in
#     behind her from her fist; no tick on 6
# the wind-up head facing S (2-4): the eye over the handle (the socket s where it comes in from below), the leading horn up
# and right, its honed point drooping (e), the back horn a short stub drooping at the left
_P_WIND_S = """
.........ooo..
.......oollmo.
......olmbbbeo
...ooolmbooooo
..olllmbo.....
.olmbbsbo.....
olbbooso......
oboo..........
oo............"""
# its mirror facing N (the head over her left shoulder, screen left), relit from the top left by hand
_P_WIND_N = """
..ooo.........
.ollloo.......
oebbbmlo......
ooooolmbooo...
.....olmmllo..
.....obsbbmlo.
......osoobblo
..........oobo
............oo"""
# 4, the head coming back over toward the camera: a px shorter each way (nearer end on), the same lie
_P_WIND_S4 = """
........ooo.
......oollmo
.....olmbbeo
..ooolmboooo
.olllmbo....
olmbbsbo....
obbooso.....
ooo........."""
_P_WIND_N4 = """
.ooo........
ollloo......
oebbmlo.....
oooolmbooo..
....olmmllo.
....obsbbmlo
.....osoobbo
.........ooo"""
# the hit facing S: a drooping ^ seen from its convex face, 9 px of metal across, the socket at the apex where the 45
# degree handle comes in from the upper left, the arch lit along its top; the back (left) horn drooping to a point over
# the boot, the striking (right) horn a row lower and longer, honed (e) at the ground line, its point under it in shade
_P_FORE_S = """
....ooo....
...osslo...
..olmmmlo..
.olmbbbmlo.
olbooooobmo
omo.....obo
oo......oeo
........oso
.........o."""
# the slit: a dark 2 px gap in the ground line, a px clear of the striking point's outline
_P_SLIT = """
oo"""
# S 5's smear: from where the head was on 4 (over the crown, a little right), its tail broken into single m pixels,
# curving out to beside the hair, then straight down at x 38-41, widening 1, 2, 3 to 4 px, a 1 px l streak along its
# outside over its middle rows only (y 22-33; a full-length light edge read as a pole), then in m only, narrowing to its
# end at y 46, clear of the head
_PS_SMEAR5 = """
.m..........
............
...m........
............
.....m......
.....m......
......m.....
......m.....
.......m....
.......mm...
........m...
........mm..
........mm..
........mmm.
........mmm.
........mmm.
........mmml
........mmml
........mmml
........mmml
........mmml
........mmml
........mmml
........mmml
........mmml
........mmml
........mmml
........mmml
........mmm.
........mmm.
........mmm.
........mmm.
........mmm.
........mmm.
........mmm.
........mm..
........mm..
........mm..
........m...
........m...
........m..."""
# ---- S (the PARKED round 3 working version, kept as PICK_S_R3 on grids_f THRUST_PICK_S_R3 once the finished S, at the
#    end of this file, replaced it): 0 and 7 the striking point on the ground right of her left boot, the haft up into the knot;
#    1 the heft up across her left arm, the head beside her hair (45 degrees); 2-4 the wind-up slanted over her left
#    shoulder (round 3); 5 the hit in front of her left boot from the belly hands, the smear straight down beside the
#    hair; 6 a px higher with the body, the head held in the bite, a chip falling
PICK_S_R3 = [
    dict(origin=(28, 49), back=None, front=_P_REST_S, tip=(29, 60), smear=None),   # 0
    dict(origin=(29, 26), back=None, front=_put(19, 17, [(_P_H45_W, 5, 0)] + _steps(4, 13, 4, -1)),
         tip=(35, 27), smear=None),   # 1
    # 2: the knot's top outline on y 10; the handle up out of it leaning a column every 2 rows into the socket, the head
    #    over her left shoulder at (21, 0); its parts laid handle first, the head over it
    dict(origin=(21, 0), back=_put(14, 11, [(_H, 2, 10), (_H, 2, 9), (_H, 3, 8), (_H, 4, 7), (_P_WIND_S, 0, 0)]),
         front=None, tip=(33, 2), smear=None),   # 2
    # 3: the body a px higher (the knot's top on y 9), the head 2 px further over the shoulder and a row lower, the handle
    #    at 45 degrees into the knot's right side
    dict(origin=(21, 0), back=_put(16, 12, [(_H, 4, 11), (_H, 5, 10), (_H, 6, 9), (_H, 7, 8), (_P_WIND_S, 2, 1)]),
         front=None, tip=(35, 3), smear=None),   # 3
    # 4: the knot drops 2 px (its top on y 11), the head trails back over the crown, a px shorter each way, the handle
    #    near upright
    dict(origin=(20, 0), back=_put(12, 12, [(_H, 3, 11), (_H, 3, 10), (_H, 4, 9), (_P_WIND_S4, 0, 2)]),
         front=None, tip=(30, 4), smear=None),   # 4
    dict(origin=(24, 52), back=None, front=_put(17, 12, [(_H, 1, 0), (_H, 2, 1), (_H, 3, 2), (_P_FORE_S, 1, 3),
                                                         (_P_SLIT, 13, 9), ('\noo', 13, 5), ('\no', 15, 7)]),
         tip=(34, 61), smear=(30, 6, _PS_SMEAR5, 'top')),   # 5
    dict(origin=(24, 51), back=None, front=_put(17, 13, [(_H, 0, 0), (_H, 1, 1), (_H, 2, 2), (_H, 3, 3), (_P_FORE_S, 1, 4),
                                                         (_P_SLIT, 13, 10), ('\no', 15, 8), ('\no', 16, 10)]),
         tip=(34, 61), smear=None),   # 6
    dict(origin=(28, 50), back=None, front=_P_REST_S, tip=(29, 61), smear=None),   # 7
]
# round 2, N 5-6: no head at the hip. A stub of handle leaves her left fist in behind her; the head lands end on in front
# of her (away from the camera), hidden by her body (_P_HID_N, the eye and wedge of _P_BITE_S: the tip at its point, where
# hitFx throws its chips); the smear head-wide behind the hair, seen only over the crown
_P_HID_N = '\n' + '\n'.join(C.part(_P_BITE_S)[4:9])
# round 3, N 5 (BLOCKING: round 2's narrow cone out of the crown read as a horn or antenna): a band head wide over the
# crown, 5 rows tall over its top (y 15-19), behind the hair (z back), faint at its top (a short run of m: gaps there
# read as teeth, a saw), widening and brightest (l) at the hairline; its last two rows run on behind the hair, so only their ends show where the dome falls
# away; typed row by row over the crown's outline
_N_SMEAR5P = """
........mmmm........
.....mmmmmmmmmm.....
...mmmmmmmmmmmmmm...
..mmmmllllllllmmmm..
.mmllllllllllllllmm.
mlllllllllllllllllll
llllllllllllllllllll"""
# ---- N (the PARKED round 3 working version, kept as PICK_N_R3 on the shared THRUST_N once the finished N replaced it;
#    from behind, every part the BACK part, her body hides what it covers): 0 and 7 the striking
#    point on the ground behind her boots, the back point raised past her left side; 1 her left fist past her outline,
#    the head beside her (45 degrees); 2-4 the wind-up slanted over her left shoulder (screen left), S's placements
#    mirrored about her axis (x' = 47 - x), the heads the hand-relit N drawings (round 3); 5 her left arm's hit, the head
#    landing hidden in front of her, the handle stub going in behind her from her fist, the band over the crown; 6 a px
#    higher with the body, no tick
PICK_N_R3 = [
    dict(origin=(7, 48), back=_P_REST_N, front=None, tip=(19, 59), smear=None),   # 0
    dict(origin=(0, 31), back=_P_H45, front=None, tip=(12, 32), smear=None),   # 1
    dict(origin=(13, 0), back=_put(14, 11, [(_H, 8, 10), (_H, 8, 9), (_H, 7, 8), (_H, 6, 7), (_P_WIND_N, 0, 0)]),
         front=None, tip=(14, 2), smear=None),   # 2
    dict(origin=(11, 0), back=_put(16, 12, [(_H, 8, 11), (_H, 7, 10), (_H, 6, 9), (_H, 5, 8), (_P_WIND_N, 0, 1)]),
         front=None, tip=(12, 3), smear=None),   # 3
    dict(origin=(16, 0), back=_put(12, 12, [(_H, 5, 11), (_H, 5, 10), (_H, 4, 9), (_P_WIND_N4, 0, 2)]),
         front=None, tip=(17, 4), smear=None),   # 4
    dict(origin=(14, 49), back=_put(16, 7, [(_H, 0, 0), (_H, 1, 1), (_H, 2, 2), (_H, 3, 3), (_P_HID_N, 7, 1)]), front=None, tip=(25, 55),
         smear=(14, 15, _N_SMEAR5P, 'back')),   # 5
    dict(origin=(14, 48), back=_put(16, 7, [(_H, 0, 0), (_H, 1, 1), (_H, 2, 2), (_H, 3, 3), (_H, 4, 4), (_P_HID_N, 7, 1)]), front=None, tip=(25, 54),
         smear=None),   # 6
    dict(origin=(7, 48), back=_P_REST_N, front=None, tip=(19, 59), smear=None),   # 7
]


HOE = {}
# ---- the HOE, her thrust rows 12-15 (P1 B4, hoe round 1; S and N parked at it; E and W redrawn in round 2, below).
# Measured first (LESSONS "P1 B4 hoe, measured first"): Sun
# Haven's hoeing (npc_animations/Vivi_Hoe.gif, an in-game capture at about 2.5x; STUDY AND MEASURE ONLY) shows the blade as
# a flat plate seen on its face, hanging off the end of the handle at about a right angle, about a quarter of her height,
# never rotated as a stamp; the swing is rest (the plate standing on the ground ahead), lift (the plate at face height in
# front), overhead (the plate behind the crown), the chop (the hands at the waist, the handle about 20-25 degrees down, the
# plate upright on the ground ahead, its edge on the ground line), a long hold in the ground, then the soil turns; no smear
# and no flying dirt on the figure. Today's hoe (toolfx.js TOOL_ART.hoe and hoe_f, farmer_hoe.json) is its own body drawing
# (its wind-up lower than the pick's, its strike at the hands' height angled 28-32 degrees down), at the same 8 frames and
# timing as the axe and the pick.
#   - THE BODY: the pick's own tables (grids_f THRUST_HOE_<F> = THRUST_PICK_<F>: E and W frame 3 the torso a px further
#     back, S 5-6 the hands at the belly), the shared THRUST_N facing N; the shared tables are untouched
#   - ONE BLADE, at one size (a flat plate 7 px wide at its edge and 6 deep, on a 2 px gooseneck, about 9 x 10 with its
#     outline), hung off the END of the handle, never centred on it: drawn once on the chop (_HB27: the handle down 27
#     degrees into the socket, the plate hanging upright under it, about 115 degrees to the handle, as Sun Haven's hoe
#     hangs on the chop; lit top left, b along its right, the edge e along the bottom), which also serves the rest; a
#     quarter turn for the lift, the wind-up and the start of the strike (_HB90: the handle up out of the fists, the plate
#     forward off its top, square to it); two quarter turns for the hang behind her shoulders (_HB180: the handle level,
#     the plate standing up off its back end); facing S and N the plate on its face (_HBF, _HBF_N: the handle in at 45
#     degrees to the middle of its top). Every view typed and relit by hand (STANDARD §7: no turn but quarter turns); a
#     nearest-neighbour turn of a level-handle drawing was printed as a planning underlay for a 27 and a 45 degree view
#     (planning only), and both were dropped: the plate tilted square to a 27 degree handle tucked under her hands like a
#     dustpan, and the 45 degree diamond on the handle read as a hammer. Each W/N view is its mirror relit by hand.
#   - THE EDGE LEADS: the plate's edge faces the way the strike will travel (up on the wind-up, forward over the crown on
#     4, down into the soil on 5); the tip sits on the edge.
#   - the handle as the axe's and the pick's: lit on its left or top (h, a fixed colour), M, in the outline; the plate in
#     TOOL_PAL's s b m l e; the fists over the handle (the front part never covers a fist).
#   - the chop (5-6): the edge 1 px under the ground line, a dark 2 px slit in the ground line beside it a px clear of the
#     plate, 2 px soil clods (outline o) thrown up from the bite on 5 and falling on 6; the smear on 5 one tapered band over
#     the travelled path, head-wide over its last third, in m with the l along its outside in the middle third only, ending
#     on the plate's top outline so the plate (l, e) stays the brightest; continuous from its 1 px tail; no outline.


def _band(n):
    """the handle running down and right at about 27 degrees (2 columns a row), n steps: per column, top to bottom, the
    outline, the lit edge h, M, the outline (the axe's and the pick's 2 px handle, laid as a staircase). Only places the
    hand-typed 'ohMo' column n times; draws nothing new"""
    w, h = 2 * n + 2, n + 3
    g = [['.'] * w for _ in range(h)]
    for j in range(n):
        for i in (0, 1):
            for d, ch in enumerate('ohMo'):
                g[j + d][2 * j + i] = ch
    return '\n' + '\n'.join(''.join(r) for r in g)


# the chop and the rest: the handle in from the upper left at 27 degrees (its last step typed here, into the socket s, an
# outline pixel over it), a short gooseneck down from the socket, the plate hanging upright under it, narrower at the
# neck and flaring to the edge, lit on its upper left, b along its right, the edge e along the bottom
_HB27 = """
......o...
ooMMhsso..
..ooMssbo.
...oolsbo.
..olllmmbo
..olmmmmbo
.olmmmmmbo
.olmmmmbbo
.oeeeeeeeo
..ooooooo."""
_HB27_W = """
...o......
..osshMMoo
.obssMoo..
.obsloo...
ollmmmbo..
olmmmmbo..
olmmmmmbo.
olmmmmbbo.
oeeeeeeeo.
.ooooooo.."""
# the lift, the wind-up and the start of the strike: the handle up out of the fists (the frame's steps below), the
# socket on its top, a 2 px gooseneck and the plate forward off it, square to the handle: the strike's plate a quarter
# turn (flaring toward the edge as there), relit: the top row lit, the underside b, the edge e down the far side
_HB90 = """
....ooooo.
...olllleo
..olmmmmeo
.osslmmmeo
ohssmmmmeo
ohMobmmmeo
ohMoobmmeo
ohMo.obbeo
ohMo..ooo."""
_HB90_W = """
.ooooo....
oellllo...
oemmmmmo..
oemmmmsso.
oemmmmssMo
oemmmbohMo
oemmboohMo
oebbo.ohMo
.ooo..ohMo"""
# ---- hoe round 2, E and W (the rulings on the blind round 1: one angle to the handle, more handle on the chop, a smear
# from a 2 px tail, 2x2 clods): its views (_HBU, _HBK, _HBQ, _HBC), its smear and its clods are in the git history; round
# 3 (below) keeps its handle staircases


def _band_w(n):
    """_band's mirror (the handle running down and LEFT), each column still outline, h, M, outline top to bottom"""
    return '\n' + '\n'.join(r[::-1] for r in C.part(_band(n)))


def _band45(n):
    """the handle running down and right at 45 degrees (a column a row), n steps: per column, top to bottom, the outline,
    the lit edge h, M, the outline (the 'ohMo' column laid as a staircase; draws nothing new)"""
    g = [['.'] * n for _ in range(n + 3)]
    for j in range(n):
        for d, ch in enumerate('ohMo'):
            g[j + d][j] = ch
    return '\n' + '\n'.join(''.join(r) for r in g)


def _band45_w(n):
    """_band45's mirror (down and LEFT), each column still outline, h, M, outline top to bottom (lit on top)"""
    return '\n' + '\n'.join(r[::-1] for r in C.part(_band45(n)))


# the bite (round 1, kept for S and N): a dark 2 px slit in the ground line; 2 px clods in the outline letter
_SLIT = """
oo"""
_CLOD_H = """
oo"""
_CLOD_V = """
o
o"""
# the handle's end under the fist at rest, closed by a column of outline
_CAP2 = """
o
o"""


# ---- hoe round 3, E and W (the coordinator's rulings on the blind round 2: E 5.0, W 5.0 against a hidden swing at 4.5,
# BLOCKING on 2-4: the handle hidden behind her head, the plate touching her crown, 2 and 4 read as a hair bow or clip and
# 3 as a hatchet head; 1 a flag or shovel with the handle along her cheek; 5 a spade, its smear a solid crescent cut down
# the frame's edge, a scythe; the clods loose pixels; the wind-up arms only):
#   - ONE RIGID HOE, rotated, never flipped. The rest (_HB27) sets the angle: the plate's axis (neck to edge) is turned
#     about 63 degrees clockwise on screen from the handle's run out of the fists (117 degrees from its run back to them),
#     its bulk hooked back toward the fists. So held straight up, the blade points forward and UP about 27 degrees; level
#     when the handle leans 27 degrees forward (the rest's quarter turn); forward and a little down (a "7") when it leans
#     about 45 degrees forward; standing up on the handle's end when the handle is tipped 45 degrees back. Every raised
#     view is one drawing: _HBR, the plate hung forward and down off a handle leaning 45 degrees forward, and _HBT, that
#     drawing a quarter turn (STANDARD 7) relit by hand, on a handle tipped 45 degrees back; the views at the other
#     angles (a plate square to an upright handle, a diamond off a handle leaning back) were planned over the plate's
#     footprint printed as pixel coverage and a nearest-neighbour turn of _HBR (planning only, nothing kept) and dropped:
#     each read as a flag, an axe or an arrowhead at 1x
#   - 2 the wind-up: _HBR, the handle up and forward at 45 degrees out of the fists behind the crown (back part, the hair
#     hiding it from the fists to the crown), 7 lit px of it above the hair (the plate hangs 6 rows under its neck, so
#     the handle shows more than 3-4 px to keep the plate's outline 2 px clear of the crown, as measured)
#   - 3 the top of the wind-up: _HBT, the handle tipped up and back at 45 degrees behind her head, 5 steps (about 7 px)
#     of it past the back of the hair, the plate standing on its end, its outline 4 px clear of the hair
#   - 4 the start of the strike: the fists lead to her chest, the hoe still back: _HBT on the same 45 degree handle from
#     the fists, hidden behind her head and shown from under her jaw down to the fists, the plate's outline 5 px clear
#     of the hair at the back of the crown
#   - 1 the lift: the rest's view (_HB27) hung down and forward from the fist at the shoulder, the handle below the chin
#   - 5 and 6 the rest's geometry from the shared 'ready' grip at the hip (grids_f THRUST_HOE_E/W 5), so the edge bites
#     flat a px under the ground line and the plate hooks back toward her, about 10 px of handle between the fist and the
#     neck; 6 the drag: the fist 2 px back (grids_f 'hoedrag') and the blade with it at the same angle, a short furrow
#     (u) in front of it where the blade was
#   - the smear (5), built as the locked axe E/W r4 frame 5 smear: a quarter arc from above the crown over the front
#     and down toward the blade, 2-3 px through its first two thirds with uneven steps, 5-6 px over its last third with
#     the light l along its outside, split there into two uneven arcs, its outer edge curving in to end clear above the
#     handle, inside the frame
#   - the clods 3 px chunks in the game's brighter clod pair (toolfx.js HIT_FX.hoe: c #c4a27a, d #866444), thrown up from
#     the bite on 5 and falling on 6; the furrow u #6e5034 (HIT_FX.hoe's darkest)
# ---- hoe round 4, E and W (the coordinator's rulings on the blind round 3: E 5.5, W 5.0 against a hidden swing at 4.5,
# BLOCKING on 3-4 only: the blade standing upright on the handle's end read as a FLAG in E and a SPADE in W; 4's handle
# hidden behind her head, the blade sprouting from her crown; 5's smear a 1-2 px wire from 15 px over her head, a cane
# in W; the clods invisible at 1x; the furrow a stray dark chunk). 0, 1, 2, 6 and 7 as round 3 drew them (6's clods
# and furrow excepted). The wind-up is lower and shorter than the axe's, and the blade never stands on the handle:
#   - 3 is 2's "7" carried back: the same view (_HBR) on the same 45 degree handle, moved back 2 px with the fists (the
#     shoulders a px back, the knees still loaded: grids_f THRUST_HOE_E/W 3), so the blade still hangs forward and down
#     off the handle's top, its outline 2+ px clear of the hair measured diagonally (W 3 a px forward of E's mirror,
#     _HW_NUDGE below). Round 3's _HBT (the blade on its end) is retired (in the git history)
#   - 4, the start of the strike: the fists drop to her chest (the shared 'down' arm, the shoulders a px back), the
#     handle runs forward out of them nearly level, a row down every 4 columns (level, with the blade at its one size,
#     it left 3-5 px of handle in front of the fists and turned the plate 27 degrees into a rounded shield at 1x; tipped
#     a little down, as the ruling allows, the plate keeps the rest's flat edge), and the blade hangs down and a little
#     forward off its front end: _HBD, the rest view turned 13 degrees back as a whole, planned over the plate's
#     footprint turned and printed as pixel coverage (planning only) and every pixel typed and lit by hand. Nothing
#     behind her head; the fists cover the handle's back end
#   - the smear (5) starts where 4's blade was, at her chest in front of her, and sweeps down the outside of the swing
#     to the bite: no band over her head (round 3's thin top two thirds dropped); 1 px at its tail, widening unevenly to
#     5-6 px over its last third, split along the travel into two uneven strands, the light l along its outside, its
#     last rows in the mid tone m, its end cut along the handle's top a row clear, inside the frame
#   - the clods 3x2 chunks (c on top, d beneath) against the background, clear of the boot, the blade and the handle:
#     one thrown up behind the bite between the boot and the blade, one higher over the handle, both lower on 6
#   - the furrow (6) a 5 px line of u along the ground from the bite back under the dragged blade's front, a lip of c
#     over it in front of the blade (in E the frame leaves only 2-3 columns in front of the blade)
#   - the hair (grids_f THRUST_HOE_E/W 4): 4 wears the trailing key, so it lifts on 5 and settles on 6
PAL['c'] = '#c4a27a'      # round 3: a soil clod's lit tone (toolfx.js HIT_FX.hoe's brighter clod), never recoloured
PAL['d'] = '#866444'      # its dark tone
PAL['u'] = '#6e5034'      # the furrow the drag leaves (HIT_FX.hoe's darkest clod tone)
FREE_LETTERS = 'cdu'      # free pixels a tool part may leave unoutlined, as the outline o itself (clods, the furrow)

# the wind-up (2): the socket at the top of a handle running down and left at 45 degrees (lit on its upper side), a
# straight 2 px neck forward off it, and the plate hung under the neck's far end, forward and a little down: its top lit
# (l), the face m, b along the underside, the edge e down its far end
_HBR = """
..............
....ooooooooo.
...osllllllleo
..ohsbbmmmmmeo
.ohMooommmmmeo
ohMo..ommmmeo.
hMo..ommmmmeo.
Mo...ommmmbeo.
o.....oobbeo..
........ooo..."""
# its mirror (the plate hung forward and down to the LEFT, the handle running down and right, lit on its top)
_HBR_W = """
..............
.ooooooooo....
oelllllllso...
oemmmmmbbsho..
oemmmmmoooMho.
.oemmmmo..oMho
.oemmmmmo..oMh
.oebmmmmo...oM
..oebboo.....o
...ooo........"""
# ---- hoe round 5, E and W (the coordinator's rulings on the blind round 4, both verdicts: E 5.5, W 5.5 against a hidden
# swing at 5.0 with nothing blocking; the confirmation E 5.5, W 5.5 against 6.5, BLOCKING on 5: the smear's upright
# strands in the blade's own tones read as a fin or fork tines; 5 her rest pose dropped with one fist at the hip; the
# drag 2 px and the furrow a single dash; the clods two specks; 2 and 3 one picture 2 px apart with the handle sprouting
# from her crown; 4 held out level). 0, 1 and 7 as round 3 drew them. The hoe stays ONE RIGID OBJECT, one size: every
# view is the rest's (_HB27) or its "7" (_HBR), never a new turn:
#   - 2 the rising wind-up: the fist over the front of her crown (grids_f 'hoewind'), _HBR on a 45 degree handle drawn in
#     FRONT of her hair from the fist (so the handle never seems to sprout from her head), the blade hung forward and down
#     in front of her brow, 2 px clear of the crown measured diagonally
#   - 3 the top: the fist at the back of her crown, 8 px back and a px higher on her than 2 (grids_f 'hoetop': the arm
#     straight up the back of her head, the knees deeper, the shoulders back), the same "7" 5 px back and 3 px up, 2 px
#     clear of the crown. (The fists can't reach above the crown or sit in front of her forehead with the "7" inside the
#     48 px frame: her arm reaches about 17 px from the shoulder, and a "7" off fists in front of her face puts the plate
#     2 px past the frame's edge; so each fist sits inside the hair's silhouette with a px of hair to its outline, and the
#     handle shows from the fist)
#   - 4 mid-chop: the fist at her collar in front (grids_f 'hoefall', the forearm in her skin tones), the handle tipped
#     down 27 degrees: the rest's own view (_HB27) hung in front of her between chest and waist, as it will bite
#   - 5 the impact with both hands: the lead fist slid down the handle, the arm straight, the far fist at the handle's end
#     at her waist (grids_f 'hoebite', 'hoegrip'); the torso 2 px into the strike, the body dropped 3 px; the blade bites
#     at the rest's angle, the edge a px under the ground line; the handle shows between the fists and from the lead fist
#     to the socket (11 columns, about 12 px). The smear is ONE band in two pale, low-saturation opaque tones (fixed, never
#     recoloured): from where 4's blade hung, bowing out along the blade's arc down to a row clear of the handle, 1 px at
#     its top, the faint tone (q) at the top and along its inner side, the stronger (p) along its outside and filling its
#     last third, as wide as the blade there; no outline, no straight edge, inside the frame. Three clods, outlined
#     chunks a step brighter than the soil: one thrown up behind the bite between the boot and the blade, two flung high
#     beyond the smear, clear of her face
#   - 6 the drag: the blade 4 px back with the fist (grids_f 'hoepull'; the far hand behind her near arm and hip), the
#     edge still in the soil; ahead of it, from the blade to the bite, a trough 2 rows deep (the shaded far wall u, the
#     floor o) under a lit lip of turned soil (c) on its far side, with the low clod come down at its end; the two high
#     clods falling, tumbled
# Planned over prototypes composed in the scratchpad (planning only); every grid below typed by hand
PAL['p'] = '#aca6a0'      # round 5: the smear's stronger step (a pale warm grey, L* about 69, below the blade's l and e in grey)
PAL['q'] = '#7a7674'      # its faint step (L* about 50); both fixed, never recoloured by the metal grade
SMEAR_LETTERS = 'lmpq'    # the axe's and the pick's smears in l and m (recoloured with the grade); the hoe's in p and q

# the handle pieces between and beyond her fists (the views type their own last steps), each left empty where a fist
# lies over the handle, its end closed under a fist
# 2: down and left at 45 degrees from _HBR's handle into the fist's top corner
_HG2 = """
..o
.oh
ohM
.Mo"""
# 3: the same staircase, longer, crossing the back of the crown into the fist's top corner, closed under it
_HG3 = """
......o
.....oh
....ohM
...ohMo
..ohMo.
.ohMo..
ohMo...
..o...."""
# 4: down and right at 27 degrees out of the bottom of the fist to _HB27's own last step
_HG4 = """
..oo....
.Mhhoo..
ooMMhhoo
..ooMMhh
....ooMM
......oo"""
# 5: a stub of handle showing between the far fist and the lead fist, then the run from under the lead fist to _HB27
_HG5 = """
.Mh.............
ooM.............
..oo....oo......
....ooMMhhoo....
......ooMMhhoo..
........ooMMhhoo
..........ooMMhh
............ooMM
..............oo"""
# 6: from under the fist (its end closed by the outline), down to _HB27
_HG6 = """
oMMhhoo......
.ooMMhhoo....
...ooMMhhoo..
.....ooMMhhoo
.......ooMMhh
.........ooMM
...........oo"""
# a clod: a chunk of turned soil 3 px across in the lit clod tone over the dark, outlined (the reset outline), so it reads
# on the tilled soil as on the plain ground (round 4's unoutlined 3x2 chunks vanished on soil)
_CL = """
.ooo.
occco
odddo
.ooo."""
# the same chunk tumbled as it falls (6)
_CLT = """
.oo.
occo
ocdo
oddo
.oo."""
_CLT_W = """
.oo.
occo
odco
oddo
.oo."""
# a smaller chunk, where only 4 columns are free (5's, between the boot and the blade; 6's, at the trough's end)
_CLS = """
.oo.
occo
oddo
.oo."""
# 6's furrow: the trough ahead of the dragged blade (its shaded far wall u over its floor o), the lit lip of turned soil
# (c) on its far side, the low clod come down on the lip at its end
_FUR = """
..oo.
.occo
.oddo
ccooc
uuuuu
oooo."""
_FUR_W = '\n' + '\n'.join(r[::-1] for r in C.part(_FUR))
# 5's smear, row extents chosen by hand along the blade's arc from where 4's blade hung (in front of her chest) down to a
# row clear of the handle: 1 px at its top in q, widening as it bows out, p along its outside, blade-wide (7 px) over its
# last third, its foot cut along the handle's slant
_HE_SMEAR5 = """
q..........
qq.........
.qq........
..qqp......
...qqp.....
....qqqp...
....qqqpp..
....qqqppp.
...qqqppppp
...qqpppppq
.....qqppp.
........qp."""
_HW_SMEAR5 = '\n' + '\n'.join(r[::-1] for r in C.part(_HE_SMEAR5))



def _hoe_mirror(w, parts):
    """E's placements in a box w wide, placed for W: each part at the mirrored column, a view swapped for its own W
    drawing typed above, a handle staircase for its mirror; the handle's vertical rows keep their lit edge, and a clod its
    lit corner, as typed"""
    out = []
    for text, x, y in parts:
        n = len(C.part(text)[0])
        if text in _HB_W:
            t2 = _HB_W[text]
        elif text == _band(len(C.part(text)) - 3):
            t2 = _band_w(len(C.part(text)) - 3)
        elif text == _band45(n):
            t2 = _band45_w(n)
        elif text == _band45_w(n):
            t2 = _band45(n)
        else:
            t2 = text
        out.append((t2, w - x - n, y))
    return out


# each handle piece's W drawing: the E piece mirrored, each column keeping its lit edge h on top (as _band_w)
_HB_W = {_HB27: _HB27_W, _HBR: _HBR_W, _FUR: _FUR_W, _CLT: _CLT_W}
for _g in (_HG2, _HG3, _HG4, _HG5, _HG6):
    _HB_W[_g] = '\n' + '\n'.join(r[::-1] for r in C.part(_g))

# ---- E (side on, facing right; the swing clockwise on screen). Placements in frame px: (the main part's parts, the parts
#    laid over the body, z of the main part, tip)
#    0 rest: the handle from the fist at the hip down and forward at 27 degrees, the plate standing on the ground ahead of
#      her front toe, its edge on the ground, the handle's end capped under the fist (round 1's)
#    1 the lift: the rest a step up and back, hung from the fist at the shoulder, the handle under the chin (front part)
#    2 (round 5) the rising wind-up: _HBR off the fist over the front of her crown, the handle in front of her hair
#    3 (round 5) the top: _HBR off the fist at the back of her crown, 5 px back and 3 px up
#    4 (round 5) mid-chop: _HB27 tipped down 27 degrees from the fist at her collar, the blade between chest and waist
#      (back part: the fist covers the handle's first steps)
#    5 (round 5) the impact: the handle through both fists, _HB27 biting a px under the ground line; three clods; the smear
#    6 (round 5) the drag: 4 px back, the furrow from the blade to the bite with the low clod at its end; two clods falling
#    7 recovery: the rest a px lower with the fist (round 1's)
_HE = {
    0: ([(_band(5), 33, 48), (_HB27, 37, 52), (_CAP2, 32, 49)], [], 'front', (42, 60)),
    1: ([(_band(5), 28, 36), (_HB27, 32, 40)], [], 'front', (37, 48)),
    2: ([(_HBR, 28, 11), (_HG2, 25, 17)], [], 'front', (39, 15)),
    3: ([(_HBR, 23, 8), (_HG3, 16, 14)], [], 'front', (34, 12)),
    4: ([(_HG4, 34, 39), (_HB27, 36, 41)], [], 'back', (41, 49)),
    5: ([(_HG5, 27, 49), (_HB27, 37, 54), (_CLS, 34, 57), (_CL, 43, 40), (_CL, 42, 34)], [], 'front', (42, 62)),
    6: ([(_HG6, 26, 51), (_HB27, 33, 54), (_FUR, 43, 57), (_CLT, 43, 46), (_CLT, 37, 42)], [], 'front', (38, 62)),
    7: ([(_band(5), 33, 49), (_HB27, 37, 53), (_CAP2, 32, 50)], [], 'front', (42, 61)),
}
_HE_SMEAR = {5: (37, 42, _HE_SMEAR5, 'top')}
_HW_SMEAR = {5: (50 - 37 - len(C.part(_HE_SMEAR5)[0]), 42, _HW_SMEAR5, 'top')}


# W frames whose mirrored hoe moves as a whole by (dx, dy) to follow W's own head: her W head is E's mirrored about
# x' = 47 - x, 2 px forward of her body's mirror, so on 2 and 3, where the fist holds the hoe on her head, the W hoe
# moves 2 px forward with her W fist (grids_f 'hoewind', 'hoetop' W)
_HW_NUDGE = {2: (-2, 0), 3: (-2, 0)}


def _hoe_side(spec, smears, mirror=False, nudge=None):
    """one facing's 8 entries from its placements in frame px: the box is the parts' own bounds; W mirrors E about her
    axis (x' = 49 - x), each view swapped for its own W drawing, then moved by nudge's (dx, dy) on its frames"""
    out = []
    for k in range(8):
        main, over, z, tip = spec[k]
        boxes = [(x, y, len(C.part(t)[0]), len(C.part(t))) for t, x, y in main + over]
        x0, y0 = min(b[0] for b in boxes), min(b[1] for b in boxes)
        w = max(b[0] + b[2] for b in boxes) - x0
        h = max(b[1] + b[3] for b in boxes) - y0
        main = [(t, x - x0, y - y0) for t, x, y in main]
        over = [(t, x - x0, y - y0) for t, x, y in over]
        if mirror:
            x0, main, over, tip = 50 - x0 - w, _hoe_mirror(w, main), _hoe_mirror(w, over), (49 - tip[0], tip[1])
        dx, dy = (nudge or {}).get(k, (0, 0))
        x0, y0, tip = x0 + dx, y0 + dy, (tip[0] + dx, tip[1] + dy)
        g = _put(w, h, main)
        o = _put(w, h, over) if over else None
        back, front = (g, o) if z == 'back' else (None, g)
        out.append(dict(origin=(x0, y0), back=back, front=front, tip=tip, smear=smears.get(k)))
    return out


HOE['E'] = _hoe_side(_HE, _HE_SMEAR)
HOE['W'] = _hoe_side(_HE, _HW_SMEAR, mirror=True, nudge=_HW_NUDGE)

# ---- hoe round 1, facing S and N (working versions; the axe and pick lessons for front and back swings: the hoe slanted
#   over her left shoulder with its plate at full size and 3 px or more clear of the crown, 5 px or more of lit handle
#   above the knot, travelling every frame; on the hit the hands at the belly and the plate in front of her left boot,
#   nothing between the legs; the smear a filled crescent thick at the plate's end, not a thin full-height band; facing N
#   no band on the crown)
# facing S, the rest and the hit: the plate seen on its face (its full width), the handle down and right at 45 degrees into
# the socket at the middle of its top, the plate flaring to the edge e along its bottom, lit top left
_HBF = """
ohMoo......
.ohMso.....
..ohsso....
.ooossooo..
.olllllmbo.
.olmmmmmbo.
olmmmmmmmbo
olmmmmmmbbo
oeeeeeeeeeo
.ooooooooo."""
# facing N (from behind) the same, the handle down and LEFT into it (its lit edge kept on its left), relit from the top left
_HBF_N = """
......oohMo
.....osMho.
....ossho..
..ooossooo.
.olllllmbo.
.olmmmmmbo.
olmmmmmmmbo
olmmmmmmbbo
oeeeeeeeeeo
.ooooooooo."""
# S 5's smear: from where the plate was on 4 (over her left shoulder) down the right of the hair, a filled crescent bowing
# out past the hair and hooking in toward the plate, thickest (7-9 px) over its last third and still 5-7 px where it ends
# two rows clear of the handle and the plate; m, the light l along its outside through the middle third only; continuous
# from a 1 px tail. Its row extents chosen by hand along a crescent
_HS_SMEAR5 = """
.m...............
..m..............
...m.............
....m............
.....m...........
......m..........
.......m.........
........m........
........mm.......
.........mm......
..........mm.....
..........mm.....
...........ml....
...........mml...
............mml..
............mml..
............mmml.
............mmml.
............mmml.
............mmmml
............mmmml
...........mmmmml
...........mmmmml
..........mmmmmml
..........mmmmmmm
.........mmmmmmmm
.........mmmmmmmm
.........mmmmmmm.
........mmmmmmmm.
........mmmmmmmm.
........mmmmmmmm.
.......mmmmmmmm..
.......mmmmmmmm..
......mmmmmmmmm..
......mmmmmmmm...
.....mmmmmmmmm...
.....mmmmmmmm....
....mmmmmmmmm....
....mmmmmmmm.....
....mmmmmmmm.....
....mmmmmmmm.....
....mmmmmmm......
.....mmmmmm......
.....mmmmm.......
......mmm........"""
# N 5's smear (z back): from where the plate was on 4 (over her left shoulder, screen left) down the left of the hair and in
# toward her hip, where the plate lands hidden in front of her: the axe's band down the left of the hair (its 1 px tail and
# middle rows), widening to 6 px over its last third in m; nothing over the crown
_HN_SMEAR5 = """
....m......
....m......
...m.......
...m.......
...m.......
..m........
..m........
..m........
.m.........
.m.........
.m.........
.mm........
.mm........
lmm........
lmm........
lmm........
lmmm.......
lmmm.......
lmmm.......
lmmmm......
lmmmm......
.mmmmm.....
.mmmmm.....
.mmmmmm....
..mmmmmm...
..mmmmmm...
...mmmmmm..
...mmmmmm..
....mmmmm..
.....mmmm..
......mm..."""
# N 5-6: the plate lands in front of her, away from the camera, hidden by her body: a stub of handle leaves her left fist in
# behind her (the pick's), the plate's top row behind it (the tip at the edge, where hitFx throws its chips)
_HB_HID_N = """
.ooooooo.
.olllllo."""
# S and N 3 (the top of the wind-up, the handle at 45 degrees): the lift view's plate and socket only, its handle the frame's
# own 45 degree steps under the socket
_HB90_TOP = """
....ooooo.
...olllleo
..olmmmmeo
.osslmmmeo
ohssmmmmeo
...obmmmeo
...oobmmeo
.....obbeo
......ooo."""
_HB90_W_TOP = """
.ooooo....
oellllo...
oemmmmmo..
oemmmmsso.
oemmmmssMo
oemmmbo...
oemmboo...
oebbo.....
.ooo......"""
# ---- S: 0 and 7 the plate standing on the ground right of her left boot, the handle up into the knot; 1 the heft up beside
#    her hair, the plate forward off the handle's top; 2-4 the wind-up slanted over her left shoulder (screen right), the
#    plate forward off the top of a leaning handle: 2 a column every 2 rows, 3 (the top) 2 px further out and a row lower
#    as the body rises, the handle at 45 degrees, 4 the knot drops 2 px and the plate trails back over the crown on a near
#    upright handle; 5 the chop in front of her left boot from the belly hands (THRUST_HOE_S), the edge under the ground
#    line, a slit beside it, 2 clods thrown up; 6 a px higher with the body, the bite held, the clods falling
HOE['S'] = [
    dict(origin=(27, 47), back=None, front=_put(13, 15, [(_H, 0, 0), (_H, 1, 1), (_H, 2, 2), (_H, 3, 3), (_HBF, 2, 4)]),
         tip=(34, 59), smear=None),   # 0
    dict(origin=(29, 26), back=None, front=_put(15, 17, [(_HB90, 5, 0)] + _steps(4, 9, 8, -1, 2)),
         tip=(42, 30), smear=None),   # 1
    dict(origin=(23, 0), back=_put(13, 11, [(_H, 0, 10), (_H, 0, 9), (_H, 1, 8), (_HB90, 1, 0)]),
         front=None, tip=(32, 4), smear=None),   # 2
    dict(origin=(21, 0), back=_put(15, 10, [(_H, 2, 8), (_H, 3, 7), (_H, 4, 6), (_HB90_TOP, 5, 1)]),
         front=None, tip=(34, 5), smear=None),   # 3
    dict(origin=(21, 0), back=_put(12, 12, [(_H, 1, 11), (_H, 1, 10), (_H, 1, 9), (_HB90, 1, 1)]),
         front=None, tip=(30, 5), smear=None),   # 4
    dict(origin=(25, 50), back=None, front=_put(19, 14, [(_H, 0, 2), (_H, 1, 3), (_HBF, 2, 4), (_SLIT, 14, 11),
                                                         (_CLOD_H, 15, 7), (_CLOD_V, 17, 4)]),
         tip=(32, 62), smear=(30, 10, _HS_SMEAR5, 'top')),   # 5
    dict(origin=(25, 49), back=None, front=_put(19, 15, [(_H, 0, 2), (_H, 1, 3), (_H, 2, 4), (_HBF, 2, 5), (_SLIT, 14, 12),
                                                         (_CLOD_H, 16, 10), (_CLOD_V, 18, 7)]),
         tip=(32, 62), smear=None),   # 6
    dict(origin=(27, 48), back=None, front=_put(13, 15, [(_H, 0, 0), (_H, 1, 1), (_H, 2, 2), (_H, 3, 3), (_HBF, 2, 4)]),
         tip=(34, 60), smear=None),   # 7
]
# ---- N (from behind; every part the BACK part, her body hides what it covers): 0 and 7 the plate on the ground past her
#    left boot (screen left), the handle up into her hip; 1 her left fist past her outline, the plate forward off the top of
#    the handle beside her; 2-4 S's wind-up turned round (x' = 47 - x), the plate the hand-relit N view; 5 her left arm's
#    chop, the plate hidden in front of her, the handle stub in behind her, the smear down the left of the hair, 3 clods
#    thrown up over her shoulders; 6 a px higher, the clods falling
HOE['N'] = [
    dict(origin=(5, 45), back=_put(14, 16, [('\noo', 11, 0), (_H, 10, 1), (_H, 9, 2), (_H, 8, 3), (_H, 7, 4), (_HBF_N, 0, 5)]),
         front=None,
         tip=(10, 58), smear=None),   # 0
    dict(origin=(2, 27), back=_put(14, 16, [(_HB90_W, 0, 0)] + _steps(7, 9, 7, 1, 2)), front=None,
         tip=(3, 31), smear=None),   # 1
    dict(origin=(12, 0), back=_put(13, 11, [(_H, 9, 10), (_H, 9, 9), (_H, 8, 8), (_HB90_W, 2, 0)]),
         front=None, tip=(15, 4), smear=None),   # 2
    dict(origin=(10, 0), back=_put(15, 10, [(_H, 11, 8), (_H, 10, 7), (_H, 9, 6), (_HB90_W_TOP, 2, 1)]),
         front=None, tip=(13, 5), smear=None),   # 3
    dict(origin=(15, 0), back=_put(12, 12, [(_H, 7, 11), (_H, 7, 10), (_H, 7, 9), (_HB90_W, 1, 1)]),
         front=None, tip=(17, 5), smear=None),   # 4
    dict(origin=(3, 15), back=_put(40, 41, [(_CLOD_H, 3, 18), (_CLOD_V, 2, 14), (_CLOD_H, 36, 17),
                                            (_H, 11, 34), (_H, 12, 35), (_H, 13, 36), (_H, 14, 37), (_HB_HID_N, 18, 36)]),
         front=None, tip=(25, 52), smear=(4, 18, _HN_SMEAR5, 'back')),   # 5
    dict(origin=(3, 15), back=_put(40, 41, [(_CLOD_H, 2, 21), (_CLOD_V, 1, 17), (_CLOD_H, 37, 21),
                                            (_H, 11, 33), (_H, 12, 34), (_H, 13, 35), (_H, 14, 36), (_H, 15, 37), (_HB_HID_N, 18, 36)]),
         front=None, tip=(25, 52), smear=None),   # 6
    dict(origin=(5, 46), back=_put(14, 16, [('\noo', 11, 0), (_H, 10, 1), (_H, 9, 2), (_H, 8, 3), (_H, 7, 4), (_HBF_N, 0, 5)]),
         front=None,
         tip=(10, 59), smear=None),   # 7
]

CAN = {}
# ---- the WATERING CAN, her thrust rows 12-15 in the can's own sheet (P1 B4, can round 1; E and W the priority, S and N
# working versions). main.js plays it as the 'water' action (game.js doWater: 1.1 s, frameOf: 8 even frames of 137.5 ms),
# not on the swing's TH, and on frames 3-6 the engine draws the water itself (toolfx.js waterStream: a 2 px stream in the
# game's two blues, flowing every frame, a dark wet patch and two hopping drops where it lands) from the spout's tip to
# the square in front of her (main.js wto). Measured first (LESSONS "P1 B4 can, measured first"): Sun Haven's watering
# holds a tub-like can in one hand at the hip, tips it forward about 45 degrees so the stream leaves its front, holds the
# pour, and tips it back; the figure barely moves; a thick curved stream to the ground in front and a splash.
#   - THE WATER LIVES IN THE ENGINE, not in the art: the square it lands on lies past the 48x64 cell (main.js aims it
#     0.9 m ahead side on, 29 px from her anchor, the cell's edge 23 px; facing S 1 m below her feet), the per-frame tool
#     sheets keep every part inside the cell, and the engine's stream flows inside each 137 ms frame, which four still
#     frames can't. So each frame's tip is the rose's mouth, where the game's water starts, and the smear slot stays empty
#     (P1_ROLLOUT §4.4: toolOverlay reads a tip per frame for hitFx, the water and the line)
#   - ONE CAN at one size, drawn per angle, never a rotated stamp: a tank (11 wide, 9 tall with its outline) with a lit lid,
#     a hoop band and its lit side, a handle over the top (her fist closed on it: the grid leaves the fist's pixels empty,
#     her own fist shows), a long spout rising from the tank's lower front, and a grey rose at its end (g r i: today's
#     rose greys, fixed, never recoloured). The tank and spout in TOOL_PAL's s b m l e, so the game recolours them by the
#     can's grade (tin first: METAL.tin, green), the outline the reset's o. Side on three views: _CV0 level, _CV25 tipped
#     about 27 degrees (the spout level) and _CV50 tipped about 50 degrees (the spout pointing down at the soil ahead), each
#     typed by hand: the two turned views were planned over the level view's outline turned and printed as pixel
#     coverage, and over a nearest-neighbour turn of its letters (planning only, nothing kept), then every pixel typed and
#     lit again from the top left. Each W view is its E view mirrored and lit again by hand (the tank's lit side, its lid
#     and the handle's legs on the screen's left; the spout and the rose as mirrored)
#   - side on: 0 the rest, the can hanging from her fist at the front of her waist; 1 the lift, 2 px forward and a row up;
#     2 the tip begins (_CV25) with her arm reaching out; 3 the pour (_CV50), the shoulders a px in; 4 held, the knees give
#     a px; 5 held, the shoulders a px further in; 6 the tip back (_CV25); 7 lowering, a px down
PAL['g'] = '#464953'      # can round 1: the rose's dark grey (toolfx.js TOOL_PAL g), never recoloured
PAL['r'] = '#868a93'      # its mid grey (TOOL_PAL h, which here is the haft's lit edge, so a letter of its own)
PAL['i'] = '#d7d8da'      # its light, the rose's face (TOOL_PAL i)
# the level view, side on facing E: the handle's legs under her fist (its pixels left empty above row 0), the tank, the
# spout rising from its lower front to the rose, whose face looks up and forward
_CV0 = """
..omooooboo......oo.
..omo..obo......orio
.ooolooloo.....orrio
oelllllllmo...orgrio
oelmmmmmmbbo.olggro.
olbbbbbbbbsoollbboo.
oelmmmmmmmbollbbo...
olmmmmmmmbbbbboo....
olmmmmmmmbbsoo......
.obbbbbbbbso........
..ooooooooo........."""
# tipped about 27 degrees: the lid sloping down to the front, the spout level, the rose's face looking forward; her fist
# on the handle's collar over cols 8-13, rows 0-1
_CV25 = """
.....................
.....................
.....oo.oooooo.......
....oelooomlbo.......
....oemllommbo.......
...olbmmmlloo........
...oembbmmmlloo......
..oemmmmbbmmmllo.....
..oemmmmmmbbmmbo.....
.oemmmmmmmmmbbo....o.
..oosmmmmmmmmboooooio
....oosmmmmmblllllrio
......oosmmbbbbbbbrio
........oossoooooogro
..........oo......ogo
...................o."""
# tipped about 50 degrees, the pour: the tank stood on its front corner, the spout pointing down and forward at the soil,
# the rose's face low; her fist on the handle's collar over cols 10-15, rows 1-2
_CV50 = """
....................
.......o............
......oeo...........
.....oellooooooo....
...ooebmmlomlbo.....
..oemmmbmmlombo.....
.oemmmmmbmmloo......
.obmmmmmmbmmlo......
..osmmmmmmbmlo......
...osmmmmmmbmbo.....
....osmmmmmmbo......
.....osmmmmblloo....
......osmbbbbblloo..
.......ossoooobblio.
........oo....oobrio
................ogro
.................ogo
..................o."""
# the W views: mirrored, lit again by hand from the top left
_CV0_W = """
.oo......oomoooobo..
oiro......omo..obo..
oirro.....ooloolooo.
oirgro...oelllllllmo
.orgglo.oelmmmmmmbbo
.oobblloolbbbbbbbbso
...obblloelmmmmmmmbo
....oobbblmmmmmmmmbo
......oolmmmmmmmmmbo
........obbbbbbbbso.
.........ooooooooo.."""
_CV25_W = """
.....................
.....................
.......oooooo.oo.....
.......omlbooolmo....
.......ommbollmbo....
........oollmmmbmo...
......oollmmmbbmbo...
.....ollmmmbbmmmmbo..
.....olmmbbmmmmmmbo..
.o....olbmmmmmmmmmbo.
oiooooobmmmmmmmmsoo..
oirlllllbmmmmmsoo....
oirbbbbbbbmmsoo......
orgoooooossoo........
ogo......oo..........
.o..................."""
_CV50_W = """
....................
............o.......
...........oeo......
....oooooooelmo.....
.....omlboemmbloo...
.....omboemmbmmmlo..
......ooemmbmmmmmlo.
......olmmbmmmmmmbo.
......olmbmmmmmmso..
.....obmbmmmmmmso...
......obmmmmmmso....
....oollbmmmmso.....
..oollbbbbbmso......
.oilbboooosso.......
oirboo....oo........
orgo................
ogo.................
.o.................."""
# each view's tip (the rose's mouth, where the water starts) in the view's own grid
_CV_TIP = {_CV0: (18, 1), _CV25: (19, 11), _CV50: (18, 14)}
_CV_W = {_CV0: _CV0_W, _CV25: _CV25_W, _CV50: _CV50_W}
# E, side on: (view, origin); every view the front part (the can hangs on her near side, in front of her)
_CE = [(_CV0, (26, 47)), (_CV0, (28, 46)), (_CV25, (25, 44)), (_CV50, (24, 43)), (_CV50, (24, 44)), (_CV50, (25, 44)),
       (_CV25, (26, 44)), (_CV0, (27, 48))]


def _can_side(spec, mirror=False):
    """one side-on facing's 8 entries from (view, origin) in E's frame px; W mirrors each about her axis (x' = 49 - x),
    the view swapped for its own W drawing"""
    out = []
    for view, (x0, y0) in spec:
        w = len(C.part(view)[0])
        tx, ty = _CV_TIP[view]
        if mirror:
            view, x0, tip = _CV_W[view], 50 - x0 - w, (49 - (x0 + tx), y0 + ty)
        else:
            tip = (x0 + tx, y0 + ty)
        out.append(dict(origin=(x0, y0), back=None, front='\n' + '\n'.join(C.part(view)), tip=tip, smear=None))
    return out


CAN['E'] = _can_side(_CE)
CAN['W'] = _can_side(_CE, mirror=True)
TOOLS = ('axe', 'pick', 'hoe', 'can')

# ---- can round 1, facing S and N (working versions; the axe, pick and hoe lessons: nothing across her face, nothing over
# the crown, nothing between the legs, no halo, no thin full-height stream: the engine's water starts low, at the rose
# beside her boot facing S). The can hangs on her screen-right side from her fist over the handle and is seen end on, the
# one tank at its one size (11 x 9 inside the outline, as side on):
#   - S (_CS0): the tank's front face, its lid lit, the hoop band, the grey rose face on toward the camera over its lower
#     front (the spout behind it, pointing at the camera); tipped toward the camera to pour (_CS50): the lid shows as a lit
#     band, the face shortens, the spout drops out under the tank and the rose hangs below it, beside her right boot
#   - N (_CN0): the tank's back, the spout running away from the camera so the rose shows over its far right rim; tipped
#     away to pour (_CN50): the tank's underside shows, the rose comes round its right side, where the engine's short fall
#     of water starts (main.js: facing N the stream falls 6 px from the tip)
#   - S 0 rest; 1 the lift; 2 reaching forward; 3 the pour; 4 held, the knees give a px; 5 held, the can a px lower; 6 the
#     pour easing as the knees straighten; 7 lowering. N the same, from behind
# The fist's pixels are left empty (cols 3-8 over the tank's top), as side on
_CS0 = """
.oooooooooo.
oellllllllmo
oelmmmmmmmbo
olbbbbbbbbso
oeloooooobbo
oeloiirrobbo
oeloirrgobbo
olmorrggobso
obbooooooobo
.obbbbbbbso.
..oooooooo.."""
_CS50 = """
.oooooooooo.
oellllllllmo
oeelllllllmo
olbbbbbbbbso
oelmmmmmmmbo
olmmmmmmmbbo
.osbbllbbso.
..ooolbooo..
...oiirro...
...orrggo...
....oooo...."""
_CN0 = """
..........ooo.
.........orgro
.........ogggo
.oooooooooloo.
oellllllllmo..
oelmmmmmmmbo..
olbbbbbbbbso..
oelmmmmmmmbo..
olmmmmmmmmbo..
olmmmmmmmbbo..
.obbbbbbbbo...
..oooooooo...."""
_CN50 = """
.oooooooooo....
oellllllllmo...
oelmmmmmmmbo...
olbbbbbbbbsoooo
oelmmmmmmmblrio
olmmmmmmmmbbggo
olmmmmmmmbbsooo
osssssssssso...
.ossssssssso...
..ooooooooo...."""
_CV_TIP.update({_CS0: (5, 6), _CS50: (5, 9), _CN0: (11, 1), _CN50: (13, 4)})
# (view, origin) per frame; every view the front part (the can hangs at her side, over her hip)
# ---- can S and N, the POUR (after two concept rounds, concepts_can.py; the working end-on versions above are kept, unused).
# One can, drawn per angle. Facing S it is seen side on, pointing in (the screen's left), in her left hand: the locked W
# level view at the ready (_CV0_W), and two views typed for this facing with the spout three pixels shorter (the can
# turned a little toward the camera as she tips it), so the whole can stays inside her frame with the rose on the soil
# beside her boot: _CS25 about 27 degrees, _CS50 about 50, the tank standing on its corner. Facing N it is seen three
# quarters from behind, its spout going away and back in toward her: a narrower tank (11 with its outline), the spout
# short: _CNB0 level, the rose the highest part; _CNB15 tipped, the spout level off the tank's shoulder and the rose's
# mouth down (a steeper tip would put her fist over her chin, or the water under the square). Every view
# leaves her fist's slot empty over the handle and supplies the fist's bottom outline; the handle's eye stays open.
_CS25 = """
.................
.................
...oooooo.oo.....
...omlbooolmo....
...ommbollmbo....
....oollmmmbmo...
..oollmmmbbmbo...
.ollmmmbbmmmmbo..
.olmmbbmmmmmmbo..
.oolbmmmmmmmmmbo.
oioobmmmmmmmmsoo.
oirlbmmmmmmsoo...
oirbbbbmmsoo.....
orgooossoo.......
ogo...oo.........
.o..............."""
_CS50 = """
................
.........o......
........oeo.....
.oooooooelmo....
..omlboemmbloo..
..omboemmbmmmlo.
...ooemmbmmmmmlo
...olmmbmmmmmmbo
...olmbmmmmmmso.
..obmbmmmmmmso..
...obmmmmmmso...
..oolbmmmmso....
.oilbbbbmso.....
oirbooosso......
orgo...oo.......
ogo.............
.o.............."""
_CNB0 = """
.....oomoooobo.
.oo...omo..obo.
oiro..ooloolooo
oiro.oellllllmo
orgooelmmmmmbbo
.oblolbbbbbbbso
..obbelmmmmmmbo
...oolmmmmmmmbo
....olmmmmmmmbo
....oobbbbbbso.
.....oooooooo.."""
_CNB15 = """
......oomoooobo.
.......omo..obo.
.oo....ooloolooo
oirllllellllllmo
orgbbbelmmmmmbbo
ogoooolbbbbbbbso
.o...oelmmmmmmbo
.....olmmmmmmmbo
.....olmmmmmmmbo
.....oobbbbbbso.
......oooooooo.."""
_CV_TIP.update({_CV0_W: (1, 1), _CS25: (1, 11), _CS50: (1, 14), _CNB0: (1, 2), _CNB15: (1, 5)})
# ---- can S and N, round 2 (can_SN_r1's two critics: ours beat today's in both views; facing S the typed short spout made
# the tipped can a slab, facing N the engine's stream caged the pose). THE CAN IS ITS LOCKED SIDE VIEW IN EVERY FRAME (the
# round shoulder, the handle's arch, the 9 px spout and the pale rose), which is 19-21 px wide, so the can's tool cell is
# 64 px wide, 8 px of room each side of her 48 (CELL; the coordinator's ruling: only a kind that asks, only its per-frame
# tool sheets). Its water starts at the frame's tip and ends where CAN_STREAM says, from the tip (behind ?sh=1 the engine
# reads the table; today's engine ends it at the square's middle + 3 facing S and 3 px right of the tip facing N).
#   - S: the can pointing in, in her left hand. 0 at the ready about 27 degrees (_CV25_W), carried out from her side, its
#     whole spout and rose on the soil 2 px clear of her skirt; 1 lifted 2 px; 2 and 7 a pixel in; 3-6 about 50 degrees
#     (_CS50L), the rose on the soil 2 px clear of her boot
#   - N: the can pointing OUT, away from her, in her right hand (front parts, as every can frame: the water starts at
#     the front part's tip; her arm reaches it from above and beside, outside the can): 0 level at her hip; 1 half way up; 2 and 7 the in-between, about 13 degrees (_CV12); 3-6 tipped
#     about 27 degrees (_CV25), the water arcing out of the rose to the soil on her outer side
CELL['can'] = (64, 64)
CAN_STREAM = {'S': (-2, 23), 'N': (7, 10)}
# the water has weight (the coordinator): what the stream does on each pour frame. 'first': it has just left the rose, its
# head half way down, nothing on the ground yet; 'full': the whole stream, landing where the soil turns wet (the action
# takes effect inside frame 4); 'last': the can is tipping back, one last short piece falls and the puddle stays
CAN_WATER = {3: 'first', 4: 'full', 5: 'full', 6: 'last'}
# the fix pass (can_SN_r2's critics): facing S the level can's spout lay across her skirt at the ready (a handbag, BLOCKING), so
# the ready is the 27 degree view carried out from her side, its whole spout and rose on the soil; the tipped can keeps its
# light band (_CS50L: the lid's face a step lighter along the upper edge). Facing N an in-between from level to tipped and
# back (_CV12, about 13 degrees: the level view's own pixels stepped down a row at the tank's middle, two at the spout's
# root and three at the rose, seams typed by hand), and the water falls 5 px further.
_CS50L = """
....................
............o.......
...........oeo......
....oooooooelmo.....
.....omlboellbloo...
.....omboellbmmmlo..
......ooellbmmmmmlo.
......olllbmmmmmmbo.
......ollbmmmmmmso..
.....obmbmmmmmmso...
......obmmmmmmso....
....oollbmmmmso.....
..oollbbbbbmso......
.oilbboooosso.......
oirboo....oo........
orgo................
ogo.................
.o.................."""
_CV12 = """
..omoo..............
..omo.ooboo.........
.ooolo.obo..........
oelllloloo.......oo.
oelmmmlllmo....oorio
olbbbbmmmbbo..orrrio
oelmmmbbbbso.olggrio
olmmmmmmmmboollbgro.
olmmmmmmmbbbllbbboo.
.obbbbmmmbbsbbooo...
..oooobbbbsooo......
......ooooo........."""
_CV_TIP.update({_CV25_W: (1, 11), _CV50_W: (1, 14), _CS50L: (1, 14), _CV12: (18, 4)})
_CS = [(_CV25_W, (34, 44)), (_CV25_W, (34, 42)), (_CV25_W, (33, 43)), (_CS50L, (33, 45)), (_CS50L, (33, 46)),
       (_CS50L, (33, 46)), (_CS50L, (33, 45)), (_CV25_W, (33, 43))]
_CN = [(_CV0, (30, 48)), (_CV0, (34, 46)), (_CV12, (36, 44)), (_CV25, (31, 42)), (_CV25, (31, 43)), (_CV25, (31, 43)),
       (_CV25, (31, 42)), (_CV12, (36, 44))]
CAN['S'] = _can_side(_CS)
CAN['N'] = _can_side(_CN)

ROD = {}
# ---- the FISHING ROD, her thrust rows 12-15 in the rod's own sheet (P1 B4, rod round 1; E and W the priority, S and N
# working versions). The game shows the rod only while a line is out, its frames driven by the fishing (toolfx.js
# rodFrame; main.js): 1-3 by the power as she winds up (the meter swings up and down until she lets go, so 1-2-3-2-1...),
# 4, 5 and 6 for 120 ms each from the release, then 7 while she waits; a bite flicks 6 and 7 every 110 ms, the fight 5 and
# 6 every 90 ms; frame 0 is never shown (it holds the rod as 7 does). Measured first (LESSONS "P1 B4 rod, measured
# first"): Sun Haven's one fisher (Peter) holds the rod with both hands at the belly, the reel under them, the rod straight
# out and up at about 40-45 degrees side on (upright beside the head facing S), 26 px from the reel to a tip that flattens
# a little under the line, 1 px of mid brown between a dark top edge and a near-black underside; a hold, no cast.
#   - THE LINE IS THE ENGINE'S (fish3.js fishDraw from toolOverlay's tip): while the power builds a 3 px line and the float
#     hanging under the tip; from the release the float flies 560 ms from the tip to the water on an arc; then the line
#     sags to the float. So each frame's tip is the rod's last pixel, where the game's line starts, and the release (4)
#     puts the tip up and forward, ahead of her brow, so the float leaves it toward the water. No smear: a pale arc run into
#     the tip on 4 read as a crook (the hoe's cane and "J" lessons); the rod's swing from behind her head and the float
#     leaving its tip carry the release
#   - ONE ROD at one length, typed per angle, never rotated: from the tip, 2 px of fine dark tip, a slender shaft (its lit
#     edge v, 1 px in the outline) thickening to 2 px (v w) for its last 5-6 px over a small grey reel on its underside
#     (the can's rose greys g r i), then her fist on the charcoal grip and 2 px of grip and a cap below it (k a, today's
#     drawRod grip). 23 px from the fist to the tip and 28-29 with the grip in every side-on view (where the grip lies
#     behind her forearm, 2 and 3, it is hidden). The shaft's v and w are toolfx.js ROD_COL's first rod (bamboo: light
#     232,196,112 and dark 166,124,52), so a later rod is the same pixels in ROD_COL's other pairs, as today's drawRod
#     colours its shaft; the grip, the reel and the outline never change
#   - side on: 0 and 7 the hold, the fist at the front of her waist over the forearm, the rod up and forward at about 58
#     degrees; 1 the lift, the fist at the front of her bust, the rod nearly upright (76) in front of her face; 2 the
#     wind-up, her arm up the back of her head (the axe's 'raise'), the rod up and back (104) out of the fist at the back of
#     her crown; 3 the top, the fist 2 px further back ('top'), the rod back over her shoulder (118), the tip behind her; 4
#     the release, the arm forward (the hoe's 'hoefall'), the fist in front of the collar, the rod forward at 60 with its
#     tip up ahead of her brow; 5 the whip, the knees giving, the fist at the bust, the rod 64 easing to 45 over its last
#     third; 6 the follow-through, the fist at the waist, the rod out low at 45 (the bite's dip against 7); 7 the hold. W:
#     each row of E mirrored about her axis (x' = 49 - x), the shaft kept lit on its screen-left (v before w) and the reel
#     moved to the rod's other side (its underside) and lit on its own left, typed again by hand
#   - S and N (working versions; the axe, pick, hoe and can lessons: nothing across her face, no halo, nothing between the
#     legs, no thin full-height stripe): her screen-right hand, as the can's; the rod up and out to her right past the
#     hair's flick (0, 7), more upright (1), raised beside her head (2) and tilted back, shorter (3), forward and short (4),
#     toward the camera down beside her right leg (5, S) or away and short (5, N), out level to her right (6). From behind
#     the rod is the back part (her body hides it), but on 3, tilted back toward the camera, it is in front
PAL['v'] = '#e8c470'      # rod round 1: the shaft's lit edge, ROD_COL's first rod light (bamboo 232,196,112)
PAL['w'] = '#a67c34'      # the shaft's dark side, ROD_COL's bamboo dark (166,124,52)
PAL['k'] = '#3a363c'      # the grip, today's drawRod charcoal (58,54,60); fixed
PAL['a'] = '#5c565c'      # the grip's lit edge, drawRod's (92,86,92); fixed
# round 2 (side on; both critics on round 1, the coordinator's rulings): every E view retyped. The reel is 3x3 charcoal
# steel (the can's g) with one lit pixel (i) in a square outline, under the shaft (screen-below) 2 px up from the fist,
# never the 2x2 bead; the hold (0, 7) unchanged otherwise; the lift (1) tilted to about 64 degrees so the float hangs
# ahead of her brow; the wind-up (2) about 108 degrees, leaning back out of the fist on the side of her head, the lower
# rod showing over her hair between the fist and the crown, the reel outside her hair; its top (3) about 120 degrees with
# the last 6 px bowed back 2 px so the tip trails; the load (4) upright out of the fist held forward in front of her
# chin, the last third bent back so the tip lies 3 px behind the line of the butt; the whip (5) a px forward with her
# shoulders; the follow-through (6) and the hold as round 1 with the new reel
_RE7 = (26, 23, """
..................o
................oo.
...............ovo.
..............ovo..
..............ovo..
.............ovo...
.............ovo...
............ovo....
...........ovo.....
...........ovo.....
..........ovo......
..........ovo......
.........ovo.......
........ovo........
........ovwoooo....
.......ovwoiggo....
.......ovwogggo....
......ovwoogggo....
.......vwoooooo....
........o..........
...................
...................
...................
.oako..............
oako...............
ooo................""")
_RE1 = (30, 17, """
..............o.
.............oo.
............ovo.
............ovo.
............ovo.
...........ovo..
...........ovo..
..........ovo...
..........ovo...
.........ovo....
.........ovo....
........ovo.....
........ovo.....
.......ovo......
.......ovo......
......ovo.......
......ovo.......
.....ovwooooo...
.....ovwoiggo...
....ovwoogggo...
....ovwoogggo...
...ovwo.ooooo...
.....o..........
................
................
................
................
................
oako............
oako............
ooo.............""")
_RE2 = (8, 0, """
o.........
.oo.......
.ovo......
.ovo......
..ovo.....
..ovo.....
..ovo.....
..ovo.....
...ovo....
...ovo....
...ovo....
....ovo...
....ovo...
....ovo...
oooooovo..
oiggoovo..
ogggoovwo.
ogggo.ovwo
ooooo.ovwo
.......oo.""")
_RE3 = (2, 4, """
o..............
.oo............
.ovo...........
..ovo..........
...ovo.........
....ovo........
.....ovo.......
.....ovo.......
......ovo......
......ovo......
.......ovo.....
.......ovo.....
.....oooovo....
.....oiggovo...
.....ogggoovo..
.....ogggoovwo.
.....ooooo.ovwo
...........oo..""")
_RE4 = (38, 10, """
..o......
..oo.....
..ovo....
..ovo....
..ovo....
...ovo...
...ovo...
...ovo...
...ovo...
...ovo...
...ovo...
..ovo....
..ovo....
..ovo....
..ovo....
..ovo....
..ovo....
.ovwooooo
.ovwoiggo
.ovwogggo
.ovwogggo
.ovwooooo
.ovwo....""")
_RE5 = (31, 23, """
...............oo
..............ovo
.............ovo.
............ovo..
...........ovo...
..........ovo....
.........ovo.....
........ovo......
........ovo......
.......ovo.......
.......ovo.......
......ovooooo....
......ovoiggo....
.....ovwogggo....
.....ovwogggo....
....ovwoooooo....
....ovwo.........
......o..........
.................
.................
.................
.................
.................
oako.............
ooo..............""")
_RE6 = (25, 28, """
.....................oo
....................ovo
...................ovo.
..................ovo..
.................ovo...
................ovo....
...............ovo.....
..............ovo......
.............ovo.......
............ovo........
...........ovwo........
..........ovwo.........
.........ovwoooo.......
........ovwoiggo.......
........vwoogggo.......
.........o.ogggo.......
...........ooooo.......
.......................
.......................
.oako..................
oako...................
ooo....................""")
# W round 2: each E view mirrored about her axis (x' = 49 - x) and lit again from the top left, retyped by hand from a
# printed planning sketch (each run kept in E's left-to-right order: the shaft lit on its screen-left, the reel's lit
# pixel at its top left). Her W head carries 3 px less hair behind the side hairline than E's mirror, so the wind-up's
# fist sits 3 px forward of the mirror (clear in front of her back hair, grids_f 'rodtop' W) and 2 and 3 move with it.
# Round 3 redrew W 2 and 3 for W's own head (_RW2, _RW3 below); W 0, 1 and 4-7 are round 2's
_RW7 = (5, 23, """
o..................
.oo................
.ovo...............
..ovo..............
..ovo..............
...ovo.............
...ovo.............
....ovo............
.....ovo...........
.....ovo...........
......ovo..........
......ovo..........
.......ovo.........
........ovo........
....oooovwo........
....oiggovwo.......
....ogggovwo.......
....ogggoovwo......
....oooooovw.......
..........o........
...................
...................
...................
..............oako.
...............oako
................ooo""")
_RW1 = (4, 17, """
.o..............
.oo.............
.ovo............
.ovo............
.ovo............
..ovo...........
..ovo...........
...ovo..........
...ovo..........
....ovo.........
....ovo.........
.....ovo........
.....ovo........
......ovo.......
......ovo.......
.......ovo......
.......ovo......
...ooooovwo.....
...oiggovwo.....
...ogggoovwo....
...ogggoovwo....
...ooooo.ovwo...
..........o.....
................
................
................
................
................
............oako
............oako
.............ooo""")
# W round 3 (critic A BLOCKING on round 2's W 2-3; the coordinator's rulings), drawn for W's own head with her new wind-up
# arm (grids_f 'rodwind' W: the elbow out past the top-front of her head, the forearm up and back at 45 degrees, the fist at
# the top-front of her head): the rod rises out of the fist against the sky, clear of her crown, so it reads as a rod drawn
# back and not an aerial. 2 at about 120 degrees, its lower part 2 px thick from the fist; 3 at about 135, leaning further
# back with the shoulders, its last 6 px flattening so the tip trails behind her head. The reel (3x3, one lit pixel) sits
# on the shaft's upper side 4-5 px up from the fist, against the sky and a row clear of her hair (on the under side it
# would lie on her crown, the hair clip). E's 2 and 3 are the round 2 lock's
_RW2 = (19, 0, """
..............o
............oo.
...........ovo.
...........ovo.
..........ovo..
..........ovo..
.........ovo...
........ovo....
........ovo....
.......ovo.....
ooooo..ovo.....
oiggo.ovo......
ogggoovo.......
ogggoovwo......
ooooovwo.......
....ovwo.......
...ovwo........
..ovwo.........""")
_RW3 = (20, 2, """
....................o
..................oo.
................oovvo
..............oovvoo.
.............ovooo...
............ovo......
...........ovo.......
..........ovo........
.ooooo...ovo.........
.oiggo..ovo..........
.ogggo.ovo...........
.ogggoovwo...........
.oooooovwo...........
.....ovwo............
....ovwo.............
...ovwo..............""")
_RW4 = (3, 10, """
......o..
.....oo..
....ovo..
....ovo..
....ovo..
...ovo...
...ovo...
...ovo...
...ovo...
...ovo...
...ovo...
....ovo..
....ovo..
....ovo..
....ovo..
....ovo..
....ovo..
ooooovwo.
oiggovwo.
ogggovwo.
ogggovwo.
ooooovwo.
....ovwo.""")
_RW5 = (2, 23, """
oo...............
ovo..............
.ovo.............
..ovo............
...ovo...........
....ovo..........
.....ovo.........
......ovo........
......ovo........
.......ovo.......
.......ovo.......
....ooooovo......
....oiggovo......
....ogggovwo.....
....ogggovwo.....
....oooooovwo....
.........ovwo....
..........o......
.................
.................
.................
.................
.................
.............oako
..............ooo""")
_RW6 = (2, 28, """
oo.....................
ovo....................
.ovo...................
..ovo..................
...ovo.................
....ovo................
.....ovo...............
......ovo..............
.......ovo.............
........ovo............
........ovwo...........
.........ovwo..........
.......oooovwo.........
.......oiggovwo........
.......ogggoovw........
.......ogggo.o.........
.......ooooo...........
.......................
.......................
..................oako.
...................oako
....................ooo""")
_RS0 = (30, 24, """
................o
...............o.
..............ovo
.............ovo.
............ovo..
............ovo..
...........ovo...
..........ovo....
..........ovo....
.........ovo.....
.........ovo.....
........ovo......
.......ovo.......
.......ovo.......
......ovo........
.....ovwo........
.....ovwoo.......
....ovwoiro......
....ovworgo......
........oo.......
.................
.................
.................
oako.............
ooo..............""")
_RS1 = (31, 22, """
..........o
.........o.
........ovo
.......ovo.
.......ovo.
.......ovo.
......ovo..
......ovo..
......ovo..
......ovo..
.....ovo...
.....ovo...
.....ovo...
....ovo....
....ovo....
....ovo....
....ovo....
...ovwoo...
..ovwoiro..
..ovworgo..
..ovwooo...
...........
...........
...........
...........
oako.......
ooo........""")
_RS2 = (38, 8, """
.....o.
....o..
...ovo.
...ovo.
...ovo.
..ovo..
..ovo..
..ovo..
..ovo..
..ovo..
..ovo..
..ovo..
.ovo...
.ovo...
.ovo...
.ovo...
.ovo...
.ovo...
.ovwooo
ovwoiro
ovworgo
ovwooo.""")
_RS3 = (38, 14, """
...o...
..o....
.ovo...
.ovo...
.ovo...
ovo....
ovo....
ovo....
ovo....
ovo....
ovo....
ovo....
ovwooo.
ovwoiro
ovworgo
....oo.""")
_RS4 = (30, 30, """
...........o
..........o.
.........ovo
.........ovo
........ovo.
........ovo.
.......ovo..
.......ovo..
......ovo...
.....ovwooo.
.....ovwoiro
....ovwoorgo
....ovwo.oo.
............
............
............
............
oako........
ooo.........""")
_RS5 = (32, 48, """
.oovwo.....
oirovwo....
orgoovo....
.oo..ovo...
......ovo..
......ovo..
.......ovo.
........ovo
.........oo""")
_RS6 = (37, 40, """
........oo.
......oovvo
....oovvoo.
oooovvoo...
vvvvoo.....
wwwwo......
oiroo......
orgo.......
.oo........""")
_RN0 = (33, 26, """
.............o
............o.
...........ovo
..........ovo.
..........ovo.
.........ovo..
.........ovo..
........ovo...
........ovo...
.......ovo....
.......ovo....
......ovo.....
......ovo.....
.....ovwo.....
.....ovwoo....
....ovwoiro...
....ovworgo...
......o.oo....
..............
..............
..............
oako..........
ooo...........""")
_RN1 = (34, 24, """
........o
.......o.
......ovo
......ovo
......ovo
.....ovo.
.....ovo.
.....ovo.
.....ovo.
....ovo..
....ovo..
....ovo..
...ovo...
...ovo...
...ovo...
...ovwoo.
..ovwoiro
..ovworgo
..ovwooo.
.........
.........
.........
.........
oako.....
ooo......""")
_RN5 = (37, 35, """
.....o.
....o..
...ovo.
...ovo.
..ovo..
..ovo..
.ovwoo.
ovwoiro
ovworgo
..o.oo.""")
# per facing and frame: (view, tip, part). The tip is the rod's last pixel, where the game's line starts
_RE_SPEC = [(_RE7, (44, 23), 'front'),
            (_RE1, (44, 17), 'front'),
            (_RE2, (8, 0), 'front'),
            (_RE3, (2, 4), 'front'),
            (_RE4, (40, 10), 'front'),
            (_RE5, (47, 23), 'front'),
            (_RE6, (47, 28), 'front'),
            (_RE7, (44, 23), 'front')]
_RW_SPEC = [(_RW7, (5, 23), 'front'),
            (_RW1, (5, 17), 'front'),
            (_RW2, (33, 0), 'front'),
            (_RW3, (40, 2), 'front'),
            (_RW4, (9, 10), 'front'),
            (_RW5, (2, 23), 'front'),
            (_RW6, (2, 28), 'front'),
            (_RW7, (5, 23), 'front')]
_RS_SPEC = [(_RS0, (46, 24), 'front'),
            (_RS1, (40, 23), 'front'),
            (_RS2, (43, 8), 'front'),
            (_RS3, (41, 14), 'front'),
            (_RS4, (41, 30), 'front'),
            (_RS5, (42, 56), 'front'),
            (_RS6, (47, 41), 'front'),
            (_RS0, (46, 24), 'front')]
_RN_SPEC = [(_RN0, (46, 26), 'back'),
            (_RN1, (42, 24), 'back'),
            (_RS2, (43, 8), 'back'),
            (_RS3, (41, 14), 'front'),
            (_RN1, (42, 24), 'back'),
            (_RN5, (42, 35), 'back'),
            (_RS6, (47, 41), 'back'),
            (_RN0, (46, 26), 'back')]


def _rod_side(spec):
    """one facing's 8 entries from (view, tip, part): every view is typed at its place in the frame (x0, y0, grid)"""
    out = []
    for (x0, y0, grid), tip, part in spec:
        out.append(dict(origin=(x0, y0), back=grid if part == 'back' else None, front=grid if part == 'front' else None,
                        tip=tip, smear=None))
    return out


for _f, _spec in (('E', _RE_SPEC), ('W', _RW_SPEC), ('S', _RS_SPEC), ('N', _RN_SPEC)):
    ROD[_f] = _rod_side(_spec)
TOOLS = ('axe', 'pick', 'hoe', 'can', 'rod')


# ==================================================================================================================
# THE AXE FACING S, round 1 of the finished front swing (P1 B4, drill 18: after five concept rounds, the staging E2 scored
# S 7.0, "ready to pixel"; concepts_fb.py ROUND5 E2 is the blueprint: its positions, the handle's lie, the head's view,
# the smear's path, the slit and the chips). The swing is on her RIGHT side (the screen's left) from the rest to the
# recovery, and ONE-HANDED: her right arm swings (grids_f B3A_ARMS_S 'axs*', on the axe's own body table THRUST_AXE_S),
# her left arm hangs as in her idle; side on (the locked E and W) only the near arm ever shows, and from the front a
# second hand on the handle would cross her face on the wind-up.
#   - ONE HEAD, the side-on HATCHET E2 uses (its raised wedge: the bit's convex edge e out on one side, a short poll on the
#     other side of the handle, so edge and back are both clear), typed once with the bit to the left (_HX_L: a wedge,
#     the cheek widening from the eye, the horn short and the beard long, the handle h M out of the eye's bottom and a
#     row of stub over its top) and once a quarter turn, bit down, for the chop (_HX_D: typed again over a planning turn
#     of _HX_L and relit, the face lit on its left, the edge along the bottom; STANDARD §7: no turn but quarter turns).
#     One size in every frame (64 px of steel with its eye). Never rotated otherwise.
#   - 0 the rest: the hatchet on her right shoulder, the head beside the top of her hair, the handle down along her hair's
#     side into her fist at the front of the shoulder; 1 lifted 3 rows, her elbow out past the bob's flick; 2-3 the head
#     high over her right shoulder, square to a handle leaning in toward her crown, her elbow well out; 4 the head
#     trailing at ear height outside her hair, ten rows of handle into the fist at the front of her shoulder; 5 the chop:
#     the head bit down ON the stump's cut top (decision 17: its base 15 px under her feet, the top's middle on row
#     62.5, column 23.5), sunk 1.5 rows past the middle so the bit's first full row shows, the slit where it enters the
#     wood, the handle straight in from her fist at the hip, two chips leaving the cut; the smear; 6 the bite held, she
#     rises a px and the fist with her, four chips further out; 7 back up her right side, the head beside her waist.
#   - THE SMEAR (5, z top): the comet E2 found, from where the head was on 4, bowing out past the bob's flick, down
#     outside her right side, into the head's beard from the left a px clear of the handle. Round 5's critic read the flat
#     hard crescent as a scythe or a tusk on the dark ground, so it is FADED: the axe's smear letters l and m with the
#     hoe's faint fixed q (SMEAR_LETTERS), faint from its tail through its first half, a mid core inside a faint edge,
#     a 1 px gap of ground a strand in from the outer edge over the fat end (a speed streak), the outer strand lit only
#     at its inside, the brightest smear only next to the head; the head (l e) stays brighter, its outline where they meet.
#   - THE SLIT AND THE CHIPS, fixed colours (as the hoe's clods), free pixels (no outline of their own), in the front
#     part, drawn over the stump on 5-6 (the game draws the stump over her otherwise): f the slit, the stump's own dark
#     wood (#2a1c26) under the bit's last row and a px past it each side; a chip 2 x 2 of light wood, its bottom right
#     shaded: y #ecd29c and z #b08a52 (toolfx.js HIT_FX.axe's first chip pair). None is a TOOL_PAL key's colour.
#   - THE TIP on the edge's middle every frame (hitFx): the bit-left head's edge column, row 6 of its 11; on 5-6 the sunk
#     edge's middle (23, 64), under the slit.
_HX_L = """
..oo.......
.oelo......
oellmo.oo..
oelmmmohMo.
oemmmmllllo
oemmmmmmmbo
oemmmmbssbo
oemmbbohMo.
oembboohMo.
oebbboohMo.
oebbo.ohMo.
.oeo..ohMo.
..o...ohMo."""
# the same head with no handle below the eye (7: the handle leaves the socket on a slant)
_HX_L_HEAD = """
..oo.......
.oelo......
oellmo.oo..
oelmmmohMo.
oemmmmllllo
oemmmmmmmbo
oemmmmbssbo
oemmbbo.oo.
oembbo.....
oebbbo.....
oebbo......
.oeo.......
..o........"""
# a quarter turn: the bit down, the poll up; the handle's level stub left out (her handle comes in steeply from the fist
# into the socket s on the eye's left)
_HX_D = """
......ooo....
.....ollbo...
.....osmbo...
.....osmbo...
.....olmbo...
...oolmmmbo..
..olmmmmmmbo.
.olmmmmmmmmbo
oelmmmmmmmbeo
.oeeeeeeeeeo.
..ooooooooo.."""
_HX_D_SUNK = '\n'.join(C.part(_HX_D)[:8])       # what shows over the wood on 5-6: its rows 0-7, the bit's first full row
_S_SLIT = 'fffffffffffff'
_CHIP = 'yy\nyz'
_S_GRIP = 'ohM'                                  # the handle's last two rows, into the socket (no outline on its right)
_S_COMET5 = """
..q.................
..q.................
..q.................
.q..................
.q..................
.q..................
.q..................
.q..................
qq..................
qq..................
qq..................
qq..................
qq..................
qqq.................
qqq.................
qqq.................
qqq.................
.qqq................
.qqq................
.qmmq...............
..qmmq..............
..qmmq..............
...qmmq.............
...ql.mq............
....ql.mq...........
....ql.mmq..........
.....ql.mmq.........
.....ql.mmmq........
......qql.mmq.......
......qql.mmmq......
.......qql.mmq......
........qql.mmq.....
........qql.mmmq....
.........qql.mmq....
..........qql.mq....
..........qlmmmm....
...........qlmmmm...
............qlmmmmmm
.............qlmmm..
..............qlm...
...............q...."""
PAL['f'] = '#2a1c26'      # axe S round 1: the slit in the stump's cut top, the stump's own dark wood; fixed
PAL['y'] = '#ecd29c'      # a chip's light wood (HIT_FX.axe's first chip); fixed
PAL['z'] = '#b08a52'      # its shaded corner; fixed
FREE_LETTERS += 'fyz'
# round 1's S, kept as AXE_S_R1 (on grids_f THRUST_AXE_S_R1) for the record and as round 2's context in the critic's views
AXE_S_R1 = [
    dict(origin=(0, 10), back=None,
         front=_put(13, 26, [(_HX_L, 0, 0)] + _steps(7, 13, 4, 0) + _steps(8, 17, 4, 0) + _steps(9, 21, 5, 0)),
         tip=(1, 16), smear=None),   # 0
    dict(origin=(0, 7), back=None,
         front=_put(12, 25, [(_HX_L, 0, 0)] + _steps(7, 13, 6, 0) + _steps(8, 19, 6, 0)),
         tip=(1, 13), smear=None),   # 1
    dict(origin=(3, 3), back=None, front=_put(12, 23, [(_HX_L, 0, 0)] + _steps(5, 13, 10, -1, 3)),
         tip=(4, 9), smear=None),   # 2
    dict(origin=(3, 0), back=None, front=_put(12, 23, [(_HX_L, 0, 0)] + _steps(5, 13, 10, -1, 3)),
         tip=(4, 6), smear=None),   # 3
    dict(origin=(0, 17), back=None,
         front=_put(12, 18, [(_HX_L, 0, 0)] + _steps(7, 13, 3, 0) + _steps(8, 16, 2, 0)),
         tip=(1, 23), smear=None),   # 4
    dict(origin=(16, 47), back=None,
         front=_put(14, 17, _steps(1, 0, 3, 0) + _steps(2, 3, 4, 0) + _steps(3, 7, 3, 0) + [(_HX_D_SUNK, 1, 8)]
                    + [(_S_GRIP, 4, 10), (_S_GRIP, 4, 11), (_S_SLIT, 1, 16), (_CHIP, 9, 4), (_CHIP, 12, 8)]),
         tip=(23, 64), smear=(2, 22, _S_COMET5, 'top')),   # 5
    dict(origin=(13, 46), back=None,
         front=_put(22, 18, _steps(4, 0, 4, 0) + _steps(5, 4, 4, 0) + _steps(6, 8, 3, 0) + [(_HX_D_SUNK, 4, 9)]
                    + [(_S_GRIP, 7, 11), (_S_GRIP, 7, 12), (_S_SLIT, 4, 17), (_CHIP, 0, 6), (_CHIP, 11, 0),
                       (_CHIP, 17, 3), (_CHIP, 20, 9)]),
         tip=(23, 64), smear=None),   # 6
    dict(origin=(0, 31), back=None, front=_put(13, 13, [(_HX_L_HEAD, 0, 0)] + _steps(6, 7, 4, 1)),
         tip=(1, 37), smear=None),   # 7
]


# ==================================================================================================================
# THE AXE FACING S, ROUND 2 (P1 B4; round 1's two critics: the head turned bit down at the hit with the handle running
# into its top read as a SPADE, and the thin smear bowing out past her hair as a SCYTHE and a sideways sweep). The
# coordinator's round 2 rulings: the head keeps ONE LIE through the swing (the bit fans to screen-left in every frame,
# no quarter turn to bit down at the hit); the smear runs into the head along the handle's line, head-wide over its
# last third and faded at its tail; the chop's weight; no holds; 2x2 chips; the raised arm a skin step down in grey.
# Frames 0-2 keep round 1's axe; 3-7 are new. Every new head view is typed by hand at _HX_L's size:
#   - _HX_B, the hit (5-6): _HX_L mirrored top to bottom (the beard toward the hand, now up the handle) and turned 45
#     degrees, typed over a planning underlay and relit: the handle into the side of the eye from the upper left, the bit
#     fanning down to the left, its bright edge a diagonal beside the haft line, the toe the lowest point (sunk in the
#     cut top), the poll a 2 px stub on the right of the eye, a notch between the beard and the handle;
#   - _HX_V, the strike starting (4): _HX_B reflected across its bit's line (the handle now leaves the eye down to the
#     right, toward the fist; the bit still fans down to the left), relit from the top left;
#   - _HX_C, the recovery (7): _HX_L a quarter turn (the haft level out of the eye to the right, the bit down at a right
#     angle to it, the poll up, the beard toward the hand), relit, the haft's lit edge on top.
#   3 the top, compressed: the head four columns further in over the left of her crown, a row lower than 2's, on a
#     handle leaning in 1:2 to a fist a row higher (grids_f 'ax2r3': the elbow two rows higher; the knees load a px and
#     the shoulders rise a px);
#   4 the strike starts: the fist leads down to her cheek (rows 29-33; 0's is at the shoulder, rows 35-37), the head
#     trails up and out to the left, tipped so the bit fans down to the left (_HX_V), on 2 px of handle (it points at the
#     camera);
#   5 the chop: _HX_B ON the stump's cut top, the toe sunk past the top's middle (the slit f on row 62, a px past the
#     blade each side), the handle 45 degrees up to the left from the eye's side into her fist out past her right hip at
#     apron height (rows 47-50); three 2x2 chips (_CHIP2: the y/z pair, the light row over the shaded one, so a chip
#     shows as a chunk on the light ground and on the soil) leaving the cut; the smear (z top, _S_COMET5_R2): a faint tail
#     from just under where the head was on 4, straight down the handle's line, a mid core, the last third head-wide on
#     both sides of the handle (the fist and the handle left clear), split by a 1 px streak along the travel, the lit
#     step only where it meets the head, which keeps its outline;
#   6 the bite held: she rises a px and her fist with her (a row up and a px out along the handle's line, so the handle
#     shows a row more), the head unchanged in the wood, the three chips further out;
#   7 the recovery: the fist back at the front of her right shoulder, the head out beside her waist on a level haft, the
#     bit down.
_HX_B = """
...ohMo......
....ohMo.....
.....ohMo....
.o....ohMooo.
oeo....oslbbo
oeloooolsmmbo
.oellllmmmmbo
..oelmmmmmmbo
...oelmmmmbo.
....oelmmmbo.
.....oelmmbo.
......oelbo..
.......oeeo..
........oo..."""
_HX_B_SUNK = '\n'.join(C.part(_HX_B)[:11])      # what shows over the wood on 5-6: its rows 0-10 (row 11 lies on the slit)
_HX_V = """
.......ooo...
....oooollbo.
..oollllmmbbo
oollmmmmmmsso
oelmmmmmmbso.
.oelmmmmmbo..
..oelmmmmbo..
...oelmmmbo..
....oelmmbo..
.....oelbo...
......oeeo...
.......oo...."""
_HX_C = """
....ooo......
...ollboooooo
..ohllshhhhhh
..oMlmsMMMMMM
...olmboooooo
..olmmmboo...
.olmmmmmbbo..
olmmmmmmmbbo.
oelmmmmmmbbeo
.oeeeeeeeeeo.
..ooooooooo.."""
_HX_C7 = '\n'.join(r[:12] if 1 <= j <= 4 else r for j, r in enumerate(C.part(_HX_C)))   # 7: the haft cut at her fist
_S_SLIT2 = 'ffffffffff'
_CHIP2 = 'yy\nzz'
_S_COMET5_R2 = """
.q....................
.qq...................
..qq..................
...qmq................
...qmmq...............
....qmmq..............
....qmmmq.............
....qmmmmq............
...qmm.mq.............
...qmmmq..............
...qmm................
....qmm...............
....qmm...............
.....qm..........q....
.......qm.mmlm....qq..
........qm.mmll....qq.
.........qm.mmll....q.
..........ql.qqq......"""
# round 2's S, kept as AXE_S_R2 (on grids_f THRUST_AXE_S_R2) for the record and as round 3's context in the critic's views
AXE_S_R2 = AXE_S_R1[:3] + [
    dict(origin=(8, 4), back=None, front=_put(13, 20, [(_HX_L, 0, 0)] + _steps(7, 13, 6, -1, 2)),
         tip=(9, 10), smear=None),   # 3
    dict(origin=(0, 23), back=None, front=_put(18, 13, [(_HX_V, 0, 0)] + _steps(11, 4, 2, 1)),
         tip=(4, 30), smear=None),   # 4
    dict(origin=(8, 44), back=None,
         front=_put(24, 20, _steps(7, 5, 2, 1) + [('o', 8, 3), ('Mo', 8, 4), (_HX_B_SUNK, 6, 7), (_S_SLIT2, 10, 18), (_CHIP2, 5, 14),
                                                  (_CHIP2, 21, 14), (_CHIP2, 18, 7)]),
         tip=(22, 63), smear=(3, 37, _S_COMET5_R2, 'top')),   # 5
    dict(origin=(8, 43), back=None,
         front=_put(28, 21, _steps(6, 5, 3, 1) + [('o', 7, 3), ('Mo', 7, 4), (_HX_B_SUNK, 6, 8), (_S_SLIT2, 10, 19), (_CHIP2, 0, 10),
                                                  (_CHIP2, 25, 9), (_CHIP2, 20, 2)]),
         tip=(22, 63), smear=None),   # 6
    dict(origin=(0, 35), back=None, front=_put(13, 11, [(_HX_C7, 0, 0)]), tip=(6, 44), smear=None),   # 7
]


# ==================================================================================================================
# THE AXE FACING S, ROUND 3 (P1 B4; round 2's critics: A 5.5, nothing BLOCKING; B BLOCKED frame 4, the head flipped
# out flat beside her cheek, turned about 90 degrees in the picture plane in 50 ms: a swing round her side). The
# coordinator's round 3 rulings: the swing goes UP OVER and DROPS STRAIGHT onto the stump, depth by foreshortening, not
# by turning. Every pixel hand-typed; frames 0-2 keep round 1's axe (0's fist and 2's body are new in grids_f).
#   - ONE NEW HEAD VIEW for the strike and the hit, _HX_T: FRAME 0's own head (_HX_L) mirrored top to bottom and turned
#     so its bit points DOWN and to the left (the bit stays on the screen's left of the eye, as in every frame), typed by
#     hand over a supersampled planning underlay and relit from the top left: the eye up on the right with its socket
#     where the handle comes in from the upper left, its top lit, the poll a 2 px stub past it, the beard hooking up
#     toward the hand with a px notch of ground under the handle, the toe the lower corner flaring a px past the back,
#     the edge a convex curve between the two corners (round 2's 45 degree view ran to one pointed toe: a trowel or an
#     arrowhead); _HX_T4 the same view a px larger every way (nearer the camera) for 4.
#   3 the top, STRETCHED: she rises a px more (grids_f), the fist up at her temple, the elbow up out past her outline,
#     the head clear above her crown over her right shoulder (round 2's 2 and 3 read as a hold, the climb as creep);
#   4 the strike starts (50 ms): the axe comes over toward the camera: the head DIRECTLY ABOVE her right shoulder, its
#     middle on 3's column, _HX_T4 (bit down, a px larger, the eye's top lit as seen from above), on 2 rows of handle
#     out of her fist at her temple (the handle points at the camera); no step out to the side;
#   5 the chop: _HX_T on the stump's cut top, its toe sunk 2 rows into the MIDDLE of the top past a 2-row dark slit (f),
#     the handle at 45 degrees up to her fist raised 4 rows to the top of the apron outside her right hip (about 4 more
#     px of lit handle than round 2's); three chips (_CHIP3: the light row over the shaded row with a dark bark corner,
#     a chunk on the light ground as on the soil); the smear (z top, _S_COMET5_R3) a STRAIGHT band from where the head
#     was on 4 down to the stump: a faded tail of single q, a q body widening down the line with an m core, split once,
#     head-wide over its last third on both sides of the handle, the lit l only where it meets the head; her arm, her
#     fist and the handle stay in front of it (left clear), never a wing over the arm;
#   6 the bite held: she rises a px, the fist a row up and a px out along the handle's line, the chips further out;
#   7 the recovery, 19 px from 6's head: frame 0's own head upright in front of her right side (its corners and curved
#     edge, never a trowel), the handle straight down into her fist at her hip.
_HX_T = """
...ohMo......
....ohMooo...
.o...ohsllbo.
oeo..oosmmbbo
oelooobmmmbo.
oellmmmmmmbo.
.oelmmmmmmbo.
..oeelmmmmbo.
...ooeemmmbbo
.....ooeembbo
.......ooeebo
.........ooo."""
_HX_T_SUNK = '\n'.join(C.part(_HX_T)[:9])       # 5-6: its rows 0-8 over the wood, the toe's last rows sunk past the slit
_HX_T4 = """
...ohMo.......
....ohMoooo...
.o...ohslllbo.
oeo..oosmmmbbo
oelooobmmmmbo.
oellmmmmmmmbo.
.oelmmmmmmmbo.
.oelmmmmmmmbo.
..oeelmmmmmbo.
...ooeemmmmbbo
.....ooeeembbo
.......oooeebo
..........ooo."""
_S_SLIT3 = 'ffffffff'
_S_SLIT3B = 'ffff'
_CHIP3 = 'yy.\nzzf'
_CHIP3R = '.yy\nfzz'
_S_COMET5_R3 = """
q...............
................
.q..............
................
.q..............
..q.............
..q.............
..q.............
...q............
...q............
...qq...........
....q...........
....qq..........
................
......qm........
......qmq.......
......qmmq......
......qmmq......
......qmmmq.....
......qmmmmq....
......qmm.mmq...
.......qmm.mmq..
..qq....qm.mmlq.
..qqq....qm.mllq
..qmmq....m.llq.
...qmmq.......q.
...q.qqq........
..q...qq........"""
# round 3's S, kept as AXE_S_R3 (on grids_f THRUST_AXE_S_R3) for the record and as round 4's context in the critic's views
AXE_S_R3 = AXE_S_R1[:3] + [
    dict(origin=(10, 0), back=None, front=_put(13, 19, [(_HX_L, 0, 0)] + _steps(6, 13, 6, -1)),
         tip=(11, 6), smear=None),   # 3
    dict(origin=(6, 22), back=None, front=_put(14, 15, [(_HX_T4, 0, 2)]), tip=(10, 32), smear=None),   # 4
    dict(origin=(9, 43), back=None,
         front=_put(26, 21, _steps(3, 2, 8, 1) + [(_HX_T_SUNK, 8, 10), (_S_SLIT3, 13, 19), (_S_SLIT3B, 15, 20),
                                                  (_CHIP3, 2, 14), (_CHIP3R, 20, 13), (_CHIP3, 22, 17)]),
         tip=(25, 62), smear=(14, 29, _S_COMET5_R3, 'top')),   # 5
    dict(origin=(6, 37), back=None,
         front=_put(31, 27, _steps(5, 7, 9, 1) + [(_HX_T_SUNK, 11, 16), (_S_SLIT3, 16, 25), (_S_SLIT3B, 18, 26),
                                                  (_CHIP3, 0, 17), (_CHIP3R, 25, 13), (_CHIP3, 27, 21), (_CHIP3R, 4, 22)]),
         tip=(25, 62), smear=None),   # 6
    dict(origin=(11, 35), back=None, front=_put(11, 15, [(_HX_L, 0, 0)] + _steps(6, 13, 2, 0)), tip=(12, 41),
         smear=None),   # 7
]


# ==================================================================================================================
# THE AXE FACING S, ROUND 4 (P1 B4; round 3's critics: A 6.0, B 5.5, nothing BLOCKING in either; both named frame 4 (the
# head against her head, the forearm arched over her brow), the smear on 5 (a grey patch or sash over her chest), the
# snap back to the rest after 7 (25-27 px) and a body that does not help the chop). The coordinator's round 4 rulings;
# every pixel hand-typed, one hatchet drawing with the bit always on the screen's left:
#   - 0 the rest: the hatchet five rows lower on her shoulder (the rest 42.7 px from the bite, so 7 can sit 21-22 px from
#     each; 47 px apart, no frame between them can be within 22 of both), the handle a column further in at its foot,
#     into the fist two rows lower (grids_f: the fist, the forearm, the sleeve and the cuff a skin step and a cream step
#     down: round 3's pale box in grey);
#   - THE CLIMB ACCELERATES (1-3): the head 2, 5 and 8 rows up (2.0, 5.1 and 12.0 px): 1 the hatchet two rows up, the fist
#     two up and two out (a slow start); 2 five more, beside her hair, on round 2's lift (the fist at the top of her
#     shoulder, the elbow past the bob's flick) three rows higher; 3 round 3's top, the head clear above her crown;
#   - 4 the strike: _HX_T4 (bit down and left, a px larger) BELOW her jaw: its eye on her right shoulder cap, a row of her
#     neck between its outline and her jaw's, in front of the bob's ends, its middle 1.2 px from the line from 3's head to
#     5's (round 3's bulged 5 px out at her cheek); the fist just above it at the outer edge of her jaw on the 2-row stub,
#     the forearm up and out over her hair to the elbow's cuff past it (never over her crown or brow);
#   - 5 the chop: round 3's bite (the toe sunk in the middle of the top past the slit); the smear (_S_COMET5_R4, z top) from
#     where 4's bit was, below her fist, down the LEFT of the handle (the bit's sweep, outside her corset and apron), 1 px
#     at its start, split once along the travel, head-wide over its last third (a narrow strip right of the handle there
#     too), the lit l only beside the head; nothing over her chest, arm, fist or handle; the chips WOOD CHUNKS on open
#     ground (_CHIP4: a 3x3 wedge, its light face y up toward the light, its shaded side z and a 3 px dark bark corner f
#     away from it; _CHIP4S a 3x2): round 3's 2x2 read as specks on the light ground;
#   - 6 the bite held, four chunks further out;
#   - 7 the recovery, halfway: she pulls the hatchet out and back toward her shoulder, the head at her chest on her right
#     side 21.6 px from the bite and 21.2 from the rest, the handle angled down and in to her fist at her waist (_HX_R:
#     frame 0's head turned 45 degrees, the handle leaving the eye down and to the right, the bit fanning down and to the
#     left, the stub over the eye; 60 px of steel against 55). Never a trowel: the head whole, the handle 11 px.
#   - THE TIP on the edge's middle: 0 (1, 21), 1 (1, 19), 2 (2, 14), 3 (11, 6), 4 (16, 44), 5-6 (25, 62), 7 (10, 42).
_HX_R = """
.....oooo.......
.....oMlbo......
oooooolmbbo.....
olllllmmsboo....
olmmmmmmbhMo....
oelmmmmmoohMo...
oeelmmmbboohMo..
.oeelmmbbo.ohMo.
.oeelmbbo...ohMo
..oeembo.....ohM
...oeebo........
....oeeo........
.....oo........."""
_CHIP4 = """
.yy
yzf
zff"""
_CHIP4R = """
yy.
fzy
ffz"""
_CHIP4S = """
yyf
zff"""
_CHIP4SR = """
fyy
ffz"""
_S_COMET5_R4 = """
..q.............
..qq............
..qmq...........
..qmmq..........
.qmm.mq.........
q.mmm.mq........
.qmmmm.mq....qq.
.q.qmmm.mq....qq
..qqmmmm.ml.....
...qmmml........
....qml........."""
AXE['S'] = [
    dict(origin=(0, 15), back=None,
         front=_put(14, 23, [(_HX_L, 0, 0)] + _steps(7, 13, 3, 0) + _steps(8, 16, 3, 0) + _steps(9, 19, 3, 0)
                    + _steps(10, 22, 1, 0)),
         tip=(1, 21), smear=None),   # 0
    dict(origin=(0, 13), back=None,
         front=_put(13, 23, [(_HX_L, 0, 0)] + _steps(7, 13, 3, 0) + _steps(8, 16, 4, 0) + _steps(9, 20, 3, 0)),
         tip=(1, 19), smear=None),   # 1
    dict(origin=(1, 8), back=None, front=_put(12, 21, [(_HX_L, 0, 0)] + _steps(7, 13, 4, 0) + _steps(8, 17, 4, 0)),
         tip=(2, 14), smear=None),   # 2
    AXE_S_R3[3],   # 3
    dict(origin=(12, 36), back=None, front=_put(14, 13, [(_HX_T4, 0, 0)]), tip=(16, 44), smear=None),   # 4
    dict(origin=(8, 45), back=None,
         front=_put(32, 19, _steps(4, 0, 8, 1) + [(_HX_T_SUNK, 9, 8), (_S_SLIT3, 14, 17), (_S_SLIT3B, 16, 18),
                                                  (_CHIP4, 0, 10), (_CHIP4R, 26, 9), (_CHIP4S, 29, 14)]),
         tip=(25, 62), smear=(10, 46, _S_COMET5_R4, 'top')),   # 5
    dict(origin=(4, 44), back=None,
         front=_put(39, 20, _steps(7, 0, 9, 1) + [(_HX_T_SUNK, 13, 9), (_S_SLIT3, 18, 18), (_S_SLIT3B, 20, 19),
                                                  (_CHIP4, 0, 6), (_CHIP4R, 34, 5), (_CHIP4S, 36, 13), (_CHIP4SR, 2, 14)]),
         tip=(25, 62), smear=None),   # 6
    dict(origin=(8, 34), back=None, front=_put(20, 13, [(_HX_R, 0, 0)] + _steps(14, 10, 3, 1)), tip=(10, 42),
         smear=None),   # 7
]


# ==================================================================================================================
# THE PICK FACING S AND N, round 1 of the finished front and back swing (P1 B4; OWNER_QUEUE decision 26: drawn straight to
# pixels on the AXE's passed S and N bodies, as the pick's side-on swing uses the axe's side-on body: grids_f
# THRUST_PICK_S = THRUST_AXE_S and THRUST_PICK_N = THRUST_AXE_N, pixel for pixel, so the swing's path, her arms and her fists
# are the passed ones and only the tool and its target are new). The parked round 3 S and N stay above as PICK_S_R3 and
# PICK_N_R3. Every pixel hand-typed.
#   - ONE HEAD, the locked E and W pick's: the arch from an eye boss, two horns drooping to points, 17 px tip to tip, 3 px
#     of metal at the eye, lit l along its top, b under, the socket s, one point honed e; the handle h M in the outline.
#     Its views here are that head's own rows (_P_UP, _P_H27, and _P_H27_W's and _P_H45_W's with the honed point typed at
#     the other end), on handles stepped by hand to her fists. One size in every frame; the grip on the fist in every frame.
#   - THE HEAD'S OUTER SIDE STAYS UP, as the axe's bit stays on one side: the arch is always the same way up (its horns
#     droop down the screen). Through the lift and the wind-up the handle hangs below it to her fist; on the strike the
#     handle runs in BEHIND its top from her fist above it (the tool comes over toward the camera facing S), and from behind
#     (N) the handle comes up to it from her fist. The STRIKING point is the honed one, at the screen's right in both
#     facings: up over her hair's shoulder while she carries and lifts it, level at the top, then rolled over and DOWN.
#   - facing S: 0 the rest, the pick on her right shoulder (the screen's left), the head tilted, its striking point up
#     toward her crown, clear over the shoulder of her hair, the handle down along her hair to her fist; 1 two rows up; 2
#     five more, beside her hair; 3 the top: the head level, clear above the left of her crown, the handle down and out to
#     her fist; 4 the strike (50 ms): the head rolled over (the striking point down) in front of her right shoulder under
#     her fist, on a 3-row stub of handle, the same lie as the hit; 5 THE HIT: 14 rows straight down: the handle down from
#     her fist at her hip, the head left of her legs on open ground, its striking horn drooping across her right boot INTO
#     the rock's top, the point sunk (its last row hidden), the crack, three stone chips; 6 held, she rises a px and her
#     fist with her, four chips further out; 7 the recovery: the lift's own head tilted back up at her right side, the
#     handle across to her fist at her waist. NO SMEAR: two were drawn down the outer side of the handle (a wedge and a
#     2 px path in the faint q) and each read as a thing on the held frame (a pennant, a nail) on all four views; the
#     3 px drop, the bob's flick, the free arm and the rolled head carry the hit, as facing N.
#   - facing N (every part the BACK part; her body hides what it covers): 0 the rest, the pick upright at her right (the
#     screen's right), the head tilted, its back point up over her hair's shoulder and its striking point low and out; 1
#     five rows up; 2 up and out, the head on the frame's top rows; 3 the head level over the right of her crown; 4 cocked
#     back, the striking point up; 5 THE HIT: the head rolled 45 degrees, its striking horn drooping straight down into
#     the rock's top beside her, the point sunk, the crack running back from it across the top, the handle down and in to
#     her fist under the tip of her bob, two chips thrown up over the rock; 6 held, three chips higher; 7 the head lifted
#     8 rows, still rolled. NO SMEAR (decision 24: from behind a smear over her hair always reads as something worn).
#   - THE TARGET is the farm's field stone (spr/lpc/obj/rock_0.png, 26x21, its anchor (13, 14)), by the axe's stump rules
#     (decision 17) with the rock's own numbers (judge.py ROCK_*): facing S its base 11 px under her feet (the stump's 15
#     puts the rock's top on her frame's last two rows: it stands 4 rows lower over its base than the stump, 13 against
#     17, and the tool cannot leave her 48x64 frame), drawn over her, with her front part over it on 5-6; facing N its
#     centre line 20 px east of her anchor and its base 20 px north of her feet (16 and 17 put its top's middle 2 px from
#     her hair and 3 rows under the point: the rock is 24 px wide against the stump's 34, and a 17 px head that clears her
#     hair can only land on the frame's last columns), drawn first.
#   - THE BITE (5-6), fixed colours of the rock's own, free pixels typed into the tool's part beside the head, never over
#     a head or handle pixel (so an install can split them out by letter, as the axe's): the crack x, the rock's own
#     outline dark (#16141c): the hole under the point a px wider than it each side, a crack running out of it; a stone
#     chip 3x2: its lit face n (the rock's lit top, #968a88) over its underside j (the rock's left face, #746a70), a dark
#     end t (the rock's deep outline, #1c1a24). No yellow, no single pixels.
#   - THE TIP on the honed point every frame; on 5-6 where it enters the rock.
PAL['x'] = '#16141c'      # pick S/N round 1: the crack in the rock's top, the rock's own outline dark; fixed
PAL['n'] = '#968a88'      # a stone chip's lit face, the rock's lit top; fixed
PAL['j'] = '#746a70'      # its underside, the rock's left face; fixed
PAL['t'] = '#1c1a24'      # its dark end, the rock's deep outline; fixed
FREE_LETTERS += 'xnjt'
# the lift facing S (0-2): _P_H27's own head (its right, striking, end up; its left end low), on a straight handle
_PS_LIFT = """
......ooooooo...
.....olllllmmoo.
....olmmmmmmbbeo
...olmmmbbbboooo
..olmmbbssoo....
.olmbboohMo.....
olmboo.ohMo.....
ombo...ohMo.....
omo....ohMo.....
.o.....ohMo....."""
# the strike facing S (4-6): the head rolled the other way (_P_H27_W's own head, the honed point typed at its low right
# end), seen from its outer side: no socket, its underside closed, the handle running in behind its top
_PS_HIT = """
...ooooooo......
.oollllllmo.....
ollmmmmmmmbo....
oooobbbbmmmbo...
....ooobbbmmbo..
.......ooobbmmo.
..........oobmmo
............obeo
.............oeo
..............o."""
_PS_HIT_SUNK = '\n'.join(C.part(_PS_HIT)[:9])    # 5-6: its rows 0-8 over the rock, the point's last row sunk in the hole
# the recovery facing S (7): the lift's own head, the handle leaving its socket down and right at 27 degrees (two columns
# a row, its lit edge on top) to her fist at her waist
_PS_CARRY = """
......ooooooo.....
.....olllllmmoo...
....olmmmmmmbbeo..
...olmmmbbbboooo..
..olmmbbssoo......
.olmbboohhoo......
olmboo.oMMhhoo....
ombo....ooMMhhoo..
omo.......ooMMhhoo
.o..........ooMMhh
..............ooMM
................oo"""
# the crack facing S: the hole under the point (6 px under a 3 px point), a crack out of it up to the right and down to the
# left, a fork under it; the rock's lit top left showing on both sides of every row
_PS_CRACK = """
..........xx
....xxxxxx..
xxxx..xx...."""
# a stone chip, 3x2: its lit face over its underside, a dark end; and its mirror
_P_CHIP = 'nnt\njjt'
_P_CHIPR = 'tnn\ntjj'
PICK['S'] = [
    dict(origin=(0, 12), back=None,
         front=_put(16, 26, [(_PS_LIFT, 0, 0)] + _steps(7, 10, 9, 0) + _steps(8, 19, 3, 0) + _steps(9, 22, 3, 0)
                    + _steps(10, 25, 1, 0)),
         tip=(14, 14), smear=None),   # 0
    dict(origin=(0, 10), back=None,
         front=_put(16, 26, [(_PS_LIFT, 0, 0)] + _steps(7, 10, 9, 0) + _steps(8, 19, 4, 0) + _steps(9, 23, 3, 0)),
         tip=(14, 12), smear=None),   # 1
    dict(origin=(1, 5), back=None, front=_put(16, 24, [(_PS_LIFT, 0, 0)] + _steps(7, 10, 10, 0) + _steps(8, 20, 4, 0)),
         tip=(15, 7), smear=None),   # 2
    dict(origin=(10, 0), back=None, front=_put(17, 19, [(_P_UP, 0, 0)] + _steps(6, 8, 6, 0) + _steps(5, 14, 5, -1)),
         tip=(25, 6), smear=None),   # 3
    dict(origin=(6, 36), back=None,
         front=_put(16, 13, _steps(8, 0, 1, 0) + _steps(7, 1, 1, 0) + _steps(6, 2, 1, 0) + [(_PS_HIT, 0, 3)]),
         tip=(20, 47), smear=None),   # 4
    dict(origin=(3, 45), back=None,
         front=_put(37, 19, _steps(8, 0, 4, 0) + _steps(9, 4, 4, 0)
                    + [(_PS_HIT_SUNK, 4, 8), (_PS_CRACK, 12, 16), (_P_CHIPR, 0, 13), (_P_CHIP, 30, 11), (_P_CHIP, 34, 15)]),
         tip=(21, 61), smear=None),   # 5
    dict(origin=(0, 44), back=None,
         front=_put(44, 20, _steps(10, 0, 3, 0) + _steps(11, 3, 3, 0) + _steps(12, 6, 3, 0)
                    + [(_PS_HIT_SUNK, 7, 9), (_PS_CRACK, 15, 17), (_P_CHIPR, 0, 11), (_P_CHIP, 37, 9), (_P_CHIP, 41, 15),
                       (_P_CHIPR, 2, 17)]),
         tip=(21, 61), smear=None),   # 6
    dict(origin=(3, 37), back=None, front=_put(18, 12, [(_PS_CARRY, 0, 0)]), tip=(17, 39), smear=None),   # 7
]
# the lift from behind (N 0-2): _P_H27_W's own head with the honed point typed at its low right end (the back point up
# over her hair's shoulder), on a straight handle
_PN_LIFT = """
...ooooooo......
.oollllllmo.....
ollmmmmmmmbo....
oooobbbbmmmbo...
....oossbbmmbo..
.....ohMoobbmmo.
.....ohMo.oobmmo
.....ohMo...obeo
.....ohMo....oeo
.....ohMo.....o."""
# the hit from behind (N 5-7): the head rolled 45 degrees (_P_H45_W's own head, the honed point typed at its low right
# end), typed for the frame's right edge: its right horn droops a column nearer the eye, so the whole head stays inside
# the frame and clear of her hair; the handle down and left out of the socket
_PN_HIT = """
.oooo........
ollllooo.....
.obbmllloo...
..oobbmmmmo..
....obbmmmmo.
....osbbmmmo.
.....ossbbmmo
.....ohMobbmo
....ohMo.obmo
...ohMo..obeo
..........oeo
..........oeo
...........o."""
_PN_HIT_SUNK = '\n'.join(C.part(_PN_HIT)[:10])   # 5-6: its rows 0-9 over the rock, the point's last three rows sunk
# the crack facing N: the hole under the point, on the frame's last columns, a crack running back from it across the top,
# down and to the left, a px of lit rock between it and the handle, and a fork down from the hole; the rock's lit top left
# showing in front of the hole and beside every branch
_PN_CRACK = """
...xxxx
..xx.x.
.xx..xx
.x....."""
PICK['N'] = [
    dict(origin=(32, 11), back=_put(16, 23, [(_PN_LIFT, 0, 0)] + _steps(5, 10, 13, 0)), front=None, tip=(46, 18),
         smear=None),   # 0
    dict(origin=(32, 6), back=_put(16, 20, [(_PN_LIFT, 0, 0)] + _steps(5, 10, 8, 0) + _steps(6, 18, 2, 0)), front=None,
         tip=(46, 13), smear=None),   # 1
    dict(origin=(32, 0), back=_put(16, 16, [(_PN_LIFT, 0, 0)] + _steps(5, 10, 1, 0) + _steps(6, 11, 5, 0)), front=None,
         tip=(46, 7), smear=None),   # 2
    dict(origin=(29, 0),
         back=_put(17, 15, [(_P_UP, 0, 0)] + _steps(6, 8, 3, 0) + _steps(7, 11, 3, 0) + _steps(8, 14, 1, 0)), front=None,
         tip=(44, 6), smear=None),   # 3
    dict(origin=(22, 1),
         back=_put(17, 16, [(_P_H27, 0, 0)] + _steps(10, 10, 2, 0) + _steps(11, 12, 2, 0) + _steps(12, 14, 1, 0)
                   + _steps(13, 15, 1, 0)),
         front=None, tip=(36, 3), smear=None),   # 4
    dict(origin=(35, 12),
         back=_put(13, 27, _steps(3, 19, 2, 0) + _steps(2, 21, 2, 0) + _steps(1, 23, 2, 0) + _steps(0, 25, 2, 0)
                   + [(_PN_HIT_SUNK, 0, 9), (_PN_CRACK, 6, 19), (_P_CHIPR, 9, 4), (_P_CHIP, 5, 0)]),
         front=None, tip=(46, 31), smear=None),   # 5
    dict(origin=(35, 4),
         back=_put(13, 35, _steps(3, 27, 2, 0) + _steps(2, 29, 2, 0) + _steps(1, 31, 2, 0) + _steps(0, 33, 2, 0)
                   + [(_PN_HIT_SUNK, 0, 17), (_PN_CRACK, 6, 27), (_P_CHIPR, 10, 6), (_P_CHIP, 2, 3), (_P_CHIP, 7, 0)]),
         front=None, tip=(46, 31), smear=None),   # 6
    dict(origin=(35, 14),
         back=_put(13, 16, [(_PN_HIT, 0, 0)] + _steps(3, 10, 2, 0) + _steps(2, 12, 3, 0) + _steps(1, 15, 1, 0)),
         front=None, tip=(46, 24), smear=None),   # 7
]

# ---- P1 B4 the HOE facing S and N, round 1 of the finished swings (after two concept rounds, reset/concepts_hoe.py). The
# parked round 1 working versions are kept as HOE_S_R1 and HOE_N_R1. ONE RIGID HOE at one angle in every frame: the
# locked side-on rest view (_HB27, its W mirror facing S), the plate hung upright under the end of a shallow haft, and
# the haft on up to her fists at the blade's own angle (2 columns a row); no "7", no smear, no step, no placement.
#   Facing S (grids_f THRUST_HOE_S: her passed 'strike' and 'ready' poses and 'hoestop'): the haft crosses her apron
#   from the plate at her front right up into her right fist, both fists side by side on its end. 0 the plate standing
#   on the ground; 1-3 lifted, the top under her chin with her shoulders up (the haft never crosses her face); 4 coming
#   down; 5 the bite outside her right boot, the edge a row over the frame's last (the square starts 6 rows further down);
#   6 the pull, 3 px UP the screen toward her as her arms bend, a trough left where it bit; 7 lifted off, going back.
#   Facing N (THRUST_HOE_N; the hoe a back part, under her figure): the haft runs out of her right fist beside her
#   waist, down and right to the plate. 0 the plate beside her right boot; 1-3 lifted, the top with her arm reaching
#   forward and her shoulders up; 4-5 the chop carried by her body (she drops 6 px, her upper body and head 2 px to her
#   left), the plate landing inside the square beside her waist, her fist and the haft showing; 6 the pull, 5 px toward
#   her, still inside the square; 7 going back.
HOE_S_R1, HOE_N_R1 = HOE['S'], HOE['N']
_CAPW = """
o
o"""
# (the main part's parts in frame px, the parts over the body, z, the tip: the middle of the plate's edge)
_HS = {
    0: ([(_band_w(6), 7, 49), (_HB27_W, 5, 54)], [], 'front', (9, 62)),
    1: ([(_band_w(6), 7, 45), (_HB27_W, 5, 50)], [], 'front', (9, 58)),
    2: ([(_band_w(5), 9, 43), (_HB27_W, 7, 47)], [], 'front', (11, 55)),
    3: ([(_band_w(5), 6, 38), (_HB27_W, 4, 42)], [], 'front', (8, 50)),
    4: ([(_band_w(4), 11, 46), (_HB27_W, 9, 49)], [], 'front', (13, 57)),
    5: ([(_band_w(4), 10, 51), (_HB27_W, 8, 54), (_CLS, 4, 58), (_CL, 0, 53)], [], 'front', (12, 62)),
    6: ([(_band_w(4), 10, 48), (_FUR_W, 7, 58), (_HB27_W, 8, 51), (_CLT_W, 1, 56)], [], 'front', (12, 59)),
    7: ([(_band_w(6), 7, 48), (_HB27_W, 5, 53)], [], 'front', (9, 61)),
}
_HN = {
    0: ([(_band(4), 34, 46), (_HB27, 36, 49)], [], 'back', (41, 57)),
    1: ([(_band(4), 35, 41), (_HB27, 37, 44)], [], 'back', (42, 52)),
    2: ([(_band(4), 35, 38), (_HB27, 37, 41)], [], 'back', (42, 49)),
    3: ([(_band(7), 30, 30), (_HB27, 38, 36)], [], 'back', (43, 44)),
    4: ([(_band(7), 30, 33), (_HB27, 38, 39)], [], 'back', (43, 47)),
    5: ([(_band(2), 33, 39), (_HB27, 31, 40), (_CLS, 40, 45), (_CL, 42, 39)], [], 'back', (36, 48)),
    6: ([(_band(2), 33, 41), (_FUR, 35, 40), (_HB27, 31, 42), (_CLT, 42, 44)], [], 'back', (36, 50)),
    7: ([(_band(4), 35, 43), (_HB27, 37, 46)], [], 'back', (42, 54)),
}
HOE['S'] = _hoe_side(_HS, {})
HOE['N'] = _hoe_side(_HN, {})
