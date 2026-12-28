"""THE FIRST 72 HOURS, episode 7 sound. Water, then no water. Slow feet, then fast feet. Steel, then three knocks. Tested kit only."""
import os
H=os.path.dirname(os.path.abspath(__file__));exec(open(H+'/../kit/sound_kit.py').read())
END=D-.12;S=lambda n:SH[n][0];Q=lambda n:SH[n][1]
def bare(a,db=-25,p=0):t=tt(.16);put(nz(.16,90,700)*np.exp(-t*26)+.5*nz(.16,900,3500)*np.exp(-t*34),a,db,'room',p)
def feet(a,z,st_=.58,db=-25):
    i=0
    while a<z:bare(a,db-(i%2),.15*(-1)**i);a+=st_*(1+.05*((i*7)%3-1));i+=1
def slip(a,db,p=0):t=tt(.34);put(nz(.34,300,2600)*env(.34,.05,.2)*.8,a,db,'room',p);thud(a+.2,db+3,.25,110,50,'room')      # a slipper drags, then lands
def crackle(a,db,p=0):clack(a,db-3,1500,p);static(a,a+.28,db);d=.5;t=tt(d);put(np.sin(ph(420+900*t/d))*env(d,.02,.2)*wob(d,.2,1,24),a+.03,db-7,'hall',p)
def squelch(a,d,db,p=0):t=tt(d);put(nz(d,120,1400)*wob(d,.1,1,16)*env(d,.05,.2)+.5*np.sin(ph(70+40*np.sin(9*t)))*env(d,.05,.2),a,db,'room',p)
CH=[(38,45,50,53),(34,41,50,53),(41,48,53,57),(36,43,52,55)]
def chords(a,z,db,up=0,step_=4.,s=0):
    x=a;n=s
    while x<z-.6:e=min(z,x+step_+.4);k=(x-a)/(z-a);pad(x,e,db+up*k,CH[n%4],650+900*k,.8,.9);strings(x,e,db-3+up*k,tuple(m+12 for m in CH[n%4][1:]),1.,.9,1300+500*k);x+=step_;n+=1
ELI=(69,65,62,64,65,62,57)
def eli(a,db,st_=.86,n=7):[piano(m,a+i*st_,db,.2*(-1)**i,3.4) for i,m in enumerate(ELI[:n])]
def pulse(a,z,db,st_=.4,notes=(26,26,24,22),up=0):
    x=a;i=0
    while x<z:k=(x-a)/max(.1,z-a);bass(notes[(i//4)%4],x,db+up*k,st_*.7);(drum(x,db+4+up*k) if i%4==0 else tick(x,db-8+up*k,(1700,1350)[i%2],.3*(-1)**i));x+=st_;i+=1

def lever_(a,db=-10,p=0):creak(a,.3,db,120,420,p);clack(a+.3,db-4,1100,p)
def scream(a,db=-9):d=1.15;t=tt(d);f=1050+520*np.minimum(1,t/.16)-240*(t/d)**2+38*np.sin(2*np.pi*7.5*t);put((np.sin(ph(f))+.5*np.sin(ph(2*f))+.25*nz(d,1500,5000))*env(d,.03,.35),a,db,'hall',.1)
def herd(a,z,db,p=0):clip('horde',a,db,z=max(.4,z-a),fo=.25,lo=1500);[bare(a+i*.105,db-2-(i*7%5),((i*37)%20)/12-.8) for i in range(int((z-a)/.105))]
def shoe(a,db):bare(a,db);clack(a+.02,db-9,300)

def drip(a,db=-16,p=0):d=.5;t=tt(d);put(np.sin(ph(900+900*np.exp(-t*30)))*np.exp(-t*16),a,db,'hall',p)
def slosh(a,z,db,st_=.62):
    i=0
    while a<z:d=.42;put(nz(d,250,2600)*env(d,.12,.25)*wob(d,.4,1,16),a,db-(i%2)*1.5,'room',.2*(-1)**i);thud(a+.1,db-6,.25,95,50,'room');a+=st_*(1+.06*((i*7)%3-1));i+=1
def plunge(a,db):d=1.1;t=tt(d);put(nz(d,150,4200)*np.exp(-t*4.5)*wob(d,.5,1,20),a,db,'hall');thud(a,db+2,.5,80,34,'room')
def tunnel(a,z,db):wind(a,z,db);[drip(x,db+9-(i%3)*2,((i*37)%20)/12-.8) for i,x in enumerate(np.arange(a+.7,z-.3,1.7))]
def knock(a,db):thud(a,db,.35,150,85,'hall');clack(a,db-7,520);put(np.sin(ph(np.full(len(tt(1.4)),212.)))*np.exp(-tt(1.4)*4),a,db-9,'hall')
def sprinters(a,z,db,n=.055):clip('horde',a,db,z=max(.4,z-a),fo=.2,lo=1900);[bare(a+i*n,db-(i*7%5),((i*37)%20)/12-.8) for i in range(int((z-a)/n))]
def door_(a,db):clack(a,db,240);thud(a+.01,db-1,.6,85,38,'room');clack(a+.09,db-8,900)
# ================= 2:14 AM: the handle
wind(0,S('plat'),-30);braam(.05,-14,34.6,2.4);lever_(.72,-8);drum(.8,-10);creak(1.25,.5,-15,60,240);dread(.1,C['turned']+.2,-21,34.6,.5,.2)
T=C['turned']+.1;creak(T,1.3,-10,45,260,.1);run_(T,T+1.2,-18);braam(T,-10,34.6,3.);[slip(T+.75+i*.42,-13-i,.15*(-1)**i) for i in range(3)];growl(T+.7,1.,-17,.1);heart(T+.4,-14);heart(T+1.2,-13)
feet(S('plat')-.2,S('leap')+.45,.26,-17);[breath(x,.26,-19,bool(i%2),.1) for i,x in enumerate(np.arange(S('plat'),S('leap')+.6,.52))];pulse(C['jump'],C['aE']+.1,-18,.36,up=2);clip('horde',S('plat'),-24,z=S('leap')-S('plat')+.5,fo=.5,lo=1000)
plunge(S('leap')+.62,-9);plunge(S('leap')+.95,-11);slosh(S('leap')+1.4,C['last'],-19,.42)
# ================= the flooded tunnel
tunnel(S('dark'),S('ledge')+.1,-31);swell(S('dark')-.5,S('dark')+.2,-19);chords(S('dark')+.1,C['flood'],-23,0,3.6,0);piano(50,S('dark')+.2,-16,0,5)
slosh(S('dark')+.2,S('band'),-23,.66);strings(C['flood'],C['saved'],-25,(38,45,50),.8,.4,1100);dread(C['saved'],S('band')+.1,-23,34.6,.4,.4)
clip('horde',S('slow'),-25,z=S('band')-S('slow')+.4,fo=.8,lo=800);[moan(S('slow')+.4+i*.9,1.,-23,54+i*3,(-1)**i*.6) for i in range(2)]
# ================= the bandage
slosh(S('band')+.1,S('ledge')-.2,-28,.95);[creak(S('band')+.3+i*.55,.2,-25,260,620,.1) for i in range(4)];eli(C['m']-.9,-19,.95,3);strings(C['mE']-.3,C['nurse'],-25,(50,53,57),.9,.6,1300);chords(C['nurse']-.2,C['eli'],-24,1,3.4,1)
[tick(x,-24,1500,.2*(-1)**i) for i,x in enumerate(np.arange(C['from'],C['cE']+.9,.5))];drum(C['eli'],-15);piano(38,C['eli'],-15,0,5);heart(C['cE']+.2,-16);heart(C['cE']+1.,-17)
# ================= 6:00 AM: the ledge
z=S('ledge');wind(z,C['night'],-33);[drip(z+.8+i*1.35,-23-(i%2)*3,.5*(-1)**i) for i in range(int((C['eyes']-z)/1.35))];chords(z,C['eyes']-.8,-23,1,3.6,2);eli(C['offer'],-18,.8,7);tick(S('offer')+.5,-20,2300);tick(C['p']+.75,-21,1900);run_(C['pE']+.35,C['pE']+.85,-26)
# ================= eyes, hands, legs
dread(S('below'),C['stop'],-22,34.6,.6,.3);clip('horde',S('below'),-26,z=1.6,fo=.5,lo=800);[moan(S('below')+.2,1.,-22,52,-.3)]
creak(S('eyesz')+.5,.4,-18,60,170);piano(41,C['eyes'],-18,0,4);clack(S('handz')+.3,-14,700,.2);clack(S('handz')+.72,-16,650,.1);creak(S('handz')+.4,.4,-19,200,500,.2);growl(S('handz')+.5,.8,-20,.2)
d=S('slope')-S('legz');t=tt(d);put(nz(d,40,300)*env(d,.1,.2)*wob(d,.5,1,3),S('legz'),-18,'hall');[thud(S('legz')+.2+i*.55,-16-(i%2)*2,.5,58,30,'hall',.5*(-1)**i) for i in range(int(d/.55))]
z=S('slope');[slip(z+i*.47,-24-(i%3)*2,((i*37)%20)/12-.8) for i in range(int((C['stop']-z)/.47))];slosh(z,C['ten']+.3,-22,.55);feet(C['ten']+.3,S('stop')-.1,.52,-22);tunnel(z,C['stop'],-31)
# the dragging stops: nothing, one drip, nothing
drip(C['gE']+1.9,-15,.1);d1=C['gE']+1.95
[bare(C['hE']-.1+i*.13*(1-.004*i),-34+i*.5,((i*37)%20)/14-.7) for i in range(9)]
sprinters(C['hE']+.35,S('burst')+.1,-24);swell(C['hE'],S('burst')+.02,-14)
# ================= they run
z=S('burst');braam(z,-8,34.6,3.);drum(z,-6);scare(z,-10,1.6);sprinters(z,S('slam')+.9,-13);[slosh(z+i*.05,z+1.6,-15,.21) for i in (0,1.7)];growl(z+.3,1.2,-13,.2);pulse(z,C['gate']-.2,-13,.27,up=3);feet(S('sprint'),S('slam')+.2,.2,-15);[breath(x,.24,-17,bool(i%2),.1) for i,x in enumerate(np.arange(S('sprint'),C['gate'],.48)) if not C['dont']-.2<x<C['qE']]
strings(S('sprint'),C['slam1'],-20,(50,57,58,63),.7,.15,2100,0,2);swell(S('train'),C['slam1'],-15);[thud(S('train')+.9+i*.12,-13,.2,130,70,'room') for i in range(3)]
door_(C['slam1'],-4);scare(C['slam1']+.02,-13,1.);[thud(C['slam1']+.32+i*.23,-10-(i%3),.25,105,50,'room',.2*(-1)**i) for i in range(5)]
[clack(x,-23,3000,.3*(-1)**i) for i,x in enumerate(np.arange(S('aisle'),S('off'),.37))];feet(S('aisle'),S('hale'),.2,-17);sprinters(S('aisle'),S('outside'),-20);sprinters(S('outside'),S('hale')+.1,-12);braam(S('outside'),-10,36.7,2.4)
[whoosh(S('windows')+i*.22,.24,-15,260,1500,.5*(-1)**i) for i in range(6)];strings(S('aisle'),C['lost'],-20,(57,58,63,64),.6,.1,2300,0,3)
z=S('hale');door_(z+.05,-7);sprinters(z,S('flick')+.05,-13);growl(z+.3,1.3,-10,0);swell(z,C['lost'],-13);clack(C['lost'],-10,420);bare(C['lost']+.12,-12);braam(C['lost']+.05,-11,34.6,2.4)
z=S('flick');[tick(z+x,-11,2700) for x in (.36,.54,.9,1.08)];d=.42;put(saw(np.full(len(tt(d)),100.))*env(d,.01,.02),z,-26,'room');braam(z+.54,-9,34.6,1.4);scare(z+1.08,-6,1.4);drum(z+.54,-7);drum(z+1.08,-5);sprinters(z+1.08,S('off')+.1,-9);growl(z+.62,.4,-13);growl(z+1.2,.7,-9)
z=S('off');sprinters(z,C['gate']+1.,-15);thud(z+.55,-8,.4,110,50,'room');thud(z+.85,-9,.4,110,50,'room');feet(z+.9,S('gate')+1.5,.2,-16)
# ================= 1:58 PM: the gate
clip('horde',C['gate'],-29,z=C['push']-C['gate'],fo=.5,lo=900);[tone(C['gate']+i*1.1,.3,620,-31) for i in range(int((C['iE']-C['gate'])/1.1))];dread(C['gate'],C['iE'],-23,34.6,.5,.5);creak(S('steel')+.1,.8,-19,40,130);thud(C['two'],-12,.8,60,30,'hall');creak(S('wheel')+.3,.4,-19,150,380)
drum(C['wrong'],-12);piano(33,C['wrong'],-11,0,6);heart(C['iE']+.1,-13);strings(C['wrong']+.3,C['torch'],-23,(50,53,57),.7,.3,1300);eli(C['torch']-.25,-15,.55,4);tick(C['torch']+.3,-18,2200)
sprinters(C['push']-.4,C['shut'],-12);swell(C['push'],C['shut'],-11);run_(C['push'],C['push']+.4,-15);bare(C['push']+.35,-14);z=C['shut'];door_(z,-1);thud(z,-2,1.4,60,24,'hall');braam(z+.02,-8,34.6,3.2)
[creak(C['wheel']+.2+i*.32,.3,-12,130,420,.2) for i in range(4)];clack(C['wheel']+1.25,-5,380);thud(C['wheel']+1.27,-6,.6,90,40,'hall')
# ================= the wrong side
wind(S('phone'),C['end'],-34);[thud(C['ring']-.2+i*.34,-13-i,.4,120,60,'hall') for i in range(5)];crackle(C['ring'],-12,.4);static(C['r']-.1,C['rE']+.5,-33);strings(C['r']+.6,C['k'],-26,(38,50,53,57),.8,.9,1200);[piano(m,C['j']+i*.75,-20,0,4) for i,m in enumerate((62,60,57,53))];breath(C['jE']+.05,.5,-20,True)
z=S('wait');sprinters(z,z+.95,-13);swell(z,z+.95,-15);drum(z+1.,-10);[slip(z+1.05+i*.12,-19-i*1.5,.5*(-1)**i) for i in range(5)];breath(z+1.5,.8,-17,False,-.1);heart(C['k']+.9,-17);dread(z+1.2,C['talk']-.2,-25,34.6,.6,.6);choir(C['own'],C['talk'],-26,(38,45,50),.8,.8)
# ================= through the steel
chords(C['talk']-.4,C['at214'],-22,1,3.0,2);eli(C['talk']+.3,-18,.95,7);piano(65,C['house']+.1,-16,.2,4);piano(69,C['house']+.6,-17,.2,4);[bare(S('home')+i*.24,-29,.2*(-1)**i) for i in range(int((S('talk')-S('home'))/.24))]
strings(C['at214'],C['lE']+.9,-25,(50,53),.6,1.2,1100);[tick(x,-23,1500) for x in np.arange(C['at214'],C['lE']-.2,.5)];piano(38,C['lE']+.05,-15,0,6);breath(C['lE']+.1,1.,-22,False);creak(C['lE']+1.05,.35,-17,50,150);drum(C['lE']+1.1,-14)
# five seconds of nothing. then three
[knock(C['knock']+i*.5,-11-i*.3) for i in range(3)];breath(C['knock']+1.45,.5,-17,True);[piano(m,C['knock']+1.75+i*.42,-17,.1,5) for i,m in enumerate((69,65,62))]
chords(C['end']-.4,END,-21,2,3.4,1);T=C['go'];[tick(T+i,-20,1500,.2*(-1)**i) for i in range(int(END-T))];drum(C['end'],-13);braam(C['go'],-13,34.6,3.4);heart(END-2.2,-15);heart(END-1.3,-14)
finish(silent=[(C['stop']+.55,C['gE']+1.85),(C['gE']+2.5,C['hear']-.05),(C['lE']+2.15,C['then']-.05),(C['then']+1.,C['three']-.05)])
