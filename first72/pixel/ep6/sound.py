"""THE FIRST 72 HOURS, episode 6 sound. A stadium that holds its breath, one door handle, then feet on stairs. Tested kit only."""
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
# ================= two in the afternoon: the light moves
wind(0,S('sneak'),-26);braam(.05,-12,34.6,3.);clip('horde',0,-25,z=C['then'],fo=.5,lo=900);dread(0,C['then'],-21,36.7,.5,.4);drum(.05,-11)
clack(C['then']+.1,-13,2600,-.3);tone(C['then']+.1,.05,1560,-26);whoosh(C['then']+.2,.9,-17,300,1800,-.2);[piano(m,C['then']+.15+i*.3,-17,.1,4) for i,m in enumerate((69,65,62))]
n_=C['and'];[creak(n_+i*.04,.24,-12-i*.6,50+i*11,170,(-1)**i*.7) for i in range(8)];[slip(n_+.8+i*.33,-19-(i%3),((i*37)%20)/10-1) for i in range(7)];swell(C['then']+.4,n_+.1,-19)
feet(S('sneak'),Q('sneak'),.3,-21);breath(S('sneak')+.3,.35,-20,True);pulse(S('sneak')-.1,C['three']+.3,-20,.4)
braam(S('front')+.05,-12,36.7,3.2);feet(S('front'),S('front')+1.6,.27,-22);siren(S('front')+.4,Q('front'),-40)
# three hundred people, no sound: the whole mix opens and goes soft
wind(S('field'),S('kids'),-31);choir(S('field')-.1,C['rules']+.1,-24,(38,45,50,57),.9,.9);strings(S('field'),C['rules'],-25,(50,57,62),.9,.6,1500);feet(S('field'),Q('field')-.2,.62,-25)
[clack(x-.05,-17-i,240,.1*(-1)**i) for i,x in enumerate((C['shoes'],C['shoes']+1.35,C['light']))];dread(C['rules']+.3,C['eli'],-26,36.7,.4,.3)
clack(C['forh']-.3,-16,2400,.1);eli(S('eli')+.2,-17,.62,5);feet(S('meet'),C['m']-.95,.26,-17);[breath(S('meet')+.2+i*.5,.3,-19,bool(i%2)) for i in range(4)];thud(C['m']-.9,-15,.3,130,60,'room');swell(S('meet'),C['m']-.85,-19)
chords(C['m']-.9,C['kids']+.1,-22,1,3.2,1);creak(S('sleeve')+.35,.18,-21,300,700);tick(S('sleeve')+.5,-24,900)
# when they were kids
chords(C['kids']-.1,C['gate']-.1,-20,0,3.4,2);[(piano(m,C['flash']+i*.52,-14,.15,4),clack(C['flash']+i*.52,-20,2600)) for i,m in enumerate((69,65,62))];[(thud(C['knock']+.1+i*.3,-12,.22,190,120,'room'),clack(C['knock']+.1+i*.3,-17,700)) for i in range(3)];[piano(m,C['im']+i*.4,-18,0,4) for i,m in enumerate((62,64,57))]
# ================= one simple handle
drum(C['gate']-.1,-14);dread(C['gate'],C['night'],-22,34.6,.5,.4);clip('horde',S('push'),-19,z=Q('push')-S('push')+.3,fo=.4,lo=1200);[thud(S('push')+.1+i*.42,-13-(i%2),.3,95,45,'room') for i in range(5)];growl(S('push')+.4,.9,-19,.2);[creak(S('palm')+.25+i*.75,.3,-15,220,520,.2) for i in range(3)];moan(S('palm')+.6,1.,-22,58)
braam(S('ash')+.02,-14,34.6,3.4);wind(S('ash'),C['hE']+.4,-29);chords(S('ash')+.1,C['watch'],-24,-2,4.,0);[breath(S('asleep')+.3+i*.9,.7,-27,bool(i%2),.4*(-1)**i) for i in range(4)];piano(57,C['exc'],-18,0,4)
[tick(C['it2']-.2+i*1.,-25,1200) for i in range(2)]
# it moved
lever_(C['d1'],-9);piano(33,C['d1']+.35,-12,0,5);heart(C['d1']+.75,-14);heart(C['d1']+1.5,-13)
dread(S('moved'),C['r'],-21,34.6,.5,.2);lever_(C['gE']+.5,-10);lever_(C['gE']+1.35,-8);swarm(C['d1']+.9,S('hale')+.05,-22,(62,63,69,74),1.,.3,.1);braam(S('hale')+.02,-11,34.6,3.);growl(S('hale')+.5,.9,-19,.2);creak(S('hale')+.35,.4,-14,40,120)
crackle(C['r']-.35,-11,-.4);static(C['r']-.1,C['rE']+.5,-32);drum(C['r']-.35,-13);[heart(C['r']+.8+i*.85,-20) for i in range(int((C['she']-C['r'])/.85))]
strings(C['r']+.5,C['she'],-25,(38,50,53),.7,.5,1300)
# one hand over every mouth
drum(C['woke'],-13);feet(S('choice')+.3,C['oneh'],.6,-25);pulse(C['oneh'],C['girl']-.1,-21,.5,up=3);strings(C['oneh'],C['girl'],-24,(50,57,58,62),.8,.3,1500,0,2);breath(S('wake')+.65,.45,-15,True,.2);thud(S('wake')+.35,-22,.1,300,200,'room')
[bare(S('rows')+i*.13,-24-(i*7%4),((i*37)%20)/12-.8) for i in range(int((C['girl']-S('rows'))/.13))];[lever_(S('rows')+.8+i*1.5,-15+i,.1) for i in range(int((C['girl']-S('rows')-.8)/1.5))];tick(S('two')+.05,-17,1500)
heart(C['girl']+.3,-16);breath(C['eyes']-.1,.4,-16,True,.2)
scream(C['scream'],-9);b=C['burst'];lever_(b-.05,-10);clack(b+.3,-3,300);thud(b+.32,-5,.7,80,35,'room');drum(b+.32,-5);scare(b+.34,-8,2.2);braam(b+.36,-9,34.6,3.2);herd(b+.35,S('tunnel')+.2,-14)
# ================= the run
pulse(C['ran']-.2,C['ah'],-17,.31,up=2);strings(C['ran'],C['kE'],-22,(50,57,58,62),.6,.2,2000,0,1);feet(S('hand')+.55,C['slam'],.26,-17);[breath(x,.26,-18,bool(i%2),.1) for i,x in enumerate(np.arange(S('hand')+.4,C['ah'],.52))];growl(S('flee')+.2,.9,-18,.4)
herd(S('tunnel')+.2,S('door')+.5,-22);braam(S('tunnel'),-13,36.7,2.6);choir(S('conc'),S('door'),-28,(38,50,53,57),.7,.8);[moan(S('conc')+.4+i*.8,.9,-24,56+i*4,(-1)**i*.7) for i in range(3)]
z=S('door')+.72;clack(z,-8,260);thud(z,-10,.6,90,38,'room');[thud(z+.3+i*.27,-17-i%2,.25,100,50,'room') for i in range(3)];lever_(S('lever')+.2,-12);swell(S('lever')+.1,S('well')+.02,-19)
clack(S('well')+.05,-5,300);thud(S('well')+.06,-7,.5,85,40,'room');scare(S('well')+.05,-13,1.4);herd(S('well')+.1,C['wait']+.6,-18);feet(S('well'),C['wait']+.3,.2,-16);pulse(S('well'),C['wait']-.1,-15,.29)
clip('horde',S('exit')+.4,-30,z=C['only']-S('exit'),fo=1,lo=700);dread(C['qE'],C['lE'],-23,34.6,.5,.4);[slip(C['qE']+.5+i*.5,-19,.2*(-1)**i) for i in range(5)];lever_(C['qE']+.95,-10);heart(C['qE']+1.5,-14);breath(C['notq']+.5,.3,-18,True)
z=S('down');pulse(z-.1,C['bang']-.2,-14,.28,up=2);feet(z,S('fingers')+.2,.21,-16);herd(z,C['bang']-.05,-17);braam(z,-11,36.7,3.);strings(z,C['bang'],-21,(50,57,58,63),.6,.2,2100,0,3);[breath(x,.25,-18,bool(i%2),.1) for i,x in enumerate(np.arange(z+.2,S('fingers'),.5))]
creak(S('under')+.45,.7,-9,60,300,.1);run_(S('under')+.1,S('under')+.9,-17);clack(S('fingers')+.35,-7,500);[creak(S('fingers')+.45+i*.12,.16,-12,300+i*60,700,.3*(-1)**i) for i in range(5)];growl(S('fingers')+.4,.8,-14,.1)
b=C['bang'];clack(b,-2,210);thud(b,-4,.9,75,30,'room');drum(b,-5);squelch(b+.01,.2,-16)
# ================= then it was quiet
[breath(b+1.5+i*.72,.5,-20-i*.6,bool(i%2),.15*(-1)**i) for i in range(4)];[tick(b+1.4+i*1.7,-26,2100,.4*(-1)**i) for i in range(5)];air(b+.8,C['torn'],-34,60,300,.6,.6)
piano(57,C['torn']-.2,-19,0,5);eli(C['under']-.1,-17,.8,7);strings(C['torn'],C['oE'],-26,(38,50,53),1.,.8,1200);drum(C['bite']-.35,-12);braam(C['bite']+.5,-13,34.6,3.4);heart(C['bite']+.9,-15);heart(C['oE']+.6,-16)
chords(C['end']-.2,C['go']+2.,-21,1,3.4,1);T=C['go']+2.2;[tick(C['go']+i,-20,1500,.2*(-1)**i) for i in range(int(END-C['go']))]
lever_(T,-9);heart(T+.7,-13);lever_(T+1.,-6);braam(T+1.35,-9,34.6,3.4);drum(T+1.35,-7);swarm(T+1.3,END-.4,-22,(62,63,69,74),1.6,.3,.6);growl(T+1.7,1.1,-17,.1);dread(T+1.2,END,-20,34.6,.5,.9);[thud(T+2.3+i*.55,-14-i,.3,95,45,'room') for i in range(4)]
finish(silent=[(C['hE']+.45,C['d1']-.04),(C['scr']-.02,C['scr']+.02),(C['qE']+.12,C['qE']+.45),(b+.7,b+1.45),(C['go']+1.3,T-.04)])
