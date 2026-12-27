"""THE FIRST 72, episode 1 sound: score, effects and voice, all synthesised and placed by word times. Instruments: tilt-shift/thriller.py, last-train/sound.py."""
import sys,os,json,subprocess,re,time
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
t00=time.time();H=os.path.dirname(os.path.abspath(__file__));J=json.load(open(H+'/timeline.json'));SR=48000;D=J['dur'];N=int(D*SR);PAD=SR*8
LN={l['id']:l for l in J['lines']};T=lambda k:LN[k]['a'];E=lambda k:LN[k]['b']
def W(k,s,n=0):
    l=LN[k]
    for q in s.split('|'):
        for i,w in enumerate(l['t']):
            if i>=n and re.sub('[^a-z0-9]','',w.lower()).startswith(q):return l['w'][i]
    print('no word',k,s);return (l['a']+l['b'])/2
src=open(H+'/../../tilt-shift/thriller.py').read();exec(src[src.index('rg=np.random'):src.index('# ---------------- voice')])
LT=open(H+'/../../last-train/sound.py').read();exec(LT[LT.index('HIT=[]'):LT.index('# ================= the film')])
Z=json.load(open(H+'/out/shots.json'));C=Z['CUE'];KN=Z['KN'];SH={n:(a,z) for n,a,z in Z['SH']};ST=[s[1] for s in Z['SH']]
# ================= score: A minor, a clock that never stops
END=D-.35
dread(0,END,-20,41.2,.4,.35);air(0,END,-28,60,420,.4,.4)
CH=[(45,52,57,60),(41,48,53,57),(38,50,53,57),(40,47,52,56)]      # Am F Dm E
x=0;n=0
while x<END-.5:
    z=min(END,x+4.3);g=min(1,x/D*1.2);c=CH[n%4];pad(x,z,-21.5+3*g,c,700+900*g,.9,.9)
    if n%2==1 or x>T('e'):strings(x,z,-25+4*g,tuple(m+12 for m in c[1:]),1.2,.9,1500)
    x+=4;n+=1
quiet=[(C['nn']-.1,T('i')+.6)]
calm=lambda x:any(a<=x<z for a,z in quiet)
x=.3;i=0
while x<END:
    if not calm(x):tick(x,-21+2*(i%2),(1700,1350)[i%2],.35*(-1)**i)
    x+=.5;i+=1
MO=(76,72,71,69,72,69,68,64);k=0;x=T('b')
while x<END-1:
    if not calm(x) and not(T('e')-.2<x<T('g')):piano(MO[k%8],x,-21,.25*(-1)**k)
    k+=1;x+=1.5
x=T('d')
while x<END-.5:
    if not calm(x):heart(x,-15+3*x/D)
    x+=.62 if T('f')-.2<x<C['be'] else (.7 if x>T('j') else 1.3)
x=T('f')-.1;i=0      # the chase: low strings and drums until the water
while x<C['be']:bass((33,33,36,33,38,33,36,40)[i%8],x,-17,.2);(i%4==0) and drum(x,-15);(i%2==1) and put(hat(),x,-24,'mus',.2);x+=.25;i+=1
swarm(C['pu'],C['mv'],-24,(64,65,66,71),.6,1.4,.05);choir(T('h'),T('i')+.4,-22,(45,52,57,60),1,1.2);swarm(T('k')-.4,C['END']-.1,-22,(64,65,71,72,78),1.2,1.,.1)
# ================= the film, sound by sound
def tone(a,d,f,db):t=tt(d);put(np.sin(pi2*f*t)*env(d,.004,.02),a,db,'room')
def cough(x,db,p=0):
    for d,g in((0,0),(.3,-1),(.55,-3)):t=tt(.24);n=nz(.24,250,2600)+.8*nz(.24,500,1100)+.5*np.sin(ph(170-240*t));put(np.tanh(2*n)*np.exp(-t*17)*(1-np.exp(-t*300)),x+d,db+g,'room',p)
def static(a,z,db):d=z-a;t=tt(d);put(nz(d,700,5200)*(.35+.65*wob(d,0,1,14))*env(d,.03,.06),a,db,'room')
def run_(a,z,db,f=1.):d=max(.15,z-a);t=tt(d);put(st(lambda:(nz(d,500*f,6000)+.8*nz(d,150,700)*wob(d,.4,1,18))*env(d,.03,.08)),a,db,'room')
def siren(a,z,db,p=0,k=0):d=z-a;t=tt(d);f=700+260*np.sin(pi2*(.55+.13*k)*t+k*1.7);put((np.sin(ph(f))+.35*np.sin(2*ph(f)))*env(d,.25,.06),a,db,'hall',p)
thud(.02,-7,1.8);braam(.02,-11,28,2.4);[tone(.3+i*.5,.07,1250,-19) for i in range(int((C['li']-.4)/.5))];swell(.3,C['li']-.12,-16)
a=ST[1];static(a-.1,a+.55,-13);clack(a,-13,900);static(a+.5,ST[2],-29)
a=ST[2];air(a,ST[3],-17,60,260,.1,.1);[cough(C['co']+.15+i*.9,-10+i,.15) for i in range(2) if C['co']+.15+i*.9<ST[3]-.3];tine(84,a+.2,-22)
a=ST[3];[cough(a+.1+i*.42,-15-(i%3)*2,(-1)**i*.6) for i in range(max(3,int((ST[4]-a)/.42)-1))];tone(a+.3,.35,880,-24);tone(a+.68,.45,700,-24)
a=ST[4];[step(a+.1+i*.42,-17,0,False) for i in range(int((ST[5]-a)/.42))];buzz(a,ST[5],-33,120)
a=ST[5];[tick(a+i/13,-14,1200+i*70,-.5+i*.1) for i in range(11)];thud(a+.85,-10)
a=ST[6];swell(a,ST[7],-15);tone(a+.55,.12,1900,-17);tone(a+.72,.12,1900,-17);thud(a,-12,.7)
a=ST[7];suck(a+.2,.4,-15);metal(a+.2,1.3,-17,622);thud(a+.18,-9,1.6)
a=ST[8];s_=W('d','stopped');[tone(a+.15+i*.62,.1,980,-15) for i in range(int((s_-.45-a)/.62)+1)];tone(s_-.25,ST[9]-s_+.3,980,-20)
a=ST[9];[put(nz(.12,2500,8000)*env(.12,.02,.05),a+.18+i*.17,-17,'room',.2) for i in range(6)]
a=ST[10];whoosh(a+.05,1.1,-14,900,7000);breath(a+1.2,.8,-21)
a=ST[11];buzz(a,ST[12],-29,120,.05,.05);heart(a+.7,-10);m_=C['mv'];suck(m_-.05,.6,-9);scare(m_-.05,-6,2.4);whoosh(m_-.05,.5,-10,900,7000);moan(m_+.2,1.2,-13,80);creak(m_-.1,.8,-12,20,80)
a=ST[12];bang(a,-7);[step(a+.05+i*.2,-10,(-1)**i*.3,False) for i in range(max(2,int((ST[13]-a)/.2)))];horde(a,ST[13]+.1,-18);[breath(a+.1+i*.4,.36,-18,bool(i%2)) for i in range(3)]
a=ST[13];growl(a+.1,1.3,-15);[tick(C['fi']+i*.23,-14,2600,(-1)**i*.5) for i in range(4)];[tine(88+i%3*2,C['fi']+.3+i*.16,-22,0,(-1)**i*.5) for i in range(5)]
a=ST[14];bang(a+.02,-5);[(clack(a+.42+i*.28,-9,800-i*90,.2),thud(a+.44+i*.28,-14,.3,150,60)) for i in range(3)];[breath(a+.5+i*.55,.45,-19,bool(i%2)) for i in range(3)];[thud(a+1+i*.4,-14,.5) for i in range(2)]
for i in (15,16,17,18):squeal(ST[i]-.05,.22,-22);run_(ST[i],ST[i+1],-15,(1,.7,1.1,1.4)[i-15]);whoosh(ST[i]-.12,.25,-15)
a=ST[19];g_=C['go'];run_(a,g_-.7,-17);run_(g_-.65,g_-.35,-20,1.4);creak(g_-.8,.7,-13,30,12);[(tine(90,g_+.05+i*1.11,-15),tick(g_+.05+i*1.11,-17,1100)) for i in range(2) if g_+.05+i*1.11<ST[20]+.1]
a=ST[20];siren(a,C['nn'],-19);[siren(C['te']+i*.09,C['nn']-.02*i,-24,(-1)**i*.7,i+1) for i in range(5)];wind(C['nn'],ST[21],-24);thud(C['nn']-.08,-8,2.6,70,28);[clack(C['nn']+.05+i*.16,-24,300,(-1)**i*.5,'hall') for i in range(8)]
a=ST[21];creak(a+.05,1.2,-14,14,50);c_=C['cl'];clack(c_,-7,1100);static(c_+.03,ST[22],-17);t=tt(.7);put(np.sin(ph(500+1700*t/.7))*env(.7,.05,.2)*wob(.7,.2,1,20),c_+.15,-23,'room')
a=ST[22];metal(a+.1,2,-19,349);suck(C['ip']+.9,.5,-15);thud(C['ip']+.9,-10,1.8);static(a,ST[23],-25)
a=ST[23];static(a,T('j'),-22);[breath(a+.3,.7,-20,False)]
a=T('j');static(a-.15,a+.05,-14);static(a,T('k')-.1,-29);tine(64,C['gd']+.35,-17);braam(C['gd']+.2,-16,28,1.8)
a=T('k');static(a-.15,a+.05,-14);static(a,C['END'],-28);growl(C['wn']-.1,1.4,-13,.4);horde(C['wn'],C['ma'],-16);swell(a,C['ma']-.12,-13)
a=C['ma'];suck(a+.56,.5,-10);bang(a+.6,-8,.2);scare(a+.61,-7,2.2);put(nz(.7,2500,12000)*np.exp(-tt(.7)*7)*wob(.7,.2,1,60),a+.61,-16,'room',.3);braam(a+.62,-12,25,2.4)
a=C['END']+.35;static(a-.05,a+.35,-12);thud(a,-8);static(a,END,-27);tick(a+.45,-11,900);thud(a+.95,-9)
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/f1-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".8*duck(M,.20,.55)"),("TGT=6.5","TGT=8.2"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.36,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.4,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
