"""The items of the first week, part two: bowl, pan, ores, the pocket watch, nails, lamp oil; and the small ones that lie about in the world"""
import os
from PIL import Image
from items_a import *
@item
def soup():
    s=I();C=['#e8a878','#c67c50','#985638','#6a3630'];s.obj(rect(11,26,20,28),C[2]);s.put(rect(17,26,20,28),C[3])
    B=poly([(3,14),(29,14),(27,21),(22,26.5),(10,26.5),(5,21)]);s.obj(B,lambda x,y:C[0] if x+y*.5<16.5 and y>16 else C[1] if x+y*.55<30 else C[2] if x+y*.6<37 else C[3])
    s.on({(x,19+(1 if 9<x<22 else 0)) for x in range(4,28)},'#f4e4c4')
    s.obj(ell(16,13,13,5.6),C[0],C[3]);s.put({q for q in ell(16,13,13,5.6) if q[0]>20 and q[1]>12},C[1]);R=ell(16,13.2,10.8,4);s.put(ring(R),C[3]);s.put(R,'#f4e2a8');s.put({q for q in R if q[1]<11},'#d8bc78')
    s.stamp(8,11,['..ppp..','.pwwwp.','pwwwwwp','.wwwww.'],dict(p='#9c62aa',w='#fffdf4'));s.dots('#e4d8c4',(10,13),(12,12));s.stamp(18,12,['ooo','qqq'],dict(o='#f0983c',q='#c8702a'));s.stamp(21,14,['oo','qq'],dict(o='#f0983c',q='#c8702a'));s.stamp(16,15,['www','sss'],dict(w='#fffdf4',s='#d0b088'))
    s.dots('#437a40',(16,11),(17,11),(17,10),(22,11),(23,12),(12,16));s.dots('#6aa04a',(16,10),(23,11),(13,16),(20,16))
    return s
@item
def egg():
    s=I();E=['#fffaf0','#f2e4cc','#d9bd9c','#a98672']
    for a,b,c in (((5,27),(11,24),'#b98a3c'),((8,29),(16,26),'#e8c470'),((16,28),(26,25),'#b98a3c'),((21,29),(27,28),'#e8c470'),((4,24),(9,27),'#e8c470')):s.obj(thick([a,b],1.2),c)
    t=math.radians(9);M=set()
    for y in range(2,30):
        for x in range(4,29):
            u=(x+.5-16.2)*math.cos(t)+(y+.5-16)*math.sin(t);v=-(x+.5-16.2)*math.sin(t)+(y+.5-16)*math.cos(t)
            if abs(v)<11.2 and abs(u)<=8.5*(1-(v/11.2)**2)**.5*(1+.13*v/11.2):M.add((x,y))
    s.obj(M,ball(16.2,16.6,9,11.6,E,[.68,.14,-.36]))
    s.dots('#ffffff',(12,10),(13,9),(12,11),(11,12),(13,10));s.dots('#d9bd9c',(18,12),(15,18),(12,20),(20,15),(17,22));s.dots('#a98672',(21,20),(19,24))
    for a,b,c in (((9,28.5),(14,26),'#e8c470'),((13,29.5),(22,27),'#fbe9a8'),((19,26),(25,29),'#b98a3c')):s.obj(thick([a,b],1.1),c)
    return s
@item
def egg_fried():
    s=I();s.obj(thick([(21,12),(29,3.5)],[3.4,3]),STEEL[3]);s.put(thick([(20.4,11),(28,3)],.7),STEEL[2]);s.dots(OL,(28,4))
    s.obj(ell(13.5,19,12,9.6),lambda x,y:STEEL[2] if x+y<27 else STEEL[3] if x+y<41 else STEEL[4]);R=ell(13.5,18.4,10,7.6);s.put(ring(R),'#23252e');s.put(R,'#3c404c');s.put({q for q in R if q[1]<13},'#2c2f3a')
    W=ell(11.5,18.5,6.4,4.8)|ell(16.5,17.5,4.6,3.8)|ell(14,21,5,3)|ell(8,20,3.4,2.4);s.obj(W,'#fffdf4','#8a5a30');s.put({q for q in W if (q[0],q[1]+1) not in W or (q[0]+1,q[1]) not in W},'#e8d8bc')
    s.put({q for q in W if (q[0],q[1]+1) not in W and q[0]%3==0},'#c8925a');Y=ell(13,17.6,3.9,3.2);s.put(ring(Y),'#e0b060');s.put(Y,'#f6b02e');s.put({q for q in Y if (q[0]-13)*.5+(q[1]-17.6)*.8>1},'#d8801e');s.dots('#fff0b0',(11,16),(12,16),(11,17));return s
@item
def pumpkin():
    im=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../spr/v3/pumpkin.png')).convert('RGBA');s=I()   # the one that stands in the valley, pixel for pixel
    b=im.getbbox();x0=16-(b[2]-b[0])//2-b[0];y0=17-(b[3]-b[1])//2-b[1]
    for y in range(im.height):
        for x in range(im.width):
            c=im.getpixel((x,y))
            if c[3]>200:s.p[(x+x0,y+y0)]='#%02x%02x%02x'%c[:3]
    return s
@item
def potato():
    s=I()
    def tater(cx,cy,rx,ry,a,eyes):
        s.obj(ell(cx,cy,rx,ry,a,2.3),ball(cx,cy,rx*1.05,ry*1.08,TATER,[.72,.22,-.3]))
        for x,y in eyes:s.dots(TATER[3],(x,y),(x+1,y));s.dots(TATER[0],(x,y+1),(x+1,y+1)) if x<cx else None
    tater(20.5,11.5,8,6.4,24,[(17,9),(23,10),(24,14)]);tater(12.5,19.5,9.6,7.4,-18,[(8,18),(13,16),(12,22),(18,19)])
    s.dots('#f8e6c0',(7,16),(8,15),(9,15),(16,7),(17,7));s.obj(ell(24.6,24.6,4.4,3.4,10),ball(24.6,24.6,4.6,3.6,TATER,[.75,.25,-.3]));return s
def lump(s,P,facets,ramp):
    s.obj(poly(P),ramp[2])
    for F,k in facets:s.on(poly(F),ramp[k])
def seam(s,P,top,ramp,line):
    """a piece of metal in the rock: its lit plane, its shaded one"""
    M=poly(P);s.obj(M,ramp[2],line);s.put(poly(top)&M,ramp[1]);x0,y0=min(M,key=lambda q:q[0]+q[1]);s.put({(x0,y0),(x0+1,y0)}&M,ramp[0]);s.put({q for q in M if (q[0]+1,q[1]) not in M and (q[0],q[1]+1) not in M},ramp[3])
@item
def copper():
    s=I();H=['#b4a294','#86706a','#5e4a4c','#40303a'];N=['#fff0d0','#ffb070','#dc6c30','#8a3c28']
    lump(s,[(2.5,20),(5,11.5),(10,10),(13,4),(20,2.5),(24,7.5),(29.5,11),(28.5,20),(25,27),(17,29),(8,27.5)],[([(5,11.5),(10,10),(13,4),(20,2.5),(24,7.5),(19,13),(11,15)],0),([(2.5,20),(5,11.5),(11,15),(13,23),(8,27.5)],1),([(19,13),(24,7.5),(29.5,11),(28.5,20),(23,20)],2),([(8,27.5),(13,23),(23,20),(28.5,20),(25,27),(17,29)],3)],H)
    seam(s,[(5,17),(9,13),(14,15),(13,21),(8,22)],[(5,17),(9,13),(14,15),(9,18)],N,H[3]);seam(s,[(15,8),(20,5),(23,9),(19,12.6)],[(15,8),(20,5),(23,9),(18,9)],N,H[3])
    seam(s,[(16,18),(21,14),(26,16),(25,23),(18,25)],[(16,18),(21,14),(26,16),(20,20)],N,H[3]);seam(s,[(10,24),(14,23),(15,27),(11,27)],[(10,24),(14,23),(13,25)],N,H[3])
    s.dots('#6aa890',(14,12),(15,13),(13,12),(26,14),(27,13),(16,26),(17,27),(18,27),(7,24));s.dots('#d8cabc',(13,6),(14,5),(6,12),(7,12));return s
@item
def iron():
    s=I();H=['#8c90a6','#646882','#464860','#2e2e42'];M=['#ffffff','#dce6f0','#98a8c0','#56647e'];R='#a4543c'
    lump(s,[(2.5,17),(6,8),(12,8.5),(17,3.5),(24,5),(26,11),(29.5,16),(27,25),(19,28.5),(9,28),(4,24)],[([(2.5,17),(6,8),(12,8.5),(17,3.5),(24,5),(26,11),(17,14),(8,17)],0),([(2.5,17),(8,17),(12,24),(9,28),(4,24)],1),([(17,14),(26,11),(29.5,16),(24,19)],1),([(12,24),(24,19),(29.5,16),(27,25),(19,28.5),(9,28)],3)],H)
    s.on(thick([(4,13),(11,12),(17,8),(25,9)],1.4),R);s.on(thick([(6,22),(13,22),(20,18),(28,20)],1.6),R);s.on(thick([(6,21),(13,21),(20,17),(26,18)],.6),'#c87850')
    seam(s,[(7,14),(11,10),(16,12),(14,18),(9,19)],[(7,14),(11,10),(16,12),(11,14)],M,H[3]);seam(s,[(18,15),(22,11.5),(27,14),(25,20),(20,21)],[(18,15),(22,11.5),(27,14),(22,16)],M,H[3]);seam(s,[(11,23),(16,20.5),(19,24),(15,27)],[(11,23),(16,20.5),(19,24),(14,24)],M,H[3])
    s.dots('#b8bccc',(17,4),(18,4),(16,5),(7,9),(6,10));return s
@item
def coal():
    s=I();C=['#a4acc0','#5e667c','#3a3e4e','#262834','#181820']
    lump(s,[(9,14),(12,5.5),(19,3),(25,8),(25,16),(17,19)],[([(12,5.5),(19,3),(25,8),(18,10)],1),([(9,14),(12,5.5),(18,10),(17,19)],2),([(18,10),(25,8),(25,16),(17,19)],4)],C);s.dots(C[0],(13,6),(14,6),(15,5),(16,5),(17,10),(12,8),(18,9),(19,9))
    lump(s,[(16,21),(19,14.5),(25,13),(30,18),(29,26),(22,28.5),(17,27)],[([(19,14.5),(25,13),(30,18),(24,20)],1),([(16,21),(19,14.5),(24,20),(22,28.5),(17,27)],3),([(24,20),(30,18),(29,26),(22,28.5)],4)],C);s.dots(C[0],(20,15),(21,15),(22,14),(23,19),(24,19),(23,20))
    lump(s,[(2,22),(5,15),(12,13),(18,18),(18.5,25),(12,29.5),(4,28)],[([(5,15),(12,13),(18,18),(10,20)],1),([(2,22),(5,15),(10,20),(10,29),(4,28)],2),([(10,20),(18,18),(18.5,25),(12,29.5),(10,29)],3)],C);s.dots(C[0],(6,15),(7,15),(8,14),(9,19),(10,19),(11,19),(9,20),(4,18),(4,19));return s
@item
def mushroom():
    s=I();G=['#d4fff2','#74e4d0','#34aeac','#22707e','#1a4660'];S=['#fbf6e4','#dcd4c4','#a8a0a8']
    def cap(cx,cy,rx,ry,sx,sy,w,k):
        s.obj(thick([(cx,cy),(cx+sx*.4,cy+sy*.6),(cx+sx,cy+sy)],[w,w*.9,w*1.35]),lambda x,y:S[0] if x<cx+sx*.5-w*.12 else S[1] if x<cx+sx*.5+w*.25 else S[2])
        s.obj(ell(cx,cy,rx*.94,ry*.36),G[1],G[4]);s.put({(x,int(cy+ry*.2)) for x in range(int(cx-rx*.7),int(cx+rx*.7)) if x%2},G[2])
        M={q for q in ell(cx,cy,rx,ry) if q[1]<cy};s.obj(M,ball(cx,cy+1,rx*1.02,ry*1.15,G[1:],[.74,.28,-.12]),G[4])
        for x,y,a in k:s.put(ell(cx+x,cy+y,a*1.25,a),G[0])
    cap(22.5,17,7,7.4,-1,11,3,[(-2,-4,1.3),(2.6,-2.4,.9)]);cap(12.5,13.4,10.2,11,1.5,15,4.6,[(-4,-6,2),(2.6,-7.4,1.3),(4.4,-2.8,1.5),(-6.6,-2,1.1),(-.8,-3,1)]);return s
@item
def fish():
    s=I();F=['#f2f6f6','#c4d4dc','#86a0b0','#527084','#344a60'];c,n=math.cos(math.radians(-24)),math.sin(math.radians(-24));P=lambda u,v:(14+u*c-v*n,18+u*n+v*c)
    s.obj(poly([P(9,0),P(15.5,-6),P(14.4,-.4),P(16.4,5),P(9,1.6)]),F[2]);s.put(poly([P(9,0),P(15.5,-6),P(14,-3),P(10,1)]),F[1])
    s.obj(poly([P(-4,-4),P(-1,-8.4),P(4.4,-7.4),P(6,-3)]),F[3]);s.obj(poly([P(-1,4),P(1,8.6),P(4,7.4),P(4,3.4)]),F[2])
    B=poly([P(-12,.6),P(-10,-2.4),P(-5,-5),P(1,-5.4),P(6,-3.4),P(11,-1.4),P(11,1.6),P(6,3.8),P(0,5.6),P(-6,4.8),P(-10.6,2.6)])
    def sh(x,y):v=-(x+.5-14)*n+(y+.5-18)*c if 0 else (x+.5-14)*(-n)+(y+.5-18)*c;return F[4] if v<-3.6 else F[3] if v<-1.6 else F[2] if v<.4 else F[1] if v<2.6 else F[0]
    s.obj(B,sh);uv=lambda *q:[tuple(int(math.floor(k)) for k in P(u,v)) for u,v in q]
    s.dots('#a8c0cc',*uv((-1,-2.2),(2,-2.6),(5,-1.6),(1,-3.8),(4,-3.4),(-3,-3.6),(7.6,-.8)));s.on(thick([P(-5.4,-3.6),P(-4.6,0),P(-5.6,3.4)],.6),F[4]);e=uv((-8,-1))[0];s.put(rect(e[0]-1,e[1]-1,e[0]+1,e[1]+1),'#fdf8ea');s.dots('#1c1c26',e,(e[0],e[1]+1),(e[0]+1,e[1]));s.on(thick([P(-11.6,1.2),P(-9.4,1.4)],.5),F[4]);s.dots('#e8b8a8',*uv((-3.4,1.4)));return s
@item
def watch3():
    s=I();B=BRASS
    for i,(x,y) in enumerate(((11,3),(8,4),(5,6),(3,9),(3,12),(5,15))):s.obj({(x,y),(x+1,y),(x,y+1),(x+1,y+1)} if i%2 else {(x,y),(x+1,y)},B[1 if i%2 else 2])
    s.obj(ell(17,5.4,3.6,3.2)-ell(17,5.4,1.7,1.4),B[1]);s.obj(rect(15,8,19,10),B[2]);s.put(rect(15,8,16,10),B[1])
    s.obj(ell(17,19.4,10.6,10.4),ball(17,19.4,11,11,B,[.55,.1,-.32]));D=ell(17,19.4,7.8,7.6);s.put(ring(D),B[3]);s.put(D,'#fdf8ea');s.put({q for q in D if q[0]+q[1]<30},'#e4d6bc')
    s.dots('#5e3a28',(17,13),(17,25),(16,13),(16,25),(10,19),(23,19));s.dots('#b8a088',(13,14),(20,14),(11,16),(22,16),(11,23),(22,23),(13,25),(20,25))
    s.put(thick([(16.5,19.5),(16.5,14.5)],1),'#33262c');s.put(thick([(16.5,19.5),(21,17)],1.2),'#33262c');s.dots('#c8402c',(16,19),(16,20));s.dots('#fffdf4',(9,14),(9,15),(10,13),(8,17));return s
@item
def nails3():
    s=I();M=STEEL
    def nail(x0,y0,x1,y1,w,bend=None):
        P=[(x0,y0)]+([bend] if bend else [])+[(x1,y1)];s.obj(thick(P,[w]+([w*.85] if bend else [])+[1]),M[2]);d=(P[1][0]-x0,P[1][1]-y0);L=math.hypot(*d);px,py=-d[1]/L,d[0]/L
        if px<0:px,py=-px,-py
        s.on({q for q in thick([(a-px*w*.32,b-py*w*.32) for a,b in P],.9)},M[0]);s.on({q for q in thick([(a+px*w*.36,b+py*w*.36) for a,b in P[:-1]]+[(P[-1][0],P[-1][1])],.8)},M[3])
        H=poly([(x0-px*3.6-d[0]/L*1.6,y0-py*3.6-d[1]/L*1.6),(x0+px*3.6-d[0]/L*1.6,y0+py*3.6-d[1]/L*1.6),(x0+px*3.6+d[0]/L*1.2,y0+py*3.6+d[1]/L*1.2),(x0-px*3.6+d[0]/L*1.2,y0-py*3.6+d[1]/L*1.2)]);s.obj(H,M[1]);s.put({q for q in H if (q[0]+.5-x0)*px+(q[1]+.5-y0)*py>1},M[3])
    nail(6.5,8.5,14.5,28.5,3.6);nail(26,10,17.5,28,3.6,(22.5,20));nail(16.5,4.5,16,29.5,4);s.dots('#a8604a',(9,16),(10,17),(24,16),(23,18),(16,14),(17,15),(16,21));return s
@item
def oil3():
    s=I();O=['#ffe08a','#f0b23a','#c8802a','#8a4e20'];s.obj(rect(12,2,19,6),'#c49060');s.put(rect(12,2,19,2),'#e6bc8a');s.put(rect(18,3,19,6),'#8a5c3c');s.dots('#8a5c3c',(14,4),(16,5))
    G=poly([(11,6),(21,6),(21,9),(25,13),(25,27),(23,30),(9,30),(7,27),(7,13),(11,9)]);s.obj(G,'#9cbcb4');s.put(rect(10,6,21,7)&G,'#dcece4')
    A={q for q in G if q[1]>12};s.put(A,lambda x,y:O[1] if x<12 else O[2] if x<21 else O[3]);s.put({q for q in A if q[1]==13},O[0]);s.put({q for q in A if q[1]>27},O[3]);s.put(rect(8,14,9,26)&G,'#fff6d0');s.put(rect(12,9,12,11),'#f4fcf8')
    s.obj(rect(12,16,21,25),'#fdf4dc','#8a4e20');s.put(rect(20,16,21,25)|rect(12,25,21,25),'#dcc8a0');s.stamp(14,17,['..r...','..rr..','.rrr..','rroor.','roooor','rooyor','.oyyo.'],dict(r='#c8402c',o='#f08a30',y='#ffe08a'));return s
def small(R,pal):
    s=I();w=max(map(len,R));s.stamp(8-w//2,14-len(R)+1,R,pal,line=OL);return s
@item
def turnip_s():return small(['..g..G..g..','..Gg.gG.gG.','...GggGGG..','...pppppq..','..pPPppppq.','..pPppppqq.','..wwpwwpws.','..wWwwwwss.','...wwwwss..','....wwss...','......s....'],dict(g='#8cc452',G='#437a40',p='#a86cb4',P='#dcb4e0',q='#74487f',w='#fdf8ea',W='#ffffff',s='#c8b4b4'))
@item
def egg_s():return small(['..aa...','.aWab..','.aWaab.','aWaaabb','aaaaabb','aaaaabc','.aaabc.','..bbc..'],dict(a='#f2e4cc',W='#ffffff',b='#d9bd9c',c='#a98672'))
