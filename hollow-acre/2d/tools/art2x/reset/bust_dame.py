#!/usr/bin/env python3
"""bust_dame.py: WHAT THE GROWN WOMEN'S BUSTS SHARE (Maud, Ida, Cora, Tess and the women of the train), on the box of bust_gent.Man: the body stands a quarter
turned (f.chest), the head a little (f.head), the eyes stay level and of one size.

  Dame(ramps, mid, inner, gain)      the box
  neck(f, pts), head(f, D, look, on) the neck with the jaw's shade on it; the bare head, its soft planes, eyes, brows, nose, mouth and years out of D
  arm(f, side, S, E, W, mat, r ..)   one sleeve (bust_gent.sleeve) with a cuff
  palm, fist_on                      hands in the picture's own pixels (bust_fists.slab, fin)
  six(build, wear), night(a, ..)     the sheet, the moonlight
D: deg (+ she looks to the right of the picture), jaw (half outline), iris, brow, mouth (colours), EYES (six grids of the near eye, 13 wide), BROWS, MOUTH, nose, lines,
freckles, blush, ey (first row of the eye grid), my (first row of the mouth grid)
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bust_fists as K  # noqa: E402
import bust_gent as G  # noqa: E402
import bust_lady as W  # noqa: E402
import bust_trim as T  # noqa: E402
from bust_kit import both  # noqa: E402,F401
from bust_men import CH, CW, MOODS, oval, rgb, spline, tube  # noqa: E402,F401


class Dame(G.Man):
    cloth = 'soft'
    lamp = None                                               # what a flame in her hand lights (lit()): by day a little of it, at night most (night(.., lit))

    def render(self):
        a = super().render()
        return a if self.lamp is None else shine(a, a, self.lamp * self.lampday)

    lampday = 0.5


def sd(f):
    return (f.head_deg > 0) - (f.head_deg < 0)


def mx(f):
    """typed for a head that looks to the right; for the other way it is turned over"""
    return (lambda x: x) if f.head_deg >= 0 else (lambda x: 128 - x)


def stamp(f, rows, cx, cy, pal, on, flip=False, drop=(), lv=None):
    """a typed grid as one piece, its middle carried to where the turned head has it"""
    x, y = f._o([(cx, cy)])[0]
    if lv is not None:
        y = f._o([(64, lv)])[0][1] + cy - lv
    rows = [r[::-1] if flip else r for r in rows]
    rows = [''.join(c for i, c in enumerate(r) if i not in drop) for r in rows]
    x0, y0 = int(np.floor(x - len(rows[0]) / 2 + 0.5)), int(np.floor(y - len(rows) / 2 + 0.5))
    ok = f.where(on)
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c not in '.-' and 0 <= y0 + j < CH and 0 <= x0 + i < CW and ok[y0 + j, x0 + i]:
                f.over[y0 + j, x0 + i], f.on[y0 + j, x0 + i] = rgb(pal[c]), True
    return x0, y0


def lit(f, src, parts, R=64.0, near=8.0):
    """a flame at src: every part is lit along the edge that looks to it. parts: (names, how deep the light lies on it in px, how strong). A map 0 to 1, in four steps"""
    ys, xs = np.mgrid[0:CH, 0:CW]
    dx, dy = src[0] - xs - 0.5, src[1] - ys - 0.5
    d = np.hypot(dx, dy) + 1e-6
    o = np.zeros((CH, CW))
    for names, deep, k in parts:
        m, first = f.where([names] if isinstance(names, str) else list(names)), np.zeros((CH, CW))
        for t in range(1, deep + 1):
            x, y = np.clip(np.rint(xs + dx / d * t).astype(int), 0, CW - 1), np.clip(np.rint(ys + dy / d * t).astype(int), 0, CH - 1)
            first = np.where((first == 0) & ~m[y, x], t, first)
        o = np.maximum(o, m * (first > 0) * k * (1 - 0.6 * (first - 1) / max(deep, 1)) * np.clip(1 - (d - near) / R, 0, 1))
    return np.floor(o * 5 + 0.5) / 5


def shine(a, day, k):
    """lamplight on a: the thing's own daylight colour, warmed. k: the map of lit()"""
    o, v = a.copy(), a[..., 3] > 0
    c = np.minimum(day[..., :3] * np.array([1.16, 1.02, 0.72]) + np.array([42, 26, 0]), 255)
    t = a[..., :3] + (c - a[..., :3]) * k[..., None]
    o[v, :3] = np.clip(np.rint(t), 0, 255).astype(np.uint8)[v]
    return o


def at_night(mod, a, wear='day'):
    """her night: her file's own night(a, wear) if it has one"""
    return mod.night(a, wear) if hasattr(mod, 'night') else night(a, mod.RAMPS, *getattr(mod, 'NIGHT', ()))


def neck(f, pts, on=()):
    f.form('neck', spline(both(pts)), 'skin', k=0.45, lower=0.3, cast=((0, 2, 0.8),), cast_on=list(on))


def shape(f, D, on, look='neutral'):
    """the head without its features: turned by D['deg'], the far side an outline of brow, cheekbone and jaw"""
    f.head(D['deg'], R=20.0, D=D.get('depth', 12.0))
    s, X = sd(f), mx(f)
    q = spline(both(D['jaw']))
    ys = (40, 47, 54, 61, 68, 74, 80)
    q = [(x + s * D.get('contour', 0.8) * float(np.interp(y, ys, (0.4, 0.9, -1.1, 0.9, 0.5, -0.4, 0))) if (x - 64) * s > 12 else x, y) for x, y in q]
    f.form('face', q, 'skin', k=D.get('k', 0.3), gain=D.get('gain', 3.0), group='face', cast=((0, 2, 0.8), (0, 4, 0.6)), cast_on=list(on))
    f.glow('face', (X(58), 42), 11, 8, 0.35)
    if s > 0:                                                 # she looks away from the light: the far cheek is the shaded one
        f.plane('face', [(80, 36), (88, 36), (88, 70), (78, 80), (66, 85), (73, 77), (79, 68), (81.4, 56)], -1.0, 1.0)
        f.plane('face', [(41, 44), (47, 46), (48.6, 60), (53, 73), (60, 83), (52, 84), (41, 72)], -0.55, 0.9)
    else:                                                     # the near side of the head turns out of the light
        f.plane('face', [(78, 36), (88, 36), (88, 72), (78, 82), (64, 85.6), (71, 78), (76.6, 68), (79, 54)], -1.1, 1.1)
        f.plane('face', [(41, 46), (45.6, 56), (47, 64), (52, 74), (60, 83), (52, 84), (41, 70)], -0.5, 0.8)
    for sx, k in ((-1, 1.0), (1, 0.8)):
        f.glow('face', (64 + sx * 11.4, 66 - (look in ('warm', 'laughing'))), 5.6, 4.0, (D.get('cheeks', 0.5) + 0.4 * (look in ('warm', 'laughing'))) * k)
        f.plane('face', [(64 + sx * 4, 47), (64 + sx * 16, 45.6), (64 + sx * 17, 51), (64 + sx * 15, 58), (64 + sx * 5, 57)], -0.35, 0.9)      # the sockets, soft


def head(f, D, look, on=('neck',)):
    shape(f, D, on, look)
    s, sk, m = sd(f), f.ramps['skin'], f.head_deg
    ep = dict(W.FEAT['eye'], **{'S': sk[3], 's': sk[2], 't': sk[4], 'm': sk[2], 'l': sk[1]})
    ep.update(D.get('eye', {}))
    ep.update(zip('defg', D['iris']))
    mp = dict(W.FEAT['mouth'], **D.get('mouth', {}))
    mp['s'] = sk[2]
    warm = look in ('warm', 'laughing')
    # freckles and cheeks first
    for x, y in D.get('freckles', ()):
        stamp(f, ['x'], x + 0.5, y + 0.5, {'x': sk[3]}, 'face')
    if D.get('blush') and look != 'afraid':
        b0, b1 = D['blush']
        for x in (52, 76):
            stamp(f, ['.aaaa.', 'aabbaa', '.aaaa.'], x, D.get('cheek', 66) - warm, dict(a=b0, b=b1), 'face')
    a = D['EYES'][look]
    ey = D.get('ey', 49) + len(a) / 2
    for side in (-1, 1):
        far, fl = side == s, side > 0
        stamp(f, W.eyes(a)[1] if fl else a, 64 + side * D.get('ex', 10.6), ey, ep, 'face', drop=((len(a[0]) - 1,) if side > 0 else (0,)) if far else (), lv=54)
    y, rows = D['BROWS'][look][:2]
    dx = D['BROWS'][look][2] if len(D['BROWS'][look]) > 2 else 0
    for side in (-1, 1):
        stamp(f, rows, 64 + side * (D.get('ex', 10.6) - dx), y + len(rows) / 2, dict(zip('bc', D['brow'])), 'face', flip=side > 0, drop=((len(rows[0]) - 1,) if side > 0 else (0,)) if side == s else (), lv=54)
    pinch(f, D, look)
    n = D['nose']
    p = {str(i): c for i, c in enumerate(sk)}
    p.update(D.get('noseink', {}))
    q = f.turn
    f.at = (f.at[0] + s * D.get('nout', 1.0), f.at[1])        # the nose stands out: it goes a little further aside than the mouth
    stamp(f, n, 64, D.get('ny', 61) + len(n) / 2, p, 'face', flip=s < 0)
    f.at = (f.at[0] - s * D.get('nout', 1.0), f.at[1])
    f.turn = q
    for x, y, c in D.get('lines', []) + D.get('more', {}).get(look, []):
        stamp(f, ['x'], x + 0.5, y + 0.5, {'x': sk[int(c)]}, 'face')
    dy, rows = D['MOUTH'][look]
    i = int(len(rows[0]) * (0.72 if s > 0 else 0.28))
    stamp(f, rows, 64, D.get('my', 70) + dy + len(rows) / 2, mp, 'face', drop=(i,))
    f.build = None


def brow_over(f, D, look, on):
    """the brows once more, seen through a fringe"""
    b, f.build = f.build, None
    f.head(D['deg'], R=20.0, D=D.get('depth', 12.0))
    s = sd(f)
    y, rows = D['BROWS'][look][:2]
    dx = D['BROWS'][look][2] if len(D['BROWS'][look]) > 2 else 0
    for side in (-1, 1):
        stamp(f, rows, 64 + side * (D.get('ex', 10.6) - dx), y + len(rows) / 2, dict(zip('bc', D.get('browover', f.ramps['hair'][:2]))), on, flip=side > 0, drop=((len(rows[0]) - 1,) if side > 0 else (0,)) if side == s else (), lv=54)
    f.build = b


def arm(f, name, S, E, W_, mat, r=(9.0, 8.4, 7.8, 7.0, 5.6), on=(), lower=0.0, cuff=None, folds=1.0, k=0.65, kind=None):
    return G.sleeve(f, name, S, E, W_, -1 if name == 'armN' else 1, mat, r, on=list(on), lower=lower, cuff=cuff, folds=folds, k=k, kind=kind)


def join(f, side, x=None):
    """the shoulder runs into the chest: no line there"""
    f.melt([(12, 92), (46, 92), (42, 106), (32, 113), (12, 113)] if side < 0 else [(82, 92), (116, 92), (116, 113), (97, 113), (87, 106)])


def six(build, wear):
    return np.concatenate([build('worried' if wear == 'mourning' and m == 'neutral' else m, wear).render() for m in MOODS], axis=1)


def night(a, ramps, warm=(), more=(), lamp=None):
    """warm: colours that still burn (a lantern): they stay as by day, and what is near them takes some of their light. more: colours that keep their warmth like skin"""
    if a.shape[1] > CW:
        return np.concatenate([night(a[:, i:i + CW], ramps, warm, more, lamp) for i in range(0, a.shape[1], CW)], axis=1)
    lift = [(ramps['black'][k], (8, 9, 15)) for k in (2, 3, 4)] if 'black' in ramps else []
    o = W.night(a, lift, ramps['skin'] + list(more))
    if warm:
        m = np.zeros(a.shape[:2], bool)
        for c in warm:
            m |= (a[..., :3] == np.array(rgb(c))).all(-1) & (a[..., 3] > 0)
        if m.any():
            ys, xs = np.nonzero(m)
            y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]]
            d = np.hypot(x - np.median(xs), (y - np.median(ys)) * 0.92)
            k = 0.62 * np.clip(1 - (d - 6) / 40.0, 0, 1) ** 1.3
            k = np.floor(k * 6 + 0.5) / 6                     # in steps, as everything here
            t = o[..., :3] + (a[..., :3] * np.array([1.0, 0.93, 0.8]) - o[..., :3]) * k[..., None]
            t[m] = a[m][:, :3]
            v = a[..., 3] > 0
            o[v, :3] = np.clip(np.rint(t), 0, 255).astype(np.uint8)[v]
    if lamp is not None:
        o = shine(o, a, lamp)
        for c in warm:
            m = (a[..., :3] == np.array(rgb(c))).all(-1)
            o[m] = a[m]
    return o


def years(eye=3, fold=2, feet=3, low=0, jowl=0):
    """a grown woman's years, kindly: the soft line under the eye, the fold from the nose to the mouth, two short lines at the outer corner. The numbers are tones (0: none)"""
    q = []
    for s in (-1, 1):
        X = lambda d: 64 + s * d if s < 0 else 63 + d
        if eye:
            q += [(X(6), 60 + low, eye), (X(7), 61 + low, eye), (X(8), 62 + low, eye), (X(9), 62 + low, eye), (X(10), 62 + low, eye), (X(11), 62 + low, eye)]
        if fold:
            q += [(X(5), 67 + low, 3), (X(6), 68 + low, fold), (X(7), 69 + low, fold), (X(8), 70 + low, fold), (X(9), 71 + low, fold), (X(9), 72 + low, 3)]
        if feet:
            q += [(X(18), 57, feet), (X(19), 58, feet), (X(18), 60, feet)]
        if jowl:
            q += [(X(9), 76 + low, jowl), (X(10), 77 + low, jowl), (X(10), 78 + low, jowl)]
    return [(x, y, str(c)) for x, y, c in q]


def install(mod, out=None, mourning=True):
    """her sheets, each whole or not at all: spr/v3/portraits/<id>.png, _night, _mourning, _mourning_night (768 x 200; at the funeral the first face is the worried one)"""
    from PIL import Image
    out = out or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'spr', 'v3', 'portraits')
    for wear in ('day', 'mourning')[:2 if mourning else 1]:
        a = six(mod.build, wear)
        assert a.shape == (CH, CW * 6, 4), a.shape
        for n, b in (('', a), ('_night', at_night(mod, a, wear))):
            p = os.path.join(out, mod.PID + ('_mourning' if wear == 'mourning' else '') + n + '.png')
            Image.fromarray(b).save(p + '.tmp', format='PNG', optimize=True)
            os.replace(p + '.tmp', p)


# the brows of the near eye (13 wide, its inner end on the right): (row, grid, how far toward the nose). They have to speak at 1x: high and round for joy, a slope one can see for the rest
THICK = {
    'warm': (40, ['.....bbbbb...', '...bbbbbbbbb.', '..bbbbbbbbbb.', '.bbbb.....cc.', '.bb..........']),
    'laughing': (38, ['.....bbbbb...', '...bbbbbbbbb.', '..bbbb...bbb.', '.bbb......cc.', '.bb..........']),
    'worried': (39, ['..........bbb', '........bbbbb', '......bbbbbb.', '....bbbbbb...', '..bbbbbb.....', '.bbbb........', '.bb..........'], 0.8),
    'afraid': (36, ['.........bbb.', '.......bbbbbb', '.....bbbbbbb.', '...bbbbbb....', '..bbbb.......', '.bbb.........', '.b...........'], 0.8),
    'cold': (44, ['..bb.........', '.bbbbbb......', '.bbbbbbbbb...', '....bbbbbbbb.', '.......bbbbbb', '..........bbb'], 0.8)}
THIN = {
    'warm': (39, ['.....bbbb....', '...bbbbbbbb..', '..bbb...bbbb.', '.bb........c.']),
    'laughing': (38, ['.....bbbbb...', '...bbbbbbbb..', '..bbb....bbb.', '.bb........c.', '.b...........']),
    'worried': (39, ['...........bb', '.........bbbb', '.......bbbb..', '.....bbbb....', '...bbbb......', '.bbbb........', '.b...........'], 0.8),
    'afraid': (36, ['..........bb.', '........bbbbb', '......bbbb...', '....bbbb.....', '..bbbb.......', '.bbb.........', '.b...........'], 0.8),
    'cold': (44, ['.bbb.........', '.bbbbbb......', '....bbbbbb...', '.......bbbbb.', '..........bbb', '...........bb'], 0.8)}


def pinch(f, D, look):
    """worried and cross: two short lines between the brows"""
    if look in ('worried', 'cold'):
        y, sk = {'worried': 44, 'cold': 45}[look], f.ramps['skin']
        for x, c, n in ((61, 2, 4), (66, 2, 4 if look == 'cold' else 3)):
            for i in range(n):
                stamp(f, ['x'], x + 0.5, y + i + 0.5, {'x': sk[c]}, 'face')


# ---- eyes that several of them start from: the near one of a head that looks to the right (13 wide). L lashes, S s t the lid, W w white, d e f g the iris, H its light, l m below
SHUT = ['.............', '.............', '....sssss....', '...LLLLLLL...', '.LLLLLLLLLLL.', 'LLLL.....LLLL', '.L.........L.', '.............', '....mmmmm....', '.............', '.............']
