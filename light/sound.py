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
    CAM=json.load(open(H+'/out/cam.json'));hh=np.array([c[0] for c in CAM]);vz=np.array([c[1] for c in CAM]);vp=np.array([c[2] for c in CAM]);nf=len(CAM);alt=hh*2.45
    up=lambda v:np.interp(np.arange(N)/SR,np.arange(nf)/30,v)
    # the camera itself: a rush of air that follows every zoom and swing, and a deep whoosh through every cloud layer
    sp_=np.clip(np.abs(vz)/2.2+np.clip(vp,0,3)/5,0,1);sp_=np.maximum(0,uniform_filter1d(sp_,5));n_=rg.normal(size=N+SR)
    lo=flt(n_[:N],'band',[90,600]);hi=flt(rg.normal(size=N),'band',[700,5200]);wb=(lo*1.2*up(sp_)**1.3+hi*.45*up(np.clip(np.abs(vz)/2.6,0,1))**1.8)
    put(np.stack([wb*(1+.3*np.sin(np.arange(N)/SR*2.1)),wb*(1-.3*np.sin(np.arange(N)/SR*2.1))],1),0,-15,'dry')
    band=np.exp(-((alt-190)/75)**2)*np.clip(np.abs(vz)-.25,0,3);i=1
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
    near=np.interp(np.arange(len(LTK))/60,np.arange(nf)/30,np.clip((150-hh)/110,0,1));i=0
    zones=[(w('light','light')-.2,B_('light')+.6,-17),(w('tower','top'),A_('vote')-.6,-13),(x['code'],A_('msg')-.2,-14),(w('msg','ever'),D,-22)]
    while i<len(LTK):
        if LTK[i]:
            j=i
            while j<len(LTK) and LTK[j]:j+=1
            v=i/60;d=(j-i)/60;g=max([z[2] for z in zones if z[0]<=v<=z[1]] or [-36]);t=tt(d+.35);put((np.sin(pi2*1046.5*t)+.45*np.sin(pi2*1568*t)+.2*np.sin(pi2*3136*t))*np.where(t<d,1,np.exp(-(t-d)*16))*np.minimum(1,t/.008),v,g,'hall',.25);clack(v,g-7,2600,.25);i=j
        i+=1
    crickets(0,x['farm'],-33);surf(0,x['farm']+.4,-24);surf(D-7,D+.5,-26);boom(.35,-12,2.6)
    # the farm
    a=A_('farm');birds(a+.4,x['rules']-1.5,-31);v=w('farm','goats')
    for j in range(5):goat(v-.1+j*.35,-19-j,U(-.7,.7))
    crowd(a+1,a+4,-28)
    for q in('fields','goats','five'):pop_(w('farm',q)-.1,-14,520);ding(w('farm',q)-.1,79,-22)
    for j,q in enumerate(('clean','power','medicine')):v=w('farm',q)-.1;thud(v,-9,1,78-j*8,32);ding(v,66-j*3,-20)
    # rules
    a=A_('rules');surf(a,x['water'],-22);crickets(a,x['water'],-34)
    for j,q in enumerate(('year','meal','fever')):v=w('rules',q)-.1;pop_(v,-13,480+j*90);ding(v,74+j*3,-20)
    v=w('rules','infected')-.3;drops(v,-10);horde(v,x['water']-.7,-20,4.5)
    # water
    a=A_('water');crowd(a,a+3,-27);v=w('water','well');bubbles(v-.3,v+1.4,-20,12);thud(v,-9,1.3,64,28);v=w('water','fifteen')
    for j in range(5):cough(v-.4+j*.55,-15-j%2*3,U(-.6,.6))
    ticks(v-.4,v+.4,15,-23);ding(v+.4,63,-17);rain_(w('water','catch')-1,B_('water')+.6,-24)
    for j,q in enumerate(('push','sand','charcoal')):v=w('water',q);air(v-.1,v+.6,-17,1200-j*300,6000-j*1500,.05,.4,2,.4*(j-1));pop_(v,-14,500+j*120);ding(v,76+j*4,-20)
    stream(w('water','charcoal'),x['wind']+.6,-22)
    # wind
    a=A_('wind');z=x['tide'];snowy(a-1,w('wind','fridge')+.4,-24);v=w('wind','windmill')-.5;hammer(v,v+1.1,-16);j=v+.6
    while j<w('wind','fridge')+.6:t=tt(1.0);put(nz(1.0,90,700)*np.sin(np.pi*t/1.0)**2,j,-14,'dry',.4*np.sin(j*3));metal(j+.5,.5,-26,240,.06,.05);j+=.87
    stream(w('wind','pumping')-.2,w('wind','fridge')+.4,-24);v=w('wind','smokehouse')-.5;hammer(v,v+.9,-16);fire(v+.5,z,-21)
    # the big tide
    a=A_('tide');z=x['tower'];rain_(a-1,z+.4,-26);surf(a-.6,z,-13);v=w('tide','moon')-.4;t=tt(3);put(np.sin(ph(220+110*t/3))*env(3,1.2,1.2),v,-21,'hall');ding(v+.3,74,-17);riser(w('tide','sea')-1.2,w('tide','infected')-.2,-15);v=w('tide','infected')-.2;drops(v,-6);horde(v-.3,z-.4,-15,9)
    for j in range(7):bell(v+.2+j*.4,-20)
    for j in range(9):shout(v+.4+j*.27,-25,U(-.7,.7));splash(v-.8+j*.3,.7,-19,U(-.7,.7))
    # fence and tower
    a=A_('tower');z=x['vote'];crickets(a,z,-33);hammer(a-.2,w('tower','watchtower')+.7,-14)
    for j in range(22):thud(a+.1+j*.075,-15,.3,115,55)
    v=w('tower','watchtower');thud(v+.4,-8,1.4,66,28);surf(w('tower','top')+.4,z,-22)
    # the vote
    a=A_('vote');crowd(a-.4,w('vote','every')-.1,-17);v=w('vote','answer');ding(v,79,-18);pop_(v,-13,600);v=w('vote','trap');thud(v,-7,1.4,60,26);v=w('vote','vote')
    for j in range(7):clap(v+j*.13,-18,U(-.6,.6))
    v=w('vote','every')
    for j in range(14):clack(v+j*.09,-15-j*.4,2000-j*60,U(-.7,.7));tine(84-j,v+j*.09,-28)
    thud(v+1.3,-7,2.2,54,20);crickets(v+1,x['winter'],-31)
    # winter
    a=A_('winter');z=x['boat'];snowy(a-1.2,z-.6,-17);v=w('winter','tanks')
    for j in range(10):y_=v+j*.13;clack(y_,-17-U(0,6),U(900,3200),U(-.7,.7));metal(y_,.8,-20,U(600,1600),-.1,.002,U(-.6,.6))
    for j in range(6):cough(w('winter','cough')-.2+j*.62,-16-j,U(-.7,.7))
    v=w('winter','thirty')-.05
    for j in range(10):thud(v+j*.1,-10-j*.4,.9,80-j*2,34);ding(v+j*.1,70-j,-24)
    # the boat
    a=A_('boat');z=x['box'];t=tt(2.6)
    for q in(a-.4,a+3.4):put(sum(g*np.sin(pi2*f*t+.3*np.sin(pi2*f*t)) for f,g in((73.4,1),(110,.7),(146.8,.4)))*env(2.6,.4,.9),q,-17,'hall',-.3)       # a foghorn
    surf(a-1,z+4,-19);j=a+.6
    while j<w('boat','fire')-.2:splash(j,.7,-19,.2);metal(j+.12,.3,-25,180,.05,.05);j+=.95
    v=w('boat','straight');riser(v-.6,w('boat','fire')-.1,-13)
    for j in range(8):bell(v+j*.32,-18)
    v=w('boat','fire')-.35
    for j in range(24):y_=v+j*.05;air(y_,y_+.7,-19,600,4200,.05,.55,2.4,U(-.8,.8))
    drops(v+1.0,-4);air(v+.9,v+3.2,-10,90,1800,.08,1.8,1.4,.6);fire(v+.9,x['spring']-3,-12);crowd(v,z-.4,-20)
    # the boxes
    v=w('box','jumps');splash(v+.35,1.8,-8,.2);bubbles(v+.4,v+2.4,-19,16);j=v+1
    while j<w('box','boxes'):splash(j,.4,-20-(j-v)*2,.3);j+=.5
    v=w('box','white')
    for j in range(4):thud(v+j*.25,-17,.4,150,90);ding(v+j*.25,81-j*4,-21);splash(v+j*.25,.4,-23,.4*(j-1.5))
    # spring
    a=A_('spring');z=x['book'];birds(a-1,z-.6,-26);stream(a-1,a+2,-27)
    for j in range(9):ding(a-.5+j*.10,67+(0,4,7,12,16,19,24,28,31)[j],-24)
    v=w('spring','thirty')-.05;thud(v,-8,1.8,58,24);ding(v,74,-17)
    # the book
    a=A_('book');z=x['code'];crickets(a-.6,z,-32);fire(a,z,-30)
    for j in range(5):v=w('book','last')-1.3+j*.28;air(v,v+.24,-19,900,5200,.03,.15,2,.2);clack(v+.2,-26,1200)
    for j in range(10):pop_(w('book','last')+j*.13,-22,700+j*60);tine(79+(0,4,7,12,16)[j%5],w('book','last')+j*.13,-28)
    # the message
    a=A_('code');crickets(a,x['msg'],-33);surf(a+1,x['msg'],-26);j=a+.6
    while j<x['msg']:air(j,j+.13,-26,2400,8000,.02,.05,2,.1);j+=U(.2,.45)
    riser(x['msg']-2.6,x['msg']+.3,-16);v=w('msg','we')-.05;boom(v,-5,3)
    for j in range(8):ding(v+j*.07,67+(0,4,7,12,16,19,24,28)[j],-16)
    v=w('msg','medicine',1)-.3;drops(v,-9);ding(v,79,-16)
    v=w('end','twenty')-.05;thud(v,-6,2.2,54,22);ding(v,67,-15);v=w('end','fifty');thud(v,-6,2.4,50,20);ding(v,63,-15)
A_=lambda k:LN[k]['a'];B_=lambda k:LN[k]['b']
fx()
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/lt1-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=12.5"),("V=1.3*vo","V=1.42*vo"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.15,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
a_="# voice activity from";assert a_ in B_;B_=B_.replace(a_,"for z_ in(X,M):z_[:PAD]+=z_[N:N+PAD];z_[N:]=z_[:PAD]\n"+a_)          # tails past the end ring on over the beginning
a_="f=int(.02*SR);m[-f:]*=np.linspace(1,0,f)[:,None]";assert a_ in B_;B_=B_.replace(a_,"")
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
r_=lambda x,l:20*np.log10(np.sqrt((x[int(l['a']*SR):int(l['b']*SR)]**2).mean())+1e-9)
print('score minus effects dB:',' '.join(f"{l['id']}:{r_(duck(M,.20,.60)[:N] if len(M)==len(sp) else M,l)-r_(1.25*B['dry']+1.7*B['room']+1.3*B['hall'],l):.0f}" for l in J['lines']))
