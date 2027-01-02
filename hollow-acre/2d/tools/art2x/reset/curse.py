"""curse.py: the seventh face, "wrong" (decision 170): what speaks out of somebody, drawn over that person's own finished neutral face.
The skin goes cold and pale by the same steps of light, the eyes are black with a red pupil, the mouth is one long clenched grin. Hair, clothes and pose stay.
Four frames in <id>_wrong.png: by day, at the funeral, by night, at the funeral by night (the night by the person's own night sheet, colour for colour; the eyes keep their light).
Usage: python3 curse.py [id ...] [--out <folder>]     A new person needs a line in P: where the eyes and the mouth are in the neutral face. Grown people only (OWNER_QUEUE 170, 177)."""
import colorsys,os,sys
import numpy as np
from PIL import Image
BLK=(16,7,12);DIM=(112,10,18);RED=(236,38,30);HOT=(255,142,96);LIP=(64,14,22);GAP=(44,10,18)
P={ # eyes: box and where the pupil is; mouth: left corner, right corner, the middle of the mouth (perspective), how deep, brow lift; keep: what is no skin though it has its colour
 'hale':dict(eyes=[((49,53,60,58),(55,55)),((68,52,77,57),(72,54))],m=((55,73),(77,74),69,8),fold=[(62,69),(58,69),(55,71),(53,73),(53,76)],skin=[(24,34,82,92)],hands=[(30,150,62,200)]),
 'agnes':dict(eyes=[((47,53,59,58),(53,55)),((68,53,81,58),(75,55))],m=((53,73),(76,73),64,8),fold=[(58,69),(54,70),(51,72),(51,75)],fold2=[(71,69),(75,70),(78,72),(78,75)],skin=[(40,36,88,90)],more=[(40,150,90,196)],hands=[(40,150,90,196)]),
 'hollis':dict(eyes=[((43,50,51,54),None),((63,50,73,54),None)],m=((47,74),(68,74),57,8),fold=[],skin=[(38,24,92,72)],hands=[(56,112,96,176)],
   only={(242,199,157),(239,180,142),(253,211,171),(221,147,116),(150,87,74),(192,112,90),(192,130,104),(223,166,132),(150,73,63),(110,61,51)}),
}
# the second lot: el: the face (middle x, middle y, half width, half height) the skin's colours are read from; lips: the old mouth, painted over with skin first; neck: more boxes for the colours
def Q(l,lp,r,rp,m,el,lips=None,more=(),**k):return dict(eyes=[(l,lp),(r,rp)],m=m,el=el,lips=lips,more=list(more),skin=[(0,0,128,95)],hands=[],full=1,**k)
P.update(
 mae=Q((47,52,61,60),(54,57),(69,52,83,60),(76,57),((54,71),(76,71),65,8),(65,58,15,20),(56,70,73,78),[(58,78,70,96)]),
 june=Q((46,54,58,65),(53,60),(72,54,84,65),(77,60),((53,75),(75,75),64,8),(65,65,16,18),(55,74,73,82)),
 nell=Q((46,51,59,60),(54,56),(70,51,83,60),(75,56),((54,70),(76,70),65,8),(65,58,15,19),(56,68,73,76),[(56,82,76,97)]),
 otto=Q((46,51,54,56),(51,54),(66,51,75,56),(71,54),((47,73),(70,73),58,8),(59,54,12,10)),
 silas=Q((57,60,65,65),(62,62),(73,60,81,65),(77,62),((59,79),(80,79),71,8),(70,68,12,18),(62,80,78,86)),
 gideon=Q((48,53,59,58),(54,55),(69,53,80,58),(75,55),((53,76),(76,76),64,8),(64,50,14,16),dark=1),
 dunn=Q((48,54,59,61),(54,58),(69,54,80,61),(75,58),((51,77),(75,77),63,9),(63,58,14,14),(54,80,71,91),plus='c08268 96574a 5f332d 4b2723 4c1f1e'),
 ezra=Q((57,52,67,57),(62,54),(75,52,83,57),(78,54),((61,75),(80,75),71,7),(70,58,11,14)),
 corwin=Q((55,51,66,58),(61,55),(74,51,82,58),(78,55),((58,71),(81,71),71,8),(68,62,14,20),(61,72,79,78)),
 quinn=Q((49,56,58,61),(54,59),(67,56,77,61),(73,59),((50,77),(74,77),62,8),(62,62,17,24),(54,78,71,84),plus='5f3a30 4d2c24'),
 lyle=Q((48,54,55,59),(51,57),(65,54,74,59),(70,57),((50,78),(69,78),60,7),(59,58,12,24),(55,79,66,84),plus='66392f a05a4c cb7f69 66332d'),
 iris=Q((48,51,60,59),(55,56),(70,51,83,59),(76,56),((53,68),(75,68),64,8),(64,57,15,20),(56,67,73,77),[(56,82,70,97)],plus='d59aa0 c08092'),
 maud=Q((50,52,62,59),(57,55),(72,52,84,59),(78,55),((55,70),(78,70),67,8),(66,58,16,20),(58,70,76,77),plus='54281f'),
 ida=Q((46,55,55,62),(51,58),(66,55,77,62),(72,58),((51,73),(71,73),61,8),(62,62,14,18),(53,72,68,80),plus='e8ad95 c98676 7e4540 9c5c55 653335'),
 cora=Q((51,54,61,61),(56,58),(72,54,82,61),(77,58),((56,73),(78,73),67,8),(67,60,15,20),(58,72,75,80),plus='55302b'),
 tess=Q((47,51,56,59),(51,55),(66,51,79,59),(72,55),((50,71),(72,71),61,8),(63,56,14,20),(52,70,70,78),plus='e2a47c c27d5b 95543e 80432f c88058 7a4030 e5a779 e8aa75 ce8356 86452d 5e2c24 a25a3b'),
)
def skinlike(c):
    r,g,b,a=c
    if a<250:return False
    h,s,v=colorsys.rgb_to_hsv(r/255,g/255,b/255);return (h<.115 or h>.955) and s>(.16 if v<.93 else .07) and s<.66 and v>.42 and r-b>(28 if v<.93 else 14)
def pale(c,cold=(196,196,186)):
    r,g,b,a=c;l=(.3*r+.59*g+.11*b)/255;l=max(0,min(1,(l-.02)*1.02))
    ramp=[(0,(38,28,40)),(.28,(82,66,76)),(.45,(124,112,116)),(.62,(168,160,154)),(.78,(204,200,188)),(.92,(228,226,214)),(1,(240,240,230))]
    for (p,x),(q,y) in zip(ramp,ramp[1:]):
        if l<=q:t=(l-p)/(q-p);return tuple(round(x[i]+(y[i]-x[i])*t) for i in range(3))+(a,)
    return ramp[-1][1]+(a,)
def palette2(im,q):
    p=im.convert('RGBA').load();cx,cy,rx,ry=q['el'];L={};H={}
    inside=lambda x,y:((x-cx)/rx)**2+((y-cy)/ry)**2<=1 or any(a<=x<c and b<=y<d for a,b,c,d in q['more'])
    eye=lambda x,y:any(a-1<=x<c+1 and b-2<=y<d+1 for (a,b,c,d),_ in q['eyes']) or q['lips'] and q['lips'][0]<=x<q['lips'][2] and q['lips'][1]<=y<q['lips'][3]
    warm=lambda c:c[3]>250 and c[0]>c[1]>=c[2]-12 and c[0]-c[2]>(12 if q.get('dark') else 20) and (c[0]>70 if q.get('dark') else c[0]>104)
    for y in range(0,96):
        for x in range(128):
            c=p[x,y]
            if not warm(c) or eye(x,y):continue
            D=L if inside(x,y) else H;D[c[:3]]=D.get(c[:3],0)+1
    O={c for c,k in L.items() if k>1 and k>=H.get(c,0)*.25}
    # the shades that only lie at the skin's edges (a jaw's shadow, an ear, a neck, a lid): a warm colour that nearly always touches skin is skin too. What is hair, cloth or leather stays out by its hue, or by name (hair)
    W={}
    for y in range(1,199):
        for x in range(1,127):
            c=p[x,y]
            if warm(c) and c[:3] not in O and not any(a<=x<e and b<=y<d for (a,b,e,d),_ in q['eyes']):W.setdefault(c[:3],[]).append((x,y))
    no=set(q.get('hair',()))
    for _ in range(4):
        add=set()
        for c,P0 in W.items():
            if c in O or c in no:continue
            h,s,v=colorsys.rgb_to_hsv(*[k/255 for k in c])
            if not (h<.1 or h>.97) or s>.72:continue
            t=sum(1 for x,y in P0 if any(p[x+a,y+b][:3] in O for a in(-1,0,1) for b in(-1,0,1)))
            if t>=len(P0)*.62:add.add(c)
        if not add:break
        O|=add
    return O|{tuple(int(c[i:i+2],16) for i in(0,2,4)) for c in q.get('plus','').split()}   # (plus: shades of the skin that are the hair's or the coat's colour too)
def palette(im,n):
    """the skin's own colours, taken from the face in the day's neutral picture: only these go pale, on the hands too, whatever is worn"""
    q=P[n]
    if q.get('only'):return q['only']
    if 'el' in q:return palette2(im,q)
    p=im.convert('RGBA').load();L={}
    for b in q['skin']+q.get('more',[]):
        for y in range(b[1],b[3]):
            for x in range(b[0],min(128,b[2])):
                if skinlike(p[x,y]):L[p[x,y][:3]]=L.get(p[x,y][:3],0)+1
    return {c for c,k in L.items() if k>1}
def curse(im,n,only=None):
    q=P[n];o=im.crop((0,0,128,200)).convert('RGBA');only=only or palette(im,n);px=o.load();src=o.copy().load()
    sk=lambda c:c[3]>250 and c[:3] in only
    mix=lambda a,b:tuple(round(a[i]*.84+b[i]*.16) for i in range(3))+(a[3],)
    for box in q['skin']+[(0,95,128,200)]:
        for y in range(box[1],box[3]):
            for x in range(box[0],min(128,box[2])):
                if sk(src[x,y]):px[x,y]=mix(pale(src[x,y]),src[x,y])
    if q.get('lips'):
        a,b,c,d=q['lips']
        for y in range(b,d):
            L=[src[x,y] for x in list(range(a-5,a))+list(range(c,c+5)) if sk(src[x,y])];t=max(L,key=L.count) if L else None
            for x in range(a,c):
                if t and not sk(src[x,y]) and max(src[x,y][:3])>40:px[x,y]=mix(pale(t),t)
    for box,c in q['eyes']:
        M=[(x,y) for y in range(box[1],box[3]) for x in range(box[0],box[2]) if not sk(src[x,y])] if q.get('full') else [(x,y) for y in range(box[1],box[3]) for x in range(box[0],box[2]) if src[x,y][0]-src[x,y][2]<22 or max(src[x,y][:3])<60]
        iris=[(x,y) for x,y in M if src[x,y][2]>src[x,y][0]+25 or max(src[x,y][:3])<60]
        if not c:c=(round(sum(x for x,_ in iris)/len(iris)),round(sum(y for _,y in iris)/len(iris)))
        for x,y in M:px[x,y]=BLK+(255,)
        S=set(M);cx,cy=c
        for x,y in ((cx-1,cy),(cx+1,cy),(cx,cy-1),(cx,cy+1),(cx-1,cy-1),(cx+1,cy-1),(cx+1,cy+1),(cx-1,cy+1)):
            if (x,y) in S:px[x,y]=DIM+(255,)
        for x,y in ((cx,cy),(cx,cy-1),(cx-1,cy),(cx-1,cy-1)):
            if (x,y) in S:px[x,y]=RED+(255,)
        if q.get('full') and box[3]-box[1]>7:   # a big eye has a bigger light in it
            for x in range(cx-2,cx+3):
                for y in range(cy-2,cy+2):
                    if (x,y) in S and px[x,y][:3]==BLK and abs(x-cx+.5)+abs(y-cy+.5)<3:px[x,y]=DIM+(255,)
            for x,y in ((cx+1,cy),(cx+1,cy-1),(cx,cy+1),(cx-1,cy+1)):
                if (x,y) in S:px[x,y]=RED+(255,)
        if (cx-1,cy-1) in S:px[cx-1,cy-1]=HOT+(255,)
        for x in range(box[0],box[2]):   # sunk: the skin round the eye one step darker, a second row under it
            for y in list(range(box[1]-1,box[3]+2)):
                if (x,y) in S or not sk(src[x,y]):continue
                if any((x+a,y+b) in S for a in(-1,0,1) for b in(-2,-1,0,1)):
                    r,g,b,a=px[x,y];px[x,y]=(int(r*.66),int(g*.58),int(b*.64),a)
    (x0,y0),(x1,y1),mx,dp=q['m']
    def u(x):return (x-mx)/(mx-x0) if x<mx else (x-mx)/(x1-mx)
    T={}
    for x in range(x0,x1+1):
        t=u(x);ch=y0+(y1-y0)*(x-x0)/(x1-x0);T[x]=(round(ch+dp*.42*(1-t*t)),round(ch+dp*(1-abs(t)**2.4)))
    for x,(a,b) in T.items():
        for y in range(a,b+1):px[x,y]=GAP+(255,)
        for y in range(a-1,b+2):
            if y==a-1 or y==b+1:px[x,y]=LIP+(255,)
    w=[3,3,2,3,2,2,2,1,1,1,1]   # teeth, from the middle out; the far side in fewer pixels
    def teeth(sgn,sc):
        x=mx if sgn>0 else mx-1;i=0
        while x0<x<x1:
            n=max(1,round(w[min(i,10)]*sc))
            for k in range(n):
                X=x+sgn*k
                if X not in T or not x0+1<=X<=x1-1:continue
                a,b=T[X];mid=(a+b+1)//2+(1 if b-a>4 else 0)
                for y in range(a,b+1):
                    if y==mid and b-a>=3:continue
                    e=abs(u(X));c=(232,226,206) if e<.45 else (204,194,172) if e<.75 else (150,136,124)
                    if y>mid:c=tuple(int(v*.84) for v in c)
                    if k==n-1 and n>1:c=tuple(int(v*.66) for v in c)
                    px[X,y]=c+(255,)
            x+=sgn*n;i+=1
    teeth(-1,1);teeth(1,(x1-mx)/(mx-x0) if x1-mx<mx-x0 else 1)
    for f in ('fold','fold2'):
        L=q.get(f,[])
        for (ax,ay),(bx,by) in zip(L,L[1:]):
            n=max(abs(bx-ax),abs(by-ay))
            for k in range(n+1):
                x,y=round(ax+(bx-ax)*k/n),round(ay+(by-ay)*k/n)
                if sk(src[x,y]) and px[x,y][:3] not in (LIP,GAP):px[x,y]=(142,126,126,255)
    return o
def fr(a,i):return a[:,i*128:(i+1)*128].astype(int)
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../spr/v3/portraits/')
def load(n):return np.array(Image.open(D+n).convert('RGBA'))
def nightmap(day,ni):
    """how this person's own night sheet darkens: every colour of the day to its colour by night; a colour the day hasn't got by the nearest fit"""
    M={};X=[];Y=[]
    for i in range(6):
        d,q=fr(day,i),fr(ni,i);m=(d[...,3]>250)&(q[...,3]>250)
        for c,e in zip(map(tuple,d[m][:,:3]),map(tuple,q[m][:,:3])):M.setdefault(c,{});M[c][e]=M[c].get(e,0)+1
    best={c:max(e,key=e.get) for c,e in M.items()}
    X=np.array([list(c)+[1] for c in best],float);Y=np.array([best[c] for c in best],float);A,*_=np.linalg.lstsq(X,Y,rcond=None);err=np.abs(X@A-Y).mean()
    return best,A,err
def sheet(n):
    day=load(n+'.png');c=np.array(curse(Image.open(D+n+'.png').convert('RGBA'),n)).astype(int);d0=fr(day,0);out=[c]
    mo=n+'_mourning.png'
    if os.path.exists(D+mo):
        out.append(np.array(curse(Image.open(D+mo).convert('RGBA'),n,palette(Image.open(D+n+'.png'),n))).astype(int))
    else:out.append(c)
    def dark(src,dn,nn):
        best,A,err=nightmap(load(dn),load(nn));o=src.copy();eye={RED,HOT,DIM}
        U,ix=np.unique(o.reshape(-1,4),axis=0,return_inverse=True);V=U.copy()
        for i,u in enumerate(U):
            k=tuple(int(v) for v in u[:3])
            if u[3]<1:continue
            V[i,:3]=[min(255,int(v*(1.25 if k==DIM else 1))) for v in k] if k in eye else best[k] if k in best else np.clip(np.array(list(k)+[1.])@A,0,255).round()
        return V[ix.reshape(-1)].reshape(o.shape)
    out.append(dark(out[0],n+'.png',n+'_night.png'))
    out.append(dark(out[1],mo,n+'_mourning_night.png') if os.path.exists(D+n+'_mourning_night.png') else out[2])
    return Image.fromarray(np.concatenate(out,axis=1).astype('uint8'))
if __name__=='__main__':
    A=sys.argv[1:];O=A[A.index('--out')+1] if '--out' in A else D;L=[a for a in A if a in P] or list(P)
    for n in L:sheet(n).save(os.path.join(O,n+'_wrong.png'),optimize=True);print(n)
