#!/usr/bin/env python3
"""yard5_f.py: two of the farmhouse yard's pieces, one round more (ROUND 5): the fence going away and the woodpile. The rest of the yard stands
as round 4 left it (yard4_f.py)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import ndimage as ndi
import yard_f as Y
import yard3_f as W
import yard4_f as X4

Cv, M, OUT, FEN = Y.Cv, Y.M, Y.OUT, Y.FEN
BAY = X4.FBAY                                                              # 80, as the yard is laid out; the draw takes any bay from 32 up
_PILE = X4.woodpile
SAWN = ['#8d6a46', '#c7a272', '#e2c792', '#f3e2b6']


def head(c, x, y, wd=12, seed=0):
    """a post's top as we look down on it: sawn flat, pale, one ring and a check, a rim of bark. x its left edge, y its highest row; 7 rows"""
    ys, xs = np.mgrid[0:c.h, 0:c.w].astype(float)
    cx, cy = x + (wd - 1) / 2, y + 3
    e = (np.abs(xs - cx) / (wd / 2 + .3)) ** 2.6 + (np.abs(ys - cy) / 4.1) ** 2.6
    c.on(e <= 1.0, OUT)
    i = e <= .60
    c.on(i, SAWN[2])
    c.on(i & ((xs - cx) + 2 * (ys - cy) < -1.5), SAWN[3])
    c.on(i & ((xs - cx) + 2 * (ys - cy) > 4.5), SAWN[1])
    c.r(int(cx) - 1, int(cy), int(cx) + 2, int(cy), SAWN[1])
    c.px(int(cx) + (seed % 2), int(cy), SAWN[0])
    c.px(int(cx) + 3 - seed % 3, int(cy) + 1, SAWN[0])


def fence_away(bay=BAY):
    """a post and the rail behind it up to the next, `bay` px further back. We look along the run from above, so the high rail hides the low one:
    one straight board from post to post down the middle of the line, and only the low rail's shaded edge beside it. Canvas 24 x (bay + 38), post at
    x 6-17, foot row bay + 35; any bay from 32 up"""
    P = {}
    F = bay + 35
    for name, s, tall in (('v_a', 0, 0), ('v_b', 1, 2), ('v_c', 2, -2)):
        c = Cv(24, bay + 38)
        far = F - bay
        ya, yb = far - 22, F - 24
        X4.post4(c, 6, far, 0, 0, 5, 2)                                                           # the far post's face, so the board lies on it and not in the air
        c.a[:far - 22] = 0
        c.r(13, ya + 13, 16, yb + 10, OUT)                                                      # the low rail, under and to the right
        c.r(13, ya + 13, 15, yb + 10, FEN[1])
        c.r(8, ya, 14, yb, OUT)                                                                 # the high one: lit along its left, brown, straight
        c.r(9, ya, 9, yb, FEN[4])
        c.r(10, ya, 12, yb, FEN[3])
        c.r(13, ya, 13, yb, FEN[2])
        for (a, n, x) in (((.18, 9, 11), (.52, 13, 12), (.80, 6, 10)), ((.30, 14, 11), (.66, 8, 12)), ((.12, 7, 11), (.44, 11, 12), (.74, 10, 10)))[s]:
            y = int(ya + (yb - ya) * a)
            c.r(x, y, x, min(yb, y + n), FEN[2])
        for (a, n) in ((.05, 12), (.40, 8), (.62, 15)):
            y = int(ya + (yb - ya) * ((a + s * .13) % .8))
            c.r(10, y, 10, min(yb, y + n), FEN[4])
        c.r(9, ya, 13, ya + 1, FEN[1])                                                            # in the shade of the far post's head
        c.px(11, yb - 6, OUT)                                                                    # nailed at its near end
        t = X4.post4(c, 6, F, tall, 0, s + 1, 2)
        top = np.nonzero(t.m)[0].min()
        c.a[top - 1:top + 4, 5:19] = 0                                                            # the run across has its posts rounded off; seen from above, a sawn top
        if top + 3 > yb - 2:
            c.r(8, yb - 2, 14, top + 3, FEN[3])
        k = t.m & (np.arange(c.h)[:, None] >= top + 4) & (np.arange(c.h)[:, None] <= top + 6) & ~Y.edge(t.m)
        c.on(k, FEN[1])
        head(c, 6, top - 2, 12, s)
        P[name] = c
    return P


# ================================================================ the woodpile
FACE = [['#8b6240', '#c79f6c', '#e2c48e', '#f4e2b4'], ['#84603f', '#bd9666', '#d9ba86', '#ecd7a8'], ['#7e6249', '#b39674', '#cfb692', '#e4d2b0'], ['#8f5c38', '#c68f58', '#dfb47a', '#f2d6a0']]
BARK = ['#2c1a20', '#4a3029', '#6a4635', '#8b6146']


def billet(c, x, y, r, f=0, cut=None):
    """one piece of firewood, its sawn end toward us: pale wood inside a rim of bark, a ring and a heart in it, lightest at the upper left"""
    ys, xs = np.mgrid[0:c.h, 0:c.w].astype(float)
    dx, dy = xs - x, ys - y
    d = np.hypot(dx, dy)
    q = d <= r
    bare = np.zeros_like(q)
    if cut is not None:
        for a in ([cut] if not isinstance(cut, tuple) else [cut[1] - 48, cut[1] + 48]):
            n = np.cos(np.radians(a)) * dx + np.sin(np.radians(a)) * dy
            q &= n <= .12 * r
            bare |= n > .12 * r - 1.15
    P = FACE[f]
    i = Y.edge(q)
    l = (-.6 * dx - .8 * dy) / r
    inn = q & ~i
    c.on(q, P[2])
    c.on(inn & (l > .34), P[3])
    c.on(inn & (l < -.40), P[1])
    if r >= 4.2:
        c.on(inn & (np.abs(d - r * .52) < .5) & (l < .42), P[1])
        c.on(inn & (d < .8), P[0])
    if r >= 5.5 and cut is None:
        c.on(inn & (np.abs(d - r * .52) < .5) & (l < -.25), P[0])
        k = (int(x * 3 + y) % 3) * 50 - 160
        for t in np.arange(r * .5, r - .8, .7):
            c.px(int(round(x + np.cos(np.radians(k)) * t)), int(round(y + np.sin(np.radians(k)) * t)), P[0])
    c.on(i, BARK[1])
    c.on(i & (l > .1), BARK[2])
    c.on(i & (l > .62), BARK[3])
    if cut is not None:
        c.on(i & bare, P[1])
        c.on(i & bare & (l > .2), P[3])


def woodpile():
    """round 4's pile, every piece where it lay, sawn that week: the ends pale, the bark dark round them, black between. Canvas 74 x 50, foot row 44"""
    old = X4.billet, X4.BK, X4.WFACE
    X4.billet = lambda c, x, y, r, f=0, cut=None, tone=0: billet(c, x, y, r, f, cut)
    X4.BK = BARK + ['#a87e5a']
    calm = W.calm
    W.calm = lambda c: None                                                                       # it would eat the hearts and the checks
    try:
        return _PILE()
    finally:
        X4.billet, X4.BK, X4.WFACE = old
        W.calm = calm
