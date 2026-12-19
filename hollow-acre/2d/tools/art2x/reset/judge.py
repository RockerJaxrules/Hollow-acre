#!/usr/bin/env python3
"""judge.py: build the reset sample's critic folder (gitignored) from the hand-typed parts.

    SH_LIB=<scratchpad>/references/sunhaven_full python3 -I judge.py <judge folder>

Writes: ours_1x.png / ours_4x.png (both bodies: idle S W N E, walk S 1-8, walk E 1-8), the walk strips and a looping GIF
of each walk, today_vs_new_1x.png / _3x.png, ours_grey_4x.png, ours_night_4x.png, the crate (1x, 4x, grey, night),
sh_ref.png (Sun Haven NPC sprites beside ours at 1:1, built by ../sh/shref.py; Sun Haven pixels stay in this folder only),
measures.json (shmeasure at the native scale) and nothing else. The brief is written by hand.

    python3 -I judge.py clip <clip> <judge folder> [--dir f=<sheets> --dir m=<sheets>] [--speed 3] [--look f=<id,...>]

Any clip of today's player format (farmer.json: walk, run, idle, thrust, slash, hurt, spellcast, sit, or a tool's own swing:
thrust_hoe, thrust_can, thrust_pick, thrust_axe, thrust_rod), worn on both bodies, from the layer sheets the sheet writer lays
out (sheet.py; default spr/sh/pl for both bodies, --dir to read another folder per body, e.g. his sheets in the scratchpad):
  <clip>_<b>_strips_1x.png / _4x.png    the clip's frames in rows S W N E, today's same rows under each (the shipped player)
  <clip>_<b>_<F>.gif                   each facing's loop
  <clip>_<b>_<F>_groundtrack_4x.png    each facing carried over a ruled ground (E right, W left, S down, N up) at --speed px a
                                       frame, so a planted foot that slides shows against the rules. The default
                                       speed is 3 for walk and run and 0 for clips done in place (slash, thrust, hurt, sit, idle),
                                       so a still foot stays on one ground column
  <clip>_<b>_grey_4x.png / _night_4x.png
A frame the sheets don't draw yet is left blank in the strips (and out of the loop). The layers are laid in the game's order
(wardrobe378.js WD_Z); every layer sheet in the folder for that body is worn (--look picks which by their ids).
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
import core as C
import sample, crate

ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SH = os.path.join(HERE, '..', 'sh')
ORDER = ['idle_S', 'idle_W', 'idle_N', 'idle_E'] + ['walk_S_%d' % k for k in range(1, 9)] + \
        ['walk_E_%d' % k for k in range(1, 9)]
BG = (58, 56, 62, 255)


def label_rows(rows, labels, scale, gap=4):
    """rows of frame images (RGBA arrays) -> one labelled sheet"""
    fh, fw = rows[0][0].shape[:2]
    W = max(len(r) for r in rows) * (fw + gap) * scale + 120
    H = len(rows) * ((fh + gap) * scale + 14) + 8
    out = Image.new('RGBA', (W, H), BG)
    d = ImageDraw.Draw(out)
    y = 4
    for r, lab in zip(rows, labels):
        d.text((4, y), lab, fill=(236, 232, 222, 255))
        y += 14
        x = 4
        for a in r:
            im = Image.fromarray(a, 'RGBA').resize((fw * scale, fh * scale), Image.NEAREST)
            out.alpha_composite(im, (x, y))
            x += (fw + gap) * scale
        y += (fh + gap) * scale
    return out


def crop_fig(a, box=(8, 12, 40, 64)):
    x0, y0, x1, y1 = box
    return a[y0:y1, x0:x1]


def today_frames():
    """today's shipped player (spr/lpc/farmer.png, the default look): idle S W N E, frame 0 of rows 10 9 8 11"""
    im = np.array(Image.open(os.path.join(ROOT, 'spr', 'lpc', 'farmer.png')).convert('RGBA'))
    return [im[r * 64:(r + 1) * 64, 0:48] for r in (10, 9, 8, 11)]


def ground_track(rgba, out, speed=3, scale=4):
    """round 6 (critic: add a ground-track strip): walk E frames 1-8 twice, each carried forward `speed` px a frame over
    a fixed ground with a tick every 4 px, so a planted foot that slides shows against the ticks"""
    for b in sample.BODIES:
        fr = [rgba[b]['walk_E_%d' % k] for k in range(1, 9)] * 2
        W = 48 + speed * len(fr) + 8
        rows = []
        for i, a in enumerate(fr):
            im = Image.new('RGBA', (W, 66), BG)
            d = ImageDraw.Draw(im)
            d.line([(0, 62), (W, 62)], fill=(120, 116, 110, 255))
            for x in range(0, W, 4):
                d.point((x, 63), fill=(170, 166, 158, 255))
            im.alpha_composite(Image.fromarray(a, 'RGBA'), (4 + speed * i, 0))
            d.text((2, 0), str(i % 8 + 1), fill=(236, 232, 222, 255))
            rows.append(im)
        sheet = Image.new('RGBA', (W, 66 * len(rows)), BG)
        for i, im in enumerate(rows):
            sheet.alpha_composite(im, (0, 66 * i))
        sheet.resize((W * scale, sheet.height * scale), Image.NEAREST).save(
            os.path.join(out, '%s_walk_E_groundtrack_4x.png' % b))


def ground_track_S(rgba, out, speed=3, scale=4):
    """round 7 (critic: no S ground track, so planted feet can't be checked facing S): walk S frames 1-8 twice, side by
    side, each carried down `speed` px a frame (toward the camera) over a fixed ground ruled every 4 px, so a planted
    sole that slides shows against the rules"""
    for b in sample.BODIES:
        fr = [rgba[b]['walk_S_%d' % k] for k in range(1, 9)] * 2
        cw = 40
        W, H = cw * len(fr) + 4, 64 + speed * len(fr) + 6
        im = Image.new('RGBA', (W, H), BG)
        d = ImageDraw.Draw(im)
        for y in range(2, H, 4):
            d.line([(0, y), (W, y)], fill=(78, 75, 80, 255))
        for i, a in enumerate(fr):
            im.alpha_composite(Image.fromarray(a[:, 4:44], 'RGBA'), (2 + cw * i, speed * i))
            d.text((4 + cw * i, H - 11), str(i % 8 + 1), fill=(236, 232, 222, 255))
        im.resize((W * scale, H * scale), Image.NEAREST).save(os.path.join(out, '%s_walk_S_groundtrack_4x.png' % b))


def main(out):
    os.makedirs(out, exist_ok=True)
    fr = os.path.join(out, 'frames')
    sample.write(fr)
    rgba = {b: {n: C.render(ch, C.PAL[b]) for n, ch in sample.build(b).items()} for b in sample.BODIES}
    rows, labels = [], []
    for b, who in (('f', 'HER'), ('m', 'HIM')):
        rows += [[crop_fig(rgba[b][n]) for n in ORDER[:4]], [crop_fig(rgba[b][n]) for n in ORDER[4:12]],
                 [crop_fig(rgba[b][n]) for n in ORDER[12:]]]
        labels += [who + ': idle S W N E', who + ': walk S, frames 1-8', who + ': walk E, frames 1-8']
    for sc, nm in ((1, 'ours_1x.png'), (4, 'ours_4x.png')):
        label_rows(rows, labels, sc).save(os.path.join(out, nm))
    g = [[C.grey(a) for a in r] for r in rows]
    label_rows(g, labels, 4).save(os.path.join(out, 'ours_grey_4x.png'))
    nn = [[C.night(a) for a in r] for r in rows]
    label_rows(nn, labels, 4).save(os.path.join(out, 'ours_night_4x.png'))
    for b in sample.BODIES:
        for f in ('S', 'E'):
            for ext in ('gif', 'strip_4x.png'):
                src = os.path.join(fr, '%s_walk_%s_%s' % (b, f, ext) if ext != 'gif' else '%s_walk_%s.gif' % (b, f))
                dst = os.path.join(out, os.path.basename(src))
                with open(src, 'rb') as i, open(dst, 'wb') as o:
                    o.write(i.read())
    ground_track(rgba, out)
    ground_track_S(rgba, out)
    tod = [crop_fig(a) for a in today_frames()]
    tv = [tod, [crop_fig(rgba['f'][n]) for n in ORDER[:4]], [crop_fig(rgba['m'][n]) for n in ORDER[:4]]]
    tl = ['TODAY (the shipped player): idle S W N E', 'NEW her: idle S W N E', 'NEW him: idle S W N E']
    label_rows(tv, tl, 1).save(os.path.join(out, 'today_vs_new_1x.png'))
    label_rows(tv, tl, 3).save(os.path.join(out, 'today_vs_new_3x.png'))
    crate.main(out)
    # sh_ref.png: Sun Haven adults beside ours at 1:1
    ours = [os.path.join(fr, n) for n in ('f_idle_S.png', 'm_idle_S.png', 'f_idle_E.png', 'm_idle_E.png')]
    env = dict(os.environ)
    subprocess.run([sys.executable, '-I', os.path.join(SH, 'shref.py'), 'npc_sprite', '--scale', '1', '--n', '5',
                    '--query', 'Giuseppe', 'Lynn', 'Darius', 'Kai', 'Elizabeth', '--ours'] + ours +
                   ['--out', os.path.join(out, 'sh_ref.png')], check=True, env=env)
    im = Image.open(os.path.join(out, 'sh_ref.png'))
    im.resize((im.width * 3, im.height * 3), Image.NEAREST).save(os.path.join(out, 'sh_ref_3x.png'))
    # measures at the native scale
    meas = {}
    for name, path, cat in (('her_idle_S', os.path.join(fr, 'f_idle_S.png'), 'npc_sprite'),
                            ('him_idle_S', os.path.join(fr, 'm_idle_S.png'), 'npc_sprite'),
                            ('crate', os.path.join(out, 'crate_noshadow.png'), 'furniture')):
        j = os.path.join(out, '_m_%s.json' % name)
        r = subprocess.run([sys.executable, '-I', os.path.join(SH, 'shmeasure.py'), path, '--cat', cat, '--scale', '1',
                            '--json', j], capture_output=True, text=True)
        meas[name] = {'verdict': 'PASS' if r.returncode == 0 else 'FAIL', 'measures': json.load(open(j))}
        os.remove(j)
    for b, who in (('f', 'her'), ('m', 'him')):
        allc = set()
        for n, a in rgba[b].items():
            op = a[..., 3] > 0
            allc |= {tuple(p) for p in a[op][:, :3]}
        meas[who + '_sheet'] = {'colours_all_frames': len(allc), 'frames': len(rgba[b]), 'frame': '48x64',
                                'anchor': [24, 60], 'walk_frames': 8}
    json.dump(meas, open(os.path.join(out, 'measures.json'), 'w'), indent=1, default=str)
    print(json.dumps({k: v.get('verdict', v) for k, v in meas.items()}, indent=1))


# ---- any clip, worn on both bodies (P1_ROLLOUT §3.0 step 5)
ZORD = {'base': 10, 'socks': 18, 'shoes': 20, 'bottom': 30, 'top': 40, 'outer': 50, 'acc': 70, 'beard': 60, 'hair': 65,
        'glasses': 75, 'hat': 80}
TOOLS = ('_hoe', '_can', '_pick', '_axe', '_rod')
FACINGS = 'SWNE'


def clip_rows(clip):
    """farmer.json's rows for a clip: {facing: (row, frames)}, and the tool sheet it is read from ('' the walking sheet)"""
    farmer = json.load(open(os.path.join(ROOT, 'spr', 'lpc', 'farmer.json')))
    base, _, tool = clip.partition('_')
    if base not in farmer['clips'] or (tool and '_' + tool not in TOOLS):
        raise SystemExit('no clip %r (farmer.json clips, or thrust_<tool>)' % clip)
    return {f: tuple(v) for f, v in farmer['clips'][base].items()}, ('_' + tool if tool else '')


def wear(folder, b, tool, ids=None):
    """the body's layer sheets laid in the game's order: one full sheet (432x1856) as an RGBA array, and the frames drawn
    (row -> 9-bit mask: a frame every worn layer draws)"""
    import glob as _g
    names = sorted(os.path.basename(p)[:-5] for p in _g.glob(os.path.join(folder, 'pl_*_%s.json' % b)))
    plain = [n for n in names if not any(n.endswith(t + '_' + b) for t in TOOLS)]
    if ids:
        plain = [n for n in plain if n == 'pl_base_' + b or any(n.endswith('_%s_%s' % (i, b)) for i in ids)]
    if not plain:
        return None, None
    kind = lambda n: n.split('_')[1]
    plain.sort(key=lambda n: ZORD.get(kind(n), 60))
    out = np.zeros((29 * 64, 432, 4), np.uint8)
    mask = None
    for n in plain:
        a = np.array(Image.open(os.path.join(folder, n + '.png')).convert('RGBA'))
        fr = {int(r): v for r, v in json.load(open(os.path.join(folder, n + '.json'))).get('frames', {}).items()}
        if tool:
            tn = n[:-2] + tool + '_' + b
            tp = os.path.join(folder, tn + '.png')
            if os.path.exists(tp):
                a = a.copy()
                a[12 * 64:16 * 64] = np.array(Image.open(tp).convert('RGBA'))
                tf = {int(r): v for r, v in json.load(open(os.path.join(folder, tn + '.json'))).get('frames', {}).items()}
                fr = {r: v for r, v in fr.items() if not 12 <= r < 16}
                fr.update(tf)
        op = a[..., 3] > 0
        out[op] = a[op]
        mask = fr if mask is None else {r: mask.get(r, 0) & v for r, v in fr.items() if mask.get(r, 0) & v}
    return out, mask


def today_sheet(tool):
    p = os.path.join(ROOT, 'spr', 'lpc', 'farmer%s.png' % tool)
    a = np.array(Image.open(p).convert('RGBA'))
    if a.shape[0] < 29 * 64:          # a tool sheet: rows 12-15
        full = np.array(Image.open(os.path.join(ROOT, 'spr', 'lpc', 'farmer.png')).convert('RGBA'))
        full[12 * 64:16 * 64] = a
        a = full
    return a


def cut(sheet, row, n):
    return [sheet[row * 64:(row + 1) * 64, k * 48:(k + 1) * 48] for k in range(n)]


def track(frames, facing, speed, scale=4):
    """frames carried over a ruled ground, one after the other, twice round the loop: E right, W left, S down, N up"""
    fr = frames * 2
    n = len(fr)
    side = facing in 'EW'
    W = 48 + speed * n + 8 if side else 44 * n + 4
    H = 66 if side else 64 + speed * n + 6
    rows = []
    if side:
        sheet = Image.new('RGBA', (W, 66 * n), BG)
        for i, a in enumerate(fr):
            im = Image.new('RGBA', (W, 66), BG)
            d = ImageDraw.Draw(im)
            d.line([(0, 62), (W, 62)], fill=(120, 116, 110, 255))
            for x in range(0, W, 4):
                d.point((x, 63), fill=(170, 166, 158, 255))
            x = 4 + speed * i if facing == 'E' else W - 52 - speed * i
            im.alpha_composite(Image.fromarray(a, 'RGBA'), (x, 0))
            d.text((2, 0), str(i % len(frames) + 1), fill=(236, 232, 222, 255))
            sheet.alpha_composite(im, (0, 66 * i))
    else:
        sheet = Image.new('RGBA', (W, H), BG)
        d = ImageDraw.Draw(sheet)
        for y in range(2, H, 4):
            d.line([(0, y), (W, y)], fill=(78, 75, 80, 255))
        for i, a in enumerate(fr):
            y = speed * i if facing == 'S' else speed * (n - 1 - i)
            sheet.alpha_composite(Image.fromarray(a[:, 2:46], 'RGBA'), (2 + 44 * i, y))
            d.text((4 + 44 * i, H - 11), str(i % len(frames) + 1), fill=(236, 232, 222, 255))
    return sheet.resize((sheet.width * scale, sheet.height * scale), Image.NEAREST)


def clip_judge(clip, out, dirs, speed=3, looks=None):
    os.makedirs(out, exist_ok=True)
    rows, tool = clip_rows(clip)
    tod = today_sheet(tool)
    blank = np.zeros((64, 48, 4), np.uint8)
    made = []
    for b, who in (('f', 'HER'), ('m', 'HIM')):
        sheet, mask = wear(dirs.get(b, os.path.join(ROOT, 'spr', 'sh', 'pl')), b, tool, (looks or {}).get(b))
        if sheet is None:
            print('%s: no layer sheets for this body in %s' % (who, dirs.get(b, 'spr/sh/pl')))
            continue
        srows, labels, all_new = [], [], []
        for f in FACINGS:
            if f not in rows:
                continue
            r, n = rows[f]
            new = [fr if (mask.get(r, 0) >> k) & 1 else blank for k, fr in enumerate(cut(sheet, r, n))]
            drawn = [k for k in range(n) if (mask.get(r, 0) >> k) & 1]
            srows += [new, cut(tod, r, n)]
            labels += ['%s: %s %s, frames 0-%d (%d drawn)' % (who, clip, f, n - 1, len(drawn)), 'TODAY: %s %s' % (clip, f)]
            loop = [new[k] for k in drawn if not (clip == 'walk' and k == 0)]      # walk col 0 is the standing frame
            if len(loop) > 1:
                gif_path = os.path.join(out, '%s_%s_%s.gif' % (clip, b, f))
                sample.gif(loop, gif_path)
                track(loop, f, speed).save(os.path.join(out, '%s_%s_%s_groundtrack_4x.png' % (clip, b, f)))
                made.append(gif_path)
            all_new.append(new)
        for sc in (1, 4):
            label_rows(srows, labels, sc).save(os.path.join(out, '%s_%s_strips_%dx.png' % (clip, b, sc)))
        label_rows([[C.grey(a) for a in r] for r in all_new], labels[::2], 4).save(os.path.join(out, '%s_%s_grey_4x.png' % (clip, b)))
        label_rows([[C.night(a) for a in r] for r in all_new], labels[::2], 4).save(os.path.join(out, '%s_%s_night_4x.png' % (clip, b)))
        made.append('%s_%s_strips' % (clip, b))
    print('wrote', len(made), 'pieces to', out)


if __name__ == '__main__':
    if sys.argv[1] == 'clip':
        args = sys.argv[2:]
        dirs, looks, speed = {}, {}, None
        pos = []
        i = 0
        while i < len(args):
            if args[i] == '--dir':
                k, v = args[i + 1].split('=', 1)
                dirs[k] = v
                i += 2
            elif args[i] == '--look':
                k, v = args[i + 1].split('=', 1)
                looks[k] = v.split(',')
                i += 2
            elif args[i] == '--speed':
                speed = int(args[i + 1])
                i += 2
            else:
                pos.append(args[i])
                i += 1
        if speed is None:       # only the moving clips travel; a clip done in place (slash, thrust, hurt, sit...) stays put
            speed = 3 if pos[0].partition('_')[0] in ('walk', 'run') else 0
        clip_judge(pos[0], pos[1], dirs, speed, looks)
    else:
        main(sys.argv[1])
