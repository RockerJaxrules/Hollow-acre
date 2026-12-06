"""U0 pages: the UI style sample as real HTML and CSS on the kit (u0_kit.py), the way the game builds its UI (DOM over the
canvas), at the game's screen sizes: desktop 1280x720 and phone 390x844 (css px; the phone is rendered at DPR 2).

  python3 u0_pages.py <kit_dir>     writes <kit_dir>/<screen>_<d|p>_<day|night>.html

Layout rules (SYSTEMS_V2 11, menu366): one pop-up at a time; on a phone every two-panel screen becomes a list that opens
a sheet; every touch target 44 css px or more; text in Hollow Pixel at a whole-number scale (20 px body = 2x, 30 px titles
= 3x), nothing smaller. Interactive things carry class "hit" (the checks measure them); text sits on a panel whose
background-color is the colour behind it (the contrast check reads it).
"""
import os, sys, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from u0_kit import COL

FONTS = os.path.join(HERE, '..', '..', '..', 'spr', 'fonts')
SIZES = {'d': (1280, 720), 'p': (390, 844)}

CSS = """
@font-face{font-family:HP;src:url(HollowPixel-Regular.ttf)}
@font-face{font-family:HP;font-weight:bold;src:url(HollowPixel-Bold.ttf)}
*{box-sizing:border-box;margin:0;padding:0}
body{width:%(W)dpx;height:%(H)dpx;overflow:hidden;position:relative;font:20px/26px HP;color:%(text)s;background:#000;
  image-rendering:pixelated;-webkit-font-smoothing:none;font-kerning:none;font-variant-ligatures:none}
img{image-rendering:pixelated;display:block}
.world{position:absolute;left:0;top:0;width:%(W)dpx;height:%(H)dpx;background:url(%(bg)s) no-repeat 0 0}
.scrim{position:absolute;left:0;top:0;width:%(W)dpx;height:%(H)dpx;background:rgba(6,4,3,.62)}
.panel{position:absolute;border:16px solid transparent;border-image:url(frame_board.png) 16 repeat;background-color:%(well)s;padding:4px}
.panel.dk{border-image-source:url(frame_board_dark.png)}
.chip{position:absolute;border:16px solid transparent;border-image:url(frame_board.png) 16 repeat;background-color:%(well)s;padding:0 2px;display:flex;align-items:center;gap:8px}
.paper{border:16px solid transparent;border-image:url(frame_paper.png) 16 repeat;background-color:%(paper)s;color:%(ink)s}
.t30{font-size:30px;line-height:36px}
.t40{font-size:40px;line-height:46px}
.dim{color:%(dim)s}.amb{color:%(amber)s}.good{color:%(good)s}.bad{color:%(bad)s}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:44px;min-width:44px;padding:0 8px;border:8px solid transparent;
  border-image:url(btn_normal.png) 8 fill repeat;background-color:#3e2c1e;color:%(btn_text)s;font:20px/26px HP;white-space:nowrap}
.btn.prim{border-image-source:url(btn_primary.png);background-color:#f0b45a;color:%(prim_text)s}
.btn.off{border-image-source:url(btn_off.png);background-color:#2e2116;color:%(dim)s}
.btn.down{border-image-source:url(btn_down.png);background-color:#2e2016;color:%(amber)s}
.btn.danger{border-image-source:url(btn_danger.png);background-color:#862a1e;color:%(btn_text)s}
.btn img{width:32px;height:32px}
.slot{position:relative;width:80px;height:80px;border:8px solid transparent;border-image:url(slot.png) 8 fill repeat;background-color:%(well)s;
  display:flex;align-items:center;justify-content:center;flex:none}
.slot.sel{border-image-source:url(slot_sel.png)}
.slot.lock{border-image-source:url(slot_lock.png)}
.slot img{width:64px;height:64px}
.p .slot{width:52px;height:52px}
.p .slot img{width:32px;height:32px}
.ct{position:absolute;right:-6px;bottom:-8px;font-size:20px;line-height:20px;color:%(text)s;background:%(well)s;padding:0 2px}
.bar{height:14px;border:2px solid #0c0806;background:#261b14;position:relative}
.bar>i{position:absolute;left:0;top:0;bottom:0;display:block}
.bar.en>i{background:linear-gradient(#f0b45a 0 3px,#a85a1c 3px)}
.bar.hp>i{background:linear-gradient(#c86448 0 3px,#862a1e 3px)}
.bar.fear>i{background:linear-gradient(#94a0a8 0 2px,#5e6a74 2px)}
.bar.fear.t2>i{background:linear-gradient(#c8a070 0 2px,#7a5a3a 2px)}
.bar.oil>i{background:linear-gradient(#fcdc96 0 2px,#d88a34 2px)}
.row{display:flex;align-items:center;gap:8px}
.col{display:flex;flex-direction:column;gap:8px}
.grid{display:grid;gap:4px}
.sep{height:2px;background:#0c0806;box-shadow:0 2px 0 #3e2c1e;margin:6px 0}
.tag{display:inline-block;padding:0 6px;background:#6a2e0e;color:%(amber)s}
.new{background:#2e3e1e;color:%(good)s;padding:0 4px}
.close{position:absolute;right:8px;top:8px}
.hollow{color:#5a4a34}
.paper.old{background-image:radial-gradient(circle at 78%% 82%%,transparent 46px,rgba(122,90,48,.28) 47px,rgba(122,90,48,.28) 52px,transparent 53px),
  radial-gradient(ellipse at 12%% 90%%,rgba(106,74,36,.22) 0 60px,transparent 61px),radial-gradient(circle at 70%% 14%%,rgba(106,74,36,.18) 0 6px,transparent 7px),
  radial-gradient(circle at 30%% 60%%,rgba(106,74,36,.16) 0 4px,transparent 5px),radial-gradient(circle at 88%% 40%%,rgba(106,74,36,.16) 0 5px,transparent 6px)}
"""


def css(size, bg):
    W, H = SIZES[size]
    d = dict(COL)
    d.update(W=W, H=H, bg=bg)
    return CSS % d


def page(name, size, tod, body, bg=None, scrim=False, extra_css=''):
    W, H = SIZES[size]
    bg = bg or (f'bg_{tod}.png' if size == 'd' else f'bg_phone_{tod}.png')
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{css(size, bg)}{extra_css}</style></head>'
            f'<body class="{size} {tod}" data-screen="{name}"><div class="world"></div>' + ('<div class="scrim"></div>' if scrim else '') +
            body.replace('%%', '%') + '</body></html>')
    return html


def ic(n, w=32, cls=''):
    return f'<img class="{cls}" src="i_{n}.png" style="width:{w}px;height:{w}px" alt="">'


def it(n, w=64):
    return f'<img src="it_{n}.png" style="width:{w}px;height:{w}px" alt="">'


def slot(item=None, n=None, cls='', w=None):
    inner = it(item, w or 64) if item else ''
    ct = f'<span class="ct">{n}</span>' if n else ''
    return f'<div class="slot hit {cls}">{inner}{ct}</div>'


def btn(label, cls='', icon=None, style=''):
    i = ic(icon) if icon else ''
    return f'<div class="btn hit {cls}" style="{style}">{i}{label}</div>'


# ================================================================ 1. THE HUD
def hud(size, tod):
    night = tod == 'night'
    sun = 'moon' if night else 'sun'
    clock = 'Day 4 · Mon' if size == 'd' else 'Day 4'
    time_ = '11:40 pm' if night else '9:20 am'
    fear = 46 if night else 8
    lamp = 'lamp' if night else 'lamp_off'
    if size == 'd':
        hot = ['hoe', 'can', 'pick', 'axe', 'rod', 'it_sickle', 'seed_turnip', 'seed_pumpkin', 'turnip', 'chest', None, None]
        cts = {6: 9, 7: 4, 8: 12}
        keys = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '-', '=']
        slots = ''.join(f'<div class="col" style="gap:0;align-items:center"><span class="dim" style="line-height:20px;background:#1d1510;padding:0 6px;border:2px solid #0c0806;border-bottom:0">{keys[i]}</span>'
                        f'{slot(h, cts.get(i), "sel" if i == 0 else "")}</div>' for i, h in enumerate(hot))
        body = f"""
<div class="chip" style="left:10px;top:10px;height:108px;width:96px;flex-direction:column;justify-content:center;gap:4px" title="you: how afraid you are">
  <img src="face.png" style="width:48px;height:48px;{'filter:saturate(.7) brightness(.9)' if night else ''}"><div class="bar fear {'t2' if night else ''}" style="width:52px"><i style="width:{fear}%%"></i></div></div>
<div class="chip" style="left:110px;top:10px;height:108px;width:270px;flex-direction:column;align-items:flex-start;justify-content:center;gap:2px">
  <div class="row">{ic(sun)}<span class="t30">{clock}</span></div><div class="row" style="padding-left:40px"><span>{time_}</span></div>
  <div class="bar" style="width:168px;margin-left:2px;height:10px;background:linear-gradient(90deg,#2e2016 0 15%%,#6a4a1c 15%% 75%%,#2e2016 75%%)"><i style="left:{88 if night else 28}%%;width:4px;background:#fcdc96"></i></div></div>
<div class="chip hit" style="left:384px;top:10px;height:64px;width:590px">
  <span class="tag">ORDER BOOK</span><span style="flex:1">9 turnips to Caitlyn, Sat</span><span class="amb">4/9</span>{ic('arrow')}</div>
<div class="chip hit" style="left:980px;top:10px;height:64px;width:150px" title="coins">{ic('coin')}<span class="t30">126</span></div>
<div class="chip" style="left:980px;top:78px;height:62px;width:290px;gap:6px" title="the Keeper: the lamp, the share, the bounds">
  {ic(lamp)}<div class="bar oil" style="width:54px"><i style="width:{70 if night else 70}%%"></i></div>{ic('share')}{ic('check' if not night else 'check', 20)}{ic('bounds')}<span>3/8</span></div>
<div class="chip" style="left:980px;top:144px;height:78px;width:290px;flex-direction:column;align-items:stretch;justify-content:center;gap:6px">
  <div class="row">{ic('bolt', 20)}<div class="bar en" style="flex:1"><i style="width:{48 if night else 82}%%"></i></div></div>
  <div class="row">{ic('heart', 20)}<div class="bar hp" style="flex:1"><i style="width:{64 if night else 100}%%"></i></div></div></div>
<div class="row" style="position:absolute;right:10px;top:226px;gap:4px">{btn('', icon='full')}{btn('', icon='sound')}{btn('', icon='display')}</div>
<div style="position:absolute;left:206px;bottom:8px;display:flex;gap:4px">{slots}</div>
<div style="position:absolute;left:10px;bottom:10px">{btn('Menu <span class="dim">Esc</span>', icon='menu', style='height:64px')}</div>
"""
    else:
        hot = ['hoe', 'can', 'pick', 'axe', 'seed_turnip', 'turnip', 'rod']
        cts = {4: 9, 5: 12}
        slots = ''.join(slot(h, cts.get(i), 'sel' if i == 0 else '', 32) for i, h in enumerate(hot))
        body = f"""
<div class="chip" style="left:6px;top:6px;height:96px;width:80px;flex-direction:column;justify-content:center;gap:4px">
  <img src="face.png" style="width:48px;height:48px"><div class="bar fear {'t2' if night else ''}" style="width:48px"><i style="width:{fear}%%"></i></div></div>
<div class="chip" style="left:90px;top:6px;height:96px;width:162px;flex-direction:column;align-items:flex-start;justify-content:center;gap:0">
  <div class="row">{ic(sun)}<span class="t30">{clock}</span></div><span style="padding-left:4px">{time_}</span></div>
<div class="chip hit" style="left:256px;top:6px;height:96px;width:128px;justify-content:center">{ic('coin')}<span class="t30">126</span></div>
<div class="chip" style="left:6px;top:106px;width:378px;height:84px;gap:6px;align-items:center">
  <span class="tag" style="align-self:flex-start;margin-top:4px">BOOK</span><span style="flex:1">9 turnips for Caitlyn by Saturday <span class="amb">4/9</span></span>{ic('arrow')}</div>
<div class="chip" style="left:208px;top:194px;width:176px;height:58px;gap:1px;padding:0;justify-content:center">{ic(lamp, 24)}{ic('oil', 24)}{ic('share', 24)}{ic('bounds', 24)}<span>3/8</span></div>
<div class="chip" style="left:6px;top:194px;width:198px;height:58px;flex-direction:column;align-items:stretch;justify-content:center;gap:4px;padding:0 4px">
  <div class="row" style="gap:4px">{ic('bolt', 20)}<div class="bar en" style="flex:1;height:12px"><i style="width:{48 if night else 82}%%"></i></div></div>
  <div class="row" style="gap:4px">{ic('heart', 20)}<div class="bar hp" style="flex:1;height:12px"><i style="width:{64 if night else 100}%%"></i></div></div></div>
<div style="position:absolute;left:14px;bottom:166px;width:120px;height:120px;border-radius:60px;border:2px solid rgba(236,223,192,.25);background:rgba(12,8,6,.18)" class="joy"></div>
<div style="position:absolute;left:54px;bottom:206px;width:40px;height:40px;border-radius:20px;background:rgba(236,223,192,.22)"></div>
<div style="position:absolute;left:6px;bottom:74px">{btn('Menu', icon='menu', style='height:64px')}</div>
<div style="position:absolute;right:6px;bottom:74px">{btn('Use', cls='prim', icon=None, style='height:64px;width:96px')}</div>
<div style="position:absolute;left:50%%;transform:translateX(-50%%);bottom:8px;display:flex;gap:2px">{slots}</div>
"""
    return page('hud', size, tod, body)


# ================================================================ 2. THE BAG and STORAGE
TABS = ['Items', 'Social', 'Skills', 'Map', 'Calendar', 'Journal', 'Together', 'Settings']
KEYS = {'Items': 'E', 'Map': 'M', 'Journal': 'J'}
BAG = ['hoe', 'can', 'pick', 'axe', 'rod', 'it_sickle', 'seed_turnip', 'seed_pumpkin', 'turnip', 'chest',
       'pumpkin', 'cabbage', 'corn', 'grapes', 'seed_cabbage', 'seed_corn', None, None, None, None,
       'it_machete', None, None, None, None, None, None, None, None, None]
CTS = {6: 9, 7: 4, 8: 12, 10: 3, 11: 2, 12: 7, 13: 5, 14: 6, 15: 2}


def tabs(active, size):
    if size == 'd':
        return '<div class="row" style="gap:4px;flex-wrap:wrap">' + ''.join(
            btn(t + (f' <span class="dim">{KEYS[t]}</span>' if t in KEYS and t != active else ''), 'down' if t == active else '') for t in TABS) + '</div>'
    # phone: two rows of four, 44 px tall, a swipe turns them (menu366)
    return '<div class="grid" style="grid-template-columns:repeat(3,1fr);gap:4px">' + ''.join(
        btn(t, 'down' if t == active else '', style='padding:0 2px') for t in TABS) + '</div>'


def bag(size, tod):
    if size == 'd':
        grid = ''.join(slot(BAG[i], CTS.get(i), 'sel' if i == 8 else ('' if i >= 10 else '')) for i in range(30))
        body = f"""
<div class="panel" style="left:110px;top:24px;width:1060px;height:672px;padding:8px 12px">
  <div class="row" style="justify-content:space-between"><span class="t40 amb">Backpack</span>{btn('', icon='cross')}</div>
  {tabs('Items', 'd')}
  <div class="row" style="align-items:flex-start;gap:16px;margin-top:10px">
    <div class="col" style="gap:4px">
      <div class="row dim" style="gap:8px"><span class="amb">Toolbar</span><span>the top row, keys 1 to 0</span></div>
      <div class="grid" style="grid-template-columns:repeat(10,80px)">{grid}</div>
      <div class="row" style="margin-top:6px">{btn('', icon='trash', cls='danger')}{btn('Sort', icon='sort')}{btn('Wardrobe')}{btn('Dye')}<span class="dim" style="margin-left:8px">30 slots</span></div>
    </div>
  </div>
  <div class="panel dk" style="left:auto;right:12px;top:118px;width:166px;height:396px;position:absolute;padding:8px;display:flex;flex-direction:column;align-items:center;gap:6px">
    {it('turnip')}<span class="t30">Turnip</span><span class="dim" style="text-align:center">Sells for 12. Caitlyn wants nine.</span>{btn('Eat')}{btn('Drop')}</div>
  <div class="row" style="position:absolute;left:12px;right:12px;bottom:10px;justify-content:space-between">
    <div class="row" style="gap:6px">{ic('coin', 20)}<span>126</span>{ic('bolt', 20)}<span>82</span>{ic('heart', 20)}<span>100</span></div>
    <div class="row">{btn('Save and leave')}{btn('Craft')}{btn('Close', 'prim')}</div></div>
</div>"""
        # the bag's tooltip column overlaps nothing: the grid is 10 x 80 + gaps = 836 px, the column sits to its right
        body = body.replace('left:auto;right:12px;top:118px', 'left:880px;top:118px')
    else:
        grid = ''.join(slot(BAG[i], CTS.get(i), 'sel' if i == 8 else '', 32) for i in range(30))
        body = f"""
<div class="panel" style="left:0;top:0;width:390px;height:844px;padding:6px 6px">
  <div class="row" style="justify-content:space-between"><span class="t30 amb">Backpack</span>{btn('', icon='cross', style='width:52px;height:52px')}</div>
  {tabs('Items', 'p')}
  <div class="row dim" style="margin-top:6px"><span class="amb">Toolbar</span><span>the top row</span></div>
  <div class="grid" style="grid-template-columns:repeat(6,52px);gap:6px;justify-content:center">{grid}</div>
  <div class="row" style="margin-top:8px;gap:4px">{btn('', icon='trash', cls='danger')}{btn('Sort', icon='sort')}{btn('Wardrobe')}{btn('Dye')}</div>
  <div class="panel dk" style="position:relative;left:auto;top:auto;margin-top:8px;padding:6px;display:flex;gap:8px;align-items:center">
    {it('turnip')}<div class="col" style="gap:2px"><span class="t30">Turnip</span><span class="dim">Sells for 12. Caitlyn wants nine.</span></div></div>
  <div class="row" style="position:absolute;left:6px;right:6px;bottom:6px;gap:4px">{btn('Craft', style='flex:1')}{btn('Save, leave', style='flex:1.5')}{btn('Close', 'prim', style='flex:1')}</div>
</div>"""
    return page('bag', size, tod, body, scrim=True)


def storage(size, tod):
    chest = ['turnip', 'turnip', 'pumpkin', 'cabbage', 'corn', None, 'seed_turnip', 'seed_corn', None, None, None, None,
             None, None, None, None, None, None, None, None, None, None, None, None]
    ccts = {0: 24, 1: 24, 2: 6, 3: 3, 4: 11, 6: 15, 7: 8}
    mine = ['hoe', 'can', 'pick', 'axe', 'rod', 'turnip', 'pumpkin', 'grapes', 'seed_pumpkin', None, None, None]
    mcts = {5: 7, 6: 2, 7: 5, 8: 4}
    swatch = ''.join(f'<div class="hit" style="width:44px;height:44px;border:4px solid {"#f0b45a" if i == 1 else "#0c0806"};background:{c}"></div>'
                     for i, c in enumerate(['#5e412c', '#3a4a5e', '#5e2a22', '#3e5230']))
    if size == 'd':
        cg = ''.join(slot(chest[i], ccts.get(i)) for i in range(24))
        mg = ''.join(slot(mine[i], mcts.get(i), 'sel' if i == 5 else '') for i in range(12))
        body = f"""
<div class="panel" style="left:60px;top:40px;width:1160px;height:640px;padding:8px 12px">
  <div class="row" style="justify-content:space-between"><span class="t40 amb">Storage</span>{btn('', icon='cross')}</div>
  <div class="row" style="align-items:flex-start;gap:24px;margin-top:6px">
    <div class="col" style="gap:6px">
      <div class="row">{it('chest', 32)}<div class="btn hit" style="padding:0 10px">Seed and roots chest <span class="dim">rename</span></div>{swatch}</div>
      <div class="grid" style="grid-template-columns:repeat(6,80px)">{cg}</div><span class="dim">24 slots · 11 kinds</span></div>
    <div class="col" style="gap:6px">
      <div class="row" style="height:52px"><span class="t30">Your bag</span></div>
      <div class="grid" style="grid-template-columns:repeat(4,80px)">{mg}</div>
      <div class="col" style="gap:6px;margin-top:10px">{btn('Put away', 'prim', icon='arrow')}<span class="dim" style="width:330px">puts everything from your bag that this chest already holds into it</span>{btn('Sort', icon='sort')}</div></div>
  </div></div>"""
    else:
        cg = ''.join(slot(chest[i], ccts.get(i), w=32) for i in range(24))
        mg = ''.join(slot(mine[i], mcts.get(i), 'sel' if i == 5 else '', 32) for i in range(12))
        body = f"""
<div class="panel" style="left:0;top:0;width:390px;height:844px;padding:6px">
  <div class="row" style="justify-content:space-between"><span class="t30 amb">Storage</span>{btn('', icon='cross', style='width:52px;height:52px')}</div>
  <div class="row" style="margin-top:4px">{it('chest', 32)}<div class="btn hit" style="flex:1">Seed chest <span class="dim">rename</span></div></div>
  <div class="row" style="margin:6px 0;gap:6px">{swatch}</div>
  <div class="grid" style="grid-template-columns:repeat(6,52px);gap:6px;justify-content:center">{cg}</div>
  <div class="row" style="margin:8px 0 4px"><span class="t30">Your bag</span></div>
  <div class="grid" style="grid-template-columns:repeat(6,52px);gap:6px;justify-content:center">{mg}</div>
  <div class="row" style="position:absolute;left:6px;right:6px;bottom:6px;gap:6px">{btn('Put away', 'prim', icon='arrow', style='flex:2')}{btn('Sort', icon='sort', style='flex:1')}</div>
</div>"""
    return page('storage', size, tod, body, scrim=True)


# ================================================================ 3. THE BENCH (SYSTEMS_V2 11.1)
CARDS = [('chest', 'Chest', 'ok', ''), ('seed_turnip', 'Turnips', 'ok', 'new'), ('it_sickle', 'Sickle', 'no', ''),
         ('seed_pumpkin', 'Pumpkins', 'ok', ''), ('it_club', 'Club', 'lock', 'Gideon'),
         ('can', 'Big can', 'no', ''), ('seed_corn', 'Corn', 'lock', 'Fair'), ('rod', 'Rod', 'ok', ''),
         ('it_machete', 'Machete', 'lock', 'Hollis')]


def card(item, name, st, note, size):
    w = 132 if size == 'd' else 0
    dot = {'ok': '<span class="good">●</span>', 'no': '<span class="dim">○</span>', 'lock': ''}[st]
    if size == 'd':
        lockc = 'lock' if st == 'lock' else ''
        inner = (f'<div class="slot {lockc}" style="margin:0 auto">{it(item) if st != "lock" else ic("lock")}</div>'
                 f'<div class="row" style="justify-content:center;gap:4px">{dot}<span class="{"dim" if st != "ok" else ""}">{name}</span></div>'
                 + (f'<span class="dim" style="text-align:center">from {note}</span>' if st == 'lock' else '')
                 + (f'<span class="new" style="position:absolute;right:4px;top:4px">new</span>' if note == 'new' else ''))
        sel = 'border-color:#f0b45a' if name == 'Chest' else ''
        return f'<div class="hit" style="position:relative;width:{w}px;height:150px;background:#261b14;border:4px solid #0c0806;{sel};padding:6px 2px;display:flex;flex-direction:column;gap:4px">{inner}</div>'
    lock = st == 'lock'
    return (f'<div class="hit row" style="height:60px;background:#261b14;border:4px solid {"#f0b45a" if name == "Chest" else "#0c0806"};padding:0 8px">'
            f'{it(item, 32) if not lock else ic("lock")}{dot}<span class="{"dim" if st != "ok" else ""}" style="flex:1">{name}</span>'
            + (f'<span class="dim">{note}</span>' if lock else '') + (f'<span class="new">new</span>' if note == 'new' else '') + '</div>')


def craft(size, tod):
    need = (f'<div class="row">{ic("plank")}<span style="flex:1">Board</span><span class="bad">12/20</span></div>'
            f'<div class="row">{ic("nail")}<span style="flex:1">Iron nail</span><span class="good">6/4</span></div>'
            f'<div class="row">{ic("rope")}<span style="flex:1">Rope</span><span class="good">2/1</span></div>')
    queue = (f'<div class="row hit" style="background:#2e3e1e;border:4px solid #0c0806;height:60px;padding:0 8px;flex:1">{it("seed_turnip", 32)}<span class="good">done: tap</span></div>'
             f'<div class="row hit" style="background:#261b14;border:4px solid #0c0806;height:60px;padding:0 8px;flex:1">{it("rod", 32)}{ic("hourglass", 20)}<span>1 h 20</span></div>'
             f'<div class="row hit" style="background:#1d1510;border:4px dashed #3e2c1e;height:60px;padding:0 8px;flex:1;justify-content:center"><span class="dim">empty</span></div>')
    if size == 'd':
        cards = ''.join(card(*c, size) for c in CARDS)
        body = f"""
<div class="panel" style="left:30px;top:16px;width:1220px;height:688px;padding:6px 10px">
  <div class="row" style="justify-content:space-between">
    <div class="row"><img src="portrait_s.png" style="width:48px;height:48px;border:2px solid #0c0806"><span class="t40 amb">Grandpa's workbench</span></div>
    {btn('', icon='cross')}</div>
  <div class="row" style="gap:4px;margin-top:4px">{btn('Tools', 'down')}{btn('Farm')}{btn('Furniture')}
    <div class="btn hit" style="width:220px;justify-content:flex-start">{ic('search', 20)}<span class="dim">search</span></div>
    {btn(ic('check', 20) + ' Can make', 'down')}{btn('Sort: new')}</div>
  <div class="row" style="align-items:flex-start;gap:12px;margin-top:8px">
    <div class="grid" style="grid-template-columns:repeat(4,132px);gap:6px">{cards}</div>
    <div class="panel dk" style="position:relative;left:auto;top:auto;width:600px;height:470px;padding:8px;display:flex;flex-direction:column;gap:8px">
      <div class="row">{it('chest')}<div class="col" style="gap:2px"><span class="t30">Chest</span><span class="dim">Holds 24 things. Name it, pick its colour.</span></div></div>
      <div class="sep"></div>{need}
      <span class="dim">Short of boards: chop deadwood, or Hollis sells them.</span>
      <div class="row">{ic('hourglass', 20)}<span>3 h</span><span class="dim" style="margin-left:12px">makes 1</span>
        <div class="row" style="margin-left:auto;gap:4px">{btn('−')}<span class="t30" style="width:32px;text-align:center">1</span>{btn('+')}</div></div>
      <div class="row" style="margin-top:auto">{btn('By hand', style='flex:1')}{btn('Set it going', 'prim', style='flex:1')}</div></div>
  </div>
  <div class="row" style="position:absolute;left:10px;right:10px;bottom:8px;gap:6px"><span class="amb" style="width:70px">Queue</span>{queue}</div>
</div>"""
    else:
        cards = ''.join(card(*c, size) for c in CARDS[:6])
        body = f"""
<div class="panel" style="left:0;top:0;width:390px;height:844px;padding:6px">
  <div class="row" style="justify-content:space-between"><div class="row"><img src="portrait_s.png" style="width:44px;height:44px;border:2px solid #0c0806"><span class="t30 amb">Workbench</span></div>{btn('', icon='cross', style='width:52px;height:52px')}</div>
  <div class="row" style="gap:4px;margin:4px 0">{btn('Tools', 'down', style='flex:1')}{btn('Farm', style='flex:1')}{btn('Furn.', style='flex:1')}{btn(ic('check', 20), 'down')}</div>
  <div class="col" style="gap:4px">{cards}</div>
</div>
<div class="panel" style="left:0;top:430px;width:390px;height:414px;padding:6px;display:flex;flex-direction:column;gap:6px;box-shadow:0 -8px 0 rgba(0,0,0,.5)">
  <div style="width:60px;height:6px;background:#523a27;margin:0 auto"></div>
  <div class="row">{it('chest')}<div class="col" style="gap:0"><span class="t30">Chest</span><span class="dim">Holds 24 things.</span></div></div>
  {need}
  <div class="row">{ic('hourglass', 20)}<span>3 h</span><div class="row" style="margin-left:auto;gap:4px">{btn('−')}<span class="t30">1</span>{btn('+')}</div></div>
  <div class="row" style="margin-top:auto;gap:6px">{btn('By hand', style='flex:1')}{btn('Set it going', 'prim', style='flex:1')}</div>
  <div class="row" style="gap:4px"><span class="amb">Queue</span><span class="good">1 done</span><span class="dim">· 1 going · 1 free</span></div>
</div>"""
    return page('craft', size, tod, body, scrim=True)


# ================================================================ 4. TALK: the dialogue box with a portrait slot
def talk(size, tod):
    line = "He paid every Saturday in turnips. Nine, never ten. I'd like to keep that going, if you'll bring them."
    ch = ["I'll bring nine by Saturday.", "What was he like?", "(Say nothing.)"]
    if size == 'd':
        chs = ''.join(btn(f'<span class="amb">{i + 1}</span> {c}', style='justify-content:flex-start;width:100%%') for i, c in enumerate(ch))
        body = f"""
<div class="panel" style="left:180px;top:404px;width:920px;height:300px;padding:8px 12px">
  <div style="position:absolute;left:-4px;top:-150px"><div class="panel" style="position:relative;left:auto;top:auto;padding:0"><img src="portrait.png" style="width:160px;height:160px"></div>
    <span style="position:absolute;left:24px;top:64px;color:#b8a684" class="t30">PORTRAIT</span></div>
  <div class="row" style="margin-left:180px"><span class="t30 amb">Caitlyn Coyle</span><span class="dim">the store</span></div>
  <p style="margin:6px 0 10px 180px;min-height:52px">{line} <span class="amb">↓</span></p>
  <div class="col" style="gap:4px">{chs}</div>
</div>"""
        body = body.replace('width:100%%', 'width:100%')
    else:
        chs = ''.join(btn(f'<span class="amb">{i + 1}</span> {c}', style='justify-content:flex-start;width:100%;height:52px') for i, c in enumerate(ch))
        body = f"""
<div class="panel" style="left:4px;top:340px;width:382px;height:500px;padding:6px 8px">
  <div class="row" style="align-items:flex-start">
    <div style="position:relative;flex:none"><div class="panel" style="position:relative;left:auto;top:auto;padding:0"><img src="portrait_s.png" style="width:96px;height:96px"></div>
      <span style="position:absolute;left:18px;top:52px;color:#b8a684">PORTRAIT</span></div>
    <div class="col" style="gap:0"><span class="t30 amb">Caitlyn</span><span class="dim">Coyle's store</span></div></div>
  <p style="margin:8px 0 10px">{line} <span class="amb">↓</span></p>
  <div class="col" style="gap:4px">{chs}</div>
</div>"""
    return page('talk', size, tod, body)


# ================================================================ 5. THE ORDER BOOK (the quest journal)
def journal(size, tod):
    entries = [('Caitlyn', '9 turnips by Saturday', 'on'), ('Hollis', 'his jack back', 'done'), ('Agnes', 'kindling before frost', ''),
               ('the church', 'pumpkins for the Supper', ''), ('Ezra', 'feed for the hens', ''), ('Gideon', 'the tools to sharpen', '')]
    steps = [('Plant the turnip seed', 'done'), ('Water them every day', 'done'), ('Pull nine turnips', '4/9'), ('Take them to Coyle\'s by Saturday', '')]

    def ent(w, what, st):
        if st == 'done':
            return f'<div class="row hit" style="min-height:44px;color:#5a4a34;text-decoration:line-through;text-decoration-thickness:2px">{w}: {what}</div>'
        if st == 'on':
            return (f'<div class="row hit" style="min-height:44px;background:#c4b088;padding:0 6px;border-left:6px solid #7a1e14">'
                    f'<span style="color:#2a2016">{w}: {what}</span></div>')
        return f'<div class="row hit" style="min-height:44px;color:#2a2016">{w}: {what}</div>'
    struck = ''.join(f'<div style="color:#3a2e22;{"text-decoration:line-through;text-decoration-thickness:2px" if k < 3 else ""};transform:rotate({[-1, 1, -2, 0][k]}deg)">The field: its share. Every night.</div>' for k in range(4))
    stepsh = ''.join(f'<div class="row" style="min-height:30px">{ic("check", 20) if s == "done" else "<span style=\'width:20px;height:20px;border:2px solid #3a2e22;display:inline-block\'></span>"}'
                     f'<span style="flex:1;color:#2a2016">{t}</span><span style="color:#7a1e14">{s if s not in ("done", "") else ""}</span></div>' for t, s in steps)
    bm = ['Promises', 'Town jobs', "Everett's pages", 'Names']
    if size == 'd':
        marks = ''.join(f'<div class="btn hit {"prim" if i == 0 else ""}" style="height:48px">{b}</div>' for i, b in enumerate(bm))
        body = f"""
<div style="position:absolute;left:84px;top:22px" class="row">{marks}</div>
<div class="paper old" style="position:absolute;left:70px;top:70px;width:560px;height:630px;padding:8px 16px">
  <div class="t30" style="color:#3a2e22">Grandpa's order book</div><div class="sep" style="background:#a8946c;box-shadow:none"></div>
  {''.join(ent(*e) for e in entries)}
  <div style="margin-top:10px">{struck}</div></div>
<div class="paper old" style="position:absolute;left:640px;top:70px;width:570px;height:630px;padding:8px 16px">
  <div class="t30" style="color:#2a2016">Caitlyn: 9 turnips by Saturday</div><div class="sep" style="background:#a8946c;box-shadow:none"></div>
  {stepsh}
  <p style="margin-top:12px;color:#1c2a44">She said he paid her every Saturday in turnips. Nine, never ten. I want to keep that going.</p>
  <div class="row" style="margin-top:12px;color:#2a2016">{it('seed_turnip', 32)}<span>Reward: Grandpa's seed tin</span></div>
  <div class="row" style="margin-top:12px;gap:6px">{btn('Show on the map', icon='pin')}{btn('Pin to the HUD')}</div></div>
<div style="position:absolute;left:628px;top:70px;width:14px;height:630px;background:linear-gradient(90deg,#1e140d,#523a27 40%,#1e140d)"></div>
<div style="position:absolute;right:12px;top:12px">{btn('', icon='cross')}</div>"""
    else:
        marks = ''.join(f'<div class="btn hit {"prim" if i == 0 else ""}" style="padding:0 2px">{b}</div>' for i, b in enumerate(bm))
        body = f"""
<div class="grid" style="position:absolute;left:4px;right:62px;top:4px;grid-template-columns:1fr 1fr;gap:2px">{marks}</div>
<div style="position:absolute;right:4px;top:4px">{btn('', icon='cross', style='width:52px;height:52px')}</div>
<div class="paper old" style="position:absolute;left:4px;top:100px;width:382px;height:740px;padding:6px 10px">
  <div class="t30" style="color:#3a2e22">Grandpa's order book</div><div class="sep" style="background:#a8946c;box-shadow:none"></div>
  {ent(*entries[0])}
  <div style="padding:4px 0 6px 12px">{stepsh}<p style="margin-top:6px;color:#1c2a44">Nine, never ten. I want to keep that going.</p></div>
  {''.join(ent(*e) for e in entries[1:])}
  <div style="margin-top:6px">{struck}</div></div>"""
    return page('journal', size, tod, body, scrim=True)


# ================================================================ 6. SETTINGS (settings367's groups)
def settings(size, tod):
    groups = ['Controls', 'Sound', 'Display', 'Gameplay', 'Access']

    def seg(opts, on):
        return '<div class="row" style="gap:2px">' + ''.join(btn(o, 'down' if i == on else '', style='padding:0 6px') for i, o in enumerate(opts)) + '</div>'

    def tog(on):
        return (f'<div class="hit" style="width:76px;height:44px;border:4px solid #0c0806;background:{"#6a2e0e" if on else "#261b14"};position:relative">'
                f'<div style="position:absolute;top:4px;{"right" if on else "left"}:4px;width:28px;height:28px;background:{"#f0b45a" if on else "#5e412c"};border:2px solid #0c0806"></div></div>')

    def slider(v):
        return (f'<div class="hit" style="width:200px;height:44px;position:relative"><div class="bar" style="position:absolute;top:15px;left:0;right:0"><i style="width:{v}%;background:#a85a1c"></i></div>'
                f'<div style="position:absolute;top:6px;left:calc({v}% - 12px);width:24px;height:32px;border:8px solid transparent;border-image:url(btn_normal.png) 8 fill repeat;background:#3e2c1e"></div></div>')
    rows = [('Text speed', seg(['Slow', 'Normal', 'Fast', 'At once'], 1), ''), ('Hold to run', tog(False), ''), ('Guide arrow', tog(True), ''),
            ('First-time tips', tog(True), ''), ('Gore', seg(['Full', 'Toned down'], 0), 'Toned down keeps what happened, shows less of it'),
            ('Fear on your work', seg(['Full', 'Light', 'Off'], 0), ''), ('Minigame timing', slider(50), ''), ('Save reminder', tog(False), '')]
    if size == 'd':
        rh = ''.join(f'<div class="row" style="min-height:52px;border-bottom:2px solid #261b14"><div class="col" style="gap:0;width:420px"><span>{n}</span>'
                     + (f'<span class="dim">{note}</span>' if note else '') + f'</div>{ctl}</div>' for n, ctl, note in rows)
        body = f"""
<div class="panel" style="left:170px;top:20px;width:940px;height:680px;padding:8px 14px">
  <div class="row" style="justify-content:space-between"><span class="t40 amb">Settings</span>{btn('', icon='cross')}</div>
  <div class="row" style="gap:4px;margin:4px 0 8px">{''.join(btn(g, 'down' if g == 'Gameplay' else '') for g in groups)}</div>
  {rh}
  <div class="row" style="position:absolute;left:14px;right:14px;bottom:8px;justify-content:space-between">{btn('Reset this group')}{btn('Reset all')}{btn('Done', 'prim')}</div>
</div>"""
    else:
        rh = ''.join(f'<div class="col" style="gap:4px;padding:6px 0;border-bottom:2px solid #261b14"><span>{n}</span>'
                     + (f'<span class="dim">{note}</span>' if note else '') + f'{ctl}</div>' for n, ctl, note in rows[:7])
        body = f"""
<div class="panel" style="left:0;top:0;width:390px;height:844px;padding:6px 8px">
  <div class="row" style="justify-content:space-between"><span class="t30 amb">Settings</span>{btn('', icon='cross', style='width:52px;height:52px')}</div>
  <div class="grid" style="grid-template-columns:repeat(3,1fr);gap:4px;margin:4px 0">{''.join(btn(g, 'down' if g == 'Gameplay' else '', style='padding:0 2px') for g in groups)}</div>
  {rh}</div>"""
        body = body.replace('width:200px;height:44px', 'width:300px;height:44px')
    return page('settings', size, tod, body, scrim=True)


# ================================================================ 7. THE SHOP CATALOGUE (Coyle's)
SHOP = [('seed_turnip', 'Turnip seed', 20, 0), ('seed_pumpkin', 'Pumpkin seed', 45, 0), ('seed_cabbage', 'Cabbage seed', 35, 0),
        ('seed_corn', 'Corn seed', 40, 0), ('chest', 'Chest', 120, 1), ('it_sickle', 'Sickle', 90, 0), ('can', 'Big can', 150, 0),
        ('seed_grapes', 'Grape cutting', 60, 0)]


def shop(size, tod):
    story = (f'<div class="row" style="background:#2e2016;border-left:6px solid #f0b45a;padding:4px 8px;min-height:60px">{ic("oil")}'
             f'<span style="flex:1">Lamp oil <span class="amb">for the Keeper\'s lamp</span></span>{ic("coin", 20)}<span>8</span>{btn("Buy", "prim")}</div>')
    if size == 'd':
        cards = ''.join(f'<div style="background:#261b14;border:4px solid #0c0806;padding:2px 6px;display:flex;flex-direction:column;align-items:center;gap:0">'
                        f'{it(i)}<span>{n}</span><span class="row">{ic("coin", 20)}{p}</span>'
                        f'<span class="dim">owned: {o}</span><div class="row" style="gap:4px">{btn("Buy")}' + (btn('Try it') if i == 'chest' else '') + '</div></div>'
                        for i, n, p, o in SHOP)
        body = f"""
<div class="panel" style="left:110px;top:16px;width:1060px;height:688px;padding:6px 12px">
  <div class="row" style="justify-content:space-between">
    <div class="row"><img src="portrait_s.png" style="width:56px;height:56px;border:2px solid #0c0806"><div class="col" style="gap:0"><span class="t40 amb">Coyle's General Store</span><span class="dim">Caitlyn · open till 6 pm</span></div></div>
    <div class="row">{ic('coin')}<span class="t30">126</span>{btn('', icon='cross')}</div></div>
  <div class="row" style="gap:4px;margin:6px 0">{btn('Seeds', 'down')}{btn('Tools')}{btn('Supplies')}{btn('Furniture')}</div>
  {story}
  <div class="grid" style="grid-template-columns:repeat(4,1fr);gap:6px;margin-top:6px">{cards}</div>
  <div class="row amb" style="position:absolute;left:0;right:0;bottom:2px;justify-content:center">more below ↓</div>
</div>"""
    else:
        rows = ''.join(f'<div class="row" style="background:#261b14;border:4px solid #0c0806;padding:2px 6px;min-height:60px">{it(i, 32)}'
                       f'<div class="col" style="gap:0;flex:1"><span>{n}</span><span class="dim">owned: {o}</span></div>{ic("coin", 20)}<span>{p}</span>{btn("Buy")}</div>'
                       for i, n, p, o in SHOP[:7])
        body = f"""
<div class="panel" style="left:0;top:0;width:390px;height:844px;padding:6px">
  <div class="row" style="justify-content:space-between"><div class="row"><img src="portrait_s.png" style="width:44px;height:44px;border:2px solid #0c0806"><span class="t30 amb">Coyle's</span></div>
    <div class="row">{ic('coin', 20)}<span>126</span>{btn('', icon='cross', style='width:52px;height:52px')}</div></div>
  <div class="grid" style="grid-template-columns:repeat(4,1fr);gap:4px;margin:4px 0">{btn('Seeds', 'down', style='padding:0 2px')}{btn('Tools', style='padding:0 2px')}{btn('Supply', style='padding:0 2px')}{btn('Furn.', style='padding:0 2px')}</div>
  {story}<div class="col" style="gap:4px;margin-top:6px">{rows}</div>
  <div class="row amb" style="justify-content:center">more below ↓</div></div>"""
    return page('shop', size, tod, body, scrim=True)


# ================================================================ 8. EVERETT'S MAP (W1 v3's map, framed)
def mapscreen(size, tod):
    legend = [('face', 'you'), ('arrow', 'your goal'), ('coin', 'shops'), ('lamp', 'lit porches'), ('pin', 'your pins')]
    if size == 'd':
        lg = ''.join(f'<div class="row" style="min-height:40px">' + ('<img src="face.png" style="width:32px;height:32px">' if i == 'face' else ic(i)) + f'<span>{t}</span></div>' for i, t in legend)
        body = f"""
<div class="panel" style="left:20px;top:10px;width:900px;height:700px;padding:0;overflow:hidden">
  <div style="width:868px;height:668px;background:url(map.png) -180px -240px no-repeat"></div>
  <div style="position:absolute;left:420px;top:380px;border:2px solid #f0b45a;background:#1d1510"><img src="face.png" style="width:32px;height:32px"></div></div>
<div class="panel" style="left:930px;top:10px;width:330px;height:700px;padding:8px 10px">
  <div class="row" style="justify-content:space-between"><span class="t30 amb">Everett's map</span>{btn('', icon='cross')}</div>
  <span class="dim">"It's better than the real one."</span><div class="sep"></div>{lg}<div class="sep"></div>
  <div class="row" style="gap:4px">{btn('+')}{btn('−')}{btn('Centre on me', style='flex:1')}</div>
  <div class="row" style="gap:4px;margin-top:6px">{btn('Pin here', icon='pin', style='flex:1')}</div>
  <div class="row" style="gap:4px;margin-top:6px">{btn('Show people', 'down', style='flex:1')}</div></div>"""
    else:
        body = f"""
<div class="panel" style="left:0;top:0;width:390px;height:844px;padding:0;overflow:hidden">
  <div style="width:358px;height:812px;background:url(map.png) -420px -260px no-repeat"></div>
  <div style="position:absolute;left:170px;top:400px">{ic('pin')}</div></div>
<div class="chip" style="left:8px;top:8px;height:60px;width:274px"><span class="t30 amb">Everett's map</span></div>
<div style="position:absolute;right:8px;top:8px">{btn('', icon='cross', style='width:56px;height:56px')}</div>
<div class="row" style="position:absolute;left:8px;right:8px;bottom:8px;gap:6px">{btn('+', style='width:56px;height:56px')}{btn('−', style='width:56px;height:56px')}{btn('Centre on me', style='flex:1;height:56px')}{btn('', icon='pin', style='width:56px;height:56px')}</div>"""
    return page('map', size, tod, body, scrim=True)


SCREENS = [('hud', ['day', 'night'], ['d', 'p']), ('bag', ['day'], ['d', 'p']), ('storage', ['day'], ['d', 'p']),
           ('craft', ['day'], ['d', 'p']), ('talk', ['day', 'night'], ['d', 'p']), ('journal', ['night'], ['d', 'p']),
           ('settings', ['day'], ['d', 'p']), ('shop', ['day'], ['d', 'p']), ('map', ['day'], ['d', 'p'])]
FN = {'hud': hud, 'bag': bag, 'storage': storage, 'craft': craft, 'talk': talk, 'journal': journal, 'settings': settings,
      'shop': shop, 'map': mapscreen}


def write(kit):
    for f in ('HollowPixel-Regular.ttf', 'HollowPixel-Bold.ttf'):
        shutil.copy(os.path.join(FONTS, f), os.path.join(kit, f))
    out = []
    for name, tods, sizes in SCREENS:
        for size in sizes:
            for tod in tods:
                if name == 'talk' and size == 'p' and tod == 'day':
                    continue
                fn = f'{name}_{size}_{tod}.html'
                open(os.path.join(kit, fn), 'w').write(FN[name](size, tod))
                out.append(fn)
    print(len(out), 'pages')
    return out


if __name__ == '__main__':
    write(sys.argv[1])
