"""SIX OF US sound: horror score, effects and voice, all synthesised and placed by word times. Instruments: tilt-shift/thriller.py, last-train/sound.py."""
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
src=open(H+'/../tilt-shift/thriller.py').read();exec(src[src.index('rg=np.random'):src.index('# ---------------- voice')])
LT=open(H+'/../last-train/sound.py').read();exec(LT[LT.index('HIT=[]'):LT.index('# ================= the film')])
Z=json.load(open(H+'/out/shots.json'));C=Z['CUE'];KN=Z['KN'];SH={n:(a,z) for n,a,z in Z['SH']};ST=[s[1] for s in Z['SH']]
# ================= score: D minor, one unbroken bed that tightens all night
END=D-.35
dread(0,END,-19,36.7,.6,.35);air(0,END,-27,60,420,.4,.4)
CH=[(50,53,57),(46,50,53),(43,50,58),(45,49,52)]      # Dm Bb Gm A
x=0;n=0
while x<END-.5:
    z=min(END,x+4.3);g=min(1,x/D*1.25);c=CH[n%4];pad(x,z,-21+3*g,c,650+900*g,.9,.9)
    if n%2==1:strings(x,z,-24+4*g,tuple(m+12 for m in c),1.2,.9,1500)
    x+=4;n+=1
MO=(74,69,77,76,74,73,69,65);k=0;x=T('b')
while x<END-1.2:
    if not(C['hu']-1.4<x<T('k')) and not(C['pu']-.3<x<C['pu']+2.2):piano(MO[k%8]-(12 if (k//8)%2 else 0),x,-20.5,.25*(-1)**k)
    k+=1;x+=1.5
# the pulse: a heart that speeds up
x=C['bit']
while x<END-.5:
    calm=C['st']-.2<x<T('i') or T('k')-.1<x<T('l');g=x/D
    if not calm:heart(x,-15+3*g)
    x+=1.55-.75*min(1,g*1.25) if x<T('j') else (.52 if x<T('k') else 1.3)
choir(T('g')+.2,C['pu']+1.7,-23,(50,57,62,65),1,.3);choir(T('h'),T('i'),-21,(50,53,57,62),1.2,1.2);strings(T('h'),T('i')+.2,-20,(62,65,69),1.2,1.,1700)
swarm(T('f'),C['tm']+2.5,-26,(61,62,63),0,1,.8);swarm(T('i'),C['ta']+.6,-24,(68,69,70,75),.5,1.5,.3);swarm(C['bu'],C['hu']+.2,-20,(61,62,68,69,75),1.5,.6,.1)
# ================= the film, sound by sound
thud(.02,-8,1.8);braam(.02,-13,26,2.4);horde(0,C['bit'],-17);fire(0,C['bit'],-20);[step(.12+i*.17,-15,(-1)**i*.3,False) for i in range(int((C['bit']-.2)/.17))];moan(.5,1.4,-15,88,-.4);swell(.4,C['bit']-.12,-15)
b=C['bit'];bang(b-.13,-8);braam(b-.1,-11,26,2.6);tick(b+1.1,-13,900);[tick(b+.1+i*.28,-20,2400,-.6+i*.2) for i in range(6)];metal(b+.9,1.6,-22)
a=ST[2];whoosh(a-.15,.4,-16);[tick(a+.35+i*.62,-14,620,.2) for i in range(4)];creak(a+.1,1.2,-20)
a=ST[3];suck(a,.4,-15);[tick(a+.02+i*.1,-15,1500+i*130,-.5+i*.2) for i in range(6)];tine(73,a+.5,-17);tine(74,a+.55,-19)
a=ST[4];[clack(a+.1+i*.17,-16+i,420+i*20,.2) for i in range(5)];creak(a,.9,-15);bang(a+.95,-6);clack(a+1.05,-9,260);thud(a+.95,-9,1.4)
a=ST[5];clack(a+.1,-18,900);wind(a,ST[8],-29)
a=ST[6];clack(a+.95,-15,1150,-.3);[clack(a+1.5+i*.45,-22,1500+i*150,.3*(-1)**i) for i in range(3)]
a=C['al'];suck(a,.7,-13);thud(a,-10,1.6,80,30);metal(a+.05,1.4,-19,466)
a=ST[8];z=ST[9];whoosh(a-.2,.6,-13,400,5000);wind(a,z,-17);[breath(a+.45+i*.8,.7,-20,True,(-1)**i*.4) for i in range(int((z-a-.6)/.8))]
a=ST[9];bang(a,-12);growl(a+.35,1.6,-13);growl(C['tm']-.6,1.2,-13,-.3);bark(a+1.55,-11);bark(a+1.85,-10)
a=C['tm'];thud(a-.05,-11);whine(C['tr']+.9,.7,-22);metal(C['tr']-.1,2,-21,311)
a=ST[11];[clack(a+.15+i*.4,-17,500+i*90) for i in range(3)];[breath(a+.5+i*.5,.42,-22,bool(i%2),0,1.2) for i in range(3)];thud(C['no'],-9,1.5)
a=ST[12];creak(a-.05,.7,-10,20,90);horde(a+.05,a+2.05,-14);wind(a,a+2,-20);growl(a+.5,1.2,-17,.3);braam(a,-16,25,2);swell(a+.6,a+1.95,-14);bang(a+1.95,-4);clack(a+2.03,-7,240);thud(a+1.95,-6,2.2)
for i,q in enumerate(KN):
    if T('h')-.22+q<C['st']-.3:x=T('h')-.22+q;[bang(x+d,-11-i*.8,0,'hall',.7) for d in(0,.17)];clack(x,-14,230)
moan(T('h')+1.1,1.1,-22,150)
a=C['st'];suck(a-.2,.5,-19)
a=ST[14];bang(a,-13);[tick(x,-19,2100+300*(i%2),.4) for i,x in enumerate(np.arange(a+.1,ST[15],.5))]
for i,q in enumerate(('ar','ne','an')):clack(C[q]-.12,-9,900);thud(C[q]-.1,-10,.8);whoosh(C[q]-.25,.25,-17)
a=C['nb'];suck(a,.4,-15);metal(a+.6,2.4,-19,277);swell(a,C['ta']+.8,-15);thud(C['ta']+.85,-9,1.8);[tick(C['ta']+.9+i*.3,-14,560) for i in range(4)]
a=T('j');[breath(a+.2+i*.62,.5,-19,bool(i%2),0,.9) for i in range(int((C['bu']-a)/.62))]
a=C['hu'];growl(a-.6,1.5,-12);[heart(a-.7+i*.36,-9) for i in range(6)];w=T('k')-.22-.3;suck(w,.6,-10);scare(w,-5,2.4);braam(w,-9,24,2);growl(w,.5,-8)
a=T('k');[thud(a-.22+.75+i*.17,-9+i*.3,.6,120,45) for i in range(5)];[tick(a-.22+.75+i*.17,-13,500) for i in range(5)]
a=C['on'];creak(a-.4,1,-15,12,50);swell(a-.7,a,-15);wind(a,END,-20);[step(a+.35+i*.63,-13,0,False) for i in range(4)]
a=T('l');[step(a+i*.71,-15,-.2,False) for i in range(int((C['th']-a)/.71))]
[bang(C['th']+.05+i*.22,-10,0,'room',.6) for i in range(3)];creak(C['ro']-.25,.9,-10,18,80);tine(74,C['ro']+.4,-17);metal(C['ro']+.3,1.4,-20,370)
a=C['END'];scare(a,-9,2.2);braam(a,-7,26,2.6);thud(a+.45,-9);tick(a+1,-12,900);[heart(a+.6+i*.62,-10) for i in range(3)]
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/so-")
for o_,n_ in(("/dub/","/dub2/"),("duck(M,.20,.60)",".8*duck(M,.20,.55)"),("TGT=6.5","TGT=8.2"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.36,1.1)")):assert o_ in B_,o_;B_=B_.replace(o_,n_)
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.4,.05)]);print('bed min',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1))
