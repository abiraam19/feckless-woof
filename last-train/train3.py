"""Train and explainer shots in true-scale 3D: 1 hook, 3 exploded, 6 supplies as a projection-mapped white model."""
from geo import *
import places as PL,train as TR
def dist(S,P):return float(np.linalg.norm(v3(*P)-S.c.p))
def rails3(S,T,l0,l1,y=0,step=.62,rail='#c9b6d8',tie='#3c2840',glow=0):      # track that always stays under the wheels
    for l in np.arange(l0,l1,step):S.box((l-.11,y-.22,-1.25),(l+.11,y-.06,1.25),tie,T,d=dist(S,T(l,y,0))+9)
    q=np.arange(l0,l1+1.5,1.5);[S.line3([T(a,y,w),T(b,y,w)],rail,.075,glow,d=dist(S,T((a+b)/2,y,w))+8) for w in(-.72,.72) for a,b in zip(q,q[1:])]
def dash3(S,A,B,col='#ff6ad0',n=14,w=.045,d=None):A,B=v3(*A),v3(*B);[S.line3([A+(B-A)*i/n,A+(B-A)*(i+.55)/n],col,w,.6,minw=3,d=d) for i in range(n)]
def decal(S,P4,s,col,size=1.,glow=None,d=None,name='bold'):      # words lying flat on a surface: corners top-left, top-right, bottom-right, bottom-left
    q=[S.c.pr(p) for p in P4]
    def dr():
        F=font(name,100);w=F.measureText(s);M=skia.Matrix();M.setPolyToPoly([skia.Point(0,0),skia.Point(w,0),skia.Point(w,76),skia.Point(0,76)],[skia.Point(z[0],z[1]) for z in q])
        for c,k in((S.f.c,col),(S.f.e,glow)):
            if k:c.save();c.concat(M);c.drawString(s,0,74,F,pt(k,1 if c is S.f.c else .7));c.restore()
    S.add(d or q[0][2],dr)
def hook(f):
    grad(f,((0,'#070620'),(.25,'#1a1450'),(.42,'#4a2470'),(.52,'#a03a80'),(.56,'#d8607e')));PL.stars(f,140,900,3);moon(f,1120,250,70);PL.cloud(f,300,900,900,'#3a2a70','#a04a86',4)
    c=Cam((2.5,1.3,0),(.75,2.75,11),62,cy=1240);S=Space(f,c,sun=(.5,.5,-.7),fog=('#5a2a6a',16,75),dark=.5);S.ground('#5a3270','#2c1c4c',near='#140c26');T=heading(0,0,10.6,-90);rails3(S,T,-40,10,rail='#ffd9b0',tie='#4a2c48')
    # ballast shoulder, lit by the lamp
    wash(f,poly([c.pr((x,-.2,z))[:2] for x,z in((-3,60),(3,60),(3,.8),(-3,.8))]),((0,'#8a5068'),(.25,'#6a3c5c'),(1,'#1c1230')),0,1300,0,2868,blur=26);r=random.Random(2)
    for _ in range(420):x,z=r.uniform(-2.3,2.3),1.2+r.random()**2*16;q=c.pr((x,-.18,z));s=.05*c.k/q[2]*r.uniform(.5,1.2);f.c.drawPath(oval(q[0],q[1],s,s*.6),pt(r.choice(('#a86a78','#2a1a3a','#c88a80')),.55))
    train3d(S,T,1)
    for i in range(20):
        for s in(-1,1):S.pine(s*(6.0+r.random()*10)+(1.0 if s>0 else 0),9+i*2.6,r.uniform(14,22),cols=('#2c2058','#0e0a26'),seed=i*3+s)
    for i,(x,z,fl) in enumerate((2.5-.16*z+u*.27*z,z,fl) for z,u,fl in((9.2,-.66,1),(6.9,-.92,1),(9.8,.52,-1),(7.4,.80,-1),(5.3,.86,-1),(12.5,.80,-1),(4.9,-.62,1))):S.stand((x,-.15,z),lambda f,X,Y,k,i=i,fl=fl:dead(f,X,Y,k,i+11,'reach' if i%3 else 'walk',fl,rim='#ffb45a'))
    lx,ly,_=c.pr(T(-1.14,3.26,0));sx,sy,_=c.pr(T(-2.1,4.4,0))
    S.add(12.5,lambda:PL.smoke(f,sx,sy,30,-430,-620,60,250,'#4a3a78','#e8a0b0',5,.75));S.add(11.2,lambda:[PL.smoke(f,*c.pr(T(-2,.6,w))[:2],12,dx,-60,40,130,'#c8a0b8','#ffe0c0',6,.5) for w,dx in((-1.4,-330),(1.4,330))])
    S.draw();air(f,lx,ly,520,'#ffd890',.30,light=.20)
    for q,a in((f.c,.9),(f.e,.6)):q.drawPath(poly([(lx-520,ly),(lx,ly-6),(lx+520,ly),(lx,ly+6)]),pt('#fff0c8',a));q.drawPath(poly([(lx,ly-190),(lx+5,ly),(lx,ly+190),(lx-5,ly)]),pt('#fff0c8',a))
    title(f,'LAST TRAIN',W/2,520,220);caption(f,[['If','this','train','stops,'],['we','die.']],5)
def exploded(f):
    TR.grid(f);c=Cam((9.5,13.2,-22),(-.1,3.3,-1),55,cy=1150);S=Space(f,c,sun=(.3,.8,-.6),dark=.42,line='#0a0718');fl=-.04
    for i in range(-16,17):S.line3([(i,fl,-9),(i,fl,14)],'#4a4ad0',.02,.12,d=90,minw=1.5,a=.5);S.line3([(-16,fl,i-2),(16,fl,i-2)],'#4a4ad0',.02,.12,d=90,minw=1.5,a=.5)
    H=lambda l,y,w:heading(3.9+l,y,w,0);B=(.2,4.5,0);C=(-1.0,3.0,0);N=(0,1.75,0);K=(0,0,0);P=(1.5,0,0);D=(6.3,0,-5.4)
    Tb,Tc,Tn,Tk,Tp,Td=[H(*q) for q in(B,C,N,K,P,D)]
    for l,w in((-1.6,0),(-6.2,0)):dash3(S,Tb(l,1.4,w),Tn(l,3.1,w),d=60);dash3(S,Tn(l,1.4,w),Tk(l,1.1,w),d=60)
    dash3(S,Tk(-1.2,.8,0),Tp(-1.2,.8,0),n=6,d=60);dash3(S,Tk(-8,.8,0),Td(-8.7,2.6,0),n=8,d=60)
    train3d(S,Tk,0,parts=('chassis',));train3d(S,Tb,0,parts=('boiler',));train3d(S,Tc,0,parts=('cab',));train3d(S,Tp,0,parts=('plow',));train3d(S,Td,0,parts=('tender',))
    # what is inside the boiler: water, fire tubes, firebox
    m=dist(S,Tn(-4,2.3,0));tr=lambda a,yy=0,r=.72:(2.3+r*math.sin(a)+yy,r*math.cos(a))
    A=[math.pi+math.pi*i/10 for i in range(11)]
    for a,b in zip(A,A[1:]):(y0,w0),(y1,w1)=tr(a),tr(b);S.face([Tn(-6.0,y0,w0),Tn(-1.6,y0,w0),Tn(-1.6,y1,w1),Tn(-6.0,y1,w1)],mix('#1c6ac0','#4ad0ff',max(0,-math.cos(a)*.0+.3)),cull=False,d=m+.3-(w0<0)*.2,line=False)
    S.face([Tn(-6.0,2.3,-.72),Tn(-1.6,2.3,-.72),Tn(-1.6,2.3,.72),Tn(-6.0,2.3,.72)],'#3ab8f0',glow='#0e4a70',cull=False,d=m)
    for i,w in enumerate((.42,.14,-.14,-.42)):S.tube((-6.0,2.36,w),(-1.6,2.36,w),.055,.055,'#ff9a48',Tn,8,d=m-.1-i*.01)
    r=random.Random(3)
    for _ in range(22):p=Tn(r.uniform(-5.8,-1.8),2.32,r.choice((-.62,-.36,-.12,.12,.36,.6)));q=c.pr(p);S.add(m-.05,lambda q=q,s=r.uniform(4,9):f.c.drawCircle(q[0],q[1],s,ln('#e8fbff',3)))
    for l in(-6.0,-1.6):p=S.path([Tn(l,*tr(a)) for a in np.linspace(0,2*math.pi,22,endpoint=False)]);S.add(m+(.4 if l<-3 else -.3),lambda p=p,l=l:(f.c.drawPath(p[0],ln('#8a86a8',9)),f.c.drawPath(p[0],ln('#0a0718',2))))
    S.box((-7.4,1.3,-.8),(-6.15,3.05,.8),'#5a3038',Tn,d=m+.1);q0=[Tn(-7.25,1.45,-.81),Tn(-6.3,1.45,-.81),Tn(-6.3,2.9,-.81),Tn(-7.25,2.9,-.81)];S.face(q0,'#ff6a20',glow='#ff6a20',cull=False,d=m-.2)
    def fl_():
        p=[c.pr(z) for z in q0];pp=poly([z[:2] for z in p]);f.save();[z.clipPath(pp,skia.ClipOp.kIntersect,True) for z in(f.c,f.e)];x=(p[0][0]+p[1][0])/2;TR.flames(f,x,p[0][1]+14,abs(p[1][0]-p[0][0])*1.25,abs(p[2][1]-p[1][1])*.95,3);f.restore()
    S.add(m-.25,fl_)
    # a person for scale, standing on the readout floor
    px=(5.65,fl,-4.6)
    def man(f,X,Y,k):
        col='#9adfff';h=1.8*k;[f.c.drawPath(z,pt(col)) for z in(oval(X,Y-h*.93,h*.062,h*.075),blob([(X-h*.13,Y-h*.80),(X,Y-h*.86),(X+h*.13,Y-h*.80),(X+h*.15,Y-h*.46,1),(X+h*.10,Y-h*.46,1),(X+h*.085,Y-h*.70,1),(X+h*.085,Y,1),(X+h*.015,Y,1),(X,Y-h*.44,1),(X-h*.015,Y,1),(X-h*.085,Y,1),(X-h*.085,Y-h*.70,1),(X-h*.10,Y-h*.46,1),(X-h*.15,Y-h*.46,1)]))]
        b=X-h*.32;[(z.drawLine(b,Y,b,Y-h,ln('#ffd98a',5,a)),z.drawLine(b-12,Y,b+12,Y,ln('#ffd98a',5,a)),z.drawLine(b-12,Y-h,b+12,Y-h,ln('#ffd98a',5,a))) for z,a in((f.c,1),(f.e,.5))];text(f,'6 ft',X,Y+56,50,'#ffd98a')
    S.stand(px,man);S.draw()
    g=lambda T,*p:c.pr(T(*p))[:2]
    TR.header(f,'HOW SHE KEEPS US ALIVE',400);return g,(Tb,Tc,Tn,Tk,Tp,Td)
def shot3(f):
    g,(Tb,Tc,Tn,Tk,Tp,Td)=exploded(f)
    for s,sub,x,y,p,k in((
        ('BOILER','turns water into steam',90,510,g(Tb,-5.4,2.6,-.7),dict(end='r')),
        ('FIREBOX','burns coal at 2,000°F',70,1165,g(Tn,-6.9,1.6,-.82),dict(end='r',up=True,size=56)),
        ('PISTON','steam pushes the wheels',690,1655,g(Tk,-2.2,.9,-1.3),dict(end='l',up=True,size=54)),
        ('PLOW','clears the track',950,1235,g(Tp,-.5,.9,-.4),dict(end='r')) ,
        ('TENDER','coal + water',90,1835,g(Td,-11.9,1.8,-1.3),dict(end='r',up=True)))):TR.tag(f,s,sub,x,y,*p,**k)
    caption(f,[['Fire.','Water.','Steam.']],0)
def supplies(f):
    grad(f,((0,'#05040f'),(.35,'#0e0b20'),(1,'#050410')));c=Cam((4.5,13,-21),(.7,.6,-.3),61,cy=1190);S=Space(f,c,sun=(.1,.9,-.35),fog=('#15122a',16,110),dark=.42,line='#4a4660');T=heading(5.5,0,6.6,57)
    TB=[(-14,-.25,-14),(14,-.25,-14),(14,-.25,15),(-14,-.25,15)];S.box((-14,-.9,-14),(14,-.25,15),'#3a3650',d=80)
    # projector and its beam
    PX,PY=660,190;e=[c.pr(p) for p in((-9,-.25,-13),(9,-.25,-13),(9,-.25,11),(-9,-.25,11))]
    for q,a in((f.c,.20),(f.e,.06)):q.drawPath(poly([(PX-16,PY+34),(PX+16,PY+34),(e[1][0]+40,e[1][1]),(e[0][0]-40,e[0][1])]),skia.Paint(Shader=lin(0,PY,0,1750,((0,'#cfe4ff',a*2.6),(.5,'#a8c4ff',a),(1,'#8aa8ff',a*.25))),AntiAlias=True))
    S.face([(-9,-.24,-13),(9,-.24,-13),(9,-.24,11),(-9,-.24,11)][::-1],'#4a4a78',cull=False,flat=True,d=79,line=False)
    for i in range(19):S.line3([(-9+i,-.23,-13),(-9+i,-.23,11)],'#6a7ae0',.02,.10,d=78,minw=1.2,a=.5)
    for i in range(25):S.line3([(-9,-.23,-13+i),(9,-.23,-13+i)],'#6a7ae0',.02,.10,d=78,minw=1.2,a=.5)
    # red zone behind the train
    z0=T(-16.2,0,0);zc=c.pr((z0[0],-.2,z0[2]))
    for i in range(4):rr=3.7-i*.8;S.face([(z0[0]+rr*math.cos(t),-.22,z0[2]+rr*math.sin(t)) for t in np.linspace(0,2*math.pi,40,endpoint=False)],mix('#5a1830','#ff3a3a',.25+i*.22),glow=mix('#200008','#a01818',i/3),cull=False,flat=True,d=77-i*.1,line=False)
    rails3(S,T,-17,3.5,rail='#e9e6ee',tie='#8a869c')
    train3d(S,T,0,white=True)
    # projected light on the model's own faces (near side of the train is w=-1.3)
    D=dist(S,T(-10.8,2,0))-1.2;w=-1.33;ql=lambda a,b,y0,y1,col,g,d=0,w=w:S.face([T(a,y0,w),T(b,y0,w),T(b,y1,w),T(a,y1,w)],col,glow=g,cull=False,flat=True,d=D-d,line=False)
    ql(-12.9,-8.7,1.08,1.92,'#16305c','#04101e');ql(-12.9,-8.7,1.08,1.29,'#38c8ff','#1a90c8',.01);ql(-12.9,-8.7,1.98,2.54,'#4a3018','#140a02');ql(-12.9,-8.7,1.98,2.07,'#ffb03a','#e08a10',.01)
    for y0,y1,k in((1.08,1.92,'#8adfff'),(1.98,2.54,'#ffd08a')):
        for i in range(1,4):y=y0+(y1-y0)*i/4;S.line3([T(-12.9,y,w-.01),T(-12.55,y,w-.01)],k,.03,.4,d=D-.02)
        S.line3([T(-12.9,y0,w-.01),T(-8.7,y0,w-.01),T(-8.7,y1,w-.01),T(-12.9,y1,w-.01),T(-12.9,y0,w-.01)],k,.03,.5,d=D-.02)
    Dc=dist(S,T(-4.2,2,0))-1.5;wc=-1.43;S.face([T(-8.1,1.3,wc),T(-6.45,1.3,wc),T(-6.45,3.66,wc),T(-8.1,3.66,wc)],'#5a1c34',glow='#200410',flat=True,cull=False,d=Dc,line=False)
    cq=lambda a,b,y0,y1,col,g:S.face([T(a,y0,wc-.01),T(b,y0,wc-.01),T(b,y1,wc-.01),T(a,y1,wc-.01)],col,glow=g,flat=True,cull=False,d=Dc-.01,line=False);cq(-7.62,-6.93,1.75,3.05,'#ff5a4a','#c02818');cq(-7.62,-6.93,2.18,2.62,'#ffe9d0','#a08070');cq(-7.66,-6.89,3.05,3.16,'#ffd0c0','#905040');cq(-7.66,-6.89,1.66,1.75,'#ffd0c0','#905040')
    for i in range(12):l=-6.2+i*.42;S.face([T(l,1.95,-.80),T(l+.2,1.95,-.80),T(l+.2,2.5,-.84),T(l,2.5,-.84)],'#ff9a48',glow='#8a3a08',flat=True,cull=False,d=Dc-.02,line=False) if i%2==0 else None
    for i in range(0,18):l=-16.6+i*1.1;S.line3([T(l,-.2,-1.9),T(l,-.2,-2.5 if i%5 else -3.0)],'#ffe9a0',.05,.5,d=70,minw=3)
    S.line3([T(-16.6,-.2,-1.9),T(2.2,-.2,-1.9)],'#ffe9a0',.05,.5,d=70,minw=3)
    r=random.Random(8)
    for i in range(12):a=r.uniform(0,6.28);q=.2+r.random()*1.3;S.stand((z0[0]+q*math.cos(a),-.2,z0[2]+q*math.sin(a)),lambda f,X,Y,k,i=i:dead(f,X,Y,k,i+30,'reach',1,rim='#ff7a6a',body='#d8c4d0'))
    S.draw();cel(f,rect(PX-95,PY-60,190,78,10),'#2a2640','#141126','#05040a',5);light(f,oval(PX,PY+22,30,13),'#e8f2ff');air(f,PX,PY+30,170,'#cfe4ff',.5,light=.4)
    text(f,'DAY 79',W/2,450,140,'#ff8a7a',glow='#c03028')
    g=lambda *p:c.pr(T(*p))[:2]
    for s,sub,x,y,p,k in LAB(g):TR.tag(f,s,sub,x,y,*p,**k)
    text(f,'3 miles behind us',330,1845,64,'#ffb0a0',name='bold',glow='#80201a');caption(f,[['Coal','for','forty','miles.']],2)
LAB=lambda g:(('COAL','40 miles left',90,760,g(-11.6,2.05,-1.35),dict(end='r',col='#ffb03a')),('FOOD','1 can of beans',470,650,g(-7.3,3.6,-1.45),dict(end='r',col='#ff6a5a')),('WATER','1/4 tank',850,1560,g(-9.2,1.2,-1.35),dict(end='l',up=True)))
if __name__=='__main__':
    for n,fn in((1,hook),(3,shot3),(6,supplies)):
        if len(sys.argv)<2 or str(n) in sys.argv[1:]:test(fn,f'{HERE}/out/mock2/{n}.jpg')
