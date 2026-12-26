#!/usr/bin/env python3
"""THE KIT for the talk-box portraits (docs/PORTRAITS_NEW.md): a bust of 128 x 200 out of typed outlines, EVEN ON ITS AXIS.

  spl(pts)            a smooth line through typed points; a point with a third value is a corner
  mask(pts)           its inside (drawn eight times as large, then taken down: clean stairs)
  both(left)          one half typed, from the top of the axis down the left side to its bottom; the other half mirrored (axis x 64)
  line(pts, w)        a line of that width; sh(m, dx, dy) a mask moved; edge(m) its rim
  C()                 the canvas: fill(mask, colour, clip), grid(x, y, rows, letters, flip), px, save
"""
import numpy as np
from PIL import Image,ImageDraw
W,H,SS=128,200,8
def spl(pts,closed=True,n=14):
    P=[np.array(p[:2],float) for p in pts]; c=[len(p)>2 for p in pts]; N=len(P); out=[]
    rng=range(N) if closed else range(N-1)
    for i in rng:
        p1,p2=P[i],P[(i+1)%N]
        p0=P[i-1] if (closed or i>0) else p1; p3=P[(i+2)%N] if (closed or i+2<N) else p2
        if c[i]: p0=p1
        if c[(i+1)%N]: p3=p2
        for t in np.linspace(0,1,n,endpoint=False):
            out.append(0.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    if not closed: out.append(P[-1])
    return out
def mask(pts,closed=True):
    im=Image.new('L',(W*SS,H*SS),0); ImageDraw.Draw(im).polygon([((x+.5)*SS,(y+.5)*SS) for x,y in spl(pts,closed)],fill=255)
    a=np.asarray(im.resize((W,H),Image.BOX)); return a>=128
def limb(a,b,ra,rb):
    """a round-ended piece from a to b, ra thick (half) at a, rb at b: a finger"""
    im=Image.new('L',(W*SS,H*SS),0); d=ImageDraw.Draw(im)
    for t in np.linspace(0,1,60):
        x,y,r=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,ra+(rb-ra)*t; d.ellipse([(x+.5-r)*SS,(y+.5-r)*SS,(x+.5+r)*SS,(y+.5+r)*SS],fill=255)
    return np.asarray(im.resize((W,H),Image.BOX))>=128
def moon(a,k=.75,lift=()):
    """a bust at night: k of the game's own moon grade; lift: (colour, how much) for lit cloth that must survive the dark"""
    import bust as B
    f=a.astype(float); o=f+(B.night(a).astype(float)-f)*k
    for c,q in lift: o[np.all(a[...,:3]==hexc(c)[:3],axis=-1),:3]+=q
    o[...,3]=a[...,3]; return np.clip(np.rint(o),0,255).astype(np.uint8)
def mir(pts,ax=128): return [(ax-p[0],)+tuple(p[1:]) for p in pts][::-1]
def both(left,ax=128): return left+mir(left,ax)   # left: from the top of the axis down the left side to the axis' bottom
def sh(m,dx,dy):
    o=np.zeros_like(m); ys=slice(max(dy,0),H+min(dy,0)); yt=slice(max(-dy,0),H+min(-dy,0)); xs=slice(max(dx,0),W+min(dx,0)); xt=slice(max(-dx,0),W+min(-dx,0)); o[ys,xs]=m[yt,xt]; return o
def edge(m): return m&~(sh(m,1,0)&sh(m,-1,0)&sh(m,0,1)&sh(m,0,-1))
def hexc(h): return np.array([int(h[i:i+2],16) for i in(1,3,5)]+[255],np.uint8)
class C:
    def __init__(s): s.a=np.zeros((H,W,4),np.uint8)
    def fill(s,m,c,clip=None):
        if clip is not None: m=m&clip
        s.a[m]=hexc(c); return m
    def px(s,x,y,c): s.a[y,x]=hexc(c)
    def grid(s,x0,y0,rows,pal,flip=False):
        for j,r in enumerate(rows):
            r=r[::-1] if flip else r
            for i,ch in enumerate(r):
                if ch in pal and pal[ch]: s.a[y0+j,x0+i]=hexc(pal[ch])
    def save(s,f,k=1,bg='#403d48',box=None):
        b=Image.new('RGBA',(W,H),tuple(hexc(bg))); b.alpha_composite(Image.fromarray(s.a)); b=b.crop(box or (0,0,W,H)); b.resize((b.width*k,b.height*k),0).convert('RGB').save(f)
def line(pts,w=1.0,closed=False):
    im=Image.new('L',(W*SS,H*SS),0); q=spl(pts,closed); ImageDraw.Draw(im).line([((x+.5)*SS,(y+.5)*SS) for x,y in q],fill=255,width=int(w*SS),joint='curve')
    return np.asarray(im.resize((W,H),Image.BOX))>=118
def judge(out,a,n,sheet,pid,name,line,head=(34,12,94,86)):
    """the critics' folder, read cold: no labels, no names. piece_k: the new bust (a: by day, n: by night, sheet: its six faces);
    piece_x: today's portrait; the talk box on the game's own frames, by day and at night"""
    import os; import bust as B, bust_f as BF
    os.makedirs(out,exist_ok=True); save=lambda im,f: im.save(os.path.join(out,f)); dark=(16,18,30,255)
    for z in (1,3):
        save(B.row([B.up(a,z,B.SHEET)],['']),'piece_k_%dx.png'%z); save(B.row([B.up(n,z,dark)],[''],ground=dark),'piece_k_night_%dx.png'%z)
        save(B.row([B.up(B.today(pid,'neutral'),z,B.SHEET)],['']),'piece_x_%dx.png'%z)
    x0,y0,x1,y1=head; save(B.row([B.up(a[y0:y1,x0:x1],6,B.SHEET)],['']),'piece_k_face_6x.png'); save(B.row([B.up(B.grey(a),3,B.SHEET)],['']),'piece_k_grey_3x.png')
    f=np.concatenate([np.concatenate([sheet[y0:y1,i*W+x0:i*W+x1] for i in r],axis=1) for r in ((0,1,2),(3,4,5))],axis=0); save(B.row([B.up(f,4,B.SHEET)],['']),'piece_k_faces_4x.png')
    for q,(still,v) in sorted(B.stills(os.path.join(os.path.dirname(os.path.abspath(out)),B.STILLS)).items()):
        dpr=v.get('dpr',1); args=([e*dpr for e in v['box']],v['su']*dpr,name,line); kw=dict(fs=v.get('fs',18),ns=v.get('ns',15),pad=tuple(v.get('pad',(14,12))))
        save(B.chat_box(still,*args,B.lit(a,tuple(v['light'])) if v.get('light') else a,BF.CHAT_SCALE[q]*dpr,**kw),'chat_%s_day.png'%q)
        save(B.chat_box(Image.fromarray(B.night(np.array(still.convert('RGBA')))),*args,n,BF.CHAT_SCALE[q]*dpr,**kw),'chat_%s_night.png'%q)
    print(out,sorted(os.listdir(out)))
