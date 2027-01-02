"""Item pictures for Hollow Acre, 32x32, every one drawn here by itself (docs in items.py). kit: masks, a lit face, a dark line round each piece.
A piece (I.obj) is laid with a dark line round it; where the line meets nothing it becomes the outline (OL), where it lies on another piece it stays the piece's own dark."""
import math
OL='#2e1a01'
def poly(P):
    M=set();ys=[p[1] for p in P];xs=[p[0] for p in P]
    for y in range(int(min(ys))-1,int(max(ys))+2):
        for x in range(int(min(xs))-1,int(max(xs))+2):
            a=False;j=len(P)-1;X=x+.5;Y=y+.5
            for i in range(len(P)):
                (x1,y1),(x2,y2)=P[i],P[j]
                if (y1>Y)!=(y2>Y) and X<(x2-x1)*(Y-y1)/(y2-y1)+x1:a=not a
                j=i
            if a:M.add((x,y))
    return M
def ell(cx,cy,rx,ry,a=0,n=2):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a));M=set();R=int(max(rx,ry))+2
    for y in range(int(cy)-R,int(cy)+R+1):
        for x in range(int(cx)-R,int(cx)+R+1):
            u=x+.5-cx;v=y+.5-cy;p=(u*c+v*s)/rx;q=(-u*s+v*c)/ry
            if abs(p)**n+abs(q)**n<=1:M.add((x,y))
    return M
def rect(x0,y0,x1,y1):return {(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)}
def thick(P,W):
    """a stroke through the points P; W: a width, or one for each point"""
    if not isinstance(W,(list,tuple)):W=[W]*len(P)
    M=set()
    for (a,wa),(b,wb) in zip(zip(P,W),list(zip(P,W))[1:]):
        L=max(1,int(math.hypot(b[0]-a[0],b[1]-a[1])*4))
        for i in range(L+1):
            t=i/L;x=a[0]+(b[0]-a[0])*t;y=a[1]+(b[1]-a[1])*t;r=(wa+(wb-wa)*t)/2;M.add((int(math.floor(x)),int(math.floor(y))))
            for Y in range(int(y-r)-1,int(y+r)+2):
                for X in range(int(x-r)-1,int(x+r)+2):
                    if (X+.5-x)**2+(Y+.5-y)**2<=r*r:M.add((X,Y))
    return M
def ring(M):return {(x+a,y+b) for x,y in M for a,b in ((1,0),(-1,0),(0,1),(0,-1))}-M
def ball(cx,cy,rx,ry,ramp,th,L=(-.5,-.62,.6)):
    """ramp light to dark, th the falling borders between its steps"""
    def f(x,y):
        u=(x+.5-cx)/rx;v=(y+.5-cy)/ry;w=max(0,1-u*u-v*v)**.5;l=u*L[0]+v*L[1]+w*L[2]
        for c,t in zip(ramp,th):
            if l>t:return c
        return ramp[-1]
    return f
def cyl(cx,cy,d,r,ramp,th):
    n=math.hypot(*d);dx,dy=d[0]/n,d[1]/n;ux,uy=(dy,-dx) if dx>0 else (-dy,dx)
    def f(x,y):
        t=((x+.5-cx)*ux+(y+.5-cy)*uy)/r
        for c,q in zip(ramp,th):
            if t>q:return c
        return ramp[-1]
    return f
class I:
    def __init__(s):s.p={};s.l=set()
    def put(s,M,c):
        for q in M:s.p[q]=c(*q) if callable(c) else c;s.l.discard(q)
        return s
    def on(s,M,c):return s.put({q for q in M if q in s.p and q not in s.l},c)
    def obj(s,M,c,line=OL):
        for q in ring(M):s.p[q]=line;s.l.add(q)
        return s.put(M,c)
    def dots(s,c,*P):return s.put(set(P),c)
    def stamp(s,x,y,R,pal,line=None):
        G={(x+i,y+j):pal[ch] for j,r in enumerate(R) for i,ch in enumerate(r) if ch in pal}
        if line:
            for q in ring(set(G)):s.p[q]=line
        s.p.update(G);s.l-=set(G);return s
    def done(s):
        for q in list(s.l):
            if any((q[0]+a,q[1]+b) not in s.p for a,b in ((1,0),(-1,0),(0,1),(0,-1))):s.p[q]=OL
        bad=[q for q in s.p if not(0<=q[0]<32 and 0<=q[1]<32)]
        if bad:print('  outside',len(bad),bad[:4])
        return s.p
