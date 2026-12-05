"""Read today's motion out of the 1x player body sheets, so the 2x bodies move exactly as today (owner: keep the frame
counts, timing and poses). The 1x base layer paints its joints in their own colour slots (hand, wrist, knee, shin, ankle),
so every frame gives its keypoints directly:

  head top and axis, torso top/bottom/centre (the grey underlayer), each hand and wrist, each knee and ankle, each foot's
  sole and toe, and whether the eyes are open.

  python3 pose1x.py [sheet]     -> prints a summary; poses() is used by game2x.py
"""
import os, sys, json
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
TWO_D = os.path.normpath(os.path.join(HERE, '..', '..'))
PL = os.path.join(TWO_D, 'spr', 'lpc', 'pl')
FW, FH = 48, 64

def slot_colours():
    """slot -> {colour: step}, from the generator's ramps (hd_index.py --ramps)"""
    import subprocess
    out = subprocess.run([sys.executable, os.path.join(HERE, 'hd_index.py'), '--ramps'], capture_output=True, text=True).stdout
    S = {}
    for ln in out.split('\n')[1:]:
        t = ln.replace('|', ' ').split()
        if len(t) >= 11 and t[1].startswith('#'):
            S[t[0]] = {'fill': t[1:6], 'out': t[6:11]}
    return S

SLOTS = slot_colours()
def _hx(c): c = c.lstrip('#'); return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16))
COL2SLOT = {}
for s, d in SLOTS.items():
    for i, c in enumerate(d['fill']): COL2SLOT.setdefault(_hx(c), (s, i))
    for i, c in enumerate(d['out']): COL2SLOT.setdefault(_hx(c), (s, 5 + i))
GREY = {(0xa0, 0x9c, 0x94), (0x7c, 0x78, 0x72), (0x5a, 0x56, 0x52), (0xbe, 0xba, 0xb2), (0x3a, 0x36, 0x34)}

ROWS = {}   # row -> (clip, facing)
for base, clip, n in ((0, 'walk', 4), (4, 'run', 4), (8, 'idle', 4), (12, 'thrust', 4), (16, 'slash', 4), (21, 'spellcast', 4), (25, 'sit', 4)):
    for i, f in enumerate('NWSE'): ROWS[base + i] = (clip, f)
ROWS[20] = ('hurt', 'S')

def comps(mask):
    """connected components (8-way) of a boolean array -> list of (ys, xs)"""
    seen = np.zeros_like(mask); out = []
    H, W = mask.shape
    for y, x in zip(*np.nonzero(mask)):
        if seen[y, x]: continue
        st = [(y, x)]; seen[y, x] = True; ys = []; xs = []
        while st:
            cy, cx = st.pop(); ys.append(cy); xs.append(cx)
            for j in (-1, 0, 1):
                for i in (-1, 0, 1):
                    ny, nx = cy + j, cx + i
                    if 0 <= ny < H and 0 <= nx < W and mask[ny, nx] and not seen[ny, nx]: seen[ny, nx] = True; st.append((ny, nx))
        out.append((np.array(ys), np.array(xs)))
    return out

def frame_pose(fr):
    """keypoints of one 48x64 frame, in 1x pixel-centre coordinates (x + 0.5)"""
    a = np.array(fr.convert('RGBA')); op = a[:, :, 3] > 0
    if not op.any(): return None
    lab = np.full(op.shape, '', dtype=object); step = np.zeros(op.shape, int)
    grey = np.zeros(op.shape, bool)
    for y, x in zip(*np.nonzero(op)):
        c = tuple(int(v) for v in a[y, x, :3])
        if c in GREY: grey[y, x] = True; continue
        s = COL2SLOT.get(c)
        if s: lab[y, x] = s[0]; step[y, x] = s[1]
    P = {}
    ys, xs = np.nonzero(op); P['top'] = int(ys.min()); P['bottom'] = int(ys.max())
    gy, gx = np.nonzero(grey)
    if len(gy):
        P['torso_top'] = int(gy.min()); P['torso_bot'] = int(gy.max()); P['torso_cx'] = float(gx.mean() + 0.5)
    head = op & (np.arange(op.shape[0])[:, None] < P.get('torso_top', 40))
    hy, hxs = np.nonzero(head)
    P['head_cx'] = float(hxs.mean() + 0.5) if len(hxs) else 24.0
    for s in ('hand', 'wrist', 'knee', 'ankle', 'shin'):
        cs = comps(lab == s)
        L = []
        for cy, cx in cs:
            if len(cy) < 2: continue
            lum = float(np.mean([a[y, x, :3].astype(float) @ [0.3, 0.59, 0.11] for y, x in zip(cy, cx)]))
            L.append({'x': float(cx.mean() + 0.5), 'y': float(cy.mean() + 0.5), 'n': int(len(cy)), 'lum': lum,
                      'x0': int(cx.min()), 'x1': int(cx.max()), 'y0': int(cy.min()), 'y1': int(cy.max())})
        P[s] = sorted(L, key=lambda d: d['x'])
    # feet: skin below the ankles (the sole and the toe)
    feet = []
    for an in P['ankle']:
        m = np.zeros(op.shape, bool)
        y0 = an['y1'] + 1
        x0, x1 = an['x0'] - 4, an['x1'] + 5
        m[y0:min(op.shape[0], y0 + 6), max(0, x0):min(op.shape[1], x1)] = (lab == 'skin')[y0:min(op.shape[0], y0 + 6), max(0, x0):min(op.shape[1], x1)]
        fy, fx = np.nonzero(m)
        if len(fy): feet.append({'x0': int(fx.min()), 'x1': int(fx.max()), 'y1': int(fy.max()), 'cx': float(fx.mean() + 0.5)})
        else: feet.append(None)
    P['feet'] = feet
    P['eye_px'] = int(np.sum(lab == 'eye'))
    return P

def poses(sheet='pl_base', rows=None, row0=0):
    im = Image.open(os.path.join(PL, sheet + '.png')).convert('RGBA')
    nrows = im.height // FH; out = {}
    for r in range(nrows):
        R = r + row0
        if rows is not None and R not in rows: continue
        L = []
        for c in range(im.width // FW):
            L.append(frame_pose(im.crop((c * FW, r * FH, c * FW + FW, r * FH + FH))))
        out[R] = L
    return out

if __name__ == '__main__':
    sh = sys.argv[1] if len(sys.argv) > 1 else 'pl_base'
    P = poses(sh)
    for r in sorted(P):
        for c, p in enumerate(P[r]):
            if not p: continue
            hs = ' '.join(f"h({d['x']:.1f},{d['y']:.1f})" for d in p['hand']); an = ' '.join(f"a({d['x']:.1f},{d['y']:.1f})" for d in p['ankle'])
            print(r, ROWS.get(r), c, 'top', p['top'], 'torso', p.get('torso_top'), p.get('torso_bot'), 'hcx %.1f' % p['head_cx'], hs, an, 'eye', p['eye_px'])
