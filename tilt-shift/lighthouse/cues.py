# ===== The Lighthouse Keeper's Rules =====
cH2=T('h2')-.15;out=W('h1',6)+.05;cA=E('h2')+1.9;kn0=W('h2',4)+.32;cA2=T('a2')-.15;cB=T('b1')-.25;cC=T('c1')-.25;cC2=T('c2')-.2;cD=T('d1')-.25;cD2=T('d2')-.2;cD3=T('d3')-.2;cE=T('e1')-.3
off=W('e1',10)-.02;cF=T('f1')-.3;sto=W('e1',4)-.3;L1=T('e1')+.55;L2=sto+1.0;L3=off+1.55;cF2=T('f2')-.25;cX=T('x1')-.35;cG=T('g1')-.35;cG2=T('g2')-.25;cK=T('k1')-.25;kn=E('f1')+.5
cK2=T('k2')-.25;cK3=T('k3')-.2;mt=W('k2',3)+.05;lit=W('k3',5)+.05;cSee=W('k3',6)-.02;cM=T('m1')-.3;cM2=T('m2')-.15;cN=T('n1')-.3;cN2=T('n2')-.2;cN3=T('n3')-.25;bl=E('n3')+.02;cZ=T('z1')-.45;cZ2=T('z2')-.2;end=D
def sea(a,z,g,rough=1,fi=.05,fo=.05,muf=0):
    bed(amb,a,z,60,700 if not muf else 220,.075*g*(2.2 if muf else 1),.22*rough,.25,fi,fo)
    if not muf:bed(amb,a,z,900,6500,.030*g,.28*rough,.08,fi,fo)
def wind(a,z,g,h=520,fi=.3,fo=.2):
    d=z-a
    if d<.1:return
    c=uniform_filter1d(slow(d,.55,1.6,1.1),SR//2);n=rg.normal(size=int(d*SR));lo=flt(n,'band',[h*.55,h*.8],2);hi=flt(n,'band',[h*1.1,h*1.6],2);w=np.clip((c-.6)/.9,0,1);amb.add((lo*(1-w)+hi*w)*c*env(d,min(fi,d/2),min(fo,d/2)),a,.13*g,.1)
def horn(a,g,d=2.6,m=33):t=tt(d);y=sum(np.sin(2*np.pi*mh(m)*k*t+.2*k)/k**.8 for k in range(1,12));fx.add(flt(np.tanh(y),'low',560)*env(d,.25,.9),a,g,-.2)
def gear(a,z,g,p=.62):  # the slow clockwork that turns the lamp
    for i,q in enumerate(np.arange(a,z-.05,p)):fx.add(marimba(40 if i%2 else 43,.2)*.5+click(500,2600,70,.2),q,g,.25)
def cello(notes,t0,b,g,cut=1100):
    for q,d,m in notes:mus.add(bow(m,d*b+.35,.22,.4,cut),t0+q*b,g,-.15)
# hook: rule one, broken in three seconds
sea(0,cH2,1);gear(.05,out,.32);mus.add(drone(38,cH2,.3,.2,420),0,.32);mus.add(bow(62,out,.6,.05,1500),0,.09);mus.add(bow(65,out,1.,.05,1500),0,.08)
t=tt(.6);dry.add(sum(np.sin(2*np.pi*np.cumsum(150*np.exp(-t*3.5))/SR*k)/k for k in(1,2,3,4))*env(.6,.01,.4),out+.12,.30);[fx.add(click(900,7000,90,.07),out+rg.uniform(0,.45),.4,rg.uniform(-.4,.4)) for _ in range(7)]
sea(cH2,cA,.5,1,.05,.05,1);mus.add(drone(26,kn0-cH2,.6,.05,300),cH2,.35)
for i in range(3):dry.add(knock(),kn0+i*.42,.85,0)
dry.add(boom(1.6,90,32,2.6),kn0+.84,.35);SIL.append((cA-.10,cA))
# left on the rock
sea(cA,cA2,1.1);wind(cA,cA2,.6);horn(cA+.15,.13);[fx.add((lambda t:np.sin(2*np.pi*np.cumsum(1250+350*np.sin(np.pi*t/.32))/SR)*env(.32,.04,.12))(tt(.32)),cA+1.0+i*.42,.055,.6) for i in range(4)]
TH=[(0,3,50),(3,1,53),(4,3,57),(7,1,55),(8,2,53),(10,2,52),(12,4,50)];cello(TH,cA+.1,.62,.19);mus.add(drone(38,cC-cA,1,.4,300),cA,.24)
wind(cA2,cB,.35,380);sea(cA2,cB,.5,1,.05,.05,1);
for i,k in enumerate((0,.24,.48,.72)):fx.add(marimba(84,.1)*.4+click(700,4500,110,.1),W('a2',5)+k,.36,.2)
# the easy weeks: brisk, almost merry
sea(cB,cC,1.2,2.2);gear(cB,cC,.24,.31);seq(mus,[(i,(62,65,69,65,62,65,70,65,62,64,69,64,61,64,69,73,74)[i%17]) for i in range(int((cC-cB)/.31))],cB,.31,.12,marimba);wind(W('b1',4),cC,.7)
[fx.add(nz(.9,300,5000)*np.sin(np.pi*tt(.9)/.9)**2,W('b1',5)-.2+i*1.7,.45,(-1)**i*.5) for i in range(3)]
# ninety-nine stairs
def step(a,g,p=0,wood=1):t=tt(.22);fx.add((sn(118,t)*np.exp(-t*34)+.5*sn(247,t)*np.exp(-t*50))+.6*nz(.22,250,2600)*np.exp(-t*60),a,g,p)
sea(cC,cD,.35,1,.05,.3,1);n=26
for i in range(n):step(cC+(cC2-cC)*(i+.5)/n,.42 if i%2 else .34,.2*(-1)**i)
hu=W('c2',5)-.05
for i in range(8):step(cC2+(hu-cC2)*(i+.5)/7.2,.42,.2*(-1)**i) if cC2+(hu-cC2)*(i+.5)/7.2<hu-.05 else None
mus.add(drone(38,cC2-cC,.6,.3,300),cC,.26);mus.add(bow(74,hu-cC,2,.1,2500,.004),cC,.028)
dry.add(boom(2.4,100,30,1.8),E('c2')+.05,.60);mus.add(drone(27,cD-hu,.8,.6,360),hu,.42);[mus.add(bow(m,cD-hu-.1,.9,.4,2400,.012),hu+.1,.05) for m in(69,70,75)]
fx.add(flt(nz(1.4,120,900),'low',700)*np.sin(np.pi*tt(1.4)/1.4)**2,E('c2')+.35,.40,-.2)
# never look at the water
sea(cD,cE,.8);wind(cD,cD3,.35);gear(cD,cD2,.22);mus.add(drone(33,cD3-cD,1,.4,340),cD,.32);mus.add(bow(69,cD2-cD,1.2,.3,1500,.004),cD,.05);mus.gate(cD2-.02,cD3-.35,.15,.3,.25)
def whale(d,h0,h1,g=1):t=tt(d);u=t/d;h=h0+(h1-h0)*np.sin(np.pi*u)+4*np.sin(2*np.pi*3*t);p=np.cumsum(h)/SR;return flt(np.tanh(2*sum(np.sin(2*np.pi*p*k)/k for k in(1,2,3,4,5))),'low',480)*env(d,d*.35,d*.45)*g
fx.add(whale(3.2,44,78),W('d3',4)-.1,.40,.4);fx.add(whale(2.4,58,40),E('d3')-.6,.42,-.4);mus.add(drone(28,cE-cD3,1.5,.4,420),cD3,.46);mus.add(bow(70,cE-cD3-1,2,.3,2200,.012),cD3+1,.05);mus.add(bow(71,cE-cD3-1,2.4,.3,2200,.012),cD3+1,.05)
for i in range(9):fx.add(nz(.7,250,2600)*np.sin(np.pi*tt(.7)/.7)**2,cD3+.3+i*.68,.16,np.sin(i*1.3)*.8)
# storm
sea(cE,cF-.15,2.6,3);wind(cE,cF-.15,2.0,640,.1);bed(amb,cE,cF-.15,2200,9000,.085,2,.7,.1,.05);[dry.add(thunder(3.6,n_),a+.06,g) for a,n_,g in((L1,1,.50),(L2,1,.55))];gear(cE,off,.34,.45)
mus.add(drone(26,off-cE,.5,.05,520),cE,.48);mus.add(riser(off-cE,120,4200),cE,.24)
for i,q in enumerate(np.arange(cE+.1,off-.1,.31)):mus.add(marimba(38 if i%4 else 34,.5)*1.2,q,.26,.0)
t=tt(1.8);dry.add(np.tanh(1.5*sum(np.sin(2*np.pi*np.cumsum(165*np.exp(-t*1.9))/SR*k)/k for k in range(1,7)))*env(1.8,.01,1.2),off+.05,.42);dry.add(click(300,4000,45,.25),off,.6);dry.add(thunder(1.9,.5),L3+.15,.34)
# silence, water dripping
q1=cF-.30
bed(amb,cF,cK,60,190,.040,.4,.4,1.2,.05)
def drip(a,g,p):t=tt(.35);dry.add(np.sin(2*np.pi*np.cumsum(900+900*np.exp(-t*40)+260*t)/SR)*np.exp(-t*26),a,g,p)
SIL.append((q1,cF-.02))
for a,p in((cF+.15,-.5),(cF2+.35,.4),(cX+.05,-.3),(E('x1')+.45,.5),(cG2+.1,-.6),(E('g2')+.55,.3),(E('g2')+1.15,-.3)):drip(a,.16,p)
for i in range(3):dry.add(knock(),kn+i*.68,.95);dry.add(boom(1.0,70,34,5),kn+i*.68,.22)
mus.add(drone(26,cX-cF2,1.2,.4,240),cF2,.30);mus.add(drone(25,cG-cX,.6,.9,280),cX,.32)
mus.add(bow(81,cG-cX,1.2,.6,3500,.004),cX,.022);mus.add(bow(82,cG-cX,1.4,.6,3500,.004),cX,.022)
cello([(0,2,50),(2,2,49),(4,3,46)],cG,.85,.13,700)
for a in np.arange(cG+.3,cK-.2,.98):fx.add(heart(),a,.5)
bed(fx,E('g2')-.3,cK,300,2400,.10,3,.3,.7,.1);SIL.append((cK-.10,cK-.01))
# the run
r=W('k1',5)-.1
for a in np.arange(cK+.05,r,.21):step(a,.55)
for i in range(6):dry.add(knock(.8),W('k1',4)+.25+i*.16,.55) if W('k1',4)+.25+i*.16<r+.9 else None
bA,cc_=W('k1',7),W('k1',9)
for a,z,s in((r,bA,31),(bA,cc_,3),(cc_,cK2,4)):
    m_=max(2,int(s*.7*1.15) if s>10 else s);[step(a+(z-a)*(i+.5)/m_,.55 if s>10 else .75,.25*(-1)**i) for i in range(m_)]
mus.add(riser(cK2-cK-.1,140,5200),cK,.40);mus.add(drone(29,cK2-cK-.1,.3,.03,520),cK,.42)
for i,q in enumerate(np.arange(cK+.05,cK2-.15,.21)):mus.add(marimba(41+(i//8)%5,.35)*1.3,q,.24)
for i,m in enumerate((62,63,68,69)):mus.add(bow(m,cK2-r-.1,2.5,.03,2600,.012),r,.05)
# the match
SIL.append((cK2-.08,cK2+.03));fx.add(nz(.9,500,2200)*np.sin(np.pi*tt(.9)/.9)**2,cK2+.05,.10)
t=tt(.28);dry.add(nz(.28,1800,9000)*env(.28,.02,.05)*(.6+.4*np.sin(2*np.pi*60*t)),mt-.26,.40,.2);t=tt(1.0);dry.add(nz(1.0,250,5000)*np.exp(-t*5)*env(1.0,.03,.4),mt,.60,.1);bed(fx,mt+.3,cSee,500,3200,.035,5,.4,.2,.1);[fx.add(click(1500,8000,200,.05),mt+.2+rg.uniform(0,1.3),.14,rg.uniform(-.2,.4)) for _ in range(12)]
wind(cK2,cK3,.5,420);mus.add(bow(74,cSee-cK3,1.5,.1,2200,.004),cK3,.05);mus.add(riser(cSee-.05-cK3,200,5200),cK3,.30);sea(cK3,cSee,1.0,2)
t=tt(1.1);dry.add(nz(1.1,60,1400)*np.exp(-t*4)+sn(1,np.cumsum(60+70*t/1.1)/SR)*env(1.1,.05,.5)*.6,lit,.65)
# it sees you
sea(cSee,cN,2.2,3,.05,.8);wind(cSee,cN,1.5,600,.05,.8);bed(amb,cSee,cN,2200,9000,.060,2,.7,.1,.8)
h=cSee+.78;dry.add(braam(26,4.2,3200),h,.62);dry.add(boom(4,140,26,.9),h,1.0);[dry.add(bow(m,3.4,.03,2.6,3000,.012),h,.06) for m in(62,68,69,74,75)]
def roar(d,h0,h1):
    t=tt(d);u=t/d;p=np.cumsum((h0+(h1-h0)*u)*(1+.05*np.sin(2*np.pi*6.5*t)))/SR;y=np.tanh(3*sum(np.sin(2*np.pi*p*k+k)/k for k in range(1,16)))*(.55+.45*np.sin(2*np.pi*27*t+3*np.sin(2*np.pi*2*t)));y=y+.8*nz(d,80,1600);return sum(g*flt(y,'band',[c*.7,c*1.4]) for c,g in((110,1.6),(330,1.),(720,.7),(1500,.3)))*env(d,.35,d*.5)
dry.add(roar(3.0,66,38),cSee+1.55,.62);dry.add(thunder(3,1),cSee+1.80,.30)
mus.add(drone(26,cN-cSee-1,.5,1.2,460),cSee+1,.42);[mus.add(bow(m,d,.5,.6,1300),a,.16) for a,d,m in((cM,cM2-cM,38),(cM,cM2-cM,45),(cM2,cN-cM2-.4,36),(cM2,cN-cM2-.4,43),(cM2,cN-cM2-.4,51))]
fx.add(whale(3.0,62,30),cN-3.1,.55,-.4)
# forty years ago
sea(cN,bl,.75,1,1.0);wind(cN,bl,.25,420,1);gear(cN,bl,.24);horn(cN+.4,.07);cello([(0,2,50),(2,1,53),(3,3,57),(6,1,58),(7,1,57),(8,2,53),(10,2,55),(12,2,52),(14,3,50)],cN+.05,.66,.20)
mus.add(bow(38,bl-cN,1.5,.05,500),cN,.16);mus.add(bow(65,cN3-cN2+.4,1,.5,1600),cN2,.05);mus.add(bow(69,bl-cN3,1.2,.05,1800),cN3,.06)
# mid-sentence
dry.add(click(300,4000,60,.12),bl-.02,.5);SIL.append((bl+.05,bl+2.05))
for i in range(3):dry.add(knock(),bl+2.15+i*.72,1.0);dry.add(boom(1.1,70,32,4),bl+2.15+i*.72,.30)
bed(amb,bl+2.1,cZ2,60,190,.045,.4,.5,.6,.1);mus.add(drone(26,cZ2-cZ+.5,1,.3,280),cZ-.4,.36);drip(E('z1')+.35,.14,.4)
sea(cZ2,end-.3,1.0);wind(cZ2,end-.3,.6);mus.add(drone(26,end-cZ2-.3,.5,.03,460),cZ2,.42);fx.add(roar(2.0,44,34),cZ2+.9,.30);mus.add(riser(end-.5-cZ2,150,4200),cZ2,.24)
dry.add(boom(1.0,130,28,2.6),end-.75,.8);dry.add(braam(26,.6,3600)*env(.6,.01,.1),end-.75,.34);SIL.append((end-.28,end+1))
