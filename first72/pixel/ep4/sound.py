"""THE FIRST 72 HOURS, episode 4 sound. Rain covers everything, then it stops. Tested kit only."""
import os
H=os.path.dirname(os.path.abspath(__file__));exec(open(H+'/../kit/sound_kit.py').read())
END=D-.12;S=lambda n:SH[n][0];Q=lambda n:SH[n][1];DRY=C['dry'];TU=C['turn'];SP=C['splash'];AC=C['act'];HA=S('empty')
def bare(a,db=-25,p=0):t=tt(.16);put(nz(.16,90,700)*np.exp(-t*26)+.5*nz(.16,900,3500)*np.exp(-t*34),a,db,'room',p)
def walkb(a,z,st_=.58,db=-25):
    i=0
    while a<z:bare(a,db,.15*(-1)**i);a+=st_;i+=1
def crackle(a,db,p=0):clack(a,db-3,1500,p);static(a,a+.28,db);d=.5;t=tt(d);put(np.sin(ph(420+900*t/d))*env(d,.02,.2)*wob(d,.2,1,24),a+.03,db-7,'hall',p)
CH=[(38,45,50,53),(34,41,50,53),(41,48,53,57),(36,43,52,55)]
def chords(a,z,db,up=0,step_=4.,s=0):
    x=a;n=s
    while x<z-.6:e=min(z,x+step_+.4);k=(x-a)/(z-a);pad(x,e,db+up*k,CH[n%4],650+900*k,.8,.9);strings(x,e,db-3+up*k,tuple(m+12 for m in CH[n%4][1:]),1.,.9,1300+500*k);x+=step_;n+=1
ELI=(69,65,62,64,65,62,57)
def eli(a,db,st_=.86,n=7):[piano(m,a+i*st_,db,.2*(-1)**i,3.4) for i,m in enumerate(ELI[:n])]
# ================= rain: loud outside, gone in a few seconds
rain(0,S('press'),-17,1,.4);rain(S('press')-.3,C['away'],-19,1,.5);rain(C['away']-.4,DRY-.5,-23,1,.5);rain(DRY-.8,DRY+.25,-30,1,.25)
for f,g in((C['went']+.25,-9),(C['inr']+.25,-7),(C['hund']+.15,-11),(C['have']-.5,-13)):thunder(f+.12,g,.3)
# ================= score
braam(.05,-11,36.7,3.);dread(0,C['loud'],-20,36.7,.4,.4);x=C['bare']
while x<C['loud']-.2:bass(26,x,-20,.3);x+=.62
chords(C['loud']-.1,C['four'],-25,2,3.4);swarm(S('pass')-.2,Q('pass'),-25,(69,70,75),1.,.8,.3)
x=C['four'];i=0      # she walks: a pulse that grows
while x<C['have']-.4:bass((26,26,22,24)[(i//4)%4],x,-19,.28);(i%4==0)and drum(x,-15);tick(x,-28,(1700,1350)[i%2],.3*(-1)**i);x+=.42;i+=1
braam(C['hund']-.1,-13,34.6,2.4);strings(C['four'],C['have'],-24,(50,57,58),1.2,.3,1500)
dread(C['have']-.2,C['half']-.1,-22,38.9,.3,.4);swarm(C['until'],C['half']-.1,-26,(62,63,69),1.,.6,.4)
chords(C['half']-.2,C['press'],-23,1,3.4,1);eli(C['saw']+.1,-20,.9)
chords(C['press']-.1,DRY,-24,0,3.2,2);eli(C['msg']+.2,-23,.8,6)
dread(C['voice'],TU,-26,36.7,.8,.03);heart(C['voice']+.3,-15);heart(C['voice']+1.2,-14);heart(C['voice']+2.0,-12)
scare(TU+.02,-8,2.4);drum(TU+.02,-7);braam(TU+.05,-11,34.6,2.6)
x=C['so']-.1;i=0
while x<S('fall')-.05:bass((26,26,24,22)[i%4],x,-18,.26);drum(x,-13) if i%2==0 else tick(x,-24,1500);x+=.36;i+=1
swell(C['threw']-.4,C['threw']+.15,-15);piano(69,SP+.5,-17,0,4.);piano(65,SP+1.2,-19,.2,4.)
strings(C['foll'],C['all']-.5,-22,(38,50,57,58,62),1.2,.4,1700,0,1);swarm(C['oneby']-.1,C['all']-.4,-23,(62,63,69,74),1.2,.6,.3);x=C['foll'];i=0
while x<C['all']-.6:drum(x,-15+i*.25);bass(26,x+.02,-19,.4);x+=.62;i+=1
air(HA,C['beh'],-32,60,380,.3,.5);heart(C['but'],-15);heart(C['but']+1.2,-14);braam(C['hale']-.1,-14,36.7,2.4);dread(C['hale'],C['look']+.2,-23,36.7,.5,.1)
swarm(C['look']+.3,AC+.02,-22,(69,70,75),1.6,.5,.02);scare(AC+.02,-10,2.);drum(AC,-9)
chords(C['beh']-.2,END,-20,2,3.6,0);choir(C['dark']+1.7,END,-23,(38,50,53,57),.8,2.2);braam(C['four8']+2.4,-11,36.7,3.)
[piano(m,L[0]['b']*0+C['four8']+.9+i*.85,-18,.2*(-1)**i,3.8) for i,m in enumerate(ELI[:5])] if isinstance(globals().get('L'),list) else eli(C['four8']+.9,-18,.85,5)
# ================= sound by sound
walkb(.1,S('entry'),.6,-21);walkb(S('pass'),Q('pass'),.6,-23);walkb(S('through'),C['have'],.6,-22);siren(S('entry'),Q('entry'),-38)
clip('horde',S('loud'),-25,z=4,fo=.8,lo=1500);creak(S('hunt')+.72,.2,-10,60,180,.2);clack(S('hunt')+.92,-14,500);growl(S('hunt')+1.,.7,-18,.1);growl(S('pass')+.7,.9,-18,-.3);breath(S('pass')+.4,.5,-21,False,.2)
clip('horde',S('four'),-21,z=5.5,fo=1);[moan(S('hund')+i*.7,1.,-21,60+i*7,(-1)**i*.6) for i in range(3)]
[crackle(C['have']-.32+i*.07,-13-i*.9,(-1)**i*.5) for i in range(8)];static(C['have'],C['half']-.4,-33);clack(C['half']-.42,-15,1400);[tick(C['four']+i*.55,-27,1300,.5) for i in range(int((C['half']-C['four'])/.55))]
wind(S('half')-.1,Q('half'),-24);walkb(S('pack'),C['elis']-.4,.55,-22);run_(S('elis')+.2,S('elis')+.7,-22);breath(S('elis')+.8,.6,-21,True,.1)
tone(C['his']+.3,.08,1320,-24);tone(C['one'],.09,880,-22);tone(C['one']+.16,.12,660,-22);tick(C['press']+.35,-17,2200);tone(C['press']+.4,.07,1500,-23);static(C['msg']-.1,C['m_e'] if 'm_e' in C else DRY,-38)
clip('horde',S('lead'),-18,z=2.6,fo=.5);[step(S('lead')+i*.3,-19,.1*(-1)**i,False) for i in range(6)]
r_=np.random.default_rng(8)      # after the rain: single drops, nothing else
for x in r_.uniform(DRY+.4,TU-.2,12):tick(x,-29-5*r_.random(),2300+1800*r_.random(),r_.uniform(-.7,.7))
[creak(TU-.02+i*.03,.25,-12-i,50+i*12,170,(-1)**i*.6) for i in range(6)];clip('horde',TU+.1,-15,z=C['so']-TU+1.5,fo=.8)
whoosh(C['threw']+.05,.6,-13,400,3500,.3);breath(C['threw']-.2,.35,-15,True)
clip('splash_a',SP-.12,-13,p=.2,fo=1.2);thud(SP,-13,1.6,80,34);tune_(SP+.15,.5,-24)
clip('horde',C['foll']-.1,-13,z=7.5,fo=1.2);x=C['foll'];i=0
while x<C['all']-.7:step(x,-18-(i%3)*2,.8*((i*37%20)/10-1),i%2==0);x+=.13+.05*(i%3);i+=1
[thud(C['foll']+.4+i*.7,-15,.6,130,55,'room') for i in range(5)];[clip('splash_a' if i%2 else 'splash_b',C['over2']+.35+i*.55,-20-i,p=.4,fo=.8,lo=2600) for i in range(4)]
breath(HA+.6,.8,-17,True,.1);wind(HA,END,-33);[tick(x,-31,2600,.4) for x in np.arange(HA+.3,C['hale'],.8)]
step(S('hale')+.1,-19,.2,False);creak(AC-.1,.4,-10,40,110,.3);bare(AC+.1,-20);growl(AC+.5,.9,-15,.3)
[(thud(C['dark']+i*.21,-13-i%2*2,1.1,95-i*4,38),clack(C['dark']+i*.21,-17,600-i*30,(-1)**i*.5)) for i in range(9)];d=1.9;t=tt(d);put(np.sin(ph(118-80*(t/d)**1.4))*env(d,.1,.5)+.4*np.sin(ph(236-160*(t/d)**1.4))*env(d,.1,.5),C['dark'],-19,'hall')
step(C['four8']+2.45,-13,.1,False);step(C['four8']+3.1,-12,.1,False);z=C['four8']+.9;[tick(z+i,-20,1500,.2*(-1)**i) for i in range(int(END-z))]
finish(silent=[(DRY+.25,C['rain']-.05),(C['stopE']+.35,C['voice']-.1),(TU-.55,TU-.01),(HA-.02,C['all']-.08)])
