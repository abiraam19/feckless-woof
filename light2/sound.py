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
    x,_=sf.read(f_);n_=min(len(x),N+PAD);B['mus'][:n_]+=x[:n_]*10**((g_+7.5)/20)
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
    zones=[(w('light','flashing')-.4,B_('light')+.4,-17),(w('signal','short')-.1,B_('signal')+1.6,-9),(w('dark','keep')-.3,B_('dark')+.8,-14),(w('fire','lights')-.1,B_('fire')+1.2,-12),(x['answer'],w('answer','light'),-20),(D-3,D,-24)]
    while i<len(LTK):
        if LTK[i]:
            j=i
            while j<len(LTK) and LTK[j]:j+=1
            v=i/60;d=(j-i)/60;g=max([z[2] for z in zones if z[0]<=v<=z[1]] or [-36]);t=tt(d+.35);put((np.sin(pi2*1046.5*t)+.45*np.sin(pi2*1568*t)+.2*np.sin(pi2*3136*t))*np.where(t<d,1,np.exp(-(t-d)*16))*np.minimum(1,t/.008),v,g,'hall',.25);clack(v,g-7,2600,.25);i=j
        i+=1
    crickets(0,x['works'],-33);surf(0,x['works']+.4,-24);surf(D-7,D+.5,-26);boom(.35,-12,2.6);v=w('light','three')
    for j in range(3):pop_(v+j*.12,-15,420+j*80)
    v=w('light','nobody');thud(v,-9,1.6,58,24)
    def hum(a,z,db,f=100):
        d=z-a;t=tt(d);put((np.sin(pi2*f*t)+.5*np.sin(pi2*2*f*t)+.25*np.sin(pi2*3*f*t))*(1+.1*np.sin(pi2*3.1*t))*env(d,min(.6,d/3),min(.6,d/3)),a,db,'dry')
    def tin(v,db,p=0):metal(v,.35,db,U(900,1700),.01,.002,p);clack(v,db-3,U(900,1500),p)
    # the Works
    a=A_('works');z=x['rules'];birds(a-.4,a+2,-30);crowd(a,a+2.4,-28);stream(w('works','dam')-.6,w('works','hospital'),-21);hum(w('works','power')-.3,z-.6,-31)
    for j,q in enumerate(('dam','power','clean','hospital')):v=w('works',q)-.1;thud(v,-9,1,78-j*6,32);ding(v,66+j*4,-19)
    clack(w('works','power')-.05,-9,260);v=w('works','soil')-.1;drops(v,-8);air(v,v+1.2,-18,120,900,.05,.9,1.4)
    # the clock starts
    a=A_('rules');z=x['shelf'];v=w('rules','same')
    ticks(v-.4,w('rules','clock'),34,-22);surf(w('rules','tides')-.6,w('rules','infected')+1,-18);horde(w('rules','infected')-.4,z-1.4,-23,4.);snowy(w('rules','tides')-.3,w('rules','infected')+1,-28)
    v=w('rules','clock')-.05;thud(v,-7,1.5,62,26);ding(v,79,-16)
    # the shelf
    a=A_('shelf');z=x['signal'];rain_(a-1.2,z+.3,-30);crowd(a,z-.4,-30);j=a+.3
    while j<z-.6:tin(j,-23-U(0,5),U(-.7,.7));j+=U(.14,.3)
    v=w('shelf','ninety');ticks(v-.15,v+.65,20,-20);ding(v+.7,81,-15);thud(v+.7,-10,1,70,30)
    # the lamp
    a=A_('signal');z=x['fish'];crickets(a,z,-33);surf(a,w('signal','nurse'),-24);v=w('signal','climbs')-.3;j=v
    while j<w('signal','short')-.4:metal(j,.3,-24,420,.03,.02,.2);thud(j,-20,.15,160,90);j+=.24
    for q,n_ in(('short',0),('long',0),('long',1)):v=w('signal',q,n_)+.18;clack(v,-8,1500);thud(v,-13,.6,90,40)
    # fishing
    a=A_('fish');z=x['dark'];surf(a-.8,z,-19);birds(a,z-1,-25);diesel(a-.4,z-.4,-25,.3,27);j=w('fish','fish')-.3
    while j<z-1:splash(j,.8,-17-U(0,4),U(-.6,.6));j+=U(.5,.9)
    v=w('fish','little');pop_(v,-13,560);ding(v+.6,76,-18)
    # the Farm goes dark
    a=A_('dark');z=x['greens'];rain_(a-1,z-.2,-31);crickets(a,w('dark','dark'),-33);v=w('dark','window')
    for j in range(12):clack(v+j*.11,-16-j*.5,1900-j*80,U(-.7,.7));tine(84-j,v+j*.11,-28)
    drops(v+1.5,-7);snowy(v+1.4,z-1,-30)
    # greens under lamps
    a=A_('greens');z=x['ration'];hum(a,z,-26);hum(w('greens','hang'),z,-31,200);stream(w('greens','lamps'),z,-24);v=w('greens','hang')-.25
    for j in range(5):lock(v+j*.16,-13,320+j*30,(j-2)*.3);zap(v+j*.16+.06,.12,-24);ding(v+j*.16,72+(0,4,7,12,16)[j],-20)
    v=w('greens','grow')-.4
    for j in range(16):y_=v+j*.09;tine(79+(0,2,4,7,9,12)[j%6],y_,-24);air(y_,y_+.12,-26,2500,7000,.01,.08,2,U(-.6,.6))
    ding(w('greens','grow')+.5,84,-15)
    # winter rations
    a=A_('ration');z=x['hold'];snowy(a-1.2,z-.4,-24);v=w('ration','twenty',1)-.1;thud(v,-6,2.2,54,22);t=tt(3);put(sum(g_*np.sin(pi2*f*t)*np.exp(-t*q) for f,g_,q in((130.8,1,1.1),(262,.5,1.6),(361,.35,2.4),(523,.2,3))),v,-13,'hall')
    j=a+1
    while j<v:tin(j,-26,U(-.6,.6));j+=U(.22,.4)
    v=w('ration','cut');metal(v,.7,-13,1700,.01,.002);air(v-.12,v+.12,-15,1500,8000,.02,.1,2);tin(v+.35,-17)
    # two hundred
    a=A_('hold');z=x['boat'];v=w('hold','hundred',1)-.1;boom(v,-8,2.4);crowd(v,z-.3,-18)
    for j in range(8):shout(v+.1+j*.14,-24,U(-.7,.7));clap(v+.2+j*.13,-21,U(-.6,.6))
    ding(v,72,-15);ding(v+.14,76,-16)
    # fog and oars
    a=A_('boat');z=x['fire'];t=tt(2.8)
    for q in(a-.5,w('boat','box')+1.2):put(sum(g*np.sin(pi2*f*t+.3*np.sin(pi2*f*t)) for f,g in((73.4,1),(110,.7),(146.8,.4)))*env(2.8,.4,1.),q,-18,'hall',-.3)
    surf(a-1,z+4,-20)
    for j in range(4):thud(w('boat','loads')-.3+j*.24,-14,.35,130,70,);clack(w('boat','loads')-.3+j*.24,-20,300)
    j=w('boat','rows')-.4
    while j<z+.4:splash(j,.75,-17,.2);metal(j+.12,.3,-24,180,.05,.05);j+=.95
    for q in('we','have','medicine'):v=w('boat',q)-.05;thud(v,-10,1,72,30);ding(v,{'we':69,'have':74,'medicine':78}[q],-15)
    # fire arrows, the swim, the lamp
    a=A_('fire');z=x['hunger'];v=w('fire','boat')-.4
    for j in range(20):y_=v-.35+j*.05;air(y_,y_+.7,-19,600,4200,.05,.55,2.4,U(-.8,.8))
    for j in range(6):shout(a+.1+j*.2,-23,U(-.7,.7))
    drops(v+1.0,-5);air(v+.9,v+3.2,-11,90,1800,.08,1.8,1.4,.6);fire(v+.9,w('fire','home')+.3,-17);v=w('fire','swims')-.5;splash(v,1.6,-10,.2);bubbles(v,v+1.6,-19,14);j=v+.7
    while j<w('fire','night')+.2:splash(j,.45,-20,.3);j+=.48
    v=w('fire','lights');clack(v-.08,-11,1400);boom(v,-10,2.6);ding(v,79,-15);ding(v+.12,86,-17)
    # hunger
    a=A_('hunger');z=x['answer'];birds(a-.6,a+1,-31);v=w('hunger','empty');thud(v,-8,1.8,56,24);metal(v,1.2,-22,300,.02,.004);snowy(v,w('hunger','right'),-30);v=w('hunger','takes')
    for j in range(13):thud(v+j*.13,-14-j*.3,.8,76-j*2,34);tine(74-j,v+j*.13,-27)
    v=w('hunger','twenty')-.05;drops(v,-8);crickets(w('hunger','right')-.3,z,-32)
    for j in range(3):goat(w('hunger','farm')+j*.5,-25,U(-.6,.6))
    ding(w('hunger','full'),76,-18)
    # the answer: the Farm's lamp, one octave of warmth below ours
    a=A_('answer');z=x['shared'];crickets(a,z,-33);surf(a,z,-25);v=w('answer','light')+.1;MF=[(0,1),(2,5),(6,9),(12,13),(20,21),(22,23),(24,25),(26,27),(30,31),(32,35),(38,39),(40,41),(42,43),(44,47),(50,51),(58,59),(60,61),(62,65),(66,67),(70,73),(74,77),(78,81),(84,87),(88,91),(92,95),(98,101),(102,103),(104,105)]
    boom(v,-8,2.8);ding(v,72,-14)
    for r_ in range(2):
        for p_,q_ in MF:
            y_=v+(p_+114*r_)*.17;d=(q_-p_)*.17
            if y_>D-3:break
            t=tt(d+.3);put((np.sin(pi2*784*t)+.4*np.sin(pi2*1175*t))*np.where(t<d,1,np.exp(-(t-d)*16))*np.minimum(1,t/.008),y_,-15 if y_<w('answer','we') else -24,'hall',-.25)
    crowd(w('answer','somebody')-.2,z-.4,-22);v=w('answer','we')-.05;boom(v,-5,3)
    for j in range(8):ding(v+j*.07,67+(0,4,7,12,16,19,24,28)[j],-16)
    # the year again
    a=A_('shared');z=x['end'];ticks(a-.1,w('shared','apart')-.2,40,-22);surf(a,z,-26);riser(w('shared','night'),w('shared','apart')-.1,-17);v=w('shared','night');ding(v,79,-16);ding(v+.2,83,-17)
    v=w('shared','ninety')-.1;thud(v,-7,1.6,56,24);ding(v,62,-16);v=w('shared','one',1);ticks(v-.2,v+.9,24,-20);boom(v+.95,-5,3)
    for j in range(8):ding(v+.95+j*.06,69+(0,4,7,12,16,19,24,28)[j],-16)
    # a thousand runs, a causeway
    a=A_('end');ticks(a,w('end','single'),60,-24);ding(w('end','single'),84,-15);v=w('end','all')-.4;hammer(v,v+1.9,-15);crowd(v,v+2.6,-21);v=w('end','one');ding(v,79,-15);crickets(v+.8,D,-34)
A_=lambda k:LN[k]['a'];B_=lambda k:LN[k]['b']
fx()
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/lt2-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=12.5"),("V=1.3*vo","V=1.42*vo"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.15,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
a_="# voice activity from";assert a_ in B_;B_=B_.replace(a_,"for z_ in(X,M):z_[:PAD]+=z_[N:N+PAD];z_[N:]=z_[:PAD]\n"+a_)          # tails past the end ring on over the beginning
a_="f=int(.02*SR);m[-f:]*=np.linspace(1,0,f)[:,None]";assert a_ in B_;B_=B_.replace(a_,"")
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
r_=lambda x,l:20*np.log10(np.sqrt((x[int(l['a']*SR):int(l['b']*SR)]**2).mean())+1e-9)
print('score minus effects dB:',' '.join(f"{l['id']}:{r_(duck(M,.20,.60)[:N] if len(M)==len(sp) else M,l)-r_(1.25*B['dry']+1.7*B['room']+1.3*B['hall'],l):.0f}" for l in J['lines']))
