"""U0 pages (round 2): the UI style sample as real HTML and CSS on the kit (u0_kit.py), the way the game builds its UI (DOM
over the canvas), at the game's screen sizes: desktop 1280x720 and phone 390x844 (css px; the phone renders at DPR 2).

  python3 u0_pages.py <kit_dir>     writes <kit_dir>/<screen>_<d|p>_<day|night>.html

Layout rules (SYSTEMS_V2 11, menu366): one pop-up at a time; on a phone every two-panel screen becomes a list that opens
a sheet; every touch target 44 css px or more; text in Hollow Pixel at whole-number scales (20/30/40 px); art at its own
size (1x) or, on the phone only, exactly half (64 px art at 32 css px = 64 device px at DPR 2).
Interactive things carry class "hit". States come from DATA, never set by hand: a recipe card's dot and its make buttons
from its have/need; a Buy button from its price against your coins; the toolbar row from the hotbar's length; a chest's
"kinds" from what is in it; what a tab shows from its filter (u0_check.py tests each against its data). A list that runs
past the screen scrolls, with a "more below" cue.
"""
import os, sys, shutil, json, math, random

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from u0_kit import COL

FONTS = os.path.join(HERE, '..', '..', '..', 'spr', 'fonts')
SIZES = {'d': (1280, 720), 'p': (390, 844)}
COINS = 126

CSS = """
@font-face{font-family:HP;src:url(HollowPixel-Regular.ttf)}
@font-face{font-family:HP;font-weight:bold;src:url(HollowPixel-Bold.ttf)}
*{box-sizing:border-box;margin:0;padding:0}
body{width:%(W)dpx;height:%(H)dpx;overflow:hidden;position:relative;font:20px/26px HP;color:%(text)s;background:#000;
  image-rendering:pixelated;-webkit-font-smoothing:none;font-kerning:none;font-variant-ligatures:none}
img{image-rendering:pixelated;display:block}
.world{position:absolute;left:0;top:0;width:%(W)dpx;height:%(H)dpx;background:url(%(bg)s) no-repeat 0 0}
.scrim{position:absolute;left:0;top:0;width:%(W)dpx;height:%(H)dpx;background:rgba(6,4,3,.62)}
.panel{position:absolute;border:16px solid transparent;border-image:url(frame_board.png) 16 repeat;background-color:%(well)s;background-image:url(well.png);padding:4px}
.panel.dk{border-image-source:url(frame_board_dark.png)}
.chip{position:absolute;border:16px solid transparent;border-image:url(frame_board.png) 16 repeat;background-color:%(well)s;padding:0 2px;display:flex;align-items:center;gap:8px}
.wear{position:absolute;pointer-events:none}
.paper{border:16px solid transparent;border-image:url(frame_paper.png) 16 repeat;background-color:%(paper)s;color:%(ink)s}
.t30{font-size:30px;line-height:36px}
.t40{font-size:40px;line-height:46px}
.dim{color:%(dim)s}.amb{color:%(amber)s}.good{color:%(good)s}.bad{color:%(bad)s}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:44px;min-width:44px;padding:0 8px;border:8px solid transparent;
  border-image:url(btn_normal.png) 8 fill repeat;background-color:#3e2c1e;color:%(btn_text)s;font:20px/26px HP;white-space:nowrap}
.btn.prim{border-image-source:url(btn_primary.png);background-color:#f0b45a;color:%(prim_text)s}
.btn.off{border-image-source:url(btn_off.png);background-color:#2e2116;color:%(dim)s}
.btn.on{border-image-source:url(btn_on.png);background-color:#a8845a;color:%(prim_text)s}
.btn.danger{border-image-source:url(btn_danger.png);background-color:#862a1e;color:%(btn_text)s}
.btn img{width:32px;height:32px}
.btn img.t{width:20px;height:20px}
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
.scroll{overflow-y:auto;scrollbar-width:none}
.scroll::-webkit-scrollbar{display:none}
.more{position:absolute;left:50%%;transform:translateX(-50%%);bottom:2px;background:#1d1510;border:2px solid #523a27;padding:0 10px;color:%(amber)s;white-space:nowrap}
.lbl{position:absolute;background:#1d1510;border:2px solid #0c0806;padding:0 6px;color:%(text)s;white-space:nowrap}
.lbl.big{color:%(amber)s;border-color:#6a2e0e}
.mk{position:absolute;border:2px solid #0c0806;background:#1d1510}
.edge{position:absolute;display:flex;align-items:center;gap:4px;background:#1d1510;border:2px solid #f0b45a;padding:0 4px;color:%(amber)s;white-space:nowrap}
"""


MORE_JS = ('<script>for(const m of document.querySelectorAll(".more")){let p=m.parentElement,sc=null;'
           'for(let e=m.previousElementSibling;e;e=e.previousElementSibling){if(e.classList.contains("scroll")){sc=e;break;}const q=e.querySelector&&e.querySelector(".scroll");if(q){sc=q;}}'
           'if(!sc)sc=p.querySelector(".scroll");if(!sc||sc.scrollHeight<=sc.clientHeight+1)m.style.display="none";}</script>')


def css(size, bg):
    W, H = SIZES[size]
    d = dict(COL)
    d.update(W=W, H=H, bg=bg)
    return CSS % d


def page(name, size, tod, body, bg=None, scrim=False, extra_css=''):
    bg = bg or (f'bg_{tod}.png' if size == 'd' else f'bg_phone_{tod}.png')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{css(size, bg)}{extra_css}</style></head>'
            f'<body class="{size} {tod}" data-screen="{name}" data-coins="{COINS}"><div class="world"></div>' +
            ('<div class="scrim"></div>' if scrim else '') + body.replace('%%', '%') + MORE_JS + '</body></html>')


def ic(n, w=32):
    return f'<img src="i_{n}.png" style="width:{w}px;height:{w}px" alt="">'


def tn(n):
    """a 16 px label icon, at its own size"""
    return f'<img class="t" src="t_{n}.png" style="width:20px;height:20px" alt="">'


def it(n, w=64):
    return f'<img src="it_{n}.png" style="width:{w}px;height:{w}px" alt="">'


def slot(item=None, n=None, cls='', w=None):
    inner = it(item, w or 64) if item else ''
    ct = f'<span class="ct">{n}</span>' if n else ''
    return f'<div class="slot hit {cls}">{inner}{ct}</div>'


def btn(label, cls='', icon=None, style='', attrs=''):
    i = ic(icon) if icon else ''
    return f'<div class="btn hit {cls}" style="{style}" {attrs}>{i}{label}</div>'


def wear(w, h, seed, n=9):
    """per-panel wear over the frame's border band (the 9-slice repeats; this never does): scuffs where hands go, a crack,
    a knot, a nail, now and then a burn; seeded by the panel, kept off the corners' brackets"""
    rng = random.Random(seed)
    out = []
    kinds = ['scuff', 'scuff', 'crack', 'knot', 'nail', 'scuff', 'crack', 'burn']
    for k in range(n):
        kd = kinds[(k + seed) % len(kinds)]
        side = rng.choice(['t', 't', 'b', 'b', 'l', 'r'])
        if kd in ('crack', 'scuff', 'burn') and side in ('l', 'r'):
            side = 't' if rng.random() < .5 else 'b'
        v = rng.randint(0, 2)
        if side in 't b':
            x = rng.randint(24, max(25, w - 44))
            pos = f'top:{2 + rng.randint(0, 6) - 16}px' if side == 't' else f'bottom:{3 + rng.randint(0, 4) - 16}px'
            pos = f'left:{x - 16}px;' + pos
        else:
            y = rng.randint(24, max(25, h - 40))
            pos = f'top:{y - 16}px;' + (f'left:{2 + rng.randint(0, 5) - 16}px' if side == 'l' else f'right:{3 + rng.randint(0, 3) - 16}px')
        out.append(f'<img class="wear" src="w_{kd}{v}.png" style="{pos}" alt="">')
    return ''.join(out)


def panel(x, y, w, h, inner, seed, cls='', style=''):
    return (f'<div class="panel {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{inner}{wear(w, h, seed)}</div>')


def chip(x, y, w, h, inner, seed, style='', cls=''):
    return f'<div class="chip {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{inner}{wear(w, h, seed, 2)}</div>'


# ================================================================ 1. THE HUD
HOT_D = ['hoe', 'can', 'pick', 'axe', 'rod', 'it_sickle', 'seed_turnip', 'seed_pumpkin', 'turnip', 'chest', None, None]
HOT_P = ['hoe', 'can', 'pick', 'axe', 'seed_turnip', 'turnip']
KEYS_D = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '-', '=']


def hud(size, tod):
    night = tod == 'night'
    sun = 'moon' if night else 'sun'
    time_ = '11:40 pm' if night else '9:20 am'
    fear = 46 if night else 8
    lamp = 'lamp' if night else 'lamp_off'
    cts = {6: 9, 7: 4, 8: 12}
    if size == 'd':
        slots = ''.join(f'<div class="col" style="gap:0;align-items:center"><span class="dim kbd" style="line-height:20px;background:#1d1510;padding:0 6px;border:2px solid #0c0806;border-bottom:0">{KEYS_D[i]}</span>'
                        f'{slot(h, cts.get(i), "sel" if i == 0 else "")}</div>' for i, h in enumerate(HOT_D))
        body = (
            chip(10, 10, 96, 108, f'<img src="face.png" style="width:48px;height:48px"><div class="row" style="gap:2px">{tn("eye")}<div class="bar fear {"t2" if night else ""}" style="width:42px"><i style="width:{fear}%%"></i></div></div>',
                 11, 'flex-direction:column;justify-content:center;gap:4px')
            + chip(110, 10, 270, 108, f'<div class="row">{ic(sun)}<span class="t30">Day 4 · Mon</span></div><div class="row" style="padding-left:40px"><span>{time_}</span></div>'
                   f'<div class="bar" style="width:168px;margin-left:2px;height:10px;background:linear-gradient(90deg,#2e2016 0 15%%,#6a4a1c 15%% 75%%,#2e2016 75%%)"><i style="left:{88 if night else 28}%%;width:4px;background:#fcdc96"></i></div>',
                   12, 'flex-direction:column;align-items:flex-start;justify-content:center;gap:2px')
            + chip(384, 10, 590, 64, f'<span class="tag">ORDER BOOK</span><span style="flex:1">9 turnips to Caitlyn, Sat</span><span class="amb">4/9</span>{ic("arrow")}', 13, cls='hit')
            + chip(980, 10, 150, 64, f'{ic("coin")}<span class="t30">{COINS}</span>', 14, cls='hit')
            + chip(980, 78, 290, 62, f'{ic(lamp)}{tn("drop")}<div class="bar oil" style="width:44px"><i style="width:70%%"></i></div>{ic("share")}{tn("check")}{ic("bounds")}<span>3/8</span>', 15, 'gap:4px', cls='hit')
            + chip(980, 144, 290, 78, f'<div class="row">{tn("bolt")}<div class="bar en" style="flex:1"><i style="width:{48 if night else 82}%%"></i></div></div>'
                   f'<div class="row">{tn("heart")}<div class="bar hp" style="flex:1"><i style="width:{64 if night else 100}%%"></i></div></div>', 16,
                   'flex-direction:column;align-items:stretch;justify-content:center;gap:6px')
            + f'<div class="row" style="position:absolute;right:10px;top:226px;gap:4px">{btn("", icon="full")}{btn("", icon="sound")}{btn("", icon="display")}</div>'
            + f'<div data-hotbar="{len(HOT_D)}" style="position:absolute;left:206px;bottom:8px;display:flex;gap:4px">{slots}</div>'
            + f'<div style="position:absolute;left:10px;bottom:10px">{btn("Menu <span class='dim kbd'>Esc</span>", icon="menu", style="height:64px")}</div>')
    else:
        # r2: the phone HUD slimmed to two rows (118 px, 14% of the screen); the Keeper's three folded into one chip that
        # opens on a tap; every meter labelled with a tiny icon
        slots = ''.join(slot(h, {4: 9, 5: 12}.get(i), 'sel' if i == 0 else '', 32) for i, h in enumerate(HOT_P))
        body = (
            chip(6, 6, 172, 64, f'<div class="col" style="gap:2px;align-items:center"><img src="face.png" style="width:24px;height:24px"><div class="row" style="gap:1px">{tn("eye")}<div class="bar fear {"t2" if night else ""}" style="width:24px;height:10px"><i style="width:{fear}%%"></i></div></div></div>'
                 f'<div class="col" style="gap:0"><div class="row" style="gap:4px">{tn(sun if False else "hourglass")}<span>Day 4</span></div><span>{time_}</span></div>', 21, 'gap:4px;padding:0')
            + chip(182, 6, 96, 64, f'{tn("coin")}<span>{COINS}</span>', 22, 'justify-content:center;gap:4px', cls='hit')
            + chip(282, 6, 102, 64, f'{ic(lamp)}<span class="dim">3/8</span><span class="amb">+</span>', 23, 'justify-content:center;gap:2px', cls='hit')
            + chip(6, 74, 236, 48, f'<span class="tag">BOOK</span><span style="flex:1">Caitlyn 4/9</span>{tn("arrow")}', 24, 'gap:4px', cls='hit')
            + chip(246, 74, 138, 48, f'<div class="col" style="gap:2px;flex:1"><div class="row" style="gap:2px">{tn("bolt")}<div class="bar en" style="flex:1;height:10px"><i style="width:{48 if night else 82}%%"></i></div></div>'
                   f'<div class="row" style="gap:2px">{tn("heart")}<div class="bar hp" style="flex:1;height:10px"><i style="width:{64 if night else 100}%%"></i></div></div></div>', 25, 'padding:0 2px')
            + '<div style="position:absolute;left:14px;bottom:166px;width:120px;height:120px;border-radius:60px;border:2px solid rgba(236,223,192,.25);background:rgba(12,8,6,.18)"></div>'
            + '<div style="position:absolute;left:54px;bottom:206px;width:40px;height:40px;border-radius:20px;background:rgba(236,223,192,.22)"></div>'
            + f'<div style="position:absolute;left:6px;bottom:74px">{btn("Menu", icon="menu", style="height:64px")}</div>'
            + f'<div style="position:absolute;right:6px;bottom:74px">{btn("Use", cls="prim", style="height:64px;width:96px")}</div>'
            + f'<div data-hotbar="{len(HOT_P)}" style="position:absolute;left:50%%;transform:translateX(-50%%);bottom:8px;display:flex;gap:6px">{slots}</div>')
        body = body.replace(tn('hourglass') + '<span>Day 4', tn('hourglass').replace('hourglass', 'arrow') + '<span>Day 4') if False else body
    return page('hud', size, tod, body)


def hudopen(size, tod):
    """the phone HUD with its chips opened by a tap: everything the desktop HUD shows that the slim phone HUD folds away"""
    base = hud('p', tod)
    lamp = 'lamp' if tod == 'night' else 'lamp_off'
    sheet = panel(6, 126, 378, 330, f"""
  <div class="row" style="justify-content:space-between"><span class="t30 amb">Today</span>{btn('', icon='cross', style='width:52px;height:52px')}</div>
  <div class="row">{ic('sun')}<span>Day 4 · Mon</span><span class="dim">9:20 am</span></div>
  <div class="row"><span class="tag">ORDER BOOK</span><span>9 turnips to Caitlyn, Sat</span></div>
  <div class="row" style="padding-left:4px"><span class="amb">4/9</span>{tn('arrow')}<span class="dim">Coyle's</span></div>
  <div class="row">{ic(lamp)}{tn('drop')}<div class="bar oil" style="width:60px"><i style="width:70%%"></i></div>{ic('share')}{tn('check')}{ic('bounds')}<span>3/8</span></div>
  <div class="row" style="gap:4px">{btn('', icon='full')}{btn('', icon='sound')}{btn('', icon='display')}</div>""", 26, style='padding:6px 10px;display:flex;flex-direction:column;gap:6px')
    return base.replace('</body>', sheet.replace('%%', '%') + '</body>')


# ================================================================ 2. THE BAG and STORAGE
TABS = ['Items', 'Social', 'Skills', 'Map', 'Calendar', 'Journal', 'Together', 'Settings']
KEYS = {'Items': 'E', 'Map': 'M', 'Journal': 'J'}
BAG_N, BAG_LOCK = 24, 12          # the game's bag today: 24 slots, the next row locked until Caitlyn's bigger pack
BAG_D = HOT_D + ['pumpkin', 'cabbage', 'corn', 'grapes', 'seed_cabbage', 'seed_corn', 'it_machete', None, None, None, None, None]
BAG_P = HOT_P + ['pumpkin', 'cabbage', 'corn', 'grapes', 'seed_cabbage', 'seed_corn', 'it_machete', 'rod', 'it_sickle', 'seed_pumpkin', 'chest'] + [None] * 7
CT_D = {6: 9, 7: 4, 8: 12, 12: 3, 13: 2, 14: 7, 15: 5, 16: 6, 17: 2}
CT_P = {4: 9, 5: 12, 6: 3, 7: 2, 8: 7, 9: 5, 10: 6, 11: 2, 15: 4}


def tabs(active, size):
    if size == 'd':
        return '<div class="row" style="gap:4px;flex-wrap:wrap">' + ''.join(
            btn(t + (f' <span class="dim kbd">{KEYS[t]}</span>' if t in KEYS and t != active else ''), 'on' if t == active else '') for t in TABS) + '</div>'
    return '<div class="grid" style="grid-template-columns:repeat(3,1fr);gap:4px">' + ''.join(
        btn(t, 'on' if t == active else '', style='padding:0 2px') for t in TABS) + '</div>'


def bag(size, tod):
    def grid(items, cts, sel, w=None):
        return (''.join(slot(items[i], cts.get(i), 'sel' if i == sel else '', w) for i in range(BAG_N))
                + ''.join(slot(None, None, 'lock', w) for _ in range(BAG_LOCK)))
    pack = '<span class="dim">24 slots · Caitlyn sells a bigger pack</span>'
    if size == 'd':
        n = len(HOT_D)
        inner = f"""
  <div class="row" style="justify-content:space-between"><span class="t40 amb">Backpack</span>{btn('', icon='cross')}</div>
  {tabs('Items', 'd')}
  <div class="row dim" style="gap:8px;margin-top:8px"><span class="amb">Toolbar</span><span>the top row</span><span class="kbd">keys 1 to 0, - and =</span></div>
  <div class="grid" data-bag="1" data-toprow="{n}" style="grid-template-columns:repeat({n},80px)">{grid(BAG_D, CT_D, 8)}</div>
  <div class="row" style="margin-top:6px">{btn('', icon='trash', cls='danger')}{btn('Sort', icon='sort')}{btn('Wardrobe')}{btn('Dye')}{pack}
    <div class="row" style="margin-left:auto;gap:6px">{tn('coin')}<span>{COINS}</span>{tn('bolt')}<span>82</span>{tn('heart')}<span>100</span></div></div>
  <div class="row" style="position:absolute;left:12px;right:12px;bottom:10px;gap:10px">
    {it('turnip')}<div class="col" style="gap:0;flex:1"><span class="t30">Turnip</span><span class="dim">Sells for 12. Caitlyn wants nine.</span></div>
    {btn('Eat')}{btn('Drop')}<span style="width:24px"></span>{btn('Save and leave')}{btn('Craft')}{btn('Close', 'prim')}</div>"""
        body = panel(12, 12, 1256, 696, inner, 31, style='padding:6px 12px')
    else:
        n = len(HOT_P)
        inner = f"""
  <div class="row" style="justify-content:space-between"><span class="t30 amb">Backpack</span>{btn('', icon='cross', style='width:52px;height:52px')}</div>
  {tabs('Items', 'p')}
  <div class="scroll" style="height:468px;margin-top:6px">
    <div class="row dim"><span class="amb">Toolbar</span><span>the top row</span></div>
    <div class="grid" data-bag="1" data-toprow="{n}" style="grid-template-columns:repeat({n},52px);gap:6px;justify-content:center">{grid(BAG_P, CT_P, 5, 32)}</div>
    <div class="row" style="margin-top:8px;gap:4px">{btn('', icon='trash', cls='danger')}{btn('Sort', icon='sort')}{btn('Wardrobe')}{btn('Dye')}</div>
    <div class="row" style="margin-top:6px;gap:6px">{pack}</div>
    <div class="row" style="margin-top:6px;gap:6px">{tn('coin')}<span>{COINS}</span>{tn('bolt')}<span>82</span>{tn('heart')}<span>100</span></div>
    <div class="row" style="margin-top:8px;gap:8px">{it('turnip')}<div class="col" style="gap:0"><span class="t30">Turnip</span><span class="dim">Sells for 12. Caitlyn wants nine.</span></div></div>
    <div class="row" style="margin-top:6px;gap:6px">{btn('Eat', style='flex:1')}{btn('Drop', style='flex:1')}</div>
  </div>
  <span class="more" style="bottom:104px">more below ↓</span>
  <div class="col" style="position:absolute;left:6px;right:6px;bottom:6px;gap:4px">
    <div class="row" style="gap:4px">{btn('Craft', style='flex:1')}{btn('Close', 'prim', style='flex:1')}</div>{btn('Save and leave')}</div>"""
        body = panel(0, 0, 390, 844, inner, 32, style='padding:6px')
    return page('bag', size, tod, body, scrim=True)


CHEST = ['turnip', 'turnip', 'pumpkin', 'cabbage', 'corn', None, 'seed_turnip', 'seed_corn'] + [None] * 16
CHEST_CT = {0: 24, 1: 24, 2: 6, 3: 3, 4: 11, 6: 15, 7: 8}


def storage(size, tod):
    kinds = len({c for c in CHEST if c})
    used = sum(1 for c in CHEST if c)
    mine = ['hoe', 'can', 'pick', 'axe', 'rod', 'turnip', 'pumpkin', 'grapes', 'seed_pumpkin', None, None, None]
    mcts = {5: 7, 6: 2, 7: 5, 8: 4}
    swatch = ''.join(f'<div class="hit" style="width:44px;height:44px;border:4px solid {"#f0b45a" if i == 1 else "#0c0806"};background:{c}"></div>'
                     for i, c in enumerate(['#5e412c', '#3a4a5e', '#5e2a22', '#3e5230']))
    info = f'<span class="dim" data-kinds="{kinds}">{used} of 24 slots · {kinds} kinds</span>'
    if size == 'd':
        cg = ''.join(slot(CHEST[i], CHEST_CT.get(i)) for i in range(24))
        mg = ''.join(slot(mine[i], mcts.get(i), 'sel' if i == 5 else '') for i in range(12))
        inner = f"""
  <div class="row" style="justify-content:space-between"><span class="t40 amb">Storage</span>{btn('', icon='cross')}</div>
  <div class="row" style="align-items:flex-start;gap:24px;margin-top:6px">
    <div class="col" style="gap:6px">
      <div class="row">{it('chest')}<div class="btn hit" style="padding:0 10px">Seed and roots chest <span class="dim">rename</span></div>{swatch}</div>
      <div class="grid" style="grid-template-columns:repeat(6,80px)">{cg}</div>{info}</div>
    <div class="col" style="gap:6px">
      <div class="row" style="height:52px"><span class="t30">Your bag</span></div>
      <div class="grid" style="grid-template-columns:repeat(4,80px)">{mg}</div>
      <div class="col" style="gap:6px;margin-top:10px">{btn('Put away', 'prim', icon='arrow')}<span class="dim" style="width:330px">puts everything from your bag that this chest already holds into it</span>{btn('Sort', icon='sort')}</div></div>
  </div>"""
        body = panel(60, 40, 1160, 640, inner, 41, style='padding:8px 12px')
    else:
        cg = ''.join(slot(CHEST[i], CHEST_CT.get(i), w=32) for i in range(24))
        mg = ''.join(slot(mine[i], mcts.get(i), 'sel' if i == 5 else '', 32) for i in range(12))
        inner = f"""
  <div class="row" style="justify-content:space-between"><span class="t30 amb">Storage</span>{btn('', icon='cross', style='width:52px;height:52px')}</div>
  <div class="row" style="margin-top:4px">{it('chest', 32)}<div class="btn hit" style="flex:1">Seed and roots chest</div></div>
  <div class="row" style="margin:6px 0;gap:6px">{swatch}{btn('rename', style='margin-left:auto')}</div>
  <div class="grid" style="grid-template-columns:repeat(6,52px);gap:6px;justify-content:center">{cg}</div>{info}
  <div class="row" style="margin:6px 0 4px"><span class="t30">Your bag</span></div>
  <div class="grid" style="grid-template-columns:repeat(6,52px);gap:6px;justify-content:center">{mg}</div>
  <span class="dim" style="display:block;margin-top:6px">puts everything from your bag that this chest already holds into it</span>
  <div class="row" style="position:absolute;left:6px;right:6px;bottom:6px;gap:6px">{btn('Put away', 'prim', icon='arrow', style='flex:2')}{btn('Sort', icon='sort', style='flex:1')}</div>"""
        body = panel(0, 0, 390, 844, inner, 42, style='padding:6px')
    return page('storage', size, tod, body, scrim=True)


# ================================================================ 3. THE BENCH (SYSTEMS_V2 11.1): states from the data
MATS = {'board': ('plank', 'Board', 12), 'nail': ('nail', 'Iron nail', 6), 'rope': ('rope', 'Rope', 2), 'seed': ('check', 'Dried seed', 9),
        'iron': ('nail', 'Iron bar', 0), 'reed': ('rope', 'Cane', 3)}
RECIPES = [  # (item, name, kind, needs {mat: n}, lock note or '', new)
    ('chest', 'Chest', 'furniture', {'board': 20, 'nail': 4, 'rope': 1}, '', False),
    ('seed_turnip', 'Turnips', 'farm', {'seed': 3}, '', True),
    ('it_sickle', 'Sickle', 'tool', {'iron': 1, 'board': 1}, '', False),
    ('seed_pumpkin', 'Pumpkins', 'farm', {'seed': 4}, '', False),
    ('it_club', 'Club', 'tool', {'board': 2}, 'Gideon', False),
    ('can', 'Big can', 'tool', {'iron': 2}, '', False),
    ('seed_corn', 'Corn', 'farm', {'seed': 6}, 'Fair', False),
    ('rod', 'Rod', 'tool', {'reed': 2, 'rope': 1}, '', False),
    ('it_machete', 'Machete', 'tool', {'iron': 1}, 'Hollis', False),
]
PICK = 'Chest'


def state(r):
    if r[4]:
        return 'lock'
    return 'ok' if all(MATS[m][2] >= n for m, n in r[3].items()) else 'no'


def card(r, size):
    item, name, kind, need, lock, new = r
    st = state(r)
    have = [MATS[m][2] for m in need]
    nd_ = list(need.values())
    dot = {'ok': '<span class="good">●</span>', 'no': '<span class="dim">○</span>', 'lock': ''}[st]
    data = f'data-card="{name}" data-kind="{kind}" data-state="{st}" data-have="{have}" data-need="{nd_}"'
    sel = name == PICK
    if size == 'd':
        inner = (f'<div class="slot {"lock" if st == "lock" else ""}" style="margin:0 auto">{it(item) if st != "lock" else ic("lock")}</div>'
                 f'<div class="row" style="justify-content:center;gap:4px">{dot}<span class="{"dim" if st != "ok" else ""}">{name}</span></div>'
                 + (f'<span class="dim" style="text-align:center">from {lock}</span>' if st == 'lock' else '')
                 + ('<span class="new" style="position:absolute;right:4px;top:4px">new</span>' if new else ''))
        return (f'<div class="hit" {data} style="position:relative;width:132px;height:150px;background:#261b14;border:4px solid {"#f0b45a" if sel else "#0c0806"};'
                f'padding:6px 2px;display:flex;flex-direction:column;gap:4px">{inner}</div>')
    return (f'<div class="hit row" {data} style="height:60px;flex:none;background:#261b14;border:4px solid {"#f0b45a" if sel else "#0c0806"};padding:0 8px">'
            f'{it(item, 32) if st != "lock" else ic("lock")}{dot}<span class="{"dim" if st != "ok" else ""}" style="flex:1">{name}</span>'
            + (f'<span class="dim">from {lock}</span>' if st == 'lock' else '') + ('<span class="new">new</span>' if new else '') + '</div>')


def picked(size):
    r = next(x for x in RECIPES if x[1] == PICK)
    st = state(r)
    rows = ''
    short = []
    for m, n in r[3].items():
        icn, nm, have = MATS[m]
        rows += f'<div class="row">{ic(icn)}<span style="flex:1">{nm}</span><span class="{"good" if have >= n else "bad"}">{have}/{n}</span></div>'
        if have < n:
            short.append(f'{n - have} {nm.lower()}s' if not nm.endswith('s') else f'{n - have} {nm.lower()}')
    can = st == 'ok'
    need_lbl = 'Need ' + ', '.join(short) if short else ''
    act = (btn('By hand', '' if can else 'off', style='flex:1', attrs=f'data-make="{int(can)}"')
           + btn('Set it going' if can else need_lbl, 'prim' if can else 'off', style='flex:1.4', attrs=f'data-make="{int(can)}"'))
    where = '<span class="dim">Short of boards: chop deadwood, or Hollis sells them.</span>' if short else ''
    return r, rows, where, act


def craft(size, tod):
    r, needs, where, act = picked(size)
    filt = 'all'
    tabsd = ''.join(btn(t, 'on' if t.lower() == filt else '', attrs=f'data-filter="{t.lower()}"') for t in ('All', 'Tools', 'Farm', 'Furniture'))
    queue = (f'<div class="row hit" style="background:#2e3e1e;border:4px solid #0c0806;height:60px;padding:0 8px;flex:1">{it("seed_turnip", 32 if size == "p" else 64) if False else ic("check")}<span class="good">Turnips: done, tap</span></div>'
             f'<div class="row hit" style="background:#261b14;border:4px solid #0c0806;height:60px;padding:0 8px;flex:1">{ic("hourglass")}<span>Rod: 1 h 20</span></div>'
             f'<div class="row hit" style="background:#1d1510;border:4px dashed #3e2c1e;height:60px;padding:0 8px;flex:1;justify-content:center"><span class="dim">empty</span></div>')
    if size == 'd':
        cards = ''.join(card(x, size) for x in RECIPES)
        inner = f"""
  <div class="row" style="justify-content:space-between">
    <div class="row"><img src="portrait_xs.png" style="width:48px;height:48px;border:2px solid #0c0806"><span class="t40 amb">Grandpa's workbench</span></div>
    {btn('', icon='cross')}</div>
  <div class="row" style="gap:4px;margin-top:4px" data-tabs="bench">{tabsd}
    <div class="btn hit" style="width:200px;justify-content:flex-start">{tn('search')}<span class="dim">search</span></div>
    {btn(tn('check') + ' Can make')}{btn('Sort: new')}</div>
  <div class="row" style="align-items:flex-start;gap:12px;margin-top:8px">
    <div class="grid" data-filtered="{filt}" style="grid-template-columns:repeat(4,132px);gap:6px">{cards}</div>
    <div class="panel dk" style="position:relative;left:auto;top:auto;width:600px;height:470px;padding:8px;display:flex;flex-direction:column;gap:8px">
      <div class="row">{it(r[0])}<div class="col" style="gap:2px"><span class="t30">{r[1]}</span><span class="dim">Holds 24 things. Name it, pick its colour.</span></div></div>
      <div class="sep"></div>{needs}{where}
      <div class="row">{ic('hourglass')}<span>3 h</span><span class="dim" style="margin-left:12px">makes 1</span>
        <div class="row" style="margin-left:auto;gap:4px">{btn('−')}<span class="t30" style="width:32px;text-align:center">1</span>{btn('+')}</div></div>
      <div class="row" style="margin-top:auto">{act}</div>{wear(600, 470, 52, 3)}</div>
  </div>
  <div class="row" style="position:absolute;left:10px;right:10px;bottom:8px;gap:6px"><span class="amb" style="width:70px">Queue</span>{queue}</div>"""
        body = panel(30, 16, 1220, 688, inner, 51, style='padding:6px 10px')
    else:
        cards = ''.join(card(x, size) for x in RECIPES)
        tabsp = ''.join(btn(t, 'on' if t.lower() == filt else '', style='padding:0 2px', attrs=f'data-filter="{t.lower()}"') for t in ('All', 'Tools', 'Farm', 'Furniture'))
        qp = queue.replace('height:60px', 'height:52px;flex:none')
        inner = f"""
  <div class="row" style="justify-content:space-between;align-items:flex-start"><div class="row"><img src="portrait_xs.png" style="width:48px;height:48px;border:2px solid #0c0806"><span class="t30 amb" style="width:220px">Grandpa's workbench</span></div>{btn('', icon='cross', style='width:52px;height:52px')}</div>
  <div class="grid" style="grid-template-columns:1fr 1fr 1fr;gap:4px;margin:4px 0" data-tabs="bench">{tabsp}{btn(tn('check') + ' Can make', style='grid-column:span 2')}</div>
  <div class="row" style="gap:4px;margin-bottom:4px"><div class="btn hit" style="flex:1;justify-content:flex-start">{tn('search')}<span class="dim">search</span></div>{btn('Sort: new')}</div>
  <div class="col scroll" data-filtered="{filt}" style="gap:4px;height:168px">{cards}</div>
  <span class="more">more below ↓</span>"""
        sheet = f"""
  <div style="width:60px;height:6px;background:#523a27;margin:0 auto 4px"></div>
  <div class="col scroll" style="gap:6px;height:368px">
  <div class="row">{it(r[0])}<div class="col" style="gap:0"><span class="t30">{r[1]}</span><span class="dim">Holds 24 things. Name it, pick its colour.</span></div></div>
  {needs}{where}
  <div class="row">{ic('hourglass')}<span>3 h</span><span class="dim">makes 1</span><div class="row" style="margin-left:auto;gap:4px">{btn('−')}<span class="t30">1</span>{btn('+')}</div></div>
  <div class="row" style="gap:6px">{act}</div>
  <span class="amb">Queue</span><div class="col" style="gap:4px">{qp}</div></div>
  <span class="more">more below ↓</span>"""
        body = (panel(0, 0, 390, 470, inner, 53, style='padding:6px')
                + panel(0, 462, 390, 382, sheet.replace('height:368px', 'height:310px'), 54, cls='sheet', style='padding:6px;box-shadow:0 -8px 0 rgba(0,0,0,.5)'))
    return page('craft', size, tod, body, scrim=True)


# ================================================================ 4. TALK
def talk(size, tod):
    line = "He paid every Saturday in turnips. Nine, never ten. I'd like to keep that going, if you'll bring them."
    ch = ["I'll bring nine by Saturday.", "What was he like?", "(Say nothing.)"]
    if size == 'd':
        chs = ''.join(btn(f'<span class="amb">{i + 1}</span> {c}', style='justify-content:flex-start;width:100%') for i, c in enumerate(ch))
        inner = f"""
  <div style="position:absolute;left:-4px;top:-150px"><div class="panel" style="position:relative;left:auto;top:auto;padding:0"><img src="portrait.png" style="width:160px;height:160px"></div>
    <span style="position:absolute;left:24px;top:64px;color:#b8a684" class="t30">PORTRAIT</span></div>
  <div class="row" style="margin-left:180px"><span class="t30 amb">Caitlyn Coyle</span><span class="dim">the store</span></div>
  <p style="margin:6px 0 10px 180px;min-height:52px">{line} <span class="amb">↓</span></p>
  <div class="col" style="gap:4px">{chs}</div>"""
        body = panel(180, 404, 920, 300, inner, 61, style='padding:8px 12px')
    else:
        chs = ''.join(btn(f'<span class="amb">{i + 1}</span> {c}', style='justify-content:flex-start;width:100%;height:52px') for i, c in enumerate(ch))
        inner = f"""
  <div class="row" style="align-items:flex-start">
    <div style="position:relative;flex:none"><div class="panel" style="position:relative;left:auto;top:auto;padding:0"><img src="portrait_s.png" style="width:96px;height:96px"></div>
      <span style="position:absolute;left:18px;top:52px;color:#b8a684">PORTRAIT</span></div>
    <div class="col" style="gap:0"><span class="t30 amb">Caitlyn Coyle</span><span class="dim">the store</span></div></div>
  <p style="margin:8px 0 10px">{line} <span class="amb">↓</span></p>
  <div class="col" style="gap:4px">{chs}</div>"""
        body = panel(4, 340, 382, 500, inner, 62, style='padding:6px 8px')
    return page('talk', size, tod, body)


# ================================================================ 5. THE ORDER BOOK
def stains(seed, w, h, avoid):
    """the paper's own marks, different on every page and kept OFF the text: a ring where a cup stood, a few foxing spots,
    a water bloom, each placed by its own seed in the page's margins (avoid: the text's box)"""
    rng = random.Random(seed)
    out = []
    ax0, ay0, ax1, ay1 = avoid
    tries = 0
    while len(out) < 5 and tries < 200:
        tries += 1
        kind = ['ring', 'fox', 'fox', 'bloom', 'fox'][len(out)]
        r = {'ring': rng.randint(30, 44), 'fox': rng.randint(3, 7), 'bloom': rng.randint(28, 44)}[kind]
        x, y = rng.randint(r, w - r), rng.randint(r, h - r)
        if not (x + r < ax0 or x - r > ax1 or y + r < ay0 or y - r > ay1):
            continue
        if kind == 'ring':
            g = f'radial-gradient(circle,transparent {r - 5}px,rgba(122,90,48,.30) {r - 4}px,rgba(122,90,48,.22) {r}px,transparent {r + 1}px)'
        elif kind == 'bloom':
            g = f'radial-gradient(ellipse,rgba(106,74,36,.18) 0 {r * .6:.0f}px,rgba(106,74,36,.08) {r * .6:.0f}px {r}px,transparent {r + 1}px)'
        else:
            g = f'radial-gradient(circle,rgba(106,74,36,.32) 0 {r // 2}px,rgba(106,74,36,.14) {r // 2}px {r}px,transparent {r + 1}px)'
        ry = r if kind != 'bloom' else int(r * .7)
        out.append(f'<div style="position:absolute;left:{x - r}px;top:{y - ry}px;width:{2 * r}px;height:{2 * ry}px;background:{g};pointer-events:none"></div>')
    return ''.join(out)


def journal(size, tod):
    entries = [('Caitlyn', '9 turnips by Saturday', 'on'), ('Hollis', 'his jack back', 'done'), ('Agnes', 'kindling before frost', ''),
               ('the church', 'pumpkins for the Supper', ''), ('Ezra', 'feed for the hens', ''), ('Gideon', 'the tools to sharpen', '')]
    steps = [('Plant the turnip seed', 'done'), ('Water them every day', 'done'), ('Pull nine turnips', '4/9'), ("Take them to Coyle's by Saturday", '')]

    def ent(w, what, st):
        if st == 'done':
            return f'<div class="row hit" style="min-height:44px;color:#5a4a34;text-decoration:line-through;text-decoration-thickness:2px">{w}: {what}</div>'
        if st == 'on':
            return f'<div class="row hit" style="min-height:44px;background:#c4b088;padding:0 6px;border-left:6px solid #7a1e14"><span style="color:#2a2016">{w}: {what}</span></div>'
        return f'<div class="row hit" style="min-height:44px;color:#2a2016">{w}: {what}</div>'
    struck = ''.join(f'<div style="color:#3a2e22;{"text-decoration:line-through;text-decoration-thickness:2px" if k < 3 else ""};transform:rotate({[-1, 1, -2, 0][k]}deg)">The field: its share. Every night.</div>' for k in range(4))
    box = "<span style='width:16px;height:16px;border:2px solid #3a2e22;display:inline-block;flex:none'></span>"
    stepsh = ''.join(f'<div class="row" style="min-height:30px">{tn("check") if s == "done" else box}'
                     f'<span style="flex:1;color:#2a2016">{t}</span><span style="color:#7a1e14">{s if s not in ("done", "") else ""}</span></div>' for t, s in steps)
    bm = ['Promises', 'Town jobs', "Everett's pages", 'Names']
    reward = (f'<div class="row" style="margin-top:10px;color:#2a2016">{tn("coin")}<span>Reward: Grandpa\'s seed tin</span></div>'
              + (f'<div class="row" style="margin-top:8px;gap:6px">{btn("Show on the map", icon="pin")}{btn("Pin to the HUD")}</div>' if size == 'd' else
                 f'<div class="col" style="margin-top:8px;gap:4px">{btn("Show on the map", icon="pin")}{btn("Pin to the HUD")}</div>'))
    if size == 'd':
        marks = ''.join(f'<div class="btn hit {"on" if i == 0 else ""}" style="height:48px">{b}</div>' for i, b in enumerate(bm))
        body = f"""
<div style="position:absolute;left:84px;top:22px" class="row">{marks}</div>
<div class="paper" style="position:absolute;left:70px;top:70px;width:560px;height:630px;padding:8px 16px">{stains(71, 528, 598, (0, 0, 480, 470))}
  <div class="t30" style="color:#3a2e22">Grandpa's order book</div><div class="sep" style="background:#a8946c;box-shadow:none"></div>
  {''.join(ent(*e) for e in entries)}
  <div style="margin-top:10px">{struck}</div></div>
<div class="paper" style="position:absolute;left:640px;top:70px;width:570px;height:630px;padding:8px 16px">{stains(83, 538, 598, (0, 0, 538, 420))}
  <div class="t30" style="color:#2a2016">Caitlyn: 9 turnips by Saturday</div><div class="sep" style="background:#a8946c;box-shadow:none"></div>
  {stepsh}
  <p style="margin-top:12px;color:#1c2a44">She said he paid her every Saturday in turnips. Nine, never ten. I want to keep that going.</p>
  {reward}</div>
<div style="position:absolute;left:628px;top:70px;width:14px;height:630px;background:linear-gradient(90deg,#1e140d,#523a27 40%,#1e140d)"></div>
<div style="position:absolute;right:12px;top:12px">{btn('', icon='cross')}</div>"""
    else:
        mk = [f'<div class="btn hit {"on" if i == 0 else ""}" style="padding:0 8px">{b}</div>' for i, b in enumerate(bm)]
        inner = f"""
  <div class="row" style="gap:4px">{mk[0]}{mk[1]}{btn('', icon='cross', style='width:52px;height:52px;margin-left:auto')}</div>
  <div class="row" style="gap:4px;margin-top:4px">{mk[2]}{mk[3]}</div>
  <div class="paper scroll" style="position:relative;margin-top:6px;height:660px;padding:6px 10px">
    <div style="position:relative">{stains(91, 300, 1200, (0, 0, 300, 1200))}
    <div class="t30" style="color:#3a2e22">Grandpa's order book</div><div class="sep" style="background:#a8946c;box-shadow:none"></div>
    {ent(*entries[0])}
    <div style="padding:4px 0 6px 12px">{stepsh}<p style="margin-top:6px;color:#1c2a44">She said he paid her every Saturday in turnips. Nine, never ten. I want to keep that going.</p>{reward}</div>
    {''.join(ent(*e) for e in entries[1:])}
    <div style="margin-top:6px">{struck}</div></div></div>
  <span class="more">more below ↓</span>"""
        body = panel(0, 0, 390, 844, inner, 95, style='padding:6px')
    return page('journal', size, tod, body, scrim=True)


# ================================================================ 6. SETTINGS
def settings(size, tod):
    groups = ['Controls', 'Sound', 'Display', 'Gameplay', 'Access']

    def seg(opts, on):
        return '<div class="row" style="gap:2px">' + ''.join(btn(o, 'on' if i == on else '', style='padding:0 6px') for i, o in enumerate(opts)) + '</div>'

    def tog(on):
        return (f'<div class="hit" style="width:76px;height:44px;border:4px solid #0c0806;background:{"#6a2e0e" if on else "#261b14"};position:relative">'
                f'<div style="position:absolute;top:4px;{"right" if on else "left"}:4px;width:28px;height:28px;background:{"#f0b45a" if on else "#5e412c"};border:2px solid #0c0806"></div></div>')

    def slider(v, w=200):
        return (f'<div class="hit" style="width:{w}px;height:44px;position:relative"><div class="bar" style="position:absolute;top:15px;left:0;right:0"><i style="width:{v}%;background:#a85a1c"></i></div>'
                f'<div style="position:absolute;top:6px;left:calc({v}% - 12px);width:24px;height:32px;border:8px solid transparent;border-image:url(btn_normal.png) 8 fill repeat;background:#3e2c1e"></div></div>')
    rows = [('Text speed', seg(['Slow', 'Normal', 'Fast', 'At once'], 1), ''), ('Hold to run', tog(False), ''), ('Guide arrow', tog(True), ''),
            ('First-time tips', tog(True), ''), ('Gore', seg(['Full', 'Toned down'], 0), 'Toned down keeps what happened, shows less of it'),
            ('Fear on your work', seg(['Full', 'Light', 'Off'], 0), ''), ('Minigame timing', None, ''), ('Save reminder', tog(False), '')]
    if size == 'd':
        rh = ''.join(f'<div class="row" style="min-height:52px;border-bottom:2px solid #261b14"><div class="col" style="gap:0;width:420px"><span>{n}</span>'
                     + (f'<span class="dim">{note}</span>' if note else '') + f'</div>{ctl or slider(50)}</div>' for n, ctl, note in rows)
        inner = f"""
  <div class="row" style="justify-content:space-between"><span class="t40 amb">Settings</span>{btn('', icon='cross')}</div>
  <div class="row" style="gap:4px;margin:4px 0 8px">{''.join(btn(g, 'on' if g == 'Gameplay' else '') for g in groups)}</div>
  {rh}
  <div class="row" style="position:absolute;left:14px;right:14px;bottom:8px;justify-content:space-between">{btn('Reset this group')}{btn('Reset all')}{btn('Done', 'prim')}</div>"""
        body = panel(170, 20, 940, 680, inner, 71, style='padding:8px 14px')
    else:
        rh = ''.join(f'<div class="col" style="gap:4px;padding:6px 0;border-bottom:2px solid #261b14"><span>{n}</span>'
                     + (f'<span class="dim">{note}</span>' if note else '') + f'{ctl or slider(50, 300)}</div>' for n, ctl, note in rows)
        inner = f"""
  <div class="row" style="justify-content:space-between"><span class="t30 amb">Settings</span>{btn('', icon='cross', style='width:52px;height:52px')}</div>
  <div class="grid" style="grid-template-columns:repeat(3,1fr);gap:4px;margin:4px 0">{''.join(btn(g, 'on' if g == 'Gameplay' else '', style='padding:0 2px') for g in groups)}</div>
  <div class="scroll grow" style="height:600px;padding-bottom:30px">{rh}
    <div class="col" style="margin-top:10px;gap:6px">{btn('Reset this group')}{btn('Reset all')}</div>
    <div class="row" style="margin-top:6px">{btn('Done', 'prim', style='flex:1')}</div></div>
  <span class="more">more below ↓</span>"""
        body = panel(0, 0, 390, 844, inner, 72, style='padding:6px 8px')
    return page('settings', size, tod, body, scrim=True)


# ================================================================ 7. THE SHOP: Buy from the price against your coins
SHOP = [('seed_turnip', 'Turnip seed', 20, 0, 'seeds'), ('seed_pumpkin', 'Pumpkin seed', 45, 0, 'seeds'), ('seed_cabbage', 'Cabbage seed', 35, 0, 'seeds'),
        ('seed_corn', 'Corn seed', 40, 0, 'seeds'), ('chest', 'Chest', 120, 1, 'furniture'), ('it_sickle', 'Sickle', 90, 0, 'tools'),
        ('can', 'Big can', 150, 0, 'tools'), ('seed_grapes', 'Grape cutting', 60, 0, 'seeds')]


def buy(p, style=''):
    ok = p <= COINS
    return btn('Buy' if ok else 'Short', '' if ok else 'off', style=style, attrs=f'data-price="{p}" data-buy="{int(ok)}"')


def shop(size, tod):
    filt = 'all'
    story = (f'<div class="row" style="background:#2e2016;border-left:6px solid #f0b45a;padding:4px 8px;min-height:60px">{ic("oil")}'
             f'<span style="flex:1">Lamp oil <span class="amb">for the Keeper\'s lamp</span></span>{tn("coin")}<span>8</span>{btn("Buy", "prim", attrs="data-price=8 data-buy=1")}</div>')
    tabs_ = [('All', 'all'), ('Seeds', 'seeds'), ('Tools', 'tools'), ('Supplies', 'supplies'), ('Furniture', 'furniture')]
    if size == 'd':
        cards = ''.join(f'<div data-kind="{k}" style="background:#261b14;border:4px solid #0c0806;padding:2px 6px;display:flex;flex-direction:column;align-items:center;gap:0">'
                        f'{it(i)}<span>{n}</span><span class="row">{tn("coin")}{p}</span><span class="dim">owned: {o}</span><div class="row" style="gap:4px">{buy(p)}'
                        + (btn('Try it') if k == 'furniture' else '') + '</div></div>' for i, n, p, o, k in SHOP)
        inner = f"""
  <div class="row" style="justify-content:space-between">
    <div class="row"><img src="portrait_xs.png" style="width:48px;height:48px;border:2px solid #0c0806"><div class="col" style="gap:0"><span class="t40 amb">Coyle's General Store</span><span class="dim">Caitlyn · open till 6 pm</span></div></div>
    <div class="row">{ic('coin')}<span class="t30">{COINS}</span>{btn('', icon='cross')}</div></div>
  <div class="row" style="gap:4px;margin:6px 0">{''.join(btn(t, 'on' if f == filt else '', attrs=f'data-filter="{f}"') for t, f in tabs_)}</div>
  {story}
  <div class="grid" data-filtered="{filt}" style="grid-template-columns:repeat(4,1fr);gap:6px;margin-top:6px">{cards}</div>
  <span class="more">more below ↓</span>"""
        body = panel(110, 16, 1060, 688, inner, 81, style='padding:6px 12px')
    else:
        def prow(i, n, p, o, k):
            acts = (f'<div class="col" style="gap:4px">{buy(p)}{btn("Try it")}</div>' if k == 'furniture' else buy(p))
            return (f'<div data-kind="{k}" class="row" style="flex:none;background:#261b14;border:4px solid #0c0806;padding:2px 6px;min-height:60px">{it(i, 32)}'
                    f'<div class="col" style="gap:0;flex:1"><span>{n}</span><span class="dim">owned: {o}</span></div>{tn("coin")}<span>{p}</span>{acts}</div>')
        rows = ''.join(prow(*x) for x in SHOP)
        inner = f"""
  <div class="row" style="justify-content:space-between;align-items:flex-start"><div class="row"><img src="portrait_xs.png" style="width:48px;height:48px;border:2px solid #0c0806"><span class="t30 amb" style="width:230px">Coyle's General Store</span></div>
    {btn('', icon='cross', style='width:52px;height:52px')}</div>
  <div class="row" style="justify-content:space-between"><span class="dim">Caitlyn · open till 6 pm</span><div class="row" style="gap:4px">{tn('coin')}<span>{COINS}</span></div></div>
  <div class="grid" style="grid-template-columns:repeat(3,1fr);gap:4px;margin:4px 0">{''.join(btn(t, 'on' if f == filt else '', style='padding:0 2px', attrs=f'data-filter="{f}"') for t, f in tabs_)}</div>
  {story}<div class="col scroll" data-filtered="{filt}" style="gap:4px;margin-top:6px;height:470px">{rows}</div>
  <span class="more">more below ↓</span>"""
        body = panel(0, 0, 390, 844, inner, 82, style='padding:6px')
    return page('shop', size, tod, body, scrim=True)


# ================================================================ 8. EVERETT'S MAP: real labels at 20 px, markers that match the legend
def map_layer(ox, oy, vw, vh, size):
    meta = json.load(open(os.path.join(KITDIR, 'map_bare.png.json')))
    S = meta['S']
    rects = []
    out = []

    def place(txt, x, y, big):
        w = len(txt) * 12 + 16
        h = 30
        x = int(min(max(4, x - w / 2), vw - w - 4))
        y = int(min(max(4, y - h / 2), vh - h - 4))
        for (a, b, c, d) in rects:
            if not (x + w < a or x > c or y + h < b or y > d):
                return
        rects.append((x - 2, y - 2, x + w + 2, y + h + 2))
        out.append(f'<span class="lbl {"big" if big else ""}" style="left:{x}px;top:{y}px">{txt}</span>')
    for (nm, x, y) in meta['names']:
        X, Y = x * S - ox, y * S - oy
        if 0 <= X < vw and 0 <= Y < vh:
            place(nm.title().replace("'S", "'s"), X, Y, True)
    keep = ("Grandpa's farmhouse", "Coyle's store", 'the church', "Agnes's", 'post office', "Pruitt's", 'the lookout', 'the falls')
    bpos = {}
    for (lab, x, y) in meta['buildings']:
        bpos[lab] = (x * S - ox, y * S - oy)
        if lab in keep:
            X, Y = bpos[lab]
            if 0 <= X < vw and 0 <= Y + 22 < vh:
                place(lab, X, Y + 22, False)
    return out, rects, bpos


MK_RECTS = []


EDGE_DONE = set()
MK_ICON = {'goal': 'arrow', 'shop': 'coin', 'porch': 'lamp', 'pin': 'pin'}
MK_WORD = {'goal': 'goal', 'shop': 'shop', 'porch': 'porch', 'pin': 'pin'}


def marker(x, y, kind, vw, vh, size='d'):
    """a mark ON the map where the thing is, nudged clear of the marks and labels already placed. A thing outside the view
    is never pinned to the frame (it would read as being there): it gets an EDGE marker instead, a tab on the frame's edge
    with an arrow pointing out toward it and a word saying what it is, set apart from the on-map marks by its amber border"""
    sz = (52 if size == 'd' else 28) if kind == 'you' else 36
    if not (0 <= x < vw and 0 <= y < vh):
        dx = 1 if x >= vw else (-1 if x < 0 else 0)
        dy = 1 if y >= vh else (-1 if y < 0 else 0)
        arrow = '→' if dx > 0 else '←' if dx < 0 else ('↓' if dy > 0 else '↑')
        if (kind, dx, dy) in EDGE_DONE:          # one tab per kind and direction (two shops that way: one "shop" tab)
            return ''
        EDGE_DONE.add((kind, dx, dy))
        word = MK_WORD[kind]
        w = 32 + 8 + 12 * (len(word) + 1) + 12
        h = 40
        ex = vw - w - 2 if dx > 0 else (2 if dx < 0 else int(min(max(2, x - w / 2), vw - w - 2)))
        ey = vh - h - 2 if dy > 0 else (2 if dy < 0 else int(min(max(2, y - h / 2), vh - h - 2)))
        for step in [0, 44, -44, 88, -88, 132, -132, 176, -176, 220, -220]:
            ny = int(min(max(2, ey + (step if dx else 0)), vh - h - 2))
            nx = int(min(max(2, ex + (step if not dx else 0)), vw - w - 2))
            if not any(not (nx + w < a_ or nx > c or ny + h < b_ or ny > d) for (a_, b_, c, d) in MK_RECTS):
                ex, ey = nx, ny
                break
        MK_RECTS.append((ex - 2, ey - 2, ex + w + 2, ey + h + 2))
        inner = (f'{ic(MK_ICON[kind])}<span>{word} {arrow}</span>' if dx >= 0 else f'<span>{arrow} {word}</span>{ic(MK_ICON[kind])}')
        return f'<div class="edge" data-edge="{kind}" style="left:{ex}px;top:{ey}px;height:{h}px">{inner}</div>'
    x, y = int(min(max(2, x - sz / 2), vw - sz - 2)), int(min(max(2, y - sz / 2), vh - sz - 2))
    for step in [(0, 0), (0, -40), (40, 0), (-40, 0), (0, 40), (40, -40), (-40, -40), (80, 0), (-80, 0), (0, -80)]:
        nx, ny = int(min(max(2, x + step[0]), vw - sz - 2)), int(min(max(2, y + step[1]), vh - sz - 2))
        if not any(not (nx + sz < a_ or nx > c or ny + sz < b_ or ny > d) for (a_, b_, c, d) in MK_RECTS):
            x, y = nx, ny
            break
    MK_RECTS.append((x - 2, y - 2, x + sz + 2, y + sz + 2))
    if kind == 'you':
        fw = 48 if size == 'd' else 24
        return f'<div class="mk" style="left:{x}px;top:{y}px;border-color:#f0b45a"><img src="face.png" style="width:{fw}px;height:{fw}px"></div>'
    return f'<div class="mk" data-mark="{kind}" style="left:{x}px;top:{y}px">{ic(MK_ICON[kind])}</div>'


def mapscreen(size, tod):
    legend = [('you', 'you'), ('goal', 'your goal'), ('shop', 'shops'), ('porch', 'lit porches'), ('pin', 'your pins')]
    if size == 'd':
        vw, vh, ox, oy = 868, 668, 300, 300
    else:
        vw, vh, ox, oy = 358, 470, 470, 470
    labels, rects, bp = map_layer(ox, oy, vw, vh, size)
    MK_RECTS[:] = list(rects)
    EDGE_DONE.clear()
    fh = bp.get("Grandpa's farmhouse", (vw * .3, vh * .6))
    cs = bp.get("Coyle's store", (vw * .7, vh * .4))
    pr = bp.get("Pruitt's", (cs[0] - 40, cs[1] + 10))
    ag = bp.get("Agnes's", (cs[0] - 30, cs[1] - 20))
    po = bp.get('post office', (cs[0] + 30, cs[1] - 20))
    marks = (marker(fh[0], fh[1] - 30, 'you', vw, vh, size) + marker(fh[0] + 90, fh[1] - 140, 'pin', vw, vh)
             + marker(cs[0] + 26, cs[1] - 34, 'goal', vw, vh) + marker(cs[0] - 10, cs[1] - 34, 'shop', vw, vh)
             + marker(pr[0], pr[1] - 30, 'shop', vw, vh) + marker(ag[0] - 20, ag[1] - 30, 'porch', vw, vh) + marker(po[0] + 12, po[1] - 30, 'porch', vw, vh))
    mapdiv = (f'<div style="position:relative;width:{vw}px;height:{vh}px;overflow:hidden;background:url(map_bare.png) -{ox}px -{oy}px no-repeat">'
              + ''.join(labels) + marks + '</div>')

    def lg(k, t, fw=48):
        icon = f'<img src="face.png" style="width:{fw}px;height:{fw}px">' if k == 'you' else ic(MK_ICON[k])
        return f'<div class="row" data-legend="{k}" style="min-height:40px;gap:6px">{icon}<span>{t}</span></div>'
    quote = '<span class="dim">"It\'s better than the real one."</span>'
    if size == 'd':
        body = (panel(20, 10, 900, 700, mapdiv, 91, style='padding:0')
                + panel(930, 10, 330, 700, f"""
  <div class="row" style="justify-content:space-between"><span class="t30 amb">Everett's map</span>{btn('', icon='cross')}</div>
  {quote}<div class="sep"></div>{''.join(lg(*l) for l in legend)}<div class="sep"></div>
  <div class="row" style="gap:4px">{btn('+')}{btn('−')}{btn('Centre on me', style='flex:1')}</div>
  <div class="row" style="gap:4px;margin-top:6px">{btn('Pin here', icon='pin', style='flex:1')}</div>
  <div class="row" style="gap:4px;margin-top:6px">{btn('Show people', 'on', style='flex:1')}</div>""", 92, style='padding:8px 10px'))
    else:
        leg = ''.join(lg(k, t, 24) for k, t in legend)
        inner = f"""
  <div class="row" style="justify-content:space-between;padding:4px 4px 6px"><span class="t30 amb">Everett's map</span>{btn('', icon='cross', style='width:52px;height:52px')}</div>
  {mapdiv}
  <div style="padding:6px 4px 0">{quote}</div>
  <div class="grid" style="grid-template-columns:1fr 1fr;gap:0 8px;padding:2px 4px">{leg}</div>
  <div class="row" style="position:absolute;left:4px;right:4px;bottom:56px;gap:4px">{btn('+', style='width:52px')}{btn('−', style='width:52px')}{btn('Centre on me', style='flex:1')}</div>
  <div class="row" style="position:absolute;left:4px;right:4px;bottom:4px;gap:4px">{btn('Pin here', icon='pin', style='flex:1')}{btn('Show people', 'on', style='flex:1')}</div>"""
        body = panel(0, 0, 390, 844, inner, 93, style='padding:0')
    return page('map', size, tod, body, scrim=True)


SCREENS = [('hud', ['day', 'night'], ['d', 'p']), ('hudopen', ['day'], ['p']), ('bag', ['day'], ['d', 'p']), ('storage', ['day'], ['d', 'p']),
           ('craft', ['day'], ['d', 'p']), ('talk', ['day', 'night'], ['d', 'p']), ('journal', ['night'], ['d', 'p']),
           ('settings', ['day'], ['d', 'p']), ('shop', ['day'], ['d', 'p']), ('map', ['day'], ['d', 'p'])]
FN = {'hud': hud, 'hudopen': hudopen, 'bag': bag, 'storage': storage, 'craft': craft, 'talk': talk, 'journal': journal, 'settings': settings,
      'shop': shop, 'map': mapscreen}
KITDIR = None


def write(kit):
    global KITDIR
    KITDIR = kit
    for f in ('HollowPixel-Regular.ttf', 'HollowPixel-Bold.ttf'):
        shutil.copy(os.path.join(FONTS, f), os.path.join(kit, f))
    for f in os.listdir(kit):
        if f.endswith('.html'):
            os.remove(os.path.join(kit, f))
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
