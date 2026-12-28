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
# ---------------- music: 104 beats a minute, warm piano and marimba that opens up at the breakthrough
BT=60/104;ST=BT/4;CH=[(38,(62,66,69,74)),(35,(59,62,66,71)),(31,(59,62,67,71)),(33,(57,61,64,69))]
roof=W('hook','nobody')-.15;ball=W('sphere','what')-.1;hold=a_('sphere')-.5;END=D-1.9
def mar(n,at,db,p=0):t=tt(.7);f=mh(n);y=np.sin(pi2*f*t)*np.exp(-t*7)+.5*np.sin(pi2*f*3.93*t)*np.exp(-t*18)+.18*np.sin(pi2*f*9.5*t)*np.exp(-t*40)+.12*nz(.7,800,5000)*np.exp(-t*220);put(y*env(.7,.002,.05),at,db,'mus',p)
def clap(at,db,p=0):t=tt(.25);e=sum(np.where(t>=d,np.exp(-(t-d)*k),0) for d,k in((0,160),(.011,160),(.023,26)));put(nz(.25,900,6500)*e,at,db,'room',p)
def shk(at,db,p=0):t=tt(.09);put(nz(.09,5000,12000)*np.sin(np.pi*t/.09)**.6,at,db,'mus',p)
PAT=(0,None,2,1,None,3,None,2,0,None,1,None,3,None,2,None);off=ball%(16*ST)-16*ST;x=off;i=0
while x<END-.05:
    b=i%16;R,c=CH[(i//16)%4]
    if x>=0 and not(roof<=x<a_('idea')-.2) and not(hold<=x<ball):
        full=x>=ball;soft=x<a_('fail');q=PAT[b]
        if soft:
            if b in(0,6,10):piano(c[(b//3)%4]+12,x,-22,.2)
            if b==0:piano(R,x,-22,-.2,3.2)
        elif not full:
            if q is not None and b%4==0:mar(c[q]-12,x,-23,.3*(-1)**i)
            if b in(0,8):bass(R,x,-20,.3)
            if b%2==0:tick(x,-29,1500,.3)
        else:
            if q is not None:mar(c[q]+(12 if (i//16)%8>=4 else 0),x,-22,.4*(-1)**i)
            if b in(0,8,11):put(kick(),x,-15,'mus')
            if b in(4,12):clap(x,-21,.1)
            shk(x,-32+(3 if b%4==2 else 0),.35)
            if b in(0,3,6,10,14):bass(R+(12 if b==14 else 0),x,-17,ST*1.6)
            if b in(0,8):[piano(n_,x,-27,.2) for n_ in c[1:]]
    x+=ST;i+=1
kk=0
while off+kk*16*ST<D:
    a=max(0,off+kk*16*ST-.2);z=min(D,off+(kk+1)*16*ST+.2);R,c=CH[kk%4]
    if z>ball or a<roof:
        if z-a>.5 and not(a<ball<z and a<hold):pad(a,z,-25,(R+12,)+c,1500 if a>=ball else 800,.4,.4)
    kk+=1
swell(hold-.1,ball,-20);[tine(n_,ball+n*.09,-17) for n,n_ in enumerate((74,78,81,86,90))];thud(ball,-13,1.4,90,33)
for n,q in enumerate((62,66,69,74,78,81)):tine(q,END+n*.07,-19)
piano(38,END,-17,0,2.8);piano(50,END,-19,.2,2.8)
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
# ---------------- effects
air(0,D,-41,300,1800,.5,.8,.5,.4)
def gull(at,db,p):
    for n in range(3):d=.22;t=tt(d);put(np.sin(ph(1500+500*np.sin(np.pi*t/d)-n*90))*np.sin(np.pi*t/d)**2+.4*np.sin(ph(3000+1000*np.sin(np.pi*t/d)))*np.sin(np.pi*t/d)**2,at+n*.27,db,'hall',p)
gull(.4,-27,.5);gull(1.9,-31,-.6);gull(W('end','knows') if any(nm(w).startswith('knows') for w in LN['end']['t']) else END,-31,.4);horn(.1,1.4,-27)
suck(roof+.45,.6,-15);[pop_(roof+n*.07,-19,900-n*60,.5*(-1)**n) for n in range(8)]
q=W('idea','sketch')-.35
for n in range(9):d=U(.18,.34);put(nz(d,2200,8500)*np.sin(np.pi*tt(d)/d)*(.6+.4*np.sin(pi2*31*tt(d))),q+n*.27,-27,'room',U(-.5,.5))
q=W('idea','won');[tine(n_,q+n*.07,-20) for n,n_ in enumerate((78,81,86))];q=W('idea','but')+1;[pop_(q+n*.13,-23,500-n*35) for n in range(8)]
P1,P2,P3,Y=W('fail','tried')-.15,W('fail','ellipses')-.35,W('fail','none')-.2,W('fail','years')-.1
for n,q in enumerate((P1,P2,P3)):whoosh(q-.05,.4,-17,200,2200);land(q+.25,-12,260+n*60)
for q in(P2-.12,P3-.12,Y+1.35):thud(q,-14,.5,95,38);clack(q,-17,240)
[tick(Y+n*.25,-33,1500+500*(n%2),.3*(-1)**n) for n in range(7)];whoosh(b_('fail'),.8,-24,200,1500)
whoosh(W('sphere','breakthrough')-.4,1.1,-16,150,1800)
def slc(x):put(nz(.16,3500,12000)*np.exp(-tt(.16)*16),x,-18,'room');metal(x,.5,-26,1900,.05,.004);whoosh(x+.4,.7,-19);land(x+1.4,-15,520)
slc(W('sphere','slice'));slc(W('sphere','now'));q=W('sphere','every',20);w_=min(.13,(b_('sphere')-q-.2)/18)
for n in range(18):whoosh(q+n*w_,.35,-26,300,3000,.6*(-1)**n);clack(q+n*w_+1.1,-24,500+n*35,.5*(-1)**n)
q=W('repeat','curve');put(np.sin(ph(500+260*np.sin(pi2*.35*tt(1.8))))*env(1.8,.3,.5),q-.1,-29,'hall')
m0,m1=W('repeat','molds'),a_('build')-.6
for n in range(11):x=m0+n*(m1-m0)/11.5;thud(x,-14,.3,130,55);clack(x+.02,-16,420,.2*(-1)**n);put(nz(.18,900,6000)*np.exp(-tt(.18)*18),x+.05,-24,'room')
q,z=a_('build'),b_('build');d=z-q;t=tt(d);put((saw(np.full(len(t),58.))*.5+nz(d,250,1500)*.5)*(.6+.4*np.sin(pi2*7*t))*env(d,.4,.5),q,-31,'room')
for n in range(int(d/.24)):clack(q+.3+n*.24,-20+(n%4==0)*4,380+(n*37%7)*60,.6*np.sin(n*1.7))
q=W('build','arch');metal(q,.9,-24,310,0,.05);land(q+.1,-13,240)
q=W('skin','million')-.7
for n in range(46):tick(q+n*.047,-27+n*.12,1700+(n*53%11)*150,.7*np.sin(n))
[tine(86+(n*5)%12,q+.4+n*.12,-28,0,.6*(-1)**n) for n in range(14)];q=W('skin','glows');[tine(n_,q+n*.06,-19) for n,n_ in enumerate((74,81,86,90))]
q=W('end','fourteen');[tick(q+n*.05,-22,1300+n*40) for n in range(16)];clack(q+.85,-14,700);tine(86,q+.86,-19);swell(W('end','but'),W('end','everybody'),-24)
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/oh-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=8.0"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.3,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
