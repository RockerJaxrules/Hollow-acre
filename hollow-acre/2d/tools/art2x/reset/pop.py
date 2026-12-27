"""pop.py <2d> [cuts,] [json out]: every row and frame of his sheets laid together as the game does (base, shoes, bottom, top, outer, hair), looked at from the outline:
nib   a pixel of the figure with one neighbour or none (it sticks out, or hangs on a corner)      notch  an empty pixel with three or four neighbours in the figure
light a pixel on the rim that isn't the outline colour                                         speck  one to three coloured pixels shut in by outline, on the rim's side"""
import sys,json,glob,os,collections; import numpy as np; from PIL import Image
X=sys.argv[1]; D=X+'/spr/sh/pl/'; O=(0x2e,0x1a,0x01); TOOLS=('','_axe','_can','_hoe','_pick','_rod')
cuts=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='all' else sorted(os.path.basename(f)[8:-6] for f in glob.glob(D+'pl_hair_*_m.png') if not any(t and t+'_m.png' in f for t in TOOLS))
def sh(n,t):
    p=D+'pl_%s%s_m.png'%(n,t); return np.array(Image.open(p).convert('RGBA')) if os.path.exists(p) else None
LOOKS=[('plain',('shoes_shoes','bottom_trousers','top_tee'))]+([('coat',('shoes_shoes','bottom_trousers','top_shirt','outer_jacket')),('hoodie',('shoes_shoes','bottom_worktrousers','top_hoodie')),('overalls',('shoes_wellies','bottom_trousers','top_shirt','outer_overalls'))] if os.environ.get('LOOKS') else [])
def look(img,lay):
    a=img[...,3]>0; dark=(np.abs(img[...,:3].astype(int)-np.array(O)).sum(-1)<=6)&a; q=np.pad(a,1); n=q[:-2,1:-1].astype(int)+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:]; out=[]
    for y,x in zip(*np.nonzero(a&(n<=1))): out.append(('nib',int(x),int(y),lay[y,x]))
    for y,x in zip(*np.nonzero(~a&(n>=3))): out.append(('notch',int(x),int(y),max((lay[y+j,x+i] for j,i in ((0,1),(0,-1),(1,0),(-1,0)) if 0<=y+j<64 and 0<=x+i<48),default='')))
    for y,x in zip(*np.nonzero(a&~dark&(n<=3))): out.append(('light',int(x),int(y),lay[y,x]))
    for f in (a&~dark,a&~dark&(lay=='base')):             # all fill, then skin alone: a strip of ear beside the hair
        seen=np.zeros_like(f)
        for y,x in zip(*np.nonzero(f)):
            if seen[y,x]: continue
            st=[(y,x)]; seen[y,x]=1; c=[]
            while st:
                v,u=st.pop(); c.append((v,u))
                for j,i in ((0,1),(0,-1),(1,0),(-1,0)):
                    if 0<=v+j<64 and 0<=u+i<48 and f[v+j,u+i] and not seen[v+j,u+i]: seen[v+j,u+i]=1; st.append((v+j,u+i))
            if len(c)<=3 and any((q[v-1+1:v+3,u-1+1:u+3]).sum()<9 or not a[max(v-2,0):v+3,max(u-2,0):u+3].all() for v,u in c): out.append(('speck',int(c[0][1]),int(c[0][0]),lay[c[0][0],c[0][1]]))
    out=list(dict.fromkeys(out))
    return out
if __name__=='__main__':
    tot=collections.Counter(); per=collections.defaultdict(collections.Counter); where=collections.defaultdict(lambda: collections.defaultdict(list)); nf=0; seenF=set()
    for name,ls in LOOKS:
        for t in TOOLS:
            S=[('base',sh('base',t))]+[(l.split('_')[0],sh(l,t)) for l in ls]; H,W=S[0][1].shape[:2]
            J=json.load(open(D+'pl_base%s_m.json'%t))['frames']; R0=12 if t else 0
            under=[(n,s) for n,s in S if s is not None]
            for r in range(H//64):
                m=int(J.get(str(r+R0 if t else r),0))
                for c in range(9):
                    if not m>>c&1: continue
                    b=(slice(r*64,r*64+64),slice(c*48,c*48+48)); im=np.zeros((64,48,4),np.uint8); la=np.full((64,48),'',dtype=object)
                    for n,s in under: k=s[b][...,3]>0; im[k]=s[b][k]; la[k]=n
                    for cut in cuts:
                        h=sh_c.setdefault((cut,t),sh('hair_'+cut,t)) if 'sh_c' in globals() else globals().setdefault('sh_c',{}).setdefault((cut,t),sh('hair_'+cut,t))
                        i2=im.copy(); l2=la.copy()
                        if h is not None: k=h[b][...,3]>0; i2[k]=h[b][k]; l2[k]='hair'
                        nf+=1
                        for q in look(i2,l2):
                            who=q[3]; near=l2[max(q[2]-1,0):q[2]+2,max(q[1]-1,0):q[1]+2]; hair=(near=='hair').any()
                            key=cut if hair else '-figure-'
                            sig=(name,t,r,c,q) 
                            if not hair:
                                if sig in seenF: continue
                                seenF.add(sig)
                            per[key][q[0]]+=1; where[key][(name+t,r+R0 if t else r)].append((c,)+q)
    print(nf,'frames')
    for k in per: print(k,dict(per[k]),'|',' '.join('%s:%d'%(a[0]+'/'+str(a[1]),len(v)) for a,v in sorted(where[k].items(),key=lambda z:-len(z[1]))[:5]))
    if len(sys.argv)>3: json.dump({k:{'%s/%d'%a:v for a,v in w.items()} for k,w in where.items()},open(sys.argv[3],'w'))
