"""What the valley grows by itself, and what the kegs and the still give."""
from items_i import *
@item
def it_chicory():
    s=I();G=LEAF;P=['#cfe0ff','#8cb0f0','#5478cc','#304a8c']
    s.obj(thick([(17,30),(15.6,20),(16.6,10)],1.8),G[1]);s.on(thick([(17.8,30),(16.6,20)],.7),G[3])
    for Q in ([(16,23),(10,19),(7.6,14)],[(16,20),(22,17),(24.6,13)]):s.obj(thick(Q,1.5),G[1])
    for a in ((10.6,26,5,2,24),(22.6,26.6,5,2,-26),(20.6,21,3.2,1.5,-30)):s.obj(ell(*a),G[1] if a[0]<16 else G[2],G[3]);s.on(thick([(a[0]-2.6,a[1]-(1 if a[4]>0 else -1.2)),(a[0]+2.6,a[1]+(1 if a[4]>0 else -1.2))],.6),G[0])
    for x,y,r in ((7.2,12.6,4.8),(24.8,11.4,4.8),(16,6.6,5.2)):
        M=set()
        for i in range(10):a=i*math.pi/5;M|=thick([(x,y),(x+r*math.cos(a),y+r*.9*math.sin(a))],1.7)
        s.obj(M,lambda a,b,x=x,y=y:P[0] if (a-x)+(b-y)*1.2<-2 else P[1] if (a-x)+(b-y)*1.2<2.6 else P[2],P[3])
        for i in range(5):a=i*2*math.pi/5+.3;s.on(thick([(x+1.8*math.cos(a),y+1.6*math.sin(a)),(x+(r-1)*math.cos(a),y+(r-1)*.9*math.sin(a))],.5),P[2])
        s.put(ell(x,y,1.5,1.3),'#f4f0ff');s.dots('#4a5cb0',(int(x),int(y)))
    return s
@item
def it_rosehip():
    s=I();G=LEAF;R=['#ffb088','#e8482e','#b02a26','#6c1a22'];s.obj(thick([(27,3),(18,7),(8,6)],1.8),BARK[1]);s.on(thick([(26,3),(18,6.4),(9,5.6)],.6),BARK[0])
    for a in ((7,9,4.6,2.4,60),(24.6,9.4,4.8,2.4,-60),(18,4,3.6,1.8,-10)):s.obj(ell(*a),G[1] if a[0]<20 else G[2],G[3]);s.on(thick([(a[0]-1.6*(1 if a[4]>0 else -1)*.6,a[1]-2.4),(a[0]+1.6*(1 if a[4]>0 else -1)*.6,a[1]+2.4)],.6),G[0])
    for P in ([(14,7),(10,13)],[(18,7),(22,12)],[(16,7),(16,17)]):s.obj(thick(P,1.2),G[2])
    for x,y,r in ((9.4,17,4.6),(22.8,16.4,4.4),(16,22.4,5.2)):
        s.obj({(int(x-2),int(y+r*1.12)),(int(x),int(y+r*1.12)+1),(int(x+2),int(y+r*1.12)),(int(x-1),int(y+r*1.12)),(int(x+1),int(y+r*1.12))},'#6a5030');s.obj(ell(x,y,r,r*1.12),ball(x,y,r,r*1.12,R[1:],[.45,-.12]));s.put(ell(x-r*.36,y-r*.42,r*.3,r*.36),R[0]);s.dots('#ffffff',(int(x-r*.42),int(y-r*.5)))
    return s
@item
def it_cranberry():
    s=I();R=['#ff9a90','#d42c3c','#9c1c34','#5c1228'];G=LEAF
    for a in ((6.4,8,4.6,2.2,30),(14,5,4.4,2.2,-20),(24.6,7,4.8,2.3,-24),(28,13,3,1.8,50)):s.obj(ell(*a),G[1] if a[0]<20 else G[2],G[3]);c=math.radians(a[4]);s.on(thick([(a[0]-3*math.cos(c),a[1]-3*math.sin(c)),(a[0]+3*math.cos(c),a[1]+3*math.sin(c))],.6),G[0])
    for x,y,r in ((20,11,4.4),(11.4,11.6,4.6),(26,18,4.2),(5.8,18.4,4.2),(16,18.6,5),(22,25,4.6),(10.6,25.4,4.8)):
        s.obj(ell(x,y,r,r),ball(x,y,r,r,R[1:],[.42,-.12]),R[3]);s.put(ell(x-r*.36,y-r*.4,r*.32,r*.3),R[0]);s.dots('#ffffff',(int(x-r*.45),int(y-r*.45)));s.dots(R[3],(int(x+r*.3),int(y+r*.35)))
    return s
@item
def it_ghostcorn():
    s=I();W=['#ffffff','#e6e8f0','#c0c4d4','#8c90a8'];G=['#d8dccc','#a8b0a4','#7c8680','#50585c'];M=ell(16,13.6,6.6,12.4);s.obj(M,lambda x,y:W[1])
    for x,y in M:
        k=(x-9)%3;j=(y+((x-9)//3%2))%3;c=W[3] if k==2 or j==2 else W[0] if x<15 and j==0 else W[1] if x<18 else W[2]
        s.p[(x,y)]=c if (x,y) in s.p else c
    s.dots('#5a5e78',(13,9),(19,14));s.obj(poly([(4,12),(9,15),(14,22),(16,30.6),(11,29.6),(6.4,24)]),G[1],G[3]);s.on(thick([(5.6,14),(9.4,20),(14,29)],.8),G[0]);s.on(thick([(8.6,16.6),(12.6,22.6)],.6),G[2]);s.obj(poly([(28,12),(23,15),(18,22),(16,30.6),(21,29.6),(25.6,24)]),G[2],G[3]);s.on(thick([(26.4,14),(22.6,20),(18,29)],.8),G[1]);return s
@item
def it_pearl():
    s=I();K=['#a8a4b4','#6e6a80','#464458','#2c2a3c'];N=['#f4f0f4','#d8d4e0','#b0acc4','#8c88a4']
    U=poly([(2,14),(5,6),(12,2),(20,2),(27,6),(30,14),(24,18),(8,18)]);s.obj(U,K[1]);s.put(poly([(5,14),(7.6,8),(13,4.6),(19,4.6),(24.6,8),(27,14),(22,17),(10,17)]),N[2]);s.put(poly([(6,14),(8.4,9),(13.4,6),(17,6),(12,11),(10,16)]),N[1])
    for i in (8,13,19,24):s.on(thick([(16,18),(i,5 if 9<i<22 else 8)],.5),N[3])
    L=poly([(2,18),(9,16),(23,16),(30,18),(27,25),(20,29.6),(12,29.6),(5,25)]);s.obj(L,K[1]);s.put({q for q in L if q[1]>24 or q[0]>24},K[2]);s.on(thick([(5,22),(10,26),(16,27.4)],.8),K[0]);s.on(thick([(8,25),(16,29),(24,25)],.7),K[3]);s.put(ell(16,19,11.4,2.6),N[2]);s.put(ell(14,18.6,8,1.6),N[1])
    s.obj(ell(16,15.4,5.4,5.4),ball(16,15.4,5.4,5.4,['#ffffff','#dcd8e4','#a8a6be','#7c7a98'],[.72,.2,-.35]));s.dots('#ffffff',(14,12),(13,13),(14,13));s.dots('#f0d8dc',(18,18),(17,18),(19,17));return s
@item
def it_resin():
    s=I();A=['#fff0a8','#f8b840','#d07c1e','#8a4414'];s.obj(poly([(4,5),(12,2),(20,4),(28,2.6),(27,9),(21,11),(10,10.6),(4,10)]),BARK[1]);s.on(thick([(6,5.6),(12,3.6),(19,5.4),(26,4)],.8),BARK[0]);s.on(thick([(6,8.6),(14,8.4),(24,8)],.7),BARK[3])
    for P,W,c in (([(9,9),(8.6,16),(8.6,19)],[3,4,6.4],0),([(23.4,8),(23.8,13),(23.8,16)],[2.6,3.4,5.6],1),([(16,9),(15.8,18),(15.8,23.4)],[4,6,10.4],2)):
        M=thick(P,W);x,y=P[-1];r=W[-1]/2;s.obj(M,lambda a,b,x=x,r=r:A[1] if a<x+r*.3 else A[2]);s.on({q for q in M if (q[0]+1,q[1]+1) not in M},A[3]);s.on(ell(x+r*.2,y+r*.4,r*.5,r*.4)&M,'#ffcf60');s.on(thick([(x-r*.45,P[0][1]+3),(x-r*.5,y)],.9)&M,A[0]);s.dots('#ffffff',(int(x-r*.5),int(y-1)))
    return s
@item
def it_chaga():
    s=I();K=['#6e6468','#443c42','#2a2428','#18141a'];O=['#ffc070','#e88430','#b45a20','#74381a'];M=poly([(4,12),(9,5),(15,6),(20,3),(27,8),(29,16),(27,24),(20,29),(13,27),(7,28),(3,21)]);s.obj(M,K[1]);s.put({q for q in M if q[0]+q[1]>34},K[2])
    for x,y,r in ((9,10,3),(15,9,2.8),(21,7,2.6),(6.6,17,2.6),(9,23,2.8)):s.on(ell(x,y,r,r*.9),K[2]);s.on(ell(x-.6,y-.7,r*.72,r*.6),K[0]);s.dots('#8e8488',(int(x-1),int(y-1)))
    C=poly([(16,13),(23,10.6),(27.6,15),(26.4,22),(20.6,26.4),(15,23.6),(13,18)]);s.obj(C,O[1],K[3]);s.put({q for q in C if q[0]+q[1]>42},O[2]);s.put(ell(18.6,16,3.4,2.4,-20),O[0]);s.on(thick([(15,20),(20,19),(25,14)],.7),O[2]);s.on(thick([(17,23),(21,21.6),(25.4,18)],.7),O[3]);s.dots('#fff0c0',(17,15),(18,15),(21,13));return s
@item
def it_coin():
    s=I();C=['#eebc90','#b87c56','#80503c','#4c2e2e','#2a1a20'];M=ell(16,16,13,13);s.obj(ell(17,17.4,12.6,12.6),C[3]);z=lambda x,y:(x-15.5)*.6+(y-15.5)*.8;M=ell(15.6,15.6,12.6,12.6);s.obj(M,lambda x,y:C[0] if z(x,y)<-9 else C[1] if z(x,y)<4 else C[2]);N=ell(15.6,15.6,10.4,10.4);s.put(N,C[3]);s.put(N&ell(16.3,16.4,10,10),C[2])
    W=ell(15.6,15.6,7.4,7.4)-ell(15.6,15.6,5.4,5.4)
    for i in range(4):a=i*math.pi/4;W|=thick([(15.6-6*math.cos(a),15.6-6*math.sin(a)),(15.6+6*math.cos(a),15.6+6*math.sin(a))],1)
    W|=ell(15.6,15.6,2.2,2.2);s.put({(x+1,y+1) for x,y in W}&N,C[4]);s.put(W,C[1]);s.put({q for q in W if (q[0],q[1]-1) not in W},C[0]);s.dots(C[4],(15,15))
    for a in range(0,360,30):s.dots(C[1],(int(15.6+9*math.cos(math.radians(a))),int(15.6+9*math.sin(math.radians(a)))))
    s.on(ell(24,23,3,2.4)&M,C[4]);s.on(ell(6,20,2,2.6)&M,C[3]);s.dots('#f8d0a8',(7,8),(8,7),(9,6));return s
# ---- the kegs and the still
def bottle(G,shape,cork,label,mark,pal,fill=None,cy=20):
    """G the glass, light to dark; shape its outline; label (x0,y0,x1,y1); mark what is on it"""
    s=I();M=poly(shape);x0=min(q[0] for q in M);x1=max(q[0] for q in M);s.obj(M,across(x0,x1,[G[1],G[1],G[2],G[3]]))
    if fill:s.on({q for q in M if q[1]<fill},G[0])
    s.on({q for q in M if q[1]>=28},G[3]);s.on({(x0+1,y) for y in range(cy-5,28)}&M,G[0]);s.dots('#ffffff',(x0+1,cy-3),(x0+1,cy-2))
    t=min(q[1] for q in M);n=sorted(q[0] for q in M if q[1]==t+1);s.on({(n[0]+1,y) for y in range(t+1,t+6)},G[0]);s.obj(rect(n[0],t-3,n[-1],t),across(n[0],n[-1],cork))
    if label:
        a,b,c,d=label;s.obj(rect(a,b,c,d),'#fdf4dc',G[3]);s.put(rect(c-1,b,c,d)|rect(a,d,c,d),'#dcc8a0');w=max(map(len,mark));s.stamp((a+c+1-w)//2,(b+d+1-len(mark))//2,mark,pal)
    return s
CORK=['#ecc490','#d8a468','#a87848','#7a5234'];AMB=['#e8a858','#a8602c','#743c1e','#4a2414']
HOP=['..gg..','.gGGg.','gGgGgd','.gGgd.','gGgGgd','.gGgd.','..gd..']
@item
def ale():return bottle(AMB,[(13,4),(19,4),(19,10),(23.4,14),(24,17),(24,30),(8,30),(8,17),(8.6,14),(13,10)],['#ffe08a','#e0ac3c','#a87428','#6a4420'],(9,17,22,26),HOP,dict(g='#6aa04a',G='#a9cc62',d='#437a40'))
@item
def pumpkin_ale():return bottle(['#ffc078','#c8702c','#8e481c','#582a16'],[(13,4),(19,4),(19,10),(23.4,14),(24,17),(24,30),(8,30),(8,17),(8.6,14),(13,10)],['#f49a70','#c8503c','#8c3430','#54222a'],(9,17,22,26),['....g...','.ooGooo.','oOpoOopr','oOpoOopr','oOpoOopr','.opoopr.'],dict(g='#8ca044',G='#5c7030',o='#e99440',O='#f7bd68',p='#cf6f28',r='#9a4a20'))
GRAPE=['...gG...','..pqpp..','.pPpqpq.','..pqPp..','..qppq..','...pq...'];GP=dict(g='#6aa04a',G='#437a40',p='#8a4ca8',P='#c494dc',q='#542670')
WINE=[(13.4,4),(18.6,4),(18.6,12),(22,15),(23,18),(23,30),(9,30),(9,18),(10,15),(13.4,12)]
@item
def wine():return bottle(['#a4c08c','#4e6a44','#34482f','#1e2c22'],WINE,['#d870a0','#8c2c5c','#5c1a40','#3a102c'],(10,18,21,26),GRAPE,GP)
@item
def old_wine():
    s=bottle(['#c0a0a8','#5c2c3c','#401c2c','#28101c'],WINE,['#f08068','#c03a30','#8c2428','#58161c'],(10,18,21,26),GRAPE,GP);s.obj(rect(12,5,19,7)|{(12,8),(13,8),(15,8),(18,8),(18,9),(12,9),(15,9)},'#c03a30','#58161c');s.on(rect(12,5,13,7),'#f08068');s.on(rect(18,5,19,9),'#8c2428');s.put(rect(10,18,21,26)&{q for q in s.p if s.p[q]=='#fdf4dc'},'#e8d4a8');s.dots('#d8ccc4',(9,28),(10,28),(11,29),(20,28),(21,28));return s
@item
def whiskey():
    s=bottle(['#ffd890','#d88430','#a0541c','#6a3014'],[(12.6,4),(19.4,4),(19.4,9),(25,12),(26,14),(26,30),(6,30),(6,14),(7,12),(12.6,9)],CORK,(8,16,23,26),['...rr...','..rrrr..','rrrrrrrr','.rrrrrr.','..rrrr..','.rr.kr..','...k....'],dict(r='#c8502c',k='#7a2c1c'),fill=11);s.on({(x,11) for x in range(8,25)},'#fff0c0');return s
@item
def white_dog():
    s=I();J=['#ffffff','#e4f0f4','#b8d0da','#7e9aaa'];G=poly([(9,9),(23,9),(25,12),(25,28),(23,30),(9,30),(7,28),(7,12)]);s.obj(G,across(7,24,J));s.on({q for q in G if q[1]==14},'#ffffff');s.on({q for q in G if q[1]>14 and q[0]>9},lambda x,y:'#d4e8f0' if x<20 else '#a4c0cc');s.on({q for q in G if q[1]>28},J[3])
    s.obj(rect(8,4,23,8),across(8,23,STEEL));s.put(rect(8,6,23,6),across(8,23,STEEL[1:]+['#3c404c']));s.stamp(10,17,['kk.......kk','.kkk...kkk.','...kkkkk...','....kkk....','...kkkkk...','.kkk...kkk.','kk.......kk'],dict(k='#5a6a7c'));s.on(rect(8,13,8,26),'#ffffff');s.dots('#ffffff',(9,12),(22,24),(20,26));return s
@item
def vodka():return bottle(['#ffffff','#dceaf4','#a8c4d8','#6c8ca8'],[(13,4),(19,4),(19,9),(22,12),(22.6,14),(22.6,30),(9.4,30),(9.4,14),(10,12),(13,9)],['#9cb8e0','#4c70b0','#34508a','#20325c'],(10,17,21,26),['..tttt..','.tTttttd','tTtttkdd','ttkttddd','.tttddd.','..ddd...'],dict(t='#cfa26a',T='#ecd0a0',d='#a0754e',k='#6c4833'),fill=11)
@item
def hollow_gin():
    s=bottle(['#eafff6','#5cd8c4','#2a9a98','#1a5464'],[(13.6,4),(18.4,4),(18.4,9),(24,10),(25,12),(25,30),(7,30),(7,12),(8,10),(13.6,9)],CORK,(9,16,22,26),['..tTTt..','.tTttTt.','tTtttttd','tttTttdd','.k.ww.k.','...ww...','...wv...'],dict(t='#3cb8b0',T='#a4f8e4',d='#22808a',w='#f4ecdc',v='#c8b8a8',k='#a8d8c8'))
    s.dots('#d8fff0',(9,13),(12,12),(20,13),(22,28),(14,28));return s
def pail(top):
    """the oak pail with its hoops, full to the brim"""
    s=I();W=WOOD;B=poly([(4,13),(28,13),(25.6,30),(6.4,30)]);s.obj(thick([(5,14),(7,5),(16,2),(25,5),(27,14)],.9),STEEL[2]);s.on(thick([(7,5),(16,2)],.6),STEEL[0]);s.obj(rect(3,10,6,15),W[1]);s.obj(rect(25,10,28,15),W[3]);s.obj(B,across(5,26,[W[1],W[1],W[2],W[3]]))
    for i in range(1,6):s.on(thick([(4+i*4,14),(6.4+i*3.2,30)],.6),W[4] if i>3 else W[3])
    for y in (18,26):s.on({q for q in B if q[1] in (y,y+1)},across(5,26,STEEL[1:]));s.on({q for q in B if q[1]==y+1},STEEL[3])
    s.obj(ell(16,13,12,4),W[1]);s.put({q for q in ell(16,13,12,4) if q[0]>20},W[2]);Q=ell(16,13,10,2.9);s.put(ring(Q),W[4]);s.put(Q,top[1]);s.put({q for q in Q if q[1]<12},top[2]);s.put(ell(12.4,13.8,4.4,1.1),top[0]);return s
@item
def wort_ale():
    s=pail(['#f0b860','#c07c30','#8a5220'])
    for x,y in ((10,14),(11,14),(13,15),(20,14),(21,14),(22,13),(9,12)):s.dots('#fff0cc',(x,y))
    s.stamp(13,7,HOP,dict(g='#6aa04a',G='#a9cc62',d='#437a40'),'#2a5236');s.obj({(17,5),(18,4)},'#6aa04a');return s
@item
def wort_pump():
    s=pail(['#ffb860','#dc7c2c','#a4501c']);s.obj(poly([(11,12),(13,8),(17,6.6),(20.6,9),(20,13),(16,14.6)]),'#e99440','#7a3416');s.on(thick([(12.6,12),(14.6,8.6)],1),'#f7bd68');s.on(thick([(16,14),(17,7.4)],.6),'#9a4a20');s.on(thick([(19,13),(19.4,9)],.6),'#9a4a20');s.dots('#fff0cc',(8,13),(9,14),(22,14),(23,13));return s
def grains(s,M,C,seed,n):
    import random
    r=random.Random(seed);s.obj(M,C[1],C[3])
    for x,y in r.sample(sorted(M),min(n,len(M))):s.on({(x,y),(x+1,y)}&M,C[r.choice((0,0,2,3))]);s.on({(x,y+1)}&M,C[2])
@item
def mash_corn():
    s=pail(['#fbe284','#e8b83c','#b07c24']);grains(s,ell(16,13,10,2.9)|ell(16,10.4,7.4,4.4),['#fff2a8','#f4c840','#c88c24','#8a5818'],5,26);return s
@item
def mash_potato():
    s=pail(['#fff6dc','#ecd8ac','#c4a878']);s.obj(ell(16,13,10,2.9)|ell(13,10.6,5.4,3.6)|ell(20,11,4.4,3),lambda x,y:'#fff6dc' if x+y*2<36 else '#f0deb4' if x+y*2<42 else '#d0b484','#8c6c4a');s.obj(thick([(19,11),(25,1.6)],[2.6,2.4]),WOOD[2]);s.on(thick([(18.8,10),(24.4,1.8)],.7),WOOD[0]);s.dots('#a0754e',(12,10),(15,13),(10,13),(17,14),(22,12));s.dots('#ffffff',(10,9),(11,8),(12,8));return s
@item
def must_grape():
    s=pail(['#a868c0','#6c3088','#441c5c']);P=['#dcb4f0','#8c4cac','#5c2c7c','#34144c']
    for x,y in ((20,9.6),(12,9.4),(16,8.4),(8.6,12.6),(23.4,12.6),(18.6,12.4),(13.4,12.8)):s.obj(ell(x,y,2.5,2.4),ball(x,y,2.5,2.4,P[1:],[.35,-.2]),P[3]);s.dots(P[0],(int(x-1),int(y-1)))
    return s
def demijohn(C):
    s=I();G=poly([(13,8),(19,8),(20,11),(26,16),(28,22),(26,28),(23,30),(9,30),(6,28),(4,22),(6,16),(12,11)]);s.obj(G,'#cfe4dc');A={q for q in G if q[1]>15};s.put(A,across(4,27,C));s.put({q for q in A if q[1]==16},'#ffffff');s.put({q for q in A if q[1]>27},C[3]);s.put({q for q in G if q[1]<15 and q[0]>17},'#9cbcb4')
    s.on(thick([(8.4,17.6),(6.6,21.6),(7.6,25.6)],1.3),'#ffffff');s.obj(rect(13,5,18,8),across(13,18,CORK));s.obj(thick([(15.6,5),(15.6,2.6),(20,2),(21,5)],1),'#d8ecf0');s.obj(ell(26,12,2.4,2.8)-ell(26,12,1,1.3),'#cfe4dc')
    for x,y in ((12,20),(18,19),(21,23),(14,25),(17,22),(23,20),(11,24)):s.dots(C[0],(x,y))
    for x,y in ((13,21),(20,26),(16,27),(22,24)):s.dots(C[2],(x,y))
    return s
@item
def wash_corn():
    s=demijohn(['#fff2b0','#ecca68','#c89c40','#90682c']);s.obj(ell(16,23.6,4.6,4),'#fdf4dc','#90682c');s.stamp(14,20,['.yy.','yYyo','yYyo','gyog','ggGg','.gG.'],dict(y='#f4c840',Y='#fff2a8',o='#c88c24',g='#6aa04a',G='#437a40'));return s
@item
def wash_potato():
    s=demijohn(['#ffffff','#ece6d8','#c8bcac','#968878']);s.obj(ell(16,23.6,4.6,4),'#fdf4dc','#968878');s.stamp(13,21,['.tttt.','tTttkd','ttkttd','.tddd.'],dict(t='#cfa26a',T='#ecd0a0',d='#a0754e',k='#6c4833'));return s
