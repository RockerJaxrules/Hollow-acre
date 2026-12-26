"""P3, the men's walks: Hale, Hollis and Silas, eight frames in S E N W, and their sheets for the game (?v3=1).

  python3 -I people_m_w.py check            the walks and the sheets: soles, the planted foot, open edges, letters, copies
  python3 -I people_m_w.py install [folder] spr/v3/people/<id>.png and <id>_black.png (rows: walk N W S E, idle N W S E, sit N W S E)
  python3 -I people_m_w.py track <folder>   each step's feet laid on the ground's own ruler (a picture and the numbers)
  python3 -I people_m_w.py strip <folder>   the walks as strips, by day and in mourning

HALE is stiff and slow: the Bible never swings; his coat ends at mid thigh, so both legs show facing us and away. HOLLIS rolls: his
shoulders and head go over the planted foot. SILAS stoops: his head and shoulders lead, his arms hang. He leaves the spade
at home: no sheet of his carries it. Stand-ins until the men pass their critics; the player is not in here.

Side on the ground goes 3 px a frame and a planted foot keeps its place on it. Facing us and away a planted foot goes 1 px a frame
and slides (the price of keeping the foot in the air in view, 4 rows up at most). Its toe is down facing us, its sole to us facing away.
Legs and arms are typed once, facing E. A far leg is the same drawing one step darker (FAR). Facing W a part's outline is
turned round and its light stays on the left (people_m3_g.turn): no face, book or scarf is made that way.
"""
import os
import sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core as C
import people_m as P
import people_m3_g as G
from people_m_g import R

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', '..', 'spr', 'v3', 'people')
WHO = ['hale', 'hollis', 'silas']
FW, FH, SOLE, GROUND = 48, 64, 61, 3
FPS = {'hale': 7, 'hollis': 9, 'silas': 8}                  # frames a second at an even walk
FAR = str.maketrans('NMHZYXqnm432', 'MHGYXWnml321')

# ---- the legs, facing E: the eight steps of one leg ------------------------------------------------------------------
# 1 the heel lands, 2 the weight comes on, 3 under him, 4 behind, 5 the heel up, the toe still down, 6-8 through the air
HALE_LEG = [R(t) for t in ("""
52 24 oMMHo
53 25 oMMHo
54 25 oMMHo
55 26 oMMHo
56 27 oMMHo
57 27 oMMHo
58 27 oMMHoooo
59 26 oZYYYXXXo
60 26 oZYYXXooo
61 26 oooooo
""", """
52 22 oMMHo
53 23 oMMHo
54 23 oMMHo
55 24 oMMHo
56 24 oMMHo
57 24 oMMHo
58 24 oMMHo
59 23 oZYYXXoo
60 23 oZYYYXXXo
61 23 ooooooooo
""", """
52-55 21 oMMHo
56 21 oMMHo
57 21 oMMHo
58 21 oMMHo
59 20 oZYYXXoo
60 20 oZYYYXXXo
61 20 ooooooooo
""", """
52 20 oMMHo
53-54 19 oMMHo
55 18 oMMHo
56 18 oMMHo
57 18 oMMHo
58 18 oMMHo
59 17 oZYYXXoo
60 17 oZYYYXXXo
61 17 ooooooooo
""", """
52 20 oMMHo
53 19 oMMHo
54 18 oMMHo
55 17 oMMHo
56 16 oMMHo
57 15 oMMHo
58 14 oZYYXXo
59 14 oZYYYXXo
60 15 oooZYXXo
61 18 ooooo
""", """
52 19 oMMHo
53-54 18 oMMHo
55 17 oMMHo
56 16 oMMHo
57 15 oMMHo
58 14 oZYYXXo
59 15 oZYYXXo
60 16 oooooo
""", """
52 21 oMMHo
53 20 oMMHo
54 19 oMMHo
55 18 oMMHo
56 17 oMMHo
57 16 oZYYXo
58 16 oZYYXXXo
59 16 oZYYYXXo
60 17 ooooooo
""", """
52 23 oMMHo
53 24 oMMHo
54 25 oMMHo
55 26 oMMHo
56 26 oMMHo
57 26 oMMHoooo
58 25 oZYYYXXXo
59 25 oZYYXXooo
60 25 oooooo
""")]

HOLLIS_LEG = [R(t) for t in ("""
50 20 oNMMMMHHHo
51 21 oNMMMMHHHo
52 22 oNMMMMHHo
53 23 oNMMMMHHo
54 24 oNMMMHHHo
55 25 oNMMMHHo
56 26 oHHHHHGo
57 26 oZYYYYXoooo
58 26 oZYYYYYXXXXo
59 26 oZYYYYYYXXXo
60 27 oYYYYXXXooo
61 28 ooooooo
""", """
50 20 oNMMMMHHHo
51 21 oNMMMMHHHo
52 22 oNMMMMHHHo
53-54 23 oNMMMMHHHo
55 24 oNMMMMHHo
56 24 oHHHHHHGo
57 24 oZYYYYXXo
58 24 oZYYYYXXXoo
59 24 oZYYYYYXXXo
60 24 oZZYYYYXXXo
61 24 ooooooooooo
""", """
50-52 20 oNMMMMHHHo
53-54 21 oNMMMMHHo
55 21 oNMMMHHHo
56 21 oHHHHHHGo
57 21 oZYYYYXXo
58 21 oZYYYYXXXoo
59 21 oZYYYYYXXXo
60 21 oZZYYYYXXXo
61 21 ooooooooooo
""", """
50-51 20 oNMMMMHHHo
52 20 oNMMMMHHo
53-54 19 oNMMMMHHo
55 18 oNMMMHHHo
56 18 oHHHHHHGo
57 18 oZYYYYXXo
58 18 oZYYYYXXXoo
59 18 oZYYYYYXXXo
60 18 oZZYYYYXXXo
61 18 ooooooooooo
""", """
50-52 20 oNMMMMHHHo
53 19 oNMMMMHHHo
54 18 oNMMMMHHHo
55 17 oHMMMHHHo
56 16 oHHHHHHGo
57 15 oZYYYYXXo
58 15 oZYYYYYXXo
59 15 oZYYYYYYXXo
60 16 ooooYYYXXXo
61 20 oooooo
""", """
50 20 oNMMMMHHHo
51-52 21 oNMMMMHHHo
53 20 oNMMMMHHHo
54 18 ooHMMHHHo
55 17 oHHHHHHGo
56 16 oZYYYYXXo
57 16 oZYYYYXXXo
58 16 oZYYYYYXXXo
59 17 ooZYYYYXXXo
60 19 ooooooooo
""", """
50 21 oNMMMMHHHo
51 23 oNMMMMHHHo
52 24 oNMMMMHHHo
53 24 oNMMMMHHo
54 22 ooHHHHHGoo
55 20 oZYYYYXXoo
56 19 oZYYYYXXXo
57 19 oZYYYYYXXXo
58 20 ooZYYYYXXXo
59 22 ooooooooo
""", """
50 20 oNMMMMHHHHo
51 22 oNMMMMHHHo
52 23 oNMMMMHHHo
53 24 oNMMMMHHo
54 25 oNMMMHHHo
55 26 oHHHHHGo
56 26 oZYYYYXoooo
57 26 oZYYYYYXXXXo
58 26 oZYYYYYYXXXo
59 26 oZYYYYXXXoo
60 27 oooooooo
""")]

SILAS_LEG = [R(t) for t in ("""
49 20 oNMHo
50 20 oNMHo
51 21 oNMHo
52-53 22 oNMHo
54 23 oNMHo
55 24 oNMHo
56 25 oNMHo
57 26 oHHGo
58 26 oZYXXooo
59 25 oxYYXXXXvo
60 25 oyxxYXXooo
61 25 ooooooo
""", """
49 20 oNMHo
50 20 oNMHo
51 21 oNMHo
52 22 oNMHo
53-55 23 oNMHo
56 23 oNHHo
57 23 oHHGo
58 23 oZYXXo
59 23 oxYXXXoo
60 22 oyxxYXXXvo
61 22 oooooooooo
""", """
49-55 20 oNMHo
56 20 oNHHo
57 20 oHHGo
58 20 oZYXXo
59 20 oxYXXXoo
60 19 oyxxYXXXvo
61 19 oooooooooo
""", """
49-51 20 oNMHo
52-53 19 oNMHo
54-55 18 oNMHo
56 17 oNHHo
57 17 oHHGo
58 17 oZYXXo
59 17 oxYXXXoo
60 16 oyxxYXXXvo
61 16 oooooooooo
""", """
49-52 20 oNMHo
53 19 oNMHo
54 18 oNMHo
55 17 oNHoo
56 15 ooHGo
57 14 oZYYXXo
58 13 oxYYYXXo
59 13 oyxYYXXXo
60 14 oooxYXXvo
61 17 oooooo
""", """
49 20 oNMHo
50 21 oNMHo
51-52 22 oNMHo
53 21 oNMHo
54 20 oNHHo
55 17 oooHHGo
56 16 oZYXXoo
57 15 oxYYXXo
58 15 oyxYYXXo
59 16 ooyxYXXo
60 18 oooooo
""", """
49 21 oNMHo
50 22 oNMHo
51 23 oNMHo
52-53 24 oNMHo
54 22 ooHHGo
55 20 ooZYXXo
56 19 oxYXXXo
57 18 oyxYYXXoo
58 19 ooyxYXXXo
59 21 ooooooo
""", """
49-50 20 oNMHo
51 21 oNMHo
52 22 oNMHo
53 23 oNMHo
54 24 oNMHo
55 24 oNHHo
56 25 oHHGo
57 25 oZYXXooo
58 24 oxYYXXXXvo
59 24 oyxxYXXooo
60 24 ooooooo
""")]

# Hale's coat below the belt, facing E: at the longest step, a frame later, and under him (the hem follows the legs)
HALE_SKIRT_E = {'long': R("""
49 17 oqnnnnnnnmmlo
50 16 oqqnnnnnnnmmmlo
51 15 oqqnnnnnnnnmmmllo
52 15 ooooooooooooooooo
"""), 'late': R("""
49 17 oqnnnnnnnmmlo
50 16 oqqnnnnnnnmmmlo
51 16 oqnnnnnnnnmmmllo
52 16 oooooooooooooooo
"""), 'under': R("""
49 17 oqnnnnnnnmmlo
50 17 oqnnnnnnnmmmlo
51 16 oqqnnnnnnnmmllo
52 16 ooooooooooooooo
"""), 'on': R("""
49 17 oqnnnnnnnmmlo
50 16 oqqnnnnnnnmmmlo
51 16 oqnnnnnnnnmmmllo
52 16 oooooooooooooooo
""")}
# facing us it is open in front. The hem swings up on the side whose foot is higher up the screen (L, R: viewer left and right), so that foot shows
HALE_SKIRT_S = {'0': R("""
49 17 olllllllllllmo
50 16 oqqnnnloolnnmmmo
51 16 oqnnnloHHolnnmmo
52 15 ooooooooooooooooo
"""), 'R': R("""
49 17 ollllloooooooo
50 16 oqqnnnlo
51 15 oqqnnnlmo
52 15 ooooooooo
"""), 'L': R("""
49 17 oooooooolllllo
50 24 olnnmmmo
51 24 olnnmmmmo
52 24 ooooooooo
""")}
HALE_SKIRT_N = {'0': R("""
49 17 oqnnnnnlnnnmmo
50 16 oqqnnnnnlnnmmmmo
51 15 ommmmmmmmllmmmmllo
52 15 oooooooooooooooooo
"""), 'R': R("""
49 17 oqnnnnnooooooo
50 16 oqqnnnnlo
51 15 oqmmmmmllo
52 15 oooooooooo
"""), 'L': R("""
49 17 ooooooolnnnmmo
50 23 olnnnmmmo
51 23 olmmmmmllo
52 23 oooooooooo
""")}

def glow(frame, seated):
    """where the night's red lies on somebody's eyes, 2 x 2 px from the point given, px from the feet: eye [the row, x facing W, E, the two facing S, the
    row facing S if it is another], bob {clip: [how far the head is from there in each frame: lower, facing S to the right, facing E ahead]}.
    frame(f, k, clip): a frame's letters; the iris is i and j in both alphabets"""
    def at(f, k, clip):
        ch = frame(f, k, clip)
        L = [(int(y), int(x) - 24) for y, x in zip(*np.nonzero((ch == 'i') | (ch == 'j'))) if 14 < x < 36]
        if not any(ch[y, x + 24] == 'j' for y, x in L):
            return None                                      # a blink
        ys = sorted({y for y, x in L})
        top = ys[-3] if len(ys) > 3 else ys[-1] - 1          # the last two rows of the iris; the middle two of a child's tall one
        xs = [x for y, x in L if top <= y <= top + 1]
        return top - 60, min(xs), min([x for x in xs if x > 0], default=None)
    s, e, w = (at(f, 0, 'walk') for f in 'SEW')
    eye = [e[0], w[1], e[1], s[1], s[2]] + ([s[0]] if s[0] != e[0] else [])
    bob = []
    for clip, n in [('walk', 9), ('idle', 4)] + [('sit', 4)] * seated:
        L = {f: [at(f, k, clip) for k in range(n)] for f in 'SEW'}
        L = {f: [((v or L[f][0])[0] - o[0], (v or L[f][0])[1] - o[1]) for v in L[f]] for f, o in (('S', s), ('E', e), ('W', w))}
        if any(a[0] != b[0] or a != (c[0], -c[1]) for a, b, c in zip(L['E'], L['S'], L['W'])):
            raise ValueError((clip, 'the head does not move alike in all facings', L))
        v = [[a[0] for a in L['S']], [a[1] for a in L['S']], [a[1] for a in L['E']]]
        while v and not any(v[-1]):
            v.pop()
        if v:
            bob.append('%s:%s' % (clip, str([q if any(q) else 0 for q in v]).replace(' ', '')))
    return 'eye:%s,bob:{%s}' % (str(eye).replace(' ', ''), ','.join(bob))


# ---- the feet and legs, facing us and away (the sole on row 61; moved up and down by the step) --------------------------
# planted; and in the air: facing us it hangs behind him, toe down; facing away its sole and heel turn up to us
FOOT = {
    'hale': {'L': R("48-58 17 oMMHHo\n59 17 oZYYXo\n60 16 oZYYYXo\n61 16 ooooooo"),
             'R': R("48-58 25 oHHGGo\n59 25 oYXXWo\n60 25 oYXXXWo\n61 25 ooooooo")},
    'hollis': {'L': R("56 16 oHHHHHHGo\n57-58 15 oZYYYYXXo\n59 14 oZYYYYYXXo\n60 14 oZZYYYYXXo\n61 14 oooooooooo"),
               'R': R("56 24 oHHHHHGGo\n57-58 25 oXYYXXXWo\n59 25 oXYYXXXXWo\n60 25 oYYYXXXXWo\n61 25 oooooooooo")},
    'silas': {'L': R("57 18 oHHGo\n58 17 oZYXXo\n59 17 oxZYXXo\n60 16 oxyyxYxo\n61 16 oooooooo"),
              'R': R("57 25 oHGGo\n58 25 oYXXWo\n59 25 oYXXWvo\n60 25 oxxYxvvo\n61 25 oooooooo")},
}
AIR = {'S': {
    'hale': {'L': R("48-57 17 oMMHHo\n58 17 oZYYXo\n59 17 oZYYXo\n60 17 oYYXoo\n61 18 ooo"), 'R': R("48-57 25 oHHGGo\n58 25 oYXXWo\n59 25 oYXXWo\n60 25 ooYXWo\n61 27 ooo")},
    'hollis': {'L': R("56 16 oHHHHHHGo\n57-58 16 oZYYYXXo\n59 16 oZYYYXXo\n60 17 oYYXXo\n61 18 oooo"), 'R': R("56 24 oHHHHHGGo\n57-59 25 oYYXXXWo\n60 26 oYXXWo\n61 27 oooo")},
    'silas': {'L': R("57 18 oHHGo\n58 17 oZYXXo\n59 17 oZYXXo\n60 17 oxyyxo\n61 18 oooo"), 'R': R("57 25 oHGGo\n58-59 25 oYXXWo\n60 25 oxyxvo\n61 26 oooo")}},
    'N': {
    'hale': {'L': R("48-56 17 oMMHHo\n57 17 oZYXXo\n58 17 oYYXXo\n59 17 oZZYYo\n60 17 oYYYXo\n61 18 oooo"), 'R': R("48-56 25 oHHGGo\n57 25 oYXXWo\n58 25 oYXXWo\n59 25 oZYYYo\n60 25 oYYXXo\n61 26 oooo")},
    'hollis': {'L': R("55 16 oHHHHHHGo\n56 16 oZYYYXXo\n57 15 oZYYYYXXo\n58 15 oYYYYXXXo\n59 15 oWWWWWWWo\n60 15 oXXXWWWWo\n61 16 ooooooo"), 'R': R("55 24 oHHHHHGGo\n56 25 oYYXXXWo\n57 25 oYYYXXXWo\n58 25 oYYXXXXWo\n59 25 oWWWWWWWo\n60 25 oXXXWWWWo\n61 26 ooooooo")},
    'silas': {'L': R("56 18 oHHGo\n57 17 oZYXXo\n58 17 oYYXXo\n59 17 oxyyxo\n60 17 oWWWWo\n61 18 oooo"), 'R': R("56 25 oHGGo\n57-58 25 oYXXWo\n59 25 oxyxvo\n60 25 oWWWWo\n61 26 oooo")}}}
LEG = {
    'hollis': {'L': R("51-52 14 oNNNMMMMHHo\n53 14 ooNMMMMHHHo\n54-60 16 oNMMMMHHo"), 'R': R("51-53 24 oMMMMHHHGo\n54-60 24 oMMMHHHGo")},
    'silas': {'L': R("49-60 18 oNMHo"), 'R': R("49-60 25 oMHGo")},
}
# the sole's row by step, for every man facing us and away (people_t.py and people_w.py walk by this table too). Steps 1 to 5 are on the ground, 6
# to 8 in the air. The planted foot goes 2 px a frame, the town's ground (ns:16 in src/people3.js), so it stays where it was put
STEP = {'S': [62, 60, 58, 56, 55, 56, 59, 61], 'N': [55, 57, 59, 61, 62, 60, 57, 55]}

# ---- the arms ------------------------------------------------------------------------------------------------------------
HOLLIS_SIDE = {n: R("39 19 oqqnnmo\n40-41 18 oqqqnnmo\n" + t) for n, t in {          # the upper arm swings from the shoulder, the elbow bends, the forearm hangs or reaches
    'back2': """42 15 ooqqnnnmo
43 14 oqqnnnnmo
44 13 oqqnnnnmo
45 12 oqqnnnnmo
46 11 oqqnnnmo
47 11 oqnnnmo
48 12 ooooooo
49 11 o44332o
50 11 o43322o
51 11 o33221o
52 12 ooooo
""", 'back1': """42 17 oqqnnnmo
43 16 oqqnnnnmo
44-45 15 oqqnnnnmo
46 15 oqqnnnmo
47 16 oqqnnmo
48 17 ooooooo
49 17 o44332o
50 17 o43322o
51 17 o33221o
52 18 ooooo
""", 'mid': """42-44 18 oqqnnnmo
45-46 17 oqqnnnmo
47 18 oqqnnmo
48 19 ooooooo
49 19 o44332o
50 19 o43322o
51 19 o33221o
52 20 ooooo
""", 'fwd1': """42 18 oqqnnnmo
43-44 18 oqqnnnnmo
45 19 oqqnnnnmo
46 20 oqnnnnnmo
47 22 oqnnnnmo
48 24 ooooooo
49 24 o44332o
50 24 o43322o
51 24 o33221o
52 25 ooooo
""", 'fwd2': """42 18 oqqnnnmo
43 18 oqqnnnnmo
44 18 oqqnnnnnmo
45 19 oqqnnnnnnmoooo
46 20 ooqnnnnnnmo332o
47 22 oonnnnnmo43322o
48 25 oonnmmo43321o
49 27 ooooo3221o
50 32 oooo
"""}.items()}
HOLLIS_SIDE['far'] = R("""
43 32 ooo
44 32 onnoo
45 32 onnnmo
46 33 onnnmo
47 34 ooooooo
48 35 o3322o
49 35 o3221o
50 36 oooo
""")
SILAS_SIDE = {n: R("41 19 oqqnmo\n42 18 oqqnnmo\n" + t) for n, t in {
    'back2': """43 16 oqqnnnmo
44 15 oqqnnnmo
45 14 oqqnnnmo
46 13 oqnnnmo
47 13 oqnnmo
48 13 oqnnmo
49 13 olllo
50 12 o4333o
51 12 o4321o
52 13 o221o
53 14 ooo
""", 'back1': """43 17 oqqnnmo
44 16 oqqnnnmo
45 15 oqqnnnmo
46 16 oqnnnmo
47 16 oqnnmo
48 17 oqnnmo
49 18 olllo
50 17 o4333o
51 17 o4321o
52 18 o221o
53 19 ooo
""", 'mid': """43-44 18 oqqnnmo
45 17 oqqnnnmo
46 18 oqnnnmo
47 18 oqnnmo
48 19 oqnnmo
49 20 olllo
50 19 o4333o
51 19 o4321o
52 20 o221o
53 21 ooo
""", 'fwd1': """43 18 oqqnnmo
44 18 oqqnnnmo
45 19 oqqnnnmo
46 20 oqnnnnmo
47 22 oonnnmo
48 24 oolllo
49 25 o4333o
50 25 o4321o
51 26 o221o
52 27 ooo
""", 'fwd2': """43 18 oqqnnmo
44 18 oqqnnnmo
45 19 oqqnnnnmo
46 20 oqnnnnnmo
47 21 ooqnnnnmoo
48 23 oonnnmlo33o
49 25 ooonmlo332o
50 28 ooo3221o
51 30 o221o
52 31 ooo
"""}.items()}
SILAS_SIDE['far'] = R("""
44 30 ooo
45 30 onmo
46 30 onmmo
47 30 onmmooo
48 31 oolo332o
49 33 o3221o
50 34 o21o
51 35 oo
""")
HALE_SIDE = {n: R("38 19 oqqnmo\n39 18 oqqnnmo\n" + t) for n, t in {
    'back2': """40 17 oqqnnmo
41 15 ooqnnnmo
42 14 oqqnnnmo
43 13 oqqnnnmo
44 13 oqnnnmo
45 13 oqnnmo
46 13 oqnnmo
47 13 ottsso
48 13 o4333o
49 13 o4321o
50 14 o221o
51 15 ooo
""", 'back1': """40 17 oqqnnmo
41 16 oqqnnnmo
42-43 15 oqqnnnmo
44 15 oqnnnmo
45 16 oqnnmo
46-47 17 oqnnmo
48 17 ottsso
49 17 o4333o
50 17 o4321o
51 18 o221o
52 19 ooo
""", 'mid': """40-42 18 oqqnnmo
43 17 oqqnnmo
44 17 oqnnnmo
45-46 18 oqnnnmo
47 19 oqnnmo
48 19 ottsso
49 19 o4333o
50 19 o4321o
51 20 o221o
52 21 ooo
""", 'fwd1': """40-41 18 oqqnnmo
42 18 oqqnnnmo
43 18 oqqnnnmo
44 19 oqnnnmo
45 20 oqnnnmo
46 21 oqnnnmo
47 23 oqnnmo
48 24 ottsso
49 24 o4333o
50 24 o4321o
51 25 o221o
52 26 ooo
""", 'fwd2': """40-41 18 oqqnnmo
42 18 oqqnnnmo
43 18 oqqnnnnmo
44 19 oqqnnnnmo
45 20 oqnnnnnmoooo
46 22 oonnnnto333o
47 24 oonntso4322o
48 26 oooooo3221o
49 31 oooo
"""}.items()}
# where Hollis's fist is on each of those (its left px and lowest row), so the spanner hangs from it
HAND = {'back2': (11, 51), 'back1': (17, 51), 'mid': (19, 51), 'fwd1': (24, 51), 'fwd2': (32, 49), 'far': (35, 49)}
# facing us: the arm that comes toward us is long and low, the one that goes back short and high. From behind the other way
HOLLIS_FRONT = {'L': {'fwd': R("""
38 11 ooo
39 10 oqqnm
40 9 oqqnnm
41 9 oqqnnmo
42-43 9 oqqnnmo
44 10 oqqnnmo
45 10 oqqnnmo
46-47 11 oqqnnmo
48 11 ooooooo
49 11 o44332o
50 11 o43322o
51 11 o43321o
52 12 o3321o
53 13 oooo
"""), 'mid': R("""
38 11 ooo
39 10 oqqnm
40 9 oqqnnm
41 8 oqqnnmo
42-44 8 oqqnnmo
45-47 8 oqqnnmo
48 9 oooooo
49 8 o44322o
50 8 o43321o
51 8 o33221o
52 9 ooooo
"""), 'back': R("""
38 11 ooo
39 10 oqqnm
40 9 oqqnnm
41 8 oqqnnmo
42 8 oqqnnmo
43 7 oqqnnmo
44-45 7 oqqnnmo
46 8 oooooo
47 8 o3322o
48 8 o3221o
49 9 oooo
""")}, 'R': {'fwd': R("""
38 34 ooo
39 33 onnmo
40 33 onnnmo
41 32 oqnnmmo
42-43 32 oqnnmmo
44 31 oqnnmmo
45 31 oqnnmmo
46-47 30 oqnnmmo
48 30 ooooooo
49 30 o44322o
50 30 o43321o
51 30 o33211o
52 30 o3221o
53 31 oooo
"""), 'mid': R("""
38 34 ooo
39 33 onnmo
40 33 onnnmo
41 33 oqnnmmo
42-44 33 oqnnmmo
45-47 33 oqnnmmo
48 33 oooooo
49 33 o43321o
50 33 o33211o
51 33 o22211o
52 34 ooooo
"""), 'back': R("""
38 34 ooo
39 33 onnmo
40 33 onnnmo
41 33 oqnnmmo
42 33 oqnnmmo
43 34 oqnnmmo
44-45 34 oqnnmmo
46 34 oooooo
47 34 o3221o
48 34 o2211o
49 35 oooo
""")}}
SILAS_FRONT = {'L': {'fwd': R("""
40 14 ooo
41 13 oqqn
42 12 oqqnn
43 12 oqnnmo
44 12 oqqnnmo
45 12 oqnnnmo
46-47 13 oqnnmo
48-49 14 oqnmo
50 14 olllo
51 14 oo433o
52-53 14 o43322o
54 15 o3221o
55 16 oooo
"""), 'mid': G.SILAS_ARM_HANG, 'back': R("""
40 14 ooo
41 13 oqqn
42 12 oqqnn
43 12 oqnnmo
44 11 oqqnnmo
45-46 11 oqnnmo
47 11 oqnmo
48 11 ollllo
49 11 o4332o
50 11 o3221o
51 12 oooo
""")}}
SILAS_FRONT['R'] = {n: G.turn(p, 47) for n, p in SILAS_FRONT['L'].items()}
# ---- putting a step together -------------------------------------------------------------------------------------------
def cut(part, a, b):
    x, y, rows = part
    a, b = max(a, y), min(b, y + len(rows) - 1)
    return x, a, rows[a - y:b - y + 1] if b >= a else []


def other(part, pivot=48):
    """an arm with its hand, turned to the other side: every stretch of sleeve and of skin stays where the mirror puts it and keeps its own order,
    so the light still falls from the left (G.turn puts the skin at the elbow where forearm and fist lie in one row)"""
    x0, y0, rows = part
    kind = lambda c: None if c in '.ol' else G.SLOT.get(c, c)
    out = []
    for r in rows:
        r = (('.' * x0 + r).ljust(pivot + 1, '.')[:pivot + 1])[::-1]
        x, new = 0, ''
        while x < len(r):
            e = x + 1
            while e < len(r) and kind(r[x]) and kind(r[e]) == kind(r[x]):
                e += 1
            new, x = new + r[x:e][::-1], e
        out.append(new[:48].ljust(48, '.'))
    return 0, y0, out


def far(part):
    x, y, rows = part
    return x, y, [r.translate(FAR) for r in rows]


def parts(who, f, black=False):
    """a man's parts at rest: Silas leaves his spade at home, and Hollis his spanner when he is in mourning"""
    return EMPTY[who][f] if who in EMPTY and (black or who == 'silas') else P.parts(who, f)


EMPTY = {'silas': G.without_spade(), 'hollis': G.without_spanner()}


def idle(who, f, k, black=False):
    """0 rest, 1 and 2 a breath, 3 the blink"""
    return C.compose(P.posed(parts(who, f, black), {3: 'blink', 0: 'rest'}.get(k, 'breath'), G.BLINK[who].get(f)))


SIT = G.sitting()


def sit(who, f, k):
    """on a chair: 0 rest, 1 and 2 a breath (his head goes down a px), 3 the blink"""
    head = ('HEAD', 'HAT', 'TAIL')
    out = [(rows, x, y + (k in (1, 2) and n in head)) for n, (x, y, rows) in SIT[who][f]]
    if k == 3 and f in G.BLINK[who]:
        (x, y, rows), silas = G.BLINK[who][f], who == 'silas'
        out.append((G.shift((x, y, rows), {'E': 2, 'W': -2}.get(f, 0) * silas)[2], 0, y + {'silas': 4, 'hollis': 2, 'hale': 3}[who]))
    return C.compose(out)


BOB = {'hale': [0, 1, 1, 0], 'hollis': [0, 1, 0, -1], 'silas': [0, 1, 0, -1]}
SWING = ['back2', 'back1', 'mid', 'fwd1', 'fwd2', 'fwd1', 'mid', 'back1']       # the near arm, while the near leg goes 1-8
FRONT = ['back', 'back', 'mid', 'fwd', 'fwd', 'fwd', 'mid', 'back']             # his right arm facing us, while his right leg goes 1-8
ROLL = [0, -1, -2, -1, 0, 1, 2, 1]                                              # Hollis: head and shoulders over the planted foot
HIPS = [0, -1, -1, 0, 0, 1, 1, 0]


def walk(who, f, k, black=False):
    """step k (1-8)"""
    i, L, d = k - 1, [], dict(parts(who, f, black))
    up = BOB[who][i % 4]

    def put(part, dx=0, dy=0, over=False):
        x, y, rows = part
        if rows:
            part = (x + dx, y + dy, rows)
            x, y, rows = G.seam(part, [(a, b, r) for r, a, b in L]) if over else part
            L.append((rows, x, y))
    side = f in 'EW'
    turn = (lambda p: G.ink(G.turn(p))) if f == 'W' else G.ink
    arm = (lambda p: G.ink(other(p))) if f == 'W' else G.ink
    s = -1 if f == 'W' else 1                                 # forward
    if side:
        legs = {'hale': HALE_LEG, 'hollis': HOLLIS_LEG, 'silas': SILAS_LEG}[who]
        arms = {'hollis': HOLLIS_SIDE, 'silas': SILAS_SIDE, 'hale': HALE_SIDE}[who]
        ahead = i in (0, 1, 7)
        if who == 'hollis' and f == 'E' and 'TOOL' in d and i not in (2, 6):      # the spanner is in his far hand
            x, y = HAND['far' if ahead else SWING[(i + 4) % 8]]
            put(d['TOOL'], x - 36 + (-1 if i in (1, 7) else 0), min(0, y - 50 + up))
        if who == 'hale':                                        # the Bible is in his left hand, whichever way he goes: the far one facing E, the near one W
            if f == 'W' and not ahead:
                put(arm(far(arms[SWING[(i + 4) % 8]])), 0, up)
        elif ahead:
            put(arm(arms['far']), 0 if i == 0 else -s, up)
        else:
            put(arm(far(arms[SWING[(i + 4) % 8]])), 0, up)
        put(turn(far(legs[(i + 4) % 8])))
        if who == 'hollis':
            put((17, 52, ['@' * 16]) if f == 'E' else (16, 52, ['@' * 16]), 0, up)
        put(turn(legs[i]), over=True)
        if who == 'hale':
            put(turn(HALE_SKIRT_E[['long', 'late', 'under', 'on'][i % 4]]))
            put(cut(d['BODY'], 0, 48), 0, up)
            sway = s * (-1, -1, 0, 0, 1, 1, 0, 0)[i]                         # arm and Bible go a px with his step, a frame late
            put(d['BOOK'], sway, BOB['hale'][(i - 1) % 4])
            if f == 'E':
                put(arm(arms[SWING[i]]), 0, up, True)
            else:
                put(d['ARM'], sway, BOB['hale'][(i - 1) % 4], True)
        elif who == 'hollis':
            put(cut(d['BODY'], 0, 51), 0, up)
            if f == 'W' and 'TOOL' in d:                                     # in his near one
                x, y = HAND[SWING[i]]
                put(d['TOOL'], 42 - x - 18, min(0, y - 52 + up))
            put(arm(arms[SWING[i]]), 0, up, True)
        else:
            put(cut(d['BODY'], 0, 49), 0, up)
            put(d['TAIL'], (0, 0, -s, -s)[i % 4], up)
            put(arm(arms[SWING[i]]), 0, up, True)
        put(d['HEAD'], 0, up + (who == 'silas'))
        put(d['HAT'], 0, up + (who == 'silas'))
        return C.compose(L)
    step = STEP[f]
    sole = {'L': step[i], 'R': step[(i + 4) % 8]}
    air = {'L': i in (4, 5, 6), 'R': i in (0, 1, 2)}
    for q in sorted('LR', key=lambda q: sole[q]):             # the leg that is nearer to us last
        foot, dy = (AIR[f] if air[q] else FOOT)[who][q], sole[q] - SOLE
        if who != 'hale':
            put(cut(G.ink(LEG[who][q]), 0, foot[1] + dy - 1))
        put(G.ink(foot), 0, dy)
    top = who == 'silas'
    if who == 'hale':
        skirt = (HALE_SKIRT_S if f == 'S' else HALE_SKIRT_N)['L' if sole['L'] < sole['R'] - 2 else 'R' if sole['R'] < sole['L'] - 2 else '0']
        for name, p in parts(who, f):
            if name == 'BODY':
                put(G.ink(skirt))
                p = cut(p, 0, 48)
            late = BOB['hale'][(i - 1) % 4]
            put(p, 0, up + (-1, -1, 0, 1, 1, 1, 0, -1)[i] if name == 'ARM_HANG' else late if name in ('BOOK', 'ARM_BOOK') else up)
        return C.compose(L)
    front = {'hollis': HOLLIS_FRONT, 'silas': SILAS_FRONT}[who]
    # his arms go against his legs. From behind, the arm that goes back is the one that comes toward us
    a = {'L': FRONT[i], 'R': FRONT[(i + 4) % 8]}
    if f == 'N':
        a = {q: {'back': 'fwd', 'fwd': 'back', 'mid': 'mid'}[v] for q, v in a.items()}
    sh, hp = (ROLL[i], HIPS[i]) if who == 'hollis' else (0, 0)
    holds = 'R' if f == 'S' else 'L'                            # Hollis's left hand, and the spanner in it

    def arms():
        if who == 'hollis' and 'TOOL' in d:
            dx, dy = {'fwd': (-6, 1), 'mid': (-3, 0), 'back': (-3, -3)}[a[holds]]
            put(d['TOOL'], (dx if f == 'S' else -dx) + sh, min(0, dy + up))
        for q in 'LR':
            put(G.ink(front[q][a[q]]), sh, up, True)
    if f == 'N':
        arms()
    put(cut(d['BODY'], 44, 51 if who == 'hollis' else 49), hp, up)
    put(cut(d['BODY'], 0, 43), sh, up)
    if who == 'silas' and f == 'S':
        put(d['TAIL'], (0, 0, 1, 1, 0, 0, -1, -1)[i], up)
    if f == 'S':
        arms()
    put(d['HEAD'], sh, up + top)
    put(d['HAT'], sh, up + top)
    return C.compose(L)


def frame(who, f, k, clip='walk', black=False):
    if clip == 'walk' and k:
        ch = walk(who, f, k, black).copy()
        for x, y, c in P.edges(ch) if f in 'SN' else ():       # (a trouser leg cut short by the boot over it: its open px is line)
            ch[y, x] = G.INK[G.SLOT[c]][1] if c in G.SLOT else 'o'
        return ch
    return sit(who, f, k) if clip == 'sit' else idle(who, f, k, black)


def rgba(who, f, k, clip='walk', funeral=False):
    return C.render(frame(who, f, k, clip, funeral), P.palette(who, funeral))


def install(out=OUT):
    """(whose poses with a hand are on their sheet, POSED in people_t.py, is installed from there: this knows only the walk, the idle and the sit)"""
    os.makedirs(out, exist_ok=True)
    for who in WHO:
        for funeral, tail in ((False, ''), (True, '_black')):
            im = Image.new('RGBA', (9 * FW, (12 if who in SIT else 8) * FH), (0, 0, 0, 0))
            for r, f in enumerate('NWSE'):
                for k in range(9):
                    im.paste(Image.fromarray(rgba(who, f, k, 'walk', funeral)), (k * FW, r * FH))
                for k in range(4):
                    im.paste(Image.fromarray(rgba(who, f, k, 'idle', funeral)), (k * FW, (4 + r) * FH))
                    if who in SIT:
                        im.paste(Image.fromarray(rgba(who, f, k, 'sit', funeral)), (k * FW, (8 + r) * FH))
            im.save(os.path.join(out, who + tail + '.png'), optimize=True)
            print('wrote', os.path.join(out, who + tail + '.png'))


def runs(who, f, k):
    xs = np.where(walk(who, f, k)[SOLE] != '.')[0]
    return [(int(r[0]), int(r[-1])) for r in np.split(xs, np.where(np.diff(xs) > 1)[0] + 1)] if len(xs) else []


def strip(out):
    os.makedirs(out, exist_ok=True)
    for who in WHO:
        rows = [[rgba(who, f, k) for k in range(9)] for f in 'SENW']
        im = P.grid(rows)
        im.save(os.path.join(out, 'walk_%s_1x.png' % who))
        im.resize((im.width * 4, im.height * 4), Image.NEAREST).save(os.path.join(out, 'walk_%s_4x.png' % who))


def track(out):
    os.makedirs(out, exist_ok=True)
    s, rows, text = 4, [], []
    for who in WHO:
        for f in 'EW':
            g = 1 if f == 'E' else -1
            im = np.full((8 * 9, 48 + 7 * GROUND, 3), 236, np.uint8)
            im[:, ::GROUND] = (214, 210, 202)
            text.append('%s facing %s, %d px of ground a frame, %d frames a second (%.2f m/s): what touches the ground (first and last px on '
                        'the ground\'s own ruler), frame by frame' % (who, f, GROUND, FPS[who], GROUND * FPS[who] / 32))
            for k in range(8):
                a = rgba(who, f, k + 1)[55:63]
                x = g * GROUND * k + (0 if g > 0 else 7 * GROUND)
                m = a[..., 3] > 0
                im[k * 9:k * 9 + 8, x:x + 48][m] = a[..., :3][m]
                text.append('  frame %d  %s' % (k + 1, '  '.join('%d-%d' % (p + x, q + x) for p, q in runs(who, f, k + 1))))
            rows.append(im)
        for f in 'SN':
            text.append('%s facing %s: the sole\'s row by step %s: 2 px a frame from step 1 to step 5, then in the air' % (who, f, STEP[f]))
    pad = [np.pad(r, ((0, 0), (0, 6), (0, 0)), constant_values=110) for r in rows]
    im = Image.fromarray(np.vstack([np.hstack(pad[i:i + 2]) for i in range(0, len(pad), 2)]))
    im.resize((im.width * s, im.height * s), Image.NEAREST).save(os.path.join(out, 'ground_track_4x.png'))
    with open(os.path.join(out, 'ground_track.txt'), 'w') as fh:
        fh.write('\n'.join(text) + '\n')


def check():
    bad = []
    for who in WHO:
        for f in 'SENW':
            seen = {}
            for clip, n in (('idle', 4), ('walk', 9)) + ((('sit', 4),) if who in SIT else ()):
                for k in range(n):
                    ch = frame(who, f, k, clip)
                    tag = '%s %s %s %d' % (who, f, clip, k)
                    for funeral in (False, True):
                        miss = set(ch.ravel()) - set(P.palette(who, funeral)) - {'.'}
                        if miss:
                            bad.append('%s: letters with no colour %s' % (tag, miss))
                    e = P.edges(ch)
                    if e:
                        bad.append('%s: open to the outside %s' % (tag, e[:6]))
                    ys, xs = np.nonzero(ch != '.')
                    if clip != 'walk' and ys.max() != SOLE or not SOLE - 2 <= ys.max() <= FH - 1:
                        bad.append('%s: the soles on row %d' % (tag, ys.max()))
                    if xs.min() < 1 or xs.max() > FW - 2 or ys.min() < 2:
                        bad.append('%s: past the frame (%d-%d, top %d)' % (tag, xs.min(), xs.max(), ys.min()))
                    if (ch != '.').sum() < 500:
                        bad.append('%s: %d px' % (tag, (ch != '.').sum()))
                    if clip == 'walk' and k:
                        if ch.tobytes() in seen:
                            bad.append('%s: a copy of step %d' % (tag, seen[ch.tobytes()]))
                        seen[ch.tobytes()] = k
            if f in 'EW':                                     # a planted foot: 3 px back a frame for three frames, its toe kept as the heel lifts
                g = 1 if f == 'E' else -1
                legs = {'hale': HALE_LEG, 'hollis': HOLLIS_LEG, 'silas': SILAS_LEG}[who]
                at = []
                for i in range(5):
                    x, y, rows = (G.turn if f == 'W' else (lambda p: p))(legs[i])
                    xs = [x + j for j, c in enumerate(rows[SOLE - y]) if c != '.']
                    at.append((min(xs) + g * GROUND * i, max(xs) + g * GROUND * i))
                heel, toe = (0, 1) if f == 'E' else (1, 0)
                if len({a[heel] for a in at[1:4]}) > 1 or abs(at[0][heel] - at[1][heel]) > 1 or len({a[toe] for a in at[1:5]}) > 1:      # (the heel lands on its edge)
                    bad.append('%s %s: the planted foot slides %s' % (who, f, at))
        print('%-7s %d frames a second, %.2f m/s, %s' % (who, FPS[who], FPS[who] * GROUND / 32, ', '.join(
            '%s %d-%d px a frame change' % (f, min(v), max(v)) for f in 'SENW' for v in [[int((walk(who, f, k % 8 + 1) != walk(who, f, k)).sum()) for k in range(1, 9)]])))
    if os.path.isfile(os.path.join(OUT, 'hale.png')):          # the installed sheets are these drawings
        for who in WHO:
            for funeral, tail in ((False, ''), (True, '_black')):
                im = np.array(Image.open(os.path.join(OUT, who + tail + '.png')).convert('RGBA'))
                clips = (('walk', 9), ('idle', 4)) + ((('sit', 4),) if who in SIT else ())
                same = im.shape[0] >= 4 * len(clips) * FH and im.shape[1:] == (9 * FW, 4) and all(
                    (im[r * FH:(r + 1) * FH, k * FW:(k + 1) * FW] == rgba(who, f, k, clip, funeral)).all()
                    for q, (clip, n) in enumerate(clips) for r, f in enumerate('NWSE', 4 * q) for k in range(n))
                if not same:
                    bad.append('%s%s.png is not what this file draws: run install' % (who, tail))
    for b in bad:
        print('   FAIL', b)
    return len(bad)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'check':
        n = check()
        print('the walks: clean' if not n else '%d problems' % n)
        sys.exit(1 if n else 0)
    elif cmd == 'install':
        install(*sys.argv[2:3])
    elif cmd in ('track', 'strip') and len(sys.argv) > 2:
        globals()[cmd](sys.argv[2])
    else:
        sys.exit(__doc__)
