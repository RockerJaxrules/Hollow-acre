#!/usr/bin/env python3
"""plants.py: the valley's plants redrawn (plants_f.py): shown, checked, installed behind ?v3=1, and put before the critics.

    python3 plants.py show <dir>             each kind's three trees on the new grass with their shadows and fallen leaves, by day, by night
                                             with the moon's edge, their wind frames, the stumps and the logs (1x, 4x)
    python3 plants.py check                  each piece's colours, its outline, no lone pixels in a crown, its foot on its touch, the three
                                             of a kind apart by their outlines
    python3 plants.py install                spr/v3/plants/<piece>.png and its layers, spr/v3/plants/plants.json and src/plants3.js
    python3 plants.py judge <dir>            the critic folder: the new trees on the new grass beside a neutral one, the stumps and logs
                                             (today's art hidden: the coordinator adds the comparisons)
Pieces: <kind>_<a|b|c> (a tree), <piece>_w (its wind frame), _moon (its moon edge), _shadow and _leaves (on the ground, their own layers),
stump_<wood> and log_<wood> (wood: maple, oak) with their _moon and the log's _shadow."""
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
KINDS = ('maple_gold', 'maple_green', 'maple_red', 'oak_green')
VAR = 'abc'
OLD = {'maple_gold': 'maple_gold maple_gold_b', 'maple_green': 'maple_green maple_green_b', 'maple_red': 'maple_red maple_red_b',
       'oak_green': 'oak_green'}                                               # today's names each kind stands in for
WOOD = {'maple_gold': 'maple', 'maple_green': 'maple', 'maple_red': 'maple', 'oak_green': 'oak'}
_CACHE = {}


def piece(kind, v):
    k = (kind, v)
    if k not in _CACHE:
        _CACHE[k] = P.tree(kind, VAR.index(v) + 1)
    return _CACHE[k]


def wood(w):
    if ('wood', w) not in _CACHE:
        kind = 'oak_green' if w == 'oak' else 'maple_gold'
        st, lg = P.stump(kind, 1), P.felled(kind, 1)
        sh, sf = P.log_shadow(lg['img'], lg['foot'])
        _CACHE['wood', w] = dict(stump=st, log=lg, log_shadow=sh, log_shadow_foot=sf)
    return _CACHE['wood', w]


def night(a):
    """the engine's moonlit grade, roughly (yard3.moon_crisp, leaves' strength)"""
    f = a[..., :3].astype(float) / 255
    l = (.299 * f[..., 0] + .587 * f[..., 1] + .114 * f[..., 2])[..., None]
    blue = np.array([112, 134, 190]) / 255
    c = f * .14 + l * blue / float(blue @ np.array([.299, .587, .114])) * .86
    c = c ** 1.7 * .215 + np.array([.35, .5, 1.0]) * (2 / 255)
    return np.dstack([np.clip(c * 255, 0, 255), a[..., 3:]]).astype(np.uint8)


def grass(w, h, seed=3, dark=False):
    g = Image.new('RGBA', (w, h), (128, 132, 63, 255) if not dark else (14, 18, 26, 255))
    if dark:
        return g
    cl = Image.open(os.path.join(ROOT, 'spr', 'v3', 'clumps.png')).convert('RGBA')
    rng = np.random.default_rng(seed)
    for _ in range(int(w * h / 900)):
        x, y = int(rng.integers(0, max(1, w - 40))), int(rng.integers(0, max(1, h - 26)))
        z, d = int(rng.integers(0, 3)), int(rng.integers(0, 16))
        g.alpha_composite(cl.crop((d * 40, z * 26, d * 40 + 40, z * 26 + 26)), (x, y))
    return g


def placed(d, ground=True, layer='img', moon=False):
    """a tree with its shadow and fallen leaves under it, on a clear canvas (or the night grade with its moon edge)"""
    a = d[layer]
    if moon:
        a = night(a)
    im = Image.fromarray(a)
    fx, fy = d['foot']
    sx, sy = d['ground_foot']
    W_, H_ = max(im.width, 2 * fx + 60), im.height + 40
    c = Image.new('RGBA', (W_, H_), (0, 0, 0, 0))
    ox, oy = (W_ - im.width) // 2, 10
    if ground:
        c.alpha_composite(Image.fromarray(d['shadow'] if not moon else night(d['shadow'])), (ox + fx - sx, oy + fy - sy))
        lv = d['leaves'] if not moon else night(d['leaves'])
        c.alpha_composite(Image.fromarray(lv), (ox + fx - sx, oy + fy - sy))
    c.alpha_composite(im, (ox, oy))
    if moon:
        c.alpha_composite(Image.fromarray(d['moon']), (ox, oy))
    return c


def row(items, labels, dark=False, gap=10, seed=5):
    W_ = sum(i.width for i in items) + gap * (len(items) + 1)
    H_ = max(i.height for i in items) + 2 * gap + 12
    g = grass(W_, H_, seed, dark)
    d = ImageDraw.Draw(g)
    x = gap
    for i, lb in zip(items, labels):
        g.alpha_composite(i, (x, H_ - gap - i.height))
        if lb:
            d.text((x, 2), lb, fill=(250, 246, 230, 255))
        x += i.width + gap
    return g


def stack(rows, dark=False):
    W_, H_ = max(r.width for r in rows), sum(r.height for r in rows)
    a = Image.new('RGBA', (W_, H_), (14, 18, 26, 255) if dark else (128, 132, 63, 255))
    y = 0
    for r in rows:
        a.alpha_composite(r, (0, y))
        y += r.height
    return a


def save(im, out, name, scales=(1, 4)):
    for s in scales:
        (im if s == 1 else im.resize((im.width * s, im.height * s), Image.NEAREST)).save(os.path.join(out, '%s_%dx.png' % (name, s)))


def show(out):
    os.makedirs(out, exist_ok=True)
    day, nite, wnd = [], [], []
    for kind in KINDS:
        ds = [piece(kind, v) for v in VAR]
        day.append(row([placed(d) for d in ds], ['%s %s' % (kind, v) for v in VAR], seed=len(day) + 5))
        nite.append(row([placed(d, moon=True) for d in ds], ['%s %s, night' % (kind, v) for v in VAR], dark=True))
        wnd.append(row([placed(ds[0], False), placed(ds[0], False, 'wind')], ['%s a' % kind, 'its wind frame'], seed=len(wnd) + 9))
    save(stack(day), out, 'trees_day')
    save(stack(nite, True), out, 'trees_night')
    save(stack(wnd), out, 'trees_wind')
    it, lb = [], []
    for w in ('maple', 'oak'):
        q = wood(w)
        it += [Image.fromarray(q['stump']['img']), Image.fromarray(q['log']['img'])]
        lb += ['%s stump' % w, '%s log' % w]
    save(row(it, lb), out, 'stumps_logs')
    print('wrote', sorted(os.listdir(out)))


def check():
    """the pieces as the yard's checks: colours, outline, lone pixels, the foot on its touch, three apart"""
    bad = 0

    def say(ok, s):
        nonlocal bad
        print(('ok    ' if ok else 'FAIL  ') + s)
        bad += not ok
    for kind in KINDS:
        sil = []
        for v in VAR:
            d = piece(kind, v)
            a = d['img']
            m = a[..., 3] > 0
            cols = len({tuple(c) for c in a[m][:, :3]})
            semi = int(((a[..., 3] > 0) & (a[..., 3] < 255)).sum())
            fx, fy = d['foot']
            ty = max(r[2] for r in d['touch'])
            tx0, tx1 = min(r[0] for r in d['touch']), max(r[1] for r in d['touch'])
            from scipy import ndimage as ndi
            lab, n = ndi.label(m, np.ones((3, 3)))
            say(cols <= 40 and semi == 0 and n == 1 and abs(ty - fy) <= 5 and tx0 <= fx <= tx1,
                '%s %s: %d colours, %d half-clear px, %d part(s), foot (%d, %d) on its touch x%d-%d down to row %d' % (
                    kind, v, cols, semi, n, fx, fy, tx0, tx1, ty))
            sil.append(m)
        apart = lambda a, b: 100.0 * (a ^ b).sum() / (a | b).sum()
        ps = [apart(sil[i], sil[j]) for i in range(3) for j in range(i + 1, 3)]
        say(min(ps) >= 20, '%s: the three apart by their outlines %s %%' % (kind, ' '.join('%.0f' % p for p in ps)))
    for w in ('maple', 'oak'):
        q = wood(w)
        for nm in ('stump', 'log'):
            a = q[nm]['img']
            fx, fy = q[nm]['foot']
            ty = max(r[2] for r in q[nm]['touch'])
            say(abs(ty - fy) <= 5, '%s %s: foot (%d, %d), touch down to row %d' % (w, nm, fx, fy, ty))
    print('%d problem(s)' % bad)
    return bad


def _png(a, name):
    Image.fromarray(a).save(os.path.join(OUT, name + '.png'), optimize=True)


TEMPLATE = r'''/* ================= the valley's plants, redrawn, behind ?v3=1 (docs/V3_BUILD.md; the owner's orders of Dec 25: no old art left in).
   Written by tools/art2x/reset/plants.py install from the pictures in spr/v3/plants/ (art: plants_f.py). Do not edit by hand.
   An old tree keeps its place, its solid part and what it does; only its picture changes: one of three of the new kind, chosen by where it
   stands. Under it, on the ground, its own shadow (into the sun's layer by day, flat under a grey sky) and its own fallen leaves; a little
   wind now and then (its outer clusters 1 px over for a moment, each tree at its own time); felled, it leaves its own stump.
   P3OLD   old name: kind
   P3TAB   piece: [w, h, foot x, foot y, touch, ground w, ground h, ground foot x, ground foot y]; touch = [[x0, x1, y], ...], the px that
           stand on the ground (spr/v3/touch.json's form); the ground is the shadow's and the fallen leaves' canvas, anchored at the foot
   P3WOOD  stump_<wood> and log_<wood>: [w, h, foot x, foot y, touch]; P3COL kind: [dark, light] for the chips and leaves of a chop
   ================= */
const P3OLD=%(old)s;
const P3TAB=%(tab)s;
const P3WOOD=%(wood)s;
const P3COL=%(col)s;
const P3={live:[],t:0,sun:{},seen:0};
function p3img(src){if(IMG[src])return;const im=new Image();im.onload=()=>{IMG[src]=im;};
  im.onerror=()=>{if(typeof PACK!=='undefined'&&PACK[src]&&im.src!==PACK[src]){im.src=PACK[src];return;}console.warn('no art: '+src);};im.src=src+'?b='+BUILD_ID;}
function p3spr(key,file,w,h,x,y,more){const m=Object.assign({src:'spr/v3/plants/'+file+'.png',fw:w,fh:h,ax:x,ay:y,foot:[0,0,0,0]},more||{});SPR[key]=m;
  for(const s of [m.src,m.moon])if(s)p3img(s);return m;}
const p3kind=k=>k.slice(4,-2);
function p3pick(spr,x,z){const k=P3OLD[spr];return k?'v3p_'+k+'_'+'abc'[(hash(x*7|0,z*11|0)*3|0)%%3]:null;}
function p3take(e){const p=p3pick(e.spr,e.x,e.z);if(!p||!SPR[p])return;e.spr=p;e.p3=p;e.p3ph=1+hash(e.x*13|0,e.z*7|0)*997;P3.live.push(e);}
// the sun's layer takes a shadow as a dark mask (it is laid over the ground at the sun's own strength): the drawn shadow, solid where it is full
function p3sun(key){if(P3.sun[key]!==undefined)return P3.sun[key];const m=SPR[key+'_sh'],im=m&&IMG[m.src];if(!im||!im.width)return null;
  const c=document.createElement('canvas');c.width=m.fw;c.height=m.fh;const g=c.getContext('2d');g.drawImage(im,0,0);const d=g.getImageData(0,0,m.fw,m.fh),D=d.data;
  for(let i=0;i<D.length;i+=4){const a=D[i+3];D[i]=10;D[i+1]=18;D[i+2]=6;D[i+3]=a>64?255:a>0?130:0;}g.putImageData(d,0,0);return P3.sun[key]=c;}
if(V3.on){
  for(const [k,q] of Object.entries(P3TAB)){const [w,h,x,y,t,gw,gh,gx,gy]=q,x0=Math.min(...t.map(r=>r[0])),x1=Math.max(...t.map(r=>r[1])),wd=P3WOOD[(k.startsWith('oak')?'stump_oak':'stump_maple')],
      foot=[(x0-x)/PPM,-.1,(x1-x)/PPM,0],sk='stump_'+(k.startsWith('oak')?'oak':'maple');
    p3spr('v3p_'+k,k,w,h,x,y,{foot,moon:'spr/v3/plants/'+k+'_moon.png',touch:t});p3spr('v3p_'+k+'_w',k+'_w',w,h,x,y,{foot,moon:'spr/v3/plants/'+k+'_moon.png',touch:t});
    p3spr('v3p_'+k+'_sh',k+'_shadow',gw,gh,gx,gy);p3spr('v3p_'+k+'_lv',k+'_leaves',gw,gh,gx,gy);
    const sx0=Math.min(...wd[4].map(r=>r[0])),sx1=Math.max(...wd[4].map(r=>r[1])),sf=[(sx0-wd[2])/PPM,-.1,(sx1-wd[2])/PPM,0];
    for(const n of ['v3p_'+k,'v3p_'+k+'_w'])p3spr('stump_of_'+n,sk,wd[0],wd[1],wd[2],wd[3],{foot:sf,moon:'spr/v3/plants/'+sk+'_moon.png',touch:wd[4]});
    const c=P3COL[k.slice(0,-2)];if(c){if(typeof TREE_COL!=='undefined')TREE_COL['v3p_'+k]=TREE_COL['v3p_'+k+'_w']=c;if(typeof LEAF_COL!=='undefined')LEAF_COL['v3p_'+k]=LEAF_COL['v3p_'+k+'_w']=[c[1],c[0]];}}
  for(const w of ['maple','oak']){const q=P3WOOD['log_'+w];p3spr('v3p_log_'+w,'log_'+w,q[0],q[1],q[2],q[3],{moon:'spr/v3/plants/log_'+w+'_moon.png',touch:q[4]});
    const s=P3WOOD['log_'+w+'_shadow'];p3spr('v3p_log_'+w+'_sh','log_'+w+'_shadow',s[0],s[1],s[2],s[3]);}
  // every tree the valley puts down under an old name, from here on; and any already down
  {const _o=obj;obj=function(spr,x,z,o){const e=_o.apply(this,arguments);if(P3OLD[spr])p3take(e);return e;};}
  for(const e of OBJ)if(P3OLD[e.spr])p3take(e);
  // the wind: now and then, each tree at its own moment, its outer clusters 1 px over for a moment
  {const _u=update;update=function(dt){const r=_u.apply(this,arguments);P3.t+=dt;const t=P3.t;
      for(const o of P3.live){if(o.hide||o.rock||o.tilt||(o.spr!==o.p3&&o.spr!==o.p3+'_w'))continue;const per=6.5+(o.p3ph%%5),f=((t+o.p3ph)%%per)/per,k=f<.05?o.p3+'_w':o.p3;if(o.spr!==k)o.spr=k;}return r;};}
  // its shadow and its fallen leaves, on the ground
  {const _cs=castShadow;castShadow=function(o,X,Y){if(!o.p3)return _cs.apply(this,arguments);drawSpr(o.p3+'_lv',X,Y);const s=DX.sun;
      if(s&&s.lamp)return _cs.apply(this,arguments);
      if(s){const c=p3sun(o.p3),m=SPR[o.p3+'_sh'];if(c){const g=DX.sg;g.setTransform(1,0,0,1,0,0);g.drawImage(c,Math.round(X)-m.ax,Math.round(Y)-m.ay);}return;}
      drawSpr(o.p3+'_sh',X,Y);};}
  v3Part('plants3');}
'''


def install():
    os.makedirs(OUT, exist_ok=True)
    tab, woods, col, info = {}, {}, {}, {}
    for kind in KINDS:
        r = P.RAMP[kind]
        col[kind] = [r[2], r[5]] if kind not in P.AUTUMN else [r[2], P.AUTUMN[kind][5]]
        for v in VAR:
            d = piece(kind, v)
            k = '%s_%s' % (kind, v)
            _png(d['img'], k)
            _png(d['wind'], k + '_w')
            _png(d['moon'], k + '_moon')
            _png(d['shadow'], k + '_shadow')
            _png(d['leaves'], k + '_leaves')
            h, w = d['img'].shape[:2]
            gh, gw = d['shadow'].shape[:2]
            tab[k] = [w, h, d['foot'][0], d['foot'][1], d['touch'], gw, gh, d['ground_foot'][0], d['ground_foot'][1]]
            info[k] = dict(old=OLD[kind].split(), size=[w, h], foot=d['foot'], touch=d['touch'], ground=dict(size=[gw, gh], foot=d['ground_foot']),
                           layers=[k + s + '.png' for s in ('', '_w', '_moon', '_shadow', '_leaves')], stump='stump_' + WOOD[kind], log='log_' + WOOD[kind])
    for w in ('maple', 'oak'):
        q = wood(w)
        for nm in ('stump', 'log'):
            a = q[nm]['img']
            _png(a, '%s_%s' % (nm, w))
            _png(P.moon_edge(a, 1.2, 3), '%s_%s_moon' % (nm, w))
            woods['%s_%s' % (nm, w)] = [a.shape[1], a.shape[0], q[nm]['foot'][0], q[nm]['foot'][1], q[nm]['touch']]
            info['%s_%s' % (nm, w)] = dict(size=[a.shape[1], a.shape[0]], foot=q[nm]['foot'], touch=q[nm]['touch'])
        s = q['log_shadow']
        _png(s, 'log_%s_shadow' % w)
        woods['log_%s_shadow' % w] = [s.shape[1], s.shape[0], q['log_shadow_foot'][0] + 4, q['log_shadow_foot'][1] + 3]
    old = {o: k for k, v in OLD.items() for o in v.split()}
    dump = lambda o: json.dumps(o, separators=(',', ':'))
    open(JS, 'w').write(TEMPLATE % dict(old=dump(old), tab=dump(tab), wood=dump(woods), col=dump(col)))
    json.dump(dict(note='the valley\'s new plants (tools/art2x/reset/plants.py install): size, foot and touch of each picture; touch = the px '
                        'that stand on the ground, [[x0, x1, y], ...]', pieces=info), open(os.path.join(OUT, 'plants.json'), 'w'), indent=1)
    print('wrote', len(os.listdir(OUT)), 'files in', OUT, 'and', JS)


def judge(out):
    """the critic folder: each kind's three on the new grass by day, the same by night, the wind frames, the stumps and logs. Today's art
    and the reference are not in it (the coordinator adds the comparisons). The brief is by hand"""
    show(out)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'show':
        show(sys.argv[2])
    elif cmd == 'check':
        sys.exit(1 if check() else 0)
    elif cmd == 'install':
        install()
    elif cmd == 'judge':
        judge(sys.argv[2])
    else:
        print(__doc__)
