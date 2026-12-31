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
def engine(a,z,db,f0=70,f1=120,p=0):
    d=z-a;t=tt(d);f=f0+(f1-f0)*(1-np.exp(-t*1.6));q=ph(f);y=np.tanh(1.8*(np.sin(q)+.7*np.sin(1.5*q+.4)+.6*np.sin(2*q+1)+.45*np.sin(3*q)+.3*np.sin(4.5*q)+.2*np.sin(6*q)))+.10*nz(d,300,2500);put(y*env(d,min(.12,d/4),min(.25,d/3))*(1+.12*np.sin(pi2*27*t)),a,db,'room',p)
def roadn(a,z,db):d=z-a;put(st(lambda:nz(d,70,900))*env(d,min(.15,d/4),min(.2,d/3))[:,None],a,db,'dry')
def hum(a,z,db,f=100):d=z-a;t=tt(d);put((np.sin(pi2*f*t)+.5*np.sin(pi2*2*f*t)+.25*np.sin(pi2*3*f*t))*(1+.1*np.sin(pi2*3.1*t))*env(d,min(.3,d/3),min(.4,d/3)),a,db,'dry')
def groan(v,d,db,f=90,p=0):t=tt(d);q=f*(1+.35*np.sin(np.pi*t/d));y=np.tanh(3*(np.sin(ph(q))+.5*np.sin(ph(q*2.41))))*(1+.5*np.sin(pi2*13*t));put(flt(y+.1*nz(d,300,2000),'band',[60,2200])*env(d,.15,.4),v,db,'hall',p)
def wind(a,z,db):d=z-a;put(st(lambda:nz(d,200,1100)*(.55+.45*uniform_filter1d(wob(d,0,1,1.4),12000)))*env(d,min(.3,d/3),min(.4,d/3))[:,None],a,db,'dry')
def screech(v,d,db):t=tt(d);put((np.sin(ph(950-260*t/d))+.6*np.sin(ph(1430-300*t/d))+.5*nz(d,900,3500))*env(d,.04,.2)*(1+.4*np.sin(pi2*61*t)),v,db,'room',.2)
def num(v,db=-13):thud(v,db,.8,85,34);ding(v+.02,79,db-6);tine(86,v+.10,db-10)
def fx():
    CUT=json.load(open(H+'/out/cam.json'));T_=[c[0] for c in CUT];nxt=lambda v:min([q for q in T_ if q>v+.01]+[D])
    for i,(v,k) in enumerate(CUT):
        p=.5*(-1)**i
        if k=='z':swell(v-.42,v+.06,-15);air(v-.05,v+.45,-17,260,4200,.02,.4,2.6,p);thud(v+.02,-15,.7,70,30)
        elif k=='w':air(v-.14,v+.26,-13,500,6500,.10,.22,2.2,p)
    q=lambda *a:w(*a)
    for a,b,g in((0,q('open','road')-.2,-17),):engine(a,b,g,88,104);roadn(a,b,-20);wind(a,b,-27)
    t0=q('open','road')-.2;engine(t0,t0+1.0,-17,104,60);screech(t0+.75,1.0,-20);wind(t0,q('open','still'),-23)
    v=q('open','still');riser(v,v+2,-19);hum(v,A_('tower'),-30,62);num(q('open','239'))
    a=A_('tower');v=a-.1
    for j in range(12):thud(v+.143*j*1.0,-14+min(3,j*.3),.5,110+j*4,42);clack(v+.143*j,-18,360+j*20,(-.3,.3)[j%2])
    num(q('tower','460'));wind(q('tower','stack'),q('tower','one'),-24);v=q('tower','one')
    for j in range(3):groan(v+j*.75,1.1,-14+j,70-j*8,.3*(-1)**j)
    x=v+.2
    while x<A_('hang')-.3:clack(x,-19+U(-3,3),U(500,2400),U(-.6,.6));x+=U(.04,.16)
    thud(v+1.4,-7,1.8,60,24);air(v+1.2,v+2.8,-16,80,900,.1,1.3,1.3,.2)
    v=q('hang','cheat');pop_(v,-14,520);ding(v+.05,83,-18);v=q('hang','stand');zap(v,.4,-22);groan(v+.4,1.0,-15,120);air(v+.5,v+1.3,-15,150,2600,.5,.3,2,.5);thud(v+1.25,-9,1.2,62,26)
    v=q('hang','hang');boom(v,-9,2.4);t=tt(1.7);put(np.sin(ph(900-520*t/1.7))*env(1.7,.05,.5),v,-23,'hall')
    a=A_('paper');wind(a-.2,q('paper','but')-.05,-24);v=q('paper','but');num(q('paper','2019'));groan(v+.2,1.4,-22,140);v=q('paper','cable')
    for j in range(9):clack(v+j*.13,-22,900+j*70,U(-.4,.4));tine(74+j,v+j*.13,-28)
    v=q('paper','made');engine(v,A_('spin')-.2,-20,96,108);ding(v,79,-19)
    a=A_('spin');whoosh(a+.3,-15,2,.5);num(q('spin','thousand'));wind(a,q('spin','road'),-24);v=q('spin','stops');boom(v,-10,2);num(q('spin','22'),-14)
    v=q('spin','and')-.1;rocket(v-.05,q('spin','onramp')+.4,-9,.12,.5);v=q('spin','onramp')-.1;engine(v,A_('joint')-.2,-17,70,118)
    a=A_('joint');v=a
    for j in range(5):groan(v+j*1.35,1.3,-21,58+j*4,.4*(-1)**j)
    num(q('joint','26'));v=q('joint','so')-.1
    for j in range(16):clack(v+j*.16,-17,260+(j%8)*40,.5*np.sin(j));
    servo(v,v+1.6,-20,120,70);servo(v+1.5,v+2.8,-20,170,-60);v=q('joint','longer');riser(v-.1,v+1.5,-20);ding(v+1.5,84,-15)
    a=A_('air');engine(a-.2,q('air','so')-.1,-23,100,112);v=q('air','so');whoosh(v+.9,-13,1.2,0);lock(v+1.35,-8,240);air(v+1.4,q('air','but'),-17,900,8000,.2,.6,3,0);engine(v,q('air','wrap')-.3,-21,100,104)
    v=q('air','but')
    for j in range(6):thud(v+.1+j*.42,-14,.4,95,48)
    num(q('air','ton'));groan(v+.6,1.6,-20,75);v=q('air','wrap')-.3
    for j in range(9):lock(v+j*.15,-14,300+j*26,(j%3-1)*.4)
    v=q('air','soda');t=tt(.1);clack(v+.35,-9,2400);air(v+.38,v+1.0,-13,2200,11000,.01,.55,2.4,.1)
    a=A_('junk');x=a-.1
    while x<q('junk','ten')-.3:metal(x,.4,-25,U(700,1900),.02,.004,U(-.7,.7));x+=U(.15,.35)
    x=q('junk','ten')-.35;z=q('junk','station')-.3
    while x<z:air(x,x+.28,-14,700,7000,.04,.2,2.6,U(-.8,.8));x+=U(.07,.15)
    num(q('junk','ten'));v=z
    for j in range(8):lock(v+j*.17,-15,380+j*30,(j%3-1)*.4)
    v=q('junk','smashes');swell(v-.5,v,-12);thud(v,-3,1.6,95,28);clack(v,-6,1500);metal(v,1.4,-11,640,.01,.002);air(v,v+1.6,-12,400,9000,.01,1.3,1.8,.2)
    for j in range(14):clack(v+.15+j*.07,-21-j*.5,U(1500,4000),U(-.7,.7))
    v=q('junk','before');engine(v,A_('grip')-.1,-19,100,110);roadn(v,A_('grip'),-23)
    a=A_('grip');v=a-.1;engine(v,q('grip','lock')-.35,-17,110,235);t=tt(2);put(np.sin(ph(420+160*np.sin(pi2*.8*t)))*env(2,.3,.6),v+.4,-26,'hall')
    v=q('grip','lock')-.35;lock(v+.45,-5,260);lock(v+.62,-10,340,.3);v=q('grip','roller')-.35;roadn(v,A_('float')-.2,-13);x=v
    while x<A_('float')-.2:clack(x,-17,420,.2);clack(x+.05,-19,380,-.2);x+=.14
    whoosh(v+.9,-10,1.8,.7)
    a=A_('float');num(q('float','200'));engine(a-.2,q('float','pull')-.25,-19,104,92);roadn(a-.2,q('float','pull')-.25,-21);hum(q('float','pull')-.3,q('float','so'),-24,55)
    for j in range(3):ping(q('float','pull')+j*.7,-24,880*(1+.25*j),.3)
    v=q('float','so');whoosh(v+.2,-19,1.6,.3)
    for j in range(10):pop_(v+.3+j*.2,-23,480+60*(j*5%7),U(-.6,.6));tine((76,79,83,86,88)[j%5],v+.25+j*.21,-25)
    a=A_('slow');engine(a-.2,q('slow','no')-.25,-17,92,94);roadn(a-.2,q('slow','no')-.2,-19);num(q('slow','four'));x=a
    while x<q('slow','no'):thud(x,-19,.12,130,80);x+=.31
    v=q('slow','no');wind(v-.2,A_('sled'),-24);thud(v,-10,1.4,56,24)
    a=A_('sled');engine(a-.2,a+.9,-19,100,56);lock(a+1.0,-9,240);hum(a+1.2,q('sled','ride')-.1,-24,110);wind(q('sled','air'),q('sled','park'),-34);v=q('sled','park')
    for j in range(4):lock(v+j*.2,-12,300+j*50,(j-1.5)*.3)
    servo(v,v+1.2,-19,180,140);v=q('sled','ride')-.15;t=tt(4.6);f=140+900*(t/4.6)**1.3;put(np.stack([(np.sin(ph(f))+.5*np.sin(ph(f*1.5))+.3*np.sin(ph(f*2.01)))*env(4.6,.2,1.2)]*2,1),v,-21,'room');rocket(v,v+3.6,-19,.6,1,.7);num(q('sled','3000'))
    for j in range(9):air(v+.5+j*.33,v+.8+j*.33,-17,400,5000,.05,.2,2.2,.8*(-1)**j)
    a=A_('days');riser(a-.1,a+3,-17);num(q('days','three'));hum(a,B_('days'),-24,165)
    v=q('made','you');boom(v,-6,2.8)
    for j in range(8):ding(v+j*.07,67+(0,4,7,12,16,19,24,28)[j],-16)
    engine(v,A_('bump')-.1,-17,80,96);servo(q('made','giant'),q('made','giant')+1.1,-20,120,70);rocket(q('made','magnetic')-.1,v,-17,.2,.2,.7)
    a=A_('bump');engine(a-.15,a+1.3,-13,80,190);x=a+1.35;engine(x,q('bump','every'),-21,190,150);t=tt(1.3);put(np.sin(ph(300+500*np.sin(np.pi*t/1.3)))*env(1.3,.2,.4),x,-24,'hall');v=q('bump','every');engine(v-.1,A_('park')-.1,-16,120,200);thud(v-.05,-8,.9,80,30);whoosh(v+1.1,-14,1.2,.4);num(q('bump','one'))
    a=A_('park');engine(a-.15,a+2.2,-19,96,58);num(q('park','1972'));v=q('park',"nobody's");ding(v,76,-19);ding(v+.2,83,-21);v=q('park','somehow')-.25;engine(v-.1,A_('end')-.2,-18,74,88);screech(v+1.1,.6,-25);hum(v+.4,v+.55,-13,330);hum(v+.4,v+.55,-14,415);hum(v+.7,v+1.05,-13,330);hum(v+.7,v+1.05,-14,415)
    a=A_('end');engine(a-.15,q('end','drive'),-16,80,150);v=q('end','drive');riser(v,q('end','home')+.1,-13);rocket(v,q('end','home')+.2,-18,.5,.2,.6);v=q('end','home')+.12;boom(v,-9,2);engine(v,D,-17,88,88);roadn(v,D,-20);wind(v,D,-27)
A_=lambda k:LN[k]['a'];B_=lambda k:LN[k]['b']
fx()
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/ltm-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=12.5"),("V=1.3*vo","V=1.42*vo"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.15,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
a_="# voice activity from";assert a_ in B_;B_=B_.replace(a_,"for z_ in(X,M):z_[:PAD]+=z_[N:N+PAD];z_[N:]=z_[:PAD]\n"+a_)          # tails past the end ring on over the beginning
a_="f=int(.02*SR);m[-f:]*=np.linspace(1,0,f)[:,None]";assert a_ in B_;B_=B_.replace(a_,"")
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
r_=lambda x,l:20*np.log10(np.sqrt((x[int(l['a']*SR):int(l['b']*SR)]**2).mean())+1e-9)
print('score minus effects dB:',' '.join(f"{l['id']}:{r_(duck(M,.20,.60)[:N] if len(M)==len(sp) else M,l)-r_(1.25*B['dry']+1.7*B['room']+1.3*B['hall'],l):.0f}" for l in J['lines']))
