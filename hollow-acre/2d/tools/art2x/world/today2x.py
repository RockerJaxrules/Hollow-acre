"""today2x: the W0 vignette's layout drawn with TODAY's art, for the side by side.

Everything is the game's own current art, doubled pixel for pixel (as the 2x view draws 1x art): the ground textures
(tex_grass, tex_dirt, tex_water, tex_forest, sampled in world space as engine.js does) with the engine's edge colours, the
tilled squares exactly as the game paints them (soilTile, captured from the running game by today_cap.js), today's
sprites at their anchors (cabin_s0 and its lit-window cabin_s0_n, oak_russet, oak_green, pine_0/1, bush_red, rock_1,
ore_copper, fence_h, the turnip and pumpkin stages, the 'decor' tufts) and today's player (farmer, idle S). Same layout,
same light rules as the new version.
"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import w0
from wk import hash2

OBJ = os.path.join(w0.REPO2D, 'spr', 'lpc', 'obj')
SOIL_DIR = os.environ.get('W0_TODAY_SOIL', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'today_soil'))
_j = None


def spr(name):
    global _j
    if _j is None:
        import json
        _j = json.load(open(os.path.join(w0.REPO2D, 'spr', 'lpc', 'objects.json')))
    m = _j[name]
    im = Image.open(os.path.join(w0.REPO2D, m['src'])).convert('RGBA').crop((0, 0, m['fw'], m['fh']))
    return im.resize((im.width * 2, im.height * 2), Image.NEAREST), m['ax'] * 2, m['ay'] * 2


def tex(name):
    im = Image.open(os.path.join(OBJ, 'tex_' + name + '.png')).convert('RGB')
    return np.asarray(im.resize((384, 384), Image.NEAREST))


def ground(g):
    H, W = g.L.shape
    T = {'grass': tex('grass'), 'forest': tex('forest'), 'dirt': tex('dirt'), 'path': tex('dirt'), 'water': tex('water')}
    img = np.zeros((H, W, 3), np.uint8)
    ty, tx = g.ys % 384, g.xs % 384
    for code, name in [(0, 'grass'), (1, 'forest'), (2, 'dirt'), (3, 'path'), (4, 'water')]:
        m = g.L == code
        img[m] = T[name][ty[m], tx[m]]
    # the engine's edge colours (groundPixels: GPAL.dirt, GPAL.wet), at 2x
    grass = (g.L == 0)
    low = (g.L == 2) | (g.L == 3)
    near = nd.binary_dilation(grass, iterations=4) & low
    img[near] = (98, 64, 42)
    water = g.L == 4
    land = ~water
    d = nd.distance_transform_edt(water)
    img[water & (d <= 3)] = (146, 106, 64)
    img[water & (d > 3) & (d <= 6)] = (98, 64, 42)
    wet = water & (d > 6) & (d <= 10)
    img[wet & ((g.xs + g.ys) % 10 == 0)] = (148, 196, 216)
    img[wet & ~((g.xs + g.ys) % 10 == 0)] = (60, 130, 162)
    # the tilled squares, as the game paints them
    for (i, j) in w0.TILLED:
        p = os.path.join(SOIL_DIR, f'{i}_{j}.png')
        if not os.path.exists(p):
            continue
        t = Image.open(p).convert('RGBA').resize((64, 64), Image.NEAREST)
        a = np.asarray(t)
        m = a[..., 3] > 0
        img[j * 64:(j + 1) * 64, i * 64:(i + 1) * 64][m] = a[..., :3][m]
    return img


def build_today(g, night=False):
    sc = w0.Scene()
    for (kind, x, y, seed, dm, hole) in w0.trees():
        name = {'pine': ['pine_0', 'pine_1'][seed % 2], 'olive': 'oak_green', 'russet': 'oak_russet'}[kind]
        im, ax, ay = spr(name)
        sc.add_img(im, x, y, ax, ay, 'woods')
    im, ax, ay = spr('cabin_s0')
    sc.add_img(im, w0.HOUSE[0], w0.HOUSE[1], ax, ay, 'farmhouse')
    if night:
        im, ax, ay = spr('cabin_s0_n')
        sc.add_img(im, w0.HOUSE[0], w0.HOUSE[1], ax, ay, 'farmhouse_n', sort=w0.HOUSE[1] + .01)
        x0 = w0.HOUSE[0] - ax
        y0 = w0.HOUSE[1] - ay
        for (wx, wy) in [(98, 230), (283, 230)]:
            sc.glows.append(('window', x0 + wx, y0 + wy, 56, 64))
    im, ax, ay = spr('oak_russet')
    sc.add_img(im, *w0.OAK, ax, ay, 'oak')
    for (x, y) in w0.BUSH:
        im, ax, ay = spr('bush_red')
        sc.add_img(im, x, y, ax, ay, 'bush')
    for (x, y) in w0.ROCK:
        im, ax, ay = spr('rock_1')
        sc.add_img(im, x, y, ax, ay, 'rock')
    for (x, y) in w0.ORE:
        im, ax, ay = spr('ore_copper')
        sc.add_img(im, x, y, ax, ay, 'ore')
    for fx in w0.FENCE_X:
        im, ax, ay = spr('fence_h')
        sc.add_img(im, fx, w0.FENCE_Y + 44, ax, ay, 'fence')
    for (i, j), (kind, stg) in w0.CROPS.items():
        im, ax, ay = spr(f'{kind}_{stg}')
        sc.add_img(im, i * 64 + 32, j * 64 + 46, ax, ay, 'crop')
    pl = Image.open(os.path.join(w0.REPO2D, 'spr', 'lpc', 'farmer.png')).convert('RGBA').crop((0, 10 * 64, 48, 11 * 64))
    pp = w0.PLAYER_NIGHT if night else w0.PLAYER
    sc.player = pp
    sc.add_img(pl.resize((96, 128), Image.NEAREST), pp[0], pp[1], 48, 120, 'player')
    sc.shadows.append((pp[0] - 18, pp[1] - 4, Image.fromarray(w0.soft_ellipse(36, 9, 18, 4.5, 15, 3.6, a=.5), 'RGBA')))
    # today's tufts ('decor' strip, 16 px cells) where the new version has tufts, and its leaf litter under the oak
    dec = Image.open(os.path.join(OBJ, 'decor.png')).convert('RGBA')
    cells = [dec.crop((k * 16, 0, k * 16 + 16, 16)).resize((32, 32), Image.NEAREST) for k in range(8)]
    for (x, y) in w0.poisson(w0.SW, w0.SH, 36, seed=5):
        xi, yi = int(x), int(y)
        if g.L[yi, xi] == 0 and yi > 240 and hash2(xi, yi, 3) < .5:
            sc.decal(cells[int(hash2(xi, yi, 4) * 8)], x - 16, y - 16)
    im, ax, ay = spr('leaves_0')
    sc.decal(im, w0.OAK[0] - ax + 20, w0.OAK[1] - ay + 12)
    return sc


def variant(sc_unused, g, mode):
    sc = build_today(g, night=(mode == 'night'))
    img = ground(g)
    base = w0.unlit(sc, img)
    return w0.light(sc, base, mode)
