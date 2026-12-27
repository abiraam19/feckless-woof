# ===== The Lighthouse Keeper's Rules: a foghorn, a door, and something that answers =====
cH2=T('h2')-.15;out=W('h1',6)+.05;cA=E('h2')+1.9;kn0=W('h2',4)+.32;cA2=T('a2')-.15;cB=T('b1')-.25;cC=T('c1')-.25;cC2=T('c2')-.2;cD=T('d1')-.25;cD2=T('d2')-.2;cD3=T('d3')-.2;cE=T('e1')-.3
off=W('e1',10)-.02;cF=T('f1')-.3;sto=W('e1',4)-.3;L1=T('e1')+.55;L2=sto+1.0;L3=off+1.55;cF2=T('f2')-.25;cX=T('x1')-.35;cG=T('g1')-.35;cG2=T('g2')-.25;cK=T('k1')-.25;kn=E('f1')+.5
cK2=T('k2')-.25;cK3=T('k3')-.2;mt=W('k2',3)+.05;lit=W('k3',5)+.05;cSee=W('k3',6)-.02;cM=T('m1')-.3;cN=T('n1')-.3;cN2=T('n2')-.2;bl=E('n3')+.02;cZ=T('z1')-.45;cZ2=T('z2')-.2;end=D
def sea(a,z,db,rate=.35):air(a,z,db-4,70,600,.1,.04,rate,.25);air(a,z,db-8,900,5500,.1,.04,rate*1.3,.1)
def wind(a,z,db,h=430,fi=.4,fo=.05):
    d=z-a;c=uniform_filter1d(wob(d,0,1,1.2),SR//2);n=rg.normal(size=len(tt(d)));y=sum(np.exp(-((c-q)*4)**2)*flt(n,'band',[h*r*.92,h*r*1.08]) for q,r in((.1,.7),(.37,1),(.63,1.32),(.9,1.7)));put(y*(.3+c)*env(d,min(fi,d/2),fo),a,db,'hall',.2)
def horn(at,db,m=33,d=2.4):t=tt(d);put(flt(np.tanh(1.5*sum(np.sin(k*ph(mh(m)*(1-.03*np.exp(-t*9)-.02*(t/d)**4)))/k**.8 for k in range(1,13))),'low',520)*env(d,.12,.7),at,db,'hall',-.3)
def growl(at,d,db,h0,h1,bus='hall'):      # the thing: the foghorn's note, made by a throat
    t=tt(d);u=t/d;f=(h0+(h1-h0)*u)*(1+.09*uniform_filter1d(wob(d,-1,1,24),900));p=ph(f);x=np.tanh(4*sum(np.sin(k*p+k*k*.3)/k**.7 for k in range(1,18)))*(.5+.5*np.sin(ph(23+9*u)))+.7*nz(d,80,2200)*uniform_filter1d(wob(d,0,1,30),500);v=1+.35*np.sin(np.pi*u);y=sum(g*flt(x,'band',[c*.75,c*1.3]) for c,g in((95,1.4),(260,1.2),(610,.9),(1250,.5),(2500,.25)))
    put(y*env(d,d*.18,d*.5),at,db,bus)
def thunder(at,db,d=3.4,near=True):
    t=tt(d);y=st(lambda:nz(d,28,260,1)*uniform_filter1d(wob(d,.2,1,9),2500)*np.exp(-t*1.1))
    put(y,at,db,'hall')
    if near:put(st(lambda:np.tanh(3*nz(.6,150,6000)*np.exp(-tt(.6)*13))),at,db-1,'hall')
def drip(at,db,p):t=tt(.25);put(np.sin(ph(1150+700*np.exp(-t*55)+500*t))*np.exp(-t*30),at,db,'hall',p)
def gear(a,z,db):
    for i,x in enumerate(np.arange(a,z-.05,.78)):clack(x,db,330 if i%2 else 390,.25)
# hook: a horn, a click, the dark, three knocks
sea(0,out,-35);horn(.0,-23,33,1.9);swell(.9,out,-14,40,2);clack(out,-13,380,0,'hall');thud(out+.02,-12,1.4);cut(out+.85 if out+.85<cH2 else cH2-.05,cH2)
air(cH2,kn0,-42,45,220);swell(cH2,kn0-.06,-20,37,2.5);cut(kn0-.06,kn0)
for i in range(3):bang(kn0+i*.42,-6+i*.5,0)
thud(kn0+.84,-11,1.3,90,30);cut(cA-.35,cA)
# left on the rock
sea(cA,cA2,-31);wind(cA,cA2,-34);horn(cA+.05,-26);dread(cA+1,cB,-35,42,3);air(cA2,cB,-40,45,260);wind(cA2,cB,-37,330)
for i in range(4):clack(W('a2',5)+i*.25,-19+i,760,.2);
swell(E('a2')-.7,cB-.02,-16,39,2);cut(cB-.02,cB+.03)
# the easy weeks
sea(cB,cC,-30,.5);gear(cB,cC,-32);wind(W('b1',4),cC,-33);horn(E('b1')-1.0,-31,33,1.8);swell(E('b1')-.8,cC-.03,-16,40,2);cut(cC-.03,cC+.05)
# ninety-nine stairs: count them
air(cC,cD,-42,45,240);n=26
for i in range(n):x=cC+(cC2-cC)*(i+.5)/n;step(x,-25 if i%2 else -27,.2*(-1)**i)
hu=W('c2',5)-.05
for i in range(8):
    x=cC2+(hu-cC2)*(i+.5)/7.2
    if x<hu-.05:step(x,-24,.2*(-1)**i)
swell(cC2,hu-.05,-19,39,2);x=E('c2')+.25;step(x,-12,-.6);thud(x,-13,1.5,80,31);creak(x+.45,.65,-20,10,34,-.6);swell(E('c2')+.4,cD-.03,-13,38,2.4);swarm(hu+.1,cD-.03,-21,(57,58,63.5),1.5,1.4,.01,2400,1.6);cut(cD-.03,cD+.06)
# do not look at the water
sea(cD,cD2,-35);gear(cD+.2,cD2,-33);wind(cD,cD2,-37);dread(cD+.5,cD2-.05,-29,40,2);swell(E('d1')-.6,cD2-.04,-16,40,2);cut(cD2-.04,cD3-.7)      # "I looked." in silence
sea(cD3-.7,cE,-35,.25);growl(E('d2')+.55,1.5,-24,52,41);dread(cD3,cE-.04,-26,39,2);x=W('d3',4)
for i in range(7):whoosh(x+i*.62,.7,-27+i*.8,200,2200,np.sin(i*1.4)*.8)
growl(x+.9,2.2,-24,41,55);swarm(x,cE-.04,-19,(62,63,68.5),2,3,.01,2600,1.8);swell(x+.5,cE-.04,-12,38,2.2);cut(cE-.04,cE)
# the storm
sea(cE,off+1.1,-24,1.2);wind(cE,off+1.6,-25,560,.1);air(cE,off+1.6,-31,2500,8500,.1,.1,3,.7);thunder(cE,-11,2.6);thunder(L1+.06,-13,2.6);thunder(L2+.06,-10,2.8)
swell(cE+.6,off-.02,-12,40,1.8);swarm(cE+1,off-.02,-18,(56,57,62.5,69),3,2.4,.008,3000,1.6);clack(off,-10,340,0,'hall');thud(off,-9,1.6,120,28);t=tt(1.7);put(flt(sum(np.sin(k*ph(150*np.exp(-t*1.6)))/k for k in range(1,9)),'low',900)*env(1.7,.01,1.3),off+.05,-17,'hall')
thunder(L3+.15,-15,1.9,False);cut(cF-.75,cF-.02)
# the door. wait for it
air(cF,cK,-44,45,200)
for x,p in((cF+.12,-.5),(E('f1')+.18,.4),(cX+.05,-.3),(E('x1')+.55,.5),(cG2+.08,-.6)):drip(x,-27,p)
for i in range(3):bang(kn+i*.95 if kn+i*.95<cF2-.35 else kn+i*.8,-4+i*.5,.0)
dread(cF2,cX-.05,-31,37,1.5);swell(E('f2')-.1,cX-.03,-19,36,2);cut(cX-.03,cX+.1)
breath(E('x1')+.2,1.15,-23,True,.2,.6);dread(cX,cG,-32,35,1)
swell(cG,cG2+.05,-18,38,2);swarm(cG2-.4,cK-.32,-18,(69,70,75.5),3,2,.008,3600,2);swell(E('g2')-.8,cK-.32,-10,39,2);[heart(x,-22+i) for i,x in enumerate(np.arange(cG+.4,cK-.7,.85))];creak(E('g2')+.15,1.1,-15,14,60);cut(cK-.32,cK+.02)
# run
for x,d in((cK+.02,-8),(cK+.5,-9),(cK+.92,-8)):bang(x,d)
r=W('k1',5)-.1;[step(x,-20,.1) for x in np.arange(cK+.1,r,.23)];bA,cc=W('k1',7),W('k1',9)
for a,z,m_ in((r,bA,12),(bA,cc,3),(cc,cK2-.1,5)):
    for i in range(m_):step(a+(z-a)*(i+.5)/m_,-17,.25*(-1)**i)
for i,x in enumerate(np.arange(r+.3,cK2-.4,.55)):bang(x,-19+i*.7,-.4,'hall')     # it is on the stairs too
[heart(x,-17) for x in np.arange(cK+.2,cK2-.3,.46)];swell(cK,cK2-.07,-12,41,1.6);swarm(cK+.3,cK2-.07,-15,(57,58,63,64,69.5),6,4,.008,3800,1.5);growl(cK2-1.7,1.6,-15,48,70);cut(cK2-.07,cK2+.02)
# the match
air(cK2,cK3,-43,45,220);breath(cK2+.03,.8,-27,False);t=tt(.24);put(nz(.24,2000,9000)*env(.24,.02,.04)*(.6+.4*np.sin(pi2*70*t)),mt-.24,-19,'room',.2);t=tt(1.);put(nz(1.,300,5200)*(np.exp(-t*4.5)*env(1.,.03,.4)),mt,-16,'room',.1)
air(mt+.3,cSee-.04,-37,500,3000,.3,.02,6,.4);[tick(mt+.2+U(0,1.3),U(-36,-29),U(2000,5000),U(-.3,.3)) for _ in range(9)];breath(E('k2')+.3,.9,-29,True)
z=cSee+.72;q=cSee-.04;swell(cK3,q,-12,38,2.2);swarm(cK3,q,-15,(62,63,68,69,74.5),3,3,.008,4200,2);whoosh(lit-.05,.9,-16,80,1500);cut(q,z+.06)      # the beam comes on. nothing. then you see it
# it sees you
h=z+.06;scare(h,1,3.4,(56,57,62,63,68,69,75,81));growl(h+.25,3.0,-9,66,34);sea(h,cM+3,-28,1.);air(h,cN-.3,-34,2500,8500,.1,.05,3,.7);thunder(h+1.7,-15,3)
dread(cM-.5,cN-.4,-25,37,1);swell(E('m1')-.6,T('m2')-.05,-16,37,2);growl(E('m2')+.05,2.2,-14,55,31);swell(E('m2')-.4,cN-.35,-10,37,2);cut(cN-.35,cN+.05)
# forty years later
sea(cN,bl,-34);gear(cN+.3,bl,-32);horn(cN+.15,-28);growl(E('n1')-.25,1.5,-31,55,44);dread(cN2,bl,-33,41,3);wind(cN2,bl,-36);swell(T('n3')+.6,bl,-14,40,2.4);clack(bl-.03,-11,380,0,'hall');cut(bl+.06,bl+1.45,True)
for i in range(3):bang(bl+1.5+i*.70,-4+i*.5,.0);thud(bl+1.5+i*.70,-15,1.1,80,30)
air(bl+3.1,cZ2,-44,45,200);drip(E('z1')+.2,-27,.4);breath(E('z1')+.25,.7,-25,True,-.2,.6)
dread(cZ2,end-.8,-27,38,.8);growl(cZ2+1.0,1.8,-20,40,58);swell(cZ2,end-.80,-10,39,2);swarm(cZ2+.8,end-.8,-17,(62,63,68.5),4,2,.008,3600,2);cut(end-.8,end-.76);scare(end-.76,0,.9);cut(end-.22,end+1)
