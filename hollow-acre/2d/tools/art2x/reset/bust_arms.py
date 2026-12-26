#!/usr/bin/env python3
"""THE WOMEN'S ARMS AND HANDS for every talk-box portrait (docs/PORTRAITS_NEW.md), on the men's brush box (bust_men.Fig): typed once,
for the left and the right of the picture. The light is the box's own, from the upper left on both.

THE MEASURES, on a head of 60 from crown to chin (python3 bust_arms.py measures reads them off the outlines): shoulder to elbow
45 to 50, elbow to wrist 36 to 41, the upper half longer by a fifth to a quarter (the hand on the hip by a third: that forearm comes
toward us); a hand 26 to 28, a fifth narrower than a man's with longer fingers; the wrist 7, the forearm 12 a third of the way below the elbow, the upper arm 11.

  arm(f, pose, side, at)     'hip' the hand on the side of the hip, 'hang' hanging, 'hold' holding a flat thing, 'clasp' folded hands
  hand(f, pose, side, at)    the hand; for 'hold' draw the thing next, then thumb(f, side, at). 'fist' closes round a grip (Otto's
                             fist, made a woman's), 'hug' lies flat across her
                             front, 'curl' bends its fingers round the edge of a book held against her side; 'belt' has its thumb
                             hooked behind a belt: hook(f, side, at), the belt, then hand
  clasp(f, x, y)             two folded hands, their middle at (x, y)
  sleeve(f, pose, side, at, mat, grow)   cloth over the arm, with its folds at the elbow; to: how far down it goes (0..1)
  rolled(f, pose, side, at, mat, t)      a sleeve rolled up above the elbow
  side: 'L' or 'R' of the picture; at: the shoulder joint (cell px); on: the forms a shadow may fall on

  python3 bust_arms.py sheet <out.png> [1|3] [grey] | measures

The outlines are typed for the left arm with its shoulder joint at (34, 106); the right arm is the same outline turned over.
"""
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bust_men import CH, CW, Fig, spline, tube  # noqa: E402

J = (34.0, 106.0)
SKIN = ['#7a3b33', '#b4685a', '#d18c74', '#e5ab8d', '#f3c3a2', '#fcdcbd', '#fff0dc']
CUT = '#8d4a3e'                               # the thin line between two fingers
CAP = [(40, 99.6), (34.4, 100.4), (29.8, 103.4), (27, 107.6), (26, 111.6)]
PIT = [(42.2, 115.2), (43.6, 106)]
ARMS = {
    'hip': CAP + [(24.4, 118), (19.6, 126.4), (14.4, 134.6), (10.2, 139.6), (7.8, 143, 1), (10.2, 148.4), (14.4, 155), (20, 162.8), (25.6, 171), (29.4, 175.4), (35, 169.4), (32.4, 164.4), (28, 157), (24, 149.6),
                  (22, 143.6), (24.4, 137.6), (29, 131), (34.4, 125), (38.8, 119.4)] + PIT,
    'hang': CAP + [(25.2, 120), (23.4, 129), (21.6, 137.4), (20.8, 142.6), (20.4, 147, 1), (22, 152.4), (24, 162), (27, 173), (29.6, 183), (33, 185.4), (36.6, 182.4), (35.8, 172.6), (34.6, 162), (33, 151.6),
                   (32.4, 144.4), (33.4, 137), (35.4, 129), (38.6, 121.6)] + PIT,
    'belt': CAP + [(24.8, 119), (21.6, 129), (18.6, 137.6), (17, 142), (16.4, 145.4, 1), (18.6, 150.6), (22.4, 158.6), (27.4, 168.6), (31.4, 177), (35, 178.6), (38.2, 175), (36.4, 167), (33.8, 158), (30.6, 149.4),
                   (29, 143), (30.8, 136.6), (34.4, 129), (38.6, 121.4)] + PIT,
    'hold': CAP + [(25.4, 120), (24, 130), (22.2, 140), (20.8, 146.6), (21, 152.4, 1), (25, 155.4), (33, 155.4), (43, 152), (53, 147.8), (60, 144.6), (61.4, 140.2), (57.6, 137.6), (49, 139.6), (40, 141.6),
                   (34.6, 141.8, 1), (35.4, 132), (38.2, 123.6)] + PIT,
    'clasp': CAP + [(25, 120), (22.4, 130), (19.4, 139.6), (17, 146.6), (16.6, 151.4, 1), (21, 155.6), (30, 161.6), (40, 169), (48, 175.6), (51.6, 174.6), (54, 169.4), (49, 164.6), (41, 158), (34, 151),
                    (30, 145), (31.4, 138.6), (35, 130.6), (38.6, 123)] + PIT,
}
ARMS['fist'] = ARMS['hold']
# 'rest': hanging easily, the hand on top of a bag at her side; 'offer': the level forearm coming toward us, a thing held out
ARMS['rest'] = CAP + [(24.8, 119), (21.6, 129), (18.4, 138), (16.6, 143), (16.2, 147.4, 1), (19.4, 153), (25, 160), (31, 167.6), (35.4, 174), (41, 170), (38, 164), (33.6, 156.4), (30, 149.6), (29, 144), (30.8, 137),
                      (34.4, 129), (38.6, 121.4)] + PIT
ARMS['offer'] = CAP + [(25.2, 120), (23, 130), (20.6, 140), (18.8, 147), (18.8, 153, 1), (22.4, 158.4), (29, 160.6), (38, 159.4), (46.6, 156.6), (52, 153.6), (53.4, 148.8), (50.6, 145), (44, 145), (38.6, 144.2), (34, 142.6, 1), (35, 132.6),
                       (38.2, 123.6)] + PIT
WRIST = {'hip': (27.4, 177), 'hang': (33, 183.6), 'hold': (60, 141), 'clasp': (51.4, 172), 'belt': (34.6, 176)}
# where the arm bends: the bone at the elbow, the crease inside it, the knob of the wrist
BEND = {'hip': ((11.6, 143.4), [(23.4, 138.6), (20, 144), (15, 147)], (28.8, 168)), 'hang': ((22, 146.4), [(33.4, 142), (29.4, 146.6), (24, 148)], (31, 180)), 'belt': ((18.6, 144.6), [(30, 141), (26, 145.6), (20.6, 147)], (32, 173)),
        'hold': ((23, 151), [(35.4, 139), (31, 144.6), (25, 149)], (56.6, 143)), 'clasp': ((18.6, 150.6), [(31, 143), (26.4, 148.6), (20, 151)], (48, 171.6))}
BEND['rest'] = (18.6, 147), [(30, 141.6), (26, 146.4), (20.6, 148)], (35.4, 170)
BEND['offer'] = (22, 151.6), [(34.4, 140.4), (29.6, 146.4), (23.6, 150)], (49, 151)
BEND['fist'], WRIST['fist'] = BEND['hold'], WRIST['hold']


# an arm bent back on itself is two pieces, the forearm over the upper arm: 'up' the hand at her collar, the elbow in front of her ribs;
# 'strap' the hand at the strap on her chest
TWO = {
    'up': (CAP + [(27.2, 120), (30, 132), (33.6, 143), (36.8, 150.6), (42, 155.6), (48, 153), (47.4, 145.4), (44, 134), (42.4, 124)] + PIT,
           [(37.2, 147.6), (37.6, 153), (40.6, 157), (45, 158), (49.6, 155.6), (51.6, 149.6), (52, 141), (51.8, 131), (51.2, 123), (50.8, 118.8), (43.9, 118), (42.6, 124), (40.6, 132), (38.4, 140.6)]),
    'strap': (CAP + [(25.8, 120), (25.8, 132), (25.4, 143), (25.6, 151), (28.4, 157), (33, 158.4), (37.4, 155), (38, 146), (37.2, 135), (38.4, 124)] + PIT,
              [(26, 150.6), (26.6, 156), (31, 159), (36.4, 157), (41.6, 148.6), (46.4, 138.4), (49.6, 132), (51.8, 127.6), (45.6, 123.8), (43, 127.4), (39, 132.8), (32.2, 141.6), (27.6, 147)]),
}
WRIST.update(rest=(38.4, 172.4), offer=(52, 149.4), up=(47.4, 119.4), strap=(48.6, 125.8), under=(60, 148.4), hip=(31.6, 170.6))
ELBOW = {'up': (44, 152.6), 'strap': (31, 153)}


def turn(q, side, at):
    k = 1 if side == 'L' else -1
    return [(at[0] + k * (p[0] - J[0]), at[1] + p[1] - J[1]) for p in q]


def crisp(q):
    """a corner is a point typed twice (the box's smooth line)"""
    out = []
    for p in q:
        out += [p[:2]] * (2 if len(p) > 2 else 1)
    return out


def shape(pose, belly=1.6):
    """the typed outline with its elbow rounded (the outer corner drawn 2.8 px in) and the forearm's belly, a third down, out on either side"""
    q = [tuple(p) for p in ARMS[pose]]
    i = [k for k, p in enumerate(q) if len(p) > 2][0]
    E, I, V = q[i][:2], BEND[pose][1][0], WRIST[pose]
    n = math.hypot(I[0] - E[0], I[1] - E[1])
    b0, b1 = math.atan2(E[1] - q[i - 1][1], E[0] - q[i - 1][0]), math.atan2(q[i + 1][1] - E[1], q[i + 1][0] - E[0])
    r = 2.8 * min(1.0, abs((b1 - b0 + math.pi) % (2 * math.pi) - math.pi) / math.radians(50))       # a hanging arm has no corner to round
    q[i] = (E[0] + r * (I[0] - E[0]) / n, E[1] + r * (I[1] - E[1]) / n)
    L = math.hypot(V[0] - E[0], V[1] - E[1])
    ux, uy = (V[0] - E[0]) / L, (V[1] - E[1]) / L
    mx, my = (E[0] + I[0]) / 2, (E[1] + I[1]) / 2                             # the forearm's middle line starts between corner and crease
    out = []
    for p in q:
        t = ((p[0] - E[0]) * ux + (p[1] - E[1]) * uy) / L
        if len(p) == 2 and p != q[i] and 0.06 < t < 0.94:
            c = (mx + (V[0] - mx) * t, my + (V[1] - my) * t)
            s = 1 if (p[0] - c[0]) * -uy + (p[1] - c[1]) * ux > 0 else -1
            d = belly * s * math.exp(-((t - 0.3) / 0.27) ** 2)
            p = (p[0] - uy * d, p[1] + ux * d)
        out.append(p)
    return out


def axis(pose, side, at):
    """elbow and wrist in cell px, for a cuff"""
    e = ELBOW[pose] if pose in TWO else [q for q in ARMS['low' if pose == 'under' else pose] if len(q) > 2][0][:2]
    return turn([e, WRIST[pose]], side, at)


def cuff(f, pose, side, at, mat, a=5.6, b=-0.6, r=(5.6, 5.4), lower=0.1, on=None, name=None, k=0.7):
    """the end of a sleeve: from a px before the wrist to b px before it"""
    e, (x, y) = axis(pose, side, at)
    n = math.hypot(x - e[0], y - e[1])
    u, v = (x - e[0]) / n, (y - e[1]) / n
    f.form(name or 'cuff' + side, tube([(x - a * u, y - a * v), (x - b * u, y - b * v)], r, cap=False), mat, k=k, lower=lower, cast=((round(u), round(v), 1.2),), cast_on=on or ['hand' + side])


def outline(pose, side, at, belly=1.6):
    return spline(turn(crisp(shape(pose, belly)), side, at))


def grow(poly, d):
    """an outline d px wider all round: cloth over a limb"""
    P = np.array(poly, float)
    P = P[np.r_[True, np.hypot(*np.diff(P, axis=0).T) > 1e-6]]
    a, b = np.roll(P, 1, 0), np.roll(P, -1, 0)
    t = b - a
    t /= np.hypot(*t.T)[:, None] + 1e-9
    s = 1 if np.sum(P[:, 0] * b[:, 1] - b[:, 0] * P[:, 1]) > 0 else -1
    return [tuple(p) for p in P + d * s * np.c_[t[:, 1], -t[:, 0]]]


def arm(f, pose, side, at, mat='skin', name=None, on=None, lower=0.0):
    n = name or 'arm' + side
    P = lambda q: turn(q, side, at)
    k = 1 if side == 'L' else -1
    if pose in TWO:
        f.form(n, spline(P(TWO[pose][0])), mat, k=0.85, lower=lower + 0.35, cast=((k, 1, 1.0), (k, 3, 0.6)) if on else (), cast_on=on)
        f.glow(n, P([(30.6, 109)])[0], 5, 9, 0.5)
        f.form(n + '.b', spline(P(TWO[pose][1])), mat, k=0.85, lower=lower, group=n + 'b', cast=((k, 1, 1.2), (k, 3, 0.7)), cast_on=[n] + list(on or []))
        x, y = ELBOW[pose]
        f.melt(P([(x - 10, y - 14), (x + 1.4, y - 14), (x + 9, y - 6), (x + 9, y + 8), (x - 10, y + 8)]))                 # one bent arm: a line only in its crease
        f.glow(n, P([(x, y + 1)])[0], 2.4, 2.2, 0.9)
        return n
    f.form(n, outline(pose, side, at, getattr(f, 'belly', 1.6)), mat, k=0.85, lower=lower, cast=((k, 1, 1.0), (k, 3, 0.6)) if on else (), cast_on=on)
    bone, crease, knob = BEND[pose]
    f.fold(n, P(crease), w=4.0, d=1.1, lip=0.5, side=k, ends=(0.05, 0.75))                 # the crease inside the elbow
    f.glow(n, P([bone])[0], 2.6, 2.4, 1.3)                                                   # the bone of the elbow, a shade below it
    f.glow(n, P([(bone[0] + 2.4, bone[1] + 5.4)])[0], 4, 3, -0.8)
    f.glow(n, P([(30.6, 109)])[0], 5, 9, 0.5)                                                 # the round of the shoulder
    f.glow(n, P([knob])[0], 1.7, 1.7, 0.7)
    return n


def shoulder(f, side, at):
    """a bare shoulder runs into the chest: no line but in the armpit"""
    f.melt(turn([(20, 94), (48, 94), (48, 112.4), (40, 114.6), (36, 112), (20, 108)], side, at))


# the hands: the back with its round heel, four fingers of their own lengths (index first: line and half widths), a light on each knuckle,
# the thumb (its line and half widths)
def _f(*q):
    return [(q[k:k + 3], w) for k, w in zip(range(0, 12, 3), ((2.3, 2.3, 1.6), (2.4, 2.3, 1.6), (2.3, 2.2, 1.5), (2.0, 1.9, 1.3)))]


HANDS = {
    'hip': dict(back=[(28.6, 174.4), (31.6, 169), (37, 167.2), (43, 168.4), (46.4, 171.6), (46, 177), (42.4, 181.2), (36, 181.6), (31, 179.4)],
                fingers=_f((44.4, 171), (50.4, 172.8), (55.8, 176.4), (44.4, 174.2), (50.6, 176.2), (55.6, 180), (43, 177.2), (48.8, 179.4), (52.6, 183), (40.4, 179.8), (45, 182), (48.2, 184.8)),
                lines=[[(46.6, 173), (51, 174.6), (55, 178)], [(46, 176.4), (50.4, 178), (53.4, 181.2)]], knuckles=[(43.8, 170.8), (44, 174.2), (42.4, 177.6)],
                thumb=([(36, 171.8), (41, 168), (45, 164.6)], (2.9, 2.8, 2.3))),
    'hang': dict(back=[(29.6, 183), (36.6, 181.6), (39.6, 186), (39.8, 192), (38, 195.6), (30.6, 195.4), (27.8, 190)],
                 fingers=_f((37.8, 193), (38.4, 200), (37, 205.6), (34.6, 194), (34.8, 202), (34.4, 208.2), (31.6, 193.6), (31.4, 200.6), (31.8, 206.2), (29.4, 192), (28.8, 197.4), (29.4, 201.6)),
                 knuckles=[(30.4, 193.6), (34.2, 194.6), (38, 194)], thumb=([(37.6, 185), (39.8, 190), (40.4, 195.6)], (2.5, 2.3, 1.6))),
    'belt': dict(back=[(30.6, 176.4), (37.6, 174.6), (41.4, 178), (42.4, 183), (40, 187.6), (32.6, 188), (28.8, 183)],
                 fingers=_f((39.4, 185.6), (41.4, 191.6), (41.4, 196.4), (36, 187), (37.4, 193.6), (37.6, 199), (32.8, 186.8), (33.4, 192.6), (34, 197.4), (30.2, 184.8), (30, 189.6), (30.8, 193.4)),
                 knuckles=[(32, 186), (36, 187), (40, 186)], thumb=([(35.4, 174.4), (39.8, 175.6), (42.6, 178.4), (43.6, 183)], (3.3, 3.1, 2.8, 2.4))),
    'hold': dict(back=[(57, 140.4), (59.6, 136), (66.6, 134), (72.6, 135.4), (75, 140), (72.4, 145.6), (66, 148), (59.4, 146)],
                 fingers=_f((71.6, 136.6), (79, 134.8), (85, 135.8), (72.4, 140), (80, 138.8), (87, 140.4), (71.4, 143.6), (78.4, 143), (84, 144.8), (68.8, 146.2), (74.4, 146.8), (78.6, 148.6)),
                 knuckles=[(72.4, 136.8), (73, 140.4), (71.4, 144.2)], thumb=([(61.6, 139), (66.4, 134.8), (72, 131.6)], (3.2, 2.6, 1.8))),
}


def _moved(d, dx, dy):
    T = lambda q: [(x + dx, y + dy) for x, y in q]
    return dict(lines=[T(q) for q in d.get('lines', [])], back=T(d['back']), fingers=[(T(q), w) for q, w in d['fingers']], knuckles=T(d['knuckles']), thumb=d['thumb'] and (T(d['thumb'][0]), d['thumb'][1]))


def _turned(d, deg, a, b, lift=None):
    """a hand turned about its wrist a and carried to the wrist b"""
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    T = lambda q: [(b[0] + c * (x - a[0]) - s * (y - a[1]), b[1] + s * (x - a[0]) + c * (y - a[1])) for x, y in q]
    t = d['thumb']
    return dict(back=T(d['back']), fingers=[(T(q), w) for q, w in d['fingers']], knuckles=T(d['knuckles']), thumb=(T(t[0]), t[1]))


# THE FLAT HAND, typed once: the wrist at 0,0, the fingers to the right, the thumb above. Its back is one round shape with its outline, the three
# long fingers are one shape with two lines in a middle tone that darken only between the tips, the little one lies half under them
FLAT = dict(back=[(-3, -3.5), (2.4, -4.6), (7.6, -6), (12, -6.2), (15, -4), (15.4, 1), (13, 5.8), (8, 6.8), (2.6, 5.2), (-3, 3.7)],
            mitt=[(9, -6), (14, -6.3), (19, -5.8), (23.4, -4.4), (25.4, -2.6), (27.2, -1), (27.6, 0.8), (26, 2.4), (25, 4), (22.6, 5.2), (18, 5.6), (13, 5.8), (9, 5.4)],
            small=([(10.4, 4.6), (15.4, 7), (20, 7.4)], (2.3, 2.1, 1.5)), lines=[[(15, -2.4), (20, -2.3), (25.8, -2)], [(14.8, 1.6), (20, 2), (25.6, 2.6)]],
            pinch=dict(mitt=[(9, -5.4), (14, -5.6), (18, -4.6), (20, -2.6), (20.6, 0), (19.6, 2.6), (17.4, 5), (14, 6.2), (9, 5.6)], small=([(10.4, 4.4), (14, 6.4), (16.4, 6)], (2.3, 2.1, 1.8)),
                       first=([(12, -4), (18, -8), (24, -9)], (2.6, 2.4, 1.7)), thumb=([(2.6, -2.8), (9, -8.6), (16.4, -12.2), (22.8, -11.8)], (3.0, 2.7, 2.3, 1.7)), lines=[[(13.6, -1.4), (17, -1.4), (20, -0.8)], [(13.6, 2), (17, 2.4), (19.4, 2.6)]]),
            curl=dict(mitt=[(9, -6), (14, -6.8), (18.4, -6.4), (21.2, -4.8), (21.8, -2.8), (22.8, -1), (22.8, 1.2), (21.6, 2.8), (21, 4.6), (18.8, 5.8), (14, 6), (9, 5.4)], small=([(10.4, 4.8), (14.4, 7.4), (17.6, 7.6)], (2.3, 2.2, 1.8)),
                      lines=[[(14.8, -2.7), (18.4, -2.9), (22, -2.9)], [(14.6, 1.4), (18.6, 1.7), (22.4, 1.9)]]),
            knuckles=[(13.6, -4.2), (14.4, -0.4), (13, 3.4)], thumb=([(3, -2.6), (8.6, -7), (14.4, -9.2)], (3.0, 2.6, 1.9)), web=[(5, -4), (9, -8), (13, -6)])
# pose: the way it points in degrees (0 right, 90 down) and how far its fingers bend
FLATS = {'hip': (14, 20), 'rest': (30, 14), 'offer': (-4, 8), 'hug': (24, 6), 'curl': (24, 16), 'belt': (84, 6), 'hang': (86, 4), 'hold': (-4, 8), 'low': (-4, 8), 'under': (-2, 4), 'strap': (-50, 4), 'up': (-45, 10)}


def flat(f, pose, side, at, mat='skin', n=None, on=None, lower=0.0, deg=None, bend=None, thumb='along', s=1.0, group=None):
    """the flat hand at the wrist of a pose. thumb: 'along' | 'root' (it goes back round the waist) | None (drawn later, or hidden) | 'pinch' (it meets the first finger: a tape's end)"""
    n, w, s = n or 'hand' + side, WRIST[pose], {'hip': 0.88, 'side': 0.95}.get(pose, 1.0) if s == 1.0 else s     # on the hip it is seen a little from its end
    a, b = FLATS.get(pose, (0, 0))
    a, b = a if deg is None else deg, b if bend is None else bend
    c_, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))

    def P(q):
        out = []
        for x, y in q:
            y += math.tan(math.radians(b)) * max(x - 11, 0) ** 2 / 22
            out.append((w[0] + s * (c_ * x - s_ * y), w[1] + s * (s_ * x + c_ * y)))
        return turn(out, side, at)
    c = dict(cast=((0, 1, 1.3), (1, 2, 0.7)), cast_on=on) if on else {}
    H, mid = dict(FLAT, **(FLAT['pinch'] if thumb == 'pinch' else FLAT['curl'] if pose in ('curl', 'strap', 'belt') else {})), f.ramps[mat][2]
    q, r = H['small']
    f.form(n + '.f3', tube(P(q), [v * s for v in r]), mat, k=0.7, group=n + 's', inner=CUT, lower=lower + 0.5, **c)
    f.form(n + '.f0', spline(P(H['mitt'])), mat, k=0.55, group=n, inner=CUT, lower=lower + 0.1, cast=((0, 1, 1.0),) + c.get('cast', ()), cast_on=[n + '.f3'] + list(on or []))
    f.form(n, spline(P(H['back'])), mat, k=0.6, group=n, lower=lower, **c)
    if thumb == 'pinch':
        f.form(n + '.f1', tube(P(H['first'][0]), [v * s for v in H['first'][1]]), mat, k=0.8, group=n + 'i', inner=f.ramps[mat][1], lower=lower, cast=((0, 1, 1.2),), cast_on=[n, n + '.f0'])
        f.melt(P([(6, -7), (14.6, -8.4), (14.6, -1.6), (6, 0)]))
    if 'curl' in (pose, 'curl' * (pose == 'strap')):                                # the fingers bend round the thing's edge: their ends turn from the light
        f.plane(n + '.f0', P([(18.6, -8), (24, -8), (24, 8), (18.6, 8)]), -0.9, 0.8)
    for q in H['lines']:
        f.ink(P(q), [mid, mid, CUT], on=[n, n + '.f0'])
    for q in H['knuckles']:
        f.glow(n, P([q])[0], 2.0, 1.7, 0.8)
        f.glow(n + '.f0', P([q])[0], 2.0, 1.7, 0.8)
    if thumb:
        q, r = H['thumb'] if thumb != 'root' else ([(2, -2.4), (5.6, -5), (8.6, -6.4)], (3.0, 2.6, 1.6))
        f.form(n + '.t', tube(P(q), [v * s for v in r]), mat, k=0.8, group=n + 't', inner=CUT, lower=lower, cast=((0, 1, 1.0), (1, 1, 0.7)), cast_on=[n, n + '.f0', n + '.f1'] + list(on or []))
        f.melt(P([(-4, -9), (7, -9), (7, 5), (-4, 5)]))
    f.melt(P([(-7, -6), (4, -6), (4, 7), (-7, 7)]))
    return n


# 'hug': the folded arm laid across a thing (a book) held against her side: the hand round its far edge, the thumb along its front
for _p in ('hug', 'curl'):
    ARMS[_p], BEND[_p], WRIST[_p] = ARMS['clasp'], BEND['clasp'], WRIST['clasp']
# 'side': the elbow out, the hand OUT on the hip bone at her side, its fingers down over it and the thumb behind; 'cradle': the forearm comes forward
# under a book held up against her ribs, the fingers along its lower edge: draw the hand, the book, then palm_thumb
ARMS['side'] = CAP + [(24.4, 118), (19, 126.2), (13.4, 133.4), (9.4, 137.6), (7, 141.6, 1), (8.6, 147.4), (12.8, 154.6), (19.4, 161.8), (25.6, 168), (29, 171), (35.4, 165.4), (33.6, 161), (30.2, 154.6), (26.2, 148.4),
                      (23, 142.8), (24.8, 137.4), (29.2, 131), (34.6, 125), (38.8, 119.4)] + PIT
ARMS['cradle'] = CAP + [(25, 120), (22.4, 131), (19.2, 141), (17, 148.4), (16.6, 153.8, 1), (20.8, 159.8), (29.6, 165.2), (39.4, 169.4), (47.4, 171.6), (51, 169.2), (51.8, 163.6), (48, 159.8), (41.2, 155.8), (34.8, 151),
                        (30.8, 145.4), (32, 138.6), (35.2, 130.8), (38.6, 123)] + PIT
WRIST['side'], BEND['side'] = (31.4, 167.4), ((10.2, 142.2), [(24, 137.8), (19.6, 143), (14, 146)], (27.4, 163.4))
WRIST['cradle'], BEND['cradle'] = (50.6, 167), ((18.4, 153), [(31.4, 143.6), (26.6, 149), (20.4, 151.6)], (46, 163))
FLATS['side'], FLATS['cradle'] = (56, 14), (-3, 2)


def palm_thumb(f, pose, side, at, mat='skin', on=None, q=((2.4, 1.4), (7.2, -4.6), (9.4, -9.6), (10.8, -15)), r=(4.4, 3.4, 2.9, 2.2), edge='#6a2c26'):
    """the thumb of the hand under a book, up over its cover: it grows out of the ball of the hand, a dark edge round it on the cover"""
    a, w, n = math.radians(FLATS[pose][0]), WRIST[pose], 'hand' + side
    P = lambda q: turn([(w[0] + math.cos(a) * x - math.sin(a) * y, w[1] + math.sin(a) * x + math.cos(a) * y) for x, y in q], side, at)
    f.form(n + '.t', tube(P(q), r), mat, k=0.8, group=n, inner=CUT, cast=((-1, 1, 1.3), (1, 1, 1.0), (-2, 2, 0.6)), cast_on=on)
    f.glow(n + '.t', P([q[-1]])[0], 1.8, 1.8, 0.8)
    f.melt(P([(-4, -4), (9, -4), (9, 7), (-4, 7)]))
    m, e = f.where(n + '.t'), np.zeros((CH, CW), bool)
    e[1:], e[:-1] = m[:-1], m[1:]
    e[:, 1:] |= m[:, :-1]
    e[:, :-1] |= m[:, 1:]
    e &= f.where(on)
    f.over[e], f.on[e] = [int(edge[k:k + 2], 16) for k in (1, 3, 5)], True


# 'low': the 'hold' arm with its forearm level: the thing sits 7 px lower
ARMS['low'] = CAP + [(25.2, 120), (23.2, 130), (21, 140), (19.4, 147), (19.6, 153, 1), (23, 158), (31, 160), (42, 158.4), (53, 155), (60, 152), (61.4, 147.6), (58, 144.6), (49, 145), (40, 144.4), (34, 143, 1), (35, 132.6),
                     (38.2, 123.6)] + PIT
WRIST['low'], BEND['low'], HANDS['low'] = (60, 148.4), ((22.4, 151.6), [(34.8, 140.6), (30, 146.6), (24, 150)], (56.6, 150.4)), _moved(HANDS['hold'], 0, 7.4)
HANDS['offer'] = _moved(HANDS['hold'], -8, 8.4)
HANDS['hip'] = _moved(HANDS['hip'], -4, 3)
HANDS['curl'] = _turned(dict(HANDS['hold'], fingers=[(q, (2.4, 2.4, 2.0)) for q in ([(71.6, 136.4), (76, 135), (79.4, 136)], [(72.6, 140), (77.6, 139.2), (81, 140.4)], [(71.6, 143.8), (76.4, 143.6), (79.4, 145)], [(69, 146.8), (73, 147.6), (75.6, 149.2)])]),
                        12, WRIST['hold'], (51.4, 171.0))                 # 'curl': the same hand with its fingers bent round the thing's edge
HANDS['hug'] = _turned(HANDS['hold'], 26, WRIST['hold'], (51.4, 171.4))


def hand(f, pose, side, at, mat='skin', name=None, on=None, lower=0.0, joined=True, deg=0.0):
    """joined: no line where the bare wrist runs into the hand"""
    n = name or 'hand' + side
    if pose in ('fist', 'strap'):
        return fist(f, side, at, mat, n, on, lower, deg + (FLATS['strap'][0] if pose == 'strap' else 0), WRIST[pose])
    if pose in FLATS:
        return flat(f, pose, side, at, mat, n, on, lower, thumb={'hold': None, 'low': None, 'under': None, 'belt': None, 'offer': None, 'hip': 'root', 'up': 'pinch', 'side': None, 'cradle': None}.get(pose, 'along'))
    d = HANDS[pose]
    P = lambda q: turn(q, side, at)
    c = dict(cast=((0, 1, 1.3), (1, 2, 0.7)), cast_on=on) if on else {}
    for i, (q, w) in reversed(list(enumerate(d['fingers']))):                             # the little one first, each next one over it
        f.form('%s.f%d' % (n, i), tube(P(q), w), mat, k=0.8, group=n if d.get('lines') else '%sf%d' % (n, i), inner=CUT, lower=lower + 0.12 * i, cast=((0, 1, 0.5 if d.get('lines') else 0.9),) + c.get('cast', ()), cast_on=['%s.f%d' % (n, k) for k in range(i + 1, 4)] + list(on or []))
    f.form(n, spline(P(d['back'])), mat, k=0.6, group=n, lower=lower, **c)
    for q in d.get('lines', []):                                                          # fingers held together: one shape, two dividing lines
        f.ink(P(q), CUT, on=[n] + ['%s.f%d' % (n, k) for k in range(4)])
    for q, w in d['fingers']:                                                             # no line where a finger grows out of the back
        (x, y), (u, v) = P(q)[0], P(q)[1]
        x, y = x + (u - x) * 0.12, y + (v - y) * 0.12
        f.melt([(x - 2.2, y - 2.2), (x + 2.2, y - 2.2), (x + 2.2, y + 2.2), (x - 2.2, y + 2.2)])
    for q in d['knuckles']:
        f.glow(n, P([q])[0], 1.8, 1.6, 0.9)
    if pose in ('hug', 'curl', 'hip'):
        p, w = d['thumb']
        f.form(n + '.t', tube(P(p), w), mat, k=0.9, group=n + 't', inner=CUT, lower=lower, cast=((0, 1, 1.0), (1, 1, 0.8)), cast_on=(on or []) + [n])
        x, y = P(p)[0]
        f.melt([(x - 4, y - 3), (x + 4, y - 3), (x + 4, y + 5), (x - 4, y + 5)])
    if d['thumb'] and pose == 'hang':
        p, w = d['thumb']
        f.form(n + '.t', tube(P(p), w), mat, k=0.8, group=n, lower=lower)             # it lies along the first finger: one dividing line
        f.ink(P([(36.6, 188.4), (37.4, 193), (39, 198)]), CUT, on=[n, n + '.f0'])
    if joined:
        x, y = P([WRIST.get(pose, WRIST['hang'])])[0]
        f.melt([(x - 7, y - 5), (x + 7, y - 5), (x + 7, y + 5), (x - 7, y + 5)])
    return n


def tip(pose, side, at, q=(24.6, -10.8)):
    """a place on the flat hand in cell px (as typed: before f.at): the tips of thumb and first finger"""
    a, w = math.radians(FLATS[pose][0]), WRIST[pose]
    return turn([(w[0] + math.cos(a) * q[0] - math.sin(a) * q[1], w[1] + math.sin(a) * q[0] + math.cos(a) * q[1])], side, at)[0]


def hook(f, side, at, mat='skin', on=None, lower=0.0):
    """the thumb of the 'belt' hand: draw it first, then the belt over it, then the hand"""
    p, w = HANDS['belt']['thumb']
    f.form('hook' + side, tube(turn(p, side, at), w), mat, k=0.9, inner=CUT, lower=lower, cast=((0, 1, 1.2),), cast_on=on)


def pocket(f, side, at, mat, on=None, lower=0.0, skin='skin'):
    """the 'belt' arm's hand goes into a slanting pocket at her hip, the thumb stays out: draw the sleeve first, the cuff after"""
    P = lambda q: turn(q, side, at)
    old, slit = f.keep, [(50, 173.6), (41.6, 178.4), (32, 184.6)]
    new = f.cover([f._o(P(slit + [(18, 194), (18, 224), (66, 224), (66, 166)]))]) >= 0.5
    f.keep = new if old is None else new | old
    flat(f, 'belt', side, at, skin, on=on, lower=lower, thumb=None)
    f.keep = old
    f.form('welt' + side, tube(P(slit), (1.9, 2.1, 1.9)), mat, k=0.8, lower=lower - 0.5, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=on)
    f.form('hand%s.t' % side, tube(P([(37, 173), (42, 177), (45.4, 183.4)]), (2.9, 2.8, 2.1)), skin, k=0.8, group='hand%st' % side, inner=CUT, lower=lower, cast=((0, 1, 1.2), (1, 1, 0.8)), cast_on=list(on or []) + ['welt' + side])
    f.melt(P([(30, 168), (40, 168), (41, 176), (30, 178)]))


def thumb(f, side, at, mat='skin', on=None, name=None, pose='hold'):
    """the holding hand's thumb, on the front of the thing"""
    p, w = HANDS[pose]['thumb']
    n = (name or 'hand' + side) + '.t'
    q = turn(p, side, at)
    f.form(n, tube(q, w), mat, k=0.9, group=n, inner=CUT, cast=((1, 1, 1.2), (1, 2, 0.6)), cast_on=on)
    f.glow(n, q[-1], 1.8, 1.8, 0.8)
    f.glow(n, q[1], 1.6, 1.6, 0.5)
    x, y = q[0]
    f.melt([(x - 4, y - 3), (x + 4, y - 3), (x + 4, y + 5), (x - 4, y + 5)])           # its ball runs into the palm


def fist(f, side, at, mat, n, on, lower, deg=0.0, o=(61, 141)):
    """closed round a grip that runs up and down: Otto's, a fifth narrower. It sits at the end of the 'hold' arm"""
    c_, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg))                     # deg: the fist turned about its wrist
    P = lambda q: turn([(o[0] + c_ * (x - 44) - s_ * (y - 134), o[1] + s_ * (x - 44) + c_ * (y - 134)) for x, y in q], side, at)
    s = 0.84
    f.form(n, spline(P([(41, 137), (41.6, 131), (44.6, 126.4), (48.6, 124), (52, 126), (55.4, 132.4), (55.8, 137), (52.6, 140), (47, 142)])), mat, k=0.7, group=n, lower=lower, cast=((1, 2, 1.3), (2, 4, 0.6)), cast_on=on)
    f.form(n + '.f0', spline(P([(48.6, 126), (52.6, 123.8), (56.8, 123.8), (59, 125.6), (59.8, 128), (60.8, 130.4), (61.2, 133), (60.8, 135.6), (59.8, 137.8), (57.6, 139.8), (53.6, 140.6), (50.4, 139), (50, 132)])), mat, k=0.6, group=n + 'f', inner=CUT, lower=lower, cast=((1, 1, 0.9),),
           cast_on=(on or []) + [n])
    for q in ([(50.6, 129.6), (55, 128), (59.8, 127.6)], [(51.6, 133.4), (56, 132), (61, 131.8)], [(52, 137), (56.4, 136), (60.6, 135.8)]):
        f.ink(P(q), [f.ramps[mat][2], CUT, CUT], on=[n, n + '.f0'])
    f.plane(n + '.f0', P([(57.4, 122), (62, 122), (62.6, 141), (56.6, 141)]), -0.7, 0.8)
    f.melt(P([(46, 128), (52, 126), (53, 141), (47, 141)]))
    f.form(n + '.t', tube(P([(44, 130), (46, 124.6), (50, 121.8), (54.6, 122.6)]), [v * s for v in (3.2, 3.1, 2.8, 2.2)]), mat, k=0.9, group=n + 't', inner=CUT, lower=lower, cast=((1, 1, 1.0),), cast_on=(on or []) + [n])
    for q in ((51.4, 127.4), (52.8, 131), (54, 134.8)):
        f.glow(n, P([q])[0], 1.8, 1.4, 0.8)
        f.glow(n + '.f0', P([q])[0], 1.8, 1.4, 0.8)
    return n


def clasp(f, x=64.0, y=173.0, mat='skin', on=None):
    """two folded hands: the picture's right one lies under, its left one closes over it, one thumb across the other"""
    P = lambda q: [(x + a, y + b) for a, b in q]
    c = dict(cast=((0, 1, 1.4), (1, 3, 0.8)), cast_on=on) if on else {}
    f.form('cR', spline(P([(15, -3), (10, -7.6), (3, -8), (-3, -4), (-5, 3), (-2, 9), (5, 11), (11, 8), (15, 3.6)])), mat, k=0.6, lower=0.3, **c)
    f.form('cL.f', spline(P([(-3, -6), (4, -5), (10, -1.6), (12.6, 2), (11.6, 5), (8.6, 6), (7, 8.6), (2, 9.4), (-4, 8)])), mat, k=0.7, group='cL', inner=CUT, cast=((1, 1, 1.2),), cast_on=['cR'])
    f.form('cL', spline(P([(-14, -1), (-10.6, -6), (-4.6, -7.4), (0, -5), (2, 0), (0, 5.6), (-5, 8), (-11, 6)])), mat, k=0.6, group='cL', **c)
    for q in ([(0.4, -1), (6, 0.4), (11.6, 3)], [(-0.4, 3.6), (4, 5), (8.6, 6.6)]):
        f.ink(P(q), CUT, on='cL')
        f.fold('cL', P(q), w=1.6, d=0.8, lip=0.5, ends=(0.2, 0.1))
    for q in ((0.6, -3.4), (1, 1.2), (-1, 5.6)):
        f.glow('cL', P([q])[0], 1.8, 1.6, 0.9)
    f.form('cR.t', tube(P([(9, -6.6), (5, -9.6), (0.6, -10.4)]), (2.3, 2.2, 1.7)), mat, k=0.9, inner=CUT, cast=((0, 1, 1.0),), cast_on=['cL', 'cR'])
    f.form('cL.t', tube(P([(-8, -4.6), (-3, -7), (3, -7)]), (2.5, 2.4, 1.8)), mat, k=0.9, inner=CUT, group='cLt', cast=((0, 1, 1.0),), cast_on=['cL', 'cR', 'cR.t'])
    f.melt(P([(-18, -8), (-10, -8), (-10, 6), (-18, 6)]))
    f.melt(P([(11, -8), (19, -8), (19, 6), (11, 6)]))


def sleeve(f, pose, side, at, mat, d=1.3, to=1.0, name=None, on=None, lower=0.0, k=0.7):
    """cloth over the arm down to a share of its way (1: the wrist), its folds pulled together inside the elbow"""
    n = name or 'sleeve' + side
    P = lambda q: turn(q, side, at)
    s = 1 if side == 'L' else -1
    if pose in TWO:
        c = dict(cast=((s, 1, 1.0), (s, 3, 0.7)), cast_on=on) if on else {}
        f.form(n, grow(spline(P(TWO[pose][0])), d), mat, k=k, lower=lower + 0.4, **c)
        f.fold(n, P([(42, 113), (37, 119), (29, 121)]), w=6, d=1.4, lip=0.7, side=s, ends=(0.05, 0.7))
        f.form(n + '.b', grow(spline(P(TWO[pose][1])), d), mat, k=k, lower=lower, group=n + 'b', cast=((s, 1, 1.3), (s, 3, 0.8)), cast_on=[n] + list(on or []))
        (x, y), v = ELBOW[pose], WRIST[pose]
        f.melt(P([(x - 9, y - 1), (x + 9, y - 1), (x + 9, y + 8), (x - 9, y + 8)]))
        m = lambda t, h: (x + (v[0] - x) * t + h * (y - v[1]) / 38, y + (v[1] - y) * t + h * (v[0] - x) / 38)
        for t, q in ((0.12, 1.7), (0.27, 1.5), (0.45, 1.0)):                             # the cloth pushed together where the forearm folds up
            f.fold(n, P([m(t + 0.1, -7), m(t, -1), m(t - 0.05, 5)]), w=5, d=q, lip=0.8, side=-s, ends=(0.05, 0.6))
        return n
    poly = grow(outline(pose, side, at, getattr(f, 'belly', 1.6)), d)
    f.form(n, poly, mat, k=k, lower=lower, cast=((s, 1, 1.0), (s, 3, 0.7)) if on else (), cast_on=on)
    (bx, by), crease, _ = BEND[pose]
    (ix, iy) = crease[0]
    for a, b, w, q in (((ix - 1, iy - 7), (bx + 1, by - 10), 5, 1.4), ((ix, iy - 1), (bx - 1, by - 1), 6, 1.8), ((ix + 0.6, iy + 2), (bx + 4, by + 7), 5, 1.5)):
        f.fold(n, P([a, ((a[0] + b[0]) / 2 + 0.6, (a[1] + b[1]) / 2 + 2.2), b]), w=w, d=q, lip=0.8, side=s, ends=(0.05, 0.6))
    f.fold(n, P([(42, 113), (37, 119), (29, 121)]), w=6, d=1.4, lip=0.7, side=s, ends=(0.05, 0.7))
    return n


def rolled(f, pose, side, at, mat, t=0.7, d=2.0, on=None, lower=0.0, name=None):
    """a sleeve rolled up above the elbow: the cloth over the upper arm, a thick turn-up at t (0 shoulder, 1 elbow); draw the bare arm first"""
    n = name or 'sleeve' + side
    e = [q for q in ARMS[pose] if len(q) > 2][0][:2]
    I = BEND[pose][1][0]
    m = ((e[0] + I[0]) / 2, (e[1] + I[1]) / 2)                                              # the middle of the elbow
    a = (34.6, 106)
    L = math.hypot(m[0] - a[0], m[1] - a[1])
    u, v = (m[0] - a[0]) / L, (m[1] - a[1]) / L
    c = (a[0] + u * L * t, a[1] + v * L * t)
    far = [(c[0] - 40 * v, c[1] + 40 * u), (c[0] - 40 * v + 80 * u, c[1] + 40 * u + 80 * v), (c[0] + 40 * v + 80 * u, c[1] - 40 * u + 80 * v), (c[0] + 40 * v, c[1] - 40 * u)]
    old, new = f.keep, f.cover([f._o(turn(far, side, at))]) >= 0.5
    f.keep = new if old is None else new | old
    sleeve(f, pose, side, at, mat, d=d, name=n, on=on, lower=lower)
    f.keep = old
    q = turn([(c[0] - 2.8 * u, c[1] - 2.8 * v), (c[0] + 2.4 * u, c[1] + 2.4 * v)], side, at)
    f.form('turnup' + side, tube(q, (7.9, 8.2), cap=False), mat, k=0.9, lower=lower - 0.3, cast=((0, 1, 1.4), (0, 2, 0.8)), cast_on=['arm' + side])
    return n


# ---- the sheet
DUMMY = [(57, 86), (54, 92), (46, 97), (38, 100), (31, 105), (34, 113), (40, 121), (42, 134), (45, 150), (44, 164), (38, 178), (36, 192), (36, 216), (36, 216), (92, 216), (92, 216), (92, 192), (90, 178),
         (84, 164), (83, 150), (86, 134), (88, 121), (94, 113), (97, 105), (90, 100), (82, 97), (74, 92), (71, 86)]


def cell(poses, dy=0):
    f = Fig({'skin': SKIN, 'gray': ['#34323e', '#4c4a5a', '#5c5a6c', '#6e6c80', '#82809a', '#9a98b0'], 'thing': ['#5a5040', '#8a7c64', '#b8aa8c', '#d8ccb2', '#f2ead8']}, {'skin': 4.1, 'gray': 3, 'thing': 3}, {'skin': '#6e3830'}, {'skin': 3.6, 'gray': 3.4, 'thing': 3})
    f.at = (0, dy)
    f.form('body', spline(DUMMY), 'gray', k=0.5)
    f.form('head', spline([(64, 20), (52, 24), (46, 38), (45, 54), (49, 68), (57, 79), (64, 82), (71, 79), (79, 68), (83, 54), (82, 38), (76, 24)]), 'gray', k=0.6, cast=((0, 2, 1.4), (0, 4, 0.8)), cast_on='body')
    A = {'L': (34.0, 106.0), 'R': (94.0, 106.0)}
    for p, s in poses:
        arm(f, p, s, A[s], on='body')
    if poses[0][0] == 'belt':
        for p, s in poses:
            hook(f, s, A[s], on='body')
        f.form('band', tube([(36, 179), (50, 182), (64, 183), (78, 182), (92, 179)], (3, 3, 3, 3, 3), cap=False), 'thing', lower=1.4, clip=['body', 'hookL', 'hookR'], cast=((0, 1, 1.0),), cast_on='body')
    for p, s in poses:
        if p == 'clasp':
            continue
        if p == 'fist':
            f.form('grip', tube(turn([(74, 122), (73, 140), (72, 158)], s, A[s]), (2.6, 2.6, 2.6)), 'thing', lower=1, cast=((1, 1, 1.0),), cast_on='body')
        hand(f, p, s, A[s], on=['body', 'band', 'grip'])
        if p == 'hold':
            q = turn([(69, 113), (69, 113), (98, 110), (98, 110), (100, 133), (100, 133), (71, 137.6), (71, 137.6)], s, A[s])
            f.form('thing', spline(q), 'thing', k=0.2, cast=((1, 1, 1.2), (2, 2, 0.8)), cast_on=['body', 'hand' + s, 'arm' + s])
            thumb(f, s, A[s], on=['thing', 'hand' + s])
    if poses[0][0] == 'clasp':
        clasp(f, on=['body'])
    return f.render()


def sheet():
    lr = lambda p: [(p, 'L'), (p, 'R')]
    a = [cell(lr('hip')), cell(lr('hang'), -11), cell(lr('belt')), cell(lr('clasp')), cell([('hold', 'L')]), cell([('hold', 'R')]), cell([('fist', 'L')]), cell([('fist', 'R')])]
    return np.concatenate([np.concatenate(a[:4], axis=1), np.concatenate(a[4:], axis=1)], axis=0)


def measures():
    d = lambda a, b: math.hypot(a[0] - b[0], a[1] - b[1])
    for p in ('hip', 'hang', 'belt', 'hold', 'clasp'):
        e = [q for q in ARMS[p] if len(q) > 2][0]
        u, w = d((34, 104), e), d(e, WRIST[p])
        print('%-6s shoulder to elbow %.0f, elbow to wrist %.0f, the longer by %.0f in 100' % (p, u, w, 100 * (u / w - 1)))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['measures']:
        measures()
    elif len(a) > 1 and a[0] == 'sheet':
        s = sheet()
        im = Image.new('RGBA', (s.shape[1], s.shape[0]), (64, 61, 72, 255))
        im.alpha_composite(Image.fromarray(s))
        im = im.convert('L').convert('RGB') if 'grey' in a else im.convert('RGB')
        k = int(a[2]) if len(a) > 2 and a[2].isdigit() else 3
        im.resize((im.width * k, im.height * k), 0).save(a[1])
    else:
        print(__doc__)
