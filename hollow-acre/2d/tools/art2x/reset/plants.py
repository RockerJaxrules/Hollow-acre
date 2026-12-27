#!/usr/bin/env python3
"""plants.py: the valley's plants redrawn (plants_f.py): shown, checked, installed behind ?v3=1, and put before the critics.

    python3 plants.py show <dir> [kind...]   each kind's trees on the new grass with their shadows and fallen leaves, by day, in the game's own
                                             moonlight, their two wind frames; the stumps and the logs (1x, 3x)
    python3 plants.py check                  each piece's colours, its outline, its foot on its touch, nothing cut off at its canvas; every
                                             two trees apart by their outlines
    python3 plants.py install                spr/v3/plants/<piece>.png and its layers, spr/v3/plants/plants.json and src/plants3.js
Pieces: <kind>_<a|b|c> (a tree), <piece>_w and _w2 (its wind frames: the full lean, half way), _moon (what the moon adds; _w_moon, _w2_moon in the wind), _shadow and _leaves (on the ground, their
own layers), stump_<wood> and log_<wood> with their _moon and _shadow."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import numpy as np
from PIL import Image, ImageDraw
import plants_f as P

ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))                 # hollow-acre/2d
OUT = os.path.join(ROOT, 'spr', 'v3', 'plants')
JS = os.path.join(ROOT, 'src', 'plants3.js')
KINDS = tuple(P.KINDS)
VAR = 'abc'
VARS = lambda kind: 'a' if kind in P.ONE else VAR
OLD = {'maple_gold': 'maple_gold maple_gold_b', 'maple_green': 'maple_green maple_green_b', 'maple_red': 'maple_red maple_red_b',
       'maple_orange': 'maple_orange maple_orange_b tree_orange', 'oak_green': 'oak_green tree_green', 'oak_russet': 'oak_russet',
       'spruce': 'spruce_0 spruce_1 pine_0 pine_1 pine_3 pine_4', 'pine': 'pine_2 pine_o0 pine_o1 pine_o2 pine_o3', 'deadoak': 'deadoak', 'deadtree': 'deadtree',
       'birch_gold': 'birch_gold birch_gold_b', 'birch_green': 'birch_green birch_green_b', 'apple_green': 'apple_tree', 'apple_gold': 'apple_gold',
       'bush_green': 'bush_green', 'bush_gold': 'bush_gold', 'bush_red': 'bush_red', 'elder': 'elder', 'sumac': 'sumac', 'holly': 'holly', 'juniper': 'juniper',
       'fern': 'fern', 'fern_green': 'fern_green', 'reeds': 'reeds l35_reeds0 l35_reeds1 l35_reeds2', 'tgrass': 'tgrass', 'tgold': 'tgold', 'weeds': 'weeds_0 weeds_1', 'mushroom': 'mushroom',
       'mushroom_brown': 'mushroom_b', 'rock': 'rock_0 rock_1 ore_stone', 'outcrop': 'rg_outcrop', 'corn': 'corn_2 corn_3', 'cornstub': 'corn_1', 'barley': 'barley_3', 'willow': 'willow', 'snag': 'snag', 'pumpkin': 'pumpkin', 'pumpkinwhite': 'pumpkin_b', 'jackfield': '', 'jackfieldwhite': '', 'hedge': 'hedge', 'hedgev': 'hedge_v hedge_v_b', 'creeper': 'vines', 'hollowtree': 'hollowtree', 'ore_gem': 'ore_gem', 'ore_copper': 'ore_copper', 'ore_iron': 'ore_iron', 'ore_coal': 'ore_coal', 'jack': 'jack', 'jackwhite': 'jack_c'}   # today's names each kind stands in for
WOOD = {k: 'conifer' if k in ('spruce', 'pine') else 'dead' if k == 'deadoak' else 'deadsmall' if k in ('deadtree', 'snag', 'hollowtree') else k.split('_')[0] for k in KINDS}                                             # a bush has none: its chips are its own
_CACHE = {}


def piece(kind, v):
    k = (kind, v)
    if k not in _CACHE:
        _CACHE[k] = P.tree(kind, VAR.index(v) + 1)
    return _CACHE[k]


def wood(w):
    if ('wood', w) not in _CACHE:
        _CACHE['wood', w] = dict(stump=P.stump(w), log=P.felled(w))
    return _CACHE['wood', w]


def moonview(day, ground, moon, k=.27, full=1.5):
    """the game's own night (valley3.js val3NGrab) on a day picture: its colour mostly gone, darkened by itself, the ground
    (a mask) taking less, the moon's blue; then the moon layer screened over it, times k (.27 far from a lamp, .8 beside one); full: 1.5 a full moon"""
    f = np.asarray(day.convert('RGB')).astype(float) / 255
    g = (f @ np.array([.3, .59, .11]))[..., None]
    c = f * .14 + g * .86
    c = c * (.24 + .76 * c)
    c = c * np.where(ground, .69, 1.0)[..., None] * .215 * full * np.array([.73, .97, 1.74]) + np.array([1, 1, 2]) / 255
    e = np.asarray(moon).astype(float) / 255
    o = 1 - (1 - c) * (1 - e[..., :3] * e[..., 3:] * k)
    return Image.fromarray(np.dstack([np.clip(o * 255, 0, 255), np.full(o.shape[:2], 255.)]).astype(np.uint8), 'RGBA')


def grass(w, h, seed=3):
    g = Image.new('RGBA', (w, h), (128, 132, 63, 255))
    cl = Image.open(os.path.join(ROOT, 'spr', 'v3', 'clumps.png')).convert('RGBA')
    rng = np.random.default_rng(seed)
    for _ in range(int(w * h / 900)):
        x, y = int(rng.integers(0, max(1, w - 40))), int(rng.integers(0, max(1, h - 26)))
        z, d = int(rng.integers(0, 3)), int(rng.integers(0, 16))
        g.alpha_composite(cl.crop((d * 40, z * 26, d * 40 + 40, z * 26 + 26)), (x, y))
    return g


def placed(d, layer='img', moon=False):
    """a piece with its shadow and its fallen leaves under it, on a clear canvas; moon: its moon layer alone, in the same place"""
    im = Image.fromarray(d['moon' if moon else layer])
    fx, fy = d['foot']
    sx, sy = d.get('ground_foot') or d['shadow_foot']
    sh = Image.fromarray(d['shadow'])
    l, r = max(0, sx - fx), max(0, sh.width - sx - (im.width - fx))
    c = Image.new('RGBA', (im.width + l + r, im.height + 26), (0, 0, 0, 0))
    ox, oy = l, 2
    if not moon:
        c.alpha_composite(sh, (ox + fx - sx, oy + fy - sy)) if oy + fy >= sy else None
        if 'leaves' in d:
            c.alpha_composite(Image.fromarray(d['leaves']), (ox + fx - sx, oy + fy - sy))
    c.alpha_composite(im, (ox, oy))
    return c


def row(ds, seed=5, gap=-30, layer='img', night=0):
    """pieces side by side on the new grass; night: the game's moonlight at that strength"""
    it = [placed(d, layer) for d in ds]
    W_ = sum(i.width for i in it) + gap * (len(it) - 1) + 24
    H_ = max(i.height for i in it) + 14
    g, e, gr = grass(W_, H_, seed), Image.new('RGBA', (W_, H_), (0, 0, 0, 0)), Image.new('L', (W_, H_), 255)
    x = 12
    for i, d in zip(it, ds):
        g.alpha_composite(i, (x, H_ - 4 - i.height))
        if night:
            e.alpha_composite(placed(d, moon=True), (x, H_ - 4 - i.height))
            gr.paste(0, (x, H_ - 4 - i.height), Image.fromarray(np.asarray(placed(dict(d, shadow=d['shadow'] * 0, leaves=d['shadow'] * 0)))[..., 3]))
        x += i.width + gap
    return moonview(g, np.asarray(gr) > 0, e, night) if night else g


def stack(rows):
    a = Image.new('RGBA', (max(r.width for r in rows), sum(r.height for r in rows)))
    y = 0
    for r in rows:
        a.paste(r.getpixel((r.width - 1, r.height - 1)), (0, y, a.width, y + r.height))
        a.alpha_composite(r, (0, y))
        y += r.height
    return a


def save(im, out, name, scales=(1, 4)):
    for s in scales:
        (im if s == 1 else im.resize((im.width * s, im.height * s), Image.NEAREST)).convert('RGB').save(os.path.join(out, '%s_%dx.png' % (name, s)))


def show(out, kinds=None, scales=(1, 3)):
    """the sheets, no words on them: each kind by day, by night far from a lamp and near one, the wind (still, first frame, second), the
    stumps and logs"""
    os.makedirs(out, exist_ok=True)
    for q, kind in enumerate(kinds or KINDS):
        ds = [piece(kind, v) for v in VARS(kind)]
        save(row(ds, q + 5), out, kind + '_day', scales)
        save(row(ds, q + 5, night=.27), out, kind + '_night', scales)
        save(stack([row(ds, q + 5, layer=l) for l in ('wind', 'wind2')]), out, kind + '_wind', scales)
    woods = [wood(w) for w in P.LOGS]
    it = [q[n] for q in woods for n in ('stump', 'log')]
    save(stack([row(it, 9, gap=6), row(it, 9, gap=6, night=.27)]), out, 'stumps_logs', scales)
    print('wrote', len(os.listdir(out)), 'files in', out)


def check():
    """colours, one piece, the outline, nothing at the canvas's border, the foot on its touch; every two trees apart by their outlines"""
    from scipy import ndimage as ndi
    bad, sil = 0, {}

    def say(ok, t):
        nonlocal bad
        print(('ok    ' if ok else 'FAIL  ') + t)
        bad += not ok
    rim = lambda a: bool(a[0, :, 3].any() or a[-1, :, 3].any() or a[:, 0, 3].any() or a[:, -1, 3].any())
    for kind in KINDS:
        for v in VARS(kind):
            d = piece(kind, v)
            a = d['img']
            m = a[..., 3] > 0
            cols = len({tuple(c) for c in a[m][:, :3]})
            semi = int(((a[..., 3] > 0) & (a[..., 3] < 255)).sum())
            fx, fy = d['foot']
            ty = max(r[2] for r in d['touch'])
            tx0, tx1 = min(r[0] for r in d['touch']), max(r[1] for r in d['touch'])
            lb, n = ndi.label(m, np.ones((3, 3)))
            if kind in ('reeds', 'cornstub', 'fern', 'weeds', 'barley', 'tgold', 'tgrass') and all(np.nonzero(lb == i)[0].max() >= fy - 8 for i in range(1, n + 1)):
                n = 1                                                              # several stems side by side, every one of them standing on the ground
            cutoff = [l for l in ('img', 'wind', 'wind2') if rim(d[l])]
            say(cols <= 48 and (semi == 0 or kind == 'creeper') and n == 1 and -2 <= ty - fy <= 10 and tx0 <= fx <= tx1 and not cutoff,
                '%s %s: %d colours, %d half-clear px, %d part(s), foot (%d, %d), touch x%d-%d to row %d%s' % (
                    kind, v, cols, semi, n, fx, fy, tx0, tx1, ty, ', at its border: %s' % cutoff if cutoff else ''))
            sil[kind, v] = np.zeros((280, 280), bool)
            sil[kind, v][260 - fy:260 - fy + m.shape[0], 140 - fx:140 - fx + m.shape[1]] = m
    ks = sorted(k for k in sil if not k[0].startswith(('jack', 'hedge')))                         # (a carved one is the field's own or its pale twin; one length of hedge runs into the next)
    ap = sorted((100.0 * (sil[p] ^ sil[q]).sum() / (sil[p] | sil[q]).sum(), p, q) for i, p in enumerate(ks) for q in ks[i + 1:])
    say(ap[0][0] >= 18, 'every two trees apart by their outlines: nearest %s' % ', '.join('%.0f %% %s %s / %s %s' % ((x,) + p + q) for x, p, q in ap[:3]))
    for w in P.LOGS:
        for nm, q in wood(w).items():
            fx, fy = q['foot']
            ty = max(r[2] for r in q['touch'])
            say(-3 <= ty - fy <= 11 and not rim(q['img']), '%s %s: foot (%d, %d), touch down to row %d' % (w, nm, fx, fy, ty))
    for t in P.CROPS:
        for s in range(4):
            q = P.crop_piece(t, s)
            m = q['img'][..., 3] > 0
            say(not any(rim(q[l]) for l in ('img', 'wind', 'wind2')) and m[62:73].any() and not m[76:].any(), 'crop %s %d' % (t, s))
    for k in P.WINTERS():
        for i, v in enumerate(VARS(k)):
            q = P.in_winter(k, i + 1)
            m = q['img'][..., 3] > 0
            say(not rim(q['img']) and m[q['foot'][1] - 3:q['foot'][1] + 3].any() and (k == 'creeper' or int(((q['img'][..., 3] > 0) & (q['img'][..., 3] < 255)).sum()) == 0), 'winter %s %s' % (k, v))
    for k in P.THINGS:
        q = P.thing(k)
        say(not rim(q['img']) and q['img'][..., 3].any(), 'thing ' + k)
    print('%d problem(s)' % bad)
    return bad


def _png(a, name):
    Image.fromarray(a).save(os.path.join(OUT, name + '.png'), optimize=True)


TEMPLATE = r'''/* ================= the valley's plants, redrawn, behind ?v3=1 (docs/V3_BUILD.md; the owner's orders of Dec 25: no old art left in).
   Written by tools/art2x/reset/plants.py install from the pictures in spr/v3/plants/ (art: plants_f.py). Do not edit by hand.
   An old tree keeps its place, its solid part and what it does; only its picture changes: one of three of the new kind, chosen by where it
   stands. Under it, on the ground, its own shadow (into the sun's layer by day, flat under a grey sky) and its own fallen leaves; a gust
   now and then that crosses the valley from the west: a tree bends from its foot, 5 px at its top (_w), half of it on the way there and back (_w2),
   its moonlight with it; felled, it leaves its own stump with its own shadow.
   P3OLD   old name: kind
   P3TAB   piece: [w, h, foot x, foot y, touch, ground w, ground h, ground foot x, ground foot y, 1 = the wind
           moves it, 1 = its own leaves lie under it]; touch = [[x0, x1, y], ...], the px that
           stand on the ground (spr/v3/touch.json's form); the ground is the shadow's and the fallen leaves' canvas, anchored at the foot
   P3WOOD  stump_<wood> and log_<wood>: [w, h, foot x, foot y, touch, shadow w, shadow h, shadow foot x, shadow foot y]
   P3KIND  kind: [its wood, dark, light] (the colours of the chips and leaves of a chop)
   P3CROP  the player's crops, <kind>_<stage>: [w, h, foot x, foot y, touch]; they are drawn by the game itself under those names
   P3THING what lies flat or stands alone under the game's own names: [w, h, foot x, foot y, touch, 1 = flat on the ground]
   The seasons after the story (seasons.js): P3SEA season: {kind: which colour becomes which, 6 + 6 hex digits each}; P3WIN the winter's own pictures
   (<piece>_win, _win_moon; of the bare ones _win_shadow): [w, h, foot x, foot y, touch, shadow w, h, foot x, y]; P3OTHER what stands in a kind's place
   ================= */
const P3OLD=%(old)s;
const P3TAB=%(tab)s;
const P3WOOD=%(wood)s;
const P3KIND=%(kind)s;
const P3CROP=%(crop)s;
const P3THING=%(thing)s;
const P3SEA=%(sea)s;
const P3WIN=%(win)s;
const P3OTHER=%(other)s;
const P3={live:[],on:0,sea:'fall',fall:{},pend:[],ask:{},tidy:-1,t:0,sun:{}};
function p3img(src){if(IMG[src])return;const im=new Image();im.onload=()=>{IMG[src]=im;};
  im.onerror=()=>{if(typeof PACK!=='undefined'&&PACK[src]&&im.src!==PACK[src]){im.src=PACK[src];return;}console.warn('no art: '+src);};im.src=src+'?b='+BUILD_ID;}
function p3spr(key,file,w,h,x,y,more){const m=Object.assign({src:'spr/v3/plants/'+file+'.png',fw:w,fh:h,ax:x,ay:y,foot:[0,0,0,0]},more||{});SPR[key]=m;
  for(const s of [m.src,m.moon])if(s)p3img(s);return m;}
function p3pick(spr,x,z){const k=P3OLD[spr];if(!k)return null;const p='v3p_'+k+'_'+'abc'[(hash(x*7|0,z*11|0)*3|0)%%3];return SPR[p]?p:'v3p_'+k+'_a';}
function p3take(e){const p=e.spr==='deadtree'&&typeof HOLLOW_TREE!=='undefined'&&Math.abs(e.x-HOLLOW_TREE.x)<.6&&Math.abs(e.z-HOLLOW_TREE.z)<.6?'v3p_hollowtree_a':p3pick(e.spr,e.x,e.z);if(!p||!SPR[p])return;if(p==='v3p_hollowtree_a')e.glow=1;e.p3o=e.spr;e.spr=p;e.p3=p;e.p3ph=900-e.x*.11+e.z*.04+hash(e.x*13|0,e.z*7|0)*.6;P3.live.push(e);}   // (o.p3: its new picture)
// the sun's layer takes a shadow as a dark mask (it is laid over the ground at the sun's own strength): the drawn shadow, solid where it is full
function p3sun(key){if(P3.sun[key]!==undefined)return P3.sun[key];const m=SPR[key],im=m&&IMG[m.src];if(!im||!im.width)return null;
  const c=document.createElement('canvas');c.width=m.fw;c.height=m.fh;const g=c.getContext('2d');g.drawImage(im,0,0);const d=g.getImageData(0,0,m.fw,m.fh),D=d.data;
  for(let i=0;i<D.length;i+=4){const a=D[i+3];D[i]=10;D[i+1]=18;D[i+2]=6;D[i+3]=a>64?255:a>0?130:0;}g.putImageData(d,0,0);return P3.sun[key]=c;}
// a thing's or a crop's own drawn shadow under it (main.js asks this for every crop in the field); false: it has none, or a lamp makes the light
function p3lay(n,X,Y){const m=SPR[n],s=DX.sun;if(!m||s&&s.lamp)return false;if(!s){drawSpr(n,X,Y);return true;}
  const c=p3sun(n);if(c){const g=DX.sg;g.setTransform(1,0,0,1,0,0);g.drawImage(c,Math.round(X)-m.ax,Math.round(Y)-m.ay);}return true;}
// a new season: every picture is taken in turn, a few a tick; until then it keeps the one before
function p3dress(sea){P3.sea=sea;P3.sun={};for(const k in P3.fall)SPR[k]=P3.fall[k];
  for(const o of Object.keys(P3OLD).concat(Object.keys(P3THING)))delete SEAS.map[o];
  P3.pend=sea==='fall'?[]:Object.keys(SPR).filter(k=>/^(stump_of_)?v3p_|^leaves_\d$/.test(k)&&SPR[k].src.startsWith('spr/v3/plants/'));p3alias();}
function p3alias(){for(const [o,k] of Object.entries(P3OLD))if(!/^(corn|barley)_/.test(o))SPR[o]=SPR['v3p_'+k+'_a'];}   // (corn_1.. are the player's own crops too)
function p3ask(s){if(!IMG[s]&&!P3.ask[s]){P3.ask[s]=1;p3img(s);}return IMG[s];}   // (a season's picture is sent for once, when it is first wanted)
function p3blank(){if(!IMG['mem:p3_0']){const c=document.createElement('canvas');c.width=c.height=1;IMG['mem:p3_0']=c;}return {src:'mem:p3_0',fw:1,fh:1,ax:0,ay:0,foot:[0,0,0,0]};}
function p3wear(n){const m=P3.fall[n]||SPR[n],sea=P3.sea,set=s=>{P3.fall[n]=m;SPR[n]=s;return true;};if(/_lv$|^leaves_/.test(n))return set(p3blank());
  const q=/^(stump_of_)?v3p_(.+?)(_w2?)?(_sh)?$/.exec(n);if(!q)return true;let k=q[2];const f=q[3]||'',kind=k.slice(0,-2),to=(P3OTHER[sea]||{})[kind];
  if(q[1])k='stump_'+(P3KIND[kind]||[])[0];else if(to)k=to+k.slice(-2);
  if(q[4]&&to)return set(P3.fall['v3p_'+k+'_sh']||SPR['v3p_'+k+'_sh']);
  if(sea==='winter'){const w=P3WIN[k];if(!w)return true;const u='spr/v3/plants/'+k+'_win';
    if(q[4]){if(!w[5])return true;const s=u+'_shadow.png';return p3ask(s)?set({src:s,fw:w[5],fh:w[6],ax:w[7],ay:w[8],foot:[0,0,0,0]}):false;}
    const a=p3ask(u+'.png'),b=p3ask(u+'_moon.png');if(!a||!b)return false;
    return set(Object.assign({},m,{src:u+'.png',moon:u+'_moon.png',fw:w[0],fh:w[1],ax:w[2],ay:w[3],touch:w[4]}));}
  if(q[1]||q[4])return true;const kd=to||kind,t=P3SEA[sea][kd];if(!t)return true;const b=to?P3.fall['v3p_'+k+f]||SPR['v3p_'+k+f]:m,im=b&&IMG[b.src];if(!im||!im.width)return !b;
  const T=new Map();for(let i=0;i<t.length;i+=12)T.set(parseInt(t.slice(i,i+6),16),parseInt(t.slice(i+6,i+12),16));
  const c=document.createElement('canvas');c.width=b.fw;c.height=b.fh;const g=c.getContext('2d');g.drawImage(im,0,0);const d=g.getImageData(0,0,b.fw,b.fh),D=d.data;
  for(let i=0;i<D.length;i+=4){if(!D[i+3])continue;const v=T.get(D[i]<<16|D[i+1]<<8|D[i+2]);if(v!==undefined){D[i]=v>>16;D[i+1]=v>>8&255;D[i+2]=v&255;}}
  g.putImageData(d,0,0);const s='mem:p3_'+n;IMG[s]=c;return set(Object.assign({},b,{src:s}));}
if(V3.on){
  const box=(t,x)=>[(Math.min(...t.map(r=>r[0]))-x)/PPM,-.1,(Math.max(...t.map(r=>r[1]))-x)/PPM,0],moon=k=>'spr/v3/plants/'+k+'_moon.png',cls=(k,c)=>{if(typeof V3N!=='undefined')V3N.cls[k]=c;};
  for(const [k,q] of Object.entries(P3TAB)){const [w,h,x,y,t,gw,gh,gx,gy,wind,lv]=q,[wd,dark,light]=P3KIND[k.slice(0,-2)],s=P3WOOD['stump_'+wd];
    for(const f of wind?['','_w','_w2']:['']){const n='v3p_'+k+f;p3spr(n,k+f,w,h,x,y,{foot:box(t,x),moon:moon(k+f),touch:t});cls(n,1);   // (its moonlight is in its own layer: the night doesn't dim it like the grass)
      if(s)p3spr('stump_of_'+n,'stump_'+wd,s[0],s[1],s[2],s[3],{foot:box(s[4],s[2]),moon:moon('stump_'+wd),touch:s[4]});
      if(typeof TREE_COL!=='undefined')TREE_COL[n]=[dark,light];if(typeof LEAF_COL!=='undefined')LEAF_COL[n]=[light,dark];}
    p3spr('v3p_'+k+'_sh',k+'_shadow',gw,gh,gx,gy);cls('v3p_'+k+'_sh',0);if(lv){p3spr('v3p_'+k+'_lv',k+'_leaves',gw,gh,gx,gy);cls('v3p_'+k+'_lv',0);}}
  for(const [k,q] of Object.entries(P3WOOD)){p3spr('v3p_'+k,k,q[0],q[1],q[2],q[3],{foot:box(q[4],q[2]),moon:moon(k),touch:q[4]});p3spr('v3p_'+k+'_sh',k+'_shadow',q[5],q[6],q[7],q[8]);cls('v3p_'+k+'_sh',0);}
  // the loose old stumps, each one of three woods by where it stands; and whatever draws a plant by its old name without putting it down (the cut scenes) gets the new picture too
  const P3LOOSE={stump_oak:['oak','maple','conifer'],stump_maple:['maple','apple','birch'],stump_pine:['conifer','conifer','conifer']};
  const loose=e=>{const L=P3LOOSE[e.spr];if(L)e.spr='v3p_stump_'+L[hash(e.x*7|0,e.z*11|0)*3|0];};
  // a path's stepping stones: six there are, the game's own code knows three
  const step=e=>{const q=/^stepstone_([0-2])$/.exec(e.spr);if(q&&SPR.stepstone_5&&hash(e.x*5|0,e.z*9|0)<.5)e.spr='stepstone_'+(+q[1]+3);};
  p3alias();
  for(const [o,L] of Object.entries(P3LOOSE))SPR[o]=SPR['v3p_stump_'+L[0]];
  for(const [o,q] of Object.entries(P3CROP)){p3spr(o,'crop_'+o,q[0],q[1],q[2],q[3],{foot:box(q[4],q[2]),moon:moon('crop_'+o),touch:q[4]});cls(o,1);p3spr(o+'_sh','crop_'+o+'_shadow',q[5],q[6],q[7],q[8]);cls(o+'_sh',0);}
  for(const [o,q] of Object.entries(P3THING)){p3spr(o,'on_'+o,q[0],q[1],q[2],q[3],q[5]?{moon:moon('on_'+o)}:{foot:box(q[4],q[2]),moon:moon('on_'+o),touch:q[4]});cls(o,1);if(q[6]){p3spr(o+'_sh','on_'+o+'_shadow',q[6],q[7],q[8],q[9]);cls(o+'_sh',0);}}
  // the valley is laid out under the old names: what thins the woods, clears the roads and seams the quarry looks for those. Before its solid parts are worked out each plant
  // takes its new picture; what is put down later takes it at once. (o.p3o: the name it was put down by)
  const all=()=>{P3.on=1;for(const e of OBJ)if(P3OLD[e.spr])p3take(e);else if(P3LOOSE[e.spr])loose(e);else step(e);};
  {const _o=obj;obj=function(spr,x,z,o){const e=_o.apply(this,arguments);if(P3.on){if(P3OLD[spr])p3take(e);else if(P3LOOSE[spr])loose(e);else step(e);}return e;};}
  {const _a=autoCollide;autoCollide=function(){all();return _a.apply(this,arguments);};}
  if(S.autoCol!==undefined)all();
  if(typeof seasonApply==='function'){const _s=seasonApply;seasonApply=function(){const r=_s.apply(this,arguments);if(SEAS.cur!==P3.sea)p3dress(SEAS.cur);return r;};}
  // the wind: a gust every eight seconds or so, crossing the valley from the west; a tree still falling or hit keeps its own picture
  {const _u=update;update=function(dt){const r=_u.apply(this,arguments);P3.t+=dt;if((P3.t/20|0)!==P3.tidy){P3.tidy=P3.t/20|0;const s=new Set(OBJ);P3.live=P3.live.filter(o=>s.has(o));}
      if(P3.pend.length){for(let i=P3.pend.length,t0=performance.now();i>0&&performance.now()-t0<5;i--){const n=P3.pend.shift();if(!p3wear(n))P3.pend.push(n);}if(!P3.pend.length)p3alias();}const t=P3.t+Math.sin(P3.t*.21)*1.6;
      for(const o of P3.live){if(o.hide||o.rock||o.tilt||!o.spr.startsWith(o.p3)||!SPR[o.p3+'_w'])continue;const s=(t+o.p3ph)%%8,k=o.p3+(s>=1.45?'':s<.18||s>=.55&&s<.8||s>=1.15?'_w2':'_w');if(o.spr!==k)o.spr=k;}return r;};}
  // what burns: the cut face of a carved pumpkin, the candles before the hollow tree (in their _moon pictures the only px that are solid). By night they are drawn lit over the thing itself, and
  // light the light map just there; whatever stands before them hides both. (The moon's layer alone is too faint for a flame, and near a lamp it is cut out)
  const P3LIT={},lit=n=>{if(!/jack|hollowtree/.test(n))return null;const m=SPR[n],s=m&&m.moon;if(!s||!s.startsWith('spr/v3/plants/'))return null;if(P3LIT[s])return P3LIT[s];const im=IMG[s];if(!im||!im.width)return null;
    const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d');g.drawImage(im,0,0);const d=g.getImageData(0,0,c.width,c.height),D=d.data;for(let i=3;i<D.length;i+=4)if(D[i]<250)D[i]=0;g.putImageData(d,0,0);return P3LIT[s]=c;};
  if(typeof V3N!=='undefined'&&typeof val3NBlit==='function'){
    {const _d=drawSpr;drawSpr=function(name){const n0=V3N.L.length,r=_d.apply(this,arguments);if(V3N.rec&&V3N.L.length>n0){const c=lit(name),q=c&&V3N.L[V3N.L.length-1];if(q){q.p3=c;ctx2.save();ctx2.globalAlpha=Math.min(1,(nightK-.5)*2.4);val3NBlit(ctx2,Object.assign({},q,{im:c}));ctx2.restore();}}return r;};}
    {const _g=glowObjs;glowObjs=function(){const r=_g.apply(this,arguments);if(S.room||!V3N.L.some(q=>q.p3))return r;const F=val3NC('F').g,R=[];F.globalCompositeOperation='source-over';F.clearRect(0,0,VW,VH);
      for(const q of V3N.L){if(R.some(a=>q.X<a.X+a.w&&q.X+q.w>a.X&&q.Y<a.Y+a.h&&q.Y+q.h>a.Y)){F.globalCompositeOperation='destination-out';val3NBlit(F,q);}if(q.p3){F.globalCompositeOperation='source-over';val3NBlit(F,Object.assign({},q,{im:q.p3}));R.push(q);}}
      lctx.save();lctx.globalAlpha=Math.min(1,(nightK-.5)*2.4)*(.92+.08*Math.sin(performance.now()/90));lctx.drawImage(V3N.F,0,0);lctx.restore();return r;};}}
  // its shadow and its fallen leaves, on the ground; a stump's own
  const P3ST=/^(?:stump_of_v3p_(.+)_[abc](?:_w2?)?|v3p_(stump_.+|log_.+))$/;
  {const _cs=castShadow;castShadow=function(o,X,Y){if(P3THING[o.spr]&&p3lay(o.spr+'_sh',X,Y))return;const st=o.p3&&o.spr.startsWith(o.p3)?null:P3ST.exec(o.spr);if(!st&&!o.p3)return _cs.apply(this,arguments);
      const s=DX.sun,n=st?'v3p_'+(st[2]||'stump_'+P3KIND[st[1]][0])+'_sh':o.p3+'_sh',m=SPR[n];if(!st&&SPR[o.p3+'_lv'])drawSpr(o.p3+'_lv',X,Y);
      if(s&&s.lamp)return _cs.apply(this,arguments);
      if(s&&m){const c=p3sun(n);if(c){const g=DX.sg;g.setTransform(1,0,0,1,0,0);g.drawImage(c,Math.round(X)-m.ax,Math.round(Y)-m.ay);}return;}
      drawSpr(n,X,Y);};}
  // at night every pumpkin near you may smile (mind.js looks for them by their old names): for that one look they answer to those, then have their pictures back
  if(typeof mindUpdate==='function'){const _m=mindUpdate;mindUpdate=function(){const L=P3.live.filter(o=>o.p3.startsWith('v3p_pumpkin')&&o.spr===o.p3);for(const o of L)o.spr=o.p3.startsWith('v3p_pumpkinwhite')?'pumpkin_b':'pumpkin';
      try{return _m.apply(this,arguments);}finally{for(const o of L){const j=M.jackSwap.find(q=>q[0]===o&&q[1]!==o.p3&&o.spr==='jack');if(j)j[1]=o.p3;else o.spr=o.p3;if(o.spr==='jack')o.spr=o.p3.replace('pumpkin','jackfield');}}};}   // (each with a face of its own in it)
  v3Part('plants3');}
'''


def install():
    os.makedirs(OUT, exist_ok=True)
    try:                                                                           # what the last install wrote: only that may be taken away, others keep pictures here too
        had = set(json.load(open(os.path.join(OUT, 'plants.json'))).get('files', []))
    except FileNotFoundError:
        had = set()
    tab, woods, kinds, info, new = {}, {}, {}, {}, {'plants.json'}

    def png(a, name):
        Image.fromarray(a).save(os.path.join(OUT, name + '.png'), optimize=True)
        new.add(name + '.png')
    for kind in KINDS:
        r = P.RAMP[kind]
        kinds[kind] = [WOOD[kind], r[2], P.AUTUMN.get(kind, r)[5]]
        for v in VARS(kind):
            d = piece(kind, v)
            k = '%s_%s' % (kind, v)
            moves = 'wind_moon' in d
            for layer, tail in (('img', ''), ('moon', '_moon'), ('shadow', '_shadow'), ('leaves', '_leaves')) + ((('wind', '_w'), ('wind2', '_w2'), ('wind_moon', '_w_moon'), ('wind2_moon', '_w2_moon')) if moves else ()):
                if layer != 'leaves' or d['leaves'][..., 3].any():
                    png(d[layer], k + tail)
            h, w = d['img'].shape[:2]
            gh, gw = d['shadow'].shape[:2]
            tab[k] = [w, h, d['foot'][0], d['foot'][1], d['touch'], gw, gh, d['ground_foot'][0], d['ground_foot'][1], int(moves), int(d['leaves'][..., 3].any())]
            ys, xs = np.nonzero(d['img'][..., 3])
            info[k] = dict(old=OLD.get(kind, '').split(), size=[w, h], foot=d['foot'], stands=[int(d['foot'][0] - xs.min()), int(xs.max() - d['foot'][0]), int(d['foot'][1] - ys.min())],
                           touch=d['touch'], ground=dict(size=[gw, gh], foot=d['ground_foot']), **(dict(stump='stump_' + WOOD[kind], log='log_' + WOOD[kind]) if WOOD[kind] in P.LOGS else {}))
    for w in P.LOGS:
        for nm, q in wood(w).items():
            k = '%s_%s' % (nm, w)
            for layer, tail in (('img', ''), ('moon', '_moon'), ('shadow', '_shadow')):
                png(q[layer], k + tail)
            (h_, w_), (sh, sw) = q['img'].shape[:2], q['shadow'].shape[:2]
            woods[k] = [w_, h_, q['foot'][0], q['foot'][1], q['touch'], sw, sh, q['shadow_foot'][0], q['shadow_foot'][1]]
            info[k] = dict(size=[w_, h_], foot=q['foot'], touch=q['touch'])
    win, sea = {}, {q: {k: ''.join(a[1:] + b[1:] for a, b in P.recolour(k, q)) for k in KINDS if k in P._S and P._S[k][q == 'spring']} for q in ('spring', 'summer')}
    for k in P.WINTERS():
        for i, v in enumerate(VARS(k)):
            q = P.in_winter(k, i + 1)
            png(q['img'], '%s_%s_win' % (k, v)), png(q['moon'], '%s_%s_win_moon' % (k, v))
            win['%s_%s' % (k, v)] = [q['img'].shape[1], q['img'].shape[0], int(q['foot'][0]), int(q['foot'][1]), q['touch']]
            if k in P.BARE:
                png(q['shadow'], '%s_%s_win_shadow' % (k, v))
                win['%s_%s' % (k, v)] += [q['shadow'].shape[1], q['shadow'].shape[0], q['ground_foot'][0], q['ground_foot'][1]]
    for w in P.LOGS:
        for nm, q in wood(w).items():
            q = P.capped(q)
            png(q['img'], '%s_%s_win' % (nm, w)), png(q['moon'], '%s_%s_win_moon' % (nm, w))
            win['%s_%s' % (nm, w)] = [q['img'].shape[1], q['img'].shape[0], int(q['foot'][0]), int(q['foot'][1]), q['touch']]
    things = {}
    for k in P.THINGS:                                                             # leaf drifts, stepping stones, the cabin's carved pumpkin: under the game's own names
        q = P.thing(k)
        png(q['img'], 'on_' + k)
        png(q['moon'], 'on_%s_moon' % k)
        things[k] = [q['img'].shape[1], q['img'].shape[0], q['foot'][0], q['foot'][1], q['touch'], q['flat']]
        if not q['flat']:
            png(q['shadow'], 'on_%s_shadow' % k)
            things[k] += [q['shadow'].shape[1], q['shadow'].shape[0]] + q['ground_foot']
    crops = {}
    for t in P.CROPS:                                                              # the player's crops: one picture a stage, under the game's own names
        for s in range(4):
            q = P.crop_piece(t, s)
            png(q['img'], 'crop_%s_%d' % (t, s)), png(q['moon'], 'crop_%s_%d_moon' % (t, s))
            png(q['shadow'], 'crop_%s_%d_shadow' % (t, s))
            crops['%s_%d' % (t, s)] = [q['img'].shape[1], q['img'].shape[0], q['foot'][0], q['foot'][1], q['touch'], q['shadow'].shape[1], q['shadow'].shape[0]] + q['ground_foot']
    old = {o: k for k, v in OLD.items() for o in v.split()}
    dump = lambda o: json.dumps(o, separators=(',', ':'))
    js = TEMPLATE % dict(old=dump(old), tab=dump(tab), wood=dump(woods), kind=dump(kinds), crop=dump(crops), thing=dump(things), sea=dump(sea), win=dump(win), other=dump(P.OTHER))
    open(JS + '.tmp', 'w').write(js)
    os.replace(JS + '.tmp', JS)
    json.dump(dict(note="the valley's new plants (tools/art2x/reset/plants.py install): size, foot and touch of each picture; stands = px it reaches "
                        'left, right and up from its foot; touch = the px that stand on the ground, [[x0, x1, y], ...]; files = all this tool wrote', files=sorted(new), pieces=info), open(os.path.join(OUT, 'plants.json'), 'w'), indent=1)
    for f in sorted(had - new):                                                    # nothing of an earlier drawing left lying about
        if os.path.exists(os.path.join(OUT, f)):
            os.remove(os.path.join(OUT, f))
    print('wrote', len(new), 'files in', OUT, '(took away %d) and' % len(had - new), JS)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'show':
        show(sys.argv[2], sys.argv[3:])
    elif cmd == 'check':
        sys.exit(1 if check() else 0)
    elif cmd == 'install':
        install()
    else:
        print(__doc__)
