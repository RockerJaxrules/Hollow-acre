#!/usr/bin/env python3
"""hoe_sn_judge.py: the critic folder for HER HOE facing S and N, the finished swings (tools_f HOE['S'], HOE['N'] on
grids_f THRUST_HOE_S and THRUST_HOE_N), beside today's, under neutral names.

    python3 -I hoe_sn_judge.py build <folder> [round]     the folder (judge/hoe_SN_r1; round 2: judge/hoe_SN_r2)
    python3 -I hoe_sn_judge.py verify <folder> [round]    rebuild it and compare byte for byte (brief.txt, written by hand, left out)

Two pieces, K and M, each the same 8-frame action in both facings, with no label saying whose they are: K is ours (her
reset figure, the hoe drawn per frame, composed in the game's order by sample.thrust_tool_rgba), M is today's (today's
farmer_hoe rows with today's stamped hoe, judge.today_tool_frames). Both are shown the same way:
  <piece>_<S|N>_strip_1x / _4x.png     frames 0-7 on a plain light ground
  <piece>_<S|N>_soil_1x / _4x.png      the same on the farm's own ground where a tap stands her today: the dirt, the game's
                                       pale marker on the square, the square repainted from frame 5, the game's soil burst
                                       thrown from the square's near edge (concepts_hoe.py's ports of the engine, read only)
  <piece>_<S|N>_contact_4x.png         the stills that show the motion: each frame over its number, name and time, flat
                                       ground above, the farm's ground below
  <piece>_<S|N>_gametiming_1x / _4x.gif  the swing at the game's timing on the farm's ground
  <piece>_grey_4x.png                  both facings in grey (value only)
  pieces_<S|N>_soil_4x.png             both pieces' soil rows on one sheet
Nothing here is new art: the script only composes and lays out.

ROUND 2 (judge/hoe_SN_r2) shows three pieces the same way, under new letters: F is round 2 (hoe_r2.py's frames, on the hoe's own
64x80 cell), H is today's, L is round 1 (the stand-in that is installed, tools_f HOE and grids_f THRUST_HOE). Every piece is laid
on one canvas size (64 x 88: 8 px each side and above her cell, 24 rows under it), so a file's size says nothing about its piece.
A fourth piece, D, is the comparison: her PICK swing facing E, a row that has passed (tools_f PICK on grids_f THRUST_PICK_E, lock
thrust_pick_E_r3), shown from the side on the farm's plain dirt (no square, no marker, no burst: a pick has no soil to turn).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import sample
import judge as J
import concepts_hoe as CH

PIECES = ('K', 'M')                 # K ours, M today's (the folder never says which)
ROUND = 1
WHOSE = {'K': 'r1', 'M': 'today'}   # round 2: {'F': 'r2', 'H': 'today', 'L': 'r1'} (set_round)
R2_ROWS = 88                        # round 2's canvas rows: judge.py's 8 above her cell and the hoe's cell of 80
TIP_TODAY = {'S': 25, 'N': 25}      # today's blade column (its stamped hoe goes straight ahead of him on his own column)
BG = (150, 146, 140)
INK = (20, 18, 24)
LIGHT = (228, 223, 214)


def set_round(n):
    global ROUND, PIECES, WHOSE
    ROUND = int(n)
    if ROUND == 2:
        PIECES, WHOSE = ('D', 'F', 'H', 'L'), {'D': 'pick', 'F': 'r2', 'H': 'today', 'L': 'r1'}


def facings(piece):
    return 'E' if WHOSE[piece] == 'pick' else 'SN'


def frames(piece, f):
    """the 8 frames of a piece facing f, as RGBA on judge.py's padded canvas (PAD: 8 px each side and above, 12 below; in
    round 2 every piece on 64 x 88, the hoe's own cell under judge.py's 8 rows)"""
    w = WHOSE[piece]
    if w == 'r2':
        import hoe_r2
        fr = []
        for k in range(8):
            a = np.zeros((J.PAD[1] + hoe_r2.CH, hoe_r2.CW, 4), np.uint8)
            a[J.PAD[1]:] = hoe_r2.frame(f, k)
            fr.append(a)
    elif w == 'r1':
        fr = [J.padded(sample.thrust_tool_rgba('f', f, k, 'hoe')) for k in range(8)]
    elif w == 'pick':
        fr = [J.padded(sample.thrust_tool_rgba('f', f, k, 'pick')) for k in range(8)]
    else:
        rows, tool = J.clip_rows('thrust_hoe')
        r, n = rows[f]
        fr = J.today_tool_frames('hoe', f, n, J.cut(J.today_sheet(tool), r, n))
    if ROUND == 2:
        out = []
        for a in fr:
            b = np.zeros((R2_ROWS, a.shape[1], 4), np.uint8)
            b[:a.shape[0]] = a
            out.append(b)
        fr = out
    return fr


def tip_col(piece, f):
    w = WHOSE[piece]
    if w == 'r2':
        import hoe_r2
        return hoe_r2.tip(f, 5)[0]
    if w == 'r1':
        return sample.tool_parts('f', 'hoe', f, 5)['tip'][0]
    return TIP_TODAY[f]


def ground(f, k):
    """the farm's ground for frame k at today's spot, as concepts_hoe draws it (RGB float); facing E (the comparison piece)
    the plain dirt of the S shot, with no square"""
    if 'd' not in CH._TEX:
        CH._TEX['d'] = np.array(Image.open(CH.TEX_DIRT).convert('RGB'))
        CH._TEX['t'] = CH.tilled_square(*CH.TILE_IJ)
    if f == 'E':
        y0, y1 = CH.SHOT_ROWS['S']
        tx, ty = CH.tile_xy('S', CH.TODAY['S'])
        wx0, wy0 = (CH.TILE_IJ[0] - 5) * 32 - tx, CH.TILE_IJ[1] * 32 - ty
        return CH._TEX['d'][(np.arange(y0, y1) + wy0) % 192][:, (np.arange(CH.SHOT_W) + wx0) % 192].astype(np.float64)
    y0, y1 = CH.SHOT_ROWS[f]
    tx, ty = CH.tile_xy(f, CH.TODAY[f])
    wx0, wy0 = (CH.TILE_IJ[0] - 5) * 32 - tx, CH.TILE_IJ[1] * 32 - ty
    out = CH._TEX['d'][(np.arange(y0, y1) + wy0) % 192][:, (np.arange(CH.SHOT_W) + wx0) % 192].astype(np.float64)
    if k >= CH.FIRE:
        t = CH._TEX['t']
        for y in range(32):
            for x in range(32):
                if t[y, x, 3] and y0 <= ty + y < y1:
                    out[ty + y - y0, tx + x] = t[y, x, :3]
    for (x, y, w, h, rgb, a) in ((tx + 1, ty + 1, 29, 29, (0, 0, 0), .35), (tx, ty, 31, 31, (255, 240, 200), .75)):
        for yy in range(y, y + h + 1):
            for xx in range(x, x + w + 1):
                if (yy in (y, y + h) or xx in (x, x + w)) and y0 <= yy < y1 and 0 <= xx < CH.SHOT_W:
                    out[yy - y0, xx] = out[yy - y0, xx] * (1 - a) + np.array(rgb) * a
    return out


def over(dst, a, f, pad=True):
    """a padded frame over a shot (her cell's corner at the shot's (PAD, 0 - first row))"""
    y0, y1 = CH.SHOT_ROWS['S' if f == 'E' else f]
    ox, oy = CH.PAD - J.PAD[0], -y0 - J.PAD[1]
    for y in range(a.shape[0]):
        for x in range(a.shape[1]):
            if a[y, x, 3] and 0 <= oy + y < y1 - y0 and 0 <= ox + x < CH.SHOT_W:
                dst[oy + y, ox + x] = a[y, x, :3]
    return dst


def burst(dst, piece, f, k):
    """the game's soil burst (concepts_hoe.burst_px's port of engine.js), from the square's near edge at the blade's column"""
    if k < CH.FIRE or f == 'E':
        return dst
    y0, y1 = CH.SHOT_ROWS[f]
    ex = min(max(tip_col(piece, f), 24 - 16), 24 + 15)
    oy = 60 + CH.TODAY[f][1] + (-16 if f == 'S' else 15)
    t = CH.BURST_T[k]
    for i in range(14):
        r = [CH.soil_hash(i * 7 + j, 31 + j * 5) for j in range(4)]
        a, sp, vy, life = r[0] * 2 * np.pi, 1.6 * (.3 + r[1] * .7), 2 * (1 + r[2]), .6 * (.6 + r[3] * .6)
        if t > life:
            continue
        x = int(np.floor(ex + np.cos(a) * sp * t * 32 + .5))
        y = int(np.floor(oy + np.sin(a) * sp * .6 * t * 32 - max(0.0, vy * t - 2 * t * t) * 32 + .5))
        al = 1 - t / life
        for yy in (y, y + 1):
            for xx in (CH.PAD + x, CH.PAD + x + 1):
                if y0 <= yy < y1 and 0 <= xx < CH.SHOT_W:
                    dst[yy - y0, xx] = dst[yy - y0, xx] * (1 - al) + np.array(CH.BURST_RGB) * al
    return dst


def soil(piece, f):
    fr = frames(piece, f)
    return [np.floor(burst(over(ground(f, k), fr[k], f), piece, f, k) + .5).astype(np.uint8) for k in range(8)]


def flat(piece, f):
    out = []
    for a in frames(piece, f):
        g = np.zeros(a.shape[:2] + (3,), np.uint8)
        g[:] = LIGHT
        o = a[..., 3] > 0
        g[o] = a[o][:, :3]
        out.append(g)
    return out


def grey(a):
    v = (a[..., 0] * .299 + a[..., 1] * .587 + a[..., 2] * .114).astype(np.uint8)
    return np.stack([v, v, v], -1)


def contact(piece, f, scale=4):
    fl, so = flat(piece, f), soil(piece, f)
    gap, lab = 2 * scale, 14
    cw = max(fl[0].shape[1], so[0].shape[1]) * scale
    H1, H2 = fl[0].shape[0] * scale, so[0].shape[0] * scale
    out = Image.new('RGB', (6 + 8 * (cw + gap), 4 + lab + H1 + gap + H2 + gap), BG)
    d = ImageDraw.Draw(out)
    for k in range(8):
        x = 6 + k * (cw + gap)
        d.text((x, 3), '%d  %s  %d ms' % (k, CH.WORDS[k], CH.DURS[k]), fill=INK)
        for a, y in ((fl[k], 4 + lab), (so[k], 4 + lab + H1 + gap)):
            im = Image.fromarray(a, 'RGB').resize((a.shape[1] * scale, a.shape[0] * scale), Image.NEAREST)
            out.paste(im, (x + (cw - im.width) // 2, y))
    return out


def build(out):
    os.makedirs(out, exist_ok=True)
    side = {'S': 'facing the camera', 'N': 'from behind', 'E': 'from the side'}
    for f in 'SNE':
        rows, labels = [], []
        for p in PIECES:
            if f not in facings(p):
                continue
            fl, so = flat(p, f), soil(p, f)
            rows.append(so)
            labels.append('%s    frames 0-7' % p)
            for sc in (1, 4):
                CH.row_sheet([fl], [labels[-1]], sc).save(os.path.join(out, '%s_%s_strip_%dx.png' % (p, f, sc)))
                CH.row_sheet([so], [labels[-1]], sc).save(os.path.join(out, '%s_%s_soil_%dx.png' % (p, f, sc)))
                CH.save_gif(so, os.path.join(out, '%s_%s_gametiming_%dx.gif' % (p, f, sc)), sc)
            contact(p, f).save(os.path.join(out, '%s_%s_contact_4x.png' % (p, f)))
        if len(rows) > 1:
            CH.row_sheet(rows, labels, 4).save(os.path.join(out, 'pieces_%s_soil_4x.png' % f))
    for p in PIECES:
        CH.row_sheet([[grey(a) for a in flat(p, f)] for f in facings(p)],
                     ['%s    %s, frames 0-7, in grey' % (p, side[f]) for f in facings(p)],
                     4).save(os.path.join(out, '%s_grey_4x.png' % p))


def verify(have):
    import tempfile, filecmp
    with tempfile.TemporaryDirectory() as tmp:
        build(tmp)
        mine = sorted(os.listdir(tmp))
        theirs = sorted(x for x in os.listdir(have) if x != 'brief.txt')
        diff = [x for x in mine if x not in theirs or not filecmp.cmp(os.path.join(tmp, x), os.path.join(have, x), shallow=False)]
        extra = [x for x in theirs if x not in mine]
        print('%d files rebuilt, %s' % (len(mine), 'all the same byte for byte' if not diff and not extra
                                        else 'DIFFERENT %s, not rebuilt %s' % (diff, extra)))
        return len(diff) + len(extra)


if __name__ == '__main__':
    if len(sys.argv) > 3:
        set_round(sys.argv[3])
    if sys.argv[1] == 'build':
        build(sys.argv[2])
    elif sys.argv[1] == 'verify':
        sys.exit(1 if verify(sys.argv[2]) else 0)
