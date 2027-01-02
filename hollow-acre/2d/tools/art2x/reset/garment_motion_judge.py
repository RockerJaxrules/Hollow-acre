"""garment_motion_judge.py: the planted faults and the critic folder of garment_motion.py (run through it: `faults`, `judge`).

The critic folder (tools/art2x/judge/<name>, never committed), per garment <id> in LOOK's outfit:
  <id>_strips_1x/4x.png        rows S W N E, the stand and the walk's 8 frames; today's same clothes walking under each row
  <id>_grey_4x, <id>_night_4x  the same new rows in grey and at night
  <id>_game.gif, <id>_study.gif  the four facings side by side at the game's walking speed (50 ms a frame) and slowed (110 ms)
and the outfits together (outfits_*), the idle and the blink (idle_*), her walk in her own costume (own_*), and contact_4x.png,
every garment on one page for a reader who sees no motion.
"""
import os
import numpy as np
from PIL import Image
import core as C
import clothes as CL
import garment_motion as M
import garment_motion_f as MF

ORDER = 'SWNE'                                   # the critic's row order, as her walk's rounds
BG = (96, 120, 84, 255)                          # a grass mid tone
LOOK = {'tee': ('tee', 'trousers', 'boots'), 'shirt': ('shirt', 'trousers', 'boots'), 'sweater': ('sweater', 'trousers', 'boots'),
        'hoodie': ('hoodie', 'trousers', 'boots'), 'shorts': ('shorts', 'blouse', 'boots'), 'skirt': ('skirt', 'blouse', 'boots')}
OUTFITS = [('tee', 'shorts', 'boots'), ('sweater', 'skirt', 'boots'), ('hoodie', 'shorts', 'boots'), ('shirt', 'skirt', 'boots')]
TODAY_WALK = {'N': 0, 'W': 1, 'S': 2, 'E': 3}
TODAY_SHEET = {'boots': 'pl_shoes_ridingboots', 'trousers': 'pl_bottom_trousers', 'shorts': 'pl_bottom_shorts',
               'skirt': 'pl_bottom_skirt', 'blouse': 'pl_top_blouse', 'tee': 'pl_top_tee', 'shirt': 'pl_top_shirt',
               'sweater': 'pl_top_sweater', 'hoodie': 'pl_top_hoodie'}
DEPTH = ['boots', 'trousers', 'shorts', 'skirt', 'blouse', 'tee', 'shirt', 'sweater', 'hoodie']


CLIP = 'walk'                                    # `judge <folder> run` for the run


def cols(f):
    return ['idle_' + f] + ['%s_%s_%d' % (CLIP, f, k) for k in range(1, 9)]


def new_row(look, f):
    return [M.look_rgba(n, look) for n in cols(f)]


def today_row(look, f, row=None):
    """today's same clothes on the shipped sheets (read only): the walk or the run row, column 0 the stand"""
    out = []
    stand = TODAY_WALK[f] if row is None else row
    names = ['pl_base'] + [TODAY_SHEET[n] for n in DEPTH if n in look] + ['pl_hair_bob']
    ims = [Image.open(os.path.join(CL.TODAY, n + '.png')).convert('RGBA') for n in names]
    for k in range(9):
        r = stand + (4 if CLIP == 'run' and k and row is None else 0)
        a = ims[0].crop((k * 48, r * 64, k * 48 + 48, r * 64 + 64))
        for im in ims[1:]:
            a.alpha_composite(im.crop((k * 48, r * 64, k * 48 + 48, r * 64 + 64)))
        out.append(np.array(a))
    return out


def strip(rows, path, ncol=9):
    """rows of frames -> <path>_1x.png and <path>_4x.png"""
    fs = [a for r in rows for a in r]
    for s in (1, 4):
        C.sheet(fs, ncol, bg=BG, scale=s).save('%s_%dx.png' % (path, s))


def gif(rows, path, ms, scale=4):
    """rows of 8 frames, side by side, one loop"""
    out = []
    for k in range(8):
        im = Image.new('RGBA', (48 * len(rows), 64), BG)
        for i, r in enumerate(rows):
            im.alpha_composite(Image.fromarray(r[k]), (48 * i, 0))
        out.append(im.convert('RGB').resize((im.width * scale, im.height * scale), 0))
    out[0].save(path, save_all=True, append_images=out[1:], duration=ms, loop=0, disposal=1)


def main(folder, clip='walk'):
    global CLIP
    CLIP = clip
    ms = {'walk': 50, 'run': 50}[clip]
    os.makedirs(folder, exist_ok=True)
    P = lambda n: os.path.join(folder, n)
    new = {}
    for iid, look in LOOK.items():
        new[iid] = {f: new_row(look, f) for f in ORDER}
        strip([r for f in ORDER for r in (new[iid][f], today_row(look, f))], P(iid + '_strips'))
        fs = [a for f in ORDER for a in new[iid][f]]
        C.sheet([C.grey(a) for a in fs], 9, bg=BG, scale=4).save(P(iid + '_grey_4x.png'))
        C.sheet([C.night(a) for a in fs], 9, bg=(30, 38, 52, 255), scale=4).save(P(iid + '_night_4x.png'))
        rows = [new[iid][f][1:] for f in ORDER]
        gif(rows, P(iid + '_game.gif'), ms)
        gif(rows, P(iid + '_study.gif'), 110)
    out = [new_row(l, f) for l in OUTFITS for f in ORDER]
    strip(out, P('outfits_strips'))
    for i, l in enumerate(OUTFITS):
        gif([r[1:] for r in out[4 * i:4 * i + 4]], P('outfits_%s_%s_game.gif' % l[:2]), ms)
    # the stand and the blink
    strip([[M.look_rgba(n % f, LOOK[i]) for f in 'SWE' for n in ('idle_%s', 'idle_%s_3')] for i in LOOK], P('idle_strips'), 6)
    own = [[M.own_rgba(n) for n in cols(f)] for f in ORDER]
    strip(own, P('own_%s_strips' % clip))
    gif([r[1:] for r in own], P('own_%s_game.gif' % clip), ms)
    # a page a garment: contact, down, passing and up in every facing
    C.sheet([new[i][f][k] for i in LOOK for f in ORDER for k in (0, 1, 3, 5)], 16, bg=BG, scale=4).save(P('contact_4x.png'))
    print('written', folder, len(os.listdir(folder)), 'files')


# ---- the planted faults: one per check, each must be found
def faults():
    bad = n_all = 0

    def expect(what, word, fn):
        nonlocal bad, n_all
        n_all += 1
        M._C.clear()
        got = [r for r in fn() if word in r]
        print('%-9s %s: %s' % ('caught' if got else 'MISSED', what, got[0][:150] if got else '-'))
        bad += not got
        M._C.clear()

    n, look = 'walk_S_3', ('tee', 'skirt', 'boots')

    def hole(iid, name, y0, y1, x0, x1, look=look):
        """a hole cut in one garment's layer, on one frame"""
        def run():
            lay = M.item_layer(iid, name).copy()
            lay[y0:y1, x0:x1] = '.'
            M._C[('item', iid, name)] = lay
            return M.check_modesty(name, look)
        return run
    expect('a 2x2 hole in the tee over her camisole', 'underclothes', hole('tee', n, 43, 45, 23, 25))

    def pinhole():
        nm = 'walk_E_4'
        lay = M.item_layer('shirt', nm).copy()
        y, x = np.argwhere((lay != '.') & np.isin(M.base_layer(nm), list(M.UNDER)) & (M.item_layer('shorts', nm) == '.'))[-1]
        lay[y, x] = '.'
        M._C[('item', 'shirt', nm)] = lay
        return M.check_modesty(nm, ('shirt', 'shorts', 'boots'))
    expect('one missing pixel in the shirt', 'underclothes', pinhole)
    def shoulder():
        """the sweater cut away where her bob lies on it: unseen under the bob, a hole under a crop"""
        lay = M.item_layer('sweater', n).copy()
        lay[M.split(n)[0]['hair'] != '.'] = '.'
        M._C[('item', 'sweater', n)] = lay
        lk = ('sweater', 'skirt', 'boots')
        assert not M.check_modesty(n, lk) + M.check_lint(n, lk) + M.check_occlusion(n, lk)
        return ['no hair: ' + r for r in M.check_modesty(n, lk, hair=False) + M.check_lint(n, lk, False) + M.check_occlusion(n, lk, False)]
    expect('the sweater cut away under her bob', 'no hair', shoulder)
    expect('a hole in the sweater at her waist', 'MODESTY', hole('sweater', 'walk_N_6', 45, 47, 22, 25, ('sweater', 'skirt', 'boots')))
    expect('a hole in the skirt over her thigh', 'thigh', hole('skirt', n, 50, 52, 20, 23))
    expect('the shorts gone on one frame', 'MODESTY', hole('shorts', 'walk_W_5', 0, 64, 0, 48, ('hoodie', 'shorts', 'boots')))

    def lint():
        lay = M.item_layer('skirt', n).copy()
        y, x = [(y, x) for y, x in zip(*np.nonzero(lay == 'o')) if y > 50 and lay[y - 1, x] not in 'o.'
                and M.base_layer(n)[y, x] == '.' and M.whole(n)['shoes'][y, x] == '.'][0]     # (nothing of hers behind it)
        lay[y, x] = '.'
        M._C[('item', 'skirt', n)] = lay
        return M.check_lint(n, look)
    expect('an outline pixel missing under the skirt\'s hem', 'lint', lint)

    def gap():
        nm = 'walk_W_3'
        lay = M.item_layer('sweater', nm).copy()
        lay[44, 25] = '.'
        M._C[('item', 'sweater', nm)] = lay
        b = M.base_layer(nm).copy()
        b[44, 25] = '.'
        M._C[('base', nm)] = b
        return M.check_lint(nm, ('sweater', 'trousers', 'boots'))
    expect('a pixel of background inside the sweater', 'gaps', gap)

    def occ():
        nm = 'walk_S_2'
        _, who, own = M.paint(nm, ['skirt'])
        y, x = [(y, x) for y, x in zip(*np.nonzero(who == 'base')) if own[y, x].startswith('front')][0]
        lay = M.item_layer('skirt', nm).copy()
        lay[y, x] = 'M'
        M._C[('item', 'skirt', nm)] = lay
        return M.check_occlusion(nm, ('skirt',))
    expect('a skirt pixel over her hand', 'occlusion', occ)

    def zero():
        b = M.base_layer('walk_E_2').copy()
        y, x = np.argwhere((b == '3') & (M.look_chars('walk_E_2', M.COSTUME)[1] == 'base'))[0]
        b[y, x] = '2'
        M._C[('base', 'walk_E_2')] = b
        return M.check_zero('walk_E_2')
    expect('one skin tone off her passed frame', 'zero', zero)

    def swapped(dic, key, val, fn):
        old = dic[key]
        dic[key] = val
        try:
            return fn()
        finally:
            dic[key] = old

    def feet():
        x, y, r = MF.LEGS['S'][0]
        return swapped(MF.LEGS['S'], 0, (x, y + 1, r), lambda: M.check_feet('walk_S_1'))
    expect('her bare legs a row too low on one frame', 'feet', feet)

    def flick():
        x, y, r = MF.SKIRT['legs']['E']['pass']
        d = MF.SKIRT['legs_of']
        MF.SKIRT['legs']['E']['x'] = (x, y, r.replace('....oNMHMMMMNMMMHHGo...', '....oNMHMMMGNMMMHHGo...'))
        try:
            return swapped(d, 'E', 'near near x pass far far pass pass'.split(), M.check_flicker)
        finally:
            del MF.SKIRT['legs']['E']['x']
    expect('a fold a tone darker on one frame only', 'flicker', flick)

    def letters():
        x, y, r = MF.BODY['tee']['N']['L'][0]
        return swapped(MF.BODY['tee']['N'], 'L', [(x, y, r.replace('TTTT', 'TTT3', 1))], lambda: M.check_letters('walk_N_4'))
    expect('a skin letter in the tee', 'letters', letters)

    def rest():
        k = [r for r in M.CF.ITEM_FRONT['tee']['S']]
        return swapped(M.CF.ITEM_FRONT['tee'], 'S', [(k[0][0] + 1,) + k[0][1:]] + k[1:], M.check_rest)
    expect('a sleeve a px off its lock at rest', 'rest', rest)
    print('%d of %d planted faults missed' % (bad, n_all) if bad else 'all %d planted faults caught' % n_all)
    return 1 if bad else 0
