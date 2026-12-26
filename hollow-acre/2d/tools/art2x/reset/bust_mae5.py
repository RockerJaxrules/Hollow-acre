#!/usr/bin/env python3
"""CAITLYN's bust (id mae, 25), the third construction, on the kit (bust_kit.py): a head and body even on their axis, both eyes on one
level and of one size, long blonde hair with pink ends, glasses, a black scoop-neck top, jeans, a hand on her hip.

  python3 bust_mae5.py <out.png>             the neutral face
  python3 bust_mae5.py install <folder>      the four sheets of six faces
  python3 bust_mae5.py judge <folder>        the critics' folder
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
        lo=m&(~sh(m,-1,0)|~sh(m,-2,0) if w>.4 else ~sh(m,-1,0)); c.fill(lo,ramp[base-1])
        for u0,u1,a,b,k in((.10,.62,.15,.29,5),(.18,.44,.18,.25,6)):
            if flip: u0,u1=1-u1,1-u0
            if flip and k==6 and tone<0: continue
            c.fill(lock(t0+w*u0,t0+w*u1,a,b,.45,0,flip)&m,ramp[k])
        # pink ends, the edge between the colours uneven
        g=guide((t0+t1)/2); y0=g[int(pk*end*119)][1]
        zig=((X*5+int(t0*40))%7)-3
        p=m&(Y+zig>=y0); c.fill(p,PK['b']); c.fill(p&hi,PK['c']); c.fill(p&lo,PK['a']); c.fill(m&(Y+zig>=y0-4)&(Y+zig<y0),'#d8946f')
        dk=m&~sh(m,-1,0); c.fill(dk,'#7a4d22' if w>.29 else ramp[base-1]); c.fill(dk&p,PK['a'])
    return allm
def figure(wear='top'):
    c=C(); TP=dict(globals()['TP']) if wear=='top' else dict(line='#0b0a0f',Q='#131219',R='#1d1b24',T='#292732',U='#33313d')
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
        else: c.fill(m&~sh(m,4,0)&(Y<150),SK['light']); c.fill(m&~sh(m,-5,0),SK['shad']); c.fill(m&~sh(m,-2,0)&(Y>104),SK['deep'])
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
    by=186+D; jm=body&(Y>=by); J=('#446394','#6288b8','#2b3a63','#1f2849') if wear=='top' else ('#25242e','#33323e','#1a1922','#0f0e14')
    c.fill(jm,J[0]); c.fill(jm&(X<54),J[1]); c.fill(jm&(X>77),J[2]); outline(c,jm,J[3])
    b=jm&(Y<by+6); c.fill(b,'#7d5836' if wear=='top' else '#3a2c26'); c.fill(b&(X<54),'#9a7147' if wear=='top' else '#4c3a30'); c.fill(jm&((Y==by+5)|(Y==by)),'#46301f')
    for y in range(by,by+6):
        for x in range(60,69):
            if y in(by,by+5) or x in(60,68): c.px(x,y,'#dcb65e' if x<66 else '#a9823c')
    # her hand on her hip: the back of it, a thumb behind, four fingers over the belt
    back_=mask([(38,170.5),(43.5,166.4),(49.5,167.6),(53,172),(52.4,178),(48,181.6),(42.6,179),(39,174.6)]); hand=back_.copy()
    c.fill(back_,SK['base']); c.fill(back_&~sh(back_,3,3),SK['light']); c.fill(back_&~sh(back_,-1,-2),SK['shad'])
    # four fingers of their own lengths over the belt, the thumb behind her hip
    for a,b,r in(((46.6,179.6),(52.6,186.2),1.7),((49.4,177.2),(57.2,184.8),1.9),((51.2,173.8),(60.4,181.2),2.0),((51.4,170.4),(60.0,176.6),1.9)):
        f=limb(a,b,r+.2,r-.3); rim=(sh(f,0,1)|sh(f,1,0))&~f&~armL; c.fill(rim,SK['line']); c.fill(f,SK['base']); c.fill(f&~sh(f,1,1),SK['light']); c.fill(f&~sh(f,-1,-1),SK['shad']); hand|=f
        c.px(int(round(b[0])),int(round(b[1]-.6)),SK['hi'])
    c.fill(edge(hand)&~armL&~sh(hand,1,1),SK['line'])
    if wear=='mourning':
        # at a funeral: a black cardigan over it, its sleeves to the wrist
        kn=dict(line='#0b0a0f',Q='#17161e',R='#24222c',T='#33313d',U='#454352')
        slL=armL&~((X+Y*.55>132)&(Y>158)); slR=armR&(Y<by+3)
        for m,far in((slR,1),(slL,0)):
            c.fill(m,kn['R']); c.fill(m&~sh(m,3,1),kn['Q' if far else 'T']); c.fill(m&~sh(m,-4,-1),kn['Q'])
            outline(c,m,kn['line'])
        for q in([(12,151),(22,148),(32,148),(24,152),(14,156)],[(33,110),(38,114),(41,122),(38,122),(34,116)]): c.fill(mask(q),kn['T'],slL&~edge(slL))
        for q in([(13,157),(24,153),(33,151),(28,156),(18,161)],): c.fill(mask(q),kn['Q'],slL&~edge(slL))
        for q in([(104,146),(98,144),(94,147),(98,148)],): c.fill(mask(q),kn['R'],slR&~edge(slR))
        # buttoned to the collarbones: a round knitted edge, one row of buttons, soft planes, a few folds at the waist
        m=mask(both([(64,103),(58,101.6),(53,98),(49,92.6,1),(42,95.6),(38,103),(40,118),(40,130),(43,142),(47,152),(47,162),(43,172),(39,183,1),(64,183,1)]))&(body|sh(body,1,0))&~hand
        c.fill(m,kn['R'])
        c.fill(mask([(43,98),(51,101),(59,106),(60,118),(57,127),(49,130),(43,126),(40,112)]),kn['T'],m)
        c.fill(mask([(70,106),(77,103),(82,108),(82,120),(78,127),(71,127),(68,117)]),kn['T'],m)
        c.fill(mask([(41,129),(48,134),(58,134),(64,132),(70,134),(80,134),(88,127),(85,138),(76,141),(64,139),(52,141),(43,138)]),kn['Q'],m)
        c.fill(mask([(84,98),(92,98),(90,128),(84,146),(82,160),(90,184),(76,184),(77,162),(80,142),(84,124)]),kn['Q'],m)
        c.fill(mask([(48,146),(54,147),(53,158),(49,172),(45,176),(48,160)]),kn['T'],m)
        for q in([(47,168),(58,163),(63,163),(56,167),(47,172)],[(82,166),(72,164),(66,166),(73,168),(82,171)]): c.fill(mask(q),kn['Q'],m)
        c.fill(m&~sh(m,0,2)&(Y<106)&(X>48)&(X<80),kn['U'])
        c.fill(m&(X==66)&(Y>103),kn['line']); c.fill(m&(X==62)&(Y>104),kn['T'])
        for y in range(107,181,11):
            for x,cl in((63,'#6a6880'),(64,'#565469')): c.px(x,y,cl); c.px(x,y+1,'#3c3a4a')
            c.px(63,y+2,kn['line']); c.px(64,y+2,kn['line'])
        outline(c,m,kn['line'])
    # ---- head
    c.fill(head,SK['base'])
    c.fill(mask([(50,42),(60,36),(63,44),(60,50),(50,52)]),SK['light'],head)
    c.fill(mask([(47,65),(56,65),(58,71),(54,75),(49,71)]),SK['light'],head)
    c.fill(mask([(79,40),(86,40),(86,70),(76,80),(67,84),(72,78),(77,70),(79.6,58)]),SK['shad'],head)
    c.fill(mask([(45,28),(64,28),(59,37),(52,44),(48,54),(44,62)]),SK['shad'],head)
    c.fill(mask([(84,28),(64,28),(69,37),(76,44),(80,54),(85,62)]),SK['shad'],head)
    c.fill(edge(head)&(Y>62),SK['line'])
    return c
# ---------------------------------------------------------------- the six faces: both eyes on one level, the head even on its axis in all of them
EYES=dict(
neutral=(['....tttttt...','..tsssssssst.','..LLLLLLLLLL.','LLLLLLLLLLLLL','LLLwdddddwwLL','.LwdHHdddewl.','..WdHHdddeWw.','..WdeeddeeWw.','..wdeffffeWw.','...wdfggfdw..','....llmmml...'],
         ['...tttttt....','.tsssssssst..','.LLLLLLLLLL..','LLLLLLLLLLLLL','LLwwdddddwLLL','.lwdHHdddewL.','.wWdHHdddeW..','.wWdeeddeeW..','.wWdeffffew..','..wdfggfdw...','...lmmmll....']),
# warm: a row lower, the lower lid pushed up
warm=(['.............','....tttttt...','..tsssssssst.','..LLLLLLLLLL.','LLLLLLLLLLLLL','.LwdHHdddewl.','..WdHHdddeWw.','..WdeffffeWw.','...wdfggfdw..','....llmmml...','....ssssss...'],
      ['.............','...tttttt....','.tsssssssst..','.LLLLLLLLLL..','LLLLLLLLLLLLL','.lwdHHdddewL.','.wWdHHdddeW..','.wWdeffffeW..','..wdfggfdw...','...lmmmll....','...ssssss....']),
# laughing: shut, two arcs
laughing=(['.............','.............','....tttttt...','....LLLLLL...','..LLLLLLLLL..','.LLL.....LLL.','LLL.......LL.','LL...........','....ssssss...','.............','.............'],
          ['.............','.............','...tttttt....','...LLLLLL....','..LLLLLLLLL..','.LLL.....LLL.','.LL.......LLL','...........LL','...ssssss....','.............','.............']),
worried=(['....tttttt...','..tsssssssst.','..LLLLLLLLLL.','LLLLLLLLLLLLL','LLLwdddddwwLL','.LwdHHdddewl.','..WdHHdddeWw.','..WdeeddeeWw.','..wdeffffeWw.','...wdfggfdw..','...lllmmmll..'],
         ['...tttttt....','.tsssssssst..','.LLLLLLLLLL..','LLLLLLLLLLLLL','LLwwdddddwLLL','.lwdHHdddewL.','.wWdHHdddeW..','.wWdeeddeeW..','.wWdeffffew..','..wdfggfdw...','..llmmmlll...']),
# afraid: a row higher, the whole iris free and smaller
afraid=(['...ssssssss..','..LLLLLLLLLL.','LLLWWWWWWWLLL','.LWWWdddWWWl.','..WWdddddWWw.','..WWdHddeWWw.','..WWdHddeWWw.','..WWdeffeWWw.','..wWWfgfWWw..','...wWWWWWw...','....llmmml...'],
        ['..ssssssss...','.LLLLLLLLLL..','LLLWWWWWWWLLL','.lWWWdddWWWL.','.wWWdddddWW..','.wWWdHddeWW..','.wWWdHddeWW..','.wWWdeffeWW..','..wWWfgfWWw..','...wWWWWWw...','...lmmmll....']),
# cold: the lids half down
cold=(['.............','....tttttt...','..tsssssssst.','..SSSSSSSSSS.','.SSSSSSSSSSSS','LLLLLLLLLLLLL','.LLdddddddLl.','..WdHdddeeWw.','..wdeffffeWw.','...wdfggfdw..','....llmmml...'],
      ['.............','...tttttt....','.tsssssssst..','.SSSSSSSSSS..','SSSSSSSSSSSS.','LLLLLLLLLLLLL','.lLdddddddLL.','.wWdHdddeeW..','.wWdeffffew..','..wdfggfdw...','...lmmmll....']))
# the near brow and the row it starts on; the other is the same, mirrored
BROWS=dict(neutral=(43,['....bbbbbb..','.bbbbbbbbbb.','bbb......cc.']), warm=(42,['....bbbbbb..','.bbbbbbbbbb.','bbb......cc.']), laughing=(41,['...bbbbbbb..','.bbbbbbbbbb.','bbb.......c.']),
 worried=(41,['.........bbb','.....bbbbbbb','..bbbbbbb...','bbbb........']), afraid=(40,['......bbbb..','..bbbbbbbbb.','bbbbb....bb.']), cold=(45,['bbbbbbbbbbb.','.bbbbbbbbbbb']))
MOUTH=dict(neutral=(58,73,['o...rr.rr...o','.orrrrrrrrro.','..ooooooooo..','...pphhppp...','....pppp.....','.....sss.....']),
 warm=(57,72,['o.............o','oo..rrr.rrr..oo','.oorrrrrrrrroo.','...ooooooooo...','....pphhppp....','.....pppp......','......sss......']),
 laughing=(57,72,['o.............o','ooooooooooooooo','.oZZZZZZZZZZZo.','..oZZZZZZZZZo..','..oMMMMMMMMMo..','...oMMqqqMMo...','....ooooooo....','.....ppppp.....']),
 worried=(59,74,['...rr.rr...','..ooooooo..','.o.......o.','...pphpp...','....sss....']),
 afraid=(59,73,['...rr.rr...','..rooooor..','..oMMMMMo..','..oMMMMMo..','...ooooo...','...pphpp...','....sss....']),
 cold=(58,74,['...rrr.rrr...','.ooooooooooo.','...ppphppp...','.....sss.....']))
def face(c,look='neutral',EYES=EYES,BROWS=BROWS,MOUTH=MOUTH,cheek=66,brow_x=47):
    L='#26141c';G='#1b1820'
    ep=dict(L=L,l='#7a4048',W='#fffaf2',w='#d6c6cc',d='#153a37',e='#2f8a72',f='#74d0a0',g='#c4f3cf',H='#ffffff',m='#b8705f',s='#c98a86',t='#dba28f',S='#e2a98e')
    eL,eR=EYES[look]; c.grid(47,49,eL,ep); c.grid(69,49,eR,ep)
    bp=dict(b='#8a5f34',c='#b58a4e'); by,bl=BROWS[look]
    c.grid(brow_x,by,bl,bp); c.grid(117-brow_x,by,bl,bp,flip=True)
    for x,y,k in((63,64,SK['hi']),(63,65,SK['hi']),(63,66,SK['light']),(65,66,SK['shad']),(65,67,SK['shad']),(62,69,SK['shad']),(63,70,SK['deep']),(64,70,SK['shad']),(65,70,SK['deep']),(66,69,SK['shad'])): c.px(x,y,k)
    mp=dict(o='#8a3440',r='#c4575f',p='#e58a86',h='#fbc9bd',s=SK['shad'],Z='#fffaf2',M='#4e1722',q='#c4575f')
    x,y,mo=MOUTH[look]; c.grid(x,y,mo,mp)
    for x0 in(48,75):
        for x in range(x0+1,x0+4): c.px(x,cheek-1,'#f1b498'); c.px(x,cheek+1,'#f1b498')
        for x in range(x0,x0+5): c.px(x,cheek,'#f0a892')
    for x0 in(45,67):
        for x in range(x0,x0+17):
            if x0<x<x0+16: c.px(x,48,G)
            if x0+1<x<x0+15: c.px(x,62,G)
        for y in range(49,62): c.px(x0,y,G); c.px(x0+16,y,G)
        c.px(x0+1,61,G);c.px(x0+15,61,G)
    for x in range(62,67): c.px(x,53,G)
MOODS=('neutral','warm','laughing','worried','afraid','cold')
def fig(look='neutral',wear='top'):
    c=figure(wear); face(c,look); a=hair(c,True); b=hair(c,False)
    for pts,k in(([(62,26),(57,34),(53,40),(50,45)],'#c08c3a'),([(66,26),(71,33),(75,39),(79,43)],'#8d5e26'),([(45,22),(38,32),(35,44)],'#fff6cf')):
        c.fill(line(pts,1.0),k)
    # the parting
    for y in range(20,29): c.px(64,y,HR['A'] if y>21 else HR['line'])
    al=c.a[...,3]>0; e=edge(al)&(Y<H-1); 
    c.a[e]=hexc('#2a1a10'); return c
def faces(wear='top'):
    """the six faces side by side, as the game takes them: six cells of 128 x 200, the ground clear"""
    return np.concatenate([fig(m,wear).a for m in MOODS],axis=1)
def night(a): return moon(a,.75,[(TP['U'],(10,11,18)),(TP['T'],(8,9,15)),('#454352',(12,13,20)),('#33313d',(8,9,14))])
def install(folder):
    """the four sheets: her top and her mourning, by day and by night"""
    for wear,n in(('top','mae'),('mourning','mae_mourning')):
        a=faces(wear); Image.fromarray(a).save(os.path.join(folder,n+'.png'),optimize=True); Image.fromarray(night(a)).save(os.path.join(folder,n+'_night.png'),optimize=True)
if __name__=='__main__':
    if len(sys.argv)>2 and sys.argv[1]=='install': install(sys.argv[2])
    elif len(sys.argv)>2 and sys.argv[1]=='judge':
        import bust_f as BF; a=fig().a; judge(sys.argv[2],a,night(a),faces(),'mae',BF.NAME['mae'],BF.CHAT_LINE['neutral'])
    elif len(sys.argv)>1: fig().save(sys.argv[1],1)
    else: print(__doc__)
