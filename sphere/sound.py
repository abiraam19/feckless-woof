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
C_={n:SH[n][0] for n in O};C_={k:(LN[k]['a']-.45 if n else 0) for n,k in enumerate(O)}
def fx():
 # ---- the music: an original upbeat Vegas house-funk track. The bars divide the film exactly, so the last bar leads into the first
 BPM=J['bpm'];BT=60/BPM;NB=round(D/BT/4);BAR=4*BT
 LV=dict(earth=1,strip=3,sphere=3,where=2,wheel=3,eiffel=3,strat=3,free=3,apart=3,skin=2,breathe=2,gap=2,dome=3,concrete=2,screen=3,sound=2,seats=1,concert=4,movie=0,worlds=1,end=2)
 def lv_(x):
     r=1
     for k,v in LV.items():
         if x>=C_[k]-.7*BT:r=v
     return r
 PRG=[(45,(57,60,64,67)),(41,(57,60,65,69)),(48,(55,60,64,67)),(43,(55,59,62,67))]     # Am7 F C G, bright and simple
 def kick(x,db):t=tt(.32);put((np.sin(ph(48+120*np.exp(-t*42)))*np.exp(-t*9)+.25*nz(.32,2000,9000)*np.exp(-t*220)),x,db,'mus')
 def snr(x,db):
     t=tt(.24);e=sum(np.where(t>=d,np.exp(-(t-d)*k),0) for d,k in((0,170),(.010,170),(.021,24)));put(nz(.24,1000,8000)*e+.3*np.sin(pi2*190*t)*np.exp(-t*30),x,db,'mus')
 def hat(x,db,l=.05,p=.2):t=tt(l);put(nz(l,7000,16000)*np.exp(-t*(3/l)),x,db,'mus',p)
 def bass(m,x,d,db):t=tt(d);f=mh(m);y=np.tanh(1.8*(np.sin(pi2*f*t)+.45*np.sin(pi2*2*f*t)*np.exp(-t*9)+.25*np.sin(pi2*3*f*t)*np.exp(-t*14)));put(y*env(d,.006,.05),x,db,'mus')
 def stab(ms,x,d,db,p=0):
     t=tt(d);y=0
     for m in ms:
         for dt in(-.07,.06):f=mh(m+dt);y=y+sum(np.sin(pi2*f*k*t+k)/k*np.exp(-t*(2.2+1.1*k)) for k in range(1,9) if f*k<9000)
     put(y*env(d,.004,.08),x,db,'mus',p)
 def pluck(m,x,db,p=0):t=tt(.42);f=mh(m);put((np.sin(pi2*f*t)+.4*np.sin(pi2*2*f*t)*np.exp(-t*12)+.2*np.sin(pi2*4*f*t)*np.exp(-t*25))*np.exp(-t*8)*env(.42,.003,.05),x,db,'mus',p)
 def pad(ms,a,d,db):
     t=tt(d);y=0
     for m in ms:
         for q in(-.05,.05):f=mh(m+q);y=y+np.sin(pi2*f*t)+.35*np.sin(pi2*2*f*t+1)+.12*np.sin(pi2*3*f*t)
     put(y*env(d,.35,.45)*(1-.35*np.exp(-((t/BT)%1)*5)),a,db,'mus')
 HK=[(76,0),(79,.75),(81,1.5),(79,2.5),(76,3),(74,3.5),(72,4),(74,4.75),(76,5.5),(72,6.5),(69,7)]
 for b in range(NB):
     a=b*BAR;R_,c=PRG[b%4];l=lv_(a+.02);g=(-8,-3,-1.5,0,2.5)[l]
     pad(c,a,BAR+.4,-27.5+.5*g)
     if l==0:continue
     for q in range(4):
         x=a+q*BT;L_=lv_(x)
         if L_>=2:kick(x,-15.5+.5*g)
         elif q%2==0:kick(x,-21)
         if L_>=2 and q%2==1:snr(x,-21+g*.6)
         if L_>=2:hat(x+BT/2,-27+g*.5,.09)
         if L_>=3:
             for h in(.25,.75):hat(x+h*BT,-33,.035,-.3)
     pt=[(0,0,.42),(.75,0,.2),(1.5,12,.22),(2,0,.35),(2.75,7,.2),(3.25,12,.2),(3.5,10,.3)] if l>=2 else [(0,0,1.6),(2,0,1.4)]
     for o_,m_,d_ in pt:bass(R_-12+m_,a+o_*BT,d_*BT*1.4,-19.5+.7*g)
     if l>=2:
         for o_ in((.5,1.5,2.25,3.5) if l>=3 else (.5,2.5)):stab([m+12 for m in c],a+o_*BT,.36,-28+.7*g,.35*(-1)**int(o_*2))
     if l>=3 or (l==1 and b%2==0):
         for m_,o_ in HK:
             if (b%2)*4<=o_<(b%2)*4+4:pluck(m_+(12 if l>=4 else 0),a+(o_-(b%2)*4)*BT,-29+.7*g,.3)
     if b%8==7 and l>=2:
         for h in range(8):snr(a+2*BT+h*BT/4,-30+h*1.1)
 # ---- tools
 def whoosh(at,db,d=1.0,p=.4):swell(at-d*.6,at+.1,db);air(at-.1,at+d*.7,db-4,300,3000,.05,.5,3,p)
 def boom(x,db=-11,d=2.4):thud(x,db,d,62,24);air(x,x+1.6,db-15,40,400,.01,1.3,1.2,.2)
 def blip(x,db=-24,f=1500,p=0):t=tt(.09);put((np.sin(pi2*f*t)+.4*np.sin(pi2*f*2*t))*env(.09,.002,.05),x,db,'room',p)
 def ping(x,db=-20,f=1320,p=0):t=tt(1.6);put(np.sin(pi2*f*t)*np.exp(-t*3.2)*(1+.2*np.sin(pi2*7*t)),x,db,'hall',p)
 def scan(a,z,db,f0=300,f1=900):d=z-a;t=tt(d);f=f0+(f1-f0)*t/d;put(np.sin(ph(f))*(.5+.5*np.sin(pi2*14*t))*env(d,.05,.1),a,db,'room')
 def count(a,z,db,n=26):
     for i in range(n):blip(a+(z-a)*(i/n)**.7,db-3*(i/n),1100+i*28,.5*np.sin(i))
 def riser(a,z,db):swell(a,z,db);d=z-a;t=tt(d);put(np.sin(ph(60+260*(t/d)**2.4))*(t/d)**2,a,db-3,'hall')
 def servo(a,z,db,f=140,g=60,p=0):d=z-a;t=tt(d);q=f+g*np.sin(np.pi*t/d);y=np.sin(ph(q))+.5*np.sign(np.sin(ph(q*2.01)))*.4+.35*nz(d,900,4200);put(y*env(d,.08,.12)*(1+.25*np.sin(pi2*23*t)),a,db,'room',p)
 def lock(x,db=-14,f=300,p=0):clack(x,db,f,p);thud(x,db-2,.5,120,55);metal(x,.5,db-14,f*2.4,.02,.005,p)
 def paper(x,d,db,p=0):t=tt(d);put(nz(d,1500,8000)*uniform_filter1d(rg.random(len(t))**9,60)*env(d,.03,.12),x,db,'room',p)
 def foil(a,z,db):d=z-a;t=tt(d);put(nz(d,2500,11000)*uniform_filter1d((rg.random(len(t)//200+2)**5).repeat(200)[:len(t)],90)*env(d,.15,.3),a,db,'room',.3)
 w=w_
 fs={k:C_[k] for k in O}
 for n,k in enumerate(O[1:]):
     if k not in('apart','concert'):whoosh(C_[k]+.02,-21,.9,.5*(-1)**n);boom(C_[k],-19,1.1)
 # 1 the fall
 x=w('earth','now')-.1;z=w('earth','lights')-.4;riser(x,z,-16);air(x,z,-19,120,2600,1.0,.3,2.4,.8);boom(x,-13,2.4);c=w('earth','clouds');air(c-.4,c+1.0,-17,500,7000,.3,.6,2,.9);boom(z+.05,-9,3)
 for n in range(14):ping(z+.1+n*.06,-26,880*2**((0,3,7,10,12,15,19)[n%7]/12),.8*np.sin(n))
 # city bed: traffic, far horns, voices of the crowd below
 for a,z in((z,fs['apart']),(fs['end'],D-1.2)):
     air(a,z,-34,90,700,1.5,1.5,1.2,.5)
 for n,t_ in enumerate((8.6,11.4,19.5,27.2,33.0,39.5,45,51.3,54.2)):
     q=tt(.32);put((np.sin(pi2*392*q)+np.sin(pi2*494*q))*env(.32,.02,.08),t_,-36,'hall',.7*(-1)**n)
 for t_ in(9.2,13.5,47.0,142.5):air(t_-1.2,t_+1.8,-28,140,900,1.2,1.6,1.5,.9)
 # 2-4 names, sizes, map
 for n in range(9):ping(C_['strip']+1.0+n*.62,-28,1320*2**((n*5%12)/12),.7*np.sin(n))
 b=w('strip','behind');riser(b-.6,b+1.0,-21);boom(b+1.05,-11,2.6);x=w('sphere','three')-.25;scan(x,x+.7,-29,300,1200);thud(x+.75,-14,.7,90,40);x=w('sphere','statue')-.5;air(x,x+.9,-22,120,900,.4,.2,1.4,.5);thud(x+.85,-10,1.4,70,30)
 x=w('sphere','wins')-.3;ding(x,84,-19);ding(x+.12,88,-20)
 for k_,s_ in(('where','strip'),('where','venetian')):pop_(w(k_,s_)-.1,-19,620);ping(w(k_,s_),-25,1100)
 x=w('where','footbridge')-.3
 for n in range(10):clack(x+n*.11,-23,420+n*22,.5*np.sin(n))
 # 5-8 the views
 for k_,m_ in(('wheel',76),('eiffel',79),('strat',81),('free',84)):
     x=C_[k_]+.3
     for n in range(4):blip(x+n*.07,-26,900+n*180)
     tine(m_,x+.45,-23)
 x=w('wheel','high')+.35;servo(C_['wheel'],x,-29,70,20);clack(x,-16,300);thud(x,-16,.5,120,60);x=w('eiffel','vegas')-.25;whoosh(x,-19,.7);x=w('strat','almost')-.3;riser(x,x+1.8,-24);whoosh(x,-19,.8);x=w('free','fills')-.3;riser(x-.4,x+.8,-20);boom(x+.8,-11,2.4)
 # 9 the big pull apart
 a=w('apart','pull')-.3;boom(a,-7,3.2);metal(a,1.6,-18,85,.3,.02);servo(a,a+2.0,-19,80,140)
 for n in range(7):lock(a+.25+n*.24,-13+n*.3,220+n*50,.5*(-1)**n);air(a+.2+n*.24,a+.8+n*.24,-24,300,3000,.1,.3,2,.7*(-1)**n)
 for n in range(7):pop_(a+1.15+n*.07,-20,500+n*90)
 riser(a+1.4,C_['skin'],-20)
 # 10-16 the layers
 x=w('skin','million')-.7
 for n in range(40):blip(x+n*.03,-31,1500+(n*37%23)*90,.8*np.sin(n*1.3))
 x=w('skin','each')-.2;whoosh(x+.3,-17,1.2);clack(x+1.0,-13,520);tine(81,x+1.02,-22)
 x=C_['breathe']
 for n in range(3):metal(x+.3+n*1.5,1.5,-25,74+n*6,.12,.6);air(x+.2+n*1.5,x+1.6+n*1.5,-26,90,500,.7,.7,1.4,.4)
 x=C_['gap'];servo(x,x+1.3,-20,140,-60);lock(x+1.3,-12,240);x=w('gap','never')-.1;ding(x+.3,79,-20)
 x=C_['dome'];n0=w('dome','thirtytwo')-.3
 for n in range(32):metal(n0+n*.034,.16,-27+n*.12,260+n*14,0,.004,.7*np.sin(n));clack(n0+n*.034,-26,500+n*16)
 x=w('dome','ring')-.5;riser(x-.4,x+.9,-19);lock(x+.95,-8,180);metal(x+.95,2.2,-18,220,-.03,.01);boom(x+.95,-9,2.6)
 x=C_['concrete'];air(x+.2,x+1.8,-19,45,300,1.0,.05,1.2,.3);boom(x+1.78,-6.5,3.4);air(x+1.75,x+3.2,-22,300,3500,.02,1.2,1.4,.5)
 x=w('screen','three')-.6
 for n in range(3):whoosh(x+.2+n*.33,-22,.5);thud(x+.35+n*.33,-15,.5,100,55)
 x=w('screen','wrapping')-.3;riser(x-.3,x+1.0,-19);boom(x+1.0,-12,2.4)
 x=w('sound','aiming')-.3
 for n in range(16):q=tt(.5);put(np.sin(ph(1800-1300*q/.5))*env(.5,.05,.2),x+n*.17,-31,'room',.9*np.sin(n*1.7))
 # 17 lights out: a murmur of people, then the drop
 def crowd(a,z,db,lo=350,hi=2600,fi=.6,fo=.8):d=z-a;t=tt(d);put(st(lambda:nz(d,lo,hi)*(.6+.4*uniform_filter1d(wob(d,0,1,9),4000))+.6*nz(d,700,1500)*uniform_filter1d(wob(d,0,1,5),6000))*env(d,min(fi,d/2),min(fo,d/2))[:,None],a,db,'hall')
 x=C_['seats'];o_=w('seats','lights')-.1;dd=w('seats','walls')-.2;crowd(x,o_+.4,-27);thud(o_,-9,1.6,60,28);clack(o_,-14,200);crowd(o_+.2,dd+2.4,-21,500,4200,.5,1.4);riser(o_+.4,dd+.35,-15);boom(dd+.4,-7,4)
 # 18 the show
 x=C_['concert'];crowd(x-.2,C_['movie']+.3,-20,500,4500,.3,1.0);boom(x,-8,3)
 for n in range(18):air(x+.2+n*BT*.5,x+.5+n*BT*.5,-28,2000,9000,.03,.2,3,.9*(-1)**n)
 # 19 the storm
 x=C_['movie'];z=C_['worlds'];air(x,z,-12,60,900,.5,.7,1.5,.8);air(x,z,-19,700,5200,.6,.7,2.2,.9)
 for q in(.5,2.1,3.9):
     if x+q<z:put(st(lambda:np.tanh(3*nz(2.4,30,900))*np.exp(-tt(2.4)*2.0)),x+q+.18,-11,'hall');clack(x+q,-16,2600)
 # 20 ocean, space
 x=C_['worlds'];n_=w('worlds','next')-.25;air(x,n_+.5,-22,60,420,.4,.7,1.3,.4);bubbles(x+.1,n_+.3,-24,12);q=tt(2.6);put(np.sin(ph(190+70*np.sin(pi2*.55*q)+40*np.sin(pi2*1.7*q)))*env(2.6,.5,1.0),x+.4,-21,'hall',.3);whoosh(n_+.2,-17,1.4)
 for n in range(12):ping(n_+.3+n*.16,-25,880*2**((0,4,7,11,14,16)[n%6]/12),.8*np.sin(n*2))
 # 21 dark, a million lights, a planet
 x=w('end','million')-.3;thud(C_['end']+.15,-11,1.6,60,26);riser(x-.9,x+.1,-19);boom(x+.15,-9,3)
 for n in range(44):blip(x+n*.022,-30,1200+(n*29%31)*90,.9*np.sin(n))
 for q in(.95,1.75,2.45):whoosh(x+q,-19,.7);pop_(x+q+.1,-17,700)
 x=w('end','anything')-.15;whoosh(x,-17,1.2);riser(x+.2,D-.15,-19);air(x+.4,D+1.0 if False else D-.02,-24,80,1200,.9,.02,2,.6)
 # fireworks over the Strip: a whistle, a far-off thump, then crackle
def fworks():
 F_=(0,.55,1.0,1.6,2.2,2.9,3.5,4.2,4.9,5.6)
 for x0,z in((w_('sphere','wins')-.2,C_['where']-.1),(w_('end','million')-.1,D-1.4)):
     for i,f in enumerate(F_):
         x=x0+f
         if x>z:continue
         p=.7*(-1)**i;q=tt(.75);put(np.sin(ph(900+1500*q/.75))*env(.75,.3,.1),x-.8 if x>.8 else x,-39,'hall',p);thud(x+.05,-17,1.1,85,34);air(x+.05,x+.9,-27,300,3500,.01,.7,2,p)
         for n in range(14):clack(x+.35+n*.055+U(0,.04),-33-n*.4,2200+(n*37%9)*300,p+.2*np.sin(n))
fx();fworks()
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/sp-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=9.0"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.3,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
a_="# voice activity from";assert a_ in B_;B_=B_.replace(a_,"for z_ in(X,M):z_[:PAD]+=z_[N:N+PAD];z_[N:]=z_[:PAD]\n"+a_)          # tails past the end ring on over the beginning
a_="f=int(.02*SR);m[-f:]*=np.linspace(1,0,f)[:,None]";assert a_ in B_;B_=B_.replace(a_,"")
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
