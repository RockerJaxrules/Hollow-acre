#!/usr/bin/env python3
"""judge.py: build the reset sample's critic folder (gitignored) from the hand-typed parts.

    SH_LIB=<scratchpad>/references/sunhaven_full python3 -I judge.py <judge folder>

Writes: ours_1x.png / ours_4x.png (both bodies: idle S W N E, walk S 1-8, walk E 1-8), the walk strips and a looping GIF
of each walk, today_vs_new_1x.png / _3x.png, ours_grey_4x.png, ours_night_4x.png, the crate (1x, 4x, grey, night),
sh_ref.png (Sun Haven NPC sprites beside ours at 1:1, built by ../sh/shref.py; Sun Haven pixels stay in this folder only),
measures.json (shmeasure at the native scale) and nothing else. The brief is written by hand.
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


if __name__ == '__main__':
    main(sys.argv[1])
