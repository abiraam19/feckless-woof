"""Soundtrack: the orchestra from score.py plus synthesised space effects placed by word times. Instruments come from tilt-shift/thriller.py and last-train/sound.py."""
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
        if k not in('launch','cabin'):whoosh(C_[k]+.02,-21,.9,.5*(-1)**n)
        if k not in('cabin','moon','coast','free'):boom(C_[k],-18,1.4)
    # 1 the fireball; its roar carries across the join
    z=w('home','this')-.2;plasma(0,z+.1,-13,.01,.35);plasma(D-1.5,D+.02,-13,1.4,.01);riser(D-1.9,D-.02,-17);boom(z+.02,-10,2.6);whoosh(z,-15,1.0)
    for n in range(24):ping(z+.2+n*.13,-29+n*.1,880*2**((0,3,7,10,12,15)[n%6]/12),.7*np.sin(n))
    e=C_['launch'];riser(e-.9,e,-19);quindar(w('home','path'),-31)
    # 2 ignition
    x=C_['launch'];ig=x+.35;radio(x-.0,x+.5,-30);clack(ig-.12,-15,900);thud(ig,-6,2.4,70,26);rocket(ig,C_["stage"]+.25,-10,.5,.5);air(ig+.1,ig+3.5,-17,500,6500,.3,1.8,3,.4);boom(ig+.9,-7,3);metal(ig+.9,1.6,-22,95,.02,.05)
    # 3 staging
    x=w('stage','boosters')-.1;c=w('stage','eight')-.25;g=w('stage','gone')-.55;rocket(C_['stage'],x,-14,.05,.12);thud(x,-8,1.4,110,34)
    for n in range(4):clack(x+n*.035,-10-n,1900-300*n,.6*(-1)**n)
    air(x,x+1.8,-17,400,5000,.01,1.5,2,.3);rocket(x,c+.1,-21,.1,.2,1);whoosh(c,-18,.7);quindar(c+.35);radio(c+.65,c+1.4,-31);quindar(c+1.45,-28,2475)
    for n in range(5):lock(g+n*.03,-13-n,260+n*70,.4*(-1)**n)
    thud(g,-10,1.4,80,30);air(g,g+1.6,-22,300,2600,.02,1.3,2,.2);servo(g+.1,g+1.5,-28,90,-30)
    # 4 around the Earth
    x=C_['orbit'];ship(x,C_['coast'],-33);beepcode(x+.5,C_['tli'],-33);d=w('orbit','day')-.3;whoosh(d+.5,-22,1.8);h=w('orbit','high')+.1;ping(h,-21,1046);tine(84,h+.05,-23)
    x=w('orbit','testing')-.15;pop_(x,-18,520);clack(x+.06,-20,1500);quindar(x+.5,-31);radio(x+.8,x+1.8,-32);quindar(x+1.85,-31,2475)
    # 5 the burn
    b=w('tli','burn')-.2;m=w('tli','toward')-.3;thud(b,-9,1.6,80,30);rocket(b,m+.35,-15,.12,.5);riser(m-.8,m+.5,-18);whoosh(m+.5,-15,1.6);boom(m+.55,-13,2.4)
    for n in range(int((m-b)/.14)):blip(b+n*.14,-34,1700)
    # 6 coasting
    x=C_['coast'];m=w('coast','moon')-.35;ship(x,C_['moon']+3.4,-30);beepcode(x+.4,C_['moon'],-34);e=w('coast','earth')-.25;whoosh(e,-22,2.0);x=e+.35;pop_(x,-19,520);clack(x+.06,-21,1500);whoosh(m,-19,1.0);x=m+.7;pop_(x,-19,560);clack(x+.06,-21,1500)
    # 7 behind the Moon: the radio breaks up and dies
    x=C_['moon'];f=w('moon','four')-.2;r=w('moon','forty')-.2;whoosh(x+.8,-16,2.6);air(x,f,-25,50,260,.5,.8,1,.5);whoosh(f,-19,.8);ping(f+.35,-20,1318);quindar(f+.7,-29);radio(f+1.0,r+.3,-25);air(r,r+.75,-17,500,7000,.02,.05,5,.3);thud(r+.75,-13,1.6,60,28);quindar(r+.4,-24,2475)
    # 8 the record
    x=C_['record'];d=1.7;t=tt(d);put(np.sin(ph(260+900*(t/d)**1.5))*(.5+.5*np.sin(pi2*16*t))*env(d,.05,.1),x+.35,-29,'room')
    for n in range(26):blip(x+.35+1.7*(n/26)**.8,-30,1000+n*34,.5*np.sin(n))
    boom(x+2.05,-13,2.6);n_=w('record','no')-.2;pop_(n_-.3,-18,520);clack(n_-.24,-20,1500);ding(n_+.5,84,-17);ding(n_+.62,88,-19)
    # 9 gravity
    g=w('free','gravity')-.3;s=w('free','sends')-.3;d=s-g;t=tt(d+.6);put(np.sin(ph(70+45*np.sin(pi2*.8*t)))*env(d+.6,.4,.5),g,-19,'hall');whoosh(s+.4,-14,2.2);riser(s-.5,s+.6,-20)
    for n in range(8):ping(s+.6+n*.12,-26,784*2**((0,3,5,7,10,12,15,17)[n]/12),.6*np.sin(n))
    # 10 a hundred and three
    x=C_['problem'];l=w('problem','last')-.2;c=w('problem','chunks')-.1;swell(x,l,-17);boom(l,-9,2.8);metal(l,1.8,-20,82,-.05,.05);servo(l+.1,l+2.1,-27,80,40)
    for n in range(103):
        a=c+1.6*(n/103);clack(a,-23-U(0,5),U(260,900),U(-.8,.8))
    boom(c+1.62,-10,2.4)
    # 11 the teardown
    o=w('layers','open')-.25;x=C_['layers'];lock(o,-9,200);servo(o,o+2.4,-20,110,130);air(o,o+2.2,-22,300,3400,.2,.8,2,.4)
    for n in range(186):clack(o+.15+2.1*(n/186)**.85,-26-U(0,5),U(700,2600),U(-.9,.9))
    c=w('layers','hundred')-.3
    for n in range(28):blip(c+n*.05,-31,900+n*30,.5*np.sin(n))
    thud(c+1.42,-13,.8,95,45);b=w('layers','burn')-.4;plasma(b,b+1.6,-20,.4,.6,3000);x=c+1.0;pop_(x,-19,520);clack(x+.06,-21,1500)
    x=C_['under'];servo(x,x+1.1,-20,130,-50);lock(x+1.05,-11,240);metal(x+1.05,1.0,-22,300,.02,.02);b=w('under','titanium')-.75;servo(b,b+1.1,-20,150,60);lock(b+1.1,-9,170);metal(b+1.1,2.2,-15,420,-.02,.005);ding(b+1.12,79,-22)
    # 12 gas, pressure, crack
    x=C_['why'];g=w('why','gas')-.2;p=w('why','pressure')-.2;c=w('why','cracked')-.35;plasma(x,C_['fix'],-21,.3,.3,1800);bubbles(g,c,-24,16);air(g,c,-26,2500,9000,.5,.05,3,.2);riser(p-.2,c+.02,-13);t=tt(c-p);put(np.sin(ph(120+500*(t/(c-p))**2))*(t/(c-p))**1.5,p,-22,'room')
    for n in range(7):clack(p+.25+n*.09,-15,1400-n*90,.6*np.sin(n*2))
    thud(c,-6,1.6,130,38)
    for n in range(12):clack(c+n*.045+U(0,.02),-11-n*.6,U(300,1500),U(-.8,.8))
    air(c,c+1.6,-15,700,7000,.01,1.3,2,.3)
    # 13 two paths
    x=C_['fix'];whoosh(x+.75,-20,1.2,-.5);whoosh(x+1.6,-20,1.2,.5);ping(x+1.1,-24,880);c=w('fix','nasa')-.2;pop_(c+.3,-18,600);s=w('fix','shorter')-.2;whoosh(s+.6,-14,1.5);riser(s-.3,s+1.3,-20);ding(s+1.35,86,-19)
    # 14 letting go, then the air
    x=C_['sep'];l=w('sep','lets')-.1;h=w('sep','twenty')-.2;ship(x,h,-31);quindar(x+.3);radio(x+.6,l-.2,-31)
    for n in range(5):lock(l+n*.028,-10-n,240+n*80,.5*(-1)**n)
    air(l,l+2.0,-18,900,8000,.01,1.7,3,.3);thud(l,-9,1.4,90,32);plasma(h,C_['fire']+.1,-13,2.4,.2);riser(h,h+2.6,-15);a=w('sep','almost')-.3
    for n in range(20):blip(a+n*.06,-30,1000+n*45)
    boom(a+1.3,-9,2.6)
    # 15 fire
    x=C_['fire'];z=C_['cabin'];plasma(x-.1,z+.02,-12,.15,.03);rocket(x,z,-18,.4,.05,1);p=w('fire','plasma')-.2;boom(p,-9,2.8);f=w('fire','four')-.4;t=tt(1.4);put(np.sin(ph(200+1400*(t/1.4)**1.4))*env(1.4,.1,.1),f,-25,'room');boom(f+1.4,-10,2.2);m=w('fire','hotter')-.2;metal(m,1.6,-20,140,-.1,.02);air(m,m+1.2,-22,2500,9000,.02,1,3,.3)
    for n in range(int((z-f)/.5)):quindar(f+n*.5,-33,1040,-.4)
    # 16 inside: the same fire, heard through the wall
    z2=C_['chute'];x=z;thud(x,-10,1.8,60,26);d=z2-x;put(st(lambda:nz(d,24,130)*(.7+.3*uniform_filter1d(wob(d,0,1,3),8000)))*env(d,.05,.3)[:,None],x,-19,'dry');ship(x,z2,-31)
    for q,(l_,h_) in enumerate(((250,900),(300,1400),(250,900),(300,1400))):air(x+.25+q*.95,x+1.1+q*.95,-30,l_,h_,.35,.4,1.2,.2)
    beepcode(x+.3,z2,-34);c=w('cabin','cool')-.4;ding(c+.1,81,-20)
    # 17 canopies
    x=C_['chute']
    for n in range(3):thud(x+.35+n*.12,-9-n,.7,140,55);air(x+.3+n*.12,x+1.2+n*.12,-15,200,3800,.02,.7,4,.6*(-1)**n)
    air(x,C_['splash']+.4,-22,150,1600,.4,.4,1.2,.5);st_=w('chute','twenty')-.2;b=w('chute','nineteen')-.35;d=b-st_;t=tt(d);put(np.sin(ph(1500*np.exp(-3*t/d)+110))*env(d,.1,.2),st_,-28,'room');ding(b+.25,79,-17);ding(b+.37,86,-18)
    # 18 water
    x=C_['splash'];h=x+.42;c=w('splash','shield')-.3;thud(h,-6,1.8,90,28);splash(h,2.6,-9);splash(h+.25,2.0,-15,.5);air(x,c+.2,-25,200,1800,.2,.3,.8,.7);bubbles(h+.3,c,-27,12);pop_(h+.75,-19,520);n_=w('splash','nine')-.25
    for n in range(9):q=n_+.8*(n+.5)/9;tine(74+(0,3,5,7,10,12,15,17,19)[n],q,-22);clack(q,-24,900)
    boom(n_+.85,-13,2.2)
    # 19 home again
    x=C_['end'];hh=w('end','that')-.2;whoosh(x+.8,-19,2.2);whoosh(x+2.4,-19,2.0,-.5)
    for n in range(20):ping(x+.3+n*.13,-28,880*2**((0,3,7,10,12,15)[n%6]/12),.7*np.sin(n))
    whoosh(hh+1.0,-16,2.2)
fx()
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/ar-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=12.5"),("V=1.3*vo","V=1.42*vo"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.15,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
a_="# voice activity from";assert a_ in B_;B_=B_.replace(a_,"for z_ in(X,M):z_[:PAD]+=z_[N:N+PAD];z_[N:]=z_[:PAD]\n"+a_)          # tails past the end ring on over the beginning
a_="f=int(.02*SR);m[-f:]*=np.linspace(1,0,f)[:,None]";assert a_ in B_;B_=B_.replace(a_,"")
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
r_=lambda x,l:20*np.log10(np.sqrt((x[int(l['a']*SR):int(l['b']*SR)]**2).mean())+1e-9)
print('score minus effects dB:',' '.join(f"{l['id']}:{r_(duck(M,.20,.60)[:N] if len(M)==len(sp) else M,l)-r_(1.25*B['dry']+1.7*B['room']+1.3*B['hall'],l):.0f}" for l in J['lines']))
