# ===== The Model Maker: a silent basement, a clock, and a broken music box =====
cA=E('h2')+1.75;roll=W('h2',3)-.1;cB=T('b1')-.2;cB2=T('b2')-.2;cB3=T('b3')-.15;hit=W('b3',5)+.02;cC=T('c1')-.2;cC2=T('c2')-.12;cD=T('d1')-.25;cD2=T('d2')-.15;cE=T('e1')-.25;cE2=T('e2')-.15;cE3=T('e3');cE4=T('e4')-.15
cF=T('f1')-.2;cF2=T('f2')-.2;cF3=T('f3')-.2;cG=T('g1')-.25;cK=T('k1')-.25;lf=E('k3')+.45;cM=T('m1')-.35;cZ=T('z1')-.3;mv=W('z2',3)-.1;end=D
def basement(a,z,db=-41):air(a,z,db,45,260);buzz(a,z,db-5,100,.2)
def clock(a,z,db,b=1.):
    for i,x in enumerate(np.arange(a,z-.04,b)):tick(x,db,2050 if i%2 else 1650,-.4)
# hook: a music box, then a car that moves by itself
air(0,2.4,-40,300,5000);[tine(m,x,-25,.003*(-1)**i,.3) for i,(x,m) in enumerate(((.05,76),(.62,72),(1.19,69),(1.90,68)))]
swell(1.5,3.0,-17,41);cut(2.99,3.03);basement(3.03,cA);creak(roll,.8,-24,30,85,.2,'room');whoosh(roll,.8,-32,800,4500,.2);[clack(roll+.82+x,d,950,.2) for x,d in((0,-17),(.17,-23),(.29,-28))]
suck(cA-.62,.9,-17);thud(cA-.62,-9,1.6);metal(cA-.62,1.6,-24,410,-.05,.01);cut(cA-.07,cA)
# Walter alone with his town
basement(cA,cB3);clock(cA+.25,cB3-1.2,-33)
for i in(0,2,4):clack(W('a2',i)+.28,-23,620+90*i,(-.3,.3,0)[i//2])
swell(E('a2')-.6,cB+.02,-19,38,1.6);thud(cB+.02,-14,1.6);dread(cB,cB3-.1,-31,44,2)
swarm(cB2-.6,cB3-.03,-25,(56,57,62.5),.8,1.5,.01,1500,1.4);swell(E('b2')-.5,cB3-.03,-13,41,2);cut(cB3-.03,cB3+.05)
# Tuesday, the real street
air(cB3+.05,hit,-36,150,1500);c=hit-cB3-.1;t=tt(c);put(flt(sum(np.sin(k*ph(46*(1+.7*(t/c)**2)))/k for k in range(1,14)),'low',800)*(t/c)**2.5,cB3+.1,-24,'dry')
t=tt(.6);put((np.sin(ph(1010+170*np.sin(pi2*33*t)-260*t))+.7*np.sin(ph(1490+110*np.sin(pi2*27*t)-300*t))+.8*nz(.6,900,4200))*env(.6,.35,.03),hit-.6,-26,'room')
thud(hit,-5,1.6,170,36);t=tt(1.1);put(st(lambda:np.tanh(4*nz(1.1,120,5200)*np.exp(-t*13)))+modes(1.1,(143,227,391,655,1040,1710,2630),7,.004)[:,None]*.35,hit,-6,'room')
for _ in range(26):x=U(0,1);tick(hit+.1+x,-27-9*x,U(2400,6200),U(-.8,.8))
z=cC-.45;t=tt(z-hit-.5);put(flt(sum(np.sign(np.sin(pi2*h*t)) for h in(392,494)),'low',1400)*env(z-hit-.5,.02,.01),hit+.5,-31,'hall',.4)   # the horn that never stops, until it does
dread(hit+.4,z,-27,41,1);cut(z,z+.22)
# the bakery
thud(cC,-13,1.8);basement(cC,cC2,-39);tick(E('c1')+.2,-30,2050,-.4);swell(E('c1')-.7,cC2,-15,37,2);t=tt(1.5);put(st(lambda:nz(1.5,50,900))*(np.exp(-t*2.6)*env(1.5,.05,.4))[:,None],cC2,-15,'hall')
air(cC2+.1,cD-.06,-24,90,1300,.3,.02,5,.4);[tick(U(cC2+.2,cD-.1),U(-36,-22),U(900,3800),U(-.8,.8)) for _ in range(60)];swell(E('c2')-.9,cD-.06,-13,42,2);cut(cD-.06,cD+.04)
# he tries to fix it: only small sounds
basement(cD,cD2);clock(cD+.1,cD2-.1,-32);clack(W('d1',6)+.3,-22,560,.2);[whoosh(W('d1',8)+.1+i*.22,.17,-28,1800,6500,.3) for i in range(3)]
b=W('d1',10)+.2;creak(b-.55,.4,-27,20,50,-.2,'room');bang(b,-13,-.2,'room');clack(b+.03,-14,1200,-.2)
dread(cD+2,cE-.05,-29,47,4);s=cD2+.1;g=.42
while s<cE-.1:clack(s,-29+5*(s-cD2)/(cE-cD2),U(500,1300),U(-.7,.7));s+=g*U(.7,1.2);g*=.93
swarm(cD2,cE-.05,-21,(50,56,57,62),1.5,2,.01,1700,1.6);swell(E('d2')-1.4,cE-.05,-13,40,2);cut(cE-.05,cE+.08)
# three oh seven
basement(cE,cE2+1.6,-42);[tick(x,-27,1650 if i%2 else 2050,.2) for i,x in enumerate(np.arange(cE+.15,cE2-.1,1.))];cc=E('e1')+.67;clack(cc,-13,480,.1);thud(cc,-17,1.1)
off=W('e2',4)-.1
for i in range(12):x=off+i*.95/12;clack(x,-17+i*.4,420-14*i,(-1)**i*.6,'hall');thud(x,-19+i*.5,.6,90-3*i,40)
t=tt(1.5);put(flt(sum(np.sin(k*ph(116*np.exp(-t*1.1)))/k for k in range(1,8)),'low',900)*env(1.5,.01,1.2),off+.95,-20,'hall')
q0=max(off+1.6,E('e2')+.12);cut(q0,cE3-.55);tick(cE3-.5,-30,1650,.2)      # total dark. one tick. then light
for i in range(8):buzz(cE3-.02+U(0,.5),cE3+.62,-30,120,.004,.02)
buzz(cE3+.5,cG,-41,120);tine(68,E('e3')+.25,-30,-.012,.4)
swarm(cE3+1,W('e4',5)-.1,-29,(74,75,80.5),.6,4,.01,3200,1.5);swell(cE3+.6,W('e4',5)-.1,-17,37,2.4)
for i in(5,6,7):x=W('e4',i)-.08;thud(x,-15+1.5*(i-5),1.4,95,31);metal(x,1.1,-27+2*(i-5),(380,430,520)[i-5],-.03,.01)
swell(E('e4')-.3,cF-.03,-13,41,2.2);swarm(E('e4')-.2,cF-.03,-21,(68,69,75),2,1,.008,3500,2);cut(cF-.03,cF)
# he blinks: suck, slam, nothing. three times closer
for j,(a,z) in enumerate(((cF,cF2),(cF2,cF3),(cF3,cG))):
    if j:suck(a-.03,.7,-15+j);cut(a-.03,a)
    thud(a,-11+1.5*j,1.5,135,30);metal(a,1.3,-21+2*j,(430,520,650)[j],-.05,.006);swarm(a,a+.9,-20+2*j,(63+j,64+j,70+j),-1,.005,.7,4000);air(a,z,-38,45,260);swell(a+1.0,z-.04,-17+2*j,38+2*j,2.4)
    for x in np.arange(a+.9,z-.3,.92-.12*j):heart(x,-22+2*j)
swarm(cF3+.8,cG-.05,-18,(69,70,76),2.5,1,.01,4200,2);cut(cG-.05,cG+.12)
# he looks in his own window
air(cG,cK,-41,45,260);[breath(x,1.2,-31,i%2==0,-.1) for i,x in enumerate((E('g1')-.05,E('g2')-.3))];[tine(m,x,-32,-.01,.4) for x,m in((E('g1')+.35,76),(T('g2')+1.35,72))];clock(cG+.2,T('g3'),-35)
rv=W('g3',2)-.1;s1=E('g3')+2.2;dread(E('g2')-1,s1,-27,44,2);swarm(rv,s1,-15,(57,58,63,64,69.5),2.5,2.8,.008,3000,1.8);swell(rv,s1,-11,39,2.2);[heart(x,-19+1.2*i) for i,x in enumerate(np.arange(rv+.2,s1-.3,.8))];cut(s1,cK+.03)
# the stairs: nothing but wood
air(cK,lf,-43,45,220);creak(E('k1')+.12,1.0,-16,9,38,-.6);step(E('k1')+1.15,-19,-.55);creak(E('k1')+1.42,.75,-19,16,52,-.45);step(E('k1')+2.05,-17,-.4)
breath(E('k2')+.15,1.7,-22,True,.45,.62);creak(E('k2')+.35,.5,-30,12,30,.4);[heart(E('k2')+.2+i*.9,-24) for i in range(2)]
# the roof comes off
z=cM-.42;creak(lf+.05,1.7,-12,8,46,-.1);creak(lf+1.1,1.6,-13,16,90,.3);thud(lf+.5,-13,1.4,80,34);[clack(lf+.6+U(0,2.2),U(-26,-17),U(300,1200),U(-.8,.8)) for _ in range(18)]
swell(lf,z,-11,37,2.0);swarm(lf,z,-14,(56,57,62,63,68,69,74.5),5,3,.008,4500,1.9);suck(z,1.2,-12);cut(z,cM+.18)
# something looked back
air(cM+.15,E('m1')+.1,-46,45,200);h=E('m1')+.12;scare(h,1,3.4);t=tt(2.6);put(flt(np.tanh(5*np.sin(ph(37+4*np.sin(pi2*.5*t)))*(.6+.4*np.sin(pi2*19*t))),'low',700)*env(2.6,.5,1.6),h+1.1,-17,'hall')
breath(h+2.3,1.7,-21,True,0,.55);x=cZ-.75;[buzz(x-.62+i*.1,x-.57+i*.1,-26,120,.003,.01) for i in range(5)];clack(x,-13,500);cut(x+.13,cZ+.02)
# your turn
air(cZ,mv,-42,300,4500);[tine(m,x,-29,-.006*i,.3) for i,(x,m) in enumerate(((cZ+.1,76),(E('z1')-.35,72),(T('z2')+.35,69)))]
thud(mv,-15,1.2);swell(mv+.1,end-1.17,-12,40,2);swarm(mv,end-1.17,-19,(63,64,69.5),2,1,.008,3500,2);cut(end-1.17,end-1.13);scare(end-1.13,-1,1.1);cut(end-.34,end+1)
