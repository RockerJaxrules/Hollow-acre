"""The hand kit (plan F4): a five-fingered hand posed by joint curls and an arm with its hand as one part (3D); the gaps between
the fingers drawn in the finish (2D). Folded arms and a hand on the hip are in kit.POSES; holding a tool, at rest and waving are the
same hand() with other curls and frames."""
import math
import numpy as np
import kit
from kit import V, unit, rodr, frame, ell, cone, box, torus, shell, chain, ID   # noqa: F401


def hand(Wr, f, n, side, s=1.0, curl=(.3, .4, .3), fcurl=None, spread=.12, thumb=(.6, .3, .2), tdir=None, plen=None, flen=None):
    """a hand with five fingers. Wr the wrist, f toward the fingers, n the back of the hand, side -1 for the right hand, +1 the left.
    curl: the bend at the three finger joints (radians, toward the palm), fcurl: per finger (index..pinky) overrides.
    thumb: (spread out from the palm, bend 1, bend 2). Returns the prims and the fingertip points."""
    f = unit(f); n = unit(n - f * (n @ f)); t = np.cross(n, f) if side < 0 else np.cross(f, n)   # t: toward the thumb
    pl = (plen or 10.5) * s; pw = 9.5 * s; th = 4.2 * s
    Wr = np.asarray(Wr, float)
    Rp = np.stack([f, t, n], 1)
    it = [box(Wr + f * pl * .48, (pl * .5, pw * .5, th * .5), R=Rp, rr=th * .48, k=2.5),
          ell(Wr + f * pl * .05, (4.6 * s, 5.2 * s, 3.4 * s), R=Rp, k=3.0)]
    tips = []; fingers = []
    L = (flen or 10.0) * s
    for i, (o, lk, rk) in enumerate(((.34, .95, 1.0), (.11, 1.0, 1.0), (-.12, .94, .96), (-.34, .76, .88))):
        c = fcurl[i] if fcurl else curl
        d = rodr(f, n, -side * spread * (1.5 - i) * .5)   # the fingers fan a little
        p = Wr + f * pl * .96 + t * pw * o + n * th * .05
        r = 1.7 * s * rk
        pts = [p]; rad = [r]
        for j, seg in enumerate((.46, .3, .24)):
            ax = np.cross(d, n); ax = ax if np.linalg.norm(ax) > 1e-6 else t
            d2 = rodr(d, ax, c[j])
            if (d2 @ n) > (d @ n): d2 = rodr(d, ax, -c[j])                 # always toward the palm
            d = d2; p = p + d * L * lk * seg; pts.append(p); rad.append(r * (.92 - .1 * j))
        it += chain(pts, rad, k=.9)
        tips.append(p); fingers.append([q.tolist() for q in pts])
    # the thumb: from the heel of the palm, out to the thumb side and down toward the palm
    td = unit(tdir) if tdir is not None else unit(f * .55 + t * .75 - n * .35)
    td = rodr(td, n, -side * thumb[0] * .3)
    p = Wr + f * pl * .22 + t * pw * .42 - n * th * .25
    pts = [p]; rad = [2.6 * s]
    for j, (seg, b) in enumerate(((5.2, thumb[1]), (4.4, thumb[2]))):
        ax = np.cross(td, -n); td2 = rodr(td, ax, b)
        td = td2; p = p + td * seg * s; pts.append(p); rad.append((2.3 - .3 * j) * s)
    it += chain(pts, rad, k=1.2)
    tips.append(p); fingers.append([q.tolist() for q in pts])
    return it, dict(tips=tips, fingers=fingers, wrist=Wr.tolist(), f=f.tolist(), n=n.tolist())


def arm(name, S, E, Wr, r, hand_it, deltoid=None, fore_bulge=1.0, extra=()):
    """an arm from the shoulder S through the elbow E to the wrist Wr (radii r: shoulder, elbow-upper, elbow-fore, wrist) with its hand,
    one part (the wrist and elbow stay smooth; the finish adds the creases)"""
    S, E, Wr = (np.asarray(x, float) for x in (S, E, Wr))
    it = [cone(S, E, r[0], r[1], k=2), cone(E, Wr, r[2], r[3], k=3)]
    # the forearm's muscle near the elbow and the biceps
    it.append(ell(E + (Wr - E) * .28, (r[2] * 1.12 * fore_bulge, r[2] * 1.12 * fore_bulge, np.linalg.norm(Wr - E) * .3),
                  R=frame(Wr - E), k=4))
    it.append(ell(S + (E - S) * .5, (r[0] * 1.02, r[0] * 1.02, np.linalg.norm(E - S) * .33), R=frame(E - S), k=4))
    it.append(ell(E + unit(E - (S + Wr) / 2) * r[1] * .35, (r[1] * .8, r[1] * .8, r[1] * .8), k=2.5))   # the point of the elbow
    if deltoid is not None:   # the deltoid wraps the top of the arm, long down the arm, flat against the trunk
        c, rr = deltoid; it.append(ell(np.asarray(c, float) + (E - S) * .1, (rr * .9, rr * .86, rr * 1.4), R=frame(E - S), k=5))
    it += hand_it
    it += list(extra)
    return {'name': name, 'idx': ID[name], 'items': it, 'k': 2.0, 'h': .55}


# ---------------------------------------------------------------- the finish half (each one a finish.Bust method; s is the Bust)
from px import N4, shift, line_px, bez_px   # noqa: E402,F401
CW, CH = kit.CW, kit.CH


def finger_lines(s, arm, step=1, start=.45):
    """the gaps between the fingers: along the midline of each neighbouring pair, where both are seen"""
    H = s.fig['sk']['hand' + arm[-1]]; F = [np.asarray(p, float) for p in H['fingers']]
    aid = kit.ID[arm]
    for i in range(3):
        a, b = F[i], F[i + 1]
        mids = (a + b) / 2
        pts = [mids[0] + (mids[1] - mids[0]) * start] + list(mids[1:])
        uv = [s.proj(p) for p in pts]
        dz = [kit.project(p, s.turn, s.shift)[2] for p in pts]
        px = []
        for j in range(len(uv) - 1):
            for q in line_px(uv[j], uv[j + 1]):
                px.append((q, dz[j]))
        for (x, y), d in px:
            if not (0 <= x < CW and 0 <= y < CH): continue
            if s.id[y, x] != aid or s.S[y, x] <= 0 or s.mats[s.M[y, x]].kind != 'skin': continue
            if abs(s.dep[y, x] - d) > 6: continue
            s.S[y, x] = step; s.keep[y, x] = True


METHODS = ['finger_lines']
