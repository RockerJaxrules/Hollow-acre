"""Builds judge/style2_r<N>/ for the style-2 sample (style2x.py): TODAY's locked 2x body (with today's 2x hair) beside the NEW
chibi-leaning sample in every facing, the sample's sheets at 1x and 3x, and GIFs of the new walk and axe swing beside today's.
With --ref, also a three-way sheet (today | new | a reference sprite at the same scale) written to the scratchpad only: the
reference image is never put in the repo. Also arms_4x.png: every axe frame of every look at 4x round the arms, labelled
with the arm check (style2x.py check); walk_4x.png: every walk frame of every look and facing at 4x, labelled; and, from
round 4b, <prev>_vs_<round>_3x.png against the previous round's commit.
  python3 judge_style2.py <round> [--ref <reference gif> <scratch out png>]"""
import os, sys, shutil, io, subprocess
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

PREV = {'r4b': ('r4', 'a3960b0f')}   # a pass's previous round and its commit

def old_png(commit, fname):
    rel = os.path.relpath(os.path.join(S2, fname), os.path.join(HERE, '..', '..', '..', '..'))
    r = subprocess.run(['git', 'show', f'{commit}:{rel}'], cwd=HERE, capture_output=True)
    return Image.open(io.BytesIO(r.stdout)).convert('RGBA') if r.returncode == 0 else None

def r1_sheet(name, commit=R1_COMMIT):
    """an earlier round's sheet, read from its commit (round 1's by default: later rounds keep its shapes)"""
    sh = old_png(commit, name + '_sheet.png')
    return [on_bg(sh.crop((i * 96, 0, i * 96 + 96, 128))) for i in range(8)]

def prev_vs(J, rnd):
    """the previous round beside this one: idle S and W, and the axe frames this pass touched (0 ready, 2 wind-up, 3 pass)"""
    prv, commit = PREV[rnd]; rows = []
    for name, txt in (('m_tee_swept', 'him'), ('f_plaid_bob', 'her, plaid'), ('f_crop_bob', 'her, crop')):
        a = r1_sheet(name, commit); b = new(name); pairs = [row([a[0], b[0]], 2), row([a[1], b[1]], 2)]; cap = 'S, W'
        ax_a = old_png(commit, f'{name}_axe_W_sheet.png'); ax_b = Image.open(os.path.join(S2, f'{name}_axe_W_sheet.png')).convert('RGBA')
        if ax_a is not None:
            for i in (0, 2, 3): pairs.append(row([on_bg(ax_a.crop((i * 96, 0, i * 96 + 96, 128))), on_bg(ax_b.crop((i * 96, 0, i * 96 + 96, 128)))], 2))
            cap += ', axe 0, 2, 3'
        rows.append(label(row(pairs, 12), f'{txt}, each pair {prv} | {rnd}: {cap}'))
    up(stack(rows, 6), 3).save(os.path.join(J, f'{prv}_vs_{rnd}_3x.png'))

PHASE = ['contact', 'down', 'passing', 'up']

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
            tiles.append(label(on_bg(S.stump(im)).crop((0, 16, 96, 124)), f'{i} N:{v["near"]} F:{v["far"]}', 12))
        rows.append(label(row(tiles, 2), f'{name}: axe W 0-6, the arm check per arm, N near and F far (one connected limb, never through the head or body, outlined over it)'))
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
        up(label(on_bg(a), 'NEW axe W 0-6: ready, back, wind-up (held 170), pass, fall, impact (hit, held 150), recover; stump = next square'), 2).save(os.path.join(J, f'{name}_axe_W_2x.png'))
        for g in ('walk_inplace', 'walk_W_game', 'walk_S_game', 'axe_W'):
            if os.path.exists(os.path.join(S2, f'{name}_{g}.gif')): shutil.copy(os.path.join(S2, f'{name}_{g}.gif'), os.path.join(J, f'NEW_{name}_{g}.gif'))
    lock = os.path.join(HERE, 'judge', '1a_lock')
    for b in ('m', 'f'):
        for g in ('walk', 'axe'):
            p = os.path.join(lock, f'{g}_{b}_W.gif')
            if os.path.exists(p): shutil.copy(p, os.path.join(J, f'TODAY_{g}_{b}_W.gif'))
    if rnd != 'r1': r1_vs(J, rnd)
    if rnd in PREV: prev_vs(J, rnd)
    arms(J); walks(J)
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
