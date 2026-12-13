#!/usr/bin/env python3
"""owner.py: the reset sample's owner sheet (gitignored: it shows Sun Haven pixels beside ours).

    SH_LIB=<scratchpad>/references/sunhaven_full python3 -I owner.py <judge>/reset_owner scores.json [<judge>/reset_sample_rN]

scores.json: {"lines": ["her: 7.0 against Sun Haven's 7.5 ...", ...]} (the critic's ruling, as relayed).
Writes reset_owner.png (ours beside Sun Haven at 1:1, shown at 1x and 3x; the walk strips; the crate beside Sun Haven
crates; the scores), the four walk GIFs and README.txt.
"""
import json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
import core as C
import sample, crate

BG, INK, SH_INK, OURS_INK = (40, 38, 44, 255), (236, 232, 222, 255), (255, 214, 140, 255), (150, 220, 255, 255)
SH_NPCS = ['Jordan', 'Lynn', 'Liam', 'Julie']
SH_CRATES = ['Empty_Crate_native_fit', 'Breakable_Shipping_Crate_native', 'Wooden_Crate_Of_Records_native']


def trim(a):
    ys, xs = np.nonzero(a[..., 3] > 0)
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def row(items, scale, gap=6):
    """items: [(label, ink, rgba)] -> an image, bottoms aligned"""
    H = max(a.shape[0] for _, _, a in items) * scale
    W = sum(a.shape[1] * scale + gap * scale for _, _, a in items)
    out = Image.new('RGBA', (max(W, 10), H + 16), BG)
    d = ImageDraw.Draw(out)
    x = 0
    for lab, ink, a in items:
        im = Image.fromarray(a, 'RGBA').resize((a.shape[1] * scale, a.shape[0] * scale), Image.NEAREST)
        out.alpha_composite(im, (x, 16 + H - im.height))
        if scale > 1:
            d.text((x, 2), lab, fill=ink)
        x += im.width + gap * scale
    return out


def main(out, scores_path, judged=None):
    lib = os.environ.get('SH_LIB')
    os.makedirs(out, exist_ok=True)
    sc = json.load(open(scores_path))
    rgba = {b: {n: C.render(ch, C.PAL[b]) for n, ch in sample.build(b).items()} for b in sample.BODIES}
    npc = os.path.join(lib, 'world_sprites', 'npc_static_sprites')
    sh = [(n, SH_INK, np.array(Image.open(os.path.join(npc, n + '_native.png')).convert('RGBA'))) for n in SH_NPCS]
    ours = [('OURS her', OURS_INK, trim(rgba['f']['idle_S'])), ('OURS him', OURS_INK, trim(rgba['m']['idle_S'])),
            ('her E', OURS_INK, trim(rgba['f']['idle_E'])), ('him E', OURS_INK, trim(rgba['m']['idle_E']))]
    fd = os.path.join(lib, 'buildings', 'furniture_decor')
    shc = [(n.split('_native')[0], SH_INK, trim(np.array(Image.open(os.path.join(fd, n + '.png')).convert('RGBA'))))
           for n in SH_CRATES]
    _, ca = crate.compose(True)
    panels = []
    for s in (1, 3):
        panels.append(('Sun Haven NPCs (gold) beside ours (blue) at 1:1, shown at %dx' % s, row(sh + ours, s)))
    for b, who in (('f', 'her'), ('m', 'him')):
        for f in ('S', 'E'):
            fr = [rgba[b]['idle_' + f]] + [rgba[b]['walk_%s_%d' % (f, k)] for k in range(1, 9)]
            panels.append(('%s: idle %s, then the walk %s frames 1-8 (3x)' % (who, f, f),
                           row([('', OURS_INK, a[12:64, 8:40]) for a in fr], 3, gap=2)))
    for s in (1, 3):
        panels.append(('Sun Haven crates beside our crate at 1:1, shown at %dx' % s, row(shc + [('OURS crate', OURS_INK, trim(ca))], s)))
    lines = sc.get('lines', [])
    W = max(p.width for _, p in panels) + 24
    H = sum(p.height + 22 for _, p in panels) + 40 + 16 * (len(lines) + 2)
    sheet = Image.new('RGBA', (W, H), BG)
    d = ImageDraw.Draw(sheet)
    y = 8
    d.text((12, y), 'Hollow Acre art reset, first sample: the player and a crate at Sun Haven\'s own pixel density '
                    '(1 art px = 1 game unit, compared 1:1)', fill=INK)
    y += 22
    for lab, p in panels:
        d.text((12, y), lab, fill=INK)
        sheet.alpha_composite(p, (12, y + 14))
        y += p.height + 22
    d.text((12, y), 'Blind critic scores (question a: does it belong beside Sun Haven? / question b: beats today?):', fill=INK)
    y += 16
    for ln in lines:
        d.text((24, y), ln, fill=INK)
        y += 16
    sheet.save(os.path.join(out, 'reset_owner.png'))
    jd = judged or os.path.join(HERE, '..', 'judge', 'reset_sample_r1')   # the round whose walks are shown
    for b in 'fm':
        for f in 'SE':
            g = '%s_walk_%s.gif' % (b, f)
            if os.path.exists(os.path.join(jd, g)):
                shutil.copy(os.path.join(jd, g), os.path.join(out, g))
    with open(os.path.join(out, 'README.txt'), 'w') as fh:
        fh.write('reset_owner.png: our new player (her and him) and a crate beside Sun Haven at the same pixel size.\n'
                 'f_walk_S.gif, f_walk_E.gif, m_walk_S.gif, m_walk_E.gif: the walks looping (4x).\n'
                 'Scores:\n' + '\n'.join('  ' + ln for ln in lines) + '\n')
    print('wrote', os.path.join(out, 'reset_owner.png'))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
