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
#     lift and the wind-up side on) and the haft tilted 27 degrees (round 4's _H27, in the git history), were drawn over a
#     nearest-neighbour turn of _HEAD_UP as an underlay (planning only) and every pixel then retyped and relit by hand;
#     _H45CW is _H45 at a quarter turn, retyped and relit. Round 4's end-on hits facing S and N
#     (_EDGE_S, _EDGE_N) are in the git history.
#   - THE SMEAR (frame 5): ONE tapered band over the path the head travelled from frame 4 to frame 5 only, in the steel's
#     two light steps (l outside, m inside), no outline: 1 px at the tail, widening to the head's width over its last
#     third. Side on about 120 degrees from over the crown down the front into the head (the back half gone); facing S
#     from the crown down the right of the hair into the head centred under the boots' hem (rows 56-63); facing N down
#     the left of the hair into the head 5 px above the sole line. The bands were laid over an ellipse underlay (planning
#     only) and every pixel cleaned by hand.
#   - frame 6 a short tapered streak in the mid tone m along the travel, no outline (round 3's 3 px bar read as a bottle).
#   - facing S and N 2-4 the haft tilted (2-3 a 1:2 step, about 27 degrees; 4 the head trailing, tilted back to 45
#     degrees while the knot drops), the knot held by a little forearm (grids_f 'overhead', 'come').
# Round 5 (the coordinator's rulings on the blind round 4: S 5.5, E 6.0, N 5.0, W 6.0; hidden swing 5.5; E and W PASS and
# are locked at round 4, sheet.py TOOL_LOCKS):
#   - facing S and N ONE LIE through 2-6 (the head showed its flat side beside the fists, moved out on 4 and turned end on
#     at the hit): the head end on and centred over the fists (_END_UP, lopsided: the bit flaring to one side, the butt
#     2 px out on the other), 4 dropped back behind the fists, turned over for the hit (_END_DOWN); facing N the hit
#     lands at hip height beside her with 5 rows of handle from her fist (_N_HIT)
#   - the smear head-wide (6-7 px) over its last third, filled toward her (S over its last 8 rows), so it blends into the
#     head instead of reading as part of the tool (a scythe or sickle)
#   - E and W 4 and 5 are LOCK POLISH (sheet.py TOOL_POLISH): 4 three rows of the haft in front over the collar just above
#     the fists; 5 the smear widened. Kept only if it doesn't score lower than the round 4 locks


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
# _H45 a quarter turn clockwise (facing S 1, the heft): the haft down and left out of the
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

# Round 5 (the coordinator on the blind round 4: facing S and N the head showed its flat side 7-10 px beside the fists, moved
# further out on 4 and turned a quarter to end on at the hit, so the chop read as coming down beside her): ONE LIE
# through 2-6, the head end on (the swing comes at the camera, or goes away from it), centred over the fists and turned
# over for the hit. Lopsided (the r2 lamp lesson): the bit a flared crescent (e) flaring out to one side only, its edge
# sloping off that side, the other side straight down to the butt standing 2 px out from the eye (b), the cheek's lit
# face (l) under the edge (a crescent across the whole top read as a mushroom or an anvil)
_END_UP = """
..oooo......
.oeeeeoo....
oeelllllo...
oelmmmmmlo..
.oolmmmmmo..
...oolmmbo..
....olmmbo..
...oolmsbboo
..obsslsbbbo
..oooohMoooo
.....ohMo..."""
# facing N (from behind) the same head seen from its other side: mirrored, relit (the butt to the left)
_END_UP_N = """
......oooo..
....ooeeeeo.
...ollllleeo
..olmmmmmleo
..olmmmmmoo.
..olmmboo...
..olmmbo....
oobbsmloo...
obbbslssbo..
oooohMoooo..
...ohMo....."""
# the hit, turned over (the bit down, the eye and the butt up at the fists, the haft hidden in them), 8 rows so the edge
# lands on row 62 with its outline on the frame's last row; 6 shows a row of the haft between the risen fists and the
# head left planted in the log
_END_DOWN = """
..oooooooooo
..olssmsbbbo
...oolmsbboo
...olmmmbo..
.oolmmmmbo..
oelmmmmmbo..
oeeeeeembo..
.oooooooo..."""
_END_DOWN6 = """
..oooohMoooo
..olssmsbbbo
...oolmsbboo
...olmmmbo..
.oolmmmmbo..
oelmmmmmbo..
oeeeeeembo..
.oooooooo..."""
# facing N the hit lands away from the camera, at hip height beside her (y 41-48), the head turned over and mirrored;
# the handle (4 rows) runs from her fist past the hip up into the eye, over the head (it is nearer the camera)
_END_DOWN_N = """
oooooooooo..
obbbsmssbo..
oobbsmloo...
..olmmmbo...
..olmmmmboo.
..olmmmmmbeo
..olmeeeeeeo
...oooooooo."""


_N_HIT = _put(12, 8, [(_END_DOWN_N, 0, 0), (_H, 3, 2), (_H, 3, 3), (_H, 4, 4), (_H, 5, 5), (_H, 6, 6)])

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
................mml
...............mmml
..............mmmll
.............mmmmll
............mmmmlll
............mmmmlll
............mmmmlll
............mmmmlll
............mmmmlll
............mmmmlll
............mmmmlll
............mmmmlll
............mmmmlll
............mmmmlll
............mmmmlll
...........mmmmlll.
...........mmmmlll.
...........mmmmlll."""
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
lmm................
lmmm...............
llmmm..............
llmmmm.............
lllmmmm............
lllmmmm............
lllmmmm............
lllmmmm............
lllmmmm............
lllmmmm............
lllmmmm............
lllmmmm............
lllmmmm............
lllmmmm............
lllmmmm............
.lllmmmm...........
.lllmmmm...........
.lllmmmm..........."""
_S_SMEAR5 = """
mm..............
..m.............
...m............
....m...........
.....m..........
......m.........
.......m........
........m.......
.........m......
..........m.....
...........m....
...........m....
............m...
............m...
.............m..
.............m..
.............mm.
.............mm.
..............mm
..............mm
..............mm
..............mm
..............mm
..............mm
..............mm
.............mml
.............mml
.............mml
............mml.
............mml.
...........mmml.
...........mmml.
..........mmml..
..........mmml..
.........mmmll..
.........mmmll..
........mmmll...
........mmmll...
.......mmmmll...
.......mmmmll...
.......mmmmll...
......mmmmmll...
.....mmmmmll....
....mmmmmll.....
...mmmmmll......
..mmmmmll.......
.mmmmmll........
.mmmmll.........
..mmmmll........"""
_N_SMEAR5 = """
...............m
..............m.
.............m..
............m...
...........m....
..........m.....
.........m......
........m.......
.......m........
......m.........
......m.........
.....m..........
.....m..........
....m...........
....m...........
...mm...........
...mm...........
..mm............
..mm............
..mm............
..mm............
..mm............
.lmm............
.lmm............
.lmmm...........
llmmmm..........
lllmmmm.........
lllmmmm.........
lllmmmm.........
lllmmmm.........
.lllmmmm........
.lllmmmm........"""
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
.......m
......mm
.....mm.
....mm..
...mm...
..mm....
.mm.....
mm......"""
_N_STREAK6 = """
m..
m..
mm.
mm.
mm.
.mm
.mm
.mm"""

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
                                   _steps(6, 31, 4, 0) + _steps(7, 35, 3, 0)),
         front=_put(12, 38, [(_H, 6, 34), (_H, 7, 35), (_H, 7, 36)]), tip=(35, 6), smear=None),   # 4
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
                                   _steps(2, 31, 4, 0) + _steps(1, 35, 3, 0)),
         front=_put(12, 38, [(_H, 2, 34), (_H, 1, 35), (_H, 1, 36)]), tip=(14, 6), smear=None),   # 4
    dict(origin=(2, 51), back=None, front=_STRIKE_W, tip=(6, 61), smear=(3, 7, _W_SMEAR5, 'top')),   # 5
    dict(origin=(2, 50), back=None, front=_STRIKE_W, tip=(6, 60), smear=(4, 42, _W_STREAK6, 'top')),   # 6
    dict(origin=(5, 49), back=None, front=_put(13, 13, _steps(9, 0, 2, -1) + [(_H, 8, 2), (_READY_W, 0, 3)]),
         tip=(6, 56), smear=None),   # 7
]

# ---- S (from the front; the swing toward the camera, straight at the log in front of her)
#    0 ready: the haft stepping down and out from the knot's lower right to the head on the ground right of her left boot
#    1 the start of the lift: the fists at the belly heft the axe up across her left arm, the head beside her hair
#    2-3 wind-up (round 5: one lie, centred): the knot over the crown held by a little forearm (grids_f), the head end on
#      straight above it (_END_UP: the bit flaring to her right, the butt to her left; back part); 3 a px higher with the
#      body
#    4 the start of the strike: the knot drops onto the crown (the hands leading) and the head drops back behind it, 3 px
#      lower than on 3, still centred (its neck hidden behind the fists: tilted back)
#    5 strike: the same head turned over (_END_DOWN), under the fists, its edge on row 62 (the frame's foot caps it 1 px
#      past the soles); the smear (z top) from where the head was on 4 down the right of the hair, as wide as the head
#      over its last 8 rows, into the head
#    6 follow-through: the body a px higher, the head left planted with a row of the handle showing, a short streak;
#      7 = 0 with the knot a px lower
AXE['S'] = [
    dict(origin=(28, 49), back=None, front=_put(15, 13, _steps(0, 0, 3, 1) + [(_READY_E, 3, 3)]),
         tip=(41, 56), smear=None),   # 0
    dict(origin=(28, 31), back=None, front=_put(20, 13, [(_H45CW, 5, 0)] + _steps(4, 7, 5, -1)),
         tip=(46, 38), smear=None),   # 1
    dict(origin=(17, 1), back=_END_UP, front=None, tip=(20, 2), smear=None),   # 2
    dict(origin=(17, 0), back=_END_UP, front=None, tip=(20, 1), smear=None),   # 3
    dict(origin=(17, 5), back=_END_UP, front=None, tip=(20, 6), smear=None),   # 4
    dict(origin=(19, 56), back=None, front=_END_DOWN, tip=(24, 62), smear=(29, 8, _S_SMEAR5, 'top')),   # 5
    dict(origin=(19, 56), back=None, front=_END_DOWN6, tip=(24, 62), smear=(31, 48, _S_STREAK6, 'top')),   # 6
    dict(origin=(29, 50), back=None, front=_put(14, 12, _steps(0, 0, 2, 1) + [(_READY_E, 2, 2)]),
         tip=(41, 56), smear=None),   # 7
]

# ---- N (from behind): S's swing turned round, away from the camera. The axe is in front of her, so every part is the
#    BACK part and her body hides what it covers.
#    0 and 7: the head on the ground past her left boot, the haft going up into her hip
#    1: her left fist past her outline (grids_f lift_n), the haft up and out to the head (45 degrees) beside her hair
#    2-4: S's (round 5): the head end on over the knot, seen from its other side (_END_UP_N); 4 dropped back behind it
#    5: her left arm doing the hit (hit_n): the fist past her hip's outline, the handle running 5 rows up from it into
#      the eye of the head, which lands away from the camera at hip height (its edge on y 47) beside her, the handle over
#      it (nearer the camera); the smear (z back) down the left of the hair, as wide as the head at its end
#    6: the body a px higher, the head left planted, a short streak
AXE['N'] = [
    dict(origin=(5, 48), back=_put(16, 14, _steps(12, 0, 4, -1) + [(_READY_W, 0, 4)]), front=None,
         tip=(6, 56), smear=None),   # 0
    dict(origin=(0, 22), back=_put(16, 22, [(_H45, 0, 0)] + _steps(3, 11, 11, 1, 2)), front=None,
         tip=(10, 27), smear=None),   # 1
    dict(origin=(19, 1), back=_END_UP_N, front=None, tip=(27, 2), smear=None),   # 2
    dict(origin=(19, 0), back=_END_UP_N, front=None, tip=(27, 1), smear=None),   # 3
    dict(origin=(19, 5), back=_END_UP_N, front=None, tip=(27, 6), smear=None),   # 4
    dict(origin=(4, 41), back=_N_HIT, front=None, tip=(7, 47), smear=(3, 9, _N_SMEAR5, 'back')),   # 5
    dict(origin=(4, 41), back=_N_HIT, front=None, tip=(7, 47), smear=(5, 33, _N_STREAK6, 'back')),   # 6
    dict(origin=(5, 48), back=_put(16, 14, _steps(12, 0, 4, -1) + [(_READY_W, 0, 4)]), front=None,
         tip=(6, 56), smear=None),   # 7
]
