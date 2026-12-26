#!/usr/bin/env python3
"""faces.py: her fear faces and HUD head (P1 B9; the overlays are hand-typed in faces_f.py).

    python3 -I faces.py check            her locks 0 px, every overlay in her letters and inside her face, every state
                                         lint clean and inside the game's cuts, the tiers stepping up, and round 4's
                                         rulings measured (the brows one stroke each, the sweat a drop on skin, the t3
                                         and t4 mouths one dark row with dropped corners, the heavy outer lid and the
                                         shrinking iris, the whites ringed in grey, the soft glance, the tears, the
                                         drained pallor, no blink from tier 3, each tier's step), then run on round 3's
                                         and round 2's overlays, which must break them
    python3 -I faces.py view <outdir>    every state at 1x and 4x, and the HUD cut at 1x and 3x
    python3 -I faces.py judge <outdir>   the critic folder (faces_judge.py)

A state is her idle S frame 0 (sample.idle_S, locked/her_r21_idle_S) with a tier's overlays pasted on it ('.' keeps the
face under it). Nothing here draws a pixel: it pastes the typed overlays and checks them.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import sample as SM
import faces_f as FF

PAL = dict(C.PAL['f'], **FF.WATER)  # her palette and the two fixed water colours (sweat and tears)
LOCK_IDLE = os.path.join(HERE, 'locked', 'her_r21_idle_S.png')
LOCK_BLINK = os.path.join(HERE, 'locked', 'her_blink_r2', 'f_idle_S_3.png')
# where a face overlay may change her face: the face's box (the fringe's lower edge over the brows to the chin's row),
# and of her hair only the fringe over the brows (x19-28, y22-25: its tips and the locks' ends that lift from tier 1)
# and, for the sweat alone, the hair round its drop at the shaded temple (x28-31, y23-25); her own letters and the
# water's only
FACE_BOX = (16, 22, 32, 35)          # x0, y0, x1, y1 (exclusive)
BROW_HAIR = (19, 22, 29, 26)
TEMPLE = (28, 23, 32, 26)
LETTERS = set('1234pbwgijoABCDE') | set(FF.WATER)   # (A and E only retyped where unchanged: rows typed whole)
HAIR = set('ABCDEF')
SKIN = set('1234b')
PALE = set('wga')                    # what reads pale in an eye: sclera, glint, water
AXIS = FF.ANC[0]                     # the face's axis (x24)


def base():
    return SM.chars_of(SM.idle_S('f'))


def paste(ch, specs):
    ch = ch.copy()
    for x0, y0, rows in specs:
        C.paste(ch, C.part(rows), x0, y0)
    return ch


def typed(specs):
    """the px a state's overlays type (not '.')"""
    out = set()
    for x0, y0, rows in specs:
        for j, r in enumerate(C.part(rows)):
            for i, c in enumerate(r):
                if c != '.':
                    out.add((x0 + i, y0 + j))
    return out


def state(**kw):
    return paste(base(), FF.tier(**kw))


def rgba(ch):
    return C.render(ch, PAL)


def hud(a, shake=0):
    """the HUD's cut (fearFaceDraw: 19x16 at A[0]-9+shake, A[1]-6) over the box's own fill (#1a120c)"""
    x, y, w, h = FF.HUD_CUT
    x += shake
    im = Image.new('RGBA', (w, h), (26, 18, 12, 255))
    im.alpha_composite(Image.fromarray(np.ascontiguousarray(a[y:y + h, x:x + w]), 'RGBA'))
    return np.array(im)


def all_states(tierf=None):
    """{name: (letters, typed px)} for every sprite and HUD state (the HUD's t0 is its neutral face; the sprite's tier 0
    is her own); tierf: another round's tier function (faces_f.tier_r2) for the same states"""
    tierf = tierf or FF.tier
    out = {}
    for n, kw in FF.HUD_STATES + FF.SPRITE_STATES:
        sp = tierf(**kw)
        out[n] = (paste(base(), sp), typed(sp))
    return out


def brows(ch, b):
    """the brow px (the hair's deep B or the lash's dark o on the forehead, y22-26, where her face has another letter), left
    and right of the axis"""
    px = [(x, y) for y in range(22, 27) for x in range(19, 30) if ch[y, x] in 'Bo' and b[y, x] != ch[y, x]]
    return [p for p in px if p[0] < AXIS], [p for p in px if p[0] > AXIS]


def gluma(ch):
    """her face rendered in grey (luma per px)"""
    return C.grey(rgba(ch))[..., 0].astype(int)


def rulings(st, b, tierf):
    """round 4's rulings (with round 3's that still hold), measured on every state: a list of (rule, problem); the
    measures are printed"""
    bad = []
    H, W = b.shape
    say = lambda rule, msg: bad.append((rule, msg))

    def nb8(x, y):
        return [(x + i, y + j) for j in (-1, 0, 1) for i in (-1, 0, 1) if (i or j) and 0 <= x + i < W and 0 <= y + j < H]

    def nb4(x, y):
        return [(x + i, y + j) for i, j in ((-1, 0), (1, 0), (0, -1), (0, 1))]
    for n, (ch, ty) in st.items():
        chg = ch != b
        # ---- the mouth (y32-34, x21-28): never the outline's brown or a hair letter; its dark (1) never beside the
        # outline or the hair, never on the chin's row, never over a chin shadow it did not type itself
        for y in range(32, 35):
            for x in range(21, 29):
                if not chg[y, x]:
                    continue
                if ch[y, x] in HAIR or (ch[y, x] == 'o' and y < 34):
                    say('mouth', '%s mouth %s at %d,%d' % (n, ch[y, x], x, y))
                if ch[y, x] == '1':
                    if y >= 34 or any(ch[v, u] == 'o' or ch[v, u] in HAIR for u, v in nb8(x, y)):
                        say('mouth', '%s mouth dark at %d,%d touches the outline or the chin' % (n, x, y))
                    if any(ch[y + 1, x + i] == '2' and (x + i, y + 1) not in ty for i in (-1, 0, 1)):
                        say('mouth', '%s mouth dark at %d,%d over the chin shadow' % (n, x, y))
        # tiers 3 and 4: the dark one row only (t3 a pressed grimace, t4 a sob, never a box), 4+ px, its corners DROPPED
        # (a shadow or plum px one column outside each end, a row lower); t3 with clear skin under the nose (y32); t4 with
        # lip-pink under the dark and the chin's row (y34) clear
        if n[:2] in ('t3', 't4'):
            dk = sorted((x, y) for y in range(31, 35) for x in range(20, 30) if ch[y, x] == '1')
            rows_ = sorted({y for _, y in dk})
            if len(rows_) != 1 or len(dk) < 4:
                say('mouth', '%s mouth dark %s (one row, 4+ px: not a box)' % (n, dk))
            else:
                y = rows_[0]
                x0_, x1_ = dk[0][0], dk[-1][0]
                corners = (ch[y + 1, x0_ - 1], ch[y + 1, x1_ + 1])
                if not all(c in '12' for c in corners) or any(ch[y, x] in '12' for x in (x0_ - 1, x1_ + 1)) and \
                        not all(c in '12' for c in corners):
                    say('mouth', '%s mouth corners level %s (not dropped a row)' % (n, corners))
                if n.startswith('t3') and any(ch[32, x] not in '234' for x in range(22, 28)):
                    say('mouth', '%s y32 not clear skin: %s' % (n, ''.join(ch[32, 22:28])))
                if n.startswith('t4'):
                    if not all(ch[y + 1, x] == 'p' for x in range(x0_, x1_ + 1)):
                        say('mouth', '%s sob without lip-pink under the dark' % n)
                    if any(chg[34, x] for x in range(21, 28)):
                        say('mouth', '%s the chin row not clear' % n)
        # the cheeks: no blush from tier 2, nor in the HUD's tier 0
        if (n.startswith('t0') or n[:2] in ('t2', 't3', 't4')) and (ch == 'b').any():
            say('pallor', '%s keeps the blush' % n)
        # ---- the eyes from tier 2: a HEAVY OUTER LID (the lash bar over each eye and a px more at its outer end, y28);
        # from tier 3 a row of white over a 2x2 two-tone iris with no glint, never pale on three sides or down a whole
        # side, the whites ringed by darker px (in grey) on 2/3 of their edge; tier 4's wet px under the iris only
        if n[:2] in ('t2', 't3', 't4') and 'blink' not in n:
            gl = gluma(ch)
            for side, (ix, lash, corner, ox, inn) in (('L', (20, range(18, 22), (19, 28), 19, 22)),
                                                      ('R', (27, range(27, 31), (29, 28), 29, 26))):
                cols = (ix, ix + 1)
                if any(ch[27, x] != 'o' for x in lash) or ch[corner[1], corner[0]] != 'o':
                    say('eye', '%s %s no heavy outer lid: lash %s, corner %s' % (
                        n, side, ''.join(ch[27, x] for x in lash), ch[corner[1], corner[0]]))
                if n[:2] == 't2':
                    continue
                if not all(ch[28, x] in PALE for x in cols):
                    say('eye', '%s %s no white over the iris' % (n, side))
                iris = ch[29:31, ix:ix + 2]
                sides = {'top': [ch[28, x] for x in cols], 'bottom': [ch[31, x] for x in cols],
                         'out': [ch[y, ox] for y in (29, 30)], 'in': [ch[y, inn] for y in (29, 30)]}
                full = [k for k, v in sides.items() if all(c in PALE for c in v)]
                if ''.join(iris[0]) != 'ii' or ''.join(iris[1]) != 'jj':
                    say('eye', '%s %s iris %s (2x2, i over j)' % (n, side, iris.tolist()))
                if len(full) >= 3 or 'out' in full or 'in' in full:
                    say('eye', '%s %s pale on %s' % (n, side, full))
                wh = [(x, y) for y in range(28, 31) for x in (range(19, 23) if side == 'L' else range(26, 30))
                      if ch[y, x] == 'w']
                edge = [(u, v) for x, y in wh for u, v in nb4(x, y) if ch[v, u] != 'w']
                dark = [(u, v) for u, v in edge if gl[v, u] <= gl[28, ix] - 30 or ch[v, u] in 'oij']
                ring = len(dark) / max(1, len(edge))
                if n == 't3_sweat':
                    print('t3 %s eye: the whites\' edge darker than the white in grey %d/%d' % (side, len(dark), len(edge)))
                if ring < 2 / 3:
                    say('eye', '%s %s whites ringed %.2f (sink into the skin in grey)' % (n, side, ring))
                if n[:2] == 't4':
                    wet = [x for x in range(17, 32) if ch[31, x] in PALE]
                    if not set(cols) <= set(wet):
                        say('eye', '%s %s not wet under the iris' % (n, side))
            if n[:2] == 't4':
                wet = [x for x in range(17, 32) if ch[31, x] in PALE and b[31, x] not in PALE]
                if set(wet) - {20, 21, 27, 28}:
                    say('eye', '%s wet px beside the irises %s' % (n, wet))
        # the whites never brighter than her locked face's (no glint's white as a white)
        if (ch[27:31, 18:31] == 'g').sum() > (b[27:31, 18:31] == 'g').sum():
            say('eye', '%s whites in the glint\'s white' % n)
        # ---- tier 1: unease, not a sly side-eye: the glance keeps at most a 1 px run of white on any row of each eye
        if n.startswith('t1') and 'blink' not in n:
            for x0_, x1_ in ((18, 23), (26, 31)):
                runs = [max([len(r) for r in ''.join('w' if ch[y, x] == 'w' else '.' for x in range(x0_, x1_)).split('.')])
                        for y in range(28, 31)]
                if max(runs) > 1:
                    say('eye', '%s glance: a %d px run of white (a side-eye)' % (n, max(runs)))
    # ---- sweat (tier 3's layer: the px it adds over tier 3): a DROP on forehead SKIN at the shaded temple: water px only
    # (it may lift the hair round it to skin), skin on every side of every water px (never in or against the hair), a
    # 1 px tip over a 2 px bead, the mid blue on the shaded side of each pale px and darker than all skin round it in grey,
    # 3+ px from the eye's white, above the lash (y25 or higher) on the shaded side (x28+)
    ch = st['t3_sweat'][0]
    sp0, sp1 = tierf(t=3), tierf(t=3, sweat=True)
    added = sorted(p for p in typed(sp1) if (paste(b, sp1) != paste(b, sp0))[p[1], p[0]])
    sw = [p for p in added if ch[p[1], p[0]] in FF.WATER or ch[p[1], p[0]] in 'wg']
    eye = [(x, y) for y in range(27, 32) for x in range(18, 31) if ch[y, x] in 'wg' and (x, y) not in sw]
    d = min(max(abs(x - u), abs(y - v)) for x, y in sw for u, v in eye)
    print('sweat %s (with %s lifted to skin), %d px from the eye\'s white' % (sw, [p for p in added if p not in sw], d))
    if d < 3:
        say('sweat', 'sweat %d px from the eye\'s white' % d)
    if any(y > 25 for _, y in sw) or not all(x >= 28 for x, _ in sw):
        say('sweat', 'sweat not at the shaded temple %s' % sw)
    if any(ch[p[1], p[0]] not in FF.WATER for p in sw) or any(ch[p[1], p[0]] not in SKIN for p in added if p not in sw):
        say('sweat', 'sweat in %s (not water on skin)' % ''.join(ch[y, x] for x, y in added))
    touch = sorted({(u, v) for x, y in sw for u, v in nb4(x, y) if (u, v) not in sw and ch[v, u] not in SKIN})
    if touch:
        say('sweat', 'sweat against %s (in or against the hair)' % [(u, v, ch[v, u]) for u, v in touch])
    rows_ = sorted({y for _, y in sw})
    widths = [len([1 for _, y in sw if y == r]) for r in rows_]
    if len(rows_) < 2 or widths[0] != 1 or widths[1] < 2:
        say('sweat', 'sweat not drop-shaped (rows %s widths %s: a 1 px tip over a 2 px bead)' % (rows_, widths))
    if not any(ch[y, x] == 'V' for x, y in sw) or \
            any(ch[y, x] == 'a' and ch[y, x + 1] != 'V' and ch[y + 1, x] != 'V' for x, y in sw):
        say('sweat', 'sweat without a mid-blue edge on its shaded side')
    gl = gluma(ch)
    vs = [gl[y, x] for x, y in sw if ch[y, x] == 'V']
    ring = [gl[v, u] for x, y in sw for u, v in nb4(x, y) if (u, v) not in sw]
    print('sweat in grey: its mid blue %s, the skin round it %d-%d' % (vs, min(ring), max(ring)))
    if not vs or max(vs) >= min(ring):
        say('sweat', 'sweat edge not darker than the skin round it in grey')
    nt = C.grey(C.night(rgba(ch)))[..., 0].astype(int)
    print('sweat at night: its pale %s, the px round it %d-%d (it may fade on the sprite)' % (
        [nt[y, x] for x, y in sw if ch[y, x] == 'a'], min(nt[v, u] for x, y in sw for u, v in nb4(x, y) if (u, v) not in sw),
        max(nt[v, u] for x, y in sw for u, v in nb4(x, y) if (u, v) not in sw)))
    # ---- tears (tier 4's layer, with tier 4's wet row): 4+ rows each side, the mid blue on every row under the eye (on
    # the shaded side where the streak is 2 px), the tip on the jaw's line (a px of her face's outline), no near-white
    ch = st['t4_tear'][0]
    sp0, sp1 = tierf(t=4), tierf(t=4, tear=True)
    tr = [p for p in typed(sp1) if (paste(b, sp1) != paste(b, sp0))[p[1], p[0]]]
    tr += [(x, 31) for x in range(17, 32) if ch[31, x] in PALE and b[31, x] not in PALE]
    for lo, hi in ((16, 25), (25, 33)):
        s_ = [(x, y) for x, y in tr if lo <= x < hi]
        rows_ = sorted({y for _, y in s_})
        edge = bool(s_) and all(max((x for x, yy in s_ if yy == y), key=lambda x: x) in
                                [x for x, yy in s_ if yy == y and ch[y, x] == 'V'] for y in rows_ if y > 31)
        jaw = any(b[y, x] == 'o' for x, y in s_)
        white = any(ch[y, x] in 'wg' for x, y in s_)
        print('tear x%d-%d: rows %s, a mid-blue shaded edge %s, to the jaw %s, near-white %s' % (lo, hi - 1, rows_, edge, jaw, white))
        if len(rows_) < 4 or not edge or not jaw or white:
            say('tear', 'tear x%d-%d' % (lo, hi - 1))
    # ---- the HUD's tier 0: neutral, a level 3 px mouth in the lip step, no smile
    t0 = st['t0'][0]
    m = [(x, y) for y in range(32, 35) for x in range(21, 29) if t0[y, x] == 'p']
    if len(m) != 3 or len({y for _, y in m}) != 1:
        say('mouth', 'HUD t0 mouth %s' % m)
    # ---- the brows: each ONE unbroken 3 px stroke (never dotted px touching only at their corners): its outer 2 px on
    # one row sharing an edge, its inner px a row up beside them; t1 in the hair's deep (B), from t2 in the lash's dark
    # (o); skin over and under every brow px, never on the lash; mirrored about the axis; a skin or crease px between the
    # inner ends (never one joined arch); the inner ends never fall, t3 drawn in or raised from t2; no band of lifted
    # forehead (no row with 4+ hair px in a run turned to skin, nothing lifted over y22)
    ends = {}
    for n in ('t1_glance_r', 't2', 't3_sweat', 't4'):
        ch = st[n][0]
        L, R = brows(ch, b)
        want = 'B' if n.startswith('t1') else 'o'
        for side, nm in ((L, 'left'), (R, 'right')):
            if len(side) != 3:
                say('brow', '%s %s brow %d px %s' % (n, nm, len(side), side))
                continue
            byd = sorted(side, key=lambda p: abs(p[0] - AXIS), reverse=True)        # outer end first
            (ox_, oy), (mx, my), (ix_, iy) = byd
            if not (oy == my and abs(ox_ - mx) == 1 and iy == my - 1 and abs(ix_ - mx) == 1):
                say('brow', '%s %s brow %s not one stroke (outer 2 px on a row, the inner px a row up, corner to corner)'
                    % (n, nm, byd))
            if any(ch[y, x] != want for x, y in side):
                say('brow', '%s %s brow in %s (want %s)' % (n, nm, ''.join(ch[y, x] for x, y in side), want))
            for x, y in side:
                if ch[y - 1, x] not in SKIN or ch[y + 1, x] not in SKIN:
                    say('brow', '%s brow px %d,%d: %s over it, %s under it' % (n, x, y, ch[y - 1, x], ch[y + 1, x]))
        if len(L) == 3 and len(R) == 3:
            if sorted((2 * AXIS - x, y) for x, y in L) != sorted(R):
                say('brow', '%s brows not mirrored: %s %s' % (n, sorted(L), sorted(R)))
            iL, iR = max(L), min(R)
            gap = [ch[iL[1], x] for x in range(iL[0] + 1, iR[0])]
            if not gap or any(c not in SKIN for c in gap):
                say('brow', '%s no skin between the inner ends: %s' % (n, gap))
            ends[n] = (iL, iR)
        lifted = (np.isin(b, list(HAIR))) & (np.isin(ch, list(SKIN)))
        runs = max(max((len(r) for r in ''.join('x' if lifted[y, x] else '.' for x in range(16, 33)).split('.')), default=0)
                   for y in range(18, 27))
        if runs >= 4 or lifted[:22].any():
            say('brow', '%s a band of lifted forehead (a run of %d hair px turned to skin)' % (n, runs))
    print('brows, the inner ends (left, right):', '; '.join('%s %s' % (k.split('_')[0], v) for k, v in ends.items()))
    if len(ends) == 4:
        ys = [25] + [v[0][1] for v in ends.values()]
        if any(ys[i + 1] > ys[i] for i in range(len(ys) - 1)):
            say('brow', 'brow inner ends fall %s' % ys)
        if not (ends['t3_sweat'][0][0] > ends['t2'][0][0] or ends['t3_sweat'][0][1] < ends['t2'][0][1]):
            say('brow', 't3 brows neither drawn in nor raised from t2')
    # ---- the iris shrinks at tier 3 (from tier 2's)
    cnt = lambda ch, x0_, x1_: int(np.isin(ch[28:31, x0_:x1_], list('ijg')).sum())
    i2 = [cnt(st['t2'][0], 19, 23), cnt(st['t2'][0], 26, 30)]
    i3 = [cnt(st['t3_sweat'][0], 19, 23), cnt(st['t3_sweat'][0], 26, 30)]
    print('iris px (left, right): t2 %s, t3 %s' % (i2, i3))
    if not all(a > c for a, c in zip(i2, i3)):
        say('eye', 'the iris does not shrink from t2 to t3 (%s, %s)' % (i2, i3))
    # ---- pallor: tier 4 drained, never lit: the nose tip at the skin's base, no blush, lip-pink only inside the open
    # mouth (y33), no light step that tier 3 does not have
    c3, c4 = st['t3_sweat'][0], st['t4'][0]
    fx = (slice(26, 35), slice(17, 32))
    lips = [(x, y) for y in range(26, 35) for x in range(17, 32) if c4[y, x] == 'p' and y != 33]
    if c4[31, 25] != '3' or lips or (c4[fx] == 'b').any() or ((c4 == '4') & (c3 != '4')).any():
        say('pallor', 't4 not drained: nose %s, lips %s, blush %d, new light px %d' % (
            c4[31, 25], lips, (c4[fx] == 'b').sum(), ((c4 == '4') & (c3 != '4')).sum()))
    # ---- blinks: calm at the HUD's 0 and 1 (a level line), tight at 2 (no bunched lower lid); none from tier 3 (a blink
    # there gives the open face)
    for n in ('t0_blink', 't1_blink', 't2_blink'):
        ch = st[n][0]
        line = [(x, y) for y in range(27, 31) for x in range(18, 31) if ch[y, x] == 'o' and b[y, x] != 'o']
        if len({y for _, y in line}) != 1 or any(ch[30, x] == '2' and x not in (17, 30) for x in range(18, 30)):
            say('blink', '%s blink %s' % (n, sorted({y for _, y in line})))
    for t in (3, 4):
        for kw in (dict(t=t, sweat=t == 3), dict(t=t, tear=t == 4)):
            if (paste(b, tierf(blink=True, **kw)) != paste(b, tierf(**kw))).any():
                say('blink', 'tier %d blinks' % t)
    if any(kw['t'] >= 3 and kw.get('blink') for _, kw in FF.HUD_STATES):
        say('blink', 'a HUD blink state from tier 3')
    # ---- every tier steps up (lesson 928): from the tier before, 2+ px change in at least two of the brows (y22-25),
    # the eyes (y26-31) and the mouth (y32-34) on the sprite (tier 0 her locked face)
    seq = [('t0', b), ('t1', st['t1_glance_r'][0]), ('t2', st['t2'][0]), ('t3', st['t3_sweat'][0]), ('t4', st['t4'][0])]
    regions = {'brows': (22, 26), 'eyes': (26, 32), 'mouth': (32, 35)}
    steps = []
    for (na, a), (nb_, c) in zip(seq, seq[1:]):
        d = {k: int((a[y0:y1, 16:33] != c[y0:y1, 16:33]).sum()) for k, (y0, y1) in regions.items()}
        steps.append('%s>%s %s' % (na, nb_, ' '.join('%s %d' % kv for kv in d.items())))
        if sum(v >= 2 for v in d.values()) < 2:
            say('step', '%s to %s changes %s' % (na, nb_, d))
    print('steps (px changed per region):', '; '.join(steps))
    return bad


def check():
    bad = []
    b = base()
    a0 = rgba(b)
    lk = np.array(Image.open(LOCK_IDLE).convert('RGBA'))
    d = int((a0 != lk).any(2).sum())
    print('her idle S frame 0 against locked/her_r21_idle_S: %d px different' % d)
    if d:
        bad.append('idle lock')
    bl = rgba(state(t=0, blink=True))
    lb = np.array(Image.open(LOCK_BLINK).convert('RGBA'))
    d = int((bl != lb).any(2).sum())
    print('the sprite\'s tier 0 blink (her BLINK lids) against locked/her_blink_r2: %d px different' % d)
    if d:
        bad.append('blink lock')
    # every overlay: her letters (and the water's), at least one pixel changed, inside her face (hair only on the fringe
    # over the brows, and the sweat on the shaded temple's edge)
    groups = [('FOREHEAD', FF.FOREHEAD), ('EYE', FF.EYE), ('MOUTH', FF.MOUTH)]
    specs = [('%s[%s]' % (g, k), s) for g, D in groups for k, v in D.items() for s in (v if isinstance(v, list) else [v])]
    specs += [('NOBLUSH', s) for s in FF.NOBLUSH] + [('DRAIN', s) for s in FF.DRAIN] + [('WET', s) for s in FF.WET]
    specs += [('SWEAT', s) for s in FF.SWEAT] + [('TEAR', s) for s in FF.TEAR]
    specs += [('BLINK_CALM', FF.BLINK_CALM), ('BLINK_TIGHT', FF.BLINK_TIGHT)]
    x0, y0, x1, y1 = FACE_BOX
    inside = lambda box, x, y: box[0] <= x < box[2] and box[1] <= y < box[3]
    for n, s in specs:
        ch = paste(b, [s])
        ys, xs = np.nonzero(ch != b)
        used = set(''.join(C.part(s[2]))) - {'.'}
        if used - LETTERS:
            bad.append(n + ' letters ' + ''.join(sorted(used - LETTERS)))
        if not len(ys):
            bad.append(n + ' changes nothing')
        for x, y in zip(xs, ys):
            if not (x0 <= x < x1 and y0 <= y < y1):
                bad.append('%s outside the face at %d,%d' % (n, x, y))
            elif b[y, x] in HAIR and not (inside(BROW_HAIR, x, y) or (n == 'SWEAT' and inside(TEMPLE, x, y))):
                bad.append('%s changes her hair at %d,%d' % (n, x, y))
    # every state: lint clean, its changes inside both of the game's cuts (the sprite's patch and the HUD's, with the shake)
    st = all_states()
    hx, hy, hw, hh = FF.HUD_CUT
    sx, sy, sw, sh = FF.SPR_CUT
    for n, (ch, _) in st.items():
        pr = C.lint(ch)
        if pr:
            bad.append('%s lint %s' % (n, pr[:4]))
        ys, xs = np.nonzero(ch != b)
        for x, y in zip(xs, ys):
            if not (hx + 1 <= x < hx + hw - 1 and hy <= y < hy + hh and sx <= x < sx + sw and sy <= y < sy + sh):
                bad.append('%s at %d,%d outside a cut' % (n, x, y))
    # the tiers step up: each tier's face changes more of her face than the one before (tier 0: her own face)
    n = [0] + [int((st[k][0] != b).sum()) for k in ('t1_glance_r', 't2', 't3_sweat', 't4_tear')]
    print('px changed from her face, tiers 0-4 (with their layers):', n, '; the HUD\'s neutral tier 0:',
          int((st['t0'][0] != b).sum()))
    if any(n[i] >= n[i + 1] for i in range(4)):
        bad.append('tiers do not step up %s' % n)
    bad += ['%s: %s' % r for r in rulings(st, b, FF.tier)]
    print('states:', len(st), '(HUD %d, sprite %d)' % (len(FF.HUD_STATES), len(FF.SPRITE_STATES)))
    cols = set()
    for ch, _ in st.values():
        cols |= set(C.colours(ch, PAL))
    print('colours over every state:', len(cols), '(hers and the two water colours)')
    # the check tested on the rounds it replaces: round 3's overlays for the same states must break the rulings its critics
    # blocked or marked (the sweat in the hair, the dotted brows and the lifted band, the t4 box, the eyes: no heavy lid,
    # no shrink, whites sinking in grey, the side-eye), and round 2's every group
    for nm, tf, want in (('3', FF.tier_r3, {'sweat', 'brow', 'mouth', 'eye'}),
                         ('2', FF.tier_r2, {'brow', 'mouth', 'eye', 'sweat', 'tear', 'pallor', 'blink'})):
        print('-- round %s (faces_f.tier_r%s) under the same rulings:' % (nm, nm))
        rr = rulings(all_states(tf), b, tf)
        hit = sorted({k for k, _ in rr})
        for k, m in rr:
            print('   r%s' % nm, k, m)
        print('round %s breaks:' % nm, ', '.join(hit))
        if want - set(hit):
            bad.append('the rulings pass round %s on %s' % (nm, sorted(want - set(hit))))
    for x in bad:
        print('BAD', x)
    print('faces check:', 'clean' if not bad else '%d problems' % len(bad))
    return len(bad)


def view(out):
    os.makedirs(out, exist_ok=True)
    for n, (ch, _) in all_states().items():
        a = rgba(ch)
        C.save(a, os.path.join(out, '%s_1x.png' % n))
        C.save(a, os.path.join(out, '%s_4x.png' % n), 4)
        h = hud(a)
        C.save(h, os.path.join(out, 'hud_%s_1x.png' % n))
        C.save(h, os.path.join(out, 'hud_%s_3x.png' % n), 3)
    print('wrote', out)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        sys.exit(1 if check() else 0)
    elif cmd == 'view':
        view(sys.argv[2])
    elif cmd == 'judge':
        import faces_judge
        faces_judge.write(sys.argv[2])
