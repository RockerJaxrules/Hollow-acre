"""P1 step 5: the hairstyles in style 2, as the player sheet v2's hair layers (PIPELINE.md 10.6):
spr/hd/pl2_hair_<style>[_<group>]_<m|f>.png, one per style, body and group, frame for frame on the body's sheets.

How a layer is made (LESSONS: hair locked to the head by construction):
  - each style (hairs2.py, in style2x's HAIRS) is drawn ONCE per body, facing and head pitch, on the head of the first frame
    with that pitch, with the head and ears under it, so its contour and its cast shadow on the forehead come out right; the
    sprite is what differs from the bare head (its pixels, their depth, and whether each lies on the head or an ear);
  - every frame pastes that sprite on its head's whole-pixel offset (the hair's follow-through, F.lag, drawn into the sprite:
    one per lag), and cuts it only
    where the frame has a part of a higher depth in front (a hand at the face, the near arm over long hair; the tool is its
    own layer, so the hair under it is kept); a forehead shadow stays only on the head;
  - the colours are the hair slot's key set (b): the six steps of the v2 ramp of its default colour, the shine on the top
    step (its own key), so every dye and the two-tone modes work (wardrobe378.js wdKeys2, wdHair2).
The checks: hair-drift (LESSONS P1 b1), each frame's layer against its clip's first at the same pitch and lag, moved by the
heads' offsets, 0 px, with a planted 1 px shift proving the line can fail; hair-fit, each frame composed as the game does it
against the same frame drawn with the style on by itself, at most FIT_TOL px (the head's own outline or a brow stamp moving an
edge pixel); hair-in-frame, no hair on the body frame's sides.

  python3 hair2v.py <style,...|b1|b2|b3> [judge DIR]   -> the layers, and the judge sheets and checks in DIR
"""
import os, sys, math, json
os.environ.setdefault('ART2X_H', '168')
import numpy as np
from PIL import Image, ImageDraw
import pl2x
S = pl2x.S
from player2x import H, W, PX, PY, RAMPS, MAT_ID, MAT_NAME, CAP
import player2x as X2
import hd_index as HI
import hairs2   # the styles (registers them in S.HAIRS)

FACINGS, FH = pl2x.FACINGS, pl2x.FH
BATCHES = hairs2.BATCHES
KIND = {'head': 1, 'ear': 2}
HAIR_MAT = 's2_hair_v2'

def setup():
    pl2x.setup()
    RAMPS[HAIR_MAT] = pl2x.style_ramp('hair')   # key set (b): the hair slot's six v2 steps
    if HAIR_MAT not in MAT_ID: MAT_ID[HAIR_MAT] = len(MAT_NAME); MAT_NAME.append(HAIR_MAT)
    CAP[HAIR_MAT] = 5

def hair_parts(F, style):
    """the style drawn on F (its own head), in the hair slot's colours"""
    n0 = len(F.parts); S.HAIRS[style](F)
    for p in F.parts[n0:]:
        if p.mat.startswith('s2_hair'): p.mat = HAIR_MAT
    return F.parts[n0:]

def rend(F, parts, hair=True):
    st = [(t[1], t[2], t[3], t[4]) + tuple(t[5:6]) for t in F.stamps]
    ca = [(('hair',), 1 if not F.mir else -1, 2, ('head', 'ear'), 1)] if hair else []
    return np.array(S.bolden(X2.render(parts, st, ca, bold=True, stamp_skip=S.stamp_skip(F))))

def off(F, lag=True):
    sx = -1 if F.mir else 1; lx, ly = (int(F.lag[0]), int(F.lag[1])) if lag else (0, 0)
    return sx * (F.hox + lx), F.hy + ly

_SPR = {}
def sprite(style, body, F0, lag=(0, 0), clip='idle'):
    """the style's sprite on F0's head (its facing and pitch), with the hair's follow-through lag drawn in (the hair a whole pixel
    off the head, so its edge and its shadow on the forehead are right): {rgba, z, kind, off}. clip: the clip it is pasted on (F0
    may be another clip's frame with the same pitch); a style with per-clip shapes (hairs2.VARIANT) draws that clip's, and the
    key keeps one sprite per shape"""
    lag = (int(lag[0]), int(lag[1])); var = hairs2.variant(style, clip, F0.fac); key = (style, body, F0.fac, F0.pitch, lag, var)
    if key in _SPR: return _SPR[key]
    F = S.build(body, F0.fac, F0.frame, 'base_' + body, None); F.lag = (lag[0], lag[1], 0); F.hclip = clip
    head = [p for p in F.parts if p.name in KIND]
    hp = hair_parts(F, style)
    A = rend(F, head, hair=False); B = rend(F, head + hp)
    z = np.full((H, W), -1e9, np.float32); kind = np.zeros((H, W), np.int8); own = np.zeros((H, W), bool)
    for p in sorted(head + hp, key=lambda q: q.z): z[p.mask] = p.z; kind[p.mask] = KIND.get(p.name, 0); own = np.where(p.mask, p.name == 'hair', own)
    diff = ((A != B).any(-1) | own) & (B[..., 3] > 0)   # (and every pixel the hair is on top in: its edge where it meets the head's
    # outline in the same colour would be left to the bald frame, whose outline is not always there)
    out = dict(rgba=np.where(diff[..., None], B, 0).astype(np.uint8), z=np.where(diff, z, -1e9), kind=np.where(diff, kind, -1), off=off(F, lag=False))
    _SPR[key] = out
    return out

def zmap(F):
    """the frame's top part's depth and kind per pixel, the tool and any hair left out"""
    z = np.full((H, W), -1e9, np.float32); kind = np.zeros((H, W), np.int8)
    for p in sorted(F.parts, key=lambda q: q.z):
        if p.name in S.TOOL_PARTS or p.name == 'hair': continue
        z[p.mask] = p.z; kind[p.mask] = KIND.get(p.name, 0)
    return z, kind

def paste(sp, F, zk=None, ends=None):
    """the sprite on frame F: moved by the head's offset and the follow-through, cut where the frame has a part in front.
    ends: (row, ex, ey): the sprite's rows from `row` down (the long ends) moved ex, ey more, as one block, the row they leave
    stretched so no gap opens (hair2x.swing)"""
    fz, fk = zk if zk is not None else zmap(F)
    (x, y), (x0, y0) = off(F, lag=False), sp['off']; dx, dy = int(x - x0), int(y - y0)
    out = np.zeros((H, W, 4), np.uint8)
    ys, xs = np.nonzero(sp['rgba'][..., 3])
    if ends and (ends[1] or ends[2]):
        r0, ex, ey = ends; low = ys >= r0
        ddx = np.where(low, ex, 0); ddy = np.where(low, ey, 0)
        if ey > 0:   # (the ends dropped: their first row repeated up into the gap they leave, so it never opens)
            bx = xs[ys == r0]; n = len(bx)
            ys = np.concatenate([ys] + [np.full(n, r0)] * ey); xs = np.concatenate([xs] + [bx] * ey)
            ddy = np.concatenate([ddy] + [np.full(n, k) for k in range(ey)]); ddx = np.concatenate([ddx] + [np.full(n, int(round(ex * k / ey))) for k in range(ey)])
        order = np.argsort((ys < r0).astype(int), kind='stable')   # (the cap last, over the ends)
        ys, xs, ddx, ddy = ys[order], xs[order], ddx[order], ddy[order]
        y2, x2 = ys + dy + ddy, xs + dx + ddx
    else: y2, x2 = ys + dy, xs + dx
    ok = (y2 >= 0) & (y2 < H) & (x2 >= 0) & (x2 < W); ys, xs, y2, x2 = ys[ok], xs[ok], y2[ok], x2[ok]
    sz, sk = sp['z'][ys, xs], sp['kind'][ys, xs]
    keep = np.where(sk == 0, sz > fz[y2, x2], fk[y2, x2] == sk)
    out[y2[keep], x2[keep]] = sp['rgba'][ys[keep], xs[keep]]
    if (~keep).any():   # where the frame cut it, no hair pixel is left alone (it would flicker against the hand)
        hair = np.zeros((H, W), bool); hair[y2[keep & (sk == 0)], x2[keep & (sk == 0)]] = True
        key = out[..., 0].astype(int) << 16 | out[..., 1].astype(int) << 8 | out[..., 2]
        for yy, xx in zip(*np.nonzero(hair)):
            nb = [(yy + j, xx + i) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i or j) and 0 <= yy + j < H and 0 <= xx + i < W and out[yy + j, xx + i, 3]]
            if any(key[q] == key[yy, xx] for q in nb): continue
            hn = [key[q] for q in nb if hair[q]]
            if len(hn) >= 2: k = max(set(hn), key=hn.count); out[yy, xx, :3] = ((k >> 16) & 255, (k >> 8) & 255, k & 255)
            else: out[yy, xx] = 0
    return out

_FR = {}
def frames(body):
    """every v2 frame of a body (built once, shared by every style): {(clip, facing, i): F}"""
    if body in _FR: return _FR[body]
    out = {}
    for c in pl2x.DRAWN:
        cl = pl2x.CLIPS[c]
        if c == 'strike': S.WEAPON[0] = 'club'
        for fac in FACINGS:
            for i in range(cl['n']):
                F = S.build(body, fac, (c, i), 'base_' + body, None); F.zk = zmap(F)
                F.parts = []; F.stamps = []; F.casts = []; F.smear = None; F.headmask = None; F.afront = None   # (only the head's
                # offsets, pitch and lag and the depth map are kept: a frame's parts with their normals ran to gigabytes)
                out[(c, fac, i)] = F
    _FR[body] = out
    return out

def pitch_ref(body):
    """per facing and pitch, the first frame with it (the idle's first for the level head)"""
    fr = frames(body); ref = {}
    for (c, fac, i), F in sorted(fr.items(), key=lambda kv: kv[0][0] == 'hurt'):   # (the hurt's raised brows last: drawn into a
        ref.setdefault((fac, F.pitch), F)                                          # sprite they marked a fringe on other clips)
    for fac in FACINGS: ref[(fac, 0.0)] = fr[('idle', fac, 0)]
    return ref

FOLLOW = 2   # px the long ends may trail the head by
def ends_of(style, sp, F, prev):
    """the long ends' follow-through (hairs2.SWING: the head's row below which the hair hangs free): they stay a frame where
    the head was, up to FOLLOW px behind it"""
    if style not in hairs2.SWING or prev is None: return None
    (x, y), (xp, yp) = off(F, lag=False), off(prev, lag=False)
    ex, ey = int(np.clip(xp - x, -FOLLOW, FOLLOW)), int(np.clip(yp - y, -FOLLOW, FOLLOW))
    return (int(hairs2.SWING[style] + sp['off'][1]), ex, ey)

def prev_of(body, c, fac, i):
    """the frame before in the clip (a loop's first: its last; a one-shot's first: none)"""
    cl = pl2x.CLIPS[c]
    if i > 0: return frames(body)[(c, fac, i - 1)]
    return frames(body)[(c, fac, cl['n'] - 1)] if cl.get('loop') else None

def layer(style, body, F, prev=None):
    ref = pitch_ref(body)[(F.fac, F.pitch)]; sp = sprite(style, body, ref, F.lag[:2], F.frame[0])
    return paste(sp, F, F.zk, ends_of(style, sp, F, prev))

def sheets(style, body):
    """the style's layer sheets for a body: {group: Image}"""
    fr = frames(body); out = {}
    for g, clips in pl2x.GROUPS.items():
        w, h = pl2x.group_size(g); sh = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        for c in clips:
            if c not in pl2x.DRAWN: continue
            cl = pl2x.CLIPS[c]
            for k, fac in enumerate(FACINGS):
                for i in range(cl['n']):
                    a = layer(style, body, fr[(c, fac, i)], prev_of(body, c, fac, i))
                    sh.alpha_composite(Image.fromarray(a[:FH], 'RGBA'), (i * W, (cl['row'] + k) * FH))
        out[g] = sh
    return out

OUT = os.environ.get('HAIR_OUT') or pl2x.HD   # (HAIR_OUT: stage the sheets elsewhere)
def write(style, body):
    os.makedirs(OUT, exist_ok=True)
    for g, im in sheets(style, body).items():
        n = f'pl2_hair_{style}' + ('' if g == 'move' else '_' + g) + f'_{body}.png'
        im.save(os.path.join(OUT, n), optimize=True)

# ---------------------------------------------------------------- the checks
DRIFT_CLIPS = ('idle', 'walk', 'run', 'reach', 'hurt', 'sit', 'spellcast', 'axe', 'hoe', 'rod')
FIT_TOL = 4   # px a frame may differ from the per-frame drawing (the head's own outline moving an edge pixel, a brow stamp)
def drift(style, body, clips=DRIFT_CLIPS, plant=None):
    """the drift (LESSONS P1 b1): in each clip and facing, each frame's layer against the first frame with its pitch and lag,
    moved by the heads' whole-pixel offsets, over the pixels both show: (worst px, [frames that drift]). plant: (clip,
    facing, i, dx) shifts that frame's layer, to prove the line can fail"""
    fr = frames(body); bad = []; worst = 0; first = {}
    for (c, fac, i), F in sorted(fr.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2])):
        if c not in clips: continue
        a = layer(style, body, F)
        if plant and plant[:3] == (c, fac, i): a = np.roll(a, plant[3], 1)
        key = (c, fac, F.pitch, int(F.lag[0]), int(F.lag[1])); o = off(F, lag=False)
        if key not in first: first[key] = (a, o); continue
        a0, o0 = first[key]; dx, dy = int(o[0] - o0[0]), int(o[1] - o0[1])
        b = np.roll(np.roll(a0, dy, 0), dx, 1); both = (a[..., 3] > 0) & (b[..., 3] > 0)
        from scipy import ndimage as ndi   # (over the interior: where a part in front cuts the layer, the lone-pixel clean-up
        both &= ndi.binary_erosion(both, structure=np.ones((3, 3), bool))   # recolours an edge pixel, and that is the cut, not drift)
        n = int((both & (a[..., :3] != b[..., :3]).any(-1)).sum())
        if n: bad.append(f'{c} {fac}{i}: {n} px'); worst = max(worst, n)
    return worst, bad

def fit(style, body, clips=DRIFT_CLIPS):
    """the layer as the game composes it (the bald frame, the layer over it) against the same frame drawn with the style on by
    itself (style2x's per-frame hair, which follows the head's own drawing), over the hair where nothing else covers it and
    6 px clear of where the frame's cover changes: (worst px, [frames over FIT_TOL]). It catches a texture or a split that
    does not ride the head (it found the mohawk's fin strips on the screen's columns)"""
    from scipy import ndimage as ndi
    fr = frames(body); bad = []; worst = 0
    for (c, fac, i), F in fr.items():
        if c not in clips: continue
        a = layer(style, body, F)
        G = S.build(body, fac, (c, i), 'base_' + body, None); G.hclip = c   # (its clip's shape: hairs2.VARIANT)
        hp = hair_parts(G, style); full = rend(G, [p for p in G.parts if p.name not in S.TOOL_PARTS])
        st0 = G.stamps; G.stamps = []; bare = rend(G, [p for p in G.parts if p.name not in S.TOOL_PARTS]); G.stamps = st0
        marks = (full != bare).any(-1)   # (the face's marks: the per-frame drawing paints them over the hair, the game under it)
        top = np.full((H, W), -1)
        for j in sorted(range(len(G.parts)), key=lambda j: G.parts[j].z):
            if G.parts[j].name not in S.TOOL_PARTS: top[G.parts[j].mask] = j
        own = np.isin(top, [j for j, p in enumerate(G.parts) if p.name == 'hair'])
        other = (top >= 0) & ~own
        clear = ~ndi.binary_dilation(other & ~np.isin(top, [j for j, p in enumerate(G.parts) if p.name in KIND]), iterations=6)
        base = rend(F, [p for p in F.parts if p.name not in S.TOOL_PARTS], hair=False)
        comp = np.where(a[..., 3:4] > 0, a, base)
        lum = lambda q: q[..., 0] * 0.299 + q[..., 1] * 0.587 + q[..., 2] * 0.114
        rim = (lum(full) < 45) & ((comp[..., 3] == 0) | (lum(comp) < 45))   # (the bold outline's doubling follows the pixels beside it)
        inner = (PX > 5) & (PX < W - 5)   # (near the frame's border the outline is the canvas's: see edge())
        n = int((own & clear & ~rim & ~marks & inner & ((comp[..., :3] != full[..., :3]).any(-1) | (comp[..., 3] == 0))).sum())
        worst = max(worst, n)
        if n > FIT_TOL: bad.append(f'{c} {fac}{i}: {n} px')
    return worst, bad

def clip_shape(style, body):
    """a style with per-clip shapes (hairs2.VARIANT): the px where its idle-pitch sprite front on for the moves and for a right-hand
    tool clip differ (0 would mean the clip's key never reached the drawing), and which clips take which shape"""
    ref = pitch_ref(body)[('S', 0.0)]
    back = [c for c in pl2x.DRAWN if hairs2.variant(style, c, 'S') != hairs2.variant(style, 'idle', 'S')]
    if not back: return 0, 'one shape'
    a = sprite(style, body, ref, (0, 0), 'idle')['rgba'][..., 3] > 0; b = sprite(style, body, ref, (0, 0), back[0])['rgba'][..., 3] > 0
    keys = {}
    for c in pl2x.DRAWN:
        for f in FACINGS: keys.setdefault(hairs2.variant(style, c, f), []).append(c + ' ' + f)
    main = max(keys, key=lambda k: len(keys[k]))
    return int((a != b).sum()), '; '.join(f'{k}: {", ".join(v)}' for k, v in keys.items() if k != main) + f'; {main}: every other clip and facing'

TOOL_CLIPS = ('axe', 'pick', 'hoe', 'can', 'rod', 'strike')
_TF = {}
def tool_back_part(G, tp):
    """the tool pixels the game draws in the tool's BACK part though the frame faces S, W or E (91980c6b, pl2x.tool_layers): a tool
    part deeper than the torso (the strike's weapons, the can held at the far side) wherever no body lies under it; hair past the
    body's outline there lies over it"""
    if G.fac == 'N' or not tp.any(): return np.zeros_like(tp)
    tz = np.full((H, W), np.nan)
    for p in sorted(G.parts, key=lambda q: q.z):
        if p.name in S.TOOL_PARTS: tz[p.mask] = p.z
    tz = np.where(tp, tz, np.nan)
    for _ in range(2):   # (the bold outline's pixels have no part: a neighbour's depth, as pl2x does)
        miss = tp & np.isnan(tz)
        if not miss.any(): break
        for y, x in zip(*np.nonzero(miss)):
            nb = [tz[y + j, x + i] for i, j in ((-1, 0), (0, -1), (1, 0), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1))
                  if 0 <= y + j < H and 0 <= x + i < W and not np.isnan(tz[y + j, x + i])]
            if nb: tz[y, x] = max(nb)
    torso_z = min([p.z for p in G.parts if p.name == 'torso'] or [40])
    bo = np.array(pl2x.render_only(G, lambda p: p.name not in S.TOOL_PARTS))
    return tp & ~np.isnan(tz) & (tz < torso_z) & (bo[..., 3] == 0)

def tool_frames(body):
    """per tool frame (bald, as the game stacks it): the tool's pixels on top (its front part facing S, W and E; its back part,
    behind the player, facing N), the player's pixels without the tool, and the bald head and ears"""
    if body in _TF: return _TF[body]
    out = {}
    for c in TOOL_CLIPS:
        if c == 'strike': S.WEAPON[0] = 'club'
        for fac in FACINGS:
            for i in range(pl2x.CLIPS[c]['n']):
                G = S.build(body, fac, (c, i), 'base_' + body, None); im = np.array(S.draw(body, fac, (c, i), 'base_' + body, None, G))
                tp = pl2x.tool_pixels(G, im); hd = np.zeros((H, W), bool); th = np.zeros((H, W), bool)
                for p in G.parts:
                    if p.name in KIND: hd |= p.mask
                    if p.name in S.TOOL_PARTS and p.name not in ('haft', 'grip'): th |= p.mask   # (the tool's head: the axe's, pick's and hoe's
                    # head, the can, a weapon's blade or club)
                bk = tool_back_part(G, tp)   # (facing S, W, E: the tool's pixels in its back part, behind the hair)
                out[(c, fac, i)] = dict(tool=tp & ~bk, tool_back=bk, player=(im[..., 3] > 0) & ~tp, head=hd, thead=th & tp & ~bk)
    _TF[body] = out
    return out

def hair_mask(sp, F, ends=None):
    """the pixels of a pasted layer that are hair (not the forehead's shadow on the skin)"""
    q = dict(sp); rgba = sp['rgba'].copy(); rgba[sp['kind'] != 0] = 0; q['rgba'] = rgba
    return paste(q, F, F.zk, ends)[..., 3] > 0

def _runs(line):
    """(start, end) of each run of True in a 1-D bool array"""
    d = np.diff(np.concatenate([[0], line.astype(int), [0]])); return list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0] - 1))

def meet_kind(front, back, hidden, win):
    """how a tool and the hair meet in one place (win: the pixels round it): 'cross' (the part behind shows on two opposite
    sides of the part in front, on 2+ scanlines), 'behind' (it leaves the front part's edge across it, the front part running
    2+ px past it on both sides, and it shows 4+ px out from that edge), else 'kiss'"""
    vis = back & ~front; O = hidden & win
    if not O.any(): return 'kiss'
    lab = lambda y, x: 'B' if 0 <= y < H and 0 <= x < W and vis[y, x] else 'F' if 0 <= y < H and 0 <= x < W and front[y, x] else '0'
    crossed, exits, encl, touch = {'r': 0, 'c': 0}, {'r': 0, 'c': 0}, {'r': [], 'c': []}, {'r': 0, 'c': 0}
    for ax in ('r', 'c'):
        idx = sorted(set(np.nonzero(O)[0 if ax == 'r' else 1]))
        for k in idx:
            line = O[k] if ax == 'r' else O[:, k]
            for a, b in _runs(line):
                pt = (lambda t: (k, t)) if ax == 'r' else (lambda t: (t, k))
                L, R = lab(*pt(a - 1)), lab(*pt(b + 1))
                if L == 'B' and R == 'B': crossed[ax] += 1
                elif 'B' in (L, R):
                    t, step = (a - 1, -1) if L == 'B' else (b + 1, 1); n = 0
                    while 0 <= t < (W if ax == 'r' else H) and vis[pt(t)]: n += 1; t += step
                    if n >= 4: exits[ax] += 1
                    elif n >= 1: touch[ax] += 1   # (it leaves at a slant: see below)
                def shut(kk):   # (the line kk: the front 2 px past both ends of the run)
                    q = (lambda t: (kk, t)) if ax == 'r' else (lambda t: (t, kk))
                    return all(lab(*q(a - j)) == 'F' for j in (1, 2)) and all(lab(*q(b + j)) == 'F' for j in (1, 2))
                encl[ax].append(any(shut(k + d) for d in (-2, -1, 0, 1, 2)))   # (a round head's top widens a row or two on)
    if crossed['r'] >= 2 or crossed['c'] >= 2: return 'cross'
    # (a diagonal crossing: the part behind shows past the hidden place at both ends along a slant, as a pick's head across a square
    # corner: two groups of 2+ px of it touching the hidden place, 150+ degrees apart round its middle)
    from scipy import ndimage as ndi
    ring = ndi.binary_dilation(O, structure=np.ones((3, 3), bool)) & vis
    if ring.sum() >= 4:
        ys, xs = np.nonzero(ring); oy, ox = np.nonzero(O)
        ang = np.degrees(np.arctan2(ys - oy.mean(), xs - ox.mean()))
        for a0 in ang:
            d = np.abs(((ang - a0 + 180) % 360) - 180)
            if (d <= 30).sum() >= 2 and (d >= 150).sum() >= 2: return 'cross'
    from scipy import ndimage as ndi
    lab_v, _ = ndi.label(vis, structure=np.ones((3, 3), bool)); ids = set(np.unique(lab_v[ndi.binary_dilation(O, structure=np.ones((3, 3), bool))])) - {0}
    big = sum(int((lab_v == j).sum()) for j in ids) >= 12   # (the part behind runs on away from the place: a pick's head leaving at a slant
    # shows only 1-3 px straight up from the hidden place, then runs off sideways)
    for ax, other in (('r', 'c'), ('c', 'r')):   # (leaving across rows needs the columns through it enclosed, and the other way)
        out_ok = exits[ax] >= 2 or (big and exits[ax] + touch[ax] >= 2)
        if out_ok and encl[other] and sum(encl[other]) >= min(2, len(encl[other])) and np.mean(encl[other]) >= 0.5: return 'behind'   # (the round head's top row
        # may be narrower than the tool leaving it)
    return 'kiss'

FEATURE = 4   # px past the bald head's outline from which hair is a crown feature (a crest, spikes, a flick, a knot, a bun, the afro's
# mass): the tool must cross it or keep 2 px off it. Nearer, it is the head's own volume (every cut's crown), which the tool met as it met
# the round-1 sample's hair the tool rounds were judged on
PAR_N, PAR_DEG = 6, 25   # a tool and a crown feature overlapping along each other: at most PAR_N px within PAR_DEG degrees (b1 r2
# critic: from behind the axe's haft stood along the mohawk's crest, so the crest read as its handle)
def parallel(comp, tool, hair=None):
    """the overlap is a strip PAR_N+ px long, three times as long as it is wide, lying within PAR_DEG of the tool's own long axis;
    and, given the hair, the hair round it (8 px) runs that way too where it is long and narrow (a haft along a crest, a club along a
    lock), not a thin tool crossing a lock at an angle, whose overlap is long only because the tool is thin"""
    from scipy import ndimage as ndi
    ys, xs = np.nonzero(comp)
    if len(ys) < PAR_N: return False
    def axis(yy, xx):
        cv = np.cov(np.vstack([xx, yy]).astype(float)); w, v = np.linalg.eigh(cv); return w, v[:, 1]
    w, v = axis(ys, xs)
    if w[1] <= 0 or w[0] > 0 and math.sqrt(w[1] / w[0]) < (2.0 if hair is not None else 3.0): return False   # (with the hair's own run
    # checked below, an overlap twice as long as wide lying along both already reads as one along the other: the lob's club wind-up)
    pr = (xs - xs.mean()) * v[0] + (ys - ys.mean()) * v[1]
    if pr.max() - pr.min() + 1 < PAR_N: return False
    ty, tx = np.nonzero(tool)   # (the tool's own direction: its haft's, the whole tool's long axis; a head's blob near the overlap has none)
    if len(ty) < 6: return False
    wt, vt = axis(ty, tx)
    if wt[0] > 0 and math.sqrt(wt[1] / wt[0]) < 2.0: return False
    if math.degrees(math.acos(min(1.0, abs(v[0] * vt[0] + v[1] * vt[1])))) >= PAR_DEG: return False
    if hair is not None:
        K8 = np.ones((3, 3), bool); loc = hair & ndi.binary_dilation(comp, structure=K8, iterations=8)
        hy, hx = np.nonzero(loc)
        if len(hy) >= 6:
            wh, vh = axis(hy, hx)
            if wh[0] > 0 and math.sqrt(wh[1] / wh[0]) >= 2.0 and math.degrees(math.acos(min(1.0, abs(vh[0] * vt[0] + vh[1] * vt[1])))) >= PAR_DEG:
                return False   # (the hair there is a lock running across the tool: a crossing)
    return True

MEET_DBG = None   # (a list: meet_frame adds each place it judged, (mask, kind), for the debug views)
SLIVER = 3   # px: a piece of a tool this small, cut off by the hair, reads as a speck on it: hide it or show 6+ px of it
HEAD_ROWS = 6
def meet_frame(fac, tool, player, head, hm, detail=False, thead=None):
    """one frame's meetings of the tool and the hair's crown features (hair FEATURE+ px past the bald outline), as the game stacks
    them: [(px, kind)]. An overlap is judged as a whole: a crossing (the part behind showing on two opposite sides of the part in
    front), the part behind leaving the front's broad edge, or wholly hidden; else a kiss. Apart from overlaps, 1 px of
    anything between the two, or the two touching edge to edge, is a near miss"""
    from scipy import ndimage as ndi
    K8 = np.ones((3, 3), bool)
    ext = tall = hm & ~ndi.binary_dilation(head, structure=K8, iterations=FEATURE)
    if not ext.any() or not tool.any(): return []
    if fac == 'N': front, back = hm | player, tool
    else: front, back = tool, hm
    hidden = back & front; vis = back & ~front; out = []
    near = lambda m, k=2: ndi.binary_dilation(m, structure=K8, iterations=k)
    O = hidden & near(tall, 1)
    if fac != 'N':   # (the tool in front: the hair under it judged whole, the part of it that stands past the head with the rest)
        lab0, k0 = ndi.label(hidden, structure=K8); keep = set(np.unique(lab0[O])) - {0}; O = np.isin(lab0, list(keep))
    lab, k = ndi.label(O, structure=K8); used = np.zeros((H, W), bool); okov = np.zeros((H, W), bool); n1 = lambda m: ndi.binary_dilation(m, structure=K8)
    for j in range(1, k + 1):
        comp = lab == j
        if comp.sum() < 2: continue
        kind = meet_kind(front, back, comp, np.ones((H, W), bool)); used |= near(comp, 2)
        if (ndi.binary_dilation(comp, structure=K8) & vis & (tall if fac != 'N' else True)).sum() < 2: kind = 'hidden'   # (the part behind
        # wholly hidden there: a feature behind the tool, or a tool behind the hair, with nothing of it meeting the other's edge)
        if parallel(comp, tool, tall): kind = 'kiss'   # (lying along each other, hidden or not: the crest read as the axe's handle, a club
        # laid over a lock hides it along its length; b2 r2 critic, the lob's club wind-up)
        if MEET_DBG is not None: MEET_DBG.append((comp, kind))
        if kind != 'kiss': okov |= comp
        if kind == 'kiss': out.append((int(comp.sum()), 'kiss', _box(comp), False, 0) if detail else (int(comp.sum()), 'kiss'))
    # slivers (b2 r1 critic: a 2-3 px grey sliver of the axe head over the afro's dome read as a speck on the hair): a piece of the tool
    # SLIVER px or smaller showing on its own against the hair, cut off from the rest of the tool by the hair
    tv = tool & ~front if fac == 'N' else tool & ~player
    lab, k = ndi.label(tv, structure=K8)
    for j in range(1, k + 1):
        comp = lab == j
        if comp.sum() <= SLIVER and (n1(comp) & hm & ~comp).any():
            out.append((int(comp.sum()), 'sliver', _box(comp), False, 0) if detail else (int(comp.sum()), 'sliver'))
            if MEET_DBG is not None: MEET_DBG.append((comp, 'sliver'))
    # a tool HEAD behind the hair is hidden, or shows HEAD_ROWS rows and a third of its own height (b2 r3 critic: a 7 x 3 px nub of
    # the axe head over the afro's dome read as a hair clip; 6 rows of a 20-row axe head read as the axe): less is a `nub`, 3 rows
    # or fewer always, whatever its width (thin parts, the hoe's blade, keep the 2 px-clear-or-hidden rule above). meet() fails it
    # in a held frame only: a transitional frame's short peek is reported
    if fac == 'N' and thead is not None and thead.any():
        hv = thead & ~front; hh = thead & hm
        if hv.any() and hh.any():
            rows_all = np.nonzero(thead.any(1))[0]; Ht = rows_all.max() - rows_all.min() + 1
            lab2, k2 = ndi.label(hv, structure=K8)
            for j in range(1, k2 + 1 if Ht > HEAD_ROWS else 1):   # (a head under HEAD_ROWS tall, the hoe's blade seen edge on, is a
                # thin part: the rules above judge it)
                comp = lab2 == j
                if not (n1(comp) & hm).any(): continue
                rr = np.nonzero(comp.any(1))[0]; hgt = rr.max() - rr.min() + 1
                if hgt <= 3 or hgt < HEAD_ROWS or hgt * 3 < Ht:
                    out.append((int(comp.sum()), 'nub', _box(comp), False, int(hgt)) if detail else (int(comp.sum()), 'nub'))
                    if MEET_DBG is not None: MEET_DBG.append((comp, 'nub'))
    # near misses and tangents, away from any overlap (where the part behind leaves from under the part in front, its corner with
    # the front's edge is no gap): a 1 px gap of anything but the two between them, or the two touching edge to edge
    hid = near(hidden, 2) | near(okov, 4); bg = ~front & ~back   # (a slanted tool's
    # approach to a crossing steps along the edge it crosses for a few px: no gap, it is the crossing's corner)
    c4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
    hfront = front & hm if fac == 'N' else front   # (facing N the hair, not the body, is what a tool behind must keep off)
    touch = (vis & ndi.binary_dilation(hfront, structure=c4)) & n1(ext) & ~hid   # (edge to edge, 0 px apart: contact, a kiss wherever it is)
    miss = (bg & n1(vis) & n1(hfront)) & n1(ext) & ~hid & ~n1(touch)   # (a 1 px gap of background between them)
    lab, k = ndi.label(n1(touch), structure=K8)
    for j in range(1, k + 1):
        comp = (lab == j) & touch
        if comp.sum() >= 2:
            out.append((int(comp.sum()), 'kiss', _box(comp), False, 0) if detail else (int(comp.sum()), 'kiss'))
            if MEET_DBG is not None: MEET_DBG.append((comp, 'kiss'))
    lab, k = ndi.label(n1(miss), structure=K8); chin = np.nonzero(head.any(1))[0].max() if head.any() else H
    for j in range(1, k + 1):
        comp = (lab == j) & miss
        if comp.sum() >= 2:
            b = _box(comp); c4n = lambda m: ndi.binary_dilation(m, structure=c4)
            L = int((comp & c4n(vis) & c4n(hfront)).sum())   # (its length: the gap px square on to both, not the diagonal corners at its ends)
            out.append((int(comp.sum()), 'miss', b, b[0] >= chin, L) if detail else (int(comp.sum()), 'miss'))   # (below: wholly at or
            # under the chin row, the bald head's lowest)
            if MEET_DBG is not None: MEET_DBG.append((comp, 'miss'))
    return out

def _box(m):
    ys, xs = np.nonzero(m); return (int(ys.min()), int(xs.min()), int(ys.max()), int(xs.max()))

# BELOW_CHIN (the owner's rule is "never clip"; a 1 px gap is no clip, but a kiss held still reads as contact): under the chin row (a
# lob's curtains, wavy's ends, a mullet's tail, long hair, tails and braids, which swing and trail a frame) a 1 px near miss passes
# when it is BELOW_CHIN px long or less, in one frame only (the same near miss in the frame before or after it fails both) and not
# in a held key pose (the wind-up, the hit, the rod's power, cast and wait, the can's pour: on screen 140 ms or more). Overlaps
# there are judged as above the chin: a crossing or behind, never a kiss, and never lying along each other.
BELOW_CHIN = 5
def held(c, i):
    """a key pose the clip holds on screen: the wind-up and the hit, the rod's power, cast and wait, the can's pour (140 ms or more)"""
    k = pl2x.CLIPS[c]; return k['ms'][i] >= 140 or i == k.get('hit') or (c in ('axe', 'pick', 'hoe') and i == 2)

def below_chin(det, held_fn=held, near=3):
    """det: {(clip, fac, i): [(px, kind, box, below, length)]} -> (the same with the near misses BELOW_CHIN lets pass taken out,
    [(clip, fac, i, length, held)] of those)"""
    close = lambda a, b: a[0] - near <= b[2] and b[0] - near <= a[2] and a[1] - near <= b[3] and b[1] - near <= a[3]
    out, cleared = {}, []
    for (c, fac, i), got in det.items():
        keep = []
        for g in got:
            px, kind, box, below, L = g
            if kind == 'miss' and below and 1 <= L <= BELOW_CHIN and not held_fn(c, i) and not any(
                    g2[1] == 'miss' and g2[2] is not None and close(box, g2[2]) for j in (i - 1, i + 1) for g2 in det.get((c, fac, j), [])):
                cleared.append((c, fac, i, L, held_fn(c, i))); continue
            keep.append(g)
        out[(c, fac, i)] = keep
    return out, cleared

def crossing_selftest():
    """the refined crossing rules on drawn cases, a lock hanging well clear of the head, the tool in front (facing S): a thick haft
    lying along the lock (kiss: they run the same way); a thin rod crossing it at 45 degrees (cross); a slanted tool stepping along
    the lock's edge 1 px off it, 3 px from a bar crossing it (the crossing's corner: nothing) and 14 px from it (a near miss)"""
    head = np.zeros((H, W), bool); head[10:30, 30:66] = True
    hm = head.copy(); hm[40:100, 40:46] = True   # (the lock)
    def kinds(tool):
        V = []; global MEET_DBG
        keep, MEET_DBG = MEET_DBG, V
        try: g = meet_frame('S', tool, np.zeros((H, W), bool), head, hm, detail=True)
        finally: MEET_DBG = keep
        return sorted(set(k for _, k in V)), sorted(set(x[1] for x in g))
    haft = np.zeros((H, W), bool); haft[50:76, 41:45] = True
    rod = np.zeros((H, W), bool)
    for r in range(48, 74): rod[r, 30 + (r - 48)] = rod[r, 31 + (r - 48)] = True
    def stair(end):
        m = np.zeros((H, W), bool); m[88:91, 32:54] = True   # (a bar crossing the lock)
        for k in range(6): m[end - k, 38 - k] = True   # (a slanted edge stepping down to 1 px off the lock's left side)
        return m
    got = [kinds(haft)[1], kinds(rod)[0], kinds(stair(85))[1], kinds(stair(74))[1]]
    # a tool head behind a dome of hair (facing N), 2 px of it showing over the dome (a sliver), or 8 px of it (behind)
    dome = np.zeros((H, W), bool); dome[20:60, 28:68] = True; hd2 = np.zeros((H, W), bool); hd2[30:60, 33:63] = True
    def head_behind(top):
        tl = np.zeros((H, W), bool); tl[max(top, 21):34, 44:52] = True
        if top < 21: tl[top:21, 47:50] = True   # (its tip: 3 px over the dome's top row, or 9 rows of it)
        g = meet_frame('N', tl, np.zeros((H, W), bool), hd2, dome, detail=True); return sorted(set(x[1] for x in g))
    got += [head_behind(19), head_behind(12)]
    # facing N, a knot standing over a dome and a tool head behind it: the head sitting on the knot's top (a column) or across it,
    # showing on both sides of it (a cross)
    knot = np.zeros((H, W), bool); knot[27:60, 30:66] = True; knot[10:27, 45:51] = True   # (a thin dome, 3 px over the head: only the knot stands past it)
    def stack_with(r0, r1, c0, c1):
        th = np.zeros((H, W), bool); th[r0:r1, c0:c1] = True; return 'stack' if stacks('N', th, knot, hd2) else 'ok'
    got += [stack_with(2, 10, 44, 52), stack_with(8, 16, 41, 55)]
    # the afro's N wind-up: an axe head (rows 16-35, x 41-52) behind a dome: 4 of its 20 rows over the dome (a sliver, whatever its
    # width), 7 rows over it (6 rows and a third of its height: the tool), or none (hidden)
    def head_over(top):
        dm = np.zeros((H, W), bool); dm[top:60, 26:70] = True; hd3 = np.zeros((H, W), bool); hd3[36:60, 30:66] = True
        th = np.zeros((H, W), bool); th[16:36, 41:53] = True
        g = meet_frame('N', th, np.zeros((H, W), bool), hd3, dm, detail=True, thead=th); return 'nub' if any(x[1] == 'nub' for x in g) else 'ok'
    got += [head_over(20), head_over(23), head_over(15)]
    # the same 4-row nub in the axe's held wind-up (frame 2: fails) and in the transitional frame after it (frame 3: reported)
    nb = [(48, 'nub', (16, 41, 19, 52), False, 4)]; kept, rep = held_nubs({('axe', 'N', 2): nb, ('axe', 'N', 3): nb})
    got += ['nub' if kept[('axe', 'N', 2)] else 'ok', 'reported' if (not kept[('axe', 'N', 3)] and rep == [('axe', 'N', 3, 4)]) else 'nub']
    want = [['kiss'], ['cross'], [], ['miss'], None, [], 'stack', 'ok', 'nub', 'ok', 'ok', 'nub', 'reported']
    ok = all(g == w for g, w in zip(got, want) if w is not None) and 'sliver' in got[4]
    return ok, 'haft along it ' + ('/'.join(got[0]) or 'ok') + ', rod across it ' + ('/'.join(got[1]) or 'none') + \
        ', stair 3 px from a crossing ' + ('/'.join(got[2]) or 'ok') + ', 14 px from it ' + ('/'.join(got[3]) or 'ok') + \
        ', a tool tip 3 px over a dome ' + ('/'.join(got[4]) or 'ok') + ', 24 px over it ' + ('/'.join(got[5]) or 'ok') + \
        f', a head on a knot\'s top {got[6]}, across it {got[7]}, an axe head 4 of 20 rows over a dome {got[8]}, 7 rows {got[9]}, hidden {got[10]}, the 4-row nub held {got[11]}, transitional {got[12]}'

def held_nubs(det, held_fn=held):
    """a tool head's nub over the hair fails in a held frame (the wind-up key pose, the hit, 140 ms or more); in a transitional
    frame it is on screen for one short frame: reported, not failed. -> (det without those, [(clip, facing, frame, rows)])"""
    rep = [(c, fac, i, g[4]) for (c, fac, i), got in det.items() if not held_fn(c, i) for g in got if g[1] == 'nub']
    return {k: [g for g in got if g[1] != 'nub' or held_fn(k[0], k[2])] for k, got in det.items()}, rep

def below_chin_selftest():
    """BELOW_CHIN on drawn cases: a lock hanging under the chin, a tool 1 px off it for 4 px: in one frame it passes; the same in two
    frames running fails both; in a held pose it fails"""
    head = np.zeros((H, W), bool); head[10:40, 30:60] = True
    hm = head.copy(); hm[8:10, 30:60] = True; hm[40:62, 30:38] = True   # (a lock hanging 22 px under the chin)
    tool = np.zeros((H, W), bool); tool[50:54, 39:41] = True   # (4 px beside it, 1 px off)
    g = meet_frame('S', tool, np.zeros((H, W), bool), head, hm, detail=True)
    one, c1 = below_chin({('rod', 'S', 4): g, ('rod', 'S', 5): []}, held_fn=lambda c, i: False)
    two, c2 = below_chin({('rod', 'S', 4): g, ('rod', 'S', 5): g}, held_fn=lambda c, i: False)
    hld, c3 = below_chin({('rod', 'S', 6): g}, held_fn=lambda c, i: True)
    tool0 = np.zeros((H, W), bool); tool0[50:54, 38:40] = True   # (the same tool edge to edge with the lock: 0 px, contact)
    g0 = meet_frame('S', tool0, np.zeros((H, W), bool), head, hm, detail=True)
    zero, c4 = below_chin({('rod', 'S', 4): g0, ('rod', 'S', 5): []}, held_fn=lambda c, i: False)
    got = ['pass' if not one[('rod', 'S', 4)] else 'fail', 'fail' if two[('rod', 'S', 4)] and two[('rod', 'S', 5)] else 'pass',
           'fail' if hld[('rod', 'S', 6)] else 'pass', 'fail' if zero[('rod', 'S', 4)] else 'pass']
    return (bool(g) and got == ['pass', 'fail', 'fail', 'fail']), (f'a {g[0][4]} px near miss, ' if g else 'no near miss drawn, ') + ', '.join(got)

STACK_TOL = 2   # px: a tool head and a crown feature whose middles are this near one column, touching, stack into one shape (b1 r3: the
# axe head sat dead centre on the mohawk's fan and read as one column)
STACK_W = 20   # px: a crown feature this wide or narrower can stack into a column with a tool head (a crest's fan, a knot, a bun);
# a wider mass (an afro's dome, a lob's curtain) cannot: the head sits on it or crosses it, it does not extend it
STACK_FROM = set(hairs2.BATCHES['b2'] + hairs2.BATCHES['b3'])   # (the rule holds from batch 2 on; the locked batch-1 styles are reported, not changed)
def stacks(fac, thead, hm, head):
    """facing N or S: each crown feature (hair FEATURE+ px past the bald outline) that a visible tool head touches, their middles
    within STACK_TOL px of one column: [px of the feature]"""
    from scipy import ndimage as ndi
    if fac not in ('N', 'S') or not thead.any(): return []
    K8 = np.ones((3, 3), bool)
    tall = hm & ~ndi.binary_dilation(head, structure=K8, iterations=FEATURE)
    lab, k = ndi.label(tall, structure=K8); out = []; chin = np.nonzero(head.any(1))[0].max()
    for j in range(1, k + 1):
        comp = lab == j
        if comp.sum() < 4: continue
        if np.nonzero(comp)[0].min() >= chin - FEATURE: continue   # (a crown feature stacks: the ends under the chin hang beside the body)
        if comp.any(0).sum() > STACK_W: continue   # (a mass wider than a column: an afro's dome, a lob's curtain)
        near = thead & ndi.binary_dilation(comp, structure=K8, iterations=2)
        if not near.any(): continue
        hn = thead & ndi.binary_dilation(comp, structure=K8, iterations=8)
        hv = thead & ~hm if fac == 'N' else thead   # (the head where it shows: behind the hair facing N, over it facing S)
        both = 0
        for y in np.nonzero(comp.any(1) & hv.any(1))[0]:
            xs = np.nonzero(comp[y])[0]
            if hv[y, :xs.min()].any() and hv[y, xs.max() + 1:].any(): both += 1
        if both >= 2: continue   # (the head crosses the feature, showing on both sides of it: a cross, not a column)
        hx = np.nonzero(hn)[1].mean(); fx = np.nonzero(comp)[1].mean()
        if abs(hx - fx) <= STACK_TOL: out.append(int(comp.sum()))
    return out

HAFT_TOL = 3   # px: a narrow length hanging under the head this near a raised tool's column reads as its handle
def haft_line(fac, thead, tool, hm, head):
    """facing N, a tool raised over the crown (its head showing above the hair) and a narrow length of hair hanging under the head
    (a tail, a braid: 14 px wide or less, 5+ rows) whose middle lies within HAFT_TOL px of the tool's column (its haft where it goes
    behind the hair, or its head): the head, the tie and the tail stack on one line and the tail reads as the tool's handle running
    on under the head (b3 r2 critic, the ponytail's N wind-ups; LESSONS b1 r3). The stack check missed it: the tie and the tail lie
    inside the head's outline or under the chin, so they are no crown feature. -> [px of each such length]"""
    from scipy import ndimage as ndi
    if fac != 'N' or not thead.any() or not hm.any() or not head.any(): return []
    vis = thead & ~hm; hr = np.nonzero(hm.any(1))[0]
    if vis.sum() < 4 or np.nonzero(vis)[0].mean() > hr.min() + 4: return []   # (the head raised over the crown, not held low)
    cols = [np.nonzero(vis)[1].mean()]
    haft = tool & ~thead; hy = np.nonzero(haft.any(1))[0]
    if len(hy):
        band = haft & (np.arange(H)[:, None] >= hy.max() - 6); cols.append(np.nonzero(band)[1].mean())   # (its lowest rows: where it goes behind)
    chin = np.nonzero(head.any(1))[0].max()
    low = hm & (np.arange(H)[:, None] > chin); lab, k = ndi.label(low, structure=np.ones((3, 3), bool)); out = []
    for j in range(1, k + 1):
        comp = lab == j; ys, xs = np.nonzero(comp)
        if xs.max() - xs.min() + 1 > 14 or ys.max() - ys.min() + 1 < 5: continue
        if min(abs(xs.mean() - cx) for cx in cols) <= HAFT_TOL: out.append(int(comp.sum()))
    return out

def haft_line_selftest():
    """a tool head raised over a dome (facing N) and a 6 px tail hanging under the head: on the tool's column it stacks (fails); 8 px
    off it, it passes; held low (the head under the hair's top), nothing"""
    head = np.zeros((H, W), bool); head[36:70, 32:64] = True
    tool = np.zeros((H, W), bool); tool[14:34, 40:52] = True; tool[34:60, 45:47] = True; th = tool.copy(); th[34:60] = False
    def case(x0, raise_=True):
        hm = head.copy(); hm[33:36, 34:62] = True; hm[70:90, x0:x0 + 6] = True
        t, h_ = (tool, th) if raise_ else (np.roll(tool, 60, 0), np.roll(th, 60, 0))
        return 'stack' if haft_line('N', h_, t, hm, head) else 'ok'
    got = [case(43), case(53), case(43, False)]
    return got == ['stack', 'ok', 'ok'], ', '.join(got)

def meet(style, body, clips=TOOL_CLIPS, stack=None):
    """the tool and the hair standing past the bald head's outline (a crest, spikes, volume), as the game stacks them, in every
    frame of the tool clips, all facings: where they overlap it must be a crossing (the part behind showing on two opposite sides
    of the part in front) or the part behind leaving a broad edge of it, never a kiss (a tool resting on a hair tip, or running
    along a hair edge with the part behind on one side); where they don't, 2+ px of background between them, under the chin
    as BELOW_CHIN allows: (frames checked, [frames with a kiss or a near miss: px]); MEET_CLEARED[(style, body)] counts the near
    misses BELOW_CHIN let pass"""
    fr = frames(body); tf = tool_frames(body); ref = pitch_ref(body); det = {}; n = 0
    for (c, fac, i), t in tf.items():
        if c not in clips: continue
        F = fr[(c, fac, i)]; sp = sprite(style, body, ref[(fac, F.pitch)], F.lag[:2], c)
        hm = hair_mask(sp, F, ends_of(style, sp, F, prev_of(body, c, fac, i))); n += 1
        got = meet_frame(fac, t['tool'], t['player'], t['head'], hm, detail=True, thead=t['thead'] if fac == 'N' else None)
        if t['tool_back'].any():   # (the tool's back part facing S, W, E: behind the hair, judged as facing N judges a tool)
            got += meet_frame('N', t['tool_back'], t['player'], t['head'], hm, detail=True)
        if stack if stack is not None else style in STACK_FROM:
            got += [(px, 'stack', None, False, 0) for px in stacks(fac, t['thead'], hm, t['head'])]
            got += [(px, 'haftline', None, False, 0) for px in haft_line(fac, t['thead'], t['tool'], hm, t['head'])]
        det[(c, fac, i)] = got
    det, MEET_CLEARED[(style, body)] = below_chin(det)
    det, MEET_NUBS[(style, body)] = held_nubs(det)
    bad = [f'{c} {fac}{i}: ' + ', '.join(f'{k} {px} px' for px, k, *_ in got) for (c, fac, i), got in det.items() if got]
    return n, bad
MEET_CLEARED = {}
MEET_NUBS = {}   # (style, body) -> [(clip, facing, frame, rows showing)]: a tool head's short peek over the hair in a transitional frame, reported

def sil(style, body, fac):
    """the style's hair at 1x on the idle (each 2x2 block hair where 2+ of its pixels are), the bald head and ears at 1x"""
    F = pitch_ref(body)[(fac, 0.0)]; sp = sprite(style, body, F)
    hm = (sp['rgba'][..., 3] > 0) & (sp['kind'] == 0)
    hd = np.zeros((H, W), bool)
    G = S.build(body, fac, ('idle', 0), 'base_' + body, None)
    for p in G.parts:
        if p.name in KIND: hd |= p.mask
    one = lambda m: m[:H // 2 * 2, :W // 2 * 2].reshape(H // 2, 2, W // 2, 2).sum((1, 3)) >= 2
    return one(hm), one(hd)

IOU_TIGHT = [('S', ('crop', 'short', 'sidepart'), 0.75),   # (b1 r2 critic: front on the three close cuts merged into one dome at 0.82)
             ('S', ('curly', 'afro'), 0.75), ('S', ('bob', 'lob'), 0.75), ('S', ('wavy', 'lob'), 0.75),   # (batch 2's nearest neighbours, from the start)
             ('S', ('wavy', 'bob'), 0.75),   # (b2 r1 critic: wavy and bob the closest pair front on)
             ('S', ('long', 'curlylong'), 0.75), ('S', ('long', 'lob'), 0.75), ('S', ('ponytail', 'halfup'), 0.75), ('S', ('bun', 'topknot'), 0.75),
             ('S', ('pigtails', 'braids'), 0.75), ('S', ('spacebuns', 'pigtails'), 0.75)]   # (batch 3's nearest neighbours, from the start)
IOU_MAX = 0.85   # two styles' 1x hair silhouettes in one facing may share at most this much (intersection over union)
def iou_table(styles, bodies=('m', 'f')):
    """every pair of styles, in every facing and body: the 1x hair silhouettes' IoU. -> {(a, b): {(body, fac): iou}}"""
    S1 = {(st, b, f): sil(st, b, f)[0] for st in styles for b in bodies for f in FACINGS}
    out = {}
    for x in range(len(styles)):
        for y in range(x + 1, len(styles)):
            a, b_ = styles[x], styles[y]; out[(a, b_)] = {}
            for bd in bodies:
                for f in FACINGS:
                    p, q = S1[(a, bd, f)], S1[(b_, bd, f)]; u = (p | q).sum()
                    out[(a, b_)][(bd, f)] = float((p & q).sum() / u) if u else 1.0
    return out

def sil_sheet(styles, bodies=('m', 'f'), z=4):
    """the greyscale 1x silhouettes side by side per facing (the hair dark, the bald head light), each body, with the worst IoU
    against any other style under each"""
    t = iou_table(styles, bodies); cw, ch = 34, 34
    im = Image.new('RGB', ((len(styles) + 1) * cw, len(bodies) * 4 * (ch + 8) + 12), (128, 128, 128)); d = ImageDraw.Draw(im)
    for bi, bd in enumerate(bodies):
        for k, f in enumerate(FACINGS):
            y0 = 12 + (bi * 4 + k) * (ch + 8); d.text((2, y0 + 10), f'{bd}{f}', fill=(255, 255, 255))
            for j, st in enumerate(styles):
                hm, hd = sil(st, bd, f); a = np.full(hm.shape + (3,), 128, np.uint8); a[hd] = (205, 205, 205); a[hm] = (40, 40, 40)
                im.paste(Image.fromarray(a[9:9 + ch, 7:7 + cw], 'RGB'), (cw * (j + 1), y0))
                w = max(v[(bd, f)] for (a_, b_), v in t.items() if st in (a_, b_))
                d.text((cw * (j + 1) + 4, y0 + ch - 1), f'{w:.2f}', fill=(255, 220, 120) if w > IOU_MAX else (230, 230, 230))
    im = im.resize((im.width * z, im.height * z), Image.NEAREST); d = ImageDraw.Draw(im)
    for j, st in enumerate(styles): d.text((cw * (j + 1) * z + 4, 2), st, fill=(255, 255, 255))
    return im

def edge(style, body):
    """hair cut by the body frame's sides (96 px wide): the frames whose hair touches the frame's left or right column"""
    fr = frames(body); bad = []
    for (c, fac, i), F in fr.items():
        a = layer(style, body, F)[:FH]; n = int((a[:, :1, 3] > 0).sum() + (a[:, -1:, 3] > 0).sum())
        if n: bad.append(f'{c} {fac}{i}: {n} px')
    return bad

# ---------------------------------------------------------------- judge sheets
DYES = ['#14100e', '#d8c27a', '#c85a24', '#9a9aa0', '#5a2a5a']   # black, blonde, ginger, grey, plum (LOOK_OPTS.hair)
def dyed(a, hexc):
    """the layer in another hair colour, as the game maps the slot's keys (key set (b): step for step to the dye's v2 ramp)"""
    base = HI.ramp2(pl2x.SLOT['hair'], 'hair'); to = HI.ramp2(tuple(int(hexc[i:i + 2], 16) for i in (1, 3, 5)), 'hair')
    out = a.copy()
    for f, t in zip(base, to):
        m = (a[..., 0] == f[0]) & (a[..., 1] == f[1]) & (a[..., 2] == f[2]) & (a[..., 3] > 0); out[m, :3] = t
    return out

LOOK = {'m': 'tee_m', 'f': 'plaid_f'}
PICKS = [('idle', 0, 'idle'), ('walk', 2, 'walk'), ('run', 1, 'run'), ('axe', 2, 'axe wind-up'), ('axe', 5, 'axe hit'), ('sit', 0, 'sit')]
def figure(style, body, c, fac, i, outfit=None, dye=None):
    """a frame with the style on: the look drawn bald, the hair layer over it (cut against that frame)"""
    fr = frames(body); F = fr[(c, fac, i)]
    G = S.build(body, fac, (c, i), outfit or LOOK[body], None)
    im = np.array(S.draw(body, fac, (c, i), outfit or LOOK[body], None, G))
    sp = sprite(style, body, pitch_ref(body)[(fac, F.pitch)], F.lag[:2], c)
    a = paste(sp, G, zmap(G), ends_of(style, sp, F, prev_of(body, c, fac, i)))
    if dye: a = dyed(a, dye)
    out = Image.fromarray(im, 'RGBA'); out.alpha_composite(Image.fromarray(a, 'RGBA'))
    if fac != 'N' and any(p.name in S.TOOL_PARTS for p in G.parts):   # (as the game stacks them: the tool's back part, the player
        # with the hair, the tool's front part; facing S, W or E the tool's pixels are its front part, over the hair, apart from a tool
        # drawn behind the torso where no body lies under it: its back part, under the hair)
        tp = pl2x.tool_pixels(G, im); tp &= ~tool_back_part(G, tp); o = np.array(out); o[tp] = im[tp]; out = Image.fromarray(o, 'RGBA')
    return out

def label(im, t, xy, col=(236, 230, 210, 255)): ImageDraw.Draw(im).text(xy, t, fill=col)

def style_sheet(style, drift_lines):
    """S W N E rows, the picked frames across, both bodies; then the five dyes on the idle; the drift line under it"""
    cw, ch = 112, 150; BG = (78, 74, 52, 255); blocks = []
    for body in ('m', 'f'):
        blk = Image.new('RGBA', (len(PICKS) * cw + 30, 4 * ch + 30), (24, 22, 20, 255))
        label(blk, f'{style}, {"male" if body == "m" else "female"} ({LOOK[body]})', (4, 1))
        for j, (c, i, nm) in enumerate(PICKS):
            label(blk, nm, (30 + j * cw + 4, 15))
            for k, fac in enumerate(FACINGS):
                cell = Image.new('RGBA', (cw, ch), BG); f = figure(style, body, c, fac, i)
                if c == 'sit': f = pl2x.seated(frames(body)[(c, fac, i)], f) if hasattr(pl2x, 'seated') else f
                cell.alpha_composite(f.crop((0, 0, W, min(H, ch + 0))).crop((0, 0, W, ch)) if f.height >= ch else f, ((cw - W) // 2, 0))
                blk.alpha_composite(cell, (30 + j * cw, 30 + k * ch))
                if j == 0: label(blk, fac, (8, 30 + k * ch + 60))
        blocks.append(blk)
    dy = Image.new('RGBA', (len(DYES) * 4 * 60 + 40, 2 * 92 + 30), (24, 22, 20, 255)); label(dy, 'the five dyes (key set b, as the game maps them), idle S W N E', (4, 2))
    for b_, body in enumerate(('m', 'f')):
        for d, hexc in enumerate(DYES):
            for k, fac in enumerate(FACINGS):
                f = figure(style, body, 'idle', fac, 0, dye=hexc).crop((18, 22, 78, 112))
                c = Image.new('RGBA', f.size, BG); c.alpha_composite(f); dy.alpha_composite(c, (20 + (d * 4 + k) * 60, 16 + b_ * 92))
    out = Image.new('RGBA', (max(b.width for b in blocks + [dy]), sum(b.height + 8 for b in blocks) + dy.height + 14 * len(drift_lines) + 16), (24, 22, 20, 255))
    y = 0
    for b in blocks: out.alpha_composite(b, (0, y)); y += b.height + 8
    out.alpha_composite(dy, (0, y)); y += dy.height + 6
    for t in drift_lines: label(out, t, (4, y)); y += 12
    return out

def main(styles, judge=None):
    setup()
    for st in styles:
        lines = []
        if os.environ.get('HAIR_SHEET_ONLY') and judge:   # (the judge sheet again, the layers and drift lines as they are)
            lines = open(os.path.join(judge, f'hair_{st}_check.txt')).read().strip().split('\n')
            style_sheet(st, lines).save(os.path.join(judge, f'hair_{st}.png')); print(st, 'sheet', flush=True); continue
        for body in ('m', 'f'):
            write(st, body)
            if judge:
                w, bad = drift(st, body)
                lines.append(f'{"PASS" if w == 0 else "FAIL"} hair-drift {st} {body}: {w} px' + (f' ({", ".join(bad[:4])})' if bad else ' (every frame of ' + ', '.join(DRIFT_CLIPS) + ', all facings, against its clip\'s first at its pitch and lag)'))
                w2, bad2 = fit(st, body)
                lines.append(f'{"PASS" if not bad2 else "FAIL"} hair-fit {st} {body}: at most {w2} px against the per-frame drawing (want {FIT_TOL} or less)' + (f' ({", ".join(bad2[:4])})' if bad2 else ''))
                eb = edge(st, body)
                lines.append(f'{"PASS" if not eb else "FAIL"} hair-in-frame {st} {body}: ' + (f'{len(eb)} frame(s) with hair on the frame\'s side ({", ".join(eb[:4])})' if eb else 'no frame cuts it at its sides'))
                wp, _ = drift(st, body, plant=('walk', 'S', 2, 1))   # (LESSONS P1 b1: prove the line can fail)
                lines.append(f'{"PASS" if wp > 0 else "FAIL"} hair-drift-can-fail {st} {body}: a planted 1 px shift on walk S2 measures {wp} px (want 1+)')
                if hairs2.VARIANT.get(st):   # (per-clip shapes, the b3 r2 ruling: one block per clip, the shape changing only where a clip starts)
                    wa, bada = drift(st, body, clips=tuple(pl2x.DRAWN))
                    lines.append(f'{"PASS" if wa == 0 else "FAIL"} hair-drift-per-clip {st} {body}: {wa} px over every frame of every clip ({", ".join(pl2x.DRAWN)}), '
                                 f'all facings, against its clip\'s first' + (f' ({", ".join(bada[:4])})' if bada else ''))
                    n, groups = clip_shape(st, body)
                    lines.append(f'{"PASS" if n > 0 else "FAIL"} hair-clip-shape {st} {body}: one shape per clip and facing ({groups}); the two shapes '
                                 f'differ by {n} px front on (want 1+: the key reaches the drawing)')
                nm, bm = meet(st, body)
                lines.append(f'{"PASS" if not bm else "FAIL"} tool-meets-hair {st} {body}: ' + (f'{len(bm)} of {nm} tool frames with a kiss ({", ".join(bm[:4])})' if bm else
                             f'{nm} tool frames ({", ".join(TOOL_CLIPS)}), all facings: where a tool meets a crown feature (hair {FEATURE + 1}+ px past the bald outline), a crossing, the one behind leaving a broad edge, or hidden; no kiss, no 1 px gap')
                             + (f'; {len(MEET_CLEARED[(st, body)])} near miss(es) under the chin let pass by BELOW_CHIN (one frame, {BELOW_CHIN} px or less, not held): '
                                + ', '.join(f'{c} {fac}{i} {L} px held {"yes" if hd else "no"}' for c, fac, i, L, hd in MEET_CLEARED[(st, body)]) if MEET_CLEARED.get((st, body)) else '')
                             + (f'; reported, not failed: a tool head peeking under {HEAD_ROWS} rows (or a third of itself) over the hair in a transitional frame: '
                                + ', '.join(f'{c} {fac}{i} {r} rows' for c, fac, i, r in MEET_NUBS[(st, body)]) if MEET_NUBS.get((st, body)) else '')
                             + (f'; stacking (STACK_W {STACK_W} px) and haft lines (a length under the head within {HAFT_TOL} px of a raised tool\'s column facing N) checked' if st in STACK_FROM else ''))
        if judge:
            ok, info = meet_selftest()
            lines.append(f'{"PASS" if ok else "FAIL"} tool-meets-hair-can-fail: drawn cases read {info} (want kiss, cross, behind, kiss)')
            ok, info = crossing_selftest()
            lines.append(f'{"PASS" if ok else "FAIL"} crossing-can-fail: drawn cases read {info} (want kiss, cross, ok, miss, sliver, ok, stack, ok, nub, ok, ok, nub, reported)')
            ok, info = haft_line_selftest()
            lines.append(f'{"PASS" if ok else "FAIL"} haft-line-can-fail: a tail under the head on a raised tool\'s column, 8 px off it, the tool held low: '
                         f'{info} (want stack, ok, ok)')
            ok, info = below_chin_selftest()
            lines.append(f'{"PASS" if ok else "FAIL"} below-chin-can-fail: a lock under the chin, a tool 1 px off it: {info} (want one frame pass, '
                         f'two frames running fail, a held pose fail, 0 px contact in one frame fail)')
        if judge:
            os.makedirs(judge, exist_ok=True)
            style_sheet(st, lines).save(os.path.join(judge, f'hair_{st}.png'))
            with open(os.path.join(judge, f'hair_{st}_check.txt'), 'w') as f: f.write('\n'.join(lines) + '\n')
        print(st, 'done', lines, flush=True)

def meet_selftest():
    """the tool-meets-hair reading on four drawn cases: a tool head over a crest as wide as it, resting on its tip (kiss); the crest
    narrowed so the tool shows either side (cross); the tool leaving a broad round edge (behind); a tool 1 px off a hair edge (kiss)"""
    def case(cx0, cx1, broad=False, gap=False):
        tool = np.zeros((H, W), bool); tool[10:30, 40:50] = True   # (behind, facing N: the hair in front)
        hair = np.zeros((H, W), bool)
        if broad: hair[26:40, 30:60] = True
        elif gap: hair[31:40, cx0:cx1] = True
        else: hair[24:40, cx0:cx1] = True
        front, back = hair, tool; hidden = back & front
        win = np.zeros((H, W), bool); win[4:46, 24:66] = True
        return meet_kind(front, back, hidden, win) if not gap else ('kiss' if not hidden.any() else meet_kind(front, back, hidden, win))
    got = [case(40, 50), case(43, 47), case(0, 0, broad=True), case(40, 50, gap=True)]
    return got == ['kiss', 'cross', 'behind', 'kiss'], ', '.join(got)

def iou_report(styles, judge):
    """the batch's silhouettes: the greyscale sheet and every pair's worst IoU against IOU_MAX"""
    setup(); t = iou_table(styles); lines = []
    worst = sorted(((max(v.values()), a, b, max(v, key=v.get)) for (a, b), v in t.items()), reverse=True)
    bad = [x for x in worst if x[0] > IOU_MAX]
    for fac, group, lim in IOU_TIGHT:   # (a tighter limit facing one way for a group that read alike there)
        for (a, b), v in t.items():
            if a in group and b in group:
                w = max(x for (bd, f), x in v.items() if f == fac)
                lines.append(f'{"PASS" if w <= lim else "FAIL"} hair-silhouettes-{fac} {a}-{b}: facing {fac} IoU at most {w:.2f} (want {lim} or less)')
    lines.append(f'{"PASS" if not bad else "FAIL"} hair-silhouettes: {len(worst)} pairs x 8 (both bodies, S W N E), the 1x hair silhouettes\' IoU at most '
                 f'{worst[0][0]:.2f} ({worst[0][1]}-{worst[0][2]}, {worst[0][3][0]} {worst[0][3][1]}; want {IOU_MAX} or less)' + (f'; over it: ' + ', '.join(f'{a}-{b} {w:.2f}' for w, a, b, _ in bad[:6]) if bad else ''))
    lines += [f'  {w:.2f} {a}-{b} ({k[0]} {k[1]})' for w, a, b, k in worst[:12]]
    os.makedirs(judge, exist_ok=True)
    sil_sheet(styles).save(os.path.join(judge, 'silhouettes.png'), optimize=True)
    with open(os.path.join(judge, 'silhouettes.txt'), 'w') as f: f.write('\n'.join(lines) + '\n')
    print('\n'.join(lines), flush=True)

if __name__ == '__main__':
    a = sys.argv[1]; styles = BATCHES[a] if a in BATCHES else a.split(',')
    if len(sys.argv) > 3 and sys.argv[2] == 'iou': iou_report(styles, sys.argv[3])
    else: main(styles, sys.argv[3] if len(sys.argv) > 3 and sys.argv[2] == 'judge' else None)
