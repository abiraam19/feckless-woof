"""Train shots: hook, run, exploded, forest, supplies, brake, roof, wheels. All in the metre space of geo.py."""
from geo import *
import places as PL,train as TR
from people3 import dead as dead3
from train3 import dist
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def ss(a,b,x):u=cl((x-a)/(b-a) if b!=a else float(x>=a));return u*u*(3-2*u)
def out(a,b,x,s=1.4):u=cl((x-a)/(b-a))-1;return 1+(s+1)*u**3+s*u*u      # overshoots a little, then settles
lerp=lambda a,b,t:a+(b-a)*t
def lp(A,B,t):return tuple(a+(b-a)*t for a,b in zip(A,B))
two=lambda t:math.floor(t*12)/12          # figures move on twos
def shake(t,a,s=0):return (a*(math.sin(t*37+s)+.6*math.sin(t*61.3+2+s))*.6,a*(math.sin(t*43+1+s)+.6*math.sin(t*71+s))*.6)
def pic(fn,key,_c={}):            # record a still background once, replay it every frame
    if key not in _c:
        class R:save,restore,move=Frame.save,Frame.restore,Frame.move
        a,b=skia.PictureRecorder(),skia.PictureRecorder();r=R();r.c=a.beginRecording(skia.Rect.MakeWH(W,H));r.e=b.beginRecording(skia.Rect.MakeWH(W,H));fn(r)
        o=[]
        for q in(a.finishRecordingAsPicture(),b.finishRecordingAsPicture()):s=skia.Surface(W,H);s.getCanvas().clear(0);s.getCanvas().drawPicture(q);o.append(s.makeImageSnapshot())
        _c[key]=o
    return _c[key]
def back(f,fn,key,dx=0,dy=0):a,b=pic(fn,key);f.c.drawImage(a,dx,dy);f.e.drawImage(b,dx,dy)
def rail(S,T,l0,l1,ph=0,step=.62,col='#c9b6d8',tie='#3c2840',y=0,glow=0,far=9):     # track under the train; ph = metres the ground has slid back
    n0=math.ceil((l0+ph)/step);n1=int((l1+ph)/step)
    for i in range(n0,n1+1):
        l=i*step-ph;D=dist(S,T(l,y,0))+far
        S.face([T(l-.12,y-.06,-1.25),T(l+.12,y-.06,-1.25),T(l+.12,y-.06,1.25),T(l-.12,y-.06,1.25)],tie,cull=False,d=D)
        if D<far+16:
            for q in(-.12,.12):S.face([T(l+q,y-.22,-1.25),T(l+q,y-.22,1.25),T(l+q,y-.06,1.25),T(l+q,y-.06,-1.25)],mix(tie,'#0a0420',.4),cull=False,d=D+.01,flat=True)
    q=np.arange(l0,l1+2,2.);[S.line3([T(a,y,w),T(b,y,w)],col,.075,glow,d=dist(S,T((a+b)/2,y,w))+far-1) for w in(-.72,.72) for a,b in zip(q,q[1:])]
def puff(f,x,y,t,rate,life,vx,vy,r0,r1,col,lit,a=.5,seed=0):    # living steam: puffs are born, drift and die
    n0=math.floor((t-life)*rate)+1
    for i in range(n0,math.floor(t*rate)+1):
        u=(t-i/rate)/life;r=random.Random(i*7+seed)
        if 0<=u<1:R=lerp(r0,r1,u**.7);X=x+vx*u+r.uniform(-.4,.4)*R;Y=y+vy*u**.8+r.uniform(-.4,.4)*R;air(f,X,Y,R,col,a*(1-u));air(f,X-R*.2,Y+R*.3,R*.6,lit,a*.6*(1-u)**1.5)
def sparks(f,x,y,t,rate,k,ang=(-2.9,-1.6),v=900,seed=0,col='#ffd27a',g=1600):
    life=.45
    for i in range(math.floor((t-life)*rate)+1,math.floor(t*rate)+1):
        s=t-i/rate;r=random.Random(i*13+seed);a=r.uniform(*ang);q=v*r.uniform(.4,1.3)*k
        if 0<=s<life:
            p=lambda s:(x+q*math.cos(a)*s,y+q*math.sin(a)*s+g*k*s*s/2);A,B=p(s),p(max(0,s-.035))
            for z,b in((f.c,1),(f.e,.9)):z.drawLine(*A,*B,ln(col if s>.15 else '#fff6d8',max(2,7*k*(1-s/life)),b*(1-(s/life)**3)))
def white(f,fn):     # draws fn as plain white plaster
    P=skia.Paint(ColorFilter=skia.ColorFilters.Matrix([.55,.75,.35,0,.40,.55,.75,.35,0,.39,.55,.75,.35,0,.43,0,0,0,1,0]));f.c.saveLayer(None,P);fn();f.c.restore()
# ------------------------------------------------------------ hook
def _night(f):grad(f,((0,'#070620'),(.25,'#1a1450'),(.42,'#4a2470'),(.52,'#a03a80'),(.56,'#d8607e')));PL.stars(f,140,900,3);moon(f,1090,240,70);PL.cloud(f,300,860,900,'#3a2a70','#a04a86',4)
def hook(f,t,d,K):
    t3=K('a3');tr=t3+.35;tp=max(tr+.5,K.e('a3')+.28);z=lerp(10.2,6.6,cl(t/tr)) if t<tr else 6.6*(1-((t-tr)/(tp-tr))**1.8);s=-z;am=.022*(1-ss(0,.7,t))+.014+.014*ss(1.5,t3,t)+.05*cl((14-z)/14)+.05*ss(tr,tr+.8,t);sh=shake(t,am)
    back(f,_night,'night',sh[0]*300,sh[1]*300);c=Cam((2.35,.82+sh[1],-.25*(1-ss(0,.6,t))),(.55+sh[0],2.75+.5*ss(tr,tr+1,t),11),62-8*ss(1.2,t3,t)*(1-ss(tr,tp,t)),cy=1290,roll=sh[0]*8);S=Space(f,c,sun=(.5,.5,-.7),fog=('#5a2a6a',16,75),dark=.5);hz=S.ground('#5a3270','#2c1c4c',near='#140c26');T=heading(0,0,z,-90);W0=heading(0,0,0,-90)
    P=[c.scr(q) for q in clip([c.view((x,-.2,zz)) for x,zz in((-3,60),(3,60),(3,.3),(-3,.3))],.3)];wash(f,poly(P),((0,'#8a5068'),(.25,'#6a3c5c'),(1,'#1c1230')),0,1300,0,2868,blur=26)
    r=random.Random(2)
    for _ in range(260):x,zz=r.uniform(-2.3,3.3),1.2+r.random()**2*16;q=c.pr((x,-.18,zz));w=.05*c.k/q[2]*r.uniform(.5,1.2);f.c.drawPath(oval(q[0],q[1],w,w*.6),pt(r.choice(('#a86a78','#2a1a3a','#c88a80')),.55))
    rail(S,W0,-46,-.4,0,col='#ffd9b0',tie='#4a2c48')
    train3d(S,T,1,wheel=s)
    r=random.Random(2)
    for i in range(13):
        for q in(-1,1):S.pine(q*(6.0+r.random()*9)+(1.4 if q>0 else 0),7+i*3.4,r.uniform(14,22),cols=('#33266a','#0e0a26'),seed=i*3+q)
    tw=two(t)
    for i,(x,zz,fl) in enumerate(((-1.9,7.2,1),(.75,5.9,-1),(-1.0,5.0,1),(-2.6,9.6,1),(3.3,7.6,-1),(3.15,4.6,-1),(-.1,5.5,1),(2.6,9.5,-1))):
        x+=(.10*fl*min(tw,4));hit=abs(x)<1.35 and z<zz+.2;y=-.15+.03*abs(math.sin(tw*4+i));pose='reach' if (i+int(tw*1.2+i*.37)%3)%3 else 'walk';look=fl
        if hit:
            e=max(0,(zz-z)/max(4.,7*(t-tr)+4));zz=min(zz,z)-.4;y=-.15+5*e-7*e*e;x+=(-1 if i%2 else 1)*0+(-3.5*e if x<.2 else 3.*e);
            if e>.9:continue
            S.stand((x,y,zz),lambda f,X,Y,k,i=i,fl=fl,e=e:(f.save(),f.move(X,Y,1,(-220 if fl>0 else 220)*e),dead(f,0,0,k,i+11,'reach',fl,rim='#ffd08a'),f.restore()),d=-1)
        else:S.stand((x,y,zz),lambda f,X,Y,k,i=i,fl=fl,pose=pose:dead3(f,X,Y,k,i+11,pose,fl>0,rim='#ffb45a',ph=tw*.7+i*.3))
    if t<2.3:      # one of them, right in our face
        u=out(-.3,.42,tw,1.2);v=ss(1.5,2.2,t);S.stand((lerp(3.1,2.36,u)+1.3*v,-.12-.05*math.sin(tw*9),1.72-.22*u),lambda f,X,Y,k:(f.save(),f.move(X,Y,1,lerp(14,-7,u)+3*math.sin(tw*7)),dead3(f,0,0,k,90,'reach',True,'#ffb45a','#241a38',ph=tw*.8),f.restore()),d=-.5)
    h0,h1=K.e('a1')+.1,t3-.15
    if h0<t<h1+.5:      # a second one, from the other side, lower
        u=out(h0,h0+.5,tw,1.3);v=ss(h1-.1,h1+.45,t);S.stand((lerp(.85,1.42,u)-1.0*v,-.62-.05*math.sin(tw*9),1.8-.15*u),lambda f,X,Y,k:(f.save(),f.move(X,Y,1,lerp(-14,8,u)+4*math.sin(tw*8)),dead3(f,0,0,k,92,'reach',False,'#ffb45a','#241a38',ph=tw*.8),f.restore()),d=-.5)
    for i,(x,zz) in enumerate(((1.72,1.7),(2.3,1.95))):      # hands coming up out of the ditch
        u=out(.7+i*.8,1.3+i*.8,tw,1.5)*(1-ss(tr+.3,tr+.8,t))
        if u>.02:S.stand((x,-2.75+.62*u+.05*math.sin(tw*6+i),zz),lambda f,X,Y,k,i=i:dead3(f,X,Y,k,95+i,'climb',i%2==0,'#ffb45a','#241a38'),d=-.6)
    lp_=c.pr(T(-1.14,3.26,0));sm=c.pr(T(-2.1,4.4,0));k_=c.k/max(1,lp_[2])/250
    if lp_[2]>1.2:
        S.add(sm[2]+.2,lambda:puff(f,sm[0],sm[1],t+3,16,1.5,-200*k_,-640*k_,36*k_,260*k_,'#4a3a78','#e8a0b0',.6))
        for w,dx in((-1.4,-1),(1.4,1)):
            q=c.pr(T(-2,.6,w));S.add(max(.5,q[2]-1.),lambda q=q,dx=dx:puff(f,q[0],q[1],t+2,9,.8,dx*330*k_,-90*k_,16*k_,150*k_,'#c8a0b8','#ffe0c0',.5,int(dx)))
    S.draw()
    if lp_[2]>.8:
        lx,ly=lp_[:2];fk=(.75+.25*math.sin(t*29)*math.sin(t*17))*(0.35 if int(t*24)%31 in(3,4,7) and t<t3 else 1);R=cl(k_,.6,3.2);air(f,lx,ly,520*R,'#ffd890',.32*fk,light=.22)
        for q,a in((f.c,.9),(f.e,.6)):q.drawPath(poly([(lx-520*R,ly),(lx,ly-6*R),(lx+520*R,ly),(lx,ly+6*R)]),pt('#fff0c8',a*fk));q.drawPath(poly([(lx,ly-190*R),(lx+5*R,ly),(lx,ly+190*R),(lx-5*R,ly)]),pt('#fff0c8',a*fk))
    fl=ss(tp-.2,tp,t)*(1-ss(tp,tp+.35,t))
    if fl>0:[q.drawRect(skia.Rect.MakeWH(W,H),pt('#fff0c8',fl*.75)) for q in(f.c,f.e)]
    a=K('a2');b=tr+.1
    if a-.05<=t<b+.25:
        u=cl((t-a+.05)/.2);k=1+1.6*(1-u)**3;q=shake(t,14*(1-ss(a+.1,a+.6,t)));f.save();f.move(W/2+q[0],520+q[1]);f.move(0,-500*ss(b,b+.25,t)**2*2.2,k);title(f,'LAST TRAIN',0,0,220);f.restore()
# ------------------------------------------------------------ run: the whole train at speed
def _moonsky(f):grad(f,((0,'#060522'),(.3,'#161250'),(.5,'#3a2478'),(.62,'#7a3c8c')));PL.stars(f,170,1100,7);moon(f,980,420,105);PL.cloud(f,420,700,900,'#2c2468','#8a5aa0',4);ridge(f,1330,90,('#2c2264','#4a2c70'),4,depth=60)
def nearby(f,c,s):        # grass, bushes, posts and reaching dead streaking past right in front of the lens
    r=random.Random(12)
    for i in range(3):
        x=(i*9.+3-s)%27-10;q=c.pr((x,-.2,-7.4))
        if q[2]>1 and -900<q[0]<W+900:dead3(f,q[0],q[1],c.k/q[2],i+31,'reach',i%2==0,'#8a9aff','#100c28',ph=i*.3)
    for z,n,L,h,col,bl in((-8.3,26,16.,.75,'#0c0826',7),(-9.4,20,10.,.72,'#060414',15)):
        P=skia.Paint(Color4f=rgb(col),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,bl));k=c.k/(c.view((c.p[0],0,z))[2] or 1);p=skia.Path()
        for i in range(n):
            x=(i*L/n+r.random()*.4-s*(1 if z<-9 else 1))%L-L*.35+1.5;q=c.pr((x,-.3,z));k=c.k/max(.6,q[2]);b=i%5==0;w=(.75 if b else .32)*k;hh=h*(1.25 if b else 1)*r.uniform(.7,1.15)*k
            if b:p.addPath(blob([(q[0]-w,q[1]+200),(q[0]-w*.9,q[1]-hh*.5),(q[0]-w*.3,q[1]-hh),(q[0]+w*.4,q[1]-hh*.9),(q[0]+w,q[1]-hh*.35),(q[0]+w,q[1]+200)]))
            else:
                for j in range(7):a=q[0]+w*(j/3.-1);t_=a-hh*.35-r.uniform(0,.15)*k;p.addPath(poly([(a-.035*k,q[1]+60),(t_,q[1]-hh*r.uniform(.65,1.1)),(a+.035*k,q[1]+60)]))
        f.c.drawPath(p,P);f.e.drawPath(p,pt('#000000'));f.c.drawRect(skia.Rect.MakeLTRB(0,c.pr((c.p[0]-3,-.25,z))[1]-10,W,H),P) if z<-9 else None
    x=(5.-s)%14-7;q=c.pr((x,-.3,-8.8));k=c.k/max(.6,q[2])
    if q[2]>.8:P=skia.Paint(Color4f=rgb('#0a0722'),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14));f.c.drawRect(skia.Rect.MakeLTRB(q[0]-.09*k,q[1]-1.9*k,q[0]+.09*k,q[1]+90),P);f.c.drawRect(skia.Rect.MakeLTRB(q[0]-.38*k,q[1]-1.75*k,q[0]+.38*k,q[1]-1.35*k),P)
def run(f,t,d,K):
    s=16*t+4;sh=shake(t,.02);back(f,_moonsky,'moonsky');u=t/max(d,.1);c=Cam((8.4-2*u,1.5+sh[1],-11.8),(-3.7+sh[0],3.0,1),65,cy=1330);S=Space(f,c,sun=(.55,.7,-.5),fog=('#3a2a78',18,75),dark=.5);S.ground('#33246a','#1c1244',near='#0c0820');T=heading(1.5,0,0,0)
    rail(S,T,-34,16,s%.62,tie='#33264a',col='#b8b0e8');train3d(S,T,1,wheel=s);r=random.Random(4)
    for i in range(26):L=78;x=(r.uniform(0,L)-s)%L-50;S.pine(x,r.choice((6,9,13,18))+r.random()*3,r.uniform(14,21),cols=('#30266e','#120e34'),seed=i)
    for i in range(6):L=46;x=(i*7.7+r.random()*4-s)%L-26;S.stand((x,-.1,3.4+r.random()*1.5),lambda f,X,Y,k,i=i:dead(f,X,Y,k,i+3,'reach',i%2,'#8a9aff','#141030'))
    sm=c.pr(T(-2.1,4.4,0));k=c.k/sm[2]/200;S.add(sm[2]+.3,lambda:puff(f,sm[0],sm[1],t+3,20,1.3,-900*k,-430*k,40*k,230*k,'#3a3478','#b8a8e0',.6));w=c.pr(T(-2.2,.4,-1.4));S.add(w[2]-1.5,lambda:puff(f,w[0],w[1],t+3,14,.7,-520*k,-40*k,16*k,110*k,'#8a86c0','#e0d8ff',.45,3))
    S.draw();p=c.pr(T(-1.1,3.26,0));beam(f,p[0],p[1],p[0]+900,p[1]+60,p[0]+900,p[1]+420,'#ffe9a0',.6);nearby(f,c,s);r=random.Random(int(t*24))
    for _ in range(16):y=r.uniform(1150,2700);x=r.uniform(-200,W);[q.drawLine(x,y,x+r.uniform(160,520),y+4,ln('#c8c0ff',r.uniform(2,5),a)) for q,a in((f.c,.22),(f.e,.05))]
# ------------------------------------------------------------ exploded
def _grid(f):TR.grid(f)
OF=dict(boiler=(.2,4.5,0),cab=(-1.0,3.0,0),core=(0,1.75,0),chassis=(0,0,0),plow=(1.7,0,-.4),tender=(6.3,0,-5.4))
def exploded(f,t,d,K):
    te=K('c1',8);tc=K('c4',14);e=out(te,te+1.1,t,1.1)*(1-ss(tc,tc+1.1,t));drive=(1-cl(t/1.6))**2;roll=-13*drive+ (0 if t<K('c1',13) else 1.2*max(0,t-K('c2',18)+.0)*(t>K('c2',18)));dk=ss(K('c4',9),tc,t)
    fi,wa,st=ss(K('c1',11),K('c1',11)+.25,t),ss(K('c1',12),K('c1',12)+.25,t),ss(K('c1',13),K('c1',13)+.25,t);on=t>K('c2',18)-.1;spin=5*max(0,t-K('c2',18)+.1) if on else 0
    back(f,_grid,'grid')
    A0=((13,9,-21),(-1.5,1.6,0),46);A1=((9.5,13.2,-22),(.05,3.25,-1),56);A2=((13.5,3.4,-9.5),(5.0,1.8,-.7),50);A3=((9.8,9.5,-19.5),(-1.2,1.5,-4.6),40);A4=((13,5,-20),(-1.5,1.9,0),44)
    m1,m2,m3,m4=ss(te-.1,te+1.1,t),ss(K('c3')-.35,K('c3')+.75,t),ss(K('c4')-.35,K('c4')+.8,t),ss(tc-.1,tc+1.1,t);q=lambda i:lp(A0[i],A1[i],m1);mix3=lambda i:lp(lp(lp(lp(A0[i],A1[i],m1),A2[i],m2),A3[i],m3),A4[i],m4);fov=lerp(lerp(lerp(lerp(A0[2],A1[2],m1),A2[2],m2),A3[2],m3),A4[2],m4)
    pos,lk=mix3(0),mix3(1);an=(.085*math.sin(t*.42)+.02*t/d)*(1-.5*m2);co,si=math.cos(an),math.sin(an);dx,dz=pos[0]-lk[0],pos[2]-lk[2];pos=(lk[0]+dx*co-dz*si,pos[1]+.25*math.sin(t*.6),lk[2]+dx*si+dz*co)
    c=Cam(pos,lk,fov,cy=1140);S=Space(f,c,sun=(.3,.8,-.6),dark=.42,line='#0a0718');fl=-.04
    g3=mix('#4a4ad0','#c02838',dk);[(S.line3([(i,fl,-13),(i,fl,14)],g3,.02,.12,d=90,minw=1.5,a=.5),S.line3([(-18,fl,i-2),(18,fl,i-2)],g3,.02,.12,d=90,minw=1.5,a=.5)) for i in range(-18,19,2)]
    H_=lambda k:heading(3.9+OF[k][0]*e-13*drive,OF[k][1]*e,OF[k][2]*e,0);Tb,Tc,Tn,Tk,Tp,Td=[H_(k) for k in('boiler','cab','core','chassis','plow','tender')]
    pal=dict() if dk<=0 else {k:mix(v,'#5a0a18',.62*dk) for k,v in dict(boiler=NV,cab='#3a4676',roof='#7a3038',red=RD,brass=BR_,dark=DR,car='#7c2f3a',steel=GR,coal='#17121f').items()};lit=mix('#ffd27a','#3a0810',dk);coal=1-ss(K('c4',5),K('c4',10)+.2,t)
    if e<.03:rail(S,Tk,-30,9,(-13*drive)%.62,tie='#2a2660',col='#9a94e8');train3d(S,Tk,0,parts=('chassis','boiler','cab','plow','tender'),wheel=roll,pal=pal,lit=lit,coal=coal if t>te+3 else 1,lamp=dk<.7)
    else:
        from train3 import dash3
        if e>.7:
            for l in(-1.6,-6.2):dash3(S,Tb(l,1.4,0),Tn(l,3.1,0),d=60);dash3(S,Tn(l,1.4,0),Tk(l,1.1,0),d=60)
            dash3(S,Tk(-1.2,.8,0),Tp(-1.2,.8,0),n=6,d=60);dash3(S,Tk(-8,.8,0),Td(-8.7,2.6,0),n=8,d=60)
        kw=dict(pal=pal,lit=lit);train3d(S,Tk,0,parts=('chassis',),wheel=spin,**kw);train3d(S,Tb,0,parts=('boiler',),lamp=dk<.7,**kw);train3d(S,Tc,0,parts=('cab',),**kw);train3d(S,Tp,0,parts=('plow',),**kw);train3d(S,Td,0,parts=('tender',),coal=coal if t>te+3 else 1,wheel=0,**kw)
        # inside the boiler: water, fire tubes, firebox
        m=dist(S,Tn(-4,2.3,0));tr=lambda a,r=.72:(2.3+r*math.sin(a),r*math.cos(a));A=[math.pi+math.pi*i/10 for i in range(11)];F=lambda x:x*(1-dk);wc=mix('#16304a','#2a8ae0',F(wa))
        for a,b in zip(A,A[1:]):(y0,w0),(y1,w1)=tr(a),tr(b);S.face([Tn(-6.0,y0,w0),Tn(-1.6,y0,w0),Tn(-1.6,y1,w1),Tn(-6.0,y1,w1)],wc,cull=False,d=m+.3-(w0<0)*.2,line=False,glow=mix('#000000','#0e3a60',F(wa)))
        S.face([Tn(-6.0,2.3,-.72),Tn(-1.6,2.3,-.72),Tn(-1.6,2.3,.72),Tn(-6.0,2.3,.72)],mix('#1c4460','#4ac8ff',F(wa)),glow=mix('#000000','#1678b0',F(wa)),cull=False,d=m)
        hot=F(ss(K('c2',2),K('c2',6),t));[S.tube((-6.0,2.36,w),(-1.6,2.36,w),.055,.055,mix('#6a5a6a','#ff8a30',max(hot,.4*F(fi))),Tn,8,d=m-.1-i*.01) for i,w in enumerate((.42,.14,-.14,-.42))]
        bo=max(.25*F(wa),F(ss(K('c2',6),K('c2',9),t)))
        for i in range(int(46*bo)):r=random.Random(i);u=(t*r.uniform(.8,1.8)+r.random())%1;p=c.pr(Tn(r.uniform(-5.8,-1.8),2.05+.5*u+(u>.6)*(u-.6)*1.2*bo,r.choice((-.62,-.36,-.12,.12,.36,.6))));S.add(m-.05,lambda p=p,s=r.uniform(4,11)*(.5+u),u=u:f.c.drawCircle(p[0],p[1],s,ln('#e8fbff',3,1-u*.7)))
        for l in(-6.0,-1.6):p=S.path([Tn(l,*tr(a)) for a in np.linspace(0,2*math.pi,22,endpoint=False)]);p and S.add(m+(.4 if l<-3 else -.3),lambda p=p:(f.c.drawPath(p[0],ln('#8a86a8',9)),f.c.drawPath(p[0],ln('#0a0718',2))))
        S.box((-7.4,1.3,-.8),(-6.15,3.05,.8),mix('#5a3038','#30101c',dk),Tn,d=m+.1);q0=[Tn(-7.25,1.45,-.81),Tn(-6.3,1.45,-.81),Tn(-6.3,2.9,-.81),Tn(-7.25,2.9,-.81)];fr=F(max(.25*(e>.5),fi));S.face(q0,mix('#1a0c18','#ff6a20',fr),glow=mix('#000000','#ff6a20',fr),cull=False,d=m-.2)
        def flm():
            p=[c.pr(z) for z in q0];pp=poly([z[:2] for z in p]);inside(f,pp,lambda:TR.flames(f,(p[0][0]+p[1][0])/2,p[0][1]+14,abs(p[1][0]-p[0][0])*1.25,abs(p[2][1]-p[1][1])*(.35+.65*fr)*(1-dk),int(t*12)%40))
        if fr>.05:S.add(m-.25,flm)
        # the energy on its way: coal in, steam out
        def flow(P,a,b,col,n=9,rad_=.07,sp=1.,glow=.9):
            if not a<=t:return
            Q=[v3(*p) for p in P];L=[0]
            for x,y in zip(Q,Q[1:]):L.append(L[-1]+np.linalg.norm(y-x))
            fade=1-ss(b,b+.4,t)
            if fade<=0:return
            head=L[-1]*ss(a,a+.7,t)
            for i in range(n):
                s=((i/n+t*sp/L[-1]*3)%1)*L[-1]
                if s>head:continue
                j=max(k for k in range(len(L)-1) if L[k]<=s);p=c.pr(Q[j]+(Q[j+1]-Q[j])*((s-L[j])/(L[j+1]-L[j])));R=rad_*c.k/p[2];S.add(.6,lambda p=p,R=R:(air(f,p[0],p[1],R*3.4,col,.5*fade,light=.6),light(f,oval(p[0],p[1],R,R),mix(col,'#ffffff',.5),a=fade)))
        flow([Td(-10.6,3.3,0),Td(-9.5,5.6,1.5),Tn(-7.9,3.6,-1.6),Tn(-6.8,2.0,-1.0)],K('c2',1),K('c2',6),'#ff9a3c')
        ps=K('c2',10);flow([Tn(-3.6,2.9,0),Tb(-3.6,1.2,-1.2),Tn(-2.4,1.6,-1.6),Tk(-2.2,1.3,-1.25)],ps,K('c3')+.2,'#dff6ff',14,.09,1.6);sp_=K('c1',13)-.1;t>sp_ and S.add(.6,lambda q=c.pr(Tb(-3.6,3.7,0)):puff(f,q[0],q[1],min(t-sp_,9),8,1.3,-120,-330,26,150,'#8ac8f0','#f4fcff',.6*(1-dk)*(1-m2)))
        if on:
            q=c.pr(Tk(-2.2,.8,-1.4));pp=q;kk=c.k/q[2]/150;S.add(.7,lambda:puff(f,q[0],q[1],t,9,.7,110*kk,-60*kk,14*kk,85*kk,'#8ac8f0','#f0fbff',.55*(1-dk)))
        # the dead, meeting the plow
        if m2>.02 and m3<.98:
            h=K('c3',2)+.15;x0=5.6;rush=2.6*ss(h-.35,h,t);Tq=Tp
            if t<h:S.stand((x0+2.1-1.2*ss(K('c3'),h,t),fl,-.55),lambda f,X,Y,k:dead(f,X,Y,k,5,'reach',1,'#ff5a4a','#241a4a'))
            else:u=t-h;S.stand((x0+1.0+3.4*u,fl+4.2*u-4.6*u*u,-.55-2.6*u),lambda f,X,Y,k:(f.save(),f.move(X,Y-.9*k,1,420*u),dead(f,0,.9*k,k,5,'reach',1,'#ff5a4a','#241a4a'),f.restore())) if u<1.15 else None;u<.22 and S.add(.5,lambda p=c.pr((x0+.9,1.,-.6)),u=u:speed(f,p[0],p[1],46,60+900*u,'#fff0c0',1.6*(1-u/.22),4))
        if m1>.6 and m2<.25:
            a=(m1-.6)/.4*(1-m2*4);man(S,(5.35,fl,-3.4),a)
    S.draw();g=lambda T,*p:c.pr(T(*p))[:2]
    if dk>0:[q.drawRect(skia.Rect.MakeWH(W,H),pt(k,a*dk)) for q,k,a in((f.c,'#2a0008',.42),(f.e,'#000000',.5))];air(f,W/2,1200,1500,'#ff2030',.10*dk*(1+math.sin(t*9)),light=.4)
    ha=ss(.3,.8,t)*(1-ss(K('c3')-.4,K('c3'),t))
    if ha>0:f.save();f.move(0,-160*(1-ha)*2);TR.header(f,'HOW SHE KEEPS US ALIVE',400);f.restore()
    def lab(a,b,s,sub,x,y,p,**k):
        if not a<=t<b:return
        u=ss(a,a+.25,t);v=1-ss(b-.2,b,t);f.save();b_=skia.Rect.MakeWH(W,H);P=skia.Paint(Alphaf=v)
        if v<1:f.c.saveLayer(b_,P);f.e.saveLayer(b_,P)
        lx,ly=x,y;w=max(font('bold',k.get('size',76)).measureText(s),font('semi',k.get('size',76)*.66).measureText(sub));f.move(x+w/2,y,.6+.4*out(a,a+.28,t,2.2));f.move(-x-w/2,-y);TR.tag(f,s,sub,x,y,*p,**k);v<1 and (f.c.restore(),f.e.restore());f.restore()
    e3=K('c3')-.3
    if e>.5:
        lab(K('c2',1),e3,'FIREBOX','burns coal at 2,000°F',70,1165,g(Tn,-6.9,1.6,-.82),end='r',up=True,size=74);lab(K('c2',6),e3,'BOILER','turns water into steam',90,510,g(Tb,-5.4,2.6,-.7),end='r',size=76);lab(K('c2',14),e3,'PISTON','pushes the wheels',760,1790,g(Tk,-2.2,.9,-1.3),end='l',up=True,size=74)
        lab(K('c3',1),K('c4')-.2,'PLOW','clears the track',740,930,g(Tp,-.5,.9,-.4),end='r',size=84);lab(K('c4',2),tc,'TENDER','coal + water',110,600,g(Td,-11.9,1.8,-1.3),end='r',size=84)
    # live readout under the captions
    if t>te and dk<1:
        a=ss(te+.3,te+.8,t)*(1-m2 if t<K('c4') else m3);b=2330
        if a>.02:
            q=lambda k,z:None;v=((('FIRE','#ff8a3c',max(.03,fi*(.55+.35*ss(K('c2',1),K('c2',4),t)))),('WATER','#3ab8ff',max(.03,wa*.8)),('STEAM','#e8f6ff',max(.03,st*(.3+.6*ss(K('c2',7),K('c2',11),t))))) if t<K('c4')-.4 else (('COAL LEFT','#ffb03a' if coal>.3 else '#ff4a3a',coal),))
            for i,(s,col,x) in enumerate(v):
                y=b+i*92;x=cl(x+.012*math.sin(t*9+i));P=pt('#ffffff');text(f,s,290 if len(v)>1 else 440,y+22,68,mix('#1a1a50',col if x>.1 else '#8a86c0',a),'r');X=325 if len(v)>1 else 475;WW=800 if len(v)>1 else 680;f.c.drawPath(rect(X,y-24,WW,48,10),pt('#141240',a));f.c.drawPath(rect(X,y-24,WW,48,10),ln(col,4,a*.7));light(f,rect(X+7,y-17,(WW-14)*x,34,6),col,a=a)
def man(S,P,a):
    def dr(f,X,Y,k):
        col='#9adfff';h=1.8*k;[f.c.drawPath(z,pt(col,a)) for z in(oval(X,Y-h*.93,h*.062,h*.075),blob([(X-h*.13,Y-h*.80),(X,Y-h*.86),(X+h*.13,Y-h*.80),(X+h*.15,Y-h*.46,1),(X+h*.10,Y-h*.46,1),(X+h*.085,Y-h*.70,1),(X+h*.085,Y,1),(X+h*.015,Y,1),(X,Y-h*.44,1),(X-h*.015,Y,1),(X-h*.085,Y,1),(X-h*.085,Y-h*.70,1),(X-h*.10,Y-h*.46,1),(X-h*.15,Y-h*.46,1)]))]
        b=X+h*.30;[(z.drawLine(b,Y,b,Y-h,ln('#ffd98a',5,q*a)),z.drawLine(b-12,Y,b+12,Y,ln('#ffd98a',5,q*a)),z.drawLine(b-12,Y-h,b+12,Y-h,ln('#ffd98a',5,q*a))) for z,q in((f.c,1),(f.e,.5))];a>.9 and text(f,'6 ft',b,Y-h-22,46,'#ffd98a')
    S.stand(P,dr)
# ------------------------------------------------------------ forest and tunnel: riding on the side of the engine, looking ahead
def forest(f,t,d,K):
    V=15.;s=V*t;tm=K('e1',8)+.45;zt=V*(tm-t);inn=ss(tm-.12,tm+.12,t);sh=shake(t,.035);back(f,_moonsky,'moonsky2' if 0 else 'moonsky')
    T=heading(0,0,0,90);c=Cam((2.55+sh[0]*.5,3.05+sh[1],-6.0),(-.35+sh[0],2.35+sh[1],9),70,cy=1240,roll=sh[0]*14);S=Space(f,c,sun=(.6,.7,-.4) if inn<.5 else (.2,.3,.9),fog=('#3a2a78',14,60) if inn<.5 else ('#05030c',6,34),dark=.55)
    if inn<.5:S.ground('#33246a','#1c1244',near='#0c0820')
    else:[q.drawRect(skia.Rect.MakeWH(W,H),pt('#030208')) for q in(f.c,f.e)]
    p0,p1=c.pr((0,0,3)),c.pr((0,0,60));rail(S,T,-7,46 if inn<.5 else 30,s%.62,col='#ffe0b0',tie='#5a3a58',far=9)
    train3d(S,T,0,wheel=s,parts=('chassis','boiler','cab','plow') if 0 else ('chassis','boiler','plow'));r=random.Random(4)
    arch=[(3.1,-.2),(3.1,3.2),(2.7,4.6),(1.7,5.6),(0,6.0),(-1.7,5.6),(-2.7,4.6),(-3.1,3.2),(-3.1,-.2)]
    if inn<.5:
        far_=max(8,min(70,zt))
        for i in range(34):L=72;z=(i*2.1+r.random()*1.5-s)%L-5;sd=-1 if i%2 else 1;x=sd*(4.4+r.random()**2*9);h=r.uniform(14,22);z<zt-1 and z>-3.5 and S.pine(x+(1.2 if sd>0 else -.5),z,h,-.2,(mix('#3a2e7a','#c88a78',cl(1-abs(z-12)/16)*.45*(abs(x)<8)),'#100c2c'),i)
        for i in range(9):
            L=54;z=(i*6+r.random()*4-s)%L-4;x=-(2.5+r.random()*1.2) if i%3==1 else 3.5+r.random()*.9
            if z<zt-1.5:S.stand((x,-.1,z),lambda f,X,Y,k,i=i,z=z:dead(f,X,Y,k,i+20,'reach',i%2==0,mix('#8a7ad0','#ffe0a0',cl(1.3-abs(z-7)/16)),mix('#1c1638','#6a4a48',cl(1-abs(z-7)/16))))
        if zt<62:     # the hill and the tunnel mouth, rushing at us
            D=zt+1;hill=[(-40,-.3),(-34,9),(-20,15),(-9,17.5),(3,18.5),(14,16.5),(26,12),(40,6),(40,-.3)];Q=S.path([(x,y,zt) for x,y in hill]);M=S.path([(x,y,zt) for x,y in arch]);R=S.path([(x*1.22,y*1.13 if y>0 else y,zt) for x,y in arch])
            def hl():
                if Q:wash(f,Q[0],((0,S.fogged('#3a2a6e',zt)),(1,S.fogged('#140e2c',zt))),0,c.pr((0,18,zt))[1],0,c.pr((0,0,zt))[1])
                if R:f.c.drawPath(R[0],pt(S.fogged('#8a6a7a',zt)));f.c.drawPath(R[0],ln('#120a20',5))
                if M:f.c.drawPath(M[0],pt('#030208'));f.e.drawPath(M[0],pt('#000000'));f.c.drawPath(M[0],ln('#120a20',6))
            S.add(D+20,hl)
    else:
        for j in range(12,-3,-1):
            z0=j*3.2-(s%3.2);z1=z0+3.2
            if z1<-5.4:continue
            lit_=cl(1-abs((z0+1.6)-9)/13);jj=j+int(s//3.2)
            for a,b in zip(arch,arch[1:]):S.face([(a[0],a[1],z0),(b[0],b[1],z0),(b[0],b[1],z1),(a[0],a[1],z1)],mix('#0c0818','#7a5248' if jj%2 else '#5a3c44',lit_*.9),cull=False,flat=True,line=False,d=60+z0)
            P=[(x*.96,y*.97,z0) for x,y in arch];S.line3(P,mix('#080510','#b07a58',lit_),.16,d=59.9+z0)
        for i in range(16):
            L=48;z=(i*3+r.random()*2-s)%L-4;sd=-1 if i%2 else 1;y=r.uniform(.8,4.0);q=c.pr((sd*2.95,y,z))
            if q[2]>1:R=max(3,.05*c.k/q[2]);S.add(30,lambda q=q,R=R:[(light(f,oval(q[0]+o_,q[1],R,R*.8),'#ff3a30'),air(f,q[0]+o_,q[1],R*4,'#ff2a20',.4,light=.5)) for o_ in(-R*2.1,R*2.1)])
        for i in range(5):L=48;z=(i*9.6+r.random()*3-s)%L-3;S.stand((-2.35 if i%2 else 2.6,-.1,z),lambda f,X,Y,k,i=i,z=z:dead(f,X,Y,k,i+40,'climb' if i%3==0 else 'reach',i%2==0,mix('#3a1a20','#ffb070',cl(1-abs(z-8)/12)),'#1c1218'))
    S.draw();p=c.pr((0,3.3,.5));q=c.pr((0,1.2,30));beam(f,p[0],p[1],q[0]-360,q[1]+80,q[0]+430,q[1]+80,'#ffe9b0',.42)
    if inn>.5:
        q=c.pr((1.45,1.0,-1.5));sparks(f,q[0],q[1],t,90,1.1,(-2.6,.2),900,1);u=c.pr((2.0,4.2,1));sparks(f,u[0],u[1],t+3,60,1.,(.2,2.6),800,5)
    fl=max(0,1-abs(t-tm)/.10);fl and f.c.drawRect(skia.Rect.MakeWH(W,H),pt('#000000',fl))
    sm=c.pr((0,4.4,-2.1));puff(f,sm[0],sm[1],t+3,16,.8,260,-300 if inn<.5 else 60,40,260,'#3a3070' if inn<.5 else '#1a1220','#b8a0d0' if inn<.5 else '#8a6050',.5)
# ------------------------------------------------------------ supplies: light projected on a white model
def _room(f):grad(f,((0,'#05040f'),(.35,'#0e0b20'),(1,'#050410')))
def supplies(f,t,d,K):
    back(f,_room,'room');tq,tw,tc_=K('f1',3),K('f1',7),K('f1',12);t2=K('f2');pw=ss(.12,.2,t)*(0 if .26<t<.33 else 1);kd=K('f2',4)+.35;die=1. if t>=kd else .4*ss(K('f2',1),kd,t);fk=(1-die)*(1-.35*(die>0)*(int(t*24)%5 in(0,2)));L=pw*max(.0,fk)
    a=.10*math.sin(t*.35-.7);x0,z0_=4.5-.7,-21+.3;R=(5.4+a*14,13.2-.1*t,-22+.14*t);c=Cam(R,(1.15,.3,-1.7),68.5-.4*t,cy=1270);S=Space(f,c,sun=(.1,.9,-.35),fog=('#15122a',16,110),dark=.42,line='#4a4660');T=heading(5.5,0,6.6,57)
    amb=lambda col:mix('#0c0a18',col,.16+.84*L);S.box((-14,-.9,-16),(14,-.25,15),amb('#3a3650'),d=80);PX,PY=660,190
    if L>0:
        e=[c.pr(p) for p in((-9,-.25,-13),(9,-.25,-13),(9,-.25,11),(-9,-.25,11))]
        for q,b in((f.c,.20*L),(f.e,.06*L)):q.drawPath(poly([(PX-16,PY+34),(PX+16,PY+34),(e[1][0]+40,e[1][1]),(e[0][0]-40,e[0][1])]),skia.Paint(Shader=lin(0,PY,0,1750,((0,'#cfe4ff',b*2.6),(.5,'#a8c4ff',b),(1,'#8aa8ff',b*.25))),AntiAlias=True))
    S.face([(-9,-.24,-13),(9,-.24,-13),(9,-.24,11),(-9,-.24,11)][::-1],amb('#4a4a78'),cull=False,flat=True,d=79,line=False)
    for i in range(19):S.line3([(-9+i,-.23,-13),(-9+i,-.23,11)],amb('#6a7ae0'),.02,.10*L,d=78,minw=1.2,a=.5)
    for i in range(25):S.line3([(-9,-.23,-13+i),(9,-.23,-13+i)],amb('#6a7ae0'),.02,.10*L,d=78,minw=1.2,a=.5)
    cr=lerp(-18.8,-16.2,ss(.8,d,t));zz=T(cr,0,0)
    for i in range(4):rr=(2.9-i*.7)*(1+.04*math.sin(t*5-i));S.face([(zz[0]+rr*math.cos(u),-.22,zz[2]+rr*math.sin(u)) for u in np.linspace(0,2*math.pi,36,endpoint=False)],mix('#12060c',mix('#5a1830','#ff3a3a',.25+i*.22),.15+.85*L),glow=mix('#000000',mix('#200008','#a01818',i/3),L),cull=False,flat=True,d=77-i*.1,line=False)
    rail(S,T,-19,3.5,0,col=amb('#e9e6ee'),tie=amb('#8a869c'))
    for x_,z_,h_,q_ in((-6.9,-8.2,2.0,1),(-7.6,-11.6,2.5,4),(3.4,-11.8,2.2,6),(-6.0,-12.4,1.8,8),(5.3,-9.4,1.9,9),(-5.6,6.8,2.4,10),(-7.8,4.2,2.6,11),(-2.4,8.4,2.2,12)):S.pine(x_,z_,h_,cols=(amb('#c9c6d4'),amb('#8c88a0')),seed=q_)
    train3d(S,T,0,white=True)
    D=dist(S,T(-10.8,2,0))-1.2;w=-1.33;ql=lambda a,b,y0,y1,col,g,d=0:S.face([T(a,y0,w),T(b,y0,w),T(b,y1,w),T(a,y1,w)],col,glow=g,cull=False,flat=True,d=D-d,line=False)
    fill=ss(.35,1.0,t);cv=lerp(fill,.17,ss(tc_,tc_+1.0,t));wv=lerp(fill,.25,ss(tw,tw+.9,t));bl=lambda v:1 if v>.3 or int(t*5)%2 else .55
    if L>.05:
        ql(-12.9,-8.7,1.08,1.92,mix('#d0cdd8','#16305c',L),mix('#000000','#04101e',L));ql(-12.9,-8.7,1.08,1.08+.84*wv+.012*math.sin(t*6),mix('#d0cdd8','#38c8ff',L),mix('#000000','#1a90c8',L),.01);ql(-12.9,-8.7,1.98,2.54,mix('#d0cdd8','#4a3018',L),mix('#000000','#140a02',L));ql(-12.9,-8.7,1.98,1.98+.56*cv,mix('#d0cdd8','#ffb03a' if cv>.3 else '#ff7a2a',L*bl(cv)),mix('#000000','#e08a10',L*bl(cv)),.01)
        for y0,y1,k in((1.08,1.92,'#8adfff'),(1.98,2.54,'#ffd08a')):
            for i in range(1,4):y=y0+(y1-y0)*i/4;S.line3([T(-12.9,y,w-.01),T(-12.55,y,w-.01)],k,.03,.4*L,d=D-.02,a=L)
            S.line3([T(-12.9,y0,w-.01),T(-8.7,y0,w-.01),T(-8.7,y1,w-.01),T(-12.9,y1,w-.01),T(-12.9,y0,w-.01)],k,.03,.5*L,d=D-.02,a=L)
    Dc=dist(S,T(-4.2,2,0))-1.5
    if L>.05:
        nl=6.2-.42*12*0;bt=lerp(1,.25,ss(tc_,tc_+1,t))
        for i in range(0,12,2):l=-6.2+i*.42;S.face([T(l,1.95,-.80),T(l+.2,1.95,-.80),T(l+.2,2.5,-.84),T(l,2.5,-.84)],mix('#d8d4e0','#ff9a48',L*bt),glow=mix('#000000','#8a3a08',L*bt),flat=True,cull=False,d=Dc-.02,line=False)
    for i in range(0,20):l=-18.6+i*1.1;S.line3([T(l,-.2,-1.9),T(l,-.2,-2.5 if i%5 else -3.0)],'#ffe9a0',.05,.5*L,d=70,minw=3,a=max(.05,L))
    S.line3([T(-18.6,-.2,-1.9),T(2.2,-.2,-1.9)],'#ffe9a0',.05,.5*L,d=70,minw=3,a=max(.05,L));tt=two(t)
    for i in range(12):r=random.Random(i+8);u=r.uniform(0,6.28);q=.3+r.random()*1.7;S.stand((zz[0]+q*math.cos(u),-.2+.05*abs(math.sin(tt*5+i)),zz[2]+q*math.sin(u)),lambda f,X,Y,k,i=i:white(f,lambda:dead(f,X,Y,k,i+30,'reach' if i%3 else 'walk',0,rim='#c8b8c0',body='#8a8090')),d=-.2)
    S.draw()
    if L<1:[q.drawRect(skia.Rect.MakeWH(W,H),pt('#04030a',.72*(1-L))) for q in(f.c,f.e)]
    red=ss(t2,t2+1,t);air(f,*c.pr(zz)[:2],520,'#ff2a30',.35*red*(.7+.3*math.sin(t*8)),light=.5)
    # the can: projected big on the wall behind the model
    if t>=tq-.05 and L>.02:
        u=out(tq-.05,tq+.3,t,2.);x,y=190,600;f.save();f.move(x,y,.85*u);P=skia.Paint(Alphaf=L);f.c.saveLayer(None,P);f.e.saveLayer(None,P);body=rect(-78,-100,156,200,14)
        light(f,body,'#e84a3a');f.e.drawPath(body,pt('#000000',.55));[f.c.drawPath(rect(-84,yy,168,24,9),pt('#ffe0d0')) for yy in(-112,90)];f.c.drawPath(rect(-78,-46,156,92),pt('#fff0dc'));text(f,'BEANS',0,18,50,'#a02418',out=None);[f.c.drawLine(-78+i*0,yy,78,yy,ln('#a82c22',4)) for i,yy in enumerate((-74,-62,62,74))];text(f,'x 1',150,30,92,'#ffb0a0','l',glow='#c03028');f.c.restore();f.e.restore();f.restore()
    cel(f,rect(PX-95,PY-60,190,78,10),'#2a2640','#141126','#05040a',5);L>0 and (light(f,oval(PX,PY+22,30,13),'#e8f2ff',a=L),air(f,PX,PY+30,170,'#cfe4ff',.5*L,light=.4))
    if L>.02:
        f.save();P=skia.Paint(Alphaf=L);f.c.saveLayer(None,P);f.e.saveLayer(None,P);text(f,'DAY 79',W/2,430,150,'#ff8a7a',glow='#c03028');g=lambda *p:c.pr(T(*p))[:2]
        def lab(a,s,sub,x,y,p,**k):
            if t>=a:u=out(a,a+.28,t,2.);f.save();f.move(x+120,y,.6+.4*u);f.move(-x-120,-y);TR.tag(f,s,sub,x,y,*p,**k);f.restore()
        lab(tq,'FOOD','one can left',640 if 0 else 500,790,g(-7.3,3.9,-1.2),end='r',col='#ff6a5a') if 0 else None
        lab(tc_,'COAL','40 miles left',80,850,g(-11.6,2.08,-1.35),end='r',col='#ffb03a',size=74);lab(tw,'WATER','a quarter tank',790,1640,g(-9.2,1.2,-1.35),end='l',up=True,size=74);u=ss(1.0,1.4,t);u>.5 and text(f,'3 miles behind us',90,1790,62,'#ffc0b0','l',glow='#80201a');f.c.restore();f.e.restore();f.restore()
# ------------------------------------------------------------ the wheels, close: braking (brake) and pulling away (wheels)
def _low(f):grad(f,((0,'#0a0828'),(.3,'#221a58'),(.55,'#4a2c74'),(.7,'#6a3a70')));PL.stars(f,60,700,9)
def close(f,t,trav,spin,cam,look,fov,fx,warm='#5a3a68',sh=.01,seed=0,l0=-26,l1=4):
    back(f,_low,'low');q=shake(t,sh);c=Cam((cam[0],cam[1]+q[1],cam[2]),(look[0]+q[0],look[1]+q[1],look[2]),fov,cy=1340);S=Space(f,c,sun=(.55,.6,-.7),fog=('#2a1c50',9,45),dark=.5);S.ground(warm,'#2c1c44',near='#0c0818');T=heading(0,0,0,0)
    r=random.Random(3)
    for i in range(12):L=60;x=(i*5+r.random()*3-trav)%L-34;S.pine(x,7+r.random()*8,r.uniform(12,18),cols=('#2a2060','#0e0a28'),seed=i)
    P=[c.scr(z) for z in clip([c.view(p) for p in((-40,-.2,-3.4),(30,-.2,-3.4),(30,-.2,2.4),(-40,-.2,2.4))],.3)];wash(f,poly(P),((0,'#4a3058'),(1,'#1c1230')),0,1200,0,2700,blur=14)
    for i in range(150):
        L=16;x=(r.uniform(0,L)-trav)%L-11;z=r.uniform(-2.7,-.9);p=c.pr((x,-.17,z))
        if p[2]>.5:w=.05*c.k/p[2]*r.uniform(.5,1.2);f.c.drawPath(oval(p[0],p[1],w,w*.55),pt(r.choice(('#7a5470','#241638','#9a6c78')),.7))
    rail(S,T,l0,l1,trav%.62,tie='#3a2646',col='#e0d0f0');train3d(S,T,0,wheel=spin,lamp=cam[0]>-3);S.draw();fx(c,T)
def brake(f,t,d,K):
    a=K('g4',5);v0,v1=11.,2.2;b=1.5;u=max(0,t-a);D=v0*t if t<a else v0*a+(v0*u-(v0-v1)*u*u/(2*b) if u<b else (v0+v1)/2*b+v1*(u-b));on=ss(a,a+.12,t)*(1-ss(a+b-.1,a+b+.5,t))
    def fx(c,T):
        if on>0:
            for l,s in((-3.5,1),(-4.95,2),(-6.4,3)):p=c.pr(T(l-.05,.02,-.8));k=c.k/p[2]/420;air(f,p[0],p[1],240*k,'#ffb050',.6*on,light=.8);sparks(f,p[0],p[1],t+s,120*on,1.1*k,(-3.05,-2.2),1100,s)
        p=c.pr(T(-2.2,.5,-1.3));k=c.k/p[2]/420;puff(f,p[0],p[1],t+3,8,1.0,-420*k,-160*k,40*k,260*k,'#5a5080','#d8c8e8',.45)
    m=ss(0,d,t);close(f,t,D,D,lp((-1.5,.52,-3.1),(-2.2,.42,-2.7),m),(-4.9,.95,-.6),62,fx,sh=.012+.03*on)
def wheels(f,t,d,K):
    a=K('l3',7);sl=9*(t if t<a else a)*(1 if t<a else 1);u=max(0,t-a);tr=.10*min(t,a)+(1.2*u+2.6*u*u);sp=.10*min(t,a)+8.5*min(t,a)-1.1*math.sin(min(t,a)*4)+(1.2*u+2.6*u*u);rel=ss(a,a+.25,t)
    def fx(c,T):
        for l,s in((-3.5,1),(-4.95,2),(-6.4,3)):
            p=c.pr(T(l,.02,-.8));k=c.k/p[2]/420
            if t<a+.1:air(f,p[0],p[1],200*k,'#ffb050',.5,light=.6);sparks(f,p[0],p[1],t+s,80,k,(-3.0,-2.3),800,s)
        p=c.pr(T(-2.2,.6,-1.45));k=max(.9,c.k/p[2]/300);puff(f,p[0],p[1],t+3,12+8*rel,1.2,(330+260*rel)*k,-330*k,70*k,(330+260*rel)*k,'#6a6090','#f0e4f4',.55+.15*rel)
        if rel>0:p=c.pr(T(-5.0,.3,-1.5));puff(f,p[0],p[1],u,16,1.3,620*k,-260*k,80*k,560*k,'#6a6090','#f4e8f4',.5*(1-ss(.8,1.8,u)),9)
    m=ss(a,d,t);close(f,t,tr,sp,lp((-8.7,.48,-2.15),(-10.4,1.0,-2.9),m),lp((-3.,1.05,-.95),(-2.,1.75,-.9),m),lerp(64,68,m),fx,sh=.02+.012*rel)
# ------------------------------------------------------------ on the roof
def _yard(f):grad(f,((0,'#06051c'),(.3,'#1a1248'),(.5,'#4a2068'),(.6,'#a03860')));PL.stars(f,140,900,12);moon(f,640,560,190,'#ffd9b0');PL.cloud(f,900,760,800,'#3a2464','#c86a80',6);ridge(f,1330,60,('#2c1c54','#4a2454'),8,depth=80)
def roof(f,t,d,K):
    hk=[K('l1',4),K('l1',4)+.42];sh=shake(t,.02+.05*max([math.exp(-7*(t-h)) for h in hk if t>=h] or [0]));tt=two(t);c=Cam((.25+sh[0],5.3+sh[1],-10.75),(.0,4.45,-17),58-6*t/max(d,.1),cy=1180);back(f,_yard,'yardsky');S=Space(f,c,sun=(.2,.6,-.8),fog=('#5a2458',10,60),dark=.5);S.ground('#4a2458','#24143e',near='#0c0818');T=heading(0,0,0,90)
    r=random.Random(6)
    for i in range(16):S.pine((-1)**i*(7+r.random()*14),-24-r.random()*22,r.uniform(13,20),cols=('#33205a','#120c2c'),seed=i)
    for a,b in(((-9,0,-30),(-5,4.6,-20)),((5,0,-36),(10,5.4,-26))):S.box(a,b,'#3a2650');S.box((a[0]-.3,b[1],a[2]-.3),(b[0]+.3,b[1]+.3,b[2]+.3),'#2a1a3c')
    for i in range(16):x=(-1)**i*(2.4+r.random()*3.5);S.stand((x,-.1,-15-r.random()*15),lambda f,X,Y,k,i=i:dead(f,X,Y,k,i+60,'reach',i%2==0,'#ff9a7a','#1a1030'))
    train3d(S,T,1,parts=('tender','car'),wheel=0,coal=1.);[S.box((-.32,3.82,z-.9),(.32,3.88,z+.85),'#6a4a58',d=dist(S,(0,3.85,z))-.5) for z in np.arange(-24.5,-13.8,1.9)]
    for i,(x,z,v,p) in enumerate(((-.55,-20.0,1.5,'reach'),(.62,-22.6,1.7,'reach'),(-.1,-24.4,1.2,'walk'))):z+=v*tt;S.stand((x+.07*math.sin(tt*9+i),3.83+.05*abs(math.sin(tt*8+i)),z),lambda f,X,Y,k,i=i,p=p:(f.save(),f.move(X,Y,1,6*math.sin(tt*8+i)),dead3(f,0,0,k,i+70,p,i%2==0,'#ffb080','#20142e',ph=tt*1.3+i*.4),f.restore()),d=-6)
    for i,(x,z,u,v) in enumerate(((-.62,-13.25,2.0,2.3),(.72,-13.2,1.75,1.98),(.12,-13.3,1.62,1.9))):      # hands over the front edge; one of them is nearly up
        S.stand((x+.03*math.sin(tt*11+i),lerp(u,v,ss(i*.35,1.1+i*.35,tt))+.03*math.sin(tt*9+i),z),lambda f,X,Y,k,i=i:dead3(f,X,Y,k,83+i,'climb',i%2==0,'#ffb080','#20142e'),d=-8)
    for i in range(6):
        x=(-1.38,1.4)[i%2];z=-15.3-i*1.15;y=lerp(2.9,3.6,ss(i*.15,.8+i*.15,tt));S.stand((x*1.12,y-.9,z),lambda f,X,Y,k,i=i:dead(f,X,Y,k,i+80,'climb',i%2,'#ffb080','#20142e'),d=14)
    S.draw()
