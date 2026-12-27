"""The whole kit on one sheet, 1x and 3x, and the numbered pieces for the critics.   python3 sheet.py <out folder> [<judge folder>]"""
import sys, os
import icons
from kit import *
from kit import h as hl
from letters import wrap, TEXT, SIGN
def put(s, im, x, y): s.alpha_composite(im, (x, y)); return x + im.width
def label(w, st='', kind='button', hh=30, W=None, icon=None):
    """a button with its word"""
    ww = W or max(48, width(w) + 28 + (22 if icon else 0)); cut = sum(map(ord, w)) % 3; n = kind + st + (str(cut + 1) if cut else ''); im = nine(n if n in K else kind + st, ww, hh); c = {'_off': 'u', '_down': 'v'}.get(st, 'y'); x = (ww - width(w) - (20 if icon else 0)) // 2; y = (hh - 5 - 10) // 2 + (2 if st == '_down' else 0)
    if icon: im.alpha_composite(K[icon], (x, y - 3)); x += 20
    draw(im, x, y, w, C[c], sh=None if st == '_off' else C['m' if kind == 'go' else '1']); return im
def titled(im, s, kind='title', y=0, x=None, pad=30):
    w = max(110, width(s, SIGN) + 2 * pad); p = nine(kind, w, 40); draw(p, (w - width(s, SIGN)) // 2, 13, s, C['y'], SIGN, sh=C['a' if kind == 'title' else '1']); im.alpha_composite(p, ((im.width - w) // 2 if x is None else x, y)); return im
def talk(w, hh, who, text, choices=(), hot=0, bust=None):
    im = new(w, hh + 14); im.alpha_composite(nine('panel', w, hh), (0, 14)); titled(im, who, 'name', 0, 34, 24); y = 52; x0 = 24
    if bust: im.alpha_composite(bust, (w - bust.width - 22, 14 + hh - bust.height - 9))
    r = w - x0 - 24 - (bust.width + 12 if bust else 0)
    for l in wrap(text, r): draw(im, x0, y, l, C['y'], sh=C['7']); y += 17
    y = hh + 14 - 22 - 34 * len(choices)
    for i, c in enumerate(choices):
        b = nine('lit' if i == hot else 'button' + ('2' if i % 2 else ''), r, 30); draw(b, 30, 8, c, C['y'], sh=C['1']); im.alpha_composite(b, (x0, y))
        if i == hot: im.alpha_composite(K['i_next'], (x0 + 11, y + 9))
        y += 34
    if not choices: im.alpha_composite(K['i_next'], (x0 + r - 14, hh + 14 - 28))
    return im
def rim(im, x, y, t):
    """a number that stands over a picture: cream in a dark edge, two pixels clear of the slot's corner"""
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1): draw(im, x + dx, y + dy, t, C['o'])
    draw(im, x, y, t, C['y'])
def full(slot_, pic, n=None, key=None):
    im = K[slot_].copy()
    if pic is not None: im.alpha_composite(pic, ((44 - pic.width) // 2, (44 - pic.height) // 2))
    if key is not None: rim(im, 6, 6, key) if pic is not None else draw(im, 6, 6, key, C['4'])
    if n is not None: s = str(n); rim(im, 38 - width(s), 28, s)
    return im
def key(s, hh=22):
    """a key's cap beside words: as tall as the words need"""
    w = max(22, width(s) + 12); im = new(w, hh); q = K['key_E'] if s == 'E' else None; box(im, 'o', 1, 0, w - 2, hh); box(im, 'o', 0, 1, w, hh - 2); box(im, 'v', 1, 1, w - 2, hh - 2); box(im, 'u', 1, hh - 4, w - 2, 3)
    box(im, 'x', 2, 1, w - 4, hh - 6); hl(im, 'y', 2, 1, w - 4); hl(im, 'w', 2, hh - 6, w - 4); draw(im, (w - width(s)) // 2, 4, s, C['1']); return im
def prompt(k, s):
    q = key(k); w = q.width + width(s) + 30; im = nine('panel_small', w, 38); im.alpha_composite(q, (9, 8)); draw(im, 18 + q.width, 12, s, C['y']); return im
def letter(w, hh, head, body, sign):
    im = nine('sheet', w, hh); draw(im, 26, 24, head, C['N'], SIGN); y = 50
    for l in wrap(body, w - 52): draw(im, 26, y, l, C['1']); y += 18
    im.alpha_composite(nine_fold(w - 8), (4, y + 1)); K.get('sign_' + sign.lower()) is not None and im.alpha_composite(K['sign_' + sign.lower()], (w - 104, hh - 52)); return im
def nine_fold(w): im = new(w, 3); [im.paste(K['fold'], (x, 0)) for x in range(0, w, 96)]; return im
def tabs(on=0, names=('t_bag', 't_people', 't_map', 't_day', 't_book', 't_two', 't_set'), w=44, word=None):
    im = new(len(names) * (w + 2) + (width(word) + 6 if word else 0), 40); x = 0
    for i, n in enumerate(names):
        ww = w + (width(word) + 6 if word and i == on else 0); t = nine('tab_on' if i == on else 'tab', ww, 40); t.alpha_composite(K['i_' + n], ((w - 22) // 2, 5 if i == on else 8)); word and i == on and draw(t, (w - 22) // 2 + 27, 11, word, C['1']); im.alpha_composite(t, (x, 0)); x += ww + 2
    return im
def bars(w, f=(.8, .55)):
    im = new(w + 18, 34)
    for i, (k, ic) in enumerate((('red', 'heart'), ('straw', 'loaf'))): im.alpha_composite(K['i_' + ic], (0, i * 17)); im.alpha_composite(bar(w, k, f[i]), (18, i * 17 + 1))
    return im
def pieces(tools):
    p = panel_demo = nine('panel', 240, 150); q = new(240, 164); q.alpha_composite(p, (0, 14)); titled(q, 'Coyle’s Store')
    sl = new(190, 44); [sl.alpha_composite(i, (x, 0)) for x, i in zip((0, 48, 96, 144), (full('slot', K['g_pack'], 7, '1'), full('slot_on', tools[1]), K['slot_empty'], K['slot_locked']))]
    bt = new(330, 66); x = 0
    for st, a, b in (('', 'Leave', 'Buy'), ('_over', 'Leave', 'Buy'), ('_down', 'Leave', 'Buy'), ('_off', 'Leave', 'Buy')): bt.alpha_composite(label(a, st, W=76), (x, 0)); bt.alpha_composite(label(b, st, 'go', W=76), (x, 35)); x += 82
    br = new(250, 60)
    for i, (k, f, ic) in enumerate((('red', .8, 'heart'), ('straw', .55, 'loaf'), ('lamp', .35, 'flame'), ('blue', .65, 'drop'))): x, y = 126 * (i % 2), 24 * (i // 2); br.alpha_composite(K['i_' + ic], (x, y)); br.alpha_composite(bar(100, k, f), (x + 19, y + 1))
    mk = new(250, 64); x = 0
    for k in ('close', 'left', 'right', 'up', 'down', 'more', 'less'): mk.alpha_composite(K[k], (x, 0)); x += 31
    mk.alpha_composite(K['tick'], (0, 36)); mk.alpha_composite(K['tick_on'], (28, 36)); mk.alpha_composite(K['slider'], (60, 36)); mk.alpha_composite(K['scroll'], (225, 0))
    ky = new(230, 66); x = 0
    for k in ('E', 'Esc', 'Space'): ky.alpha_composite(K['key_' + k], (x, 0)); x += K['key_' + k].width + 6
    ky.alpha_composite(prompt('E', 'Take the lamp'), (0, 28)); ky.alpha_composite(K['i_arrow'], (170, 34)); ky.alpha_composite(K['i_hand'], (196, 32))
    ic = new(330, 48); x = 0
    for k in ('coin', 'day', 'sun', 'cloud', 'rain', 'storm', 'fog', 'moon', 'heart', 'heart_half', 'heart_empty', 'flame', 'drop', 'loaf', 'candle', 'lock'): ic.alpha_composite(K['i_' + k], (x, 0)); x += 20
    x = 0
    for k in ('t_bag', 't_people', 't_map', 't_day', 't_book', 't_two', 't_set'): ic.alpha_composite(K['i_' + k], (x, 24)); x += 28
    lt = new(330, 74); draw(lt, 2, 4, 'The Order Book  14 October', C['y'], SIGN); draw(lt, 2, 30, 'Seed potatoes ×12, 48 coins. “The gate was open.”', C['y']); draw(lt, 2, 48, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ 0123456789', C['x'])
    tc = new(190, 116); tc.alpha_composite(K['stick'], (0, 0)); tc.alpha_composite(K['knob'], (32, 32)); a = act(); tc.alpha_composite(a, (126, 50))
    return [('panel', 'The large panel with its title board: the frame of every counter, the bag and the talk box.', q), ('small', 'The small panel: clock, goal, prompts, words over a thing.', nine('panel_small', 150, 54)),
            ('slots', 'Slots: one with goods and their number, the chosen one, an empty one, one that is still locked.', sl), ('buttons', 'Buttons, plain and the one that does the thing: at rest, under the pointer, pressed, not possible now.', bt),
            ('tabs', 'The bag’s tabs, the first one open: things, people, map, calendar, order book, playing together, settings.', tabs(0)), ('bars', 'Bars: body, strength, lamp oil, water.', br),
            ('marks', 'Close, arrows, more and less; the box to tick; a slider; a scroll bar.', mk), ('keys', 'Keys to press, a prompt in play, the pointer and the hand it becomes over a button.', ky),
            ('letter', 'A letter somebody left.', letter(230, 176, 'Neighbour,', 'The gate was open again this morning. I closed it. I would like to know who opens it.', 'Agnes')),
            ('talk', 'The talk box with a name board and two answers.', talk(400, 150, 'Caitlyn', '“You came back, then. I kept his account open.”', ('“Let me see the shelves.”', '“Just passing.”'))),
            ('icons', 'Small pictures: coin, day, weather, hearts, flame, water, bread, candle, lock; the seven tabs.', ic), ('letters', 'The two letters: one for titles, one for reading.', lt), ('touch', 'For the thumb on a phone: the stick with its knob, the act button.', tc)]
def act(pic=None, word='Use'):
    a = K['act'].copy(); p = pic or K['i_press']; a.alpha_composite(p, ((64 - p.width) // 2, 20 - p.height // 2 + 1)); draw(a, (64 - width(word)) // 2, 39, word, C['y'], sh=C['m']); return a
def tools():
    s = os.path.join(sys.argv[1], 'tools', 'icon32_%s_new.png'); return [Image.open(s % k).convert('RGBA') for k in ('hoe', 'can', 'axe', 'pick', 'rod')]   # (the five new tool pictures, drawn elsewhere)
if __name__ == '__main__':
    out = sys.argv[1]; Q = pieces(tools()); D = dict((n, i) for n, _, i in Q); W, H = 660, 640; s = new(W, H); s.paste(C['9'], (0, 0, W, H)); box(s, '8', 0, 0, W, 26); draw(s, 10, 7, 'Hollow Acre: what lies on the screen', C['y'], SIGN)
    for n, x, y in (('panel', 10, 34), ('talk', 254, 34), ('letter', 10, 206), ('small', 254, 206), ('slots', 414, 210), ('tabs', 254, 264), ('buttons', 254, 312), ('letters', 254, 386), ('bars', 10, 394), ('marks', 10, 460), ('keys', 262, 466), ('icons', 262, 540), ('touch', 10, 520)): put(s, D[n], x, y)
    s.save(out + '/kit.png'); s.resize((W * 3, H * 3), 0).save(out + '/kit_3x.png')
    if len(sys.argv) > 2:
        j = sys.argv[2]; os.makedirs(j, exist_ok=True); b = []
        for i, (n, t, im) in enumerate(Q, 1):
            f = new(im.width + 16, im.height + 16); f.paste(C['0'] if n not in ('touch', 'small', 'keys') else (74, 84, 58, 255), (0, 0) + f.size); f.alpha_composite(im, (8, 8)); f.save(f'{j}/{i:02d}_1x.png'); f.resize((f.width * 4, f.height * 4), 0).save(f'{j}/{i:02d}_4x.png'); b.append(f'{i:02d}  {t}')
        open(j + '/brief.txt', 'w').write('Pieces of the screen of a 2D pixel farming game with something wrong in it: a valley in October, old wood, paper, iron, a lamp. Each piece at 1x (as it stands on the screen) and 4x.\n' + '\n'.join(b) + '\n')
