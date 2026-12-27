import numpy as np, soundfile as sf, subprocess
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;N=60*SR;r=np.random.default_rng(3)
S=[.5,6.75,12.8,20.75,27,33.2,37.9,44.55,51.85,55.4]
tt=lambda d:np.arange(int(d*SR))/SR
f=lambda x,k,b:sosfilt(butter(2,b,k,fs=SR,output='sos'),x)
mus=np.zeros((N,2));fx=np.zeros((N,2));vo=np.zeros(N)
def add(b,x,at,g=1,p=0):
    i=int(at*SR);x=x[:max(0,N-i)];b[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2)*1.4;b[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)*1.4
for i,s in enumerate(S):
    x=subprocess.run(['ffmpeg','-v','error','-i',f'vo/{i+1:02d}.wav','-af','asetrate=22700,aresample=48000,atempo=1.0573,highpass=f=65,equalizer=f=130:t=q:w=1:g=4,equalizer=f=3200:t=q:w=1:g=3,acompressor=threshold=0.1:ratio=3.5:attack=5:release=90:makeup=2','-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(x,np.float32);x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.16;a=int(s*SR);vo[a:a+len(x)]+=x[:N-a]
hz=lambda m:440*2**((m-69)/12)
def mar(m,d=.7):
    t=tt(d);h=hz(m);return (np.sin(2*np.pi*h*t)*np.exp(-t*6)+.35*np.sin(2*np.pi*4*h*t)*np.exp(-t*18))*np.minimum(1,t*400)
def pad(m,d):
    t=tt(d);x=sum(((t*hz(m)*(1+c))%1*2-1) for c in(-.004,0,.0045));return f(x,'low',900)*np.minimum(1,np.minimum(t/.5,(d-t)/.5))*.12
def bass(m,d=.45):
    t=tt(d);return np.tanh(2*np.sin(2*np.pi*hz(m)*t))*np.exp(-t*4)*np.minimum(1,t*300)
def kick():
    t=tt(.4);return np.sin(2*np.pi*(45*t+22*(1-np.exp(-t*30))/6))*np.exp(-t*9)
def tom(v=80):
    t=tt(1.2);return (np.sin(2*np.pi*(v*t+3*(1-np.exp(-t*20))))*np.exp(-t*4.5)+f(r.normal(size=len(t)),'low',400)*np.exp(-t*14)*.5)
def shk():
    t=tt(.08);return f(r.normal(size=len(t)),'high',6000)*np.exp(-t*60)
B=.5;CH=[(50,(62,65,69)),(46,(58,62,65)),(41,(60,65,69)),(48,(60,64,67))]  # Dm Bb F C, 120bpm
for b in range(30):
    T=b*2.;ba,c=CH[b%4]
    if T>=52:ba,c=[(53,(65,69,72)),(48,(60,64,67)),(46,(58,62,65)),(41,(60,65,69))][(b-26)%4]
    lv=.6 if T<6 else .8 if T<20 else .6 if T<27 else 1 if T<33 else .75 if T<37 else .9 if T<44 else 1.15 if T<52 else .5 if T<55 else 1.1
    for n in c:add(mus,pad(n-12,2.3),T,.5*lv,(n%5-2)/4);add(mus,pad(n,2.3),T,.3*lv,(n%3-1)/2)
    if b==29:
        add(mus,bass(41,1.6),T,.5);[add(mus,mar(n+12,2),T,.35) for n in(53,57,60,65)];add(mus,tom(60),T,.6);continue
    sp=1 if 27<=T<33 or 44<=T<52 or T>=55 else 2
    for s in range(0,16,sp):add(mus,mar(c[(s*2+s//3)%3]+12*(1+(s%8>4)),.6),T+s*.125,.17*lv*(1.2 if s%4==0 else .8),.5*np.sin(s))
    if T>=2 and not 51.9<T<55:
        for s in range(4):add(mus,bass(ba-(12 if ba>47 else 0),.45),T+s*.5,.3*lv)
        for s in range(4):
            if s%2==0 or T>=27:add(mus,kick(),T+s*.5,.6*lv)
        for s in range(8):add(mus,shk(),T+s*.25,.09*lv*(1.5 if s%2 else 1),.3)
for a in(6.7,12.75,27,33.9,44.5,55.4):add(mus,tom(55),a,.8)
def nz(d,lo,hi):return f(f(r.normal(size=int(d*SR)),'high',lo),'low',hi)
def en(d,a,z):t=tt(d);return np.minimum(1,np.minimum(t/a,(d-t)/z))
def wh(at,d=.7,g=.35):t=tt(d);add(fx,nz(d,300,3500)*np.sin(np.pi*t/d)**2,at,g)
def pop(at,p=900,g=.2):t=tt(.12);add(fx,np.sin(2*np.pi*p*t*(1+t*2))*np.exp(-t*40),at,g,.2)
def ding(at,p=1400,g=.12):t=tt(1);add(fx,(np.sin(2*np.pi*p*t)+.4*np.sin(2*np.pi*p*2.76*t))*np.exp(-t*5),at,g)
for i in range(12):add(fx,tom(70+r.random()*50)[:20000],.05+i*.25,.4,r.random()-.5)
add(fx,nz(4,80,900)*en(4,1.5,1),1.5,.5)
for a in S[1:]:wh(a-.45)
for i in range(8):t=tt(.3);add(fx,np.sin(2*np.pi*(150-i*11)*t)*np.exp(-t*12),7.1+i*.2,.35)
t=tt(3);add(fx,np.sin(2*np.pi*(48*t))*(1+.4*np.sin(2*np.pi*7*t))*en(3,1,1),9.6,.35);
for a in(10,15.9,18.2,18.7,23.2,25,29.4,48.2):pop(a)
t=tt(2.2);add(fx,nz(2.2,60,260)*en(2.2,.6,.6),14.8,1.2);add(fx,tom(48),16,.8)
add(fx,nz(6.3,200,1600)*en(6.3,1,1)*(1+.4*np.sin(2*np.pi*1.7*tt(6.3))),20.8,.22)
for i in range(26):pop(21+r.random()*5.5,350+r.random()*500,.1)
t=tt(6.7);u=t/6.7;add(fx,(nz(6.7,100,900)*(1-u)+nz(6.7,400,4500)*u*.8)*(.15+.85*u**1.5)*np.minimum(1,(6.7-t)/.1),27.1,.7);add(fx,np.sin(2*np.pi*(50*t+6*t*t))*u*u*np.minimum(1,(6.7-t)/.05),27.1,.12)
add(fx,tom(42),33.9,1.5);add(fx,nz(1.4,200,7000)*np.exp(-tt(1.4)*3.5),33.9,.8)
add(fx,nz(4,250,2500)*en(4,.1,.6)*(1+.6*np.sin(2*np.pi*np.cumsum(np.minimum(12,3+tt(4)*5))/SR)),33.9,.2)
t=tt(7);h=np.minimum(60,20+t*22);p=2*np.pi*np.cumsum(h)/SR;add(fx,(np.sin(p)+.5*np.sin(2*p)+.25*np.sin(4*p))*en(7,1,.6),37.8,.16)
for i in range(26):t=tt(.05);add(fx,f(r.normal(size=len(t)),'high',2500)*np.exp(-t*60),41+r.random()*3,.35,r.random()-.5)
ding(41.1,1175,.25);ding(41.2,1760,.2)
for i in range(17):pop(44.75+i*.075,500+i*45,.17)
ding(46.9,1320,.2);t=tt(3.2);add(fx,np.sign(np.sin(2*np.pi*120*t))*np.sin(2*np.pi*60*t)*en(3.2,.6,.8),48.3,.07);t=tt(1.4);add(fx,np.sin(2*np.pi*(200*t+500*t*t))*np.sin(np.pi*t/1.4),48.2,.12)
add(fx,nz(8,300,1800)*en(8,.8,2.5)*(1+.3*np.sin(2*np.pi*.6*tt(8))),51.8,.16)
for i in range(7):q=52.2+i*.42;t=tt(.14);add(fx,np.sin(2*np.pi*(3200*t+2500*t*t*(-1)**i))*np.sin(np.pi*t/.14),q,.04,.6*(-1)**i)
for i in range(13):ding(56.8+i*.08,784*2**([0,2,4,7,9][i%5]/12+i//5),.07)
ir=r.normal(size=(int(1.3*SR),2))*np.exp(-tt(1.3)*5)[:,None];ir/=np.sqrt((ir**2).sum(0))
mus+=.22*np.stack([fftconvolve(mus[:,c],ir[:,c])[:N] for c in(0,1)],1)
e=np.sqrt(fftconvolve(vo**2,np.ones(9600)/9600,'same').clip(0));dk=1-.62*np.clip(e/.07,0,1);dk=np.convolve(dk[::480],np.ones(15)/15,'same');dk[:8]=1;dk=np.interp(np.arange(N),np.arange(len(dk))*480,dk)
rm=.05*np.stack([fftconvolve(vo,ir[:,c])[:N] for c in(0,1)],1)
m=mus*.3*dk[:,None]+fx*.34*(.45+.55*dk[:,None])+vo[:,None]*1.0+rm
m*=np.minimum(1,(N-np.arange(N))/(.7*SR))[:,None];m=np.tanh(m*1.1);sf.write('mix.wav',m/np.abs(m).max()*.89,SR)
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('vo',db(vo),'mus',db(mus*.3*dk[:,None]),'fx',db(fx*.34))
