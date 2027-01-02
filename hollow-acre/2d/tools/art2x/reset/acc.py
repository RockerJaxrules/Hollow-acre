#!/usr/bin/env python3
"""acc.py: her glasses and head accessories (acc_f.py) worn on her locked idle frame 0, their checks and the critic
folder (P1 B8).

    python3 -I acc.py check                  every item key (below); exit 1 on a problem
    python3 -I acc.py night                  each item's moonlit value gaps where it touches her skin and her hair
    python3 -I acc.py judge <folder>         the critic folder (acc_judge.main): write it to judge/ (gitignored) or the
                                             scratchpad
    python3 -I acc.py view <outdir> [ids]    working views (1x, 4x, grey, night, heads 8x) of the given items, worn
                                             over her bob and over her bald head
    python3 -I acc.py sheets <outdir> [ids]  the items' layer sheets and their JSON, for spr/sh/pl (the install behind
                                             ?sh=1): each item's own part and its under-hair part, on the walking sheet
                                             and the five tool sheets, in every cell her installed body draws
    python3 -I acc.py frames [-v]            every installed frame wearing each item: no fill open to the outside
    python3 -I acc.py truth <file> [ids]     a hash of every installed frame of her body wearing each item, as the
                                             game's layers must compose it (the install's test compares the page's)

How an item is worn here (src/wardrobe378.js wdLayers; P1_ROLLOUT §1.2, §3.0):
  - the layers by depth: her base and clothes (the bald head, hair_f.BALD, under everything of the head), the item's
    UNDER-HAIR part (acc_f.ACC_U, depth 64: just under the hair), the hair (65), the item's own part (acc_f.ACC) at
    its slot's depth (neck and ear 70, glasses 75, headacc 85), over both;
  - THE HAIR'S CUT: what the hair hides of an item (a temple arm running back to the ear, an earring's hook in the
    lobe, a scarf's turn under the nape's hair) is typed in the under-hair part, so any hair lying there covers it
    and no hair needs a mask of its own: over the bald head the whole item shows, over her bob its hidden pixels are
    left out one whole pixel at a time. Today's engine has the same idea for one facing (the flag underHairN: the
    rows facing N at the hair's depth less one); the reset's under-hair part is that for any pixel of any facing, a
    second sheet of the item (acc_f.SHEET_U);
  - nothing is cut out of the hair or the face: an item has no mark.

The checks:
  - each key: only its item's letters (acc_f.ACC_PAL) and the outline o; letters only (no soft alpha); inside the
    frame; how far it stands past her head part's box (only an item listed in acc_f.PAST_BOX may: the scarf's knot
    and tails; reported); the facings that show nothing (acc_f.NOTHING) hold no drawing;
  - worn over her bob and over her bald head: no fill pixel of the item open to the outside (the item's outline only
    on the silhouette; its deep step I may stand for the outline on a lit edge, open only upward or leftward:
    STANDARD §4); a ring's hole (acc_f.HOLES) is not the outside; no gap in any other item; no doubled outline (item
    outline pixels lying right against an outline of the head that shows along 2 px or more, with one of the two
    inside the silhouette; one outline ending on another is a join); her idle frame 0 worn with the item passes
    core.lint. An item that lies ON the head (acc_f.ATOP: the eyepatch's strap) is drawn only where the layers under
    it have a pixel inside their outline, so it ends at the head's edge on any head; one that stands on her hair's own
    volume (acc_f.ON_HAIR: the bow) is drawn for her bob: over the bald head it is reported, not gated (-v prints it);
  - her eyes and mouth (acc_f.EYES): 'clear' items cover none of her eye or mouth pixels; 'through' (the round
    glasses) covers none of her whites, irises or glints (how many lid and lash pixels it lies on is printed);
    'hidden' (the shades) covers every eye pixel the facing shows, lids too; 'patch' (the eyepatch) covers every
    pixel of her LEFT eye where the facing shows it (the screen's right facing S, the near eye facing W) and none of
    her right eye; no item covers her mouth;
  - the hair's cut clean: over her bob no under-hair pixel is left showing alone (each one that shows touches
    another pixel of the item that shows); how many of them her bob hides is printed;
  - the sides (acc_f.SIDE, STANDARD §7): an item worn on her left sits on the screen's right facing S and on its left
    facing N;
  - the hoops: 2 px or more of metal showing per hoop in every facing that shows one (printed);
  - night (STANDARD §3, §9; CLOTHES2 "Night is a FAIL for head pieces"): where the item's fill touches her skin, and
    where it touches her hair, the two are 0.08 or more apart by moonlight (each one's fill within 2 px of the
    other's, the medians), OR the item's own outline parts them (no fill pixel of the item lies 4-beside that skin
    or hair: a dark edge all along the contact). What shows through a ring's hole is not a contact (it is seen
    inside the ring's dark edge). Which of the two passes each contact is printed. Gated on her own look (her bob);
    over the bald head it is printed.
Nothing is drawn here: every pixel is one typed in acc_f.py, hair_f.py or grids_f.py.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import core as C
import sample as SM
import grids_f as F
import hair as H
import acc_f as AF

B = 'f'
FACINGS = 'SENW'
FACE_LETTERS = set('wgijp')
SKIN_LETTERS = set('1234b')
Z_UNDER = 64            # the under-hair part's depth: the hair's (65) less one


def ids():
    return list(AF.ACC)


def pal(aid=None):
    p = dict(C.PAL[B])
    if aid:
        p.update(AF.ACC_PAL[aid])
    return p


def drawn(aid, f, under=False):
    t = AF.ACC_U if under else AF.ACC
    return f in t.get(aid, {})


def key_of(aid, key, under=False):
    """the drawing an item wears on a head key: the key's own where it is drawn (what hangs trails: acc_f), a swing's
    thrown head (_up, _up2) the trailing one, else the facing's rest drawing (her face holds still under every key)"""
    t = (AF.ACC_U if under else AF.ACC).get(aid, {})
    f = key.split('_')[0]
    for k in (key, f + '_lag' if '_up' in key else key, f):
        if k in t:
            return k
    return None


def key_chars(aid, key, under=False):
    """the item's drawing for a head key (a facing: its rest key) in frame space: its own part, or its under-hair part"""
    k = key_of(aid, key, under)
    if k is None:
        return np.full((C.FH, C.FW), '.', dtype='<U1')
    x0, y0, rows = (AF.ACC_U if under else AF.ACC)[aid][k]
    return C.compose([(C.part(rows), x0, y0)])


def head_index(L, f):
    head = C.part(getattr(F, 'HEAD_' + f)[2])
    i = [k for k, l in enumerate(L) if l[0] == head]
    assert len(i) == 1, (f, i)
    return i[0]


def worn(aid, hair, f):
    """her idle frame 0 facing f with her head part replaced by the bald head, the item's under-hair part, the hair
    item (hair.item: 'bob', 'bald' or a hair_f item) and the item's own part over all. -> (letters, who): who names
    each pixel's layer ('base', 'accu' the under-hair part where it shows, 'hair', 'acc'); aid None: no item"""
    L = SM.idle_rest(B, f)
    i = head_index(L, f)
    assert not L[i + 1:], 'a part over the head'
    ch = C.compose(L[:i] + [H.bald(f)])
    who = np.where(ch != '.', 'base', '').astype('<U4')
    if aid:
        k = key_chars(aid, f, under=True)
        m = k != '.'
        ch[m], who[m] = k[m], 'accu'
    it = H.item(hair, f)
    if it:
        hc = C.compose([it])
        m = hc != '.'
        ch[m], who[m] = hc[m], 'hair'
    if aid:
        k = key_chars(aid, f)
        m = k != '.'
        if aid in AF.ATOP:
            m &= inside(ch != '.')
        ch[m], who[m] = k[m], 'acc'
    return ch, who


def inside(m):
    """the pixels of a drawn mask that lie inside its outline: drawn, with all four neighbours drawn (an item that lies ON
    the head, acc_f.ATOP, is drawn only there: src/sh1.js shCompose)"""
    o = m.copy()
    o[1:] &= m[:-1]; o[:-1] &= m[1:]; o[:, 1:] &= m[:, :-1]; o[:, :-1] &= m[:, 1:]
    o[0] = o[-1] = False
    o[:, 0] = o[:, -1] = False
    return o


def rgba(chars, aid=None):
    return C.render(chars, pal(aid))


def frame_rgba(aid, hair, f):
    return rgba(worn(aid, hair, f)[0], aid)


def key_rgba(aid, f, under=False):
    """the item's sheet cell as the game reads it: its own part (sheet pl_<slot>_<id>) or its under-hair part (the
    same name with acc_f.SHEET_U), in its first picks, at its place in the 48x64 frame"""
    return C.render(key_chars(aid, f, under), pal(aid))


def head_box(f):
    return H.head_box(f)


def item_mask(who):
    return (who == 'acc') | (who == 'accu')


# ---- checks
def extent(aid, f):
    """(left, top, right, bottom) px the key's drawing (both parts) stands past her head part's box (0 inside)"""
    k = (key_chars(aid, f) != '.') | (key_chars(aid, f, True) != '.')
    ys, xs = np.nonzero(k)
    if not len(ys):
        return (0, 0, 0, 0)
    bx, by, bw, bh = head_box(f)
    return (max(0, bx - int(xs.min())), max(0, by - int(ys.min())), max(0, int(xs.max()) - (bx + bw - 1)),
            max(0, int(ys.max()) - (by + bh - 1)))


def holes(ch, m):
    """empty pixels enclosed by the item: the item on both sides of it along its row and along its column, and beside
    it (a ring's hole where it hangs past the head)"""
    out = []
    Hh, Ww = ch.shape
    for y in range(Hh):
        for x in range(Ww):
            if ch[y, x] != '.':
                continue
            row = m[y, :x].any() and m[y, x + 1:].any()
            col = m[:y, x].any() and m[y + 1:, x].any()
            near = any(0 <= y + dy < Hh and 0 <= x + dx < Ww and m[y + dy, x + dx]
                       for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)))
            if near and row and col:
                out.append((x, y))
    return out


def lit_deep(ch, x, y):
    """a silhouette pixel in the item's deep step I open to the outside only upward or leftward (a lit edge, the light
    top left): the selective outline (STANDARD §4)"""
    if ch[y, x] != 'I':
        return False
    Hh, Ww = ch.shape

    def open_(dy, dx):
        yy, xx = y + dy, x + dx
        return not (0 <= yy < Hh and 0 <= xx < Ww) or ch[yy, xx] == '.'
    return (open_(-1, 0) or open_(0, -1)) and not open_(1, 0) and not open_(0, 1)


def eyes(f):
    """her eye and mouth pixels in facing f, from the bald head: {(x, y): letter} of w g i j p, and her lid and lash
    pixels (the outline pixels 8-beside an eye pixel, on or above the eye's own rows)"""
    bl = C.compose([H.bald(f)])
    eye = {(int(x), int(y)): str(bl[y, x]) for y, x in zip(*np.nonzero(np.isin(bl, list(FACE_LETTERS))))}
    lids = set()
    for (x, y), c in eye.items():
        if c == 'p':
            continue
        for dy in (-1, 0):
            for dx in (-2, -1, 0, 1, 2):
                yy, xx = y + dy, x + dx
                if 0 <= yy < bl.shape[0] and 0 <= xx < bl.shape[1] and bl[yy, xx] == 'o' and abs(dx) <= (1 if dy else 2):
                    if any((xx + a, yy + b) in eye and eye[(xx + a, yy + b)] != 'p'
                           for a in (-1, 0, 1) for b in (-1, 0, 1)):
                        lids.add((xx, yy))
    return eye, lids


def check_eyes(aid, f):
    """the item against her eyes and mouth, by its acc_f.EYES kind -> (problems, a note)"""
    kind = AF.EYES.get(aid, 'clear')
    eye, lids = eyes(f)
    ch, who = worn(aid, 'bob', f)
    cov = {p: c for p, c in eye.items() if item_mask(who)[p[1], p[0]]}
    lidc = [p for p in lids if item_mask(who)[p[1], p[0]]]
    mouth = [p for p, c in cov.items() if c == 'p']
    eyec = {p: c for p, c in cov.items() if c != 'p'}
    alleye = {p: c for p, c in eye.items() if c != 'p'}
    bad, note = 0, ''
    if mouth:
        print(aid, f, 'covers her mouth at', mouth)
        bad += 1
    if kind == 'clear':
        if eyec or lidc:
            print(aid, f, 'covers her eyes at', sorted(eyec)[:8], 'lids', sorted(lidc)[:8])
            bad += 1
    elif kind == 'through':
        if eyec:
            print(aid, f, 'the glasses cover her whites, irises or glints at', sorted(eyec)[:8])
            bad += 1
        note = 'her %d eye px all show (%d of %d lid and lash px under the rims)' % (len(alleye), len(lidc), len(lids))
    elif kind == 'hidden':
        left = sorted(set(alleye) - set(eyec)) + sorted(lids - set(lidc))
        if alleye and left:
            print(aid, f, 'the shades leave eye or lid pixels showing at', left[:10])
            bad += 1
        note = 'her %d eye px and %d lid px all hidden' % (len(alleye), len(lids)) if alleye else ''
    elif kind == 'patch':
        # her LEFT eye: the screen's right facing S (x over the face's middle), the one eye facing W; facing E her
        # right eye shows and must stay clear
        if f == 'S':
            mid = np.mean([p[0] for p in alleye])
            mine = {p for p in alleye if p[0] > mid}
            minel = {p for p in lids if p[0] > mid}
        elif f == 'W':
            mine, minel = set(alleye), set(lids)
        else:
            mine, minel = set(), set()
        left = sorted(mine - set(eyec)) + sorted(minel - set(lidc))
        other = sorted(set(eyec) - mine) + sorted(set(lidc) - minel)
        if left:
            print(aid, f, 'the patch leaves her left eye showing at', left[:10])
            bad += 1
        if other:
            print(aid, f, 'the patch or its strap covers her right eye at', other[:10])
            bad += 1
        note = ('her left eye hidden (%d eye px, %d lid px); her right eye clear' % (len(mine), len(minel))) if mine \
            else 'her right eye clear' if alleye else ''
    return bad, note


def doubled_at(ch, who, minrun=2):
    """item outline pixels lying right against an outline of the head or body that shows, along a run of minrun px or
    more (two dark rows side by side), with one of the two inside the silhouette (hair.doubled). One outline ending on
    another (a strap meeting the head's edge, a ring's corner on the jaw's line) is a join, not a doubled line; a
    strap that lies ON the head (acc_f.ATOP) is typed two px a row, so its end on the head's edge is a join of two"""
    m = item_mask(who)
    pairs = set()
    for y, x in zip(*np.nonzero(m & (ch == 'o'))):
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            yy, xx = y + dy, x + dx
            if 0 <= yy < ch.shape[0] and 0 <= xx < ch.shape[1] and not m[yy, xx] and ch[yy, xx] == 'o' \
                    and H.doubled(ch, None, None, (x, y, xx, yy)):
                pairs.add((int(x), int(y), dx, dy))
    out = []
    for x, y, dx, dy in sorted(pairs):
        # the run goes across the pair's direction: how many pixels along it have the same pair
        n = 1
        for sgn in (1, -1):
            k = 1
            while (x + sgn * k * dy, y + sgn * k * dx, dx, dy) in pairs:
                n += 1
                k += 1
        if n >= minrun:
            out.append((x, y, x + dx, y + dy))
    return out


BALD_FOUND = {}       # (item, facing) -> problems over the bald head of an item that lies on her hair (reported, not gated)
VERBOSE = '-v' in sys.argv


def say(aid, hair, *a):
    if not (hair == 'bald' and aid in AF.ON_HAIR) or VERBOSE:
        print(*a)


def check_key(aid, f):
    bad = 0
    nothing = f in AF.NOTHING.get(aid, '')
    if nothing:
        if drawn(aid, f) or drawn(aid, f, True):
            print(aid, f, 'is listed as showing nothing but has a drawing')
            bad += 1
        return bad
    if not drawn(aid, f) and not drawn(aid, f, True):
        print(aid, f, 'not drawn')
        return 1
    for under in (False, True):
        if not drawn(aid, f, under):
            continue
        x0, y0, rows = (AF.ACC_U if under else AF.ACC)[aid][f]
        rows = C.part(rows)
        if x0 < 0 or y0 < 0 or x0 + len(rows[0]) > C.FW or y0 + len(rows) > C.FH:
            print(aid, f, 'past the frame', (x0, y0, len(rows[0]), len(rows)))
            bad += 1
        k = key_chars(aid, f, under)
        extra = set(np.unique(k)) - {'.', 'o'} - set(AF.ACC_PAL[aid])
        if extra:
            print(aid, f, 'letters that are not the item\'s or the outline', sorted(extra))
            bad += 1
    both = (key_chars(aid, f) != '.') & (key_chars(aid, f, True) != '.')
    if both.any():
        print(aid, f, 'a pixel typed in both parts at', [(int(x), int(y)) for y, x in zip(*np.nonzero(both))][:8])
        bad += 1
    ext = extent(aid, f)
    if any(ext) and aid not in AF.PAST_BOX:
        print(aid, f, 'stands past her head part\'s box (left/top/right/bottom px)', ext)
        bad += 1
    for hair in ('bob', 'bald'):
        found = 0
        ch, who = worn(aid, hair, f)
        m = item_mask(who)
        hs = holes(ch, m)
        if hs and aid not in AF.HOLES:
            found += 1
            say(aid, hair, aid, f, hair, 'gaps (empty pixels inside the item)', hs[:8])
        if aid in AF.HOLES:
            # a ring's own hole, from its key (both parts): still its hole where the hair hides half the ring
            kk = np.where(key_chars(aid, f) != '.', key_chars(aid, f), key_chars(aid, f, True))
            hs = [p for p in holes(kk, kk != '.') if ch[p[1], p[0]] == '.']
        filled = ch.copy()
        for x, y in hs:
            filled[y, x] = 'o'
        pr = [p for p in C.lint(filled) if not (m[p[2], p[1]] and lit_deep(filled, p[1], p[2]))]
        if pr:
            found += 1
            say(aid, hair, aid, f, hair, 'idle frame 0: fill open to the outside', [(x, y, str(c)) for _, x, y, c in pr][:10])
        dbl = doubled_at(ch, who, 3 if aid in AF.ATOP else 2)
        if dbl:
            found += 1
            say(aid, hair, aid, f, hair, 'doubled outline', dbl[:8])
        if hair == 'bald' and aid in AF.ON_HAIR:
            BALD_FOUND[(aid, f)] = found
        else:
            bad += found
    # the hair's cut clean: over her bob no under-hair pixel shows alone
    ch, who = worn(aid, 'bob', f)
    m = item_mask(who)
    lone = []
    for y, x in zip(*np.nonzero(who == 'accu')):
        if not any(m[y + dy, x + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1)
                   if (dy or dx) and 0 <= y + dy < ch.shape[0] and 0 <= x + dx < ch.shape[1]):
            lone.append((int(x), int(y)))
    if lone:
        print(aid, f, 'under-hair pixels left showing alone over her bob', lone[:8])
        bad += 1
    if not m.any():
        print(aid, f, 'nothing of the item shows over her bob (list the facing in acc_f.NOTHING or draw it)')
        bad += 1
    b, _ = check_eyes(aid, f)
    bad += b
    return bad


def shown(aid, f, hair='bob'):
    """(own part px, under-hair px typed, under-hair px the hair hides) for the item worn over the hair"""
    ch, who = worn(aid, hair, f)
    nu = int((key_chars(aid, f, True) != '.').sum())
    return int((who == 'acc').sum()), nu, nu - int((who == 'accu').sum())


def bbox(m):
    ys, xs = np.nonzero(m)
    return (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())) if len(ys) else None


def check_side(aid):
    bad = 0
    if AF.SIDE.get(aid) != 'left':
        return 0
    for f, want in (('S', 'right'), ('N', 'left')):
        if f in AF.NOTHING.get(aid, ''):
            continue
        k = key_chars(aid, f)
        fill = ~np.isin(k, ['.', 'o'])
        xs = np.nonzero(fill)[1]
        side = 'right' if xs.mean() > 23.5 else 'left'
        if side != want:
            print(aid, f, 'worn on her left: its fill should sit on the screen\'s %s, it sits on the %s (mean x %.1f)'
                  % (want, side, xs.mean()))
            bad += 1
    return bad


def metal_shown(aid, f):
    """per hoop (each connected run of columns the item shows in), its metal px showing over her bob"""
    ch, who = worn(aid, 'bob', f)
    m = item_mask(who) & (ch != 'o')
    cols = np.nonzero(m.any(0))[0]
    groups, cur = [], []
    for x in cols:
        if cur and x - cur[-1] > 2:
            groups.append(cur)
            cur = []
        cur.append(int(x))
    if cur:
        groups.append(cur)
    return [int(m[:, g[0]:g[-1] + 1].sum()) for g in groups]


def check_item(aid):
    bad = 0
    for f in FACINGS:
        bad += check_key(aid, f)
    bad += check_side(aid)
    if aid in AF.HOLES:
        for f in FACINGS:
            if f in AF.NOTHING.get(aid, ''):
                continue
            ms = metal_shown(aid, f)
            if not ms or min(ms) < 2:
                print(aid, f, 'under 2 px of metal showing on a hoop', ms)
                bad += 1
    if not bad:
        seen = [f for f in FACINGS if f not in AF.NOTHING.get(aid, '')]
        parts = []
        for f in seen:
            own, nu, hid = shown(aid, f)
            ch, who = worn(aid, 'bob', f)
            x0, y0, x1, y1 = bbox(item_mask(who))
            note = check_eyes(aid, f)[1]
            parts.append('%s %dx%d at x%d-%d y%d-%d, %d px%s%s%s' % (
                f, x1 - x0 + 1, y1 - y0 + 1, x0, x1, y0, y1, own + nu - hid,
                ' (%d of its %d under-hair px hidden by her bob)' % (hid, nu) if nu else '',
                ', past her head box l/t/r/b %s' % '/'.join(str(v) for v in extent(aid, f)) if any(extent(aid, f)) else '',
                '; ' + note if note else ''))
        print('%s (%s, depth %d%s): keys clean (its letters and the outline only; no fill open to the outside, no gap, no '
              'doubled outline; idle frame 0 lint clean) over her bob%s; shows nothing facing %s. %s%s' % (
                  aid, AF.SLOT[aid][0], AF.SLOT[aid][1],
                  ', its under-hair part %d' % Z_UNDER if aid in AF.ACC_U else '',
                  '' if aid in AF.ON_HAIR else ' and her bald head',
                  ' '.join(AF.NOTHING.get(aid, '')) or 'no side (it is seen from all four)', ' | '.join(parts),
                  ' | metal px showing per hoop: ' + ', '.join('%s %s' % (f, '+'.join(str(v) for v in metal_shown(aid, f)))
                                                               for f in seen) if aid in AF.HOLES else ''))
    return bad


# ---- night: moonlit luma gaps (core.night), the item against her skin and her hair where they touch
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
    where either has under 2)"""
    ta, tb = a & dilate(b, 2), b & dilate(a, 2)
    if ta.sum() < 2 or tb.sum() < 2:
        return None
    return abs(np.median(n[ta]) - np.median(n[tb]))


def beside(a, b):
    """how many of a's pixels lie 4-beside one of b's"""
    nb = np.zeros_like(b)
    nb[1:] |= b[:-1]; nb[:-1] |= b[1:]; nb[:, 1:] |= b[:, :-1]; nb[:, :-1] |= b[:, 1:]
    return int((a & nb).sum())


def contacts(aid, f, hair='bob'):
    """-> {'skin': (gap or None, item fill px 4-beside it, ok), 'hair': ...} by moonlight"""
    ch, who = worn(aid, hair, f)
    a = rgba(ch, aid)
    n = luma(C.night(a))
    lay = item_mask(who) & (ch != 'o')
    skin = (who == 'base') & np.isin(ch, list(SKIN_LETTERS))
    hr = (who == 'hair') & (ch != 'o')
    if aid in AF.HOLES:
        # what shows through a ring's hole is seen inside its dark edge: not a contact
        hole = np.zeros_like(lay)
        blank = np.where(item_mask(who), ch, '.')
        for x, y in holes(blank, item_mask(who)):
            hole[y, x] = True
        skin, hr = skin & ~hole, hr & ~hole
    out = {}
    for nm, reg in (('skin', skin), ('hair', hr)):
        g = touch(n, lay, reg)
        d = beside(lay, reg)
        out[nm] = (g, d, g is None or g >= 0.08 or d == 0)
    return out


def nightcheck(quiet=False, hair='bob'):
    bad = 0
    for aid in ids():
        for f in FACINGS:
            if f in AF.NOTHING.get(aid, ''):
                continue
            try:
                c = contacts(aid, f, hair)
            except KeyError as e:        # a letter with no colour: already reported by check_key
                print('night %s %s %s: not measured (%s)' % (aid, f, hair, e))
                bad += 1
                continue
            ok = all(v[2] for v in c.values())

            def say(nm):
                g, d, k = c[nm]
                if g is None:
                    return 'her %s nowhere' % nm
                return 'her %s gap %.3f%s' % (nm, g, '' if g >= 0.08 else
                                              ' (its outline parts them: no fill 4-beside)' if d == 0 else
                                              ' UNDER 0.08 with %d fill px 4-beside' % d)
            if not quiet or not ok:
                print('night %s %s %s: %s; %s%s' % (aid, f, hair, say('skin'), say('hair'),
                                                    '' if ok else '  FAIL' if hair == 'bob' else '  (not gated)'))
            bad += not ok
    return bad


def check():
    bad = 0
    # with no item the composition is her locked idle frame 0 (the bald head under her bob)
    for f in FACINGS:
        a = rgba(worn(None, 'bob', f)[0])
        t = rgba(C.compose(SM.idle_rest(B, f)))
        n = int((a != t).any(-1).sum())
        if n:
            print('no item %s: %d px from her locked idle frame 0' % (f, n))
            bad += 1
    print('no item: bald + her bob is her locked idle frame 0, 0 px, S E N W' if not bad else 'no item: FAIL')
    for aid in ids():
        bad += check_item(aid)
    bad += nightcheck(quiet=False)
    nb = nightcheck(quiet=True, hair='bald')
    print('night over her bald head (context, not gated): %s' % (
        'every contact passes' if not nb else '%d keys with a contact under 0.08 and unparted (printed above)' % nb))
    found = sorted(k for k, v in BALD_FOUND.items() if v)
    print('the items that lie on her hair (%s) over her bald head (reported, not gated: each is drawn on her bob\'s own '
          'volume; -v prints them): %s' % (', '.join(AF.ON_HAIR), 'clean' if not found else
                                          'past the skull in ' + ', '.join('%s %s' % k for k in found)))
    return bad


# ---- the sheets (the install behind ?sh=1, P1_ROLLOUT §4): each item's own part and its under-hair part as layer sheets
# in today's layout, one cell per installed frame of her body (sheet.py's own installed cells: the walking sheet's and
# the five tool sheets'), the item's key drawing placed by the head table as her bob is
def shift(a, dx, dy):
    o = np.full(a.shape, '.', dtype=a.dtype)
    Hh, Ww = a.shape
    for y, x in zip(*np.nonzero(a != '.')):
        if 0 <= y + dy < Hh and 0 <= x + dx < Ww:
            o[y + dy, x + dx] = a[y, x]
    return o


def installed_cells():
    """{tool group: [(frame name, its cells, head key, dx, dy, FRONT)]} for every cell her installed body draws ('' the
    walking sheet). FRONT: the pixels of the frame's parts pasted after her head part (an arm or a hand raised in
    front of her head): an item's pixel there is left out, as her hair's is"""
    import sheet as SH
    lay, table, keys, letters = SH.build(B)
    lay2, let2 = SH.install_only(B, lay, letters)
    T = SH.tool_lock_frames(B)
    tlay, tlet = SH.tool_install(B, keys, table, T)
    frames = SM.frames(B)
    hk = SH.head_key_parts(B)

    def front(name, parts, key):
        head = C.part(hk[key]['head'][0])
        i = [k for k, l in enumerate(parts) if C.part(l[0]) == head]
        assert len(i) == 1, (name, key, i)
        ch, own = SH.compose_owned(parts)
        hx0, hy0 = parts[i[0]][1], parts[i[0]][2]
        m = np.zeros(own.shape, bool)
        for k in range(i[0] + 1, len(parts)):
            rows, x0, y0 = parts[k]
            rows = C.part(rows)
            inside = x0 >= hx0 and y0 >= hy0 and x0 + len(rows[0]) <= hx0 + len(head[0]) and y0 + len(rows) <= hy0 + len(head)
            if inside and set(''.join(rows)) <= FACE_OVER:
                continue                    # her own face redrawn over her head (the blink's lids): under an item, as her face is
            m |= own == k
        return m
    out = {'': []}
    for name, (ch, cells) in let2.items():
        key, dx, dy = table[name]
        out[''].append((name, cells, key, dx, dy, front(name, frames[name], key)))
        for c in cells:
            FRAME_OF[('', c)] = (ch, lay2['hair'][c])
    for t, F_ in tlet.items():
        out[t] = []
        for name, (ch, cells) in F_.items():
            key, dx, dy = table[name]
            p = name.split('_')
            parts = SM.thrust_frame(B, p[2], int(p[3]), p[1]) if len(p) == 4 else frames[name]
            out[t].append((name, cells, key, dx, dy, front(name, parts, key)))
            for c in cells:
                FRAME_OF[(t, c)] = (ch, tlay[t]['hair'][c])
    return out


FRAME_OF = {}       # (tool group, cell) -> (the frame's letters as locked, her hair's layer in that cell), by installed_cells


def cell_truth(aid, cells=None):
    """{(tool group, row, col): rgba}: every installed frame of her body wearing the item, laid as the game's layers lay
    it: the frame, the item's under-hair part wherever her hair's layer has no pixel, then the item's own part, each
    without the pixels a part in front of her head covers. What the game's composer must give, pixel for pixel"""
    cells = cells or installed_cells()
    out = {}
    for t, L in cells.items():
        for name, cs, key, dx, dy, front in L:
            ku = np.where(front, '.', shift(key_chars(aid, key, True), dx, dy))
            ko = np.where(front, '.', shift(key_chars(aid, key), dx, dy))
            for c in cs:
                ch, hair = FRAME_OF[(t, c)]
                ch = ch.copy()
                m = (ku != '.') & (hair == '.')
                ch[m] = ku[m]
                m = ko != '.'
                if aid in AF.ATOP:
                    m &= inside(ch != '.')
                ch[m] = ko[m]
                out[(t, c[0], c[1])] = rgba(ch, aid)
    return out


def fnv(a):
    """a frame's hash, as the page's (transparent pixels count as 0 0 0 0)"""
    a = a.copy()
    a[a[..., 3] == 0] = 0
    h = 2166136261
    for v in a.astype(np.uint32).ravel().tolist():
        h = ((h ^ v) * 16777619) & 0xffffffff
    return h


def truth_json(path, aids=None):
    """write {item: {'<tool>|<row>|<col>': hash}} of cell_truth, and the plain frames with no item under '-'"""
    import json
    cells = installed_cells()
    out = {'-': {'%s|%d|%d' % (t, c[0], c[1]): fnv(C.render(ch, C.PAL[B])) for (t, c), (ch, hair) in FRAME_OF.items()}}
    for aid in aids or ids():
        out[aid] = {'%s|%d|%d' % k: fnv(v) for k, v in cell_truth(aid, cells).items()}
    json.dump(out, open(path, 'w'))
    print('wrote', path, {k: len(v) for k, v in out.items()})


def keys_json(aid):
    P = AF.ACC_PAL[aid]
    k = {}
    for slot, (look, kind, first, steps) in AF.KEYS[aid].items():
        k[slot] = {'look': look, 'kind': kind, 'first': first if first.startswith('#') else P[first],
                   'steps': [[P[ch], st] for ch, st in sorted(steps.items(), key=lambda t: (t[1], t[0]))]}
    used = {ch for d in AF.KEYS[aid].values() for ch in d[3]}
    assert set(P) <= used, (aid, 'letters with no key', sorted(set(P) - used))
    return {'keys': k, 'outline': C.OUTLINE, 'fixed': []}


TOOLS = ['', '_hoe', '_can', '_pick', '_axe', '_rod']
FACE_OVER = set('.,o1234bpwgij')     # a part of skin, eye and lip letters only, inside her head part: a face overlay


def sheets(outdir, aids=None):
    """write each item's layer sheets and their JSON: <SHEET>[_uh][_<tool>]_f.png. Every installed cell is listed as
    drawn (a facing the item cannot be seen from is drawn, and empty: the loader's complete-row rule goes by the list)"""
    import json
    from PIL import Image
    os.makedirs(outdir, exist_ok=True)
    cells = installed_cells()
    names, cut = [], {}
    for aid in aids or ids():
        kj = keys_json(aid)
        for under in (False, True):
            if under and aid not in AF.ACC_U:
                continue
            base = AF.SHEET[aid] + (AF.SHEET_U if under else '')
            for t in TOOLS:
                r0, nrows = (12, 4) if t else (0, 29)
                full = np.zeros((nrows * C.FH, 9 * C.FW, 4), np.uint8)
                fr = {}
                for name, cs, key, dx, dy, front in cells.get(t, []):
                    k = shift(key_chars(aid, key, under), dx, dy)
                    n = int(((k != '.') & front).sum())
                    if n:
                        cut[(aid, name)] = cut.get((aid, name), 0) + n
                    k = np.where(front, '.', k)
                    a = rgba(k, aid)
                    for r, c in cs:
                        full[(r - r0) * C.FH:(r - r0 + 1) * C.FH, c * C.FW:(c + 1) * C.FW] = a
                        fr[str(r)] = fr.get(str(r), 0) | 1 << c
                n = '%s%s_%s' % (base, t, B)
                Image.fromarray(full, 'RGBA').save(os.path.join(outdir, n + '.png'), optimize=True)
                js = dict(kj, frames=fr)
                if t:
                    js['rows'] = [12, 16]
                json.dump(js, open(os.path.join(outdir, n + '.json'), 'w'), separators=(',', ':'), sort_keys=True)
                names.append(n)
    print('wrote %d sheets to %s; cells: %s' % (len(names), outdir, ', '.join(
        '%s %d' % (t or 'walk', sum(len(c[1]) for c in cells.get(t, []))) for t in TOOLS)))
    by = {}
    for (aid, name), n in cut.items():
        by.setdefault(aid, []).append('%s %d' % (name, n))
    for aid, L in by.items():
        print('%s: pixels left out under a part in front of her head: %s' % (aid, ', '.join(sorted(L))))
    return names


def overlay(outdir):
    """lay the head items' sheets into a folder sheet.py has just written her sheets to (called from sheet.py's write(),
    after the garments' and the hair's): a sheet and an under-hair sheet for each item, each with its tool sheets. Her own
    sheets are not touched. Refused while an item fails its own checks"""
    bad = sum(check_item(aid) for aid in ids())
    if bad:
        raise SystemExit('head items: %d faults in their own checks, nothing laid' % bad)
    return sheets(outdir)


def check_frames(verbose=False):
    """every installed frame of her body wearing each item: no fill pixel open to the outside that the bare frame does not
    have (core.lint), but in a ring's own hole and where a part in front of her head cuts the item"""
    cells = installed_cells()
    bad = 0
    for aid in ids():
        n, L = 0, []
        for t, rows in cells.items():
            for name, cs, key, dx, dy, front in rows:
                ch, hair = FRAME_OF[(t, cs[0])]
                ku = np.where(front, '.', shift(key_chars(aid, key, True), dx, dy))
                ko = np.where(front, '.', shift(key_chars(aid, key), dx, dy))
                w, m = ch.copy(), (ku != '.') & (hair == '.')
                w[m] = ku[m]
                m2 = ko != '.'
                if aid in AF.ATOP:
                    m2 &= inside(w != '.')
                w[m2] = ko[m2]
                if aid in AF.HOLES:
                    for x, y in holes(w, (ku != '.') | (ko != '.')):
                        w[y, x] = 'o'
                old = {p[1:3] for p in C.lint(ch)}
                new = [p for p in C.lint(w) if p[0] == 'edge' and p[1:3] not in old and (ku[p[2], p[1]] != '.' or ko[p[2], p[1]] != '.')]
                n += 1
                if new:
                    L.append((name, [(x, y, str(c)) for _, x, y, c in new][:6]))
        print('%s: worn on %d installed frames: %s' % (aid, n, 'clean' if not L else '%d with a fill open to the outside' % len(L)))
        for name, q in L[:None if verbose else 6]:
            print('   ', name, q)
        bad += len(L)
    return bad


# ---- views
def label_sheet(rows, labels, cols, scale, pad=4, tw=64):
    return H.label_sheet(rows, labels, cols, scale, pad=pad, tw=tw)


HEAD_CROP = (2, 10, 46, 50)      # x0, y0, x1, y1: the heads with the neck and the scarf's tails


def view(outdir, aids):
    os.makedirs(outdir, exist_ok=True)
    rows, labels = [], []
    for hair in ('bob', 'bald'):
        for a in aids:
            rows.append([frame_rgba(a, hair, f) for f in FACINGS])
            labels.append('%s %s' % (a, hair))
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
        import acc_judge
        acc_judge.main(sys.argv[2])
    elif cmd == 'sheets':
        sheets(sys.argv[2], sys.argv[3].split(',') if len(sys.argv) > 3 else None)
    elif cmd == 'frames':
        sys.exit(1 if check_frames('-v' in sys.argv) else 0)
    elif cmd == 'truth':
        truth_json(sys.argv[2], sys.argv[3].split(',') if len(sys.argv) > 3 else None)
