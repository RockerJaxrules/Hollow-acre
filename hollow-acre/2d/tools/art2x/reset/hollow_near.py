"""The Hollow, seen from near to: one head, one neck, one coat for every close-up (decision 203), at any size.
Everything is measured on his own sheet (spr/v3/creatures/hollow.png, 96 by 176 a frame, the one that looks at you) and given in ITS pixels; k says how many
picture pixels one of those is. The colours are the sheet's. closeup.py lays the pieces into pictures.
  head(k, yaw, ...)   the pumpkin, a real round thing, so it can come round; it sits on its stick, and the stick is straight
  body(k, ph, ...)    the closed coat with its small toothed collar, the sleeves, the bone hands, the two stick legs
A piece is (picture, x, y): where the sheet's point (0, 0) lies in it. Nothing here is traced from anywhere but our own sheet."""
import numpy as np
from PIL import Image, ImageDraw
hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
ramp = lambda s: np.array([hx(q) for q in s.split()], np.uint8)
OUT = hx('2e1a01')
PUM = ramp('2c1010 451a16 591f19 6d2f1b 7c391f 8c4823 9d5829 ae6934 c07a40')
STEM = ramp('1f2a14 3c4a26 557034 6e8238 86994a')
STICK = ramp('3b2320 4c2e24 63402c 7a543b 93694a')
COAT = ramp('191420 211b2a 2b2535 383245 454054 54506a 8277b0')
WINE = ramp('1f0a17 2c0f20 451626')
BONE = ramp('5b5467 746d7a 8d868c a79e9e c0b7af d6cec4')
GLOW = ramp('a8480f dd6f1e ffb83e ffd877 fff0b4')
HOLE = hx('14060a')
HC = (46., 33.5)          # the middle of the head on the sheet; the neck runs down from it to the collar at 72
R0 = 19.                  # half its width
PROF = [(0, .40), (.10, .44), (.24, .64), (.42, .785), (.60, .775), (.79, .62), (.93, .41), (1.0, .18), (1.01, -.04), (.985, -.2), (.885, -.38), (.76, -.53), (.61, -.68), (.45, -.765), (.2, -.77), (0, -.75)]
CREASE = [-180, -147, -116, -83, -49, -15, 15, 49, 83, 116, 147, 180]
# the cuts, as they lie on the sheet's own face, in its pixels from the middle of the head (y down)
EYES = [[(-8.2, -2.6), (-1.0, 6.4), (-1.2, 8.9), (-3.2, 8.4), (-6, 6.9), (-12.4, 5.6), (-12.6, 4.0), (-10.4, 2.2)],
        [(6.9, -4.2), (9.0, 1.4), (12.8, 3.9), (12.2, 5.5), (8.2, 6.6), (5.6, 8.2), (2.2, 8.3), (2.0, 6.4), (3.9, 2.0)]]
GRIN = [(-14.0, 8.2), (-11.2, 10.9), (-9.6, 12.4), (-8.0, 9.6), (-5.4, 9.9), (-4.2, 12.8), (-2.8, 13.0), (-1.5, 10.7), (.9, 11.1), (2.6, 10.6), (4.9, 11.0), (6.2, 9.8), (7.1, 12.0), (8.5, 11.2), (9.2, 8.3), (10.8, 8.8), (12.2, 6.4), (15.2, 5.9),
        (13.2, 9.3), (11.0, 11.4), (8.6, 13.0), (6.9, 13.9), (5.2, 13.0), (4.0, 14.2), (.8, 14.5), (-1.2, 13.9), (-2.6, 14.5), (-6.0, 14.4), (-7.4, 13.3), (-8.8, 14.1), (-11.2, 12.0)]
FS = 12                   # the mask of the cuts: so many points to one pixel of the sheet
def _mask(Q):
    im = Image.new('L', (44 * FS, 40 * FS)); ImageDraw.Draw(im).polygon([((a + 22) * FS, (b + 20) * FS) for a, b in Q], fill=255); return np.asarray(im) > 0
CUTS = np.logical_or.reduce([_mask(q) for q in EYES + [GRIN]])
from math import radians, sin, cos
def _cut(x, y):
    i, j = ((y + 20) * FS).astype(int), ((x + 22) * FS).astype(int); ok = (i >= 0) & (j >= 0) & (i < 40 * FS) & (j < 44 * FS); return ok & CUTS[np.clip(i, 0, 40 * FS - 1), np.clip(j, 0, 44 * FS - 1)]
def _spline(P, n):
    P = np.array(P, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); t = np.linspace(0, len(P) - 3 - 1e-6, n); i = t.astype(int); f = (t - i)[:, None]; a, b, c, d = P[i], P[i + 1], P[i + 2], P[i + 3]
    return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3)
def _surface(q=1):
    nl, np_ = 1440 * q, 620 * q; S = _spline(PROF, np_); th = np.linspace(-np.pi, np.pi, nl, endpoint=False); T, I = np.meshgrid(th, np.arange(np_)); r, z = S[I, 0], S[I, 1]; r = np.maximum(r, 0)
    b = np.sin(np.pi * (np.interp(np.degrees(T), CREASE, np.arange(12.)) % 1)) ** .68; d = np.interp(np.arange(np_) / np_, [0, .18, .4, .6, .85, 1], [.02, .21, .18, .13, .08, .01]); r = r * (1 - d[I] * (1 - b)); z = z - np.where(z > .2, .07 * (1 - b) * np.clip(r * 1.6, 0, 1) * np.clip((z - .2) * 3, 0, 1), 0)
    z = z * .965; X, Y, Z = r * np.sin(T), -z, r * np.cos(T); P = np.stack([X, Y, Z], -1); du = np.roll(P, -1, 1) - np.roll(P, 1, 1); dv = np.gradient(P, axis=0); N = np.cross(du, dv); N /= np.maximum(1e-9, np.linalg.norm(N, axis=-1, keepdims=True)); N *= np.sign((N * (P - [0, .05, 0])).sum(-1, keepdims=True))
    return P.reshape(-1, 3), N.reshape(-1, 3), b.reshape(-1), T.reshape(-1)
_S = {}
def rot(yaw, pitch, roll):
    a, b, c = map(radians, (yaw, pitch, roll)); Ry = np.array([[cos(a), 0, sin(a)], [0, 1, 0], [-sin(a), 0, cos(a)]]); Rx = np.array([[1, 0, 0], [0, cos(b), sin(b)], [0, -sin(b), cos(b)]]); Rz = np.array([[cos(c), -sin(c), 0], [sin(c), cos(c), 0], [0, 0, 1]]); return Rz @ Rx @ Ry
L1 = np.array([-.56, -.62, .55]); L1 /= np.linalg.norm(L1)
def _splat(w, h, x, y, z, *att):
    """the nearest point of a cloud for every pixel"""
    i, j = np.floor(y).astype(int), np.floor(x).astype(int); ok = (i >= 0) & (j >= 0) & (i < h) & (j < w); ix = (i * w + j)[ok]; o = np.lexsort((z[ok], ix)); ix = ix[o]; last = np.r_[ix[1:] != ix[:-1], True]; f = np.full(w * h, -1); f[ix[last]] = np.nonzero(ok)[0][o][last]; return f.reshape(h, w)
def put(im, m, c): im[m] = np.r_[np.asarray(c, np.uint8), 255].astype(np.uint8)
def line(im, n=1, c=OUT):
    """the dark line round a piece"""
    for _ in range(n):
        m = im[..., 3] > 0; o = np.zeros_like(m)
        o[1:] |= m[:-1]; o[:-1] |= m[1:]; o[:, 1:] |= m[:, :-1]; o[:, :-1] |= m[:, 1:]; put(im, o & ~m, c)
    return im
def tube(im, a, b, r0, r1, R, lx=-.75, ly=-.35, lo=0, grain=None):
    """a round stick from a to b: light on the left, dark on the right"""
    h, w = im.shape[:2]; (x0, y0), (x1, y1) = a, b; dx, dy = x1 - x0, y1 - y0; L2 = max(1e-6, dx * dx + dy * dy); R_ = max(r0, r1) + 2; X0, X1, Y0, Y1 = max(0, int(min(x0, x1) - R_)), min(w, int(max(x0, x1) + R_) + 1), max(0, int(min(y0, y1) - R_)), min(h, int(max(y0, y1) + R_) + 1)
    if X1 <= X0 or Y1 <= Y0: return
    y, x = np.mgrid[Y0:Y1, X0:X1] + .5; t = np.clip(((x - x0) * dx + (y - y0) * dy) / L2, 0, 1); r = r0 + (r1 - r0) * t; ox, oy = x - x0 - dx * t, y - y0 - dy * t; d = np.hypot(ox, oy); m = d <= r; s = (ox * lx + oy * ly) / np.maximum(.5, r); v = (s + .82) / 1.5 * (len(R) - lo)
    if grain: v = v + grain(t, s)
    im[Y0:Y1, X0:X1][m] = np.concatenate([R[np.clip(np.floor(v[m]).astype(int) + lo, 0, len(R) - 1)], np.full((int(m.sum()), 1), 255, np.uint8)], 1)
def shade(v, R): return R[np.clip(np.floor(v).astype(int), 0, len(R) - 1)]
# the nicks in its skin: (round it in degrees, height, length)
NICK = [(-24, .50, 9), (-31, .22, 7), (38, .55, 6), (57, .36, 8), (-62, .05, 5), (-96, .3, 7), (118, .1, 8), (150, .42, 7), (-140, .2, 9), (172, -.15, 6), (80, -.1, 5)]
def head(k, yaw=0, pitch=7, roll=0, lit=0, lean=0, neck=1, twist=0, w=None, h=None, light=L1, dim=0, pad=2):
    """yaw 180: its back; 0: it looks at you. lit 0 the cuts are dark, 1 to 3 the candle. lean: degrees the stick leans, head and all, about the collar; twist: degrees the stick has turned"""
    q_ = 1 if k <= 5.5 else 2 if k <= 11 else 3
    if q_ not in _S: _S[q_] = _surface(q_)
    P, N, B, T = _S[q_]; M = rot(yaw, pitch, roll + lean); W_ = w or int(np.ceil(52 * k)) // 2 * 2; H_ = h or int(np.ceil((74 if neck else 50) * k)); im = np.zeros((H_, W_, 4), np.uint8)
    ox, oy = W_ / 2 - HC[0] * k, 2 * k - 9 * k; base = np.array([(HC[0] + 1) * k + ox, 72.5 * k + oy]); a = radians(lean); hc = base + np.array([sin(a), -cos(a)]) * (72.5 - HC[1]) * k; hc[0] -= 1 * k * cos(a)      # the head stands on the stick's upper end
    if neck:
        g = lambda t, s: np.where(np.sin((s * 2.6 + radians(twist) * 1.6) * 3 + np.sin(t * 9) * .5) > .82, -1.1, 0) * (k > 1.6)
        top = hc + np.array([1 * k * cos(a), 1 * k * sin(a)]) + np.array([-sin(a), cos(a)]) * 11 * k; tube(im, top, base + np.array([-sin(a), cos(a)]) * 4 * k, 2.15 * k, 2.25 * k, STICK, grain=g); n_ = line(im, 1 + (k > 3.4))
        if k > 1.6:
            for q, u in ((-70, .30), (35, .62), (130, .46), (-150, .8), (205, .18)):                                     # the knots: they go round with it
                p = radians(q + twist)
                if cos(p) > .1: c = base + (top - base) * u; X = c[0] + sin(p) * 1.7 * k; yy, xx = np.mgrid[0:H_, 0:W_] + .5; e = np.hypot((xx - X) / max(.5, .62 * k * cos(p)), (yy - c[1]) / (1.0 * k)); put(im, (e < 1) & (im[..., 3] > 0), STICK[0]); put(im, (e < .45) & (im[..., 3] > 0), STICK[2])
    Q = P @ M.T; D = N @ M.T; x, y = Q[:, 0] * R0 * k + hc[0], Q[:, 1] * R0 * k + hc[1]; vis = D[:, 2] > -.15; idx = np.nonzero(vis)[0]; f = _splat(W_, H_, x[vis], y[vis], Q[vis, 2]); m = f >= 0
    # (a pinhole between the points takes its neighbour's)
    for _ in range(2):
        for sh, ax in ((1, 0), (-1, 0), (1, 1), (-1, 1)): g_ = np.roll(f, sh, ax); g2 = np.roll(f, -sh, ax); u = (f < 0) & (g_ >= 0) & (g2 >= 0); f[u] = g_[u]
    m = f >= 0; q = idx[np.maximum(f, 0)]; n = D[q]; p = P[q]; b = B[q]; th = np.degrees(T[q]); up = -p[..., 1]
    v = 1.35 + 6.2 * np.clip((n * light).sum(-1), -.2, 1) - 1.3 * np.clip(.34 - b, 0, 1) * 2.4 - 1.1 * np.clip(-up - .35, 0, 1) * 2 - dim
    hz = np.hypot(p[..., 0], p[..., 2]); v -= np.clip(.34 - hz, 0, 1) * 9 * (up > .3)                                    # the dark round the stem
    v += .5 * np.sin(radians(1) * th * 5 + up * 7) * np.sin(up * 5 + 1) * (k > 1.6)                                                            # the skin is not one colour
    col = np.zeros((H_, W_, 4), np.uint8); col[..., :3] = shade(v, PUM); col[..., 3] = 255
    crease = (b < (.2 if k > 3 else .28)) & (up < .74) & (up > -.72); col[crease] = np.r_[PUM[1] if k > 3 else PUM[1], 255]; im[m] = col[m]
    for a_, u_, l_ in NICK:
        e = np.abs(((th - a_ + 180) % 360) - 180) * 1.0 / l_ * 1.7; put(im, m & (e < 1) & (np.abs(up - u_ - .012 * np.cos(e * 1.5)) < (.016 if k > 3 else .03)), PUM[2])
    fx, fy = p[..., 0] * R0, p[..., 1] * R0; fr = m & (p[..., 2] > .05); ho = fr & _cut(fx, fy)
    # how deep the cut goes: the ray runs on through the thickness of the shell; where it meets its side one sees the flesh
    d = (M.T @ np.array([0, 0, -1.])) * 2.1; wall = ho & ~_cut(fx * (1.05 if k > 3 else 1) + d[0], fy * (1.05 if k > 3 else 1) + d[1] + .3)
    if ho.any():
        er = ho.copy(); rr = max(1, int(round(.38 * k)))
        for _ in range(rr): er &= np.roll(er, 1, 0) & np.roll(er, -1, 0) & np.roll(er, 1, 1) & np.roll(er, -1, 1)
        if lit:
            g = np.where(wall, 1, np.where(er, 4, 2)).astype(int); er2 = er.copy()
            for _ in range(max(1, rr // 2)): er2 &= np.roll(er2, 1, 0) & np.roll(er2, -1, 0) & np.roll(er2, 1, 1) & np.roll(er2, -1, 1)
            if k > 1.6: g[er & ~er2] = 3
            low = fy > 9; far = np.hypot(fx - .6, (fy - 9) * 1.1) if k > 3 else 9 * low * (np.abs(fx - 1) > 6); g = np.clip(g - (3 - lit) - ((far > 8.6) & (g > 1)).astype(int) - ((far > 11.6) & (g > 1)).astype(int), 0, 4); k > 3 and np.putmask(g, wall & (np.roll(ho, 2, 0) == 0), 0); im[ho] = np.concatenate([GLOW[g[ho]], np.full((int(ho.sum()), 1), 255, np.uint8)], 1)
            near = ho.copy()                                                                                             # its light on the edge of the cuts
            for _ in range(max(1, int(round(.8 * k)))): near |= np.roll(near, 1, 0) | np.roll(near, -1, 0) | np.roll(near, 1, 1) | np.roll(near, -1, 1)
            e = near & ~ho & m & ~crease; c2 = shade(v + .8 * lit, PUM); im[e, :3] = c2[e]
        else:
            put(im, ho, HOLE); put(im, wall, PUM[2]); put(im, wall & ~np.roll(wall, 1, 0) & (k > 3), PUM[4])
        ed = ho & ~np.roll(ho, 1, 0) | (~ho & np.roll(ho, -1, 1) & m) | (~ho & np.roll(ho, -1, 0) & m); put(im, ed & ~ho, PUM[1])                          # the sheet's dark line along the upper left of a cut
    # the stem: a thick bent stick of green, five-sided, its end cut off light
    st = np.linspace(0, 1, max(90, int(k * 22))); ang = np.linspace(-np.pi, np.pi, max(120, int(k * 42))); S_, A_ = np.meshgrid(st, ang); cx_ = .02 + .20 * S_ ** 1.5; cy_ = -(.40 + .62 * S_); rr_ = (.215 - .07 * np.minimum(1, S_ * 1.5) + .16 * np.clip(.2 - S_, 0, 1) * 5 * .5) * (1 + .09 * np.cos(5 * A_)); SP = np.stack([cx_ + rr_ * np.sin(A_), cy_ + rr_ * np.sin(A_) * .18, rr_ * np.cos(A_)], -1).reshape(-1, 3); SN = np.stack([np.sin(A_), 0 * A_, np.cos(A_)], -1).reshape(-1, 3)
    dr, da = np.meshgrid(np.linspace(0, 1, max(30, int(k * 6))), ang); CP = np.stack([.22 + .145 * dr * np.sin(da), -1.02 + .026 * dr * np.sin(da), .145 * dr * np.cos(da)], -1).reshape(-1, 3); AP = np.vstack([SP, CP]); AN = np.vstack([SN, np.tile([0, -1., 0], (len(CP), 1))]); kind = np.r_[np.zeros(len(SP)), np.ones(len(CP))]; sa = np.r_[A_.reshape(-1), np.zeros(len(CP))]
    Q2 = AP @ M.T; D2 = AN @ M.T; f2 = _splat(W_, H_, Q2[:, 0] * R0 * k + hc[0], Q2[:, 1] * R0 * k + hc[1], Q2[:, 2])
    for sh, ax in ((1, 0), (1, 1)): g_ = np.roll(f2, sh, ax); g2 = np.roll(f2, -sh, ax); u = (f2 < 0) & (g_ >= 0) & (g2 >= 0); f2[u] = g_[u]
    dep = np.where(m, Q[q][..., 2], -9); s2 = f2 >= 0; q2 = np.maximum(f2, 0); s2 &= (Q2[q2, 2] > dep - .02)
    si = np.zeros_like(im); vs = 1.9 + 2.9 * (D2[q2] * np.array([-.85, -.2, .4])).sum(-1) - (np.abs(np.cos(2.5 * sa[q2])) < .22) * (k > 1.6); si[s2] = np.concatenate([shade(np.where(kind[q2] > 0, 4.4, vs), STEM)[s2], np.full((int(s2.sum()), 1), 255, np.uint8)], 1)
    out = (im[..., 3] > 0); hi = np.zeros_like(im); hi[m] = im[m]; line(hi, 1 + (k > 3.4)); im = np.where((hi[..., 3:] > 0), hi, im); ln = line(si.copy(), 1); im = np.where(ln[..., 3:] > 0, ln, im)
    return im, ox, oy, (hc, m, ho)
# ================= the coat
def edge(P, y): P = np.array(P, float); return np.interp(y, P[:, 1], P[:, 0])
LE = [(41.3, 70), (41.2, 77), (40.0, 86), (38.2, 95), (36.2, 104), (34.6, 113), (33.2, 122), (32.2, 130), (31.6, 150)]
RE = [(54.9, 70), (55.2, 77), (56.4, 86), (58.4, 95), (60.6, 104), (62.4, 113), (64.0, 122), (65.4, 130), (66.4, 150)]
HEM = [(31, 138), (32.2, 145.5), (34.4, 145), (36.2, 139), (37.6, 134.5), (40.6, 133.5), (41.2, 139), (42.3, 143), (43.6, 139.4), (45.2, 141.5), (46.8, 138.5), (48.4, 136.2), (50.2, 139), (51.2, 143), (52.6, 142), (54.2, 136), (57.4, 133.6), (58.6, 137), (59.6, 142), (61.2, 139.5), (62.8, 148), (64.6, 146), (66.4, 138)]
def body(k, ph=0, w=None, h=None, parts='lchab', fing=0, sway=1., box=(16, 60, 84, 172), curl=0, even=0):
    """ph: 0 to 1, once round: the air in the coat. parts: l legs, c coat, h hands, a arms, b the back of the collar (a piece of its own: it goes behind the neck)"""
    x0, y0, x1, y1 = box; W_, H_ = int(np.ceil((x1 - x0) * k)), int(np.ceil((y1 - y0) * k)); im = np.zeros((H_, W_, 4), np.uint8); ox, oy = -x0 * k, -y0 * k; p = ph * 2 * np.pi; tr = lambda x, y: (x * k + ox, y * k + oy); nl = 1 + (k > 3.4)
    def over(pc, n=nl):
        nonlocal im; line(pc, n); im = np.where(pc[..., 3:] > 0, pc, im)
    new = lambda: np.zeros((H_, W_, 4), np.uint8); yy, xx = (np.mgrid[0:H_, 0:W_] + .5); X, Y = (xx - ox) / k, (yy - oy) / k
    if 'b' in parts:                                                                                                       # the back of the collar, its inside
        t = np.interp(X, [42.6, 43.8, 44.8, 45.7, 46.7, 47.8, 48.9, 50, 51.1, 52.2, 53.3], [70, 68.9, 70.1, 68.6, 69.7, 68.3, 69.8, 68.7, 70, 69.0, 71]); pc = new(); m = (X > 42.4) & (X < 53.4) & (Y > t) & (Y < 75); put(pc, m, COAT[0]); put(pc, m & (Y < t + 1.0), COAT[2]); over(pc)
    if 'l' in parts:
        for a, b, e, o in ((42, 41.6, 167.4 if even else 163.4, 1), (53.4, 53.9, 167.6, -1)):                                                 # two sticks, a knot in each, and a stub for a foot
            pc = new(); R = 1.62 * k; g = (lambda t, s: np.where(np.abs(np.sin(s * 5 + t * 3)) < .16, -1, 0) * (k > 1.6)); tube(pc, tr(a, 128), tr((a + b) / 2, 150), R, R, STICK, grain=g); tube(pc, tr((a + b) / 2, 151), tr(b, e), R * .97, R * .95, STICK, grain=g); tube(pc, tr((a + b) / 2 - .2, 150.2), tr((a + b) / 2 + .2, 151.4), R * 1.18, R * 1.12, STICK, lo=0); tube(pc, tr(b - 1.0, e + .5), tr(b + .7, e + .5), R * .95, R * .95, STICK); over(pc)
    def arm(s):
        """the sleeve: shoulder, elbow, wrist; then the hand. Lengths never change"""
        sh, a1, l1, a2, l2 = ((38.2, 82.4), 17.5, 23.4, 3.0, 20.4) if s < 0 else ((58.6, 82.6), -24.5, 26.2, -1.0, 19.4); d = .7 * np.sin(p + s) * sway; a1, a2 = radians(a1 + d * .6), radians(a2 + d * 1.6); el = (sh[0] - sin(a1) * l1, sh[1] + cos(a1) * l1); wr = (el[0] - sin(a2) * l2, el[1] + cos(a2) * l2); pc = new()
        if 'a' in parts:
            f = lambda t, q: .55 * np.sin(q * 3.2 + t * 7 + s) * (k > 1.6); tube(pc, tr(sh[0] - s * 4.2, sh[1] - 3.6), tr(*sh), 2.5 * k, 4.2 * k, COAT[:5], lx=-.8, ly=-.45, grain=f); tube(pc, tr(*sh), tr(*el), 4.2 * k, 3.55 * k, COAT[:5], lx=-.9, ly=-.2, grain=f); tube(pc, tr(*el), tr(wr[0], wr[1] - .8), 3.5 * k, 3.35 * k, COAT[:5], lx=-.9, ly=-.1, grain=f)
            m = pc[..., 3] > 0; cut = wr[1] + .4 + 1.3 * np.abs(((X * .62 + s) % 1) * 2 - 1); pc[m & (Y > cut)] = 0; tag = (np.abs(X - wr[0]) < 3.3) & (Y > wr[1] - 2) & (Y < wr[1] + .2 + 2.0 * np.abs(((X * .45 + .3 * s) % 1) * 2 - 1)); put(pc, tag & ~m, COAT[1])
            m = pc[..., 3] > 0; e_ = m & ~np.roll(m, max(1, round(.72 * k)), 1) & ~(Y > wr[1] - .5) & ((s > 0) | (X < sh[0] + 1)); put(pc, e_, COAT[6]); c = np.abs((X - el[0]) * sin(a2) * 0 + Y - el[1] - .25 * (X - el[0]) * -s) < .42; put(pc, m & c & (np.abs(X - el[0]) < 3.2) & ~e_, COAT[0])      # the cold line down its left side; the fold in the elbow
        if 'h' in parts:
            hp = new(); wx, wy = wr[0], wr[1] + .9; tube(hp, tr(wx, wy - 1.5), tr(wx, wy + 1.2), 2.5 * k, 3.1 * k, BONE[:5], lx=-.7, ly=-.5)
            for j, (bx, a1_, A1, A2, A3) in enumerate(((-3.0, 52, 4.0, 4.6, 3.6), (-1.1, 22, 4.6, 5.4, 4.0), (1.0, -8, 4.8, 5.6, 4.2), (2.8, -40, 4.2, 5.0, 3.7))):      # four long fingers, each of three bones; they close one after the other, and open
                cu = (.5 + .5 * np.sin(p - j * .8 - (s > 0) * 1.2)) * 22 * fing + curl; x_, y_ = wx + bx, wy + 1.4; a1_ = a1_ * (1 - .25 * fing * np.sin(p - j)) if fing else a1_; sg = 1 if a1_ > 0 else -1
                for n_, (l, t) in enumerate(((A1, a1_), (A2, a1_ * .28 - sg * cu * .5), (A3, -a1_ * .22 - sg * cu * 1.3))):
                    t = radians(t); x2, y2 = x_ - sin(t) * l, y_ + cos(t) * l; r0 = (1.08, .96, .80)[n_] * k; tube(hp, tr(x_, y_), tr(x2, y2), r0, r0 * (.88 if n_ < 2 else .3), BONE[1:], lx=-.8, ly=-.3); k > 1.6 and tube(hp, tr(x_, y_), tr(x_ + .01, y_), r0 * 1.14, r0 * 1.14, BONE[2:], lx=-.7, ly=-.6); x_, y_ = x2, y2
            tx, ty = wx - s * 2.6, wy + .2; e1 = (tx - s * 3.2, ty + 2.6); e2 = (e1[0] - s * .2, e1[1] + 4.0); tube(hp, tr(tx, ty), tr(*e1), .8 * k, .7 * k, BONE[1:]); tube(hp, tr(*e1), tr(*e2), .68 * k, .3 * k, BONE[1:]); line(hp, 1)
            nonlocal im; im = np.where(hp[..., 3:] > 0, hp, im)
        if 'a' in parts:
            line(pc, nl); m = pc[..., 3] > 0; soft = m & (Y < 96) & (pc[..., :3] == np.array(OUT)).all(-1) & (X > LE[0][0] - 1 - (Y - 76) * .2) & (X < RE[0][0] + 1 + (Y - 76) * .3); put(pc, soft, COAT[0]); im = np.where(m[..., None], pc, im)      # (on the coat itself no brown line: a dark fold)
    if 'c' in parts:
        air = np.sin(p - (Y - 78) * .06) * np.clip((Y - 92) / 44, 0, 1) * 1.25 * sway; Xc = X - air; l, r = edge(LE, Y), edge(RE, Y); hem = np.interp(Xc, [a for a, _ in HEM], [b for _, b in HEM]) + np.sin(p + X * .35) * .5 * sway; cx = (l + r) / 2 + .2; u = (Xc - cx) / np.maximum(1, (r - l) / 2)
        top = np.interp(X, [40.6, 41.1, 41.9, 42.4, 43.0, 43.9, 44.5, 45.4, 46.4, 47.3, 48.3, 49.2, 50.2, 51.0, 51.9, 52.6, 53.3, 54.1, 54.7, 55.4], [72, 68.4, 69.6, 66.2, 69.0, 68.3, 71.4, 70.2, 72.6, 71.3, 72.8, 71.2, 72.4, 70.1, 71.5, 68.8, 69.4, 66.9, 69.9, 72]); m = (Xc >= l) & (Xc <= r) & (Y >= top) & (Y <= hem); pc = new()
        wob = .05 * np.sin(Y * .13 + 1) + .03 * np.sin(Y * .31 + u * 4); uu = u + wob * np.clip((Y - 80) / 30, 0, 1)
        prof = np.interp(uu, [-1, -.86, -.70, -.62, -.50, -.30, -.24, -.14, -.04, .05, .14, .30, .44, .56, .66, .80, 1], [2.4, 4.3, 4.6, 3.2, 4.4, 4.7, 2.0, 1.1, 4.2, 2.4, .6, .5, 1.6, 2.5, 1.4, .5, .3])      # its folds run from the collar to the hem: light on the left of each, and the right half in its own shade
        fold = .9 * np.sin(uu * 23 + np.sin(Y * .07) * 1.3) * np.clip((Y - 88) / 30, 0, 1) * (k > 1.6) + .5 * np.sin(uu * 41 + Y * .05) * (k > 3); v = prof + fold * np.where(u < 0, .75, .5) + .3; v -= np.clip((Y - 126) / 14, 0, 1) * 1.0
        v = np.where(Y < 77.5, np.interp(X, [41.3, 43, 46.2, 47.5, 50.5, 52, 55], [4.4, 4.6, 3.0, 2.2, 2.3, 1.2, .4]) + (Y < top + .9) * 1.0, v); col = new(); col[..., :3] = shade(np.clip(v, 0, 4.99), COAT); col[..., 3] = 255; pc[m] = col[m]
        sh = m & (np.abs(Y - 77.4 - .02 * (X - 48) ** 2) < .4); put(pc, sh & (X > 42.5), COAT[1])                          # where the collar is sewn on
        wl = 47.9 - np.clip((Y - 92) / 48, 0, 1) * 1.5; ww = .78 + np.clip((Y - 84) / 50, 0, 1) * 1.15; rd = m & (Y > 73.4) & (np.abs(Xc - wl) < ww); put(pc, rd, WINE[1]); k > 1.6 and (put(pc, rd & (Xc > wl + ww * .45), WINE[0]), put(pc, rd & (Xc < wl - ww * .62), WINE[2]))      # the thin dark red line down the middle
        q = max(1, round(.5 * k)); e_ = m & ~np.roll(m, q, 1); put(pc, e_ & ((Y < 77) | (Y > 97)), COAT[6]); put(pc, m & ~np.roll(m, -q, 0) & (Y > 120), COAT[3]); put(pc, m & ~np.roll(m, -max(1, q // 2), 0) & (Y > 120) & (u < -.1), COAT[5])
        if k > 1.6:                                                                                                       # old tears, and threads at the hem
            for a, b, c in ((38.2, 121, 5), (56.5, 112, 6), (44.4, 104, 4), (60.4, 126, 5)): z = (np.abs(Xc - a - (Y - b) * .12) < .34 * (1 - np.abs(Y - b) / c)) & (np.abs(Y - b) < c) & m; put(pc, z, COAT[0]); put(pc, np.roll(z, -1, 1) & m & ~z, COAT[4])
        over(pc)
        if 'a' in parts: arm(-1); arm(1)
    elif 'a' in parts: arm(-1); arm(1)
    return im, ox, oy
# ================= his face behind a pane, and when he has you: the same head, drawn anew for every size, never enlarged
FACE_K = (4.4, 5.4, 6.6, 8, 9.7, 11.8, 14.5); FACE_R = (0, -4, -8)
def face(n):
    """one size: a row of the head unlit, a row of only what its candle lights (laid over it, more or less). Three ways he holds it; the two nearest have one"""
    k = FACE_K[n]; R = FACE_R if n < 5 else FACE_R[2:]; w, h = int(45 * k), int(50 * k); im = Image.new('RGBA', (w * len(R), h * 2))
    for i, a in enumerate(R):
        D = [head(k, roll=a, lit=l, dim=d, w=int(52 * k) // 2 * 2)[0] for l, d in ((0, .55), (3, .1))]; c = [Image.fromarray(q).crop((int(4.5 * k), int(2 * k), int(4.5 * k) + w, int(2 * k) + h)) for q in D]; a0, a1 = np.asarray(c[0]), np.asarray(c[1]).copy(); a1[(a0 == a1).all(-1)] = 0; im.paste(c[0], (i * w, 0)); im.paste(Image.fromarray(a1), (i * w, h))
    return im
def grip(k=6.4):
    """his arm coming in from the right edge, the hand open, then closing: three drawings. (Turned over it comes from the left: the light stays above)"""
    F = []
    for c in (-6, 12, 30): p, x, y = body(k, .25, parts='ha', sway=0, curl=c, box=(20, 100, 40, 146)); F.append(np.rot90(p, -1))
    return Image.fromarray(np.concatenate(F, 0))
def finger():
    """one finger of it, as the lantern behind the curtain shows it, and the same in the dark: three long bones and the knuckle, the last one a point (the scene's own joints, CUT3_FN)"""
    P = [(104, 250, 10.2), (92, 196, 9.2), (66, 140, 8.2), (46, 88, 7), (37, 48, 5.6), (38, 14, 1)]; out = []
    for mul in ((1.0, .84, .58), (.17, .19, .30)):
        R = np.clip(np.array(BONE, float)[:, :3] * mul, 0, 255).astype(np.uint8); a = np.zeros((260, 200, 4), np.uint8)
        for (x0, y0, r0), (x1, y1, r1) in zip(P, P[1:]):
            p = np.zeros_like(a); ux, uy = x1 - x0, y1 - y0; tip = r1 < 1
            tube(p, (x0, y0), (x1, y1), r0 * .62, r1 if tip else r1 * .6, R, lx=-.9, ly=-.2); m = lambda u: (x0 + ux * u, y0 + uy * u)
            tube(p, m(.0), m(.13), r0 * .98, r0 * .7, R, lx=-.9, ly=-.2)                     # the end of a bone is thicker than its middle
            if not tip: tube(p, m(.86), m(.97), r1 * .72, r1 * 1.02, R, lx=-.9, ly=-.2)
            line(p, 1, tuple(int(v * q) for v, q in zip(OUT, mul))); k = p[..., 3] > 0; a[k] = p[k]
        out.append(a)
    return Image.fromarray(np.concatenate(out, 1))
if __name__ == '__main__':
    import sys
    D = sys.argv[1]; a, b = (Image.open(D + '/' + n).convert('RGBA') for n in ('hollow.png', 'hollow_lit.png')); c = a.crop((2 * 96, 352, 3 * 96, 528)).copy(); c.alpha_composite(b.crop((2 * 96, 352, 3 * 96, 528)))
    S = Image.new('RGB', (1500, 1000), (104, 110, 116)); q = c.resize((96 * 4, 176 * 4), 0); S.paste(q, (0, 0), q)
    def fig(k, X, Y, K=1, **o):
        im = Image.new('RGBA', (int(100 * k), int(180 * k)))
        for f in (lambda: body(k, 0, parts='b'), lambda: head(k, **o)[:3], lambda: body(k, 0, parts='lcha')): p, ox, oy = f(); im.alpha_composite(Image.fromarray(p), (max(0, int(round(-ox))), max(0, int(round(-oy)))), (max(0, int(round(ox))), max(0, int(round(oy)))))
        im = im.resize((im.size[0] * K, im.size[1] * K), 0); S.paste(im, (X, Y), im)
    fig(1, 385, 720, 1, lit=3); S.paste(c, (290, 720), c); fig(4, 380, 0, 1, lit=3); fig(2.1, 790, 0, 2, lit=0, yaw=0); fig(1, 490, 720, 1, yaw=180); fig(1, 590, 720, 1, yaw=90, lit=3); S.save(sys.argv[2])
