"""props2x: the split-rail fence for the 2x world (fence_h 72x24 -> 144x48, anchor 0,44).

From the fence lessons (LESSONS "Fences"): posts clearly wider than the rails with a sawn top a full step paler than the
face; a rail seen from above is lit on its top and shaded below, never streaked down its middle; a knot or mark stays one
or two pixels; a few long grain streaks and a worn break in the lit edge, never speckled dots; the contact shadow a soft
broken run (#322125 at 60%), never a hard bar. Run down: one rail split and dropped at one end.
"""
import math
import numpy as np
from wk import Sprite, poly, ellipse, soft_ellipse
from scipy import ndimage as nd

FW, FH, FAX, FAY = 144, 48, 0, 44


def post(S, x0, top, bottom, w=12):
    x, y = S.grid()
    m = (x >= x0) & (x < x0 + w) & (y >= top) & (y < bottom)
    st = np.where(x < x0 + 2, 4, np.where(x >= x0 + w - 3, 2, 3))
    S.put(m, 'fence', st)
    # the sawn top: a flat cap 3 px tall, the palest thing on it, darker rim on the shadow side
    cap = (x >= x0) & (x < x0 + w) & (y >= top) & (y < top + 3)
    S.put(cap, 'fence', np.where(x >= x0 + w - 2, 3, 5))
    # one grain streak down the lit face, a knot
    S.put((x == x0 + 4) & (y > top + 6) & (y < bottom - 8), 'fence', 2)
    S.px(x0 + 6, top + 16, 'fence', 1)
    # turned earth at its foot
    foot = ellipse(x, y, x0 + w / 2, bottom - 1, w * .8, 2.4) & (y >= bottom - 2)
    S.put(foot & ~m, 'dirt', np.where(x < x0 + w / 2 - 2, 4, 2))
    return m


def rail(S, x0, x1, ycen, th=8, sag=0.0, drop=None):
    """a split rail from x0 to x1: lit top face, base front, shade underside; sag bows it; drop=(x_from, dy) tips the end down"""
    x, y = S.grid()
    t = np.clip((x - x0) / max(1, x1 - x0), 0, 1)
    yc = ycen + sag * np.sin(t * math.pi)
    if drop:
        xf, dy = drop
        yc = yc + np.clip((x - xf) / max(1, x1 - xf), 0, 1) * dy
    m = (x >= x0) & (x < x1) & (y >= yc - th / 2) & (y < yc + th / 2)
    rel = y - (yc - th / 2)
    st = np.where(rel < 2, 4, np.where(rel >= th - 2, 2, 3))
    # a worn break in the lit edge, a long grain streak
    st = np.where((rel < 2) & (np.abs(x - (x0 + (x1 - x0) * .63)) < 5), 3, st)
    st = np.where((np.abs(rel - th * .55) < .5) & (np.abs(x - (x0 + x1) / 2) < (x1 - x0) * .22), 2, st)
    S.put(m, 'fence', st)
    return m, yc


def fence_h(variant=0):
    """one segment: its post on the left, two rails running to the right edge (the next segment's post closes them)"""
    S = Sprite(FW, FH)
    x, y = S.grid()
    # contact shadow: soft, broken runs under each rail and a short oval at the post's foot
    sh = np.zeros((FH, FW, 4), np.uint8)
    sh[..., :3] = (0x32, 0x21, 0x25)
    for (xa, xb) in [(12, 34), (40, 58), (66, 92), (100, 126), (132, 143)]:
        sh[FAY - 1:FAY + 2, xa:xb, 3] = 120
        sh[FAY - 13:FAY - 11, xa + 4:xb - 2, 3] = 70
    S.under.append((sh, 0, 0))
    S.under.append((soft_ellipse(FW, FH, 9, FAY, 9, 3, a=.55), 0, 0))
    if variant == 1:
        # run down: the top rail split near its end and dropped to the ground on the right
        rail(S, 6, FW, 12, sag=1.0, drop=(96, 22))
        rail(S, 6, FW, 26, sag=1.2)
        # the split: a short jagged end where the rail broke
    else:
        rail(S, 6, FW, 12, sag=1.0)
        rail(S, 6, FW, 26, sag=1.4)
    post(S, 0, 2, FAY)
    S.melt(3)
    S.outline()
    return S, (FW, FH, FAX, FAY)


def fence_end():
    """the closing post at a run's right end (drawn as its own small sprite)"""
    S = Sprite(16, FH)
    post(S, 2, 2, FAY)
    S.under.append((soft_ellipse(16, FH, 9, FAY, 8, 3, a=.55), 0, 0))
    S.outline()
    return S, (16, FH, 2, FAY)
