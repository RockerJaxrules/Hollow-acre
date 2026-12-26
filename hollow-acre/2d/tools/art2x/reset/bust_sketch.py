#!/usr/bin/env python3
"""bust_sketch.py: THE DRAWING FIRST, THE PIXELS LATER (the chat busts, round 3).

Rounds 1 and 2 of Caitlyn's bust were typed pixel by pixel on an outline that was never drawn, and the owner read the
result as "ugly and deformed": no shoulders, no hips, an arm of one width, an egg of a face with small boxed eyes. So a
bust now starts as a DRAWING: smooth curves through typed points, a line and flat values, at 4 times the cell (512 x
800), on measures counted on eight busts of women in the reference (MEASURES below; measured, never traced). Only a
sketch the coordinator picks is turned into pixels, and those are typed as before.

    python3 -I bust_sketch.py sheet <folder>     the three pose sketches side by side at 4x (sketches.png) and at bust
                                                 size (sketches_1x.png), each alone (sketch_a.png ...), and her face
                                                 alone at 8x (face.png)
    python3 -I bust_sketch.py check [judge dir]  each sketch's own measures beside the reference's, and the folder
                                                 (judge/port_c_r3_sketch) rebuilt and compared byte for byte
    python3 -I bust_sketch.py beside <folder> <sprites 6x png>   the pick at bust size beside two frames of her walking
                                                 sprite (a_beside_sprite.png; a look, not part of the check)

A sketch is a list of drawing calls on a Canvas in ART pixels (the cell is 128 x 200); the canvas multiplies. A curve is
a Catmull-Rom spline through its typed points (a point typed twice is a corner). A GROUP of shapes gets one outline
round all of them, so an arm of two tapered limbs has no line across its elbow. Her head is typed once, in its own
coordinates, and each pose places and tilts it.
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from PIL import Image, ImageDraw

SS = 3                                  # the drawing is made this many times too large and scaled down: smooth edges
CW, CH = 128, 200
JUDGE = os.path.join(HERE, '..', 'judge')
FOLDER = 'port_c_r4_sketch'

# her flat values: LIGHT (skin), MID (hair, jeans), DARK (top, frames), and the line. The hair has a light and a shade
# of its own, for the groups of strands
SKIN, SHADE, FLUSH = '#f6c9a6', '#eab192', '#f2b3a2'
HAIR, HAIR_L, HAIR_S, HAIR_D = '#ecd084', '#f9e7ae', '#cfa458', '#a27434'
PINK, PINK_L, MELT = '#dc5f9f', '#f590bb', '#eda08e'
TOP, TOP_L, JEANS, JEANS_S, BELT = '#2a2835', '#3b3949', '#5a7fb0', '#44649a', '#7d5836'
LINE, LASH, FRAME, WHITE = '#2e1a01', '#241014', '#1d1922', '#f8f9f4'
IRIS0, IRIS1, IRIS2 = '#22403a', '#5a8f80', '#9ad2b8'
LIP, LIP2, LIP_L, LIP_D, BROW = '#d0444a', '#e66c68', '#f5a69c', '#7a2030', '#8a5c34'
GROUND = '#3e3c46'

# counted on eight busts of women in the reference at native size (Iris, Lynn, Lucia, Catherine, Anne, Vivi, Kitty,
# Miyeon): the average, and the range. A HEAD is the crown of the hair to the chin
MEASURES = {
    'head / figure height': (0.365, '0.34-0.40'),
    'face width / head': (0.59, '38-40 px of 62-74'),
    'eye width / face width': (0.31, 'the larger eye 11-13 px; the far one 8-12'),
    'eye height / face width': (0.22, '7-10 px with the lash'),
    'eye line, crown to chin': (0.655, '0.61-0.70'),
    'mouth / face width': (0.29, '10-12 px'),
    'chin / face width': (0.23, '8-10 px'),
    'neck width / head': (0.21, '12-16 px'),
    'shoulders / head': (1.07, '60-82 px'),
    'waist / head': (0.57, '34-40 px'),
    'hips / head': (0.94, '54-66 px'),
    'arm at shoulder / head': (0.21, '12-17 px'),
    'arm at elbow / head': (0.19, '11-15 px'),
    'arm at wrist / head': (0.14, '8-11 px'),
    'hand / head': (0.33, '19-24 px'),
    'head tilt, degrees': (11, '5-15'),
    'shoulder tilt, degrees': (8, '5-15, usually against the head'),
}


# ---- curves ---------------------------------------------------------------------------------------------------------------
def spline(pts, closed=True, n=10):
    """a Catmull-Rom spline through pts. A point typed twice in a row is a corner"""
    P = [tuple(map(float, p)) for p in pts]
    if len(P) < 3:
        return P
    out = []
    m = len(P)
    rng = range(m) if closed else range(m - 1)
    for i in rng:
        p0, p1, p2, p3 = (P[(i - 1) % m], P[i], P[(i + 1) % m], P[(i + 2) % m]) if closed else \
                         (P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, m - 1)])
        if p1 == p2:
            continue
        if p0 == p1:                    # leaving a corner: no tangent from behind
            p0 = (2 * p1[0] - p2[0], 2 * p1[1] - p2[1])
        if p2 == p3:                    # arriving at a corner
            p3 = (2 * p2[0] - p1[0], 2 * p2[1] - p1[1])
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    if not closed:
        out.append(P[-1])
    return out


def curve(pts, n=10):
    return spline(pts, closed=False, n=n)


def limb(a, b, ra, rb, n=10):
    """a tapered limb from a to b, round at both ends (radius ra at a, rb at b): its outline"""
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    pts = []
    for k in range(n + 1):
        t = ang + math.pi / 2 + math.pi * k / n
        pts.append((a[0] + ra * math.cos(t), a[1] + ra * math.sin(t)))
    for k in range(n + 1):
        t = ang - math.pi / 2 + math.pi * k / n
        pts.append((b[0] + rb * math.cos(t), b[1] + rb * math.sin(t)))
    return pts


def oval(c, rx, ry, rot=0, n=32):
    r = math.radians(rot)
    return [(c[0] + rx * math.cos(t) * math.cos(r) - ry * math.sin(t) * math.sin(r),
             c[1] + rx * math.cos(t) * math.sin(r) + ry * math.sin(t) * math.cos(r))
            for t in (2 * math.pi * k / n for k in range(n))]


def rrect(c, hx, hy, r, n=6):
    """a rounded rectangle round c (half sizes hx, hy; corner radius r)"""
    pts = []
    for cx, cy, a0 in ((c[0] + hx - r, c[1] - hy + r, -90), (c[0] + hx - r, c[1] + hy - r, 0),
                       (c[0] - hx + r, c[1] + hy - r, 90), (c[0] - hx + r, c[1] - hy + r, 180)):
        for k in range(n + 1):
            t = math.radians(a0 + 90 * k / n)
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return pts


class Place:
    """where a head (typed in its own coordinates) goes in the cell: turned by `tilt` degrees round its pivot (the top
    of the neck), then moved so the pivot lands on `at`. A part that hangs (a long lock) follows the tilt only partly"""

    def __init__(self, pivot, at, tilt=0.0, scale=1.0):
        self.pivot, self.at, self.tilt, self.scale = pivot, at, tilt, scale

    def __call__(self, pts, hang=1.0):
        out = []
        for x, y in pts:
            h = hang
            if hang == 'fall':          # full tilt down to the jaw, then less and less: hair hangs
                h = 1.0 - 0.7 * min(1.0, max(0.0, (y - (self.pivot[1] - 8.0)) / 50.0))
            a = math.radians(self.tilt * h)
            c, s = math.cos(a), math.sin(a)
            dx, dy = (x - self.pivot[0]) * self.scale, (y - self.pivot[1]) * self.scale
            out.append((self.at[0] + dx * c - dy * s, self.at[1] + dx * s + dy * c))
        return out

    def pt(self, p, hang=1.0):
        return self([p], hang)[0]


class Canvas:
    def __init__(self, w, h, k, origin=(0, 0), ground=GROUND, ss=SS, fine=True):
        """fine=False with ss=1: hard edges at the cell's own size, big shapes and their lines only (no tapered
        strokes, no features): the sketch turned into pixels, before the hand pass"""
        self.ss, self.fine = ss, fine
        self.k, self.o = k * ss, origin
        self.size = (int(round(w * k)), int(round(h * k)))
        self.im = Image.new('RGB', (self.size[0] * ss, self.size[1] * ss), ground)
        self.d = ImageDraw.Draw(self.im)

    def _p(self, pts):
        return [((x - self.o[0]) * self.k, (y - self.o[1]) * self.k) for x, y in pts]

    def fill(self, poly, colour):
        self.d.polygon(self._p(poly), fill=colour)

    def line(self, pts, colour=LINE, w=0.8, closed=False):
        """a line of one width (art px) along the points as given. In pixels the dark outline is not drawn at all:
        the pixel stage draws THE LINE itself, one pixel wide (bust_mae3.outline)"""
        if not self.fine and colour == LINE:
            return
        q = self._p(pts)
        if closed:
            q = q + q[:2]
        wd = max(1, int(round(w * self.k)))
        self.d.line(q, fill=colour, width=wd, joint='curve')
        r = wd / 2
        for x, y in (q[0], q[-1]):
            self.d.ellipse([x - r, y - r, x + r, y + r], fill=colour)

    def stroke(self, pts, w0, w1, colour=LINE, wm=None):
        """a tapered stroke along the points: width w0 at the start, w1 at the end (wm in the middle)"""
        z = getattr(self, 'zoom', 1.0)
        w0, w1, wm = w0 * z, w1 * z, (wm * z if wm is not None else None)
        if not self.fine and max(w0, w1, wm or 0) * self.k < 1.7:
            self.d.line(self._p(pts), fill=colour, width=1)             # in pixels: a line of one pixel
            return
        m = len(pts)
        left, right = [], []
        for i, (x, y) in enumerate(pts):
            ax, ay = pts[max(i - 1, 0)]
            bx, by = pts[min(i + 1, m - 1)]
            L = math.hypot(bx - ax, by - ay) or 1.0
            nx, ny = -(by - ay) / L, (bx - ax) / L
            t = i / (m - 1)
            if wm is None:
                w = w0 + (w1 - w0) * t
            else:
                w = w0 + (wm - w0) * t * 2 if t < 0.5 else wm + (w1 - wm) * (t - 0.5) * 2
            left.append((x + nx * w / 2, y + ny * w / 2))
            right.append((x - nx * w / 2, y - ny * w / 2))
        self.fill(left + right[::-1], colour)

    def group(self, shapes, w=0.9, line=LINE):
        """shapes [(outline points, colour)]: ONE line round all of them, then each filled"""
        for poly, _ in shapes:
            self.line(poly, line, w * 2, closed=True)
        for poly, colour in shapes:
            self.fill(poly, colour)

    def shape(self, poly, colour, w=0.9, line=LINE):
        self.group([(poly, colour)], w, line)

    def inside(self, poly, draw):
        """whatever `draw()` paints is kept only inside poly (the iris inside the eye, the pink inside a lock)"""
        keep = self.im
        self.im = keep.copy()
        self.d = ImageDraw.Draw(self.im)
        draw()
        mask = Image.new('L', keep.size, 0)
        ImageDraw.Draw(mask).polygon(self._p(poly), fill=255)
        self.im = Image.composite(self.im, keep, mask)
        self.d = ImageDraw.Draw(self.im)

    def done(self):
        return self.im.resize(self.size, Image.LANCZOS) if self.ss > 1 else self.im


# ======================================================================================================================
# HER HEAD, in its own coordinates (art px; three-quarter, she looks to the picture's right; the pivot is the top of her
# neck). 64 from the crown of her hair (y3) to her chin (y67). The face is the picture: a soft heart, full cheeks, a
# small chin; big eyes in the middle of big thin-framed lenses; soft brows; a small full mouth with a small smile
# ======================================================================================================================
PIVOT = (41.0, 68.5)
FACE = [(57.6, 27.0), (59.8, 35.0), (60.2, 41.0), (59.3, 45.0), (60.1, 50.4), (59.0, 56.6), (55.8, 62.8), (51.8, 68.4),
        (48.4, 71.8), (45.2, 72.8), (42.0, 71.8), (35.6, 66.6), (27.6, 59.8), (22.2, 51.6), (20.8, 43.0), (22.5, 33.0),
        (28.0, 26.0), (37.0, 21.5), (48.0, 21.5)]
EYE_N = dict(upper=[(38.0, 49.6), (36.0, 47.7), (32.8, 46.3), (29.2, 45.9), (26.2, 46.7), (24.2, 47.8)],
             lower=[(24.2, 47.8), (26.2, 50.4), (29.4, 51.9), (33.2, 52.0), (36.4, 51.1), (38.0, 49.6)],
             iris=(31.2, 47.9), r=3.7)
EYE_F = dict(upper=[(47.0, 49.7), (48.6, 47.8), (51.0, 46.4), (53.8, 46.1), (55.9, 46.9), (57.3, 47.9)],
             lower=[(57.3, 47.9), (55.7, 50.5), (53.2, 51.9), (50.6, 52.0), (48.4, 51.2), (47.0, 49.7)],
             iris=(51.9, 47.9), r=3.4)
LENS_N, LENS_F = ((31.1, 48.0), 9.4, 6.0), ((53.2, 48.1), 6.6, 5.9)


def eye(cv, P, e, far=False, look=(0.0, 0.0)):
    """one eye: ONE clean almond; a round iris whose top the upper lid cuts (a whole iris stares), with ONE light at its
    upper left; a heavy dark upper lash that thickens outward, darkest at the outer corner, and lifts past it; a lid
    crease over it; hardly any lower line"""
    upper, lower = curve(e['upper']), curve(e['lower'])
    i, o = e['upper'][0], e['upper'][-1]
    almond = P(upper + lower)
    c = (e['iris'][0] + look[0], e['iris'][1] + look[1])
    r = e['r']
    rx = r * (0.92 if far else 1.0)

    def inner():
        cv.fill(almond, WHITE)
        cv.fill(P(oval(c, rx, r)), IRIS0)
        cv.fill(P(oval((c[0], c[1] + r * 0.08), rx * 0.8, r * 0.8)), IRIS1)
        cv.fill(P(oval((c[0], c[1] + r * 0.42), rx * 0.58, r * 0.4)), IRIS2)
        cv.fill(P(oval(c, rx * 0.4, r * 0.42)), FRAME)
        cv.fill(P(oval((c[0] - rx * 0.4, c[1] - r * 0.3), r * 0.33, r * 0.33)), WHITE)
        # the upper lid's shadow on the eye
        cv.stroke(P([(x, y + 0.9) for x, y in upper]), 0.8, 0.8, '#c9d3cf')
    cv.inside(almond, inner)
    d = -1 if far else 1
    flick = (o[0] - 2.4 * d, o[1] - 2.2)
    cv.stroke(P(upper), 0.5, 2.6, LASH, wm=1.5)
    cv.stroke(P(curve([upper[-4], o, ((o[0] + flick[0]) / 2 - 0.2 * d, (o[1] + flick[1]) / 2 + 0.3), flick])), 2.6, 0.3, LASH)
    cv.fill(P([o, (o[0] + 2.6 * d, o[1] - 1.6), (o[0] + 1.6 * d, o[1] + 1.2)]), LASH)
    top = min(p[1] for p in e['upper'])
    cv.stroke(P(curve([(i[0] - 1.4 * d, i[1] - 3.2), ((i[0] + o[0]) / 2, top - 2.2), (o[0] + 0.6 * d, o[1] - 2.8)])),
              0.2, 0.2, '#b77a62', wm=0.55)
    cv.stroke(P(lower[:len(lower) // 5]), 0.7, 0.1, '#6a3a2c')
    cv.stroke(P([(x, y + 1.0) for x, y in lower[len(lower) // 4: -len(lower) // 6]]), 0.2, 0.2, '#fbdcbf', wm=0.7)


def face(cv, P, look=(0.0, 0.0)):
    """her face over whatever is behind it: the skin, one soft shade, the features, her glasses"""
    cv.zoom = P.scale
    cv.shape(P(spline(FACE)), SKIN)
    # ONE soft shade: down the far side of her face (it turns away)
    cv.fill(P(spline([(58.8, 42.6), (59.8, 48.0), (59.6, 53.0), (58.4, 57.6), (55.4, 62.6), (51.4, 66.8), (48.2, 69.0),
                      (52.0, 64.0), (55.0, 58.6), (57.0, 52.6), (57.8, 47.0)])), SHADE)
    cv.fill(P(oval((27.6, 56.4), 4.6, 2.2, 8)), FLUSH)
    cv.fill(P(oval((55.6, 56.0), 2.5, 1.9, -8)), FLUSH)
    features(cv, P, look)
    cv.zoom = 1.0


def features(cv, P, look=(0.0, 0.0), nose=True):
    """her eyes, brows, nose and mouth (nose=False: the light stage turns the nose itself)"""
    cv.zoom = P.scale
    eye(cv, P, EYE_N, look=look)
    eye(cv, P, EYE_F, far=True, look=look)
    # her brows: soft arches just above the frames, darker than her hair
    cv.stroke(P(curve([(38.8, 39.6), (34.6, 37.6), (29.6, 37.0), (22.8, 39.4)])), 1.5, 0.4, BROW, wm=1.4)
    cv.stroke(P(curve([(46.2, 39.8), (49.6, 38.0), (53.6, 37.6), (58.6, 39.8)])), 1.4, 0.4, BROW, wm=1.3)
    # her nose, one can find it: a lit edge down the bridge, a light on the tip, a small shade under it
    if nose:
        cv.stroke(P(curve([(43.6, 46.8), (43.9, 50.0), (44.4, 53.0)])), 0.5, 0.5, '#fde6c2', wm=0.9)
        cv.fill(P(spline([(45.2, 48.0), (46.0, 51.0), (46.8, 54.0), (45.6, 54.4), (45.0, 51.0)])), SHADE)
        cv.fill(P(spline([(43.2, 54.6), (45.2, 55.5), (47.6, 54.7), (46.6, 56.1), (44.4, 56.2)])), '#d9977c')
        cv.fill(P(oval((44.4, 53.0), 1.0, 0.8)), '#fde6c2')
    # her mouth: small and full, the corners a little up, chin under it
    upper = spline([(40.8, 61.0), (42.6, 59.9), (44.1, 59.6), (45.0, 60.1), (46.0, 59.6), (47.4, 59.9), (49.4, 61.0),
                    (47.4, 61.6), (45.0, 61.9), (42.6, 61.6)])
    lower = spline([(41.3, 61.3), (43.0, 61.9), (45.0, 62.2), (47.2, 61.9), (48.9, 61.3), (47.8, 63.4), (45.1, 64.2),
                    (42.4, 63.4)])
    cv.fill(P(lower), LIP2)
    cv.fill(P(upper), LIP)
    cv.fill(P(oval((44.3, 63.0), 1.3, 0.45, 4)), LIP_L)
    cv.stroke(P(curve([(40.2, 60.6), (41.5, 61.3), (45.0, 62.0), (48.6, 61.3), (50.0, 60.6)])), 0.3, 0.3, LIP_D, wm=0.6)
    if nose:
        cv.fill(P(spline([(42.6, 65.0), (45.0, 65.6), (47.6, 64.9), (45.1, 66.2)])), SHADE)
    cv.zoom = 1.0


def glasses(cv, P):
    """her glasses, over her face AND her hair (the fringe's points go behind the frames): thin black frames, big
    lenses, her eyes in the middle of them"""
    cv.zoom = P.scale
    for c, hx, hy in (LENS_N, LENS_F):
        cv.line(P(rrect(c, hx, hy, 2.6)), FRAME, (1.15 * P.scale) if cv.fine else 0.5, closed=True)
    cv.stroke(P(curve([(40.5, 46.6), (42.8, 45.5), (45.1, 46.6)])), 1.1, 1.1, FRAME)
    cv.zoom = 1.0


# ---- her hair: big soft waves with body, a parting that simply runs over the top, pink ends. The BACK (behind her head
# and neck), then seven big LOCKS. Each is one ribbon with a belly, ends in its OWN curved point, and has a typed flow
# line (`spine`, root to point) that the light stage follows:
#   far side:  FC the outer one and FB the main one, both BEHIND her far shoulder; FA the far fringe
#   near side: NC the outer one, behind her near shoulder; NB the main one, IN FRONT of her near shoulder, swelling on her
#              chest; N2 a smaller one between it and her neck; NA the near fringe, from the parting across her forehead
#              to a curl at her cheek
# The two fringes reach the top of her head: they ARE the crown, and the parting is the line between them (no cap of
# back hair above them, no notch)
PART = (46.6, 3.2)
G1, G2 = '#f0c088', '#ee9f96'           # the melt: blonde, peach, rose, pink
HAIR_BACK = [(44.0, 6.0), (55.0, 7.6), (63.0, 12.0), (68.0, 21.0), (70.0, 33.0), (71.0, 46.0), (72.0, 60.0), (70.0, 74.0),
             (63.0, 85.0), (50.0, 90.0), (36.0, 90.0), (24.0, 85.0), (14.0, 74.0), (9.0, 60.0), (7.6, 46.0), (7.6, 30.0),
             (11.0, 18.0), (19.0, 10.0), (31.0, 6.6)]
LOCKS = {
    'FC': dict(pts=[(56.0, 6.0), (64.0, 13.0), (69.6, 24.0), (73.4, 35.0), (75.4, 46.0), (75.0, 56.0), (73.8, 65.0),
                    (75.6, 74.0), (78.8, 83.0), (80.2, 91.0), (81.6, 99.6), (81.6, 99.6), (77.0, 98.0), (73.0, 93.0),
                    (72.4, 86.0), (72.0, 77.0), (70.0, 68.0), (68.4, 59.0), (67.4, 48.0), (66.6, 36.0), (64.0, 24.0),
                    (59.4, 14.0)],
               spines=[[(60.0, 12.0), (66.6, 22.0), (69.8, 34.0), (71.2, 46.0), (72.8, 56.0), (75.6, 66.0), (77.2, 77.0), (76.6, 87.0), (77.6, 94.0), (80.0, 98.8)]],
               pink=(82.0, 0.5, 78.0), tips=[(6.0, [(0.0, 3.0, 0.7)])]),
    'FB': dict(pts=[(52.0, 6.4), (58.0, 12.0), (62.6, 21.0), (65.2, 32.0), (66.4, 44.0), (67.0, 55.0), (70.4, 65.0),
                    (75.6, 74.0), (78.0, 84.0), (77.8, 93.0), (76.0, 101.0), (72.4, 108.0), (69.4, 112.0), (69.4, 112.0),
                    (69.2, 105.0), (68.0, 98.0), (66.6, 92.0), (64.6, 84.0), (62.4, 75.0), (60.6, 67.0), (60.8, 58.0),
                    (61.4, 50.0), (60.6, 42.0), (58.6, 34.0), (55.6, 26.0), (52.0, 18.0), (49.4, 11.0)],
               spines=[[(56.0, 10.0), (62.6, 20.0), (66.0, 32.0), (67.4, 44.0), (68.4, 56.0), (72.0, 66.0), (75.6, 76.0), (76.4, 86.0), (75.6, 95.0), (73.0, 104.0), (69.8, 111.4)],
                       [(52.0, 12.0), (57.0, 22.0), (60.4, 34.0), (62.4, 46.0), (62.4, 58.0), (64.0, 68.0), (67.0, 78.0), (69.0, 88.0), (69.6, 98.0), (69.4, 106.0)]],
               pink=(90.0, -0.4, 72.0), tips=[(7.0, [(0.3, 4.0, 0.5)]), (6.0, [(-0.3, 3.0, 0.5)])]),
    'FA': dict(pts=[PART, (52.6, 3.6), (58.6, 6.8), (63.0, 13.6), (65.0, 24.0), (65.6, 33.0), (64.8, 41.0), (63.4, 47.0),
                    (61.8, 51.4), (61.8, 51.4), (61.2, 45.6), (60.4, 41.0), (58.4, 36.6), (55.0, 32.8), (51.0, 29.8),
                    (47.0, 27.6), (47.2, 20.0), (47.0, 12.0)],
               spines=[[(48.0, 6.0), (55.0, 9.0), (60.6, 14.6), (63.6, 23.0), (64.6, 32.0), (64.0, 41.0), (62.6, 48.0)],
                       [(47.4, 16.0), (52.0, 22.0), (56.6, 28.0), (59.6, 34.6), (61.2, 41.0), (61.8, 50.6)]],
               hang=1.0),
    'NC': dict(pts=[(36.0, 5.6), (26.0, 8.0), (17.0, 13.0), (10.6, 22.0), (6.4, 34.0), (3.6, 46.0), (1.8, 57.0), (2.8, 67.0),
                    (5.6, 76.0), (5.8, 85.0), (3.0, 94.0), (0.4, 102.0), (-2.0, 110.6), (-2.0, 110.6), (2.6, 107.0),
                    (5.6, 102.0), (8.0, 96.0), (9.6, 88.0), (9.8, 79.0), (8.0, 69.0), (8.0, 58.0), (10.6, 47.0), (13.0, 37.0),
                    (16.0, 26.0), (21.0, 17.0), (29.0, 10.0)],
               spines=[[(28.0, 9.0), (16.0, 18.0), (10.0, 32.0), (7.6, 46.0), (5.4, 60.0), (4.6, 72.0), (5.6, 84.0), (6.6, 94.0), (4.6, 103.0), (0.8, 110.0)]],
               pink=(92.0, -0.7, 3.0), tips=[(6.0, [(0.0, 3.0, 0.7)])]),
    'NB': dict(pts=[(40.0, 5.4), (30.0, 8.0), (21.6, 15.0), (16.0, 25.0), (13.0, 37.0), (11.0, 49.0), (7.4, 60.0),
                    (5.0, 71.0), (7.0, 81.0), (9.2, 89.5), (7.4, 98.0), (6.4, 106.0), (8.6, 114.0), (13.0, 120.5),
                    (20.4, 126.0), (20.4, 126.0), (22.0, 119.5), (25.0, 112.5), (26.4, 105.0), (25.0, 97.0), (23.6, 90.0),
                    (25.4, 83.0), (25.2, 76.0), (24.4, 69.0), (23.0, 63.0), (21.4, 55.0), (21.2, 46.0), (23.2, 38.0),
                    (27.4, 30.6), (33.4, 24.2), (39.6, 17.0), (43.6, 10.0)],
               spines=[[(38.0, 14.0), (28.0, 24.0), (22.4, 36.0), (20.0, 48.0), (20.0, 60.0), (20.6, 72.0), (21.6, 82.0), (20.6, 91.0), (21.6, 100.0), (22.4, 109.0), (21.6, 118.0), (20.4, 125.6)],
                       [(34.0, 8.0), (22.0, 17.0), (15.6, 28.0), (13.0, 42.0), (10.4, 56.0), (8.4, 70.0), (10.4, 81.0), (14.0, 90.0), (11.6, 99.0), (10.6, 108.0), (13.0, 116.0), (19.0, 124.0)]],
               pink=(104.0, -0.5, 16.0), tips=[(7.0, [(0.35, 4.0, 0.5)]), (8.0, [(-0.4, 5.0, 0.45), (0.45, 3.0, 0.4)])]),
    'N2': dict(pts=[(23.0, 60.0), (23.4, 68.0), (25.2, 76.0), (25.4, 84.0), (24.0, 91.0), (24.4, 98.0), (25.4, 105.0),
                    (27.4, 111.6), (27.4, 111.6), (29.8, 105.0), (31.4, 97.0), (32.4, 88.0), (32.2, 80.0), (30.0, 72.0),
                    (27.0, 65.0), (25.0, 60.0)],
               spines=[[(24.6, 62.0), (27.6, 72.0), (28.8, 82.0), (28.2, 91.0), (28.0, 99.0), (27.6, 106.0), (27.4, 111.2)]],
               pink=(95.0, -0.3, 30.0), tips=[(6.0, [(-0.3, 3.0, 0.5)])]),
    'F2': dict(pts=[(60.5, 60.0), (63.0, 68.0), (64.4, 76.0), (64.0, 84.0), (65.0, 92.0), (64.0, 100.0), (60.6, 108.6),
                    (60.6, 108.6), (60.4, 101.0), (60.0, 93.0), (59.0, 85.0), (59.4, 77.0), (58.4, 69.0), (57.4, 62.0)],
               spines=[[(59.4, 62.0), (61.2, 70.0), (61.8, 78.0), (61.6, 86.0), (62.4, 94.0), (62.0, 101.0), (60.8, 108.0)]],
               pink=(96.0, 0.2, 62.0), tips=[(6.0, [(0.0, 3.0, 0.7)])]),
    'NA': dict(pts=[PART, (40.2, 3.8), (32.0, 5.8), (24.4, 10.6), (18.8, 19.0), (15.8, 29.0), (15.0, 38.0), (16.6, 45.0),
                    (18.6, 49.6), (20.3, 53.4), (20.3, 53.4), (20.8, 47.6), (22.4, 42.8), (25.4, 38.8), (30.0, 35.8),
                    (36.0, 33.2), (42.0, 30.2), (47.0, 27.6), (47.2, 20.0), (47.0, 12.0)],
               spines=[[(46.4, 16.0), (41.0, 22.0), (34.0, 27.6), (27.6, 32.6), (23.0, 38.6), (20.6, 45.6), (20.2, 52.6)],
                       [(45.0, 6.0), (37.0, 9.6), (28.6, 14.6), (22.4, 21.6), (18.6, 30.0), (17.0, 38.6), (18.0, 46.0), (19.6, 51.0)]],
               hang=1.0),
}


def lock_poly(P, name):
    L = LOCKS[name]
    return P(spline(L['pts']), L.get('hang', 'fall'))


def lock(cv, P, name):
    """one big lock in the sketch, inside the outline its group already has: its flat shape and, at its point, the pink
    (blonde, peach, rose, pink along the lock's own slant). No strand lines: they read as wires. Its light and shade
    come from the light stage (bust_lit: a ribbon with a belly, a band of light across it)"""
    L = LOCKS[name]
    hang = L.get('hang', 'fall')
    poly = lock_poly(P, name)
    cv.fill(poly, HAIR)

    def inner():
        if L.get('pink'):
            y0, slant, xc = L['pink']
            for dy, col in ((4.0, G1), (6.5, G2), (9.0, PINK)):
                top = [(x, y0 + dy + slant * (x - xc)) for x in range(-14, 98, 2)]
                cv.fill(P(top + [(98.0, 150.0), (-14.0, 150.0)], hang), col)
    cv.inside(poly, inner)
    cv.line(poly, '#8a6026', 0.45 * P.scale, closed=True)


def hair_back(cv, P):
    """behind her: the back of her hair, the two far locks, and the outer near lock (it falls behind her shoulder)"""
    cv.zoom = P.scale
    back = P(spline(HAIR_BACK), 'fall')
    cv.group([(back, HAIR_S)] + [(lock_poly(P, n), HAIR) for n in ('FC', 'FB', 'NC')])
    for n in ('FC', 'FB', 'NC'):
        lock(cv, P, n)
    cv.zoom = 1.0


def hair_front(cv, P):
    """over her face and in front of her near shoulder: the far fringe, the wide near lock, the thin one at her neck,
    the near fringe (loose single hairs read as insect feelers: none)"""
    cv.zoom = P.scale
    cv.group([(lock_poly(P, n), HAIR) for n in ('F2', 'N2', 'NB', 'FA', 'NA')])
    for n in ('F2', 'N2', 'NB', 'FA', 'NA'):
        lock(cv, P, n)
    cv.zoom = 1.0


# ======================================================================================================================
# HER BODY, in the cell's own pixels (128 x 200). One pose is a dict of typed points: the torso's outline, the top on
# it (straps, an open neckline with one natural soft shade, two or three folds pulling from armpit and waist, no marks
# on her chest), her belt and jeans, and her arms as tapered limbs between shoulder, elbow and wrist
# ======================================================================================================================
def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def arm(S, E, W, r=(7.4, 6.5, 4.8)):
    """an arm as tapered limbs with no line across the elbow (one group): a round shoulder, the forearm's swell below
    the elbow"""
    M = lerp(E, W, 0.36)
    return [(oval(S, r[0] + 0.5, r[0] + 0.5), SKIN), (limb(S, E, r[0], r[1]), SKIN),
            (limb(E, M, r[1], r[1] * 0.96), SKIN), (limb(M, W, r[1] * 0.96, r[2]), SKIN)]


def dress(cv, t):
    """her torso and neck, then on them: collarbones, the shade under her chin, her jeans and belt, the one natural soft
    shade in her open neckline, her charcoal top with its straps, two or three folds"""
    for q in t.get('bones', ()):
        cv.stroke(curve(q), 0.3, 0.2, '#d9977c', wm=0.8)
    cv.fill(spline(t['chin_shade']), SHADE)
    cv.shape(spline(t['jeans']), JEANS)
    cv.shape(spline(t['belt']), BELT)
    cv.fill(spline(t['cleft']), SHADE)
    cv.shape(spline(t['top']), TOP)
    for q in t.get('folds', ()):
        cv.stroke(curve(q), 0.2, 0.2, '#4a4860', wm=0.8)


INFO = {}                               # each sketch's own typed measures, for check
SCALE = 1.12                            # her head against the cell: 72 px from crown to chin, 0.36 of the cell's height
CHIN = [(60.4, 78.6), (64.8, 81.0), (69.8, 78.2), (69.2, 82.6), (61.6, 83.4)]


TOP_D = '#1b1924'                       # the top's one soft shade
# THE PICK's head against its body, from the measured table (six of the reference's women, LESSONS): a face of 35-36 px
# at the eyes on shoulders of 75 (98 with the upper arms), chin to crown 64, an iris of 6.6, a neck of 13 that shows
# 7 px in front. Her first head (a face of 53 px on those shoulders) was a doll's. So her whole head with its hair is
# drawn at 71 % of that: a face of 37.5 px, an iris of 7, hair 76 px at its widest, a neck of 14 px that shows 8 to 9
HEAD_A = 0.793                          # the pose's px for one of the head's own (times the frame's 1.2: 0.952)
HEAD_AT = (65.0, 79.6)                  # where the top of her neck is
VIEW_A = (4.6, 0.0, 1.2)                # the pick's frame: its left and top edge in the pose's own px, and how much
                                        # larger it is drawn, so the frame ends just above her near wrist
CHIN_A = [(60.6, 85.4), (64.8, 87.6), (69.8, 85.0), (69.4, 88.4), (62.0, 89.2)]


def arm_outline(S, E, W, r, out=1.0):
    """an arm's outline from its shoulder S, elbow E and wrist W: r = half-widths at the deltoid, the middle of the
    upper arm, above the elbow, the forearm's swell and the wrist. A soft deltoid, the upper arm narrowing to the
    elbow, the elbow a small point outside and a crease inside, the forearm full below the elbow and slim toward the
    wrist. out: +1 when the outside of the bend is to the left of S->E, -1 when to its right"""
    def unit(a, b):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        return ((b[0] - a[0]) / L, (b[1] - a[1]) / L), L
    (ax, ay), La = unit(S, E)
    (bx, by), Lb = unit(E, W)
    oa = (ay * out, -ax * out)          # the upper arm's outside
    ob = (by * out, -bx * out)          # the forearm's outside
    r0, r1, r2, r3, r4 = r

    def at(base, d, t, L, o, w):
        return (base[0] + d[0] * t * L + o[0] * w, base[1] + d[1] * t * L + o[1] * w)
    a, b = (ax, ay), (bx, by)
    mo = (oa[0] + ob[0], oa[1] + ob[1])
    ml = math.hypot(*mo) or 1.0
    mo = (mo[0] / ml, mo[1] / ml)
    elbow = (E[0] + mo[0] * r2 * 1.04, E[1] + mo[1] * r2 * 1.04)
    crease = (E[0] - mo[0] * r2 * 0.80, E[1] - mo[1] * r2 * 0.80)
    return [at(S, a, -0.13, La, oa, r0 * 0.15), at(S, a, -0.08, La, oa, r0 * 0.72), at(S, a, 0.03, La, oa, r0 * 1.0),
            at(S, a, 0.2, La, oa, r0 * 1.08), at(S, a, 0.42, La, oa, r1 * 1.02), at(S, a, 0.64, La, oa, (r1 + r2) / 2),
            at(S, a, 0.84, La, oa, r2 * 1.02), at(S, a, 0.97, La, oa, r2 * 1.0),
            (E[0] + mo[0] * r2 * 0.9, E[1] + mo[1] * r2 * 0.9),
            at(E, b, 0.05, Lb, ob, r3 * 0.9), at(E, b, 0.18, Lb, ob, r3 * 0.99), at(E, b, 0.32, Lb, ob, r3), at(E, b, 0.58, Lb, ob, (r3 + r4 * 1.1) / 2.1),
            at(E, b, 0.82, Lb, ob, r4 * 1.06), at(E, b, 1.0, Lb, ob, r4), at(E, b, 1.14, Lb, ob, r4 * 1.22),
            at(E, b, 1.34, Lb, ob, r4 * 1.5), at(E, b, 1.34, Lb, ob, r4 * 1.5),
            at(E, b, 1.34, Lb, ob, -r4 * 1.3), at(E, b, 1.34, Lb, ob, -r4 * 1.3),
            at(E, b, 1.12, Lb, ob, -r4 * 1.12), at(E, b, 1.0, Lb, ob, -r4),
            at(E, b, 0.78, Lb, ob, -r4 * 1.1), at(E, b, 0.5, Lb, ob, -(r3 + r4) / 2), at(E, b, 0.24, Lb, ob, -r3 * 0.92),
            crease,
            at(S, a, 0.84, La, oa, -r2), at(S, a, 0.6, La, oa, -(r1 + r2) / 2), at(S, a, 0.36, La, oa, -r1),
            at(S, a, 0.12, La, oa, -r0 * 0.94), at(S, a, -0.04, La, oa, -r0 * 0.7)]


# the pick's body, in the pose's own px (the frame draws them 1.2 times larger). From the table: 77 px from deltoid to
# deltoid in the frame (64 here), an upper arm of 16 to 18 (r 7.3 to 6.4 here), a wrist of 8.5. Her neck's sides run in
# a soft curve into her shoulders (the trapezius): no square corner. Her far arm is bent a little and its forearm goes
# behind her hip, so the ground shows between arm and waist
POSE_A = dict(
    torso=[(59.4, 79.0), (59.2, 85.0), (57.8, 88.6), (53.5, 91.6), (46.5, 94.6), (40.0, 98.2), (35.6, 102.0),
           (34.3, 106.0), (34.6, 112.0), (37.5, 119.5), (40.0, 129.0), (43.5, 141.0), (45.5, 152.0), (42.0, 161.0),
           (35.0, 171.0), (31.0, 182.0), (30.0, 192.0), (30.5, 200.0), (30.5, 200.0), (99.5, 200.0), (99.5, 200.0),
           (99.5, 195.0), (98.0, 186.0), (93.0, 174.0), (87.5, 162.0), (85.5, 152.0), (87.0, 141.0), (89.8, 132.0),
           (93.0, 123.0), (95.0, 115.0), (96.4, 109.0), (98.4, 104.0), (98.2, 98.6), (94.0, 93.8), (85.0, 90.6),
           (78.0, 89.0), (73.6, 87.2), (71.6, 83.8), (71.2, 79.0)],
    bones=[[(62.6, 92.2), (55.0, 93.0), (47.0, 96.0)], [(68.6, 91.8), (76.0, 90.9), (85.0, 92.0)]],
    pit=(65.6, 90.4),
    chin_shade=CHIN_A,
    cleft=[(64.2, 109.0), (65.6, 114.0), (64.8, 120.4), (63.4, 114.0)],
    top=[(42.4, 97.0), (49.0, 93.7), (51.5, 104.0), (57.0, 114.0), (64.5, 120.0), (72.0, 115.5), (78.0, 104.0),
         (81.4, 89.8), (88.4, 91.6), (91.6, 99.0), (94.0, 108.0), (94.4, 115.0), (92.6, 123.0), (89.6, 132.0),
         (87.5, 141.0), (86.0, 152.0), (88.0, 162.0), (93.5, 174.0), (98.4, 185.6), (84.0, 185.0), (68.0, 183.0),
         (52.0, 179.0), (36.0, 173.6), (42.4, 161.0), (46.0, 152.0), (44.0, 141.0), (40.5, 129.0), (39.6, 122.4),
         (38.0, 114.0), (39.0, 105.0)],
    folds=[[(44.6, 136.0), (46.8, 144.0), (46.2, 151.0)], [(86.4, 135.0), (85.0, 143.0), (85.8, 150.6)],
           [(45.8, 152.0), (51.6, 154.6), (56.6, 158.6)], [(86.2, 152.6), (80.6, 155.4), (76.6, 159.6)]],
    belt=[(36.0, 173.6), (52.0, 179.0), (68.0, 183.0), (84.0, 185.0), (98.4, 185.6), (99.2, 191.2), (84.0, 190.8),
          (68.0, 188.8), (52.0, 184.8), (34.4, 179.2)],
    jeans=[(34.4, 179.2), (52.0, 184.8), (68.0, 188.8), (84.0, 190.8), (99.2, 191.2), (99.6, 196.0), (99.6, 200.0),
           (99.6, 200.0), (30.4, 200.0), (30.4, 200.0), (30.2, 192.0), (31.2, 184.0)],
    near=dict(S=(39.0, 105.2), E=(13.4, 141.0), W=(31.6, 161.6), r=(7.3, 6.4, 5.2, 5.6, 3.55), out=-1.0),
    far=dict(S=(96.2, 100.0), E=(104.4, 140.6), W=(96.4, 170.0), r=(6.6, 5.7, 4.8, 5.0, 3.4), out=1.0),
    # each breast its own soft round form under the cloth (the light stage): middle, half-width, its upper and its
    # lower half-height, how far it stands out. Natural size
    bust=[dict(c=(53.4, 126.0), rx=10.4, ry=13.0, ry2=8.6, h=5.6), dict(c=(77.0, 124.6), rx=9.6, ry=13.0, ry2=8.6, h=5.4)],
)


def arm_of(a):
    return spline(arm_outline(a['S'], a['E'], a['W'], a['r'], a['out']))


def sketch_a(view=VIEW_A, pixels=False):
    """A, THE PICK: a hand on her hip (the frame ends just above the wrist: a hand that isn't shown can't be wrong), the
    elbow out; the other arm bent a little, its forearm behind her hip. Her weight on the near leg: the near hip up and
    out, the near shoulder down, the near side of her waist pinched and the far side long; her head tilted toward the
    low shoulder. Her top in three planes: light on the upper near chest, a soft shade under each breast, folds pulling
    to the waist; its straps lie over her shoulders"""
    x0, y0, z = view
    cv = Canvas(CW / z, CH / z, z, origin=(x0, y0), ss=1, fine=False) if pixels else Canvas(CW / z, CH / z, 4 * z, origin=(x0, y0))
    P = Place(PIVOT, HEAD_AT, -8.0, HEAD_A)
    t = POSE_A
    far, near = arm_of(t['far']), arm_of(t['near'])
    hair_back(cv, P)
    cv.group([(far, SKIN), (spline(t['torso']), SKIN)])
    # her skin's planes: a light on her near shoulder and along her collarbones, a warm shade down the far arm's inner side
    LIGHT = '#fde6c2'
    for q in ([(36.0, 103.6), (40.5, 99.4), (47.0, 96.0), (49.0, 97.4), (42.0, 101.4), (38.0, 105.6)],
              [(48.0, 94.6), (56.0, 92.4), (61.6, 92.0), (61.0, 93.2), (55.0, 93.8), (48.6, 95.8)],
              [(69.0, 91.6), (77.0, 90.2), (84.0, 91.2), (84.0, 92.4), (77.0, 91.6), (69.4, 92.8)]):
        cv.fill(spline(q), LIGHT)
    dress(cv, t)
    # the top's planes: light on the upper near chest, a soft shade under each breast (two curves that meet lower in
    # the middle); and its straps' thickness
    top = spline(t['top'])

    def planes():
        cv.fill(spline([(42.0, 102.0), (46.6, 106.0), (51.0, 112.0), (54.0, 119.0), (53.0, 125.0), (47.0, 126.6),
                        (42.0, 123.0), (40.0, 114.0)]), TOP_L)
        cv.fill(spline([(42.4, 130.0), (42.4, 130.0), (47.0, 134.6), (54.0, 136.6), (61.0, 135.6), (65.4, 137.6),
                        (65.4, 137.6), (60.0, 140.6), (52.0, 141.0), (45.6, 137.6)]), TOP_D)
        cv.fill(spline([(65.4, 137.6), (65.4, 137.6), (70.0, 135.0), (77.0, 135.6), (84.0, 133.6), (88.6, 129.0),
                        (88.6, 129.0), (85.6, 136.6), (78.6, 140.0), (70.6, 140.0)]), TOP_D)
        for q in t['folds']:
            cv.stroke(curve(q), 0.2, 0.2, TOP_D, wm=1.0)
        for q in ([(43.2, 97.6), (40.6, 104.6), (39.2, 112.0)], [(49.6, 94.6), (52.0, 104.0), (57.4, 113.6)],
                  [(80.8, 90.8), (77.6, 104.0), (72.2, 114.8)], [(87.8, 92.4), (91.0, 99.4), (93.6, 108.0)]):
            cv.stroke(curve(q), 0.5, 0.5, '#4a4860', wm=0.6)
    cv.inside(top, planes)
    cv.line(top, LINE, 0.9, closed=True)
    cv.shape(near, SKIN)
    face(cv, P)
    hair_front(cv, P)
    glasses(cv, P)
    INFO['a'] = dict(torso=t['torso'], tilt=-8.0, sh=((40.0, 98.2), (94.0, 93.8)), view=view, head=HEAD_A,
                     arm=(t['near']['S'], t['near']['E'], t['near']['W'], (7.3, 5.6, 3.55)))
    return cv.done()


def sketch_b():
    """B: her near hand playing with the pink end of the lock that falls in front of her shoulder; her other arm folded
    under, across her waist, its hand at her near side. Her near shoulder a little up, her head tilted toward the hand"""
    cv = Canvas(CW, CH, 4)
    P = Place(PIVOT, (64.0, 77.0), -9.0, SCALE)
    t = dict(
        torso=[(58.5, 88.5), (48.0, 91.0), (37.5, 93.5), (30.5, 98.5), (31.0, 107.0), (35.5, 117.0), (39.0, 128.0),
               (42.0, 141.0), (43.5, 154.0), (41.0, 165.0), (35.0, 177.0), (31.5, 188.0), (31.0, 200.0), (31.0, 200.0),
               (98.0, 200.0), (98.0, 200.0), (98.0, 193.0), (95.5, 181.0), (90.0, 169.0), (85.5, 157.0), (86.0, 145.0),
               (90.5, 133.0), (95.5, 125.5), (96.5, 117.5), (97.0, 111.5), (100.0, 107.5), (100.0, 101.5), (94.5, 96.0),
               (82.0, 91.5), (70.5, 88.0)],
        bones=[[(61.6, 91.4), (54.0, 89.8), (46.0, 90.6)], [(67.6, 91.6), (75.0, 91.2), (84.0, 93.4)]],
        chin_shade=[(x - 1.0, y) for x, y in CHIN],
        cleft=[(63.2, 108.6), (64.6, 113.6), (63.8, 120.0), (62.4, 113.6)],
        top=[(40.5, 92.4), (47.5, 91.2), (50.5, 103.0), (56.0, 113.5), (63.5, 119.6), (71.0, 115.0), (77.0, 104.0),
             (80.5, 92.0), (88.0, 94.0), (92.0, 102.4), (95.0, 110.0), (97.0, 118.5), (96.0, 125.6), (91.0, 133.5),
             (86.5, 145.0), (86.0, 157.0), (90.5, 169.0), (96.0, 181.0), (97.6, 186.0), (82.0, 187.0), (64.0, 187.4),
             (48.0, 186.0), (33.6, 183.4), (41.4, 165.0), (44.0, 154.0), (42.5, 141.0), (39.5, 128.0), (38.6, 121.0),
             (37.0, 111.0), (37.8, 100.8)],
        folds=[[(39.0, 122.6), (43.4, 127.6), (48.6, 130.4)], [(86.2, 157.6), (80.6, 160.4), (76.6, 164.6)]],
        belt=[(33.6, 183.4), (48.0, 186.0), (64.0, 187.4), (82.0, 187.0), (97.6, 186.0), (98.2, 191.6), (82.0, 192.6),
              (64.0, 193.0), (48.0, 191.6), (32.4, 189.0)],
        jeans=[(32.4, 189.0), (48.0, 191.6), (64.0, 193.0), (82.0, 192.6), (98.2, 191.6), (98.2, 200.0), (98.2, 200.0),
               (31.0, 200.0), (31.0, 200.0), (31.2, 193.0)])
    fS, fE, fW = (98.0, 105.5), (102.5, 153.0), (62.0, 163.0)
    hair_back(cv, P)
    cv.group([(oval(fS, 7.4, 7.4), SKIN), (limb(fS, fE, 6.9, 6.1), SKIN), (spline(t['torso']), SKIN),
              (limb((63.4, 75.0), (64.4, 89.0), 5.4, 6.0), SKIN)])
    dress(cv, t)
    # her far forearm across her waist, its hand resting at her near side
    cv.group([(limb(fE, lerp(fE, fW, 0.36), 6.1, 5.8), SKIN), (limb(lerp(fE, fW, 0.36), fW, 5.8, 4.6), SKIN),
              (oval((54.6, 163.0), 6.8, 4.9, -6), SKIN)])
    cv.fill(limb(lerp(fS, fE, 0.5), fE, 5.4, 5.3), SKIN)        # no line across the elbow
    for q in ([(50.4, 161.0), (53.0, 161.6), (55.6, 160.8)], [(50.0, 163.8), (52.8, 164.6), (55.6, 164.0)]):
        cv.stroke(curve(q), 0.2, 0.2, '#d9977c', wm=0.6)
    nS, nE, nW = (34.5, 101.0), (20.0, 152.0), (43.0, 128.5)
    cv.group(arm(nS, nE, nW))
    face(cv, P)
    hair_front(cv, P)
    glasses(cv, P)
    # her hand over the lock: the back of the hand, the lock between her thumb and her first finger, two fingers curled
    cv.group([(limb(nW, (45.6, 123.6), 4.8, 5.0), SKIN), (oval((46.6, 120.6), 5.2, 5.8, 30), SKIN),
              (limb((46.0, 115.6), (51.4, 114.0), 2.1, 1.7), SKIN), (limb((48.6, 117.6), (53.6, 118.6), 2.2, 1.8), SKIN),
              (limb((49.6, 121.6), (53.4, 123.6), 2.1, 1.8), SKIN), (limb((49.0, 125.0), (52.0, 127.4), 2.0, 1.7), SKIN)])
    for q in ([(47.6, 119.4), (50.6, 120.2)], [(48.0, 123.0), (50.8, 124.6)]):
        cv.stroke(q, 0.3, 0.2, '#d9977c')
    INFO['b'] = dict(torso=t['torso'], tilt=-9.0, sh=((37.5, 93.5), (94.5, 96.0)), arm=(nS, nE, nW, (7.4, 6.5, 4.8)))
    return cv.done()


def sketch_c():
    """C: both thumbs in her back pockets, her shoulders back and her chest open, her elbows out behind her; her head
    tilted the other way"""
    cv = Canvas(CW, CH, 4)
    P = Place(PIVOT, (64.0, 77.0), 7.0, SCALE)
    t = dict(
        torso=[(58.0, 88.5), (47.0, 93.0), (36.0, 97.1), (28.6, 102.5), (29.6, 110.0), (34.6, 118.0), (38.4, 128.0),
               (41.4, 141.0), (42.6, 154.0), (40.0, 166.0), (33.6, 179.0), (30.6, 190.0), (30.4, 200.0), (30.4, 200.0),
               (98.0, 200.0), (98.0, 200.0), (98.0, 192.0), (95.6, 180.0), (89.6, 167.0), (85.6, 155.0), (87.0, 142.0),
               (91.6, 130.0), (95.0, 121.6), (96.4, 114.0), (99.6, 107.6), (100.4, 100.5), (93.0, 94.9), (82.0, 91.0),
               (70.0, 88.4)],
        bones=[[(61.4, 91.8), (53.0, 91.6), (45.0, 93.8)], [(67.4, 91.4), (75.0, 90.4), (83.6, 92.2)]],
        chin_shade=[(x + 0.4, y) for x, y in CHIN],
        cleft=[(63.8, 108.0), (65.0, 113.0), (64.2, 119.4), (62.8, 113.0)],
        top=[(39.6, 95.9), (46.6, 93.4), (50.0, 103.0), (56.0, 113.0), (64.0, 119.0), (71.6, 114.0), (77.0, 103.0),
             (80.0, 90.4), (87.4, 92.5), (91.6, 100.6), (94.4, 110.6), (96.6, 118.0), (95.4, 122.0), (92.0, 130.0),
             (87.4, 142.0), (86.0, 155.0), (90.0, 167.0), (96.0, 180.0), (97.6, 185.6), (82.0, 187.0), (64.0, 187.4),
             (48.0, 186.4), (33.0, 184.0), (40.4, 166.0), (43.0, 154.0), (41.8, 141.0), (38.8, 128.0), (38.0, 121.0),
             (36.0, 113.0), (36.8, 104.4)],
        folds=[[(38.6, 123.0), (43.0, 127.6), (48.0, 130.0)], [(94.6, 123.0), (90.0, 127.0), (85.0, 129.6)],
               [(43.0, 154.6), (49.0, 157.6), (54.0, 161.4)]],
        belt=[(33.0, 184.0), (48.0, 186.4), (64.0, 187.4), (82.0, 187.0), (97.6, 185.6), (98.2, 191.2), (82.0, 192.6),
              (64.0, 193.0), (48.0, 192.0), (31.8, 189.6)],
        jeans=[(31.8, 189.6), (48.0, 192.0), (64.0, 193.0), (82.0, 192.6), (98.2, 191.2), (98.2, 200.0), (98.2, 200.0),
               (30.6, 200.0), (30.6, 200.0), (30.6, 194.0)])
    nS, nE, nW = (33.0, 104.5), (13.0, 147.0), (31.0, 181.0)
    fS, fE, fW = (96.0, 102.0), (115.0, 141.0), (98.0, 180.0)
    hair_back(cv, P)
    cv.group([(limb(nE, nW, 6.5, 4.8), SKIN), (limb(fE, fW, 6.2, 4.6), SKIN)])
    cv.group([(oval(nS, 7.8, 7.8), SKIN), (limb(nS, nE, 7.4, 6.5), SKIN), (oval(fS, 7.5, 7.5), SKIN),
              (limb(fS, fE, 7.0, 6.2), SKIN), (spline(t['torso']), SKIN), (limb((64.6, 75.0), (64.2, 89.0), 5.4, 6.0), SKIN)])
    cv.fill(limb(nE, lerp(nE, nW, 0.45), 5.7, 5.0), SKIN)        # no line across either elbow
    cv.fill(limb(fE, lerp(fE, fW, 0.45), 5.4, 4.8), SKIN)
    dress(cv, t)
    face(cv, P)
    hair_front(cv, P)
    glasses(cv, P)
    INFO['c'] = dict(torso=t['torso'], tilt=7.0, sh=((36.0, 97.1), (93.0, 94.9)), arm=(nS, nE, nW, (7.4, 6.5, 4.8)))
    return cv.done()


SKETCHES = {'a': sketch_a, 'b': sketch_b, 'c': sketch_c}


# ======================================================================================================================
# THE FACE ALONE, at 8 times: her head a little tilted, on her neck and shoulders, in her top
# ======================================================================================================================
def face_sheet(k=8):
    cv = Canvas(86, 106, k, origin=(-3, 0))
    P = Place(PIVOT, (PIVOT[0], PIVOT[1] + 1), -6.0)
    hair_back(cv, P)
    cv.group([(spline([(8.0, 106.0), (8.0, 106.0), (9.0, 96.0), (13.6, 88.0), (22.0, 83.4), (31.0, 80.0), (38.0, 78.0),
                       (45.0, 78.0), (52.0, 79.6), (61.0, 82.4), (68.6, 86.6), (72.6, 95.0), (73.0, 106.0), (73.0, 106.0)]), SKIN),
              (limb((40.4, 64.0), (40.8, 78.0), 5.0, 5.6), SKIN)])
    cv.fill(spline([(35.4, 68.6), (40.0, 70.8), (45.6, 68.0), (45.0, 72.0), (36.8, 73.0)]), SHADE)
    for s_ in ([(38.4, 81.4), (32.0, 81.0), (25.0, 83.0)], [(43.4, 81.4), (50.0, 80.8), (57.0, 82.4)]):
        cv.stroke(curve(s_), 0.3, 0.2, '#d9977c', wm=0.8)
    cv.fill(spline([(40.6, 93.0), (41.8, 97.0), (41.2, 102.4), (40.0, 97.0)]), SHADE)
    cv.shape(spline([(20.6, 84.0), (26.0, 82.0), (28.6, 90.0), (33.6, 98.0), (41.0, 103.0), (48.0, 99.0), (52.6, 90.0),
                     (55.0, 81.8), (60.6, 82.6), (64.0, 90.0), (66.6, 98.0), (68.0, 106.0), (68.0, 106.0), (14.0, 106.0),
                     (14.0, 106.0), (15.6, 98.0), (17.6, 90.6)]), TOP)
    face(cv, P)
    hair_front(cv, P)
    glasses(cv, P)
    return cv.done()


def sheet(out, quiet=False):
    os.makedirs(out, exist_ok=True)
    face_sheet().save(os.path.join(out, 'face.png'))
    ims = []
    for name in sorted(SKETCHES):
        im = SKETCHES[name]()
        im.save(os.path.join(out, 'sketch_%s.png' % name))
        ims.append(im)
    ims[0].resize((CW, CH), Image.LANCZOS).save(os.path.join(out, 'sketch_a_1x.png'))
    for tag, k in (('', 1), ('_1x', 4)):
        tiles = [i if k == 1 else i.resize((i.width // k, i.height // k), Image.LANCZOS) for i in ims]
        pad = 16 // (1 if k == 1 else 2)
        sh = Image.new('RGB', (sum(t.width for t in tiles) + pad * (len(tiles) + 1), tiles[0].height + 2 * pad), '#2c2a32')
        x = pad
        for t in tiles:
            sh.paste(t, (x, pad))
            x += t.width + pad
        sh.save(os.path.join(out, 'sketches%s.png' % tag))
    if not quiet:
        print('wrote', out, sorted(os.listdir(out)))


def beside(out, sheet6x, boxes=((340, 25, 540, 325), (335, 360, 520, 655))):
    """the pick at bust size beside two frames of her walking sprite (cut from a 6x sheet of the sprites, which is not
    this tool's: the picture is a look, not part of the folder's check): above at 1x with the sprite at 3x, below at 2x
    with the sprite at 6x"""
    a = sketch_a()
    sp = Image.open(sheet6x).convert('RGB')
    frames = [sp.crop(b) for b in boxes]
    rows = []
    for k in (1, 2):
        tiles = [a.resize((CW * k, CH * k), Image.LANCZOS)] + [f.resize((f.width * k // 2, f.height * k // 2), Image.NEAREST) for f in frames]
        row = Image.new('RGB', (sum(t.width for t in tiles) + 12 * (len(tiles) + 1), max(t.height for t in tiles) + 24), '#2c2a32')
        x = 12
        for t in tiles:
            row.paste(t, (x, 12 + (row.height - 24 - t.height)))
            x += t.width + 12
        rows.append(row)
    sh = Image.new('RGB', (max(r.width for r in rows), sum(r.height for r in rows)), '#2c2a32')
    y = 0
    for r in rows:
        sh.paste(r, (0, y))
        y += r.height
    os.makedirs(out, exist_ok=True)
    sh.save(os.path.join(out, 'a_beside_sprite.png'))
    print('wrote', os.path.join(out, 'a_beside_sprite.png'), sh.size)


# the sketch's colours as the bust's letters (bust_mae3.py's palette)
LETTER = {GROUND: '.', LINE: 'o', '#8a6026': 'A', HAIR: 'D', HAIR_L: 'E', HAIR_S: 'C', HAIR_D: 'B', G1: 'm', G2: 'h',
          PINK: 't', PINK_L: 'u', '#9a2c68': 's', SKIN: '3', SHADE: 'b', FLUSH: 'q', '#fde6c2': '4', '#fbdcbf': '4',
          '#d9977c': '2', '#c98468': '2', '#b77a62': 'c', '#6a3a2c': 'a', TOP: 'R', TOP_L: 'S', TOP_D: 'Q', '#4a4860': 'T',
          WHITE: 'W', '#c9d3cf': 'w', IRIS0: 'i', IRIS1: 'j', IRIS2: 'e', FRAME: 'k', LASH: 'l', BROW: 'n',
          LIP: 'f', LIP2: 'x', LIP_L: 'z', LIP_D: 'y', JEANS: 'H', BELT: 'G'}


def letters():
    """the pick's big shapes as letters, 200 rows of 128: the sketch turned into pixels with hard edges and no
    smoothing. This is where the hand pass starts (bust_mae3.py holds the grid after it); it is not drawn again"""
    im = sketch_a(pixels=True)
    assert im.size == (CW, CH), im.size
    px = im.load()
    rows = []
    for y in range(CH):
        row = ''
        for x in range(CW):
            h = '#%02x%02x%02x' % px[x, y]
            row += LETTER[h]
        rows.append(row)
    return rows


def beside_refs(out_png, refs, k=4):
    """the pick at k times the bust's own size beside reference busts at the same scale (paths given; a study picture
    for the coordinator, written wherever out_png says: never into the repository)"""
    a = sketch_a().resize((CW * k, CH * k), Image.LANCZOS)
    tiles = [a]
    for p in refs:
        r = Image.open(p).convert('RGBA')
        r = r.crop(r.getbbox())
        g = Image.new('RGBA', r.size, GROUND)
        g.alpha_composite(r)
        tiles.append(g.convert('RGB').resize((r.width * k, r.height * k), Image.NEAREST))
    H = max(t.height for t in tiles)
    sh = Image.new('RGB', (sum(t.width for t in tiles) + 16 * (len(tiles) + 1), H + 32), GROUND)
    x = 16
    for t in tiles:
        sh.paste(t, (x, 16 + H - t.height))
        x += t.width + 16
    sh.save(out_png)
    print('wrote', out_png, sh.size)


def measures(name):
    """a sketch's own numbers, in the same terms as MEASURES"""
    d = INFO[name]
    head = (max(y for _, y in FACE) - 3.0) * SCALE
    fw = (max(x for x, _ in FACE) - min(x for x, _ in FACE)) * SCALE
    span = lambda e: (max(x for x, _ in e['upper']) - min(x for x, _ in e['upper'])) * SCALE
    eh = (max(y for _, y in EYE_N['lower']) - min(y for _, y in EYE_N['upper'])) * SCALE
    T = d['torso']
    width = lambda y0, y1, f: f([max(x for x, y in T if y0 <= y <= y1) - min(x for x, y in T if y0 <= y <= y1)])
    left = lambda y0, y1: [(x, y) for x, y in T if y0 <= y <= y1 and x < 64]
    right = lambda y0, y1: [(x, y) for x, y in T if y0 <= y <= y1 and x > 64]
    waist = min(x for x, _ in right(140, 166)) - max(x for x, _ in left(140, 166))
    hips = max(x for x, _ in right(176, 199)) - min(x for x, _ in left(176, 199))
    sh = max(x for x, _ in right(92, 110)) - min(x for x, _ in left(95, 112))
    ls, rs = d['sh']                    # the tops of her two shoulders
    S, E, W, r = d['arm']
    return {
        'head / figure height': head * d.get('view', (0, 0, 1.0))[2] / CH, 'face width / head': fw / head,
        'eye width / face width': span(EYE_N) / fw, 'eye height / face width': eh / fw,
        'eye line, crown to chin': (EYE_N['iris'][1] - 3.0) * SCALE / head,
        'mouth / face width': (50.6 - 40.0) * SCALE / fw, 'chin / face width': (47.6 - 39.4) * SCALE / fw,
        'neck width / head': 11.4 / head, 'shoulders / head': sh / head, 'waist / head': waist / head,
        'hips / head': hips / head, 'arm at shoulder / head': 2 * r[0] / head, 'arm at elbow / head': 2 * r[1] / head,
        'arm at wrist / head': 2 * r[2] / head, 'hand / head': 22.0 / head, 'head tilt, degrees': abs(d['tilt']),
        'shoulder tilt, degrees': abs(math.degrees(math.atan2(rs[1] - ls[1], rs[0] - ls[0]))),
    }


def check(judge_dir=JUDGE):
    import tempfile, filecmp
    bad = 0
    have = os.path.join(judge_dir, FOLDER)
    with tempfile.TemporaryDirectory() as tmp:
        sheet(tmp, quiet=True)
        ms = {n: measures(n) for n in sorted(SKETCHES)}
        print('%-26s %9s   %s' % ('', 'reference', '   '.join('sketch %s' % n for n in sorted(ms))))
        for k, (ref, rng) in MEASURES.items():
            vals = [ms[n][k] for n in sorted(ms)]
            fmt = '%8.0f' if 'degrees' in k else '%8.2f'
            print('%-26s %9s   %s   (%s)' % (k, (fmt % ref).strip(), '   '.join(fmt % v for v in vals), rng))
        if not os.path.isdir(have):
            print('rebuilt %d files; no %s to compare with' % (len(os.listdir(tmp)), have))
        else:
            mine = sorted(os.listdir(tmp))
            diff = [x for x in mine if not os.path.exists(os.path.join(have, x))
                    or not filecmp.cmp(os.path.join(tmp, x), os.path.join(have, x), shallow=False)]
            extra = [x for x in os.listdir(have) if x not in mine and x not in ('brief.txt', 'a_beside_sprite.png')]
            print('%s: %d files rebuilt, %s' % (FOLDER, len(mine), 'all the same byte for byte' if not diff and not extra
                                                else 'DIFFERENT %s, not rebuilt %s' % (diff, extra)))
            bad += len(diff) + len(extra)
    print('sketch check:', 'clean' if not bad else '%d problems' % bad)
    return bad


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    if cmd == 'sheet':
        sheet(sys.argv[2] if len(sys.argv) > 2 else os.path.join(JUDGE, FOLDER))
    elif cmd == 'check':
        sys.exit(1 if check(sys.argv[2] if len(sys.argv) > 2 else JUDGE) else 0)
    elif cmd == 'beside':
        beside(sys.argv[2], sys.argv[3])
    elif cmd == 'refs':
        beside_refs(sys.argv[2], sys.argv[3:])
    elif cmd == 'letters':
        with open(sys.argv[2], 'w') as f:
            f.write('\n'.join(letters()) + '\n')
        print('wrote', sys.argv[2])
