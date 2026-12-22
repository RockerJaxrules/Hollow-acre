#!/usr/bin/env python3
"""faces.py: her fear faces and HUD head (P1 B9; the overlays are hand-typed in faces_f.py).

    python3 -I faces.py check            her locks 0 px, every overlay in her letters and inside her face, every state
                                         lint clean and inside the game's cuts, the tiers stepping up, and round 3's
                                         rulings measured (the brows' slant, the grimace, the eyes' lash and iris, the
                                         sweat at the temple, the tears, the drained pallor, no blink from tier 3, each
                                         tier's step), then run on round 2's overlays, which must break them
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
# and, for the sweat alone, the shaded temple's hairline (x29-31, y24-25); her own letters and the water's only
FACE_BOX = (16, 22, 32, 35)          # x0, y0, x1, y1 (exclusive)
BROW_HAIR = (19, 22, 29, 26)
TEMPLE = (29, 24, 32, 26)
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
    """the brow px (B on the forehead where her face has none), left and right of the axis"""
    px = [(x, y) for y in range(22, 26) for x in range(19, 30) if ch[y, x] == 'B' and b[y, x] != 'B']
    return [p for p in px if p[0] < AXIS], [p for p in px if p[0] > AXIS]


def rulings(st, b, tierf):
    """round 3's rulings, measured on every state: a list of (rule, problem); the measures are printed"""
    bad = []
    H, W = b.shape
    say = lambda rule, msg: bad.append((rule, msg))

    def nb8(ch, x, y):
        return [(x + i, y + j) for j in (-1, 0, 1) for i in (-1, 0, 1) if (i or j) and 0 <= x + i < W and 0 <= y + j < H]
    eyes = {}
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
                    if y >= 34 or any(ch[v, u] == 'o' or ch[v, u] in HAIR for u, v in nb8(ch, x, y)):
                        say('mouth', '%s mouth dark at %d,%d touches the outline or the chin' % (n, x, y))
                    if any(ch[y + 1, x + i] == '2' and (x + i, y + 1) not in ty for i in (-1, 0, 1)):
                        say('mouth', '%s mouth dark at %d,%d over the chin shadow' % (n, x, y))
        # tier 3: a stretched grimace: y32 clear skin under the nose, nothing dark two rows tall, the dark one row and
        # 4+ px wide, a lip-pink lower lip under it
        if n.startswith('t3'):
            dk = [(x, y) for y in range(31, 35) for x in range(20, 30) if ch[y, x] == '1']
            if any(ch[32, x] not in '234' for x in range(22, 28)):
                say('mouth', '%s y32 not clear skin: %s' % (n, ''.join(ch[32, 22:28])))
            if any((x, y + 1) in dk for x, y in dk):
                say('mouth', '%s dark two rows tall' % n)
            if not dk or len({y for _, y in dk}) != 1 or len(dk) < 4:
                say('mouth', '%s grimace dark %s (one row, 4+ px)' % (n, dk))
            elif not any(ch[dk[0][1] + 1, x] == 'p' for x, _ in dk):
                say('mouth', '%s grimace without a lower lip' % n)
        # the cheeks: no blush from tier 2, nor in the HUD's tier 0
        if (n.startswith('t0') or n[:2] in ('t2', 't3', 't4')) and (ch == 'b').any():
            say('pallor', '%s keeps the blush' % n)
        # ---- the eyes from tier 2: white over the iris; from tier 3 a lash bar, the white's top outer corner in the
        # lash, a 2x2 two-tone iris with no glint, never pale on three sides, no pale side (left or right) down the
        # whole iris; tier 4's wet px under the iris only
        if n[:2] in ('t2', 't3', 't4') and 'blink' not in n:
            for side, (ix, lash, corner, ox, inn) in (('L', (20, range(18, 22), (19, 28), 19, 22)),
                                                      ('R', (27, range(27, 31), (29, 28), 29, 26))):
                cols = (ix, ix + 1)
                if not all(ch[28, x] in PALE for x in cols):
                    say('eye', '%s %s no white over the iris' % (n, side))
                if n[:2] == 't2':
                    continue
                iris = ch[29:31, ix:ix + 2]
                sides = {'top': [ch[28, x] for x in cols], 'bottom': [ch[31, x] for x in cols],
                         'out': [ch[y, ox] for y in (29, 30)], 'in': [ch[y, inn] for y in (29, 30)]}
                full = [k for k, v in sides.items() if all(c in PALE for c in v)]
                eyes['%s %s' % (n, side)] = ''.join(iris.flatten()), full
                if any(ch[27, x] != 'o' for x in lash):
                    say('eye', '%s %s lash bar %s' % (n, side, ''.join(ch[27, x] for x in lash)))
                if ch[corner[1], corner[0]] != 'o':
                    say('eye', '%s %s the white\'s top outer corner %s, not in the lash' % (n, side, ch[corner[1], corner[0]]))
                if ''.join(iris[0]) != 'ii' or ''.join(iris[1]) != 'jj':
                    say('eye', '%s %s iris %s (2x2, i over j)' % (n, side, iris.tolist()))
                if len(full) >= 3 or 'out' in full or 'in' in full:
                    say('eye', '%s %s pale on %s' % (n, side, full))
                if n[:2] == 't4':
                    wet = [x for x in range(17, 32) if ch[31, x] in PALE]
                    if not set(cols) <= set(wet):
                        say('eye', '%s %s not wet under the iris' % (n, side))
            if n[:2] == 't4':
                wet = [x for x in range(17, 32) if ch[31, x] in PALE and b[31, x] not in PALE]
                if set(wet) - {20, 21, 27, 28}:
                    say('eye', '%s wet px beside the irises %s' % (n, wet))
    # ---- sweat (tier 3's layer: the px it adds over tier 3): off the eye (2+ skin px between it and the white: 3+ px
    # away), at a temple (above the lash, beside the brows), never near-white: only the water's two colours, the mid blue
    # on the shaded (right or lower) side of every pale px; it keeps its contrast under the moon grade
    for n in ('t3_sweat',):
        ch = st[n][0]
        sp0, sp1 = tierf(t=3), tierf(t=3, sweat=True)
        sw = sorted(p for p in typed(sp1) if (paste(b, sp1) != paste(b, sp0))[p[1], p[0]])
        eye = [(x, y) for y in range(27, 32) for x in range(18, 31) if ch[y, x] in 'wg' and (x, y) not in sw]
        d = min(max(abs(x - u), abs(y - v)) for x, y in sw for u, v in eye)
        print('sweat %s, %d px from the eye\'s white' % (sw, d))
        if d < 3:
            say('sweat', '%s sweat %d px from the eye\'s white' % (n, d))
        if any(y > 25 for _, y in sw) or not all(x >= 29 or x <= 19 for x, _ in sw):
            say('sweat', '%s sweat not at a temple %s' % (n, sw))
        if any(ch[y, x] not in FF.WATER for x, y in sw):
            say('sweat', '%s sweat in %s (near-white, not water)' % (n, ''.join(ch[y, x] for x, y in sw)))
        if not any(ch[y, x] == 'V' for x, y in sw) or \
                any(ch[y, x] == 'a' and ch[y, x + 1] != 'V' and ch[y + 1, x] != 'V' for x, y in sw):
            say('sweat', '%s sweat without a mid-blue edge on its shaded side' % n)
        nt = C.grey(C.night(rgba(ch)))[..., 0].astype(int)
        pale = [nt[y, x] for x, y in sw if ch[y, x] in 'agw']
        ring = [nt[v, u] for x, y in sw for u, v in nb8(ch, x, y) if (u, v) not in sw]
        if pale and ring:
            print('sweat at night: its pale %d, the brightest px round it %d' % (min(pale), max(ring)))
        if not pale or not ring or min(pale) <= max(ring):
            say('sweat', '%s sweat lost at night' % n)
    # ---- tears (tier 4's layer, with tier 4's wet row): 4+ rows each side, the mid blue on the shaded side of every row
    # under the eye, the tip on the jaw's line (a px of her face's outline), no near-white
    ch = st['t4_tear'][0]
    sp0, sp1 = tierf(t=4), tierf(t=4, tear=True)
    tr = [p for p in typed(sp1) if (paste(b, sp1) != paste(b, sp0))[p[1], p[0]]]
    tr += [(x, 31) for x in range(17, 32) if ch[31, x] in PALE and b[31, x] not in PALE]
    for lo, hi in ((16, 25), (25, 33)):
        s_ = [(x, y) for x, y in tr if lo <= x < hi]
        rows_ = sorted({y for _, y in s_})
        edge = bool(s_) and all(any(ch[y, x] == 'V' for x, yy in s_ if yy == y) for y in rows_ if y > 31)
        jaw = any(b[y, x] == 'o' for x, y in s_)
        white = any(ch[y, x] in 'wg' for x, y in s_)
        print('tear x%d-%d: rows %s, a mid-blue edge %s, to the jaw %s, near-white %s' % (lo, hi - 1, rows_, edge, jaw, white))
        if len(rows_) < 4 or not edge or not jaw or white:
            say('tear', 'tear x%d-%d' % (lo, hi - 1))
    print('eyes, t3-4 (iris; the sides fully pale):', '; '.join('%s %s %s' % (k, v[0], v[1]) for k, v in eyes.items()
                                                                  if k.startswith('t3') or k.startswith('t4 ')))
    # ---- the HUD's tier 0: neutral, a level 3 px mouth in the lip step, no smile
    t0 = st['t0'][0]
    m = [(x, y) for y in range(32, 35) for x in range(21, 29) if t0[y, x] == 'p']
    if len(m) != 3 or len({y for _, y in m}) != 1:
        say('mouth', 'HUD t0 mouth %s' % m)
    # ---- the brows: dark marks on skin (skin over and under every brow px, never on the lash), each a straight line one
    # px a column rising toward the axis (no arch), mirrored about the axis, a skin gap between the inner ends; t1 up a
    # touch (the inner end a row over the outer), t2-4 a / \\ slant (the inner end 2 rows over the outer, the outer end on
    # t1's row); the inner ends never fall, t3 drawn in from t2
    ends = {}
    for n in ('t1_glance_r', 't2', 't3_sweat', 't4'):
        ch = st[n][0]
        L, R = brows(ch, b)
        if not L or not R:
            say('brow', '%s brows %s %s' % (n, L, R))
            continue
        for side in (L, R):
            for x, y in side:
                if ch[y - 1, x] not in SKIN or ch[y + 1, x] not in SKIN:
                    say('brow', '%s brow px %d,%d: %s over it, %s under it' % (n, x, y, ch[y - 1, x], ch[y + 1, x]))
            byd = sorted(side, key=lambda p: abs(p[0] - AXIS), reverse=True)        # outer end first
            if len({x for x, _ in side}) != len(side) or any(byd[i + 1][1] > byd[i][1] for i in range(len(byd) - 1)):
                say('brow', '%s brow %s not a straight line rising inward' % (n, byd))
        if sorted((2 * AXIS - x, y) for x, y in L) != sorted(R):
            say('brow', '%s brows not mirrored: %s %s' % (n, sorted(L), sorted(R)))
        oL, iL = min(L), max(L)
        iR = min(R)
        gap = [ch[iL[1], x] for x in range(iL[0] + 1, iR[0])]
        if not gap or any(c not in SKIN for c in gap):
            say('brow', '%s no skin gap between the inner ends: %s' % (n, gap))
        rise = oL[1] - iL[1]
        ends[n] = (iL, iR, rise, oL[1])
        want = 1 if n.startswith('t1') else 2
        if rise != want:
            say('brow', '%s inner end %d rows over the outer (want %d)' % (n, rise, want))
        if n != 't1_glance_r' and 't1_glance_r' in ends and oL[1] != ends['t1_glance_r'][3]:
            say('brow', '%s outer ends on y%d, not t1\'s row' % (n, oL[1]))
    print('brows (left inner end, right inner end, rise, outer row):', '; '.join('%s %s' % (k.split('_')[0], v)
                                                                               for k, v in ends.items()))
    if len(ends) == 4:
        ys = [25] + [v[0][1] for v in ends.values()]
        if any(ys[i + 1] > ys[i] for i in range(len(ys) - 1)) or ys[0] - min(ys) < 2:
            say('brow', 'brow inner ends %s' % ys)
        if not ends['t3_sweat'][0][0] > ends['t2'][0][0]:
            say('brow', 't3 brows not drawn in from t2')
    # ---- pallor: tier 4 drained, never lit: the nose tip at the skin's base, no lip or blush colour, no light step that
    # tier 3 does not have
    c3, c4 = st['t3_sweat'][0], st['t4'][0]
    fx = (slice(26, 35), slice(17, 32))
    if c4[31, 25] != '3' or (c4[fx] == 'p').any() or (c4[fx] == 'b').any() or ((c4 == '4') & (c3 != '4')).any():
        say('pallor', 't4 not drained: nose %s, lips %d, blush %d, new light px %d' % (
            c4[31, 25], (c4[fx] == 'p').sum(), (c4[fx] == 'b').sum(), ((c4 == '4') & (c3 != '4')).sum()))
    sat = lambda ch: float(np.mean([max(v) - min(v) for v in rgba(ch)[26:35, 17:32, :3].reshape(-1, 3).tolist()]))
    print('face saturation (mean max-min, y26-34), tier 3 %.1f, tier 4 %.1f' % (sat(c3), sat(c4)))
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
    # the check tested on the round it replaces: round 2's overlays for the same states must break the rulings the round
    # 2 critics blocked or marked (the t3 brows and mouth, the sweat, the ringed eyes, the tears, the lit pallor, the
    # t3-4 blinks)
    print('-- round 2 (faces_f.tier_r2) under the same rulings:')
    r2 = rulings(all_states(FF.tier_r2), b, FF.tier_r2)
    hit = sorted({k for k, _ in r2})
    for k, m in r2:
        print('   r2', k, m)
    want = {'brow', 'mouth', 'eye', 'sweat', 'tear', 'pallor', 'blink'}
    print('round 2 breaks:', ', '.join(hit))
    if want - set(hit):
        bad.append('the rulings pass round 2 on %s' % sorted(want - set(hit)))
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
