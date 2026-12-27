"""Shots: fire, talk, yard, valve, family. June and Sam meet; the yard; the steam."""
from geo import *
from functools import lru_cache
import people as PP,people3 as P3,places as PL
from people import FIRE,NIGHT,hand,head,bust,stroke
from people3 import person,moss,dead,room,night_window,shadow,POSE
LS=skia.SamplingOptions(skia.FilterMode.kLinear)
sm=lambda a,b,t:(lambda u:u*u*(3-2*u))(max(0,min(1,(t-a)/(b-a))))
lerp=lambda a,b,u:tuple(lerp(x,y,u) for x,y in zip(a,b)) if isinstance(a,tuple) else a+(b-a)*u
def cached(fn):      # paint once, reuse as pictures of both canvases
    @lru_cache(None)
    def g(*a):F=Frame();r=fn(F,*a);return F.S.makeImageSnapshot(),F.E.makeImageSnapshot(),r
    def put(f,*a):s,e,r=g(*a);f.c.drawImage(s,0,0,LS);f.e.drawImage(e,0,0,LS);return r
    return put
def blink(t,o=0.,p=2.7):u=(t+o)%p;return .06+.9*max(0,1-abs(u-.1)/.09)
def talkm(t,K,l,n):       # mouth opening while line l (n words) is being said
    if not K(l)-.03<t<K.e(l):return 0.
    i=max(j for j in range(n) if K(l,j)<=t+.03);u=t-K(l,i);return max(.08,.62*abs(math.sin(u*13+i))*(1 if u<.45 else .2))
def flick(t):return .5+.5*(.5*math.sin(t*9.1)+.3*math.sin(t*17.3+1)+.2*math.sin(t*31+2))
def zoom(f,k,cx=W/2,cy=1150,dx=0,dy=0,rot=0):
    f.save()
    for q in(f.c,f.e):q.translate(cx+dx,cy+dy);q.rotate(rot);q.scale(k,k);q.translate(-cx,-cy)
_eye=PP.eye
def eye2(f,P,x,y,w,h,iris,look=0.,lid=0.,far=False):      # properly shut when the lid is down
    if lid<.8:return _eye(f,P,x,y,w,h,iris,look,lid,far)
    f.c.drawPath(blob([(x-w*.62,y+h*.02,1),(x-w*.2,y+h*.26),(x+w*.2,y+h*.27),(x+w*.54,y+h*.14,1),(x+w*.2,y+h*.13),(x-w*.2,y+h*.12)]),pt(P['hl']));stroke(f,[(x-w*.36,y-h*.22),(x,y-h*.30),(x+w*.3,y-h*.2)],P['skinS'],3.4)
def shut(fn):
    def g(f,t,d,K):
        o=PP.eye;PP.eye=eye2
        try:fn(f,t,d,K)
        finally:PP.eye=o
    return g
@lru_cache(None)
def strip(w,h,n,c,seed):      # a long row of pines, painted once
    S_=skia.Surface(int(w),int(h*1.1)+30);f=Frame.__new__(Frame);f.c=S_.getCanvas();f.e=skia.Surface(4,4).getCanvas();pines(f,int(h*1.1)+20,n,h,c,seed,0,w);return S_.makeImageSnapshot()
# ---------------- the car
CR=Cam((0,1.15,-2.0),(0,1.15,3),72,cy=1200)
@cached
def car(f,sx,bench,full):
    C=CR;room(f,C,2.8,2.3,-1.9,4.2,('#6a3434','#1a0c1c'),('#7a4430','#1c0f18'),('#4a2834','#140a18'),'#2a141c',10);S=Space(f,C,sun=(0,.3,.9),dark=.5)
    for s in(-1,1):
        S.box((s*1.38 if s<0 else 1.0,1.55,1.9),(-1.0 if s<0 else 1.38,1.60,3.9),'#8a5234')
        for i,(z,h,c) in enumerate(((2.2,.20,'#a83c34'),(2.6,.26,'#4a6a9a'),(3.1,.18,'#b08a3a'),(3.5,.24,'#5a7a5a'))):S.tube((s*1.19,1.60,z),(s*1.19,1.60+h,z),.09,.09,c,n=10)
    S.box((sx-.30,0,2.5),(sx+.30,.10,3.1),'#2a2034');S.tube((sx,.1,2.8),(sx,.92,2.8),.27,.25,'#40364f',n=16);S.tube((sx,.92,2.8),(sx,2.3,2.8),.07,.07,'#2c2438',n=8)
    if bench=='two':
        for s in(-1,1):S.box((s*.95-.3,0,1.25),(s*.95+.3,.44,1.95),'#a0683c')
    else:S.box((-1.15,0,1.25),(.1,.44,1.95),'#a0683c')
    if full:
        for x,z in((1.12,1.9),(1.12,2.6),(1.02,1.25)):
            S.box((x-.3,0,z-.28),(x+.3,.5,z+.28),'#8a5a38');r=random.Random(int(z*10))
            for i in range(9):a,b=x+r.uniform(-.22,.18),z+r.uniform(-.2,.15);S.box((a,.48,b),(a+.13,.57+r.random()*.09,b+.12),'#241c30')
        S.box((.8,.5,1.95),(1.3,.95,2.4),'#7a4c34')
    p=C.pr((sx,.48,2.52));K=C.k/p[2];air(f,p[0],p[1],2.6*K,'#ff8a34',.6,light=.3);S.draw();return p[0],p[1],K
def window(f,t,sx,x0=-.52,x1=.52):       # the forest going by
    C=CR;a,b=C.pr((x0,1.95,4.18)),C.pr((x1,1.2,4.18));R=rect(a[0],a[1],b[0]-a[0],b[1]-a[1],14);w,h=b[0]-a[0],b[1]-a[1];p,q=C.pr((sx-.075,1,2.8))[0],C.pr((sx+.075,1,2.8))[0]
    [(z.save(),z.clipRect(skia.Rect.MakeLTRB(p,0,q,H),skia.ClipOp.kDifference,True)) for z in(f.c,f.e)]
    def g():
        f.c.drawPath(R,skia.Paint(Shader=lin(0,a[1],0,b[1],((0,'#121a4c'),(1,'#5a6ab0')))));moon(f,a[0]+w*.76,a[1]+h*.26,h*.09)
        for sp,hh,c,n in((90,.62,('#2c3c78','#18204c'),40),(420,.95,('#121a40','#080c22'),20)):
            im=strip(round(w*8),round(h*hh),n*2,c,n);f.c.drawImage(im,a[0]-(t*sp)%(w*6),b[1]+4-h*hh*1.1,LS)
    inside(f,R,g);f.c.drawPath(R,ln('#170b14',26));f.c.drawPath(R,ln('#8a5638',15));f.c.drawPath(R,ln('#c98a58',4));f.restore() if 0 else [z.restore() for z in(f.c,f.e)]
def stove(f,t,o,g=1.):
    x,y,K=o;v=(.75+.25*flick(t))*g;air(f,x,y,(.95+.12*flick(t*1.3))*K,'#ff8a34',.55*v,light=.32*v);D=rect(x-.15*K,y-.14*K,.30*K,.26*K,10);light(f,D,mix('#7a2410','#ff8a24',v))
    def fl():
        for i in range(5):h=.06+.09*abs(math.sin(t*7+i*2.1)+.3*math.sin(t*19+i));f.c.drawPath(blob([(x-.17*K+i*.07*K,y+.13*K,1),(x+(-.125+i*.07+.012*math.sin(t*11+i))*K,y+(.12-h*1.25)*K,1),(x-.08*K+i*.07*K,y+.13*K,1)]),pt('#ffd050' if i%2 else '#ffe89a'))
    inside(f,D,fl);f.c.drawPath(D,ln('#140c1c',8));[f.c.drawLine(x+q*K,y-.14*K,x+q*K,y+.12*K,ln('#140c1c',6)) for q in(-.05,.05)]
def lantern(f,t,x=.0,z=1.0,L=.34):
    a=CR.pr((x,2.28,z));K=CR.k/a[2];th=.10*math.sin(t*2.6)+.03*math.sin(t*5.7);f.save();f.move(a[0],a[1],1,math.degrees(th));f.c.drawLine(0,0,0,L*K,ln('#1a0c14',6));y=L*K;air(f,0,y+.1*K,.55*K,'#ffc060',.45,light=.3);light(f,rect(-.055*K,y+.02*K,.11*K,.15*K,8),'#ffe0a0');cel(f,rect(-.07*K,y-.02*K,.14*K,.045*K,5),'#4a3a4c',None,'#120a14',4);cel(f,rect(-.07*K,y+.165*K,.14*K,.04*K,5),'#4a3a4c',None,'#120a14',4);f.restore()
def front(f,seed=1,col='#1a0c16'):      # dark crates and coal close to the camera, so the bottom of the frame has depth
    for x,y,w,h in((-120,2170,440,800),(1010,2120,470,800),(270,2400,360,600)):
        cel(f,rect(x,y,w,h,8),'#3c2028','#1c0f1a','#0a050a',7,off=(8,16),rim='#c86a38',rimoff=(0,-7));[f.c.drawLine(x,y+q,x+w,y+q,ln('#12080e',6)) for q in(120,240,360,480)]
    r=random.Random(seed)
    for i in range(13):x=300+i%7*48+r.uniform(-10,10);cel(f,poly([(x-14,2410),(x,2360-i//7*34),(x+38,2352-i//7*30),(x+56,2410)]),'#2a2036','#120b1a','#07040a',4,off=(6,12),rim='#d87a40',rimoff=(0,-4))
def capsule(f,x0,y0,x1,y1,w,P=FIRE,off=(-3,-4),lw=4):
    d=math.hypot(x1-x0,y1-y0) or 1;ux,uy=(x1-x0)/d*w*.5,(y1-y0)/d*w*.5;nx,ny=-uy,ux;cel(f,blob([(x0+nx,y0+ny),(x0-ux,y0-uy),(x0-nx,y0-ny),(x1-nx,y1-ny),(x1+ux,y1+uy),(x1+nx,y1+ny)]),P['skin'],P['skinS'],P['skinL'],lw,off=off)
def grip(f,x,y,k,rot,flip=False,P=FIRE):      # fist closed round a bar that runs along local y through the origin; wrist toward -x
    PP.at(f,x,y,k,rot,flip);cel(f,blob([(-128,-34),(-80,-50),(-30,-58),(4,-50),(10,0),(2,50),(-34,56),(-80,42),(-128,34)]),P['skin'],P['skinS'],P['skinL'],5,off=(8,-10))
    capsule(f,-46,50,14,64,27,P);[capsule(f,-22,-42+i*27,34-3*abs(i-1.2),-44+i*28,27,P,(4,-5)) for i in range(4)];f.restore()
def can(f,X,Y,k,x,h,sp=False,up=0.,hb=(0,0)):
    P3._in(f,X,Y,k,False);cel(f,rect(x+6,-h-34,46,58,6),'#b8b4c8','#6a6484','#1a1224',4,off=(-10,0));cel(f,rect(x+6,-h-18,46,28),'#c8443a','#7a1e2c',None,off=(-10,0));f.c.drawPath(oval(x+29,-h-34,23,6),pt('#5a2418'));[capsule(f,x+2,-h-26+i*13,x+34-3*i,-h-25+i*13,12,lw=3) for i in range(4)]
    if sp:
        a,b=hb[0]+14,-hb[1]-6;c,e=lerp((x+32.,-h-40.),(40.,-466.),up);g=math.hypot(c-a,e-b) or 1;f.c.drawLine(a-(c-a)/g*16,b-(e-b)/g*16,c,e,ln('#1a1224',9));f.c.drawLine(a-(c-a)/g*16,b-(e-b)/g*16,c,e,ln('#d8d4e8',5));cel(f,oval(c,e,10,7),'#e8e4f4' if up<.5 else '#c87a4a',None,'#1a1224',3);[capsule(f,a-12,b-8+i*10,a+9,b-6+i*10,10,lw=3) for i in range(3)]
    f.restore()
@shut
def fire(f,t,d,K):
    sw=6*math.sin(t*2.1);f.c.drawRect(skia.Rect.MakeWH(W,H),pt('#3a1a18'));zoom(f,1.10+.06*sm(0,d,t),660,1240,sw*.6,-120+3*math.sin(t*6.3),.25*math.sin(t*1.7));o=car(f,0.,'two',False);window(f,t,0.);stove(f,t,o);lantern(f,t)
    C=CR;e0=K('i2');ea=sm(e0-.5,e0-.1,t);ch=ea*(1-sm(K('i2',6)-.2,K('i2',6)+.3,t));up=ch*(.5+.5*math.sin((t-e0)*5.2));le=sm(K('i2',5)-.1,K('i2',5)+.7,t);b=2.5*math.sin(t*2.3)
    POSE['sd_j']=dict(POSE['sit'],neck=(8+46*le,428+b-14*le),ar=(lerp(((34,304),(118,296)),lerp(((92,330),(146,330)),((104,360),(74,452)),up),ch),((62,310),(126,300))));POSE['sd_s']=dict(POSE['sit'],neck=(8+14*le,428-b),ar=(((34,304),(118,296+8*math.sin(t*1.9))),((62,310),(130,290))))
    s=C.pr((.88,0,1.45));k=C.k/s[2];shadow(f,s[0]-.25*k,s[1],.5*k);person(f,s[0],s[1],k,'sam','sd_s',True,FIRE,off=(12,-2),blanket='#3f5f9a',mood='soft',lid=blink(t,1.1),hrot=-3*math.sin(t*.9)-3*le)
    j=C.pr((-.86,0,1.45));shadow(f,j[0]+.25*k,j[1],.5*k);person(f,j[0],j[1],k,'june','sd_j',False,FIRE,off=(12,-2),blanket='#b0583a',mug=ch<.02 and le<.02,mood='soft',lid=blink(t),mouth=.35*up+(.45*abs(math.sin(t*11)) if t>K('i2',6) and t<K.e('i2') else 0),hrot=6*ch*(1-up)+2*math.sin(t*1.1)-3*le)
    if ch>=.02 or le>=.02:can(f,j[0],j[1],k*.933,126,300,ch>.05,up,POSE['sd_j']['ar'][0][1])
    m=C.pr((.02,0,1.15));k=C.k/m[2];shadow(f,m[0],m[1],.55*k);moss(f,m[0],m[1],k,'lie',P=FIRE,off=(6,10),hrot=-10*sm(e0,e0+.6,t)+1.5*math.sin(t*2))
    f.restore();front(f);air(f,660,2868,900,'#0a0510',.5,.35)
# ---------------- close-ups
@cached
def cubg(f,side):
    grad(f,((0,'#1c0d1a'),(.35,'#5a2a2c'),(.62,'#8a4430'),(1,'#2a121c')));x=110 if side<0 else 760
    for i in range(9):f.c.drawLine(i*170-30,0,i*170-30+(20 if side<0 else -20),H,ln('#2a1220',9,.8))
    f.c.drawPath(rect(0,250,W,46),pt('#2a1420'));air(f,W/2+side*-520,1900,1300,'#ff8a34',.6,light=.12)
def cuwin(f,t,x,y,w,h):
    R=rect(x,y,w,h,26)
    def g():
        f.c.drawPath(R,skia.Paint(Shader=lin(0,y,0,y+h,((0,'#141c52'),(1,'#5a6ab0')))));moon(f,x+w*.7,y+h*.24,50)
        for sp,hh,c,s in((160,.6,('#2c3c78','#18204c'),3),(700,.95,('#141c44','#080c22'),4)):im=strip(round(w*5.6),round(h*hh),26,c,s);f.c.drawImage(im,x-(t*sp)%(w*4),y+h+20-h*hh*1.1,LS)
    inside(f,R,g);f.c.drawPath(R,ln('#170b14',52));f.c.drawPath(R,ln('#7a4830',32));f.c.drawPath(R,ln('#c98a58',7))
def cu(f,t,who,k,x,y,flip,mood,mouth,lid,rot,dark=0.):
    s=-1 if flip else 1;P=FIRE;cubg(f,-s);cuwin(f,t,(700 if s<0 else 60),430,560,760);b=6*math.sin(t*2.2);v=flick(t);air(f,660+s*620,1700,1100,'#ff9a40',(.32+.12*v)*(1-dark),light=.12)
    o=(26,10);bust(f,P,who,x,y+b+10,k,flip,off=o,low=1100);head(f,P,who,x,y+b,k,rot,flip,sway=9*math.sin(t*1.6),mood=mood,mouth=mouth,lid=lid,look=.06+.022*math.sin(t*1.9)+.012*math.sin(t*4.3),off=(34,8),rimoff=(6,-3))
    PP.at(f,x,y+b,k,rot,flip);w=7*math.sin(t*2.3)+4*math.sin(t*3.9)
    if who=='june':[stroke(f,q,P['june'],5) for q in([(98,-168),(134,-90),(138+w*.6,-10),(128+w,60)],[(-128,-60),(-150-w*.3,40),(-140-w,140)])]
    else:[stroke(f,q,P['sam'],6) for q in([(-20,-150),(-2+w*.4,-100),(10+w,-52)],[(60,-160),(84+w*.4,-104),(80+w,-60)])]
    f.restore();q=((t*.55+.2)%1.25)*2400-500;[z.drawPath(poly([(q,0),(q+330,0),(q+30,H),(q-300,H)]),skia.Paint(Shader=lin(q-140,0,q+240,60,((0,'#ffc890',0),(.5,'#ffc890',.17*(1-dark)*m),(1,'#ffc890',0))),BlendMode=skia.BlendMode.kPlus,AntiAlias=True)) for z,m in((f.c,1),(f.e,.25))]
@shut
def talk(f,t,d,K):
    c1=K('j2')-.22;c2=K('j3')-.35
    if t<c1:
        u=t/c1;zoom(f,1+.06*u,660,1100,4*math.sin(t*2),3*math.sin(t*5));cu(f,t,'june',2.25,600,1060,False,'soft',talkm(t,K,'j1',14),blink(t,.6),-2+3*math.sin(t*1.3));f.restore()
        for i in range(3):q=(t*.35+i/3)%1;air(f,1010+40*math.sin(q*7+i),1800-q*520,70+90*q,'#ffe6d0',.22*math.sin(q*math.pi))
    elif t<c2:zoom(f,1.02,660,1100,4*math.sin(t*2),3*math.sin(t*5));cu(f,t,'sam',2.25,720,1060,True,'calm',talkm(t,K,'j2',4),blink(t,2.0),2+1.5*math.sin(t*1.5));f.restore()
    else:
        u=(t-c2)/max(.1,d-c2);zoom(f,1+.07*u,640,1100,3*math.sin(t*2),2*math.sin(t*5));cu(f,t,'june',2.62,610,1080,False,'tense',talkm(t,K,'j3',4)*.7,.10 if u<.8 else blink(t,0),-3,.7*u);f.restore();a=.30+.40*u
        f.c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=lin(0,0,1000,0,((0,'#080414',min(.95,a+.35)),(.45,'#080414',a),(1,'#080414',a*.35)))));f.e.drawRect(skia.Rect.MakeWH(W,H),pt('#000000',.5*u))
@shut
def family(f,t,d,K):
    P=FIRE;u=sm(0,d,t);DX,DY,_=CR.pr((.52,.48,2.52));f.c.drawRect(skia.Rect.MakeWH(W,H),pt('#3a1a18'));zoom(f,1.12-.10*u,600,1250,4*math.sin(t*1.9),3*math.sin(t*5.1),.2*math.sin(t*1.5));f.save()
    for z in(f.c,f.e):z.translate(1120,1140);z.scale(1.4,1.4);z.translate(-DX,-DY)
    o=car(f,.52,'one',True);window(f,t*1.4,.52,-.75,.30);stove(f,t,o);f.restore();v=flick(t);air(f,1100,1300,900,'#ff9a40',.30+.10*v,light=.12);b=4*math.sin(t*1.7);kw=dict(off=(34,8),rimoff=(6,-3))
    cel(f,rect(-60,1130,1010,720,20),'#6a3c30','#33182a','#140a14',7,off=(20,-10));[f.c.drawLine(-60,y,950,y,ln('#2a1420',6)) for y in(1300,1480,1660)]
    bust(f,P,'sam',650,880+b,.74,False,off=(28,10),low=900);head(f,P,'sam',655,872+b,.74,5+2.5*math.sin(t*.8),False,sway=5*math.sin(t*1.6),mood='soft',lid=min(1,blink(t,.3)+.2),**kw)
    bust(f,P,'june',330,1010-b*.7,.68,False,off=(28,10),low=900);head(f,P,'june',392,962-b*.7,.68,19+1*math.sin(t*1.7),False,sway=4*math.sin(t*1.3),mood='soft',lid=1.,**kw)
    q=b*1.2;B=blob([(-40,1290),(60,1236),(200,1270+q),(330,1316+q),(470,1300+q),(610,1256+q),(760,1270+q),(880,1216),(960,1290),(1010,1470),(1070,1640),(1050,1850,1),(-60,1860,1)]);cel(f,B,'#c0623e','#6a2a34','#26101a',8,off=(26,-14),rim='#ffc070',rimoff=(6,5))
    def st():
        for y in(1420,1640,1700,1770):stroke(f,[(-60,y),(200,y+34+q),(420,y+18),(640,y+30),(860,y),(1100,y+60)],'#eaa868' if y!=1420 else '#5a2a4a',11)
        for x,y in((250,1500),(560,1480),(800,1500)):stroke(f,[(x,y),(x+26,y+130),(x+6,y+300)],'#6a2a34',8)
    inside(f,B,st);cel(f,blob([(-40,1290),(60,1236),(200,1270+q),(330,1316+q),(470,1300+q),(610,1256+q),(760,1270+q),(880,1216),(900,1262),(770,1322+q),(620,1310+q),(470,1356+q),(320,1372+q),(190,1326+q),(60,1290),(-40,1340)]),'#d67a4c','#8a3a3a','#26101a',6,off=(10,-10))
    PP.dog(f,P,985,1560+3*math.sin(t*2),.74,flip=True,off=(-26,12),rot=-6-3*math.sin(t*1.2),open_=0);cel(f,rect(770,1950,640,960,10),'#4a2830','#24121e','#0a050a',7,off=(10,16),rim='#c86a38',rimoff=(0,-7));[f.c.drawLine(770,y,1400,y,ln('#160a10',6)) for y in(2070,2190,2310)]
    f.restore();front(f,2);air(f,660,2868,900,'#0a0510',.5,.35)
# ---------------- the yard
CY=Cam((-3.4,6.0,-10.4),(-1.5,3.0,.6),54,cy=1130)
@cached
def yardbg(f):
    grad(f,((0,'#070622'),(.2,'#1a1450'),(.34,'#5a2a6e'),(.42,'#b04a6e')));PL.stars(f,90,700,4);S=Space(f,CY,sun=(-.4,.7,-.6),fog=('#4a2a60',18,90),dark=.5);S.ground('#4a2c5c','#24163c');[S.pine(-40+i*4.2,44+i%3*7,15+i%4*2,seed=i) for i in range(22)]
    S.box((-9,0,26),(-2,9,33),'#3c2c58');S.box((7,0,20),(12,5,26),'#453060')
    for x,z in((3.6,14),(-6,19)):S.box((x-.1,0,z-.1),(x+.1,6.5,z+.1),'#2a1c40')
    S.draw()
    for x,z in((3.6,14),(-6,19)):p=CY.pr((x,6.5,z));q=CY.pr((x,0,z));air(f,p[0],p[1],260,'#ffd890',.6,light=.4);light(f,oval(p[0],p[1],15,11),'#fff0c8');beam(f,p[0],p[1],p[0]-200,q[1],p[0]+200,q[1],'#ffd890',.35)
@cached
def yardfg(f):pass
@lru_cache(None)
def yardtrain():
    R=[skia.PictureRecorder(),skia.PictureRecorder()];f=Frame.__new__(Frame);f.c,f.e=[r.beginRecording(skia.Rect.MakeWH(W,H)) for r in R];S=Space(f,CY,sun=(-.4,.7,-.6),dark=.5);T=heading(11.2,0,0,0);S.track(T,-24,2);train3d(S,T,0);S.draw()
    for i in range(12):S.box((-6.4,2.3,-3.9+i*.19),(-1.9,2.42,-3.9+i*.19+.18),'#7a5034',d=30-i)
    S.draw();[S.box((x-.12,0,-3.95),(x+.12,2.3,-3.7),'#5a3a30') for x in(-6.2,-4.2,-2.1)];S.box((-6.4,2.08,-3.95),(-1.9,2.42,-3.88),'#8a5c3a',d=5);r=random.Random(5)
    for i in range(70):x=-5.6+r.random()*2.2;z=-3.5+r.random()*1.6;h=max(0,1-abs(x+4.8)/1.0)*.7;S.box((x,2.42,z),(x+.26,2.6+h*r.random(),z+.24),'#2c2338',d=20-z)
    S.draw();return [r.finishRecordingAsPicture() for r in R]
@shut
def yard(f,t,d,K):
    u=t/d;zoom(f,1.03+.08*u,660,1100,5*math.sin(t*9),4*math.sin(t*13));yardbg(f);C=CY;r=random.Random(9);S=Space(f,C)
    for i in range(26):
        x0,z0=r.uniform(-7,9),r.uniform(12,26);tr=.3+r.random()*1.1;a=max(0,t-tr);on=t>tr;S.stand((x0-a*.55*(1 if x0>-1 else -1),0,z0-a*1.1),lambda f,X,Y,k,i=i,on=on,x0=x0:dead(f,X,Y+3*math.sin(t*6+i),k,i,'reach' if on else 'walk',(x0>-1) if on else (x0<=-1),'#ff8a6a','#1c1230'))
    S.draw();c,e=yardtrain();f.c.drawPicture(c);f.e.drawPicture(e)
    ph=(t*1.25+.12)%1;up=sm(.30,.52,ph)-sm(.74,1,ph);X,Y,z=C.pr((-2.9,2.42,-2.6));k=C.k/z
    POSE['sd_y']=dict(hip=lerp((-34,322),(4,370),up),neck=lerp((74,500),(-2,592),up),kn=(lerp((46,196),(18,200),up),lerp((-6,190),(-16,198),up)),ft=((40,30),(-52,30)),ar=(lerp(((104,390),(150,300)),((86,520),(150,600)),up),lerp(((58,360),(66,262)),((60,440),(84,430)),up)))
    q=POSE['sd_y']['ar'];kj=k/400*.933;h1=(X+q[0][1][0]*kj,Y-q[0][1][1]*kj);th=math.radians(lerp(26,-52,up));dx,dy=math.cos(th),math.sin(th);h2=(h1[0]-dx*.42*k,h1[1]-dy*.42*k);POSE['sd_y']['ar']=(q[0],(q[1][0],((h2[0]-X)/kj,(Y-h2[1])/kj)));tip=(h1[0]+dx*.50*k,h1[1]+dy*.50*k)
    shadow(f,X,Y,.35*k);person(f,X,Y,k,'june','sd_y',False,NIGHT,off=(-10,8),mood='tense',mouth=.45*up,hrot=lerp(14,-10,up))
    a0,b0=h2[0]-dx*.18*k,h2[1]-dy*.18*k;f.c.drawLine(a0,b0,*tip,ln('#140a12',15));f.c.drawLine(a0,b0,*tip,ln('#b87c44',8));[grip(f,p_[0],p_[1],k/400*.36,math.degrees(th)+90) for p_ in(h2,h1)]
    f.save();f.move(tip[0],tip[1],k/400*1.15,math.degrees(th));cel(f,blob([(-10,-34,1),(60,-40),(104,-14),(104,14),(60,40),(-10,34,1)]),'#9a96b4','#4a4668','#120c1c',4)
    if ph<.46 or ph>.95:[cel(f,poly([(6+i*24,-28),(14+i*24,-62-8*(i%2)),(40+i*24,-58),(46+i*24,-26)]),'#3a3048','#120b1a','#07040a',3,rim='#ffb070',rimoff=(2,-3)) for i in range(3)]
    f.restore()
    if .44<ph<.95:
        a=C.pr((-.3,3.2,-.4));w=(ph-.44)/.34
        for i in range(13):v=max(0,min(1,w*1.15-.022*i));x=lerp(X+.95*k,a[0]+(i%5)*46-90,v);y=lerp(Y-1.95*k,a[1]+(i//5)*26-10,v)-math.sin(v*math.pi)*(.35+.05*(i%3))*k;f.save();f.move(x,y,1.45,v*(200+40*i));cel(f,poly([(-15,0),(-6,-15),(13,-11),(15,9),(-4,14)]),'#40364f','#120b1a','#07040a',3,rim='#ffb070',rimoff=(2,-2));f.restore()
    for x,y,kk,i,fl in((1130,3330,640,63,True),(170,3270,600,61,False),(640,3500,700,66,False)):dead(f,x+14*math.sin(t*2.6+i),y-210*u+16*math.sin(t*5+i),kk,i,'reach',fl,'#ff9a5a','#160d26')
    f.restore();s=360+int(60*min(1,u*1.12));red=s>=420 or 1;tx=f'{s//60}:{s%60:02d}';p=1+.05*math.exp(-((t*4)%1)*5);f.save();f.move(W/2,560,p);text(f,tx,0,0,300,'#ff5a4a',glow='#ff3a30');f.restore()
# ---------------- steam
def cloud(f,x,y,r,a,col='#ffffff'):air(f,x,y,r,col,a,light=.35);f.c.drawPath(blob([(x+r*.62*(1+.18*math.sin(i*2.3+r))*math.cos(i*.785),y+r*.5*(1+.18*math.sin(i*1.7+r))*math.sin(i*.785)) for i in range(8)]),pt(col,a*.35))
CV=Cam((-5.7,2.2,-10.2),(-6.1,2.2,0),50,cy=1160)
@cached
def valvebg(f):
    grad(f,((0,'#070622'),(.25,'#1c1450'),(.42,'#6a2a6e'),(.5,'#c0506a')));PL.stars(f,110,900,8);S=Space(f,CV,sun=(.5,.6,-.6),fog=('#4a2a60',18,90),dark=.45);S.ground('#5a345c','#24163c');[S.pine(-50+i*4,30+i%3*8,15+i%4*2,seed=i) for i in range(26)];S.draw();T=heading(0,0,0,0);S.track(T,-24,12);train3d(S,T,0);S.draw()
    P3.quad(f,CV,[(-7.95,1.25,-1.43),(-6.62,1.25,-1.43),(-6.62,3.35,-1.43),(-7.95,3.35,-1.43)],((0,'#a8482a'),(.6,'#6a2a2c'),(1,'#3a1626')),line='#0e0612',lw=9);p=CV.pr((-7.4,1.9,-1.43));air(f,p[0],p[1],420,'#ff9a48',.55,light=.25)
@cached
def cabbg(f):
    grad(f,((0,'#1a0c18'),(.4,'#5a2a2c'),(.7,'#7a3828'),(1,'#1c0c16')));air(f,1150,2100,1300,'#ff7a2a',.75,light=.2)
    for x,w in((820,60),(1110,44)):cel(f,rect(x,-20,w,H+40),'#a8623a','#5a2c2c','#1a0a12',7,off=(16,0));[cel(f,rect(x-14,y,w+28,54,8),'#c8844a','#6a3a30','#1a0a12',6,off=(16,0)) for y in(300,2200)]
    for i in range(14):f.c.drawPath(oval(60+i*92,170,11,11),pt('#8a5a4a'))
    cel(f,rect(560,1230,400,64,14),'#b8703e','#5a2c2c','#1a0a12',7,off=(0,16))
def puffs(f,L,line='#5a4a86',lil='#b8a8dc',hot='#fff6ec',gl=.45):      # one drawn cloud made of many lobed puffs: outline, lilac shade, white core
    S_=[]
    for x,y,r,sd in L:
        if r<3 or x<-r*2 or x>W+r*2:continue
        S_.append((x,y,r,blob([(x+r*(1+.16*math.sin(i*2.4+sd))*math.cos(i*.785+sd),y+r*.86*(1+.16*math.cos(i*1.9+sd*2))*math.sin(i*.785+sd)) for i in range(8)])))
    for x,y,r,p in S_:f.c.drawPath(p,ln(line,13));f.e.drawPath(p,pt('#000000'))
    for x,y,r,p in S_:f.c.drawPath(p,pt(lil))
    for x,y,r,p in S_:c=oval(x-r*.10,y-r*.17,r*.80,r*.66);f.c.drawPath(c,pt(hot));f.e.drawPath(c,pt(hot,gl))
    for x,y,r,p in S_[::3]:f.c.drawPath(blob([(x-r*.5,y+r*.30),(x-r*.1,y+r*.50),(x+r*.42,y+r*.26)],False),ln(lil,max(4,r*.09)))
def jaw(f,x,y,k,rot,g):      # gritted teeth and sweat, in the head's own space
    PP.at(f,x,y,k,rot,False);m=blob([(2,138,1),(44,130),(82,138,1),(78,166),(44,172),(8,164)]);f.c.drawPath(m,pt('#fff4e6'));[f.c.drawLine(q,134,q,170,ln('#8a5a5a',2.5)) for q in(18,32,46,60,72)];f.c.drawLine(4,152,80,151,ln('#6a2a2c',5));f.c.drawPath(m,ln('#4a1a20',6));stroke(f,[(-12,128),(-20,150),(-8,172)],FIRE['skinS'],5)
    for i,(a,b) in enumerate(((-86,-70),(104,-86),(-110,40))):q=(g*1.3+i*.37)%1;yy=b+q*120;p=blob([(a,yy-22,1),(a+9,yy-3),(a,yy+8),(a-9,yy-3)]);f.c.drawPath(p,pt('#dff4ff',.95*(1-q)));f.c.drawPath(p,ln('#4a7aa8',2.5,1-q))
    f.restore()
def seg(f,pts,wid,far=False):P=FIRE;P3.limb(f,pts,wid,mix(P['tan'],'#0a0618',.28) if far else P['tan'],P['tanS'],P['tanL'],off=(16,-12),rim='#ffb060')
@shut
def valve(f,t,d,K):      # word 6 'Two' cuts outside; word 11 'straight' is the blast
    c=K('l2',6)-.18;P=FIRE;sb=t-K('l2',11)
    if t<c:
        p=sm(K('l2',1),c-.05,t);sh=3+8*p;zoom(f,1.04+.09*p,760,1200,sh*math.sin(t*41),sh*math.sin(t*53));cabbg(f);PP.gauge(f,1060,560,150,.55+.45*p,'STEAM');g=flick(t);air(f,1100,2000,1000,'#ff9a40',.3+.15*g,light=.12)
        x,y,R=955,1290,250;a=-62*p+2*math.sin(t*37)*(0<p<1);ln_=26*p;f.save();f.move(x,y,1,a)
        for q in(ln('#1a060c',66),ln('#c8322c',46),ln('#ff7a5a',10)):f.c.drawCircle(0,0,R,q)
        for i in range(5):b=i*2*math.pi/5+.3;[f.c.drawLine(0,0,R*math.cos(b),R*math.sin(b),q) for q in(ln('#1a060c',46),ln('#b02a2a',30))]
        cel(f,oval(0,0,52,52),'#e0a048','#8a5430','#1a060c',6);f.restore();hx,hy=330-ln_*2.2,900+ln_*1.2
        def hold(th):fx,fy=x+R*math.cos(math.radians(th)),y+R*math.sin(math.radians(th));r_=math.radians(th+180);return fx,fy,th+180,fx-150*math.cos(r_),fy-150*math.sin(r_)
        fx,fy,ro,wx,wy=hold(-66+a);ex,ey=hx+360,hy+215-40*(1-p);seg(f,[(hx+200,hy+470),((hx+200+ex)/2,(hy+470+ey)/2+20),(ex,ey),((ex+wx)/2,(ey+wy)/2+8),(wx,wy)],[100,92,82,66,54],True);grip(f,fx,fy,1.2,ro)
        bust(f,P,'sam',hx,hy,1.32,False,off=(26,8),low=1600);hr=7*p+1.2*math.sin(t*33)*p;head(f,P,'sam',hx+18,hy-8,1.32,hr,False,sway=5*math.sin(t*8),mood='tense',lid=.06+.22*p,off=(34,8),rimoff=(6,-3));jaw(f,hx+18,hy-8,1.32,hr,t)
        fx,fy,ro,wx,wy=hold(176+a);ex,ey=hx-60-30*p,hy+940+30*p;seg(f,[(hx-330,hy+520),(hx-250,hy+760),(ex,ey),((ex+wx)/2,(ey+wy)/2+26),(wx,wy)],[150,140,122,92,64]);grip(f,fx,fy,1.32,ro)
        L=[]
        for i in range(12):q=(t*1.7+i/12)%1;L.append((x+(i%3-1)*q*230,y-90-q*560,(10+95*q)*p*(1-.5*q),i))
        L=[]
        for i in range(26):q=(t*1.5+i/26)%1;L.append((x+math.sin(i*2.4)*(20+q*210),y-70-q*720,(40+190*q)*p*(1-.25*q),(1-q)**.7*min(1,q*6)))
        for q in L if p>.1 else ():air(f,q[0],q[1],q[2],'#fff4e8',.42*q[3]*min(1,p*1.6),1.,.35)
        for i in range(7):b=random.Random(int(t*12)*7+i).uniform(0,6.28);f.c.drawLine(x+320*math.cos(b),y+320*math.sin(b),x+(360+90*p)*math.cos(b),y+(360+90*p)*math.sin(b),ln('#ffe0b0',7,.7*p))
        f.restore();return
    on=sb>=0;sh=4+(34*math.exp(-sb*1.3) if on else 0);zoom(f,1.05+.05*(t-c)/(d-c)+(.05*math.exp(-sb*5) if on else 0),560,1180,sh*math.sin(t*47),sh*math.sin(t*59+1));valvebg(f);C=CV
    n=C.pr((-6.42,2.0,-1.5));k0=C.k/n[2];p=C.pr((-7.42,1.25,-1.45));k=C.k/p[2];person(f,p[0],p[1],k,'sam','lean',False,FIRE,off=(12,-4),mood='tense',mouth=.7 if on else .2,hrot=-4)
    def body(i,l,h0,w,go,vx,vy,vr):
        u=sb-go;x,y,z=l,h0,w;ro=0;pose='reach'
        if u>0:x+=vx*u;y=max(.05,h0+vy*u-4.2*u*u);z-=.9*u;ro=vr*min(u,vy/4.2+.15);pose='climb' if int(u*7)%2 else 'reach'
        else:x+=-u*(.28 if h0 else .55);ro=2.5*math.sin(t*5+i)
        q=C.pr((x,y,z));kk=C.k/q[2]
        if q[0]>1800:return
        f.save();cy=q[1]-.9*kk
        for z_ in(f.c,f.e):z_.translate(q[0],cy);z_.rotate(ro);z_.translate(-q[0],-cy)
        dead(f,q[0],q[1]+(4*math.sin(t*6+i) if u<=0 else 0),kk,i,pose,True,'#fff0e0' if u>-.05 else '#ff9a6a','#1c1230');f.restore()
    B=[(1,-6.05,1.5,-1.35,.05,1.9,3.9,130),(4,-5.45,1.5,-1.4,.14,2.1,3.3,-120),(7,-4.85,1.5,-1.4,.24,1.7,4.3,160),(22,-4.3,1.5,-1.4,.34,1.8,3.6,-150),(10,-6.4,0,-2.4,.18,2.3,4.6,150),(13,-5.7,0,-2.9,.36,2.7,4.0,-140),(16,-4.9,0,-2.3,.50,2.1,4.4,170),(19,-4.3,0,-3.0,.64,2.4,3.8,-130)]
    for b in B:
        if sb<=b[4]:body(*b)
    if on:
        r=random.Random(3);L=[];T_=1.5
        for i in range(60):
            ph,sp,sd=r.random(),r.uniform(-1,1),r.uniform(0,6);q=(sb/T_+ph)%1;ag=q*T_
            if ag>sb:continue
            X_=4.6*(1-math.exp(-1.9*ag));L.append((n[0]+X_*k0,n[1]+(sp*(.05+.19*X_)-.05*X_-.22*ag*ag)*k0,(.09+.30*ag+.05*X_)*k0,sd,q))
        puffs(f,[q[:4] for q in sorted(L,key=lambda q:-q[4])],gl=.40);l_=min(1.5,sb*14)*k0
        for z_,a_ in((f.c,.9),(f.e,.8)):z_.drawPath(poly([(n[0]-6,n[1]-12),(n[0]+l_,n[1]-.20*k0),(n[0]+l_,n[1]+.22*k0),(n[0]-6,n[1]+12)]),pt('#ffffff',a_))
        [air(f,n[0]+l_*u_,n[1],r_*k0,'#ffffff',.95,.8,.3) for u_,r_ in((.75,.34),(1.,.55),(1.2,.42))]
    else:puffs(f,[(n[0]+(t*1.9+i/5)%1*70,n[1]-(t*1.9+i/5)%1*90,(6+26*((t*1.9+i/5)%1))*(1-.6*((t*1.9+i/5)%1)),i) for i in range(5)],gl=.2)
    for b in B:
        if sb>b[4]:body(*b)
    G=[];r=random.Random(8);m_=.42+.58*max(0,min(1,sb*1.6))
    for i in range(84):      # steam rolling along the ground
        q=(t*.32+r.random())%1;z_=r.uniform(-5.6,-2.8);w=C.pr((-5.0+r.choice((-1,1))*(.3+q*4.2),0,z_));G.append((w[0],w[1]-.10*C.k/w[2],.30*C.k/w[2]*m_*math.sin(q*math.pi)**.6,i*1.7,z_))
    for q in sorted(G,key=lambda q:-q[4]):air(f,q[0],q[1],q[2]*2.6,'#cfc4f0',.16+.22*m_,.62,.12)
    for x,y,kk,i,fl in((1120,3420,680,33,True),(210,3380,640,38,False)):u=max(0,sb-.3-.3*(i==38));dead(f,x+12*math.sin(t*3+i)-(-1 if fl else 1)*260*u*u,y+14*math.sin(t*5+i)+420*u*u-60*min(1,(t-c)),kk,i,'climb' if u>0 else 'reach',fl,'#fff0e0','#120b20')
    f.restore()
    if 0<=sb<.17:f.c.drawRect(skia.Rect.MakeWH(W,H),pt('#fff4e0',.9*(1-sb/.17)))
