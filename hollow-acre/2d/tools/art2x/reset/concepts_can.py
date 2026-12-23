#!/usr/bin/env python3
"""concepts_can.py: concept-first STAGING thumbnails for HER WATERING CAN facing S (toward the camera) and facing N (seen
from behind), as the axe's front and back swings were staged (concepts_fb.py; OWNER_QUEUE decisions 16 and 26).

    python3 -I concepts_can.py check                 every option's 8 frames drawn in B and T only, the can off her face,
                                                     every tip on the can; prints the can's flat pixels per frame, what
                                                     changes frame to frame, and where the water lands against the tile
    python3 -I concepts_can.py review <folder>       round 1's critic folder (see review)
    python3 -I concepts_can.py verify <judge dir>    rebuild every round's folder and compare it byte for byte with
                                                     <judge dir>/her_can_concepts_r<n> (the hand-written brief left out)
    python3 -I concepts_can.py notes                 the written note per option (the tilt, where the water lands, what
                                                     the engine would need)
    python3 -I concepts_can.py show <id> <k>         one frame printed as text with a ruler (for typing the layers)

Why: her can side on (E and W) passed at round 1 and is locked (tools_f.CAN, grids_f.THRUST_CAN_E/W). Facing S and N the
can has only working versions (a tank seen end on at her hip: in flat value a bag hanging from her hand), and every front
and back tool action parked until its STAGING was judged first, as flat silhouettes. So here: three stagings per facing,
each a different idea (which hand, how far out, which view of the can, how it tips, what her body does), every frame of
the action, and a blind critic picks before any pixel is drawn.

What a thumbnail is: FLAT VALUES ONLY.
  B  her body (every pixel of her figure, arms included, one dark tone; her outline counts as body)
  T  the can (its metal in one mid tone; its outline is left out, as concepts_fb leaves the axe's: it is her near-black)
  M  the water (one light tone): the ENGINE's stream, drawn here flat along the engine's own path (toolfx.js waterStream:
     x by the root of the way, y by its square, 2 px wide, a puddle and two hopping drops where it lands), from the frame's
     TIP, the rose's mouth, on the pour frames 3-6. The water is not her art (LESSONS "the water belongs to the engine")
Her body is her LOCKED figure (grids_f through sample.b3a_frame: the can's own table's legs, give of the knees and hair per
frame), changed only where the pose changes: the arms are typed here per option, flat, or are her locked arm parts. The
side-on can is the LOCKED can's own three drawings (tools_f _CV0, _CV25, _CV50 and their W drawings), placed, never
redrawn; the views a front or back staging needs (the can turned three quarters toward or away from the camera, or end
on) are typed here as flat silhouettes at the same tank size. Nothing here touches a lock: grids_f, tools_f, sample and
core are only read.

THE GEOMETRY, read from the engine (src/, read only):
  - the action: game.js doWater -> startAnim('water', 1.1): main.js frameOf plays the 8 thrust frames evenly, 137.5 ms each
    (not the swing's TH); the engine pours on frames 3-6 (main.js `pour`); the square turns wet at 0.55 of the action
    (game.js a.fireAt), inside frame 4
  - the square: she waters a tilled square holding a crop (tapact.js tileUse), 32 px a side (world.js PPM 32). There is no
    walk-in for the can. A tap or click stands her 0.78 m from its middle on her own column (tapact.js tapStand: 25 px);
    the keyboard takes the square 0.8 m ahead of wherever she stands (game.js targetTile), so its middle can lie 10-42 px
    ahead and up to 16 px to either side. Drawn here at the tap's spot: facing S the square's middle 25 px under her feet
    (frame px (24, 85), the square x 8-39, y 69-100, all of it BELOW her 48x64 frame); facing N 25 px above them ((24, 35),
    the square x 8-39, y 19-50: behind her head and body, 26 and 13 px wide, so only a 3 px strip beside her hair and a
    9 x 14 corner beside her waist show)
  - the water today: facing S the stream runs from the tip to the square's middle + (3, -3) (main.js wto); facing N it only
    falls 6 px from the tip, beside the can (main.js nst + [3, 6]). The tip is the drawn can's (src/sh1.js SH_TIPAT)
  - behind the reset flag the engine already walks her to a drawn spot for the axe (decision 17; body_f.json tools._axe
    target: facing N the stump's anchor 16 px east and 17 px north of her feet). Facing N every option is shown TWICE: at
    the game's own spot, and with the can's square at that same spot (the PROPOSED placement; nothing assumes it)

Round 1, the options (the note per option is in OPTIONS and printed by `notes`):
  facing S   SA  her right hand, the can beside her right hip, turned three quarters to the camera, tipped in and down
             SB  both hands, the can centred in front of her, end on, tipped at the camera
             SC  her left hand, the can side on (its locked view), swung in across her front, the rose at her toe
  facing N   NA  her right hand, the can held out beside her waist, three quarters from behind, lifted and tipped AWAY
             NB  her right arm straight out, the can side on (its locked view), tipped as it is side on
             NC  both hands, the can in front of her (her body hides half the tank), the spout out past her right side
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import core as C
import grids_f as G
import sample
import tools_f as TF

# ---- the flat values (concepts_fb's own, so the two streams' sheets read alike) ---------------------------------------
GROUND = '#e4dfd6'                  # a plain light ground, L* about 89
TILE = '#d2ccc0'                    # the square she waters, on the plain ground: a faint step under it (never a value)
TONE = {'B': '#2a2530',             # her body, L* about 15
        'T': '#7c7479',             # the can, L* about 50
        'M': '#bab2a7'}             # the water, L* about 73
MARK = (224, 33, 138, 255)          # the tip's mark on the tips pictures
CAN_MS = [140] * 8                  # 1.1 s over 8 even frames (137.5 ms; a GIF's times are in 10 ms steps)
CAN_REST_MS = 400                   # the hold at the ready between waterings (judge.py CAN_REST_MS)
POUR = (3, 4, 5, 6)                 # main.js `pour`
WET_FROM = 4                        # game.js: the action fires at 0.55 of 1.1 s, inside frame 4
ALL = tuple(range(8))
PPM = 32
STAND = round(0.78 * PPM)           # tapact.js tapStand: 25 px
SPOT_N = (16, -17)                  # the axe's drawn spot facing N (body_f.json tools._axe.target N), proposed for the can
PAD = {'S': (8, 0, 8, 44), 'N': (8, 8, 24, 8)}       # ground round her frame in a shot: left, top, right, bottom


def flat(rows, letter='T', drop='o'):
    """a typed part -> its footprint in one flat letter (the tool's outline o dropped, as concepts_fb.as_tone_rows)"""
    return [''.join('.' if ch in drop else (letter if ch not in '.,' else ch) for ch in r) for r in C.part(rows)]


# ---- the can's flat views ---------------------------------------------------------------------------------------------
# VIEW[name] = (rows in T, tip, fist): the tip is the rose's mouth, where the water starts; the fist is where her fist
# closes on the handle (the top left of a 4x3 fist, or of the 6x3 knot of two), all in the view's own grid.
# The locked side views (tools_f): the rose's mouth per tools_f._CV_TIP; the fist over the handle's collar as tools_f says
VIEW = {
    'E0': (flat(TF._CV0), (18, 1), (4, -2)), 'E25': (flat(TF._CV25), (19, 11), (9, 0)),
    'E50': (flat(TF._CV50), (18, 14), (11, 0)),
    'W0': (flat(TF._CV0_W), (1, 1), (12, -2)), 'W25': (flat(TF._CV25_W), (1, 11), (8, 0)),
    'W50': (flat(TF._CV50_W), (1, 14), (5, 0)),
}
# facing S, three quarters toward the camera, the spout coming toward it and to the screen's right: a 9 px tank, the
# handle's arch over it, a short spout kinked off the tank's lower front, the rose's flare at its end (the lowest part)
VIEW['Q0'] = (flat("""
....TTTT..........
...TT..TT.........
...T....T.........
..TTTTTTTTT.......
..TTTTTTTTT.......
..TTTTTTTTT.......
..TTTTTTTTT.....TT
..TTTTTTTTTT...TTT
..TTTTTTTTTTTT.TTT
..TTTTTTTTT.TTTTTT
...TTTTTTT....TTT.
"""), (16, 10), (4, -2))
VIEW['Q25'] = (flat("""
....TTTT..........
...TT..TT.........
..TTTTTTTT........
..TTTTTTTTT.......
..TTTTTTTTT.......
..TTTTTTTTT.......
..TTTTTTTTTT......
...TTTTTTTTTT.....
...TTTTTTTT.TT..T.
....TTTTTT...TTTT.
..............TTTT
.............TTTT.
..............TT..
"""), (14, 12), (4, -2))
VIEW['Q50'] = (flat("""
.....TTT.........
....TT.TT........
...TTTTTTT.......
..TTTTTTTTT......
.TTTTTTTTTT......
.TTTTTTTTTT......
.TTTTTTTTTT......
.TTTTTTTTTTT.....
..TTTTTTTTTTT....
...TTTTTT..TT....
............TT...
............TTT..
...........TTTTT.
..........TTTTTT.
...........TTTT..
"""), (13, 14), (4, -2))
# facing S, end on, the spout pointing at the camera: the tank's front under the handle's arch; level, the rose's lower
# rim shows under the tank; tipped at the camera, the spout hangs out under the tank as a neck and the rose's face is
# the lowest, widest part
VIEW['F0'] = (flat("""
...TTTT...
..TT..TT..
.TTTTTTTT.
TTTTTTTTTT
TTTTTTTTTT
TTTTTTTTTT
TTTTTTTTTT
TTTTTTTTTT
TTTTTTTTTT
.TTTTTTTT.
...TTTT...
...TTTT...
"""), (4, 11), (2, -2))
VIEW['F25'] = (flat("""
...TTTT...
..TT..TT..
.TTTTTTTT.
TTTTTTTTTT
TTTTTTTTTT
TTTTTTTTTT
TTTTTTTTTT
TTTTTTTTTT
.TTTTTTTT.
....TT....
..TTTTTT..
..TTTTTT..
...TTTT...
"""), (4, 12), (2, -2))
VIEW['F50'] = (flat("""
...TTTT...
..TT..TT..
.TTTTTTTT.
TTTTTTTTTT
TTTTTTTTTT
TTTTTTTTTT
TTTTTTTTTT
.TTTTTTTT.
..TTTTTT..
....TT....
....TT....
....TT....
..TTTTTT..
.TTTTTTTT.
..TTTTTT..
"""), (4, 14), (2, -2))
# facing N, three quarters from behind, the spout going away and to the screen's right (so up the screen): level, the
# spout rises off the tank's far side to the rose, the highest part; tipped AWAY, the tank's foot swings toward the
# camera (a taller tank), the spout shortens and stands steeper, the rose over the tank's far corner
VIEW['R0'] = (flat("""
............TT.
...TTTT....TTTT
..TT..TT...TTT.
.TTTTTTTTT.TT..
.TTTTTTTTTTT...
.TTTTTTTTTT....
.TTTTTTTTTT....
.TTTTTTTTT.....
.TTTTTTTTT.....
.TTTTTTTTT.....
..TTTTTTT......
"""), (13, 1), (3, -1))
VIEW['R25'] = (flat("""
...........TT..
...TTTT...TTTT.
..TT..TT..TTT..
.TTTTTTTTTTT...
.TTTTTTTTTT....
.TTTTTTTTTT....
.TTTTTTTTT.....
.TTTTTTTTT.....
.TTTTTTTTT.....
.TTTTTTTTT.....
..TTTTTTT......
"""), (12, 1), (3, -1))
VIEW['R50'] = (flat("""
............TT.
...TTT.....TTTT
..TT.TT....TTT.
.TTTTTTTT..TT..
.TTTTTTTTTTT...
TTTTTTTTTTT....
TTTTTTTTTT.....
TTTTTTTTTT.....
TTTTTTTTTT.....
TTTTTTTTT......
.TTTTTTTT......
..TTTTTT.......
"""), (13, 1), (2, -1))

FIST = ['BBBB', 'BBBB', 'BBBB']
KNOT = ['BBBBBB', 'BBBBBB', 'BBBBBB']        # two fists together


def spans(z, lst, letter='B'):
    """a typed shape as (row, first column, last column) spans, one per row -> a layer at (0, 0)"""
    rows = [['.'] * C.FW for _ in range(C.FH)]
    for y, a, b in lst:
        for x in range(a, b + 1):
            rows[y][x] = letter
    return (z, 0, 0, [''.join(r) for r in rows])


def moved(layer, dx=0, dy=0):
    z, x0, y0, rows = layer
    return (z, x0 + dx, y0 + dy, rows)


def can(view, x0, y0, z='top', fist=FIST, fz='top'):
    """the can's view placed at (x0, y0) and her fist (or the knot of both) on its handle -> (layers, tip)"""
    rows, (tx, ty), (fx, fy) = VIEW[view]
    L = [(z, x0, y0, rows)]
    if fist:
        L.append((fz, x0 + fx, y0 + fy, fist))
    return L, (x0 + tx, y0 + ty)


def body(f, k, arms=(), **over):
    """her locked body for the can's frame k facing f, in B: the can's own table (grids_f.THRUST_CAN_<F>: the knees give a
    pixel on 4, 5 and 7, the hair trails on 1, 3 and 6) with the given locked arm parts (grids_f.B3A_ARMS_<F>) and nothing
    else of its arms; over: a lean or a bow typed for the option (torso bands, head)"""
    s = dict(getattr(G, 'THRUST_CAN_' + f)[k])
    s['arms'] = [(a, 'over') for a in arms]
    s.update(over)
    out = C.compose(sample.b3a_frame('f', f, s))
    out[out != '.'] = 'B'
    return out


DY = [0, 0, 0, 0, 1, 1, 0, 1]       # the body's give per frame (grids_f.THRUST_CAN_S and _N: dy), which her arms follow

OPTIONS = {}      # {id: {'f', 'line', 'note', 'frames': [8 x dict(base, layers, tip)], 'fall': N only, the stream's fall}}


def option(oid, f, line, note, frames, fall=None):
    assert len(frames) == 8, oid
    OPTIONS[oid] = dict(f=f, line=line, note=note, frames=frames, fall=fall)


def fr(base, *parts):
    """a frame: the body, then layers and (layers, tip) pairs from can(); the last tip given is the frame's"""
    layers, tip = [], None
    for p in parts:
        if isinstance(p, tuple) and len(p) == 2 and isinstance(p[0], list):
            layers += p[0]
            tip = p[1]
        else:
            layers.append(p)
    return dict(base=base, layers=layers, tip=tip)


# ======================================================================================================================
# FACING S
# ======================================================================================================================
# SA: her RIGHT hand (the screen's left). The can hangs beside her right hip, clear of her body, turned three quarters to
# the camera; she lifts it a row, tips it in and toward the camera (the tank barely moves, the spout swings down), and the
# rose ends the lowest thing in the frame, just outside her right boot. Her other arm hangs (her locked easy arm with its
# fist at the hip). Upright; the knees give a pixel on the hold.
_SA_ARM = [(38, 16, 18), (39, 15, 18), (40, 14, 17), (41, 13, 16), (42, 12, 15), (43, 11, 14)]       # out and down


def _sa(k, view, x0, y0):
    d = DY[k]
    return fr(body('S', k, ['cansr_hang']), moved(spans('top', _SA_ARM), 0, d), can(view, x0, y0 + d))


option('SA', 'S', 'SA  her right hand, beside her hip, three quarters to the camera',
       "Her right hand (the screen's left), the arm out and down, the can clear of her hip and turned three "
       'quarters to the camera, its spout pointing in and toward it. THE TILT: about 45 degrees in and toward '
       'the camera on 3-5 (half on 2 and 6); the tank stays where it hangs, the spout swings down, and the rose '
       'ends the lowest thing in the frame (rows 58-62) at the outer edge of her right boot. THE WATER: falls '
       "20-22 px from the rose (17, 60-62) to the square's middle row, 4 px left of its middle: a long thin fall "
       'below her frame, on the square. THE ENGINE: facing S the stream must fall UNDER THE ROSE (its column '
       "moved at most 3 px toward the square's middle), not run to the middle + 3 as today (from this rose "
       "today's aim shoots 10 px sideways along her soles before it falls); no placement.",
       [_sa(0, 'Q0', 4, 46), _sa(1, 'Q0', 4, 45), _sa(2, 'Q25', 4, 45), _sa(3, 'Q50', 4, 46), _sa(4, 'Q50', 4, 46),
        _sa(5, 'Q50', 4, 47), _sa(6, 'Q25', 4, 46), _sa(7, 'Q0', 4, 46)])

# SB: BOTH hands, the can centred in front of her, end on. It hangs from the knot of her fists at her belt, in front of
# her apron (never at her chest); she tips it at the camera: the spout drops out under the tank as a neck, the rose's face
# is the lowest and widest part, in front of her boots. She bows a pixel into the pour.
_SB_ARMS = [(38, 15, 17), (39, 15, 17), (40, 15, 18), (41, 16, 19), (42, 17, 20),
            (38, 31, 33), (39, 31, 33), (40, 30, 33), (41, 29, 32), (42, 28, 31)]


def _sb(k, view, y0, bow=0):
    d = DY[k]
    over = dict(head=(0, 1)) if bow else {}
    arms = [(y, a, b) for y, a, b in _SB_ARMS]
    L = [spans('top', arms[:5]), spans('top', arms[5:])]
    return fr(body('S', k, **over), *[moved(x, 0, d) for x in L], can(view, 19, y0 + d, fist=KNOT))


option('SB', 'S', 'SB  both hands, centred in front of her, end on',
       'Both hands, the fists together at her belt, the can hanging in front of her apron and seen END ON (the '
       'spout points at the camera). THE TILT: tipped at the camera on 3-5: the spout hangs out under the tank '
       "as a 3-row neck and the rose's face is the lowest, widest part, over the tops of her boots; she bows a "
       "pixel. THE WATER: falls 20-22 px straight down from the rose (23, 60-62) to the square's middle row, 2 "
       "px right of its middle. THE ENGINE: nothing new (today's aim, the middle + 3, is a pixel from this one); "
       'no placement.',
       [_sb(0, 'F0', 45), _sb(1, 'F0', 44), _sb(2, 'F25', 45), _sb(3, 'F50', 46, 1), _sb(4, 'F50', 46, 1),
        _sb(5, 'F50', 47, 1), _sb(6, 'F25', 46), _sb(7, 'F0', 45)])

# SC: her LEFT hand (the screen's right). The can is the locked side view, seen side on while she faces the camera: at
# the ready it hangs level beside her left hip, the spout pointing in; she swings it in and tips it over (the hand comes
# in to her hip as the tank stands on its corner), so the spout crosses her left shin and the rose ends on her left toe,
# in front of her feet. Her other hand rests on her hip (her locked akimbo arm); her shoulders sway a pixel away.
_SC_OUT = [(38, 30, 33), (39, 31, 34), (40, 32, 35), (41, 33, 36), (42, 34, 37), (43, 35, 38)]       # 0, 1, 7
_SC_MID = [(38, 30, 33), (39, 31, 34), (40, 31, 34), (41, 32, 35), (42, 33, 36), (43, 33, 36), (44, 34, 37)]     # 2, 6
_SC_IN = [(38, 30, 33), (39, 30, 33), (40, 30, 33), (41, 30, 33), (42, 30, 33), (43, 30, 33), (44, 30, 33),
          (45, 30, 33)]                                                                             # 3-5: straight down
_SWAY = [(0, 6, -1), (6, 10, 0), (10, 12, 0)]


def _sc(k, arm, view, x0, y0, sway=False):
    d = DY[k]
    over = dict(torso=_SWAY) if sway else {}
    return fr(body('S', k, ['cansl'], **over), moved(spans('top', arm), 0, d), can(view, x0, y0 + d))


option('SC', 'S', 'SC  her left hand, the can side on, swung in across her front',
       "Her left hand (the screen's right); the can is its locked SIDE view. At the ready it hangs level beside "
       'her left hip, the spout pointing in across her lap. THE TILT: about 50 degrees on 3-5 (27 on 2 and 6), '
       'as side on: her hand comes in to her hip, the tank stands on its corner outside her thigh, the spout '
       'crosses her left shin and the rose ends on her left toe (rows 57-61), the lowest thing in the frame. THE '
       "WATER: falls 21-22 px straight down from the rose (27, 60-61), in front of her feet, to the square's "
       "middle row, 3 px right of its middle. THE ENGINE: nothing new (today's aim is the middle + 3: straight "
       'under this rose); no placement.',
       [_sc(0, _SC_OUT, 'W0', 24, 46), _sc(1, _SC_OUT, 'W0', 24, 45), _sc(2, _SC_MID, 'W25', 26, 45),
        _sc(3, _SC_IN, 'W50', 26, 46, True), _sc(4, _SC_IN, 'W50', 26, 46, True), _sc(5, _SC_IN, 'W50', 25, 46, True),
        _sc(6, _SC_MID, 'W25', 26, 45), _sc(7, _SC_OUT, 'W0', 24, 46)])

# ======================================================================================================================
# FACING N
# ======================================================================================================================
# Her left arm hangs (her locked easy arm) in NA and NB. What is in front of her is BEHIND her on the screen: a can layer
# with z 'back' is drawn under her body.
# NA: her RIGHT hand. At the ready the can hangs low beside her right hip, clear of her; she LIFTS it out to waist height
# (the lift is the move that shows from behind) and tips it AWAY: the spout stands steeper and shorter, the rose the
# highest part, beside her elbow, and the water falls from it onto the ground beyond.
_NA_LOW = [(38, 30, 33), (39, 31, 34), (40, 32, 35), (41, 33, 36), (42, 33, 36), (43, 34, 37)]      # 0, 7: hanging out
_NA_MID = [(38, 30, 33), (39, 31, 35), (40, 32, 36), (41, 34, 37)]                                  # 1, 6
_NA_UP = [(38, 30, 32), (39, 31, 34), (40, 32, 36), (41, 33, 36)]                                   # 2-6: the elbow out and low


def _na(k, arm, view, x0, y0):
    d = DY[k]
    return fr(body('N', k, ['cannl']), moved(spans('top', arm), 0, d), can(view, x0, y0 + d, z='back'))


option('NA', 'N', 'NA  her right hand, held out beside her waist, lifted and tipped away',
       'Her right hand; the can clear of her body on her right, seen three quarters from behind (the spout goes '
       'away and to the right, so UP the screen). At the ready it hangs low beside her hip; she LIFTS it 7 px to '
       "her waist, her elbow out, and tips it AWAY. THE TILT: away from the camera: the tank's foot swings "
       'toward the camera, the spout stands steeper, and the rose is the HIGHEST part (rows 38-40), out past her '
       "elbow at the frame's right edge. THE WATER: falls 12 px from the rose (46, 39-40) past the tank to the "
       "ground beside her hip (48, 51-52). At the game's own spot that is 9 px right of the square and a row or "
       'two under it: no part of the square that shows past her is free (her head and body cover it, and the can '
       "fills the corner beside her waist). With the square at the axe's spot it lands ON it, 8 px right of its "
       "middle and 8-9 px nearer her. THE ENGINE: facing N the fall's length is the row's own (12 px; today 6), "
       "and the PLACEMENT: her spot for a square north of her is the axe's (the square's middle 16 px east and "
       '17 px north of her feet).',
       [_na(0, _NA_LOW, 'R0', 31, 45), _na(1, _NA_MID, 'R0', 32, 42), _na(2, _NA_UP, 'R25', 32, 39),
        _na(3, _NA_UP, 'R50', 33, 38), _na(4, _NA_UP, 'R50', 33, 38), _na(5, _NA_UP, 'R50', 33, 37),
        _na(6, _NA_UP, 'R25', 32, 39), _na(7, _NA_LOW, 'R0', 31, 45)], fall=12)

# NB: her RIGHT arm straight out to the side; the can is the locked side view, pointing to the screen's right, tipped as
# it is side on (the spout swings down). The rose can not be higher than her waist this way, so the water lands low.
_NB_LOW = [(38, 30, 33), (39, 30, 33), (40, 30, 33), (41, 30, 34), (42, 31, 34), (43, 31, 34)]      # 0, 7: hanging
_NB_OUT = [(37, 31, 36), (38, 30, 37), (39, 31, 37)]                                                # 1-6: straight out


def _nb(k, arm, view, x0, y0):
    d = DY[k]
    return fr(body('N', k, ['cannl']), moved(spans('top', arm), 0, d), can(view, x0, y0 + d, z='back'))


option('NB', 'N', 'NB  her right arm straight out, the can side on',
       "Her right arm; the can is its locked SIDE view, pointing to the screen's right. At the ready it hangs "
       'beside her hip; she lifts it straight out at shoulder height. THE TILT: as side on, 27 degrees on 2 and '
       '6 and about 50 on 3-5: the spout swings DOWN, and the rose ends at knee height (rows 50-55) near the '
       "frame's right edge. THE WATER: falls 7 px from the rose (44-45, 53-54) to rows 60-61, level with her "
       "soles. At the game's own spot that is 7 px right of the square and 10 rows under it: the ground beside "
       "her, the square to her EAST. Even with the square at the axe's spot it lands 2-3 rows under the square's "
       "last row. THE ENGINE: the fall's length (7 px), and a placement nearer still than the axe's (the "
       "square's middle no more than 14 px north of her feet): a can tipped as it is side on cannot hold its "
       'rose above her waist, so it waters the ground beside her.',
       [_nb(0, _NB_LOW, 'E0', 28, 46), _nb(1, _NB_OUT, 'E0', 28, 41), _nb(2, _NB_OUT, 'E25', 27, 39),
        _nb(3, _NB_OUT, 'E50', 26, 39), _nb(4, _NB_OUT, 'E50', 26, 39), _nb(5, _NB_OUT, 'E50', 27, 39),
        _nb(6, _NB_OUT, 'E25', 27, 39), _nb(7, _NB_LOW, 'E0', 28, 46)], fall=7)

# NC: BOTH hands, the can in front of her, where a pour away from the camera really is: her body hides her hands and
# half the tank; both elbows leave her outline; the tank's right half, the spout and the rose reach out past her right
# side and rise as she tips it away. Her shoulders lean a pixel to the right, into the can.
_NC_ELB = [(39, 15, 17), (40, 14, 17), (41, 14, 17), (42, 15, 17), (39, 31, 33), (40, 31, 34), (41, 31, 34),
           (42, 31, 33)]
_LEAN = [(0, 6, 1), (6, 10, 0), (10, 12, 0)]


def _nc(k, view, x0, y0, lean=False):
    d = DY[k]
    over = dict(torso=_LEAN) if lean else {}
    return fr(body('N', k, **over), moved(spans('top', _NC_ELB[:4]), 0, d), moved(spans('top', _NC_ELB[4:]), 0, d),
              can(view, x0, y0 + d, z='back', fist=None))


option('NC', 'N', 'NC  both hands, the can in front of her, the spout past her right side',
       'Both hands, the can held in front of her (so BEHIND her on the screen): her body hides her hands and the '
       "tank's left third, both elbows stick out of her outline, and the rest of the tank, the spout and the "
       'rose show past her right side. THE TILT: away from the camera, as NA: lifted 5 px and tipped, the rose '
       'the highest part (rows 39-41), 11-13 px right of her waist. THE WATER: falls 12 px from the rose (42, '
       "40-41) to the ground beside her hip (44, 52-53): at the game's own spot 5 px right of the square and 2-3 "
       "rows under it; with the square at the axe's spot ON it, 4 px right of its middle and 9-10 px nearer her. "
       "THE ENGINE: as NA (the fall's length, 12 px, and the PLACEMENT).",
       [_nc(0, 'R0', 27, 44), _nc(1, 'R0', 28, 42), _nc(2, 'R25', 28, 40), _nc(3, 'R50', 29, 39, True),
        _nc(4, 'R50', 29, 39, True), _nc(5, 'R50', 29, 38, True), _nc(6, 'R25', 28, 40), _nc(7, 'R0', 27, 44)], fall=12)

ROUND1 = ('SA', 'SB', 'SC', 'NA', 'NB', 'NC')


# ---- composing --------------------------------------------------------------------------------------------------------
def frame(oid, k):
    """option oid's frame k: (48x64 chars in B and T, the tip)"""
    spec = OPTIONS[oid]['frames'][k]
    out = np.full((C.FH, C.FW), '.', dtype='<U1')
    for z, x0, y0, rows in spec['layers']:
        if z == 'back':
            C.paste(out, rows, x0, y0)
    b = spec['base']
    out[b != '.'] = b[b != '.']
    for z, x0, y0, rows in spec['layers']:
        if z == 'top':
            C.paste(out, rows, x0, y0)
    close_gaps(out)
    return out, spec['tip']


def close_gaps(chars, most=8):
    """fill with her body the small gaps her flat figure leaves inside itself (between the tips of her bob and her neck,
    1-8 px each, ringed by her body alone): on the soil they show the ground through her as eyes (concepts_fb round 5).
    A gap the can closes (its handle's eye) and the big gap inside her arm on her hip stay open; in place, returns px"""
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
    left = (chars == '.') & ~seen
    n = 0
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
        if rim == {'B'} and len(comp) <= most:
            for y, x in comp:
                chars[y, x] = 'B'
            n += len(comp)
    return n


def tile_at(f, placed=False):
    """the watered square's middle in frame px: at the game's own spot (a tap's stand, 25 px ahead on her column), or,
    facing N, at the proposed placement (the axe's spot)"""
    if f == 'S':
        return 24, 60 + STAND
    return (24 + SPOT_N[0], 60 + SPOT_N[1]) if placed else (24, 60 - STAND)


def aim(oid, k, placed=False):
    """where the stream ends for frame k. Facing S: the square's middle row - 3, as today (main.js wto), in the rose's own
    column moved at most 3 px toward the middle + 3 (today: the middle + 3 itself). Facing N: straight down from the
    rose by the option's fall, 2 px out (today: 6 px down, 3 out)"""
    o = OPTIONS[oid]
    tx, ty = o['frames'][k]['tip']
    if o['f'] == 'S':
        cx, cy = tile_at('S')
        return tx + max(-3, min(3, cx + 3 - tx)), cy - 3
    return tx + 2, ty + o['fall']


def jr(v):
    return int(math.floor(v + .5))


def water(put, frm, to, k):
    """toolfx.js waterStream's own shapes, flat: the stream (2 px wide, x by the root of the way and y by its square, each
    step up to 3 px tall as it nears the ground), the puddle and the two drops hopping out from it; put(x, y, w, h)"""
    (x0, y0), (x1, y1) = frm, to
    ph = k % 4
    x1, y1 = x1 + [0, 1, 0, -1][ph], y1 + [0, 1, 1, 0][ph]
    n = max(16, math.ceil(math.hypot(x1 - x0, y1 - y0) / 1.5))
    for i in range(n):
        u = i / n
        x, y = x0 + (x1 - x0) * math.sqrt(u), y0 + (y1 - y0) * u * u
        put(jr(x), jr(y), 2, max(1, min(3, jr(y1) - jr(y))))
    put(jr(x1) - 2, jr(y1) + 1, 5, 1)
    put(jr(x1) - 1, jr(y1), 3, 1)
    kk = ((k - POUR[0]) * .3 + .15) % 1
    for d in (-1, 1):
        put(jr(x1 + d * (2 + kk * 4)) - (1 if d < 0 else 0), jr(y1 - 1 - math.sin(kk * math.pi) * 3), 2, 2)
    return x1, y1


def shot(oid, k, placed=False):
    """the frame on its shot's canvas (her 48x64 frame and the ground round it, PAD), with the engine's water on the pour
    frames: chars in B, T and M"""
    o = OPTIONS[oid]
    L, T_, R, B_ = PAD[o['f']]
    c, tip = frame(oid, k)
    out = np.full((C.FH + T_ + B_, C.FW + L + R), '.', dtype='<U1')
    out[T_:T_ + C.FH, L:L + C.FW] = c
    if k in POUR:
        def put(x, y, w, h):
            out[max(0, y + T_):max(0, y + T_ + h), max(0, x + L):max(0, x + L + w)] = 'M'
        water(put, (tip[0], tip[1] + 1), aim(oid, k, placed), k)
    return out


# ---- the grounds ------------------------------------------------------------------------------------------------------
def _i32(v):
    v &= 0xffffffff
    return v - (1 << 32) if v & 0x80000000 else v


def soil_hash(x, z):
    """src/world.js hash(x, z) (as judge.py's port; check compares the two)"""
    h = _i32(((int(x) * 374761393 + int(z) * 668265263) & 0xffffffff) * 1274126177)
    h = _i32(h ^ ((h & 0xffffffff) >> 13))
    h = _i32((h & 0xffffffff) * 1103515245)
    return ((h & 0xffffffff) & 0xffff) / 65535


_SOIL = {}
SOIL_I0, SOIL_J0 = 4, 3             # a square inside the farm's field (world.js FIELD), its neighbours all tilled


def soil_tile(i, j, wet=False):
    """src/main.js soilTile(i, j, 1, 1, 1, 1, wet): a tilled square with every neighbour tilled, dry or wet, 32x32 RGBA"""
    if (i, j, wet) not in _SOIL:
        base, dark, light = ((74, 46, 30), (52, 32, 20), (96, 64, 42)) if wet else ((112, 74, 46), (84, 54, 32), (140, 98, 62))
        D = np.zeros((32, 32, 4), np.uint8)
        for y in range(32):
            for x in range(32):
                wx, wy = i * 32 + x, j * 32 + y
                n = soil_hash(wx >> 1, wy >> 1)
                col = light if n > .82 else dark if n < .18 else base
                fy = (wy + ((wx >> 3) & 1)) % 11
                if fy == 0:
                    col = dark
                elif fy == 1:
                    col = tuple(c * .92 for c in col)
                elif fy == 2:
                    col = light
                D[y, x] = [int(math.floor(c + .5)) for c in col] + [255]
        for k2 in range(4):
            h = soil_hash(i * 13 + k2, j * 7 + k2 * 3)
            cx, cy = 3 + int((h * 97) % 26), 4 + int((h * 61) % 23)
            D[cy, cx:cx + 2] = light + (255,)
            D[cy + 1, cx:cx + 2] = dark + (255,)
        _SOIL[(i, j, wet)] = D
    return _SOIL[(i, j, wet)]


def tile_box(f, placed):
    """the watered square's top left on the shot's canvas"""
    cx, cy = tile_at(f, placed)
    return cx - 16 + PAD[f][0], cy - 16 + PAD[f][1]


def soil_ground(f, placed, wet):
    """the shot's canvas as the farm's tilled soil, the watered square on the squares' own grid (wet once the action has
    fired) inside the game's highlight (main.js hlTile: a cream line round the square, a dark line inside it)"""
    L, T_, R, B_ = PAD[f]
    W, H = C.FW + L + R, C.FH + T_ + B_
    bx, by = tile_box(f, placed)
    g = np.zeros((H, W, 4), np.uint8)
    for y in range(H):
        for x in range(W):
            i, j = (x - bx) // 32, (y - by) // 32
            g[y, x] = soil_tile(SOIL_I0 + i, SOIL_J0 + j, wet and i == 0 and j == 0)[(y - by) % 32, (x - bx) % 32]

    def line(x0, y0, x1, y1, rgb, a):
        for y in range(max(0, y0), min(H, y1 + 1)):
            for x in range(max(0, x0), min(W, x1 + 1)):
                if x in (x0, x1) or y in (y0, y1):
                    g[y, x, :3] = np.round(np.array(rgb) * a + g[y, x, :3] * (1 - a))
    line(bx + 1, by + 1, bx + 30, by + 30, (0, 0, 0), .35)
    line(bx, by, bx + 31, by + 31, (255, 240, 200), .75)
    return g


def flat_ground(f, placed):
    """the shot's canvas as the plain light ground, the watered square a faint step darker"""
    L, T_, R, B_ = PAD[f]
    g = np.zeros((C.FH + T_ + B_, C.FW + L + R, 4), np.uint8)
    g[..., :3] = C.hexrgb(GROUND)
    g[..., 3] = 255
    bx, by = tile_box(f, placed)
    g[max(0, by):by + 32, max(0, bx):bx + 32, :3] = C.hexrgb(TILE)
    return g


def on(ground, chars):
    out = ground.copy()
    a = C.render(chars, TONE)
    o = a[..., 3] > 0
    out[o] = a[o]
    return out


# ---- the sheets -------------------------------------------------------------------------------------------------------
BACK = (150, 146, 140, 255)
INK = (20, 18, 24, 255)


def row_sheet(rows, labels, scale, f, gap=2, under=None):
    """rows of shots (RGBA, one facing's canvas) on a grey backing, a label over each row; a short dark tick left of every
    shot at her frame's last row and one under it at each side of her frame; under: a line of text under each shot"""
    L, T_, R, B_ = PAD[f]
    h, w = rows[0][0].shape[:2]
    lab = 12 if scale >= 2 else 10
    foot = (gap * scale + (10 if under else 0))
    W = 6 + max(len(r) for r in rows) * (w * scale + gap * scale)
    H = 4 + len(rows) * (h * scale + foot + lab)
    out = Image.new('RGBA', (W, H), BACK)
    d = ImageDraw.Draw(out)
    t = max(1, scale // 2)
    y = 4
    for ri, (r, txt) in enumerate(zip(rows, labels)):
        d.text((6, y - 1), txt, fill=INK)
        y += lab
        x = 6
        for i, a in enumerate(r):
            out.alpha_composite(Image.fromarray(a, 'RGBA').resize((w * scale, h * scale), Image.NEAREST), (x, y))
            ty = y + (T_ + C.FH) * scale - t
            d.rectangle((x - gap * scale, ty, x - 1, ty + t - 1), fill=INK)
            for fx in (L, L + C.FW):
                tx = x + fx * scale
                d.rectangle((tx - (t if fx > L else 0), y + h * scale, tx - (t if fx > L else 0) + t - 1,
                             y + h * scale + gap * scale - 1), fill=INK)
            if under:
                d.text((x + 1, y + h * scale + gap * scale - 1), under[ri][i], fill=INK)
            x += w * scale + gap * scale
        y += h * scale + foot
    return out


def placements(oid):
    """an option's placements: the game's own spot, and facing N the proposed one too -> [(tag, label, placed)]"""
    if OPTIONS[oid]['f'] == 'S':
        return [('', 'the square where the game puts it (25 px under her feet)', False)]
    return [('', 'the square where the game puts it (25 px beyond her feet, on her column)', False),
            ('_placed', 'PROPOSED: she stands so the square\'s middle is 16 px to her right and 17 px beyond her feet', True)]


def tips_sheet(oid, scale=4):
    """the rose's tip per frame: each frame of the option at 4x on the plain ground (no water), a magenta ring round the
    tip's pixel and its place in her 48x64 frame written under it"""
    f = OPTIONS[oid]['f']
    L, T_, R, B_ = PAD[f]
    shots, under = [], []
    for k in ALL:
        c, tip = frame(oid, k)
        big = np.full((C.FH + T_ + B_, C.FW + L + R), '.', dtype='<U1')
        big[T_:T_ + C.FH, L:L + C.FW] = c
        shots.append(on(flat_ground(f, False), big))
        under.append('%d: tip (%d, %d)%s' % (k, tip[0], tip[1], ' pour' if k in POUR else ''))
    im = row_sheet([shots], ['%s    the rose\'s tip per frame (where the water starts); frames 0-7, the pour on 3-6'
                             % OPTIONS[oid]['line']], scale, f, under=[under])
    d = ImageDraw.Draw(im)
    w = (C.FW + L + R) * scale
    for k in ALL:
        tx, ty = OPTIONS[oid]['frames'][k]['tip']
        x = 6 + k * (w + 2 * scale) + (tx + L) * scale
        y = 4 + 12 + (ty + T_) * scale
        d.rectangle((x - 2, y - 2, x + scale + 1, y + scale + 1), outline=MARK[:3] + (255,), width=1)
        d.rectangle((x - 3, y - 3, x + scale + 2, y + scale + 2), outline=MARK[:3] + (255,), width=1)
    return im


def gif(frames_, path, scale):
    ims = [Image.fromarray(a, 'RGBA').convert('RGB').resize((a.shape[1] * scale, a.shape[0] * scale), Image.NEAREST)
           for a in frames_]
    durs = [CAN_REST_MS + CAN_MS[0]] + CAN_MS[1:]
    ims[0].save(path, save_all=True, append_images=ims[1:], duration=durs, loop=0, disposal=2)


def review(out):
    """round 1's critic folder. Per option: option_<id>_strip_1x/4x.png (frames 0-7 on the plain ground with the square
    she waters as a faint step; facing N a second row with the proposed placement), option_<id>_soil_4x.png (the same on
    the farm's tilled soil, the square in the game's highlight, wet from frame 4), option_<id>_tips_4x.png (the rose's
    tip per frame) and option_<id>[_placed]_gametiming_1x/4x.gif (on the soil at the game's timing). Per facing:
    facing_<S|N>_all_1x/4x.png (every option's rows on the plain ground) and facing_<S|N>_all_soil_4x.png"""
    os.makedirs(out, exist_ok=True)
    per = {'S': ([], [], [], []), 'N': ([], [], [], [])}
    for oid in ROUND1:
        f = OPTIONS[oid]['f']
        rows, soil, labels = [], [], []
        for tag, label, placed in placements(oid):
            rows.append([on(flat_ground(f, placed), shot(oid, k, placed)) for k in ALL])
            soil.append([on(soil_ground(f, placed, k >= WET_FROM), shot(oid, k, placed)) for k in ALL])
            labels.append('%s    0-7    %s' % (oid, label))
            for sc in (1, 4):
                gif(soil[-1], os.path.join(out, 'option_%s%s_gametiming_%dx.gif' % (oid, tag, sc)), sc)
        for sc in (1, 4):
            row_sheet(rows, labels, sc, f).save(os.path.join(out, 'option_%s_strip_%dx.png' % (oid, sc)))
        row_sheet(soil, labels, 4, f).save(os.path.join(out, 'option_%s_soil_4x.png' % oid))
        tips_sheet(oid).save(os.path.join(out, 'option_%s_tips_4x.png' % oid))
        per[f][0].extend(rows); per[f][1].extend(soil); per[f][2].extend(labels)
    for f in 'SN':
        for sc in (1, 4):
            row_sheet(per[f][0], per[f][2], sc, f).save(os.path.join(out, 'facing_%s_all_%dx.png' % (f, sc)))
        row_sheet(per[f][1], per[f][2], 4, f).save(os.path.join(out, 'facing_%s_all_soil_4x.png' % f))


ROUNDS = ((1, review),)


def verify(judge):
    """rebuild every round's critic folder into a scratch folder and compare it byte for byte with
    <judge>/her_can_concepts_r<n> (brief.txt is written by hand and left out)"""
    import tempfile, filecmp
    bad = 0
    for n, fn in ROUNDS:
        have = os.path.join(judge, 'her_can_concepts_r%d' % n)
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


# ---- the checks -------------------------------------------------------------------------------------------------------
FACE_S = (15, 22, 32, 36)           # her face facing S: columns 15-32, rows 22-36 (the can never lies on it)
HEAD_ROWS = 37                      # her head and hair end above this row at the ready (S and N)


def check():
    bad = 0
    try:                            # the soil is judge.py's port of main.js soilTile: the two ports agree
        import judge
        same = all((soil_tile(i, j)[..., :3] == judge.soil_tile(i, j)[..., :3]).all() for i, j in ((4, 3), (5, 3), (4, 4)))
        print('soil: %s judge.py\'s port on three squares' % ('the same as' if same else 'DIFFERENT from'))
        bad += not same
    except Exception as e:          # another stream's edit in flight: say so, never fail on it
        print('soil: judge.py not compared (%s)' % type(e).__name__)
    for oid in ROUND1:
        o = OPTIONS[oid]
        f = o['f']
        print('%s' % o['line'])
        prev = frame(oid, 7)[0]
        for k in ALL:
            c, tip = frame(oid, k)
            if set(np.unique(c)) - set('.BT'):
                print('  %d: letters %s' % (k, set(np.unique(c)) - set('.BT'))); bad += 1
            ty, tx = np.nonzero(c == 'T')
            near = (abs(ty - tip[1]) <= 1) & (abs(tx - tip[0]) <= 1)
            if not (0 <= tip[0] < C.FW and 0 <= tip[1] < C.FH and near.any()):
                print('  %d: the tip %s is not on the can' % (k, tip)); bad += 1
            if f == 'S':
                x0, y0, x1, y1 = FACE_S
                if (c[y0:y1 + 1, x0:x1 + 1] == 'T').any():
                    print('  %d: the can lies on her face' % k); bad += 1
            if len(ty) and ty.min() < HEAD_ROWS - 8:
                print('  %d: the can reaches row %d, beside her head' % (k, ty.min())); bad += 1
            line = '  %d: body %4d px, can %3d px (rows %d-%d, columns %d-%d), tip (%d, %d), %3d px changed' % (
                k, (c == 'B').sum(), (c == 'T').sum(), ty.min(), ty.max(), tx.min(), tx.max(), tip[0], tip[1],
                (c != prev).sum())
            if k in POUR:
                for tag, label, placed in placements(oid):
                    ax, ay = aim(oid, k, placed)
                    cx, cy = tile_at(f, placed)
                    inside = abs(ax - cx + .5) <= 16 and abs(ay - cy + .5) <= 16
                    line += '; water%s falls %d px to (%d, %d), %s the square (%+d, %+d from its middle)' % (
                        tag, ay - tip[1], ax, ay, 'ON' if inside else 'OFF', ax - cx, ay - cy)
            print(line)
            prev = c
    print('check: %s' % ('FAILED, %d' % bad if bad else 'clean'))
    return bad


def show(chars, y0=0, y1=None):
    print('    ' + ''.join(str(x // 10) for x in range(chars.shape[1])))
    print('    ' + ''.join(str(x % 10) for x in range(chars.shape[1])))
    for y in range(y0, y1 or chars.shape[0]):
        print('%2d  %s' % (y, ''.join(chars[y])))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'check':
        sys.exit(1 if check() else 0)
    elif cmd == 'review':
        review(sys.argv[2])
    elif cmd == 'verify':
        sys.exit(1 if verify(sys.argv[2]) else 0)
    elif cmd == 'notes':
        for oid in ROUND1:
            print('%s\n    %s\n' % (OPTIONS[oid]['line'], OPTIONS[oid]['note']))
    elif cmd == 'show':
        show(frame(sys.argv[2], int(sys.argv[3]))[0], 14)
