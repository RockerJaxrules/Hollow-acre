"""Three screens (play, the bag, a shop) laid with the kit over real pictures of the game.   python3 screens.py <folder with shots/ and items/> <d|p>
Desktop 1280x720 at one screen pixel a kit pixel; phone 390x844, the picture as a phone with three pixels a point shows it (1170x2532, the kit three times)."""
import sys, os, json
import icons
from kit import *
from sheet import *
from letters import wrap, TEXT, SIGN
F = sys.argv[1]; WHAT = sys.argv[2]; TOOL = tools()
def item(k):
    p = f'{F}/items/{k}.png'
    if not os.path.exists(p): return None
    im = Image.open(p).convert('RGBA'); b = im.getbbox(); im = im.crop(b) if b else im
    if max(im.size) > 36: r = 36 / max(im.size); im = im.resize((max(1, round(im.width * r)), max(1, round(im.height * r))), Image.BOX if max(im.size) <= 80 else Image.LANCZOS)
    return im
def face():
    """the head of the figure that walks the valley, twice as large, its steps cut finer (skin3.js does the same on the page)"""
    im = Image.open(f'{F}/items/_you.png').convert('RGBA').crop((9, 13, 38, 41)); p = im.load(); W, H = im.size; o = Image.new('RGBA', (W * 2, H * 2)); q = o.load(); g = lambda x, y: p[min(max(x, 0), W - 1), min(max(y, 0), H - 1)]
    for y in range(H):
        for x in range(W):
            e, b, d, f, h_ = g(x, y), g(x, y - 1), g(x - 1, y), g(x + 1, y), g(x, y + 1); r = [d if d == b else e, f if b == f else e, d if d == h_ else e, f if h_ == f else e] if b != h_ and d != f else [e] * 4
            for i, c in enumerate(r): q[2 * x + (i & 1), 2 * y + (i >> 1)] = c
    return o
def text(s, x, y, t, c='y', L=TEXT, right=False, sh='7'):
    if right: x -= width(t, L)
    draw(s, x, y, t, C[c], L, sh=C[sh] if sh else None); return x + width(t, L)
def clock(day='Tue 14 Oct', hour='6:40', half='am', w='sun', fear=.12):
    im = nine('panel_small', 196, 72); im.alpha_composite(nine('tray', 60, 60), (6, 6)); box(im, '2', 7, 7, 58, 51); im.alpha_composite(face().crop((0, 4, 58, 55)), (7, 7)); hl(im, 'o', 7, 58, 58); box(im, '7', 7, 59, 58, 6); n = max(2, round(58 * fear)); box(im, 'N', 7, 60, n, 4); hl(im, 'S', 7, 60, n)
    x = text(im, 78, 17, hour, 'y', SIGN); text(im, x + 5, 20, half, 'w'); im.alpha_composite(K['i_' + w], (170, 15)); hl(im, '0', 78, 38, 106); text(im, 78, 46, day, 'x'); return im
def purse(n=1240, f=(.86, .7)):
    im = nine('panel_small', 184, 72); im.alpha_composite(K['i_coin'], (12, 11)); text(im, 172, 12, f'{n:,}', 'J', SIGN, True); im.alpha_composite(bars(142, f), (12, 31)); return im
def goal(w, a, b):
    L = wrap(a + '  ' + b, w - 28); im = nine('panel_small', w, 20 + 16 * len(L)); y = 10
    for i, l in enumerate(L):
        if i == 0: x = text(im, 14, y, a, 'I'); text(im, x + 10, y, l[len(a):].strip(), 'x')
        else: text(im, 14, y, l, 'x')
        y += 16
    return im
BAR = [(TOOL[0], None), (TOOL[1], None), (TOOL[2], None), (TOOL[3], None), (TOOL[4], None), ('seed_turnip', 9), ('bread', 3), ('it_flask', 2), ('wood', 12), ('stone', 24), ('milk', 2), ('it_flask', 1)]
def pic(q): return item(q) if isinstance(q, str) else q
def hotbar(n, on=1, keys=True, gap=4, water=.6):
    im = new(n * (44 + gap) - gap, 60)
    for i in range(n):
        q = BAR[i] if i < len(BAR) else (None, None); p = pic(q[0]) if q[0] is not None else None; s = full('slot_on' if i == on else 'slot' if q[0] is not None else 'slot_empty', p, q[1], '1234567890-='[i] if keys else None); x = i * (44 + gap); im.alpha_composite(s, (x, 16))
        if i == on and water is not None: im.alpha_composite(bar(44, 'blue', water), (x, 0))
    return im
def bag_button(w='Bag'):
    im = nine('button', 60, 60); im.alpha_composite(K['i_t_bag'], (19, 8)); text(im, (60 - width(w)) // 2, 36, w, 'y', sh='1'); return im
def dark(bg, a=150): return Image.alpha_composite(bg, Image.new('RGBA', bg.size, (14, 9, 10, a)))
BAGK = [(TOOL[4], None), ('turnip', 12), ('pumpkin', 2), ('corn', 6), ('egg', 6), ('milk', 2), ('wood', 38), ('stone', 24), ('coal', 9), ('hay', 14), ('fish', 1), ('bread', 3), ('apple', 5), ('candle', 4), ('it_flask', 2), ('lumber', 11), ('basket', 1), ('stew', 1)]
def bagrows(cols, rows, on, gap=4, items=BAGK, lock=0):
    im = new(cols * (44 + gap) - gap, rows * (44 + gap) - gap); q = [b for b in items if pic(b[0]) is not None] if items else []
    for i in range(cols * rows):
        b = q[i] if i < len(q) else (None, None); s = full('slot_on' if i == on else 'slot' if b[0] is not None else 'slot_locked' if i >= cols * rows - lock else 'slot_empty', pic(b[0]) if b[0] is not None else None, b[1]); im.alpha_composite(s, ((i % cols) * (44 + gap), (i // cols) * (44 + gap)))
    return im
def page(w, hh, p, name, words, own=None, foot=()):
    """a page of the ledger: what the chosen thing is"""
    im = nine('sheet', w, hh); im.alpha_composite(full('slot', p), (20, 20)); y = 24
    for l in wrap(name, w - 92, SIGN): text(im, 76, y, l, 'N', SIGN, sh=None); y += 18
    if own: text(im, 76, y + 2, own, '2', sh=None)
    y = max(76, y + 18); hl(im, 'v', 20, y - 6, w - 40); y += 4
    for l in wrap(words, w - 44): text(im, 22, y, l, '1', sh=None); y += 18
    for a, b, c in foot: text(im, 22, y + 8, a, '2', sh=None); text(im, w - 24, y + 8, b, c, right=True, sh=None); y += 18
    return im
SHOP = [('Turnip seeds', 20, 's_turnip'), ('Pumpkin seeds', 45, 's_pumpkin'), ('Lamp oil', 30, 's_oil'), ('Candle', 12, 's_candle'), ('Bread', 15, 'bread'), ('Hay', 8, 'hay'), ('Coal', 10, 'coal'), ('Lumber', 25, 'lumber'), ('Milk', 9, 'milk'), ('Eggs', 6, 'egg'), ('Big can', 1800, 's_can'), ('Basket', 60, 'basket')]
def goods():
    try: D = json.load(open(F + '/dump.json'))['shop']
    except Exception: D = []
    o = [(r['name'], r['price'], 's_' + r['k']) for r in D if r.get('price') and item('s_' + r['k'])]; return o or SHOP
def shelves(cols, cw, on, G, ch=100, L=TEXT):
    """rows of goods; a shelf only where something stands. The number in a packet is on the slot, not in the name"""
    rows = -(-len(G) // cols); im = new(cols * cw, rows * ch); big = L is SIGN
    for r in range(rows):
        for x in range(0, cols * cw, 160): im.alpha_composite(K['shelf'].crop((0, 0, min(160, cols * cw - x), 16)), (x, r * ch + 44))
    for i, (n, p, k) in enumerate(G):
        n, _, num = n.partition(' ×'); q = {'s_pack': K['g_pack'], 's_can': icons.recolour(TOOL[1])}.get(k) or item(k); c, r = i % cols, i // cols; x = c * cw + (cw - 44) // 2; s = full('slot_on' if i == on else 'slot', q); num and rim(s, 38 - width('×' + num), 28, '×' + num); im.alpha_composite(s, (x, r * ch + 1))
        t = tag(str(p), p > 1240, L); im.alpha_composite(t, (c * cw + (cw - t.width) // 2, r * ch + 46))
        for j, l in enumerate(wrap(n, cw - 6, L)[:2]): text(im, c * cw + (cw - width(l, L)) // 2, r * ch + (74 if big else 69) + (17 if big else 14) * j, l, 'J' if i == on else 'x', L)
    return im
def counter(n, b=28, w=54):
    im = new(2 * b + w + 8, b); im.alpha_composite(mark('less', b), (0, 0)); im.alpha_composite(mark('more', b), (b + w + 8, 0)); im.alpha_composite(nine('tray', w, b), (b + 4, 0)); text(im, b + 4 + (w - width(str(n), SIGN)) // 2, b // 2 - 6, str(n), 'y', SIGN); return im
def money(n, c='J'):
    im = new(24 + width(f'{n:,}', SIGN), 18); im.alpha_composite(K['i_coin'], (0, 1)); text(im, 21, 2, f'{n:,}', c, SIGN); return im
def cover(a, b):
    from PIL import ImageChops
    d = ImageChops.difference(a.convert('RGB'), b.convert('RGB')).convert('L').point(lambda v: 255 if v else 0); return 100 * sum(d.histogram()[255:]) / (a.width * a.height)

def scene(kind, W, H, bg):
    ph = W < 600; s = bg.copy()
    if kind == 'play':
        s.alpha_composite(clock(), (6, 8)); s.alpha_composite(purse(), (W - 190, 8))
        if not ph:
            g = goal(420, 'His field', 'Water the nine rows before the sun is high.'); s.alpha_composite(g, ((W - 420) // 2, 8)); b = hotbar(12); s.alpha_composite(b, ((W - b.width) // 2, H - 70)); s.alpha_composite(bag_button(), (10, H - 70)); p = prompt('E', 'Caitlyn'); s.alpha_composite(p, (732 - p.width // 2, 214))
        else:
            g = goal(W - 12, 'His field', 'Water the nine rows before the sun is high.'); s.alpha_composite(g, (6, 86)); b = hotbar(8, keys=False, gap=3); s.alpha_composite(b, ((W - b.width) // 2, H - 72)); s.alpha_composite(K['stick'], (14, H - 206)); s.alpha_composite(K['knob'], (14 + 32 + 10, H - 206 + 32)); s.alpha_composite(act(TOOL[1], 'Water'), (W - 76, H - 150)); s.alpha_composite(bag_button(), (W - 74, H - 222))
        return s
    s = dark(s, 140); m = money(1240); cb = 44 if ph else 32
    def close(x, y, w): s.alpha_composite(mark('close', cb), (x + w - (39 if ph else 22), y - (14 if ph else 10)))      # one place on every window: on its top right corner
    if kind == 'bag':
        words = 'White, and a little sweet. Pulled this morning from the row by the wall. The one at the end was already out of the ground.'; B = [(k, n) for k, n in BAGK if not isinstance(k, str) or item(k)]
        if not ph:
            w, hh = 900, 404; x, y = (W - w) // 2, (H - hh) // 2 + 14; s.alpha_composite(tabs(0, w=46, word='Things'), (x + 26, y - 35)); s.alpha_composite(nine('panel', w, hh), (x, y)); close(x, y, w); X = x + 24
            text(s, X, y + 28, 'At hand', 'w'); s.alpha_composite(hotbar(12, 5, True, 4, None), (X, y + 30)); text(s, X, y + 106, 'In the pack', 'w'); s.alpha_composite(bagrows(12, 2, -1, lock=12, items=B[1:13]), (X, y + 126)); s.alpha_composite(nine('tray', 572, 76), (X, y + 236)); text(s, X + 16, y + 250, 'You', 'y', SIGN); text(s, X + 16, y + 274, 'a little tired', 'w'); s.alpha_composite(bars(252, (.86, .7)), (X + 130, y + 257)); s.alpha_composite(m, (X + 556 - m.width, y + 265))
            s.alpha_composite(label('Sort', W=90, hh=34), (X, y + 340)); s.alpha_composite(label('Put all away', W=130, hh=34), (X + 98, y + 340)); s.alpha_composite(page(262, 290, item('turnip'), 'Turnips', words, 'You have 12', (('Sells for', '9 coins', '2'),)), (x + w - 284, y + 28)); s.alpha_composite(label('Eat one', '', 'go', W=127, hh=34), (x + w - 284, y + 340)); s.alpha_composite(label('Drop', W=127, hh=34), (x + w - 149, y + 340))
        else:
            w, hh = W - 10, 640; x, y = 5, (H - hh) // 2 + 14; t = tabs(0, w=46); s.alpha_composite(t, (x + 2, y - 35)); s.alpha_composite(nine('panel', w, hh), (x, y)); close(x, y, w)
            text(s, x + 22, y + 26, 'Things', 'y', SIGN); s.alpha_composite(m, (x + w - 50 - m.width, y + 24)); g = bagrows(7, 5, 5, lock=11, items=BAR + B[6:14]); s.alpha_composite(g, (x + (w - g.width) // 2, y + 52)); s.alpha_composite(page(w - 36, 176, item('turnip'), 'Turnips', words, 'You have 12'), (x + 18, y + 306)); bw = (w - 48) // 2
            for i, (q, k) in enumerate((('Eat one', 'go'), ('Drop', 'button'), ('Sort', 'button'), ('Put all away', 'button'))): s.alpha_composite(label(q, '', k, W=bw, hh=46), (x + 20 + (bw + 8) * (i % 2), y + 520 + 54 * (i // 2)))
    if kind == 'shop':
        G = goods(); n, p, k = G[0]; words = 'White, and quick to come up. Everett bought the same every spring, and paid in the same coins.'; w, hh = (W - 10, 760) if ph else (900, 500); x, y = (W - w) // 2, (H - hh) // 2 + 10; q = new(w, hh + 16); q.alpha_composite(nine('panel', w, hh), (0, 16)); titled(q, 'Coyle’s General'); s.alpha_composite(q, (x, y - 16)); close(x, y, w)
        def two(tx, ty, a, b):
            for i, t in enumerate(('Buy', 'Sell')): e = nine('tab' if i else 'tab_on', a, b); draw(e, (a - width(t)) // 2, b // 2 - (4 if i else 7), t, C['w' if i else '1']); s.alpha_composite(e, (tx + i * (a + 2), ty))
        nm = n.partition(' ×')[0]
        if not ph:
            two(x + 32, y + 32, 86, 34); s.alpha_composite(m, (x + 590 - m.width, y + 40)); s.alpha_composite(nine('tray', 574, 406), (x + 22, y + 66)); s.alpha_composite(shelves(5, 112, 0, G, 128, SIGN), (x + 29, y + 78))
            s.alpha_composite(page(268, 196, item(k), nm, words, 'You have 3', (('Packets of 3', '5', '2'), ('Together', f'{5 * p} coins', 'N'))), (x + w - 292, y + 40)); s.alpha_composite(counter(5, 32), (x + w - 220, y + 252)); s.alpha_composite(label(f'Buy for {5 * p}', '', 'go', W=268, hh=44, icon='i_coin'), (x + w - 292, y + 296))
            for i, l in enumerate(wrap('“Fair prices. Weird hours. Don’t ask about the hours.”', 250)): text(s, x + w - 286, y + 362 + 18 * i, l, 'w')
        else:
            two(x + 24, y + 38, 84, 44); s.alpha_composite(m, (x + w - 24 - m.width, y + 52)); s.alpha_composite(nine('tray', w - 34, 412), (x + 17, y + 82)); s.alpha_composite(shelves(4, 84, 0, G), (x + (w - 336) // 2, y + 92))
            s.alpha_composite(page(w - 34, 156, item(k), nm, words, 'You have 3'), (x + 17, y + 504)); s.alpha_composite(counter(5, 46, 40), (x + 18, y + 676)); s.alpha_composite(label(f'Buy for {5 * p}', '', 'go', W=w - 182, hh=46, icon='i_coin'), (x + 164, y + 676))
    return s
if WHAT == 'd':
    bg = Image.open(sys.argv[3] if len(sys.argv) > 3 else F + '/bg_d.png').convert('RGBA'); o = [scene(k, 1280, 720, bg) for k in ('play', 'bag', 'shop')]; s = new(1280, 720 * 3 + 16, 'o')
    for i, im in enumerate(o): s.paste(im, (0, i * 728)); im.convert('RGB').save(f'{F}/scr_d_{("play", "bag", "shop")[i]}.png')
    s.convert('RGB').save(F + '/screens_desk.png'); print('covers in play %.1f %%' % cover(o[0], bg))
else:
    big = Image.open(sys.argv[3] if len(sys.argv) > 3 else F + '/bg_p.png').convert('RGBA').resize((1170, 2532), 0); s = new(1170 * 3 + 48, 2532, 'o')
    for i, k in enumerate(('play', 'bag', 'shop')):
        z = Image.new('RGBA', (390, 844), (255, 0, 255, 255)); a = Image.new('RGBA', (390, 844), (0, 0, 0, 255)); b = Image.new('RGBA', (390, 844), (255, 255, 255, 255)); ra, rb = scene(k, 390, 844, a), scene(k, 390, 844, b)   # the skin's own see-through, taken from two grounds, so that the world keeps its fine pixels
        import numpy as np
        A, B = np.asarray(ra).astype(float)[..., :3], np.asarray(rb).astype(float)[..., :3]; al = 1 - (B - A).mean(-1) / 255; al = np.clip(al, 0, 1); col = np.where(al[..., None] > 0, A / np.maximum(al[..., None], 1e-6), 0); L = Image.fromarray(np.dstack([np.clip(col, 0, 255), al * 255]).astype('uint8')).resize((1170, 2532), 0); im = Image.alpha_composite(big, L); s.paste(im, (i * 1194, 0)); im.convert('RGB').save(f'{F}/scr_p_{k}.png')
        if k == 'play': print('covers in play %.1f %%' % (100 * (al > .3).mean()))
    s.convert('RGB').save(F + '/screens_phone_3x.png'); s.resize((s.width // 3, 844), Image.LANCZOS).convert('RGB').save(F + '/screens_phone.png')
