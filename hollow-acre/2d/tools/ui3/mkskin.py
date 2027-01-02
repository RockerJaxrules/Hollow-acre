"""The kit as the page wants it: src/skin3art.js, every piece as a picture at 1x and the three letters as TrueType.   cd tools/ui3; python3 mkskin.py <folder with tools/icon32_can_new.png>
TEXT 'Acre Text' 16 px (capitals 10); BIG 'Acre Big' 20 px (the same letter one step up, capitals 12); SIGN 'Acre Sign' 20 px (capitals 13). One pixel of a letter is one kit pixel at just these sizes."""
import sys, os, io, json, base64
from PIL import Image
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
import icons
from kit import *
from letters import TEXT, SIGN, rows
D = '/'.join
X = {'=': D(['.'] * 4) + '/######/......*2/######', '[': '####/##..*11/####', ']': '####/..##*11/####', '>': './##...../.##..../..##.../...##../....##./...##../..##.../.##..../##.....', '<': './....##/...##./..##../.##.../##..../.##.../..##../...##./....##',
     '|': '##*13', '*': '...#.../#..#..#/.#.#.#./..###../.#.#.#./#..#..#/...#...', '$': '...#.../.#####./##.#.##/##.#.../.#####./...#.##*2/##.#.##/.#####./...#...', '_': D(['.'] * 11) + '/#######', '~': D(['.'] * 4) + '/.##..#/#..##.', '\\\\': '#..../##.../.#.../.##../..#../..##./...#./...##/....#*2',
     '✓': './......##/.....##./.....##./....##../....##../##.##.../.####.../..##....', '✕': './##...##/.##.##./..###../..###../.##.##./##...##', '✔': './......##/.....##./.....##./....##../....##../##.##.../.####.../..##....',
     '♥': './.##.##./#######*3/.#####./..###../...#...', '♡': './.##.##./#..#..#/#.....#*2/.#...#./..#.#../...#...', '★': './....#..../....#..../...###.../#########/.#######./..#####../..##.##../.##...##.', '☆': './....#..../...#.#.../####.####/.#.....#./..#...#../..#.#.#../.##...##.',
     '→': D(['.'] * 2) + '/.....#../.....##./########/########/.....##./.....#..', '←': D(['.'] * 2) + '/..#...../.##...../########/########/.##...../..#.....', '↑': './..##../.####./######/..##..*5', '↓': './..##..*5/######/.####./..##..', '▲': D(['.'] * 3) + '/...#.../..###../.#####./#######', '▼': D(['.'] * 3) + '/#######/.#####./..###../...#...',
     '▶': './#..../##.../###../####./###../##.../#....', '◀': './....#/...##/..###/.####/..###/...##/....#', '•': D(['.'] * 4) + '/.##./####/####/.##.', '›': D(['.'] * 3) + '/#../##./.##/##./#..', '−': D(['.'] * 5) + '/######', '°': '.##./#..#/#..#/.##.', '♪': '...###/...#.#/...#.#/...#../...#../.###../####../.##...',
     '♫': '.######/.#....#/.######/.#....#/.#....#/##...##/##...##', '§': '.####./##..../.###../##.##./.###../...##./####..', '@': '..#####../.##...##./##.###.##/##.#.#.##/##.####../.##....../..#####..', '\xa0': '...'}
T = dict(TEXT); T.update({k.replace('\\\\', '\\'): rows(v) for k, v in X.items()}); T['é'] = [('...##' + '.' * 9)[:len(TEXT['e'][0])], ('..##.' + '.' * 9)[:len(TEXT['e'][0])]] + list(TEXT['e'])[2:]
def even(R): w = max(map(len, R)); return [r.ljust(w, '.') for r in R]
def taller(R, at=(2, 6)):
    o = []
    for i, r in enumerate(R): o += [r] * (2 if i in at else 1)
    return o
def down(R, n): return ['.' * len(R[0])] * n + list(R)
T = {k: even(v) for k, v in T.items()}; BIG = {k: taller(v + [('.' * len(v[0]))] * max(0, 7 - len(v))) for k, v in T.items()}
SG = {k: even(down(v, 3)) for k, v in T.items()}; SG.update({k: even(v) for k, v in SIGN.items()})
def font(fam, G, cap, em):
    """every pixel a square, 100 units; an em of so many pixels that the size in CSS is whole"""
    U = 100; order = ['.notdef'] + ['u%04X' % ord(c) for c in G]; fb = FontBuilder(em * U, isTTF=True); fb.setupGlyphOrder(order); fb.setupCharacterMap({ord(c): 'u%04X' % ord(c) for c in G}); gl, adv = {}, {}
    p = TTGlyphPen(None); gl['.notdef'] = p.glyph(); adv['.notdef'] = (500, 0)
    for c, R in G.items():
        p = TTGlyphPen(None); w = len(R[0])
        for y, r in enumerate(R):
            x = 0
            while x < w:
                if r[x] != '#': x += 1; continue
                e = x
                while e < w and r[e] == '#': e += 1
                t = (cap - y) * U; b = t - U; p.moveTo((x * U, b)); p.lineTo((x * U, t)); p.lineTo((e * U, t)); p.lineTo((e * U, b)); p.closePath(); x = e
        gl['u%04X' % ord(c)] = p.glyph(); adv['u%04X' % ord(c)] = ((w + 1) * U, 0)
    fb.setupGlyf(gl); fb.setupHorizontalMetrics(adv); a = (cap + (em - cap) // 2) * U; fb.setupHorizontalHeader(ascent=a, descent=a - em * U); fb.setupNameTable({'familyName': fam, 'styleName': 'Regular', 'copyright': 'Hollow Acre, drawn for the game'})
    fb.setupOS2(sTypoAscender=a, sTypoDescender=a - em * U, sTypoLineGap=0, usWinAscent=a, usWinDescent=em * U - a, fsSelection=0x40 | 0x80); fb.setupPost(); b = io.BytesIO(); fb.save(b); return base64.b64encode(b.getvalue()).decode()
def png(im): b = io.BytesIO(); im.save(b, 'PNG', optimize=True); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
def tagged():
    im = new(48, 20); box(im, 'o', 1, 0, 46, 20); box(im, 'o', 0, 1, 48, 18); box(im, 'x', 1, 1, 46, 18); h(im, 'y', 1, 1, 46); h(im, 'v', 1, 18, 46); v(im, 'w', 46, 2, 16); return im
def penny(): return grid('..ooo..\n.ottso.\notssrqo\nossrsqo\nosrssqo\n.osrqo.\n..ooo..')
def cap(): im = new(24, 22); box(im, 'o', 1, 0, 22, 22); box(im, 'o', 0, 1, 24, 20); box(im, 'v', 1, 1, 22, 20); box(im, 'u', 1, 18, 22, 3); box(im, 'x', 2, 1, 20, 16); h(im, 'y', 2, 1, 20); h(im, 'w', 2, 16, 20); return im
def cross(): return grid('\n'.join(r.replace('#', 'y') for r in ('##....##', '###..###', '.######.', '..####..', '..####..', '.######.', '###..###', '##....##')))
S16 = {'snd': '.....x........\n....xx....x...\n...xxx..x..x..\nxxxxxx...x.x..\nxxxxxx...x.x..\nxxxxxx...x.x..\nxxxxxx...x.x..\n...xxx..x..x..\n....xx....x...\n.....x........', 'scr': 'xxxxxxxxxxxxxx\nx............x\nx............x\nx............x\nx............x\nx............x\nxxxxxxxxxxxxxx\n......xx......\n....xxxxxx....', 'full': 'xxxxx....xxxxx\nx............x\nx............x\nx............x\n..............\n..............\nx............x\nx............x\nx............x\nxxxxx....xxxxx'}
if __name__ == '__main__':
    P_ = {k: K[k] for k in 'panel panel_small tray title name tab tab_on slot slot_on slot_empty slot_locked sheet shelf stick knob act act_down g_pack button button2 button3 button_over button_down button_off go go2 go3 go_over go_down go_off iron iron_over iron_down lit lit_over tick tick_on scroll left right more less'.split()}
    P_.update({k: K['i_' + k] for k in 'coin heart heart_empty heart_half lock flame candle cake fair ring wave nod laugh afraid loaf sun cloud rain storm fog moon next arrow hand press t_bag t_people t_map t_day t_book t_two t_set'.split()}); P_.update(tag=tagged(), penny=penny(), cap=cap(), x=cross(), shelf=K['shelf'].crop((0, 0, 160, 14)))
    P_.update({k: grid(v) for k, v in S16.items()}); P_['can_copper'] = icons.recolour(Image.open(sys.argv[1] + '/tools/icon32_can_new.png').convert('RGBA'))
    for k, c in (('red', 'mNRS'), ('green', 'gknp')): f = new(1, 6); [dot(f, q, (0, y)) for y, q in enumerate((c[2], c[3], c[2], c[1], c[1], c[0]))]; P_['fill_' + k] = f
    o = {k: png(i) for k, i in P_.items()}; F = {'Acre Text': font('Acre Text', T, 10, 16), 'Acre Big': font('Acre Big', BIG, 12, 20), 'Acre Sign': font('Acre Sign', SG, 13, 20)}
    s = '/* The kit of the screen as pictures, and its three letters. Made by tools/ui3/mkskin.py out of kit.py, icons.py and letters.py: change it there, not here. */\nconst SKIN3A=' + json.dumps({'p': o, 'f': F}, separators=(',', ':')) + ';\n'
    open('../../src/skin3art.js', 'w').write(s); print('skin3art.js', len(s), 'glyphs', len(T)); im = Image.new('RGBA', (560, 60), C['9'])
    def show(G, x, y, t):
        for ch in t:
            for j, r in enumerate(G[ch]):
                for i, q in enumerate(r):
                    if q == '#': im.putpixel((x + i, y + j), C['y'])
            x += len(G[ch][0]) + 1
    show(BIG, 6, 6, 'Copper watering can  Cabbage seed 1,240 = Wages'); show(T, 6, 24, 'Copper watering can [E] ✓ ★ ♥ → 100% = Sample'); show(SG, 6, 40, 'Coyle’s General (100%) 10:00 AM'); im.resize((1680, 180), 0).save(sys.argv[1] + '/../ui4/t6.png')
