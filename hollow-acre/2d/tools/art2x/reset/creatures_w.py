#!/usr/bin/env python3
"""creatures_w.py: the small wild animals and the cat, every pixel typed by hand, one letter a pixel ('.' nothing). creatures_clips.py puts them into the
game with the others: it takes ANIMALS from here. A drawing is art(animal, name, x, y, rows): its top left at x, y of the animal's cell. The light comes
from the top left: q is the edge where it falls, o the edge in the shade."""
ANIMALS, PARTS = {}, {}


def art(who, name, x, y, rows):
    out = []
    for j, r in enumerate(rows.strip('\n').split('\n')):
        i, segs = 0, []
        while i < len(r):
            if r[i] in '. ':
                i += 1
                continue
            k = i
            while k < len(r) and r[k] not in '. ':
                k += 1
            segs.append('%d-%d:%s' % (x + i, x + k - 1, r[i:k]))
            i = k
        if segs:
            out.append('%d %s' % (y + j, ' '.join(segs)))
    PARTS.setdefault(who, {})[name] = '\n'.join(out)


# ================================================================================================ the rabbit
# a cottontail, 18 px long. It sits, nibbles, freezes, and gets about in bounds: the hind feet land in front of the forefeet
RABBIT_PAL = {'L': '#c4a985', 'A': '#a2866a', 'B': '#7f6655', 'C': '#5d4a46', 'q': '#77604f', 'o': '#2d2229', 'u': '#46373f', 'W': '#f5efe4', 'w': '#d2c6bb', 'n': '#ad8a7f', 'e': '#17111a', 'i': '#f7f2e6'}
art('rabbit', 'sit', 5, 10, """
..qqqq..q
.qLLLLqqLL
qLLLAALLLAA
qLAAAAAALAABB
qLAAAAAAALABBwo
WLAAABBAAALABWwo
WWAABLLBAAABBWwo
wWABLLAABAABBBwo
owBBLAAABBAoBBoo
.oCBLAAABBwoABBo
..oooooooooooooo
""")
art('rabbit', 'head', 13, 3, """
.qq.oo....
qLAooBo...
qLnooBo...
qLnooBo...
qLnooBo...
qLAoBBo...
qLLAAAoo..
qLLAAAAAo.
qLAAeiAAAo
LLAAeeAAwu
AAAAAAwwwo
.ABBwwwoo.
""")
art('rabbit', 'headflick', 13, 3, """
.....oo...
.qq..oBo..
qLAo.oBo..
.qLnooBo..
.qLnnoBo..
..qLABBo..
qLLAAAoo..
qLLAAAAAo.
qLAAeiAAAo
LLAAeeAAwu
AAAAAAwwwo
.ABBwwwoo.
""")
art('rabbit', 'low', 5, 12, """
..qqqqq
.qLLLLLqqq
qLLLAAALLLLL
qLAAAAAAALLAA
qLAAAAAAAALAA
WLAAABBAAABAA
WWAABLLBAABBBB
wWABLLAABABBBBo
owBBLAAABBAoBBoo
""")
art('rabbit', 'headlow', 13, 9, """
...oo......
.qqoBo.....
qLAoBo.....
.qLnoBo....
.qLnABoo...
LLLLAAAAo..
.LLAAeiAAo.
..LAAeeAAAo
...AAAAAwwu
...BBAAwwwo
....BBBwwo.
.....oooo..
""")
art('rabbit', 'lowfeet', 5, 21, """
.oCBLAAABBwoABBo
..oooooooooooooo
""")
art('rabbit', 'headface', 12, 2, """
.qq...oo..
qLAo.oABo.
qLno.onBo.
qLno.onBo.
.qLo.oBo..
.qLLqAAo..
qLLLAAABo.
qLeAAAeBo.
qLeAAAeBo.
.qAWnWBo..
.qwWWwwo..
..qooooo..
""")
art('rabbit', 'front', 8, 3, """
....qq...oo...
...qLAo.oABo..
...qLno.onBo..
...qLno.onBo..
....qLo.oBo...
....qLLqAAo...
...qLLLAAABo..
...qLeAAAeBo..
...qLeAAAeBo..
...oqAWnWBoo..
..qLAwWWwwABo.
.qLAwWWWWwABBo
.qLAAWWWWwAABo
.qLABAwwwABABo
.qABAAwwBAABBo
.oBwWWooWWwBBo
..oooooooooooo
""")
art('rabbit', 'back', 8, 3, """
....qq...oo...
...qLAo.oABo..
...qAAo.oABo..
...qAAo.oABo..
....qAoqoBo...
....qLLAABo...
...qLLAAABBo..
..qLLLAAAABBo.
..qLLAAAAAABo.
.qLLAAAAAAABBo
.qLAAAAAAAABBo
.qLAAAwWwAABBo
.qLABwWWWwBABo
.qABBWWWWWBBBo
.oBABwWWWwBABo
..oBBoowooBBo.
...ooo...ooo..
""")
art('rabbit', 'push', 2, 5, """
..............oo.....
............qqoBo....
...........qLnoBo....
...........qLnABoo...
........qqqqLLAAAAo..
......qqLLLLLAAeiAAo.
....qqLLLLAAAAAeeAAAo
...qLLLAAAAAAAAAAAwwu
.WWLLAAAAAAAABBAwwwo.
.WWLAAAAAAABBBWwooo..
.owLAAABBAAABWWo.....
..qLABLLABBBoBBABo...
..qABLAABoooo.oBoABo.
.qABoAABo......ooooo.
qABooABo.............
oBBooBBo.............
.oo..ooo.............
""")
art('rabbit', 'air', 1, 6, """
.............qqoo.......
............qLnnBo......
.............qLnnBo.....
.....qqqqqqqqqLLABAoo...
..WWqLLLLLLLLLLAAAeiAo..
.WWqLLLAAAAAAAAAAAeeAAo.
.owLAAAAAAAAAAAABAAAAwwu
..qABLLABAAAABBBBAAwwwo.
.qABLAABBwwWWWwwBBAooo..
qABooooooouuuuuooqAAoo..
oBBo............oqAABBo.
.oo..............oooooo.
""")
art('rabbit', 'landed', 3, 5, """
...............oo....
....qqqqq....qqoBo...
.WWqLLLLLqq.qLnoBo...
WWqLLAAALLLqqLnABo...
owqLAAAAAALLLLLAAAo..
.qLLAAAAAAAALAAAeiAo.
.qLABAAAAAAAAAAAeeAAo
.qABLLABAAAABBAAAAwwu
..oBLAABBBBBBBBAAwwo.
..qABAABowwwwABBooo..
.qABBBBo.ooooqABo....
..ooooo......qABo....
.............qABo....
............qABBo....
............oABBBo...
.............ooooo...
""")
art('rabbit', 'gather', 5, 5, """
...........oo.....
.........qqoBo....
....qqqqqLnoBo....
...qLLLLLLnABo....
..qLLAAALLLAAAo...
.qLLAAAAAALAAAAo..
WWLAAAAAAALAAeiAo.
WWLAAAAABBAAAeeAAo
owLAAABBLLBAAAAAwu
.oLAABLLAABBAAwwwo
..oBBLAAAABABBooo.
...oBAAAAABBABo...
....oBBAAABoABo...
.....oBBAABBoo....
......oBBAwwwo....
.......ooooooo....
""")
_sit = [('sit', 0, 0), ('head', 0, 0)]
_low = [('low', 0, 0), ('lowfeet', 0, 0)]
RABBIT = {
    'stand': {'E': [(_sit, 1700), ([('sit', 0, 0), ('headflick', 0, 0)], 160), (_sit, 900), ([('sit', 0, 0), ('head', 0, 1)], 700)]},
    'look': {'E': [([('sit', 0, 0), ('headface', 0, 1)], 1600)]},
    'graze': {'E': [(_low + [('headlow', 0, 0)], 260), (_low + [('headlow', 0, 1)], 150), (_low + [('headlow', 0, 0)], 130), (_low + [('headlow', 1, 1)], 170)]},
    'low': {'E': [(_low + [('headlow', 0, -1)], 1500)]},
    'front': {'S': [([('front', 0, 0)], 1500)], 'N': [([('back', 0, 0)], 1500)]},
    'walk': {'E': [([('gather', 1, 1)], 80), (_low + [('headlow', 0, -1)], 80), ([('push', 2, 0)], 80), ([('air', 2, -2)], 80), ([('landed', 0, 1)], 80)]},
    'run': {'E': [([('push', 0, 0)], 66), ([('air', 0, -2)], 66), ([('landed', 0, 1)], 66), ([('gather', 1, 1)], 66)]},
}
ANIMALS['rabbit'] = dict(cell=(30, 24, 14, 21), clips=RABBIT, pal=RABBIT_PAL, edge='oquWw', glint='einwWuqC', lone=.04, track={('walk', 'E'): (4,) * 5, ('run', 'E'): (12,) * 4})


# ================================================================================================ the robin
# 13 px long. It stands and listens, runs a few steps, bends for a worm; put up, it beats its wings and goes over the trees
ROBIN_PAL = {'u': '#8d8078', 'L': '#9a8d80', 'A': '#776b68', 'B': '#574e53', 'H': '#443b43', 'h': '#6a5f66', 'r': '#cd7a42', 'R': '#a2583a', 'W': '#eee6d8', 'w': '#c3b6ac', 'y': '#e2b04e', 'Y': '#b07f38', 'k': '#7a5636', 'K': '#523a2e', 'q': '#5d5259', 'o': '#251d27', 'e': '#120e14'}
art('robin', 'body', 5, 8, """
......qHHHo
.....qLHHHo
...qqLLArrro
..qLLLABrrrro
.qLAABABrrrRo
oBBAABBBrrRo
oooBBBowWRo
...ooouwwo
""")
art('robin', 'tail', 2, 12, """
...oB
.ooBB
oBBBo
ooo..
""")
art('robin', 'head', 11, 7, """
qqqo.
hHHHo
HHWeHo
HHHeHyy
HHHHHY
""")
art('robin', 'headup', 11, 7, """
.qqqo
hHHWeo
hHHHeyy
.HHHHY
HHHHo
""")
art('robin', 'neck', 5, 7, """
......qhHHo
......qHHHo
""")
art('robin', 'near', 0, 14, """
.K
.K
.K
.K
kkk
""")
art('robin', 'far', 0, 14, """
.K
.K
.K
.K
KKK
""")
art('robin', 'lifted', 0, 14, """
.K
.K
.K
KK
""")
art('robin', 'bend', 4, 8, """
oo..........
oBoo.qqq....
.oBBqLLLqq..
..oBBLLLLLqqqo
...oBBAAAAhHHHo
....owBBArHHWeHo
.....owwrrRHHeHy
......owwRRoHHYy
.......oooo.oo.Y
""")
art('robin', 'reach', 4, 7, """
.oo.........
.oBo........
..oBoqqq....
..oBBLLLqq..
...oBBLLLLq.
....oBAALLLqq
....owBAAAhHHo
.....owwBrHHHHo
......owrrRHWeHo
.......oooRHHeHo
..........oooHYo
..............y
""")
art('robin', 'front', 7, 6, """
...qqqo..
..qhHHHo.
..hWHHWHo
..hehyHeo
..oHHYHHo
..qrrrrRo
.qBrrrrRBo
.qBrrrrRBo
.oArrrRRBo
..ooWWwoo
...oowoo
....K.K
...kk.kk
""")
art('robin', 'wingup', 3, 0, """
....oo...oo...
....oBo..oBo..
.....oABo.oBBo
.....oLABooABo
......oLABoABo
......qLLABoBo
.......qLLABBo
........qLLABo
.........qLABo
""")
art('robin', 'flybody', 3, 8, """
..........qqqo
....qqqqqqhHHHo
.oqqLLLLLAHHWeHo
oBBBAAAAAABHHeHyy
oBBooBBBBrrrRHYY
.oo..owwWrrrRoo
......oooooooo
""")
art('robin', 'winglevel', 2, 9, """
...ooooooqqqq
.oBBBBAAALLLq
oBBoBoBBAAALLo
.o.o.ooooBBoo
""")
art('robin', 'wingdown', 6, 11, """
.qLLLLo
.qLLABo
qLLABo
qLABBo
oLABo
oBABo
oBBo
.oo
""")


def robin(head='head', x=8, far=11, near_up=False, far_up=False, dy=0):
    """x, far: where the near and the far foot stand"""
    return [('lifted' if far_up else 'far', far, 0), ('lifted' if near_up else 'near', x, 0), ('tail', 0, dy), ('body', 0, dy), (head, 0, dy)]


ROBIN = {
    'stand': {'E': [(robin(), 1100), (robin('headup'), 700), (robin(), 500), (robin('headup', dy=1), 260)]},
    'graze': {'E': [([('far', 10, 0), ('near', 8, 0), ('bend', 0, 0)], 90), ([('far', 10, 0), ('near', 8, 0), ('reach', 0, 0)], 150), ([('far', 10, 0), ('near', 8, 0), ('bend', 0, 0)], 90), (robin(), 420)]},
    'walk': {'E': [(robin(x=11, far=7), 70), (robin(x=9, far=9, far_up=True, dy=-1), 70), (robin(x=7, far=11), 70), (robin(x=10, far=9, near_up=True, dy=-1), 70)]},
    'front': {'S': [([('front', 0, 0)], 1000)]},
    'run': {'E': [([('flybody', 0, 0), ('wingup', 0, 1)], 60), ([('flybody', 0, 0), ('winglevel', 0, 0)], 45), ([('flybody', 0, -1), ('wingdown', 0, 0)], 60), ([('flybody', 0, -1), ('winglevel', 0, -1)], 45)]},
}
ANIMALS['robin'] = dict(cell=(24, 22, 12, 18), clips=ROBIN, pal=ROBIN_PAL, edge='oqukKyYw', glint='eWwyYkKqH', lone=.05, track={('walk', 'E'): (2,) * 4, ('run', 'E'): (9,) * 4})


# ================================================================================================ the ducks
# mallards, 21 px of them above the water: the drake and the duck, each a drawing of its own. They paddle, tip up to feed, and sleep with the bill in the feathers.
# z, Z: the water where they part it
DRAKE_PAL = {'h': '#5b9a72', 'H': '#33694f', 'G': '#204439', 'c': '#80563f', 'C': '#5a3b34', 'W': '#f2ece0', 'w': '#cbc3bf', 'L': '#d6d0c8', 'A': '#b3aca9', 'B': '#8b858b', 'K': '#332d3a', 'k': '#4d4553', 's': '#4f73a6', 'S': '#38507c',
             'y': '#e0b34a', 'Y': '#a97d33', 'q': '#5b5561', 'o': '#241d28', 'e': '#110d13', 'z': '#a7c3cf', 'Z': '#7196aa'}
MALLARD_PAL = {'L': '#c8a273', 'A': '#a47d56', 'B': '#7c5b43', 'C': '#57403a', 'W': '#efe4d2', 'w': '#cdb79c', 's': '#4f73a6', 'S': '#38507c', 'y': '#c98c4a', 'Y': '#8a5b36', 'q': '#6f523f', 'o': '#2b2026', 'e': '#110d13', 'z': '#a7c3cf', 'Z': '#7196aa', 'k': '#6b4a3a'}
for _w in ('drake', 'mallard'):
    art(_w, 'rip0', 1, 18, """
zz..Z................zzz
..ZZZzzz..ZZZZ..zzzzZ...
""")
    art(_w, 'rip1', 1, 18, """
.ZZ.................Zzz.
.zzz..ZZZzzzz.ZZZZzz..Z.
""")
    art(_w, 'ripS', 5, 18, """
zz..............zz
..ZZzzzZZZZzzzZZ..
""")
    art(_w, 'ripS1', 5, 18, """
.ZZ............ZZ.
.zz.ZZZzzzzZZZ.zz.
""")
art('drake', 'body', 4, 10, """
.WW...........occCo.
.oKWo.........occcCo
oKkKoqqqqqqqqcccccCo
.oKKqLLLLLLLLLLcccCCo
..oKLLAAAAAAAAAAccCCo
..oKAABBsssWBBAABcCCo
...oBBSSSSSWBBBBBCCo
....ooBBBBBBBBBBCCo.
""")
art('drake', 'head', 17, 5, """
.qqqo.
qhhHHo
qhHHeHo..
hHHHHyyyo
oHHHHYYYo
.oWWWo...
""")
art('drake', 'neck', 17, 8, """
qhHHo
oHHGo
oWWWo
""")
art('drake', 'asleep', 11, 9, """
...qqqo..
..qhhHHo.
.qhHHHHGo
qLoHooHGo
qLLyHHGo.
LLLLoooA.
""")
art('drake', 'chest', 17, 10, """
..oo..
occcCo
cccccCo
""")
art('drake', 'front', 9, 5, """
...qqqo...
..qhhHHo..
..qhHHHGo.
..eHyyHeo.
..oHyyYGo.
...oYYoo..
...oWWwo..
..qccccCo.
.qccccccCo
qLcccccCCBo
qLAccccCCBo
oABBcCCCBBo
.oBBBBBBBo.
""")
art('drake', 'tipped', 8, 6, """
....WWo...
...oKKWo..
..oKkKKo..
..oKKKko..
.qLLKKKo..
.qLLLABo.o
qLLLAABooyo
qLLAAABByYo
qLAAABBBoo.
qLAABBBCo..
.occBBCCo..
.occcCCo...
""")
art('mallard', 'body', 4, 10, """
.oL...........oLABo.
qLAo..........qALABo
.oABoqqqqqqqqALLABAo
..oALLCLLACLLALBALABo
..oLACLLACLLACLLALABo
..oACLAsssWACLLABABBo
...oBASSSSWBACBABBBo
....ooBBCBBBCBBBBCo.
""")
art('mallard', 'head', 17, 5, """
.qqqo.
qBBBBo
qLBBeBo..
qLLLLyyyo
oALLLYYYo
.oALAo...
""")
art('mallard', 'neck', 17, 8, """
qLLAo
oALAo
qLAAo
""")
art('mallard', 'asleep', 11, 9, """
...qqqo..
..qBBBBo.
.qLLBBLBo
qLoLooLAo
qLLyALAo.
LCLLoooA.
""")
art('mallard', 'chest', 17, 10, """
..oo..
oALABo
ALALABo
""")
art('mallard', 'front', 9, 5, """
...qqqo...
..qBBBBo..
..qLBBLBo.
..eLyyLeo.
..oLyyYAo.
...oYYoo..
...oLAAo..
..qLALABo.
.qLALABABo
qLAALABACBo
qLACLABABBo
oABABBCBBBo
.oBBCBBBBo.
""")
art('mallard', 'tipped', 8, 6, """
....wwo...
...oLALo..
..oLACAo..
..oALLBo..
.qLLACBo..
.qLCLABo.o
qLLLACBooyo
qLCAABBByYo
qLLACABBoo.
qAACABBCo..
.oLABACCo..
.oALBCCo...
""")


def duck(who):
    r = lambda i: ('rip%d' % i, 0, 0)
    swim = lambda i, dx=0: [('body', 0, 0), ('head', dx, 0), r(i)]
    up = [('body', 0, 0), ('head', 0, -2), ('neck', 0, 0)]
    zz = [('body', 0, 0), ('chest', 0, 0), ('asleep', 0, 0)]
    return {
        'stand': {'E': [(swim(0), 700), (swim(1), 700)]},
        'look': {'E': [(up + [r(0)], 700), (up + [r(1)], 700)]},
        'walk': {'E': [(swim(0), 150), (swim(0, 1), 150), (swim(1, 1), 150), (swim(1), 150)]},
        'graze': {'E': [([('tipped', 0, 0), ('ripS', 0, 0)], 420), ([('tipped', 0, 1), ('ripS1', 0, 0)], 420)]},
        'sleep': {'E': [(zz + [r(0)], 1300), ([('body', 0, 0), ('chest', 0, 0), ('asleep', 0, 1), r(1)], 1300)]},
        'front': {'S': [([('front', 0, 0), ('ripS', 0, 0)], 700), ([('front', 0, 0), ('ripS1', 0, 0)], 700)]},
    }


DRAKE, MALLARD = duck('drake'), duck('mallard')
for _w, _c, _p in (('drake', DRAKE, DRAKE_PAL), ('mallard', MALLARD, MALLARD_PAL)):
    ANIMALS[_w] = dict(cell=(30, 22, 14, 18), clips=_c, pal=_p, edge='oquzZWwyYLA', glint='ewWyYzZskKqoCAB', lone=.05, track={('walk', 'E'): (2,) * 4})

# ================================================================================================ the squirrel
# a red one, 17 px with its tail. It runs in bounds, sits up over a nut, and goes up a trunk with its back to us
SQUIRREL_PAL = {'L': '#d9935a', 'A': '#b46c40', 'B': '#8a4d33', 'C': '#613830', 'W': '#f2e4cf', 'w': '#d2b79f', 'q': '#8f5539', 'o': '#2e1d22', 'u': '#4d3130', 'e': '#140e13', 'i': '#f7f0e2', 'k': '#6d4c2c', 'K': '#cda75e'}
art('squirrel', 'tail', 3, 9, """
.qqqo.....
qLLABo....
qLABBo....
qLABoo....
qLABo.....
.qLABo....
..qLABo...
.qLLABo...
qLLABBo...
qLLABo....
.oABBo....
..oBBoo...
...ooo....
""")
art('squirrel', 'tailflick', 3, 8, """
.qqqqo....
qLLLABo...
qLABBBo...
qLABoo....
qLABo.....
qLABo.....
.qLABo....
.qLLABo...
qLLABBo...
qLLABo....
.oABBo....
..oBBoo...
...ooo....
""")
art('squirrel', 'sitbody', 9, 7, """
...oo.....
..qLooo...
.qLLBoBo..
qLLAAAAAo.
qLLAAeAAAo
qLAAAAAAwu
qLAAAWWwo.
.qLAAWoo..
qLLAAWWo..
LLABLWWWo.
LAALAWWWo.
LALLABWwo.
oALAABwoo.
.oBAAAABBo
.ooooooooo
""")
art('squirrel', 'pawsup', 14, 12, """
..kko
LAKKo
.oKKo
..oo.
""")
art('squirrel', 'pawsdown', 13, 14, """
..kk.
LAKKo
LAKKo
.oooo
""")
art('squirrel', 'front', 7, 9, """
......qqqo
.o..oqLLABo
qBoqBoLAABo
qLLAABoABBo
qeAAeBoABo.
qLWwABoBo..
.qWWBoBBo..
qLWWABBBo..
qLWWWABo...
qAWWWABo...
qLWWwBABo..
oAAooABBo..
.ooo.oooo..
""")
art('squirrel', 'gather', 4, 11, """
.....qqqo........
....qLLABo...o...
...qLAABBo.oqBo..
...qLABooqqLLAoo.
..oLABBqLLLLAAeAo
...oABBLLAAAAAAAu
....oBLAAABAAAWo.
.....oLABBBAAWo..
......oBABoABo...
......oAABBoABo..
.......oooo.ooo..
""")
art('squirrel', 'push', 3, 10, """
...............o...
.qqqqo.......oqBo..
qLLAABoo..qqqLLAoo.
oBAAAABBqqLLLLAAeAo
.oBBBABBLLLLAAAAAAu
..oooBBLLAAAAAAAWo.
.....oLLABBAWWWoo..
....oLABBooooABAo..
...oABBo.....oooo..
..oBBoo............
..ooo..............
""")
art('squirrel', 'air', 1, 10, """
.qqqqqo..........o...
qLLLAABoo.....ooqBo..
oBAAAAABBqqqqqqLLAoo.
.oBBBBABBLLLLLLLLAeAo
..oooBBBAAAAAAAAAAAAu
.....oBBABBBWWWBBWwo.
....oABoooooooooBABo.
...oBBo.........ooBBo
...ooo............oo.
""")
art('squirrel', 'landed', 2, 9, """
.qqqo..............
qLLABoo............
oBAAABBoqqqq.....o.
.oBBBABBLLLLqq.oqBo
..oooBBLLAAAALLLLAoo
....oBLAAABAAAAAAeAo
...oABBBooBAAAAAAAAu
..oBBoo..ooWWWABWwo.
...oo......oooABoo..
.............oABo...
.............oBBAo..
..............oooo..
""")
art('squirrel', 'climb0', 7, 2, """
...o..o...
..oLooBo..
..qLLABo..
oo.qABo.oo
oLAqLABABo
.ooLLAABo.
..qLLAABo.
oooqLABooo
oLAqLABABo
.ooqLAAoo.
..qLLAo...
.qLLABo...
qLLLABo...
qLLAABBo..
qLLAABBoo.
.qLLAABBAo
.qLLLAABBo
..qLLAABo.
...qLABo..
....oo....
""")
art('squirrel', 'climb1', 7, 2, """
oo.o..o.oo
oLoLooBoBo
.oqLLABoo.
...qABo...
..qLLABo..
..qLLAABo.
oooqLAABoo
oLAqLABABo
.ooqLABoo.
...qLAAo..
...qLLAo..
...qLLABo.
...qLLLABo
..qLLAABBo
.oqLLAABBo
oLLLAABBo.
oLLAABBo..
.oLAABo...
..oLBo....
...oo.....
""")
_nut = lambda t, b, p: [(t, 0, 0), ('sitbody', 0, b), (p, 0, b)]
SQUIRREL = {
    'stand': {'E': [(_nut('tail', 0, 'pawsdown'), 900), (_nut('tailflick', 0, 'pawsdown'), 130), (_nut('tail', 0, 'pawsdown'), 130), (_nut('tailflick', 0, 'pawsdown'), 160)]},
    'graze': {'E': [(_nut('tail', 0, 'pawsup'), 170), (_nut('tail', 0, 'pawsdown'), 130)]},
    'front': {'S': [([('front', 0, 0)], 900)]},
    'walk': {'E': [([('gather', 0, 0)], 60), ([('push', 0, 1)], 60), ([('air', 0, 0)], 60), ([('landed', 0, 0)], 60)]},
    'climb': {'N': [([('climb0', 0, 0)], 80), ([('climb1', 0, 0)], 80)]},
}
ANIMALS['squirrel'] = dict(cell=(24, 24, 12, 21), clips=SQUIRREL, pal=SQUIRREL_PAL, edge='oqu', glint='eWwkKiq', lone=.07, track={('walk', 'E'): (8,) * 4, ('climb', 'N'): (3,) * 2})

# ================================================================================================ the butterflies
# three coats: orange, white, blue. From above, the wings open, half way, shut
BUTTERFLY_PAL = {'a': '#d98a3e', 'b': '#a95b33', 'w': '#f0e2c4', 'o': '#2a1c22', 'k': '#3c2a2c', 'd': '#2a1c22'}
BUTTERFLY_COATS = {'orange': {}, 'white': {'a': '#efe9da', 'b': '#c6bfc2', 'w': '#fdfaf0', 'o': '#6f6872', 'd': '#4e4854'}, 'blue': {'a': '#7fa6cf', 'b': '#5577a6', 'w': '#dbe7ee', 'o': '#2b2c44', 'd': '#2b2c44'}}
art('butterfly', 'up', 1, 1, """
oo.....oo
owao.oawo
oaabdbaao
.obadabo.
.oaadaao.
.obo.obo.
..o...o..
""")
art('butterfly', 'mid', 2, 1, """
.oo.oo.
owaoawo
oabdbao
.oadao.
.obdbo.
..o.o..
""")
art('butterfly', 'down', 3, 1, """
.oo.
owao
oaao
oabo
.odo
..o.
""")
BUTTERFLY = {'fly': {'E': [([('up', 0, 0)], 90), ([('mid', 0, 0)], 50), ([('down', 0, 0)], 90), ([('mid', 0, 0)], 50)]}, 'rest': {'E': [([('up', 0, 0)], 700), ([('down', 0, 0)], 420)]}}
ANIMALS['butterfly'] = dict(cell=(12, 12, 5, 6), clips=BUTTERFLY, pal=BUTTERFLY_PAL, coats=BUTTERFLY_COATS, edge='odk', glint='wkbod', lone=.2, track={})


# ================================================================================================ the fox
# 38 px long, black in the stocking, white at the tail's tip. It trots, a pair of legs across the body at a time, runs off in bounds, and sits down to look at you, its forefeet where they were
FOX_PAL = {'L': '#e0924f', 'A': '#c06a39', 'B': '#954833', 'C': '#66332d', 'W': '#f5ebda', 'w': '#cfbdb1', 'v': '#a3929a', 'K': '#3b2d35', 'k': '#5a4650', 'q': '#94503a', 'o': '#2a1b22', 'u': '#4b2c2e', 'e': '#17101a', 'i': '#f0d488'}
art('fox', 'tail', 1, 15, """
.............qq
..........qqqLL
.......qqqLLLLA
....qqqLLLLAAAA
..qqLLLLLAAAAAB
.qWWLLAAAAAABBB
qWWWWAAAAAABBoo
oWWwwwABBBBoo..
.owwwvBBooo....
..ooooooo......
""")
art('fox', 'body', 11, 13, """
....qqqqqqqqqq........
..qqLLLLLLLLLLqqqqqq..
.qLLLLLAAAAALLLLLLLLL.
qLLLAAAAAAAAAAALLAAAAA
qLLAAAAAAAAAAAAALAAAAWo
qLAAAABAAAAAAAABAAAAWWo
qLAAABBBBBBBBBBBAAABWwo
oAAABBoooouuuoooBAABwo.
.oAABo.........oBAABo..
""")
art('fox', 'head', 26, 6, """
....o....oo....
...oKo..oKo....
...qLKooKBo....
...qLAAABAo....
..qLLLLAAAAo...
.qLLLAAeiAAo...
qLLLAAAeeAAAoo.
LLLLAAAAAAAAAAoe
LLAAAWWWAWWWWWwo
LAAAWWWWWwwwwoo.
AAAWWWWwwoooo...
.AWWWWwoo.......
""")
art('fox', 'face', 25, 5, """
..o.......o..
.oKo.....oKo.
.qLKo...oABo.
.qLLKoooABBo.
.qLLLLAAAABo.
qLLLLLAAAAABo
qLLeiLAAeiABo
qWLeeLAAeeAwo
oWWLLLAAAAwwo
.oWWWLAAwwwo.
..oWWWewwoo..
...oowwwo....
.....ooo.....
""")
art('fox', 'tailrun', 0, 12, """
....qqqqqqq...
.qqqLLLLLLLqqq
qWWLLLLAAAAALL
qWWWLAAAAAAAAA
oWwWwAAAAAAABB
.owwwwABBBBBBo
..oooooooooo..
""")
art('fox', 'headrun', 27, 9, """
..oo.oo.........
.qLKKBKo........
.qLLAAABo.......
qLLLLAAAAAo.....
LLLLAAAeiAAoo...
LLAAAAAeeAAAAAoe
AAAAAWWWAWWWWWwo
.AAWWWWWwwwwwoo.
..AWWwooooooo...
""")
art('fox', 'fore', 26, 20, """
LAAB..
LAABo.
oAABo.
oBABo.
.oKKo.
.okKo.
.okKo.
.oKKo.
.oKKKo
.ooooo
""")
art('fox', 'foreup', 26, 20, """
LAAB..
LAABo.
oAABBo
.oBKKo
..oKKo
.oKKo.
oKKo..
.oo...
""")
art('fox', 'hind', 11, 19, """
.LAAB..
qLAABB.
qLAABBo
qLAABo.
oAABo..
oBABo..
.oKKo..
.okKo..
.oKKo..
.oKKKo.
.ooooo.
""")
art('fox', 'hindup', 11, 19, """
.LAAB..
qLAABB.
.qLABBo
..qLABo
..oABBo
.oKKBo.
oKKoo..
oKo....
.o.....
""")
art('fox', 'fland', 27, 20, """
AABB...
oAABo..
.oBABo.
..oKKo.
..okKo.
...okKo
...oKKo
...oKKKo
...ooooo
""")
art('fox', 'funder', 22, 20, """
...AABB
..oAABo
.oBABo.
.oKKo..
okKo...
oKKo...
oKo....
.o.....
""")
art('fox', 'freach', 27, 18, """
LAABoo....
AAAABBoo..
oBAABBBKoo
.ooBBKkkKKo
...ooooKKKo
......oooo.
""")
art('fox', 'hback', 2, 18, """
.........LLAA
......ooLLAAB
...ooKBAAABBo
oooKkkBBBooo.
oKKkKooooo...
.oooo........
""")
art('fox', 'hunder', 13, 19, """
LLAAB....
LLAAABo..
qLAAABBo.
.oBAAABBo
..ooBAKKo
....okKKo
....okKo.
....oKKKo
....ooooo
""")
art('fox', 'hpush', 5, 19, """
.....qLLAA
....qLLAAB
...qLAABBo
..oBAABo..
..oKKoo...
.okKo.....
.oKKo.....
oKKKo.....
ooooo.....
""")
art('fox', 'sit', 8, 14, """
..........qqLLAAA.
.........qLLLAAAWW
........qLLLAAAAWWo
.......qLLLAAAAAWWo
......qLLLAAAAAAWWo
.....qLLLAAAAAABWwo
....qLLLAAAAAAABWo.
...qLLLAAAAAAABBAo.
...qLLAAAAAAABBAAo.
..qLLAAAAAAABBoAABo
..qLLAAALLAABBoKKo.
..qLLAALLAAABBokKo.
..qLAALLAAAABBokKo.
..oLAALAAAABBBoKKo.
...oBAABAAABBooKKo.
...ooBKKKKKKKooKKKo
....ooooooooooooooo
""")
art('fox', 'half', 9, 14, """
.............qqLLAA..
..........qqLLLAAAAW.
........qqLLLAAAAAWWo
......qqLLLAAAAAAAWWo
....qqLLLAAAAAAAAAWwo
..qqLLLAAAAAAAAAABWo.
.qLLLAAAAAAAABBAABBo.
qLLLAAAAAAABBoooAABo.
qLLAAALLAAABo..oBABo.
qLAAALAAAABBo..oKKo..
qLAALAAAABBo...okKo..
oLAALAAABBo....okKo..
.oBALAABBKo....okKo..
..oKKBBKKKo....oKKo..
..oKKKooKKKo...oKKKo.
..ooooo.oooo...ooooo.
""")
art('fox', 'sittail', 1, 24, """
......qqqqq.
...qqqLLLLLA
.qqWLLLLAAAA
qWWWWLAAAAAB
oWWwwwAABBBB
.owwwBBBBBoo
..ooooooooo.
""")
art('fox', 'front', 15, 14, """
...qLWWWWwABo..
..qLAWWWWwAABo.
..qLAWWWWwAABo.
..qLAAWWwAABBo.
..qLAAWWwAABBo.
..qLAABwwBABBo.
..qLAABooBABo..
..oLABo.oAABo..
..oAABo.oABBo..
...oKKo.oKKo...
...okKo.okKo...
...okKo.okKo...
...oKKo.oKKo...
...oKKo.oKKo...
..oKKKo.oKKKo..
..ooooo.ooooo..
""")
FOXFAR = {'q': 'o', 'L': 'B', 'A': 'B', 'B': 'C', 'K': 'o', 'k': 'K'}


def foxleg(kind, ph, far=False):
    """three beats on the ground, 5 px a beat, three off it"""
    ph %= 6
    dx, dy, op = ({'hind': 3, 'fore': -2}[kind], -1, {'swap': FOXFAR}) if far else (0, 0, {})
    if ph < 3:
        return (kind, dx, dy, dict(op, swing=(21, 26, 5 - 5 * ph)))
    if ph == 3:
        return (kind, dx, dy - 2, dict(op, swing=(21, 26, -6)))
    if ph == 4:
        return (kind + 'up', dx, dy, op)
    return (kind, dx, dy - 2, dict(op, swing=(21, 26, 6)))


def foxtrot(i):
    b = (0, -1, 0)[i % 3]
    return [foxleg('hind', i + 3, True), foxleg('fore', i, True), ('tail', 0, (0, 0, -1)[i % 3]), foxleg('hind', i), foxleg('fore', i + 3), ('body', 0, b), ('head', 0, (0, 0, -1)[i % 3])]


def fox(head='head', dx=0, dy=0, tail=0):
    return [('hind', 3, -1, {'swap': FOXFAR}), ('fore', -3, -1, {'swap': FOXFAR}), ('tail', 0, tail), ('hind', 0, 0), ('fore', 0, 0), ('body', 0, 0), (head, dx, dy)]


FOXRUN = [('fland', 'hback', 1), ('funder', 'hunder', 0), ('freach', 'hpush', 0), ('freach', 'hback', -2)]


def foxrun(i):
    f, h, b = FOXRUN[i]
    k = b if b < 0 else 0
    x, y = (5, 1) if h == 'hback' else (3, -1)       # thrown back, the far leg shows under the near one
    return [(h, x, k + y, {'swap': FOXFAR}), (f, 2, k - 1, {'swap': FOXFAR}), (h, 0, k), (f, 0, k), ('tailrun', 0, b), ('body', 0, b), ('headrun', 0, b)]


FOX = {
    'stand': {'E': [(fox(), 1200), (fox(dy=1), 500), (fox(), 300), (fox(tail=-1), 300)]},
    'look': {'E': [(fox('face'), 1600), (fox('face', dy=1), 500)]},
    'sit': {'E': [([('sittail', 4, 0), ('sit', 4, 0), ('head', -6, -1)], 1500), ([('sittail', 4, 0), ('sit', 4, 0), ('head', -6, 0)], 500)]},
    'half': {'E': [([('sittail', 4, -1), ('half', 3, 0), ('head', -2, 0)], 220)]},
    'sitlook': {'E': [([('sittail', 4, 0), ('sit', 4, 0), ('face', -4, -2)], 1900), ([('sittail', 4, 0), ('sit', 4, 0), ('face', -4, -1)], 500)]},
    'front': {'S': [([('front', 0, 0), ('face', -9, -1)], 1200)]},
    'walk': {'E': [(foxtrot(i), 85) for i in range(6)]},
    'run': {'E': [(foxrun(i), 75) for i in range(4)]},
}
ANIMALS['fox'] = dict(cell=(44, 32, 22, 29), clips=FOX, pal=FOX_PAL, edge='oquWwv', glint='eiwvkKWCB', lone=.03, track={('walk', 'E'): (5,) * 6, ('run', 'E'): (18,) * 4})


# ================================================================================================ the cat
# the shop's grey tabby, white in the muzzle and the paws, curled up on the floor. It sleeps, puts its head up, looks at you, washes a paw
CAT_PAL = {'L': '#b3aaa4', 'A': '#91878a', 'B': '#6f6570', 'D': '#514857', 'W': '#f1e9dc', 'w': '#cabfbb', 'n': '#a9807c', 'q': '#665c66', 'o': '#29212c', 'u': '#3b303c', 'g': '#b7bf62', 'e': '#141018'}
art('cat', 'curl', 7, 11, """
........qqqqqqq...........
.....qqqLLDLLLDLqq........
...qqLLDALLDALLDALLqq.....
..qLLADAALADAALADAALLLq...
.qLLADAAAADAAAADAAAALLLq..
.qLADAAAAADAAAADAAAAALLAo.
qLLADAAAABDAAABDAAAAAALABo
qLADAAAABDDAABDDAAAAAAAABo
qLAADAAABBDABBBDAAAAAAABBo
oLABDDAABBBBBBBBBAAAAABBo.
oAABBDDBBBBBBqqqqqBBBBBBo.
.oABBBDDDBqqqLLDLLLBBWWwo.
..oBBBBBBqLLDLLDLLDLLoWWwo
...ooBBBBoAADAADAADAABowwo
.....ooooooooooooooooooooo
""")
art('cat', 'breath', 7, 10, """
........qqqqqqq...........
.....qqqLLDLLLDLqq........
...qqLLDALLDALLDALLqq.....
..qLLADAALADAALADAALLLq...
.qLLADAAAADAAAADAAAALLLq..
""")
art('cat', 'asleep', 23, 13, """
.oo....oo.
.qLo..oBo.
.qLnoonBo.
qLLDLDAABo
qLLLALAABo
qLuuAAuuBo
qLAAWWAABo
.oAWWnWwo.
..oWWWwo..
...oooo...
""")
art('cat', 'up', 21, 5, """
.oo....oo..
.qLo..oBo..
.qLnoonABo.
.qLDLDAABo.
qLLDLDAABBo
qLgeALgeABo
qLAAAAAABBo
.qAWWnWWBo.
.oBWWWWwBo.
..oooooooBo
..qLAABBBBo
..qLAAAABBo
""")
art('cat', 'shut', 23, 10, """
uu..uu
""")
art('cat', 'paw', 24, 12, """
.oooo.
oWWWwo
oWWWwo
oWWwo.
.oLAo.
..oAo.
""")
_cat = lambda *h: [('curl', 0, 0)] + list(h)
_up, _shut = ('up', 0, 0), ('shut', 0, 0)
CAT = {
    'stand': {'E': [(_cat(('asleep', 0, 0)), 1700), ([('curl', 0, 0), ('breath', 0, 0), ('asleep', 0, 0)], 1500)]},
    'rise': {'E': [(_cat(('asleep', 0, -2)), 160), (_cat(('up', 1, 4), ('shut', 1, 4)), 200), (_cat(('up', 0, 2), ('shut', 0, 2)), 260), (_cat(_up), 300)]},
    'down': {'E': [(_cat(_up, _shut), 300), (_cat(('up', 0, 2), ('shut', 0, 2)), 260), (_cat(('up', 1, 4), ('shut', 1, 4)), 200), (_cat(('asleep', 0, -2)), 160)]},
    'look': {'E': [(_cat(_up), 2100), (_cat(_up, _shut), 170), (_cat(_up), 900), (_cat(_up, _shut), 420)]},
    'wash': {'E': [(_cat(('up', 0, 2), ('shut', 0, 2), ('paw', 0, 1)), 230), (_cat(('up', 0, 3), ('shut', 0, 3), ('paw', 0, 0)), 260), (_cat(('up', 0, 2), ('shut', 0, 2), ('paw', 1, 0)), 200), (_cat(('up', 0, 3), ('shut', 0, 3), ('paw', 1, 1)), 260)]},
}
ANIMALS['cat'] = dict(cell=(40, 28, 20, 25), clips=CAT, pal=CAT_PAL, edge='oqu', glint='egnuwWD', lone=.05, track={})
