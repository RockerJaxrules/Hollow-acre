#!/usr/bin/env python3
"""Check every 2x sheet in 2d/spr/hd/ and write 2d/spr/hd/index.json, the list the game reads with ?hd=1 (see PIPELINE.md).

    python3 hd_index.py            check and write the index
    python3 hd_index.py --check    check only (exit 1 on an error)
    python3 hd_index.py --dir D    index the sheets in folder D instead of spr/hd (a test stub: pl2_stub.py); its entries still
                                   name spr/hd/..., where the test serves them

For each spr/hd/<name>.png it finds the 1x sprite <name> (spr/lpc/<name>, spr/lpc/pl/<name>, or spr/lpc/objects.json) and checks:
  - the sheet is exactly twice the 1x sheet each way (so every frame is exactly twice the 1x frame, anchor included);
  - which rows are drawn: a row counts only when every frame the 1x row has is drawn, so no frame can go missing in the game;
  - the feet sit where the 1x feet do (the lowest solid pixel of each frame within 2 px of twice the 1x one);
  - soft pixels (alpha other than 0 and 255) and, for player layers, colours outside the layer's 1x palette (those can't be
    recoloured by the character maker): warnings.
For each player layer it also writes spr/hd/pack/<name>.png, the packed copy the game loads (see pack() below).
A sheet for one body is the layer's name plus _f or _m (pl_base_f, pl_top_shirt_m): it is checked against the layer without the
suffix and listed with "of" naming it. An optional spr/hd/<name>.json beside the sheet adds fields to its entry, e.g.
{"placeholder": true, "note": "..."}; for a sprite
the game makes at runtime (no 1x file), it must give "fw" and "fh" (the 2x frame size).

The player sheet v2 (PIPELINE.md §10): spr/hd/pl2.json is the clip table, copied into the index as "pl2", with each v2 sheet
(pl2_<layer>[_<group>]_<m|f>, pl2_tool_<kind>_<m|f>) listed under pl2.sheets with its packed copy. Each is checked against the
table: its size, and every frame of every clip in every facing drawn (a tool frame in the part its depth names); a beard
(pl2_beard_*) may leave a frame facing N empty, as the head hides it from behind (UNSEEN)."""
import json, math, os, sys
import numpy as np
from PIL import Image

D2 = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
HD = os.path.join(D2, 'spr', 'hd')
LPC = os.path.join(D2, 'spr', 'lpc')
ROWS_PL = 29                          # the player's sheets: 9 frames of 48x64, 29 rows (tool sheets hold only rows 12-15)
_objs = None


def one_x(name):
    """(png path, fw, fh) of the 1x sprite, or None."""
    global _objs
    for d in (LPC, os.path.join(LPC, 'pl')):
        p = os.path.join(d, name + '.png')
        if os.path.exists(p):
            j = os.path.join(d, name + '.json')
            m = json.load(open(j)) if os.path.exists(j) else {}
            if name.startswith('pl_'):
                return p, 48, 64
            if 'fw' in m:
                return p, m['fw'], m['fh']
            w, h = Image.open(p).size
            return p, w, h
    if _objs is None:
        _objs = json.load(open(os.path.join(LPC, 'objects.json')))
    m = _objs.get(name)
    if m and m.get('src', '').endswith('.png') and os.path.exists(os.path.join(D2, m['src'])):
        return os.path.join(D2, m['src']), m['fw'], m['fh']
    return None


def rgba(p):
    return np.array(Image.open(p).convert('RGBA'))


# ---- the colours a player layer may use: each recolourable slot's five ramp steps (rampRGB) and their outlines (outlineRGB),
# worked out exactly as custom.js does, from the slot base colours in wardrobe378.js (WD_BASE) and custom.js (SHIRT_BASES)
def _hsv(c):
    r, g, b = (v / 255 for v in c)
    mx, mn = max(r, g, b), min(r, g, b)
    d = mx - mn
    h = 0.0
    if d:
        h = ((g - b) / d) % 6 if mx == r else (b - r) / d + 2 if mx == g else (r - g) / d + 4
        h *= 60
        if h < 0:
            h += 360
    return h, (d / mx if mx else 0), mx


def _rgb(h, s, v):
    c = v * s
    x = c * (1 - abs((h / 60) % 2 - 1))
    m = v - c
    r, g, b = [(c, x, 0), (x, c, 0), (0, c, x), (0, x, c), (x, 0, c), (c, 0, x)][min(5, int(h // 60))]
    return tuple(int((q + m) * 255 + .5) for q in (r, g, b))


def _toward(h, t, a):
    d = ((t - h + 540) % 360) - 180
    return t if abs(d) < a else (h + (1 if d > 0 else -1) * a + 360) % 360


def ramp(c):
    h, s, v = _hsv(c)
    cl = lambda x: max(0.0, min(1.0, x))
    mk = lambda t, a, ks, kv, add: _rgb(_toward(h, t, a), cl(s * ks + (.04 if ks > 1 else 0)), cl(v * kv + add))
    return [mk(265, 26, 1.22, .3, 0), mk(265, 16, 1.14, .56, 0), mk(265, 7, 1.06, .79, 0), tuple(c), mk(55, 12, .78, 1.1, .07)]


def outline(c):
    h, s, v = _hsv(c)
    return _rgb(_toward(h, 250, 30), max(0.0, min(1.0, s * 1.15 + .15)), max(.07, v * .26))


def _slots():
    import re
    src = open(os.path.join(D2, 'src', 'wardrobe378.js')).read()
    blk = src[src.index('const WD_BASE={'):]
    blk = blk[:blk.index('};')]
    slots = re.findall(r"(\w+):'#([0-9a-fA-F]{6})'", blk)
    cus = open(os.path.join(D2, 'src', 'custom.js')).read()
    shirt = re.findall(r"'#([0-9a-fA-F]{6})'", cus[cus.index('const SHIRT_BASES='):].split(';')[0])
    return slots + [(f'top_phase{i}', h) for i, h in enumerate(shirt)]


def slot_colours():
    out = set()
    for _, h in _slots():
        R = ramp(tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)))
        out |= set(R) | {outline(x) for x in R}
    return out


def ramps():
    slots = _slots()
    hx = lambda c: '#%02x%02x%02x' % c
    print('slot          deep     shadow   mid      base     light    | outlines of the same five')
    for name, h in slots:
        c = tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
        R = ramp(c)
        print(f'{name:13s} ' + ' '.join(hx(x) for x in R) + ' | ' + ' '.join(hx(outline(x)) for x in R))
    print('\nthe v2 keys (ramp2 of each slot base; the eye keeps the ramp above)\nslot          kind   outline  deep     shadow   base     light    highlight')
    for name, h in slots:
        if kind2(name):
            print(f'{name:13s} {kind2(name):6s} ' + ' '.join(hx(x) for x in ramp2(tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)), kind2(name))))


# ---- the player sheet v2's ramps: wardrobe378.js rampV2 and wdRamp2, the same numbers (see the note there). Style 2's six steps,
# outline, deep, shadow, base, light, highlight, fitted to the approved sample's palettes (style2x.py S2). A v2 layer is keyed either in
# ramp2(slot base, kind2(slot)) (all six steps; it shows the default look as is) or, as the first v2 sheets were, in today's ramp
# (pl2x.style_ramp); the game maps both to ramp2 of the chosen colour, the default colour too. The eye slot keeps today's ramp.
R2 = {'skin': [[16, .432, .18], [11, .288, .655], [8, .155, .85], [6, .775, 1.45, .04], [10, .56, 2.6, .08]],
      'hair': [[14, .87, .18], [7, .975, .45], [3.5, 1, .71], [4, .985, 1.54, .07], [7.5, .88, 2.63, .2]],
      'cloth': [[21, .975, .21], [6.5, 1, .49], [3, 1.01, .745], [3, .94, 1.47, .05], [5.5, .82, 2.06, .12]]}
KIND2 = {'skin': 'skin', 'hand': 'skin', 'wrist': 'skin', 'ankle': 'skin', 'shin': 'skin', 'knee': 'skin', 'hair': 'hair', 'brow': 'hair'}


def kind2(slot):
    """a slot's v2 ramp kind (None: the eye, which keeps today's ramp)"""
    return None if slot == 'eye' else KIND2.get(slot, 'cloth')


def _ramp2(c, kind):
    P, cl = R2.get(kind, R2['cloth']), (lambda x: max(0.0, min(1.0, x)))
    h, s, v = _hsv(c)
    f = 1
    if kind == 'skin':
        f = .35 + .65 * cl((v - .3) / .6)
        c = _rgb(_toward(h, 0, 6 * f), cl(s + .41 * s * (1 - s) * f), cl(v * (1 + .025 * f)))
        h, s, v = _hsv(c)
    # the hair's light steps: a near-black's sheen cool, blue-grey instead of a warm brown (all of it at value .12 and under, none
    # from .22), and a hot red's a little calmer (hue under 40 or over 350: up to 22% less saturated from saturation .68 to .88)
    co = cl((0.22 - v) / 0.1) if kind == 'hair' else 0
    wa = cl((s - 0.68) / 0.2) if kind == 'hair' and (h < 40 or h > 350) else 0

    def lit(p, i):
        hh, ss, vv = _toward(h, 55, p[0]), cl(s * p[1]), cl(max(1 - (1 - v) ** p[2], v + p[3]))
        if co:
            hh = _toward(hh, 215, 180 * co); ss = ss * (1 - co) + co * (0.16 if i == 3 else 0.2); vv = cl(vv + co * (0.03 if i == 3 else 0.08))
        if wa:
            ss *= 1 - 0.22 * wa
        return _rgb(hh, ss, vv)
    # and its dark steps on a golden hue (35 to 80, not grey) turned toward a warm brown: a blonde's shadow is a darker blonde, not olive
    wb = kind == 'hair' and 35 <= h <= 80 and s > 0.25

    def dark(p, i):
        hh, ss = _toward(h, 265, p[0] * f), cl(s + (1 - s) * p[1] * f if kind == 'skin' else s * p[1])
        if wb:
            hh = _toward(hh, 30, [16, 12, 8][i]); ss = cl(ss * 1.1)
        return _rgb(hh, ss, cl(v * (p[2] + (0.1 if wb and i == 2 else 0))))   # (a blonde's first dark step a notch lighter: on the long
        # styles' lower lengths it dropped so far it read as an ombre dye)
    R = [dark(p, i) if i < 3 else lit(p, i) for i, p in enumerate(P)]
    return [R[0], R[1], R[2], tuple(c), R[3], R[4]]


# ---- the hair's v2 ramp (PIPELINE 10.6c, the coordinator's ruling 1 after batch 5 round 1; wardrobe378.js hairV2, the same numbers
# and the same order of operations, so the two agree to the unit): Sun Haven's measured hair steps (sh/ramps.json, ramps.structure
# ('hair')) on the chosen colour, worked in L* (CIE Lab), from a violet-dark deep step to a near-white cream shine, and the outline a
# dark of the hair's own colour at L* about 11.5, 8 at least (browns near Sun Haven's #2e1a01), not near-black. Steps under the base: a share of
# its L* (deep .473, shadow .788), at most 6 and 5 under the step above; over it a share of the headroom (light .161, shine .636);
# chroma x .689, .827, 1.084, 1.063 of the base's; the darks turn toward violet (Lab hue 305, 24 and 12 degrees at most), the lights
# toward warm yellow (85, 10 and 16), as ramps.make_ramp. The base is the chosen colour; a near-black is lifted (to 20 + a quarter of
# its L*: Sun Haven's black hair has its base near L* 27) and its shine softened (a cream crescent on black read as grey hair), a near-
# white lowered to 88; a grey leans (violet darks, warm lights, a near-black's cool: a blue-grey sheen); a hot red's light is calmer
# (up to 28% less chroma from C* 40 to 60). A chroma sRGB cannot show is cut back at the same L* and hue.
HAIR2 = {'rd': .473, 'rs': .788, 'rl': .161, 'rh': .636, 'cd': .689, 'cs': .827, 'cl': 1.084, 'ch': 1.063}
_WP = (0.95047, 1.0, 1.08883)
_M = ((0.4124564, 0.3575761, 0.1804375), (0.2126729, 0.7151522, 0.0721750), (0.0193339, 0.1191920, 0.9503041))
_MI = ((3.2404542, -1.5371385, -0.4985314), (-0.9692660, 1.8760108, 0.0415560), (0.0556434, -0.2040259, 1.0572252))
_E3, _K3 = 216 / 24389, 24389 / 27


def _lch(c):
    """sRGB 0-255 -> (L*, C*, hue degrees), D65"""
    li = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in (q / 255 for q in c)]
    f = []
    for i in range(3):
        t = (_M[i][0] * li[0] + _M[i][1] * li[1] + _M[i][2] * li[2]) / _WP[i]
        f.append(t ** (1 / 3) if t > _E3 else (_K3 * t + 16) / 116)
    a, b = 500 * (f[0] - f[1]), 200 * (f[1] - f[2])
    h = math.atan2(b, a) * (180 / math.pi)
    return 116 * f[1] - 16, math.sqrt(a * a + b * b), h + 360 if h < 0 else h


def _lin(L, C, h):
    r = h * (math.pi / 180)
    fy = (L + 16) / 116
    fx, fz = fy + C * math.cos(r) / 500, fy - C * math.sin(r) / 200
    xyz = [(q * q * q if q * q * q > _E3 else (116 * q - 16) / _K3) * _WP[i] for i, q in enumerate((fx, fy, fz))]
    return [_MI[i][0] * xyz[0] + _MI[i][1] * xyz[1] + _MI[i][2] * xyz[2] for i in range(3)]


def _lch_rgb(L, C, h):
    q = _lin(L, C, h)
    if min(q) < 0 or max(q) > 1:
        lo, hi = 0.0, C
        for _ in range(20):
            mid = (lo + hi) / 2
            q2 = _lin(L, mid, h)
            if min(q2) < 0 or max(q2) > 1:
                hi = mid
            else:
                lo = mid
        q = _lin(L, lo, h)
    out = []
    for v in q:
        v = max(0.0, min(1.0, v))
        v = 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055
        out.append(int(v * 255 + 0.5))
    return tuple(out)


def _hair2(c):
    P, cl = HAIR2, (lambda x: max(0.0, min(1.0, x)))
    L, C, h = _lch(c)
    base = tuple(c)
    L2 = min(max(L, 20 + 0.25 * L), 88.0)
    if L2 != L:
        L = L2
        base = _lch_rgb(L, C, h)
    Ls = min(L * P['rs'], L - 6)
    Ld = min(L * P['rd'], Ls - 5)
    Lo = min(11.5, max(8.0, Ld - 3.5))
    dk = cl((L - 20) / 12)
    Ll = max(min(L + (100 - L) * P['rl'], 91.0), L + 7)
    Lh = min(97.0, max(L + (100 - L) * P['rh'] * (0.62 + 0.38 * dk), Ll + 8))
    hot = cl((C - 40) / 20) if (h < 70 or h > 340) else 0.0
    Cd, Cs, Cl, Ch = C * P['cd'], C * P['cs'], C * P['cl'] * (1 - 0.28 * hot), C * P['ch']
    hd, hs, hl, hh = _toward(h, 305, 24), _toward(h, 305, 12), _toward(h, 85, 10), _toward(h, 85, 16)
    if C < 8:
        cool = L < 30
        Cd, Cs, Cl, Ch = max(Cd, 5.0), max(Cs, 3.5), max(Cl, 4.0 if cool else 3.0), max(Ch, 6.0 if cool else 4.0)
        hd = hs = 305.0
        hl = hh = 250.0 if cool else 85.0
    Co, ho = max(min(C * 0.75, 18.0), 4.0), (_toward(h, 85, 15) if C >= 8 else 70.0)
    return [_lch_rgb(Lo, Co, ho), _lch_rgb(Ld, Cd, hd), _lch_rgb(Ls, Cs, hs), base, _lch_rgb(Ll, Cl, hl), _lch_rgb(Lh, Ch, hh)]


def ramp2(c, kind):
    """the v2 ramp of colour c (an (r, g, b)) for kind 'skin', 'hair' or 'cloth': readable at every colour, as wdRamp (a near-black
    lifted until its deep step parts from its base, a near-white lowered until its light shows). The hair's is _hair2 (above)."""
    if kind == 'hair':
        return _hair2(tuple(c))
    return ramp2_v1(c, kind)


def ramp2_v1(c, kind):
    """the first v2 ramp (the HSV steps of R2): the skin's and the cloth's, and the hair's until batch 5 (every hair sheet drawn
    before then is in its keys, which keys2 keeps)"""
    lum = lambda q: .299 * q[0] + .587 * q[1] + .114 * q[2]
    R = _ramp2(c, kind)
    h, s, v = _hsv(c)
    g = 0
    while g < 60 and v < 1 and lum(R[3]) - lum(R[1]) < 12:
        g += 1
        v = min(1, v + .01)
        R = _ramp2(_rgb(h, s, v), kind)
    g = 0
    while g < 60 and v > 0 and lum(R[4]) - lum(R[3]) < 8:
        g += 1
        v = max(0, v - .01)
        R = _ramp2(_rgb(h, s, v), kind)
    return R


def keys2(c, kind):
    """a slot's v2 keys, each (colour, step): today's ramp as pl2x.style_ramp keys it (its base's outline; shadow, mid, base, light;
    the deep step for the brows), for the hair kind the first v2 hair ramp's six (ramp2_v1: every hair, beard and brow drawn before
    batch 5 is in them, so it takes the new ramp with no re-render), and the slot's own ramp2"""
    f = ramp(c)
    old = [(x, i) for i, x in enumerate(ramp2_v1(c, kind))] if kind == 'hair' else []
    return [(outline(f[3]), 0), (f[0], 1), (f[1], 1), (f[2], 2), (f[3], 3), (f[4], 4)] + old + [(x, i) for i, x in enumerate(ramp2(c, kind))]


def slot_keys2():
    out = set()
    for n, h in _slots():
        if kind2(n):
            out |= {k for k, _ in keys2(tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)), kind2(n))}
    return out


# ---- the packed copy the game loads for a player layer: each row's frames cropped to the box all of that row's frames fit in,
# laid side by side, the rows stacked (spr/hd/pack/<name>.png, made here: never edit it). The game puts the full rows back
# together while composing, so a hair sheet decodes to about a tenth of its full size. The full sheet stays the art.
PACK = os.path.join(HD, 'pack')


def pack(n, a, FW, FH, rows, row0, write=True, cols=None):
    """cols: {row: frames}, for sheets whose rows have fewer frames than the sheet is wide (the v2 move group): only those are kept."""
    strips, box, ay = [], {}, 0
    for r in rows:
        band = a[(r - row0) * FH:(r - row0 + 1) * FH]
        if cols:
            band = band[:, :cols[r] * FW]
        fr = band[..., 3].reshape(FH, band.shape[1] // FW, FW).any(axis=1)
        ys, xs = np.nonzero(fr.any(axis=1))[0], np.nonzero(fr.any(axis=0))[0]
        if not len(ys):
            continue
        x0, y0, w, h = int(xs.min()), int(ys.min()), int(xs.max() - xs.min() + 1), int(ys.max() - ys.min() + 1)
        strip = np.concatenate([band[y0:y0 + h, c * FW + x0:c * FW + x0 + w] for c in range(band.shape[1] // FW)], axis=1)
        strips.append(strip)
        box[str(r)] = [x0, y0, w, h, ay]
        ay += h
    W = max(s_.shape[1] for s_ in strips)
    out = np.zeros((ay, W, 4), np.uint8)
    y = 0
    for s_ in strips:
        out[y:y + s_.shape[0], :s_.shape[1]] = s_
        y += s_.shape[0]
    if write:
        os.makedirs(PACK, exist_ok=True)
        Image.fromarray(out).save(os.path.join(PACK, n + '.png'), optimize=True)
    return {'src': f'spr/hd/pack/{n}.png', 'box': box}


# ---- the player sheet v2 (PIPELINE.md §10)
UNSEEN = {'N': ('beard_', 'glasses_', 'acc_clothmask'), 'W': ('glasses_monocle',), 'E': ('acc_flower',), '*': ('acc_choker', 'acc_necklace')}   # facing -> layers that may leave a frame empty there: from behind the head hides a beard (P1f; only a full
# beard's sides could show past the jaw, and the raised shoulders and the hands hide even those in some frames; side on the monocle, on the right eye,
# shows only facing E, and the flower, over the left ear, only facing W)
# (P1g batch 6) from behind the head hides a face piece with no strap (most glasses, the cloth mask); '*', any facing: the small neck pieces, which
# the bowed head, the hands at the face or the swinging near arm (side on, the chain on the chest's front) hide wholly in some frames; clothes2's
# cloth-fit and acc2's anchor check prove every frame is the rig's own cut


def pl2_name(n, tab):
    """('layer', layer, group, body) or ('tool', kind, clip, body) for a v2 sheet's name, or a reason it is not one."""
    if n[-2:] not in ('_m', '_f'):
        return f'{n}: a v2 sheet names its body (_m or _f)'
    body, s = n[-1], n[4:-2]
    if s.startswith('tool_'):
        kind = s[5:]
        clip = kind if kind in tab['clips'] and tab['clips'][kind].get('tool') else 'strike'
        if clip not in tab['clips']:
            return f'{n}: no clip {clip} in pl2.json'
        return ('tool', kind, clip, body)
    for g in tab['groups']:
        if g != 'move' and s.endswith('_' + g):
            return ('layer', s[:-len(g) - 1], g, body)
    return ('layer', s, 'move', body)


def pl2_index(errs, warns, check):
    """The v2 entry of the index: pl2.json, and its sheets (each checked against it)."""
    pj = os.path.join(HD, 'pl2.json')
    names = sorted(f[:-4] for f in os.listdir(HD) if f.endswith('.png') and f.startswith('pl2_')) if os.path.isdir(HD) else []
    if not os.path.exists(pj):
        if names:
            errs.append(f'{len(names)} v2 sheet(s) ({names[0]}, ...) but no spr/hd/pl2.json, the clip table they follow')
        return None
    tab = json.load(open(pj))
    F, fr, tl = tab.get('facings'), tab.get('frame', {}), tab.get('tool', {})
    if tab.get('v') != 2 or F != ['S', 'W', 'N', 'E'] or not fr.get('fw') or not tl.get('fw'):
        errs.append('pl2.json: v must be 2, facings S W N E, and the frame and tool sizes given')
        return None
    nF = len(F)
    for c, C in tab['clips'].items():
        if C.get('group') not in tab['groups'] or c not in tab['groups'][C['group']]:
            errs.append(f'pl2.json: clip {c} is not in its group')
        if len(C.get('ms', [])) != C.get('n'):
            errs.append(f'pl2.json: clip {c} has {C.get("n")} frames but {len(C.get("ms", []))} timings')
        for k in ('hit', 'hold', 'blink'):
            if k in C and not 0 <= C[k] < C['n']:
                errs.append(f'pl2.json: clip {c}: {k} {C[k]} is not one of its frames')
    gsize = {}
    for g, cl in tab['groups'].items():
        gsize[g] = (max(tab['clips'][c]['n'] for c in cl), max(tab['clips'][c]['row'] + nF for c in cl))
    sheets, bodies = {}, set()
    for n in names:
        p = pl2_name(n, tab)
        if isinstance(p, str):
            errs.append(p)
            continue
        a = rgba(os.path.join(HD, n + '.png'))
        H2, W2 = a.shape[:2]
        what, x, y, body = p
        pts = tab.get('points', {}).get(body, {})
        if what == 'tool':
            C = tab['clips'][y]
            FW, FH, want = tl['fw'], tl['fh'], (C['n'] * tl['fw'], 2 * nF * tl['fh'])
            clips = [y]
        else:
            FW, FH = fr['fw'], fr['fh']
            want = (gsize[y][0] * FW, gsize[y][1] * FH)
            clips = tab['groups'][y]
        if (W2, H2) != want:
            errs.append(f'{n}: the sheet is {W2}x{H2}; pl2.json makes it {want[0]}x{want[1]}')
            continue
        # the facing check (§10.7): a clip counts only when every frame of it is drawn in all four facings. One not begun is left
        # out (the game draws today's art for it); one begun but missing a facing or a frame fails.
        done, cols = [], {}
        for c in clips:
            C = tab['clips'][c]
            bad, any_ = [], False
            for i, f_ in enumerate(F):
                P = pts.get(c, {}).get(f_)
                for f in range(C['n']):
                    cell = lambda r: bool(a[r * FH:(r + 1) * FH, f * FW:(f + 1) * FW, 3].any())
                    if what == 'layer':
                        if cell(C['row'] + i):
                            any_ = True
                        elif not x.startswith(UNSEEN.get(f_, ()) + UNSEEN.get('*', ())):
                            bad.append(f'{f_} {f}')
                        continue
                    d = (P[f].get('depths', {}).get(x, P[f].get('depth', '')) if what == 'tool' else P[f].get('depth', '')) if P and f < len(P) else None   # (the strike: each weapon's own depth)
                    back, front = cell(i), cell(nF + i)
                    any_ = any_ or back or front
                    if d is None:
                        bad.append(f'{f_} {f} (no depth in pl2.json)')
                    elif (d in ('back', 'both') and not back) or (d in ('front', 'both') and not front):
                        bad.append(f'{f_} {f} ({d})')
                    elif (back and d not in ('back', 'both')) or (front and d not in ('front', 'both')):
                        warns.append(f'{n}: {c} {f_} frame {f} has art in a part its depth ({d or "none"}) leaves out')
            if not any_:
                warns.append(f'{n}: {c} is not drawn yet, so the game draws today\'s art for it')
            elif bad:
                errs.append(f'{n}: {c} is missing {len(bad)} frame(s) (every facing and frame must be drawn): ' + ', '.join(bad[:6]))
            else:
                done.append(c)
                for i in range(nF):
                    if what == 'layer':
                        cols[C['row'] + i] = C['n']
                    else:
                        cols[i], cols[nF + i] = C['n'], C['n']
        if not done:
            continue
        soft = int(((a[..., 3] > 0) & (a[..., 3] < 255)).sum())
        if soft:
            warns.append(f'{n}: {soft} soft (semi-transparent) pixels')
        if what == 'layer':
            fixed = {tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in tab.get('fixed', [])}
            off = {tuple(c) for c in a[a[..., 3] > 0][:, :3]} - slot_colours() - slot_keys2() - fixed
            if off:
                warns.append(f'{n}: {len(off)} colours in no slot\'s ramp (the character maker cannot recolour them): '
                             + ', '.join('#%02x%02x%02x' % c for c in sorted(off)[:6]))
        rows = sorted(cols)
        e = {'src': f'spr/hd/{n}.png', 'fw': FW, 'fh': FH, 'body': body, 'clips': done,
             'pack': pack(n, a, FW, FH, rows, 0, write=not check, cols=cols)}
        e.update({'kind': x, 'clip': y} if what == 'tool' else {'layer': x, 'group': y})
        sheets[n] = e
        for c in done:
            bodies.add((body, c))
    for b, c in sorted(bodies):
        C = tab['clips'][c]
        for f_ in F:
            P = tab.get('points', {}).get(b, {}).get(c, {}).get(f_)
            if not P or len(P) != C['n'] or any('hand' not in q for q in P):
                errs.append(f'pl2.json: no hands for the {"female" if b == "f" else "male"} body, {c} facing {f_} (each frame)')
                break
    out = dict(tab)
    out['sheets'] = sheets
    print(f'v2: {len(sheets)} sheet(s) of {len(names)} ok')
    return out


def main():
    global HD, PACK
    if '--ramps' in sys.argv:
        return ramps()
    if '--dir' in sys.argv:
        HD = os.path.abspath(sys.argv[sys.argv.index('--dir') + 1])
        PACK = os.path.join(HD, 'pack')
    check = '--check' in sys.argv
    errs, warns, index = [], [], {}
    names = sorted(f[:-4] for f in os.listdir(HD) if f.endswith('.png') and not f.startswith('pl2_')) if os.path.isdir(HD) else []
    for n in names:
        side = os.path.join(HD, n + '.json')
        extra = json.load(open(side)) if os.path.exists(side) else {}
        a2 = rgba(os.path.join(HD, n + '.png'))
        H2, W2 = a2.shape[:2]
        ox = one_x(n)
        of = extra.get('of')
        if not ox and not of and n[-2:] in ('_f', '_m') and one_x(n[:-2]):
            of = n[:-2]                   # a body's own sheet: pl_base_f is the female body's 2x pl_base
        if not ox and of:
            ox = one_x(of)
        if ox:
            p1, fw, fh = ox
            a1 = rgba(p1)
            H1, W1 = a1.shape[:2]
            if (W2, H2) != (W1 * 2, H1 * 2):
                errs.append(f'{n}: the sheet is {W2}x{H2}; it must be exactly twice the 1x sheet, {W1*2}x{H1*2}')
                continue
        elif 'fw' in extra and 'fh' in extra:
            a1, fw, fh = None, extra['fw'] // 2, extra['fh'] // 2
        else:
            errs.append(f'{n}: no 1x sprite of that name (spr/lpc, spr/lpc/pl or objects.json) and no fw/fh in {n}.json')
            continue
        FW, FH = fw * 2, fh * 2
        if W2 % FW or H2 % FH:
            errs.append(f'{n}: {W2}x{H2} is not a whole number of {FW}x{FH} frames')
            continue
        row0 = 12 if n.startswith('pl_') and a1 is not None and a1.shape[0] < ROWS_PL * 64 else 0
        rows, partial = [], []
        for r in range(H2 // FH):
            drawn = need = 0
            feet = []
            for c in range(W2 // FW):
                f2 = a2[r * FH:(r + 1) * FH, c * FW:(c + 1) * FW, 3]
                has1 = True if a1 is None else bool(a1[r * fh:(r + 1) * fh, c * fw:(c + 1) * fw, 3].any())
                if not has1:
                    continue
                need += 1
                if f2.any():
                    drawn += 1
                    if a1 is not None:
                        y1 = np.nonzero(a1[r * fh:(r + 1) * fh, c * fw:(c + 1) * fw, 3].any(axis=1))[0].max()
                        y2 = np.nonzero(f2.any(axis=1))[0].max()
                        if y1 >= fh * .85 and abs(y2 - (2 * y1 + 1)) > 2:   # (only where the 1x frame reaches the feet)
                            feet.append(f'frame {c}: lowest pixel {y2}, the 1x frame says {2*y1+1}')
            if drawn and drawn == need:
                rows.append(r + row0)
                if feet:
                    warns.append(f'{n} row {r+row0}: the feet move ({"; ".join(feet[:3])})')
            elif drawn:
                partial.append(r + row0)
        if partial:
            warns.append(f'{n}: rows {partial} are only partly drawn, so the game keeps them 1x until every frame is drawn')
        soft = int(((a2[..., 3] > 0) & (a2[..., 3] < 255)).sum())
        if soft:
            warns.append(f'{n}: {soft} soft (semi-transparent) pixels; keep edges solid unless it is glass, gauze or a soft shadow')
        if n.startswith('pl_') and a1 is not None:
            pal1 = {tuple(c) for c in a1[a1[..., 3] > 0][:, :3]} | slot_colours()
            pal2 = {tuple(c) for c in a2[a2[..., 3] > 0][:, :3]}
            off = pal2 - pal1
            if off:
                warns.append(f'{n}: {len(off)} colours neither in the 1x layer nor in any slot\'s ramp (the character maker cannot recolour them): '
                             + ', '.join('#%02x%02x%02x' % c for c in sorted(off)[:6]))
        if not rows:
            warns.append(f'{n}: no complete row yet, so nothing of it is drawn')
        e = {'src': f'spr/hd/{n}.png', 'scale': 2, 'fw': FW, 'fh': FH, 'rows': rows}
        if of:
            e['of'] = of
        if row0:
            e['row0'] = row0
        e.update({k: v for k, v in extra.items() if k not in ('src', 'scale', 'rows', 'row0')})
        if n.startswith('pl_') and rows:
            e['pack'] = pack(n, a2, FW, FH, rows, row0, write=not check)
        index[n] = e
    v2 = pl2_index(errs, warns, check)
    if v2:
        index['pl2'] = v2
    for w in warns:
        print('warning:', w)
    for e in errs:
        print('ERROR:', e)
    print(f'{len(index)} sheet(s) ok, {len(errs)} error(s), {len(warns)} warning(s)')
    if not check and os.path.isdir(HD):
        with open(os.path.join(HD, 'index.json'), 'w') as f:
            json.dump(index, f, indent=1, sort_keys=True)
            f.write('\n')
        print('wrote spr/hd/index.json and the packed layers in spr/hd/pack/')
        # packed copies of sheets no longer listed go
        if os.path.isdir(PACK):
            for f in os.listdir(PACK):
                if f.endswith('.png') and f[:-4] not in index and f[:-4] not in (v2 or {}).get('sheets', {}):
                    os.remove(os.path.join(PACK, f))
    sys.exit(1 if errs else 0)


if __name__ == '__main__':
    main()
