#!/usr/bin/env python3
"""faces.py: her fear faces and HUD head (P1 B9; the overlays are hand-typed in faces_f.py).

    python3 -I faces.py check            her locks 0 px, every overlay in her letters and inside her face, every state
                                         lint clean and inside the game's cuts, the tiers stepping up, and round 2's
                                         rulings measured (the mouth, the brows, the eyes, sweat and tears, the cheeks,
                                         the HUD's neutral tier 0, the blinks)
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

PAL = C.PAL['f']
LOCK_IDLE = os.path.join(HERE, 'locked', 'her_r21_idle_S.png')
LOCK_BLINK = os.path.join(HERE, 'locked', 'her_blink_r2', 'f_idle_S_3.png')
# where a face overlay may change her face: the face's box (the fringe's lower edge over the brows to the chin's row),
# and of her hair only the fringe over the brows (x19-28, y22-25: its tips and the locks' ends that lift from tier 1);
# her own letters only
FACE_BOX = (16, 22, 32, 35)          # x0, y0, x1, y1 (exclusive)
BROW_HAIR = (19, 22, 29, 26)
LETTERS = set('1234pbwgijoABCDE')    # her own (A and E only retyped where unchanged: the forehead's rows are typed whole)
HAIR = set('ABCDEF')
SKIN = set('1234b')


def base():
    return SM.chars_of(SM.idle_S('f'))


def paste(ch, specs):
    ch = ch.copy()
    for x0, y0, rows in specs:
        C.paste(ch, C.part(rows), x0, y0)
    return ch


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


def all_states():
    """{name: letters} for every sprite and HUD state (the HUD's t0 is its neutral face; the sprite's tier 0 is her own)"""
    out = {}
    for n, kw in FF.HUD_STATES + FF.SPRITE_STATES:
        out[n] = state(**kw)
    return out


def luma(ch, box):
    """the mean luma of a box of her face (x0, y0, x1, y1), rendered"""
    x0, y0, x1, y1 = box
    a = rgba(ch)[y0:y1, x0:x1, :3].astype(float)
    return float((0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]).mean() / 255)


def rulings(st, b):
    """round 2's rulings, measured on every state: a list of problems (and the measures printed)"""
    bad = []
    H, W = b.shape
    def nb8(ch, x, y):
        return [ch[y + j, x + i] for j in (-1, 0, 1) for i in (-1, 0, 1) if (i or j) and 0 <= x + i < W and 0 <= y + j < H]
    for n, ch in st.items():
        chg = ch != b
        # the mouth (y32-34, x21-28): never the outline's brown or a hair letter; its dark (1) never beside the outline
        # or the hair, never on the chin's row, never beside the chin's shadow
        for y in range(32, 35):
            for x in range(21, 29):
                if not chg[y, x]:
                    continue
                if ch[y, x] in HAIR or (ch[y, x] == 'o' and y < 34):
                    bad.append('%s mouth %s at %d,%d' % (n, ch[y, x], x, y))
                if ch[y, x] == '1':
                    if y >= 34 or any(c == 'o' or c in HAIR for c in nb8(ch, x, y)):
                        bad.append('%s mouth dark at %d,%d touches the outline or the chin' % (n, x, y))
                    if any(ch[y + 1, x + i] == '2' and not chg[y + 1, x + i] for i in (-1, 0, 1)):
                        bad.append('%s mouth dark at %d,%d over the chin shadow' % (n, x, y))
        # the cheeks: no blush from tier 2, nor in the HUD's tier 0
        if (n.startswith('t0') or n[:2] in ('t2', 't3', 't4')) and (ch == 'b').any():
            bad.append('%s keeps the blush' % n)
        # sweat: 4 rows, one skin px between it and the eye's white (never next to it)
        if 'sweat' in n:
            sw = [(x, y) for x0, y0, r in FF.SWEAT for j, row in enumerate(C.part(r)) for i, c in enumerate(row)
                  if c != '.' for x, y in [(x0 + i, y0 + j)]]
            eye = [(x, y) for y in range(26, 32) for x in range(18, 31) if ch[y, x] in 'wg' and (x, y) not in sw]
            d = min(max(abs(x - u), abs(y - v)) for x, y in sw for u, v in eye)
            rows_ = len({y for _, y in sw})
            if d < 2 or rows_ < 4:
                bad.append('%s sweat %d rows, %d px from the eye' % (n, rows_, d))
    # the HUD's tier 0: neutral, a level 3 px mouth in the lip step, no smile
    t0 = st['t0']
    m = [(x, y) for y in range(32, 35) for x in range(21, 29) if t0[y, x] == 'p']
    if len(m) != 3 or len({y for _, y in m}) != 1:
        bad.append('HUD t0 mouth %s' % m)
    # tears: a streak down each cheek, 4+ rows, a pale-blue (w) edge
    for x0, y0, r in FF.TEAR:
        rr = C.part(r)
        if len(rr) < 4 or not any('w' in row for row in rr) or not any('g' in row for row in rr):
            bad.append('tear at %d,%d: %d rows' % (x0, y0, len(rr)))
    # the eyes from tier 3: the iris 2x2 with white all round it
    for n in ('t3_sweat', 't4'):
        ch = st[n]
        for x0 in (20, 27):
            blk = ch[28:30, x0:x0 + 2]
            ring = [ch[27, x0], ch[27, x0 + 1], ch[30, x0], ch[30, x0 + 1], ch[28, x0 - 1], ch[29, x0 - 1],
                    ch[28, x0 + 2], ch[29, x0 + 2]]
            if not set(blk.flatten()) <= set('ij') or not set(ring) <= set('wg'):
                bad.append('%s eye at x%d: iris %s ring %s' % (n, x0, blk.tolist(), ring))
    # the brows: B on the forehead (x19-29, y22-25); over each brow px her skin or her hair's lit step (D, E, F: a value
    # the brow is not), never the hair's dark (A, B, C), and over at least half of each brow her skin; never on the lash;
    # the inner ends rise (never fall) and travel 2+ rows from calm (her fringe tips, y25)
    inner = {}
    for n in ('t1_glance_r', 't2', 't3_sweat', 't4'):
        ch = st[n]
        px = [(x, y) for y in range(22, 26) for x in range(19, 30) if ch[y, x] == 'B' and b[y, x] != 'B']
        L = [p for p in px if p[0] <= 24]
        R = [p for p in px if p[0] > 24]
        if not L or not R:
            bad.append('%s brows %s' % (n, px))
            continue
        iL, iR = max(L), min(R)              # the inner ends (nearest the axis)
        inner[n] = (iL, iR)
        for side in (L, R):
            if 2 * sum(ch[y - 1, x] in SKIN for x, y in side) < len(side):
                bad.append('%s brow %s mostly under hair' % (n, side))
        for x, y in px:
            if ch[y - 1, x] not in SKIN | set('DEF'):
                bad.append('%s brow px %d,%d under %s' % (n, x, y, ch[y - 1, x]))
            if ch[y + 1, x] == 'o':
                bad.append('%s brow px %d,%d on the lash' % (n, x, y))
    if inner:
        print('brows, the inner ends (left, right) per tier; calm is the fringe tips at y25:',
              ', '.join('%s %s' % (k.split('_')[0], v) for k, v in inner.items()))
        ys = [25] + [v[0][1] for v in inner.values()]
        if any(ys[i + 1] > ys[i] for i in range(len(ys) - 1)) or ys[0] - min(ys) < 2:
            bad.append('brow inner ends %s' % ys)
    # pallor: tier 4's cheeks paler than tier 3's, enough to read
    cheeks = [(16, 29, 21, 34), (27, 30, 32, 35)]
    l3 = sum(luma(st['t3_sweat'], c) for c in cheeks) / 2
    l4 = sum(luma(st['t4'], c) for c in cheeks) / 2
    print('cheek luma, tier 3 %.3f, tier 4 %.3f' % (l3, l4))
    if l4 - l3 < 0.03:
        bad.append('pallor %.3f' % (l4 - l3))
    # blinks: calm at the HUD's 0 and 1 (a level line), tight from 2 (no bunched lower lid: no skin shadow under it)
    for n in ('t0_blink', 't1_blink', 't2_blink', 't3_blink', 't4_blink'):
        ch = st[n]
        line = [(x, y) for y in range(27, 31) for x in range(18, 31) if ch[y, x] == 'o' and b[y, x] != 'o']
        if len({y for _, y in line}) != 1 or any(ch[30, x] == '2' and x not in (17, 30) for x in range(18, 30)):
            bad.append('%s blink %s' % (n, sorted({y for _, y in line})))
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
    # every overlay: her letters, at least one pixel changed, inside her face (hair only on the fringe over the brows)
    groups = [('FOREHEAD', FF.FOREHEAD), ('EYE', FF.EYE), ('MOUTH', FF.MOUTH)]
    specs = [('%s[%s]' % (g, k), s) for g, D in groups for k, v in D.items() for s in (v if isinstance(v, list) else [v])]
    specs += [('LID_FIX', s) for s in FF.LID_FIX] + [('NOBLUSH', s) for s in FF.NOBLUSH] + [('PALE', s) for s in FF.PALE]
    specs += [('SWEAT', s) for s in FF.SWEAT] + [('TEAR', s) for s in FF.TEAR]
    specs += [('BLINK_CALM', FF.BLINK_CALM), ('BLINK_TIGHT', FF.BLINK_TIGHT)]
    x0, y0, x1, y1 = FACE_BOX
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
            elif b[y, x] in HAIR and not (BROW_HAIR[0] <= x < BROW_HAIR[2] and BROW_HAIR[1] <= y < BROW_HAIR[3]):
                bad.append('%s changes her hair at %d,%d' % (n, x, y))
    # every state: lint clean, its changes inside both of the game's cuts (the sprite's patch and the HUD's, with the shake)
    st = all_states()
    hx, hy, hw, hh = FF.HUD_CUT
    sx, sy, sw, sh = FF.SPR_CUT
    for n, ch in st.items():
        pr = C.lint(ch)
        if pr:
            bad.append('%s lint %s' % (n, pr[:4]))
        ys, xs = np.nonzero(ch != b)
        for x, y in zip(xs, ys):
            if not (hx + 1 <= x < hx + hw - 1 and hy <= y < hy + hh and sx <= x < sx + sw and sy <= y < sy + sh):
                bad.append('%s at %d,%d outside a cut' % (n, x, y))
    # the tiers step up: each tier's face changes more of her face than the one before (tier 0: her own face)
    n = [0] + [int((st[k] != b).sum()) for k in ('t1_glance_r', 't2', 't3_sweat', 't4_tear')]
    print('px changed from her face, tiers 0-4 (with their layers):', n, '; the HUD\'s neutral tier 0:', int((st['t0'] != b).sum()))
    if any(n[i] >= n[i + 1] for i in range(4)):
        bad.append('tiers do not step up %s' % n)
    bad += rulings(st, b)
    print('states:', len(st), '(HUD %d, sprite %d)' % (len(FF.HUD_STATES), len(FF.SPRITE_STATES)))
    cols = set()
    for ch in st.values():
        cols |= set(C.colours(ch, PAL))
    print('colours over every state:', len(cols), '(all her own)')
    for x in bad:
        print('BAD', x)
    print('faces check:', 'clean' if not bad else '%d problems' % len(bad))
    return len(bad)


def view(out):
    os.makedirs(out, exist_ok=True)
    for n, ch in all_states().items():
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
