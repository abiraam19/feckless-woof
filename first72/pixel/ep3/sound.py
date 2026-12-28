"""THE FIRST 72 HOURS, episode 3 sound: score, effects and voice, placed by word times and shot names. Built from the tested kit only."""
import os
H=os.path.dirname(os.path.abspath(__file__));exec(open(H+'/../kit/sound_kit.py').read())
END=D-.12;S=lambda n:SH[n][0];Q=lambda n:SH[n][1];CL=C['clang'];LI=S('listen');OUT=S('exit');NI=S('night')
def ring(a,db,p=0,f0=1180,d=2.6):t=tt(d);put(sum(g*np.sin(pi2*f0*k*t)*np.exp(-t*q) for k,g,q in((1,1,3.2),(1.51,.7,4.5),(2.32,.6,6),(3.17,.4,9),(4.4,.25,13)))+nz(d,1500,9000)*np.exp(-t*55),a,db,'hall',p)
def bare(a,db=-25,p=0):t=tt(.16);put(nz(.16,90,700)*np.exp(-t*26)+.4*nz(.16,900,3000)*np.exp(-t*40),a,db,'room',p)
def walkb(a,z,st_=.58,db=-25):
    i=0
    while a<z:bare(a,db,.15*(-1)**i);a+=st_;i+=1
def crackle(a,db,p=0):clack(a,db-3,1500,p);static(a,a+.28,db);d=.5;t=tt(d);put(np.sin(ph(420+900*t/d))*env(d,.02,.2)*wob(d,.2,1,24),a+.03,db-7,'hall',p)
CH=[(38,45,50,53),(34,41,50,53),(41,48,53,57),(36,43,52,55)]
def chords(a,z,db,up=0,step_=4.,s=0):
    x=a;n=s
    while x<z-.6:e=min(z,x+step_+.4);k=(x-a)/(z-a);pad(x,e,db+up*k,CH[n%4],650+900*k,.8,.9);strings(x,e,db-3+up*k,tuple(m+12 for m in CH[n%4][1:]),1.,.9,1300+500*k);x+=step_;n+=1
# ================= score: almost nothing at first, so that every small sound counts
air(0,S('front'),-30,60,420,.3,.6);dread(0,C['forty'],-21,36.7,.5,.4);swarm(.4,C['open']+.2,-27,(62,63,69),.8,.7,.3)
braam(C['forty']-.05,-15,36.7,2.6);swarm(C['forty'],C['hunt']+.1,-24,(62,63,69,70),1.,.3,.5);dread(C['forty'],C['hunt'],-20,34.6,.2,.4)
swarm(C['so'],S('water'),-30,(74,75),.5,.8,.6);x=S('water')+.1
for i,n in enumerate((69,65,62,64,65,62,57)):piano(n,x+i*.92,-21,.2*(-1)**i,3.2)
chords(S('water'),S('feet')+.3,-25,2,3.4)
x=S('feet')+.1      # she walks between them: only a low pulse
while x<S('past'):bass(26,x,-22,.3);x+=.66
dread(S('feet'),S('touch')+.2,-22,36.7,.4,.12);swarm(S('past'),S('touch')+.1,-26,(69,70,75),1.2,1.2,.05)
chords(S('front')+.1,C['slip'],-25,1,3.6,1);air(S('aisle'),CL,-33,90,300,.4,.1);swarm(S('aisle')+.8,Q('aisle')+.3,-23,(75,76,81),.4,.3,.5);metal(S('aisle')+.75,1.5,-24,430,.1,.3,.4)
piano(74,C['can']+.1,-19,0,3.5);piano(69,C['can']+.75,-21,.2,3.5)
swell(C['turned']-.6,C['turned']+.33,-19);scare(C['turned']+.34,-11,2.2);drum(C['turned']+.35,-10)
x=S('slap');i=0      # the pulse that carries the chase
while x<S('into')-.05:
    k=(x-S('slap'))/(S('into')-S('slap'));bass((26,26,26,26,22,22,24,24)[(i//4)%8],x,-19+1.5*k,.28);tick(x,-27+3*k,(1700,1350)[i%2],.35*(-1)**i)
    if i%4==0:drum(x,-14+2*k)
    x+=.42;i+=1
strings(S('speakers'),S('into'),-25,(50,57,58),1.5,.3,1500);swarm(S('pour'),S('into')+.1,-24,(62,63,69,74),1.6,.5,.2,3000)
x=S('into')+.1      # then only her heart
while x<LI+1.35:heart(x,-11 if x>S('stop') else -13);x+=.80 if x<S('stop') else .62
dread(S('into'),LI+1.3,-25,36.7,.8,.1);swarm(S('stop'),LI+1.35,-25,(69,70),.6,1.5,.03)
heart(C['exhale']+.25,-13);heart(C['exhale']+1.05,-16)
chords(OUT-.1,NI+.1,-21,2,3.,2);x=OUT+.2
for i,n in enumerate((69,65,62,64,65,62,60,62)):piano(n,x+i*.86,-19,.22*(-1)**i,3.4)
dread(C['said'],C["bridge"]+1.1,-23,36.7,.5,.5)
chords(NI,C['dark'],-21,1,3.6);choir(C['fifteen'],C['dark'],-24,(38,50,53,57),.8,.05);swarm(S('watch')+.2,C['dark'],-24,(62,63,69,70),1.,.8,.03)
BK=C['back'];pad(BK+.05,END,-19,(38,45,50,57,62),900,.25,2.2);strings(BK+.1,END,-22,(57,62,65,69),.8,2.3,1700);choir(BK+.1,END,-22,(38,50,53,57),.6,2.3)
for i,n in enumerate((69,65,62,57)):piano(n,BK+.55+i*.8,-17,.2*(-1)**i,3.6)
# ================= the film, sound by sound
wind(0,S('front'),-36);clip('horde',S('open')+.5,-31,z=S('hunt') if 0 else 5.5,fo=.8,lo=1600)
tick(.22,-22,900);creak(.35,.9,-15,30,80);clack(1.28,-13,620);creak(C['open']+.02,1.5,-9,14,46);thud(C['open']+.1,-17,.8,90,40)
suck(C['forty']-.05,.5,-17);breath(C['forty']+.9,.5,-22,True,.1);moan(C['lawn']+.3,1.2,-25,66,-.5)
a=S('twitch')+.55;creak(a-.22,.22,-9,60,180,.2);clack(a+.02,-13,500,-.2);growl(a+.1,.7,-18,-.2)
bare(S('shoes')+.2,-22);tick(S('shoes')+1.13,-22,420);tick(S('shoes')+1.3,-23,390);breath(S('shoes')+1.55,.5,-23,False,.1)
[wet(S('water')+.3+i*.55,-23-i%2*3,.3*(-1)**i) for i in range(6)];whoosh(S('street'),1.2,-25,200,1400)
walkb(S('feet')+.1,S('touch'),.58,-23);moan(S('feet')+.5,1.1,-22,72,-.6);moan(S('between')+.3,1.,-22,64,.6);growl(S('past')+.7,.9,-19,-.2);bone=S('past')+1.05;creak(bone,.5,-18,40,110,-.2)
wind(S('front')-.1,S('aisle')+.2,-25);walkb(S('front')+.3,S('allbut')+.8,.6,-22);creak(S('front')+1.5,.5,-22,120,160)
[step(S('aisle')+.95+i*.34,-24-i,.5-.25*i,False) for i in range(4)];tone(S('allbut'),1.6,120,-37)
breath(C['reach']+.2,.7,-22,False,.1);whoosh(C['fall']+.1,CL-C['fall']-.1,-26,200,900)
ring(CL,-2,.1);bang(CL,-8,.1);ring(CL+.35,-12,.2,1290,1.6);ring(CL+.56,-17,-.1,1350,1.2);ring(CL+.70,-21,.1,1400,.9)      # the can
x=CL+.82
for i in range(6):tick(x+i*.13,-24-i*1.5,1000,.1)
[creak(C['turned']-.35+.08+i*.03,.25,-13-i,50+i*12,170,(-1)**i*.6) for i in range(5)];horde(C['turned']-.2,S('slap')+.3,-27)
[thud(S('slap')+i*.16+.03*(i%3),-8-(i%2)*3,.6,150,58,'room') for i in range(8)];[clack(S('slap')+.02+i*.16,-15,900,(-1)**i*.5) for i in range(8)];clip('horde',S('slap'),-18,z=2.2,fo=.8)
[crackle(C['on']-.15+i*.19,-10-i*1.2,(-1)**i*.35) for i in range(5)];buzz(C['on']+.8,S('into'),-36,120);static(C['on']+.8,C['dont']-.1,-32)
step(S('speakers')+.2,-20);breath(S('nopower')+.5,.45,-19,False,.1);breath(S('nopower')+1.2,.45,-19,True,.1)
clip('horde',S('pour')-.6,-20,z=6.5,fo=1.2);x=S('pour')-.5;i=0
while x<S('brush'):step(x,-22-(i%3)*2,.8*((i*37%20)/10-1),False);x+=.17+.04*(i%3);i+=1
[moan(S('into')+.2+i*.95,1.,-22-(i%2)*2,62+i*5%14,(-1)**i*.7) for i in range(6) if S('into')+1.2+i*.95<S('stop')]
walkb(S('into')+.2,S('stop'),.78,-21);[run_(S('brush')+.5+i*.8,S('brush')+.75+i*.8,-23) for i in range(3)]      # sleeves brushing past
[step(S('stop')+.1+i*.45,-15-i,.3,False) for i in range(3)];growl(S('stop')+1.5,.8,-17,.2);breath(LI+.35,.75,-13,False,.3)      # he smells the air
o=C['then2'];[step(o+.2+i*.55,-17-i*1.5,.3-.3*i,False) for i in range(4)];breath(C['exhale'],1.,-14,True,.1);clip('horde',C['exhale']+.2,-26,z=1.6,fo=.8,lo=1400)
wind(OUT-.2,NI+.2,-27);thud(OUT,-16,1.6,80,36);walkb(OUT+.2,C['said'],.55,-22);static(C['your']-.35,C['your'],-19);static(C['your'],C['bridge']+.6,-36);clack(C['bridge']+.72,-17,1400);static(C['bridge']+.72,C['bridge']+.95,-19)
JM=S('jam');braam(JM,-13,34.6,2.4);clip('horde',JM+.1,-24,z=2.4,fo=.6,lo=1800);[creak(JM+.55+i*.09,.22,-19-i,60+i*14,170,(-1)**i*.6) for i in range(4)];swarm(JM+.1,NI+.1,-25,(62,63,69),.6,.5,.2)
[tick(JM+.2+i*.55,-25,1300,.5) for i in range(int((Q('night')-JM)/.55))];rf=np.random.default_rng(4);[tick(x,-29-4*rf.random(),2600+1500*rf.random(),rf.uniform(-.6,.6)) for x in rf.uniform(JM,Q('night'),34)]      # a hazard light still blinks, a wreck still burns
wind(NI-.2,END,-30);[tone(NI+.4+i*.09+j*2.1,.06,3900,-37) for j in range(3) for i in range(3)];moan(NI+2.4,1.3,-32,60,.6)
buzz(S('watch'),C['dark'],-32,120,.4,.02);thud(S('watch')+.55,-12,2.,75,30);growl(S('watch')+1.5,.8,-24,.5)
k=C['dark'];[tick(k-.33+i*.08,-19,2400,.3) for i in range(4)];clack(k,-7,800,.3);thud(k,-13,1.,90,40)
[tick(BK+i*.07,-20,2500,.3) for i in range(4)];buzz(BK,END-1.,-34,120,.05,.9);braam(BK+.02,-8,36.7,3.);thud(BK,-6,3.,85,27)
z=BK+.7;[tick(z+i,-19,1500,.2*(-1)**i) for i in range(int(END-z))]
finish(silent=[(S('touch')+.1,S('touch')+1.25),(C['fall']+.1,CL-.02),(LI+1.4,C['then2']-.12),(k+.18,BK-.03)])
