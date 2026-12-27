#!/usr/bin/env python3
"""him_clothes.py: the male player's clothes (him_clothes_f.py, and him_f.py's tee, trousers and boots) worn at rest: their checks and
views. Nothing here draws a pixel.

    python3 -I him_clothes.py check              every look: letters, lint, his box, modesty, night; exit 1 on a fault
    python3 -I him_clothes.py lock <item>        the rest drawing as it passed -> locked/him_<item>_r1/item.json (LOCKED; check compares, 0 px)
    python3 -I him_clothes.py view <out.png> [looks] [modes] [scale]   looks 'tee,trousers,boots;...', modes day,grey,night

A look is composed in him.py's paint order: his body, the items by depth (boots 20, bottom 30, top 40, outer 50), his arms, the items' parts over
his arms, his head, brows and hair; each item in its own colours.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import clothes as CL
import him as H
import him_f as HM
import him_clothes_f as HC

Z = {'shoes': 20, 'bottom': 30, 'top': 40, 'outer': 50}
OWN = {'boots': 'shoes', 'trousers': 'bottom', 'tee': 'top'}
LOOKS = [('shirt', 'trousers', 'boots'), ('shirt', 'worktrousers', 'boots'), ('tee', 'worktrousers', 'boots'),
         ('overalls', 'tee', 'trousers', 'boots'), ('overalls', 'shirt', 'trousers', 'boots'), ('jacket', 'tee', 'trousers', 'boots'),
         ('jacket', 'tee', 'worktrousers', 'boots'), ('jacket', 'shirt', 'worktrousers', 'boots')]
UNDER = set('5678')


def slot(i):
    return OWN[i] if i in OWN else HC.SLOT[i][0]


def pal(i):
    return HM.PAL if i in OWN or i not in HC.PAL else dict(HC.PAL[i], o=HM.PAL['o'])


def items_of(i, f):
    A, B = (HM.ITEMS, HM.ITEM_FRONT) if i in OWN else (HC.ITEMS, HC.ITEM_FRONT)
    return A[i][f], B.get(i, {}).get(f, [])


def seq(f, look, hair=H.HAIR):
    its = sorted(look, key=lambda i: Z[slot(i)])
    out = [('body', HM.BODY[f])] + [(i, items_of(i, f)[0]) for i in its] + [('arm', g) for g in HM.FRONT[f]]
    out += [(i, g) for i in its for g in items_of(i, f)[1]] + [('head', HM.HEAD[f])]
    if f in HM.BROWS:
        out.append(('brows', HM.BROWS[f]))
    return [(n,) + H.part(g) for n, g in out] + ([('hair',) + H.hair_part(f, hair)] if hair else [])


def chars(f, look):
    ch = np.full((C.FH, C.FW), '.', dtype='<U1')
    who = np.full((C.FH, C.FW), '', dtype='<U16')
    for n, rows, x0, y0 in seq(f, look):
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                if c != '.':
                    ch[y0 + j, x0 + i], who[y0 + j, x0 + i] = c, n
    return ch, who


def rgba(f, look):
    ch, who = chars(f, look)
    a = C.render(np.where(np.isin(who, look), '.', ch), HM.PAL)
    for i in look:
        m = who == i
        a[m] = C.render(np.where(m, ch, '.'), pal(i))[m]
    return a


def luma(a):
    return (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) / 255.0


# passed in motion and at rest by two blind critics (his_clothes_m1), one fix pass
LOCKED = ('shirt', 'worktrousers', 'jacket', 'overalls')


def lock_data(i):
    return json.loads(json.dumps({'item': i, 'slot': HC.SLOT[i], 'palette': HC.PAL[i], 'facings': {
        f: [[x, y, C.part(r)] for x, y, r in [items_of(i, f)[0]] + list(items_of(i, f)[1])] for f in 'SENW'},
        **({'neck': {f: [x, y, C.part(r)] for f, (x, y, r) in HC.ITEM_NECK[i].items()}} if i in HC.ITEM_NECK else {})}))


def lock_file(i):
    return os.path.join(HERE, 'locked', 'him_%s_r1' % i, 'item.json')


def check_locks():
    bad = 0
    for i in LOCKED:
        if not os.path.exists(lock_file(i)):
            print('FAULT lock', i, 'has no', lock_file(i))
            bad += 1
        elif json.load(open(lock_file(i))) != lock_data(i):
            print('FAULT lock', i, ': its drawing, colours or slots are no longer what passed')
            bad += 1
    return bad


def check():
    bad = check_locks()
    for i in HC.ITEMS:
        keyed = set().union(*(set(v[2]) for v in HC.SLOT[i][2].values()))
        for f in 'SENW':
            body, front = items_of(i, f)
            own = set(''.join(''.join(H.part(g)[0]) for g in [body] + front)) - {'.', 'o'}
            if own - keyed or own - set(HC.PAL[i]):
                print('FAULT', i, f, 'letters with no slot or colour', sorted((own - keyed) | (own - set(HC.PAL[i]))))
                bad += 1
    # his chest side on (him.py's test): one straight front line, no point; an outer over its own top, a coat a px wider
    for i in HC.ITEMS:
        for f in 'EW':
            if slot(i) == 'bottom':
                continue
            ps = ([HC.OUTER_OVER[i]] if i in HC.OUTER_OVER else []) + [i]
            for m in H.chest_faults(i, [(q,) + H.part(items_of(q, f)[0]) for q in ps], f, (12, 14) if HC.SLOT[i][0] == 'outer' and i != 'overalls' else (12, 13)):
                print('FAULT chest', f, m)
                bad += 1
    for look in LOOKS:
        for f in 'SENW':
            ch, who = chars(f, look)
            pr = C.lint(ch, edge_ok=set('o'))
            if pr:
                print('FAULT', f, '+'.join(look), 'fill open to the outside', [p[1:] for p in pr][:8])
                bad += 1
            if np.isin(ch, list(UNDER)).any():
                print('FAULT', f, '+'.join(look), 'MODESTY: his underclothes show', list(zip(*[v.tolist() for v in np.nonzero(np.isin(ch, list(UNDER)))[::-1]]))[:6])
                bad += 1
            ys, xs = np.nonzero(ch != '.')
            if ys.max() != 61:
                print('FAULT', f, look, 'soles on row', ys.max())
                bad += 1
            n = luma(C.night(rgba(f, look)))
            skin = np.isin(who, ['arm', 'head', 'body']) & np.isin(ch, list('1234'))
            for i in look:
                if i in OWN:
                    continue
                m = who == i
                if not m.any():      # wholly under another item (nothing to measure): say so, a median of nothing would pass unseen
                    print('note  hidden', f, i, 'in', '+'.join(look))
                    continue
                gap = abs(np.median(n[m]) - np.median(n[skin]))
                if gap < 0.08:
                    print('FAULT night', f, i, '%.3f from his skin' % gap)
                    bad += 1
                if slot(i) == 'outer':
                    top = [q for q in look if slot(q) == 'top'][0]
                    # as clothes.py's outer_night: the outer's and the top's fill within 2 px of each other, 0.08 apart
                    o, t = m & (ch != 'o'), (who == top) & (ch != 'o')
                    a, b = o & CL.dilate(t, 2), t & CL.dilate(o, 2)
                    if a.sum() < 3 or b.sum() < 3:
                        continue
                    g2 = abs(np.median(n[a]) - np.median(n[b]))
                    if g2 < 0.08 and i == 'overalls':      # side on only the straps meet the top: a pale line with its own dark edge, seen on any cloth
                        p, e = (n[a & (ch == c)] for c in 'nl')
                        if len(p) >= 6 and len(e) >= 6 and np.median(p) - np.median(e) >= 0.15:
                            continue
                    if g2 < 0.08:
                        own = HC.OUTER_OVER[i] == top      # the rule holds over its own top; over another the wearer's colours decide
                        print('FAULT' if own else 'note ', 'night', f, i, 'over the', top, 'where they touch: %.3f against %.3f, %.3f apart' % (
                            np.median(n[a]), np.median(n[b]), g2))
                        bad += own
    print('%d faults in %d looks' % (bad, len(LOOKS) * 4))
    return bad


def view(out, looks=None, modes='day,night', sc=4, y0=8, y1=63):
    looks = [tuple(l.split(',')) for l in looks.split(';')] if looks else LOOKS
    modes = modes.split(',')
    W, HH = 38, y1 - y0
    img = Image.new('RGB', ((W + 1) * 4 * len(modes), (HH + 1) * len(looks)), (60, 60, 60))
    for j, lk in enumerate(looks):
        for m, md in enumerate(modes):
            for i, f in enumerate('SENW'):
                a = rgba(f, lk)
                a = C.night(a) if md == 'night' else C.grey(a) if md == 'grey' else a
                bg = Image.new('RGBA', (W, HH), {'day': (118, 140, 108, 255), 'grey': (140, 140, 140, 255)}.get(md, (44, 58, 60, 255)))
                bg.alpha_composite(Image.fromarray(a[y0:y1, 5:43]))
                img.paste(bg.convert('RGB'), ((m * 4 + i) * (W + 1), j * (HH + 1)))
    img.resize((img.width * sc, img.height * sc), Image.NEAREST).save(out)


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        sys.exit(1 if check() else 0)
    if sys.argv[1] == 'lock':
        os.makedirs(os.path.dirname(lock_file(sys.argv[2])), exist_ok=True)
        json.dump(lock_data(sys.argv[2]), open(lock_file(sys.argv[2]), 'w'), indent=0)
        sys.exit(0)
    view(sys.argv[2], *(sys.argv[3:5] or []), **({'sc': int(sys.argv[5])} if len(sys.argv) > 5 else {}))
