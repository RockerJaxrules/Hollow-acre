"""people_t_judge.py: the critic's folder for a group of the town's men (people_t.py review <folder> [who,who]). Part One is blind: each
man's new drawing and the figure the game draws today, in an order that changes from sheet to sheet (the key is ORDER, not in the folder).

people_t.py looks <folder> <who,who> <letters>: the folder that asks only whether they are good to look at. Every piece is one figure without a
name, standing and in four steps, S E N W; the letters say which is which: a capital is the figure today, a small one the new drawing, in the
order of the pieces (h for the first man named, i for the second...); the key is what you typed, not in the folder."""
import os
import numpy as np
from PIL import Image
import core as C
import people_m as P
import people_t as M


def figure(who, f, k=0, clip='idle', black=False):
    """a frame of a man of mine, or of Everett, who is drawn on the women's rig"""
    if who == 'pip':
        import people_w as W
        return W.rgba(who, f, k, clip, 'black' if black else 'day')
    return M.rgba(who, f, k, clip, black)

WHAT = {
    'hale': 'PASTOR HALE, past seventy: warm, dry, a little deaf when it suits him (hale)',
    'hollis': 'HOLLIS, fifty-five, who keeps the garage: broad, wry, good with his hands (hollis)',
    'silas': 'SILAS, about fifty, the gravedigger: lean, quiet, watchful, kinder than he looks (silas)',
    'gideon': 'GIDEON, the blacksmith, about fifty: huge, slow and silent; he never looks up from his work (gideon)',
    'abel': 'ABEL, the miller, about fifty: heavy, careful, dusty with flour (abel)',
    'otto': 'OTTO, the old fisherman, past seventy: short and round, tells tall stories about fish (otto)',
    'dunn': 'DUNN, the sheriff, about fifty-five: tired, polite, he will write it up eventually (dunn)',
    'ezra': 'EZRA, the stockman at the feed store, about sixty-five: gaunt, bow-legged, gentle, talks to his animals more than to people (ezra)',
    'wes': 'WES, seventeen, the sheriff\'s son, apprentice at the garage: all legs, slouching, bored, good at his work (wes)',
    'tobias': 'TOBIAS, nine, somebody\'s little brother: loud, scruffy, never still (tobias)',
    'bram': 'BRAM, a boy of twelve, a farmer\'s son: climbs trees, draws what he sees from them, forgets his shoes (bram)',
    'corwin': 'CORWIN, who keeps the filling station by the lake, about fifty: thin, polite, a few decades behind the times, never sleeps (corwin)',
    'finn': 'FINN, nine, a grandmother\'s boy from the river: cheerful, always down at the water (finn)',
    'lyle': 'DR ASHBY, about sixty, the doctor for two villages: upright, tidy, on his rounds (lyle)',
    'quinn': 'BROTHER QUINN, fifty-four, a lay preacher at a village chapel: quiet, wary, given to prayer (quinn)',
    'hob': 'HOB, who cooks at the inn, about fifty-five: gruff and gentle, feeds everybody (hob)',
    'pip': 'EVERETT, a boy of twelve, small for his age: clever, careful, forever drawing maps and asking questions (pip)',
    'moss': 'MOSS, a trapper in the woods, about forty: wary, quiet, goes a long way on foot (moss)',
}
BY_DAY = {'gideon': 'Gideon a hammer', 'abel': 'Abel a sack of flour', 'otto': 'Otto a creel with a fish in it',
          'ezra': 'Ezra a white hen', 'wes': 'Wes a rag in his back pocket', 'bram': 'Bram a drawing pad',
          'corwin': 'Corwin a petrol can', 'finn': 'Finn a flat stone', 'lyle': 'Dr Ashby his bag', 'quinn': 'Brother Quinn a cross on a cord', 'hob': 'Hob a copper pot and a cloth', 'moss': 'Moss a basket with a roll of furs'}
BRIEF = '''THE TOWN'S MEN, GROUP %(n)s, ROUND 1: %(names)s. World sprites for a farming game with a horror story, one art pixel per game unit,
every pixel typed by hand, seen at 1x on a 640 x 360 screen (shown enlarged on the player's display). Each frame is 48 x 64 px with the soles
on one row; the light is top left in every facing. Columns run S (facing us), E, N (from behind), W, unless a sheet says otherwise.

PART ONE is mixed. Each man is drawn twice by different hands or at different times. The order changes from sheet to sheet and nothing
tells you which is which. Name a drawing by its sheet and its row (or column), counted from 1.

  1. cold_1x, before anything else (then cold_4x). %(cold)d figures side by side, columns 1 to %(cold)d; rows S, E, N, W. For each, in one line: who is he,
     how old, what is his work, what mood is he in? Name anything that can't be meant (an animal, an object, the wrong sex or age, another trade,
     odd clothes, an open mouth, a sore): column, facing, and which px cause it. At 1x a misread is BLOCKING.
  2. Then each man. They should be:
%(what)s
     Does each name his trade at 1x?
       <who>_1x, _4x      <who>_night_1x, _4x (on grass by moonlight)      <who>_head_8x
     Score every row of <who>_4x out of 10 as a world sprite at this density, one score overall. Which row would you put in the game, and
     what does that row still lack?
  3. Body, line, hair, face: does he stand like someone? Is the line firm on the grass by day and by night? What does the back of the head
     read as? Is the face only his? Is the mouth closed and calm at 1x? Does he stand on his own legs, or on the same two posts as the next man?

PART TWO shows only the drawings now proposed. Finish Part One first. %(day)s.

  4. outlines_1x, _4x: these, then %(earlier)s men drawn earlier and the woman who is the other player character: has each his own shape?
     scale_on_grass_1x, _3x and _night: beside the ones already in the game: one hand, one scale?
  5. <who>_idle_4x: rest, breath, blink (S, E, W). Does the breath read? Is the blink a blink?
  6. walk_<who>_1x, _4x: standing, then the eight steps; rows S, E, N, W. Can you see both feet in every step? Does he walk, or slide, or hop? Do
     the arms, and what he carries, go with the step? Is it his own walk, at his age? Score each walk out of 10.
  7. funeral_1x, _4x: the same drawings in mourning, men across, facings down. What they carry stays at home for it. Does anyone's shape or
     face sink into the black?

Give each man one FIRST FIX, name the best and the weakest facing of each, and mark anything BLOCKING. Don't soften anything.
'''
ORDER = {'gideon': {'': 'tn', '_night': 'nt', '_head': 'tn'}, 'abel': {'': 'nt', '_night': 'nt', '_head': 'tn'},
         'otto': {'': 'nt', '_night': 'tn', '_head': 'nt'}, 'dunn': {'': 'tn', '_night': 'tn', '_head': 'nt'},
         'ezra': {'': 'nt', '_night': 'tn', '_head': 'tn'}, 'wes': {'': 'tn', '_night': 'tn', '_head': 'nt'},
         'tobias': {'': 'tn', '_night': 'nt', '_head': 'nt'}, 'bram': {'': 'nt', '_night': 'nt', '_head': 'tn'},
         'corwin': {'': 'tn', '_night': 'nt', '_head': 'nt'}, 'finn': {'': 'nt', '_night': 'nt', '_head': 'tn'},
         'lyle': {'': 'nt', '_night': 'tn', '_head': 'tn'}, 'quinn': {'': 'tn', '_night': 'tn', '_head': 'nt'},
         'hob': {'': 'nt', '_night': 'tn', '_head': 'nt'}, 'moss': {'': 'tn', '_night': 'nt', '_head': 'tn'}}
COLD = [('otto', 't'), ('dunn', 'n'), ('gideon', 'n'), ('abel', 't'), ('dunn', 't'), ('otto', 'n'), ('abel', 'n'), ('gideon', 't'),
        ('bram', 'n'), ('wes', 't'), ('ezra', 't'), ('tobias', 'n'), ('wes', 'n'), ('bram', 't'), ('tobias', 't'), ('ezra', 'n'),
        ('finn', 't'), ('quinn', 'n'), ('corwin', 't'), ('lyle', 'n'), ('quinn', 't'), ('corwin', 'n'), ('lyle', 't'), ('finn', 'n'),
        ('moss', 'n'), ('hob', 't'), ('moss', 't'), ('hob', 'n')]


def today(who, f):
    im = Image.open(os.path.join(P.LPC, who + '.png')).convert('RGBA')
    y = P.TODAY_ROW[f] * C.FH
    return np.array(im.crop((0, y, C.FW, y + C.FH)))


def drawing(k, who, f):
    return M.rgba(who, f) if k == 'n' else today(who, f)


def review(out, who):
    os.makedirs(out, exist_ok=True)
    p = lambda n: os.path.join(out, n)
    F = 'SENW'
    P.save(P.grid([[drawing(k, w, f) for w, k in COLD if w in who] for f in F]), p('cold'))
    for w in who:
        rows = lambda sheet: [[drawing(k, w, f) for f in F] for k in ORDER[w][sheet]]
        P.save(P.grid(rows('')), p(w))
        dark = [P.on_grass(r, night=True) for r in rows('_night')]
        im = Image.new('RGBA', (dark[0].width, sum(d.height for d in dark)))
        for i, d in enumerate(dark):
            im.paste(d, (0, i * d.height))
        P.save(im, p(w + '_night'))
        P.save(P.grid(rows('_head'), (0, 2, 48, 46)), p(w + '_head'), (8,))
        P.save(P.grid([[M.rgba(w, f, k) for k in (0, 1, 3)] for f in 'SEW']), p(w + '_idle'), (4,))
        P.save(P.grid([[M.rgba(w, f, k, 'walk') for k in range(9)] for f in F]), p('walk_' + w))
    first = [w for w in M.WHO[:M.WHO.index(who[0])]]         # the groups before this one
    old = P.PEOPLE + ['her']
    dark = lambda a: np.where((a[..., 3:] > 0), np.array(C.hexrgb(P.DARK) + (255,), np.uint8), 0).astype(np.uint8)
    P.save(P.grid([[dark(M.rgba(w, f)) for w in list(who) + first] + [P.draw(w, f, 'outline') for w in old] for f in F]), p('outlines'))
    line = [M.rgba(w, 'S') for w in list(who) + first] + [P.draw(w, 'S') for w in ('hale', 'hollis', 'silas', 'her')]
    P.save(P.on_grass(line), p('scale_on_grass'), (1, 3))
    P.save(P.on_grass(line, night=True), p('scale_on_grass_night'), (1, 3))
    P.save(P.grid([[M.rgba(w, f, 0, 'idle', True) for w in who] for f in F]), p('funeral'))
    with open(p('brief.txt'), 'w') as fh:
        fh.write(BRIEF % {'n': M.WHO.index(who[0]) // 4 + 1, 'earlier': {0: 'four', 4: 'eight', 8: 'twelve', 12: 'sixteen'}[len(first)], 'names': ', '.join(w.upper() for w in who), 'cold': 2 * len(who), 'what': '\n'.join('       ' + WHAT[w] for w in who),
                          'day': 'By day they have with them: ' + ', '.join(BY_DAY[w] for w in who if w in BY_DAY)})


LOOKS = '''MEN OF A VILLAGE. World sprites for a farming game with a horror story, seen at 1x on a 640 x 360 screen (shown enlarged on the player's
display). Every piece_<letter> is one figure by himself: the first column he stands, the next four he walks; rows S (facing us), E, N (from
behind), W. Different hands, different times, nothing tells you which. The people who play will meet these men every day.

PART ONE, the pieces alone. For every piece, piece_<letter>_1x first, then _4x:
  1. Is he GOOD TO LOOK AT? Yes or no, and out of 10. Would you like to talk to him? (Old, worn, stout or stern is fine: ugly is not.)
  2. Is ANYTHING DEFORMED? The skull, the jaw, the eyes, the nose, the neck, the shoulders, an elbow or a wrist missing, a hand like a paddle, a
     leg out of its place, in any facing or step. Name the facing, the column and the px. Anything deformed or ugly is BLOCKING.
  3. In a few words: who is he, how old, what is he like?
Then put all the pieces in one order, best first.

PART TWO shows only the drawings proposed now; finish Part One first. They are %(names)s.
  4. <who>_head_8x (S, E, N, W): the face from close by: is it only his? Is it his age? One FIRST FIX each.
  5. walk_<who>_4x: standing, then the eight steps, rows S, E, N, W: arms with a shoulder, an elbow and a wrist in every step? Does he walk?
  6. together_1x, _3x, _night_1x, _night_3x: on grass beside the player: one hand, one scale? Does each part from the ground by moonlight?
  7. funeral_1x, _4x: the same men in mourning, men across, facings down: does a face or a shape sink into the black?

Mark every BLOCKING point as such, best and weakest facing of each man. Don't soften anything.
'''


def piece(who, new):
    """one figure: standing and four steps, S E N W"""
    if new:
        return [[figure(who, f, k, 'walk') for k in (0, 1, 3, 5, 7)] for f in 'SENW']
    im = Image.open(os.path.join(P.LPC, who + '.png')).convert('RGBA')
    at = lambda r, k: np.array(im.crop((k * C.FW, r * C.FH, (k + 1) * C.FW, (r + 1) * C.FH)))
    return [[at('NWSE'.index(f), k) for k in (0, 1, 3, 5, 7)] for f in 'SENW']


def looks(out, who, key):
    os.makedirs(out, exist_ok=True)
    p = lambda n: os.path.join(out, n)
    green = (96, 122, 84, 255)
    for i, c in enumerate(key):
        P.save(P.grid(piece(who['hijklmnopqrstuv'.index(c.lower())], c.islower()), (0, 4, 48, 64), 2, green), p('piece_' + 'abcdefghijklmnopqrstuvwxyz'[i]))
    for w in who:
        P.save(P.grid([[figure(w, f) for f in 'SENW']], (0, 2, 48, 46), 2, green), p(w + '_head'), (8,))
        P.save(P.grid([[figure(w, f, k, 'walk') for k in range(9)] for f in 'SENW'], (0, 4, 48, 64), 2, green), p('walk_' + w), (4,))
    line = [figure(w, 'S') for w in who] + [P.draw('her', 'S')]
    P.save(P.on_grass(line), p('together'), (1, 3))
    P.save(P.on_grass(line, night=True), p('together_night'), (1, 3))
    P.save(P.grid([[figure(w, f, 0, 'idle', True) for w in who] for f in 'SENW'], (0, 4, 48, 64), 2, green), p('funeral'))
    with open(p('brief.txt'), 'w') as fh:
        fh.write(LOOKS % {'names': '; '.join(WHAT[w][:WHAT[w].rindex(' (')] for w in who)})
