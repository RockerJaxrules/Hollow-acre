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
P1 B4: a tool clip (thrust_axe, thrust_pick, thrust_hoe) whose body draws the tool per frame (tools_<b>.py, sample.tool_parts) wears it, composed in
the game's order (the back part, the body, the front part, the smear on its own z), and its TODAY rows wear today's stamped
tool (src/toolfx.js ported, read only: the grip table, the 3x3 majority rotation, frame 4's smear, the fists sheet);
--notool shows the body alone. Thrust clips also get <clip>_<b>_<F>_gametiming.gif (main.js TH over 0.72 s, 400 ms at
the ready between swings) and, with a tool, today_<clip>_<F>_gametiming.gif and <clip>_<b>_<F>_soil_4x.png (the frames
over the game's own tilled soil, 1:1, then at 4x).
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
    # the per-frame tool sheets (pl_tool_<kind>_<part>_<b>, the tool layout) are not body layers: a tool clip draws its
    # tool from tools_<b>.py (sample.thrust_tool_rgba), so they are left out here
    plain = [n for n in names if not n.startswith('pl_tool_') and not any(n.endswith(t + '_' + b) for t in TOOLS)]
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


# ---- P1 B4: today's held tool, for the TODAY rows of a tool clip (src/toolfx.js, read only: TOOL_ART, TOOL_PAL, the
# grip table farmer_<tool>.json 'tool' [x, y, angle, scale, behind], toolStamp's 3x3 majority-vote rotation in 3 degree
# steps, drawSmear on frame 4 side on, the fists sheet spr/lpc/pl/pl_toolf_<tool>.png drawn after the tool where the
# grip is not behind). A Python port for the comparison only; nothing of it goes into the reset art
def today_tool_art():
    import re
    src = open(os.path.join(ROOT, 'src', 'toolfx.js')).read()
    i = src.index('const TOOL_ART={')
    body = src[i:src.index('};', i)]
    art = {}
    for m in re.finditer(r'\b(\w+):\{px:([\d.]+)(?:,py:([\d.]+))?(?:,tip:\[[^\]]*\])?,art:(\[[^\]]*\])', body):
        art[m.group(1)] = (float(m.group(2)), float(m.group(3)) if m.group(3) else None, json.loads(m.group(4)))
    pm = re.search(r'const TOOL_PAL=(\{[^;]*\});', src).group(1)
    pal = {k: tuple(v) for k, v in json.loads(re.sub(r'(\w+):', r'"\1":', pm)).items()}
    return art, pal


def tool_stamp(art, pal, name, ang, k, mir):
    """toolStamp (1x, the default grade, iron = TOOL_PAL): the view rotated about its grip, 3x3 supersampled, majority vote
    (ties to the outline K); returns {(dx, dy): rgb} about the grip"""
    import math
    px0, py, A = art[name]
    h, w = len(A), len(A[0])
    py0 = py + .5 if py is not None else h - 3.5
    ang = round(ang / 3) * 3
    k = round(k * 20) / 20
    th = (ang + 90) * math.pi / 180
    c, s = math.cos(th), math.sin(th)
    R = math.ceil(math.hypot(w, h)) + 2
    out = {}
    for dy in range(-R, R + 1):
        for dx in range(-R, R + 1):
            cnt, empty = {}, 0
            for i in range(3):
                for j in range(3):
                    x, y = dx + (i - 1) / 3, dy + (j - 1) / 3
                    u, v = x * c + y * s, (-x * s + y * c) / k
                    if mir:
                        u = -u
                    ax, ay = math.floor(px0 + u), math.floor(py0 + v)
                    # toolfx.js reads A[ay][ax]||'.': a row shorter than the first (today's hoe has 12 and 13
                    # column rows) is empty past its end
                    ch = (A[ay][ax] if ax < len(A[ay]) else '.') if 0 <= ay < h and 0 <= ax < w else '.'
                    if ch == '.':
                        empty += 1
                    else:
                        cnt[ch] = cnt.get(ch, 0) + 1
            if empty >= 5:
                continue
            best, bn = None, 0
            for ch, n in cnt.items():
                if n > bn or (n == bn and ch == 'K'):
                    best, bn = ch, n
            out[(dx, dy)] = pal[best]
    return out


def today_tool_frames(tool, f, n, body_rows):
    """today's thrust_<tool> frames in facing f, as the game draws them at 1x: the back tool, the body, the front tool, the
    fists, and frame 4's smear side on (the default look's sheets)"""
    import math
    art, pal = today_tool_art()
    grips = json.load(open(os.path.join(ROOT, 'spr', 'lpc', 'farmer_%s.json' % tool)))['tool'][f]
    fists = np.array(Image.open(os.path.join(ROOT, 'spr', 'lpc', 'pl', 'pl_toolf_%s.png' % tool)).convert('RGBA'))
    r = {'N': 12, 'W': 13, 'S': 14, 'E': 15}[f]
    out = []
    PX, PY = PAD
    H, W = 64 + PY + PAD_BOTTOM, 48 + 2 * PX
    for k in range(n):
        gx, gy, ang, sc, behind = grips[k]
        gx, gy = gx + PX, gy + PY
        name = tool + '_f' if f in 'SN' and tool + '_f' in art else tool
        st = tool_stamp(art, pal, name, ang, sc, f == 'W')
        fr = np.zeros((H, W, 4), np.uint8)
        lay = np.zeros((H, W, 4), np.uint8)
        if k == 4 and f in 'EW':       # drawSmear(g, gx, gy, a0, a1, 1, 19) before the tool, 1x
            a0, a1 = grips[3][2], ang
            if f == 'W' and a1 > a0:
                a1 -= 360
            if f != 'W' and a1 < a0:
                a1 += 360
            for i in range(2, 23):
                aa = (a0 + (a1 - a0) * i / 22) * math.pi / 180
                for rr, col in ((19, (250, 246, 232, 217)), (18, (214, 206, 186, 153))):
                    x, y = round(gx + math.cos(aa) * rr), round(gy + math.sin(aa) * rr)
                    if 0 <= x < W and 0 <= y < H:
                        lay[y, x] = col
        for (dx, dy), rgb in st.items():
            x, y = gx + dx, gy + dy
            if 0 <= x < W and 0 <= y < H:
                lay[y, x, :3] = rgb
                lay[y, x, 3] = 255
        def put(dst, src):
            a = src[..., 3:4].astype(float) / 255
            dst[..., :3] = (src[..., :3] * a + dst[..., :3] * (1 - a)).astype(np.uint8)
            dst[..., 3] = np.maximum(dst[..., 3], src[..., 3])
        if behind:
            put(fr, lay)
        put(fr, padded(body_rows[k]))
        if not behind:
            put(fr, lay)
            put(fr, padded(fists[(r - 12) * 64:(r - 11) * 64, k * 48:(k + 1) * 48]))
        out.append(fr)
    return out


# today's stamped tools reach past the 48x64 cell (the game draws them over the next tile), so a tool clip's strips
# show every frame, ours and today's, on a larger canvas: 8 px each side and above, 12 below
PAD, PAD_BOTTOM = (8, 8), 12


def padded(a):
    out = np.zeros((64 + PAD[1] + PAD_BOTTOM, 48 + 2 * PAD[0], 4), np.uint8)
    out[PAD[1]:PAD[1] + 64, PAD[0]:PAD[0] + 48] = a
    return out


# the game's thrust timing at its shortest action (main.js TH over 0.72 s), ms per frame, and the rest between swings
THRUST_MS = [60, 90, 100, 100, 50, 140, 90, 100]
THRUST_REST_MS = 400


def gif_timed(frames_rgba, path, durs, scale=4, bg=(58, 56, 62)):
    ims = []
    for a in frames_rgba:
        im = Image.new('RGB', (a.shape[1], a.shape[0]), bg)
        im.paste(Image.fromarray(a, 'RGBA'), (0, 0), Image.fromarray(a, 'RGBA'))
        ims.append(im.resize((im.width * scale, im.height * scale), Image.NEAREST))
    ims[0].save(path, save_all=True, append_images=ims[1:], duration=durs, loop=0, disposal=2)


# ---- P1 B4 hoe round 5: a tool clip's frames over the game's own tilled soil (both round 4 critics had no soil to judge the
# bite, the furrow and the clods against). The farm's tilled square is painted in code, not a sprite: src/main.js soilTile
# (a dry square, every neighbour tilled: no bank or rim) from src/world.js hash, ported here read only and checked pixel
# for pixel against the JS (four field squares, 0 px). The game draws it at 32 px a square at the same 1x as her 48x64
# frames (world.js PPM 32, the player drawn 48x64 at X-24, Y-60), so the frames sit on it 1:1, then the view is scaled up
SOIL_I0, SOIL_J0 = 3, 2      # the farm field's squares (world.js FIELD: 10 x 8 squares from i 0, j 0)


def _i32(v):
    v &= 0xffffffff
    return v - (1 << 32) if v & 0x80000000 else v


def soil_hash(x, z):
    """src/world.js hash(x, z), exactly (Math.imul is a 32-bit multiply)"""
    h = _i32(((int(x) * 374761393 + int(z) * 668265263) & 0xffffffff) * 1274126177)
    h = _i32(h ^ ((h & 0xffffffff) >> 13))
    h = _i32((h & 0xffffffff) * 1103515245)
    return ((h & 0xffffffff) & 0xffff) / 65535


def soil_tile(i, j):
    """src/main.js soilTile(i, j, up, dn, lf, rt, wet) for a dry square with every neighbour tilled: 32x32 RGBA"""
    base, dark, light = (112, 74, 46), (84, 54, 32), (140, 98, 62)
    D = np.zeros((32, 32, 4), np.uint8)
    for y in range(32):
        for x in range(32):
            wx, wy = i * 32 + x, j * 32 + y
            n = soil_hash(wx >> 1, wy >> 1)
            col = light if n > .82 else dark if n < .18 else base
            fy = (wy + ((wx >> 3) & 1)) % 11
            if fy == 0:
                col = dark
            elif fy == 1:
                col = tuple(c * .92 for c in col)
            elif fy == 2:
                col = light
            D[y, x] = [int(np.floor(c + .5)) for c in col] + [255]
    for k2 in range(4):
        h = soil_hash(i * 13 + k2, j * 7 + k2 * 3)
        cx, cy = 3 + int((h * 97) % 26), 4 + int((h * 61) % 23)
        D[cy, cx:cx + 2] = light + (255,)
        D[cy + 1, cx:cx + 2] = dark + (255,)
    return D


def soil_view(frames, path, scale=4, gap=8):
    """one facing's frames side by side on one stretch of tilled soil (gap px of soil round each), numbered above"""
    w, h = gap + len(frames) * (48 + gap), 64 + 2 * gap
    ground = np.zeros((h, w, 4), np.uint8)
    for ty in range(h // 32 + 1):
        for tx in range(w // 32 + 1):
            t = soil_tile(SOIL_I0 + tx, SOIL_J0 + ty)
            ground[ty * 32:ty * 32 + 32, tx * 32:tx * 32 + 32] = t[:h - ty * 32, :w - tx * 32]
    im = Image.fromarray(ground, 'RGBA')
    for k, a in enumerate(frames):
        im.alpha_composite(Image.fromarray(a, 'RGBA'), (gap + k * (48 + gap), gap))
    im = im.resize((w * scale, h * scale), Image.NEAREST)
    out = Image.new('RGBA', (im.width, im.height + 14), BG)
    out.alpha_composite(im, (0, 14))
    d = ImageDraw.Draw(out)
    for k in range(len(frames)):
        d.text(((gap + k * (48 + gap)) * scale, 1), str(k), fill=(236, 232, 222, 255))
    out.save(path)


def clip_judge(clip, out, dirs, speed=3, looks=None, notool=False):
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
        # P1 B4: a tool clip the body draws per frame (sample.tool_parts: tools_<b>.py) wears its tool, composed in the
        # game's order (the back part, the body, the front part, the smear); TODAY's rows wear today's stamped tool
        kind = tool[1:]
        per_frame = bool(kind) and not notool and any(sample.tool_parts(b, kind, f, 0) for f in FACINGS)
        for f in FACINGS:
            if f not in rows:
                continue
            r, n = rows[f]
            new = [fr if (mask.get(r, 0) >> k) & 1 else blank for k, fr in enumerate(cut(sheet, r, n))]
            drawn = [k for k in range(n) if (mask.get(r, 0) >> k) & 1]
            today = cut(tod, r, n)
            if per_frame:
                # P1 B4 pick round 3: a tool with its own body table for this facing (sample.tool_table) wears that body,
                # composed from the parts in the sample's own look, until the sheet writer lays each tool's own table into
                # its _<tool> sheets (the sheets here carry the shared table there)
                own = sample.tool_table(b, kind, f) and not (looks or {}).get(b)
                new = [sample.thrust_tool_rgba(b, f, k, kind, body=None if own else fr) if k in drawn else fr
                       for k, fr in enumerate(new)]
                today = today_tool_frames(kind, f, n, today)
            srows += [[padded(a) for a in new], today] if per_frame else [new, today]
            labels += ['%s: %s %s, frames 0-%d (%d drawn)%s' % (who, clip, f, n - 1, len(drawn), ' with the %s per frame' % kind if per_frame else ''),
                       'TODAY: %s %s%s' % (clip, f, ' with today\'s stamped %s' % kind if per_frame else '')]
            loop = [new[k] for k in drawn if not (clip == 'walk' and k == 0)]      # walk col 0 is the standing frame
            if len(loop) > 1:
                gif_path = os.path.join(out, '%s_%s_%s.gif' % (clip, b, f))
                sample.gif(loop, gif_path)
                track(loop, f, speed).save(os.path.join(out, '%s_%s_%s_groundtrack_4x.png' % (clip, b, f)))
                made.append(gif_path)
                if clip.startswith('thrust') and len(drawn) == n:
                    # the game's timing: the swing once over 0.72 s, then the ready pose between swings
                    gif_timed(new, os.path.join(out, '%s_%s_%s_gametiming.gif' % (clip, b, f)),
                              [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:])
                    if per_frame:
                        gif_timed(today, os.path.join(out, 'today_%s_%s_gametiming.gif' % (clip, f)),
                                  [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:])
                        # hoe round 5: the frames over the game's tilled soil, at 4x
                        soil_view(new, os.path.join(out, '%s_%s_%s_soil_4x.png' % (clip, b, f)))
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
        notool = '--notool' in args
        args = [a for a in args if a != '--notool']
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
        clip_judge(pos[0], pos[1], dirs, speed, looks, notool)
    else:
        main(sys.argv[1])
