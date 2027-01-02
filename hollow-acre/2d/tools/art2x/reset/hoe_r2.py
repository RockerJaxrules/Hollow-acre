#!/usr/bin/env python3
"""hoe_r2.py: HER HOE facing S and N, ROUND 2 of the finished frames, on the hoe's own cell [64, 80] (OWNER_QUEUE 91 and 92:
8 px more on each side of her 48 columns and 16 rows more at the bottom; her frame at x 8, her anchor (24, 60) and her soles'
row 61 where they are; every coordinate below is counted from her 48x64 corner, so x runs -8..55 and y 0..79).

    python3 -I hoe_r2.py check              the round's own measures (see check)
    python3 -I hoe_r2.py port <g> <t>       write the two blocks that carry the round into grids_f.py and tools_f.py
    python3 -I hoe_r2.py carried            0 px: the shared tables against the frames here
    python3 -I hoe_r2.py strip S|N <png> [scale]

Round 1 (tools_f HOE['S'], HOE['N'] on grids_f THRUST_HOE_S and THRUST_HOE_N) is installed as a stand-in. Two blind critics
left six points for this round, and the coordinator ruled the key frames:
  1. a real lift: the tool turns (the rule of one angle is dropped), its top beside her head;
  2. facing S the hit lands INSIDE the square (rows 69 on): the blade at rows 72-75, the haft whole, her bend carrying it;
  3. facing N two hands (no idle sleeve end): her left fist on the haft over her right one, her left arm across her front,
     wholly hidden by her body;
  4. one arm length; 5. a drag of 5 px, her eyes down on the blade in 4-6; 6. the plate wider than deep, the neck turning
     into it.
  Facing N the square lies behind her body (rows 19-50, columns 8-39), so the ruling is: the whole plate straddling the
  square's right edge beside her head (columns 35-43, rows 27-31), the haft under its middle, both fists under it by her
  right shoulder, a 3 px lean of torso, shoulders and head together.
Finishing choices of my own after the key frames: the blade's edge is IN the ground on 5 and 6 (a lip of turned soil covers
its lowest row; no trough, the game repaints the square); facing S frame 4 is the chop coming at the camera (a short haft,
the plate low before her), not a sweep past her side, and the bite sits 3 px further into the square than the key frame
had it (on the marker's corner it read as hitting the edge); facing N on 5 and 6 the haft's near end shows under her fists
(a plate on a short post was a mallet; a long pole held at its middle is a hoe), the clods fly from the plate's far end
(beside her head they read as a bobble on her hair), and on 1 and 7 her right forearm reaches the haft.
THE ROUND LIVES HERE, in its own file, until it passes: nothing is installed from it (the stand-in's locks stay), tools_f.CELL
holds no hoe yet, and the arm parts below are added to grids_f's tables in memory only. On a pass the port is mechanical:
the parts into tools_f (HOE['S'], HOE['N'], CELL['hoe'] = (64, 80)), the arm parts and the two body tables into grids_f,
0 px against frame() here.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import core as C, grids_f as G, sample, tools_f as TF
EX, CW, CH = 8, 64, 80
SQUARE = {'S': (8, 69, 39, 100), 'N': (8, 19, 39, 50)}       # the square a tap tills, in her cell's coordinates (x0, y0, x1, y1)

# ---- the hoe, round 2 drawings (tool letters): the plate WIDER THAN DEEP (9 x 4), the neck turning into it ----
# on the ground seen from the front: the haft in from the upper right, a gooseneck down into the plate's top
PLATE_S = """
.......ooo.
......ohMo.
.....ossoo.
....ossoo..
.oooosbooo.
olllllllmbo
olmmmmmmmbo
olmmmmmmbbo
oeeeeeeeeeo
.ooooooooo."""
# RAISED facing S (2 and 3), the fix pass after round 2's verdict: the plate SQUARE to the haft (hung off a bent neck beside the
# haft's end it was a golf club). A bar 10 long and 3 thick across the haft's end, turned with the haft: the haft meets the
# middle of its near side, its cutting edge (e) is the far side.
# 2: the haft shallow (up and to the left from her fists), so the bar stands steep
BAR_S2 = """
.......ooo.
......oembo
.....oembo.
.....oembo.
....oembo..
...oembo...
..oembo....
..oembo....
.oembo.....
oembo......
.ooo......."""
# 3: the haft steep (over her right shoulder), so the bar lies shallow, its far end up
BAR_S3 = """
.........oo.
........oeeo
......ooemmo
.....oeembbo
...ooemmboo.
..oeembbo...
.oemmboo....
oembbo......
omboo.......
obo.........
.o.........."""
# 4 facing S, the chop coming at the camera: the plate's face, the haft away from its near side to her fists
PLATE_F = """
.ooooooooo.
olllllllmbo
olmmmmmmmbo
olmmmmmmbbo
oeeeeeeeeeo
.ooooooooo."""
# the same on the ground seen from behind (0, 1, 7): mirrored, the haft in from the upper left
PLATE_SM = '\n' + '\n'.join(r[::-1].replace('Mh', 'hM') for r in PLATE_S.strip('\n').split('\n'))

def haft(x0, y0, x1, y1, rows=None):
    """a 2 px haft between two typed end points, 'ohMo' rows (steep) or columns (shallow); rows=[(ya, yb), ...]: only those
    rows of a steep haft's line (the stretches between and beyond her fists)"""
    out = []
    dx, dy = x1 - x0, y1 - y0
    if abs(dy) >= abs(dx):
        n = abs(dy)
        for i in range(n + 1):
            x = x0 + int(np.floor(dx * i / n + .5)); y = y0 + (i if dy > 0 else -i)
            if rows and not any(a <= y <= b for a, b in rows):
                continue
            out += [(x - 1, y, 'o'), (x, y, 'h'), (x + 1, y, 'M'), (x + 2, y, 'o')]
    else:
        n = abs(dx)
        for i in range(n + 1):
            y = y0 + int(np.floor(dy * i / n + .5)); x = x0 + (i if dx > 0 else -i)
            out += [(x, y - 1, 'o'), (x, y, 'h'), (x, y + 1, 'M'), (x, y + 2, 'o')]
    return out

def BUTT(x, y):
    """the outline closing a steep haft's end at row y (under its h at x and its M at x + 1)"""
    return [(x, y, 'o'), (x + 1, y, 'o')]


def NECK(*xy):
    """the iron neck: the haft's first pixels, where it meets the plate, in the plate's shade"""
    return [(x, y, 's') for x, y in xy]


# 4's swoosh facing S: the path the blade has just come down, from the top's place to the plate, in the hoe's own smear tones
# (q faint at its tail, p stronger toward the blade), a pixel wide and unoutlined like the passed swings' smears
SWOOSH_S4 = [(-6, 23, 'q'), (-6, 24, 'q'), (-6, 25, 'q'), (-5, 26, 'q'), (-5, 27, 'q'), (-5, 28, 'p'), (-4, 29, 'p'),
             (-4, 30, 'p'), (-3, 31, 'p'), (-2, 32, 'p'), (-1, 33, 'p')]


SWOOSH_N4 = [(52, 17, 'q'), (52, 18, 'q'), (52, 19, 'q'), (52, 20, 'q'), (51, 21, 'q'), (51, 22, 'p'), (51, 23, 'p'),
             (50, 24, 'p'), (50, 25, 'p'), (49, 26, 'p'), (48, 27, 'p')]


def paint(canvas, px):
    order = {'o': 0}
    for x, y, ch in sorted(px, key=lambda p: order.get(p[2], 1)):
        if 0 <= y < CH and 0 <= x + EX < CW:
            canvas[y, x + EX] = C.hexrgb(TF.PAL[ch]) + (255,)

def part(text, x, y):
    return [(x + i, y + j, ch) for j, r in enumerate(text.strip('\n').split('\n')) for i, ch in enumerate(r) if ch != '.']

# ---- arm parts (her letters), typed at the stance's place ----
ARMS_S = {
    # 3 the top (the fix pass: "the cuff under the fist needs an upper arm behind it"): her RIGHT arm folded at her side, each
    # piece seen: the sleeve from the shoulder down and out to the elbow, the forearm up beside it to the fist at the front of
    # her shoulder; her LEFT arm across her waist: the sleeve down and in to the elbow, the forearm on to the fist, which holds
    # the haft lower down (the haft runs on between the two fists and ends under the lower one)
    'h2top': (7, 37, """
.......ooo..............ooo.
.ooo..oUUTo............oTTRo
o332ooUTTTo............oTTRo
o322oUTTRoo...........oTTRo.
.o21oUTRo.............oTTRo.
.o21oTRRo............oTRRo..
.o21UTRQo............oTRRo..
.o2UTRQo............oTRQo...
..oQRRo.............oTRQo...
...ooo.............oTRQo....
.......oooooooooooooTRQo....
......o33222222222QRQo......
......o3221111111oQQo.......
.......oooooooooooooo......."""),
    # 0, 5, 7: her passed two-handed 'strike' arms with the two fists kept apart by a dark column (the fix pass: one merged
    # shape read as one hand)
    'h2strike': (13, 37, """
..ooo.............ooo..
.oUUTo...........oTTRo.
.oUTTo...........oTTRo.
.oUTRo...........oTRQo.
.oUTRo...........oTRQo.
..oUTRo..........oTRQo.
..oUUUo..........oRRRo.
...oQRo..........oQRo..
...o221o........o211o..
....o221o......o2111o..
.....o221o....o2111o...
......o221o..o2111o....
.......o2221o22211o....
........o333o2211o.....
........o322o2111o.....
.........o32o1111o.....
..........ooooooo......"""),
}
# FACING N, the first pass after round 2's verdict (4-6 read as a mallet at head height; 2-3 an upright T; one-armed; the path
# one column). Raised (2, 3): S's bars mirrored, square to a haft that tilts out to her right. Coming down and in the ground
# (4-6): the plate's back, edge down, no nub above it (PLATE_F), low beside her waist, the haft tilting up and out to it from
# her hip
def _mirror(text):
    return '\n' + '\n'.join(r[::-1] for r in text.strip('\n').split('\n'))


BAR_N2, BAR_N3 = _mirror(BAR_S2), _mirror(BAR_S3)
# the blade IN the ground (5 and 6): its cutting edge is under the soil, so the plate's lowest row and the outline under it
# give way to a lip of turned soil a pixel wider than the plate on each side (c lit, d dark, over the outline as its shade)
LIP = """
occdccdccdcco
.ooooooooooo."""
ARMS_N = {
    # 3 the top from behind: the elbow out past her bob, the forearm up, both fists one over the other on the haft
    'h2nt': (30, 29, """
.......ooo.
......o332o
......o211o
......o332o
......o221o
.ooo..o21o.
oTTRo.o21o.
oTTRRoo21o.
.oTRRQUU2o.
..oTRRQRo..
...ooooo..."""),
    # 0 the rest: her left fist on the haft over her right one (her left arm lies across her front, hidden)
    'h2nf': (32, 42, """
.ooo.
o332o
o322o
.ooo."""),
    # 1, 7: the same over the bent arm's fist
    'h2nf1': (34, 38, """
.ooo.
o332o
o322o
.ooo."""),
    # 1, 7: her right arm bent at her side, the forearm out to the haft (the stand-in's bent arm ended in a fist beside it)
    'h2nm': (30, 37, """
.ooo........
oTTRo.......
oTTRo.......
oTRRQo.oooo.
.oTRQooo332o
.oRRQ222322o
..oQQ111221o
...ooooooooo"""),
    # 5 the bite: her right arm down her side, bent a little, the fist at her waist's side on the haft
    'h2nr5': (30, 37, """
.ooo......
oTTRo.....
oTTRo.....
oTRRQo....
.oTRQo....
.oRRQoo...
..o221oo..
...o2332o.
...oo322o.
.....ooo.."""),
    # every frame: her LEFT elbow past her left side (round 2 hid the arm whole and she read as one-armed; round 1's straight
    # sleeve end read as a stump): the sleeve widens down and out to the elbow's point and its underside turns back in to
    # the forearm, which goes forward to the haft behind her body
    'h2nl': (12, 37, """
...ooo.
..oUUTo
.oUUTTo
oUUTTRo
oUTTRRo
.oQRRRo
..ooQRo
....ooo"""),
}
# (the rest's hanging right arm is the stand-in's own part, grids_f B3A_ARMS_N['hoen_rh']; the parts above join grids_f's
# tables in memory only, under names no other table uses)
# (once the round is carried into grids_f, hoe_r2.py port, they are there already and must be the same)
for _mine, _theirs in ((ARMS_S, G.B3A_ARMS_S), (ARMS_N, G.B3A_ARMS_N)):
    for _n, _v in _mine.items():
        if _n in _theirs and (_theirs[_n][0], _theirs[_n][1], C.part(_theirs[_n][2])) != (_v[0], _v[1], C.part(_v[2])):
            raise SystemExit('hoe_r2: grids_f holds another arm part named ' + _n)
        _theirs.setdefault(_n, _v)
if 'hoen_rh' not in G.B3A_ARMS_N:
    raise SystemExit('hoe_r2: grids_f lacks the stand-in\'s hanging arm hoen_rh')
SG, NG = ('axsgap', 'top'), ('axngap', 'over')
KEY = {
    # ---- facing S: the rest (the plate on the ground by her right foot), the lift up her right side (1 off the ground, 2
    # the tool turned, its plate at her cheek's height), 3 the top (over her right shoulder, both fists under her chin, the
    # plate above her head), 4 the chop coming at the camera (the haft short, the plate low before her, her knees giving,
    # her eyes on it), 5 the bite inside the square, 6 the pull (5 px up the screen, the trough behind the blade), 7 back
    ('S', 0): dict(body=dict(legs='stance', arms=[('h2strike', 'over'), SG]),
                   front=part(PLATE_S, 3, 55) + haft(12, 56, 20, 50)),
    ('S', 1): dict(body=dict(legs='stance', torso=[(0, 6, 0, 1), (5, 10, 0), (10, 12, 0)], arms=[('ready', 'over'), SG], hair='lag'),
                   front=part(PLATE_S, -4, 47) + haft(5, 48, 19, 43)),
    ('S', 2): dict(body=dict(legs='stance', dy=-1, torso=[(0, 6, 0, 1), (5, 10, 0), (10, 12, 0)], arms=[('ready', 'over', -3), SG], hair='lag'),
                   front=part(BAR_S2, -2, 25) + haft(6, 30, 18, 41) + NECK((6, 30), (6, 31), (7, 31), (7, 32)) + [(5, 31, 'o')]),
    ('S', 3): dict(body=dict(legs='stance', dy=-1, torso=[(0, 6, 0, 2), (5, 10, 0, 1), (9, 12, 0)], arms=[('h2top', 'top'), SG], hair='lag'),
                   front=part(BAR_S3, -8, 15) + haft(-1, 21, 14, 44, rows=[(21, 35), (38, 44), (47, 49)]) + BUTT(16, 50)
                         + NECK((-1, 21), (0, 21), (0, 22), (1, 22))),
    ('S', 4): dict(body=dict(legs='crouch1', dy=1, arms=[('ready', 'over', -2), SG], hair='up'),
                   front=part(PLATE_F, 1, 34) + haft(11, 37, 19, 43) + NECK((11, 37), (11, 38), (12, 38), (12, 39)), smear=(SWOOSH_S4, 'top')),
    ('S', 5): dict(body=dict(legs='crouch3', dy=3, torso=[(0, 5, -1, -1), (5, 12, 0)], arms=[('h2strike', 'over', -1)], hair='up',
                             head=(0, 1)),
                   front=part(PLATE_S, 10, 67) + haft(17, 67, 21, 56) + part(LIP, 9, 75) + part(TF._CLS, 5, 70) + part(TF._CL, 22, 69)),
    ('S', 6): dict(body=dict(legs='crouch2', dy=2, torso=[(0, 5, -1, -1), (5, 12, 0)], arms=[('ready', 'over', -1), SG], hair='lag',
                             head=(0, 1)),
                   front=part(PLATE_S, 10, 62) + haft(17, 62, 20, 51) + part(LIP, 9, 70) + part(TF._CLT_W, 1, 66) + part(TF._CLT, 26, 67)),
    ('S', 7): dict(body=dict(legs='crouch1', dy=1, arms=[('h2strike', 'over', -2), SG]),
                   front=part(PLATE_S, 4, 57) + haft(12, 57, 20, 49)),
    # ---- facing N: the rest (the plate on the ground by her right foot, both fists on the haft), 1 the lift, 2 the wind-up
    # (the haft out to her right, the bar steep across its end), 3 the top (the haft tilted out over her right shoulder, the
    # bar across its end above and right of her head), 4 coming down and in, 5 the bite low beside her waist (the plate's
    # back, edge down in the soil, columns 34-42, rows 37-41; the haft tilts up and out to it from her fist at her hip; she
    # crouches and leans 3 px into it), 6 the pull (6 px down the screen, her arm hanging, the fist at her hip), 7 back. The
    # blade's path is an arc: up her right side, over, down and in. Her left elbow shows past her left side in every frame
    ('N', 0): dict(body=dict(legs='stance', arms=[NG, ('h2nl', 'over'), ('hoen_rh', 'over'), ('h2nf', 'over')]),
                   back=part(PLATE_SM, 37, 50) + haft(39, 50, 32, 40)),
    ('N', 1): dict(body=dict(legs='stance', torso=[(0, 6, 0, 1), (5, 10, 0), (10, 12, 0)],
                             arms=[NG, ('h2nl', 'over'), ('h2nm', 'over'), ('h2nf1', 'over')], hair='lag'),
                   back=part(PLATE_SM, 39, 44) + haft(41, 44, 33, 35)),
    ('N', 2): dict(body=dict(legs='stance', torso=[(0, 6, 0, 1), (5, 10, 0), (10, 12, 0)],
                             arms=[NG, ('h2nl', 'over', -1), ('h2nt', 'over', 4)], hair='lag'),
                   back=part(BAR_N2, 44, 19) + haft(46, 25, 38, 33) + NECK((46, 25), (47, 25), (45, 26), (46, 26)) + [(46, 24, 'o')]),
    ('N', 3): dict(body=dict(legs='stance', dy=-1, torso=[(0, 6, 0, 2), (5, 10, 0, 1), (9, 12, 0)],
                             arms=[NG, ('h2nl', 'over', -1), ('h2nt', 'over')]),
                   back=part(BAR_N3, 39, 8) + haft(43, 14, 38, 27) + NECK((43, 14), (44, 14), (43, 15), (44, 15))),
    ('N', 4): dict(body=dict(legs='stance', torso=[(0, 6, -1), (6, 10, -1), (10, 12, 0)],
                             arms=[NG, ('h2nl', 'over'), ('h2nt', 'over', 8)], hair='lag'),
                   back=part(PLATE_F, 37, 29) + haft(41, 34, 37, 38) + NECK((41, 34), (42, 34)), smear=(SWOOSH_N4, 'back')),
    ('N', 5): dict(body=dict(legs='crouch3', dy=3, torso=[(0, 6, -3, -1), (6, 8, -2), (8, 10, -1), (10, 12, 0)],
                             arms=[('axngap', 'over', 1), ('h2nl', 'over'), ('h2nr5', 'over')], hair='up', head=(0, 1)),
                   back=part(PLATE_F, 33, 36) + haft(38, 41, 34, 47) + part(LIP, 32, 40) + part(TF._CLS, 44, 33) + part(TF._CL, 45, 38)),
    ('N', 6): dict(body=dict(legs='crouch2', dy=2, torso=[(0, 6, -3, -1), (6, 8, -2), (8, 10, -1), (10, 12, 0)],
                             arms=[('axngap', 'over', 1), ('h2nl', 'over'), ('hoen_rh', 'over')], hair='lag', head=(0, 1)),
                   back=part(PLATE_F, 33, 42) + haft(37, 48, 32, 51) + [(38, 48, 'o'), (38, 49, 'o')] + part(LIP, 32, 46) + part(TF._CLT, 46, 31) + part(TF._CLT_W, 48, 39)),
    ('N', 7): dict(body=dict(legs='crouch1', dy=1, arms=[NG, ('h2nl', 'over'), ('h2nm', 'over'), ('h2nf1', 'over')]),
                   back=part(PLATE_SM, 39, 47) + haft(41, 47, 35, 40)),
}



def frame(f, k):
    """frame k facing f in the hoe's cell: 80 rows x 64 columns RGBA, composed in the game's order (the back part, her
    body, the front part)"""
    sp = KEY[(f, k)]
    sm, z = sp.get('smear', ([], None))
    out = np.zeros((CH, CW, 4), np.uint8)
    paint(out, sm if z == 'back' else [])
    paint(out, sp.get('back', []))
    b = C.render(C.compose(sample.b3a_frame('f', f, sp['body'])), C.PAL['f'])
    o = b[..., 3] > 0
    out[:64, EX:EX + 48][o] = b[o]
    paint(out, sp.get('front', []))
    paint(out, sm if z == 'top' else [])
    return out


def tool_px(f, k):
    """the frame's tool part and its smear (the smear's letters never lie on the part's)"""
    sp = KEY[(f, k)]
    return sp.get('back', []) + sp.get('front', []) + sp.get('smear', ([], None))[0]


def grid(f, k):
    """{(x, y): letter} of frame k's tool as painted (the outline first, then the fills in the order typed)"""
    g = {}
    for x, y, ch in sorted(tool_px(f, k), key=lambda p: 0 if p[2] == 'o' else 1):
        g[(x, y)] = ch
    return g


def plate(f, k):
    """the blade's box in frame k: (x0, y0, x1, y1) of its steel letters l, m, b, e as painted (her cell's coordinates)"""
    p = [xy for xy, ch in grid(f, k).items() if ch in 'lmbe']
    return min(x for x, _ in p), min(y for _, y in p), max(x for x, _ in p), max(y for _, y in p)


def tip(f, k):
    """the blade's middle (what the game's hit effect starts from)"""
    x0, y0, x1, y1 = plate(f, k)
    return (x0 + x1) // 2, y1


def strip(f, sc=5):
    out = Image.new('RGB', (8 * (CW * sc + 4), CH * sc), (150, 146, 140))
    x0, y0, x1, y1 = SQUARE[f]
    for k in range(8):
        g = np.zeros((CH, CW, 3), np.uint8)
        g[:] = (228, 223, 214)
        g[y0:min(y1 + 1, CH), EX + x0:EX + x1 + 1] = (206, 196, 180)
        a = frame(f, k)
        o = a[..., 3] > 0
        g[o] = a[o][:, :3]
        out.paste(Image.fromarray(g, 'RGB').resize((CW * sc, CH * sc), Image.NEAREST), (k * (CW * sc + 4), 0))
    return out


def check():
    """the round's measures, on the frames as drawn:
    - every tool pixel lies in the cell, in the tool's palette; every steel or wood pixel has the outline or another tool
      pixel or her body on each side (the soil's free letters need none);
    - facing S the bite's blade lies inside the square, whole; facing N it straddles the square's right edge as ruled;
    - the plate is wider than deep in every frame; the drag from 5 to 6 is 4-6 px toward her; the top's blade is at her
      head's height or above; her body frame is her own 48x64 (nothing of her leaves it)"""
    bad = []
    free = set('o') | set(TF.FREE_LETTERS) | set('pq')
    for (f, k), sp in sorted(KEY.items()):
        g = grid(f, k)
        for (x, y), ch in g.items():
            if ch not in TF.PAL:
                bad.append('%s%d letter %r not in the tool palette' % (f, k, ch))
            if not (-EX <= x < 48 + EX and 0 <= y < CH):
                bad.append('%s%d a tool pixel outside the cell at %s' % (f, k, (x, y)))
        body = C.compose(sample.b3a_frame('f', f, sp['body']))
        her = lambda x, y: 0 <= x < 48 and 0 <= y < 64 and body[y, x] != '.'
        solid = lambda x, y: (x, y) in g or her(x, y)
        behind = set((x, y) for x, y, _ in sp.get('back', []) if her(x, y))       # (a back part's pixels under her body)
        open_px = [(x, y) for (x, y), ch in g.items() if ch not in free and (x, y) not in behind
                   and not all(solid(x + dx, y + dy) for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)))]
        if open_px:
            bad.append('%s%d open tool pixels %s' % (f, k, sorted(open_px)[:8]))
        x0, y0, x1, y1 = plate(f, k)
        if k != 2 and not (x1 - x0 + 1) > (y1 - y0 + 1):      # (2's bar stands steep: 10 long, 3 thick)
            bad.append('%s%d the plate is not wider than deep: %s' % (f, k, (x0, y0, x1, y1)))
    sx0, sy0, sx1, sy1 = SQUARE['S']
    x0, y0, x1, y1 = plate('S', 5)
    if not (sx0 <= x0 and x1 <= sx1 and sy0 <= y0 and y1 < CH):
        bad.append('S5 the blade is not whole inside the square: %s' % ((x0, y0, x1, y1),))
    sx0, sy0, sx1, sy1 = SQUARE['N']
    x0, y0, x1, y1 = plate('N', 5)
    if not (x0 <= sx1 < x1 and sy0 <= y0 and y1 <= sy1 and (x0, x1) == (34, 42) and (y0, y1) == (37, 39)):
        bad.append('N5 the blade is not where the verdict put it: %s' % ((x0, y0, x1, y1),))
    for f, sgn in (('S', -1), ('N', 1)):
        d = (plate(f, 6)[1] - plate(f, 5)[1]) * sgn
        if not 4 <= d <= 6 or plate(f, 6)[0] != plate(f, 5)[0]:
            bad.append('%s the drag from 5 to 6 is %d px toward her, columns %d to %d' % (f, d, plate(f, 5)[0], plate(f, 6)[0]))
        if plate(f, 3)[3] > 24:
            bad.append('%s3 the top\'s blade is below her head\'s top: %s' % (f, plate(f, 3),))
    print('hoe round 2: 16 frames, %d faults' % len(bad))
    for b in bad:
        print('  ' + b)
    return len(bad)


def _text(px):
    """a pixel list as a box of letter rows: ((x0, y0), rows) painted as paint() paints (the outline first)"""
    g = {}
    for x, y, ch in sorted(px, key=lambda p: 0 if p[2] == 'o' else 1):
        g[(x, y)] = ch
    x0, y0 = min(x for x, _ in g), min(y for _, y in g)
    x1, y1 = max(x for x, _ in g), max(y for _, y in g)
    return (x0, y0), [''.join(g.get((x, y), '.') for x in range(x0, x1 + 1)) for y in range(y0, y1 + 1)]


def entry(f, k):
    """frame k's tool as tools_f types one: origin, back, front, tip, smear (sheet.tool_entry's data)"""
    sp = KEY[(f, k)]
    z = 'back' if sp.get('back') else 'front'
    origin, rows = _text(sp[z])
    sm = None
    if sp.get('smear'):
        (sx, sy), srows = _text(sp['smear'][0])
        sm = (sx, sy, srows, sp['smear'][1])
    return dict(origin=origin, z=z, rows=rows, tip=tip(f, k), smear=sm)


def port():
    """the round as the two blocks that carry it into the shared tables: (grids_f's text, tools_f's text). The body tables
    and arm parts as typed here; each tool frame as one box of letter rows at its origin, counted from her 48x64 corner"""
    q = '"' * 3
    g = ['', '', '# ---- P1 B4 her HOE facing S and N, ROUND 2 (typed in hoe_r2.py, which holds the drawing and its reasons; carried here',
         '# by `hoe_r2.py port`, 0 px from hoe_r2.frame): facing S passed with both critics after one fix pass; facing N is the',
         '# first pass after the same verdict, a stand-in. The hoe swings in its own cell of 64x80 (tools_f.CELL)']
    for name, tab, mine in (('B3A_ARMS_S', G.B3A_ARMS_S, ARMS_S), ('B3A_ARMS_N', G.B3A_ARMS_N, ARMS_N)):
        for n, (x, y, text) in mine.items():
            g.append('%s[%r] = (%d, %d, %s\n%s%s)' % (name, n, x, y, q, text.strip('\n'), q))
    for f in 'SN':
        g.append('THRUST_HOE_%s_R1, THRUST_HOE_%s = THRUST_HOE_%s, [' % (f, f, f) if False else 'THRUST_HOE_%s = [' % f)
        for k in range(8):
            g.append('    %r,' % (KEY[(f, k)]['body'],))
        g.append(']')
    t = ['', '', '# ---- P1 B4 her HOE facing S and N, ROUND 2, in the hoe\'s own cell (typed in hoe_r2.py, carried here by `hoe_r2.py port`,',
         '# 0 px from hoe_r2.frame; round 1, the stand-in, stays above). Each frame is one box of letter rows at its origin, counted',
         '# from her 48x64 corner (x -8..55, y 0..79); facing S a front part, facing N a back part; 4\'s swoosh is its smear',
         "CELL['hoe'] = (%d, %d)" % (CW, CH)]
    for f in 'SN':
        t.append("HOE[%r] = [" % f)
        for k in range(8):
            e = entry(f, k)
            body = q + '\n' + '\n'.join(e['rows']) + q
            sm = 'None'
            if e['smear']:
                sm = '(%d, %d, %s\n%s%s, %r)' % (e['smear'][0], e['smear'][1], q, '\n'.join(e['smear'][2]), q, e['smear'][3])
            t.append('    dict(origin=%r, back=%s, front=%s, tip=%r, smear=%s),' % (
                e['origin'], body if e['z'] == 'back' else 'None', body if e['z'] == 'front' else 'None', e['tip'], sm))
        t.append(']')
    return '\n'.join(g) + '\n', '\n'.join(t) + '\n'


def carried():
    """0 px: the shared tables' composition (sample.thrust_tool_rgba) against frame() here, all 16 frames"""
    n = 0
    for f in 'SN':
        for k in range(8):
            a = sample.thrust_tool_rgba('f', f, k, 'hoe')
            b = frame(f, k)
            d = int((a != b).any(axis=2).sum()) if a.shape == b.shape else a.shape[0] * a.shape[1]
            e = sample.tool_parts('f', 'hoe', f, k)
            if d or tuple(e['tip']) != tuple(tip(f, k)):
                print('  %s%d: %d px from the shared tables, tip %s / %s' % (f, k, d, tuple(e['tip']), tip(f, k)))
                n += 1
    print('hoe round 2 against the shared tables: %d of 16 frames differ' % n)
    return n


if __name__ == '__main__':
    if sys.argv[1] == 'port':
        g, t = port()
        open(sys.argv[2], 'w').write(g)
        open(sys.argv[3], 'w').write(t)
    elif sys.argv[1] == 'carried':
        sys.exit(1 if carried() else 0)
    elif sys.argv[1] == 'check':
        sys.exit(1 if check() else 0)
    elif sys.argv[1] == 'strip':
        strip(sys.argv[2], int(sys.argv[4]) if len(sys.argv) > 4 else 5).save(sys.argv[3])
        print(sys.argv[3])
