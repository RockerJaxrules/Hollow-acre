#!/usr/bin/env python3
"""Hollow Acre chat busts v2, the 3D blockout + pixel finish pipeline (PORT2.md section 7).

    python3 bust3d.py render <id>[,<id>...]      build the figure in Blender and render its passes (cached in .cache/)
    python3 bust3d.py cell <id> [expr] [var] OUT  one finished cell, 1x and 3x
    python3 bust3d.py trial OUT                    the trial sheet (Gideon beside the reference scale)
Blender: set BUST3D_BPY to a Python that has the bpy module (Blender 5.x as a module); Cycles on the CPU.
"""
import sys, os, json, subprocess, hashlib
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CACHE = os.path.join(HERE, '.cache')
BPY = os.environ.get('BUST3D_BPY', '/tmp/claude-0/s/888419612130/scratchpad/bpyenv/bin/python')

import kit, chars, finish   # noqa: E402


SAMPLE = ['mae', 'pip', 'gideon']
SAMPLE_EX = ['neutral', 'happy', 'scared']
VARS = ['day', 'night', 'wet']
BG = (196, 146, 92)     # the talk box's tan, for the sheets
D2 = os.path.normpath(os.path.join(HERE, '..', '..', '..'))


def passes_path(cid): return os.path.join(CACHE, cid + '.npz')


def render(cid):
    os.makedirs(CACHE, exist_ok=True)
    out = passes_path(cid)
    r = subprocess.run([BPY, os.path.join(HERE, 'scene.py'), cid, out], capture_output=True, text=True)
    msg = [l for l in r.stdout.splitlines() if l.startswith(('meshed', 'passes', 'wrote', 'empty'))]
    print(cid, ' | '.join(msg))
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit('render failed')


def bust(cid, expr='neutral', var='day'):
    d = dict(np.load(passes_path(cid)))
    C = chars.CHARS[cid]; fig = kit.figure(cid)
    b = finish.Bust(cid, d, C, fig, 'night' if var == 'night' else 'day'); b.expr = expr
    return b.run()


def cell(cid, expr='neutral', var='day'):
    import grades
    b = bust(cid, expr, var)
    img = b.colour(grade={'day': None, 'night': grades.night, 'wet': grades.wet}[var])
    if var == 'wet': img = grades.wet_overlay(b, img)
    return img


def scale(img, k): return np.repeat(np.repeat(img, k, 0), k, 1)


def on_bg(img, bg=BG):
    o = np.zeros(img.shape[:2] + (3,), np.uint8); o[:] = bg
    a = img[..., 3:4] / 255.0
    return (img[..., :3] * a + o * (1 - a)).astype(np.uint8)


def label(img, text, h=12, fg=(240, 230, 214), bg=(40, 28, 22)):
    from PIL import ImageDraw
    im = Image.new('RGB', (img.shape[1], h), bg); ImageDraw.Draw(im).text((3, 0), text, fill=fg)
    return np.concatenate([np.array(im), img[..., :3]], 0)


def sheet(rows, gap=4, bg=(52, 38, 30)):
    rh = [max(t.shape[0] for t in r) for r in rows]; rw = [sum(t.shape[1] for t in r) + gap * (len(r) - 1) for r in rows]
    o = np.zeros((sum(rh) + gap * (len(rows) - 1), max(rw), 3), np.uint8); o[:] = bg; y = 0
    for r, h in zip(rows, rh):
        x = 0
        for t in r:
            o[y + h - t.shape[0]:y + h, x:x + t.shape[1]] = t[..., :3]; x += t.shape[1] + gap
        y += h + gap
    return o


def today(cid, ex, var='day'):
    sys.path.insert(0, os.path.dirname(HERE))
    import portrait2
    t = portrait2.today_cell(cid, ex, var)
    o = np.zeros((kit.CH, kit.CW, 4), np.uint8); o[kit.CH - 128:, (kit.CW - 128) // 2:(kit.CW - 128) // 2 + 128] = t
    return o


SH_DIR = os.environ.get('BUST3D_SHREF', '/tmp/claude-0/s/888419612130/scratchpad/references/sunhaven_full/portraits/busts/Spring')   # study only, never committed


def sh_native(n):
    p = os.path.join(SH_DIR, 'Spring_Bust_%s-default_native.png' % n)
    return np.array(Image.open(p).convert('RGBA')) if os.path.exists(p) else None


def grey(img):
    g = (img[..., :3].astype(float) @ np.array([.299, .587, .114])).astype(np.uint8)
    return np.repeat(g[..., None], 3, 2)


# ---------------------------------------------------------------- measures (before anyone looks)
def L_of(img):
    return (img[..., :3].astype(float) @ np.array([.299, .587, .114])) / 255


def line_density(img):
    """inner line pixels per 1000 figure px: inside the figure (not its edge), at least .12 darker than the median of their 8
    neighbours and darker than .4; the same rule for ours and the reference"""
    from scipy import ndimage
    a = img[..., 3] > 0; L = L_of(img)
    inner = ndimage.binary_erosion(a, iterations=2)
    med = ndimage.median_filter(L, size=3)
    ln = inner & (L < med - .12) & (L < .4)
    return 1000.0 * ln.sum() / max(inner.sum(), 1)


def outline_dark(img, outside=True):
    from scipy import ndimage
    a = img[..., 3] > 0
    edge = a & ~ndimage.binary_erosion(a)
    return float(np.median(L_of(img)[edge])), float(np.mean(L_of(img)[edge] < .2))


def measure(cid):
    from scipy import ndimage
    b = bust(cid); img = b.colour(); a = img[..., 3] > 0
    out = {}
    tones = {}
    for i, mt in enumerate(b.mats):
        if mt is None: continue
        sel = (b.M == i) & a
        if sel.sum() < 30: continue
        st, n = np.unique(b.S[sel], return_counts=True)
        tones[mt.name] = int(((n > 6) & (st > 0)).sum())
    out['tones'] = tones
    out['colours'] = len({tuple(c) for c in img[a][:, :3]})
    small = 0
    for i, mt in enumerate(b.mats):
        if mt is None: continue
        sel = (b.M == i) & (b.S > 1)
        for st in np.unique(b.S[sel]):
            lab, n = ndimage.label(sel & (b.S == st))
            if not n: continue
            sz = ndimage.sum(np.ones_like(lab), lab, np.arange(1, n + 1))
            for kk in np.nonzero(sz < 3)[0] + 1:
                isl = lab == kk
                touch = ndimage.binary_dilation(isl) & ~isl
                if not (b.keep & isl).any() and not (b.line[touch] > 0).any(): small += 1
    out['clusters_under_3'] = small
    # outline gaps: silhouette neighbours (4-way) left empty, the cell's bottom row apart
    fig = b.alpha; gaps = 0
    for dx, dy in finish.N4:
        q = finish.shift(fig, dx, dy, False)
        g = ~fig & q & (b.outside == 0); g[-1, :] = False; gaps += int(g.sum())
    out['outline_gaps'] = gaps
    out['line_density'] = round(line_density(img), 1)
    out['outline_L'] = round(outline_dark(img)[0], 3)
    out['locks_3d'] = len(b.fig.get('locks') or [])
    # material pairs that touch with under .1 between them in grey (two value steps is about .12), day
    L = L_of(img); tight = {}
    names = [(i, mt.name) for i, mt in enumerate(b.mats) if mt is not None and (b.M == i).sum() >= 30]
    for ii, (i, na) in enumerate(names):
        for j, nb in names[ii + 1:]:
            A = (b.M == i) & (b.S > 1); Bm = (b.M == j) & (b.S > 1)
            na_ = A & ndimage.binary_dilation(Bm); nb_ = Bm & ndimage.binary_dilation(A)
            if na_.sum() > 10 and nb_.sum() > 10:
                g = abs(float(np.median(L[na_])) - float(np.median(L[nb_])))
                if g < .1: tight[na + '-' + nb] = round(g, 3)
    out['tight_pairs'] = tight
    # value steps between touching groups, day and night (grey, 0-1)
    groups = {'hair': [n for n, m in b.C['mats'].items() if m.get('kind') == 'hair'],
              'skin': [n for n, m in b.C['mats'].items() if m.get('kind') == 'skin'],
              'cloth': [n for n, m in b.C['mats'].items() if m.get('kind', 'cloth') == 'cloth']}
    import grades
    for var, gimg in (('day', img), ('night', cell(cid, 'neutral', 'night'))):
        L = L_of(gimg); res = {}
        ks = list(groups)
        for i, ga in enumerate(ks):
            for gb in ks[i + 1:]:
                A = b.where(*groups[ga]); B = b.where(*groups[gb])
                if not A.any() or not B.any(): continue
                na = A & ndimage.binary_dilation(B, iterations=2); nb = B & ndimage.binary_dilation(A, iterations=2)
                if na.sum() > 8 and nb.sum() > 8: res[ga + '-' + gb] = round(abs(float(np.median(L[na])) - float(np.median(L[nb]))), 3)
        out['value_gap_' + var] = res
    return out


def measure_sh(names=('Thorian', 'Anne', 'Nathaniel', 'Catherine', 'Kitty')):
    out = {}
    for n in names:
        im = sh_native(n)
        if im is None: continue
        a = im[..., 3] > 0
        out[n] = dict(colours=len({tuple(c) for c in im[a][:, :3]}), line_density=round(line_density(im), 1),
                      outline_L=round(outline_dark(im)[0], 3))
    return out


# ---------------------------------------------------------------- the judge folder
def sample(out, note=''):
    os.makedirs(out, exist_ok=True)
    cells = {}
    for cid in SAMPLE:
        for ex in SAMPLE_EX:
            for v in (VARS if ex == 'neutral' else ['day', 'night']):
                cells[(cid, ex, v)] = cell(cid, ex, v)
                Image.fromarray(cells[(cid, ex, v)]).save(os.path.join(out, 'cell_%s_%s_%s.png' % (cid, ex, v)))
    nm = {c: chars.CHARS[c]['name'] for c in SAMPLE}
    rows = [[label(on_bg(cells[(c, e, 'day')]), '%s %s' % (nm[c], e)) for e in SAMPLE_EX] for c in SAMPLE]
    sh = sheet(rows); Image.fromarray(sh).save(os.path.join(out, 'new_day_1x.png')); Image.fromarray(scale(sh, 3)).save(os.path.join(out, 'new_day_3x.png'))
    rows = []
    for c in SAMPLE:
        rows.append([label(on_bg(today(c, e)), 'TODAY %s %s' % (nm[c], e)) for e in SAMPLE_EX])
        rows.append([label(on_bg(cells[(c, e, 'day')]), 'NEW %s %s' % (nm[c], e)) for e in SAMPLE_EX])
    sh = sheet(rows); Image.fromarray(sh).save(os.path.join(out, 'old_vs_new_1x.png')); Image.fromarray(scale(sh, 2)).save(os.path.join(out, 'old_vs_new_2x.png'))
    rows = [[label(on_bg(cells[(c, 'neutral', v)]), '%s %s' % (nm[c], v)) for v in VARS] for c in SAMPLE]
    sh = sheet(rows); Image.fromarray(sh).save(os.path.join(out, 'variants_1x.png')); Image.fromarray(scale(sh, 3)).save(os.path.join(out, 'variants_3x.png'))
    Image.fromarray(scale(grey(sh), 2)).save(os.path.join(out, 'variants_grey_2x.png'))
    tiles = []
    for n in ('Thorian', 'Anne', 'Nathaniel', 'Kitty'):
        im = sh_native(n)
        if im is not None: tiles.append(label(on_bg(im), 'SUN HAVEN (reference) %s' % n))
    for c in SAMPLE: tiles.append(label(on_bg(cells[(c, 'neutral', 'day')]), 'OURS %s' % nm[c]))
    sh = sheet([tiles]); Image.fromarray(scale(sh, 2)).save(os.path.join(out, 'sh_ref.png'))
    M = {c: measure(c) for c in SAMPLE}; S = measure_sh()
    with open(os.path.join(out, 'measures.json'), 'w') as f: json.dump(dict(ours=M, sun_haven=S), f, indent=1)
    print(json.dumps(dict(ours=M, sun_haven=S), indent=1))
    return cells


def owner_sheet(out, judge, shots=None, note=''):
    """the owner's sheet: TODAY beside NEW at on-screen size (1x = a 1280x720 desktop), the talk box at phone and desktop (from
    test_port2's pictures), the four faces (neutral, happy, scared by day, neutral at night) at 2x, and one reference panel"""
    import shutil
    os.makedirs(out, exist_ok=True)
    nm = {c: chars.CHARS[c]['name'] for c in SAMPLE}
    def banner(img):
        if not note: return img
        from PIL import ImageDraw
        im = Image.new('RGB', (img.shape[1], 16), (120, 28, 24)); ImageDraw.Draw(im).text((4, 2), note, fill=(255, 240, 220))
        return np.concatenate([np.array(im), img[..., :3]], 0)
    tiles = []
    for c in SAMPLE:
        tiles += [label(on_bg(today(c, 'neutral')), 'TODAY %s' % nm[c]), label(on_bg(cell(c)), 'NEW %s' % nm[c])]
    sh = banner(sheet([tiles])); Image.fromarray(sh).save(os.path.join(out, 'portraits_1x.png')); Image.fromarray(scale(sh, 2)).save(os.path.join(out, 'portraits_2x.png'))
    rows = [[label(on_bg(cell(c, e, v)), '%s %s %s' % (nm[c], e, v)) for e, v in
             (('neutral', 'day'), ('happy', 'day'), ('scared', 'day'), ('neutral', 'night'))] for c in SAMPLE]
    Image.fromarray(banner(scale(sheet(rows), 2))).save(os.path.join(out, 'faces_2x.png'))
    if shots and os.path.isdir(shots):
        parts = []
        for c in SAMPLE:
            d = os.path.join(shots, 'desk_%s.png' % c); p = os.path.join(shots, 'phone_%s.png' % c)
            if os.path.exists(d): parts.append(label(np.array(Image.open(d).convert('RGB'))[230:720, 120:1180], 'desktop 1280x720, 1 px per art px: %s' % nm[c], h=14))
            if os.path.exists(p):
                ph = Image.open(p).convert('RGB'); ph = ph.crop((0, ph.height - 1300, ph.width, ph.height)).resize((ph.width // 3, 1300 // 3), Image.NEAREST)
                parts.append(label(np.array(ph), 'phone 390x844 (shown at 1 css px), 2 device px per art px: %s' % nm[c], h=14))
        if parts:
            Image.fromarray(banner(sheet([parts[i:i + 2] for i in range(0, len(parts), 2)], gap=8))).save(os.path.join(out, 'talkbox_phone_and_desktop.png'))
    if os.path.exists(os.path.join(judge, 'sh_ref.png')):
        Image.fromarray(banner(np.array(Image.open(os.path.join(judge, 'sh_ref.png')).convert('RGB')))).save(os.path.join(out, 'sh_ref.png'))
    with open(os.path.join(out, 'README.txt'), 'w') as f:
        f.write('P2a chat busts v2 (Sun Haven direction), the owner sheet. ' + note + '\n'
                'portraits_1x.png  TODAY (the 128 px portrait in the game now) beside NEW, at the size they show on a 1280x720 desktop.\n'
                'talkbox_phone_and_desktop.png  the bust standing on the talk box (behind ?hd=1 only).\n'
                'faces_2x.png  neutral, happy, scared by day and neutral at night.   sh_ref.png  Sun Haven busts (reference only) beside ours.\n')
    print('owner sheet in', out)


def heads_flat(out, rows=118):
    """the head-and-hair silhouette check: ours (skin, hair, the rest flat) beside two reference heads flattened the same way,
    same scale, before any shading is judged"""
    SK, HR, OT = (236, 196, 170), (70, 46, 34), (120, 120, 128)
    tiles = []
    for n, x0 in (('Anne', 30), ('Nathaniel', 50)):
        im = sh_native(n)
        if im is None: continue
        c = im[:rows, x0:x0 + 110].astype(int); a = c[..., 3] > 0
        sk = a & (c[..., 0] > 140) & (c[..., 0] > c[..., 1] + 12) & (c[..., 1] > c[..., 2])
        o = np.zeros(c.shape[:2] + (3,), np.uint8); o[:] = BG; o[a] = HR; o[sk] = SK
        tiles.append(label(o, 'SH %s (flat)' % n))
    for cid in SAMPLE:
        b = bust(cid); o = np.zeros((kit.CH, kit.CW, 3), np.uint8); o[:] = BG
        o[b.alpha] = OT
        o[b.where(*[k for k, m in b.C['mats'].items() if m.get('kind') == 'hair'])] = HR
        o[b.where(*[k for k, m in b.C['mats'].items() if m.get('kind') == 'skin']) & b.ids('head')] = SK
        tiles.append(label(o[:rows], 'OURS %s (flat)' % chars.CHARS[cid]['name']))
    sh = sheet([tiles]); Image.fromarray(scale(sh, 3)).save(out)
    return out


def head_props(cid):
    """our head proportions in cell px, measured on the finished cell: the hair top, the brow, the chin, the head's share of the cell,
    the face width at the eyes (skin) and the head-with-hair width there"""
    b = bust(cid); Hd = b.fig['head']
    hairm = b.where(*[k for k, m in b.C['mats'].items() if m.get('kind') == 'hair']); skin = b.where(*[k for k, m in b.C['mats'].items() if m.get('kind') == 'skin']) & b.ids('head')
    head = (hairm | skin) & b.alpha
    top = int(np.nonzero(head.any(1))[0][0])
    brow = b.proj(Hd['brow'][0], head=True)[1]; chin = b.proj((0, Hd['chin_b'][0][1], Hd['chin']), head=True)[1]
    ey = int(b.proj(Hd['eyes'][1], head=True)[1])
    fw = int(skin[ey].sum()); hw = int(head[ey].sum())
    H = chin - top
    return dict(hair_top=top, brow=round(brow, 1), chin=round(chin, 1), head_h=round(H, 1), head_share=round(H / kit.CH, 3),
                brow_up_from_chin=round((chin - brow) / H, 2), face_w=fw, head_w=hw)


def jag(alpha, rows):
    """how broken a silhouette is above the shoulders: its boundary length over its convex hull's perimeter (1.0 = smooth)"""
    from scipy import ndimage
    from scipy.spatial import ConvexHull
    a = alpha[:rows]
    edge = a & ~ndimage.binary_erosion(a)
    ys, xs = np.nonzero(a)
    if len(ys) < 10: return 0.0
    h = ConvexHull(np.stack([xs, ys], 1))
    return round(float(edge.sum()) / float(h.area), 3)   # in 2D, ConvexHull.area is the perimeter


def parity(cid=None):
    """the parity gates against the reference's MEDIANS (owner: portraits pass at 7 beside Sun Haven): inner-line density, face width
    at the eyes, the figure's width as a share of the bust height, and the head-and-hair silhouette's jaggedness"""
    sh = []
    for n in ('Thorian', 'Anne', 'Nathaniel', 'Catherine', 'Kitty', 'Kai', 'Lucia', 'Miyeon'):
        im = sh_native(n)
        if im is None: continue
        a = im[..., 3] > 0; ys, xs = np.nonzero(a)
        sh.append(dict(lines=line_density(im), fill=(xs.max() - xs.min() + 1) / (ys.max() - ys.min() + 1), jag=jag(a, int(im.shape[0] * .42))))
    T = dict(lines=float(np.median([q['lines'] for q in sh])), fill=float(np.median([q['fill'] for q in sh])),
             jag=float(np.median([q['jag'] for q in sh])), face_w=40)
    out = {'targets (SH medians)': {k: round(v, 3) for k, v in T.items()}}
    out['all 58 default natives (medians)'] = dict(lines=51.5, fill=.783, jag=1.329)   # p2 drills: the whole library, for reference
    for c in ([cid] if cid else SAMPLE):
        img = cell(c); a = img[..., 3] > 0; ys, xs = np.nonzero(a); hp = head_props(c)
        # the figure's width over its own height (the reference natives are trimmed to the figure, so theirs is the same ratio)
        m = dict(lines=round(float(line_density(img)), 1), fill=round(float(xs.max() - xs.min() + 1) / float(ys.max() - ys.min() + 1), 3), jag=jag(a, int(kit.CH * .42)),
                 face_w=hp['face_w'])
        m['pass'] = {k: bool(m[k] <= T[k]) if k == 'face_w' else bool(m[k] >= T[k] * .95) for k in ('lines', 'fill', 'jag', 'face_w')}
        out[c] = m
    return out


def install(ids=None, out=None):
    out = out or os.path.join(D2, 'spr', 'hd', 'port2')
    os.makedirs(out, exist_ok=True)
    ids = ids or SAMPLE
    L = {'v': 1, 'cw': kit.CW, 'ch': kit.CH, 'vars': VARS, 'crop_y': 2, 'ids': {},
         'note': 'chat portraits v2 (P2): tools/art2x/bust3d (3D blockout + pixel finish), PORT2.md; behind ?hd=1 only'}
    for cid in ids:
        shp = np.zeros((kit.CH * len(VARS), kit.CW * len(SAMPLE_EX), 4), np.uint8)
        for j, ex in enumerate(SAMPLE_EX):
            for i, v in enumerate(VARS):
                shp[i * kit.CH:(i + 1) * kit.CH, j * kit.CW:(j + 1) * kit.CW] = cell(cid, ex, v)
        Image.fromarray(shp).save(os.path.join(out, cid + '.png'), optimize=True)
        L['ids'][cid] = {'src': 'spr/hd/port2/%s.png' % cid, 'expr': list(SAMPLE_EX)}
    with open(os.path.join(out, 'port2.json'), 'w') as f:
        json.dump(L, f, indent=1); f.write('\n')
    print('installed', ', '.join(ids), 'in', out)


def check():
    """solid pixels, no outline gaps, no unmelted clusters under 3 px, at most 72 colours a character by day (the reference: 30-83), and at night hair, skin
    and clothes at least .06 apart in grey where they touch"""
    fails = 0
    for cid in SAMPLE:
        m = measure(cid)
        for ex in SAMPLE_EX:
            for v in VARS:
                a = cell(cid, ex, v)[..., 3]
                if not ((a == 0) | (a == 255)).all(): print('FAIL', cid, ex, v, 'alpha'); fails += 1
        for name, ok, info in (('outline gaps 0', m['outline_gaps'] == 0, m['outline_gaps']),
                               ('clusters under 3 px: 0', m['clusters_under_3'] == 0, m['clusters_under_3']),
                               ('colours <= 72', m['colours'] <= 72, m['colours']),
                               ('night groups >= .06 apart', min(m['value_gap_night'].values() or [1]) >= .06, m['value_gap_night'])):
            print(('PASS ' if ok else 'FAIL ') + cid + ': ' + name, info); fails += 0 if ok else 1
    print('ALL PASS' if not fails else '%d FAILED' % fails)
    return fails


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'render':
        for c in (sys.argv[2].split(',') if len(sys.argv) > 2 else SAMPLE): render(c)
    elif cmd == 'cell':
        cid = sys.argv[2]; ex = sys.argv[3] if len(sys.argv) > 5 else 'neutral'; var = sys.argv[4] if len(sys.argv) > 5 else 'day'
        img = cell(cid, ex, var); outp = sys.argv[-1]
        Image.fromarray(img).save(outp + '_1x.png'); Image.fromarray(scale(on_bg(img), 3)).save(outp + '_3x.png')
    elif cmd == 'sample':
        sample(sys.argv[2])
    elif cmd == 'measure':
        print(json.dumps({c: measure(c) for c in (sys.argv[2].split(',') if len(sys.argv) > 2 else SAMPLE)}, indent=1))
        print(json.dumps(measure_sh(), indent=1))
    elif cmd == 'install':
        install(sys.argv[2].split(',') if len(sys.argv) > 2 else None)
    elif cmd == 'parity':
        r = parity(); print(json.dumps(r, indent=1))
        if len(sys.argv) > 2:
            with open(sys.argv[2], 'w') as f: json.dump(r, f, indent=1)
    elif cmd == 'heads':
        print(heads_flat(sys.argv[2])); print(json.dumps({c: head_props(c) for c in SAMPLE}, indent=1))
    elif cmd == 'owner':
        owner_sheet(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None, ' '.join(sys.argv[5:]))
    elif cmd == 'check':
        sys.exit(1 if check() else 0)
