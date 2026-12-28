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
O=[l['id'] for l in J['lines']];g=lambda a,b:(LN[a]['b']+LN[b]['a'])/2
CT=[0,W('hook','thirty')-.35]+[g(a,b) for a,b in zip(O,O[1:])]+[D];NAMES=['photo','tank','size','power','pods','water','pearl','dome','tip','end'];SH={n:(CT[i],CT[i+1]) for i,n in enumerate(NAMES)}
# ---------------- music: 116 beats a minute, bright and sunny
BT=60/116;ST=BT/4;CH=[(41,(60,65,69,72)),(36,(60,64,67,72)),(38,(57,62,65,69)),(34,(58,62,65,70))]
stop=W('tip','lean')-.5;back_=W('tip','shoves')-.05;t0=CT[2];END=D-1.6
def mar(n,at,db,p=0):t=tt(.7);f=mh(n);y=np.sin(pi2*f*t)*np.exp(-t*7)+.5*np.sin(pi2*f*3.93*t)*np.exp(-t*18)+.18*np.sin(pi2*f*9.5*t)*np.exp(-t*40)+.12*nz(.7,800,5000)*np.exp(-t*220);put(y*env(.7,.002,.05),at,db,'mus',p)
def clap(at,db,p=0):t=tt(.25);e=sum(np.where(t>=d,np.exp(-(t-d)*k),0) for d,k in((0,160),(.011,160),(.023,26)));put(nz(.25,900,6500)*e,at,db,'room',p)
def shk(at,db,p=0):t=tt(.09);put(nz(.09,5000,12000)*np.sin(np.pi*t/.09)**.6,at,db,'mus',p)
PAT=(0,None,2,None,3,None,2,1,None,3,None,2,1,None,2,None);x=t0%(16*ST)-16*ST;n=0;off=x
sect=lambda x:next(n for n,(a,b) in SH.items() if a<=x<b or b>=D)
while x<END-.05:
    i=int(round((x-off)/ST));b=i%16;R,c=CH[(i//16)%4];s=sect(max(0,x));quiet=stop<=x<back_
    if x>=0 and not quiet:
        intro=x<t0;soft=s in('pearl',);big=s in('size','power','water','dome','end') or x>=back_
        if PAT[b] is not None:mar(c[PAT[b]]+(12 if (i//16)%8>=4 and big else 0),x,-22 if not intro else -23,.4*(-1)**i)
        if not intro:
            if b in(0,4,8,12) and not soft:put(kick(),x,-14,'mus')
            if soft and b in(0,10):put(kick(),x,-16,'mus')
            if b in(4,12):clap(x,-20 if not soft else -24,.12)
            shk(x,-31+(3 if b%4==2 else 0),.35)
            if b in(0,3,6,10,11,14) and (big or b in(0,6,10)):bass(R+(12 if b in(6,14) else 0),x,-16,ST*1.6)
        elif b==0:bass(R,x,-18,.5)
        if b in(2,10) and big:[mar(q,x,-27,-.3) for q in c[1:]]
    x+=ST;i+=1
k=0
while off+k*16*ST<D:
    a=max(0,off+k*16*ST-.2);z=min(D,off+(k+1)*16*ST+.2);R,c=CH[k%4]
    if not(a<back_ and z>stop):pad(a,z,-24,(R+12,)+c,1500,.4,.4)
    k+=1
dread(stop,back_,-27,55,.6,.25)
for i in range(int((back_-stop)/1.05)):heart(stop+.2+i*1.05,-17)
for i,q in enumerate((65,69,72,77,81)):tine(q,END+i*.06,-18)
thud(END,-14,1.2,90,33)
# ---------------- effects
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
horn(.05,1.7,-15)
a=CT[1];splash(a-.25,1.3,-12);bubbles(a,CT[2]-1.5,-31,5);f_=W('hook','fall');creak(f_-.4,1.3,-19);whoosh(f_-.35,.7,-17,150,1500);c_=W('hook','cut');tick(c_,-12,2600);metal(c_-.05,.9,-21,900,.2,.01);[land(c_+.22+i*.17,-13,400+i*140) for i in range(3)];whoosh(c_+.05,.8,-15)
a=CT[2];put(nz(.35,2500,11000)*np.exp(-tt(.35)*9),a-.42,-13,'dry');metal(a-.4,.7,-19,1500,.1,.004);whoosh(a-.2,.6,-12)
a=W('size','full');[tick(a+i*.05,-24,1500+(i*37%9)*170,.5*(-1)**i) for i in range(32)];ding(a+1.75,84,-15);q=W('size','weight');put(nz(.22,900,5000)*env(.22,.02,.05),q,-19,'room');b0=W('size','enough');b1=LN['size']['b']-.3;[(pop_(b0+(b1-b0)*i/26,-20,300+i*22,.4*(-1)**i)) for i in range(26)];splash(b1,.9,-17)
a=CT[3];riser(a,.6,-20);splash(a-.45,1.5,-10);thud(a,-13,1.)
p0=LN['power']['a'];[land(p0+.45+i*.16,-12,300+i*70,-.4+i*.16) for i in range(6)];buzz(p0+1.4,CT[4]-.5,-33,55,.6,.4)
q=W('power','small')-.55;[clack(q+.33+i*.04,-22,900+(i*53%11)*90,.5*(-1)**i) for i in range(32)];q=W('power','they',12) if 0 else W('power','electricity');zap(q,.45,-20);ding(q+.1,86,-17);q=W('power','waste');put(nz(1.2,1200,8000)*env(1.2,.05,.7),q,-25,'room')
a=CT[4];zap(a-.4,.75,-13);riser(a,.45,-17);thud(a+.02,-11,.8,130,45)
bubbles(a+.2,CT[5]-.3,-29,8);s_=W('pods','spins');whoosh(s_-.3,2.2,-19,120,1100);[tick(s_-.25+i*.2,-24,1100+i*60,.3) for i in range(12)];n_=W('pods','rudder');pop_(n_-.3,-15,420);put(nz(.2,900,5000)*env(.2,.02,.05),n_+.05,-17,'room')
a=CT[5];t=tt(1.2);put(nz(1.2,200,2800)*np.sin(np.pi*t/1.2)**2*(1+.6*np.sin(ph(3+9*t/1.2))),a-.6,-12,'room');bubbles(a-.3,a+.9,-20,18)
q=W('water','ninety');[tine(72+i*2,q+i*.17,-24) for i in range(7)];q=W('water','forced');put(nz(1.4,1500,9000)*env(1.4,.15,.6),q-.2,-23,'room');q=W('water','twenty');land(q-.1,-15,500);q=W('water','salt');[tine(98+i%3*2,q-.25+i*.09,-27,0,.5*(-1)**i) for i in range(8)];q=W('water','squeezes');bubbles(q,q+1.6,-22,12)
a=CT[6];t=tt(.5);put(np.sin(ph(900-500*t/.5+260*np.sin(pi2*7*t)))*np.exp(-t*7),a-.5,-13,'hall');splash(a+.05,.8,-17);[tine(m_,a+.15+i*.07,-20) for i,m_ in enumerate((77,81,84,89,93))]
q=W('pearl','art');[land(q-.1+i*.05,-20,260) for i in range(6)];q=W('pearl','steel');metal(q-.7,1.2,-24,420,.05,.1);q=W('pearl','helping');[thud(q+.05+i*.08,-17,.4,120,50) for i in range(5)];q=W('pearl','opened');[whoosh(q-.05+i*.07,.35,-22) for i in range(6)];[tine(m_,q+.5+i*.09,-19) for i,m_ in enumerate((74,77,81,86))]
a=CT[7];[tine(84+(i*5)%17,a-.45+i*.045,-25,0,U(-.8,.8)) for i in range(20)];put(nz(.9,3000,12000)*env(.9,.3,.4)*wob(.9,.3,1,30),a-.45,-22,'room');whoosh(a-.4,.8,-15)
q=W('dome','lifted');z=W('dome','piece')+.5;d=z-q+.2;t=tt(d);put((saw(np.full(len(t),62.))*.6+nz(d,300,1800)*.5)*(.6+.4*np.sin(pi2*11*t))*env(d,.2,.15),q-.3,-26,'room');land(z,-8,220);metal(z,1.,-20,300,0,.004);q=W('dome','eighty');[tick(q-1+i*.075,-22,1700+400*(i%2)) for i in range(20)];ding(q+.5,81,-15)
a=CT[8];whoosh(a-.5,1.1,-10,120,2500);creak(a-.35,.9,-18);thud(a+.35,-12,1.)
q=W('tip','lean');creak(q-.1,1.6,-15,10,45);metal(q,1.6,-25,240,-.08,.4);q=W('tip','sinks');splash(q,1.2,-19);bubbles(q,q+2,-26,9);q=W('tip','moves');riser(back_,1.,-17);land(back_,-9,240);splash(back_,1.4,-13);whoosh(back_,.9,-13)
q=W('tip','width');ding(q,79,-15);q=W('tip','double');land(q+.05,-13,380);q=W('tip','four');[tine(77+i*4,q-.2+i*.11,-17) for i in range(4)];land(q+.2,-11,300)
a=CT[9];[tine(m_,a-.5+i*.1,-21) for i,m_ in enumerate((65,72,77,81,84,89))];whoosh(a-.5,1.2,-15,200,3000);splash(a+.1,1.5,-19);horn(LN['end']['b']+.35,1.3,-19)
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/ic-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=8.0"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.3,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
