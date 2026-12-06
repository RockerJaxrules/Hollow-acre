"""w1v2_sheets: the W1 v2 drawings for the owner (judge/world_w1_v2/).

    python3 w1v2_sheets.py [out dir]

world_overview.png      the whole valley painted at 4 px a tile (a tile is a pace; the game draws it at 64 px at 2x)
close_*.png             close-ups at 10-20 px a tile: the farm, the Crossroads, Marrow Hollow, Old Marrow and the falls,
                        the Drowned Village with Wickham
mapscreen.png           the new map screen: the same valley drawn as an illustrated map in a timber frame, with district
                        banners, place tags, a compass, a legend, the fog's edge, Grandpa's notes and the player's mark
today_vs_new.png        today's valley (the game's own map paper) beside the new one, each to its own scale
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w1v2_render as R
import w1v2_world as Wd
from w1_plan import text, text_w

HERE = os.path.dirname(os.path.abspath(__file__))
CLOSE = [('farm', 16, (44, 52, 134, 112), "Hollow Acre: Grandpa's cabin on its terrace under the falls"),
         ('crossroads', 20, (124, 88, 172, 122), 'The Crossroads: Route 9, Mill Road, Marrow Halt and the covered bridge'),
         ('town', 12, (146, 56, 224, 142), 'Marrow Hollow: Main Street, the green, Church Hill and the graveyard'),
         ('oldmarrow', 10, (76, 0, 180, 70), 'Old Marrow and the falls: the burnt plateau, the spring, the stair down'),
         ('drowned', 10, (178, 134, 288, 224), 'Wickham Crossing and the Drowned Village: the ferry, the steeple, the dam')]


class Labels:
    """keeps every banner and tag clear of the others: each tries a few nearby spots and is dropped only if none is free"""
    def __init__(self):
        self.rects = []

    def free(self, r):
        return all(r[2] < q[0] or r[0] > q[2] or r[3] < q[1] or r[1] > q[3] for q in self.rects)

    def take(self, w, h, x, y, tries=((0, 0), (0, 14), (0, -14), (0, 26), (16, 14), (-16, 14), (0, -26), (24, 0), (-24, 0))):
        for dx, dy in tries:
            r = (x + dx, y + dy, x + dx + w, y + dy + h)
            if self.free(r):
                self.rects.append(r)
                return x + dx, y + dy
        return None


def banner(im, s, x, y, k=2):
    d = ImageDraw.Draw(im)
    w = text_w(s, k, True) + 16
    d.polygon([(x - 6, y - 4), (x + w + 6, y - 4), (x + w, y + 4 + 4 * k), (x + w + 6, y + 12 + 4 * k), (x - 6, y + 12 + 4 * k),
               (x, y + 4 + 4 * k)], fill=(122, 40, 32), outline=(40, 16, 12))
    text(im, s, x + 8, y + 1, (250, 236, 200), k=k, bold=True, shadow=(60, 18, 14))


def tag(im, s, x, y):
    d = ImageDraw.Draw(im)
    w = text_w(s, 1)
    d.rectangle((x - 3, y - 2, x + w + 2, y + 10), fill=(246, 232, 196), outline=(90, 62, 40))
    text(im, s, x, y, (50, 32, 20), k=1, shadow=None)


def note(im, s, x, y):
    """one of Grandpa's notes pinned to the map: a scrap of paper, his hand in brown-red ink, a pin"""
    d = ImageDraw.Draw(im)
    w = text_w(s, 1) + 14
    d.polygon([(x, y + 2), (x + w, y), (x + w + 2, y + 18), (x + 2, y + 20)], fill=(232, 214, 170), outline=(110, 80, 50))
    text(im, s, x + 7, y + 6, (120, 34, 26), k=1, shadow=None)
    d.ellipse((x + w // 2 - 3, y - 3, x + w // 2 + 3, y + 3), fill=(170, 40, 30), outline=(50, 14, 10))


def lock(im, x, y):
    d = ImageDraw.Draw(im)
    d.arc((x - 5, y - 11, x + 5, y - 1), 180, 360, fill=(40, 30, 22), width=2)
    d.rectangle((x - 7, y - 5, x + 7, y + 6), fill=(196, 160, 72), outline=(40, 30, 22))
    d.rectangle((x - 1, y - 2, x + 1, y + 3), fill=(40, 30, 22))


def caption(im, s):
    out = Image.new('RGB', (im.width, im.height + 26), (18, 14, 12))
    out.paste(im.convert('RGB'), (0, 26))
    text(out, s, 8, 8, (240, 226, 196), k=1, shadow=None)
    return out


GATES = [(36, 150, 'the boardwalk: after the Fen key'), (124, 26, ''), (278, 54, ''), (238, 208, ''), (170, 247, '')]


def mapscreen(world_im):
    """the illustrated map: the valley a touch warmer and flatter (a drawn map, not a photograph), in a timber frame"""
    a = np.asarray(world_im.convert('RGB')).astype(np.float32)
    g = a.mean(-1, keepdims=True)
    a = a * .82 + g * .18
    a = a * np.array([1.04, 1.0, .9]) + np.array([10, 6, -4])
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    S = 4
    d = ImageDraw.Draw(im)
    # the fog: the far south-west not yet walked, hatched paper past a torn, inked edge (by noise, not a ruler)
    t = np.linspace(0, 1, 90)
    ex = 20 + t * 430 + 26 * np.sin(t * 17) + 12 * np.sin(t * 41 + 1)
    ey = 590 + t * 450 + 22 * np.sin(t * 23 + 2) + 9 * np.sin(t * 57)
    pts = [(0, 590)] + [(int(x), int(y)) for x, y in zip(ex, ey)] + [(0, 1040)]
    fog = Image.new('RGBA', im.size, (222, 202, 162, 255))
    fd = ImageDraw.Draw(fog)
    for k_ in range(-1100, 1200, 9):
        fd.line((k_, 0, k_ + 1100, 1100), fill=(200, 176, 134, 255))
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).polygon(pts, fill=255)
    im.paste(fog, (0, 0), mask)
    d = ImageDraw.Draw(im)
    d.line(pts[1:-1], fill=(90, 62, 40), width=2)
    L_ = Labels()
    for (nm, x, y) in Wd.NAMES:
        k = 1 if len(nm) > 14 else 2
        w = text_w(nm, k, True) + 28
        if nm == 'THE FEN':
            text(im, nm, int(x * S), int(y * S), (160, 136, 100), k=2, bold=True, shadow=None)
            L_.rects.append((x * S, y * S, x * S + w, y * S + 22))
            continue
        p = L_.take(w, 12 + 4 * k + 8, int(x * S) - 8, int(y * S) - 6)
        if p:
            banner(im, nm, p[0] + 8, p[1] + 6, k)
    # the player's mark, kept clear of the labels
    px_, py_ = 88 * S, 82 * S
    L_.rects.append((px_ - 9, py_ - 11, px_ + 9, py_ + 8))
    for (k, bx, by, bw, bd, roof, lab) in Wd.B:
        if lab:
            w = text_w(lab, 1) + 6
            p = L_.take(w, 13, int(bx * S) - w // 2, int(by * S) + 3)
            if p:
                tag(im, lab, p[0] + 3, p[1] + 2)
    d = ImageDraw.Draw(im)
    d.polygon([(px_, py_ - 9), (px_ + 7, py_ + 6), (px_, py_ + 2), (px_ - 7, py_ + 6)], fill=(250, 240, 200), outline=(26, 16, 12))
    # padlocks where the way opens later
    for (gx, gy, _) in GATES:
        lock(im, int(gx * S), int(gy * S))
    # Grandpa's notes and his red X on the maze
    note(im, "don't go in the corn after dark", 700, 772)
    note(im, "she's in the water", 1000, 806)
    d.line((498, 742, 512, 756), fill=(150, 26, 20), width=3)
    d.line((498, 756, 512, 742), fill=(150, 26, 20), width=3)
    # the compass and the legend (the legend on the unwalked paper, where a cartographer would put it)
    cx_, cy_ = 1100, 70
    d.ellipse((cx_ - 22, cy_ - 22, cx_ + 22, cy_ + 22), fill=(236, 218, 176), outline=(70, 48, 30), width=2)
    d.polygon([(cx_, cy_ - 19), (cx_ + 6, cy_), (cx_, cy_ + 19), (cx_ - 6, cy_)], fill=(122, 40, 32), outline=(40, 16, 12))
    text(im, 'N', cx_ - 3, cy_ - 36, (60, 30, 20), k=1, shadow=None)
    Lg = Image.new('RGBA', (236, 168), (236, 220, 184, 255))
    dl = ImageDraw.Draw(Lg)
    dl.rectangle((0, 0, 235, 167), outline=(90, 62, 40), width=2)
    rows = [((146, 114, 74), 'roads'), ((126, 102, 68), 'paths'), ((120, 110, 98), 'stairs and switchbacks'), ((40, 40, 46), 'the railway'),
            ((112, 82, 54), 'boardwalk'), ((30, 64, 78), 'water'), ((108, 100, 94), 'cliffs: the way up is a stair or ramp')]
    for i, (c, s_) in enumerate(rows):
        dl.rectangle((10, 10 + i * 19, 34, 18 + i * 19), fill=c, outline=(40, 26, 16))
        text(Lg, s_, 42, 9 + i * 19, (50, 32, 20), k=1, shadow=None)
    lock(Lg, 22, 150)
    text(Lg, 'opens later in the story', 42, 143, (50, 32, 20), k=1, shadow=None)
    im.alpha_composite(Lg, (14, im.height - 182))
    # the timber frame with iron corners
    fr = Image.new('RGBA', (im.width + 40, im.height + 40), (52, 34, 22, 255))
    fd = ImageDraw.Draw(fr)
    for k_ in range(0, im.width + 40, 26):
        fd.line((k_, 3, k_, 16), fill=(40, 26, 16))
        fd.line((k_, im.height + 24, k_, im.height + 37), fill=(40, 26, 16))
    fd.rectangle((0, 0, im.width + 39, im.height + 39), outline=(20, 12, 8), width=2)
    for (x, y) in [(0, 0), (im.width + 16, 0), (0, im.height + 16), (im.width + 16, im.height + 16)]:
        fd.rectangle((x, y, x + 23, y + 23), fill=(60, 60, 66), outline=(16, 16, 20), width=2)
        fd.rectangle((x + 9, y + 9, x + 14, y + 14), fill=(120, 120, 126))
    fr.paste(im, (20, 20))
    return fr


def main(out):
    os.makedirs(out, exist_ok=True)
    world, w = R.render(4)
    caption(world, 'THE VALLEY, REDESIGNED (W1 v2): 288 x 256 paces at 4 px a pace. North is up.').save(os.path.join(out, 'world_overview.png'))
    for (nm, sc, box, cap) in CLOSE:
        im, _ = R.render(sc, box)
        caption(im, f'{cap} ({sc} px a pace)').save(os.path.join(out, f'close_{nm}.png'))
    mapscreen(world).convert('RGB').save(os.path.join(out, 'mapscreen.png'))
    today = os.path.join(HERE, '..', 'judge', 'world_w1', 'today_map_paper.png')
    if os.path.exists(today):
        t = Image.open(today).convert('RGB')
        t = t.resize((t.width * 2 // 3, t.height * 2 // 3), Image.NEAREST)
        nw = world.convert('RGB')
        s = Image.new('RGB', (t.width + nw.width + 30, max(t.height, nw.height) + 30), (18, 14, 12))
        s.paste(t, (0, 30))
        s.paste(nw, (t.width + 30, 30))
        text(s, "TODAY: 528 x 610 paces, the game's own map (shown at 2/3)", 8, 10, (240, 226, 196), k=1, shadow=None)
        text(s, 'NEW: 288 x 256 paces, every place kept, the ground made again', t.width + 38, 10, (240, 226, 196), k=1, shadow=None)
        s.save(os.path.join(out, 'today_vs_new.png'))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'judge', 'world_w1_v2'))
