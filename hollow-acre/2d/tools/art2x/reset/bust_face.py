#!/usr/bin/env python3
"""bust_face.py: the heads of the MEN's busts, EVEN ON THEIR AXIS (x 64: column c on the left answers column 127 - c on
the right). One half is typed, the other is its mirror; both eyes stand on one row and are of one size; brow, nose, mouth,
cap and beard share the one middle line. Only the light comes from one side (the upper left), so nothing is stiff.

  both(left)      an outline typed from the top of the axis down his left (the picture's left) side to the chin
  pair(f, ...)    the same stroke on both sides: pair(f.plane, 'face', pts, -0.8, 0.7)
  bare(f, H)      ears, skull and face: the head with nothing on it
  eyes, brows, nose, mouth, marks   the features for one of the six moods
  body(f, H)      the plain grey body under his clothes, as first shown

H is a man's head, typed in his own file: see KEYS. Nothing here is a man; every measure that makes one is his own.
"""
import math

from bust_men import spline, tube, oval

AX = 64.0
KEYS = '''face, skull, ear   outlines of his left half          my, mw       the row of his mouth, half its width
ey                 the row of his pupils              nose         dict: top, base, bridge, wing, ball (radius), tip
ex                 the first column of his left eye   brow         dict: pts (inner, middle, outer), w, mat, light
lid                'open', 'heavy', 'small', 'child'  marks        typed lines of age, his left side: (points, tones, both?)
stache             True: his mouth sits under one     flush        the cheeks' outline (left)'''

# ---- the eyes: his left one as typed, eleven columns; the right one is its mirror, but the light in both sits upper left.
# b lid line, i j J iris dark to light, k pupil, w white, q its shade, 0-5 skin, . nothing
EYES = {
    'open': {
        'neutral': """-3 ..1111111..
                      -2 .bbbbbbbbb.
                      -1 bqqiiiiiqqb
                       0 bwwikkkiwwb
                       1 .wwjkkkjww.
                       2 ..wjJJJjw..
                       3 ...11111...""",
        'warm': """-3 ..1111111..
                   -2 .bbbbbbbbb.
                   -1 bqqiiiiiqqb
                    0 bwwikkkiwwb
                    1 .2wjJJJjw2.
                    2 ..2111112..
                    4 ...22222...""",
        'worried': """-3 ....1111111
                      -2 ..bbbbbbbbb
                      -1 .bqiiiiiqqb
                       0 bwwikkkiwwb
                       1 .wwjkkkjww.
                       2 ..wjJJJjw..
                       3 ...11111...""",
        'afraid': """-4 ..1111111..
                     -3 .bbbbbbbbb.
                     -2 bqqqqqqqqqb
                     -1 bwwwiiiwwwb
                      0 bwwikkkiwwb
                      1 bwwjkkkjwwb
                      2 .wwwJJJwww.
                      3 ..qwwwwwq..
                      4 ...11111...""",
        'cold': """-2 .222222222.
                   -1 bbbbbbbbbb.
                    0 .bqikkkibbb
                    1 .wwjkkkjwqb
                    2 ..2jJJJj2..
                    3 ...11111...""",
    },
    'heavy': {
        'neutral': """-3 ..1111111..
                      -2 .222222222.
                      -1 bbbbbbbbbbb
                       0 bqqikkkiqqb
                       1 .wwjkkkjww.
                       2 ..2jJJJj2..
                       3 ...11111...""",
        'warm': """-3 ..1111111..
                   -2 .333333333.
                   -1 bbbbbbbbbbb
                    0 bqqikkkiqqb
                    1 .2wjJJJjw2.
                    2 ..2111112..
                    4 ...22222...""",
        'worried': """-3 ....1111111
                      -2 ..22bbbbbbb
                      -1 .bbbiiiiqqb
                       0 bqwikkkiwwb
                       1 .wwjkkkjww.
                       2 ..2jJJJj2..
                       3 ...11111...""",
        'cold': """-2 .222222222.
                   -1 .333333333.
                    0 bbbbbbbbbb.
                    1 .bqjkkkjbbb
                    2 ..2jJJJj2..
                    3 ...11111...""",
    },
    'child': {
        'neutral': """-4 ...11111...
                      -3 ..bbbbbbb..
                      -2 .bbiiiiibb.
                      -1 bqqikkkiqqb
                       0 .wwikkkiww.
                       1 .wwjkkkjww.
                       2 .wwjJJJjww.
                       3 ..2jJJJj2..
                       4 ...22222...""",
        'warm': """-4 ...11111...
                   -3 ..bbbbbbb..
                   -2 .bbiiiiibb.
                   -1 bqqikkkiqqb
                    0 .wwikkkiww.
                    1 .wwjkkkjww.
                    2 ..2jJJJj2..
                    3 ...22222...""",
        'worried': """-4 .....111111
                      -3 ....bbbbbb.
                      -2 ..bbiiiiibb
                      -1 .bqikkkiqqb
                       0 .wwikkkiww.
                       1 .wwjkkkjww.
                       2 .wwjJJJjww.
                       3 ..2jJJJj2..
                       4 ...22222...""",
        'afraid': """-4 ..bbbbbbb..
                     -3 .bbqqqqqbb.
                     -2 bqwwiiiwwqb
                     -1 bwwikkkiwwb
                      0 .wwikkkiww.
                      1 .wwjkkkjww.
                      2 .wwwJJJwww.
                      3 ..wwwwwww..
                      4 ...11111...""",
        'cold': """-3 ..2222222..
                   -2 .bbbbbbbb..
                   -1 bbbikkkibb.
                    0 .wwikkkiwbb
                    1 .wwjkkkjww.
                    2 ..2jJJJj2..
                    3 ...22222...""",
    },
}
SHUT = """-2 ...bbbbb...
          -1 .bbb111bbb.
           0 bb.......bb
           2 ..2222222.."""
for _k, _v in EYES.items():
    _v['laughing'] = SHUT
EYES['heavy']['afraid'] = EYES['open']['neutral']
# how the brow moves: its inner end, its middle, its outer end (px down)
BROW = {'neutral': (0, 0, 0), 'warm': (-0.6, -1.4, -0.6), 'laughing': (-1.6, -2.8, -0.8), 'worried': (-3.4, -1.2, 1.6), 'afraid': (-4.4, -3.4, -0.6), 'cold': (2.4, 0.6, -0.8)}


def mir(pts):
    return [(2 * AX - x, y) for x, y in pts]


def both(left):
    r = mir(left)[::-1]
    return left + [p for p in r if p not in (left[-1], left[0])]


def pair(fn, on, pts, *a, far=None, **k):
    fn(on, pts, *a, **k)
    fn(on, mir(pts), *(far if far is not None else a), **k)


def _rows(txt):
    for ln in txt.strip().split('\n'):
        y, row = ln.split()
        yield int(y), row


def bare(f, H, mood='neutral', skull=True, cast_on=(), group='face'):
    sk = 'skin'
    for n, q, low in (('earN', H['ear'], 0), ('earF', mir(H['ear']), 0.9)):
        f.form(n, spline(q), H.get('earmat', 'flush'), k=0.8, lower=low)
        x0, y0 = min(p[0] for p in H['ear']), sum(p[1] for p in H['ear']) / len(H['ear'])
        c = [(x0 + 7.4, y0 - 6.4), (x0 + 3, y0 - 4), (x0 + 3, y0 + 2), (x0 + 6, y0 + 5)]
        f.fold(n, c if n == 'earN' else mir(c), w=2, d=1.6, lip=0.3, side=1 if n == 'earN' else -1, ends=(0.1, 0.1))
    if skull:
        f.form('skull', spline(both(H['skull'])), sk, k=0.6, group=group)
    f.form('face', spline(both(H['face'])), sk, k=H.get('k', 0.42), gain=H.get('gain', 2.7), group=group, cast=((0, 1, 1.6), (0, 2, 1.4), (1, 4, 1.0)), cast_on=cast_on)
    if skull:
        f.glow('skull', (54, min(p[1] for p in H['skull']) + 9), 9, 5, 0.7, rot=-20)
    ey, ex = H['ey'], H['ex']
    xr = 2 * AX - min(p[0] for p in H['face'])
    f.plane('face', [(xr - 3.4, ey - 14), (xr + 2, ey - 14), (xr + 2, ey + 18), (AX + 10, H['chin'] + 2), (AX + 4, H['chin']), (AX + 13, H['chin'] - 11), (xr - 3, ey + 10)], -0.9, 0.7)
    # the hollows the eyes lie in, even on both sides
    pair(f.plane, 'face', [(ex - 0.4, ey - 5), (ex + 5, ey - 6), (ex + 12.4, ey - 4.6), (ex + 13, ey + 1), (ex, ey + 0.6)], -0.8, 0.7)
    if H.get('flush'):
        pair(f.dye, 'face', H['flush'], 'flush')
    up = {'warm': 0.4, 'laughing': 0.7}.get(mood, 0)
    c = (ex + 3.4, ey + 9.6 - up * 2)
    f.glow('face', c, 6, 3.2, 1.0 + up, rot=10)
    f.glow('face', (2 * AX - c[0], c[1]), 5, 3, 0.7 + up, rot=-10)
    if H.get('hollow'):
        pair(f.plane, 'face', H['hollow'], -0.9, 0.9)


def eyes(f, H, mood, pal):
    ex, ey, kind = H['ex'], H['ey'], EYES[H['lid']]
    rows = list(_rows(kind[mood]))
    t = []
    for y, row in rows:
        t.append('%d %d %s' % (ey + y, ex, row.replace('.', '-')))
        t.append('%d %d %s' % (ey + y, 127 - ex - 10, row[::-1].replace('.', '-')))
    f.px('\n'.join(t), pal, on='face')
    if mood == 'laughing':
        return
    y = min(q for q, r in rows if 'k' in r)
    for x in (ex + 4, 127 - ex - 6):                         # the light in the eye: on the same side in both
        f.px('%d %d W' % (ey + y, x), pal, on='face')
        if H['lid'] == 'child':
            f.px('%d %d W' % (ey + y, x - 1), pal, on='face')


def nose(f, H, ramp, cast_on=()):
    """from the front: the light runs down the left of its bridge, the right side and the underside turn away"""
    n = H['nose']
    y0, y1, b, w, r = n['top'], n['base'], n['bridge'], n['wing'], n['ball']
    left = [(AX, y0), (AX - b * 0.9, y0), (AX - b, y0 + (y1 - y0) * 0.42), (AX - b - 0.4 - n.get('bump', 0), y0 + (y1 - y0) * 0.56), (AX - w * 0.8, y1 - r * 1.35), (AX - w, y1 - r * 0.62), (AX - w * 0.84, y1 - 0.5), (AX - w * 0.4, y1), (AX, y1 + n.get('tip', 1.0))]
    f.form('nose', spline(both(left)), 'skin', group=H.get('group', 'face'), k=0.75, cast=((0, 1, 1.1), (1, 2, 0.6)), cast_on=['face'] + list(cast_on))
    if n.get('red'):
        f.dye('nose', [(AX - w - 1, y1 - r * 1.8), (AX, y1 - r * 2.2), (AX + w + 1, y1 - r * 1.8), (AX + w + 1, y1 + 3), (AX - w - 1, y1 + 3)], 'flush')
    f.val[f.where('nose')] += 0.35
    f.plane('nose', [(AX + b * 0.5, y0 - 1), (AX + w + 2, y0 - 1), (AX + w + 3, y1 + 3), (AX + w * 0.2, y1 + 3), (AX + r * 0.75, y1 - r * 0.8), (AX + b * 0.55, y1 - r * 1.9)], -1.1, 0.5)
    f.plane('nose', [(AX - w - 1, y1 - 1), (AX, y1 - 0.4), (AX + w + 1, y1 - 1), (AX + w + 1, y1 + 4), (AX - w - 1, y1 + 4)], -1.1, 0.5)
    f.glow('nose', (AX - 1.2, y1 - r * 0.9), r * 0.8, r * 0.6, 0.9)
    on = ['nose', 'face']
    s = ramp
    f.ink([(AX + b, y0 + 3), (AX + b + 0.4, y0 + (y1 - y0) * 0.55), (AX + w * 0.72, y1 - r * 1.4)], [s[2], s[2], s[1]], on=on)
    for m, c in ((1, (s[2], s[1], s[1])), (-1, (s[1], s[0], s[0]))):
        f.ink([(AX - m * w * 0.82, y1 - r * 1.3), (AX - m * w, y1 - r * 0.6), (AX - m * w * 0.84, y1 - 0.4)], c, on=on)
    f.ink([(AX - w * 0.76, y1 - 0.2), (AX - w * 0.35, y1 - 0.5), (AX, y1 + n.get('tip', 1.0) - 0.6), (AX + w * 0.35, y1 - 0.5), (AX + w * 0.76, y1 - 0.2)], [s[1], s[0], s[1], s[1], s[1], s[0], s[1]], on=on)


def brows(f, H, mood):
    b, d = H['brow'], BROW[mood]
    pts = [(x, y + q * H.get('play', 0.8)) for (x, y), q in zip(b['pts'], d)]
    for n, p, li, low in (('browN', pts, b.get('light'), 0), ('browF', mir(pts), b.get('far', b.get('light')), 0.3)):
        f.lock(n, p, b['w'], b['mat'], light=li, lower=b.get('lower', 0) + low, cast=((0, 1, 0.7),), cast_on='face', group=b.get('group', H.get('group', 'face')), inner=b.get('inner'))


def ride(mood):
    return {'laughing': -1, 'worried': -1, 'afraid': -2}.get(mood, 0)     # a hat rides up with the brow


def mouth(f, H, mood, pal, on='face'):
    """m the line, l L the lips, t teeth, u the dark of the mouth, g the tongue. Even on the axis; the corners say the mood"""
    y, w, st = H['my'], H['mw'], H.get('stache')
    L, R = AX - w, AX + w
    m, lip, lo = pal['m'], pal['L'], pal['l']
    if mood == 'laughing':
        k = 1.0 if st else 1.25
        q = [(L - 0.6, y - 1.6), (AX - w * 0.5, y - 0.6), (AX, y - 0.2), (AX + w * 0.5, y - 0.6), (R + 0.6, y - 1.6), (AX + w * 0.72, y + 3.4 * k), (AX, y + 5.4 * k), (AX - w * 0.72, y + 3.4 * k)]
        f.form('mouth', spline(q), H.get('lipmat', 'flush'), k=0.3, lower=3.0, inner=m)
        yy = int(y)
        a, b = int(AX - w * 0.74), int(AX + w * 0.74)
        f.px('\n'.join(('%d %d %s' % (yy, a, 't' * (b - a)), '%d %d %s' % (yy + 1, a + 1, 't' * (b - a - 2)), '%d %d %s' % (yy + 3, a + 3, 'g' * (b - a - 6)))), pal, on='mouth')
        return
    if mood == 'afraid':
        q = [(AX - w * 0.62, y + 0.6), (AX - w * 0.3, y - 1.2), (AX + w * 0.3, y - 1.2), (AX + w * 0.62, y + 0.6), (AX + w * 0.4, y + 3.2), (AX - w * 0.4, y + 3.2)]
        f.form('mouth', spline(q), H.get('lipmat', 'flush'), k=0.3, lower=3.0, inner=m)
        yy = int(y)
        f.px('%d %d %s' % (yy - 1, int(AX - w * 0.3), 't' * int(w * 0.6 + 0.5)), pal, on='mouth')
        return
    up = {'neutral': H.get('smile', 0.0), 'warm': 1.9, 'worried': -1.6, 'cold': -0.5}[mood]
    ww = w * {'neutral': 1, 'warm': 1.1, 'worried': 0.82, 'cold': 0.9}[mood]
    if st:                                                   # under a moustache: the dark line and the lower lip, set on the beard
        ww *= 0.8
    f.ink([(AX - ww, y - up), (AX - ww * 0.55, y + 0.2 + (0.5 if up > 0 else 0)), (AX, y + 0.4 + max(up, 0) * 0.4 + (up if up < 0 else 0) * 0.3), (AX + ww * 0.55 - 0.01, y + 0.2 + (0.5 if up > 0 else 0)), (AX + ww - 0.01, y - up)], [lo] + [m] * 10 + [lo], on=on)
    yy = int(y + 1 + max(up, 0) * 0.5)
    a = max(3, int(ww * 0.55))
    if st:
        a = int(ww * 0.8)
        f.px('%d %d %s\n%d %d l%sl\n%d %d %s' % (yy, 64 - a, 'L' * (2 * a), yy + 1, 64 - a, 'L' * (2 * a - 2), yy + 2, 64 - a + 2, 'l' * (2 * a - 4)), pal, on=on)
        return
    f.px('%d %d %s\n%d %d %s' % (yy + 1, 64 - a, 'L' * (2 * a), yy + 2, 64 - a + 2, 'l' * (2 * a - 4)), pal, on=on)

def marks(f, H, mood, ramp):
    """clean lines, two or three: the smile fold, the bag under the eye, crow's feet; on both sides"""
    for pts, cols, when in H.get('marks', ()):
        if when and mood not in when:
            continue
        c = [ramp[i] for i in cols]
        f.ink(pts, c, on='face')
        f.ink(mir(pts), [ramp[max(i - 0, 0)] for i in cols], on='face')


def features(f, H, mood, pal, ramp, cast_on=(), mouth_on='face'):
    eyes(f, H, mood, pal)
    marks(f, H, mood, ramp)
    if not H.get('stache'):
        mouth(f, H, mood, pal, mouth_on)


def body(f, H):
    """what stands under his clothes, in one plain grey cloth: chest, neck, both arms"""
    f.form('torso', spline(H['torso']), 'plain', k=0.6)
    f.form('neck', spline(both(H['neck'])), 'skin', k=0.5, lower=0.9, cast=((0, 1, 1.0),), cast_on='torso')
    for n, side in (('armF', 1), ('armN', 0)):
        for i, (pts, w) in enumerate(H['arms'][side]):
            f.form('%s.%d' % (n, i), tube(pts, w), 'plain', group=n, lower=0.5 * side, cast=((1 - 2 * side, 2, 1.2),), cast_on='torso')
    for n, side in (('handF', 1), ('handN', 0)):
        f.form(n, spline(H['hands'][side]), 'skin', k=0.8, lower=0.3 * side, cast=((0, 1, 1.2),), cast_on=['torso', 'armN', 'armF'])
    f.melt([(8, 90), (48, 90), (42, 121), (8, 121)])
    f.melt([(80, 90), (120, 90), (120, 121), (86, 121)])


PLAIN = ['#26252f', '#3b3a48', '#545362', '#6c6b7b', '#878696', '#a5a4b2']


def bare_man(H, ramps, mid, inner, gain, pal, mood='neutral'):
    """the bare head and body, even on their axis: shown before any hair or cloth goes on"""
    from bust_men import Fig
    f = Fig(dict(ramps, plain=PLAIN), dict(mid, plain=2.8), inner, dict(gain, plain=4.0))
    f.at = H.get('at_body', (0, 0))
    body(f, H)
    f.at = H.get('at_head', (0, 0))
    bare(f, H, mood, True, ['neck', 'torso'])
    eyes(f, H, H.get('moods', {}).get(mood, mood), pal)
    marks(f, H, mood, ramps['skin'])
    s, H2 = H.get('stache'), dict(H, stache=None)
    mouth(f, H2 if s else H, mood, pal)
    nose(f, H, ramps['skin'])
    brows(f, H, mood)
    return f


TIPS = {'neutral': 0, 'warm': -1.6, 'laughing': -2.6, 'worried': 1.0, 'afraid': 0.4, 'cold': 0.8}


def stache(f, H, mood, cast_on=()):
    """the moustache: his left half typed from under the nose to its tip, the other its mirror; its tips follow the mood"""
    s = H['stache']
    n = len(s['pts']) - 1
    p = [(x, y + TIPS[mood] * (i / n) ** 1.5 - (0.8 if mood == 'laughing' else 0)) for i, (x, y) in enumerate(s['pts'])]
    for name, q, li in (('mF', mir(p), s['far']), ('mN', p, s['light'])):
        f.lock(name, q, s['w'], s['mat'], light=li, root=0.2, cast=((0, 1, 1.3), (1, 2, 0.8)), cast_on=['face', 'mouth', 'mF'] + list(cast_on), group=s.get('group'))


def drop(mood):
    return {'laughing': 1.6, 'afraid': 0.8}.get(mood, 0)     # how far the jaw, and the beard on it, goes down
