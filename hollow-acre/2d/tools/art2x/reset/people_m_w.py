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
60 26 oZYYYYXXXooo
61 27 oooooooo
""", """
50 20 oNMMMMHHHo
51 21 oNMMMMHHHo
52 22 oNMMMMHHHo
53 23 oNMMMMHHHo
54 23 oNMMMMHHHo
55 24 oNMMMMHHo
56 24 oHHHHHHGo
57 24 oZYYYYXXo
58 24 oZYYYYXXXoo
59 24 oZYYYYYXXXXo
60 24 oZZYYYYYXXXo
61 24 oooooooooooo
""", """
50-52 20 oNMMMMHHHo
53-54 21 oNMMMMHHo
55 21 oNMMMHHHo
56 21 oHHHHHHGo
57 21 oZYYYYXXo
58 21 oZYYYYXXXoo
59 21 oZYYYYYXXXXo
60 21 oZZYYYYYXXXo
61 21 oooooooooooo
""", """
50-51 20 oNMMMMHHHo
52 20 oNMMMMHHo
53-54 19 oNMMMMHHo
55 18 oNMMMHHHo
56 18 oHHHHHHGo
57 18 oZYYYYXXo
58 18 oZYYYYXXXoo
59 18 oZYYYYYXXXXo
60 18 oZZYYYYYXXXo
61 18 oooooooooooo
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
61 20 ooooooo
""", """
50 20 oNMMMMHHHo
51-52 20 oNMMMMHHHHo
53 19 oNMMMMHHHo
54 17 oGMMMHHHo
55 15 ooHHHHHGo
56 14 oZYYYYXXo
57 14 oZYYYYXXXo
58 14 oZYYYYYXXXo
59 15 ooZYYYYXXXo
60 17 ooooooooo
""", """
50 20 oNMMMMHHHHo
51 20 oNMMMMHHHHo
52 19 oNMMMMHHHo
53 18 oNMMMHHHo
54 16 ooHHHHHGo
55 15 oZYYYYXXo
56 15 oZYYYYXXXoo
57 15 oZYYYYYXXXXo
58 15 oZZYYYYYXXXo
59 16 ooooooooooo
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
59 26 oZYYYYXXXooo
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
49-50 20 oNMHo
51-52 21 oNMHo
53 20 oNMHo
54 18 ooNMHo
55 16 ooHHooo
56 14 ooYXXo
57 13 oxYYXXo
58 13 oyxYYXXo
59 14 ooyxYXXo
60 16 oooooo
""", """
49-50 21 oNMHo
51 20 oNMHo
52 19 oNMHo
53 18 oNMHo
54 17 oNHHo
55 16 oHHGo
56 15 oZYXXo
57 15 oxYXXXoo
58 14 oyxxYXXXvo
59 15 ooooooooo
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
49 17 oqnnnnnnnmmmmmo
50 16 oqqnnnnnnnmmmmmmo
51 15 ommmmmmmmmmmllllllo
52 15 ooooooooooooooooooo
"""), 'late': R("""
49 17 oqnnnnnnnmmmmmo
50 16 oqnnmnnnnnnmmmmmo
51 16 ommmmmmmmmmllllllo
52 16 oooooooooooooooooo
"""), 'under': R("""
49 17 oqnnnnnnnmmmmo
50 16 oqnnnmnnnnnmmmmo
51 16 ommmmmmmmmmllllo
52 16 oooooooooooooooo
"""), 'on': R("""
49 17 oqnnnnnnnmmmmo
50 16 oqnnmnnnnnnmmmmo
51 16 ommmmmmmmmmlllllo
52 16 ooooooooooooooooo
""")}
# facing us it is open in front. The hem swings up on the side whose foot is higher up the screen (L, R: viewer left and right), so that foot shows
HALE_SKIRT_S = {'0': R("""
49 17 olllllllllllmo
50 16 oqqnnnloolnnmmmo
51 16 oqnnnloHHolnnmmo
52 15 ooooooMHHGooooooo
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
# the sole's row by step, for every man facing us and away (people_t.py walks by this table too). Steps 1 to 5 are on the ground, 6 to 8 in the
# air: the foot in the air is never more than 4 rows over the other one (more is a peg-leg's hop). The planted foot goes a px a frame
STEP = {'S': [62, 61, 60, 59, 58, 58, 58, 60], 'N': [58, 59, 60, 61, 62, 61, 59, 58]}

# ---- the arms ------------------------------------------------------------------------------------------------------------
HOLLIS_SIDE = {n: R("39 19 oqqnnmo\n40-41 18 oqqqnnmo\n" + t) for n, t in {
    'back2': """42 15 ooqqnnnmo
43 14 oqqnnnoo
44 12 ooqqnnnmo
45 11 oqqnnnmo
46 10 oqqnnmoo
47 9 oqqnmoo
48 8 o44332o
49 8 o43322o
50 8 o33221o
51 9 ooooo
""", 'back1': """42 17 oqqnnnmo
43 16 oqqnnnmo
44 15 oqqnnnmo
45 14 oqqnnnmo
46 14 oqqnnmo
47 13 oqqnnmo
48 13 ooooooo
49 12 o44332o
50 12 o43322o
51 12 o33221o
52 13 ooooo
""", 'mid': """42 18 oqqnnnmo
43-44 18 oqqnnnmo
45-46 18 oqqnnnmo
47 19 oqqnnmo
48 19 ooooooo
49 19 o44332o
50 19 o43322o
51 19 o33221o
52 20 ooooo
""", 'fwd1': """42 18 oqqnnnmo
43 19 oqqnnnmo
44 20 oqqnnnmo
45 21 oqqnnnmo
46 22 oqqnnmo
47 23 oqqnnmo
48 24 oooooo
49 24 o44332o
50 25 o43322o
51 25 o33221o
52 26 ooooo
""", 'fwd2': """42 19 oqqnnnmo
43 20 oqqnnnmo
44 21 oqqnnnmo
45 23 oqqnnmo
46 25 oqqnnmo
47 26 ooqnmoo
48 28 o44332o
49 28 o43322o
50 28 o33221o
51 29 ooooo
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
    'back2': """43 16 oqqnnmo
44 14 oqqnnmo
45 12 ooqnno
46 11 oqqnmo
47 10 olllo
48 9 o433o
49 8 o4321o
50 8 o221o
51 9 ooo
""", 'back1': """43 17 oqqnnmo
44 16 oqqnnmo
45 15 oqqnmo
46 14 oqqnmo
47 14 oqnnmo
48 14 olllo
49 13 o433o
50 12 o4321o
51 13 o221o
52 14 ooo
""", 'mid': """43-45 18 oqqnnmo
46 19 oqqnmo
47 19 oqnnmo
48 20 olllo
49 20 o433o
50 20 o4321o
51 21 o221o
52 22 ooo
""", 'fwd1': """43 19 oqqnnmo
44 20 oqqnnmo
45 21 oqqnmo
46 22 oqqnmo
47 23 oqnnmo
48 24 olllo
49 25 o433o
50 25 o4321o
51 26 o221o
52 27 ooo
""", 'fwd2': """43 20 oqqnnmo
44 21 oqqnnmo
45 23 oqqnmo
46 25 oqnnmo
47 27 olllo
48 28 o433o
49 28 o4321o
50 29 o221o
51 30 ooo
"""}.items()}
SILAS_SIDE['far'] = R("""
43 30 ooo
44 30 onmo
45 30 onmmo
46 31 onmmo
47 32 olllo
48 33 o332o
49 33 o3221o
50 34 o21o
51 35 oo
""")
# where Hollis's fist is on each of those (its left px and lowest row), so the spanner hangs from it
HAND = {'back2': (8, 50), 'back1': (12, 51), 'mid': (19, 51), 'fwd1': (25, 51), 'fwd2': (28, 50), 'far': (35, 49)}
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
41 15 oo
42 14 oqo
43-45 13 oqno
46 13 oqnlo
47 14 oqnlo
48 14 oqnmo
49 15 olllo
50 15 o433o
51 14 o4332o
52 14 o3322o
53 15 o22o
54 16 oo
"""), 'mid': R("""
41 15 oo
42 14 oqo
43-45 13 oqno
46-47 12 oqnlo
48 12 oqnmo
49 12 ollo
50 11 o433o
51 11 o332o
52 12 o22o
53 13 oo
"""), 'back': R("""
41 15 oo
42 14 oqo
43-44 13 oqno
45-46 12 oqnlo
47 12 oqnmo
48 12 olllo
49 12 o332o
50 12 o221o
51 13 ooo
""")}, 'R': {'fwd': R("""
41 31 oo
42 31 omo
43-45 31 onmo
46 30 onmmo
47 29 onmmo
48 29 onmmo
49 28 olllo
50 28 o433o
51 28 o4332o
52 28 o3322o
53 29 o22o
54 30 oo
"""), 'mid': R("""
41 31 oo
42 31 omo
43-45 31 onmo
46-48 31 onmmo
49 32 ollo
50 32 o332o
51 32 o3221o
52 33 o21o
53 33 ooo
"""), 'back': R("""
41 31 oo
42 31 omo
43-44 31 onmo
45-47 31 onmmo
48 31 olllo
49 31 o322o
50 31 o221o
51 32 ooo
""")}}
# ---- putting a step together -------------------------------------------------------------------------------------------
def cut(part, a, b):
    x, y, rows = part
    a, b = max(a, y), min(b, y + len(rows) - 1)
    return x, a, rows[a - y:b - y + 1] if b >= a else []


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
        out.append((G.shift((x, y, rows), {'E': 2, 'W': -2}.get(f, 0) * silas)[2], 0, y + (4 if silas else 2)))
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
    s = -1 if f == 'W' else 1                                 # forward
    if side:
        legs = {'hale': HALE_LEG, 'hollis': HOLLIS_LEG, 'silas': SILAS_LEG}[who]
        arms = {'hollis': HOLLIS_SIDE, 'silas': SILAS_SIDE}.get(who)
        lean = 1 if who == 'silas' else 0
        ahead = i in (0, 1, 7)
        if who == 'hollis' and f == 'E' and 'TOOL' in d and i not in (2, 6):      # the spanner is in his far hand
            x, y = HAND['far' if ahead else SWING[(i + 4) % 8]]
            put(d['TOOL'], x - 36 + (-1 if i in (1, 7) else 0), min(0, y - 50 + up))
        if arms and ahead:
            put(turn(arms['far']), s * lean + (0 if i == 0 else -s), up)
        elif arms:
            put(turn(far(arms[SWING[(i + 4) % 8]])), s * lean, up)
        put(turn(far(legs[(i + 4) % 8])))
        if who == 'hollis':
            put((17, 52, ['@' * 16]) if f == 'E' else (16, 52, ['@' * 16]), 0, up)
        put(turn(legs[i]), over=True)
        if who == 'hale':
            put(turn(HALE_SKIRT_E[['long', 'late', 'under', 'on'][i % 4]]))
            put(cut(d['BODY'], 0, 48), 0, up)
            sway = s * (-1, -1, 0, 0, 1, 1, 0, 0)[i]                         # arm and Bible go a px with his step, a frame late
            put(d['BOOK'], sway, BOB['hale'][(i - 1) % 4])
            put(d['ARM'], sway, BOB['hale'][(i - 1) % 4], True)
        elif who == 'hollis':
            put(cut(d['BODY'], 0, 51), 0, up)
            if f == 'W' and 'TOOL' in d:                                     # in his near one
                x, y = HAND[SWING[i]]
                put(d['TOOL'], 42 - x - 18, min(0, y - 52 + up))
            put(turn(arms[SWING[i]]), 0, up, True)
        else:
            put(cut(d['BODY'], 44, 49), 0, up)
            put(cut(d['BODY'], 0, 43), s, up)
            put(d['TAIL'], s + (0, 0, -s, -s)[i % 4], up)
            put(turn(arms[SWING[i]]), s, up, True)
        h = s * 2 if who == 'silas' else 0
        put(d['HEAD'], h, up + (who == 'silas'))
        put(d['HAT'], h, up + (who == 'silas'))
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
    return sit(who, f, k) if clip == 'sit' else walk(who, f, k, black) if clip == 'walk' and k else idle(who, f, k, black)


def rgba(who, f, k, clip='walk', funeral=False):
    return C.render(frame(who, f, k, clip, funeral), P.palette(who, funeral))


def install(out=OUT):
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
            text.append('%s facing %s: the sole\'s row by step %s: a px a frame from step 1 to step 5, then in the air' % (who, f, STEP[f]))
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
                    if clip != 'walk' and ys.max() != SOLE or not SOLE - 1 <= ys.max() <= FH - 1:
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
                if len({a[heel] for a in at[:4]}) > 1 or len({a[toe] for a in at[1:5]}) > 1:
                    bad.append('%s %s: the planted foot slides %s' % (who, f, at))
        print('%-7s %d frames a second, %.2f m/s, %s' % (who, FPS[who], FPS[who] * GROUND / 32, ', '.join(
            '%s %d-%d px a frame change' % (f, min(v), max(v)) for f in 'SENW' for v in [[int((walk(who, f, k % 8 + 1) != walk(who, f, k)).sum()) for k in range(1, 9)]])))
    if os.path.isfile(os.path.join(OUT, 'hale.png')):          # the installed sheets are these drawings
        for who in WHO:
            for funeral, tail in ((False, ''), (True, '_black')):
                im = np.array(Image.open(os.path.join(OUT, who + tail + '.png')).convert('RGBA'))
                clips = (('walk', 9), ('idle', 4)) + ((('sit', 4),) if who in SIT else ())
                same = im.shape == (4 * len(clips) * FH, 9 * FW, 4) and all(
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
