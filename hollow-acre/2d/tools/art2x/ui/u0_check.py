"""U0 checks (round 2): reads u0_shots.js's checks.json and writes check.txt.

  python3 u0_check.py <out_dir>

- touch targets 44x44 css px or more on the phone (32 on the desktop), none overlapping;
- text only at the pixel font's whole-number scales (20/30/40 px), every text on a panel or plate, contrast 4.5:1+;
- no text runs out of its button or card; nothing hidden off the screen;
- every character is one Hollow Pixel draws; every image at 1x (or exactly 1/2 on the phone, 1:1 device px at DPR 2);
- STATES FOLLOW THEIR DATA: each recipe card's dot from its have/need; the make buttons live only when it can be made;
  Buy live only when the price is within your coins; the hotbar's length is the bag's top row on the same screen size; a
  chest's "kinds" is what it holds; a filtered list shows only what its filter (and its lit tab) says;
- EVERYTHING THE GAME NEEDS IS REACHABLE on every screen, desktop AND phone: on the screen, or in a scrolling list that
  shows a "more below" cue; the map's legend all shown on the map.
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
    return max(0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])) * max(0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))


small, overl, sizes, lowc, noplate, off, missing, clip, scale = [], [], [], [], [], [], set(), [], []
nhit = ntext = 0
for page, m in sorted(R.items()):
    phone = '_p_' in page
    lim = 44 if phone else 32
    hits = m['hits']
    nhit += len(hits)
    small += [f'{page}: {h[4]!r} {h[2]}x{h[3]}' for h in hits if h[2] < lim or h[3] < lim]
    for i in range(len(hits)):
        for j in range(i + 1, len(hits)):
            a, b = hits[i], hits[j]
            ov = inter(a, b)
            if ov > 4 and ov < min(a[2] * a[3], b[2] * b[3]) * .98:
                overl.append(f'{page}: {a[4]!r} x {b[4]!r}')
    for t in m['texts']:
        ntext += 1
        txt, fs, cr = t[0], t[1], t[2]
        if fs not in (20, 30, 40):
            sizes.append(f'{page}: {txt[:20]!r} {fs}px')
        if cr == -1:
            noplate.append(f'{page}: {txt[:20]!r}')
        elif cr < 4.5:
            lowc.append(f'{page}: {txt[:20]!r} {cr}')
        missing |= {ch for ch in txt if ch not in GLYPHS}
    off += [f'{page}: {o!r}' for o in m['off']]
    clip += [f'{page}: {c}' for c in m['clip']]
    for (src_, sx, sy, v) in m['imgs']:
        okk = (abs(sx - round(sx)) < .01 and sx >= 1) or (phone and abs(sx - .5) < .01)
        if not okk or abs(sx - sy) > .01:
            scale.append(f'{page}: {src_} x{sx}')
worst = min((t[2] for m in R.values() for t in m['texts'] if t[2] > 0), default=0)
lines += [
    f'{ok(not small)} touch targets: every one of {nhit} on screen is 44x44 css px or more on the phone, 32 on the desktop' + (f' ({len(small)}: ' + '; '.join(small[:5]) + ')' if small else ''),
    f'{ok(not overl)} no two touch targets overlap' + (f' ({len(overl)}: ' + '; '.join(overl[:5]) + ')' if overl else ''),
    f'{ok(not sizes)} text only at the pixel font\'s whole-number scales, 20/30/40 px: {ntext} texts' + (f' ({len(sizes)}: ' + '; '.join(sizes[:5]) + ')' if sizes else ''),
    f'{ok(not noplate)} every text sits on a panel or plate, never straight on the world' + (f' ({len(noplate)}: ' + '; '.join(noplate[:5]) + ')' if noplate else ''),
    f'{ok(not lowc)} contrast 4.5:1 or more for every text (the lowest {worst})' + (f' ({len(lowc)}: ' + '; '.join(lowc[:5]) + ')' if lowc else ''),
    f'{ok(not clip)} no text runs out of its own button or card' + (f' ({len(clip)}: ' + '; '.join(clip[:5]) + ')' if clip else ''),
    f'{ok(not off)} nothing is hidden off the screen (outside a scrolling list)' + (f' ({"; ".join(off[:5])})' if off else ''),
    f'{ok(not missing)} every character is one Hollow Pixel draws' + (f' (missing: {"".join(sorted(missing))})' if missing else ''),
    f'{ok(not scale)} every image at its own size (or exactly half on the phone: 1:1 device px), never a fractional scale' + (f' ({len(scale)}: ' + '; '.join(scale[:5]) + ')' if scale else ''),
]
# ---- states follow their data
bad = []
for page, m in sorted(R.items()):
    D = m['data']
    for (nm, st, have, need, green, kind) in D['cards']:
        can = all(h >= n for h, n in zip(have, need))
        if st != 'lock' and (st == 'ok') != can:
            bad.append(f'{page}: card {nm} says {st} with have {have} need {need}')
        if green != (st == 'ok'):
            bad.append(f'{page}: card {nm} shows the {"green" if green else "open"} dot but is {st}')
    for (mk, off_, txt) in D['make']:
        if bool(mk) == off_:
            bad.append(f'{page}: make button {txt!r} live={not off_} but can={bool(mk)}')
    for (price, off_) in D['buy']:
        if (price > D['coins']) != off_:
            bad.append(f'{page}: Buy at {price} with {D["coins"]} coins is {"off" if off_ else "live"}')
    if D['kinds']:
        k, txt = D['kinds']
        if f'{k} kinds' not in txt:
            bad.append(f'{page}: kinds {k} against {txt!r}')
    for (filt, kinds, tab) in D['filtered']:
        if filt != 'all' and any(x != filt for x in kinds):
            bad.append(f'{page}: list filtered to {filt} shows {set(kinds)}')
        if tab and tab != filt:
            bad.append(f'{page}: the lit tab is {tab} but the list shows {filt}')
for sz in ('d', 'p'):
    hb = R.get(f'hud_{sz}_day.html', {}).get('data', {}).get('hotbar')
    tr = R.get(f'bag_{sz}_day.html', {}).get('data', {}).get('toprow')
    if not hb or hb[0] != hb[1] or hb[0] != tr:
        bad.append(f'{sz}: hotbar {hb} against the bag\'s top row {tr}')
ncards = sum(len(m['data']['cards']) for m in R.values())
nbuy = sum(len(m['data']['buy']) for m in R.values())
lines.append(f'{ok(not bad)} states follow their data: {ncards} recipe cards (dot from have/need), the make buttons, {nbuy} Buy buttons (price against '
             f'{COINS if False else 126} coins), the hotbar against the bag\'s top row (desktop and phone), a chest\'s kinds, every filtered list and its lit tab'
             + (f' ({len(bad)}: ' + '; '.join(bad[:6]) + ')' if bad else ''))
# ---- everything the game needs, reachable on every screen and size
NEED = {
    'hud_d_day': ['Day 4', 'am', 'ORDER BOOK', '126', 'Menu', '4/9', '3/8'],
    'hud_p_day': ['Day 4', '126', 'Menu', 'Use', '3/8', 'BOOK', '4/9'],
    'bag_d_day': ['Items', 'Social', 'Skills', 'Map', 'Calendar', 'Journal', 'Together', 'Settings', 'Sort', 'Wardrobe', 'Dye', 'Save and leave', 'Craft', 'Close', 'Toolbar', 'Eat', 'Drop'],
    'bag_p_day': ['Items', 'Social', 'Skills', 'Map', 'Calendar', 'Journal', 'Together', 'Settings', 'Sort', 'Wardrobe', 'Dye', 'Save and leave', 'Craft', 'Close', 'Toolbar', 'Eat', 'Drop', '24 slots'],
    'storage_d_day': ['Put away', 'Sort', 'rename', 'Your bag', 'kinds'],
    'storage_p_day': ['Put away', 'Sort', 'rename', 'Your bag', 'kinds'],
    'craft_d_day': ['search', 'Can make', 'By hand', 'Need', 'Queue', 'new', 'from Gideon', '3 h', 'makes 1', 'All', 'Tools'],
    'craft_p_day': ['By hand', 'Need', 'Chest', 'Rod', 'Machete', '3 h', 'All', 'search', 'Can make', 'Sort', 'Short of boards', 'Queue', 'Rod: 1 h 20'],
    'talk_d_day': ['Caitlyn Coyle', 'PORTRAIT', "I'll bring nine", 'What was he like', 'Say nothing'],
    'talk_p_night': ['Caitlyn', 'PORTRAIT', "I'll bring nine", 'What was he like', 'Say nothing'],
    'journal_d_night': ["Grandpa's order book", 'Promises', 'Town jobs', "Everett's pages", 'Names', 'Reward', 'Show on the map', 'Pin to the HUD'],
    'journal_p_night': ["Grandpa's order book", 'Promises', 'Town jobs', "Everett's pages", 'Names', 'Reward', 'Show on the map', 'Pin to the HUD', 'Gideon'],
    'settings_d_day': ['Controls', 'Sound', 'Display', 'Gameplay', 'Access', 'Gore', 'Toned down', 'Text speed', 'Save reminder', 'Reset all', 'Done'],
    'settings_p_day': ['Controls', 'Sound', 'Display', 'Gameplay', 'Access', 'Gore', 'Toned down', 'Text speed', 'Save reminder', 'Reset all', 'Done'],
    'shop_d_day': ['owned', 'Buy', 'Try it', 'Keeper', 'Big can', 'Short'],
    'shop_p_day': ['owned', 'Buy', 'Keeper', 'Big can', 'Grape cutting', 'Short', 'Try it', 'open till 6 pm'],
    'map_d_day': ["Everett's map", 'Centre on me', 'Pin here', 'your goal', 'shops', 'lit porches', 'your pins'],
    'map_p_day': ["Everett's map", 'Centre on me', 'your goal', 'shops', 'lit porches', 'your pins'],
}
miss = []
for pg, words in NEED.items():
    m = R.get(pg + '.html')
    if not m:
        miss.append(f'{pg}: no page')
        continue
    reach = ' | '.join(t[0] for t in m['texts'] if t[3] in ('v', 's') and not t[4])
    scrolled = any(t[3] == 's' for t in m['texts'])
    for w_ in words:
        if w_ not in reach:
            miss.append(f'{pg}: {w_}')
    if scrolled and not any(m['data']['more']):
        miss.append(f'{pg}: a list scrolls with no "more below" cue on screen')
    if pg.startswith('map') and set(m['data']['legend']) != {'goal', 'shop', 'porch', 'pin', 'you'}:
        miss.append(f'{pg}: legend {m["data"]["legend"]}')
# the map: every legend entry marked, on the map where it is in view, or as an edge marker where it is not
for pg in ('map_d_day', 'map_p_day'):
    m = R.get(pg + '.html')
    if m:
        need_marks = {'goal', 'shop', 'porch', 'pin'}
        have = set(m['data']['marks']) | set(m['data']['edges'])
        if not need_marks <= have:
            miss.append(f'{pg}: legend marks missing {need_marks - have}')
nneed = sum(len(v) for v in NEED.values())
lines.append(f'{ok(not miss)} everything the game needs is REACHABLE on every screen, desktop and phone ({nneed} items on {len(NEED)} screens): on the screen, '
             f'or in a scrolling list with a "more below" cue showing; the map\'s legend all marked on the map' + (f' (missing: {"; ".join(miss[:8])})' if miss else ''))
# ---- DESKTOP-PHONE PARITY: every text and control of each desktop page exists on its phone page (on screen, or in a
# scrolling list with its cue). Exempt: keyboard-only hints (.kbd: the keys, Esc) and the map's place labels and edge tabs
# (the two views show different parts of the valley; the legend and its marks are checked above).
PAIRS = [('hud_d_day', ['hud_p_day', 'hudopen_p_day']), ('bag_d_day', ['bag_p_day']), ('storage_d_day', ['storage_p_day']),
         ('craft_d_day', ['craft_p_day']), ('talk_d_night', ['talk_p_night']), ('journal_d_night', ['journal_p_night']),
         ('settings_d_day', ['settings_p_day']), ('shop_d_day', ['shop_p_day']), ('map_d_day', ['map_p_day'])]
norm = lambda t: ' '.join(t.split())
par, ncomp = [], 0
for d_, ps in PAIRS:
    D_ = R.get(d_ + '.html')
    Ps = [R.get(p_ + '.html') for p_ in ps]
    if not D_ or not all(Ps):
        par.append(f'{d_}: a page is missing')
        continue
    reach = ' | '.join(norm(t[0]) for P_ in Ps for t in P_['texts'] if t[3] in ('v', 's') and not t[4])
    icons = set(i for P_ in Ps for i in P_['data']['hitIcons'])
    for t in D_['texts']:
        if t[4] or t[5] or t[6] or t[3] == 'h':
            continue
        ncomp += 1
        if norm(t[0]) not in reach:
            par.append(f'{d_}: {t[0][:30]!r}')
    for src_ in D_['data']['iconOnly']:
        ncomp += 1
        if src_ not in icons:
            par.append(f'{d_}: the control {src_}')
lines.append(f'{ok(not par)} desktop-phone PARITY: every text and control of each desktop page is on its phone page or reachable by scroll '
             f'({ncomp} compared on {len(PAIRS)} pairs; keyboard-only hints and the map\'s place labels exempt)' + (f' ({len(par)}: ' + '; '.join(par[:8]) + ')' if par else ''))
# ---- the bag holds what the game holds: 24 slots and a locked row of 12 (Caitlyn sells a bigger pack), on both sizes
bg = [(pg, R[pg]['data']['bag']) for pg in ('bag_d_day.html', 'bag_p_day.html') if pg in R]
lines.append(f'{ok(all(b == [24, 12] for _, b in bg) and len(bg) == 2)} the bag matches the game\'s data: 24 slots and a locked row of 12, desktop and phone '
             f'({", ".join(f"{pg}: {b}" for pg, b in bg)})')
# ---- the "more below" cue shows only when there is more below
mo = [f'{pg}: {m["data"]["moreOk"]} cues, {m["data"]["overflow"]} lists overflowing' for pg, m in sorted(R.items())
      if (m['data']['moreOk'] > 0) != (m['data']['overflow'] > 0)]
lines.append(f'{ok(not mo)} a "more below" cue shows when, and only when, a list runs past its box' + (f' ({"; ".join(mo[:5])})' if mo else ''))
nf = sum(l.startswith('FAIL') for l in lines)
lines.append(f'{nf} FAIL, {len(lines) - nf} PASS')
open(os.path.join(OUT, 'check.txt'), 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
