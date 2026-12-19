#!/usr/bin/env python3
"""sample.py: compose the reset sample's frames from the hand-typed parts and write the judge files.

    python3 -I sample.py frames <outdir>          every frame as PNG (1x) plus strips, 4x zooms, grey, night, GIFs
    python3 -I sample.py check                    lint every frame (silhouette pixels, colours) and the motion rules

Frames (today's 1x player format: 48x64, anchor 24,60; the walk is today's 8-frame cycle, sheet columns 1-8):
    idle S W N E; walk S 1-8; walk E 1-8, for her ('f') and him ('m').
Composition only pastes hand-typed parts at hand-chosen offsets (the body's bob per frame); it draws nothing itself.
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import core as C
import grids_shared as G
import grids_f, grids_m

BODIES = {'f': grids_f, 'm': grids_m}


def own(m, name):
    """round 20 (the form-below-the-neck drill on him): a body may type its own copy of a shared part under the same
    name (an arm pose table, a leg set); without one it uses the shared part. Her parts all stay shared (locked)"""
    v = getattr(m, name, None)
    return v if v is not None else getattr(G, name)


def P(spec):
    x0, y0, rows = spec
    return C.part(rows), x0, y0


def layer(rows, x0, y0):
    return (rows if isinstance(rows, list) else C.part(rows)), x0, y0


def idle_S(b):
    m = BODIES[b]
    arms = [layer(arm(m, n), x, y) for n, x, y in m.IDLE_ARMS_S]      # round 5: the relaxed pose
    # round 18: a body may type its own idle S legs (his jeans' lit front edges)
    return [layer(getattr(m, 'LEGS_S_EASY', G.LEGS_S_EASY), 17, 48), P(m.TORSO_S)] + extra(m, 'S') + arms + neck(m) + [P(m.HEAD_S)] + hat(m, 'S')


def extra(m, facing, dx=0, dy=0):
    """the body's third layer for this facing where it has one (her apron), moved with the hips"""
    g = getattr(m, 'APRON_' + facing, None)
    return [layer(g[2], g[0] + dx, g[1] + dy)] if g else []


def rows_at(rows, a, b, x0, y0):
    """rows a..b-1 of a hand-typed part, pasted at the part's own place plus an offset (the hand-typed pixels unchanged)"""
    r = rows if isinstance(rows, list) else C.part(rows)
    return r[a:b], x0, y0 + a


def walk_S(b, k):
    m = BODIES[b]
    xl, xr = m.ARM_X['S']
    dy = G.BOB[k]
    al, ar = G.ARMS_S[k]
    sx = G.SWAY_S[k]
    tx, ty, tr = m.TORSO_S
    hx, hy, hrows = head_walk(m, 'S', k)
    # round 5 (critic: the shoulders and hips do not sway against each other): the shoulders, arms and head sway sx toward
    # the planted leg while the hips (the belt and hip rows, the apron, the thighs) sway the other way; the waist between
    # them stays, so each seam steps one px (a lean, never a two-px break)
    legs = C.part(own(m, 'LEGS_S')[k])
    return [rows_at(legs, 0, 5, 17 - sx, 48), rows_at(legs, 5, len(legs), 17, 48),
            rows_at(tr, 0, 6, tx + sx, ty + dy), rows_at(tr, 6, 10, tx, ty + dy), rows_at(tr, 10, 12, tx - sx, ty + dy)] + \
        extra(m, 'S', -sx, dy) + \
        [layer(arm(m, 'ARM_SL', al), xl + G.ARM_SL_DX.get(al, 0) + sx, 37 + dy),
         layer(arm(m, 'ARM_SR', ar), xr + G.ARM_SR_DX.get(ar, 0) + sx, 37 + dy)] + neck(m, sx, dy, HEM_LAG[k]) + \
        [layer(hrows, hx + sx, hy + dy)] + hat(m, 'S', sx, dy, HEM_LAG[k])


def hat(m, facing, dx=0, dy=0, lag=0):
    """round 14: his hat is its own hand-typed part pasted over the head. Round 15 (critic: the whole hat dipping read as a
    loose hat jumping): it moves with the skull; on the lag frames its brim-tip variant (HAT_<facing>_LAG) replaces it"""
    g = getattr(m, 'HAT_' + facing, None)
    if g and lag:
        g = getattr(m, 'HAT_%s_LAG' % facing, g)
    return [layer(g[2], g[0] + dx, g[1] + dy)] if g else []


def neck(m, dx=0, dy=0, lag=0):
    """round 16: his neckerchief (knot and tail) over the shirt facing S, its tail trailing on the lag frames"""
    g = getattr(m, 'NECK_S_LAG' if lag else 'NECK_S', None)
    return [layer(g[2], g[0] + dx, g[1] + dy)] if g else []


def arm(m, name, pose=None):
    """a shared arm part; round 15 (critic: his sleeves speckled): where the body types its own sleeve rows (SLEEVES,
    keyed by the part's name, or (name, pose) for a walk pose) they replace the part's top rows, the hand unchanged"""
    mine = getattr(m, name, None)
    base = mine if mine is not None else getattr(G, name)
    rows = C.part(base[pose] if pose else base)
    if mine is not None:     # round 20: a body's own whole arm, typed whole (no sleeve rows over it)
        return rows
    sl = getattr(m, 'SLEEVES', G.SLEEVES).get((name, pose) if pose else name)
    if sl:
        top = C.part(sl)
        assert len(top[0]) == len(rows[0]), (name, pose)
        rows = top + rows[len(top):]
    return rows


def idle_E(b):
    m = BODIES[b]
    # round 9: the relaxed side idle (the near hand on the hip, the weight on the far leg)
    ef, efx = own(m, 'ARM_EF'), own(m, 'ARM_EF_X')
    return [layer(ef['mid'], efx['mid'], 38), layer(own(m, 'LEGS_E_REST'), 14, 48), P(m.TORSO_E)] + extra(m, 'E') + \
        extra(m, 'E_PANEL') + \
        [layer(own(m, 'ARM_EN_REST'), *getattr(m, 'ARM_EN_REST_AT', (17, 38))), P(m.HEAD_E)] + hat(m, 'E')


def walk_E(b, k):
    m = BODIES[b]
    dy = G.BOB[k]
    near, far = own(m, 'ARMS_E')[k]
    en, enx, ef, efx = own(m, 'ARM_EN'), own(m, 'ARM_EN_X'), own(m, 'ARM_EF'), own(m, 'ARM_EF_X')
    tx, ty, tr = m.TORSO_E
    hx, hy, hrows = head_walk(m, 'E', k)
    # round 6 (critic: a fixed tan box at the hip in all 8 frames read as a holster): the apron's front panel lags the near
    # thigh by a frame; the waistband and the bow hold
    apron = extra(m, 'E', 0, dy) + extra(m, 'E_PANEL', APRON_LAG_E[k], dy)
    # round 17 (measured: Sun Haven's far arm never shows behind the body side on; at most its hand peeks in front of the
    # chest a step darker): the far arm is pasted only on its forward swing; swung back it stays hidden behind the torso
    farm = [] if far.startswith('back') else [layer(ef[far], efx[far], 38 + dy)]
    return farm + [layer(own(m, 'LEGS_E')[k], 14, 48), layer(tr, tx, ty + dy)] + \
        apron + [layer(en[near], enx[near], 38 + dy), layer(hrows, hx, hy + dy)] + hat(m, 'E', 0, dy, HEM_LAG_E[k])


APRON_LAG_E = [0, 1, 1, 0, 0, -1, -1, 0]


def frames(b):
    """name -> layer list, in sheet order"""
    m = BODIES[b]
    out = {'idle_S': idle_S(b)}
    for k in range(8):
        out['walk_S_%d' % (k + 1)] = walk_S(b, k)
    out['idle_E'] = idle_E(b)
    for k in range(8):
        out['walk_E_%d' % (k + 1)] = walk_E(b, k)
    for f in ('N', 'W'):
        out['idle_' + f] = idle_NW(b, f)
    out.update(frames_b1b2(b))
    return out


# ---- P1 B1 and B2 (P1_ROLLOUT §3.1): idle frames 1-3 (today's: 1 and 2 the breath, 3 the blink; facing N frame 3 is
# frame 0) and walk N and walk W frames 1-8. A body draws them only once it types their parts (her: grids_f.BREATH,
# BLINK, LEGS_N, LEGS_W, ARM_WN_WALK); until then its sheets keep today's art there (the loader's fallback)
def frames_b1b2(b):
    m = BODIES[b]
    out = {}
    if getattr(m, 'BREATH', None):
        for f in 'SWNE':
            for k in (1, 2, 3):
                out['idle_%s_%d' % (f, k)] = idle_more(b, f, k)
    if getattr(m, 'LEGS_N', None):
        for k in range(8):
            out['walk_N_%d' % (k + 1)] = walk_N(b, k)
    if getattr(m, 'LEGS_W', None):
        for k in range(8):
            out['walk_W_%d' % (k + 1)] = walk_W(b, k)
    return out


SWAY_N = [-s for s in G.SWAY_S]     # from behind the planted leg is on the other side of the screen


def walk_N(b, k):
    """walk N frame k (0-7), from behind, on walk S's own timing (BOB, HEM_LAG) and its arm table: from behind the arm
    swung back comes toward the camera, so it takes the S part that swings toward the camera (fwd) and the arm swung
    forward the one that swings away (back); with her right arm now on the screen's right, the two swaps cancel and the
    screen layout of the arms is walk S's own (ARMS_S). The legs are her own N drawings (LEGS_N): the leading foot lands
    high (away from the camera) and is carried DOWN the frame as the body walks up the screen, so the ground track holds
    it; the shoulders and hips sway as in walk S, mirrored (SWAY_N)"""
    m = BODIES[b]
    xl, xr = m.ARM_X['S']
    dy = G.BOB[k]
    al, ar = G.ARMS_S[k]
    sx = SWAY_N[k]
    tx, ty, tr = m.TORSO_N
    hx, hy, hrows = head_walk(m, 'N', k)
    legs = C.part(m.LEGS_N[k])
    return [rows_at(legs, 0, 5, 17 - sx, 48), rows_at(legs, 5, len(legs), 17, 48),
            rows_at(tr, 0, 6, tx + sx, ty + dy), rows_at(tr, 6, 10, tx, ty + dy), rows_at(tr, 10, 12, tx - sx, ty + dy)] + \
        extra(m, 'N', -sx, dy) + \
        [layer(arm_n(m, 'L', al), xl + G.ARM_SL_DX.get(al, 0) + sx, 37 + dy),
         layer(arm_n(m, 'R', ar), xr + G.ARM_SR_DX.get(ar, 0) + sx, 37 + dy)] + \
        [layer(hrows, hx + sx, hy + dy)]


def arm_n(m, side, pose):
    """walk N's arm: the body's own back-view pose (ARM_NL / ARM_NR: the hand at the side of the hip, round 1's critic)
    where it types one, else walk S's (ARM_SL / ARM_SR)"""
    own_n = getattr(m, 'ARM_N' + side, {}).get(pose)
    return C.part(own_n) if own_n else arm(m, 'ARM_S' + side, pose)


def walk_W(b, k):
    """walk W frame k (0-7): walk E's motion mirrored and lit again from the top left of the screen (the light does not
    turn with her): her own W legs and near arm (LEGS_W, ARM_WN_WALK, drafted over E mirrored, then each part's light
    put back on its screen-left side and its one-sided shapes redrawn), the far arm a step darker and shown only on its
    forward swing (as walk E), the torso, apron and head the locked W parts (the knot at the throat, the bow at the back,
    her long side and its flick), the apron's panel lagging the near thigh the other way (APRON_LAG_E mirrored)"""
    m = BODIES[b]
    dy = G.BOB[k]
    near, far = own(m, 'ARMS_E')[k]
    wn, wf = m.ARM_WN_WALK, m.ARM_WF_WALK
    tx, ty, tr = m.TORSO_W
    hx, hy, hrows = head_walk(m, 'W', k)
    apron = extra(m, 'W', 0, dy) + extra(m, 'W_PANEL', -APRON_LAG_E[k], dy)
    farm = [] if far.startswith('back') else [layer(wf[far][2], wf[far][0], wf[far][1] + dy)]
    return farm + [layer(m.LEGS_W[k], 14, 48), layer(tr, tx, ty + dy)] + apron + \
        [layer(wn[near][2], wn[near][0], wn[near][1] + dy), layer(hrows, hx, hy + dy)]


def idle_rest(b, f):
    return {'S': idle_S, 'E': idle_E}[f](b) if f in 'SE' else idle_NW(b, f)


def idle_more(b, f, k):
    """idle frame k of facing f. The breath (k 1 and 2, today's one breath pose held two frames) is an exhale: the
    head, the chest, the shoulders and the arms settle 1 px together on k 1 and the torso folds one waist row away
    (BREATH[f]['cut'], or the body's own typed breath torso, BREATH[f]['torso'], where the chest outline moves too), so
    the hips, the apron and the legs hold. The small parts come late (Sun Haven's breath strips, measured; round 1's
    critic): on k 1 the hair's lower ends hold their place (the head's HEM_<F>_BR variant) and the hands go down with the
    arms; on k 2 the ends have dropped the row and the free hand flares 1 px out. k 3 is the rest pose with the eyes
    shut (BLINK); facing N, today's frame 3 is frame 0"""
    m = BODIES[b]
    if k == 3:
        g = m.BLINK.get(f)
        return idle_rest(b, f) + ([layer(g[2], g[0], g[1])] if g else [])
    br = m.BREATH[f]
    tx, ty, tr = getattr(m, 'TORSO_' + f)
    if 'torso' in br:
        torso = [P(br['torso'])]
    else:
        # the rows under the cut hold; the cut row is folded away; the rows above it settle 1 px
        cut = br['cut']
        torso = [rows_at(tr, cut + 1, len(C.part(tr)), tx, ty), rows_at(tr, 0, cut, tx, ty + 1)]
    hx, hy, hr = head_rows(m, f, k == 1, 'BR')
    head = [layer(hr, hx, hy + 1)]

    def arm_br(name, x, y, rows=None):
        """an idle arm, settled 1 px with the shoulder; on k 2, where the body types a breath variant of it (the free
        hand flared out), that whole part at its own offset"""
        sw = br.get('arms', {}).get(name) if k == 2 else None
        if sw:
            return layer(getattr(m, sw[0]), x + sw[1], y + 1)
        return layer(rows if rows is not None else arm(m, name), x, y + 1)

    if f == 'S':
        return [layer(getattr(m, 'LEGS_S_EASY', G.LEGS_S_EASY), 17, 48)] + torso + extra(m, 'S') + \
            [arm_br(n, x, y) for n, x, y in m.IDLE_ARMS_S] + head
    if f == 'E':
        ef, efx = own(m, 'ARM_EF'), own(m, 'ARM_EF_X')
        return [arm_br('ARM_EF', efx['mid'], 38, C.part(ef['mid'])), layer(own(m, 'LEGS_E_REST'), 14, 48)] + torso + \
            extra(m, 'E') + extra(m, 'E_PANEL') + \
            [arm_br('ARM_EN_REST', *getattr(m, 'ARM_EN_REST_AT', (17, 38)), C.part(own(m, 'ARM_EN_REST')))] + head
    # N and W: the body's own idle list (idle_NW), its torso, arms and head moved
    out = []
    rest = idle_NW(b, f)
    for g, L in zip(getattr(m, 'IDLE_' + f), rest):
        if g is getattr(m, 'TORSO_' + f):
            out += torso
        elif g is getattr(m, 'HEAD_' + f):
            out += head
        elif isinstance(g[0], str):
            out.append(arm_br(g[0], g[1], g[2], L[0]))
        else:
            out.append(L)
    return out


def idle_NW(b, f):
    """IDLE_N / IDLE_W lists: (x, y, None) = this facing's shared legs; ('NAME', x, y) = a shared part (the arm's
    hanging pose); a (x0, y0, rows) grid = the body's own part"""
    out = []
    for g in getattr(BODIES[b], 'IDLE_' + f):
        if g[2] is None:
            out.append(layer(own(BODIES[b], 'LEGS_%s_IDLE' % f), g[0], g[1]))
        elif isinstance(g[0], str):
            mine = getattr(BODIES[b], g[0], None)
            obj = mine if mine is not None else getattr(G, g[0])
            rows = C.part(obj['mid'] if isinstance(obj, dict) else obj)
            # round 19 (critic: his sleeves grey tubes): a body that types its own sleeve table (him) uses it here too;
            # round 20: a body's own whole arm part takes no sleeve rows over it
            sl = getattr(BODIES[b], 'SLEEVES', {}).get(g[0]) if mine is None else None
            if sl:
                top = C.part(sl)
                rows = top + rows[len(top):]
            out.append(layer(rows, g[1], g[2]))
        else:
            out.append(P(g))
    return out


HEM_LAG = [0, 0, 1, 1, 0, 0, 1, 1]     # 1: the hem's lagging variant; round 13: frames 3-4 and 7-8 in every facing
# round 12 (critic: the hair rigid through all 8 walk E frames): facing E the trailing tip lags too
HEM_LAG_E = HEM_LAG
# round 14 (critic: a 1 px tip lift is lost in the body's bob; it moved WITH the head): on frames 3-4 and 7-8 the head
# rises (BOB +1 on frame 2, 0 on 3, -1 on 4), so a lag holds the tips DOWN against it: her flick tips drop 2 px
# (HEM_*_LAG). Round 15: his hat stays on the skull and only its brim tips drop (grids_m.HAT_*_LAG)


def head_walk(m, facing, k):
    """the head's rows for walk frame k: the body's own head, with the hem's lagging variant where the body has one"""
    return head_rows(m, facing, (HEM_LAG_E if facing in 'EW' else HEM_LAG)[k])


def head_rows(m, facing, lag, kind='LAG'):
    """the head part at rest, or with its hem's lagging variant: HEM_<F>_LAG (the walk's) or HEM_<F>_BR (the breath's
    held ends) replaces the head's last rows; a (first row, rows) pair replaces the rows from that row on and may run
    longer than the head (a tip that hangs below the head part's last row)"""
    x0, y0, rows = getattr(m, 'HEAD_' + facing)
    rows = C.part(rows)
    hem = getattr(m, 'HEM_%s_%s' % (facing, kind), None)
    if hem and lag:
        if isinstance(hem, tuple):
            h = C.part(hem[1])
            assert len(h[0]) == len(rows[0]), facing
            rows = rows[:hem[0]] + h
        else:
            h = C.part(hem)
            rows = rows[:len(rows) - len(h)] + h
    return x0, y0, rows


def chars_of(layers):
    return C.compose(layers)


def build(b):
    return {n: chars_of(L) for n, L in frames(b).items()}


def check():
    bad = 0
    for b in BODIES:
        fr = build(b)
        allc = set()
        for n, ch in fr.items():
            pr = C.lint(ch)
            allc |= set(C.colours(ch, C.PAL[b]))
            if pr:
                bad += 1
                print(b, n, 'edge', [(x, y, c) for _, x, y, c in pr][:12])
            ys, xs = np.nonzero(ch != '.')
            if ys.max() > 63 or ys.min() < 0:
                print(b, n, 'out of frame')
        print(b, 'frames', len(fr), 'colours (all frames)', len(allc))
    return bad


def gif(frames_rgba, path, ms=110, scale=4, bg=(58, 56, 62)):
    ims = []
    for a in frames_rgba:
        im = Image.new('RGB', (a.shape[1], a.shape[0]), bg)
        im.paste(Image.fromarray(a, 'RGBA'), (0, 0), Image.fromarray(a, 'RGBA'))
        ims.append(im.resize((im.width * scale, im.height * scale), Image.NEAREST))
    ims[0].save(path, save_all=True, append_images=ims[1:], duration=ms, loop=0, disposal=2)


def write(outdir):
    os.makedirs(outdir, exist_ok=True)
    for b in BODIES:
        fr = build(b)
        rgba = {n: C.render(ch, C.PAL[b]) for n, ch in fr.items()}
        for n, a in rgba.items():
            C.save(a, os.path.join(outdir, '%s_%s.png' % (b, n)))
        for f in ('S', 'E'):
            walk = [rgba['walk_%s_%d' % (f, k + 1)] for k in range(8)]
            C.sheet([rgba['idle_' + f]] + walk, 9).save(os.path.join(outdir, '%s_walk_%s_strip_1x.png' % (b, f)))
            C.sheet([rgba['idle_' + f]] + walk, 9, scale=4).save(os.path.join(outdir, '%s_walk_%s_strip_4x.png' % (b, f)))
            gif(walk, os.path.join(outdir, '%s_walk_%s.gif' % (b, f)))


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        sys.exit(1 if check() else 0)
    elif sys.argv[1] == 'frames':
        write(sys.argv[2])
