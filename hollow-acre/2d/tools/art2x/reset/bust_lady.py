#!/usr/bin/env python3
"""WHAT THE WOMEN'S BUSTS SHARE, on the brush box (bust_men.Fig) and the arm sheet (bust_arms.py): the even head, front on, with a narrow
round chin and both eyes on one row; the body under the clothes; the faces out of typed grids. Every woman is her own person by her
brows, eyes, nose, mouth, freckles, colours and hair (bust_caitlyn.py, bust_june.py, bust_nell.py, bust_iris.py).

  Lady(ramps, mid, inner, gain)   the box, with .keep (a place later forms leave free) and .ends (a lock's dyed end)
  head(f, on)                     the bare head with its soft lights
  f.mass, f.wedge                 hair as big masses with dark wedges and one broken light (not ropes with a line round each)
  hairline(f, mat, strands)       the round hairline 32 px down and short strands falling in front of the brow
  torso(f)                        neck, shoulders and trunk of skin, the chin's shadow, the collarbones, a soft neckline
  features(f, look, W)            eyes, brows, nose, mouth, cheeks, freckles from the dict W (see FEAT)
  eyes(rows)                      the near eye typed once -> the pair: the far one turned over, its iris with the light on the same side
"""
import os
import sys

import numpy as np
from scipy import ndimage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_arms as A  # noqa: E402
from bust_kit import C, both, hexc  # noqa: E402
from bust_men import MOODS, Fig, along, curve, spline, tube  # noqa: E402

HEAD = both([(64, 28), (52, 31), (46, 42), (44, 54), (45, 64), (48, 71), (54, 78), (60, 82), (64, 82.4)])
SL, SR = (31.2, 105.4), (97.0, 103.0)                      # the shoulder joints: the one over the hip she stands on hangs lower
TORSO = [(57, 80), (56.6, 90), (51, 95.6), (42, 98.6), (34, 101), (28.6, 105.6), (32, 113), (38, 120), (42, 127), (41.6, 134), (43, 142), (45.4, 149), (45.6, 154), (43.4, 161), (39.6, 168), (36.4, 176),
         (34.6, 185), (34.8, 195), (36, 206), (36, 206), (90, 206), (90, 206), (91, 197), (90, 187), (87.4, 177), (84.6, 167), (83.4, 158), (84.6, 149), (87.4, 140), (89, 131), (88, 122), (92, 113),
         (98, 105), (94.6, 98.4), (85.4, 95), (76, 92), (71.6, 88), (71, 80)]
MID = dict(skin=4.1)
GAIN = dict(skin=3.4)
BODY = ['torso', 'top', 'armL', 'armR', 'sleeveL', 'sleeveR']


class Lady(Fig):
    """the box, and a place that is kept free of what is drawn next (shoulders the hair falls behind)"""
    keep = None
    lean = 0.0                                                                # the head leans as a whole, in degrees about the neck (+: crown to the right)
    PIVOT = (64.0, 84.0)
    build = None                                                              # her own build: (x, y) -> (x, y) as typed, for the body and all she wears and holds

    def _lean(self, p):
        a = np.radians(self.lean)
        x, y = p[0] - self.PIVOT[0], p[1] - self.PIVOT[1]
        return (self.PIVOT[0] + x * np.cos(a) - y * np.sin(a), self.PIVOT[1] + x * np.sin(a) + y * np.cos(a))

    def _o(self, pts):
        pts = super()._o([self.build(*p[:2]) for p in pts] if self.build else pts)
        return [self._lean(p) for p in pts] if self.lean else pts

    def glow(self, on, c, rx, ry, d, rot=0.0):
        c = self.build(*c) if self.build else c
        if self.lean:
            x, y = self._lean((c[0] + self.at[0], c[1] + self.at[1]))
            c, rot = (x - self.at[0], y - self.at[1]), rot + self.lean
        super().glow(on, c, rx, ry, d, rot)

    DARK = ('black', 'knit', 'slacks', 'slate', 'top')

    def render(self):
        """the outline of black clothes is blue black: a brown one looks like piping"""
        im = super().render()
        outer = self.lines()[0]
        near = ndimage.distance_transform_edt(~((self.own >= 0) & ~outer), return_distances=False, return_indices=True)
        dark = np.isin(self.mat[tuple(near)], [self.mats.index(m) for m in self.DARK if m in self.mats])
        im[outer & dark, :3] = (13, 14, 26)
        return im

    def _put(self, name, m, *a):
        return super()._put(name, m & ~self.keep if self.keep is not None else m, *a)

    def ends(self, name, pts, t0, mats=('melt1', 'melt2', 'pink'), step=0.075, ph=0.0):
        """a lock's dyed end: the colour grows out of the strands, each a little earlier or later than the next"""
        P = curve(self._o(pts))
        d, t, sd = along(P, self.X, self.Y)
        tt = t + 0.04 * np.sin(d * sd * 1.25 + ph)
        for i, m in enumerate(mats):
            q = self.where(name) & (tt > t0 + i * step)
            self.mat[q] = self.mats.index(m)

    # ---- hair: one mass a side with its own typed outline, no line inside it but where a lock really lies over another;
    #      dark wedges run up from the tips and down from the parting, one broken light goes across
    def mass(self, name, outline, lower=0.0, on=(), mat='hair', k=0.45):
        return self.form(name, spline(outline), mat, k=k, group='hair', lower=lower, cast=((1, 1, 1.0), (2, 2, 0.6)), cast_on=list(on))

    def wedge(self, on, pts, w, d=1.6, soft=0.2):
        """a dark wedge (d < 0: a light one) along pts, w its half widths: it opens at one end and runs out at the other"""
        self.val -= np.where(self.where(on), d * self.cover([tube(self._o(pts), w)], soft), 0)

    def behind(self, names, neck=((40, 60), (88, 60), (88, 90), (78, 92), (52, 92), (40, 90))):
        """from here on the hair falls behind these forms (not behind the neck)"""
        self.keep = self.where(names) & ~(self.cover([[(x + self.at[0], y + self.at[1]) for x, y in neck]]) >= 0.5)


def head(f, on=('torso', 'top'), outline=HEAD, cheek=0.4):
    f.form('face', spline(outline), 'skin', k=0.25, cast=((0, 2, 0.8), (0, 4, 0.6)), cast_on=list(on))
    f.glow('face', (58, 45), 12, 11, 0.3)                                      # the forehead, soft
    f.glow('face', (52.6, 69), 6.5, 5.5, cheek)
    f.plane('face', [(80, 40), (87, 40), (87, 70), (77, 80), (67, 84.4), (72, 78), (77.6, 70), (80, 58)], -1.0, 1.0)
    f.plane('face', [(44, 58), (46.6, 66), (53, 76), (60, 82), (56, 83), (44, 72)], -0.6, 0.8)


STRANDS = (('hS1', [(70, 24), (63, 28), (57, 34), (54.4, 42)], (1.4, 2.8, 2.3, 0)), ('hS2', [(68, 24), (74, 28), (78.4, 34), (80.4, 42)], (1.2, 2.6, 2.1, 0)), ('hS3', [(69, 25), (66.4, 31), (66.6, 38.6)], (1.2, 1.9, 0)))


def hairline(f, mat='hair', strands=STRANDS):
    f.form('hLine', spline([(45, 52), (43, 34), (52, 25), (66, 23), (80, 25), (86, 34), (85, 52), (81, 42.6), (75, 36), (66, 33.4), (57, 35.4), (50.4, 41.6)]), mat, k=0.3, lower=1.3, cast=((0, 1, 1.1), (0, 2, 0.6)), cast_on='face')
    for n, p, w in strands:
        f.lock(n, p, w, mat, light=(0.45, 0.2, 0.9), root=0.6, tip=0.2, cast=((1, 1, 1.0),), cast_on=['face', 'hLine'])


def torso(f, outline=TORSO, neckline=True):
    f.form('torso', spline(outline), 'skin', k=0.45)
    f.plane('torso', [(55, 78), (73, 78), (73, 90), (69, 95), (64, 92), (58, 88)], -1.6, 1.0)
    f.plane('torso', [(55, 78), (73, 78), (73, 86), (66, 87.4), (57, 84)], -0.9, 0.8)
    f.fold('torso', [(61, 99.4), (54, 99.6), (46, 101.6), (37, 105)], w=3, d=1.2, lip=0.8, ends=(0.1, 0.4))
    f.fold('torso', [(67.4, 98.4), (75, 96.8), (83, 97.4), (92, 100)], w=3, d=1.2, lip=0.8, side=1, ends=(0.1, 0.4))
    f.glow('torso', (64.4, 99.6), 2.4, 3, -1.0)
    if neckline:                                                              # the light from the upper left over the whole chest, one short soft shadow
        f.glow('torso', (54, 109), 11, 9, 0.7, rot=-20)
        f.plane('torso', [(62.8, 111), (65.2, 111), (67, 119), (66.4, 127), (62, 127), (61, 119)], -1.0, 0.8)
        f.plane('torso', [(63.2, 115), (64.8, 115), (65, 127), (63, 127)], -1.0, 0.4)


IRIS_ = set('defgH')


def eyes(rows):
    far = []
    for r in rows:
        i = [k for k, c in enumerate(r) if c in IRIS_]
        q = r[::-1]
        if i:
            a, b = i[0], i[-1] + 1
            n = len(r)
            q = q[:n - b] + r[a:b] + q[n - a:]
        far.append(q)
    return rows, far


# letters. eye: L lashes, l the lower lid's line, W w white, d e f g the iris from dark to light, H its light, t s S the lid's skin, m the lower lid
# brow: b c;  mouth: o the line, r the upper lip, p the lower lip, h its light, s the shade under it, Z teeth, M q inside
FEAT = dict(eye=dict(L='#26141c', l='#7a4048', W='#fffaf2', w='#d6c6cc', H='#ffffff', m='#b8705f', s='#c98a86', t='#dba28f', S='#e2a98e'),
            mouth=dict(o='#8a3440', r='#c4575f', p='#e58a86', h='#fbc9bd', s='#d18c74', Z='#f7e8dc', M='#4e1722', q='#c4575f'))
NOSE = [(63, 64, '5'), (63, 65, '5'), (63, 66, '5'), (65, 66, '2'), (65, 67, '2'), (62, 69, '2'), (63, 70, '1'), (64, 70, '2'), (65, 70, '1'), (66, 69, '2')]


def features(f, look, W):
    """W: iris (d e f g), brow (b c), EYES, BROWS (row, rows[, dx]), MOUTH (x, row, rows), and as wanted: eye, mouth (colours), nose, blush (two
    colours), cheek (its row), freckles [(x, y)], freckle (colour), lines [(x, y, tone)] (a fold of age), x (the near eye's column, 47)"""
    sk = f.ramps['skin']
    ep = dict(FEAT['eye'], **W.get('eye', {}))
    ep.update(zip('defg', W['iris']))
    mp = dict(FEAT['mouth'], **W.get('mouth', {}))
    mp['s'] = sk[2]
    x0 = W.get('x', 47)
    warm = look in ('warm', 'laughing')

    def dots():
        c = C()
        for x, y in W.get('freckles', ()):
            c.px(x, y, W.get('freckle', sk[2]))
        put(f, c, (64, 66), whole=False)
    dots()
    if W.get('blush') and look != 'afraid':
        b0, b1 = W['blush']
        y = W.get('cheek', 66) - warm
        for x in (48, 75):
            c = C()
            for i in range(5):
                c.px(x + i, y, b1)
                if 0 < i < 4:
                    c.px(x + i, y - 1, b0)
                    c.px(x + i, y + 1, b0)
            put(f, c, (x + 2, y))
        dots()
    a, b = W['EYES'][look]
    for x, q in ((x0, a), (129 - x0 - len(a[0]), b)):
        c = C()
        c.grid(x, W.get('row', 49), q, ep)
        put(f, c, (x + 6, 54))
    bp = dict(zip('bc', W['brow']))
    y, rows = W['BROWS'][look][:2]
    dx = W['BROWS'][look][2] if len(W['BROWS'][look]) > 2 else 0
    for x, fl in ((x0 + dx, False), (129 - x0 - dx - len(rows[0]), True)):
        c = C()
        c.grid(x, y, rows, bp, flip=fl)
        put(f, c, (x + len(rows[0]) / 2 - 0.5, 46), step=1)
    c = C()
    for x, y, k in W.get('nose', NOSE):
        c.px(x, y, sk[int(k)] if len(k) == 1 else k)
    put(f, c, (64, 67))
    c = C()
    for x, y, k in W.get('lines', []):
        c.px(x, y, sk[int(k)] if len(k) == 1 else k)
    put(f, c, (64, 66), whole=False)
    x, y, rows = W['MOUTH'][look]
    c = C()
    c.grid(x, y, rows, mp)
    put(f, c, (x + len(rows[0]) / 2 - 0.5, 74))


def leaned(f, a, at, step=0, whole=True):
    """a typed grid carried along with the leaning head. The part goes as one piece with its middle `at` (an eye keeps its drawing); step: this
    many px of tilt within it, taken in its middle (a mouth, a brow); whole=False: every pixel for itself (freckles, folds)"""
    if f.lean:
        k = np.tan(np.radians(f.lean))
        out = np.zeros_like(a)
        cx, cy = f._lean(at)
        mx, my = int(np.floor(cx - at[0] + 0.5)), cy - at[1]
        n = step * (abs(k) > 0.03) * np.sign(k)                             # half of it up on one side, half down on the other
        for y, x in zip(*np.nonzero(a[..., 3])):
            if whole:
                dy = my + n * (0.5 if x > at[0] else -0.5)
                x2, y2 = x + mx, y + int(np.floor(dy + 0.5))
            else:
                x2, y2 = (int(np.floor(v + 0.5)) for v in f._lean((x, y)))
            out[y2, x2] = a[y, x]
        a = out
    return np.roll(a, int(f.at[1]), 0)


def put(f, c, at, step=0, whole=True, on='face'):
    src = leaned(f, c.a, at, step, whole)
    m = (src[..., 3] > 0) & f.where(on)
    f.over[m], f.on[m] = src[m][:, :3], True


def brow_over(f, look, W, on):
    """the near brow once more where a fringe lies over it: it is seen through the strands"""
    c = C()
    y, rows = W['BROWS'][look][:2]
    dx = W['BROWS'][look][2] if len(W['BROWS'][look]) > 2 else 0
    c.grid(W.get('x', 47) + dx, y, rows, dict(zip('bc', W['brow'])))
    put(f, c, (W.get('x', 47) + dx + len(rows[0]) / 2 - 0.5, 46), step=1, on=on)


def dummy(f):
    """the bare stage: a plain gray tank top, the shoulders free"""
    f.dye('torso', [(47.4, 80), (48.6, 98), (52, 107), (58, 112.4), (64, 113.6), (70, 112), (75.4, 106), (78.4, 96), (79.4, 80), (84.4, 80), (85.6, 98), (88, 107), (92.6, 114), (112, 120), (112, 212), (18, 212), (18, 120), (36, 117), (40.6, 109), (42.8, 98),
                    (42.6, 80)], 'gray')


def six(bust, wear):
    """the six faces of a sheet; black clothes wear no half smile: their first face is the worried one"""
    return np.concatenate([bust('worried' if wear == 'mourning' and m == 'neutral' else m, wear) for m in MOODS], axis=1)


def night(a, lift=(), skin=()):
    """moonlight: her skin keeps some of its warmth, and a thin cold edge runs along what looks up and left"""
    from bust_kit import moon
    o = moon(a, .75, [(c, (15, 3, -9)) for c in skin[1:]] + list(lift))
    m = a[..., 3] > 0
    up = np.zeros_like(m)
    up[1:, 1:] = m[:-1, :-1]
    edge = m & ~up
    rim = np.zeros_like(m)
    rim[1:, 1:] = edge[:-1, :-1]
    rim &= m & ~edge
    rim[150:] = False
    t = o[..., :3].astype(float)
    t[rim] += (6, 14, 28)
    o[..., :3] = np.clip(np.rint(t), 0, 255)
    return o


def rot(pts, deg, c=(64, 30)):
    a = np.radians(deg)
    return [(c[0] + (x - c[0]) * np.cos(a) - (y - c[1]) * np.sin(a), c[1] + (x - c[0]) * np.sin(a) + (y - c[1]) * np.cos(a)) for x, y in pts]


def mirror(pts, c=64.0):
    return [(2 * c - x, y) for x, y in pts]
