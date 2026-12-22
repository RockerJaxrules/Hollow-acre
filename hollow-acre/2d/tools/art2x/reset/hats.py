#!/usr/bin/env python3
"""hats.py: her hats (hats_f.py) worn on her locked idle frame 0, their checks and the critic folder (P1 B7).

    python3 -I hats.py check [-v]            every hat key (below); exit 1 on a problem (-v: each problem over the
                                             short family too)
    python3 -I hats.py night                 each hat's moonlit and grey value gaps (part of check)
    python3 -I hats.py judge <folder>        the critic folder (hats_judge.main): write it to judge/ (gitignored) or the
                                             scratchpad
    python3 -I hats.py view <outdir> [ids]   working views (1x, 4x, grey, night, heads 8x) of the given hats, worn over
                                             her bob and over her bald head

How a hat is worn here, as the game's composer wears it (src/wardrobe378.js wdComposeRows; P1_ROLLOUT §1.2, §3.0):
  - the layers by depth: her base (the bald head, hair_f.BALD, under everything of the head), the hair (Z 65), the hat
    (Z 80) over both;
  - THE CUT: the hat's key marks the hair to cut in #ff00ff (hats_f '+'): every hair (and beard) pixel under a mark is
    left out, and the mark itself is never drawn. Under ?sh=1 a reset hat cuts only by its marks (src/sh1.js drops the
    old hats' top-row cut), so the marks are the whole cut;
  - THE BRIM'S SHADE (hats_f '-'): a mark that steps the pixel under it one step down its own ramp (the skin's or the
    hair's: whatever is under the brim there, so it shades any hairstyle and the bald head alike), never into a deep
    step (STEP, DEEP: round 2; round 1's map, STEP_R1, stepped the skin's shadow and the hair's darks to near-black).
    OWNER_QUEUE decision 21 gives it a second marker colour beside the cut: round 2's sheet cell writes it #00ffff
    (BRIM_MARK, key_rgba), learned by the engine at the hats' install behind ?sh=1 (until then the marks are dropped
    and every other pixel stays as it is). SHADE_ON turns them off in every view here;
  - the round: RND (2) draws hats_f.HAT; rnd=1 draws hats_f.HAT_R1 with STEP_R1, as the critics saw round 1 (the
    critic folder's context row).

The checks:
  - each key: only its hat's letters (hats_f.HAT_PAL: the hat slot's I L O P S, the straw band's a d f h), the outline
    o, the cut + and the shade -; inside the frame; how far it stands past her head part's box (a brim may: reported);
    no soft alpha (letters only);
  - worn over her bob and over her bald head (this round's gate), and over the four short hairs of hair_f (reported, not
    gated: B7's check of each cut on all 41 hairs is its own step): no fill pixel open to the outside on the head (the hat's lit edge may take its deep step I, open only upward or
    leftward: STANDARD §4), no gap (an empty pixel enclosed by the hat), no doubled outline (a hat outline right against
    the head's own outline with no fill between: two dark rows), the hat and its shade never over her eyes or mouth;
  - the cut clean: no hair pixel left above the hat in its own columns, nor beside it (past the hat's end columns) above
    the row where that end stops: no hair poking through or past the crown; over the bald head the same for the scalp
    (the hat fits the skull: no scalp past it); and her bob's ends show: every bob pixel under the hat's lowest row is
    drawn as the bob alone draws it;
  - her idle frame 0, worn with each hat over each hair, passes core.lint;
  - night (STANDARD §3, §9; CLOTHES2's night rule, "0.08 at every place a piece touches the skin or the hair"): the
    hat's fill where it touches her skin against that skin (each one's fill within 2 px of the other's), and where it
    touches her hair against that hair, each 0.08 or more by moonlight. The clothes' whole-figure measure (the hat's median
    against her skin's median in that facing) is printed beside it but not gated: a hat touches the skin only under its
    front, and from behind her only skin is her neck in shade (0.305), so no straw-coloured hat could clear both that and
    her lit face facing S (0.418). Gated on her own look (her bob); over the bald head it is printed, not gated;
  - round 2's rulings measured (measures): the shade's steps never into a deep step (gated); each hat's lower edge per
    facing (the cap's bill lowest in the middle, the beanie cuff's hem lower at the temples and slanting down toward
    the back, each brim's front edge and ends); the cap's and the beanie's silhouettes apart facing S and N beside round
    1's; the straw crown's width at its band against her skull; the bucket crown's height; each palette's value steps
    (printed).
Nothing is drawn here: every pixel is one typed in hats_f.py, hair_f.py or grids_f.py.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
import core as C
import sample as SM
import grids_f as F
import hair as H
import hats_f as HT

B = 'f'
FACINGS = 'SENW'
CUT, SHADE = '+', '-'
MAGENTA = '#ff00ff'
# THE BRIM'S SHADE MARK in the sheet (OWNER_QUEUE decision 21: "a second marker colour next to today's #ff00ff hair
# cut", learned by the engine at the hats' install, behind ?sh=1): a hat key's '-' is written #00ffff. The composer then
# never draws it, and steps whatever the layers under it put on that pixel one step down that layer's own ramp, by the
# key's step (STEP below: the skin's light to its base, its base to its shadow; the hair's shine to its light, its light
# to its base, its base to its shadow; a shadow or deep step stays), never into a deep step (a near-black row) and never
# on the outline, an eye or the lip. Until the engine has it the marks are dropped (every other pixel stays as it is).
BRIM_MARK = '#00ffff'
SHADE_ON = True
FACE_LETTERS = set('wgijp')
HAIR_LETTERS = set('ABCDEF')
SKIN_LETTERS = set('1234b')
# the brim's shade: one step down the pixel's own ramp, never into its deep steps (round 2: the critics read round 1's
# skin shadow 2 -> 1 and hair C -> B, B -> A under the brims as a near-black row, heavy on the bald head): the skin's
# light to its base, its base (and the blush) to its shadow; the hair's shine to its light, its light to its base, its
# base to its shadow; a pixel already in a shadow or deep step stays (DEEP is never reached from another step); the
# outline, the eyes and the lip never change (the check keeps the shade off the eyes and the mouth)
STEP = {'4': '3', '3': '2', '2': '2', '1': '1', 'b': '2',
        'F': 'E', 'E': 'D', 'D': 'C', 'C': 'C', 'B': 'B', 'A': 'A'}
DEEP = {'1', 'A', 'B'}       # the skin's deep step and the hair's two darkest (near-black under a brim's outline)
STEP_R1 = {'4': '3', '3': '2', '2': '1', '1': '1', 'b': '2',
           'F': 'E', 'E': 'D', 'D': 'C', 'C': 'B', 'B': 'A', 'A': 'A'}
EXTRA_HAIRS = ('short', 'crop', 'pixie', 'buzz')      # hair_f's round items: the cut's test beyond her bob
RND = 2                 # the round drawn here: 2 (hats_f.HAT), or 1 (hats_f.HAT_R1, the critic folder's context row)


def tables(rnd=None):
    """(the hats, their palettes, the brim's shade steps) of round rnd (default RND)"""
    if (rnd or RND) == 1:
        return HT.HAT_R1, HT.HAT_PAL_R1, STEP_R1
    return HT.HAT, HT.HAT_PAL, STEP


def ids():
    return list(HT.HAT)


def hat_letters(hid, rnd=None):
    return set(tables(rnd)[1][hid])


def pal(hid=None, rnd=None):
    p = dict(C.PAL[B])
    if hid:
        p.update(tables(rnd)[1][hid])
    return p


def key_chars(hid, f, rnd=None):
    """the hat's key for facing f (rest) in frame space: its letters, the outline, the cut + and the shade -"""
    x0, y0, rows = tables(rnd)[0][hid][f]
    return C.compose([(C.part(rows), x0, y0)])


def head_index(L, f):
    head = C.part(getattr(F, 'HEAD_' + f)[2])
    i = [k for k, l in enumerate(L) if l[0] == head]
    assert len(i) == 1, (f, i)
    return i[0]


def worn(hid, hair, f, shade=None, rnd=None):
    """her idle frame 0 facing f with her head part replaced by the bald head, the hair item (hair.item: 'bob', 'bald'
    or a hair_f item) cut by the hat's marks, the hat over both and the brim's shade. -> (letters, who) where who names
    each pixel's layer ('base', 'hair', 'hat'); hid None: no hat"""
    shade = SHADE_ON if shade is None else shade
    step = tables(rnd)[2]
    L = SM.idle_rest(B, f)
    i = head_index(L, f)
    assert not L[i + 1:], 'a part over the head'
    ch = C.compose(L[:i] + [H.bald(f)])
    who = np.where(ch != '.', 'base', '').astype('<U4')
    k = key_chars(hid, f, rnd) if hid else np.full(ch.shape, '.', dtype='<U1')
    it = H.item(hair, f)
    if it:
        hc = C.compose([it])
        m = (hc != '.') & (k != CUT)
        ch[m], who[m] = hc[m], 'hair'
    hat = ~np.isin(k, ['.', CUT, SHADE])
    ch[hat], who[hat] = k[hat], 'hat'
    if shade:
        for y, x in zip(*np.nonzero(k == SHADE)):
            if ch[y, x] in step:
                ch[y, x] = step[ch[y, x]]
    return ch, who


def rgba(chars, hid=None, rnd=None):
    return C.render(chars, pal(hid, rnd))


def frame_rgba(hid, hair, f, shade=None, rnd=None):
    return rgba(worn(hid, hair, f, shade, rnd)[0], hid, rnd)


def head_box(f):
    return H.head_box(f)


def key_rgba(hid, f, rnd=None):
    """the hat's sheet cell as the game reads it: the hat's colours, the cut in #ff00ff and (round 2 on) the brim's shade
    in BRIM_MARK (decision 21); round 1's sheet cell leaves the shade out (it had no marker)"""
    k = key_chars(hid, f, rnd)
    p = pal(hid, rnd)
    p[CUT] = MAGENTA
    if (rnd or RND) == 1:
        return C.render(np.where(k == SHADE, '.', k), p)
    p[SHADE] = BRIM_MARK
    return C.render(k, p)


# ---- checks
def extent(hid, f):
    """(left, top, right, bottom) px the key's drawn hat stands past her head part's box (0 inside)"""
    k = key_chars(hid, f)
    ys, xs = np.nonzero(~np.isin(k, ['.', CUT, SHADE]))
    bx, by, bw, bh = head_box(f)
    return max(0, bx - xs.min()), max(0, by - ys.min()), max(0, xs.max() - (bx + bw - 1)), max(0, ys.max() - (by + bh - 1))


def lit_deep(head, x, y):
    """a silhouette pixel in the hat's deep step I open to the outside only upward or leftward (a lit edge, the light top
    left): the selective outline (STANDARD §4)"""
    if head[y, x] != 'I':
        return False
    H_, W_ = head.shape

    def open_(dy, dx):
        yy, xx = y + dy, x + dx
        return not (0 <= yy < H_ and 0 <= xx < W_) or head[yy, xx] == '.'
    return (open_(-1, 0) or open_(0, -1)) and not open_(1, 0) and not open_(0, 1)


def hat_cols(k):
    """per column: (top row, lowest row) of the drawn hat, or None"""
    hat = ~np.isin(k, ['.', CUT, SHADE])
    out = {}
    for x in range(k.shape[1]):
        ys = np.nonzero(hat[:, x])[0]
        if len(ys):
            out[x] = (ys.min(), ys.max())
    return out


def poking(hid, f, ch, who, kind):
    """pixels of `kind` ('hair' or the bald scalp 'scalp') left above the hat in its own columns, or past its end columns
    above the row that end stops on"""
    k = key_chars(hid, f)
    cols = hat_cols(k)
    xl, xr = min(cols), max(cols)
    out = []
    for y, x in zip(*np.nonzero(ch != '.')):
        if kind == 'hair' and who[y, x] != 'hair':
            continue
        if kind == 'scalp' and not (who[y, x] == 'base' and ch[y, x] in SKIN_LETTERS | {'o'} and y < 27):
            continue
        if x in cols:
            bad = y < cols[x][0]
        elif x < xl:
            bad = y <= cols[xl][1]
        elif x > xr:
            bad = y <= cols[xr][1]
        else:
            bad = False
        if bad:
            out.append((int(x), int(y)))
    return out


def ends_show(hid, f):
    """her bob's pixels under the hat's lowest row: how many, and how many the hat or its cut changed"""
    k = key_chars(hid, f)
    low = max(v[1] for v in hat_cols(k).values())
    ch, who = worn(hid, 'bob', f, shade=False)
    bob = C.compose([H.bob(f)])
    m = bob != '.'
    m[:low + 1] = False
    return int(m.sum()), int(((ch != bob) & m).sum())


def check_key(hid, f):
    bad = 0
    if f not in HT.HAT[hid]:
        print(hid, f, 'not drawn')
        return 1
    x0, y0, rows = HT.HAT[hid][f]
    rows = C.part(rows)
    if x0 < 0 or y0 < 0 or x0 + len(rows[0]) > C.FW or y0 + len(rows) > C.FH:
        print(hid, f, 'past the frame', (x0, y0, len(rows[0]), len(rows)))
        bad += 1
    k = key_chars(hid, f)
    letters = set(np.unique(k)) - {'.'}
    extra = letters - hat_letters(hid) - {'o', CUT, SHADE}
    if extra:
        print(hid, f, 'letters that are not the hat\'s, the outline, the cut or the shade', sorted(extra))
        bad += 1
    hat = ~np.isin(k, ['.', CUT, SHADE])
    gate = bad
    for hair in ('bob', 'bald') + EXTRA_HAIRS:
        if hair == EXTRA_HAIRS[0]:
            gate, bad = bad, 0
        ch, who = worn(hid, hair, f)
        m = who == 'hat'
        head = ch
        pr = [p for p in C.lint(head, edge_ok={'o'}) if m[p[2], p[1]] and not lit_deep(head, p[1], p[2])]
        if pr:
            say(hair, hid, f, hair, 'hat fill open to the outside', [(x, y, c) for _, x, y, c in pr][:10])
            bad += 1
        bl = C.compose([H.bald(f)])
        cov = [(int(x), int(y)) for y, x in zip(*np.nonzero(hat | (k == SHADE))) if bl[y, x] in FACE_LETTERS]
        if cov:
            print(hid, f, 'the hat or its shade over her eyes or mouth at', cov[:8])
            bad += 1
        gaps = []
        for y in range(ch.shape[0]):
            for x in range(ch.shape[1]):
                if ch[y, x] != '.':
                    continue
                row = m[y, :x].any() and m[y, x + 1:].any()
                col = m[:y, x].any() and m[y + 1:, x].any()
                near = any(0 <= y + dy < ch.shape[0] and 0 <= x + dx < ch.shape[1] and m[y + dy, x + dx]
                           for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)))
                if near and row and col:
                    gaps.append((x, y))
        if gaps:
            say(hair, hid, f, hair, 'gaps (empty pixels inside the hat)', gaps[:8])
            bad += 1
        # doubled outline: a hat outline pixel right against an outline pixel of the head under it (hair or base), with
        # one of the two inside the silhouette (hair.doubled): two dark rows
        dbl = []
        under = np.where(who != 'hat', ch, '.')
        for y, x in zip(*np.nonzero(m & (ch == 'o'))):
            for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                yy, xx = y + dy, x + dx
                if 0 <= yy < ch.shape[0] and 0 <= xx < ch.shape[1] and under[yy, xx] == 'o' \
                        and H.doubled(ch, None, None, (x, y, xx, yy)):
                    dbl.append((int(x), int(y), int(xx), int(yy)))
        if dbl:
            say(hair, hid, f, hair, 'doubled outline', dbl[:8])
            bad += 1
        if hair != 'bald':
            pk = poking(hid, f, ch, who, 'hair')
            if pk:
                say(hair, hid, f, hair, 'hair poking past the hat above its edge', pk[:10])
                bad += 1
        else:
            pk = poking(hid, f, ch, who, 'scalp')
            if pk:
                print(hid, f, 'the bald scalp past the hat above its edge (the hat does not fit the skull)', pk[:10])
                bad += 1
        pr = C.lint(ch)
        pr = [p for p in pr if not (m[p[2], p[1]] and lit_deep(ch, p[1], p[2]))]
        if pr:
            say(hair, hid, f, hair, 'idle frame 0: fill open to the outside', [(x, y, c) for _, x, y, c in pr][:10])
            bad += 1
    EXTRA_FOUND[(hid, f)] = bad
    bad = gate
    n, chg = ends_show(hid, f)
    if chg:
        print(hid, f, 'her bob under the hat: %d of its %d px below the hat changed' % (chg, n))
        bad += 1
    return bad


EXTRA_FOUND = {}      # (hat, facing) -> problems over hair_f's short family (reported, not gated)
VERBOSE = '-v' in sys.argv


def say(hair, *a):
    if hair in ('bob', 'bald') or VERBOSE:
        print(*a)


def check_hat(hid):
    bad = 0
    for f in FACINGS:
        bad += check_key(hid, f)
    if not bad:
        ext = ' '.join('%s %s' % (f, '/'.join(str(v) for v in extent(hid, f))) for f in FACINGS)
        ends = ' '.join('%s %d' % (f, ends_show(hid, f)[0]) for f in FACINGS)
        print('%s: S E N W keys clean (its letters, the outline, the cut, the shade; no gap, no doubled outline, clear of '
              'the eyes and mouth) worn over her bob and her bald head; the cut clean (no hair or scalp past the hat '
              'above its edge); idle frame 0 lint clean; past her head box (left/top/right/bottom px): %s; her bob\'s '
              'pixels under the hat all shown: %s' % (hid, ext, ends))
    return bad


# ---- night: moonlit luma gaps (core.night), the hat against her skin and her hair
def luma(a):
    return (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0


def dilate(m, r):
    out = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            out |= np.roll(np.roll(m, dy, 0), dx, 1)
    return out


def touch(n, a, b):
    """the moonlit gap where two regions touch: a's pixels within 2 px of b's against b's within 2 px of a's (None
    where either has under 3)"""
    ta, tb = a & dilate(b, 2), b & dilate(a, 2)
    if ta.sum() < 3 or tb.sum() < 3:
        return None
    return abs(np.median(n[ta]) - np.median(n[tb]))


def nightcheck(quiet=False, hair='bob'):
    bad = 0
    for hid in ids():
        for f in FACINGS:
            ch, who = worn(hid, hair, f)
            a = rgba(ch, hid)
            n, g = luma(C.night(a)), luma(C.grey(a))
            lay = (who == 'hat') & (ch != 'o')
            skin = (who == 'base') & np.isin(ch, list(SKIN_LETTERS))
            hr = (who == 'hair') & (ch != 'o')
            gi, gs = np.median(n[lay]), np.median(n[skin])
            sg, hg = touch(n, lay, skin), touch(n, lay, hr)
            ok = (sg is None or sg >= 0.08) and (hg is None or hg >= 0.08)
            if not quiet or not ok:
                print('night %s %s %s: where the hat touches her skin %s, her hair %s; the hat\'s median %.3f against her '
                      'skin\'s %.3f in this facing (%.3f, not gated); grey hat %.3f skin %.3f%s' % (
                          hid, f, hair, 'gap %.3f' % sg if sg is not None else 'nowhere',
                          'gap %.3f' % hg if hg is not None else 'nowhere', gi, gs, abs(gi - gs),
                          np.median(g[lay]), np.median(g[skin]), '' if ok else '  FAIL' if hair == 'bob' else
                          '  (under 0.08)'))
            bad += not ok
    return bad


def silhouette(hid, f, rnd=None):
    """the hat's drawn pixels (its letters and outline; not the cut or the shade) in frame space"""
    return ~np.isin(key_chars(hid, f, rnd), ['.', CUT, SHADE])


def lower_edge(m):
    """the silhouette's lowest row per column, as runs 'x0-x1:row'"""
    runs, cur = [], None
    for x in range(m.shape[1]):
        ys = np.nonzero(m[:, x])[0]
        if not len(ys):
            continue
        y = int(ys.max())
        if cur and cur[2] == y and cur[1] == x - 1:
            cur[1] = x
        else:
            cur = [x, x, y]
            runs.append(cur)
    return ' '.join('%d-%d:%d' % tuple(r) if r[0] != r[1] else '%d:%d' % (r[0], r[2]) for r in runs)


def luma_hex(h):
    return (0.299 * int(h[1:3], 16) + 0.587 * int(h[3:5], 16) + 0.114 * int(h[5:7], 16)) / 255.0


def measures():
    """round 2's rulings, measured (printed; the shade's steps gated): the brim's shade never into a deep step; each hat's
    lower edge per facing; the cap's and the beanie's outlines apart facing S and N (round 1 beside it); the straw crown
    against her skull; the bucket crown's height; the beanie cuff's step past the crown; each palette's value steps"""
    bad = 0
    into = sorted(k for k, v in STEP.items() if v in DEEP and v != k)
    if into:
        print('the brim\'s shade steps into a deep step from', into)
        bad += 1
    else:
        print('the brim\'s shade: never into a deep step (%s stay as they are)' % ' '.join(sorted(DEEP)))
    for hid in ids():
        print('%s lower edge (x-range:row): %s' % (hid, '; '.join('%s %s' % (f, lower_edge(silhouette(hid, f)))
                                                                    for f in FACINGS)))
    for f in 'SN':
        out = []
        for rnd in (1, 2):
            a, b = silhouette('cap', f, rnd), silhouette('beanie', f, rnd)
            out.append('round %d %d px of %d (%.0f%%)' % (rnd, (a ^ b).sum(), (a | b).sum(), 100.0 * (a ^ b).sum() / (a | b).sum()))
        print('cap against beanie facing %s, the silhouettes apart: %s' % (f, ', '.join(out)))
    bl = C.compose([H.bald('S')]) != '.'
    skull = max(int(bl[y].sum()) for y in range(26))            # over the ears (her ears' tops on row 26)
    ears = max(int(bl[y].sum()) for y in range(bl.shape[0]))
    for rnd in (1, 2):
        k = key_chars('straw', 'S', rnd)
        band = min(y for y in range(k.shape[0]) if np.isin(k[y], list('adfh')).any())
        print('straw round %d: the crown %d px wide at its band (the band and its outline); her bald skull %d px over '
              'the ears (%d with them)' % (rnd, int(np.isin(k[band], list('adfh')).sum()) + 2, skull, ears))
    for rnd in (1, 2):
        k = key_chars('bucket', 'S', rnd)
        m = silhouette('bucket', 'S', rnd)
        top = int(np.nonzero(m.any(1))[0].min())
        seam = min(y for y in range(k.shape[0]) if (np.isin(k[y], ['I', 'L']).sum() >= 16))
        print('bucket round %d: the crown %d rows from its top to the seam' % (rnd, seam - top))
    for rnd in (1, 2):
        pal_ = tables(rnd)[1]
        print('values round %d: %s' % (rnd, '; '.join('%s %s (largest step %.2f)' % (
            hid, ' '.join('%.2f' % luma_hex(pal_[hid][c]) for c in 'ILOPS' if c in pal_[hid]),
            max(abs(luma_hex(pal_[hid][a]) - luma_hex(pal_[hid][b])) for a, b in zip('ILOP', 'LOPS')
                if a in pal_[hid] and b in pal_[hid])) for hid in ids())))
    return bad


def check():
    bad = 0
    # with no hat the composition is her locked idle frame 0 (the bald head under her bob)
    for f in FACINGS:
        a = rgba(worn(None, 'bob', f)[0])
        t = rgba(C.compose(SM.idle_rest(B, f)))
        n = int((a != t).any(-1).sum())
        if n:
            print('no hat %s: %d px from her locked idle frame 0' % (f, n))
            bad += 1
    for hid in ids():
        bad += check_hat(hid)
    bad += nightcheck(quiet=False)
    nb = nightcheck(quiet=True, hair='bald')
    print('night over her bald head (context, not gated: the brim\'s shade darkens the scalp right under the edge): %s'
          % ('every contact 0.08 or more' if not nb else '%d of 16 keys under 0.08 at a contact (printed above)' % nb))
    found = {k: v for k, v in EXTRA_FOUND.items() if v}
    print('the cut over hair_f\'s short family (%s; reported, not gated): %s' % (
        ', '.join(EXTRA_HAIRS), 'clean in every hat and facing' if not found else
        'problems in ' + ', '.join('%s %s' % k for k in sorted(found))))
    bad += measures()
    return bad


# ---- views
def label_sheet(rows, labels, cols, scale, pad=4, tw=64):
    return H.label_sheet(rows, labels, cols, scale, pad=pad, tw=tw)


HEAD_CROP = (2, 6, 46, 46)      # x0, y0, x1, y1: the heads with their brims


def view(outdir, hids):
    os.makedirs(outdir, exist_ok=True)
    rows, labels = [], []
    for hair in ('bob', 'bald'):
        for h in hids:
            rows.append([frame_rgba(h, hair, f) for f in FACINGS])
            labels.append('%s %s' % (h, hair))
    for nm, fn in (('', None), ('_grey', C.grey), ('_night', C.night)):
        rr = [[fn(a) if fn else a for a in r] for r in rows]
        for s in (1, 4):
            label_sheet(rr, labels, list(FACINGS), s, tw=90).save(os.path.join(outdir, 'view%s_%dx.png' % (nm, s)))
    x0, y0, x1, y1 = HEAD_CROP
    label_sheet([[a[y0:y1, x0:x1] for a in r] for r in rows], labels, list(FACINGS), 8, tw=90).save(
        os.path.join(outdir, 'heads_8x.png'))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        sys.exit(1 if check() else 0)
    elif cmd == 'night':
        sys.exit(1 if nightcheck() else 0)
    elif cmd == 'view':
        view(sys.argv[2], sys.argv[3].split(',') if len(sys.argv) > 3 else ids())
    elif cmd == 'judge':
        import hats_judge
        hats_judge.main(sys.argv[2])
