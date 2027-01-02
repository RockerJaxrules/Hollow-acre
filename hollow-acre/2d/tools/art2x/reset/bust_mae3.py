"""CAITLYN's bust, ROUND 3 (id mae): drawn first (bust_sketch.py, pose A, the coordinator's pick), then turned into
pixels (bust_mae3_base.py: the sketch's shapes as letters, hard-edged), then THE HAND PASS, which is this file:
  - one line round the silhouette;
  - typed corrections of single pixels and rows (POKES: 'y x0 letters', written over the grid);
  - her FACE typed again on the sketch's own places: glasses of 2 px at the top bar and 1 px at the sides and below,
    never cutting an iris; each eye a clean almond with its iris, pupil and two lights, a heavy upper lash that
    thickens and lifts at the outer corner, a soft crease, hardly any lower line; soft brows darker than her hair; her
    nose a light, the shadow under it and one nostril; a small full mouth with a hint of a smile;
  - skin in five steps with a warm shade.
Her head is tilted eight degrees, so her eye line, her glasses and her mouth climb one pixel in seven to the right.
"""
import bust_f as BF
import bust_mae as M2
from bust_mae3_base import BASE

# the colours: round 2's (agreed for the busts), a melt for the pink, and the skin in five steps with a warm shade
PAL = dict(M2.palette(), **{
    '5': '#fff1dc', '4': '#fde0bc', '3': '#f6c9a6', 'b': '#e9ae8e', '2': '#d58d70', '1': '#a85a4a', 'q': '#f2b3a2',
    'm': '#f0c088', 'h': '#ee9f96',                     # the melt: blonde, peach, rose, then the pink
    'l': '#241014', 'c': '#b77a62', 'a': '#6a3a2c',     # her lash, a crease, a thin warm dark
    'n': '#8a5c34',                                     # her brows, darker than her hair
    'e': '#9ad2b8', 'Q': '#1b1924', 'T': '#4a4860', 'G': '#7d5836', 'H': '#5a7fb0',
})


def palette():
    return PAL


def grid(text):
    rows = text.strip('\n').split('\n')
    assert len(rows) == 200 and all(len(r) == 128 for r in rows), (len(rows), sorted(set(len(r) for r in rows)))
    return [list(r) for r in rows]


def poke(g, text):
    """typed corrections: one a line, 'y x0 letters' (written from x0 on; '.' empties a pixel; '-' leaves one as it
    is); margin notes after '|'"""
    for ln in text.strip('\n').split('\n'):
        ln = ln.split('|')[0].strip()
        if not ln:
            continue
        y, x0, s = ln.split()
        y, x0 = int(y), int(x0)
        for i, ch in enumerate(s):
            if ch != '-':
                assert 0 <= x0 + i < 128 and 0 <= y < 200, ln
                g[y][x0 + i] = ch


def clear(g, box, letters, to='3'):
    x0, y0, x1, y1 = box
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if g[y][x] in letters:
                g[y][x] = to


HAIRS, SKINS, TOPS = set('ABCDEFmhrstuv'), set('12345bq'), set('QRSTU')


def material(ch):
    return 'hair' if ch in HAIRS else 'top' if ch in TOPS else 'none' if ch == '.' else 'skin'


def outline(g, line='o'):
    """THE LINE, one pixel wide, drawn here and not in the underdrawing. A pixel takes it when a 4-neighbour is empty
    (the cell's edges are cuts), when it is hair beside skin or cloth (her hair lies over both), or cloth beside skin.
    Then every DOUBLED CORNER goes: a line pixel whose two line neighbours stand at a right angle to each other, and
    that is not needed to keep the line closed, takes its own colour back: the line runs through corners, stair by
    stair"""
    over = {('hair', 'skin'), ('hair', 'top'), ('top', 'skin')}
    is_line = [[False] * 128 for _ in range(200)]
    for y in range(200):
        for x in range(128):
            m = material(g[y][x])
            if m == 'none':
                continue
            for u, v in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if 0 <= u < 128 and 0 <= v < 200 and (g[v][u] == '.' or (m, material(g[v][u])) in over):
                    is_line[y][x] = True
                    break
    L = lambda x, y: 0 <= x < 128 and 0 <= y < 200 and is_line[y][x]
    outside = lambda x, y, m: not (0 <= x < 128 and 0 <= y < 200) or g[y][x] == '.' or (m, material(g[y][x])) in over
    drop = []
    for y in range(200):
        for x in range(128):
            if not is_line[y][x]:
                continue
            m = material(g[y][x])
            for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                # the two neighbours on one side are line, and the corner this pixel fills is not against the outside
                if L(x + dx, y) and L(x, y + dy) and not outside(x - dx, y, m) and not outside(x, y - dy, m) \
                        and not outside(x - dx, y - dy, m):
                    drop.append((x, y))
                    break
    out = [r[:] for r in g]
    for y in range(200):
        for x in range(128):
            if is_line[y][x]:
                out[y][x] = line
    for x, y in drop:
        out[y][x] = g[y][x]
    return out


# ======================================================================================================================
# HER FACE, typed over the sketch's places. First the sketch's own features are cleared from her face, then:
# ======================================================================================================================
GLASSES = """
63 43 kkkkkk             | the near frame's top bar, 2 px, climbing a pixel in seven
62 44 kkkkkkkkkkk
61 48 kkkkkkkkkkkkk
60 54 kkkkkkkkkkkkk
59 60 kkkkkkk
60 67 k                  | its inner side, 1 px
61 67 k
62 67 k
63 67 k
64 67 k
65 67 k
66 68 k
67 68 k
68 68 k
69 68 k
70 68 k
71 68 k
72 68 k
73 69 k
74 69 k
75 69 k
76 69 k
77 69 k
78 69 k
79 69 k
80 68 k                  | its lower bar, 1 px
81 62 kkkkkk
82 56 kkkkkkk
83 50 kkkkkkk
84 46 kkkkk
64 42 k                  | its outer side
65 42 k
66 42 k
67 42 k
68 43 k
69 43 k
70 43 k
71 43 k
72 43 k
73 43 k
74 43 k
75 44 k
76 44 k
77 44 k
78 44 k
79 44 k
80 44 k
81 44 k
82 45 k
83 45 k
64 69 kkkkk              | the bridge
65 68 k
59 74 kkkkk              | the far frame's top bar, 2 px
58 74 kkkkkkkkkkkk
57 78 kkkkkkkkkkkkkkk
56 85 kkkkkkkk
57 93 k                  | its outer side
58 93 k
59 93 k
60 94 k
61 94 k
62 94 k
63 94 k
64 94 k
65 94 k
66 94 k
67 95 k
68 95 k
69 95 k
70 95 k
71 95 k
72 95 k
73 95 k
74 96 k
75 96 k
76 96 k
77 95 k                  | its lower bar
78 88 kkkkkkk
79 81 kkkkkkkk
80 77 kkkkk
60 73 k                  | its inner side
61 73 k
62 73 k
63 74 k
64 74 k
65 74 k
66 74 k
67 74 k
68 74 k
69 74 k
70 75 k
71 75 k
72 75 k
73 75 k
74 75 k
75 75 k
76 75 k
77 76 k
78 76 k
79 76 k
"""
BROWS = """
55 50 nnnnnnnn           | the near brow: a soft arch just above the frame
56 47 nnnnnnnnnnnnnnn
57 45 nnn
57 61 nnnn
58 44 nn
58 64 nn
52 81 nnnnnnnn           | the far brow
53 78 nnnnnnnnnnnnnn
54 76 nnn
54 90 nnn
55 75 nn
"""
EYES = {'neutral': """
64 52 bbbbbb             | THE NEAR EYE. A soft crease over the lid
65 50 bb------bbb
66 48 bb
66 61 bb
66 52 lllllll            | the upper lash: heavy, thickening to the outer corner, lifting past it
67 50 lllllllllll
68 48 lllll
68 59 llll
69 47 llll
69 61 lll
70 46 lll
70 63 ll
71 45 lll
71 64 ll
72 46 l
72 65 q
68 45 l
69 46 l
68 53 iiiiii             | the iris under the lid, its pupil, the big light upper left
69 51 wiggkkkkji
70 49 wwijggkkkkjjiW
71 48 WWWijjjkkkkjjiWW
72 47 WWWWijjjkkkkeeiWWW
73 48 WWWijjeeeeegeiWWW
74 49 aWWieeeeeeeiWW
75 50 WWWiieeeeiiW
76 51 WWWiiiiiWW
77 52 bbbbbbbbb          | hardly any lower line: a soft turn, and a line of light under it
78 53 4444444
60 82 bbbbbbb            | THE FAR EYE
61 80 bb-------bb
62 83 llllll
63 81 lllllllll
64 80 lll
64 89 ll
65 79 ll
65 90 ll
66 78 ll
66 91 l
67 78 l
68 77 a
64 92 l
64 83 iiiiii
65 81 iggkkkjiw
66 80 ijggkkkkjiW
67 79 wijjjkkkkjiW
68 78 Wijjjjkkkkeiq
69 78 Wijjjeeeegei
70 78 WWieeeeeeeiW
71 78 WWWiieeeeiW
72 79 WWWiiiiiW
73 80 bbbbbbb
74 81 444444
70 77 q
"""}
NOSE = """
77 75 44                 | her nose: a light,
78 75 44
81 74 2222aa             | the shadow under it and one nostril
82 75 bbbb
"""
MOUTH = {'neutral': """
83 77 fff                | her mouth: small and full, the line dipping in the middle: a hint of a smile
84 73 fff3ffffff
85 71 fffffffffffffy
86 70 yfffffffffyyy
87 71 yyyyyyyyyxxx
88 72 xxxzzzzxxxx
89 73 xxzzzzxxx
90 74 xxxxxx
91 74 bbbbbbb            | the shade under her lower lip
"""}
CHIN = """
92 65 222333333333333333   | her jaw over her neck: a warm shade, not the black line; the neck in shade under it
93 65 bbb222233333333
94 65 bbbbbbb22222222
95 65 bbbbbb222222222
96 65 bbbbbbbbbbbbbbb
"""
FACE_BOX = (41, 50, 97, 93)
FEATURES = set('klcaWwijenfxyz24')


def build(look='neutral'):
    g = grid(BASE)
    clear(g, (41, 51, 97, 92), FEATURES)
    for t in (BROWS, EYES.get(look, EYES['neutral']), NOSE, MOUTH.get(look, MOUTH['neutral']), CHIN, GLASSES):
        poke(g, t)
    return outline(g)


def parts(look='neutral'):
    rows = [''.join(r) for r in build(look)]
    return [dict(name='bust', form='bust', edge=False, grid=(0, 0, '\n'.join(rows)))]
