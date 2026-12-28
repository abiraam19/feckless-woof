"""KEEP IT DARK sound kit: every sound is made here from numbers, nothing is downloaded. Times in seconds, levels in dB."""
import numpy as np,soundfile as sf,subprocess,re
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000;rg=np.random.default_rng(4);pi2=2*np.pi
class Mix:
    def __init__(s,D):s.D=D;s.n=int(D*SR);s.dry=np.zeros((s.n+SR*6,2));s.wet=s.dry.copy();s.v=s.dry.copy()
    def put(s,x,a,db,pan=0,wet=.3,voice=0):
        x=np.asarray(x)*10**(db/20)
        if a<0:x=x[int(-a*SR):];a=0
        i=int(a*SR);x=x[:max(0,len(s.dry)-i)];st=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.414
        if voice:s.v[i:i+len(x)]+=st
        else:s.dry[i:i+len(x)]+=st;s.wet[i:i+len(x)]+=st*wet
    def out(s,path,silent=(),lufs=-14.):
        t=np.arange(int(2.6*SR))/SR;ir=rg.normal(size=(len(t),2))*np.exp(-t*2.6)[:,None];ir=sosfilt(butter(2,[180,3800],'band',fs=SR,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0))
        fx=s.dry+np.stack([fftconvolve(s.wet[:,c],ir[:,c])[:len(s.wet)] for c in(0,1)],1)*1.3
        e=np.convolve(np.abs(s.v).max(1),np.ones(4800)/4800,'same');duck=1-.45*np.clip(e/.03,0,1);duck=np.convolve(duck,np.ones(7200)/7200,'same');fx*=duck[:,None]
        for a,z in silent:g=np.ones(len(fx));g[int(a*SR):int(z*SR)]=.03;g=np.convolve(g,np.ones(1400)/1400,'same');fx*=g[:,None]
        x=(fx+s.v)[:s.n];f=int(.25*SR);x[-f:]*=np.linspace(1,0,f)[:,None]
        for _ in range(4):
            sf.write(path,x,SR,subtype='PCM_24');r=subprocess.run(['ffmpeg','-hide_banner','-i',path,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]);x=x*10**((lufs-L)/20);pk=.75;x=np.where(np.abs(x)>pk*.7,np.sign(x)*(pk*.7+pk*.3*np.tanh((np.abs(x)-pk*.7)/(pk*.3))),x)
        sf.write(path,x,SR,subtype='PCM_24');print('LUFS',L,'peak',round(20*np.log10(np.abs(x).max()),1))
tt=lambda d:np.arange(int(d*SR))/SR
def env(d,a,r):t=tt(d);return np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
def nz(d,lo,hi):x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.normal(size=int(d*SR)+2000))[2000:];return x/np.sqrt((x**2).mean())*.3
def wob(d,a,b,f):n=max(4,int(d*f)+3);return a+(b-a)*np.interp(tt(d)*f,np.arange(n),rg.random(n))
ph=lambda f:pi2*np.cumsum(f)/SR
def wind(m,a,z,db):d=z-a;m.put(nz(d,160,700)*wob(d,.4,1,.8)*env(d,.6,.6),a,db,-.3);m.put(nz(d,900,2600)*wob(d,.1,1,.7)*env(d,.6,.6),a,db-9,.35)
# ---- the machine, always heard from where the camera is. d = metres, p = left/right. Measured against the reference film: boom 21-37 Hz, tail .75 s,
# three beats .95 s apart, then a pause. Distance changes level, brightness, echo, delay and which details can be heard; nothing else may.
REF=22.
def far(d):return dict(db=-26*np.log10(max(d,8)/REF),lp=float(np.clip(14000*np.exp(-d/26),260,14000)),wet=float(np.clip(.12+d/75,.12,1.5)),near=float(np.clip((46-d)/30,0,1)))
def low(x,f):return sosfilt(butter(2,min(f,20000),'low',fs=SR,output='sos'),x)
def step(m,a,d,p=0,db=-3,run=0):
    q=far(d);A=db+q['db'];air=a+min(d/343,.4)      # the ground carries the boom at once, the crunch comes through the air a moment later
    t=tt(2.4);boom=np.sin(ph(24+34*np.exp(-t*9)))*np.exp(-t*(3.0 if not run else 4.6))+.5*np.sin(ph(37+60*np.exp(-t*16)))*np.exp(-t*5);m.put(np.tanh(1.6*boom)*env(2.4,.004,.3),a,A,p*.35,.2*q['wet'])
    t=tt(1.1);k=np.sin(ph(62+150*np.exp(-t*20)))*np.exp(-t*7)+.6*np.sin(ph(118+190*np.exp(-t*26)))*np.exp(-t*10);m.put(low(np.tanh(2.4*k),q['lp']*.7+200),a,A-1,p*.6,q['wet'])      # the part a phone speaker can play
    m.put(low(nz(.8,45,340)*np.exp(-tt(.8)*7),q['lp']),a+.004,A+1,p*.7,q['wet'])
    m.put(low(nz(.9,300,7000)*np.exp(-tt(.9)*9)*wob(.9,.35,1,34),q['lp']),air,A-7,p,q['wet'])
    if q['near']>0:      # close enough to hear plates ring, snow rain down and glass shiver
        n=20*np.log10(q['near']+1e-3);t=tt(1.7);m.put(sum(np.sin(pi2*f*t)*np.exp(-t*(3+k))/(k+1) for k,f in enumerate((187,311,476,733)))*.4,air+.03,A-13+n,p,.9);m.put(nz(1.3,1500,8000)*env(1.3,.25,.9)*wob(1.3,.1,1,45),air+.18,A-24+n,p,.2);m.put(sum(np.sin(pi2*f*tt(.5)) for f in(1870,2630,3410))*nz(.5,8,40)*np.exp(-tt(.5)*7),a+.05,A-24+2*n,.35,.1)
def joints(m,a,d,p=0,db=-22):      # a leg on its way down: motor whine and a dry squeal, one second before the foot lands
    q=far(d);n=20*np.log10(max(q['near'],.05));t=tt(.62);f=190+230*np.sin(np.pi*t/.62);m.put(low((np.sin(ph(f))+.4*np.sin(ph(f*2.01))+.5*nz(.62,1200,3500))*env(.62,.08,.12)*wob(.62,.5,1,40),q['lp']),a+min(d/343,.4),db+q['db']+n,p,q['wet'])
# THE HUM, measured in the reference film (5:11 to 6:26): one steady 55 Hz tone with these overtones, level drifting by about 18 % two to six times in ten seconds.
# phone = dB added to the overtones so that small speakers, which cannot play 55 Hz, still carry it. 0 = exactly the measured mix.
HUM=((55.,0),(110.,-15),(164.5,-30),(220.,-24),(440.5,-31),(882.5,-35))
def motor(m,body,db=-13,phone=8):      # body from the picture: [{t,d,pan}]; the hum grows and dies with that distance
    T=np.array([b['t'] for b in body]);D=np.array([b['d'] for b in body]);P=np.array([b['pan'] for b in body]);d=T[-1]-T[0];t=tt(d);k=np.interp(t+T[0],T,D);k=np.convolve(np.pad(k,4800,mode='edge'),np.ones(9601)/9601,'valid')[:len(t)];g=(12/np.maximum(k,12))**1.15;w=1+.18*np.sqrt(2)*sum(np.sin(pi2*f*t+i)*v for i,(f,v) in enumerate(((.21,.62),(.4,.57),(.52,.55))))
    x=sum(10**((v+(phone if f>60 else 0))/20)*np.sin(pi2*f*t+i) for i,(f,v) in enumerate(HUM));m.put(x*w*g*env(d,1.2,.3),T[0],db,0,.05)
# things that break. size 0..1: 0.3 = a window and its wall, 1 = a whole house. d = metres
def crash(m,a,d,p=0,size=1.,db=-4,glass=0):
    q=far(d);A=db+q['db'];L=.7+2.6*size;m.put(low(nz(L,40,260)*np.exp(-tt(L)*(4-2.4*size)),q['lp']),a,A,p*.4,q['wet']);n=int(14+46*size);tm=np.sort(rg.random(n)**1.7)*(.35+1.7*size)
    for i,u in enumerate(tm):      # wood: every crack is a snap plus the hollow knock of the board
        f=rg.uniform(140,620);l=.16;v=tt(l);c=nz(l,700,6500)*np.exp(-v*70)+.8*np.sin(ph(f*(1+.5*np.exp(-v*60))))*np.exp(-v*30);m.put(low(c,q['lp']),a+u,A-3-7*rg.random()-5*u/(.35+1.7*size),float(np.clip(p+rg.uniform(-.5,.5),-1,1)),.5*q['wet'])
    for u in rg.random(int(3+5*size))*(.2+1.2*size):v=tt(.5);f=rg.uniform(70,130);m.put(low(np.tanh(2*np.sin(ph(f*(1+np.exp(-v*18))))*np.exp(-v*9)),q['lp']),a+u,A-3,p,.6)
    if glass:
        for u in rg.random(34)**1.6*.9:v=tt(.35);f=rg.uniform(2100,6800);m.put((np.sin(pi2*f*v)+.5*np.sin(pi2*f*1.51*v))*np.exp(-v*rg.uniform(14,40)),a+u,A-15-8*rg.random(),rg.uniform(-.6,.6),.3)
        m.put(nz(.5,2500,11000)*np.exp(-tt(.5)*11),a,A-7,p,.3)
    m.put(low(nz(1.5+2*size,300,2600)*env(1.5+2*size,.2,1.2),q['lp']),a+.25,A-19,p,.4)
def call(m,a,d,db,dist=22,p=0,drop=0):      # its voice: 46 Hz times 3, 4 and 6, over a growl. drop>0 = lower, for others answering
    q=far(dist);t=tt(d);k=(1-.05*drop)*(1-.03*(t/d)**2);x=sum(v*np.sin(ph(f*k)+.5*np.sin(pi2*4.7*t)) for f,v in((138,.8),(184,1),(275.5,.7),(367,.25),(46,.9),(35,.6)));x=np.tanh(1.8*x*wob(d,.75,1,16))*.55+.18*nz(d,300,2400)*wob(d,.2,1,22);m.put(low(x*env(d,.05,min(.5,d*.3)),max(q['lp'],500)),a+min(dist/343,1.5),db+q['db'],p,.5+q['wet'])
def groan(m,a,d,db,f0=74,f1=52,p=0):t=tt(d);f=f0+(f1-f0)*t/d+3*np.sin(pi2*5.3*t)*wob(d,0,1,6);x=sum(np.sign(np.sin(ph(f*k)))*g for k,g in((1,.5),(1.503,.3),(2.76,.22)));x=sosfilt(butter(2,[110,1500],'band',fs=SR,output='sos'),x)*wob(d,.3,1,13);m.put(x*env(d,.12,.3),a,db,p,.8)
def servo(m,a,d,db,f0=240,f1=520,p=0):t=tt(d);f=f0+(f1-f0)*np.sin(np.pi*t/d);m.put((np.sin(ph(f))+.4*np.sin(ph(f*2.01))+.5*nz(d,1200,3500))*env(d,.03,.08)*wob(d,.6,1,40),a,db,p)
def click(m,a,db,f=2100,p=0):t=tt(.06);m.put(np.sin(pi2*f*t)*np.exp(-t*160)+.6*nz(.06,1500,8000)*np.exp(-t*120),a,db,p,.15)
def breath(m,a,d,db,p=0):m.put(nz(d,500,3200)*np.sin(np.pi*tt(d)/d)**1.5*wob(d,.6,1,20),a,db,p,.05)
def heart(m,a,db):
    for o,g in((0,0),(.2,-4)):t=tt(.3);m.put(np.sin(ph(48+34*np.exp(-t*24)))*np.exp(-t*13),a+o,db+g,0,.05)
def drone(m,a,z,db,notes=(33,34,45),up=8):
    d=z-a;t=tt(d);x=0
    for i,n in enumerate(notes):f=440*2**((n-69)/12);x=x+np.sin(ph(np.full(len(t),f)*(1+.002*np.sin(pi2*(.13+.07*i)*t))))+.35*np.sin(ph(np.full(len(t),2.003*f)))
    m.put(x*.25*10**(up*(t/d-1)/20)*env(d,.8,.03),a,db,0,.6)
def riser(m,a,z,db):d=z-a;t=tt(d);k=t/d;m.put((np.sin(ph(180*2**(3*k**1.6)))*.35+np.sin(ph(191*2**(3*k**1.6)))*.35+nz(d,600,5000)*k)*k**2.2*env(d,.05,.01),a,db,0,.5)
def bell(m,n,a,db,p=0):t=tt(4);f=440*2**((n-69)/12);m.put((np.sin(pi2*f*t)+.4*np.sin(pi2*2.76*f*t)*np.exp(-t*3)+.2*np.sin(pi2*5.4*f*t)*np.exp(-t*7))*np.exp(-t*1.5),a,db,p,.8)
def voice(m,path,a,db=-3):x,r=sf.read(path);x=x if x.ndim==1 else x.mean(1);x=resample_poly(x,SR,r);x=sosfilt(butter(2,85,'high',fs=SR,output='sos'),x);x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.13;m.put(x,a,db+3,0,0,1)
