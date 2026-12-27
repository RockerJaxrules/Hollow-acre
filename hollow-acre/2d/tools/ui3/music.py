# The title's music and the quiet piece under the menus, written and played by this file alone (no samples, nobody else's tune).
# The tune is the valley's own (cut3.js, CUT3_MUS.valley), slowed to a waltz and turned to E minor. python3 -I music.py title|menu <out.wav>
import sys,numpy as np
SR=44100;R=np.random.default_rng(7);f=lambda n:440*2**((n-69)/12)
which,out=sys.argv[1],sys.argv[2]   # then half a second of the end before it and of the beginning after it (the game loops between the two), mp3, base64 in spr/v3/audio/<name>.json
BPM=78 if which=='title' else 66;B=60/BPM;BAR=3*B
CH={'Em':[40,47,52,55,59],'C':[36,43,52,55,60],'G':[43,50,55,59,62],'D':[38,45,50,54,57],'Am':[45,52,57,60,64],'B':[35,42,51,54,59],'Am6':[45,52,57,60,66],'Cmaj':[36,43,52,59,64],'F':[41,48,53,57,60]}
A=['Em','C','G','D','Em','C','Am','B'];P=A+['Em','C','G','D','Am','C','B','Em']+['C','G','Am','Em','C','G','F','B']+['Em','C','G','D','Am6','F','B','Em']
if which=='menu':P=['Em','Cmaj','G','D','Am','Cmaj','B','Em']*2
T=len(P)*BAR;N=int(T*SR);L=np.zeros(N+SR*7);Rr=np.zeros_like(L);VL=np.zeros_like(L);VR=np.zeros_like(L)
def put(x,t,v,pan=0,wet=.35):
    i=int(t*SR);x=x[:max(0,len(L)-i)]*v;a,b=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4);L[i:i+len(x)]+=x*a;Rr[i:i+len(x)]+=x*b;VL[i:i+len(x)]+=x*a*wet;VR[i:i+len(x)]+=x*b*wet
C={}
def lp(x,fc):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(q/fc)**4)**.5,len(x))
def guitar(n,d=2.6,br=.5):
    k=('g',n,br)
    if k in C:return C[k]
    # a plucked string: its partials, each a little sharp, the high ones gone first, picked at a seventh of its length; and the box's knock
    t=np.arange(int(d*SR))/SR;F=f(n);x=np.zeros_like(t)
    for h in range(1,26):
        q=F*h*np.sqrt(1+.00012*h*h)
        if q>9000:break
        x+=np.sin(np.pi*h/7)/h*np.exp(-t*(1.1+.16*h*h**.5+F*.002)*(.75+.5*(1-br)))*np.sin(2*np.pi*q*t+R.uniform(0,.4))*(1/(1+(q/(1400+3600*br))**2))**.5
    kn=lp(R.normal(size=int(.05*SR)),900)*np.exp(-np.arange(int(.05*SR))/SR*90);x[:len(kn)]+=kn*.35
    x*=np.minimum(1,t/.002)*np.minimum(1,(d-t)/.15);C[k]=x/np.abs(x).max();return C[k]
def piano(n,d=3.4):
    k=('p',n)
    if k in C:return C[k]
    # felt between hammer and string: soft edge, few partials, two strings that beat slowly
    t=np.arange(int(d*SR))/SR;F=f(n);x=np.zeros_like(t)
    for h in range(1,11):
        q=F*h*np.sqrt(1+.0003*h*h);a=np.exp(-h*.62-(q/2600)**2)
        for det in(-.35,.35):x+=a*np.exp(-t*(.55+.35*h+F*.0011))*np.sin(2*np.pi*(q+det)*t+h)
    h_=lp(R.normal(size=int(.09*SR)),420)*np.exp(-np.arange(int(.09*SR))/SR*45);x[:len(h_)]+=h_*.12
    x*=np.minimum(1,t/.009)*np.minimum(1,(d-t)/.3);C[k]=x/np.abs(x).max();return C[k]
def strings(n,d,bright=1.):
    t=np.arange(int((d+1.2)*SR))/SR;x=np.zeros_like(t)
    for j in range(5):
        F=f(n)*2**(R.uniform(-7,7)/1200);ph=2*np.pi*F*t+.0035*F/5.2*np.sin(2*np.pi*(4.6+.25*j)*t+j)*np.minimum(1,t/1.2)+R.uniform(0,6)
        for h in range(1,13):
            q=F*h
            if q>5200:break
            x+=np.sin(ph*h)/h*(1/(1+(q/(1150*bright))**2))
    e=np.minimum(1,t/.7)**1.5*np.minimum(1,np.maximum(0,(d+1.2-t)/1.2))**1.5;return x*e/4
def fiddle(n,d,v0=1):
    t=np.arange(int((d+.25)*SR))/SR;F=f(n);vib=np.minimum(1,np.maximum(0,(t-.18)/.4));ph=2*np.pi*F*t+F*.0065/5.4*np.sin(2*np.pi*5.4*t)*vib*2*np.pi/2;x=np.zeros_like(t)
    for h in range(1,16):
        q=F*h
        if q>7500:break
        form=1+1.3*np.exp(-((q-520)/190)**2)+1.1*np.exp(-((q-1250)/420)**2)+.6*np.exp(-((q-2700)/700)**2);x+=np.sin(ph*h+h*h*.3)/h**1.15*form*(1/(1+(q/3000)**2))
    x+=lp(R.normal(size=len(t)),3000)*.03;e=np.minimum(1,t/.11)*np.minimum(1,np.maximum(0,(d+.25-t)/.22));return x*e/3.2
def box(n,d=2.4):
    t=np.arange(int(d*SR))/SR;F=f(n);x=sum(a*np.exp(-t*k)*np.sin(2*np.pi*F*m*t) for m,a,k in((1,1,2.2),(2.76,.32,5),(5.4,.12,11)));return x*np.minimum(1,t/.0015)/1.4
hum=lambda s:R.normal(0,s)
# ---- what is played: (bar, beat, note, length in beats)
M1=[(0,0,71,1.5),(0,1.5,72,.5),(0,2,74,1),(1,0,76,2),(1,2,74,1),(2,0,71,2),(2,2,67,1),(3,0,69,3),(4,0,71,1.5),(4,1.5,72,.5),(4,2,74,1),(5,0,76,1),(5,1,79,2),(6,0,76,1.5),(6,1.5,74,.5),(6,2,72,1),(7,0,71,2),(7,2,75,1)]
M2=[(8,0,76,2),(8,2,79,1),(9,0,79,1),(9,1,76,1),(9,2,72,1),(10,0,74,2),(10,2,71,1),(11,0,69,2),(11,2,66,1),(12,0,72,1.5),(12,1.5,71,.5),(12,2,69,1),(13,0,67,2),(13,2,64,1),(14,0,66,1.5),(14,1.5,67,.5),(14,2,63,1),(15,0,64,3)]
M3=[(16,0,79,3),(17,0,78,1),(17,1,74,2),(18,0,76,2),(18,2,72,1),(19,0,71,3),(20,0,79,2),(20,2,83,1),(21,0,81,1),(21,1,79,1),(21,2,74,1),(22,0,77,2),(22,2,72,1),(23,0,75,3)]
M4=[(24+b,q,n,l) for b,q,n,l in M1[:8]]+[(28,0,72,1.5),(28,1.5,71,.5),(28,2,66,1),(29,0,69,2),(29,2,65,1),(30,0,66,2),(30,2,63,1),(31,0,64,3)]
if which=='title':
    for b,c in enumerate(P):
        n=CH[c];t=b*BAR;sect=b//8;pk=[n[0],n[2],n[3],n[4],n[3],n[2]] if b%2==0 else [n[0],n[3],n[4],n[2]+12,n[4],n[3]]
        for i,k in enumerate(pk):
            put(guitar(k,br=.42),max(0,t+i*B/2+hum(.006)),(.30 if i==0 else .17)*(1+hum(.08)),-.28,.3)
        if b%2==0 or sect>=2:put(guitar(n[1],br=.3),max(0,t+hum(.005)),.13,-.2,.25)
        if sect>=1:
            for k in n[2:]:put(strings(k,BAR),t,.05 if sect<2 else .062,(k%5-2)*.22,.6)
            put(strings(n[0]+12 if n[0]<40 else n[0],BAR,.7),t,.055,.1,.5)
        if sect in(0,3):put(piano(n[0]),t,.17,.12,.4)
    for b,q,n,l in M1+M4:put(piano(n),max(0,b*BAR+q*B+hum(.009)),.36*(1+hum(.06)),.22,.5)
    for b,q,n,l in M2+M3:put(fiddle(n,l*B),b*BAR+q*B+abs(hum(.01)),.155,.18,.7)
    for b,q,n,l in M3:put(piano(n-12),max(0,b*BAR+q*B+hum(.01)),.15,-.05,.5)
    for b,q,n,l in M4:put(box(n+12),b*BAR+q*B+.012,.045,-.45,1.1)      # the music box, a breath behind the piano
    for t0,n in((23,81),(28,78),(30,82)):put(strings(n,BAR,.8)*.5,t0*BAR,.03,.6,1.4)   # and one note that doesn't belong
else:
    for b,c in enumerate(P):
        n=CH[c];t=b*BAR
        for i,k in enumerate([n[0]+(12 if n[0]<38 else 0),n[3],n[4]]):put(piano(k),max(0,t+i*B+hum(.01)),(.2,.12,.11)[i],(-.2,.1,.25)[i],.55)
        for k in n[2:4]:put(strings(k,BAR,.7),t,.032,(k%5-2)*.25,.8)
    for b,q,n,l in [(0,0,71,3),(1,2,72,1),(2,0,74,2),(3,0,69,3),(4,1,72,2),(5,0,71,2),(6,0,66,3),(7,0,67,3),(8,0,71,2),(8,2,74,1),(9,0,76,3),(10,0,74,2),(11,0,69,3),(12,0,72,2),(12,2,71,1),(13,0,67,3),(14,0,66,2),(14,2,63,1),(15,0,64,3)]:put(piano(n),max(0,b*BAR+q*B+hum(.012)),.24*(1+hum(.07)),.15,.7)
# ---- the room
n=int(3.2*SR);t=np.arange(n)/SR
def room(x,s):
    g=np.random.default_rng(s);h=g.normal(size=n)*np.exp(-t*2.1);h=lp(h,4200);h[:int(.018*SR)]=0;h/=np.sqrt((h**2).sum());K=len(x)+n;return np.fft.irfft(np.fft.rfft(x,K)*np.fft.rfft(h,K),K)[:len(x)]
L+=room(VL,1)*.55;Rr+=room(VR,2)*.55
# what rings on past the end goes on under the beginning: the loop has no seam
def wrap(x):y=x[:N].copy();e=x[N:];y[:len(e)]+=e;return y
Y=np.stack([wrap(L),wrap(Rr)],1)
w=np.random.default_rng(5).normal(size=(N,2));q=np.fft.rfftfreq(N,1/SR)
for c in(0,1):
    W=np.fft.rfft(w[:,c])*(q/300)/(1+(q/330)**4);wd=np.fft.irfft(W,N);wd/=wd.std();tt=np.arange(N)/N*2*np.pi;Y[:,c]+=wd*.0035*(1+.6*np.sin(3*tt+c*.8)+.3*np.sin(7*tt+c))   # the wind outside, hardly there
Y-=Y.mean(0);rms=np.sqrt((Y**2).mean());Y*=(.105 if which=='title' else .075)/rms;Y=np.tanh(Y*1.1)/1.1;pk=np.abs(Y).max();Y*=min(1,.89/pk)
import wave
with wave.open(out,'wb') as o:o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((Y*32767).astype('<i2').tobytes())
seam=np.abs(Y[0]-Y[-1]).max();print(which,'%.1f s'%T,'peak %.2f rms %.3f'%(np.abs(Y).max(),np.sqrt((Y**2).mean())),'seam %.4f'%seam)
