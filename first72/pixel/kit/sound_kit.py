# Shared sound kit for the series. An episode sets H (its folder), runs this file, places sounds by CUE and shot name, then calls finish().
import os,sys,json,re,time,subprocess
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
t00=time.time();J=json.load(open(H+'/timeline.json'));SR=48000;D=J['dur'];N=int(D*SR);PAD=SR*8;R3=H+'/../../../'
LN={l['id']:l for l in J['lines']};T=lambda k:LN[k]['a'];E=lambda k:LN[k]['b']
def W(k,s,n=0):
    l=LN[k]
    for i,w in enumerate(l['t']):
        if i>=n and re.sub('[^a-z0-9]','',w.lower()).startswith(s):return l['w'][i]
    raise SystemExit(f'no word {k} {s}')
src=open(R3+'tilt-shift/thriller.py').read();exec(src[src.index('rg=np.random'):src.index('# ---------------- voice')])
LT=open(R3+'last-train/sound.py').read();exec(LT[LT.index('HIT=[]'):LT.index('# ================= the film')])
Z=json.load(open(H+'/out/shots.json'));C=Z['CUE'];SH={n:(a,z) for n,a,z in Z['SH']}
def tone(a,d,f,db):t=tt(d);put(np.sin(pi2*f*t)*env(d,.004,.03),a,db,'room')
def static(a,z,db):d=max(.05,z-a);t=tt(d);put(nz(d,700,5200)*(.35+.65*wob(d,0,1,14))*env(d,.02,.05),a,db,'room')
def run_(a,z,db,f=1.):d=max(.15,z-a);put(st(lambda:(nz(d,500*f,6000)+.8*nz(d,150,700)*wob(d,.4,1,18))*env(d,.03,.08)),a,db,'room')
def rain(a,z,db,out=0,fo=.25):      # out=1: outside, bright with drops; out=0: through a wall
    d=z-a;put(st(lambda:(nz(d,700,9500 if out else 1500)*wob(d,.75,1,3)+.7*nz(d,120,500))*env(d,.12,fo)),a,db,'room')
    if out:
        for x in np.random.default_rng(int(a*10)).uniform(0,d-.1,int(d*7)):tick(a+x,db-3-6*(x%.7),2200+1500*(x%.5),1.2*((x*7.3)%1)-.6)
def siren(a,z,db,p=0,k=0):d=z-a;t=tt(d);f=700+260*np.sin(pi2*(.55+.13*k)*t+k*1.7);put((np.sin(ph(f))+.35*np.sin(2*ph(f)))*env(d,.25,.06),a,db,'hall',p)
def engine(a,z,db):d=z-a;t=tt(d);f=48+34*np.minimum(1,t/1.2);put((saw(f)*.6+np.sin(ph(f*.5))+.4*nz(d,60,300))*env(d,.12,.5),a,db,'room')
def thunder(a,db,p=0):d=2.8;t=tt(d);put((nz(d,30,220)*np.exp(-t*1.5)*wob(d,.5,1,9)+.5*nz(d,200,1800)*np.exp(-t*7))*env(d,.01,.4),a,db,'hall',p)
def wet(a,db,p=0):d=.2;t=tt(d);put(nz(d,300,2400)*np.exp(-t*24)+.7*np.sin(ph(95-150*t))*np.exp(-t*20),a,db,'room',p)
def tune_(a,d,db):t=tt(d);put(np.sin(ph(500+1700*(t/d)))*env(d,.05,.2)*wob(d,.2,1,20),a,db,'room')
SFX=H+'/../sfx'
def clip(name,a,db,where='room',p=0,s0=0,z=None,fo=.15,lo=0,hi=0):      # a sound from the library sfx/ (made with MOSS-SoundEffect): from second s0, at most z seconds
    x,r=sf.read(f'{SFX}/{name}.wav');x=x if x.ndim==1 else x.mean(1);x=x[int(s0*r):int((s0+z)*r) if z else None].copy()
    if r!=SR:x=resample_poly(x,SR,r)
    n=len(x);f=min(n//3,int(fo*SR));x[-f:]*=np.linspace(1,0,f)**1.5;k=min(n//4,96);x[:k]*=np.linspace(0,1,k)
    if lo:x=sosfilt(butter(2,lo,'low',fs=SR,output='sos'),x)
    if hi:x=sosfilt(butter(2,hi,'high',fs=SR,output='sos'),x)
    put(x,a,db,where,p)
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/f1-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".8*duck(M,.20,.55)"),("TGT=6.5","TGT=8.2"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.36,1.1)"),("Q=duck(X,","Q=duck(FX*X,")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
FX=.965      # effects 3.5% quieter than the first mix, the user's wish from episode 2 on
def finish(silent=()):
    global X,m;exec(B_,globals())      # X = music and effects only, m = the finished mix with the voices
    if silent:      # true quiet: tails sink 14 dB inside the marked silences
        g=np.ones(len(X))
        for p,q in silent:g[int(p*SR):int(q*SR)]=.2
        g=uniform_filter1d(g,int(.3*SR))[:,None];X=X*g;m=m*g;sf.write(H+'/out/mix.wav',m,SR,subtype='PCM_24')
    w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.4,.05)]);q=[(round(i*.05,2),round(v,1)) for i,v in enumerate(w) if v<-42];print('quiet spots',q[:4],len(q),'median',round(np.median(w),1));print('silences',[(round(a,2),round(z,2),round(20*np.log10(np.sqrt((m[int(a*SR):int(z*SR)]**2).mean())+1e-9),1)) for a,z in silent]);json.dump([round(float(v),1) for v in w],open(H+'/out/level.json','w'))
