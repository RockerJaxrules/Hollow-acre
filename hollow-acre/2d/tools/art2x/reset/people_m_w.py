"""P3, the men's walks: Hale, Hollis and Silas, eight frames in S E N W, and their sheets for the game (?v3=1).

  python3 -I people_m_w.py check            the walks and the sheets: soles, the planted foot, open edges, letters, copies
  python3 -I people_m_w.py install [folder] spr/v3/people/<id>.png and <id>_black.png (rows: walk N W S E, idle N W S E)
  python3 -I people_m_w.py track <folder>   each step's feet laid on the ground's own ruler (a picture and the numbers)
  python3 -I people_m_w.py strip <folder>   the walks as strips, by day and in mourning

HALE is stiff and slow: his coat hides his legs, the Bible never swings, only the shoes and the hem move. HOLLIS rolls: his
shoulders and head go over the planted foot. SILAS stoops: his head and shoulders lead, his arms hang. He leaves the spade
at home: no sheet of his carries it. Stand-ins until the men pass their critics; the player is not in here.

One ground speed, 3 px a frame. Side on a planted foot goes back 3 px a frame, so it keeps its place on the ground. Facing us
or away the sole goes 2 px a frame.
Legs and arms are typed once, facing E. A far leg is the same drawing one step darker (FAR). Facing W a part's outline is
turned round and its light stays on the left (west()): no face, body, book or scarf is made that way.
"""
import os
import sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core as C
import people_m as P
import people_m_g as G
from people_m_g import R

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', '..', 'spr', 'v3', 'people')
WHO = ['hale', 'hollis', 'silas']
FW, FH, SOLE, GROUND = 48, 64, 61, 3
FPS = {'hale': 7, 'hollis': 9, 'silas': 8}                  # frames a second at an even walk
FAR = str.maketrans('NMHZYX', 'MHGYXW')

# ---- the legs, facing E: the eight steps of one leg ------------------------------------------------------------------
# 1 the heel lands, 2 the weight comes on, 3 under him, 4 behind, 5 the heel up, the toe still down, 6-8 through the air
HALE_LEG = [R(t) for t in ("""
56 27 oMMHo
57 27 oMMHo
58 27 oMMHoooo
59 26 oZYYYXXXo
60 26 oZYYXXooo
61 26 oooooo
""", """
56 24 oMMHo
57 24 oMMHo
58 24 oMMHo
59 23 oZYYXXoo
60 23 oZYYYXXXo
61 23 ooooooooo
""", """
56 21 oMMHo
57 21 oMMHo
58 21 oMMHo
59 20 oZYYXXoo
60 20 oZYYYXXXo
61 20 ooooooooo
""", """
56 18 oMMHo
57 18 oMMHo
58 18 oMMHo
59 17 oZYYXXoo
60 17 oZYYYXXXo
61 17 ooooooooo
""", """
56 16 oMMHo
57 15 oMMHo
58 14 oZYYXXo
59 14 oZYYYXXo
60 15 oooZYXXo
61 18 ooooo
""", """
56 16 oMMHo
57 15 oMMHo
58 14 oZYYXXo
59 15 oZYYXXo
60 16 oooooo
""", """
56 20 oMMHo
57 20 oMMHo
58 19 oZYYXXoo
59 19 oZYYYXXXo
60 19 ooooooooo
""", """
56 26 oMMHo
57 26 oMMHoooo
58 25 oZYYYXXXo
59 25 oZYYXXooo
60 25 oooooo
""")]

HOLLIS_LEG = [R(t) for t in ("""
50 20 GNMMMMHHHo
51 21 GNMMMMHHHo
52 22 GNMMMMHHo
53 23 GNMMMMHHo
54 24 GNMMMHHHo
55 25 GNMMMHHo
56 26 GHHHHHGo
57 26 WZYYYYXoooo
58 26 WZYYYYYXXXXo
59 26 WZYYYYYYXXXo
60 26 oZYYYYXXXooo
61 27 oooooooo
""", """
50 20 GNMMMMHHHo
51 21 GNMMMMHHHo
52 22 GNMMMMHHHo
53 23 GNMMMMHHHo
54 23 GNMMMMHHHo
55 24 GNMMMMHHo
56 24 GHHHHHHGo
57 24 WZYYYYXXo
58 24 WZYYYYXXXoo
59 24 WZYYYYYXXXXo
60 24 oZZYYYYYXXXo
61 24 oooooooooooo
""", """
50-52 20 GNMMMMHHHo
53-54 21 GNMMMMHHo
55 21 GNMMMHHHo
56 21 GHHHHHHGo
57 21 WZYYYYXXo
58 21 WZYYYYXXXoo
59 21 WZYYYYYXXXXo
60 21 oZZYYYYYXXXo
61 21 oooooooooooo
""", """
50-51 20 GNMMMMHHHo
52 20 GNMMMMHHo
53-54 19 GNMMMMHHo
55 18 GNMMMHHHo
56 18 GHHHHHHGo
57 18 WZYYYYXXo
58 18 WZYYYYXXXoo
59 18 WZYYYYYXXXXo
60 18 oZZYYYYYXXXo
61 18 oooooooooooo
""", """
50-52 20 GNMMMMHHHo
53 19 GNMMMMHHHo
54 18 GNMMMMHHHo
55 17 GHMMMHHHo
56 16 GHHHHHHGo
57 15 WZYYYYXXo
58 15 WZYYYYYXXo
59 15 oZYYYYYYXXo
60 16 ooooYYYXXXo
61 20 ooooooo
""", """
50 20 GNMMMMHHHo
51-52 20 GNMMMMHHHHo
53 19 GNMMMMHHHo
54 17 GGMMMHHHo
55 15 GGHHHHHGo
56 14 WZYYYYXXo
57 14 WZYYYYXXXo
58 14 oZYYYYYXXXo
59 15 ooZYYYYXXXo
60 17 ooooooooo
""", """
50 20 GNMMMMHHHHo
51 21 GNMMMMHHHHo
52 22 GNMMMMHHHo
53 22 GNMMMHHHo
54 21 GHHHHHHGo
55 21 WZYYYYXXo
56 21 WZYYYYXXXoo
57 21 WZYYYYYXXXXo
58 21 oZZYYYYYXXXo
59 21 oooooooooooo
""", """
50 20 GNMMMMHHHHo
51 22 GNMMMMHHHo
52 23 GNMMMMHHHo
53 24 GNMMMMHHo
54 25 GNMMMHHHo
55 26 GHHHHHGo
56 26 WZYYYYXoooo
57 26 WZYYYYYXXXXo
58 26 WZYYYYYYXXXo
59 26 oZYYYYXXXooo
60 27 oooooooo
""")]

SILAS_LEG = [R(t) for t in ("""
49 20 GNMHo
50 20 GNMHo
51 21 GNMHo
52-53 22 GNMHo
54 23 GNMHo
55 24 GNMHo
56 25 GNMHo
57 26 GHHGo
58 26 oZYXXooo
59 25 oxYYXXXXvo
60 25 oyxxYXXooo
61 25 ooooooo
""", """
49 20 GNMHo
50 20 GNMHo
51 21 GNMHo
52 22 GNMHo
53-55 23 GNMHo
56 23 GNHHo
57 23 GHHGo
58 23 oZYXXo
59 23 oxYXXXoo
60 22 oyxxYXXXvo
61 22 oooooooooo
""", """
49-55 20 GNMHo
56 20 GNHHo
57 20 GHHGo
58 20 oZYXXo
59 20 oxYXXXoo
60 19 oyxxYXXXvo
61 19 oooooooooo
""", """
49-51 20 GNMHo
52-53 19 GNMHo
54-55 18 GNMHo
56 17 GNHHo
57 17 GHHGo
58 17 oZYXXo
59 17 oxYXXXoo
60 16 oyxxYXXXvo
61 16 oooooooooo
""", """
49-52 20 GNMHo
53 19 GNMHo
54 18 GNMHo
55 17 GNHoo
56 15 GGHGo
57 14 oZYYXXo
58 13 oxYYYXXo
59 13 oyxYYXXXo
60 14 oooxYXXvo
61 17 oooooo
""", """
49-50 20 GNMHo
51-52 21 GNMHo
53 20 GNMHo
54 18 GoNMHo
55 16 GoHHooo
56 14 ooYXXo
57 13 oxYYXXo
58 13 oyxYYXXo
59 14 ooyxYXXo
60 16 oooooo
""", """
49-50 20 GNMHo
51 21 GNMHo
52-53 22 GNMHo
54 21 GNHHo
55 20 GHHGo
56 20 oZYXXo
57 20 oxYXXXoo
58 19 oyxxYXXXvo
59 19 oooooooooo
""", """
49-50 20 GNMHo
51 21 GNMHo
52 22 GNMHo
53 23 GNMHo
54 24 GNMHo
55 24 GNHHo
56 25 GHHGo
57 25 oZYXXooo
58 24 oxYYXXXXvo
59 24 oyxxYXXooo
60 24 ooooooo
""")]

# Hale's coat below the belt, facing E: at the longest step, a frame later, and under him (the hem follows the legs)
HALE_SKIRT_E = {'long': R("""
49-50 17 oqnnnnnnnmmmmlo
51 16 lqqnnnnnnnmmmmmlo
52 16 lqnnmnnnnnnmmmmmlo
53 15 lqqnnmnnnnnnmmmmmlo
54 15 lqnnnmmnnnmnnmmmmmlo
55 14 lqqnnnmnnnnmnnnmmmmlo
56 14 olmmmmmmmmmmmlllllllo
57 14 ooooooooooooooooooooo
"""), 'late': R("""
49-50 17 oqnnnnnnnmmmmlo
51 16 lqqnnnnnnnmmmmmlo
52 16 lqnnmnnnnnnmmmmlo
53 16 lqnnmnnnmnnmmmmmlo
54 15 lqqnnmmnnmnnnmmmmlo
55 15 lqnnnnmnnnmnnmmmmlo
56 15 olmmmmmmmmmmlllllllo
57 15 oooooooooooooooooooo
"""), 'under': R("""
49-50 17 oqnnnnnnnmmmmlo
51 16 lqqnnnnnnnmmmmmlo
52 16 lqnnnmnnnnnmmmmlo
53 16 lqnnnmnnnnnmmmmlo
54 16 lqnnnmmnnmnnmmmlo
55 16 lqnnnnmnnnmnmmmlo
56 16 olmmmmmmmmmlllllo
57 16 ooooooooooooooooo
"""), 'on': R("""
49-50 17 oqnnnnnnnmmmmlo
51 16 lqqnnnnnnnmmmmmlo
52 16 lqnnmnnnnnnmmmmlo
53 16 lqnnmnnnnmnnmmmmlo
54 16 lqnnmmnnnmnnnmmmlo
55 16 lqnnnmnnnnmnnnmmmlo
56 16 olmmmmmmmmmmllllllo
57 16 ooooooooooooooooooo
""")}
# facing us and away: the knee that comes forward lights its side of the coat
HALE_SKIRT_S = {'L': R("""
49 17 lqqnnnnlnnnmml
50 17 oqqnnnnlnnnmmo
51 16 lqqqnnnnlnnnmmlo
52 16 lqqnnnnnlnmnmmlo
53 16 lqqnnnnnllnmmmlo
54 16 lqqnnnnnmlnmmmlo
55 16 lqqnnnnnmlnmmmlo
56 16 olmmnnnmmllmmllo
57 16 oooooooooooooooo
"""), 'R': R("""
49 17 lqnnmnnlnnnnml
50 17 oqnnmnnlqnnnmo
51 16 lqnnnmnnlqnnnmlo
52 16 lqnnmmnlqqnnnmlo
53 16 lqnmmmnlqnnnnmlo
54 16 lqnmmmllqnnnnmlo
55 16 lqnmmmllqnnnnmlo
56 16 olmmmmllmmnnmmlo
57 16 oooooooooooooooo
"""), '0': R("""
49 17 lqnnnnnlnnnmml
50 17 oqnnnnnlnnnmmo
51 16 lqqnnnnnlnnnmmlo
52 16 lqnnmnnnlnmnmmlo
53 16 lqnnmnnnlnmmnmlo
54 16 lqnnmmnnlnnmnmlo
55 16 lqnnnmnnlnnmmmlo
56 16 olmmmmmmllmmlllo
57 16 oooooooooooooooo
""")}

# ---- the feet and legs, facing us and away (the sole on row 61; moved up and down by the step) --------------------------
FOOT = {
    'hale': {'L': R("52-57 17 oMMHHo\n58 17 oMMHHo\n59 17 oZYYXo\n60 16 oZYYYXo\n61 16 ooooooo"),
             'R': R("52-57 25 oHHGGo\n58 25 oHHGGo\n59 25 oYXXWo\n60 25 oYXXXWo\n61 25 ooooooo")},
    'hollis': {'L': R("56 16 oHHHHHHGo\n57-58 15 WZYYYYXXo\n59 14 WZYYYYYXXo\n60 14 oZZYYYYXXo\n61 14 oooooooooo"),
               'R': R("56 24 oHHHHHGGo\n57-58 25 oXYYXXXWo\n59 25 oXYYXXXXWo\n60 25 oYYYXXXXWo\n61 25 oooooooooo")},
    'silas': {'L': R("57 18 GHHGo\n58 17 oZYXXo\n59 17 oxZYXXo\n60 16 oxyyxYxo\n61 16 oooooooo"),
              'R': R("57 25 oHGGo\n58 25 oYXXWo\n59 25 oYXXWvo\n60 25 oxxYxvvo\n61 25 oooooooo")},
}
LEG = {
    'hollis': {'S': {'L': R("51 15 GNNMMMMHHo\n52 15 GNNMGGMHHo\n53 15 GNNGGGHHHo\n54 16 GNMMGMHHo\n55-58 16 GNMMMMHHo"),
                     'R': R("51 24 oHHHruttso\n52 24 oHMHrutsro\n53 24 oHMHrutsro\n54 24 oHMHHrtro\n55 24 oHMHHrrGo\n56-58 24 oHMHHHGGo")},
               'N': {'L': R("51 15 GNNrttrMHo\n52 15 GNNrutrHHo\n53 16 GNrtrMHHo\n54 16 GNMrrMHHo\n55-58 16 GNMMMMHHo"),
                     'R': R("51 24 oHHHHHHGGo\n52 24 oHMHHHHGGo\n53-58 24 oHMHHHGGo")}},
    'silas': {'S': {'L': R("49-51 18 GNMHo\n52 18 GMMHo\n53-60 18 GNMHo"), 'R': R("49-51 25 oMHGo\n52 25 oHHGo\n53-60 25 oMHGo")}},
}
LEG['silas']['N'] = LEG['silas']['S']
# the sole's row by step: facing us the planted foot comes back up the screen, facing away it comes down
STEP = {'S': [63, 62, 60, 58, 57, 56, 58, 61], 'N': [57, 58, 60, 62, 63, 61, 58, 56]}

# ---- the arms ------------------------------------------------------------------------------------------------------------
HOLLIS_SIDE = {n: R("39 19 lqqqmml\n40-41 18 lqqqqmml\n" + t) for n, t in {
    'back2': """42 16 lmmmqqqo
43 14 ommmqqqo
44 12 oommmqqqo
45 11 oqqqmmmo
46 10 oqqqmmo
47 9 oqqmmoo
48 8 o44332o
49 8 o43322o
50 8 o33221o
51 9 ooooo
""", 'back1': """42 17 lmmmqqqo
43 16 ommmqqqo
44 15 ommmqqqo
45 14 oqqqmmmo
46 14 oqqqmmo
47 13 oqqqmmo
48 13 ooooooo
49 12 o44332o
50 12 o43322o
51 12 o33221o
52 13 ooooo
""", 'mid': """42 18 lmmmqqqo
43-44 18 ommmqqqo
45-46 18 oqqqmmmo
47 19 oqqqmmo
48 19 ooooooo
49 19 o44332o
50 19 o43322o
51 19 o33221o
52 20 ooooo
""", 'fwd1': """42 18 lmmmqqqo
43 19 ommmqqqo
44 20 ommmqqqo
45 21 oqqqmmmo
46 22 oqqqmmo
47 23 oqqqmmo
48 24 oooooo
49 24 o44332o
50 25 o43322o
51 25 o33221o
52 26 ooooo
""", 'fwd2': """42 19 lmmmqqqo
43 20 ommmqqqo
44 21 ommmqqqo
45 23 oqqqmmo
46 25 oqqqmmo
47 26 ooqqmoo
48 28 o44332o
49 28 o43322o
50 28 o33221o
51 29 ooooo
"""}.items()}
HOLLIS_SIDE['far'] = R("""
43 32 ooo
44 32 llnoo
45 32 lllnno
46 33 llnnno
47 34 ooooooo
48 35 o3322o
49 35 o3221o
50 36 oooo
""")
SILAS_SIDE = {n: R("41 19 lqqnnl\n42 18 lqqnnml\n" + t) for n, t in {
    'back2': """43 16 lqqnnml
44 14 lqqnnml
45 12 ooqnnl
46 11 lqqnml
47 10 olllo
48 9 o433o
49 8 o4321o
50 8 o221o
51 9 ooo
""", 'back1': """43 17 lqqnnml
44 16 lqqnnml
45 15 lqqnml
46 14 lqqnml
47 14 lqnnml
48 14 olllo
49 13 o433o
50 12 o4321o
51 13 o221o
52 14 ooo
""", 'mid': """43-45 18 lqqnnml
46 19 lqqnml
47 19 lqnnml
48 20 olllo
49 20 o433o
50 20 o4321o
51 21 o221o
52 22 ooo
""", 'fwd1': """43 19 lqqnnml
44 20 lqqnnml
45 21 lqqnml
46 22 lqqnml
47 23 lqnnml
48 24 olllo
49 25 o433o
50 25 o4321o
51 26 o221o
52 27 ooo
""", 'fwd2': """43 20 lqqnnml
44 21 lqqnnml
45 23 lqqnml
46 25 lqnnml
47 27 olllo
48 28 o433o
49 28 o4321o
50 29 o221o
51 30 ooo
"""}.items()}
SILAS_SIDE['far'] = R("""
43 30 ooo
44 30 lmlo
45 30 lmmlo
46 31 ommlo
47 32 olllo
48 33 o332o
49 33 o3221o
50 34 o21o
51 35 oo
""")
HOLLIS_RAG_W = R("49 28 ruutro\n50-51 28 ruttso\n52 27 oruttro\n53 27 orutro\n54 27 ortro\n55 28 ooo")      # hung from his pocket, clear of the legs
# facing us: the arm that comes toward us is long and low, the one that goes back short and high. From behind the other way
HOLLIS_FRONT = {'L': {'fwd': R("""
39 10 oqqmm
40 9 oqqqmm
41 9 oqqqmmo
42-43 9 lmmmqqo
44 10 lmmmqqo
45 10 oqqqmmo
46-47 11 oqqqmmo
48 11 ooooooo
49 11 o44332o
50 11 o43322o
51 11 o43321o
52 12 o3321o
53 13 oooo
"""), 'mid': R("""
39 10 oqqmm
40 9 oqqqmm
41 8 oqqqmmo
42-44 8 lmmmqqo
45-47 8 oqqqmmo
48 9 oooooo
49 8 o44322o
50 8 o43321o
51 8 o33221o
52 9 ooooo
"""), 'back': R("""
39 10 oqqmm
40 9 oqqqmm
41 8 oqqqmmo
42 8 lmmmqqo
43 7 lmmmqqo
44-45 7 oqqqmmo
46 8 oooooo
47 8 o3322o
48 8 o3221o
49 9 oooo
""")}, 'R': {'fwd': R("""
39 33 llnno
40 33 lllnno
41 32 olllnno
42-43 32 onnnllo
44 31 onnnllo
45 31 ollnnno
46-47 30 ollnnno
48 30 ooooooo
49 30 o44322o
50 30 o43321o
51 30 o33211o
52 30 o3221o
53 31 oooo
"""), 'mid': R("""
39 33 llnno
40 33 lllnno
41 33 olllnno
42-44 33 onnnllo
45-47 33 ollnnno
48 33 oooooo
49 33 o43321o
50 33 o33211o
51 33 o22211o
52 34 ooooo
"""), 'back': R("""
39 33 llnno
40 33 lllnno
41 33 olllnno
42 33 onnnllo
43 34 onnnllo
44-45 34 ollnnno
46 34 oooooo
47 34 o3221o
48 34 o2211o
49 35 oooo
""")}}
SILAS_FRONT = {'L': {'fwd': R("""
41 15 o
42 14 oq
43-45 13 lqnl
46 13 lqnlo
47 14 lqnlo
48 14 lqnmo
49 15 olllo
50 15 o433o
51 14 o4332o
52 14 o3322o
53 15 o22o
54 16 oo
"""), 'mid': R("""
41 15 o
42 14 oq
43-45 13 lqnl
46-47 12 lqnlo
48 12 lqnmo
49 12 ollo
50 11 o433o
51 11 o332o
52 12 o22o
53 13 oo
"""), 'back': R("""
41 15 o
42 14 oq
43-44 13 lqnl
45-46 12 lqnlo
47 12 lnnmo
48 12 olllo
49 12 o332o
50 12 o221o
51 13 ooo
""")}, 'R': {'fwd': R("""
41 32 o
42 32 mo
43-45 31 lmmo
46 30 olmmo
47 29 olmmo
48 29 olmmo
49 28 olllo
50 28 o433o
51 28 o4332o
52 28 o3322o
53 29 o22o
54 30 oo
"""), 'mid': R("""
41 32 o
42 32 mo
43-45 31 lmmo
46-48 31 ommlo
49 32 ollo
50 32 o332o
51 32 o3221o
52 33 o21o
53 33 oo
"""), 'back': R("""
41 32 o
42 32 mo
43-44 31 lmmo
45-47 31 ommlo
48 31 olllo
49 31 o322o
50 31 o221o
51 32 ooo
""")}}
SILAS_TAIL = {'S': R("41 26 ottso\n42 26 ottso\n43 26 osrro\n44 26 ottso\n45 26 osrro\n46 26 ooooo"),
              'E': R("40 27 ottso\n41 27 ottso\n42 27 osrro\n43 27 ottso\n44 27 osrro\n45 27 ooooo"),
              'W': R("40 17 ottso\n41 17 ottso\n42 17 osrro\n43 17 ottso\n44 17 osrro\n45 17 ooooo")}


# ---- putting a step together -------------------------------------------------------------------------------------------
LIT = set('GWlq1')


def west(part, light=True):
    """a part typed facing E, turned to face W (x' = 48 - x): the outline is turned round, the colours inside keep their order,
    so the light still falls from the left"""
    x0, y0, rows = part
    out = []
    for r in rows:
        r = '.' * x0 + r
        r = r + '.' * (FW + 1 - len(r))
        new, x = ['.'] * (FW + 1), 0
        while x < len(r):
            if r[x] == '.':
                x += 1
                continue
            e = x
            while e < len(r) and r[e] != '.':
                e += 1
            run = r[x:e]
            edge = [c == 'o' or (i == 0 and c in LIT) or (i == len(run) - 1 and c == 'l') for i, c in enumerate(run)]
            fill = [c for c, o in zip(run, edge) if not o]
            back = edge[::-1]
            back[0] = back[-1] = True
            while len(fill) > back.count(False):             # an open side stays open
                back[back.index(True)] = False
            fill += fill[-1:] * (back.count(False) - len(fill))
            it = iter(fill)
            turned = ['o' if o else next(it) for o in back]
            if run[0] in LIT and turned[1:2] != ['o']:
                turned[0] = run[0]
            if run[-1] == 'l' and turned[-2:-1] != ['o']:
                turned[-1] = 'l'
            new[48 - (e - 1):48 - x + 1] = turned
            x = e
        out.append(''.join(new[:FW]))
    return 0, y0, out


def cut(part, a, b):
    x, y, rows = part
    a, b = max(a, y), min(b, y + len(rows) - 1)
    return x, a, rows[a - y:b - y + 1]


def far(part):
    x, y, rows = part
    return x, y, [r.translate(FAR) for r in rows]


def parts(who, f):
    d = dict(P.parts(who, f))
    if who == 'silas':                                        # no spade: his arm hangs
        d.pop('TOOL', None)
        if f == 'W':
            d['ARMS'] = west(SILAS_SIDE['mid'])
            d = {k: d[k] for k in ('BODY', 'ARMS', 'HEAD', 'HAT')}
            d = dict([('BODY', d['BODY']), ('TAIL', SILAS_TAIL['W']), ('ARMS', d['ARMS']), ('HEAD', d['HEAD']), ('HAT', d['HAT'])])
    return d


def idle(who, f, k):
    """0 rest, 1 and 2 a breath, 3 the blink"""
    out = []
    for name, (x, y, rows) in parts(who, f).items():
        out += [(rows, x, y + 1), (rows[:3], x, y)] if name == 'ARMS' and k in (1, 2) else [(rows, x, y)]
    if k == 3 and f in G.BLINK[who]:
        x, y, rows = G.BLINK[who][f]
        out.append((rows, x, y))
    return C.compose(out)


BOB = {'hale': [0, 1, 1, 0], 'hollis': [0, 1, 0, -1], 'silas': [0, 1, 0, -1]}
SWING = ['back2', 'back1', 'mid', 'fwd1', 'fwd2', 'fwd1', 'mid', 'back1']       # the near arm, while the near leg goes 1-8
FRONT = ['back', 'back', 'mid', 'fwd', 'fwd', 'fwd', 'mid', 'back']             # his right arm facing us, while his right leg goes 1-8
ROLL = [0, -1, -2, -1, 0, 1, 2, 1]                                              # Hollis: head and shoulders over the planted foot
HIPS = [0, -1, -1, 0, 0, 1, 1, 0]


def walk(who, f, k):
    """step k (1-8)"""
    i, L, d = k - 1, [], parts(who, f)
    up = BOB[who][i % 4]

    def put(part, dx=0, dy=0):
        x, y, rows = part
        if rows:
            L.append((rows, x + dx, y + dy))
    side = f in 'EW'
    turn = west if f == 'W' else (lambda p: p)
    s = -1 if f == 'W' else 1                                 # forward
    if side:
        legs = {'hale': HALE_LEG, 'hollis': HOLLIS_LEG, 'silas': SILAS_LEG}[who]
        arms = {'hollis': HOLLIS_SIDE, 'silas': SILAS_SIDE}.get(who)
        lean = 1 if who == 'silas' else 0
        if arms and i in (0, 1, 7):
            put(turn(arms['far']), s * lean + (0 if i == 0 else -s), up)
        put(turn(far(legs[(i + 4) % 8])))
        if who == 'hollis':
            put((18, 52, ['o' * 15]) if f == 'E' else (16, 52, ['o' * 15]), 0, up)
        put(turn(legs[i]))
        if who == 'hale':
            put(turn(HALE_SKIRT_E[['long', 'late', 'under', 'on'][i % 4]]))
            put(cut(d['BODY'], 0, 48), 0, up)
            put(d['ARMS'], 0, up)
        elif who == 'hollis':
            put(cut(d['BODY'], 0, 51), 0, up)
            if f == 'W':
                put(HOLLIS_RAG_W, 0, up)
            put(turn(arms[SWING[i]]), 0, up)
        else:
            put(cut(d['BODY'], 44, 49), 0, up)
            put(cut(d['BODY'], 0, 43), s, up)
            put(SILAS_TAIL[f], s + (0, 0, -s, -s)[i % 4], up)
            put(turn(arms[SWING[i]]), s, up)
        h = s * 2 if who == 'silas' else 0
        put(d['HEAD'], h, up + (who == 'silas'))
        put(d['HAT'], h, up + (who == 'silas'))
        return C.compose(L)
    foot, step = FOOT[who], STEP[f]
    sole = {'L': step[i], 'R': step[(i + 4) % 8]}
    for q in sorted('LR', key=lambda q: sole[q]):             # the leg that is nearer to us last
        dy = sole[q] - SOLE
        if who != 'hale':
            put(cut(LEG[who][f][q], 0, foot[q][1] + dy - 1))
        put(foot[q], 0, dy)
    top = who == 'silas'
    if who == 'hale':
        knee = {'S': ['L', 'L', '0', 'R', 'R', 'R', '0', 'L'], 'N': ['R', 'R', '0', 'L', 'L', 'L', '0', 'R']}[f][i]
        put(HALE_SKIRT_S[knee])
        put(cut(d['BODY'], 0, 48), 0, up)
        put(d['ARMS'], 0, up)
        put(d['HEAD'], 0, up)
        put(d['HAT'], 0, up)
        return C.compose(L)
    front = {'hollis': HOLLIS_FRONT, 'silas': SILAS_FRONT}[who]
    # his arms go against his legs. From behind, the arm that goes back is the one that comes toward us
    a = {'L': FRONT[i], 'R': FRONT[(i + 4) % 8]}
    if f == 'N':
        a = {q: {'back': 'fwd', 'fwd': 'back', 'mid': 'mid'}[v] for q, v in a.items()}
    sh, hp = (ROLL[i], HIPS[i]) if who == 'hollis' else ((0, 0, 0, 0, 0, 0, 0, 0)[i], 0)
    arms = lambda: [put(front[q][a[q]], sh, up) for q in 'LR']
    if f == 'N':
        arms()
    put(cut(d['BODY'], 44, 51 if who == 'hollis' else 49), hp, up)
    put(cut(d['BODY'], 0, 43), sh, up)
    if who == 'silas' and f == 'S':
        put(SILAS_TAIL['S'], (0, 0, 1, 1, 0, 0, -1, -1)[i], up)
    if f == 'S':
        arms()
    put(d['HEAD'], sh, up + top)
    put(d['HAT'], sh, up + top)
    return C.compose(L)


def frame(who, f, k, clip='walk'):
    return walk(who, f, k) if clip == 'walk' and k else idle(who, f, k)


def rgba(who, f, k, clip='walk', funeral=False):
    return C.render(frame(who, f, k, clip), P.palette(who, funeral))


def install(out=OUT):
    os.makedirs(out, exist_ok=True)
    for who in WHO:
        for funeral, tail in ((False, ''), (True, '_black')):
            im = Image.new('RGBA', (9 * FW, 8 * FH), (0, 0, 0, 0))
            for r, f in enumerate('NWSE'):
                for k in range(9):
                    im.paste(Image.fromarray(rgba(who, f, k, 'walk', funeral)), (k * FW, r * FH))
                for k in range(4):
                    im.paste(Image.fromarray(rgba(who, f, k, 'idle', funeral)), (k * FW, (4 + r) * FH))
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
        im.resize((im.width * 3, im.height * 3), Image.NEAREST).save(os.path.join(out, 'walk_%s_3x.png' % who))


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
            text.append('%s facing %s: the sole\'s row by step %s, 2 px a frame on the ground' % (who, f, STEP[f]))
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
            for clip, n in (('idle', 4), ('walk', 9)):
                for k in range(n):
                    ch = frame(who, f, k, clip)
                    tag = '%s %s %s %d' % (who, f, clip, k)
                    for funeral in (False, True):
                        miss = set(ch.ravel()) - set(P.palette(who, funeral)) - {'.'}
                        if miss:
                            bad.append('%s: letters with no colour %s' % (tag, miss))
                    e = C.lint(ch, edge_ok=C.EDGE_OK | set('5I'))
                    if e:
                        bad.append('%s: open to the outside %s' % (tag, [t[1:] for t in e][:6]))
                    ys, xs = np.nonzero(ch != '.')
                    if clip == 'idle' and ys.max() != SOLE or not SOLE - 1 <= ys.max() <= FH - 1:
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
                    x, y, rows = (west if f == 'W' else (lambda p: p))(legs[i])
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
                same = im.shape == (8 * FH, 9 * FW, 4) and all(
                    (im[r * FH:(r + 1) * FH, k * FW:(k + 1) * FW] == rgba(who, f, k, clip, funeral)).all()
                    for q, (clip, n) in enumerate((('walk', 9), ('idle', 4))) for r, f in enumerate('NWSE', 4 * q) for k in range(n))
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
