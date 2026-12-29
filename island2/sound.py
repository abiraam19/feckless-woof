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
    sp_=np.clip(np.abs(vz)/2.2+np.clip(vp,0,3)/5,0,1);sp_=uniform_filter1d(sp_,5);n_=rg.normal(size=N+SR)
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
    # the join: gulls, sea and high wind on both sides
    stream(0,3,-30);birds(1.6,x['split']+4,-31);thud(w('one','one')-.15,-6,2.2,58,22);boom(.42,-11,2.4);crowd(1.9,4.0,-24);u_=w('one','only')+.5;metal(u_,2.4,-12,64,.08,.4);thud(u_+.15,-7,2,55,22);splash(u_+.5,1.6,-14)
    # two sides
    c=w('split','build')-.2;crowd(x['split'],x['rules'],-22);hammer(c,c+.8,-17);c=w('split','keep')-.2;diesel(c,c+1.6,-18,.3,36);c=w('split','so')-.2;whoosh(c,-15,1);c=w('split','one')-.3
    for j in range(2):thud(c+j*.25,-8,1.2,80,34);ding(c+j*.25,79+j*5,-19)
    ticks(c,c+1.2,24,-27)
    # rules and the first night
    x_=x['rules']
    for q,m in(('food',74),('water',79),('wounds',70)):v=w('rules',q)-.15;pop_(v,-13,500);ding(v,m,-19)
    v=w('rules','infected')-.3;boom(v,-9,2.6);groan(v+.2,-13,.4);groan(v+.7,-15,-.5);v=w('rules','four')-.3;crickets(v-1.5,x['water']-.6,-34);stream(v-.6,x['water']-.8,-24);horde(v-.4,x['water']-.9,-17,4.5);ticks(v,v+.9,22,-25)
    # water
    a=A_('water');rain_(a-1.2,B_('water')-.3,-22);metal(a+.7,1.2,-19,420,.03,.02);v=w('water','three',0)-.2;ticks(v,v+1.0,26,-24);pop_(v+1.05,-12,700);v=w('water','catch')-.2
    for j in range(16):tine(88+(j*5%12),v+j*.12,-29);pop_(v+j*.12+.04,-25,900+j*50)
    v=w('water','wheels')-.3;stream(v+.2,x['wall'],-23);fire(v+.5,x['wall'],-23);bubbles(w('water','boil')-.4,x['wall'],-22,16)
    # wall
    a=A_('wall');z=x['bus'];v=w('wall','trench')-.3;air(a+.2,v+1.5,-21,200,1500,.2,.3,2,.4);hammer(w('wall','ring')-.6,B_('wall')+.4,-13)
    for j in range(20):thud(w('wall','ring')-.3+j*.09,-13-j*.2,.35,120-j*2,55);clack(w('wall','ring')-.3+j*.09,-19,400+j*30,.7*np.sin(j))
    v=w('wall','twice');ding(v,81,-18);thud(v,-9,1.2,72,32)
    # buses
    a=A_('bus');z=x['raid'];v=w('bus','steel')
    j=a-.4
    while j<v+1.2:d=U(.15,.4);q=tt(d);put(nz(d,1800,9000)*(rg.random(len(q)//240+2)>.45).repeat(240)[:len(q)]*env(d,.01,.04),j,-20,'room',U(-.6,.6));j+=d+U(.1,.4)
    metal(v,.9,-14,300,.02,.01);metal(v+.3,.9,-16,380,.02,.01);diesel(v+.8,z-.4,-19,-.2,34);diesel(v+1.0,z-.2,-21,.3,39);crickets(w('bus','never'),z-1.4,-35)
    # raid
    a=A_('raid');z=x['farm'];diesel(a-1.4,a+.6,-18,0,33);v=w('raid','wrong')-.2;boom(v,-7,2.6);horde(v-.6,z-.8,-18,8)
    for j in range(9):shout(v+.3+j*.24,-24,U(-.7,.7))
    v=w('raid','four')-.1
    for j in range(4):thud(v+j*.25,-7,1.0,90,38);ding(v+j*.25,62-j*2,-19)
    # farm
    a=A_('farm');z=x['hunger'];birds(a-.6,z-1,-28);j=a
    while j<z-1.4:thud(j,-19,.25,140,60);air(j,j+.2,-25,500,3000,.02,.12,2,U(-.5,.5));j+=U(.28,.5)
    v=w('farm','more')-.2;ticks(v,v+1,26,-24);ding(v+1,79,-18);v=w('farm','food')-.3;ticks(v,v+.7,12,-23);thud(v+.75,-8,1.4,66,28)
    # hunger, then harvest
    a=A_('hunger');h_=w('hunger','comes');ticks(a-1.0,a-.2,30,-22);rain_(a-.8,h_-.8,-27);air(a,h_-.5,-26,90,500,.5,.4,1.3,.6);v=w('hunger','one',1)-.05
    for j in range(3):thud(v+j*.9,-9,1.0,56,30);thud(v+j*.9+.22,-12,.8,52,28)
    boom(h_-.1,-10,2.4);birds(h_,x['power'],-27);crowd(h_+.1,x['power']-.8,-19)
    for j in range(12):ding(h_+.1+j*.09,67+(0,4,7,12,16,19,24)[j%7],-23);pop_(h_+.15+j*.12,-19,420+j*45)
    # power
    a=A_('power');z=x['horde'];stream(a-.2,w('power','noise')+.3,-19);j=a+.1
    while j<w('power','noise')+1.5:metal(j,.5,-21,150,.05,.05,.2);thud(j+.1,-20,.3,110,60);j+=.55
    v=w('power','light')-.3
    for j in range(8):tine(76+(0,4,7,12)[j%4]+12*(j//4),v+j*.09,-23);clack(v+j*.09,-24,2100,.6*np.sin(j))
    v=w('power','makes')+.1
    for j in range(5):t=tt(1.6);put(np.sin(ph(210-60*t/1.6))*np.exp(-t*2.4),v+j*.45,-15,'hall');metal(v+j*.45,.8,-20,130,.03,.05)
    v=w('power','infected')-.2;horde(v,z,-20,5);riser(v+.5,z,-17)
    # the wall at night
    a=A_('horde');z=x['river']
    for j in range(7):bell(a-1.0+j*.42,-17)
    crickets(a-1.5,a+.6,-33);v=w('horde','hit')-.1;horde(a-1.4,z-.6,-17,13);boom(v,-5,3)
    for j in range(16):thud(v+j*.21+U(0,.08),-13-U(0,4),.7,85,34);metal(v+j*.21,.4,-22,150,.03,.02,U(-.6,.6))
    for j in range(20):y_=v-.2+j*.17;air(y_,y_+.45,-19,700,5200,.05,.35,2.4,U(-.8,.8));shout(y_+.05,-28,U(-.8,.8)) if j%2 else None
    v=w('horde','holds')-.05;thud(v,-4,2,58,22);ding(v,79,-15);ding(v+.12,86,-17);crowd(v+.2,z-.8,-17)
    # the river
    a=A_('river');z=x['snow'];stream(a-1,z-1,-19);diesel(a-.8,a+4.2,-19,-.2,38);diesel(a-.6,a+4.6,-21,.2,43);v=w('river','fourteen')-.3;horde(a-.6,z-.8,-18,13);boom(v,-7,2.8);crowd(a-.4,z-1.2,-22)
    for j in range(16):shout(v+j*.27,-25,U(-.8,.8))
    v=w('river','eleven')-.05
    for j in range(11):thud(v+j*.13,-10-j*.3,.8,88-j*3,36);ding(v+j*.13,69-j,-24)
    # snow and the count
    a=A_('snow');z=x['runs'];air(a-1.6,z,-19,300,1600,1.2,.8,2.6,.8);t=tt(4.0);put(np.sin(ph(640+90*np.sin(pi2*.23*t)))*env(4.0,1.5,1.5),a-.8,-31,'hall')
    for j in range(14):tine(86+(0,3,7,10,12)[j%5],a+.4+j*.31,-30)
    for q,m in(('seventy',70),('ninety',74)):v=w('snow',q)-.1;riser(v-1.0,v,-20);boom(v,-7,2.6);ding(v,m,-15);ding(v+.1,m+7,-17);fire(v+.2,v+2.2,-25)
    # a thousand runs
    a=x['runs']+.75;v=w('runs','nine')-.1
    for j in range(60):clack(a+(v-a)*j/60,-21,900+j*26,.7*np.sin(j));tine(72+(j*7%24),a+(v-a)*j/60,-31)
    boom(v,-9,2.2);ding(v,81,-16);pop_(v+.3,-14,900)
    # food against winter
    a=A_('twist');v=w('twist','forty')-.2;ticks(v,v+.6,14,-22);thud(v+.6,-10,1.2,72,32);v=w('twist','winter')-.1;ticks(v,v+.9,30,-21);boom(v+.9,-6,3);crickets(a-.4,x['end'],-37);air(a-.5,x['end']+.5,-22,250,1300,.8,.8,2.4,.8);fire(a,x['end'],-27)
    # the year runs backwards into day one
    a=x['end']+.75;ticks(a,D-.4,60,-21);t=tt(D-a-.3);put(np.sin(ph(900-640*(t/t[-1])))*np.sin(pi2*11*t)*env(D-a-.3,.3,.3),a,-23,'hall');swell(a,D-.05,-17);stream(D-2.2,D+.4,-30);birds(D-1.2,D-.1,-32)
A_=lambda k:LN[k]['a'];B_=lambda k:LN[k]['b']
fx()
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/ap-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=12.5"),("V=1.3*vo","V=1.42*vo"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.15,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
a_="# voice activity from";assert a_ in B_;B_=B_.replace(a_,"for z_ in(X,M):z_[:PAD]+=z_[N:N+PAD];z_[N:]=z_[:PAD]\n"+a_)          # tails past the end ring on over the beginning
a_="f=int(.02*SR);m[-f:]*=np.linspace(1,0,f)[:,None]";assert a_ in B_;B_=B_.replace(a_,"")
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
r_=lambda x,l:20*np.log10(np.sqrt((x[int(l['a']*SR):int(l['b']*SR)]**2).mean())+1e-9)
print('score minus effects dB:',' '.join(f"{l['id']}:{r_(duck(M,.20,.60)[:N] if len(M)==len(sp) else M,l)-r_(1.25*B['dry']+1.7*B['room']+1.3*B['hall'],l):.0f}" for l in J['lines']))
