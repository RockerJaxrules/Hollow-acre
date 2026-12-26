#!/usr/bin/env python3
"""The drills (plan F5): small pieces from the kit judged beside the MATCHING crop of a Sun Haven bust (study only, never committed).

    python3 drills.py preview <cid> <out.png> [grid]     the head crop at 1x and 3x (with a head-units grid to design clumps)
    python3 drills.py hair <judge folder> [round note]   the hair drill folder: sh_ref.png, ours at 1x/3x, measures.json, brief.txt
"""
import sys, os, json
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import bust3d, kit   # noqa: E402

SHB = '/tmp/claude-0/s/888419612130/scratchpad/references/sunhaven_full/portraits/busts'


def sh_img(name, season='Spring'):
    p = os.path.join(SHB, season, '%s_Bust_%s-default_native.png' % (season, name))
    return np.array(Image.open(p).convert('RGBA'))


def head_box(cid, img, pad=6):
    """the head-and-hair crop: from the top of the figure to just under the chin, the hair's width"""
    b = bust3d.bust(cid)
    cu, cv, r = __import__('kit_clumps').head_frame(b)
    y1 = int(min(kit.CH, cv + 2.0 * r)); x0 = int(max(0, cu - 2.0 * r)); x1 = int(min(kit.CW, cu + 2.0 * r))
    return x0, 0, x1, y1, (cu, cv, r)


def preview(cid, out, grid=False, expr='neutral'):
    img = bust3d.cell(cid, expr, 'day')
    x0, y0, x1, y1, (cu, cv, r) = head_box(cid, img)
    c = bust3d.on_bg(img)[y0:y1, x0:x1]
    big = Image.fromarray(bust3d.scale(c, 4))
    if grid:
        d = ImageDraw.Draw(big)
        for g in np.arange(-2, 2.01, .25):
            X = (cu + g * r - x0) * 4; Y = (cv + g * r - y0) * 4
            col = (255, 255, 255) if abs(g) < 1e-6 else ((90, 200, 255) if abs(g * 2 - round(g * 2)) < 1e-6 else (60, 90, 110))
            d.line([(X, 0), (X, big.height)], fill=col, width=1); d.line([(0, Y), (big.width, Y)], fill=col, width=1)
            if abs(g * 2 - round(g * 2)) < 1e-6:
                d.text((X + 2, 2), '%.1f' % g, fill=(255, 255, 0)); d.text((2, Y + 1), '%.1f' % g, fill=(255, 255, 0))
    sm = Image.fromarray(c).convert('RGB')
    o = Image.new('RGB', (sm.width + 6 + big.width, big.height), (40, 30, 24)); o.paste(sm, (0, 0)); o.paste(big, (sm.width + 6, 0))
    o.save(out); print(out, o.size, 'frame', round(cu, 1), round(cv, 1), round(r, 1))


def measures(cid):
    """the drill's numbers before anyone looks: the head-and-hair jaggedness (parity's rule), face width at the eyes, colours"""
    img = bust3d.cell(cid); a = img[..., 3] > 0
    hp = bust3d.head_props(cid)
    return dict(jag=bust3d.jag(a, int(kit.CH * .42)), face_w=hp['face_w'], head_w=hp['head_w'],
                colours=len({tuple(c) for c in img[a][:, :3]}), lines=round(float(bust3d.line_density(img)), 1))


HAIR = [('mae_d1', 'mae', 'Caitlyn: long, wavy, fading to pink', ('Lucia', 'Spring', (8, 0, 140, 118))),
        ('pip_d1', 'pip', 'Everett: a short messy side-swept fringe', ('Liam', 'Spring', (4, 0, 136, 118))),
        ('gideon_d1', 'gideon', 'Gideon: a matte buzz edge', ('Nathaniel', 'Spring', (50, 0, 182, 118)))]


# the method change (hair r4 / hands r3): hand-placed grids (grids.py); "before" is the procedural kit's last round
HAIR_PX = [('mae_px', 'mae_d1', 'Caitlyn: long, wavy, fading to pink', ('Lucia', 'Spring', (8, 0, 140, 118))),
           ('pip_px', 'pip_d1', 'Everett: a full side-swept fringe, messy top', ('Liam', 'Spring', (4, 0, 136, 118))),
           ('gideon_px', 'gideon_d1', 'Gideon: a matte buzz, M hairline', ('Nathaniel', 'Spring', (50, 0, 182, 118)))]


def old_cell(old):
    """the "before" column: a variant's cell, or a cell PNG kept from the last critic round (the same ids are redrawn round to round)"""
    if old.endswith('.png'): return np.array(Image.open(old).convert('RGBA'))
    return bust3d.cell(old)


def tile(img, box, label_txt, k=3):
    c = bust3d.on_bg(img)[box[1]:box[3], box[0]:box[2]]
    return bust3d.label(bust3d.scale(c, k), label_txt, h=14)


def hair_folder(out, note='', items=None):
    """the hair drill folder: each of ours (head crop) beside the matching Sun Haven head crop at the same scale (3x), TODAY (round 3b)
    beside, the 1x crops, and the numbers"""
    os.makedirs(out, exist_ok=True)
    rows, rows1, M = [], [], {}
    for cid, old, what, (shn, season, sbox) in (items or HAIR):
        img = bust3d.cell(cid); x0, y0, x1, y1, fr = head_box(cid, img)
        box = (x0, 0, x1, min(y1, 118))
        sh = sh_img(shn, season)
        r3 = old_cell(old)
        rows.append([tile(sh, sbox, 'SUN HAVEN (reference) %s' % shn), tile(img, box, 'OURS %s' % what), tile(r3, box, 'before (%s)' % os.path.basename(old))])
        rows1.append([tile(sh, sbox, 'SH %s' % shn, 1), tile(img, box, 'ours', 1)])
        M[cid] = dict(measures(cid), before=measures(old) if old and not old.endswith('.png') else None)
        b = bust3d.bust(cid); hm = b.where(*[k for k, m in b.C['mats'].items() if m.get('kind') == 'hair' and k not in ('beard', 'stubble')])
        ey = int(b.proj(b.fig['head']['eyes'][1], head=True)[1])
        M[cid]['hair'] = hair_stats(img, ey, hm)
        M[cid]['hair_sun_haven_' + shn] = hair_stats(sh[:, sbox[0]:sbox[2]], int(sbox[3] * .48))
        Image.fromarray(img).save(os.path.join(out, 'cell_%s.png' % cid))
        Image.fromarray(img[box[1]:box[3], box[0]:box[2]]).save(os.path.join(out, 'crop_%s.png' % cid))
    Image.fromarray(bust3d.sheet(rows, gap=6)).save(os.path.join(out, 'sh_ref.png'))
    Image.fromarray(bust3d.sheet(rows1, gap=6)).save(os.path.join(out, 'drill_1x.png'))
    M['targets'] = dict(jag='>= 1.3 (SH median 1.32-1.33)', note='a buzz tight to the skull is smooth by design; Gideon\'s breaks come from the beard tufts')
    with open(os.path.join(out, 'measures.json'), 'w') as f: json.dump(M, f, indent=1)
    print(json.dumps(M, indent=1))


HANDS = [('mae_d2', 'mae', 'Caitlyn: a hand on the hip', ('Vaan', 'Spring', (130, 165, 195, 228)), (78, 162, 143, 225)),
         ('gideon_d2', 'gideon', 'Gideon: a hand on the bicep (arms folded)', ('Wesley', 'Spring', (45, 125, 115, 190)), (55, 112, 125, 177))]


HANDS_PX = [('mae_pxh', 'mae_d2', 'Caitlyn: a hand on the hip', ('Vaan', 'Spring', (130, 165, 195, 228)), (78, 162, 143, 225)),
            ('gideon_pxh', 'gideon_d2', 'Gideon: a hand on the far bicep', ('Wesley', 'Spring', (45, 125, 115, 190)), (55, 112, 125, 177))]


def hands_folder(out, items=None):
    os.makedirs(out, exist_ok=True)
    import kit_clumps   # noqa: F401
    rows, M = [], {}
    for cid, old, what, (shn, season, sbox), box in (items or HANDS):
        img = bust3d.cell(cid); r3 = old_cell(old)
        rows.append([tile(sh_img(shn, season), sbox, 'SUN HAVEN (reference) %s' % shn, 4), tile(img, box, 'OURS %s' % what, 4),
                     tile(r3, box, 'before (%s)' % os.path.basename(old), 4)])
        b = bust3d.bust(cid)
        Image.fromarray(img).save(os.path.join(out, 'cell_%s.png' % cid))
        Image.fromarray(img[box[1]:box[3], box[0]:box[2]]).save(os.path.join(out, 'crop_%s.png' % cid))
        h2 = b.C.get('hands2d') or []
        gr = [g for g in (b.C.get('grids') or []) if 'hand' in g]
        M[cid] = dict(method=('hand-placed pixel grid ' + gr[0]) if gr else '2D hand at the 3D wrist' if h2 else '3D grip (round 3b) + outline-colour finger gaps + the beard plane',
                      fingers_drawn=4, colours=len({tuple(c) for c in img[img[..., 3] > 0][:, :3]}), lines=round(float(bust3d.line_density(img)), 1))
        if h2: M[cid].update(finger_px_wide=round(2 * h2[0]['fw'] * h2[0]['L'], 1), hand_len_px=h2[0]['L'])
    M['reference'] = 'SH hands at bust scale: about 22-28 px wrist to fingertip, fingers 2-4 px wide, a line between each'
    Image.fromarray(bust3d.sheet(rows, gap=6)).save(os.path.join(out, 'sh_ref.png'))
    with open(os.path.join(out, 'measures.json'), 'w') as f: json.dump(M, f, indent=1)
    print(json.dumps(M, indent=1))


def hair_stats(img, rows, hair=None):
    """the two hair measures the critic asked for (hair drill r1), the same rule for ours and the reference crop:
    interior dark-line pixels per hair pixel (lower is better), and the longest highlight run (the shine band: the largest
    8-connected cluster of the hair's top 4 % in value, its longest side in px). rows: the crop's rows (the hair above the eyes);
    hair: our hair mask, else every non-skin opaque pixel"""
    from scipy import ndimage
    im = img[:rows]; a = im[..., 3] > 0
    r_, g_, b_ = [im[..., i].astype(int) for i in range(3)]
    L = bust3d.L_of(im)
    skin = (r_ > g_) & (g_ > b_) & (r_ - b_ > 40) & (L > .5) & (r_ > 170)
    if hair is None:   # the reference: its hair by hue, the median hue of its top rows (hair), within 28 degrees
        import colorsys
        hsv = np.array([colorsys.rgb_to_hsv(*(c / 255.0)) for c in im[..., :3].reshape(-1, 3)]).reshape(im.shape[0], im.shape[1], 3)
        top = a.copy(); top[min(14, rows):] = False
        h0 = np.median(hsv[..., 0][top & (hsv[..., 1] > .12)]) if (top & (hsv[..., 1] > .12)).any() else 0
        dh = np.minimum(np.abs(hsv[..., 0] - h0), 1 - np.abs(hsv[..., 0] - h0))
        hair = a & ((dh < 28 / 360) | (hsv[..., 1] < .12)) & (~skin | (L > .74))   # (warm highlights look like skin to the skin rule)
    H = hair[:rows] & a
    inner = ndimage.binary_erosion(H, iterations=1)
    med = ndimage.median_filter(L, size=3)
    ln = inner & (L < med - .12) & (L < .4)
    hv = L[H]; thr = np.percentile(hv, 96) if len(hv) else 1
    hi = H & (L >= thr)
    lab, n = ndimage.label(hi, structure=np.ones((3, 3)))
    run = 0
    for sl in ndimage.find_objects(lab) if n else []:
        run = max(run, sl[0].stop - sl[0].start, sl[1].stop - sl[1].start)
    hv2 = L[H & (im[..., 3] > 0) & (L > .12)]   # the hair's own steps, the outline colour left out
    vr = (np.percentile(hv2, 98) - np.percentile(hv2, 2)) if len(hv2) else 0
    return dict(line_per_hair_px=round(float(ln.sum()) / max(int(H.sum()), 1), 3), longest_highlight_px=int(run), hair_px=int(H.sum()),
                value_range=round(float(vr), 3))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'preview': preview(sys.argv[2], sys.argv[3], len(sys.argv) > 4 and sys.argv[4] == 'grid')
    elif cmd in ('hair', 'hands'):   # hair|hands <dir> [px [<last round's judge dir>]]
        items = HAIR_PX if cmd == 'hair' else HANDS_PX
        if sys.argv[3:4] == ['px'] and len(sys.argv) > 4:
            items = [(it[0], os.path.join(sys.argv[4], 'cell_%s.png' % it[0])) + tuple(it[2:]) for it in items]
        (hair_folder if cmd == 'hair' else hands_folder)(sys.argv[2], items=items if sys.argv[3:4] == ['px'] else None)
