"""Builds a phase-1b judge folder (judge/1b_b<N>_r<R>/) from the in-game captures (shots1b.js): every style in every facing on
both 2x bodies at 1x (view pixels) and 3x, frame-by-frame walk strips, the hoe and the axe, the world by day and at night, every
hair colour and dye, and today's 1x hair beside the new for the comparison.
  python3 judge1b.py <captures dir> <folder name> <style,style,...> [--ages|--owner]   (--ages: idle S W N E only, for an age check; --owner: the owner's sheets for a locked batch)"""
import os, sys
from PIL import Image, ImageDraw, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__))
TWO_D = os.path.normpath(os.path.join(HERE, '..', '..'))
BG = (78, 74, 52, 255); INK = (226, 220, 204, 255); DARK = (24, 22, 26, 255)
DYES = ['tips', 'ombre', 'roots', 'streak', 'highlights', 'under', 'split', 'fringe']
up = lambda im, k: im.resize((im.width * k, im.height * k), Image.NEAREST)

def label(im, text, h=14):
    out = Image.new('RGBA', (im.width, im.height + h), DARK); out.alpha_composite(im.convert('RGBA'), (0, h))
    ImageDraw.Draw(out).text((3, 2), text, fill=INK); return out

def row(ims, gap=4, bg=DARK):
    w = sum(i.width for i in ims) + gap * (len(ims) - 1); h = max(i.height for i in ims)
    out = Image.new('RGBA', (w, h), bg); x = 0
    for i in ims: out.alpha_composite(i.convert('RGBA'), (x, 0)); x += i.width + gap
    return out

def stack(ims, gap=4):
    w = max(i.width for i in ims); h = sum(i.height for i in ims) + gap * (len(ims) - 1)
    out = Image.new('RGBA', (w, h), DARK); y = 0
    for i in ims: out.alpha_composite(i.convert('RGBA'), (0, y)); y += i.height + gap
    return out

def cells(im, n, rows, fw=96, fh=128, g=48, crop=None):
    """the frames of a capture grid: rows of n frames (each frame fw x fh under a g px gap)"""
    out = []
    for r in range(rows):
        L = []
        for f in range(n):
            c = im.crop((f * fw, r * (fh + g) + g, f * fw + fw, r * (fh + g) + g + fh))
            L.append(c.crop(crop) if crop else c)
        out.append(L)
    return out

HEAD = (16, 14, 80, 78)   # the head and shoulders inside a 96x128 frame

def today(style, body):
    """today's 1x hair on today's 1x body, doubled to the 2x frame size (idle S, W, N, E)"""
    pl = os.path.join(TWO_D, 'spr', 'lpc', 'pl')
    b = Image.open(os.path.join(pl, 'pl_base.png')).convert('RGBA'); h = Image.open(os.path.join(pl, f'pl_hair_{style}.png')).convert('RGBA')
    out = []
    for R in (10, 9, 8, 11):
        f = b.crop((0, R * 64, 48, R * 64 + 64)).copy(); f.alpha_composite(h.crop((0, R * 64, 48, R * 64 + 64)))
        g = Image.new('RGBA', f.size, BG); g.alpha_composite(f); out.append(up(g, 2))
    return out

def ages(cap, name, styles):
    """a small age-check folder: the given styles, both bodies, idle S W N E at 1x and 3x"""
    J = os.path.join(HERE, 'judge', name); os.makedirs(J, exist_ok=True)
    O = lambda f: Image.open(os.path.join(cap, f)).convert('RGBA')
    for body in 'mf':
        full = []; heads = []
        for st in styles:
            c = cells(O(f'idle_{body}_{st}.png'), 1, 4)
            full.append(label(row([c[i][0] for i in range(4)], 2, BG), f'{st}: S W N E'))
            heads.append(label(row([c[i][0].crop(HEAD) for i in range(4)], 2, BG), st))
        stack(full).save(os.path.join(J, f'ages_{body}_1x.png')); up(stack(full), 3).save(os.path.join(J, f'ages_{body}_3x.png'))
    print('wrote', J)

def owner(cap, name, styles):
    """the owner's sheets for a locked batch: every style on both bodies in every facing (3x), day and night, every colour and
    dye, and a walk GIF per body (every style side by side, walking W then S)"""
    J = os.path.join(HERE, 'judge', name); os.makedirs(J, exist_ok=True)
    O = lambda f: Image.open(os.path.join(cap, f)).convert('RGBA')
    for body in 'mf':
        B = 'male' if body == 'm' else 'female'
        heads = [label(row([c[0].crop(HEAD) for c in cells(O(f'idle_{body}_{st}.png'), 1, 4)], 2, BG), f'{st}: S W N E') for st in styles]
        up(stack([row(heads[i:i + 2], 8) for i in range(0, len(heads), 2)], 6), 3).save(os.path.join(J, f'styles_{body}_3x.png'))
        full = [label(row([c[0] for c in cells(O(f'idle_{body}_{st}.png'), 1, 4)], 2, BG), st) for st in styles]
        stack([row(full[i:i + 5], 8) for i in range(0, len(full), 5)], 6).save(os.path.join(J, f'styles_{body}_1x.png'))
        dn = [label(row([O(f'day_{body}_{st}.png'), O(f'night_{body}_{st}.png'), O(f'nightN_{body}_{st}.png'),
                         ImageOps.autocontrast(O(f'moon_{body}_{st}.png').convert('RGB'), cutoff=1).convert('RGBA')], 2),
                    f'{st}: day | night, lantern | from behind | moon only (brightened)') for st in styles]
        up(stack([row(dn[i:i + 2], 8) for i in range(0, len(dn), 2)], 6), 2).save(os.path.join(J, f'day_night_{body}_2x.png'))
        for st in sorted({styles[0], styles[min(3, len(styles) - 1)]}):
            dy = [label(row([x[0].crop(HEAD) for x in cells(O(f'dye_{body}_{st}_{d}.png'), 1, 4)], 1, BG), d) for d in DYES]
            cols = [row([x[0].crop(HEAD) for x in cells(O(f'col_{body}_{st}_{i}.png'), 1, 4)], 1, BG) for i in range(14)]
            up(stack([label(stack([row(cols[i:i + 7], 6) for i in (0, 7)], 6), f'{st}: all 14 colours'),
                      label(stack([row(dy[i:i + 4], 6) for i in (0, 4)], 6), f'{st}: the 8 second-colour dyes')], 8), 2).save(
                os.path.join(J, f'colours_dyes_{body}_{st}_2x.png'))
        # the walk: every style side by side, W then S, frame by frame
        fr = []
        walks = {st: cells(O(f'walk_{body}_{st}.png'), 9, 4) for st in styles}
        for r in (1, 2):
            for f in range(1, 9):
                fr.append(up(row([walks[st][r][f].crop((14, 10, 82, 126)) for st in styles], 0, BG), 2))
        fr = [Image.alpha_composite(Image.new('RGBA', f.size, BG), f).convert('P', palette=Image.ADAPTIVE) for f in fr]
        fr[0].save(os.path.join(J, f'walk_{body}.gif'), save_all=True, append_images=fr[1:], duration=110, loop=0)
    print('wrote', J)

def main(cap, name, styles):
    J = os.path.join(HERE, 'judge', name); os.makedirs(J, exist_ok=True)
    O = lambda f: Image.open(os.path.join(cap, f)).convert('RGBA')
    for body in 'mf':
        B = 'male' if body == 'm' else 'female'
        idle = []; idle_head = []
        for st in styles:
            c = cells(O(f'idle_{body}_{st}.png'), 1, 4)
            idle.append(label(row([c[i][0] for i in range(4)], 2, BG), f'{st}: S W N E'))
            idle_head.append(label(row([c[i][0].crop(HEAD) for i in range(4)], 2, BG), f'{st}'))
        sheet = stack(idle); sheet.save(os.path.join(J, f'styles_{body}_1x.png'))
        half = (len(styles) + 1) // 2
        up(stack(idle_head[:half]), 3).save(os.path.join(J, f'styles_{body}_3x_a.png'))
        up(stack(idle_head[half:]), 3).save(os.path.join(J, f'styles_{body}_3x_b.png'))
        # walk: every style's four rows at 1x; three styles frame by frame at 3x
        strips = []
        for st in styles[:1] + styles[3:4] + styles[-1:]:
            c = cells(O(f'walk_{body}_{st}.png'), 9, 4)
            strips.append(label(row([f.crop((14, 10, 82, 126)) for f in c[1]], 2, BG), f'{st}: walk W, frames 0-8'))
            strips.append(label(row([f.crop((14, 10, 82, 126)) for f in c[2]], 2, BG), f'{st}: walk S, frames 0-8'))
        up(stack(strips), 3).save(os.path.join(J, f'strip_walk_{body}_3x.png'))
        # tools: the hoe (the plain sheet's swing rows) and the axe (the hair's own axe sheet)
        for t in ('hoe', 'axe'):
            stack([label(O(f'{t}_{body}_{st}.png'), f'{st}: {t} swing, rows N W S E') for st in styles]).save(os.path.join(J, f'{t}_{body}_1x.png'))
            for i in range(0, len(styles), 5):   # larger, five styles a sheet: the head and shoulders of every frame
                rows_ = []
                for st in styles[i:i + 5]:
                    c = cells(O(f'{t}_{body}_{st}.png'), 8, 4)
                    rows_.append(label(stack([row([f.crop((8, 6, 88, 100)) for f in r], 2, BG) for r in c], 2), f'{st}: {t} swing, rows N W S E, frames 0-7'))
                up(stack(rows_), 2).save(os.path.join(J, f'{t}_{body}_2x_{i // 5 + 1}.png'))
        for i in range(0, len(styles), 5):
            rows_ = []
            for st in styles[i:i + 5]:
                c = cells(O(f'walk_{body}_{st}.png'), 9, 4)
                rows_.append(label(stack([row([f.crop((14, 10, 82, 126)) for f in r], 2, BG) for r in c], 2), f'{st}: walk, rows N W S E, frames 0-8'))
            up(stack(rows_), 2).save(os.path.join(J, f'walk_{body}_2x_{i // 5 + 1}.png'))
        # day and night in the world
        dn = [label(row([O(f'day_{body}_{st}.png'), O(f'night_{body}_{st}.png'), O(f'nightN_{body}_{st}.png'), O(f'moon_{body}_{st}.png'),
                         ImageOps.autocontrast(O(f'moon_{body}_{st}.png').convert('RGB'), cutoff=1).convert('RGBA')], 2),
                    f'{st}: day | lantern | lantern N | moon only | moon, levels stretched') for st in styles]
        night = stack([row(dn[i:i + 3], 6) for i in range(0, len(dn), 3)], 6)
        night.save(os.path.join(J, f'day_night_{body}_1x.png')); up(night, 2).save(os.path.join(J, f'day_night_{body}_2x.png'))
        # every colour and every dye
        for st in sorted({styles[0], styles[min(3, len(styles) - 1)]}):
            cols = [row([x[0].crop(HEAD) for x in cells(O(f'col_{body}_{st}_{i}.png'), 1, 4)], 1, BG) for i in range(14)]
            up(stack([row(cols[i:i + 7], 6) for i in (0, 7)], 6), 2).save(os.path.join(J, f'colours_{body}_{st}_2x.png'))
            dy = [label(row([x[0].crop(HEAD) for x in cells(O(f'dye_{body}_{st}_{d}.png'), 1, 4)], 1, BG), d) for d in DYES]
            up(stack([row(dy[i:i + 4], 6) for i in (0, 4)], 6), 2).save(os.path.join(J, f'dyes_{body}_{st}_2x.png'))
        # today's hair (1x, doubled) beside the new, idle S W N E
        cmp = []
        for st in styles:
            new = [x[0] for x in cells(O(f'idle_{body}_{st}.png'), 1, 4)]
            cmp.append(label(row([row([f.crop(HEAD) for f in today(st, body)], 1, BG), row([f.crop(HEAD) for f in new], 1, BG)], 10),
                             f'{st}: TODAY (1x doubled)  |  NEW 2x'))
        half = (len(cmp) + 1) // 2
        up(stack(cmp[:half]), 2).save(os.path.join(J, f'today_vs_new_{body}_2x_a.png'))
        up(stack(cmp[half:]), 2).save(os.path.join(J, f'today_vs_new_{body}_2x_b.png'))
    for f in ('world_day_phone_m.png', 'world_night_phone_f.png', 'world_day_desktop.png'):
        if os.path.exists(os.path.join(cap, f)): Image.open(os.path.join(cap, f)).save(os.path.join(J, f))
    print('wrote', J)

if __name__ == '__main__':
    (ages if '--ages' in sys.argv else owner if '--owner' in sys.argv else main)(sys.argv[1], sys.argv[2], sys.argv[3].split(','))
