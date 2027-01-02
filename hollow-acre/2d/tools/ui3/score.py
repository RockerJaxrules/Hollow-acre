# The game's own soundtrack, written and played by this file alone (no samples, nobody else's tune): python3 -I score.py <piece> <out.wav>
# The instruments are those of the title's music (music.py beside it); the tune is the valley's own, so that every piece is a relative of the title.
# A piece ends and rings out (src/music3.js leaves the valley quiet for a while after it); the chase goes round, with half a second of its end before it and of its
# beginning after it. Then: ffmpeg -i out.wav -ar 32000 -b:a 80k out.mp3, base64 as {"mp3":"…"} in spr/v3/audio/<piece>.json
import sys,os,numpy as np,wave
SR=44100;f=lambda n:440*2**((n-69)/12);R=np.random.default_rng(11)
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'music.py'),encoding='utf-8').read();_a=_s.index('C={}\n');_b=_s.index('# ---- what is played');exec(_s[_a:_b])
class Song:
    def __init__(s,bpm,beats,bars):
        s.B=60/bpm;s.BAR=beats*s.B;s.T=bars*s.BAR;s.N=int(s.T*SR);z=lambda:np.zeros(s.N+SR*8);s.L,s.R,s.VL,s.VR=z(),z(),z(),z()
    def put(s,x,t,v,pan=0,wet=.35):
        i=max(0,int(t*SR));x=x[:max(0,len(s.L)-i)]*v;a,b=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4);j=i+len(x);s.L[i:j]+=x*a;s.R[i:j]+=x*b;s.VL[i:j]+=x*a*wet;s.VR[i:j]+=x*b*wet
    def at(s,b,q):return b*s.BAR+q*s.B
    def write(s,out,rms,wind,size=3.2,damp=2.1):
        n=int(size*SR);t=np.arange(n)/SR
        def room(x,k):
            g=np.random.default_rng(k);h=lp(g.normal(size=n)*np.exp(-t*damp),4200);h[:int(.018*SR)]=0;h/=np.sqrt((h**2).sum());K=len(x)+n;return np.fft.irfft(np.fft.rfft(x,K)*np.fft.rfft(h,K),K)[:len(x)]
        s.L+=room(s.VL,1)*.55;s.R+=room(s.VR,2)*.55
        once=sys.argv[1]!='chase';M=s.N+SR*4 if once else s.N
        def cut(x):
            if once:y=x[:M].copy();y[-SR*2:]*=np.linspace(1,0,SR*2)**2;return y
            y=x[:s.N].copy();e=x[s.N:];y[:len(e)]+=e;return y       # what rings on past the end goes on under the beginning
        Y=np.stack([cut(s.L),cut(s.R)],1);w=np.random.default_rng(5).normal(size=(M,2));q=np.fft.rfftfreq(M,1/SR);tt=np.arange(M)/M*2*np.pi;fade=np.minimum(1,np.minimum(np.arange(M),np.arange(M)[::-1])/SR/2) if once else 1
        for c in (0,1):
            W=np.fft.irfft(np.fft.rfft(w[:,c])*(q/300)/(1+(q/330)**4),M);Y[:,c]+=W/W.std()*wind*(1+.6*np.sin(3*tt+c*.8)+.3*np.sin(7*tt+c))*fade
        Y-=Y.mean(0);Y*=rms/np.sqrt((Y**2).mean());Y=np.tanh(Y*1.1)/1.1;Y*=min(1,.89/np.abs(Y).max())
        if not once:h=SR//2;Y=np.concatenate([Y[-h:],Y,Y[:h]])
        with wave.open(out,'wb') as o:o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((Y*32767).astype('<i2').tobytes())
        print(sys.argv[1],'%.1f s'%(len(Y)/SR),'peak %.2f rms %.3f'%(np.abs(Y).max(),np.sqrt((Y**2).mean())))
def bass(n,d=1.5):      # a plucked double bass: round, short, a little finger noise
    t=np.arange(int(d*SR))/SR;F=f(n);x=sum(a*np.exp(-t*(1.6+.9*h))*np.sin(2*np.pi*F*h*t+h*.2) for h,a in ((1,1),(2,.55),(3,.28),(4,.12),(5,.06)));k=lp(R.normal(size=int(.03*SR)),700)*np.exp(-np.arange(int(.03*SR))/SR*120)
    x[:len(k)]+=k*.5;return x*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.2)/1.7
def brush(d=.16,fc=5200):   # a brush on a snare, hardly more than breath
    t=np.arange(int(d*SR))/SR;x=R.normal(size=len(t));x-=lp(x,fc*.5);return lp(x,fc*1.6)*np.minimum(1,t/.018)*np.exp(-t*24)
def whistle(n,d):       # a tin whistle far off: a sine, a little breath, a slow start
    t=np.arange(int((d+.2)*SR))/SR;F=f(n);v=np.minimum(1,np.maximum(0,(t-.25)/.4));ph=2*np.pi*F*t+.12*v*np.sin(2*np.pi*5.1*t);x=np.sin(ph)+.16*np.sin(2*ph)+.05*np.sin(3*ph)+lp(R.normal(size=len(t)),6000)*.03
    return x*np.minimum(1,t/.07)*np.minimum(1,np.maximum(0,(d+.2-t)/.18))/1.2
G,Cc,GB,D,Em,Am,D7,Cd=[43,50,55,59,62],[48,52,55,60,64],[47,50,55,62,67],[38,50,57,62,66],[40,47,52,55,59],[45,52,55,60,64],[38,54,57,60,66],[48,55,60,62,64]
# ---------------- morning on the farm: G major, a walk's pace
def morning(out):
    s=Song(88,4,36);sw=.035;P=[G,Cd, G,Cc,GB,D,G,Em,Am,D7, G,Cc,GB,D,G,Em,D7,G, Em,Cc,G,D,Em,Am,Cc,D7, G,Cc,GB,D,G,Em,D7,G, Cd,D7];assert len(P)==36
    A=[(0,0,71,1.5),(0,1.5,72,.5),(0,2,74,2),(1,0,76,2),(1,2,74,1),(1,3,71,1),(2,0,71,1.5),(2,1.5,69,.5),(2,2,67,2),(3,0,69,3),(4,0,71,1.5),(4,1.5,72,.5),(4,2,74,1),(4,3,79,1),(5,0,79,1),(5,1,78,1),(5,2,76,2),(6,0,76,1.5),(6,1.5,74,.5),(6,2,72,1),(6,3,69,1),(7,0,74,2),(7,2,69,2)]
    A2=A[:-6]+[(6,0,72,1.5),(6,1.5,71,.5),(6,2,69,1),(6,3,66,1),(7,0,67,3.5)]
    Bm=[(0,0,79,2),(0,2,78,1),(0,3,76,1),(1,0,76,1.5),(1,1.5,74,.5),(1,2,72,2),(2,0,74,1.5),(2,1.5,76,.5),(2,2,74,1),(2,3,71,1),(3,0,69,3),(3,3,71,.5),(3,3.5,74,.5),(4,0,79,1.5),(4,1.5,81,.5),(4,2,83,2),(5,0,81,1),(5,1,79,1),(5,2,76,2),(6,0,76,1),(6,1,79,1),(6,2,76,1),(6,3,72,1),(7,0,74,2),(7,2,78,2)]
    pat=[[0,3,2,4,1,3,2,4],[0,2,3,4,1,4,3,2]]
    for b,c in enumerate(P):
        full=2<=b<34;dyn=.75 if b<2 or b>=34 else 1
        for i,k in enumerate(pat[b%2]):
            if b>=34 and i%2:continue
            s.put(guitar(c[k],2.2,.5),s.at(b,i/2)+(sw if i%2 else 0)+hum(.006),(.27 if i==0 else .20 if i==4 else .135)*dyn*(1+hum(.09)),-.3,.25)
        if b>=10 and full:
            r=c[0] if c[0]<46 else c[0]-12;s.put(bass(r),s.at(b,0)+hum(.006),.34,.05,.12);s.put(bass(c[1]-12 if c[1]>47 else c[1]),s.at(b,2)+hum(.006),.24,.05,.12)
            for q in (1,3):s.put(brush(),s.at(b,q)+hum(.008),.055*(1+hum(.15)),.3,.25)
            for q in (.5,1.5,2.5,3.5):s.put(brush(.09,7000),s.at(b,q)+sw+hum(.008),.022*(1+hum(.2)),.34,.2)
        if b>=18 and full:
            for k in c[2:]:s.put(strings(k,s.BAR,.9),s.at(b,0),.04,(k%5-2)*.24,.6)
    for off,M,v in ((2,A,.36),(10,A2,.36),(26,A2,.27)):
        for b,q,n,l in M:s.put(piano(n),s.at(off+b,q)+hum(.009),v*(1+hum(.07)),.2,.42)
    for b,q,n,l in A2[::1]:
        if l>=1:s.put(piano(n-(3 if n in(74,79,67,71) and False else 12)),s.at(26+b,q)+hum(.01),.13,.0,.4)
    for b,q,n,l in Bm:s.put(fiddle(n,l*s.B),s.at(18+b,q)+abs(hum(.01)),.15,.22,.6)
    for b,q,n,l in A2:s.put(fiddle(n,l*s.B),s.at(26+b,q)+abs(hum(.012)),.10,.3,.65)
    for b,q,n,l in ((14,3,86,1),(15,0,83,3),(23,2,88,2),(24,0,86,2)):s.put(whistle(n-12,l*s.B),s.at(b,q),.05,-.5,1.1)      # somebody down the lane
    for b,q,n in ((34,0,83),(34,1.5,84),(34,2,86),(35,0,88),(35,2,87)):s.put(box(n),s.at(b,q)+.01,.05,-.4,1.0)              # a music box starts the tune again, and its last note is wrong
    s.write(out,.10,.0016)
# ---------------- night in the valley: the same tune, slow, in the wrong places
def night(out):
    s=Song(50,3,24);dr=[(0,[40,47]),(4,[40,46]),(8,[36,47]),(12,[41,48]),(16,[40,47]),(20,[39,46])]
    for b,ch in dr:
        for k in ch:s.put(strings(k,s.BAR*4,.45),s.at(b,0),.13,(-.3 if k<44 else .3),.7)
    for b,n in ((2,64),(6,65),(10,71),(14,72),(18,64),(21,63)):s.put(strings(n,s.BAR*2,.5),s.at(b,0),.030,.5 if b%4 else -.5,1.2)
    for b,q,n in ((1,0,59),(1,2,60),(2,0,62),(5,0,64),(5,2,62),(6,0,59),(9,0,59),(9,2,60),(10,0,61),(13,1,65),(14,0,60),(17,0,59),(17,2,60),(18,0,62),(18,2,66),(19,0,63),(22,0,52)):s.put(piano(n,4.6),s.at(b,q)+hum(.03),.30*(1+hum(.1)),.05,.9)
    for b,n in ((0,28),(8,24),(12,29),(20,27)):s.put(piano(n,5),s.at(b,0),.30,0,.8)
    for b,q,n in ((3,0,83),(3,1.5,84),(3,2,86),(4,0,85),(11,0,83),(11,1.5,84),(11,2,86),(12,0,88),(15,0,86),(15,1,84),(23,0,83),(23,1.5,84)):s.put(box(n),s.at(b,q)+hum(.03),.05,-.55,1.5)
    for b in (7,16,22):          # wood that gives, a long way off
        t=np.arange(int(.5*SR))/SR;s.put(np.sin(2*np.pi*(74-26*t)*t)*np.exp(-t*7)*np.minimum(1,t/.01),s.at(b,1.3),.30,.45 if b%2 else -.45,1.6)
    s.write(out,.072,.011,4.2,1.35)
def thud(v=1.,d=.4):     # a heart, or a foot on hard ground
    t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(48*t+(1-np.exp(-32*t))*1.5))*np.exp(-t*10)*np.minimum(1,t/.004)*v
def knock(F=620,d=.12):  # two husks, or two bones
    t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*F*t)+.5*np.sin(2*np.pi*F*2.7*t))*np.exp(-t*48)*np.minimum(1,t/.001)
low=lambda k:k if k<46 else k-12
# ---------------- evening: the same tune as a slow waltz, the day's work done
def evening(out):
    s=Song(76,3,32);P=[G,Cd, G,Cc,G,D,Em,Cc,Am,D7, G,Cc,GB,D,Em,Am,D7,G, Cc,G,Am,Em,Cc,G,Am,D7, G,Cc,GB,D,D7,G];assert len(P)==32
    A=[(0,0,71,1.5),(0,1.5,72,.5),(0,2,74,1),(1,0,76,2),(1,2,74,1),(2,0,71,2),(2,2,69,1),(3,0,69,3),(4,0,71,1),(4,1,74,1),(4,2,79,1),(5,0,79,1),(5,1,76,2),(6,0,72,1.5),(6,1.5,71,.5),(6,2,69,1),(7,0,66,3)]
    A2=A[:11]+[(5,0,76,1.5),(5,1.5,74,.5),(5,2,72,1),(6,0,69,1.5),(6,1.5,71,.5),(6,2,66,1),(7,0,67,3)]
    B=[(0,0,76,1.5),(0,1.5,79,.5),(0,2,76,1),(1,0,74,3),(2,0,72,1.5),(2,1.5,76,.5),(2,2,72,1),(3,0,71,3),(4,0,76,1),(4,1,79,1),(4,2,81,1),(5,0,79,2),(5,2,74,1),(6,0,76,1.5),(6,1.5,74,.5),(6,2,72,1),(7,0,69,3)]
    E=A[:8]+[(4,0,69,1.5),(4,1.5,71,.5),(4,2,66,1),(5,0,67,3)]
    for b,c in enumerate(P):
        soft=.75 if b<2 or b>30 else 1
        s.put(guitar(low(c[0]),2.6,.4),s.at(b,0)+hum(.008),.27*soft,-.25,.3)
        for q in (1,2):
            for i,k in enumerate(c[2:]):s.put(guitar(k,2.2,.35),s.at(b,q)+i*.014+hum(.006),.085*soft*(1 if q==1 else .8),-.3,.35)
        if 10<=b<31:s.put(bass(low(c[0]),2.),s.at(b,0)+hum(.006),.22,.05,.15)
        if b>=10:
            for k in c[2:]:s.put(strings(k,s.BAR,.7),s.at(b,0),.034,(k%5-2)*.24,.7)
    for off,M,v in ((2,A,.13),(18,B,.13)):
        for b,q,n,l in M:s.put(fiddle(n,l*s.B),s.at(off+b,q)+abs(hum(.012)),v,.22,.7)
    for off,M,v in ((10,A2,.32),(26,E,.30)):
        for b,q,n,l in M:s.put(piano(n),s.at(off+b,q)+hum(.012),v*(1+hum(.07)),.18,.5)
    for b,q,n,l in B:
        if l>=1:s.put(piano(n-12),s.at(18+b,q)+hum(.012),.14,0,.5)
    for b,q,n,l in E:s.put(fiddle(n-12 if n>70 else n,l*s.B),s.at(26+b,q)+abs(hum(.012)),.055,.35,.8)
    for b,q,n in ((9,1,86),(9,2,84),(17,1,83),(17,2,79),(25,1,81),(31,1,83),(31,2,82)):s.put(box(n),s.at(b,q)+.01,.045,-.45,1.1)        # the music box, and the note it always gets wrong
    s.write(out,.088,.0022,3.6,1.8)
# ---------------- the town by day: boots on the boards, everybody out
def town(out):
    s=Song(104,4,32);sw=.045;P=[G,D, G,G,Cc,G,Em,Am,D7,G, G,G,Cc,G,Em,Am,D7,G, Cc,G,D,Em,Cc,G,Am,D7, G,G,Cc,G,D7,G];assert len(P)==32
    A=[(0,0,67,.5),(0,.5,71,.5),(0,1,74,1),(0,2,71,.5),(0,2.5,72,.5),(0,3,74,1),(1,0,79,1),(1,1,78,.5),(1,1.5,76,.5),(1,2,74,2),(2,0,76,.5),(2,.5,79,.5),(2,1,76,1),(2,2,72,.5),(2,2.5,74,.5),(2,3,76,1),(3,0,74,1),(3,1,71,1),(3,2,67,2),
       (4,0,71,.5),(4,.5,72,.5),(4,1,71,1),(4,2,67,1),(4,3,64,1),(5,0,72,.5),(5,.5,74,.5),(5,1,72,1),(5,2,69,2),(6,0,66,.5),(6,.5,69,.5),(6,1,72,1),(6,2,74,.5),(6,2.5,72,.5),(6,3,69,1),(7,0,71,.5),(7,.5,69,.5),(7,1,67,2.5)]
    B=[(0,0,79,1.5),(0,1.5,76,.5),(0,2,72,2),(1,0,74,1.5),(1,1.5,71,.5),(1,2,67,2),(2,0,66,1),(2,1,69,1),(2,2,74,2),(3,0,71,3),(4,0,79,.5),(4,.5,81,.5),(4,1,79,1),(4,2,76,2),(5,0,74,.5),(5,.5,76,.5),(5,1,74,1),(5,2,71,2),(6,0,72,1),(6,1,76,1),(6,2,81,2),(7,0,78,1.5),(7,1.5,76,.5),(7,2,74,2)]
    E=[m for m in A if m[0]<4]+[(b-2,q,n,l) for b,q,n,l in A if b>=6]
    late=lambda q:sw if q%1 else 0
    for b,c in enumerate(P):
        r=low(c[0]);v5=low(c[1]) if low(c[1])!=r else low(c[2])
        s.put(bass(r,1.),s.at(b,0)+hum(.005),.34,.05,.1);s.put(bass(v5,1.),s.at(b,2)+hum(.005),.28,.05,.1)
        for q in (1,3):
            for i,k in enumerate(c[2:]):s.put(guitar(k,.42,.7),s.at(b,q)+i*.007+hum(.005),.12,-.35,.2)
            s.put(brush(),s.at(b,q)+hum(.006),.06,.3,.2)
        for q in (.5,1.5,2.5,3.5):s.put(brush(.08,7000),s.at(b,q)+sw+hum(.006),.024*(1+hum(.2)),.34,.15)
        if b%4==3:s.put(guitar(c[3],.42,.7),s.at(b,3.5)+sw,.10,-.35,.2)
        if 18<=b<26:
            for k in c[2:]:s.put(strings(k,s.BAR,.8),s.at(b,0),.030,(k%5-2)*.24,.5)
    for b,q,n,l in A:s.put(fiddle(n,l*s.B*.9),s.at(2+b,q)+late(q)+abs(hum(.008)),.13,.24,.4)
    for b,q,n,l in A:s.put(piano(n),s.at(10+b,q)+late(q)+hum(.007),.30*(1+hum(.07)),.16,.35)
    for b,q,n,l in A:
        if l>=1:s.put(whistle(n+12,l*s.B*.9),s.at(10+b,q),.028,-.45,.9)
    for b,q,n,l in B:s.put(whistle(n,l*s.B*.95),s.at(18+b,q)+late(q),.085,-.2,.6);s.put(piano(n-12),s.at(18+b,q)+late(q)+hum(.007),.17,.16,.35)
    for b,q,n,l in E:s.put(fiddle(n,l*s.B*.9),s.at(26+b,q)+late(q)+abs(hum(.008)),.12,.24,.4);s.put(piano(n),s.at(26+b,q)+late(q)+hum(.007),.20,.16,.35)
    for b,q,n in ((0,0,79),(0,1,78),(0,2,76),(0,3,74),(1,0,72),(1,1,71),(1,2,69),(1,3,66)):s.put(piano(n),s.at(b,q)+hum(.007),.20,.16,.35)
    s.write(out,.10,.0008,1.8,3.2)
# ---------------- rain on the roof: the tune between the drops
def rain(out):
    s=Song(60,4,20);P=[Em,Cc,G,D,Em,Cc,Am,D7,Cc,GB,Am,Em,Cc,GB,Am,D7,Em,Cc,G,D];g=np.random.default_rng(23)
    for b,c in enumerate(P):
        s.put(piano(low(c[0])),s.at(b,0)+hum(.02),.26,-.1,.6)
        for i,q in enumerate((.5,1,1.5,2,2.5,3,3.5)):
            k=(c+[c[2]+12])[[1,2,3,4,3,2,3][i]];s.put(piano(k),s.at(b,q)+hum(.02),.10*(1+hum(.15)),-.15,.6)
        for k in c[1:4]:s.put(strings(k,s.BAR,.5),s.at(b,0),.036,(k%5-2)*.25,.8)
        for _ in range(int(g.integers(2,6))):s.put(box(int(g.choice(c[2:]))+24,1.6),s.at(b,g.uniform(0,3.9)),g.uniform(.010,.026),g.uniform(-.8,.8),1.6)      # drops: never in time, always in the chord
    M=[(2,0,71,1.5),(2,1.5,72,.5),(2,2,74,2),(3,0,69,3),(4,0,67,1),(4,1,71,1),(4,2,76,2),(5,0,74,1),(5,1,72,1),(5,2,71,2),(6,0,72,2),(6,2,69,2),(7,0,66,3.5),(16,0,71,1.5),(16,1.5,72,.5),(16,2,74,2),(17,0,76,3),(18,0,71,2),(18,2,69,1),(18,3,67,1),(19,0,69,4)]
    F=[(8,0,76,2),(8,2,79,2),(9,0,74,4),(10,0,72,2),(10,2,76,2),(11,0,71,4),(12,0,79,1.5),(12,1.5,78,.5),(12,2,76,2),(13,0,74,3),(13,3,71,1),(14,0,72,2),(14,2,69,2),(15,0,69,3.5)]
    for b,q,n,l in M:s.put(piano(n,4.2),s.at(b,q)+hum(.02),.32*(1+hum(.08)),.12,.7)
    for b,q,n,l in F:s.put(fiddle(n,l*s.B),s.at(b,q)+abs(hum(.015)),.075,.28,1.0)
    s.write(out,.074,.0012,4.0,1.5)
# ---------------- something is behind you: the tune run to pieces
def chase(out):
    s=Song(150,4,32);O=[40,40,43,40,41,40,39,40]
    up=lambda b:1 if 16<=b<24 else 0
    for b in range(32):
        k=up(b);full=b%16>=4 or b>=16;v=.24 if not full else .30
        for i,n in enumerate(O):s.put(bass(n+k,.5),s.at(b,i/2)+hum(.004),v*(.75 if i%4==0 else .5),.05,.12);s.put(guitar(n+k+12,.36,.9),s.at(b,i/2)+hum(.004),(.22 if i%4==0 else .15)*(1 if full else .7),-.35 if i%2 else .1,.2)
        s.put(thud(),s.at(b,0),.27,0,.25);s.put(thud(),s.at(b,.75 if b%2 else 1.5),.17,0,.25);s.put(thud(),s.at(b,2),.23,0,.25)
        if full:
            for q in (.5,1.5,2.5,3.5):s.put(knock(600 if q in(.5,2.5) else 760),s.at(b,q)+hum(.005),.13,(-.55 if q<2 else .55),.5)
            for q in range(8):s.put(brush(.07,6500),s.at(b,q/2)+hum(.004),.03 if q%2 else .045,.3,.15)
    for b,ch in ((0,[52,59]),(4,[52,58]),(8,[52,60]),(12,[51,57]),(16,[53,60]),(20,[53,59]),(24,[52,58]),(28,[51,57])):
        for k in ch:s.put(strings(k,s.BAR*4-.4,1.2),s.at(b,0),.13,(-.35 if k<55 else .35),.6)
    T=[(0,0,64,.5),(0,.5,66,.5),(0,1,67,1),(0,2.5,64,.5),(0,3,67,1),(1,0,71,1.5),(1,2,70,1),(1,3,67,1),(2,0,64,.5),(2,.5,66,.5),(2,1,67,1),(2,2.5,71,.5),(2,3,72,1),(3,0,71,1.5),(3,2,66,1),(3,3,63,1)]
    for off,k,v in ((8,0,.21),(12,0,.22),(16,1,.24),(20,1,.24),(24,0,.23)):
        for b,q,n,l in T:s.put(fiddle(n+k+(12 if off==20 else 0),l*s.B*.85),s.at(off+b,q)+abs(hum(.006)),v*(.8 if off==20 else 1),.25,.45)
    for b in (4,6,12,14,18,22,26,30):
        for n in (28+up(b),29+up(b),35+up(b)):s.put(piano(n+12,3.),s.at(b,0),.16,-.2,.6)
    for b in range(28,32):                # it falls away to the heart alone, and comes round again
        for i in range(8):s.put(fiddle([76,75][i%2]-(b-28),.5*s.B),s.at(b,i/2),.09,.4*(-1)**i,.8)
    for b,q,n in ((27,0,83),(27,1,84),(27,2,86),(27,3,85)):s.put(box(n),s.at(b,q),.05,-.4,1.2)
    s.write(out,.105,.0012,1.6,3.4)
# ---------------- what stands under a thing that isn't right (src/mind3.js, decisions 200 and 208). Four small pieces, and the fourth is hardly one
def sag(x,c):            # the same sound, c cents flat, and sinking a little as it goes
    n=len(x);q=2**(c/1200);return np.interp(np.arange(n)*q*(1+.0000001*np.arange(n)/SR),np.arange(n),x,right=0)
def breath(d,fc):        # air through a gap
    t=np.arange(int(d*SR))/SR;return lp(R.normal(size=len(t)),fc)*np.sin(np.pi*np.minimum(1,t/d))**2
# dread: two low strings a hair apart, so that they beat; now and then a piano a long way down. Nothing in it is a tune, and nothing in it arrives
def dread(out):
    s=Song(40,4,14)
    for b,k,l in ((0,28,8),(4,35,6),(7,28,7),(9,34,5)):
        for c,pan in ((0,-.4),(13,.4)):s.put(sag(strings(k,s.BAR*l,.35),c),s.at(b,0),.15 if k<30 else .07,pan,.6)
    for b,q,n in ((2,1,24),(5,2.5,25),(8,0,24),(10,3,30),(12,1,24)):s.put(piano(n,6.5),s.at(b,q)+hum(.05),.30,0,.9)
    for b,n in ((3,64),(8,63),(11,64)):s.put(sag(strings(n,s.BAR*2,.3),28),s.at(b,2),.014,.6 if b%2 else -.6,1.5)
    for b,q in ((1,2),(6,0),(10,1)):s.put(breath(4.5,520),s.at(b,q),.5,.5 if b%4 else -.5,.9)
    s.write(out,.075,.004,4.6,1.2)
# wrong: the morning's own tune at less than half its pace, on the music box and an old piano. The note it climbs to is never there, and it goes flat as it goes on
def wrong(out):
    s=Song(38,4,18);A=[(0,0,71),(0,1.5,72),(0,2,74),(1,0,None),(1,2,74),(1,3,71),(2,0,71),(2,1.5,69),(2,2,67),(3,0,69),(4,0,71),(4,1.5,72),(4,2,74),(4,3,79),(5,0,None),(5,2,76),(6,0,76),(6,1.5,74),(6,2,72),(7,0,None)]
    for rep,off in ((0,1),(1,9)):
        for b,q,n in A:
            if n is None:continue
            c=8+3*(b+8*rep)+R.uniform(-5,5);s.put(sag(box(n+12),c),s.at(off+b,q)+hum(.05),.085,-.35,1.2)
            if rep and q==0:s.put(sag(piano(n-12,5),c*1.6),s.at(off+b,q)+hum(.06),.16,.25,.9)
    for b,k in ((0,43),(4,40),(8,43),(12,39)):s.put(sag(strings(k,s.BAR*4,.35),18),s.at(b,0),.05,.3,.9)
    s.write(out,.055,.0035,4.4,1.3)
# hush: the room with everything taken out of it but one thing. A tick, like a watch's in another room; each comes a little later than the last, and the last one doesn't come
def hush(out):
    s=Song(60,4,13);t=1.5;k=0
    while t<46:
        x=knock(1850 if k%2 else 1620,.05)+np.pad(knock(330,.05)*.4,(0,0));s.put(lp(x,3200),t,.05,.25,1.4);t+=2.1*1.055**k;k+=1
    s.write(out,.006,.00035,3.0,1.6)
# sting: not a bang. Everything breathes in, and is cut off (three times in the whole game, and no more)
def sting(out):
    s=Song(60,4,1);n=int(3.1*SR);t=np.arange(n)/n;e=t**2.6
    for k,c,pan in ((40,0,-.5),(41,0,.5),(52,20,-.2),(59,-15,.3),(64,30,0),(65,0,.6)):s.put(sag(strings(k,4.2,1.1),c)[:n]*e,.1,.20,pan,.5)
    s.put(piano(24,3.5),3.2,.45,0,1.1);s.put(piano(25,3.5),3.2,.40,0,1.1)
    s.write(out,.10,.0005,2.4,2.4)
{'morning':morning,'night':night,'evening':evening,'town':town,'rain':rain,'chase':chase,'dread':dread,'wrong':wrong,'hush':hush,'sting':sting}[sys.argv[1]](sys.argv[2])
