#!/usr/bin/env python3
"""can_judge.py: the blind critics' folder for HER WATERING CAN facing S and N (P1 B4, the pour drawn after two concept
rounds, concepts_can.py), with TODAY'S can hidden among the pieces: no labels, no names.

    python3 -I can_judge.py build <folder>      the folder (judge/can_SN_r1): four pieces, p1-p4, each one facing of one
                                                version; the key (which piece is which) is printed, never written there
    python3 -I can_judge.py verify <folder>     rebuild it and compare byte for byte (brief.txt and any file not built
                                                here, the coordinator's own pieces, left out)

Each piece is the 8 frames of the watering as the game shows them at 1x: the body, the can and, on the pour frames 3-6, the
engine's own water from the piece's tip (judge.py's port of toolfx.js waterStream), on the can's padded canvas. Ours are
tools_f.CAN on grids_f.THRUST_CAN_<F> (judge.thrust_can_rgba); today's are the `_can` sheet's rows with today's stamped can
(judge.today_can_frames). Per piece: p<n>_strip_1x.png and _4x.png (frames 0-7 on the farm's tilled soil), p<n>_plain_4x.png
(on a plain light ground), p<n>_grey_4x.png and p<n>_night_4x.png (the soil strip in grey and by moonlight), and
p<n>_timed_1x.gif and _4x.gif (the game's timing, 137.5 ms a frame, each pour frame in four steps so the water flows, a 400
ms hold on frame 0); all_1x.png and all_4x.png hold the four strips. Read only over judge, sample, core and the art.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import core as C
import judge as J

PIECES = (('p1', 'today', 'S'), ('p2', 'ours', 'N'), ('p3', 'ours', 'S'), ('p4', 'today', 'N'))     # the key: say it to nobody
ROW = {'N': 12, 'S': 14}            # today's `_can` sheet: its thrust rows facing N and S
LIGHT = (228, 223, 214, 255)
BACK = (58, 56, 62, 255)
STEPS = (40, 30, 40, 30)            # a pour frame's four steps, ms (a GIF's times are in 10 ms steps)


def frames(who, f, t=0.0):
    """the piece's 8 frames at clock t into each frame (RGBA, the can's padded canvas)"""
    if who == 'ours':
        return [J.thrust_can_rgba('f', f, k, t=t) for k in range(8)]
    return J.today_can_frames(f, 8, J.cut(J.today_sheet('_can'), ROW[f], 8), t)


def on(ground, a):
    out = ground.copy()
    o = a[..., 3] > 0
    al = a[o, 3:4].astype(float) / 255
    out[o, :3] = np.round(a[o, :3] * al + out[o, :3] * (1 - al)).astype(np.uint8)
    return out


def strip(fr, soil=True):
    h, w = fr[0].shape[:2]
    if soil:
        g = J.soil_canvas(len(fr) * w, h)
    else:
        g = np.zeros((h, len(fr) * w, 4), np.uint8)
        g[:] = LIGHT
    for k, a in enumerate(fr):
        g[:, k * w:(k + 1) * w] = on(g[:, k * w:(k + 1) * w], a)
    return g


def numbered(a, scale, tag=''):
    im = Image.fromarray(a, 'RGBA').resize((a.shape[1] * scale, a.shape[0] * scale), Image.NEAREST)
    out = Image.new('RGBA', (im.width, im.height + 12), BACK)
    out.alpha_composite(im, (0, 12))
    d = ImageDraw.Draw(out)
    w = im.width // 8
    for k in range(8):
        d.text((k * w + 2, 0), ('%s  %d' % (tag, k)) if k == 0 and tag else str(k), fill=(236, 232, 222, 255))
    return out


def gif(who, f, path, scale):
    ims, durs = [], []
    for k in range(8):
        n = 4 if k in J.CAN_POUR else 1
        for j in range(n):
            a = frames(who, f, j * 0.1375 / n)[k]
            g = on(J.soil_canvas(a.shape[1], a.shape[0]), a)
            ims.append(Image.fromarray(g, 'RGBA').convert('RGB').resize((g.shape[1] * scale, g.shape[0] * scale), Image.NEAREST))
            durs.append((STEPS[j] if n > 1 else 140) + (J.CAN_REST_MS if k == 0 else 0))
    ims[0].save(path, save_all=True, append_images=ims[1:], duration=durs, loop=0, disposal=2)


def build(out):
    os.makedirs(out, exist_ok=True)
    rows = []
    for name, who, f in PIECES:
        fr = frames(who, f)
        s = strip(fr)
        rows.append((name, s))
        for sc in (1, 4):
            numbered(s, sc, name).save(os.path.join(out, '%s_strip_%dx.png' % (name, sc)))
            gif(who, f, os.path.join(out, '%s_timed_%dx.gif' % (name, sc)), sc)
        numbered(strip(fr, soil=False), 4, name).save(os.path.join(out, '%s_plain_4x.png' % name))
        numbered(C.grey(s), 4, name).save(os.path.join(out, '%s_grey_4x.png' % name))
        numbered(C.night(s), 4, name).save(os.path.join(out, '%s_night_4x.png' % name))
    for sc in (1, 4):
        ims = [numbered(s, sc, name) for name, s in rows]
        allim = Image.new('RGBA', (ims[0].width, sum(i.height for i in ims)), BACK)
        y = 0
        for i in ims:
            allim.alpha_composite(i, (0, y))
            y += i.height
        allim.save(os.path.join(out, 'all_%dx.png' % sc))


def verify(have):
    import tempfile, filecmp
    with tempfile.TemporaryDirectory() as tmp:
        build(tmp)
        mine = sorted(os.listdir(tmp))
        diff = [x for x in mine if not os.path.exists(os.path.join(have, x))
                or not filecmp.cmp(os.path.join(tmp, x), os.path.join(have, x), shallow=False)]
        print('%d files rebuilt, %s' % (len(mine), 'all the same byte for byte' if not diff else 'DIFFERENT %s' % diff))
        return len(diff)


if __name__ == '__main__':
    if sys.argv[1] == 'build':
        build(sys.argv[2])
        print('key (not in the folder): ' + ', '.join('%s = %s %s' % p for p in PIECES))
    elif sys.argv[1] == 'verify':
        sys.exit(1 if verify(sys.argv[2]) else 0)
