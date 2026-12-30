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
    x,_=sf.read(f_);n_=min(len(x),N+PAD);B['mus'][:n_]+=x[:n_]*10**((g_+9.5)/20)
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
    CAM=json.load(open(H+'/out/cam.json'));hh=np.array([c[0] for c in CAM]);vz=np.array([c[1] for c in CAM]);vp=np.array([c[2] for c in CAM]);nf=len(CAM);alt=hh*2.45
    up=lambda v:np.interp(np.arange(N)/SR,np.arange(nf)/30,v)
    # the camera itself: a rush of air that follows every zoom and swing, and a deep whoosh through every cloud layer
    sp_=np.clip(np.abs(vz)/2.2+np.clip(vp,0,3)/5,0,1);sp_=np.maximum(0,uniform_filter1d(sp_,5));n_=rg.normal(size=N+SR)
    lo=flt(n_[:N],'band',[90,600]);hi=flt(rg.normal(size=N),'band',[700,5200]);wb=(lo*1.2*up(sp_)**1.3+hi*.45*up(np.clip(np.abs(vz)/2.6,0,1))**1.8)
    put(np.stack([wb*(1+.3*np.sin(np.arange(N)/SR*2.1)),wb*(1-.3*np.sin(np.arange(N)/SR*2.1))],1),0,-15,'dry')
    band=np.clip(np.abs(vz)-.9,0,2.2)*.8+np.clip(vp-1.6,0,3)*.5;i=1
    while i<nf-1:
        if band[i]>.35 and band[i]>=band[max(0,i-8):i+9].max():
            x=i/30;d=np.sign(-vz[i]);g=-9+4*min(1,band[i]-.35);swell(x-.55,x+.12,g-2);air(x-.35,x+.75,g-1,140,2600,.3,.55,2.6,.6*d);t=tt(1.0);put(np.sin(ph((230-150*t/1.0) if d>0 else (80+170*t/1.0)))*np.sin(np.pi*t/1.0)**2,x-.45,g-5,'hall')
            if d>0:thud(x+.35,-13,1.1,60,26)
            i+=20
        i+=1
    high=np.clip((hh-150)/300,0,1);w_=flt(rg.normal(size=N),'band',[180,900])*(.6+.4*np.sin(np.arange(N)/SR*.9)*np.sin(np.arange(N)/SR*.37));put(np.stack([w_,np.roll(w_,900)],1)*up(high)[:,None],0,-27,'dry')     # high wind over the clouds
    def birds(a,z,db):
        x=a
        while x<z:
            f=U(2300,3600);p=U(-.8,.8)
            for j in range(int(U(2,5))):t=tt(.09);put(np.sin(ph(f*(1+.25*np.sin(np.pi*t/.09))))*env(.09,.01,.04),x+j*.12,db,'hall',p)
            x+=U(.4,1.1)
    def crickets(a,z,db):
        d=z-a;t=tt(d);put(np.sin(pi2*4300*t)*(np.sin(pi2*17*t)>0)*(np.sin(pi2*.9*t)>-.2)*env(d,.4,.4),a,db,'room',.6);put(np.sin(pi2*3700*t)*(np.sin(pi2*13*t)>.1)*env(d,.4,.4),a,db-3,'room',-.6)
    def crowd(a,z,db):
        d=z-a;put(st(lambda:nz(d,260,1300)*(.5+.5*uniform_filter1d(wob(d,0,1,6),3000)))*env(d,min(.5,d/3),min(.6,d/3))[:,None],a,db,'room');x=a+.1
        while x<z-.1:clack(x,db-1,U(220,420),U(-.7,.7));x+=U(.08,.2)
    def groan(x,db,p=0):d=U(.8,1.7);t=tt(d);f=U(62,120);q=f*(1+.2*np.sin(np.pi*t/d)-.25*t/d);y=np.tanh(2.6*(np.sin(ph(q))+.6*np.sin(ph(q*2.02))+.5*np.sin(ph(q*3.1))))*(1+.5*np.sin(pi2*U(18,30)*t));y=y+.6*flt(y,'band',[500,1400])+.12*nz(d,400,2600);put(y*env(d,.18,.4),x,db,'hall',p)
    def horde(a,z,db,r=7.):
        d=z-a;put(st(lambda:nz(d,60,420)*(.6+.4*uniform_filter1d(wob(d,0,1,5),4000))+.3*nz(d,500,1500)*(.5+.5*uniform_filter1d(wob(d,0,1,9),2500)))*env(d,min(1,d/3),min(.7,d/3))[:,None],a,db-2,'dry');x=a
        while x<z-.6:groan(x,db+U(-5,1),U(-.8,.8));x+=rg.exponential(1/r)+.03
        x=a
        while x<z-.1:thud(x,db-4,.18,120,60);x+=U(.05,.13)
    def rain_(a,z,db):d=z-a;put(st(lambda:nz(d,900,9000)+.4*nz(d,200,900))*env(d,min(.7,d/3),min(.8,d/3))[:,None],a,db,'dry')
    def fire(a,z,db):
        air(a,z,db-6,120,700,.3,.3,1.2,.3);x=a
        while x<z:clack(x,db+U(-6,1),U(1400,3600),U(-.4,.4));x+=rg.exponential(.09)+.02
    def hammer(a,z,db):
        x=a
        while x<z:thud(x,db,.25,190,90);clack(x,db-1,U(500,900),U(-.6,.6));x+=U(.16,.34)
    def diesel(a,z,db,p=0,f=31):d=z-a;t=tt(d);y=np.tanh(2*sum(g*np.sin(pi2*f*m*t+m) for m,g in((1,1),(2,.8),(3,.5),(5,.25))))+.4*nz(d,60,600);put(y*env(d,min(.4,d/3),min(.5,d/3))*(1+.15*np.sin(pi2*f/2*t)),a,db,'room',p)
    def stream(a,z,db):d=z-a;put(st(lambda:nz(d,300,3000)*(.7+.3*uniform_filter1d(wob(d,0,1,4),5000)))*env(d,min(.6,d/3),min(.6,d/3))[:,None],a,db,'dry')
    def bell(x,db,f=523):t=tt(1.6);put(sum(g*np.sin(pi2*f*m*t)*np.exp(-t*q) for m,g,q in((1,1,2.4),(2.76,.5,4),(5.4,.25,8))),x,db,'hall')
    def shout(x,db,p=0):d=U(.25,.5);t=tt(d);f=U(180,330);y=np.sign(np.sin(ph(f*(1.15-.3*t/d))))*.5;y=flt(y,'band',[500,1200])+.6*flt(y,'band',[1600,2700]);put(y*env(d,.03,.15),x,db,'hall',p)
    def ticks(a,z,k,db):
        for j in range(k):blip(a+(z-a)*(j/k)**.9,db,900+j*900/k,.4*np.sin(j))
    x=C_;LTK=json.load(open(H+'/out/lamp.json'))
    def snowy(a,z,db):d=z-a;put(st(lambda:nz(d,260,1500)*(.55+.45*uniform_filter1d(wob(d,0,1,1.1),16000)))*env(d,min(1.2,d/3),min(1,d/3))[:,None],a,db,'dry');t=tt(d);put(np.sin(ph(560+110*np.sin(pi2*.21*t)))*env(d,min(1.5,d/3),min(1.2,d/3)),a,db-13,'hall',.3)
    def drops(v,db=-12):boom(v,db+3,2.6);thud(v,db,1.8,60,24)
    def surf(a,z,db):
        d=z-a;t=tt(d);put(st(lambda:nz(d,120,1600)*(.35+.65*np.sin(np.pi*((t+U(0,3))%6.2)/6.2)**2))*env(d,min(1,d/3),min(1,d/3))[:,None],a,db,'dry')
    def goat(v,db,p=0):d=U(.5,.8);t=tt(d);f=U(330,420);y=np.tanh(2*np.sin(ph(f*(1+.05*np.sin(pi2*11*t)-.15*t/d))));put(flt(y,'band',[500,2600])*(1+.5*np.sin(pi2*11*t))*env(d,.05,.2),v,db,'hall',p)
    def cough(v,db,p=0):
        for j in range(2):t=tt(.22);put(flt(nz(.22,200,2600)*np.exp(-t*16),'band',[300,1800]),v+j*.27,db,'room',p);thud(v+j*.27,db-8,.15,210,140)
    # the light itself: a soft glass tone on every flash, all through the film. Louder when we are close to it
    def hum(a,z,db,f=100):
        d=z-a;t=tt(d);put((np.sin(pi2*f*t)+.5*np.sin(pi2*2*f*t)+.25*np.sin(pi2*3*f*t))*(1+.1*np.sin(pi2*3.1*t))*env(d,min(.6,d/3),min(.6,d/3)),a,db,'dry')
    def tin(v,db,p=0):metal(v,.35,db,U(900,1700),.01,.002,p);clack(v,db-3,U(900,1500),p)

    def chime(v,db=-14):tine(84,v,db);tine(91,v+.06,db-3);tine(96,v+.13,db-6);ping(v,db-10,2093)          # the dose
    def link(v,db=-20):tine(78,v,db);air(v-.05,v+.25,db-3,1800,6000,.03,.2,2)
    def gate_(v,db=-12):metal(v,1.1,db-8,140,.05,.06);thud(v+.75,db,.9,80,36);clack(v,db-3,240)
    def num(v,m=72,db=-14):thud(v,-8,1.3,64,28);ding(v,m,db)
    def steps(a,z,db):
        j=a
        while j<z:thud(j,db,.12,170,90);clack(j,db-5,700);j+=.42

    crickets(0,x['wall'],-34);boom(.2,-8,2.8);crowd(.3,2.4,-23);num(w('recap','red'),74);v=w('recap','single')
    for j in range(5):clap(v+j*.13,-21,U(-.6,.6))
    v=w('lines','handshake')
    for j in range(22):link(v+j*.15,-20)
    num(w('lines','eighteen'),63)
    for j in range(5):cough(w('lines','sick')+j*.3,-18,U(-.6,.6))
    a=A_('queue');crowd(a,x['wall'],-26);hum(a,x['wall'],-30,120);v=w('queue','goes');clack(v+.5,-11,240);chime(v+.3,-11);v=w('queue','seventeen');num(v,60);steps(v,x['wall']-.2,-20)
    a=A_('wall');z=x['homes'];horde(a-.2,z-.6,-20,4);fire(a,z,-26);v=w('wall','nineteen');num(v,70)
    for j in range(14):y_=v+.4+j*.24;air(y_,y_+.5,-21,700,4600,.03,.4,2.4,U(-.8,.8));clack(y_+.45,-18,300)
    lock(w('wall','nothing'),-9,220)
    a=A_('homes');z=x['market'];snowy(a,z,-29);v=w('homes','windows')
    for j in range(12):clack(v+j*.13,-16-j*.4,1900-j*80,U(-.7,.7));tine(84-j,v+j*.13,-28)
    gate_(w('homes','eighteen')-2,-13);steps(w('homes','eighteen')-1.6,z-.5,-18);num(w('homes','eighteen'),58)
    a=A_('market');z=x['chart'];crowd(a-.3,z-.3,-21);goat(a+1.2,-25,-.5);v=w('market','people')
    for j in range(8):link(v+j*.14,-19)
    v=w('market','stops');lock(v,-8,330);chime(v,-13)
    for i_,(q,o_) in enumerate((('thirty',0),('twenty',0),('nineteen',0))):v=w('chart',q,o_)-.1;swell(v,v+.6,-20);ticks(v,v+.7,12,-21);num(v+.7,[60,64,74][i_],-15)
    a=A_('argue');crowd(a-.3,x['gate']-.4,-21);cough(w('argue','sick'),-16,-.4);cough(w('argue','sit'),-18,.4);chime(w('argue','healthy'),-14)
    for j in range(4):shout(w('argue','while')+j*.3,-24,U(-.6,.6))
    a=A_('gate');z=x['guards'];snowy(a-.4,z-.3,-29);gate_(w('gate','opens')-.3,-9)
    for j,(v,k_) in enumerate(((w('gate','one'),1),(w('gate','one',1),1),(w('gate','three'),3),(w('gate','eight'),8))):
        num(v-.2,[67,65,62,56][j],-13);steps(v-.2,v+1,-18)
        for q in range(k_):groan(v+q*.12,-18-j,U(-.6,.6))
    drops(w('gate','eight'),-6);a=A_('guards')
    for j in range(4):cough(w('guards','falling')+j*.35,-17,U(-.6,.6))
    v=w('guards','eleven')-.5
    for j in range(9):thud(v+j*.08,-13,.4,100-j*5,45);tine(78-j*2,v+j*.08,-24)
    a=A_('storm');z=x['cross'];rain_(a-1.2,z+.6,-26);horde(a-.2,z-.3,-21,9)
    for v in(a+.1,w('storm','forty')+.5,A_('breach')+.1):thud(v,-5,3.2,48,20);air(v,v+2.6,-14,50,700,.05,2.2,1.1,.4)
    riser(a+.4,w('storm','twenty'),-13)
    for j,v in enumerate((w('storm','twenty'),w('storm','twenty',1),w('storm','forty'))):num(v,[66,64,58][j],-14)
    for j in range(26):y_=a+1.8+j*.27;air(y_,y_+.5,-22,700,4600,.03,.4,2.4,U(-.8,.8))
    v=w('breach','break');drops(v,-3)
    for j in range(14):clack(v+j*.07,-9-j*.5,300+60*(j%4),U(-.7,.7));thud(v+j*.09,-11,.4,110,50)
    for j in range(10):shout(v+.2+j*.3,-26,U(-.7,.7));groan(v+.3+j*.32,-21,U(-.7,.7))
    for j,q in enumerate((('three',1),('four',0),('six',0))):num(w('breach',*q),[62,60,56][j],-14)
    a=A_('cross');z=x['dark'];birds(a+.3,z-.6,-28);ticks(a+.2,w('cross','gold'),11,-18);num(w('cross','seventy'),67);v=w('cross','seventy',1);boom(v,-5,2.8)
    for j in range(8):ding(v+j*.07,67+(0,4,7,12,16,19,24,28)[j],-15)
    a=A_('dark');z=x['left'];hum(a-.4,w('dark','lights'),-24,120)
    for j in range(3):v=w('dark','lights')-.1+j*.45;clack(v,-7,900-200*j);t=tt(1.2);put(np.sin(ph(240*np.exp(-t*2.2)))*np.exp(-t*3),v,-12,'hall',(j-1)*.4)
    drops(w('dark','lights')+1.4,-6);crickets(w('dark','lights')+1,z,-33)
    a=A_('left');z=x['next'];horde(a-.3,z-.2,-22,5);num(w('left','nine'),65);v=w('left','hundred');ticks(v-.3,v+.8,20,-20);num(v+.8,58)
    v=w('next','lines')-.5
    for j in range(16):link(v+j*.11,-20)
    v=w('next','one');chime(v,-7);chime(v+.5,-12);riser(w('next','changed'),w('next','episode'),-12);v=w('next','episode');boom(v,-4,3);ding(v,74,-14);ding(v+.12,81,-16);chime(w('next','find'),-10);surf(v,D,-26)
A_=lambda k:LN[k]['a'];B_=lambda k:LN[k]['b']
fx()
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/dose2-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=12.5"),("V=1.3*vo","V=1.42*vo"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.15,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
a_="# voice activity from";assert a_ in B_;pass          # tails past the end ring on over the beginning
a_="f=int(.02*SR);m[-f:]*=np.linspace(1,0,f)[:,None]";assert a_ in B_;B_=B_.replace(a_,"f=int(.7*SR);m[-f:]*=np.linspace(1,0,f)[:,None]**1.5")
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
r_=lambda x,l:20*np.log10(np.sqrt((x[int(l['a']*SR):int(l['b']*SR)]**2).mean())+1e-9)
print('score minus effects dB:',' '.join(f"{l['id']}:{r_(duck(M,.20,.60)[:N] if len(M)==len(sp) else M,l)-r_(1.25*B['dry']+1.7*B['room']+1.3*B['hall'],l):.0f}" for l in J['lines']))
