#!/usr/bin/env python3
"""garment_motion.py: her garments worn through her frames (P1 B5 in motion; garment_motion_f.py holds the typed parts), their
checks, their sheets for the game and the critic folder.

    python3 -I garment_motion.py check               every check below; exit 1 on a problem
    python3 -I garment_motion.py faults              plant one fault per check and show that each is caught
    python3 -I garment_motion.py rows                which rows of the sheet the garments draw, and which fall back to today's
    python3 -I garment_motion.py expect              every mix's frames as drawn, as JSON (test_garments.js reads it)
    python3 -I garment_motion.py install <outdir>    sheet.py write <outdir> --install --body f: her sheets, these laid over them
    python3 -I garment_motion.py judge <folder> [run] the critic folder (garment_motion_judge.py)

A frame goes by sheet.py's name: idle_<F> (the rest pose, walk column 0, and the breath's held frames), idle_<F>_3 (the
blink), walk_<F>_1..8. Nothing here draws a pixel: every part is typed (clothes_f's rest drawings, garment_motion_f's parts)
and only placed, by the passed frame's own tables: the bob, the shoulders' and hips' sway, the arm poses, the head's table.

How a frame is painted (her passed frame's own paint order, sample.walk_S, walk_E, walk_N, walk_W):
    the far arm and its sleeve (side on, on its forward swing only), her bare legs, her bare torso, the bottom, the top's body,
    her arms, the sleeves, her head, her hair.
The torso goes in the passed walk's bands: facing S and N rows 37-42 sway with the shoulders, 43-46 hold, 47 on sway with the
hips the other way; side on it only bobs. The hair is the sheet's own bob layer for that frame (sheet.py's split).
A garment's LAYER is what of it survives there, pre-occluded by her arms, her head and her hair, never by another garment
(clothes.item_layer), so any top goes with any bottom. NO OUTLINE INSIDE A TOP (the critics' rule): where a sleeve lies on the
top's own cloth its outline becomes a step of the cloth's colour (seams()), in the walk; at rest each garment is its lock. Her own blouse, trousers and boots are her passed frame's own pixels,
whole: its parts without the apron, split by letter (whole()), so they can be worn without it.

THE INSTALL lays over sheet.py's own (spr/sh): her base sheet with the bare arms and legs under her clothes, on the rows these
garments draw; her blouse, trousers and boots whole on every row she has; and a sheet for each garment, with its five tool
sheets, listing only the frames it draws. In her own costume every frame is still its lock, 0 px (check_zero, and
test_sh1.js's lock check in the game), but for the shafts of her riding boots, which she wears over her trousers now (tall()). A row a garment does not draw is today's, whole (src/sh1.js, the complete-row rule).

The checks, on every frame of every look (LOOKS: each top with each bottom, with and without her apron, in her boots):
  - rest: at rest each garment is its lock folder's own PNG, 0 px (but for a part added since, garment_motion_f.STAND: the
    hoodie's roll of hood behind her neck);
  - zero: the base sheet under her own whole pieces and her apron, by depth, gives her passed frame, 0 px;
  - letters: the base only skin and outline outside the reused torso and head; an item only its own letters;
  - lint: no fill pixel open to the outside; no gap enclosed by a garment that her bare figure hasn't;
  - occlusion: the layers by depth equal the paint order, 0 px, and no layer holds a pixel her arm, head or hair covers;
  - modesty: no underclothes pixel shows, in any look, on any frame; between the bust and the hem nothing of her torso shows;
    under a skirt nothing of her legs shows over the hem's own outline;
  - feet: every bare leg inside her trousers and boots, each sole on its boot's sole row;
  - flicker: inside the cloth no tone changes for one frame and changes back, in the body's own frame.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image
import core as C
import grids_shared as G
import grids_f as F
import sample as SM
import sheet as SH
import hair_f as HF
import clothes_f as CF
import clothes as CL
import garment_motion_f as MF
import garment_motion_run_f as MR
import tallboot as TB

B = 'f'
FACINGS = 'SENW'
H, W = C.FH, C.FW
SKIN, UNDER, HAIR = set('1234'), set(CF.UNDER), set('ABCDEF')
TOPS, BOTTOMS = ['tee', 'shirt', 'sweater', 'hoodie'], ['shorts', 'skirt']
ITEMS = TOPS + BOTTOMS
LOCK = {'tee': 'clothes_tee_r5', 'shirt': 'clothes_shirt_r6', 'sweater': 'clothes_sweater_r5', 'hoodie': 'clothes_hoodie_r6',
        'shorts': 'clothes_shorts_r3', 'skirt': 'clothes_skirt_r3'}
OWN = {'blouse': 'top', 'trousers': 'bottom', 'boots': 'shoes', 'apron': 'outer'}      # her own pieces: sheet.py's layers
LOOKS = [(t, b, 'boots') + a for t in ['blouse'] + TOPS for b in ['trousers'] + BOTTOMS for a in ((), ('apron',))]
WALKS = ['walk_%s_%d' % (f, k) for f in FACINGS for k in range(1, 9)]
RESTS = ['idle_%s' % f for f in FACINGS] + ['idle_%s_3' % f for f in FACINGS]
RUNS = ['run_%s_%d' % (f, k) for f in FACINGS for k in range(1, 9)]
FRAMES = RESTS + WALKS + RUNS


def parse(name):
    """a frame's name -> (clip, facing, k from 0)"""
    p = name.split('_')
    return (p[0], p[1], int(p[2]) - 1) if len(p) == 3 and p[0] != 'idle' else ('idle', p[1], 0)


def look_name(look):
    return '+'.join(look)


# ---- the passed frames' tables
def spec(name):
    """how a passed frame places her: the bands of the torso [(first row, end, dx)] from y 37, the bob, the hips' own offset
    now and on the last contact or passing frame, the legs' part (its first five rows carried by the hips), its arms"""
    clip, f, k = parse(name)
    if clip == 'run':
        return run_spec(f, k)
    assert clip == 'walk', name
    sx = {'S': G.SWAY_S, 'N': SM.SWAY_N}[f][k] if f in 'SN' else 0
    h = k - k % 2
    hx = {'S': G.SWAY_S, 'N': SM.SWAY_N}[f][h] if f in 'SN' else 0
    bands = [(-9, 6, sx), (6, 10, 0), (10, 99, -sx)] if f in 'SN' else [(-9, 99, 0)]
    return {'f': f, 'k': k, 'bands': bands, 'dy': G.BOB[k], 'hips': -sx, 'held': (-hx, G.BOB[h]), 'arms': walk_arms(f, k)}


def run_spec(f, k):
    """the same for run frame k (sample.run_S, run_N, run_E, run_W): facing S and N the shoulders and hips sway as on the walk; side
    on her shoulders lean 2 px, her waist 1; her legs bob with her"""
    m, dy, h = F, SM.RUN_BOB[k], k - k % 2
    if f in 'SN':
        sway = {'S': G.SWAY_S, 'N': SM.SWAY_N}[f]
        sx, bands = sway[k], [(-9, 6, sway[k]), (6, 10, 0), (10, 99, -sway[k])]
        poses, low = {'S': (SM.RUN_ARMS_S[k], (0, 0)), 'N': (SM.RUN_ARMS_N[k], SM.RUN_SHOULDER_N[k])}[f]
        arms = []
        for side, pose, x, d in zip('LR', poses, m.ARM_X['S'], low):
            nm = {'S': 'ARM_S', 'N': 'ARM_N'}[f] + side
            rows = C.part(getattr(m, 'ARM_RUN_%s%s' % (f, side))[pose])
            arms.append((nm, pose, bare_arm(nm, pose, rows, MR.BARE_ARM), x + sx, 37 + dy + d, False))
        return {'f': f, 'k': k, 'bands': bands, 'dy': dy, 'hips': -sx, 'held': (-sway[h], dy), 'arms': arms}
    s = 1 if f == 'E' else -1
    near, far = G.ARMS_E[k]
    nm, T = 'ARM_%sN' % f, getattr(m, 'ARM_RUN_%sN' % f)
    lean = [(-9, 5, 2 * s), (5, 8, s), (8, 99, 0)]
    assert [n for _, _, n in SM.RUN_LEAN_E] == [2, 1, 0]
    arms = []
    for pose, is_far in ((far, True), (near, False)):
        if is_far and pose == 'back1':
            continue
        x, y, rows = T[pose]
        rows = bare_arm(nm, pose, C.part(rows), MR.BARE_ARM)
        if is_far:
            n = len(C.part(MR.BARE_ARM[(nm, pose)]))
            rows = [r.translate(MF.FAR_SKIN) for r in rows[:n]] + [r.translate(G.FAR) for r in rows[n:]]
        arms.append((nm, pose, rows, x + 2 * s, y + dy, is_far))
    return {'f': f, 'k': k, 'bands': lean, 'dy': dy, 'hips': 0, 'held': (0, dy), 'arms': arms}


def bare_arm(name, pose, rows, typed=None):
    """a passed arm with its sleeve rows replaced by the typed bare arm (garment_motion_f.BARE_ARM; the run's MR.BARE_ARM)"""
    top = C.part((typed or MF.BARE_ARM)[(name, pose)])
    assert len(top[0]) == len(rows[0]), (name, pose)
    return top + rows[len(top):]


def walk_arms(f, k):
    """[(arm part, pose, bare rows, x0, y0, far)] of walk frame k, from the passed walk's own arm tables"""
    m, dy = F, G.BOB[k]
    out = []
    if f in 'SN':
        sx = {'S': G.SWAY_S, 'N': SM.SWAY_N}[f][k]
        for side, pose, x in zip('LR', G.ARMS_S[k], m.ARM_X['S']):
            own_n = f == 'N' and pose in getattr(m, 'ARM_N' + side)
            nm = ('ARM_N' if own_n else 'ARM_S') + side
            rows = C.part(getattr(m, nm)[pose]) if own_n else SM.arm(m, nm, pose)
            dx = (G.ARM_SL_DX if side == 'L' else G.ARM_SR_DX).get(pose, 0)
            out.append((nm, pose, bare_arm(nm, pose, rows), x + dx + sx, 37 + dy, False))
        return out
    near, far = SM.own(m, 'ARMS_E')[k]
    nm = 'ARM_%sN' % f
    if not far.startswith('back'):
        x, y, rows = (SM.own(m, 'ARM_EF_X')[far], 38, SM.own(m, 'ARM_EF')[far]) if f == 'E' else m.ARM_WF_WALK[far]
        top = [r.translate(MF.FAR_SKIN) for r in C.part(MF.BARE_ARM[(nm, far)])]
        out.append((nm, far, top + C.part(rows)[len(top):], x, y + dy, True))
    x, y, rows = (m.ARM_EN_X[near], 38, m.ARM_EN[near]) if f == 'E' else m.ARM_WN_WALK[near]
    out.append((nm, near, bare_arm(nm, near, C.part(rows)), x, y + dy, False))
    return out


def banded(rows, x0, y0, sp):
    """a torso part placed in the frame's bands"""
    rows = rows if isinstance(rows, list) else C.part(rows)
    out = []
    for a, b, dx in sp['bands']:
        i, j = max(0, a - (y0 - 37)), min(len(rows), b - (y0 - 37))
        if j > i:
            out.append((rows[i:j], x0 + dx, y0 + i + sp['dy']))
    return out


# ---- her bare figure
TORSO_ROWS = 13        # the rest base's body rows 37-49: the camisole and the briefs; her legs are typed per frame
_C = {}


def table():
    if 'table' not in _C:
        _C['table'] = SH.head_table(B)
    return _C['table']


def base_parts(name):
    """[(kind, rows, x0, y0)] in her paint order"""
    clip, f, k = parse(name)
    if clip == 'idle':
        out = CL.base_parts(f)
        return out + ([('head', C.part(F.BLINK[f][2]), F.BLINK[f][0], F.BLINK[f][1])] if name.endswith('_3') and F.BLINK.get(f) else [])
    sp = spec(name)
    out = [('back0', r, x, y) for _, _, r, x, y, far in sp['arms'] if far]
    if clip == 'walk':
        x, y, r = MF.LEGS[f][k]
        r = C.part(r)
        out += [('legs', r[:5], x + sp['hips'], y), ('legs', r[5:], x, y + 5)]
    else:
        x, y = MR.LEGS_X[f], 48 + sp['dy']
        r = C.part(MR.LEGS[f][k])
        if f in 'SN':
            out += [('legs', r[:5], x + sp['hips'], y), ('legs', r[5:], x, y + 5)]
        else:
            out += [('legs', [q.translate(MF.FAR_SKIN) for q in C.part(MR.LEGS[f][(k + 4) % 8])], x, y), ('legs', r, x, y)]
    x, y, r = CF.BASE[f]['body']
    n = TORSO_ROWS - (max(0, sp['dy']) if clip == 'walk' else int(f == 'W'))   # (the run's legs bob with her, the walk's stand)
    out += [('body', rr, xx, yy) for rr, xx, yy in banded(C.part(r)[:n], x, y, sp)]
    out += [('front%d' % i, r, x, y) for i, (_, _, r, x, y, far) in enumerate(a for a in sp['arms'] if not a[5])]
    x, y, r = HF.BALD[f]
    _, dx, dy = table()[name]
    out.append(('head', C.part(r), x + dx, y + dy))
    return out


def split(name):
    """her passed frame as sheet.py splits it: ({layer: chars}, the frame's letters)"""
    if ('split', name) not in _C:
        fr = _C.setdefault('frames', SM.frames(B))
        keys = _C.setdefault('keys', {q: SH.key_drawing(B, p) for q, p in SH.head_key_parts(B).items()})
        ch, L = SH.split_frame(B, name, fr[name], SH.lock_png(name.split('_')[1], name))
        _C[('split', name)] = SH.frame_layer_chars(B, name, ch, L, keys, table()), ch
    return _C[('split', name)]


def whole(name):
    """her blouse, trousers and boots whole (her frame's parts without the apron, split by letter), and her apron (sheet.py's
    split, with the outline pixels of its own that the split hands to the base)"""
    if ('whole', name) not in _C:
        fr = _C.setdefault('frames', SM.frames(B))
        _C[('whole', name)] = whole_of(fr[name], *split(name), name)
    return _C[('whole', name)]


def bald_parts(parts, name):
    """a passed frame's parts with her bald head where her head is drawn, and no hair: what every haircut lies over"""
    out, put = [], False
    for l in parts:
        if set(''.join(l[0])) & HAIR:
            if not put:
                x, y, r = HF.BALD[table()[name][0][0]]
                _, dx, dy = table()[name]
                out.append((C.part(r), x + dx, y + dy))
                put = True
        else:
            out.append(l)
    assert put, name
    return out


def is_apron(rows):
    """a part of her apron, by its letters (r s t u and the outline only)"""
    s = set(''.join(rows)) - {'.'}
    return bool(s & set('rstu')) and s <= set('orstu')


def whole_of(parts, sp, truth, name):
    """her costume's layers whole: under her apron, and under her hair (a shorter cut shows her shoulders)"""
    parts = bald_parts(parts, name)
    keep = [l for l in parts if not is_apron(l[0])]
    assert len(keep) < len(parts)
    ch, own = SH.compose_owned(parts)
    L = SH.assign(ch, own, B, {i: None for i in range(len(parts))})
    hair = sp['hair'] != '.'
    ap = np.where(hair & (L == 'outer'), ch, sp['outer'])
    bare_of_hair = ch
    ch, own = SH.compose_owned(keep)
    L = SH.assign(ch, own, B, {i: None for i in range(len(keep))})
    out = {q: np.where(L == q, ch, '.') for q in ('top', 'bottom', 'shoes')}
    out['bare_of_apron'], out['bare_of_hair'] = ch, bare_of_hair
    out['base'] = np.where(L == 'base', ch, '.')
    # where the bald head's drawing differs from the head this frame shows (its chin a px over, flung up), hers holds
    c = np.where(sp['hair'] != '.', sp['hair'], ch)
    c[ap != '.'] = ap[ap != '.']
    off = (c != truth) & (truth != 'o') | (truth == '.')
    for m in (out['base'], ch, bare_of_hair):
        m[off] = sp['base'][off]
    c = out['base'].copy()
    for m in (out['shoes'], out['bottom'], out['top'], ap, sp['hair']):
        c[m != '.'] = m[m != '.']
    miss = (c != truth) & (truth == 'o')
    ap[miss] = 'o'
    # a leg or a boot her apron's hem closed (a leg driven up on the run) closes itself, under the apron
    if name.startswith('run'):
        for _ in range(3):
            for x, y in [(x, y) for _, x, y, _ in C.lint(ch) if out['bottom'][y, x] != '.' and ap[y, x] != '.']:
                out['bottom'][y, x] = ch[y, x] = 'o'
        _, f, k = parse(name)
        if (f, k) in MR.UNDER_APRON:                          # the driven knee's trousers as they are without the apron
            x0, y0, rows = MR.UNDER_APRON[(f, k)]
            for j, r in enumerate(C.part(rows)):
                for i, q in enumerate(r):
                    x, y = x0 + i, y0 + j
                    if q != ch[y, x]:
                        assert ap[y, x] != '.', (name, x, y, q, ch[y, x])
                        out['bottom'][y, x] = ch[y, x] = q
        for x, y in [(x, y - 1) for _, x, y, _ in C.lint(ch) if out['shoes'][y, x] != '.']:
            if ch[y, x] == '.' and ap[y, x] != '.':
                out['shoes'][y, x] = ch[y, x] = 'o'
    out['outer'] = ap
    out['tall'] = tall(out['bottom'], out['shoes'], out['bare_of_apron'])
    return out


def tall(bottom, shoes, figure):
    """her riding boots as she wears them, over the trousers: the boots of her passed frame and their shafts (tallboot.py)"""
    at_ = lambda m: {(int(y), int(x)) for y, x in zip(*np.nonzero(m))}
    boot = np.isin(shoes, list('WXYZez'))
    out = shoes.copy()
    for q, c in TB.shaft(at_(np.isin(bottom, list('GHMN'))), at_(boot), at_(np.isin(shoes, list('YZez'))), at_((bottom == 'o') | (shoes == 'o')), at_(figure != '.')).items():
        out[q] = c
    return out


# ---- the garments
def body_parts(iid, name):
    """the garment's parts under her front arms: [(rows, x0, y0)]"""
    clip, f, k = parse(name)
    if clip == 'idle':
        return [CL.item_part(iid, f)]
    sp = spec(name)
    if iid in MF.BODY:
        d = MF.BODY[iid][f]
        if clip == 'run':                                    # (one drawing: its folds hold; its hem trails)
            low = max(y + len(C.part(r)) for _, y, r in d['L'])
            return [q for x, y, r in d['L'] for q in banded(r, x, y, hem_lag(sp, low - 2))]
        return [q for x, y, r in d[MF.BODY_OF.get((iid, f), 'LLLLLLLL')[k]] for q in banded(r, x, y, sp)]
    d = MF.BOTTOM[iid]
    wx, wy, waist = d['waist'][f]
    top = (C.part(waist), wx + sp['hips'], wy + sp['dy'])
    if clip == 'run' and iid == 'skirt':
        top = ([lit(r) for r in top[0]],) + top[1:]
    if clip == 'run' and iid == 'shorts':
        y = 48 + sp['dy']
        if f in 'EW':
            near = C.part(MR.LEGS[f][k])                     # (the near leg is in front of the far one's cloth)
            far = [''.join('.' if j < len(near) and near[j][i] != '.' else c for i, c in enumerate(r.translate(MR.FAR_SHORTS)))
                   for j, r in enumerate(C.part(MR.SHORTS[f][(k + 4) % 8]))]
            cut = MR.SHORTS_CUT.get((f, k), 0) - top[1]
            top = ([''.join('.' if i < cut else c for i, c in enumerate(r)) for r in top[0]],) + top[1:]
            return [(far, MR.LEGS_X[f], y), (C.part(MR.SHORTS[f][k]), MR.LEGS_X[f], y), top]
        lx, _, legs = d['legs'][f][MR.SHORTS_OF[f][k]]
        return [(C.part(legs), lx + sp['hips'], y), top]
    lx, ly, legs = (MR.SKIRT_LOW if clip == 'run' and f in 'EW' else {f: d['legs'][f]})[f][(MR.SKIRT_OF if clip == 'run' else d['legs_of'])[f][k]]
    if clip == 'run':
        legs = '\n'.join(lit(r) for r in C.part(legs))
    if iid in MF.HELD:                                   # the skirt: its hem where the hips were a frame ago
        j = (MR.SKIRT_JOIN if clip == 'run' else d['join']).get((f, k))
        return [top, (C.part(legs), lx + sp['held'][0], ly + sp['held'][1])] + ([(['o'],) + j] if j else [])
    return [(C.part(legs), lx + sp['hips'], ly), top]      # the shorts: the legs' part with the legs, the waist over it


def lit(row):
    """the run's skirt a step up beside its lit edge: her long strides carry it over the grass, whose value its base cloth shares"""
    return row.replace('oNM', 'oNN', 1)


def hem_lag(sp, y):
    """a top's bands on the run: its hem (from row y: the last row and its outline) holds the place the hips had a frame ago; side on
    it hangs a px back while she drives forward and flies (frames 3, 4, 7 and 8)"""
    f, k = sp['f'], sp['k']
    was = -{'S': G.SWAY_S, 'N': SM.SWAY_N}[f][k - 1] if f in 'SN' else (-1 if f == 'E' else 1) * (k % 4 >= 2)
    a, b, (at, _, dx) = sp['bands']
    return dict(sp, bands=[a, b, (at, y - 37, dx), (y - 37, 99, was)])


def over_bands(sp):
    """a part lying over her shoulders: it sways (or leans) with them, and below them holds"""
    return dict(sp, bands=sp['bands'][:1] + [(6, 99, 0)]) if sp['f'] in 'SN' else sp


def run_sleeve(kit, part, pose):
    """a run arm's sleeve; a short one facing S and N is the walk's own cap"""
    if kit == 'short' and pose in MR.SHORT_WALK.get(part, {}):
        return MF.SLEEVE[kit][(part, MR.SHORT_WALK[part][pose])]
    return {'long': MR.LONG, 'roll': MR.ROLL, 'short': MR.SHORT}[kit][(part, pose)]


def edge_parts(iid, name):
    """the outline of its shoulders that her bob always hides (garment_motion_f.EDGE), under the garment, with the shoulders"""
    clip, f, k = parse(name)
    if clip == 'idle':
        return [(C.part(r), x, y) for x, y, r in MF.EDGE.get((iid, f), []) + MF.EDGE_REST.get((iid, f), [])]
    sp = spec(name)
    out = [(C.part(r), x + sp['bands'][0][2], y + sp['dy']) for x, y, r in MF.EDGE.get((iid, f), [])]
    return out + [(C.part(r), x, y + sp['dy']) for x, y, r in (MR.EDGE.get((iid, f), []) if clip == 'run' else [])]


def sleeve_parts(iid, name, far=False):
    """the garment's sleeves over her arms (far: the far arm's, under everything): [(rows, x0, y0)]"""
    clip, f, k = parse(name)
    if clip == 'idle':
        return [] if far else CL.item_front(iid, f) + [(C.part(r), x, y) for x, y, r in MF.STAND.get((iid, f), [])]
    if iid not in MF.SLEEVE_OF:
        return []
    out = []
    cuff = str.maketrans(MF.CUFF.get(iid, {}))
    for part, pose, _, x, y, fr in spec(name)['arms']:
        if fr != far:
            continue
        dx, dy, rows = (run_sleeve if clip == 'run' else lambda a, b, c: MF.SLEEVE[a][(b, c)])(MF.SLEEVE_OF[iid], part, pose)
        if far and clip == 'run' and MF.SLEEVE_OF[iid] == 'short' and (part, pose) in MR.FAR_SHORT:
            dx, dy, rows = MR.FAR_SHORT[(part, pose)]
        rows = [r.translate(cuff) for r in C.part(rows)]
        out.append(([r.translate(MF.FAR_CLOTH) for r in rows] if far else rows, x + dx, y + dy))
    if not far:
        out += [q for x, y, r in MF.OVER.get((iid, f), []) for q in banded(r, x, y, over_bands(spec(name)))]
    return out


def neck_parts(iid, name):
    """a part over the back of her neck (the hoodie's hood facing N), with the shoulders"""
    clip, f, k = parse(name)
    if clip == 'idle':
        return CL.item_neck(iid, f)
    sp = spec(name)
    return [(r, x + sp['bands'][0][2], y + sp['dy']) for r, x, y in CL.item_neck(iid, f)]


def paint(name, items, hair=True):
    """a look of the base and items in her paint order -> (chars, layer per pixel, part per pixel); hair: her bob over it"""
    bp = base_parts(name)
    order = sorted(items, key=CL.item_z)
    seq = []
    for i in order:
        seq += [(('back',) + p, i) for p in sleeve_parts(i, name, far=True)]
    seq = [(p, 'base') for p in bp if p[0].startswith('back')] + seq
    seq += [(p, 'base') for p in bp if p[0] in ('legs', 'body')]
    for i in order:
        seq += [(('edge',) + tuple(p), i) for p in edge_parts(i, name)] + [(('cloth',) + tuple(p), i) for p in body_parts(i, name)]
    seq += [(p, 'base') for p in bp if p[0].startswith('front')]
    for i in order:
        seq += [(('sleeve',) + tuple(p), i) for p in sleeve_parts(i, name)]
    seq += [(p, 'base') for p in bp if p[0].startswith('head')]
    for i in order:
        seq += [(('neck',) + tuple(p), i) for p in neck_parts(i, name)]
    ch = np.full((H, W), '.', dtype='<U1')
    who = np.full((H, W), '', dtype='<U16')
    own = np.full((H, W), '', dtype='<U8')
    for (kind, rows, x0, y0), lay in seq:
        for j, r in enumerate(rows):
            for i, c in enumerate(r):
                y, x = y0 + j, x0 + i
                if c != '.' and 0 <= y < H and 0 <= x < W:
                    ch[y, x], who[y, x], own[y, x] = c, lay, kind
    if parse(name)[0] != 'idle':
        for i in order:
            if i in TOPS:
                seams(ch, (who == i) & (own != 'edge'), under=(own == 'sleeve') & (parse(name)[0] == 'run' and parse(name)[1] in 'EW'))
    clip, f, k = parse(name)
    if clip == 'run' and f in 'EW' and k in (2, 6):           # a forearm across her front: the cloth under it a step down
        x0, y0 = [(x, y) for _, pose, _, x, y, far in spec(name)['arms'] if pose == 'mid' and not far][0]
        for i, j in MR.FOREARM_SHADE[f]:
            x, y = x0 + i, y0 + j
            if who[y, x] in TOPS and own[y, x] == 'cloth' and ch[y, x] in 'UTR':
                ch[y, x] = {'U': 'R', 'T': 'R', 'R': 'Q'}[ch[y, x]]
    hr = split(name)[0]['hair']
    m = (hr != '.') & hair
    ch[m], who[m], own[m] = hr[m], 'hair', 'hair'
    return ch, who, own


def seams(ch, mine, under=None):
    """no outline inside a top: where a sleeve lies on the top's own cloth its outline (every neighbour the same top's pixel) is a
    step of the cloth's colour: the shadow, or the deep step where the cloth beside it is in shadow already (and no deep edge is
    beside it: the line is one px). under: the sleeves whose underside (cloth below it that is not the sleeve) is always the deep step:
    side on a running arm keeps its lower edge against a shirt of its own colour"""
    p = np.pad(mine, 1)
    inside = mine & p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
    was = ch.copy()
    for y, x in zip(*np.nonzero(inside & (was == 'o'))):
        near = [was[y + a, x + b] for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0))]
        near = [q for q in near if q in 'QRTU'] or [q for q in was[y - 1:y + 2, x - 1:x + 2].ravel() if q in 'QRTU'] or ['R']
        ch[y, x] = 'Q' if 'R' in near and 'Q' not in near or under is not None and under[y, x] and not under[y + 1, x] else 'R'


def item_layer(iid, name):
    if ('item', iid, name) not in _C:
        ch, who, _ = paint(name, [iid], hair=False)                  # whole under her hair: any haircut goes over it
        _C[('item', iid, name)] = np.where(who == iid, ch, '.')
    return _C[('item', iid, name)]


def base_layer(name):
    if ('base', name) not in _C:
        _C[('base', name)] = C.compose([(r, x, y) for _, r, x, y in base_parts(name)])
    return _C[('base', name)]


OVER_BOOTS = ('skirt',)        # a hem that hangs over a tall boot (src/clothes2.js OVERBOOT)


def layers_of(name, look, passed=False):
    """a look -> [(z, chars, palette, name)] by depth, as the game composes its sheets; passed: as her frames passed, her boots under the hem"""
    out = [(10, base_layer(name), CL.base_pal(), 'base')]
    for n in look:
        if n == 'boots' and not passed:
            out.append((SH.Z['shoes'] if set(look) & set(OVER_BOOTS) else SH.Z['bottom'] + 1, whole(name)['tall'], C.PAL[B], n))
        elif n in OWN:
            out.append((SH.Z[OWN[n]], whole(name)[OWN[n]], C.PAL[B], n))
        else:
            out.append((CL.item_z(n), item_layer(n, name), CL.item_pal(n), n))
    out.append((65, split(name)[0]['hair'], C.PAL[B], 'hair'))
    return sorted(out, key=lambda t: t[0])


def look_rgba(name, look, hair=True, passed=False):
    return CL.compose_rgba([l[:3] for l in layers_of(name, look, passed) if hair or l[3] != 'hair'])


def look_chars(name, look, hair=True, passed=False):
    lay = [l for l in layers_of(name, look, passed) if hair or l[3] != 'hair']
    c, src = CL.compose_chars([l[:3] for l in lay])
    names = np.array([l[3] for l in lay] + [''], dtype='<U16')
    return c, names[src]


def own_rgba(name):
    """her passed frame in her own costume"""
    return SH.rgba_png(SH.lock_png(name.split('_')[1], name))


# ---- the checks. Each returns a list of findings (text)
def at(m, n=10):
    return [(int(x), int(y)) for y, x in zip(*np.nonzero(m))][:n]


def check_rest():
    out = []
    for iid, folder in LOCK.items():
        for f in FACINGS:
            want = SH.rgba_png(os.path.join(CL.LOCKED, folder, 'f_clothes_%s_look_%s.png' % (iid, f)))
            d = (look_rgba('idle_' + f, CL.LOCK_LOOK[iid], passed=True) != want).any(-1)
            for x, y, r in MF.STAND.get((iid, f), []):         # a part added to the lock since: only its own pixels differ
                d &= C.compose([(C.part(r), x, y)]) == '.'
            n = int(d.sum())
            if n:
                out.append('rest %s %s: %d px off %s' % (iid, f, n, folder))
    return out


COSTUME = ('blouse', 'trousers', 'boots', 'apron')


def check_zero(name):
    d = (look_rgba(name, COSTUME, passed=True) != own_rgba(name)).any(-1)
    c, who = look_chars(name, COSTUME, passed=True)
    return ['zero: her costume over the base is %d px off her passed frame %s' % (
        d.sum(), [(x, y, str(c[y, x]), str(who[y, x])) for x, y in at(d, 14)])] if d.any() else []


def check_letters(name):
    out = []
    for kind, rows, x, y in base_parts(name):
        ok = {'.', 'o'} | SKIN | (UNDER if kind == 'body' else set()) | (CL.FACE if kind == 'head' else set())
        bad = set(''.join(rows)) - ok
        if bad:
            out.append('letters: base %s %s' % (kind, sorted(bad)))
    for iid in ITEMS:
        ps = edge_parts(iid, name) + body_parts(iid, name) + sleeve_parts(iid, name) + sleeve_parts(iid, name, True) + neck_parts(iid, name)
        bad = set(''.join(''.join(p[0]) for p in ps)) - set(CL.item_pal(iid)) - {'.'}
        if bad:
            out.append('letters: %s %s' % (iid, sorted(bad)))
    return out


def check_lint(name, look, hair=True):
    out = []
    c, who = look_chars(name, look, hair)
    sp = split(name)[0]
    hers = np.isin(who, list(OWN) + ['hair']) | (sp['base'] != '.')         # her own passed pixels keep the sample's rule
    pr = [p for p in C.lint(c) if hers[p[2], p[1]]] + [p for p in C.lint(c, edge_ok={'o'}) if not hers[p[2], p[1]]]
    if pr:
        out.append('lint: fill open to the outside %s' % [(x, y, str(ch), str(who[y, x])) for _, x, y, ch in pr][:8])
    # the background her passed frame shows too (between her arm and her waist, between her legs) is hers, not a hole
    g = [p for p in CL.gaps(c, np.isin(who, ITEMS)) if (split(name)[1] if hair else whole(name)['bare_of_hair'])[p[1], p[0]] != '.']
    if g:
        out.append('gaps: %s' % g[:10])
    return out


def check_occlusion(name, look, hair=True):
    mine = [n for n in look if n in ITEMS]
    ch, who, own = paint(name, mine, hair)
    pa = np.zeros((H, W, 4), np.uint8)
    for lay, pal in [('base', CL.base_pal()), ('hair', C.PAL[B])] + [(i, CL.item_pal(i)) for i in mine]:
        m = who == lay
        pa[m] = C.render(np.where(m, ch, '.'), pal)[m]
    out = []
    n = (pa != look_rgba(name, mine, hair)).any(-1)
    if n.any():
        out.append('occlusion: by depth %d px off the paint order %s' % (n.sum(), at(n)))
    for i in mine:
        q = (item_layer(i, name) != '.') & (who == 'base')
        if q.any():
            out.append('occlusion: the %s layer keeps %d px she covers %s' % (i, q.sum(), at(q)))
    return out


BUST_Y = 42             # under this row (with the bob) her torso is cloth: only her arms, hands and legs may show


def check_modesty(name, look, over=None, hair=True):
    """over: {layer: chars} in place of a layer's own (the planted faults)"""
    out = []
    lay = [(z, (over or {}).get(n, ch), pal, n) for z, ch, pal, n in layers_of(name, look) if hair or n != 'hair']
    c, src = CL.compose_chars([l[:3] for l in lay])
    who = np.array([l[3] for l in lay] + [''], dtype='<U16')[src]
    _, _, own = paint(name, [], hair)
    clip, f, k = parse(name)
    dy = 0 if clip == 'idle' else spec(name)['dy']
    u = (who == 'base') & np.isin(c, list(UNDER))
    if u.any():
        out.append('MODESTY: underclothes show at %s' % at(u))
    t = (who == 'base') & (own == 'body') & (c != 'o') & (np.arange(H)[:, None] > BUST_Y + dy) & (np.arange(H)[:, None] < 48)
    if t.any():
        out.append('MODESTY: her waist shows at %s' % at(t))
    for iid in look:
        if iid not in BOTTOMS:
            continue
        cloth = np.zeros((H, W), bool)                 # the garment's whole drawing, not only what shows
        for rows, x0, y0 in body_parts(iid, name):
            for j, r in enumerate(rows):
                for i, q in enumerate(r):
                    if q != '.':
                        cloth[y0 + j, x0 + i] = True
        legs = (who == 'base') & (own == 'legs') if clip != 'idle' else (who == 'base') & (own == 'body') & (np.arange(H)[:, None] >= 49)
        cols = np.nonzero(cloth.any(0))[0]
        low = {x: int(np.nonzero(cloth[:, x])[0].max()) for x in cols}
        bad = [(x, y) for x, y in at(legs, 999) if y < low[min(cols, key=lambda v: abs(v - x))] and c[y, x] != 'o' and y < 53
               and not (clip == 'run' and f in 'EW' and x not in low and y >= 50)]     # (a shin kicked up behind the hem)
        if bad:
            out.append('MODESTY: her thigh shows over the %s\'s hem at %s' % (iid, bad[:10]))
    return out


def check_feet(name):
    """every bare leg pixel in the rows of her trousers and boots lies inside them; each sole on its boot's sole row"""
    out = []
    w = whole(name)
    legs = np.full((H, W), '.', dtype='<U1')
    arms = np.zeros((H, W), bool)
    for kind, rows, x, y in base_parts(name):
        q = C.compose([(rows, x, y)])
        if kind == 'legs':
            legs = np.where(q != '.', q, legs)
        elif kind.startswith(('front', 'back')):
            arms |= q != '.'
    pants = (w['bottom'] != '.') | (w['shoes'] != '.') | (w['base'] != '.') | arms
    q = (legs != '.') & ~pants & (np.arange(H)[:, None] > 49) & ((legs != 'o') | (split(name)[1] == '.'))
    if q.any():
        out.append('feet: her bare leg past her trousers and boots at %s' % at(q))

    def sole(ch):
        for y in range(H - 1, 50, -1):
            if (ch[y] == 'o').sum() >= 3:
                return y
    if sole(legs) != sole(w['shoes']):
        out.append('feet: the low sole on row %s, her boot\'s on %s' % (sole(legs), sole(w['shoes'])))
    return out


def one_frame(seq):
    """[(k, x, y, before and after, now)]: pixels that change on one frame of the loop and change back"""
    out = []
    n = len(seq)
    for k in range(n):
        a, b, c = seq[k - 1], seq[k], seq[(k + 1) % n]
        for y, x in zip(*np.nonzero((a == c) & (a != b))):
            out.append((k + 1, int(x), int(y), str(a[y, x]), str(b[y, x])))
    return out


def drawing(iid, f, k):
    """the garment's body drawing in the body's own frame (the bob and the sway taken out)"""
    if iid in MF.BODY:
        return C.compose([(C.part(r), x, y) for x, y, r in MF.BODY[iid][f][MF.BODY_OF.get((iid, f), 'LLLLLLLL')[k]]])
    d = MF.BOTTOM[iid]
    ps = [d['legs'][f][d['legs_of'][f][k]], d['waist'][f]]
    return C.compose([(C.part(r), x, y) for x, y, r in (ps[::-1] if iid in MF.HELD else ps)])


def flicker(iid, f):
    """the garment's drawing in the body's own frame: the pixels inside the cloth that change for one frame and change back
    (a lit or shaded edge that moves with its own outline is not one: no outline within a px of it on any of the three)"""
    seq = [drawing(iid, f, k) for k in range(8)]
    out = []
    for p in one_frame(seq):
        k, x, y = p[0] - 1, p[1], p[2]
        if p[3] in 'o.' or p[4] in 'o.' or any(q[y, x - 1] in 'o.' or q[y, x + 1] in 'o.' or q[y + 1, x] in 'o.' or q[y - 1, x] in 'o.'
                                               for q in (seq[k - 1], seq[k], seq[(k + 1) % 8])):
            continue
        out.append(p)
    return out


def check_flicker():
    out = []
    for iid in ITEMS:
        for f in FACINGS:
            cloth = flicker(iid, f)
            if cloth:
                out.append('%s %s flicker: %d cloth px change for one frame only: %s' % (iid, f, len(cloth), cloth[:12]))
    return out


def problems(frames=None):
    out = check_rest()
    for name in frames or FRAMES:
        res = check_zero(name) + check_letters(name)
        if parse(name)[0] != 'idle':
            res += check_feet(name)
        for look in LOOKS:
            for hair in (True, False):                                      # (no hair: what the shortest cut would show)
                res += ['%s%s %s' % (look_name(look), '' if hair else ' (no hair)', r) for r in check_lint(name, look, hair) +
                        check_occlusion(name, look, hair) + check_modesty(name, look, hair=hair)]
        out += ['%s %s' % (name, r) for r in res]
    return out + check_flicker() + check_install()[0]


def check():
    out = problems()
    for r in out:
        print(r)
    if not out:
        print('rest: each garment at rest is its lock, 0 px (%s; S E N W)' % ', '.join(ITEMS))
        print('%d frames: the base under her own costume = her passed frame, 0 px; letters, lint, gaps, occlusion, modesty and feet '
              'clean in %d looks, under her bob and with no hair at all; no cloth pixel flickers' % (len(FRAMES), len(LOOKS)))
    return len(out)


# ---- the install: what these garments change in sheet.py's own (spr/sh/pl)
def own_frames():
    """every installed cell of her own costume: [(tool group or '', (row, col), frame name, her layers)], her layers whole: {base,
    top, bottom, shoes, outer}. A frame these garments draw takes the bare base; any other keeps her head and her hands (its row is
    today's, whole, for every other garment, and her own clothes cover the rest)"""
    if 'own' in _C:
        return _C['own']
    out = []
    for name, cells in SH.install_cells(B).items():
        w = dict(whole(name))
        if name in FRAMES:
            w['base'] = base_layer(name)
        out += [('', c, name, w, split(name)[0]['hair'], split(name)[1]) for c in cells]
    frames, keys = _C['frames'], _C['keys']
    for (tool, f), fr in sorted(SH.tool_lock_frames(B).items()):
        for k, (e, bp, cp) in enumerate(fr):
            nm, ch, sp = SH.lock_split(B, tool, f, k, bp, keys, table(), frames)
            parts = SM.thrust_frame(B, f, k, tool) if nm.startswith('thrust_%s_' % tool) else frames[nm]
            out.append(('_' + tool, (SH.TOOL_ROW[f], k), nm, whole_of(parts, sp, ch, nm), sp['hair'], ch))
    _C['own'] = out
    return out


def check_install():
    """her own costume from the installed layers is her lock in every cell; without her apron it is the same frame's parts without the
    apron (no hole where it hung)"""
    out = []
    n = 0
    dressed = ('base', 'shoes', 'bottom', 'top', 'outer')
    for t, cell, name, w, hr, truth in own_frames():
        n += 1
        hers = lambda a: np.where(hr != '.', hr, a)
        for look, hair, want in ((dressed, True, truth), (dressed[:4], True, hers(w['bare_of_apron'])),
                                 (dressed, False, np.where(hr != '.', w['bare_of_hair'], truth)), (dressed[:4], False, w['bare_of_apron'])):
            ch = np.full((H, W), '.', dtype='<U1')
            for L in look:
                ch = np.where(w[L] != '.', w[L], ch)
            if hair:
                ch = hers(ch)
            d = ch != want
            if d.any():
                out.append('install %s%s %s %s%s: %d px %s' % (name, t, cell, '+'.join(look[1:]), '' if hair else ', no hair', d.sum(), [
                    (x, y, str(ch[y, x]), str(want[y, x])) for x, y in at(d)]))
    return out, n


def item_cells(iid):
    """{(row, col): chars} of a garment's walking sheet: the frames it draws (the breath's two frames her stand held)"""
    out = {}
    for name, cells in SH.install_cells(B).items():
        if name in FRAMES:
            for c in cells:
                out[c] = item_layer(iid, name)
    return out


def item_keys(iid):
    slot, sheet, slots = CF.ITEM_SLOT[iid]
    P = CL.item_pal(iid)
    ks = {}
    for sk, (look, kind, steps) in slots.items():
        ks[sk] = {'look': look, 'kind': kind, 'first': P[[c for c, st in steps.items() if st == 3][0]],
                  'steps': [[P[c], st] for c, st in sorted(steps.items(), key=lambda t: t[1])]}
    return {'keys': ks, 'outline': C.OUTLINE, 'fixed': []}


def put_cells(a, cells, pal, row0=0):
    for (r, c), ch in cells.items():
        a[(r - row0) * H:(r - row0 + 1) * H, c * W:(c + 1) * W] = C.render(ch, pal)


def overlay(outdir):
    """lay these garments over a folder sheet.py has just written her sheets to: her own five layers' cells made whole, and a sheet for
    each garment with its five tool sheets (empty: their rows are today's)"""
    bad, n = check_install()
    if bad:
        raise SystemExit('\n'.join(bad))
    for L in ('base', 'top', 'bottom', 'shoes', 'outer'):
        for t in SH.TOOLS:
            p = os.path.join(outdir, '%s%s_%s.png' % (SH.LAYERS[B][L][0], t, B))
            a = np.array(Image.open(p).convert('RGBA'))
            put_cells(a, {c: w['tall' if L == 'shoes' else L] for tt, c, _, w, _, _ in own_frames() if tt == t}, C.PAL[B] if L != 'base' else CL.base_pal(), 12 if t else 0)
            Image.fromarray(a, 'RGBA').save(p, optimize=True)
            if L == 'base':                                    # her underclothes are drawn whole under the clothes now: colours no
                under = {tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)): h for h in CL.CUR['under'].values()}    # slot recolours
                has = {tuple(int(v) for v in q) for q in a[a[..., 3] > 0][:, :3]}
                js = json.load(open(p[:-3] + 'json'))
                js['fixed'] = sorted(set(js['fixed']) | {h for q, h in under.items() if q in has})
                json.dump(js, open(p[:-3] + 'json', 'w'), separators=(',', ':'), sort_keys=True)
    names = []
    for iid in ITEMS:
        sheet = CF.ITEM_SLOT[iid][1]
        cells = item_cells(iid)
        fr = {}
        for r, c in cells:
            fr[str(r)] = fr.get(str(r), 0) | 1 << c
        for t in SH.TOOLS:
            a = np.zeros(((4 if t else SH.ROWS) * H, SH.COLS * W, 4), np.uint8)
            js = dict(item_keys(iid), frames=fr) if not t else dict(item_keys(iid), rows=[12, 16], frames={})
            if not t:
                put_cells(a, cells, CL.item_pal(iid))
            nm = '%s%s_%s' % (sheet, t, B)
            Image.fromarray(a, 'RGBA').save(os.path.join(outdir, nm + '.png'), optimize=True)
            json.dump(js, open(os.path.join(outdir, nm + '.json'), 'w'), separators=(',', ':'), sort_keys=True)
            names.append(nm)
    print('garments: her costume whole in %d cells (0 px off her locks, no hole under the apron); %d garment sheets' % (n, len(names)))
    return names


def rows():
    """which rows of the sheet the garments draw, and which her own costume has that they don't"""
    mine = sorted({c[0] for c in item_cells(ITEMS[0])})
    hers = {('', c[0]) if not t else (t, c[0]) for t, c, _, _, _, _ in own_frames()}
    nm = lambda t, r: '%s %s' % ((t[1:] or '?', 'NWSE'[r - 12]) if t else SH.ROW_CLIP[r])
    print('drawn: ' + ', '.join(nm('', r) for r in mine))
    print('today\'s, whole (her own costume has them): ' + ', '.join(nm(t, r) for t, r in sorted(hers) if t or r not in mine))


def expect():
    """for test_garments.js: every mix of these garments with her blouse and trousers over her boots, each cell's frame as drawn (RGBA,
    zlib, base64), and the colour each slot is drawn in"""
    import base64
    import zlib
    top1 = {'blouse': 'top', 'boots': 'shoes', 'trousers': 'bottom'}
    out = {'rows': sorted({r for r, _ in item_cells(ITEMS[0])}), 'under': sorted(CL.CUR['under'].values()), 'looks': []}
    cells = {c: nm for t, c, nm, _, _, _ in own_frames() if not t and c[0] in out['rows']}
    for look in LOOKS:
        if 'apron' in look:
            continue
        first = {}
        for n in look:
            if n in ITEMS:
                first.update({k: v['first'] for k, v in item_keys(n)['keys'].items()})
        px = {'%d_%d' % c: base64.b64encode(zlib.compress(look_rgba(nm, look).tobytes())).decode() for c, nm in cells.items()}
        out['looks'].append({'top': look[0], 'bottom': look[1], 'first': first, 'cells': px})
    print(json.dumps(out, separators=(',', ':')))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        sys.exit(1 if check() else 0)
    elif cmd == 'rows':
        rows()
    elif cmd == 'expect':
        expect()
    elif cmd == 'install':
        SH.write(sys.argv[2], B, True)
    elif cmd in ('faults', 'judge'):
        import garment_motion_judge as J
        sys.exit(J.faults() if cmd == 'faults' else J.main(*sys.argv[2:4]))
