"""THE FIRST 72 HOURS, episode 5 sound. A dead city: wind, bare feet, and long silences. Tested kit only."""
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
# ================= the grab
wind(0,S('eye'),-28);drum(.18,-9);braam(.1,-10,36.7,3.);bare(.1,-18);clack(C['grab']+.1,-12,420);creak(C['grab']+.12,.35,-11,60,190);breath(C['grab']+.25,.4,-14,True);growl(C['close'],1.2,-18,.3);dread(.2,S('eye'),-21,36.7,.4,.3)
squelch(S('eye'),.25,-13);scare(S('eye')+.02,-12,1.8);swarm(S('eye'),Q('eye')-.1,-24,(69,70,75),.3,.6,.3);heart(S('eye')+.9,-13);heart(S('eye')+1.8,-14);heart(S('eye')+2.6,-15)
# she understands: the theme of the nurse, slow and clear
chords(S('nurse')-.1,C['but'],-23,1,3.4,1);feet(S('nurse')+.2,Q('nurse')-.4,.33,-24);breath(S('nurse')+.7,.5,-19,False,.2)
squelch(S('blind')+.02,.2,-18);tone(S('blind')+.3,.11,980,-27);tone(S('blind')+1.25,.11,980,-27);air(S('blind'),Q('blind'),-30,60,400,.2,.3);rain(S('glass'),Q('glass'),-24,1,.25);[thud(S('glass')+.35+i*.62,-14-i,.4,120,55,'room') for i in range(3)]
swell(C['but'],C['heal']-.1,-17);squelch(C['but']+.2,1.6,-20);swarm(C['but'],C['heal']+.1,-24,(62,63,69),1.4,.3,.02);squelch(C['heal']-.18,.2,-11);drum(C['heal']+.02,-10);braam(C['heal'],-12,34.6,2.6)
dread(S('first'),C['tore']-.3,-21,36.7,.4,.05);strings(S('first'),C['rest'],-24,(38,50,57,58),.8,.5,1500);growl(S('first')+1,.8,-20,-.2);clip('horde',S('rest'),-27,z=max(1,C['blinkT']-S('rest')),fo=.3,lo=1400);[moan(S('rest')+.2+i*.5,.9,-24,58+i*6,(-1)**i*.6) for i in range(2)]
squelch(C['blinkT'],.14,-11);creak(C['blinkT']+.1,.25,-9,50,170);scare(C['blinkT']+.14,-9,1.6);drum(C['blinkT']+.14,-8)
# ================= torn free: the run
breath(C['twist']-.1,.4,-13,True);whoosh(C['twist'],.35,-12,500,3800,.2);run_(C['twist']+.3,C['twist']+.75,-19);thud(C['twist']+.95,-14,.3,140,60,'room');growl(C['twist']+.3,.8,-14,.3)
pulse(C['ran']-.1,S('slide')+.4,-18,.36,up=1.5);feet(C['ran'],S('slide'),.27,-19);strings(C['ran'],S('slide')+.2,-24,(50,57,58,62),.6,.2,1900,0,1)
braam(C['into']-.05,-12,36.7,3.2);choir(S('city'),Q('city'),-25,(38,50,53,57),.8,1.);wind(S('city'),S('slide'),-26)
[breath(x,.28,-19,bool(i%2),.1) for i,x in enumerate(np.arange(S('along')+.2,S('slide')-.3,.55))];[(slip(S('chased')+.1+i*.5,-19,.4)) for i in range(int((Q('chased')-S('chased'))/.5))];growl(S('chased')+.3,.8,-17,.4)
# ================= under the car: nothing but him
z=C['slid']-.35;run_(z,z+.5,-15);thud(z+.42,-13,.35,120,50,'room');breath(z+.9,.35,-18,True);breath(z+1.5,.3,-21,False)
T_=C['feet']+.35;[slip(T_-2.5+i*.62,-23+i*1.9,.6-.12*i) for i in range(4)];slip(T_-.1,-13,0);dread(z+.8,C['held'],-24,34.6,.4,.05)
breath(C['held']+.1,.3,-17,True);[heart(C['held']+.9+i*.95,-15+min(3,i*.7)) for i in range(int((S('radio')-C['held']-1.)/.95))]
b=C['bendT'];creak(b+.1,.5,-14,45,120,-.1);creak(b+.95,.35,-13,55,150,.1);creak(b+1.6,.6,-11,40,130,0);run_(b+1.1,b+1.5,-26);swarm(b+.6,S('radio')-.05,-25,(62,63,69,74),1.8,.03,.02);growl(b+1.9,.6,-19)
# ================= a radio, across the street
crackle(C['glow'],-8,-.6);crackle(C['glow']+.16,-11,-.6);static(C['glow'],C['r']-.05,-24);drum(C['glow'],-11);creak(C['glow']+.4,.2,-12,60,180);[slip(C['on']+.15+i*.6,-17-i*1.3,-.1*i) for i in range(4)]
static(C['r'],C['rE']+.4,-34);chords(C['glow']+.2,S('gone')+1.2,-24,1,3.2,2);[moan(S('drawn')+.1+i*.55,.9,-23,56+i*5,(-1)**i*.6) for i in range(3)];[slip(S('drawn')+i*.45,-24-(i%3),((i*37)%20)/10-1) for i in range(5)]
run_(S('listen')+.1,S('listen')+.5,-25);feet(S('listen')+.4,Q('listen'),.6,-27);feet(S('gone'),Q('gone')-.1,.36,-22);piano(57,S('gone')+.2,-20,0,4)
# ================= hour thirty-six
braam(S('smoke')+.05,-13,34.6,3.4);wind(S('smoke'),S('down'),-25);siren(S('smoke')+.6,Q('smoke')+.4,-39);air(S('smoke'),S('flash'),-29,50,300,.8,.5);dread(S('smoke'),C['three'],-23,34.6,.5,.4);choir(C['smoke']+.6,C['three'],-26,(38,45,50),1.,.8)
[(clack(f,-13,2600,.3),tone(f,.05,1560,-26),clack(f+.42,-19,1900,.3)) for f in C['fl']];[piano(m,f+.03,-15,.1,4.2) for m,f in zip((69,65,62),C['fl'])]
eli(C['eli']+.1,-16,.62,7);chords(C['eli'],S('down')+.1,-22,1,3.4,2);breath(C['he']+.3,.5,-19,True,.1)
# ================= then she looks down
x=S('down');swell(x,C['street']+.1,-18);braam(C['street'],-11,36.7,3.);clip('horde',x+.6,-24,z=5.4,fo=.8,lo=900);dread(x,C['iE'],-20,36.7,.6,.3);swarm(C['notone'],C['iE']+.4,-23,(62,63,69,74),1.2,.4,.3);drum(C['notone'],-12);drum(C['iE']-.1,-9)
# one small stone
tick(C['peb'],-20,900);tick(C['peb']+.1,-24,1300);breath(C['peb']+.2,.25,-20,True);clack(C['tok'],-7,1500,.1);clack(C['tok']+.01,-10,620,.1);clack(C['tok']+.35,-17,1900,.2);clack(C['tok']+.5,-21,2100,.3)
n_=C['snap'];[creak(n_-.03+i*.03,.22,-9-i*.6,50+i*11,170,(-1)**i*.7) for i in range(9)];clip('horde',n_,-14,z=1.2,fo=.6);scare(n_+.04,-8,2.4);drum(n_+.02,-7);braam(n_+.05,-10,34.6,3.)
heart(n_+1.1,-14);chords(C['end']-.2,END,-20,2,3.6,0);choir(C['end']+.8,END,-23,(38,50,53,57),.8,2.4);braam(C['go']+.7,-12,36.7,3.);growl(C['go']+1.4,1.,-19,.1);[piano(m,C['go']+1.1+i*.85,-18,.2*(-1)**i,3.8) for i,m in enumerate(ELI[:5])];z=C['go'];[tick(z+i,-20,1500,.2*(-1)**i) for i in range(int(END-z))]
finish(silent=[(C['held']+.6,b-.05),(C['iE']+.6,C['peb']-.03),(C['peb']+.3,C['tok']-.03),(C['tok']+.55,n_-.04)])
