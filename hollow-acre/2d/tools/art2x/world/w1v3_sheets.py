"""w1v3_sheets: the W1 v3 drawings that are not postcards (judge/world_w1v3/).

    python3 w1v3_sheets.py [out dir]

world_overview.png   the whole valley (600 x 640 paces), painted as an illustrated world at 2.5 px a pace
mapscreen.png        the new map screen as the story has it: Everett's hand-drawn map. The same valley warmed onto paper, with
                     district banners, place tags kept clear of each other, padlocks where the story's obstacles stand,
                     his doodles over the places you have not been yet, and the tall thin man he drew on the hill
sightlines.png       the story's sightlines and gates over the overview: one screen's frame (20 x 11 paces) drawn round
                     each pair that must see each other
today_vs_new.png     today's valley and the new one at the same paces per pixel
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w1v3_render as V
import w1v3_world as W3
from w1_plan import text, text_w
from w1v2_sheets import Labels, banner, tag, caption, lock

HERE = os.path.dirname(os.path.abspath(__file__))
S = 2.5
GATES = [  # (x, y, what is in the way) from STORY_V2 §11
    (496, 345, 'the bridge is out'), (540, 314, 'a chained gate'), (474, 428, "Nan won't row"), (398, 140, 'rockfall'),
    (572, 270, 'the Company gate'), (362, 240, 'Harvest Night'), (30, 324, 'the road turns back')]


def vnoise_(w, h):
    from wk import vnoise
    return vnoise(w, h, 140, 5, wrap=False)


def pencil(d, pts, col=(60, 44, 34), w=2):
    d.line(pts, fill=col, width=w, joint='curve')


def mapscreen(world):
    a = np.asarray(world.convert('RGB')).astype(np.float32)
    g = a.mean(-1, keepdims=True)
    a = a * .74 + g * .26
    a = a * np.array([1.06, 1.0, .86]) + np.array([22, 14, 0])
    # all of it hand-drawn: the colours flattened to a few washes, every edge inked in his brown pen, the paper's grain
    flat = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).quantize(colors=40, method=Image.Quantize.MEDIANCUT).convert('RGB')
    from PIL import ImageFilter
    flat = flat.filter(ImageFilter.ModeFilter(3))
    fa = np.asarray(flat).astype(np.float32)
    lum = fa.mean(-1)
    ed = (np.abs(np.diff(lum, axis=0, prepend=lum[:1])) + np.abs(np.diff(lum, axis=1, prepend=lum[:, :1]))) > 26
    fa[ed] = fa[ed] * .45 + np.array([60, 44, 34]) * .55
    paper = (np.random.RandomState(3).rand(*a.shape[:2]) - .5)[..., None] * 12 + (vnoise_(a.shape[1], a.shape[0]) - .5)[..., None] * 18
    im = Image.fromarray(np.clip(fa + paper, 0, 255).astype(np.uint8)).convert('RGBA')
    d = ImageDraw.Draw(im)
    Wp, Hp = im.size
    # Everett's doodles over the places you haven't been: hatching and a pencil edge, a few drawings on top
    fog = Image.new('L', im.size, 0)
    fd = ImageDraw.Draw(fog)
    t = np.linspace(0, 2 * math.pi, 120)
    for (cx, cy, rx, ry) in [(470, 500, 120, 150), (300, 60, 130, 70), (520, 120, 80, 70), (170, 520, 100, 70)]:
        pts = [(S * (cx + math.cos(a_) * rx * (1 + .08 * math.sin(a_ * 5))), S * (cy + math.sin(a_) * ry * (1 + .06 * math.sin(a_ * 7)))) for a_ in t]
        fd.polygon(pts, fill=255)
    hat = Image.new('RGBA', im.size, (226, 208, 170, 255))
    hd = ImageDraw.Draw(hat)
    for k in range(-Hp, Wp, 10):
        hd.line((k, 0, k + Hp, Hp), fill=(196, 172, 132, 255), width=1)
    im.paste(hat, (0, 0), fog.point(lambda v: int(v * .82)))     # the shapes still show faintly under his hatching
    edge = np.asarray(fog) > 0
    from scipy import ndimage as nd
    e = edge & ~nd.binary_erosion(edge, iterations=2)
    arr = np.asarray(im).copy()
    arr[e, :3] = (90, 66, 46)
    im = Image.fromarray(arr, 'RGBA')
    d = ImageDraw.Draw(im)
    # his drawings in the fog: a fish under the lake, a question mark on the plateau, a spiral in the rot, a train on the ring
    pencil(d, [(S * 450, S * 520), (S * 470, S * 510), (S * 490, S * 520), (S * 470, S * 530), (S * 450, S * 520), (S * 440, S * 512), (S * 440, S * 528), (S * 450, S * 520)])
    text(im, '?', int(S * 292), int(S * 52), (70, 50, 36), k=4, bold=True, shadow=None)
    sp = [(S * (170 + math.cos(a_) * a_ * 2.2), S * (520 + math.sin(a_) * a_ * 1.6)) for a_ in np.linspace(0, 14, 80)]
    pencil(d, sp)
    # the tall thin man he drew on the hill behind the farm
    px, py = S * 291, S * 300
    Q = 1.7
    for seg in [[(0, -40), (0, -4)], [(0, -4), (-6, 10)], [(0, -4), (6, 10)], [(-14, -32), (0, -36), (14, -32)], [(-14, -32), (-16, -18)],
                [(14, -32), (16, -18)]]:
        pencil(d, [(px + u * Q, py + v * Q) for (u, v) in seg], col=(40, 28, 22), w=3)
    d.ellipse((px - 6 * Q, py - 54 * Q, px + 6 * Q, py - 40 * Q), outline=(40, 28, 22), width=3)
    L_ = Labels()
    L_.rects.append((px - 30 * Q, py - 56 * Q, px + 30 * Q, py + 12 * Q))
    for (nm, x, y) in W3.NAMES:
        k = 1 if len(nm) > 13 else 2
        w = text_w(nm, k, True) + 28
        p = L_.take(w, 12 + 4 * k + 8, int(x * S) - 8, int(y * S) - 6)
        if p:
            banner(im, nm, p[0] + 8, p[1] + 6, k)
    for (gx, gy, why) in GATES:
        L_.rects.append((int(gx * S) - 9, int(gy * S) - 19, int(gx * S) + 9, int(gy * S) + 2))
    for (k_, bx, by, bw, bd, roof, lab) in W3.B:
        if lab:
            w = text_w(lab, 1) + 6
            p = L_.take(w, 13, min(Wp - w - 4, max(4, int(bx * S) - w // 2)), int(by * S) + 3)
            if p:
                tag(im, lab, p[0] + 3, p[1] + 2)
    for (gx, gy, why) in GATES:
        lock(im, int(gx * S), int(gy * S) - 6)
    # the compass, his signature, and the frame
    d = ImageDraw.Draw(im)
    cx_, cy_ = Wp - 70, 70
    d.ellipse((cx_ - 24, cy_ - 24, cx_ + 24, cy_ + 24), fill=(236, 218, 176), outline=(70, 48, 30), width=2)
    d.polygon([(cx_, cy_ - 20), (cx_ + 6, cy_), (cx_, cy_ + 20), (cx_ - 6, cy_)], fill=(122, 40, 32), outline=(40, 16, 12))
    text(im, 'N', cx_ - 3, cy_ - 38, (60, 30, 20), k=1, shadow=None)
    text(im, "MY MAP. it's better than the real one. -E.", 24, Hp - 30, (70, 50, 36), k=1, shadow=None)
    fr = Image.new('RGBA', (Wp + 40, Hp + 40), (52, 34, 22, 255))
    fdw = ImageDraw.Draw(fr)
    fdw.rectangle((0, 0, Wp + 39, Hp + 39), outline=(20, 12, 8), width=2)
    for (x, y) in [(0, 0), (Wp + 16, 0), (0, Hp + 16), (Wp + 16, Hp + 16)]:
        fdw.rectangle((x, y, x + 23, y + 23), fill=(60, 60, 66), outline=(16, 16, 20), width=2)
    fr.paste(im, (20, 20))
    return fr


def sightlines(world):
    im = world.convert('RGBA').copy()
    d = ImageDraw.Draw(im)
    for (nm, a, b, kind) in W3.SIGHTLINES:
        ok = abs(a[0] - b[0]) <= W3.SCREEN[0] and abs(a[1] - b[1]) <= W3.SCREEN[1]
        col = (120, 230, 120) if ok else (240, 120, 90)
        d.line((a[0] * S, a[1] * S, b[0] * S, b[1] * S), fill=col, width=2)
        if ok:
            cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            d.rectangle(((cx - 10) * S, (cy - 5.6) * S, (cx + 10) * S, (cy + 5.6) * S), outline=(255, 255, 255), width=1)
        text(im, nm.split(' ')[0], int(a[0] * S) + 4, int(a[1] * S) - 12, col, k=1, shadow=(0, 0, 0))
    for (gx, gy, why) in GATES:
        lock(im, int(gx * S), int(gy * S))
        text(im, why, int(gx * S) + 10, int(gy * S) - 4, (255, 240, 200), k=1, shadow=(0, 0, 0))
    return im


def main(out):
    os.makedirs(out, exist_ok=True)
    world, w = V.render3(S)
    caption(world, 'THE VALLEY (W1 v3): 600 x 640 paces, painted at 2.5 px a pace. North is up. The No. 9 rings the rim.').save(os.path.join(out, 'world_overview.png'))
    mapscreen(world).convert('RGB').save(os.path.join(out, 'mapscreen.png'))
    caption(sightlines(world), "The story's sightlines (green: on one screen, framed; red: too far for a top-down camera) and its gates (padlocks)").save(os.path.join(out, 'sightlines.png'))
    today = os.path.join(HERE, '..', 'judge', 'world_w1', 'today_map_paper.png')
    if os.path.exists(today):
        t = Image.open(today).convert('RGB')
        k = (528 * S) / t.width
        t = t.resize((int(t.width * k), int(t.height * k)), Image.LANCZOS)
        nw = world.convert('RGB')
        s = Image.new('RGB', (t.width + nw.width + 30, max(t.height, nw.height) + 30), (18, 14, 12))
        s.paste(t, (0, 30))
        s.paste(nw, (t.width + 30, 30))
        text(s, 'TODAY: 528 x 610 paces', 8, 10, (240, 226, 196), k=1, shadow=None)
        text(s, 'NEW: 600 x 640 paces, the same scale', t.width + 38, 10, (240, 226, 196), k=1, shadow=None)
        s.save(os.path.join(out, 'today_vs_new.png'))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'judge', 'world_w1v3'))
