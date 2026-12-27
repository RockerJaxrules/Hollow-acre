"""What stands on the shops' shelves, and what the benches make."""
from items_h import *
@item
def pack3():
    s=I();C=['#dc8e62','#b05c38','#863f26','#582818'];L=['#c49a68','#8a5c3a','#5a3824'];B=['#a8c4e0','#6e94c0','#48689a','#2c4068']
    s.obj(thick([(12,8),(13,3),(16,1.8),(19,3),(20,8)],1.4)-rect(14,4,17,9),L[1]);s.obj(rect(3,16,8,26)|ell(5.4,26,3,2),C[1]);s.put(rect(3,16,4,25),C[0]);s.obj(rect(23,16,28,26)|ell(26,26,3,2),C[2]);s.put(rect(27,16,28,26),C[3]);s.put(rect(3,18,7,18)|rect(24,18,28,18),L[2])
    s.obj(poly([(9,8),(23,8),(26,14),(26,27),(23,30),(9,30),(6,27),(6,14)]),lambda x,y:C[0] if x<8 else C[1] if x<21 else C[2]);s.put({q for q in rect(7,28,25,29) if q in s.p and q not in s.l},C[3])
    s.obj(ell(10,24.4,1,1)|poly([(9,21),(23,21),(23,28),(9,28)]),lambda x,y:C[0] if y<23 and x<20 else C[1] if x<20 else C[2],C[3]);s.on({(x,23) for x in range(9,23) if x%2},C[3])
    F=poly([(9,8),(23,8),(26.6,14),(26,19),(16,20.6),(6,19),(5.4,14)]);s.obj(F,lambda x,y:C[0] if x+y*1.4<30 else C[1] if x<21 else C[2]);s.on({q for q in F if (q[0],q[1]+1) not in F},C[3])
    for x in (10,20):s.obj(rect(x,12,x+1,23),L[0],L[2]);s.put(rect(x+1,12,x+1,23),L[1]);s.obj(rect(x-1,17,x+2,19),BRASS[1],BRASS[3]);s.dots(BRASS[0],(x-1,17),(x,17));s.dots(L[2],(x,18),(x+1,18))
    # a blanket rolled on top
    s.obj(rect(7,6,24,10)|ell(7,8.5,2.6,2.6)|ell(25,8.5,2.6,2.6),lambda x,y:B[0] if y<7 else B[1] if y<9 else B[2]);s.put(rect(7,10,25,10),B[3]);s.put(ell(25.4,8.5,1.7,1.7),B[1]);s.put(ell(25.4,8.5,.8,.8),B[3]);s.put(rect(12,6,13,10),L[1]);s.put(rect(19,6,20,10),L[2]);s.dots(L[0],(12,6),(12,7),(19,6));return s
@item
def mc_feed():
    s=I();C=['#fdf4e0','#ecd8b4','#cdb08c','#96786a'];R='#b8402f';G=['#fbdc80','#dca43c','#96601e'];B=poly([(5,10),(27,10),(28,16),(29.4,25),(27,30),(5,30),(2.6,25),(4,16)]);s.obj(B,lambda x,y:C[0] if x<9 else C[1] if x<21 else C[2]);s.put({q for q in B if q[1]>27 or q[0]>25},C[2]);s.put({q for q in B if q[1]>28 or q[0]>27},C[3])
    s.on(thick([(24,14),(23.4,20),(25,25)],.8),C[3]);s.on(thick([(7.4,14),(6.6,20)],.8),C[1])
    s.obj(ell(16,8.6,12,4.6),C[1]);s.put({q for q in ell(16,8.6,12,4.6) if q[0]>21},C[2]);s.put({q for q in ell(16,8.6,12,4.6) if q[0]<13 and q[1]<9},C[0]);Q=ell(16,8,9.6,3);s.put(ring(Q),C[3]);M=Q|ell(16,6.4,7,3.8);s.obj(M,G[1],G[2]);s.put(ell(13.4,5.4,4,2),G[0])
    for x,y in ((10,8),(14,7),(18,5),(20,8),(16,9),(22,7),(12,5),(17,3)):s.dots(G[2],(x,y));s.dots('#fff2b8',(x-1,y-1))
    s.stamp(8,15,['........rr.','..r....rrrr','.rr...rrwrro','rrrr.rrrrr..','rrrrrrrrrr..','.rrrwwrrrr..','.rrrrwrrr...','..rrrrrr....','....r.r.....','...rr.rr....'],dict(r=R,w='#f4e0bc',o='#e8a838'));s.on(rect(7,26,24,26),R);s.on({(x,26) for x in range(21,25)},'#8a2f2c');return s
@item
def mc_kero():
    s=I();B=['#a8cce8','#4c84bc','#33608f','#213c60'];s.obj(thick([(9,9),(9.4,4.4),(20,3.4),(22,9)],1.8),STEEL[1]);s.on(thick([(20,4),(22,9)],1),STEEL[3]);s.obj(poly([(20,8),(24,2),(28,3.6),(25,11)]),STEEL[2]);s.on(thick([(21,8),(24.6,2.8)],.8),STEEL[0]);s.obj(poly([(23,1.4),(28.6,3.4),(27.6,5.6),(22.4,3.6)]),'#c8402c','#5a1c24');s.dots('#f08a68',(24,2),(25,3))
    s.obj(poly([(8,9),(24,9),(27,13),(5,13)]),lambda x,y:B[0] if x<14 else B[1] if x<21 else B[2]);M=rect(5,13,26,29);s.obj(M,lambda x,y:B[0] if x<7 else B[1] if x<19 else B[2] if x<25 else B[3]);s.put(rect(5,13,26,13),B[0]);s.put(rect(5,28,26,29),lambda x,y:B[2] if x<20 else B[3])
    s.obj(rect(8,16,23,25),'#f8e4a0','#213c60');s.put(rect(21,16,23,25)|rect(8,25,23,25),'#dcb860');F=poly([(16,15.6),(19.6,20),(20,22.4),(18,25),(14,25),(12,22.4),(12.6,19.4),(14,20)]);s.put(F&rect(8,16,23,24),'#d84a28');s.put(ell(16,23,1.9,2.2)&rect(8,16,23,24),'#ffb83c');s.dots('#fff0b0',(15,23),(16,23));s.dots('#ffffff',(6,15),(6,16),(6,17));return s
@item
def mc_grease():
    s=I();K=['#b4b0c6','#524e60','#2c2a38','#17151f'];Y=['#fbe08a','#e0ac3c','#a87428','#6a4420']
    # the lid leans behind
    L=ell(24,9.4,6.6,8,12);s.obj(L,STEEL[2]);s.put(ell(23.6,9.2,5.4,6.8,12),STEEL[1]);s.put(ell(23,8,3.4,4.6,12),STEEL[0]);s.on(ring(ell(23.8,9.6,3,3.8,12)),STEEL[2])
    B=rect(3,15,24,26)|ell(14,27,11,3.2);s.obj(B,across(3,24,Y));s.put({q for q in B if q[1]>27},across(3,24,Y[1:]+[Y[3]]));s.obj(ell(14,14.4,12,4.2),across(2,25,STEEL));Q=ell(14,14.2,10,3);s.put(ring(Q),STEEL[3]);s.put(Q,K[2]);s.put({q for q in Q if q[1]>15},K[1])
    s.obj(poly([(8,14.6),(9.6,10.6),(13,9.4),(12,6.6),(15.4,8),(17.4,11),(20,14.6),(14,16)]),K[2],K[3]);s.on(thick([(10.4,13),(11.6,11)],1.2),K[0]);s.on(thick([(14,12.6),(15.4,10.4)],1),K[1]);s.on(thick([(12.6,15),(17,14.6)],.7),K[1]);s.dots('#ffffff',(11,11),(13,8))
    W=ell(13.6,22.8,5,4.7);s.obj(W,'#fdf4dc',Y[3]);s.put(ell(13.6,22.8,4,3.7)-ell(13.6,22.8,2.7,2.4),'#6a4420');s.put({q for q in thick([(11,20),(17,26)],.7)|thick([(17,20),(11,26)],.7)|rect(13,19,14,26)-rect(14,19,14,26) if q in W},'#6a4420');return s
@item
def hay():
    s=I();C=['#fbe49a','#e2bc58','#b88e38','#7e5a26'];s.obj(poly([(2,12),(8,6),(30,6),(26,12),(26,28),(2,28)]),C[1]);s.put(poly([(2,12),(8,6),(30,6),(26,12)]),C[0]);E=poly([(26,12),(30,6),(30,22),(26,28)]);s.obj(E,C[2]);s.put(rect(2,26,25,27),C[2])
    import random
    r=random.Random(4)
    for i in range(46):
        x,y=r.randint(2,23),r.randint(13,26);s.on({(x,y),(x+1,y),(x+2,y)} if i%4 else {(x,y),(x+1,y-1),(x+2,y-1)},[C[0],C[2],C[2],C[0],C[3]][i%5])
    for i in range(14):x,y=r.randint(6,26),r.randint(7,11);s.on({(x,y),(x+1,y),(x+2,y)},C[1] if i%3 else '#fff6cc')
    for i in range(10):x,y=r.randint(27,29),r.randint(9,24);s.on({(x,y),(x,y+1)},C[1] if i%2 else C[3])
    for a,b in ((8,13.4),(19,24.4)):s.on(rect(a,12,a,28),'#6e2f22');s.on(rect(a+1,12,a+1,28),C[3]);s.on(thick([(a+.5,12),(b,6)],.8),'#a04a34')
    s.obj({(1,17),(1,16)},C[1]);s.obj({(1,23),(1,24)},C[2]);s.obj({(12,5),(13,4),(14,3)},C[0]);s.obj({(23,5),(22,4)},C[1]);s.obj({(10,29),(11,30)},C[1]);s.obj({(21,29),(20,30),(19,30)},C[2]);return s
@item
def it_ring():
    s=I();M=['#dfe6f0','#9aa4b6','#626b80','#3a4056'];R=['#ffc4b0','#f0604c','#b82a34','#701a2c'];O=ell(16,19.4,10.6,10.4);N=ell(16,19.4,6.8,6.8);s.obj(O-N,lambda x,y:M[0] if x+y<27 else M[1] if x+y<34 else M[2] if x+y<43 else M[3])
    for q in ring(O-N)&N:s.p[q]=OL
    for q in N-ring(O-N):s.p.pop(q,None);s.l.discard(q)
    s.on(thick([(9,22),(12,27),(17,28.4)],.8)&O-N,M[0]);s.on({q for q in O-N if q[1]<15 and q[1]>12 and 12<q[0]<20},M[3]);s.obj(poly([(9.6,8.6),(22.4,8.6),(19.6,13.6),(12.4,13.6)]),M[1]);s.put(poly([(17,8.6),(22.4,8.6),(19.6,13.6),(17,13.6)]),M[2])
    G=poly([(12,2),(20,2),(24,6),(20,11),(16,12.6),(12,11),(8,6)]);s.obj(G,R[1]);s.put(poly([(12,2),(20,2),(18.6,4.6),(13.4,4.6)]),R[0]);s.put(poly([(12,2),(13.4,4.6),(12,7),(8,6)]),R[0]);s.put(poly([(20,2),(24,6),(20,7),(18.6,4.6)]),R[2]);s.put(poly([(20,7),(24,6),(20,11),(16,12.6),(17,9)]),R[3]);s.put(poly([(12,7),(17,9),(16,12.6),(12,11),(8,6)]),R[2]);s.dots('#ffffff',(12,3),(13,3),(11,4),(14,5),(15,5));s.dots(M[0],(10,9),(10,10),(11,8));return s
@item
def it_bouquet():
    s=I();G=LEAF
    for a,b in (((15.6,22),(10.6,29.6)),((16,22),(14.4,30)),((16.4,22),(18,30)),((16.8,22),(21.6,29))):s.obj(thick([a,b],1.4),G[1] if a[0]<16.2 else G[2])
    for P in ([(16,22),(12,12)],[(16,22),(20,12)],[(16,22),(8,14)],[(16,22),(25,14)]):s.obj(thick(P,1.6),G[2])
    s.obj(ell(10,17.4,4.6,2.2,30),G[1],G[3]);s.obj(ell(22.4,17.4,4.6,2.2,-30),G[2],G[3])
    # goldenrod, behind
    for P in ([(18,12),(21,5),(26,2.6)],[(21,12),(25.6,7.6),(29.6,7)],[(14,11),(13,5),(9.6,2.4)]):
        s.obj(thick(P,3.2),'#e8b030','#7a4a1a');s.on(thick(P,1.2),'#ffe070')
        for x,y in P[1:]:s.dots('#b87820',(int(x),int(y+1)),(int(x-2),int(y+1)));s.dots('#fff4b0',(int(x),int(y-1)))
    # the maple leaf
    L=poly([(6,8),(7.4,10.4),(10,9.6),(9.6,12),(12,13.4),(9.6,15),(9.4,18),(6.6,16.6),(4,18.6),(4,15.6),(1.4,14.6),(3.4,12.6),(2.6,10),(5,10.8)]);s.obj(L,'#d2452e','#5a1c1c');s.on(thick([(9.4,17),(6,12.6),(6,9)],.6),'#f4906a');s.on(thick([(6.4,13.6),(3,14.4)],.6),'#8a2a28')
    P=['#e4c8f4','#b48cdc','#7c58ac','#4a3270']
    for x,y,r in ((16,8,4.4),(23,13,4.2),(14.6,15.4,4.6)):
        M=set()
        for i in range(8):a=i*math.pi/4+.2;M|=thick([(x+1.4*math.cos(a),y+1.4*math.sin(a)),(x+r*math.cos(a),y+r*.92*math.sin(a))],1.9)
        s.obj(M,lambda a,b,x=x,y=y:P[0] if (a-x)+(b-y)<-1.4 else P[1] if (a-x)+(b-y)<3 else P[2],P[3]);s.obj(ell(x,y,1.7,1.6),'#f8c83c','#a4642a');s.dots('#fff0a0',(int(x-.6),int(y-.6)))
    s.obj(rect(13,22,19,24),'#d8b27a','#5e3a28');s.put(rect(13,23,19,23),'#a87848');s.obj(thick([(19,24),(23,25),(23.6,27.6)],.8),'#d8b27a');return s
@item
def it_candy_apple():
    s=I();R=['#ff9a80','#e8362c','#b01c28','#6e1022'];s.obj(thick([(15.6,10),(18.2,2.6)],2.4),WOOD[1]);s.on(thick([(16.8,9),(18.8,2.6)],.8),WOOD[3]);s.obj(ell(16,27.6,12,2.8),'#fdf4e0');s.put({q for q in ell(16,27.6,12,2.8) if q[1]>27},'#d6c6b2')
    M=ell(11.6,17,7.8,8.6)|ell(20.4,17,7.8,8.6)|ell(16,20,9.6,7.8);s.obj(M,ball(15.6,17,12.6,10.4,R[1:],[.36,-.2]));s.put(ell(16,9.6,4,1.4)&M,R[3]);s.obj(thick([(15.8,10.6),(16.8,6)],2.4),WOOD[1]);s.on(thick([(17,10),(17.6,6)],.8),WOOD[3])
    s.put(ell(9.4,14.4,2.6,4,24),R[0]);s.put(ell(9,13.4,1.5,2.4,24),'#ffffff');s.on(thick([(22,23),(25.4,18.4)],1),'#e8604c');s.dots('#ffd8c8',(8,19),(9,20),(13,10));s.obj(poly([(9,25),(12,27.4),(15,25.6),(18,27.8),(21,25.4),(23.4,26.4),(20,28.6),(11,28.6)]),R[1],R[3]);s.dots(R[0],(12,27),(18,27));return s
def sprinkler(s,x,y,k):
    """the brass sprinkler on its iron foot, its foot at x,y: k 1 on the bar, 0 as it stands in the field"""
    B=BRASS;O=['#a4a8b8','#6a6e7e','#444654','#2c2d3a'];t=22 if k else 17;w=8 if k else 6
    s.obj(ell(x,y-2,6.4 if k else 4.8,2.6 if k else 2),lambda a,b:O[0] if a<x-2 and b<y-2 else O[1] if a<x+2 else O[2]);s.obj(rect(x-2,y-t+6,x+1,y-3),across(x-2,x+1,B));s.obj(rect(x-3,y-t+11,x+2,y-t+12),across(x-3,x+2,B))
    s.obj(rect(x-w,y-t+3,x+w-1,y-t+5),lambda a,b:B[0] if b==y-t+3 else B[1] if a<x+3 else B[2]);s.on(rect(x-w,y-t+5,x+w-1,y-t+5),B[2])
    for a in (x-w-1,x+w-1):s.obj(rect(a,y-t+2,a+1,y-t+7),B[1] if a<x else B[2]);s.put(rect(a,y-t+7,a+1,y-t+7),B[3])
    s.obj(ell(x,y-t+1.6,2.8,3.2),ball(x,y-t+1.6,3,3.4,B,[.55,.05,-.45]));s.obj({(x-1,y-t-3),(x,y-t-3),(x-1,y-t-2),(x,y-t-2)},B[1]);s.dots('#ffffff',(x-2,y-t+1))
@item
def it_sprinkler():
    s=I();B=BRASS;W=['#f0fbff','#94ccf0','#3c78b4'];O=['#8c90a0','#5c6070','#3c3e4c'];sprinkler(s,16,29,1)
    for P in ([(8,9),(6.4,4),(3.4,2.4),(1.6,6),(1.4,11)],[(24,9),(25.6,4),(28.6,2.4),(30.4,6),(30.6,11)],[(8,9.4),(5.6,8),(4.4,12),(4.4,16)],[(24,9.4),(26.4,8),(27.6,12),(27.6,16)]):
        M={q for q in thick(P,1.2) if 0<q[0]<31};s.obj(M,W[1],W[2]);s.on({q for q in M if (q[0],q[1]-1) not in M},W[0])
    for x,y in ((2,14),(29,14),(5,20),(26,20),(2,23),(29,23)):s.obj({(x,y),(x,y+1)},W[1],W[2]);s.dots(W[0],(x,y))
    return s
@item
def it_club():
    s=I();W=['#ecc490','#b98450','#8a5834','#5a3424'];d=(.7,-.71);P=[(5,27.6),(13,19.4),(20,11.4),(25,6.6)];s.obj(thick(P,[4,4.6,8,9.6]),cyl(5,27.6,d,4.4,W,[.5,.02,-.55]));s.obj(ell(4.8,27.8,2.6,2.6),W[1])
    for i in range(3):x,y=7.6+i*2.2,25-i*2.25;s.on(thick([(x-2.4,y-2.4),(x+2.4,y+2.4)],1),'#8c3430' if i%2 else '#c4503a')
    s.on(ell(20.4,10,1.9,1.4,-45),W[3]);s.on(ell(20.2,9.8,.9,.7),W[1]);s.on(thick([(17,17),(23,11.6)],.7),W[3]);s.on(thick([(16,13),(21,7)],.7),'#fbe4bc');s.on(thick([(25.4,3.6),(27,5)],.7),W[0]);s.dots(W[3],(26,9),(25,10),(23,5));return s
@item
def it_sickle():
    s=I();M=STEEL;O=ell(16.4,13,12.4,11.4);N=ell(14.4,14.8,9.8,9);A={q for q in O-N if not (q[0]<14 and q[1]>15)};K=poly([(0,14.4),(13,14.4),(13,32),(0,32)]);A-=K;s.obj(A,M[1]);s.put({q for q in A if any((q[0]+a,q[1]+b) in N for a,b in ((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,1)))},M[0]);s.put({q for q in A if any((q[0]+a,q[1]+b) not in O for a,b in ((1,0),(-1,0),(0,-1),(0,1)))},M[2]);s.on({q for q in A if q[0]>25 and q[1]>12},M[2])
    s.obj(thick([(6.4,17),(8.6,23.4),(7,28.4)],[3.4,4.6,4.4]),lambda x,y:WOOD[1] if x<7 else WOOD[2] if x<9 else WOOD[3]);s.on(thick([(6.6,20),(7.2,26)],.7),WOOD[0]);s.obj(rect(4,14,8,17),across(4,8,BRASS));return s
@item
def it_machete():
    s=I();d=(.74,-.67);M=STEEL;B=poly([(9.6,18.6),(24.6,3.6),(29,2),(30.4,5),(28.6,10),(15.6,23.6)]);s.obj(B,M[1]);s.put(poly([(9.6,18.6),(24.6,3.6),(26,4.6),(11,20)]),M[3]);s.put(poly([(11,20),(26,4.6),(27,5.8),(12.6,21)]),M[2]);s.put(poly([(14.4,22.6),(28,8.8),(30.4,5),(28.6,10),(15.6,23.6)]),M[0]);s.on(thick([(18,16),(26,7.6)],.7),M[0])
    s.obj(poly([(8.4,17),(17,24.6),(15,26.4),(6.8,18.8)]),cyl(12,21.6,d,5.4,BRASS,[.4,-.1,-.6]));s.obj(thick([(10.4,22.8),(4.4,28.4)],[5,5.6]),cyl(10,23,d,2.8,['#a8683e','#7a4628','#54301e','#341c14'],[.45,-.05,-.55]));s.dots(BRASS[0],(8,25),(5,27));s.obj(thick([(3,28.6),(1.8,26.4)],.9),'#c4503a');return s
def folds(s,L,c):
    for P in L:s.on(thick(P,.8),c)
@item
def it_jacket():
    s=I();C=['#a8bc84','#728a58','#4e6644','#324434'];s.obj(poly([(9,5),(4,9),(1.4,22),(6.4,24),(10,14)]),lambda x,y:C[0] if x<4 else C[1]);s.obj(poly([(23,5),(28,9),(30.6,22),(25.6,24),(22,14)]),lambda x,y:C[2] if x<27 else C[3]);s.obj(poly([(9,5),(23,5),(25,12),(24.6,29),(7.4,29),(7,12)]),lambda x,y:C[1] if x<16 else C[2])
    s.obj(rect(2,21,6,23),C[2]);s.obj(rect(26,21,30,23),C[3]);s.put(rect(8,26,24,28),lambda x,y:C[2] if x<16 else C[3]);s.on({(x,y) for x in range(8,24,2) for y in (26,27,28)},C[3]);s.obj(poly([(10,4),(16,8),(22,4),(23.6,8),(17,12),(16,9.6),(15,12),(8.4,8)]),C[0]);s.put(poly([(16,8),(22,4),(23.6,8),(17,12)]),C[1]);s.put(poly([(13,3.4),(19,3.4),(16,6.8)]),C[3])
    s.on(rect(15,11,16,28),STEEL[1]);s.on({(16,y) for y in range(11,29,2)},STEEL[3]);s.obj(rect(9,15,13,18),C[1],C[3]);s.obj(rect(18,15,22,18),C[2],C[3]);s.dots(BRASS[1],(11,16),(20,16));folds(s,[[(8.6,12),(9,23)]],C[0]);folds(s,[[(23,12),(22.6,24)],[(13,20),(13.6,25)]],C[3]);folds(s,[[(5,12),(4,19)]],C[2]);return s
@item
def it_coat():
    s=I();C=['#d8a070','#a86c42','#7c482c','#4e2a1e'];s.obj(poly([(9,5),(5,8),(2,21),(6.4,22.6),(10,13)]),lambda x,y:C[0] if x<4 else C[1]);s.obj(poly([(23,5),(27,8),(30,21),(25.6,22.6),(22,13)]),lambda x,y:C[2] if x<27 else C[3]);s.obj(poly([(9,5),(23,5),(24.4,13),(27,30),(5,30),(7.6,13)]),lambda x,y:C[1] if x<16 else C[2])
    s.obj(rect(3,19,6,22),C[2]);s.obj(rect(26,19,29,22),C[3]);s.on(thick([(16,12),(16.4,30)],.8),C[3]);s.obj(poly([(10,3.6),(16,10),(22,3.6),(25,9),(20,14.4),(16,12),(12,14.4),(7,9)]),C[0]);s.put(poly([(16,10),(22,3.6),(25,9),(20,14.4),(16,12)]),C[1]);s.put(poly([(12.6,3),(19.4,3),(16,8.4)]),C[3])
    # the cow it was: its patches show through the wax
    s.on(ell(9,24,2.8,3.4)|ell(22.6,17.6,1.8,2.4),C[3]);s.on(ell(8.6,23.4,1.6,2),'#6a3c28')
    for y in (17,21,25):s.dots(BRASS[0],(14,y),(19,y));s.dots(BRASS[3],(14,y+1),(19,y+1))
    s.on(rect(8,29,24,29),C[3]);folds(s,[[(9,14),(7.4,20)]],C[0]);folds(s,[[(23.4,21),(24.6,27)],[(12,22),(11.6,28)]],C[3]);return s
@item
def it_mail():
    s=I();M=['#e4eaf2','#a4aebe','#6a7488','#3e4458'];B=poly([(9,5),(12,3),(20,3),(23,5),(29,9),(30,18),(24.6,19),(24,29),(8,29),(7.4,19),(2,18),(3,10)]);s.obj(B,lambda x,y:M[1] if x<20 else M[2]);N=ell(16,5,4.6,2.6);s.obj(N,'#2a2c3c',M[0]);s.put({q for q in N if q[1]<4},'#4e5468')
    for x,y in B:
        if (x,y) in s.p and (x,y) not in s.l and (x,y) not in N:
            k=(x+(y//2%2)*2)%4;z=2 if x>23 else 1 if x>15 else 0
            if y%2==0:c=M[min(3,z+(0 if k in (0,1) else 2))]
            else:c=M[min(3,z+(1 if k==0 else 3 if k in (2,3) else 2))]
            s.p[(x,y)]=c
    s.obj(rect(8,20,23,22),lambda x,y:'#b06a3c' if y<21 else '#7a4428','#3a2018');s.obj(rect(14,19,18,23),BRASS[1]);s.put(rect(15,20,17,22),'#5a3024');s.dots(BRASS[0],(14,19),(15,19),(14,20))
    for x in range(8,24,3):s.obj({(x,29),(x+1,29),(x,30)},M[2] if x<16 else M[3])
    return s
@item
def sprinkler_w():
    s=I();sprinkler(s,16,30,0);return s
@item
def rawhide():
    """fresh off the cow, rolled up with the hair outside and tied twice"""
    s=I();W=['#fff8e8','#ece0c8','#c8b49c','#94807a'];K=['#7c5238','#583624','#3a2218'];d=(.93,-.36);x,y,n,r=8.6,20.4,17,7.4;ex,ey=x+d[0]*n,y+d[1]*n;ux,uy=.36*r,.93*r
    M=poly([(x-ux,y-uy),(ex-ux,ey-uy),(ex+ux,ey+uy),(x+ux,y+uy)])|ell(ex,ey,r*.66,r,-20);s.obj(M,cyl(x,y,d,r,W,[.35,-.35,-.8]));O=(ell(16,10.6,3.6,3,20)|ell(23.6,16.4,4,3,-30)|ell(15.4,22.6,3,2.4)|ell(28.4,9,2.4,2.6))&M;s.on(O,cyl(x,y,d,r,K,[.2,-.5]))
    for t in (.36,.8):a,b=x+d[0]*n*t,y+d[1]*n*t;s.on(thick([(a-ux*.95,b-uy*.95),(a+1.4,b),(a+ux*.95,b+uy*.95)],1.3),'#d8b27a');s.on(thick([(a-ux*.95+1,b-uy*.95),(a+2.4,b),(a+ux*.95+1,b+uy*.95)],.6),'#6a4428')
    E=ell(x,y,r*.76,r,-20);s.obj(E,'#f2d8c0',W[3]);s.put(ell(x-.2,y-.2,r*.54,r*.74,-20),W[3]);s.put(ell(x-.2,y-.2,r*.4,r*.58,-20),'#f2d8c0');s.put(ell(x,y,r*.2,r*.32,-20),W[3]);return s
# ---- what stands about in the world: the crate of groceries on the step, with the bread, the pie, the pot and the turnips of the sheet
BREAD_S=(['....kkkkkkk..','..kkHLLHHLLk.','.kHHLLHHLLHmk','kHHLLdHLLdHmk','kHHLdHHLdHmmk','kmHHmmHHmmmdk','.kmmmmmmmddk.','..kkkkkkkkk..'],dict(k=OL,L='#fdeec0',H='#f0be68',m='#d08c40',d='#94522a'))
PIE_S=(['.....kkkkkk.....','..kkkCcCCcCkkk..','.kCcooowwwoocCk.','kCcooOwwWwwoocCk','kccooooowwooocdk','kkCcccoooocccdkk','.kkdcCccCcddkkk.','..kTTttttttuk...','...kkkkkkkkk....'],dict(k=OL,C='#f8d48a',c='#e0a24e',d='#b8722e',o='#d8742c',O='#ee9a48',w='#fdf8ea',W='#ffffff',T='#dfe4ea',t='#a4acb8',u='#6a7280'))
STEW_S=(['..........kk..','.........kyk..','..kkkkkkkykk..','.kWWWWWWWWWWk.','kkWrorbrgroWkk','kbkWWWWWWWWkdk','kbkBbbbbbbdkdk','kkkBbbbbbddkkk','..kBbbbbbddk..','..kbbbbbbddk..','...kkkkkkkk...'],dict(k=OL,W='#f4ecdc',r='#8a4a2c',o='#f08a34',b='#5f82a4',g='#6aa04a',B='#a8c0d4',d='#40607f',y='#d8b27a'))
@item
def bread_s():return small(*BREAD_S)
@item
def pie_s():return small(*PIE_S)
@item
def stew_s():return small(*STEW_S)
@item
def groc_w():
    s=I();W=WOOD;T=items_a_turnip_s();s.obj(rect(3,17,28,20),W[3])
    for q,c in T.items():
        x,y=q[0]+6,q[1]+3;s.p[(x,y)]=c;s.l.discard((x,y))
    s.stamp(2,8,*STEW_S);s.stamp(16,8,*PIE_S);s.stamp(10,12,*BREAD_S)
    for y in (19,24):s.obj(rect(3,y,28,y+3),W[2]);s.put(rect(3,y,28,y),W[1]);s.put(rect(3,y+3,28,y+3),W[3])
    for x in (3,26):s.obj(rect(x,18,x+2,29),W[1]);s.put(rect(x+2,18,x+2,29),W[3]);s.dots('#4a3428',(x+1,20),(x+1,25))
    s.put(rect(5,29,26,29)-set(s.p),W[4]);s.obj(rect(6,28,25,28),W[4]);s.dots(W[3],(9,21),(10,21),(11,21),(18,26),(19,26),(20,26),(21,21),(12,26));s.dots(W[0],(7,19),(8,19),(9,19),(7,24),(8,24));return s
def items_a_turnip_s():return T['turnip_s']().done()
