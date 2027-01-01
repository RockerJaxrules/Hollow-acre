#!/usr/bin/env python3
"""farm_her.py: her five tools in her hands (OWNER_QUEUE 142, 148, 150, 151, 152): the SAME swings and the same tool models as his (farm_m.py, loaded a
second time with her shoulders and her arms), on her own figure, in every garment she has.

A frame is her figure as she stands, moved in bands (shoulders, waist, hips), her legs a row or two shorter where the knees give way, and her arms
drawn from their joints. Every sleeve is the very same arm in other letters: one outline for bare skin, a tee's cap, a rolled sleeve, a long one, the
blouse's. So nothing under a garment can look out beside it, and what a garment hides is the same in every look.

    python3 -I farm_her.py check                 every look in every frame: nothing under a garment shows, no arm longer or thicker than her own, one
                                                 model a tool, no loose pixel; exit 1 on a problem
    python3 -I farm_her.py view <png> <clip> [look,look] [scale]
    python3 -I farm_her.py swings <png>          every frame with the tool in her hands, for test_sh1.js
    python3 -I farm_her.py write <outdir>        her tool sheets for the game over those in <outdir> (sheet.py's install calls overlay), body_f.json's tools
"""
import functools, importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import core as C
import clothes as CL
import clothes_f as CF
import garment_motion as GM
import garment_motion_f as MF
import grids_f as F
import hair_f as HF
import limb as B
import ruler as Z

H, W = C.FH, C.FW
_s = importlib.util.spec_from_file_location('farm_m_her', os.path.join(HERE, 'farm_m.py'))
FM = importlib.util.module_from_spec(_s)
FM.WHO, FM.HER_TOP = 'her', {f: MF.BODY['tee'][f]['L'][0] for f in 'SENW'}
_s.loader.exec_module(FM)
TOOLS = tuple(t for t in FM.TOOLS)
TOPS = {'blouse': 'blouse', 'tee': 'short', 'shirt': 'roll', 'sweater': 'long', 'hoodie': 'long'}      # a top -> its sleeve
ITEMS = ('blouse', 'trousers', 'boots', 'apron') + tuple(GM.ITEMS)
KNEE = {1: (52,), 2: (52, 55)}                 # the rows of her legs the bent knees take away
UP = 5.5                                       # how far down the arm the elbow is
OUTER = set('rstu')


def blank():
    return np.full((H, W), '.', dtype='<U1')


def put(ch, rows, x0, y0):
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c != '.' and 0 <= y0 + j < H and 0 <= x0 + i < W:
                ch[y0 + j, x0 + i] = c
    return ch


def bands(rows, x0, y0, s):
    """a piece of her trunk in the frame's bands: shoulders, waist, hips, each with its lean; the shoulders down over the waist by the bow"""
    rows = rows if isinstance(rows, list) else C.part(rows)
    (a, b, c), w, dy, out = s['lean'], s.get('bow', 0), s['dy'], []
    for r0, r1, dx, up in ((-9, 5, a, w), (5 + w, 7, b, 0), (7, 99, c, 0)):
        i, j = max(0, r0 - (y0 - 37)), min(len(rows), r1 - (y0 - 37))
        if j > i:
            out.append((rows[i:j], x0 + dx, y0 + i + dy + up))
    return out


def low(ch, s):
    """what goes with her legs (rows from 48 down): lower by the bend, the rows of the knee gone, her soles where they were"""
    d = s['dy']
    if not d:
        return ch.copy()
    out, gone = blank(), KNEE[d]
    y = H - 1
    for q in range(H - 1, -1, -1):
        if q in gone:
            continue
        out[y] = ch[q]; y -= 1
    return out


# ------------------------------------------------------------------ her arms
@functools.lru_cache(None)
def _mask(pts, rs, rf, fist, gone):
    X, Y = [p[0] for p in pts], [p[1] for p in pts]; m = set(); up = B.math.dist(pts[0], pts[1])
    for x in range(int(min(X)) - 5, int(max(X)) + 7):
        for y in range(int(min(Y)) - 5, int(max(Y)) + 7):
            d, s, f, _ = B.near((x, y), pts)
            if d <= (rs if s < up - .5 else rf) or B.math.hypot(x - pts[-1][0], y - pts[-1][1]) <= fist:
                m.add((x, y))
    m = B.tidy(m)
    if gone:
        m = {p for p in m if B.near(p, pts)[1] <= up + .5 or p not in gone and pts[-1][1] < pts[0][1]}
    return m


def sleeve(a, kit, far=False):
    """an arm of farm_m's (its joints) in a sleeve, or bare: {(x, y): letter}, the same pixels whatever the sleeve"""
    k = a[2]; pts = tuple(tuple(p) for p in k['pts']); gone = frozenset(k['gone']) if k.get('gone') else None
    far = far is not False; m = _mask(pts, k['rs'], k['rf'], k['fist'], gone); up = B.math.dist(pts[0], pts[1]); tot = B.near(pts[-1], pts)[3]; px = {}
    cloth, skin = ('RRQQ', '3221') if far else ('UTTR', '4321')
    end = ends(a, kit)
    for p in m:
        d, s, f, _ = B.near(p, pts); c = B.tone(p, f, k['rs'] if s < up else k['rf'], cloth if s < end else skin)
        if s < end:
            if kit in ('roll', 'blouse') and s >= end - 2:
                c = 'R' if far else 'U' if s < end - 1 else 'T'
            if kit == 'long' and s >= end - 2:
                c = 'Q' if far else 'x' if s < end - 1 else 'y'
        elif s < end + 1 and kit not in ('bare', 'long'):
            c = 'o'
        px[p] = c
    for p in B.outline(m):
        if not (gone and p in gone and B.near(p, pts)[1] > up + .5):
            px[p] = 'o'
    return px


def fore(a):
    """the pixels of an arm from the elbow to the fist, with their line: what lies over her hair"""
    k = a[2]; pts = tuple(tuple(p) for p in k['pts']); up = B.math.dist(pts[0], pts[1])
    return {p for p in sleeve(a, 'bare') if B.near(p, pts)[1] > up - .5}


# ------------------------------------------------------------------ her figure and her clothes, standing, whole (no arm, no hair, no other garment over them)
@functools.lru_cache(None)
def legs(f):
    """(her bare legs, trousers and boots as typed, her boots worn over the trousers) standing"""
    x, y, r = CF.BASE[f]['body']; bare = put(blank(), C.part(r)[13:], x, y + 13)
    q = next(l for l in GM.SM.frames('f')['idle_' + f] if set(''.join(l[0])) & set('XY') and l[2] == 48)
    tr = put(blank(), q[0], q[1], q[2])
    ps = [(i, j) for j, i in zip(*np.nonzero(tr != '.'))]; boot = blank(); own = blank()
    ls = lambda x, y: tr[y, x] if 0 <= x < W and 0 <= y < H else '.'
    for x_, y_ in ps:       # (a line goes with the cloth nearest to it)
        c = tr[y_, x_]
        if c == 'o':
            n = [ls(x_ + a, y_ + b) for a, b in ((0, -1), (-1, 0), (1, 0), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1))]
            c = next((v for v in n if v in 'GHMNWXYZez' and v != '.'), 'M' if y_ < 57 else 'X')
        (boot if c in 'WXYZez' else own)[y_, x_] = tr[y_, x_]
    return bare, own, boot, GM.tall(own, boot, tr)


def torso(name, f):
    """her costume's trunk as typed: the blouse (its last row is the trousers')"""
    x, y, r = getattr(F, 'TORSO_' + f); r = C.part(r)
    return (r[11:], x, y + 11) if name == 'trousers' else (r[:11], x, y)


def cloth(iid, f, s):
    """a garment without its sleeves in a frame: chars"""
    ch = blank()
    if iid in ('boots', 'trousers'):
        b, t, sh, tall = legs(f); ch = low(tall if iid == 'boots' else t, s)
        for r, x, y in bands(*torso('trousers', f), s) if iid == 'trousers' else ():
            put(ch, r, x, y)
        return ch
    if iid == 'apron':
        for a in ('APRON_' + f, 'APRON_%s_PANEL' % f):
            if hasattr(F, a):
                x, y, r = getattr(F, a); put(ch, C.part(r), x + s['lean'][2], y + s['dy'])
        return ch
    if iid in GM.BOTTOMS:
        r, x, y = CL.item_part(iid, f); g = put(blank(), r if isinstance(r, list) else C.part(r), x + s['lean'][2], y)
        if iid == 'shorts':
            return low(g, s)
        return np.roll(g, s['dy'], 0)
    L = [torso('blouse', f)] if iid == 'blouse' else [(C.part(r), x, y) for x, y, r in MF.EDGE.get((iid, f), []) + MF.BODY[iid][f]['L']]
    for r, x, y in L:
        for q in bands(r, x, y, s):
            put(ch, *q)
    return ch


@functools.lru_cache(None)
def arms_of(clip, f, k):
    """[(arm, far?, over her hair?)] of a frame"""
    s, a, b = FR(clip, f)[k][:3]
    if f in 'EW':
        out = ([(b, FM.of(clip) != 'rod' or None)] if b else []) + [(a, False)]        # (None: the far arm before her, at the rod's butt)
    else:
        out = [(x or rest_arm(f, s, i), False) for i, x in enumerate((a, b))]
    return out


def rest_arm(f, s, i):
    """the free arm beside the can: hanging, a little out"""
    x, y = FM.ARMS[f][i]; x += s['lean'][0]; y += s['dy'] + s['bow']; o = 1 if i else -1
    return FM.reach((x, y), (x + 2.4 * o, y + 9.2), (o, 0), 4., .97)


@functools.lru_cache(None)
def FR(clip, f):
    out = FM.frames(clip, f)
    for r in out if FM.of(clip) not in ('can', 'rod') else ():         # (a crumb of the haft that looks out beside her arm on its far side is left out)
        left = {p for p in r[5] if p in r[3]['px']} if r else set(); all_ = len(left)
        while left:
            todo, one = [left.pop()], set()
            while todo:
                x, y = todo.pop(); one.add((x, y))
                for q in [(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1)]:
                    if q in left:
                        left.discard(q); todo.append(q)
            if len(one) < 16 and len(one) * 3 < all_:
                for p in one:
                    del r[5][p]
    return out


@functools.lru_cache(None)
def layers(clip, f, k):
    """the sheets of a frame (cut), and what would look out in one or two pixels closed: a crumb of cloth or skin between two hems is taken into the line of
    the garment over it, a gap of a pixel or two inside her outline, which her standing legs haven't, into the base's"""
    L = {i: v.copy() for i, v in cut(clip, f, k).items()}
    if FR(clip, f)[k] is None:
        return L
    import him_clothes_pop as POP
    s = FR(clip, f)[k][0]; hr = hair('bob', clip, f, k)[..., 3] > 0; name = {v: i for i, v in KIND.items()}
    for _ in range(9):
        st = [stacked(clip, f, k, l, L, hr) for l in LOOKS]; W_ = np.stack([w for _, w in st]); n = 0
        sp = POP.specks(W_[:, POP.TOP:], np.stack([(c != 'o') & (w > 0) for c, w in st])[:, POP.TOP:])
        for i, y, x in zip(*np.nonzero(sp)):
            y += POP.TOP; kd = int(W_[i, y, x])
            if kd == 6 or kd == 5 and y <= 36 + s['dy']:
                continue
            of = {KIND[q]: q for q in LOOKS[i]}; z = lambda q: DEPTH(of[q], LOOKS[i])
            by = [q for q in {int(v) for v in W_[i, y - 1:y + 2, x - 1:x + 2].flatten()} if q in of and (kd == 5 or z(q) > z(kd))]
            q = max(by, key=z) if by else kd
            if q in of:
                L[of[q]][y, x] = 'o'; n += 1
        for i in range(len(LOOKS)):
            for x, y in hole(W_[i] > 0):
                if y < 50:
                    L['base'][y, x] = 'o'; n += 1
        if not n:
            break
    return L


@functools.lru_cache(None)
def cut(clip, f, k):
    """{layer: chars} of a frame: base, every garment whole but for what her own arms, head and hair-side hands cover; 'mask': where her hands lie over her hair"""
    r = FR(clip, f)[k]
    if r is None:
        n = 'idle_' + f; w = GM.whole(n)
        out = {'base': GM.base_layer(n), 'blouse': w['top'], 'trousers': w['bottom'], 'boots': w['tall'], 'apron': w['outer'], 'mask': np.zeros((H, W), bool)}
        return dict(out, **{i: GM.item_layer(i, n) for i in GM.ITEMS})
    s = r[0]; A = arms_of(clip, f, k); up = clip != 'can' and FM.PLAN[clip][f][k].get('up')
    arm = lambda kit, far: [sleeve(a, kit, z) for a, z in A if (z is True) == far]
    body = low(legs(f)[0], s); x, y, g = CF.BASE[f]['body']
    for q in bands(C.part(g)[:13], x, y, s):
        put(body, *q)
    hx, hy, hg = HF.BALD[f]; head = put(blank(), C.part(hg), hx + s['head'][0], hy + s['dy'] + s['head'][1])
    front = np.zeros((H, W), bool); over = np.zeros((H, W), bool)
    for a, z in A:
        if not z:
            for (i, j) in sleeve(a, 'bare'):
                if 0 <= i < W and 0 <= j < H:
                    front[j, i] = True
            for (i, j) in fore(a) if f != 'N' and z is False else ():
                if 0 <= i < W and 0 <= j < H:
                    over[j, i] = True
    hd = (head != '.') & ~over
    def lay(ch, px):
        for (i, j), c in px.items():
            if 0 <= i < W and 0 <= j < H:
                ch[j, i] = c
    base = blank()
    for p in arm('bare', True):
        lay(base, p)
    base[body != '.'] = body[body != '.']
    for p in arm('bare', False):
        lay(base, p)
    base[hd] = head[hd]
    out = {'base': base, 'mask': over}; under = np.any([cloth(i, f, s) != '.' for i in ('trousers',) + tuple(GM.BOTTOMS)], 0)
    for iid in ITEMS:
        c = blank()
        kit = TOPS.get(iid)
        if kit:
            for p in arm(kit, True):
                lay(c, {q: v for q, v in p.items() if v not in '1234'})
        g = cloth(iid, f, s); m = g != '.'
        c[m] = g[m]; c[front] = '.'
        if kit:
            c[(body != '.') & ~m & ~front] = '.'          # (the far arm behind her, and behind whatever she wears below)
            x_ = (c != '.') & ~m & under; c[x_] = '.'; base[x_] = 'o'
            for a, z in A:
                if not z:
                    for (i, j), v in sleeve(a, kit, z).items():
                        if 0 <= i < W and 0 <= j < H:       # (the other hand over a sleeve: nothing of the sleeve there)
                            c[j, i] = '.' if v in '1234' or v == 'o' and B.near((i, j), a[2]['pts'])[1] > ends(a, kit) + 1.05 else v
            if iid in MF.CUFF:
                t = str.maketrans(MF.CUFF[iid]); c = np.array([[v.translate(t) for v in q] for q in c.tolist()], dtype='<U1')
            if iid in GM.TOPS:
                GM.seams(c, c != '.')
        c[hd] = '.'
        if iid in GM.TOPS:
            for r_, x_, y_ in CL.item_neck(iid, f):
                for q in bands(r_ if isinstance(r_, list) else C.part(r_), x_, y_, s):
                    put(c, *q)
        out[iid] = c
    return out


def ends(a, kit):
    """how far down the arm a sleeve goes (facing away the short one too covers the elbow: the forearm is before her, a bit of it on her back was a hole)"""
    pts = a[2]['pts']; up = B.math.dist(pts[0], pts[1])
    return {'bare': -9, 'short': up + .6 if a[2].get('gone') else 4., 'roll': up + 1.2, 'blouse': up + 1.2, 'long': B.near(pts[-1], pts)[3] - 2.}[kit]


# ------------------------------------------------------------------ worn
PAL = lambda iid: C.PAL['f'] if iid in GM.OWN else CL.base_pal() if iid == 'base' else CL.item_pal(iid)
DEPTH = lambda iid, look: {'base': 10, 'boots': GM.SH.Z['shoes'] if 'skirt' in look else GM.SH.Z['bottom'] + 1}.get(iid) or (GM.SH.Z[GM.OWN[iid]] if iid in GM.OWN else CL.item_z(iid))


@functools.lru_cache(None)
def hair_png(style='bob'):
    return np.array(Image.open(os.path.join(HERE, '..', '..', '..', 'spr', 'sh', 'pl', 'pl_hair_%s_f.png' % style)).convert('RGBA'))


def hair(style, clip, f, k):
    """a haircut as she stands, moved with her head; her raised hands before it"""
    r = GM.SH.IDLE_ROW[f]; a = hair_png(style)[r * H:(r + 1) * H, :W]; q = FR(clip, f)[k]
    if q is None:
        return a.copy()
    s = q[0]; dx, dy = s['head'][0], s['head'][1] + s['dy']; out = np.zeros_like(a)
    ys, xs = np.nonzero(a[..., 3]); ok = (ys + dy >= 0) & (ys + dy < H) & (xs + dx >= 0) & (xs + dx < W)
    out[ys[ok] + dy, xs[ok] + dx] = a[ys[ok], xs[ok]]
    out[cut(clip, f, k)['mask']] = 0
    return out


def worn(clip, f, k, look, style='bob'):
    """her in a look: RGBA"""
    L = layers(clip, f, k); a = np.zeros((H, W, 4), np.uint8)
    for iid in sorted(('base',) + tuple(look), key=lambda i: DEPTH(i, look)):
        q = C.render(L[iid], PAL(iid)); m = q[..., 3] > 0; a[m] = q[m]
    if style:
        q = hair(style, clip, f, k); m = q[..., 3] > 0; a[m] = q[m]
    return a


def with_tool(clip, f, k, look, style='bob'):
    """the same with the tool in her hands: 96 wide, her frame in the middle"""
    import him_t as HT, tools_f as TF
    r = FR(clip, f)[k]; g = np.zeros((88, 96, 4), np.uint8); me = worn(clip, f, k, look, style)
    def over(px):
        for (x, y), c in px.items():
            if 0 <= x + 24 < 96 and 0 <= y < 88 and c != '.':
                g[y, x + 24] = tuple(TF.PAL[c]) + (255,) if not isinstance(TF.PAL[c], str) else tuple(int(TF.PAL[c][i:i + 2], 16) for i in (1, 3, 5)) + (255,)
    if r:
        over(r[4])
    v = g[:H, 24:24 + W]; m = me[..., 3] > 0; v[m] = me[m]
    if r:
        over(r[5]); over({p: c for p, c in r[6].items() if p not in r[5]})
    return g


def view(path, clip, looks=(('blouse', 'trousers', 'boots', 'apron'), ('sweater', 'trousers', 'boots')), sc=2, style='bob', facings='SENW'):
    cut = lambda f: {'E': 18, 'W': 6}.get(f, 12)
    rows = [np.concatenate([with_tool(clip, f, k, l, style)[8:82, cut(f):cut(f) + 72] for k in range(1, 7)], 1) for f in facings for l in looks]
    a = np.concatenate(rows, 0); o = np.zeros_like(a); o[:] = (92, 110, 84, 255); m = a[..., 3] > 0; o[m] = a[m]
    im = Image.fromarray(o).convert('RGB'); im.resize((im.width * sc, im.height * sc), 0).save(path); print(path, im.size)


# ------------------------------------------------------------------ the checks
LOOKS = [(t, b, 'boots') + a for t in TOPS for b in ['trousers'] + list(GM.BOTTOMS) for a in ((), ('apron',))]
KIND = {**{t: 3 for t in TOPS}, 'trousers': 2, 'shorts': 2, 'skirt': 2, 'boots': 1, 'apron': 4, 'base': 5, 'hair': 6}


def stacked(clip, f, k, look, L=None, hr=None):
    """(letters, whose they are: KIND) of a look, by depth, under her own hair"""
    L = L or layers(clip, f, k); ch, who = blank(), np.zeros((H, W), np.uint8)
    for iid in sorted(('base',) + tuple(look), key=lambda i: DEPTH(i, look)):
        m = L[iid] != '.'; ch[m], who[m] = L[iid][m], KIND[iid]
    m = hair('bob', clip, f, k)[..., 3] > 0 if hr is None else hr; ch[m], who[m] = 'D', 6
    return ch, who


def _head(f, s):
    x, y, g = HF.BALD[f]; return put(blank(), C.part(g), x + s['head'][0], y + s['dy'] + s['head'][1])


def painted(clip, f, k, look):
    """the same painted from the back to the front: far arm, body, clothes, near arms in their sleeves, head: what the sheets by depth must give"""
    s = FR(clip, f)[k][0]; A = arms_of(clip, f, k); ch, who = blank(), np.zeros((H, W), np.uint8); top = look[0]

    def lay(g, kind):
        m = g != '.'; ch[m], who[m] = g[m], kind

    def arm(z_):
        for a, z in A:
            if (z is True) == z_:
                for (i, j), v in sleeve(a, TOPS[top], z).items():
                    if 0 <= i < W and 0 <= j < H:
                        ch[j, i] = v; who[j, i] = 5 if v in '1234' or v == 'o' and B.near((i, j), a[2]['pts'])[1] > ends(a, TOPS[top]) + 1.05 else 3
    arm(True)
    x, y, g = CF.BASE[f]['body']; body = low(legs(f)[0], s)
    for q in bands(C.part(g)[:13], x, y, s):
        put(body, *q)
    lay(body, 5)
    for iid in sorted(look, key=lambda i: DEPTH(i, look)):
        lay(cloth(iid, f, s), KIND[iid])
    arm(False)
    h = _head(f, s); hd = (h != '.') & ~cut(clip, f, k)['mask']; ch[hd], who[hd] = h[hd], 5
    if top in GM.TOPS:
        for r_, x_, y_ in CL.item_neck(top, f):
            for r, x, y in bands(r_ if isinstance(r_, list) else C.part(r_), x_, y_, s):
                lay(put(blank(), r, x, y), 3)
    m = hair('bob', clip, f, k)[..., 3] > 0; ch[m], who[m] = 'D', 6
    return ch, who


def hole(m):
    """closed-in cells, one or two together, where the ground shows through her"""
    todo = [(0, 0)]; out = np.zeros((H + 2, W + 2), bool); g = ~np.pad(m, 1); out[0, 0] = True
    while todo:
        y, x = todo.pop()
        for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            q = (y + a, x + b)
            if 0 <= q[0] < H + 2 and 0 <= q[1] < W + 2 and g[q] and not out[q]:
                out[q] = True; todo.append(q)
    left = g & ~out
    return [(int(x) - 1, int(y) - 1) for y, x in zip(*np.nonzero(left)) if left[max(0, y - 1):y + 2, max(0, x - 1):x + 2].sum() < 3]


def check(clips=TOOLS):
    """every look in every frame"""
    import him_clothes_pop as POP
    bad, n, hist = FM.model_faults(), 0, {}

    def fault(kind, look, clip, f, k, pts):
        hist.setdefault((kind, clip, f, k, tuple(pts[:6])), []).append('+'.join(q for q in look if q != 'boots'))
    for clip in clips:
        for f in 'SENW':
            for k in range(1, 7):
                s = FR(clip, f)[k][0]
                for a, z in arms_of(clip, f, k):            # (OWNER_QUEUE 148)
                    far = Z.over(B.rows_of(sleeve(a, 'roll', z))[2].strip('\n').split('\n'), 'her')
                    if far:
                        fault('AN ARM NOT HER OWN %s' % far, (), clip, f, k, [])
                W_, F_ = [], []
                for look in LOOKS:
                    n += 1
                    ch, who = stacked(clip, f, k, look); pc, pw = painted(clip, f, k, look)
                    d = ((who != pw) | (ch != pc) & (who != 3)) & (ch != 'o')       # (closed crumbs are lines)
                    if d.any():
                        fault('UNDER', look, clip, f, k, ['%d,%d:%s/%s' % (x, y, ch[y, x], pc[y, x]) for y, x in zip(*np.nonzero(d))])
                    u = (who == 5) & np.isin(ch, list(GM.UNDER))
                    if u.any():
                        fault('MODESTY', look, clip, f, k, [(int(x), int(y)) for y, x in zip(*np.nonzero(u))])
                    g = [p for p in hole(who > 0) if p[1] < 50]
                    if g:
                        fault('HOLE', look, clip, f, k, g)
                    W_.append(who[POP.TOP:]); F_.append(((ch != 'o') & (who > 0))[POP.TOP:])
                sp = POP.specks(np.stack(W_), np.stack(F_))
                for i, y, x in zip(*np.nonzero(sp)):
                    kd = int(W_[i][y, x])
                    if kd != 6 and (kd != 5 or y + POP.TOP > 36 + s['dy']):
                        fault('SPECK %d' % kd, LOOKS[i], clip, f, k, [(int(x), int(y) + POP.TOP)])
    for (kind, clip, f, k, pts), v in sorted(hist.items()):
        print('%s %s_%s_%d %s: %s' % (kind, clip, f, k, list(pts), v[0] + (' and %d more' % (len(v) - 1) if len(v) > 1 else '')))
    bad += len(hist)
    print('%d looks laid, %d faults' % (n, bad))
    return bad


# ------------------------------------------------------------------ the sheets
GROUPS = tuple(dict.fromkeys(t.split('_')[0] for t in TOOLS))          # hoe, can, axe, pick, rod
SHEET = dict({i: CF.ITEM_SLOT[i][1] for i in GM.ITEMS}, base='pl_base', blouse='pl_top_blouse', trousers='pl_bottom_trousers', boots='pl_shoes_ridingboots', apron='pl_outer_apron')


def tool_entries(clip, f):
    """the tool of a swing's eight frames, as him_t.tool_entry gives them"""
    out = []
    for k, r in enumerate(FR(clip, f)):
        if r is None:
            out.append(FM.entry({}, {}, {}, 'back', (24, 60))); continue
        tip = FM.POUR[f] if clip == 'can' else r[3]['foot'] if FM.of(clip) == 'rod' else FM.TIP[(clip, f)] if k in (4, 5, 6) else (24, 60)
        out.append(FM.entry(r[4], r[5], {p: c for p, c in r[6].items() if p not in r[5]}, 'top', [round(v) for v in tip]))
    return out


def overlay(outdir):
    """her tool sheets, laid over what sheet.py, garment_motion.py and hair_install.py have written to a folder: every layer, every garment, every haircut,
    the tools, and their places and times in body_f.json. Returns the names of the tool sheets it leaves there"""
    import him as HI
    import sheet as SH
    import tools_f as TF
    P = lambda n: os.path.join(outdir, n)
    dump = lambda o, n: json.dump(o, open(P(n), 'w'), separators=(',', ':'), sort_keys=True)
    png = lambda a, n: Image.fromarray(a, 'RGBA').save(P(n), optimize=True)
    styles = sorted(n[8:-6] for n in os.listdir(outdir) if n.startswith('pl_hair_') and n.endswith('_f.png') and n[8:-6].split('_')[-1] not in GROUPS)
    body = json.load(open(P('body_f.json'))); names = []
    for tool in GROUPS:
        clips, rows, blocks = HI.swings_of(tool), HI.rows_in(tool), HI.blocks(tool)
        full = {str(r): 255 for r in rows}; cells = [(HI.row_of(c)[f], c, f, k) for c in clips for f in 'NWSE' for k in range(8)]
        sheets = [(SHEET[i], lambda c, f, k, i=i: C.render(layers(c, f, k)[i], PAL(i))) for i in ('base',) + ITEMS] + [
            ('pl_hair_' + h, lambda c, f, k, h=h: hair(h, c, f, k)) for h in styles]
        for stem, px in sheets:
            a = np.zeros((len(rows) * H, 9 * W, 4), np.uint8)
            for r, c, f, k in cells:
                y = rows.index(r) * H; a[y:y + H, k * W:(k + 1) * W] = px(c, f, k)
            png(a, '%s_%s_f.png' % (stem, tool)); dump(dict(json.load(open(P(stem + '_f.json'))), rows=blocks, frames=full), '%s_%s_f.json' % (stem, tool)); names.append('%s_%s_f' % (stem, tool))
        # the tool itself
        T = {(c, f): [(e, 'her/%s/body' % tool, '') for e in tool_entries(c, f)] for c in clips for f in 'SENW'}
        SH._CELLS['her/' + tool] = FM.CELL[tool]
        for e in (e for v in T.values() for e, _, _ in v):
            for ch in set(''.join((e['back'] or []) + (e['front'] or []) + ((e['smear'] or [0, 0, []])[2]))) - set(SH.TOOL_HEX) - {'.'}:
                SH.TOOL_FIXED[ch] = SH.TOOL_HEX[ch] = TF.PAL[ch]
        for q in ('png', 'json'):           # (her old axe's bite in the stump: the edge itself is in the wood now)
            if os.path.exists(P('pl_tool_%s_bite_f.%s' % (tool, q))):
                os.remove(P('pl_tool_%s_bite_f.%s' % (tool, q)))
        for p, (a, frs, z) in sorted(HI.tool_parts(tool, T).items()):
            js = {'rows': blocks, 'frames': {str(r): m for r, m in frs.items()}, 'tool': tool, 'part': p, 'keys': SH.TOOL_KEYS, 'outline': C.OUTLINE,
                  'fixed': SH.tool_fixed({(tool, c + f): v for (c, f), v in T.items()}, tool), 'cell': list(FM.CELL[tool])}
            if tool in SH.SHAFT_TOOLS:
                js['shaft'] = [SH.TOOL_SHAFT[ch] for ch in SH.SHAFT_ORDER]       # (the rod's shaft, recoloured by its level)
            if z is not None:
                js['z'] = {str(r): v for r, v in z.items()}
            png(a, 'pl_tool_%s_%s_f.png' % (tool, p)); dump(js, 'pl_tool_%s_%s_f.json' % (tool, p)); names.append('pl_tool_%s_%s_f' % (tool, p))
        # her face's anchors, her crown, the tool's tip, where she stands and when
        anc, top, tip, t = {}, {}, {}, {}
        for r, c, f, k in cells:
            q = FR(c, f)[k]; s = q[0] if q else dict(head=(0, 0), dy=0, lean=(0, 0, 0), bow=0); i = str(SH.IDLE_ROW[f]); a = body['anc'][i]['0']
            dx, dy = s['head'][0], s['head'][1] + s['dy']
            anc.setdefault(str(r), {})[str(k)] = [a[0] + dx, a[1] + dy, a[2], a[3] + s['dy'] + s['bow']]
            top.setdefault(str(r), {})[str(k)] = body['headTop'][i]['0'] + dy
        for (c, f), v in T.items():
            tip[str(HI.row_of(c)[f])] = [list(e['tip']) for e, _, _ in v]
        t = {'anc': anc, 'headTop': top, 'tip': tip}
        for c in clips:
            for key, v in FM.staging(c, HI.row_of(c)).items():
                if isinstance(v, dict):
                    t.setdefault(key, {}).update(v)
                elif t.setdefault(key, v) != v:
                    sys.exit('%s: its swings have not one %s' % (tool, key))
        body.setdefault('tools', {})['_' + tool] = t
    json.dump(body, open(P('body_f.json'), 'w'), separators=(',', ':'))
    print('her tools: %d sheets, %d frames in %d looks' % (len(names), 4 * 8 * len(TOOLS), len(LOOKS)))
    return names


def installed(outdir, clips=TOOLS):
    """the written sheets laid over each other the way the game lays them, against the drawing: every look, every haircut once. Returns the px that differ"""
    import him as HI
    bad = 0; load = {}
    def cell(stem, tool, r, k, cw=W, ch=H):
        n = '%s_%s_f' % (stem, tool)
        if n not in load:
            load[n] = np.array(Image.open(os.path.join(outdir, n + '.png')).convert('RGBA'))
        i = HI.rows_in(tool).index(r); return load[n][i * ch:(i + 1) * ch, k * cw:(k + 1) * cw]
    styles = sorted({n[8:-len('_hoe_f.png')] for n in os.listdir(outdir) if n.startswith('pl_hair_') and n.endswith('_hoe_f.png')})
    for clip in clips:
        tool = clip.split('_')[0]
        for f in 'SENW':
            r = HI.row_of(clip)[f]
            for k in range(8):
                for n, look in enumerate(LOOKS):
                    a = np.zeros((H, W, 4), np.uint8); st = styles[(n + k) % len(styles)]
                    for i in sorted(('base',) + look, key=lambda i: DEPTH(i, look)) + ['hair']:
                        q = cell(SHEET.get(i, 'pl_hair_' + st), tool, r, k); m = q[..., 3] > 0; a[m] = q[m]
                    bad += int((a != worn(clip, f, k, look, st)).any(-1).sum())
    print('%d px of the sheets differ from the drawn frames' % bad)
    return bad


def swings(png, body=None, only=None):
    """for the test, as him.py swings: every frame of every swing in her own costume, cells 96 x 88, a row a swing and facing; [[swing, facing, sheet row, tips]].
    body: a second picture, the same frames of her without the tool, cells 48 x 64; only: these swings alone, 'hoe,can'"""
    import him as HI
    look = ('blouse', 'trousers', 'boots', 'apron'); rows = [(c, f) for g in GROUPS for c in HI.swings_of(g) if not only or c in only.split(',') for f in 'NWSE']
    a = np.concatenate([np.concatenate([with_tool(c, f, k, look) for k in range(8)], 1) for c, f in rows], 0)
    Image.fromarray(a, 'RGBA').save(png)
    if body:
        Image.fromarray(np.concatenate([np.concatenate([worn(c, f, k, look) for k in range(8)], 1) for c, f in rows], 0), 'RGBA').save(body)
    return [[c, f, HI.row_of(c)[f], [list(e['tip']) for e in tool_entries(c, f)]] for c, f in rows]


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'view':
        looks = [tuple(l.split('+')) for l in sys.argv[4].split(',')] if len(sys.argv) > 4 else None
        view(sys.argv[2], sys.argv[3], **(dict(looks=looks) if looks else {}), sc=int(sys.argv[5]) if len(sys.argv) > 5 else 2)
    if cmd == 'check':
        sys.exit(1 if check(sys.argv[2].split(',') if len(sys.argv) > 2 else TOOLS) else 0)
    if cmd == 'write':
        overlay(sys.argv[2]); sys.exit(1 if installed(sys.argv[2]) else 0)
    if cmd == 'swings':
        print(json.dumps(swings(*sys.argv[2:5])))
