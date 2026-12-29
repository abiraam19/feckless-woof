"""Soundtrack: the orchestra from score.py plus synthesised water, train and worksite effects placed by word times. Instruments come from tilt-shift/thriller.py and last-train/sound.py."""
import sys,os,json,subprocess,re,time
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
t00=time.time();H=os.path.dirname(os.path.abspath(__file__));J=json.load(open(H+'/timeline.json'));SR=48000;D=J['dur'];N=int(D*SR);PAD=SR*8;os.makedirs(H+'/out',exist_ok=True)
LN={l['id']:l for l in J['lines']};nm=lambda w:re.sub("[^a-z0-9']",'',w.lower().replace('’',"'"))
def W(k,s,n=0):
    l=LN[k]
    for i,w in enumerate(l['t']):
        if i>=n and nm(w).startswith(s):return l['w'][i]
    print('no word',k,s);return (l['a']+l['b'])/2
src=open(H+'/../tilt-shift/thriller.py').read();exec(src[src.index('rg=np.random'):src.index('# ---------------- voice')])
LT=open(H+'/../last-train/sound.py').read();exec(LT[LT.index('HIT=[]'):LT.index('# ================= the film')])
L_={k:LN[k] for k in LN};a_=lambda k:LN[k]['a'];b_=lambda k:LN[k]['b']
O=[l['id'] for l in J['lines']];g=lambda a,b:(LN[a]['b']+LN[b]['a'])/2;CT=[0]+[g(a,b) for a,b in zip(O,O[1:])]+[D];SH={n:(CT[i],CT[i+1]) for i,n in enumerate(O)}
def mar(n,at,db,p=0):t=tt(.7);f=mh(n);y=np.sin(pi2*f*t)*np.exp(-t*7)+.5*np.sin(pi2*f*3.93*t)*np.exp(-t*18)+.18*np.sin(pi2*f*9.5*t)*np.exp(-t*40)+.12*nz(.7,800,5000)*np.exp(-t*220);put(y*env(.7,.002,.05),at,db,'mus',p)
def clap(at,db,p=0):t=tt(.25);e=sum(np.where(t>=d,np.exp(-(t-d)*k),0) for d,k in((0,160),(.011,160),(.023,26)));put(nz(.25,900,6500)*e,at,db,'room',p)
def shk(at,db,p=0):t=tt(.09);put(nz(.09,5000,12000)*np.sin(np.pi*t/.09)**.6,at,db,'mus',p)
def land(x,db=-13,h=600,p=0):thud(x,db,.35,150,60);clack(x,db-1,h,p)
def ding(x,m=84,db=-16,p=0):tine(m,x,db);tine(m+7,x+.07,db-2)
def pop_(x,db=-18,f=500,p=0):t=tt(.12);put(np.sin(ph(f*(1+1.2*t/.12)))*np.exp(-t*22),x,db,'room',p)
def horn(at,d,db):t=tt(d);y=sum(a*np.sin(pi2*f*t+.3*np.sin(pi2*f*t)) for f,a in((73.4,1),(110,.8),(146.8,.6),(220,.35),(293.7,.2)));put(np.tanh(1.4*y)*env(d,.12,.5),at,db,'hall')
def splash(at,d,db,p=0):t=tt(d);put(nz(d,350,7000)*np.minimum(1,t/.04)*np.exp(-t*3.2/d)*(1+.35*np.sin(pi2*9*t)),at,db,'hall',p)
def bubbles(a,z,db,r=9):
    x=a
    while x<z:d=U(.05,.12);t=tt(d);f=U(350,1100);put(np.sin(ph(f*(1+1.5*t/d)))*np.sin(np.pi*t/d),x,db+U(-6,0),'room',U(-.7,.7));x+=rg.exponential(1/r)
def zap(at,d,db):t=tt(d);put((np.sign(np.sin(pi2*110*t))*.5+nz(d,1500,9000))*uniform_filter1d(wob(d,0,1,60),200)*env(d,.01,.1),at,db,'room')
def riser(z,d,db):swell(z-d,z,db,60)

C_={k:(LN[k]['a']-.45 if n else 0) for n,k in enumerate(O)};C_['stop']=D
def w(k,s,n=0):
    c=[i for i,q in enumerate(LN[k]['t']) if nm(q).startswith(s)]
    if not c:print('no word',k,s);return LN[k]['a']
    return LN[k]['w'][c[min(n,len(c)-1)]]
# ---- the orchestra
GN=dict(st=0,sp=6,vc=2,cb=1,hn=-1,tp=0,tb=-3,ch=1,hp=6,ti=1,ce=6,fl=2,pn=9,tr=3,pz=9,dr=0)
for k_,g_ in GN.items():
    f_=f'{H}/out/stem/{k_}.wav'
    if not os.path.exists(f_):continue
    x,_=sf.read(f_);n_=min(len(x),N+PAD);B['mus'][:n_]+=x[:n_]*10**((g_+6)/20)
# ---- tools
def whoosh(at,db,d=1.0,p=.4):swell(at-d*.6,at+.1,db);air(at-.1,at+d*.7,db-4,300,3000,.05,.5,3,p)
def boom(x,db=-11,d=2.4):thud(x,db,d,62,24);air(x,x+1.6,db-15,40,400,.01,1.3,1.2,.2)
def blip(x,db=-24,f=1500,p=0):t=tt(.09);put((np.sin(pi2*f*t)+.4*np.sin(pi2*f*2*t))*env(.09,.002,.05),x,db,'room',p)
def ping(x,db=-20,f=1320,p=0):t=tt(1.6);put(np.sin(pi2*f*t)*np.exp(-t*3.2)*(1+.2*np.sin(pi2*7*t)),x,db,'hall',p)
def riser(a,z,db):swell(a,z,db);d=z-a;t=tt(d);put(np.sin(ph(60+260*(t/d)**2.4))*(t/d)**2,a,db-3,'hall')
def servo(a,z,db,f=140,g=60,p=0):d=z-a;t=tt(d);q=f+g*np.sin(np.pi*t/d);y=np.sin(ph(q))+.5*np.sign(np.sin(ph(q*2.01)))*.4+.35*nz(d,900,4200);put(y*env(d,.08,.12)*(1+.25*np.sin(pi2*23*t)),a,db,'room',p)
def lock(x,db=-14,f=300,p=0):clack(x,db,f,p);thud(x,db-2,.5,120,55);metal(x,.5,db-14,f*2.4,.02,.005,p)
def quindar(x,db=-27,f=2525,p=.3):t=tt(.25);put(np.sin(pi2*f*t)*env(.25,.004,.01),x,db,'room',p)       # the beeps that open and close NASA radio calls
def radio(a,z,db,p=.2):                                                                              # a voice too broken up to understand
    d=z-a;t=tt(d);y=np.zeros(len(t));x=.05
    while x<d-.2:l=U(.07,.2);n=int(l*SR);i=int(x*SR);q=np.arange(n)/SR;f=U(105,165);v=np.sign(np.sin(pi2*f*q))*.5+rg.normal(size=n)*.15;y[i:i+n]+=(v*np.sin(np.pi*q/l))[:len(y)-i];x+=l+U(.01,.1)
    y=flt(y,'band',[500,1100])+.8*flt(y,'band',[1500,2500]);put(np.tanh(3*y)+.10*nz(d,600,3200),a,db,'room',p)
def rocket(a,z,db,fi=.4,fo=1.,body=1.):                                                              # low roar with the tearing crackle of a big launch
    d=z-a;n=len(tt(d))
    def side():
        r=np.tanh(2.2*nz(d,26,150))+.55*nz(d,120,900);g=rg.random(n//220+2);c=uniform_filter1d(np.repeat((g>.80)*g,220)[:n],160);k=np.maximum(0,nz(d,300,5200))*c
        return r*body*(.75+.25*uniform_filter1d(wob(d,0,1,6),3000))+1.5*k
    put(st(side)*env(d,fi,fo)[:,None],a,db,'dry')
def plasma(a,z,db,fi=.6,fo=.5,hi=5200):                                                              # wind on fire
    d=z-a
    def side():return (nz(d,45,300)*1.2+nz(d,250,hi)*.7*(.35+.65*uniform_filter1d(wob(d,0,1,9),2400)))*(.7+.3*uniform_filter1d(wob(d,0,1,2.5),9000))
    put(st(side)*env(d,fi,fo)[:,None],a,db,'dry')
def beepcode(a,z,db):
    x=a
    while x<z:blip(x,db,U(700,1500),U(-.6,.6));x+=rg.exponential(.35)+.12
def ship(a,z,db):d=z-a;t=tt(d);put(st(lambda:sum(g*np.sin(pi2*f*(1+U(-.002,.002))*t+U(0,6)) for f,g in((58,1),(87.5,.5),(116,.45),(233,.12)))+.25*nz(d,150,700))*env(d,.8,.8)[:,None],a,db,'dry')
def fx():
    for n,k in enumerate(O[1:]):
        whoosh(C_[k]+.02,-21,.9,.5*(-1)**n)
        if k in('idea','night','stack','inside','done'):boom(C_[k],-15,1.6)
    def train(a,z,db,cl_=.5,fi=.9,fo=.9):
        d=z-a;put(st(lambda:nz(d,45,420)+.35*nz(d,700,2600)*(.6+.4*uniform_filter1d(wob(d,0,1,8),3000)))*env(d,min(fi,d/3),min(fo,d/3))[:,None],a,db,'dry');t=tt(d);put(np.sin(ph(260+90*np.minimum(1,t/3)))*env(d,.5,.8),a,db-12,'hall')
        x=a+.3
        while x<z-.2:clack(x,db-3,420,.3);clack(x+.11,db-5,380,.3);x+=cl_*2
    def crickets(a,z,db):
        d=z-a;t=tt(d);put(np.sin(pi2*4300*t)*(np.sin(pi2*17*t)>0)*(np.sin(pi2*.9*t)>-.2)*env(d,.4,.4),a,db,'room',.6);put(np.sin(pi2*3700*t)*(np.sin(pi2*13*t)>.1)*(np.sin(pi2*.7*t+2)>0)*env(d,.4,.4),a,db-3,'room',-.6)
    def town(a,z,db):
        air(a,z,db,120,1400,.4,.4,1.2,.6);x=a+.4
        while x<z-.6:air(x,x+1.3,db+3,200,1500,.5,.7,1.6,U(-.7,.7));x+=U(1.2,2.2)
        x=a+.3
        while x<z-.2:clack(x,db+1,U(260,420),U(-.6,.6));x+=U(.22,.4)
    def birds(a,z,db):
        x=a
        while x<z:
            f=U(2300,3600);p=U(-.8,.8)
            for j in range(int(U(2,5))):t=tt(.09);put(np.sin(ph(f*(1+.25*np.sin(np.pi*t/.09))))*env(.09,.01,.04),x+j*.12,db,'hall',p)
            x+=U(.5,1.3)
    def tick(a,z,db,stp=1.):
        x=a;n=0
        while x<z:clack(x,db+(0 if n%2==0 else -3),1900 if n%2==0 else 1500,.2);n+=1;x+=stp
    def diesel(a,z,db,p=0,f=31):
        d=z-a;t=tt(d);y=np.tanh(2*sum(g*np.sin(pi2*f*m*t+m) for m,g in((1,1),(2,.8),(3,.5),(5,.25))))+.4*nz(d,60,600);put(y*env(d,min(.4,d/3),min(.5,d/3))*(1+.15*np.sin(pi2*f/2*t)),a,db,'room',p)
    def backup(a,z,db,p=0):
        x=a
        while x<z:t=tt(.36);put((np.sin(pi2*1180*t)+.3*np.sign(np.sin(pi2*1180*t)))*env(.36,.01,.03),x,db,'room',p);x+=.72
    def worksite(a,z,db):
        air(a,z,db-6,60,300,.4,.4,1.2,.6);diesel(a,z,db-4,.5,24);x=a+.5
        while x<z-.3:
            clack(x,db+2,U(500,1700),U(-.8,.8))
            if rg.random()<.3:metal(x,.5,db-2,U(300,900),.02,.01,U(-.7,.7))
            x+=U(.35,1.0)
    def horn2(x,db):
        for f in(311,370,466):q=tt(.9);put((np.sin(pi2*f*q)+.4*np.sin(pi2*2*f*q)+.2*np.sin(pi2*3*f*q))*env(.9,.04,.35),x,db,'hall',.3)
    def setdown(x,db=-7):thud(x,db,1.7,68,25);metal(x,1.2,db-9,140,-.03,.01);clack(x+.03,db-4,300)
    # the last train and the clock: the bed starts before the join and carries through it
    e=w('end','tonight')-.4;c=w('open','this')-.25;tick(0,C_['old'],-15);crickets(0,C_['old'],-36);train(0,c+.4,-16,.42,.01,.8);thud(w('open','clock')-.1,-10,1.2,70,30);boom(c,-13,2);x=w('open','sunrise')-.7;ding(x,79,-21);riser(x,C_['old'],-21)
    # old
    x=C_['old'];town(x,C_['idea'],-25);birds(x+.2,C_['idea'],-31);metal(x+.5,.5,-22,1900,0,.005);ding(w('old','1948')-.3,76,-20);n_=w('old','normal')-.3
    for n in range(60):clack(n_+.4+2.6*n/60,-22,900+n*18,.6*np.sin(n))
    thud(n_+3.0,-12,.9,90,40)
    # idea
    x=C_['idea'];p=w('idea','print')-.3;q=w('idea','put')-.3;t=tt(2.4);put(np.sin(ph(180+240*(t/2.4)))*(.6+.4*np.sin(pi2*9*t))*env(2.4,.5,.6),x,-25,'hall')
    for n in range(4):servo(p+n*.1,p+.9,-25,120+n*30,50,.6*(-1)**n);lock(q+.9+n*.17,-13+n,260+n*40,.6*(-1)**n)
    ding(q+1.6,86,-19)
    # robot
    x=C_['robot'];r=w('robot','robot')-.55;l=w('robot','layer')-.3;z=C_['pieces'];air(x,r,-22,200,2600,.1,.4,2,.6);ping(x+.3,-23,988);whoosh(r,-17,.8)
    y=r
    while y<z-.4:d=U(.5,1.1);servo(y,min(z,y+d),-20,U(110,190),U(30,90),U(-.4,.4));y+=d
    air(r,z,-25,300,1900,.2,.3,1.6,.3);bubbles(l,z,-29,14)
    for n in range(3):v=w('robot','layer',n)-.05;thud(v,-13,.5,110,60);pop_(v,-18,380+n*70)
    # pieces
    x=C_['pieces'];air(x,C_['drive'],-29,80,700,.4,.4,1.2,.7);f=w('pieces','four')-.15
    for n in range(4):thud(f+n*.13,-10,.9,85-n*5,35)
    h=w('pieces','every')-.3;whoosh(h,-18,1.2);ping(h+.6,-20,660)
    # fill
    b=w('fill','drop')-.2;c=w('fill','fill')-.2;q=w('fill','earthquake')-.5
    for n in range(12):metal(b+n*.14+.1,.7,-18,420+n*47,.01,.004,.7*np.sin(n))
    air(c,c+2.1,-15,120,1500,.3,.4,1.6,.3);bubbles(c+.1,c+2,-22,18);d=C_['drive']-q;t=tt(d);put(st(lambda:nz(d,22,140)*(.6+.4*np.sin(pi2*5*t)))*env(d,.2,.6)[:,None],q,-6,'dry')
    for n in range(14):clack(q+.1+n*.12,-19,U(200,700),U(-.7,.7))
    # drive
    x=C_['drive'];z=C_['night'];v=w('drive','all')-.35;diesel(x,v+.6,-17,-.3,34);diesel(x+.1,v+.5,-18,.3,39);horn2(x+.3,-24);whoosh(v+.7,-12,1.8);riser(v,v+1.25,-17);boom(v+1.3,-10,2)
    for n in range(16):thud(v+1.4+n*.06,-20,.3,140+n*12,80);clack(v+1.4+n*.06,-24,700+n*60,.7*np.sin(n))
    town(v+1.6,z,-27)
    # night
    x=C_['night'];g=w('night','go')-.12;crickets(x,g,-33);tick(w('night','three')-.2,g,-13)
    y=x+.4
    while y<g:clack(y,-25,U(200,300),U(-.6,.6));y+=.19
    riser(g-1.6,g,-17)
    for n in range(3):thud(g+n*.1,-8+n,.8,100,45);clack(g+n*.1,-11,2100,.6*(n-1));zap(g+n*.1,.18,-24)
    boom(g,-7,2.6)
    # lift
    x=C_['lift'];z=C_['swap'];worksite(x,z,-25);servo(x+.2,z-1,-20,75,30,.3);metal(x+.3,.9,-17,210,.04,.05,.3);air(x+.8,x+4,-26,100,600,.6,.8,1.2,.4);setdown(z-.95)
    # swap
    x=C_['swap'];z=C_['stack'];o=w('swap','pulls')-.35;b=w('swap','backs')-.7;worksite(x,z,-27);diesel(o,o+2.8,-15,-.2,40);backup(b+.1,z-.1,-24,-.3);diesel(b,z,-17,-.3,30);air(z-.5,z,-19,1500,6000,.02,.3,2,.2)
    # stack
    a=[C_['stack'],w('stack','piece',1)-.35,w('stack','then')-.3,C_['inside']]
    worksite(a[0],a[3],-26)
    for i in range(3):
        d=a[i+1]-a[i];servo(a[i]+.05,a[i+1]-.4,-20,80+10*i,40,.3*(-1)**i);setdown(a[i]+(d-.2 if i<2 else d*.8-.1),-8 if i<2 else -5)
    boom(a[2]+(a[3]-a[2])*.8-.1,-7,2.8);ding(a[2]+(a[3]-a[2])*.8,81,-18)
    # inside
    x=C_['inside'];t=tt(1.2);put(np.sin(ph(1500*np.exp(-2.4*t)+60))*env(1.2,.02,.5),x+.2,-18,'hall');air(x,C_['done'],-28,60,300,.5,.5,1.2,.5)
    for i in range(4):lock(x+.3+i*.12,-14,240+i*50,.6*(-1)**i)
    for k_,f_ in(('printed',620),('steel',980),('solid',220)):v=w('inside',k_)-.3;pop_(v+.2,-15,f_);whoosh(v,-22,.7)
    metal(w('inside','steel')-.2,1.2,-15,520,.02,.02);thud(w('inside','solid')-.2,-8,1.6,62,26);z=C_['done']
    for i in range(4):lock(z-.35+i*.07,-13,200+i*40)
    # done: the crew cheers and claps
    x=C_['done'];z=C_['dawn'];crickets(x,z,-34)
    for n in range(70):clap(x+1.0+U(0,z-x-1.2),-27+U(-5,2),U(-.8,.8))
    d=z-x-1.1;t=tt(d);put(st(lambda:nz(d,500,1800)*(.6+.4*uniform_filter1d(wob(d,0,1,5),4000)))*env(d,.5,.8)[:,None],x+1.0,-24,'hall')
    # dawn
    x=C_['dawn'];z=C_['why'];f=w('dawn','first')-.6;birds(x,z,-27);air(x,z,-30,100,900,.5,.5,1.2,.6);train(f+.1,z-.3,-15,.36,1.4,1.2);horn2(f+.5,-20);t=tt(1.2);put(nz(1.2,2200,7000)*env(1.2,.3,.5),z-1.5,-25,'room');ding(w('dawn','brand')-.1,86,-18)
    # why
    x=C_['why'];z=C_['end'];town(x,z,-28);birds(x,z,-32)
    for n in range(6):pop_(w('why','oranges')-.25+n*.08,-19,420+n*60,.6*np.sin(n*2))
    v=w('why','silver')-.35
    for n in range(8):tine(79+(0,4,7,12,16,19,24,28)[n],v+n*.06,-24)
    v=w('why','thirty')-.35;thud(v,-10,1.2,75,32);ding(v+.05,84,-19)
    # end: a day in five seconds, then the platform again
    x=C_['end'];town(x,e,-24);birds(x,x+2.4,-30);blip(x+.7,-22,1760);blip(x+.8,-22,2350);train(x+.1,e-.5,-22,.5);riser(e-1.4,e,-22);whoosh(e,-18,1);crickets(e-.6,D+.4,-36);tick(D-np.floor(D-e),D-.01,-15);train(e,D+.01,-20,.6,1.2,.01);ding(e+.2,76,-22);ding(e+.42,72,-22)
fx()
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/sn-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=12.5"),("V=1.3*vo","V=1.42*vo"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.15,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
a_="# voice activity from";assert a_ in B_;B_=B_.replace(a_,"for z_ in(X,M):z_[:PAD]+=z_[N:N+PAD];z_[N:]=z_[:PAD]\n"+a_)          # tails past the end ring on over the beginning
a_="f=int(.02*SR);m[-f:]*=np.linspace(1,0,f)[:,None]";assert a_ in B_;B_=B_.replace(a_,"")
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
r_=lambda x,l:20*np.log10(np.sqrt((x[int(l['a']*SR):int(l['b']*SR)]**2).mean())+1e-9)
print('score minus effects dB:',' '.join(f"{l['id']}:{r_(duck(M,.20,.60)[:N] if len(M)==len(sp) else M,l)-r_(1.25*B['dry']+1.7*B['room']+1.3*B['hall'],l):.0f}" for l in J['lines']))
