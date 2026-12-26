"""Her (female body) hats, P1 B7, ROUND 5: eleven hats at rest (her idle frame 0) in all four facings, S E N W, on her
bob and face (the STRAW and the COWBOY stay as locked, hats_f.HAT). Every pixel typed by hand, as positioned runs.

Round 4 (hats_f.HAT) held seven hats of one ramp each, and none passed: their planes were smooth, their crowns small, and
what names a hat (the bill, the band, the ridge) was lost in one facing or another. Round 5 is drawn from what names each
hat, and that part has the second colour slot (hat2: a d f h) wherever the hat has one:
  TRUCKER   a pale stiff front with a badge, a green mesh back (its holes one step down, every third pixel), a broad bill
            that hangs below the crown; from behind the mesh, the opening with her hair in it and the strap
  CAP       a denim crown of six sewn panels; button, badge, bill and strap in mustard
  HARDHAT   a yellow shell, three ribs over its top, a peak in front and a short rim behind
  MINERHAT  the same shell in steel, a leather strap round it and a lamp at the brow
  BEANIE    a knit with a bobble: its ribs run together at the top, a pale zigzag goes round it, its cuff is rolled
  WITCH     a felt cone whose tip has fallen over, a fold's shadow under the bend, a gold band three rows deep with a
            buckle at the brow (the brim is round 4's, hats_f.HAT)
  BERET     one soft puff slumped to her left and back, folds from its stalk, a leather binding
  FEDORA    a pinched crown as wide as her head, a teal ribbon three rows deep, a feather at her left (W, S and N show it),
            the brim down in front and up behind
  TOP       a silk crown a little wider at its top, the top's ellipse seen from every side, a red band, a curled brim
  BUCKET    a sewn canvas crown, a green ribbon, a deep bell of a brim with a stitched ring
The bill, the peak and the feather are where the facing puts them; the round hats (TOP, BUCKET) are one drawing a facing,
moved with her skull (E a column left, W a column right).
How a hat is stored: hats_f.py. Here each row is (row, first column, letters), a later run over an earlier one, '_' leaves
the pixel; the cut (+) is every empty pixel above the hat in its own columns and beside it down to its end's last row
(full()), the brim's shade (-) is typed with each hat. Light from the top left in every facing.
"""
import numpy as np
from core import mix, ramp
import hats_f as HT

T = lambda f, n, i: ramp(f, n)[i]


def full(runs, shade=()):
    """{row: [(col, letters), ..]} -> (0, 0, rows): 48 columns by 64 rows with the cut and the shade marked"""
    g = np.full((64, 48), '.', dtype='<U1')
    for y, v in runs.items():
        for x, t in v:
            for i, c in enumerate(t):
                if c != '_':
                    g[y, x + i] = c
    for y, x, n in shade:
        for i in range(n):
            if g[y, x + i] == '.':
                g[y, x + i] = '-'
    hat = ~np.isin(g, ['.', '-'])
    cols = [x for x in range(48) if hat[:, x].any()]
    xl, xr = cols[0], cols[-1]
    for x in range(48):
        ys = np.nonzero(hat[:, min(max(x, xl), xr)])[0]
        y1 = ys[0] if xl <= x <= xr else ys[-1] + 1
        m = g[:y1, x] == '.'
        g[:y1, x][m] = '+'
    return 0, 0, '\n' + '\n'.join(''.join(q) for q in g[:32]) + '\n'


def L(*rows):
    """runs given as (row, col, letters), later ones over earlier ones"""
    d = {}
    for y, x, t in rows:
        d.setdefault(y, []).append((x, t))
    return d


def moved(q, d):
    return [(a, b + d, c) for a, b, c in q]


def brim(f):
    """round 4's witch brim: its rows 19 to 26"""
    x0, y0, rows = HT.HAT['witch'][f]
    rows = rows.strip('\n').split('\n')
    return [(y0 + j, x0 + i, c) for j, t in enumerate(rows) for i, c in enumerate(t) if y0 + j >= 19 and c not in '.+']


PAL, HAT = {}, {}
# ---- TRUCKER
CREAM={'a':mix(T('cloth','tan',1),T('cloth','olive',2),.4),'d':mix(T('cloth','tan',3),T('cloth','grey',3),.35),'f':mix(T('cloth','tan',4),T('cloth','white',3),.5),'h':mix(T('cloth','white',4),T('cloth','tan',5),.35)}
DEEPG={'I':T('cloth','navy',2),'L':mix(T('cloth','green',3),T('cloth','teal',2),.35),'O':T('cloth','green',4),'P':mix(T('cloth','green',4),T('cloth','moss',5),.38),'S':mix(T('cloth','green',5),T('cloth','mustard',5),.5)}
PAL['trucker'] = {**DEEPG, **CREAM}
CAP={}
CAP['S']=full(L((11,22,'oooo'),
(12,18,'ooooPOLIoooo'),
(13,16,'oohhhhhhhhhhffoo'),
(14,14,'ooPhhhhhhhhhhhfffLoo'),
(15,13,'oPPhhhhhhhhhhhhfffdLIo'),
(16,12,'oPOhhhhhhLOOOLhhhfffdLIo'),
(17,12,'oPPhhhhhLOSPPOLhhfffdLIo'),
(18,11,'oPOPhhhhhhLLLLLhhhfffdLLIo'),
(19,11,'oPPOhhhhhhhhhhhhhfffddLLIo'),
(20,11,'oPOhhhhIIIIIIIIIIIIffdLLIo'),
(21,11,'oooIIIIPSSSSSSSSPPOIIIIooo'),
(22,13,'oPPPSSSSSSSSSPPPPOOOLo'),
(23,13,'oPPPPSSSSSSPPPPPOOOOLo'),
(24,13,'ooOOOOOOOOOOOLLLLLLLoo'),
(25,14,'ooooooooLLLLLooooooo'),
(26,22,'ooooo')),[(25,13,1),(25,34,1),(26,14,8),(26,27,7),(27,22,5)])
CAP['E']=full(L((11,21,'oooo'),
(12,17,'ooooPOLIoooo'),
(13,15,'ooPOPPOPhhhhffoo'),
(14,13,'ooPPOPPOPOhhhhhhffoo'),
(15,12,'oPPOPPOPPOhhhhhhhfffdo'),
(16,11,'oPOPPOPPOPOhhhhhhhfffddo'),
(17,11,'oPPOPPOPOOLhhhhhhfffLOdo'),
(18,11,'oPOPPOPOPOLhhhhhhffLPOdo'),
(19,11,'oOPPOPOOLOLhhhhhhfffLLdo'),
(20,11,'oPOPOOPOLOLhhhhhffffdddoooo'),
(21,11,'oOPOOPOLOOLhhhhhffdIISSSSPPooo'),
(22,11,'oPPPPPPPPOOhhhhffdIISSSSSPPPPOoo'),
(23,11,'oooooooooooooooooIIOOOOOPPPPPPOo'),
(24,27,'ooLLLLLLLLLLLLOo'),
(25,29,'ooooooooooooo')),[(24,25,2),(25,27,2),(26,27,7)])
CAP['W']=full(L((11,23,'oooo'),
(12,19,'ooooPOLIoooo'),
(13,17,'oohhhhffPOPOLLoo'),
(14,15,'oohhhhhhffPOPOOLOLoo'),
(15,14,'ohhhhhhhhffPOOPOOLOLIo'),
(16,13,'ohhhhhhhhhffPOPOOLOOLLIo'),
(17,13,'ohOLhhhhhhffOOPOOLOLOLIo'),
(18,13,'ohOPLhhhhhffPOOLOOLOLLIo'),
(19,13,'ohLLhhhhhfffOOLOOLOLLIIo'),
(20,10,'oooohhhhhhhhfffOLOOLOLLLIIo'),
(21,7,'oooSSSSPPIIhhhhhfffOOLOLOLLIIo'),
(22,5,'ooPSSSSSPPPPIIhhhfffPPPPPPPPOOOo'),
(23,5,'oPPPPPPPOOOOOIIooooooooooooooooo'),
(24,5,'oPLLLLLLLLLooooo'),
(25,6,'oooooooooo')),[(24,21,2),(25,16,5),(26,14,7)])
CAP['N']=full(L((11,22,'oooo'),(12,18,'ooooPOLIoooo'),(13,16,'ooPPOPPLOPOOLLoo'),(14,14,'ooPPOPPOPLOPOOLOLLoo'),(15,13,'oPOPPOPPOPLPOOPOOLOLLo'),
(16,12,'oPPOPPOPPOPLOOPOOLOLLLIo'),(17,12,'oPOPPOPPOPPLOOPOOPOLLOIo'),(18,11,'oPPOPPOPPOooooooOOOLOOLLIo'),(19,11,'oPOPPOPOoo______ooOLOLLLIo'),
(20,11,'oPPOPOPOo________oOLOLLIIo'),(21,11,'oPOPOPOOohhhhffddoOLOLLIIo'),(22,11,'oOPOOPOOooooooooooLOLLLIIo'),(23,11,'oPPPPPPPPPPPPPPPPOOOOOOOOo'),(24,11,'o'*26)),[(19,21,6)])
HAT['trucker'] = CAP
# ---- BEANIE: a knit hat with a pom, ribs that run together at the crown, a pale zigzag round it, a rolled rib cuff
PAL['beanie']=dict(HT.HAT_PAL['beanie'],L=mix(T('cloth','denim',4),T('cloth','denim',3),.1),a=CREAM['a'],d=mix(T('cloth','grey',3),T('cloth','tan',3),.5),f=CREAM['f'],h=CREAM['h'])
pom=lambda x,y=6:[(y,x+2,'oooooo'),(y+1,x,'oohhhhffoo'),(y+2,x,'ohhhfhffdo'),(y+3,x,'ohfhhffdfo'),(y+4,x,'offhffdfdo')]
B={}
topS=[(11,17,'ooPoffddddoOoo'),(12,15,'ooPPLPPooooOOLOLoo'),(13,13,'ooPOPPPOPPLOOLOOLLILoo'),(14,12,'oPPOPPPOPPPLOOOLOOILILLo'),
(15,11,'ohhhhhhhhhhhhffffffffddddo'),(16,11,'ohPhhhPhhhPhhfOfffOffdLddo'),(17,10,'oPPPPhPPPhPPPhOOOfOOOdLLLdIo'),
(18,10,'oPPOPPPOPPPOPOOLOOOLOLLILLIo'),(19,10,'oOPOPPPOPPPOOOOLOOOLLLLILLIo'),(20,9,'oo'+'I'*26+'oo'),(21,9,'oSSSSSSSPPPPPPPPPOOOOOOLLLLLLo')]
rib='oPPLPPLPPLPPLPOLOOLOOLOLILLIIo'
B['S']=full(L(*pom(19),*topS,(22,9,rib),(23,9,rib),(24,9,rib),(25,9,'oOOLOOLO'+'o'*14+'LILLIIIo'),(26,9,'o'*8),(26,31,'o'*8)))
B['N']=full(L(*pom(19),*topS,(22,9,rib),(23,9,rib),(24,9,rib),(25,9,'oooooo'+'OOLOOLOOLOOLLILLII'+'oooooo'),(26,15,'o'*18)))
rE='oPPLPPLPPLPPLPOLOOLOOLOLLIo'
B['E']=full(L(*pom(18),(11,16,'ooPoffddddoOoo'),(12,14,'ooPPLPPooooOOLOLoo'),(13,12,'ooPOPPPOPPLOOLOOLLILoo'),(14,11,'oPPOPPPOPPPLOOOLOOILILLo'),
(15,11,'ohhhhhhhhhhhfffffffddddo'),(16,10,'ohPhhhPhhhPhhfOfffOfddLdo'),(17,10,'oPPPhPPPhPPPhOOOfOOLdLLLo'),(18,10,'oPPOPPPOPPPOOOLOOOLLLILIo'),
(19,10,'oOPOPPPOPPPOOOIIIIIIIIIIoo'),(20,9,'ooIIIIIIIIIIIIIPPPPOOOOLLLo'),(21,9,'oSSSSSSSPPPPPPPLPOLOOLOLLIo'),(22,9,rE),(23,9,rE),
(24,9,'oPPLPPLPPLPPLPOLOO'+'o'*9),(25,9,'oOOLOOLOOLO'+'o'*8),(26,9,'o'*12)))
rW='oPPLPPLPPLPPLPOLOOLOOLILLIo'
B['W']=full(L(*pom(20),(11,18,'ooPoffddddoOoo'),(12,16,'ooPPLPPooooOOLOLoo'),(13,14,'ooPOPPPOPPLOOLOOLLILoo'),(14,13,'oPPOPPPOPPPLOOOLOOILILLo'),
(15,13,'ohhhhhhhhhhhfffffffddddo'),(16,13,'ohPhhhPhhhPhhfOfffOfddLdo'),(17,13,'oPPPhPPPhPPPhOOOfOOLdLLLo'),(18,13,'oPPOPPPOPPPOOOLOOOLLLILIo'),
(19,12,'ooIIIIIIIIIIOOOOLOOOLLLILo'),(20,12,'oSSSSSPPPPPP'+'I'*13+'oo'),(21,12,'oPPLPPLPPLPPPPPOOOOOLLLLLLo'),(22,12,rW),(23,12,rW),
(24,12,'o'*9+'LPPLPOLOOLOOLILLIo'),(25,20,'o'*8+'LOOLOLILLIo'),(26,27,'o'*12)))
HAT['beanie']=B
# ---- WITCH: a bent felt cone, its tip fallen over, a gold band with a buckle at the front; the wide brim as in round 4
PAL['witch']=dict(HT.HAT_PAL['witch']); Wt={}
coneR=[(2,31,'oooooo'),(3,29,'ooSSPPOoo'),(4,27,'ooSSPPPPOLLo'),(5,25,'ooSSPPPPOLIILLo'),(6,23,'ooSSPPPPOLIooOLIo'),(7,22,'oSSPPPPPOLIo'),(7,36,'oLIo'),(8,21,'oSSPPPPPOLIIo'),(8,37,'oo'),
(9,20,'oSPPPPPIIIIoo'),(10,19,'oSPPPIISPPOLIo'),(11,18,'oSPPPPPPPPOOLIo'),(12,17,'oSPPPPPPPPPOOLLIo'),(13,16,'oSPPPPPPPPPPOOLLIo'),(14,15,'oSPPPPPPPPPPPOOLLIo')]
coneL=[(2,11,'oooooo'),(3,10,'ooSSPPPoo'),(4,9,'oLPSSPPPPPoo'),(5,8,'oLLIIOPSSPPPOoo'),(6,8,'oLLIooILOPSSPPPoo'),(7,8,'oLIo'),(7,14,'oILOPSSPPPOo'),(8,9,'oo'),(8,14,'oIILOPSSPPPOo'),
(9,15,'ooIIIILPSPPOo'),(10,15,'oSPIIIIOPPPOLo'),(11,15,'oSPPPPPPPPOOLIo'),(12,14,'oSPPPPPPPPPOOLLIo'),(13,14,'oSPPPPPPPPPPOOLLIo'),(14,14,'oSPPPPPPPPPPPOOLLIo')]
Wt['S']=full(L(*brim('S'),*coneR,(15,14,'ohhhhffIhhhhIffffddao'),(16,8,'oooooo'+'ohhffffIhIIhIfffddaao'+'oooooo'),(17,7,'ooSPPPP'+'offffffIhhhhIfddaaaao'+'OOLLLoo'),(18,6,'oSPPPPPP'+'o'*21+'OLLLLOo')))
Wt['E']=full(L(*brim('E'),*coneL,(15,13,'ohhhhfffffffffIhhIdao'),(16,8,'ooooo'+'ohhfffffffffffIhdIdao'+'ooooooo'),(17,7,'ooSPPP'+'offffffffffdddIhhIaao'+'OOLLLLoo'),(18,6,'oSPPPPP'+'o'*21+'OOLLLLOo')))
Wt['N']=full(L(*brim('N'),*coneL,(15,13,'ohhhhfffffffffffdddao'),(16,8,'ooooo'+'ohhfffffffffffddddaao'+'ooooooo'),(17,7,'ooSPPP'+'offffffffffdddddaaaao'+'OOLLLLoo'),(18,6,'oSPPPPP'+'o'*21+'OOLLLLOo')))
Wt['W']=full(L(*brim('W'),*[(y,x+1,t) for y,x,t in coneR],(15,15,'ohIhhIhhhfffffffdddao'),(16,9,'oooooo'+'ohIhdIhffffffffdddaao'+'oooooo'),(17,8,'ooSPPPP'+'ofIhhIffffffffddaaaao'+'OOLLLoo'),(18,7,'oSPPPPPP'+'o'*21+'OLLLLOo')))
HAT['witch']=Wt
# ---- BERET: one soft wool puff slumped to her left and back, folds from its stalk, a leather binding round the brow
PAL['beret']=dict(HT.HAT_PAL['beret'],a=T('wood','dark',1),d=T('wood','dark',2),f=T('wood','dark',3),h=T('wood','dark',4)); Be={}
Be['S']=full(L((8,21,'oooo'),(9,21,'oPOo'),(10,16,'oooooPPOooooooo'),(11,13,'oooSSSPPPPPLPPPPOOooo'),(12,11,'ooSSSSPPPPPLPPPPPOOOOLLoo'),(13,10,'oSSSPPPPPPPLPPPPPPOLOOOOLLoo'),(14,10,'oSSPPPPPPPLPPPPPPPOOLOOOOLLLo'),
(15,9,'oPSPPPPPPPLPPPPPPOOOOLOOOOLLLIo'),(16,9,'oPPPPPPPPOOPPPPOOOOOOOLOOOLLLIo'),(17,9,'oOPPPPPOOOOOOOOOOOOOOOOLOOLLLLIo'),(18,10,'oOOOOOOOOOOOOLLLLLLLLLLLLLLLLIo'),(19,11,'oLLLLIIIIIIIIIIIIIIILLLLLLLIIo'),
(20,11,'ofhhhhhhhffffffffffdddILLLLIIo'),(21,11,'o'+'a'*21+'IILLLIIo'),(22,11,'o'*22+'oIILLIIo'),(23,34,'ooIIIoo'),(24,36,'ooo')),[(23,12,22),(24,34,2),(24,39,1)])
Be['N']=full(L((8,23,'oooo'),(9,23,'oPOo'),(10,17,'oooooooPPOoooooo'),(11,14,'oooSSSSPPPPLPPPPOOOoo'),(12,12,'ooSSSSPPPPPPPLPPPPOOOLLoo'),(13,10,'ooSSSSPPPPPLPPPPPPLPOOOOLLLo'),(14,9,'oSSSSPPPPPLPPPPPPPPLOOOOLLLIo'),
(15,8,'oSSSPPPPPPLPPPPPPPPPOLOOOOLLLIo'),(16,8,'oSSPPPPPPPLPPPPPPPOOOLOOOOLLLIo'),(17,7,'oPSPPPPPPOOPPPPOOOOOOOOOOOLLLLIo'),(18,7,'oPPPPPPPOOOOOOOOOOLLLLLLLLLLLIo'),(19,7,'oPPPPPPOLLLIIIIIIIIIIIIIIIIIIo'),
(20,7,'oPPPPPOIhhhhhhhfffffffffdddddo'),(21,7,'oOPPPOLI'+'a'*21+'o'),(22,7,'oOOOLLIo'+'o'*22),(23,7,'ooLLLoo'),(24,9,'ooo')),[(23,14,22),(24,8,1),(24,12,2)])
Be['E']=full(L((8,24,'oooo'),(9,24,'oPOo'),(10,18,'oooooooPOooooo'),(11,15,'oooSSSSPPPPLPPPOOoo'),(12,13,'ooSSSSPPPPPPLPPPPOOOoo'),(13,11,'ooSSSSPPPPPLPPPPPPLPOOLLo'),(14,9,'ooSSSPPPPPLPPPPPPPPLOOOLLIo'),
(15,8,'oSSSPPPPPPLPPPPPPPOOLOOLLLIo'),(16,7,'oSSPPPPPPPLPPPPPOOOOOLOOLLLIo'),(17,7,'oSPPPPPPPOOPPPOOOOOOOOOOLLLIo'),(18,7,'oPPPPPPPOOOOOOOOLLLLLLLLLLIo'),(19,7,'oPPPPPPOOLLLIIIIIIIIIIIIIIoo'),
(20,7,'oPPPPPOOLIhhhhhhfffffffddddo'),(21,7,'oOPPPPOLLI'+'a'*17+'o'),(22,7,'oOOOOLLLIo'+'o'*18),(23,7,'ooOLLLLIoo'),(24,9,'oooooo')),[(23,17,17),(24,8,1),(24,15,1)])
Be['W']=full(L((8,20,'oooo'),(9,20,'oPOo'),(10,16,'oooooPOooooooo'),(11,14,'ooSSSSPPPLPPPPOOooo'),(12,13,'ooSSSPPPPLPPPPPPOOOLoo'),(13,12,'oSSSPPLPPPPPPPLPPOOOLLLoo'),(14,12,'oSSPPPLPPPPPPPPLPPOOOOLLLoo'),
(15,12,'oSPPPLPPPPPPPPPOLOOOOOOLLLIo'),(16,12,'oSPPPLPPPPPPPOOOLOOOOOOOLLLIo'),(17,12,'oPPPPPPPOOOOOOOOOOOOOOOOLLLIo'),(18,13,'oPPOOOOOOOOLLLLLLLOOOOOLLLIo'),(19,13,'ooIIIIIIIIIIIIIILLLOOOOLLLIo'),
(20,13,'ohhhhhhhhffffffdddILLOOOLLIo'),(21,13,'o'+'a'*17+'IILLOLLIIo'),(22,13,'o'*18+'oILLLLLIIo'),(23,31,'ooILLLIIoo'),(24,33,'oooooo')),[(23,14,17),(24,32,1),(24,39,1)])
HAT['beret']=Be
# ---- FEDORA: a pinched felt crown as wide as her head, a red ribbon three rows deep, a feather in it at her left, the brim snapped down in front and up behind
PAL['fedora']=dict(HT.HAT_PAL['fedora'],I='#262530',a=T('cloth','oxblood',2),d=T('cloth','red',2),f=T('cloth','red',3),h=mix(T('cloth','red',4),T('cloth','mustard',5),.25)); Fe={}
fS=[(9,17,'ooooo'),(9,26,'ooooo'),(10,16,'oSSPPPooooOOOLLo'),(11,15,'oSSPPPPLIILOOOOLLo'),(12,15,'oSPPPPPLIILOOOOLIo')]
band=[(16,14,'ohhhhfffffffffddddao'),(17,14,'ohhffffffffffdddddao'),(18,14,'offffffffffddddddaao')]
Fe['S']=full(L(*fS,(13,14,'oSPPPPPPOLLOOOOOOLIo'),(14,14,'oSPPPLPPPOOOOOLOOLIo'),(15,14,'oSPPPLLPPOOOOLLOOLIo'),*band,(17,10,'oooo'),(17,34,'oooo'),(18,8,'ooSPPP'),(18,34,'OOLLoo'),(19,7,'oSSPPPP'+'o'*20+'OOLLLLo'),
(20,7,'oPSSSPPPPPPPPPPPPPPPOOOOOOOOLLLLLo'),(21,7,'ooIPPSSSSSSSSPPPPPPPPOOOOOOOLLLIoo'),(22,9,'oooIIPPPPPPPPPPPPOOOOOOLLIIooo'),(23,12,'ooooIIIIIIIIIIIIIIIIoooo'),(24,16,'o'*16),
(8,36,'oo'),(9,35,'ohho'),(10,34,'ohhfo'),(11,33,'ohhfdo'),(12,33,'ohffdo'),(13,33,'ohfdo'),(14,33,'offdo'),(15,33,'ofdo'),(16,33,'odo')),[(22,7,2),(22,39,2),(23,9,3),(23,36,3),(24,11,5),(24,32,5),(25,16,16)])
Fe['N']=full(L(*fS,(13,14,'oSPPPPPPPOLOOOOOOLIo'),(14,14,'oSPPPPPPPOLOOOOOOLIo'),(15,14,'oSPPPPPPPOOOOOOOLLIo'),*band,(17,10,'oooo'),(17,34,'oooo'),(18,8,'ooSSPP'),(18,34,'OOLLoo'),(19,7,'oSSSPPP'+'o'*20+'OOLLLLo'),
(20,7,'oSSSSSSSSPPPPPPPPPPPPPOOOOOOOLLLLo'),(21,7,'oP'+'L'*23+'IIIIIIILo'),(22,8,'oo'+'O'*18+'L'*10+'oo'),(23,10,'o'*28),
(8,10,'oo'),(9,9,'ohho'),(10,9,'ohhfo'),(11,9,'ohhffo'),(12,9,'ohhffo'),(13,10,'ohhfo'),(14,10,'ohhfo'),(15,11,'ohfo'),(16,12,'oho')),[(23,8,2),(23,38,2),(24,12,24)])
Fe['E']=full(L((9,24,'ooooooo'),(10,15,'oooooooooSPPOOLLo'),(11,14,'oSSPPPPPPLPPPOOOLLo'),(12,13,'oSPPPPPPPPLLPPOOOLIo'),(13,13,'oSPPPPPPPPOLLOOLLLIo'),(14,12,'oSPPPPPPPPPOOLLOOOLLIo'),(15,12,'oSPPPPPPPPOOOOOOOOLLIo'),
(16,12,'ohhhhhffffffffffddddao'),(17,12,'ohhfffffffffffddddddao'),(18,12,'offffffffffddddddddaao'),(17,5,'oooo'),(18,4,'oPSPoooo'),(19,4,'oISSPPPP'+'o'*22+'oooo'),(20,5,'oIIPSSSPPPPPPPPPPPPPOOOOOOOOOOLLLoo'),
(21,6,'ooIIIPPPPPPPPPPPPOOOOOOOOOOLLLLLLLoo'),(22,8,'ooooo'+'I'*20+'OOOLLLLLLo'),(23,13,'o'*19+'IIIIIIILLLo'),(24,32,'o'*10)),[(24,13,19),(25,28,6)])
Fe['W']=full(L((9,17,'ooooooo'),(10,16,'oSSPPPPOooooooooo'),(11,15,'oSSPPLPPPPPPOOOOLLo'),(12,15,'oSPPPLLPPPPPPOOOOLIo'),(13,15,'oSSPPLLOPPPPOOOOOLIo'),(14,14,'oSPPPOLLPPPPPOOOOOLLIo'),(15,14,'oSPPPPPPPPPPOOOOOOLLIo'),
(16,14,'ohhhhhfffffffffddddaao'),(17,14,'ohhhfffffffffddddddaao'),(18,14,'offffffffffdddddddaaao'),(17,39,'oooo'),(18,36,'ooooOOLo'),(19,10,'oooo'+'o'*22+'OOOOLLIo'),(20,8,'ooSSSSSPPPPPPPPPPPPPOOOOOOOOLLLLIIo'),
(21,6,'ooSSSSSSPPPPPPPPPPPPOOOOOOOOLLLLIIoo'),(22,5,'oSSPPPPPOO'+'I'*21+'oooo'),(23,5,'oPPPIIIIIII'+'o'*20),(24,6,'o'*10),
(7,31,'ooo'),(8,30,'ohhfo'),(9,29,'ohhhfo'),(10,28,'ohhffdo'),(11,28,'ohhfdo'),(12,27,'ohhffo'),(13,27,'ohhfo'),(14,27,'ohfo'),(15,27,'oho')),[(24,16,19),(25,14,6)])
HAT['fedora']=Fe
# ---- TOP HAT: a tall silk crown a little wider at its top, the top's ellipse seen from every side, a red band, a curled brim
PAL['top']=dict(HT.HAT_PAL['top'],a=T('cloth','red',1),d=T('cloth','red',2),f=T('cloth','red',3),h=mix(T('cloth','red',4),T('cloth','mustard',5),.2))
tall='oPSPOOOOOOOOOOOLLLIo'
tp=[(5,17,'o'*14),(6,14,'oooSSSPPPPPPPOOOOooo'),(7,13,'oSSSPPPPPPPPPPOOOOOOLo'),(8,13,'ooSSPPPPPPPPPOOOOOLLoo'),(9,13,'oPoooSPPPPPPPOOOOoooIo'),(10,13,'oPSP'+'o'*14+'LLIo'),(11,13,'oPSPOOOOOOOOOOOOLLLLIo'),
(12,14,tall),(13,14,tall),(14,14,tall),(15,14,tall),(16,13,'oohhhhffffffffffdddaoo'),(17,14,'ohhffffffffffdddddao'),(18,13,'offfffffffffddddddaaao'),
(16,9,'oo'),(16,36,'ooo'),(17,8,'oSSooo'),(17,34,'ooOLLo'),(18,8,'oPSSo'),(18,35,'oOLLo'),(19,8,'oLPPSS'+'o'*20+'OOLLLo'),(20,8,'ooLPPSSSSPPPPPPPPPPOOOOOOOLLLLoo'),(21,10,'oooIIPPPPPPPPPPPOOOOOOIIIooo'),(22,13,'oooIIIIIIIIIIIIIIIIooo'),(23,16,'o'*16)]
sh=[(21,8,2),(21,38,2),(22,10,3),(22,35,3),(23,13,3),(23,32,3),(24,16,16)]
HAT['top']={'S':full(L(*tp),sh),'N':full(L(*tp),sh),'E':full(L(*moved(tp,-1)),moved(sh,-1)),'W':full(L(*moved(tp,1)),moved(sh,1))}
# ---- MINERHAT: a steel shell with a raised keel, a lamp on a leather strap, a peak in front
HARD={'I':'#3c2212','L':'#c07f28','O':'#e0a531','P':'#f0c247','S':'#fff0b4','a':T('cloth','black',1),'d':T('cloth','black',3),'f':T('cloth','grey',3),'h':T('cloth','grey',4)}; Hh={}
dome=[(9,18,'o'*12),(10,15,'oooSPLSSPPOLOOLooo'),(11,13,'ooSSPPPLSSPPPOLOOOOLoo'),(12,12,'oSSSPPPPLSPPPPOLOOOOOLLo'),(13,11,'oSSSPPPPPLSPPPPOLOOOOOOLLo'),(14,11,'oSSPPPPPPLPPPPOOLOOOOOLLLo')]
Hh['S']=full(L(*dome,(15,10,'odffffdddd'+'o'*8+'dddddaaaao'),(16,10,'oaddddddda'+'o'*8+'aaaaaaaaao'),(17,10,'oPPPPPPPPP'+'o'*8+'OOOOOLLLLo'),(18,10,'oOPPPPPPPPPLooooLOOOOLLLLIIo'),
(12,22,'oooo'),(13,20,'oofhhfoo'),(14,20,'ofSSSSdo'),(15,20,'ohSSSSdo'),(16,20,'ohSSShdo'),(17,20,'oofhddoo'),
(19,8,'ooo'+'I'*26+'ooo'),(20,7,'oSSSSSSSPPPPPPPPPPPPPOOOOOOOOLLLLo'),(21,7,'ooPPPPPSSSSSSPPPPPPPPOOOOOOOLLLLoo'),(22,9,'oooIIILOOOOOOOOOOOOOOLLIIIIooo'),(23,12,'oooIIIIIIIIIIIIIIIIIIooo'),(24,15,'o'*18)),[(22,7,2),(22,39,2),(23,9,3),(23,36,3),(24,12,3),(24,33,3),(25,15,18)])
Hh['N']=full(L(*dome,(15,10,'offffffffdddddddddddddaaaaao'),(16,10,'oddddddddddd'+'a'*15+'o'),(17,10,'oPPPPPPPPPLPPPPPOLOOOOOLLLLo'),(18,10,'oOPPPPPPPPLPPPPOOLOOOOLLLLIo'),
(19,8,'ooo'+'I'*26+'ooo'),(20,8,'oSSSSSSPPPPPPPPPPPPOOOOOOOLLLLLo'),(21,8,'oo'+'O'*19+'L'*9+'oo'),(22,10,'o'*28)),[(22,8,2),(22,38,2),(23,11,26)])
Hh['E']=full(L((9,16,'o'*13),(10,14,'ooSSSSPPPPPOOOOoo'),(11,12,'ooSLLLLLLLLLLLLLLLIoo'),(12,11,'oSSSPPPPPPPPPPOOOOOLLLo'),(13,11,'oSSPPPPPPPPPPPOOOOOOLLLo'),(14,10,'oSSPPPPPPPPPPPOOOOOOOLLLo'),(15,10,'o'+'ffffffddddddddddddaaaaa'+'o'),(16,10,'o'+'d'*10+'a'*13+'o'),
(17,10,'oPPPPPPPPPPPOOOOOOOOLLLLo'),(18,10,'oOPPPPPPPPOOOOOOOOOLLLLIo'),(12,34,'oooo'),(13,33,'offhoo'),(14,33,'offhSo'),(15,33,'offhSo'),(16,33,'oddhSo'),(17,33,'oaafoo'),(18,34,'oooo'),
(19,8,'ooo'+'I'*24+'oooooo'),(20,8,'oSSPPPPPPPPPPPPPOOOOOOOOOOOOOOLLLoo'),(21,8,'o'+'I'*21+'OOOOOOOOLLLLLo'),(22,8,'o'*22+'IIIIIIIILLLLo'),(23,30,'o'*12)),[(23,10,20),(24,27,7)])
Hh['W']=full(L((9,19,'o'*13),(10,17,'ooSSSSPPPPPOOOOoo'),(11,15,'ooSSLLLLLLLLLLLLLIIoo'),(12,14,'oSSSPPPPPPPPPPOOOOOLLLo'),(13,13,'oSSPPPPPPPPPPPOOOOOOLLLo'),(14,13,'oSSPPPPPPPPPPPOOOOOOOLLLo'),(15,13,'o'+'ffffffddddddddddddaaaaa'+'o'),(16,13,'o'+'d'*10+'a'*13+'o'),
(17,13,'oPPPPPPPPPPPOOOOOOOOLLLLo'),(18,13,'oOPPPPPPPPOOOOOOOOOLLLLIo'),(12,10,'oooo'),(13,9,'oohffo'),(14,9,'oSShfo'),(15,9,'oSShfo'),(16,9,'oSShdo'),(17,9,'oofddo'),(18,10,'oooo'),
(19,7,'oooooo'+'I'*24+'ooo'),(20,5,'ooSSSSSPPPPPPPPPPPPPOOOOOOOOOOLLLLo'),(21,4,'oSSPPPPPPOOOOO'+'I'*21+'o'),(22,5,'oPPLLIIIIIIII'+'o'*22),(23,6,'o'*12)),[(23,18,20),(24,14,7)])
HAT['minerhat']=Hh
PAL['minerhat']={'I':'#23262f','L':'#646c76','O':'#87909a','P':'#a8b0b4','S':'#fff0b4','a':T('wood','dark',1),'d':T('wood','dark',3),'f':T('wood','light',2),'h':T('wood','light',4)}
# the beret's binding a step lighter, the fedora's ribbon and feather teal (red reads as a lock of her hair)
PAL['beret'].update(a='#32221a',d=T('wood','dark',3),f=T('wood','dark',4),h=T('wood','light',3))
PAL['fedora'].update(a=T('cloth','teal',1),d=T('cloth','teal',2),f=T('cloth','teal',3),h=mix(T('cloth','teal',5),T('cloth','white',4),.15))
# ---- CAP: a baseball cap: a denim crown of six panels, a mustard button, badge, bill and strap
NAVY={'I':'#1a2030','L':T('cloth','navy',2),'O':T('cloth','navy',3),'P':mix(T('cloth','navy',4),T('cloth','denim',3),.35),'S':T('cloth','denim',4)}
MUST={'a':T('cloth','ochre',1),'d':T('cloth','ochre',3),'f':mix(T('cloth','mustard',4),T('cloth','ochre',4),.4),'h':T('cloth','mustard',5)}
PAL['cap']={**NAVY,**MUST}
c={}
c['S']=full(L((11,22,'oooo'),(12,18,'oooohffdoooo'),(13,16,'ooPPPPPLOOOOLLoo'),(14,14,'ooSPPPPPPLOOOOOOLLoo'),(15,13,'oSPPLPPPPPLOOOOLOOLLIo'),(16,12,'oSPPLPPPP'+'PhhhfO'+'OOLOOLLI'+'o'),(17,12,'oSPPLPPPP'+'hhIIff'+'OOLOOLLIo'),
(18,11,'oOPPLPPPPP'+'hhIIfd'+'OOOLOOLLI'+'o'),(19,11,'oOPPLPPPPP'+'PhffdO'+'OOOLOOLLI'+'o'),(20,11,'oOPLOOOIIIIIIIIIIIIOOLLLIo'),(21,11,'oooIIIIhhhhhhhhhhffIIIIooo'),(22,13,'ohhhhhhhhhhhhfffffdddo'),(23,13,'offhhhhhhhhhfffffddddo'),
(24,13,'oohhhhhhhhhhhhhhhhffoo'),(25,14,'oooooooohhhhhooooooo'),(26,22,'ooooo')),[(25,13,1),(25,34,1),(26,14,8),(26,27,7),(27,22,5)])
c['E']=full(L((11,21,'oooo'),(12,17,'oooohffdoooo'),(13,15,'ooSPPPPLPPPOOOoo'),(14,13,'ooSPPPPPLPPPPOOOLLoo'),(15,12,'oSSPPPPPPLPPPPPOOOLLLo'),(16,11,'oSSPPPPPPLPPPPPPOOOOLLLo'),(17,11,'oSPPPPPPPLPPPPPOOOOhffdo'),(18,11,'oSPPPPPPPLPPPPOOOOOhfddo'),
(19,11,'oPPPPPPPOLOPPOOOOOOLdLLo'),(20,11,'oPPPPPPOOLOOOOOOOLLLLLIoooo'),(21,11,'oOPPPOOOOLOOOOOOLLLIIhhhhffooo'),(22,11,'oIIIIIIIIIIIIIIIIIIhhhhhffffddoo'),(23,11,'o'*17+'IIfffffhhhhhddo'),(24,27,'ooaaaaaaaaaaaado'),(25,29,'o'*13)),[(24,25,2),(25,27,2),(26,27,7)])
c['W']=full(L((11,23,'oooo'),(12,19,'oooohffdoooo'),(13,17,'ooSSPPPPLOOOOLoo'),(14,15,'ooSSPPPPPPLPOOOOLLoo'),(15,14,'oSSPPPPPPPPLPPOOOLLLIo'),(16,13,'oSSPPPPPPPPPLPPOOOOLLLIo'),(17,13,'ohhfPPPPPPPPLPOOOOOLLLIo'),(18,13,'ohffPPPPPPPOLOOOOOOLLLIo'),
(19,13,'oPfPPPPPPPOOLOOOOOLLLIIo'),(20,10,'ooooPPPPPPPPOOOLOOOOOLLLIIo'),(21,7,'ooohhhhhhfIIOOOOOOOLOOOLLLLIIo'),(22,5,'oohhhhhhhhhfIIIIIIIIIIIIIIIIIIIo'),(23,5,'ohhhhhfffffffII'+'o'*17),(24,5,'ofaaaaaaaaaooooo'),(25,6,'o'*10)),[(24,21,2),(25,16,5),(26,14,7)])
c['N']=full(L((11,22,'oooo'),(12,18,'oooohffdoooo'),(13,16,'ooSPPPPLOOOOLLoo'),(14,14,'ooSPPPPPPLOOOOOOLLoo'),(15,13,'oSPPLPPPPPLOOOOLOOLLIo'),(16,12,'oSPPLPPPPPPLOOOOOLOOLLIo'),(17,12,'oSPPLPPPPPPLOOOOOLOOLLIo'),(18,11,'oOPPLPPPPPooooooOOOLOOLLIo'),(19,11,'oOPPLPPPooo____oooOLOOLLIo'),(20,11,'oOPPLPPPoo______ooOLOOLLIo'),(21,11,'oOPLOPPPohhhhffddoOLLOLLIo'),(22,11,'oOPLOOOOooooooooooOLLLLLIo'),(23,11,'oIIIIIIIIIIIIIIIIIIIIIIIIo'),(24,11,'o'*26)),[(19,21,6)])
HAT['cap']=c
# ---- HARDHAT: the shell alone, its three ribs over the top to the peak
PAL['hardhat']={k:HARD[k] for k in 'ILOPS'}; h={}
base=[(19,8,'ooo'+'I'*26+'ooo'),(20,7,'oSSSSSSSPPPPPPPPPPPPPOOOOOOOOLLLLo'),(21,7,'ooPPPPPSSSSSSPPPPPPPPOOOOOOOLLLLoo'),(22,9,'oooIIILOOOOOOOOOOOOOOLLIIIIooo'),(23,12,'oooIIIIIIIIIIIIIIIIIIooo'),(24,15,'o'*18)]
ds=[*dome,(15,10,'oSSPPPPPPPLPPPPOOLOOOOOOLLLo'),(16,10,'oSPPPPPPPPLPPPOOOLOOOOOLLLLo'),(17,10,'oPPPPPPPPPLPPPPPOLOOOOOLLLLo'),(18,10,'oOPPPPPPPPLPPPPOOLOOOOLLLLIo')]
h['S']=full(L(*ds,*base),[(22,7,2),(22,39,2),(23,9,3),(23,36,3),(24,12,3),(24,33,3),(25,15,18)])
h['N']=full(L(*ds,(19,8,'ooo'+'I'*26+'ooo'),(20,8,'oSSSSSSPPPPPPPPPPPPOOOOOOOLLLLLo'),(21,8,'oo'+'O'*19+'L'*9+'oo'),(22,10,'o'*28)),[(22,8,2),(22,38,2),(23,11,26)])
h['E']=full(L((9,16,'o'*13),(10,14,'ooSSSSPPPPPOOOOoo'),(11,12,'ooSLLLLLLLLLLLLLLLIoo'),(12,11,'oSSSPPPPPPPPPPOOOOOLLLo'),(13,11,'oSSPPPPPPPPPPPOOOOOOLLLo'),(14,10,'oSSPPPPPPPPPPPOOOOOOOLLLo'),(15,10,'oSPPPPPPPPPPPOOOOOOOOLLLo'),(16,10,'oSPPPPPPPPPPPOOOOOOOLLLLo'),
(17,10,'oPPPPPPPPPPPOOOOOOOOLLLLo'),(18,10,'oOPPPPPPPPOOOOOOOOOLLLLIo'),(19,8,'ooo'+'I'*24+'oooooo'),(20,8,'oSSPPPPPPPPPPPPPOOOOOOOOOOOOOOLLLoo'),(21,8,'o'+'I'*21+'OOOOOOOOLLLLLo'),(22,8,'o'*22+'IIIIIIIILLLLo'),(23,30,'o'*12)),[(23,10,20),(24,27,7)])
h['W']=full(L((9,19,'o'*13),(10,17,'ooSSSSPPPPPOOOOoo'),(11,15,'ooSSLLLLLLLLLLLLLIIoo'),(12,14,'oSSSPPPPPPPPPPOOOOOLLLo'),(13,13,'oSSPPPPPPPPPPPOOOOOOLLLo'),(14,13,'oSSPPPPPPPPPPPOOOOOOOLLLo'),(15,13,'oSSPPPPPPPPPPOOOOOOOOLLLo'),(16,13,'oSPPPPPPPPPPPOOOOOOOLLLLo'),
(17,13,'oPPPPPPPPPPPOOOOOOOOLLLLo'),(18,13,'oOPPPPPPPPOOOOOOOOOLLLLIo'),(19,7,'oooooo'+'I'*24+'ooo'),(20,5,'ooSSSSSPPPPPPPPPPPPPOOOOOOOOOOLLLLo'),(21,4,'oSSPPPPPPOOOOO'+'I'*21+'o'),(22,5,'oPPLLIIIIIIII'+'o'*22),(23,6,'o'*12)),[(23,18,20),(24,14,7)])
HAT['hardhat']=h
# ---- BUCKET: a sewn canvas hat: a flat top with its seam, a green ribbon, a deep bell of a brim with a stitched ring
PAL['bucket']=dict(HT.HAT_PAL['bucket'],I='#30261c',a=T('cloth','olive',1),d=T('cloth','olive',2),f=T('cloth','olive',3),h=T('cloth','olive',4))
bk=[(12,15,'o'*18),(13,13,'ooSSSPPPPPPPPPPOOOOLoo'),(14,12,'ooLLLLLLLLLLLLLLLLLLLIoo'),(15,12,'oSPPPPPPPPPPPOOOOOOLLLIo'),(16,12,'oSPPPPPPPPPPOOOOOOOLLLIo'),(17,11,'ohhhhhffffffffffffdddddaao'),(18,11,'offffffffffffddddddddaaaao'),
(19,10,'o'+'I'*26+'o'),(20,9,'oSSPPPPPPPPPPPPPPOOOOOOOOLLLIo'),(21,8,'oPLLPPLLPPLLPPLLOOLLOOLLOOLLLLIo'),(22,7,'oSSSPPPPPPPPPPPPPPPOOOOOOOOLLLLLIo'),(23,7,'oSPPPPPPPPPPPPPOOOOOOOOOOLLLLLLIIo'),(24,7,'oLLL'+'I'*29+'o'),(25,7,'oIIIoo'+'o'*22+'ooIIIo'),(26,8,'ooo'),(26,37,'ooo')]
bs=[(26,11,26)]
HAT['bucket']={'S':full(L(*bk),bs),'N':full(L(*bk),bs),'E':full(L(*moved(bk,-1)),moved(bs,-1)),'W':full(L(*moved(bk,1)),moved(bs,1))}
