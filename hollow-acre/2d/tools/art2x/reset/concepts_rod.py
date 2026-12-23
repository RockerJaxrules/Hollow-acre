#!/usr/bin/env python3
"""concepts_rod.py: concept-first STAGING thumbnails for HER FISHING ROD cast facing S (toward the camera) and facing N
(seen from behind). Modelled on concepts_fb.py (the axe's concept rounds); nothing here touches the locked sample, the
locked side-on rod (tools_f ROD E/W) or the parked S and N rod: grids_f, sample and core are only read.

    python3 -I concepts_rod.py check                the frames, the letters, the tips, what changes frame to frame, where
                                                    the hanging float and the power meter lie against her head
    python3 -I concepts_rod.py review <folder>      round 1's critic folder (judge/her_rod_concepts_r1): per facing a
                                                    sheet of the three options, per option a strip (1x, 4x; on the plain
                                                    light ground and on the water's tone), the cast at the game's timing
                                                    and the bite and the fight as GIFs at the water's edge (the game's
                                                    own water and bank), and a picture of the tip per frame; no file
                                                    or label names the tool or the action (the cold read comes first)
    python3 -I concepts_rod.py review2 <folder>     round 2's folder (judge/her_rod_concepts_r2): the two picks with
                                                    the critic's changes, A2 per facing, under round 1's A for context;
                                                    check also measures each of the critic's points on them
    python3 -I concepts_rod.py verify <judge dir>   rebuild both rounds' folders and compare them byte for byte with
                                                    <judge dir>/her_rod_concepts_r<n> (the hand-written brief left out)
    python3 -I concepts_rod.py notes                each option's written note: the path, where the tip ends, what the
                                                    engine would need
    python3 -I concepts_rod.py show <S|N> <A|B|C> <k>   one frame printed as text with a ruler (for typing the layers)
    python3 -I concepts_rod.py draft <folder>       working sheets at 4x (not the critic's)

Why (OWNER_QUEUE decisions 16 and 26): her side-on cast passed and is locked (E round 2, W round 3); facing S and N the
rod is a parked working version (a short rod held upright at her side: a wand, a dagger). Front and back tool actions
go concept-first, as the axe did: flat silhouettes of the whole action, several options, a blind critic picks, and only
then pixels.

What a thumbnail is: FLAT VALUES ONLY.
  B  her body (every pixel of her figure, arms included, one tone; her outline counts as body)
  T  the rod (shaft, grip and reel in one tone; its outline is left out, as the axe's was: at 1x the outline joins her
     dark mass where the rod lies over her and is a thin rim elsewhere). The shaft is 2 px for its lower part and 1 px
     above, the weight the finished rod has with its outline.
  M  the LINE, drawn as the ENGINE draws it from the frame's TIP (src/fish3.js fishDraw, src/toolfx.js fishLine, ported
     read only below): while the power builds 3 px of line and the float hanging under the tip; on the cast the float
     flying 560 ms on an arc from the tip to the water, the line taut behind it; then a slack line sagging to the float;
     on a bite and in the fight a taut line to where the float was dragged under.
The FLOAT, the RIPPLES, the POWER METER and the WATER AND BANK are the game's own, in their own colours (a target drawn
flat read as clothing in the axe's rounds). The water and bank are two stills cut from the running game with her own
foot shadow and no player sprite (concepts_rod_bank_S.png: the pond's north bank at x -25, z 18.26, facing S;
concepts_rod_bank_N.png: its south bank at x -33, z 31.59, facing N; 11:00 on day 1, a build of this branch with no
test flag). On the plain light ground she is the dark shape, the rod mid grey and the line light grey; on the water's
tone and in the scenes she is a light grey shape and the rod lighter still (flat dark on the pond's navy, L* 23, cannot
be seen; in the game she is lighter than the water and the bank), and the line is the engine's own near-white, a step
over the rod (in the game the rod is gold in a dark outline and the line white: on the water both are light lines).

Her body is her LOCKED figure (grids_f through sample.b3a_frame: legs, torso, apron, head and hair, with the frame's
give at the knees), changed only where the pose changes: the arm that holds the rod is typed here per option, in B; her
other arm is a locked arm part. The feet stay planted.

How the game uses the frames (src/toolfx.js rodFrame; read to learn it, nothing here edits src/):
  1-3  while the power builds, by the power meter (1 under a third, 2 under two thirds, 3 above): the power swings up
       AND down (1-2-3-2-1...) until she lets go, about 410, 230 and 810 ms a pass, so the wind-up is a depth, and 3 is
       held longest
  4-6  120 ms each from the release (the float leaves the tip drawn on 4)
  7    the hold, while she waits for a bite: seconds at a time
  6/7  a bite: every 110 ms          5/6  the fight: every 90 ms          0  never shown (drawn here as the hold)
The line starts at the frame's tip, so it jumps with the tip from frame to frame.

Found in the engine while reading it (each option's note says which it needs):
  - THE POWER METER (fish2.js fishMeter, drawn by fishDraw at X+16, Y-60: columns 39-48, rows -1 to 39 of her frame)
    stands exactly where a rod wound up on the RIGHT of the picture is, and over the float hanging there. A wind-up on
    the right needs the meter moved (here: mirrored to X-26, columns -3 to 6).
  - THE LINE AND FLOAT ARE DRAWN LAST, over her (main.js d.player: fishDraw after both tool layers). Facing S that is
    right: the water is in front of her. Facing N the rod, the line and the float are beyond her: the line must be
    drawn with the rod's back part, under her body, or it crosses her hair on a short cast.
  - A SHORT CAST FACING N LANDS ON HER HEAD: the weakest cast lands rodRange x 0.38 = 1.33 m (43 px) from her feet
    (fish3.js castLand), and with no water there 0.9 m (29 px): rows 17 and 31 of her frame, inside her hair (rows
    16-35). Facing N the float needs to land at least 1.6 m (52 px) out, so it and its ripples clear her crown, or off
    to the rod's side.
  - Facing S and N the float lands on her centre line (x 24), so the line always runs from the tip back toward her
    middle: a tip far out to one side makes the line slant across in front of her (S) or behind her head (N).

Measured first: nothing new. The library's one fisher (Peter_fish, LESSONS "P1 B4 rod, measured first") shows a HOLD
only, facing S nearly upright (72 degrees) beside the face with both hands at the belly; and Sun Haven keeps front and
back actions under the crown, reading where a hand or an object leaves the outline at the SIDE (LESSONS, "front/back
swing concepts r1, measured first"). Both tables stand; this round adds the projection's own arithmetic (below).

THE PROJECTION (src/world.js: screen y = z x 32, heights drawn 1:1): a rod pointing at the camera and up at 45 degrees
draws as a DOT (its reach toward the camera goes down the screen as far as its height goes up); at the side-on hold's 58
degrees it is a 7 px stub pointing up. A rod pointing away from the camera draws straight UP at 1.0 to 1.4 times its
length at any angle, so from behind the whip forward and the bite's dip barely move a pixel. Each option is one way to
cheat that: facing S tip it down at the water (A), shorten it (B), or swing it out and up (C); facing N stand it steep
beside her head (A), lean it in behind her head (B), or swing it out to the side (C).
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
import core as C
import sample

# ---- the flat values ------------------------------------------------------------------------------------------------
GROUND = '#e4dfd6'                  # L* 89: the plain light ground (concepts_fb's)
WATER = '#1d3e4e'                   # L* 24.5: the pond's own base tone (29, 62, 78), measured on the stills
TONE = {'B': '#2a2530',             # on the light ground: her body, L* 15.6
        'T': '#7c7479',             # the rod, L* 50
        'M': '#bab2a7'}             # the line, L* 73
TONE_W = {'B': '#948d85',           # on the water's tone and in the scenes: her body, L* 59
          'T': '#c6c0b6'}           # the rod, L* 78: a step under the line, which there is the engine's own near-white
PPM = 32                            # src/world.js
CAST_M = 2.5                        # a good cast with the first rod (fish3.js castLand: 1.33-3.5 m), as judge.py shows
RANGE_M = 3.5                       # rodRange() for the first rod
ALL = tuple(range(8))
# each frame's line in the strips: the state and the cast's progress u (the middle of its 120 ms of the 560 ms flight)
ROD_LINE = {0: ('wait', 0), 1: ('power', 0), 2: ('power', 0), 3: ('power', 0), 4: ('fly', .107), 5: ('fly', .321),
            6: ('fly', .536), 7: ('wait', 0)}

# ---- typing helpers: every pixel below is placed by hand, as spans (row, first, last) or as a path of 1 px steps ----
STEP = {'u': (0, -1), 'd': (0, 1), 'l': (-1, 0), 'r': (1, 0), 'q': (-1, -1), 'e': (1, -1), 'z': (-1, 1), 'c': (1, 1)}


def expand(path):
    """'3u q 2(ue)' -> 'uuuqueue': a count before a step or a bracketed group repeats it"""
    out, i, path = '', 0, path.replace(' ', '')
    while i < len(path):
        n = ''
        while path[i].isdigit():
            n += path[i]
            i += 1
        if path[i] == '(':
            j = path.index(')', i)
            unit = path[i + 1:j]
            i = j + 1
        else:
            unit = path[i]
            i += 1
        out += unit * int(n or 1)
    return out


def walk(x, y, path):
    """the pixels of a path: (x, y) first, then one pixel a step"""
    pts = [(x, y)]
    for ch in expand(path):
        dx, dy = STEP[ch]
        x, y = x + dx, y + dy
        pts.append((x, y))
    return pts


def spans(rows, letter='B'):
    """[(row, first, last), ...] -> pixels"""
    return [(x, y, letter) for y, x0, x1 in rows for x in range(x0, x1 + 1)]


def rod(x, y, path, side=(1, 0), reel=None, butt='', bside=None, thin=4, grip=4):
    """the rod's flat footprint: the shaft from (x, y) along path, 2 px wide (the second pixel on `side`) to within
    `thin` pixels of its end, 1 px there, ending at the TIP; 3 px over its first `grip` pixels (the grip, under her
    fist); the butt from (x, y) along `butt` (2 px, on bside or side); the reel a solid 3x3 centred on `reel`.
    Returns (pixels, tip)"""
    pts = walk(x, y, path)
    px = [(a, b, 'T') for a, b in pts] + [(a + side[0], b + side[1], 'T') for a, b in pts[:len(pts) - thin]]
    px += [(a - side[0], b - side[1], 'T') for a, b in pts[:grip]]
    if butt:
        bs = bside or side
        bp = walk(x, y, butt)[1:]
        px += [(a, b, 'T') for a, b in bp] + [(a + bs[0], b + bs[1], 'T') for a, b in bp]
    if reel:
        cx, cy = reel
        px += [(cx + i, cy + j, 'T') for i in (-1, 0, 1) for j in (-1, 0, 1)]
    return px, pts[-1]


def moved(px, dx, dy):
    return [(x + dx, y + dy, ch) for x, y, ch in px]


def body(f, **s):
    """her locked body facing f in B: legs (the knees' give), torso, apron, head and hair as the frame's spec says,
    with her locked arm parts in s['arms'] and no others"""
    s.setdefault('legs', 'stance')
    s.setdefault('arms', [])
    c = C.compose(sample.b3a_frame('f', f, s))
    out = c.copy()
    out[c != '.'] = 'B'
    return out


OPT = {}          # {(facing, id): {'line', 'note': {'path', 'tip', 'engine'}, 'meter', 'frames': {k: frame spec}}}


def fr(base, back=(), top=(), tip=None, line='top', dy=0):
    """a frame: back layers under her body, top layers over it (each a list of pixels), the rod's tip, and where the
    engine's line and float go ('top' over her, 'back' under her body: an engine need facing N); dy shifts the typed
    layers and the tip with the body's give at the knees"""
    return {'base': base, 'back': [moved(p, 0, dy) for p in back], 'top': [moved(p, 0, dy) for p in top],
            'tip': (tip[0], tip[1] + dy), 'line': line}


def frame(f, oid, k):
    """the composed frame (FH x FW letters): back layers, her body, top layers"""
    s = OPT[(f, oid)]['frames'][k]
    out = np.full((C.FH, C.FW), '.', dtype='<U1')

    def put(layers):
        for px in layers:
            for x, y, ch in px:
                if not (0 <= x < C.FW and 0 <= y < C.FH):
                    raise ValueError('%s %s frame %d: a pixel at (%d, %d) is outside her frame' % (f, oid, k, x, y))
                out[y, x] = '.' if ch == ',' else ch
    put(s['back'])
    b = s['base']
    out[b != '.'] = b[b != '.']
    put(s['top'])
    return out


def tip_of(f, oid, k):
    return OPT[(f, oid)]['frames'][k]['tip']


def show(chars, y0=0, y1=64):
    print('    ' + ''.join(str(x // 10) for x in range(C.FW)))
    print('    ' + ''.join(str(x % 10) for x in range(C.FW)))
    for y in range(y0, y1):
        print('%2d  %s' % (y, ''.join(chars[y])))


# ---- the engine's line, float, ripples and meter, ported read only (canvas fillRects at 1x) --------------------------
def jr(v):
    return int(math.floor(v + .5))      # Math.round


def _fill(dst, x, y, w, h, rgb, a=1.0):
    """a canvas fillRect at 1x onto an RGBA array (integer rects, source-over)"""
    H, W = dst.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    reg = dst[y0:y1, x0:x1].astype(float)
    sa, da = a, reg[..., 3:4] / 255
    oa = sa + da * (1 - sa)
    col = (np.array(rgb, float) * sa + reg[..., :3] * da * (1 - sa)) / np.maximum(oa, 1e-6)
    dst[y0:y1, x0:x1, :3] = np.round(col).astype(np.uint8)
    dst[y0:y1, x0:x1, 3] = np.round(oa[..., 0] * 255).astype(np.uint8)


def fish_line(dst, frm, to, taut, flat=None):
    """src/toolfx.js fishLine(g, from, to, taut): 1 px wide, straight when taut, else sagging by 0.12 of its length
    (10 px at most); flat: one opaque tone instead of the engine's near-white (the light-ground strips)"""
    (x0, y0), (x1, y1) = frm, to
    L = math.hypot(x1 - x0, y1 - y0)
    n = max(8, math.ceil(L))
    sag = 0 if taut else min(10, L * .12)
    col, a = (C.hexrgb(flat), 1.0) if flat else ((250, 250, 250), .9) if taut else ((236, 236, 236), .7)
    for i in range(n + 1):
        u = i / n
        _fill(dst, jr(x0 + (x1 - x0) * u), jr(y0 + (y1 - y0) * u + math.sin(u * math.pi) * sag), 1, 1, col, a)


def fish_float(dst, x, y, sub, air):
    """src/fish2.js fishFloat(g, x, y, sub, air) at 1x: the red and white float, cut at the waterline unless in the air"""
    X, wl = jr(x), jr(y)
    o = wl + sub
    for dy, x0, w, c in ((-7, 0, 1, '#3a2a1a'), (-6, 0, 1, '#3a2a1a'), (-5, -1, 3, '#e83020'), (-4, -2, 5, '#d82818'),
                         (-3, -2, 5, '#c02010'), (-4, -2, 1, '#ff7a5a'), (-2, -2, 5, '#f4f0e8'), (-1, -2, 5, '#e4e0d4'),
                         (0, -1, 3, '#c8c4b8'), (1, 0, 1, '#a8a498')):
        if not air and o + dy >= wl:
            continue
        _fill(dst, X + x0, o + dy, w, 1, C.hexrgb(c))
    if not air:
        _fill(dst, X - 3, wl, 7, 1, (225, 242, 255), .6)
        _fill(dst, X - 4, wl + 1, 2, 1, (225, 242, 255), .3)
        _fill(dst, X + 3, wl + 1, 2, 1, (225, 242, 255), .3)


def fish_ripples(dst, x, y, ages, fast):
    """src/fish2.js fishRipples: a ring per entry of ages (ms since it started; each lives 1300 ms)"""
    for age in ages:
        if not 0 <= age < 1300:
            continue
        u = age / 1300
        r, a = 2 + u * (7 if fast else 10), round((1 - u) * .55, 3)
        n = max(10, jr(r * 3))
        for i in range(n):
            an = i / n * math.pi * 2
            _fill(dst, jr(x + math.cos(an) * r), jr(y + math.sin(an) * r * .38), 1, 1, (232, 246, 255), a)


def fish_meter(dst, x, y, p):
    """src/fish2.js fishMeter(g, x, y, p): the power meter, 10 x 40 from (x - 1, y - 1)"""
    x, y = jr(x), jr(y)
    hx = C.hexrgb
    _fill(dst, x - 1, y - 1, 10, 40, hx('#1a0e06'))
    _fill(dst, x, y, 8, 38, hx('#8a5a2a'))
    _fill(dst, x, y, 8, 1, hx('#c08a4a'))
    _fill(dst, x + 1, y + 1, 6, 36, hx('#2a1608'))
    h = jr(p * 34)
    for k in range(h):
        u = k / 34
        _fill(dst, x + 2, y + 36 - k, 4, 1, hx('#d84a2a' if u < .33 else '#e8b030' if u < .66 else '#7cc04a'))
    _fill(dst, x + 2, y + 36 - h, 4, 1, hx('#fff4c0'))


def target(f, anchor, d_px):
    """where the float lands: d_px ahead of her feet in her facing (fish3.js castLand along her facing)"""
    return (anchor[0], anchor[1] + d_px) if f == 'S' else (anchor[0], anchor[1] - d_px)


def engine_line(dst, f, tip, anchor, state, u=0.0, t=0.0, d_m=CAST_M, flat=None, rings=()):
    """src/fish3.js fishDraw for one drawn frame, from the frame's tip (canvas px): state 'power' (3 px of line and the
    float hanging), 'fly' (u: the 560 ms flight's progress), 'wait' (t s: the float's bob), 'bite' (t s since the take)
    or 'fight' (t s: the fight's clock); rings: the ripples' ages in ms"""
    fx, fy = tip
    tx, ty = target(f, anchor, d_m * PPM)
    if state == 'power':
        fish_line(dst, (fx, fy), (fx, fy + 3), True, flat)
        fish_float(dst, fx, fy + 9, 0, True)
        return
    if state == 'fly' and u < 1:
        pw = d_m / RANGE_M                          # F2.pw: the reach over the rod's range
        bx = fx + (tx - fx) * u
        by = fy + (ty - fy) * u - math.sin(u * math.pi) * (14 + pw * 24)
        fish_line(dst, (fx, fy), (bx, by - 6), True, flat)
        fish_float(dst, bx, by, 0, True)
        return
    fast = state in ('bite', 'fight')
    fish_ripples(dst, tx, ty, rings, fast)
    if fast:
        dl = math.hypot(tx - anchor[0], ty - anchor[1]) or 1
        ux, uy = (tx - anchor[0]) / dl, (ty - anchor[1]) / dl
        run = min(1, t / .7) if state == 'bite' else .6 + .4 * math.sin(t * 3)
        hx, hy = tx + ux * (4 + run * 10), ty + uy * (2 + run * 5)
        for k in range(1, 7):
            bx, by = hx - ux * k * 2, hy - uy * k * 1
            _fill(dst, jr(bx - uy * k * 1.1), jr(by + ux * k * .6), 1, 1, (232, 246, 255), .75)
            _fill(dst, jr(bx + uy * k * 1.1), jr(by - ux * k * .6), 1, 1, (232, 246, 255), .75)
        fish_line(dst, (fx, fy), (hx + jr(math.sin(t * 38)), hy - 1), True, flat)
        _fill(dst, jr(hx), jr(hy), 1, 1, (200, 40, 30), .5)
        return
    fish_line(dst, (fx, fy), (tx, ty - 4), False, flat)
    fish_float(dst, tx, ty + jr(math.sin(t * 2.4) * .8), 0, False)


# ---- rendering -----------------------------------------------------------------------------------------------------
def flat_rgba(chars, tone):
    return C.render(chars, tone)


def paste_rgba(dst, src, x0, y0):
    h, w = src.shape[:2]
    reg = dst[y0:y0 + h, x0:x0 + w]
    o = src[..., 3] > 0
    reg[o] = src[o]


PAD = {'S': (8, 88), 'N': (32, 12)}         # the strips' cells: her 48x64 frame, the rows toward the water as far as the
PADX = 8                                    # float of a good cast (facing S 88 below, facing N 32 above), a few rows the
                                            # other way and 8 columns each side (the engine's float and line leave her frame)


def cell(f, oid, k, water=False, line=True):
    """a strip's cell: her frame k with the ground toward the water (PAD) and 8 columns each side, the engine's line
    and float from the frame's tip at the frame's moment of one cast (ROD_LINE)"""
    top, bot = PAD[f]
    out = np.zeros((top + C.FH + bot, C.FW + 2 * PADX, 4), np.uint8)
    out[..., :3] = C.hexrgb(WATER if water else GROUND)
    out[..., 3] = 255
    s = OPT[(f, oid)]['frames'][k]
    tip = (s['tip'][0] + PADX, s['tip'][1] + top)
    st, u = ROD_LINE[k]

    def draw_line():
        if line and not (k == 4 and OPT[(f, oid)].get('hide_load')):
            engine_line(out, f, tip, (C.AX + PADX, C.AY + top), st, u, flat=None if water else TONE['M'])
    if s['line'] == 'back':
        draw_line()
    paste_rgba(out, flat_rgba(frame(f, oid, k), TONE_W if water else TONE), PADX, top)
    if s['line'] == 'top':
        draw_line()
    return out


def scaled(a, sc):
    return Image.fromarray(a, 'RGBA').resize((a.shape[1] * sc, a.shape[0] * sc), Image.NEAREST)


def row_sheet(rows, labels, sc, f, gap=2):
    """rows of cells, a label over each row. The short dark ticks mark HER 48x64 FRAME in every cell: two left of each
    row at the frame's first and last rows, and two under each cell at the frame's left and right edges"""
    top, bot = PAD[f]
    cw, chh = (C.FW + 2 * PADX) * sc, (top + C.FH + bot) * sc
    lab = 12 if sc >= 2 else 10
    tick = 3 if sc >= 2 else 2
    W = 8 + max(len(r) for r in rows) * (cw + gap * sc)
    Hh = 4 + len(rows) * (chh + tick + gap * sc + lab)
    out = Image.new('RGBA', (W, Hh), (150, 146, 140, 255))
    d = ImageDraw.Draw(out)
    INK = (20, 18, 24, 255)
    y = 4
    for r, t in zip(rows, labels):
        d.text((8, y - 1), t, fill=INK)
        y += lab
        x = 8
        for ty in (y + top * sc, y + (top + C.FH) * sc - 1):
            d.rectangle((2, ty - (0 if sc == 1 else 1), 6, ty), fill=INK)
        for a in r:
            out.alpha_composite(scaled(a, sc), (x, y))
            for ex in (PADX * sc, (PADX + C.FW) * sc - 1):
                d.rectangle((x + ex, y + chh, x + ex, y + chh + tick - 1), fill=INK)
            x += cw + gap * sc
        y += chh + tick + gap * sc
    return out


# ---- the scenes: the game's own water and bank ------------------------------------------------------------------------
SCENE = {'S': ('concepts_rod_bank_S.png', (48, 72)), 'N': ('concepts_rod_bank_N.png', (48, 116))}   # the still, her anchor
_BANK = {}


def bank(f):
    if f not in _BANK:
        _BANK[f] = np.array(Image.open(os.path.join(HERE, SCENE[f][0])).convert('RGBA'))
    return _BANK[f].copy()


def scene(f, oid, k, state, u=0.0, t=0.0, power=None, rings=()):
    """her frame k at the water's edge: the still, the engine's line and float from the frame's tip (under her body
    where the frame says so), her flat figure, and the power meter while the power builds (where the option needs it)"""
    out = bank(f)
    ax, ay = SCENE[f][1]
    ox, oy = ax - C.AX, ay - C.AY
    s = OPT[(f, oid)]['frames'][k]
    tip = (s['tip'][0] + ox, s['tip'][1] + oy)

    def draw_line():
        if not (k == 4 and OPT[(f, oid)].get('hide_load')):
            engine_line(out, f, tip, (ax, ay), state, u, t, rings=rings)
    if s['line'] == 'back':
        draw_line()
    paste_rgba(out, flat_rgba(frame(f, oid, k), TONE_W), ox, oy)
    if s['line'] == 'top':
        draw_line()
    if power is not None:
        fish_meter(out, ax + (16 if OPT[(f, oid)]['meter'] == 'right' else -26), ay - 60, power)
    return out


# the game's timing for one cast (ms): the power swinging up through 1 and 2 to 3, down again and up (rodFrame:
# 1 + floor(power x 3), power = .5 - .5 cos 3t), let go at the top (the max cast's moment), the cast 4 5 6, the float
# landing 200 ms into 7, then the wait
CAST_SEQ = ([(1, 410, 'power'), (2, 230, 'power'), (3, 810, 'power'), (2, 230, 'power'), (1, 820, 'power'),
             (2, 230, 'power'), (3, 400, 'power')] + [(k, 120, 'fly') for k in (4, 5, 6)] +
            [(7, 200, 'fly'), (7, 1500, 'wait')])
# the wait, a bite (6 and 7 every 110 ms for the 0.8 s the take lasts), the fight (5 and 6 every 90 ms), the wait
BITE_SEQ = ([(7, 700, 'wait')] + [(6 + (i % 2), 110, 'bite') for i in range(8)] +
            [(5 + (i % 2), 90, 'fight') for i in range(16)] + [(7, 500, 'wait')])


def play(f, oid, seq):
    """(frames, durations) of a sequence at the game's timing: the power sampled every 60-70 ms so the meter and the
    hanging float follow the frame; the flight every 40 ms; the wait every 250 ms (the float bobs, the ripples run)"""
    ims, durs = [], []
    clock, t_cast, t_land, t_take, t_fight, t_pow = 0, None, None, None, None, None
    for k, ms, st in seq:
        if st == 'power':
            t_pow = clock if t_pow is None else t_pow
            steps = max(1, ms // 65)
        elif st == 'fly':
            t_cast = clock if t_cast is None else t_cast
            steps = max(1, ms // 40)
        elif st == 'wait':
            steps = max(1, ms // 250)
        else:
            steps = 1
        for j in range(steps):
            now = clock + j * ms / steps
            if st == 'power':
                p = .5 - .5 * math.cos((now - t_pow) / 1000 * 3.0)
                a = scene(f, oid, k, 'power', power=p)
            elif st == 'fly':
                u = (now - t_cast) / 560
                if u >= 1 and t_land is None:
                    t_land = t_cast + 560
                a = scene(f, oid, k, 'fly', u) if u < 1 else scene(f, oid, k, 'wait', t=now / 1000,
                                                                   rings=[now - t_land])
            elif st == 'wait':
                t_land = clock if t_land is None else t_land
                rings = [now - t_land - 1500 * i for i in range(int((now - t_land) // 1500) + 1)]
                a = scene(f, oid, k, 'wait', t=now / 1000, rings=rings)
            else:
                if st == 'bite':
                    t_take = clock if t_take is None else t_take
                    t0, tt = t_take, (now - t_take) / 1000
                else:
                    t_fight = clock if t_fight is None else t_fight
                    t0, tt = t_take if t_take is not None else t_fight, (now - t_fight) / 1000
                rings = [now - t0 - 280 * i for i in range(int((now - t0) // 280) + 1)]
                a = scene(f, oid, k, st, t=tt, rings=rings)
            ims.append(a)
            durs.append(int(round(ms / steps / 10.0)) * 10)
        clock += ms
    return ims, durs


def save_gif(ims, durs, path, sc):
    fr_ = [Image.fromarray(a[..., :3], 'RGB').resize((a.shape[1] * sc, a.shape[0] * sc), Image.NEAREST) for a in ims]
    fr_[0].save(path, save_all=True, append_images=fr_[1:], duration=durs, loop=0, disposal=2)


def tips_sheet(f, oid, sc=4):
    """the tip per frame: frames 0-7 on the light ground, no line, the tip's pixel ringed in red with its (x, y) under
    the frame; a ninth cell with all eight tips on the hold's figure, numbered, 1-7 joined in the game's order"""
    fw, fh = C.FW * sc, C.FH * sc
    gap = 2 * sc
    out = Image.new('RGBA', (8 + 9 * (fw + gap), fh + 30), (150, 146, 140, 255))
    d = ImageDraw.Draw(out)
    RED = (214, 30, 30, 255)
    for k in ALL:
        a = np.zeros((C.FH, C.FW, 4), np.uint8)
        a[..., :3] = C.hexrgb(GROUND)
        a[..., 3] = 255
        paste_rgba(a, flat_rgba(frame(f, oid, k), TONE), 0, 0)
        x0 = 8 + k * (fw + gap)
        out.alpha_composite(scaled(a, sc), (x0, 4))
        tx, ty = tip_of(f, oid, k)
        d.rectangle((x0 + tx * sc - 2, 4 + ty * sc - 2, x0 + (tx + 1) * sc + 1, 4 + (ty + 1) * sc + 1), outline=RED)
        d.text((x0 + 2, fh + 8), '%d   end (%d, %d)' % (k, tx, ty), fill=(20, 18, 24, 255))
    a = np.zeros((C.FH, C.FW, 4), np.uint8)
    a[..., :3] = C.hexrgb(GROUND)
    a[..., 3] = 255
    ghost = OPT[(f, oid)]['frames'][7]['base']
    g = np.zeros((C.FH, C.FW, 4), np.uint8)
    g[ghost != '.'] = C.hexrgb('#c4bdb4') + (255,)
    paste_rgba(a, g, 0, 0)
    x0 = 8 + 8 * (fw + gap)
    out.alpha_composite(scaled(a, sc), (x0, 4))
    pts = [(x0 + tip_of(f, oid, k)[0] * sc + sc // 2, 4 + tip_of(f, oid, k)[1] * sc + sc // 2) for k in ALL]
    d.line(pts[1:], fill=(40, 36, 44, 255), width=1)
    for k in ALL[1:]:
        px_, py_ = pts[k]
        d.rectangle((px_ - 2, py_ - 2, px_ + 2, py_ + 2), fill=RED)
        d.text((px_ + 5, py_ - 5), str(k), fill=(20, 18, 24, 255))
    d.text((x0 + 2, fh + 8), 'the ends, 1 to 7', fill=(20, 18, 24, 255))
    return out


# ==================================================================================================================
# THE BODY per frame (both facings): the knees give a pixel at the top of the wind-up (3), on the whip (5) and on the
# follow-through (6); the hair lags on 2 and 6 and lifts on 4 and 5. Frame 0 (never shown) is the hold, 7.
# ==================================================================================================================
GIVE = {0: 0, 1: 0, 2: 0, 3: 1, 4: 0, 5: 1, 6: 1, 7: 0}
HAIR = {2: 'lag', 4: 'up', 5: 'up', 6: 'lag'}
MIRROR = {'l': 'r', 'r': 'l', 'q': 'e', 'e': 'q', 'z': 'c', 'c': 'z'}


def base(f, k, arms=()):
    s = {'legs': 'crouch1' if GIVE[k] else 'stance', 'dy': GIVE[k], 'arms': list(arms)}
    if k in HAIR:
        s['hair'] = HAIR[k]
    return body(f, **s)


def mir(rows):
    """spans typed for the left of the picture, on its right (x' = 47 - x)"""
    return [(y, 47 - x1, 47 - x0) for y, x0, x1 in rows]


def mpath(path):
    return ''.join(MIRROR.get(ch, ch) for ch in path)


def option(f, oid, line, meter, note, frames):
    frames[0] = frames[7]
    OPT[(f, oid)] = {'line': line, 'meter': meter, 'note': note, 'frames': frames}


def F(f, k, arms, arm, rodpx, tip, fist=(), z='top', line='top'):
    """a frame of an option: her body with the locked arm parts `arms`; the typed rod arm over her; the rod on z ('top'
    in front of her, 'back' beyond her); `fist` typed over the rod (fists over the handle)"""
    b = base(f, k, arms)
    if z == 'top':
        return fr(b, top=[spans(arm), rodpx, spans(fist)], tip=tip, line=line, dy=GIVE[k])
    return fr(b, back=[rodpx], top=[spans(arm), spans(fist)], tip=tip, line=line, dy=GIVE[k])
# ---- her rod arm, typed (the left of the picture facing S; mirrored for the right) ---------------------------------
S_HIP = [(39, 15, 18), (40, 14, 17), (41, 14, 17), (42, 13, 16), (43, 13, 16), (44, 13, 16), (45, 13, 16)]
S_HIP_FIST = [(46, 13, 16), (47, 13, 16), (48, 13, 16)]
S_LEVEL = [(39, 15, 18), (40, 14, 17), (41, 13, 16), (42, 13, 15), (43, 13, 14)]
S_LEVEL_FIST = [(42, 9, 12), (43, 9, 12), (44, 9, 12)]
S_SHOULDER = [(39, 13, 18), (40, 12, 17), (41, 11, 15), (39, 10, 12), (40, 10, 12)]
S_SHOULDER_FIST = [(36, 10, 13), (37, 10, 13), (38, 10, 13)]
S_UP = [(38, 9, 17), (39, 6, 16), (40, 5, 9), (31, 3, 5), (32, 3, 5), (33, 3, 5), (34, 3, 5), (35, 3, 5),
        (36, 3, 5), (37, 3, 5), (38, 3, 6)]                       # the elbow out under the tip of her hair, the forearm up
S_UP_FIST = [(27, 3, 6), (28, 3, 6), (29, 3, 6), (30, 3, 6)]
_SL = [('axsl', 'over')]                    # her left arm hanging (the axe's locked part), the right of the picture
_SR = [('cansl', 'over')]                   # her right arm, the hand at her hip (the can's locked part), the left


def up(rows, n):
    return [(y - n, a, b) for y, a, b in rows]


# ==================================================================================================================
# FACING S, OPTION A: TIPPED DOWN AT THE WATER. Her right hand alone (the left of the picture), her left arm hanging.
# Wound up at her right side, never above her shoulder: the rod swings up from 30 to 60 degrees, leaning out; whipped
# down the same side; held pointing down and out at the water, the tip low in front of her right boot, the line
# running on down to the float.
# ==================================================================================================================
def _sa():
    fs = {}
    # 1 the lift: the fist at the front of her hip, the rod up and out at 30 degrees
    r, t = rod(12, 45, 'q l q l q q l q q l q q', side=(0, 1), reel=(13, 41), thin=3)
    fs[1] = F('S', 1, _SL, S_HIP[:6], r, t, up(S_HIP_FIST, 1))
    # 2 the wind-up: the fist up toward her shoulder, the rod at 45 degrees
    r, t = rod(10, 37, 'q q u q q u q q u q q u q q', side=(0, 1), reel=(12, 33))
    fs[2] = F('S', 2, _SL, up(S_SHOULDER, -2), r, t, up(S_SHOULDER_FIST, -2))
    # 3 the top: the fist at the front of her shoulder, the knees giving; the rod at 60 degrees (leaning out 30)
    r, t = rod(11, 35, 'q u q u q u q u q u q u q u q u q u q q', reel=(14, 31))
    fs[3] = F('S', 3, _SL, S_SHOULDER, r, t, S_SHOULDER_FIST)
    # 4 the load (120 ms): the fist the same, the rod nearly upright, its top trailing out
    r, t = rod(11, 35, '3u q 3u q 3u q 2u q 2u q u q u q', reel=(14, 31))
    fs[4] = F('S', 4, _SL, S_SHOULDER, r, t, S_SHOULDER_FIST)
    # 5 the whip (and the fight's high beat): the forearm level, the rod coming down at the camera, short
    r, t = rod(9, 44, 'l z l z l z z l z', side=(0, -1), reel=(9, 47), thin=3, grip=3)
    fs[5] = F('S', 5, _SL, S_LEVEL, r, t, S_LEVEL_FIST)
    # 6 the follow-through (and the bite's dip): the rod steep at the water, its tip in front of her right boot
    r, t = rod(13, 48, 'z z d z z d z d z d z d d', reel=(15, 52), butt='e e', bside=(0, -1))
    fs[6] = F('S', 6, _SL, S_HIP, r, t, S_HIP_FIST)
    # 7 the hold: the rod down and out at about 35 degrees, the tip low beside and in front of her right boot
    r, t = rod(13, 48, 'z z l z z l z z l z z z', side=(0, 1), reel=(12, 53), butt='e e', bside=(0, -1))
    fs[7] = F('S', 7, _SL, S_HIP, r, t, S_HIP_FIST)
    return fs


option('S', 'A', 'A  tipped down at the water', 'right', {
    'path': 'her right hand alone, on the left of the picture, never above her shoulder. 1-3 the rod swings up beside '
            'her from 30 to 45 to 60 degrees above level, the fist rising from her hip to the front of her shoulder, '
            'the tip on the frame\'s left edge; 4 nearly upright, its top trailing out; 5 the forearm level, the rod '
            'short, coming down at the camera; 6 steep at the water, the tip in front of her right boot; 7 down and '
            'out at about 35 degrees.',
    'tip': 'LOW: 17 px left of her right boot and 4 rows above her soles (the hold), 12 px left and a row under '
           'them on the bite\'s dip. The line runs on from the tip, down and in to the float.',
    'engine': ['nothing moved: every frame a front part, the line drawn last over everything and the power meter '
               'where they are today.',
               'the tip is on column 0 on 1, 2, 3 and 5, so the float hanging there is half outside her cell (the '
               'engine draws it there today).']}, _sa())


# ==================================================================================================================
# FACING S, OPTION B: SHORTENED. Both hands (her left fist behind her right on the grip, at her right hip), and the
# rod never above her chest: a flick from the hip. Wound up by raising it beside her hip; held LEVEL out past her
# hip, short and thick (pointing at the camera and to her right, foreshortened), the tip at waist height, the line
# hanging from it.
# ==================================================================================================================
S_B_LEFT = [(39, 31, 33), (40, 31, 33), (41, 31, 33), (42, 30, 32)]          # her left upper arm, the forearm across her
S_TWO = [(39, 15, 18), (40, 14, 17), (41, 14, 17), (42, 13, 16), (43, 13, 16)]
S_TWO_FIST = [(44, 11, 14), (45, 11, 14), (46, 11, 14), (44, 15, 18), (45, 15, 18)]


def _sb():
    fs = {}
    both = S_TWO + S_B_LEFT
    # 1 the lift: the rod up and out at about 25 degrees
    r, t = rod(10, 44, 'l q l q l q l q l q', side=(0, 1), reel=(9, 49), thin=3)
    fs[1] = F('S', 1, [], both, r, t, S_TWO_FIST)
    # 2 the wind-up: at 45 degrees, the fists a pixel higher
    r, t = rod(10, 43, 'q q q u q q q u q q q', side=(0, -1), reel=(12, 39))
    fs[2] = F('S', 2, [], both, r, t, up(S_TWO_FIST, 1))
    # 3 the top: at about 55 degrees, the fists 2 px higher, the knees giving
    r, t = rod(10, 42, 'q u q q u q u q q u q u q q u q', side=(1, 0), reel=(13, 38))
    fs[3] = F('S', 3, [], both, r, t, up(S_TWO_FIST, 2))
    # 4 the load: at 45 degrees, its top trailing up
    r, t = rod(10, 43, 'q q u q q u q u q u q u u', side=(0, 1), reel=(11, 39))
    fs[4] = F('S', 4, [], both, r, t, up(S_TWO_FIST, 1))
    # 5 the whip (and the fight's high beat): the fists up a little, the rod arched, its tip bowing toward the water
    r, t = rod(10, 43, 'q l q l l l z l z z', side=(0, 1), reel=(9, 47), thin=3)
    fs[5] = F('S', 5, [], both, r, t, up(S_TWO_FIST, 2))
    # 6 the follow-through (and the bite's dip): the rod level then bowed down at the water
    r, t = rod(10, 45, 'l l z l z l z z z z', side=(0, 1), reel=(10, 49), thin=3)
    fs[6] = F('S', 6, [], both, r, t, S_TWO_FIST)
    # 7 the hold: the rod level, a touch up, short and thick; the tip at waist height at the frame's edge
    r, t = rod(10, 45, 'l l l q l l l q l l', side=(0, 1), reel=(9, 49), thin=3)
    fs[7] = F('S', 7, [], both, r, t, S_TWO_FIST)
    return fs


option('S', 'B', 'B  shortened: a flick from the hip, held level', 'right', {
    'path': 'both hands at her right hip (the left of the picture), the rod never above her chest. 1-3 raised beside '
            'her hip from 25 to 45 to 55 degrees, the fists rising 2 px; 4 back at 45, its top trailing up; 5 arched, '
            'the fists up; 6 bowed down at the water; 7 level, a touch up, short and thick (pointing at the camera '
            'and to her right).',
    'tip': 'AT WAIST HEIGHT on the frame\'s left edge (column 0, row 43), 9 rows lower on the bite\'s dip. The line '
           'hangs from it at a right angle to the rod.',
    'engine': ['nothing moved: every frame a front part, the line drawn last, the meter where it is today.',
               'the tip is on column 0 in six frames: a 13 px rod is the longest that fits level beside her.']},
       _sb())


# ==================================================================================================================
# FACING S, OPTION C: SWUNG OUT AND UP. On her LEFT side (the right of the picture): her left fist on the grip just
# outside her waist, her right hand at her hip. Wound up at her left side as A is at her right; held up and out at
# about 60 degrees past the tip of her hair, the tip beside her head; the line falls from the tip down her side to the
# water. A bite pulls the tip down.
# ==================================================================================================================
S_C_ARM = [(39, 31, 34), (40, 31, 34), (41, 31, 34), (42, 31, 34), (43, 31, 35), (44, 32, 35), (45, 33, 34)]
S_C_FIST = [(44, 33, 36), (45, 33, 36), (46, 33, 36)]
S_C_SH = mir(up(S_SHOULDER, -2))                     # the fist at the front of her left shoulder, under the tip of her hair
S_C_SH_FIST = mir(up(S_SHOULDER_FIST, -2))


def _sc():
    fs = {}
    # 1 the lift: the rod out at 30 degrees
    r, t = rod(35, 44, mpath('q l q l q q l q q l q q'), side=(0, 1), reel=(34, 40), thin=3)
    fs[1] = F('S', 1, _SR, S_C_ARM, r, t, up(S_C_FIST, 1))
    # 2 the wind-up: her left fist up toward her shoulder, the rod at 45 degrees
    r, t = rod(37, 39, mpath('q q u q q u q q u q q u q q'), side=(0, 1), reel=(35, 35))
    fs[2] = F('S', 2, _SR, up(S_C_SH, -2), r, t, up(S_C_SH_FIST, -2))
    # 3 the top: the fist at the front of her left shoulder, the knees giving; the rod at 60 degrees
    r, t = rod(36, 37, mpath('q u q u q u q u q u q u q u q u q u q q'), side=(-1, 0), reel=(33, 33))
    fs[3] = F('S', 3, _SR, S_C_SH, r, t, S_C_SH_FIST)
    # 4 the load: the rod nearly upright, its top trailing out
    r, t = rod(36, 37, mpath('3u q 3u q 3u q 2u q 2u q u q u q'), side=(-1, 0), reel=(33, 33))
    fs[4] = F('S', 4, _SR, S_C_SH, r, t, S_C_SH_FIST)
    # 5 the whip (and the fight's high beat): steeper than the hold, its top bowed over toward the water
    r, t = rod(35, 43, 'u e u u e u u e u u e u u e u e u e e e r', reel=(38, 40), butt='z')
    fs[5] = F('S', 5, _SR, S_C_ARM, r, t, up(S_C_FIST, 1))
    # 6 the follow-through (and the bite's dip): lower than the hold, the last pixels drooping
    r, t = rod(35, 44, 'e u e e u e e u e e u e e r e r', reel=(39, 44), side=(0, 1), butt='z')
    fs[6] = F('S', 6, _SR, S_C_ARM, r, t, S_C_FIST)
    # 7 the hold: up and out at about 60 degrees, straight, the tip beside her head
    r, t = rod(35, 44, 'e u e u e u u e u e u e u u e u e u e u u e u', reel=(38, 43), butt='z')
    fs[7] = F('S', 7, _SR, S_C_ARM, r, t, S_C_FIST)
    return fs


option('S', 'C', 'C  swung out and up, the line hanging', 'left', {
    'path': 'on her LEFT side (the right of the picture), her left fist on the grip just outside her waist, her right '
            'hand at her hip. 1-3 as A\'s wind-up on the other side (30, 45, 60 degrees, the fist from her waist to '
            'the front of her left shoulder); 4 nearly upright; 5 steeper than the hold, its top bowed over toward the '
            'water; 6 lower than the hold, drooping; 7 up and out at about 60 degrees, straight, across the tip of her '
            'hair.',
    'tip': 'HIGH: beside her head at ear height, 8 px right of her hair (45, 21); 10 px lower on the bite\'s dip. '
           'The line falls from the tip down her left side to the float, 8 px clear of her boots.',
    'engine': ['THE POWER METER MOVED: where it is today (X+16) it covers the rod and the hanging float on 2 and 3 '
               '(25 float px, 20-27 rod px); drawn here mirrored, at X-26.',
               'every frame a front part (the rod lies over the tip of her hair on 5-7); the line drawn last, as '
               'today.']}, _sc())


# ==================================================================================================================
# FACING N. The rod is beyond her (a back part, under her body) whenever it points at the water, and the line and
# float with it; drawn back toward the camera on the wind-up it is in front of her (a top part). Her right arm is on
# the right of the picture.
# ==================================================================================================================
_NL = [('axnl', 'over')]                    # her left arm hanging (the axe's locked part), the left of the picture
N_HIP = [(38, 30, 32), (39, 30, 33), (40, 31, 34), (41, 31, 34), (42, 32, 35), (43, 32, 35)]
N_HIP_FIST = [(43, 34, 37), (44, 34, 37), (45, 34, 37)]
N_SH = [(38, 30, 34), (39, 31, 36), (40, 33, 37), (41, 35, 37), (35, 36, 38), (36, 36, 38), (37, 36, 38)]
N_SH_FIST = [(32, 36, 39), (33, 36, 39), (34, 36, 39)]


# ==================================================================================================================
# FACING N, OPTION A: STEEP BESIDE HER HEAD. Her right hand alone, the fist showing just outside her right hip. Held
# steep (about 73 degrees) up past the right of her hair, the tip above her head's height at the frame's right; the
# line leaves the tip up and in toward the float. Wound up by letting the rod down and out to her right (30, 45, 60
# degrees from upright: back toward the camera); a bite bows the top in toward the float.
# ==================================================================================================================
def _na():
    fs = {}
    # 1 the lift: leaning out 30 degrees
    r, t = rod(36, 42, 'e u e e u e u e e u e u e e u e u e u', side=(-1, 0), reel=(41, 40))
    fs[1] = F('N', 1, _NL, N_HIP, r, t, N_HIP_FIST, z='top')
    # 2 the wind-up: 50 degrees
    r, t = rod(36, 42, 'e e u e e e e u e e e e e', side=(0, 1), reel=(41, 42))
    fs[2] = F('N', 2, _NL, N_HIP, r, t, N_HIP_FIST, z='top')
    # 3 the top: 65 degrees out, lower and shorter (toward the camera), the knees giving
    r, t = rod(36, 42, 'e r e r e r e r e r e', side=(0, 1), reel=(41, 43), thin=3)
    fs[3] = F('N', 3, _NL, N_HIP, r, t, N_HIP_FIST, z='top')
    # 4 the load: the fist up beside her shoulder, the rod upright, its top trailing out (beyond her from here on)
    r, t = rod(37, 31, '4u e 4u e 3u e 3u e 2u e 2u e u e u', side=(1, 0), reel=(40, 28))
    fs[4] = F('N', 4, _NL, N_SH, r, t, N_SH_FIST, z='back', line='back')
    # 5 the whip (and the fight's high beat): the fist a little higher than the hold, the top bowed well in
    r, t = rod(36, 41, '2u e 2u e 2u e 3u e 3u e 3u q 2u q 2u q u q u q u', side=(1, 0), reel=(39, 38))
    fs[5] = F('N', 5, _NL, N_HIP, r, t, up(N_HIP_FIST, 1), z='back', line='back')
    # 6 the follow-through (and the bite's dip): the top third bowed in toward the float
    r, t = rod(36, 42, '2u e 2u e 2u e 2u e 3u e 3u e 4u q 3u q 2u', side=(1, 0), reel=(39, 39))
    fs[6] = F('N', 6, _NL, N_HIP, r, t, N_HIP_FIST, z='back', line='back')
    # 7 the hold: steep, straight, the tip above her head's height
    r, t = rod(36, 42, '2u e 2u e 2u e 2u e 2u e 2u e 2u e 2u e 2u e 2u', side=(1, 0), reel=(39, 39))
    fs[7] = F('N', 7, _NL, N_HIP, r, t, N_HIP_FIST, z='back', line='back')
    return fs


option('N', 'A', 'A  steep beside her head', 'left', {
    'path': 'her right hand alone, the fist showing just outside her right hip. 1-3 the rod let down and out to her '
            'right, 30, 50 and 65 degrees from upright and shorter each time (back toward the camera: in front of '
            'her); 4 the fist up beside her shoulder, the rod upright, its top trailing out; 5 the top bowed well in '
            'toward the float; 6 bowed a little; 7 steep (about 73 degrees), straight, 3 px clear of her hair.',
    'tip': 'ABOVE HER HEAD\'S HEIGHT, BESIDE HER: 8 px right of her hair and 3 rows over her crown (45, 13); the '
           'bite bows it 5 px in. The line leaves it up and in to the float.',
    'engine': ['THE POWER METER MOVED: today\'s place covers the rod and the float on 1 and 2; mirrored to X-26.',
               'THE ROD A BACK PART on 4-7 (beyond her) and a front part on 1-3, and THE LINE AND FLOAT DRAWN WITH '
               'THE ROD\'S LAYER: under her body on 4-7 (today they are drawn last, over her).',
               'A LONGER SHORTEST CAST facing N: at least 1.6 m (52 px), or the float lands on her hair.']}, _na())


# ==================================================================================================================
# FACING N, OPTION B: LEANT IN BEHIND HER HEAD. Both hands in front of her (hidden), both elbows out. The rod runs up
# behind her head and out over the right of her crown: the tip ABOVE her, the line straight on up to the float.
# Wound up by tilting it out to the right of her head, the fists coming up beside her ear.
# ==================================================================================================================
N_B_R = [(38, 30, 32), (39, 30, 33), (40, 31, 34), (41, 31, 34), (42, 31, 34), (43, 31, 33)]     # right elbow out
N_B_L = [(38, 16, 18), (39, 15, 18), (40, 14, 17), (41, 14, 17), (42, 14, 17), (43, 15, 17)]     # left elbow out


def _nb():
    fs = {}
    two = N_B_R + N_B_L
    # 1 the lift: the fists up beside her right ear (the right elbow out), the rod leaning out 30 degrees, in front
    r, t = rod(38, 30, 'e u e u e u e u e u e u e u e e', side=(-1, 0), reel=(42, 29))
    fs[1] = F('N', 1, [], N_SH + N_B_L, r, t, N_SH_FIST + [(35, 39, 40)], z='top')
    # 2 the wind-up: at 45 degrees
    r, t = rod(38, 30, 'e e e e e e e e e', side=(0, 1), reel=(42, 29), thin=3)
    fs[2] = F('N', 2, [], N_SH + N_B_L, r, t, N_SH_FIST + [(35, 39, 40)], z='top')
    # 3 the top: lower and shorter, the knees giving
    r, t = rod(38, 31, 'e r e r e r e r e', side=(0, 1), reel=(42, 31), thin=3)
    fs[3] = F('N', 3, [], N_SH + N_B_L, r, t, N_SH_FIST + [(35, 39, 40)], z='top')
    # 4 the load: the fists by her ear, the rod upright beside her hair, its top trailing out
    r, t = rod(38, 31, '4u e 4u e 3u e 3u e 2u e 2u e u e u', side=(-1, 0), reel=(41, 28))
    fs[4] = F('N', 4, [], N_SH + N_B_L, r, t, N_SH_FIST + [(35, 39, 40)], z='back', line='back')
    # 5 the whip (and the fight's high beat): behind her head, the top bowed in toward the float
    r, t = rod(31, 30, '3u e 4u e 5u 3u q 2u q 2u q u q u q q', side=(-1, 0))
    fs[5] = F('N', 5, [], two, r, t, z='back', line='back')
    # 6 the follow-through (and the bite's dip): the top bowed in a little
    r, t = rod(31, 30, '3u e 4u e 5u e 5u q 3u q 2u q q', side=(-1, 0))
    fs[6] = F('N', 6, [], two, r, t, z='back', line='back')
    # 7 the hold: behind her head, leaning a little right, the tip above the right of her crown
    r, t = rod(31, 30, '4u e 5u e 5u e 5u e 5u', side=(-1, 0))
    fs[7] = F('N', 7, [], two, r, t, z='back', line='back')
    return fs


option('N', 'B', 'B  leant in behind her head, the tip above her', 'left', {
    'path': 'both hands in front of her (hidden), both elbows out. 1-3 the fists come up beside her right ear, the '
            'elbow out, the rod tilted out to the right at 30, 45 and 65 degrees, in front of her; 4 upright beside '
            'her hair; 5-7 behind her head: only its top 14 rows show, over the right of her crown, bowed in on 5 and '
            '6, leaning a little right on the hold.',
    'tip': 'ABOVE HER: 2 rows under the frame\'s top, over the right of her crown (35, 2); the bite bows it 5 px in. '
           'The line runs straight on up to the float.',
    'engine': ['THE POWER METER MOVED (as A).',
               'the rod a back part on 4-7, most of it hidden by her head; the line and float drawn with it, under '
               'her.',
               'a longer shortest cast facing N (as A); the tip uses the top rows of her cell.']}, _nb())


# ==================================================================================================================
# FACING N, OPTION C: SWUNG OUT TO THE SIDE. Her right hand alone at her hip. Held out at 45 degrees on her right, the
# tip beside her head's height at the frame's edge; the line doubles back from the tip, up and in to the float: a V.
# Wound up low: the rod swings down and back beside her leg, toward the camera. A bite bows the top up and in.
# ==================================================================================================================
def _nc():
    fs = {}
    # 1 the lift: the rod level out to her right
    r, t = rod(37, 43, 'r r e r r r e r r r', side=(0, 1), reel=(40, 46), thin=3)
    fs[1] = F('N', 1, _NL, N_HIP, r, t, N_HIP_FIST, z='top')
    # 2 the wind-up: down and out at 30 degrees, toward the camera
    r, t = rod(37, 45, 'r c r r c r r c r r', side=(0, -1), reel=(40, 49), thin=3)
    fs[2] = F('N', 2, _NL, N_HIP, r, t, N_HIP_FIST, z='top')
    # 3 the top: down at 55 degrees beside her leg, the knees giving
    r, t = rod(37, 45, 'c d c c d c c d c d c d c', side=(-1, 0), reel=(41, 47))
    fs[3] = F('N', 3, _NL, N_HIP, r, t, N_HIP_FIST, z='top')
    # 4 the load: swung up past level, its top trailing down
    r, t = rod(37, 43, 'e r e e r e r r r c', side=(0, 1), reel=(40, 45), thin=3)
    fs[4] = F('N', 4, _NL, N_HIP, r, t, N_HIP_FIST, z='back', line='back')
    # 5 the whip (and the fight's high beat): steeper than the hold, the top bowed up and in
    r, t = rod(37, 42, 'e u e u e u u e u u u u q u u q u q', side=(1, 0), reel=(41, 41))
    fs[5] = F('N', 5, _NL, N_HIP, r, t, up(N_HIP_FIST, 1), z='back', line='back')
    # 6 the follow-through (and the bite's dip): the last third bowed up toward the float
    r, t = rod(37, 43, 'e e u e e u e u e u u u q u u u', side=(0, 1), reel=(41, 43))
    fs[6] = F('N', 6, _NL, N_HIP, r, t, N_HIP_FIST, z='back', line='back')
    # 7 the hold: out at 45 degrees, straight
    r, t = rod(37, 43, 'e e u e e u e e u e e u e e', side=(0, 1), reel=(41, 43))
    fs[7] = F('N', 7, _NL, N_HIP, r, t, N_HIP_FIST, z='back', line='back')
    return fs


option('N', 'C', 'C  swung out to the side, the line doubling back', 'right', {
    'path': 'her right hand alone at her hip, the rod never above her shoulder. 1-3 the rod swings down and back '
            'beside her leg, level, 30 degrees down, 55 degrees down (toward the camera: in front of her); 4 swung up '
            'past level; 5 steeper than the hold, its top bowed up and in; 6 the last third bowed up; 7 out at 45 '
            'degrees, straight.',
    'tip': 'BESIDE HER at cheek height on the frame\'s right edge (47, 29), 10 px right of her hair; the bite bows '
           'it 5 px up and in. The line doubles back from the tip, up and in to the float: a V.',
    'engine': ['the power meter where it is today (the wind-up is under it).',
               'the rod a back part on 4-7 and a front part on 1-3; the line and float drawn with the rod\'s layer.',
               'on 3 the float hangs 5 rows under her cell.',
               'a longer shortest cast facing N (as A).']}, _nc())


# ==================================================================================================================
# ROUND 2 (after round 1's critic: S A 5.5, S B 4.0, S C 4.5; N A 6.0, N B 2.0, N C 4.5; the picks S A and N A, each
# needing one short pass on named frames; BLOCKING N B an aerial, S C 7 one long pole, S B the rod her arm). A2 per
# facing, with exactly the critic's changes (the coordinator's ruling 1):
#   S A2  1-3 and 7 kept (the reel on 2-4 moved off the tip of her hair, to the outer side under the shaft beside her
#         fist: it read as a hair clip); 4 the rod BENT BACK (one arc, its top third curving in over her shoulder, the
#         tip 8 px behind the butt's line); 5 a TRUE HIGH PULL (the fist at her ribs, the rod arched up and out and
#         bowing down to a tip near row 38, 19 rows over the hold's); 6 the tip lifted above her soles (row 59).
#   N A2  1, 2 and 7 kept; 3 takes N C 3's steep downward angle with the fist raised 6 px to her ribs, so the hanging
#         float stays inside her cell, off the ground under her; 4 bent back (the top third curving out, the tip 7 px
#         behind the butt's line) with the forearm joined to the upper arm; 5 the fist up at her ribs, 6 at her hip:
#         the fist moves 6 px between the fight's two beats.
# RULING 2, the load (4): today the engine starts the float's flight at the release, which is frame 4's first moment,
# so for 4's 120 ms the float (u 0 to 0.21 of its flight) is drawn on the tip of the bent-back rod, a lollipop. The
# install should draw NO line and NO float while castT < 0.12 s (frame 4) and start showing the flight on 5, where the
# float is already 5-10 px out from the tip. These options are drawn so ('hide_load').
# ==================================================================================================================
S_RIBS = [(39, 15, 18), (40, 15, 18), (41, 15, 17), (42, 14, 16)]
S_RIBS_FIST = [(39, 11, 14), (40, 11, 14), (41, 11, 14)]
N_RIBS = [(38, 30, 33), (39, 30, 33), (40, 31, 33)]
N_RIBS_FIST = [(37, 34, 37), (38, 34, 37), (39, 34, 37)]
N_SH2 = N_SH + [(38, 36, 38)]                     # the forearm joined to the upper arm


def _sa2():
    fs = dict(OPT[('S', 'A')]['frames'])
    r, t = rod(10, 37, 'q q u q q u q q u q q u q q', side=(0, 1), reel=(7, 38))
    fs[2] = F('S', 2, _SL, up(S_SHOULDER, -2), r, t, up(S_SHOULDER_FIST, -2))
    r, t = rod(11, 35, 'q u q u q u q u q u q u q u q u q u q q', reel=(8, 38))
    fs[3] = F('S', 3, _SL, S_SHOULDER, r, t, S_SHOULDER_FIST)
    # 4 the load: one arc, leaning out from the fist, upright, then its top third curving back in over her shoulder
    r, t = rod(11, 35, 'q u q u u q u u q 6u e u u e u e u e', side=(-1, 0), reel=(7, 39))
    fs[4] = F('S', 4, _SL, S_SHOULDER, r, t, S_SHOULDER_FIST)
    # 5 the high pull: the fist at her ribs, the rod arched up and out, bowing down toward the float at its tip
    r, t = rod(11, 40, 'q u q q q l l z z l z', side=(0, 1), reel=(9, 43), thin=3)
    fs[5] = F('S', 5, _SL, S_RIBS, r, t, S_RIBS_FIST)
    # 6 the follow-through: the tip above her soles
    r, t = rod(13, 48, 'z d z z d z z d z z', reel=(15, 52), butt='e e', bside=(0, -1))
    fs[6] = F('S', 6, _SL, S_HIP, r, t, S_HIP_FIST)
    return fs


def _na2():
    fs = dict(OPT[('N', 'A')]['frames'])
    # 3 the top: N C 3's steep downward angle, the fist raised to her ribs
    r, t = rod(37, 39, 'c d c c d c c d c d c d c', side=(-1, 0), reel=(41, 41))
    fs[3] = F('N', 3, _NL, N_RIBS, r, t, N_RIBS_FIST, z='top')
    # 4 the load: upright from the fist beside her shoulder, its top third curving back out
    r, t = rod(37, 31, '6u 4u e 3u e 2u e u e u e e e', side=(1, 0), reel=(40, 28))
    fs[4] = F('N', 4, _NL, N_SH2, r, t, N_SH_FIST, z='back', line='back')
    # 5 the high pull: the fist up at her ribs, the top bowed in toward the float
    r, t = rod(36, 37, '2u e 2u e 3u e 3u e 4u 3u q 2u q u q u q', side=(1, 0), reel=(39, 34))
    fs[5] = F('N', 5, _NL, N_RIBS, r, t, N_RIBS_FIST, z='back', line='back')
    return fs


option('S', 'A2', 'A2  tipped down at the water, round 2', 'right', {
    'path': 'A with the critic\'s changes: 1-3 and 7 kept (the reel on 2-4 off her hair); 4 bent back; 5 a true high '
            'pull, the fist at her ribs and the rod arched; 6 the tip above her soles.',
    'tip': 'as A: low outside her right boot on the hold (1, 57); the bite dips it to (6, 59), the fight lifts it to '
           'row 39.',
    'engine': ['as A, and NO LINE OR FLOAT ON FRAME 4 (castT < 0.12 s): the flight shows from frame 5.']}, _sa2())
option('N', 'A2', 'A2  steep beside her head, round 2', 'left', {
    'path': 'A with the critic\'s changes: 1, 2 and 7 kept; 3 steep down and back beside her, the fist at her ribs; '
            '4 bent back, the arm joined; 5 the fist at her ribs, 6 at her hip.',
    'tip': 'as A: beside her, above her head\'s height, on the hold (45, 13).',
    'engine': ['as A, and NO LINE OR FLOAT ON FRAME 4 (castT < 0.12 s): the flight shows from frame 5.']}, _na2())
OPT[('S', 'A2')]['hide_load'] = OPT[('N', 'A2')]['hide_load'] = True
ROUND1 = [k for k in sorted(OPT) if k[1] in 'ABC']
ROUND2 = [('S', 'A2'), ('N', 'A2')]


# ---- checks -----------------------------------------------------------------------------------------------------------
METER = {'right': 16, 'left': -26}          # fishMeter's x from her anchor: today's, and mirrored (an engine need)


def float_box(tip):
    """the hanging float's pixels while the power builds: fishFloat at (tip x, tip y + 9), in the air"""
    x, y = tip[0], tip[1] + 9
    return {(x + x0 + i, y + dy) for dy, x0, w in ((-7, 0, 1), (-6, 0, 1), (-5, -1, 3), (-4, -2, 5), (-3, -2, 5),
                                                   (-2, -2, 5), (-1, -2, 5), (0, -1, 3), (1, 0, 1)) for i in range(w)}


def near(pts, chars, letter):
    """how many of pts lie on, or 4-next to, a pixel of `letter`"""
    n = 0
    for x, y in pts:
        for xx, yy in ((x, y), (x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= xx < C.FW and 0 <= yy < C.FH and chars[yy, xx] == letter:
                n += 1
                break
    return n


def line_pixels(f, tip, state, u=0.0, t=0.0):
    """the pixels the engine's line (not the float) takes in her frame's coordinates, for one state"""
    pad = 160
    a = np.zeros((C.FH + 2 * pad, C.FW + 2 * pad, 4), np.uint8)
    tx, ty = target(f, (C.AX + pad, C.AY + pad), CAST_M * PPM)
    frm = (tip[0] + pad, tip[1] + pad)
    if state == 'wait':
        fish_line(a, frm, (tx, ty - 4), False, '#ffffff')
    else:
        dl = math.hypot(tx - C.AX - pad, ty - C.AY - pad)
        ux, uy = (tx - C.AX - pad) / dl, (ty - C.AY - pad) / dl
        fish_line(a, frm, (tx + ux * 14, ty + uy * 7 - 1), True, '#ffffff')
    ys, xs = np.nonzero(a[..., 3])
    return {(int(x) - pad, int(y) - pad) for x, y in zip(xs, ys)}


def check():
    bad = 0
    for (f, oid) in sorted(OPT):
        o = OPT[(f, oid)]
        print('%s %s  %s   (the power meter on the %s)' % (f, oid, o['line'], o['meter']))
        prev = frame(f, oid, 7)
        mx = C.AX + METER[o['meter']]
        meter = {(x, y) for x in range(mx - 1, mx + 9) for y in range(-1, 39)}
        other = {(x, y) for x in range(C.AX + METER['left' if o['meter'] == 'right' else 'right'] - 1,
                                       C.AX + METER['left' if o['meter'] == 'right' else 'right'] + 9)
                 for y in range(-1, 39)}
        for k in ALL:
            c = frame(f, oid, k)
            letters = set(c.flatten()) - {'.'}
            tip = tip_of(f, oid, k)
            nb, nt = int((c == 'B').sum()), int((c == 'T').sum())
            msg = []
            if not letters <= set('BT'):
                msg.append('LETTERS %s' % sorted(letters))
            if not (0 <= tip[0] < C.FW and 0 <= tip[1] < C.FH):
                msg.append('TIP OUTSIDE THE FRAME')
            elif c[tip[1], tip[0]] != 'T' and o['frames'][k]['line'] == 'top':
                msg.append('THE TIP IS NOT A ROD PIXEL (%s)' % c[tip[1], tip[0]])
            elif c[tip[1], tip[0]] == 'B':
                msg.append('THE TIP IS HIDDEN BEHIND HER')
            ch = int((c != prev).sum())
            if k and ch == 0:
                msg.append('THE SAME PICTURE AS THE FRAME BEFORE')
            info = 'frame %d  body %4d  rod %3d  tip (%2d, %2d)  line %-4s  changed %3d px' % (
                k, nb, nt, tip[0], tip[1], o['frames'][k]['line'], ch)
            if k in (1, 2, 3):
                fb = float_box(tip)
                rodpx = {(x, y) for y in range(C.FH) for x in range(C.FW) if c[y, x] == 'T'}
                info += '   float: on her %d px, on or next to the rod %d px, under the meter %d px (the rod %d px; ' \
                        'the other side %d and %d)' % (
                            sum(1 for x, y in fb if 0 <= x < C.FW and 0 <= y < C.FH and c[y, x] == 'B'),
                            near(fb, c, 'T'), len(fb & meter), len(rodpx & meter), len(fb & other), len(rodpx & other))
                if fb & meter or rodpx & meter:
                    msg.append('THE METER COVERS THE ROD OR THE FLOAT')
            if k in (6, 7):
                lp = line_pixels(f, tip, 'wait' if k == 7 else 'bite')
                on = sum(1 for x, y in lp if 0 <= x < C.FW and 0 <= y < C.FH and c[y, x] == 'B')
                info += '   the %s line crosses her on %d px' % ('slack' if k == 7 else 'taut', on)
            print('   ' + info + ('   ' + '; '.join(msg) if msg else ''))
            bad += len(msg)
            prev = c
        t7, t6, t5 = (tip_of(f, oid, k) for k in (7, 6, 5))
        print('   the bite (6/7) moves the tip %.1f px, the fight (5/6) %.1f px; the wind-up 1 -> 2 -> 3 %.1f and %.1f px'
              % (math.dist(t6, t7), math.dist(t5, t6), math.dist(tip_of(f, oid, 1), tip_of(f, oid, 2)),
                 math.dist(tip_of(f, oid, 2), tip_of(f, oid, 3))))
    for f in 'SN':
        mn = 60 - round(1.33 * PPM) if f == 'N' else 60 + round(1.33 * PPM)
        print('facing %s: the weakest cast lands on row %d of her frame, a good one (%.1f m) on row %d' % (
            f, mn, CAST_M, 60 + (1 if f == 'S' else -1) * round(CAST_M * PPM)))
    print('%d faults' % bad)
    return bad


def hair_rows(f, k):
    """her head and hair on frame k: the body's pixels above her shoulders (row 38 with the frame's give)"""
    b = OPT[(f, 'A2')]['frames'][k]['base']
    return {(x, y) for y in range(38 + GIVE[k]) for x in range(C.FW) if b[y, x] == 'B'}


def check2():
    """round 2: the critic's points on the two picks, measured (each line says the point and the number)"""
    bad = 0

    def point(ok, text):
        nonlocal bad
        bad += 0 if ok else 1
        print('   %s  %s' % ('met    ' if ok else 'NOT MET', text))
    S, N = OPT[('S', 'A2')]['frames'], OPT[('N', 'A2')]['frames']
    S1, N1 = OPT[('S', 'A')]['frames'], OPT[('N', 'A')]['frames']
    same = lambda a, b: all((frame(*a) == frame(*b)).all() for _ in (0,))
    print('S A2 against the critic\'s list')
    point(all(S[k] is S1[k] for k in (1, 7)) and S[0] is S[7], 'frames 1 and 7 are round 1\'s own')
    for k in (2, 3):
        d = int((frame('S', 'A', k) != frame('S', 'A2', k)).sum())
        point(d <= 18 and tip_of('S', 'A', k) == tip_of('S', 'A2', k),
              'frame %d kept: only its reel moved (%d px differ, the tip the same)' % (k, d))
    for k in (2, 3, 4):
        s = S[k]
        reel = {(x, y) for px in s['top'] for x, y, ch in px if ch == 'T'}
        # the reel is the only solid 3x3 of the rod: find it
        box = [(x, y) for x, y in reel if all((x + i, y + j) in reel for i in (-1, 0, 1) for j in (-1, 0, 1))]
        on = sum(1 for cx, cy in box for i in (-1, 0, 1) for j in (-1, 0, 1) if (cx + i, cy + j) in hair_rows('S', k))
        point(len(box) >= 1 and on == 0, 'frame %d: the reel off her hair (%d px on it)' % (k, on))
    t4, t5, t6, t7 = (tip_of('S', 'A2', k) for k in (4, 5, 6, 7))
    point(t4[0] - 11 >= 0 and abs(t4[0] - 4) >= 3, 'frame 4 bent back: the tip %d px behind where round 1\'s stood, at '
          'column %d over the fist\'s own column' % (t4[0] - 4, t4[0]))
    point(not OPT[('S', 'A2')].get('hide_load') is False, 'frame 4: no line and no float drawn (the install\'s to do)')
    point(35 <= t5[1] <= 39, 'frame 5 a high pull: the tip on row %d (the hold\'s on %d; round 1\'s on 50)' % (t5[1], t7[1]))
    fist5 = [y for px in S[5]['top'][-1:] for x, y, ch in px]
    point(39 <= min(fist5) and max(fist5) <= 43, 'frame 5: the fist at her ribs, rows %d-%d' % (min(fist5), max(fist5)))
    c5 = frame('S', 'A2', 5)
    apex = min(y for y in range(C.FH) for x in range(C.FW) if c5[y, x] == 'T')
    point(t5[1] - apex >= 3, 'frame 5 bowed toward the float: the rod\'s crown %d rows over its tip' % (t5[1] - apex))
    point(t6[1] < 61, 'frame 6: the tip on row %d, above her soles (row 61)' % t6[1])
    point(abs(t5[1] - t4[1]) < 37, 'the cast: the tip drops %d rows from 4 to 5 (37 in round 1)' % (t5[1] - t4[1]))
    point(math.dist(t6, t7) >= 5, 'the bite still moves the tip %.1f px' % math.dist(t6, t7))
    print('N A2 against the critic\'s list')
    point(all(N[k] is N1[k] for k in (1, 2, 7)), 'frames 1, 2 and 7 are round 1\'s own')
    c3, c2 = frame('N', 'A2', 3), frame('N', 'A2', 2)
    n3 = math.dist(tip_of('N', 'A2', 3), (37, 39 + GIVE[3]))
    n3old = math.dist(tip_of('N', 'A', 3), (36, 42 + GIVE[3]))
    point(n3 >= 15, 'frame 3: the rod %.1f px from fist to tip (round 1\'s 3 %.1f, frame 2 %.1f)' % (
        n3, n3old, math.dist(tip_of('N', 'A2', 2), (36, 42))))
    fb = float_box(tip_of('N', 'A2', 3))
    point(max(y for x, y in fb) <= C.FH - 1, 'frame 3: the hanging float ends on row %d, inside her cell' % max(y for x, y in fb))
    c4 = frame('N', 'A2', 4)
    seen, todo = set(), [(x, y) for y in range(C.FH) for x in range(C.FW) if c4[y, x] == 'B'][:1]
    while todo:
        x, y = todo.pop()
        if (x, y) in seen or not (0 <= x < C.FW and 0 <= y < C.FH) or c4[y, x] != 'B':
            continue
        seen.add((x, y))
        todo += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    point(len(seen) == int((c4 == 'B').sum()), 'frame 4: her figure one piece, the fist joined to the arm (%d of %d px)'
          % (len(seen), int((c4 == 'B').sum())))
    t4 = tip_of('N', 'A2', 4)
    point(t4[0] - 37 >= 3, 'frame 4 bent back: the tip %d px behind the butt\'s line' % (t4[0] - 37))
    f5 = [y for x, y, ch in N[5]['top'][-1]]
    f6 = [y for x, y, ch in N[6]['top'][-1]]
    point(min(f6) - min(f5) >= 3, 'the fist moves %d px between 5 and 6' % (min(f6) - min(f5)))
    print('%d points not met' % bad)
    return bad


# ---- the critic's folder ---------------------------------------------------------------------------------------------
FOLDER = 'her_rod_concepts_r1'


def review(out):
    """round 1's critic folder: per facing the sheet of its three options (frames 0-7, a row each) and per option its
    strip, at 1x and 4x, on the plain light ground and on the water's tone (_dark); per option the cast at the game's
    timing (_throw) and the bite and the fight (_flicks) as GIFs at the water's edge (1x and 3x), and the picture of
    its tips (_ends). No file or label names the tool or the action: the brief asks for a cold read first"""
    os.makedirs(out, exist_ok=True)
    for f in 'SN':
        ids = sorted(o for ff, o in ROUND1 if ff == f)
        for tag, water in (('', False), ('_dark', True)):
            rows = [[cell(f, o, k, water) for k in ALL] for o in ids]
            labels = ['facing %s   option %s   frames 0-7' % (f, o) for o in ids]
            for sc in (1, 4):
                row_sheet(rows, labels, sc, f).save(os.path.join(out, 'facing_%s_options%s_%dx.png' % (f, tag, sc)))
                for o, r, t in zip(ids, rows, labels):
                    row_sheet([r], [t], sc, f).save(os.path.join(out, 'facing_%s_%s_strip%s_%dx.png' % (f, o, tag, sc)))
        for o in ids:
            for name, seq in (('throw', CAST_SEQ), ('flicks', BITE_SEQ)):
                ims, durs = play(f, o, seq)
                for sc in (1, 3):
                    save_gif(ims, durs, os.path.join(out, 'facing_%s_%s_%s_%dx.gif' % (f, o, name, sc)), sc)
            tips_sheet(f, o).save(os.path.join(out, 'facing_%s_%s_ends_4x.png' % (f, o)))


def review2(out):
    """round 2's folder (judge/her_rod_concepts_r2): per facing a sheet of round 1's pick (A, for context) over A2, and
    A2's strip, at 1x and 4x, on the light ground and on the water's tone; A2's cast and its bite and fight as GIFs at
    the water's edge; the picture of A2's tips. The same neutral names as round 1's"""
    os.makedirs(out, exist_ok=True)
    for f, o in ROUND2:
        for tag, water in (('', False), ('_dark', True)):
            rows = [[cell(f, x, k, water) for k in ALL] for x in ('A', o)]
            labels = ['facing %s   round 1\'s A, for context   frames 0-7' % f, 'facing %s   A2   frames 0-7' % f]
            for sc in (1, 4):
                row_sheet(rows, labels, sc, f).save(os.path.join(out, 'facing_%s_A_and_A2%s_%dx.png' % (f, tag, sc)))
                row_sheet(rows[1:], labels[1:], sc, f).save(os.path.join(out, 'facing_%s_A2_strip%s_%dx.png' % (f, tag, sc)))
        for name, seq in (('throw', CAST_SEQ), ('flicks', BITE_SEQ)):
            ims, durs = play(f, o, seq)
            for sc in (1, 3):
                save_gif(ims, durs, os.path.join(out, 'facing_%s_A2_%s_%dx.gif' % (f, name, sc)), sc)
        tips_sheet(f, o).save(os.path.join(out, 'facing_%s_A2_ends_4x.png' % f))


def verify(judge):
    """rebuild each round's folder into a scratch folder and compare it byte for byte with <judge>/her_rod_concepts_r<n>
    (brief.txt is written by hand and left out)"""
    import tempfile, filecmp
    bad = 0
    for n, fn in ((1, review), (2, review2)):
        have = os.path.join(judge, 'her_rod_concepts_r%d' % n)
        if not os.path.isdir(have):
            print('r%d: no folder %s' % (n, have))
            bad += 1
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


def notes():
    for (f, oid) in sorted(OPT):
        o = OPT[(f, oid)]
        n = o['note']
        print('FACING %s, OPTION %s' % (f, o['line']))
        print('  the path: ' + n.get('path', ''))
        print('  the tips: ' + ', '.join('%d (%d, %d)' % ((k,) + tip_of(f, oid, k)) for k in ALL))
        print('  where the tip ends: ' + n.get('tip', ''))
        for e in n.get('engine', []):
            print('  the engine: ' + e)
        print()


def draft(out):
    os.makedirs(out, exist_ok=True)
    for f in 'SN':
        ids = sorted(o for ff, o in OPT if ff == f)
        for water in (False, True):
            rows = [[cell(f, o, k, water) for k in ALL] for o in ids]
            for sc in (1, 4):
                row_sheet(rows, [OPT[(f, o)]['line'] for o in ids], sc, f).save(
                    os.path.join(out, 'draft_%s%s_%dx.png' % (f, '_water' if water else '', sc)))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'check':
        sys.exit(1 if check() + check2() else 0)
    elif cmd == 'review':
        review(sys.argv[2])
    elif cmd == 'review2':
        review2(sys.argv[2])
    elif cmd == 'verify':
        sys.exit(1 if verify(sys.argv[2]) else 0)
    elif cmd == 'notes':
        notes()
    elif cmd == 'draft':
        draft(sys.argv[2])
    elif cmd == 'show':
        show(frame(sys.argv[2], sys.argv[3], int(sys.argv[4])))
