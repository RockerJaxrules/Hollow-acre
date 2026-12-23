"""people_w_g.py: the town's women and Everett, typed (people_w.py draws, checks and walks them).

A grid is '@facing part x y' and its rows; '.' is empty. W is E turned round (people_w.west) with 'W FIX part' typed over it ('_' clears a px).
The letters are people_w.SLOTS: skin r e 1 2 3 4 (blush p, lip L), hair A-F, main cloth G-K, second M-Q, light T-W, low a c d f,
shoes X R Y Z, eyes k w i j b, rims q z, a pin v u, an odd colour h t s, soles o."""
from people_f import SKIN_PEACH, T, mix

OUTLINE = '#2e1a01'
WHO = ['pip', 'ida', 'june', 'cora', 'nell', 'orla', 'della', 'maud']
GRIDS, COLOURS, BLACK, GAIT, ORDER, BLACK_SKIP = {}, {}, {}, {}, {}, {}
FAIR = {'r': '#4a2018', 'e': '#7a3a2c', '1': SKIN_PEACH[1], '2': SKIN_PEACH[2]}
# the town's mourning: black cloth in three near ramps, so a coat keeps its edge on a skirt
COAL = dict(zip('GHIJK', ('#141218', '#26232d', '#3a3743', '#5d596a', '#8a8698')))
SLATE = dict(zip('MNPQ', ('#17151b', '#2f2c38', '#4a4654', '#7d7788')))
ASH = dict(zip('acdf', ('#1f1d26', '#3d3a47', '#5b5767', '#8f8a9c')))      # trousers under a black coat: a step up, or the two are one block at night
BOOT = dict(zip('XRYZ', ('#141116', '#2a2731', '#46424f', '#8a8698')))

# ======================================================================================================================
# EVERETT (id pip, 12), Caitlyn's cousin: works her till, writes everything down. A child's body: a big head on narrow shoulders, 38 px
# to her 46, short legs. Who he is at 1x: the cowlick, the round glasses, the green jumper, the school satchel across him with
# his notebook sticking out and one hand on it.
# ======================================================================================================================
COLOURS['pip'] = dict(FAIR, **{
    '3': '#f3c09c', '4': '#fde0b8', 'p': '#eba686', 'L': '#a8483e',
    'A': '#3f2417', 'B': '#5e3822', 'C': '#754826', 'D': '#976535', 'E': '#bd8c4c', 'F': '#dfb573',
    'G': '#1c3d2d', 'H': '#25593f', 'I': '#2f8259', 'J': '#55ab78',
    'M': '#3a2012', 'N': '#6b4222', 'P': '#9a6633', 'Q': '#cf9a55',
    'T': '#6b4412', 'U': '#a9751f', 'V': '#dba93c', 'W': '#f6d885',
    'a': '#221e29', 'c': '#3f3a49', 'd': '#625c70', 'f': '#8f899c',
    'X': '#21140f', 'R': '#38231a', 'Y': '#5a3a28', 'Z': '#96684a',
    'k': '#2a1a1c', 'w': '#e6ebe6', 'i': '#3b2517', 'j': '#7d5431', 'b': '#5d3a22',
    'q': '#2c2b3b', 'v': '#4b3478', 'u': '#8a68bd', 'h': '#6e2328', 't': '#b2413c'})
BLACK['pip'] = dict({k: COAL[k] for k in 'GHIJ'}, **ASH, **BOOT, **{'v': '#26232d', 'u': '#5d596a', 'M': '#241c18', 'N': '#54443a', 'P': '#7a6654', 'Q': '#a48e74', 'T': '#1b1920', 'U': '#46424f', 'V': '#6d6878', 'W': '#a19bab'})
GAIT['pip'] = {'fps': 12, 'bob': (1, 0, -1, 0), 'roll': (0, 0, 0, 0, 0, 0, 0, 0), 'reach': 2, 'drop': (5,), 'hip': 50, 'small': 1, 'still': ()}
GRIDS['pip'] = """
@S head 12 21
..........BB............
.........BEFB.BB........
......BBBDEEBBDEB.......
....BBDEEEDDDEEEDBAA....
...BDEEFFEDDEEFEEDCAA...
..BDEEFFEEDDEFFEEDDCCA..
..BDEEFEEDDDEEEEDDCDCA..
.BDDEEEEDDCDEEEDDCCDDCA.
.BDDDEDDC3CDDEDDC3CDDCA.
.BCDDDDC334CDDDC3332CCA.
.BCCDC3bbb3CDC3bbb32CCA.
..BC33qqqq3333qqqq32CA..
.e433qkiikq33qkiikq322r.
.e323qwijwqqqqwijwq321r.
..e23qwijwq33qwijwq31r..
...e33qqqq3223qqqq32r...
...e3pp3333333333pp2r...
....e3333L3333L3322r....
.....e3333LLLL3222r.....
.......e33322222r.......
@S blink 18 33
3333....3333
b33b....b33b
3bb3....3bb3
@S body 17 40
....TUUUUT....
..HTVWWVVVTG..
.HJTVVVVUUTIG.
HJJPNTUUVVTIHG
HJJIPNIIVWUTHG
HJIIHPNIUVUTHG
HJIIIHPNUVUTHG
HJIIIIHPNTTIHG
HJIIIIIHPNIIHG
HJIIIIIIHPNIHG
HIHHHHHHHHPNHG
GHHHHHHHHHHPNG
.acfdddadddcc.
.acfddcaddcca.
@S WALK legl 17 52
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
..uuva..
.XZYYYX.
XZYYYRX.
ooooooo.
@S WALK legr 23 52
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
..uuva..
.XZYYRX.
.XZYYYRX
.ooooooo
@S legl 16 52
..cfddca.
..cfddca.
..cfddca.
..cfddca.
.cfddca..
.cffdca..
..uuva...
.XZYYYX..
XZYYYRX..
ooooooo..
@S legr 23 52
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cfddca..
.cffdca..
..uuva...
.XZYYRX..
.XZYYYRX.
.ooooooo.
@S airl 17 51
.cfddca.
.cfddca.
.cfddca.
.cffdca.
.XZYYRX.
.XYYYRX.
.XRYRRX.
..oooo..
@S airr 23 51
.cfddca.
.cfddca.
.cfddca.
.cffdca.
.XZYYRX.
.XYYYRX.
.XRYRRX.
..oooo..
@S armr 13 43
..HJI
.HJIG
.HJIG
HJIIG
HJIIG
HJIIG
HJIHG
HJIHG
.HHHG
.e43r
.e33r
..rr.
@S arml 28 42
IHG...
IIHG..
IIIHG.
HIIIHG
.HIIHG
..HIHG
..GIHG
.GHHG.
e433r.
.r32r.
..rr..
@S bag 28 47
..htww..
..htww..
.MMMMMM.
MPQQPPNM
MPPPPPNM
MNPPPNNM
MPNWNPNM
MPPNPPNM
.MMMMMM.
@E head 12 21
.......BB...............
......BEFBBB............
....BBDEEBDEBBB.........
...BDEEEEEDDEEDBBA......
..BDEEFFEEDDEEEDDCAA....
.BDEEFFFEEDDEEEEDDCCA...
.BDEEFFEEEDDDEEEEDDCA...
BDDEEEEEEDDDDEEEEDC3CA..
BDDEEEEEDDDCDDEEDC333r..
BDDDEEEDDDCCDDDDC3334r..
BCDDDDDDDCCCDDCC3bbb4r..
BCDDDDDDCCCA3CC3qqqq4r..
BCCDDDDCCCe4qqqq3wkkqr..
BCCCDDDCCAe3233q3wjiqr..
.BCCDDCCCAe2233q3wjiq4r.
.BCCCDCCAAe2333qqqq33r..
..BCCCCAAAe233333333Lr..
...BCCAAA.e2223333333r..
....AAAA..e222233333r...
...........ee22222rr....
@E blink 28 33
3333
3b33
33bb
@E body 16 40
...TUUUUT.....
..HTVWWVVTG...
..HTTVVVVUTG..
.HJIITTTPNUTG.
.HJIIIIIIPNTG.
HJIIIIIIIIPNG.
HJIIIIIIIIIPG.
HJIIIIIIIIIIG.
HJIIIIIIIIIIG.
HJIIIIIIIIIHG.
HIHHHHHHHHHHG.
GHHHHHHHHHHG..
.cffdddddcca..
.cffdddddcca..
@E arm 19 43
..HJI.
.HJIIG
.HJIIG
.HJIIG
.HJIIG
.HJIHG
.HJIHG
.GHHHG
..e43r
..e33r
...rr.
@E leg 20 50
cffddca
cffddca
cffddca
cffddca
cffddca
cffddca
cffddca
cfffdca
.auuva.
@E flat 19 59
.XZYYYYX.
.XYYYYYYX
.oooooooo
@E heel 19 58
........X.
.XZYYYYYYX
.XYYYYRXo.
.oooo.....
@E toe 19 57
.XYYX....
.XZYYYX..
..XYYYYX.
....oooo.
@E hang 19 57
.XZYYX...
.XYYYYYX.
..XRYYYRX
....oooo.
@W bag 19 47
...htww...
...htww...
.MMMMMMMM.
MPQQQPPPNM
MPPPPPPPNM
MNPPPPPNNM
MPNNWWNNNM
MPPPNNPPNM
.MMMMMMMM.
@W FIX body 20 41
.......N....
......PN....
.....PN.....
....PN......
....PN......
...PN.......
...PN.......
@N head 12 21
............BB..........
.......BB..BFEB.........
......BDEBBDEEDBB.......
....BBDEEEEDEEFEDDBAA...
...BDEEFFEEDEFFEEDDCAA..
..BDEEFFEEDDEEFEEEDDCCA.
..BDEEFEEDCDDEEEEEDDCCA.
.BDDEEEEDDCCDDEEEEDDCCA.
.BDDEEEDDCDDDDDEEDDCCCA.
.BDDDEDDCDDEEDDDDDDCCCA.
.BCDDDDCCDEEDDDCDDDDCCA.
.BCDDDCCDDEEDDCDDDDDCCA.
.BCCDDCDDDDDDCCDDDDCCCA.
.e3CDCCDDDDDDCDDDDCCA2r.
.e32CCCDDDDDCCDDDCCCA1r.
..e2CDCCDDDCCDDDCCDCr...
....BDDCCDDCBCDDCCCA....
.....BCCBCDCABCCABCA....
......BA.BCA..BA..A.....
.......TUVVVUUT.........
@N body 17 40
....UVVVVU....
..HTVWVVVVUG..
.HJTTUUUUTTNG.
HJJIIIIIINPHHG
HJJIIIIINPHIHG
HJIIIIINPHIIHG
HJIIIINPHIIIHG
HJIIINPHIIIIHG
HJIINPHIIIIIHG
HJINPHIIIIIIHG
HINPHHHHHHHHHG
GNPHHHHHHHHHGG
.acfdddadddcc.
.acfddcaddcca.
@N legl 17 52
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
..uuva..
.XZYYYX.
.XYYYRX.
.oooooo.
@N legr 23 52
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
..uuva..
.XZYYRX.
.XYYYRX.
.oooooo.
@N armr 30 42
IHG..
IIHG.
IIHG.
IIIHG
HIIHG
HIIHG
HIIHG
HIIHG
HHHG.
e32r.
e32r.
.rr..
@N arml 14 42
..HJI
.HJIH
HJIIG
HJIH.
HJIG.
HJIG.
HJIH.
.HIHG
.e43r
.e33r
..rr.
@N bag 12 47
..wwth..
..wwth..
.MMMMMM.
MPPPPPNM
MPPPPPNM
MPPPPPNM
MPPPPNNM
MNPPNNNM
.MMMMMM.
"""

# ======================================================================================================================
# IDA HALE (id ida, about 50): the pastor's wife; plays the organ, bakes, hums the hymn. Round and soft: the widest thing about
# her head is the curls at her jaw, and her skirt is a bell. Who she is at 1x: sky blue under a rose apron, a set bob with a flower
# at the temple, the hymn book held to her heart.
# ======================================================================================================================
COLOURS['ida'] = dict(FAIR, **{
    '3': '#f4c3a4', '4': '#fee3c4', 'p': '#ea9c8c', 'L': '#b84a52',
    'A': '#41301f', 'B': '#664c33', 'C': '#8c6c4a', 'D': '#ad8f6c', 'E': '#cfb492', 'F': '#efe0c6',
    'G': '#1f2f4c', 'H': '#385781', 'I': '#5c86b4', 'J': '#8fb4d6',
    'M': '#5f2c3a', 'N': '#9c5562', 'P': '#c98289', 'Q': '#e8b4b0',
    'T': '#6f7690', 'U': '#b4bccb', 'V': '#e2e5ea', 'W': '#ffffff',
    'a': '#5a3a30', 'c': '#94694f', 'd': '#c4937a', 'f': '#e6bd9f',
    'X': '#21140f', 'R': '#38231a', 'Y': '#5e3c2a', 'Z': '#9a6c4c',
    'k': '#35222a', 'w': '#eef0ec', 'i': '#2f4a74', 'j': '#6f97c2', 'b': '#7a5a3c',
    'v': '#a03a56', 'u': '#e98a98', 'h': '#33202c', 't': '#6d2c3a', 's': '#e0b657'})
BLACK['ida'] = dict({k: COAL[k] for k in 'GHIJ'}, **SLATE, **BOOT, **{'a': '#131117', 'c': '#2b2833', 'd': '#474351', 'f': '#6f6a7a',
                    'v': '#8f8a9c', 'u': '#e6e1e6', 't': '#2b2833', 'h': '#17151b'})
GAIT['ida'] = {'fps': 9, 'bob': (1, 0, -1, 0), 'reach': 3, 'drop': (6,), 'hip': 51, 'small': 1, 'still': ()}
ORDER['ida'] = {'W': 'back armf legf leg low body bag arm head', 'N': 'legl legr body arml armr head hat'}      # the flower is over her right ear
GRIDS['ida'] = """
@S head 10 17
.........BBBBBBBBBB.........
......BBBDEEEEEDDDDDBB......
....BBDEEFFFEEDDDEEEEDBA....
...BDEEFFFEEEDDDDDEEEEDCA...
..BDEEFFEEDDDDCCDDDEEEEDCA..
..BDEEEEDDDCCCCCCDDDDEEDCA..
.BDEFEDDDCC333333CCDDDEEDCA.
.BDFEDDCC33444433332CDDEDCA.
.BEFDC3344444444333332CDEDA.
.BEFDC3bbb33444433bbb2CDEDA.
..BEDC3333334444333332CDDA..
..BDDC3kkkk334433kkkk2CDDA..
..BDCe2kwij333333jiwk2rCCA..
...e4332pp33333333pp2232r...
...e323ppp332233ppp32221r...
....ee33332L3333L23322rr....
.....e333333LLLL333322r.....
......e33333322333322r......
.......e333333333222r.......
.........e33332222r.........
@S hat 11 24
.uu.
uuuv
usuv
.vv.
@S blink 18 28
33333444433333
kkkk333333kkkk
@S body 11 37
.........e122221r.........
.......TWWV1221VWVT.......
.....HJJVWWV11VWWVIIHG....
.....HJIIUVVVVVVUIIIHG....
....HJJIIIPQQPPPPNIIIHG...
....HJJIIIPQQPPPPNIIIHG...
....HJIIIIPQQPPPPNIIIHG...
.....HJIIIPQPPPPPNIIHG....
.....HJIIIPQPPPPPNIIHG....
.....GHNNNNNNNNNNNNNHG....
.....HJIQQPPPPPPPPNIHG....
.....HJIQQPPPPPPPPNIHG....
....HJIIQPPPPNPPPPNIIHG...
....HJIIQPPPPNPPPPPNIHG...
....HJIIQPPPPNPPPPPNIHG...
...HJJIQQPPPPPNPPPPNIIHG..
...HJJIQPPNPPPPPPPPNIIHG..
...HJJIQPPNPPPPPNPPNIHHG..
..HJJIIMNNNNNNNNNNNMIIHHG.
..HJIIHIIIIHIIIIIHIIIHIHG.
..GHHHGHHHHGHHHHHGHHHGHGG.
@S legl 17 57
..cfda.
..cfda.
.XZYYX.
XZYYYRX
ooooooo
@S legr 24 57
.cfda..
.cfda..
.XZYRX.
.XZYYRX
.oooooo
@S airl 18 56
.cfda.
.cfda.
.XZYYX
.XYYRX
..ooo.
@S airr 24 56
.cfda.
.cfda.
.XZYRX
.XYYRX
..ooo.
@S armr 12 39
..HJJI
.HJJIG
.HJJIG
HJJIIG
HJJIIG
HJIIHG
HJIIG.
HJIIG.
HJIHG.
HJIHG.
.UWVT.
.e43r.
.e33r.
..rr..
@S bag 22 40
hhhhhh
httsth
htsssh
httsth
httsth
htttth
hwwwwh
@S arml 26 39
.....IIHG..
.....IIIHG.
.....HIIHG.
.....HIIIHG
......GIIHG
.ee...GIIHG
e433WUHIIHG
e332VTHIHG.
.rrrGGGGG..
@E head 10 17
..........BBBBBBBB..........
.......BBBDEEEEEDDBB........
.....BBDEEFFFEEDDDDDBA......
....BDEEFFFEEEDDDEEEDCA.....
...BDEEFFEEEDDDDEEFFEDCA....
...BDEEEEEDDDDDEEFFEDDCA....
..BDDEEEDDDDDDEEFEDDCC3r....
..BDDEEDDDDDDEEEDDCC3334r...
..BDDDDDDDDDEEDDCC334444r...
..BCDDDDDDDEEDDC333bbb344r..
..BBBCDDDDEEDDC3333333344r..
.BDEDBCDDEEDDCe44233kkkk3r..
BDEFEDBCDEDDCCe41423kwij34r.
BEFFEDBCCDDCCBe43423p33334r.
BEFEDDBCCCCCB.e2423ppp333r..
BDEDDCBBBBBB..e22233p333Lr..
.BDDCCA........r22333333r...
..BAAA.........r22233333r...
................r222333r....
................r22222r.....
@E blink 28 28
3333333
3kkkk33
@E hat 21 23
.uu.
uuuv
usuv
.vv.
@E back 31 40
hhh.
htsh
htsh
htth
htth
hwwh
hhh.
@E body 13 37
.........1122r..........
.......TVW221WVT........
......HJVWWVVWWVH.......
......HJIIIVVIIQPN......
.....HJJIIIIIIIQPPN.....
.....HJIIIIIIIIQPPN.....
.....HJIIIIIIIIQPPN.....
......HJIIIIIIIQPPN.....
..MQPMHJIIIIIIIQPN......
..MPPNNNNNNNNNNNNM......
...MPNJIIIIIIIIQPPN.....
...MNHJIIIIIIIIQPPN.....
....HJJIIIIIIIQPPPPN....
....HJJIIIIIIIQPPPPN....
....HJJIIHIIIIQPPPPN....
...HJJIIIHIIIIQPPNPPN...
...HJJIIHIIIIIQPPNPPN...
...HJJIIHIIIHIQPPPPPNN..
..HJJIIHIIIIHIMNNNNNNM..
..HJIIIHIIIHIIIIIIHIIG..
..GHHHGHHHHGHHHHHHGHHG..
@E arm 19 39
.HJII.
HJJIIG
HJJIIG
HJJIIG
HJJIIG
HJIIHG
HJIIHG
.HJIHG
.HJIHG
.HJIHG
..UWVT
..e43r
..e33r
...rr.
@E leg 21 53
cfdda
cfdda
cfdda
cfdda
cfdda
@E flat 19 58
..cfda..
.XZYYX..
.XYYYYYX
.ooooooo
@E heel 19 57
..cfda..
..cfda.X
.XZYYYYX
.XYYYXo.
.oooo...
@E toe 19 56
.cfda...
.XYYa...
.XZYYX..
..XYYYYX
....ooo.
@E hang 19 56
.cfda...
.XZYYX..
.XYYYYX.
..XRYYRX
....ooo.
@W arm 14 39
...........HJIG..
.hth......HJIIG..
.hth......HJIIHG.
.hth......HJIIHG.
.hth......HJIIHG.
.hthHHHHHHJJIIHG.
e433WJJJIIIIIIHG.
e332VIIIIIIIIHG..
.rrrTHHHHHHHGG...
@N head 10 17
..........BBBBBBBB..........
......BBBDEEEEEDDDDDBB......
....BBDEEFFFEEDDDEEEEDBA....
...BDEEFFFEEEDDDDDEEEEDCA...
..BDEEFFFEEEDDDDDDDEEEEDCA..
..BDEEFFEEEDDDCCDDDDEEEDCA..
.BDEEEEEEDDDDCCCCDDDDEEEDCA.
.BDEEEEEDDDDCCCCCCDDDDEEDCA.
.BDDEEEDDDDCCCBBCCCDDDDEDCA.
.BDDDEEDDDCCBBDDBBCCDDDDDCA.
..BDDDDDDCCBDEEDDDBCCDDDCA..
..BCDDDDCCBDEFFEDDDBCCDDCA..
..BCCDDDCCBDEFEEDDDBCCDCCA..
..e3BCDDCCBDEEEDDCDBCCA2r...
..e32BCDCCBDDDDDCCBCCCA1r...
...eeBCCCCCBDDDCCBCCCCArr...
......BBCCCCBBBBBCCCBA......
........AABBBBBBBAAA........
.........e22222222r.........
.........e22222221r.........
@N body 11 37
.........e122221r.........
.......TVWWWWWWVVUT.......
.....HJJQPIIIIIIQPIIHG....
.....HJIIQPIIIIQPIIIHG....
....HJJIIIQPIIQPIIIIIHG...
....HJIIIIIQPQPIIIIIIHG...
....HJIIIIIIQPIIIIIIIHG...
.....HJIIIIQPQPIIIIIHG....
.....HJIIIQPIIQPIIIIHG....
.....GHNNNMQPNQPMNNNHG....
.....HJIIIPPNMPPNIIIHG....
.....HJIIIQPNNQPNIIIHG....
....HJJIIIQPNIQPNIIIIHG...
....HJJIIQPNIIIQPNIHIHG...
....HJJHIQPNIIIQPNIHIHG...
...HJJIHIQPNIIIQPNIIHIHG..
...HJJIHIMMIIIIIMMIIHIHG..
...HJJIHIIIIHIIIIIHIIHIHG.
..HJJIIHIIIIHIIIIIHIIHIIHG
..HJIIHIIIIIHIIIIIHIIIHIHG
..GHHHGHHHHHGHHHHHGHHHGHGG
@N legl 17 57
..cfda.
..cfda.
..XZYX.
.XZYYRX
.oooooo
@N legr 24 57
.cfda..
.cfda..
.XZYX..
XZYYRX.
oooooo.
@N armr 30 39
IIHG..
IIIHG.
HIIHG.
HIIIHG
HIIIHG
HIIIHG
.HIIHG
.HIIHG
.HIIHG
.HIIHG
.TWVU.
.e32r.
.e32r.
..rr..
@N arml 12 39
..HJJI
.HJJIG
.HJJIG
HJJIIG
HJJIIG
HJJIHG
HJIIG.
.HIIHG
..GGG.
@N hat 29 25
.uu.
uuuv
usuv
.vv.
@W FIX head 24 27
BDDEEDDDDCBBB..
.BDDEEDDCBDEDA.
.BDDEDDCBDEFEDA
.BDDDDCCBEFFEDA
..BCDDCCBEFEDCA
...ABBBBBDEDDCA
@W FIX body 26 51
IHI...
IHI...
IHI..H
IHI..H
IHI..H
"""

# ======================================================================================================================
# JUNE PRUITT (id june), a woman in her twenties, carries the mail. Who she is at 1x: a navy postman's cap over copper hair, one thick plait over
# her shoulder, a red band at her neck and her shirt open at the collar, a pale canvas mailbag nearly as wide as she is, tall brown boots, and a letter held out to you.
# In mourning the bag and the letter stay at the post office and the coat is buttoned to the neck.
# ======================================================================================================================
COLOURS['june'] = dict(FAIR, **{
    '3': '#f2bd98', '4': '#fddcb6', 'p': '#e39070', 'L': '#ad4a42',
    'A': '#481b10', 'B': '#702e1a', 'C': '#9a4420', 'D': '#c4622e', 'E': '#e48a48', 'F': '#f8bb78',
    'G': '#161c3c', 'H': '#253363', 'I': '#3a4f94', 'J': '#6680c0',
    'M': '#584429', 'N': '#a18759', 'P': '#d0b987', 'Q': '#f0e2ba',
    'T': '#6f6a78', 'U': '#bcb7c0', 'V': '#e4e0df', 'W': '#fffdf4',
    'a': '#1b1d28', 'c': '#343847', 'd': '#525869', 'f': '#7e8599',
    'X': '#2a170e', 'R': '#4c2c1a', 'Y': '#7c4c2c', 'Z': '#b27a48',
    'k': '#3a1f1a', 'w': '#eef0ea', 'i': '#2f5a4a', 'j': '#6ea486', 'b': '#8a4422',
    'q': '#1a1b2b', 'z': '#59627f', 'v': '#8a2426', 'u': '#d24a3c', 'h': '#3a2114', 't': '#7c4a2a', 's': '#ecc054'})
BLACK['june'] = dict({k: COAL[k] for k in 'GHIJ'}, **ASH, **BOOT, **{'v': '#46424f', 'u': '#8a8698', 't': COAL['I'], 'h': COAL['I'], 's': '#8a8698',
                     'q': '#17151b', 'z': '#46424f'})
BLACK_SKIP['june'] = ('bag', 'back')
GAIT['june'] = {'fps': 12, 'reach': 3, 'drop': (6,), 'hip': 51}
ORDER['june'] = {'W': 'back armf legf leg low body hat arm head', 'N': 'legl legr low body arml bag armr head hat'}
GRIDS['june'] = """
@S head 10 15
........GGGGGGGGGGGG........
......GHJJJJIIIIIIIIHG......
.....HJJJJJIIssIIIIIHHG.....
.....HJJJIIIsssshIIIHHG.....
.....GqqqqqqqqqqqqqqqqG.....
...BEqzzzzzqqqqqqqqqqqqCA...
..BEFqqqqqqqqqqqqqqqqqqEDA..
..BEFDC22222222222222CDEDA..
..BEFDC3bbb334433bbb2CDEDA..
..BEEDC3kkk334433kkk2CDEDA..
..BDEDC4wij333333jiw2CDDCA..
..BDDDC3wjj332333jjw2CDDCA..
...BDDC3pp33322333pp2BDCA...
...BCDB3333L3333L3322BCCA...
....BCBe3333LLLL3322rBCA....
....BDEBe3333332222rAA......
...BEFDDBee333322rr.........
....BEFDCA..................
....BDDCEA..................
.....BCEFDA.................
......BEFDCA................
......BDDCEA................
.......BCEFA................
......BEFDCA................
......BDDCEA................
.......BCEFA................
......BEFDCA................
.......BDDCA................
.......vuuv.................
.......BEDA.................
.......BEDCA................
........BDA.................
.........B..................
@S blink 18 24
333334433333
333333333333
kkk332333kkk
@S body 10 32
..........e122221r..........
..........vuuuuuvv..........
.......GHHWe3333rVHHG.......
......HJJIWe3443rVItHG......
......HJIIIW3pp3VItthG......
......HJIIIIW33VItthHG......
......HJIIIIHWVItthIHG......
......HJIIIIHIItthIIHG......
.......HIIIIHstthIIHG.......
.......HJIIIItthIIIHG.......
.......HJIIItthIIIIHG.......
......HJIIItthsIIIIIHG......
......HJIItthIHIIIIIIHG.....
.......HJtthIIHIIIIIIHG.....
......HJJthIIIHIIIIIIIHG....
......HJIhIIIIHIIIIIHIHG....
......GHHGHHHHGHHHHHGHHG....
@S BLACK body 10 32
..........e122221r..........
..........vuuuuuuv..........
.......GHHvuuuuvvvHHG.......
......HJJIIvuuvIIIItHG......
......HJIIIIvvIIIItthG......
......HJIIIIHsIIItthHG......
......HJIIIIHIIItthIHG......
......HJIIIIHIItthIIHG......
.......HIIIIHstthIIHG.......
.......HJIIIItthIIIHG.......
.......HJIIItthIIIIHG.......
......HJIIItthsIIIIIHG......
......HJIItthIHIIIIIIHG.....
.......HJtthIIHIIIIIIHG.....
......HJJthIIIHIIIIIIIHG....
......HJIhIIIIHIIIIIHIHG....
......GHHGHHHHGHHHHHGHHG....
@S low 18 49
cfdddddaddddca
cfddddaacfddca
@S WALK legl 16 49
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
.XZZYYX.
.XZYYRX.
.XZYYRX.
.XZYYRX.
.XZYYYX.
XZYYYYRX
XZYYYRRX
oooooooo
@S WALK legr 24 49
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
.XZZYYX.
.XZYYRX.
.XZYYRX.
.XZYYRX.
.XZYYYX.
XZYYYYRX
XZYYYRRX
oooooooo
@S legl 14 49
...cfddca.
...cfddca.
...cfddca.
..cfddca..
..cffdca..
.XZZYYX...
.XZYYRX...
.XZYYRX...
.XZYYRX...
.XZYYYX...
XZYYYYRX..
XZYYYRRX..
oooooooo..
@S legr 25 49
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
.XZZYYX.
.XZYYRX.
.XZYYRX.
.XZYYRX.
.XZYYYX.
XZYYYYRX
XZYYYRRX
oooooooo
@S airl 16 49
.cfddca.
.cfddca.
.cffdca.
.XZZYYX.
.XZYYRX.
.XZYYRX.
.XZYYYX.
.XYYYRX.
.XRYRRX.
..oooo..
@S airr 24 49
.cfddca.
.cfddca.
.cffdca.
.XZZYYX.
.XZYYRX.
.XZYYRX.
.XZYYYX.
.XYYYRX.
.XRYRRX.
..oooo..
@S bag 7 42
.TTT........
TWWWT.TTT...
TWVWWTWWWT..
.MMMMMMMMMM.
MQQQQQQPPPNM
MQQPPPPPPPNM
MQPPPPPPPPNM
MPPPPPPPPNNM
MNPPPPPPNNPM
MQNNNssNNPNM
MQQPPhhPPPNM
MQPPPPPPPPNM
MQPPPPPPPNNM
MNPPPPPNNNNM
.MNNPPNNNNM.
..MMMMMMMM..
@S armr 11 36
...HJJ
..HJJI
..HJII
.HJJIG
.HJIIG
.HJIIG
HJJIG.
HJIIG.
HJIHG.
HJIHG.
TWVU..
e433r.
e332r.
.rrr..
@S arml 21 35
........IIHG..
........IIIHG.
........HIIHG.
........HIIIHG
TTTTTTTTTGIIHG
TWWWWWWWTGIIHG
TUWWWWWUTGIIHG
TWUWvWUWTIIIHG
TWWUuUWe4WJIHG
TWWWWWWe3VIIHG
TTTTTTTTrrTGG.
@S BLACK arml 31 35
IIHG..
IIIHG.
HIIHG.
HIIIHG
HIIIHG
HIIIHG
.HIIHG
.HIIHG
.HIIHG
.HIIHG
.TWVU.
.e43r.
.e32r.
..rr..
@E head 10 15
........GGGGGGGGGGGG........
......GHJJJJIIIIIIIIHG......
.....HJJJJJIIIIIIIIIIHG.....
.....HJJJIIIIIIIIIIssHG.....
.....GqqqqqqqqqqqqqqqqqG....
....BEDCCqqqqqqqqqzzzzzzzq..
...BEFEDDCCDDCqqqqqqqqqqqqq.
...BEFEDDDCDDCB2222222222r..
...BEEDDDCDDDC333333bbb34r..
...BEDDDCCDDCBe44233kkkk3r..
...BDDDCCDDDCBe41423kwij34r.
...BDDDCCDDCBAe434233wjj34r.
....BDDCCDDCBAe2433ppp333r..
....BCDDCDDCBAe2233pp333Lr..
.....BCDDDCBe11r22333333r...
......BEDDCBe11r2223333r....
.......BEDDCBe1rr22222r.....
.........BEFDCA.............
...........BDDCEA...........
............BCEFDA..........
.............BEFDCA.........
.............BDDCEA.........
..............BCEFA.........
.............BEFDCA.........
.............BDDCEA.........
..............BCEFA.........
..............BDDCA.........
..............vuuv..........
..............BEDA..........
..............BEDCA.........
...............BDA..........
................B...........
@E blink 30 24
3333
3333
3kkk
@E body 14 32
.......e1122r.......
.......vuuuuv.......
.....GHWe3333rG.....
....HJJIWV333rIG....
...HJJIIIIWV3tIHG...
...HJIIIIIIthIIHG...
...HJIIIIItthIIHG...
...HJIIIItthIIIHG...
...HJIIItthIIIHG....
....HJItthIIIIHG....
....HJtthIIIIIHG....
....HtthIIIIIIHG....
....HthIIIIIIIHG....
...HJJIIIIIIIIIHG...
...HJIIIHIIIIIIHG...
...HJIIIHIIIIIIHG...
...GHHHHGHHHHHHGG...
....cffddddddcca....
....cffddddddcca....
@E BLACK body 14 32
.......e1122r.......
.......vuuuuv.......
.....GHvuuuuuvG.....
....HJJIvvuuvIIG....
...HJJIIIIvvtIIHG...
...HJIIIIIIthIIHG...
...HJIIIIItthIIHG...
...HJIIIItthIIIHG...
...HJIIItthIIIHG....
....HJItthIIIIHG....
....HJtthIIIIIHG....
....HtthIIIIIIHG....
....HthIIIIIIIHG....
...HJJIIIIIIIIIHG...
...HJIIIHIIIIIIHG...
...HJIIIHIIIIIIHG...
...GHHHHGHHHHHHGG...
....cffddddddcca....
....cffddddddcca....
@E leg 20 51
cffddca
cffddca
cffddca
XZZYYYX
.XZYYRX
.XZYYRX
.XZYYRX
.XZYYRX
@E flat 20 59
.XZYYYYX.
.XYYYYYYX
.oooooooo
@E heel 20 58
.XZYYYYX.
.XYYYYYYX
.oooooRo.
@E toe 20 57
.XYYX....
.XZYYYX..
..XYYYYX.
....oooo.
@E hang 20 57
.XZYYX...
.XYYYYYX.
..XRYYYRX
....oooo.
@E bag 12 41
.TTT........
TWWWT...TT..
TWVWWT.TWWT.
.MMMMMMMMMM.
MQQQQQQPPPNM
MQQPPPPPPPNM
MQPPPPPPPPNM
MPPPPPPPPNNM
MNPPPPPPNNPM
MQNNNssNNPNM
MQQPPhhPPPNM
MQPPPPPPPPNM
MQPPPPPPPNNM
MNPPPPPNNNNM
.MNNPPNNNNM.
..MMMMMMMM..
@E arm 17 35
.HJII.
HJJIIG
HJJIIG
HJJIIG
HJJIIG
HJIIHG
HJIIHG
.HJIHG
.HJIHG
.HJIHG
.TWVU.
..e43r
..e33r
...rr.
@E back 29 37
.....TTTT
....TWWWT
....TWvWT
...TWWUT.
HHHe4WWT.
IIVe433T.
IIVe33r..
GGGrrr...
@W body 17 32
.....e2211r.....
.....vuuuuv.....
...He3333rVHG...
..HJe333VTItIG..
.HJIe3VTIIthIHG.
.HJIIIIIIthIIHG.
.HJIIIIItthIIHG.
.HJIIIItthIIIHG.
..HJItthIIIIIHG.
..HtthIIIIIIHG..
..HthIIIIIIIHG..
..HJIIIIIIIIHG..
..HJIIIIIIIIHG..
.HJJIIIIIIIIIHG.
.HJIIIIIIHIIIHG.
.HJIIIIIIHIIIHG.
.GHHHHHHHGHHHGG.
..cffddddddcca..
..cffddddddcca..
@W BLACK body 17 32
.....e2211r.....
.....vuuuuv.....
...HvuuuuuvHG...
..HJIvuuvvItIG..
.HJIIIvvIIthIHG.
.HJIIIIIIthIIHG.
.HJIIIIItthIIHG.
.HJIIIItthIIIHG.
..HJItthIIIIIHG.
..HtthIIIIIIHG..
..HthIIIIIIIHG..
..HJIIIIIIIIHG..
..HJIIIIIIIIHG..
.HJJIIIIIIIIIHG.
.HJIIIIIIHIIIHG.
.HJIIIIIIHIIIHG.
.GHHHHHHHGHHHGG.
..cffddddddcca..
..cffddddddcca..
@W back 27 41
....TTT.
...TWWWT
...TWVWT
MMMMMMM.
PPPPPPNM
PPPPPPNM
PPPPPPNM
PPPPPNNM
PPPPPPNM
PPPPPPNM
PPPPPNNM
PPPPPPNM
PPPPPNNM
PPPNNNNM
PPNNNNM.
MMMMMM..
@W arm 11 35
..............HJIG..
.............HJIIG..
.............HJIIHG.
TTTTTT.......HJIIHG.
TWWWWT.......HJIIHG.
TWvuWT......HJIIHHG.
TWWWe4WVHHHHJJIIHG..
TUWWe33UJIIIIIIIHG..
TTTTTrrTHIIIIIIHG...
........GHHHHHHG....
@W BLACK arm 23 35
..HJIG..
.HJIIG..
.HJIIHG.
.HJIIHG.
.HJIIHG.
.HJIIHG.
.HJIIHG.
.HJIHG..
.HJIHG..
.HJIHG..
.TWVU...
.e43r...
.e33r...
..rr....
@N head 10 15
........GGGGGGGGGGGG........
......GHJJJJIIIIIIIIHG......
.....HJJJJJIIIIIIIIIHHG.....
.....HJJJIIIIIIIIIIIHHG.....
.....GqqqqqqqqqqqqqqqqG.....
....BGqqqqqqqqqqqqqqqqGA....
...BEDCCCCCCCCCCCCCCCCDCA...
..BEFEDCDEEFDDCDDEEDCDDCCA..
..BEFEDDCDEEFDDCDDEEDCDDCA..
..BEEDDDDCDEEFDDCDDEEDCDCA..
..BDDCDDDDCDEEFDDCDDEDCDCA..
..BDEDCCDDDCDEEFDDCDEDCDCA..
...BDEEDCCDDCDDEEFDCDEDCCA..
....BDDEEDCCDCDDEEDCDEDCCA..
....eBCDDEEDCCCDDEEDCDDCA...
.....eeBCCDDEEDCCDDEDCDCA...
........e1BBCCDDEDCCDDCA....
..........e122BBCCDDCCAA....
..................BCCDCA....
..................BEFDCA....
..................BDDCEA....
...................BCEFA....
....................BDCA....
.....................BA.....
@N body 10 32
..........e122221r..........
.........vuuuuuuuuv.........
.......GHHvvuuuuvvHHG.......
......HJItIIIvuvIIIIHG......
......HJItthIIvIIIIIHG......
......HJIItthIIIIIIIHG......
......HJIIItthIIIIIIHG......
......HJIIIItthIIIIIHG......
.......HJIIIItthIIIHG.......
.......HJIIIIItthIIHG.......
.......HJIIIIIItthIHG.......
......HJIIIIIIIItthIHG......
......HJIIIIIIIIItthHG......
......HJIIIIHIIIIIttHG......
.....HJJIIIIHIIIIIIIHHG.....
.....HJIIIIIHIIIIIIIIHG.....
.....GHHHHHHGHHHHHHHHGG.....
@N low 17 49
cfdddddaddddca
cfddddaacfddca
@N legl 16 49
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
.XZZYYX.
.XZYYRX.
.XZYYRX.
.XZYYRX.
.XZYYRX.
.XZYYYRX
.XYYYRRX
.ooooooo
@N legr 24 49
.cfddca.
.cfddca.
.cfddca.
.cfddca.
.cffdca.
.XZZYYX.
.XZYYRX.
.XZYYRX.
.XZYYRX.
.XZYYRX.
XZYYYRX.
XYYYRRX.
ooooooo.
@N bag 29 41
........TTT.
.......TWWWT
.TWWT.TWWVWT
.MMMMMMMMMM.
MQQQQPPPPPNM
MQQPPPPPPPNM
MQPPPPPPPPNM
MQPPPPPPPNNM
MPPPPPPPPPNM
MPPPNPPPPPNM
MQPPPNNPPNNM
MQPPPPPPPPNM
MPPPPPPPPNNM
MNPPPPPNNNNM
.MNNPPNNNNM.
..MMMMMMMM..
@N armr 30 35
IIHG..
IIIHG.
HIIHG.
HIIIHG
HIIIHG
HIIIHG
.HIIHG
.HIIHG
.HIIHG
.HIIHG
.TWVU.
.e32r.
.e32r.
..rr..
@N arml 12 35
..HJJI
.HJJIG
.HJJIG
HJJIIG
HJJIIG
HJJIHG
HJIIG.
.HIIHG
..GGG.
@N BLACK arml 12 35
..HJJI
.HJJIG
.HJJIG
HJJIIG
HJJIIG
HJIIHG
HJIIG.
HJIIG.
HJIHG.
HJIHG.
.TWVU.
.e43r.
.e33r.
..rr..
@W FIX head 16 18
HssJIIIIIIIIIIIIHG
..................
..................
..................
..................
..................
..................
..................
..................
..................
..................
..................
..................
..................
........_BBCCB....
....________......
....________......
....________......
....________......
....________......
....________......
....________......
....________......
....________......
....________......
....________......
....________......
....________......
....________......
@W hat 17 35
..BD
.BEC
BEFC
BDDC
.BEC
BEFC
BDDC
.vuv
.BEC
.BDC
..B.
"""

# ======================================================================================================================
# CORA VANCE (id cora), about forty, the schoolteacher: she counts things. Who she is at 1x: tall and narrow, a high dark knot with a
# pencil through it, cat's-eye glasses, a white collar on a long straight burgundy dress, and a school slate with a tally on it
# held at her side. In mourning the slate stays at school.
# ======================================================================================================================
COLOURS['cora'] = dict(FAIR, **{
    '3': '#f1c2a4', '4': '#fbe0c6', 'p': '#df9484', 'L': '#a63a44',
    'A': '#17111b', 'B': '#261b28', 'C': '#3b2a36', 'D': '#573f49', 'E': '#7f606a', 'F': '#b09398',
    'G': '#2c0e1a', 'H': '#571a2e', 'I': '#8c2d45', 'J': '#bf5a69',
    'M': '#3e2616', 'N': '#7a5230', 'P': '#a97a48', 'Q': '#d6ad72',
    'T': '#77707e', 'U': '#bcb8c4', 'V': '#e4e2e6', 'W': '#ffffff',
    'a': '#28222e', 'c': '#474050', 'd': '#696072', 'f': '#938a9a',
    'X': '#141118', 'R': '#25202a', 'Y': '#463e4a', 'Z': '#8c8292',
    'k': '#2c1c22', 'w': '#eef0ee', 'i': '#4c3a26', 'j': '#94784e', 'b': '#4a343c',
    'q': '#232b36', 'v': '#571a2e', 'u': '#a8405a', 'h': '#6e4a20', 't': '#e8c9a0', 's': '#e6b246'})
BLACK['cora'] = dict({k: COAL[k] for k in 'GHIJ'}, **SLATE, **BOOT, **{'v': '#1b1920', 'u': '#5d596a'})
BLACK_SKIP['cora'] = ('bag', 'back')
GAIT['cora'] = {'fps': 10, 'reach': 3, 'drop': (6,), 'hip': 51, 'small': 1}
ORDER['cora'] = {'W': 'armf legf leg low body arm head hat', 'N': 'legl legr low body arml armr head hat'}
GRIDS['cora'] = """
@S head 10 13
...........BBBBBB...........
.........BBDEEDDCBBhhh......
.........BDEFEDDCCAssth.....
.......hhBDEEDDDCCAhhh......
......hssABCDDDCCBA.........
.......hBBvuuuuuvvBA........
......BBDEEEDDDDDDCCBA......
.....BDEFFEEDDDDEEDDDCA.....
....BDEFFEEDDCCDDEEEDDCA....
....BDEFEEDCCCCCCDDEEDCA....
....BDEEDCC333333CCDEDCA....
....BDEDC3333443333CDDCA....
....BDDC333444433332CDCA....
....BDDq3bbb3443bbb2qDCA....
....BDDqqqqqq33qqqqqqDCA....
....BCDCqwiiqqqqiiwqCDCA....
....BCCeqwjjq33qjjwqrCCA....
.....BCe3qqq3223qqq2rCA.....
......Be3pp233332pp2rA......
.......e3333LLLL3322r.......
........e3333332222r........
..........ee3322rr..........
@S blink 19 28
333qqqq333
kkkq33qkkk
@S body 10 35
...........e1221r...........
.........TWWe21rVVT.........
.......GHTWWWssVVUTHG.......
......HJJITTWWVVTTIIHG......
......HJIIIITTTTIIIIHG......
......HJIIIIIHIIIIIIHG......
......HJIIIIIHIIIIIIHG......
.......HJIIIIHIIIIIHG.......
.......HJIIIIHIIIIIHG.......
........HJIIIHIIIIHG........
........MPPPPNssNPNM........
.......HJIIIIHIIIIIHG.......
......HJJIIIIHIIIIIIHG......
......HJIIIIIHIIIIHIHG......
......HJIIIHIIIIIIHIHG......
......HJIIIHIIIIIIHIHG......
......HJIIIHIIIIIIHIHG......
.....HJJIIIHIIIIIIHIIHG.....
.....HJJIIIHIIIIIIHIIHG.....
.....HJJIIIHIIIIIIHIIHG.....
.....HJIIIIHIIIIIIIHIHG.....
.....GHHHHHGHHHHHHHGHGG.....
@S legl 16 57
..cfda.
..cfda.
..XZYX.
.XZYYRX
.oooooo
@S legr 25 57
.cfda..
.cfda..
.XZYX..
XZYYRX.
oooooo.
@S airl 17 56
.cfda.
.cfda.
.XZYX.
.XYRX.
..oo..
@S airr 25 56
.cfda.
.cfda.
.XZYX.
.XYRX.
..oo..
@S bag 20 40
MMMMMMMMMMMM
MQQQQQQQQPPM
MQqqqqqqqqNM
MQqWqWqWqqNM
MQqWqWqWqqNM
MQqWqWqWqqNM
MQqqqqqqqqNM
MQqWqWqqqqNM
MQqWqWqqqqNM
MPNNNNNNNNNM
MMMMMMMMMMMM
@S armr 11 37
...HJJ
..HJJI
..HJII
.HJJIG
.HJIIG
.HJIIG
.HJIIG
HJJIG.
HJIIG.
HJIIG.
HJIHG.
HJIHG.
TWVU..
e433r.
e332r.
.rrr..
@S arml 28 37
..IHG...
..IIHG..
..HIIHG.
..HIIIHG
...HIIHG
....IIHG
....IIHG
....IIHG
....IIHG
.e44WIHG
e433VIHG
e332UHG.
.rrrTG..
@S BLACK arml 31 37
IHG...
IIHG..
HIIHG.
HIIIHG
.HIIHG
.HIIHG
.HIIHG
.HIIHG
.HIIHG
.HIIHG
.HIIHG
.HIIHG
.TWVU.
.e43r.
.e32r.
..rr..
@E head 10 13
........BBBBBB..............
......BBDEEDDCBBhhh.........
......BDEFEDDCCAssth........
....hhBDEEDDDCCAhhh.........
...hssABCDDDCCBA............
....hh.BvuuuuvvBBB..........
......BDDEEDDDDDDDBBB.......
.....BDEFFEEDDDDEEDDDBA.....
.....BDEFEEDDDEEFFEDDDCA....
....BDDEEDDDDEEFFEDDCCCr....
....BDDDDDDDEEFEDDCC3334r...
....BCDDDDDEEEDDCC333344r...
....BCDDDDDEEDDC33333334r...
....BCCDDDDDDDCC3333bbb3r...
....BCCDDDDDDCCe43qqqqqqr...
....ABCCDDDDDCCe41q3wiiqr...
.....ABCCDDDCCAe43q3wjjq4r..
......ABCCCCCAA.e33qqqq334r.
.......AAAAAA...e233ppp33r..
................r2233333Lr..
................r2223333r...
.................rr2222r....
@E blink 29 28
3333
3kkk
@E body 14 33
........e1122r......
........e1122r......
........e1122r......
.......TWWe22VT.....
......HTWWWWVVT.....
.....HJJTTWVVTIG....
....HJJIIITTTIIHG...
....HJIIIIIIIIIHG...
....HJIIIIIIIIIHG...
....HJIIIIIIIIHG....
.....HJIIIIIIIHG....
.....HJIIIIIIHG.....
.....MPPPPPPNNM.....
.....HJIIIIIIHG.....
....HJJIIIIIIIHG....
....HJIIIHIIIIHG....
....HJIIIHIIIIHG....
....HJIIIHIIIIHG....
....HJIIIHIIIIHG....
....HJIIIHIIIIIHG...
....HJIIIHIIIIIHG...
....HJIIIHIIIIIHG...
...HJJIIIHIIIIIHG...
...GHHHHHGHHHHHGG...
@E arm 18 38
.HJII.
HJJIIG
HJJIIG
HJJIIG
HJJIIG
HJIIHG
HJIIHG
.HJIHG
.HJIHG
.HJIHG
.HJIHG
.TWVU.
..e43r
..e33r
...rr.
@E back 26 41
....MMMM
....MQPM
....MQPM
....MQPM
....MQPM
HIIIMQPM
HIIVe44M
GHHUe33M
...Trr.M
....MNNM
....MMMM
@E leg 21 53
cfdda
cfdda
cfdda
cfdda
cfdda
@E flat 19 58
..cfda..
.XZYYX..
.XYYYYYX
.oo.oooo
@E heel 19 57
..cfda..
..cfda.X
.XZYYYYX
.XYYYXo.
.oooo...
@E toe 19 56
.cfda...
.XYYa...
.XZYYX..
..XYYYYX
....ooo.
@E hang 19 56
.cfda...
.XZYYX..
.XYYYYX.
..XRYYRX
....ooo.
@W arm 12 38
.............HJIG..
............HJIIG..
............HJIIHG.
MMMMMMMMMM..HJIIHG.
MQQQQQQPPM..HJIIHG.
MQqqqqqqNM..HJIIHG.
MQqWqWqqNM..HJIIHG.
MQqWqWqqNMHHJJIIHG.
MQqWqWe4WVJJIIIIHG.
MQqqqe433UIIIIIHG..
MPNNNe332THHHHHG...
MMMMMMrrrGGGGGG....
@W BLACK arm 23 38
..HJIG.
.HJIIG.
.HJIIHG
.HJIIHG
.HJIIHG
.HJIIHG
.HJIIHG
.HJIHG.
.HJIHG.
.HJIHG.
.HJIHG.
.TWVU..
.e43r..
.e33r..
..rr...
@N head 10 13
...........BBBBBB...........
......hhhBBDEEDDCBB.........
.....htssBDEFEDDCCA.........
......hhhBDEEDDDCCAhh.......
.........ABCDDDCCBAssh......
........BBvuuuuuvvBA........
......BBDEEEDDDDDDCCBA......
.....BDEFFEEDDDDEEDDDCA.....
....BDEFFEEDDDDDDEEEDDCA....
....BDEFEEDDDDDDDDEEDDCA....
....BDEEDDDDCCDDDDDEEDCA....
....BDEDDCDDDDDDCDDDEDCA....
....BDDDDCDDEDDDCDDDDCCA....
....BDDDCDDEEDDDDCDDDCCA....
....BCDDCDDEDDDDDCDDCCCA....
....BCDCDDDDDDDDDDCDCCCA....
....eBCCDDDDDDDDDDCCCCAr....
....e3BCCDDDDDDDDCCCCA1r....
.....eeBCCDDDDDDCCCCArr.....
.......BBCCDDDDCCCCAA.......
.........ABBCCCCBBA.........
@N body 10 33
...........e1111r...........
...........e1221r...........
...........e2222r...........
.........TWWWWVVVUT.........
.......GHTWWWVVVVUTHG.......
......HJJITTTTTTTTIIHG......
......HJIIIIIIHIIIIIHG......
......HJIIIIIIHIIIIIHG......
......HJIIIIIIHIIIIIHG......
.......HJIIIIIHIIIIHG.......
.......HJIIIIIHIIIIHG.......
........HJIIIIHIIIHG........
........MPPPPPPPNNNM........
.......HJIIIIIHIIIIHG.......
......HJJIIIIIHIIIIIHG......
......HJIIHIIIIIIHIIHG......
......HJIIHIIIIIIHIIHG......
......HJIIHIIIIIIHIIHG......
......HJIIHIIIIIIHIIHG......
.....HJJIIHIIIIIIHIIIHG.....
.....HJJIIHIIIIIIHIIIHG.....
.....HJJIIHIIIIIIHIIIHG.....
.....HJIIIHIIIIIIHIIIHG.....
.....GHHHHGHHHHHHGHHHGG.....
@N legl 16 57
..cfda.
..cfda.
..XZYX.
..XYRX.
..oooo.
@N legr 25 57
.cfda..
.cfda..
.XZYX..
.XYRX..
.oooo..
@N armr 31 37
IHG...
IIHG..
HIIHG.
HIIIHG
HIIIHG
.HIIHG
.HIIHG
.HIIHG
.HIIHG
.HIIHG
.HIIHG
.HIIHG
.TWVU.
.e32r.
.e32r.
..rr..
@N arml 11 37
...HJJ
..HJJI
.HJJII
.HJJIG
HJJIIG
HJJIIG
HJJIIG
HJJIHG
HJIIG.
.HIIHG
..GGG.
@N BLACK arml 11 37
...HJJ
..HJJI
..HJII
.HJJIG
.HJIIG
.HJIIG
.HJIIG
HJJIG.
HJIIG.
HJIIG.
HJIHG.
HJIHG.
TWVU..
e43r..
e33r..
.rr...
"""
