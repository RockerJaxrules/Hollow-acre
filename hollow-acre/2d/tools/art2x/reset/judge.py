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
P1 B4 pick S and N round 1: thrust_pick's S and N views wear the ROCK the pick breaks (the farm's field stone, the game's
own art) at the rock's own spots, as the axe's wear the stump (rock_views: <clip>_<b>_<S|N>_rock_1x/_4x.png the main view
over TODAY's, _rock_grey_4x.png, _rock_night_4x.png, _rock_gametiming.gif, today_<clip>_<S|N>_rock_gametiming.gif and the
soil view with the rock), and <clip>_<b>_SN_grades_4x.png shows them in the pick's grades (iron, its first, is the drawn one).
P1 B4 can round 1: thrust_can draws the can per frame where tools_<b>.py has CAN, on a wider canvas (16 px each side, 32
below) so the engine's water (toolfx.js waterStream, ported) shows landing on the square in front: today's rows with
today's stamped can and its water, ours with the water from our per-frame tip; its gametiming GIFs use the can's own
timing (8 even frames over 1.1 s, each pour frame in 4 steps so the stream flows) and its soil views show the water on
the tilled soil.
P1 B4 rod round 1: thrust_rod draws the rod per frame where tools_<b>.py has ROD, on a padded canvas, with the engine's
fishing line and float (fish3.js fishDraw, toolfx.js fishLine and fish2.js fishFloat, ported) from the drawn tip, each
frame at its moment of one cast (ROD_LINE); today's rows draw today's rod (toolfx.js drawRod at 1x) at its grips. Its
gametiming GIFs play one cast at the fishing's own timing (ROD_SEQ) on a wide canvas, and <clip>_<b>_<E|W>_rods_4x.png
shows frames 3, 5 and 7 in the game's four rods (the shaft's two keys as ROD_COL's pairs).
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


# ---- P1 B4 axe S round 1: the TARGET in the shot. Chopping, the game walks her up to what she chops; facing S it is drawn
# in front of her (nearer the camera, so after her), and the stump is the farm's felled maple's (spr/lpc/obj/
# stump_of_maple_orange.png, its anchor at (18, 18), as the game draws it: drawSpr at the object's foot). OWNER_QUEUE decision
# 17 (refined): under ?sh=1 she stops with the stump's base 15 px (0.46 m) under her feet facing S, and her drawn tool's front
# part, smear, slit and chips are drawn OVER the stump on the hit (frames 5-6); today's game (the flag off) stops her with
# the base 24 px (0.74 m) under her feet (game.js startAnim's walk-in, econ.js treeChop: 0.3 + 0.34 m from the collision
# point 0.1 m north of the base). So the thrust_axe S views (the strips' stump view, the soil view, a game-timing GIF) wear the
# stump at those spots: ours at 15 px, TODAY's at 24 px, over her but under our axe's front part and smear on 5-6
STUMP_PNG = os.path.join(ROOT, 'spr', 'lpc', 'obj', 'stump_of_maple_orange.png')
STUMP_DS = {'new': 15, 'today': 24}
STUMP_OVER = (5, 6)
STUMP_PAD, STUMP_BOTTOM = (8, 8), 36            # her frame on a canvas 8 px each side and above, 36 below (the stump's foot)


def tool_fx_mask(b, f, k, kind):
    """the pixels of frame k's front part and 'top' smear (what the game draws over the stump on the hit)"""
    e = sample.tool_parts(b, kind, f, k)
    m = np.zeros((64, 48), bool)
    if not e:
        return m
    x0, y0 = e['origin']
    if e.get('front'):
        m |= sample.tool_rgba(b, e['front'], x0, y0)[..., 3] > 0
    sm = e.get('smear')
    if sm and sm[3] == 'top':
        m |= sample.tool_rgba(b, sm[2], sm[0], sm[1])[..., 3] > 0
    return m


def stump_shot(a, ds, fx=None, png=None, anchor=(18, 18)):
    """a frame (48x64, or padded with PAD) on the stump canvas, the stump at its spot ds px under her feet drawn over her,
    then the pixels fx (her axe's front part and smear on the hit) over the stump again. png, anchor: another target's
    sprite and its anchor in it (pick S round 1: the rock), the stump's by default"""
    PX, PY = STUMP_PAD
    out = np.zeros((64 + PY + STUMP_BOTTOM, 48 + 2 * PX, 4), np.uint8)
    if a.shape[:2] == (64, 48):
        out[PY:PY + 64, PX:PX + 48] = a
    else:                                       # a padded strip frame (PAD: 8 each side and above)
        out[PY - PAD[1]:PY - PAD[1] + a.shape[0], PX - PAD[0]:PX - PAD[0] + a.shape[1]] = a[:, :]
    st = np.array(Image.open(png or STUMP_PNG).convert('RGBA'))
    x0, y0 = PX + 24 - anchor[0], PY + 60 + ds - anchor[1]
    sl = out[y0:y0 + st.shape[0], x0:x0 + st.shape[1]]
    o = st[..., 3] > 0
    sl[o] = st[o]
    if fx is not None and fx.any():
        body = out.copy()
        body[PY:PY + 64, PX:PX + 48] = a if a.shape[:2] == (64, 48) else a[PAD[1]:PAD[1] + 64, PAD[0]:PAD[0] + 48]
        m = np.zeros(out.shape[:2], bool)
        m[PY:PY + 64, PX:PX + 48] = fx
        out[m] = body[m]
    return out


def on_ground(a, rgb):
    g = np.zeros_like(a)
    g[..., :3] = rgb
    g[..., 3] = 255
    o = a[..., 3] > 0
    g[o] = a[o]
    return g


def soil_canvas(w, h):
    ground = np.zeros((h, w, 4), np.uint8)
    for ty in range(h // 32 + 1):
        for tx in range(w // 32 + 1):
            t = soil_tile(SOIL_I0 + tx, SOIL_J0 + ty)
            ground[ty * 32:ty * 32 + 32, tx * 32:tx * 32 + 32] = t[:h - ty * 32, :w - tx * 32]
    return ground


# P1 B4 axe S round 3: the kept round shown under ours as context in the S stump view (round 2's critic folder showed round
# 1's; round 3's shows round 2's; round 4's shows round 3's)
AXE_S_CONTEXT = 3


def axe_s_round(b, n=AXE_S_CONTEXT):
    """P1 B4 axe S: kept ROUND n's S swing (tools_<b>.AXE_S_R<n> on grids_<b>.THRUST_AXE_S_R<n>, both kept for the record),
    composed in the game's order as sample.thrust_tool_rgba does, each frame with its front-and-smear mask for the stump
    view; None where the body keeps no such round. Shown in the next round's critic folder as context only"""
    m = sample.tools_of(b)
    tab = getattr(sample.BODIES[b], 'THRUST_AXE_S_R%d' % n, None)
    axe = getattr(m, 'AXE_S_R%d' % n, None) if m else None
    if not tab or not axe:
        return None
    out = []
    for k in range(8):
        body = C.render(C.compose(sample.b3a_frame(b, 'S', tab[k])), C.PAL[b])
        e = axe[k]
        x0, y0 = e['origin']
        a = np.zeros_like(body)
        mask = np.zeros((64, 48), bool)
        sm = e.get('smear')
        if sm and sm[3] == 'back':
            sample.over(a, sample.tool_rgba(b, sm[2], sm[0], sm[1]))
        if e.get('back'):
            sample.over(a, sample.tool_rgba(b, e['back'], x0, y0))
        sample.over(a, body)
        if e.get('front'):
            t = sample.tool_rgba(b, e['front'], x0, y0)
            sample.over(a, t)
            mask |= t[..., 3] > 0
        if sm and sm[3] == 'top':
            t = sample.tool_rgba(b, sm[2], sm[0], sm[1])
            sample.over(a, t)
            mask |= t[..., 3] > 0
        out.append((a, mask))
    return out


def axe_s_round1(b):
    """round 1's S swing (round 2's context), as axe_s_round(b, 1)"""
    return axe_s_round(b, 1)


def stump_views(b, clip, f, new, today, out):
    """the axe's S swing with the stump in the shot: <clip>_<b>_S_stump_1x/_4x.png (ours at decision 17's spot over TODAY's
    at today's, on the plain light ground and on the farm's tilled soil), <clip>_<b>_S_soil_4x.png (ours on the soil with
    the stump) and <clip>_<b>_S_stump_gametiming.gif (on the soil, at the game's timing). Axe S rounds 2-4: where the body
    keeps the context round (axe_s_round, AXE_S_CONTEXT: round 4 shows round 3's), its swing is shown under ours as
    context, at the same spot, on both grounds, and as its own game-timing GIF (<clip>_<b>_S_round<n>_stump_gametiming.gif)"""
    kind = clip.partition('_')[2]
    ours = [stump_shot(a, STUMP_DS['new'], tool_fx_mask(b, f, k, kind) if k in STUMP_OVER else None)
            for k, a in enumerate(new)]
    tod = [stump_shot(a, STUMP_DS['today']) for a in today]
    r1 = axe_s_round(b) if (kind, f) == ('axe', 'S') else None
    n = AXE_S_CONTEXT
    r1 = [stump_shot(a, STUMP_DS['new'], mk if k in STUMP_OVER else None) for k, (a, mk) in enumerate(r1)] if r1 else None
    H, W = ours[0].shape[:2]
    soil = soil_canvas(W, H)
    on_soil = lambda a: (lambda g: (g.__setitem__(a[..., 3] > 0, a[a[..., 3] > 0]), g)[1])(soil.copy())
    light = (228, 223, 214)
    rows = [[on_ground(a, light) for a in ours], [on_ground(a, light) for a in tod],
            [on_soil(a) for a in ours], [on_soil(a) for a in tod]]
    labels = ['HER: %s %s with the stump where the new game stops her (its base 15 px under her feet), light ground' % (clip, f),
              'TODAY: %s %s with the stump where today\'s game stops her (24 px), light ground' % (clip, f),
              'HER: the same on the farm\'s tilled soil', 'TODAY: the same on the farm\'s tilled soil']
    if r1:
        rows = rows[:1] + [[on_ground(a, light) for a in r1]] + rows[1:3] + [[on_soil(a) for a in r1]] + rows[3:]
        labels = labels[:1] + ['HER, ROUND %d (context, not judged): the same swing as the last round drew it, same spot, light ground' % n] + \
            labels[1:3] + ['HER, ROUND %d (context, not judged): the same on the soil' % n] + labels[3:]
    soil_row = rows[3] if r1 else rows[2]
    for sc in (1, 4):
        label_rows(rows, labels, sc).save(os.path.join(out, '%s_%s_%s_stump_%dx.png' % (clip, b, f, sc)))
    gif_timed(soil_row, os.path.join(out, '%s_%s_%s_stump_gametiming.gif' % (clip, b, f)),
              [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:])
    if r1:
        gif_timed([on_soil(a) for a in r1], os.path.join(out, '%s_%s_%s_round%d_stump_gametiming.gif' % (clip, b, f, n)),
                  [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:])
    # her soil view, with the stump (the soil view of every other tool clip has no target)
    gap = 8
    w, h = gap + len(ours) * (W + gap), H + 2 * gap
    im = Image.fromarray(soil_canvas(w, h), 'RGBA')
    for k, a in enumerate(ours):
        im.alpha_composite(Image.fromarray(a, 'RGBA'), (gap + k * (W + gap), gap))
    im = im.resize((w * 4, h * 4), Image.NEAREST)
    o = Image.new('RGBA', (im.width, im.height + 14), BG)
    o.alpha_composite(im, (0, 14))
    d = ImageDraw.Draw(o)
    for k in range(len(ours)):
        d.text(((gap + k * (W + gap)) * 4, 1), str(k), fill=(236, 232, 222, 255))
    o.save(os.path.join(out, '%s_%s_%s_soil_4x.png' % (clip, b, f)))


# ---- P1 B4 axe N round 1: the TARGET in the shot from behind. Facing N the game walks her to the stump's south side, its
# base 17 px (0.54 m) north of her feet (game.js startAnim's walk-in, econ.js treeChop), so the stump is drawn BEHIND her
# (before her, by its base): every part of her and of her drawn axe lies over it. OWNER_QUEUE decision 17 (refined) and
# concept round 6's F3: under ?sh=1 she stands 16 px (0.50 m) WEST of the stump's centre line, so its cut top shows past
# her right side and the axe on her right lands on it; today's game (the flag off) stands her on the centre line. So the
# thrust_axe N views wear the stump at those spots: ours 16 px east of her anchor, TODAY's on it, both 17 px north
STUMP_N_DY = 17
STUMP_N_DX = {'new': 16, 'today': 0}
STUMP_N_PAD = (8, 8, 18, 8)                      # her frame on a canvas: left, top, right (the stump reaches past her
                                                # frame's right edge at 16 px), bottom


def stump_shot_n(a, dx, dy=None, png=None, anchor=(18, 18)):
    """a frame (48x64, or padded with PAD) on the facing-N stump canvas: the stump first (behind her), its anchor dx px
    east of hers and STUMP_N_DY px north of her feet, then her whole frame over it. dy, png, anchor: another distance
    north, another target's sprite and its anchor in it (pick N round 1: the rock), the stump's by default"""
    L, T, R, B = STUMP_N_PAD
    out = np.zeros((T + 64 + B, L + 48 + R, 4), np.uint8)
    st = np.array(Image.open(png or STUMP_PNG).convert('RGBA'))
    x0, y0 = L + 24 + dx - anchor[0], T + 60 - (STUMP_N_DY if dy is None else dy) - anchor[1]
    sl = out[y0:y0 + st.shape[0], x0:x0 + st.shape[1]]
    o = st[..., 3] > 0
    sl[o] = st[o]
    if a.shape[:2] == (64, 48):
        her = np.zeros_like(out)
        her[T:T + 64, L:L + 48] = a
    else:                                       # a padded strip frame (PAD: 8 each side and above)
        her = np.zeros_like(out)
        h, w = min(a.shape[0], out.shape[0] - (T - PAD[1])), min(a.shape[1], out.shape[1] - (L - PAD[0]))
        her[T - PAD[1]:T - PAD[1] + h, L - PAD[0]:L - PAD[0] + w] = a[:h, :w]
    m = her[..., 3] > 0
    out[m] = her[m]
    return out


# P1 B4 axe N round 3: the kept round shown under ours as context in the N stump view (round 2's critic folder showed round
# 1's; round 3's shows round 2's; round 4's, a targeted round on 5-6, shows round 3's; round 5's shows round 4's)
AXE_N_CONTEXT = 4
# the names a kept finished round goes by where 'R<n>' is taken: tools_f.AXE_N_R4 is the PARKED working version from before
# the finished swing (concepts_fb.parked reads it), so the finished round 4 is AXE_N_R4F on THRUST_AXE_N_R4F
AXE_N_KEPT = {4: 'R4F'}


def axe_n_round(b, n=AXE_N_CONTEXT):
    """P1 B4 axe N: kept ROUND n's N swing (tools_<b>.AXE_N_R<n> on grids_<b>.THRUST_AXE_N_R<n>, both kept for the record;
    round 4's as AXE_N_R4F on THRUST_AXE_N_R4F, AXE_N_KEPT), composed in the game's order as sample.thrust_tool_rgba does
    (the smear back, the back part, the body, the front part, the smear top); None where the body keeps no such round.
    Shown in the next round's critic folder as context only"""
    m = sample.tools_of(b)
    key = AXE_N_KEPT.get(n, 'R%d' % n)
    tab = getattr(sample.BODIES[b], 'THRUST_AXE_N_' + key, None)
    axe = getattr(m, 'AXE_N_' + key, None) if m else None
    if not tab or not axe:
        return None
    out = []
    for k in range(8):
        body = C.render(C.compose(sample.b3a_frame(b, 'N', tab[k])), C.PAL[b])
        e = axe[k]
        x0, y0 = e['origin']
        a = np.zeros_like(body)
        sm = e.get('smear')
        if sm and sm[3] == 'back':
            sample.over(a, sample.tool_rgba(b, sm[2], sm[0], sm[1]))
        if e.get('back'):
            sample.over(a, sample.tool_rgba(b, e['back'], x0, y0))
        sample.over(a, body)
        if e.get('front'):
            sample.over(a, sample.tool_rgba(b, e['front'], x0, y0))
        if sm and sm[3] == 'top':
            sample.over(a, sample.tool_rgba(b, sm[2], sm[0], sm[1]))
        out.append(a)
    return out


def axe_n_round1(b):
    """round 1's N swing (round 2's context), as axe_n_round(b, 1)"""
    return axe_n_round(b, 1)


def stump_views_n(b, clip, f, new, today, out):
    """the axe's N swing with the stump in the shot: <clip>_<b>_N_stump_1x/_4x.png (ours 16 px west of the stump over
    TODAY's on its centre line, on the plain light ground and on the farm's tilled soil, a tick under each frame at her
    frame's right edge), <clip>_<b>_N_soil_4x.png (ours on the soil with the stump) and <clip>_<b>_N_stump_gametiming.gif
    (on the soil, at the game's timing). Axe N rounds 2-5: where the body keeps the context round (axe_n_round, AXE_N_CONTEXT:
    round 5 shows round 4's), its swing is shown under ours as context, at the same spot, on both grounds, and as its own
    game-timing GIF (<clip>_<b>_N_round<n>_stump_gametiming.gif)"""
    ours = [stump_shot_n(a, STUMP_N_DX['new']) for a in new]
    tod = [stump_shot_n(a, STUMP_N_DX['today']) for a in today]
    r1 = axe_n_round(b) if clip.partition('_')[2] == 'axe' else None
    n = AXE_N_CONTEXT
    r1 = [stump_shot_n(a, STUMP_N_DX['new']) for a in r1] if r1 else None
    H, W = ours[0].shape[:2]
    soil = soil_canvas(W, H)
    on_soil = lambda a: (lambda g: (g.__setitem__(a[..., 3] > 0, a[a[..., 3] > 0]), g)[1])(soil.copy())
    light = (228, 223, 214)
    rows = [[on_ground(a, light) for a in ours], [on_ground(a, light) for a in tod],
            [on_soil(a) for a in ours], [on_soil(a) for a in tod]]
    labels = ['HER: %s %s with the stump where the new game stops her (16 px west of its centre line, its base 17 px north '
              'of her feet), light ground' % (clip, f),
              'TODAY: %s %s with the stump where today\'s game stops her (on its centre line, 17 px), light ground' % (clip, f),
              'HER: the same on the farm\'s tilled soil', 'TODAY: the same on the farm\'s tilled soil']
    if r1:
        rows = rows[:1] + [[on_ground(a, light) for a in r1]] + rows[1:3] + [[on_soil(a) for a in r1]] + rows[3:]
        labels = labels[:1] + ['HER, ROUND %d (context, not judged): the same swing as the last round drew it, same spot, '
                               'light ground' % n] + labels[1:3] + \
            ['HER, ROUND %d (context, not judged): the same on the soil' % n] + labels[3:]
    tick = STUMP_N_PAD[0] + 48
    for r in rows:
        for a in r:
            a[H - 3:H, tick, :3] = (40, 34, 44)        # her frame's right edge (everything she draws stays left of it)
    soil_row = rows[3] if r1 else rows[2]
    for sc in (1, 4):
        label_rows(rows, labels, sc).save(os.path.join(out, '%s_%s_%s_stump_%dx.png' % (clip, b, f, sc)))
    gif_timed(soil_row, os.path.join(out, '%s_%s_%s_stump_gametiming.gif' % (clip, b, f)),
              [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:])
    if r1:
        gif_timed(rows[4], os.path.join(out, '%s_%s_%s_round%d_stump_gametiming.gif' % (clip, b, f, n)),
                  [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:])
    gap = 8
    w, h = gap + len(ours) * (W + gap), H + 2 * gap
    im = Image.fromarray(soil_canvas(w, h), 'RGBA')
    for k, a in enumerate(ours):
        im.alpha_composite(Image.fromarray(a, 'RGBA'), (gap + k * (W + gap), gap))
    im = im.resize((w * 4, h * 4), Image.NEAREST)
    o = Image.new('RGBA', (im.width, im.height + 14), BG)
    o.alpha_composite(im, (0, 14))
    d = ImageDraw.Draw(o)
    for k in range(len(ours)):
        d.text(((gap + k * (W + gap)) * 4, 1), str(k), fill=(236, 232, 222, 255))
    o.save(os.path.join(out, '%s_%s_%s_soil_4x.png' % (clip, b, f)))


# ---- P1 B4 pick S and N round 1: the ROCK in the shot (OWNER_QUEUE decision 26: the pick facing S and N is drawn on the
# axe's passed S and N bodies; its target is placed by the axe's stump rules of decision 17). The pick breaks the farm's
# field stones (farm.js debris 'rock': rock_0 and rock_1), the mine's ores and the quarry's rocks; the swing is drawn for
# the farm's field stone, spr/lpc/obj/rock_0.png (26x21, its anchor (13, 14) in spr/lpc/objects.json: its base 6 rows over
# the sprite's foot, its lit top 12 rows over its base). Today's game stops her as it does at a stump (game.js startAnim's
# walk-in: 0.3 + 0.34 m from the collision point 0.1 m north of the base): facing S the base 24 px under her feet, facing
# N 17 px north of them on her centre line. The stump's own spots are WRONG for the rock, measured:
#   - facing S at 15 px the rock's top outline is on her frame's row 62 and its lit top on rows 63-69: the rock stands 13
#     rows over its base against the stump's 17, and the tool cannot leave her 48x64 frame, so the point could only touch
#     the top's back rim. At 11 px (0.34 m) its top outline is on row 58, where the stump's is at 15 px, and its lit top on
#     rows 59-65: the point enters it on row 61 with the crack on 62-63;
#   - facing N at 16 px east and 17 px north the top's middle is 2 px from her hair (the rock is 24 px wide against the
#     stump's 34) and 3 rows under where a pick head that clears her hair can reach. At 20 px east and 20 px north (0.63 m
#     each way) the lit top lies on her frame's rows 28-34, its middle at x 43, and the point lands on it at x 45-47 with
#     lit top on both sides. |dx| = |dz|, so the game's own facing (dirOf) still says N from that spot.
# So the thrust_pick S and N views wear the rock at those spots: ours at 11 px (S) and 20, 20 (N), TODAY's at 24 px (S)
# and on her centre line 17 px north (N); facing S the rock over her but under our pick's front part on 5-6
ROCK_PNG = os.path.join(ROOT, 'spr', 'lpc', 'obj', 'rock_0.png')
ROCK_ANCHOR = (13, 14)                           # spr/lpc/objects.json rock_0 ax, ay
ROCK_DS = {'new': 11, 'today': 24}
ROCK_OVER = (5, 6)
ROCK_N_DX = {'new': 20, 'today': 0}
ROCK_N_DY = {'new': 20, 'today': 17}


def tool_metal(grade):
    """METAL[grade] (src/toolfx.js, read only) as {key: rgb}: what the game recolours TOOL_PAL's s b m l e to; {} for iron"""
    import re
    src = open(os.path.join(ROOT, 'src', 'toolfx.js')).read()
    body = src[src.index('const METAL={'):src.index('const TOOL2_ADJ')]
    m = re.search(r'\b%s:\{s:\[([^\]]*)\],b:\[([^\]]*)\],m:\[([^\]]*)\],l:\[([^\]]*)\],e:\[([^\]]*)\]\}' % grade, body)
    return {k: tuple(int(v) for v in m.group(i + 1).split(',')) for i, k in enumerate('sbmle')} if m else {}


def tool_graded(b, f, k, kind, grade):
    """thrust frame k of facing f with the tool drawn per frame in a metal grade (the keys s b m l e recoloured as the game
    does, every fixed colour as drawn), composed in the game's order; and its front-and-top-smear mask"""
    m = sample.tools_of(b)
    pal = dict(m.PAL, **{k2: '#%02x%02x%02x' % v for k2, v in tool_metal(grade).items()})
    body = C.render(C.compose(sample.thrust_frame(b, f, k, kind)), C.PAL[b])
    e = sample.tool_parts(b, kind, f, k)
    part = lambda rows, x, y: C.render(C.compose([(C.part(rows), x, y)]), pal)
    out = np.zeros_like(body)
    mask = np.zeros((64, 48), bool)
    x0, y0 = e['origin']
    sm = e.get('smear')
    if sm and sm[3] == 'back':
        sample.over(out, part(sm[2], sm[0], sm[1]))
    if e.get('back'):
        sample.over(out, part(e['back'], x0, y0))
    sample.over(out, body)
    if e.get('front'):
        t = part(e['front'], x0, y0)
        sample.over(out, t)
        mask |= t[..., 3] > 0
    if sm and sm[3] == 'top':
        t = part(sm[2], sm[0], sm[1])
        sample.over(out, t)
        mask |= t[..., 3] > 0
    return out, mask


def rock_views(b, clip, f, new, today, out):
    """the pick's S or N swing with the rock in the shot, modelled on the axe's stump views:
      <clip>_<b>_<F>_rock_1x/_4x.png    THE MAIN VIEW: ours at our spot over TODAY's at today's, on the plain light ground and
                                        on the farm's tilled soil (facing N a tick under each frame at her frame's right edge)
      <clip>_<b>_<F>_rock_grey_4x.png   the same two rows on the light ground, in grey
      <clip>_<b>_<F>_rock_night_4x.png  the same two rows on the soil, at night
      <clip>_<b>_<F>_soil_4x.png        ours on the soil with the rock, numbered (in place of the soil view with no target)
      <clip>_<b>_<F>_rock_gametiming.gif and today_<clip>_<F>_rock_gametiming.gif: on the soil, at the game's timing"""
    kind = clip.partition('_')[2]
    rock = dict(png=ROCK_PNG, anchor=ROCK_ANCHOR)
    if f == 'S':
        ours = [stump_shot(a, ROCK_DS['new'], tool_fx_mask(b, f, k, kind) if k in ROCK_OVER else None, **rock)
                for k, a in enumerate(new)]
        tod = [stump_shot(a, ROCK_DS['today'], **rock) for a in today]
        where = ('its base %d px under her feet' % ROCK_DS['new'], '%d px' % ROCK_DS['today'])
    else:
        ours = [stump_shot_n(a, ROCK_N_DX['new'], ROCK_N_DY['new'], **rock) for a in new]
        tod = [stump_shot_n(a, ROCK_N_DX['today'], ROCK_N_DY['today'], **rock) for a in today]
        where = ('%d px west of its centre line, its base %d px north of her feet' % (ROCK_N_DX['new'], ROCK_N_DY['new']),
                 'on its centre line, %d px' % ROCK_N_DY['today'])
    H, W = ours[0].shape[:2]
    soil = soil_canvas(W, H)
    on_soil = lambda a: (lambda g: (g.__setitem__(a[..., 3] > 0, a[a[..., 3] > 0]), g)[1])(soil.copy())
    light = (228, 223, 214)
    rows = [[on_ground(a, light) for a in ours], [on_ground(a, light) for a in tod],
            [on_soil(a) for a in ours], [on_soil(a) for a in tod]]
    labels = ['HER: %s %s with the rock where the new game stops her (%s), light ground' % (clip, f, where[0]),
              'TODAY: %s %s with the rock where today\'s game stops her (%s), light ground' % (clip, f, where[1]),
              'HER: the same on the farm\'s tilled soil', 'TODAY: the same on the farm\'s tilled soil']
    if f == 'N':
        tick = STUMP_N_PAD[0] + 48
        for r in rows:
            for a in r:
                a[H - 3:H, tick, :3] = (40, 34, 44)        # her frame's right edge (everything she draws stays left of it)
    for sc in (1, 4):
        label_rows(rows, labels, sc).save(os.path.join(out, '%s_%s_%s_rock_%dx.png' % (clip, b, f, sc)))
    label_rows([[C.grey(a) for a in r] for r in rows[:2]], [l + ', in grey' for l in labels[:2]], 4).save(
        os.path.join(out, '%s_%s_%s_rock_grey_4x.png' % (clip, b, f)))
    label_rows([[C.night(a) for a in r] for r in rows[2:]], ['HER: %s %s with the rock, on the soil at night' % (clip, f),
                                                             'TODAY: the same at night'], 4).save(
        os.path.join(out, '%s_%s_%s_rock_night_4x.png' % (clip, b, f)))
    durs = [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:]
    gif_timed(rows[2], os.path.join(out, '%s_%s_%s_rock_gametiming.gif' % (clip, b, f)), durs)
    gif_timed(rows[3], os.path.join(out, 'today_%s_%s_rock_gametiming.gif' % (clip, f)), durs)
    gap = 8
    w, h = gap + len(ours) * (W + gap), H + 2 * gap
    im = Image.fromarray(soil_canvas(w, h), 'RGBA')
    for k, a in enumerate(ours):
        im.alpha_composite(Image.fromarray(a, 'RGBA'), (gap + k * (W + gap), gap))
    im = im.resize((w * 4, h * 4), Image.NEAREST)
    o = Image.new('RGBA', (im.width, im.height + 14), BG)
    o.alpha_composite(im, (0, 14))
    d = ImageDraw.Draw(o)
    for k in range(len(ours)):
        d.text(((gap + k * (W + gap)) * 4, 1), str(k), fill=(236, 232, 222, 255))
    o.save(os.path.join(out, '%s_%s_%s_soil_4x.png' % (clip, b, f)))


ROCK_GRADES = ('iron', 'steel', 'glass')          # econ.js TOOL_TIER pick: its first grade is iron, the drawn one
ROCK_GRADE_FRAMES = (0, 3, 5)


def rock_grades(b, clip, out):
    """OWNER_QUEUE decision 14 (a tool is judged at its first grade too): <clip>_<b>_SN_grades_4x.png, the pick's S and N
    frames 0, 3 and 5 with the rock, in each of the pick's grades as the game recolours them (iron, its FIRST grade and
    the drawn one, changes no key; steel; glass), on the light ground and on the soil"""
    kind = clip.partition('_')[2]
    rock = dict(png=ROCK_PNG, anchor=ROCK_ANCHOR)
    light = (228, 223, 214)
    rows, labels = [], []
    for g in ROCK_GRADES:
        shots = []
        for f in 'SN':
            for k in ROCK_GRADE_FRAMES:
                a, mk = tool_graded(b, f, k, kind, g)
                s = stump_shot(a, ROCK_DS['new'], mk if k in ROCK_OVER else None, **rock) if f == 'S' else \
                    stump_shot_n(a, ROCK_N_DX['new'], ROCK_N_DY['new'], **rock)
                full = np.zeros((64 + STUMP_PAD[1] + STUMP_BOTTOM, STUMP_N_PAD[0] + 48 + STUMP_N_PAD[2], 4), np.uint8)
                full[:s.shape[0], :s.shape[1]] = s          # one canvas for both facings (the S shot's height, the N shot's width)
                shots.append(full)
        H, W = shots[0].shape[:2]
        soil = soil_canvas(W, H)
        on_soil = lambda a: (lambda gr: (gr.__setitem__(a[..., 3] > 0, a[a[..., 3] > 0]), gr)[1])(soil.copy())
        name = g + (' (the pick\'s FIRST grade, and the drawn one)' if g == ROCK_GRADES[0] else '')
        rows += [[on_ground(a, light) for a in shots], [on_soil(a) for a in shots]]
        labels += ['%s: S %s then N %s, light ground' % (name, ', '.join(map(str, ROCK_GRADE_FRAMES)),
                                                         ', '.join(map(str, ROCK_GRADE_FRAMES))), '%s: the same on the soil' % g]
    label_rows(rows, labels, 4).save(os.path.join(out, '%s_%s_SN_grades_4x.png' % (clip, b)))


# ---- P1 B4 can round 1: the watering can (thrust_can). The game plays it as its own action, not the swing's TH: game.js
# doWater startAnim('water', 1.1), main.js frameOf over the action's length, so 8 even frames of 137.5 ms. On frames 3-6
# (main.js `pour`) the engine draws the water itself (toolfx.js waterStream: a 2 px stream in two blues, flowing every
# frame, a dark wet patch and two hopping drops where it lands), from the spout's tip to the square in front of her
# (main.js wto, no target: E and W 0.9 m ahead and 0.1 m down, +4 px; S 1.0 m down, -3 px and +3 px across; N a 6 px fall
# beside the can). Today's can is stamped per facing (toolOverlay's can branch: S and N the end-on views can_f / can_b,
# their tipped 't' views past 25 degrees, drawn unrotated; E and W the side view rotated by the grip's tilt, W mirrored),
# in the can's first grade (econ.js TOOL_TIER can[0], tin: METAL.tin by key, the grey rose g h i fixed) with its outline
# a darker version of its own colour (toolStamp: K = s * 0.5). Ported read only, for the comparison and to show the water
# the engine draws from our per-frame tip; nothing of it goes into the reset art
CAN_POUR = (3, 4, 5, 6)
CAN_MS = [138, 137, 138, 137, 138, 137, 138, 137]     # 1.1 s over 8 frames (GIF times are in 10 ms steps, so 140 / 130)
CAN_REST_MS = 400
CAN_PAD, CAN_PAD_BOTTOM = (16, 8), 32                 # wide enough for the stream to land a square ahead (and below, S)
PPM = 32                                             # src/world.js


def can_water_to(f, tip):
    """main.js wto for a pour frame with no target square (wx = x + fx * 0.9, wz = z + fz * 0.9 + 0.1), in frame px (the
    anchor at 24, 60); facing N the stream is drawn from the tip 6 px down beside the can (nst + [3, 6])"""
    if f == 'N':
        return tip[0] + 3, tip[1] + 6
    if f == 'S':
        return 24 + 3, 60 + round(1.0 * PPM) - 3
    return 24 + (1 if f == 'E' else -1) * round(0.9 * PPM), 60 + round(0.1 * PPM) + 4


def _fill(dst, x, y, w, h, rgb, a=1.0):
    """a canvas fillRect at 1x onto an RGBA array (integer rects, source-over)"""
    H, W = dst.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    reg = dst[y0:y1, x0:x1].astype(float)
    sa, da = a, reg[..., 3:4] / 255
    oa = sa + da * (1 - sa)
    col = (np.array(rgb, float) * sa + reg[..., :3] * da * (1 - sa)) / np.maximum(oa, 1e-6)
    dst[y0:y1, x0:x1, :3] = np.round(col).astype(np.uint8)
    dst[y0:y1, x0:x1, 3] = np.round(oa[..., 0] * 255).astype(np.uint8)


def water_stream(dst, frm, to, t):
    """src/toolfx.js waterStream(g, from, to, t) at 1x, onto dst (frame px; dst may be padded: pass coordinates in its own
    px). Math.round is JS rounding (halves up)"""
    import math
    jr = lambda v: int(math.floor(v + .5))
    x0, y0 = frm
    x1, y1 = to
    ph = int(math.floor(t * 13)) % 4
    x1 += [0, 1, 0, -1][ph]
    y1 += [0, 1, 1, 0][ph]
    hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
    _fill(dst, jr(x1) - 4, jr(y1), 9, 2, (28, 16, 8), .32)
    _fill(dst, jr(x1) - 3, jr(y1) + 2, 7, 1, (28, 16, 8), .32)
    n = max(16, math.ceil(math.hypot(x1 - x0, y1 - y0) / 1.5))
    for i in range(n):
        u = ((i / n) + t * 2.2) % 1
        x, y = x0 + (x1 - x0) * math.sqrt(u), y0 + (y1 - y0) * u * u
        hh = max(1, min(3, jr(y1) - jr(y)))
        _fill(dst, jr(x), jr(y), 2, hh, hx('#e6f4ff') if (i + int(math.floor(t * 13.3))) % 4 == 0 else hx('#7ab8e0'))
        if hh > 1:
            _fill(dst, jr(x) + 1, jr(y) + 1, 1, hh - 1, hx('#4a86b8'))
    k = (t * 6) % 1
    _fill(dst, jr(x1) - 2, jr(y1) + 1, 5, 1, hx('#a8d4f0'))
    _fill(dst, jr(x1) - 1, jr(y1), 3, 1, hx('#7ab8e0'))
    for d in (-1, 1):
        dx = jr(x1 + d * (2 + k * 4)) - (1 if d < 0 else 0)
        dy = jr(y1 - 1 - math.sin(k * math.pi) * 3)
        _fill(dst, dx, dy, 2, 2, hx('#7ab8e0'))
        _fill(dst, dx, dy, 1, 1, hx('#e6f4ff'))
        _fill(dst, dx, dy + 1, 2, 1, hx('#3c6e9c'))


def can_metal():
    """METAL.tin (the can's first grade, src/toolfx.js) as {key: rgb}"""
    import re
    src = open(os.path.join(ROOT, 'src', 'toolfx.js')).read()
    m = re.search(r'tin:\{s:\[([^\]]*)\],b:\[([^\]]*)\],m:\[([^\]]*)\],l:\[([^\]]*)\],e:\[([^\]]*)\]\}', src)
    return {k: tuple(int(v) for v in m.group(i + 1).split(',')) for i, k in enumerate('sbmle')}


def today_can_frames(f, n, body_rows, t=0.0):
    """today's thrust_can frames in facing f as the game draws them at 1x, on the can's padded canvas: the back can, the
    water (drawn after the back part, so under the body, where the can is behind), the body, the front can, the water (where
    it is in front), the fists; facing N the stream from the can's tip, after everything (main.js nst)"""
    import math, re
    art, pal0 = today_tool_art()
    src = open(os.path.join(ROOT, 'src', 'toolfx.js')).read()
    body = src[src.index('const TOOL_ART={'):]
    tips = {m.group(1): (float(m.group(2)), float(m.group(3)))
            for m in re.finditer(r'\b(can\w*):\{px:[\d.]+,py:[\d.]+,tip:\[([\d.]+),\s*([\d.]+)\]', body[:body.index('};')])}
    pal = dict(pal0, **can_metal())
    pal['K'] = tuple(int(math.floor(v * .5 + .5)) for v in pal['s'])
    grips = json.load(open(os.path.join(ROOT, 'spr', 'lpc', 'farmer_can.json')))['tool'][f]
    fists = np.array(Image.open(os.path.join(ROOT, 'spr', 'lpc', 'pl', 'pl_toolf_can.png')).convert('RGBA'))
    r = {'N': 12, 'W': 13, 'S': 14, 'E': 15}[f]
    PX, PY = CAN_PAD
    H, W = 64 + PY + CAN_PAD_BOTTOM, 48 + 2 * PX
    out = []
    for k in range(n):
        gx0, gy0, ang, sc, behind = grips[k]
        gx, gy = gx0 + PX, gy0 + PY
        if f in 'SN':
            name = ('can_f' if f == 'S' else 'can_b') + ('t' if ang > 25 else '')
            st = tool_stamp(art, pal, name, -90, 1, False)
            px0, py0, _ = art[name]
            tip = (gx0 + tips[name][0] - px0, gy0 + tips[name][1] - py0)
        else:
            mir = f == 'W'
            tilt = -(180 - ang) if mir else ang
            st = tool_stamp(art, pal, 'can', tilt - 90, 1, mir)
            px0, py0, _ = art['can']
            sx0, sy0 = (-1 if mir else 1) * (tips['can'][0] - px0), tips['can'][1] - py0
            a = tilt * math.pi / 180
            tip = (gx0 + sx0 * math.cos(a) - sy0 * math.sin(a), gy0 + sx0 * math.sin(a) + sy0 * math.cos(a))
        lay = np.zeros((H, W, 4), np.uint8)
        for (dx, dy), rgb in st.items():
            x, y = gx + dx, gy + dy
            if 0 <= x < W and 0 <= y < H:
                lay[y, x, :3] = rgb
                lay[y, x, 3] = 255
        fr = np.zeros((H, W, 4), np.uint8)
        pour = k in CAN_POUR
        wt = t + k * .15
        ptip = (tip[0] + PX, tip[1] + PY)
        if f == 'N':
            wto = can_water_to(f, ptip)
        else:
            wto = tuple(v + p for v, p in zip(can_water_to(f, tip), (PX, PY)))
        if behind:
            sample.over(fr, lay)
            if pour and f != 'N':
                water_stream(fr, ptip, wto, wt)
        sample.over(fr, can_padded(body_rows[k]))
        if not behind:
            sample.over(fr, lay)
            if pour and f != 'N':
                water_stream(fr, ptip, wto, wt)
            sample.over(fr, can_padded(fists[(r - 12) * 64:(r - 11) * 64, k * 48:(k + 1) * 48]))
        if pour and f == 'N':
            water_stream(fr, ptip, wto, wt)
        out.append(fr)
    return out


def can_padded(a):
    out = np.zeros((64 + CAN_PAD[1] + CAN_PAD_BOTTOM, 48 + 2 * CAN_PAD[0], 4), np.uint8)
    out[CAN_PAD[1]:CAN_PAD[1] + 64, CAN_PAD[0]:CAN_PAD[0] + 48] = a
    return out


def thrust_can_rgba(b, f, k, body=None, t=0.0):
    """our thrust_can frame k of facing f on the can's padded canvas: the can drawn per frame (tools_<b>.CAN) in the can's
    first grade (tin by key, as the game recolours TOOL_PAL's s b m l e; the rest fixed), composed in the game's order, and
    on the pour frames the engine's water from the drawn tip, where the game would draw it"""
    m = sample.tools_of(b)
    pal = dict(m.PAL, **{k2: '#%02x%02x%02x' % v for k2, v in can_metal().items()})
    if body is None:
        body = C.render(C.compose(sample.thrust_frame(b, f, k, 'can')), C.PAL[b])
    e = sample.tool_parts(b, 'can', f, k)
    PX, PY = CAN_PAD
    out = np.zeros((64 + PY + CAN_PAD_BOTTOM, 48 + 2 * PX, 4), np.uint8)
    part = lambda rows, x, y: can_padded(C.render(C.compose([(C.part(rows), x, y)]), pal))
    x0, y0 = e['origin']
    sm = e.get('smear')
    if sm and sm[3] == 'back':
        sample.over(out, part(sm[2], sm[0], sm[1]))
    if e.get('back'):
        sample.over(out, part(e['back'], x0, y0))
    tip = e['tip']
    ptip = (tip[0] + PX, tip[1] + PY)
    wto = can_water_to(f, ptip) if f == 'N' else tuple(v + p for v, p in zip(can_water_to(f, tip), (PX, PY)))
    pour = k in CAN_POUR
    if pour and f != 'N' and not e.get('front'):
        water_stream(out, ptip, wto, t + k * .15)
    sample.over(out, can_padded(body))
    if e.get('front'):
        sample.over(out, part(e['front'], x0, y0))
        if pour and f != 'N':
            water_stream(out, ptip, wto, t + k * .15)
    if sm and sm[3] == 'top':
        sample.over(out, part(sm[2], sm[0], sm[1]))
    if pour and f == 'N':
        water_stream(out, ptip, wto, t + k * .15)
    return out


def can_soil_view(frames, path, scale=4):
    """the can's frames (on its padded canvas, the water landing a square ahead) side by side on one stretch of the farm's
    tilled soil, numbered above"""
    h, w = frames[0].shape[:2]
    W = len(frames) * w
    ground = np.zeros((h, W, 4), np.uint8)
    for ty in range(h // 32 + 1):
        for tx in range(W // 32 + 1):
            t = soil_tile(SOIL_I0 + tx, SOIL_J0 + ty)
            ground[ty * 32:ty * 32 + 32, tx * 32:tx * 32 + 32] = t[:h - ty * 32, :W - tx * 32]
    im = Image.fromarray(ground, 'RGBA')
    for k, a in enumerate(frames):
        im.alpha_composite(Image.fromarray(a, 'RGBA'), (k * w, 0))
    im = im.resize((W * scale, h * scale), Image.NEAREST)
    out = Image.new('RGBA', (im.width, im.height + 14), BG)
    out.alpha_composite(im, (0, 14))
    d = ImageDraw.Draw(out)
    for k in range(len(frames)):
        d.text((k * w * scale + 2, 1), str(k), fill=(236, 232, 222, 255))
    out.save(path)


def can_gif(frames_fn, path, ms, rest_ms, sub=4, scale=4, bg=(58, 56, 62)):
    """the can at the game's timing, each frame split into `sub` steps so the engine's stream flows as it does at 60 fps;
    frames_fn(k, t) -> RGBA; frame 0 also holds the rest between waterings"""
    ims, durs = [], []
    for k, d in enumerate(ms):
        steps = sub if k in CAN_POUR else 1
        for j in range(steps):
            a = frames_fn(k, j * d / 1000 / steps)
            im = Image.new('RGB', (a.shape[1], a.shape[0]), bg)
            im.paste(Image.fromarray(a, 'RGBA'), (0, 0), Image.fromarray(a, 'RGBA'))
            ims.append(im.resize((im.width * scale, im.height * scale), Image.NEAREST))
            durs.append(int(round(d / steps / 10.0)) * 10 + (rest_ms if k == 0 else 0))
    ims[0].save(path, save_all=True, append_images=ims[1:], duration=durs, loop=0, disposal=2)


# ---- P1 B4 rod round 1: the fishing rod (thrust_rod). The game shows the rod's rows only while a line is out (main.js: no
# action, toolfx.js rodFrame), driven by the fishing state, never by the swing's TH: while the power builds (fish3.js:
# power .5 - .5 cos 3t, swinging up and down until she lets go) frames 1-3 by the power (1 under a third, 2 under two
# thirds, 3 above: about 410, 230 and 810 ms on the way up); on the cast (castT from the release) 4, 5 and 6 for 120 ms
# each; then 7 while she waits; on a bite 6 and 7 every 110 ms; in the fight 5 and 6 every 90 ms. Frame 0 is never shown.
# The line is the engine's (fish3.js fishDraw, from toolOverlay's tip; fishLine and fish2.js fishFloat at 1x): while the
# power builds a 3 px taut line and the float hanging in the air under the tip; on the cast the float flies 560 ms from the
# tip to the water on an arc (its peak 14 + 24 x the reach over the rod's range above the chord), the line taut behind it;
# then a slack line sagging (by 0.12 of its length, at most 10 px) to the float sitting in the water. Today's rod is a
# drawn line (toolfx.js drawRod at 1x: the charcoal butt and grip, a 2x2 reel, a 30 px shaft in the grade's two colours
# tapering after 62 %, three line guides, the dark reel box) at farmer_rod.json's grips, with its fists sheet. Ported read
# only, for the comparison and to show the line where the game draws it; nothing of it goes into the reset art
ROD_PAD, ROD_PAD_BOTTOM = (32, 24), 40        # the strips' canvas: the line runs off it toward the float on the water
ROD_CAST_M = 2.5                              # a good cast with the first rod (fish3.js castLand: 1.33-3.5 m), as the GIFs
ROD_WIDE, ROD_WIDE_M = (100, 92), 2.5         # the game-timing GIFs' canvas (pad each side, wide enough to show it land)
# each frame's line in the strips: the state and the cast's progress u (the middle of its 120 ms; the flight is 560 ms)
ROD_LINE = {0: None, 1: ('power', 0), 2: ('power', 0), 3: ('power', 0), 4: ('fly', .107), 5: ('fly', .321),
            6: ('fly', .536), 7: ('wait', 0)}
# the game's timing for one cast (ms): the power rising through 1 and 2 to 3, let go at the top (a max cast), the
# cast 4 5 6, the float landing 200 ms into 7, the wait, a bite (6 and 7 every 110 ms), the wait again
ROD_SEQ = ([(1, 410, None), (2, 230, None), (3, 410, None)] + [(k, 120, 'fly') for k in (4, 5, 6)] +
           [(7, 200, 'fly'), (7, 900, 'wait')] + [(6 + (i % 2), 110, 'bite') for i in range(6)] + [(7, 500, 'wait')])


def rod_cols():
    """src/toolfx.js ROD_COL: the four rods' [light, dark] (bamboo, ash, greenheart, glass)"""
    import re
    src = open(os.path.join(ROOT, 'src', 'toolfx.js')).read()
    m = re.search(r'const ROD_COL=(\[.*?\]\]\]);', src)
    return [tuple(tuple(c) for c in lv) for lv in json.loads(m.group(1))]


def rod_target(f, d_px):
    """where the float lands, in frame px (the anchor at 24, 60): the water d_px ahead of her feet in her facing"""
    return {'E': (24 + d_px, 60), 'W': (24 - d_px, 60), 'S': (24, 60 + d_px), 'N': (24, 60 - d_px)}[f]


def fish_line(dst, frm, to, taut):
    """src/toolfx.js fishLine(g, from, to, taut) at 1x: a line 1 px wide, straight when taut, else sagging"""
    import math
    jr = lambda v: int(math.floor(v + .5))
    (x0, y0), (x1, y1) = frm, to
    L = math.hypot(x1 - x0, y1 - y0)
    n = max(8, math.ceil(L))
    sag = 0 if taut else min(10, L * .12)
    col, a = ((250, 250, 250), .9) if taut else ((236, 236, 236), .7)
    for i in range(n + 1):
        u = i / n
        _fill(dst, jr(x0 + (x1 - x0) * u), jr(y0 + (y1 - y0) * u + math.sin(u * math.pi) * sag), 1, 1, col, a)


def fish_float(dst, x, y, sub, air):
    """src/fish2.js fishFloat(g, x, y, sub, air) at 1x: the red and white float, cut at the waterline unless in the air"""
    import math
    jr = lambda v: int(math.floor(v + .5))
    X, wl = jr(x), jr(y)
    o = wl + sub
    hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
    for dy, x0, w, c in ((-7, 0, 1, '#3a2a1a'), (-6, 0, 1, '#3a2a1a'), (-5, -1, 3, '#e83020'), (-4, -2, 5, '#d82818'),
                         (-3, -2, 5, '#c02010'), (-4, -2, 1, '#ff7a5a'), (-2, -2, 5, '#f4f0e8'), (-1, -2, 5, '#e4e0d4'),
                         (0, -1, 3, '#c8c4b8'), (1, 0, 1, '#a8a498')):
        if not air and o + dy >= wl:
            continue
        _fill(dst, X + x0, o + dy, w, 1, hx(c))
    if not air:
        _fill(dst, X - 3, wl, 7, 1, (225, 242, 255), .6)
        _fill(dst, X - 4, wl + 1, 2, 1, (225, 242, 255), .3)
        _fill(dst, X + 3, wl + 1, 2, 1, (225, 242, 255), .3)


def rod_line(dst, tip, f, state, u, pad, d_m, t=0.0):
    """the engine's line for one frame (src/fish3.js fishDraw), drawn after everything from the frame's tip; tip and pad in
    frame px; state None (no line), 'power', 'fly' (u: the cast's progress), 'wait' or 'bite'"""
    import math
    if state is None or tip is None:
        return
    jr = lambda v: int(math.floor(v + .5))
    PX, PY = pad
    fx, fy = tip[0] + PX, tip[1] + PY
    d_px = d_m * PPM
    tx, ty = (v + p for v, p in zip(rod_target(f, d_px), (PX, PY)))
    if state == 'power':
        fish_line(dst, (fx, fy), (fx, fy + 3), True)
        fish_float(dst, fx, fy + 9, 0, True)
        return
    if state == 'fly' and u < 1:
        pw = d_m / 3.5                      # the reach over the first rod's range (fish3.js F2.pw)
        bx = fx + (tx - fx) * u
        by = fy + (ty - fy) * u - math.sin(u * math.pi) * (14 + pw * 24)
        fish_line(dst, (fx, fy), (bx, by - 6), True)
        fish_float(dst, bx, by, 0, True)
        return
    if state == 'bite':
        # the take: the float dragged under and away, a V of ripples behind it, the line taut to where it went (t: the
        # time since the take)
        ax, ay = 24 + PX, 60 + PY
        dl = math.hypot(tx - ax, ty - ay) or 1
        ux, uy = (tx - ax) / dl, (ty - ay) / dl
        run = min(1, t / .7)
        hx, hy = tx + ux * (4 + run * 10), ty + uy * (2 + run * 5)
        for k2 in range(1, 7):
            bx, by = hx - ux * k2 * 2, hy - uy * k2 * 1
            _fill(dst, jr(bx - uy * k2 * 1.1), jr(by + ux * k2 * .6), 1, 1, (232, 246, 255), .75)
            _fill(dst, jr(bx + uy * k2 * 1.1), jr(by - ux * k2 * .6), 1, 1, (232, 246, 255), .75)
        jit = jr(math.sin(t * 38))
        fish_line(dst, (fx, fy), (hx + jit, hy - 1), True)
        _fill(dst, jr(hx), jr(hy), 1, 1, (200, 40, 30), .5)
        return
    fish_line(dst, (fx, fy), (tx, ty - 4), False)
    fish_float(dst, tx, ty + jr(math.sin(t * 2.4) * .8), 0, False)


def draw_rod_today(lay, gx, gy, ang, k, lvl, fl):
    """src/toolfx.js drawRod(g, gx, gy, ang, k, lvl, fl) at 1x onto an RGBA layer (grip at gx, gy in its px); returns
    the tip"""
    import math
    jr = lambda v: int(math.floor(v + .5))
    a = ang * math.pi / 180
    dx, dy = math.cos(a), math.sin(a)
    L = jr(30 * k)
    lt, dk = rod_cols()[max(0, min(3, lvl - 1))]

    def px(x, y, c):
        _fill(lay, jr(x), jr(y), 1, 1, c)
    ax = abs(dy) > .7
    for i in range(-4, 4):
        x, y = gx + dx * i, gy + dy * i
        px(x, y, (58, 54, 60) if i < 0 else (92, 86, 92))
        px(x + (1 if ax else 0), y + (0 if ax else 1), (30, 26, 32))
    rx, ry = gx + dx * 1 - (2 if ax else 0) * fl, gy + dy * 1 + (0 if ax else 2)
    px(rx, ry, (208, 206, 200))
    px(rx + 1, ry, (160, 158, 154))
    px(rx, ry + 1, (160, 158, 154))
    px(rx + 1, ry + 1, (96, 94, 92))
    ol = (34, 24, 16)
    for i in range(4, L + 1):
        x, y = gx + dx * i, gy + dy * i
        if i <= L * .62:
            px(x + (-1 if ax else 0), y + (0 if ax else -1), ol)
            px(x + (2 if ax else 0), y + (0 if ax else 2), ol)
        else:
            px(x + (1 if ax else 0), y + (0 if ax else 1), ol)
    for i in range(4, L + 1):
        x, y = gx + dx * i, gy + dy * i
        px(x, y, lt)
        if i <= L * .62:
            px(x + (1 if ax else 0), y + (0 if ax else 1), dk)
    for tt in (.35, .6, .82):
        i = jr(L * tt)
        px(gx + dx * i - dy, gy + dy * i + dx, (96, 96, 108) if lvl >= 4 else (200, 200, 210))
    rx, ry = gx + dx * 1 - dy * 2 * fl, gy + dy * 1 + dx * 2
    _fill(lay, jr(rx) - 1, jr(ry) - 1, 3, 3, (42, 42, 50))
    px(rx, ry, (190, 190, 200))
    return gx + dx * L, gy + dy * L


def rod_padded(a, pad, bottom):
    PX, PY = pad
    out = np.zeros((64 + PY + bottom, 48 + 2 * PX, 4), np.uint8)
    out[PY:PY + 64, PX:PX + 48] = a
    return out


def today_rod_frames(f, n, body_rows, line=None, pad=None, bottom=None, d_m=ROD_CAST_M, t=0.0):
    """today's thrust_rod frames in facing f as the game draws them at 1x, on the rod's padded canvas: the rod behind or in
    front of the body by its grip's flag, today's fists over it, and the engine's line from today's tip (line: {k: (state,
    u)}, default ROD_LINE), the first rod (bamboo)"""
    pad, bottom = pad or ROD_PAD, ROD_PAD_BOTTOM if bottom is None else bottom
    line = ROD_LINE if line is None else line
    grips = json.load(open(os.path.join(ROOT, 'spr', 'lpc', 'farmer_rod.json')))['tool'][f]
    fists = np.array(Image.open(os.path.join(ROOT, 'spr', 'lpc', 'pl', 'pl_toolf_rod.png')).convert('RGBA'))
    r = {'N': 12, 'W': 13, 'S': 14, 'E': 15}[f]
    PX, PY = pad
    out = []
    for k in range(n):
        gx, gy, ang, sc, behind = grips[k]
        fr = np.zeros((64 + PY + bottom, 48 + 2 * PX, 4), np.uint8)
        lay = np.zeros_like(fr)
        tip = draw_rod_today(lay, gx + PX, gy + PY, ang, sc, 1, -1 if f == 'W' else 1)
        tip = (tip[0] - PX, tip[1] - PY)
        if behind:
            sample.over(fr, lay)
        sample.over(fr, rod_padded(body_rows[k], pad, bottom))
        if not behind:
            sample.over(fr, lay)
            sample.over(fr, rod_padded(fists[(r - 12) * 64:(r - 11) * 64, k * 48:(k + 1) * 48], pad, bottom))
        st = line.get(k)
        if st:
            rod_line(fr, tip, f, st[0], st[1], pad, d_m, t)
        out.append(fr)
    return out


def thrust_rod_rgba(b, f, k, body=None, line=None, pad=None, bottom=None, d_m=ROD_CAST_M, t=0.0, lvl=1):
    """our thrust_rod frame k of facing f on the rod's padded canvas: the rod drawn per frame (tools_<b>.ROD) composed in
    the game's order, then the engine's line from the drawn tip (line: (state, u), default ROD_LINE[k]); lvl > 1 draws the
    shaft in a later rod's colours (its v and w are ROD_COL's light and dark; toolfx.js drawRod's shaft)"""
    pad, bottom = pad or ROD_PAD, ROD_PAD_BOTTOM if bottom is None else bottom
    m = sample.tools_of(b)
    pal = dict(m.PAL)
    if lvl > 1:
        lt, dk = rod_cols()[lvl - 1]
        pal.update(v='#%02x%02x%02x' % lt, w='#%02x%02x%02x' % dk)
    if body is None:
        body = C.render(C.compose(sample.thrust_frame(b, f, k, 'rod')), C.PAL[b])
    e = sample.tool_parts(b, 'rod', f, k)
    out = rod_padded(np.zeros((64, 48, 4), np.uint8), pad, bottom)
    part = lambda rows, x, y: rod_padded(C.render(C.compose([(C.part(rows), x, y)]), pal), pad, bottom)
    x0, y0 = e['origin']
    sm = e.get('smear')
    if sm and sm[3] == 'back':
        sample.over(out, part(sm[2], sm[0], sm[1]))
    if e.get('back'):
        sample.over(out, part(e['back'], x0, y0))
    sample.over(out, rod_padded(body, pad, bottom))
    if e.get('front'):
        sample.over(out, part(e['front'], x0, y0))
    if sm and sm[3] == 'top':
        sample.over(out, part(sm[2], sm[0], sm[1]))
    st = ROD_LINE.get(k) if line is None else line
    if st:
        rod_line(out, e['tip'], f, st[0], st[1], pad, d_m, t)
    return out


def rod_gif(frame_fn, path, scale=3, bg=(58, 56, 62)):
    """one cast at the game's timing (ROD_SEQ), the line as the engine draws it: frame_fn(k, state, u, t) -> RGBA. The
    cast's 560 ms flight is sampled every 40 ms, the rest held"""
    ims, durs = [], []
    tc = tb = None
    clock = 0
    for k, ms, st in ROD_SEQ:
        if st == 'bite':
            tb = clock if tb is None else tb
            a = frame_fn(k, 'bite', 0, (clock - tb) / 1000)
            im = Image.new('RGB', (a.shape[1], a.shape[0]), bg)
            im.paste(Image.fromarray(a, 'RGBA'), (0, 0), Image.fromarray(a, 'RGBA'))
            ims.append(im.resize((im.width * scale, im.height * scale), Image.NEAREST))
            durs.append(ms)
            clock += ms
            continue
        if st == 'fly':
            tc = clock if tc is None else tc
            steps = max(1, ms // 40)
            for j in range(steps):
                u = (clock + j * ms / steps - tc) / 560
                a = frame_fn(k, 'fly' if u < 1 else 'wait', min(u, 1), (clock + j * ms / steps) / 1000)
                im = Image.new('RGB', (a.shape[1], a.shape[0]), bg)
                im.paste(Image.fromarray(a, 'RGBA'), (0, 0), Image.fromarray(a, 'RGBA'))
                ims.append(im.resize((im.width * scale, im.height * scale), Image.NEAREST))
                durs.append(int(round(ms / steps / 10.0)) * 10)
        else:
            a = frame_fn(k, st or 'power', 0, clock / 1000)
            im = Image.new('RGB', (a.shape[1], a.shape[0]), bg)
            im.paste(Image.fromarray(a, 'RGBA'), (0, 0), Image.fromarray(a, 'RGBA'))
            ims.append(im.resize((im.width * scale, im.height * scale), Image.NEAREST))
            durs.append(ms)
        clock += ms
    ims[0].save(path, save_all=True, append_images=ims[1:], duration=durs, loop=0, disposal=2)


def rod_grades(b, f, ks, path, scale=4):
    """frames ks of facing f in the four rods' colours (the shaft's v and w as ROD_COL's light and dark by rod), no line:
    one row a rod, labelled"""
    names = ('bamboo (the first rod, as drawn)', 'ash', 'greenheart', 'Hollow-glass')
    rows = [[thrust_rod_rgba(b, f, k, line=False, pad=(4, 4), bottom=4, lvl=lv)[:, :] for k in ks] for lv in (1, 2, 3, 4)]
    label_rows(rows, ['%s %s: %s' % (f, ','.join(map(str, ks)), n) for n in names], scale).save(path)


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
                if kind == 'can':
                    # can round 1: the can's padded canvas, the engine's water from the drawn tip on the pour frames. The
                    # sheet writer lays only the swing tools' own tables (sheet.SWING_TOOLS), so where the can types its
                    # own body table every frame is composed from the parts
                    if own:
                        drawn = list(range(n))
                    bodies = [None if own else fr for fr in new]
                    new = [thrust_can_rgba(b, f, k, body=bodies[k]) if k in drawn else can_padded(fr)
                           for k, fr in enumerate(new)]
                    today_body = today
                    today = today_can_frames(f, n, today_body)
                elif kind == 'rod':
                    # rod round 1: the rod's padded canvas, the engine's line from the drawn tip (ROD_LINE: each frame's
                    # moment of the cast); every frame composed from the parts where the rod types its own body table
                    if own:
                        drawn = list(range(n))
                    bodies = [None if own else fr for fr in new]
                    new = [thrust_rod_rgba(b, f, k, body=bodies[k]) if k in drawn else
                           rod_padded(fr, ROD_PAD, ROD_PAD_BOTTOM) for k, fr in enumerate(new)]
                    today_body = today
                    today = today_rod_frames(f, n, today_body)
                else:
                    new = [sample.thrust_tool_rgba(b, f, k, kind, body=None if own else fr) if k in drawn else fr
                           for k, fr in enumerate(new)]
                    today = today_tool_frames(kind, f, n, today)
            if per_frame and kind in ('can', 'rod'):
                srows += [new, today]
            else:
                srows += [[padded(a) for a in new], today] if per_frame else [new, today]
            labels += ['%s: %s %s, frames 0-%d (%d drawn)%s' % (who, clip, f, n - 1, len(drawn), ' with the %s per frame' % kind if per_frame else ''),
                       'TODAY: %s %s%s' % (clip, f, ' with today\'s stamped %s' % kind if per_frame else '')]
            loop = [new[k] for k in drawn if not (clip == 'walk' and k == 0)]      # walk col 0 is the standing frame
            if len(loop) > 1:
                gif_path = os.path.join(out, '%s_%s_%s.gif' % (clip, b, f))
                sample.gif(loop, gif_path)
                cell = [a[CAN_PAD[1]:CAN_PAD[1] + 64, CAN_PAD[0]:CAN_PAD[0] + 48] for a in loop] \
                    if per_frame and kind == 'can' else loop      # can round 1: the track holds the 48x64 cell
                if per_frame and kind == 'rod':
                    cell = [a[ROD_PAD[1]:ROD_PAD[1] + 64, ROD_PAD[0]:ROD_PAD[0] + 48] for a in loop]
                track(cell, f, speed).save(os.path.join(out, '%s_%s_%s_groundtrack_4x.png' % (clip, b, f)))
                made.append(gif_path)
                if clip.startswith('thrust') and len(drawn) == n and per_frame and kind == 'can':
                    # can round 1: the game's timing (8 even frames over 1.1 s, 400 ms at rest between waterings), each
                    # pour frame in 4 steps so the engine's stream flows; and the frames over the farm's tilled soil
                    bodies = [None if own else fr for fr in cut(sheet, r, n)]
                    can_gif(lambda k, t: thrust_can_rgba(b, f, k, body=bodies[k], t=t),
                            os.path.join(out, '%s_%s_%s_gametiming.gif' % (clip, b, f)), CAN_MS, CAN_REST_MS)
                    can_gif(lambda k, t: today_can_frames(f, n, today_body, t)[k],
                            os.path.join(out, 'today_%s_%s_gametiming.gif' % (clip, f)), CAN_MS, CAN_REST_MS)
                    can_soil_view(new, os.path.join(out, '%s_%s_%s_soil_4x.png' % (clip, b, f)))
                elif clip.startswith('thrust') and len(drawn) == n and per_frame and kind == 'rod':
                    # rod round 1: one cast at the game's timing (ROD_SEQ: the power rising through 1-3, let go at the top,
                    # the cast 4-6, the float landing, the wait, a bite), on a wide canvas with a good cast's line; and the
                    # side-on hold in the four rods' colours
                    bodies = [None if own else fr for fr in cut(sheet, r, n)]
                    wide = dict(pad=ROD_WIDE, bottom=ROD_WIDE[1], d_m=ROD_WIDE_M)
                    rod_gif(lambda k, st, u, t: thrust_rod_rgba(b, f, k, body=bodies[k], line=(st, u), t=t, **wide),
                            os.path.join(out, '%s_%s_%s_gametiming.gif' % (clip, b, f)))
                    rod_gif(lambda k, st, u, t: today_rod_frames(f, n, today_body, line={k: (st, u)}, t=t, **wide)[k],
                            os.path.join(out, 'today_%s_%s_gametiming.gif' % (clip, f)))
                    if f in 'EW':
                        rod_grades(b, f, (3, 5, 7), os.path.join(out, '%s_%s_%s_rods_4x.png' % (clip, b, f)))
                elif clip.startswith('thrust') and len(drawn) == n:
                    # the game's timing: the swing once over 0.72 s, then the ready pose between swings
                    gif_timed(new, os.path.join(out, '%s_%s_%s_gametiming.gif' % (clip, b, f)),
                              [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:])
                    if per_frame:
                        gif_timed(today, os.path.join(out, 'today_%s_%s_gametiming.gif' % (clip, f)),
                                  [THRUST_REST_MS + THRUST_MS[0]] + THRUST_MS[1:])
                        # hoe round 5: the frames over the game's tilled soil, at 4x
                        soil_view(new, os.path.join(out, '%s_%s_%s_soil_4x.png' % (clip, b, f)))
                        if kind == 'axe' and f == 'S':
                            # axe S round 1: the stump in the shot (decision 17), and her soil view with it
                            stump_views(b, clip, f, new, today, out)
                        if kind == 'axe' and f == 'N':
                            # axe N round 1: the stump behind her, 16 px east of her anchor (decision 17 refined),
                            # and her soil view with it (in place of the soil view with no target)
                            stump_views_n(b, clip, f, new, today, out)
                        if kind == 'pick' and f in 'SN' and sample.tool_table(b, kind, f):
                            # pick S and N round 1: the rock in the shot at the rock's own spots (decision 26), and her
                            # soil view with it (in place of the soil view with no target)
                            rock_views(b, clip, f, new, today, out)
            all_new.append(new)
        for sc in (1, 4):
            label_rows(srows, labels, sc).save(os.path.join(out, '%s_%s_strips_%dx.png' % (clip, b, sc)))
        label_rows([[C.grey(a) for a in r] for r in all_new], labels[::2], 4).save(os.path.join(out, '%s_%s_grey_4x.png' % (clip, b)))
        label_rows([[C.night(a) for a in r] for r in all_new], labels[::2], 4).save(os.path.join(out, '%s_%s_night_4x.png' % (clip, b)))
        if per_frame and kind == 'pick' and all(sample.tool_table(b, kind, f) for f in 'SN'):
            rock_grades(b, clip, out)      # pick S and N round 1: the first grade and the others, with the rock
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
