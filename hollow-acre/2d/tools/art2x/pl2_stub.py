#!/usr/bin/env python3
"""A TEST stub of the player sheet v2 (PIPELINE.md §10): placeholder art, never shipped. It writes, into the folder given:

  pl2.json                         the full clip table of §10.2-10.5, with made-up points for both bodies
  pl2_<layer>[_<group>]_<m|f>.png  one sheet per layer, group and body: each frame a plain figure in the layer's slot keys (the
                                   base in today's ramp as pl2x.style_ramp keys it, the hair in its v2 ramp with a shine stripe, so
                                   both key sets are covered), labelled with its clip, frame and facing (e.g. "AXE 5 S"), so a frame drawn in the wrong place
                                   shows at once
  pl2_tool_<kind>_<m|f>.png        the tool art, back rows then front rows, the metal in TOOL_PAL's five iron steps, each part
                                   labelled "B" or "F" with its clip, frame and facing

    python3 pl2_stub.py OUTDIR [--layers base,hair_short,top_shirt,...]

The folder must not be spr/hd: the stub is only for tests (test_pl2.js makes it in a temporary folder, indexes it with
hd_index.py --dir and serves it in place of spr/hd). Nothing in it is art."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hd_index import ramp, outline, ramp2  # noqa: E402

FACINGS = ['S', 'W', 'N', 'E']
FW, FH, AX, AY = 96, 128, 48, 120
TW, TH, TAX, TAY = 192, 224, 96, 176
AXE_MS = [100, 110, 160, 60, 50, 150, 90, 120]
CLIPS = {
    'idle': {'group': 'move', 'row': 0, 'n': 4, 'ms': [300] * 4, 'loop': True, 'blink': 3},
    'walk': {'group': 'move', 'row': 4, 'n': 8, 'ms': [100] * 8, 'loop': True},
    'run': {'group': 'move', 'row': 8, 'n': 6, 'ms': [85] * 6, 'loop': True},
    'reach': {'group': 'move', 'row': 12, 'n': 6, 'ms': [90, 110, 120, 140, 110, 90], 'hit': 3},
    'hurt': {'group': 'move', 'row': 16, 'n': 4, 'ms': [80, 120, 160, 140], 'hold': 2},
    'sit': {'group': 'move', 'row': 20, 'n': 4, 'ms': [500] * 4, 'loop': True, 'blink': 3},
    'spellcast': {'group': 'move', 'row': 24, 'n': 6, 'ms': [110] * 6, 'hold': 5},
    'axe': {'group': 'axe', 'row': 0, 'n': 8, 'ms': AXE_MS, 'hit': 5, 'smear': [4], 'fx': [5, 6], 'jolt': [5], 'tool': True},
    'pick': {'group': 'pick', 'row': 0, 'n': 8, 'ms': AXE_MS, 'hit': 5, 'smear': [4], 'fx': [5, 6], 'jolt': [5], 'tool': True},
    'hoe': {'group': 'hoe', 'row': 0, 'n': 7, 'ms': [90, 110, 120, 60, 50, 140, 110], 'hit': 5, 'smear': [4], 'fx': [5, 6],
            'tool': True},
    'can': {'group': 'can', 'row': 0, 'n': 5, 'ms': [120, 160, 160, 160, 120], 'pour': [1, 2, 3], 'tool': True},
    'rod': {'group': 'rod', 'row': 0, 'n': 9, 'ms': [200, 120, 120, 140, 70, 160, 400, 110, 90], 'tool': True,
            'phases': {'ready': [0], 'power': [1, 2, 3], 'cast': [4, 5], 'wait': [6], 'bite': [7, 6], 'reel': [8, 7]}},
    'strike': {'group': 'strike', 'row': 0, 'n': 6, 'ms': [80, 140, 50, 40, 140, 110], 'hit': 4, 'smear': [3], 'fx': [4],
               'tool': True},
}
GROUPS = {'move': ['idle', 'walk', 'run', 'reach', 'hurt', 'sit', 'spellcast'], 'axe': ['axe'], 'pick': ['pick'], 'hoe': ['hoe'],
          'can': ['can'], 'rod': ['rod'], 'strike': ['strike']}
TOOLS = {'axe': 'axe', 'pick': 'pick', 'hoe': 'hoe', 'can': 'can', 'rod': 'rod',
         'club': 'strike', 'sickle': 'strike', 'machete': 'strike', 'blade': 'strike'}
# where each swing lands, in body frame pixels (§10.3: the axe's stump top; the rest made up for the stub)
TARGET = {
    'axe': {'S': [48, 138.5], 'W': [16, 107.5], 'N': [48, 74.5], 'E': [80, 107.5]},
    'pick': {'S': [48, 138.5], 'W': [16, 107.5], 'N': [48, 74.5], 'E': [80, 107.5]},
    'hoe': {'S': [48, 152], 'W': [8, 121], 'N': [48, 88], 'E': [88, 121]},
    'can': {'S': [48, 152], 'W': [8, 121], 'N': [48, 88], 'E': [88, 121]},
    'strike': {'S': [48, 118], 'W': [6, 86], 'N': [48, 66], 'E': [90, 86]},
}
HEX = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
SLOT = {'skin': '#e8b48c', 'eye': '#3a5a7a', 'hair': '#6a4224', 'top': '#b8402c', 'bottom': '#3a4e7a', 'shoes': '#3a2618',
        'acc': '#c83a5a'}
IRON = [(60, 64, 76), (92, 98, 112), (150, 156, 170), (204, 210, 222), (244, 248, 252)]   # TOOL_PAL s b m l e
WOOD = [(26, 16, 12), (84, 52, 28), (124, 82, 46), (176, 126, 76)]                         # TOOL_PAL K D M L
INK = (16, 12, 20, 255)
FONT = ImageFont.load_default()


def lerp(a, b, u):
    return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]


# ---- the made-up points: hands, grip, tip and depth for every clip, facing and frame
def tip_path(clip, F):
    """The business end's path, frame by frame: from ready, up over the head, down onto the target."""
    tg = TARGET.get(clip, TARGET['axe'])[F]
    side = {'S': 0, 'N': 0, 'W': -1, 'E': 1}[F]
    up = [48 + side * 6, 14]
    ready = [tg[0] - side * 6, tg[1] - 12]
    n = CLIPS[clip]['n']
    if clip == 'can':
        return [[48 + side * 14, 96], lerp([48, 96], tg, .7), lerp([48, 96], tg, .75), lerp([48, 96], tg, .72), [48 + side * 14, 96]]
    if clip == 'rod':
        hi = [48 - side * 20, 4]
        out = [48 + side * 40 if side else 48, 70 if F != 'N' else 50]
        return [[48 + side * 10, 60], lerp([48, 60], hi, .4), lerp([48, 60], hi, .7), hi, lerp(hi, out, .5), out, [out[0], out[1] + 10],
                [out[0], out[1] + 16], [out[0] - side * 8, out[1] - 14]]
    hit = CLIPS[clip].get('hit', n - 1)
    keys = {0: ready, 2 if clip != 'strike' else 1: up, hit: tg}
    pts = []
    ks = sorted(keys)
    for f in range(n):
        if f in keys:
            pts.append(list(keys[f]))
        elif f > hit:
            pts.append(lerp(tg, ready, (f - hit) / max(1, n - 1 - hit)) if f > hit + 1 else [tg[0], tg[1] + 1])
        else:
            a = max(k for k in ks if k < f)
            b = min(k for k in ks if k > f)
            pts.append(lerp(keys[a], keys[b], (f - a) / (b - a)))
    return pts


def frame_points(body, clip, F, f):
    side = {'S': 0, 'N': 0, 'W': -1, 'E': 1}[F]
    wide = 1 if body == 'm' else 0
    rh = [40 - wide, 92] if F == 'S' else [56 + wide, 92] if F == 'N' else [48 + side * 4, 92]
    lh = [56 + wide, 92] if F == 'S' else [40 - wide, 92] if F == 'N' else [48 - side * 4, 91]
    if clip in ('walk', 'run'):
        sw = [0, 3, 5, 3, 0, -3, -5, -3][f % 8] if clip == 'walk' else [0, 5, 7, 0, -5, -7][f]
        rh = [rh[0] + (sw if side else 0), rh[1] - (abs(sw) if not side else 0)]
        lh = [lh[0] - (sw if side else 0), lh[1] - (0 if side else abs(sw) // 2)]
    if clip == 'reach':
        dip = [0, 10, 18, 22, 12, 2][f]
        rh = [rh[0] + side * dip // 2, rh[1] + dip]
        lh = [lh[0] + side * dip // 2, lh[1] + dip - 2]
    p = {'hand': [rh, lh]}
    if CLIPS[clip].get('tool'):
        tip = tip_path(clip, F)[f]
        grip = lerp([48 + side * 4, 80], tip, .35)
        p['hand'] = [[round(grip[0]), round(grip[1])], [round(grip[0]) - (side or 1) * 3, round(grip[1]) + 4]]
        p['grip'] = [round(grip[0], 1), round(grip[1], 1)]
        p['tip'] = [round(tip[0], 1), round(tip[1], 1)]
        one = clip in ('can', 'strike', 'rod')
        d = ('front' if F in ('S', 'E') else 'back') if one else ('back' if F == 'N' else 'front')
        if clip in ('axe', 'pick') and f == 4 and F != 'N':
            d = 'both'
        p['depth'] = d
    return p


def table():
    pts = {b: {c: {F: [frame_points(b, c, F, f) for f in range(CLIPS[c]['n'])] for F in FACINGS} for c in CLIPS} for b in 'mf'}
    return {'v': 2, 'stub': True, 'facings': FACINGS, 'frame': {'fw': FW, 'fh': FH, 'ax': AX, 'ay': AY},
            'tool': {'fw': TW, 'fh': TH, 'ax': TAX, 'ay': TAY}, 'groups': GROUPS, 'clips': CLIPS, 'points': pts, 'target': TARGET}


# ---- the sheets
def group_size(g):
    cl = [CLIPS[c] for c in GROUPS[g]]
    return max(c['n'] for c in cl), max(c['row'] + len(FACINGS) for c in cl)


def label(d, x, y, s, fill=INK):
    d.fontmode = '1'   # hard-edged letters: no soft pixels
    d.text((x, y), s, fill=fill, font=FONT)


def body_frame(im, ox, oy, body, clip, F, f, pts, layer):
    """One frame of one layer: a plain figure, its feet on row 120."""
    d = ImageDraw.Draw(im)
    kind = layer.split('_')[0]
    slot = {'base': 'skin', 'hair': 'hair', 'top': 'top', 'bottom': 'bottom', 'shoes': 'shoes'}.get(kind, 'acc')
    R = ramp(HEX(SLOT[slot]))
    lo = outline(R[3])   # the outline as pl2x.style_ramp keys it: the base step's
    bend = {'reach': [0, 4, 8, 10, 5, 1], 'hurt': [2, 6, 10, 4]}.get(clip, [0] * 9)[f % 9] if clip in ('reach', 'hurt') else 0
    sit = 14 if clip == 'sit' else 0
    bob = [0, 1, 2, 1, 0, 1, 2, 1][f % 8] if clip in ('walk', 'run') else 0
    hx, hy = ox + 48, oy + 30 + bend + sit + bob
    w = 15 if body == 'm' else 13
    if kind == 'base':
        d.ellipse([hx - 11, hy - 14, hx + 11, hy + 10], fill=R[3] + (255,), outline=lo + (255,))      # head
        d.rectangle([hx - w, hy + 12, hx + w, oy + 92 + sit // 2], fill=R[2] + (255,), outline=lo + (255,))   # torso
        for lx in (-7, 3):
            d.rectangle([hx + lx, oy + 92 + sit // 2, hx + lx + 4, oy + 119], fill=R[1] + (255,))               # legs
        E = ramp(HEX(SLOT['eye']))
        ex = {'S': [-5, 3], 'W': [-7], 'E': [5], 'N': []}[F]
        if not (clip == 'idle' and f == 3) and not (clip == 'sit' and f == 3):
            for x in ex:
                d.rectangle([hx + x, hy - 3, hx + x + 2, hy - 1], fill=E[1] + (255,))
        for (px, py) in pts['hand']:
            d.rectangle([ox + px - 2, oy + py - 2, ox + px + 2, oy + py + 2], fill=R[4] + (255,), outline=lo + (255,))
        label(d, ox + 2, oy + 1, f'{clip[:5].upper()} {f} {F}')
        label(d, ox + 2, oy + 104, body.upper(), fill=(255, 255, 255, 255))
    elif kind == 'hair':   # in the hair's own v2 ramp: base, outline, and a stripe of the shine step
        R2 = ramp2(HEX(SLOT['hair']), 'hair')
        d.rectangle([hx - 12, hy - 15, hx + 12, hy - 6 if F != 'N' else hy + 6], fill=R2[3] + (255,), outline=R2[0] + (255,))
        d.rectangle([hx - 6, hy - 13, hx + 4, hy - 12], fill=R2[5] + (255,))
    elif kind == 'top':
        d.rectangle([hx - w - 1, hy + 12, hx + w + 1, oy + 80 + sit // 2], fill=R[3] + (255,), outline=lo + (255,))
    elif kind == 'bottom':
        d.rectangle([hx - w, oy + 80 + sit // 2, hx + w, oy + 104], fill=R[3] + (255,), outline=lo + (255,))
    elif kind == 'shoes':
        d.rectangle([hx - 9, oy + 114, hx + 9, oy + 119], fill=R[2] + (255,), outline=lo + (255,))
    else:
        d.rectangle([hx - 4, hy + 12, hx + 4, hy + 16], fill=R[3] + (255,), outline=lo + (255,))


def layer_sheet(layer, g, body, tab):
    nc, nr = group_size(g)
    im = Image.new('RGBA', (nc * FW, nr * FH), (0, 0, 0, 0))
    for c in GROUPS[g]:
        C = CLIPS[c]
        for i, F in enumerate(FACINGS):
            for f in range(C['n']):
                body_frame(im, f * FW, (C['row'] + i) * FH, body, c, F, f, tab['points'][body][c][F][f], layer)
    return im


def tool_sheet(kind, body, tab):
    clip = TOOLS[kind]
    C = CLIPS[clip]
    im = Image.new('RGBA', (C['n'] * TW, 2 * len(FACINGS) * TH), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, F in enumerate(FACINGS):
        for f in range(C['n']):
            p = tab['points'][body][clip][F][f]
            parts = {'back': [0], 'front': [1], 'both': [0, 1], '': []}[p['depth']]
            for part in parts:
                ox, oy = f * TW + (TAX - AX), (part * len(FACINGS) + i) * TH + (TAY - AY)
                gx, gy = ox + p['grip'][0], oy + p['grip'][1]
                tx, ty = ox + p['tip'][0], oy + p['tip'][1]
                d.line([gx, gy, tx, ty], fill=WOOD[2] + (255,), width=3)
                d.line([gx, gy, tx, ty], fill=WOOD[3] + (255,), width=1)
                for k, col in enumerate(IRON):                       # the head, in the five iron steps
                    d.rectangle([tx - 5 + k * 2, ty - 4, tx - 4 + k * 2, ty + 4], fill=col + (255,))
                if f in C.get('smear', []):
                    d.arc([tx - 20, ty - 30, tx + 20, ty + 10], 200, 340, fill=(250, 246, 232, 255), width=2)
                label(d, f * TW + 3, (part * len(FACINGS) + i) * TH + 2, f"{'BF'[part]} {kind[:5].upper()} {f} {F}")
    return im


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith('-'):
        sys.exit(__doc__)
    out = sys.argv[1]
    hd = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'spr', 'hd'))
    if os.path.normpath(os.path.abspath(out)) == hd:
        sys.exit('the stub is test art: write it somewhere other than spr/hd')
    layers = ['base']
    if '--layers' in sys.argv:
        layers = [s for s in sys.argv[sys.argv.index('--layers') + 1].split(',') if s]
    groups = list(GROUPS)
    if '--groups' in sys.argv:
        groups = sys.argv[sys.argv.index('--groups') + 1].split(',')
    os.makedirs(out, exist_ok=True)
    tab = table()
    with open(os.path.join(out, 'pl2.json'), 'w') as f:
        json.dump(tab, f)
    n = 0
    for body in 'mf':
        for g in groups:
            for L in layers:
                layer_sheet(L, g, body, tab).save(os.path.join(out, f"pl2_{L}{'' if g == 'move' else '_' + g}_{body}.png"), optimize=True)
                n += 1
        for kind in TOOLS:
            tool_sheet(kind, body, tab).save(os.path.join(out, f'pl2_tool_{kind}_{body}.png'), optimize=True)
            n += 1
    print(f'wrote the v2 stub: pl2.json and {n} sheets in {out}')


if __name__ == '__main__':
    main()
