"""The hair kit (plan F4): a cap over the skull, tapered locks and curtains of them, a buzz cut with an M hairline, a beard of clumps
and a moustache (3D); and in the finish the hand-drawn lock ribbons, two hard shine bands and pointed tips (2D)."""
import math
import numpy as np
import kit
from kit import V, unit, rodr, frame, ell, cone, box, torus, shell, chain, ID   # noqa: F401


def skull_pt(Hd, th, ph, off=0.0):
    """a point on (or off) the cranium: th elevation (90 = the crown), ph azimuth (0 = the face, +90 = the figure's left)"""
    c, R = Hd['cran']; t, p = math.radians(th), math.radians(ph)
    d = np.array([math.sin(p) * math.cos(t), -math.cos(p) * math.cos(t), math.sin(t)])
    return np.asarray(c, float) + d * np.asarray(R, float) * (1 + off)


def lock(Hd, a, b, fall=(), r=(3.2, .6), off=.1, n=5, mid=None, taper=1.4):
    """a tapered lock from skull angles a=(th, ph) to b over the skull, then falling by the offsets in `fall` (cumulative)"""
    pts = []
    for i in range(n):
        t = i / (n - 1)
        th = a[0] + (b[0] - a[0]) * t; ph = a[1] + (b[1] - a[1]) * t
        if mid is not None: th += mid * math.sin(math.pi * t)
        pts.append(skull_pt(Hd, th, ph, off + .04 * math.sin(math.pi * t)))
    p = pts[-1]
    for d in fall:
        p = p + np.asarray(d, float); pts.append(p)
    m = len(pts); rad = [r[0] + (r[1] - r[0]) * (i / (m - 1)) ** taper for i in range(m)]
    rad[0] = r[0] * .8
    return chain(pts, rad, k=1.2)


def curtain(Hd, a0, a1, b0, b1, fall, n=3, r=(5.0, .9), jit=1.5, seed=0, **kw):
    """n locks side by side (roots a0..a1, skull ends b0..b1) falling together: a sheet of hair with grooves and uneven tips"""
    rnd = np.random.RandomState(seed); out = []
    for i in range(n):
        t = i / max(n - 1, 1)
        a = (a0[0] + (a1[0] - a0[0]) * t, a0[1] + (a1[1] - a0[1]) * t); b = (b0[0] + (b1[0] - b0[0]) * t, b0[1] + (b1[1] - b0[1]) * t)
        fl = [tuple(np.asarray(d, float) + rnd.uniform(-jit, jit, 3) * (0, 0, 1) + (rnd.uniform(-.6, .6), 0, 0)) for d in fall]
        cut = rnd.randint(0, 2) if len(fl) > 3 else 0
        out.append(lock(Hd, a, b, fl[:len(fl) - cut], r=(r[0] * rnd.uniform(.9, 1.1), r[1]), **kw))
    return out


def hair_cap(Hd, side, front, th=2.2, name='hairbase'):
    """the hair's base: a shell over the cranium above the hairline (side: [(y, z)...] profile, front: [(x, z)...])"""
    return {'name': name, 'idx': ID[name], 'items': [shell('head', -.4, th, {'poly': front, 'side': side})], 'h': .55, 'sm': 2}


def beard_parts(Hd, B):
    """a full beard: a shell over the jaw, chin and cheeks below a curved cheek line, plus clumps hanging at its edge, and a moustache"""
    cheek_line = [(-20.5, 179), (-18.5, 166), (-14, 160.5), (-9, 158.5), (-5, 162.5), (0, 163.5), (5, 162.5), (9, 158.5), (14, 160.5),
                  (18.5, 166), (20.5, 179), (22, 152), (14, 142), (0, 139.5), (-14, 142), (-22, 152)]
    it = [shell('head', -.8, 2.8, {'poly': cheek_line, 'y': (-60, 12)}, k=2)]
    # clumps round the jaw and chin (tapered, pointing down and a little forward)
    for i, (x, z, ln) in enumerate(((-15, 149, 4), (-9, 145, 5), (-3, 143, 6), (3.5, 143, 6), (9.5, 145, 5), (15, 149, 4))):
        y = -15 + abs(x) * .5
        it += chain([(x, y, z + 4), (x * 1.04, y - 1.2, z - ln * .5), (x * 1.06, y - .4, z - ln)], [3.0, 2.4, .9], k=2.5)
    return {'name': 'beard', 'idx': ID['beard'], 'items': it, 'k': 2.0, 'h': .5, 'sm': 1}


def stache_part(Hd):
    """the moustache: two tapered clumps from under the nose out over the mouth corners (its own part: a line where it lies on the beard)"""
    it = []
    for s in (-1, 1):
        it += chain([(s * 1.2, -27.4, 168), (s * 5.5, -26.6, 166), (s * 10, -23.6, 161.8)], [2.6, 2.3, 1.0], k=1.5)
    return {'name': 'stache', 'idx': ID['stache'], 'items': it, 'k': 1.5, 'h': .45, 'sm': 1}


def buzz_part(Hd):
    """a matte buzz cut: a thin shell over the skull above the hairline"""
    back = [(-7, 240), (-7, 175), (0, 172), (10, 166), (40, 160), (40, 240)]
    front = [(-40, 150), (-21.5, 150), (-21, 178), (-17.5, 186.5), (-11, 189), (-4, 191.5), (0, 192), (4, 191.5), (11, 189), (17.5, 186.5),
             (21, 178), (21.5, 150), (40, 150), (40, 240), (-40, 240)]
    return {'name': 'hairbase', 'idx': ID['hairbase'], 'items': [shell('head', -.6, 1.6, {'side': back, 'poly': [(-40, 150), (40, 150), (40, 240), (-40, 240)]}),
                                                                  shell('head', -.6, 1.6, {'poly': front, 'y': (-60, -5)})], 'h': .5,
            'sm': 1}


# ---------------------------------------------------------------- the finish half (each one a finish.Bust method; s is the Bust)
from px import N4, shift, line_px, bez_px   # noqa: E402,F401
CW, CH = kit.CW, kit.CH


def draw_locks(s, mats, pink=None, width=1.0, root_skip=.12, far_dim=1, edge_skin=0):
    """hand-drawn locks over the render: each 3D lock projected and drawn as a tapered ribbon, far locks first. Across a lock: its
    lit half a step up, its shaded half a step down and its shaded edge two; where a lock passes under a nearer one, a deep line on
    the far lock; far locks a step darker than near ones. Ribbons may cross the forehead skin (a fringe), with an outline there.
    pink=(material, z): below z (figure frame, staggered per lock) the lock turns to that material."""
    locks = s.fig.get('locks') or []; radii = s.fig.get('lock_r') or []
    if not locks: return
    M = np.asarray(s.fig['headM']); A, T = M[:3, :3], M[:3, 3]; sc = abs(np.linalg.det(A)) ** (1 / 3)
    hairm = [s.mid[n] for n in mats if n in s.mid]
    skin_ids = [i for i, mt in enumerate(s.mats) if mt is not None and mt.kind == 'skin']
    allow = s.alpha & (np.isin(s.M, hairm) | (np.isin(s.M, skin_ids) & (s.id == kit.ID['head'])))
    info = []
    for L, R in zip(locks, radii):
        P3 = np.asarray(L, float) @ A.T + T
        uv = np.array([s.proj(p) for p in P3]); dz = np.array([kit.project(p, s.turn, s.shift)[2] for p in P3])
        r = np.asarray(R, float) * sc * s.zoom * width
        seg = np.linalg.norm(np.diff(uv, axis=0), axis=1); tot = max(seg.sum(), 1e-6)
        U, D, Rr, Tt = [], [], [], []; acc = 0.0
        for j in range(len(uv) - 1):
            n = max(1, int(np.ceil(seg[j] * 1.5)))
            for k in range(n):
                f = k / n; U.append(uv[j] * (1 - f) + uv[j + 1] * f); D.append(dz[j] * (1 - f) + dz[j + 1] * f)
                Rr.append(r[j] * (1 - f) + r[j + 1] * f); Tt.append((acc + seg[j] * f) / tot)
            acc += seg[j]
        U.append(uv[-1]); D.append(dz[-1]); Rr.append(r[-1] * .3); Tt.append(1.0)
        Tt = np.array(Tt); Rr = np.array(Rr) * np.clip((1 - Tt) * 4, .25, 1)      # a pointed tip over the last quarter
        info.append((np.array(U), np.array(D), Rr, Tt, float(np.mean(dz))))
    order = sorted(range(len(info)), key=lambda i: -info[i][4])
    med = np.median([q[4] for q in info])
    LK = -np.ones((CH, CW), int); SC = np.zeros((CH, CW)); TT = np.zeros((CH, CW)); LD = np.full((CH, CW), 1e9); LIT = np.zeros((CH, CW))
    Ld = np.array([-.6, -.8])
    for i in order:
        U, D, Rr, Tt, md = info[i]
        x0, y0 = np.floor(U.min(0) - Rr.max() - 1).astype(int); x1, y1 = np.ceil(U.max(0) + Rr.max() + 1).astype(int)
        x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, CW - 1), min(y1, CH - 1)
        if x1 <= x0 or y1 <= y0: continue
        gy, gx = np.mgrid[y0:y1 + 1, x0:x1 + 1]; Px = np.stack([gx.ravel() + .5, gy.ravel() + .5], 1)
        d2 = ((Px[:, None, :] - U[None, :, :]) ** 2).sum(-1); j = d2.argmin(1); dist = np.sqrt(d2[np.arange(len(Px)), j])
        ins = dist <= Rr[j]
        jn = np.clip(j + 1, 0, len(U) - 1); jp = np.clip(j - 1, 0, len(U) - 1)
        tan = U[jn] - U[jp]; tan = tan / (np.linalg.norm(tan, axis=1, keepdims=True) + 1e-9)
        nrm = np.stack([-tan[:, 1], tan[:, 0]], 1); off = ((Px - U[j]) * nrm).sum(1)
        ys = gy.ravel()[ins]; xs = gx.ravel()[ins]; jj = j[ins]
        ok = allow[ys, xs] & (np.isin(s.M[ys, xs], hairm) | (D[jj] < s.dep[ys, xs] - .3))   # over skin only where the lock is in front
        ys, xs, jj = ys[ok], xs[ok], jj[ok]; oo = off[ins][ok]; nn = nrm[ins][ok]
        LK[ys, xs] = i; SC[ys, xs] = np.abs(oo) / np.maximum(Rr[jj], .6); TT[ys, xs] = Tt[jj]; LD[ys, xs] = D[jj]
        LIT[ys, xs] = np.sign(oo) * (nn @ Ld)
    painted = LK >= 0
    if not painted.any(): return
    base = hairm[0]
    over = painted & ~np.isin(s.M, hairm)
    s.M[over] = base
    kk = s.k
    st0 = np.where(kk > .6, 4, np.where(kk > .2, 3, 2))
    s.S[over] = st0[over]
    st = s.S.copy()
    mod = np.zeros((CH, CW), int)
    mod[painted & (LIT > 0) & (SC > .2)] += 1
    mod[painted & (LIT < 0) & (SC > .4)] -= 1
    mod[painted & (LIT < 0) & (SC > .8)] -= 1
    far = np.array([info[i][4] > med for i in range(len(info))])
    mod[painted & far[np.maximum(LK, 0)]] -= far_dim
    caps = np.array([0] + [mt.cap for mt in s.mats[1:]])
    st = np.where(painted, np.clip(st + mod, 1, caps[s.M]), st)
    for dx, dy in N4:
        q = shift(LK, dx, dy, -1); qd = shift(LD, dx, dy, 1e9)
        e = painted & (q >= 0) & (q != LK) & (LD > qd + .3) & (TT > root_skip)
        st[e] = 1
        qs = shift(np.isin(s.M, skin_ids), dx, dy, False)
        st[over & qs] = edge_skin
    st[painted & (s.line == 2)] = 0
    s.S = st; s.keep |= painted
    s.LK = LK
    if pink:
        pm, z0 = pink
        zz = z0 + (np.maximum(LK, 0) % 3) * 3.0
        turn = painted & (s.pos[..., 2] < zz) & (s.M == base)
        s.M[turn] = s.mid[pm]



def shine(s):
    """two hard shine bands on the hair: rings round the skull at fixed elevations (head frame), on the lit side only, broken into
    clumps by a zigzag along the band and cut where the hair turns from the light"""
    sh = s.C.get('shine')
    if not sh: return
    sel = s.where(*sh['mats']) & (s.S > 0) & (s.line == 0)
    if not sel.any(): return
    M = np.asarray(s.fig['headM']); c, R = s.fig['head']['cran']
    P = s.pos[sel]; q = (P - M[:3, 3]) @ M[:3, :3] / (np.linalg.det(M[:3, :3]) ** (2 / 3)) - np.asarray(c, float)
    el = np.degrees(np.arctan2(q[:, 2], np.hypot(q[:, 0], q[:, 1])))
    ys, xs = np.nonzero(sel)
    zig = 2.2 * ((xs // 2) % 3 == 1) - 1.4 * ((xs // 3) % 2)
    k = s.k[sel]
    st = s.S[sel].copy()
    for i, (a, b) in enumerate(sh['bands']):
        band = (el + zig > a) & (el + zig < b) & (k > (.45 if i == 0 else .55))
        core = band & (el + zig > a + 2) & (el + zig < b - 2) & (k > .7)
        st[band] = np.maximum(st[band], 5); st[core] = 6
    s.S[sel] = st
    s.keep[sel] |= st >= 5



def notch_tips(s, mats, every=3):
    """pointed tips where hair ends against open ground: the last pixels of every few columns are cut away (before the lines)"""
    sel = s.where(*mats) & s.alpha
    for x in range(CW):
        col = np.nonzero(sel[:, x])[0]
        if not len(col): continue
        y = col[-1]
        if y + 1 < CH and s.alpha[y + 1, x]: continue
        cut = (1, 2, 0)[(x // every + x) % 3] if x % every else 0
        for k in range(cut):
            if sel[y - k, x]: s.alpha[y - k, x] = False; s.M[y - k, x] = 0; s.id[y - k, x] = 0; s.S[y - k, x] = 0



def strands(s, mats, every=1, seed=0, t0=(.18, .4), t1=(.75, 1.0), step=-2, light=True):
    """strand lines: each hair pixel belongs to its nearest lock (3D, head frame); where neighbours belong to different locks, a
    broken line in the deep step on the nearer side, over a random stretch of each lock, and a lit pixel beside it"""
    locks = s.fig.get('locks') or []
    sel = s.where(*mats) & (s.S > 0) & (s.line == 0)
    if not locks or not sel.any(): return
    M = np.asarray(s.fig['headM']); A = M[:3, :3]; T = M[:3, 3]
    ys, xs = np.nonzero(sel); P = s.pos[sel]
    best = np.full(len(P), 1e9); who = np.zeros(len(P), int); tt = np.zeros(len(P))
    for i, L in enumerate(locks):
        pts = (np.asarray(L, float) @ A.T) + T
        n = len(pts); seglen = np.linalg.norm(np.diff(pts, axis=0), axis=1); cum = np.concatenate([[0], np.cumsum(seglen)]) / max(seglen.sum(), 1e-6)
        for j in range(n - 1):
            t, d = kit.seg_param(P, pts[j], pts[j + 1])
            m = d < best; best[m] = d[m]; who[m] = i; tt[m] = cum[j] + (cum[j + 1] - cum[j]) * np.clip(t[m], 0, 1)
    W = np.full((CH, CW), -1); W[ys, xs] = who; Tm = np.zeros((CH, CW)); Tm[ys, xs] = tt
    rnd = np.random.RandomState(seed)
    lo = rnd.uniform(*t0, len(locks)); hi = rnd.uniform(*t1, len(locks))
    out = []; lit = []
    for dx, dy in N4[1::2] + ((1, 0),):
        q = shift(W, dx, dy, -1); qd = shift(s.dep, dx, dy, 1e9)
        e = sel & (q >= 0) & (q != W) & (s.dep <= qd + .5)
        for y, x in zip(*np.nonzero(e)):
            i = W[y, x]
            if lo[i] <= Tm[y, x] <= hi[i]: out.append((x, y)); lit.append((x - dx, y - dy) if dx or dy else (x, y))
    s.put(out, rel=step)
    if light: s.put([p for p in lit if p not in out], rel=1)



def strokes(s, mats, seed=0, k_min=.5, frac=.55, step=1):
    """highlight strokes: one pixel light lines along each lock's centre, on its lit stretch, broken at random"""
    locks = s.fig.get('locks') or []
    if not locks: return
    M = np.asarray(s.fig['headM']); A = M[:3, :3]; T = M[:3, 3]
    ok = [s.mid[n] for n in mats if n in s.mid]
    rnd = np.random.RandomState(seed)
    for L in locks:
        pts = (np.asarray(L, float) @ A.T) + T
        n = len(pts); a = rnd.uniform(.15, .5); b = a + rnd.uniform(.2, .45)
        uv = [s.proj(p) for p in pts]; dz = [kit.project(p, s.turn, s.shift)[2] for p in pts]
        for j in range(n - 1):
            t = j / (n - 1)
            if not (a <= t <= b) or rnd.rand() > frac + .3: continue
            for (x, y) in line_px(uv[j], uv[j + 1]):
                if not (0 <= x < CW and 0 <= y < CH) or s.M[y, x] not in ok or s.line[y, x] or s.S[y, x] <= 0: continue
                if s.k[y, x] < k_min or abs(s.dep[y, x] - dz[j]) > 7: continue
                s.S[y, x] = min(s.S[y, x] + step, 6); s.keep[y, x] = True


METHODS = ['draw_locks', 'shine', 'notch_tips', 'strands', 'strokes']
