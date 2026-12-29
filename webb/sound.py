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

END=D-3.0;A=lambda k:LN[k]['a']
def w_(k,s,n=0):
    c=[i for i,q in enumerate(LN[k]['t']) if nm(q).startswith(s)]
    if not c:print('no word',k,s);return A(k)
    return LN[k]['w'][min(c[min(n,len(c)-1)],10**9) if False else c[min(n,len(c)-1)]]
Q=[A(k)-.42 for k in('place','snow','drill','rock','metre','ship','lab','end')];Tg=Q[0];Tr=Q[2];Po=1e6;Im=Q[6];En=Q[7]
def fx():
 # ---------------- the score: a church organ, very low in the mix, one slow figure that keeps climbing
 def org(n,a,d,db,br=.5,p=0):
     t=tt(d);f=mh(n);y=0
     for h,g_ in((.5,.35),(1,1),(2,.62),(3,.2*br),(4,.42*br),(6,.12*br),(8,.2*br)):
         if f*h<9000:y=y+g_*(np.sin(pi2*f*h*1.0007*t+h)+.7*np.sin(pi2*f*h*.9991*t+2*h))
     y=y*(1+.05*np.sin(pi2*5.1*t+n));put(y*env(d,min(.09,d/4),min(.5,d/3)),a,db,'hall',p)
 PRG=[(33,(57,60,64)),(29,(57,60,65)),(36,(55,60,64)),(31,(55,59,62))]
 BAR=4.0;b_=0
 while b_*BAR<D-1:
     a=b_*BAR;R_,c=PRG[b_%4];z=min(BAR+.5,D-a)
     lift=.5 if a<Tr-1 else 1.1 if a<Q[4]-1 else .8 if a<Im else 1.1
     put(uniform_filter1d(np.sin(ph(np.full(int(z*SR),mh(R_-12))))+.5*np.sin(ph(np.full(int(z*SR),mh(R_)*1.003))),8)*env(z,.8,.9),a,-27+2*lift,'mus')
     if lift>.3:
         for m_ in c:org(m_,a,z,-37+4*lift,.35+.35*lift,.3)
     if .9<lift or a<Tg:
         fig=(c[2]+12,c[0]+12,c[1]+12,c[0]+12)
         for n in range(8):
             if a+n*.5<D-2:org(fig[n%4]+(12 if lift>1.1 and n%4==0 else 0),a+n*.5,.62,-35.5+3.2*lift,.5,.45*(-1)**n)
     b_+=1
 # the clock: one dry tick a second, a hair lower on the off beat; it stops when the drives are stuck
 def tick(x,db,f=2300,p=0):t=tt(.06);put((np.sin(pi2*f*t)*np.exp(-t*210)+.7*nz(.06,2500,9000)*np.exp(-t*380)),x,db,'room',p)
 x=.5
 while x<END:
     if 1:tick(x,-27 if x>Tr else -30,2300,.35);tick(x+.5,-33 if x>Tr else -37,1750,-.35)
     x+=1.0
 # ---------------- effects
 def whoosh(at,db,d=1.0):swell(at-d*.6,at+.1,db);air(at-.1,at+d*.7,db-4,300,3000,.05,.5,3,.4)
 def boom(x,db=-11,d=2.4):thud(x,db,d,62,24);air(x,x+1.6,db-15,40,400,.01,1.3,1.2,.2)
 def blip(x,db=-24,f=1500,p=0):t=tt(.09);put((np.sin(pi2*f*t)+.4*np.sin(pi2*f*2*t))*env(.09,.002,.05),x,db,'room',p)
 def ping(x,db=-20,f=1320,p=0):t=tt(1.6);put(np.sin(pi2*f*t)*np.exp(-t*3.2)*(1+.2*np.sin(pi2*7*t)),x,db,'hall',p)
 def scan(a,z,db,f0=300,f1=900):d=z-a;t=tt(d);f=f0+(f1-f0)*t/d;put(np.sin(ph(f))*(.5+.5*np.sign(np.sin(pi2*14*t)))*env(d,.05,.1),a,db,'room')
 def count(a,z,db,n=26):
     for i in range(n):blip(a+(z-a)*(i/n)**.7,db-3*(i/n),1100+i*28,.5*np.sin(i))
 def riser(a,z,db):swell(a,z,db);d=z-a;t=tt(d);put(np.sin(ph(60+260*(t/d)**2.4))*(t/d)**2,a,db-3,'hall')
 for a in Q:whoosh(a+.02,-19,1.1);boom(a,-17,1.4)
 boom(.45,-13,2.6);air(0,Q[0],-27,200,1400,.8,.8,2,.4);bb=w_('hook','bubbles');riser(max(0,bb-1),bb+.9,-22)
 for n in range(16):blip(bb-.2+n*.11,-29,700+n*70,.6*np.sin(n))
 ping(w_('hook','million'),-19,880)
 riser(Q[0]+.2,w_('place','little')-.2,-18);air(Q[0]+.6,Q[2],-20,220,1700,1.4,1.0,2.4,.8);l=w_('place','little');thud(l,-12,1.6,66,30);ping(l+.04,-18,660);ping(w_('place','coldest'),-23,1320)
 for n in range(9):clack(Q[1]+.4+n*.55,-25,150+n*12,.5*np.sin(n))
 y=w_('snow','seals')
 for n in range(18):blip(y-.2+n*.1,-29,1900-n*50,.7*np.sin(n))
 r=w_('rock','rock');dl=r-Q[2];t_=tt(dl);pr=t_/t_[-1];m=np.sin(ph(70+45*pr))+.6*np.sign(np.sin(ph(35+22*pr)));put(np.tanh(m)*(.7+.3*np.sin(pi2*9*t_))*env(dl,.5,.08),Q[2],-30,'room');air(Q[2]+.2,r,-22,500,3800,.5,.05,2.5,.4)
 x=Q[2]+.5
 while x<r-.2:metal(x,.2,-32,240,.04,.02);x+=.42
 for q,f in(('ice',660),('humans',880)):x=w_('drill',q)-.3;whoosh(x,-21,.7);thud(x+.1,-15,1,70,32);ping(x+.12,-19,f)
 riser(w_('drill','deeper')-.2,r,-17)
 boom(r-.01,-6.5,3.2);metal(r,1.6,-17,110,.06,.03)
 for n in range(16):clack(r+.03+n*.045,-19-n*.5,200+(n*37%9)*60,.8*np.sin(n*2))
 n0=w_('rock','thousand')-.35;whoosh(n0-.2,-21)
 for n in range(4):thud(n0+.15+n*.16,-15,.7,80,40)
 ping(w_('metre','single'),-20,740);th=w_('metre','thirteen');count(th-.1,th+1.2,-25,44);boom(th+1.15,-13,2)
 air(Q[5],Q[6],-20,120,1500,.5,.5,1.8,.7);f_=w_('ship','frozen')
 for n in range(12):clack(f_-.1+n*.07,-26,2300+(n*53%7)*220,.7*np.sin(n))
 ping(w_('ship','europe'),-19,990)
 op=w_('lab','open');thud(op-.1,-14,.5,120,60);air(op-.1,op+1.8,-22,900,7000,.02,1.2,3,.6)
 for n in range(26):blip(op+n*.055,-27,900+rg.random()*1500,.8*np.sin(n))
 sh=w_('lab','shows');scan(sh-.1,LN['lab']['b'],-36,220,520)
 for n in range(9):ping(sh+n*(LN['lab']['b']-sh)/9,-26,330*2**((0,5,2,7,3,9,5,10,7)[n]/12.),.6*np.sin(n))
 le=w_('end','level');riser(max(Q[7],le-.5),le+.7,-15);boom(le+.7,-9,2.4);an=w_('end','oldest');whoosh(an-.3,-18,1.5)
 for n in range(20):ping(an+n*.13,-28,520*2**((0,3,7,10,12,15,19)[n%7]/12.),.7*np.sin(n))
 boom(LN['end']['b']+.1,-9,3)
 for m_ in(33,45,52,57,64,69):org(m_,LN['end']['b']+.05,2.5,-30,.6)
fx()
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/ice-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=8.0"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.3,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
