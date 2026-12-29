"""Soundtrack: the orchestra from score.py plus synthesised water, train and worksite effects placed by word times. Instruments come from tilt-shift/thriller.py and last-train/sound.py."""
import sys,os,json,subprocess,re,time
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
t00=time.time();H=os.path.dirname(os.path.abspath(__file__));J=json.load(open(H+'/timeline_mix.json'));SR=48000;D=J['dur'];N=int(D*SR);PAD=SR*8;os.makedirs(H+'/out',exist_ok=True)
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
        whoosh(C_[k]+.02,-19,.9,.5*(-1)**n)
        if k in('edge','brace','damper','done'):boom(C_[k],-13,1.8)
    def bass(x,db,i=0):                       # a giant glass cube landing
        thud(x,db,2.4,62-i*1.2,20);thud(x,db-3,.5,150,48);t=tt(1.6);put(np.tanh(3*np.sin(ph(34+70*np.exp(-t*14))))*np.exp(-t*2.6),x,db-2,'dry');clack(x,db-5,260);metal(x+.01,1.1,db-13,190+i*16,-.03,.01,.3*(-1)**i)
        for j in range(9):tine(88+(j*5%13),x+.03+j*.025,db-21)
        air(x,x+1.1,db-12,60,900,.005,.9,1.2,.5)
    def town(a,z,db):
        air(a,z,db,120,1400,.4,.4,1.2,.6);x=a+.4
        while x<z-.6:air(x,x+1.3,db+3,200,1500,.5,.7,1.6,U(-.7,.7));x+=U(1.0,2.0)
    def gulls(a,z,db):
        x=a
        while x<z:
            f=U(1500,2100);p=U(-.8,.8)
            for j in range(3):t=tt(.22);put(np.sin(ph(f*(1+.3*np.sin(np.pi*t/.22))))*env(.22,.03,.1),x+j*.27,db,'hall',p)
            x+=U(1.8,3.2)
    def pen(x,d=.3,db=-24,p=0):t=tt(d);put(nz(d,1800,7500)*(.5+.5*np.sin(pi2*19*t))*env(d,.02,.05),x,db,'room',p)
    def storm(a,z,db,fi=.6,fo=.6):
        d=z-a;put(st(lambda:nz(d,90,900)*(.45+.55*uniform_filter1d(wob(d,0,1,1.4),16000))+.5*nz(d,2500,9000)*(.6+.4*uniform_filter1d(wob(d,0,1,3),8000)))*env(d,min(fi,d/3),min(fo,d/3))[:,None],a,db,'dry')
        t=tt(d);put(np.sin(ph(420+170*np.sin(pi2*.33*t)+60*np.sin(pi2*.9*t)))*env(d,fi,fo),a,db-13,'hall',.4)
    HT=[.55+i*.60 for i in range(9)];e=C_['end'];L=D-e
    # the drop
    town(0,C_['edge'],-27)
    for i,x in enumerate(HT):
        t=tt(.34);put(np.sin(ph(900-560*(t/.34)))*(t/.34)**1.5,x-.34,-20,'hall',.4*(-1)**i);air(x-.34,x,-21,500,4000,.25,.02,2,.4);bass(x,-5 if i<8 else -2.5,i)
    m=w('drop','lines')-.55
    for i in range(8):pen(m+i*.04,.18,-25,.6*(-1)**i)
    # real
    x=C_['real'];gulls(x+.6,C_['edge']-1,-31);ding(w('real','topped')-.3,79,-19);h=w('real','one')-.35;pen(h,.8,-19);t=tt(.8);put(np.sin(ph(220+660*t/.8))*env(.8,.1,.1),h,-24,'hall');thud(h+.8,-10,1.2,70,30);ding(h+.8,86,-18)
    # edges
    x=C_['edge'];n_=w('edge','top')-.4;f=w('edge','twenty')-.3;air(x,C_['fall'],-23,200,1800,.4,.4,1.6,.6)
    for i in range(8):pen(x+.25+i*.09,.25,-22,.6*(-1)**i);pop_(x+.3+i*.09,-20,420+i*40)
    whoosh(n_,-15,1.1);pen(n_+.2,.35,-20);pen(f,.35,-19);thud(f+.2,-9,1.3,66,28);metal(f+.2,1.6,-20,140,.05,.05)
    # fall
    x=C_['fall'];z=C_['brace'];t=tt(1.0);put(np.sin(ph(1300*np.exp(-2.4*t)+60))*env(1.0,.02,.4),x+.15,-18,'hall')
    for j in range(4):
        for o in(0,.2,.35):thud(x+.75+j*1.3+o,-15,.6,95,38);pen(x+.4+j*1.3+o,.3,-25,.5*(-1)**j)
    metal(x+1.6,2.6,-19,72,.08,.6);n_=w('fall','nothing')-.3;boom(n_,-9,2);riser(z-1.6,z,-18)
    # braces
    x=C_['brace'];se=w('brace','several')-.35;c=w('brace','catch')-.3;q=w('brace','swing')-.3;z=C_['wind'];air(x,z,-29,60,300,.5,.5,1.2,.5)
    for i in range(9):servo(x+.2+i*.05,x+1.2+i*.04,-29,110+i*14,50,.7*np.sin(i));metal(x+.45+i*.07,.7,-16,300+i*45,.02,.006,.7*np.sin(i*2));lock(x+.9+i*.07,-15,220+i*24,.7*np.sin(i*2))
    whoosh(se,-17,1);pen(se+.5,.3,-22);thud(c,-7,1.6,60,25);metal(c,1.8,-15,95,.04,.05)
    for i in range(14):tine(67+(0,3,7,10,12,15,19)[i%7],q+i*.09,-24);thud(q+i*.12,-20,.3,130,60)
    ding(q+.1,79,-18);lock(z-.8+.75,-8,180)
    # storm
    x=C_['wind'];h=w('wind','hurricanes')-.2;v=w('wind','shoves')-.3;z=C_['damper'];town(x,h,-26);riser(h-1.1,h,-14);boom(h,-4,3);thud(h+.02,-7,2.5,50,18);storm(h-.3,z+.5,-12)
    for j in(1.9,3.8,5.7,7.5):
        if h+j<z-.4:q=tt(2.6);put(nz(2.6,28,700)*np.exp(-q*1.5)*(1+.5*rg.random(len(q)//4000+1).repeat(4000)[:len(q)]),h+j,-9,'hall',U(-.5,.5));zap(h+j-.05,.12,-24)
    j=v
    while j<z:metal(j,1.9,-15,58,.08,.5,.5*np.sin(j));j+=1.21
    # damper
    x=C_['damper'];n_=w('damper','thousand')-.35;o=w('damper','swings')-.3;l=w('damper','leans')+.0;z=C_['done'];storm(x-.2,z+.8,-19);whoosh(x+.3,-15,1.4);thud(n_,-4,2.4,52,20);metal(n_,2.2,-13,84,-.02,.05)
    j=o
    while j<z-.3:
        t=tt(1.7);put(np.sin(ph(46+16*np.sin(np.pi*t/1.7)))*env(1.7,.5,.6),j,-12,'dry');air(j,j+1.6,-19,120,900,.6,.6,1.6,.7*(-1)**int((j-o)/1.96));metal(j+.2,1.2,-21,120,.05,.3);j+=1.96
    # green
    x=C_['done'];g=w('done','turns')-.1;p=w('done','weight')-.3;q=w('done','wind')-.3
    for i in range(9):ding(g+i*.13,67+(0,3,7,10,12,15,19,22,24)[i],-22);thud(g+i*.13,-19,.4,110,50)
    boom(g+1.2,-9,2.6);ding(p,79,-17);lock(p,-12,240);ding(q,84,-17);lock(q,-12,280);town(x+1.5,e,-29)
    # and off again, through the join
    town(e,D+.01,-27)
    for i in range(9):
        s_=e+.25+(8-i)*(L-.95)/9;t=tt(.4);put(np.sin(ph(260+900*(t/.4)))*env(.4,.02,.2),s_,-20,'hall',.4*(-1)**i);air(s_,s_+.5,-18,400,4500,.03,.4,2,.4);clack(s_,-14,420);thud(s_,-14,.5,120,60)
fx()
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/tw-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=12.5"),("V=1.3*vo","V=1.42*vo"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.15,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
a_="# voice activity from";assert a_ in B_;B_=B_.replace(a_,"for z_ in(X,M):z_[:PAD]+=z_[N:N+PAD];z_[N:]=z_[:PAD]\n"+a_)          # tails past the end ring on over the beginning
a_="f=int(.02*SR);m[-f:]*=np.linspace(1,0,f)[:,None]";assert a_ in B_;B_=B_.replace(a_,"")
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
r_=lambda x,l:20*np.log10(np.sqrt((x[int(l['a']*SR):int(l['b']*SR)]**2).mean())+1e-9)
print('score minus effects dB:',' '.join(f"{l['id']}:{r_(duck(M,.20,.60)[:N] if len(M)==len(sp) else M,l)-r_(1.25*B['dry']+1.7*B['room']+1.3*B['hall'],l):.0f}" for l in J['lines']))
