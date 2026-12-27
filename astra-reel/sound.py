"""Astra reel sound, all synthesised and placed by word times. Instruments: tilt-shift/thriller.py, last-train/sound.py."""
import sys,os,json,subprocess,re,time
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
t00=time.time();H=os.path.dirname(os.path.abspath(__file__));J=json.load(open(H+'/timeline.json'));SR=48000;D=J['dur'];N=int(D*SR);PAD=SR*8
LN={l['id']:l for l in J['lines']};T=lambda k:LN[k]['a'];E=lambda k:LN[k]['b']
def W(k,s,n=0):
    l=LN[k]
    for q in s.split('|'):
        for i,w in enumerate(l['t']):
            if i>=n and re.sub('[^a-z0-9]','',w.lower()).startswith(q):return l['w'][i]
    print('no word',k,s);return (l['a']+l['b'])/2
src=open(H+'/../tilt-shift/thriller.py').read();exec(src[src.index('rg=np.random'):src.index('# ---------------- voice')])
LT=open(H+'/../last-train/sound.py').read();exec(LT[LT.index('HIT=[]'):LT.index('# ================= the film')])
S_=json.load(open(H+'/out/shots.json'));SH={n:(a,min(z,D)) for n,a,z in S_}
# ---- one unbroken track: C G Am F, 120 beats a minute
CH=[(36,(60,64,67,72)),(31,(59,62,67,71)),(33,(57,60,64,69)),(29,(57,60,65,69))]
def clap(at,db,p=0):t=tt(.25);e=sum(np.where(t>=d,np.exp(-(t-d)*k),0) for d,k in((0,160),(.011,160),(.023,26)));put(nz(.25,900,6500)*e,at,db,'room',p)
def pluck(n,at,db,p=0):t=tt(.45);f=mh(n);y=sum(np.sin(pi2*f*k*t)/k*np.exp(-t*(6+3*k)) for k in(1,2,3,4,5));put(y*env(.45,.003,.05),at,db,'mus',p)
END=D-1.2;hk=SH['name'][0];x=0;n=0
while x<END-.1:
    R,c=CH[(n//16)%4];b=n%8;full=x>=hk-.01
    if full:
        if b in(0,3,6):put(kick(),x,-13,'mus')
        if b in(2,6):clap(x,-18,.1)
        put(hat(),x,-26-(b%2)*3,'mus',.3)
        if b in(0,3,5,6):bass(R+(12 if b==5 else 0),x,-15,.24)
    elif b in(0,4):put(kick(),x,-16,'mus');bass(R,x,-17,.4)
    if full or b%2==0:pluck(c[(0,2,1,3,2,1,3,2)[b]]+(12 if n%32>=16 else 0),x,-21 if full else -23,.35*(-1)**n)
    x+=.25;n+=1
for i in range(int(D/4)+1):R,c=CH[i%4];pad(max(0,i*4-.5),min(D,i*4+4.5),-19.5,(R+12,)+c,1300,.8,.8)
for i,m_ in enumerate((60,64,67,72,76)):tine(m_,END+i*.05,-19)
thud(END,-13,1.2,90,33)
def land(x,db=-13,h=600,p=0):thud(x,db,.35,150,60);clack(x,db-1,h,p)
def ding(x,m=84,db=-16,p=0):tine(m,x,db);tine(m+7,x+.07,db-2)
def pops(x,db=-17,f=500,p=0):t=tt(.12);put(np.sin(ph(f*(1+1.2*t/.12)))*np.exp(-t*22),x,db,'room',p)
for n_,(a,z) in SH.items():
    if a>0:whoosh(a-.12,.45,-10);land(a+.38,-9,300);swell(a-.5,a,-18)
# hook: fire, collapse, rebuild
g=W('a','an|ai',3);r=W('a','rebuilt');t=tt(g);crk=nz(g,700,7000)*(rg.random(len(t))>.9994).astype(float);k_=np.exp(-tt(.02)*300);crk=fftconvolve(crk,k_)[:len(t)];put(crk*np.minimum(1,t/.3),0,-15,'room',.2);put(nz(g,60,700)*(.7+.3*np.sin(t*9))*env(g,.05,.3),0,-15,'room')
thud(.02,-9,1.6);[land(.95+i*.2,-12,260) for i in range(4)];suck(g,.5,-14);[land(g+.28+i*.16,-10,500+i*130,(-1)**i*.3) for i in range(6)];ding(g+1.35,79,-12);tine(91,g+1.45,-15)
# name
o=W('b','one')-.1;[pops(o+d,-14,350+i*120) for i,d in enumerate((.15,.5,.95))];land(o+1.,-9,700);ding(W('b','second'),79,-13);q=W('b','so');whoosh(q-.2,.35,-14);[land(q+.29+i*.16,-12,450+i*120) for i in range(4)]
# understands
a=SH['one'][0];w1=W('c','show');wf=W('c','find');[land(x+.34,-12,480+i*130) for i,x in enumerate((a+.55,W('c','photos')-.2,W('c','sound')-.2,W('c','video')-.25))]
whoosh(w1-.25,.4,-14);land(w1+.24,-10,350);[tick(x,-21,1700,.3) for x in np.arange(w1+.4,wf-.1,.111)];suck(wf,.35,-15);t=tt(.16);[put(np.sign(np.sin(pi2*330*t))*env(.16,.005,.04),wf+.05+i*.2,-20,'room') for i in(0,1)];ding(wf+.4,86,-13)
# remembers
a=SH['two'][0];[tick(a+.62+i*.05,-19,1300+(i*37%9)*160,.5*(-1)**i) for i in range(34)];wb=W('d','eight|8');[land(wb-.3+.24+i*.12,-9,300+i*45,-.4+i*.1) for i in range(8)];ding(W('d','one')-.05,84,-15)
# builds
a=SH['three'][0];[land(a+.64+i*.07,-16,500+i*60) for i in range(12)];wh=W('e','that');wd=W('e','made');wo=W('e','others');put(nz(.9,1800,7000)*env(.9,.05,.2)*(.6+.4*np.sin(tt(.9)*60)),wh-.05,-24,'room');[land(wd-.15+.26+i*.17,-10,450+i*120) for i in range(6)];whoosh(wo-.2,.4,-13)
[tick(x,-21,2300,.2) for x in np.arange(wo,wo+1.5,.07)]
for j in range(4):
    x=wo+.5+j*.62;pops(x+.02,-13,300)
    if j<3:ding(x+.55,88+j*2,-14)
    else:[tine(m_,x+.62+i*.08,-14) for i,m_ in enumerate((79,84,88,91))]
# keeps working
a=SH['four'][0];w7=W('f','67|sixty');wg=W('f','give');w8=W('f','78|seventy');[tick(x,-16,1500+400*(i%2)) for i,x in enumerate(np.arange(a+.4,w7-1.1,.25))];[land(w7-.75+.2+i*.12,-12,420+i*60) for i in range(6)];st=max(.05,(w8-wg-.35)/9);[land(wg+.3+i*st,-11,380+i*70) for i in range(9)];ding(w8+.4,86,-11);swell(wg,w8+.3,-17)
# catch
a=SH['catch'][0];wn=W('g','19|nineteen');wr=W('g','typical');w9=W('g','9|nine',11);wx=W('g','still');wk=W('g','check');put(flt(saw(70+50*np.linspace(0,1,len(tt(wn-a)))),'low',500)*env(wn-a,.3,.3),a+.4,-23,'room');ding(wn,67,-15);d_=max(.6,w9-wr+.1);[pops(x,-17,420) for x in np.arange(wr,wr+d_,.28)];ding(w9,84,-14);land(wx+.24,-10,350);pops(wx+.2,-16);pops(wx+.3,-16,600);m1=W('g','mistakes');t=tt(.35);put(np.sign(np.sin(pi2*150*t))*env(.35,.005,.08),m1,-20,'room');land(m1,-11,250);ding(wk+.1,84,-13)
# end
wq=W('h','what');[land(W('h',s)+.09,-11,450+i*130) for i,s in enumerate(('sees','remembers','builds','keeps'))];whoosh(wq-.25,.4,-13);land(wq+.24,-9,330)
for k in range(3):[tick(wq+.25+k*1.15+i*.055,-20,2300,.2) for i in range(14) if wq+.25+k*1.15+i*.055<END]
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/ar-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".8*duck(M,.20,.55)"),("TGT=6.5","TGT=8.2"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.36,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
f_=int(1.15*SR);[v.__setitem__(slice(0,N+PAD),v[:N+PAD]) for v in ()]
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.4,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
