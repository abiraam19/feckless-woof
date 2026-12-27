"""Thriller sound, built from scratch: a heavy horror score, sub swells that cut dead, hard foley, very big hits, short sharp silences.
Every sound is placed by its own loudness in dB (loudest 80 ms), so the balance is designed, not mixed by ear.
usage: thriller.py <model-maker|lighthouse>   -> <film>/thriller.wav"""
import sys,os,json,subprocess
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
H=os.path.dirname(os.path.abspath(__file__));F=sys.argv[1];J=json.load(open(f'{H}/{F}/timeline.json'));SR=48000;D=J['dur'];N=int(D*SR);PAD=SR*8
LN={l['id']:l for l in J['lines']};T=lambda k:LN[k]['a'];E=lambda k:LN[k]['b'];W=lambda k,i:LN[k]['w'][i]
rg=np.random.default_rng(11);pi2=2*np.pi;U=rg.uniform
def tt(d):return np.arange(max(8,int(d*SR)))/SR
mh=lambda m:440*2**((m-69)/12)
def flt(x,k,h,o=2):return sosfilt(butter(o,h,k,fs=SR,output='sos'),x,axis=0)
def nz(d,lo,hi,o=2):return flt(rg.normal(size=len(tt(d))),'band',[lo,hi],o)
def env(d,a,r,p=1.5):
    n=len(tt(d));e=np.ones(n);i=min(n,max(1,int(a*SR)));e[:i]=np.linspace(0,1,i)**p;i=min(n,max(1,int(r*SR)));e[-i:]*=np.linspace(1,0,i)**p;return e
def wob(d,lo,hi,rate):n=max(4,int(d*rate)+2);return np.interp(tt(d),np.linspace(0,d,n),U(lo,hi,n))
ph=lambda f:pi2*np.cumsum(f)/SR
def st(f):return np.stack([f(),f()],1)
def lv(y,db):
    m=y if y.ndim==1 else np.sqrt((y**2).mean(1));w=min(len(m),int(.08*SR));return y/np.sqrt(uniform_filter1d(m**2,w).max()+1e-18)*10**(db/20)
B={k:np.zeros((N+PAD,2)) for k in('dry','room','hall','mus')}   # dry = close, room = small wooden space, hall = huge and dark
def put(y,at,db,bus='room',p=0):
    assert np.isfinite(y).all(),at
    y=lv(y,db)
    if y.ndim==1:a=(p+1)*np.pi/4;y=np.stack([y*np.cos(a),y*np.sin(a)],1)*1.41
    i=int(at*SR)
    if i<0:y=y[-i:];i=0
    n=min(len(y),N+PAD-i)
    if n>0:B[bus][i:i+n]+=y[:n]
CUTS=[]
def cut(a,b,voice=False):CUTS.append((a,b,voice))      # score, effects and their tails stop dead; the voice plays on, alone
# ---------------- score: no tunes, only pressure
def swell(a,z,db,h=40,pw=2.2,bus='dry'):      # sub that climbs and is cut off
    d=z-a;t=tt(d);u=t/d;p=ph(h*(1+.10*u**2));s=np.sin(p)+.55*np.sin(1.5*p+1);w=.72+.28*np.sin(ph(2.2+6*u**2))
    def side(q):g=flt(np.tanh(4*s+.9*np.sin(2.02*p+q)+1.2*nz(d,40,300)),'band',[95,420]);return (s+.75*g+.8*nz(d,28,170)+.22*u**3*nz(d,400,1700))*w*u**pw
    put(np.stack([side(0),side(1.3)],1)*env(d,.05,.012)[:,None],a,db,bus)
def dread(a,z,db,h=46,fi=1.5,fo=.05):    # held dark tone, never steady
    d=z-a;t=tt(d);side=lambda:sum(g*np.sin(pi2*h*r*(1+U(-.002,.002))*t+U(0,6))*uniform_filter1d(wob(d,.25,1,.7),SR//3) for r,g in((1,1),(1.51,.6),(2.02,.5),(2.77,.32),(4.06,.22),(5.43,.14),(7.1,.08)))
    put(st(side)*env(d,min(fi,d/2),fo)[:,None],a,db,'hall')
def swarm(a,z,db,ms,gl=0,fi=1.,fo=.02,hi=2600,pw=1.,bus='hall'):   # a section of strings sliding against each other
    d=z-a;t=tt(d);u=t/d
    def side():
        y=0
        for m in ms:
            for _ in range(2):f=mh(m+U(-.3,.3)+gl*u**1.6+uniform_filter1d(wob(d,-.22,.22,5),4000));p=ph(f);k_=[k for k in range(1,11) if mh(m+max(gl,0))*k<9000];v=sum(np.sin(k*p+k*U(0,6))/k for k in k_);y=y+v*uniform_filter1d(wob(d,.3,1,13),1200)
        return flt(y+.5*np.std(y)*nz(d,1500,6000),'low',hi)
    put(st(side)*(u**pw*env(d,min(fi,d*.9),fo))[:,None],a,db,bus)
def metal(a,d,db,h=520,gl=.0,fi=.4,p=0,bus='hall'):   # bowed sheet metal
    t=tt(d);u=t/d;y=sum(g*np.sin(ph(h*r*(1+gl*u+.006*np.sin(pi2*U(.3,1.1)*t))))*uniform_filter1d(wob(d,0,1,U(8,28)),700)**1.5 for r,g in((1,1),(1.83,.8),(2.79,.7),(3.9,.55),(5.36,.4),(7.28,.3),(9.1,.18)));put(y*env(d,fi,d*.45),a,db,bus,p)
def suck(z,d,db,lo=250,hi=7500):     # reversed tail that lands on z
    t=tt(d);put(st(lambda:nz(d,lo,hi)+1.2*nz(d,60,300))*(np.exp(-(d-t)*4.2/d)*env(d,.05,.006))[:,None],z-d,db,'dry')
def thud(a,db,d=1.8,h0=105,h1=33,bus='hall'):
    t=tt(d);p=ph(h1+(h0-h1)*np.exp(-t*13));s=np.tanh(2.4*np.sin(p)*np.exp(-t*2.6));put(s+.45*flt(np.tanh(5*s),'band',[100,500])+.8*nz(d,60,700)*np.exp(-t*16)+.35*nz(d,1500,6000)*np.exp(-t*90),a,db,bus)
def scare(a,db,d=3.,ms=(61,62,68,69,75,76,81),bus='hall'):    # the big one
    t=tt(d);cr=np.exp(-t*1.5)[:,None];thud(a,db,d,150,27);put(st(lambda:np.tanh(3*nz(d,90,2600))*np.exp(-t*4.5)),a,db-3,'dry')
    swarm(a,a+d,db-4,ms,-1.2,.006,d*.8,5200);metal(a,d,db-9,690,-.12,.004);put(st(lambda:flt(np.tanh(6*sum(np.sin(pi2*mh(m)*t*(1+U(-.004,.004))+U(0,6)) for m in(26,26.3,32,38.1))),'low',1500))*cr*env(d,.01,d*.4)[:,None],a,db-3,'dry')
def tine(m,at,db,b=0,p=0):
    d=2.6;t=tt(d);h=mh(m)*(1+b)*(1+.0025*np.sin(pi2*.9*t));q=ph(h);put(np.sin(q)*np.exp(-t*2)+.3*np.sin(2.76*q)*np.exp(-t*7)+.16*np.sin(6.27*q)*np.exp(-t*18)+.25*nz(d,2500,8000)*np.exp(-t*300),at,db,'hall',p)
# ---------------- the band: pulse, piano, strings, choir, drums
def strings(a,z,db,ms,fi=.5,fo=.35,hi=1900,trem=0,pw=0):
    d=z-a;t=tt(d);u=t/d
    def side():
        y=0
        for m in ms:
            for _ in (0,1):p=ph(mh(m+U(-.09,.09))*(1+.004*np.sin(pi2*U(4.6,5.6)*t+U(0,6))));y=y+sum(np.sin(k*p+U(0,6))/k for k in range(1,9) if mh(m)*k<8000)
        y=flt(y+.25*np.std(y)*nz(d,1200,5000),'low',hi);return y*(1-trem*(.5+.5*np.sin(pi2*11*t))**2)
    put(st(side)*((.35+.65*u**pw if pw else 1)*env(d,min(fi,d/2),min(fo,d/2)))[:,None],a,db,'mus')
def choir(a,z,db,ms,fi=.8,fo=.4):
    d=z-a;t=tt(d)
    def side():
        x=sum(sum(np.sin(k*p+U(0,6))/k**.6 for k in range(1,14) if mh(m)*k<4000) for m in ms for p in [ph(mh(m+U(-.07,.07))*(1+.009*np.sin(pi2*U(4.8,5.8)*t+U(0,6))))]);return sum(g*flt(x,'band',[c*.86,c*1.16]) for c,g in((430,1.),(820,.9),(2600,.25)))
    put(st(side)*env(d,min(fi,d/2),min(fo,d/2))[:,None],a,db,'mus')
def piano(m,at,db,p=0,d=2.8):t=tt(d);h=mh(m);put(sum(np.sin(pi2*h*k*np.sqrt(1+.0006*k*k)*t+U(0,6))*np.exp(-t*(.9+.45*k))/k**.9 for k in range(1,15) if h*k<9000)+.12*nz(d,200,2500)*np.exp(-t*60),at,db,'mus',p)
def bass(m,at,db,d=.3):t=tt(d);h=mh(m);y=sum(np.sin(pi2*h*k*t)/k for k in range(1,16));w=np.exp(-t*16);put(np.tanh(2.2*(flt(y,'low',190)*(1-w)+flt(y,'low',900)*w+.8*np.sin(pi2*h*t)))*env(d,.004,.08),at,db,'mus')
def drum(at,db,p=0,h=62):t=tt(.8);put(np.tanh(2.5*np.sin(ph(h*(1+1.3*np.exp(-t*28))))*np.exp(-t*7))+.5*nz(.8,180,1800)*np.exp(-t*38)+.35*flt(np.tanh(5*np.sin(ph(h*2.1*(1+.4*np.exp(-t*30))))),'band',[110,600])*np.exp(-t*9),at,db,'mus',p)
def braam(at,db,m=26,d=2.6):
    t=tt(d);side=lambda:np.tanh(2.6*sum(np.sin(k*ph(mh(m+o+U(-.05,.05))*(1+0*t))+U(0,6))/k for o in(0,.07,12,18.98) for k in range(1,20) if mh(m+o)*k<6000));w=np.exp(-t*2.2);y=st(side);put((flt(y,'low',320)*(1-w)[:,None]+flt(y,'low',2600)*w[:,None])*env(d,.015,d*.6)[:,None],at,db,'mus')
def score(a,z,I,roots,mot=(),bt=.5,g=0,minor=(0,7,12,15)):     # I = intensity 1..4; layers join as it rises
    bar=4*bt;i=0;L=-25.5+2.1*I+g
    while a+i*bar<z-.12:
        x=a+i*bar;e=min(z,x+bar);R=roots[i%len(roots)];strings(x,min(z,e+.25),L,[R+12+q for q in minor]+([R+37.] if I>=3 else []),.25,.25,1100+450*I,.6 if I>=3 else 0)
        if I>=2 or i%2:choir(x,min(z,e+.25),L-3.5,[R+24,R+31]+([R+30] if I>=3 else []),.4,.25)
        if I<2:piano(R,x,L+3,-.2);piano(R+12,x+2*bt,L-1,-.2) if x+2*bt<z-.1 else None
        else:piano(R-0,x,L+3,-.2)
        for k in range(8 if I<3.5 else 16):
            q=x+k*bt*(.5 if I<3.5 else .25)
            if q<z-.08 and (I>=1.5 or k%4 in(0,3)):bass(R+(12 if I>=3 and k%8 in(3,6) else 0),q,L+(3.5 if k%4==0 else 1),min(.32,z-q))
        if I>=2:
            for q,v in ((0,5),(1.5,1),(2,3),(3.5,1.5)) if I<3 else ((0,6),(.75,2),(1.5,3),(2,5),(2.75,2),(3,3),(3.5,4)):
                if x+q*bt<z-.08:drum(x+q*bt,L+v,(-.3,.3)[int(q*4)%2])
        for k,(q,m) in enumerate(mot):
            if x+q*bt<z-.2 and i%2==0:piano(m,x+q*bt,L+1.5,.35)
        i+=1
# ---------------- foley
def modes(d,fs,k0=14,kk=.09,j=.04):t=tt(d);return sum(np.sin(pi2*f*(1+U(-j,j))*t+U(0,.6))*np.exp(-t*(k0+kk*f))/(1+i*.45) for i,f in enumerate(fs))
def tick(at,db,h=1900,p=0,bus='room'):put(modes(.12,(h,h*1.63,h*2.4),60,.03)+.6*nz(.12,1500,9000)*np.exp(-tt(.12)*260),at,db,bus,p)
def clack(at,db,h=700,p=0,bus='room'):put(modes(.25,(h*.45,h,h*1.7,h*2.9),30,.03)+.7*nz(.25,600,6000)*np.exp(-tt(.25)*130),at,db,bus,p)
def bang(at,db,p=0,bus='hall',big=1.):t=tt(.9);put(1.5*modes(.9,(58,92,151,236,371,612,980),9,.05)*big+1.5*nz(.9,150,2200)*np.exp(-t*42)+.5*nz(.9,2000,7000)*np.exp(-t*170),at,db,bus,p)
def step(at,db,p=0,wood=True):t=tt(.35);put(modes(.35,(74,118,197,322,540) if wood else (60,95,140),20,.07)+.45*nz(.35,200,2400)*np.exp(-t*60),at,db,'room',p)
_ci=modes(.09,(290,640,1130,1850,2950),45,.05,0)
def creak(at,d,db,r0=14,r1=60,p=0,bus='hall'):    # stick and slip: loose pulses through wood
    x=np.zeros(len(tt(d)));s=0
    while s<d-.01:u=s/d;x[int(s*SR)]=U(.35,1)*np.sin(np.pi*min(1,u*1.05+.02))**.6;s+=U(.65,1.4)/(r0+(r1-r0)*np.sin(np.pi*u*.8)**2)
    y=fftconvolve(x,_ci)[:len(x)];put(y+.35*flt(y,'low',300),at,db,bus,p)
def heart(at,db):t=tt(.75);b=lambda s,g:g*np.where(t>s,np.sin(ph(44+38*np.exp(-np.clip(t-s,0,1)*32)))*np.exp(-np.clip(t-s,0,1)*13),0);y=np.tanh(3*(b(0,1)+b(.25,.7)));put(y+.5*flt(y,'band',[110,300]),at,db,'dry')
def breath(at,d,db,out=True,p=0,deep=1.):t=tt(d);n=rg.normal(size=len(t));y=sum(g*flt(n,'band',[c*deep*.82,c*deep*1.2]) for c,g in((420,1),(1150,.8),(2300,.5),(3600,.25)));put(y*np.sin(np.pi*(t/d)**(.55 if out else 1.6))**1.5*(1+.25*np.sin(pi2*21*t)*(deep<.8)),at,db,'room',p)
def air(a,z,db,lo=45,hi=420,fi=.3,fo=.04,rate=.6,mn=.6,bus='dry'):
    d=z-a
    if d>.06:put(st(lambda:nz(d,lo,hi,1)*uniform_filter1d(wob(d,mn,1,rate),int(SR/rate/3)))*env(d,min(fi,d/2),min(fo,d/2))[:,None],a,db,bus)
def buzz(a,z,db,h=120,fi=.1,fo=.02):d=z-a;t=tt(d);put(flt(np.sign(np.sin(pi2*h*t))*wob(d,.6,1,20)+.3*np.sin(pi2*h*2*t),'band',[100,3000])*env(d,fi,fo),a,db,'room',.3)
def whoosh(at,d,db,lo=250,hi=3500,p=0):t=tt(d);put(nz(d,lo,hi)*np.sin(np.pi*t/d)**2,at,db,'room',p)
# ---------------- voice
vo=np.zeros((N+PAD,2))
for s in J['seg']:
    x,sr=sf.read(f"{H}/{F}/dub/{s['p']}.wav");full=np.abs(x)>.012;g=.14/np.sqrt((x[full]**2).mean());x=x[int(s['s']*sr):int(s['e']*sr)];x=resample_poly(x,SR,sr) if sr!=SR else x
    f=int(.012*SR);x=x.copy();x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);x=flt(x,'high',65)*g;x=x+.22*flt(x,'band',[110,240])+.14*flt(x,'high',4200);e=np.sqrt(uniform_filter1d(x**2,int(.04*SR)).clip(1e-9));x=x*np.minimum(1.5,(.15/np.maximum(e,.03))**.4);y=np.stack([x,x],1)
    if s['p'][0]=='V':       # the thing outside the door
        w=2400;o=np.zeros(len(x)+w);win=np.hanning(w)
        for i in range(0,len(x)-w,w//2):o[i:i+w]+=np.interp(np.arange(w)*.66,np.arange(w),x[i:i+w])*win
        o=o[:len(x)];o*=np.sqrt((x**2).mean()/max(1e-12,(o**2).mean()));y=flt(np.stack([.8*x+.7*o,.8*x+.7*np.roll(o,420)],1),'low',4600)*1.25;y=np.concatenate([y,np.zeros((int(1.6*SR),2))]);q=flt(rg.normal(size=(int(2*SR),2)),'band',[200,3000])*np.exp(-tt(2)*2.6)[:,None];q/=np.sqrt((q**2).sum(0));y=y+.5*np.stack([fftconvolve(y[:,c],q[:,c])[:len(y)] for c in(0,1)],1)
    i=int(s['at']*SR);n=min(len(y),len(vo)-i);vo[i:i+n]+=y[:n]
exec(open(f'{H}/{F}/thriller_cues.py').read());exec(open(f'{H}/{F}/thriller_music.py').read())
# ---------------- mix
def irv(d,k,lo,hi):x=flt(rg.normal(size=(int(d*SR),2)),'band',[lo,hi])*np.exp(-tt(d)*k)[:,None];x[:int(.012*SR)]=0;return x/np.sqrt((x**2).sum(0))
rev=lambda x,ir:np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)
X=1.25*B['dry']+1.75*B['room']+1.35*B['hall']+.35*rev(B['room'],irv(.9,6,180,6000))+.5*rev(B['hall'],irv(4.2,1.35,70,4200));M=1.15*B['mus']+.30*rev(B['mus'],irv(3.2,1.8,150,5000))
sp=np.clip(np.sqrt(uniform_filter1d((vo**2).mean(1),7200).clip(0))/.05,0,1);sp=uniform_filter1d(sp,6000)[:,None]
def duck(x,lo,mid):b=flt(x,'band',[280,4200],1);return (x-b)*(1-lo*sp)+b*(1-mid*sp)      # make room only where the voice lives
Q=duck(X,.22,.52)+duck(M,.20,.58);Q=Q-.38*flt(Q,"low",75,1)+.12*flt(Q,"band",[1200,6000],1)*(1-.8*sp);X=np.tanh(1.35*Q)/1.1   # less deep bass, more bite: it has to scare on a phone speaker
V=1.24*vo+.05*rev(vo,irv(.45,10,200,6000));ts=np.arange(len(X))/SR
for a,b,v in CUTS:
    g=np.interp(ts,[a-.006,a,b-.006,b],[1,0,0,1])[:,None];X*=g;V=V*g if v else V
m=X+V
m=m[:N];f=int(.02*SR);m[-f:]*=np.linspace(1,0,f)[:,None]
def lufs(x):
    p=f'/tmp/thr-{F}.wav';sf.write(p,x,SR,subtype='FLOAT');o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;os.remove(p);g=lambda k:float([l for l in o.splitlines() if l.strip().startswith(k)][-1].split()[1]);return g('I:'),g('LRA:')
def limit(x,c=10**(-2.6/20)):
    u=np.abs(resample_poly(x,4,1,axis=0)).max(1);k=u[:len(u)//4*4].reshape(-1,4).max(1);w=int(.005*SR);return x*uniform_filter1d(minimum_filter1d(np.minimum(1,c/np.maximum(k,1e-9)),2*w+1),w)[:,None]
m=m*10**((-13-lufs(m)[0])/20);k=limit(m);m=limit(m*10**((-14-lufs(k)[0])/20));sf.write(f'{H}/{F}/thriller.wav',m,SR,subtype='PCM_24');print(F,'LUFS, range',lufs(m),'nan',bool(np.isnan(m).any()))
