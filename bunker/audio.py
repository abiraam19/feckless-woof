import numpy as np,soundfile as sf,subprocess,json
from scipy.signal import butter,sosfilt,fftconvolve
J=json.load(open('timeline.json'));SR=48000;D=J['dur'];N=int(D*SR);T={x['id']:x['a'] for x in J['lines']};E={x['id']:x['b'] for x in J['lines']};r=np.random.default_rng(5)
tt=lambda d:np.arange(int(d*SR))/SR
f=lambda x,k,b,o=2:sosfilt(butter(o,b,k,fs=SR,output='sos'),x)
nz=lambda d,lo,hi:f(f(r.normal(size=int(d*SR)),'high',lo),'low',hi)
def en(d,a,z):t=tt(d);return np.clip(np.minimum(t/a,(d-t)/z),0,1)
sn=lambda h,t:np.sin(2*np.pi*h*t)
mus=np.zeros((N,2));fx=np.zeros((N,2));vo=np.zeros(N)
def add(b,x,at,g=1,p=0):
    i=max(0,int(at*SR));x=x[:max(0,N-i)];b[i:i+len(x),0]+=x*g*np.sqrt(1-p);b[i:i+len(x),1]+=x*g*np.sqrt(1+p)
for L in J['lines']:
    c=['ffmpeg','-v','error','-i',f"vo/{L['id']}.wav",'-af','asetrate=21600,aresample=48000,atempo=1.1111,highpass=f=60,equalizer=f=115:t=q:w=1:g=5,equalizer=f=3000:t=q:w=1:g=3.5,acompressor=threshold=0.09:ratio=4:attack=4:release=90:makeup=2','-ac','1','-f','f32le','-']
    x=np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32);x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.16;a=int(L['a']*SR);x=x[:N-a];vo[a:a+len(x)]+=x
hz=lambda m:440*2**((m-69)/12)
def pad(m,d,c=600):
    t=tt(d);return f(sum(((t*hz(m)*(1+q))%1*2-1) for q in(-.005,0,.006)),'low',c)*en(d,1,1)*.12
def boom(h=42,d=2):t=tt(d);return (np.sin(2*np.pi*(h*t+4*(1-np.exp(-t*18))))*np.exp(-t*2.8)+nz(d,30,500)*np.exp(-t*9)*.6)
def clang(h=180,d=1.6):t=tt(d);return sum(sn(h*k,t)*np.exp(-t*(3+k)) for k in(1,1.52,2.31,3.17,4.6))*.4+nz(d,200,5000)*np.exp(-t*30)
def tick():t=tt(.05);return sn(2100,t)*np.exp(-t*110)
# score: dark D minor
bar=3.0;C=[(38,(50,53,57)),(34,(50,53,58)),(36,(48,51,55)),(33,(49,52,57))]
for b in range(int(D/bar)+1):
    t0=b*bar;bs,c=C[b%4];hot=(T['s1']<=t0+1<E['s1']) or T['x1']-1<t0<T['p1']-1;q=T['s2']-.5<t0+1.5<T['t1'] or T['p1']-1<t0+1<T['z1']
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
wind(0,T['a1'],.22);wind(T['s1']-.4,E['t1']+.2,.2);wind(T['p1'],D,.2)
for i in range(9):growl(r.random()*4,1+r.random(),.3,r.random()*1.4-.7)
add(fx,boom(36,3),.05,1.2);add(fx,boom(44),T['h2']+1.55,1);add(fx,clang(120),T['h2']+1.55,.5)
for i in range(7):add(fx,tick(),T['h2']+i*.28,.5)
for a in('i1','m1','m2','m3','m4','d1','c1','e1','a1','b1','f1','w1','s1','t1','x1','p1','z1','z2'):whoosh(T[a]-.4,.75,.4)
def stone(a,d):add(fx,nz(d,40,600)*en(d,.2,.3)*(1+.7*sn(17,tt(d))),a,.9)
stone(T['i1']+.1,1.3);stone(E['i2']-.1,.6);stone(T['d1']-.2,.9)
add(fx,boom(38),T['i2']+1.2,1)
for i in range(6):t=tt(.18);add(fx,sn(3000+300*(i%2),t)*np.sin(np.pi*t/.18)*(1+sn(40,t)),T['m3']+.2*i,.02,.5)
d=E['m4']-T['m4']+.3;add(fx,nz(d,250,2600)*en(d,.4,.3),T['m4'],.35)
d=E['d1']-T['d1']+.1;t=tt(d);add(fx,(f((t*62)%1*2-1,'low',900)*(1+.5*sn(23,t))+nz(d,500,4000)*.5)*en(d,.25,.2),T['d1']+.1,.55)
for i in range(16):t=tt(.08);add(fx,sn(700+r.random()*900,t)*np.exp(-t*50),T['d2']+.2+i*.13,.2,r.random()-.5)
for i in range(4):add(fx,boom(50-i*3,1.6),T['c1']+.1+i*.32,1.3,(-1)**i*.3)
for i in range(9):add(fx,clang(700+i*30,.25),T['c2']+i*.075,.22)
d=E['c3']-T['c3'];add(fx,nz(d,1500,9000)*en(d,.15,.25),T['c3']+.1,.28)
whoosh(T['e1']+.4,1.2,1);add(fx,boom(34,2.4),T['e1']+1.45,1.5)
def door(a,g=1):add(fx,clang(95,2),a,.9*g);add(fx,boom(48,1),a,.8*g)
door(T['e2']+.5);door(T['e2']+.95);t=tt(.6);add(fx,nz(.6,1000,8000)*np.exp(-t*5),T['e3']+.1,.4);door(E['e3']+.1,.5)
d=T['b1']-T['a1'];t=tt(d);add(fx,(nz(d,200,1400)*.7+sn(95,t)*.35+sn(190,t)*.15)*en(d,.4,.4),T['a1'],.32);add(fx,nz(1.4,2500,10000)*en(1.4,.1,.5),T['a1']+.2,.22)
d=T['f1']-T['b1'];add(fx,sum(sn(h,tt(d)) for h in(60,120))*en(d,.4,.4),T['b1'],.05)
for a,h in((T['b2'],300),(T['b4'],1000)):add(fx,clang(h,.3),a+.1,.12)
for i in range(3):add(fx,clang(900+i*170,.3),T['b3']+.1+i*.13,.13)
for i in range(22):t=tt(.07);add(fx,sn(220+i*9,t)*np.exp(-t*50),T['f2']+i*.07,.3)
d=E['f3']-T['f3'];add(fx,sum(sn(h,tt(d)) for h in(120,240,480))*en(d,.1,.3),T['f3'],.06)
d=T['s1']-T['w1']-.3;add(fx,nz(d,150,1100)*en(d,.5,.5)*(1+.5*sn(1.9,tt(d))),T['w1'],.3)
for i in range(16):t=tt(.1);add(fx,sn(280+r.random()*400,t*(1+t*4))*np.exp(-t*35),T['w2']+r.random()*2,.2)
d=E['w3']-T['w3'];t=tt(d);add(fx,(sn(60,t)+.5*sn(120,t)+.3*sn(240,t))*en(d,.6,.3),T['w3'],.18)
for i in range(16):growl(T['s1']+r.random()*2.6,.9+r.random(),.42,r.random()*1.5-.75)
for a in(1.3,1.75,2.1):add(fx,clang(80,1),T['s1']+a,.8);add(fx,boom(55,.7),T['s1']+a,.7)
t=tt(.5);add(fx,np.sin(2*np.pi*(400*t-350*t*t))*np.exp(-t*5),T['s2']+.2,.3);add(fx,clang(1500,.1),T['s2']+.22,.3)
def heart(a):
    for o,g in((0,1),(.22,.7)):t=tt(.3);add(fx,np.sin(2*np.pi*(48*t+1.5*(1-np.exp(-t*40))))*np.exp(-t*14),a+o,g*1.1)
for i in range(4):heart(T['s2']+.5+i*.95)
for i in range(6):growl(T['s3']+r.random()*2,1.2,.16,.6)
t=tt(1.6);add(fx,np.sin(2*np.pi*(180*t-50*t*t))*np.exp(-t*1.2),T['t1']+.5,.3)
for i in range(14):add(fx,nz(.05,1500,9000)*np.exp(-tt(.05)*50),T['t1']+.4+r.random()*1.5,.7,r.random()-.5)
t=tt(.7);add(fx,np.sin(2*np.pi*(120*t+320*t*t))*en(.7,.1,.3),T['t2']+.2,.25);add(fx,clang(420,.6),T['t2']+.22,.3)
d=T['x1']-T['t2']-1.1;t=tt(d);add(fx,f((t*31)%1*2-1,'low',500)*(1+.8*sn(15.5,t))*en(d,.3,.3),T['t2']+1.15,.5)
add(fx,clang(70,2.5),T['x1']+.9,1.5);add(fx,boom(34,2.5),T['x1']+.9,1.7)
d=E['x2']-T['x1']-.4;t=tt(d);add(fx,np.sign(sn(1,t*1.0))*0+f(np.sin(2*np.pi*np.cumsum(560+140*np.sign(sn(1.6,t)))/SR),'low',2000)*en(d,.05,.6),T['x1']+.7,.13)
for i in range(12):growl(T['x1']+.6+r.random()*2.2,1,.42,r.random()*1.4-.7)
door(T['x2']+.6,1.1)
for i in range(16):t=tt(.09);add(fx,nz(.09,100,900)*np.exp(-t*45),T['x2']+1+i*.14,.6,.4*(-1)**i)
heart(T['p1']+.3);heart(T['p1']+1.25);add(fx,boom(32,3),T['p2']+.65,1.4)
for i in range(3):t=tt(.35);add(fx,(sn(1245,t)+sn(1661,t))*np.exp(-t*10),T['p2']+.65+i*.18,.14)
for i in range(18):add(fx,clang(2600+r.random()*500,.03),T['z1']+.75+i*.095,.07)
t=tt(.9);add(fx,(sn(880,t)+.5*sn(1318,t))*np.exp(-t*6),T['z2']+.1,.22)
for i in range(5):growl(D-1.6+r.random()*.7,1,.35,r.random()-.5)
ir=r.normal(size=(int(1.8*SR),2))*np.exp(-tt(1.8)*3.2)[:,None];ir/=np.sqrt((ir**2).sum(0));rv=lambda x,g:g*np.stack([fftconvolve(x[:,c] if x.ndim>1 else x,ir[:,c])[:N] for c in(0,1)],1)
fx+=rv(fx,.22);e=np.sqrt(fftconvolve(vo**2,np.ones(9600)/9600,'same').clip(0));dk=1-.6*np.clip(e/.07,0,1);dk=np.convolve(dk[::480],np.ones(13)/13,'same');dk[:7]=dk[7];dk=np.interp(np.arange(N),np.arange(len(dk))*480,dk)[:,None]
def lv(x,db):return x*10**(db/20)/np.sqrt((x**2).mean())
A=lv(mus,-25)*dk;B=np.tanh(lv(fx,-23)*2.2)/2.2*(.4+.6*dk);m=A+B+vo[:,None]+rv(vo,.075);m=np.tanh(m*1.15);sf.write('mix.wav',m/np.abs(m).max()*.89,SR)
q=e>.05;db=lambda x:round(20*np.log10(np.sqrt((x[q]**2).mean())),1);print('under speech: voice',db(vo),'music',db(A),'fx',db(B))
