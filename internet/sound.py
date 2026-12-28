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
END=D-1.8
def ker(n,at,db,p=0):t=tt(.9);f=mh(n);put((np.sin(pi2*f*t)*np.exp(-t*5)+.4*np.sin(pi2*f*2.76*t)*np.exp(-t*14)+.15*np.sin(pi2*f*5.4*t)*np.exp(-t*30))*env(.9,.002,.1),at,db,'mus',p)
# simple bed: soft pad, light pulse, one plucked line
k_=0
while k_*4<D:
    a=k_*4.;z=min(D,a+4.2);R,c=CH[k_%4];pad(max(0,a-.2),z,-25,(R+12,)+c,1300,.5,.5);k_+=1
x=0;i=0;spc=W('orbit','farthest')
while x<END-.1:
    b=i%16;R,c=CH[int(x//4)%4];q=0 if x<spc else -7
    if b in(0,8):put(kick(),x,-17+q,'mus')
    if b in(4,12) and a_('chip')<x<spc:clap(x,-27,.1)
    if b in(0,6,10):bass(R,x,-19+q,.2)
    if b%2==0:ker(c[(i//2*3)%4]+12,x,-24,.4*(-1)**i)
    x+=ST;i+=1
for n,q_ in enumerate((62,69,74,78,81,86)):ker(q_,END+n*.09,-18)
thud(END,-18,1.2,80,33)
# effects: ping, dive, pull back, light pulses
def ping(at,db):
    for n in range(3):tine(93,at+n*.28,db-n*6)
ping(LN['hook']['b']+.12,-15);ping(W('orbit','voyager')-.35,-22)
def whoosh(at,db,d=1.0):swell(at-d*.6,at+.1,db);air(at-.1,at+d*.7,db-4,300,3000,.05,.5,3,.4)
for w_,db in((a_('chip')-.1,-20),(a_('out')-.25,-19),(W('out','street')+.6,-24),(W('out','giant')-.3,-25),(a_('orbit')-.2,-20),(W('orbit','others')-.1,-25),(W('orbit','farthest')-.3,-23),(a_('end')-.3,-20)):whoosh(w_,db)
for n in range(16):pop_(b_('chip')+.05+n*.05,-31,500+n*60,.5*np.sin(n))
for n in range(12):ker(PEN[n%11],b_('out')+.05+n*.06,-26,.5*np.sin(n))
for n in range(7):ker(PEN[n],a_('end')+.1+n*.3,-24,0)
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/in-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=8.0"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.3,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
