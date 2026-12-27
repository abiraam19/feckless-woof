"""Shots: cab, stare, reach, ears. Everything stands in the metre space of geo.py and moves; time is seconds into the shot."""
from geo import *
from functools import lru_cache
import people as PP,people3 as P3,places as PL
from people3 import person,moss,dead,room,quad,shadow,run_pose,lerp_pose,POSE,fist,FIRE,NIGHT
S1=lambda a,b,t:(lambda u:u*u*(3-2*u))(max(0,min(1,(t-a)/(b-a))))
L_=lambda a,b,u:tuple(p+(q-p)*u for p,q in zip(a,b))
def n1(t,s=0):return (math.sin(t*2.1+s)+.6*math.sin(t*4.7+s*2.3)+.35*math.sin(t*9.1+s*3.1))/1.95      # smooth handheld noise
def rattle(t,a=1.):return a*(.0045*math.sin(t*31)+.007*max(0,math.sin(t*2*math.pi*1.55))**12*math.sin(t*70))     # rail joints
tw=lambda t:int(t*12)/12        # characters move on twos
def blink(t,s=0):return max(0,1-abs((t+s)%2.9-.09)/.09)
def fl(t,s=0):return .85+.15*(math.sin(t*17+s)*math.sin(t*11.3+s)+.4*math.sin(t*29+s))         # firelight
def window(f,C,x0,x1,y0,y1,z,t,dr=1,moonat=None,seed=2,v=1.):      # night outside, forest sliding past
    a,b=C.pr((x0,y1,z)),C.pr((x1,y0,z));R=rect(a[0],a[1],b[0]-a[0],b[1]-a[1],14);w,h=b[0]-a[0],b[1]-a[1]
    def g():
        f.c.drawPath(R,skia.Paint(Shader=lin(0,a[1],0,b[1],((0,'#121a4c'),(1,'#4a62a8')))));moonat and moon(f,a[0]+w*moonat[0],a[1]+h*moonat[1],h*.09)
        for hh,sp,c,n in((.72,.35,('#26346c','#141c44'),7),(.95,1.5,('#121a40','#080c22'),4)):
            r=random.Random(seed+n)
            for i in range(n):x=((i/n+r.random()*.08+dr*t*sp*v)%1.0)*(w*1.8)-w*.4;pines(f,b[1]+24,1,h*hh*r.uniform(.75,1.1),c,seed+i,a[0]+x,a[0]+x+1,0)
    inside(f,R,g);f.c.drawPath(R,ln('#170b14',26));f.c.drawPath(R,ln('#8a5638',15));f.c.drawPath(R,ln('#c98a58',4));return R,a,b
def flamesin(f,x,y,r,t):          # fire seen through a round door
    O=oval(x,y,r,r);light(f,O,'#f0641a')
    def g():
        for c,k,n,s in(('#ff9a2a',1.55,6,0),('#ffd050',1.1,5,2),('#fff3b8',.62,4,5)):
            for i in range(n):
                q=x-r+2*r*(i+.5)/n;h=r*k*(.75+.35*math.sin(t*(9+i)+i*2.1+s)+.2*math.sin(t*17+i));w=r*1.35/n;sw=r*.12*math.sin(t*8+i*1.7+s);p=blob([(q-w,y+r,1),(q-w*.7,y+r-h*.45),(q+sw,y+r-h,1),(q+w*.7,y+r-h*.4),(q+w,y+r,1)]);f.c.drawPath(p,pt(c));f.e.drawPath(p,pt(c,.75))
    inside(f,O,g)
def embers(f,x,y,t,n,spr,rise,col='#ffb040',seed=3):
    r=random.Random(seed)
    for i in range(n):
        u=(t*r.uniform(.25,.6)+r.random())%1;a=math.sin(math.pi*u);X=x+r.uniform(-spr,spr)*(.4+u)+20*math.sin(t*3+i);Y=y-rise*u*r.uniform(.6,1.2);light(f,oval(X,Y,3.4*a+.5,3.4*a+.5),col,a=a)
# ---------------------------------------------------------------- the cab
def cabset(f,C,t):
    room(f,C,2.8,2.4,-1.6,2.6,('#5a3440','#1a0f22'),('#6a3a34','#1a0e1a'),('#3c2434','#120a18'),'#24121c');g=fl(t)
    W1=window(f,C,-1.28,-.72,1.28,2.08,2.58,t,-1,None,8);W2=window(f,C,.78,1.30,1.28,2.08,2.58,t,1,(.55,.24),3)
    P=lambda x,y,z=2.45:C.pr((x,y,z));k=C.ppm((0,1,2.45));x,y,_=P(0,0)
    B=blob([(x-.62*k,y,1),(x-.62*k,y-1.45*k),(x-.44*k,y-1.95*k),(x,y-2.16*k),(x+.44*k,y-1.95*k),(x+.62*k,y-1.45*k),(x+.62*k,y,1)]);cel(f,B,'#46405e','#241d3a','#0e0818',6,off=(0,-26),rim='#ff9a50',rimoff=(5,-5))
    for i in range(15):a=math.pi*i/14;f.c.drawPath(oval(x-.55*k*math.cos(a),y-1.42*k-.62*k*math.sin(a),6,6),pt('#8a80a8'))
    fx,fy=x+.12*k,y-.86*k;air(f,fx,fy,1.5*k*g,'#ff7a2a',.5*g,light=.28*g);air(f,fx,y+.1*k,1.7*k,'#ff6a20',.4*g,.4,light=.13*g);r=.25*k;cel(f,oval(fx,fy,r*1.28,r*1.28),'#2a2238','#120c1e','#0a0612',5);flamesin(f,fx,fy,r,t)
    cel(f,poly([(fx+r*1.2,fy-r*1.1),(fx+r*1.95,fy-r*1.35),(fx+r*1.95,fy+r*1.35),(fx+r*1.2,fy+r*1.1)]),'#3a3150','#1a1428','#0a0612',5)
    for gx,gy,gr,v,s in((-.27,1.72,.13,.35,'STEAM'),(.10,1.80,.11,.2,'WATER'),(.38,1.62,.09,.6,'AIR')):PP.gauge(f,*P(gx,gy)[:2],gr*k,v+.025*math.sin(t*13+gx*9),s)
    for a,b in(((-.27,1.58),(-.27,1.2)),((.38,1.52),(.38,1.18)),((-.5,1.2),(.5,1.2))):f.c.drawLine(*P(*a)[:2],*P(*b)[:2],ln('#1a0c18',17));f.c.drawLine(*P(*a)[:2],*P(*b)[:2],ln('#b0703c',10))
    return fx,fy,k,W1,W2
def cab(f,t,d,K):
    m=K('b2',2);u=S1(m-.7,m+1.1,t);C=Cam(L_((.0,1.42,-1.35),(.42,.92,-.62),u),L_((.0,1.34,2.6),(.50,.78,2.4),u),74-10*u-1.2*t/d,cy=1040+60*u);C.p=C.p+v3(.012*n1(t),.010*n1(t,4)+rattle(t),0)
    fx,fy,k,W1,W2=cabset(f,C,t);q=tw(t);T=K('b2',7)       # "hears them before I do"
    sh=S1(T+.15,T+1.2,t)                                    # something crosses the window
    if 0<sh<1:
        a,b=W2[1],W2[2];w=b[0]-a[0];h=b[1]-a[1];X=b[0]+w*.35-(w*1.7)*sh;inside(f,W2[0],lambda:(cel(f,blob([(X-w*.34,b[1]+9,1),(X-w*.32,b[1]-h*.36),(X-w*.12,b[1]-h*.46),(X+w*.12,b[1]-h*.46),(X+w*.32,b[1]-h*.36),(X+w*.36,b[1]+9,1)]),'#070512',rim='#7a90d8'),cel(f,oval(X-w*.03,b[1]-h*.60,w*.15,h*.17),'#070512',rim='#7a90d8'),[light(f,oval(X-w*.03+e,b[1]-h*.61,5,5),'#ff3b30') for e in(-w*.06,w*.05)]))
    z=1.75;p=C.pr((-.62,0,z));KK=C.k/p[2];pull=6*math.sin(q*2.2);po=dict(POSE['lean']);po['neck']=(14+2*math.sin(q*1.9),594+2.2*math.sin(q*2.6));po['ar']=(((84,474+pull*.4),(152,512+pull)),((60,470),(112,424+2*math.sin(q*3))))
    G=(p[0]+179/400*KK,p[1]-(514+pull)/400*KK);a=C.pr((.02,1.42,2.45))
    for c,w in(('#0e0818',22),('#c8c2d8',13)):f.c.drawLine(a[0],a[1],G[0]+.03*KK,G[1]-.05*KK,ln(c,w))
    cel(f,oval(G[0]+.045*KK,G[1]-.075*KK,17,17),'#d8362e','#7a1424','#1a0610',4)
    shadow(f,p[0],p[1],.42*KK);lk=S1(K('b2')-.1,K('b2')+.25,t);person(f,p[0],p[1],KK,'sam',po,P=FIRE,off=(12,-4),mood='calm',grip=1,hrot=9*lk+1.2*math.sin(q*1.7),lid=blink(q,.6),look=0,sway=3*math.sin(q*5),mouth=.35*max(0,math.sin(q*15)) if K('b1')<t<K.e('b1') else 0)
    mp=C.pr((.56,0,1.55));K2=C.k/mp[2];e=S1(T-.5,T-.3,t);tn=S1(T-.35,T,t);shadow(f,mp[0]-10,mp[1],.42*K2);br=math.sin(q*3.1);moss(f,mp[0],mp[1],K2,'sit',P=FIRE,off=(10,-4),hrot=8-17*tn+1.5*br*(1-tn),ears=.12+.88*e,jaw=max(0,.38+.18*math.sin(q*13))*(1-e),lid=blink(q,1.3)*(1-e),hd=(6*tn,-5*tn),breath=br)
    embers(f,fx,fy,t,26,300,520);coal(f,-60-140*u,2868+60*u,rattle(t)*300)
@lru_cache(None)
def coals():
    r=random.Random(9);o=[]
    for i in range(80):
        x=r.uniform(-60,W+160);b=2760-330*math.exp(-((x-250)/520)**2)-150*math.exp(-((x-1250)/260)**2);y=b+r.uniform(-20,330);q=r.uniform(46,92);a=r.uniform(0,6);o.append((y,poly([(x+q*r.uniform(.75,1.1)*math.cos(a+k*1.047),y+q*.8*r.uniform(.75,1.1)*math.sin(a+k*1.047)) for k in range(6)])))
    return [p for _,p in sorted(o,key=lambda e:e[0])]
def coal(f,dx,dy,j):
    f.save();f.move(dx,dy-2868+j)
    for i,p in enumerate(coals()):cel(f,p,('#1d1626','#251b2e','#17111f')[i%3],'#0b0711','#050308',4,off=(0,-22),rim='#c8602c',rimoff=(3,6))
    f.restore()
# ---------------------------------------------------------------- Moss stares into the dark
def stare(f,t,d,K):
    u=S1(0,d,t);C=Cam((-.12+.03*u,.74,-1.06+.16*u),(-.12+.03*u,.74,2.4),62,cy=1040);C.p=C.p+v3(.008*n1(t,2),.007*n1(t)+rattle(t,.8),0);q=tw(t);g=fl(t)
    room(f,C,3.6,2.4,-1.6,2.2,('#33284e','#0e0a1e'),('#33264a','#0c0818'),('#1e1834','#080612'),'#140e24',11)
    x0,x1,y0,y1=-.42,1.10,.80,2.05;a,b=C.pr((x0,y1,2.18)),C.pr((x1,y0,2.18));R=rect(a[0],a[1],b[0]-a[0],b[1]-a[1],10);w,h=b[0]-a[0],b[1]-a[1];hz=b[1]-h*.20;on=S1(K.e('g1')-.75,K.e('g1')-.6,t);sig=0
    def g_():
        f.c.drawPath(R,skia.Paint(Shader=lin(0,a[1],0,b[1],((0,'#0b0f38'),(.6,'#2a2f78'),(1,'#5a4a8c')))));r=random.Random(4)
        for i in range(70):X=a[0]+r.random()*w;Y=a[1]+r.random()*h*.6;s=r.uniform(1,2.6);light(f,oval(X,Y,s,s),'#dfe6ff',a=.4+.6*r.random())
        for hh,am,c,sp,sd in((.22,30,('#2c2f70','#3f3f88'),.010,3),(.10,24,('#1a1d50','#2a2c68'),.03,8)):f.save();f.c.translate(-t*w*sp,0);ridge(f,hz-h*hh*.45,am,c,sd);f.restore()
        for hh,sp,c,n in((.34,.22,('#141842','#0b0d2a'),13),(.62,1.05,('#0a0c28','#04050f'),6)):
            r=random.Random(n)
            for i in range(n):X=((i/n+r.random()*.05-t*sp)%1.0)*w*1.5-w*.25;pines(f,b[1]+30,1,h*hh*r.uniform(.7,1.1),c,i,a[0]+X,a[0]+X+1,0)
    inside(f,R,g_)
    if on>0:                                 # a tiny light, far away, on and off
        lx,ly=W*.84,hz-h*.36;z=1. if (t-K.e('g1')+.75)%.3<.18 else .12;air(f,lx,ly,110,'#ffe9a0',.75*z*on,light=.6*z*on);light(f,oval(lx,ly,8,8),'#fff6d0',a=on*max(.2,z))
    f.c.drawPath(R,ln('#0a0716',34));f.c.drawPath(R,ln('#4a4478',18));f.c.drawPath(R,ln('#8a86c8',4));f.c.drawLine(a[0]+w*.5,a[1],a[0]+w*.5,b[1],ln('#0a0716',22));f.c.drawLine(a[0]+w*.5,a[1],a[0]+w*.5,b[1],ln('#4a4478',10))
    air(f,120,1500,900,'#ff7a30',.16*g,light=.05*g);[air(f,x_,y_,r_,'#ff7a30',a_*fl(t,x_),.4,light=.10*fl(t,x_)) for x_,y_,r_,a_ in((160,2380,760,.34),(900,2700,620,.22))]
    p=C.pr((-.60,0,1.75));KK=C.k/p[2];shadow(f,p[0],p[1],.4*KK);sw=5*math.sin(q*2.1);po=dict(POSE['stand']);po['neck']=(8,596+2.2*math.sin(q*2.4));po['ar']=(((-8,480),(30+sw*.4,372)),((30,480),(44,380)));lk=S1(d*.45,d*.62,t)
    LX,LY=p[0]+(46+sw)/400*KK,p[1]-262/400*KK;air(f,LX,LY,1.0*KK*g,'#ffa040',.55*g,light=.16*g);person(f,p[0],p[1],KK,'sam',po,P=NIGHT,off=(-14,-4),mood='tense' if lk>.5 else 'calm',hrot=14-6*lk,lid=blink(q,.2),grip=1)
    u_=KK/400;f.c.drawLine(p[0]+(40+sw*.4)*u_,p[1]-346*u_,LX,LY-34*u_,ln('#0a0716',5));cel(f,rect(LX-20*u_,LY-36*u_,40*u_,9*u_,3),'#8a5a34','#3a2030','#0a0716',4);light(f,rect(LX-16*u_,LY-27*u_,32*u_,48*u_,6),'#ffd070',a=.85*g);f.c.drawPath(rect(LX-16*u_,LY-27*u_,32*u_,48*u_,6),ln('#1a0c14',5));cel(f,rect(LX-20*u_,LY+20*u_,40*u_,10*u_,3),'#8a5a34','#3a2030','#0a0716',4)
    gr=S1(d*.52,d*.66,t);tr=gr*2.2*math.sin(q*52);mp=C.pr((-.20,0,.22));K2=C.k/mp[2];moss(f,mp[0]+tr,mp[1],K2,'sit',P=NIGHT,off=(14,-6),hrot=-3-3*u+tr*.3,ears=1-.12*gr,jaw=.30*gr*(1+.1*math.sin(q*40)),hd=(8*u,-6+3*gr),breath=math.sin(q*2.6)*(1-.7*gr),eye='#ffd040',glow=.35+.5*on)
    wash(f,rect(-10,2150,W+20,730),((0,'#05030c',0.),(1,'#05030c',.75)),0,2150,0,H) if 0 else None
# ---------------------------------------------------------------- the reach
CARW=lambda x:heading(x+19.35,0,0,0)       # car whose open door is centred on world x
def door(f,C,x,t):       # lit inside of the car, seen through the open door centred on x
    k=C.pr((x,2.2,-1.42));KK=C.k/k[2];air(f,k[0],k[1]+.4*KK,1.5*KK,'#ff9a48',.42,.6,light=.07)
    quad(f,C,[(x-1.05,1.2,-1.42),(x+1.05,1.2,-1.42),(x+1.05,3.2,-1.42),(x-1.05,3.2,-1.42)],((0,'#9a4a30'),(.6,'#7a3230'),(1,'#3a1626')),line='#1a0a14',lw=12)
    for q in(-.7,-.35,0,.35,.7):quad(f,C,[(x+q,1.2,-1.42),(x+q+.03,1.2,-1.42),(x+q+.03,3.2,-1.42),(x+q,3.2,-1.42)],((0,'#4a1c22'),(1,'#260e1c')),line=None)
    sw=.05*math.sin(t*4.2);l=C.pr((x-.25+sw,2.8,-1.42));air(f,l[0],l[1],1.0*KK*fl(t),'#ffa050',.7,light=.22);light(f,rect(l[0]-.06*KK,l[1]-.09*KK,.12*KK,.18*KK,8),'#ffd890');u=C.pr((x-.25,3.18,-1.42));f.c.drawLine(l[0],l[1]-.09*KK,u[0],u[1],ln('#1a0a14',6))
def wagon(S,f,C,x):      # near side of the 11.5 m car whose door is centred on x
    for a in(-5.75,-17.95):
        z=-1.40;l,r=x+a,x+a+11.5
        if r<-9:continue
        l=max(l,-9);q=quad(f,C,[(l,1.1,z),(r,1.1,z),(r,3.55,z),(l,3.55,z)],((0,'#7c2f3a'),(.55,'#6a2836'),(1,'#4a1c30')),line='#1a0a14',lw=8)
        i=0
        while x+a+i*.38<r:
            X=x+a+i*.38;i+=1
            if X>-9:u,v=C.pr((X,1.1,z)),C.pr((X,3.55,z));f.c.drawLine(*u[:2],*v[:2],ln('#3c1524',5))
        for y in(1.18,3.42):quad(f,C,[(l,y,z-.02),(r,y,z-.02),(r,y+.09,z-.02),(l,y+.09,z-.02)],((0,'#2a2444'),(1,'#3a3460')),line='#120a1a',lw=3)
        for c in(1.1,2.75,8.75,10.4):
            X=x+a+c
            if -8<X<6:
                w=quad(f,C,[(X-.48,2.1,z-.03),(X+.48,2.1,z-.03),(X+.48,2.95,z-.03),(X-.48,2.95,z-.03)],((0,'#ffc060'),(1,'#ffe0a0')),line='#1a0a14',lw=9)
                w and f.e.drawPath(w,pt('#ffc060',.55));[quad(f,C,[(X-.55,y,z-.05),(X+.55,y+.05,z-.05),(X+.55,y+.21,z-.05),(X-.55,y+.16,z-.05)],((0,'#5a3a34'),(1,'#7a5040')),line='#1a0a14',lw=4) for y in(2.2,2.6)]
        quad(f,C,[(l,3.55,z-.16),(r,3.55,z-.16),(r,3.8,z-.16),(l,3.8,z-.16)],((0,'#1c2040'),(1,'#2c3260')),line='#0e0818',lw=6)
def plat(f,C,sx,S):       # platform: top 1.0 m, front edge at z -1.62; sx = how far the camera has travelled
    quad(f,C,[(-9,1,-1.62),(7,1,-1.62),(7,1,C.p[2]+.35),(-9,1,C.p[2]+.35)],((0,'#5c4478'),(.3,'#3a2a58'),(1,'#0e0a1e')),line=None)
    for z in(-2.15,-2.7,-3.25,-3.8,-4.35,-4.9,-5.45,-6.):
        if z>C.p[2]+.4:a,b=C.pr((-9,1,z)),C.pr((7,1,z));f.c.drawLine(*a[:2],*b[:2],ln('#1e1434',max(3,.016*C.k/max(.4,C.view((0,1,z))[2]))))
    r=random.Random(5);n=int(sx//1.7)
    for i in range(n-6,n+6):
        for j,z in enumerate((-2.15,-2.7,-3.25,-3.8,-4.35,-4.9,-5.45,-6.)):
            x=i*1.7+(j*37%17)/10-sx
            if z>C.p[2]+.7 and -8<x<6.5:a,b=C.pr((x,1,z)),C.pr((x,1,z+.55 if z<-2.2 else -1.75));f.c.drawLine(*a[:2],*b[:2],ln('#1e1434',4))
    quad(f,C,[(-9,1.004,-1.78),(7,1.004,-1.78),(7,1.004,-1.62),(-9,1.004,-1.62)],((0,'#e8bc4a'),(1,'#c89438')),line='#2a1a30',lw=3)
def below(f,C,sx,q):     # the dead down on the embankment, clawing over the near edge of the platform (their feet are 1 m below track level)
    if C.p[2]>-6.4:return
    a=C.pr((0,1,-5.45));y=a[1];f.c.drawPath(rect(-10,y,W+20,H-y+10),pt('#07040f'));f.e.drawPath(rect(-10,y,W+20,H-y+10),pt('#000000'));wash(f,rect(-10,y,W+20,46),((0,'#4a3664'),(1,'#1a1030')),0,y,0,y+46)
    x0=C.p[0]-.75;n=9;P_=n*.36
    for z,sh in((-5.62,.17),(-5.80,0)):
        for i in range(n):
            x=x0-.7+((i*.36+sh-sx*.30)%P_)+.05*math.sin(q*3+i);p=C.pr((x,-1.0+.07*math.sin(q*5+i*2),z))
            if -500<p[0]<W+500:dead(f,p[0],p[1],C.k/p[2],i*3+int(sh*10)+2,'climb',i%2==0,rim='#a05ac8',body='#170f2a')
def shout(K,l,n,t):      # mouth opens on every spoken word
    return .22+.95*max([math.exp(-((t-K(l,i)-.11)/.10)**2) for i in range(n)]+[0])
def props(sx,S,C,f,aft=False):      # luggage, crates and lamp posts standing on the platform nearer to us than the runners
    n=int(sx//5.2)
    for i in range(n-2,n+3):
        x=i*5.2-sx+1.
        if x<-7 or x>5:continue
        z=-5.3 if not aft else -4.4;c=('#7a4a34','#4a5a7a','#6a3a4a')[i%3];S.box((x,1,z-.3),(x+.55,1.22,z+.12),c);S.box((x+.08,1.22,z-.26),(x+.42,1.36,z+.06),('#8a6a3a','#5a3a5a','#3a5a5a')[i%3]);S.box((x+.7,1,z-.2),(x+.98,1.3,z+.1),('#5a3a5a','#8a5a34','#4a4a6a')[i%3])
def reach(f,t,d,K):
    a=K('h2',9)-.12;grab=K.e('h2')+.16;q=tw(t);out=grab+min(.62,max(.42,(d-grab)*.36))
    if a<=t<out:return grip(f,t,a,grab,out)
    tt_=min(t,out)if t<a else t;sx=3.3*t;st=S1(K('h2',4)-.1,K('h2',7)+.3,t);aft=t>=out
    gap=1.18+2.6*(1-max(0,min(1,t/(K('h2',7)+.2))))**1.25 if not aft else .95       # how far the middle of the door is ahead of June
    w=S1(K.e('h1')-.35,K.e('h1')+.7,t);v=S1(K('h2',3),K('h2',7),t)
    pos=L_(L_((.50,2.12,-3.85),(1.20,1.62,-7.9),w),(1.25,1.66,-7.3),v);look=L_(L_((-.06,2.33,-1.95),(-.10,2.0,-1.7),w),(.22,2.05,-1.7),v)
    if aft:z_=S1(out,d,t);pos=(1.35,1.7,-7.0-.6*z_);look=(.55,2.12,-1.7)
    C=Cam(pos,look,58,cy=1290);C.p=C.p+v3(.03*n1(t*1.6),.028*n1(t*1.9,5),0)
    grad(f,((0,'#070622'),(.25,'#1c1656'),(.40,'#5a2a7e'),(.47,'#b84a86')));PL.stars(f,120,900,5);S=Space(f,C,sun=(-.3,.6,-.7),fog=('#4a2a78',16,120),dark=.5);S.ground('#4a2a68','#1c1238')
    tx,tz=-17,70;tp=C.pr((tx,25,tz));sw=.12*math.sin(t*.8)
    for s,e in((1,1.),(-1,.6)):beam(f,tp[0],tp[1],tp[0]+s*1700,tp[1]-260+500*sw,tp[0]+s*1700,tp[1]+190+500*sw,'#fff0b0',.5*e)
    air(f,tp[0],tp[1],230,'#ffe9a0',.7,light=.45);r=random.Random(3);n=14
    for i in range(n):x=((i*6.1-sx*.9)%(n*6.1))-52;S.pine(x,30+(i*7)%5*7,14+i%4*2,seed=i)
    S.draw();S.box((tx-2,22.5,tz-2),(tx+2,23.2,tz+2),'#3a2c68');S.box((tx-1.6,23.2,tz-1.6),(tx+1.6,25.6,tz+1.6),'#fff0b0',glow='#fff0b0',d=60);S.box((tx-2.1,25.6,tz-2.1),(tx+2.1,26.2,tz+2.1),'#6a3060',d=59);[S.line3([(tx+x*3,0,tz),(tx+x*1.4,22.5,tz)],'#1a1236',.35) for x in(-1,1)];S.draw()
    wagon(S,f,C,gap);plat(f,C,sx,S);door(f,C,gap,t)
    sha=lambda x,z,w,y=1.0:(lambda p:shadow(f,p[0],p[1],w*C.k/p[2],.55))(C.pr((x,y,z)))
    back=.42*S1(1.2,a,t) if not aft else -1.2-1.6*(t-out);r=random.Random(12);dl=[]      # the crowd closes in, then falls behind
    for i in range(18):dl.append((-1.16-(i//3)*.30-r.random()*.16+back+(.12 if i%3==2 else 0),(-1.72,-2.25,-2.95)[i%3]-r.random()*.4,i))
    for x,z,i in sorted(dl,key=lambda e:-e[1]):
        if x>-7.5:sha(x,z,.38);p=C.pr((x,1.0,z));dead(f,p[0],p[1],C.k/p[2],i+3,'reach' if i%4 else 'walk',rim='#ff8a60',ph=q*1.55*(1 if i%2 else .93))
    my=.02*abs(math.sin(q*9));p=C.pr((gap+.42,1.2,-1.40));moss(f,p[0],p[1],C.k/p[2],'stand',True,NIGHT,off=(-10,8),jaw=max(0,math.sin(q*14)) if not aft else .5,ears=.9,hd=(4*math.sin(q*14),-4),hrot=-4)
    if not aft:
        lean=S1(1.0,K('h2',4),t);po=lerp_pose('stand','brace_reach',lean);po=dict(po);dx,dh=(8*math.sin(q*3),6*math.sin(q*3.7));e,h=po['ar'][0];po['ar']=((e,(h[0]+dx+14*st,h[1]+dh+6*st)),po['ar'][1])
        p=C.pr((gap+.10,1.2,-1.43));shadow(f,p[0],p[1],.35*C.k/p[2]);person(f,p[0],p[1],C.k/p[2],'sam',po,True,NIGHT,off=(-10,8),mood='tense',mouth=.8*(.5+.5*math.sin(q*9)),hrot=6,back=1,sway=5*math.sin(q*9))
        x=0.+.10*st;sha(x,-2.0,.4);p=C.pr((x,1.0,-2.0));person(f,p[0],p[1],C.k/p[2],'june',run_pose(q/.6,st),False,NIGHT,off=(10,-6),mood='tense',mouth=shout(K,'h1',5,t) if t<K.e('h1')+.3 else .3+.2*math.sin(q*10),hrot=-6*st+2*math.sin(q*21),sway=26+16*math.sin(q*10.5))
    else:            # up and in: her feet leave the platform and land on the car floor
        L2=d-out;u=S1(out-.12,out+.62*L2,t);se=S1(out+.62*L2,out+.85*L2,t);p=C.pr((gap+.46-.04*se,1.2,-1.42));KK=C.k/p[2];shadow(f,p[0],p[1],.35*KK)
        PULL=dict(hip=(-34,352),neck=(-60,566),kn=((54,206),(-56,190)),ft=((74,30),(-96,30)),ar=(((26,440),(116,486)),((40,430),(120,440))));HANG=dict(hip=(0,356),neck=(30,576),kn=((30,214),(-26,196)),ft=((-74,96),(-150,120)),ar=(((124,506),(226,492)),((90,470),(150,520))),fr=(48,64))
        x=.08+(gap-.36-.08)*u;y=1.10+.10*u+.25*math.sin(math.pi*min(1,u*.98+.02));z=-1.95+.50*u
        person(f,p[0],p[1],KK,'sam',lerp_pose(lerp_pose('brace_reach',PULL,min(1,u*1.5)),'lean',se),True,NIGHT,off=(-10,8),mood='tense' if se<.5 else 'soft',mouth=.45*(1-se),back=1 if u<.35 else None,grip=1)
        p=C.pr((x,y,z));KK=C.k/p[2];f.save();f.move(p[0],p[1]-.9*KK,1,-13*math.sin(math.pi*min(1,u*1.05)));po=lerp_pose({k:v for k,v in HANG.items() if k!='fr'},'lean',S1(.62,1,u))
        if u<.8:po['fr']=tuple(e*(1-u) for e in HANG['fr'])
        person(f,0,.9*KK,KK,'june',po,False,NIGHT,off=(10,-6),mood='tense' if se<.6 else 'soft',mouth=.7*(1-se)+.1,grip=1,sway=30*(1-se));f.restore()
        for i in range(3):             # the closest of the dead lunge, miss and go down
            e=S1(out-.1+.10*i,out+.5+.12*i,t);X=-.42-.34*i+.25*e-1.1*max(0,t-out-.25);z=-1.95-.45*i;p=C.pr((X,1.0,z));KK=C.k/p[2];f.save();f.move(p[0],p[1],1,78*e*e);dead(f,0,0,KK,i*5+4,'reach',rim='#ff8a60');f.restore()
    below(f,C,sx,q);r=random.Random(int(t*24))
    for i in range(22):y=r.uniform(1880,2860);x=r.uniform(-200,W);f.c.drawLine(x,y,x+r.uniform(200,700)*(y/2300),y,ln('#cdb4ff',4,.12))
    if aft and t-out<.12:f.c.drawColor(skia.Color4f(1,.95,.85,.5*(1-(t-out)/.12)))
def grip(f,t,a,g,out):          # close on the two hands: miss, miss, got it
    u=S1(a,g-.05,t);hit=t>=g;q=t if not hit else g;sh=0 if not hit else math.exp(-(t-g)*9)*26
    grad(f,((0,'#241044'),(.45,'#6a2a5a'),(.7,'#a8483c'),(1,'#1c0e26')));r=random.Random(int(t*24));bl=1 if not hit else .3
    for i in range(46):y=r.uniform(0,H);w=r.uniform(4,26);x=r.uniform(-400,W);f.c.drawLine(x,y,x+r.uniform(500,1500),y,ln(r.choice(('#ffb070','#c05a8a','#3a1a5a','#ff8a50')),w,.16*bl))
    air(f,W*.78,900,900,'#ffa050',.5,light=.12);f.save();f.move(sh*math.sin(t*90),sh*math.cos(t*77),1+.05*S1(g,out,t)+(.06*math.exp(-(t-g)*8) if hit else 0))
    cy=1180;by=(1-u)*(70*math.sin(q*11));gap_=(1-u)*250+34*math.sin(q*12)*(1-u);kx=W/2;NP=NIGHT
    # Sam's arm comes down from the right, June's up from the left; k: hand unit = 0.34 of figure units, so 2.9 here is one real close-up
    def sleeve(x0,y0,x1,y1,c,wd):limb_(f,[(x0,y0),((x0+x1)/2,(y0+y1)/2+18),(x1,y1)],wd,c)
    jx,jy=kx-250-gap_,cy+130+by;sx_,sy=kx+250+gap_*.4,cy-130-by*.4;aj=math.degrees(math.atan2(-150,760));as_=math.degrees(math.atan2(150,760))
    if not hit:
        sleeve(jx-1000,jy+330,jx-20,jy+6,(NP['teal'],NP['tealS'],NP['tealL']),(190,170,128));PP.hand(f,NP,jx,jy,2.7,aj-2,off=(3,-4))
        sleeve(sx_+1000,sy-330,sx_+20,sy-6,(NP['tan'],NP['tanS'],NP['tanL']),(215,195,146));f.save();f.move(sx_,sy,1,0);[z.scale(-1,1) for z in(f.c,f.e)];PP.hand(f,NP,0,0,2.95,as_-20,off=(3,-4));f.restore()
    else:clasp(f,NP,kx,cy,1.22,-17+2*math.sin((t-g)*30)*math.exp(-(t-g)*7))
    f.restore()
    if hit:
        e=math.exp(-(t-g)*6);speed(f,kx,cy,80,640,'#fff0d0',.7*e,int(t*12));z=t-g
        for k_,al in((1,.9),(.72,.5)):R_=k_*(240+2300*z**.7);[c_.drawOval(skia.Rect.MakeLTRB(kx-R_,cy-R_*.92,kx+R_,cy+R_*.92),ln('#fff0c8',max(2,46*e*k_),al*e)) for c_ in(f.c,f.e)]
        if z<.17:f.c.drawColor(skia.Color4f(1,.97,.9,max(0,.92*(1-z/.17))));f.e.drawColor(skia.Color4f(.5,.45,.35,max(0,.6*(1-z/.17))),skia.BlendMode.kPlus)
def clasp(f,P,x,y,k,rot):       # wrist to wrist: each hand closed round the other's wrist. local x runs along both arms, June from the left, Sam from the right
    f.save();f.move(x,y,k,rot);SK=(P['skin'],P['skinS'],P['skinL']);J=(mix(P['skin'],'#ffe8dc',.35),mix(P['skinS'],'#c890b0',.2),P['skinL']);o=(4,-12)
    def finger(c,x,y0,y1,w,ln_x,flip=1):     # one finger wrapped over a wrist: from its knuckle at y0 round to the tip at y1
        cel(f,blob([(x-w,y0),(x,y0-flip*w*.9),(x+w,y0),(x+w+ln_x*.6,(y0+y1)/2),(x+w*.8+ln_x,y1),(x+ln_x,y1+flip*w*.95),(x-w*.8+ln_x,y1),(x-w+ln_x*.4,(y0+y1)/2)]),*c,5,off=(4,-7));PP.stroke(f,[(x-w*.55+ln_x*.45,(y0*.55+y1*.45)),(x+w*.55+ln_x*.45,(y0*.55+y1*.45)+4)],c[2],3.5)
    # June: sleeve, wrist, palm passing behind Sam's wrist
    cel(f,blob([(-1300,-128,1),(-420,-112,1),(-400,0),(-420,112,1),(-1300,150,1)]),P['teal'],P['tealS'],P['tealL'],7,off=o,rim='#ffb070');cel(f,blob([(-448,-124,1),(-396,-120,1),(-384,0),(-396,120,1),(-448,124,1)]),mix(P['teal'],'#ffffff',.12),P['tealS'],P['tealL'],6,off=o)
    cel(f,blob([(-400,-84,1),(-200,-72),(-40,-82),(80,-112),(250,-104),(300,-40),(290,70),(180,112),(40,104),(-60,78),(-200,72),(-400,86,1)]),*J,6,off=o)
    # Sam: sleeve, wrist in front of her palm
    cel(f,blob([(1300,-160,1),(430,-124,1),(410,0),(430,124,1),(1300,150,1)]),P['tan'],P['tanS'],P['tanL'],7,off=o,rim='#ffb070');cel(f,blob([(464,-138,1),(404,-132,1),(390,0),(404,132,1),(464,138,1)]),mix(P['tan'],'#ffffff',.1),P['tanS'],P['tanL'],6,off=o)
    cel(f,blob([(404,-90,1),(230,-78),(80,-84),(-30,-112),(-150,-118),(-206,-70),(-204,30),(-150,96),(-30,106),(70,84),(230,80),(404,92,1)]),*SK,6,off=o,rim='#ffb070')
    for i in range(3):PP.stroke(f,[(-60-i*4,-60+i*46),(-20,-54+i*42),(24,-46+i*36)],SK[1],5)      # tendons on the back of his hand
    # his fingers curl down round her wrist, her fingers curl up over his
    for i,(X,w) in enumerate(((-86,31),(-146,31),(-204,29),(-256,25))):finger(SK,X,-84+i*5,62-i*9,w,-10)
    cel(f,blob([(-40,64),(-96,92),(-190,122),(-236,112),(-240,86),(-190,74),(-110,48),(-50,20)]),*SK,5,off=(4,-7))
    for i,(X,w) in enumerate(((112,28),(166,28),(218,26),(264,22))):finger(J,X,84-i*5,-50+i*8,w,8,-1)
    cel(f,blob([(70,-60),(120,-92),(206,-122),(250,-112),(252,-88),(206,-76),(130,-52),(80,-26)]),*J,5,off=(4,-7));f.restore()
def limb_(f,p,w,c):P3.limb(f,p,list(w),*c,off=(10,-16),rim='#ffb070')
# ---------------------------------------------------------------- ears
def ears(f,t,d,K):
    q=tw(t);up=S1(K('n1',2)-.1,K('n1',4),t);r_=S1(d*.62,d*.95,t);u=S1(0,d,t);C=Cam((.02,.62,-1.35+.40*u),(.02,.66,2.8),66-4*u,cy=890);C.p=C.p+v3(.004*n1(t),.004*n1(t,3)+rattle(t,.6),0);g=fl(t)*(1-.45*r_)
    room(f,C,2.8,2.3,-1.0,4.2,('#4a2430','#120814'),('#5a3230','#120a14'),('#2c1826','#0c0612'),'#1c0e16',10);window(f,C,-.52,.52,1.2,1.95,4.18,t,1,None,6);S=Space(f,C,sun=(0,.3,.9),dark=.62)
    S.box((-.30,0,2.5),(.30,.10,3.1),'#2a2034');S.tube((0,.1,2.8),(0,.92,2.8),.27,.25,'#40364f',n=16);S.tube((0,.92,2.8),(0,2.3,2.8),.07,.07,'#2c2438',n=8);[S.box((s*.95-.3,0,1.25),(s*.95+.3,.44,1.95),'#6a4030') for s in(-1,1)]
    p=C.pr((0,.48,2.52));k=C.k/p[2];air(f,p[0],p[1],2.6*k,'#ff7a30',.5*g,light=.2*g);S.draw();D=rect(p[0]-.15*k,p[1]-.14*k,.30*k,.26*k,10);light(f,D,'#e8621a');inside(f,D,lambda:[(lambda P_:(f.c.drawPath(P_,pt('#ffd050')),f.e.drawPath(P_,pt('#ffc040',.8))))(blob([(p[0]-.17*k+i*.07*k,p[1]+.13*k,1),(p[0]-.13*k+i*.07*k,p[1]-(.03+.05*math.sin(t*11+i*2))*k,1),(p[0]-.08*k+i*.07*k,p[1]+.13*k,1)])) for i in range(4)]);f.c.drawPath(D,ln('#140c1c',8));[f.c.drawLine(p[0]+x*k,p[1]-.14*k,p[0]+x*k,p[1]+.12*k,ln('#140c1c',6)) for x in(-.05,.05)]
    br=2*math.sin(q*2);po=dict(POSE['sit']);po['neck']=(12,424+br);po['ar']=(((40,300),(120,262)),((52,306),(128,258)))
    for X,w,fl_,b in((.88,'sam',True,'#3f5f9a'),(-.86,'june',False,'#b0583a')):s=C.pr((X,0,1.5));kk=C.k/s[2];shadow(f,s[0],s[1],.5*kk);person(f,s[0],s[1],kk,w,po,fl_,FIRE,off=(12,-2),blanket=b,mood='soft',lid=1.,hrot=13)
    f.c.drawColor(skia.Color4f(.03,.01,.05,.30+.16*r_));m=C.pr((-.12,0,.42));kk=C.k/m[2];shadow(f,m[0],m[1],.6*kk);L_id=1-S1(K('n1',2)-.35,K('n1',2)-.1,t);moss(f,m[0],m[1],kk,'lie',P=NIGHT if r_>.5 else FIRE,off=(8,10),hrot=24-30*up,ears=S1(K('n1',3)-.1,K('n1',4)+.1,t),lid=L_id,hd=(20-6*up,72-104*up),eye=mix('#ffb52e','#ff2a20',r_),glow=.9*r_,breath=br)
    camp(f,60*u,g);air(f,1500,700,1300,'#ff2a20',.34*r_,light=.10*r_)
def camp(f,dy,g):       # blanket, split logs and a tin plate on the floor close to us
    f.save();f.move(0,dy);rm='#ff8a3a'
    cel(f,blob([(-60,2560),(120,2440),(330,2470),(520,2420),(700,2520),(820,2640),(900,2900,1),(-60,2900,1)]),'#4a3a6a','#251a40','#0e0818',6,off=(0,-26),rim=rm,rimoff=(3,7))
    for a in(((40,2500),(200,2640),(240,2880)),((300,2475),(420,2640),(430,2880)),((540,2430),(640,2620),(660,2880))):PP.stroke(f,a,'#251a40',9)
    for y in(2590,2690):PP.stroke(f,[(-20,y+30),(250,y-20),(520,y-10),(800,y+90)],'#b06a4a',15)
    for x,y,w in((960,2590,380),(900,2700,460),(1010,2495,300)):
        cel(f,rect(x,y,w,104,50),'#6a4436','#2e1a24','#120810',5,off=(0,-22),rim=rm,rimoff=(2,6));cel(f,oval(x+48,y+52,44,48),'#c08a5a','#7a4a3a','#120810',4);[f.c.drawPath(oval(x+48,y+52,q,q*1.08),ln('#7a4a3a',4)) for q in(14,28)]
    f.restore()
