"""Landscapes and explainers in the metre space: 3D map (4), trestle (5), tower (7), projection-mapped plan (10), the whistle behind (11)."""
from geo import *;import places as PL
def noise(seed,n=7):r=random.Random(seed);W_=[(r.uniform(.25,1.5),r.uniform(0,6.28),r.uniform(0,6.28),r.uniform(.5,1)) for _ in range(n)];return lambda x,z:sum(a*math.sin(k*(x*math.cos(p)+z*math.sin(p))+q)/(.6+k) for k,p,q,a in W_)/2.2
# ---- 4: the 3D map. units here are miles; relief is exaggerated on purpose, as maps do
N1=noise(5);RT=[(-9,-7.5),(-6.2,-6.3),(-3.4,-4.6),(-1.6,-1.6),(.4,1.2),(2.8,3.0),(3.6,6.0),(1.6,9.0),(2.8,12.2),(6.2,15.0)]
def route(n=160):
    P=blob(RT,False);m=skia.PathMeasure(P,False);L=m.getLength();return [tuple(m.getPosTan(L*i/n)[0]) for i in range(n+1)]
RP=[(p.x() if callable(getattr(p,'x',None)) else p[0],p.y() if callable(getattr(p,'y',None)) else p[1]) for p in route()];RA=np.array(RP)
def hgt(x,z):
    d=math.sqrt(((RA-(x,z))**2).sum(1).min());r=abs(N1(x*1.1,z*1.1));h=.35+2.6*max(0,1-1.5*r)**1.6+.35*N1(x*2.3+3,z*2.3);v=min(1,d/2.0)**1.3;return max(.05,.22+h*v)
def map3d(f):
    grad(f,((0,'#0a0826'),(.45,'#1a1450'),(1,'#070518')));PL.stars(f,120,900,2);c=Cam((-4.5,17.5,-19.5),(.2,0,2.8),47,cy=1370);S=Space(f,c,sun=(-.75,.55,.25),fog=('#2a2068',24,46),line='#1a1040');n=74;X=np.linspace(-10.5,10.5,n);Z=np.linspace(-10,17,int(n*1.3));G=[[hgt(x,z) for x in X] for z in Z]
    for j in range(len(Z)-1):
        for i in range(n-1):
            a,b,q,d=G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i];m=(a+b+q+d)/4;col=mix('#2c5a5e','#4a4a8c',min(1,m/1.1)) if m<1.1 else mix('#4a4a8c','#c08ac0',min(1,(m-1.1)/1.3));S.face([(X[i],d,Z[j+1]),(X[i+1],q,Z[j+1]),(X[i+1],b,Z[j]),(X[i],a,Z[j])],col,line=False,cull=False)
            for lv in(.6,1.1,1.6,2.1):          # contour lines
                E=[((X[i],Z[j]),a),((X[i+1],Z[j]),b),((X[i+1],Z[j+1]),q),((X[i],Z[j+1]),d)];P=[]
                for (p,u),(r,v) in zip(E,E[1:]+E[:1]):
                    if (u<lv)!=(v<lv):t=(lv-u)/(v-u);P.append((p[0]+(r[0]-p[0])*t,lv+.02,p[1]+(r[1]-p[1])*t))
                if len(P)==2:S.line3(P,'#d8b0e8',.018,minw=1.4,a=.6,d=c.view(P[0])[2]-.4)
    for (xa,za),(xb,zb) in(((X[0],Z[0]),(X[-1],Z[0])),((X[0],Z[0]),(X[0],Z[-1]))):      # cut edge of the map block
        for i in range(60):u,v=i/60,(i+1)/60;p,q=(xa+(xb-xa)*u,za+(zb-za)*u),(xa+(xb-xa)*v,za+(zb-za)*v);S.face([(p[0],-.9,p[1]),(q[0],-.9,q[1]),(q[0],hgt(*q),q[1]),(p[0],hgt(*p),p[1])],mix('#3a2c6a','#241a4c',(i%2)*.3),line=False,cull=False,flat=True)
    R=[(x,hgt(x,z)+.12,z) for x,z in RP];k=86;S.line3(R,'#0a0820',.30,d=0.9);S.line3(R[:k],'#ffc04a',.14,glow=.8,d=.5);[S.line3(R[i:i+3],'#ffe2a0',.10,glow=.25,d=.5,a=.75) for i in range(k,len(R)-3,5)]
    for i in range(26):                      # the dead, following the line
        q=R[10+i];p=c.pr(q);S.add(.45,lambda p=p:(air(f,p[0],p[1],80,'#ff2a3a',.30,.6,light=.25)))
    S.draw();r=random.Random(3)
    for i in range(70):x,z=RP[10+int(r.random()*27)];x+=r.gauss(0,.22);z+=r.gauss(0,.22);p=c.pr((x,hgt(x,z)+.1,z));light(f,oval(p[0],p[1],5,5),'#ff5a4a')
    p=c.pr(R[k]);[q.drawCircle(p[0],p[1],r_,ln('#ffffff',5,a)) for q in(f.c,f.e) for r_,a in((30,.9),(54,.45))];light(f,oval(p[0],p[1],15,15),'#ffffff')
    def pin(i,s,sub,h,col,dx=0,al='c'):
        a=R[i];p=c.pr(a);q=c.pr((a[0],a[1]+h,a[2]));[z.drawLine(p[0],p[1],q[0],q[1],ln(col,6,al_)) for z,al_ in((f.c,1),(f.e,.6))];light(f,oval(p[0],p[1],11,11),col);w=max(font('bold',58).measureText(s),font('semi',42).measureText(sub))+44;x0=q[0]-w/2+dx;x0=max(60,min(W-60-w,x0));cel(f,rect(x0,q[1]-128,w,128,12),'#120d34',None,col,5);text(f,s,x0+22,q[1]-70,58,'#ffffff','l',out=None);text(f,sub,x0+22,q[1]-22,42,'#ffd98a','l',name='semi',out=None)
    pin(150,'COAL YARD','12 miles',1.3,'#5ff2ff');pin(116,'THE TOWER','a light',1.5,'#5ff2ff',-120);pin(k,'US','20 mph',1.6,'#ffffff',60);pin(58,'TRESTLE','140 ft up',2.3,'#ffc04a',-90);pin(32,'THE DEAD','never stop walking',2.0,'#ff5a4a',-120)
    text(f,'THE LAST OPEN LINE',W/2,390,98,'#ffd98a',glow='#6a4a20');text(f,'route is fictional  /  heights exaggerated',W/2,452,38,'#b8a8e0',name='semi');caption(f,[['One','line.'],['Forty-one','miles.']],0,y=2060)
# ---- 5: trestle. deck 43 m up, train 25 m long, climbers 1.75 m
def bridge(f):
    PL.stars and grad(f,((0,'#1a1246'),(.20,'#5a2a7a'),(.36,'#d2507a'),(.46,'#ff9a62'),(.52,'#ffd79a'),(1,'#5a3070')));PL.stars(f,60,500);air(f,1020,1330,520,'#fff0c0',.8,light=.5);f.c.drawCircle(1020,1330,95,pt('#fff6d8'));f.e.drawCircle(1020,1330,95,pt('#ffd890',.7));PL.cloud(f,300,600,760,'#7a4a92','#ff8a7a',2);PL.cloud(f,1020,820,900,'#a0588e','#ffb27a',5)
    ridge(f,1400,90,('#c4688e','#e89a92'),3);air(f,500,1560,700,'#ffc9a0',.5,.3);ridge(f,1560,110,('#8a4684','#c26a84'),7);ridge(f,1760,120,('#5a3074','#8a4a7c'),12);air(f,300,1960,800,'#d8808a',.45,.25);wash(f,rect(-10,2150,W+20,800),((0,'#5a3068'),(.6,'#1c1036'),(1,'#0a0618')),0,2150,0,2868)
    c=Cam((-17.5,37.2,-10.5),(-1,40.6,.6),66,cy=1230);S=Space(f,c,sun=(.7,.35,.5),fog=('#b05a84',30,130));yd=43;T=heading(-7.5,yd,0,180)
    for i,x in enumerate(np.arange(-7.5,75,5.5)):          # bents
        d0=float(np.linalg.norm(v3(x,yd-12,0)-c.p))
        for w0,w1 in((-1.0,-6.6),(-.4,-2.2),(.4,2.2),(1.0,6.6)):S.line3([(x,yd-.7-j*4.3,w0+(w1-w0)*j/10) for j in range(11)],'#5a3450' if w0<0 else '#3a2140',.34)
        S.box((x-.25,yd-.95,-1.9),(x+.25,yd-.55,1.9),'#6a3e58')
        for j in range(1,10):
            y=yd-.7-j*4.3;b=1.0+5.6*j/10;S.line3([(x,y,-b),(x,y,b)],'#6a3e58',.26);b2=1+5.6*(j-1)/10;S.line3([(x,y,-b),(x,y+4.3,b2)],'#4a2a48',.16);S.line3([(x,y+4.3,-b2),(x,y,b)],'#4a2a48',.16)
            S.line3([(x,y,-b),(x+5.5,y,-b)],'#5a3450',.22);
            if (i+j)%2==0:S.line3([(x,y,-b),(x+5.5,y+4.3,-b2)],'#5a3450',.15)
    for w in(-1.1,1.1):S.box((-14,yd-.55,w-.2),(75,yd-.2,w+.2),'#5a3450',d=float(np.linalg.norm(v3(0,yd,w)-c.p))+30)
    S.track(T,-75,9,step=.75,tie='#5a3a52');train3d(S,T,1)
    for i,(x,j,z) in enumerate(((-7.5,1.75,0),(-2,1.2,0),(3.5,2.1,0),(-7.5,3.1,0),(9,1.4,0),(14.5,2.2,0),(-2,3.3,0),(20,1.5,0),(9,3.0,0),(3.5,3.6,0))):y=yd-.7-j*4.3;b=1+5.6*j/10;S.stand((x,y,-b-.25),lambda f,X,Y,k,i=i:dead(f,X,Y,k,i+40,'climb',(-1)**i,'#ff8a5a','#1c0f28'),d=-.6)
    p=c.pr(T(-2.1,4.4,0));S.draw();PL.smoke(f,p[0],p[1],40,720,-420,30,210,'#3a2456','#ffa884',4,.9);r=random.Random(5)
    for i in range(16):x=r.uniform(-60,W+60);pines(f,2868,1,r.uniform(260,620),('#1c1236','#0a0718'),i,x,x+1,0)
    air(f,660,2860,900,'#120a26',.7,.3);caption(f,[['Halfway','across,'],['something','was','climbing.']],4)
# ---- 7: the tower. 26 m, the train 4.3 m high beside it
def tower3(S,x,z,h=26,base=0,lit=True):
    c=S.c;st,dk='#4a3c86','#2c2260';d0=float(np.linalg.norm(v3(x,h/2,z)-c.p));w=lambda y:3.0-1.7*(y-base)/(h-4);n=5;ht=h-4
    for a,b in((-1,-1),(1,-1),(-1,1),(1,1)):S.line3([(x+a*w(base+ht*i/n),base+ht*i/n,z+b*w(base+ht*i/n)) for i in range(n+1)],st if b<0 else dk,.26)
    for i in range(n):
        y0,y1=base+ht*i/n,base+ht*(i+1)/n;a,b=w(y0),w(y1)
        for s in(-1,1):S.line3([(x-a,y0,z+s*a),(x+b,y1,z+s*b)],st if s<0 else dk,.12);S.line3([(x+a,y0,z+s*a),(x-b,y1,z+s*b)],st if s<0 else dk,.12);S.line3([(x-b,y1,z+s*b),(x+b,y1,z+s*b)],st if s<0 else dk,.16);S.line3([(x+s*a,y0,z-a),(x+s*b,y1,z+b)],dk,.12);S.line3([(x+s*b,y1,z-b),(x+s*b,y1,z+b)],dk,.16)
    y=base+ht;S.box((x-2.4,y,z-2.4),(x+2.4,y+.25,z+2.4),'#5a4698',d=d0-1);S.box((x-1.8,y+.25,z-1.8),(x+1.8,y+1.2,z+1.8),'#6a54a8',d=d0-2);S.box((x-1.7,y+1.2,z-1.7),(x+1.7,y+3.1,z+1.7),'#fff0b4',d=d0-3,glow='#ffe6a0');[S.box((x+a*1.75-.08,y+1.2,z+b*1.75-.08),(x+a*1.75+.08,y+3.1,z+b*1.75+.08),'#3a2c68',d=d0-4) for a in(-1,0,1) for b in(-1,)]
    A=[(x+a*1.95,y+3.1,z+b*1.95) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];S.solid([[A[i],A[(i+1)%4],(x,y+4.7,z)] for i in range(4)]+[A],'#8a4668',d=d0-5);[S.line3([(x+a*2.4,y+1.2,z-2.4),(x+b*2.4,y+1.2,z-2.4)],'#8a7ad0',.06,d=d0-6) for a,b in((-1,1),)];return (x,y+1.9,z)
def tower(f):
    grad(f,((0,'#050418'),(.3,'#111044'),(.55,'#33246e'),(.66,'#7a3a86'),(.72,'#c8587e')));PL.stars(f,220,1500,9);c=Cam((-10,3.4,-20),(3.5,11.8,14),64,cy=1060);S=Space(f,c,sun=(-.4,.6,-.5),fog=('#4a3480',50,170));hz=S.ground('#4a2c6e','#221850');ridge(f,hz-60,60,('#33246a','#4a2c70'),4,depth=70)
    r=random.Random(8)
    for i in range(46):S.pine(r.uniform(-60,90),r.uniform(52,120),r.uniform(14,22),0,('#3a2e72','#1e1648'),i)
    for x,z in((-17,14),(-13,24),(27,20),(24,30),(-20,34),(32,36)):S.pine(x,z,r.uniform(15,20),0,('#262058','#100c30'),int(x+99))
    top=tower3(S,9.5,20);T=heading(2.5,0,2,0);S.track(T,-60,60,rail='#b8a8e8');p=train3d(S,T,1)
    S.stand((9.0,22.25,17.7),lambda f,X,Y,k:(cel(f,blob([(X-.2*k,Y,1),(X-.22*k,Y-1.0*k),(X-.12*k,Y-1.4*k),(X+.12*k,Y-1.4*k),(X+.22*k,Y-1.0*k),(X+.2*k,Y,1)]),'#140d2a'),cel(f,oval(X,Y-1.55*k,.12*k,.14*k),'#140d2a'),cel(f,blob([(X+.1*k,Y-1.35*k),(X+.5*k,Y-1.75*k),(X+.62*k,Y-2.1*k),(X+.7*k,Y-2.05*k),(X+.6*k,Y-1.65*k),(X+.15*k,Y-1.2*k)]),'#140d2a')),d=-12)
    for i in range(30):a=r.uniform(0,6.28);q=r.uniform(3.4,8);x,z=9.5+q*math.cos(a),19+q*.8*math.sin(a);S.stand((x,0,z),lambda f,X,Y,k,i=i,x=x:dead(f,X,Y,k,i,'reach',1 if x<9.5 else -1,'#d8509a','#140d2a'))
    for i,(a,y) in enumerate(((-1,6),(1,9.5),(-1,14),(1,3.5))):w=3.0-1.7*y/22;S.stand((9.5+a*w,y,20-w-.3),lambda f,X,Y,k,i=i,a=a:dead(f,X,Y,k,i+50,'climb',-a,'#ffb0a0','#140d2a'),d=-3)
    t=c.pr(top);air(f,t[0],t[1],620,'#ffe9a0',.6,light=.45);beam(f,t[0],t[1],-900,t[1]-420,-900,t[1]-60,'#fff2b8',.75);beam(f,t[0],t[1],2300,t[1]-420,2300,t[1]-120,'#fff2b8',.55);S.draw();beam(f,p[0],p[1],p[0]+900,p[1]-70,p[0]+900,p[1]+230,'#ffe9a0',.6);q=c.pr(T(-2.1,4.4,0));PL.smoke(f,q[0],q[1],24,-520,-260,26,130,'#3a2f74','#a86aa8',3,.7)
    text(f,'S  O  S',300,560,110,'#5ff2ff',glow='#5ff2ff');[light(f,rect(x,600,w,12,6),'#5ff2ff') for x,w in((150,14),(174,14),(198,14),(258,30),(294,30),(330,30),(390,14),(414,14),(438,14))];caption(f,[['A','tower.','And','on','it,'],['a','light.']],6,y=2070)
# ---- 10: the plan, projected onto a white tabletop model (scale 1 unit = 10 m, train and tower to scale)
def plan(f):
    grad(f,((0,'#06050f'),(.5,'#0f0c22'),(1,'#050409')));c=Cam((-6.5,13,-15),(.2,0,.4),46,cy=1230);S=Space(f,c,sun=(-.45,.8,-.4),dark=.62,line='#5a5670');wt='#d4d2de'
    S.box((-8.4,-1.0,-7.2),(8.4,-.25,7.6),'#17141f',d=60);S.face([(-7.6,-.02,-6.4),(7.6,-.02,-6.4),(7.6,-.02,6.8),(-7.6,-.02,6.8)][::-1],'#5a5768',d=50,flat=True,cull=False);R=[(-7.6,-3.6),(-5,-3.3),(-2,-1.8),(1,.6),(4,3.4),(7.6,5.4)]
    pr=lambda q,y=0:c.pr((q[0],y,q[1]))
    def disc(x,z,r,col,a,g=.5,d=45,n=48):Q=[c.pr((x+r*math.cos(t),0,z+r*math.sin(t))) for t in np.linspace(0,6.283,n,endpoint=False)];pp=poly([q[:2] for q in Q]);S.add(d,lambda:(f.c.drawPath(pp,pt(col,a)),f.e.drawPath(pp,pt(col,a*g))))
    disc(4.3,3.6,3.3,'#ffb030',.30,.35);[S.line3([(4.3+q*math.cos(t),.01,3.6+q*math.sin(t)) for t in np.linspace(0,6.284,60)],'#ffd45a',.07,glow=.8*(1-i*.15),d=44,a=1-i*.15) for i,q in enumerate((.8,1.5,2.2,2.9,3.6))];disc(-3.6,-2.5,2.3,'#20c8e8',.26,.35)
    m=blob([(x,z) for x,z in R],False);M=skia.PathMeasure(m,False);P=[M.getPosTan(M.getLength()*i/90)[0] for i in range(91)];P=[(p.x() if callable(getattr(p,'x',None)) else p[0],p.y() if callable(getattr(p,'y',None)) else p[1]) for p in P]
    for w in(-.12,.12):S.line3([(x+w*.5,.02,z-w) for x,z in P],'#5ff2ff',.05,glow=.7,d=43)
    for i in range(1,90,1):(x,z),(x2,z2)=P[i],P[i+1 if i<90 else i];l=math.hypot(x2-x,z2-z) or 1;nx,nz_=-(z2-z)/l,(x2-x)/l;S.line3([(x-nx*.2,.01,z-nz_*.2),(x+nx*.2,.01,z+nz_*.2)],'#8ac8e0',.04,d=43.5,minw=2)
    # white buildings of the yard
    for a,b in(((-1.9,0,-5.4),(.8,1.1,-3.6)),((1.8,0,-3.6),(3.6,.8,-2.2)),((-6.4,0,1.0),(-4.2,1.3,2.8)),((-2.6,0,2.6),(-.6,.9,4.2)),((4.6,0,-.6),(6.4,1.0,.8)),((-6.8,0,4.2),(-5.2,.8,5.6))):S.box(a,b,wt);S.box((a[0]-.1,b[1],a[2]-.1),(b[0]+.1,b[1]+.12,b[2]+.1),wt)
    hx,hz=-3.7,-1.45;[S.box((hx+a-.06,0,hz+b-.06),(hx+a+.06,1.3,hz+b+.06),wt) for a in(-.5,.5) for b in(-.4,.4)];S.box((hx-.7,1.3,hz-.55),(hx+.7,2.6,hz+.55),['#bfeef6','#d4d2de','#8fd8e8','#d4d2de','#d4d2de','#d4d2de']);A=[(hx+a*.8,2.6,hz+b*.65) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];S.solid([[A[i],A[(i+1)%4],(hx,3.2,hz)] for i in range(4)],wt)
    i=33;(x,z),(x2,z2)=P[i],P[i+3];an=math.degrees(math.atan2(z2-z,x2-x));G=heading(0,0,0,an);s_=.13;T=lambda l,h,w:(x+(G(l,h,w)[0])*s_,.03+h*s_,z+G(l,h,w)[2]*s_);train3d(S,T,0,lamp=False,white=True)
    wx,wz=4.3,3.6;S.tube((wx,0,wz),(wx,.9,wz),.07,.07,wt,n=10);S.tube((wx,.9,wz),(wx,1.35,wz),.17,.13,'#ffe0a0',n=12);r=random.Random(6)
    for i in range(34):a=r.uniform(0,6.28);q=r.uniform(.7,2.9);X_,Z_=wx+q*math.cos(a),wz+q*math.sin(a);S.stand((X_,0,Z_),lambda f,X,Y,k,i=i,X_=X_:dead(f,X,Y,k*.24,i,'reach',1 if X_<wx else -1,'#ff6a4a','#cfccd8'),d=-.1)
    for a in((-.5,-1.5),(.6,-.4),(1.7,.7),(2.7,1.7)):b=(a[0]+.7,a[1]+.72);[S.line3([(p[0]+.9,.02,p[1]-1.0),(q[0]+.9,.02,q[1]-1.0)],'#ff5a4a',.11,glow=.8,d=42) for p,q in((a,b),((b[0]-.4,b[1]-.02),b),((b[0]+.0,b[1]-.42),b))]
    S.draw();cel(f,rect(560,-20,200,120,18),'#1c1928','#0e0c16','#3a3648',5);light(f,oval(660,96,40,16),'#ffffff')
    e=[c.pr(q) for q in((-7.6,0,-6.4),(7.6,0,-6.4),(7.6,0,6.8),(-7.6,0,6.8))];[f.c.drawPath(poly([(660,96),e[a][:2],e[b][:2]]),skia.Paint(Shader=lin(660,96,660,1500,((0,'#bfe8ff',.16),(1,'#bfe8ff',.015))),AntiAlias=True)) for a,b in((0,1),(1,2),(3,0))]
    text(f,'THE PLAN',W/2,400,120,'#5ff2ff',glow='#2a90a0');import train as TR;q=c.pr((wx,1.4,wz));TR.tag(f,'1. BLOW THE WHISTLE','they walk to the sound',610,570,q[0],q[1],col='#ffd45a',size=58,end='r');q=c.pr((hx,3.2,hz));TR.tag(f,'2. FILL THE TENDER','June shovels, I drive',84,760,q[0],q[1],size=58,end='l')
    text(f,'6:00',960,1690,180,'#ff5a4a',glow='#ff3a30');text(f,'before they come back',930,1765,50,'#ffd98a',name='semi');caption(f,[['That','buys','us'],['six','minutes.']],3)
# ---- 11: another whistle. camera stands on the back platform of the last car, eye height 2.9 m, looking back down the line
def behind(f):
    grad(f,((0,'#10103a'),(.22,'#3a2a78'),(.36,'#a04a8e'),(.46,'#f07a70'),(.52,'#ffc27a')));PL.stars(f,90,700,3);PL.cloud(f,980,520,900,'#5a3c8a','#ff8a8a',3);PL.cloud(f,250,820,800,'#8a4a90','#ffb080',9);c=Cam((0,2.9,0),(0,1.6,14),66,cy=1560);S=Space(f,c,sun=(0,.4,1),fog=('#b85a80',30,230));hz=S.ground('#7a4674','#3a2150');f.save();ridge(f,hz-50,90,('#7a3f86','#c06a86'),15,depth=52);f.restore();T=heading(0,0,0,90);S.track(T,1.5,190,step=.7,rail='#ffcaa0',tie='#4a2e50');r=random.Random(4)
    for i in range(90):z=5+i*1.9;s=(-1)**i;S.pine(s*r.uniform(7.5,11+z*.12),z,r.uniform(14,22),0,('#46296a','#170f30'),i)
    D=heading(0,0,40,-90);p=train3d(S,D,1,pal=dict(boiler='#1a1024',cab='#1a1024',dark='#0e0814',red='#4a1424',steel='#2a1c34',brass='#3a2434',roof='#1a1024'),lit='#ff3a2a',lamp=False)
    for i in range(22):x,z=r.choice((-1,1))*r.uniform(1.9,4.6),r.uniform(13,40);S.stand((x,0 if abs(x)>1.3 else 0,z),lambda f,X,Y,k,i=i:dead(f,X,Y,k,i+9,'walk' if i%2 else 'reach',(-1)**i,'#ff8a6a','#22123a'))
    S.box((-1.4,1.0,1.55),(1.4,1.16,2.0),'#5c2636',d=.6);[S.box((x-.03,1.16,1.95),(x+.03,2.15,2.0),'#7a3040',d=.5) for x in np.linspace(-1.3,1.3,9)];S.box((-1.4,2.15,1.92),(1.4,2.24,2.04),'#a04a4a',d=.4);S.draw();air(f,p[0],p[1],300,'#ff5a4a',.55,light=.5);light(f,oval(p[0],p[1],15,15),'#fff0e0');air(f,p[0],p[1]-120,150,'#5a2c4c',.5,1.6)
    text(f,'BEHIND US',W/2,p[1]-420,120,'#ffffff',out='#7a1420',glow='#ff3a30');caption(f,[['Then','I','heard'],['another','whistle.']],4,y=2030)
if __name__=='__main__':
    for n,fn in((4,map3d),(5,bridge),(7,tower),(10,plan),(11,behind)):
        if len(sys.argv)<2 or str(n) in sys.argv[1:]:test(fn,f'{HERE}/out/mock2/{n}.jpg')
