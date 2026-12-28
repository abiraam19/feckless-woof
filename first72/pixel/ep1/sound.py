"""THE FIRST 72 HOURS, episode 1 sound: score, effects and voice, synthesised and placed by word times and shot names."""
import os
H=os.path.dirname(os.path.abspath(__file__));exec(open(H+'/../kit/sound_kit.py').read())
END=D-.12;S=lambda n:SH[n][0];Q=lambda n:SH[n][1];died=W('a','died')
# ================= score, in A minor. Music 1: the ward. Music 2: getting ready. Music 3: the lawn. Music 4: the ending.
dread(0,died+.35,-19,41.2,.3,.3);air(0,END,-30,60,420,.4,.5)
dread(C['up']-.1,C['none']+.2,-20,41.2,.2,.25)
swarm(C['up'],S('back')+.5,-23,(57,58,64,65),.5,.3,.6)
CH=[(45,52,57,60),(41,48,53,57),(38,50,53,57),(40,47,52,56)]
def chords(a,z,db,up=0,step_=4.,s=0):
    x=a;n=s
    while x<z-.6:e=min(z,x+step_+.4);k=(x-a)/(z-a);pad(x,e,db+up*k,CH[n%4],650+900*k,.8,.9);strings(x,e,db-3+up*k,tuple(m+12 for m in CH[n%4][1:]),1.,.9,1300+500*k);x+=step_;n+=1
chords(S('back')+.6,S('others')+.1,-23,2);chords(S('others'),C['none']-.05,-23,4.5)
MO=(76,72,71,69,72,69,68,64);x=C['home']-.5;k=0
while x<C['many']:piano(MO[k%8],x,-21,.25*(-1)**k);x+=1.5;k+=1
x=C['lock'];i=0      # the clock starts when she locks the door
while x<C['none']-.1:tick(x,-19+2*(i%2),(1700,1350)[i%2],.35*(-1)**i);(i%2==0) and bass((33,33,29,29,26,26,28,28)[(i//4)%8],x,-19,.3);(i%4==0) and x>C['stops'] and drum(x,-16);x+=.5;i+=1
swarm(C['many']-.2,C['none'],-22,(64,65,71,72),2.,1.6,.03,3000)
h_=C['hale'];dread(h_-.1,C['on'],-20,36.7,1.2,.03);strings(S('lawn'),C['on']-.02,-23,(50,57,58),2.,.03,1300);swarm(S('hale'),C['on']-.02,-24,(69,70,75),1.2,1.6,.02)
x=C['reach']-.4;i=0
while x<C['then']+.8:heart(x,-11+min(3,i*.5));x+=max(.52,.8-.05*i);i+=1
dread(C['dont'],C['four'],-25,32.7,1.2,.4);x=C['that']
while x<C['any']:heart(x,-14);x+=.62
f_=C['four'];chords(f_-.3,f_+4.3,-21,1.5);pad(f_+4,END,-20,(33,45,52,57,64),900,1.,2.2);strings(f_+4,END,-23,(57,64,69,72),1.2,2.4,1700);choir(C['sixty']-.2,END,-22,(45,52,57,60),.8,2.4);dread(f_-.2,END,-20,41.2,.4,2.)
for i,m in enumerate((76,72,71,69,64,69)):piano(m,C['sixty']+.1+i*.85,-18,.2*(-1)**i,3.5)
# ================= the film, sound by sound
rain(S('drive')-.05,S('others')+.05,-19,1);rain(S('sleep')-.05,S('lock'),-20,1);rain(S('lock'),S('tub'),-27);rain(S('siren'),C['none']-.02,-25,1);rain(S('window')-.35,S('lawn'),-25);rain(S('lawn'),S('reach'),-18,1);rain(S('reach'),C['on'],-27);rain(S('rise')-.05,END,-20,1,1.6)
braam(.03,-12,28,2.);thud(.02,-8,1.8);tone(.12,1.0,980,-24);[tone(.12+i*.5,.07,1250,-19) for i in range(2)];tone(1.16,died-.95,980,-23);buzz(0,died+.3,-34,120)
s_=C['sit'];suck(s_-.05,.42,-14);scare(s_,-6,2.4);thud(s_,-5,2.4,90,28);[clack(s_+.05+i*.11,-15,500+i*120,(-1)**i*.4) for i in range(3)];creak(s_,.5,-13,30,90);moan(C['up']+.1,1.3,-15,78)
a=S('dead');growl(a+.1,.9,-17);metal(a,1.6,-20,466)
a=S('nurse');[breath(a+.05+i*.5,.42,-16,bool(i%2),.1) for i in range(5) if a+i*.5<S('back')+.4];metal(a+.02,.7,-15,880);clack(a+.04,-10,1500)
a=S('back');[step(a+.1+i*.36,-15,-.2-i*.05,False) for i in range(max(2,int((S('drive')-a-.8)/.36)))];g=C['home']-1.55;bang(g,-13,.1,'room',.6);engine(g+.2,C['home']+.5,-17);whoosh(S('drive')+.1,1.1,-18,200,1800,.2)
a=S('others');[(tone(a+.12+i*.16,.3,980-i*12,-22),clack(a+.12+i*.16,-23,700,(-1)**i*.6)) for i in range(10)]
for n in('bed0','bed1','bed2','eyes'):a=S(n);suck(a+(.1 if n=='eyes' else .24),.09 if n=='eyes' else .2,-20);thud(a+(.12 if n=='eyes' else .25),-11,.9,90,38);tine(64,a+.27,-20);swarm(a+.2,Q(n),-22,(76,77),.2,.05,.1)
breath(S('eyes')+.8,.7,-19)
a=C['lock']+.12;clack(a,-6,900,.2);clack(a+.12,-8,500,.2);thud(a,-15,.3,140,60)
for n,db,f in(('tub',-15,.8),('sink',-16,1.3),('pots',-18,1.6)):whoosh(S(n)-.12,.26,-15);run_(S(n),Q(n),db,f)
a=S('pots');[(tine(70+i*3%11,a+.1+i*(Q('pots')-a)/7,-18,0,(-1)**i*.4),clack(a+.1+i*(Q('pots')-a)/7,-14,900+i*90,(-1)**i*.4)) for i in range(7)]
a=S('full');wst=W('b','water',30);run_(a,wst-.05,-18,.8);creak(wst-.1,.45,-13,30,12);[tine(90-i*2,wst+.4+i*.55,-15) for i in range(3)];swell(a-1.3,a,-18)
n_=C['none'];siren(S('siren')+.1,n_-.05,-17);[siren(C['many']-.2+i*.16,n_-.03*(i%3)-.02,-21,(-1)**i*.75,i+1) for i in range(7)];bang(C['many']+.7,-16,.6,'hall',.7);swell(C['many'],n_-.08,-13);thud(n_-.02,-7,3.,75,26);[clack(n_+.05+i*.075,-25,280,(-1)**i*.5,'hall') for i in range(9)]
a=S('window');tine(57,a,-15);thunder(C['not']-.05,-10,.3);thunder(h_+.05,-16)
[step(C['reach']+.05+i*.42,-17,-.3,True) for i in range(3)];[wet(C['reach']+.25+i*.5,-14+i*1.5,.3) for i in range(5) if C['reach']+.25+i*.5<S('orbit')+.9];a=S('orbit');whoosh(a+.1,1.3,-15,200,1500);moan(a+.5,1.2,-17,72,.5)
o=C['on'];static(o,o+.55,-6);clack(o,-6,1300);tune_(o+.1,1.3,-16);static(o+.5,LN['r']['a']+.1,-24);buzz(o,LN['e']['a']-.3,-33,120);whoosh(o-.02,.3,-13,900,7000);thud(C['plug']+.25,-9,2.2,70,30);tine(52,C['plug']+.28,-19)
r=LN['r'];static(r['a']-.15,r['a']+.08,-13);static(r['a'],r['b']+.1,-31);static(C['dont']-.18,C['dont']-.02,-15);static(C['that']-.2,C['that']-.03,-15)
a=S('mara');breath(a+.1,.6,-19,False)
a=S('handle');creak(a+.15,.8,-9,18,60);clack(a+.95,-8,700);[clack(a+1.05+i*.13,-11,850,.1) for i in range(4) if a+1.05+i*.13<S('glass')]
a=S('glass');suck(a-.02,.4,-12);thunder(a,-6);scare(a,-9,2.);bang(a+.05,-8);growl(a+.2,1.2,-13)
z=C['sixty'];thud(z,-6,3.,85,27);braam(z,-9,28,3.);horde(S('rise')+.3,END-1.6,-24);thunder(z+3.2,-16,-.4);[wet(S('rise')+1+i*.7,-24,(-1)**i*.6) for i in range(5)]
[tick(z+i,-17,1500,.2*(-1)**i) for i in range(1,int(END-z-1))]
finish(silent=[(died+.6,W('a','at',5)-.12),(n_+.75,h_-.42)])
