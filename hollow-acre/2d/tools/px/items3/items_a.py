"""The items of the first week, part one: what grows, wood, stone, and what is cooked. Every picture is drawn here by itself, pixel by pixel on 32 x 32: light from the
upper left, four or five tones to a material leaning warm in the light and cool in the shade, the dark line #2e1a01 of everything else in the new valley."""
from kit import *
CREAM=['#fdf8ea','#f0e6d0','#d6c6b2','#a8929a'];PURP=['#d8b0dc','#b684c0','#8a5c9a','#5c3a6c']
LEAF=['#a9cc62','#6aa04a','#437a40','#2a5236'];WOOD=['#ecd6a4','#d8b27a','#b98a56','#8c5c3c','#5e3a28'];BARK=['#bd8c5e','#8f5f40','#674030','#432624']
PUMP=['#f7bd68','#e99440','#cf6f28','#9a4a20','#5c2a1c'];STEEL=['#f4f8fc','#ccd2de','#969caa','#5c6270','#3c404c']
ROCK=['#dcd6c4','#b4afa4','#8c8984','#66636a','#45424e'];BRASS=['#fbe9a8','#e8c470','#b98c3c','#7a5226'];TATER=['#ecd0a0','#cfa26a','#a0754e','#6c4833']
T={}
def item(f):T[f.__name__]=f;return f
def leaf(s,x0,y0,x1,y1,w,ramp,vein=True):
    dx,dy=x1-x0,y1-y0;L=math.hypot(dx,dy);a=math.degrees(math.atan2(dy,dx));cx,cy=x0+dx*.6,y0+dy*.6
    s.obj(thick([(x0,y0),(x0+dx*.35,y0+dy*.35)],1.6)|ell(cx,cy,L*.42,w/2,a),lambda x,y:ramp[0] if ((x+.5-cx)*dy-(y+.5-cy)*dx)/L*(1 if dx>=0 else -1)*-1<-w*.16*0-0.6 and False else ramp[1],LEAF[3])
    M=ell(cx,cy,L*.42,w/2,a)
    s.put({q for q in M if ((q[0]+.5-cx)*(-.6)+(q[1]+.5-cy)*(-.8))>w*.17},ramp[0]);s.put({q for q in M if ((q[0]+.5-cx)*(-.6)+(q[1]+.5-cy)*(-.8))<-w*.22},ramp[2])
    if vein:s.put(thick([(x0+dx*.2,y0+dy*.2),(x0+dx*.86,y0+dy*.86)],.5),ramp[3])
@item
def turnip():
    s=I();leaf(s,14,12,4.5,4.5,6,LEAF);leaf(s,18,12,27.5,5.5,6,LEAF[1:]+['#1e3c2c']);leaf(s,16,12,16,1,7,LEAF)
    M=ell(16,18.6,9.6,7.8)|poly([(9,22),(23,22),(18.5,27),(17.5,30),(16,31),(15.4,28)])
    s.obj(M,ball(16,19,10,9,CREAM,[.62,.3,-.12]));edge=lambda x:17+[0,1,1,0,0,1,2,1,0,0,1,1,0,-1,0,1,1,0,0,0][(x-6)%20]
    s.put({q for q in M if q[1]<edge(q[0])},ball(16,18,10,9,PURP,[.86,.42,.02]));s.put({(14,28),(15,26),(16,28),(17,29)}&M,CREAM[2])
    s.dots('#f2dcf2',(10,14),(11,13),(11,14),(12,13));s.dots(CREAM[2],(12,23),(13,23),(14,23),(18,25),(19,25));return s
def packet(ramp,pic,pal,seed):
    """a paper packet: its own colour, the crop in a pale window, its seeds at its foot"""
    s=I();s.obj(rect(5,3,25,28),ramp[1]);s.put(rect(5,8,5,28)|rect(5,9,6,9),ramp[0]);s.put(rect(24,8,25,28),ramp[2]);s.put(rect(6,28,25,28),ramp[2])
    s.put(rect(5,3,25,6),ramp[0]);s.put({(x,7) for x in range(5,26) if x%4<2},ramp[0]);s.put({(x,7) for x in range(5,26) if x%4>1}|{(x,8) for x in range(6,26) if x%4<2},ramp[3]);s.put(rect(5,3,25,3),'#fdf8ea');s.put(rect(24,3,25,6),ramp[1])
    W=ell(15.4,18.4,8.7,8.7,0,3.2);s.put({q for q in ring(W)},ramp[3]);s.put(W,'#f6ecd2');s.put({q for q in W if q[1]>24 or q[0]>22},'#e0cfac')
    w=max(map(len,pic));s.stamp(15-w//2,18-len(pic)//2,pic,pal,line='#4a2e20')
    for x,y in ((26,28),(22,29),(29,29)):s.obj({(x,y),(x+1,y),(x,y-1)},seed[0]);s.dots(seed[1],(x+1,y))
    return s
@item
def seed_turnip():
    return packet(['#d0a4d8','#a674b4','#7a4e8c','#4c2e5c'],['..g...G...g.','..Gg.gG.gG..','...Gg.G.G...','....GgGG....','...ppppppq..','..pPPpppppq.','..pPpppppqq.','..wwpwwwpws.','..wWwwwwwss.','...wwwwwss..','.....wws....','......s.....'],
      dict(g='#8cc452',G='#437a40',p='#a86cb4',P='#dcb4e0',q='#74487f',w='#fffdf4',W='#ffffff',s='#c8b4b4'),('#8a4a3a','#5a2a26'))
@item
def seed_pumpkin():
    return packet(['#a9c06a','#74964a','#507040','#2e4630'],['.....g......','....gG......','..oopoooop..','.oOpoOopoop.','oOopoOopoopr','oOpooOooporr','oopoooooporr','oopoooooporr','.opoooopprr.','..pppprrr...'],
      dict(g='#8ca044',G='#5c7030',o='#e99440',O='#f7bd68',p='#cf6f28',r='#9a4a20'),('#f6ecd2','#c8b48c'))
@item
def seed_potato():
    return packet(['#9cb8cc','#6a8aa8','#486482','#2a3c56'],['.....ttttt..','...ttTTTttb.','..tTTttkttb.','.tTTtttttbb.','.tTttttttbb.','tTtkttttbbd.','tttttttkbbd.','ttttktbbbd..','.tttbbbbd...','..bbbbdd....'],
      dict(t='#cfa26a',T='#ecd0a0',b='#a0754e',d='#7a5238',k='#6c4833'),('#e0c08a','#a0754e'))
@item
def wood():
    s=I();d=(.9,-.42)
    def log(x,y,n,r,seed):
        ex,ey=x+d[0]*n,y+d[1]*n;ux,uy=.42*r,.9*r;M=poly([(x-ux,y-uy),(ex-ux,ey-uy),(ex+ux,ey+uy),(x+ux,y+uy)])|ell(ex,ey,r*.72,r,-25)
        s.obj(M,cyl(x,y,d,r,BARK,[.45,-.12,-.62]),'#2e1a01')
        for a,b,c,k in seed:
            for i in range(c):
                t=a+i;q=(int(x+d[0]*t-.42*b*r),int(y+d[1]*t-.9*b*r))
                if q in M:s.p[q]=BARK[k]
        F=ell(x,y,r*.74,r,-25);s.put(ring(F)&set(s.p),BARK[3]);s.obj(F,WOOD[1],BARK[2]);s.put(ell(x-.3,y-.4,r*.52,r*.72,-25),WOOD[0]);s.put(ring(ell(x,y,r*.2,r*.3,-25))&F,WOOD[2]);s.put({q for q in F if (q[0]+.5-x)*.5+(q[1]+.5-y)*.8>r*.62},WOOD[2])
    log(14,13.4,13.5,5,[(5,.3,4,2),(9,.7,4,1),(11,0,3,3)])
    log(8,22,18,5.8,[(5,.25,5,2),(8,-.35,5,3),(12,.62,4,1),(13,.05,4,2),(6,.75,3,1)]);return s
@item
def plank3():
    s=I()
    def board(x,y,L,W,tones,marks):
        a,b,c,e=(x,y),(x+L*1.0,y-L*.5),(x+L+W,y-L*.5+W*.5),(x+W,y+W*.5);h=3
        s.obj(poly([a,b,c,(c[0],c[1]+h),(e[0],e[1]+h),(a[0],a[1]+h)]),tones[1])
        s.put(poly([e,c,(c[0],c[1]+h),(e[0],e[1]+h)]),tones[3]);s.put(poly([a,e,(e[0],e[1]+h),(a[0],a[1]+h)]),tones[0])
        for t0,t1,w in marks:s.on({(int(x+w+t),int(y+w*.5-t*.5)) for t in range(t0,t1)},tones[2])
    board(6,20.5,15,8,WOOD[1:]+['#4a2a1e'],[(2,8,2.5),(7,13,5.5)])
    board(3.2,16,16,9,WOOD,[(3,9,3),(9,14,6)])
    board(5,10,15,9,['#f6e8c0']+WOOD[1:],[(2,9,2.4),(6,13,5.2),(1,5,6.8)]);s.dots('#5e3a28',(8,10),(21,4));return s
@item
def kindling():
    s=I();d=(.8,-.6)
    def stick(x,y,n,w,tone,line='#5e3a28'):
        ex,ey=x+d[0]*n,y+d[1]*n;p,q=.6*w/2,.8*w/2;M=poly([(x-p,y-q),(ex-p,ey-q),(ex+1,ey-.8),(ex+p,ey+q),(x+p,y+q)])
        s.obj(M,cyl(x,y,d,w/2,tone,[.28,-.4]),line);E=poly([(x-p-2,y-q+1.4),(x-p+.6,y-q-.4),(x+p+.8,y+q),(x+p-1.4,y+q+1.4)]);s.obj(E,'#fbf0cc',line)
    A=WOOD;D=BARK[:3]
    stick(9.5,13.5,18,4.4,D);stick(7,18,23,5,A[:3]);stick(13.5,20.5,18,4.6,A[1:4]);stick(6.5,23.5,21,4.8,['#f6e8c0']+A[1:3]);stick(12.5,26,18,4.6,D)
    a,b=(11.6,9.4),(22.4,23.4);s.obj({q for q in thick([a,b],2.6)},'#d8b27a','#5e3a28');s.put(thick([(10.9,10),(21.6,23.9)],.7),'#fbf0cc');s.put(thick([(12.6,9),(23.2,22.8)],.6),'#a0754e')
    s.obj(thick([(12,9),(8,7),(8.5,4),(12.5,8)],1),'#fbf0cc');s.obj(thick([(12.5,8.4),(13.5,3.6),(16.5,4),(13.5,8.6)],1),'#d8b27a');return s
@item
def stone():
    s=I();s.obj(poly([(4,20),(6.5,12),(12,6),(20,5),(26,10.5),(28,19),(25,26),(9,27)]),ROCK[2])
    s.put(poly([(6.5,12),(12,6),(20,5),(26,10.5),(19,13.5),(13,14.5)]),ROCK[0]);s.put(poly([(4,20),(6.5,12),(13,14.5),(14.5,20),(12,27),(9,27)]),ROCK[1]);s.put(poly([(19,13.5),(26,10.5),(28,19),(25,26),(21,26.5),(22,20)]),ROCK[3])
    s.put(poly([(9,23.5),(24,24),(25,26),(9,27)])&set(s.p),ROCK[3]);s.dots(ROCK[1],(18,6),(19,6),(20,6),(21,7),(22,8),(16,12),(17,12),(18,12),(10,9),(11,8));s.dots(ROCK[3],(16,15),(17,16),(17,17),(16,18),(17,19));s.dots(ROCK[4],(25,14),(24,15),(24,16),(25,17))
    s.dots(ROCK[2],(7,18),(8,19),(9,19),(10,20));s.dots('#f4f0e0',(12,8),(13,7),(14,7),(7,13),(7,14))
    s.obj(ell(25,26,4.4,3.4),ball(25,26,4.4,3.4,ROCK,[.8,.45,-.05,-.5]));return s
@item
def fiber():
    s=I();G=LEAF+['#1e3c2c']
    B=[((15,20),(8,13),(3,8),2,'#437a40'),((17,20),(24,13),(29,9),2,'#2a5236'),((15,20),(10,10),(7,3),2.2,'#437a40'),((17,20),(21,10),(25,3),2.2,'#437a40'),((16,20),(18,9),(20,1.6),2.2,'#6aa04a'),((15,20),(13,10),(13,2),2.4,'#6aa04a'),((15.5,20),(9.5,14),(5,12),1.6,'#a9cc62'),((16,20),(16,11),(16.5,5),2,'#a9cc62'),((17,20),(22,14),(26,12.5),1.6,'#6aa04a'),((15,20),(11.5,12),(10,6),1.6,'#a9cc62')]
    for a,b,c,w,col in B:s.obj(thick([a,b,c],[w,w,.6]),col,'#1e3c2c')
    for a,b,w,col in (((14,21),(9,29),2,'#437a40'),((18,21),(23,29),2,'#2a5236'),((15,21),(13,30),2,'#6aa04a'),((17,21),(18.5,30),2.2,'#437a40'),((16,21),(16,29),1.4,'#a9cc62')):s.obj(thick([a,b],w),col,'#1e3c2c')
    s.obj(rect(12,18,20,21),'#d8b27a');s.put(rect(12,18,18,18)|rect(12,20,17,20),'#f6e8c0');s.put(rect(12,19,20,19)|rect(19,20,20,21),'#a0754e');s.obj({(20,22),(21,23),(21,24),(22,25)},'#d8b27a');s.obj({(18,22),(18,23)},'#f6e8c0');return s
@item
def bread():
    s=I();C=['#f8d48a','#e0a24e','#b8722e','#844624'];M=ell(16,17,13.4,8.6,-9,2.3);s.obj(M,ball(15.5,16.5,14,9.4,C,[.7,.22,-.22]))
    for cx,cy,l in ((8.6,16.4,4.2),(15,14.4,5.2),(21.6,13.6,4.6)):
        S=ell(cx,cy,l,1.9,-58);s.put(ring(S)&{q for q in ring(S) if q[0]+q[1]*.5>cx+cy*.5},C[3]);s.put(S,'#fdeec0');s.put({q for q in S if (q[0]+.5-cx)*.85+(q[1]+.5-cy)*.53>.5},'#f0c880')
    s.dots('#fdeec0',(5,14),(6,13),(11,11));s.dots(C[3],(10,23),(11,23),(17,24),(24,20),(25,19));return s
@item
def stew():
    s=I();E=['#a8c0d4','#5f82a4','#40607f','#283e58'];s.obj(thick([(20,11),(26,2.6)],[2,2.4]),WOOD[2]);s.put(thick([(20,10),(25.4,2.6)],.6),WOOD[1])
    for x in (4,28):s.obj(ell(x-(0 if x<9 else .0),17.5,3.2,2.8)-ell(x,17.5,1.4,1.1),E[2 if x>9 else 1])
    B=poly([(5,12),(27,12),(26.4,22),(23,28),(9,28),(5.6,22)])|ell(16,26,8,3);s.obj(B,cyl(16,20,(0,-1),11,[E[3],E[2],E[1],E[0],E[1]],[.72,.28,-.5,-.78]) if 0 else (lambda x,y:E[1] if x<7 else E[0] if x<9 else E[1] if x<18 else E[2] if x<24 else E[3]))
    s.put({q for q in B if q[1]>25 and q[0]>9},E[2]);s.put({q for q in B if q[1]>26 or(q[1]>24 and q[0]>19)},E[3])
    s.obj(ell(16,12,11.6,4.6),'#f4ecd8','#283e58');R=ell(16,12.2,9.8,3.3);s.put(ring(R),'#c8b8a4');s.put(R,'#8a4a28');s.put({q for q in R if q[1]<11},'#5e2e20')
    for x,y,w,c,c2 in ((9,12,3,'#f0983c','#c8602a'),(14,13,3,'#f2dca0','#cfa26a'),(18,11,3,'#f0983c','#c8602a'),(22,12,3,'#f2dca0','#cfa26a'),(12,10,2,'#f2dca0','#cfa26a')):s.put(rect(x,y,x+w-1,y),c);s.put(rect(x,y+1,x+w-1,y+1)&R,c2)
    s.dots('#7aa848',(13,12),(18,14),(21,10),(8,11));s.dots('#b8703c',(17,13),(11,14),(16,10),(12,13));return s
