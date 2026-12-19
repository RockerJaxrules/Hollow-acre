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
TOOLS = ('axe',)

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
