"""What lights the way, and what is left on the step. The two lanterns are the ones that hang from the hand (LANTERN_ART in src/lantern.js, LI_WALT in
src/lights365.js): the same cap, glass, base and handle, only larger. The gifts lie small on the step (<name>_s) and large in the hand."""
from items_f import *
def across(x0,x1,R,th=(.1,.34,.62,.84)):
    """light across an upright round thing: a dim edge, the bright band, then darker to the right"""
    def f(x,y):
        u=(x+.5-x0)/(x1+1-x0)
        return R[1] if u<th[0] else R[0] if u<th[1] else R[1] if u<th[2] else R[2] if u<th[3] else R[3]
    return f
@item
def li_tin():
    s=I();B=['#f2d88c','#c8a050','#8a6428','#5c4018'];W=['#fff6d0','#ffd060','#ff9a2a','#c86a18'];G=['#fae0a0','#e8b860','#c88c40','#96642c']
    s.obj(thick([(13,7),(13.4,3.6),(16,1.6),(18.6,3.6),(19,7)],.9),B[1]);s.on(thick([(18.6,3.6),(19,7)],.9),B[2]);s.obj(rect(14,5,17,6),across(14,17,B));s.obj(poly([(13.4,7),(18.6,7),(22.4,10),(23,12),(9,12),(9.6,10)]),across(9,22,B))
    s.put(rect(9,11,22,11),across(9,22,[B[1],B[2],B[3],B[3]]));s.obj(rect(7,12,24,13),across(7,24,B));M=rect(8,15,23,23);s.obj(M,G[1]);s.put(rect(21,15,22,23),G[2]);s.put(rect(23,15,23,23),G[3]);s.put(rect(8,15,8,23),G[2]);s.put(ell(16,19.6,6,5.4)&M,'#f6cc74')
    s.put(poly([(16,13.6),(18.8,17.4),(19.4,20.4),(17.8,24),(14.2,24),(12.6,20.4),(13.2,17.4)])&M,W[2]);s.put(ell(16,20.4,2.2,3.2)&M,W[1]);s.put(ell(16,21,1.1,1.9),W[0]);s.dots(W[3],(15,23),(16,23));s.put(rect(10,16,10,20),W[0]);s.dots(W[0],(11,16))
    s.obj(rect(7,25,24,26),across(7,24,B));s.put(rect(7,26,24,26),across(7,24,[B[1],B[2],B[3],B[3]]));s.obj(rect(10,28,21,29),across(10,21,[B[1],B[2],B[2],B[3]]));return s
@item
def li_walt():
    s=I();B=['#d0a45c','#9a7034','#6a4620','#4a2c10'];G=['#fffaec','#eee0c0','#cfbc94','#988462'];F=['#fff4d8','#ffd068','#f09030']
    s.obj(thick([(7,14),(6.4,7.6),(9.4,3.4),(16,1.6),(22.6,3.4),(25.6,7.6),(25,14)],.9),B[1]);s.on(thick([(22.6,3.4),(25.6,7.6),(25,14)],.9),B[2]);s.on(thick([(9.4,3.4),(14,2)],.7),B[0])
    s.obj(rect(13,5,18,7),across(13,18,B));s.obj(poly([(11,8),(21,8),(24,12),(8,12)]),across(8,23,B));s.put(rect(8,11,23,11),across(8,23,[B[1],B[2],B[3],B[3]]))
    M=ell(16,17,9.2,6,0,2.4)&rect(0,13,31,21);s.obj(M,lambda x,y:G[2] if x<8 else G[1] if x<19 else G[2] if x<23 else G[3]);s.put(ell(12,16,3.4,3)&M,G[0]);s.put(poly([(16,12.6),(18.4,16),(18.8,18.6),(17.4,21),(14.6,21),(13.2,18.6),(13.8,16)])&M,F[2]);s.put(ell(16,18.6,1.5,2.4)&M,F[1]);s.dots(F[0],(15,18),(16,18),(15,19),(16,19));s.dots('#3a2414',(15,21),(16,21))
    s.obj(rect(8,23,23,24),across(8,23,B));s.obj(rect(6,25,25,29),across(6,25,B));s.put(rect(6,29,25,29),across(6,25,[B[1],B[2],B[3],B[3]]))
    for x in (8,10,11,13,15,16,18,20,21,23):s.dots('#24140a',(x,27))
    for x in (8,11,13,16,18,21,23):s.dots('#24140a',(x,26 if x%2 else 28))
    return s
@item
def li_flash():
    s=I();K=['#9a9ab0','#565668','#343442','#1c1c26'];C=['#ffffff','#d2d8e4','#8f96a6','#4c5260'];d=(.72,-.69)
    s.obj(thick([(5,27),(18,14.6)],6.4),cyl(5,27,d,3.4,K,[.55,.1,-.5]))
    for i in range(4):
        x,y=7.4+i*2.6,24.7-i*2.5;s.on(thick([(x-2,y-2),(x+2,y+2)],.7),K[3]);s.on(thick([(x-1.8,y-3),(x-.8,y-2)],.6),K[0])
    s.obj(poly([(14.6,12.8),(20.2,18.4),(23.6,18.6),(28.6,13.4),(18.8,3.6),(14.4,9)]),cyl(18,14,d,7,C,[.5,.05,-.45]));s.on(thick([(15.6,10.6),(22,17)],.7),C[3])
    s.obj(ell(24.2,8.4,3.2,7.2,-45),C[1]);s.put(ell(24.4,8.2,2.2,6,-45),'#dce8ff');s.put(ell(23.4,7,1.4,3.4,-45),'#ffffff');s.dots('#8fa4c8',(27,11),(28,12),(28,11));s.obj(rect(13,17,14,18),'#a03a32','#4c1c20');return s
@item
def li_hood():
    """the tin reflector, bent round the tin lantern it is made for: its roof goes over the cap, its inside throws the light forward"""
    s=I();T=['#f0f2f0','#bcc4cc','#858e98','#565c66'];W=['#fff0c8','#e8c890','#c8a070','#8a7050'];M={(x,y) for x in range(3,29) for y in range(7,31) if y<=26+3.4*abs((x-15.5)/13)**2.2}
    def f(x,y):
        u=(x-2.5)/26;return W[3] if u<.12 else W[2] if u<.22 else W[1] if u<.36 else W[0] if u<.64 else W[1] if u<.78 else W[2] if u<.88 else W[3]
    s.obj(M,f);s.put(rect(3,7,28,9)&M,T[3]);s.put({(x,y) for x,y in M if x in (3,4)},lambda x,y:T[0] if x==3 else T[1]);s.put({(x,y) for x,y in M if x in (27,28)},lambda x,y:T[1] if x==27 else T[2]);s.put({(x,y) for x,y in M if (x,y+1) not in M},T[1])
    R=ell(16,6,14,4.2);s.obj(R,lambda x,y:T[0] if y<6 and x<21 else T[1] if y<8 else T[2]);s.dots('#ffffff',(8,4),(9,4),(10,3))
    s.stamp(9,3,['......k.......','.....kbk......','....kb.kk.....','....kb.kdk....','.....kkkk.....','....kBBbbk....','...kHBBBbbk...','..kHBBBBbbdk..','.kkkkkkkkkkkk.','kHBBBBBbbbbddk','kkkkkkkkkkkkkk','.kGffFFFffgok.','.kWfFFWFFfgok.','.kWfFWWWFfgok.','.kWfFWWWFfgok.','.kGfFFWFFfgok.','.kGgfFFFfggok.','.kkkkkkkkkkkk.','kHBBBBBbbbbddk','kbbbbbbddddddk','.kkkkkkkkkkkk.','...kBBbbbdk...','...kkkkkkkk...'],
        dict(k=OL,H='#f2d88c',B='#c8a050',b='#a87e3a',d='#5c4018',G='#fae0a0',g='#c88c40',o='#96642c',W='#fff6d0',F='#ffd060',f='#ff9a2a'))
    return s
@item
def li_cell():
    s=I();K=['#8c8ca4','#56566a','#343442','#1c1c26'];C=['#f0b080','#c8804a','#8c4a28','#5a2c1a'];B=BRASS
    s.obj(rect(13,2,18,5),across(13,18,B));s.obj(ell(16,7,8,2.4),'#ccd2de');s.put(ell(17,7.4,6,1.4),'#969caa');s.obj(rect(8,8,23,28)|ell(16,28,8,2.4),across(8,23,K));s.put(ell(16,8,8,1.6)-ell(16,7,8,1.6),K[0]);s.obj(rect(8,12,23,20),across(8,23,C),K[3])
    s.put(rect(15,13,16,19)|rect(12,15,19,17),'#fbe9c8');s.dots('#d8b890',(16,19),(19,17),(18,17));s.put(rect(8,28,23,29)&set(s.p),K[3]);return s
@item
def gf3_button():
    s=I();B=['#fdf0b8','#ecc868','#c4923e','#8a5c26','#5a3816'];M=ell(16,16,13.4,13.4);z=lambda x,y:(x-15.5)*.6+(y-15.5)*.8
    s.obj(M,lambda x,y:B[0] if z(x,y)<-9 else B[1] if z(x,y)<1 else B[2] if z(x,y)<8 else B[3]);N=ell(16,16,11,11);s.put(N,B[4]);s.put(N&ell(16.8,17,10.6,10.6),'#784a1e')
    R=['mm............bb.','mmm..........bbbb','..mmmm....mmbbbbb','...mmmmmmmmmbbbbb','.....mmmmmmm.bbbb','....mm....mm..bbb','...mm......mm..b.','...mm......mm....','...mm......mm....','....mm....mm.....','.....mmmmmm......','......mmmm.......']
    H={(8+i,10+j) for j,r in enumerate(R) for i,c in enumerate(r) if c!='.'}&ell(16,16,11.4,11.4);b={(8+i,10+j) for j,r in enumerate(R) for i,c in enumerate(r) if c=='b'}
    for q in ring(H)&N:s.p[q]=B[4]
    s.put(H,B[1]);s.put({q for q in H if (q[0],q[1]-1) not in H},B[0]);s.put({q for q in H if (q[0],q[1]+1) not in H and q not in b},B[2]);s.put({q for q in b&H if q[0]>22},B[2]);s.dots('#ffffff',(8,6),(7,7),(9,5),(6,8));return s
@item
def gf3_knife():
    s=I();W=['#b8794c','#86502f','#5c3420','#3a2018'];d=(.8,-.6)
    B=poly([(15.4,14.6),(26,5.4),(30.4,3.6),(29.6,8),(25,14.6),(19.6,19.4)]);s.obj(B,STEEL[1]);s.put(poly([(15.4,14.6),(26,5.4),(30.4,3.6),(28.4,7),(17,16.2)]),STEEL[0]);s.put(poly([(19,18.8),(29,8.4),(29.6,8),(25,14.6),(19.6,19.4)]),STEEL[2]);s.on(thick([(21,12.4),(24.4,9.6)],.7),STEEL[3])
    H=poly([(3,22),(12.6,14.6),(18.6,21),(9,28.6),(4.4,28)]);s.obj(H,cyl(10,21.6,d,4.4,W,[.5,-.1,-.62]));s.put(poly([(14,13.4),(16.6,11.4),(21.8,18),(19,20.6)]),BRASS[1]);s.obj(poly([(12.6,14.6),(16.4,11.8),(21.8,18.2),(18.4,21)]),cyl(16,17,d,4.6,BRASS,[.45,-.15,-.7]))
    s.on(thick([(8.6,26.4),(17,20.2)],.6),STEEL[1]);s.dots(BRASS[3],(15,15),(16,16),(17,15),(18,17),(18,18),(19,18));s.dots(BRASS[0],(7,24),(11,21));s.dots(W[3],(8,25),(12,22));s.dots('#e8b080',(5,22),(6,21),(8,19),(9,19));return s
@item
def gf3_whistle():
    s=I();T=['#e2e8ee','#aab3c0','#767f90','#4c5260'];d=(.7,-.71)
    s.obj(thick([(5,27.4),(22,10.2)],5.6),cyl(5,27.4,d,3,T,[.55,.0,-.5]))
    for i in range(4):x,y=int(7+i*3.7),int(24-i*3.7);s.put(rect(x-1,y-1,x+1,y+1),'#3a3e4c');s.put({(x,y),(x+1,y),(x,y+1),(x+1,y+1)},'#fffdf4')
    R=['#f0907a','#c8503c','#8c3430','#54222a'];s.obj(poly([(19,8.8),(24.8,2.4),(27.6,2),(30,4.6),(29.6,7.2),(23.4,13.2)]),cyl(24,8,d,3.9,R,[.5,-.05,-.6]));s.obj({(23,8),(24,8),(24,7),(25,7)},R[3],R[2])
    s.dots('#fffdf4',(4,31),(7,30),(9,29),(12,28),(2,30),(11,26));s.dots('#d6c6b2',(8,31),(10,30));return s
@item
def gf3_marble():
    s=I();C=['#9cc8f8','#4a86d8','#2c5cb0','#1c3e80','#122a5c'];M=ell(16,16,12,12);s.obj(M,ball(16,16,12,12,C[1:],[.5,.02,-.52]))
    s.put(ell(20,20.6,6,4.6,-45)&ell(16,16,10.6,10.6),C[1]);s.put(ell(21,21.8,4,2.6,-45)&ell(16,16,10.4,10.4),C[0]);s.on(ell(16,16,11,11)-ell(14.8,14.8,11,11),C[3]);s.on(thick([(18.4,8.4),(21.6,10.4),(23.4,13)],1),C[1])
    s.put(ell(11.4,10.4,3.4,2.4,-40),'#e8f4ff');s.put(ell(11,10,2,1.4,-40),'#ffffff');s.dots('#ffffff',(22,23));return s
@item
def gf3_glasses():
    s=I();B=['#fbe9a8','#d8b060','#a07c38','#6a4c20'];G=['#ffffff','#e4f2f4','#b8d4dc','#8cb0bc']
    for P in ([(29.6,13),(27,20),(20,22.6),(8,23),(5,25.4),(4.6,27.6)],[(2.4,13),(5,20.6),(12,24.6),(24,25),(27,27),(27.4,29)]):s.obj(thick(P,1.3),B[2]);s.on(thick(P[1:4],.5),B[1])
    for x in (8.8,23.2):
        O=ell(x,12.4,7.4,7.6);N=ell(x,12.4,5.7,5.9);s.obj(O,lambda a,b,x=x:B[0] if (a-x)*.6+(b-11.9)*.8<-3 else B[1] if (a-x)*.6+(b-11.9)*.8<3 else B[2]);s.put(N,G[2]);s.put(ring(N)&O,lambda a,b,x=x:B[3] if (a-x)+(b-11.9)<0 else B[1])
        s.put({q for q in N if (q[0]-x)*.6+(q[1]-11.9)*.8<-.4},G[1]);s.put({q for q in N if (q[0]-x)*.6+(q[1]-11.9)*.8>3.2},G[3]);s.put(thick([(x-3.2,13),(x+.6,8.8)],1.3)&N,G[0]);s.on(ell(x,13.4,2,1.6)-ell(x,12.8,2,1.6),G[3])
    s.obj(thick([(14.6,10),(16,9),(17.4,10)],1),B[1]);s.dots(B[2],(1,11),(30,11));return s
@item
def gf3_key():
    s=I();B=['#f6e2a0','#cda85a','#94703a','#5e421e'];R=['#f08068','#c03a30','#7c2428']
    s.obj(thick([(9,8),(14,3),(21,2.4),(26,5.4),(25,10),(18.6,11),(12,9)],1),R[1]);s.on(thick([(14,3),(21,2.4)],.6),R[0]);s.on(thick([(25,10),(18.6,11)],.6),R[2]);s.obj(thick([(25.4,8.6),(29,11.6)],1),R[1]);s.obj(thick([(24,9.6),(26,14)],1),R[2])
    s.obj(thick([(12,13.4),(27,28.4)],3),B[1]);s.on(thick([(13,13.4),(27.6,28)],.9),B[0]);s.on(thick([(11.6,14.6),(26,29)],.7),B[3])
    s.obj(poly([(19.6,23),(22.6,26),(19,29.6),(17.6,28.2),(18.6,27.2),(17,25.6)]),B[1]);s.on(thick([(18,26),(20,28)],.6),B[3]);s.obj(thick([(13.6,17.2),(17,13.6)],1.8),B[1])
    O=ell(8.6,10,7,6.6,45);N=ell(8.6,10,3.8,3.4,45);s.obj(O-N,lambda x,y:B[0] if x+y<14 else B[1] if x+y<21 else B[2]);s.p.update({q:OL for q in ring(O-N)&N});
    for q in N-ring(O-N):s.p.pop(q,None);s.l.discard(q)
    s.l|=ring(O-N)&N;s.obj(thick([(9.4,7.4),(8,5),(10,2.6)],1),R[1]);return s
@item
def sunseed3():
    s=I();K=['#6e6672','#3e3844','#26202c'];W='#f8eed6';w='#cbbc9e'
    def one(cx,cy,a,k):
        c,q=math.cos(math.radians(a)),math.sin(math.radians(a));T=lambda u,v:(cx+(u*c-v*q)*k,cy+(u*q+v*c)*k);M=poly([T(*p) for p in ((0,-7),(1.8,-4.8),(3.6,-1.4),(4.2,1.4),(3.4,4.2),(1.4,5.8),(-1.4,5.8),(-3.4,4.2),(-4.2,1.4),(-3.6,-1.4),(-1.8,-4.8))]);s.obj(M,K[1])
        s.on(thick([T(-3,3.4),T(-3,0),T(-1.4,-4.4)],1.2*k)&M,W);s.on(thick([T(.2,4.6),T(.3,0),T(0,-5)],1*k)&M,W);s.on(thick([T(3,3.2),T(3,.2),T(1.6,-3.6)],1*k)&M,w);s.on({p for p in M if (p[0]+1,p[1]+1) not in M},K[2])
    one(9.4,10.4,-24,1.12);one(23,9.4,26,1.06);one(8,24.4,-74,.86);one(20,22.6,12,1.24);return s
# ---- the same six as they lie on the step: 16 x 16, the foot at 8,15
def small(R,P):
    s=I();s.stamp(8-len(R[0])//2,16-len(R),R,P);return s
@item
def gf3_button_s():return small(['..kkkkk..','.kWWwwbk.','kWbbbbbbk','kwbHHbHHk','kwHkHHHbk','kwHkHkbbk','kbbHHbbdk','.kbbbbdk.','..kkkkk..'],dict(k=OL,W='#fdf0b8',w='#e8c470',b='#bd8e3c',H='#fbe6a4',d='#855a24'))
@item
def gf3_knife_s():return small(['...........kk.','.........kkWk.','.......kkWSk..','.....kkWWSk...','...kkbWWSk....','.kkHkbbSk.....','kHhhhkbk......','khhhdkk.......','.kddk.........','..kk..........'],dict(k=OL,W='#f4f8fc',S='#969caa',b='#e8c470',H='#b8794c',h='#86502f',d='#5c3420'))
@item
def gf3_whistle_s():return small(['..........kk..','.........krRk.','........krrrk.','.......kTkrk..','......kTwtk...','.....kTTtk....','....kTwtk.....','...kTTtk......','..kTwtk.......','.kTTtk........','.kTtk....w....','..kk..w.......'],dict(k=OL,r='#c8503c',R='#f0907a',T='#e4eaf0',t='#8c94a2',w='#fffdf4'))
@item
def gf3_marble_s():return small(['..kkkk..','.kLbbbk.','kLWbbbdk','kbbbbbdk','kbbbbLdk','kdbbLLdk','.kdddDk.','..kkkk..'],dict(k=OL,L='#9cc8f8',W='#ffffff',b='#4a86d8',d='#2c5cb0',D='#1c3e80'))
@item
def gf3_glasses_s():return small(['..kkkk....kkkk..','.kBBBBk..kBBBBk.','kBWggGBkkBWggGBk','kBgggGBbbBgggGBk','kbgGGGbkkbgGGGbk','.kbbbbkkkkbbbbk.','..kkkkbkkbkkkk..','.....kkbbkk.....'],dict(k=OL,B='#fbe9a8',b='#d8b060',W='#ffffff',g='#cfe6ec',G='#8cb0bc'))
@item
def gf3_key_s():return small(['....rrr.......','.kkkk..r......','kYYyyk.r......','kY..kykkkkkkk.','kY..kyYYYYYYYk','kyyyykkkkbbkbk','.kkkk...kbkkbk','.........k..k.'],dict(k=OL,Y='#f6e2a0',y='#cda85a',b='#94703a',r='#c03a30'))
