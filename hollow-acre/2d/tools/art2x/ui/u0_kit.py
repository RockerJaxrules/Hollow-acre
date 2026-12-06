"""U0 kit: the UI's pieces in style 2 (STANDARD 3-5: one dark outline, one light from the top left, five steps), drawn at
1 screen px per art px like the 2x world and the tool icons, in the run-down mood: stained boards with nails and worn
edges, iron brackets, foxed paper, lamp-amber for what matters. The text is the game's own Hollow Pixel at 2x.

  python3 u0_kit.py <out_dir>     writes the 9-slice frames, the buttons, slots, bars and the 32 px icons as PNGs

Every frame is a 9-slice (its slice in px is in KIT below) so the engine draws it as a CSS border-image at any size.
"""
import os, sys, math
import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'world'))
from wk import Sprite, RAMPS, hx, poly, ellipse

R = lambda cs: [hx(c) for c in cs]
UI = {
    'board': ['#0c0806', '#1e140d', '#2e2016', '#3e2c1e', '#523a27', '#6a4c33'],     # stained boards
    'boardd': ['#080604', '#141009', '#1d1510', '#261b14', '#30231a', '#3a2b20'],    # the panel's well (behind text)
    'iron': ['#0e0a08', '#2a221e', '#463a32', '#665648', '#8c7a66', '#b8a48a'],      # warm iron (r2: grey icons read cold)
    'litwood': ['#120c08', '#3e2c1e', '#6a4c33', '#8c6a46', '#a8845a', '#c8a474'],    # the ACTIVE tab: the lit board
    'brass': ['#1a1006', '#3e2a10', '#6a4a1c', '#94702e', '#b8944a', '#d8bc72'],
    'amber': ['#2a1206', '#6a2e0e', '#a85a1c', '#d88a34', '#f0b45a', '#fcdc96'],
    'paper': ['#2a2016', '#6a5a40', '#a8946c', '#c4b088', '#d6c49c', '#e6d8b4'],
    'ink': ['#0e0c0a', '#221c16', '#3a2e22', '#4e4030', '#6a5840', '#8a7458'],
    'blood': ['#120404', '#3a0c0a', '#5e1410', '#862a1e', '#a8442e', '#c86448'],
    'moss': ['#0c120a', '#1e2a14', '#2e3e1e', '#40542a', '#566c38', '#708848'],
    'bone': ['#16141a', '#3e3a44', '#6a6470', '#948c98', '#b8b0b8', '#d8d0d4'],
    'sky': ['#0a1018', '#182638', '#24405c', '#386080', '#5a84a4', '#8cb0c8'],
}
for k, v in UI.items():
    RAMPS[k] = R(v)

# the CSS colours of the kit's flat parts (the contrast checks read these)
COL = {
    'well': '#1d1510', 'well_hi': '#261b14', 'paper': '#d6c49c', 'paper_lo': '#c4b088',
    'text': '#ecdfc0', 'dim': '#b8a684', 'amber': '#f0b45a', 'good': '#a8cc78', 'bad': '#ec8466', 'ink': '#2a2016',
    'ink_dim': '#5a4a34', 'ink_red': '#7a1e14', 'your_ink': '#1c2a44', 'btn_text': '#f4e8cc', 'prim_text': '#1e1006',
}


def _rng(seed):
    return np.random.RandomState(seed)


def img(a):
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA')


def ramp(name):
    return np.array(RAMPS[name], np.float32)


# ---------------------------------------------------------------- 9-slice frames
def frame_board(size=48, sl=16, seed=1, dark=False):
    """a panel frame of stained boards (r2: it must read at 1x): a dark outline; on each side two boards, each with its own
    lit top row and a dark seam, grain in dashes; the frame's top edge lit 2 px, its bottom 2 px dark, the left side lit
    and the right a step darker (the light from the top left); iron corner brackets in warm iron with lit edges and a nail;
    an inner dark line into the well. The centre is transparent. Wear that differs per panel is laid over it as decals."""
    sh = -1 if dark else 0
    rp = ramp('board')
    a = np.zeros((size, size, 4), np.float32)
    ys, xs = np.mgrid[0:size, 0:size]
    band = sl - 4
    ed = np.minimum.reduce([xs, ys, size - 1 - xs, size - 1 - ys])
    a[ed < band, 3] = 255
    top = (ys <= xs) & (ys <= size - 1 - xs) & (ys < size // 2)
    bot = (size - 1 - ys <= xs) & (size - 1 - ys <= size - 1 - xs) & (ys >= size // 2)
    left = (xs < ys) & (xs < size - 1 - ys)
    right = ~(top | bot | left)
    along = np.where(top | bot, xs, ys)
    st = np.full((size, size), 3, np.int8)
    k = ed % 6                                        # two boards of 6 px across the band
    st[k == 0] = 4                                    # each board's lit edge
    st[k == 5] = 1                                    # the seam between boards
    st[(k == 2) & ((along * 7 + ed * 3) % 9 > 5)] = 2  # grain dashes
    st[(k == 3) & ((along * 5 + ed) % 11 > 8)] = 4
    st[right & (st > 1)] -= 1                         # the right side a step darker
    st[bot & (st > 1)] -= 1
    st[top & (ed <= 2)] = 5                           # the frame's top edge lit, 2 px
    st[left & (ed <= 1)] = 4
    st[bot & (ed <= 2)] = 1                           # its bottom edge dark, 2 px
    st[ed == band - 1] = 0                            # the inner line into the well
    st[ed == 0] = 0
    a[..., :3] = rp[np.clip(st + sh, 0, 5)]
    ri = ramp('iron')
    for (cy, cx) in ((0, 0), (0, size - sl), (size - sl, 0), (size - sl, size - sl)):
        ix0, iy0 = cx + (1 if cx == 0 else 2), cy + (1 if cy == 0 else 2)
        L = sl - 3
        bx = (xs >= ix0) & (xs < ix0 + L) & (ys >= iy0) & (ys < iy0 + L)
        armh = bx & (np.abs(ys - (iy0 + (2 if cy == 0 else L - 3))) <= 2)
        armv = bx & (np.abs(xs - (ix0 + (2 if cx == 0 else L - 3))) <= 2)
        br = armh | armv
        ist = np.full((size, size), 3, np.int8)
        e = br & ~(np.roll(br, 1, 0) & np.roll(br, -1, 0) & np.roll(br, 1, 1) & np.roll(br, -1, 1))
        a[br, :3] = ri[3]
        a[br & ~np.roll(br, 1, 0), :3] = ri[5]           # lit top edge of the iron
        a[br & ~np.roll(br, 1, 1), :3] = ri[4]
        a[br & ~np.roll(br, -1, 0), :3] = ri[1]
        a[e & ~np.roll(br, -1, 1), :3] = ri[1]
        nx_, ny_ = ix0 + (1 if cx == 0 else L - 4), iy0 + (1 if cy == 0 else L - 4)
        a[ny_:ny_ + 3, nx_:nx_ + 3, :3] = ri[0]
        a[ny_, nx_, :3] = ri[5]
    a[ed == 0, :3] = rp[0]
    return img(a)


def decal(kind, seed=0):
    """wear laid over a frame, placed per panel (so no two panels match): 'scuff' raw lighter wood where the stain has
    worn off an edge; 'crack' a dark split with a lit lip; 'knot' a dark ring in the grain; 'nail' a rusted nail head; 'burn'
    a scorched patch (a lamp stood there)"""
    rng = _rng(seed)
    rp, ri = ramp('board'), ramp('iron')
    if kind == 'scuff':
        w = 14 + rng.randint(0, 16)                  # raw wood where the stain is worn off: big enough to see at 1x
        a = np.zeros((6, w, 4), np.float32)
        a[1:5, 1:w - 1, :3] = rp[5]; a[1:5, 1:w - 1, 3] = 255
        a[2:4, 3:w - 4, :3] = np.minimum(rp[5] * 1.18, 255)
        a[0, 3:w - 4, :3] = rp[4]; a[0, 3:w - 4, 3] = 255
        a[5, 4:w - 2, :3] = rp[1]; a[5, 4:w - 2, 3] = 255
        return img(a)
    if kind == 'crack':
        L = 18 + rng.randint(0, 14)
        a = np.zeros((5, L, 4), np.float32)
        y = 2
        for x in range(L):
            if rng.rand() < .3:
                y = int(np.clip(y + rng.choice([-1, 1]), 1, 3))
            a[y, x, :3] = rp[0]; a[y, x, 3] = 255
            a[y - 1, x, :3] = rp[5]; a[y - 1, x, 3] = 200
        return img(a)
    if kind == 'knot':
        a = np.zeros((7, 9, 4), np.float32)
        ys, xs = np.mgrid[0:7, 0:9]
        d = ((xs - 4) / 4) ** 2 + ((ys - 3) / 3) ** 2
        m = d < 1
        a[m, :3] = rp[2]; a[m, 3] = 255
        a[(d < .35), :3] = rp[1]
        a[m & (ys <= 1), :3] = rp[4]
        return img(a)
    if kind == 'nail':
        a = np.zeros((4, 4, 4), np.float32)
        a[:, :, 3] = 255
        a[..., :3] = ri[1]
        a[1:3, 1:3, :3] = np.array([150, 82, 46])            # rust
        a[1, 1, :3] = ri[5]
        return img(a)
    if kind == 'burn':
        a = np.zeros((10, 16, 4), np.float32)
        ys, xs = np.mgrid[0:10, 0:16]
        d = ((xs - 8) / 8) ** 2 + ((ys - 5) / 5) ** 2
        a[d < 1, :3] = rp[1]; a[d < 1, 3] = 230
        a[d < .4, :3] = rp[0]
        return img(a)


def frame_paper(size=48, sl=16, seed=2):
    """a paper frame: foxed, its edge a little torn (the tear's period divides the tile), a faint shadow under it"""
    rp = ramp('paper')
    rng = _rng(seed)
    a = np.zeros((size, size, 4), np.float32)
    ys, xs = np.mgrid[0:size, 0:size]
    edge_d = np.minimum.reduce([xs, ys, size - 1 - xs, size - 1 - ys]).astype(np.float32)
    along = np.where(np.minimum(ys, size - 1 - ys) <= np.minimum(xs, size - 1 - xs), xs, ys)
    tear = 1.2 + .9 * np.sin(along * 2 * math.pi / 8) + .6 * np.sin(along * 2 * math.pi / 16 + 1)
    m = edge_d >= tear * .7
    a[m, 3] = 255
    st = np.full((size, size), 4, np.int8)
    st[edge_d < 4] = 3
    st[(edge_d >= tear * .7) & (edge_d < tear * .7 + 1)] = 1
    a[..., :3] = rp[st]
    return img(a)


def button(kind='normal', w=24, h=24, sl=8):
    """a raised wooden button (normal), the same pressed in (down), a lamp-lit brass one for the main action (primary),
    a dead grey one (off); 9-slice 8"""
    mat = {'normal': 'board', 'down': 'board', 'primary': 'amber', 'off': 'board', 'danger': 'blood', 'on': 'litwood'}[kind]
    rp = ramp(mat) * (.75 if kind == 'off' else 1)
    a = np.zeros((h, w, 4), np.float32)
    a[..., 3] = 255
    ys, xs = np.mgrid[0:h, 0:w]
    st = np.full((h, w), 3 if kind != 'primary' else 4, np.int8)
    if kind == 'down':
        st[:] = 2
        st[1:3, :] = 1
        st[:, 1:3] = 1
    else:
        st[1:3, 1:-1] = 5 if kind != 'off' else 4         # the lit top, 2 px
        st[1:-1, 1:2] = np.minimum(st[1:-1, 1:2] + 1, 5)  # the lit left
        st[-4:-1, 1:-1] = 1                               # the dark bottom, 3 px: it stands up
        st[-4, 1:-1] = 2
        st[1:-1, -2:-1] = np.minimum(st[1:-1, -2:-1], 2)
    st = np.clip(st, 1, 5)
    st[0, :] = st[-1, :] = 0
    st[:, 0] = st[:, -1] = 0
    a[..., :3] = rp[st]
    if kind in ('normal', 'off'):
        a[(ys % 6 == 4) & (xs > 2) & (xs < w - 3) & ((xs * 3 + ys) % 7 > 2) & (ys > 3) & (ys < h - 5), :3] = rp[2]
    return img(a)


def slot(kind='normal', w=24, h=24):
    """an inventory slot: an inset well (shaded on its top/left inside, lit on its bottom/right lip); 'sel' with a lamp-amber
    ring; 'lock' darker with a chain hatch; 'bar' a toolbar slot a step warmer"""
    rp = ramp('boardd')
    a = np.zeros((h, w, 4), np.float32)
    a[..., 3] = 255
    st = np.full((h, w), 2 if kind != 'bar' else 3, np.int8)
    st[1:3, 1:-1] = 0
    st[1:-1, 1:3] = 0
    st[-2, 1:-1] = 5
    st[1:-1, -2] = 5
    st[0, :] = st[-1, :] = st[:, 0] = st[:, -1] = 0
    a[..., :3] = rp[st]
    if kind == 'bar':
        a[..., :3] = ramp('board')[np.clip(st, 0, 5)]
        a[3:-3, 3:-3, :3] = ramp('boardd')[3]
    if kind == 'sel':
        am = ramp('amber')
        a[0, :, :3] = a[-1, :, :3] = am[4]
        a[:, 0, :3] = a[:, -1, :3] = am[4]
        a[1, 1:-1, :3] = a[-2, 1:-1, :3] = am[3]
        a[1:-1, 1, :3] = a[1:-1, -2, :3] = am[3]
    if kind == 'lock':
        ys, xs = np.mgrid[0:h, 0:w]
        a[((xs + ys) % 6 == 0) & (xs > 2) & (xs < w - 3) & (ys > 2) & (ys < h - 3), :3] = rp[0]
    return img(a)


# ---------------------------------------------------------------- icons, 32 px, drawn as sprites (outlined, lit top left)
def _fin(S, lit=1):
    """every icon the same way (r2: the kit mixed two styles): a 1 px darkest outline, and a lit rim one pixel inside it
    on the top and left (the light's side), a step up, so a dark icon still reads on a dark panel"""
    A = S.alpha()
    S.outline(lit_step=None)
    inner = A & ~nd.binary_erosion(A, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]), border_value=0)
    core = A & ~inner
    rim = core & ~nd.binary_erosion(core, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]), border_value=0)
    up = np.zeros_like(A); up[1:] = inner[:-1]
    lf = np.zeros_like(A); lf[:, 1:] = inner[:, :-1]
    tl = rim & (up | lf)
    S.st[tl] = np.minimum(S.st[tl] + 1, 5)
    return S.image()


def icon(name, size=32, state=None):
    S = Sprite(size, size)
    x, y = S.grid()
    c = size / 2
    if name == 'coin':
        S.put(ellipse(x, y, c, c + 1, 11, 11), 'brass', np.where((x - c) + (y - c) < -6, 5, np.where((x - c) + (y - c) > 8, 2, 4)))
        S.put(ellipse(x, y, c, c + 1, 7, 7) & ~ellipse(x, y, c, c + 1, 5.5, 5.5), 'brass', 2)
        S.put((np.abs(x - c) < 1.1) & (np.abs(y - c - 1) < 4), 'brass', 2)
    elif name == 'oil':                      # a lamp-oil flask: its level shows how much is left (state 0..1)
        lv = .7 if state is None else state
        body = poly(x, y, [(9, 12), (23, 12), (25, 28), (7, 28)])
        S.put(body, 'glass', np.where(x < 13, 4, 2))
        top = 12 + (28 - 12) * (1 - lv)
        S.put(body & (y > top), 'amber', np.where(x < 13, 4, 3))
        S.put(poly(x, y, [(13, 5), (19, 5), (19, 12), (13, 12)]), 'iron', np.where(x < 15, 4, 2))
        S.put(poly(x, y, [(11, 3), (21, 3), (21, 6), (11, 6)]), 'iron', 3)
    elif name in ('lamp', 'lamp_off'):       # the window lamp: lit (Keeper's lamp burning) or dark
        on = name == 'lamp'
        S.put(poly(x, y, [(8, 27), (24, 27), (22, 30), (10, 30)]), 'brass', 3)
        S.put(ellipse(x, y, c, 24, 7, 4), 'brass', np.where(x < c, 4, 2))
        chim = poly(x, y, [(11, 21), (21, 21), (19, 6), (13, 6)])
        S.put(chim, 'amber' if on else 'brass', np.where(x < 15, 4, 3) if on else np.where(x < 15, 3, 2))
        if not on:
            S.put(ellipse(x, y, c, 16, 1.5, 3), 'iron', 1)      # the cold wick
        if on:
            S.put(ellipse(x, y, c, 15, 2.5, 4.5), 'amber', 5)
    elif name == 'share':                    # the share: the first of the day's harvest left on the stone at the post
        S.put(ellipse(x, y, c, 25, 13, 5), 'stone', np.where(y < 24, 4, 2))
        S.put(ellipse(x, y, c, 16, 7, 7), 'turnip', np.where((x - c) + (y - 16) < -3, 4, 3))
        S.put(ellipse(x, y, c, 13, 6, 3.5) & (y < 14), 'turnip', 5)
        for dx in (-3, 0, 3):
            S.put((np.abs(x - c - dx - (y - 8) * dx * .1) < 1.2) & (y > 3) & (y < 10), 'leaf', 3)
    elif name == 'bounds':                   # a boundary stone with the lantern beside it
        S.put(poly(x, y, [(6, 29), (18, 29), (17, 9), (12, 6), (7, 9)]), 'stone', np.where(x < 11, 4, 2))
        S.put((np.abs(y - 15) < .7) & (x > 8) & (x < 16), 'stone', 1)
        S.put(poly(x, y, [(21, 18), (27, 18), (27, 27), (21, 27)]), 'amber', np.where(y < 22, 5, 4))
        S.put(poly(x, y, [(22, 15), (26, 15), (27, 18), (21, 18)]), 'iron', 3)
    elif name in ('sun', 'moon'):
        if name == 'sun':
            S.put(ellipse(x, y, c, c, 8, 8), 'amber', np.where((x - c) + (y - c) < -4, 5, 4))
            for k in range(8):
                an = k * math.pi / 4
                S.put(ellipse(x, y, c + math.cos(an) * 12, c + math.sin(an) * 12, 1.8, 1.8), 'amber', 4)
        else:
            S.put(ellipse(x, y, c, c, 10, 10) & ~ellipse(x, y, c + 5, c - 3, 8.5, 8.5), 'bone', np.where(x < c - 2, 5, 4))
    elif name == 'menu':
        for k, yy in enumerate((9, 15, 21)):
            S.put(poly(x, y, [(7, yy), (25, yy), (25, yy + 4), (7, yy + 4)]), 'board', np.where(y < yy + 2, 5, 4))
    elif name == 'gear':
        ang = np.arctan2(y - c, x - c)
        r = np.hypot(x - c, y - c)
        teeth = 10 + 2.5 * (np.cos(ang * 8) > 0)
        S.put((r < teeth) & (r > 4), 'iron', np.where((x - c) + (y - c) < -2, 5, 3))
    elif name == 'sound':
        S.put(poly(x, y, [(6, 12), (11, 12), (17, 6), (17, 26), (11, 20), (6, 20)]), 'iron', np.where(x < 10, 5, 3))
        for r_ in (6, 10):
            S.put((np.abs(np.hypot(x - 17, y - c) - r_) < 1.2) & (x > 19), 'iron', 4)
    elif name == 'full':
        for (sx, sy) in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
            cx, cy = c + sx * 9, c + sy * 9
            S.put(((np.abs(x - cx) < 1.3) & (np.abs(y - cy + sy * 3) < 4)) | ((np.abs(y - cy) < 1.3) & (np.abs(x - cx + sx * 3) < 4)), 'iron', 5)
    elif name == 'display':
        S.put(poly(x, y, [(5, 7), (27, 7), (27, 22), (5, 22)]), 'iron', 3)
        S.put(poly(x, y, [(8, 10), (24, 10), (24, 19), (8, 19)]), 'sky', np.where(x < 14, 4, 3))
        S.put(poly(x, y, [(13, 24), (19, 24), (21, 27), (11, 27)]), 'iron', 3)
    elif name == 'search':
        S.put((np.abs(np.hypot(x - 13, y - 13) - 7) < 1.8), 'iron', 5)
        S.put((np.abs((x - 13) - (y - 13)) < 2) & (x > 18) & (x < 27), 'iron', 3)
    elif name == 'lock':
        S.put((np.abs(np.hypot(x - c, y - 13) - 6) < 1.6) & (y < 15), 'iron', 4)
        S.put(poly(x, y, [(8, 14), (24, 14), (24, 27), (8, 27)]), 'brass', np.where(x < 12, 4, 3))
        S.put(ellipse(x, y, c, 20, 1.6, 2), 'brass', 1)
    elif name == 'check':
        S.put(((np.abs((y - 23) - (x - 13)) < 2.4) & (x > 6) & (x <= 13)) | ((np.abs((y - 23) + (x - 13) * 1.15) < 2.6) & (x >= 12) & (x < 27)), 'moss', 5)
    elif name == 'cross':
        S.put(((np.abs((x - c) - (y - c)) < 2.2) | (np.abs((x - c) + (y - c)) < 2.2)) & (np.abs(x - c) < 9) & (np.abs(y - c) < 9), 'bone', 5)
    elif name == 'pin':
        S.put(ellipse(x, y, c, 12, 7, 7) | poly(x, y, [(c - 5, 15), (c + 5, 15), (c, 29)]), 'blood', np.where((x - c) + (y - 12) < -3, 5, 3))
        S.put(ellipse(x, y, c, 12, 2.5, 2.5), 'bone', 5)
    elif name == 'trash':
        S.put(poly(x, y, [(9, 10), (23, 10), (22, 28), (10, 28)]), 'iron', np.where(x < 13, 4, 2))
        S.put(poly(x, y, [(7, 7), (25, 7), (25, 10), (7, 10)]), 'iron', 4)
        for xx in (13, 16, 19):
            S.put((np.abs(x - xx) < .6) & (y > 12) & (y < 26), 'iron', 1)
    elif name == 'sort':
        for k, (yy, ln) in enumerate(((8, 18), (14, 13), (20, 8))):
            S.put(poly(x, y, [(6, yy), (6 + ln, yy), (6 + ln, yy + 3), (6, yy + 3)]), 'board', 5)
        S.put(poly(x, y, [(24, 8), (27, 8), (27, 22), (30, 22), (25.5, 28), (21, 22), (24, 22)]), 'amber', 4)
    elif name == 'hourglass':
        S.put(poly(x, y, [(9, 5), (23, 5), (17, 16), (23, 27), (9, 27), (15, 16)]), 'glass', 3)
        S.put(poly(x, y, [(11, 25), (21, 25), (16, 19)]), 'amber', 4)
        S.put(poly(x, y, [(7, 3), (25, 3), (25, 6), (7, 6)]) | poly(x, y, [(7, 26), (25, 26), (25, 29), (7, 29)]), 'board', 4)
    elif name == 'heart':
        S.put(ellipse(x, y, 11, 12, 6, 6) | ellipse(x, y, 21, 12, 6, 6) | poly(x, y, [(5, 14), (27, 14), (16, 27)]), 'blood', np.where((x - c) + (y - 12) < -4, 5, 3))
    elif name == 'bolt':
        S.put(poly(x, y, [(18, 3), (8, 18), (15, 18), (12, 29), (24, 12), (17, 12)]), 'amber', np.where(x < 15, 5, 4))
    elif name == 'arrow':
        S.put(poly(x, y, [(5, 13), (18, 13), (18, 7), (28, 16), (18, 25), (18, 19), (5, 19)]), 'amber', np.where(y < 16, 5, 4))
    elif name == 'plank':                    # a board
        S.put(poly(x, y, [(4, 20), (24, 6), (28, 11), (8, 26)]), 'wood', np.where((x + y) < 30, 5, 3))
        S.put((np.abs((y - 13) + (x - 16) * .7) < .7) & (x > 8) & (x < 24), 'wood', 2)
    elif name == 'nail':
        S.put(poly(x, y, [(13, 8), (19, 8), (18, 27), (16, 30), (14, 27)]), 'iron', np.where(x < 16, 5, 4))
        S.put(poly(x, y, [(9, 4), (23, 4), (23, 9), (9, 9)]), 'iron', 5)
    elif name == 'rope':
        S.put((np.abs(np.hypot(x - c, (y - c) * 1.2) - 9) < 2.4), 'rope', np.where(y < c, 5, 3))
        S.put(poly(x, y, [(22, 18), (26, 26), (23, 27), (19, 20)]), 'rope', 4)
    elif name == 'chest':                    # a chest for the bench's card
        S = Sprite(64, 64)
        x, y = S.grid()
        S.put(poly(x, y, [(8, 28), (56, 28), (56, 54), (8, 54)]), 'wood', np.where(x < 20, 4, 3))
        S.put(poly(x, y, [(8, 16), (56, 16), (56, 30), (8, 30)]) & (np.hypot(x - 32, (y - 30) * 2.2) < 34), 'wood', np.where(y < 22, 5, 4))
        for yy in (28, 41):
            S.put((np.abs(y - yy) < 1.6) & (x > 8) & (x < 56), 'iron', 3)
        for xx in (14, 50):
            S.put((np.abs(x - xx) < 2) & (y > 17) & (y < 54), 'iron', np.where(xx < 30, 4, 2))
        S.put(poly(x, y, [(28, 30), (36, 30), (36, 38), (28, 38)]), 'brass', 4)
        S.put(ellipse(x, y, 32, 34, 1.2, 1.6), 'iron', 0)
    return _fin(S)


def tiny(name):
    """20 px labels for the meters and small marks (r2b: the 16 px ones read as specks): bold, simple glyphs, 2 px strokes,
    a darkest outline, one light step"""
    S = Sprite(20, 20)
    x, y = S.grid()
    if name == 'eye':                                  # an open eye: a bold almond, a big dark iris
        S.put(ellipse(x, y, 10, 10, 9, 6), 'bone', np.where(y < 9, 5, 4))
        S.put(ellipse(x, y, 10, 10, 4, 4), 'ink', 1)
        S.put(ellipse(x, y, 9, 9, 1.2, 1.2), 'bone', 5)
    elif name == 'drop':                               # a fat drop of oil
        S.put(ellipse(x, y, 10, 13, 6, 6) | poly(x, y, [(4.5, 12), (15.5, 12), (10, 1)]), 'amber', np.where(x < 9, 5, 4))
    elif name == 'bolt':                               # a thick zigzag
        S.put(poly(x, y, [(13, 0.5), (3, 11), (9, 11), (6, 19.5), (17, 8), (11, 8), (14, 0.5)]), 'amber', np.where(x < 10, 5, 4))
    elif name == 'heart':
        S.put(ellipse(x, y, 6, 7.5, 5, 5) | ellipse(x, y, 14, 7.5, 5, 5) | poly(x, y, [(1.2, 9), (18.8, 9), (10, 18.5)]), 'blood', np.where(y < 8, 5, 4))
    elif name == 'coin':
        S.put(ellipse(x, y, 10, 10, 8.5, 8.5), 'brass', np.where((x - 10) + (y - 10) < -4, 5, np.where((x - 10) + (y - 10) > 5, 3, 4)))
        S.put((np.abs(x - 10) < 1.3) & (np.abs(y - 10) < 4), 'brass', 2)
    elif name == 'check':
        S.put(((np.abs((y - 14) - (x - 7)) < 2.2) & (x > 2) & (x <= 7.5)) | ((np.abs((y - 14) + (x - 7) * 1.2) < 2.4) & (x >= 7) & (x < 18)), 'moss', 5)
    elif name == 'search':
        S.put(np.abs(np.hypot(x - 8, y - 8) - 5) < 1.8, 'iron', 5)
        S.put((np.abs((x - 8) - (y - 8)) < 1.9) & (x > 12) & (x < 19), 'iron', 4)
    elif name == 'hourglass':
        S.put(poly(x, y, [(3, 1), (17, 1), (11.5, 10), (17, 19), (3, 19), (8.5, 10)]), 'brass', np.where(x < 9, 5, 4))
        S.put(poly(x, y, [(6, 17), (14, 17), (10, 12.5)]), 'amber', 5)
    elif name == 'arrow':
        S.put(poly(x, y, [(1, 7), (11, 7), (11, 2), (19, 10), (11, 18), (11, 13), (1, 13)]), 'amber', np.where(y < 10, 5, 4))
    S.outline(lit_step=None)
    return S.image()


def well(seed=4):
    """the panel's inside (r2b: never a flat void): dark boards running across, a seam every 32 px with its lit lip, faint
    grain; low enough in contrast that the text on it keeps 4.5:1"""
    rng = _rng(seed)
    a = np.zeros((64, 64, 4), np.float32)
    a[..., 3] = 255
    base = np.array([29, 21, 16], np.float32)
    a[..., :3] = base
    for yy in (0, 32):
        a[yy, :, :3] = (20, 14, 10)
        a[yy + 1, :, :3] = (36, 26, 20)
    for k in range(18):
        yy = rng.randint(2, 63); xx = rng.randint(0, 64); L = rng.randint(6, 20)
        if yy % 32 in (0, 1):
            continue
        a[yy, xx:xx + L, :3] = (25, 18, 13) if k % 2 else (33, 24, 18)
    return img(a)


def face_crop(look='m_tee_swept'):
    """the player's own face for the fear box: the head of the style-2 idle S frame, as it is"""
    p = os.path.join(HERE, '..', 'style2', 'frames', f'{look}_idle_S.png')
    im = Image.open(p).convert('RGBA')
    return im.crop((24, 28, 72, 76))


def portrait_placeholder(w=160, h=160, who=''):
    """the portrait slot, empty by design (portraits come later): a dark well, a diagonal hatch, a faint head-and-shoulders
    outline, and the word PORTRAIT so nobody mistakes it for art"""
    a = np.zeros((h, w, 4), np.float32)
    a[..., 3] = 255
    rp = ramp('boardd')
    ys, xs = np.mgrid[0:h, 0:w]
    a[..., :3] = rp[2]
    a[((xs + ys) % 10 == 0), :3] = rp[3]
    sil = (((xs - w / 2) / (w * .17)) ** 2 + ((ys - h * .4) / (h * .2)) ** 2 < 1) | \
          ((((xs - w / 2) / (w * .38)) ** 2 + ((ys - h * 1.0) / (h * .38)) ** 2 < 1) & (ys > h * .62))
    ring = sil & ~(((((xs - w / 2) / (w * .17 - 2)) ** 2 + ((ys - h * .4) / (h * .2 - 2)) ** 2 < 1)) |
                   (((((xs - w / 2) / (w * .38 - 2)) ** 2 + ((ys - h * 1.0) / (h * .38 - 2)) ** 2 < 1)) & (ys > h * .62 + 2)))
    a[ring, :3] = rp[5]
    return img(a)


KIT = {'frame_board': 16, 'frame_board_dark': 16, 'frame_paper': 16, 'btn_normal': 8, 'btn_down': 8, 'btn_primary': 8, 'btn_off': 8,
       'btn_danger': 8, 'slot': 8, 'slot_sel': 8, 'slot_lock': 8, 'slot_bar': 8}
ICONS = ['plank', 'nail', 'rope', 'coin', 'oil', 'lamp', 'lamp_off', 'share', 'bounds', 'sun', 'moon', 'menu', 'gear', 'sound', 'full', 'display', 'search',
         'lock', 'check', 'cross', 'pin', 'trash', 'sort', 'hourglass', 'heart', 'bolt', 'arrow', 'chest']


def write(out):
    os.makedirs(out, exist_ok=True)
    frame_board().save(os.path.join(out, 'frame_board.png'))
    for kd in ('scuff', 'crack', 'knot', 'nail', 'burn'):
        for sd in range(3):
            decal(kd, sd).save(os.path.join(out, f'w_{kd}{sd}.png'))
    well().save(os.path.join(out, 'well.png'))
    for t in ('eye', 'drop', 'bolt', 'heart', 'coin', 'check', 'search', 'hourglass', 'arrow'):
        tiny(t).save(os.path.join(out, f't_{t}.png'))
    frame_board(dark=True, seed=3).save(os.path.join(out, 'frame_board_dark.png'))
    frame_paper().save(os.path.join(out, 'frame_paper.png'))
    for k in ('normal', 'down', 'primary', 'off', 'danger', 'on'):
        button(k).save(os.path.join(out, f'btn_{k}.png'))
    for k in ('normal', 'sel', 'lock', 'bar'):
        slot(k).save(os.path.join(out, 'slot.png' if k == 'normal' else f'slot_{k}.png'))
    for n in ICONS:
        icon(n).save(os.path.join(out, f'i_{n}.png'))
    for lv, nm in ((.2, 'oil_low'), (.75, 'oil')):
        icon('oil', state=lv).save(os.path.join(out, f'i_{nm}.png'))
    face_crop().save(os.path.join(out, 'face.png'))
    # the item icons at 64 (the 2x art's own size): the locked tool icons (P1e) and the locked crop icons and packets (C0)
    import c0
    hd = os.path.join(HERE, '..', '..', '..', 'spr', 'hd')
    for t in ('axe', 'hoe', 'can', 'pick', 'rod', 'it_sickle', 'it_machete', 'blade', 'it_club'):
        Image.open(os.path.join(hd, f'icon32_{t}.png')).convert('RGBA').save(os.path.join(out, f'it_{t}.png'))
    for k in ('turnip', 'pumpkin', 'cabbage', 'corn', 'grapes'):
        c0.icon(k).image().save(os.path.join(out, f'it_{k}.png'))
        sp = c0.seed_packet(k)
        sp.image().save(os.path.join(out, f'it_seed_{k}.png'))
    icon('chest').save(os.path.join(out, 'it_chest.png'))
    portrait_placeholder().save(os.path.join(out, 'portrait.png'))
    portrait_placeholder(96, 96).save(os.path.join(out, 'portrait_s.png'))
    portrait_placeholder(48, 48).save(os.path.join(out, 'portrait_xs.png'))


if __name__ == '__main__':
    write(sys.argv[1] if len(sys.argv) > 1 else os.path.join('/tmp', 'u0kit'))
