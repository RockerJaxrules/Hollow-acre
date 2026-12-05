"""The style 2 player for the game: the v2 sheets (PIPELINE.md section 10), drawn with style2x.py's rig and checks.

Rollout phase P1, the bodies: the male and female base bodies (bald, in the base's plain undershirt and shorts, barefoot) in
the character maker's slot colours, so its skin, eye and brow dyes, gloves and socks still work:
  - skin in the skin slot's ramp; the hands in the hand slot; a band at each wrist in the wrist slot; down each leg below the
    shorts the knee, shin and ankle slots (socks recolour those); the feet in the skin slot (as the 1a bodies);
  - the irises in the eye slot, the brows in the brow slot, the mouth line in the skin's shadow step and the nose in its mid
    step; the lash line, the whites and the glints fixed (as today);
  - the undershirt and shorts in the base's fixed greys (not a slot);
  - her blush is left to the blush face item, which recolours with the skin.
Every clip is drawn in all four facings, S W N E; E is lit on its own, never a flipped W.

  python3 pl2x.py                 -> spr/hd/pl2_base_{m,f}.png and spr/hd/pl2.json (the clips drawn so far), then
                                     judge/pl2_p1a/: per clip S W N E side by side (sheets and GIFs), dressed previews in
                                     the sample looks, a dye test, and the checks
  python3 pl2x.py check           the checks only (style2x's on the drawn clips, every facing) and the colour audit
"""
import os, sys, json, math
import numpy as np
from PIL import Image, ImageDraw
import style2x as S
import player2x as X2
from player2x import H, W, PX, PY, RAMPS, MAT_ID, MAT_NAME, FACE, CAP, seg_param
import hd_index as HI

HERE = os.path.dirname(os.path.abspath(__file__))
D2 = os.path.normpath(os.path.join(HERE, '..', '..'))
HD = os.path.join(D2, 'spr', 'hd')
JUDGE = os.path.join(HERE, 'judge', 'pl2_p1a')

# ---------------------------------------------------------------- the clip table (PIPELINE.md 10.2), the one source of truth
FACINGS = ['S', 'W', 'N', 'E']
GROUPS = {'move': ['idle', 'walk', 'run', 'reach', 'hurt', 'sit', 'spellcast'], 'axe': ['axe'], 'pick': ['pick'], 'hoe': ['hoe'],
          'can': ['can'], 'rod': ['rod'], 'strike': ['strike']}
CLIPS = {
    'idle': dict(n=4, ms=[300] * 4, loop=True, blink=3),
    'walk': dict(n=8, ms=[100] * 8, loop=True),
    'run': dict(n=6, ms=[85] * 6, loop=True),
    'reach': dict(n=6, ms=[90, 110, 120, 140, 110, 90], hit=3),
    'hurt': dict(n=4, ms=[80, 120, 160, 140], hold=2),
    'sit': dict(n=4, ms=[500] * 4, loop=True, blink=3),
    'spellcast': dict(n=6, ms=[110] * 6, hold=5),
    'axe': dict(n=8, ms=[100, 110, 160, 60, 50, 150, 90, 120], hit=5, smear=[4], fx=[5, 6], jolt=[5], tool=True),
    'pick': dict(n=8, ms=[100, 110, 160, 60, 50, 150, 90, 120], hit=5, smear=[4], fx=[5, 6], jolt=[5], tool=True),
    'hoe': dict(n=7, ms=[90, 110, 120, 60, 50, 140, 110], hit=5, smear=[4], fx=[5, 6], tool=True),
    'can': dict(n=5, ms=[120, 160, 160, 160, 120], pour=[1, 2, 3], tool=True),
    'rod': dict(n=9, ms=[200, 120, 120, 140, 70, 160, 400, 110, 90], tool=True,
                phases={'ready': [0], 'power': [1, 2, 3], 'cast': [4, 5], 'wait': [6], 'bite': [7, 6], 'reel': [8, 7]}),
    'strike': dict(n=6, ms=[80, 140, 50, 40, 140, 110], hit=4, smear=[3], tool=True),
}
for g, cl in GROUPS.items():
    for i, c in enumerate(cl): CLIPS[c].update(group=g, row=4 * i)
TARGET = {'axe': {'S': [48, 138.5], 'W': [16, 107.5], 'N': [48, 74.5], 'E': [80, 107.5]}}
DRAWN = ['idle', 'walk', 'run']   # the clips this phase has drawn (batch 1)
BODIES = ('m', 'f')

# ---------------------------------------------------------------- the slot colours (as the character maker builds them)
SLOT = {n: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) for n, h in HI._slots()}
hexc = lambda c: '#%02x%02x%02x' % tuple(c)
def slot_fill(n): return [hexc(c) for c in HI.ramp(SLOT[n])]                  # deep, shadow, mid, base, light
def slot_out(n): return [hexc(HI.outline(c)) for c in HI.ramp(SLOT[n])]
def style_ramp(n):
    """STANDARD's 6 steps (outline, deep, shadow, base, light, highlight) on a slot's ramp, as the 1a bodies map skin: the
    outline is the base step's outline; style 2's deep is the slot's shadow, its shadow the slot's mid (style 2's darkest skin
    step is a warm mid-dark, not the slot's near-black deep)"""
    f, o = slot_fill(n), slot_out(n)
    return [o[3], f[1], f[2], f[3], f[4], f[4]]

def setup():
    """switch style2x's materials to the slot colours (this process only; the style sample keeps its own)"""
    RAMPS['s2_skin'] = style_ramp('skin')
    for n in ('hand', 'wrist', 'knee', 'shin', 'ankle'):
        RAMPS['skin_' + n] = style_ramp(n)
    RAMPS['undl'] = ['#1a1520', '#3a3348', '#51495e', '#6e6a72', '#8c8884', '#8c8884']    # the base's undershirt: today's greys
    RAMPS['undl2'] = ['#130f18', '#262032', '#352e42', '#48444e', '#5e5a5c', '#5e5a5c']   # and shorts
    for k in ('skin_hand', 'skin_wrist', 'skin_knee', 'skin_shin', 'skin_ankle', 'undl', 'undl2'):
        if k not in MAT_ID: MAT_ID[k] = len(MAT_NAME); MAT_NAME.append(k)
        CAP[k] = 4
    X2.FLOOR.update({'undl': 2, 'undl2': 2})
    X2.MINCL.update({'skin_hand': 3, 'skin_wrist': 3, 'skin_knee': 3, 'skin_shin': 3, 'skin_ankle': 3, 'undl': 5, 'undl2': 5})
    e, b, sk = slot_fill('eye'), slot_fill('brow'), slot_fill('skin')
    FACE.update({'f1': e[1], 'f2': e[3], 'f3': e[4], 'm1': e[1], 'm2': e[3], 'm3': e[4], 'P': e[0],   # the irises: the eye slot
                 'l': b[0],                                                                            # the brows: the brow slot
                 'r': sk[1], 'R': sk[2], 'n': sk[2]})                                                  # mouth, lip, nose: skin
    S.BLUSH = False
    S.OUTLINE_COLS.update(X2.hx(v[0]) for v in RAMPS.values())   # the arm check's outline test knows the slot ramps' outlines
    for b_ in BODIES:
        S.OUTFITS['base_' + b_] = dict(top='undl', kind='tee', hem=96.6, sleeve=0.36, bottom='undl2', bot='short', shoes='s2_skin',
                                       sole='s2_skin', bare=True, belt=None, bust_w=0.0 if b_ == 'f' else 0.7)
        # (P1 critic: her grey undershirt's bust domes lit as pale blobs, camouflage; the form stays in the silhouette and the
        # chest's lower fold, the light is the chest's one shape, as his tee)
FIXED = ['#1a0a0c', '#f4eee4', '#cfc4b8', '#ffffff']   # the lash line, the whites, their shade, the glints (S.FACE L W w G)

def mat_on(base, rules):
    """a part's material with some of its skin pixels moved to the hand, wrist or leg slots"""
    def f(m):
        out = base(m) if callable(base) else np.where(m, MAT_ID[base], -1)
        sk = out == MAT_ID['s2_skin']
        for mk, mt in rules: out = np.where(sk & mk, MAT_ID[mt], out)
        return out
    return f

def slotify(F):
    """the hands in the hand slot, a wrist band, and the knee, shin and ankle bands down the bare legs (1a's lengths)"""
    J = F.rig['J']; X = F.X
    for p in F.parts:
        if p.name.startswith('hand'):
            p.mat = mat_on(p.mat, [(np.ones((H, W), bool), 'skin_hand')])
        elif p.name.startswith('arm') and hasattr(p, 'bones'):
            S0, E0, W0, hc = p.bones
            t2, _, _ = seg_param(E0, W0); t1, _, _ = seg_param(S0, E0)
            d1 = np.hypot(PX - (S0[0] + t1 * (E0[0] - S0[0])), PY - (S0[1] + t1 * (E0[1] - S0[1])))
            d2 = np.hypot(PX - (E0[0] + t2 * (W0[0] - E0[0])), PY - (E0[1] + t2 * (W0[1] - E0[1])))
            p.mat = mat_on(p.mat, [((d2 < d1) & (t2 > 0.74), 'skin_wrist')])
        elif p.name.startswith('leg'):
            w = getattr(p, 'side', None) if not F.side else p.name.split('_')[1][0]
            if w is None or 'hip_' + w not in J: continue
            h0, k0, a0 = J['hip_' + w], J['knee_' + w], J['ank_' + w]
            if F.side: h0, k0, a0 = (X(h0[0]), h0[1]), (X(k0[0]), k0[1]), (X(a0[0]), a0[1])
            L1, L2 = math.dist(h0, k0), math.dist(k0, a0)
            t1, _, _ = seg_param(h0, k0); t2, _, _ = seg_param(k0, a0)
            d1 = np.hypot(PX - (h0[0] + t1 * (k0[0] - h0[0])), PY - (h0[1] + t1 * (k0[1] - h0[1])))
            d2 = np.hypot(PX - (k0[0] + t2 * (a0[0] - k0[0])), PY - (k0[1] + t2 * (a0[1] - k0[1])))
            s = np.where(d1 <= d2, t1 * L1, L1 + t2 * L2)
            p.mat = mat_on(p.mat, [(s > L1 - 2.6, 'skin_knee'), (s > L1 + 2.4, 'skin_shin'), (s > L1 + L2 - 3.8, 'skin_ankle')])
    return F

def frame(body, fac, kind, i, outfit=None, hair=None):
    """one frame of a body: the built figure (rig, parts) and its image"""
    outfit = outfit or 'base_' + body
    F = S.build(body, fac, (kind, i), outfit, hair)
    if outfit.startswith('base_'): slotify(F)
    return F, S.draw(body, fac, (kind, i), outfit, hair, F)

# ---------------------------------------------------------------- per-frame points (PIPELINE.md 10.3)
def hands(F):
    """the right and left hands' centres in the frame as drawn. Facing S the right hand is on the screen's left; facing N on
    its right; side on facing W the right hand is the far one, facing E the near one"""
    J = F.rig['J']; q = lambda p: [round(p[0] * 2) / 2, round(p[1] * 2) / 2]
    if F.side:
        n, f = (F.X(J['hand_n'][0]), J['hand_n'][1]), (F.X(J['hand_f'][0]), J['hand_f'][1])
        right, left = (f, n) if F.fac == 'W' else (n, f)
    else:
        right, left = (J['hand_L'], J['hand_R']) if F.fac == 'S' else (J['hand_R'], J['hand_L'])
    return [q(right), q(left)]

# ---------------------------------------------------------------- the sheets
def group_size(g):
    return max(CLIPS[c]['n'] for c in GROUPS[g]) * W, len(GROUPS[g]) * 4 * H

def build_body(body, clips=DRAWN):
    """the move sheet of a body and its points: {clip: {facing: [frame points]}}"""
    w, h = group_size('move'); sheet = Image.new('RGBA', (w, h), (0, 0, 0, 0)); pts = {}
    for c in clips:
        cl = CLIPS[c]; pts[c] = {}
        for k, fac in enumerate(FACINGS):
            pts[c][fac] = []
            for i in range(cl['n']):
                F, im = frame(body, fac, c, i)
                sheet.alpha_composite(im, (i * W, (cl['row'] + k) * H))
                pts[c][fac].append({'hand': hands(F)})
    return sheet, pts

def table(points):
    return {'v': 2, 'facings': FACINGS, 'frame': {'fw': 96, 'fh': 128, 'ax': 48, 'ay': 120},
            'tool': {'fw': 192, 'fh': 224, 'ax': 96, 'ay': 176}, 'groups': GROUPS,
            'clips': {c: {k: v for k, v in CLIPS[c].items()} for c in CLIPS}, 'points': points, 'target': TARGET,
            'fixed': FIXED + [c for c in dict.fromkeys(RAMPS['undl'] + RAMPS['undl2'])],   # (the base's undershirt and shorts never recolour)
            'note': 'written by tools/art2x/pl2x.py; PIPELINE.md section 10'}

_OK = []
def audit(im, name):
    """colours outside the slots' ramps and the fixed face colours"""
    if not _OK: _OK.append(HI.slot_colours() | {tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in FIXED + RAMPS['undl'] + RAMPS['undl2']})
    ok = _OK[0]
    a = np.array(im); cols = {tuple(int(v) for v in c) for c in a[a[..., 3] > 0][:, :3]}
    off = sorted(cols - ok)
    return [f'{name}: {len(off)} colours outside the slots and the fixed list: ' + ', '.join(hexc(c) for c in off[:8])] if off else []

# ---------------------------------------------------------------- judging: every clip in all four facings side by side
BG = (78, 74, 52, 255)
def label(img, text, xy, col=(236, 230, 210, 255)):
    ImageDraw.Draw(img).text(xy, text, fill=col)

def facing_sheet(frames, title, k=2):
    """columns S W N E, a row per frame"""
    n = len(frames['S']); top = 14
    out = Image.new('RGBA', (4 * W * k, top + n * H * k), BG)
    for j, fac in enumerate(FACINGS):
        label(out, fac, (j * W * k + 4, 2))
        for i, im in enumerate(frames[fac]):
            out.alpha_composite(im.resize((W * k, H * k), Image.NEAREST), (j * W * k, top + i * H * k))
    label(out, title, (4 * W * k - 6 * len(title) - 4, 2))
    return out

def ground_inplace(frames, fac, step, k=1):
    """frames over ground that scrolls by the planted foot's travel (side on step px a frame, front and back FRONT_K of it)"""
    rng = np.random.RandomState(3); out = []
    side = fac in 'WE'; st = step if side else step * S.FRONT_K
    sgn = {'W': 1, 'E': -1, 'S': -1, 'N': 1}[fac]
    marks = [(rng.randint(0, 96), rng.randint(104, 126)) for _ in range(9)]
    for i, fr in enumerate(frames):
        g = Image.new('RGBA', (96, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g); off = sgn * st * i
        if side:
            d.line((0, 121, 96, 121), fill=(40, 32, 20, 255))
            for x, _ in marks: xx = int(round(x + off)) % 112 - 8; d.line((xx, 122, xx + 2, 122), fill=(40, 32, 20, 255))
        else:
            for x, y in marks: yy = 100 + int(round(y - 100 + off)) % 28; d.line((x, yy, x + 2, yy), fill=(40, 32, 20, 255))
        g.alpha_composite(fr); out.append(g)
    return out

def facing_gif(frames, path, ms, step=0.0, cycles=2, k=3):
    """the four facings side by side, animated (gaits over scrolling ground)"""
    n = len(frames['S']) * cycles
    seq = {f: ground_inplace([frames[f][i % len(frames[f])] for i in range(n)], f, step) if step else
           [frames[f][i % len(frames[f])] for i in range(n)] for f in FACINGS}
    out = []
    for i in range(n):
        g = Image.new('RGBA', (4 * W, H - 18), BG)
        for j, f in enumerate(FACINGS): g.alpha_composite(seq[f][i].crop((0, 18, W, H)), (j * W, 0))
        out.append(g.resize((g.width * k, g.height * k), Image.NEAREST).convert('P', palette=Image.ADAPTIVE))
    dur = ms if isinstance(ms, int) else [ms[i % len(ms)] for i in range(n)]
    out[0].save(path, save_all=True, append_images=out[1:], duration=dur, loop=0)

def dye(im, to):
    """the character maker's skin dye on a frame: every skin-slot colour (and hand, wrist, knee, shin, ankle) to the ramp of
    the colour `to` (exact colour, as wdRampPut does)"""
    a = np.array(im).copy(); R = HI.ramp(to)
    for n in ('skin', 'hand', 'wrist', 'knee', 'shin', 'ankle'):
        A = HI.ramp(SLOT[n])
        for i in range(5):
            for src, dst in ((A[i], R[i]), (HI.outline(A[i]), HI.outline(R[i]))):
                m = (a[..., 0] == src[0]) & (a[..., 1] == src[1]) & (a[..., 2] == src[2]) & (a[..., 3] > 0)
                a[m, :3] = dst
    return Image.fromarray(a, 'RGBA')

# ---------------------------------------------------------------- checks: style2x's, on the bodies, every clip and facing
def check(clips=DRAWN, verbose=False):
    fails = 0; lines = []
    def rep(rows, tag, always=False):
        nonlocal fails
        for lb, v, det in rows:
            fails += v == 'FAIL'
            if v == 'FAIL' or verbose: lines.append(f'{v} {tag} {lb}: {det}')
        if always:
            bad = [lb for lb, v, _ in rows if v == 'FAIL']
            lines.append(f'rig {tag}: ' + ('PASS' if not bad else 'FAIL (' + ', '.join(bad) + ')'))
    for body in BODIES:
        outfit = 'base_' + body
        for c in clips:
            for fac in FACINGS:
                Fs, ims = [], []
                for i in range(CLIPS[c]['n']):
                    F, im = frame(body, fac, c, i); Fs.append(F); ims.append(im)
                    rep(S.arm_check(F, im) + S.tool_check(F), f'{body} {c} {fac}{i}')
                    for msg in audit(im, f'{body} {c} {fac}{i}'): lines.append('FAIL colours ' + msg); fails += 1
                rep(S.rig_check(Fs, ims, body, c, fac), f'{body} {c} {fac}', always=True)
                if c in S.GAITS: rep(S.limp_check(body, fac, outfit, None, c), f'{body} {c} {fac}')
    # the hair drift (STANDARD 6, hair2x's drift line): the base is bald, so the hair is measured on the sample looks, every drawn
    # clip and facing, each frame against the clip's first at the same pitch, moved by the head's whole-pixel offset (expect 0)
    for name, body, outfit, hair in LOOKS:
        for c in clips:
            for fac in FACINGS:
                Fs = [S.build(body, fac, (c, i), outfit, hair) for i in range(CLIPS[c]['n'])]
                dr, bad = S.hair_drift(Fs, [S.draw(body, fac, (c, i), outfit, hair, F) for i, F in enumerate(Fs)])
                rep([('drift', 'PASS' if not dr else 'FAIL', f'{dr} px' + (' (frames ' + ', '.join(bad) + ')' if bad else ''))], f'hair {name} {c} {fac}')
    # the facing check: every drawn clip has all four facings and every frame, drawn (not blank)
    for body in BODIES:
        p = os.path.join(HD, f'pl2_base_{body}.png')
        if os.path.exists(p):
            a = np.array(Image.open(p).convert('RGBA'))
            for c in clips:
                cl = CLIPS[c]
                for k, fac in enumerate(FACINGS):
                    for i in range(cl['n']):
                        if not a[(cl['row'] + k) * H:(cl['row'] + k + 1) * H, i * W:(i + 1) * W, 3].any():
                            lines.append(f'FAIL facings pl2_base_{body} {c} {fac}{i}: blank'); fails += 1
    lines.append('checks (arms, tool clearance, limp, swing path, strike, rig, colours, hair drift, facings): ' + ('PASS' if not fails else f'FAIL ({fails})'))
    return fails, lines

# ---------------------------------------------------------------- the whole batch
LOOKS = [('m_tee_swept', 'm', 'tee_m', 'swept'), ('f_plaid_bob', 'f', 'plaid_f', 'bob'), ('f_crop_bob', 'f', 'crop_f', 'bob')]
def main():
    os.makedirs(JUDGE, exist_ok=True)
    step = {'walk': S.WALK_STEP, 'run': S.RUN_STEP, 'idle': 0.0}
    for name, body, outfit, hair in LOOKS:   # the sample looks first, in style2x's own colours (setup() switches to the slots)
        for c in DRAWN:
            cl = CLIPS[c]
            fr = {f: [S.draw(body, f, (c, i), outfit, hair) for i in range(cl['n'])] for f in FACINGS}
            facing_gif(fr, os.path.join(JUDGE, f'look_{name}_{c}.gif'), cl['ms'] if c == 'idle' else cl['ms'][0], step[c])
            facing_sheet(fr, f'{name} {c}').save(os.path.join(JUDGE, f'look_{name}_{c}.png'))
    setup()
    points = {}
    for body in BODIES:
        sheet, pts = build_body(body)
        sheet.save(os.path.join(HD, f'pl2_base_{body}.png'), optimize=True); points[body] = pts
        print('wrote', f'spr/hd/pl2_base_{body}.png')
    json.dump(table(points), open(os.path.join(HD, 'pl2.json'), 'w'), separators=(',', ':'))
    print('wrote spr/hd/pl2.json')
    # judge sheets and GIFs: the bodies as the game gets them
    for c in DRAWN:
        cl = CLIPS[c]
        for body in BODIES:
            fr = {f: [frame(body, f, c, i)[1] for i in range(cl['n'])] for f in FACINGS}
            facing_sheet(fr, f'base {body} {c}').save(os.path.join(JUDGE, f'base_{body}_{c}.png'))
            facing_gif(fr, os.path.join(JUDGE, f'base_{body}_{c}.gif'), cl['ms'] if c == 'idle' else cl['ms'][0], step[c])
    print('wrote', JUDGE)

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'check':
        setup(); n, lines = check(verbose='-v' in sys.argv); print('\n'.join(lines)); sys.exit(1 if n else 0)
    main()
