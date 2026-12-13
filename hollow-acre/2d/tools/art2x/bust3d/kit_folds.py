"""The fold kit (plan F4): cloth folds as geometry (elbow compression ridges, a drape down a sleeve, ridges laid on a surface) and
as drawn wedges in the finish (a fold, a fan from a press point, folds above a bent elbow, seams that follow the surface, decals)."""
import math
import numpy as np
import kit
from kit import V, unit, rodr, frame, ell, cone, box, torus, shell, chain, ID   # noqa: F401


def elbow_ridges(S, E, Wr, r, n=3, rr=2.6, spread=(.07, .16, .26), arc=(-80, 80), seed=0):
    """compression folds on a sleeve on the inside of a bent elbow: short arcs round the upper arm, zigzagging"""
    S, E, Wr = (np.asarray(x, float) for x in (S, E, Wr))
    a = unit(S - E); w = Wr - E; w = unit(w - a * (w @ a)); v = np.cross(a, w)
    L = np.linalg.norm(S - E); it = []
    rnd = np.random.RandomState(seed)
    for i, d in enumerate(spread[:n]):
        c = E + a * L * d; rad = r[1] + (r[0] - r[1]) * d + .2
        phis = np.radians(np.linspace(arc[0], arc[1], 5)) + rnd.uniform(-.15, .15)
        pts = [c + (w * math.cos(p) + v * math.sin(p)) * rad + a * (1.6 * math.sin(p * 2 + i)) for p in phis]
        it += chain(pts, [rr * .5, rr * .9, rr, rr * .9, rr * .5], k=1.4)
    return it


def drape_ridge(S, E, r, phi, t0=.15, t1=.75, rr=2.2, wob=1.5):
    """a long soft fold down a sleeve at angle phi round the arm (0 = toward the viewer's side of the body front)"""
    S, E = np.asarray(S, float), np.asarray(E, float)
    a = unit(E - S); w = unit(np.cross(a, (0, 0, 1)) if abs(a[2]) < .95 else (1, 0, 0)); v = np.cross(a, w)
    pts = []; L = np.linalg.norm(E - S)
    for j, t in enumerate(np.linspace(t0, t1, 5)):
        rad = r[0] + (r[1] - r[0]) * t + .3; p = math.radians(phi) + .12 * math.sin(j * 1.7)
        pts.append(S + a * L * t + (w * math.cos(p) + v * math.sin(p)) * rad)
    return chain(pts, [rr * .4, rr, rr, rr * .8, rr * .3], k=1.6)


def surface_y(model, part, x, z, y0=-90, y1=40):
    """the front surface of a part at (x, z): the first y where its distance turns negative, marching from the viewer"""
    ys = np.linspace(y0, y1, 261); P = np.stack([np.full_like(ys, x), ys, np.full_like(ys, z)], 1)
    d = model.dist(P, part); i = np.argmax(d < 0)
    return float(ys[i]) if d[i] < 0 else None


# ---------------------------------------------------------------- the finish half (each one a finish.Bust method; s is the Bust)
from px import N4, shift, line_px, bez_px   # noqa: E402,F401
CW, CH = kit.CW, kit.CH


def fold(s, pts, only, depth=-2, light=1, side=(-1, -1), mind=None, wedge=True):
    """a fold: a deep line along the pixels and a light line beside it on the lit side (up-left), clipped to the materials"""
    px = bez_px(pts)
    s.put(px, rel=depth, only=only)
    if wedge:
        n = len(px); thick = [(x + 1, y + 1) for (x, y) in px[:max(1, int(n * .45))]]
        s.put([q for q in thick if q not in px], rel=depth + 1, only=only)
    if light:
        lit = []
        for (x, y) in px:
            q = (x + side[0], y) if abs(side[0]) else (x, y + side[1])
            if q not in px: lit.append(q)
        lit = [(x, y) for (x, y) in lit if 0 <= x < CW and 0 <= y < CH and s.line[y, x] == 0]
        s.put(lit[1:-1], rel=light, only=only)



def fan(s, anchor, ends, only, parts=None, bow=2.0, depth=-2, light=1, head=False, wedge=True):
    """folds radiating from a press point (figure frame) to each end point, bowed a little, on the given materials"""
    a = np.array(s.proj(anchor, head))
    for i, e in enumerate(ends):
        b = np.array(s.proj(e, head)); d = b - a; L = np.linalg.norm(d)
        if L < 2: continue
        pp = np.array([-d[1], d[0]]) / L
        m = a + d * .5 + pp * bow * (1 if i % 2 else -1)
        s.fold([a + d * .12, m, b], only=only, depth=depth, light=light, wedge=wedge)



def elbow_folds(s, arm, mat, n=3, w=1.7, light=1, spread=(.1, .2, .31)):
    """compression folds across a bent sleeve just above the elbow, bowed toward the bend"""
    S, E, Wr = [np.asarray(p, float) for p in s.fig['sk'][arm][:3]]
    r = s.fig.get('arm_r', (14, 12, 12, 9))[1]
    e = np.array(s.proj(E)); sp = np.array(s.proj(S))
    ax = sp - e; L = np.linalg.norm(ax); ax = ax / max(L, 1e-6); pp = np.array([-ax[1], ax[0]])
    for i, d in enumerate(spread[:n]):
        c = e + ax * L * d
        hw = r * w * (.5 + .08 * i)
        a = c - pp * hw; b = c + pp * hw; m = c - ax * (2.5 - .5 * i) + pp * (hw * .2 * (-1) ** i)
        s.fold([a, m, b], only=[mat], light=light)



def seam(s, fn, parts, only=None, deep=-2, light=1, rng=None):
    """a line that follows the 3D surface: where the scalar fn(P) (figure frame) changes sign between neighbours. The deep step on
    the negative side, the light step on the positive side (0 for none); rng(P) limits it (a mask)"""
    sel = s.ids(*parts) & (s.S > 0) & (s.line == 0)
    if only: sel &= s.where(*only)
    if not sel.any(): return
    F = np.full((CH, CW), np.nan); F[sel] = fn(s.pos[sel])
    ok = sel.copy()
    if rng is not None: ok[sel] = np.asarray(rng(s.pos[sel]), bool)
    neg = np.zeros((CH, CW), bool); pos = np.zeros((CH, CW), bool)
    for dx, dy in N4:
        q = shift(F, dx, dy, np.nan)
        ch = ok & ~np.isnan(q) & (np.sign(q) != np.sign(F))
        neg |= ch & (F < 0); pos |= ch & (F >= 0)
    ys, xs = np.nonzero(neg); s.put(list(zip(xs, ys)), rel=deep)
    if light:
        ys, xs = np.nonzero(pos & ~neg); s.put(list(zip(xs, ys)), rel=light)
    return neg



def decal(s, fn, parts, step=None, rel=None, mat=None, edge=False):
    """paint by figure-frame position: fn(P) -> mask over the part's pixels; edge paints only where the mask changes (a seam)"""
    sel = s.ids(*parts) & (s.S > 0)
    if not sel.any(): return
    msk = np.zeros((CH, CW), bool); msk[sel] = np.asarray(fn(s.pos[sel]), bool)
    if edge:
        e = np.zeros_like(msk)
        for dx, dy in N4: e |= msk & ~shift(msk, dx, dy, False) & shift(sel, dx, dy, False)
        msk = e
    ys, xs = np.nonzero(msk)
    s.put(list(zip(xs, ys)), step=step, rel=rel, mat=mat)
    return msk



def put(s, pts, step=None, rel=None, mat=None, only=None, keep=True, maxstep=None):
    """set steps along pixels: an absolute step, or rel steps from what is there; only inside materials `only`"""
    ok = None if only is None else [s.mid[n] for n in only if n in s.mid]
    for (x, y) in pts:
        if not (0 <= x < CW and 0 <= y < CH): continue
        if s.M[y, x] == 0: continue
        if ok is not None and s.M[y, x] not in ok: continue
        if s.S[y, x] == 0: continue
        if mat is not None: s.M[y, x] = s.mid[mat]
        if step is not None: s.S[y, x] = step
        elif rel is not None:
            cap = s.mats[s.M[y, x]].cap if maxstep is None else maxstep
            s.S[y, x] = int(np.clip(s.S[y, x] + rel, 1, cap))
        if keep: s.keep[y, x] = True


METHODS = ['fold', 'fan', 'elbow_folds', 'seam', 'decal', 'put']
