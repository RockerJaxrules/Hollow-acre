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
def sprite(style, body, F0, lag=(0, 0)):
    """the style's sprite on F0's head (its facing and pitch), with the hair's follow-through lag drawn in (the hair a whole pixel
    off the head, so its edge and its shadow on the forehead are right): {rgba, z, kind, off}"""
    lag = (int(lag[0]), int(lag[1])); key = (style, body, F0.fac, F0.pitch, lag)
    if key in _SPR: return _SPR[key]
    F = S.build(body, F0.fac, F0.frame, 'base_' + body, None); F.lag = (lag[0], lag[1], 0)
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
    for (c, fac, i), F in fr.items():
        ref.setdefault((fac, F.pitch), F)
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
    ref = pitch_ref(body)[(F.fac, F.pitch)]; sp = sprite(style, body, ref, F.lag[:2])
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
        G = S.build(body, fac, (c, i), 'base_' + body, None)
        hp = hair_parts(G, style); full = rend(G, [p for p in G.parts if p.name not in S.TOOL_PARTS])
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
        n = int((own & clear & ~rim & inner & ((comp[..., :3] != full[..., :3]).any(-1) | (comp[..., 3] == 0))).sum())
        worst = max(worst, n)
        if n > FIT_TOL: bad.append(f'{c} {fac}{i}: {n} px')
    return worst, bad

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
    sp = sprite(style, body, pitch_ref(body)[(fac, F.pitch)], F.lag[:2])
    a = paste(sp, G, zmap(G), ends_of(style, sp, F, prev_of(body, c, fac, i)))
    if dye: a = dyed(a, dye)
    out = Image.fromarray(im, 'RGBA'); out.alpha_composite(Image.fromarray(a, 'RGBA'))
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
        if judge:
            os.makedirs(judge, exist_ok=True)
            style_sheet(st, lines).save(os.path.join(judge, f'hair_{st}.png'))
            with open(os.path.join(judge, f'hair_{st}_check.txt'), 'w') as f: f.write('\n'.join(lines) + '\n')
        print(st, 'done', lines, flush=True)

if __name__ == '__main__':
    a = sys.argv[1]; styles = BATCHES[a] if a in BATCHES else a.split(',')
    main(styles, sys.argv[3] if len(sys.argv) > 3 and sys.argv[2] == 'judge' else None)
