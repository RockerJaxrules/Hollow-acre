"""U0 checks: reads u0_shots.js's checks.json and writes check.txt.

  python3 u0_check.py <out_dir>

- touch targets 44x44 css px or more on the phone (32 on the desktop, where a mouse points), and none overlapping;
- text at a whole-number scale of the pixel font only (20, 30 or 40 px: never below 2x);
- contrast 4.5:1 or more for every text against the colour behind it (WCAG AA for body text);
- nothing off the screen;
- every character drawn is one Hollow Pixel has (tools/px/pixfont.py), so nothing falls back to another font;
- the screens the game needs are all there (from the survey of src/: the HUD's clock, fear face, goal, coins, energy,
  health, hotbar, menu, the Keeper's lamp, share and bounds; the bag's eight tabs; ...).
"""
import os, sys, json, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
R = json.load(open(os.path.join(OUT, 'checks.json')))
src = open(os.path.join(HERE, '..', '..', 'px', 'pixfont.py')).read()
GLYPHS = set(re.findall(r"^g\('(.)'", src, re.M)) | set(re.findall(r'^g\("(.)"', src, re.M)) | {' ', "'", '\\'}
lines = []
ok = lambda c: 'PASS' if c else 'FAIL'


def inter(a, b):
    ax, ay, aw, ah = a[:4]
    bx, by, bw, bh = b[:4]
    return max(0, min(ax + aw, bx + bw) - max(ax, bx)) * max(0, min(ay + ah, by + bh) - max(ay, by))


small, overl, sizes, lowc, off, missing, noplate = [], [], [], [], [], set(), []
nhit = ntext = 0
for page, m in sorted(R.items()):
    phone = '_p_' in page
    lim = 44 if phone else 32
    hits = m['hits']
    nhit += len(hits)
    for h in hits:
        if h[2] < lim or h[3] < lim:
            small.append(f'{page}: {h[4]!r} {h[2]}x{h[3]}')
    for i in range(len(hits)):
        for j in range(i + 1, len(hits)):
            a, b = hits[i], hits[j]
            ov = inter(a, b)
            # a hit inside another (a button on a card) is a nested target, not an overlap: only crossings count
            inside = ov >= min(a[2] * a[3], b[2] * b[3]) * .98
            if ov > 4 and not inside:
                overl.append(f'{page}: {a[4]!r} x {b[4]!r}')
    for t in m['texts']:
        ntext += 1
        txt, fs, cr = t[0], t[1], t[2]
        if fs not in (20, 30, 40):
            sizes.append(f'{page}: {txt!r} {fs}px')
        if cr == -1:
            noplate.append(f'{page}: {txt!r}')
        elif cr < 4.5:
            lowc.append(f'{page}: {txt!r} {cr}')
        for ch in txt:
            if ch not in GLYPHS:
                missing.add(ch)
    off += [f'{page}: {o!r}' for o in m['off']]

lines.append(f'{ok(not small)} touch targets: every one of {nhit} is 44x44 css px or more on the phone, 32 on the desktop'
             + (f' ({len(small)} small: ' + '; '.join(small[:6]) + ')' if small else ''))
lines.append(f'{ok(not overl)} no two touch targets overlap' + (f' ({len(overl)}: ' + '; '.join(overl[:6]) + ')' if overl else ''))
lines.append(f'{ok(not sizes)} text only at the pixel font\'s whole-number scales, 20/30/40 px (never under 2x): {ntext} texts'
             + (f' ({len(sizes)} off: ' + '; '.join(sizes[:6]) + ')' if sizes else ''))
worst = min((t[2] for m in R.values() for t in m['texts'] if t[2] > 0), default=0)
lines.append(f'{ok(not noplate)} no text sits straight on the world: every one is on a panel or plate' + (f' ({len(noplate)}: ' + '; '.join(noplate[:6]) + ')' if noplate else ''))
lines.append(f'{ok(not lowc)} contrast 4.5:1 or more for every text (the lowest {worst})' + (f' ({len(lowc)} low: ' + '; '.join(lowc[:6]) + ')' if lowc else ''))
clip = [f'{pg}: {c}' for pg, m in sorted(R.items()) for c in m.get('clip', [])]
lines.append(f'{ok(not clip)} no text runs out of its own button or card' + (f' ({len(clip)}: ' + '; '.join(clip[:6]) + ')' if clip else ''))
lines.append(f'{ok(not off)} nothing runs off the screen' + (f' ({"; ".join(off[:6])})' if off else ''))
lines.append(f'{ok(not missing)} every character is one Hollow Pixel draws (no fallback font)' + (f' (missing: {"".join(sorted(missing))})' if missing else ''))
# what the game needs (the survey of src/: index.html's HUD ids, ui337, menu366, settings367, craftui, map366)
need = {
    'hud_d_day.html': ['Day 4', 'am', 'ORDER BOOK', '126', 'Menu', '4/9', '3/8'],
    'hud_p_day.html': ['Day 4', '126', 'Menu', 'Use', '3/8'],
    'bag_d_day.html': ['Items', 'Social', 'Skills', 'Map', 'Calendar', 'Journal', 'Together', 'Settings', 'Sort', 'Wardrobe', 'Dye', 'Save and leave', 'Craft', 'Close', 'Toolbar'],
    'storage_d_day.html': ['Put away', 'Sort', 'rename', 'Your bag'],
    'craft_d_day.html': ['search', 'Can make', 'By hand', 'Set it going', 'Queue', 'new', 'from Gideon', '3 h', 'makes 1'],
    'talk_d_day.html': ['Caitlyn Coyle', '1', '2', '3', 'PORTRAIT'],
    'journal_d_night.html': ["Grandpa's order book", 'Promises', 'Town jobs', "Everett's pages", 'Names', 'Reward', 'Show on the map'],
    'settings_d_day.html': ['Controls', 'Sound', 'Display', 'Gameplay', 'Access', 'Gore', 'Toned down', 'Text speed', 'Reset all'],
    'shop_d_day.html': ['owned', 'Buy', 'Try it', 'more below', 'Keeper'],
    'map_d_day.html': ["Everett's map", 'Centre on me', 'Pin here', 'your goal'],
}
miss = []
for pg, words in need.items():
    alltext = ' '.join(t[0] for t in R.get(pg, {}).get('texts', []))
    for w_ in words:
        if w_ not in alltext:
            miss.append(f'{pg}: {w_}')
lines.append(f'{ok(not miss)} everything the game needs is on its screen (the survey of src/: {sum(len(v) for v in need.values())} items)'
             + (f' (missing: {"; ".join(miss[:8])})' if miss else ''))
nf = sum(l.startswith('FAIL') for l in lines)
lines.append(f'{nf} FAIL, {len(lines) - nf} PASS')
open(os.path.join(OUT, 'check.txt'), 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
