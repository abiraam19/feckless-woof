"""Moving landscapes and explainers: highway, map3d, bridge, climb, tower, plan, dawn, behind, end."""
from geo import *;import places as PL,maps as MP,train as TR,people3,inspect
from functools import lru_cache
ss=lambda x:(lambda q:q*q*(3-2*q))(max(0.,min(1.,x)));cl=lambda x:max(0.,min(1.,x))
def pop(x):x=cl(x);return 1+1.9*(x-1)**3+.9*(x-1)**2 if x<1 else 1.
# ---- the dead, walking: the still figure with its legs driven by a phase
PH=[0.];AP=[0.];TN=[1.];_src=inspect.getsource(people3.dead);_a='kn=((34+s*.5,192),(-22+j(12),188));ft=((66+s,22),(-74+s*.4,26))'
if _a in _src:
    _src=_src.replace('kn=((64,300+j(20)),(-30,190));ft=((30,170),(-34,24));ar=(((70,640),(56+j(14),770)),((-20,660),(-50+j(14),700+j(40))))','q_=AP[0];kn=((58,262-38*q_),(-34,228+42*q_));ft=((30,112-60*q_),(-34,82+62*q_));ar=(((70,640+26*q_),(56+j(14),742+48*q_)),((-20,652-26*q_),(-50+j(14),736-52*q_)))').replace(",.6);cd=",",.6*TN[0]);cd=").replace("'#8a9a86',.42)","'#8a9a86',.42*TN[0])").replace("'#101428',.55)","'#101428',.55*TN[0])").replace(_a,"w_=math.sin(PH[0]);c_=math.cos(PH[0]);kn=((8+34*w_+16*max(0,c_),194),(4-34*w_+16*max(0,-c_)+j(6),190));ft=((78*w_,22+34*max(0,c_)),(-78*w_,24+20*max(0,-c_)))").replace('def dead(','def _walk(');_ns=dict(vars(people3));_ns['PH']=PH;_ns['AP']=AP;_ns['TN']=TN;exec(_src,_ns);_walk=_ns['_walk']
else:_walk=people3.dead
def walker(f,X,Y,k,seed,t,flip=False,pose='reach',rim='#ff7a5a',body='#241a38',sp=3.6):
    t=int(t*12)/12;p=t*sp*(1+.25*((seed*37)%7-3)/3)+seed*1.7;PH[0]=p;f.save();f.move(X,Y,1,2.4*math.sin(p+.6));_walk(f,0,-abs(math.cos(p))*.02*k,k,seed,pose,flip,rim,body);f.restore()
def armp(p):n=int(p);a=ss((p-n)*1.7);return (1-2*a)*(1 if n%2 else -1)      # hand over hand, holding between pulls
def climber(f,X,Y,k,seed,t,rim='#ff8a5a',body='#1c0f28'):     # hand over hand
    AP[0]=armp(t*2.2+seed*.37);f.save();f.move(X,Y,1,2.5*AP[0]);_walk(f,0,0,k,seed,'climb',seed%2==0,rim,body);f.restore()
# ---- cached painting
class _P:pass
@lru_cache(64)
def _pic(fn,*a):
    f=object.__new__(Frame);R=[skia.PictureRecorder() for _ in(0,1)];f.c,f.e=[r.beginRecording(skia.Rect.MakeLTRB(-2000,-2000,W+2000,H+2000)) for r in R];f.S=f.E=None;fn(f,*a);return [r.finishRecordingAsPicture() for r in R]
def draw(f,fn,*a):
    p,q=_pic(fn,*a);f.c.drawPicture(p);f.e.drawPicture(q)
@lru_cache(8)
def _img(fn,*a):f=Frame();fn(f,*a);return f.S.makeImageSnapshot(),f.E.makeImageSnapshot()
def still(f,fn,*a,dx=0,dy=0,k=1.):       # static background as a bitmap, may slide or grow a little
    for q,i in zip((f.c,f.e),_img(fn,*a)):q.drawImageRect(i,skia.Rect.MakeXYWH(W/2-W*k/2+dx,H/2-H*k/2+dy,W*k,H*k),skia.SamplingOptions(skia.FilterMode.kLinear))
# ================ highway
def _hsky(f):
    grad(f,((0,'#1a1446'),(.24,'#5a2a78'),(.40,'#c2507a'),(.47,'#ff9058'),(.50,'#ffc47a'),(1,'#3a2050')));PL.stars(f,60,500,5);PL.cloud(f,300,640,900,'#6a3a86','#ff8a70',3);PL.cloud(f,1050,900,800,'#9a4a86','#ffb070',8);air(f,860,1110,620,'#ffb060',.7,.6,light=.4)
    r=random.Random(5)
    for i in range(26):x=250+i*34+r.uniform(-8,8);h=r.uniform(40,190)*(1.3-abs(i-13)/14);wash(f,rect(x,1112-h,r.uniform(24,42),h+60),((0,'#7a3a6e'),(1,'#b8586e')),0,900,0,1120)
    for x,s in((430,1),(760,2),(980,3)):PL.smoke(f,x,1090,20,150,-700,26,170,'#2e1c44','#a84a5a',s,.6)
CARC=('#8a3a44','#3a4a7a','#7a7488','#2e2a44','#a87a3a','#4a6a6a','#6a4a78')
def car(S,x,z,a,col,t,seed,door=False,haz=False):
    T=heading(x,0,z,a);D=float(np.linalg.norm(v3(x,.7,z)-S.c.p));e=[0]
    def o():e[0]+=.01;return D-e[0]
    [S.tube((l,.33,w),(l,.33,w+.2*(1 if w>0 else -1)),.33,.33,'#17121f',T,10,d=o()) for l in(-1.4,1.4) for w in(-.72,.72)]
    S.box((-2.25,.3,-.9),(2.25,.85,.9),col,T,d=o());b=[(-1.6,-.82),(.95,-.82),(.95,.82),(-1.6,.82)];u=[(-1.15,-.68),(.35,-.68),(.35,.68),(-1.15,.68)];B=[T(l,.85,w) for l,w in b];U_=[T(l,1.45,w) for l,w in u]
    S.solid([[B[i],B[(i+1)%4],U_[(i+1)%4],U_[i]] for i in range(4)]+[U_],['#241c3c']*4+[col],d=o())
    if door:S.solid([[T(.6,.35,.9),T(.0,.35,1.75),T(.0,1.3,1.7),T(.6,1.3,.88)]],mix(col,'#ffffff',.12),d=o())
    if haz and (t*1.5+seed*.13)%1<.5:
        for l in(-2.27,2.27):
            for w in(-.72,.72):
                p=S.c.pr(T(l,.66,w))
                if p[2]>1 and (S.c.p-v3(*T(l,.66,w)))@(v3(*T(l,0,0))-v3(*T(0,0,0)))>0:r=.10*S.c.k/p[2];S.add(o(),lambda p=p,r=r:(air(S.f,p[0],p[1],r*8,'#ff9a30',.6,light=.6),light(S.f,oval(p[0],p[1],r*1.4,r),'#ffd080')))
def highway(f,t,d,K):
    u=t/d;c=Cam((-1.3+1.0*u,1.75-.15*u,-9+2.6*u),(.1,1.6,14),58,cy=1330);grad(f,((0,'#1a1446'),(1,'#43264e')));still(f,_hsky,dy=c.pr(c.p+v3(c.f[0],0,c.f[2])*900)[1]-1112);S=Space(f,c,sun=(.35,.5,.8),fog=('#d06a68',22,120));S.ground('#a85668','#43264e',near='#160c22');r=random.Random(2)
    for w in(-7.6,-3.8,0,3.8,7.6):
        for z in np.arange(-6,90,7):S.line3([(w,.01,z),(w,.01,z+(7 if abs(w)>7 else 3))],'#e8b890',.12,d=500)
    for sx in(-9.2,9.2):S.line3([(sx,.75,z) for z in np.arange(-6,110,8)],'#8a7a98',.3)
    for i in range(34):
        ln_=i%4;x=(-5.7,-1.9,1.9,5.7)[ln_]+r.uniform(-.5,.5);z=1.5+(i//4)*6.3+r.uniform(-.8,.8);a=90+r.uniform(-9,9)+(r.choice((-38,42,70)) if r.random()<.22 else 0)
        if i in(1,):continue
        car(S,x,z,a,CARC[i%7],t,i,r.random()<.4 or i in(0,2,5),r.random()<.45)
    for i in range(46):x,z=r.uniform(-4,4),r.uniform(-6.5,14);w,h,q=r.choice(((.55,.2,.38),(.3,.02,.4),(.4,.32,.25),(.22,.02,.3)));S.box((x,0,z),(x+w,h,z+q),r.choice(('#8a4a3a','#3a5a7a','#c8b8a8','#7a6a50','#b8a8b8')))
    for i,(x,z,v) in enumerate(((-.95,5.6,.62),(-.25,8.2,.62),(1.45,7.0,.5),(-1.9,10.5,.8))):S.stand((c.p[0]+x+.12*math.sin(t+i),0,c.p[2]+z-v*t+.0),lambda f,X,Y,k,i=i,x=x:walker(f,X,Y,k,i+90,t,x>0,'reach','#ffa070','#241636'),d=-.4)
    more=ss((t-K('b4')+.2)/1.2)
    for i in range(40):
        x=r.choice((-7.5,-3.8,0,0,3.8,7.5))+r.uniform(-.7,.7);z=r.uniform(3,62);v=r.uniform(.8,1.3);z-=v*t
        if i>=20:z+=9*(1-more)+4
        if z<-5.5:continue
        S.stand((x,0,z),lambda f,X,Y,k,i=i,x=x:walker(f,X,Y,k,i+3,t,x>0,'reach' if i%3 else 'walk','#ffa070','#241636'),d=-.4)
    S.draw();air(f,660,2900,900,'#120a26',.6,.4)
# ================ 3D map
RT=MP.RP;RY=[MP.hgt(x,z) for x,z in RT];R3=[(x,y+.12,z) for (x,z),y in zip(RT,RY)]
@lru_cache(1)
def mesh(n=74):
    X=np.linspace(-10.5,10.5,n);Z=np.linspace(-10,17,int(n*1.3));RA=np.array(RT);G=np.array([[MP.hgt(x,z) for x in X] for z in Z]);sun=np.array((-.75,.55,.25));sun/=np.linalg.norm(sun);rows=[];mz=len(Z)
    for j in range(mz-1):
        V=[];C=[];L=[]
        for i in range(n-1):
            a,b,q,e=G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i];m=(a+b+q+e)/4;col=mix('#2c5a5e','#4a4a8c',min(1,m/1.1)) if m<1.1 else mix('#4a4a8c','#c08ac0',min(1,(m-1.1)/1.3));A_,B_,Q_,E_=(X[i],a,Z[j]),(X[i+1],b,Z[j]),(X[i+1],q,Z[j+1]),(X[i],e,Z[j+1])
            nn=np.cross(np.array(E_)-A_,np.array(B_)-A_);nn/=np.linalg.norm(nn);k=nn@sun;col=mix(col,'#0a0420',.45*(1-cl((k+.1)/.75)));V+=[A_,B_,Q_,A_,Q_,E_];C+=[col]*6
            for lv in(.6,1.1,1.6,2.1):
                Pp=[]
                for (p,h1),(r_,h2) in(((A_,a),(B_,b)),((B_,b),(Q_,q)),((Q_,q),(E_,e)),((E_,e),(A_,a))):
                    if (h1<lv)!=(h2<lv):w=(lv-h1)/(h2-h1);Pp.append((p[0]+(r_[0]-p[0])*w,lv+.02,p[2]+(r_[2]-p[2])*w))
                if len(Pp)==2:L+=Pp
        rows.append((np.array(V),C,np.array(L) if L else None,Z[j]))
    return X,Z,G,rows
def proj(c,V):d=V-c.p;x=d@c.r;y=d@c.u;z=np.maximum(d@c.f,.1);return np.stack([W/2+c.k*x/z,c.cy-c.k*y/z],1),z
def map3d(f,t,d,K):
    u=t/d;g=ss(u);still(f,_msky);c=Cam((-6.2+4.2*g,18.6-2.4*g,-20.5+2.6*g),(.1,0,2.4+.9*g),47,cy=1370);S=Space(f,c);X,Z,G,rows=mesh();fogc=np.array([0x2a,0x20,0x68])
    for V,C,L,_ in rows[::-1]:
        P,z=proj(c,V);fk=np.clip((z-24)/24,0,.9);cols=[]
        for col,k in zip(C[::6],fk[::6]):q=mix(col,'#2a2068',k);cols+=[int('ff'+q[1:],16)]*6
        f.c.drawVertices(skia.Vertices(skia.Vertices.kTriangles_VertexMode,[skia.Point(float(a),float(b)) for a,b in P],None,cols),skia.Paint(Color=0xffffffff))
        if L is not None:
            Q,_z=proj(c,L);p=skia.Path()
            for a,b in zip(Q[::2],Q[1::2]):p.moveTo(float(a[0]),float(a[1]));p.lineTo(float(b[0]),float(b[1]))
            f.c.drawPath(p,ln('#d8b0e8',1.8,.5))
    for A in([(x,Z[0],G[0][i]) for i,x in enumerate(X)],[(X[0],z,G[j][0]) for j,z in enumerate(Z)]):
        P=[c.pr((x,y,z))[:2] for x,z,y in A]+[c.pr((x,-.9,z))[:2] for x,z,y in A[::-1]];wash(f,poly(P),((0,'#4a3880'),(1,'#1a1240')),0,1500,0,2800)
    N=len(R3)-1;dr=ss((t-K('d1',2)+.15)/1.9)*N;tr=72+18*cl((t-K('d1',5))/(d-K('d1',5)))        # line drawn to dr; train at tr
    red=19+13*cl((t-K('d2'))/max(.1,K('d3')-K('d2')));jump=ss((t-K('d3',4))/max(.8,K.e('d3')-K('d3',4)));red=red+(tr-13-red)*jump
    at=lambda q:tuple(np.array(R3[int(q)])+(np.array(R3[min(N,int(q)+1)])-np.array(R3[int(q)]))*(q%1))
    seg=lambda a,b:[at(a)]+[R3[i] for i in range(int(a)+1,int(b)+1)]+[at(b)]
    if dr>1:
        S.line3(seg(0,dr),'#0a0820',.30,d=.9);S.line3(seg(0,min(dr,tr)),'#ffc04a',.14,glow=.8,d=.5)
        if dr>tr:[S.line3(R3[i:i+3],'#ffe2a0',.10,glow=.25,d=.5,a=.75) for i in range(int(tr)+1,int(dr)-2,5)]
        p=c.pr(at(dr));dr<N and S.add(.4,lambda:air(f,p[0],p[1],90,'#ffe0a0',.8,light=.8))
    if 0<jump:h=c.pr(at(red));w=(t*1.6)%1;S.add(.3,lambda:(air(f,h[0],h[1],230,'#ff2a3a',.7,.8,light=.5),[q.drawCircle(h[0],h[1],30+90*w,ln('#ff6a5a',8,1-w)) for q in(f.c,f.e)]))
    ra=cl((t-K('d2')+.2)/.5)
    if ra>0:[S.add(.45,lambda q=c.pr(at(max(0,red-i))):air(f,q[0],q[1],85,'#ff2a3a',.30*ra,.6,light=.28*ra)) for i in range(0,26) if red-i>=0]
    S.draw();r=random.Random(3)
    if ra>0:
        for i in range(90):
            q=red-r.random()*26+.3*math.sin(t*3+i);a,b=r.gauss(0,.2),r.gauss(0,.2)
            if q>0:x,y,z=at(q);p=c.pr((x+a,y+.02,z+b));light(f,oval(p[0],p[1],5,5),'#ff6a5a',a=ra)
    if t>K('d1',5)-.3:
        p=c.pr(at(tr));w=(t*1.1)%1;[q.drawCircle(p[0],p[1],24+60*w,ln('#ffffff',5,1-w)) for q in(f.c,f.e)];light(f,oval(p[0],p[1],16,16),'#ffffff');[light(f,oval(*(c.pr(at(tr-i*.9))[:2]),9,8),'#ffd88a') for i in(1,2)]
    def pin(i,s,sub,h,col,dx,t0):
        a=pop((t-t0)/.35)
        if t<t0:return
        A=at(i);p=c.pr(A);q=c.pr((A[0],A[1]+h*a,A[2]));[z.drawLine(p[0],p[1],q[0],q[1],ln(col,6,al_)) for z,al_ in((f.c,1),(f.e,.6))];light(f,oval(p[0],p[1],11,11),col);w=max(font('bold',58).measureText(s),font('semi',42).measureText(sub))+44;x0=max(70,min(W-70-w,q[0]-w/2+dx));f.save();f.move(q[0],q[1],a);x0-=q[0]
        cel(f,rect(x0,-128,w,128,12),'#120d34',None,col,5);text(f,s,x0+22,-70,58,'#ffffff','l',out=None);text(f,sub,x0+22,-22,42,'#ffd98a','l',name='semi',out=None);f.restore()
    pin(150,'COAL YARD','12 miles on',1.3,'#5ff2ff',40,K('d1',8)+.9);pin(116,'A LIGHT?','unconfirmed',1.5,'#5ff2ff',-120,K('d1',8)+.6);jump<.05 and pin(58,'TRESTLE','140 ft up',2.3,'#ffc04a',-110,K('d1',8)+.25);pin(tr,'US','20 mph',1.6,'#ffffff',60,K('d1',5));pin(max(1,red-4),'THE DEAD','3 mph, no sleep',3.5-1.7*jump,'#ff5a4a',-130,K('d2'))
    a=ss(t/.5);text(f,'THE LAST OPEN LINE',W/2,390,98,'#ffd98a',glow='#6a4a20');text(f,'route is fictional  /  heights exaggerated',W/2,452,38,'#b8a8e0',name='semi')
    if t>K('d3')-.1:       # the clock: one hour, three miles
        a=pop((t-K('d3')+.1)/.4);f.save();f.move(315,1010,a);cel(f,rect(-240,-170,480,330,26),'#120d34',None,'#ff5a4a',5);w=ss((t-K('d3',2))/(K('d3',7)-K('d3',2)+.3))
        cel(f,oval(-130,-30,92,92),'#1c1650',None,'#ffffff',6);g_=skia.Path();g_.moveTo(-130,-30);g_.arcTo(skia.Rect.MakeLTRB(-222,-122,-38,62),-90,359.9*w,False);g_.close();f.c.drawPath(g_,pt('#ff4a40',.75));f.e.drawPath(g_,pt('#ff4a40',.4))
        for i in range(12):A=i*math.pi/6;f.c.drawLine(-130+76*math.cos(A),-30+76*math.sin(A),-130+86*math.cos(A),-30+86*math.sin(A),ln('#ffffff',4))
        A=2*math.pi*w-math.pi/2;f.c.drawLine(-130,-30,-130+70*math.cos(A),-30+70*math.sin(A),ln('#ffffff',8));A=2*math.pi*w/12-math.pi/2+1;f.c.drawLine(-130,-30,-130+44*math.cos(A),-30+44*math.sin(A),ln('#ffffff',10))
        text(f,'1 HOUR',100,-40,80,'#ffffff');text(f,'stopped',100,14,48,'#ffd98a',name='semi');t>K('d3',7)-.1 and text(f,'3 MILES CLOSER',0,130,64,'#ff7a6a',glow='#a02020');f.restore()
def _msky(f):grad(f,((0,'#0a0826'),(.45,'#1a1450'),(1,'#070518')));PL.stars(f,120,900,2)
# ================ trestle
def _bsky(f):
    grad(f,((0,'#1a1246'),(.20,'#5a2a7a'),(.36,'#d2507a'),(.46,'#ff9a62'),(.52,'#ffd79a'),(1,'#5a3070')));PL.stars(f,60,500);air(f,1020,1330,520,'#fff0c0',.8,light=.5);f.c.drawCircle(1020,1330,95,pt('#fff6d8'));f.e.drawCircle(1020,1330,95,pt('#ffd890',.7));PL.cloud(f,300,600,760,'#7a4a92','#ff8a7a',2);PL.cloud(f,1020,820,900,'#a0588e','#ffb27a',5)
def _brid(f):
    ridge(f,1400,90,('#c4688e','#e89a92'),3);air(f,500,1560,700,'#ffc9a0',.5,.3);ridge(f,1560,110,('#8a4684','#c26a84'),7);ridge(f,1760,120,('#5a3074','#8a4a7c'),12);air(f,300,1960,800,'#d8808a',.45,.25);wash(f,rect(-10,2150,W+20,1700),((0,'#5a3068'),(.35,'#1c1036'),(1,'#0a0618')),0,2150,0,3400)
    r=random.Random(9)
    for q,(y,h) in enumerate(((2330,150),(2560,240),(2900,360))):
        for i in range(26):x=-60+i*56+r.uniform(-20,20);pines(f,y,1,h*r.uniform(.7,1.1),(('#5a3470','#3a2252'),('#38204e','#1e1236'),('#1c1236','#0a0718'))[q],i+q*50,x,x+1,0)
        air(f,500+q*200,y,700,'#b86a88',.28,.2)
YD=43
def trest(S,c,xs):
    for i,x in xs:
        for w0,w1 in((-1.0,-6.6),(-.4,-2.2),(.4,2.2),(1.0,6.6)):S.line3([(x,YD-.7-j*4.3,w0+(w1-w0)*j/10) for j in range(11)],'#5a3450' if w0<0 else '#3a2140',.34)
        S.box((x-.25,YD-.95,-1.9),(x+.25,YD-.55,1.9),'#6a3e58')
        for j in range(1,10):
            y=YD-.7-j*4.3;b=1.0+5.6*j/10;S.line3([(x,y,-b),(x,y,b)],'#6a3e58',.26);b2=1+5.6*(j-1)/10;S.line3([(x,y,-b),(x,y+4.3,b2)],'#4a2a48',.16);S.line3([(x,y+4.3,-b2),(x,y,b)],'#4a2a48',.16);S.line3([(x,y,-b),(x+5.5,y,-b)],'#5a3450',.22)
            if (i+j)%2==0:S.line3([(x,y,-b),(x+5.5,y+4.3,-b2)],'#5a3450',.15)
    for w in(-1.1,1.1):S.box((-14,YD-.55,w-.2),(75,YD-.2,w+.2),'#5a3450',d=float(np.linalg.norm(v3(0,YD,w)-c.p))+30)
def bridge(f,t,d,K):
    e=ss((t-K('e3',1))/2.4);sh=math.sin(t*31)*.012;c=Cam((-17.5,37.2-1.2*e,-10.5),(-1,40.6-5.6*e+sh,.6),66,cy=1230);c0=Cam((-17.5,37.2,-10.5),(-1,40.6,.6),66,cy=1230);far=lambda q:q.pr(q.p+v3(180,0,110))[1];dy=far(c)-far(c0)
    grad(f,((0,'#1a1246'),(1,'#1a1246')));still(f,_bsky,dy=dy*.9);f.save();f.move(0,dy);draw(f,_brid);f.restore()
    S=Space(f,c,sun=(.7,.35,.5),fog=('#b05a84',30,130));trest(S,c,list(enumerate(np.arange(-7.5,58,5.5))));S.track(heading(-7.5,YD,0,180),-60,9,step=.75,tie='#5a3a52');T=heading(6-2.1*t,YD,0,180);train3d(S,T,1);r=random.Random(6)
    for i in range(26):
        x=-7.5+5.5*r.choice((0,0,1,1,2,2,3,4,5,6));j=r.uniform(1.3,7.6) if i>5 else (1.9,1.5,2.4,3.3,2.0,2.9)[i];x=(-7.5,-2,3.5,-7.5,9,-2)[i] if i<6 else x
        if i>=6 and e<=0 and j<4:continue
        j-=.10*t*(1+.3*(i%3));y=YD-.7-j*4.3;b=1+5.6*j/10;S.stand((x+(i%2)*.1,y,-b-.25),lambda f,X,Y,k,i=i:climber(f,X,Y,k,i+40,t),d=-.6)
    p=c.pr(T(-2.1,4.4,0));S.draw()
    if p[2]>1:PL.smoke(f,p[0],p[1],30,760,-420-20*math.sin(t),30,210,'#3a2456','#ffa884',4,.9)
    air(f,660,2860,900,'#120a26',.6,.3)
def climb(f,t,d,K):
    u=t/d;L_=t-K.e('e4')-.38;g=ss((L_+.12)/.16);sh=(math.sin(t*37)*.012,math.sin(t*29+1)*.014);c=Cam((-2.3+sh[0],39.9+sh[1],-6.8),(.2,41.0,-.6),58,cy=1230);grad(f,((0,'#1a1246'),(1,'#5a3070')));still(f,_bsky,dy=260);S=Space(f,c,sun=(.7,.35,.5),fog=('#b05a84',18,90));trest(S,c,list(enumerate(np.arange(-5.5,34,5.5))));S.track(heading(0,YD,0,180),-40,9,step=.62,tie='#5a3a52');T=heading(-6-4.5*t,YD,0,180);train3d(S,T,1)
    for i,(x,j) in enumerate(((5.5,1.4),(11,1.9),(5.5,2.7))):y=YD-.7-j*4.3+.4*t;S.stand((x,y,-(1+.56*j)-.25),lambda f,X,Y,k,i=i:climber(f,X,Y,k,i+60,t),d=-.6)
    S.draw();n=int(t*2.6);h=(t*2.6)%1;yy=(38.75+.24*(n+ss(h*1.6)))*(1-g)+38.55*g;x,y,z=c.pr((-1.14*g,yy,-1.7-(3.3+.22*max(0,min(1,L_))+.04*math.sin(t*20))*g));k=c.k/z;f.save();f.move(x,y,1,4*math.sin(t*6)-7*g);AP[0]=armp(t*2.6);PH[0]=.6;_walk(f,0,0,k,57,'climb' if g<.05 else 'reach',True,'#ffa070','#2a1a3a');f.restore()
    if g>0:air(f,660,1200,1300,'#ff3020',.16*g,1.3,light=.1*g)
    r=random.Random(3)
    for i in range(26):q=(t*1.3+r.random())%1;x=r.uniform(0,W);light(f,oval(x+30*math.sin(q*9+i),700+1500*q*q,3,3+8*q),'#ffb060',a=.8*(1-q))
# ================ tower
def _tbg(f):
    grad(f,((0,'#050418'),(.3,'#111044'),(.55,'#33246e'),(.66,'#7a3a86'),(.72,'#c8587e')));PL.stars(f,220,1500,9);S=Space(f,TC,sun=(-.4,.6,-.5),fog=('#4a3480',50,170));hz=S.ground('#4a2c6e','#221850');ridge(f,hz-60,60,('#33246a','#4a2c70'),4,depth=70);r=random.Random(8)
    for i in range(46):S.pine(r.uniform(-60,90),r.uniform(52,120),r.uniform(14,22),0,('#3a2e72','#1e1648'),i)
    for x,z in((-17,14),(-13,24),(27,20),(24,30),(-20,34),(32,36)):S.pine(x,z,r.uniform(15,20),0,('#262058','#100c30'),int(x+99))
    MP.tower3(S,9.5,20);T=heading(2.5,0,2,0);S.track(T,-60,60,rail='#b8a8e8');S.draw()
TC=Cam((-10,3.4,-20),(3.5,11.8,14),64,cy=955);TP=(9.5,23.9,20)
def _tfg(f):      # wire fence and tall grass right in front of us
    r=random.Random(21);k='#0a061c'
    for q in(f.c,f.e):
        for y in(2330,2430):q.drawPath(blob([(-80,y+30),(300,y+6),(700,y+22),(1100,y-4),(1420,y+20)],False),ln('#1c1240' if q is f.c else '#000000',6))
    for x,a in((130,-3),(620,4),(1150,-2)):f.save();f.move(x,2900,1,a);cel(f,rect(-17,-680,34,760,4),'#1a1038','#0c0720',None,rim='#6a4aa8');f.restore()
    for q,(n,h,c_) in enumerate(((120,230,'#22164a'),(140,340,'#150d32'),(120,260,k))):
        for i in range(n):
            x=r.uniform(-40,W+40);y=2700+q*70;hh=h*r.uniform(.5,1.1);b=r.uniform(-70,70);f.c.drawPath(poly([(x-9,y+240),(x+b*.4,y-hh*.5),(x+b,y-hh),(x+b*.45+9,y-hh*.45),(x+11,y+240)]),pt(c_))
    wash(f,rect(-40,2860,W+80,400),((0,k),(1,k)),0,2800,0,2900)
def tower(f,t,d,K):
    on=0.;s=[K('g3',i) for i in(0,2,4)]+[K.e('g3')+.1];base=1. if t<s[0]-.35 else .12
    for g,(a,b) in enumerate(zip(s,s[1:])):
        L=(b-a)/3
        for q in range(3):
            if a+q*L<=t<a+q*L+L*(.72 if g==1 else .38):on=1.
    if t>s[3]+.25:base=1.
    lit=max(base,on);p0=TC.pr(TP);k=1+.13*ss(t/d);f.save();f.move(p0[0]*(1-k),(p0[1]+120)*(1-k)+0,k);draw(f,_tbg);c=TC;tp=p0
    if lit<.9:f.c.save();[f.c.drawPath(poly(P),pt('#2a1c50',.75*(1-lit))) for P in [[c.pr((9.5+a*1.72,y,18.28))[:2] for a,y in((-1,23.25),(1,23.25),(1,25.05),(-1,25.05))]]];f.c.restore()
    air(f,tp[0],tp[1],620,'#ffe9a0',.6*lit,light=.45*lit);sw=.5*math.sin(t*.9)
    if lit>.5:
        for x1,q in((-900,1),(2300,-1)):y=tp[1]-240+260*math.sin(t*.8+q);beam(f,tp[0],tp[1],x1,y-170,x1,y+170,'#fff2b8',.72 if x1<0 else .55)
    S=Space(f,c,sun=(-.4,.6,-.5),fog=('#4a3480',50,170));r=random.Random(8)
    def waver(f,X,Y,k):
        w=math.sin(t*7)*.22;cel(f,blob([(X-.2*k,Y,1),(X-.22*k,Y-1.0*k),(X-.12*k,Y-1.4*k),(X+.12*k,Y-1.4*k),(X+.22*k,Y-1.0*k),(X+.2*k,Y,1)]),'#140d2a');cel(f,oval(X,Y-1.55*k,.12*k,.14*k),'#140d2a');limb_=blob([(X+.12*k,Y-1.3*k),(X+(.42+w*.4)*k,Y-1.72*k),(X+(.5+w)*k,Y-2.15*k)],False);f.c.drawPath(limb_,ln('#140d2a',.13*k));f.e.drawPath(limb_,ln('#000000',.13*k))
    S.stand((9.0,22.25,17.7),waver,d=-12)
    for i in range(30):a=r.uniform(0,6.28);q=r.uniform(3.4,8)-.12*t;x,z=9.5+q*math.cos(a),19+q*.8*math.sin(a);S.stand((x,0,z),lambda f,X,Y,k,i=i,x=x:walker(f,X,Y,k,i,t,x>9.5,'reach','#d8509a','#140d2a'))
    for i,(a,y) in enumerate(((-1,5),(1,8),(-1,12.5),(1,2.5))):y+=.35*t;w=3.0-1.7*y/22;S.stand((9.5+a*w,y,20-w-.3),lambda f,X,Y,k,i=i:climber(f,X,Y,k,i+50,t,'#ffb0a0','#140d2a'),d=-3)
    for i,(x,z,v) in enumerate(((-8.6,-13.2,.30),(-5.0,-8.5,.12),(-10.4,-11.4,.42))):S.stand((x+v*t,0,z+.3*t),lambda f,X,Y,k,i=i:walker(f,X,Y,k,i+70,t,False,'reach','#8a4ab0','#0c0820'))
    T=heading(-9+13.5*ss(.12+.88*t/d)-1.0,0,2,0);p=train3d(S,T,1);S.draw();beam(f,p[0],p[1],p[0]+1000,p[1]-70,p[0]+1000,p[1]+230,'#ffe9a0',.6);q=c.pr(T(-2.1,4.4,0));PL.smoke(f,q[0],q[1],20,-520,-260,26,130,'#3a2f74','#a86aa8',3,.7);f.restore();g=1+.05*t/d;f.save();f.move(W/2*(1-g)-26*t/d,2868*(1-g),g,.25*math.sin(t*.8));draw(f,_tfg);f.restore()
    if t>s[0]-.1:
        for g,(ch,x,L) in enumerate((('S',190,((0,14),(24,14),(48,14))),('O',370,((-18,30),(18,30),(54,30))),('S',550,((0,14),(24,14),(48,14))))):
            if t>s[g]-.02:
                text(f,ch,x,560,130,'#5ff2ff',glow='#5ff2ff')
                for q,(o,w) in enumerate(L):
                    if t>=s[g]+q*(s[g+1]-s[g])/3:light(f,rect(x-32+o*1.1,604,w,14,7),'#5ff2ff')
# ================ the plan, projected on a white tabletop
PC=Cam((-6.5,13,-15),(.2,0,.4),46,cy=1230);PR=[(-7.6,-3.6),(-5,-3.3),(-2,-1.8),(1,.6),(4,3.4),(7.6,5.4)]
def _along(R,n=90):
    M=skia.PathMeasure(blob(R,False),False);P=[M.getPosTan(M.getLength()*i/n)[0] for i in range(n+1)];return [(p.x() if callable(getattr(p,'x',None)) else p[0],p.y() if callable(getattr(p,'y',None)) else p[1]) for p in P]
PP=_along(PR);WT='#d4d2de';HX,HZ=-3.7,-1.45;WX,WZ=4.3,3.6
def _table(f):
    grad(f,((0,'#06050f'),(.5,'#0f0c22'),(1,'#050409')));S=Space(f,PC,sun=(-.45,.8,-.4),dark=.62,line='#5a5670');S.box((-8.4,-1.0,-7.2),(8.4,-.25,7.6),'#17141f',d=60);S.face([(-7.6,-.02,-6.4),(7.6,-.02,-6.4),(7.6,-.02,6.8),(-7.6,-.02,6.8)][::-1],'#5a5768',d=50,flat=True,cull=False);S.draw()
def plan(f,t,d,K):
    zk=1+.04*t/d;f.save();f.move(660*(1-zk),1250*(1-zk),zk);still(f,_table);c=PC;S=Space(f,c,sun=(-.45,.8,-.4),dark=.62,line='#5a5670');pj=ss((t-.15)/.5)*(1 if t>.8 or int(t*24)%5 else .4)
    def disc(x,z,r,col,a,g=.5,dd=45,n=48):
        if a>0 and r>.02:Q=[c.pr((x+r*math.cos(q),0,z+r*math.sin(q))) for q in np.linspace(0,6.283,n,endpoint=False)];pp=poly([q[:2] for q in Q]);S.add(dd,lambda:(f.c.drawPath(pp,pt(col,a)),f.e.drawPath(pp,pt(col,a*g))))
    # projected survey grid, drawn over the whole table so the near part is never bare
    for i in range(16):v=-7.5+i;S.line3([(v,.0,-6.3),(v,.0,6.7)],'#3a8ab0',.025,glow=.18*pj,d=47,a=.5*pj);i<14 and S.line3([(-7.5,.0,-6.3+i),(7.5,.0,-6.3+i)],'#3a8ab0',.025,glow=.18*pj,d=47,a=.5*pj)
    for w in(-.12,.12):n=max(2,int(90*ss((t-.5)/1.5)));t>.5 and S.line3([(x+w*.5,.02,z-w) for x,z in PP[:n+1]],'#5ff2ff',.05,glow=.7,d=43)
    n=int(90*ss((t-.5)/1.5))
    for i in range(1,n):(x,z),(x2,z2)=PP[i],PP[min(90,i+1)];l=math.hypot(x2-x,z2-z) or 1;nx,nz_=-(z2-z)/l,(x2-x)/l;S.line3([(x-nx*.2,.01,z-nz_*.2),(x+nx*.2,.01,z+nz_*.2)],'#8ac8e0',.04,d=43.5,minw=2)
    k0=K('k1',5);wh=K('k1',10);t2=K('k2')
    if t>wh:
        a=ss((t-wh)/.4);disc(WX,WZ,3.3*a,'#ffb030',.28*a,.35)
        for i in range(5):
            q=((t-wh)*.42+i/5)%1
            if (t-wh)*.42+i/5-1>=-1+i/5 and q*4.4<(t-wh)*2.4:S.line3([(WX+4.2*q*math.cos(e),.01,WZ+4.2*q*math.sin(e)) for e in np.linspace(0,6.284,48)],'#ffd45a',.08,glow=.9*(1-q),d=44,a=1-q)
    if t>t2-.2:disc(HX+.1,HZ-1.05,2.3*pop((t-t2+.2)/.5),'#20c8e8',.26,.35)
    for a,b in(((-1.9,0,-5.4),(.8,1.1,-3.6)),((1.8,0,-3.6),(3.6,.8,-2.2)),((-6.4,0,1.0),(-4.2,1.3,2.8)),((-2.6,0,2.6),(-.6,.9,4.2)),((4.6,0,-.6),(6.4,1.0,.8)),((-6.8,0,4.2),(-5.2,.8,5.6))):S.box(a,b,WT);S.box((a[0]-.1,b[1],a[2]-.1),(b[0]+.1,b[1]+.12,b[2]+.1),WT)
    hot=t>t2-.2;[S.box((HX+a-.06,0,HZ+b-.06),(HX+a+.06,1.3,HZ+b+.06),WT) for a in(-.5,.5) for b in(-.4,.4)];S.box((HX-.7,1.3,HZ-.55),(HX+.7,2.6,HZ+.55),['#bfeef6','#d4d2de','#8fd8e8','#d4d2de','#d4d2de','#d4d2de'] if hot else WT);A=[(HX+a*.8,2.6,HZ+b*.65) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];S.solid([[A[i],A[(i+1)%4],(HX,3.2,HZ)] for i in range(4)],WT)
    q=8+24*ss((t-t2+.3)/2.2);i=int(q);(x,z),(x2,z2)=[tuple(PP[min(90,j)][m]*(1-q%1)+PP[min(90,j+1)][m]*(q%1) for m in(0,1)) for j in(i,i+3)];an=math.degrees(math.atan2(z2-z,x2-x));G=heading(0,0,0,an);s_=.13;T=lambda l,h,w:(x+G(l,h,w)[0]*s_,.03+h*s_,z+G(l,h,w)[2]*s_);train3d(S,T,0,lamp=False,white=True)
    S.tube((WX,0,WZ),(WX,.9,WZ),.07,.07,WT,n=10);S.tube((WX,.9,WZ),(WX,1.35,WZ),.17,.13,'#ffe0a0' if t>wh else WT,n=12);r=random.Random(6)
    for i in range(38):         # figurines: scattered over the yard, then drawn to the whistle
        x0,z0=r.uniform(-7,6.8),r.uniform(-6,6.2);a=r.uniform(0,6.28);q=r.uniform(.6,2.7);x1,z1=WX+q*math.cos(a),WZ+q*math.sin(a);dist=math.hypot(x1-x0,z1-z0);u=ss((t-wh-.15*dist/3)/(1.2+dist*.33));X_,Z_=x0+(x1-x0)*u,z0+(z1-z0)*u;mv=0<u<1
        if t<k0-.2+i*.02:continue
        S.stand((X_,0,Z_),lambda f,X,Y,k,i=i,mv=mv,l=X_>x1 or (not mv and X_>WX):walker(f,X,Y,k*.40,i,t if mv else 0,l,'reach' if t>wh else 'walk','#ff7a5a','#ffffff',sp=8),d=-.1)
    TN[0]=.14;S.draw();TN[0]=1.;cel(f,rect(560,-20,200,120,18),'#1c1928','#0e0c16','#3a3648',5);light(f,oval(660,96,40,16),'#ffffff',a=pj);e=[c.pr(q) for q in((-7.6,0,-6.4),(7.6,0,-6.4),(7.6,0,6.8),(-7.6,0,6.8))]
    [f.c.drawPath(poly([(660,96),e[a][:2],e[b][:2]]),skia.Paint(Shader=lin(660,96,660,1500,((0,'#bfe8ff',.16*pj),(1,'#bfe8ff',.015*pj))),AntiAlias=True)) for a,b in((0,1),(1,2),(3,0))]
    text(f,'THE PLAN',W/2,400,120,'#5ff2ff',glow='#2a90a0')
    q=c.pr((WX,1.4,WZ));t>wh-.1 and TR.tag(f,'1. BLOW THE WHISTLE','they walk to the sound',610,570,q[0],q[1],col='#ffd45a',size=58,end='r');q=c.pr((HX,3.2,HZ));t>t2+.3 and TR.tag(f,'2. FILL THE TENDER','June shovels, I drive',84,760,q[0],q[1],size=58,end='l')
    if t>K('k2',3)-.1:
        a=pop((t-K('k2',3)+.1)/.35);w=max(0,t-K('k2',4)-.3);s=360-int(w*3);f.save();f.move(985,1690,a);cel(f,rect(-265,-165,530,265,24),'#160c1e',None,'#ff4a3a',5);text(f,f'{s//60}:{s%60:02d}',0,8,180,'#ff5a4a',glow='#ff3a30');text(f,'before they come back',0,72,48,'#ffd98a',name='semi');f.restore()
    f.restore()
# ================ first light
def _dsky(f):
    grad(f,((0,'#2a3272'),(.16,'#6a5aa0'),(.30,'#e08a9a'),(.40,'#ffc08a'),(.46,'#ffe6b8'),(1,'#8a6a90')));PL.stars(f,26,420,7);air(f,880,1230,700,'#ffd890',.55,light=.12);f.c.drawCircle(880,1240,80,pt('#fffbe8'));f.e.drawCircle(880,1240,80,pt('#ffe8a8',.45));PL.cloud(f,300,560,1000,'#a878b0','#ffc8a0',4);PL.cloud(f,1080,800,900,'#d890a8','#ffdcb0',6)
def _r(f,i):
    y,a,cs,s,mi=((1330,70,('#d898a8','#ffd0b0'),3,'#ffe0c0'),(1430,100,('#b078a0','#f0a8a0'),7,'#ffd0b8'),(1560,120,('#805a92','#c8809a'),12,'#f8b8b0'))[i];f.save();ridge(f,y,a,cs,s,depth=500);f.restore();air(f,300,y+150,900,mi,.55,.22);air(f,1100,y+120,700,mi,.4,.2)
DR=random.Random(12);DT=[(DR.uniform(-150,230),DR.uniform(14,120),DR.uniform(13,21),i) for i in range(210)]+[(DR.uniform(-150,230),DR.uniform(-34,-9),DR.uniform(12,18),i+300) for i in range(60)]
def dawn(f,t,d,K):
    u=t/d;f.c.clear(0xff8a6a90);still(f,_dsky,dy=-260);dx=-90*u
    for i in range(3):f.save();f.move(dx*(.25+.3*i),-260);draw(f,_r,i);f.restore()
    x0=-6+9.5*t;o_=7-19*u;c=Cam((x0+o_-20+4*u,15+2.5*u,-56),(x0+o_,13.5,8),46,cy=1050);S=Space(f,c,sun=(.6,.4,.5),fog=('#e8a0a4',55,190))
    up=lambda z:0 if -7<z<7 else (-.40*(-7-z) if z<0 else -.55*(z-7))        # the line runs along a shelf high on the mountainside
    def slope(z0,z1,a):S.face([(x0-190,up(z0),z0),(x0+260,up(z0),z0),(x0+260,up(z1),z1),(x0-190,up(z1),z1)],a,d=900-z1*.01,flat=True,cull=False,line=False)
    slope(7,90,'#6a4a78');NR=random.Random(5);near=[(NR.uniform(-150,230),NR.uniform(-40,-28),NR.uniform(14.5,20),i+900) for i in range(270)]
    for bx,z,h,i in DT:
        if z>0:x=x0-150+((bx-x0+150)%380);z=9+(z-14)*.62;S.pine(x,z,h,up(z),('#7a4c80','#4a3064') if z>30 else ('#5c3f74','#35244e'),i)
    S.draw();[slope(*q) for q in((-7,7,'#a47c80'),(-70,-7,'#8a5a78'))];S.track(heading(x0,0,0,0),-80+(-x0)%1.24,90,step=1.24,rail='#ffe8c8',tie='#5a4058');T=heading(x0,.05,0,0);p=train3d(S,T,2)
    S.draw();b_=c.pr((x0+o_,0,-7))[1];[q.drawRect(skia.Rect.MakeLTRB(0,b_+40,W,H),skia.Paint(Shader=lin(0,b_+40,0,H,((0,'#ffb088',.34*g_),(.35,'#c07a90',.15*g_),(1,'#2a1a48',.8*g_))))) for q,g_ in((f.c,1),)]
    for bx,z,h,i in near:x=x0-150+((bx-x0+150)%380);S.pine(x,z,h,up(z),('#3a2858','#160e2a'),i)
    q=c.pr(T(-2.1,4.4,0));S.add(48.,lambda:PL.smoke(f,q[0],q[1],34,-760,-330,12,130,'#f0c8c8','#fff0e0',4,.75));S.draw()
    for i in range(3):air(f,(200+i*520+60*t*(1+i*.3))%1900-250,2130+i*190,760,'#ffd8c0',.34,.2)
    for i in range(9):bx,by=250+i*58+30*t+18*math.sin(i*2),620-abs(i-4)*26+10*math.sin(t+i);w=22*(.35+.65*abs(math.sin(t*4+i)));f.c.drawPath(blob([(bx-26,by-w*.6),(bx-10,by-w*.4),(bx,by),(bx+10,by-w*.4),(bx+26,by-w*.6)],False),ln('#3a2a5a',5))
# ================ the whistle behind us
def _zsky(f):grad(f,((0,'#10103a'),(.22,'#3a2a78'),(.36,'#a04a8e'),(.46,'#f07a70'),(.52,'#ffc27a')));PL.stars(f,90,700,3);PL.cloud(f,980,520,900,'#5a3c8a','#ff8a8a',3);PL.cloud(f,250,820,800,'#8a4a90','#ffb080',9)
def _zrid(f,hz):ridge(f,hz-50,90,('#7a3f86','#c06a86'),15,depth=70)
VT=random.Random(4);VP=[(z*1.55,(-1)**z*VT.uniform(7.2,11+z*.16),VT.uniform(14,22),z) for z in range(110)];VD=[(VT.uniform(5,70),VT.choice((-1,1))*VT.uniform(2.0,5.2),i) for i in range(26)]
def _back(f,q,zt,red,shake=0.):        # q = time on the line, zt = distance of the other train
    still(f,_zsky);bx=lambda z:-max(0,z-46)**2/210;b=math.sin(q*13)*.012+shake*math.sin(q*47)*.03;c=Cam((.02*math.sin(q*2.1),2.9+b,0),(0,1.6+b,14),66,cy=1560);S=Space(f,c,sun=(0,.4,1),fog=('#b85a80',30,170));hz=S.ground('#7a4674','#3a2150');draw(f,_zrid,round(hz));v=6.5*q;st=.7
    for i in range(150):
        z=1.4+(i*st+v)%(105)
        if z<62:x=bx(z);S.box((x-1.25,-.22,z-.11),(x+1.25,-.06,z+.11),mix('#4a2e50','#5c3a60',i%2*.5),d=z+4)
    zs=[1.2,2,3,4.5,6,8,10,13,16,20,24,29,34,40,46]+[46+j*5 for j in range(1,16)];[S.line3([(bx(z)+w,0,z) for z in zs],'#ffcaa0',.075) for w in(-.72,.72)]
    for z0,x,h,i in VP:z=3+(z0+v)%170;S.pine(x+bx(z),z,h,0,('#46296a','#170f30'),i)
    for z0,x,i in VD:
        z=5+(z0+v*.88)%66;S.stand((x+bx(z),0,z),lambda f,X,Y,k,i=i,x=x:walker(f,X,Y,k,i+9,q,x>0,'walk' if i%2 else 'reach','#ff8a6a','#22123a'))
    if zt<115:
        an=math.degrees(math.atan2(-1,(bx(zt)-bx(zt-1.))*-1)) if zt>46 else -90;D=heading(bx(zt),0,zt,an);p=train3d(S,D,1,pal=dict(boiler='#1a1024',cab='#1a1024',dark='#0e0814',red='#4a1424',steel='#2a1c34',brass='#3a2434',roof='#1a1024'),lit='#ff3a2a',lamp=False)
    else:p=c.pr((bx(zt),3.2,zt))
    S.box((-1.4,1.0,1.55),(1.4,1.16,2.0),'#5c2636',d=.6);[S.box((x-.03,1.16,1.95),(x+.03,2.15,2.0),'#7a3040',d=.5) for x in np.linspace(-1.3,1.3,9)];S.box((-1.4,2.15,1.92),(1.4,2.24,2.04),'#a04a4a',d=.4)
    r=min(150,max(7,.22*c.k/max(1,p[2])))
    S.add(1.2,lambda:(air(f,p[0],p[1],r*10+60,'#ff4a3a',.5*red,light=.4*red),light(f,oval(p[0],p[1],r,r),'#fff0e0',a=red),air(f,p[0],p[1],r*2.4,'#ff8a70',.6*red,light=.5*red)))
    S.draw()
    if zt<115:s=c.pr(D(-2.1,4.5,0));PL.smoke(f,s[0],s[1],16,60,-9*c.k/max(8,p[2])*.9,r*1.4,r*5,'#2a1636','#a03040',3,.8)
    return p,r
def behind(f,t,d,K):
    w=t-K.e('n2')-.22;p,r=_back(f,t,150-108*ss((t-.3)/max(1,d-.3))**.8,ss((t-K('n2',3))/.8))
    if w>-.02:
        a=max(0,1-w/1.5);j=1+.12*math.sin(w*60);air(f,p[0],p[1],760*j,'#ff3a2a',.75*a,light=.6*a);light(f,oval(p[0],p[1],r*(1+1.2*a),r*(1+1.2*a)),'#fff4e8');[q.drawRect(skia.Rect.MakeXYWH(p[0]-700*a,p[1]-3,1400*a,6),pt('#ffb0a0',.8*a)) for q in(f.c,f.e)]
        PL.smoke(f,p[0]+r*1.2,p[1]-r*2.6,14,60+90*w,-150-330*min(1,w*1.6),r*1.3,r*3+70*min(1,w*1.5),'#ffd0c0','#ffffff',8,.85*max(.15,1-w/1.8))
def end(f,t,d,K):
    q=t-K('n2')+.35;t0=K('n3',7);u=cl(t/(d-.7));zt=42-29*u**1.5
    if t<d-.7:
        p,r=_back(f,q,zt,1.,shake=u);air(f,p[0],p[1],1900,'#ff2a20',.26*u,1.3,light=.14*u)
        if t>t0-.02:
            a=t-t0;k=1+1.6*(1-ss(a/.22))+.025*a;f.save();f.move(W/2+(math.sin(a*70)*16*max(0,1-a/.5)),780,k);title(f,'PART TWO?',0,60,204,glow='#ff2a30');f.restore();a<.21 and f.c.drawRect(skia.Rect.MakeWH(W,H),pt('#ffffff',.55 if a<.075 else .55*(.21-a)/.135))
    else:
        w=(t-d+.7)/.7;x,y=W/2,1330;a=1-ss((w-.75)/.25);air(f,x,y,520,'#ff2a20',.75*a,light=.6*a);light(f,oval(x,y,74,74),'#ffe8e0',a=a)
