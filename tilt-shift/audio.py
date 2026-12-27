"""Everything you hear: narration placement, score, effects and the deliberate silences. All sound is synthesised here.
usage: audio.py <model-maker|lighthouse>   -> <film>/final.wav"""
import sys,os,json,subprocess,tempfile
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
H=os.path.dirname(os.path.abspath(__file__));F=sys.argv[1];J=json.load(open(f'{H}/{F}/timeline.json'));SR=48000;D=J['dur'];N=int(D*SR)
LN={l['id']:l for l in J['lines']};T=lambda k:LN[k]['a'];E=lambda k:LN[k]['b'];W=lambda k,i:LN[k]['w'][i]
rg=np.random.default_rng(5);tt=lambda d:np.arange(int(d*SR))/SR;sn=lambda h,t:np.sin(2*np.pi*h*t);mh=lambda m:440*2**((m-69)/12)
def flt(x,k,h,o=2):return sosfilt(butter(o,np.clip(h,8,SR/2-500) if np.isscalar(h) else h,k,fs=SR,output='sos'),x,axis=0)
nz=lambda d,lo,hi:flt(rg.normal(size=int(d*SR)),'band',[lo,hi])
def env(d,a,r):
    n=int(d*SR);e=np.ones(n);i=min(n,max(1,int(a*SR)));e[:i]=np.linspace(0,1,i)**1.5;i=min(n,max(1,int(r*SR)));e[-i:]*=np.linspace(1,0,i)**1.5;return e
class Bus:
    def __init__(s):s.x=np.zeros((N+SR*8,2))
    def add(s,y,at,g=1,p=0):
        assert np.isfinite(y).all(),("bad sound",at)
        i=int(at*SR)
        if i<0:y=y[-i:];i=0
        if i>=N:return
        a=(p+1)*np.pi/4;y=np.stack([y*np.cos(a),y*np.sin(a)],1)*1.2 if y.ndim==1 else y;n=min(len(y),len(s.x)-i);s.x[i:i+n]+=g*y[:n]
    def gate(s,a,b,fi=.01,fo=.02,to=0):  # deliberate silence
        e=np.interp(np.arange(len(s.x))/SR,[a-fi,a,b,b+fo],[1,to,to,1]);s.x*=e[:,None]
mus,fx,amb,dry=Bus(),Bus(),Bus(),Bus()  # dry: hits that must never be ducked
def irv(d,k,lo=200,hi=7000):x=flt(rg.normal(size=(int(d*SR),2)),'band',[lo,hi])*np.exp(-tt(d)*k)[:,None];return x/np.sqrt((x**2).sum(0))
def rev(x,ir,g):return g*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)
# ---- instruments
def box(m,d=2.2,b=0):t=tt(d);h=mh(m)*(1+b);return sum(a*sn(h*r,t)*np.exp(-t*k) for r,a,k in((1,.7,2.2),(2.003,.22,3.5),(3.01,.16,5),(5.42,.10,11),(8.9,.05,20)))+.05*nz(d,3000,9000)*np.exp(-t*160)
def marimba(m,d=1.2):t=tt(d);h=mh(m);return (sn(h,t)*np.exp(-t*5)+.35*sn(h*3.93,t)*np.exp(-t*18)+.1*sn(h*9.2,t)*np.exp(-t*50))*.8
def bow(m,d,a=.6,r=1.,cut=1200,vib=.006,n=3):
    t=tt(d);y=0
    for i in range(n):
        h=mh(m)*(1+(i-(n-1)/2)*.0035);p=np.cumsum(h*(1+vib*np.sin(2*np.pi*(4.9+.3*i)*t+i)*np.minimum(1,t/1.2)))/SR;y=y+sum(np.sin(2*np.pi*k*(p+i*.31))/k for k in range(1,14) if h*k<9000)
    return flt(y,'low',cut)*env(d,a,r)/n*.6
def drone(m,d,a=2,r=2,cut=320,wob=.13):t=tt(d);h=mh(m);y=sum(np.sin(2*np.pi*h*k*t*(1+.0008*j)+j*2+.8*np.sin(2*np.pi*wob*t+k))/k for k in range(1,8) for j in(0,1,2));return flt(y,'low',cut)*env(d,a,r)*.25
def braam(m,d=3.2,cut=2600):
    t=tt(d);y=0
    for k,o in enumerate((0,.06,-.05,12.03,-11.96,7.02)):h=mh(m+o);y=y+sum(np.sin(2*np.pi*h*q*t+k*q)/q for q in range(1,24) if h*q<9000)*(1 if k<3 else .5)
    c=np.tanh(y*.9);l,hh=flt(c,'low',260),flt(c,'low',cut);w=np.exp(-t*1.6);return (l*(1-w)+hh*w)*env(d,.02,d*.65)
def boom(d=2.4,h0=95,h1=30,k=2.2):t=tt(d);p=np.cumsum(h1+(h0-h1)*np.exp(-t*9))/SR;return np.tanh(1.6*np.sin(2*np.pi*p)*np.exp(-t*k))+.5*nz(d,30,240)*np.exp(-t*6)
def riser(d,lo=200,hi=6000):
    t=tt(d);u=t/d;x=rg.normal(size=len(t));y=0
    for i in range(6):c=lo*(hi/lo)**((i+.5)/6);y=y+flt(x,'band',[c*.7,c*1.4])*np.exp(-((u-(i+.5)/6)*5)**2)
    return y*u**1.7+.25*np.sin(2*np.pi*np.cumsum(90*(8**u))/SR)*u**2
def knock(g=1):t=tt(.5);return g*(1.5*sn(104,t)*np.exp(-t*24)+.9*sn(183,t)*np.exp(-t*34)+.5*sn(411,t)*np.exp(-t*60)+.8*nz(.5,150,1500)*np.exp(-t*55))
def click(lo=1500,hi=7000,k=180,d=.08):return nz(d,lo,hi)*np.exp(-tt(d)*k)
def tock(h=2100):t=tt(.09);return nz(.09,1200,6000)*np.exp(-t*220)+.5*sn(h,t)*np.exp(-t*140)
def heart(g=1):t=tt(.6);b=lambda s:np.where(t>s,np.sin(2*np.pi*48*(t-s)*(1+.6*np.exp(-np.clip(t-s,0,1)*30)))*np.exp(-np.clip(t-s,0,1)*13),0);return g*np.tanh(2*(b(0)+.7*b(.23)))
def creak(d,h0,h1,rough=1.):
    t=tt(d);u=t/d;h=h0+(h1-h0)*u+18*np.sin(2*np.pi*1.7*t)+10*np.cumsum(rg.normal(size=len(t)))/np.sqrt(SR);p=np.cumsum(h)/SR;pu=(np.modf(p)[0]<.12)*1.;y=sum(flt(pu,'band',[c*.85,c*1.15]) for c in(420,930,1750,2700));return y*env(d,.05,.12)*(.6+.4*np.sin(2*np.pi*3.1*t+1))*rough
def seq(bus,notes,t0,beat,g,f,pan=.3,**k):
    for i,(q,m) in enumerate(notes):bus.add(f(m,**k),t0+q*beat,g,pan*(-1)**i)
def thunder(d=4.5,near=1):
    t=tt(d);x=flt(rg.normal(size=len(t)),'low',210)*3;e=np.exp(-t*.9)*(1+.6*np.sin(2*np.pi*1.3*t+1)+.4*np.sin(2*np.pi*3.1*t));y=x*np.clip(e,0,None)
    for i in range(int(7*near)):s=int(rg.uniform(0,.5)*SR);c=nz(.25,200,5000)*np.exp(-tt(.25)*22);y[s:s+len(c)]+=c*1.4*near
    return np.tanh(y)
def slow(d,lo,hi,n):return np.interp(tt(d),np.linspace(0,d,max(3,int(d*n))),rg.uniform(lo,hi,max(3,int(d*n))))
def st(f):return np.stack([f(),f()],1)
def bed(b,a,z,lo,hi,g,rate=.5,mn=.4,fi=.4,fo=.4):
    d=z-a
    if d>.05:b.add(st(lambda:nz(d,lo,hi)*uniform_filter1d(slow(d,mn,1,rate),int(SR/rate/2)))*env(d,min(fi,d/2),min(fo,d/2))[:,None],a,g)
# ---- narration
vo=np.zeros((N+SR*8,2));REF=None
for s in J['seg']:
    p=f"{H}/{F}/dub/{s['p']}.wav"
    if not os.path.exists(p):continue
    x,sr=sf.read(p);full=np.abs(x)>.012;g=.095/np.sqrt((x[full]**2).mean());x=x[int(s['s']*sr):int(s['e']*sr)];x=resample_poly(x,SR,sr) if sr!=SR else x
    f=int(.012*SR);x=x.copy();x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);x=flt(x,'high',70)*g;e=np.sqrt(uniform_filter1d(x**2,int(.04*SR)).clip(1e-9));x=x*np.minimum(1.5,(.10/np.maximum(e,.02))**.35);y=np.stack([x,x],1)
    if s['p'][0]=='V':  # the thing outside: same words, doubled an octave of dread lower, through a door
        n=len(x);lo=np.interp(np.arange(n),np.arange(int(n*1))*1.,x);ph=[]
        def shift(x,r,w=2400):
            o=np.zeros(len(x)+w);h=w//2;win=np.hanning(w)
            for i in range(0,len(x)-w,h):c=int(i);q=x[c:c+w];z=np.interp(np.arange(w)*r,np.arange(w),q,right=0);o[i:i+w]+=z*win
            return o[:len(x)]
        l=shift(x,.70);l2=shift(x,.985);l=l/max(1e-6,np.sqrt((l**2).mean()))*np.sqrt((x**2).mean());y=np.stack([.80*x+.55*l,.80*x+.55*np.roll(l,300)+.2*l2],1);y=flt(y,"low",5200)*1.5;tail=np.zeros((int(2.2*SR),2));y=np.concatenate([y,tail]);y=y+rev(y,irv(2.4,2.2,250,3500),.45)
    i=int(s['at']*SR);n=min(len(y),len(vo)-i);vo[i:i+n]+=y[:n]
SIL=[]  # (start,end) absolute silence, voice included in the design
exec(open(f'{H}/{F}/cues.py').read())
# ---- mix
room=irv(1.5,3.6);hall=irv(3.4,1.5,120,5000)
M=mus.x+rev(mus.x,hall,.30);X=fx.x+rev(fx.x,room,.14);A=amb.x;Y=dry.x+rev(dry.x,hall,.16)
e=np.sqrt(uniform_filter1d((vo**2).mean(1),9600).clip(0));dk=np.clip(e/.045,0,1);dk=uniform_filter1d(dk,7200)[:,None]
rms=lambda x:np.sqrt((x**2).mean())
M=.60*M*(1-.50*dk);X=.72*np.tanh(X)*(1-.45*dk);A=1.15*A*(1-.30*dk);Y=.80*Y;vo=1.18*vo
m=M+X+A+Y+vo+rev(vo,irv(.5,9),.05)
for a,b in SIL:m*=np.interp(np.arange(len(m))/SR,[a-.012,a,b-.01,b],[1,0,0,1])[:,None]
m=m[:N];f=int(.03*SR);m[-f:]*=np.linspace(1,0,f)[:,None];m/=np.abs(m).max()
p=tempfile.mktemp('.wav');sf.write(p,m*.8,SR);I=[l for l in subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.splitlines() if l.strip().startswith('I:')][-1];os.remove(p)
m=m*.8*10**((-14-float(I.split()[1]))/20)  # -14 LUFS, then a true-peak limiter at -3 dB
u=np.abs(resample_poly(m,4,1,axis=0)).max(1);k=u[:len(u)//4*4].reshape(-1,4).max(1);gn=np.minimum(1,10**(-3/20)/np.maximum(k,1e-9));w6=int(.006*SR);gn=uniform_filter1d(minimum_filter1d(gn,2*w6+1),w6);sf.write(f'{H}/{F}/final.wav',m*gn[:,None],SR,subtype='PCM_24')
q=(e>.03)[:N];db=lambda x,k:round(20*np.log10(rms(x[:N][k])+1e-9),1)
print(F,'under speech: voice',db(vo,q),'score',db(M,q),'fx',db(X,q),'amb',db(A,q),'| gaps: score',db(M,~q),'fx',db(X,~q),'amb',db(A,~q),'hits',db(Y,~q),'limiter max',round(20*np.log10(gn.min()),1),'nan',bool(np.isnan(m).any()))
