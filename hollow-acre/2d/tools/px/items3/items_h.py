"""The larder: butter, cheese, what the oven gives, the jars, and what the butcher wraps up."""
from items_g import *
CRUST=['#fbdc94','#eab052','#c47c30','#844626']
@item
def butter():
    s=I();Y=['#fff6c4','#fbe284','#ecc152','#bd8a34'];D=['#ffffff','#e8ecf0','#b8c0cc','#7e88a0'];s.obj(ell(16,24.4,14.4,4.8),D[1]);s.put({q for q in ell(16,24.4,14.4,4.8) if q[1]>25 and q[0]+q[1]>30},D[2]);s.put(ell(16,23.4,12.4,3.4),D[0]);s.put(ring(ell(16,23.4,12.4,3.4)),'#5c86bc')
    s.obj(poly([(3.6,13.4),(8,8.6),(23.4,8.6),(20,13.4),(20,23.6),(3.6,23.6)]),Y[1]);s.put(poly([(3.6,13.4),(8,8.6),(23.4,8.6),(20,13.4)]),Y[0]);s.put(rect(4,22,19,23),Y[2]);s.put(poly([(20,13.4),(23.4,8.6),(23.4,18.6),(20,23.6)]),Y[2]);s.put({(x,13) for x in range(5,19)},'#ffffff')
    for x in (8,12,16):s.on({(x,y) for y in range(15,22)},Y[2])
    # the pat just cut off, leaning away
    s.obj(poly([(22,15.6),(25.6,11.6),(28.6,20.6),(25,25)]),Y[0]);s.put(poly([(25,25),(28.6,20.6),(29.4,21.6),(26,26)]),Y[3]);s.on(thick([(24.4,17),(26.4,22)],.6),Y[1]);s.dots(Y[0],(7,18),(6,17));return s
@item
def cheese():
    s=I();R=['#f08a68','#c8402e','#8f2a2a','#5a1c24'];Y=['#fff2b8','#fbdc80','#e8b850','#b07c34'];c=(16,11.4);h=11;a=(16+13.4*math.cos(math.radians(118)),11.4+6.4*math.sin(math.radians(118)));b=(16+13.4*math.cos(math.radians(24)),11.4+6.4*math.sin(math.radians(24)))
    T=ell(16,11.4,13.4,6.4);side={(x,y+k) for x,y in T for k in range(h)};cut=poly([c,(a[0]-1,a[1]+1),(16,30),(b[0]+4,b[1]+.8)]);W=poly([c,b,(b[0],b[1]+h),(16,11.4+h),(a[0],a[1]+h),a]);B=(side-cut-{q for q in side if q[0]>a[0] and q[0]<b[0] and q[1]>16})|(T-cut)|W
    s.obj(B,lambda x,y:R[0] if x<5 else R[1] if x<9 else R[2]);s.put({q for q in B if q[0]>b[0]-.5},R[3]);s.put(T-cut,R[1]);s.put((T-cut)&ell(12,9.4,8,3.2),R[0]);s.put({q for q in T-cut if (q[0],q[1]-1) not in T},R[0]);s.put({(x,y) for x,y in T-cut if x>24},R[2])
    F=poly([c,a,(a[0],a[1]+h),(16,11.4+h)]);G=poly([c,b,(b[0],b[1]+h),(16,11.4+h)]);s.put(F,Y[2]);s.put(G,Y[1]);s.put(thick([a,(a[0],a[1]+h-1)],.8)&W,R[1]);s.put({q for q in W if (q[0],q[1]-1) not in W},Y[0]);s.put(thick([(b[0]-.6,b[1]),(b[0]-.6,b[1]+h-1)],.8)&W,R[2]);s.on(thick([(16,12),(16,21.4)],.5),Y[3])
    for x,y,r in ((20.6,17.4,1.7),(24.6,20,1.2),(19,21.2,1),(23,14.6,.9)):s.put(ell(x,y,r,r*.9)&G,Y[3]);s.dots(Y[2],(int(x+r*.4),int(y+r*.4)))
    for x,y in ((13,17),(12,21),(14,20)):s.dots(Y[3],(x,y))
    # the wedge that was in it
    s.obj(poly([(17,26.4),(27,23.6),(30,26),(30,28.6),(18,30.6)]),Y[1]);s.put(poly([(17,26.4),(27,23.6),(30,26)]),Y[0]);s.put(rect(29,25,30,29)&set(s.p),R[1]);s.dots(Y[3],(22,28),(25,27),(26,28));s.dots('#fbc0a4',(8,8),(9,7),(10,7));return s
@item
def cornbread():
    s=I();T=['#aab4c4','#6c7688','#4a5264','#30364a'];C=['#ffe08c','#f0b848','#d08a30','#844626'];s.obj(poly([(6.4,8),(25.6,8),(30.4,20),(28.4,28),(3.6,28),(1.6,20)]),T[1]);s.put(poly([(1.6,20),(30.4,20),(28.4,28),(3.6,28)]),lambda x,y:T[1] if x<22 else T[2]);s.put(rect(2,20,30,20),T[0]);s.put(rect(3,27,29,27)&set(s.p),T[3])
    s.obj(poly([(8,6),(24,6),(28.6,19),(28,21.4),(4,21.4),(3.4,19)]),C[1]);s.put(poly([(3.6,18.6),(28.4,18.6),(28,21.4),(4,21.4)]),C[2])
    P=lambda u,v:(16+(u-.5)*2*(8+4.4*v),6.4+12.4*v)
    for u in range(3):
        for v in range(3):
            A=poly([P(u/3+.02,v/3+.03),P(u/3+.31,v/3+.03),P(u/3+.31,v/3+.29),P(u/3+.02,v/3+.29)]);s.put(A&set(s.p),C[1]);x,y=P(u/3+.12,v/3+.12);s.put(ell(x,y,2.4,1.2)&A,C[0])
    for i in (1,2):
        s.on(thick([P(i/3,0),P(i/3,1),(P(i/3,1)[0],21)],.6),'#a8642a');s.on(thick([P(0,i/3),P(1,i/3)],.6),'#a8642a')
    # one square out: the tin's floor, the crumb of the one beside it
    H=poly([P(.68,.67),P(1,.67),P(1,1.24),P(.68,1.24)]);s.put(H,T[3]);s.put(poly([P(.68,.67),P(.99,.67),P(.99,.9),P(.68,.9)]),'#ffe9a6');s.put(rect(23,18,28,18)&H,C[1]);s.dots(C[0],(25,16),(27,17));s.dots('#fff6d0',(5,19),(6,19),(9,8),(10,7));s.dots(C[3],(8,15),(17,17),(20,9),(12,10),(16,13));s.dots('#ffe9a6',(24,20),(26,21));return s
@item
def carrot_cake():
    s=I();W=['#ffffff','#f8eedc','#dccab4','#b09a90'];C=['#e8a45c','#cc7c3c','#a05a2c','#6e3a22'];s.obj(ell(16,27,14,3.4),'#dfe6ee');s.put({q for q in ell(16,27,14,3.4) if q[1]>27},'#9aa6ba')
    A,B,D=(2.6,14.4),(19,5.4),(29,11);s.obj(poly([A,B,D,(29,24.4),(16,27.4),(2.6,25.4)]),C[1]);F=poly([A,(29.6,11.4),(29.6,26),(2,28)])&set(s.p)-s.l
    def lay(o,h,c):s.put(poly([(2,14.6+o),(29.8,11.4+o),(29.8,11.4+o+h),(2,14.6+o+h)])&F,c)
    lay(0,2.6,W[1]);lay(2.6,4,C[1]);lay(6.6,2.2,W[1]);lay(8.6,.8,W[2]);lay(9,4.6,C[1]);lay(13,2,C[2]);lay(2.6,.9,C[2]);s.put(poly([A,B,D]),W[0]);s.put(poly([(22,8),B,D,(24,11.6)]),W[1]);s.on(thick([(3,15),(28,12)],.6),W[2])
    s.on({q for q in F if q[0]>25 and q[1]>12 and s.p[q]==C[1]},C[2])
    for x,y in ((6,18),(11,19),(15,17),(20,18),(24,16),(8,25),(13,24),(18,25),(22,22),(26,23),(4,24)):s.dots('#f28a2c',(x,y),(x+1,y));s.dots(C[0],(x+2,y+1),(x,y-1))
    for x,y in ((9,20),(17,19),(22,24),(11,25)):s.dots(C[3],(x,y))
    s.dots(W[0],(3,16),(4,16),(3,17),(3,22),(4,22));s.dots(W[1],(10,18),(17,17));s.obj(poly([(13,11.6),(20,6.4),(22,9),(14.6,12.6)]),'#f28a2c','#a04a1c');s.on(thick([(14.6,11),(20,7.2)],.6),'#ffbe6a');s.obj({(22,6),(23,5),(23,7),(24,6),(22,4)},'#6aa04a','#2a5236');return s
@item
def jam():
    s=I();P=['#b478d0','#7c3c98','#542670','#341648'];G=poly([(8,12),(24,12),(26,15),(26,27),(24,30),(8,30),(6,27),(6,15)]);s.obj(G,lambda x,y:P[1] if x<20 else P[2]);s.put({q for q in G if q[0]>23 or q[1]>27},P[3]);s.put({q for q in G if q[1]<14},'#d8c0dc');s.put(rect(8,14,8,26),'#e8d0f0');s.put(rect(9,15,9,22),P[0])
    for x,y in ((21,17),(22,25),(12,27),(20,28)):s.dots(P[0],(x,y))
    s.obj(ell(16,21.4,6.6,5.6,0,3),'#fdf4dc','#4a2e20');s.put({q for q in ell(16,21.4,6.6,5.6,0,3) if q[1]>24 or q[0]>20},'#e0cfac');s.stamp(12,17,['...gG...','..pqpp..','.pPpqpq.','..pqPp..','..qppq..','...pq...'],dict(g='#6aa04a',G='#437a40',p='#8a4ca8',P='#c494dc',q='#542670'))
    R=['#fdf4e4','#e4705c','#c03c34','#8a2a2c'];K=poly([(9,3),(16,1.6),(23,3),(25,7),(28.6,11.4),(24,13),(20,11.8),(16,13.4),(12,11.8),(8,13),(3.4,11.4),(7,7)]);s.obj(K,lambda x,y:[R[0],R[1],R[1],R[2]][(x//2%2)+(y//2%2)*2]);s.put({q for q in K if q[0]>23 and q in s.p and s.p[q]==R[0]},'#d8c4b8');s.on({(x,8) for x in range(6,27)},'#e8c470');s.on({(x,9) for x in range(6,27)},'#8a5c28')
    s.dots('#fbe9a8',(15,8),(16,8),(14,9),(17,9));s.dots('#8a5c28',(15,10),(16,10));return s
def shreds(s,M,P,n,seed=1):
    """cut cabbage: short bent strips, light on dark, all over the mask M"""
    import random
    r=random.Random(seed);Q=sorted(M)
    for i in range(n):
        x,y=r.choice(Q);a=r.uniform(-.9,.9);l=r.uniform(2.4,4);c=P[0] if i%3==0 else P[1] if i%3==1 else P[2];s.on({q for q in thick([(x-l*math.cos(a),y-l*math.sin(a)+1),(x,y),(x+l*math.cos(a),y+l*math.sin(a)+1)],.7) if q in M},c)
@item
def kraut_raw():
    s=I();C=['#f0ead8','#cfc6b4','#a49a92','#6e6670'];L=['#f4fbd0','#cbe494','#96c068','#568048'];B=rect(6,14,25,28)|ell(16,28,10,2.4)|ell(16,20,11,9)&rect(0,14,31,28)
    for x in (4.6,27.4):s.obj(ell(x,18,2.2,2.8)-ell(x,18,.8,1.2),C[1 if x<9 else 2])
    s.obj(B,across(5,26,C));s.put({q for q in B if q[1] in (21,22)},across(5,26,['#7a9ccc','#4c6ea4','#3e5a8a','#2c4068']));s.put({q for q in B if q[1]==24},across(5,26,['#7a9ccc','#4c6ea4','#3e5a8a','#2c4068']));s.put({q for q in B if q[1]>28},C[3])
    s.obj(ell(16,13.4,12,3.6),across(4,27,C));M=ell(16,12.6,10,2.6)|ell(16,9,8.4,5.4)|ell(12,7.6,4,3.4);s.obj(M,L[2],L[3]);shreds(s,M,L,46,3);s.put({q for q in M if (q[0]+1,q[1]+1) not in M},L[3]);s.dots('#ffffff',(9,6),(13,4),(17,6),(20,9),(11,10),(15,8),(22,11),(18,12));return s
@item
def sauerkraut():
    s=I();L=['#fdf8d4','#ece6a0','#c8ba68','#8e8040'];G=poly([(9,8),(23,8),(26,12),(26,27),(24,30),(8,30),(6,27),(6,12)]);s.obj(G,'#cfe4dc');M={q for q in G if q[1]>12 and 6<q[0]<25 and q[1]<29};s.put(M,L[2]);shreds(s,M,L,70,8);s.put({q for q in M if q[0]>21},lambda x,y:{L[0]:L[1],L[1]:L[2],L[2]:L[3]}.get(s.p[(x,y)],L[3]))
    s.dots('#6e4a8a',(12,17),(19,24),(15,27));s.dots('#437a40',(17,16),(10,23));s.put({q for q in G if q[0]==25},'#8cb0a8');s.put(rect(8,12,8,25)&G,'#ffffff');s.dots('#ffffff',(9,12),(8,27),(22,13));s.put({q for q in G if q[1]>28},'#a8bc98')
    s.obj(rect(8,7,23,8),'#e4705c','#8a2a2c');s.put(rect(18,7,23,8),'#c03c34');s.obj(rect(8,2,23,5)|rect(10,1,21,1),across(8,23,['#f4fcf8','#d4e8e0','#a4c4bc','#7a9c98']));s.obj(thick([(23,4),(27,6),(27.6,12),(25,15)],.9),STEEL[2]);s.obj(thick([(8.6,4),(5,6),(4.4,12),(7,15)],.9),STEEL[1])
    s.obj(ell(15.6,20,5.4,4.6,0,3),'#fdf4dc','#4a2e20');s.stamp(12,17,['..gGg..','.gGHGg.','gGHGGdg','gHGGdGd','.gGddd.','..ddd..'],dict(g='#6aa04a',G='#a9cc62',H='#e0f0a8',d='#437a40'));return s
def bird(s,C,L):
    """a hen for the oven, on its back, legs to the right: raw and roasted are the same one"""
    s.obj(thick([(15,12.6),(20,9.4),(25,6.4)],[6,5,2.6]),C[2],L);s.obj(ell(26.8,5.4,1.6,1.5),'#fdf6e4',L);B=ell(13,17.4,10.6,7.8,-6);s.obj(B,ball(13,17,11,8.4,C,[.68,.2,-.3]),L)
    s.obj(thick([(15.4,19.4),(20.4,16.8),(26,12.4)],[9,7,3]),lambda x,y:C[0] if x+y*2.2<56 else C[1] if x+y*2<61.6 else C[2],L);s.obj(ell(28.2,11.2,1.8,1.6)|ell(27.4,13,1.3,1.2),'#fdf6e4',L);s.obj(ell(8.4,18.6,3.6,2.6,32),lambda x,y:C[0] if x+y<26 else C[1] if x+y<29 else C[2],C[3])
@item
def poultry():
    s=I();P=['#fdf8ea','#ece2cc','#c4b49c'];s.obj(poly([(2,19),(9,15),(28,17),(30.6,25),(24,30),(7,30),(1.4,26)]),P[0]);s.put(poly([(1.4,26),(16,27),(30.6,25),(24,30),(7,30)]),P[1]);s.on(thick([(3,21),(8,29)],.6),P[2]);s.on(thick([(28,19),(23,28)],.6),P[2]);s.on(thick([(13,30),(15,26)],.6),P[2])
    bird(s,['#fff0e0','#f8d4bc','#e0a892','#a86a60'],'#5c342a');s.on(thick([(24,8.4),(26,13.6)],.8),'#b98a56');s.dots('#d8b27a',(24,8),(25,11));s.dots('#fffaf0',(7,12),(8,11),(9,11),(10,10));return s
@item
def roast_hen():
    s=I();T=['#ffffff','#e4eaf0','#aab4c4','#6e7a92'];s.obj(ell(16,23.4,14.4,6.4),T[1]);s.put({q for q in ell(16,23.4,14.4,6.4) if q[1]>25},T[2]);s.put(ell(16,22.6,12.6,5),T[0])
    bird(s,['#ffdc8c','#eda244','#c06c26','#7c3a1c'],'#4e2412');s.dots('#fff6cc',(7,12),(8,11),(9,11),(17,17),(18,16),(19,16));s.dots('#8c4a1e',(12,13),(10,15),(6,16),(13,23),(20,19))
    for x,y in ((5.4,24.4),(22.6,23.6),(27,21.6)):s.obj(ell(x,y,2.8,2),'#f6d888','#844626');s.dots('#fff2c0',(int(x-1),int(y-1)),(int(x),int(y-1)));s.dots('#cfa050',(int(x+1),int(y+.6)))
    s.obj({(10,25),(11,25),(12,25),(12,26),(13,26),(16,26),(17,26),(17,25)},'#6aa04a','#2a5236');s.dots('#a9cc62',(11,25),(17,25));return s
@item
def beef():
    s=I();P=['#fdf8ea','#ece2cc','#c4b49c'];s.obj(poly([(3,12),(12,9),(28,10),(30.6,24),(22,30),(6,29),(1,22)]),P[0]);s.put(poly([(1,22),(15,27),(30.6,22),(30.6,24),(22,30),(6,29)]),P[1]);s.on(thick([(28,12),(25,27)],.6),P[2]);s.on(thick([(5,27),(3,20)],.6),P[2])
    F=['#fff4e0','#f0d8b8','#d0a88c'];R=['#e88474','#cc5a54','#a43e44','#7a2c38'];M=ell(15,14.6,12.4,8.6,-12)|ell(9.6,18,7.6,6.4);T={(x,y+k) for x,y in M for k in range(4)};s.obj(T,lambda x,y:F[1] if x<8 else F[2]);s.put(M,F[0]);s.put(ring(M)&T,F[2])
    N=(ell(15.4,14.6,10.6,6.8,-12)|ell(10,17.6,5.8,4.6));s.put(N,lambda x,y:R[1] if x+y<31 else R[2]);s.put({q for q in N if (q[0]-1,q[1]-1) not in N},R[0]);s.put(ell(12,13,3.6,2)&N,R[0])
    for Q in ([(18,9),(17,13),(12,16),(9,20)],[(22,10),(21,14),(16,18)],[(7,16),(11,14)]):s.on(thick(Q,.9)&N,F[1])
    s.obj(ell(22.4,12.4,2.6,2.3),F[0],R[3]);s.put(ell(22.6,12.6,1.2,1),'#e0a488');s.dots('#437a40',(25,24),(26,23),(27,22),(26,25),(27,24));s.dots('#6aa04a',(25,23),(26,22),(28,23));return s
@item
def beef_stew():
    s=I();K=['#a4a8b8','#5e6274','#40424f','#292a36'];G=['#a05a30','#6e3a20','#46200f'];y0=13
    for x in (3.6,28.4):s.obj(ell(x,17.6,2.6,2.2)-ell(x+(.5 if x<9 else -.5),17.6,1.2,.8),K[1 if x<9 else 2])
    s.obj({(x,y) for x,y in ell(16,17.6,12.6,11.4,0,2.6) if y>=y0+1},across(4,27,[K[1],K[1],K[2],K[3]]));s.on({(x,y) for x,y in s.p if y>=27},K[3]);s.on(thick([(5.4,20),(6.4,24)],1),K[0])
    s.obj(ell(16,y0,13,5),lambda x,y:K[0] if x<18 and y<15 else K[1]);Q=ell(16,y0+.2,11,3.7);s.put(ring(Q),K[3]);s.put(Q,G[1]);s.put({q for q in Q if q[1]<12},G[2]);s.put(ell(10,15,3,.9),G[0])
    M=('#d09460','#96562f','#5e2f1c');P=('#fbe2a0','#e4bc68','#a87838');C=('#ffb45c','#ee8230','#a84c1c')
    for x,y,k in ((9,9,M),(15,8,P),(19.6,9.4,M),(5.6,11.6,C),(12.4,11.4,M),(17.4,12,C),(22.6,12.2,P)):s.obj(poly([(x,y+1),(x+2.4,y),(x+4.6,y+1),(x+4.6,y+2.8),(x+2.2,y+3.8),(x,y+2.8)]),k[1],G[2]);s.dots(k[0],(int(x+1),int(y+1)),(int(x+2),int(y+1)),(int(x+3),int(y+1)));s.dots(k[2],(int(x+4),int(y+2)),(int(x+3),int(y+3)))
    s.dots('#6aa04a',(14,9),(11,13),(17,11),(22,11));s.dots('#a9cc62',(15,14),(8,12))
    for q in ([(12,6),(11,4.4),(13,2.6),(12,.8)],[(20,6),(19,4.4),(21,2.6),(20,.8)]):s.put(thick(q,.8),'#f0e4d4')
    return s
@item
def hide():
    s=I();W=['#fff8e8','#ece0c8','#c8b49c','#94807a'];M=poly([(12,4),(16,5.4),(20,4),(21.6,7),(27,4.4),(30.4,8),(26,13),(26.4,19),(30.4,24),(27,28.4),(21.4,25),(18,28),(17,31),(15,31),(14,28),(10.6,25),(5,28.4),(1.6,24),(5.6,19),(6,13),(1.6,8),(5,4.4),(10.4,7)]);s.obj(M,W[1])
    K=['#7c5238','#583624','#3a2218'];O=set()
    for a in ((9,10,4.4,3.4,30),(12,12,3,2.4),(22,16,4.6,4,-30),(24,11,2.4,3),(11.4,21.6,3.6,3,10),(19.4,25,2.6,2.2),(27.4,25.6,2.4,2),(4,6.6,2.2,2)):O|=ell(*a)
    O&=M;s.on(O,K[1]);s.on({q for q in O if (q[0]-1,q[1]-1) not in O},K[0]);s.on({q for q in O if (q[0]+1,q[1]+1) not in O and (q[0]+1,q[1]+1) in M},K[2]);s.on({q for q in M-O if (q[0]-1,q[1]-1) not in M or (q[0],q[1]-1) not in M},W[0]);s.on({q for q in M-O if (q[0]+1,q[1]+1) not in M or (q[0],q[1]+1) not in M},W[2])
    s.on(thick([(16,7),(16.4,16),(16,27)],.6)-O,W[2]);s.dots(W[2],(14,18),(18,20),(17,10),(13,25));return s
