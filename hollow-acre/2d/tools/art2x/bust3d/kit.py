"""The bust kit: body types, poses, hands, garments, heads and hair, as signed distance parts (sdf.py) in cell px.

Every character is a parameter dict (chars.py) naming a body type, a pose, garments, a head and hair; figure(cid) returns the parts for
the Blender side (scene.py) and the marks for the finish (finish.py): the face landmarks, the arm skeletons, the fold anchors, the head
frame and the garment zones. A new character is a new dict plus its few hand touches.

The figure frame: x to the viewer's right (the figure's left hand side), y away from the viewer, z up from the cell's bottom edge. The
figure is turned `turn` degrees toward the viewer's left (toward the talk text), so its left side (x > 0) is the near side.
"""
import math
import numpy as np

CW, CH = 176, 224
LIGHTS = dict(key=(-0.45, -0.64, 0.62), lan=(0.92, -0.32, 0.12))   # the day key (STANDARD 5) and the night lantern (viewer's right, low)

# object indices (pass_index): the finish reads parts by these
ID = dict(torso=1, head=2, armR=3, armL=4, apron=7, kerch=8, rollR=9, rollL=10, beard=11, hairbase=12, collar=13, glasses=14,
          hairback=15, stache=16, lock0=40)


# ---------------------------------------------------------------- vectors and prims
def V(*a): return np.array(a, float)


def unit(v):
    v = np.asarray(v, float); return v / max(np.linalg.norm(v), 1e-9)


def rodr(v, k, a):
    """rotate v about the unit axis k by a radians"""
    v = np.asarray(v, float); k = unit(k)
    return v * math.cos(a) + np.cross(k, v) * math.sin(a) + k * (k @ v) * (1 - math.cos(a))


def frame(z, x_hint=(1, 0, 0)):
    """3x3 with columns (x, y, z), local z along the given axis"""
    z = unit(z); x = np.asarray(x_hint, float); x = unit(x - z * (x @ z))
    if np.linalg.norm(x) < 1e-6: x = unit(np.cross(z, (0, 1, 0)))
    y = np.cross(z, x)
    return np.stack([x, y, z], 1)


def Rz(deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def Rx(deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def Ry(deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def ell(c, r, rot=None, k=None, R=None):
    d = {'t': 'ell', 'c': list(map(float, c)), 'r': list(map(float, r))}
    if rot is not None: d['rot'] = list(rot)
    if R is not None: d['R'] = np.asarray(R).tolist()
    if k is not None: d['k'] = k
    return d


def cone(a, b, ra, rb, k=None):
    d = {'t': 'cone', 'a': list(map(float, a)), 'b': list(map(float, b)), 'ra': float(ra), 'rb': float(rb)}
    if k is not None: d['k'] = k
    return d


def box(c, h, R=None, rr=0.0, k=None, rot=None):
    d = {'t': 'box', 'c': list(map(float, c)), 'h': list(map(float, h)), 'rr': float(rr)}
    if R is not None: d['R'] = np.asarray(R).tolist()
    if rot is not None: d['rot'] = list(rot)
    if k is not None: d['k'] = k
    return d


def torus(c, Rr, r, R=None, rot=None, k=None):
    d = {'t': 'torus', 'c': list(map(float, c)), 'ring': float(Rr), 'r': float(r)}
    if R is not None: d['R'] = np.asarray(R).tolist()
    if rot is not None: d['rot'] = list(rot)
    if k is not None: d['k'] = k
    return d


def shell(of, off, th, reg, k=None):
    d = {'t': 'shell', 'of': of, 'off': float(off), 'th': float(th), 'reg': reg}
    if k is not None: d['k'] = k
    return d


def chain(pts, radii, k=1.5):
    """a tapered tube through points (round cones end to end, blended)"""
    return [cone(pts[i], pts[i + 1], radii[i], radii[i + 1], k=k) for i in range(len(pts) - 1)]


def M4(R=np.eye(3), t=(0, 0, 0), pivot=(0, 0, 0)):
    """4x4 rotating by R about pivot, then moving by t"""
    pv = np.asarray(pivot, float); M = np.eye(4); M[:3, :3] = R; M[:3, 3] = pv - R @ pv + np.asarray(t, float)
    return M


def seg_param(P, A, B):
    """param of points P (n,3) along segment AB (0 at A, 1 at B; unclamped) and the distance to the clamped segment"""
    A, B = np.asarray(A, float), np.asarray(B, float); ab = B - A
    t = ((P - A) @ ab) / max(ab @ ab, 1e-9)
    q = A + np.clip(t, 0, 1)[:, None] * ab
    return t, np.linalg.norm(P - q, axis=1)


def chain_param(P, pts):
    """param along a skeleton polyline: i + t on its nearest segment i"""
    best = np.full(len(P), 1e9); tt = np.zeros(len(P))
    for i in range(len(pts) - 1):
        t, d = seg_param(P, pts[i], pts[i + 1])
        m = d < best; best[m] = d[m]; tt[m] = i + np.clip(t[m], 0 if i else -1, 1 if i < len(pts) - 2 else 2)
    return tt


# ---------------------------------------------------------------- projection (the camera of scene.py)
def to_view(p, turn):
    """figure frame -> the turned frame (x right, y depth, z up)"""
    return Rz(-turn) @ np.asarray(p, float)


ZOOM = [1.0]   # the current figure's zoom about the top edge of the cell (set by figure())
DROP = [0.0]   # and how far it is moved down (units), so a big head keeps its hair inside the cell


def project(p, turn, shift, zoom=None):
    """figure-frame point -> (u, v) in cell px (continuous; the pixel is floor) and its depth. The figure is scaled by zoom about the
    top edge of the cell (so a bigger head pushes the hips down out of the frame, the reference busts' framing)"""
    Z = ZOOM[0] if zoom is None else zoom
    x, y, z = to_view(p, turn)
    return x * Z + shift + CW / 2, (CH - z + DROP[0]) * Z, y * Z


# ---------------------------------------------------------------- bodies (px; one head ~60 px for an adult, as the reference busts)
BODIES = {
    # a broad working man (Gideon): thick neck, a deep chest and a gut, big hands
    'broad': dict(
        neck=((0, 3, 150), (0, 1, 126), 15.5, 18.5), trap=((22, 7, 130), (25, 12, 9), 24),
        chest=((0, 4, 103), (51, 30, 33)), pec=((19, -15, 112), (21, 11, 12), -6),
        belly=((0, -3, 64), (48, 32, 36)), pelvis=((0, 4, 18), (47, 28, 30)),
        shoulder=((52, 5, 121), 18.0), arm_r=(15.5, 12.5, 12.0, 8.6), hand=1.15, k=10.0),
    # an adult woman at natural proportions (Caitlyn): a slender neck, narrow shoulders, a bust, a waist, hips and the tops of the thighs
    'woman': dict(
        neck=((0, -1, 156), (0, 1, 131), 8.2, 9.4), trap=((15, 5, 135), (17, 9, 6.5), 18),
        chest=((0, 3, 112), (30, 19, 23)), bust=((10.5, -14, 103.5), (11.6, 10.4, 11.2), 4.0),
        belly=((0, 1, 76), (24, 15, 22)), pelvis=((0, 3, 38), (33, 20, 25)),
        thigh=((14.5, 1, 26), (15, -1, -24), 14.5, 13.0),
        shoulder=((37, 4, 127), 9.6), arm_r=(8.0, 6.0, 6.4, 3.8), hand=1.05, k=7.0),
    # a boy of twelve (Everett): a short neck, narrow sloping shoulders, a soft middle; he stands lower in the frame
    'child': dict(
        neck=((0, 0, 146), (0, 1, 128), 8.4, 9.0), trap=((13, 5, 129), (15, 8, 5.5), 22),
        chest=((0, 3, 109), (27, 17, 20)), belly=((0, -1, 79), (27.5, 17.5, 21)), pelvis=((0, 2, 46), (27.5, 17.5, 20)),
        thigh=((12, 1, 36), (12.5, -1, -20), 12.0, 11.0),
        shoulder=((30, 4, 122), 8.4), arm_r=(7.2, 5.8, 5.8, 4.4), hand=.9, k=7.0),
}


def torso(B, extra=()):
    """the trunk: neck, trapezius, ribcage, chest, belly and pelvis, smoothly joined"""
    (n0, n1, r0, r1) = B['neck']
    it = [cone(n0, n1, r0, r1, k=6)]
    tc, tr, tz = B['trap']
    for s in (-1, 1):
        it.append(ell((s * tc[0], tc[1], tc[2]), tr, rot=(0, -s * tz, 0), k=12))
    c, r = B['chest']; it.append(ell(c, r, k=B['k']))
    sc, sr = B['shoulder']
    for s in (-1, 1): it.append(ell((s * (sc[0] - sr * .35), sc[1], sc[2] + sr * .25), (sr * 1.05, sr * .85, sr * .62), rot=(0, s * 18, 0), k=B['k']))
    if 'pec' in B:
        pc, pr, pz = B['pec']
        for s in (-1, 1): it.append(ell((s * pc[0], pc[1], pc[2]), pr, rot=(0, 0, s * pz), k=8))
    if 'bust' in B:
        bc, br, bk = B['bust']
        for s in (-1, 1): it.append(ell((s * bc[0], bc[1], bc[2]), br, rot=(-12, 0, s * 12), k=bk))
    c, r = B['belly']; it.append(ell(c, r, k=B['k'] * 1.6))
    c, r = B['pelvis']; it.append(ell(c, r, k=B['k'] * 1.6))
    if 'thigh' in B:
        a, b, ra, rb = B['thigh']
        for s in (-1, 1): it.append(cone((s * a[0], a[1], a[2]), (s * b[0], b[1], b[2]), ra, rb, k=B['k']))
    it.extend(extra)
    return {'name': 'torso', 'idx': ID['torso'], 'items': it, 'k': B['k'], 'h': .8}


# ---------------------------------------------------------------- hands
# ---------------------------------------------------------------- cloth folds as geometry (Blender shades them; the finish lines their creases)
from kit_hands import hand, arm   # noqa: E402,F401
from kit_folds import elbow_ridges, drape_ridge, surface_y   # noqa: E402,F401
from kit_hair import skull_pt, lock, curtain, hair_cap, beard_parts, stache_part, buzz_part   # noqa: E402,F401


# ---------------------------------------------------------------- poses
def pose_fold(B, P):
    """arms folded: the right forearm on top, its hand tucked under the left upper arm; the left forearm under it, its fingers over the
    right biceps. Returns the arm parts and the skeletons."""
    sc, sr = B['shoulder']; hs = P.get('hand_s', B['hand']); r = B['arm_r']
    SR = V(-sc[0], sc[1], sc[2]); SL = V(sc[0], sc[1], sc[2])
    o = P.get('fold', {})
    ER = SR + V(*o.get('eR', (-5, -24, -64))); EL = SL + V(*o.get('eL', (5, -22, -66)))
    WR = V(*o.get('wR', (8, -50, 78))); WL = V(*o.get('wL', (-6, -44, 66)))
    # right hand: palm down on the far side of the left upper arm, fingers tucked behind it
    fR = unit(V(*o.get('fR', (1, .55, .15)))); nR = unit(V(*o.get('nR', (0, -.45, 1))))
    hR, HR = hand(WR, fR, nR, -1, hs, curl=o.get('curlR', (.35, .55, .35)), spread=.08, thumb=(.2, .25, .2), tdir=fR * .7 + V(0, 0, 1) * .4)
    # left hand: comes under the right forearm and wraps the right biceps from the front, fingers curled round its outside
    fL = unit(V(*o.get('fL', (-1, .05, .55)))); nL = unit(V(*o.get('nL', (-.2, -1, .1))))
    hL, HL = hand(WL, fL, nL, 1, hs, curl=o.get('curlL', (.5, .75, .45)), spread=.1, thumb=(.4, .35, .2))
    dR = (SR + V(-4, 0, 3) * (sr / 18), sr); dL = (SL + V(4, 0, 3) * (sr / 18), sr)
    fx = P.get('sleeve_folds', True)
    rr = P.get('fold_rr', 1.0)
    exR = (elbow_ridges(SR, ER, WR, r, seed=1, rr=2.6 * rr) + drape_ridge(SR, ER, r, 200, rr=2.2 * rr) + drape_ridge(SR, ER, r, 120, .3, .8, rr=2.2 * rr)) if fx else []
    exL = (elbow_ridges(SL, EL, WL, r, seed=2, rr=2.6 * rr) + drape_ridge(SL, EL, r, 20, rr=2.2 * rr) + drape_ridge(SL, EL, r, 90, .25, .7, rr=2.2 * rr)) if fx else []
    aR = arm('armR', SR, ER, WR, r, hR, deltoid=dR, extra=exR); aL = arm('armL', SL, EL, WL, r, hL, deltoid=dL, extra=exL)
    return [aR, aL], dict(armR=[SR, ER, WR, HR['tips'][1]], armL=[SL, EL, WL, HL['tips'][1]], handR=HR, handL=HL)


def pose_hip(B, P):
    """the near hand (the figure's left) on the hip, elbow out; the far arm relaxed with a bend"""
    sc, sr = B['shoulder']; hs = P.get('hand_s', B['hand']); r = B['arm_r']
    SR = V(-sc[0], sc[1], sc[2]); SL = V(sc[0], sc[1], sc[2])
    o = P.get('hip', {})
    EL = SL + V(*o.get('eL', (22, 12, -50))); WL = V(*o.get('wL', (33, 0, 46)))
    ER = SR + V(*o.get('eR', (-6, 4, -54))); WR = ER + V(*o.get('wR', (6, -14, -44)))
    hL, HL = hand(WL, V(*o.get('fL', (-.2, -.6, -.78))), V(*o.get('nL', (1, .1, -.15))), 1, hs, curl=o.get('curlL', (.25, .3, .2)),
                  spread=.1, thumb=(.5, .2, .1), tdir=V(*o.get('tL', (0, .9, .4))))
    hR, HR = hand(WR, V(*o.get('fR', (.12, -.2, -1))), V(*o.get('nR', (-1, -.15, 0))), -1, hs, curl=o.get('curlR', (.35, .45, .3)),
                  spread=.08, thumb=(.3, .3, .2))
    dR = (SR + V(-2, 0, 2), sr); dL = (SL + V(2, 0, 2), sr)
    fx = P.get('sleeve_folds', False)
    aR = arm('armR', SR, ER, WR, r, hR, deltoid=dR); aL = arm('armL', SL, EL, WL, r, hL, deltoid=dL)
    return [aR, aL], dict(armR=[SR, ER, WR, HR['tips'][1]], armL=[SL, EL, WL, HL['tips'][1]], handR=HR, handL=HL)


POSES = {'fold': pose_fold, 'hip': pose_hip}


# ---------------------------------------------------------------- heads (the head frame: pivot at the neck top)
HEADS = {
    'gideon': dict(crown=210, chin=150, cran=((0, 4, 185), (22.5, 24, 24)), jaw=((0, -5, 166), (19, 19, 17.5)), occ=((0, 11, 181), (19, 15, 19)),
                   jaw_box=((0, -6, 160), (16.5, 13, 9), 6),
                   cheek=((13, -12, 173), 7.5), chin_b=((0, -14, 154), (9, 7, 7)), nose=((0, -21, 181), (0, -27.5, 171.5), 3.0, 4.2),
                   brow=((0, -19.5, 186.5), (16, 5, 4)), ear=((20.8, 3, 176), (2.6, 5.5, 7.5)),
                   eyes=((-9.5, -21.5, 179.5), (9.5, -21.5, 179.5)), mouth=(0, -24, 162.5), pivot=(0, 2, 150)),
    # Caitlyn: a round soft face (kept as wide as installed), a small upturned nose
    'mae': dict(crown=208, chin=158, cran=((0, 4, 186.5), (21.6, 22.5, 21.5)), occ=((0, 10, 183), (18.5, 16, 17.5)), jaw=((0, -4, 172.5), (19.6, 16.8, 13.0)),
                cheek=((13, -11, 172), 9.6), chin_b=((0, -11.5, 162), (8.8, 6.4, 5.4)), nose=((0, -19.6, 178.5), (0, -23.4, 172.4), 2.2, 3.0),
                brow=((0, -17.2, 184.5), (13, 3.4, 2.6)), ear=((20.0, 2.5, 176), (2.4, 5.0, 7.0)),
                eyes=((-8.6, -19.8, 177.5), (8.6, -19.8, 177.5)), mouth=(0, -21.6, 166.0), pivot=(0, 1, 154)),
    # Everett: a round child's face, soft jaw, ears that stand out a little
    'pip': dict(crown=191, chin=141, cran=((0, 2, 169.5), (21.4, 21.6, 21.0)), occ=((0, 8, 167), (18.5, 15.5, 17)), jaw=((0, -6, 156), (16.6, 15.0, 13.6)),
                cheek=((11.5, -11.5, 156), 8.4), chin_b=((0, -11, 146), (8.4, 6.2, 5.4)), nose=((0, -18.4, 162.5), (0, -21.6, 156.6), 2.0, 2.8),
                brow=((0, -16.6, 167), (12, 3.2, 2.4)), ear=((19.4, 2.5, 158), (2.4, 5.0, 6.6)),
                eyes=((-8.6, -19.0, 160.5), (8.6, -19.0, 160.5)), mouth=(0, -19.8, 149.5), pivot=(0, 1, 140), ear_out=6),
}


def head_part(Hd):
    it = [ell(*Hd['cran'], k=8), ell(*Hd['jaw'], k=9)]
    if 'occ' in Hd: it.append(ell(*Hd['occ'], k=8))
    if 'jaw_box' in Hd: c, h, rr = Hd['jaw_box']; it.append(box(c, h, rr=rr, k=6))
    c, r = Hd['cheek']
    for s in (-1, 1): it.append(ell((s * c[0], c[1], c[2]), (r, r * .8, r * .9), k=6))
    it.append(ell(*Hd['chin_b'], k=6))
    a, b, ra, rb = Hd['nose']; it.append(cone(a, b, ra, rb, k=3)); it.append(ell(b, (rb * .9, rb * .8, rb * .75), k=2))
    it.append(ell(*Hd['brow'], k=5))
    c, r = Hd['ear']; eo = Hd.get('ear_out', 12)
    for s in (-1, 1): it.append(ell((s * c[0], c[1], c[2]), r, rot=(0, 0, -s * eo), k=2.5))
    return {'name': 'head', 'idx': ID['head'], 'items': it, 'k': 6.0, 'h': .6}


# ---------------------------------------------------------------- garments in 3D (the painted ones are zones in the finish)
def apron(top=118, bib=(21, 24), waist=(46, 70), hem=(50, -6), strap=(13, 147), folds=((-30, 58, -8, -4), (-8, 48, -2, 3), (22, 56, 6, 5), (38, 28, 3, 8)),
          model=None):
    """a leather smith's apron: a bib on the chest, flaring to the waist, straps up round the neck; a shell over the trunk's front"""
    bx, bw = bib; wx, wz = waist; hx, hz = hem; sx, sz = strap
    poly = [(-hx, hz), (hx, hz), (wx, wz), (bw, top - 4), (bw - 2, top), (sx + 4, sz - 6), (sx + 1, sz), (sx - 4, sz),
            (bx - 5, top + 2), (-(bx - 5), top + 2), (-(sx - 4), sz), (-(sx + 1), sz), (-(sx + 4), sz - 6), (-(bw - 2), top), (-bw, top - 4), (-wx, wz)]
    it = [shell('torso', .6, 2.6, {'poly': poly, 'y': (-80, 4)})]
    if model is not None:
        tp = model.parts['torso']
        for (x0, z0, dx, sd) in folds:
            pts = []; rad = []
            for j, t in enumerate(np.linspace(0, 1, 5)):
                x = x0 + dx * t; z = z0 + (hem[1] - 2 - z0) * t
                y = surface_y(model, tp, x, z)
                if y is None: continue
                pts.append((x, y - 3.0, z)); rad.append(.8 + 1.9 * min(1, t * 2.2))
            if len(pts) > 2: it += chain(pts, rad, k=2.2)
    return {'name': 'apron', 'idx': ID['apron'], 'items': it, 'h': .6, 'sm': 2}


def kerchief(neck_c=(0, 0, 137), R=18.5, r=4.6, tilt=16, knot=(6, -19, 132), flap=((-17, 136), (19, 136), (3, 113))):
    """a wide knotted neckerchief: a roll round the neck, a knot at the front and a triangle hanging on the chest"""
    it = [torus(neck_c, R, r, rot=(tilt, 0, 0), k=2), ell(knot, (6.4, 5.2, 5.6), k=2.5),
          ell((knot[0] + 4, knot[1] - 1, knot[2] - 6), (3.5, 3, 5), rot=(0, -25, 0), k=2),
          shell('torso', 3.0, 2.4, {'poly': [flap[0], flap[1], flap[2]], 'y': (-80, -2)}, k=2)]
    return {'name': 'kerch', 'idx': ID['kerch'], 'items': it, 'k': 2.0, 'h': .55}


def sleeve_roll(name, E, Wr, at=.16, r=13.5, tube=3.4):
    """a sleeve rolled to just below the elbow: a ring round the forearm"""
    E, Wr = np.asarray(E, float), np.asarray(Wr, float)
    c = E + (Wr - E) * at
    return {'name': name, 'idx': ID[name], 'items': [torus(c, r, tube, R=frame(Wr - E), k=1),
            torus(c + unit(Wr - E) * tube * 1.3, r - .6, tube * .8, R=frame(Wr - E), k=1)], 'h': .5}


# ---------------------------------------------------------------- facial hair and short hair
# ---------------------------------------------------------------- hair: a cap and tapered locks (each lock its own part, so the finish
# can line the gaps between locks); the skull is the head's cranium ellipsoid
def collar(neck_z=(129, 137), flap=12, th=1.6):
    """a polo collar: a band round the neck base and two flaps lying on the chest"""
    z0, z1 = neck_z
    band = shell('torso', .2, th, {'poly': [(-30, z0), (30, z0), (30, z1), (-30, z1)], 'y': (-60, 40)})
    fl = [shell('torso', .3, th * .8, {'poly': [(s * 1.5, z0 + 2), (s * flap, z0 + 2.5), (s * (flap - 3), z0 - 7), (s * 3.5, z0 - 4)], 'y': (-60, -3)}, k=.8)
          for s in (-1, 1)]
    return {'name': 'collar', 'idx': ID['collar'], 'items': [band] + fl, 'k': 1.0, 'h': .5, 'sm': 1}


# ---------------------------------------------------------------- the figure
def figure(cid):
    import chars
    C = chars.CHARS[cid]
    B = BODIES[C['body']]
    B = dict(B)
    if C.get('head_fwd'):
        (n0, n1, r0, r1) = B['neck']; B['neck'] = ((n0[0], n0[1] - C['head_fwd'], n0[2]), n1, r0, r1)
    parts = [torso(B)]
    arms, sk = POSES[C['pose']](B, C)
    parts += arms
    Hd = HEADS[C['head']]
    hp = head_part(Hd)
    M = M4(Rz(-C.get('head_turn', 0)) @ Rx(C.get('head_tilt', 0)) * C.get('head_scale', 1.0), t=(0, -C.get('head_fwd', 0), 0),
           pivot=Hd['pivot'])
    hp['M'] = M.tolist()
    parts.append(hp)
    for g in C.get('garments3d', []):
        kind = g['kind']; a = {k: v for k, v in g.items() if k != 'kind'}
        if kind == 'apron':
            import sdf
            parts.append(apron(model=sdf.Model(parts), **a))
        elif kind == 'kerchief': parts.append(kerchief(**a))
        elif kind == 'rolls':
            parts.append(sleeve_roll('rollR', sk['armR'][1], sk['armR'][2], **a))
            parts.append(sleeve_roll('rollL', sk['armL'][1], sk['armL'][2], **a))
    if C.get('beard'):
        bp = beard_parts(Hd, B); bp['M'] = M.tolist(); parts.append(bp)
        sp = stache_part(Hd); sp['M'] = M.tolist(); parts.append(sp)
    if C.get('hair') == 'buzz':
        hb = buzz_part(Hd); hb['M'] = M.tolist(); parts.append(hb)
    if C.get('collar'):
        parts.append(collar(**C['collar']))
    hair = C.get('hair_fn')
    if callable(hair):
        cap, locks = hair(Hd)
        if C.get('hair_merge', True):   # one blended mass: grooves between the locks, tapered tips at its edge (no lines between every lock)
            ps = [cap, {'name': 'hairback', 'idx': ID['hairback'], 'items': [x for it in locks for x in it], 'k': C.get('hair_k', 2.4),
                        'h': .5, 'sm': 1}]
        else:
            ps = [cap] + [{'name': 'lock%d' % i, 'idx': ID['lock0'] + i, 'items': it, 'k': 1.2, 'h': .5, 'sm': 1} for i, it in enumerate(locks)]
        for p in ps:
            if p is None: continue
            p['M'] = M.tolist(); parts.append(p)
    hl = C.get('hair_locks')
    ZOOM[0] = C.get('zoom', 1.0); DROP[0] = C.get('drop', 0.0)
    lock_paths = []
    if callable(hair):
        lock_paths = [[it[0]['a']] + [x['b'] for x in it] for it in locks]
        lock_r = [[it[0]['ra']] + [x['rb'] for x in it] for it in locks]
    else:
        lock_r = []
    return dict(parts=parts, locks=lock_paths, lock_r=lock_r, zoom=C.get('zoom', 1.0), drop=C.get('drop', 0.0), turn=C['turn'], shift=C.get('shift', 0), lights=LIGHTS, sk=sk, head=Hd, headM=M, arm_r=B['arm_r'])
