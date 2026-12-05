"""Builds judge/1a_r1/ from the in-game captures (shots1a.js): every clip and facing of both 2x bodies as the game drew
them, at 1x (view pixels) and 3x, the world by day and night on desktop and phone, the skin recolours, GIFs of the walk
and an axe swing, and today's 1x body (doubled) for the motion comparison.
  python3 judge1a.py <captures of the male> <captures of the female> [round]"""
import os, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
TWO_D = os.path.normpath(os.path.join(HERE, '..', '..'))
CLIPS = ['walk', 'run', 'idle', 'thrust', 'slash', 'hurt', 'spellcast', 'sit']
TOOLS = ['axe', 'hoe', 'pick', 'can', 'rod']

def label(im, text, h=14):
    out = Image.new('RGBA', (im.width, im.height + h), (24, 22, 26, 255)); out.alpha_composite(im.convert('RGBA'), (0, h))
    ImageDraw.Draw(out).text((4, 2), text, fill=(226, 220, 204, 255)); return out

def stack(ims, gap=6):
    w = max(i.width for i in ims); h = sum(i.height for i in ims) + gap * (len(ims) - 1)
    out = Image.new('RGBA', (w, h), (24, 22, 26, 255)); y = 0
    for i in ims: out.alpha_composite(i, (0, y)); y += i.height + gap
    return out

up = lambda im, k: im.resize((im.width * k, im.height * k), Image.NEAREST)

def gif(src, row, frames, out, k=3, ms=110):
    im = Image.open(src).convert('RGBA'); fw, fh = 96, 128 + 48
    fr = [up(im.crop((f * fw, row * fh, f * fw + fw, row * fh + fh)), k) for f in frames]
    fr = [Image.alpha_composite(Image.new('RGBA', f.size, (78, 74, 52, 255)), f).convert('P', palette=Image.ADAPTIVE) for f in fr]
    fr[0].save(out, save_all=True, append_images=fr[1:], duration=ms, loop=0)

def main(dm, df, rnd='1a_r1'):
    J = os.path.join(HERE, 'judge', rnd); os.makedirs(J, exist_ok=True)
    for body, d in (('m', dm), ('f', df)):
        clips = [label(Image.open(os.path.join(d, f'body_{c}.png')), f'{body} body: {c}  (rows N, W, S, E' + (')' if c != 'hurt' else '; S only)')) for c in CLIPS]
        sheet = stack(clips); sheet.save(os.path.join(J, f'b_{body}_clips_1x.png'))
        for c in CLIPS: up(Image.open(os.path.join(d, f'body_{c}.png')), 3).save(os.path.join(J, f'b_{body}_{c}_3x.png'))
        tools = [label(Image.open(os.path.join(d, f'tool_{t}.png')), f'{body} body: thrust with the {t} (rows N, W, S, E; the tool and the 2x fists drawn by the game)') for t in TOOLS]
        stack(tools).save(os.path.join(J, f'b_{body}_tools_1x.png'))
        for t in TOOLS: up(Image.open(os.path.join(d, f'tool_{t}.png')), 3).save(os.path.join(J, f'b_{body}_tool_{t}_3x.png'))
        skin = stack([label(Image.open(os.path.join(d, 'body_skin_dark_idle.png')), 'skin recoloured dark'),
                      label(Image.open(os.path.join(d, 'body_skin_pale_idle.png')), 'skin recoloured pale')])
        skin.save(os.path.join(J, f'b_{body}_skin_1x.png')); up(skin, 3).save(os.path.join(J, f'b_{body}_skin_3x.png'))
        world = []
        for t in ('day', 'night'):
            a = Image.open(os.path.join(d, f'world_{t}_desktop.png')).convert('RGBA'); world.append(label(a.crop((360, 200, 920, 520)), f'desktop 1280x720, {t} (crop)'))
            p = Image.open(os.path.join(d, f'world_{t}_phone.png')).convert('RGBA'); cx, cy = p.width // 2, p.height // 2
            world.append(label(p.crop((cx - 420, cy - 360, cx + 420, cy + 300)), f'phone 390x844 (3 px per CSS px), {t} (crop)'))
        stack(world).save(os.path.join(J, f'b_{body}_world_1x.png'))
        a = Image.open(os.path.join(d, 'world_night_desktop.png')).convert('RGBA'); up(a.crop((560, 270, 720, 430)), 3).save(os.path.join(J, f'b_{body}_world_night_3x.png'))
        a = Image.open(os.path.join(d, 'world_day_desktop.png')).convert('RGBA'); up(a.crop((560, 270, 720, 430)), 3).save(os.path.join(J, f'b_{body}_world_day_3x.png'))
        gif(os.path.join(d, 'body_walk.png'), 1, range(1, 9), os.path.join(J, f'b_{body}_walk_W.gif'))
        gif(os.path.join(d, 'tool_axe.png'), 1, range(0, 8), os.path.join(J, f'b_{body}_axe_W.gif'), ms=90)
    old = Image.open(os.path.join(TWO_D, 'spr', 'lpc', 'pl', 'pl_base.png')).convert('RGBA')
    old2 = up(old, 2); bg = Image.new('RGBA', old2.size, (78, 74, 52, 255)); bg.alpha_composite(old2)
    bg.save(os.path.join(J, 'a_today_body_rows_1x.png'))
    print('ok', J)

if __name__ == '__main__':
    main(*sys.argv[1:])
