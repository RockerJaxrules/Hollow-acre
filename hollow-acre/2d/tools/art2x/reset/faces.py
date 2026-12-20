#!/usr/bin/env python3
"""faces.py: her fear faces and HUD head (P1 B9; the overlays are hand-typed in faces_f.py).

    python3 -I faces.py check            her locks 0 px, every overlay in her letters and inside her face, every state
                                         lint clean and inside the game's cuts, the tiers stepping up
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
# where a face overlay may change her face: the face's box (the fringe's brow line to the chin), and of her hair only the
# fringe tips on the brow line (y24-25, x20-28); her own letters only
FACE_BOX = (16, 23, 32, 35)          # x0, y0, x1, y1 (exclusive)
BROW_HAIR = (20, 24, 29, 26)
LETTERS = set('1234pbwgijoBC')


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
    """{name: letters} for every sprite and HUD state"""
    out = {}
    for n, kw in FF.HUD_STATES + FF.SPRITE_STATES:
        out[n] = state(**kw)
    return out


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
    print('tier 0 blink (her BLINK lids) against locked/her_blink_r2: %d px different' % d)
    if d:
        bad.append('blink lock')
    # every overlay: her letters, at least one pixel changed, inside her face (hair only on the brow line)
    groups = [('BROW', FF.BROW), ('EYE', FF.EYE), ('MOUTH', FF.MOUTH), ('PALE', FF.PALE)]
    specs = [('%s[%s]' % (g, k), s) for g, D in groups for k, v in D.items() for s in v]
    specs += [('SWEAT', s) for s in FF.SWEAT] + [('TEAR', s) for s in FF.TEAR] + [('BLINK_TIGHT', FF.BLINK_TIGHT)]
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
            elif b[y, x] in 'ABCDEF' and not (BROW_HAIR[0] <= x < BROW_HAIR[2] and BROW_HAIR[1] <= y < BROW_HAIR[3]):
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
    # the tiers step up: each tier's face changes more of her face than the one before
    n = [int((st[k] != b).sum()) for k in ('t0', 't1_glance_r', 't2', 't3_sweat', 't4_tear')]
    print('px changed from her face, tiers 0-4 (with their layers):', n)
    if any(n[i] >= n[i + 1] for i in range(4)):
        bad.append('tiers do not step up %s' % n)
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
