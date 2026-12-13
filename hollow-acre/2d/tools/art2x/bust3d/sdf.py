"""Signed distance shapes and a surface-nets mesher (numpy only, so it runs inside Blender's Python and the system Python alike).

Units are cell px (one unit = one art px of the 176x224 bust cell). The figure frame: x to the viewer's right (the figure's left), y away
from the viewer (the camera looks along +y), z up from the cell's bottom edge.

A part is a dict: {'name', 'idx', 'items': [prim, ...], 'k': blend, 'cuts': [prim, ...], 'clip': prim, 'h': grid step, 'M': 4x4}.
Its distance is the smooth union of its items (each may carry its own blend 'k'), smoothly minus its cuts, cut hard by its clip.
Prims:
  {'t': 'ell',   'c': xyz, 'r': (rx, ry, rz), 'rot': (deg x, y, z)}           an ellipsoid
  {'t': 'cone',  'a': xyz, 'b': xyz, 'ra': r, 'rb': r}                        a round cone (a tapered capsule)
  {'t': 'box',   'c': xyz, 'h': (hx, hy, hz), 'rr': round, 'rot': ...}        a rounded box
  {'t': 'torus', 'c': xyz, 'ring': R, 'r': tube, 'rot': ...}                  a ring round the local z axis
  {'t': 'shell', 'of': part name, 'off': o, 'th': t, 'reg': region}           a skin of another part, o..o+t out from it, in a region
  {'t': 'slab',  'n': xyz, 'd': offset}                                       a half space n.p > d is outside (for clips)
  any prim may carry 'R' (3x3, columns = its local axes) in place of 'rot'.
Regions (for shells): {'poly': [[x, z], ...]} (extruded along y), 'side': [[y, z], ...] (extruded along x), 'y': (ymin, ymax).
"""
import math
import numpy as np


def rot3(deg):
    """xyz euler angles in degrees -> 3x3 (columns are the local axes in the parent frame)"""
    if deg is None: return np.eye(3)
    ax, ay, az = [math.radians(a) for a in deg]
    cx, sx, cy, sy, cz, sz = math.cos(ax), math.sin(ax), math.cos(ay), math.sin(ay), math.cos(az), math.sin(az)
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Rz @ Ry @ Rx


def smin(a, b, k):
    if k <= 0: return np.minimum(a, b)
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.minimum(a, b) - h * h * k * .25


def smax(a, b, k):
    return -smin(-a, -b, k)


def _local(P, p):
    q = P - np.asarray(p['c'], float)
    if p.get('R') is not None: q = q @ np.asarray(p['R'], float)
    elif p.get('rot') is not None: q = q @ rot3(p['rot'])
    return q


def sd_ell(P, p):
    q = _local(P, p); r = np.asarray(p['r'], float)
    k0 = np.linalg.norm(q / r, axis=1); k1 = np.linalg.norm(q / (r * r), axis=1)
    return k0 * (k0 - 1) / np.maximum(k1, 1e-9)


def sd_cone(P, p):
    a = np.asarray(p['a'], float); b = np.asarray(p['b'], float); r1 = float(p['ra']); r2 = float(p['rb'])
    ba = b - a; l2 = float(ba @ ba); rr = r1 - r2; a2 = l2 - rr * rr; il2 = 1.0 / max(l2, 1e-9)
    pa = P - a; y = pa @ ba; z = y - l2
    v = pa * l2 - np.outer(y, ba); x2 = (v * v).sum(1)
    y2 = y * y * l2; z2 = z * z * l2; k = math.copysign(1, rr) * rr * rr * x2
    d3 = (np.sqrt(np.maximum(x2 * a2 * il2, 0)) + y * rr) * il2 - r1
    d1 = np.sqrt(x2 + z2) * il2 - r2
    d2 = np.sqrt(x2 + y2) * il2 - r1
    return np.where(np.sign(z) * a2 * z2 > k, d1, np.where(np.sign(y) * a2 * y2 < k, d2, d3))


def sd_box(P, p):
    q = np.abs(_local(P, p)) - (np.asarray(p['h'], float) - p.get('rr', 0))
    return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - p.get('rr', 0)


def sd_torus(P, p):
    q = _local(P, p)
    return np.hypot(np.hypot(q[:, 0], q[:, 1]) - p['ring'], q[:, 2]) - p['r']


def sd_slab(P, p):
    n = np.asarray(p['n'], float); n = n / np.linalg.norm(n)
    return P @ n - p['d']


def sd_poly2(X, Z, poly):
    """signed distance to a closed polygon in the x-z plane (negative inside)"""
    poly = np.asarray(poly, float); n = len(poly)
    d = np.full(X.shape, 1e9); inside = np.zeros(X.shape, bool)
    for i in range(n):
        ax, az = poly[i]; bx, bz = poly[(i + 1) % n]
        ex, ez = bx - ax, bz - az; wx, wz = X - ax, Z - az
        t = np.clip((wx * ex + wz * ez) / max(ex * ex + ez * ez, 1e-9), 0, 1)
        d = np.minimum(d, np.hypot(wx - ex * t, wz - ez * t))
        c = ((az > Z) != (bz > Z)) & (X < (bx - ax) * (Z - az) / (bz - az + 1e-12) + ax)
        inside ^= c
    return np.where(inside, -d, d)


class Model:
    """the parts of one figure, by name, so a shell can follow another part"""
    def __init__(s, parts):
        s.parts = {p['name']: p for p in parts}
        s.order = [p['name'] for p in parts]

    def prim(s, P, p):
        t = p['t']
        if t == 'ell': return sd_ell(P, p)
        if t == 'cone': return sd_cone(P, p)
        if t == 'box': return sd_box(P, p)
        if t == 'torus': return sd_torus(P, p)
        if t == 'slab': return sd_slab(P, p)
        if t == 'shell':
            d = s.dist(P, s.parts[p['of']])   # a shell shares the frame of the part it follows
            o, th = p.get('off', 1.0), p.get('th', 2.0)
            out = np.maximum(d - o - th, -(d - o))
            reg = p.get('reg')
            if reg:
                if 'poly' in reg: out = np.maximum(out, sd_poly2(P[:, 0], P[:, 2], reg['poly']))
                if 'side' in reg: out = np.maximum(out, sd_poly2(P[:, 1], P[:, 2], reg['side']))
                if 'y' in reg: out = np.maximum(out, np.maximum(reg['y'][0] - P[:, 1], P[:, 1] - reg['y'][1]))
            return out
        raise ValueError(t)

    def dist(s, P, part, local=True):
        """the part's distance at points P (in the part's own frame when local, else in the figure frame)"""
        if not local and part.get('M') is not None:
            M = np.asarray(part['M'], float); P = (P - M[:3, 3]) @ M[:3, :3]
        items = part['items']; k0 = part.get('k', 4.0)
        d = s.prim(P, items[0])
        for it in items[1:]:
            d = smin(d, s.prim(P, it), it.get('k', k0))
        for c in part.get('cuts', []):
            d = smax(d, -s.prim(P, c), c.get('k', 0))
        if part.get('clip'):
            for c in (part['clip'] if isinstance(part['clip'], list) else [part['clip']]):
                d = np.maximum(d, s.prim(P, c))
        return d

    def bbox(s, part):
        lo = np.full(3, 1e9); hi = np.full(3, -1e9)
        for p in part['items']:
            t = p['t']
            if t == 'ell':
                c = np.asarray(p['c'], float); r = max(p['r']); a, b = c - r, c + r
            elif t == 'cone':
                A, B = np.asarray(p['a'], float), np.asarray(p['b'], float)
                a = np.minimum(A - p['ra'], B - p['rb']); b = np.maximum(A + p['ra'], B + p['rb'])
            elif t == 'box':
                c = np.asarray(p['c'], float); r = np.linalg.norm(p['h']); a, b = c - r, c + r
            elif t == 'torus':
                c = np.asarray(p['c'], float); r = p['ring'] + p['r']; a, b = c - r, c + r
            elif t == 'shell':
                a0, b0 = s.bbox(s.parts[p['of']]); g = p.get('off', 1) + p.get('th', 2)
                a, b = a0 - g, b0 + g
                reg = p.get('reg') or {}
                if 'poly' in reg:
                    pl = np.asarray(reg['poly'], float)
                    a[0], b[0] = max(a[0], pl[:, 0].min()), min(b[0], pl[:, 0].max())
                    a[2], b[2] = max(a[2], pl[:, 1].min()), min(b[2], pl[:, 1].max())
                if 'y' in reg: a[1], b[1] = max(a[1], reg['y'][0]), min(b[1], reg['y'][1])
            else:
                continue
            lo = np.minimum(lo, a); hi = np.maximum(hi, b)
        return lo, hi

    def mesh(s, part):
        """surface-nets mesh of a part in its own frame: (verts (n,3), quads (m,4)). A coarse pass first (every 4th point); the fine
        grid is only evaluated near the surface."""
        h = part.get('h', .75); c = 4
        lo, hi = s.bbox(part); lo = lo - 3 * h; hi = hi + 3 * h
        n = (np.ceil((hi - lo) / (h * c)).astype(int) + 1) * c + 1
        ax = [lo[i] + np.arange(n[i]) * h for i in range(3)]
        cx = [a[::c] for a in ax]
        Gc = np.stack(np.meshgrid(*cx, indexing='ij'), -1).reshape(-1, 3)
        Fc = s.dist(Gc, part).reshape([len(a) for a in cx]).astype(np.float32)
        near = np.abs(Fc) < 2.2 * c * h
        near = near | np.roll(near, 1, 0) | np.roll(near, -1, 0)
        near = near | np.roll(near, 1, 1) | np.roll(near, -1, 1)
        near = near | np.roll(near, 1, 2) | np.roll(near, -1, 2)
        # fine grid: start from the nearest coarse value, then evaluate where near the surface
        idx = [np.minimum(np.round(np.arange(len(a)) / c).astype(int), len(cc) - 1) for a, cc in zip(ax, cx)]
        F = Fc[np.ix_(*idx)].copy()
        Nf = near[np.ix_(*idx)]
        pts = np.argwhere(Nf)
        step = 1 << 19
        for i in range(0, len(pts), step):
            q = pts[i:i + step]
            P = np.stack([ax[0][q[:, 0]], ax[1][q[:, 1]], ax[2][q[:, 2]]], 1)
            F[q[:, 0], q[:, 1], q[:, 2]] = s.dist(P, part)
        return surface_nets(F, lo, h)


def surface_nets(F, org, h):
    nx, ny, nz = F.shape
    s = F < 0
    offs = [(i, j, k) for k in (0, 1) for j in (0, 1) for i in (0, 1)]
    cnt = np.zeros((nx - 1, ny - 1, nz - 1), np.uint8)
    for (i, j, k) in offs: cnt += s[i:nx - 1 + i, j:ny - 1 + j, k:nz - 1 + k]
    act = (cnt > 0) & (cnt < 8)
    ai = np.argwhere(act)
    if not len(ai): return np.zeros((0, 3)), np.zeros((0, 4), np.int64)
    Fv = [F[i:nx - 1 + i, j:ny - 1 + j, k:nz - 1 + k][act] for (i, j, k) in offs]
    acc = np.zeros((len(ai), 3)); cn = np.zeros(len(ai))
    for a in range(8):
        for b in range(a + 1, 8):
            if bin(a ^ b).count('1') != 1: continue
            fa, fb = Fv[a], Fv[b]; m = (fa < 0) != (fb < 0)
            t = fa[m] / (fa[m] - fb[m])
            pa = np.array(offs[a], float); pb = np.array(offs[b], float)
            acc[m] += pa + (pb - pa) * t[:, None]; cn[m] += 1
    verts = np.asarray(org, float) + (ai + acc / cn[:, None]) * h
    vid = -np.ones(act.shape, np.int64); vid[act] = np.arange(len(ai))
    quads = []
    # x edges at grid points (i, j, k), j, k interior: cells (i, j-1|j, k-1|k)
    e = s[:-1, 1:-1, 1:-1] != s[1:, 1:-1, 1:-1]; ii = np.argwhere(e); i, j, k = ii[:, 0], ii[:, 1] + 1, ii[:, 2] + 1
    q = np.stack([vid[i, j - 1, k - 1], vid[i, j, k - 1], vid[i, j, k], vid[i, j - 1, k]], 1)
    flip = ~s[i, j, k]; q[flip] = q[flip][:, ::-1]; quads.append(q)
    e = s[1:-1, :-1, 1:-1] != s[1:-1, 1:, 1:-1]; ii = np.argwhere(e); i, j, k = ii[:, 0] + 1, ii[:, 1], ii[:, 2] + 1
    q = np.stack([vid[i - 1, j, k - 1], vid[i - 1, j, k], vid[i, j, k], vid[i, j, k - 1]], 1)
    flip = ~s[i, j, k]; q[flip] = q[flip][:, ::-1]; quads.append(q)
    e = s[1:-1, 1:-1, :-1] != s[1:-1, 1:-1, 1:]; ii = np.argwhere(e); i, j, k = ii[:, 0] + 1, ii[:, 1] + 1, ii[:, 2]
    q = np.stack([vid[i - 1, j - 1, k], vid[i, j - 1, k], vid[i, j, k], vid[i - 1, j, k]], 1)
    flip = ~s[i, j, k]; q[flip] = q[flip][:, ::-1]; quads.append(q)
    Q = np.concatenate(quads, 0)
    Q = Q[(Q >= 0).all(1)]
    return verts, Q


def smooth(verts, quads, it=2, lam=.5):
    """a little Laplacian smoothing (surface nets leave faint terraces)"""
    n = len(verts)
    if not n: return verts
    e = np.concatenate([quads[:, [0, 1]], quads[:, [1, 2]], quads[:, [2, 3]], quads[:, [3, 0]]], 0)
    e = np.concatenate([e, e[:, ::-1]], 0)
    deg = np.bincount(e[:, 0], minlength=n).astype(float)
    v = verts.copy()
    for _ in range(it):
        acc = np.zeros_like(v); np.add.at(acc, e[:, 0], v[e[:, 1]])
        m = deg > 0
        v[m] = v[m] + lam * (acc[m] / deg[m, None] - v[m])
    return v
