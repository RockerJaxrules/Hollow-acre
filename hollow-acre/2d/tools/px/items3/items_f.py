"""The ten fish of the pond, each by its own shape and marks (their colours are the ones src/fish2.js gave them). Nose down to the left, as the plain fish lies."""
from items_e import *
A=math.radians(-22);CO,SI=math.cos(A),math.sin(A)
def swim(L,H,ramp,fin,tail='fork',mark=None,hump=0,snout=0,dorsal=(-.18,.3,4.4),eye='#1c1c26',cx=14.6,cy=17):
    """ramp: back, flank, light, belly. L, H: the body. mark(s,on,u): draws the kind's own marks on the body, u(a,b) = a place on it (a along, b across, each -1 to 1)"""
    L*=1.12;H*=1.1;s=I();P=lambda u,v:(cx+u*CO-v*SI,cy+u*SI+v*CO);l=L/2;h=H/2;f2=['#%02x%02x%02x'%tuple(int(int(fin[i:i+2],16)*k) for i in (1,3,5)) for k in (1,.72)]
    t=[(.8,-.12),(1.22,-1.05*4.6/h),(1.12,0),(1.26,1.0*4.6/h),(.8,.14)] if tail=='fork' else [(.8,-.2),(1.14,-3.8/h),(1.26,-1.6/h),(1.27,1.4/h),(1.16,3.8/h),(.8,.2)]
    s.obj(poly([P(a*l,b*h) for a,b in t]),f2[0]);s.put(poly([P(a*l,b*h) for a,b in ([(.8,0)]+t[2:] )]),f2[1])
    a,b,k=dorsal;s.obj(poly([P(a*2*l*.5*2-1,-h*.7),P(a*l*2+1.4,-h-k),P((a+b)*l+1,-h-k*.62),P(b*l*2,-h*.45)]),f2[0]);s.obj(poly([P(-l*.2,h*.7),P(l*.02,h+3.4),P(l*.24,h+2),P(l*.2,h*.6)]),f2[1]);s.obj(poly([P(l*.44,h*.4),P(l*.62,h*.5+2.6),P(l*.76,h*.2)]),f2[1])
    n=.62 if snout else 1;B=poly([P(-l,h*.16),P(-l*.86,-h*.3*n),P(-l*.6,-h*(.66 if not snout else .5)-hump*.4),P(-l*.22,-h-hump*.3),P(l*.2,-h*.86),P(l*.62,-h*.42),P(l*.92,-h*.24),P(l*.92,h*.24),P(l*.6,h*.42),P(l*.2,h*.84),P(-l*.24,h),P(-l*.62,h*(.8 if not snout else .56)),P(-l*.9,h*.46*(.8 if snout else 1))])
    def sh(x,y):v=((x+.5-cx)*(-SI)+(y+.5-cy)*CO)/h;return ramp[0] if v<-.46 else ramp[1] if v<.02 else ramp[2] if v<.46 else ramp[3]
    s.obj(B,sh);inn={q for q in B if all((q[0]+i,q[1]+j) in B for i,j in ((1,0),(-1,0),(0,1),(0,-1)))};on=lambda M,c:s.put({q for q in M if q in inn},c);u=lambda a,b:P(a*l,b*h);px=lambda a,b:tuple(int(math.floor(q)) for q in u(a,b))
    if mark:mark(s,on,u,px)
    g=-.44 if not snout else -.34;on(thick([u(g+.04,-.66),u(g+.1,0),u(g+.02,.62)],.7),ramp[0]);e=px(-.7 if not snout else -.52,-.16)
    if eye:s.put({(e[0]+i,e[1]+j) for i in (0,1) for j in (0,1)},'#fdf8ea');s.dots(eye,e,(e[0],e[1]+1))
    on(thick([u(-1,.26),u(-.8,.3)],.6),ramp[0]);return s
def sp(c,L):return lambda s,on,u,px:[on({px(a,b)},c[i%len(c)]) for i,(a,b) in enumerate(L)]
@item
def fish_perch():
    return swim(21,12,['#3a4a14','#7a8a24','#b8b23a','#f0e6a0'],'#e0662a',mark=lambda s,on,u,px:[on(thick([u(a,-1),u(a+.05,.36)],1.5),'#3a4a14') for a in (-.2,.08,.36,.62)],hump=1.4,dorsal=(-.2,.16,4.6))
@item
def fish_sunfish():
    def m(s,on,u,px):
        sp(['#9adcd8'],[(-.24,-.3),(0,-.5),(.12,-.1),(.3,-.3),(-.1,.14),(.42,0),(.2,.3)])(s,on,u,px);on(ell(*u(-.34,-.1),1.5,1.5),'#21504e');on({px(-.3,.06)},'#e0662a')
    return swim(18,17,['#21504e','#3f8272','#74b496','#f09a3a'],'#2f6464','round',m,hump=1)
@item
def fish_carp():
    def m(s,on,u,px):
        for i in range(-2,7):
            for j in range(-3,3):on({px(i*.15+(j%2)*.075,j*.27)},'#40301a' if j<0 else '#a88846')
        s.obj({px(-1.02,.5),px(-1.06,.72)},'#dcc48c','#40301a')
    return swim(23,15,['#40301a','#8a6a34','#b8944c','#e4cc94'],'#7a5228',mark=m,hump=1.2,dorsal=(-.2,.34,3.6),cx=13.6)
@item
def fish_chub():
    return swim(21,11,['#4c5c6c','#8494a4','#bcc8d0','#f2f6f6'],'#9aa4ae',mark=sp(['#a8b8c4'],[(0,-.2),(.2,-.26),(.4,-.14),(.1,-.5),(.3,-.5),(-.14,-.44),(.56,-.1)]))
@item
def fish_trout():
    return swim(23,12,['#34442a','#66763a','#b0a868','#f0d6ae'],'#d0663a','round',sp(['#e04a2a','#f4e070','#2a3420'],[(-.22,-.3),(-.06,-.56),(.06,-.1),(.2,-.46),(.32,-.02),(.44,-.36),(.58,-.1),(-.12,.12),(.18,.2),(.66,-.2)]),cx=13.8)
@item
def fish_bass():
    def m(s,on,u,px):on(thick([u(-.3,-.02),u(.9,0)],1.3),'#23401a');on({px(-.1,-.24),px(.2,.2),px(.44,-.2),px(.1,-.3)},'#23401a');on(thick([u(-.98,.34),u(-.66,.42)],.8),'#23401a')
    return swim(23,14,['#23401a','#44702a','#86ac46','#e8e6b0'],'#3e6428','round',m,dorsal=(-.14,.32,4.6),cx=13.8)
@item
def fish_catfish():
    def m(s,on,u,px):sp(['#24323e'],[(-.2,-.4),(0,-.2),(.2,-.5),(.34,-.16),(.5,-.3),(.1,0)])(s,on,u,px)
    s=swim(23,12,['#2c3c4a','#4c6674','#8298a2','#dee2de'],'#3a4a56','round',m,dorsal=(-.12,.06,4.2),cx=15)
    for P in ([(4.6,22.4),(2.6,23.4),(1.6,25.6)],[(7,24.4),(6,26.6),(6.4,28.6)],[(9.4,25.4),(9.6,27.4),(11,28.6)]):s.put({q for q in thick(P,.5) if q not in s.p or s.p[q]==OL},'#b4c4cc')
    return s
@item
def fish_eel():
    s=I();P=[(4,20),(8,23.4),(13,22),(16,17),(15.4,11.6),(19,7),(24,7.4),(28,11)];Q=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for k in range(8):
            t=k/8;Q.append(tuple(.5*(2*p1[j]+(p2[j]-p0[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t+(3*p1[j]-p0[j]-3*p2[j]+p3[j])*t**3) for j in (0,1)))
    n=len(Q);W=[3.6+2*min(1,i/5) if i<n*.6 else 5.6*(1-(i-n*.6)/(n*.44)) for i in range(n)]
    s.obj(thick([(x+.4,y-1.8) for x,y in Q[14:]],[w*.7 for w in W[14:]]),'#c8c6b8','#4c4c48');s.obj(thick(Q,W),'#b4b4a8','#3c3c38');s.on(thick([(x-.5,y-.8) for x,y in Q],[max(.4,w*.42) for w in W]),'#8a8a80');s.on(thick([(x+.7,y+1) for x,y in Q],[max(.4,w*.36) for w in W]),'#f8f6ee')
    s.dots('#1c1c26',(5,18),(5,19));s.dots('#fdf8ea',(6,18),(6,19));s.on(thick([(2.6,21.4),(5.4,22)],.6),'#5c5c54');return s
@item
def fish_pike():
    def m(s,on,u,px):
        for i in range(8):on({px(-.24+i*.14,-.36+(i%2)*.42),px(-.2+i*.14,-.36+(i%2)*.42)},'#e8ece0')
    return swim(26,9.6,['#34443a','#66786a','#a6b4a0','#e8ece0'],'#76887a',mark=m,snout=1,dorsal=(.26,.36,3.4),cx=13.6,eye=None)
@item
def fish_hollow():
    def m(s,on,u,px):
        for L in ([(-.3,-.8),(-.1,-.3),(-.2,.1),(0,.5)],[(.1,-.7),(.22,-.2),(.12,.2)],[(.4,-.4),(.5,0),(.44,.3)]):on(thick([u(*q) for q in L],.7),'#141418')
        on({px(-.12,-.2),px(.2,-.1),px(.48,0)},'#f08038')
    return swim(22,14,['#2c2c32','#5c5c62','#8e8e92','#c4c4c4'],'#4a4a50',mark=m,eye='#d02a2a',hump=1)
