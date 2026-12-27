# ===== The Model Maker =====
cPull=W('h1',4);cA=E('h2')+1.75;cB=T('b1')-.2;cB3=T('b3')-.15;hit=W('b3',5)+.02;cC=T('c1')-.2;cC2=T('c2')-.12;cD=T('d1')-.25;cLk=W('d1',9)-.15;cD2=T('d2')-.15;cE=T('e1')-.25
cE2=T('e2')-.15;cE3=T('e3');cE4=T('e4')-.15;cF=T('f1')-.2;cF2=T('f2')-.2;cF3=T('f3')-.2;cG=T('g1')-.25;cK=T('k1')-.25;cK2=T('k2')-.2;cK3=T('k3')-.15;lf=E('k3')+.45;cM=T('m1')-.35;cOut=E('m1')+.55;cZ=T('z1')-.3;mv=W('z2',3)-.1;end=D
# music-box waltz in A minor: innocent, then sour
WZ=[(0,76),(1,72),(2,69),(3,77),(4,74),(5,69),(6,76),(7,72),(8,71),(9,69),(12,81),(13,76),(14,72),(15,79),(16,77),(17,74),(18,76),(19,72),(20,68),(21,69)]
bt=.42;K=lambda n,s=0:[x for x in WZ if s<=x[0]<n]
def waltz(t0,t1,g,sour=0.,bass=True,b=bt):
    for r in range(9):
        for q,m in WZ:
            a=t0+(q+24*r)*b
            if a<t1-.05:mus.add(box(m,2.2,sour*rg.uniform(-1,1)),a,g,.3*(-1)**q)
        if bass:
            for i,rt in enumerate((45,50,45,45,45,43,52,45)):
                a=t0+(i*3+24*r)*b
                if a<t1-.05:
                    mus.add(marimba(rt),a,g*1.3,-.2)
                    for z in(1,2):
                        if a+z*b<t1-.05:mus.add(marimba(rt+(12 if z==1 else 19)-0),a+z*b,g*.45,.25)
# hook: sunny town, then the reveal that it is a model
bed(amb,0,cPull,1800,6500,.022);waltz(.05,cPull,.17,0,False);fx.add(nz(.5,300,3500)*np.sin(np.pi*tt(.5)/.5)**2,cPull-.2,.5);mus.add(drone(33,cA-cPull,.4,.3),cPull,.30);bed(amb,cPull,cA,60,260,.05)
roll=W('h2',3)-.1
for i in range(7):fx.add(click(1800,6000,150),T('h2')+.05+i*.11,.10,.2)
t=tt(.5);fx.add(nz(.5,900,4200)*env(.5,.02,.3),roll,.22,.2)
for i,g in((0,1),(.16,.6),(.27,.35)):dry.add(click(700,4500,90,.15)+.6*marimba(88,.15),roll+.82+i,.55*g,.25)
mus.add(bow(81,1.6,1.2,.1,2500),cA-1.75,.06);dry.add(boom(1.4),cA-.62,.55);SIL.append((cA-.09,cA))
# Walter at work
waltz(cA+.05,cB3-.9,.15,.0015);bed(amb,cA,cB,70,300,.045)
for k,i in enumerate((0,2,4)):a=W('a2',i)-.1+.38;fx.add(click(900,5000,110,.12)+.7*marimba((76,79,84)[k],.12),a,.62,(-.3,.3,0)[k]);fx.add(nz(.35,500,2500)*np.sin(np.pi*tt(.35)/.35)**2,a+.22,.20)
mus.add(bow(57,cB3-cB,.8,.5,500),cB,.13);mus.add(bow(63,cB3-T('b2')+.2,1,.3,600),T('b2')-.3,.11);mus.gate(cB3-.55,cB3+.0,.25,.01)
# Tuesday: the real street
bed(amb,cB3,cC,120,900,.075,.8,.6,.05,.5)
for a,h in((.3,4200),(.42,4700),(1.0,3900),(1.12,4300)):fx.add(sn(h,tt(.09))*env(.09,.02,.05),cB3+a,.05,.5)
t=tt(hit-cB3);c=hit-cB3;fx.add(flt(sum(np.sin(2*np.pi*np.cumsum(52*(1+.5*t/c))/SR*k)/k for k in range(1,12)),'low',900)*(t/c)**2,cB3,.15)
t=tt(.55);fx.add((sn(1,np.cumsum(980+140*np.sin(2*np.pi*31*t))/SR)+.7*sn(1,np.cumsum(1430+90*np.sin(2*np.pi*23*t))/SR)+nz(.55,900,4000))*env(.55,.30,.06),hit-.55,.085)
t=tt(1.6);dry.add(np.tanh(2.2*(nz(1.6,90,5500)*np.exp(-t*11)+.9*sn(62,t)*np.exp(-t*8))),hit,.85);[dry.add(sn(rg.uniform(2200,6200),tt(.3))*np.exp(-tt(.3)*22),hit+.08+rg.uniform(0,.7),.07,rg.uniform(-.7,.7)) for _ in range(22)]
fx.add(nz(cC-hit-.5,2500,8000)*env(cC-hit-.5,.3,.5),hit+.5,.05);t=tt(1.3);fx.add(sn(2900,t)*.3*np.exp(-t*2),hit+.45,.10);mus.add(drone(34,cC-hit+.4,.1,.8),hit,.42)
# bakery
mus.add(drone(33,cD-cC,1,1),cC,.40);mus.add(bow(60,cC2-cC,1,.6,700),cC,.10);mus.add(bow(63,cD-cC2,.6,.8,900),cC2,.12);mus.add(bow(66,cD-cC2-.5,1.2,.8,900),cC2+.5,.09);bed(amb,cC,cC2,300,2200,.018)
bed(amb,cC2,cD,120,1400,.12,3,.4,.15,.6);[fx.add(click(900,8000,rg.uniform(80,260),.06),rg.uniform(cC2,cD-.1),rg.uniform(.08,.42),rg.uniform(-.7,.7)) for _ in range(110)];fx.add(nz(.9,80,900)*env(.9,.05,.7),cC2,.8)
# he tries to fix it
for a in np.arange(cD,cD2,.5):fx.add(tock(2100 if int(round((a-cD)/.5))%2 else 1700),a,.20,-.35)
mus.add(bow(45,cE-cD,.8,.5,420),cD,.20);seq(mus,[(q,m-12) for q,m in K(14)],cD,.5,.085,box,b=.004)
fx.add(click(600,3000,60,.15),W('d1',6)+.32,.3,.2);[fx.add(nz(.16,1800,6000)*np.sin(np.pi*tt(.16)/.16),W('d1',8)+.05+i*.2,.14,.3) for i in range(3)]
b=W('d1',10)+.2;t=tt(.45);dry.add(np.tanh(1.8*(nz(.45,200,5200)*np.exp(-t*38)+.8*sn(205,t)*np.exp(-t*30)+.4*sn(1310,t)*np.exp(-t*24))),b,.50,-.2);dry.add(click(1500,7000,120,.12),b-.16,.25,-.2)
i=0
while cD2+i/3.1<cE-.1:
    a=cD2+i/3.1;fx.add(nz(.2,700,5000)*np.sin(np.pi*tt(.2)/.2)**2,a-.06,.30,(-1)**i*.5);fx.add(marimba((69,72,68,75,66,71)[i%6],.4),a+.02,.14,(-1)**i*.4);i+=1
mus.add(riser(cE-cD2,150,2500),cD2,.14)
# three oh seven
bed(amb,cE,cE2,60,240,.05);mus.add(drone(33,cE3-cE-2.2,1,.2),cE,.30)
for a in np.arange(cE+.1,cE2,1.):fx.add(tock(1500),a,.28,.3);fx.add(tock(1150),a+.5,.20,.3)
cc=E('e1')+.12;dry.add(click(400,3000,40,.2)+.8*marimba(57,.2),cc+.55,.55,.2)
off=W('e2',4)-.1
for i in range(12):a=off+i*.95/12;t=tt(.12);dry.add(nz(.12,250,5200)*np.exp(-t*75)+.7*sn(150-5*i,t)*np.exp(-t*50),a,.42,(-1)**i*.5)
t=tt(1.3);dry.add(sum(np.sin(2*np.pi*np.cumsum(118*np.exp(-t*.9))/SR*k)/k for k in(1,2,3,5))*env(1.3,.02,1.0),off+.95,.16)
q0=max(off+1.6,E('e2')+.12);SIL.append((q0,cE3-.03))   # total dark, total silence
for i in range(9):a=cE3-.02+rg.uniform(0,.55);t=tt(.07);fx.add(np.sign(sn(120,t))*env(.07,.005,.03)+click(2000,8000,60,.07),a,.12,rg.uniform(-.5,.5))
t=tt(cG-cE3);fx.add((sn(120,t)+.5*sn(240,t)+.3*sn(360,t))*env(cG-cE3,.3,.3),cE3,.022);mus.add(drone(29,cF-cE3,1.5,.5,420),cE3,.45);mus.add(bow(77,cF-cE4,2.5,.4,2600,.012),cE4,.045);mus.add(bow(78,cF-cE4,2.8,.4,2600,.010),cE4,.045)
for i in(5,6,7):a=W('e4',i)-.08;dry.add(boom(1.3,80,36,4),a,.42);dry.add(bow((62,63,66)[i-5],.9,.01,.7,1800),a,.10)
# he blinks
for j,a in enumerate((cF,cF2,cF3)):
    d=.55;fx.add(riser(d,300,5000)*1.2,a-d,.30);dry.add(boom(1.8,120,34,3),a,.55+.1*j);dry.add(nz(.25,100,2500)*np.exp(-tt(.25)*22),a,.4)
for a,z,g in((cF,cF2,.8),(cF2,cF3,.95),(cF3,cG,1.1)):mus.add(drone(29+0*(a>cF),z-a+.2,.3,.3,500),a,.40*g)
mus.add(bow(74,cG-cF2,1.5,.2,2200,.012),cF2,.04);mus.add(bow(75,cG-cF3,.8,.2,2600,.012),cF3,.06)
for a in np.arange(cF+.7,cG,.95):fx.add(heart(),a,.55)
# the window
bed(amb,cG,cK,60,220,.055);seq(mus,[(q,m-12) for q,m in K(12)],cG+.1,.62,.09,box,b=.006);mus.add(drone(33,cK-cG-2.2,2,1),cG,.26)
rv=W('g3',2)-.1;mus.add(bow(83,E('g3')+2.2-rv,1.5,.05,4000,.004),rv,.045);mus.add(bow(84,E('g3')+2.2-rv,1.9,.05,4000,.004),rv,.045);mus.add(riser(E('g3')+2.2-rv,120,3000),rv,.16)
for a in np.arange(rv,E('g3')+2.1,.86):fx.add(heart(),a,.62)
s1=E('g3')+2.2;SIL.append((s1,cK+.04))
# the stairs
bed(amb,cK,cK3,60,200,.045,.5,.5,.05)
dry.add(creak(1.15,58,92),E('k1')+.10,.62,-.55);dry.add(creak(.55,80,66),E('k1')+1.28,.48,-.45);fx.add(knock(.35),E('k1')+1.15,.8,-.5)
for a in np.arange(cK2+.05,cK3,1.0):fx.add(heart(),a,.60)
fx.add(nz(1.5,350,1500)*np.sin(np.pi*tt(1.5)/1.5)**2,E('k2')+.05,.24,.35)   # a breath that is not his
mus.add(drone(28,cM-cK3-.45,.8,.05,520),cK3,.45);mus.add(riser(cM-.45-cK3,120,5200),cK3,.42)
dry.add(creak(1.4,40,75,1.2),lf+.15,.55);t=tt(1.1);dry.add(np.tanh(2*nz(1.1,60,1600)*np.exp(-t*4))+.6*sn(47,t)*np.exp(-t*4),lf+.5,.65)
for i in range(16):fx.add(click(400,3500,70,.1),lf+.5+rg.uniform(0,1.4),.3,rg.uniform(-.7,.7))
for i,m in enumerate((57,60,63,66,69,72)):mus.add(bow(m,cM-.45-lf,(cM-.5-lf)*.9,.04,3000,.012),lf,.055)
SIL.append((cM-.42,cM+.12))
# something looked back
mus.add(drone(26,cOut-cM,.4,.2,260),cM+.1,.38)
h=E('m1')+.12;dry.add(boom(3.6,130,27,1.1),h,1.0);dry.add(braam(26,3.6),h,.42);dry.add(bow(74,2.4,.02,2.0,3200),h,.07);dry.add(bow(75,2.4,.02,2.0,3200),h,.07);dry.add(bow(80,2.4,.02,2.0,3200),h,.05)
mus.add(drone(26,cZ-.75-cOut,.4,.05,420),cOut,.45)
t=tt(3.0);y=np.sin(2*np.pi*np.cumsum(41+5*np.sin(2*np.pi*.6*t))/SR);dry.add(flt(np.tanh(3*y)*(.6+.4*np.sin(2*np.pi*17*t)),'low',420)*env(3,1,1.4),cOut+.2,.32)
for i in range(6):fx.add(np.sign(sn(120,tt(.05)))*env(.05,.004,.02),cZ-1.30+i*.09,.16)
dry.add(click(500,5000,60,.15)+.7*marimba(64,.15),cZ-.75,.75);SIL.append((cZ-.62,cZ+.0))
# your turn
bed(amb,cZ,end-.32,1800,6500,.016);waltz(cZ+.05,mv-.05,.15,.004,True,.40);dry.add(boom(1.6,110,36,3),mv,.55)
seq(mus,[(q,m-1) for q,m in K(9)],mv+.35,.5,.09,box,b=.014);mus.add(drone(27,end-mv,.3,.05,420),mv,.32)
a=end-1.15;fx.add(riser(.5,300,6000),a-.5,.35);dry.add(boom(1.2,140,30,2.4),a,.95);dry.add(braam(29,1.0,3800)*env(1.0,.01,.1),a,.36);SIL.append((end-.30,end+1))
