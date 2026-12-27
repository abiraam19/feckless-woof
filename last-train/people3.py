"""Full-body figures in true scale. X,Y = screen position of the feet, k = pixels per metre. Inside a figure 400 units = 1 metre; all face right unless flip."""
from geo import *
import people as PP
from people import FIRE,NIGHT,hand,head,dog,stroke
def limb(f,pts,wid,fill,shade,line,off=(-10,8),rim=None):   # tapered tube with a rounded top, so joints read as shoulders and hips
    L=[];R=[]
    for i,(x,y) in enumerate(pts):
        a=pts[max(0,i-1)];b=pts[min(len(pts)-1,i+1)];d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1;nx,ny=-(b[1]-a[1])/d,(b[0]-a[0])/d;w=wid[i];e=(1,) if i==len(pts)-1 else ();L.append((x+nx*w,y+ny*w)+e);R.append((x-nx*w,y-ny*w)+e)
    (x,y),(q,r)=pts[0],pts[1];d=math.hypot(q-x,r-y) or 1;cel(f,blob([(x-(q-x)/d*wid[0]*.85,y-(r-y)/d*wid[0]*.85)]+L+R[::-1]),fill,shade,line,3.6,off=off,rim=rim)
def _in(f,X,Y,k,flip):
    f.save();f.move(X,Y,k/400);[q.scale(-1,1) for q in(f.c,f.e)] if flip else None
U=lambda *p:[(x,-h) for x,h in p]
def axis(hip,neck):
    dx,dh=neck[0]-hip[0],neck[1]-hip[1];L=math.hypot(dx,dh);d=(dx/L,dh/L);return lambda a,b,s=0:((hip[0]+a*d[1]+b*L*d[0],-(hip[1]-a*d[0]+b*L*d[1]))+((1,) if s else ()))
def _gait(p,st,x0,x1,lift):      # foot path over one step cycle: planted for the first part (moving straight back), then lifted forward. returns x, height, swing 0..1
    if p<st:return x0+(x1-x0)*p/st,22,0
    u=(p-st)/(1-st);e=u*u*(3-2*u);return x1+(x0-x1)*e,22+lift*math.sin(math.pi*u)**.8,u
def _knee(hip,an,L1=172,L2=166):     # knee position (bends forward) for a hip and an ankle
    dx,dh=an[0]-hip[0],an[1]-hip[1];D=min(L1+L2-1,max(20,math.hypot(dx,dh)));a=math.acos(max(-1,min(1,(L1*L1+D*D-L2*L2)/(2*L1*D))));g=math.atan2(dh,dx)+a;return hip[0]+L1*math.cos(g),hip[1]+L1*math.sin(g)
def lerp_pose(a,b,u):      # blend two poses (names or dicts)
    a=POSE[a] if isinstance(a,str) else a;b=POSE[b] if isinstance(b,str) else b;m=lambda p,q:tuple(m(x,y) for x,y in zip(p,q)) if isinstance(p,(tuple,list)) else p+(q-p)*u
    return {k:m(a[k],b[k]) for k in a if k in b}
def run_pose(ph,reach=0.):     # full running stride; ph in cycles (0.6 s and 2 m each). reach 0..1 = near arm stretched out ahead
    b=math.sin(4*math.pi*ph);hip=(0,352+9*b);neck=(56+6*reach,566+9*b);ft=[];kn=[];fr=[]
    for o in(0,.5):
        x,h,u=_gait((ph+o)%1,.30,96,-118,190);h+=8;ft.append((x,h));kn.append(_knee(hip,(x,h+22)));fr.append((-10 if u>.6 else 0) if u==0 or u>.6 else 70*math.sin(math.pi*min(1,u*1.35))+0)
    s=math.sin(2*math.pi*ph);sh=(neck[0]-14,neck[1]-24);A=(((sh[0]-30+95*-s,sh[1]-92),(sh[0]+52+110*-s,sh[1]-58-40*s)),((sh[0]-30+95*s,sh[1]-92),(sh[0]+52+110*s,sh[1]-58+40*s)))
    R=((sh[0]+100,sh[1]+4+4*b),(sh[0]+212,sh[1]+30+6*b));N=tuple(tuple(p+(q-p)*reach for p,q in zip(a,c)) for a,c in zip(A[0],R));return dict(hip=hip,neck=neck,kn=tuple(kn),ft=tuple(ft),ar=(N,A[1]),fr=tuple(fr))
# ---------------- the dead
def dead(f,X,Y,k,seed=0,pose='reach',flip=False,rim='#ff7a5a',body='#241a38',eyes='#ff3b30',ph=None):   # ph = position in the walk cycle, in cycles
    r=random.Random(seed);j=lambda a:r.uniform(-a,a);_in(f,X,Y,k,flip);sk=mix(body,'#8a9a86',.42);skd=mix(sk,'#0a0418',.5);cl=mix(body,('#3a3048','#2a3a48','#48303a','#30382e')[seed%4],.6);cd=mix(cl,'#05030c',.55);pn=mix(body,'#101428',.55);pd=mix(pn,'#000000',.5);ln_='#07040e'
    if pose=='climb':hip,neck=(0,350),(28+j(8),560);kn=((64,300+j(20)),(-30,190));ft=((30,170),(-34,24));ar=(((70,640),(56+j(14),770)),((-20,660),(-50+j(14),700+j(40))))
    else:
        s=j(26);hip,neck=(0,356),(58+j(20),552+j(12));kn=((34+s*.5,192),(-22+j(12),188));ft=((66+s,22),(-74+s*.4,26))
        ar=(((130,500+j(30)),(226+j(16),530+j(50))),((120,440+j(30)),(196+j(20),420+j(50)))) if pose=='reach' else (((86,440),(104+j(12),330+j(20))),((40,420),(96,356+j(30))))
    if ph is not None and pose!='climb':
        ph+=seed*.37;b=math.sin(2*math.pi*ph);hip=(6*b,346+7*abs(b));neck=(neck[0]+7*math.sin(2*math.pi*ph+1),neck[1]-8+7*abs(b));ft=[];kn=[]
        for o in(0,.5):x,h,_=_gait((ph+o)%1,.62,62,-78,34);kn.append(_knee(hip,(x,h+22)));ft.append((x,h))
        w=[9*math.sin(2*math.pi*ph+a) for a in(0,2.1,4)];ar=tuple(tuple((x+w[i],h+w[i+1]) for i,(x,h) in enumerate(q)) for q in ar)
    A=axis(hip,neck)
    def claw(x,h,ang):
        f.save();f.move(x,-h,.44,-math.degrees(ang));cel(f,blob([(-30,-26),(30,-34),(70,-34),(84,0),(66,30),(20,30),(-30,22)]),sk,skd,None,off=(-6,-6))
        for i,(yy,l,b) in enumerate(((-28,96,-18),(-10,116,10),(8,104,26),(24,78,44))):b+=j(12);cel(f,blob([(60,yy-9),(60+l*.5,yy-12+b*.2),(60+l,yy+b,1),(60+l*.5,yy+7+b*.35),(60,yy+9)]),sk,skd,ln_,3,off=(-3,-4),rim=rim,rimoff=(3,-2))
        cel(f,blob([(20,26),(50,56),(92,72,1),(66,34),(40,20)]),sk,skd,ln_,3,off=(-3,-4));f.restore()
    def arm(q,sh,far):
        e,h=q;a,b=(cd,mix(cd,'#000000',.4)) if far else (cl,cd);limb(f,U(e,((e[0]+h[0])/2,(e[1]+h[1])/2+4),h),[14,12,9],sk if not far else skd,skd,ln_,off=(-4,-6),rim=rim);claw(h[0],h[1],math.atan2(h[1]-e[1],h[0]-e[0]))
        limb(f,U(sh,((sh[0]+e[0])/2,(sh[1]+e[1])/2+4),e),[27,23,21],a,b,ln_,off=(-6,-9),rim=rim)
        for i in range(3):x=e[0]+j(12);cel(f,poly([(x-9,-e[1]-12),(x+11,-e[1]-6),(x+j(12)+4,-e[1]+34+j(12))]),a)
    def leg(kn,ft,far):
        c,d=(pd,pd) if far else (pn,pd);cel(f,blob([(ft[0]-20,-ft[1]-16),(ft[0]+14,-ft[1]-18),(ft[0]+58,-6),(ft[0]+60,0,1),(ft[0]-24,0,1)]) if pose!='climb' else blob([(ft[0]-16,-ft[1]-16),(ft[0]+16,-ft[1]-10),(ft[0]+40,-ft[1]+14),(ft[0]-10,-ft[1]+18)]),mix(pd,'#3a2a2a',.4),None,ln_,3,rim=rim)
        limb(f,U((hip[0]+(-10 if far else 8),hip[1]+6),kn,(ft[0],ft[1]+34)),[36,26,21],c,d,ln_,off=(-7,-7),rim=rim);x,y=ft[0],-ft[1]-36;[cel(f,poly([(x-22+i*13,y-6),(x-8+i*13,y-6),(x-16+i*13+j(6),y+16+r.random()*18)]),c) for i in range(3)]
    sh=A(18,.90);sh=(sh[0],-sh[1]);sb=A(-6,.90);sb=(sb[0],-sb[1]);arm(ar[1],(sb[0]+22,sb[1]),True);leg(kn[1],ft[1],True);leg(kn[0],ft[0],False)
    hem=[A(-56+i*22,-.16-.13*r.random()*(i%2)-.02,1) for i in range(6)];T=blob([A(-34,1.03),A(-72,.86),A(-70,.55),A(-54,.2)]+hem+[A(50,.3),A(44,.62),A(52,.86),A(28,1.0)]);cel(f,T,cl,cd,ln_,4,off=(-14,-16),rim=rim,rimoff=(5,-4))
    f.c.drawPath(blob([A(4,.62,1),A(26,.56,1),A(18,.36,1),A(34,.2,1),A(2,.3,1)]),pt(skd));[stroke(f,[A(4,b),A(26,b+.02)],mix(sk,'#000000',.2),3) for b in(.52,.44,.36)]
    nx,nh=neck;limb(f,U((nx-10,nh-14),(nx+20,nh+18),(nx+40,nh+30)),[22,17,16],sk,skd,ln_,off=(-6,-6),rim=rim)
    f.save();f.move(nx+50,-(nh+58),1.,12+j(16) if pose!='climb' else -18+j(10))
    cel(f,blob([(-40,-22),(-28,-52),(6,-62),(36,-46),(42,-18),(38,-4,1),(46,14,1),(36,18),(34,28),(10,30),(-10,22),(-34,14)]),sk,skd,ln_,3.4,off=(-12,-10),rim=rim)
    cel(f,blob([(-14,18,1),(8,26),(33,24,1),(30,52),(16,60),(-2,52)]),skd,None,ln_,3.4,rim=rim);f.c.drawPath(blob([(4,27,1),(32,24,1),(28,46),(12,46)]),pt('#12040a'));[f.c.drawPath(poly([(9+i*6,26),(14+i*6,26),(12+i*6,32)]),pt('#b8ae9a')) for i in range(4)]
    f.c.drawPath(blob([(2,-24),(16,-28),(22,-14),(12,-4),(0,-10)]),pt('#0c0410'));f.c.drawPath(blob([(28,-26),(39,-24),(40,-12),(30,-8)]),pt('#0c0410'));f.c.drawPath(poly([(27,-2),(35,4),(27,7)]),pt('#0c0410'));f.c.drawPath(blob([(-16,2),(4,4),(0,18),(-14,14)]),pt(skd))
    for x,q in((12,4.6),(34,3.8)):light(f,oval(x,-16,q*2.2,q*2),eyes,a=.3,blur=3);light(f,oval(x,-16,q,q),eyes)
    for i in range(6):x=-34+i*11;cel(f,blob([(x-5,-44-(12 if 0<i<5 else 0),1),(x+9,-48-(12 if 0<i<5 else 0),1),(x-8+j(6),-8+r.random()*34,1)]) if i<4 or r.random()<.4 else blob([(x-5,-46,1),(x+7,-44,1),(x+2,-24,1)]),mix(body,'#000000',.45),None,None)
    f.restore();arm(ar[0],sh,False);f.restore()
def fist(f,P,x,y,k=1,rot=0,off=(-8,8)):     # closed hand gripping something that passes through (70,0)
    f.save();f.move(x,y,k,rot);a=(P['skin'],P['skinS'],P['skinL'],4);cel(f,blob([(-24,-30),(36,-44),(84,-50),(112,-30),(116,20),(96,50),(50,50),(-24,30)]),*a,off=off)
    for i,yy in enumerate((-34,-10,14,36)):cel(f,blob([(70,yy-13),(104,yy-15),(124,yy-2),(118,yy+11),(84,yy+13),(64,yy+6)]),*a,off=(-4,5))
    cel(f,blob([(20,-36),(56,-62),(98,-60),(108,-46),(84,-34),(52,-22)]),*a,off=(-4,6));f.restore()
def doghead(f,P,x,y,k,rot,off,open_=0.,ears=0.,eye='#ffb52e',lid=0.,glow=0.):     # as people.dog, with ears that lift (0 relaxed, 1 straight up), a jaw that opens and eyes that can catch light
    f.save();f.move(x,y,k,rot);L=P['blkS'];M=lambda A,B:blob([(a[0]+(b[0]-a[0])*ears,a[1]+(b[1]-a[1])*ears)+a[2:] for a,b in zip(A,B)])
    cel(f,M([(10,-110,1),(28,-190),(70,-240,1),(96,-180),(92,-104,1)],[(10,-110,1),(26,-216),(62,-304,1),(98,-206),(92,-104,1)]),P['blk'],P['blkS'],L,5,off=(-10,6),rim=P['rim'],rimoff=(5,-2))
    if open_>.02:o=open_;cel(f,blob([(96,84,1),(224,78,1),(214,96+58*o),(150,104+72*o),(84,120+20*o)]),'#7a1e2c',None,L,4);f.c.drawPath(blob([(140,98+20*o),(196,98+14*o),(192,98+46*o),(166,98+62*o),(144,98+48*o)]),pt('#e06a70'));[f.c.drawPath(poly([(x_,80),(x_+13,80),(x_+7,80+26*min(1,o+.35))]),pt('#fff2e0')) for x_ in(150,206)]
    skull=blob([(-140,-60),(-110,-130),(-20,-158),(70,-136),(112,-84),(128,-40),(206,-14),(256,14),(262,52),(232,84),(140,104),(70,128),(-20,168),(-64,214,1),(-84,150),(-126,184,1),(-138,100),(-172,110,1),(-160,20)]);cel(f,skull,P['blk'],P['blkS'],L,5,off=off,rim=P['rim'],rimoff=(5,-3))
    inside(f,skull,lambda:cel(f,blob([(60,-54),(96,-52),(130,-22),(200,-2),(280,30),(280,120),(120,140),(20,190),(-60,170),(-70,60),(-10,30),(30,16),(62,-12)]),P['fur'],P['furS'],None,off=off))
    f.c.drawPath(blob([(34,-86),(66,-96),(86,-78),(58,-70)]),pt(P['fur']));stroke(f,[(238,72),(180,84),(128,86),(104,74)],L,5)
    cel(f,blob([(212,-14),(250,-10),(272,16),(256,40),(226,34)]),'#241822',None,'#0c0610',3);f.c.drawPath(oval(238,2,10,5),pt('#c8b0c0'));f.c.drawPath(blob([(36,-42,1),(62,-66),(92,-54),(98,-30,1),(66,-24)]),pt('#100a14'))
    if lid<.9:
        f.c.drawPath(oval(70,-43,17,17*(1-lid)),pt(eye));f.c.drawPath(oval(74,-42,9,10*(1-lid)),pt('#160a10'));f.c.drawPath(oval(66,-51,5,5),pt('#ffffff'))
        if glow:light(f,oval(70,-43,17,17*(1-lid)),eye,a=glow);light(f,oval(70,-43,40,34),eye,a=.35*glow,blur=14);f.c.drawPath(oval(74,-42,7,9*(1-lid)),pt('#160a10'))
    cel(f,M([(-100,-96,1),(-126,-196),(-90,-256),(-50,-232),(4,-186),(38,-128,1),(-6,-146),(-40,-140),(-30,-104,1)],[(-100,-96,1),(-112,-206),(-84,-290),(-58,-330),(-26,-290),(4,-206,1),(4,-160),(-6,-130),(-14,-104,1)]),P['blk'],P['blkS'],L,5,off=(-10,8),rim=P['rim'],rimoff=(4,-4));f.c.drawPath(M([(-52,-226),(4,-186),(38,-128,1),(-8,-150),(-44,-168)],[(-62,-286),(-30,-262),(-14,-190,1),(-30,-130),(-58,-150)]),pt(P['furS']))
    for a in(((-60,60),(-84,90),(-90,130)),((-20,96),(-34,126),(-36,158)),((-104,20),(-122,46),(-128,74))):stroke(f,a,L,4,.7)
    f.restore()
# ---------------- the living
POSE={'stand':dict(hip=(0,372),neck=(6,596),kn=((14,200),(-14,198)),ft=((16,30),(-34,30)),ar=(((-6,478),(26,372)),((40,480),(60,376)))),
'lean':dict(hip=(-6,370),neck=(14,594),kn=((24,202),(-24,196)),ft=((44,30),(-50,30)),ar=(((84,474),(168,520)),((60,470),(110,420)))),
'sit':dict(hip=(0,204),neck=(8,428),kn=((158,212),(136,206)),ft=((160,30),(116,30)),ar=(((34,304),(118,296)),((62,310),(130,290)))),
'run':dict(hip=(0,356),neck=(52,572),kn=((112,292),(-52,214)),ft=((128,110),(-190,232)),ar=(((-50,470),(10,400)),((130,480),(180,560)))),
'run_reach':dict(hip=(0,358),neck=(62,568),kn=((112,270),(-46,206)),ft=((128,52),(-186,196)),ar=(((158,545),(262,566)),((-10,440),(70,410)))),
'brace_reach':dict(hip=(-16,366),neck=(62,568),kn=((40,206),(-44,206)),ft=((52,30),(-76,30)),ar=(((146,494),(236,452)),((-40,590),(-104,652))))}
def person(f,X,Y,k,who='sam',pose='stand',flip=False,P=FIRE,off=(-10,8),blanket=None,mug=False,hoff=None,hrot=0,grip=0,back=None,**ha):      # pose = name or dict; grip 1 = near hand closed, 2 = far, 3 = both; back = shoulders swapped (brace_reach)
    J=who=='june';q=POSE[pose] if isinstance(pose,str) else pose;pn_=pose if isinstance(pose,str) else ('run' if 'fr' in q else 'brace_reach' if back else 'sit' if q['hip'][1]<300 else 'stand');pose=pn_;_in(f,X,Y,k*(.933 if J else 1),flip);hip,neck=q['hip'],q['neck'];A=axis(hip,neck);rim=P['rim'];c=(P['teal'],P['tealS'],P['tealL']) if J else (P['tan'],P['tanS'],P['tanL']);g=(P['jean'],P['jeanS'],'#120e28') if J else (mix(P['jean'],'#3a3440',.6),mix(P['jeanS'],'#1a1424',.6),'#120e1c');w=.86 if J else 1.
    def leg(kn,ft,far):
        G=(mix(g[0],'#0a0618',.4),g[1],g[2]) if far else g;x,h=ft;dy=h-30;run=pose[:3]=='run'
        f.save();f.move(x,-h,1,q['fr'][1 if far else 0] if 'fr' in q else (62 if x<0 else -14) if run else 0);cel(f,blob([(-24,-40,1),(22,-42,1),(28,-10),(66,8),(70,30,1),(-26,30,1)]),'#6a4640','#33203a','#120814',4,off=off,rim=rim);f.restore()
        limb(f,U((hip[0]+(-14 if far else 10)*w,hip[1]+4),kn,(x,h+30)),[42*w,31*w,25*w],*G,off=off,rim=rim)
    def arm(e,h,s,far):
        C=(mix(c[0],'#0a0618',.35),c[1],c[2]) if far else c;a=math.degrees(math.atan2(-(h[1]-e[1]),h[0]-e[0]));(fist if grip&(2 if far else 1) else hand)(f,P,h[0],-h[1],.34,a,off=off)
        limb(f,U(s,((s[0]+e[0])/2,(s[1]+e[1])/2+5),e,((h[0]+e[0])/2,(h[1]+e[1])/2),h),[30*w,27*w,24*w,21*w,18*w],*C,off=off,rim=rim)
    S=lambda a:(lambda p:(p[0],-p[1]))(A(a*w,.90));arm(*q['ar'][1],S(34 if pose!='brace_reach' else -34),True);leg(q['kn'][1],q['ft'][1],True)
    if J and pose!='sit':cel(f,blob([A(-50,.92),A(-104,.84),A(-118,.44),A(-100,.18),A(-44,.2)]),'#6a4436','#3a2436','#1c0f1c',4,off=off,rim=rim)
    leg(q['kn'][0],q['ft'][0],False);nx,nh=neck
    cel(f,poly(U((nx-20*w,nh-24),(nx+18*w,nh-24),(nx+20*w,nh+46),(nx-16*w,nh+46))),P['skin'],P['skinS'],P['skinL'],4,off=(-10,-14))
    cel(f,blob([A(-26*w,1.02),A(-76*w,.93),A(-84*w,.70),A(-62*w,.34),A(-62*w,-.10,1),A(58*w,-.12,1),A(56*w,.34),A(70*w,.68),A(64*w,.92),A(28*w,1.02)]),*c,5,off=(off[0]*2,off[1]*1.6),rim=rim)
    stroke(f,[A(24*w,.96),A(30*w,.5),A(24*w,-.10)],c[2],3.5);stroke(f,[A(-60*w,.06),A(56*w,.03)],c[2],3)
    if J:stroke(f,[A(-16,1.0),A(-34,.7),A(-52,.42)],'#6a4436',13);cel(f,blob([A(-30,1.06),A(4,.93),A(30,1.05),A(38,.94),A(8,.82),A(-34,.93)]),mix(c[0],'#ffffff',.14),c[1],c[2],4,off=off)
    else:cel(f,blob([A(-34,1.05),A(4,1.0),A(34,1.06),A(38,.95),A(14,.74,1),A(-26,.90)]),P['red'],P['redS'],P['redL'],4,off=off);f.c.drawPath(poly([A(-44,.66),A(-8,.65),A(-8,.48),A(-44,.49)]),ln(c[2],3))
    head(f,P,who,nx+8,-(nh+(70 if not J else 66)),.212,hrot,off=hoff or (off[0]*3.4,off[1]*2.4),rimoff=(9,-4),**ha)
    if blanket:
        b=blanket;bs,bl=mix(b,'#1a0a24',.45),mix(b,'#0a0410',.75);B=blob([A(-14,1.04),A(-86,.94),A(-108,.6),A(-112,.1),A(-120,-.32,1),A(-30,-.34),A(26,-.16,1),A(-6,.3),A(-10,.7),A(24,.98,1)]);cel(f,B,b,bs,bl,5,off=(16,-6),rim=rim);inside(f,B,lambda:[stroke(f,[A(-124,y),A(-50,y-.05),A(30,y+.02)],mix(b,'#ffe0b0',.4),6) for y in(.08,.42,.74)])
    arm(*q['ar'][0],S(-22 if pose!='brace_reach' else 34),False)
    if mug:x,h=q['ar'][0][1];cel(f,rect(x+20,-h-26,44,50,5),'#a8a4b8','#5c5674','#1a1224',4,off=(-10,0));f.c.drawPath(oval(x+42,-h-26,22,6),pt('#2a1620'));air(f,x+42,-h-70,44,'#ffe0c0',.25)
    f.restore()
def moss(f,X,Y,k,pose='stand',flip=False,P=FIRE,off=(-10,8),hrot=0,ears=.35,jaw=None,eye='#ffb52e',lid=0.,glow=0.,hd=(0,0),tail=0.,breath=0.):    # shoulder 0.62 m = 248 units
    _in(f,X,Y,k*{'sit':.86,'lie':.84}.get(pose,1),flip);B,BS,F_,FS,L,rim=P['blk'],P['blkS'],P['fur'],P['furS'],P['blkS'],P['rim'];paw=lambda x,c=F_:cel(f,blob([(x-13,-16),(x+12,-20),(x+32,-8),(x+32,0,1),(x-14,0,1)]),c,FS,L,3)
    if pose=='lie':
        cel(f,blob([(-150,-40),(-230,-20),(-290,-34),(-286,-6),(-210,2),(-140,0)]),B,BS,L,4,off=off,rim=rim)
        cel(f,blob([(90,-150),(20,-140),(-80,-136),(-160,-104),(-190,-40),(-180,0,1),(100,0,1),(128,-60),(124,-120)]),B,BS,L,5,off=off,rim=rim);cel(f,blob([(-60,-80),(-120,-96),(-164,-50),(-150,0,1),(-40,0,1),(-34,-40)]),B,BS,L,4,off=off)
        cel(f,blob([(108,-110),(128,-60),(110,0,1),(56,0,1),(70,-60)]),F_,FS,L,3,off=off);cel(f,blob([(70,-34),(150,-32),(214,-24),(222,0,1),(70,0,1)]),F_,FS,L,3.6,off=off);hx,hy=132,-160
    elif pose=='sit':
        cel(f,blob([(-96,-30),(-170,-26),(-236,-54),(-246,-40),(-176,2),(-90,0)]),B,BS,L,4,off=off,rim=rim)
        limb(f,[(38,-190),(46,-100),(40,-14)],[24,15,12],mix(F_,'#1a0a20',.35),FS,L);paw(40,mix(F_,'#1a0a20',.35))
        cel(f,blob([(20,-290),(-46,-250),(-104,-140),(-116,-50),(-100,0,1),(10,0,1),(30,-80),(64,-170),(74,-240)]),B,BS,L,5,off=off,rim=rim);cel(f,blob([(54,-256),(78,-210),(66,-150),(36,-104,1),(28,-160)]),F_,FS,L,3,off=off)
        cel(f,blob([(-88,-104),(-20,-96),(10,-40),(4,0,1),(-96,0,1),(-112,-50)]),B,BS,L,4,off=off);paw(6);limb(f,[(16,-180),(20,-96),(14,-14)],[27,16,13],F_,FS,L,off=off,rim=rim);paw(14);hx,hy=52,-318
    else:
        cel(f,blob([(-160,-226),(-216,-232),(-262,-284),(-252,-228),(-206,-196),(-156,-196)]),B,BS,L,4,off=off,rim=rim)
        for x in(76,-112):limb(f,[(x,-150),(x+(2 if x>0 else 22),-84),(x+(4 if x>0 else -4),-14)],[24,13,11],mix(F_,'#1a0a20',.4),FS,L);paw(x+(4 if x>0 else -4),mix(F_,'#1a0a20',.4))
        cel(f,blob([(118,-292),(60,-258),(-60,-242),(-150,-238),(-176,-190),(-150,-124),(-90,-132),(0,-104),(70,-104),(122,-150),(150,-230)]),B,BS,L,5,off=off,rim=rim);cel(f,blob([(140,-236),(128,-160),(76,-106,1),(20,-108),(70,-160),(104,-226)]),F_,FS,L,3,off=off)
        limb(f,[(-134,-176),(-122,-96),(-142,-50),(-136,-14)],[36,20,12,11],B,BS,L,off=off,rim=rim);paw(-136);limb(f,[(96,-170),(104,-90),(102,-14)],[30,16,13],B,BS,L,off=off,rim=rim);limb(f,[(103,-90),(102,-14)],[15,13],F_,FS,L,off=off);paw(102);hx,hy=150,-306
    hx+=hd[0];hy+=hd[1]-breath*3
    if hd!=(0,0):limb(f,[(hx-hd[0]-44,hy-hd[1]+84),(hx-hd[0]*.5-38,hy-hd[1]*.5+58),(hx-22,hy+32)],[46,46,44],B,BS,None,off=off)
    cel(f,blob([(hx-46,hy+30),(hx-4,hy+48),(hx+26,hy+34),(hx+30,hy+50),(hx-6,hy+68),(hx-52,hy+50)]),P['red'],P['redS'],P['redL'],3.5,off=off);doghead(f,P,hx,hy,.29,hrot,(-30,18),(1. if pose=='bark' else 0.) if jaw is None else jaw,ears,eye,lid,glow);f.c.drawPath(oval(hx+4,hy+66,7,8),pt('#e8b850'));f.restore()
def lineup(f):
    f.c.clear(0xff4a3a6a);k=520;P=FIRE
    for i,(p,w) in enumerate((('stand','sam'),('lean','sam'),('sit','june'),('brace_reach','sam'),('run_reach','june'))):person(f,(200,620,1040,300,820)[i],1120 if i<3 else 2060,k,w,p,P=P)
    for i,p in enumerate(('reach','walk','climb')):dead(f,200+i*400,2800,k*.7,i+1,p)
    moss(f,1100,2150,k,'bark');moss(f,1080,2800,k,'sit')

# ---------------- rooms
def quad(f,C,P,stops,g=((0),(1)),line='#120814',lw=4):     # painted flat surface in 3D, gradient from the middle of its first edge to the middle of the opposite edge
    r=[C.scr(q) for q in clip([C.view(p) for p in P],.15)]
    if len(r)<3:return
    m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2);a=m(r[0],r[1]);b=m(r[2],r[-1]);p=poly(r);wash(f,p,stops,*a,*b);line and f.c.drawPath(p,ln(line,lw));return p
def room(f,C,w,h,z0,z1,wall,floor_,roof,fl,nb=9):      # box room seen from its open end
    f.c.clear(rgb('#0c0612').toColor());a=w/2
    quad(f,C,[(-a,0,z0),(a,0,z0),(a,0,z1),(-a,0,z1)],((0,floor_[1]),(1,floor_[0])));quad(f,C,[(-a,h,z0),(a,h,z0),(a,h,z1),(-a,h,z1)],((0,roof[1]),(1,roof[0])))
    for s in(-1,1):quad(f,C,[(s*a,0,z0),(s*a,h,z0),(s*a,h,z1),(s*a,0,z1)],((0,wall[1]),(1,wall[0])))
    L=lambda p,q,c,wd:(lambda u,v:f.c.drawLine(*u[:2],*v[:2],ln(c,wd)))(C.pr(p),C.pr(q)) if min(C.pr(p)[2],C.pr(q)[2])>.1 else None
    for i in range(1,nb):x=-a+w*i/nb;L((x,0,z0),(x,0,z1),fl,4);L((x,h,z0),(x,h,z1),mix(roof[1],'#000000',.4),3)
    for i in range(int((z1-z0)/.7)+1):
        z=z1-.7*i;L((-a,h-.02,z),(a,h-.02,z),mix(roof[1],'#000000',.5),12);[L((s*a*.995,0,z),(s*a*.995,h,z),mix(wall[1],'#000000',.35),7) for s in(-1,1)]
    quad(f,C,[(-a,0,z1),(a,0,z1),(a,h,z1),(-a,h,z1)],((0,wall[0]),(1,wall[1])));return L
def night_window(f,C,x0,x1,y0,y1,z,moonat=None,seed=2):
    a,b=C.pr((x0,y1,z)),C.pr((x1,y0,z));R=rect(a[0],a[1],b[0]-a[0],b[1]-a[1],14);w,h=b[0]-a[0],b[1]-a[1]
    def g():
        f.c.drawPath(R,skia.Paint(Shader=lin(0,a[1],0,b[1],((0,'#121a4c'),(1,'#4a62a8')))));moonat and moon(f,a[0]+w*moonat[0],a[1]+h*moonat[1],h*.09)
        pines(f,b[1]+20,7,h*.75,('#26346c','#141c44'),seed,a[0]-20,b[0]+20);pines(f,b[1]+30,5,h*.55,('#121a40','#080c22'),seed+5,a[0]-20,b[0]+20)
    inside(f,R,g);f.c.drawPath(R,ln('#170b14',26));f.c.drawPath(R,ln('#8a5638',15));f.c.drawPath(R,ln('#c98a58',4))
def shadow(f,X,Y,w,a=.55):f.c.drawPath(oval(X,Y,w,w*.17),skia.Paint(Color4f=rgb('#08030c',a),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9)))
def cab(f):      # shot 2
    C=Cam((.05,1.35,-1.75),(.05,1.35,2.6),74,cy=1130);L=room(f,C,2.8,2.4,-1.6,2.6,('#5a3440','#1a0f22'),('#6a3a34','#1a0e1a'),('#3c2434','#120a18'),'#24121c')
    for x0,x1,m in((-1.28,-.72,None),(.78,1.30,(.55,.24))):night_window(f,C,x0,x1,1.28,2.08,2.58,m,3 if m else 8)
    P=lambda x,y,z=2.45:C.pr((x,y,z));k=C.ppm((0,1,2.45));x,y,_=P(0,0)
    B=blob([(x-.62*k,y,1),(x-.62*k,y-1.45*k),(x-.44*k,y-1.95*k),(x,y-2.16*k),(x+.44*k,y-1.95*k),(x+.62*k,y-1.45*k),(x+.62*k,y,1)]);cel(f,B,'#46405e','#241d3a','#0e0818',6,off=(0,-26),rim='#ff9a50',rimoff=(5,-5))
    for i in range(15):t=math.pi*i/14;f.c.drawPath(oval(x-.55*k*math.cos(t),y-1.42*k-.62*k*math.sin(t),6,6),pt('#8a80a8'))
    fx,fy=x+.12*k,y-.86*k;air(f,fx,fy,1.5*k,'#ff7a2a',.55,light=.35);air(f,fx,y+.1*k,1.7*k,'#ff6a20',.4,.4,light=.15);r=.25*k;cel(f,oval(fx,fy,r*1.28,r*1.28),'#2a2238','#120c1e','#0a0612',5);O=oval(fx,fy,r,r);light(f,O,'#ff8a24');inside(f,O,lambda:[(f.c.drawPath(blob([(fx-r+i*r*.36-r*.3,fy+r,1),(fx-r+i*r*.36,fy+r*(.1-.5*((i*7)%3)/2),1),(fx-r+i*r*.36+r*.32,fy+r,1)]),pt(c))) for c,o in(('#ffc23a',0),('#fff0a0',1)) for i in range(o,7,1+o)])
    cel(f,poly([(fx+r*1.2,fy-r*1.1),(fx+r*1.95,fy-r*1.35),(fx+r*1.95,fy+r*1.35),(fx+r*1.2,fy+r*1.1)]),'#3a3150','#1a1428','#0a0612',5)      # open fire door
    for gx,gy,gr,v,s in((-.27,1.72,.13,.35,'STEAM'),(.10,1.80,.11,.2,'WATER'),(.38,1.62,.09,.6,'AIR')):PP.gauge(f,*P(gx,gy)[:2],gr*k,v,s)
    for a,b in(((-.27,1.58),(-.27,1.2)),((.38,1.52),(.38,1.18)),((-.5,1.2),(.5,1.2))):f.c.drawLine(*P(*a)[:2],*P(*b)[:2],ln('#1a0c18',17));f.c.drawLine(*P(*a)[:2],*P(*b)[:2],ln('#b0703c',10))
    z=1.75;q=C.pr((-.62,0,z));K=q[2] and C.k/q[2];hx,hy=q[0]+.545*K,q[1]-1.31*K      # hand height from the 'lean' pose
    a=P(.02,1.42);f.c.drawLine(a[0],a[1],hx,hy,ln('#0e0818',22));f.c.drawLine(a[0],a[1],hx,hy,ln('#c8c2d8',13));cel(f,oval(hx,hy,15,15),'#d8362e','#7a1424','#1a0610',4)
    shadow(f,q[0],q[1],.42*K);person(f,q[0],q[1],K,'sam','lean',P=FIRE,off=(12,-4),mood='calm')
    m=C.pr((.62,0,1.55));K2=C.k/m[2];shadow(f,m[0]-10,m[1],.42*K2);moss(f,m[0],m[1],K2,'sit',P=FIRE,off=(10,-4))
    r_=random.Random(3);[light(f,oval(fx+r_.uniform(-300,300),fy+r_.uniform(-420,360),3,3),'#ffb040') for _ in range(26)];caption(f,[['This','is','Moss.','He','hears'],['them','before','I','do.']],2,y=2060)
def june(f):     # shot 9
    C=Cam((0,1.15,-2.0),(0,1.15,3),72,cy=1200);room(f,C,2.8,2.3,-1.9,4.2,('#6a3434','#1a0c1c'),('#7a4430','#1c0f18'),('#4a2834','#140a18'),'#2a141c',10);night_window(f,C,-.52,.52,1.2,1.95,4.18,(.76,.26),6)
    S=Space(f,C,sun=(0,.3,.9),dark=.5)
    for s in(-1,1):
        S.box((s*1.38 if s<0 else 1.0,1.55,1.9),(-1.0 if s<0 else 1.38,1.60,3.9),'#8a5234')
        for i,(z,h,c) in enumerate(((2.2,.20,'#a83c34'),(2.6,.26,'#4a6a9a'),(3.1,.18,'#b08a3a'),(3.5,.24,'#5a7a5a'))):S.tube((s*1.19,1.60,z),(s*1.19,1.60+h,z),.09,.09,c,n=10)
    S.box((-.30,0,2.5),(.30,.10,3.1),'#2a2034');S.tube((0,.1,2.8),(0,.92,2.8),.27,.25,'#40364f',n=16);S.tube((0,.92,2.8),(0,2.3,2.8),.07,.07,'#2c2438',n=8)
    for s in(-1,1):S.box((s*.95-.3,0,1.25),(s*.95+.3,.44,1.95),'#a0683c')
    p=C.pr((0,.48,2.52));K=C.k/p[2];air(f,p[0],p[1],2.6*K,'#ff8a34',.6,light=.3);S.draw();air(f,p[0],p[1],.8*K,'#ff8a34',.5,light=.3);D=rect(p[0]-.15*K,p[1]-.14*K,.30*K,.26*K,10);light(f,D,'#ff8a24');inside(f,D,lambda:[f.c.drawPath(blob([(p[0]-.17*K+i*.07*K,p[1]+.13*K,1),(p[0]-.13*K+i*.07*K,p[1]-(.03+.05*(i%2))*K,1),(p[0]-.08*K+i*.07*K,p[1]+.13*K,1)]),pt('#ffd050')) for i in range(4)]);f.c.drawPath(D,ln('#140c1c',8));[f.c.drawLine(p[0]+x*K,p[1]-.14*K,p[0]+x*K,p[1]+.12*K,ln('#140c1c',6)) for x in(-.05,.05)]
    j=C.pr((-.86,0,1.45));K=C.k/j[2];shadow(f,j[0]+.25*K,j[1],.5*K);s=C.pr((.88,0,1.45));shadow(f,s[0]-.25*K,s[1],.5*K)
    person(f,s[0],s[1],K,'sam','sit',True,FIRE,off=(12,-2),blanket='#3f5f9a',mood='soft');person(f,j[0],j[1],K,'june','sit',False,FIRE,off=(12,-2),blanket='#b0583a',mug=True,mood='soft')
    m=C.pr((.02,0,1.15));K=C.k/m[2];shadow(f,m[0],m[1],.55*K);moss(f,m[0],m[1],K,'lie',P=FIRE,off=(6,10));caption(f,[['Her','name','is','June.']],3,y=2060)
def reach(f):    # shot 8
    grad(f,((0,'#070622'),(.25,'#1c1656'),(.42,'#5a2a7e'),(.50,'#b84a86')));PLs=__import__('places');PLs.stars(f,150,1000,5);C=Cam((1.5,2.1,-9.6),(-.62,2.1,-1.7),59,cy=1330)
    S=Space(f,C,sun=(-.3,.6,-.7),fog=('#4a2a78',16,120),dark=.5);S.ground('#4a2a68','#1c1238')
    tx,tz=-29,74;tp=C.pr((tx,25,tz));
    beam(f,tp[0],tp[1],1500,300,1500,760,'#fff0b0',.6);beam(f,tp[0],tp[1],-300,tp[1]-120,-300,tp[1]+160,'#fff0b0',.4);air(f,tp[0],tp[1],240,'#ffe9a0',.7,light=.5)
    [S.pine(-70+i*4.4,38+(i*7)%5*7,15+i%4*2,seed=i) for i in range(26)];S.draw()
    for s in(-1,1):
        for q in(-1,1):S.line3([(tx+s*3,0,tz+q*3),(tx+s*1.4,22.5,tz+q*1.4)],'#1a1236',.35)
    for i in range(5):h=i*4.5;a=3-1.6*h/22.5;b=3-1.6*(h+4.5)/22.5;S.line3([(tx-a,h,tz-a),(tx+b,h+4.5,tz-b)],'#1a1236',.18);S.line3([(tx+a,h,tz-a),(tx-b,h+4.5,tz-b)],'#1a1236',.18)
    S.box((tx-2,22.5,tz-2),(tx+2,23.2,tz+2),'#3a2c68');S.box((tx-1.6,23.2,tz-1.6),(tx+1.6,25.6,tz+1.6),'#fff0b0',glow='#fff0b0',d=60);S.box((tx-2.1,25.6,tz-2.1),(tx+2.1,26.2,tz+2.1),'#6a3060',d=59);S.draw()
    T=heading(19.5,0,0,0);S.track(T,-40,2);train3d(S,T,1,door=True);S.draw()
    n=60
    for i in range(n):x=-22+i*.45;S.box((x,.86,-7.6),(x+.43,1.0,-1.62),'#5e4674' if i%3 else '#523c6a',d=50-i*.01+0,lw=.01)
    S.draw();S.box((-22,.74,-1.72),(6,1.005,-1.60),'#e0b84a',d=9);S.draw()
    ed=[(-22,.86,-7.6),(6,.86,-7.6),(6,0,-7.6),(-22,0,-7.6)];S.face(ed[::-1],'#3a2850',cull=False);S.draw()
    dr=C.pr((.15,1.2,-1.42));air(f,dr[0],dr[1]+110,520,'#ff9a48',.45,.35,light=.08)
    quad(f,C,[(-.9,1.2,-1.42),(1.2,1.2,-1.42),(1.2,3.2,-1.42),(-.9,3.2,-1.42)],((0,'#8a3c2a'),(.6,'#6a2a2c'),(1,'#3a1626')),line='#1a0a14',lw=9);K=C.k/dr[2];[quad(f,C,[(x,1.2,-1.42),(x+.03,1.2,-1.42),(x+.03,3.2,-1.42),(x,3.2,-1.42)],((0,'#4a1c22'),(1,'#260e1c')),line=None) for x in(-.55,-.2,.15,.5,.85)];l=C.pr((.2,2.85,-1.42));air(f,l[0],l[1],1.05*K,'#ffa050',.75,light=.25);light(f,rect(l[0]-.07*K,l[1]-.1*K,.14*K,.2*K,8),'#ffd890');f.c.drawLine(l[0],l[1]-.1*K,l[0],l[1]-.34*K,ln('#1a0a14',6))
    sh=lambda x,z,w,y=1.0:(lambda p:shadow(f,p[0],p[1],w*C.k/p[2],.6))(C.pr((x,y,z)));dl=[]
    r=random.Random(12)
    for i in range(17):x=-1.62-i*.24-r.random()*.2;z=-2.0-r.random()*2.1;dl.append((x,z,i))
    for x,z,i in sorted(dl,key=lambda q:-C.pr((q[0],1,q[1]))[2]):sh(x,z,.4);p=C.pr((x,1.0,z));dead(f,p[0],p[1],C.k/p[2],i+3,'reach' if i%3 else 'walk',rim='#ff8a60')
    p=C.pr((.38,1.2,-1.25));moss(f,p[0],p[1],C.k/p[2],'bark',True,NIGHT,off=(-10,8));p=C.pr((.86,1.2,-1.42));shadow(f,p[0],p[1],.35*C.k/p[2]);person(f,p[0],p[1],C.k/p[2],'sam','brace_reach',True,NIGHT,off=(-10,8),mood='tense',mouth=.8,hrot=6)
    sh(-.60,-2.05,.4);p=C.pr((-.60,1.0,-2.05));person(f,p[0],p[1],C.k/p[2],'june','run_reach',False,NIGHT,off=(10,-6),mood='tense',mouth=.7,hrot=-6)
    for i in range(18):y=r.uniform(1750,2800);x=r.uniform(0,W);f.c.drawLine(x,y,x+r.uniform(120,420),y,ln('#ffffff',4,.13))
    caption(f,[['I','got','one','hand.']],3,y=2010)
if __name__=='__main__':
    for n,fn in((2,cab),(8,reach),(9,june)):
        if len(sys.argv)<2 or str(n) in sys.argv[1:]:test(fn,f'{HERE}/out/mock2/{n}.jpg')
