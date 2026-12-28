"""THE FIRST 72 HOURS, episode 2 sound: score, effects and voice, synthesised and placed by word times and shot names."""
import os
H=os.path.dirname(os.path.abspath(__file__));exec(open(H+'/../kit/sound_kit.py').read())
END=D-.12;S=lambda n:SH[n][0];Q=lambda n:SH[n][1];sp=C['splash'];HA=sp+.5;NOW=C['now'];cut=C['cut'];ck=C['click'];six=C['six']
# ---- phones
TUNES=[(988,1319),(784,1047),(1175,1568),(659,880),(880,1109),(1047,1397)]
def ringer(a,z,db,p=0,k=0,where='room',lo=0):      # a phone that rings: a fast trill, on 1 s, off .5 s
    f1,f2=TUNES[k%6]
    while a<z-.08:
        d=min(1.,z-a);t=tt(d);f=np.where((t*(13+k%3))%1<.5,f1,f2);y=np.sin(ph(f))+.28*np.sin(ph(2*f))+.12*np.sin(ph(3*f));y=y*env(d,.006,.04)
        put(sosfilt(butter(2,lo,'low',fs=SR,output='sos'),y) if lo else y,a,db,where,p);a+=1.5
def ringback(a,d,db,p=0):t=tt(d);put((np.sin(pi2*440*t)+np.sin(pi2*480*t))*env(d,.02,.05),a,db,'room',p)      # what the caller hears
def buzzer(a,db,p=0):d=.9;t=tt(d);y=np.tanh(2.2*np.sin(pi2*165*t))*(.55+.45*np.sin(pi2*26*t));put(y*env(d,.02,.06),a,db,'room',p)
def splash(a,db):
    d=1.5;t=tt(d);put((nz(d,400,7500)*np.exp(-t*5.5)+.8*nz(d,120,900)*np.exp(-t*4)+.9*np.sin(ph(120-60*np.minimum(1,t*3)))*np.exp(-t*9))*env(d,.003,.3),a,db,'room',.1)
    for i in range(12):x=.16+i*.085+.03*(i%3);wet(a+x,db-9-i*.7,.5*(-1)**i)
def bubbles(a,z,db):
    i=0
    while a<z:d=.07;t=tt(d);put(np.sin(ph(320+90*(i%4)+2600*t))*env(d,.005,.04),a,db-i*.5,'room',.15*(-1)**i);a+=.09+.035*(i%4);i+=1
SPL=0.
NEW=os.environ.get('OLD')!='1'      # OLD=1: only code-made effects, for comparing
# ================= score, in D minor
CH=[(38,45,50,53),(34,41,50,53),(41,48,53,57),(36,43,52,55)]
def chords(a,z,db,up=0,step_=4.,s=0):
    x=a;n=s
    while x<z-.6:e=min(z,x+step_+.4);k=(x-a)/(z-a);pad(x,e,db+up*k,CH[n%4],650+900*k,.8,.9);strings(x,e,db-3+up*k,tuple(m+12 for m in CH[n%4][1:]),1.,.9,1300+500*k);x+=step_;n+=1
air(0,END,-31,60,420,.4,.5);dread(0,C['deadE']+.3,-19,36.7,.3,.25);swarm(.2,C['dead']+.3,-23,(62,63,69,70),.8,.2,.5)
x=C['bar']-.1;k=0      # her brother's tune: slow piano
MO=(69,65,62,64,65,62,60,62)
while x<C['m0']-.4:piano(MO[k%8],x,-20,.22*(-1)**k);x+=1.05;k+=1
pad(C['bar']-.2,C['m0']+.1,-24,CH[0],700,.8,.7);chords(C['bridge']-.4,cut-.03,-24,4,3.4,1);swarm(C['what']-.1,cut-.02,-23,(62,63,68),.7,.02,.8);dread(C['what'],cut-.02,-20,41.2,.6,.02)
dread(C['played']-.2,C['called'],-23,36.7,.8,.6);x=C['played']+.2;k=0
while x<C['r1']-.3:piano(MO[(k*2+1)%8],x,-24,.22*(-1)**k);x+=1.5;k+=1
dread(C['out']-.3,C['now'],-19,36.7,.6,.2);swarm(C['turned']-.1,C['now'],-27,(69,70,75),1.,.3,.4)
# they walk: a pulse that gets fuller until the phone drowns
x=NOW-.12;i=0;WZ=sp-.05
while x<WZ:
    k=(x-NOW)/(WZ-NOW);drum(x,-14+3*k) if i%4==0 else None;bass((26,26,26,26,22,22,24,24)[(i//4)%8],x,-19+2*k,.28);tick(x,-25+4*k,(1700,1350)[i%2],.35*(-1)**i)
    if k>.45 and i%4==2:drum(x,-17+3*k)
    x+=.42;i+=1
strings(NOW,WZ,-26,(50,57,58),2.,.03,1500);swarm(C['every'],WZ,-26,(62,63,69,74),2.,.02,.4,3000);chords(C['that']-.2,WZ-.02,-24,3,3.6,1);swell(C['drop']-1.3,WZ,-15)
dread(C['r0'],ck,-24,36.7,1.2,.03);x=C['r0']+.4
while x<ck-.3:heart(x,-14+2*(x-C['r0'])/(ck-C['r0']));x+=.74
chords(six-.3,six+4.2,-20,2);pad(six+3.9,END,-19,(38,45,50,57,62),900,1.,2.4);strings(six+3.9,END,-22,(57,62,65,69),1.2,2.6,1700);choir(C['sixty']-.2,END,-21,(38,50,53,57),.8,2.6);dread(six-.2,END,-20,36.7,.4,2.2)
for i,n in enumerate((69,65,62,64,57,62)):piano(n,C['sixty']+.1+i*.9,-17,.2*(-1)**i,3.6)
# ================= the film, sound by sound
rain(0,C['deadE']+.35,-26,1);rain(S('alone')-.05,S('bridge'),-27);rain(S('bridge'),cut,-19,1,.03);rain(S('pace')-.1,S('ring'),-30);rain(S('ring'),S('wall'),-22,1);rain(S('wall'),S('hears'),-26);rain(S('hears'),S('only'),-22,1);rain(S('only'),HA,-26,0,.05);rain(HA+.1,S('stopped'),-36);rain(S('stopped'),S('glass'),-24,1);rain(S('glass'),S('ringed'),-29);rain(S('ringed'),S('off'),-23,1);rain(S('off'),six,-29);rain(S('end')-.05,END,-20,1,1.6)
braam(.03,-12,36.7,2.);dz=C['dead']
clip('ring_vibe',0,-13,fo=.3,z=max(1.6,S('city')+.3)) if NEW else (ringer(.02,.9,-14,0,0),ringer(1.5,dz+.25,-21,0,0),[buzzer(.05+i*1.5,-20) for i in range(2)]);NEW and clip('city_phones',S('city')-.25,-21,'room',0,z=C['deadE']-S('city')+.1,fo=.7);[ringer(.3+i*.13,dz+.35+((i*7)%14)*.075,-24-(i%4)*1.2,.9*(-1)**i*(.3+.07*(i%10)),i+1,'room' if i%2 else 'hall',2600 if i%3==0 else 0) for i in range(14)];[buzzer(.5+i*.7,-24,(-1)**i*.6) for i in range(5) if .5+i*.7<dz-.3]
[clack(dz+.3+i*.09,-21,500+i*40,(-1)**i*.6) for i in range(10)];thud(C['deadE']+.02,-6,2.6,80,26)
a=C['msg'];buzzer(a-.1,-15,.1);tine(81,a+.02,-14);tine(86,a+.16,-14);tone(C['m0']-.42,.26,1000,-19)
static(C['m0']-.12,cut,-33);[step(S('bridge')+i*.42,-20,.15*(-1)**i,True) for i in range(int((cut-S('bridge'))/.42))]
[tone(S('bridge')+.3+x,.38,f,-28) for x,f in((0,415),(.02,520),(1.3,370),(1.34,466))];moan(C['what']+.1,.9,-19,78,-.4);moan(C['what']+.55,.8,-17,66,.4);horde(C['what'],cut+.02,-21)
static(cut-.03,cut+.42,-6);clack(cut-.02,-7,1300);thud(cut,-10,1.2,90,34);[tone(cut+.62+i*.4,.2,480,-21) for i in range(3)]
for x in(C['played'],C['again']):clack(x-.12,-17,1500);static(x-.1,x+.06,-20)
[step(S('pace')+.1+i*.5,-22,.2*(-1)**i,False) for i in range(int((Q('pace')-S('pace'))/.5))]
[tone(C['called']+.25+i*.11,.08,f,-24) for i,f in enumerate((941,770,852,697,1209))];[step(S('call')+.05+i*.42,-18,.1,False) for i in range(2)]
ringback(C['r1'],1.,-16);ringback(C['r2'],1.,-15);ringer(C['r2'],C['r2']+1.,-24,.2,0,'room',1500);breath(C['r1']+1.05,.3,-22,True,.1)
a=C['turned'];creak(a-.05,.7,-10,22,55);suck(a-.35,.35,-15);thud(a+.4,-9,1.6,80,30);growl(a+.5,.9,-17);moan(C['hadnt']+.2,1.1,-22,70,.3)
r=C['r3'];ringback(r,1.,-15);ringer(r,r+1.,-20,.2,0);suck(NOW-.45,.4,-13);growl(r+.4,.8,-14)
thud(NOW,-6,2.4,85,28);ringer(NOW+.35,sp,-24,.1,0,'room',2200)
x=NOW+.15;i=0      # more and more feet
while x<HA:k=(x-NOW)/(HA-NOW);step(x,-21-(i%3)*2+2*k,.8*((i*37%20)/10-1),True);x+=.40-.27*min(1,k*1.5)+.03*(i%3);i+=1
horde(C['woman'],HA,-30 if NEW else -24);NEW and clip('horde',C['woman']-.2,-21,'room',0,z=HA-C['woman']+.3,fo=.35);[moan(C['woman']+.3+i*1.25,1.1,-20+(i%2),66+i*5%14,(-1)**i*.6) for i in range(8) if C['woman']+1.4+i*1.25<HA]
breath(S('only')+.6,.5,-19,True,.1);breath(S('only')+1.7,.5,-18,False,.1);[step(S('tub')+.05+i*.33,-14,.1*(-1)**i,False) for i in range(int(max(1,(C['drop']+.2-S('tub'))/.33)))]
whoosh(C['drop']+.25,.45,-15,300,1800);(clip('splash',sp-.03,-4,fo=.6),thud(sp,-12,.9,120,45)) if NEW else splash(sp,-5);bubbles(sp+.35,sp+1.25,-19);ringer(sp+.05,sp+.6,-25,.1,0,'room',500);static(sp+.55,sp+.8,-22);thud(HA,-7,2.2,80,26)
a=C['hands'];[thud(a-.05+i*.17,-15-i%2*2,.5,150,60) for i in range(5)];creak(a+.8,.7,-19,260,190);creak(C['listen']-.1,.8,-22,240,170);breath(C['listen']+.9,.6,-21,True,.1)
o=C['r0']-.62;clack(o,-9,1300);static(o,o+.45,-10);tune_(o+.08,.9,-18);static(o+.4,ck,-31);buzz(o,ck,-34,120)
thud(.42,-12,1.1,110,40);breath(.05,.8,-24,True,0);thud(S('haleface')+.02,-16,1.1,80,38);moan(S('haleface')+.1,.8,-20,74,.1);[thud(S('glass')+.05+i*.16,-17,.4,170,60) for i in range(3)];thud(S('last')+.02,-13,1.4,70,34);breath(S('last')+1.2,1.1,-23,True,0);moan(S('last')+2.3,1.3,-22,64,0);[step(S('radio')+.12+i*.44,-20,-.2,False) for i in range(4)];static(C['off']-.2,C['off']-.03,-16);moan(S('ringed')+.4,1.2,-23,70,-.5);[thud(S('ringed')+.3+i*.5,-19,.5,150,60) for i in range(2)]
clack(ck,-4,900,-.1);clack(ck+.05,-10,500,-.1);thud(ck,-12,.8,120,50)
z=C['sixty'];thud(z,-6,3.,85,27);braam(z,-9,36.7,3.);horde(z+1.6,END-1.6,-26);thunder(z+3.1,-16,-.4);[tick(z+i,-17,1500,.2*(-1)**i) for i in range(1,int(END-z-1))]
finish(silent=[(C['deadE']+.55,C['bar']-.14),(HA+.45,C['stop']-.5),(C['stopE']+.25,C['hands']-.2),(ck+.2,six-.12)])
