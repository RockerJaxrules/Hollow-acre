"""The held tools at the 2x standard (phase 1a-TOOLS), sized to the adult body (90 art px = 1.75 m, so 1 art px ~ 1.9 cm):
axe and pickaxe ~85 cm (44 px), hoe ~128 cm (66 px), the watering can's body ~30 cm (16 px); the rod (~2.2 m, 112 px) is
drawn by the game pixel by pixel (toolfx.js). Each tool is a character grid in toolfx.js's own palette keys, so every upgrade
grade (rust, iron, copper, steel, gold, glass, tin) recolours it exactly as today:
  K outline   D M L wood (dark, mid, light)   s b m l e metal (deep .. edge glint)   g h i the can's grey rose
The inventory icons (64x64) are rendered from the same grids, so the icon and the tool in the hands always match.

  python3 tools2x.py            -> game/tool_art2x.js (TOOL_ART2 for toolfx.js), spr/hd/icon32_<tool>.png, sample sheets
"""
import os, json, math
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
TWO_D = os.path.normpath(os.path.join(HERE, '..', '..'))
PAL = {'K': (26, 16, 12), 'D': (84, 52, 28), 'M': (124, 82, 46), 'L': (176, 126, 76), 's': (60, 64, 76), 'b': (92, 98, 112),
       'm': (150, 156, 170), 'l': (204, 210, 222), 'e': (244, 248, 252), 'g': (70, 73, 83), 'h': (134, 138, 147), 'i': (215, 216, 218),
       'Y': (122, 84, 30), 'y': (192, 146, 58), 'j': (240, 206, 120)}   # brass (the weapons' guards and ferrules)
METALS = {'iron': {}, 'copper': {'s': (88, 42, 24), 'b': (138, 68, 34), 'm': (194, 104, 52), 'l': (230, 148, 84), 'e': (252, 204, 150)},
          'steel': {'s': (32, 38, 54), 'b': (54, 66, 88), 'm': (90, 106, 134), 'l': (146, 164, 192), 'e': (238, 246, 255)}}
WEAPON_GRADE = {'club': 'iron', 'sickle': 'copper', 'machete': 'iron', 'blade': 'steel'}   # the metal each is made of (benches.js)
TIN = {'s': (30, 54, 40), 'b': (52, 86, 64), 'm': (84, 120, 92), 'l': (128, 162, 132), 'e': (214, 230, 216)}   # tin: a metal under its green (toolfx METAL2.tin)

class G:
    """a character grid drawn with shapes, then outlined"""
    SC = 1.0   # design units per pixel: icons draw the same design larger
    def __init__(s, w, h):
        sc = G.SC; s.w, s.h = int(math.ceil(w * sc)), int(math.ceil(h * sc)); s.c = np.full((s.h, s.w), '.', dtype='<U1')
        s.Y, s.X = np.mgrid[0:s.h, 0:s.w].astype(float); s.X = (s.X + 0.5) / sc; s.Y = (s.Y + 0.5) / sc
    def poly(s, pts):
        pts = np.array(pts, float); m = np.zeros((s.h, s.w), bool); n = len(pts)
        for i in range(n):
            x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % n]
            if y1 == y2: continue
            c = (s.Y >= min(y1, y2)) & (s.Y < max(y1, y2)); xi = x1 + (s.Y - y1) * (x2 - x1) / (y2 - y1); m ^= c & (s.X < xi)
        return m
    def ell(s, cx, cy, rx, ry): return ((s.X - cx) / rx) ** 2 + ((s.Y - cy) / ry) ** 2 <= 1
    def rect(s, x0, y0, x1, y1): return (s.X >= x0) & (s.X < x1) & (s.Y >= y0) & (s.Y < y1)
    def put(s, m, ch): s.c[m] = ch
    def outline(s, keep_inner=()):
        f = s.c != '.'; pad = np.pad(f, 1)
        edge = f & ~(pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:])
        s.c[edge] = 'K'
    def rows(s): return [''.join(r) for r in s.c]

def haft(g, x0, y0, y1, wrap=10, wd=8):
    """a wooden haft (8 px for the axe and pick, 6 for the hoe; outline included): lit on the left, grain placed by hand, a wrap"""
    w = g.rect(x0, y0, x0 + wd, y1)
    g.put(w, 'M'); g.put(w & (g.X < x0 + (3 if wd > 6 else 2)), 'L'); g.put(w & (g.X >= x0 + wd - 3), 'D')
    for y in range(int(y0) + 3, int(y1) - wrap, 1):   # the grain: uneven streaks, a step darker
        if (y * 7) % 23 in (0, 1, 2): g.put(w & (g.Y >= y) & (g.Y < y + 1) & (g.X >= x0 + 2) & (g.X < x0 + 3), 'M')
        if (y * 5) % 19 in (3, 4): g.put(w & (g.Y >= y) & (g.Y < y + 1) & (g.X >= x0 + 4) & (g.X < x0 + 5), 'D')
    gr = w & (g.Y >= y1 - wrap)   # the leather grip wrap: bands 2 rows apart
    g.put(gr, 'D'); g.put(gr & (g.X < x0 + 3), 'M')
    for y in range(int(y1) - wrap, int(y1), 3): g.put(gr & (g.Y >= y) & (g.Y < y + 1), 'K')
    return w

def axe():
    g = G(24, 46); haft(g, 3, 2, 46)
    eye = g.rect(2, 3, 13, 13); g.put(eye, 'b'); g.put(eye & (g.X < 5), 'm'); g.put(eye & (g.Y >= 11), 's')
    g.put(g.rect(2, 3, 13, 4), 'l')
    poll = g.rect(0, 5, 3, 11); g.put(poll, 'b'); g.put(poll & (g.Y < 7), 'l')
    bl = g.poly([(12, 4.4), (15, 3.8), (18, 2.2), (21, 0.8), (23.6, 1.2), (23.6, 15.2), (21, 15.8), (18, 14.4), (15, 12.6), (12, 12.0)])
    g.put(bl, 'm'); g.put(bl & (g.Y > 10.5), 'b'); g.put(bl & (g.Y > 13.2), 's')
    g.put(bl & (g.X >= 19.4) & (g.X < 21.4), 'l'); g.put(bl & (g.X >= 21.4), 'e')            # the bevel and the bit
    g.put(bl & (g.Y < 4.6) & (g.X < 19.4), 'l')                                                # the lit top of the cheek
    g.put(g.ell(15.6, 6.4, 1.3, 1.0) & bl, 'e')                                                    # a glint
    g.outline(); return dict(px=6.5, py=40.0, art=g.rows())

def axe_f():
    g = G(12, 46); haft(g, 2, 13, 46)
    col = g.rect(1, 9, 11, 15); g.put(col, 'b'); g.put(col & (g.X < 4), 'm'); g.put(col & (g.Y >= 13), 's')
    bl = g.poly([(4, 10), (3.6, 4), (4.6, 1.0), (6.4, 0.2), (8.0, 1.2), (8.4, 4), (8.0, 10)])   # the blade edge-on: a thin wedge
    g.put(bl, 'm'); g.put(bl & (g.X < 5.4), 'l'); g.put(bl & (g.X < 4.6) & (g.Y < 7), 'e'); g.put(bl & (g.X >= 7.2), 'b')
    g.outline(); return dict(px=6.0, py=40.0, art=g.rows())

def pick():
    g = G(38, 46); haft(g, 15, 6, 46)
    cx = 19.0; top = lambda x: 2.0 + 9.0 * ((x - cx) / 18.5) ** 2
    th = lambda x: 1.2 + 5.4 * max(0.0, 1 - ((x - cx) / 18.8) ** 2) ** 0.85
    up = [(x, top(x)) for x in np.linspace(0.6, 37.4, 38)]; lo = [(x, top(x) + th(x)) for x in np.linspace(37.4, 0.6, 38)]
    hd = g.poly(up + lo)
    t = np.vectorize(top)(g.X); tk = np.vectorize(th)(g.X); rel = (g.Y - t) / np.maximum(0.5, tk)
    g.put(hd, 'm'); g.put(hd & (rel < 0.34), 'l'); g.put(hd & (rel > 0.70), 'b')
    g.put(hd & (g.X > cx + 4) & (rel > 0.45), 'b'); g.put(hd & (g.X > cx + 10) & (rel > 0.62), 's')
    g.put(hd & (g.X < 4.2) & (rel < 0.8), 'e')                                                  # the lit point
    g.put(hd & (np.abs(g.X - 12.0) < 1.6) & (rel < 0.3), 'e')                                    # a glint on the arc
    eye = g.rect(14, 4, 24, 11); g.put(eye & ~hd, 'b'); g.put(eye & (g.Y >= 9), 's')
    g.outline(); return dict(px=19.0, py=40.0, art=g.rows())

def pick_f():
    g = G(12, 46); haft(g, 2, 13, 46)
    col = g.rect(1, 10, 11, 15); g.put(col, 'b'); g.put(col & (g.X < 4), 'm'); g.put(col & (g.Y >= 13), 's')
    sp = g.poly([(3.8, 11), (4.2, 5), (5.4, 1.2), (6.2, 0.2), (7.0, 1.2), (8.0, 5), (8.2, 11)])   # end-on: a thin spike, point first
    g.put(sp, 'm'); g.put(sp & (g.X < 5.6), 'l'); g.put(sp & (g.Y < 3.2), 'e'); g.put(sp & (g.X >= 7.0), 'b')
    g.outline(); return dict(px=6.0, py=40.0, art=g.rows())

def hoe():
    g = G(24, 66); haft(g, 3, 7, 66, wrap=12, wd=6)
    nk = g.poly([(3.6, 7.6), (4.4, 3.6), (7.6, 1.6), (11.6, 1.6), (14.4, 3.4), (15.2, 6.6), (13.2, 7.4), (12.2, 4.8), (10.6, 3.8), (8.0, 4.0), (6.6, 5.6), (6.4, 8.0)])
    g.put(nk, 'b'); g.put(nk & (g.Y < 3.2), 'l'); g.put(nk & (g.X > 12.8), 's')                     # the gooseneck
    bl = g.poly([(11.8, 6.4), (23.4, 6.4), (23.4, 18.4), (11.8, 18.4)])                               # the plate, square cornered
    g.put(bl, 'm'); g.put(bl & (g.X < 13.6), 'l'); g.put(bl & (g.Y < 7.8), 'l'); g.put(bl & (g.X > 21.6), 'b')
    g.put(bl & (g.Y > 16.2), 'e'); g.put(bl & (g.Y > 16.2) & (g.X > 21.6), 'l')                       # the sharpened edge
    g.put(g.ell(14.4, 9.0, 0.9, 0.9), 's')                                                            # the rivet
    g.put(g.ell(17.0, 9.4, 1.4, 0.9) & bl, 'e')                                                       # a glint
    g.outline(); return dict(px=5.5, py=60.0, art=g.rows())

def hoe_f():
    g = G(20, 66); haft(g, 7, 10, 66, wrap=12, wd=6)
    bl = g.poly([(3.6, 0.4), (16.4, 0.4), (16.4, 7.4), (3.6, 7.4)])   # the plate face-on, square cornered
    g.put(bl, 'm'); g.put(bl & (g.Y > 5.6), 'e'); g.put(bl & (g.Y < 2.0), 'l'); g.put(bl & (g.X > 14.4), 'b')
    g.put(g.ell(10, 3.4, 0.9, 0.9), 's')
    nk = g.rect(8.6, 7, 11.4, 11); g.put(nk, 's'); g.put(nk & (g.X < 9.6), 'b')
    g.outline(); return dict(px=10.0, py=60.0, art=g.rows())

def can_side():
    """side on, spout to the right; the hand holds the top of the handle"""
    g = G(34, 27)
    hd = g.poly([(3.4, 9), (4.6, 3.6), (8, 1.0), (13, 1.0), (16.4, 3.6), (17.4, 9), (15.0, 9), (14.4, 5.0), (12.2, 3.4), (8.8, 3.4), (6.6, 5.0), (5.8, 9)])
    g.put(hd, 'm'); g.put(hd & (g.Y < 3.0), 'l'); g.put(hd & (g.X > 14.6), 'b')
    sp = g.poly([(16, 15.6), (26.8, 7.4), (28.6, 9.8), (17.4, 19.2)]); g.put(sp, 'm'); g.put(sp & (g.Y < g.X * -0.75 + 21.8), 'l')
    rose = g.ell(29.6, 6.6, 3.4, 3.6); g.put(rose, 'h'); g.put(rose & (g.X > 30.6), 'g'); g.put(rose & ((g.X - 28.6) ** 2 + (g.Y - 5.2) ** 2 < 1.6), 'i')
    body = g.poly([(1.4, 9.4), (3, 8.0), (16.6, 8.0), (18.2, 9.4), (18.2, 25), (16.8, 26.4), (2.8, 26.4), (1.4, 25)])
    g.put(body, 'm'); g.put(body & (g.X < 5.2), 'l'); g.put(body & (g.X < 3.2), 'e'); g.put(body & (g.X > 13.6), 'b'); g.put(body & (g.X > 16.4), 's')
    for y in (12, 22): g.put(body & (g.Y >= y) & (g.Y < y + 1.4), 'b')                                  # the rolled bands
    g.put(body & (g.Y >= 8) & (g.Y < 9.4), 'l')
    g.outline(); return dict(px=10.5, py=2.0, tip=[33.0, 6.5], art=g.rows())

def can_view(kind):
    """front (f), tipped front (ft), back (b), tipped back (bt): the drum seen end-on, the rose low in front or over the far rim"""
    if kind in ('can_f', 'can_ft'):
        g = G(24, 28)
        body = g.poly([(2.4, 4.2), (21.6, 4.2), (22.6, 6), (22.6, 24.6), (21.2, 26.6), (2.8, 26.6), (1.4, 24.6), (1.4, 6)])
        g.put(body, 'm'); g.put(body & (g.X < 6), 'l'); g.put(body & (g.X < 3.4), 'e'); g.put(body & (g.X > 18), 'b')
        for y in (9, 21): g.put(body & (g.Y >= y) & (g.Y < y + 1.4), 'b')
        hd = g.poly([(6.4, 4.6), (8, 0.6), (16, 0.6), (17.6, 4.6), (15.4, 4.6), (14.6, 2.6), (9.4, 2.6), (8.6, 4.6)]); g.put(hd, 'm'); g.put(hd & (g.Y < 1.8), 'l')
        ry = 15.0 if kind == 'can_f' else 20.0   # tipped: the rose drops below the drum
        rose = g.ell(12, ry, 3.6, 3.4); g.put(rose, 'h'); g.put(rose & (g.Y > ry + 1), 'g'); g.put(rose & ((g.X - 11) ** 2 + (g.Y - ry + 1.2) ** 2 < 1.6), 'i')
        if kind == 'can_ft': g.c[:, :] = np.where(g.Y < 1.0, '.', g.c)
        g.outline(); return dict(px=11.5, py=2.0, tip=[12.0, ry + 3.6], art=g.rows())
    g = G(26, 26)
    lean = 0.0 if kind == 'can_b' else 2.0
    body = g.poly([(2.4, 8.2), (19.6, 8.2), (20.6, 10), (20.6, 24.4), (19.2, 25.6), (2.8, 25.6), (1.4, 24.4), (1.4, 10)])
    g.put(body, 'm'); g.put(body & (g.X < 6), 'l'); g.put(body & (g.X > 16), 'b')
    for y in (12, 21): g.put(body & (g.Y >= y) & (g.Y < y + 1.4), 'b')
    sp = g.poly([(14, 9), (19.6 + lean, 2.6), (21.4 + lean, 3.8), (16.6, 9.6)]); g.put(sp, 'm')
    rose = g.ell(21.4 + lean, 2.8, 2.8, 2.6); g.put(rose, 'h'); g.put(rose & (g.X > 22 + lean), 'g')
    hd = g.poly([(5.4, 8.6), (6.6, 4.2), (12.4, 4.2), (13.6, 8.6), (11.6, 8.6), (11.0, 6.2), (8.0, 6.2), (7.4, 8.6)]); g.put(hd, 'm'); g.put(hd & (g.Y < 5.2), 'l')
    g.outline(); return dict(px=9.5, py=4.0, tip=[22.0 + lean, 1.0], art=g.rows())

def club():
    """an oak club ~65 cm (34 px): a wrapped handle swelling to a knotted head"""
    g = G(14, 34)
    body = g.poly([(4.6, 34), (4.4, 24), (3.6, 16), (2.2, 9), (2.0, 5), (3.4, 1.6), (6.8, 0.2), (10.4, 1.4), (12.0, 4.6), (11.8, 9.4), (10.4, 16),
                   (9.6, 24), (9.4, 34)])
    g.put(body, 'M'); g.put(body & (g.X < 5.6 + (g.Y < 18) * -1.0), 'L'); g.put(body & (g.X > 8.6 - (g.Y < 18) * -1.4), 'D')
    for kx, ky in ((7.6, 6.0), (5.2, 11.6), (8.4, 14.0)): g.put(g.ell(kx, ky, 1.0, 0.8), 'D')   # knots
    wr = body & (g.Y > 25); g.put(wr, 'D'); g.put(wr & (g.X < 6.0), 'M')
    for y in range(26, 34, 3): g.put(wr & (g.Y >= y) & (g.Y < y + 1), 'K')
    g.outline(); return dict(px=7.0, py=29.0, art=g.rows())

def machete():
    """an iron machete ~60 cm (32 px): a straight spine, the edge sweeping up to the point, a brass ferrule, a wooden grip"""
    g = G(11, 33)
    bl = g.poly([(2.4, 21), (2.2, 6), (3.2, 2.4), (5.4, 0.4), (7.8, 1.4), (8.8, 5), (8.6, 21)])
    g.put(bl, 'm'); g.put(bl & (g.X < 3.6), 'b'); g.put(bl & (g.X >= 6.6), 'l'); g.put(bl & (g.X >= 7.8), 'e'); g.put(bl & (g.Y < 2.6), 'e')
    fe = g.rect(1.6, 20.6, 9.6, 23.4); g.put(fe, 'y'); g.put(fe & (g.X < 3.6), 'j'); g.put(fe & (g.X > 7.6), 'Y')
    gr = g.rect(3.0, 23.2, 8.2, 33); g.put(gr, 'M'); g.put(gr & (g.X < 4.6), 'L'); g.put(gr & (g.X > 6.6), 'D')
    for y in (26, 29): g.put(gr & (g.Y >= y) & (g.Y < y + 1), 'D')
    g.outline(); return dict(px=5.5, py=28.0, art=g.rows())

def sickle():
    """a copper sickle ~45 cm: a wooden grip, a brass ferrule, a crescent blade curving over to the right, the edge inside"""
    g = G(24, 31)
    cx, cy, Ro, Ri = 12.0, 12.6, 10.6, 7.4
    ang = np.degrees(np.arctan2(g.Y - cy, g.X - cx)); r = np.hypot(g.X - cx, g.Y - cy)
    rr = Ri + (Ro - Ri) * np.clip((ang + 180) / 150.0, 0.25, 1.0) * 0 + 0
    cres = (r <= Ro) & (r >= Ri - 0.6 * np.clip((ang + 160) / 140, 0, 1)) & ((ang <= 30) & (ang >= -178)) & ~((g.X > cx) & (g.Y > cy + 3))
    cres &= ~(g.ell(cx + 2.6, cy + 1.6, Ri + 0.6, Ri + 0.2))   # thick at the heel, thin at the point
    g.put(cres, 'm'); g.put(cres & (r > Ro - 2.2), 'l'); g.put(cres & (r < Ri + 1.8), 'e'); g.put(cres & (g.X > cx + 4) & (r > Ro - 2.2), 'b')
    fe = g.rect(0.8, 13.6, 6.4, 16.6); g.put(fe, 'y'); g.put(fe & (g.X < 2.4), 'j'); g.put(fe & (g.X > 5.0), 'Y')
    gr = g.rect(1.4, 16.4, 6.0, 31); g.put(gr, 'M'); g.put(gr & (g.X < 2.8), 'L'); g.put(gr & (g.X > 4.4), 'D')
    for y in (20, 24, 28): g.put(gr & (g.Y >= y) & (g.Y < y + 1), 'D')
    g.outline(); return dict(px=3.7, py=25.0, art=g.rows())

def blade():
    """the forged blade: a short sword ~80 cm (42 px): a fuller down the middle, a brass guard and pommel, a wrapped grip"""
    g = G(15, 44)
    bl = g.poly([(4.8, 32), (4.6, 6), (7.5, 0.2), (10.4, 6), (10.2, 32)])
    g.put(bl, 'm'); g.put(bl & (g.X < 6.4), 'l'); g.put(bl & (g.X < 5.6), 'e'); g.put(bl & (g.X > 8.8), 'b')
    g.put(bl & (g.X >= 7.0) & (g.X < 8.0) & (g.Y > 6) & (g.Y < 29), 'b')                               # the fuller
    gd = g.poly([(0.4, 31.2), (14.6, 31.2), (14.6, 34.0), (0.4, 34.0)]); g.put(gd, 'y'); g.put(gd & (g.Y < 32.2), 'j'); g.put(gd & (g.Y > 33.2), 'Y')
    gr = g.rect(5.6, 34, 9.4, 40.4); g.put(gr, 'D'); g.put(gr & (g.X < 6.8), 'M')
    for y in (35, 37, 39): g.put(gr & (g.Y >= y) & (g.Y < y + 0.9), 'K')
    pm = g.ell(7.5, 41.8, 2.4, 2.1); g.put(pm, 'y'); g.put(pm & (g.Y < 41.2) & (g.X < 7.6), 'j'); g.put(pm & (g.Y > 42.6), 'Y')
    g.outline(); return dict(px=7.5, py=37.0, art=g.rows())

TOOLS = {'club': club, 'machete': machete, 'sickle': sickle, 'blade': blade, 'axe': axe, 'axe_f': axe_f, 'pick': pick, 'pick_f': pick_f, 'hoe': hoe, 'hoe_f': hoe_f, 'can': can_side,
         'can_f': lambda: can_view('can_f'), 'can_ft': lambda: can_view('can_ft'), 'can_b': lambda: can_view('can_b'), 'can_bt': lambda: can_view('can_bt')}

def stamp(T, ang, pal, k=1.0, mir=False):
    """the game's rotation (toolStamp), in Python: 3x3 supersampled majority vote about the grip"""
    A = T['art']; h = len(A); w = len(A[0]); px0 = T['px']; py0 = T['py'] + 0.5
    th = math.radians(ang + 90); c, s = math.cos(th), math.sin(th); R = int(math.ceil(math.hypot(w, h))) + 2; N = 2 * R + 1
    out = np.zeros((N, N, 4), np.uint8)
    for dy in range(-R, R + 1):
        for dx in range(-R, R + 1):
            cnt = {}; empty = 0
            for i in range(3):
                for j in range(3):
                    x = dx + (i - 1) / 3; y = dy + (j - 1) / 3; u = x * c + y * s; v = (-x * s + y * c) / k
                    if mir: u = -u
                    ax = math.floor(px0 + u); ay = math.floor(py0 + v)
                    ch = A[ay][ax] if 0 <= ay < h and 0 <= ax < w else '.'
                    if ch == '.': empty += 1
                    else: cnt[ch] = cnt.get(ch, 0) + 1
            if empty >= 5: continue
            best = max(cnt, key=lambda q: (cnt[q], q == 'K'))
            out[dy + R, dx + R] = (*pal[best], 255)
    return Image.fromarray(out, 'RGBA'), R

def icon(kind):
    """the 64x64 inventory icon: the same design as the tool in the hands, drawn as a close-up (haft bottom left to top right)"""
    if kind == 'rod': return rod_icon()
    pal = dict(PAL); ang = -90 if kind == 'can' else -48
    if kind in WEAPON_GRADE: pal.update(METALS[WEAPON_GRADE[kind]])
    if kind == 'can': pal.update(TIN); pal['K'] = tuple(int(v * 0.5) for v in TIN['s'])
    def art(k):
        T = TOOLS[k]()
        if k == 'hoe':   # the icon is a close-up: the head and the upper handle (the whole 128 cm hoe made the head a speck)
            T = dict(T, art=T['art'][:int(round(40 * G.SC))], py=36.0)
        return T
    G.SC = 1.0; im, R = stamp(art(kind), ang, pal); bb = im.getbbox(); big = max(bb[2] - bb[0], bb[3] - bb[1])
    G.SC = 57.0 / big; T = art(kind); G.SC = 1.0
    im, R = stamp(dict(T, px=T['px'] * 57.0 / big, py=T['py'] * 57.0 / big), ang, pal)
    bb = im.getbbox(); im = im.crop(bb)
    out = Image.new('RGBA', (64, 64)); out.alpha_composite(im, ((64 - im.width) // 2, (64 - im.height) // 2))
    return out

def rod_icon():
    """the rod on the toolbar: cork and reel low left, the shaft to the top right, the line hanging to a float"""
    out = np.zeros((64, 64, 4), np.uint8)
    def px(x, y, c):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < 64 and 0 <= y < 64: out[y, x] = (*c, 255)
    lt, dk, ol = (232, 196, 112), (166, 124, 52), (34, 24, 16)
    x0, y0, x1, y1 = 8, 58, 56, 6; n = 80
    for i in range(n + 1):   # a shaft 3 px wide most of its length, so the grade's wood shows on the toolbar
        t = i / n; x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t; w = 4 if t < 0.7 else 3
        for j in range(-1, w + 1): px(x + j, y - 1 + (0 if j < w else 1), ol)
        px(x, y, lt); px(x + 1, y, dk); px(x + 1, y - 1 + 1, dk)
        if w >= 3: px(x + 2, y, dk); px(x, y + 1, lt)
        if w == 4: px(x + 3, y, dk); px(x + 1, y + 1, lt)
        if t < 0.16: px(x, y, (58, 54, 60)); px(x + 1, y, (92, 86, 92)); px(x + 2, y, (92, 86, 92))
    for x in range(13, 17):
        for y in range(48, 52): px(x, y, (208, 206, 200) if (x + y) % 3 else (120, 118, 116))
    for i in range(0, 34): px(57, 8 + i, (236, 236, 236))
    for dx in range(-2, 3):
        for dy in range(-2, 3):
            if dx * dx + dy * dy <= 5: px(57 + dx, 44 + dy, (200, 60, 44) if dy < 0 else (236, 232, 224))
    return Image.fromarray(out, 'RGBA')

def main():
    os.makedirs(os.path.join(HERE, 'game'), exist_ok=True)
    art = {k: f() for k, f in TOOLS.items()}
    with open(os.path.join(HERE, 'game', 'tool_art2x.js'), 'w') as f:
        f.write('/* the held tools and weapons at the 2x standard (tools/art2x/tools2x.py), sized to the adult body: axe and pick ~85 cm, hoe ~128 cm, '
                'the can ~30 cm, club ~65 cm, machete ~60 cm, sickle ~45 cm, the forged blade ~80 cm; same palette keys as TOOL_ART (and brass y Y j) */\nconst TOOL_ART2=' + json.dumps(art, separators=(',', ':')) + ';\n')
    for k in ('axe', 'hoe', 'pick', 'can', 'rod'):
        icon(k).save(os.path.join(TWO_D, 'spr', 'hd', f'icon32_{k}.png'))
    for k, name in (('club', 'icon32_it_club'), ('machete', 'icon32_it_machete'), ('sickle', 'icon32_it_sickle'), ('blade', 'icon32_blade')):
        icon(k).save(os.path.join(TWO_D, 'spr', 'hd', name + '.png'))
    # a quick look: every view at its own size, iron palette
    pal = dict(PAL); ims = []
    for k, T in art.items():
        p = dict(pal)
        if k.startswith('can'): p.update(TIN); p['K'] = tuple(int(v * 0.5) for v in TIN['s'])
        if k in WEAPON_GRADE: p.update(METALS[WEAPON_GRADE[k]])
        im, R = stamp(T, -90, p); ims.append(im.crop(im.getbbox()))
    W = sum(i.width for i in ims) + 6 * len(ims); H = max(i.height for i in ims)
    sh = Image.new('RGBA', (W, H), (60, 56, 50, 255)); x = 0
    for i in ims: sh.alpha_composite(i, (x, H - i.height)); x += i.width + 6
    sh.save(os.path.join(HERE, 'game', 'tools2x_views.png'))
    print('ok', {k: (len(v['art'][0]), len(v['art'])) for k, v in art.items()})

if __name__ == '__main__':
    main()
