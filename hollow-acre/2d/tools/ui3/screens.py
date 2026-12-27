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
    p = f'{F}/items/_face0.png'; return Image.open(p).convert('RGBA') if os.path.exists(p) else new(57, 48, '3')
def text(s, x, y, t, c='y', L=TEXT, right=False, sh='7'):
    if right: x -= width(t, L)
    draw(s, x, y, t, C[c], L, sh=C[sh] if sh else None); return x + width(t, L)
def clock(day='Tue 14 Oct', hour='6:40', half='am', w='sun', fear=.12):
    im = nine('panel_small', 192, 68); f = face(); im.alpha_composite(nine('tray', 61, 56), (6, 6)); im.alpha_composite(f.crop((0, 0, 19, 16)).resize((57, 48), 0) if f.size != (57, 48) else f, (8, 7)); hl(im, 'o', 8, 55, 57); box(im, '7', 8, 56, 57, 4); box(im, 'N', 8, 56, max(2, round(57 * fear)), 4); hl(im, 'S', 8, 56, max(2, round(57 * fear)))
    x = text(im, 76, 14, hour, 'y', SIGN); text(im, x + 5, 17, half, 'w'); im.alpha_composite(K['i_' + w], (166, 12)); hl(im, '0', 76, 36, 104); text(im, 76, 43, day, 'x'); return im
def purse(n=1240, f=(.86, .7)):
    im = nine('panel_small', 184, 68); im.alpha_composite(K['i_coin'], (12, 10)); text(im, 172, 11, f'{n:,}', 'J', SIGN, True); im.alpha_composite(bars(142, f), (12, 28)); return im
def goal(w, a, b):
    L = wrap(a + '  ' + b, w - 28); im = nine('panel_small', w, 20 + 16 * len(L)); y = 10
    for i, l in enumerate(L):
        if i == 0: x = text(im, 14, y, a, 'I'); text(im, x + 10, y, l[len(a):].strip(), 'x')
        else: text(im, 14, y, l, 'x')
        y += 16
    return im
BAR = [(TOOL[0], None), (TOOL[1], None), (TOOL[2], None), (TOOL[3], None), (TOOL[4], None), ('seed_turnip', 9), ('bread', 3), ('it_flask', 2), ('wood', 12)]
def pic(q): return item(q) if isinstance(q, str) else q
def hotbar(n, on=1, keys=True, gap=4, water=.6):
    im = new(n * (44 + gap) - gap, 60)
    for i in range(n):
        q = BAR[i] if i < len(BAR) else (None, None); p = pic(q[0]) if q[0] is not None else None; s = full('slot_on' if i == on else 'slot' if q[0] is not None else 'slot_empty', p, q[1]); x = i * (44 + gap); im.alpha_composite(s, (x, 16))
        if keys: draw(im, x + 6, 21, str((i + 1) % 10), C['u' if q[0] is not None and i != on else 'F' if i == on else '4'])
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
    if own: text(im, 76, y + 2, own, '4', sh=None)
    y = max(76, y + 18); hl(im, 'v', 20, y - 6, w - 40); y += 4
    for l in wrap(words, w - 44): text(im, 22, y, l, '1', sh=None); y += 18
    for a, b, c in foot: text(im, 22, y + 8, a, '3', sh=None); text(im, w - 24, y + 8, b, c, right=True, sh=None); y += 18
    return im
SHOP = [('Turnip seeds', 20, 's_turnip'), ('Pumpkin seeds', 45, 's_pumpkin'), ('Lamp oil', 30, 's_oil'), ('Candle', 12, 's_candle'), ('Bread', 15, 'bread'), ('Hay', 8, 'hay'), ('Coal', 10, 'coal'), ('Lumber', 25, 'lumber'), ('Milk', 9, 'milk'), ('Eggs', 6, 'egg'), ('Big can', 1800, 's_can'), ('Basket', 60, 'basket')]
def goods():
    try: D = json.load(open(F + '/dump.json'))['shop']
    except Exception: D = []
    o = [(r['name'], r['price'], 's_' + r['k']) for r in D if r.get('price') and item('s_' + r['k'])]; return o or SHOP
def shelves(cols, rows, cw, on, G, ch=100):
    im = new(cols * cw, rows * ch)
    for r in range(rows):
        for x in range(0, cols * cw, 160): im.alpha_composite(K['shelf'].crop((0, 0, min(160, cols * cw - x), 16)), (x, r * ch + 44))
        for c in range(cols):
            i = r * cols + c
            if i >= len(G): continue
            n, p, k = G[i]; q = item(k) or item({'s_oil': 'it_flask', 's_candle': 'candle'}.get(k, '')); x = c * cw + (cw - 44) // 2; s = full('slot_on' if i == on else 'slot', q); im.alpha_composite(s, (x, r * ch + 1)); t = tag(str(p), p > 1240); im.alpha_composite(t, (c * cw + (cw - t.width) // 2, r * ch + 46)); L = wrap(n, cw - 6)[:2]
            for j, l in enumerate(L): text(im, c * cw + (cw - width(l)) // 2, r * ch + 69 + 14 * j, l, 'J' if i == on else 'x')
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
            g = goal(420, 'His field', 'Water the nine rows before the sun is high.'); s.alpha_composite(g, ((W - 420) // 2, 8)); b = hotbar(9); s.alpha_composite(b, ((W - b.width) // 2, H - 70)); s.alpha_composite(bag_button(), (10, H - 70)); p = prompt('E', 'Caitlyn'); s.alpha_composite(p, (732 - p.width // 2, 214))
        else:
            g = goal(W - 12, 'His field', 'Water the nine rows before the sun is high.'); s.alpha_composite(g, (6, 82)); b = hotbar(8, keys=False, gap=3); s.alpha_composite(b, ((W - b.width) // 2, H - 72)); s.alpha_composite(K['stick'], (14, H - 206)); s.alpha_composite(K['knob'], (14 + 32 + 10, H - 206 + 30)); s.alpha_composite(act(TOOL[1], 'Water'), (W - 76, H - 150)); s.alpha_composite(bag_button(), (W - 74, H - 222))
        return s
    s = dark(s, 140)
    if kind == 'bag':
        w, hh = (W - 10, 640) if ph else (860, 540); x, y = (W - w) // 2, (H - hh) // 2 + 14; t = tabs(0, w=50 if ph else 46, word=None if ph else 'Things'); s.alpha_composite(t, (x + (w - t.width) // 2 if ph else x + 26, y - 29)); s.alpha_composite(nine('panel', w, hh), (x, y)); s.alpha_composite(mark('close', 44 if ph else 28), (x + w - 22, y - 12) if not ph else (x + w - 46, y - 78)); c = 7 if ph else 10; m = money(1240); sheet_ = ('Turnips', 'White, and a little sweet. Pulled this morning from the row by the wall. The one at the end was already out of the ground.')
        if not ph:
            text(s, x + 26, y + 24, 'Twelve pockets more', 'v'); s.alpha_composite(m, (x + 26 + 476 - m.width, y + 20)); s.alpha_composite(bagrows(c, 6, 1, lock=12), (x + 26, y + 46)); hl(s, 'o', x + 26, y + 346, 476); hl(s, '0', x + 26, y + 347, 476); text(s, x + 26, y + 360, 'At hand', 'w'); s.alpha_composite(hotbar(10, -1, True, 4, None), (x + 26, y + 364)); text(s, x + 26, y + 442, 'Drag a thing to where you want it, or press its number.', 'v')
            s.alpha_composite(label('Sort', W=90), (x + 26, y + hh - 54)); s.alpha_composite(label('Put all away', W=130), (x + 122, y + hh - 54)); s.alpha_composite(page(306, 300, item('turnip'), *sheet_, 'You have 12', (('Sells for', '9 coins', '3'), ('Good for', 'stew, June, the hens', '3'))), (x + w - 330, y + 24)); s.alpha_composite(label('Eat one', '_over', 'go', W=148, hh=34), (x + w - 328, y + 334)); s.alpha_composite(label('Drop', W=148, hh=34), (x + w - 174, y + 334)); s.alpha_composite(nine('tray', 304, 92), (x + w - 328, y + 386)); text(s, x + w - 312, y + 400, 'You', 'y', SIGN); text(s, x + w - 40, y + 403, 'a little tired', 'v', right=True); s.alpha_composite(bars(252, (.86, .7)), (x + w - 312, y + 428))
        else:
            text(s, x + 22, y + 22, 'Things', 'y', SIGN); s.alpha_composite(m, (x + w - 24 - m.width, y + 20)); g = bagrows(c, 5, 1, lock=7); s.alpha_composite(g, (x + (w - g.width) // 2, y + 44)); s.alpha_composite(page(w - 36, 210, item('turnip'), *sheet_, 'You have 12'), (x + 18, y + 298)); bw = (w - 48) // 2; s.alpha_composite(label('Eat one', '', 'go', W=bw, hh=46), (x + 20, y + 520)); s.alpha_composite(label('Drop', W=bw, hh=46), (x + 28 + bw, y + 520)); s.alpha_composite(label('Sort', W=bw, hh=46), (x + 20, y + 574)); s.alpha_composite(label('To the hotbar', W=bw, hh=46), (x + 28 + bw, y + 574))
    if kind == 'shop':
        G = goods(); on = 0; n, p, k = G[on]; w, hh = (W - 10, 760) if ph else (900, 570); x, y = (W - w) // 2, (H - hh) // 2 + 10; q = new(w, hh + 14); q.alpha_composite(nine('panel', w, hh), (0, 14)); titled(q, 'Coyle’s General'); s.alpha_composite(q, (x, y - 14)); s.alpha_composite(mark('close', 44 if ph else 28), (x + w - 48, y + 34) if ph else (x + w - 34, y - 12)); m = money(1240); words = 'White, and quick to come up. Everett bought the same every spring, and paid in the same coins.'
        if not ph:
            s.alpha_composite(label('Buy', '_over', W=86), (x + 24, y + 32)); s.alpha_composite(label('Sell', W=86), (x + 114, y + 32)); s.alpha_composite(m, (x + 590 - m.width, y + 40)); s.alpha_composite(nine('tray', 572, 412), (x + 22, y + 72)); s.alpha_composite(shelves(6, 4, 94, on, G), (x + 26, y + 82))
            s.alpha_composite(page(272, 330, item(k), n, words, 'You have 3', (('Packets', '5', '3'), ('Together', f'{5 * p} coins', 'N'))), (x + w - 294, y + 36)); s.alpha_composite(counter(5), (x + w - 217, y + 380)); s.alpha_composite(label(f'Buy for {5 * p}', '', 'go', W=272, hh=44, icon='i_coin'), (x + w - 294, y + 420)); text(s, x + 26, y + hh - 50, '“Mind the step, it’s been loose since he left.”', 'w'); s.alpha_composite(label('Leave', W=100, hh=34), (x + w - 122, y + hh - 56))
        else:
            s.alpha_composite(label('Buy', '_over', W=84, hh=44), (x + 18, y + 34)); s.alpha_composite(label('Sell', W=84, hh=44), (x + 108, y + 34)); s.alpha_composite(m, (x + w - 58 - m.width, y + 48)); s.alpha_composite(nine('tray', w - 34, 412), (x + 17, y + 88)); s.alpha_composite(shelves(4, 4, 84, on, G), (x + (w - 336) // 2, y + 98))
            s.alpha_composite(page(w - 34, 150, item(k), n, words, 'You have 3'), (x + 17, y + 508)); s.alpha_composite(counter(5, 46, 40), (x + 18, y + 674)); s.alpha_composite(label(f'Buy for {5 * p}', '', 'go', W=w - 182, hh=46, icon='i_coin'), (x + 164, y + 674)); 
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
