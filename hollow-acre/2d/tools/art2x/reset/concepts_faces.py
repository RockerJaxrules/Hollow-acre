#!/usr/bin/env python3
"""concepts_faces.py: concept-first DARK-STROKE options for HER fear faces (P1 B9 faces, restarted concept first).

    python3 -I concepts_faces.py check [judge dir]    her locked face 0 px; every option typed right (13 rows of 15, only
                                                      the three stroke colours and lifted skin), no eye pixel, white,
                                                      glint or blush touched, inside her face and the game's two cuts,
                                                      lint clean, the brows mirrored, one stroke each, never sloping
                                                      down to the nose and never joined, the mouth never in the
                                                      outline's brown, on the chin's row or against the outline; prints
                                                      the DARK PIXELS CHANGED per tier (20 or more from the tier before,
                                                      by region) and how far apart the three options of a tier lie;
                                                      then REBUILDS the critic folder into a scratch folder and compares
                                                      it byte for byte with <judge dir>/her_faces_concepts_r1 (the
                                                      hand-written brief left out). Exit 1 on a problem
    python3 -I concepts_faces.py review <folder>      the critic's folder (below)
    python3 -I concepts_faces.py show <A|B|C> <1-4>   one option's face as letters with a ruler (for typing)

Why: her fear faces PLATEAUED after four pixel rounds (sprite 5.0/5.5, HUD 5.5/5.5 against hidden heads at 8.0) and are
PARKED at round 4 (OWNER_QUEUE decision 25; faces_f.py, unchanged, is the working version). Both critics named the same
cause every round: the hidden heads change an expression with SOLID DARK STROKES of 2-4 px (brows, lid bars, a mouth)
that read at 1x, while ours changed whites, pinks and single pixels under a fringe that sits on the brow line. Pixel
polish does not fix a method, so, as her front and back swings (concepts_fb.py) and her short hairs (concepts_hair.py)
went, the faces restart concept first: THREE options per tier, a blind critic gives a cold read and picks, then pixels.

THE RULE THIS ROUND TESTS: a tier is drawn ONLY with dark strokes, and each tier changes 20 or more dark pixels from the
tier before it (tier 1 from her locked face).
  The three stroke colours, her own letters:
    o  the outline's and the lash's dark (#2e1a01)
    1  the mouth's plum (her skin's deep step)
    2  her skin's shadow
  and 3, her skin's base, only where a stroke needs bare skin: a fringe pixel lifted off the brow line, or her locked
  smile's lip pixel under a new mouth. '.' keeps her locked face.
  What a stroke may be: a BROW (or the fringe's own edge re-cut and lifted as one clump where the fringe covers the brow
  line), the LID BAR (her lash, lengthened or bracketing the eye) and the MOUTH LINE.
  What is left out on purpose: no white is added, moved or covered, no glint, no iris pixel, no blush, no sweat, no
  tears, no pallor. Her eyes are her locked eyes in every option; pixel round 5 adds those back on the picks.

What an option is: an overlay on her locked idle S frame 0 (locked/her_r21_idle_S, read through faces.base), one window
of 13 rows by 15 columns at x17-31, y22-34 (the fringe's lower edge to the chin's row), typed whole by hand. Her face
under it, for typing (frame coordinates):
        x 789012345678901
    y22   BDDDDDCCCA3ABDD    the parting's wedge of skin: (27,22), x25-27 on y23, x22-29 on y24
    y23   DEDDDCCA234ABDD
    y24   DDCCA22344332BC    the fringe over her right eye (screen left) ends here, x17-21
    y25   CCA4DD443DDD32B    the fringe's tips ON THE BROW LINE: x21-22 and x26-28 (and its tuck at x19)
    y26   B3444343333322B    the one skin row between the tips and the lash
    y27   Boooo33333ooooB    the lash: x18-21 and x27-30
    y28   oowgjw333wgjwoB    the eyes: x19-22 and x26-29, rows 28-30; their outer corners (17-18,28) and (30,28)
    y29   33wiiw333wiiw2B
    y30   234jj33333jj32B
    y31   2bb433332333bbB    the nose (25,31)
    y32   o33433p33p33322    her smile: corners (23,32), (26,32)
    y33   Bo33333pp3322oB      and its middle (24,33), (25,33)
    y34   BAoo3343322ooBC    the chin's row over its outline on y35
  The face's axis is x24 (the eyes and the brows mirror at x' = 48 - x); the mouth sits half a pixel right of it
  (x23-26). Her jaw is narrow: 8 px of skin on the chin's row.

THE THREE SETS: each a different idea of how the fear rises (a ladder t1 uneasy, t2 scared, t3 terrified, t4 breaking).
  A  THROUGH THE BROWS. Dark brows drawn on bare skin: at tier 1 the fringe over her right eye lifts one row as a clump
     and its tips come off the brow line, and each brow is one 4 px stroke in the lash's dark whose inner end climbs
     (3+1; then 1+2+1 two rows up; then the whole stroke a row higher with the parting's wedge opened over it), and at
     tier 4 collapses (the outer end falls, the inner end stays up). The mouth stays small and pressed (a 2 px plum line
     with shadow ends; a level 4 px line; the line with a corner dropped in shadow; a small down-turned sob with a soft
     inside). The lash lengthens and brackets the eye from tier 2.
  B  THROUGH THE FRINGE AND THE EYES (the freeze). No brow is drawn apart from the hair: the fringe's own lower edge is
     re-cut as one dark slanted stroke, 5 px from the temple to the parting, and it LIFTS a row a tier with the hair over
     it (on her left, under the parting, the same stroke stands on skin). The eyes are framed from tier 1 (the lash
     lengthened to the eye's width, a bracket down its outer side, at tier 3 its lower outer corner). The mouth SHRINKS:
     2 px of plum, the same, then no dark at all (four shadow px: lips pressed bloodless), and at tier 4 the 2 px of
     plum back over a chin dimple. At tier 4 the edge does not fall as A's and C's brows do: its inner end stays pinned
     on the top row and its outer end drops to the tips' row, a steep slant three rows tall.
  C  THROUGH THE MOUTH, in soft strokes. The brows are set A's strokes in the mouth's PLUM (softer, an auburn's own brow
     colour) and the mouth leads: a level 4 px plum line; its middle lifted (a small down-turned arch); the arch 5 wide
     across the face's axis; an open, down-turned sob (3 px of plum over a 5 px row, plum corners and a shadow inside:
     the critics' own round 4 fix, a pixel narrower so no plum touches the jaw's outline). The lash lengthens and
     brackets the eye from tier 2, as A's.
  All three end tier 4 with a steep slant and a shadow line under each iris. At tier 3 all three reach the same
  top row: her forehead has no row left above it (a third lifted row read as a receding hairline in the drafts).

Measured first (Sun Haven's head icons, portraits/npc_face_icons at native size, 20-30 px heads; STUDY AND MEASURE ONLY,
nothing traced, copied or kept here): how many DARK pixels sit elsewhere on an expressive head than on a calm one.
  calm (Renee, Jordan, Faeyon, Nim, Vitas Varnas): each brow 3-4 px, level, one shadow row between it and the lid; the
    lid bar 4-5 px in one row (8-11 in two on Nim and Faeyon); the mouth 2-4 px in a MID tone, no dark pixel at all.
  frightened, wide-eyed (Mateo): each brow 4-5 px in the dark, slanted, its inner end 2 rows over its outer end; the lid
    bar 8 px in two rows, a 2x2 dark outer corner and 2-5 dark px under the eye: about 17 dark px round each eye against
    5-8 calm; the mouth still 2 px in a mid tone. About 8 brow px on other rows and 18-22 more at the lids: 26-30.
  crying (Solon): brows 10-13 px each in two rows against 4, lid bars 8 against 5: about 21 more; the mouth 4 px, mid.
  crying, eyes shut (Vivi): one 12 px dark bar across both eyes with 6 lash ticks under it, about 23 dark px on the eye
    rows against 8-10 for two open eyes: about 14 more, and up to 4 at the mouth.
  What it says: an expressive head moves 18-30 dark pixels: most at the LID BARS (10-22), then the BROWS (6-15), least
  at the MOUTH (0-4). On her, with no white allowed this round, the lid bar cannot open the eye (it can only lengthen
  and bracket it: 2-6 px), so the brows carry most of each tier's 20, and they only reach 20 when the stroke changes rows.

What the critic's folder holds (review): the twelve options numbered 1-12 in a mixed order for the cold read (her
standing sprite at 1x, the HUD's cut at 3x in the game's own box), then labelled: every option on her standing sprite at
1x and 4x, the HUD cut at 3x, her face at 8x, the same in grey, and one LADDER per set (t0 to t4 in a row at 1x, 4x and
the HUD's 3x). No comparison piece and nothing from any reference library is written; the brief is by hand.
"""
import os, sys, tempfile, filecmp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
import core as C
import faces as FA        # read only: her locked idle S frame 0 as letters (faces.base), her lock, her palette
import faces_f as FF      # read only: the face's anchor and the game's two cuts

PAL = C.PAL['f']
JUDGE = os.path.join(HERE, '..', 'judge')
FOLDER = 'her_faces_concepts_r1'
X0, Y0, W, H = 17, 22, 15, 13          # every option's window: x17-31, y22-34
AXIS = FF.ANC[0]                       # x24: the brows and the eyes mirror at x' = 48 - x
SETS = 'ABC'
TIERS = (1, 2, 3, 4)
TIER_NAME = {0: 'calm', 1: 'uneasy', 2: 'scared', 3: 'terrified', 4: 'breaking'}
SET_NAME = {'A': 'through the brows', 'B': 'through the fringe and the eyes', 'C': 'through the mouth'}
STROKES = set('o12')                   # the outline's and lash's dark, the mouth's plum, her skin's shadow
FRINGE = set('ABCD')                   # her hair's four darker steps: each 100+ luma under her skin's base
HAIR = set('ABCDEF')
EYE = set('wgij')                      # sclera, glint, iris: never touched this round
NEED = 20                              # dark pixels changed from the tier before
GROUND = '#e4dfd6'                     # the plain light ground (concepts_fb.GROUND)
SHEET = (200, 196, 188, 255)
INK = (40, 36, 44, 255)
# the cold sheets' fixed order (numbered 1-12, so the critic reads each option before knowing what it is meant to be)
COLD = [('B', 2), ('A', 4), ('C', 1), ('A', 2), ('C', 3), ('B', 4),
        ('A', 1), ('C', 4), ('B', 1), ('A', 3), ('C', 2), ('B', 3)]

# ---- the concepts: every row typed by hand; '.' keeps her locked face --------------------------------------------
#        x 789012345678901  (x17-31), rows y22-34
CONCEPTS = {
    # ======== A: through the brows (the lash's dark on bare skin; a small pressed mouth)
    ('A', 1): """
...............
.....333.......    | the parting's wedge opened to the axis (x22-24 to skin)
..333o...o.....    | the fringe over her right eye lifted a row (x19-21); each brow's inner px a row up (22,24), (26,24)
..ooo3...3ooo..    | the brows, 3+1: x19-21 and x27-29 on the tips' row; the tips left over go to skin
...............
...............
...............
...............
...............
...............
......3..3.....    | the smile's corners gone
......2112.....    | a pressed mouth: 2 px of plum, its ends in shadow
...............
""",
    ('A', 2): """
...............
.....o33.o.....    | the inner ends two rows over the outer: (22,23), (26,23)
..3oo.....oo...    | 1+2+1: the middle of each brow on y24
..o.33...333o..    | the outer ends stay on the tips' row
...............
.....o...o.....    | the lash lengthened to the eye's width (22,27), (26,27)
...............
.o...........o.    | a bracket down each eye's outer side
.o...........o.    | and its lower outer corner
...............
......3..3.....
......1111.....    | a level 4 px line
...............
""",
    ('A', 3): """
.....o333o.....    | the whole stroke a row higher: the inner ends on y22, the wedge opened over them (x23-25)
...oo333..oo...
..o33.......o..    | the outer ends on y24
..3.33...333...
...............
.....o...o.....
...............
.o...........o.
.o...........o.
...............
......3..3.....
......1111.....    | the line held
.....2.........    | its corner dropped a row in shadow (the other corner lies on the chin's own shadow)
""",
    ('A', 4): """
...............
.....o33.o.....    | the inner ends still up (y23)
..33o.....o....    | one px on y24
..oo33...33oo..    | the outer halves fallen to the tips' row: 2+1+1, a steep slant
...............
.....o...o.....
...............
.o...........o.
.o...........o.
...22.....22...    | a shadow line under each iris: the lower lids pushed up
......3113.....    | a small sob: 2 px of plum under the nose,
......1221.....    | a corner dropped each side, a soft shadow inside
...............
""",
    # ======== B: through the fringe and the eyes (the fringe's edge re-cut as one dark clump that lifts; framed eyes;
    # a mouth that shrinks)
    ('B', 1): """
...............
...............
....oo...oo....    | the edge's inner half a row up
.ooo33...33ooo.    | the fringe's own edge on the tips' row, 5 px from the temple: no hair lifted yet
...............
.....o...o.....    | the lash the eye's width
...............
.o...........o.    | a bracket down each eye's outer side
...............
...............
......3..3.....
.......11......    | 2 px of plum
...............
""",
    ('B', 2): """
...............
....oo33.oo....    | the whole edge a row higher (its inner half on y23, the wedge opened beside it)
.ooo3......ooo.    | its outer half on y24, the hair under it lifted
..3.33...333...
...............
.....o...o.....
...............
.o...........o.
...............
...............
......3..3.....
.......11......    | the mouth as it was
...............
""",
    ('B', 3): """
.....o333o.....    | the inner end on y22, the wedge opened over it
..ooo333..ooo..    | three px on y23
.o333........o.    | the outer end on y24; the hair under the edge lifted (x19-21)
..3.33...333...
...............
.....o...o.....
...............
.o...........o.
.o...........o.    | the frame's lower outer corner
...............
......3..3.....
......2222.....    | no dark left in the mouth: four shadow px, lips pressed bloodless
...............
""",
    ('B', 4): """
.....o333o.....    | the inner end still pinned on y22, the wedge open
....o333..o....    | one px on y23
..oo3......oo..    | two on y24
.o3.33...333.o.    | the outer end fallen to the tips' row: 1+2+1+1, a steep slant three rows tall
...............
.....o...o.....
...............
.o...........o.
.o...........o.
...22.....22...    | a shadow line under each iris
......3..3.....
.......11......    | the mouth back as 2 px of plum, pressed,
.......22......    | over a chin dimple
""",
    # ======== C: through the mouth, in soft strokes (set A's brows in the mouth's plum; the mouth leads)
    ('C', 1): """
...............
.....333.......
..3331...1.....
..1113...3111..    | the brows 3+1 in plum
...............
...............
...............
...............
...............
...............
......3..3.....
......1111.....    | a level 4 px plum line
...............
""",
    ('C', 2): """
...............
.....133.1.....
..311.....11...    | 1+2+1 in plum
..1.33...3331..
...............
.....o...o.....    | the lash the eye's width
...............
.o...........o.    | a bracket down each eye's outer side
...............
...............
......3113.....    | the line's middle lifted a row:
......1331.....    | a small down-turned arch, 4 wide
...............
""",
    ('C', 3): """
.....13331.....    | the stroke a row higher, in plum
...11333..11...
..133.......1..
..3.33...333...
...............
.....o...o.....
...............
.o...........o.
.o...........o.    | the frame's lower outer corner
...............
......1113.....    | the arch wider, 5 px across the face's axis: 3 px under the nose,
.....1.331.....    | a corner dropped each side (6 wide would touch the jaw's outline on her left)
...............
""",
    ('C', 4): """
...............
.....133.1.....
..331.....1....
..1133...3311..    | the collapse, in plum
...............
.....o...o.....
...............
.o...........o.
.o...........o.
...22.....22...    | a shadow line under each iris
......1113.....    | an open, down-turned sob: the same 3 px of plum under the nose,
.....12221.....    | the plum corners a row lower, a shadow inside between them
...............
""",
}


# ---- reading her and an option ----------------------------------------------------------------------------------------
def base():
    """her locked idle S frame 0 as letters (48x64)"""
    return FA.base()


def window(opt):
    """an option's 13 rows of 15 letters (margin notes after '|' dropped)"""
    return C.part(CONCEPTS[opt])


def face(opt):
    """her frame with an option's strokes on it; opt None (or tier 0): her locked face"""
    ch = base()
    if opt and opt[1]:
        C.paste(ch, window(opt), X0, Y0)
    return ch


def typed(opt):
    return {(X0 + i, Y0 + j): c for j, r in enumerate(window(opt)) for i, c in enumerate(r) if c != '.'}


def rgba(ch):
    return C.render(ch, PAL)


def on_ground(a, ground=GROUND):
    out = np.zeros_like(a)
    out[..., :3] = C.hexrgb(ground)
    out[..., 3] = 255
    m = a[..., 3] > 0
    out[m] = a[m]
    return out


def hud(a, k=3):
    """the HUD's cut (fear378.js fearFaceDraw: 19x16 at A[0]-9, A[1]-6) over the box's fill #1a120c, at k screen px a
    pixel, inside the box's 1 px ring #5a3e22, as the page draws it"""
    x, y, w, h = FF.HUD_CUT
    im = Image.new('RGBA', (w, h), (26, 18, 12, 255))
    im.alpha_composite(Image.fromarray(np.ascontiguousarray(a[y:y + h, x:x + w]), 'RGBA'))
    im = im.resize((w * k, h * k), Image.NEAREST)
    out = Image.new('RGBA', (im.width + 2, im.height + 2), (90, 62, 34, 255))
    out.alpha_composite(im, (1, 1))
    return out


# ---- the measures -------------------------------------------------------------------------------------------------------
REGIONS = (('forehead', 22, 27), ('lids', 27, 32), ('mouth', 32, 35))


def dark_changed(a, b):
    """the DARK pixels changed between two faces: every pixel whose letter differs and is, before or after, a stroke
    (o, 1, 2) or one of the fringe's dark steps (a fringe pixel lifted or put back). Returns (total, in the outline's
    dark, the plum or the fringe, in the skin's shadow only, {region: n})"""
    strong = shadow = 0
    reg = {n: 0 for n, _, _ in REGIONS}
    for y, x in zip(*np.nonzero(a != b)):
        p, q = a[y, x], b[y, x]
        if {p, q} & (set('o1') | FRINGE):
            strong += 1
        elif '2' in (p, q):
            shadow += 1
        else:
            continue
        for n, y0, y1 in REGIONS:
            if y0 <= y < y1:
                reg[n] += 1
    return strong + shadow, strong, shadow, reg


def brows(opt):
    """an option's brow strokes: the px it types in o or 1 over the lash (y22-26), left and right of the axis"""
    px = [p for p, c in typed(opt).items() if c in 'o1' and p[1] <= 26]
    return sorted(p for p in px if p[0] < AXIS), sorted(p for p in px if p[0] > AXIS)


def connected(px):
    px = set(px)
    if not px:
        return True
    seen, todo = set(), [next(iter(px))]
    while todo:
        x, y = todo.pop()
        if (x, y) in seen:
            continue
        seen.add((x, y))
        todo += [(x + i, y + j) for j in (-1, 0, 1) for i in (-1, 0, 1) if (x + i, y + j) in px]
    return seen == px


def check_option(opt):
    """the problems of one option, as strings"""
    bad = []
    try:
        rows = window(opt)
    except ValueError as e:
        return [str(e)]
    if len(rows) != H or len(rows[0]) != W:
        return ['window %dx%d, wants %dx%d' % (len(rows[0]), len(rows), W, H)]
    b = base()
    ty = typed(opt)
    used = set(ty.values())
    if used - (STROKES | {'3'}):
        bad.append('letters %s (only o, 1, 2 and lifted skin 3)' % ''.join(sorted(used - (STROKES | {'3'}))))
    hx, hy, hw, hh = FF.HUD_CUT
    sx, sy, sw, sh = FF.SPR_CUT
    for (x, y), c in sorted(ty.items()):
        was = b[y, x]
        if was == c:
            bad.append('%d,%d types %s where her face already has it (type .)' % (x, y, c))
        if was in EYE or was == 'b':
            bad.append('%d,%d changes her %s (eyes, whites, glints and blush stay)' % (x, y, was))
        if c == '3' and was not in HAIR and was != 'p':
            bad.append('%d,%d lifts %s to skin (only a fringe pixel or her smile)' % (x, y, was))
        if was in HAIR and not (18 <= x <= 30 and 22 <= y <= 25):
            bad.append('%d,%d changes her hair outside the fringe over the brows' % (x, y))
        if not (hx + 1 <= x < hx + hw - 1 and hy <= y < hy + hh and sx <= x < sx + sw and sy <= y < sy + sh):
            bad.append('%d,%d outside the game\'s cuts' % (x, y))
        if was == 'o' or (was == '.'):
            bad.append('%d,%d on her outline or off her' % (x, y))
    ch = face(opt)
    pr = C.lint(ch)
    if pr:
        bad.append('lint %s' % pr[:4])
    # ---- the brows: mirrored, each one stroke of 4-5 px in one colour, its inner end never lower than its outer end
    # (never sloping down to the nose: anger), 3+ px of skin between the two inner ends on every row (never joined)
    L, R = brows(opt)
    if sorted((2 * AXIS - x, y) for x, y in L) != R:
        bad.append('brows not mirrored: %s %s' % (L, R))
    for side, nm in ((L, 'left'), (R, 'right')):
        if not 4 <= len(side) <= 5 or not connected(side) or len({ty[p] for p in side}) != 1:
            bad.append('%s brow %s (one stroke of 4-5 px in one colour)' % (nm, side))
            continue
        inner = max(side, key=lambda p: -abs(p[0] - AXIS))
        outer = max(side, key=lambda p: abs(p[0] - AXIS))
        if inner[1] > outer[1]:
            bad.append('%s brow slopes down to the nose (inner %s, outer %s)' % (nm, inner, outer))
    if L and R:
        gap = min(x for x, _ in R) - max(x for x, _ in L) - 1
        between = [ch[y, x] for y in range(22, 27) for x in range(max(x for x, _ in L) + 1, min(x for x, _ in R))
                   if (x, y) in ty and ty[(x, y)] in STROKES]
        if gap < 3 or between:
            bad.append('brows %d px apart, strokes between them %s (a unibrow)' % (gap, between))
    # ---- the lid bar: only her lash's dark (o), only beside or over the eye, never on it
    for (x, y), c in ty.items():
        if 27 <= y <= 30 and c != 'o':
            bad.append('%d,%d a lid stroke in %s' % (x, y, c))
    # ---- the mouth (y32-34): plum and shadow only, never the outline's brown; the plum never on the chin's row and
    # never against the outline or the hair; at most 4 plum px on the row under the nose (a moustache)
    for (x, y), c in ty.items():
        if y >= 32:
            if c == 'o':
                bad.append('%d,%d mouth in the outline\'s brown' % (x, y))
            if c == '1' and (y == 34 or any(ch[y + j, x + i] == 'o' or ch[y + j, x + i] in HAIR
                                            for j in (-1, 0, 1) for i in (-1, 0, 1))):
                bad.append('%d,%d mouth plum on the chin\'s row or against the outline' % (x, y))
    if sum(1 for (x, y), c in ty.items() if y == 32 and c == '1') > 4:
        bad.append('more than 4 plum px on the row under the nose')
    if any(ch[y, x] == 'p' for y in range(31, 35) for x in range(20, 30)):
        bad.append('lip-pink left in the mouth')
    return bad


def ladder(s):
    """a set's faces, tier 0 (her locked face) to 4"""
    return [face(None)] + [face((s, t)) for t in TIERS]


def check(judge=JUDGE):
    bad = 0
    b = base()
    lk = np.array(Image.open(FA.LOCK_IDLE).convert('RGBA'))
    d = int((rgba(b) != lk).any(2).sum())
    print('her idle S frame 0 against locked/her_r21_idle_S: %d px different' % d)
    bad += bool(d)
    if set(CONCEPTS) != {(s, t) for s in SETS for t in TIERS} or sorted(COLD) != sorted(CONCEPTS):
        print('the concepts are not three sets by four tiers, or the cold sheet does not list each once')
        bad += 1
    for opt in sorted(CONCEPTS):
        pr = check_option(opt)
        for p in pr:
            print('%s%d: %s' % (opt + (p,)))
        bad += bool(pr)
        if not pr:
            L, R = brows(opt)
            n = len(typed(opt))
            print('%s%d %-9s typed right (%2d px typed; only o, 1, 2 and lifted skin; her eyes, whites, glints and blush '
                  'untouched; in her face and both cuts; lint clean); brow %s' % (opt[0], opt[1], TIER_NAME[opt[1]], n, L))
    # ---- the dark pixels changed per tier
    print('DARK PIXELS CHANGED from the tier before (tier 1 from her locked face): every pixel whose letter differs and is, '
          'before or after, a stroke (o, 1, 2) or one of the fringe\'s dark steps; %d or more wanted' % NEED)
    print('  set  step    total  = o, 1 or fringe + shadow only   forehead  lids  mouth')
    for s in SETS:
        lad = ladder(s)
        for t in TIERS:
            tot, strong, shadow, reg = dark_changed(lad[t - 1], lad[t])
            ok = tot >= NEED
            print('  %s    t%d>t%d   %3d    = %2d + %2d                      %3d      %3d   %3d   %s' % (
                s, t - 1, t, tot, strong, shadow, reg['forehead'], reg['lids'], reg['mouth'], '' if ok else 'TOO FEW'))
            bad += not ok
    # ---- how far apart the three options of a tier lie (not three near-copies), and the brows' colours
    print('the three options of a tier, pixels that differ (any letter): ', end='')
    for t in TIERS:
        f = {s: face((s, t)) for s in SETS}
        n = {a + c: int((f[a] != f[c]).sum()) for a, c in (('A', 'B'), ('A', 'C'), ('B', 'C'))}
        print('t%d %s' % (t, ' '.join('%s %d' % kv for kv in n.items())), end='; ' if t < 4 else '\n')
        if min(n.values()) < 8:
            print('tier %d: two options under 8 px apart' % t)
            bad += 1
    # ---- nothing light is drawn: over all options the only letters put on her face
    put = sorted({c for opt in CONCEPTS for c in typed(opt).values()})
    lum = lambda c: sum(k * v for k, v in zip((0.299, 0.587, 0.114), C.hexrgb(PAL[c])))
    print('letters typed over every option: %s (luma %s; her skin\'s base %d)' % (
        ' '.join(put), ' '.join('%s %d' % (c, lum(c)) for c in put), lum('3')))
    bad += rebuild(judge)
    print('concepts_faces check:', 'clean' if not bad else '%d problems' % bad)
    return bad


def rebuild(judge=JUDGE):
    """rebuild the critic folder into a scratch folder and compare it byte for byte with judge/her_faces_concepts_r1
    (brief.txt is written by hand and left out)"""
    have = os.path.join(judge, FOLDER)
    with tempfile.TemporaryDirectory() as tmp:
        review(tmp, quiet=True)
        mine = sorted(os.listdir(tmp))
        if not os.path.isdir(have):
            print('rebuilt %d files; no %s to compare with' % (len(mine), have))
            return 0
        theirs = sorted(x for x in os.listdir(have) if x != 'brief.txt')
        diff = [x for x in mine if x not in theirs or not filecmp.cmp(os.path.join(tmp, x), os.path.join(have, x),
                                                                      shallow=False)]
        extra = [x for x in theirs if x not in mine]
        print('%s: %d files rebuilt, %s' % (FOLDER, len(mine), 'all the same byte for byte' if not diff and not extra
                                            else 'DIFFERENT %s, not rebuilt %s' % (diff, extra)))
        return len(diff) + len(extra)


# ---- the critic's folder ------------------------------------------------------------------------------------------------
def sheet(rows, cols, cells, lab_w=64, head=14, pad=6):
    """rows of PIL images under column heads, row labels at the left, on the neutral sheet ground"""
    cw = max(im.width for r in cells for im in r)
    chh = max(im.height for r in cells for im in r)
    out = Image.new('RGBA', (lab_w + len(cols) * (cw + pad) + pad, head + len(rows) * (chh + pad) + pad), SHEET)
    d = ImageDraw.Draw(out)
    for c, n in enumerate(cols):
        d.text((lab_w + pad + c * (cw + pad), 2), n, fill=INK)
    for r, n in enumerate(rows):
        y = head + pad + r * (chh + pad)
        for k, line in enumerate(n.split('\n')):
            d.text((4, y + 2 + 11 * k), line, fill=INK)
        for c, im in enumerate(cells[r]):
            out.alpha_composite(im, (lab_w + pad + c * (cw + pad), y))
    return out


def up(a, k=1):
    im = Image.fromarray(np.ascontiguousarray(a), 'RGBA')
    return im.resize((im.width * k, im.height * k), Image.NEAREST) if k != 1 else im


def tile(ch, kind, grey=False):
    """one face as the critic sees it: 'spr1' and 'spr4' her whole standing sprite on the plain ground at 1x and 4x,
    'hud' the HUD's cut at 3x in its box, 'face' x14-33, y20-36 at 8x"""
    a = rgba(ch)
    if kind == 'hud':
        im = hud(C.grey(a) if grey else a, 3)
        return im
    g = on_ground(a)
    if grey:
        g = C.grey(g)
    if kind == 'face':
        return up(g[20:37, 14:34], 8)
    return up(g, 4 if kind == 'spr4' else 1)


def review(out, quiet=False):
    os.makedirs(out, exist_ok=True)
    calm = face(None)
    faces = {opt: face(opt) for opt in CONCEPTS}
    save = lambda im, name: im.save(os.path.join(out, name))
    # the cold sheets: the twelve in a fixed mixed order, numbered only
    for kind, name in (('spr1', 'cold_sprite_1x.png'), ('hud', 'cold_hud_3x.png')):
        cells = [[tile(faces[o], kind) for o in COLD[r * 6:r * 6 + 6]] for r in range(2)]
        w = cells[0][0].width
        out_im = Image.new('RGBA', (6 + 6 * (w + 6), 2 * (14 + cells[0][0].height + 6) + 6), SHEET)
        d = ImageDraw.Draw(out_im)
        for r in range(2):
            for c in range(6):
                x, y = 6 + c * (w + 6), 6 + r * (14 + cells[0][0].height + 6)
                d.text((x, y), '%d' % (r * 6 + c + 1), fill=INK)
                out_im.alpha_composite(cells[r][c], (x, y + 13))
        save(out_im, name)
    # the labelled sheets: a row per tier; columns her calm face (context), then the three sets
    rows = ['t%d\n%s' % (t, TIER_NAME[t]) for t in TIERS]
    cols = ['calm (t0)'] + ['%s%s' % (s, '') for s in SETS]
    for kind, name, grey, lab in (('spr1', 'sprite_1x.png', False, 64), ('spr4', 'sprite_4x.png', False, 64),
                                  ('hud', 'hud_3x.png', False, 64), ('face', 'face_8x.png', False, 64),
                                  ('spr1', 'sprite_grey_1x.png', True, 64), ('spr4', 'sprite_grey_4x.png', True, 64),
                                  ('hud', 'hud_grey_3x.png', True, 64)):
        cells = [[tile(calm, kind, grey)] + [tile(faces[(s, t)], kind, grey) for s in SETS] for t in TIERS]
        save(sheet(rows, cols, cells, lab_w=lab), name)
    # the ladders: one sheet per set, t0 to t4 in a row, at 1x, at 4x, as the HUD's cut and at 8x
    for s in SETS:
        lad = ladder(s)
        heads = ['t%d %s' % (t, TIER_NAME[t]) for t in range(5)]
        bands = [('1x', 'spr1'), ('4x', 'spr4'), ('HUD 3x', 'hud'), ('face 8x', 'face')]
        cw = C.FW * 4                                      # the widest tile: her frame at 4x
        out_im = Image.new('RGBA', (64 + 5 * (cw + 8) + 8, 14 + 64 + 256 + 50 + 17 * 8 + 5 * 10), SHEET)
        d = ImageDraw.Draw(out_im)
        for c, n in enumerate(heads):
            d.text((64 + 8 + c * (cw + 8), 2), n, fill=INK)
        y = 16
        for lab, kind in bands:
            d.text((4, y + 2), lab, fill=INK)
            hh = 0
            for c, ch in enumerate(lad):
                im = tile(ch, kind)
                out_im.alpha_composite(im, (64 + 8 + c * (cw + 8), y))
                hh = max(hh, im.height)
            y += hh + 10
        save(out_im, 'ladder_%s.png' % s)
    if not quiet:
        print('wrote', out, len(os.listdir(out)), 'files')


def show(s, t):
    ch = face((s, int(t)) if int(t) else None)
    b = base()
    print('     ' + ''.join(str(x // 10) for x in range(12, 37)))
    print('     ' + ''.join(str(x % 10) for x in range(12, 37)))
    for y in range(18, 37):
        print('%2d   %s   %s' % (y, ''.join(ch[y, 12:37]), ''.join(ch[y, x] if ch[y, x] != b[y, x] else '.'
                                                                  for x in range(12, 37))))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        sys.exit(1 if check(sys.argv[2] if len(sys.argv) > 2 else JUDGE) else 0)
    elif cmd == 'review':
        review(sys.argv[2])
    elif cmd == 'show':
        show(sys.argv[2], sys.argv[3])
