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
Tg,Pr,Tr,Ni,Po,Im,En=[A(k)-.45 for k in('target','problem','trick','night','pole','image','end')]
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
     lift=0 if a<Tr-1 else 1 if a<Po-1 else .35 if a<Im-1 else 1.25 if a<En+6 else .7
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
     if not(Po+1.6<x<w_('pole','last')-.2):tick(x,-27 if x>Tr else -30,2300,.35);tick(x+.5,-33 if x>Tr else -37,1750,-.35)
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
 for a in(Tg,Pr,Tr,Ni,Po,Im,En):whoosh(a+.02,-18,1.2);boom(a,-15,1.6)
 # 1 the picture burns in; the camera is a planet
 riser(.0,w_('hook','real')+.2,-24);boom(w_('hook','black'),-10,3.2);air(.2,Tg,-30,50,260,1.2,1,1.4,.3)
 c=w_('hook','camera');whoosh(c+.3,-17,1.6);riser(c-.1,w_('hook','size')+.2,-21);boom(w_('hook','size')+.1,-10,3)
 for n in range(24):blip(c+.55+n*.052,-34,1800+n*20,.7*np.sin(n))
 # 2 falling into the galaxy
 we=w_('target','weighs');riser(Tg+.6,we-.7,-17);air(Tg,we,-25,90,1800,1.5,.6,2,.6);ping(w_('target','galaxy'),-24);count(w_('target','fiftyfive'),w_('target','fiftyfive')+1.2,-31)
 boom(we-.55,-9,3.6);air(we-.6,w_('target','orbits'),-22,35,220,.4,.8,1.2,.5);count(we+.2,we+1.9,-29,40);thud(w_('target','six'),-14,1.8,55,26)
 o_=w_('target','orbits')
 for n in range(8):ping(o_-.05+n*.13,-27,520*2**(n/6.),.7*np.sin(n))
 ins=w_('target','fit');swell(ins-1.2,ins+.9,-20);boom(ins+1.0,-11,2.6);blip(ins+1.1,-22,900)
 # 3 the Moon and the orange, then the great dish
 or_=w_('problem','orange');riser(Pr+.2,or_-.1,-20);air(Pr,or_,-30,200,2400,.6,.3,2,.4);thud(or_-.05,-15,.9,80,40);clack(or_,-20,300);ping(or_+.25,-24,880)
 se=w_('problem','see',1)-.25;whoosh(se,-20);scan(w_('problem','dish')-.2,w_('problem','dish')+.9,-34,240,700)
 for n in range(20):metal(w_('problem','dish')-.2+n*.05,.2,-36,300+n*18,.04,.02)
 boom(w_('problem','wide')+.1,-12,2.4)
 # 4 every telescope answers
 for n,q in enumerate(('chile','mexico','arizona','hawaii','spain','south')):
     x=w_('trick',q);whoosh(x-.12,-23,.55);thud(x,-13.5,1.1,72,34);ping(x+.03,-19,660*2**((0,3,5,7,10,12)[n]/12.),.5*np.sin(n*2));blip(x+.1,-25,1900);blip(x+.19,-27,2300)
 ea=w_('trick','earth');riser(ea-.8,LN['trick']['b'],-19);air(ea,LN['trick']['b'],-29,120,900,.8,.5,1.6,.6)
 for n in range(int((LN['trick']['b']-ea)/.16)):blip(ea+.3+n*.16,-35,700+(n%7)*110,.7*np.sin(n))
 # 5 the night
 for n in range(7):metal(Ni+.4+n*.13,.7,-30,120+n*22,.06,.03)
 sk=w_('night','skies');air(Ni,sk+.4,-29,300,3500,.5,1,2,.6)
 for n in range(7):ping(sk+n*.1,-28,1200+n*70,.6*np.sin(n))
 ev=w_('night','every')
 for n in range(7):clack(ev-.1+n*.1,-19,420+n*30,.6*np.sin(n));blip(ev-.08+n*.1,-27,980)
 at=w_('night','atomic');fl=w_('night','flew');scan(at,fl-.5,-38,180,260)
 for n in range(int((fl-at-.5)/.11)):blip(at+n*.11,-39,2600 if n%2 else 2100,.4*(-1)**n)
 mi=w_('night','millions');count(mi-.2,mi+1.9,-28,44);boom(mi+.05,-13,2.2)
 for n in range(4):air(fl-.1+n*.16,fl+1.5+n*.12,-23,130,1500,.3,.8,1.8,.8*(-1)**n)
 th=w_('night','thousand')
 for n in range(44):clack(th-.35+1.7*n/44,-24+3*np.sin(n),190+(n*37%9)*28,.6*np.sin(n*1.3))
 boom(th+1.35,-12,2.0)
 # 6 polar night: wind, frost, a plane turned back, silence where the clock was
 la=w_('pole','last');air(Po,la+.4,-17,180,1500,.8,1.2,2.6,.8);air(Po+.3,la,-24,1800,6500,1,1,4,.9)
 st=w_('pole','stuck');metal(st,1.8,-20,70,.08,.03);thud(st,-9,2.6,58,24)
 for n in range(16):clack(w_('pole','winter')+n*.13+.05*np.sin(n*5),-29,2400+(n*53%7)*200,.7*np.sin(n))
 pl=w_('pole','planes');air(pl-.4,pl+2,-20,90,700,.7,.8,1.6,.7);[scan(pl+.65+n*.26,pl+.78+n*.26,-27,420,400) for n in range(3)]
 mo=w_('pole','months')
 for n in range(7):clack(mo-.4+n*(la-mo+.7)/7.5,-19,150,.5*np.sin(n));blip(mo-.4+n*(la-mo+.7)/7.5,-30,500)
 air(la,w_('pole','december')+.6,-22,130,1500,.5,.7,1.8,.5);boom(w_('pole','december'),-12,2.2);ping(w_('pole','december')+.05,-20,990)
 # 7 the waves lock; missing notes; four teams; the ring
 li=w_('image','lined');scan(Im+.2,li+.9,-35,200,760);riser(Im+.2,li+.9,-19);boom(li+.85,-10,2.4);ping(li+.86,-18,660);ping(li+.86,-20,990)
 ga=w_('image','gaps');zz=nz(1.6,300,6000)*(rg.random(int(1.6*SR/480)+2).repeat(480)[:int(1.6*SR)]>.5);put(zz*env(1.6,.05,.4),ga-.5,-32,'room')
 so=w_('image','song')
 for n in range(18):
     if n not in(1,4,5,8,11,12,15):ping(so-.3+n*.14,-23,220*2**((0,3,5,7,10,12,15,17,19)[n%9]/12.),.6*np.sin(n))
     else:thud(so-.3+n*.14,-26,.12,70,50)
 f4=w_('image','four')
 for n in range(4):thud(f4-.15+n*.11,-16,.7,80,40);clack(f4-.15+n*.11,-20,260+n*50,.6*np.sin(n*2))
 al=w_('image','alone');co=w_('image','compared');riser(al,co,-20)
 for n in range(7):clack(al-.2+n*(co-al)/7,-22,340);blip(al-.2+n*(co-al)/7,-28,760)
 sa=w_('image','same');whoosh(sa+.2,-17,1.2);boom(sa+.5,-11,2);ri=w_('image','ring');riser(sa+.6,ri,-15);boom(ri-.02,-7.5,4.5);air(ri,ri+3.2,-21,40,320,.05,2.6,1.2,.5)
 for n,m_ in enumerate((45,52,57,60,64,69,76)):org(m_,ri-.05,4.6,-30,.7,.5*np.sin(n))
 # 8 fire, fall, and home
 bu=w_('end','burning');cr=w_('end','crossed');air(En,cr-.3,-18,45,520,1.2,.9,1.3,.5);air(bu,w_('end','darkness'),-27,900,5200,.6,.8,3,.7);whoosh(w_('end','racing'),-19,1.6)
 fa=w_('end','falls');riser(w_('end','darkness'),fa+1.2,-16);boom(fa+1.3,-9,3.4)
 air(cr-.4,w_('end','took'),-20,300,4200,.6,.7,2,.8);count(w_('end','fiftyfive'),w_('end','fiftyfive')+1.7,-30,40)
 to=w_('end','took');whoosh(to-.2,-17,1.6);si=w_('end','size')
 for n in range(5):ping(si-.6+n*.14,-21,660*2**((0,3,7,10,12)[n]/12.),.6*np.sin(n*2))
 boom(LN['end']['b']+.15,-8,4)
 for m_ in(33,45,52,57,64,69):org(m_,LN['end']['b']+.1,3.4,-29,.6)
fx()
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/bh-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=8.0"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.3,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
