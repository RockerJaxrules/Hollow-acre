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
  python3 hair2v.py beards [judge DIR]                 -> the beards (hairs2.BEARDS: spr/hd/pl2_beard_<id>[_<group>]_<m|f>.png) and their checks
  python3 hair2v.py beards sheets DIR                  -> the beards' other judge sheets (the 1x strips, night, every held pose, silhouettes)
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
    RAMPS['s2_tie'] = pl2x.style_ramp('acc')   # (batch 5: the tied styles' tie, in the acc slot's key set (b): wardrobe378 maps it to `headacc`)
    if 's2_tie' not in MAT_ID: MAT_ID['s2_tie'] = len(MAT_NAME); MAT_NAME.append('s2_tie')
    CAP['s2_tie'] = 5

def hair_parts(F, style):
    """the style drawn on F (its own head), in the hair slot's colours"""
    n0 = len(F.parts); S.HAIRS[style](F)
    for p in F.parts[n0:]:
        if p.mat.startswith('s2_hair'): p.mat = HAIR_MAT
    return F.parts[n0:]

def is_beard(style): return style.startswith('beard_')   # (the beards: hairs2.BEARDS, the layers pl_beard_<id>)

def rend(F, parts, hair=True, beard=False):
    """beard: the face's marks never paint over it (the game stamps them on the base, under the layer: a moustache or beard that met
    the mouth would hide it, and the mouth check says so), and it casts no shadow (under a moustache it darkened the lip)"""
    st = [(t[1], t[2], t[3], t[4]) + tuple(t[5:6]) for t in F.stamps]
    ca = [(('hair',), 1 if not F.mir else -1, 2, ('head', 'ear'), 1)] if hair and not beard else []
    skip = tuple(S.stamp_skip(F)) + (('hair',) if beard else ())
    return np.array(S.bolden(X2.render(parts, st, ca, bold=True, stamp_skip=skip)))

def soft_alpha(parts, rgba):
    """a part's own opacity (hairs2's stubble: a soft shade over the skin, its colour the hair slot's key, so the dyes reach it; the
    game lays a see-through pixel over the base, wardrobe378's composer): rgba with the alpha of each such part's top pixels"""
    top = np.full((H, W), -1)
    for j in sorted(range(len(parts)), key=lambda j: parts[j].z): top[parts[j].mask] = j
    out = rgba.copy()
    for j, p in enumerate(parts):
        a = getattr(p, 'alpha', None)
        if a is not None: out[(top == j) & (out[..., 3] > 0), 3] = a
    return beard_keys(parts, out, top)

def beard_keys(parts, rgba, top=None):
    """a part drawn in another step of the hair key set than the render's (hairs2 stubble: the outline step, which the render's steps
    never reach inside a part): rgba with each such part's top pixels in that step's colour"""
    if top is None:
        top = np.full((H, W), -1)
        for j in sorted(range(len(parts)), key=lambda j: parts[j].z): top[parts[j].mask] = j
    out = rgba.copy()
    for j, p in enumerate(parts):
        st = getattr(p, 'step', None)
        if st is not None: out[(top == j) & (out[..., 3] > 0), :3] = X2.hx(RAMPS[HAIR_MAT][st])
    return out

def face_shift(F):
    """facing S the face's marks may move on the head (a head tipped down: ftilt; turned: fturn, the strike); a beard is a face
    feature, so it rides them: (dx, dy) on the screen"""
    return (int(getattr(F, 'fturn', 0) or 0), int(getattr(F, 'ftilt', 0) or 0)) if F.fac == 'S' else (0, 0)

def off(F, lag=True):
    sx = -1 if F.mir else 1; lx, ly = (int(F.lag[0]), int(F.lag[1])) if lag else (0, 0)
    return sx * (F.hox + lx), F.hy + ly

_SPR = {}
def sprite(style, body, F0, lag=(0, 0), clip='idle'):
    """the style's sprite on F0's head (its facing and pitch), with the hair's follow-through lag drawn in (the hair a whole pixel
    off the head, so its edge and its shadow on the forehead are right): {rgba, z, kind, off}. clip: the clip it is pasted on (F0
    may be another clip's frame with the same pitch); a style with per-clip shapes (hairs2.VARIANT) draws that clip's, and the
    key keeps one sprite per shape"""
    bd = is_beard(style)
    if bd: lag = (0, 0)   # (a beard is on the jaw: no follow-through)
    lag = (int(lag[0]), int(lag[1])); var = hairs2.variant(style, clip, F0.fac); key = (style, body, F0.fac, F0.pitch, lag, var)
    if key in _SPR: return _SPR[key]
    F = S.build(body, F0.fac, F0.frame, 'base_' + body, None); F.lag = (lag[0], lag[1], 0); F.hclip = clip
    if bd: F.ftilt = F.fturn = 0   # (drawn on the face as it sits on the head; paste moves it with each frame's face: face_shift)
    head = [p for p in F.parts if p.name in KIND]
    hp = hair_parts(F, style)
    A = rend(F, head, hair=False, beard=bd); B = rend(F, head + hp, beard=bd)
    z = np.full((H, W), -1e9, np.float32); kind = np.zeros((H, W), np.int8); own = np.zeros((H, W), bool)
    for p in sorted(head + hp, key=lambda q: q.z): z[p.mask] = p.z; kind[p.mask] = KIND.get(p.name, 0); own = np.where(p.mask, p.name == 'hair', own)
    diff = ((A != B).any(-1) | own) & (B[..., 3] > 0)   # (and every pixel the hair is on top in: its edge where it meets the head's
    # outline in the same colour would be left to the bald frame, whose outline is not always there)
    if bd: B = soft_alpha(head + hp, B); diff &= kind == 0   # (a beard casts nothing: its own pixels and its bold outline, never a head
    # pixel the render's clean-up stepped differently beside it, which pasted as stray skin)
    out = dict(rgba=np.where(diff[..., None], B, 0).astype(np.uint8), z=np.where(diff, z, -1e9), kind=np.where(diff, kind, -1), off=off(F, lag=False),
               beard=bd, inside=bd and any(getattr(p, 'inside', False) for p in hp))
    _SPR[key] = out
    return out

def zmap(F):
    """the frame's top part's depth and kind per pixel, the tool and any hair left out"""
    z = np.full((H, W), -1e9, np.float32); kind = np.zeros((H, W), np.int8)
    for p in sorted(F.parts, key=lambda q: q.z):
        if p.name in S.TOOL_PARTS or p.name == 'hair': continue
        z[p.mask] = p.z; kind[p.mask] = KIND.get(p.name, 0)
    return z, kind

PASTE_CLEAN = 'near'   # (Dec 12, the coordinator's order after the clothes artist's finding in acc2.py) where a frame cuts a sprite (a hand
# at the face), the clean-up below recolours or drops the lone pixels the cut leaves. Until now it walked EVERY pixel of the sprite once any
# pixel was cut ('whole'), so the glints and the diagonal edges' single steps 3-19 px from the hand changed on that frame alone: a one-frame
# flicker. 'near' cleans only the pixels beside the cut (8-neighbours of a dropped pixel), where a hand can leave a sliver; 'whole' is kept
# for the can-fail (`paste_cleanup_selftest`)
CLEAN_CANFAIL = ('buzz', 'f', ('axe', 'S', 5))   # the can-fail: there the old clean-up recoloured 2 lone px 4 px from the hand (measured Dec 12)
PASTE_CUT = [None]   # the last paste's cut (the pixels a part in front dropped), for `cleanup_reach`
def paste(sp, F, zk=None, ends=None, cut=True, inside=True, clean=None):
    """the sprite on frame F: moved by the head's offset and the follow-through, cut where the frame has a part in front.
    ends: (row, ex, ey): the sprite's rows from `row` down (the long ends) moved ex, ey more, as one block, the row they leave
    stretched so no gap opens (hair2x.swing)"""
    fz, fk = zk if zk is not None else zmap(F)
    PASTE_CUT[0] = None
    (x, y), (x0, y0) = off(F, lag=False), sp['off']; dx, dy = int(x - x0), int(y - y0)
    if sp.get('beard'): fx, fy = face_shift(F); dx += fx; dy += fy   # (a beard rides the face's marks)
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
    keep = np.where(sk == 0, sz > fz[y2, x2], fk[y2, x2] == sk) if cut else np.ones(len(ys), bool)
    if inside and sp.get('inside'):   # (the stubble: a shade on the skin, never on the head's outline, wherever the face's marks move it)
        from scipy import ndimage as ndi
        hd = (fk == 1) | (fz > 50.0)   # (the head and whatever lies in front of it, a hand or the ear: no ring of skin beside a hand)
        keep &= ndi.binary_erosion(hd, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool))[y2, x2] | (sp['rgba'][ys, xs, 3] == 255)
    out[y2[keep], x2[keep]] = sp['rgba'][ys[keep], xs[keep]]
    tm = getattr(F, 'toolm', None) if sp.get('beard') else None
    if sp.get('beard') and tm is None and F.parts: tm = toolm_of(F)
    if cut and tm is not None and ((~keep).any() or tm.any()):   # (a beard cut by a hand, and by the tool over it, to a piece of SLIVER px or less:
        # that piece reads as a speck on the face, not as the beard, so the hand or the tool hides it too)
        from scipy import ndimage as ndi
        vis = (out[..., 3] > 0) & ~tm; lab, k = ndi.label(vis, structure=np.ones((3, 3), bool))
        if k:
            sz = ndi.sum(vis, lab, range(1, k + 1)); cutm = np.zeros((H, W), bool); cutm[y2[~keep], x2[~keep]] = True
            near = ndi.binary_dilation(cutm | tm, structure=np.ones((3, 3), bool))
            for j in np.nonzero(sz <= SLIVER)[0] + 1:
                comp = lab == j
                if (comp & near).any(): out[comp] = 0
    if (~keep).any():   # where the frame cut it, no hair pixel is left alone (it would flicker against the hand)
        hair = np.zeros((H, W), bool); hair[y2[keep & (sk == 0)], x2[keep & (sk == 0)]] = True
        cutm = np.zeros((H, W), bool); cutm[y2[~keep], x2[~keep]] = True; PASTE_CUT[0] = cutm
        mode = clean or PASTE_CLEAN
        if mode == 'none': return out   # (the check's reference: the paste with no clean-up)
        if mode != 'whole':   # only beside the cut (PASTE_CLEAN)
            from scipy import ndimage as ndi
            hair &= ndi.binary_dilation(cutm, structure=np.ones((3, 3), bool)) & ~cutm
        key = out[..., 0].astype(int) << 16 | out[..., 1].astype(int) << 8 | out[..., 2]
        for yy, xx in zip(*np.nonzero(hair)):
            nb = [(yy + j, xx + i) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i or j) and 0 <= yy + j < H and 0 <= xx + i < W and out[yy + j, xx + i, 3]]
            if any(key[q] == key[yy, xx] for q in nb): continue
            hn = [key[q] for q in nb if hair[q]]
            if len(hn) >= 2: k = max(set(hn), key=hn.count); out[yy, xx, :3] = ((k >> 16) & 255, (k >> 8) & 255, k & 255)
            else: out[yy, xx] = 0
    return out

def cleanup_reach(style, body, clean=None, only=None):
    """(the paste's clean-up, Dec 12) every pixel the clean-up changes lies beside the cut: on each frame where a part in front drops some
    of the sprite, the layer against the same paste with no clean-up ('none'), the changed pixels' chessboard distance to the dropped ones
    1 at most. clean: the mode under test ('whole' is the can-fail); only: a list of frames. -> (frames with a cut, [faults])"""
    from scipy import ndimage as ndi
    fr = frames(body); bad = []; n = 0
    for k in (only or sorted(fr)):
        c, fac, i = k; F = fr[k]; prev = prev_of(body, c, fac, i)
        ref = pitch_ref(body)[(F.fac, F.pitch)]; sp = sprite(style, body, ref, F.lag[:2], c); ends = ends_of(style, sp, F, prev)
        a = paste(sp, F, F.zk, ends, clean=clean); cutm = PASTE_CUT[0]
        if cutm is None or not cutm.any(): continue
        a0 = paste(sp, F, F.zk, ends, clean='none'); n += 1
        d = (a != a0).any(-1)
        if not d.any(): continue
        dist = ndi.distance_transform_cdt(~cutm, metric='chessboard')
        far = d & (dist > 1)
        if far.any(): bad.append(f'{c} {fac}{i}: {int(far.sum())} px changed {int(dist[far].max())} px from the cut')
    return n, bad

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
                F = S.build(body, fac, (c, i), 'base_' + body, None); F.zk = zmap(F); F.mouth = mouth_of(F); F.toolm = toolm_of(F)
                F.parts = []; F.stamps = []; F.casts = []; F.smear = None; F.headmask = None; F.afront = None   # (only the head's
                # offsets, pitch and lag and the depth map are kept: a frame's parts with their normals ran to gigabytes)
                out[(c, fac, i)] = F
    _FR[body] = out
    return out

def toolm_of(F, im=None):
    """the frame's tool as the game draws it over the layers (its front part facing S, W and E; none facing N, where it is behind
    the player): a beard's piece cut off by it and a hand reads as a speck, and paste drops it"""
    if F.fac == 'N' or not any(p.name in S.TOOL_PARTS for p in F.parts): return np.zeros((H, W), bool)
    if im is None: im = np.array(S.draw(F.body, F.fac, F.frame, F.oname, None, F))
    tp = pl2x.tool_pixels(F, im); return tp & ~tool_back_part(F, tp)

def mouth_of(F):
    """the frame's mouth as the base draws it (the face's stamp with the lips' tokens, where the head shows): a beard leaves it clear"""
    m = np.zeros((H, W), bool)
    for st in F.stamps:
        x, y, rows, mir = st[1], st[2], st[3], st[4]
        if not any(ch in ('r', 'R') for row in rows for ch in row): continue
        for r, row in enumerate(rows):
            row = row[::-1] if mir else row
            for k, ch in enumerate(row):
                if ch not in ' .' and 0 <= y + r < H and 0 <= x + k < W: m[y + r, x + k] = True
    return m & (F.zk[1] == 1)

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
def sheet_name(style, g, body):
    """the layer's sheet: pl2_hair_<style>[_<group>]_<m|f>, a beard's pl2_beard_<id>[_<group>]_<m|f> (the layer pl_beard_<id>)"""
    return (f'pl2_beard_{style[6:]}' if is_beard(style) else f'pl2_hair_{style}') + ('' if g == 'move' else '_' + g) + f'_{body}.png'
def write(style, body):
    os.makedirs(OUT, exist_ok=True)
    for g, im in sheets(style, body).items():
        im.save(os.path.join(OUT, sheet_name(style, g, body)), optimize=True)

def night(a):
    """the night plate, moonlight only (the game's night362.js as sheets2x.night has it), per pixel: colour mostly gone, shifted blue"""
    a = a.astype(float); l = 0.3 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2]; out = a.copy()
    for k, (f, o) in enumerate(((0.34, 6), (0.40, 8), (0.56, 14))): out[..., k] = np.minimum(255, (l * 0.75 + a[..., k] * 0.25) * f + o)
    return out.astype(np.uint8)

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
        bd = is_beard(style)
        a = layer(style, body, F) if not bd else paste(sprite(style, body, pitch_ref(body)[(F.fac, F.pitch)], (0, 0), c), F, F.zk, cut=False, inside=False)
        # (a beard: its whole drawing as pasted, before the frame's parts cut it and its head's outline clips the stubble where a
        # tipped face moves it there, every px and its opacity: a see-through shade of one colour, eroded to its inside as the
        # hair's is, kept no edge to measure)
        if plant and plant[:3] == (c, fac, i): a = np.roll(a, plant[3], 1)
        o = off(F, lag=False)
        key = (c, fac, F.pitch) + ((0, 0) if bd else (int(F.lag[0]), int(F.lag[1])))   # (a beard has no follow-through; it rides the face)
        if bd: o = (o[0] + face_shift(F)[0], o[1] + face_shift(F)[1])
        if key not in first: first[key] = (a, o); continue
        a0, o0 = first[key]; dx, dy = int(o[0] - o0[0]), int(o[1] - o0[1])
        b = np.roll(np.roll(a0, dy, 0), dx, 1); both = (a[..., 3] > 0) & (b[..., 3] > 0)
        from scipy import ndimage as ndi   # (over the interior: where a part in front cuts the layer, the lone-pixel clean-up
        if bd: both = (a[..., 3] > 0) | (b[..., 3] > 0)   # (uncut: every px either shows)
        else: both &= ndi.binary_erosion(both, structure=np.ones((3, 3), bool))   # recolours an edge pixel, and that is the cut, not drift)
        n = int((both & (a != b).any(-1)).sum())   # (the alpha too: a see-through beard's one colour shifted reads only in its opacity)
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
        hp = hair_parts(G, style); bd = is_beard(style); full = rend(G, [p for p in G.parts if p.name not in S.TOOL_PARTS], beard=bd)
        if bd: full = beard_keys([p for p in G.parts if p.name not in S.TOOL_PARTS], full)
        st0 = G.stamps; G.stamps = []; bare = rend(G, [p for p in G.parts if p.name not in S.TOOL_PARTS], beard=bd); G.stamps = st0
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

def mouth_clear(style, body, plant=None):
    """every frame of every clip facing S, W and E: the mouth's px the layer covers (the face's marks are on the base, under the
    layer: a moustache or a beard over the mouth hides it). plant: (clip, facing, i, dy) moves that frame's layer, to prove the line
    can fail. -> (worst px, [frames])"""
    fr = frames(body); bad = []; worst = 0
    for (c, fac, i), F in fr.items():
        if fac == 'N' or not F.mouth.any(): continue
        a = layer(style, body, F, prev_of(body, c, fac, i))
        if plant and plant[:3] == (c, fac, i): a = np.roll(a, plant[3], 0)
        n = int((F.mouth & (a[..., 3] > 0)).sum())
        if n: bad.append(f'{c} {fac}{i}: {n} px'); worst = max(worst, n)
    return worst, bad

def empty_cells(style, body):
    """the frames facing S, W or E where the layer has nothing (hd_index fails a layer's empty frame, but facing N for a beard)"""
    return [f'{c} {fac}{i}' for (c, fac, i), F in frames(body).items() if fac != 'N' and not layer(style, body, F, prev_of(body, c, fac, i))[:FH, :, 3].any()]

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
                tp = pl2x.tool_pixels(G, im); hd = np.zeros((H, W), bool); th = np.zeros((H, W), bool); arms = np.zeros((H, W), bool)
                for p in G.parts:
                    if p.name in KIND: hd |= p.mask
                    if p.name.startswith(('arm', 'hand')): arms |= p.mask
                    if p.name in S.TOOL_PARTS and p.name not in ('haft', 'grip'): th |= p.mask   # (the tool's head: the axe's, pick's and hoe's
                    # head, the can, a weapon's blade or club)
                bk = tool_back_part(G, tp)   # (facing S, W, E: the tool's pixels in its back part, behind the hair)
                out[(c, fac, i)] = dict(tool=tp & ~bk, tool_back=bk, player=(im[..., 3] > 0) & ~tp, head=hd, thead=th & tp & ~bk,
                                        arms=arms & (im[..., 3] > 0) & ~tp)
    _TF[body] = out
    return out

def hair_mask(sp, F, ends=None, cut=True):
    """the pixels of a pasted layer that are hair (not the forehead's shadow on the skin)"""
    q = dict(sp); rgba = sp['rgba'].copy(); rgba[sp['kind'] != 0] = 0; q['rgba'] = rgba
    return paste(q, F, F.zk, ends, cut=cut)[..., 3] > 0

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
def parallel(comp, tool, hair=None, run=False):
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
            if run and not (wh[0] > 0 and math.sqrt(wh[1] / wh[0]) >= 2.0):
                return False   # (a beard: a round mass the haft crosses, showing on both sides, is no lock it lies along)
    if run and hair is not None:   # (a beard lies along a tool only where it is a strip there: across the tool's line, through the overlap,
        # the beard runs no further than the tool's own width and RUN_PAD px more; a broad shade or mass the tool lies over is no strip)
        nx, ny = -vt[1], vt[0]
        def across(m, y, x):
            n = 0
            for sgn in (1, -1):
                for k in range(1 if sgn > 0 else 1, 12):
                    yy, xx = int(round(y + sgn * k * ny)), int(round(x + sgn * k * nx))
                    if not (0 <= yy < H and 0 <= xx < W) or not m[yy, xx]: break
                    n += 1
            return n + 1
        th = np.median([across(hair, y, x) for y, x in zip(ys, xs)]); tw = np.median([across(tool, y, x) for y, x in zip(ys, xs)])
        if th > tw + RUN_PAD: return False
    return True
RUN_PAD = 3

MEET_DBG = None   # (a list: meet_frame adds each place it judged, (mask, kind), for the debug views)
SLIVER = 3   # px: a piece of a tool this small, cut off by the hair, reads as a speck on it: hide it or show 6+ px of it
HEAD_ROWS = 6
def meet_frame(fac, tool, player, head, hm, detail=False, thead=None, beard=False):
    """one frame's meetings of the tool and the hair's crown features (hair FEATURE+ px past the bald outline), as the game stacks
    them: [(px, kind)]. An overlap is judged as a whole: a crossing (the part behind showing on two opposite sides of the part in
    front), the part behind leaving the front's broad edge, or wholly hidden; else a kiss. Apart from overlaps, 1 px of
    anything between the two, or the two touching edge to edge, is a near miss"""
    from scipy import ndimage as ndi
    K8 = np.ones((3, 3), bool)
    ext = tall = hm & ~ndi.binary_dilation(head, structure=K8, iterations=FEATURE) if not beard else hm   # (a beard: all of it lies on the
    # face or under it, and a tool meets it there: every px of it counts)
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
        if not (fac == 'N' and kind == 'hidden' and not beard) and parallel(comp, tool, tall, run=beard): kind = 'kiss'   # (lying along each
        # other, hidden or not: the crest read as the axe's handle, a club laid over a lock hides it along its length; b2 r2 critic, the lob's
        # club wind-up. The polish: facing N a tool wholly hidden behind the hair there, nothing of it showing beside the overlap, lies along
        # nothing the eye sees: the hoe's blade seen edge on behind the mohawk's fan. The crest's case keeps failing: the axe's head shows
        # above the haft hidden along it)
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
    # (the polish) a head wholly hidden behind the knot (no column: nothing of it shows); facing N a bar wholly hidden behind a dome's top
    # lies along nothing the eye sees (hidden), the same bar poking 6 px out of the dome's side lies along its top (kiss)
    got += [stack_with(12, 20, 46, 50)]
    def bar_behind(x1):
        tl = np.zeros((H, W), bool); tl[22:24, 36:x1] = True
        g = meet_frame('N', tl, np.zeros((H, W), bool), hd2, dome, detail=True); return sorted(set(x[1] for x in g if x[1] != 'sliver'))
    got += [bar_behind(60), bar_behind(74)]
    want = [['kiss'], ['cross'], [], ['miss'], None, [], 'stack', 'ok', 'nub', 'ok', 'ok', 'nub', 'reported', 'ok', [], ['kiss']]
    ok = all(g == w for g, w in zip(got, want) if w is not None) and 'sliver' in got[4]
    return ok, 'haft along it ' + ('/'.join(got[0]) or 'ok') + ', rod across it ' + ('/'.join(got[1]) or 'none') + \
        ', stair 3 px from a crossing ' + ('/'.join(got[2]) or 'ok') + ', 14 px from it ' + ('/'.join(got[3]) or 'ok') + \
        ', a tool tip 3 px over a dome ' + ('/'.join(got[4]) or 'ok') + ', 24 px over it ' + ('/'.join(got[5]) or 'ok') + \
        f', a head on a knot\'s top {got[6]}, across it {got[7]}, an axe head 4 of 20 rows over a dome {got[8]}, 7 rows {got[9]}, hidden {got[10]}, the 4-row nub held {got[11]}, transitional {got[12]}' + \
        f', a head wholly hidden in the knot {got[13]}, a bar wholly hidden along a dome\'s top facing N ' + ('/'.join(got[14]) or 'ok') + ', the bar poking out of its side ' + ('/'.join(got[15]) or 'ok')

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
STACK_FROM = set(sum((v for k, v in hairs2.BATCHES.items() if k != 'b1'), []))   # (the rule holds from batch 2 on; the locked batch-1 styles are reported, not changed)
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
        if not (hv & ndi.binary_dilation(comp, structure=K8, iterations=2)).any(): continue   # (the polish: a head wholly hidden behind the
        # feature makes no column with it; the mohawk's fan hides the axe's head at N1)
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
        bd = is_beard(style)
        BEARD_CHIN[0] = np.nonzero(t['head'].any(1))[0].max() if t['head'].any() else H
        if bd and fac != 'N': got = beard_meet(t['tool'], hm, hair_mask(sp, F, cut=False), t['arms'])
        else: got = meet_frame(fac, t['tool'], t['player'], t['head'], hm, detail=True, thead=t['thead'] if fac == 'N' else None, beard=bd)
        if t['tool_back'].any():   # (the tool's back part facing S, W, E: behind the hair, judged as facing N judges a tool)
            got += meet_frame('N', t['tool_back'], t['player'], t['head'], hm, detail=True, beard=bd)
        if bd: got += [(px, 'speck', b, False, 0) for px, b in specks_of(fac, t, hm)]
        if not bd and (stack if stack is not None else style in STACK_FROM):
            got += [(px, 'stack', None, False, 0) for px in stacks(fac, t['thead'], hm, t['head'])]
            got += [(px, 'haftline', None, False, 0) for px in haft_line(fac, t['thead'], t['tool'], hm, t['head'])]
        det[(c, fac, i)] = got
    det, MEET_CLEARED[(style, body)] = below_chin(det)
    det, MEET_NUBS[(style, body)] = held_nubs(det)
    soft = is_beard(style) and soft_layer(sprite(style, body, ref[('S', 0.0)], (0, 0), 'idle'))
    det, MEET_SOFT[(style, body)] = soft_contacts(det, soft)
    bad = [f'{c} {fac}{i}: ' + ', '.join(f'{k} {px} px' for px, k, *_ in got) for (c, fac, i), got in det.items() if got]
    return n, bad
MEET_CLEARED = {}
MEET_SOFT = {}   # (style, body) -> [(clip, facing, frame, kind, px)]: a see-through shade's contact with a tool in a transitional frame, reported

def soft_layer(sp):
    """a see-through shade layer: every px of it see-through, no outline (the stubble)"""
    a = sp['rgba'][..., 3]; return bool((a > 0).any() and (a[a > 0] < 255).all())

def soft_contacts(det, soft, held_fn=held):
    """the coordinator's exception (P1f beards r2): for a see-through shade layer only, a tool's contact with it (a kiss or a near
    miss) in a TRANSITIONAL frame is reported, not failed (a shade with no outline touched for one short frame does not read as a
    tool kissing an outlined lock); in a held frame (the wind-up, the hit, 140 ms or more) it fails as ever. Specks still fail.
    -> (det without those, [(clip, facing, frame, kind, px)])"""
    if not soft: return det, []
    rep = [(c, fac, i, g[1], g[0]) for (c, fac, i), got in det.items() if not held_fn(c, i) for g in got if g[1] in ('kiss', 'miss')]
    return {k: [g for g in got if g[1] not in ('kiss', 'miss') or held_fn(k[0], k[2])] for k, got in det.items()}, rep

def soft_contact_selftest():
    """the exception on drawn cases: a see-through shade kissed by a tool in the axe's lead (frame 3, transitional: reported) and in
    its held wind-up (frame 2: fails); an opaque beard kissed in the lead (fails); a shade's speck in the lead (fails)"""
    k = [(2, 'kiss', (0, 0, 1, 1), False, 0)]; sp = [(2, 'speck', (0, 0, 1, 1), False, 0)]
    d1, r1 = soft_contacts({('axe', 'S', 3): k, ('axe', 'S', 2): k}, True)
    d2, _ = soft_contacts({('axe', 'S', 3): k}, False)
    d3, _ = soft_contacts({('axe', 'S', 3): sp}, True)
    got = ['reported' if not d1[('axe', 'S', 3)] and r1 else 'fail', 'fail' if d1[('axe', 'S', 2)] else 'pass',
           'fail' if d2[('axe', 'S', 3)] else 'pass', 'fail' if d3[('axe', 'S', 3)] else 'pass']
    a = np.zeros((4, 4, 4), np.uint8); a[1:3, 1:3, 3] = 104; b = a.copy(); b[1, 1, 3] = 255
    got += ['soft' if soft_layer({'rgba': a}) else 'opaque', 'soft' if soft_layer({'rgba': b}) else 'opaque']
    return got == ['reported', 'fail', 'fail', 'fail', 'soft', 'opaque'], ', '.join(got)

def beard_meet(tool, B, B0, cover):
    """a tool's front part (facing S, W, E) over a beard: B the beard as it shows, B0 the same carrying on under the hands (the fists at
    the chin cut the layer, and the beard is still there). Where they overlap: a crossing (the beard showing on two opposite sides of
    the tool), the beard leaving the tool's broad edge, or wholly hidden; never lying along each other (a haft along a narrow beard)
    and never resting on its edge; where they don't, 2+ px between them, the hands that hold the tool no gap (they lie on the beard).
    -> [(px, kind, box, below the chin, length)] as meet_frame's"""
    from scipy import ndimage as ndi
    K8 = np.ones((3, 3), bool); c4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
    n1 = lambda m: ndi.binary_dilation(m, structure=K8); near = lambda m, k=2: ndi.binary_dilation(m, structure=K8, iterations=k)
    out = []
    if not tool.any() or not B0.any(): return out
    O = tool & B0; lab, k = ndi.label(O, structure=K8); okov = np.zeros((H, W), bool)
    for j in range(1, k + 1):
        comp = lab == j
        if comp.sum() < 2: continue
        kind = meet_kind(tool, B0, comp, np.ones((H, W), bool))
        if (n1(comp) & B & ~tool).sum() < 2: kind = 'hidden'   # (nothing of the beard that shows meets it: under the tool and the hands)
        if parallel(comp, tool, B0, run=True): kind = 'kiss'
        if MEET_DBG is not None: MEET_DBG.append((comp, kind))
        if kind != 'kiss': okov |= comp
        else: out.append((int(comp.sum()), 'kiss', _box(comp), False, 0))
    hid = near(O, 2) | near(okov, 4); vis = B & ~tool
    touch = vis & ndi.binary_dilation(tool, structure=c4) & ~hid
    gap = ~tool & ~B0 & ~cover
    miss = gap & n1(vis) & n1(tool) & ~hid & ~n1(touch)
    lab, k = ndi.label(n1(touch), structure=K8)
    for j in range(1, k + 1):
        comp = (lab == j) & touch
        if comp.sum() >= 2:
            out.append((int(comp.sum()), 'kiss', _box(comp), False, 0))
            if MEET_DBG is not None: MEET_DBG.append((comp, 'kiss'))
    lab, k = ndi.label(n1(miss), structure=K8); chin = BEARD_CHIN[0]
    for j in range(1, k + 1):
        comp = (lab == j) & miss
        if comp.sum() >= 2:
            b = _box(comp); c4n = lambda m: ndi.binary_dilation(m, structure=c4)
            out.append((int(comp.sum()), 'miss', b, b[0] >= chin, int((comp & c4n(vis) & c4n(tool)).sum())))
            if MEET_DBG is not None: MEET_DBG.append((comp, 'miss'))
    return out
BEARD_CHIN = [H]   # (the bald head's lowest row in the frame being checked: meet sets it, for BELOW_CHIN)

def specks_of(fac, t, hm):
    """a beard cut by the tool or a hand to a piece of SLIVER px or less (beside a fist, between a haft and a hand): it reads as a
    speck on the face, not as the beard. -> [(px, box)]"""
    from scipy import ndimage as ndi
    K8 = np.ones((3, 3), bool)
    vis = hm & ~t['tool'] if fac != 'N' else hm & ~t['tool_back']
    cut = t['tool'] | t['tool_back'] | (t['player'] & ~t['head'] & ~hm)
    lab, k = ndi.label(vis, structure=K8); out = []
    for j in range(1, k + 1):
        comp = lab == j
        if comp.sum() <= SLIVER and (ndi.binary_dilation(comp, structure=K8) & cut).any(): out.append((int(comp.sum()), _box(comp)))
    return out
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
                    out[(a, b_)][(bd, f)] = float((p & q).sum() / u) if u else 0.0   # (both empty: a beard from behind, nothing to tell apart)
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
    """the layer in another hair colour, as the game maps the slot's keys (key set (b): step for step to the dye's v2 ramp; the first
    v2 hair ramp's keys too, which the sheets drawn before batch 5 are in: hd_index.keys2). hexc None: the default colour; 'v1': the
    default in the first v2 hair ramp (what the game showed before batch 5's ramp)"""
    to = (HI.ramp2_v1(pl2x.SLOT['hair'], 'hair') if hexc == 'v1' else   # ('v1': today's colours, the first v2 hair ramp: the old-and-new sheets' legacy row)
          HI.ramp2(tuple(int(hexc[i:i + 2], 16) for i in (1, 3, 5)) if hexc else pl2x.SLOT['hair'], 'hair'))
    out = a.copy()
    for f, i in HI.keys2(pl2x.SLOT['hair'], 'hair')[6:]:
        m = (a[..., 0] == f[0]) & (a[..., 1] == f[1]) & (a[..., 2] == f[2]) & (a[..., 3] > 0); out[m, :3] = to[i]
    return out

TIE_DEF = '#2a1c16'   # (the tied styles' tie: WARDROBE_ART gives them this headacc default (`def`), a dark brown against the red plaid;
# b5 r1 critic: the acc slot's own red merged with the plaid, the pink barely showed and vanished on plum)
def tie_def(a):
    """the judge sheets' tie in its item default (the game sets it when the style is chosen): the s2_tie keys to the v2 ramp of TIE_DEF"""
    if 's2_tie' not in RAMPS: return a
    to = HI.ramp2(tuple(int(TIE_DEF[i:i + 2], 16) for i in (1, 3, 5)), 'cloth'); out = a.copy()
    for f, t in zip([X2.hx(q) for q in RAMPS['s2_tie']], to):
        m = (a[..., 0] == f[0]) & (a[..., 1] == f[1]) & (a[..., 2] == f[2]) & (a[..., 3] > 0); out[m, :3] = t
    return out

LOOK = {'m': 'tee_m', 'f': 'plaid_f'}
PICKS = [('idle', 0, 'idle'), ('walk', 2, 'walk'), ('run', 1, 'run'), ('axe', 2, 'axe wind-up'), ('axe', 5, 'axe hit'), ('sit', 0, 'sit')]
def figure(style, body, c, fac, i, outfit=None, dye=None):
    """a frame with the style on: the look drawn bald, the hair layer over it (cut against that frame). style: one, or a list of
    layers stacked as the game stacks them (a beard, then the hair over it: wardrobe378 WD_Z); 'bald' or None draws none"""
    fr = frames(body); F = fr[(c, fac, i)]
    G = S.build(body, fac, (c, i), outfit or LOOK[body], None)
    im = np.array(S.draw(body, fac, (c, i), outfit or LOOK[body], None, G))
    out = Image.fromarray(im, 'RGBA'); zk = zmap(G); G.toolm = toolm_of(G, im)
    for st in sorted([s for s in ([style] if isinstance(style, str) else style) if s and s != 'bald'], key=lambda s: not is_beard(s)):
        sp = sprite(st, body, pitch_ref(body)[(fac, F.pitch)], F.lag[:2], c)
        a = paste(sp, G, zk, ends_of(st, sp, F, prev_of(body, c, fac, i)))
        if dye: a = dyed(a, dye)
        a = tie_def(a)
        out.alpha_composite(Image.fromarray(a, 'RGBA'))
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

# ---------------------------------------------------------------- the beards' judge sheets (PIPELINE 10.6b: each beard on a short style
# and bald, since a beard meets the hair's sideburns at the temples; both bodies, S W N E)
BEARD_HAIR = 'short'   # (the default look's style)
BEARD_PICKS = [('idle', 0, 'idle'), ('walk', 2, 'walk'), ('axe', 2, 'axe wind-up'), ('axe', 5, 'axe hit'), ('sit', 0, 'sit')]
BEARD_BOX = (16, 6, 80, 92)
HELD_POSES = [('rod', 3, 'rod power'), ('rod', 5, 'rod cast'), ('rod', 6, 'rod wait'), ('hoe', 2, 'hoe wind-up'), ('hoe', 5, 'hoe hit'),
              ('can', 2, 'can pour'), ('axe', 2, 'axe wind-up'), ('axe', 5, 'axe hit'), ('pick', 2, 'pick wind-up'), ('pick', 5, 'pick hit'),
              ('strike', 1, 'club wind-up'), ('strike', 4, 'club hit')]
INK = (24, 22, 20, 255); BG = (78, 74, 52, 255)
def bcell(layers, body, c, fac, i, box=BEARD_BOX, dye=None, moon=False):
    if c == 'strike': S.WEAPON[0] = 'club'
    f = figure(layers, body, c, fac, i, dye=dye)
    if c == 'sit' and hasattr(pl2x, 'seated'): f = pl2x.seated(frames(body)[(c, fac, i)], f)
    o = Image.new('RGBA', f.size, BG); o.alpha_composite(f)
    if moon: o = Image.fromarray(night(np.array(o)), 'RGBA')
    return o.crop(box)

def strip(cells, every=4, gap=6, lw=0, lab=None):
    w = sum(q.width for q in cells) + gap * ((len(cells) - 1) // every) + lw; o = Image.new('RGBA', (w, max(q.height for q in cells)), INK); x = lw
    for k, q in enumerate(cells):
        if k and k % every == 0: x += gap
        o.alpha_composite(q, (x, 0)); x += q.width
    if lab: label(o, lab, (2, 4))
    return o

def stack(rows, heads=(), top=14, gap=2):
    o = Image.new('RGBA', (max(r.width for r in rows), top + sum(r.height + gap for r in rows)), INK); y = top
    for x, t in heads: label(o, t, (x, 1))
    for r in rows: o.alpha_composite(r, (0, y)); y += r.height + gap
    return o

def beard_sheet(style, lines):
    """rows S W N E; per body the picked frames with the short style, then bald; then the five dyes (the beard slot follows the hair's
    colour by default: both dyed); the check lines under it"""
    w = BEARD_BOX[2] - BEARD_BOX[0]; rows = []
    for fac in FACINGS:
        cs = [bcell([style, h], b, c, fac, i) for b in 'mf' for h in (BEARD_HAIR, 'bald') for c, i, _ in BEARD_PICKS]
        rows.append(strip(cs, every=5, gap=6, lw=22, lab=fac))
    heads = [(22 + k * (5 * w + 6), f'{"male" if k < 2 else "female"}, {BEARD_HAIR if k % 2 == 0 else "bald"}: ' + ', '.join(n for *_, n in BEARD_PICKS)) for k in range(4)]
    top = stack(rows, heads=[(2, style)] + [(x, '\n' + t) for x, t in heads], top=28)
    dc = [bcell([style, BEARD_HAIR], b, 'idle', f, 0, (18, 30, 78, 96), dye=d) for d in DYES for b, f in (('m', 'S'), ('m', 'W'), ('f', 'S'))]
    dy = stack([strip(dc, every=3, gap=6, lw=22)], heads=[(22 + k * (3 * 60 + 6), n + ' (m S, m W, f S)') for k, n in enumerate(['black', 'blonde', 'ginger', 'grey', 'plum'])])
    out = Image.new('RGBA', (max(top.width, dy.width), top.height + dy.height + 12 * len(lines) + 12), INK)
    out.alpha_composite(top, (0, 0)); out.alpha_composite(dy, (0, top.height + 4)); y = top.height + dy.height + 8
    for t in lines: label(out, t[:230], (4, y)); y += 12
    return out

def beard_judge(beards, judge):
    """the folder's other sheets: the four at the game's 1x, the night plate, every held pose per beard, the silhouettes"""
    os.makedirs(judge, exist_ok=True); bx = (14, 24, 82, 100)
    for hair in (BEARD_HAIR, 'bald'):   # (at the game's 1x: the 2x art halved, shown at 2x)
        rows = [strip([bcell([b_, hair] if b_ else [hair], bd, 'idle', f, 0, bx) for bd in 'mf' for f in FACINGS], lw=70, lab=(b_ or 'none')[6:] or 'none')
                for b_ in [None] + list(beards)]
        im = stack(rows, heads=[(70, f'idle S W N E, male | female, with {hair}')])
        one = im.resize((im.width // 2, im.height // 2), Image.LANCZOS); one = one.resize((one.width * 2, one.height * 2), Image.NEAREST)
        one.save(os.path.join(judge, f'beards_1x_{hair}.png'), optimize=True)
    rows = []
    for moon in (False, True):   # (moonlight only, as the game's night grades it; and the same brightened, to see the values apart)
        for b_ in [None] + list(beards):
            cs = [bcell([b_, BEARD_HAIR] if b_ else [BEARD_HAIR], bd, c, f, i, (18, 22, 78, 100), moon=moon) for bd in 'mf' for c, i, f in
                  (('idle', 0, 'S'), ('idle', 0, 'W'), ('idle', 0, 'E'), ('axe', 2, 'S'))]
            rows.append(strip(cs, lw=70, lab=('night ' if moon else 'day ') + ((b_ or '')[6:] or 'none')))
    im = stack(rows, heads=[(70, f'with {BEARD_HAIR}: idle S W E and the axe wind-up S, male | female; day, then moonlight only (night362 as sheets2x.night)')])
    a = np.array(im); hb = 14 + (len(rows) // 2) * (rows[0].height + 2)   # (the night half's first row)
    from PIL import ImageOps
    Image.fromarray(a, 'RGBA').save(os.path.join(judge, 'night.png'), optimize=True)
    ImageOps.autocontrast(Image.fromarray(a[hb:], 'RGBA').convert('RGB'), cutoff=1).save(os.path.join(judge, 'night_bright.png'), optimize=True)
    for b_ in beards:
        rows = [strip([bcell([b_, BEARD_HAIR], bd, c, f, i, (4, 0, 92, 116)) for bd in 'mf' for f in FACINGS], lw=70, lab=nm) for c, i, nm in HELD_POSES]
        stack(rows, heads=[(70, f'{b_[6:]} with {BEARD_HAIR}: every held pose, male S W N E | female S W N E')]).save(os.path.join(judge, f'tools_{b_[6:]}.png'), optimize=True)
    iou_report(list(beards), judge)

def main(styles, judge=None):
    setup()
    for st in styles:
        lines = []
        if os.environ.get('HAIR_SHEET_ONLY') and judge:   # (the judge sheet again, the layers and drift lines as they are)
            lines = open(os.path.join(judge, f'hair_{st}_check.txt')).read().strip().split('\n')
            (beard_sheet(st, lines) if is_beard(st) else style_sheet(st, lines)).save(os.path.join(judge, f'hair_{st}.png'), optimize=True); print(st, 'sheet', flush=True); continue
        for body in ('m', 'f'):
            write(st, body)
            if judge:
                w, bad = drift(st, body)
                lines.append(f'{"PASS" if w == 0 else "FAIL"} hair-drift {st} {body}: {w} px' + (f' ({", ".join(bad[:4])})' if bad else ' (every frame of ' + ', '.join(DRIFT_CLIPS) + ', all facings, against its clip\'s first at its pitch and lag)'))
                w2, bad2 = fit(st, body)
                lines.append(f'{"PASS" if not bad2 else "FAIL"} hair-fit {st} {body}: at most {w2} px against the per-frame drawing (want {FIT_TOL} or less)' + (f' ({", ".join(bad2[:4])})' if bad2 else ''))
                eb = edge(st, body)
                lines.append(f'{"PASS" if not eb else "FAIL"} hair-in-frame {st} {body}: ' + (f'{len(eb)} frame(s) with hair on the frame\'s side ({", ".join(eb[:4])})' if eb else 'no frame cuts it at its sides'))
                nC, bC = cleanup_reach(st, body)
                lines.append(f'{"PASS" if not bC else "FAIL"} paste-clean {st} {body}: {nC} frames where a part in front cuts it; every pixel the clean-up changes lies beside the cut'
                             + (f': {"; ".join(bC[:4])}' if bC else ' (Dec 12: the clean-up walked the whole sprite, a one-frame flicker)'))
                wp, _ = drift(st, body, plant=('walk', 'S', 2, 1))   # (LESSONS P1 b1: prove the line can fail)
                lines.append(f'{"PASS" if wp > 0 else "FAIL"} hair-drift-can-fail {st} {body}: a planted 1 px shift on walk S2 measures {wp} px (want 1+)')
                if hairs2.VARIANT.get(st):   # (per-clip shapes, the b3 r2 ruling: one block per clip, the shape changing only where a clip starts)
                    wa, bada = drift(st, body, clips=tuple(pl2x.DRAWN))
                    lines.append(f'{"PASS" if wa == 0 else "FAIL"} hair-drift-per-clip {st} {body}: {wa} px over every frame of every clip ({", ".join(pl2x.DRAWN)}), '
                                 f'all facings, against its clip\'s first' + (f' ({", ".join(bada[:4])})' if bada else ''))
                    n, groups = clip_shape(st, body)
                    lines.append(f'{"PASS" if n > 0 else "FAIL"} hair-clip-shape {st} {body}: one shape per clip and facing ({groups}); the two shapes '
                                 f'differ by {n} px front on (want 1+: the key reaches the drawing)')
                if is_beard(st):
                    wm, bm_ = mouth_clear(st, body)
                    lines.append(f'{"PASS" if wm == 0 else "FAIL"} beard-mouth {st} {body}: {wm} px of the mouth covered (every frame of every clip, S W E: the plain '
                                 f'mouth, her lower lip, the hurt\'s grimace and O, where the face puts them; want 0)' + (f' ({", ".join(bm_[:4])})' if bm_ else ''))
                    wp2 = max(mouth_clear(st, body, plant=('idle', 'S', 0, d))[0] for d in (4, -4, 3, -3, 2, -2))
                    lines.append(f'{"PASS" if wp2 > 0 else "FAIL"} beard-mouth-can-fail {st} {body}: the layer moved 2-4 px up or down on idle S0 covers {wp2} px of the mouth (want 1+)')
                    ec = empty_cells(st, body)
                    lines.append(f'{"PASS" if not ec else "FAIL"} beard-cells {st} {body}: ' + (f'{len(ec)} frame(s) facing S, W or E with nothing of it ({", ".join(ec[:4])})' if ec else
                                 'every frame facing S, W and E has it (hd_index lets only facing N be empty: the head hides a beard from behind)'))
                nm, bm = meet(st, body)
                what = (BEARD_MEET if is_beard(st) else f'where a tool meets a crown feature (hair {FEATURE + 1}+ px past the bald outline), a crossing, the one behind leaving a broad edge, or hidden; no kiss, no 1 px gap')
                lines.append(f'{"PASS" if not bm else "FAIL"} tool-meets-hair {st} {body}: ' + (f'{len(bm)} of {nm} tool frames with a kiss ({", ".join(bm[:4])})' if bm else
                             f'{nm} tool frames ({", ".join(TOOL_CLIPS)}), all facings: {what}')
                             + (f'; {len(MEET_CLEARED[(st, body)])} near miss(es) under the chin let pass by BELOW_CHIN (one frame, {BELOW_CHIN} px or less, not held): '
                                + ', '.join(f'{c} {fac}{i} {L} px held {"yes" if hd else "no"}' for c, fac, i, L, hd in MEET_CLEARED[(st, body)]) if MEET_CLEARED.get((st, body)) else '')
                             + (f'; reported, not failed: a tool head peeking under {HEAD_ROWS} rows (or a third of itself) over the hair in a transitional frame: '
                                + ', '.join(f'{c} {fac}{i} {r} rows' for c, fac, i, r in MEET_NUBS[(st, body)]) if MEET_NUBS.get((st, body)) else '')
                             + (f'; reported, not failed (a see-through shade touched by a tool in a transitional frame): '
                                + ', '.join(f'{c} {fac}{i} {k} {px} px' for c, fac, i, k, px in MEET_SOFT[(st, body)]) if MEET_SOFT.get((st, body)) else '')
                             + (f'; stacking (STACK_W {STACK_W} px) and haft lines (a length under the head within {HAFT_TOL} px of a raised tool\'s column facing N) checked' if st in STACK_FROM else ''))
        if judge:
            ok, info = meet_selftest()
            lines.append(f'{"PASS" if ok else "FAIL"} tool-meets-hair-can-fail: drawn cases read {info} (want kiss, cross, behind, kiss)')
            ok, info = crossing_selftest()
            lines.append(f'{"PASS" if ok else "FAIL"} crossing-can-fail: drawn cases read {info} (want kiss, cross, ok, miss, sliver, ok, stack, ok, nub, ok, ok, nub, reported, ok, ok, kiss)')
            ok, info = haft_line_selftest()
            lines.append(f'{"PASS" if ok else "FAIL"} haft-line-can-fail: a tail under the head on a raised tool\'s column, 8 px off it, the tool held low: '
                         f'{info} (want stack, ok, ok)')
            if any(is_beard(x) for x in styles):
                ok, info = soft_contact_selftest()
                lines.append(f'{"PASS" if ok else "FAIL"} soft-contact-can-fail: drawn cases read {info} (want a shade kissed in a transitional frame '
                             f'reported, in a held frame fail, an opaque beard kissed in a transitional frame fail, a shade\'s speck fail; the shade soft, '
                             f'one opaque px opaque)')
            n_, bad_ = cleanup_reach(*CLEAN_CANFAIL[:2], clean='whole', only=[CLEAN_CANFAIL[2]])
            lines.append(f'{"PASS" if bad_ else "FAIL"} paste-clean-can-fail: {CLEAN_CANFAIL[0]} ({CLEAN_CANFAIL[1]}) at {CLEAN_CANFAIL[2]} pasted the old way (the clean-up '
                         f'over the whole sprite) reads {bad_[0] if bad_ else "clean"} (want a fault)')
            ok, info = below_chin_selftest()
            lines.append(f'{"PASS" if ok else "FAIL"} below-chin-can-fail: a lock under the chin, a tool 1 px off it: {info} (want one frame pass, '
                         f'two frames running fail, a held pose fail, 0 px contact in one frame fail)')
        if judge:
            os.makedirs(judge, exist_ok=True)
            (beard_sheet(st, lines) if is_beard(st) else style_sheet(st, lines)).save(os.path.join(judge, f'hair_{st}.png'), optimize=True)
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

# ---------------------------------------------------------------- batch 4 on: the round's other sheets (one folder per round, local)
LEGACY = {}   # style -> its legacy style (WARDROBE_ART's `legacy`, what the game draws in its place until its own sheets are in)
def legacy_of(st):
    if not LEGACY:
        import re
        src = open(os.path.join(pl2x.D2 if hasattr(pl2x, 'D2') else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'),
                                'src', 'wardrobe_art378.js')).read()
        for m in re.finditer(r'\{"id":"(\w+)","cat":"(hair|beard)"[^{}]*?"legacy":\{"(style|beard)":"(\w+)"\}', src):
            LEGACY[('beard_' if m.group(2) == 'beard' else '') + m.group(1)] = ('beard_' if m.group(3) == 'beard' else '') + m.group(4)
    return LEGACY.get(st)

def cell(layers, body, c, fac, i, box, dye=None, moon=False):
    return bcell(layers, body, c, fac, i, box, dye=dye, moon=moon)

def one_x(im):
    """the 2x art at the game's 1x (halved), shown at 2x"""
    o = im.resize((im.width // 2, im.height // 2), Image.LANCZOS); return o.resize((o.width * 2, o.height * 2), Image.NEAREST)

def batch_judge(styles, judge, tag='b4', base=None):
    """the folder's batch sheets: all at the game's 1x, the idle and the axe at 1.5x the art, the legacy style beside each (what the game
    draws in its place today), every held pose per style, the five dyes, the moonlight plate, the silhouettes against every style.
    base: a style worn under each (a beard's hair) or None"""
    os.makedirs(judge, exist_ok=True); hb = (14, 16, 82, 104) if base or tag in ("b4",) else (14, 16, 82, 122)   # (b5: the long styles past the hips, the figure to its feet)
    lay = lambda st: [st] + ([base] if base else [])
    rows = [strip([cell(lay(st), bd, 'idle', f, 0, hb) for bd in 'mf' for f in FACINGS], lw=74, lab=st[6:] if is_beard(st) else st) for st in styles]
    one_x(stack(rows, heads=[(74, 'idle S W N E, male | female (at the game\'s 1x, shown at 2x)')])).save(os.path.join(judge, f'{tag}_1x.png'), optimize=True)
    for nm, picks in (('idle', [('idle', 0)]), ('axe', [('axe', 2), ('axe', 5)])):
        rows = [strip([cell(lay(st), bd, c, f, i, hb) for bd in 'mf' for c, i in picks for f in FACINGS], every=4, lw=74, lab=st[6:] if is_beard(st) else st) for st in styles]
        im = stack(rows, heads=[(74, ('idle S W N E' if nm == 'idle' else 'axe wind-up S W N E, hit S W N E') + ', male | female')])
        im.resize((im.width * 3 // 2, im.height * 3 // 2), Image.NEAREST).save(os.path.join(judge, f'{tag}_{nm}_3x.png'), optimize=True)
    for st in styles:
        lg = legacy_of(st)
        rows = []
        for who, s_ in ((f'legacy {lg}', lg), ('new ' + st, st)):
            if not s_: continue
            ls = [s_] + ([base] if base else [])
            dy = 'v1' if who.startswith('legacy') else None   # (the legacy as the game draws it today: the first v2 hair ramp)
            rows.append(strip([cell(ls, bd, c, f, i, hb, dye=dy) for bd in 'mf' for c, i in (('idle', 0),) for f in FACINGS] +
                              [cell(ls, bd, 'axe', f, 5, hb, dye=dy) for bd in 'm' for f in ('S', 'N')], every=4, lw=74, lab=who.replace('beard_', '')))
        im = stack(rows, heads=[(74, 'idle S W N E male | female | axe hit S N male: the legacy style (what the game draws for it until its own sheets are in) above, new below')])
        im.resize((im.width * 3 // 2, im.height * 3 // 2), Image.NEAREST).save(os.path.join(judge, f'oldnew_{st.replace("beard_", "")}.png'), optimize=True)
        rows = [strip([cell(lay(st), bd, c, f, i, (4, 0, 92, 116)) for bd in 'mf' for f in FACINGS], lw=70, lab=nm) for c, i, nm in HELD_POSES]
        stack(rows, heads=[(70, f'{st}: every held pose, male S W N E | female S W N E')]).save(os.path.join(judge, f'tools_{st.replace("beard_", "")}.png'), optimize=True)
    dc = [cell(lay(st), b, 'idle', f, 0, (18, 22, 78, 100), dye=d) for st in styles for d in DYES for b, f in (('m', 'S'), ('m', 'N'), ('f', 'W'))]
    per = len(DYES) * 3; drows = [strip(dc[k * per:(k + 1) * per], every=3, gap=6, lw=74, lab=(st[6:] if is_beard(st) else st)) for k, st in enumerate(styles)]
    stack(drows, heads=[(74 + k * (3 * 60 + 6), n + ' (m S, m N, f W)') for k, n in enumerate(['black', 'blonde', 'ginger', 'grey', 'plum'])]).save(os.path.join(judge, 'dyes.png'), optimize=True)
    rows = []
    for moon in (False, True):
        for st in styles:
            rows.append(strip([cell(lay(st), bd, c, f, i, (18, 22, 78, 100), moon=moon) for bd in 'mf' for c, i, f in (('idle', 0, 'S'), ('idle', 0, 'W'), ('idle', 0, 'N'), ('axe', 2, 'S'))],
                              lw=74, lab=('night ' if moon else 'day ') + (st[6:] if is_beard(st) else st)))
    stack(rows, heads=[(74, 'idle S W N and the axe wind-up S, male | female; day, then moonlight only (as sheets2x.night)')]).save(os.path.join(judge, 'night.png'), optimize=True)
    if not is_beard(styles[0]):
        allst = sum(hairs2.BATCHES.values(), [])
        setup(); t = iou_table(allst); lines = []
        mine = {(a, b): v for (a, b), v in t.items() if a in styles or b in styles}
        worst = sorted(((max(v.values()), a, b, max(v, key=v.get)) for (a, b), v in mine.items()), reverse=True)
        bad = [x for x in worst if x[0] > IOU_MAX]
        for fac, group, lim in IOU_TIGHT:
            for (a, b), v in mine.items():
                if a in group and b in group:
                    w = max(x for (bd, f), x in v.items() if f == fac); lines.append(f'{"PASS" if w <= lim else "FAIL"} hair-silhouettes-{fac} {a}-{b}: facing {fac} IoU at most {w:.2f} (want {lim} or less)')
        lines.append(f'{"PASS" if not bad else "FAIL"} hair-silhouettes: {len(worst)} pairs (the batch against every style, both bodies, S W N E), IoU at most '
                     f'{worst[0][0]:.2f} ({worst[0][1]}-{worst[0][2]}, {worst[0][3][0]} {worst[0][3][1]}; want {IOU_MAX} or less)' + (f'; over it: ' + ', '.join(f'{a}-{b} {w:.2f}' for w, a, b, _ in bad[:8]) if bad else ''))
        lines += [f'  {w:.2f} {a}-{b} ({k[0]} {k[1]})' for w, a, b, k in worst[:14]]
        sil_sheet(styles + sorted({legacy_of(x) for x in styles if legacy_of(x)})).save(os.path.join(judge, 'silhouettes.png'), optimize=True)
        with open(os.path.join(judge, 'silhouettes.txt'), 'w') as f: f.write('\n'.join(lines) + '\n')
        print('\n'.join(lines), flush=True)
    else:
        iou_report(list(styles), judge)

BEARD_IDS = ['beard_' + k for k in hairs2.BEARDS]
BEARD_MEET = ('where a tool meets the beard (every px of it), a crossing, the beard leaving its broad edge, or hidden; never lying along a strip of '
              'it nor resting on its edge; elsewhere 2+ px apart (the hands holding it no gap); no beard piece of 3 px or less')
if __name__ == '__main__':
    a = sys.argv[1]; styles = BATCHES[a] if a in BATCHES else BEARD_IDS if a == 'beards' else a.split(',')
    if a == 'beards' and len(sys.argv) > 3 and sys.argv[2] == 'sheets': setup(); beard_judge(styles, sys.argv[3]); raise SystemExit
    if len(sys.argv) > 3 and sys.argv[2] == 'iou': iou_report(styles, sys.argv[3])
    elif len(sys.argv) > 3 and sys.argv[2] == 'batch': setup(); batch_judge(styles, sys.argv[3], tag=os.environ.get('HAIR_TAG', a if a in BATCHES else 'batch'), base=os.environ.get('HAIR_BASE'))
    else: main(styles, sys.argv[3] if len(sys.argv) > 3 and sys.argv[2] == 'judge' else None)
