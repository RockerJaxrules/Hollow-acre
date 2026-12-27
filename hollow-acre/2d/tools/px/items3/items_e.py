"""The feed shop's crops (barley, hops, grapes) with their packets, and what else stands on the first shelves: flour, basket, rope, compost, feed, the bigger pack, the lamp."""
from items_d import *
@item
def barley():
    s=I();A=['#fbe9a8','#e8c470','#c0923c','#7a5226']
    def ear(x0,y0,x1,y1,k):
        """one ear on its stalk: grains in pairs, long beards"""
        s.obj(thick([(16+(x0-16)*.2,29),(x0,y0)],1.4),A[2 if k else 1],A[3]);dx,dy=x1-x0,y1-y0;L=math.hypot(dx,dy);ux,uy=dx/L,dy/L
        B=[(x1+ux*5+(i-1)*3*-uy,y1+uy*4.4+(i-1)*3*ux) for i in range(3)]
        for b in B:s.obj(thick([(x0+dx*.9,y0+dy*.9),b],.6),A[1 if k else 0],A[3])
        for i in range(4):
            t=i/3.6;x,y=x0+dx*t,y0+dy*t
            for g in (-1,1):s.obj(ell(x-uy*1.7*g,y+ux*1.7*g,2.3,1.4,math.degrees(math.atan2(uy,ux))+g*24),A[(1 if g<0 else 2) if k else (0 if g<0 else 1)],A[3])
    ear(9.8,18.4,6.4,11,1);ear(22.2,18.4,25.6,11,1);ear(16,16.4,16,7.6,0)
    s.obj(rect(13,22,19,24),'#c8402c','#6e2420');s.put(rect(13,22,16,22),'#e4684c');s.obj({(20,25),(21,26),(21,27)},'#c8402c','#6e2420');return s
@item
def seed_barley():
    return packet(['#ecd8a0','#c8a45c','#967038','#5c3e20'],['.a...a...a.','a.a..a..a.a','.b.a.a.a.b.','bBb.bBb.bBb','.b.bbBbb.b.','bBb.bBb.bBb','.b.bbBbb.b.','.s..bBb..s.','..s..s..s..','...s.s.s...','....sss....','.....s.....'],
      dict(a='#e8c470',b='#d8a844',B='#fbe9a8',s='#8c8a3c'),('#d8a844','#8c6428'))
@item
def hops():
    s=I();G=['#e0f0a0','#b0cc60','#7ea040','#4c6e30'];s.obj(thick([(3,4),(11,6),(20,4.6),(29,7)],1.6),LEAF[2],LEAF[3])
    def cone(cx,cy,rx,ry,k):
        s.obj(thick([(cx,cy-ry-3),(cx,cy-ry+1)],1),LEAF[2],LEAF[3]);M={q for q in ell(cx,cy,rx,ry,0,1.8)};s.obj(M,ball(cx,cy,rx*1.05,ry*1.1,G,[.72,.12,-.42] if not k else [.9,.4,-.2]),G[3])
        # its scales, each row set between the ones above
        for r in range(int(ry*2/3)+1):
            y=int(cy-ry+2+r*3);o=0 if r%2 else 2
            for x in range(int(cx-rx)-2,int(cx+rx)+3):
                m=(x+o-int(cx))%4
                if m==0:s.on({(x,y),(x,y+1)}&M,G[3] if x>cx or k else G[2])
                if m in (1,3):s.on({(x,y+2)}&M,G[3] if x>cx or k else G[2])
    cone(24,17,4.4,6.6,1);cone(8.4,17.4,4.6,6.8,0);cone(16.4,22,4.8,7.6,0)
    for P,c in (([(14,7),(10,1.6),(5,3),(3,8),(8,7),(9,10),(13,10)],LEAF[1]),([(20,6),(23,1.4),(28,3),(30,9),(25,8),(22,10)],LEAF[2])):s.obj(poly(P),c,LEAF[3])
    s.on(thick([(12.6,7.4),(6,4.4)],.7),LEAF[0]);s.on(thick([(21.4,6.4),(27.6,5)],.7),LEAF[1]);return s
@item
def seed_hops():
    return packet(['#d8e89c','#a4bc58','#748c38','#46582a'],['...gg.gg...','..gGGgGGg..','...ggsgg...','.....s.....','....HHh....','...HhHhd...','..HHhHhhd..','..hHhHhdd..','..HhHhdhd..','...hHhdd...','....hdd....','.....d.....'],
      dict(g='#437a40',G='#8cc452',s='#437a40',H='#e0f0a0',h='#b0cc60',d='#6e8c38'),('#6c4833','#42302a'))
@item
def grapes():
    s=I();V=['#c8a4e0','#8c5cb0','#5e3a84','#38244e'];s.obj(thick([(16,8),(17,3),(21,1.8)],1.8),WOOD[3])
    R=[(8.6,13,1),(23.4,13,2),(13,11.4,1),(19,11.4,1),(11,17,1),(21,17,2),(16,15,0),(8.8,18.4,2),(13.4,21,1),(18.8,21,2),(16,19.2,0),(15,25,1),(18,25.4,2),(16.4,28,2)]
    for x,y,k in R:s.obj(ell(x,y,2.9,2.9),ball(x,y,3.1,3.1,V[(1 if k==2 else 0):],[.86,.34,-.2] if k!=2 else [.6,.05]),V[3]);s.dots('#f0e0fa' if k!=2 else V[0],(int(x-1.2),int(y-1.3)))
    s.obj(poly([(16,8),(11,9.6),(9,7.6),(4.6,9),(5.4,5.4),(2.4,3.6),(7,3),(8,1),(11.4,3.4),(14.6,3)]),LEAF[1],LEAF[3]);s.on(thick([(14,7.2),(6,4.8)],.7),LEAF[3]);s.on(thick([(8.4,2.4),(12,4.6)],.8),LEAF[0]);s.on(thick([(9.6,5.8),(9.6,8)],.6),LEAF[2]);return s
@item
def seed_grapes():
    return packet(['#c0a0d8','#7c58a4','#563a7c','#33224c'],['....gs.....','..gGGsgg...','.gGGgggGg..','..ggvVvg...','..vVvVvVu..','..vvuvvuu..','...VvVvu...','...vvuuu...','....Vvu....','....vuu....','.....u.....'],
      dict(g='#437a40',G='#8cc452',s='#8c5c3c',V='#c8a4e0',v='#8c5cb0',u='#4e3070'),('#8c5cb0','#38244e'))
@item
def basket():
    s=I();C=['#f0d8a0','#d0a462','#a0743e','#5e3a24'];s.obj(ell(16,13.6,11.4,11.4)-ell(16,14,9,9),lambda x,y:C[0] if x<12 else C[1] if x<22 else C[2],C[3])
    B=poly([(3,14),(29,14),(26,27),(23,29.6),(9,29.6),(6,27)]);s.obj(B,C[1],C[3])
    for y in range(17,30):
        for x in range(3,30):
            if (x,y) not in B:continue
            r=(y-17)//3;c=(x+(r%2)*2)%4;t=1+(1 if x>21 else 0);s.p[(x,y)]=C[3] if (y-17)%3==2 else C[0] if c==0 and x<20 else C[min(3,t)] if c<3 else C[min(3,t+1)]
    s.obj(rect(3,13,28,16),C[1],C[3]);s.put(rect(3,13,20,13),C[0]);s.put({(x,y) for x in range(3,29) for y in range(14,17) if (x+y)%4==0},C[2]);return s
@item
def rope():
    s=I();C=['#fbeec4','#dcb878','#a87e48','#6a4428'];cx,cy=15.6,14.6
    s.obj(thick([(20,22),(24.6,25),(28,28.4)],3.2),C[1],C[3]);s.dots(C[2],(21,23),(22,24),(23,23),(24,26),(25,25),(26,27),(27,26));s.dots(C[0],(20,21),(22,22),(25,24))
    def strand(R,w,n,o,far):
        """one turn of the coil: its lay is a slanting stroke every few px"""
        O=ell(cx,cy,R,R*.93)-ell(cx,cy,R-w,(R-w)*.93);s.obj(O,C[1],C[3])
        for q in O:
            dx,dy=q[0]+.5-cx,(q[1]+.5-cy)/.93;a=math.atan2(dy,dx);r=(math.hypot(dx,dy)-(R-w))/w;k=(a/(2*math.pi)*n+r*.75+o)%1;lit=dx*.6+dy*.8
            s.p[q]=C[3] if k<.2 and lit>R*.25 else C[2] if k<.24 or lit>R*.62 else C[0] if k<.6 and lit<-R*.1 and r>.35 else C[1]
    strand(12.6,3.8,17,0,0);strand(8,3.6,11,.4,0)
    for a,b in (((4,23.6),(11,17.6)),((20.6,11.4),(26,4.6))):   # tied twice, close to the rope
        W={q for q in thick([a,b],2.6) if q in s.p};s.obj(W,'#c8402c','#6e2420');s.put({q for q in thick([(a[0]-.8,a[1]-.8),(b[0]-.8,b[1]-.8)],.8) if q in W},'#ee7a5c')
    return s
@item
def compost():
    s=I();C=['#e0cc98','#b89c68','#8a6c46','#5a4030'];D=['#8a6a48','#64462f','#432c22','#2a1c18']
    s.obj(ell(16,12,10.6,6.4)|ell(11,8.6,4,3)|ell(19.6,7.6,4.6,3.6),D[1],D[3])
    for x,y,k in ((9,8,0),(10,7,0),(14,9,2),(18,6,0),(19,5,0),(21,8,2),(13,12,0),(23,11,2),(8,11,2),(16,7,2)):s.on({(x,y),(x+1,y)},D[k])
    s.obj(thick([(20,5),(21,1.8)],1),LEAF[1],LEAF[3]);s.obj(ell(23.6,2.4,2.4,1.3,-16),LEAF[0],LEAF[3]);s.obj(ell(18,2,2,1.2,20),LEAF[1],LEAF[3])
    B=poly([(5,13),(27,13),(28,27),(25,30),(7,30),(4,27)]);s.obj(B,lambda x,y:C[0] if x<8 else C[1] if x<21 else C[2],C[3]);s.obj(rect(4,12,27,15),C[0],C[3]);s.put(rect(19,12,27,15),C[1]);s.put({(x,14) for x in range(5,27) if x%3},C[2])
    s.stamp(11,18,['....gg...','..gGGg...','.gGGGg.g.','.gGGgg.gg','..gg.gGGg','...g.gGg.','...ssgg..','....s....'],dict(g='#437a40',G='#6aa04a',s='#437a40'));return s
@item
def mc_flour():
    s=I();C=['#ffffff','#f0e6d0','#d0c0a8','#8d7a6c'];s.obj(poly([(8,8),(24,8),(27,14),(27.6,27),(25,30),(7,30),(4.4,27),(5,14)]),lambda x,y:C[0] if x<9 else C[1] if x<21 else C[2],C[3]);s.obj(poly([(7,8),(5.4,3),(10,4.6),(13,2),(17,4),(21,2),(23,4.4),(27,3),(25,8)]),C[1],C[3]);s.put(rect(18,5,24,7)&set(s.p),C[2])
    s.obj(rect(8,8,23,9),'#5c7eb0','#3e5888');s.put(rect(8,8,15,8),'#a4bcdc');s.obj(rect(9,14,22,25),'#5c7eb0','#3e5888');s.put(rect(10,15,21,24),'#fdf4dc')
    s.stamp(12,15,['...a.a..','..aAaAa.','...aAa..','.aAaAaAa','..aAaAa.','...aAa..','....s...','....s...','....s...'],dict(a='#c0923c',A='#e8c470',s='#8c6428'));s.dots(C[2],(8,27),(9,28),(14,28),(24,27));s.dots('#ffffff',(4,29),(28,29));return s
