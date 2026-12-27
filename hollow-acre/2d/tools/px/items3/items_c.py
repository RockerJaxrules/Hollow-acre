"""What comes after the first days, part one: carrot, cabbage and corn with their packets, the rest of the stove's food, milk, bait."""
from items_b import *
GLASS=['#f4fcf8','#cfe4dc','#9cbcb4','#6a8a86']
@item
def carrot():
    s=I()
    for a,b,c,w,k in (((21,11),(15,7),(11,3.4),2,2),((22,10),(27,9),(29.4,14),2,2),((21.5,10.5),(19,5),(18.6,1.8),2.4,1),((22,10.5),(24,5),(28,3),2.4,1),((21.6,10.4),(22,5),(23,2.4),1.6,0)):s.obj(thick([a,b,c],[1.6,w,.7]),LEAF[k],LEAF[3])
    for x,y in ((13,4),(16,5),(17,3),(21,3),(25,3),(27,5),(27,11),(25,8)):s.obj({(x,y),(x+1,y)},LEAF[1 if x<22 else 2],LEAF[3])
    C=['#ffc070','#f28a34','#d0642a','#94401f'];M=poly([(17,9.6),(20.4,8.8),(23.4,11),(24.4,14.6),(21.4,18.6),(12,26),(4,30),(3.2,29),(8,21),(13.6,13)])
    s.obj(M,lambda x,y:C[0] if x+y<25.5 or (x-21)*.62+(y-12)*.62<-1 and (x*.75+y)<27+(30-y)*.0 and False else C[1]);d=lambda x,y:((x+.5)*.8+(y+.5)*1.0)
    # across the root: a light left flank, the body, a dark lower right one
    ax,ay=22,11.5;bx,by=3.6,29.5;L=math.hypot(bx-ax,by-ay);ux,uy=(bx-ax)/L,(by-ay)/L
    def sh(x,y):
        t=((x+.5-ax)*ux+(y+.5-ay)*uy)/L;v=(x+.5-ax)*(-uy)+(y+.5-ay)*ux;w=5.6*(1-t*.85)+.4;v=v/w
        return C[0] if v<-9 else C[3] if v<-.78 else C[2] if v<-.3 else C[1] if v<.48 else C[0]
    s.put(M,sh)
    for P in ([(13.4,16.4),(16.4,18.6)],[(17.4,12.4),(20,14)],[(9.6,20.8),(12,22.6)],[(18.6,17.4),(20,18.6)],[(6.8,25),(8,26)]):s.on(thick(P,.6),C[3])
    s.dots('#ffe4b4',(14,14),(13,15),(17,11),(10,19));return s
@item
def seed_carrot():
    return packet(['#ffc88a','#e88a3c','#b85c28','#6e3420'],['...g..G.g...','..GgG.gG.G..','...gGgGgG...','....gGgG....','...ooooop...','...oOoopp...','...ookopp...','....ooop....','....oOpp....','....kopk....','.....op.....','.....op.....','......p.....'],
      dict(g='#8cc452',G='#437a40',o='#f28a34',O='#ffc070',p='#c85c26',k='#a04820'),('#a0754e','#6c4833'))
@item
def cabbage():
    s=I();K=['#eef8d0','#c0e09c','#86bc7a','#54946a','#2f6452']
    # the loose blue-green leaves it sits in, each with a turned rim, then the round tight head
    for P,r in (([(12,27),(4,27),(1.6,21),(3,14.6),(7,12),(11,17)],K[2:]),([(20,27),(28,27),(30.4,21),(29,14.6),(25,12),(21,17)],K[3:]+['#1e4640'])):
        M=poly(P);s.obj(M,r[0],K[4]);s.put({q for q in M if (q[0]-1,q[1]) not in M or (q[0],q[1]-1) not in M} if P[0][0]<16 else {q for q in M if (q[0]+1,q[1]) not in M or (q[0],q[1]-1) not in M},K[1] if P[0][0]<16 else K[2])
        sg=1 if P[0][0]<16 else -1;c=lambda x:x if sg>0 else 32-x;s.on(thick([(c(11),26),(c(7),21),(c(5),16)],.8),r[1]);s.on(thick([(c(7),21),(c(4),20)],.6),r[1])
    s.obj(ell(16,14.4,10.2,9.8,0,2.2),ball(16,14.8,11,10.8,K[:4],[.84,.36,-.2]),K[4])
    for P,c in (([(23.6,8.4),(18,10),(12,16),(10.6,22)],K[3]),([(22.8,8),(17.4,9.2),(11.4,15),(9.8,20)],K[0]),([(17.6,10.6),(22,13.4),(25,18)],K[3]),([(14.6,13.6),(18.6,17),(20.4,22)],K[3]),([(9,8.6),(12.6,9.6),(14.4,12)],K[2])):s.on({q for q in thick(P,.7) if ((q[0]-15.5)/10)**2+((q[1]-13.9)/9.6)**2<.93},c)
    F=ell(16,27,8.6,4.2);s.obj(F,ball(16,26.6,9.4,5,K[1:],[.66,.16,-.4]),K[4]);s.put(thick([(16,29.6),(16,26),(15,24)],1),K[0]);s.put(thick([(16,28),(11.6,26)],.6),K[1]);s.put(thick([(16,28),(20.4,26)],.6),K[2]);return s
@item
def seed_cabbage():
    return packet(['#a4dcc4','#5eb094','#3c7e6e','#24504c'],['....GgggG....','..GggGGgggG..','.GgGgggGgGgG.','.gGggGgggGgG.','GgggGgGgggGgk','GgGgGgGgGggGk','kGggGgggGgGgk','kgGggGggGgGkk','.kgGggggGgkk.','..kkGGGGkkk..'],
      dict(g='#b4d890',G='#6aa86a',k='#3c7a58'),('#6c4833','#42302a'))
@item
def corn():
    s=I();Y=['#fff0a8','#f8cc4c','#dc9a30','#a4642a'];s.obj(thick([(15.6,27),(15,30)],2.4),LEAF[2],LEAF[3])
    M=ell(16,14.6,5.9,13,0,2.3);s.obj(M,Y[1])
    for y in range(1,28):
        for x in range(9,23):
            if (x,y) not in M:continue
            u=(x+.5-16)/6;k=(x-10+(1 if (y//3)%2 else 0));e=y%3==2 or (x-10)%3==2;t=0 if u<-.3 else 1 if u<.42 else 2;s.p[(x,y)]=Y[min(3,t+(1 if e else 0))]
    s.obj(poly([(16,29.5),(9,27),(5.4,20),(6.4,10),(8.6,13),(11,19),(15.6,25)]),LEAF[1],LEAF[3]);s.put(thick([(7.2,13.5),(8.4,20),(13,26.4)],.8),LEAF[0])
    s.obj(poly([(16,29.5),(23,27),(27,20),(28,12),(24,14.6),(21,20),(16.4,25)]),LEAF[2],LEAF[3]);s.put(thick([(26,15.5),(23.6,21),(18.6,26.4)],.8),LEAF[1])
    s.dots('#ffffff',(13,5),(12,8));return s
@item
def seed_corn():
    return packet(['#fbe08a','#e4b440','#a8782a','#64441e'],['.....yy.....','....yYyo....','....yyyo....','...yYyyyo...','...yyyoyo...','.g.yYyyyo.G.','.gg.yyoyoGG.','.ggGyYyyoGG.','..ggGyyoGG..','..gggGyGGG..','...ggGGGG...','....gGGG....'],
      dict(g='#8cc452',G='#437a40',y='#f4c040',Y='#fff0a8',o='#c08428'),('#f4c040','#a8782a'))
@item
def pie():
    s=I();C=['#f8d48a','#e0a24e','#b8722e','#7e4224'];T=['#dfe4ea','#a4acb8','#6a7280'];s.obj(poly([(3,17),(29,17),(25,26.6),(7,26.6)]),lambda x,y:T[0] if x<9 else T[1] if x<21 else T[2]);s.put(rect(8,25,25,26)&set(s.p),T[2])
    s.obj(ell(16,15.6,13.4,7),C[1],C[3]);
    for i in range(14):
        a=i/14*2*math.pi;x,y=16+12*math.cos(a),15.4+5.9*math.sin(a);s.put(ell(x,y,1.5,1.2)&set(s.p),C[0] if y<17 and x<22 else C[1]);s.dots(C[2],(int(x+1.4),int(y+.6)))
    F=ell(16,14.8,10.2,4.7);s.put(ring(F),C[3]);s.put(F,'#d8742c');s.put({q for q in F if q[1]<12},'#a8501f');s.put(ell(12.4,15,4.6,1.7),'#ee9a48')
    s.obj(ell(19,14,3.8,2.2)|ell(18.6,12.4,2.2,1.8),'#fdf8ea','#b8722e');s.dots('#d6c6b2',(20,15),(21,14),(19,15),(18,13));s.dots('#fbe6b0',(6,14),(7,13),(9,11));return s
def bowl(c,line,stuff,deep):
    """a bowl from the stove: c its four tones, stuff what is in it"""
    s=I();s.obj(rect(11,26,20,28),c[2]);s.put(rect(17,26,20,28),c[3]);B=poly([(3,14),(29,14),(27,21),(22,26.5),(10,26.5),(5,21)])
    s.obj(B,lambda x,y:c[0] if x+y*.5<16.5 and y>16 else c[1] if x+y*.55<30 else c[2] if x+y*.6<37 else c[3])
    if line:s.on({(x,19+(1 if 9<x<22 else 0)) for x in range(4,28)},line)
    s.obj(ell(16,13,13,5.6),c[0],c[3]);s.put({q for q in ell(16,13,13,5.6) if q[0]>20 and q[1]>12},c[1]);R=ell(16,13.2,10.8,4);s.put(ring(R),c[3]);s.put(R,stuff);s.put({q for q in R if q[1]<11},deep);return s
@item
def chowder():
    s=bowl(['#a4bcdc','#5c7eb0','#3e5888','#28385e'],'#f0e6d0','#f8e6a4','#dcb868');Y='#f0b428'
    for x,y in ((8,13),(12,11),(12,15),(17,13),(21,11),(20,15),(23,13),(15,11)):s.put(rect(x,y,x+1,y),Y);s.dots('#fff0a8',(x,y));s.dots('#c08428',(x+1,y+1))
    s.stamp(9,14,['TT','tt'],dict(T='#fffdf4',t='#cfa26a'));s.stamp(18,11,['TT','tt'],dict(T='#fffdf4',t='#cfa26a'));s.dots('#437a40',(14,13),(15,14),(22,12),(11,12));return s
@item
def potato_soup():
    s=bowl(['#a8b48c','#74865c','#52643f','#34422e'],None,'#f4e8cc','#d0b88c')
    for x,y,w in ((8,12,3),(14,14,4),(20,12,3),(15,11,2)):s.put(rect(x,y,x+w-1,y),'#ecd08a');s.put(rect(x,y+1,x+w-1,y+1),'#b8925a')
    s.put(ell(12.6,14.4,1.8,1.1),'#fffdf4');s.dots('#437a40',(18,12),(19,13),(12,12),(11,15),(23,14),(17,16));s.on({(x,18) for x in range(5,27)},'#a8b48c');return s
@item
def glowstew():
    s=bowl(['#8c90a6','#5c6078','#40425a','#282a40'],None,'#3cc4b8','#22808a')
    for cx,cy in ((10,12.6),(18.6,14),(22.4,11.6)):s.obj(ell(cx,cy,2.8,1.7),'#a4f8e4','#1f6a78');s.dots('#ffffff',(int(cx-1),int(cy-1)))
    s.dots('#d4fff2',(14,15),(15,11),(13,11),(24,14));s.obj({(8,5),(8,6),(9,4)},'#a4f8e4','#22808a');s.obj({(21,3),(21,4),(22,5)},'#a4f8e4','#22808a');s.obj({(15,6),(14,7)},'#74e4d0','#22808a');return s
@item
def hash():
    s=I();T=['#f4ecd8','#d8ccb8','#a09690'];s.obj(ell(16,20,14,8.2),T[1]);s.put({q for q in ell(16,20,14,8.2) if q[0]+q[1]*1.4>50},T[2]);s.put(ell(15.6,19.2,13,7),T[0]);R=ell(16,19.4,10.6,5.4);s.put(ring(R),T[2])
    # what the card says: turnip, pumpkin, corn, fried brown, heaped anyhow
    K=dict(p=('#ffc070','#f08a34','#b85424'),t=('#fffdf4','#ead8b8','#b08a68'),q=('#d8b0dc','#ead8b8','#9468a2'),m=('#d89a58','#a8642e','#6e3a20'));L='#5c2a1c'
    s.obj(ell(16,19.4,11,4.6)|ell(13,15.6,6.4,4.6)|ell(20,16,5.6,4)|ell(16,13,4.4,3.4),K['m'][1],L)
    for x,y,k in ((9,13,'t'),(18,10,'p'),(13,9,'q'),(5,17,'p'),(22,13,'t'),(15,13,'m'),(11,17,'p'),(23,18,'p'),(17,17,'q'),(8,21,'m'),(14,21,'t'),(20,21,'m')):
        s.obj(poly([(x,y+1),(x+3,y),(x+5,y+1.4),(x+5,y+3.6),(x+2,y+4.6),(x,y+3.4)]),K[k][1],L);s.dots(K[k][0],(x+1,y+1),(x+2,y+1),(x+3,y+1),(x+1,y+2));s.dots(K[k][2],(x+4,y+3),(x+3,y+3))
    for x,y in ((12,14),(20,16),(16,20),(7,20),(25,17),(17,12),(10,20),(21,20)):s.dots('#f8d048',(x,y),(x+1,y));s.dots('#c08428',(x+1,y+1))
    s.dots('#6aa04a',(14,17),(22,17),(12,21),(19,14));s.dots('#fffdf4',(4,20),(5,21));return s
@item
def fish_fried():
    s=I();T=['#f4ecd8','#d8ccb8','#a09690'];s.obj(ell(16,19,14,9),T[1]);s.put({q for q in ell(16,19,14,9) if q[0]+q[1]*1.3>50},T[2]);s.put(ell(15.6,18.4,13,7.8),T[0]);s.put(ring(ell(16,18.4,10.6,6))&set(s.p),T[1])
    C=['#fbdc94','#e0a24e','#b8722e','#7e4224'];s.obj(poly([(20,16),(28.6,9),(27.4,14),(29.4,19),(21,18)]),C[2]);s.put(thick([(22,16),(27,11.4)],.8),C[1]);M=ell(13.6,16.8,9.6,5,-6);s.obj(M,ball(13.6,16.6,10,5.6,C,[.7,.2,-.35]))
    for x in (10,14,18):s.on(thick([(x+1.4,13.4),(x-.6,19.6)],.8),C[3])
    s.dots('#2e1a01',(6,16));s.on(thick([(8.6,14),(8,19)],.6),C[2]);s.obj(poly([(17,22),(26,21),(24,25.6),(19,26)]),'#f8dc50','#a4742a');s.put(thick([(18,22.6),(25,21.8)],.8),'#fff4b0');s.dots('#437a40',(9,23),(10,23),(10,24),(12,24));s.dots('#6aa04a',(9,22),(11,23));return s
@item
def milk():
    s=I();W=['#ffffff','#f0ece4','#ccccd4','#949ab0'];G=poly([(12,5),(20,5),(20,9),(24,14),(24,28),(22,30),(10,30),(8,28),(8,14),(12,9)]);s.obj(G,'#a8c4cc');s.put({q for q in G if q[1]>8},lambda x,y:W[1] if x<18 else W[2] if x<22 else W[3]);s.put(rect(9,15,10,27),W[0]);s.put(rect(12,8,19,8),W[0]);s.put({q for q in G if q[1]>27},W[3])
    s.obj(rect(11,2,20,5),'#c8402c');s.put(rect(11,2,20,2),'#ee7a5c');s.put(rect(18,3,20,5),'#8a2a28');s.obj(rect(9,17,22,24),'#5c7eb0','#3e5888');s.put(rect(9,17,22,17),'#a4bcdc');s.put(rect(10,18,21,23),'#fdf4dc');s.put(rect(20,18,21,23),'#dcc8a0');s.stamp(11,18,['k........','kk.wwwkww','.kwwkkkwk','..wwkkwwk','..w.w.w.k','..w.w.w..'],dict(w='#a0583a',k='#5e3a28'));return s
@item
def bait():
    s=I();T=['#f4f8fc','#ccd2de','#969caa','#5c6270']
    for P,c in (([(9,13),(7,8),(10,5),(8.6,2.8)],0),([(15,13),(16,8),(13.6,6),(15,3)],1),([(21,13),(20,9),(23.6,7),(23,3.6),(26,3)],0),([(24,13),(27,10),(29,11.6)],1)):s.obj(thick(P,2.2),['#e8949c','#c46a78'][c],'#6e2c40');s.on(thick([(a-.4,b-.5) for a,b in P],.6),['#f8c4c0','#e8949c'][c])
    s.obj(rect(5,13,26,28)|ell(16,28,10.6,2.4),lambda x,y:T[1] if x<8 else T[0] if x<10 else T[1] if x<18 else T[2] if x<24 else T[3]);s.obj(ell(16,13.4,11,3.4),T[1]);R=ell(16,13.6,9,2.2);s.put(ring(R),T[3]);s.put(R,'#4a2c22')
    s.dots('#e8949c',(9,13),(10,14),(11,14),(20,14),(21,13));s.dots('#c46a78',(14,14),(15,13),(16,13));s.dots('#7a4a34',(12,13),(18,14),(23,14))
    s.obj(rect(5,18,26,25),'#c8402c','#6e2420');s.put(rect(5,18,8,25),'#e4684c');s.put(rect(22,18,26,25),'#8a2a28');s.stamp(10,19,['...ww....','..wwww..w','.wkwwwwww','.wwwwwwww','..wwww..w','...ww....'],dict(w='#fdf0d0',k='#6e2420'));s.on({(x,26) for x in range(5,27)},T[3]);return s
