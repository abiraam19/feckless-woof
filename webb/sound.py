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
 # ---- score: soft pads and a few high notes. The bars divide the film exactly, so the last chord turns into the first
 def org(n,a,d,db,br=.5,p=0):
     t=tt(d);f=mh(n);y=0
     for h,g_ in((.5,.35),(1,1),(2,.5),(3,.16*br),(4,.3*br),(6,.08*br)):
         if f*h<9000:y=y+g_*(np.sin(pi2*f*h*1.0007*t+h)+.7*np.sin(pi2*f*h*.9991*t+2*h))
     put(y*(1+.05*np.sin(pi2*4.3*t+n))*env(d,min(1.1,d/3),min(1.2,d/3)),a,db,'hall',p)
 NB=32;BAR=D/NB;PRG=[(38,(57,62,65)),(34,(58,62,65)),(41,(57,60,65)),(36,(55,60,64))]
 def L(x):
     for k,v in(('hook',.55),('why',.8),('fold',.9),('gold',.85),('test',.55),('launch',1.2),('road',.55),('heat',.6),('shield',1.0),('pins',.9),('cold',.6),('wings',1.35),('align',.8),('reveal',1.3),('past',1.1),('cliffs',1.4),('air',.9),('end',.9)):
         if x>=C_[k]-.6:r=v
     return r
 for b in range(NB):
     a=b*BAR;R_,c=PRG[b%4];z=BAR+1.0;l=L(a)
     put((np.sin(ph(np.full(int(z*SR),mh(R_-12))))+.45*np.sin(ph(np.full(int(z*SR),mh(R_)*1.003))))*env(int(z*SR)/SR,1.,1.),a,-30+2*l,'mus')
     for q,m_ in enumerate(c):org(m_,a,z,-41+4.5*l,.5,(-.4,0,.4)[q])
     if l>.75:
         for q,(m_,o_) in enumerate(((c[0]+12,0),(c[2]+12,.25),(c[1]+24,.5),(c[2]+12,.75))):tine(m_,a+o_*BAR,-39+4*l,0,.5*(-1)**q)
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
 for k in O[1:]:
     if k not in('launch','reveal'):whoosh(C_[k]+.02,-20,1.0,.5*(-1)**O.index(k));boom(C_[k],-18,1.3)
 # one low hum of space runs through the join
 for a in np.arange(D-6,D+7.5,3.4):t=tt(4.6);put((np.sin(pi2*55*t)+.6*np.sin(pi2*82.6*t)+.4*nz(4.6,60,260))*env(4.6,1.2,1.2),(a)%D if a>=D else a,-29,'hall')
 # 1 counting the parts
 a=w('hook','three');b=w('hook','right')+.2
 for n in range(46):blip(a+(b-a)*n/46,-31+3*n/46,900+n*22,.7*np.sin(n*1.7))
 boom(b,-13,2);f=w('hook','failed');metal(f-.05,1.2,-22,92,-.2,.01);boom(f,-10,2.6)
 for n in range(5):blip(f+.1+n*.29,-21,420);blip(f+.2+n*.29,-24,360)
 boom(w('hook','billion'),-13,2)
 # 2 the clean room, then the measuring sheet
 air(C_['why'],w('why','needed'),-33,120,900,.5,.5,2,.3);ping(w('why','james'),-23,880);ping(w('why','james')+.12,-25,1320);c=w('why','needed')-.1;scan(c,c+1.1,-31,260,900);whoosh(c,-20,.8)
 for n in range(4):blip(c+.9+n*.14,-26,1500+n*150)
 x=w('why','wide');boom(x,-10,1.8);metal(x,.8,-20,140,-.1,.01);blip(x+.02,-18,300)
 # 3 paper folds, the nose closes, then opens in space
 o=w('fold','origami');l=w('fold','launch');e=w('fold','open')-.25
 for n in range(9):paper(o-.45+n*(l-o)/9,.34,-19-(n%3),.6*np.sin(n*2));
 for n in range(5):clack(o-.3+n*(l-o)/5,-25,700+n*60,.4*(-1)**n)
 servo(l-.75,l,-25,90,40);lock(l+.02,-12,220);riser(l+.1,e,-20);boom(e,-9,2.8);whoosh(e+.1,-16,1.3);foil(e+.2,e+1.4,-22);servo(e+.2,LN['fold']['b'],-27,150,80)
 for n in range(4):lock(e+.5+n*.3,-19,300+n*50,.5*(-1)**n)
 # 4 gold, America
 for n in range(3):ping(w('gold','coated')+n*.11,-23,1320*2**(n*4/12),.5*(n-1))
 c=w('gold','stretch')-.2;whoosh(c+.1,-16,1.4)
 for n in range(18):ping(c+.45+n*.055,-27,660*2**((n*2%14)/12),.7*np.sin(n))
 x=w('gold','tallest')-.4;riser(x-.4,x+.4,-22);boom(x+.45,-13,2);
 for n in range(6):blip(x+.6+n*.1,-26,900+n*90)
 # 5 the tests
 x=w('test','shook')-.2;t=tt(1.7);put((np.sign(np.sin(ph(18+30*t)))*.6+nz(1.7,60,900))*env(1.7,.04,.5),x,-14,'room')
 for n in range(22):metal(x+n*.07,.12,-27,180+(n*37%9)*30,0,.004)
 x=w('test','blasted')-.2;t=tt(1.5);put(np.tanh(3*(np.sin(ph(130+90*t))+np.sin(ph(196+130*t))+.7*nz(1.5,200,2600)))*env(1.5,.02,.6),x,-16,'hall');boom(x,-11,2)
 x=w('test','froze')-.2;air(x,x+2.0,-19,1400,7000,.1,.8,3,.5);thud(x+.9,-11,1.8,70,28);metal(x+.9,1.3,-22,110,-.05,.01)
 for n in range(14):clack(x+.2+n*.12,-29,2600+(n*53%7)*200,.7*np.sin(n))
 # 6 launch: a real roar, then silence
 a=C_['launch'];z=w('launch','we')-.25;d=z-a+.05;t=tt(d);put(st(lambda:np.tanh(2.2*(nz(d,28,240)+.5*nz(d,240,1600)*uniform_filter1d(wob(d,.3,1,16),400)+.22*nz(d,1600,6500)*uniform_filter1d(wob(d,0,1,40),200)))*(np.minimum(1,.35+t/1.1)*env(d,.12,.05))),a,-11,'dry');boom(a+.35,-7,3.4);boom(a+1.0,-9,3)
 for n in range(30):thud(a+.6+n*.1+U(0,.04),-24,.2,120,60)
 air(z,C_['road'],-31,40,260,.2,.9,1.2,.3);boom(z,-13,3);ping(w('launch','last'),-23,660);ping(w('launch','last')+.4,-26,495)
 # 7 the road
 x=C_['road'];riser(x+.4,x+2.2,-21);air(x+.3,x+2.8,-25,200,2600,.8,.8,2,.6);count(w('road','million')-.3,w('road','million')+1.8,-29,40)
 x=w('road','four')-.2
 for n in range(4):lock(x+.05+n*.225,-19,330+n*70);ping(x+.05+n*.225,-24,660*2**(n*3/12))
 x=w('road','where')-.15;whoosh(x,-20,1);boom(x,-14,3);air(x,C_['heat'],-29,60,420,.8,.6,1.2,.4)
 # 8 heat
 x=w('heat','sees')-.5;scan(x,x+1.5,-27,200,1100);riser(x,x+1.4,-24);boom(x+1.45,-15,1.6);x=w('heat','faintest')-.4;t=tt(3.2);f=900*np.exp(-t*.75)+90;put(np.sin(ph(f))*env(3.2,.2,1.2),x,-27,'hall');put(np.sin(ph(f*1.5))*env(3.2,.2,1.2),x+.12,-31,'hall',.4)
 x=w('heat','incredibly')-.1;air(x,x+1.6,-24,1800,8000,.2,.8,2,.6)
 for n in range(8):ping(x+n*.07,-29,2200+n*170,.6*np.sin(n))
 # 9 sunshield
 x=C_['shield'];servo(x+.15,x+1.8,-20,95,50);lock(x+1.85,-13,200);x=w('shield','five')-.4;servo(x,x+1.5,-23,150,70,.3);foil(x,x+2.4,-19)
 for n in range(5):paper(x+.85+n*.13,.25,-20,.5*np.sin(n));ping(x+.85+n*.13,-26,740*2**(n*2/12))
 whoosh(w('shield','together'),-19,1.3);x=w('shield','tennis')-.25
 for n in range(6):blip(x+n*.1,-24,1000+n*110)
 thud(x+.7,-17,.3,300,180)
 # 10 pins, pulleys, motors
 x=w('pins','let')-.4
 for n in range(60):clack(x+1.6*n/60,-19+2*np.sin(n),500+(n*37%11)*70,.8*np.sin(n*1.3))
 boom(x+1.65,-13,1.8);x=w('pins','hundreds')-.25;z=w('pins','motors')-.2;servo(x,z,-23,70,14)
 for n in range(int((z-x)/.075)):clack(x+n*.075,-27+2*(n%4==0),900+(n%4)*140,.6*np.sin(n*.8))
 servo(z,z+1.9,-21,60,55);foil(z+.1,z+2.0,-21);thud(z+2.0,-15,.9,80,40)
 # 11 hot and cold
 x=C_['cold'];air(x,w('cold','other'),-20,45,700,.4,.8,1.4,.4);air(x+.2,w('cold','other'),-29,900,5000,.6,.8,3,.7);x=w('cold','other')-.3;whoosh(x,-19,1.1);count(x,x+1.7,-28,40);air(x+.3,x+3,-26,2200,9000,.6,1,2,.6)
 for n in range(9):ping(x+.5+n*.16,-29,1900+(n*5%7)*160,.7*np.sin(n))
 boom(w('cold','minus'),-15,2.2)
 # 12 wings
 g=w('wings','golden')-.3;servo(g,g+1.3,-21,110,60,-.4);lock(g+1.3,-10,260,-.4);servo(g+.75,g+2.05,-21,120,60,.4);lock(g+2.08,-9,240,.4);boom(g+2.1,-9,3.2)
 for n,m_ in enumerate((62,69,74,77,81)):tine(m_,g+2.12+n*.06,-22);
 x=w('wings','two')-.2;whoosh(x+.4,-18,1.8);x=w('wings','fully')
 for n,m_ in enumerate((65,69,72,77)):tine(m_,x+n*.07,-24)
 # 13 eighteen stars
 x=w('align','eighteen')-.35
 for n in range(18):ping(x+n*.045,-26,880*2**((n*5%19)/12),.8*np.sin(n*2))
 n0=w('align','nudged')-.4
 for n in range(18):servo(n0+n*.09,n0+n*.09+.3,-31,260+n*8,40,.7*np.sin(n));blip(n0+n*.09+.3,-29,1300+n*30,.7*np.sin(n))
 z=w('align','thinner')+.1;riser(z-1.3,z,-18);boom(z,-10,3)
 for n,m_ in enumerate((74,81,86)):tine(m_,z+n*.03,-20)
 # 14 opening its eyes
 x=C_['reveal'];air(x+.3,x+1.6,-24,60,500,.8,.5,1.4,.4);swell(x+.2,x+1.4,-20);boom(x+1.4,-13,3);ping(w('reveal','patch'),-22,1100);thud(w('reveal','grain'),-20,.12,500,300);ping(w('reveal','grain'),-25,1980)
 x=w('reveal','filled')-.45;riser(x,x+1.5,-15);boom(x+1.45,-8,4)
 for n in range(26):ping(x+.7+n*.07,-29,700+(n*7%17)*130,.8*np.sin(n*1.9))
 # 15 through the galaxies
 x=C_['past']
 for n in range(11):air(x+.3+n*.62,x+1.1+n*.62,-25,300+60*(n%4),3200,.35,.35,2.4,.9*(-1)**n)
 count(w('past','thirteen')-.2,w('past','thirteen')+1.3,-28,36);x=w('past','earth')-1.1
 for n in range(3):ping(x+.1+n*.3,-22,660*2**(n*5/12))
 # 16 cliffs, 17 planet
 x=C_['cliffs'];air(x,C_['air'],-26,70,600,1.2,1.2,1.4,.6);boom(x+.2,-10,3.6);x=w('cliffs','seven')-.2;scan(x,x+.9,-32,240,900);x=w('cliffs','brand')-.2
 for n in range(16):ping(x+n*.07,-26,1050*2**((n*5%17)/12),.8*np.sin(n*2.3))
 x=C_['air'];air(x,C_['end'],-27,120,1400,1,1,2.2,.7);x=w('air','found')-.3;scan(x,x+1.5,-30,300,1200);x=w('air','water')-.35
 for n in range(3):bubbles(x+n*.12,x+n*.12+.35,-25,20);ping(x+n*.12,-21,880*2**(n*4/12))
 # 18 everything folds back, into the first second again
 x=w('end','galaxy')-.35;whoosh(x+.1,-19,1);p_=w('end','picture')-.3;whoosh(p_+.1,-18,1)
 for n in range(6):air(p_-.2+n*.2,p_+.75+n*.2,-23,300,3800,.4,.15,2.6,.8*(-1)**n);ping(p_+.75+n*.2,-23,660*2**((0,3,5,7,10,12)[n]/12),.5*np.sin(n))
 x=w('end','all')-.6;servo(x,D-.55,-20,150,-60);foil(x,D-.7,-22)
 for n in range(5):lock(x+.25+n*.33,-17,320-n*24,.5*(-1)**n)
 lock(D-.5,-10,200);swell(D-1.5,D-.02,-22)
fx()
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/bh-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=8.0"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.3,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
a_="# voice activity from";assert a_ in B_;B_=B_.replace(a_,"for z_ in(X,M):z_[:PAD]+=z_[N:N+PAD];z_[N:]=z_[:PAD]\n"+a_)          # tails past the end ring on over the beginning
a_="f=int(.02*SR);m[-f:]*=np.linspace(1,0,f)[:,None]";assert a_ in B_;B_=B_.replace(a_,"")
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
