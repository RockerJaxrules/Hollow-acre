#!/usr/bin/env python3
"""cold_judge.py: a cold critics' folder for what she wears on her head (P1 B7 hats, B8 glasses and jewellery).

    python3 -I cold_judge.py <hats|acc> <folder> <key file> <seed>

Every piece gets a letter in a shuffled order, today's own drawing of the same thing hidden among them under a letter of its
own, and nothing in the folder says which is which or what a piece is meant to be. The key goes to <key file>, which stays
outside the folder. Written:
  sheet_1.png ..    six pieces a sheet, one row each: the letter, the head and shoulders S E N W at 4x, the whole figure S E N W
                    at the size the game shows it
  night_1.png ..    the same rows at 2x by the game's moonlight, on its tilled soil
  brief.txt         the same words for every folder: name it cold, score it, say what is wrong
"""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
import hair_judge as HJ

GROUND = (104, 112, 100, 255)
BRIEF = """You are judging pixel art for a 2D farming game with a dark autumn mood. Each lettered row is a player character wearing ONE
thing on the head, the face or the neck, seen from the front, from her right, from behind and from her left. On the left at
four times its size, on the right at the size a player sees it. The rows come from more than one hand.

Judge only the thing that is worn, not the body, the hair or the clothes. Take the rows in order and, for each letter:
  1. Look at the small figures first. Say in two or three words what the thing is. If you can't tell, or it reads as something
     else, say what it reads as.
  2. Is it the same thing from all four sides? Name any side that fails.
  3. A score out of 10 as finished art in a game people pay for (5 = passable, 7 = good, 8 = very good).
  4. The one change that would help it most.
  5. BLOCKING, if a player would take it for a mistake.
Then look at the night sheets: name any letter that is lost against the hair or the face.
Last, order all the letters from best to worst.

A piece worn on one side only may not show from the other side. That is not a fault.
"""


def rows_of(kind):
    """[(name, 'new' or 'today', the four frames)]"""
    out = []
    if kind == 'hats':
        import hats as M
        import hats_judge as J
        for h in M.HG.HAT:
            out.append((h, 'new', J.frames(h, 'bob')))
            if os.path.exists(os.path.join(J.TODAY, 'pl_hat_%s.png' % h)):
                out.append((h, 'today', [J.today_frame(h, f) for f in M.FACINGS]))
    else:
        import acc as M
        import acc_judge as J
        for a in M.ids():
            out.append((a, 'new', J.frames(a)))
            out.append((a, 'today', [J.today_frame(a, f) for f in M.FACINGS]))
    return out


def main(kind, out, keyfile, seed):
    os.makedirs(out, exist_ok=True)
    R = rows_of(kind)
    random.Random(seed).shuffle(R)
    key = {}
    for s in range(0, len(R), 6):
        part = R[s:s + 6]
        day = Image.new('RGBA', (28 + 4 * 184 + 4 * 50, len(part) * 188), GROUND)
        nig = Image.new('RGBA', (28 + 4 * 96, len(part) * 130), (20, 24, 34, 255))
        d, e = ImageDraw.Draw(day), ImageDraw.Draw(nig)
        for j, (name, whose, F) in enumerate(part):
            c = chr(65 + s + j)
            key[c] = [name, whose]
            d.text((8, j * 188 + 84), c, fill=(255, 250, 230, 255))
            e.text((8, j * 130 + 60), c, fill=(255, 250, 230, 255))
            for i, a in enumerate(F):
                im = Image.fromarray(a)
                day.alpha_composite(im.crop((1, 0, 47, 47)).resize((184, 188), Image.NEAREST), (28 + i * 184, j * 188))
                day.alpha_composite(im, (28 + 4 * 184 + i * 50, j * 188 + 62))
                n = Image.fromarray(HJ.on_soil_night(a)).convert('RGBA')
                nig.alpha_composite(n.resize((n.width * 2, n.height * 2), Image.NEAREST).crop((0, 0, 96, 128)), (28 + i * 96, j * 130))
        day.convert('RGB').save(os.path.join(out, 'sheet_%d.png' % (s // 6 + 1)))
        nig.convert('RGB').save(os.path.join(out, 'night_%d.png' % (s // 6 + 1)))
    open(os.path.join(out, 'brief.txt'), 'w').write(BRIEF)
    json.dump(key, open(keyfile, 'w'), indent=0)
    print(out, sorted(os.listdir(out)), len(key), 'pieces')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]))
