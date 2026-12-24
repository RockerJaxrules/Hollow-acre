"""people_w_judge.py: the critics' folder for a group of the town's women and Everett (people_w.py review <folder> who,who). Part One is
blind: each new drawing and the figure the game draws today under a letter of its own, and no name in the brief or on a file. Who they are
is in two/, with its own brief. The key is KEY, here and not in the folder."""
import os
import numpy as np
from PIL import Image
import core as C
import creatures as K
import people as Q
import people_judge as J
import people_w as M
from creatures_judge import grid

F = 'SENW'
KEY = {('pip', 'ida', 'june', 'cora'): 'june.today ida.new cora.today pip.new june.new cora.new pip.today ida.today'.split(),
       ('nell', 'orla', 'della', 'maud'): 'della.new maud.today nell.new orla.today maud.new della.today orla.new nell.today'.split()}
NAME = {'pip': 'everett', 'ida': 'ida', 'june': 'june', 'cora': 'cora', 'nell': 'nell', 'orla': 'orla', 'della': 'della', 'maud': 'maud'}
GROUND = {'E': 3, 'W': 3, 'S': 2.4, 'N': 2.4}                # px of ground a frame, as the game steps them (src/people3.js)
WHAT = {
    'pip': 'EVERETT, twelve, a boy: he works his cousin\'s till after school and writes everything down in a notebook. Bright, serious, a bit '
           'proud. He must be a CHILD, not a small man: head, shoulders, legs. Plain warm clothes',
    'ida': 'IDA, fifty, the pastor\'s wife: plays the organ, feeds everybody, pats your hand. Soft, warm, neat. She carries a hymn book',
    'june': 'JUNE, 26: carries the mail and knows everything. Quick, chatty, on her feet all day',
    'cora': 'CORA, 51, the schoolteacher: she counts things. Tall, thin, exact, dry, not unkind',
    'nell': 'NELL, 39, the carpenter: cheerful, blunt, says every number twice. Fit and lively, in her late thirties, not twenty. Her work shirt is\n'
            '       open at the collar on purpose, as a work shirt is: say if it reads as anything else',
    'orla': 'ORLA, 58, a widow, keeps the orchard and jokes about dying. Sturdy, upright, brown from the sun. She carries her apples',
    'della': 'DELLA, 62, the midwife: gentle and certain. Two long plaits going grey, thin gold glasses. She carries her bag',
    'maud': 'MAUD, 45, the quarry\'s foreman: blunt, strong, fair. She stands with her fists on her hips and walks with them down',
}
# what else a group's critics look at: the funeral's and the last question
HOME = {'pip': "June's bag and letter and Cora's slate stay at home for it", 'nell': "Nell's saw and pouch, Orla's apples and Della's bag stay at home for it"}
LAST = {'pip': 'Everett: does he read as twelve in every facing? Name anything that makes him older.',
        'nell': 'Age: does each look the age given above, in every facing? Nell and Maud both have a ponytail and a band: could you mix them up at 1x?'}
BRIEF = '''THE TOWNSPEOPLE, GROUP %(n)s, ROUND 1. World sprites for a farming game with a horror story,
one art pixel per game unit, every pixel typed by hand, seen at 1x on a 640 x 360 screen (shown enlarged on the player's display). Each frame
is 48 x 64 px. The light is top left in every facing. The palette is the game's dark autumn.

PART ONE is mixed: %(cold)d drawings, lettered A to %(last)s, two of each person by different hands or at different times. Nothing tells you which
is which or who is who. Finish it, and write it down, before you open the folder two/.

  1. cold_1x, then cold_4x (columns A to %(last)s; rows S facing us, E, N from behind, W). One line for each letter: who is this, how old, what is
     their work, what mood are they in? Name anything that can't be meant (another age or sex, another trade, an odd part, a sore, an open
     mouth), with the facing and the px that cause it. At 1x a misread is BLOCKING.
  2. piece_<letter>_1x and _4x: the whole sprite, standing and then the walk's eight steps, S E N W. heads_8x and night_1x, _4x: the same letters.
     Score each letter out of 10 as a world sprite at this density: standing, and the walk. Pair the letters you think are one person and
     say which of the two you would put in the game, and what it still lacks.
  3. Hair, face, line: what does the back of each head read as? Is the mouth calm and closed? Is the line firm on the grass by day and by night?

When part one is written down, open two/brief_two.txt.
Not judged: the grass and the shadows under the feet.
'''
TWO = '''PART TWO shows only the drawings now proposed, by name. Read this when part one is written down. They should be:
%(what)s

  4. outlines_1x, _4x: these, then the two women done earlier and the player: has each a shape of their own, or is one another with new hair?
     scale_1x, _3x: beside the player, Caitlyn and Agnes, by day and at night: one hand, one scale?
  5. <name>_idle_4x: rest, the breath twice, the blink. <name>_values_4x: four flat values: do the parts separate?
  6. <name>_walk_EW.gif, _SN.gif: the ground goes by as the game moves it. Do they walk, or slide, or hop? Both feet to be seen in every step?
     Do the arms, and what is carried, go with the step? Is it their own walk at their own age? Score each walk out of 10.
  7. funeral_1x, _4x: in mourning, by day and at night. %(home)s. Are they still themselves?
     Does any part sink into the next?
  8. %(last8)s

Give each person ONE first fix, the best and the weakest facing, and mark anything BLOCKING. Don't soften anything.
Not judged: the grass and the shadows under the feet.
'''


def piece(key, f, k=0, clip='idle'):
    who, which = key.split('.')
    return M.rgba(who, f, k, clip) if which == 'new' else Q.today(who, f, k, clip)


def loop(who, faces, path, s=3):
    """two walks side by side, the ground going by under each"""
    d = {'S': (0, 1), 'E': (1, 0), 'N': (0, -1), 'W': (-1, 0)}
    fr, px = [], GROUND[faces[0]]
    for k in range(int(round(192 / px))):
        out = []
        for f in faces:
            g = K.farm_ground(56, 72, int(round(d[f][0] * px * k)) % 192, int(round(d[f][1] * px * k)) % 192)
            K.foot_shadow(g, 28, 64, 9)
            K.over(g, M.rgba(who, f, k % 8 + 1, 'walk'), 4, 4)
            out.append(g)
        im = Image.fromarray(np.hstack(out).astype(np.uint8))
        fr.append(im.resize((im.width * s, im.height * s), Image.NEAREST))
    fr[0].save(path, save_all=True, append_images=fr[1:], duration=1000 // M.gait(who)['fps'], loop=0)


def main(out, who):
    os.makedirs(out, exist_ok=True)
    j = lambda n: os.path.join(out, n)
    key = KEY[tuple(who)]
    letters = [chr(65 + i) for i in range(len(key))]

    def put(rows, labs, cols, name, scales=(1, 4), tw=24):
        for s in scales:
            grid(rows, labs, cols, s, tw).save(j('%s_%dx.png' % (name, s)))
    cold = [[piece(k, f) for k in key] for f in F]
    put(cold, list(F), letters, 'cold')
    put([[J.night(a) for a in r] for r in cold], list(F), letters, 'night')
    put([[a[8:46] for a in r] for r in cold], list(F), letters, 'heads', (8,))
    steps = ['stand'] + [str(k) for k in range(1, 9)]
    for a, k in zip(letters, key):
        put([[piece(k, f)] + [piece(k, f, i, 'walk') for i in range(1, 9)] for f in F], list(F), steps, 'piece_' + a)
    first = out
    out = j('two')
    os.makedirs(out, exist_ok=True)
    line = ['her', 'mae', 'agnes'] + list(who)
    pic = lambda w, f, look='day': Q.her(f) if w == 'her' else Q.rgba(w, f, 0, 'funeral' if look == 'black' else 'day') if w in Q.IDS else M.rgba(w, f, 0, 'idle', look)
    put([[J.solid(pic(w, f)) for w in list(who) + ['mae', 'agnes', 'her']] for f in F], list(F), [NAME.get(w, {'mae': 'caitlyn', 'her': 'player'}.get(w, w)) for w in list(who) + ['mae', 'agnes', 'her']], 'outlines')
    dark = lambda a: C.night(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]))[..., :3]
    rows = [J.strip([pic(w, f) for w in line]) for f in 'SE']
    J.save(np.vstack([np.hstack(rows), dark(np.hstack(rows))]), out, 'scale', 3)
    black = np.vstack([J.strip([pic(w, f, 'black') for f in g for w in who]) for g in ('SE', 'NW')])
    J.save(np.vstack([black, dark(black)]), out, 'funeral', 4)
    for w in who:
        put([[M.rgba(w, f, k) for k in range(4)] for f in F], list(F), ['rest', 'breath', 'breath', 'blink'], NAME[w] + '_idle', (4,))
        put([[J.values(M.rgba(w, f)) for f in F]], [''], list(F), NAME[w] + '_values', (4,))
        for faces in ('SN', 'EW'):
            loop(w, faces, j('%s_walk_%s.gif' % (NAME[w], faces)))
    say = {'n': 1 + list(KEY).index(tuple(who)), 'cold': len(key), 'last': letters[-1], 'home': HOME[who[0]], 'last8': LAST[who[0]],
           'what': '\n'.join('       ' + WHAT[w] for w in who)}
    for path, text in ((os.path.join(first, 'brief.txt'), BRIEF), (j('brief_two.txt'), TWO)):
        with open(path, 'w') as fh:
            fh.write(text % say)
    for d in (first, out):
        print(os.path.basename(d) + ':', ' '.join(sorted(os.listdir(d))))
