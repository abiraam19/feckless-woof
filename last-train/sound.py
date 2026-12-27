"""Last Train: every sound, built in code and placed by line, word and shot time (nothing in fixed seconds), so it follows the voices.
usage: sound.py  -> out/mix.wav, out/hits.json.  Instruments come from tilt-shift/thriller.py."""
import sys,os,json,subprocess,re,time
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
t00=time.time();H=os.path.dirname(os.path.abspath(__file__));J=json.load(open(H+'/timeline.json'));SR=48000;D=J['dur'];N=int(D*SR);PAD=SR*8
LN={l['id']:l for l in J['lines']};T=lambda k:LN[k]['a'];E=lambda k:LN[k]['b']
def W(k,i):          # time of a word: by number, or by its first letters
    if isinstance(i,str):i=next(n for n,w in enumerate(LN[k]['text'].lower().split()) if w.strip('.,?!').startswith(i))
    w=LN[k]['w'];return w[min(i,len(w)-1)]
s_=open(H+'/film.py').read();exec(re.search(r'^CUT=\[.*?\)\]\n',s_,re.S|re.M).group(0));SH={}
st_=[0. if q is None else round((T(l)-q)*24)/24 for n,m,l,q in CUT]+[D]
for i,c in enumerate(CUT):SH[c[0]]=(st_[i],st_[i+1])
src=open(H+'/../tilt-shift/thriller.py').read();exec(src[src.index('rg=np.random'):src.index('# ---------------- voice')])
HIT=[]
def hit(t,k=1.):HIT.append(dict(t=round(float(t),3),k=k))
# ---------------- 80s synths
def saw(f,ph0=0):return 2*((np.cumsum(f)/SR+ph0)%1)-1
def pad(a,z,db,ms,cut_=1100,fi=.5,fo=.4,open_=0,bus='mus'):
    d=z-a
    if d<.1:return
    t=tt(d);u=t/d
    def side():
        y=sum(saw(np.full(len(t),mh(m)*(1+U(-.006,.006))),U(0,1)) for m in ms for _ in(0,1));lo=flt(y,'low',cut_)
        return lo if not open_ else lo*(1-u**2)+flt(y,'low',cut_*4)*u**2
    put(st(side)*env(d,min(fi,d/2),min(fo,d/2))[:,None],a,db,bus)
_pl={}
def pluck(m,c,d=.32):
    if (m,c) not in _pl:t=tt(d);f=np.full(len(t),mh(m));y=saw(f*1.004)+saw(f*.996,.3)+.5*np.sign(np.sin(pi2*mh(m-12)*t));w=np.exp(-t*22);_pl[m,c]=(flt(y,'low',c*2.6)*w+flt(y,'low',c*.7)*(1-w))*np.exp(-t*7)*env(d,.002,.03)
    return _pl[m,c]
def lay(items,a,z,db,bus='mus',tail=1.):      # many short sounds on one strip, then placed as one
    n=len(tt(z-a+tail));b=np.zeros((n,2))
    for at,y,g,p in items:
        i=int((at-a)*SR)
        if i<0 or i>=n:continue
        q=(p+1)*np.pi/4;y=y[:n-i];b[i:i+len(y),0]+=y*g*np.cos(q);b[i:i+len(y),1]+=y*g*np.sin(q)
    if b.any():put(b,a,db,bus)
def arp(a,z,db,roots,bt=.25,pat=(0,12,7,12,15,12,7,3),c0=700,c1=2600,bar=8):
    I=[];k=0
    while a+k*bt<z-.04:
        u=k*bt/(z-a);R=roots[(k//bar)%len(roots)];c=int(round((c0*(c1/c0)**u)/200)*200);I.append((a+k*bt,pluck(R+pat[k%len(pat)],c),1 if k%4==0 else .72,.45*np.sin(k*.9)));I.append((a+k*bt+bt*1.5,pluck(R+pat[k%len(pat)],c),.22,-.6*np.sin(k*.9))) if a+k*bt*1.0+bt*1.5<z else 0;k+=1
    lay(I,a,z,db,tail=.3)
def snare(big=1.):t=tt(.34);y=nz(.34,180,7000)*np.where(t<.2*big,np.exp(-t*4),np.exp(-t*4)*np.exp(-(t-.2*big)*70))+1.2*np.sin(ph(170+130*np.exp(-t*50)))*np.exp(-t*18);return np.tanh(1.6*y)
def kick():t=tt(.42);return np.tanh(2.6*np.sin(ph(48+150*np.exp(-t*38)))*np.exp(-t*8.5))+.25*nz(.42,1500,6000)*np.exp(-t*220)
def hat():return nz(.06,6000,14000)*np.exp(-tt(.06)*70)
def tom(h):t=tt(.5);return np.tanh(2.2*np.sin(ph(h*(1+.8*np.exp(-t*20))))*np.exp(-t*7))+.2*nz(.5,300,3000)*np.exp(-t*40)
def beat(a,z,db,bt=.5,K=(0,2),S=(1,3),hats=1,toms=0):
    I=[];k=0
    while a+k*bt<z-.05:
        x=a+k*bt
        if k%4 in K:I.append((x,kick(),1.15,0))
        if k%4 in S:I.append((x,snare(),.75,.1))
        if hats:I+= [(x,hat(),.22,.4),(x+bt/2,hat(),.34,-.4)]
        if toms and k%2:I+=[(x+bt*.5,tom(95),.7,-.5),(x+bt*.75,tom(74),.8,.5)]
        k+=1
    lay([i for i in I if i[0]<z-.04],a,z,db,tail=.5)
def bline(a,z,db,roots,bt=.25,bar=8,off=0):
    I=[];k=0
    while a+k*bt<z-.04:R=roots[(k//bar)%len(roots)]+off;I.append((a+k*bt,_bs(R+(12 if k%8 in(3,6) else 0)),1 if k%4==0 else .75,0));k+=1
    lay(I,a,z,db,tail=.2)
_b={}
def _bs(m):
    if m not in _b:t=tt(.26);y=saw(np.full(len(t),mh(m)))+saw(np.full(len(t),mh(m)*1.007),.4);w=np.exp(-t*18);_b[m]=np.tanh(1.7*(flt(y,'low',240)*(1-w)+flt(y,'low',1300)*w+.9*np.sin(pi2*mh(m)*t)))*env(.26,.003,.06)
    return _b[m]
def lead(m,at,d,db,p=0):t=tt(d);f=mh(m)*(1+.006*np.sin(pi2*5.2*t)*np.clip(t*2-.4,0,1));put(flt(saw(f)+saw(f*1.005,.4)+.6*np.sin(ph(f/2)),'low',2400)*env(d,.06,min(.5,d/2)),at,db,'mus',p)
def tune(a,notes,db,bt=.5,fn=piano,**k):
    for q,m in notes:fn(m,a+q*bt,db,**k)
# ---------------- the train
CH=[None]*6
for i in range(6):
    t=tt(.42);n=nz(.42,130,900)+.75*nz(.42,900,4500)*np.exp(-t*9);CH[i]=(n*np.exp(-t*(8.5+i*.5))*env(.42,.012,.08)+1.1*np.sin(ph(52+40*np.exp(-t*25)))*np.exp(-t*11))
CK=[modes(.3,(210*q,430*q,910*q,1730*q,2900*q),20,.05)+.5*nz(.3,900,6000)*np.exp(-tt(.3)*120) for q in(1,1.08,.93)]
JT=[modes(.22,(88*q,150*q,263*q,520*q,1240*q),24,.05)+.6*nz(.22,200,2600)*np.exp(-tt(.22)*70) for q in(1,1.05,.95)]
def train(a,z,r0,r1,db,near=1.,inside=False,bus='room',clat=1.,fi=.25,fo=.15,p0=0,p1=0,slip=0):    # r = chuffs per second (4 to a wheel turn)
    I=[];x=a;k=0
    while x<z-.05:
        u=(x-a)/(z-a);r=r0+(r1-r0)*u;p=p0+(p1-p0)*u;I.append((x,CH[(k*5+k//4)%6],(1.25,.8,1.,.8)[k%4],p))
        if k%4==2:I.append((x+.05,CK[k//4%3],.42*clat,p+.2))
        x+=1/r;k+=1
    x=a+.1;k=0
    while x<z-.05 and clat:u=(x-a)/(z-a);r=max(.6,r0+(r1-r0)*u);s=min(1.6,3.6/r);I+=[(x,JT[k%3],.6*clat,p0+.3),(x+.17*s,JT[(k+1)%3],.75*clat,p0+.1)];x+=s;k+=1
    n=len(tt(z-a+.4));b=np.zeros((n,2))
    for at,y,g,p in I:
        i=int((at-a)*SR);y=y[:max(0,n-i)];q=(np.clip(p,-1,1)+1)*np.pi/4;b[i:i+len(y),0]+=y*g*np.cos(q);b[i:i+len(y),1]+=y*g*np.sin(q)
    d=(n+.5)/SR;roll=flt(rg.normal(size=(n,2)),'band',[45,320])*(.22*near);b=b+roll
    if inside:b=flt(b,'low',750)
    put(b*env(d,min(fi,d/2),min(fo+.1,d/2))[:,None],a,db,bus)
def whistle(at,d,db,ch=(62,65,69,74),bus='hall',p=0,bend=0.,dirty=.25):
    t=tt(d);u=t/d;e=np.clip(t/.09,0,1)**.7*env(d,.03,.35);f=1-.09*np.exp(-t*16)+bend*u**2-.10*np.clip((t-d+.35)/.35,0,1)**2;y=0
    for i,m in enumerate(ch):h=mh(m+12)*f*(1+.004*np.sin(pi2*(5+i*.3)*t+i));q=ph(h);y=y+(np.sin(q)+.45*np.sin(2*q+.4)+.28*np.sin(3*q)+.12*np.sin(4*q))*(1+.12*nz(d,8,40)/1.)
    put(np.tanh(.6*y)*e+dirty*nz(d,900,7000)*e,at,db,bus,p)
def steam(at,d,db,p=0,bus='room',sharp=1):t=tt(d);put(st(lambda:(nz(d,700,11000)+.6*nz(d,120,700))*(1-np.exp(-t*(160 if sharp else 8)))*np.exp(-t*2.6/d)*env(d,.002,d*.35)),at,db,bus,p)
def squeal(at,d,db,p=0):t=tt(d);u=t/d;put(sum(g*np.sin(ph(h*(1-.05*u+.004*np.sin(pi2*7*t))))*uniform_filter1d(wob(d,.1,1,26),500) for h,g in((1480,1),(2210,.8),(3190,.6),(4420,.35)))*env(d,.12,.4)+.5*nz(d,1800,6000)*env(d,.1,.3)*uniform_filter1d(wob(d,.3,1,30),400),at,db,'room',p)
def shovel(at,db,p=0):put(np.concatenate([nz(.22,700,5000)*np.linspace(.2,1,len(tt(.22)))**2,np.zeros(int(.1*SR)),nz(.5,250,3800)*np.exp(-tt(.5)*8)*(wob(.5,.1,1.5,60))]),at,db,'room',p)
def fire(a,z,db):
    d=z-a;y=.35*nz(d,60,420)*uniform_filter1d(wob(d,.4,1,5),4000);I=[];x=0
    y=y.copy()
    while x<d-.05:i=int(x*SR);w=int(U(.004,.02)*SR);y[i:i+w]+=rg.normal(size=min(w,len(y)-i))*np.exp(-np.arange(min(w,len(y)-i))/w*4)*U(.3,2.2);x+=rg.exponential(.09)
    put(flt(y,'low',6500)*env(d,.4,.3),a,db,'room')
def projector(a,z,db):clack(a,db+6,900);thud(a+.02,db+7,.5,120,60);air(a,z,db,90,900,.3,.1,8,.8);buzz(a,z,db-7,100,.2)
# ---------------- the dead, and the dog
VOW=((640,1150,2500),(420,900,2300),(560,820,2400),(380,1400,2500))
def moan(at,d,db,h=85,p=0,bus='hall',wet=.4):
    t=tt(d);u=t/d;f=h*(1+.28*np.sin(np.pi*u**.7)-.15*u)*(1+.05*uniform_filter1d(wob(d,-1,1,18),1800));g=np.clip(saw(f,U(0,1)),-1,.6)*(1+.6*np.sign(np.sin(ph(f/2))))*uniform_filter1d(wob(d,.35,1.2,24),900)+wet*rg.normal(size=len(t));a_,b_=VOW[rg.integers(4)],VOW[rg.integers(4)]
    F=lambda v:sum(flt(g,'band',[c*.85,c*1.17])*k for c,k in zip(v,(1,.8,.45)));put(np.tanh(2.2*(F(a_)*(1-u)+F(b_)*u)/.3)*np.sin(np.pi*u**.6)**.8,at,db,bus,p)
def horde(a,z,db,per=2.5,bus='hall'):
    x=a
    while x<z-.3:moan(x,min(z-x+.2,U(.9,2.2)),db+U(-5,0),U(58,135),U(-.9,.9),bus,U(.3,.9));x+=rg.exponential(1/per)+.05
def growl(at,d,db,p=0):t=tt(d);f=62*(1+.25*np.sin(np.pi*t/d))*(1+.12*uniform_filter1d(wob(d,-1,1,60),300));g=saw(f)*(.55+.45*np.sin(ph(np.full(len(t),27.))))+.5*rg.normal(size=len(t));put(np.tanh(2.5*(flt(g,'band',[180,520])+.6*flt(g,'band',[850,1600])+.25*flt(g,'band',[2200,3600])))*env(d,.15,.2),at,db,'room',p)
def bark(at,db,p=0):t=tt(.24);f=250+330*np.exp(-t*16);g=saw(f)+.7*rg.normal(size=len(t));put(np.tanh(3*(flt(g,'band',[380,900])+.7*flt(g,'band',[1100,2300])))*env(.24,.008,.13),at,db,'room',p)
def whine(at,d,db):t=tt(d);q=ph(780+260*np.sin(np.pi*t/d)+25*np.sin(pi2*7*t));put((np.sin(q)+.4*np.sin(2*q))*env(d,.15,.25),at,db,'room',-.2)
def ui(at,db=-25,h=1900):tick(at,db,h);put(np.sin(pi2*h*.75*tt(.09))*np.exp(-tt(.09)*40),at+.02,db-3,'room')
def wind(a,z,db):air(a,z,db,180,1500,.6,.4,.5,.3)
S=lambda n:SH[n];MIN=(38,34,41,36);DM=(0,7,12,15)
def pads(a,z,db,roots=MIN,L=2.,cut_=1000,maj={34:1,41:1,36:1}):
    k=0
    while a+k*L<z-.15:R=roots[k%len(roots)];x=a+k*L;e=min(z,x+L+.2);pad(x,e,db,[R,R+12,R+19,R+24+(4 if R in maj else 3)],cut_,.25,.25);k+=1
# ================= the film
# --- hook: rule one. the engine comes straight at us
a,z=S('hook');ps=E('a3')+.28;thud(.05,-9,2.2);braam(.08,-12,26,2.8);hit(.08,.7);whistle(.35,min(1.6,T('a2')-.4),-15,p=-.2);swell(a,ps-.12,-15,36);train(a+.1,ps-.1,3,6.5,-15,1.2,fi=.3,p0=-.2);horde(a+.3,ps-.1,-21,2.2)
arp(a+.1,ps-.12,-22,(38,),.25,(0,0,12,0,3,0,7,0),300,1900);[heart(x,-15) for x in np.arange(.6,ps-.6,.85)];swarm(T('a3')-.2,ps-.12,-20,(62,63,69,70),5,.4,.02);suck(ps,.7,-12);cut(ps-.12,ps)
scare(ps,-6,z-ps+.8);whistle(ps+.02,max(.8,z-ps+.3),-10,(62,66,69,74),p=.3,bend=-.06);train(ps,z,8,8,-10,1.6,p0=-1,p1=1);steam(ps,1.,-12,.4);hit(ps,1.)
# --- cab: warm, close, uneasy
a,z=S('cab');train(a,z,4.2,4.2,-21,.8,True);fire(a,z,-25);pads(a,z,-25,(38,34));tune(a+.2,((0,62),(1.5,65),(3,69),(5,67),(7,65),(9,62)),-22);clack(a+.15,-18,500);clack(W('b2',2)-.1,-22,900,.3);whine(max(a,T('b2')-.75),.7,-25);growl(min(E('b2')-.1,z-.8),.8,-20)
# --- highway
a,z=S('highway');thud(a,-10);hit(a,.4);horde(a+.2,z,-18,3.2);dread(a,z,-20,41,.6);strings(a,z,-22,(50,57,62,63),1.,.1,2200,.5,2.);wind(a,z,-27);buzz(W('b4',0),z,-31,410,.3);[put(np.sin(ph(np.where((tt(.5)%.5)<.25,620,470)))*env(.5,.01,.02),x,-29,'hall',.6) for x in np.arange(T('b4'),z-.5,.5)];swell(T('b4'),z-.05,-17,38);braam(W('b3','dead'),-15,26,2.2);beat(T('b4'),z-.1,-20,.5,(0,1,2,3),(),0,1)
# --- run: we found a train
a,z=S('run');b=S('exploded')[1];whoosh(a-.25,.6,-14);whistle(E('b5')-.05,1.1,-13,p=.2);train(a,z,7,7.5,-12,1.4,p0=-.5,p1=.5);thud(a,-9);hit(a,.6)
# --- exploded: adventure pulse
x0=a;a,z=S('exploded');stop=W('c4','very')-.05
for x,e,c0,c1,l in((x0,T('c2'),500,1400,-23),(T('c2'),T('c3'),1200,2800,-22),(T('c3'),stop,1600,3200,-22)):arp(x,e,l,(50,46,53,48),.25,(0,12,7,12,15,12,19,12),c0,c1)
bline(x0,stop,-20,(26,34,29,36),.25);pads(x0,stop,-25,MIN,2.,1200);beat(x0,stop,-17.5,.5);train(a,stop,4,4,-23,.8)
def part(x,db=-14,h=420):whoosh(x-.3,.45,db-3);clack(x,db,h);thud(x,db+1,.7,120,45);ui(x+.12)
part(a+.1);[ (part(W('c1',i),-14,h),) for i,h in(('fire',420),('water',560),('steam',700))];put(nz(.8,90,2600)*np.exp(-tt(.8)*3.5),W('c1','fire'),-15,'room');put(nz(.7,400,2500)*wob(.7,0,1,24)*env(.7,.05,.3),W('c1','water')+.05,-18,'room',-.3);steam(W('c1','steam'),1.,-14,.3)
part(W('c2','firebox'),-16);part(W('c2','boiler'),-16,300);steam(W('c2','pressure.'),.8,-17) if 0 else steam(W('c2','into'),.8,-18);[clack(W('c2','pistons')+k*.22,-18+(k%2),360,.3) for k in range(5)];[clack(x,-19,800,-.3) for x in np.arange(W('c2','wheels'),T('c3')-.1,.18)]
part(T('c3')+.15,-13,260);bang(W('c3','standing'),-13);moan(W('c3','standing')+.05,.6,-17,140);[ui(W('c4',i),-25,1500) for i in('tender','carries')];shovel(W('c4','carries')-.1,-19);shovel(W('c4','all'),-19,.3)
suck(stop,.5,-16);thud(stop+.02,-10,2.4,90,28);braam(E('c4')+.05,-13,24,1.6);bang(W('c4','coffin'),-11);creak(stop+.1,z-stop,-22);hit(W('c4','coffin'),.6);dread(stop,z,-22,41,.3)
# --- map
a,z=S('map3d');whoosh(a-.2,.7,-15);thud(a,-13,1.4);arp(a,z-.05,-23,(50,46,43,45),.25,(0,7,12,15,12,7,12,3),600,2200);bline(a,z-.05,-20.5,(26,34,31,33),.25);pads(a,z,-25,(38,34,31,33));beat(a,T('d2'),-19,.5);beat(T('d3'),z-.15,-18,.5,(0,1,2,3),(3,),1,1);[ui(a+.4+k*.22,-25,1300+k*140) for k in range(8)];horde(T('d2'),z,-20,2.4);[step(x,-19,.4*(-1)**i,False) for i,x in enumerate(np.arange(T('d2'),T('d3'),.52))]
w=W('d3','three');[ (thud(w+k*.32,-13+k,.9,100,40),ui(w+k*.32,-22,900)) for k in range(3)];swell(T('d3'),z-.03,-17,40)
# --- forest, tunnel
a,z=S('forest');tn=W('e1','tunnels')-.15;train(a,tn,8,8.5,-13,1.3,p0=-.2,p1=.2);thud(a,-11);hit(a,.4);[whoosh(x,.28,-20,300,4500,.8*(-1)**i) for i,x in enumerate(np.arange(a+.1,tn,.31))];bline(a,tn,-19.5,(26,29),.25);beat(a,tn,-19,.5,(0,1,2,3),(1,3));moan(a+.8,.8,-16,120,-.7);whoosh(tn-.25,.5,-11,80,1800);train(tn,z,8.5,8,-12,2,p0=0,bus='hall');dread(tn,z,-19,37,.3);whistle(W('e1','forest')+.35,.8,-16,p=.4)
# --- bridge
a,z=S('bridge');train(a,z,4.5,3.2,-20,.7);wind(a,z,-21);air(a,z,-19,28,120,.3,.1,2);[creak(x,U(.8,1.5),-18+U(-3,1),p=U(-.7,.7)) for x in np.arange(a+.4,z-.8,1.25)];dread(a,z,-19,36.7,1.2);swarm(T('e3'),z,-21,(57,58,63,64),6,1.5,.02);growl(W('e3','moss'),1.1,-17,-.2);growl(W('e3','growling')-.05,1.6,-13,-.2);[heart(x,-15) for x in np.arange(E('e2')+.1,S('climb')[1]-1.5,.78)];[tick(a+1.6+k*.9,-27,700,-.5,'hall') for k in range(4)]
# --- climb
a,z=S('climb');sc=E('e4')+.38;[clack(x,-19+U(-2,2),260,U(-.6,.6),'hall') for x in np.arange(a,sc-.25,.3)];moan(a+.1,sc-a-.3,-17,64,0,'room',.9);dread(a,sc-.25,-18,33,.2);cut(E('e4')+.08,sc);scare(sc,-6,2.6);moan(sc,1.2,-9,150,.1,'room',.9);moan(sc+.05,1.3,-11,96,-.4);train(sc,z,6,7,-14,1.3);bark(sc+.35,-12);bark(sc+.68,-12);hit(sc,1.)
# --- supplies: a projected model, and despair
a,z=S('supplies');out=W('f2','goes')+.35;projector(a,out,-27);pads(a,out,-24,(38,34,31,33),2.6,700);tune(a+.3,((0,74),(1,69),(2.2,65),(5.2,70),(6.2,65),(7.4,62),(10.4,67),(11.4,62),(12.6,58)),-20);[ (ui(W('f1',i),-22,1100),thud(W('f1',i),-17,.6,90,45)) for i in('one','quarter','coal')];strings(a+2,out,-25,(50,53,57),2,.05,1300);horde(W('f1','coal'),out,-26,1.);heart(T('f2'),-15);heart(T('f2')+.8,-14)
clack(out,-9,420);t=tt(1.1);put(np.sin(ph(210*np.exp(-t*2.6)+30))*np.exp(-t*2),out,-15,'room');thud(out,-10,1.6,80,28);cut(out+.95,z) if z-out>1.1 else None;hit(out,.5)
# --- stare
a,z=S('stare');wind(a,z,-23);train(a,z,3.4,3.4,-24,.7,True);fire(a,z,-29);pad(a,z,-26,(38,45,50),500,1.2,.3);whine(W('g1','moss')-.35,.55,-24);growl(W('g1','dark'),1.4,-20);[heart(x,-17) for x in np.arange(a+.5,z-.3,1.)];tine(86,E('g1')+.05,-24);strings(T('g1')+1.5,z+.2,-26,(69,76),1.5,.2,2600)
# --- tower: a light
a,z=S('tower');lt=W('g2','light')-.1;pads(a,z,-23,(34,41,36,38),1.9,900);thud(lt,-12,2.,80,34);clack(lt,-13,300,.2,'hall');put(st(lambda:nz(1.6,500,5000))*env(1.6,.5,1)[:,None],lt-.4,-22,'hall');choir(lt,z,-21,(58,65,70,74),.5,.4);strings(lt,z,-21,(58,65,70,77),1.2,.2,2600,0,1.5);arp(lt+.1,z-.1,-24,(58,53,60,62),.25,(0,7,12,16,12,7,12,16),800,3200);wind(a,z,-26);train(a,z,3.4,3.4,-23,.8)
def lamp(x,d):t=tt(d);put(np.tanh(2*np.sin(pi2*784*t))*env(d,.004,.01),x,-19,'hall',.2);clack(x,-17,650,.2,'hall')
for w,d,g in((W('g3',0),.07,.135),(W('g3',2),.2,.27),(W('g3',4),.07,.135)):[lamp(x+k*g,d) for k in range(3) for x in [w+.02]]
thud(W('g3','alive'),-13,1.6);horde(a+.5,z,-25,1.4)
# --- brake
a,z=S('brake');sl=W('g4','so')-.05;train(a,sl,5,4.8,-17);[heart(x,-15) for x in np.arange(a+.2,sl,.7)];pad(a,sl,-22,(38,45,50,53),700,.4,.05);clack(sl,-9,300);squeal(sl+.05,z-sl+.5,-15,.2);train(sl,z,4,1.9,-15,1.2);steam(sl+.1,1.2,-14,-.4);thud(sl,-10);swell(sl,z,-16,38);hit(sl,.6)
# --- reach: the biggest moment
a,z=S('reach');gr=E('h2')+.16;train(a,gr-.1,1.9,2.3,-17,1.1);[step(x,-15+U(-2,1),.25*(-1)**i) for i,x in enumerate(np.arange(a,gr-.15,.2))];horde(a,gr-.12,-16,4.);[breath(x,.26,-22,i%2==0,-.2) for i,x in enumerate(np.arange(E('h1'),gr-.3,.3))]
bline(a,gr-.14,-18.5,(26,26,34,34,31,31,33,33),.1875,8);arp(a,gr-.14,-21,(50,46,43,45),.1875,(0,12,15,12,19,12,15,12),900,4200);beat(a,gr-.6,-16.5,.375,(0,1,2,3),(1,3),1,1);strings(a,gr-.13,-19,(62,65,69,74),1.,.02,3200,.5,1.6);swarm(T('h2'),gr-.13,-20,(62,65,69,74),7,2,.02);bark(E('h1')+.1,-13);bark(E('h1')+.42,-13);whistle(E('h1')+.05,.9,-17,p=-.4);suck(gr,.8,-10);cut(gr-.13,gr)
thud(gr,-5,2.4,130,32);clack(gr,-9,260);put(nz(.14,150,1800)*np.exp(-tt(.14)*40),gr,-9,'dry');hit(gr,1.);e=z+.5;pad(gr,e,-13.5,(34,46,53,58,62,65),1500,.01,.7,1);choir(gr,e,-14,(58,62,65,70,74),.03,.7);strings(gr,e,-14,(58,65,70,74,77),.03,.7,3800);lead(77,gr,.9,-15);lead(81,gr+.55,1.4,-15);[put(tom(h),gr+.0+k*.14,-14,'mus',.4*(-1)**k) for k,h in enumerate((90,80,70,60))];train(gr,z,2.6,4.5,-15,1.2);bark(gr+.75,-15);steam(gr+.15,1.2,-16,.4)
# --- fire: June
a,z=S('fire');MEL=((0,69),(1,74),(2,77),(3.5,76),(5,74),(6,70),(8,69),(9,72),(10,77),(11.5,74),(13,72),(14,69))
train(a,z,3.6,3.6,-24,.8,True);fire(a,z,-22);pads(a+.2,z,-24,(34,41,36,38),2.,850);tune(a+.35,MEL,-19.5);strings(a+1,z,-26,(58,65,69),1.5,.4,1500);clack(W('i2','beans')-.1,-24,1500,.3)
# --- talk
a,z=S('talk');bad=E('j3')+.12;train(a,z,3.6,3.6,-25,.8,True);fire(a,z,-23);pad(a,T('j2'),-24,(46,53,58,62),800,.4,.4);tune(a+.3,((0,70),(1.5,74),(3,72),(5,69)),-22);dread(T('j2'),z,-23,38,.8);thud(bad,-9,2.2,90,28);braam(bad,-14,25,1.6);horde(bad,z+.3,-20,3.);hit(bad,.5)
# --- plan: heist
a,z=S('plan');projector(a,z,-28);wh=W('k1','whistle')-.05;s6=W('k2','six');arp(a+.05,z-.05,-23,(50,50,46,45),.25,(0,0,12,0,10,0,7,3),500,1800);bline(a+.05,z-.05,-20,(26,26,34,33),.25);beat(a+.05,z-.1,-20,.5,(0,),(2,),1);[ (whoosh(x-.2,.35,-19),ui(x,-21,h)) for x,h in((W('k1','plan'),1200),(W('k1','sound'),1500),(W('k1','one'),1300))];whistle(wh,1.2,-15,p=.5);horde(wh+.7,T('k2'),-21,3.);[tick(x,-18+(i%2),2300 if i%2 else 1800,.2) for i,x in enumerate(np.arange(T('k2'),z,.5))];shovel(W('k2','fill'),-19);thud(s6,-13,1.2);pads(a,z,-26,(38,34),2.,800);swell(T('k2'),z,-18,38)
# --- yard
a,z=S('yard');sv=W('k3','seven');[shovel(x,-14,.4*(-1)**i) for i,x in enumerate(np.arange(a+.02,z-.4,.62))];horde(a,z,-16,4.);[tick(x,-15,2300) for x in np.arange(a,sv,.25)];swarm(a,z,-19,(56,57,62,63),7,.8,.02);dread(a,z,-18,35,.2);bang(sv,-8);braam(sv,-12,25,1.4);[put(np.sign(np.sin(pi2*988*tt(.09)))*env(.09,.003,.01),sv+.1+k*.16,-20,'hall') for k in range(6)];beat(a,z,-18,.25,(0,2),(),1);hit(sv,.7)
# --- roof, valve: chaos
a,z=S('roof');b=S('valve')[1];bl=W('l2','straight')-.04;[bang(a+x,-9-k%2,(-.6,.5,0,.4)[k%4]) for k,x in enumerate((.02,.34,.6,1.0,1.35,1.8)) if a+x<z];scare(a,-9,1.6);horde(a,bl-.12,-15,4.5);bline(a,bl-.12,-18,(26,27),.15,8);beat(a,bl-.12,-16,.3,(0,1,2,3),(1,3),1,1);swarm(a+.2,bl-.12,-19,(65,66,71,72),5,.5,.02);arp(a,bl-.12,-22,(50,51),.15,(0,12,6,12,15,12,6,3),1200,4200);[bark(x,-14) for x in(E('l1')+.05,E('l1')+.35)];train(a,bl-.1,2,2.2,-19);hit(a,.8)
clack(W('l2','opened'),-9,420);creak(W('l2','opened')+.05,.5,-15,30,80);swell(W('l2','two'),bl-.1,-14,42);t=tt(1.2);u=t/1.2;put(nz(1.2,1500,8000)*u**2,bl-1.3,-18,'room');cut(bl-.1,bl)
steam(bl,b-bl+1.2,-9,0,'hall');steam(bl,1.4,-9,.5);thud(bl,-6,2.2,140,30);bang(bl,-9);[moan(bl+.15+k*.18,1.1,-14,U(120,210),U(-.8,.8),'hall',.8) for k in range(5)];hit(bl,1.)
# --- wheels: slip, bite, go
a,z=S('wheels');bt_=W('l3','turn')-.05;[train(x,x+.5,13,16,-16,.6,clat=0,fi=.02) for x in(a+.15,W('l3','finally')-.2)];squeal(W('l3','finally')-.1,.8,-18);creak(a,bt_-a,-19,12,40);swell(a,bt_,-15,40);clack(bt_,-9,260);thud(bt_,-7,1.8);hit(bt_,.8);e=S('family')[0];train(bt_,e,2.6,6.5,-12,1.4);whistle(bt_+.35,max(.9,e-bt_-.3),-12,p=.2);beat(bt_,e,-15.5,.5,(0,2),(1,3),1,1);arp(bt_,e,-19,(58,53),.25,(0,7,12,16,19,16,12,7),1500,4500);bline(bt_,e,-18,(34,29),.25);pad(bt_,e+.4,-17,(46,53,58,62,65),1800,.02,.6);choir(bt_,e+.4,-18,(58,65,70,74),.05,.6)
# --- family, dawn
a,z=S('family');train(a,z,5,5,-23,.9,True);fire(a,z,-22);pads(a,z,-23.5,(34,41,36,38),2.,900);tune(a+.2,MEL,-18.5);strings(a,z,-24,(58,62,65),1.2,.3,1700);whine(E('m1')+.05,.4,-27)
a,z=S('dawn');z1=S('ears')[0];train(a,z1,6,6,-19,1.);pads(a,z1,-21,(34,41,36,38),2.,1500);arp(a,z1-.1,-22.5,(58,53,60,62),.25,(0,7,12,16,19,16,12,7),900,3600);bline(a,z1-.1,-20,(34,29,36,26),.25);beat(a+.0,z1-.1,-19,.5,(0,2),(1,3));[lead(m,a+.3+q*.5,d*.5,-20,.15) for q,m,d in((0,74,2),(2,77,2),(4,81,3),(7,79,1),(8,77,2),(10,76,2),(12,74,4)) if a+.3+(q+d)*.5<z1];choir(T('m3'),z1,-20,(58,65,70,74),.8,.2);whistle(E('m3')+.1,1.,-18,p=-.4);strings(T('m3'),z1,-20,(62,65,70,77),1,.2,3000)
# --- ears: everything stops
a,z=S('ears');suck(a,.6,-16);train(a,z,4,4,-30,.5,True);growl(W('n1','lifted')+.2,1.2,-20);[heart(x,-13) for x in np.arange(a+.3,z,.9)];air(a,z,-32,300,1500);hit(a,.3)
# --- behind: the other whistle
a,z=S('behind');wx=E('n2')+.22;dread(a,z,-20,31,1.);wind(a,z,-24);[heart(x,-14) for x in np.arange(a+.2,wx-.2,.85)];cut(E('n2')+.03,wx-.02);e=S('end')[1]
whistle(wx,max(1.7,z-wx+.9),-9,(56,59,62,65),'hall',0,-.10,.4);whistle(wx+.03,max(1.5,z-wx+.7),-13,(55.6,62.4),'hall',-.6,-.14,.3);thud(wx,-9,2.6,70,26);swarm(wx,z+.2,-17,(61,62,67,68),-3,.4,.3);hit(wx,.8)
# --- end
a,z=S('end');bk=z-.7;tl=W('n3',7);train(a,bk-.05,2.4,6.5,-19,1.4,p0=0,bus='hall');dread(a,bk,-19,33,.4);arp(a,bk-.05,-22,(38,),.25,(0,0,12,0,3,0,7,0),400,2600);[heart(x,-15) for x in np.arange(a+.2,tl-.3,.85)];horde(a+.4,bk,-21,2.);bline(tl,bk,-18.5,(26,),.25);thud(tl,-7,2.4,130,30);braam(tl,-9,26,2.4);bang(tl,-11);hit(tl,.9);swell(tl+.3,bk,-12,40);swarm(tl+.4,bk,-16,(62,63,69,70),8,1.,.006);whistle(max(tl+.9,bk-1.5),max(.5,bk-max(tl+.9,bk-1.5)),-15,(56,59,62,65),'hall',0,.05);cut(bk,D+3);hit(bk-.1,1.)
print('placed',round(time.time()-t00),'s',flush=True)
# ================= voices
vo=np.zeros((N+PAD,2));miss=[]
for s in J['seg']:
    f_=f"{H}/dub/{s['p']}.wav"
    if not os.path.exists(f_):
        miss.append(s['p'])
        if not os.environ.get('MOCK'):continue          # MOCK=1: a sample of the same voice stands in, to check the balance early
        x,sr=sf.read(H+'/../voices/'+('5-thriller-narrator.wav' if s['p'][0]=='J' else '2-true-crime-host.wav'));x=np.concatenate([x[np.abs(uniform_filter1d(np.abs(x),2000))>.01]]*6);s=dict(s,s=0,e=s['e']-s['s'])
    else:x,sr=sf.read(f_)
    x=x;x=x if x.ndim==1 else x.mean(1);g=.14/np.sqrt((x[np.abs(x)>.012]**2).mean());x=x[int(s['s']*sr):int(s['e']*sr)]
    if len(x)<sr*.05:continue
    x=resample_poly(x,SR,sr) if sr!=SR else x;f=int(.012*SR);x=x.copy();x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);x=flt(x,'high',70)*g;sh=s['p'] in('J1','J4')
    x=x+(.05 if s['p'][0]=='J' else .2)*flt(x,'band',[110,240])+.20*flt(x,'high',3500);e=np.sqrt(uniform_filter1d(x**2,int(.04*SR)).clip(1e-9));x=x*np.minimum(1.6,(.15/np.maximum(e,.03))**.45)
    x*=.15/np.sqrt((x[np.abs(x)>.012]**2).mean());y=np.stack([x,x],1)
    if sh:
        y=np.concatenate([y,np.zeros((SR,2))]);w=flt(y,'band',[400,3200])
        for k,(dl,g,p) in enumerate(((.115,.34,0),(.24,.20,1),(.39,.11,0))):i=int(dl*SR);y[i:,p]+=g*1.3*w[:-i,p];y[i:,1-p]+=g*.6*w[:-i,1-p]
    i=int(s['at']*SR);n=min(len(y),len(vo)-i);vo[i:i+n]+=y[:n]
# ================= mix
def irv(d,k,lo,hi):x=flt(rg.normal(size=(int(d*SR),2)),'band',[lo,hi])*np.exp(-tt(d)*k)[:,None];x[:int(.012*SR)]=0;return x/np.sqrt((x**2).sum(0))
rev=lambda x,ir:np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)
X=1.25*B['dry']+1.7*B['room']+1.3*B['hall']+.30*rev(B['room'],irv(.9,6,180,6000))+.42*rev(B['hall'],irv(3.6,1.6,90,4200));M=1.35*B['mus']+.28*rev(B['mus'],irv(2.6,2.1,150,5000))
# voice activity from the real recording where there is one, else from the line times
sp=np.sqrt(uniform_filter1d((vo**2).mean(1),7200).clip(0))/.05
for l in J['lines']:
    i,j=int(l['a']*SR),int(l['b']*SR)
    if not vo[i:j].any():sp[i:j]=1
sp=uniform_filter1d(np.clip(sp,0,1),6000)[:,None]
def duck(x,lo,mid):b=flt(x,'band',[280,4200],1);return (x-b)*(1-lo*sp)+b*(1-mid*sp)
Q=duck(X,DL:=.24,DM_:=.60)+duck(M,.20,.60);Q=Q-.38*flt(Q,'low',75,1)+.14*flt(Q,'band',[1200,6000],1)*(1-.8*sp)
# where a line would still be buried, step back a little more, only for that line and only in the voice's range
bp=lambda x:flt(x.mean(1),'band',[300,4000]);Vb=bp(vo);G=np.ones(len(Q));TGT=6.5
Q0=Q
for _ in range(3):      # measured on the finished bed, so the correction is the real one
    b=flt(Q0,'band',[250,4500],1);g_=uniform_filter1d(G,int(.12*SR))[:,None];Q=(Q0-b)*g_**.4+b*g_;Qb=bp(np.tanh(1.35*Q)/1.1)
    for l in J['lines']:
        i,j=int(l['a']*SR),int(l['b']*SR)
        if not Vb[i:j].any():continue
        r=20*np.log10(np.sqrt((Vb[i:j]**2).mean())*1.3/np.sqrt((Qb[i:j]**2).mean()+1e-12));w=slice(max(0,i-int(.05*SR)),j+int(.05*SR));G[w]=np.clip(G[i+(j-i)//2]*10**((r-TGT)/20),.12,1.8)
X=np.tanh(1.35*Q)/1.1
V=1.3*vo+.05*rev(vo,irv(.45,10,200,6000));ts=np.arange(len(X))/SR
for a,b,v in CUTS:X*=np.interp(ts,[a-.006,a,b-.006,b],[1,0,0,1])[:,None]
m=(X+V)[:N];X=X[:N];V=V[:N];f=int(.02*SR);m[-f:]*=np.linspace(1,0,f)[:,None]
def lufs(x):
    p=f'/tmp/lt-{os.getpid()}.wav';sf.write(p,x,SR,subtype='FLOAT');o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;os.remove(p);g=lambda k:float([l for l in o.splitlines() if l.strip().startswith(k)][-1].split()[1]);return g('I:'),g('LRA:')
def limit(x,c=10**(-2./20)):
    u=np.abs(resample_poly(x,4,1,axis=0)).max(1);k=u[:len(u)//4*4].reshape(-1,4).max(1);w=int(.005*SR);return x*uniform_filter1d(minimum_filter1d(np.minimum(1,c/np.maximum(k,1e-9)),2*w+1),w)[:,None]
m=m*10**((-13-lufs(m)[0])/20);k=limit(m);m=limit(m*10**((-14-lufs(k)[0])/20));sf.write(H+'/out/mix.wav',m,SR,subtype='PCM_24')
json.dump(sorted(HIT,key=lambda h:h['t']),open(H+'/out/hits.json','w'))
print('LUFS, range',lufs(m),'nan',bool(np.isnan(m).any()),'peak dB',round(20*np.log10(np.abs(m).max()),1),'length',len(m)/SR,'of',D,'missing voices',sorted(set(miss)),'|',round(time.time()-t00),'s')
Xb,Vb=bp(X),bp(V);print('voice minus bed (300-4000 Hz):',' '.join(f"{l['id']}:{20*np.log10(np.sqrt((Vb[i:j]**2).mean()+1e-12)/np.sqrt((Xb[i:j]**2).mean()+1e-12)):.1f}" for l in J['lines'] for i,j in [(int(l['a']*SR),int(l['b']*SR))] if Vb[i:j].any()))
e=np.sqrt(uniform_filter1d((m**2).mean(1),int(.2*SR)).clip(1e-12));print('shot loudness mean/peak dB:',' '.join(f"{n}:{20*np.log10(np.sqrt((m[int(a*SR):int(b*SR)]**2).mean())+1e-9):.0f}/{20*np.log10(e[int(a*SR):int(b*SR)].max()+1e-9):.0f}" for n,(a,b) in SH.items()))
q=e.copy();top=[]
for _ in range(10):i=int(q.argmax());top.append(i/SR);q[max(0,i-SR*2):i+SR*2]=0
print('ten loudest moments:',' '.join(f"{x:.1f}({next(n for n,(a,b) in SH.items() if a<=x<b+.001)})" for x in sorted(top)))
