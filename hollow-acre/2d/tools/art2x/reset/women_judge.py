#!/usr/bin/env python3
"""women_judge.py: the critics' folder for the town's women on the player's rig. Every drawing has a letter, in every file and in both briefs;
the ones the game shows today are among them. No name anywhere: the key is KEY, here and not in the folder.

    python3 -I women_judge.py <folder> <key> <the commit whose sheets are today's>"""
import io, json, os, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
import core as C
import creatures as K
import people_judge as J
import people_w as PW
import sample as SM
import women as V
from creatures_judge import grid

F = 'SENW'
KEY = {'1': 'nell.today mae.new june.today nell.new mae.today june.new'.split(), '2': 'mae.new mae.today'.split(),
       '3': 'june.new nell.today mae.today nell.new june.today mae.new'.split(),
       '4': 'nell.new june.today iris.new mae.today tess.new june.new nell.today mae.new'.split(),
       '5': 'agnes.today cora.new ida.new maud.today orla.new della.today ida.today agnes.new cora.today della.new orla.today maud.new'.split()}
ABOUT = {'1': '''  - a woman of 25 who has come from the city: long blonde hair going pink at the ends, black glasses, a tank top and jeans
  - a woman of 26 who carries the mail: quick, chatty, on her feet all day
  - a woman of 39, the carpenter: cheerful, blunt, fit. Her shirt is open at the collar on purpose, as a work shirt is'''}
ABOUT['2'] = ABOUT['1'].split('\n')[0]
ABOUT['3'] = ABOUT['1']
ABOUT['4'] = ABOUT['1'] + '''
  - a woman of 38 who keeps the clothes shop: warm, a little vain, dressed to be looked at, a cloth flower on her wrist
  - a woman of 52 who has run the inn for thirty years: a good-looking woman who knows it, a lantern in her hand'''
ABOUT['5'] = '''  - a woman of 45 who cuts stone: strong, brown from the sun, at ease; stone dust on her jacket
  - a woman of 50 who plays the hymns in church: gentle and careful
  - a woman of 51, the schoolteacher: exact, dry, straight-backed; her slate
  - a woman of 58 who keeps the orchard: a warm face that has been in all weathers
  - a woman of 62, the midwife: calm, she has seen everything; her bag
  - a woman of 74, small and stooped, sharp and kind'''
# the train's five and the four who come home; '.train' is the washed stand-in the train shows until then. The order is drawn by lot, the key is written to argv[4]
KEY['6'] = [w + '.new' for w in 'hester jean rand thrale winifred hettie marian silence mercy'.split()] + [w + '.train' for w in 'hester rand thrale'.split()]
ABOUT['6'] = '''  - a woman of 58 who has had the buffet on a night train for thirty years: round, soft, quick with a cup
  - a woman of 24, the cook's girl: sturdy, she laughs easily; her spoon
  - a woman of 66, a widow, tall and graceful, taking her husband home in an urn
  - a woman of 29 who sends the telegrams: slight, exact, round wire glasses
  - a woman of 50 who does the floors of the train; at rest she is at her work, on her knees, and stroke_<letter> is her brush
  - a woman of 63, small, brown, bent forward, who knows apple trees; a man's boots
  - a woman of 44 who milks: tall, calm, big hands
  - a woman of 27 of a hundred years ago: thin, very upright, a woman in gray
  - a woman of 19 of a hundred years ago: sturdy, dry, at her baking
trot_strip, trot_EW.gif, trot_SN.gif: a boy of 12 who has to keep up with somebody quicker. Is he hurrying, and is he still a boy of 12?'''
GROUND = {'E': 3, 'W': 3, 'S': 2, 'N': 2}                # px of ground a frame, as the game steps the player's own walk
ONE = '''PEOPLE OF A TOWN. World sprites for a farming game with a horror story, one art pixel per game unit, every pixel typed by hand, seen at 1x
on a 640 x 360 screen (shown enlarged on the player's display). Each frame is 48 x 64 px. The light is top left in every facing. The
player herself is on scale_1x and scale_4x, at the left end of every row: the town has to look at home beside her.

%(n)d drawings, lettered A to %(last)s, by different hands or at different times. Two of them may be the same person.
%(halves)s

BLOCKING, before anything else, for each letter and each facing: is she good to look at? Is anything deformed: the face, the eyes, the
mouth, the jaw, the neck, the shoulders, an arm, a hand, a leg? Say it plainly and name the px. Nobody here may look ugly by accident.

  1. cold_1x, then cold_4x (rows S facing us, E, N from behind, W). One line for each letter: who is this, how old, what is her work, what
     mood is she in? Name anything that can't be meant. At 1x a misread is BLOCKING.
  2. piece_<letter>_1x and _4x: standing, then the walk's eight steps, S E N W. heads_8x and night_1x, _4x: the same letters.
     Score each letter out of 10: standing, and the walk.
  3. walk_<letter>_EW.gif, _SN.gif: the ground goes by as the game moves it. Does she walk, or slide, or hop? Do the arms, the hair and
     what she carries go with the step?
  4. Pair the letters you think are one person, and say which of the two you would put in the game and what it still lacks.
  5. Hair, face, line: what does the back of each head read as? Is the line firm on the grass by day and by night?

When all of that is written down, open two/brief_two.txt. Give each letter ONE first fix and mark anything BLOCKING. Don't soften anything.
Not judged: the grass and the shadows under the feet.
'''
TWO = '''PART TWO, the same letters. Read this when part one is written down. The people are meant to be:
%(about)s

  6. Which letters are they, and does each look her age, in every facing?
  7. idle_<letter>_4x: rest, the breath twice, the blink. funeral_1x, _4x: in mourning, by day and at night; what they carry stays at home for it.
     Are they still themselves? Does any part sink into the next?
  8. outlines_1x, _4x: has each a shape of her own, or is one another with new hair?
'''


def frames(im):
    a = np.array(im.convert('RGBA'))
    return lambda kind, f, k: a[('NWSE'.index(f) + 4 * (kind == 'idle')) * 64:][:64, k * 48:k * 48 + 48]


def loop(path, pic, faces, px, ms):
    """a gif of two facings, the ground going by as the game moves it"""
    fr, way = [], {'S': (0, 1), 'E': (1, 0), 'N': (0, -1), 'W': (-1, 0)}
    for k in range(192 // px):
        row = []
        for f in faces:
            g = K.farm_ground(56, 76, way[f][0] * px * k % 192, way[f][1] * px * k % 192)
            K.foot_shadow(g, 28, 64, 9)
            K.over(g, pic(f, k), 4, 4)
            row.append(g)
        im = Image.fromarray(np.hstack(row).astype(np.uint8))
        fr.append(im.resize((im.width * 3, im.height * 3), Image.NEAREST))
    fr[0].save(path, save_all=True, append_images=fr[1:], duration=ms, loop=0)


def main(out, which, commit, keyfile=None):
    if which == '6':
        random.SystemRandom().shuffle(KEY[which])
        json.dump(dict(zip('ABCDEFGHIJKL', KEY[which])), open(keyfile, 'w'), indent=1)
    key, letters = KEY[which], [chr(65 + i) for i in range(len(KEY[which]))]
    os.makedirs(os.path.join(out, 'two'), exist_ok=True)
    j = lambda n: os.path.join(out, n)

    def load(k, look):
        who, new = k.split('.')
        if new == 'new':
            return frames(V.sheet(who, look))
        if new == 'train':
            return frames(Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../spr/v3/train/%s.png' % who)))
        path = 'hollow-acre/2d/spr/v3/people/%s%s.png' % (who, '_black' * (look == 'black'))
        root = os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 5)
        return frames(Image.open(io.BytesIO(subprocess.check_output(['git', '-C', root, 'show', commit + ':' + path]))))
    day, black = [load(k, 'day') for k in key], [load(k, 'black') for k in key]

    def put(rows, labs, cols, name, scales=(1, 4), tw=24):
        for s in scales:
            grid(rows, labs, cols, s, tw).save(j('%s_%dx.png' % (name, s)))
    cold = [[d('idle', f, 0) for d in day] for f in F]
    put(cold, list(F), letters, 'cold')
    put([[J.night(a) for a in r] for r in cold], list(F), letters, 'night')
    put([[a[6:46] for a in r] for r in cold], list(F), letters, 'heads', (8,))
    J.save(np.vstack([J.strip([C.render(C.compose(SM.idle_rest('f', f)), C.PAL['f'])] + [d('idle', f, 0) for d in day], 44) for f in F]), out, 'scale', 4)
    for a, d in zip(letters, day):
        put([[d('walk', f, k) for k in range(9)] for f in F], list(F), ['stand'] + [str(k) for k in range(1, 9)], 'piece_' + a)
        put([[d('idle', f, k) for k in range(4)] for f in F], list(F), ['rest', 'breath', 'breath', 'blink'], 'two/idle_' + a, (4,))
        for faces in ('SN', 'EW'):
            loop(j('walk_%s_%s.gif' % (a, faces)), lambda f, k: d('walk', f, k % 8 + 1), faces, GROUND[faces[0]], 80)
    put([[J.solid(a) for a in r] for r in cold], list(F), letters, 'two/outlines')
    if which != '6':
        rows = [[d('idle', f, 0) for d in black] for f in F]
        put(rows + [[J.night(a) for a in r] for r in rows], list(F) * 2, letters, 'two/funeral')
    else:                                                    # nobody aboard goes to a funeral; one scrubs; and the boy's trot
        a = letters[key.index('winifred.new')]
        put([[C.render(V.frame('winifred', ('scrub', f), k), V.palette('winifred')) for k in (0, 1)] for f in 'EW'], ['E', 'W'], ['1', '2'], 'two/stroke_' + a)
        put([[PW.rgba('pip', f, k, 'run') for k in range(8)] for f in F], list(F), [str(k) for k in range(1, 9)], 'two/trot_strip')
        for faces in ('SN', 'EW'):
            loop(j('two/trot_%s.gif' % faces), lambda f, k: PW.rgba('pip', f, k % 8, 'run'), faces, {'E': 4, 'S': 3}[faces[0]], 50)
    for name, text in (('brief.txt', ONE), ('two/brief_two.txt', TWO)):
        with open(j(name), 'w') as fh:
            fh.write(text % {'halves': 'Take them in two halves, the first letters and then the rest, so that each gets the same care.\n' if len(key) > 6 else '', 'n': len(key), 'last': letters[-1], 'about': ABOUT[which]})
    print(' '.join(sorted(os.listdir(out))), '| two:', ' '.join(sorted(os.listdir(j('two')))))


if __name__ == '__main__':
    main(*sys.argv[1:5])
