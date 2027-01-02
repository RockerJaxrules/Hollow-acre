"""Pixel helpers shared by the finish and the kits (numpy only, so Blender's Python can import the kits)."""
import math
import numpy as np

N4 = ((0, -1), (0, 1), (-1, 0), (1, 0))


def shift(a, dx, dy, fill=0):
    o = np.full_like(a, fill)
    H, W = a.shape[:2]
    ys = slice(max(0, -dy), H - max(0, dy)); yd = slice(max(0, dy), H - max(0, -dy))
    xs = slice(max(0, -dx), W - max(0, dx)); xd = slice(max(0, dx), W - max(0, -dx))
    o[yd, xd] = a[ys, xs]
    return o


def line_px(p0, p1):
    """pixels of a line from p0 to p1 (x, y), no doubles"""
    (x0, y0), (x1, y1) = p0, p1
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    out = []
    for i in range(n + 1):
        t = i / max(n, 1); p = (int(math.floor(x0 + (x1 - x0) * t + .5)), int(math.floor(y0 + (y1 - y0) * t + .5)))
        if not out or out[-1] != p: out.append(p)
    return out


def bez_px(pts, n=None):
    """pixels along a quadratic/cubic bezier through control points (x, y)"""
    P = np.asarray(pts, float)
    L = sum(np.linalg.norm(P[i + 1] - P[i]) for i in range(len(P) - 1))
    n = n or int(L * 2) + 2
    out = []
    for i in range(n + 1):
        t = i / n; Q = P.copy()
        while len(Q) > 1: Q = Q[:-1] * (1 - t) + Q[1:] * t
        p = (int(math.floor(Q[0][0] + .5)), int(math.floor(Q[0][1] + .5)))
        if not out or out[-1] != p:
            if out and abs(out[-1][0] - p[0]) == 1 and abs(out[-1][1] - p[1]) == 1 and len(out) > 1 and False: pass
            out.append(p)
    # thin: drop L corners so the line is one pixel wide
    th = [out[0]] if out else []
    for i in range(1, len(out) - 1):
        a, b, c = th[-1], out[i], out[i + 1]
        if abs(a[0] - c[0]) == 1 and abs(a[1] - c[1]) == 1: continue
        th.append(b)
    if len(out) > 1: th.append(out[-1])
    return th
