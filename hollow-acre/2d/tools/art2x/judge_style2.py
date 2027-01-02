"""Builds judge/style2_r<N>/ for the style-2 sample (style2x.py): TODAY's locked 2x body (with today's 2x hair) beside the NEW
chibi-leaning sample in every facing, the sample's sheets at 1x and 3x, and GIFs of the new walk and axe swing beside today's.
With --ref, also a three-way sheet (today | new | a reference sprite at the same scale) written to the scratchpad only: the
reference image is never put in the repo. Also arms_4x.png: every axe frame of every look at 4x round the arms, labelled
with the arm check (style2x.py check); walk_4x.png: every walk frame of every look and facing at 4x, labelled; and, from
round 4b, <prev>_vs_<round>_3x.png against the previous round's commit; from round 4c, <prev>_vs_<round>_walk_4x.png (every walk
frame, the previous round above this one; at 3x from round 4d), axe_path_3x.png (the axe head's path over the swing, the previous
round beside this one) and skeleton_4x.png (the rig's joints and bones over every walk and axe frame, with the rig check's
verdicts); from round 4d, <prev>_vs_<round>_axe_3x.png (the whole swing of every look, the previous round's strip above this one's);
from round 4e the axe path follows the smear's own swept path onto the strike.
  python3 judge_style2.py <round> [--ref <reference gif> <scratch out png>]"""
import os, sys, shutil, io, subprocess
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
HD = os.path.normpath(os.path.join(HERE, '..', '..', 'spr', 'hd'))
S2 = os.path.join(HERE, 'style2')
BG = (78, 74, 52, 255); DARK = (24, 22, 26, 255); INK = (226, 220, 204, 255)
up = lambda im, k: im.resize((im.width * k, im.height * k), Image.NEAREST)

def label(im, text, h=14):
    out = Image.new('RGBA', (im.width, im.height + h), DARK); out.alpha_composite(im.convert('RGBA'), (0, h))
    ImageDraw.Draw(out).text((3, 2), text, fill=INK); return out

def row(ims, gap=4):
    out = Image.new('RGBA', (sum(i.width for i in ims) + gap * (len(ims) - 1), max(i.height for i in ims)), DARK); x = 0
    for i in ims: out.alpha_composite(i.convert('RGBA'), (x, 0)); x += i.width + gap
    return out

def stack(ims, gap=4):
    out = Image.new('RGBA', (max(i.width for i in ims), sum(i.height for i in ims) + gap * (len(ims) - 1)), DARK); y = 0
    for i in ims: out.alpha_composite(i.convert('RGBA'), (0, y)); y += i.height + gap
    return out

def on_bg(im):
    g = Image.new('RGBA', im.size, BG); g.alpha_composite(im); return g

def today(body):
    """today's locked 2x body with today's 2x hair (Swept on him, the bob draft on her), idle S W N E"""
    sfx = '_f' if body == 'f' else ''
    b = Image.open(os.path.join(HD, f'pl_base{sfx}.png')).convert('RGBA')
    hp = os.path.join(HD, 'pl_hair_short.png') if body == 'm' else os.path.join(HERE, 'drafts_b2', 'pl_hair_bob_f.png')
    h = Image.open(hp).convert('RGBA') if os.path.exists(hp) else None
    out = []
    for R in (10, 9, 8, 11):
        f = b.crop((0, R * 128, 96, R * 128 + 128)).copy()
        if h: f.alpha_composite(h.crop((0, R * 128, 96, R * 128 + 128)))
        out.append(on_bg(f))
    return out

def new(name):
    """the sample's sheet: idle S W N E, then the 8-frame walk W, S, N, E (style2x.COLS)"""
    sh = Image.open(os.path.join(S2, name + '_sheet.png')).convert('RGBA')
    return [on_bg(sh.crop((i * 96, 0, i * 96 + 96, 128))) for i in range(sh.width // 96)]

R1_COMMIT = '3ba0f852'   # round 1 of the sample, the shapes the owner chose

PREV = {'r4b': ('r4', 'a3960b0f', (0, 2, 3)), 'r4c': ('r4b', 'f0cf82ce', ((0, 0), (1, 1), (2, 3), (3, 4), (4, 5))),
        'r4d': ('r4c', '58c761cc', ((0, 0), (1, 1), (3, 2), (4, 3), (5, 4), (6, 5), (7, 7))),
        'r4e': ('r4d', '8fb6d043', ((1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6)))}
# a pass's previous round, its commit, the axe frames to pair (the previous round's frame, this round's: the same moments)

def old_png(commit, fname):
    rel = os.path.relpath(os.path.join(S2, fname), os.path.join(HERE, '..', '..', '..', '..'))
    r = subprocess.run(['git', 'show', f'{commit}:{rel}'], cwd=HERE, capture_output=True)
    return Image.open(io.BytesIO(r.stdout)).convert('RGBA') if r.returncode == 0 else None

def r1_sheet(name, commit=R1_COMMIT):
    """an earlier round's sheet, read from its commit (round 1's by default: later rounds keep its shapes)"""
    sh = old_png(commit, name + '_sheet.png')
    return [on_bg(sh.crop((i * 96, 0, i * 96 + 96, 128))) for i in range(8)]

def prev_vs(J, rnd):
    """the previous round beside this one: idle S and W, and the axe frames this pass changed"""
    prv, commit, axf = PREV[rnd]; rows = []
    for name, txt in (('m_tee_swept', 'him'), ('f_plaid_bob', 'her, plaid'), ('f_crop_bob', 'her, crop')):
        a = r1_sheet(name, commit); b = new(name); pairs = [row([a[0], b[0]], 2), row([a[1], b[1]], 2)]; cap = 'S, W'
        ax_a = old_png(commit, f'{name}_axe_W_sheet.png'); ax_b = Image.open(os.path.join(S2, f'{name}_axe_W_sheet.png')).convert('RGBA')
        if ax_a is not None:
            axf = [(f, f) if isinstance(f, int) else f for f in axf]   # (the previous round's frame, this round's)
            for i, j in axf: pairs.append(row([on_bg(ax_a.crop((i * 96, 0, i * 96 + 96, 128))), on_bg(ax_b.crop((j * 96, 0, j * 96 + 96, 128)))], 2))
            cap += ', axe ' + ', '.join(f'{i}' if i == j else f'{i}>{j}' for i, j in axf) + ' (the same moments)'
        rows.append(label(row(pairs, 12), f'{txt}, each pair {prv} | {rnd}: {cap}'))
    up(stack(rows, 6), 3).save(os.path.join(J, f'{prv}_vs_{rnd}_3x.png'))

def prev_axes(J, rnd):
    """the whole axe swing (W) of every look, the previous round's strip (from its commit) above this round's, at 3x"""
    prv, commit, _ = PREV[rnd]; rows = []
    sys.path.insert(0, HERE); import style2x as S
    for name in ('m_tee_swept', 'f_plaid_bob', 'f_crop_bob'):
        a = old_png(commit, f'{name}_axe_W_sheet.png'); b = Image.open(os.path.join(S2, f'{name}_axe_W_sheet.png')).convert('RGBA')
        ra = row([on_bg(a.crop((i * 96, 0, i * 96 + 96, 128))).crop((0, 16, 96, 124)) for i in range(a.width // 96)], 2)
        rb = row([label(on_bg(b.crop((i * 96, 0, i * 96 + 96, 128))).crop((0, 16, 96, 124)), f'{S.AXE[i]["key"]} {S.AXE_NAMES[i]}', 12)
                  for i in range(b.width // 96)], 2)
        rows.append(label(stack([ra, rb], 4), f'{name} axe W: {prv} (top) | {rnd} (bottom, labelled)'))
    up(stack(rows, 6), 3).save(os.path.join(J, f'{prv}_vs_{rnd}_axe_3x.png'))

def prev_walks(J, rnd):
    """every walk frame of the previous round (from its commit's sheets) above this round's, per look and facing, at 4x (3x from
    round 4d)"""
    prv, commit, _ = PREV[rnd]; rows = []
    for name in ('m_tee_swept', 'f_plaid_bob', 'f_crop_bob'):
        sh = old_png(commit, name + '_sheet.png'); a = [on_bg(sh.crop((i * 96, 0, i * 96 + 96, 128))) for i in range(sh.width // 96)]; b = new(name)
        for j, fac in enumerate('WSNE'):
            c0 = 4 + 8 * j
            ra = row([label(a[c0 + i].crop((16, 34, 80, 124)), f'{i} {PHASE[i % 4]}', 12) for i in range(8)], 2)
            rb = row([b[c0 + i].crop((16, 34, 80, 124)) for i in range(8)], 2)
            rows.append(label(stack([ra, rb], 2), f'{name} {fac}: {prv} (top) | {rnd} (bottom)'))
    k = 3 if rnd >= 'r4d' else 4
    up(stack(rows, 6), k).save(os.path.join(J, f'{prv}_vs_{rnd}_walk_{k}x.png'))

def load_prev_module(commit):
    """the style generator as it was at a commit, imported under its own name (for the previous round's axe path)"""
    import tempfile, importlib
    rel = os.path.relpath(os.path.join(HERE, 'style2x.py'), os.path.join(HERE, '..', '..', '..', '..'))
    src = subprocess.run(['git', 'show', f'{commit}:{rel}'], cwd=HERE, capture_output=True, check=True).stdout
    d = tempfile.mkdtemp(); open(os.path.join(d, f'style2x_{commit}.py'), 'wb').write(src)
    sys.path.insert(0, HERE); sys.path.insert(0, d)
    return importlib.import_module(f'style2x_{commit}')

def axe_path(J, rnd):
    """the axe head's path over the swing (him, W) traced over its frames: the previous round beside this one, so the owner can
    see the swing is one arc up the front and back down it, not a circle round the body"""
    import math
    from PIL import ImageDraw
    sys.path.insert(0, HERE); import style2x as S
    mods = [(rnd, S)]
    if rnd in PREV: mods.insert(0, (PREV[rnd][0], load_prev_module(PREV[rnd][1])))
    k = 3; panels = []
    for tag, M in mods:
        base = Image.new('RGBA', (96, 128), BG); pts = []; keys = []
        for i in range(len(M.AXE)):
            F = M.build('m', 'W', ('axe', i), 'tee_m', 'swept'); im = M.draw('m', 'W', ('axe', i), 'tee_m', 'swept', F)
            if i == 0: base.alpha_composite(M.stump(im))
            else:   # the other frames' axes, faint
                ax = M.render([p for p in F.parts if p.name in M.TOOL_PARTS], [], [], bold=True); a = np.array(ax); a[..., 3] = (a[..., 3] * 0.45).astype(np.uint8)
                base.alpha_composite(Image.fromarray(a, 'RGBA'))
            hm = [p for p in F.parts if p.name == 'axehead'][0].mask; ys, xs = np.nonzero(hm); c = (xs.mean(), ys.mean()); pts.append(c)
            t = M.AXE[i]; g = (t['g'][0] + (F.hox if t.get('rel') else 0), t['g'][1] + (F.hy if t.get('rel') else 0)); ux, uy = t['d']
            keys.append((g, math.atan2(uy, ux), ((c[0] - g[0]) * ux + (c[1] - g[1]) * uy, (c[0] - g[0]) * uy - (c[1] - g[1]) * ux)))
        ang = [math.degrees(math.atan2(t['d'][1], t['d'][0])) for t in M.AXE]
        steps = [((ang[(i + 1) % len(ang)] - ang[i] + 180.0) % 360.0) - 180.0 for i in range(len(ang))]
        curve = []   # between frames: the grip moves straight, the haft turns the short way (as the frames show it), the head rides it;
        # onto a smear frame, the smear's own arc round the shoulders (over the head)
        for i in range(len(keys)):
            (g0, a0, l0), (g1, a1, l1) = keys[i], keys[(i + 1) % len(keys)]; da = math.radians(steps[i])
            j = (i + 1) % len(keys)
            if M.AXE[j].get('smear') and (hasattr(M, 'smear_crescent') or hasattr(M, 'smear_fan')):   # onto a smear: the smear's own path
                Fj = M.build('m', 'W', ('axe', j), 'tee_m', 'swept')
                if isinstance(Fj.smear, dict): arc = list(Fj.smear['path'])   # (round 4e) the head's middle over the swept in-betweens
                else:   # (round 4d) the crescent's arc round the shoulders
                    (pvx, pvy), sa0, sda, r0, r1 = Fj.smear
                    arc = [(pvx + (r0 - 4 + (r1 - r0) * q / 36.0) * math.cos(sa0 + sda * q / 36.0), pvy + (r0 - 4 + (r1 - r0) * q / 36.0) * math.sin(sa0 + sda * q / 36.0)) for q in range(37)]
                nq = len(arc) - 1
                e0 = (pts[i][0] + 0.5 - arc[0][0], pts[i][1] + 0.5 - arc[0][1]); e1 = (pts[j][0] + 0.5 - arc[-1][0], pts[j][1] + 0.5 - arc[-1][1])
                for q, (x, y) in enumerate(arc[:-1]):
                    f = q / nq; curve.append(((x + e0[0] + (e1[0] - e0[0]) * f) * k, (y + e0[1] + (e1[1] - e0[1]) * f) * k))
                continue
            if M.AXE[j].get('smear') and hasattr(M, 'axe_arc'):
                arc = M.axe_arc(M.AXE[i], M.AXE[j], n=36); e0 = (pts[i][0] + 0.5 - arc[0][0], pts[i][1] + 0.5 - arc[0][1])
                e1 = (pts[j][0] + 0.5 - arc[-1][0], pts[j][1] + 0.5 - arc[-1][1])
                for q, (x, y) in enumerate(arc[:-1]):
                    f = q / 36.0; curve.append(((x + e0[0] + (e1[0] - e0[0]) * f) * k, (y + e0[1] + (e1[1] - e0[1]) * f) * k))
                continue
            for q in range(12):
                f = q / 12.0; g = (g0[0] + (g1[0] - g0[0]) * f, g0[1] + (g1[1] - g0[1]) * f); a = a0 + da * f
                l = (l0[0] + (l1[0] - l0[0]) * f, l0[1] + (l1[1] - l0[1]) * f); ux, uy = math.cos(a), math.sin(a)
                curve.append(((g[0] + l[0] * ux + l[1] * uy + 0.5) * k, (g[1] + l[0] * uy - l[1] * ux + 0.5) * k))
        upd, dnd = sum(v for v in steps if v > 0), -sum(v for v in steps if v < 0)
        big = up(base, k); d = ImageDraw.Draw(big)
        P = [((x + 0.5) * k, (y + 0.5) * k) for x, y in pts]
        d.line(curve + [curve[0]], fill=(255, 196, 40, 255), width=3)
        for i, (x, y) in enumerate(P):
            kk = M.AXE[i].get('key', str(i))
            d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(24, 22, 26, 255), outline=(255, 196, 40, 255), width=2); d.text((x - 3 * len(kk), y - 6), kk, fill=INK)
        panels.append(label(big, f'{tag}: the head turns {upd:.0f} up, {dnd:.0f} down', 16))
    out = label(row(panels, 12), "axe head path (him, W): up the front, back down it", 16)
    out.save(os.path.join(J, f'axe_path_{k}x.png'))

PHASE = ['contact', 'down', 'passing', 'up']

def skeleton(J, name='m_tee_swept'):
    """the rig drawn over every walk frame (W E S N) and axe frame (W) of one look at 4x (owner, r4c: "use physics and logic with
    joints"): the bones as lines (orange the near or screen-left limbs, blue the far or screen-right, white the spine and neck),
    the joints as dots, the grips as green rings, a planted foot's ground point as a red bar; each row labelled with the rig
    check's verdict for that clip"""
    sys.path.insert(0, HERE); import style2x as S
    body, outfit, hair = [(b, o, h) for n, b, o, h in S.SETS if n == name][0]
    k = 4; NEAR, FAR, MID, JNT, GRIP, GND = (255, 168, 40, 255), (80, 176, 255, 255), (244, 244, 244, 255), (20, 18, 22, 255), (90, 230, 110, 255), (240, 60, 50, 255)
    rows = []
    for kind, fac, n in [('walk', f, 8) for f in 'WESN'] + [('axe', 'W', len(S.AXE))]:
        Fs, ims, tiles = [], [], []
        for i in range(n):
            F = S.build(body, fac, (kind, i), outfit, hair); im = S.draw(body, fac, (kind, i), outfit, hair, F); Fs.append(F); ims.append(im)
            g = on_bg(S.stump(im) if kind == 'axe' else im); a = np.array(g).astype(float)
            a[..., :3] = a[..., :3] * 0.55 + np.array(BG[:3]) * 0.45; g = up(Image.fromarray(a.astype(np.uint8), 'RGBA'), k); d = ImageDraw.Draw(g)
            R = F.rig; Jn = R['J']; P = lambda q: ((96 - Jn[q][0]) * k if F.mir else Jn[q][0] * k, Jn[q][1] * k)
            near, far = ('n', 'f') if R['view'] == 'side' else ('L', 'R')
            for nm, a_, b_, _ in S.rig_bones(R['view']):
                if a_ in Jn and b_ in Jn:
                    w = nm.split('_')[-1]; col = MID if w == nm else (NEAR if w == near else FAR)
                    d.line([P(a_), P(b_)], fill=col, width=3)
            for q in Jn:
                if q.startswith('gnd_') or q.startswith('heel_') or q.startswith('toe_'): continue
                x, y = P(q); d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=JNT, outline=(MID if '_' not in q else NEAR if q.endswith(near) else FAR), width=2)
            for w, gp in R['grip'].items():
                x, y = ((96 - gp[0]) * k if F.mir else gp[0] * k, gp[1] * k); d.ellipse((x - 7, y - 7, x + 7, y + 7), outline=GRIP, width=2)
            for w, pose in R['contact'].items():
                if not pose: continue
                for q in ((['heel_' + w] if pose in ('heel', 'flat') else []) + (['toe_' + w] if pose in ('toe', 'flat') else []) if R['view'] == 'side' else ['gnd_' + w]):
                    x, y = P(q); d.line([(x - 8, y + 6), (x + 8, y + 6)], fill=GND, width=3)
            tl = S.AXE[i]['key'] if kind == 'axe' else f'{i} {PHASE[i % 4]}'
            tiles.append(label(g.crop((0, 22 * k, 96 * k, 126 * k)), tl, 16))
        verdict = S.rig_check(Fs, ims, body, kind, fac)
        bad = [lb for lb, v, _ in verdict if v == 'FAIL']
        rows.append(label(row(tiles, 6), f'{name} {kind} {fac}: rig check ' + ('PASS (bones, limits' + (', grip' if kind == 'axe' else '') + ', feet, jumps)' if not bad else 'FAIL ' + ', '.join(bad)), 18))
    key = label(Image.new('RGBA', (max(r.width for r in rows), 2), BG), 'orange: the near (side) or screen-left (front) limbs, blue: the far or screen-right; white: spine and neck; dots: joints; green rings: the grips; red bars: a planted foot on the ground', 18)
    stack([key] + rows, 10).save(os.path.join(J, 'skeleton_4x.png'))

def walks(J):
    """every walk frame of every look and facing at 4x, labelled with its phase (frames 4-7 mirror 0-3, the other leg leading)"""
    sys.path.insert(0, HERE); import style2x as S
    rows = []
    for name, body, outfit, hair in S.SETS:
        for fac in 'WSNE':
            tiles = [label(on_bg(S.draw(body, fac, ('walk', i), outfit, hair)).crop((14, 30, 82, 124)), f'{i} {PHASE[i % 4]}', 12) for i in range(8)]
            rows.append(label(row(tiles, 2), f'{name} {fac}: 8 frames at {S.WALK_MS} ms; 0-3 one leg leads, 4-7 the other'))
    up(stack(rows, 4), 4).save(os.path.join(J, 'walk_4x.png'))

def r1_vs(J, rnd):
    rows = []
    for name, txt in (('m_tee_swept', 'him: tee, jeans, Swept'), ('f_plaid_bob', 'her: plaid shirt, jeans, bob'), ('f_crop_bob', 'her: crop top, shorts, bob')):
        a = r1_sheet(name); b = new(name)
        rows.append(label(row([row([a[0], b[0]], 2), row([a[1], b[1]], 2)], 12), f'{txt}:   S: round 1 | {rnd}      W: round 1 | {rnd}'))
    up(stack(rows, 6), 3).save(os.path.join(J, f'r1_vs_{rnd}_3x.png'))

def arms(J):
    """every axe frame of both bodies at 4x round the arms, each labelled with the arm check's verdict for its two arms"""
    sys.path.insert(0, HERE); import style2x as S
    rows = []
    for name, body, outfit, hair in S.SETS:
        tiles = []
        for i in range(len(S.AXE)):
            F = S.build(body, 'W', ('axe', i), outfit, hair); im = S.draw(body, 'W', ('axe', i), outfit, hair, F)
            v = {lb: ok for lb, ok, _ in S.arm_check(F, im)}
            tiles.append(label(on_bg(S.stump(im)).crop((0, 16, 96, 124)), f'{S.AXE[i]["key"]} N:{v["near"]} F:{v["far"]}', 12))
        rows.append(label(row(tiles, 2), f'{name}: axe W, every frame, the arm check per arm, N near and F far (one connected limb, never through the head or body, outlined over it)'))
    up(stack(rows, 6), 4).save(os.path.join(J, 'arms_4x.png'))

def main(rnd, ref=None):
    J = os.path.join(HERE, 'judge', f'style2_{rnd}'); os.makedirs(J, exist_ok=True)
    sets = [('m', 'm_tee_swept', 'him: tee, jeans, Swept'), ('f', 'f_plaid_bob', 'her: plaid shirt, jeans, bob'), ('f', 'f_crop_bob', 'her: crop top, shorts, bob')]
    cmp = []
    for body, name, txt in sets[:2]:
        t = today(body); n = new(name)
        cmp.append(label(row([row(t, 2), row(n[:4], 2)], 12), f'{txt}:  TODAY (locked 1a body, 2x hair) S W N E   |   NEW style 2 S W N E'))
    up(stack(cmp, 8), 2).save(os.path.join(J, 'today_vs_new_2x.png'))
    stack(cmp, 8).save(os.path.join(J, 'today_vs_new_1x.png'))
    shs = [label(row(new(name)[:12], 2), f'{txt}: idle S W N E, then the walk W frames 0-7') for _, name, txt in sets]
    stack(shs, 6).save(os.path.join(J, 'sample_1x.png')); up(stack(shs, 6), 3).save(os.path.join(J, 'sample_3x.png'))
    heads = [label(row([f.crop((14, 26, 82, 104)) for f in new(name)[:4]], 2), txt) for _, name, txt in sets]
    up(stack(heads, 6), 4).save(os.path.join(J, 'heads_4x.png'))
    for _, name, _ in sets:
        a = Image.open(os.path.join(S2, f'{name}_axe_W_sheet.png')).convert('RGBA')
        sys.path.insert(0, HERE); import style2x as S
        cap = 'NEW axe W: ' + ', '.join(f'{t["key"]} {nm}' for t, nm in zip(S.AXE, S.AXE_NAMES)) + '; stump = next square'
        up(label(on_bg(a), cap), 2).save(os.path.join(J, f'{name}_axe_W_2x.png'))
        for g in ('walk_inplace', 'walk_W_game', 'walk_S_game', 'axe_W'):
            if os.path.exists(os.path.join(S2, f'{name}_{g}.gif')): shutil.copy(os.path.join(S2, f'{name}_{g}.gif'), os.path.join(J, f'NEW_{name}_{g}.gif'))
    lock = os.path.join(HERE, 'judge', '1a_lock')
    for b in ('m', 'f'):
        for g in ('walk', 'axe'):
            p = os.path.join(lock, f'{g}_{b}_W.gif')
            if os.path.exists(p): shutil.copy(p, os.path.join(J, f'TODAY_{g}_{b}_W.gif'))
    if rnd != 'r1': r1_vs(J, rnd)
    if rnd in PREV: prev_vs(J, rnd)
    if rnd in PREV and rnd >= 'r4c': prev_walks(J, rnd)
    if rnd in PREV and rnd >= 'r4d': prev_axes(J, rnd)
    arms(J); walks(J); axe_path(J, rnd)
    if rnd >= 'r4c': skeleton(J)
    if ref:
        src, out = ref
        im = Image.open(src); im.seek(0); r = im.convert('RGBA')
        bb = r.getbbox(); r = r.crop(bb)
        r2 = up(r, 2)   # the reference at 1 art px = 1 px is doubled to our 2x density, so heights compare directly
        g = Image.new('RGBA', (96, 128), BG); g.alpha_composite(r2, ((96 - r2.width) // 2, 121 - r2.height))
        t = today('f'); n = new('f_plaid_bob')
        three = row([label(t[0], 'today'), label(n[0], 'new'), label(g, 'ref (scratch only)')], 8)
        up(three, 3).save(out)
    print('wrote', J)

if __name__ == '__main__':
    rnd = sys.argv[1] if len(sys.argv) > 1 else 'r1'
    ref = (sys.argv[sys.argv.index('--ref') + 1], sys.argv[sys.argv.index('--ref') + 2]) if '--ref' in sys.argv else None
    main(rnd, ref)
