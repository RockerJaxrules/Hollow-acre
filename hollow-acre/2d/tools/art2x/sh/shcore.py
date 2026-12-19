#!/usr/bin/env python3
"""shcore: the shared image analysis behind shmeasure.py, shref.py, derive_targets.py, calibrate.py and ramps.py
(Sun Haven parity plan, Phase F1; see SH_PARITY_PLAN.md §4 and §6).

Nothing here needs the Sun Haven library to run. Only the tools that study it (derive_targets, calibrate, shref,
derive_ramps, owner_sheet) ask for it, by --lib or the SH_LIB environment variable, and they read it, never copy it.

Words used throughout:
  value      CIE L* / 100 (0 black .. 1 white), the 'grey' a moon grade leaves
  opaque     alpha >= 128 (soft drop shadows are lighter than that)
  ring       the silhouette edge: opaque pixels with a transparent 4-neighbour (or the canvas edge)
  line       an inner pixel that is dark (value <= LINE_V) and clearly darker than its brightest 4-neighbour
  family     a material: colours that touch and sit close in the Lab a-b plane (a ramp's steps do), see families()
  tone       one value step inside a family (colours of nearly the same value count once)
  cluster    a run of one exact colour, 8-connected; a lone bright pixel brighter than all around it is a glint, not a speck
"""
import glob, json, os, re
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
TARGETS = os.path.join(HERE, 'sh_targets.json')

# ---- the measuring constants (tuned in calibration, see calibrate.py and the calibration notes in sh_targets.json)
DARK_V = 0.35          # a ring pixel darker than this is outline; lighter is a gap (INDEX: 95-100 % of edges luma < 90/255)
LINE_V = 0.30          # an inner line pixel is at most this light ...
LINE_DROP = 0.15       # ... and at least this much darker than its brightest 4-neighbour
LINE_DE = 12.0         # colours this close (Lab dE76) to the outline colour are line colours, outside every family
NEUTRAL_C = 9.0        # a family whose mean Lab chroma is under this is reported as neutral (grey, white, black)
NEAR_GREY = 10.0       # Lab chroma under this: a greyish colour, whose hue means little
AB_LINK = 10.0         # two touching greys closer than this in Lab a-b can be steps of one material; a grey and a colour
AB_REL = 0.35          # within AB_LINK + AB_REL x the colour's chroma; two colours within HUE_LINK degrees of hue ...
HUE_LINK = 30.0
FAM_DV = 0.5           # ... no more than this apart in value
HUE_SPAN = 75.0        # ... and one material spans at most this much hue among its strong colours
TONE_DV = 0.03         # two colours of one family closer than this in value are one tone
MAJOR = 0.10           # a family is major when it holds this share of the family pixels
GLINT_DV = 0.12        # a lone pixel this much brighter than all 8 neighbours is a glint (allowed)


# ---------------------------------------------------------------------------------------------------------- colour
def srgb_to_lab(rgb):
    """(..., 3) sRGB 0-255 -> (..., 3) CIE Lab (D65)"""
    c = np.asarray(rgb, dtype=float) / 255.0
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    M = np.array([[0.4124564, 0.3575761, 0.1804375], [0.2126729, 0.7151522, 0.0721750], [0.0193339, 0.1191920, 0.9503041]])
    xyz = c @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 216 / 24389, np.cbrt(xyz), (24389 / 27 * xyz + 16) / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def lab_to_srgb(lab):
    """(..., 3) Lab -> (..., 3) sRGB 0-255 floats, clipped"""
    lab = np.asarray(lab, dtype=float)
    fy = (lab[..., 0] + 16) / 116
    fx, fz = fy + lab[..., 1] / 500, fy - lab[..., 2] / 200
    f = np.stack([fx, fy, fz], -1)
    xyz = np.where(f ** 3 > 216 / 24389, f ** 3, (116 * f - 16) / (24389 / 27)) * np.array([0.95047, 1.0, 1.08883])
    Mi = np.array([[3.2404542, -1.5371385, -0.4985314], [-0.9692660, 1.8760108, 0.0415560], [0.0556434, -0.2040259, 1.0572252]])
    c = np.clip(xyz @ Mi.T, 0, 1)
    c = np.where(c <= 0.0031308, 12.92 * c, 1.055 * c ** (1 / 2.4) - 0.055)
    return np.clip(c * 255, 0, 255)


def lch(lab):
    lab = np.asarray(lab, dtype=float)
    return np.stack([lab[..., 0], np.hypot(lab[..., 1], lab[..., 2]), np.degrees(np.arctan2(lab[..., 2], lab[..., 1])) % 360], -1)


def lch_to_lab(L, C, h):
    r = np.radians(h)
    return np.stack([np.asarray(L, float), C * np.cos(r), C * np.sin(r)], -1)


def value(rgb):
    """value (L*/100) of sRGB colours"""
    return srgb_to_lab(rgb)[..., 0] / 100.0


def hx(c):
    return '#%02x%02x%02x' % tuple(int(round(v)) for v in c[:3])


def unhex(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def hue_dist(a, b):
    d = abs(a - b) % 360
    return min(d, 360 - d)


# ---------------------------------------------------------------------------------------------------------- images
def load_rgba(path):
    im = Image.open(path)
    im.load()
    return np.array(im.convert('RGBA'))


def upscale(a, s):
    return a.repeat(s, 0).repeat(s, 1) if s > 1 else a


def trim(a):
    op = a[..., 3] >= 128
    if not op.any():
        return a
    ys, xs = np.nonzero(op)
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def periodic_tile(a, min_p=8, agree=0.97):
    """the smallest repeating tile of a fully opaque swatch (Sun Haven's floor and wall 'display' swatches repeat one tile),
    or None if it does not repeat. Returns (tile, (px, py))."""
    if (a[..., 3] < 255).any():
        return None
    rgb = a[..., :3].astype(np.int32)
    h, w = rgb.shape[:2]

    def period(axis):
        n = rgb.shape[axis]
        for p in range(min_p, n // 2 + 1):
            A = rgb[:, p:] if axis == 1 else rgb[p:]
            B = rgb[:, :-p] if axis == 1 else rgb[:-p]
            if (np.abs(A - B).sum(-1) == 0).mean() >= agree:
                return p
        return None
    px, py = period(1), period(0)
    if not px and not py:
        return None
    px, py = px or w, py or h
    return a[:py, :px].copy(), (px, py)


def seam_ratio(a):
    """how much a tile's wrap edges (last column against the first, last row against the first) differ, against how much
    neighbouring columns and rows differ inside it (mean Lab dE). About 1 for a tile that wraps cleanly."""
    lab = srgb_to_lab(a[..., :3])
    inner = np.concatenate([np.sqrt(((lab[:, 1:] - lab[:, :-1]) ** 2).sum(-1)).ravel(),
                            np.sqrt(((lab[1:] - lab[:-1]) ** 2).sum(-1)).ravel()]).mean()
    wrap = np.concatenate([np.sqrt(((lab[:, 0] - lab[:, -1]) ** 2).sum(-1)), np.sqrt(((lab[0] - lab[-1]) ** 2).sum(-1))]).mean()
    return float(wrap / inner) if inner > 0 else (0.0 if wrap == 0 else 99.0)


# ---------------------------------------------------------------------------------------------------------- analysis
def _shift(m, dy, dx, fill):
    out = np.full_like(m, fill)
    H, W = m.shape
    ys, yd = (slice(0, H - dy), slice(dy, H)) if dy >= 0 else (slice(-dy, H), slice(0, H + dy))
    xs, xd = (slice(0, W - dx), slice(dx, W)) if dx >= 0 else (slice(-dx, W), slice(0, W + dx))
    out[yd, xd] = m[ys, xs]
    return out


N4 = [(-1, 0), (1, 0), (0, -1), (0, 1)]
N8 = N4 + [(-1, -1), (-1, 1), (1, -1), (1, 1)]


def ring_of(op):
    """silhouette edge: opaque with a transparent 4-neighbour (outside the canvas counts as transparent)"""
    inner = op.copy()
    for dy, dx in N4:
        inner &= _shift(op, dy, dx, False)
    return op & ~inner


def colour_contacts(idx, n):
    """(n, n) counts of 4-neighbour pixel pairs between palette colours (idx: colour index per pixel, -1 = transparent)"""
    M = np.zeros((n, n), np.int64)
    for A, B in ((idx[:, :-1], idx[:, 1:]), (idx[:-1, :], idx[1:, :])):
        ok = (A >= 0) & (B >= 0) & (A != B)
        np.add.at(M, (A[ok], B[ok]), 1)
    return M + M.T


def families(lab_u, counts, usable, contacts):
    """group palette colours into materials. A ramp's steps touch each other and move slowly through the Lab a-b plane (value
    steps plus the hue shift), so touching colours are linked when they are close (see the constants), closest pairs first, never across more than FAM_DV in value, and never so that one
    material spans more than HUE_SPAN degrees of hue among its strong colours (chroma >= 15): that stops a pale highlight
    bridging hair, skin and cloth. Two coloured steps link on hue alone (a ramp's chroma can change a lot); greys on a-b. Colours too small to shape a family join the nearest one.
    Returns fam (n,) int (-1 for colours left out), the biggest family first."""
    n = len(counts)
    fam = np.full(n, -1)
    tot = counts[usable].sum() or 1
    sig = np.nonzero(usable & (counts >= max(2, 0.002 * tot)))[0]
    if not len(sig):
        return fam
    ab = lab_u[:, 1:]
    V = lab_u[:, 0] / 100
    C = np.hypot(ab[:, 0], ab[:, 1])
    H = np.degrees(np.arctan2(ab[:, 1], ab[:, 0])) % 360
    parent = {int(i): int(i) for i in sig}
    hues = {int(i): ([H[i]] if C[i] >= 15 else []) for i in sig}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def span(hs):
        if len(hs) < 2:
            return 0.0
        hs = np.sort(np.asarray(hs) % 360)
        gaps = np.diff(np.concatenate([hs, [hs[0] + 360]]))
        return 360 - gaps.max()
    cand = []
    for a_ in range(len(sig)):
        for b_ in range(a_ + 1, len(sig)):
            i, j = int(sig[a_]), int(sig[b_])
            if abs(V[i] - V[j]) > FAM_DV:
                continue
            dab = np.hypot(*(ab[i] - ab[j]))
            if max(C[i], C[j]) < NEAR_GREY:
                d = dab / AB_LINK                                   # two greys: close in a-b
            elif min(C[i], C[j]) < NEAR_GREY:
                d = dab / (AB_LINK + AB_REL * max(C[i], C[j]))      # a coloured ramp's greyish end
            else:
                d = hue_dist(H[i], H[j]) / HUE_LINK                 # two colours: close in hue (chroma may step a lot)
            if d <= 1.0 and (contacts[i, j] > 0 or d <= 0.4):
                cand.append((d, i, j))
    for d, i, j in sorted(cand):
        ri, rj = find(i), find(j)
        if ri == rj or span(hues[ri] + hues[rj]) > HUE_SPAN:
            continue
        parent[ri] = rj
        hues[rj] = hues[rj] + hues[ri]
    roots = {}
    for i in sig:
        roots.setdefault(find(int(i)), []).append(int(i))
    groups = sorted(roots.values(), key=lambda g: -counts[g].sum())
    for k, g in enumerate(groups):
        fam[g] = k
    for i in np.nonzero(usable & (fam < 0))[0]:
        d = np.hypot(ab[sig, 0] - ab[i, 0], ab[sig, 1] - ab[i, 1]) + 30 * np.abs(V[sig] - V[i])
        fam[i] = fam[sig[int(np.argmin(d))]]
    return fam


def _tones(Ls, cnts, area):
    keep = cnts >= max(2, 0.02 * area)
    v = np.sort(Ls[keep])
    if not len(v):
        return 0
    return 1 + int((np.diff(v) > TONE_DV).sum())


def analyse(a, scale=1, cat=None, min_cluster=None):
    """raw measures of an RGBA array (uint8). scale: our density against Sun Haven's (2 for our world art).
    Returns a dict (JSON-safe)."""
    a = np.asarray(a)
    al = a[..., 3]
    op = al >= 128
    n_op = int(op.sum())
    res = {'canvas': [int(a.shape[1]), int(a.shape[0])], 'opaque': n_op,
           'semi': int(((al > 0) & (al < 255)).sum())}
    if n_op < 4:
        res['empty'] = True
        return res
    ys, xs = np.nonzero(op)
    res['size'] = [int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)]
    rgb = a[..., :3].astype(np.int32)
    key = (rgb[..., 0] << 16) | (rgb[..., 1] << 8) | rgb[..., 2]
    uniq, inv, counts = np.unique(key[op], return_inverse=True, return_counts=True)
    urgb = np.stack([(uniq >> 16) & 255, (uniq >> 8) & 255, uniq & 255], -1)
    lab_u = srgb_to_lab(urgb)
    V_u = lab_u[:, 0] / 100
    res['palette'] = int(len(uniq))
    idx = np.full(op.shape, -1)
    idx[op] = inv
    V = np.full(op.shape, np.nan)
    V[op] = V_u[inv]
    full_opaque = n_op == op.size
    res['full_opaque'] = bool(full_opaque)

    # -- the outline (silhouette edge)
    ring = ring_of(op) if not full_opaque else np.zeros_like(op)
    line_col = np.zeros(len(uniq), bool)
    if ring.any():
        rc = np.bincount(idx[ring], minlength=len(uniq))
        top = int(np.argmax(rc))
        dark = V[ring] < DARK_V
        Lt, Ct, ht = lch(lab_u[top])
        res['outline'] = {'colour': hx(urgb[top]), 'value': round(float(V_u[top]), 3), 'chroma': round(float(Ct), 1),
                          'hue': round(float(ht), 1), 'top_share': round(float(rc[top] / ring.sum()), 3),
                          'dark_share': round(float(dark.mean()), 3),
                          'dark_value': round(float(np.median(V[ring][dark])) if dark.any() else 1.0, 3)}
        gaps = ring & (V >= DARK_V)
        res['outline']['gap_px'] = int(gaps.sum())
        res['outline']['gap_runs'] = int(ndi.label(gaps, np.ones((3, 3)))[1])
        if V_u[top] < 0.25:
            line_col = np.sqrt(((lab_u - lab_u[top]) ** 2).sum(-1)) < LINE_DE
    else:
        # a seamless tile: its darkest common colour stands in for the outline (the grout, the board seams)
        c = counts >= 0.01 * n_op
        top = int(np.nonzero(c)[0][np.argmin(V_u[c])])
        Lt, Ct, ht = lch(lab_u[top])
        res['outline'] = {'colour': hx(urgb[top]), 'value': round(float(V_u[top]), 3), 'chroma': round(float(Ct), 1),
                          'hue': round(float(ht), 1), 'tile': True}

    # -- inner lines: dark interior pixels clearly darker than their brightest 4-neighbour
    Vf = np.where(op, V, -1.0)
    vmax = np.full(op.shape, -1.0)
    for dy, dx in N4:
        vmax = np.maximum(vmax, _shift(Vf, dy, dx, -1.0))
    inner = op & ~ring
    lines = inner & (V <= LINE_V) & (vmax - V >= LINE_DROP)
    res['line_px'] = int(lines.sum())
    res['line_density'] = round(1000.0 * lines.sum() / n_op, 1)

    # -- material families and their tones
    usable = ~line_col
    fam_u = families(lab_u, counts, usable, colour_contacts(idx, len(uniq)))
    F = np.full(op.shape, -1)
    F[op] = fam_u[inv]
    fam_area = {int(f): int(counts[fam_u == f].sum()) for f in np.unique(fam_u) if f >= 0}
    tot = sum(fam_area.values()) or 1
    fams = []
    for f, ar in sorted(fam_area.items(), key=lambda t: -t[1]):
        m = fam_u == f
        Lc = lch(lab_u[m])
        w = counts[m]
        fams.append({'family': f, 'share': round(ar / tot, 3), 'tones': _tones(V_u[m], w, ar),
                     'colours': int(m.sum()), 'hue': round(float(np.degrees(np.angle(np.sum(w * np.exp(1j * np.radians(Lc[:, 2])))))) % 360, 1),
                     'chroma': round(float(np.average(Lc[:, 1], weights=w)), 1),
                     'value': round(float(np.average(V_u[m], weights=w)), 3)})
        fams[-1]['neutral'] = fams[-1]['chroma'] < NEUTRAL_C
    major = [x for x in fams if x['share'] >= MAJOR]
    res['families'] = fams
    res['tones_major'] = [x['tones'] for x in major]
    res['tones_median'] = float(np.median(res['tones_major'])) if major else 0.0
    res['tones_min'] = int(min(res['tones_major'])) if major else 0
    res['tones_main'] = int(fams[0]['tones']) if fams else 0           # the main (largest) material's value steps

    # -- clusters: runs of one exact colour (8-connected); line colours are lines, not clusters
    mc = min_cluster or (2 if scale <= 1 else 3)
    small = 0
    small_px = 0
    st8 = np.ones((3, 3))
    vmax8 = vmax.copy()
    for dy, dx in N8[4:]:
        vmax8 = np.maximum(vmax8, _shift(Vf, dy, dx, -1.0))
    glint = op & (V - vmax8 >= GLINT_DV)                   # a lone pixel brighter than all 8 around it: drawn on purpose
    for ci in np.nonzero(~line_col)[0]:
        lab, n = ndi.label(idx == ci, st8)
        if n == 0:
            continue
        sizes = np.bincount(lab.ravel())[1:]
        sm = sizes < mc
        small += int(sm.sum())
        small_px += int(sizes[sm].sum())
    # a glint is always a 1 px cluster of its colour: take the glints back out
    small = max(0, small - int((glint & ~np.isin(idx, np.nonzero(line_col)[0])).sum()))
    res['min_cluster'] = mc
    res['small_clusters'] = small
    res['small_rate'] = round(1000.0 * small / n_op, 1)

    # -- value separation between touching regions of different families (also across a 1 px inner line)
    reg = np.zeros(op.shape, int)
    nreg = 0
    rfam = [0]
    for f in fam_area:
        lab, n = ndi.label(F == f)
        reg[lab > 0] = lab[lab > 0] + nreg
        rfam += [f] * n
        nreg += n
    rfam = np.array(rfam)
    rsize = np.bincount(reg.ravel(), minlength=nreg + 1)
    rval = np.zeros(nreg + 1)
    if nreg:
        sums = ndi.median(np.nan_to_num(V), labels=reg, index=np.arange(1, nreg + 1))
        rval[1:] = sums
    minreg = max(6 * scale * scale, int(0.02 * n_op))
    contact = {}

    def add(A, B):
        ok = (A > 0) & (B > 0) & (A != B)
        if not ok.any():
            return
        pa, pb = A[ok], B[ok]
        lo, hi = np.minimum(pa, pb), np.maximum(pa, pb)
        for (p, q), c in zip(*np.unique(np.stack([lo, hi], -1), axis=0, return_counts=True)):
            contact[(int(p), int(q))] = contact.get((int(p), int(q)), 0) + int(c)
    add(reg[:, :-1], reg[:, 1:])
    add(reg[:-1, :], reg[1:, :])
    gap = ~op | lines | (F < 0)
    add(np.where(gap[:, 1:-1], reg[:, :-2], 0), reg[:, 2:])
    add(np.where(gap[1:-1, :], reg[:-2, :], 0), reg[2:, :])
    pairs = []
    for (p, q), c in contact.items():
        if rfam[p] == rfam[q] or rsize[p] < minreg or rsize[q] < minreg or c < 3 * scale:
            continue
        pairs.append((abs(rval[p] - rval[q]), c, p, q))
    if pairs:
        d = np.array([x[0] for x in pairs]); w = np.array([x[1] for x in pairs])
        res['value_sep'] = {'min': round(float(d.min()), 3), 'pairs': len(pairs),
                            'weighted_median': round(float(_wmedian(d, w)), 3),
                            'share_ge': None}
        res['_pairs'] = (d, w)
    else:
        res['value_sep'] = {'min': None, 'pairs': 0, 'weighted_median': None, 'share_ge': None}

    if cat == 'bust':
        res['eye'] = eye_width(a, op, lab_u, inv, idx)
    return res


def families_of(a):
    """the materials of a piece, for eyedropping: [{'share', 'colours': [(rgb, count, value, chroma, hue)] darkest first,
    'mask': bool array}], biggest first. The outline colour and its near twins are left out, as in analyse()."""
    op = a[..., 3] >= 128
    if op.sum() < 4:
        return []
    rgb = a[..., :3].astype(np.int32)
    key = (rgb[..., 0] << 16) | (rgb[..., 1] << 8) | rgb[..., 2]
    uniq, inv, counts = np.unique(key[op], return_inverse=True, return_counts=True)
    urgb = np.stack([(uniq >> 16) & 255, (uniq >> 8) & 255, uniq & 255], -1)
    lab_u = srgb_to_lab(urgb)
    idx = np.full(op.shape, -1)
    idx[op] = inv
    ring = ring_of(op)
    line_col = np.zeros(len(uniq), bool)
    if ring.any() and not op.all():
        top = int(np.argmax(np.bincount(idx[ring], minlength=len(uniq))))
        if lab_u[top, 0] < 25:
            line_col = np.sqrt(((lab_u - lab_u[top]) ** 2).sum(-1)) < LINE_DE
    fam_u = families(lab_u, counts, ~line_col, colour_contacts(idx, len(uniq)))
    F = np.full(op.shape, -1)
    F[op] = fam_u[inv]
    tot = counts[fam_u >= 0].sum() or 1
    out = []
    Lc = lch(lab_u)
    for f in range(fam_u.max() + 1 if (fam_u >= 0).any() else 0):
        m = np.nonzero(fam_u == f)[0]
        if not len(m):
            continue
        o = m[np.argsort(Lc[m, 0])]
        out.append({'share': float(counts[m].sum() / tot),
                    'colours': [(tuple(int(v) for v in urgb[i]), int(counts[i]), float(Lc[i, 0] / 100), float(Lc[i, 1]), float(Lc[i, 2])) for i in o],
                    'mask': F == f})
    return sorted(out, key=lambda x: -x['share'])


def _wmedian(d, w):
    o = np.argsort(d)
    cw = np.cumsum(w[o])
    return d[o][np.searchsorted(cw, cw[-1] / 2)]


def eye_width(a, op, lab_u, inv, idx):
    """best-effort eye width of a chat bust (APPROXIMATE). The face is the biggest skin patch in the figure's top half; the eyes
    are the dark, wider-than-tall marks inside it (lash line, iris, pupil) in the band from 20 % to 70 % down the face, paired
    side by side. Hair crossing an eye can hide it. Returns {'near': w, 'far': w or None, 'approx': True}, near = the wider."""
    L, C, h = lch(lab_u).T
    skin_u = (h > 15) & (h < 90) & (C > 6) & (C < 60) & (L > 32) & (L < 96)
    skin = np.zeros(op.shape, bool)
    skin[op] = skin_u[inv]
    V = np.full(op.shape, 1.0)
    V[op] = L[inv] / 100
    ys, xs = np.nonzero(op)
    top, hf = ys.min(), ys.max() - ys.min() + 1
    none = {'near': None, 'far': None, 'approx': True}
    # the eyes sit 12-40 % down a bust (the head is about its top 40 %); 'inside' spans each row's skin, left to right
    y0, y1 = top + int(0.12 * hf), top + int(0.40 * hf)
    face = np.zeros_like(skin)
    face[y0:y1 + 1] = skin[y0:y1 + 1]
    if face.sum() < 60:
        return none
    inside = np.zeros_like(face)
    for y in range(y0, y1 + 1):
        r = np.nonzero(face[y])[0]
        if len(r) >= 3:
            inside[y, r.min():r.max() + 1] = True
    band = np.zeros_like(face)
    band[y0:y1 + 1] = True
    # (1) the whites anchor the eyes: each eye is a white patch plus the non-skin marks touching it (iris, pupil, lash);
    # (2) failing that, the upper lash: a dark run (4-16 px) with the eye's inside (not skin, not dark) under most of it
    white = np.zeros_like(face)
    white[op] = ((L > 70) & (C < 22) & ~skin_u)[inv]
    eyeish = inside & band & op & ~skin
    cs = []
    wl, wn = ndi.label(white & eyeish, np.ones((3, 3)))
    for k, sl in enumerate(ndi.find_objects(wl)):
        if sl is None or (wl[sl] == k + 1).sum() < 2:
            continue
        grow = ndi.binary_dilation(wl == k + 1, np.ones((3, 3)), iterations=4) & eyeish
        gl, _ = ndi.label(grow, np.ones((3, 3)))
        ks = np.unique(gl[wl == k + 1])
        m = np.isin(gl, ks[ks > 0])
        yy, xx = np.nonzero(m)
        ww, hh, ar = xx.max() - xx.min() + 1, yy.max() - yy.min() + 1, int(m.sum())
        if 3 <= ww <= 18 and 2 <= hh <= 10 and V[m].min() < 0.35:
            cs.append(((yy.min() + yy.max()) / 2, (xx.min() + xx.max()) / 2, int(ww), int(hh), ar + 100))
    dark = op & (V < 0.32) & ~skin
    mid = op & ~skin & ~dark
    for y in range(y0, y1 + 1):
        row = dark[y] & inside[y]
        x, W_ = 0, row.shape[0]
        while x < W_:
            if not row[x]:
                x += 1
                continue
            x1 = x
            while x1 + 1 < W_ and (row[x1 + 1] or (x1 + 2 < W_ and row[x1 + 2])):
                x1 += 1
            ww = x1 - x + 1
            if 4 <= ww <= 16 and y + 3 < op.shape[0] and mid[y + 1:y + 4, x:x1 + 1].mean() >= 0.4:
                cs.append((y, (x + x1) / 2, ww, 1, int(mid[y + 1:y + 4, x:x1 + 1].sum()) + ww))
            x = x1 + 1
    best = None
    for i in range(len(cs)):
        for j in range(i + 1, len(cs)):
            A, B = cs[i], cs[j]
            if abs(A[0] - B[0]) <= 4 and max(A[2], B[2]) <= abs(A[1] - B[1]) <= 6 * max(A[2], B[2]):
                sc = A[4] + B[4] - 3 * abs(A[0] - B[0])
                if best is None or sc > best[0]:
                    best = (sc, A, B)
    if best is None:
        return none
    return {'near': int(max(best[1][2], best[2][2])), 'far': int(min(best[1][2], best[2][2])), 'approx': True}


# ---------------------------------------------------------------------------------------------------------- the library
CATS = {
    'bust':           {'folders': ['portraits/busts'], 'w': (100, 260), 'h': (170, 290)},
    'npc_sprite':     {'folders': ['world_sprites/npc_static_sprites', 'world_sprites/npc_seasonal_sprites'], 'w': (16, 64), 'h': (30, 66)},
    'clothing_piece': {'folders': ['world_sprites/player_clothing_worn_FBLR', 'world_sprites/fandom/player_clothing_worn_FBLR'], 'w': (5, 44), 'h': (4, 44)},
    'item_icon':      {'folders': ['items_icons'], 'w': (10, 34), 'h': (10, 34)},
    'crop_stage':     {'folders': ['nature/crop_growth_stages', 'nature/fandom/crop_growth_stages'], 'w': (6, 48), 'h': (6, 56)},
    'tree':           {'folders': ['nature/tree_growth_stages', 'nature/trees_bushes', 'nature/fandom/tree_growth_stages'], 'w': (40, 200), 'h': (70, 220), 'mature': True},
    'rock_ore':       {'folders': ['nature/rocks_ore_nodes', 'nature/fandom/rocks_ore_nodes'], 'w': (10, 48), 'h': (10, 48)},
    'furniture':      {'folders': ['buildings/furniture_decor', 'buildings/furniture_chests', 'buildings/workstations_crafting', 'buildings/fandom/furniture_decor'], 'w': (12, 130), 'h': (12, 130)},
    'house':          {'folders': ['buildings/house_exteriors', 'buildings/fandom/house_exteriors'], 'w': (110, 420), 'h': (90, 360)},
    'floor_wall':     {'folders': ['tiles_textures/floors', 'tiles_textures/wallpapers', 'tiles_textures/fandom/wallpapers'], 'w': (48, 400), 'h': (48, 400), 'tile': True},
    'creature':       {'folders': ['creatures/pets', 'creatures/barn_animals', 'creatures/mounts', 'creatures/monsters', 'creatures/fish', 'creatures/wild_animals', 'creatures/slugs', 'creatures/animals_misc', 'creatures/fandom'], 'w': (12, 140), 'h': (12, 140)},
    'ui_icon':        {'folders': ['ui/skill_icons', 'ui/stat_icons', 'ui/achievements'], 'w': (12, 40), 'h': (12, 40)},
}
WORLD = [c for c in CATS if c != 'bust']
# the animation strips (P1_ROLLOUT §3.0, for judging clips): the library's frame strips of NPC animations, each a row of its
# original GIF's frames. Kept apart from CATS so the measuring tools (calibrate, derive_targets) never take a strip for a sprite
ANIM_CATS = {
    'animation':      {'folders': ['world_sprites/npc_animations'], 'h': (16, 96)},
}


def lib_path(arg=None):
    p = arg or os.environ.get('SH_LIB')
    if not p or not os.path.isdir(p):
        raise SystemExit('the Sun Haven library is needed here: pass --lib <path to references/sunhaven_full> or set SH_LIB')
    return p


def _frames_index(lib):
    """stems of animated originals (their natives are frame strips, not single sprites), from the library's own analysis"""
    p = os.path.join(lib, '_meta', 'analysis.json')
    out = set()
    if os.path.exists(p):
        for k, v in json.load(open(p)).items():
            if (v.get('frames') or 1) > 1:
                out.add(os.path.splitext(k)[0])
    return out


_ANIM = {}


def pool(lib, cat, words=None):
    """the library's native-size pieces of a category: [(relpath, name)], name without the _native suffix. Animated strips are
    left out. words: optional filename words (a piece matches when any word starts one of its name's words)."""
    C = CATS[cat]
    if lib not in _ANIM:
        _ANIM[lib] = _frames_index(lib)
    anim = _ANIM[lib]
    out = []
    for fo in C['folders']:
        for p in sorted(glob.glob(os.path.join(lib, fo, '**', '*_native*.png'), recursive=True)):
            rel = os.path.relpath(p, lib)
            stem = re.sub(r'_native(_fit)?$', '', os.path.splitext(rel)[0])
            if not re.search(r'_native(_fit)?\.png$', p) or stem in anim:
                continue
            name = os.path.basename(stem)
            if words:
                toks = [t for t in re.split(r'[_\s\-()]+', name.lower()) if t]
                if not any(t.startswith(w.lower()) for w in words for t in toks):
                    continue
            out.append((rel, name))
    if C.get('mature'):
        # trees: only each tree's last growth stage (and its gold variant), the mature fruiting tree
        last = {}
        for rel, name in out:
            m = re.match(r'(.*)_stages_(\d+)$', name)
            b, k = (m.group(1), int(m.group(2))) if m else (name, 999)
            if b not in last or k > last[b][0]:
                last[b] = (k, rel, name)
        out = [(rel, name) for _, rel, name in last.values()]
    return sorted(out)


_META = {}


def anim_pool(lib, cat, words=None):
    """the library's animation strips of an ANIM_CATS category: [(relpath, name)], name without _frames / _native. words: as
    pool's (a strip matches when any word starts one of its name's words: --query walk, --query Lynn pickaxe)"""
    out = []
    for fo in ANIM_CATS[cat]['folders']:
        for p in sorted(glob.glob(os.path.join(lib, fo, '*.png'))):
            m = re.match(r'(.*)_(frames|native)\.png$', os.path.basename(p))
            if not m:
                continue
            name = m.group(1)
            if words:
                toks = [t for t in re.split(r'[_\s\-()]+', name.lower()) if t]
                if not any(t.startswith(w.lower()) for w in words for t in toks):
                    continue
            out.append((os.path.relpath(p, lib), name))
    return out


def anim_frames(lib, rel):
    """a strip's frame count and frame width, from the library's analysis of its original GIF (None, None if unknown)"""
    if lib not in _META:
        p = os.path.join(lib, '_meta', 'analysis.json')
        _META[lib] = json.load(open(p)) if os.path.exists(p) else {}
    v = _META[lib].get(re.sub(r'_(frames|native)\.png$', '.gif', rel))
    return (v.get('frames'), v.get('w')) if v else (None, None)


def load_strip(lib, rel, cat):
    """an animation strip ready to show: cut to its opaque rows only (its frames keep their places across), or None when its
    height is outside the category's range"""
    a = load_rgba(os.path.join(lib, rel))
    ys = np.nonzero((a[..., 3] >= 128).any(1))[0]
    if not len(ys):
        return None
    a = a[ys.min():ys.max() + 1]
    lo, hi = ANIM_CATS[cat]['h']
    return a if lo <= a.shape[0] <= hi else None


def load_piece(lib, rel, cat):
    """a library piece ready to measure: trimmed to its opaque box; a floor or wall swatch cut to one repeating tile.
    Returns the RGBA array or None when it does not fit the category (size, a strip, a non-repeating swatch)."""
    a = load_rgba(os.path.join(lib, rel))
    C = CATS[cat]
    if C.get('tile'):
        # a floor or wall swatch: fully opaque; measured on one 96 x 96 patch (or its whole if smaller) so rates compare
        if (a[..., 3] < 255).any() or min(a.shape[:2]) < 48:
            return None
        t = periodic_tile(a)
        a = t[0] if t is not None and min(t[1]) >= 16 else a[:96, :96]
        return a
    else:
        a = trim(a)
        if (a[..., 3] >= 128).all() and cat not in ('ui_icon',):
            return None                                       # a framed card or a screenshot, not a sprite
    h, w = a.shape[:2]
    if not (C['w'][0] <= w <= C['w'][1] and C['h'][0] <= h <= C['h'][1]):
        return None
    if w > 3.2 * h or h > 4.5 * w:
        return None
    if soft_blended(a):
        return None
    return a


def soft_blended(a):
    """True for a resampled or soft-blended picture (many colours used by one or two pixels each): the wiki's smoothed
    resizes and the busts' soft blush overlays. Left out of the measuring, as they are not clean pixel art."""
    op = a[..., 3] >= 128
    rgb = a[..., :3][op].astype(np.int32)
    _, c = np.unique((rgb[:, 0] << 16) | (rgb[:, 1] << 8) | rgb[:, 2], return_counts=True)
    return len(c) >= 40 and (c <= 2).mean() >= 0.45


def base_name(name):
    """a piece's family name, so samples spread over different designs: drops season, expression, facing and stage tags"""
    n = re.sub(r'^(Spring|Summer|Fall|Winter|Swimsuit|Wedding|Halloween|Witherball)_Bust_', '', name)
    n = re.sub(r'-(default|annoyed|blushing|laughing|sad|smirk)$', '', n)
    n = re.sub(r'_(F|B|L|R|0|4|8|12)$', '', n)
    n = re.sub(r'_stages_\d+$', '', n)
    n = re.sub(r'_display$', '', n)
    return n


def guard_out(path):
    """refuse to write a picture holding Sun Haven pixels inside the git repo, except under a gitignored judge/ folder"""
    p = os.path.abspath(path)
    d = os.path.dirname(p)
    while d and d != os.path.dirname(d):
        if os.path.exists(os.path.join(d, '.git')):
            parts = os.path.relpath(p, d).split(os.sep)
            if 'judge' not in parts:
                raise SystemExit(f'refusing to write {path}: Sun Haven pixels may live only in the scratchpad or a gitignored '
                                 f'judge/ folder, never in the repo')
            return p
        d = os.path.dirname(d)
    return p


def load_targets(path=TARGETS):
    return json.load(open(path))
