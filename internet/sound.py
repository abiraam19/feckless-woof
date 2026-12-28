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
E_=lambda n:next(iter(sorted(n)))
wd,ct,td,dk=a_('wood'),W('city','city')-.35,a_('tide'),a_('dusk');sm=W('tide','storm');gt=W('tide','rise')-1.1;END=D-1.6
def wood(at,db,h=300,p=0):t=tt(.3);put(modes(.3,(h,h*2.3,h*4.1),26,.04)+.5*nz(.3,200,2500)*np.exp(-t*60),at,db,'room',p)
def ker(n,at,db,p=0):t=tt(.9);f=mh(n);put((np.sin(pi2*f*t)*np.exp(-t*5)+.4*np.sin(pi2*f*2.76*t)*np.exp(-t*14)+.15*np.sin(pi2*f*5.4*t)*np.exp(-t*30))*env(.9,.002,.1),at,db,'mus',p)
# hook: logs hammered like piano keys on a sixteenth grid
HOOK=b_('hook')+.6;x=.6;i=0
while x<W('wood','mud')+.4:
    b=i%16;R,c=CH[(i//16)%4];v_=1 if x<HOOK else .55
    if b in(0,3,6,8,10,12,14):wood(x,-15 if b%4==0 else -20,150+40*(b%5),.5*np.sin(i))
    if b in(0,6,8,14) :mar(PEN[(i*3)%8]-12,x,-21-3*(1-v_),.4*np.sin(i*1.3))
    if b in(0,8):put(kick(),x,-14 if v_==1 else -18,'mus')
    if b==8 and v_==1:clap(x,-22)
    x+=ST;i+=1
# bed: soft pad and light pulse, fuller for the city, thin for the storm, slow at dusk
k_=0
while k_*4<D:
    a=k_*4.;z=min(D,a+4.2);R,c=CH[k_%4];pad(max(0,a-.2),z,-26 if not sm<a<dk-2 else -29,(R+12,)+c,1300,.5,.5);k_+=1
x=ct+1.0;i=0
while x<sm-.2:
    b=i%16;R,c=CH[int(x//4)%4]
    if b in(0,8):put(kick(),x,-16,'mus')
    if b in(4,12):clap(x,-24,.1)
    shk(x,-33+(3 if b%4==2 else 0),.3)
    if b in(0,3,6,10,14):bass(R+(12 if b==14 else 0),x,-18,.2)
    if b%2==0:ker(c[(i//2*3)%4]+12,x,-25,.4*(-1)**i)
    x+=ST;i+=1
x=dk
for n in range(int((END-dk)/.5)):ker(CH[int((dk+n*.5)//4)%4][1][(n*3)%4]+12,dk+n*.5,-24,.4*(-1)**n)
for n,q_ in enumerate((62,69,74,78,81,86)):ker(q_,END+n*.09,-18)
thud(END,-18,1.2,80,33)
# ---------------- effects
air(0,D,-37,60,500,.5,.8,.4,.4);air(0,D,-42,400,2200,.5,.8,.7,.3)
def splash(at,d,db,p=0):t=tt(d);put(nz(d,350,7000)*np.minimum(1,t/.04)*np.exp(-t*3.2/d),at,db,'hall',p)
def bub(a,z,db,r=7):
    x=a
    while x<z:d=U(.05,.12);t=tt(d);put(np.sin(ph(U(350,1000)*(1+1.5*t/d)))*np.sin(np.pi*t/d),x,db+U(-6,0),'room',U(-.7,.7));x+=rg.exponential(1/r)
bub(0,ct,-31);horn(.05,1.2,-30)
q_=W('wood','then')
for n in range(24):wood(q_-.3+n*.035,-26,420+(n%5)*50,.6*np.sin(n))
for l in range(3):
    for n in range(9):land(q_+.45+l*.75+n*.065,-20,300+l*70,.6*np.sin(n*2));ker(PEN[(n+l*2)%11],q_+.45+l*.75+n*.065,-24,.5*np.sin(n))
stp=(W('city','arched')-W('city','city')-.1)/4
for f in range(4):
    for n in range(14):x=ct+f*stp+n*.062;q0=-14 if x<ct+1.0 else 0;wood(x,-24+q0,260+f*60,.6*np.sin(n));ker(PEN[(n*2+f)%11]+(12 if f>2 else 0),x,-24+q0,.6*np.sin(n*1.7))
for n in range(4):land(W('city','arched')+.05+n*.16,-15,420+n*60)
r_=W('city','terracotta')-.55
for n in range(28):clack(r_+n*.055,-24,900+(n*37%9)*110,.6*np.sin(n*1.9))
[ker(m_,W('city','venice')-.1+n*.08,-19) for n,m_ in enumerate((74,78,81,86))]
for n in range(3):splash(W('city','venice')+n*.9,.8,-28,(-1)**n*.4)
swell(W('tide','but'),W('tide','bricks'),-25);splash(W('tide','hard'),1.4,-23)
air(sm-.4,dk+.8,-23,120,1600,1.2,1.4,.8,.4);air(sm,dk+.4,-31,2500,9000,1,1.2,5,.5);thud(sm+.3,-15,2.2,70,28)
for n in range(7):x=gt+n*.13;metal(x,.5,-27,260+n*14,.05,.03);land(x+.42,-15,200+n*22,.7*np.sin(n));splash(x+.1,.5,-24,.7*np.sin(n));ker(PEN[n%11],x+.42,-23)
thud(W('tide','shut'),-11,1.2,110,36);splash(W('tide','shut'),1.6,-15)
for n in range(20):ker(PEN[(n*4)%11]+12,dk+.7+n*.07,-27,.6*np.sin(n))
for n in range(3):horn(dk+2.2+n*.0,1.6,-33) if n==0 else None
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/oh-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=8.0"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.3,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
