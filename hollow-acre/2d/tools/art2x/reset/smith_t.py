#!/usr/bin/env python3
"""smith_t.py: Gideon at his anvil (decisions 181, 183). His arms are drawn by their joints: two bones of the lengths they have when he
stands, the fist shut on the haft; one hammer, one pair of tongs, turned and never redrawn. Two layers a frame: BACK (body, head, a far arm:
behind the anvil) and FRONT (iron, tongs, hammer, the arms over the anvil), since he stands behind it and works on top of it.
    python3 -I smith_t.py check        arms by joints, the hammer's size, the face of the hammer on the iron
The marks (px from the anvil's own foot to his soles): AT. The hit: HIT, a px in his 48 x 64 frame. Clips: CLIPS (frame names), TIMES."""
import math, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core as C
import people_m as P
import people_m3_g as G
import people_t as M

FW, FH, WHO = 48, 64, 'gideon'
AT = {'S': (1, -28), 'E': (-26, -26), 'W': (21, -24)}          # his soles from the anvil's foot, px
FACE = {f: 60 - AT[f][1] - 32 for f in AT}                      # the frame's row of the anvil's top edge
BONE = {'S': (6.6, 5.7), 'E': (6.2, 5.4), 'W': (6.2, 5.4)}       # shoulder to elbow, elbow to the middle of the fist: his standing arm's, measured in bones()
HAFT, BUTT = 10.0, 3.5                                          # the fist to the middle of the head; and what sticks out below the fist
LIGHT = (-.72, -.69)


def bones(f):
    """the standing arm out of his own typed part: the shoulder's middle (half a sleeve under its top row), the cuff, the fist's middle (half a
    fist above its last row); and how many rows it is from top to bottom"""
    x0, y0, rows = M.g(WHO, 'ARM_L' if f == 'S' else 'ARM', f)
    mid = lambda j: x0 + (rows[j].index(rows[j].strip('.')[0]) + len(rows[j].rstrip('.')) - 1) / 2
    cuff = next(j for j, r in enumerate(rows) if 'lll' in r)
    n = len(rows)
    a, e, h = (mid(4), y0 + 4), (mid(cuff), y0 + cuff + 1), (mid(n - 3), y0 + n - 3)
    return a, e, h, n


REACH = []


def joint(a, h, side, f):
    """the elbow between shoulder a and fist h, on side +1 or -1; a hand out of reach is an error, never a longer arm"""
    l1, l2 = BONE[f]
    dx, dy = h[0] - a[0], h[1] - a[1]
    d = math.hypot(dx, dy)
    if d > l1 + l2 + .3:
        raise ValueError('out of reach: from %s to %s is %.1f of %.1f' % (a, h, d, l1 + l2))
    d2 = min(max(d, abs(l1 - l2) + .01), l1 + l2 - .01)
    u = (l1 * l1 - l2 * l2 + d2 * d2) / (2 * d2)
    v = math.sqrt(max(0, l1 * l1 - u * u)) * side
    return a[0] + (dx * u - dy * v) / d, a[1] + (dy * u + dx * v) / d


def seg(px, py, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy) or 1
    t = ((px - a[0]) * dx + (py - a[1]) * dy) / n
    return t, (-(px - a[0]) * dy + (py - a[1]) * dx) / n, n      # along, across (to its left hand side), length


def blank():
    return [['.'] * FW for _ in range(FH)]


def fill(sdf, shade):
    """a shape: its line lies inside it, as in the typed parts"""
    g = blank()
    for y in range(FH):
        for x in range(FW):
            d = sdf(x, y)
            if d <= 0:
                g[y][x] = 'o' if min(d, 0) > -1 and any(sdf(x + a, y + b) > 0 for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))) else shade(x, y)
    return 0, 0, [''.join(r) for r in g]


def over(*parts):
    g = blank()
    for x0, y0, rows in parts:
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                if c != '.' and 0 <= x0 + i < FW and 0 <= y0 + j < FH:
                    g[y0 + j][x0 + i] = c
    return 0, 0, [''.join(r) for r in g]


def limb(a, b, r0, r1, tones, cut0=None, cut1=None):
    """a sleeve or a forearm from a to b, r0 thick at a and r1 at b; cut1: how far past b it ends, flat"""
    def sdf(x, y):
        t, v, n = seg(x, y, a, b)
        k = min(max(t / n, 0), 1)
        r = r0 + (r1 - r0) * k
        if cut1 is not None and t > n - .5:
            return max(abs(v) - r, t - n - cut1)
        q = (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        return math.hypot(x - q[0], y - q[1]) - r

    def shade(x, y):
        t, v, n = seg(x, y, a, b)
        k = min(max(t / n, 0), 1)
        q = (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
        r = r0 + (r1 - r0) * k
        s = ((x - q[0]) * LIGHT[0] + (y - q[1]) * LIGHT[1]) / (r - 1)
        if cut1 is not None and t > n + cut1 - 1.6:
            return 'l'
        for lim, c in tones:
            if s > lim:
                return c
        return tones[-1][1]
    return fill(sdf, shade)


SLEEVE = ((.33, 'q'), (-.42, 'n'), (-9, 'm'))
SKIN = ((.38, '4'), (-.12, '3'), (-9, '2'))
FIST = ['.oooo..', 'o4433o.', 'o43322o', 'o33222o', 'o32221o', '.oooo..']
FIST_R = ['..oooo.', '.o4433o', 'o443322', 'o433221', 'o432221', '.ooooo.']


def fist(h):
    x, y = round(h[0] - 3), round(h[1] - 2.5)
    return x, y, FIST


def arm(a, h, side, f):
    """a whole arm, its hand on something: forearm, sleeve over it, the fist"""
    e = joint(a, h, side, f)
    fx, fy = h[0] - e[0], h[1] - e[1]
    n = math.hypot(fx, fy) or 1
    w = (h[0] - fx / n * 1.5, h[1] - fy / n * 1.5)
    return e, over(limb(e, w, 3.4, 2.9, SKIN), limb(a, e, 4.1, 3.9, SLEEVE, cut1=.6)), fist(h)


def hammer(h, deg):
    """the one hammer: h the fist, deg the way the haft points from the fist to the head (0 to the right, 90 down). Its flat face looks down
    when the haft lies level: haft to the right, the face at the picture's lower end"""
    t = math.radians(deg)
    ux, uy = math.cos(t), math.sin(t)                          # along the haft
    s = 1 if ux >= -.35 else -1
    vx, vy = -uy * s, ux * s                                   # along the head, towards its face
    c = (h[0] + ux * HAFT, h[1] + uy * HAFT)
    butt = (h[0] - ux * BUTT, h[1] - uy * BUTT)

    def head(x, y):
        u, v = (x - c[0]) * ux + (y - c[1]) * uy, (x - c[0]) * vx + (y - c[1]) * vy
        half = 2.5 if v > -1.5 else 2.5 + (v + 1.5) * .28        # the peen narrows
        return max(abs(u) - half, abs(v) - 5)

    def tone(x, y):
        u, v = (x - c[0]) * ux + (y - c[1]) * uy, (x - c[0]) * vx + (y - c[1]) * vy
        lit = (x - c[0]) * LIGHT[0] + (y - c[1]) * LIGHT[1]
        return '9' if v > 3 or lit > 1.7 else '8'

    def haft(x, y):
        q, v, n = seg(x, y, butt, c)
        return max(abs(v) - 1.95, -q - .5, q - n)

    def wood(x, y):
        q, v, n = seg(x, y, butt, c)
        return 'P' if (x - butt[0] - (c[0] - butt[0]) * q / n) * LIGHT[0] + (y - butt[1] - (c[1] - butt[1]) * q / n) * LIGHT[1] > -.35 else 'L'
    c0, best = c, None
    for i in range(-2, 3):
        for j in range(-2, 3):
            c = (c0[0] + i * .2, c0[1] + j * .2)
            g = fill(head, tone)
            q = (abs(sum(k != '.' for r in g[2] for k in r) - 51), abs(i) + abs(j))
            if best is None or q < best[0]:
                best = q, g, c
    c = c0
    return fill(haft, wood), best[1], c0


def tongs(h, jaw, gap=1.5):
    """two iron reins from the fist, the rivet near the jaws, the jaws on the iron"""
    im = Image.new('RGBA', (FW, FH))
    px = im.load()
    dx, dy = jaw[0] - h[0], jaw[1] - h[1]
    n = int(max(abs(dx), abs(dy)) * 2) + 1
    ln = math.hypot(dx, dy)
    ox, oy = -dy / ln, dx / ln
    riv = .62
    dark, mid, lit = (38, 34, 44, 255), (108, 114, 128, 255), (176, 184, 196, 255)
    dots = {}
    for i in range(-int(n * .35), n + 1):
        k = i / n
        w = 1.35 * (1 - abs(k) / riv) if k < riv else -1.3 * min(1, (k - riv) / .2)
        for s, c in ((-1, lit if k > 0 else mid), (1, mid)):
            x, y = round(h[0] + dx * k + ox * w * s), round(h[1] + dy * k + oy * w * s)
            dots[x, y] = c
    for (x, y) in list(dots):
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + a, y + b) not in dots and 0 <= x + a < FW and 0 <= y + b < FH:
                px[x + a, y + b] = dark
    for (x, y), c in dots.items():
        if 0 <= x < FW and 0 <= y < FH:
            px[x, y] = c
    return im


HOT = {'o': (94, 26, 16, 255), 'd': (208, 72, 24, 255), 'm': (240, 116, 32, 255), 'h': (255, 168, 56, 255), 'w': (255, 224, 140, 255), 'g': (92, 88, 98, 255), 'k': (46, 40, 48, 255), 'r': (156, 44, 28, 255)}


def iron(x0, y1, turn=0, flip=False, lift=0, struck=False):
    """the bar he works, 13 long: hot at the free end, dark where the tongs hold it. turn 0: flat, 1: on its edge while he turns it"""
    rows = [['.ooooooooookk', 'ohwwwhhmmdrgk', 'omhhhmmmddrgk', '.ooooooooookk'],
            ['..ooooooookk.', '.ohwwwhhmdrgk', 'omhhwhhmmdrgk', 'oddmmmmdddrgk', '.ooooooooookk']][turn]
    if struck:
        rows = [r.replace('h', 'w').replace('m', 'h') if i in (1, 2) else r for i, r in enumerate(rows)]
    im = Image.new('RGBA', (FW, FH))
    for j, r in enumerate(rows):
        for i, c in enumerate(r[::-1] if flip else r):
            x, y = x0 + i, y1 - len(rows) + 1 + j - lift
            if c != '.' and 0 <= x < FW and 0 <= y < FH:
                im.putpixel((x, y), HOT[c])
    return im


SPARK = [[(-4, -1), (4, -1), (-6, -3), (6, -4)], [(-8, -2), (-7, -6), (7, -3), (10, -6), (5, -9)], [(-10, -3), (12, -4), (8, -10)]]


def sparks(at, k):
    im = Image.new('RGBA', (FW, FH))
    for i, (a, b) in enumerate(SPARK[k]):
        x, y = at[0] + a, at[1] + b
        for q, c in (((x, y), [(255, 240, 180, 255), (255, 206, 110, 255), (240, 124, 40, 255)][k]), ((x - (a > 0) + (a < 0), y + 1), [(255, 190, 80, 255), (232, 110, 36, 255), None][k])):
            if c and 0 <= q[0] < FW and 0 <= q[1] < FH and (k < 2 or i % 2 == 0 or q == (x, y)):
                im.putpixel(q, c)
    return im


PAL = None


def paint(part, face=False, under=()):
    global PAL
    PAL = PAL or P.palette(WHO, False)
    p = G.ink(part, face=face)
    if under:
        p = G.seam(p, under)
    return Image.fromarray(C.render(C.compose([(p[2], p[0], p[1])]), PAL))


def tool(part):
    global PAL
    PAL = PAL or P.palette(WHO, False)
    pal = dict(PAL, o=P.palette(WHO, False)['-'])
    return Image.fromarray(C.render(C.compose([(part[2], part[0], part[1])]), pal))


def lean(part, top, hip=0, y0=34, y1=48):
    """the trunk leant: rows from the shoulders (top px) to the hip (hip px)"""
    x, y, rows = M.full(part)
    out = []
    for j, r in enumerate(rows):
        k = min(max((y + j - y0) / (y1 - y0), 0), 1)
        d = round(top + (hip - top) * k)
        out.append(('.' * d + r)[:FW] if d >= 0 else r[-d:] + '.' * -d)
    return 0, y, out


# ---- the poses. h: the hammer's fist; a: the haft's angle; e: which way the elbow stands; t: the tongs' fist; up: the trunk's px down (+) or
# up; nod: the head's besides; tip: px the trunk leans ahead (side on); pull, turn, hold: the iron drawn back, on its edge, lifted to look at
SH = {'S': (12.0, 37.0), 'E': (19.5, 37.2), 'W': (28.5, 37.2)}                    # the near shoulder (S: the hammer's, screen left)
FAR = {'S': (36.0, 37.0), 'E': (27.5, 38.4), 'W': (20.5, 38.4)}                   # S: the tongs' shoulder; side on: the far one
T0 = {'S': (37.5, 48), 'E': (36, 45.5), 'W': (20.5, 44.5)}
POSES = {
    'S': {
        'land':   dict(h=(8.5, 47), a=0, up=1, nod=1, spark=0, struck=1),
        'press':  dict(h=(8.5, 47), a=0, up=1, nod=1, spark=1, struck=1),
        'bounce': dict(h=(8, 45), a=-10, up=1, spark=2),
        'lift1':  dict(h=(6.5, 43), a=8),
        'lift2':  dict(h=(4.5, 39), a=-18, e=-1),
        'lift3':  dict(h=(4.5, 34.5), a=-60, e=-1),
        'top':    dict(h=(5.5, 30.5), a=-102, e=-1, up=-1),
        'drop1':  dict(h=(4.5, 33.5), a=-88, e=-1),
        'drop2':  dict(h=(5.5, 41.5), a=-46, up=1, arc=(-88, -54)),
        'tapup':  dict(h=(4, 43.5), a=-20, pull=2, turn=1, tip=-1),
        'tap':    dict(h=(4, 47.5), a=12, pull=3, turn=1, nod=1, up=1, tip=-1, tick=1),
        'tapoff': dict(h=(4, 45.5), a=-2, pull=3, turn=1, up=1, tip=-1),
        'look':   dict(h=(5.5, 47.5), a=12, pull=3, hold=6, t=(38, 46), nod=2),
        'look2':  dict(h=(5.5, 47.5), a=12, pull=3, hold=6, turn=1, t=(38, 46), nod=2),
        'rest':   dict(rest=((19.5, 46.5), (28.5, 46.5))), 'breath': dict(rest=((19.5, 47.5), (28.5, 47.5)), sink=1), 'blink': dict(rest=((19.5, 46.5), (28.5, 46.5)), shut=1),
    },
    'E': {
        'land':   dict(h=(31, 45), a=0, e=1, up=1, nod=1, tip=2, spark=0, struck=1),
        'press':  dict(h=(31, 45), a=0, e=1, up=1, nod=1, tip=2, spark=1, struck=1),
        'bounce': dict(h=(31, 43.5), a=-10, e=1, up=1, tip=2, spark=2),
        'lift1':  dict(h=(30, 42.5), a=7, e=1, tip=1),
        'lift2':  dict(h=(32, 40), a=-44, e=1, tip=1),
        'lift3':  dict(h=(21.5, 36), a=-98, e=1),
        'top':    dict(h=(15, 32.5), a=-128, e=-1, up=-1, tip=-1, t=(35, 44.7)),
        'drop1':  dict(h=(21, 34.5), a=-106, e=1),
        'drop2':  dict(h=(32, 41), a=-44, e=1, up=1, tip=1, arc=(-70, -54)),
        'tapup':  dict(h=(23.5, 44), a=-22, e=1, tip=1, turn=1),
        'tap':    dict(h=(22.5, 49), a=0, e=1, up=1, nod=1, tip=1, turn=1, tick=1),
        'tapoff': dict(h=(23, 47), a=-12, e=1, up=1, tip=1, turn=1),
        'look':   dict(h=(22.5, 48.5), a=2, e=1, tip=1, hold=6, t=(36, 43), nod=1),
        'look2':  dict(h=(22.5, 48.5), a=2, e=1, tip=1, hold=6, turn=1, t=(36, 43), nod=1),
        'rest':   dict(rest=((27, 44.5), (35, 45))), 'breath': dict(rest=((27, 45.5), (35, 46)), sink=1), 'blink': dict(rest=((27, 44.5), (35, 45)), shut=1),
    },
    'W': {
        'hold':   dict(), 'jolt': dict(up=1, nod=0), 'turn': dict(turn=1, t=(20.5, 44.5)), 'blink': dict(shut=1),
    }}


def base(f, up, nod, tip):
    """the body with the knees given up px, and the head"""
    b, h = M.part(WHO, 'BODY', f), M.part(WHO, 'HEAD', f)
    top = M.shifted(lean(M.cut(b, 0, M.HIP[WHO]), tip), 0, up)
    return [b] + ([M.shifted(M.cut(b, M.HIP[WHO] + 1, 64), 0, up)] if up < 0 else []) + [top], M.shifted(h, tip, up + nod)


def arc(h, a0, a1):
    """the head's way in the air, in its own greys: broad at the head, thin behind"""
    im = Image.new('RGBA', (FW, FH))
    for i in range(41):
        k = i / 40
        t = math.radians(a0 + (a1 - a0) * k)
        for r in np.arange(HAFT + 3.5 - 4 * k, HAFT + 4.2, .4):
            x, y = round(h[0] + math.cos(t) * r), round(h[1] + math.sin(t) * r)
            if 0 <= x < FW and 0 <= y < FH:
                im.putpixel((x, y), (214, 218, 222, 255) if r > HAFT + 3 else (150, 156, 168, 255))
    return im


def frame(f, name, bar=True):
    """(BACK, FRONT): two pictures 48 x 64. bar False: the tongs alone, for a game that draws its own iron"""
    p = POSES[f][name]
    up, nod, tip = p.get('up', 0), p.get('nod', 0), p.get('tip', 0)
    B, H = base(f, up, nod, tip)
    back, front = Image.new('RGBA', (FW, FH)), Image.new('RGBA', (FW, FH))
    add = lambda im, q, **k: im.alpha_composite(paint(q, **k))
    at = lambda s: (s[0] + tip, s[1] + up)
    y, hold, turn, pull = FACE[f] - 1, p.get('hold', 0), p.get('turn', 0), p.get('pull', 0)

    def head():
        add(back, H, face=True)
        if p.get('shut'):
            add(back, M.shifted(M.blink(WHO, f), tip, up + nod))
    if 'rest' in p:                                          # both hands at the apron's band, the hammer stood on its face on the anvil
        a, b = p['rest']
        s = p.get('sink', 0)
        if f == 'E':
            _, fl, ff = arm((FAR[f][0], FAR[f][1] + s), b, 1, f)
            add(back, fl); add(back, ff)
        for q in B:
            add(back, q)
        L = [arm((SH[f][0], SH[f][1] + s), a, 1, f)] + ([arm((FAR[f][0], FAR[f][1] + s), b, -1, f)] if f == 'S' else [])
        for _, l, q in L:
            add(back, l, under=B); add(back, q, under=B)
        head()
        hx = {'S': 15, 'E': 31}[f]
        haft, hd, c = hammer((hx, y - 4), 0)
        front.alpha_composite(tool(haft)); front.alpha_composite(tool(hd))
        return back, front
    t = p.get('t', T0[f])
    t = (t[0] + pull, t[1])
    x0 = {'S': 15 + pull, 'E': 35 - pull, 'W': 0 + pull}[f]
    bit = iron(x0, y, turn, f == 'E', hold, p.get('struck')) if bar else Image.new('RGBA', (FW, FH))
    jaw = (x0 + (1 if f == 'E' else 11), y - 1.5 - hold)
    if f == 'W':
        for q in B:
            add(back, q)
        head()
        _, tl, tf = arm(at(SH[f]), t, -1, f)
        front.alpha_composite(bit); front.alpha_composite(tongs(t, jaw)); add(front, tl, under=B); add(front, tf, under=B)
        return back, front
    near = arm(at(SH[f]), p['h'], p.get('e', 1), f)
    haft, hd, c = hammer(p['h'], p['a'])
    _, tl, tf = arm(at(FAR[f]), t, 1 if f == 'E' else -1, f)
    if f == 'E':
        add(back, tl); add(back, tf)
    for q in B:
        add(back, q)
    head()
    front.alpha_composite(bit); front.alpha_composite(tongs(t, jaw))
    if f == 'S':
        add(front, tl, under=B)
    add(front, tf, under=B)
    if 'arc' in p:
        front.alpha_composite(arc(p['h'], *p['arc']))
    add(front, near[1], under=B)
    front.alpha_composite(tool(haft)); front.alpha_composite(tool(hd)); add(front, near[2], under=B)
    if 'spark' in p:
        front.alpha_composite(sparks(HIT[f], p['spark']))
    if 'tick' in p:
        for a, b in ((-4, 4), (4, 4)):
            front.putpixel((round(c[0] + a), round(c[1] + b)), (236, 238, 236, 255))
    return back, front


# ---- his way to the fire (OWNER_QUEUE 183): the iron goes back in to heat. From behind: 'stoke', the tongs reach over the hearth's lip and lay it in the coals; 'pull', his right
# hand on the grip of the bellows' chain, up and down (PULL px, as far as the grip goes in the hearth's pictures: forge_f.hearth); 'carry', his own walk with the iron held out before
# him in the tongs, on the way there (N) and back (S). One picture each: he stands before the hearth
END = {'N': ['.oo.', 'ohwo', 'owho', 'ohho', 'ohmo', 'odmo', 'ordo', 'kgrk', 'kgkk'], 'S': ['kgkk', 'kgrk', 'ordo', 'odmo', 'ohmo', 'ohho', 'owho', 'ohwo', '.oo.']}      # the same bar, pointing away or at us
PULL = (0, 4, 8)
HEARTH, BELLOWS = (2.81, 1.34), (3.234, 1.62)               # where he stands to each, in the room (people3.js)
FIRE = {
    'reach': dict(t=(9.5, 36), jaw=(9, 25)), 'over': dict(t=(11, 27.5), jaw=(11.5, 16)), 'lay': dict(t=(11, 28.5), jaw=(11.5, 18), nod=1),
    'leave': dict(t=(9.5, 33), bare=1), 'back': dict(t=(9.5, 42), bare=1),
    'pull0': dict(p=(39, 26)), 'pull1': dict(p=(39, 30), up=1), 'pull2': dict(p=(39, 34), up=2, nod=1)}
STOKE = ['reach', 'over', 'lay', 'leave', 'back', 'pull0', 'pull1', 'pull2']
CARRY = {'N': dict(t=(9, 45.5), jaw=(6.5, 34.5)), 'S': dict(t=(37, 46), jaw=(38.5, 55))}


def bar_end(f, jaw):
    im = Image.new('RGBA', (FW, FH))
    x0, y0 = round(jaw[0] - 1.5), round(jaw[1]) - (7 if f == 'N' else 1)
    for j, r in enumerate(END[f]):
        for i, c in enumerate(r):
            if c != '.' and 0 <= x0 + i < FW and 0 <= y0 + j < FH:
                im.putpixel((x0 + i, y0 + j), HOT[c])
    return im


def fire(name):
    """one picture, from behind"""
    p, im = FIRE[name], Image.new('RGBA', (FW, FH))
    up, nod = p.get('up', 0), p.get('nod', 0)
    B, H = base('N', up, nod, 0)
    add = lambda q, **k: im.alpha_composite(paint(q, **k))
    hang = lambda n: M.shifted(M.part(WHO, n, 'N'), 0, up)
    if 't' in p:                                             # his left arm goes forward, over the hearth: he stands before it, and hides what he hides
        _, l, q = arm((12, 37 + up), p['t'], 1, 'S')
        if not p.get('bare'):
            im.alpha_composite(bar_end('N', p['jaw'])); im.alpha_composite(tongs(p['t'], p['jaw']))
        add(l); add(q)
        L = B + [hang('ARM_L')]
    else:
        L = B + [hang('ARM_R')]
    for q in L[:-1]:
        add(q)
    add(L[-1], under=B)
    if 'p' in p:                                             # the right one, up beside his head
        a, h = (36, 37 + up), p['p']
        e, _, q = arm(a, h, -1, 'S')
        k = 1.5 / math.dist(e, h)
        add(limb(a, e, 4.0, 3.5, SLEEVE), under=B); add(limb((e[0] + (h[0] - e[0]) * .25, e[1] + (h[1] - e[1]) * .25), (h[0] - (h[0] - e[0]) * k, h[1] - (h[1] - e[1]) * k), 3, 2.8, SKIN)); add(q)
    add(H, face=False)
    return im


def carry(f, k):
    """step k of his own walk (0: standing) with the iron before him; the arm that has it keeps still and goes with the trunk"""
    c, had = CARRY[f], M.WALKS.get(WHO)
    names = (had or M.REST[WHO])[f]
    up = M.GAIT[WHO]['bob'][(k - 1) % 4] if k else 0
    if k:
        M.WALKS[WHO] = dict(had or M.REST[WHO], **{f: ' '.join(n for n in names.split() if n != 'ARM_R')})
        try:
            own = Image.fromarray(M.rgba(WHO, f, k, 'walk'))
        finally:
            if had:
                M.WALKS[WHO] = had
            else:
                del M.WALKS[WHO]
    else:
        B, H = base(f, 0, 0, 0)
        own = Image.new('RGBA', (FW, FH))
        for q in B:
            own.alpha_composite(paint(q))
        own.alpha_composite(paint(M.part(WHO, 'ARM_L', f), under=B)); own.alpha_composite(paint(H, face=f == 'S'))
    t, jaw = (c['t'][0], c['t'][1] + up), (c['jaw'][0], c['jaw'][1] + up)
    _, l, q = arm(((12 if f == 'N' else 36), 37 + up), t, 1 if f == 'N' else -1, 'S')
    im = Image.new('RGBA', (FW, FH))
    if f == 'S':
        im.alpha_composite(own)
    im.alpha_composite(bar_end(f, jaw)); im.alpha_composite(tongs(t, jaw))
    im.alpha_composite(paint(l)); im.alpha_composite(paint(q))
    if f == 'N':
        im.alpha_composite(own)
    return im


HIT = {'S': (18, FACE['S'] - 4), 'E': (41, FACE['E'] - 4)}      # the px where the hammer's face meets the iron's upper line

# ---- his rows on the sheet: (clip, facing, layer, names). Nine to a row; the front's row is always the next one
SWING = ['lift1', 'lift2', 'lift3', 'top', 'drop1', 'drop2', 'land', 'press', 'bounce']
WORK = ['tapup', 'tap', 'tapoff', 'look', 'look2', 'rest', 'breath', 'blink']
HOLD = ['hold', 'jolt', 'turn', 'blink']
ROWS = [(c, f, l, n) for c, f, n in (('hammer', 'S', SWING), ('smith', 'S', WORK), ('hammer', 'E', SWING), ('smith', 'E', WORK), ('hold', 'W', HOLD)) for l in (0, 1)]
ROWS += [('stoke', 'N', 0, STOKE), ('carry', 'N', 0, range(9)), ('carry', 'S', 0, range(9))]                   # (one picture each)
MS = {'lift1': 80, 'lift2': 80, 'lift3': 80, 'top': 120, 'drop1': 40, 'drop2': 40, 'land': 40, 'press': 80, 'bounce': 80, 'tapup': 120, 'tap': 80, 'tapoff': 120, 'look': 480, 'look2': 480}


def row(r):
    """a row of the sheet, 432 x 64"""
    c, f, layer, names = ROWS[r]
    im = Image.new('RGBA', (9 * FW, FH))
    for k, n in enumerate(names):
        im.paste(fire(n) if c == 'stoke' else carry(f, n) if c == 'carry' else frame(f, n)[layer], (k * FW, 0))
        if c == 'hold':                                      # and once more without the iron, for the game that draws its own
            im.paste(frame(f, n, False)[layer], ((k + 4) * FW, 0))
    return im


def check():
    """the arms by their joints against the standing arm, the hammer's px in every frame, its face on the iron as it lands"""
    bad = []
    st = {}
    for f in 'SE':
        a, e, h, n = bones(f)
        st[f] = math.dist(a, e) + math.dist(e, h), n
        print('standing, %s: shoulder to elbow %.1f, elbow to fist %.1f, together %.1f; %d rows; at work %.1f, %d rows' % (f, math.dist(a, e), math.dist(e, h), st[f][0], n, sum(BONE[f]), round(sum(BONE[f]) + 7)))
    st['W'], lens = st['E'], []
    for f in POSES:
        for n, p in POSES[f].items():
            up, tip = p.get('up', 0), p.get('tip', 0)
            at = lambda s: (s[0] + tip, s[1] + up)
            if 'rest' in p:
                k = p.get('sink', 0)
                L = [((SH[f][0], SH[f][1] + k), p['rest'][0], 1), ((FAR[f][0], FAR[f][1] + k), p['rest'][1], 1 if f == 'E' else -1)]
            else:
                t = p.get('t', T0[f])
                L = [(at(SH[f] if f == 'W' else FAR[f]), (t[0] + p.get('pull', 0), t[1]), 1 if f == 'E' else -1)] + ([(at(SH[f]), p['h'], p.get('e', 1))] if 'h' in p else [])
            for a, h, s in L:
                e = joint(a, h, s, f)
                d = math.dist(a, e) + math.dist(e, h)
                lens.append(d - st[f][0])
                if abs(lens[-1]) > 1:
                    bad.append((f, n, 'arm', round(d, 1)))
    print('%d arms by their joints: %+.1f to %+.1f px against standing' % (len(lens), min(lens), max(lens)))
    H = [(f, n) for f in 'SE' for n in POSES[f] if 'h' in POSES[f][n]]
    num = [sum(c != '.' for r in hammer(POSES[f][n]['h'], POSES[f][n]['a'])[1][2] for c in r) for f, n in H]
    print('hammer head, px in %d frames: %d to %d (drawn flat: %d)' % (len(H), min(num), max(num), sum(c != '.' for r in hammer((20, 40), 0)[1][2] for c in r)))
    for f in 'SE':
        for n in ('land', 'press'):
            p = POSES[f][n]
            g = hammer(p['h'], p['a'])[1][2]
            low = max(y for y, r in enumerate(g) if set(r) != {'.'})
            xs = [x for x, c in enumerate(g[low]) if c != '.']
            bar = iron({'S': 15, 'E': 35}[f], FACE[f] - 1).load()
            top = min(y for y in range(FH) if bar[HIT[f][0], y][3])
            print(f, n, 'the face: row %d, x %d to %d; the iron\'s top row there %d; HIT %s; anvil\'s top row %d' % (low, xs[0], xs[-1], top, HIT[f], FACE[f]))
            if low not in (top - 1, top) or not xs[0] <= HIT[f][0] <= xs[-1]:
                bad.append((f, n, 'face', low, top))
    # the bellows: his fist on the grip in each of the hearth's three pictures (its own rows, forge_f.hearth), where he stands to it
    X, Y = 12 + BELLOWS[0] * 32 - 24, 100 + BELLOWS[1] * 32 - 60
    for i, down in enumerate(PULL):
        x, y = FIRE['pull%d' % i]['p']
        gx, gy = 82 - 72 + 120.5, 142 - 131 + 106.5 + down
        print('grip %d: his fist %.1f, %.1f px from its middle' % (i, X + x - gx, Y + y - gy))
        if abs(X + x - gx) > 6 or abs(Y + y - gy) > 1.5:
            bad.append(('pull%d' % i, 'off the grip'))
    for n, p in FIRE.items():                                # (arm() refuses what is out of reach)
        fire(n)
    return bad


if __name__ == '__main__':
    print('FAULTS', check() or 'none')
