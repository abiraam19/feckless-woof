import numpy as np,soundfile as sf,subprocess,json
from scipy.signal import butter,sosfilt,fftconvolve
J=json.load(open('timeline.json'));SR=48000;D=J['dur'];N=int(D*SR);T={x['id']:x['a'] for x in J['lines']};E={x['id']:x['b'] for x in J['lines']};r=np.random.default_rng(5)
WT={x['id']:x['w'] for x in J['lines']};wd=lambda i,n:WT[i][min(n,len(WT[i])-1)]
EMO=dict(d2=.72,d3=.85,d4=1.3,c3=1.12,e2=1.12,b1=1.08,g2=.85,g3=1.05,z1=1.0)
tt=lambda d:np.arange(int(d*SR))/SR
f=lambda x,k,b,o=2:sosfilt(butter(o,b,k,fs=SR,output='sos'),x)
nz=lambda d,lo,hi:f(f(r.normal(size=int(d*SR)),'high',lo),'low',hi)
def en(d,a,z):t=tt(d);return np.clip(np.minimum(t/a,(d-t)/z),0,1)
sn=lambda h,t:np.sin(2*np.pi*h*t)
mus=np.zeros((N,2));fx=np.zeros((N,2));vo=np.zeros(N)
def add(b,x,at,g=1,p=0):
    i=max(0,int(at*SR));x=x[:max(0,N-i)];b[i:i+len(x),0]+=x*g*np.sqrt(1-p);b[i:i+len(x),1]+=x*g*np.sqrt(1+p)
for L in J['lines']:
    pol='highpass=f=60,equalizer=f=120:t=q:w=1:g=4,equalizer=f=3000:t=q:w=1:g=3,acompressor=threshold=0.14:ratio=2.6:attack=6:release=120:makeup=1.6'
    if L['id']=='r1':pol='highpass=f=500,lowpass=f=2600,volume=2,acompressor=threshold=0.05:ratio=8'
    c=['ffmpeg','-v','error','-i',f"vo/{L['id']}.wav",'-af',f"aresample=48000,rubberband=tempo={L['k']}:formant=preserved,{pol}",'-ac','1','-f','f32le','-']
    x=np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32);x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.16;a=int(L['a']*SR);x=x[:N-a];G=EMO.get(L['id'],1);x=np.tanh(x*G*1.6)/1.6;vo[a:a+len(x)]+=x*(.75 if L['id']=='r1' else 1)
hz=lambda m:440*2**((m-69)/12)
def pad(m,d,c=600):
    t=tt(d);return f(sum(((t*hz(m)*(1+q))%1*2-1) for q in(-.005,0,.006)),'low',c)*en(d,1,1)*.12
def boom(h=42,d=2):t=tt(d);return (np.sin(2*np.pi*(h*t+4*(1-np.exp(-t*18))))*np.exp(-t*2.8)+nz(d,30,500)*np.exp(-t*9)*.6)
def clang(h=180,d=1.6):t=tt(d);return sum(sn(h*k,t)*np.exp(-t*(3+k)) for k in(1,1.52,2.31,3.17,4.6))*.4+nz(d,200,5000)*np.exp(-t*30)
def tick():t=tt(.05);return sn(2100,t)*np.exp(-t*110)
# score: dark D minor
bar=3.0;C=[(38,(50,53,57)),(34,(50,53,58)),(36,(48,51,55)),(33,(49,52,57))]
for b in range(int(D/bar)+1):
    t0=b*bar;bs,c=C[b%4];hot=T['d4']-1<t0+1<E['d4']+1;q=T['d2']-1<t0+1<T['d4']-1 or T['g1']-.5<t0+1<T['z1'] or T['e1']-.5<t0+1<T['e2'];ten=T['c2']<t0+1<T['d1']
    add(mus,pad(bs,bar+1,260),t0,1.5)
    for n in c:add(mus,pad(n,bar+1,500 if not hot else 1100),t0,.32 if not q else .16,(n%5-2)/4)
    if q:continue
    for s in range(12 if not hot else 24):
        d=bar/(12 if not hot else 24);t=tt(.3);n=bs+12+(0,0,7,0,12,7)[s%6];add(mus,f(((t*hz(n))%1*2-1)*np.exp(-t*12),'low',900 if hot else 480),t0+s*d,.2)
    for s in(0,1.5)if not hot else(0,.75,1.5,2.25):t=tt(.5);add(mus,np.sin(2*np.pi*(44*t+3*(1-np.exp(-t*30))))*np.exp(-t*8),t0+s,.7)
    t=tt(2.5);add(mus,(sn(hz(c[b%3]+24),t)+.3*sn(2*hz(c[b%3]+24),t))*np.exp(-t*2.2),t0+.75,.09,.3)
def wind(a,b,g=.2):d=b-a;add(fx,nz(d,150,900)*en(d,.5,.6)*(1+.5*sn(.35,tt(d))),a,g)
def whoosh(a,d=.8,g=.5):add(fx,nz(d,200,3000)*np.sin(np.pi*tt(d)/d)**2,a,g)
def growl(a,d=1.2,g=.35,p=0):
    t=tt(d);h=55+r.random()*35+12*sn(5+r.random()*3,t);s=(np.cumsum(h)/SR)%1*2-1;s=s*(1+.8*sn(27,t))+r.normal(size=len(t))*.3
    add(fx,(f(s,'band',[350,800])+f(s,'band',[1000,1500])*.5)*np.sin(np.pi*t/d)**.7,a,g,p)
SL=wd('h1',4);CLR=wd('d3',2)+.25;RUN=wd('d4',3);SE=wd('e2',5)+.3;LK=wd('f1',3);FX=wd('f2',5)+.2
def door(a,g=1):add(fx,clang(95,2),a,.9*g);add(fx,boom(48,1),a,.8*g)
def heart(a,g=1.1):
    for o,q in((0,1),(.22,.7)):t=tt(.3);add(fx,np.sin(2*np.pi*(48*t+1.5*(1-np.exp(-t*40))))*np.exp(-t*14),a+o,q*g)
def steps(a,b,dt,g=.6):
    i=0
    while a+i*dt<b:t=tt(.09);add(fx,nz(.09,100,900)*np.exp(-t*45),a+i*dt,g,.4*(-1)**i);i+=1
def hum(a,b,g=.05):d=b-a;add(fx,sum(sn(h,tt(d)) for h in(60,120))*en(d,.4,.4),a,g)
def fan(a,b,g=.2):d=b-a;t=tt(d);add(fx,(nz(d,200,1300)*.7+sn(95,t)*.3)*en(d,.5,.8),a,g)
def drip(a):t=tt(.1);add(fx,sn(500+r.random()*500,t*(1+t*4))*np.exp(-t*38),a,.25,r.random()-.5)
def crackle(a,b,g=.3):
    d=b-a;x=nz(d,700,5000)*(.35+.65*(np.repeat(r.random(int(d*22)+2),SR//22)[:int(d*SR)]>.55));add(fx,x*en(d,.05,.1),a,g)
wind(0,SL+.3,.28);steps(.05,SL,.11,.8)
for i in range(8):growl(r.random()*2.2,1+r.random(),.3,r.random()*1.4-.7)
door(SL+.15,1.6);add(fx,boom(33,3),SL+.15,1.3);door(SL+.6,.9);add(fx,clang(420,.5),SL+1,.25)
hum(T['h2'],T['i1'],.07);add(fx,boom(36,2.6),wd('h2',5),1);heart(wd('h2',7)+.1)
for a in('i1','i2','a1','a2','b1','b2','c1','c3','d1','d2','e1','f1','g1','g3','z1','z2'):whoosh(T[a]-.4,.75,.35)
add(fx,boom(34,3),T['i1']+.1,1.1);wind(T['i1'],wd('i2',7),.18)
for i in range(6):growl(T['i2']+r.random()*1.8,1.1,.32,r.random()-.5)
add(fx,boom(32,3),wd('i2',9),1.5)
for i in range(6):add(fx,clang(520+i*40,.22),T['a1']+.15+i*.2,.16)
add(fx,clang(210,.7),wd('a1',3)+.35,.35)
for i in range(22):t=tt(.05);add(fx,sn(900+i*22,t)*np.exp(-t*80),wd('a1',4)+i*(E['a1']-wd('a1',4))/22,.16)
d=T['b1']-T['a2']-.2;add(fx,nz(d,150,1100)*en(d,.5,.5)*(1+.5*sn(1.9,tt(d))),T['a2'],.2);[drip(T['a2']+r.random()*d) for i in range(14)]
for i in range(7):heart(T['b1']+.2+i*(.75-.05*i),1.2)
steps(T['b1'],E['b1'],.23,.35);d=E['b1']-T['b1'];t=tt(d);add(fx,(sn(1,900*t+160*t*t)+sn(1,906*t+165*t*t))*en(d,d*.8,.1),T['b1'],.05)
hum(T['b2'],T['c1'],.05)
for i,h in((5,240),(6,1000),(7,130)):add(fx,clang(h,.35),wd('b2',i)+.05,.2)
for i in range(9):add(fx,tick(),T['b2']+i*.5,.22)
t=tt(2.6);add(fx,np.sin(2*np.pi*(110*t-19*t*t))*np.exp(-t*.9),T['c1']+.1,.35);add(fx,nz(2.4,200,1200)*np.exp(-tt(2.4)*1.6),T['c1'],.35)
d=T['d1']-T['c1']-1;t=tt(d);add(fx,nz(d,60,260)*(1+.8*sn(.4,t))*en(d,1,.5),T['c1']+1,.5)
for i in range(int((T['c3']-T['c2'])/.7)):t=tt(.13);add(fx,sn(980,t)*en(.13,.01,.03),T['c2']+i*.7,.1)
for i in range(4):add(fx,nz(.9,300,1500)*np.sin(np.pi*tt(.9)/.9)**2,T['c2']+.3+i*1.3,.13)
wind(wd('c3',2),E['d4']+.8,.3);add(fx,boom(36,2.4),wd('c3',4),1)
door(T['d1']+.1,.45);steps(T['d1']+.4,E['d1']+.3,.32,.4)
for i in range(16):t=tt(.16);add(fx,nz(.16,1500,6000)*np.sin(np.pi*t/.16)**2,T['d2']+.1+i*.42,.11,.3*(-1)**i)
for i in range(7):growl(T['d2']+r.random()*4.5,1.5,.13,r.random()*1.6-.8)
for i in range(6):heart(T['d2']+.2+i*.95,.8)
for i in range(8):add(fx,nz(.12,150,2600)*np.exp(-tt(.12)*30),T['d3']+.1+i*.1,.5,r.random()-.5)
fan(CLR,CLR+2.4,.35);add(fx,nz(1.2,500,6000)*np.exp(-tt(1.2)*3),CLR,.4)
for i in range(5):growl(wd('d3',4)+i*.25,1.1,.25+.05*i,.6-.3*i)
add(fx,boom(40,2),T['d4'],1.4);t=tt(1.2);add(fx,sum(np.sign(sn(h,t)) for h in(311,329,466))*np.exp(-t*2.6),T['d4'],.09)
for i in range(16):growl(T['d4']+r.random()*2.6,.9+r.random()*.7,.45,r.random()*1.6-.8)
steps(wd('d4',2),E['d4']+.85,.13,.9);door(E['d4']+.92,1.7);add(fx,boom(33,2.5),E['d4']+.92,1.3)
for i in range(3):add(fx,clang(80,.9),E['d4']+1.3+i*.33,.5)
hum(T['e1'],T['f1'],.06);add(fx,boom(34,2.8),wd('e1',6),1.3);[heart(T['e1']+.2+i*1.1,.7) for i in range(3)]
door(SE+.2,1.1);add(fx,nz(.6,2000,9000)*np.exp(-tt(.6)*6),SE,.25)
for i in range(3):add(fx,boom(75,.35),wd('e2',7)+.1+i*.4,.5)
for i in range(10):drip(T['f1']+i*(LK-T['f1'])/10)
d=FX-LK;add(fx,nz(d,900,8000)*en(d,.06,.1),LK,.4);add(fx,nz(d,150,900)*en(d,.3,.2),LK,.3);steps(LK+.3,T['f2']+.4,.17,.5)
for i in range(6):add(fx,clang(480+i*50,.2),T['f2']+.1+i*.14,.18)
add(fx,clang(160,.9),FX,.5);add(fx,boom(38,2),wd('f2',7),.9);[drip(FX+.3+r.random()*2.4) for i in range(10)]
hum(T['g1'],T['g3'],.05);crackle(wd('g1',2),T['g2']+.2,.32);crackle(T['g2']+.2,T['r1'],.1);crackle(T['r1']-.15,E['r1']+.25,.17)
for i in range(4):add(fx,boom(80,.3),T['g2']+.35+i*.42,.4);growl(T['g2']+.4+i*.45,.9,.13,.5)
t=tt(.12);[add(fx,sn(1500,t)*en(.12,.005,.02),a,.1) for a in(T['r1']-.15,E['r1']+.1)]
wind(T['g3']-.3,D,.24);add(fx,boom(30,3.4),T['g3']+.2,1.6);steps(T['g3']+.8,E['g3']+.4,.41,.4);[heart(T['g3']+.4+i*1.05,.9) for i in range(4)]
for i in range(3):add(fx,clang(82,1.1),T['z1']-.62+i*.32,.75);add(fx,boom(58,.6),T['z1']-.62+i*.32,.6)
t=tt(.3);add(fx,sn(784,t)*np.exp(-t*9),wd('z1',6),.2,-.4);add(fx,sn(392,t)*np.exp(-t*9),wd('z1',8),.24,.4)
t=tt(.9);add(fx,(sn(880,t)+.5*sn(1318,t))*np.exp(-t*6),T['z2']+.1,.2)
ir=r.normal(size=(int(1.8*SR),2))*np.exp(-tt(1.8)*3.2)[:,None];ir/=np.sqrt((ir**2).sum(0));rv=lambda x,g:g*np.stack([fftconvolve(x[:,c] if x.ndim>1 else x,ir[:,c])[:N] for c in(0,1)],1)
fx+=rv(fx,.22);e=np.sqrt(fftconvolve(vo**2,np.ones(9600)/9600,'same').clip(0));dk=1-.6*np.clip(e/.07,0,1);dk=np.convolve(dk[::480],np.ones(13)/13,'same');dk[:7]=dk[7];dk=np.interp(np.arange(N),np.arange(len(dk))*480,dk)[:,None]
def lv(x,db):return x*10**(db/20)/np.sqrt((x**2).mean())
A=lv(mus,-25)*dk;B=np.tanh(lv(fx,-23)*2.2)/2.2*(.4+.6*dk);m=A+B+vo[:,None]+rv(vo,.075);m=np.tanh(m*1.15);sf.write('mix.wav',m/np.abs(m).max()*.89,SR)
q=e>.05;db=lambda x:round(20*np.log10(np.sqrt((x[q]**2).mean())),1);print('under speech: voice',db(vo),'music',db(A),'fx',db(B))
