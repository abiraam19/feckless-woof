"""Soundtrack: original upbeat track plus effects, all synthesised and placed by word times. Instruments come from tilt-shift/thriller.py and last-train/sound.py."""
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
BT=.5;ST=.125;CH=[(38,(62,66,69,74)),(35,(59,62,66,71)),(31,(59,62,67,71)),(33,(57,61,64,69))];PEN=(62,64,66,69,71,74,76,78,81,83,86)
W_i=lambda w:next(i for i,q in enumerate(LN['lift']['t']) if nm(q).startswith(w))+1
END=D-2.2
def ker(n,at,db,p=0):t=tt(.9);f=mh(n);put((np.sin(pi2*f*t)*np.exp(-t*5)+.4*np.sin(pi2*f*2.76*t)*np.exp(-t*14)+.15*np.sin(pi2*f*5.4*t)*np.exp(-t*30))*env(.9,.002,.1),at,db,'mus',p)
def wood(at,db,h=300,p=0):t=tt(.3);put(modes(.3,(h,h*2.3,h*4.1),26,.04)+.5*nz(.3,200,2500)*np.exp(-t*60),at,db,'room',p)
A=lambda k:LN[k]['a']
Bs,Fl,Cs,Ds,Hu,Es,Fs=A('dig')-.45,W('fail','floods')-.3,A('idea')-.5,A('lake')-.5,W('lake','one')-.35,A('lift')-.5,W('end','put')-.95
MIN=[(35,(59,62,66,71)),(31,(59,62,67,71)),(28,(59,64,67,71)),(30,(58,61,66,70))]
# soft pad under everything: warm in the major parts, darker through the failure
k_=0
while k_*4<D:
    a=k_*4.;z=min(D,a+4.2);R,c=(MIN if Fl<a+1<Cs else CH)[k_%4];pad(max(0,a-.2),z,-25 if not Fl<a+1<Cs else -23,(R+12,)+c,1200,.5,.5);k_+=1
# beat: builds as the story does
x=0;i=0
while x<END-.1:
    b=i%16;dark=Fl<x<Cs;R,c=(MIN if dark else CH)[int(x//4)%4];full=Bs<x<Fl or Hu<x<Fs;lite=Cs<x<Ds
    if not dark:
        if b in(0,8):put(kick(),x,-15.5 if full else -19,'mus')
        if b in(4,12) and full:clap(x,-25,.1)
        if full:shk(x,-34+(3 if b%4==2 else 0),.3)
        if b in((0,3,6,10,14) if full else (0,8)):bass(R+(12 if b==14 else 0),x,-18.5,.2)
        if b%2==0 or (full and b in(3,11)):(mar if lite or x<Bs else ker)(c[(i//2*3)%4]+(0 if lite else 12),x,-23.5,.4*(-1)**i)
    else:
        if b==0:put(kick(),x,-17,'mus');bass(R,x,-19,.6)
        if b in(0,6,12):mar(c[(i//2)%4],x,-26,.4*(-1)**i)
    x+=ST;i+=1
for n,q_ in enumerate((62,69,74,78,81,86)):ker(q_,END+n*.09,-17)
thud(END,-17,1.4,80,33)
# ---------------- effects
def whoosh(at,db,d=1.0):swell(at-d*.6,at+.1,db);air(at-.1,at+d*.7,db-4,300,3000,.05,.5,3,.4)
def shatter(at,db):
    for n in range(26):ker(84+(n*7)%20,at+.02+rg.random()*.55,db-6-rg.random()*6,U(-.8,.8));clack(at+rg.random()*.5,db-3,1800+rg.random()*1500,U(-.8,.8))
for a in(Bs,Cs,Ds,Es,Fs):whoosh(a,-21)
# hook: triangles flipping, the ship meets the mountain
for n in range(40):pop_(.95+n*.075,-31,350+n*12,.7*np.sin(n*1.7))
for n in range(8):land(W('hook','mountain')-.1+n*.05,-19,220+n*30,.5*np.sin(n))
horn(W('hook','mountain')+.75,.9,-30);thud(b_('hook')+.1,-16,1.2,80,35)
# digging
for n in range(int((W('dig','but')-Bs-.6)/.25)):wood(Bs+.6+n*.25,-30,500+(n%4)*90,.6*np.sin(n*2))
wr=W('dig','rainy');air(wr-.2,W('fail','thousands'),-27,1800,9000,.8,1.2,4,.6);air(wr,W('fail','thousands')+.5,-24,120,900,1.2,1.5,2,.5);splash(b_('dig')+.05,1.4,-20)
thud(b_('dig')+.15,-14,2.2,60,26);splash(b_('fail')-.0,.01,-60)
wh=W('fail','hills');shatter(wh+.05,-25)
for n in range(18):land(wh+.4+n*.09,-25+4*np.sin(n),120+(n*37%9)*25,.7*np.sin(n*1.9))
air(wh+.2,wh+2.4,-25,60,500,.3,1.0,2,.4);thud(b_('fail')+.15,-17,2.0,70,28)
# Paris: paper, the dam drops, water
w_=W('idea','plan');air(w_-.3,w_+.3,-29,2500,9000,.05,.3,8,.3)
for n in range(6):pop_(w_+.25+n*.06,-27,420+n*70)
land(W('idea','dam')+.28,-15,260);bubbles(W('idea','lake')+.25,W('idea','lake')+1.1,-32);ding(b_('idea')-1.6 if False else W('idea','lift')+.35,86,-22)
for n in range(3):mar(66-n*3,b_('idea')+.12+n*.16,-19)
# the 1912 photo opens, the lock is built, the dam lands, the lake fills
shatter(Ds+1.2,-27)
for n in range(12):land(Ds+1.7+n*.19,-23,240+(n*53%7)*45,.6*np.sin(n))
for n in range(11):land(Hu+.27+n*.05,-20,160+n*14,.5*np.sin(n*2))
splash(W('lake','calm')-.1,2.2,-27);air(W('lake','wild'),W('lake','calm')+1.2,-29,250,2200,.5,1.0,2,.4)
for n in range(10):ker(PEN[n],W('lake','calm')+.35+n*.08,-26,.5*np.sin(n))
# the lift: gates, rushing water, bell at the top, steps
gt=W('lift','gates');metal(gt+.1,.9,-28,150,.05,.03);land(gt+.75,-17,130)
tw=W('lift','then');ri=W('lift','rises');air(tw+.1,ri+.6,-28,300,3200,.5,.6,2.2,.4);bubbles(tw+.4,ri+.4,-34,8)
ding(ri+.55,86,-19);r0=ri+.5;q5=(W('lift','across')-.05-r0)/5
for n in range(3):ding(r0+q5*(2*n+.0)+.05,81+n*4,-23);splash(r0+q5*(2*n+.2),.5,-30)
horn(W('lift','across')+.45,1.3,-30);d0=W('lift','three',W_i('three'))-.35
for n in range(3):ding(d0+.5+n*.9,89-n*4,-23);splash(d0+.6+n*.9,.6,-30)
wn=W('end','now');shatter(wn+.65,-28);whoosh(wn-.85,-26,.7)
for n in range(24):pop_(Fs+.9+n*.06,-32,900-n*22,.7*np.sin(n))
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/pa-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=8.0"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.3,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
