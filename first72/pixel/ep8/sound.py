"""THE FIRST 72 HOURS, episode 8 sound. A clock, two hundred breaths held, one word, one train that never stops. Tested kit only."""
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

def rumble(a,z,db,fi=.4,fo=.5,step=.46,cl_=-11,where='hall'):      # the train: deep roll, steel hiss, wheels over the rail joints in pairs
    d=z-a;t=tt(d);put(st(lambda:(nz(d,28,130)*wob(d,.3,1,7)+.16*nz(d,900,4200)*wob(d,.4,1,9))*env(d,fi,fo)),a,db,where)
    x=a+.1
    while x<z-.2:k=min(1,(x-a)/max(.05,fi),(z-x)/max(.05,fo));[(clack(x+o,db+cl_+4+8*(k-1)-q,(420,360)[q],.15*(-1)**q),thud(x+o,db+cl_+5+8*(k-1)-q,.2,85,45,'room')) for q,o in enumerate((0,.13))];x+=step
def horn(a,d,db,up=0):
    t=tt(d);f=1+up*t/d;put(st(lambda:sum(saw(m*f*(1+.0012*i))*.5+np.sin(ph(m*f)) for i,m in enumerate((233.,277.,349.,415.)))*env(d,.06,.35)*(1+.06*np.sin(40*t))),a,db,'hall')
def hum_(a,z,db):d=z-a;t=tt(d);k=t/d;put(st(lambda:(np.sin(ph(np.full(len(t),196.)))+.6*np.sin(ph(np.full(len(t),199.3)))+.35*np.sin(ph(392+20*k)))*k**1.6*env(d,.2,.12)),a,db,'hall')
def tock(a,db,p=0):clack(a,db,1900,p);thud(a+.004,db-4,.09,300,190,'hall')
def clocks(a,z,db,s=1.):[tock(x,db-(i%2)*2,.12*(-1)**i) for i,x in enumerate(np.arange(a,z-.02,s))]
def crowd(a,z,db,n=.3):[bare(a+i*n*(1+.3*(((i*7)%5)/5-.4)),db-(i*7%5),((i*37)%20)/12-.8) for i in range(int((z-a)/n))]
MARA=(62,65,69,67,65,62,60)
# ================= 2:14 PM, both sides of the steel
braam(.02,-19,34.6,1.6);[knock(x,-9-i*.4) for i,x in enumerate(C['kn'])];breath(1.75,.32,-17,True);wind(0,S('kids'),-34)
z=S('kids');[thud(z+.42+i*.52,-19,.2,190,120,'room') for i in range(3)];eli(z+.3,-19,.62,6);strings(z,Q('kids')+.3,-25,(50,57,62),.4,.5,1500);piano(38,S('palm')+.1,-14,0,5);dread(S('palm'),C['b']+.2,-25,34.6,.3,.3)
a=C['b']+1.0;creak(a,1.3,-13,60,190,.15);creak(a+.6,1.4,-17,90,300,.15);[clack(a+.55+i*.34,-14,480,.2) for i in range(4)];swell(S('grip'),C['half'],-17);thud(C['half']-.05,-9,.6,85,38,'hall');clack(C['half']-.05,-10,300);heart(C['half']+.45,-14);heart(C['half']+1.25,-15)
a=C['back']+.4;creak(a,1.5,-13,190,55,.15);[clack(a+.4+i*.36,-15,440,.2) for i in range(4)];door_(C['back']+2.35,-6);piano(33,C['back']+2.4,-13,0,6);strings(C['back'],S('slide')+.4,-23,(50,53,57),.8,.6,1200)
[drum(C[k]-.04,-14) or piano(m,C[k],-17,0,3) for k,m in (('eyes',45),('hands',44),('legs',43))];dread(C['brain']-.1,S('climb')+.3,-23,34.6,.4,.6);piano(38,C['cE']-.1,-14,0,6);chords(C['eyes'],S('climb')+.2,-26,1,3.,2)
[clack(S('climb')+.12+i*.27,-17-(i%2)*2,620,.1*(-1)**i) for i in range(5)];breath(S('climb')+.5,.4,-20)
# ================= 3:14 PM: Central Station
z=S('hatch');creak(z,.5,-15,120,380);door_(z+.52,-11);wind(z,S('lapse')+1,-30);chords(z+.5,C['night'],-22,1.5,3.6,0);piano(50,S('hall')+.05,-13,0,6);[piano(m,S('hall')+.5+i*.5,-18,.2,4) for i,m in enumerate((62,65,69))];feet(S('hall')+.1,S('trackd')+.2,.6,-24)
drip(S('trackd')+.5,-22,.4);clocks(S('clockd')+.05,S('lapse')+.6,-12)
z=S('lapse')+.6;x=z;i=0;st_=.6
while x<C['night']-.75:tock(x,-13-(i%2)*2,.15*(-1)**i);st_=max(.07,st_*.86);x+=st_;i+=1
swell(z,C['night']-.7,-14);thud(C['night']-.68,-9,1.,65,30,'hall');[tone(C['night']-.66+i*.0,2.6,f,-25-i*3) for i,f in enumerate((146.8,293.7,440.))];eli(S('lapse')+.4,-20,.7,6)
# ================= 12:14 AM: they come home
z=S('perch');wind(z,S('watch'),-33);clocks(z+.2,C['doors']-.1,-20);dread(z,C['doors']+.4,-24,34.6,.5,.2);breath(z+.7,.45,-21,True)
a=C['doors']+.2;[creak(a+i*.14,1.3,-13-i*2,45+i*9,170+i*30,(-.4,.3,0)[i]) for i in range(3)];braam(a+.1,-15,34.6,3.);a=S('doorz')+.9;crowd(a,S('toes')+1.0,-24,.16);[slip(a+i*1.05,-22,.4*(-1)**i) for i in range(int((S('toes')-a)/1.05))];strings(a,S('toes')+.6,-23,(38,45,50,51),1.2,.4,1000,0,2);[moan(a+1+i*1.9,1.2,-26,50+i*2,.5*(-1)**i) for i in range(3)]
[thud(C['stop']+.5+i*.09,-19-(i%4)*2,.14,110,60,'hall') for i in range(12)];drum(C['waited']+.55,-13);piano(26,C['waited']+.55,-13,0,6)
# ================= habits: a sad tune under the horror
z=S('watch');chords(z-.3,S('horn')-.4,-23,.5,3.7,1);[piano(m,C['g']+.3+i*.92,-18,.15*(-1)**i,4) for i,m in enumerate(MARA)];tick(z+.55,-19,2600);tick(z+1.05,-19,2300);tick(z+1.55,-19,2600);clack(S('cases')+.35,-19,800);clocks(S('topd'),S('empty')+2.6,-22)
# ================= the loudspeaker without power
crackle(C['r']-.45,-9,-.2);static(C['r']-.3,C['rE']+.25,-29);tone(C['r']-.4,.35,880,-26);dread(C['r'],C['rE']+.4,-23,36.7,.4,.4);crackle(C['rE']+.25,-15,-.2);strings(C['edge'],S('stairs'),-24,(50,51,57),.8,.4,1500)
z=S('stairs');feet(z+.05,S('between')-.05,.19,-20);a=S('between');[bare(a+.15+i*.56,-19,.1*(-1)**i) for i in range(4)];[heart(a+.1+i*.9,-15) for i in range(3)];dread(a-.2,S('beat')+.4,-23,34.6,.5,1.)
[moan(a+.2+i*1.25,1.,-26,49+i,.6*(-1)**i) for i in range(3)];[heart(C['heart']-.1+i*.92,-10) for i in range(int((S('ck213')-C['heart'])/.92))]
# ================= 2:13 AM
z=S('ck213');clocks(z+.1,C['iE']+.4,-15);hum_(C['rails']+.2,S('name')+.2,-17);[tick(S('hum')+.3+i*.11,-20-(i%3)*2,2600-(i%4)*200,.2*(-1)**i) for i in range(14)];rumble(S('hum')+.5,S('slip')+.4,-24,1.6,.5);drum(S('tunl')+.05,-15);wind(S('tunl'),S('slip')+.5,-24)
z=S('slip');slip(z+.4,-14,-.2);[heart(z+i*.8,-12) for i in range(2)];breath(S('name')+.1,.7,-18,True,-.4)
# the word. then nothing at all, then two hundred heads
a=S('turn')+.12;[creak(a+.05+i*.075,.16,-21-(i%3)*2,150+(i*37)%160,340+(i*53)%200,((i*37)%20)/12-.8) for i in range(24)];strings(a,S('turn')+2.2,-19,(57,58,63,64),1.2,.4,2000,0,3)
z=S('turn2');dread(z,C['but'],-23,34.6,.5,.4);piano(50,C['rem'],-15,0,5);[piano(m,C['rem']+.35+i*.5,-17,.1,4) for i,m in enumerate((57,62,65))];heart(C['but']-.2,-13)
z=C['but'];[growl(z+.2+i*.42,1.1,-17+i*1.5,.5*(-1)**i) for i in range(4)];swell(z,C['knock']-.05,-12);strings(z,C['knock']-.05,-19,(50,51,57,58),1.,.04,2200,0,4);herd(z+.6,C['knock']-.05,-25)
# three knocks
[knock(C['knock']+i*.52,-7-i*.2) for i in range(3)];eli(C['knock']+1.5,-18,.66,6);[creak(S('heads')+i*.06,.13,-22-(i%3)*2,170+(i*37)%160,340,((i*37)%20)/12-.8) for i in range(14)];chords(S('heads'),S('burst'),-21,3,2.6,1)
sprinters(S('lured')-.3,S('tear')+.9,-20);[growl(S('lured')+i*.4,.8,-22,.5*(-1)**i) for i in range(3)];rumble(S('fist')+.6,S('burst'),-24,3.4,.05);breath(S('tear')+.25,.5,-17,True)
# ================= the train that does not stop
z=S('burst');horn(z-.55,1.7,-11);braam(z,-7,34.6,3.4);drum(z,-6);scare(z,-13,1.4);rumble(z-.1,C['l']-.05,-10,.2,.12,.31);rumble(C['l']-.12,C['lE']+.05,-15,.1,.05,.31);horn(S('pass')+.5,.7,-15,-.06);wind(z,S('hjump'),-20)
feet(S('pass')+.9,C['jump'],.17,-14);pulse(S('burst')+.2,C['l']-.05,-12,.26,up=2);strings(S('pass'),C['jump']+.05,-18,(50,57,58,63),.8,.2,2200,0,3);[growl(S('chase')+.1+i*.85,.7,-13,.2) for i in range(2)];[breath(S('chase')+i*.46,.24,-16,bool(i%2),.1) for i in range(3)]
whoosh(C['jump'],.7,-12,300,1700,0);thud(S('hjump')+.12,-8,.4,110,50,'room');swell(C['so']-.2,C['lE']+.05,-10);whoosh(C['so']+.3,.6,-11,250,1300,.2);growl(C['his']-.3,.9,-10,0);strings(C['his']-.4,C['lE']+.02,-20,(57,58,63,64),.4,.03,2500,0,4)
# teeth. black. nothing
a=C['lE']+.02;clack(a,-4,1900);clack(a+.012,-6,820);thud(a,-8,.3,140,70,'room')
z=S('canc');rumble(z-.05,S('gone'),-16,.15,.4,.36,-10,'room');clack(z+.1,-10,2400);creak(z+.2,.3,-17,500,1100);piano(62,C['mE']-.2,-14,.1,5);piano(65,C['mE']+.25,-15,.1,5)
z=at_=S('kick')+.35;thud(z,-6,.5,120,45,'room');whoosh(z+.05,.6,-12,250,1500,-.2);growl(z+.05,.6,-15,-.3);[thud(z+.62+i*.15,-13-i*2,.25,100,50,'hall') for i in range(3)]
rumble(S('gone'),S('dent')+.2,-22,.1,.6,.4);horn(S('gone')+.3,1.2,-23);wind(S('gone'),S('dent'),-23)
# ================= peaches
rumble(S('dent')-.2,S('ride')+.1,-24,.5,.3,.62,-12,'room');eli(C['p']-.3,-15,.92,7);chords(C['p']-.5,S('ride'),-23,1,3.8,2);clack(S('dent')+.6,-18,2100);creak(S('dent')+.7,.35,-22,700,1500);[breath(S('eat')+1.0+i*.55,.4,-19-i,bool(i%2==0),.05) for i in range(3)]
z=S('ride');rumble(z,S('cab')+.1,-14,.2,.3,.36);horn(z+.35,1.3,-17);strings(z,S('cab')+.3,-20,(38,45,50,57),.4,.6,1600)
# ================= nobody
rumble(S('cab')-.1,C['thud']+.05,-25,.3,.06,.62,-12,'room');dread(S('cab'),S('radio'),-23,34.6,.4,.4);[piano(m,C[k]+.05,-15,0,5) for k,m in (('nop',41),('radio',40),('mic',38),('book',37))];feet(S('aisle'),S('radio'),.55,-23);[tick(S('cab')+.2+i*.5,-22,1300,.3) for i in range(3)]
static(S('radio'),S('book')+.3,-33);tone(S('radio')+.3,1.,1240,-36);chords(S('book'),C['uE']+.8,-24,1.5,3.2,3)
[run_(x,x+.32,-20) for x in (S('page2')-.05,S('page3')-.02)];[piano(m,C['u']+i*.62,-19,.2*(-1)**i,4) for i,m in enumerate((57,60,62,65,64))];a=S('herown');braam(C['inher']+.1,-14,34.6,2.8);breath(a+.65,.6,-16,True);heart(a+.7,-14);heart(a+1.4,-15)
# the last page, and the roof
z=S('lastp');T_=C['thud'];door_(T_,-3);thud(T_,-2,1.,70,28,'hall');[clack(T_+.12+i*.09,-15-i*2,900-(i*90),.4*(-1)**i) for i in range(4)];run_(z+.02,z+.4,-15);braam(z+.4,-10,34.6,2.6);creak(S('lastp')+1.6,.5,-17,60,140,.1)
z=S('end');rumble(z-.1,END,-15,.5,1.2,.36);horn(S('lookup')+.5,1.1,-22);strings(z,END,-20,(38,50,53,57),1.,1.2,1700,0,2);T=W('e','over')
[knock(T+1.25+i*.52,-9) for i in range(3)];[tock(T+.9+i,-13) for i in range(1,int(END-T-.9))];drum(T+.02,-9);braam(T+2.85,-10,34.6,4.2);eli(T+3.0,-14,.62,7);[heart(END-3.2+i*.85,-14) for i in range(3)]
finish(silent=[(C['back']+2.95,C['eyes']-.05),(C['waited']+1.0,C['g']-.1),(C['q']-.75,C['q']-.05),(C['qE']+.02,S('turn')+.1),(S('teeth')+1.32,C['m']-.02),(C['thud']-.6,C['thud']-.04)])
