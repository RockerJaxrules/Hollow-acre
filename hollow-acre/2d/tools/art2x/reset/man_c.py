"""man_c.py: HIM, the man, as pixels, at rest in all four facings: cropped brown hair, a full short beard, an oxblood work jacket
with a small sheepskin collar, faded jeans, brown boots. Grids only; people_m.py composes, checks and sheets him.

Head option C of the concept round (concepts_man_head.py, judge/man_head_concepts_r1) with its grin closed; round 1 is
7ef23b4d and 00d7e40f. Round 2 (critics r1, BLOCKING in both: the wide fleece collar with its cool flecks read as a torn white
shirt, and the jacket under it as a leather harness or an apron): the whole body is typed here, no longer the parked one:
  - the collar is a shawl round the neck, 19 px across at its widest between shoulders of 29 (round 1's fleece ran the whole
    29), its lower edge one curve, its shade warm; brown leather covers both shoulders and both arms;
  - his own stance: square and tired, both arms hanging, both feet flat (the hip-shot pose was hers);
  - side on the near arm hangs in front of the thigh, its hand ringed, so the forearm is apart from the body;
  - the back of the head (a polished dome with a hook of a whorl): short strokes, darker sides, a nape faded in two notches.
Rows of runs (people_m_g.R): a frame row, then pairs of (frame column, letters); '|' starts a margin note. The light is top
left in every facing; where a pale thing meets the light its outline is its own deep step (r, B, 1), not the dark brown."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core as C
from people_m_g import R

T = C.T
PAL = dict(C.PAL['m'])
PAL.update({
    '6': C.mix(T('hair', 'auburn', 2), T('hair', 'brown', 2), 0.55),     # the beard, a step redder and darker than his hair
    '5': C.mix(T('hair', 'auburn', 1), T('hair', 'brown', 1), 0.6),
    'r': C.mix(T('cloth', 'tan', 2), T('cloth', 'brown', 2), 0.4),       # the sheepskin, warm all the way down: its cool shade
    's': C.mix(T('cloth', 'tan', 3), T('cloth', 'tan', 4), 0.4),         # read as torn white cloth
    't': C.mix(T('cloth', 'tan', 4), T('cloth', 'white', 4), 0.55),
    'u': C.mix(T('cloth', 'tan', 5), T('cloth', 'white', 5), 0.6),
})

# ---- heads --------------------------------------------------------------------------------------------------------
HEAD_S = R("""
15 21 oooo
16 18 BBBoEEDooooo
17 17 oBEEDEDDDDDDDo
18 16 oDEEDDDEDDDDDDDBo
19 15 oDEEDDEDDDDDDDDCBBo
20 14 BDDDDDBBDDDDDDDDCCBBo
21 14 BDDDBBBBBBDBBBBBBCBBo
22 14 BCDB3333BBBB33333BCBo
23 14 BCB333333333333333CBo
24 14 BCB333333333333332CBo
25 14 BCB3BBBBB333BBBBB2CBo       | level brows, 5 px
26 13 o1B33333333333333332B2o
27 12 132B33oooo33333oooo32B22o
28 12 132B32wgiw34333wjiw22B21o       | one glint, the other eye dimmed: tired
29 12 132532wiiw24332wiiw25521o
30 13 o155322223432222222551o       | bags under both eyes; a straight nose, its shaded side
31 14 55553333332233332555o         | the cheeks' skin runs lower at the sides than under the nose
32 14 555333366655553332555o         | the moustache: 7 px under the nose
33 14 55536666655555555555o         | then the width of the cheeks, its foot level
34 15 55566655%%%5665555o         | the closed lip under it, 3 px
35 15 o55655555555555555o
36 16 oo5666666666655oo
37 18 ooooooooooooo
""")
HEAD_E = R("""
16 20 BBBBooooo
17 18 oBEEDDEDDDDoo
18 17 oDEDDEDDDDDDDDo
19 16 oDDEDDDDDDDDDDDo
20 15 BDDDDDEDDDDDDDBBo
21 15 BBDDDDDDDDDBBBB3o
22 15 BBDDDDDDDDBBB3333o
23 15 BBDDDDDDDB3333333o
24 15 BBBDDDDDDB3333333o
25 16 BBDDDDDB333BBBBBo
26 16 BBBDDDBD33333333o
27 16 oBBD33D33333ooo3o
28 17 oBB32353333wgi3o
29 17 oB332553333wii33o
30 18 o333555333222333o
31 18 oo3355553333322o
32 19 oo555533366555o         | the moustache slants down from the nose, skin behind it
33 20 o556633666555o
34 20 o5566666555%%o         | the closed lip, 2 px
35 20 o556666665555o
36 21 oo5555555555o
37 23 oooooooooo
""")
HEAD_N = R("""
15 21 oooo
16 18 BBBoEDDooooo
17 17 oBEDDEDDDDDDDo
18 16 oDEEDDEDDDDCDDCBo
19 15 oDEDDEDDDCDDDCDCCBo        | cropped: short strokes, two and three px, in staggered columns
20 14 BDDEDDEDCDDCDDDCDCCBo
21 14 BDCDDDDDCDDCDDCDCCCBo
22 14 BDCDDCDDDDDDCDCDDCBBo
23 14 BCDDCDDCDDCDDDCCDCBBo
24 14 BCDDCDDCDDCDCDCCCCBBo
25 14 BCCDDDDCDDDDCDDCCBBBo
26 13 oBCCDCDDDCDDCDCCCBBBB1o
27 12 133BCDCDDCDCDCDCCCBBB222o
28 12 132BCCCDDCDCDCCCCBBBB221o
29 12 132oBCCCDCCCDCCCBBBBBo21o
30 13 oo5BCCCCCCBCCCCCBBBB55oo
31 14 o5533BCBCCBCBCB22255o      | the nape fades in two notched steps
32 14 o5533BB3BB2BB2222155o
33 15 o53333332222222155o
34 15 o53332222222211155o
""")
HEAD_W = R("""
16 20 BBBBBoooo
17 18 oBEEDDDDDDBoo
18 17 oEEDDEDDDDDDBBo
19 17 oDEDDEDDDDDDDBBo
20 16 oDDDDEDDDDDDDDBBBo
21 16 13BBBDDDDDDDDDDBBo
22 16 13333BBBDDDDDDDBBo
23 16 14433333BDDDDDDBBo
24 16 14433333BDDDDDDBBo
25 16 1BBBBB333BDDDDDBo
26 16 143333333DBDDDBBo
27 16 13ooo33333D33DBBo
28 16 13giw33335323BBo
29 15 133iiw333355233Bo
30 14 1433222333555322o
31 15 o2233333555533oo
32 15 o666553335555oo
33 16 o66655335555o
34 15 o%%5666666555o
35 15 o666665555555o
36 15 o5555555555oo
37 16 oooooooooo
""")

# ---- bodies: the jacket, the shirt's tail, the jeans, the boots ------------------------------------------------------
BODY_S = R("""
39 14 oo 33 oo
40 16 oqqqnnnnnnnnnmmmo
41-42 16 lqqqnnnnlnnnmmmml
43 16 lqqnnnnnlnnnnmmml
44 16 lqqnnmnnlnnmnmmml
45 17 oqqnnmnlnnmnmmo
46 17 oqqnmnnlnnmnmmo
47 17 oqllllnlnllllmo             | the pocket welts
48 17 oqqnnnnlnnnmmmo
49 17 oqnnnnnlnnnmmlo
50 17 olllllllllllllo
51 17 oRTTTTTTRTTRRQo            | the teal shirt's tail: his accent, a row under the jacket in all four facings
52 17 GNMMMMHoMMHHHGo            | both feet flat, a px apart
53 17 GNMMMHHoMMHHHGo
54 17 GNNMMHHoMMHHGGo
55 17 GNMMMHo 25 oMMHHGo
56 17 GMMHMHo 25 oMHHHGo
57 17 GHMMHGo 25 oHHHGGo
58 16 WZYYYXXo 25 oYYXXXWo
59 16 WZYYXXXo 25 oYXXXXWo
60 15 oZZYYYXXo 25 oYYXXXXWo
61 15 ooooooooo 25 ooooooooo
""")
BODY_N = R("""
39 14 oo 33 oo
40 16 oqqqnnnnnnnnnmmmo
41-42 16 lqqqnnnnnnnnmmmml
43 16 lqqnnnnnnnnnnmmml
44 17 oqqnnmnnnnmnmmo
45 17 oqqnnnmnnmnnmmo             | two folds from the shoulder blades to the waist
46 17 oqqnnnnmnnnnmmo
47 17 oqnnnnnnnnnnmlo
48 17 olllllllllllllo             | the waistband
49 17 oqnmnnmnnmnnmlo
50 17 olllllllllllllo
51 17 oRTTTTTTTTTRRQo
52 17 GNMMMMHoMMHHHGo
53 17 GNMMMHHoMMHHHGo
54 17 GNNMMHHoMMHHGGo
55 17 GNMMMHo 25 oMMHHGo
56 17 GMMHMHo 25 oMHHHGo
57 17 GHMMHGo 25 oHHHGGo
58 16 WZYYYXXo 25 oYYXXXWo
59 16 WZYYXXXo 25 oYXXXXWo
60 15 oZZYYYXXo 25 oYYXXXXWo
61 15 ooooooooo 25 ooooooooo
""")
COLLAR_S = R("""
36 16 ruu 30 tso
37 15 ruutt 28 ttsso
38 15 ruttttTTTTTRRttssso
39 15 rutttttTTTTRtttssso          | the shirt in one V, the lapels rolled either side of it
40 15 rsttttttTTRttttssso
41 16 rrsttttttTttttssso
42 17 rrsssttttttssssoo
43 19 orrssssssssoo
44 21 ooooooooo
""")
COLLAR_N = R("""
35 17 rruuttttttttoo
36 16 ruuttttttttttssoo
37 15 ruutttttttttttttsso
38 15 ruttttttttttttttsso
39 15 rsttttttttttttsssso
40 16 rrssttttttttssssoo
41 18 orrsssssssssoo
42 20 oooooooooo
""")
ARMS_S = ARMS_N = R("""
39 13 oo 34 oo
40 12 oqqn 33 nmmo
41 11 oqqnl 33 lnnmo
42 11 lqqnl 33 lnnmmo
43 10 lqqnml 33 lnnmmo
44 10 lqqnml 33 lnnmmo
45 10 lqnnmo 33 onnmlo
46 10 lqnmmo 33 onmmlo
47 10 lqnnmo 33 onnmlo
48 11 oqnmo 33 onmmo
49 11 olllo 33 ollllo
50 11 1433o 33 o3221o
51 11 1432o 33 o3221o
52 12 132o 33 o211o
53 13 oo 34 ooo
""")
BODY_E = R("""
40 16 oqqnnnnnnnnmmmlo
41-43 16 lqnnnnnnnnnmmmlo
44 17 lqnnnnnnnnmmmlo
45-47 17 lqnnnnnnnmmmmlo
48-49 17 lqnnnnnnnmmmllo
50 17 olllllllllllllo
51 17 oRTTTTTTTRRRRQo
52-53 18 GNMMMMMMMHHGo
54 18 GNMMMMMHHoHGo
55 18 GNNMMMHoHHGGo
56 18 GNMMMMHoHHGGo
57 18 GMMMHHGoHGGGo
58 17 WZYYYXXXoXXWWo
59 17 WZYYYYXXXoXXXWoo
60 17 oZYYYYYXXXoXXXXWo
61 17 ooooooooooooooooo
""")
COLLAR_E = R("""
33 17 rrr
34 16 ruuto
35 15 ruutttto
36 15 ruttttttt
37 15 rsttttttttttttto
38 16 rsstttttttttttto
39 17 rrssstttttttsso
40 19 rrrsssttttso
41 22 oooosssso
42 26 oooo
""")
ARMS_E = R("""
41 19 lqqqnnl
42 19 lqqnnnl
43 19 lqqnnml
44-46 18 lqqnnml
47 19 lqqnnml
48 20 lqqnnml
49 21 olllllo
50 22 143322o            | the hand ringed, in front of the thigh
51 22 143321o
52 23 o3221o
53 24 oooo
""")
BODY_W = R("""
40 17 lqqqnnnnnnnmmmlo
41-43 17 lqqnnnnnnnnmmmlo
44 17 lqqnnnnnnnmmmlo
45-47 17 lqqqnnnnnnmmmlo
48-49 17 lqqnnnnnnnmmmlo
50 17 olllllllllllllo
51 17 oUTTTTTTRRRRRQo
52-53 18 GNMMMMMMMHHGo
54 18 GMHoNMMMMMHGo
55-56 18 oMHGoNMMMMHGo
57 18 oHGGoMMMMHHGo
58 18 oYXXWoZYYYXXWo
59 16 ooYXXWoZYYYXXXWo
60 15 oYYXXWoZYYYYXXXWo
61 15 ooooooooooooooooo
""")
COLLAR_W = R("""
33 29 ooo
34 28 ottso
35 27 ttttsso
36 25 ttttttsso
37 18 ruutttttttttttso
38 17 ruuttttttttttsso
39 17 ruutttttttsssoo
40 18 rutttttsssoo
41 18 rttttsooo
42 19 oooo
""")
ARMS_W = R("""
41 23 lqqqnnl
42 23 lqqnnnl
43 23 lqqnnml
44-46 24 lqqnnml
47 23 lqqnnml
48 22 lqqnnml
49 21 olllllo
50 20 143322o
51 20 143321o
52 21 o3221o
53 21 oooo
""")

# what is drawn over what: the arms over the body, the collar over the arms; the head over the collar, but from behind the
# collar stands behind the neck
MAN = {'S': [('BODY', BODY_S), ('ARMS', ARMS_S), ('COLLAR', COLLAR_S), ('HEAD', HEAD_S)],
       'E': [('BODY', BODY_E), ('ARMS', ARMS_E), ('COLLAR', COLLAR_E), ('HEAD', HEAD_E)],
       'N': [('BODY', BODY_N), ('ARMS', ARMS_N), ('HEAD', HEAD_N), ('COLLAR', COLLAR_N)],
       'W': [('BODY', BODY_W), ('ARMS', ARMS_W), ('COLLAR', COLLAR_W), ('HEAD', HEAD_W)]}
