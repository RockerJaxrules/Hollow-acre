"""The clump hair kit (plan F4/F5, drill 1): hair drawn in 2D over the 3D head, the way the reference busts draw it, by the studio's
three steps (SH_PARITY_PLAN section 11):

  1. CONCEPT at 3x: each clump is a tapered stroke along a spine (a Catmull-Rom curve through points in head units: x right, y down,
     1 = the projected cranium radius, 0 = its centre), shaded at 3x as a cylinder lit from the top left, on the head's dome, darker at
     the root where it tucks under the clump in front, back layers darker; two shine bands cut across the lit half of each clump.
  2. REDUCE to the cell: each pixel takes its 3x block's majority clump (so tips come to points), the block's mean light stepped into the
     material's ramp, the shine where most of the block shines.
  3. POLISH, a separate pass: a deep line on a clump where a nearer clump covers it, lone pixels of a step melted into their clump, shine
     clusters under 2 px dropped, a cast shadow on the skin under the hair's edge.

Layers: 'back' paints only where nothing of the figure is (behind the head and shoulders), 'mid' over the head and empty ground (never
over the body), 'front' over everything. The buzz cut is its own mode (`buzz`): the skull's own light in a matte ramp above an M
hairline, short strokes growing out from the crown, a fuzzy 1 px edge, never a shell off the skull (LESSONS P2a r3).
A character opts in with C['clumps'] = dict(clumps=[...], shine=..., seed=...) or C['buzz2d'] = dict(...), and has no 3D hair."""
import math
import numpy as np
from scipy import ndimage

import kit
from px import N4, shift

CW, CH = kit.CW, kit.CH
K = 3   # the concept scale


def head_frame(s):
    """the projected cranium: centre (u, v) in cell px and its radius in px (the mean of its projected x and z half axes)"""
    Hd = s.fig['head']; c, R = Hd['cran']; c = np.asarray(c, float); R = np.asarray(R, float)
    cu, cv = s.proj(c, head=True)
    xu, _ = s.proj(c + (R[0], 0, 0), head=True); _, zv = s.proj(c + (0, 0, R[2]), head=True)
    xu2, _ = s.proj(c - (R[0], 0, 0), head=True)
    r = (abs(xu - xu2) / 2 + abs(cv - zv)) / 2
    return float(cu), float(cv), float(r)


def catmull(pts, n=64):
    P = np.asarray(pts, float)
    if len(P) == 2: P = np.array([P[0], P[0] * 2 / 3 + P[1] / 3, P[0] / 3 + P[1] * 2 / 3, P[1]])
    P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    seg = len(P) - 3
    for i in range(seg):
        p0, p1, p2, p3 = P[i:i + 4]
        m = max(4, n // seg)
        for k in range(m):
            t = k / m
            out.append(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-2])
    return np.array(out)


def width_profile(t, w, root=.75, belly=.3, taper=1.3, tip=0.0):
    """half width along a clump: from root*w at the root, full by `belly`, then tapering to a point (or to tip*w)"""
    up = root + (1 - root) * np.clip(t / max(belly, 1e-3), 0, 1) ** .7
    down = np.clip((1 - t) / max(1 - belly, 1e-3), 0, 1) ** (1 / taper)
    return w * np.where(t < belly, up, tip + (1 - tip) * down)


LIGHT = np.array([-.52, -.68, .52]); LIGHT = LIGHT / np.linalg.norm(LIGHT)


def concept(s, spec, frame=None):
    """step 1: the clumps at 3x. Returns per 3x pixel: clump index (-1 none), light 0..1, shine level (0, 1 band, 2 core).
    frame: (u0, v0, unit) of the clumps' coordinates (default the head frame; (0, 0, 1) for cell px)"""
    cu, cv, r = frame if frame is not None else head_frame(s)
    W, H = CW * K, CH * K
    ID = -np.ones((H, W), int); LV = np.zeros((H, W)); SH = np.zeros((H, W), int)
    fig = np.repeat(np.repeat(s.alpha, K, 0), K, 1)
    body = np.repeat(np.repeat(s.alpha & ~s.ids('head', 'hairbase', 'hairback', 'locks', 'glasses'), K, 0), K, 1)
    headm = np.repeat(np.repeat(s.alpha & s.ids('head', 'glasses'), K, 0), K, 1)
    rnd = np.random.RandomState(spec.get('seed', 0))
    bands = spec.get('shine', [dict(rho=.62, w=.07)])
    dome_c = np.array(spec.get('dome_c', (0.0, .05)))
    clumps = spec['clumps']
    layer_rank = {'back': 0, 'frontb': 1, 'mid': 2, 'front': 3}
    order = sorted(range(len(clumps)), key=lambda i: (layer_rank[clumps[i].get('layer', 'mid')], i))
    for i in order:
        c = clumps[i]
        sp = catmull(c['p'], 96)
        U = np.stack([cu + sp[:, 0] * r, cv + sp[:, 1] * r], 1) * K       # 3x px
        seg = np.linalg.norm(np.diff(U, axis=0), axis=1); T = np.concatenate([[0], np.cumsum(seg)]); T = T / max(T[-1], 1e-6)
        Wd = width_profile(T, c.get('w', .2) * r * K, c.get('root', .75), c.get('belly', .3), c.get('taper', 1.3), c.get('tip', 0.0))
        x0, y0 = np.floor(U.min(0) - Wd.max() - 2).astype(int); x1, y1 = np.ceil(U.max(0) + Wd.max() + 2).astype(int)
        x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W - 1), min(y1, H - 1)
        if x1 <= x0 or y1 <= y0: continue
        gy, gx = np.mgrid[y0:y1 + 1, x0:x1 + 1]; Px = np.stack([gx.ravel() + .5, gy.ravel() + .5], 1)
        d2 = ((Px[:, None, :] - U[None, :, :]) ** 2).sum(-1); j = d2.argmin(1); dist = np.sqrt(d2[np.arange(len(Px)), j])
        jn = np.clip(j + 1, 0, len(U) - 1); jp = np.clip(j - 1, 0, len(U) - 1)
        tan = U[jn] - U[jp]; tan /= (np.linalg.norm(tan, axis=1, keepdims=True) + 1e-9)
        nrm = np.stack([-tan[:, 1], tan[:, 0]], 1); off = ((Px - U[j]) * nrm).sum(1)
        ins = (dist <= Wd[j]) & (j > 0) | ((j == 0) & (dist <= Wd[0]) & (((Px - U[0]) * tan).sum(1) >= -1))
        lay = c.get('layer', 'mid'); ys, xs = gy.ravel()[ins], gx.ravel()[ins]
        if lay == 'back': ok = ~fig[ys, xs] | (ID[ys, xs] >= 0)
        elif lay == 'mid': ok = ~body[ys, xs] | (ID[ys, xs] >= 0)
        elif lay == 'frontb': ok = ~headm[ys, xs] | (ID[ys, xs] >= 0)     # over the body, behind the head (a curtain behind the ear)
        else: ok = np.ones(len(ys), bool)
        sel = np.nonzero(ins)[0][ok]; ys, xs = ys[ok], xs[ok]
        if not len(sel): continue
        u = np.clip(off[sel] / np.maximum(Wd[j[sel]], 1e-3), -1, 1); t = T[j[sel]]; n2 = nrm[sel]
        N = np.stack([u * n2[:, 0], u * n2[:, 1], np.sqrt(np.clip(1 - u * u, 0, 1))], 1)
        lam = np.clip(N @ LIGHT, 0, 1)
        q = np.stack([(xs + .5) / K - cu, (ys + .5) / K - cv], 1) / r - dome_c
        qq = np.clip((q ** 2).sum(1), 0, 1)
        D = np.stack([q[:, 0], q[:, 1], np.sqrt(1 - qq) + .15], 1); D /= np.linalg.norm(D, axis=1, keepdims=True)
        lamD = np.clip(D @ LIGHT, 0, 1)
        dome = c.get('dome', 1.0 if lay != 'back' else .5) * np.clip(1.7 - np.sqrt((q ** 2).sum(1)), 0, 1)   # hanging lengths: the lock's own
        v = (1 - .45 * dome) * lam ** spec.get('gamma', 1.4) + .45 * dome * lamD + (1 - dome) * spec.get('hang_lift', .12)   # cylinder
        v = v * (1 + rnd.uniform(-1, 1) * spec.get('jit', .08))
        v = v * (c.get('root_k', .5) + (1 - c.get('root_k', .5)) * np.clip(t / c.get('root_len', .22), 0, 1) ** .8)
        v = v * c.get('k', 1.0) * (.72 if lay == 'back' else 1.0)
        if c.get('wave_n'):   # waves: light and dark run S-shaped across the lock, not only in its outline
            v = v * (1 + c.get('wave_k', .35) * np.sin(2 * np.pi * c['wave_n'] * t + u * 1.3 + i * 1.7))
        ID[ys, xs] = i; LV[ys, xs] = v; SH[ys, xs] = 0
        # the shine: lens-shaped streaks on the lit half where the clump crosses a band (a ring round the dome), broken per clump
        for b in ([] if c.get('no_shine') else bands):
            if b.get('t') is not None:   # a band at a fixed place along hanging lengths
                d = (t - b['t'] - rnd.uniform(-.04, .04)) / b['w']
            else:
                rho = np.sqrt(((q - np.array(b.get('c', (0, 0)))) ** 2 / np.array(b.get('ax', (1.0, .9))) ** 2).sum(1))
                d = (rho - b['rho'] - rnd.uniform(-.05, .05)) / b['w']
            lens = 1 - np.abs(u + .25) / .62
            on = (np.abs(d) < lens) & (lens > 0) & (v > b.get('vmin', .35)) & (q[:, 0] < b.get('xmax', .45))
            core = on & (np.abs(d) < lens * .45) & (lens > .35)
            SH[ys[on], xs[on]] = np.maximum(SH[ys[on], xs[on]], 1); SH[ys[core], xs[core]] = 2
    return dict(ID=ID, LV=LV, SH=SH, order=order, frame=(cu, cv, r))


def reduce(cc, thr=(.1, .24, .44, .74)):
    """step 2: 3x -> the cell. Majority clump per block (5 of 9 to exist), mean light stepped, shine where 3+ of 9 shine (core 2+)"""
    ID, LV, SH = cc['ID'], cc['LV'], cc['SH']
    b = ID.reshape(CH, K, CW, K).transpose(0, 2, 1, 3).reshape(CH, CW, K * K)
    lv = LV.reshape(CH, K, CW, K).transpose(0, 2, 1, 3).reshape(CH, CW, K * K)
    sh = SH.reshape(CH, K, CW, K).transpose(0, 2, 1, 3).reshape(CH, CW, K * K)
    out = -np.ones((CH, CW), int); st = np.zeros((CH, CW), int); shn = np.zeros((CH, CW), int)
    ys, xs = np.nonzero((b >= 0).sum(-1) >= 5)
    for y, x in zip(ys, xs):
        v = b[y, x]; vals, cnt = np.unique(v[v >= 0], return_counts=True)
        i = vals[cnt.argmax()]; m = v == i
        out[y, x] = i
        L = lv[y, x][m].mean()
        st[y, x] = 1 + int(L > thr[0]) + int(L > thr[1]) + int(L > thr[2]) + int(L > thr[3])
        s_ = sh[y, x][m]
        shn[y, x] = 2 if (s_ == 2).sum() >= 2 else (1 if (s_ >= 1).sum() >= 3 else 0)
    return out, st, shn


def polish(s, out, st, shn, order, mats, clumps, major_w=.18, deep_n=3, min_run=3, edge_shade=False, pairs_all=False, line_step=1):
    """step 3, the separate pass: lines where a nearer clump covers a farther one, lone step pixels melted, shine clusters under
    2 px dropped (the band's core kept only inside its band), the skin under the hair's lower edge a step darker"""
    for i in set(out[out >= 0].tolist()):   # slivers: a clump's remnant under 6 px joins the clump it touches most
        m = out == i
        if m.sum() >= 6: continue
        nb = []
        for dx, dy in N4: nb += shift(out, dx, dy, -1)[m].tolist()
        nb = [q for q in nb if q >= 0 and q != i]
        if nb: out[m] = max(set(nb), key=nb.count)
    rank = np.full(max(order) + 2, -1); rank[np.array(order)] = np.arange(len(order))
    R = np.where(out >= 0, rank[np.maximum(out, 0)], -1)
    hair = out >= 0
    # shine: band 5, core 6; clusters under 2 px go
    s5 = hair & (shn >= 1)
    lab, n = ndimage.label(s5)
    if n:
        sz = ndimage.sum(s5, lab, range(1, n + 1)); small = np.isin(lab, np.nonzero(sz < 2)[0] + 1); s5 &= ~small
    s6 = s5 & (shn == 2)
    lab, n = ndimage.label(s6)
    if n:
        sz = ndimage.sum(s6, lab, range(1, n + 1)); s6 &= ~np.isin(lab, np.nonzero(sz < 2)[0] + 1)
    S = st.copy(); S[s5] = 6; S[s6] = 6; S[s5 & ~s6 & (st <= 3)] = 5
    # lone pixels of a step inside a clump join the most common step of their clump neighbours (lines and shine apart)
    for _ in range(2):
        for y, x in zip(*np.nonzero(hair & (S < 5))):
            nb = [(y + dy, x + dx) for dx, dy in N4 if 0 <= y + dy < CH and 0 <= x + dx < CW and out[y + dy, x + dx] == out[y, x]]
            if len(nb) >= 3 and all(S[q] != S[y, x] for q in nb):
                vals = [S[q] for q in nb if S[q] < 5]
                if vals: S[y, x] = max(set(vals), key=vals.count)
    # where a lock tucks under its neighbour the farther lock takes the nearer one's cast shadow (light from the top left): a WEDGE,
    # thick where the overlap is deep, the outline colour or the deep step in the first ring, the second shadow in the next (hair
    # drill r2: the reference's lines thicken into shadow wedges; a thin even 1 px line reads as rope)
    line = np.zeros((CH, CW), bool)
    near_mask = {}
    for i in set(out[out >= 0].tolist()): near_mask[i] = out == i
    ring1 = np.zeros((CH, CW), bool); ring2 = np.zeros((CH, CW), bool)
    for i, mi in near_mask.items():
        if deep_n == 0: break
        r1 = np.zeros((CH, CW), bool); r2 = np.zeros((CH, CW), bool)
        for dx, dy in ((1, 1), (0, 1), (1, 0)): r1 |= shift(mi, dx, dy, False)
        for dx, dy in ((2, 2), (1, 2), (2, 1), (0, 2), (2, 0), (2, 3), (3, 2)): r2 |= shift(mi, dx, dy, False)
        farther = hair & (R < rank[i]) & ~mi
        ring1 |= r1 & farther; ring2 |= r2 & farther & ~r1
    if pairs_all:   # (hands) every neighbouring pair: the line on the farther shape all along the nearer one's edge
        for dx, dy in N4:
            q = shift(R, dx, dy, -1); line |= hair & (q > R) & (q >= 0)
    line |= ring1
    S[line] = line_step
    S[ring2 & ~line & (S > 2)] = 2
    if edge_shade:   # the shaded edge of every clump a step down
        L2 = np.array([-.6, -.8])
        for dx, dy in N4 + ((1, 1),):
            if dx * L2[0] + dy * L2[1] >= 0: continue
            q = shift(out, dx, dy, -1)
            e = hair & (q != out) & ~line & (S < 5)
            S[e] = np.maximum(S[e] - 1, 1)
    return S, line


def band(s, spec, frame, out, S):
    """one crisp highlight band, 2 px, along an arc over the crown (spec['band']: points in head units), across every clump it meets,
    broken by a 1 px gap at each clump's edge, its ends tapered; a light row under it. Pieces under 3 px go."""
    b = spec.get('band')
    if not b: return S
    cu, cv, r = frame
    from px import line_px
    pts = [(cu + x * r, cv + y * r) for x, y in b['arc']]
    on = np.zeros((CH, CW), bool)
    path = []
    for p0, p1 in zip(pts[:-1], pts[1:]): path += line_px((int(round(p0[0])), int(round(p0[1]))), (int(round(p1[0])), int(round(p1[1]))))
    n = len(path)
    for k, (x, y) in enumerate(path):
        th = b.get('thick', 2) if b.get('taper', 3) <= k < n - b.get('taper', 3) else 1
        for t in range(th):
            if 0 <= y + t < CH and 0 <= x < CW: on[y + t, x] = True
    hair = out >= 0
    cres = np.zeros((CH, CW), bool)
    for i in set(out[hair].tolist()):   # one crescent per lock: the arc inside the lock, 1 px in from each edge (gaps of 2+ px), its ends 1 px
        mi = ndimage.binary_erosion(out == i)
        c = on & mi
        if c.sum() < 4: continue
        ys, xs = np.nonzero(c); xm, xM = xs.min(), xs.max()
        tip = (xs <= xm) | (xs >= xM)
        lowr = np.zeros_like(c); lowr[ys[tip], xs[tip]] = True
        c &= ~(lowr & shift(c, 0, -1, False))   # the end columns thin to 1 px
        cres |= c
    on = cres
    S = S.copy(); S[on] = 6
    below = shift(on, 0, 1, False) & hair & ~on & (S < 5)
    S[below] = 5
    return S


def paint(s):
    """the pre_lines hook: replace any 3D hair with the clump hair (concept, reduce, polish) and write it into the bust"""
    spec = s.C['clumps']
    mats = spec.get('mats', ('hair',))
    if not spec.get('clumps'): return
    cc = concept(s, spec)
    out, st, shn = reduce(cc, spec.get('thr', (.1, .24, .44, .74)))
    S, line = polish(s, out, st, shn, cc['order'], mats, spec['clumps'], spec.get('major_w', .18), spec.get('deep_n', 3))
    S = band(s, spec, cc['frame'], out, S)
    hair = out >= 0
    clumps = spec['clumps']
    matof = np.array([s.mid[c.get('mat', mats[0])] for c in clumps] + [0])
    # the pink (or any second colour) through the lengths: below a wavy line in head units, per clump
    s.M[hair] = matof[out[hair]]
    if spec.get('ends'):
        e = spec['ends']; cu, cv, r = cc['frame']
        yy, xx = np.nonzero(hair)
        yl = cv + r * (e['y'] + e.get('amp', .08) * np.sin((xx - cu) / r * e.get('freq', 9.0) + out[yy, xx] * 1.7))
        turn = yy > yl
        s.M[yy[turn], xx[turn]] = s.mid[e['mat']]
        # the colours fade over a few rows (a hard row reads as dipped dye): half the pixels in the two rows above, a quarter above that
        d_ = yl - yy
        bay = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0
        fl = e.get('fade', 8)
        mix_ = (d_ > 0) & (d_ <= fl) & (bay[yy % 4, xx % 4] < 1 - d_ / fl)
        s.M[yy[mix_], xx[mix_]] = s.mid[e['mat']]
    caps = np.array([0] + [mt.cap for mt in s.mats[1:]])
    s.S[hair] = np.minimum(S[hair], np.maximum(caps[s.M[hair]], 5) if spec.get('allow_hi', True) else caps[s.M[hair]])
    s.S[hair & (S == 6)] = 6
    newpx = hair & ~s.alpha
    s.alpha |= hair
    lay = np.array([{'back': 0, 'frontb': 1, 'mid': 1, 'front': 2}[c.get('layer', 'mid')] for c in clumps] + [0])
    L = np.where(hair, lay[np.maximum(out, 0)], -1)
    hd = s.ids('head') & ~hair
    fd = float(np.min(s.dep[hd])) if hd.any() else 0.0
    s.id[hair] = kit.ID['hairbase']
    s.dep[hair & (L >= 1)] = fd - 8
    s.dep[hair & (L == 0)] = 1e6
    s.keep[hair] = True
    s.hair2d = dict(out=out, line=line, frame=cc['frame'])
    if spec.get('cast', True):   # the hair's cast shadow on the skin below and right of it (light from the top left)
        sk = s.where(*[n for n, m in s.C['mats'].items() if m.get('kind') == 'skin']) & ~hair
        hm = hair & (L >= 1)
        under = (shift(hm, 0, 1, False) | shift(hm, 1, 1, False) | shift(hm, 0, 2, False) | shift(hm, 1, 2, False)) & sk
        s.S[under] = np.maximum(np.minimum(s.S[under] - 1, 3), 2)
        s.keep[under] = True


def buzz(s):
    """a matte buzz cut tight to the skull (pre_lines): the head's skin above an M hairline (head units) becomes the buzz material,
    stepped from the skull's own light into a dark matte ramp (no shine band), short strokes growing out from the crown, a 1 px fuzz
    on the skull's top contour every other pixel or two, the hairline broken into stubble by the run's `stubble` rule"""
    spec = s.C['buzz2d']; cu, cv, r = head_frame(s)
    sk = s.ids('head') & s.alpha & s.where(*[n for n, m in s.C['mats'].items() if m.get('kind') == 'skin'])
    yy, xx = np.nonzero(sk)
    X = (xx + .5 - cu) / r; Y = (yy + .5 - cv) / r
    hl = spec['hairline']   # [(x, y)...] in head units, left to right: the M
    hx, hy = np.array(hl).T
    yline = np.interp(X, hx, hy)
    back = X > spec.get('ear_x', .55)
    yline = np.where(back, np.maximum(yline, spec.get('nape_y', .9)), yline)
    sel = Y < yline
    m = np.zeros((CH, CW), bool); m[yy[sel], xx[sel]] = True
    # the fuzz: 1 px outside the skull's top contour, irregular
    rnd = np.random.RandomState(spec.get('seed', 3))
    edge = ~s.alpha & (shift(m, 0, 1, False) | shift(m, 1, 0, False) | shift(m, -1, 0, False))
    ey, ex = np.nonzero(edge)
    keep = rnd.rand(len(ey)) < spec.get('fuzz', .45)
    fz = np.zeros((CH, CW), bool); fz[ey[keep], ex[keep]] = True
    m |= fz; s.alpha |= fz
    s.id[fz] = kit.ID['head']; s.dep[fz] = s.dep[m & ~fz].min() if (m & ~fz).any() else 0
    s.pos[fz] = s.pos[np.nonzero(m & ~fz)[0][0], np.nonzero(m & ~fz)[1][0]] if (m & ~fz).any() else 0
    bz = s.mid[spec.get('mat', 'buzz')]
    s.M[m] = bz
    k = s.k[m]; a = s.a[m]
    v = .7 * k + .3 * a
    thr = spec.get('thr', (.18, .4, .66, .86))
    st = 1 + (v > thr[0]) + (v > thr[1]) + (v > thr[2]) + (v > thr[3])
    st = np.minimum(st, spec.get('cap', 4)).astype(int)
    s.S[m] = st
    # short strokes: 2-3 px dashes a step lighter on the lit half, a step darker on the shaded half, pointing out from the crown
    ys, xs = np.nonzero(m & ~fz)
    crown = np.array([cu + spec.get('crown', (.1, -.75))[0] * r, cv + spec.get('crown', (.1, -.75))[1] * r])
    lit = spec.get('lit', .62)   # the lit top-left area: one step up where the skull faces the light, as one region
    vv = np.zeros((CH, CW)); vv[m] = v
    s.S[m & (vv > lit)] = np.minimum(s.S[m & (vv > lit)] + 1, spec.get('cap', 4) + 1)
    for i in rnd.permutation(len(ys))[:int(len(ys) * spec.get('strokes', .16))]:
        y, x = ys[i], xs[i]; d = np.array([x - crown[0], y - crown[1]]); d = d / (np.linalg.norm(d) + 1e-6)
        up = s.S[y, x] >= 3
        if vv[y, x] > lit: continue   # no strokes across the lit area
        for k_ in range(3):
            X_, Y_ = int(round(x + d[0] * k_)), int(round(y + d[1] * k_))
            if 0 <= X_ < CW and 0 <= Y_ < CH and m[Y_, X_] and not fz[Y_, X_]:
                s.S[Y_, X_] = int(np.clip(s.S[Y_, X_] + (1 if up else -1), 1, spec.get('cap', 4) + 1))
                s.keep[Y_, X_] = True
    s.S[fz] = np.clip(s.S[fz], 1, 2)
    melt_small(s, m & ~fz, spec.get('minsz', 3))
    s.keep[m] = True
    if spec.get('tufts'): beard_tufts(s, **spec['tufts'])


def melt_small(s, m, minsz=3):
    """within mask m, clusters of one step under minsz pixels take the most common step around them"""
    for _ in range(2):
        for st_ in np.unique(s.S[m]):
            c = m & (s.S == st_); lab, n = ndimage.label(c)
            if not n: continue
            sz = ndimage.sum(c, lab, range(1, n + 1))
            for i in np.nonzero(sz < minsz)[0]:
                cm = lab == i + 1; nb = []
                for dx, dy in N4: nb += s.S[shift(cm, dx, dy, False) & m & ~cm].tolist()
                if nb: s.S[cm] = max(set(nb), key=nb.count)



def beard_tufts(s, mat='beard', every=3, length=(2, 5), seed=5):
    """the beard's edge broken into tufts: at every few columns of its lower and outer edge, a point 1-2 px wide hangs 2-5 px down
    and outward, over whatever is below it (a full beard is clumps, not a smooth mask)"""
    rnd = np.random.RandomState(seed)
    bd = s.where(mat) & s.alpha
    low = bd & ~shift(bd, 0, -1, False)     # beard pixels whose pixel below is not beard
    ys, xs = np.nonzero(low)
    if not len(xs): return
    cx = xs.mean(); b = s.mid[mat]
    for x in sorted(set(xs.tolist())):
        if (x + seed) % every: continue
        y = ys[xs == x].max()
        L = rnd.randint(length[0], length[1] + 1); lean = (1 if x > cx else -1) * (rnd.rand() < .6)
        for k in range(1, L + 1):
            X = int(round(x + lean * k * .5)); Y = y + k
            for X2 in ([X, X + (1 if lean >= 0 else -1)] if k < L * .5 else [X]):
                if 0 <= X2 < CW and 0 <= Y < CH:
                    s.M[Y, X2] = b; s.S[Y, X2] = 1 if k == L or X2 != X else 2; s.alpha[Y, X2] = True
                    s.id[Y, X2] = kit.ID['beard']; s.dep[Y, X2] = s.dep[y, x]; s.keep[Y, X2] = True


def fingers2d(s):
    """drill 2, the hands: each finger of the posed 3D hand drawn again in 2D as a tapered cylinder along its projected joints (concept
    at 3x, reduced, polished), farther fingers first, so every finger reads apart: a deep line where a nearer finger lies over a
    farther one, the lit top of each finger a step up, the tip rounded, a light pixel on the knuckle"""
    spec = s.C['fingers2d']
    skin = spec.get('mat', 'skin'); cl = []; dep = []; arm_of = []
    for hand, arm in spec.get('hands', (('handL', 'armL'), ('handR', 'armR'))):
        H = s.fig['sk'].get(hand)
        if not H: continue
        for i, pts in enumerate(H['fingers']):
            if i in spec.get('skip', {}).get(hand, ()): continue
            P = np.array([s.proj(p) for p in pts]); D = np.mean([kit.project(p, s.turn, s.shift)[2] for p in pts])
            w = spec.get('w', 1.55) * (1.25 if i == 4 else 1.0) * spec.get('scale', {}).get(hand, 1.0)
            cl.append(dict(p=[tuple(q) for q in P], w=w, layer='front', mat=skin, root=1.0, belly=.15, taper=.5, tip=.62,
                           dome=0.0, no_shine=True, root_k=.9, k=spec.get('k', 1.08)))
            dep.append(D); arm_of.append(arm)
    if not cl: return
    order = np.argsort(-np.array(dep))     # farther first
    cl = [cl[i] for i in order]; arm_of = [arm_of[i] for i in order]
    fs = dict(clumps=cl, seed=9, shine=[], gamma=spec.get('gamma', 1.2))
    cc = concept(s, fs, frame=(0.0, 0.0, 1.0))
    out, st, shn = reduce(cc, spec.get('thr', (.06, .16, .34, .66)))
    S, line = polish(s, out, st, shn, cc['order'], (skin,), cl, major_w=0.0)
    hand = out >= 0
    if not hand.any(): return
    mt = s.mid[skin]
    s.M[hand] = mt; s.S[hand] = np.clip(S[hand], 1, s.mats[mt].cap); s.alpha |= hand; s.keep[hand] = True
    ids = np.array([kit.ID[a] for a in arm_of] + [0])
    s.id[hand] = ids[out[hand]]
    hd = s.dep[hand]; s.dep[hand] = np.minimum(hd, np.min(dep) - 2) if np.isfinite(hd).all() else np.min(dep) - 2
    # the knuckle: the first joint of each finger, a light pixel on its lit edge
    for i, c in enumerate(cl):
        if len(c['p']) < 3: continue
        x, y = int(c['p'][1][0]), int(c['p'][1][1] - 1)
        if 0 <= x < CW and 0 <= y < CH and out[y, x] == i and s.S[y, x] >= 3: s.S[y, x] = min(s.S[y, x] + 1, s.mats[mt].cap)
    s.fingers2d = dict(out=out, line=line)


FINGERS = ((-.135, .5, -7), (-.045, .56, -2), (.045, .52, 3), (.13, .42, 8))   # index..pinky: knuckle offset, length, fan (deg)


def hand2d_clumps(h):
    """one hand drawn in 2D, in cell px: h = dict(wrist=(u, v), ang (deg; 0 = fingers down, + toward the cell's right), L (px, wrist to
    the middle fingertip), curl (deg per joint), mirror (1 or -1: which side the index is on), thumb=(x, y, ang, len) or None,
    hide=(finger indices not drawn)). Returns (palm clumps, finger clumps)"""
    a = math.radians(h.get('ang', 0)); L = h['L']; m = h.get('mirror', 1)
    ax = np.array([math.cos(a), -math.sin(a)]); ay = np.array([math.sin(a), math.cos(a)])   # across, along (fingers)
    W = np.array(h['wrist'], float)
    def P(x, y): return tuple(W + (ax * x * m + ay * y) * L)
    pw = h.get('palm_w', .2)
    palm = [dict(p=[P(0, -.04), P(0, .22), P(0, .44)], w=pw * L, layer='front', root=.8, belly=.6, taper=.4, tip=.92, dome=0.0,
                 no_shine=True, root_k=1.0, k=h.get('k', 1.05))]
    fing = []
    for i, (x, ln, fan) in enumerate(FINGERS):
        if i in h.get('hide', ()): continue
        ln = ln * h.get('len', 1.0) * (h.get('lens') or (1, 1, 1, 1))[i]; fan = math.radians(fan * m + h.get('fan', 0) * m * (i - 1.5))
        x = x * h.get('spread', 1.0)
        c = math.radians(h.get('curl', 12) * (1 + .15 * i))
        d = np.array([math.sin(fan), math.cos(fan)])
        pts = [(x, .42)]; p = np.array([x, .42])
        for seg in (.45, .32, .23):
            p = p + d * ln * seg; pts.append(tuple(p))
            d = np.array([d[0] * math.cos(c) - d[1] * math.sin(c) * -m * h.get('curl_side', 0), d[1] * math.cos(c) + d[0] * math.sin(c) * m * h.get('curl_side', 0)])
            d = d * (1 - .0) ; d = d / np.linalg.norm(d)
        fing.append(dict(p=[P(*q) for q in pts], w=h.get('fw', .058) * L * (1.06 - .06 * i), layer='front', root=1.0, belly=.2,
                         taper=.45, tip=.6, dome=0.0, no_shine=True, root_k=.92, k=h.get('k', 1.05)))
    if h.get('thumb'):
        tx, ty, ta, tl = h['thumb']; d = np.array([math.sin(math.radians(ta)), math.cos(math.radians(ta))])
        q0 = np.array([tx, ty]); pts = [tuple(q0), tuple(q0 + d * tl * .55), tuple(q0 + d * tl)]
        fing.insert(0, dict(p=[P(*q) for q in pts], w=.075 * L, layer='front', root=1.0, belly=.25, taper=.5, tip=.6, dome=0.0,
                            no_shine=True, root_k=.9, k=h.get('k', 1.05)))
    return palm, fing


def _stamp(s, cl, mat, idn, dep, lines=True, thr=(.06, .16, .34, .66), gamma=1.2):
    cc = concept(s, dict(clumps=cl, seed=9, shine=[], gamma=gamma), frame=(0.0, 0.0, 1.0))
    out, st, shn = reduce(cc, thr)
    if lines: S, line = polish(s, out, st, shn, cc['order'], (mat,), cl, major_w=0.0, deep_n=0, pairs_all=True, line_step=0)
    else: S, line = st, np.zeros_like(out, bool)
    m = out >= 0; mt = s.mid[mat]
    s.M[m] = mt; s.S[m] = np.clip(S[m], 0 if lines else 1, s.mats[mt].cap); s.alpha |= m; s.keep[m] = True; s.id[m] = idn; s.dep[m] = dep
    if lines:   # one lit ridge per finger: 1 px off its spine toward the light
        for i, c in enumerate(cl):
            P = catmull(c['p'], 24)
            for k in range(2, len(P) - 3):
                d = P[k + 1] - P[k - 1]; n = np.array([-d[1], d[0]]); n /= (np.linalg.norm(n) + 1e-9)
                if n @ np.array([-.6, -.8]) < 0: n = -n
                x, y = int(P[k][0] + n[0] * .9), int(P[k][1] + n[1] * .9)
                if 0 <= x < CW and 0 <= y < CH and out[y, x] == i and s.S[y, x] >= 2: s.S[y, x] = s.mats[mt].cap
    return out


def hands2d(s):
    """drill 2, the hands drawn in 2D at the posed 3D wrists (concept at 3x, reduced, polished): the back of the hand, then four
    fingers fanning from the knuckles, each a tapered cylinder lit from the top left, a deep line where one finger lies beside the
    next, a light pixel on each knuckle"""
    for h in s.C['hands2d']:
        arm = h.get('arm', 'armL'); Wr = s.fig['sk'][arm][2]
        u, v = s.proj(Wr); h = dict(h, wrist=(u + h.get('dx', 0), v + h.get('dy', 0)))
        palm, fing = hand2d_clumps(h)
        D = kit.project(Wr, s.turn, s.shift)[2] - 30
        mat = h.get('mat', 'skin')
        thr = h.get('thr', (.04, .12, .3, .62))
        _stamp(s, palm, mat, kit.ID[arm], D, lines=False, thr=thr)
        out = _stamp(s, fing, mat, kit.ID[arm], D - 1, thr=thr)
        for i, c in enumerate(fing):
            x, y = int(c['p'][0][0]), int(c['p'][0][1])
            if 0 <= x < CW and 0 <= y < CH and out[y, x] == i and s.S[y, x] >= 3: s.S[y, x] = min(s.S[y, x] + 1, s.mats[s.mid[mat]].cap)


METHODS = []
