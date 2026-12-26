#!/usr/bin/env python3
"""CAITLYN's bust (id mae, 25), the third construction, on the kit (bust_kit.py): a head and body even on their axis, both eyes on one
level and of one size, long blonde hair with pink ends, glasses, a black scoop-neck top, jeans, a hand on her hip.

  python3 bust_mae5.py <out.png>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bust_kit import *  # noqa: E402,F403
SK=dict(line='#7a3b33',deep='#b4685a',shad='#d9977f',base='#f3c3a2',light='#fcdcbd',hi='#fff0dc',blush='#eea592')
HR=dict(line='#3d2416',A='#6b4522',B='#96682c',C='#c4933f',D='#dfb65c',E='#f3d785',F='#fff3c4')
PK=dict(a='#8c3f6c',b='#c4639a',c='#e78db6',d='#f7bcd2')
TP=dict(line='#14121a',Q='#201e28',R='#302e3b',T='#46444f',U='#62606e')
import math
Y=np.arange(H)[:,None]*np.ones((1,W),int); X=np.ones((H,1),int)*np.arange(W)[None,:]
D=-5   # the body sits this much higher than in the first construction
def dn(p): return [(q[0],q[1]+D)+tuple(q[2:]) for q in p]
def outline(c,m,col,skip=None):
    e=edge(m)
    if skip is not None: e&=~skip
    c.fill(e,col)
# ---------------------------------------------------------------- hair by locks: every lock runs between two guide curves
OUT_=[(63,17),(49,16),(36,24),(29,41),(28,61),(30,80),(27,98),(24,115),(28,132),(34,148)]
INN_=[(64,25),(58,33),(51,42),(45,52),(43,66),(45,80),(49,93),(50,107),(48,121),(50,136)]
def guide(t,n=120):
    P=[((1-t)*a[0]+t*b[0],(1-t)*a[1]+t*b[1]) for a,b in zip(OUT_,INN_)]
    q=spl(P,False,14); i=np.linspace(0,len(q)-1,n).round().astype(int); return [q[k] for k in i]
def lock(t0,t1,s0=0,s1=1.0,taper=.72,bend=0,flip=False):
    n=120; a,b=guide(t0,n),guide(t1,n); L,R=[],[]
    for k in range(n):
        s=k/(n-1)
        if s<s0 or s>s1: continue
        w=1.0 if s<taper*s1 else max(0,1-((s-taper*s1)/(s1-taper*s1))**1.5)
        if s0>0 and s<s0+.08: w=min(w,(s-s0)/.08)
        ca,cb=a[k],b[k]; mx,my=(ca[0]+cb[0])/2,(ca[1]+cb[1])/2
        if s>taper*s1: mx+=bend*((s-taper*s1)/(s1-taper*s1))**2
        L.append((mx+(ca[0]-mx if s<=taper*s1 else (ca[0]-cb[0])/2)*w,my+(ca[1]-cb[1])/2*w)); R.append((mx+(cb[0]-ca[0])/2*w,my+(cb[1]-ca[1])/2*w))
    pts=L+R[::-1]
    if flip: pts=[(128-x,y) for x,y in pts]
    im=Image.new('L',(W*SS,H*SS),0); ImageDraw.Draw(im).polygon([((x+.5)*SS,(y+.5)*SS) for x,y in pts],fill=255)
    return np.asarray(im.resize((W,H),Image.BOX))>=118
def hair(c,flip):
    # lock: t0,t1, end, bend, tone (0 = main), pink from
    if not flip: LK=[(0,.30,1.00,-4,0,.80),(.66,1.0,.90,3,0,.80),(.24,.72,1.0,0,0,.78),(.44,.60,.80,4,1,.97)]
    else:        LK=[(0,.28,.97,-3,-1,.80),(.62,1.0,.94,2,0,.82),(.22,.68,1.0,1,0,.77),(.40,.54,.84,-3,0,.97)]
    ramp=['#3d2416','#5f3a1c','#8d5e26','#c08c3a','#e0b557','#f6da86','#fff6cf']
    allm=np.zeros((H,W),bool)
    for t0,t1,end,bend,tone,pk in LK:
        m=lock(t0,t1,0,end,.74,bend,flip); allm|=m; base=3+(1 if tone>0 else 0)-(1 if tone<0 else 0)
        c.fill(m,ramp[base])
        w=t1-t0
        hi=lock(t0+w*.05,t0+w*.60,.0,end,.74,bend,flip)&m if not flip else lock(t0+w*.35,t0+w*.95,.0,end,.74,bend,flip)&m
        c.fill(hi,ramp[min(base+1,5)])
        lo=m&(~sh(m,-1,0)|~sh(m,-2,0)); c.fill(lo,ramp[base-1])
        for u0,u1,a,b,k in((.10,.62,.15,.29,5),(.18,.44,.18,.25,6),(.15,.50,.55,.63,5)):
            if flip: u0,u1=1-u1,1-u0
            if flip and k==6 and tone<0: continue
            c.fill(lock(t0+w*u0,t0+w*u1,a,b,.45,0,flip)&m,ramp[k])
        # pink ends, the edge between the colours uneven
        g=guide((t0+t1)/2); y0=g[int(pk*end*119)][1]
        zig=((X*5+int(t0*40))%7)-3
        p=m&(Y+zig>=y0); c.fill(p,PK['b']); c.fill(p&hi,PK['c']); c.fill(p&lo,PK['a']); c.fill(m&(Y+zig>=y0-4)&(Y+zig<y0),'#d8946f')
        dk=m&~sh(m,-1,0); c.fill(dk,'#7a4d22'); c.fill(dk&p,PK['a'])
    return allm
def figure():
    c=C()
    back=mask(both([(64,20),(50,22),(39,32),(35,48),(34,66),(35,84),(38,100),(42,112),(52,104),(64,100)]))
    head=mask(both([(64,30),(52,32),(46,42),(44,54),(45,64),(48,71),(54,78),(60,82),(64,82.4)]))
    neck=mask(both(dn([(64,74),(57,75),(57,88),(55,95),(49,99),(49,106),(64,106)])))
    body=mask(both(dn([(64,94),(56,95),(48,98),(40,101),(35,106),(37,114),(41,121),(41,127),(41,135),(44,144),(48,155),(48,163),(44,175),(39,188),(36,205,1),(64,205,1)])))
    armL=mask(dn([(41,100),(34,103),(30,110),(27,122),(22,137),(16,150),(16,157),(22,164),(32,173),(41,180),(47,174),(40,165),(31,156),(33,147),(38,134),(42,122),(43,108)]))
    armR=mask(dn([(87,100),(94,103),(98,109),(100,121),(101,135),(104,149),(104,161),(101,174),(97,190),(94,205,1),(86,205,1),(89,190),(92,174),(94,162),(92,152),(89,140),(87,125),(85,112),(85,104)]))
    c.fill(back,HR['A']); c.fill(back&(np.abs(X-64)<13),HR['line'])
    for m,L in((armL,1),(armR,0)):
        c.fill(m,SK['base'])
        if L: c.fill(m&sh(m,-4,0)&~sh(m,3,2),SK['light']); c.fill(m&~sh(m,-3,-1),SK['shad'])
        else: c.fill(m&~sh(m,4,0)&(Y<150),SK['light']); c.fill(m&~sh(m,-3,0),SK['shad'])
        outline(c,m,SK['line'])
    c.fill(body,SK['base']); c.fill(neck,SK['base'])
    c.fill(mask(dn([(48,100),(57,101),(61,106),(59,113),(51,116),(43,111),(42,104)])),SK['light'],body)
    c.fill(mask(dn([(70,104),(78,102),(84,105),(82,111),(75,113),(69,109)])),SK['light'],body)
    c.fill(mask(dn([(56,82),(72,82),(72,95),(69,98),(65,93),(60,90),(56,88)])),SK['shad'],neck)
    c.fill(mask(dn([(56,82),(72,82),(72,90),(66,90),(60,88),(56,86)])),SK['deep'],neck)
    for l in([(58,99),(52,101),(45,102)],[(70,99),(76,101),(83,102)]): c.fill(line(dn(l),1.0),SK['shad'],body)
    c.fill(line(dn([(62,100),(63,103)]),1.0),SK['shad'],body); c.fill(line(dn([(66,100),(65,103)]),1.0),SK['shad'],body)
    # the neckline: soft, one short shadow, a light plane on either side
    c.fill(mask(dn([(47,118),(54,116),(60,120),(61,126),(54,126),(48,125)])),SK['light'],body)
    c.fill(mask(dn([(63,117),(65,117),(67,124),(66,131),(62,131),(61,124)])),SK['shad'],body)
    c.fill(line(dn([(64,121),(64,131)]),1.0),SK['deep'],body)
    top=mask(dn([(46,99,1),(50,99,1),(51,109),(53,118),(58,125),(64,127),(70,125),(75,118),(77,109),(78,99,1),(82,99,1),(83,108),(86,115),(88,123),(88,135),(84,145),(80,155),(80,163),(84,175),(89,186,1),(39,186,1),(44,175),(48,163),(48,155),(44,145),(40,135),(40,123),(42,115),(45,108)]))&(body|sh(body,1,0))
    c.fill(top,TP['R'])
    c.fill(mask(dn([(42,124),(45,118),(52,120),(58,126),(62,131),(61,137),(55,141),(48,140),(42,135)])),TP['T'],top)
    c.fill(mask(dn([(44,125),(47,122),(53,124),(57,129),(55,133),(48,133),(44,130)])),TP['U'],top)
    c.fill(mask(dn([(67,131),(72,125),(79,121),(84,123),(85,130),(80,136),(73,137),(68,136)])),TP['T'],top)
    c.fill(mask(dn([(41,134),(45,140),(52,143),(59,141),(64,136),(69,141),(76,143),(83,140),(88,133),(85,144),(79,148),(70,147),(64,143),(58,147),(49,148),(43,145)])),TP['Q'],top)
    c.fill(mask(dn([(83,126),(88,121),(88,138),(83,142),(84,134)])),TP['Q'],top)
    c.fill(mask(dn([(78,147),(84,145),(81,158),(82,168),(87,186),(75,186),(77,166)])),TP['Q'],top)
    c.fill(mask(dn([(49,151),(55,152),(54,164),(50,178),(46,180),(49,165)])),TP['T'],top)
    for l in([(56,176),(63,173),(70,174)],[(52,183),(60,180),(66,181)],[(80,150),(74,155),(67,156)]): c.fill(line(dn(l),1.2),TP['Q'],top)
    outline(c,top,TP['line'])
    by=186+D; jm=body&(Y>=by); c.fill(jm,'#446394'); c.fill(jm&(X<54),'#6288b8'); c.fill(jm&(X>77),'#2b3a63'); outline(c,jm,'#1f2849')
    b=jm&(Y<by+6); c.fill(b,'#7d5836'); c.fill(b&(X<54),'#9a7147'); c.fill(jm&((Y==by+5)|(Y==by)),'#46301f')
    for y in range(by,by+6):
        for x in range(60,69):
            if y in(by,by+5) or x in(60,68): c.px(x,y,'#dcb65e' if x<66 else '#a9823c')
    # her hand on her hip: the back of it, a thumb behind, four fingers over the belt
    hand=mask(dn([(39,176),(44,172),(50,175),(56,181),(58,187),(54,192),(47,192),(41,186)]))
    c.fill(hand,SK['base']); c.fill(hand&~sh(hand,3,3),SK['light']); c.fill(hand&~sh(hand,-2,-2),SK['shad']); outline(c,hand,SK['line'],skip=armL)
    for l in([(50,181),(56,184)],[(48,184),(55,188)],[(46,187),(52,191)]): c.fill(line(dn(l),1.0),SK['deep'],hand)
    # ---- head
    c.fill(head,SK['base'])
    c.fill(mask([(50,42),(60,36),(63,44),(60,50),(50,52)]),SK['light'],head)
    c.fill(mask([(47,65),(56,65),(58,71),(54,75),(49,71)]),SK['light'],head)
    c.fill(mask([(80,40),(86,40),(86,70),(76,80),(68,84),(74,77),(79,69),(81,58)]),SK['shad'],head)
    c.fill(mask([(45,28),(64,28),(59,37),(52,44),(48,54),(44,62)]),SK['shad'],head)
    c.fill(mask([(84,28),(64,28),(69,37),(76,44),(80,54),(85,62)]),SK['shad'],head)
    c.fill(edge(head)&(Y>62),SK['line'])
    return c
def face(c,look='neutral'):
    L='#26141c';G='#1b1820'
    ep=dict(L=L,l='#7a4048',W='#fffaf2',w='#d6c6cc',d='#153a37',e='#2f8a72',f='#74d0a0',g='#c4f3cf',H='#ffffff',m='#b8705f',s='#c98a86',t='#dba28f')
    eL=['....tttttt...',
        '..tsssssssst.',
        '..LLLLLLLLLL.',
        'LLLLLLLLLLLLL',
        'LLLwdddddwwLL',
        '.LwdHHdddewl.',
        '..WdHHdddeWw.',
        '..WdeeddeeWw.',
        '..wdeffffeWw.',
        '...wdfggfdw..',
        '....llmmml...']
    eR=['...tttttt....',
        '.tsssssssst..',
        '.LLLLLLLLLL..',
        'LLLLLLLLLLLLL',
        'LLwwdddddwLLL',
        '.lwdHHdddewL.',
        '.wWdHHdddeW..',
        '.wWdeeddeeW..',
        '.wWdeffffew..',
        '..wdfggfdw...',
        '...lmmmll....']
    c.grid(47,49,eL,ep); c.grid(69,49,eR,ep)
    bp=dict(b='#8a5f34',c='#b58a4e')
    bl=['....bbbbbb..','.bbbbbbbbbb.','bbb......cc.']
    c.grid(47,43,bl,bp); c.grid(70,43,bl,bp,flip=True)
    for x,y,k in((63,64,SK['hi']),(63,65,SK['hi']),(63,66,SK['light']),(65,66,SK['shad']),(65,67,SK['shad']),(62,69,SK['shad']),(63,70,SK['deep']),(64,70,SK['shad']),(65,70,SK['deep']),(66,69,SK['shad'])): c.px(x,y,k)
    mp=dict(o='#8a3440',r='#c4575f',p='#e58a86',h='#fbc9bd',s=SK['shad'])
    mo=['o...rr.rr...o','.orrrrrrrrro.','..ooooooooo..','...pphhppp...','....pppp.....','.....sss.....']
    c.grid(58,73,mo,mp)
    for x0 in(48,75):
        for x in range(x0+1,x0+4): c.px(x,65,'#f1b498'); c.px(x,67,'#f1b498')
        for x in range(x0,x0+5): c.px(x,66,'#f0a892')
    for x0 in(45,67):
        for x in range(x0,x0+17):
            if x0<x<x0+16: c.px(x,48,G)
            if x0+1<x<x0+15: c.px(x,62,G)
        for y in range(49,62): c.px(x0,y,G); c.px(x0+16,y,G)
        c.px(x0+1,61,G);c.px(x0+15,61,G)
    for x in range(62,67): c.px(x,53,G)
def fig(look='neutral'):
    c=figure(); face(c,look); a=hair(c,True); b=hair(c,False)
    for pts,k in(([(62,26),(57,34),(53,40),(50,45)],'#c08c3a'),([(66,26),(71,33),(75,39),(79,43)],'#8d5e26'),([(45,22),(38,32),(35,44)],'#fff6cf')):
        c.fill(line(pts,1.0),k)
    # the parting
    for y in range(20,29): c.px(64,y,HR['A'] if y>21 else HR['line'])
    al=c.a[...,3]>0; e=edge(al)&(Y<H-1); 
    c.a[e]=hexc('#2a1a10'); return c
if __name__=='__main__':
    fig().save(sys.argv[1],1) if len(sys.argv)>1 else print(__doc__)
