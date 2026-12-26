#!/usr/bin/env python3
"""can_judge.py: the blind critics' folder for HER WATERING CAN facing S and N (P1 B4, the pour drawn after two concept
rounds, concepts_can.py), with TODAY'S can hidden among the pieces: no labels, no names.

    python3 -I can_judge.py build <folder>      the folder (round 2: judge/can_SN_r2): four pieces, p1-p4, each one facing of one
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

PIECES = (('p1', 'ours', 'N'), ('p2', 'today', 'S'), ('p3', 'today', 'N'), ('p4', 'ours', 'S'))     # round 2's key: say it to nobody
ROW = {'N': 12, 'S': 14}            # today's `_can` sheet: its thrust rows facing N and S
LIGHT = (228, 223, 214, 255)
BACK = (58, 56, 62, 255)
STEPS = (40, 30, 40, 30)            # a pour frame's four steps, ms (a GIF's times are in 10 ms steps)


def frames(who, f, t=0.0):
    """the piece's 8 frames at clock t into each frame (RGBA, the can's padded canvas)"""
    if who == 'ours':
        return [ours(f, k, t) for k in range(8)]
    return J.today_can_frames(f, 8, J.cut(J.today_sheet('_can'), ROW[f], 8), t)


def ours(f, k, t=0.0):
    """our frame k on the can's padded canvas, composed here because the can's parts lie in its own 64 px tool cell (judge.py's
    compositor clips at her 48): the back part, her body, the front part, and on the pour frames the engine's own water from
    the frame's tip to where the art's table says (tools_f.CAN_STREAM: the tip + (dx, dy))"""
    import sample, tools_f as TF
    PX, PY = J.CAN_PAD
    H, W = 64 + PY + J.CAN_PAD_BOTTOM, 48 + 2 * PX
    pal = dict(TF.PAL, **{c: '#%02x%02x%02x' % v for c, v in J.can_metal().items()})
    e = TF.CAN[f][k]
    x0, y0 = e['origin']
    out = np.zeros((H, W, 4), np.uint8)
    part = lambda rows: C.render(C.compose([(C.part(rows), x0 + PX, y0 + PY)], W, H), pal)
    if e.get('back'):
        sample.over(out, part(e['back']))
    body = np.zeros((H, W, 4), np.uint8)
    body[PY:PY + 64, PX:PX + 48] = C.render(C.compose(sample.thrust_frame('f', f, k, 'can')), C.PAL['f'])
    sample.over(out, body)
    if e.get('front'):
        sample.over(out, part(e['front']))
    if k in J.CAN_POUR:
        tx, ty = e['tip'][0] + PX, e['tip'][1] + PY
        dx, dy = TF.CAN_STREAM[f]
        water(out, (tx, ty), (tx + dx, ty + dy), t + k * .15, TF.CAN_WATER[k])
    return out


def water(dst, frm, to, t, phase):
    """the engine's stream (judge.water_stream, toolfx.js waterStream ported) with the weight the art's table asks for: 'full'
    is the engine's own; 'first' is its upper half only, nothing landed; 'last' is one short piece of it still falling over
    the wet patch and the puddle it left, no hopping drops. The dabs, their path and their colours are the engine's"""
    import math
    if phase == 'full':
        return J.water_stream(dst, frm, to, t)
    jr = lambda v: int(math.floor(v + .5))
    (x0, y0), (x1, y1) = frm, to
    lo, hi = (0.0, 0.5) if phase == 'first' else (0.62, 0.82)
    if phase == 'last':
        J._fill(dst, jr(x1) - 4, jr(y1), 9, 2, (28, 16, 8), .32)
        J._fill(dst, jr(x1) - 3, jr(y1) + 2, 7, 1, (28, 16, 8), .32)
        J._fill(dst, jr(x1) - 2, jr(y1) + 1, 5, 1, (168, 212, 240))
    n = max(16, math.ceil(math.hypot(x1 - x0, y1 - y0) / 1.5))
    for i in range(n):
        u = ((i / n) + t * 2.2) % 1
        if not lo <= u <= hi:
            continue
        x, y = x0 + (x1 - x0) * math.sqrt(u), y0 + (y1 - y0) * u * u
        hh = max(1, min(3, jr(y1) - jr(y)))
        J._fill(dst, jr(x), jr(y), 2, hh, (230, 244, 255) if (i + int(math.floor(t * 13.3))) % 4 == 0 else (122, 184, 224))
        if hh > 1:
            J._fill(dst, jr(x) + 1, jr(y) + 1, 1, hh - 1, (74, 134, 184))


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


LOCK_STREAM = {'S': [-2, None], 'N': [7, 10]}       # the lock's "stream": facing S the row is the watered square's own (the game's aim)


def lock(f, rnd):
    """write the can's stand-in lock for facing f: locked/thrust_can_<f>_r<rnd> in the tool locks' format (her body frames
    48x64, the frames composed with the can in the can's own cell, tools.json with the cell and the row's own water)"""
    import json, sample, sheet, tools_f as TF
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'locked', 'thrust_can_%s_r%d' % (f, rnd))
    os.makedirs(d, exist_ok=True)
    for k in range(8):
        body = C.render(C.compose(sample.thrust_frame('f', f, k, 'can')), C.PAL['f'])
        Image.fromarray(body, 'RGBA').save(os.path.join(d, 'f_thrust_%s_%d.png' % (f, k)), optimize=True)
        Image.fromarray(sample.thrust_tool_rgba('f', f, k, 'can'), 'RGBA').save(os.path.join(d, 'f_thrust_can_%s_%d.png' % (f, k)),
                                                                              optimize=True)
    J = {'tool': 'can', 'facing': f, 'round': rnd, 'cell': list(TF.CELL['can']), 'stream': LOCK_STREAM[f],
         'water': {str(k): v for k, v in sorted(TF.CAN_WATER.items())},
         'frames': [sheet.tool_entry(sample.tool_parts('f', 'can', f, k)) for k in range(8)]}
    json.dump(J, open(os.path.join(d, 'tools.json'), 'w'), indent=1)
    print('wrote', d)


if __name__ == '__main__':
    if sys.argv[1] == 'lock':
        lock(sys.argv[2], int(sys.argv[3]))
    elif sys.argv[1] == 'build':
        build(sys.argv[2])
        print('key (not in the folder): ' + ', '.join('%s = %s %s' % p for p in PIECES))
    elif sys.argv[1] == 'verify':
        sys.exit(1 if verify(sys.argv[2]) else 0)
