"""Lake Mead reel sound: everything placed by word times. Instruments: tilt-shift/thriller.py and last-train/sound.py."""
import sys,os,json,subprocess,re,time
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
t00=time.time();H=os.path.dirname(os.path.abspath(__file__));J=json.load(open(H+'/timeline.json'));SR=48000;D=J['dur'];N=int(D*SR);PAD=SR*8
LN={l['id']:l for l in J['lines']};T=lambda k:LN[k]['a'];E=lambda k:LN[k]['b']
def W(k,s,n=0):
    l=LN[k]
    for i,w in enumerate(l['t']):
        if i>=n and re.sub('[^a-z0-9,]','',w.lower()).startswith(s):return l['w'][i]
    print('no word',k,s);return (l['a']+l['b'])/2
first=lambda k,*o:next((W(k,s) for s in o if any(re.sub('[^a-z0-9,]','',w.lower()).startswith(s) for w in LN[k]['t'])),W(k,o[-1]))
src=open(H+'/../tilt-shift/thriller.py').read();exec(src[src.index('rg=np.random'):src.index('# ---------------- voice')])
LT=open(H+'/../last-train/sound.py').read();exec(LT[LT.index('HIT=[]'):LT.index('# ================= the film')])
PHO=W('c','you')-.15
s_=[('hook',0),('map',T('b')-.3),('photo',T('c')-.2),('dam',PHO),('chart',T('d')-.2),('west',T('e')-.2),('turb',T('f')-.2),('two',E('f')+.45),('shower',T('h')-.25),('blocks',W('h','one')-.12),('states',T('i')-.2),('rise',T('j')-.2),('new',W('j','new',3)-.3),('cross',T('k')-.25),('snow',T('l')-.3)]
SH={n:(a,(s_+[('',D)])[i+1][1]) for i,(n,a) in enumerate(s_)};S=lambda n:SH[n]
def clap(at,db,p=0):t=tt(.25);e=sum(np.where(t>=d,np.exp(-(t-d)*k),0) for d,k in((0,160),(.011,160),(.023,26)));put(nz(.25,900,6500)*e,at,db,'room',p)
def slide(at,ms,d,db,p=.15):       # slide guitar: a plucked string that glides between notes
    t=tt(d);k=np.linspace(0,d,len(ms)*2);f=mh(np.interp(t,k,np.repeat(ms,2)))*(1+.007*np.sin(pi2*5.4*t)*np.clip(t*1.5-.3,0,1));q=ph(f);y=sum(np.sin(q*n)/n**1.15*np.exp(-t*(.7+.33*n)) for n in range(1,11));put(np.tanh(2.6*flt(y,'band',[140,3800]))*env(d,.004,.18),at,db,'hall',p)
BT=.5
def groove(a,z,db,roots=(33,33,36,31),full=1,cl=1,bs=1):
    n=0;x=a
    while x<z-.06:
        b=n%8;R=roots[(n//16)%len(roots)]
        if b in(0,3,6) if full else b==0:put(kick(),x,db+1,'mus')
        if cl and b in(2,6):clap(x,db-3,.1)
        if full:put(hat(),x,db-13-(b%2)*3,'mus',.3)
        if bs and b in(0,3,5,6):bass(R+(12 if b==5 else 0),x,db-1,.28)
        x+=BT/2;n+=1
def imp(at,db=-9,k=.8):thud(at,db,1.6,120,34);clack(at,db-5,420);hit(at,k)
def bed(a,z,db,r=(33,40,45,48)):pad(a,z,db,r,900,.4,.4)
# one unbroken music track under the whole film; scenes only change its level, slowly
_groove=groove;_pad=pad
def groove(*a,**k):pass
def bed(*a,**k):pass
def cut(*a,**k):pass
_air,_dread,_strings,_buzz=air,dread,strings,buzz
def air(a,z,db,lo=45,hi=420,fi=.3,fo=.04,*r):_air(a,min(D,z+.35),db,lo,hi,fi,max(fo,.5),*r)
def dread(a,z,db,h=46,fi=1.5,fo=.05):_dread(a,min(D,z+.4),db,h,fi,.7)
def strings(a,z,db,ms,fi=.5,fo=.35,*r):_strings(a,min(D,z+.4),db,ms,fi,.7,*r)
def buzz(a,z,db,h=120,fi=.1,fo=.02):_buzz(a,z+.3,db,h,fi,.5)
_groove(0,D-1.3,-14,(33,33,36,31))
for i in range(int(D/4)+1):
    r={33:(33,45,52,57,60),36:(36,43,52,55,60),31:(31,43,50,55,59)}[(33,33,36,31)[i%4]];_pad(max(0,i*4-.5),min(D,i*4+4.5),-19.5,r,950,.9,.9)
thud(D-1.25,-13,1.2,90,33);tine(69,D-1.25,-17);tine(76,D-1.2,-20)
LV=dict(hook=.85,west=.85,turb=1.,two=.6,rise=.95,cross=.9,snow=.75)
# hook
g=W('a','gone');thud(.02,-7,2.2);braam(.03,-10,24,2.6);hit(.03,.7);swell(.3,g-.03,-13,36);wind(0,g,-24);[heart(x,-15) for x in np.arange(.5,g-.4,.8)];suck(g,.6,-12);scare(g,-12,1.2);imp(g+.02,-5,1.);braam(g,-8,21,2.);cut(E('a')+.12,S('map')[0]-.02)
# map
a,z=S('map');d=W('b','october');v=W('b','five');whoosh(a-.15,.7,-11);bed(a,z,-24);slide(a+.2,(57,57,60,57),2.4,-15);wind(a,z,-25);groove(a+.1,d-.2,-15,full=0,cl=0);air(d-.2,v,-15,300,2600,.2,.4,3,.3);suck(d,.5,-15);imp(d,-10,.5);groove(d,z,-13)
[imp(v-.1+i*.17+.25,-9+i*.5,.45) for i in range(5)];x=W('b','vanished');suck(x,.35,-13);imp(x,-8,.5)
# photo, dam
a,z=S('photo');clack(a,-9,1500);clack(a+.07,-11,900);whoosh(a-.1,.4,-14);bed(a,z,-24);groove(a,z,-14);slide(a+.3,(64,62,60),2.,-16);thud(W('c','ring'),-12)
a,z=S('dam');q=W('c','statue');whoosh(a-.2,.5,-11);thud(a,-9);creak(a+.2,max(.5,q-a-.4),-13,18,50,.2);air(a,q,-17,90,900,.2,.1,4,.4);groove(a,z,-13,(33,31));bed(a,z,-24);suck(q+.27,.3,-13);imp(q+.27,-5,.9);metal(q+.28,1.4,-18,340);tick(q+.75,-14);whoosh(q+.75,.45,-16);clack(q+1.2,-13,900);slide(q+.6,(57,60,64),1.8,-16)
# chart
a,z=S('chart');h=first('d','1,037','one');n=first('d','1937','nineteen');whoosh(a-.15,.4,-14);k=0;x=a
while x<h:tick(x,-17+5*(x-a)/max(.1,h-a),1500+900*(x-a)/max(.1,h-a),.2*(-1)**k);k+=1;x+=.17-.12*(x-a)/max(.1,h-a)
bass(33,a,-13,1.);dread(a,h,-19,40,.5);swell(a+.4,h,-16);imp(h,-5,.9);braam(h,-10,21,2.4);bed(h,z,-23,(33,40,45,47));heart(h+.8,-14);[clack(n+i*.09,-13,1100) for i in range(4)];imp(n+.36,-10,.4);groove(W('d','lowest'),z,-15,cl=0)
# west
a,z=S('west');y=W('e','year');whoosh(a-.2,.7,-12);wind(a,z,-17);bed(a,y,-23,(33,40,48,52));slide(a+.2,(69,67,64,60),3.,-15);tine(81,T('e'),-17);groove(a,y,-15,full=0);[tine(m,W('e','snow')+i*.14,-20,p=.4) for i,m in enumerate((84,81,76,72,69))];air(a,y,-19,500,3500,.4,.4,6,.2);[tick(x,-20,2600,.4) for x in np.arange(y+.3,z,.37)];suck(y,.4,-15);imp(y,-9,.5);dread(y,z,-18,40,.5)
# turbines: hum of seventeen, dying one by one
a,z=S('turb');t12=first('f','12','twelve');whoosh(a-.2,.5,-12);buzz(a,t12,-18,120,.4,.1);air(a,t12,-15,60,420,.4,.1,8,.7);dread(a,z,-16,34,.6);strings(a,z,-20,(45,52,57,58),1.2,.1,2000,.5,2.);groove(a+.2,W('f','below')-.1,-13,(28,28));x=first('f','17','seventeen');imp(x,-9,.5);imp(W('f','below'),-7,.7);braam(W('f','below'),-12,22,2.)
[heart(x,-12) for x in np.arange(W('f','below')+.6,z,.7)]
for i in range(12):
    x=t12+.05+i*.13;clack(x,-9,520-i*18,.5*(-1)**i);thud(x,-13,.6,140-i*5,45);t=tt(.9);put(flt(saw(300*np.exp(-t*2.6)+30)*env(.9,.01,.3),'low',1500),x,-19,'room',.4*(-1)**i)
metal(t12+.2,2.,-15,260,-.2);creak(t12+.3,1.8,-13,20,70);x=W('f','tear');squeal(x,1.,-15);imp(x+.1,-7,.8);swell(t12,E('f')+.2,-13,38)
# the silence, one drop, two feet
a,z=S('two');cut(E('f')+.25,a+.02);t=tt(.5);drop=lambda at,db:put(np.sin(ph(900+900*(1-np.exp(-tt(.4)*18))))*np.exp(-tt(.4)*14),at,db,'hall',.1);drop(a+.35,-12);k=W('g','two');dread(T('g'),k,-21,31,.8);heart(T('g')+.3,-13);suck(k,.4,-14);imp(k,-5,1.);braam(k,-9,20,2.6);swarm(k,z-.05,-22,(57,58,64),1,.2,.4);drop(k+1.3,-15)
# shower, blocks
a,z=S('shower');whoosh(a-.1,.4,-13);nsh=W('h','not');groove(a,nsh-.1,-13,(33,33));put(nz(max(.3,W('h','shower')-a),1500,9000)*.8,a,-24,'room');suck(nsh,.25,-15);clack(nsh,-10);x=W('h','shower');squeal(x+.05,.25,-18);imp(x+.1,-9,.5)
a,z=S('blocks');al=W('h','alfalfa');ev=W('h','every');cw=W('h','cow');groove(a,z,-13,(33,36,38,31));slide(a+.3,(57,60,62,64),2.2,-15)
[(clack(al-.35+l*.07+.28,-11,380+l*30,-.4),thud(al-.35+l*.07+.28,-15,.3,150,70)) for l in range(13)];[(clack(ev-.2+l*.09+.28,-11,520+l*34,.4),thud(ev-.2+l*.09+.28,-15,.3,170,80)) for l in range(9)]
[step(x,-17,-.3,False) for x in np.arange(cw-.4,cw+1.1,.2)];mt=cw+1.55;t=tt(1.15);u=t/1.15;f=150+45*np.sin(np.pi*u**.7)-25*u;y=saw(f)+.4*saw(f*1.01,.3);put(np.tanh(2*(flt(y,'band',[220,620])+.6*flt(y,'band',[800,1300])*np.sin(np.pi*u)))*env(1.15,.12,.35),mt,-12,'room',-.1)
# states
a,z=S('states');whoosh(a-.2,.5,-12);bed(a,z,-23,(31,38,46,50));groove(a,z,-13,(31,31,33,33));imp(W('i','january'),-10,.4)
for s in('arizona','california','nevada'):x=W('i',s);creak(x-.1,.45,-15,30,80);imp(x+.1,-8,.5);metal(x+.1,.9,-18,300)
x=first('i','400','four');swell(x-.8,x,-16);imp(x,-6,.8);braam(x,-12,23,2.)
# hope
a,z=S('rise');whoosh(a-.2,.6,-13);put(nz(max(.4,z-a),900,8000)*env(max(.4,z-a),.4,.3),a,-25,'hall');pad(a,S('new')[1],-20,(36,43,52,55,60),1500,.4,.5);slide(a+.2,(60,64,67,72),2.4,-14);[tine(m,W('j','five')-.1+i*.11,-15) for i,m in enumerate((72,76,79,84,88))];thud(W('j','five'),-11);groove(a,z,-14,(36,36,41,43))
a,z=S('new');whoosh(a,.4,-13);groove(a,z,-13,(36,41,43,36));nw=W('j','new',3)
for i in range(3):x=nw-.1+i*.35+.36;imp(x,-8,.5);d=1.2;t=tt(d);put(flt(saw(40+260*(1-np.exp(-t*2.2))),'low',1400)*env(d,.1,.4),x,-20,'room',-.4+.4*i)
slide(nw+.6,(64,67,69,72),2.,-16)
# back over the line
a,z=S('cross');c=W('k','crosses');p=W('k','april');whoosh(a-.2,.5,-13);dread(a,z,-17,33,.6);strings(a,z,-20,(45,52,53,57),.8,.1,2000,.5,2.);[tick(x,-17,1700) for x in np.arange(a,p,.25)];[heart(x,-13) for x in np.arange(a+.2,p-.2,.7)];swell(c-.6,p,-14,38);imp(c,-9,.5);imp(p,-5,1.);braam(p,-9,20,2.);cut(E('k')+.3,S('snow')[0]+.05)
a,z=S('snow');b=W('l','bet');wind(a+.05,z,-21);heart(a+.3,-13);heart(a+1.1,-13);[tine(m,b+i*.16,-14,p=.3) for i,m in enumerate((88,84,81))];tine(93,first('l','snow'),-12);thud(first('l','snow'),-10);slide(E('l')-.1,(57,56,52),1.2,-17);swell(z-.9,z,-13,38)
print('placed',round(time.time()-t00),'s')
tl=np.arange(len(B['mus']))/SR;lvl=np.interp(tl,[v for n,(a,b) in SH.items() for v in(a+.01,b-.01)],[LV.get(n,1.) for n in SH for _ in(0,1)]);B['mus']*=(uniform_filter1d(lvl,int(.9*SR))*np.interp(tl,[0,.05,D-1.1,D-.05],[0,1,1,0]))[:,None]
B_=LT[LT.index('# ================= voices'):].replace("/tmp/lt-","/tmp/lm-");
for o,n in(("/dub/","/dub2/"),("duck(M,.20,.60)",".8*duck(M,.20,.55)"),("TGT=6.5","TGT=8.2"),("np.clip(sp,0,1),6000","np.clip(sp,0,1),24000"),("G,int(.12*SR)","G,int(.7*SR)"),(",.12,1.8)",",.36,1.1)")):assert o in B_,o;B_=B_.replace(o,n)
exec(B_)
w=np.array([20*np.log10(np.sqrt((X[int(a*SR):int((a+.25)*SR)]**2).mean())+1e-9) for a in np.arange(0,D-1.6,.05)]);print('music and effects bed: quietest quarter second',round(w.min(),1),'at',round(w.argmin()*.05,2),'median',round(np.median(w),1),'per 2 s:',[round(float(np.median(w[i:i+40]))) for i in range(0,len(w),40)],'quarter seconds under -25:',int((w<-25).sum()))
