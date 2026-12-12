"""The tool split by depth (P1g clothes round 2; pl2x.tool_layers): a tool the rig draws BEHIND the torso goes to the tool's back
part wherever no body lies under it, so what a layer adds past the body's outline (a skirt, a hood, a scarf's tail, long hair) covers
it as the rig's depth sort does. The locked tools' look must not change, so this checks the INVARIANT first: with no garments, for
every tool clip, frame, facing and body (every weapon on the strike), the composite as the game stacks it (the back part, the body
layer, the front part) is pixel-identical to today's installed sheets'. Only then does it write the new pl2_tool_* sheets and the
points' depths in pl2.json.

  python3 toolsplit2.py check            -> the invariant, per clip and body (exit 1 on any difference)
  python3 toolsplit2.py install          -> the invariant, then (only at 0 px) the new tool sheets and pl2.json's tool points
"""
import os, sys, json
os.environ.setdefault('ART2X_H', '168')
import numpy as np
from PIL import Image
import pl2x
S = pl2x.S

TW, TH, TOX, TOY, FW, FH = pl2x.TW, pl2x.TH, pl2x.TOX, pl2x.TOY, 96, pl2x.FH
TOOLC = [c for c in pl2x.DRAWN if pl2x.CLIPS[c].get('tool')]

def task(args):
    body, c = args; pl2x.setup()
    bs, ts, pts, _, _ = pl2x.build_tool(body, c)
    return body, c, np.array(bs), {k: np.array(v) for k, v in ts.items()}, pts

def composite(tsheet, bsheet, c, k, i):
    """one frame as pl2.js stacks it, in the tool frame (TW x TH): the back part, the body layer at its anchor, the front part"""
    cl = pl2x.CLIPS[c]; out = Image.new('RGBA', (TW, TH), (0, 0, 0, 0))
    for part in (0, None, 1):
        if part is None:
            fr = bsheet[(cl['row'] + k) * FH:(cl['row'] + k + 1) * FH, i * FW:(i + 1) * FW]
            out.alpha_composite(Image.fromarray(fr), (TOX, TOY))
        else:
            r = part * len(pl2x.FACINGS) + k
            out.alpha_composite(Image.fromarray(tsheet[r * TH:(r + 1) * TH, i * TW:(i + 1) * TW]))
    return np.array(out)

def invariant(results):
    """[(body, clip, kind, differing px, moved px)] against the installed sheets"""
    rows = []
    for (body, c), (bs, ts, pts) in sorted(results.items()):
        g = pl2x.CLIPS[c]['group']
        old_b = np.array(Image.open(os.path.join(pl2x.HD, f'pl2_base_{g}_{body}.png')).convert('RGBA'))
        for kind, new_t in ts.items():
            old_t = np.array(Image.open(os.path.join(pl2x.HD, f'pl2_tool_{kind}_{body}.png')).convert('RGBA'))
            n = moved = 0
            for k in range(4):
                for i in range(pl2x.CLIPS[c]['n']):
                    a = composite(old_t, old_b, c, k, i); b = composite(new_t, bs, c, k, i)
                    n += int((a != b).any(-1).sum())
            moved = int(((old_t != new_t).any(-1)).sum())
            rows.append((body, c, kind, n, moved, int((old_b != bs).any(-1).sum())))
    return rows

def main(install=False):
    from multiprocessing import Pool
    with Pool(4, initializer=pl2x.setup) as pool:
        res = {}
        for body, c, bs, ts, pts in pool.imap_unordered(task, [(b, c) for b in pl2x.BODIES for c in TOOLC]):
            res[(body, c)] = (bs, ts, pts); print('built', body, c, flush=True)
    rows = invariant(res); bad = 0
    for body, c, kind, n, moved, bdiff in rows:
        print(f'{"PASS" if n == 0 and bdiff == 0 else "FAIL"} tool-split-invariant {body} {c} {kind}: the composite (back part, body layer, front part) '
              f'against today\'s, every frame and facing: {n} px apart; {moved} px of the tool sheet moved between its parts; the body layer {bdiff} px apart')
        bad += n + bdiff
    if bad: print('FAIL: not installed'); return 1
    if install:
        for (body, c), (bs, ts, pts) in res.items():
            for kind, t in ts.items():
                Image.fromarray(t).save(os.path.join(pl2x.HD, f'pl2_tool_{kind}_{body}.png'), optimize=True)
        J = os.path.join(pl2x.HD, 'pl2.json'); tab = json.load(open(J))
        for (body, c), (bs, ts, pts) in res.items(): tab['points'][body][c] = pts
        json.dump(tab, open(J, 'w'), separators=(',', ':'))
        print('installed the tool sheets and pl2.json\'s tool points')
    return 0

if __name__ == '__main__':
    sys.exit(main(install=sys.argv[1:2] == ['install']))
