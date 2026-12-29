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
    x=C_
    def snowy(a,z,db):d=z-a;put(st(lambda:nz(d,260,1500)*(.55+.45*uniform_filter1d(wob(d,0,1,1.1),16000)))*env(d,min(1.2,d/3),min(1,d/3))[:,None],a,db,'dry');t=tt(d);put(np.sin(ph(560+110*np.sin(pi2*.21*t)))*env(d,min(1.5,d/3),min(1.2,d/3)),a,db-13,'hall',.3)
    def count_(v,k,d,base=69,up=0,db=-13):
        for j in range(k):thud(v+j*d,db,.7,90,38);ding(v+j*d,base+(j if up else -j)%24,db-12)
    def drops(v,db=-12):boom(v,db+3,2.6);thud(v,db,1.8,60,24)
    # winter: the wind blows straight through the join
    snowy(0,A_('recap')-.3,-24);drops(w('winter','winter')-.1,-10);crowd(1.8,A_('recap')-.6,-27);v=w('winter','food')-.6;ticks(v,v+1,24,-23);thud(v+1,-10,1.2,70,30)
    # recap
    a=A_('recap');z=x['count'];t=tt(.9);put(np.sin(ph(300+900*t/.9))*np.sin(pi2*14*t)*env(.9,.05,.2),a-.5,-17,'hall');birds(a+.4,a+4,-29);c=w('recap','built')-.3;hammer(c,c+1.4,-15)
    for j in range(12):thud(c+j*.12,-15,.3,120,55)
    c=w('recap','kept')-.2;diesel(c-.2,c+2,-18,.3,36);ding(w('recap','wall')-.2,79,-19);ding(c,84,-19);horde(w('recap','infected')-.5,z-.5,-18,6)
    # count
    a=A_('count');snowy(a-1,x['ice'],-28)
    for q,m in(('ninety',74),('seventy',70)):v=w('count',q)-.1;drops(v,-11);ding(v,m,-15);ding(v+.1,m+7,-17)
    diesel(w('count','road')-.6,x['ice'],-24,.3,28);fire(w('count','road')-.6,x['ice'],-25)
    # ice
    a=A_('ice');v=w('ice','freezes')-.3;stream(a-1.4,v+1.2,-20);snowy(a,x['cough'],-26)
    for j in range(14):y_=v+j*.16+U(0,.1);clack(y_,-17-U(0,6),U(900,3200),U(-.7,.7));metal(y_,.9,-19,U(500,1500),-.1,.002,U(-.6,.6))
    t=tt(2.2);put(np.sin(ph(900*np.exp(-t*1.2)+90))*env(2.2,.02,.9),v+.3,-17,'hall');horde(w('ice','now')-.9,x['cough']-.3,-22,6);riser(w('ice','now')-.6,w('ice','walk'),-19)
    # cough
    a=A_('cough');z=x['buses'];snowy(a-1,z,-25);fire(a,z-.8,-29)
    for q in(w('cough','coughing')-.35,w('cough','coughing')+.55,w('cough','stop')+.1):
        for j in range(2):t=tt(.22);put(flt(nz(.22,200,2600)*np.exp(-t*16),'band',[300,1800]),q+j*.27,-11,'room',.1);thud(q+j*.27,-19,.15,210,140)
    j=a
    while j<z-1:thud(j,-17,.35,62,38);thud(j+.24,-20,.3,56,34);j+=.92
    v=w('cough','two',1)-.1;bell(v,-15,392);bell(v+.6,-17,330)
    # buses
    a=A_('buses');z=x['empty'];snowy(a-1,z,-21);horde(a-.4,z-.7,-18,8);drops(w('buses','infected')-.2,-11)
    for j in range(8):shout(w('buses','find')+j*.27,-25,U(-.7,.7));metal(w('buses','find')+.15+j*.25,.5,-20,U(200,420),.02,.01,U(-.6,.6))
    diesel(w('buses','person'),z,-19,0,36);v=w('buses','one')-.15;thud(v,-7,1.2,80,34);ding(v,60,-18)
    # empty
    a=A_('empty');z=x['drive'];v=w('empty','cut')-.2
    for j in range(12):metal(v+j*.11,.35,-23,2100+j*130,0,.002,.6*np.sin(j))
    v=w('empty','two')-.5;q=w('empty','forty')-.35;ticks(v,q,34,-20)
    for j in range(8):thud(v+(q-v)*j/8,-17,.3,110,60)
    thud(q+.2,-5,2.4,52,20);bell(q+.2,-17,262);v=w('empty','starve');thud(v-.2,-9,2.2,48,20);air(v-1.5,z,-24,200,900,1,.8,2,.6)
    # drive
    a=A_('drive');z=x['spring'];diesel(a-.3,w('drive','two',1)-.4,-19,-.2,37);snowy(a,z,-29)
    for j in range(6):pen_=a+.8+j*.5;t=tt(.3);put(nz(.3,1800,7000)*(.5+.5*np.sin(pi2*19*t))*env(.3,.02,.05),pen_,-24,'room',.5*(-1)**j)
    v=w('drive','one')-.15;ticks(v-.9,v,10,-20);thud(v,-7,1.5,64,28);v=w('drive','two',1)-.2
    for j in range(9):clack(v+j*.24,-22-j*.6,U(260,420),.5*(-1)**j)
    horde(v+1.4,z-1.2,-23,4);v=w('drive','come')-.3;thud(v,-6,2,56,22);ding(v,58,-18);ding(v+.3,55,-20)
    # spring
    a=A_('spring');z=x['horde'];birds(a-.8,z-1.2,-26);stream(a-.8,a+4,-23)
    for j in range(20):pop_(a-.4+j*.13+U(0,.05),-23,900+U(0,900),U(-.6,.6))
    for j in range(9):ding(a-.3+j*.10,67+(0,4,7,12,16,19,24,28,31)[j],-23)
    j=w('spring','plant')-.3
    while j<z-1.4:thud(j,-20,.25,140,60);j+=U(.28,.5)
    v=w('spring','hundred')-.3;ticks(v,v+1.1,26,-23);v=w('spring','year')-.1;thud(v,-7,1.5,64,28);clack(v,-13,700)
    # the wall, again
    a=A_('horde');z=x['road']
    for j in range(7):bell(a-1.0+j*.42,-18)
    rain_(a-1.4,z+4.4,-24);v=w('horde','hit')-.1;horde(a-1.4,z-.6,-21,13);boom(v,-5,3)
    for q in(a+.5,v+2.2):t=tt(2.4);put(nz(2.4,28,700)*np.exp(-t*1.6),q,-12,'hall',.3)
    for j in range(14):thud(v+j*.23+U(0,.08),-13-U(0,4),.7,85,34);metal(v+j*.23,.4,-24,150,.03,.02,U(-.6,.6))
    for j in range(16):y_=v-.1+j*.2;air(y_,y_+.45,-21,700,5200,.05,.35,2.4,U(-.8,.8))
    v=w('horde','hold')-.2;thud(v,-4,2.2,58,22);ding(v,79,-15);ding(v+.12,86,-17);crowd(v+.2,z-.8,-20)
    # mud
    a=A_('road');z=x['hide'];horde(a-.4,w('road','gone')+.6,-22,9)
    j=a
    while j<w('road','sixteen'):diesel(j,j+.7,-17,.2*(-1)**int(j*2),52);air(j,j+.6,-22,300,2400,.05,.3,2,.3);j+=.85
    for j in range(8):shout(a+.8+j*.3,-26,U(-.7,.7))
    v=w('road','sixteen')-.2
    for j in range(16):thud(v+j*.10,-12-j*.25,.7,86-j*2,36);ding(v+j*.10,69-j,-25)
    # the count goes dark
    a=A_('hide');z=x['final'];v=w('hide','count')-.1;air(v-.1,v+.4,-14,500,5000,.03,.2,2,.5);lock(v+.15,-10,300);birds(a+1.6,w('hide','walls'),-30);v=w('hide','finding')
    for j in range(5):thud(v+j*.3,-16,.3,120,60);clack(v+j*.3,-19,500)
    j=a;d_=.5
    while j<z+.6:clack(j,-18,1900 if int(j*4)%2 else 1500,.2);j+=d_;d_=max(.09,d_*.955)
    riser(z-2.4,A_('final')-.1,-13)
    # the count
    a=A_('final');v=w('final','thirty')-.1;boom(a-.5,-9,2.0)
    for j in range(37):blip(v+j*.021,-23,700+j*24,.4*np.sin(j))
    thud(v+.8,-4,2.2,58,22);ding(v+.8,79,-14);ding(v+.9,84,-16);v=w('final','fifty')-.7
    for j in range(50):blip(v+j*.018,-23,600+j*26,.4*np.sin(j))
    thud(v+.92,-2,2.6,54,20);boom(v+.92,-7,3)
    for j in range(6):ding(v+.92+j*.08,67+(0,4,7,12,16,19)[j],-16)
    crowd(v+1.0,x['runs']+.2,-22)
    for j in range(46):clap(v+1.05+U(0,x['runs']-v-1.2),-32+U(-5,2),U(-.8,.8))
    # a thousand runs
    a=x['runs']+.65;v=w('runs','six')-.2
    for j in range(46):clack(a+(v-a)*j/46,-22,900+j*30,.7*np.sin(j));tine(72+(j*7%24),a+(v-a)*j/46,-32)
    ding(w('runs','nine')-.1,81,-17);v=w('runs','end')-.3;q=w('runs','twenty')-.1
    for j in range(40):clack(v+(q-v)*j/40,-20,2200-j*30,.7*np.sin(j*2));tine(96-(j*5%26),v+(q-v)*j/40,-31)
    boom(q,-9,2.4);ding(q,74,-16)
    # why
    a=A_('why');fire(a,x['end'],-30);birds(a,x['end'],-33);v=w('why','four')-.4
    for j in range(4):thud(v+j*.15,-10,.7,88,36);ding(v+j*.15,66,-22)
    v=w('why','hunger')-.2
    for j in range(41):tine(84+(j*5%12),v+j*.032,-24);pop_(v+j*.032,-25,700+j*12)
    thud(v+1.35,-6,2.2,54,22)
    # food first, and round to winter again
    a=A_('end');v=w('end','log');thud(v,-13,.6,110,50);v=w('end','fill')-.2
    for j in range(12):thud(v+j*.17,-13,.35,105,52);pop_(v+j*.17,-20,300)
    metal(v,1.2,-20,140,.05,.1);ding(w('end','barn'),79,-19);crickets(w('end','know')-.6,D-1.2,-35);snowy(D-2.6,D+1.2,-25);riser(w('end','coming')-1.4,D-.02,-18)
A_=lambda k:LN[k]['a'];B_=lambda k:LN[k]['b']
fx()
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/i2-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=12.5"),("V=1.3*vo","V=1.42*vo"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.15,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
a_="# voice activity from";assert a_ in B_;B_=B_.replace(a_,"for z_ in(X,M):z_[:PAD]+=z_[N:N+PAD];z_[N:]=z_[:PAD]\n"+a_)          # tails past the end ring on over the beginning
a_="f=int(.02*SR);m[-f:]*=np.linspace(1,0,f)[:,None]";assert a_ in B_;B_=B_.replace(a_,"")
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
r_=lambda x,l:20*np.log10(np.sqrt((x[int(l['a']*SR):int(l['b']*SR)]**2).mean())+1e-9)
print('score minus effects dB:',' '.join(f"{l['id']}:{r_(duck(M,.20,.60)[:N] if len(M)==len(sp) else M,l)-r_(1.25*B['dry']+1.7*B['room']+1.3*B['hall'],l):.0f}" for l in J['lines']))
