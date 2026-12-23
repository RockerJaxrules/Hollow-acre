#!/usr/bin/env python3
"""creatures.py: the creatures (creatures_f.py) composed, checked and shown.

    python3 -I creatures.py check            every pose: the letters, the lint, the outline, colours, the locks between day and night
    python3 -I creatures.py view <outdir>    working views: 1x, 4x, grey and night of every pose
    python3 -I creatures.py judge <folder>   the critic folder (creatures_judge.py)
Nothing is drawn here: every pixel is one typed in creatures_f.py.
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import creatures_f as G

REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
CELL = {'hollow': (96, 176, 48, 171), 'crow': (24, 20, 12, 17), 'tuck': (48, 40, 24, 37)}   # w, h, anchor x, anchor y
RUN = re.compile(r'([a-zA-Z])(\d*)')


def read(text, name=''):
    """a typed part -> [(y, x, letters)]; every segment must fill its columns exactly"""
    out, bad = [], []
    for line in text.strip().split('\n'):
        head, *segs = line.split()
        y0, _, y1 = head.partition('..')
        for s in segs:
            span, runs = s.split(':')
            l, r = map(int, span.split('-'))
            if ''.join(a + b for a, b in RUN.findall(runs)) != runs:
                bad.append('%s row %s: cannot read %r' % (name, head, runs))
                continue
            t = ''.join(a * int(b or 1) for a, b in RUN.findall(runs))
            if len(t) != r - l + 1:
                bad.append('%s row %s %s: %d letters for %d columns' % (name, head, span, len(t), r - l + 1))
                continue
            for y in range(int(y0), int(y1 or y0) + 1):
                out.append((y, l, t))
    if bad:
        raise ValueError('\n'.join(bad))
    return out


def stamp(c, segs, dx=0, dy=0, swap=None, clip=None):
    for y, l, t in segs:
        if clip and not clip[0] <= y <= clip[1]:
            continue
        for i, ch in enumerate(t):
            yy, xx = y + dy, l + i + dx
            if 0 <= yy < c.shape[0] and 0 <= xx < c.shape[1]:
                c[yy, xx] = swap.get(ch, ch) if swap else ch
    return c


# ------------------------------------------------------------------------------------------------ the poses
# a pose is a list of (part, dx, dy[, rows clip]); later parts cover earlier ones. The day and the night creature share the
# coat, the hands and (E, N, W) the head: only the offsets, the arms and the candle change.
LEAN = ((64, 75, 5), (76, 87, 4), (88, 97, 3), (98, 108, 2), (109, 121, 1), (122, 150, 0))    # the coat leaned from its hem, side on


def lean(part, sign):
    return [(part, sign * dx, 0, (y0, y1)) for y0, y1, dx in LEAN]


def hollow_parts(pose, f):
    coat, head, stem = 'coat_' + f, 'head_' + f, ('stem_S' if f in 'SE' else 'stem_N')
    if f in 'SN':
        back = [('collar_back', 0, 0)] if f == 'S' else []
        if pose == 'stand':
            return [('leg_L', 0, 0), ('leg_R', 0, 0)] + back + [('neck', 0, 0), (coat, 0, 0), ('hand_L', 0, 0), ('hand_R', 0, 0),
                    ('arm_L', 0, 0), ('arm_R', 0, 0), (head, 0, 0 if f == 'S' else -2), (stem, 0, 0 if f == 'S' else -2)]
        if pose == 'step':          # one stick planted ahead, the other behind it; the hands apart; the head down and to one side
            s = 1 if f == 'S' else -1
            return ([('leg_R', 0, -7), ('leg_L', 0, 0)] if f == 'S' else [('leg_L', 0, -7), ('leg_R', 0, 0)]) + back + [('neck', 0, 0), (coat, 0, 0),
                    ('hand_L', 1, -6 * s), ('hand_R', -1, 5 * s), ('arm_L', 1, -6 * s), ('arm_R', -1, 5 * s), (head, 3, 5), (stem, 3, 5)]
        L = [('postleg_L', 0, 0), ('postleg_R', 0, 0), ('upright', 0, 0)] + back + [('neck', 0, 0)]
        arms = [('hand_L', -12, -33), ('hand_R', 12, -33), ('sleeve_L', 0, 0), ('sleeve_R', 0, 0)]
        if f == 'N':
            return L + [(coat, 0, 0)] + arms + [('bar', 0, 0), ('ropes_S', 0, 0), ('backpost', 0, 0), (head, 0, 3), (stem, 0, 3)]
        return L + [('bar', 0, 0)] + arms + [(coat, 0, 0), ('ropes_S', 0, 0), ('head_S_bow', 0, 0), ('stem_bow', 0, 0)]
    e = 1 if f == 'E' else -1
    neck, arm, hand = 'neck_' + f, 'arm_' + f, 'hand_' + f
    if pose == 'stand':
        return [('farleg_' + f, 0, 0), ('leg_' + f, 0, 0), (neck, 0, 0), (coat, 0, 0), (hand, 0, 0), (arm, 0, 0),
                (head, 0, 0), (stem, 7 * e, -2)]
    if pose == 'step':
        return ([('stepfar_' + f, 0, 0), ('stepleg_' + f, 0, 0), (neck, 6 * e, 1), (hand, 18 * e, -33), ('reach_' + f, 0, 0)] + lean(coat, e)
                + [(hand, -e, -1), (arm, -e, -1, (113, 132)), (arm, e, -1, (93, 112)), (arm, 3 * e, -1, (73, 92)),
                   (head, 8 * e, 3), (stem, 15 * e, 1)])
    return [('backstub_' + f, 0, 0), ('upright', -3 * e, 0), ('leg_' + f, e, -12), (neck, 0, 0), (coat, 0, 0),
            (hand, -1 if f == 'E' else 1, -27), ('postarm_' + f, 0, 0), (head, 3 * e, 5), (stem, 10 * e, 3)]


def hollow(pose, f):
    w, h, _, _ = CELL['hollow']
    c = np.full((h, w), '.', dtype='<U1')
    for p, dx, dy, *clip in hollow_parts(pose, f):
        stamp(c, read(G.HOLLOW[p], p), dx, dy, clip=clip[0] if clip else None)
    return c


def hollow_rgba(pose, f):
    return C.render(hollow(pose, f), G.HOLLOW_DAY if pose == 'post' else G.HOLLOW_PAL)


CROW_POSES = {'perch': [('body', 0, 0), ('head', 0, 0)],
              'turned': [('body', 0, 0), ('head_turned', 0, 0)],
              'fly0': [('farwing_up', 0, 0), ('fly_body', 0, 0), ('wing_up', 0, 0)],
              'fly1': [('farwing_level', 0, 0), ('fly_body', 0, 0), ('wing_level', 0, 0)],
              'fly2': [('farwing_down', 0, -2), ('fly_body', 0, -2), ('wing_down', 0, -2)]}      # the body rises on the down beat
TUCK_POSES = {('stand', 'E'): [('far_E', 0, 0), ('tail_E', 0, 2), ('body_E', 0, 2), ('hind_E', 0, 0), ('fore_E', 0, 0), ('head_E', 0, 4)],
              ('sit', 'E'): [('sittail_E', 0, 0), ('sitfar_E', 0, 0), ('sit_E', 0, 0), ('head_E', -3, 2)],
              ('growl', 'E'): [('far_E', 0, 0), ('growltail_E', 0, 2), ('body_E', 0, 2), ('hackles_E', 0, 0), ('hind_E', 0, 0),
                               ('brace_E', 0, 0), ('growlcollar_E', 0, 0), ('growl_E', 0, 0)],
              ('stand', 'S'): [('body_S', 0, 0), ('head_S', 0, 0)],
              ('sit', 'S'): [('sit_S', 0, 0), ('head_S', 0, -2)],
              ('growl', 'S'): [('growlbody_S', 0, 0), ('growl_S', 0, 0)]}


def small(who, tab, parts):
    w, h, _, _ = CELL[who]
    c = np.full((h, w), '.', dtype='<U1')
    for p, dx, dy in parts:
        stamp(c, read(tab[p], p), dx, dy)
    return c


# ------------------------------------------------------------------------------------------------ the checks
POSES = {'hollow': ('post', 'stand', 'step'), 'crow': tuple(CROW_POSES), 'tuck': ('stand', 'sit', 'growl')}
FACINGS = {'hollow': 'SENW', 'crow': 'E', 'tuck': 'SE'}
TODAY = {'hollow': os.path.join(REPO, 'spr', 'lpc', 'hollow.png'), 'scare': os.path.join(REPO, 'spr', 'lpc', 'obj', 'scarecrow.png')}
GLINT = {'hollow': set('xyz'), 'crow': set('e'), 'tuck': set('wkm')}      # the letters that may stand alone (glow, eyes, teeth)


def chars(who, pose, f):
    if who == 'crow':
        return small('crow', G.CROW, CROW_POSES[pose])
    if who == 'tuck':
        return small('tuck', G.TUCK, TUCK_POSES[pose, f])
    return hollow(pose, f)


def palette(who, pose):
    return {'hollow': G.HOLLOW_DAY if pose == 'post' else G.HOLLOW_PAL, 'crow': G.CROW_PAL, 'tuck': G.TUCK_PAL}[who]


def rgba(who, pose, f):
    return C.render(chars(who, pose, f), palette(who, pose))


def today_hollow(pose, f):
    """today's own frame of the same pose: the scarecrow (S, N only), the idle, the walk's third frame"""
    if pose == 'post':
        if f not in 'SN':
            return None
        im, r, k = Image.open(TODAY['scare']), 'SN'.index(f), 0
    else:
        im, r, k = Image.open(TODAY['hollow']), 'NWSE'.index(f) + (4 if pose == 'stand' else 0), 2 if pose == 'step' else 0
    return np.array(im.convert('RGBA').crop((k * 96, r * 176, k * 96 + 96, r * 176 + 176)))


def lone(c, skip=()):
    """pixels with no 8-neighbour of their own letter"""
    h, w = c.shape
    out = []
    for y in range(h):
        for x in range(w):
            ch = c[y, x]
            if ch == '.' or ch in skip:
                continue
            if (c[max(0, y - 1):y + 2, max(0, x - 1):x + 2] == ch).sum() < 2:
                out.append((x, y, ch))
    return out


def iou(a, b):
    return (a & b).sum() / max(1, (a | b).sum())


def check(verbose=False):
    bad = 0

    def fail(*a):
        nonlocal bad
        bad += 1
        print('FAIL', *a)
    for who in POSES:
        for name, t in getattr(G, who.upper()).items():
            try:
                read(t, '%s %s' % (who, name))
            except ValueError as e:
                fail(e)
    if bad:
        return 1
    for who in POSES:
        w, h, ax, ay = CELL[who]
        for f in FACINGS[who]:
            sil = {}
            for p in POSES[who]:
                c = chars(who, p, f)
                pal = palette(who, p)
                miss = sorted({ch for ch in np.unique(c) if ch != '.'} - set(pal))
                if miss:
                    fail(who, p, f, 'letters with no colour', miss)
                    continue
                op = c != '.'
                ys, xs = np.nonzero(op)
                sil[p] = op
                edge = [e for e in C.lint(c, edge_ok={'o'})]
                if edge:
                    fail(who, p, f, 'fill open to the outside:', [(x, y, ch) for _, x, y, ch in edge][:12])
                ln = lone(c, GLINT[who])
                top = .01 if who == 'hollow' else .04          # (a small bird or a dog's face: the study's own are 1-7%)
                if len(ln) > top * op.sum():
                    fail(who, p, f, '%d lone pixels (over %d%%)' % (len(ln), 100 * top), ln[:10])
                n = len(C.colours(c, pal))
                if n > 26:
                    fail(who, p, f, n, 'colours (over 26)')
                m = 4 if who == 'hollow' else 0
                if xs.min() < m or xs.max() > w - 1 - m or ys.min() < 0 or ys.max() > h - 1:
                    fail(who, p, f, 'too near the cell edge', xs.min(), xs.max(), ys.min(), ys.max())
                say = '%s %-6s %s  %2dx%-3d rows %d-%d  %2d colours  %d lone (%.1f%%)' % (
                    who, p, f, xs.max() - xs.min() + 1, ys.max() - ys.min() + 1, ys.min(), ys.max(), n, len(ln), 100 * len(ln) / op.sum())
                if who == 'hollow':
                    t = today_hollow(p, f)
                    if t is not None:
                        to = t[..., 3] > 128
                        ty = np.nonzero(to)[0]
                        v = iou(op, to)
                        r = (ys.max() - ys.min() + 1) / (ty.max() - ty.min() + 1)
                        say += '  today: %d tall, overlap %.2f' % (ty.max() - ty.min() + 1, v)
                        if not dict(stand=.97, post=.95, step=.90)[p] <= r <= 1.03:      # (the step stoops)
                            fail(who, p, f, 'its stature moved: %.3f of today' % r)
                        if p != 'step' and v < .8:
                            fail(who, p, f, 'its shape moved: overlap %.2f with today' % v)
                print(say)
                if verbose:
                    print('   lone:', ln)
            ps = list(sil)
            for i in range(len(ps)):
                for j in range(i + 1, len(ps)):
                    d = (sil[ps[i]] ^ sil[ps[j]]).sum() / min(sil[ps[i]].sum(), sil[ps[j]].sum())
                    if d < .10:
                        fail(who, f, ps[i], 'and', ps[j], 'share an outline: %.2f apart' % d)
                    elif verbose:
                        print('   outline apart %s %s %s %.2f' % (f, ps[i], ps[j], d))
    print('creatures check:', 'clean' if not bad else '%d problem(s)' % bad)
    return 1 if bad else 0


# ------------------------------------------------------------------------------------------------ the farm's ground and the night
def farm_ground(w, h, x0=0, y0=0):
    """the farm's own grass, sampled in world space as the engine does (spr/lpc/obj/tex_grass.png, 192 px)"""
    t = np.array(Image.open(os.path.join(REPO, 'spr', 'lpc', 'obj', 'tex_grass.png')).convert('RGB'))
    yy, xx = np.mgrid[y0:y0 + h, x0:x0 + w]
    return t[yy % 192, xx % 192].astype(float)


FALL = [[0, 1], [.05, .95], [.1, .85], [.17, .68], [.25, .5], [.33, .36], [.42, .24], [.5, .16], [.6, .095], [.7, .055], [.8, .03], [.9, .012], [1, 0]]
LCOL = [[0, (255, 206, 140)], [.13, (255, 172, 92)], [.38, (255, 140, 60)], [.7, (224, 108, 42)], [1, (188, 84, 32)]]
PPM = 32


def interp(tab, u):
    return np.stack([np.interp(u, [t[0] for t in tab], [t[1][k] for t in tab]) for k in range(3)], -1)


def night_game(img, lantern=None, eyes=(), glow=None, moon=.0945):
    """full night as the game lights it (src/night362.js, src/main.js, src/lantern.js; read only): the light map is black but
    for the lantern's pool (radius 10 m, squashed .78, the flame's falloff) and the Hollow's eye glow (radius 10); the frame is
    multiplied by it, then the moonlit grade (blue, squared, a full moon with a lantern in the hand) is added. glow: a mask of
    pixels the engine would draw on the glow layer at their own colour (NOT in the game today; the install would add it)"""
    h, w = img.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    L = np.zeros((h, w, 3))
    if lantern:
        u = np.hypot(xx - lantern[0], (yy - lantern[1]) / .78) / (10 * PPM)
        a = np.minimum(1, 1.15 * np.interp(u, [t[0] for t in FALL], [t[1] for t in FALL]))
        L += interp(LCOL, np.minimum(u, 1)) * a[..., None]
        for r, col, k in ((18, (255, 232, 170), .95), (46, (255, 170, 80), .55)):
            d = np.hypot(xx - lantern[2], yy - lantern[3]) / r
            L += np.array(col) * (np.interp(d, [0, .45, 1], [k, k * .45, 0]))[..., None]
    for ex, ey, er, col, k in eyes:                                       # engine.js glowAt
        d = np.hypot(xx - ex, yy - ey) / er
        L += np.array(col) * (np.interp(d, [0, .45, 1], [k, k * .45, 0]))[..., None]
    out = img * np.minimum(L, 255) / 255
    lum = (img * (.3, .59, .11)).sum(-1, keepdims=True)
    blue = np.array((112, 134, 190.)) - (np.array((112, 134, 190.)) * (.3, .59, .11)).sum()
    cold = np.clip(lum + blue, 0, 255) * .86 + img * .14
    g = 255 * moon
    out += cold * cold / 255 * np.array((g, g, g * 1.08)) / 255 + np.array((.35, .5, 1))
    if glow is not None:
        out = np.where(glow[..., None], img, out)
    return np.clip(out, 0, 255).astype(np.uint8)


def over(img, a, x, y):
    """an RGBA sprite over an RGB float picture, its top left at x, y"""
    h, w = a.shape[:2]
    X0, Y0, X1, Y1 = max(0, x), max(0, y), min(img.shape[1], x + w), min(img.shape[0], y + h)
    s = a[Y0 - y:Y1 - y, X0 - x:X1 - x]
    m = s[..., 3] > 0
    img[Y0:Y1, X0:X1][m] = s[..., :3][m]


def foot_shadow(img, x, y, r):
    """the engine's soft foot shadow (an ellipse, 30%)"""
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    m = ((xx - x) / r) ** 2 + ((yy - y) / (r * .4)) ** 2 <= 1
    img[m] *= .7


def her(f='S'):
    """her locked idle frame 0, for scale (read only: hats.py, no hat)"""
    import hats as HS
    return HS.frame_rgba(None, 'bob', f)


def hollow_scene(dists, f, pose='stand', candle=False, art=None, w=None, h=260):
    """night on the farm: her with her tin lantern (standing S), the Hollow at each distance (metres) to her side, facing her or
    f. candle: the carved face drawn on the light layer and its light moved onto it (creatures_f.HOLLOW_CANDLE, for the
    install); without it the scene is the game's light as it is today. art: another RGBA maker (today's)"""
    w = w or 2 * 24 + 32 * int(max(dists) + 3)
    img = farm_ground(w, h)
    hx, hy = 60, h - 40
    foot_shadow(img, hx, hy, 9)
    over(img, her('S'), hx - 24, hy - 60)
    glow = np.zeros((h, w), bool)
    eyes = []
    _, _, ax, ay = CELL['hollow']
    for d in dists:
        x, y = int(hx + d * PPM), hy - 4
        a = (art or (lambda p, q: rgba('hollow', p, q)))(pose, f)
        foot_shadow(img, x, y, 16)
        over(img, a, x - ax, y - ay)
        if f != 'N' and pose != 'post':
            if candle:
                gx, gy, gr, col, k = G.HOLLOW_CANDLE[f]
                sx, sy = G.HOLLOW_STOOP[f] if pose == 'step' else (0, 0)
                eyes.append((x + gx + sx, y + gy + sy, gr, col, k))
            else:
                eyes.append((x + dict(E=1, W=-1).get(f, 0) * 9, y - 146, 10, (255, 90, 20), .9))     # main.js, today's place
        if candle:
            c = chars('hollow', pose, f)
            m = np.isin(c, list('xyz'))
            Y, X = np.nonzero(m)
            glow[Y + y - ay, X + x - ax] = True
    return night_game(img, (hx + .0, hy + 10, hx + 6, hy - 10), eyes, glow if candle else None)


def view(out):
    os.makedirs(out, exist_ok=True)
    for who in POSES:
        fr = [rgba(who, p, f) for p in POSES[who] for f in FACINGS[who]]
        w, h, ax, ay = CELL[who]
        g = farm_ground(len(fr) * w, h + 6)
        for i, a in enumerate(fr):
            foot_shadow(g, i * w + ax, ay + 1, w // 7)
            over(g, a, i * w, 0)
        im = np.dstack([g.astype(np.uint8), np.full(g.shape[:2], 255, np.uint8)])
        for nm, a in (('', im), ('_grey', C.grey(im)), ('_night', C.night(im))):
            for s in (1, 4):
                C.save(a, os.path.join(out, '%s%s_%dx.png' % (who, nm, s)), s)
    print('wrote', sorted(os.listdir(out)))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        sys.exit(check('-v' in sys.argv))
    elif cmd == 'view':
        view(sys.argv[2])
    elif cmd == 'judge':
        import creatures_judge
        creatures_judge.main(sys.argv[2])
    else:
        sys.exit(__doc__)
