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
its own greens), with no outline.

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

# ---- S (from the front; the swing toward the camera, straight at the log in front of her)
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
AXE['S'] = [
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

# ---- N (from behind): S's swing turned round, away from the camera. The axe is in front of her, so every part is the
#    BACK part and her body hides what it covers.
#    0 and 7: the head on the ground past her left boot, the haft going up into her hip
#    1: her left fist past her outline (grids_f lift_n), the haft up and out to the head (45 degrees) beside her hair
#    2-3: the knot over the crown, the head up and left of it showing its side (S's mirrored); 4 the knot drops, the head
#      trails tilted back
#    5: her left arm doing the hit (hit_n): the fist past her hip's outline, the head end on under it, its edge 6 px over
#      the sole line (in front of her, away from the camera); the smear (z back) down the left of the hair into the head
#    6: a px higher with the body, a short streak
AXE['N'] = [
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
# ---- S (working version): 0 and 7 the striking point on the ground right of her left boot, the haft up into the knot;
#    1 the heft up across her left arm, the head beside her hair (45 degrees); 2-4 the wind-up slanted over her left
#    shoulder (round 3); 5 the hit in front of her left boot from the belly hands, the smear straight down beside the
#    hair; 6 a px higher with the body, the head held in the bite, a chip falling
PICK['S'] = [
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
# ---- N (working version; from behind, every part the BACK part, her body hides what it covers): 0 and 7 the striking
#    point on the ground behind her boots, the back point raised past her left side; 1 her left fist past her outline,
#    the head beside her (45 degrees); 2-4 the wind-up slanted over her left shoulder (screen left), S's placements
#    mirrored about her axis (x' = 47 - x), the heads the hand-relit N drawings (round 3); 5 her left arm's hit, the head
#    landing hidden in front of her, the handle stub going in behind her from her fist, the band over the crown; 6 a px
#    higher with the body, no tick
PICK['N'] = [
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
# ---- hoe round 2, E and W (the coordinator's rulings on the blind round 1: E 5.5, W 5.5 against a hidden swing at 5.5,
# BLOCKING: the tool had no one readable shape through the arc. 1 a square plate on a straight pole read as a FLAG, 2 and
# 4 a neck curving into a "?" as a CROOK, 3 the plate standing up behind her as a hatchet or a flag, and the plate's angle
# to the handle jumped from 90 degrees (1-4) to about 115 (0, 5-7); 5-6 read as a short shovel or a dustpan with about
# 6 px of handle in front of the fists; 5's smear top a 1 px hairline, a "J" or a cane; the clods dark specks):
#   - ONE ANGLE: every view is the rest's trapezoid (narrow at the neck, the 7 px bright edge e on the far side) at the
#     chop's angle to the handle, about 117 degrees (the plate's axis turned 117 degrees from the handle's run toward the
#     fists), on a straight 2 px neck; only the handle's own angle carries the swing. The views between the quarter turns
#     were typed over a planning underlay (the plate's outline as a polygon turned to the angle and printed as pixel
#     coverage, planning only, nothing kept) and every pixel then typed and relit from the top left by hand:
#       _HB27  the rest (0, 7): the handle down 27 degrees, the plate hanging upright under it (round 1's, unchanged)
#       _HBQ   the lift (1): _HB27 a quarter turn (STANDARD §7), relit: the handle up and forward out of the fists at 63
#              degrees, the plate at face height in front of her forehead (Sun Haven's lift)
#       _HBU   the wind-up and the start of the strike (2, 4): the handle up out of the fists at about 72 degrees (a column
#              every 3 rows), the plate up and forward off its top at 45 degrees, the edge a 45 degree staircase on its
#              far side
#       _HBK   the hang behind her shoulders (3): the handle level, the plate leaning back off its back end (2 rows a
#              column), the edge across its top
#       _HBC   the chop (5-6): the handle down 45 degrees out of the fists, the plate turned 18 degrees with it, so it bites
#              in at an angle: the edge's front corner 1 px under the ground line, its back end above it
#   - 2 and 4 the plate sunk to sit partly behind the crown (Sun Haven hides it behind the head overhead): at the chop's
#     angle the plate rises up and forward off the handle's top, so round 1's sockets sunk 3 rows still left it clear above
#     the crown; with its top 8 (2) and 9 (4) rows lower than round 1's, about a third of it is behind the hair (sunk to
#     half, it hid its neck and handle and left only a small bump on her head); 3 the hang half behind the back of her head
#   - 5-6 the fists moved back along the handle to the front of the waist (grids_f B3A_ARMS_<F>['hoechop'], THRUST_HOE_E/W
#     5-6), so 8 columns of handle at 45 degrees (about 11 px) show between them and the plate (round 1: about 6 px)
#   - the smear (5): one tapered band, 2 px from its tail (no hairline), 3-5 through the middle with the light l along its
#     outside there only, widening to the plate's 8 px over its last third, continuous, no outline, in m so the plate (l, e)
#     stays the brightest; its end cut along the handle's top a row clear
#   - the clods (5-6): 2x2 soil chunks in the soil's lit (c) and dark (d) tones (the game's own dry clods, toolfx.js
#     HIT_FX.hoe), thrown up beside the bite on 5 and falling on 6; free pixels like the outline (no outline of their own).
#     No slit: the edge's corner under the ground line and the clods show the bite
PAL['c'] = '#b89670'      # round 2: a soil clod's lit tone (toolfx.js HIT_FX.hoe's dry clod), never recoloured
PAL['d'] = '#7a5a3c'      # its dark tone
FREE_LETTERS = 'cd'       # free pixels a tool part may leave unoutlined, as the outline o itself (the clods)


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


def _level(n):
    """the handle level (the hang): n columns of the 'ohMo' column, lit on top"""
    return '\n' + '\n'.join(ch * n for ch in 'ohMo')


# the lift, the wind-up and the start of the strike (1, 2, 4): the socket at the bottom left with the handle under it, a
# straight 2 px neck up and right, the plate flaring off it at 45 degrees (narrow at the neck), in m with one lit pixel
# (l) at its near top (a lit rim down the upper left too made it a symmetric diamond, an arrowhead), the edge e a 45
# degree staircase across the far end the only bright side, b along the underside toward the handle
_HBU = """
.......o.....
......oeo....
.....olmeo...
....ommmmeo..
...ommmmmmeo.
...ommmmmmmeo
...ommmmmmbbo
....ommmmbbo.
...olsobbbo..
..olsooooo...
.osso........
.ohMo........
.ohMo........"""
# its mirror (the plate up and LEFT off the handle's top), relit: the neck's lit pixel on its upper left, the handle's lit
# edge h on its left
_HBU_W = """
.....o.......
....oeo......
...oemlo.....
..oemmmmo....
.oemmmmmmo...
oemmmmmmmo...
obbmmmmmmo...
.obbmmmmo....
..obbbolso...
...ooooolso..
........osso.
........ohMo.
........ohMo."""
# the hang behind her shoulders (3): the socket at the bottom on the level handle's back end (the handle runs right from
# it, _level), the neck up and left 2 rows a column, the plate leaning back off it, the edge e across its top (2 columns
# a row), lit l under the edge and down its left, b down its right and along the underside
_HBK = """
......oo...
....ooeeo..
..ooeelbo..
.oeelmmmbo.
oelmmmmmbo.
.olmmmmmbbo
..olmmbbbo.
..omblsoo..
...oolso...
.....olso..
......oss..
......oss..
......ooo.."""
# its mirror (the handle runs left from the socket), relit from the top left: l down the plate's left, b down its right
_HBK_W = """
...oo......
..oeeoo....
..olmeeoo..
.olmmmmeeo.
.olmmmmmmeo
olmmmmmmbo.
.olmmmbbo..
..oolsbbo..
...olsoo...
..olso.....
..sso......
..sso......
..ooo......"""
# the lift (1): the rest's plate a quarter turn (STANDARD §7), relit: the handle up and forward out of the fists at 63
# degrees (a column every 2 rows, the frame's own steps under the socket), the socket at the bottom left, a 2 px neck,
# the plate forward off it at face height and hanging down toward the handle, its top lit (l), b along its underside, the
# edge e down its far end (Sun Haven's lift: the plate at face height in front, tilted with the handle)
_HBQ = """
....ooooo.
..oolllleo
.ollmmmmeo
osssmmmmeo
ossbmmmmeo
...obmmmeo
...oobmmeo
....oobbeo
......ooo."""
_HBQ_W = """
.ooooo....
oelllloo..
oemmmmllo.
oemmmmssso
oemmmmbsso
oemmmbo...
oemmboo...
oebboo....
.ooo......"""
# the chop (5-6): the socket at the top right, where the 45 degree handle (_band45) runs in from the upper left (its last
# column's foot replaced by the neck's lit pixel), a straight 2 px neck down, the plate hanging under it turned 18 degrees
# with the handle (narrow at the neck, a px of notch between its top and the handle), so it bites in at an angle: its top
# and left lit (l), b down its right, the edge e stepping down from its back end (left, above the ground) to the front
# corner (the bite, a px under the ground line)
_HBC = """
.......oo.
.......sso
.......sbo
..oooolso.
.olllolso.
.olmmmmbo.
olmmmmmbbo
olmmmmmbo.
oemmmmmbo.
.oeeemmbo.
..oooeeeo.
.....ooo.."""
_HBC_W = """
.oo.......
oss.......
osb.......
.olsoooo..
.olsolllo.
.olmmmmbo.
olmmmmmmbo
.olmmmmmbo
.olmmmmmeo
.olmmeeeo.
.oeeeooo..
..ooo....."""
# E 5's smear: from where the plate was on 4 (half behind the front of the crown) over the front and down to the plate,
# row extents chosen by hand along an arc: a 2 px tail stepping out a column a row, then a column every 2 rows, 3-5 px
# through the middle third with the light l along its outside there only, widening to the plate's 8 px (x 40-47) over its
# last third; its end cut along the handle's top a row clear of its outline
_HE_SMEAR5 = """
mm.............
.mm............
..mm...........
...mm..........
....mm.........
.....mm........
......mm.......
......mm.......
.......mm......
.......mm......
........mm.....
........mm.....
........mml....
.........mml...
.........mml...
.........mmml..
.........mmml..
..........mmml.
..........mmml.
..........mmmml
..........mmmml
.........mmmmml
.........mmmmml
........mmmmmmm
........mmmmmmm
.......mmmmmmmm
.......mmmmmmmm
.......mmmmmmmm
.......mmmmmmmm
.......mmmmmmmm
.......mmmmmmmm
.......mmmmmmmm
.......mmmmmmmm
.......mmmmmmmm
........mmmmmmm
.........mmmmmm
..........mmmmm
...........mmmm
..............m"""
_HW_SMEAR5 = '\n' + '\n'.join(r[::-1] for r in C.part(_HE_SMEAR5))

# the bite (round 1, kept for S and N): a dark 2 px slit in the ground line; 2 px clods in the outline letter
_SLIT = """
oo"""
_CLOD_H = """
oo"""
_CLOD_V = """
o
o"""
# round 2, E and W: a soil clod, a 2x2 chunk lit on its top left (c), the rest its dark tone (d)
_CLOD = """
cd
dd"""
# the handle's end under the fist at rest, closed by a column of outline
_CAP2 = """
o
o"""


def _hoe_mirror(w, parts):
    """E's placements in a box w wide, placed for W: each part at the mirrored column, a plate view swapped for its own W
    drawing typed above, a handle staircase for its mirror; the handle's vertical rows and the level handle keep their
    lit edge, and a clod its lit corner, as typed"""
    out = []
    for text, x, y in parts:
        n = len(C.part(text)[0])
        if text in _HB_W:
            t2 = _HB_W[text]
        elif text == _band(len(C.part(text)) - 3):
            t2 = _band_w(len(C.part(text)) - 3)
        elif text == _band45(n):
            t2 = _band45_w(n)
        else:
            t2 = text
        out.append((t2, w - x - n, y))
    return out


_HB_W = {_HB27: _HB27_W, _HBQ: _HBQ_W, _HBU: _HBU_W, _HBK: _HBK_W, _HBC: _HBC_W}

# ---- E (side on, facing right; the swing clockwise on screen). Placements: (origin, w, h, the main part's parts, the parts
#    laid over the body, z of the main part, tip)
#    0 rest: the handle from the fist at the hip down and forward at 27 degrees, the plate standing on the ground ahead of
#      her front toe, 4 px clear of it, its edge on the ground, the handle's end capped under the fist (round 1's)
#    1 lift: the handle in front of her face up from the fists at the shoulder (a column every 3 rows), the plate up and
#      forward off its top above the crown (front part)
#    2 wind-up: the fists behind the head, the plate up off the handle's top, a third of it behind the back of the crown
#      (back part), the neck at the hair's back edge, the handle on behind the hair into the fists
#    3 the top of the wind-up: the hoe hanging behind her shoulders on a level handle into the fists, the plate leaning back
#      off its back end, half behind the back of her head (back part; the torso a px further back, THRUST_HOE_E 3)
#    4 the start of the strike: the fists lead (in front of the bust), the plate trails a third behind the front of the
#      crown on a handle running up behind her head (back part), its rows over the collar in front above the fists
#    5 the chop: the fists at the front of the waist (THRUST_HOE_E 5), the handle down 45 degrees, the plate turned with it
#      biting in at an angle, the edge's front corner a px under the ground line; two clods thrown up beside the bite; the
#      smear from over the crown
#    6 the follow-through: the bite held (the body a px higher), the clods falling, no streak
#    7 recovery: the rest a px lower with the fist (round 1's)
_HE = {
    0: ((32, 48), 15, 14, [(_band(5), 1, 0), (_HB27, 5, 4), (_CAP2, 0, 1)], [], 'front', (42, 60)),
    1: ((30, 13), 10, 21, [(_HBQ, 0, 0)] + _steps(0, 5, 16, -1, 2), [], 'front', (38, 17)),
    2: ((9, 10), 13, 15, [(_HBU, 0, 0), (_H, 2, 13), (_H, 2, 14)], [], 'back', (18, 13)),
    3: ((3, 13), 13, 13, [(_HBK, 0, 0), (_level(4), 9, 9)], [], 'back', (7, 15)),
    4: ((23, 11), 13, 29, [(_HBU, 0, 0)] + _steps(2, 13, 16, 1, 3),
        [(_H, 5, 23), (_H, 5, 24), (_H, 6, 25), (_H, 6, 26), (_H, 6, 27), (_H, 7, 28)], 'back', (32, 14)),
    5: ((37, 45), 11, 19, [(_band45(8), 0, 0), (_HBC, 1, 7), (_CLOD, -2, 8), (_CLOD, -1, 12)], [], 'front', (45, 62)),
    6: ((37, 45), 11, 19, [(_band45(8), 0, 0), (_HBC, 1, 7), (_CLOD, -2, 12), (_CLOD, -1, 15)], [], 'front', (45, 62)),
    7: ((32, 49), 15, 14, [(_band(5), 1, 0), (_HB27, 5, 4), (_CAP2, 0, 1)], [], 'front', (42, 61)),
}
_HE_SMEAR = {5: (33, 13, _HE_SMEAR5, 'top')}
_HW_SMEAR = {5: (2, 13, _HW_SMEAR5, 'top')}
# W is E's mirror in every frame: round 1 typed W 3 for W because E's hang touched the frame's left edge; round 2's hang sits
# 3 px nearer her (its plate half behind the back of her head), so its mirror stays in the frame


def _hoe_side(spec, smears, mirror=False, own=None):
    """one facing's 8 entries from its placements (as _side does for the pick, with the hoe's own views); a part placed
    left of the box (a clod beside the bite) widens the box to the left"""
    out = []
    for k in range(8):
        if own and k in own:
            out.append(own[k])
            continue
        (x0, y0), w, h, main, over, z, tip = spec[k]
        dx = -min([0] + [x for _, x, _ in main + over])
        if dx:
            x0, w = x0 - dx, w + dx
            main = [(t, x + dx, y) for t, x, y in main]
            over = [(t, x + dx, y) for t, x, y in over]
        if mirror:
            x0, main, over, tip = 50 - x0 - w, _hoe_mirror(w, main), _hoe_mirror(w, over), (49 - tip[0], tip[1])
        g = _put(w, h, main)
        o = _put(w, h, over) if over else None
        back, front = (g, o) if z == 'back' else (None, g)
        out.append(dict(origin=(x0, y0), back=back, front=front, tip=tip, smear=smears.get(k)))
    return out


HOE['E'] = _hoe_side(_HE, _HE_SMEAR)
HOE['W'] = _hoe_side(_HE, _HW_SMEAR, mirror=True)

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
