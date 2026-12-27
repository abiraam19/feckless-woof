"""Voice, period music (one band per era) and sound effects, all synthesised, keyed to timeline.json."""
import numpy as np,soundfile as sf,subprocess,json
from scipy.signal import butter,sosfilt,fftconvolve
J=json.load(open('timeline.json'));SR=48000;D=J['dur'];N=int(D*SR);T={x['id']:x['a'] for x in J['lines']};E={x['id']:x['b'] for x in J['lines']};W={x['id']:x['w'] for x in J['lines']};r=np.random.default_rng(7)
wd=lambda i,n:W[i][min(n,len(W[i])-1)];tt=lambda d:np.arange(int(d*SR))/SR;sn=lambda h,t:np.sin(2*np.pi*h*t);hz=lambda m:440*2**((m-69)/12);saw=lambda h,t:(t*h)%1*2-1
f=lambda x,k,b,o=2:sosfilt(butter(o,b,k,fs=SR,output='sos'),x)
nz=lambda d,lo,hi:f(f(r.normal(size=int(d*SR)),'high',lo),'low',hi)
def en(d,a,z):t=tt(d);return np.clip(np.minimum(t/a,(d-t)/z),0,1)
mus=np.zeros((N,2));fx=np.zeros((N,2));vo=np.zeros(N)
def add(b,x,at,g=1,p=0):
    i=max(0,int(at*SR));x=x[:max(0,N-i)];b[i:i+len(x),0]+=x*g*np.sqrt(1-p);b[i:i+len(x),1]+=x*g*np.sqrt(1+p)
for p in J['passages']:  # natural take: no pitch or speed changes, light polish only
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f"{J['dir']}/{p['id']}.wav",'-af','aresample=48000,highpass=f=75,equalizer=f=4200:t=q:w=1:g=1.5,acompressor=threshold=0.12:ratio=2:attack=12:release=180:makeup=1.2','-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.15;x=np.where(np.abs(x)>.6,np.sign(x)*(.6+.35*np.tanh((np.abs(x)-.6)/.35)),x);q=int(p['at']*SR);x=x[:N-q];vo[q:q+len(x)]+=x
# ---------- instruments
def pluck(m,d=.9,b=.5,dec=5):t=tt(d);h=hz(m);return sum(sn(h*k,t)*b**(k-1)*np.exp(-t*(dec+k*1.6)) for k in range(1,7))*np.clip(t/.002,0,1)
def flute(m,d,br=.12):t=tt(d);h=hz(m);v=h*t+.004*h*np.sin(2*np.pi*5.2*t)/5.2*np.clip(t*3,0,1);return (np.sin(2*np.pi*v)+.18*np.sin(4*np.pi*v)+br*nz(d,h,h*3))*en(d,.06,.1)
def brass(m,d,c=1500):t=tt(d);h=hz(m);return f(sum(saw(h*q,t) for q in(.997,1.003)),'low',c)*en(d,.03,.08)*.5
def strg(m,d,c=1300):t=tt(d);h=hz(m);return f(sum(saw(h*q*(1+.0006*np.sin(t*30+i)),t) for i,q in enumerate((.996,1,1.005))),'low',c)*en(d,.25,.35)*.33
def harps(m,d=.6):t=tt(d);h=hz(m);return f(saw(h,t)+.5*saw(h*2,t),'high',300)*np.exp(-t*7)*.45
def ep(m,d=1.4):t=tt(d);h=hz(m);return np.sin(2*np.pi*h*t+1.3*np.exp(-t*5)*np.sin(2*np.pi*h*2*t))*np.exp(-t*2.4)
def bell(m,d=1.6):t=tt(d);h=hz(m);return (sn(h,t)+.4*sn(h*2.76,t)*np.exp(-t*4)+.2*sn(h*5.4,t)*np.exp(-t*9))*np.exp(-t*3)
def mar(m,d=.5):t=tt(d);h=hz(m);return (sn(h,t)+.35*sn(h*3.9,t)*np.exp(-t*20))*np.exp(-t*8)
def drum(h=90,d=.4,k=12):t=tt(d);return np.sin(2*np.pi*(h*t+1.2*(1-np.exp(-t*35))))*np.exp(-t*k)+nz(d,200,2500)*np.exp(-t*60)*.25
def hat(d=.06,k=70):return nz(d,6000,14000)*np.exp(-tt(d)*k)
def snare(d=.22,k=20):t=tt(d);return nz(d,900,8000)*np.exp(-t*k)+sn(190,t)*np.exp(-t*30)*.6
MX=[]
def era(a,b,fn,g,bpm):
    """render one period band into its own buffer, fade the edges, level it"""
    global mus;keep=mus;mus=np.zeros((N,2));q=60/bpm;n=int((b-a)/q)+2;fn(a,q,n);t=np.arange(N)/SR;mus*=(np.clip((t-a+.12)/.12,0,1)*np.clip((b+.25-t)/.35,0,1))[:,None];i,j=int(a*SR),min(N,int(b*SR));e=np.sqrt((mus[i:j]**2).mean());mus=keep+mus*(.05*g/max(e,1e-6))
def m_hook(a,q,n):
    s=[0,4,7,12,16,19,24,19]
    for i in range(n*2):add(mus,mar(60+(i//8)*1+s[i%8]),a+i*q/2,.5,(i%3-1)*.4);i%2==0 and add(mus,drum(70+i,.25,16),a+i*q/2,.6)
def m_camp(a,q,n):
    S=[62,65,67,69,72,74];L=[2,3,1,0,2,4,3,1]
    for i in range(n):add(mus,drum(85 if i%4 in(0,3) else 130,.4,11),a+i*q,.6 if i%4 else 1);i%2==0 and add(mus,flute(S[L[i//2%8]]+12,q*1.7,.3),a+i*q,.35,.3);i%4==2 and add(mus,hat(.12,25),a+i*q+q/2,.3,-.4)
def m_brick(a,q,n):
    S=[50,51,54,55,57,58,61,62];L=[0,4,7,6,5,4,2,3,4,2,1,0,4,5,2,1]
    for i in range(n*2):add(mus,pluck(S[L[i%16]]+12,.8,.55),a+i*q/2,.5,.3);add(mus,drum(110 if i%8 in(0,3,6) else 210,.25,18),a+i*q/2,.55 if i%8 in(0,3,4,6) else .15,-.3)
    for i in range(0,n,8):add(mus,flute(74,q*6,.15),a+i*q,.12)
def m_rome(a,q,n):
    for i in range(n*2):c=[(55,59,62,67),(55,60,64,67),(57,62,66,69),(55,59,62,67)][i//8%4];add(mus,pluck(c[i%4]+12,.9,.4),a+i*q/2,.4,.35)
    for i in range(0,n,4):
        for m,o,d in((67,0,1),(67,1,.5),(71,1.5,.5),(74,2,1.6)):add(mus,brass(m,d*q,1700),a+(i+o)*q,.5,-.2)
    for i in range(n):add(mus,drum(75,.4,10),a+i*q,.7 if i%2==0 else .3)
def m_fall(a,q,n):
    add(mus,strg(38,n*q,420),a,1);add(mus,strg(45,n*q,500),a,.5);add(mus,strg(51,n*q,600),a+.6,.4);[add(mus,bell(45,3),a+i*q*2,.7) for i in range(n//2)]
def m_cast(a,q,n):
    S=[62,64,65,67,69,71,72,74];L=[4,4,3,2,3,4,0,0,2,3,4,6,5,4,4,4]
    for i in range(n):add(mus,flute(S[L[i%16]]+12,q*.92,.1),a+i*q,.42,.25);add(mus,pluck([50,57,62][i%3]+[0,-2,0,3][i//6%4],.8,.5),a+i*q,.55,-.3);add(mus,drum(95,.3,14),a+i*q,.7 if i%3==0 else .25)
def m_expl(a,q,n):
    P=[(62,66,69,74),(57,61,64,69),(59,62,66,71),(54,57,61,66),(55,59,62,67),(50,54,57,62),(55,59,62,67),(57,61,64,69)]
    for i in range(n*4):c=P[i//8%8];add(mus,harps(c[(0,1,2,3,2,1,2,3)[i%8]]+(12 if i%16>7 else 0)),a+i*q/4,.45,(i%4-1.5)/4)
    for i in range(0,n,2):c=P[i//2%8];add(mus,strg(c[0]-12,q*2.1),a+i*q,.55,-.2);add(mus,strg(c[2],q*2.1),a+i*q,.35,.3)
def m_steam(a,q,n):
    B=[43,50,43,50,48,55,43,50];ML=[67,70,72,74,72,70,67,65]
    for i in range(n):add(mus,brass(B[i%8],q*.55,650),a+i*q,.9,-.2);add(mus,brass(B[i%8]//12*0+58+(i//4%2)*2,q*.25,1200),a+i*q+q/2,.35,.2);add(mus,brass(B[i%8]*0+62,q*.25,1200),a+i*q+q/2,.35,.2);add(mus,nz(.12,2500,9000)*np.exp(-tt(.12)*28),a+i*q,.4);add(mus,nz(.08,2500,9000)*np.exp(-tt(.08)*40),a+i*q+q/2,.25);i%2==0 and add(mus,brass(ML[i//2%8],q*1.6,1500),a+i*q,.4,.35)
def m_jazz(a,q,n):
    B=[41,45,48,50,51,50,48,45,46,50,53,55,56,55,53,50]
    for i in range(n):
        add(mus,pluck(B[i%16],.5,.45,6),a+i*q,1);add(mus,hat(.12,30),a+i*q,.35,.3);i%2 and add(mus,hat(.05),a+i*q+q*.67,.3,.3)
        if i%4 in(1,2):[add(mus,ep(m,.4),a+i*q+q*(.67 if i%4==1 else 0),.22,-.3) for m in((63,65,69,72) if i%16<8 else (62,65,68,72))]
        if i%2==0:m=[72,75,77,72,70,68,65,68][i//2%8];add(mus,f(brass(m,q*.8,2600),'band',[700,2600]),a+i*q+q*.67*(i%4//2),.9,.35)
def m_neon(a,q,n):
    for i in range(n*4):c=[(45,57,60,64),(41,53,57,60),(48,55,60,64),(43,55,59,62)][i//16%4];t=tt(.2);add(mus,f(saw(hz(c[0]),t)+saw(hz(c[0])*1.006,t),'low',700)*np.exp(-t*14),a+i*q/4,.75);add(mus,f(np.sign(sn(hz(c[1+i%3]+12),t)),'low',2600)*np.exp(-t*16),a+i*q/4,.2,(i%4-1.5)/3);i%16==0 and [add(mus,strg(m,q*4,1800),a+i*q/4,.3,.2) for m in c[1:]]
    for i in range(n):add(mus,drum(52,.35,9) if i%2==0 else snare(.3,12),a+i*q,1.1 if i%2==0 else .6);add(mus,hat(),a+i*q+q/2,.4)
def m_now(a,q,n):
    for i in range(0,n,4):
        for m in[(53,60,64,67),(52,59,62,67),(50,57,60,65),(55,59,65,69)][i//4%4]:add(mus,ep(m,2.4),a+i*q,.4,(m%5-2)/5);add(mus,ep(m+12,1),a+(i+2.5)*q,.16)
    for i in range(n):add(mus,drum(50,.35,10) if i%2==0 else snare(.12,38),a+i*q+(.02 if i%2 else 0),1 if i%2==0 else .35);add(mus,hat(.04,90),a+i*q+q/2,.25,.3)
def m_fut(a,q,n):
    S=[62,69,74,76,78,81,86,81]
    for i in range(n*2):add(mus,bell(S[i%8]+(0,5,-3,2)[i//16%4],1.8),a+i*q/2,.32,(i%5-2)/2.6)
    for i in range(0,n,4):[add(mus,strg(m+(0,5,-3,2)[i//4%4],q*4.6,1500),a+i*q,.45,(m%3-1)/2) for m in(50,57,62,66)]
    for i in range(n):add(mus,drum(55,.4,8),a+i*q,.55 if i%2==0 else .2)
def m_end(a,q,n):
    C=[(50,62,66,69),(55,62,67,71),(47,59,62,66),(57,61,64,69)]
    for i in range(0,n,4):[add(mus,strg(m,q*4.5,1500),a+i*q,.6,(m%3-1)/2) for m in C[i//4%4]]
    for i in range(n):add(mus,ep(C[i//4%4][1+i%3]+12,1.4),a+i*q,.35)
def m_out(a,q,n):
    C=[(62,66,69,74),(67,71,74,79),(59,62,66,71),(57,61,64,69)]
    for i in range(n*2):add(mus,mar(C[i//8%4][(0,2,1,3,2,1,3,2)[i%8]]+12),a+i*q/2,.6,(i%3-1)*.4)
    for i in range(n):add(mus,drum(60,.3,12) if i%2==0 else hat(.1,30),a+i*q,.9 if i%2==0 else .5);i%4==0 and [add(mus,strg(m-12,q*4,1200),a+i*q,.4) for m in C[i//4%4][:3]]
G=[('h1','a1',m_hook,.9,150),('a1','b1',m_camp,1,96),('b1','c1',m_brick,1,112),('c1','d1',m_rome,1,116),('d1','e1',m_fall,1.1,60),('e1','f1',m_cast,1,132),('f1','g1',m_expl,1,92),('g1','k1',m_steam,1,138),('k1','m1',m_jazz,1.05,168),('m1','n1',m_neon,1.05,118),('n1','o1',m_now,1,84),('o1','p1',m_fut,1,104),('p1','z1',m_end,1,80),('z1',None,m_out,1,126)]
for a,b,fn,g,bpm in G:era(0 if a=='h1' else T[a]-.05,T[b]-.05 if b else D-.2,fn,g,bpm)
# ---------- effects
def boom(h=42,d=1.6):t=tt(d);return np.sin(2*np.pi*(h*t+4*(1-np.exp(-t*18))))*np.exp(-t*3.4)+nz(d,30,500)*np.exp(-t*10)*.5
def whoosh(a,d=.7,g=.5,up=1):t=tt(d);x=nz(d,250,5000);add(fx,x*np.sin(np.pi*(t/d)**(1.6 if up else .7))**2,a,g)
def pop(m,g=.3,at=0,p=0):t=tt(.13);h=hz(m);add(fx,np.sin(2*np.pi*(h*t+h*.02*(1-np.exp(-t*60))))*np.exp(-t*32),at,g,p)
def thud(at,g=.8):add(fx,drum(62,.5,9),at,g);add(fx,nz(.25,200,1800)*np.exp(-tt(.25)*22),at,g*.4)
def bleat(at,g=.8,h=330,d=.75,p=0):
    t=tt(d);h=h*(1+.05*np.sin(np.pi*t/d)-.10*(t/d));ph=np.cumsum(h*(1+.035*np.sin(2*np.pi*9*t)))/SR;s=(ph%1*2-1)+.25*r.normal(size=len(t))*.4;s=s*(.62+.38*np.sin(2*np.pi*9*t));add(fx,(f(s,'band',[650,1150])*1.3+f(s,'band',[1700,2500])*.8+f(s,'low',500)*.3)*en(d,.04,.16),at,g*1.5,p)
def bubbles(a,b,g=.2):
    for i in range(int((b-a)*16)):t=tt(.07);h=350+r.random()*700;add(fx,np.sin(2*np.pi*(h*t+h*4*t*t))*np.exp(-t*45),a+r.random()*(b-a),g*(.4+r.random()),r.random()*1.4-.7)
def amb(a,b,lo,hi,g):d=b-a;add(fx,nz(d,lo,hi)*en(d,.3,.3),a,g)
def ding(m,at,g=.3,p=0):add(fx,bell(m,1.4),at,g,p)
def horn(a,hs_,d,g=.3,p=0):t=tt(d);add(fx,f(sum(saw(h,t) for h in hs_),'low',1800)*en(d,.03,.08),a,g/len(hs_)*1.6,p)
ES=['a1','b1','c1','d1','e1','f1','g1','k1','m1','n1','o1'];NB=[16,18,14,0,17,16,17,16,17,18,16]
# fast-forward hook + rewind
d=T['h2']-.1;t=tt(d);add(fx,nz(d,300,3500)*(.3+.7*t/d)*(.6+.4*sn(9,t)),0,.22);add(fx,boom(40),0,1.1)
for i in range(30):pop(60+i,.28,.1+i*(T['h2']-.4)/30,(i%3-1)*.5)
d=1.1;t=tt(d);h=1400*(1+.5*sn(14,t))*np.linspace(1,.35,len(t));add(fx,sn(1,np.cumsum(h)/SR)*en(d,.02,.05)*(.6+.4*np.sign(sn(22,t))),T['h2'],.13);whoosh(T['h2'],1.1,.35)
for i in range(6):thud(T['h2']+.1+i*.16,.2)
bleat(T['h3']-.42,.9);bleat(E['h3']+.02,.7,360,.5,.3);ding(86,T['h3']+.02,.2)
# era turns: whoosh, chime, buildings landing in a rising scale
S=[0,2,4,7,9,12,14,16,19,21,24]
for i,e in enumerate(ES):
    whoosh(T[e]-.68,.66,.6);add(fx,boom(46,1.3),T[e]-.2,.9);n=NB[i];sp=min(4.2,(T[ES[i+1]] if i<10 else T['p1'])-T[e]-1.2)
    for j in range(n):at=T[e]+.2+j/n*sp;pop(55+S[j%11],.3,at,(j%3-1)*.6);j%3==0 and thud(at,.35)
    if e!='d1':ding(79,T[e]+.05,.13)
# 8000 BC
a,b=T['a1'],T['b1'];d=b-a;add(fx,nz(d,900,7000)*(r.random(int(d*SR))>.9985).cumsum().__mod__(2)*0+nz(d,120,700)*en(d,.3,.3)*.5,a,.3)
for i in range(60):add(fx,nz(.03,1200,8000)*np.exp(-tt(.03)*160),a+r.random()*d,.35*r.random(),r.random()-.5)
amb(a,b,2500,5200,.025);[add(fx,sn(2600+400*np.sin(tt(.16)*60),tt(.16))*en(.16,.02,.04),a+.7+i*.9,.06,.5) for i in range(int(d))]
t=tt(.45);h=np.linspace(1500,500,len(t));add(fx,np.sin(2*np.pi*np.cumsum(h)/SR)*en(.45,.02,.02),wd('a2',2),.16);add(fx,boom(38,2),wd('a2',6),1.8);[pop(62+S[i%11],.4,wd('a2',6)+.03+i*.05) for i in range(10)]
# 3000 BC
[thud(T['b1']+.5+i*.28,.35) for i in range(8)];amb(T['b1'],T['c1'],200,900,.12);horn(wd('b2',0)-.05,[150,154],.5,.35);horn(wd('b2',1)+.1,[120,123],.7,.35)
for i in range(18):t=tt(.35);h=2400+r.random()*1800;add(fx,(sn(h,t)+.6*sn(h*1.48,t))*np.exp(-t*16),wd('b2',4)-.2+i*.055,.17,r.random()-.5)
t=tt(.5);add(fx,(sn(2093,t)+sn(2637,t))*np.exp(-t*9),wd('b2',4)+.85,.3)
# Rome
for i in range(9):add(fx,nz(.09,120,1400)*np.exp(-tt(.09)*40),T['c1']+.1+i*.26,.7,(-1)**i*.3);horn(T['c1']+.02,[392,494,587],.5,.25);horn(T['c1']+.5,[523,659,784],.8,.25)
thud(wd('c2',0),1);thud(wd('c2',1),1.5);add(fx,nz(.7,500,7000)*np.exp(-tt(.7)*6),wd('c2',2)+.05,.7);bubbles(wd('c2',2)+.1,E['c2']+.4,.22);[ding(88+i*2,wd('c2',8)+.05+i*.09,.13) for i in range(5)]
# the fall
amb(T['d1'],T['e1'],900,9000,.16)
for a,g in((T['d1']+.35,1.6),(T['d1']+1.5,1.1)):add(fx,boom(31,2.4),a,g);add(fx,nz(2,60,900)*np.exp(-tt(2)*2.2),a,g*.6);add(fx,nz(.2,1500,12000)*np.exp(-tt(.2)*22),a,g*.5)
for i in range(22):add(fx,nz(.2,120,2600)*np.exp(-tt(.2)*24),T['d1']+.1+r.random()*1.5,.5,r.random()*1.4-.7)
t=tt(.9);add(fx,f(saw(1,np.cumsum(np.linspace(220,95,len(t)))/SR),'low',1100)*en(.9,.03,.2),E['d1']+.02,.35)
# castles
thud(wd('e1',4),1.6);add(fx,boom(48,1),wd('e1',4),1);[ (add(fx,bell(93+i*4,.7),wd('e1',5)+.05+i*.13,.3,(-1)**i*.4),add(fx,nz(.12,3000,12000)*np.exp(-tt(.12)*35),wd('e1',5)+.05+i*.13,.4)) for i in range(3)]
d=.95;t=tt(d);s=saw(1,np.cumsum(95+60*np.sin(np.pi*t/d)+8*sn(23,t))/SR)+r.normal(size=len(t))*.5;add(fx,(f(s,'band',[250,700])+f(s,'band',[900,1600])*.6)*np.sin(np.pi*t/d)**.6,wd('e1',6)-.12,1.3);add(fx,nz(.9,300,3000)*en(.9,.2,.4),wd('e1',6)+.05,.35)
pop(84,.7,wd('e1',7)+.12);whoosh(wd('e1',7)+.1,.35,.5,0);t=tt(.3);add(fx,sn(1,np.cumsum(np.linspace(900,300,len(t)))/SR)*np.exp(-t*9),wd('e1',7)+.13,.3)
bubbles(T['e2']-.1,wd('e2',4),.15);d=.8;t=tt(d);add(fx,f(saw(1,np.cumsum(90+50*sn(6+8*t,t)+130*t)/SR)+nz(d,200,2000),'band',[250,1100])*en(d,.05,.1),wd('e2',4)-.02,.75);pop(90,.5,wd('e2',4)+.82)
# explorers
amb(T['f1'],T['g1'],200,1300,.17);[ding(81,T['f1']+.35+i*.42,.35,.4) for i in range(2)];[add(fx,flute(98,.12,.4)*.3,T['f1']+1.4+i*.3,.35,-.5) for i in range(4)];t=tt(.9);add(fx,f(saw(62+9*sn(3,t),t),'band',[300,1200])*en(.9,.2,.3),wd('f1',3),.2);add(fx,nz(1.2,200,3500)*np.sin(np.pi*tt(1.2)/1.2)**2,wd('f1',10)-.2,.5);add(fx,boom(40,2),wd('f1',12),1)
# steam
horn(wd('g1',2)-.3,[622,740,932],.35,.35);horn(wd('g1',2)+.1,[622,740,932],.9,.35);x=wd('g1',5)-.2;i=0
while x<T['k1']-.2:add(fx,nz(.11,500,5000)*np.exp(-tt(.11)*26),x,.42*(1 if i%4==0 else .6),.5*np.sin(i/7));x+=.115;i+=1
for i in range(4):add(fx,nz(.17,400,2300)*np.sin(np.pi*tt(.17)/.17)**.6,E['g1']+.02+i*.23,.55,(-1)**i*.4)
# electric
c=wd('k1',5);amb(T['k1'],c,2500,5200,.03)
add(fx,nz(.03,1000,9000)*np.exp(-tt(.03)*200),c,2.2);add(fx,nz(.03,700,6000)*np.exp(-tt(.03)*160),c+.05,1.6);t=tt(1.4);add(fx,f(saw(120,t),'low',900)*en(1.4,.02,1),c+.1,.2);[pop(67+S[i%11],.3,c+.15+i*.08,(i%3-1)*.6) for i in range(14)];horn(T['k1']+.5,[349,440],.2,.2,.5);horn(wd('k1',8)+.4,[349,440],.16,.18,-.5);horn(wd('k1',8)+.62,[349,440],.3,.18,-.5)
# neon
t=tt(.9);add(fx,snare(.5,7),T['m1'],1);add(fx,f(saw(1,np.cumsum(np.geomspace(1800,120,len(t)))/SR),'low',3500)*en(.9,.01,.3),T['m1'],.25);[add(fx,np.sign(sn(h,tt(.07)))*.5,wd('m1',2)+i*.07,.18,(-1)**i*.5) for i,h in enumerate((523,659,784,1047,1319,1568))]
for a,h,p in((wd('m1',4),(392,494),-.5),(wd('m1',4)+.3,(440,554),.5),(wd('m1',5),(349,440),.2),(wd('m1',5)+.28,(392,494),-.3)):horn(a,h,.22,.33,p)
add(fx,nz(.9,3500,12000)*en(.9,.05,.1),wd('m1',8)-.1,.3);bleat(E['m1']-.05,.6,300,.55)
# today
[add(fx,sn(h,tt(.18))*np.exp(-tt(.18)*18),a,.22,p) for a,h,p in((T['n1']+.5,1319,-.5),(T['n1']+.62,1760,-.5),(wd('n1',5),1568,.5),(wd('n1',5)+.12,2093,.5),(wd('n1',7),1319,0),(wd('n1',7)+.1,1319,0))];[add(fx,nz(.02,2500,9000)*np.exp(-tt(.02)*250),wd('n1',4)+i*.085,.35,(i%3-1)*.5) for i in range(22)];amb(T['n1'],T['o1'],80,600,.18)
# tomorrow
[ding(74+S[i%11],wd('o1',2)+i*.09,.16,(i%3-1)*.6) for i in range(14)];amb(wd('o1',2),E['o1'],1500,6000,.05);t=tt(1.8);h=np.geomspace(90,620,len(t));add(fx,f(saw(1,np.cumsum(h)/SR)+saw(1,np.cumsum(h*1.01)/SR),'low',1800)*en(1.8,.3,.7),wd('o1',9),.22);[whoosh(wd('o1',9)+.3+i*.4,.6,.4) for i in range(4)]
# ending
amb(T['p1'],T['z1'],150,900,.17);whoosh(T['p1']-.4,.7,.4);[ding(m,T['p2']+.02+i*.1,.16) for i,m in enumerate((74,78,81,86))];bleat(E['p2']+.03,1,340,.7)
[pop(67+S[i],.45,T['z1']+.5+i*.09,(i%4-1.5)/2) for i in range(8)];whoosh(T['z1']-.35,.6,.4);[ding(81+i*5,T['z2']+.02+i*.12,.25) for i in range(2)];whoosh(D-.7,.6,.4)
# ---------- mix
ir=r.normal(size=(int(1.4*SR),2))*np.exp(-tt(1.4)*4)[:,None];ir/=np.sqrt((ir**2).sum(0));rv=lambda x,g:g*np.stack([fftconvolve(x[:,c] if x.ndim>1 else x,ir[:,c])[:N] for c in(0,1)],1)
fx+=rv(fx,.16);mus+=rv(mus,.2);e=np.sqrt(fftconvolve(vo**2,np.ones(9600)/9600,'same').clip(0));dk=1-.6*np.clip(e/.07,0,1);dk=np.convolve(dk[::480],np.ones(13)/13,'same');dk[:7]=dk[7];dk=np.interp(np.arange(N),np.arange(len(dk))*480,dk)[:,None]
lv=lambda x,db:x*10**(db/20)/np.sqrt((x**2).mean())
kd=np.ones(N)  # opening words of each era, and "so much coughing", stay clear of effects
for a,b in [(T[e]-.06,wd(e,3)) for e in ES]+[(wd('g1',5),E['g1']+.03),(wd('d1',6)-.08,E['d1'])]:kd[int(a*SR):int(b*SR)]=.22
kd=np.convolve(kd[::480],np.ones(9)/9,'same');kd[:5]=kd[5];kd[-5:]=kd[-6];kd=np.interp(np.arange(N),np.arange(len(kd))*480,kd)[:,None]
A=lv(mus,-24.5)*dk;B=np.tanh(lv(fx,-22.5)*2)/2*(.5+.5*dk)*kd;m=A+B+vo[:,None]+rv(vo,.045);m=np.tanh(m*1.15);m/=np.abs(m).max()
from scipy.signal import resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
import tempfile,os
p=tempfile.mktemp('.wav');sf.write(p,m*.8,SR);I=[l for l in subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.splitlines() if l.strip().startswith('I:')][-1];os.remove(p)
m=m*.8*10**((-14-float(I.split()[1]))/20)  # -14 LUFS, then a true-peak limiter at -3 dB
u=np.abs(resample_poly(m,4,1,axis=0)).max(1);k=u[:len(u)//4*4].reshape(-1,4).max(1);gn=np.minimum(1,10**(-3/20)/np.maximum(k,1e-9));w6=int(.006*SR);gn=uniform_filter1d(minimum_filter1d(gn,2*w6+1),w6);sf.write('final.wav',m*gn[:,None],SR,subtype='PCM_24')
q=e>.05;db=lambda x,k:round(20*np.log10(np.sqrt((x[k]**2).mean())),1);print('under speech: voice',db(vo,q),'music',db(A,q),'fx',db(B,q),'| gaps: music',db(A,~q),'fx',db(B,~q),'nan',bool(np.isnan(m).any()))
