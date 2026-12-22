#!/usr/bin/env python3
"""faces_judge.py: the critic folder for her fear faces and HUD head (P1 B9).

    python3 -I faces.py judge <folder>      (the folder: tools/art2x/judge/<name>, gitignored, or the scratchpad)

Round 3 (judge/her_faces_r3; round 2 was judge/her_faces_r2, round 1 judge/her_faces_r1). Writes, the sprites on a
transparent ground, the HUD in its own box as the game shows it (fear378.js fearHudBuild: the #1a120c fill and its 1 px
#5a3e22 ring) and as the bare cut:
  sprite_1x.png / sprite_4x.png        rows: NEW (her idle S frame 0 with each fear state, this round), ROUND 2 (the same
                                       states as round 2 drew them: faces_f.tier_r2, context), TODAY (the game as
                                       shipped: today's player, idle S frame 0, painted by today's fearSprFace), TODAY
                                       ?sh=1 (her frame as today's flag draws it: no fear face on a reset frame); columns
                                       tier 0, tier 1 glancing right and left, tier 2, tier 3 (its sweat), tier 4
                                       (without and with its tear)
  sprite_grey_4x.png / _night_4x.png   NEW, ROUND 2 and TODAY, in grey and under the game's moon grade (core.grey,
                                       core.night)
  face_8x.png                          NEW's and ROUND 2's faces, x14-33 y20-36, at 8x
  hud_3x.png / hud_1x.png              rows NEW, ROUND 2, TODAY, TODAY ?sh=1 (today's painter on her reset frame);
                                       columns every state the HUD shows: tiers 0-4, the blink at tiers 0-2 (from tier
                                       3 a blink shows the open face), tier 1's glance both ways, tier 3 with its
                                       sweat, tier 4 with and without its tear; 3x is the game's own size (57x48 css
                                       px), in the box
  hud_cut_3x.png                       NEW's HUD cuts alone (no box), transparent
  hud_grey_3x.png / hud_night_3x.png   NEW, ROUND 2 and TODAY in grey and under the moon grade
  hud_game.gif                         NEW, ROUND 2 and TODAY side by side at 3x through tiers 0-4 at the game's timing
                                       (the blink 0.13 s, tier 1's glance flicking across, the shake from tier 3, tier
                                       4's tear on 1 s in 3.2)
TODAY is rendered by the game's own painters, read only: src/fear378.js fearPaint and fearRestMouth, src/custom.js
rampRGB, src/wardrobe378.js wdRamp, run in node on spr/lpc/farmer.png's idle S frame 0 (the shipped default look) at its
WD_ANC anchor [23, 30], and on her locked frame at her body_f.json anchor [24, 27] with her skin's first pick (what ?sh=1
paints in the HUD today). Nothing from any reference library is copied here; the comparisons are added by the
coordinator. The brief is by hand.
"""
import os, sys, json, subprocess
import numpy as np
from PIL import Image, ImageDraw
import core as C
import faces as FA
import faces_f as FF

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
SRC = os.path.join(ROOT, 'src')
TODAY_ANC = [23, 30, 0, 39]           # WD_ANC[''][10][0] (src/wardrobe378.js), today's base
HER_ANC = [24, 27, 0, 37]             # spr/sh/pl/body_f.json anc['10']['0']
HER_SKIN = '#fcc49c'                  # body_f.json look.c.skin (her first pick)
TODAY_SKIN = '#e8b48c'                # LOOK_BASE.skin (src/custom.js)
BG = (58, 56, 62, 255)
INK = (236, 232, 222, 255)

# read only: the game's painters, cut out of src/ by name and run in node on a frame's pixels
JS = r"""
const fs=require('fs'),path=require('path');const SRC=process.argv[1];const rd=f=>fs.readFileSync(path.join(SRC,f),'utf8');
function fn(t,n){const i=t.indexOf('function '+n+'(');if(i<0)throw n;let k=t.indexOf('{',i),d=0;for(;k<t.length;k++){if(t[k]==='{')d++;else if(t[k]==='}'){d--;if(!d)break;}}return t.slice(i,k+1);}
function line(t,s){const i=t.indexOf(s);if(i<0)throw s;return t.slice(i,t.indexOf('\n',i));}
const cu=rd('custom.js'),wd=rd('wardrobe378.js'),fe=rd('fear378.js');
const code=[fn(cu,'rgb2hsv'),fn(cu,'hsv2rgb'),fn(cu,'hueToward'),fn(cu,'rampRGB'),line(cu,'const hexRGB='),line(wd,'const wdLuma='),fn(wd,'wdRamp'),
  line(fe,'const FEAR_WHITE='),fn(fe,'fearPaint'),fn(fe,'fearPx'),fn(fe,'fearRestMouth')].join('\n');
const WD={legacyRamp:false},WD_RC=new Map(),WD_FW=48,WD_FH=64,WD_ROWDIR={10:'S'};let ANC=null;const wdAnchor=()=>ANC;
eval(code+';globalThis.__f={wdRamp,fearPaint,fearPx,fearRestMouth};');
const job=JSON.parse(fs.readFileSync(0,'utf8')),out=[];
for(const j of job){const d=Uint8ClampedArray.from(j.px);ANC=j.A;if(j.rest)__f.fearRestMouth('',10,11,d,48,0);
  const skin=new Set();for(const c of __f.wdRamp(j.skin))skin.add((c[0]<<16)|(c[1]<<8)|c[2]);
  if(j.st)__f.fearPaint(__f.fearPx(d,48,64,0,0,skin),j.A,'S',j.st);out.push(Array.from(d));}
process.stdout.write(JSON.stringify(out));
"""


def game_paint(frame, anc, skin, rest, sts):
    """today's painters on one frame, for each state st (fearPaint's {tier, blink, glance, tear, sweat}; None: unpainted)"""
    job = [{'px': frame.flatten().tolist(), 'A': anc, 'skin': skin, 'rest': rest, 'st': st} for st in sts]
    r = subprocess.run(['node', '-e', JS, SRC], input=json.dumps(job), capture_output=True, text=True, check=True)
    return [np.array(p, np.uint8).reshape(64, 48, 4) for p in json.loads(r.stdout)]


def game_st(kw, sprite):
    """the st today's code hands fearPaint for a state: the HUD's (fearHud) or the sprite's (drawSpr: no blink there)"""
    t = kw['t']
    st = {'tier': t, 'glance': kw.get('glance', 1) if t == 1 else 0, 'tear': bool(kw.get('tear')), 'sweat': bool(kw.get('sweat'))}
    if not sprite:
        st['blink'] = bool(kw.get('blink'))
    return st


def today_frame():
    im = np.array(Image.open(os.path.join(ROOT, 'spr', 'lpc', 'farmer.png')).convert('RGBA'))
    return im[10 * 64:11 * 64, 0:48].copy()


def cut(a, anc, shake=0, box=True):
    """fearFaceDraw's cut: 19x16 at (A[0]-9+shake, A[1]-6), over the box's fill (or bare)"""
    x, y = anc[0] - 9 + shake, anc[1] - 6
    im = Image.new('RGBA', (19, 16), (26, 18, 12, 255) if box else (0, 0, 0, 0))
    im.alpha_composite(Image.fromarray(np.ascontiguousarray(a[y:y + 16, x:x + 19]), 'RGBA'))
    return np.array(im)


def boxed(h, k):
    """the HUD box at k css px a pixel with its 1 px ring (#5a3e22), as the page draws it"""
    im = Image.fromarray(h, 'RGBA').resize((19 * k, 16 * k), Image.NEAREST)
    out = Image.new('RGBA', (im.width + 2, im.height + 2), (90, 62, 34, 255))
    out.alpha_composite(im, (1, 1))
    return out


def grid(rows, cols, cells, cw, ch, scale, lab_w=150, head=14, ground=(0, 0, 0, 0), heads=None):
    """rows of images (PIL) under column heads, row labels at the left; cells[r][c] at its own size"""
    W, H = lab_w + len(cols) * (cw * scale + 6), head + len(rows) * (ch * scale + 6)
    out = Image.new('RGBA', (W, H), ground)
    d = ImageDraw.Draw(out)
    for c, n in enumerate(cols):
        d.text((lab_w + c * (cw * scale + 6), 1), n, fill=INK)
    for r, n in enumerate(rows):
        y = head + r * (ch * scale + 6)
        d.text((2, y + 2), n, fill=INK)
        for c, im in enumerate(cells[r]):
            if im is not None:
                out.alpha_composite(im, (lab_w + c * (cw * scale + 6), y))
    return out


def up(a, k):
    im = Image.fromarray(np.ascontiguousarray(a), 'RGBA')
    return im.resize((im.width * k, im.height * k), Image.NEAREST) if k != 1 else im


SPR_COLS = [('tier 0', dict(t=0))] + FF.SPRITE_STATES


def r2(kw):
    """a state as round 2 drew it (context)"""
    return FA.rgba(FA.paste(FA.base(), FF.tier_r2(**kw)))


def write(out):
    os.makedirs(out, exist_ok=True)
    her0 = FA.rgba(FA.base())
    tod0 = today_frame()
    # ---- the sprite
    new_s = [FA.rgba(FA.state(**kw)) for _, kw in SPR_COLS]
    r2_s = [r2(kw) for _, kw in SPR_COLS]
    tod_s = game_paint(tod0, TODAY_ANC, TODAY_SKIN, 1, [game_st(kw, True) for _, kw in SPR_COLS])
    sh1_s = [her0 for _ in SPR_COLS]                    # src/sh1.js: fearSprFace draws nothing on a reset frame
    rows = ['NEW', 'ROUND 2', 'TODAY', 'TODAY ?sh=1']
    cols = [n for n, _ in SPR_COLS]
    for k, tag in ((1, '1x'), (4, '4x')):
        grid(rows, cols, [[up(a, k) for a in L] for L in (new_s, r2_s, tod_s, sh1_s)], 48, 64, k,
             lab_w=80 if k == 1 else 110).save(os.path.join(out, 'sprite_%s.png' % tag))
    for fn, tag in ((C.grey, 'grey'), (C.night, 'night')):
        grid(rows[:3], cols, [[up(fn(a), 4) for a in L] for L in (new_s, r2_s, tod_s)], 48, 64, 4, lab_w=110,
             ground=BG).save(os.path.join(out, 'sprite_%s_4x.png' % tag))
    grid(rows[:2], cols, [[up(a[20:37, 14:34], 8) for a in L] for L in (new_s, r2_s)], 20, 17, 8, lab_w=70,
         ground=BG).save(os.path.join(out, 'face_8x.png'))
    # ---- the HUD
    hs = FF.HUD_STATES
    new_h = [cut(FA.rgba(FA.state(**kw)), HER_ANC) for _, kw in hs]
    r2_h = [cut(r2(kw), HER_ANC) for _, kw in hs]
    tod_h = [cut(a, TODAY_ANC) for a in game_paint(tod0, TODAY_ANC, TODAY_SKIN, 1, [game_st(kw, False) for _, kw in hs])]
    sh1_h = [cut(a, HER_ANC) for a in game_paint(her0, HER_ANC, HER_SKIN, 0, [game_st(kw, False) for _, kw in hs])]
    hcols = [n for n, _ in hs]
    grid(rows, hcols, [[boxed(h, 3) for h in L] for L in (new_h, r2_h, tod_h, sh1_h)], 19, 16, 3, lab_w=90,
         ground=BG).save(os.path.join(out, 'hud_3x.png'))
    grid(rows, hcols, [[boxed(h, 1) for h in L] for L in (new_h, r2_h, tod_h, sh1_h)], 19, 16, 1, lab_w=80,
         ground=BG).save(os.path.join(out, 'hud_1x.png'))
    bare = [cut(FA.rgba(FA.state(**kw)), HER_ANC, box=False) for _, kw in hs]
    grid(['NEW'], hcols, [[up(h, 3) for h in bare]], 19, 16, 3, lab_w=40).save(os.path.join(out, 'hud_cut_3x.png'))
    for fn, tag in ((C.grey, 'grey'), (C.night, 'night')):
        grid(rows[:3], hcols, [[boxed(fn(h), 3) for h in L] for L in (new_h, r2_h, tod_h)], 19, 16, 3, lab_w=60,
             ground=BG).save(os.path.join(out, 'hud_%s_3x.png' % tag))
    hud_gif(os.path.join(out, 'hud_game.gif'), her0, tod0)
    print('wrote', out)


def hud_gif(path, her0, tod0):
    """tiers 0-4 at the game's timing, 100 ms a frame: each tier 3.2 s, the blink at 0.6 s and 2.4 s for 0.13 s (one frame),
    tier 1's glance flicking across at 1.6 s, the shake from tier 3 (fear378: every 0.14 s, 0.09 s at 4: here 0 and +-1 on
    alternate frames), tier 4's tear from 2.2 s"""
    seq = []
    for t in range(5):
        for i in range(32):
            s = i / 10
            kw = dict(t=t, blink=i in (6, 24), glance=(1 if s < 1.6 else -1) if t == 1 else 1,
                      sweat=t == 3, tear=t == 4 and s >= 2.2)
            shake = ((i // 1) % 3 - 1) if t >= 3 else 0
            seq.append((kw, shake))
    keys = {}
    for kw, _ in seq:
        keys[json.dumps(kw, sort_keys=True)] = kw
    kl = list(keys)
    tp = game_paint(tod0, TODAY_ANC, TODAY_SKIN, 1, [game_st(keys[k], False) for k in kl])
    tod = dict(zip(kl, tp))
    ims = []
    for kw, sh in seq:
        k = json.dumps(kw, sort_keys=True)
        im = Image.new('RGB', (3 * 61 + 40, 70), BG[:3])
        d = ImageDraw.Draw(im)
        d.text((4, 2), 'NEW   tier %d' % kw['t'], fill=INK[:3])
        d.text((76, 2), 'ROUND 2', fill=INK[:3])
        d.text((148, 2), 'TODAY', fill=INK[:3])
        hk = dict(kw, hud=True)
        a = boxed(cut(FA.rgba(FA.state(**hk)), HER_ANC, sh), 3)
        r = boxed(cut(r2(dict(kw, hud=True)), HER_ANC, sh), 3)
        b = boxed(cut(tod[k], TODAY_ANC, sh), 3)
        im.paste(a, (4, 16), a)
        im.paste(r, (76, 16), r)
        im.paste(b, (148, 16), b)
        ims.append(im)
    ims[0].save(path, save_all=True, append_images=ims[1:], duration=100, loop=0)


if __name__ == '__main__':
    write(sys.argv[1])
