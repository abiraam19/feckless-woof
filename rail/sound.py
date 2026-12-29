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
        if k in('bridge','joint','idea','xray','eight','test'):boom(C_[k],-17,1.5)
    def lap(a,z,db):
        d=z-a;put(st(lambda:nz(d,180,2400)*(.35+.65*uniform_filter1d(wob(d,0,1,1.6),14000)))*env(d,min(.8,d/3),min(.8,d/3))[:,None],a,db,'dry')
        x=a+.4
        while x<z-.6:splash(x,.9,db+1,U(-.7,.7));x+=U(1.2,2.4)
    def train(a,z,db,cl_=.42):
        d=z-a;put(st(lambda:nz(d,45,420)+.35*nz(d,700,2600)*(.6+.4*uniform_filter1d(wob(d,0,1,8),3000)))*env(d,min(.9,d/3),min(.9,d/3))[:,None],a,db,'dry');t=tt(d);put(np.sin(ph(330+60*np.sin(pi2*.12*t)))*env(d,.8,.8),a,db-13,'hall')
        x=a+.3
        while x<z-.2:clack(x,db-3,420,.3);clack(x+.11,db-5,380,.3);x+=cl_*2
    def horn2(x,db):
        for f in(311,370,466):q=tt(.9);put((np.sin(pi2*f*q)+.4*np.sin(pi2*2*f*q)+.2*np.sin(pi2*3*f*q))*env(.9,.04,.35),x,db,'hall',.3)
    def ratchet(a,z,db,f=900):
        x=a
        while x<z:clack(x,db,f,U(-.6,.6));x+=.055
    def welds(a,z,db):
        x=a
        while x<z:d=U(.25,.7);q=tt(d);put(nz(d,1800,9000)*(rg.random(len(q)//240+2)>.45).repeat(240)[:len(q)]*env(d,.01,.04),x,db,'room',U(-.7,.7));x+=d+U(.25,.8)
    def siteb(a,z,db):
        air(a,z,db-6,60,300,.4,.4,1.2,.6);welds(a+.3,z-.3,db)
        x=a+.5
        while x<z-.3:clack(x,db+3,U(500,1700),U(-.8,.8));x+=U(.35,1.0)
    # 1 the dive: it starts before the join, and the fall rushes through
    air(0,4.6,-15,60,1400,.02,.8,2.6,.8);riser(.8,4.2,-16);boom(4.35,-9,3);x=1.6;ping(x,-21,988);ping(x+.12,-22,1318);quindar(x+.5,-31)
    lap(4.3,C_['bridge'],-25);train(4.6,C_['bridge']+.2,-21);horn2(6.1,-24)
    # 2 the bridge
    x=C_['bridge'];l=w('bridge','no')-.35;lap(x,l,-22);whoosh(l,-16,1.2);thud(l+.05,-9,1.8,60,26);bubbles(l+.2,C_['water'],-27,8);air(l,C_['rails'],-24,50,360,.6,.6,1.2,.5)
    q=w('bridge','eighteen')-.1;thud(q,-12,1.0,85,38)
    for n in range(9):clack(q+n*.05,-22,300+n*40,.6*np.sin(n))
    q=w('bridge','fifty')-.1
    for n in range(5):metal(q+.1+n*.16,1.6,-20,110+n*22,.02,.01,.6*(-1)**n)
    # 3 water
    lap(C_['water'],C_['rails'],-21);r=w('water','rises')-.3;riser(r,r+1.1,-21);whoosh(w('water','falls'),-20,1.2);p=w('water','push')-.25;splash(p,1.6,-12);swell(p-.2,p+.5,-15);i=w('water','tilt')-.2;metal(i,1.3,-15,74,-.05,.08);splash(i+.1,1.2,-16,.5);q=w('water','twist')-.2;metal(q,1.6,-13,58,.06,.08);boom(q,-13,1.8)
    # 4 wheels on rails
    x=C_['rails'];s=w('rails','always')-.45;train(x,s+.3,-14,.36);horn2(x+.5,-20);whoosh(s,-18,.7);train(s,C_['joint'],-26,.5);ding(s+.75,84,-19);ratchet(s+.25,s+.9,-28,1500)
    # 5 the photo becomes a model
    x=C_['joint'];clack(x+.06,-13,1700);d=1.4;t=tt(d);put(np.sin(ph(400+1100*t/d))*(.5+.5*np.sin(pi2*22*t))*env(d,.05,.1),x+.55,-26,'room');air(x+.5,x+2,-22,900,7000,.2,.3,3,.4);lap(x+2,C_['bend'],-25);f=w('joint','floating')-.25;riser(f-.9,f,-19);thud(f,-9,1.6,58,24)
    for n in range(3):thud(f+.6+n*.6,-15,.7,70,34)
    # 6 sharp, gentle
    x=C_['bend'];j=w('bend','jump')-.3;g=w('bend','bend',1)-.3;train(x+.1,j,-21,.3);metal(j,1.0,-9,620,-.2,.01);thud(j+.02,-8,1.0,130,45)
    for n in range(10):clack(j+.05+n*.05,-14-n,U(500,2600),U(-.7,.7))
    thud(j+.75,-9,1.2,80,30);train(g+.1,C_['idea'],-21,.3);ding(g+.35,81,-19);ding(g+.47,86,-20)
    # 7 hologram
    x=C_['idea'];b=w('idea','track',1)-.3;l=w('idea',"let's")-.35;t=tt(2.4);put(np.sin(ph(180+240*(t/2.4)))*(.6+.4*np.sin(pi2*9*t))*env(2.4,.5,.6),x,-25,'hall')
    for n in range(5):servo(l-1.6+n*.16,l-.6+n*.1,-24,120+n*30,50,.6*(-1)**n)
    boom(b,-12,2);ding(b+.05,86,-20);riser(l,C_['wings'],-20)
    # 8 worksite
    x=C_['wings'];siteb(x,w('bearings','bowl')-1.1,-26);servo(x+.1,x+3.6,-21,70,25);thud(x+2.0,-8,1.6,75,28);metal(x+2.0,1.6,-16,150,-.03,.01);thud(x+3.8,-7,1.8,70,26);metal(x+3.8,1.8,-15,130,-.03,.01);h=w('wings','hinge')-.35;whoosh(h,-20,.8);lock(h+.45,-9,220)
    x=C_['bearings'];b=w('bearings','bowl')-1.1
    for n in range(34):clack(x+.15+(b-x-.5)*n/34,-19,1200+(n*37%9)*110,.8*np.sin(n));tine(74+(n*5%12),x+.15+(b-x-.5)*n/34,-32)
    whoosh(b,-17,.9);s=w('bearings','slide')-.3;i=w('bearings','tilt')-.2;m=w('bearings','settles')-.3;metal(s-.25,.8,-14,300,.01,.01);thud(s-.1,-11,.8,95,45)
    for n in range(5):air(s+n*.75,s+n*.75+.6,-21,500,4200,.2,.3,2,.6*(-1)**n)
    metal(i,.9,-20,210,.08,.05);ding(m+.5,79,-18);ding(m+.62,86,-19)
    x=C_['bars'];siteb(x,C_['xray'],-27)
    for n in range(17):thud(x+.35+2.1*n/17,-14,.4,130,70);metal(x+.35+2.1*n/17,.5,-22,340+n*14,-.02,.004,.7*np.sin(n))
    x=C_['lay'];metal(x,2.4,-14,240,.03,.5);air(x,x+2.3,-17,300,3200,.4,.3,1.4,.6);lock(x+2.3,-7,180);boom(x+2.32,-10,2.2);riser(x+2.4,C_['xray'],-21)
    # 9 X-ray, slow motion
    x=C_['xray'];z=C_['eight'];wv=w('xray','wave')-.3;h=w('xray','hinge')-.3;b=w('xray','bearings')-.3;g=w('xray','one')-.3;t=tt(1.2);put(np.sin(ph(1500*np.exp(-2.4*t)+60))*env(1.2,.02,.5),x+.2,-17,'hall');d=z-x;t=tt(d);put(st(lambda:sum(q*np.sin(pi2*f*(1+U(-.002,.002))*t+U(0,6)) for f,q in((49,1),(73.4,.6),(98,.4),(147,.2))))*env(d,1,1)[:,None],x,-22,'hall');swell(wv-.3,wv+1.3,-12);splash(wv+.3,2.6,-14);metal(h,2.4,-15,66,.05,.5);thud(h+.3,-12,1.2,70,30)
    for n in range(8):air(b+n*.28,b+n*.28+.5,-23,700,5200,.15,.25,2.4,.8*np.sin(n*2))
    riser(g-.2,g+1.0,-18);boom(g+1.1,-9,3)
    for n in range(17):tine(74+(0,4,7,9,12,16,19)[n%7],g+.1+n*.06,-27)
    # 10 eight
    x=C_['eight']
    for n in range(4):thud(x+.25+n*.12,-12,.7,90,42);ding(x+.25+n*.12,79+n*2,-23)
    a=w('eight','two')-.2;b=w('eight','eight')-.25;pop_(a,-16,560);boom(b,-9,2.4);ding(b,86,-18);lap(x,C_['test'],-27)
    # 11 desert
    x=C_['test'];z=C_['weight'];train(x,z+.2,-15,.27);air(x,z,-25,250,2200,.5,.5,1.3,.7);r=w('test','real')-.3;horn2(r+.3,-19);f=w('test','fifty')-.35
    for n in range(18):blip(f+n*.045,-29,800+n*40)
    boom(f+.9,-13,1.8)
    # 12 the breakdown
    x=C_['weight'];gr=w('weight','gravel')-.3;sq=w('weight','squeezed')-.3;lock(x+.3,-10,200);servo(x+.3,x+1.8,-20,80,90);lap(x,C_['end'],-28);q=w('weight','six')-.2;thud(q,-9,1.6,60,26)
    for n in range(80):clack(gr+n*.032+U(0,.03),-24-U(0,6),U(900,3600),U(-.9,.9))
    air(gr,gr+2.4,-20,1200,7000,.2,.6,2,.5);riser(gr+.4,gr+2.4,-22);ratchet(sq,sq+.9,-19,700);metal(sq,2.2,-12,92,.10,.3)
    for n in range(12):metal(sq+n*.05,.9,-23,200+n*30,.05,.01,.7*np.sin(n))
    thud(sq+1.0,-8,1.6,70,26)
    # 13 home and up
    x=C_['end'];up=x+3.1;train(x,up+.3,-16,.4);lap(x,up+.3,-24);horn2(x+.9,-20);riser(up-.6,up+1.6,-17);air(up-.2,D,-15,60,1400,1.4,.02,2.6,.8);whoosh(up+.2,-14,2.2)
    for n in range(10):ping(up+.8+n*.2,-27,880*2**((0,4,7,12,16)[n%5]/12),.7*np.sin(n))
fx()
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/rl-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=12.5"),("V=1.3*vo","V=1.42*vo"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.15,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
a_="# voice activity from";assert a_ in B_;B_=B_.replace(a_,"for z_ in(X,M):z_[:PAD]+=z_[N:N+PAD];z_[N:]=z_[:PAD]\n"+a_)          # tails past the end ring on over the beginning
a_="f=int(.02*SR);m[-f:]*=np.linspace(1,0,f)[:,None]";assert a_ in B_;B_=B_.replace(a_,"")
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
r_=lambda x,l:20*np.log10(np.sqrt((x[int(l['a']*SR):int(l['b']*SR)]**2).mean())+1e-9)
print('score minus effects dB:',' '.join(f"{l['id']}:{r_(duck(M,.20,.60)[:N] if len(M)==len(sp) else M,l)-r_(1.25*B['dry']+1.7*B['room']+1.3*B['hall'],l):.0f}" for l in J['lines']))
