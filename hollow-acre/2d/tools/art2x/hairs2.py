"""P1 step 5: the character maker's hairstyles in style 2 (src/custom.js LOOK_OPTS.style; wardrobe378.js makes each the layer
pl_hair_<id>), drawn on the style-2 heads with round 1's lock machinery (style2x.HC, hmass; hair2x's locks, tips and strokes).
Each style is a function of a frame (style2x draws it on that frame's head; hair2v.py renders it once per body, facing and pitch
and pastes it on every frame). Coordinates are the head's design space: front and back the face's middle at x 48, side on W's
(the face to the left, E mirrors it), the crown at y 36, the brows at about 49, the eyes 52-55, the jaw corner about 66.

The rules (STANDARD 6, LESSONS hair): each style its own silhouette at 1x in every facing, with its own back; the forehead shows
above the brows (a fringe ends 2-3 px over them, its lower edge uneven: no bowl cuts); side locks end behind the jaw corner;
clipped or shaved hair is short dark hair in uneven vertical runs, never skin; the shine is one broad band on the crown's upper
left (its own key); nothing stamped: each style draws its own lock shapes."""
import math
import numpy as np
import style2x as S
import hair2x as HX
from player2x import H, W, PX, PY, Part, poly_mask, n_dome

MAT = 's2_hairm'   # (the sample's colour; hair2v.py draws the layers in the hair slot's key set (b))
HC, hmass, band_of, hole_front, hole_side = S.HC, S.hmass, S.band_of, S.hole_front, S.hole_side
BATCHES = {'b1': ['buzz', 'crop', 'short', 'sidepart', 'slick', 'bangs', 'pixie', 'spiky', 'shaggy', 'mohawk'],
           'b2': ['swoop', 'curly', 'afro', 'wavy', 'bob', 'lob', 'mullet', 'topknot'],
           'b3': ['long', 'curlylong', 'halfup', 'ponytail', 'pigtails', 'bun', 'spacebuns', 'braids']}
HAT_FIT = {}   # style -> the note for the hats phase
SWING = {'lob': 62, 'mullet': 62, 'wavy': 60}   # long styles: the head's row below which the ends hang free and trail the head a
# frame (hair2v.ends_of: on turns, the walk and run, the swings; up to 2 px)

# the hairlines, front (the face under the line), side on (in front of and under it) and from behind (the nape)
HL_S = [(29, 56), (31.6, 55.0), (32.4, 50.4), (34.2, 46.6), (37.0, 44.6), (40.6, 44.0), (44, 43.6), (48, 43.6), (52, 43.8), (55.6, 44.4),
        (58.8, 45.6), (61.2, 48.0), (63.2, 51.2), (64.4, 55.0), (67, 56)]
HL_W = [(32.6, 45.6), (36.2, 45.0), (39.6, 44.6), (42.8, 45.4), (45.2, 47.6), (46.6, 51.6), (47.2, 55.6), (49.0, 55.8), (50.2, 52.8),
        (53.0, 51.6), (56.6, 51.8), (58.4, 54.0), (59.4, 58.0), (61.0, 60.8), (63.8, 62.0), (67, 62.4)]
NAPE = [(28, 58), (31, 62.4), (35, 65.6), (40, 67.6), (44, 68.4), (48, 68.8), (52, 68.4), (56, 67.6), (61, 65.6), (65, 62.4), (68, 58)]

def lockmass(c, m, origin, dtheta, swirl, keep, seed, **k):
    return hmass(c, m, origin, dtheta, swirl, keep, MAT, seed, **k)

def strokes(c, mask, seed=5, every=3.0, ln=(4, 6)):
    """short clipped hair: strokes a step darker at uneven spacing, length and phase per column (an even grid reads as a grille),
    each 4+ px so it survives the cluster clean-up; locked to the head in both directions (hair2x's ran on the screen's columns)"""
    rng = np.random.RandomState(seed + 17)
    on = rng.rand(W + 40) < 1.0 / max(1.5, every - 0.6); ph = rng.randint(0, 9, W + 40); L = rng.randint(ln[0], ln[1] + 1, W + 40); G = rng.randint(3, 7, W + 40)
    hx = (W - PX) - c.ox if c.mir else PX - c.ox   # (the head's own columns: E mirrors W's)
    lx = np.clip(np.floor(hx).astype(int) + 20, 0, W + 39); ly = np.floor(PY - c.hy).astype(int)
    st = on[lx] & (((ly + ph[lx]) % (L[lx] + G[lx])) < L[lx])
    return np.where(mask & st, -1, 0)

def stubble(c, m, seed, every=3.0, base=-1, z=50.6):
    """clipped or shaved hair: short dark hair, a step darker, in uneven vertical runs (LESSONS: never skin, never a grille)"""
    if m.sum() < 4: return
    pat = np.where(m, base, 0) + strokes(c, m, seed=seed, every=every)
    glob = c.nell(48 if not c.side else 51, 48, 20, 22, 0.8)
    p = Part('hair', m, MAT, n_dome(m, R=1.6, f=0.5) + glob, z, contour=1, mincl=4, pattern=pat, bias=0.1)
    p.nocontour = ('hair',); c.parts.append(p)

def done(F, c): F.parts += c.parts

def jag(pts, amp=0.8, seed=1):
    """an uneven edge: every other point nudged up or down (a fringe's lower edge, LESSONS 1b r2b: no level bowl rim)"""
    rng = np.random.RandomState(seed)
    return [(x, y + (amp * (0.5 + 0.5 * rng.rand()) * (1 if i % 2 else -1) if 0 < i < len(pts) - 1 else 0)) for i, (x, y) in enumerate(pts)]

# ---------------------------------------------------------------- 1 Buzzed: no volume, the skull's own outline, a level hairline
def buzz(F):
    c = HC(F)
    if c.fac == 'S':
        m = c.shell(1.3, 0.9) & ~hole_front(c, [(29, 54), (31.4, 53.4), (32.4, 49.6), (34.0, 46.4), (36.8, 44.6), (40.4, 44.0), (44, 43.8), (48, 43.8),
                                                (52, 43.8), (55.6, 44.0), (59.0, 44.8), (61.6, 47.2), (63.4, 50.4), (64.6, 53.4), (67, 54)])
    elif c.fac == 'N':
        m = c.shell(1.3, 0.9) & ~hole_front(c, [(28, 56), (31, 60.4), (35, 63.4), (40, 65.4), (44, 66.2), (48, 66.6), (52, 66.2), (56, 65.4), (61, 63.4),
                                                (65, 60.4), (68, 56)])
    else:
        m = c.shell(1.3, 0.9) & ~hole_side(c, [(33.0, 45.4), (36.4, 44.6), (39.8, 44.4), (42.8, 45.0), (45.0, 47.0), (46.2, 50.6), (46.8, 54.0), (48.6, 54.2),
                                               (49.8, 51.6), (53.0, 50.6), (56.8, 50.8), (58.6, 53.0), (59.6, 56.6), (61.4, 59.4), (64.0, 60.4), (67, 60.6)])
    stubble(c, m, seed=3, every=2.6, base=0)
    done(F, c)

# ---------------------------------------------------------------- 2 Short & neat: close on the skull, a short textured top, clipped sides
def crop(F):
    c = HC(F)
    if c.fac == 'S':
        m = c.shell(2.4, 0.9) & ~hole_front(c, [(29, 54), (31.4, 53.2), (32.4, 49.4), (34.2, 46.0), (37.2, 44.0), (40.6, 43.6), (43.4, 42.8), (46.4, 43.6),
                                                (49.4, 42.8), (52.4, 43.6), (55.4, 43.4), (58.6, 44.6), (61.4, 47.0), (63.4, 50.2), (64.6, 53.2), (67, 54)])
        top = m & c.above(47.0)
        lockmass(c, top, (48, 26), 22, 0.15, c.above(40), 21, taper=1.4, tjit=1.0, R=2.6)
        stubble(c, m & ~top, seed=4, base=0)
    elif c.fac == 'N':
        m = c.shell(2.4, 0.9) & ~hole_front(c, [(28, 56), (31, 60.4), (35, 63.6), (40, 65.6), (44, 66.6), (48, 67.0), (52, 66.6), (56, 65.6), (61, 63.6),
                                                (65, 60.4), (68, 56)])
        top = m & c.above(52.0)
        lockmass(c, top, (48, 30), 24, 0.1, c.above(46), 22, taper=1.2, tjit=0.8, R=2.6)
        stubble(c, m & ~top, seed=5, base=0)
    else:
        m = c.shell(2.4, 0.9) & ~hole_side(c, [(32.8, 45.0), (35.8, 44.0), (38.8, 44.4), (41.8, 44.0), (44.4, 45.6), (45.8, 49.6), (46.6, 53.6), (48.4, 53.8),
                                               (49.6, 51.2), (53.0, 50.2), (56.8, 50.4), (58.6, 52.8), (59.6, 56.4), (61.4, 59.2), (64.0, 60.2), (67, 60.4)])
        top = m & (c.above(46.5) | c.poly([(30, 30), (46, 30), (46, 46), (30, 46)]))
        lockmass(c, top, (58, 30), 22, -0.2, c.above(38), 23, taper=1.4, tjit=1.0, R=2.6)
        stubble(c, m & ~top, seed=6, base=0)
    done(F, c)

# ---------------------------------------------------------------- 3 Swept: round 1's (the fullest short cut; the fringe juts past the brow)
def short(F): S.hair_swept(F)

# ---------------------------------------------------------------- 4 Side part: a hard part on the wearer's left, the top combed over into a
# lift above the right brow; flat clipped sides
def sidepart(F):
    c = HC(F)
    if c.fac == 'S':
        m = (c.shell(2.8, 0.9) | (c.ell(40.6, 41.6, 8.2, 4.6) & c.below(36))) & ~hole_front(c, [(29, 54), (31.4, 53.2), (32.4, 49.0), (34.0, 45.8),
                       (36.4, 44.2), (40.0, 44.6), (44, 44.0), (48, 43.6), (52, 43.6), (55.6, 43.2), (56.6, 42.6), (58.8, 44.4), (61.4, 47.2), (63.4, 50.4),
                       (64.6, 53.2), (67, 54)])
        part = c.poly([(56.0, 43.4), (57.0, 43.4), (55.4, 35.6), (54.4, 35.6)]) & c.skull
        top = m & ~part & c.above(48.0)
        big, small = top & (PX < c.X(55.4)), top & (PX >= c.X(55.4))
        lockmass(c, big, (61, 28), 18, 0.5, c.above(41), 31, taper=1.6, tjit=1.2)
        lockmass(c, small, (54, 30), 22, -0.3, c.above(43), 32, taper=1.2, tjit=0.8, R=2.4)
        stubble(c, m & ~part & ~top, seed=7, base=0)
    elif c.fac == 'N':
        m = c.shell(2.8, 0.9) & ~hole_front(c, [(28, 56), (31, 60.4), (35, 63.6), (40, 65.6), (44, 66.6), (48, 67.0), (52, 66.6), (56, 65.6), (61, 63.6),
                                                (65, 60.4), (68, 56)])
        top = m & c.above(53.0)
        lockmass(c, top, (42, 30), 20, 0.3, c.above(47), 33, taper=1.4, tjit=1.0)
        stubble(c, m & ~top, seed=8, base=0)
    else:
        m = (c.shell(2.8, 0.9) | c.ell(38.8, 41.2, 3.8, 2.8)) & ~hole_side(c, [(32.2, 44.6), (35.4, 44.0), (38.6, 44.6), (41.8, 44.0), (44.4, 45.6),
                       (45.8, 49.6), (46.6, 53.6), (48.4, 53.8), (49.6, 51.2), (53.0, 50.2), (56.8, 50.4), (58.6, 52.8), (59.6, 56.4), (61.4, 59.2), (64.0, 60.2), (67, 60.4)])
        top = m & (c.above(47.0) | c.poly([(28, 30), (46, 30), (46, 47), (28, 47)]))
        lockmass(c, top, (60, 32), 19, -0.3, c.above(39), 34, taper=1.6, tjit=1.2)
        stubble(c, m & ~top, seed=9, base=0)
    done(F, c)

# ---------------------------------------------------------------- 5 Slicked back: smooth and glossy, combed straight back from a high
# hairline, no fringe; long parallel locks converging behind
def slick(F):
    c = HC(F)
    if c.fac == 'S':
        m = c.shell(2.6, 1.4) & ~hole_front(c, [(29, 55), (31.6, 54.2), (32.6, 50.0), (34.6, 46.2), (37.6, 43.6), (41.4, 42.4), (45, 42.0), (48, 42.0),
                                                (51, 42.0), (54.6, 42.4), (58.4, 43.6), (61.4, 46.2), (63.4, 50.0), (64.4, 54.2), (67, 55)])
        lockmass(c, m, (48, 88), 15, 0.0, c.above(99), 41, taper=0.0, tjit=0.0, R=3.6)
    elif c.fac == 'N':
        m = c.shell(2.6, 1.4) & ~hole_front(c, [(28, 57), (31, 61.4), (35, 64.6), (40, 66.6), (44, 67.4), (48, 67.8), (52, 67.4), (56, 66.6), (61, 64.6),
                                                (65, 61.4), (68, 57)])
        lockmass(c, m, (48, 0), 7.0, 0.0, c.above(99), 42, taper=0.0, tjit=0.0, R=3.6)   # (combed straight back, the locks run down to
        # the nape: fanned up from it they read as a walnut)
    else:
        m = c.shell(2.6, 1.4) & ~hole_side(c, [(33.4, 43.8), (36.6, 43.0), (40.0, 42.8), (43.0, 43.6), (45.2, 45.8), (46.4, 49.6), (47.0, 53.4), (48.8, 53.6),
                                               (50.0, 51.0), (53.4, 50.2), (57.0, 50.6), (58.8, 53.2), (59.8, 56.8), (61.6, 59.8), (64.2, 61.0), (67, 61.4)])
        lockmass(c, m, (14, 60), 11, 0.0, c.above(99), 43, taper=0.0, tjit=0.0, R=3.6)
    done(F, c)

# ---------------------------------------------------------------- 6 Fringe: a full fringe ending 2-3 px over the brows, its edge uneven,
# the sides over the ears to the cheek, ending behind the jaw corner, the back to the nape
def bangs(F):
    c = HC(F)
    if c.fac == 'S':
        side = c.poly([(30.2, 50), (29.2, 56), (29.8, 61.0), (31.8, 62.6), (34.0, 60.0), (34.6, 50)]) | c.poly([(65.8, 50), (66.8, 56), (66.2, 61.0),
                      (64.2, 62.6), (62.0, 60.0), (61.4, 50)])
        m = (c.shell(3.2, 2.4) | side) & ~hole_front(c, [(31.6, 63)] + jag([(33.6, 56.0), (34.2, 50.8), (35.6, 48.0), (38.2, 47.4), (41.2, 46.8),
                       (44.2, 45.8), (47.0, 44.8), (48.8, 44.6), (51.2, 45.4), (54.0, 46.4), (57.0, 47.0), (59.8, 47.4), (61.4, 48.2), (62.4, 51.0),
                       (62.8, 56.0)], 0.6, 61) + [(64.4, 63)])   # (the fringe parted a little at the middle and longer toward the temples,
        # its edge uneven: level across with the sides to the cheek it read as a bowl cut)
        lockmass(c, m, (48, 18), 14, 0.0, c.above(41), 61, taper=2.0, tjit=1.4, R=2.8)
    elif c.fac == 'N':
        m = c.shell(3.2, 2.4) | c.poly([(30.0, 52), (66.0, 52), (66.6, 60), (65.2, 65.4), (60.0, 67.6), (48, 68.4), (36.0, 67.6), (30.8, 65.4), (29.4, 60)])
        lockmass(c, m, (48, 4), 6.0, 0.0, c.above(62), 62, taper=1.8, tjit=1.2, R=2.8)
    else:
        m = (c.shell(3.2, 2.4) | c.poly([(48, 44), (64, 40), (68.4, 50), (68.6, 58), (67.0, 63.4), (63.6, 66.4), (58.0, 66.8), (55.0, 64.0)])) & \
            ~hole_side(c, jag([(32.4, 46.8), (35.4, 47.2), (38.4, 46.6), (41.4, 47.2), (43.6, 49.4)], 0.5, 63) + [(45.0, 52.8), (47.2, 56.6), (50.8, 59.6),
                       (54.0, 61.2), (56.2, 63.0), (57.4, 66.0), (58.0, 128)])
        lockmass(c, m, (60, 10), 10, -0.1, c.above(42), 63, taper=1.8, tjit=1.2, R=2.8)
    done(F, c)

# ---------------------------------------------------------------- 7 Pixie: tight short sides and nape (the ears clear), a longer top swept
# into a side fringe over one temple, wisps at the nape
def pixie(F):
    c = HC(F)
    if c.fac == 'S':
        m = (c.shell(3.0, 1.0) | (c.ell(40.0, 43.0, 9.6, 4.2) & c.below(38))) & ~hole_front(c, [(29, 54), (31.4, 53.2), (32.2, 49.2), (33.0, 47.6),
                       (35.6, 47.4), (38.6, 46.4), (41.6, 46.8), (44.4, 45.6), (47.0, 44.6), (50.0, 44.0), (53.4, 43.8), (56.8, 44.4), (59.6, 45.8),
                       (61.8, 48.4), (63.4, 51.0), (64.6, 53.4), (67, 54)])
        top = m & (c.above(46.0) | (c.ell(40.0, 43.0, 9.6, 4.2) & c.below(38)))
        lockmass(c, top, (60, 26), 17, 0.55, c.above(38), 71, taper=2.0, tjit=1.4)
        stubble(c, m & ~top, seed=10, base=0)
    elif c.fac == 'N':
        m = c.shell(3.0, 1.0) & ~hole_front(c, [(28, 56)] + jag([(31, 60.6), (35, 64.4), (39, 66.2), (42, 68.4), (45, 66.8), (48, 69.2), (51, 67.0),
                       (54, 68.6), (57, 66.4), (61, 64.4), (65, 60.6)], 0.4, 72) + [(68, 56)])
        lockmass(c, m, (50, 26), 15, 0.2, c.above(58), 72, taper=2.4, tjit=1.6)
    else:
        m = (c.shell(3.0, 1.0) | c.ell(36.6, 42.4, 4.8, 3.2)) & ~hole_side(c, [(31.4, 47.2), (34.0, 46.2), (36.4, 47.2), (39.0, 46.0), (42.0, 46.2),
                       (44.6, 47.8), (45.8, 50.6), (46.6, 53.6), (48.4, 53.8), (49.6, 51.2), (53.0, 50.2), (56.8, 50.6), (58.6, 53.0), (59.8, 57.2),
                       (61.2, 61.6), (62.6, 59.8), (64.2, 62.6), (65.6, 60.4), (67, 61.0)])
        top = m & (c.above(48.0) | c.poly([(28, 30), (47, 30), (47, 49), (28, 49)]))
        lockmass(c, m, (62, 30), 18, -0.35, c.above(38), 73, taper=2.2, tjit=1.6)
    done(F, c)

# ---------------------------------------------------------------- 8 Spiky: a short base with tufts standing out round the top, jagged
def spikes(c, base_y, items):
    """tufts: (x of the base's middle, its half-width, the tip's x and y), each a narrow wedge from the scalp out past it"""
    out = np.zeros((H, W), bool)
    for x, hw, tx, ty in items: out |= HX.tri(c, (x - hw, base_y(x)), (x + hw, base_y(x)), (tx, ty))
    return out

def spiky(F):
    c = HC(F)
    m0 = c.shell(2.0, 0.9)
    if c.fac == 'S':
        crown = lambda x: 38.0 + 0.012 * (x - 48) ** 2
        sp = spikes(c, crown, [(35.0, 3.6, 28.6, 37.0), (39.4, 4.0, 33.0, 28.6), (45.0, 3.4, 42.4, 24.6), (49.6, 2.8, 50.6, 27.4), (54.0, 3.8, 57.4, 24.2),
                               (59.0, 3.6, 65.6, 31.6)])
        m = (m0 | sp) & ~hole_front(c, [(29, 54), (31.4, 53.2), (32.4, 49.2), (34.2, 45.8), (37.2, 44.6), (39.8, 45.4), (42.6, 44.0), (45.6, 45.0), (48.4, 43.8),
                                        (51.4, 44.8), (54.4, 43.8), (57.4, 45.0), (60.2, 45.4), (62.6, 48.2), (63.8, 51.2), (64.6, 53.2), (67, 54)])
        lockmass(c, m, (48, 52), 18, 0.0, c.above(36), 81, taper=1.2, tjit=0.8, R=2.6)
    elif c.fac == 'N':
        crown = lambda x: 38.0 + 0.012 * (x - 48) ** 2
        sp = spikes(c, crown, [(35.6, 3.8, 29.4, 36.0), (40.8, 3.6, 35.4, 27.6), (46.0, 3.0, 45.0, 26.2), (50.6, 3.8, 53.6, 24.0), (56.6, 3.6, 62.4, 29.4),
                               (60.8, 3.0, 67.2, 38.2)])
        m = (m0 | sp) & ~hole_front(c, [(28, 56), (31, 60.4), (35, 63.6), (40, 65.6), (44, 66.6), (48, 67.0), (52, 66.6), (56, 65.6), (61, 63.6), (65, 60.4), (68, 56)])
        lockmass(c, m, (48, 54), 18, 0.0, c.above(36), 82, taper=1.2, tjit=0.8, R=2.6)
    else:
        crown = lambda x: 37.0 + 0.010 * (x - 52) ** 2
        sp = spikes(c, crown, [(38.6, 3.6, 35.4, 30.2), (43.6, 3.8, 40.2, 25.0), (49.0, 3.0, 48.6, 26.4), (53.6, 3.8, 57.0, 24.0), (58.8, 3.4, 65.0, 28.6),
                               (63.0, 3.2, 70.6, 37.8)])
        m = (m0 | sp) & ~hole_side(c, [(32.4, 45.0), (35.4, 44.0), (38.4, 45.0), (41.6, 44.2), (44.4, 45.6), (45.8, 49.6), (46.6, 53.6), (48.4, 53.8),
                                       (49.6, 51.2), (53.0, 50.2), (56.8, 50.4), (58.6, 52.8), (59.6, 56.4), (61.4, 59.2), (64.0, 60.2), (67, 60.4)])
        lockmass(c, m, (51, 54), 17, 0.0, c.above(36), 83, taper=1.2, tjit=0.8, R=2.6)
    done(F, c)

# ---------------------------------------------------------------- 9 Shaggy: choppy layers with lift at the crown, a long fringe swept to one
# side and kept off the brows, jagged ends over the ears that tuck behind the jaw at the sides and flick out on the collar behind
def shaggy(F):
    c = HC(F)
    if c.fac == 'S':
        side = c.poly([(30.4, 48), (28.6, 55), (29.0, 60.4), (31.0, 63.0), (33.6, 60.2), (34.6, 50)]) | c.poly([(65.6, 48), (67.4, 55), (67.0, 60.4),
                      (65.0, 63.0), (62.4, 60.2), (61.4, 50)])
        m = (c.shell(4.2, 3.0) | side) & ~hole_front(c, [(31.8, 64)] + jag([(33.8, 57.0), (34.6, 51.0), (36.0, 47.4), (38.6, 46.4), (41.0, 47.4),
                       (43.6, 45.8), (46.4, 46.8), (49.2, 45.2), (52.4, 45.8), (55.4, 44.8), (58.2, 46.2), (60.4, 48.2), (61.6, 51.0), (62.2, 57.0)], 0.7, 91) + [(64.2, 64)])
        lockmass(c, m, (58, 22), 19, 0.45, c.above(40), 91, taper=3.0, tjit=2.6, R=2.8)
    elif c.fac == 'N':
        m = c.shell(4.2, 3.0) | c.poly([(29.6, 52), (66.4, 52), (67.6, 60), (67.0, 66.6), (63.0, 69.6), (57.0, 68.4), (52.0, 70.6), (47.0, 69.0), (42.0, 70.8),
                                        (37.0, 68.6), (33.0, 69.8), (29.0, 66.6), (28.4, 60)])
        lockmass(c, m, (48, 10), 11, 0.1, c.above(58), 92, taper=2.8, tjit=2.4, R=2.8)
    else:
        m = (c.shell(4.2, 3.0) | c.poly([(48, 44), (64, 39), (69.0, 50), (69.4, 59), (68.6, 65.4), (70.4, 68.6), (66.0, 68.8), (61.4, 67.0), (57.6, 66.6),
                                          (55.0, 63.6)])) & ~hole_side(c, jag([(31.6, 47.0), (34.6, 47.6), (37.4, 46.6), (40.6, 47.4), (43.2, 48.6)], 0.6, 93)
                                                                       + [(44.8, 52.4), (47.2, 56.4), (50.6, 59.4), (53.8, 61.2), (55.8, 63.4), (56.8, 66.4), (57.4, 128)])
        lockmass(c, m, (60, 18), 16, -0.2, c.above(41), 93, taper=3.0, tjit=2.6, R=2.8)
    done(F, c)

# ---------------------------------------------------------------- 10 Mohawk: a tall crest from the forehead to the nape, its top ragged,
# the sides shaved to dark stubble
def mohawk(F):
    c = HC(F)
    if c.fac == 'S':
        sh = c.shell(1.1, 0.8) & ~hole_front(c, [(29, 54), (31.4, 53.4), (32.4, 49.6), (34.0, 46.4), (36.8, 44.6), (40.4, 44.0), (44, 43.8), (48, 43.8),
                                                 (52, 43.8), (55.6, 44.0), (59.0, 44.8), (61.6, 47.2), (63.4, 50.4), (64.6, 53.4), (67, 54)])
        col = c.poly([(43.2, 44.4), (43.0, 35), (43.4, 31.0), (44.4, 28.4), (45.8, 27.0), (47.2, 26.6), (48.4, 27.6), (49.6, 26.2), (51.2, 27.0),
                      (52.4, 28.6), (53.0, 31.2), (53.2, 35), (52.8, 44.4)])
        lx = PX - c.X(48); lk = [col & (lx < -1.6), col & (lx >= -1.6) & (lx < 1.8), col & (lx >= 1.8)]; glob = c.nell(48, 34, 7.5, 16, 0.9)
    elif c.fac == 'N':
        sh = c.shell(1.1, 0.8) & ~hole_front(c, [(28, 56), (31, 60.4), (35, 63.4), (40, 65.4), (44, 66.2), (48, 66.6), (52, 66.2), (56, 65.4), (61, 63.4),
                                                 (65, 60.4), (68, 56)])
        col = c.poly([(43.2, 66.6), (43.0, 35), (43.4, 31.0), (44.4, 28.6), (45.8, 27.2), (47.2, 26.8), (48.4, 27.8), (49.6, 26.4), (51.2, 27.2),
                      (52.4, 28.8), (53.0, 31.2), (53.2, 35), (52.8, 66.6)])
        lx = PX - c.X(48); lk = [col & (lx < -1.6), col & (lx >= -1.6) & (lx < 1.8), col & (lx >= 1.8)]; glob = c.nell(48, 40, 7.5, 20, 0.9)
    else:
        sh = c.shell(1.1, 0.8) & ~hole_side(c, [(33.0, 45.4), (36.4, 44.6), (39.8, 44.4), (42.8, 45.0), (45.0, 47.0), (46.2, 50.6), (46.8, 54.0), (48.6, 54.2),
                                                (49.8, 51.6), (53.0, 50.6), (56.8, 50.8), (58.6, 53.0), (59.6, 56.6), (61.4, 59.4), (64.0, 60.4), (67, 60.6)])
        fin = [(36.8, 44.8), (36.2, 40.4), (36.6, 36.8), (37.6, 33.8), (39.2, 31.2), (41.0, 30.0), (43.2, 28.2), (46.0, 27.8), (48.4, 26.4), (51.0, 27.0),
               (53.8, 26.2), (56.4, 27.6), (59.0, 28.2), (61.4, 30.4), (63.4, 31.6), (65.2, 34.8), (66.8, 38.4), (67.8, 43.0), (68.2, 50.0), (67.2, 57.6),
               (65.4, 61.0), (63.0, 52), (61.0, 42), (57, 37.6), (50, 35.8), (43, 36.6), (39.4, 39.6), (38.4, 45.0)]
        col = c.poly(fin)
        sx = ((PX if not c.mir else W - PX) - c.ox) - 0.42 * (PY - 30 - c.hy)   # (the head's own columns: the screen's drifted at the reach)
        edges = [x - 0.42 * (y - 30) for x, y in fin[1:17:2]] + [199]
        k = np.searchsorted(np.array(edges), sx); lk = [col & (k == i) for i in range(len(edges))]; glob = c.nell(51, 36, 15, 13, 0.85)
    sh &= ~col
    stubble(c, sh, seed=11, base=-1)
    lk = [q for q in lk if q.sum() >= 4]
    band = HX.shine(c, 47 if not c.side else 49, 36, 9 if not c.side else 14, 14, 0.55, 0.9, col) * 3
    rng = np.random.RandomState(51)
    for i, q in enumerate(lk):
        p = Part('hair', q, MAT, n_dome(q, R=2.4, f=0.9) + glob, 51.2 + i * 0.001, contour=1, mincl=4, pattern=np.where(q, band, 0),
                 bias=0.14 + rng.choice([-1.0, 0.0, 0.6]) * 0.05)
        p.nocontour = ('hair',); c.parts.append(p)
    done(F, c)

# ================================================================ batch 2
def clumps(c, spec, region=None):
    """curl clumps: discs at hand-placed centres (x, y, r) in the head's space, later ones over earlier ones, each its own lock"""
    out = []
    for x, y, r in spec:
        m = c.ell(x, y, r, r * 0.92)
        if region is not None: m &= region
        if m.sum() >= 5: out.append(m)
    return out

def put_clumps(c, lk, z=51, seed=1, mat=MAT):
    """each clump a rounded ringlet bundle under one shine arc (LESSONS 1b: big clumps under one shine read as curls; even discs
    each outlined read as grapes): no outline between clumps, a dark crease under each where it lies over the next"""
    mm = HX.union(lk); cx = 47 if c.fac == 'S' else 49 if c.fac == 'N' else 50; band = band_of(c, cx, mm)
    g = c.nell(cx, 48, 22, 24, 0.7); rng = np.random.RandomState(seed)
    for i, q in enumerate(lk):
        lo = q & ~np.concatenate([q[1:], np.zeros((1, W), bool)])   # (its lowest row in each column: the crease)
        p = Part('hair', q, mat, n_dome(q, R=3.4, f=0.9) + g, z + i * 0.001, contour=1, mincl=4, pattern=np.where(lo, -2, np.where(q, band, 0)),
                 bias=0.1 + rng.choice([-1.0, 0.0, 0.6]) * 0.05)
        p.nocontour = ('hair',); c.parts.append(p)
    return mm

def ringlets(c, spec, region=None):
    """curls drawn out along the fall: tall rounded clumps (round on top, longer than wide)"""
    out = []
    for x, y, r in spec:
        m = c.ell(x, y, r * 0.85, r * 1.2)
        if region is not None: m &= region
        if m.sum() >= 5: out.append(m)
    return out

def ring(cx, cy, rx, ry, a0, a1, n, rad, jit=0.6, seed=1):
    rng = np.random.RandomState(seed); out = []
    for k in range(n):
        a = math.radians(a0 + (a1 - a0) * k / max(1, n - 1)); r = rad * (0.85 + 0.3 * rng.rand())
        out.append((cx + rx * math.cos(a) + jit * (rng.rand() - .5), cy + ry * math.sin(a) + jit * (rng.rand() - .5), r))
    return out

# ---- 11 Swoop: a long fringe swept from a part on the left across the forehead in one wave, its lowest point over the right brow
def swoop(F):
    c = HC(F)
    if c.fac == 'S':
        sw = c.poly([(57.6, 38.0), (60.4, 41.6), (58.0, 44.0), (52.4, 45.0), (46.8, 45.8), (42.0, 46.4), (38.2, 46.8), (35.0, 47.6), (33.2, 46.0),
                     (34.6, 41.0), (40.0, 36.4), (48.0, 33.4)])
        m = (c.shell(3.4, 1.6) | sw) & ~hole_front(c, [(29, 56), (31.6, 55.0), (32.6, 50.4), (33.8, 48.4), (36.0, 47.8), (39.0, 47.2), (42.4, 46.8),
                     (46.4, 46.2), (50.4, 45.6), (54.0, 45.2), (57.4, 44.8), (60.2, 46.2), (62.4, 49.0), (63.6, 52.0), (64.4, 55.0), (67, 56)])
        lockmass(c, m, (60, 30), 15, 0.75, c.above(44), 111, taper=2.6, tjit=1.6, R=3.0)
    elif c.fac == 'N':
        m = c.shell(3.4, 1.6) & ~hole_front(c, [(28, 57)] + jag([(31, 61.4), (35, 64.8), (40, 66.6), (44, 67.6), (48, 68.0), (52, 67.6), (56, 66.6),
                     (61, 64.8), (65, 61.4)], 0.6, 112) + [(68, 57)])
        lockmass(c, m, (44, 8), 9.5, 0.15, c.above(60), 112, taper=2.2, tjit=1.4, R=3.0)
    else:
        m = (c.shell(3.4, 1.6) | c.poly([(34.4, 46.6), (31.6, 43.0), (32.6, 38.0), (37.4, 34.4), (44, 33.6), (46, 40)])) & \
            ~hole_side(c, [(33.0, 47.2), (36.4, 46.8), (39.6, 46.2), (42.6, 46.8), (45.0, 48.8), (46.4, 52.2), (47.2, 55.8), (49.0, 56.0), (50.2, 53.2),
                           (53.0, 52.0), (56.6, 52.2), (58.4, 54.4), (59.6, 58.4), (61.2, 61.2), (64.0, 62.6), (67, 63.0)])
        lockmass(c, m, (62, 34), 17, -0.45, c.above(44), 113, taper=2.6, tjit=1.8, R=3.0)
    done(F, c)

# ---- 12 Curly: medium curls, each clump its own round curl, the silhouette the clumps' bumps about 4 px outside the skull,
#      the fringe's clumps ending above the brows, the sides behind the jaw
def curly(F):
    c = HC(F)
    if c.fac in ('S', 'N'):
        spec = ring(48, 47.0, 15.4, 14.2, 160, 380, 9, 5.4, seed=121) + ring(48, 42.0, 7.0, 7.0, 200, 340, 4, 5.4, seed=122)
        if c.fac == 'S':
            spec += [(40.0, 41.6, 4.4), (47.6, 40.6, 4.6), (55.2, 41.6, 4.4)]
            face = hole_front(c, [(31.2, 64), (32.0, 58.0), (33.0, 52.6), (34.6, 48.6), (37.6, 46.4), (41.0, 47.0), (44.0, 45.8), (47.4, 46.6), (50.6, 45.6),
                                  (54.0, 46.6), (57.4, 46.0), (60.0, 47.8), (62.0, 51.0), (63.2, 56.0), (64.4, 64)])
        else:
            spec += [(41.6, 51.6, 5.2), (54.4, 51.6, 5.2), (48.0, 50.0, 5.0), (41.0, 59.4, 5.0), (48.0, 60.4, 5.2), (55.0, 59.4, 5.0)]
            face = c.below(66.0)
    else:
        spec = [(54.6, 32.2, 5.4), (62.4, 36.4, 5.2), (65.4, 45.4, 5.4), (63.8, 54.6, 5.2), (57.4, 58.6, 4.8), (46.8, 32.4, 5.0), (39.4, 36.6, 4.4),
                (56.0, 42.4, 5.4), (52.0, 50.0, 4.6), (47.6, 40.6, 4.6)]
        face = hole_side(c, [(33.4, 46.4), (36.2, 45.0), (39.0, 45.8), (41.8, 44.8), (44.4, 46.6), (45.8, 50.0), (47.6, 54.0), (50.6, 57.2), (54.0, 59.4),
                             (56.6, 61.0), (58.0, 63.6), (59.0, 128)])
    lk = [q & ~face for q in ringlets(c, spec)]; lk = [q for q in lk if q.sum() >= 6]
    under = c.skull & ~face & c.above(60); 
    if under.sum() > 4:
        p = Part('hair', under & ~HX.union(lk), MAT, n_dome(under, R=1.6, f=0.5) + c.nell(48, 48, 20, 22, 0.8), 50.4, contour=1, mincl=4, pattern=np.where(under, -1, 0))
        p.nocontour = ('hair',); c.parts.append(p)
    put_clumps(c, lk, seed=123)
    done(F, c)

# ---- 13 Afro: a big round mass, its edge ragged with curl clusters (not a ball), the forehead and the ears' lobes clear
def afro(F):
    c = HC(F)
    if c.fac in ('S', 'N'):
        big = c.ell(48, 44.0, 20.6, 19.0)
        edge = ring(48, 44.0, 18.6, 17.0, 150, 390, 16, 4.0, jit=1.0, seed=131)
        face = hole_front(c, [(30.4, 64), (31.6, 58.0), (32.6, 52.0), (34.6, 47.6), (38.0, 45.0), (42.0, 44.2), (48, 43.8), (54.0, 44.2), (58.0, 45.0),
                              (61.4, 47.6), (63.4, 52.0), (64.4, 58.0), (65.6, 64)]) if c.fac == 'S' else c.below(64.0)
        inner = ring(48, 42.0, 10.0, 9.0, 0, 360, 7, 4.6, jit=1.4, seed=132)
    else:
        big = c.ell(53.0, 43.0, 18.0, 19.0)
        edge = ring(53.0, 43.0, 16.0, 17.0, -120, 150, 15, 4.0, jit=1.0, seed=133)
        face = hole_side(c, [(36.4, 44.6), (39.0, 44.0), (41.8, 44.8), (44.4, 46.6), (45.8, 50.0), (47.6, 54.0), (50.6, 57.6), (54.0, 60.4), (57.0, 62.4),
                             (59.0, 64.6), (60.0, 128)])
        inner = ring(55.0, 42.0, 8.0, 8.0, 0, 360, 6, 4.6, jit=1.4, seed=134)
    # one mass (its edge ragged by the outer clusters' bumps), shaded as a volume, the curl clusters inside it a texture of lit
    # tops and dark pits, not outlined discs (LESSONS: grapes, a ball; a flat-topped tall shape reads as a hat)
    lk = [q & ~face for q in clumps(c, edge + inner)]
    mass = (big | HX.union(lk)) & ~face
    tex = np.zeros((H, W), int)
    for q in lk:
        ys, xs = np.nonzero(q)
        if len(ys) < 6: continue
        cy_, cx_ = ys.mean(), xs.mean(); rr = math.sqrt(len(ys) / math.pi)
        d = np.hypot(PX - 0.5 - cx_, PY - 0.5 - cy_) / max(rr, 1.0); up = (PY - 0.5 - cy_) < 0
        tex = np.where(q & (d < 0.55) & up, 1, np.where(q & (d > 0.85) & ~up, -1, tex))
    cx = 47 if c.fac == 'S' else 49 if c.fac == 'N' else 50; band = band_of(c, cx, mass)
    p = Part('hair', mass, MAT, n_dome(mass, R=5.0, f=0.9) + c.nell(48 if not c.side else 53, 44, 21, 20, 0.8), 51.0, contour=1, mincl=4,
             pattern=np.where(mass, np.clip(tex + band, -2, 3), 0), bias=0.06)
    p.nocontour = ('hair',); c.parts.append(p)
    done(F, c)

# ---- 14 Wavy: chin-to-collar waves from a middle part, the locks swinging in S-curves, the sides behind the jaw corner
def wavy(F):
    c = HC(F)
    if c.fac == 'S':
        side = c.poly([(30.4, 50), (28.2, 57), (29.4, 63), (28.6, 68.4), (31.4, 70.6), (34.2, 66.0), (33.6, 58.0), (34.8, 50)]) | \
               c.poly([(65.6, 50), (67.8, 57), (66.6, 63), (67.4, 68.4), (64.6, 70.6), (61.8, 66.0), (62.4, 58.0), (61.2, 50)])
        m = (c.shell(3.4, 2.4) | side) & ~hole_front(c, [(31.6, 72), (33.8, 64.0), (34.0, 56.0), (34.8, 50.2), (37.2, 46.4), (41.0, 44.6), (45.4, 44.0),
                     (47.6, 43.0), (50.4, 44.0), (54.8, 44.6), (58.6, 46.4), (61.0, 50.2), (61.8, 56.0), (62.0, 64.0), (64.2, 72)])
        lockmass(c, m, (48, 26), 15, 0.9, c.above(56), 141, taper=2.6, tjit=1.8, R=2.8)
    elif c.fac == 'N':
        m = c.shell(3.4, 2.4) | c.poly([(29.4, 52), (66.6, 52), (68.0, 62), (66.6, 70.0), (62.6, 73.4), (56.0, 72.0), (50.0, 74.2), (44.0, 72.2),
                                        (38.0, 74.0), (33.0, 72.6), (29.0, 69.4), (28.0, 61)])
        lockmass(c, m, (48, 6), 10, 0.55, c.above(64), 142, taper=2.4, tjit=1.8, R=2.8)
    else:
        m = (c.shell(3.4, 2.4) | c.poly([(48, 44), (64, 40), (69.0, 50), (69.6, 60), (68.4, 66.6), (70.2, 71.6), (65.0, 73.2), (60.6, 71.4), (57.0, 72.6),
                                          (55.0, 66.0)])) & ~hole_side(c, [(32.8, 46.8), (36.4, 45.8), (39.8, 45.0), (42.8, 46.0), (45.0, 48.6),
                     (46.6, 52.6), (48.6, 56.8), (51.6, 59.8), (54.4, 61.8), (56.2, 64.4), (57.0, 67.0), (57.6, 128)])
        lockmass(c, m, (58, 22), 16, 0.6, c.above(46), 143, taper=2.6, tjit=1.8, R=2.8)
    done(F, c)

# ---- 15 Bob: round 1's chin-length bob (from a side part on the left, its ends tucked behind the jaw corner)
def bob(F): S.hair_bob(F)

# ---- 16 Lob: a long, straight bob to the collarbone from a middle part, the side curtains falling behind the jaw corner
def lob(F):
    c = HC(F)
    if c.fac == 'S':
        side = c.poly([(30.6, 50), (28.6, 58), (28.4, 68), (28.0, 76.6), (31.4, 78.2), (33.6, 74.0), (33.4, 64.0), (34.4, 54.0), (34.8, 50)]) | \
               c.poly([(65.4, 50), (67.4, 58), (67.6, 68), (68.0, 76.6), (64.6, 78.2), (62.4, 74.0), (62.6, 64.0), (61.6, 54.0), (61.2, 50)])
        m = (c.shell(3.0, 2.2) | side) & ~hole_front(c, [(32.0, 80), (33.6, 70.0), (33.8, 60.0), (34.6, 51.2), (36.6, 47.0), (40.6, 44.6), (45.0, 43.8),
                     (47.6, 42.6), (50.6, 43.8), (55.0, 44.6), (59.2, 47.0), (61.2, 51.2), (62.0, 60.0), (62.2, 70.0), (64.0, 80)])
        lockmass(c, m, (48, 24), 13, 0.05, c.above(70), 161, taper=1.6, tjit=1.0, R=2.8)
    elif c.fac == 'N':
        m = c.shell(3.0, 2.2) | c.poly([(29.2, 52), (66.8, 52), (67.6, 64), (67.8, 74), (66.4, 79.4), (48, 80.2), (29.6, 79.4), (28.2, 74), (28.4, 64)])
        lockmass(c, m, (48, 4), 7.0, 0.0, c.above(72), 162, taper=1.4, tjit=0.8, R=2.8)
    else:
        m = (c.shell(3.0, 2.2) | c.poly([(48, 44), (64, 40), (68.6, 50), (69.0, 62), (68.6, 72), (69.4, 79.4), (62.0, 80.0), (56.6, 78.6), (55.4, 68.0)])) & \
            ~hole_side(c, [(32.8, 46.4), (36.4, 45.4), (39.8, 44.6), (42.8, 45.6), (45.0, 48.2), (46.6, 52.4), (48.6, 56.8), (51.6, 60.0), (54.0, 63.0),
                           (55.4, 67.0), (55.8, 72.0), (56.2, 128)])
        lockmass(c, m, (60, 8), 11, -0.05, c.above(70), 163, taper=1.6, tjit=1.0, R=2.8)
    done(F, c)

# ---- 17 Mullet: short on top and at the sides (clipped, the ears clear), long at the back to the shoulders
def mullet(F):
    c = HC(F)
    if c.fac == 'S':
        tail = c.poly([(36.0, 62), (60.0, 62), (63.6, 70.0), (62.4, 77.0), (56.0, 76.0), (48.0, 77.6), (40.0, 76.0), (33.6, 77.0), (32.4, 70.0)])   # (the
        # long back, behind the neck and shoulders: from the front it only shows beside the neck; on the sides it read as pigtails)
        m = c.shell(3.0, 1.0) & ~hole_front(c, [(29, 54), (31.4, 53.2), (32.4, 49.4), (34.2, 46.2), (37.2, 44.6), (40.6, 45.0), (43.6, 44.0), (46.8, 44.8),
                     (50.0, 43.8), (53.2, 44.6), (56.4, 44.2), (59.4, 45.6), (61.8, 48.0), (63.4, 50.8), (64.6, 53.4), (67, 54)])
        top = m & c.above(48.0)
        lockmass(c, top, (48, 24), 18, 0.2, c.above(42), 171, taper=1.8, tjit=1.2, R=2.8)
        stubble(c, m & ~top, seed=171, base=0)
        p = Part('hair', tail & ~c.skull, MAT, n_dome(tail, R=2.0, f=0.8) + c.nell(48, 60, 20, 16, 0.8), 29.0, contour=1, mincl=4, pattern=np.where(tail, -1, 0))
        p.nocontour = ('hair',); c.parts.append(p)
    elif c.fac == 'N':
        m = c.shell(3.0, 1.0) | c.poly([(31.6, 56), (64.4, 56), (66.4, 66), (66.8, 75), (63.6, 79.6), (58.0, 78.4), (53.0, 80.6), (48.0, 79.0), (43.0, 80.6),
                                        (38.0, 78.4), (32.4, 79.6), (29.2, 75), (29.6, 66)])
        lockmass(c, m, (48, 10), 9, 0.1, c.above(68), 172, taper=2.6, tjit=1.8, R=2.8)
    else:
        m = (c.shell(3.0, 1.0) | c.poly([(56, 52), (64, 46), (67.4, 54), (68.2, 64), (68.0, 72), (70.4, 78.6), (65.0, 80.0), (61.0, 78.0), (58.6, 72.0),
                                          (58.6, 62)])) & ~hole_side(c, [(32.8, 45.0), (35.8, 44.0), (38.8, 44.4), (41.8, 44.0), (44.4, 45.6), (45.8, 49.6),
                     (46.6, 53.6), (48.4, 53.8), (49.6, 51.2), (53.0, 50.2), (56.0, 51.0), (57.4, 55.0), (57.8, 128)])
        lockmass(c, m, (58, 26), 17, -0.25, c.above(46), 173, taper=2.6, tjit=1.8, R=2.8)
    done(F, c)

# ---- 18 Top knot: everything pulled up smooth into a knot on the crown, a wrap at its base, the ears and nape clear
def topknot(F):
    c = HC(F)
    if c.fac == 'S':
        m = c.shell(1.8, 1.0) & ~hole_front(c, [(29, 54), (31.4, 53.4), (32.4, 49.6), (34.0, 46.4), (36.8, 44.4), (40.4, 43.6), (44, 43.2), (48, 43.2),
                                                (52, 43.2), (55.6, 43.6), (59.0, 44.4), (61.6, 47.2), (63.4, 50.4), (64.6, 53.4), (67, 54)])
        knot = c.ell(48.0, 29.0, 6.2, 5.4); wrap = c.ell(48.0, 34.6, 3.6, 1.6) & ~knot; org = (48, 30)
    elif c.fac == 'N':
        m = c.shell(1.8, 1.0) & ~hole_front(c, [(28, 56), (31, 60.4), (35, 63.6), (40, 65.6), (44, 66.4), (48, 66.8), (52, 66.4), (56, 65.6), (61, 63.6),
                                                (65, 60.4), (68, 56)])
        knot = c.ell(48.0, 29.0, 6.2, 5.4); wrap = c.ell(48.0, 34.6, 3.6, 1.6) & ~knot; org = (48, 30)
    else:
        m = c.shell(1.8, 1.0) & ~hole_side(c, [(33.0, 45.4), (36.4, 44.4), (39.8, 44.2), (42.8, 44.8), (45.0, 46.8), (46.2, 50.4), (46.8, 54.0),
                     (48.6, 54.2), (49.8, 51.6), (53.0, 50.6), (56.8, 50.8), (58.6, 53.0), (59.6, 56.6), (61.4, 59.4), (64.0, 60.4), (67, 60.6)])
        knot = c.ell(54.0, 29.4, 6.0, 5.2); wrap = c.ell(53.4, 35.0, 3.4, 1.6) & ~knot; org = (54, 30)
    lockmass(c, m & ~knot & ~wrap, org, 13, 0.0, c.above(99), 181, taper=0.0, tjit=0.0, R=3.2)   # (pulled up smooth: the locks run to the knot)
    lk, r, th = HX.locks_of(c, knot, org, 40, 1.2, seed=182)
    mm = HX.union(lk); band = band_of(c, 47 if not c.side else 52, mm)
    for i, q in enumerate(lk):
        if q.sum() < 3: continue
        p = Part('hair', q, MAT, n_dome(knot, R=3.0, f=0.9) + c.nell(org[0], 29, 7, 6, 0.8), 52.0 + i * 0.001, contour=1, mincl=4, pattern=np.where(q, band, 0), bias=0.12)
        p.nocontour = ('hair',); c.parts.append(p)
    p = Part('hair', wrap, MAT, n_dome(wrap, R=1.2, f=0.6), 52.4, contour=1, mincl=3, pattern=np.where(wrap, -2, 0)); p.nocontour = (); c.parts.append(p)
    done(F, c)

for _f in (buzz, crop, short, sidepart, slick, bangs, pixie, spiky, shaggy, mohawk, swoop, curly, afro, wavy, bob, lob, mullet, topknot): S.HAIRS[_f.__name__] = _f
HAT_FIT.update({
    'buzz': 'no volume: a hat sits on the skull itself; nothing shows under the brim but the stubble at the sides and nape',
    'crop': 'close: the hat sits 1 px over the skull; the clipped sides and nape show under the brim',
    'short': 'the swept top is 3-4 px over the skull: a hat crushes it, so the brim sits 3 px higher or the fringe tucks under',
    'sidepart': 'the lift over the right brow (5 px) must be pressed flat under a hat; the clipped sides show',
    'slick': 'smooth and close (2-3 px): a hat sits low; the sleek nape shows behind',
    'bangs': 'the fringe shows under the brim at the front; the sides and back hang below the hat to the jaw and nape',
    'pixie': 'the side fringe shows under the brim over the right temple; the wisps at the nape show behind',
    'spiky': 'the spikes stand 6-9 px over the skull: under a hat they are hidden, only the short sides show (or a hat sits on top of them, raised)',
    'shaggy': 'full (4 px over the skull): the hat sits a step higher; the choppy ends show under it all round',
    'mohawk': 'the crest stands about 9 px over the skull: no hat over it (a cap pushed back, or the crest hidden under a hat)'})
