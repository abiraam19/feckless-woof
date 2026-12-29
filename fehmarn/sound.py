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
END=D-2.2
def ker(n,at,db,p=0):t=tt(.9);f=mh(n);put((np.sin(pi2*f*t)*np.exp(-t*5)+.4*np.sin(pi2*f*2.76*t)*np.exp(-t*14)+.15*np.sin(pi2*f*5.4*t)*np.exp(-t*30))*env(.9,.002,.1),at,db,'mus',p)
def wood(at,db,h=300,p=0):t=tt(.3);put(modes(.3,(h,h*2.3,h*4.1),26,.04)+.5*nz(.3,200,2500)*np.exp(-t*60),at,db,'room',p)
A=lambda k:LN[k]['a']
Bs,Fl,Cs,Ds,Hu,Es,Fs=A('why')-.45,1e6,A('plan')-.45,A('sink')-.45,A('seal')-.45,A('future')-.45,END
MIN=[(35,(59,62,66,71)),(31,(59,62,67,71)),(28,(59,64,67,71)),(30,(58,61,66,70))]
# soft pad under everything: warm in the major parts, darker through the failure
k_=0
while k_*4<D:
    a=k_*4.;z=min(D,a+4.2);R,c=(MIN if Fl<a+1<Cs else CH)[k_%4];pad(max(0,a-.2),z,-25 if not Fl<a+1<Cs else -23,(R+12,)+c,1200,.5,.5);k_+=1
# beat: builds as the story does
x=0;i=0
while x<END-.1:
    b=i%16;dark=Fl<x<Cs;R,c=(MIN if dark else CH)[int(x//4)%4];full=Bs<x<Cs or Ds<x<Hu or Es<x<A('end');lite=Cs<x<Ds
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
for a in(Bs,Cs,Ds,Es,A('build')-.45,A('end')-.45):whoosh(a,-21)

def w_(k,s,n=0):
    c=[i for i,q in enumerate(LN[k]['t']) if nm(q).startswith(s)];return LN[k]['w'][c[min(n,len(c)-1)]] if c else W(k,s)
def paper(at,db=-27,p=0):air(at-.12,at+.22,db,2200,9000,.04,.2,8,.3)
for a in(Hu,):whoosh(a,-21)
# space: labels, the photo changes, the line lights up, the magnifier
for a in('denmark','germany'):paper(w_('space',a));land(w_('space',a)+.05,-21,420)
e_=w_('space','eleven')
for n in range(12):ker(PEN[n%11],e_-.1+n*.1,-25,.6*np.sin(n))
nw=w_('space','now');air(nw,nw+1.8,-27,1500,8000,.3,.6,3,.4);land(nw+1.7,-20,300);bs=w_('space','white');whoosh(bs,-25,.8);ding(bs+.25,81,-21);ding(w_('space','two',1)+.15,86,-20)
# night ferry, then the first pieces go down
horn(Bs+1.0,1.5,-28);air(Bs,A('build')-.5,-33,200,1600,1,1,2,.5);h_=w_('why','highway')
for n in range(9):ker(PEN[n],h_-.1+n*.13,-25,.5*np.sin(n))
dr=w_('why','drilling');land(dr,-17,180);thud(dr+.95,-17,1.2,70,32);thud(w_('why','sinking')+.95,-16,1.2,70,32);bubbles(dr,w_('why','sinking')+1.0,-33,8)
# digging: five loads
q0=A('build')-.42;d0=q0+.5;th=w_('build','then');cy=(th-.9-d0)/5
for n in range(5):x=d0+(n+.45)*cy;thud(x,-18,.8,85,38);splash(x-.35*cy,.4,-31);metal(x,.4,-31,180,.05,.03);[land(x+.1+m*.05,-27,150+m*30,.4*np.sin(m)) for m in range(6)]
whoosh(th,-23,.8);c0=w_('build','casting')-.1;c1=w_('build','eightynine')+.35
for n in range(89):pop_(c0+n*(c1-c0)/89,-31,380+n*7,.8*np.sin(n*.7))
land(c1-.2,-14,260);ding(c1-.1,86,-19)
# plan: pencil lines, the model stacks up, lights, water
p0=A('plan')-.42;air(p0+.2,p0+2.4,-31,3000,9500,.1,.4,9,.5);t2=w_('plan','two')
for n in range(8):land(t2-.95+n*.07+.3,-20,200+n*25,.4*np.sin(n))
thud(t2+.05,-16,1.0,75,35)
for a,n,m in(('two',0,74),('two',1,81),('narrow',0,78)):ding(w_('plan',a,n),m,-20)
thud(w_('plan','weighs')+.25,-15,1.4,60,28);s_=w_('plan','seal')
for n in range(5):metal(s_+.12+n*.06,.5,-31,190+n*20,.05,.03)
splash(s_+.6,1.6,-24);bubbles(s_+.7,s_+2.4,-31)
# sink
horn(Ds+.8,1.6,-27);air(Ds,w_('sink','two'),-30,300,2500,.5,.6,2,.4);tw=w_('sink','two');splash(tw-.1,1.4,-23);ld=w_('sink','landed');bubbles(tw+.3,ld,-31,7)
for n in range(int((ld-tw)/.42)):metal(tw+.4+n*.42,.25,-36,260,.05,.03)
thud(ld+.15,-12,2.0,58,26);land(ld+.15,-17,130);ding(w_('sink','millimeters'),86,-20)
# seal
land(Hu+1.7,-18,140);land(w_('seal','rubber'),-19,300);pu=w_('seal','pump');sq=w_('seal','squeezes');air(pu,sq-.1,-27,250,2600,.4,.3,2.4,.4);bubbles(pu+.2,sq-.2,-30,11)
swell(sq-1.0,sq+.05,-20);thud(sq+.15,-12,1.8,62,27);metal(sq+.1,1.4,-27,95,.05,.03);ding(w_('seal','seals'),81,-18);ding(w_('seal','seals')+.14,88,-20)
# the drive: road hum, lamps passing, the train, a chord for every colour
air(Es,A('end')-.3,-31,70,700,.8,.8,1.5,.3)
for n in range(int((A('end')-Es)*3.1)):air(Es+.4+n/3.1,Es+.55+n/3.1,-38,400,1800,.05,.08,3,.6*(-1)**n)
b0=w_('future','behind');air(b0-.1,b0+4.6,-19,90,2400,.5,1.6,1.6,.5);swell(b0-.6,b0+.3,-23)
for n in range(16):clack(b0+.4+n*.21,-26,240,.6)
for c,m in(('purple',62),('blue',66),('green',69),('yellow',74)):
    x=w_('future',c)-.1;whoosh(x,-27,.6)
    for q in(0,7,12):ker(m+q,x+.02*q,-19)
bi=w_('future','birds')
for n in range(18):ker(PEN[(n*3)%11],bi-.3+n*.16,-23,.8*np.sin(n))
# home
e0=A('end');whoosh(e0+.4,-22,1.6);bb=w_('end','birds')
for n in range(12):air(bb-.4+n*.27,bb-.25+n*.27,-34,500,2200,.04,.1,3,.5*np.sin(n))
f5=w_('end','five')
for n in range(5):ker(74+(0,2,4,7,9)[n],f5+.2+n*.09,-20)
ding(w_('end','eightyfour'),86,-18)
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/fe-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".9*duck(M,.20,.55)"),("TGT=6.5","TGT=8.0"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.3,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
for k_ in B:B[k_]=B[k_][:N+PAD]
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.8,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
