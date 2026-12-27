"""Characters for the last train: SAM, JUNE, MOSS and the dead. Heads are drawn facing right in a local space about 480 tall (chin at y=+225); flip=True faces left."""
from cel import *
FIRE=dict(skin='#f5b080',skinS='#b5605a',skinL='#6a2a2c',blush='#e07a55',sam='#4a2a30',samS='#26142a',samH='#a8644a',june='#c9562c',juneS='#7a2838',juneH='#ffa860',hl='#22101f',tan='#8a7446',tanS='#4a3a3a',tanL='#241a26',red='#d8342c',redS='#861a34',redL='#3c0c20',teal='#1f9a96',tealS='#125068',tealL='#0a2436',teel='#46d0c0',fur='#c98a4a',furS='#7a4638',blk='#3a2a36',blkS='#1c1424',rim='#6fdcff',white='#fff0dc',whiteS='#d9a690',jean='#38466e',jeanS='#1e2444')
NIGHT=dict(FIRE,skin='#e6b2a0',skinS='#9a6490',skinL='#4a2448',blush='#d07a86',sam='#3a2844',samS='#1c1430',samH='#7a6aa8',june='#b04a44',juneS='#64285a',juneH='#f08a78',tan='#76705c',tanS='#403a56',teal='#1ca0ac',tealS='#125a86',fur='#b0805e',furS='#64466a',blk='#30283e',rim='#ffc070',white='#f2ecf6',whiteS='#b0a0cc')
def flipd(f,on):
    if on:[q.scale(-1,1) for q in(f.c,f.e)]
def at(f,x,y,k=1,rot=0,flip=False):f.save();f.move(x,y,k);flipd(f,flip);[q.rotate(rot) for q in(f.c,f.e)]
def stroke(f,pts,col,w,a=1.):f.c.drawPath(blob(pts,False),ln(col,w,a))
def eye(f,P,x,y,w,h,iris,look=0.,lid=0.,far=False):
    """almond eye: x,y centre; outer corner left; lid 0 open .. 1 closed"""
    t=y-h*(.56-.5*lid);o=(x-w*.52,y-h*.02,1);i=(x+w*.50,y+h*.20,1);wh=blob([o,(x-w*.20,t+h*.02),(x+w*.18,t+h*.04),i,(x+w*.16,y+h*.44),(x-w*.24,y+h*.42)])
    f.c.drawPath(wh,pt(P['white']));f.c.save();f.c.clipPath(wh,skia.ClipOp.kIntersect,True);f.c.drawPath(rect(x-w,t-6,w*2,h*.24),pt(P['whiteS']))
    ix=x+w*look;r=h*.40;f.c.drawPath(oval(ix,y,r*.86,r*1.18),pt(mix(iris,'#100818',.62)));f.c.drawPath(oval(ix,y+r*.22,r*.66,r*.84),pt(iris));f.c.drawPath(oval(ix,y+r*.55,r*.46,r*.40),pt(mix(iris,'#ffffff',.45)));f.c.drawPath(oval(ix,y,r*.36,r*.52),pt('#120818'))
    f.c.restore();f.c.drawPath(oval(ix-r*.34,y-r*.46,r*.26,r*.32),pt('#ffffff'));f.c.drawPath(oval(ix+r*.36,y+r*.42,r*.13,r*.15),pt('#ffffff'))
    up=blob([(x-w*.62,y-h*.12,1),(x-w*.24,t-h*.10),(x+w*.16,t-h*.09),(x+w*.54,y+h*.20,1),(x+w*.18,t+h*.10),(x-w*.18,t+h*.10),(x-w*.46,y+h*.02)]);f.c.drawPath(up,pt(P['hl']))
    stroke(f,[(x-w*.40,y+h*.32),(x-w*.10,y+h*.47),(x+w*.22,y+h*.46)],P['skinL'],3.4);stroke(f,[(x-w*.36,t-h*.17),(x-w*.02,t-h*.27),(x+w*.28,t-h*.17)],P['skinS'],3.4)
def face(f,P,who='sam',mood='calm',off=(-34,16),rimoff=(5,-2),look=.06,mouth=0,rim=None,lid=.06):
    """head without hair; off = direction toward the key light in the head's own (unflipped) space"""
    J=who=='june';rim=rim or P['rim']
    w=0 if not J else 1
    ear=blob([(-150,-14),(-182,-30),(-188,14),(-164,70),(-138,72)]);cel(f,ear,P['skin'],P['skinS'],P['skinL'],4,off=(-10,8));stroke(f,[(-170,-8),(-160,18),(-158,46)],P['skinL'],3)
    ch=(34,226) if not J else (38,214)
    F=blob([(-162,-120),(-158,0),(-142,92+2*w),(-66+10*w,172-6*w),(ch[0]-28,ch[1]-3),(ch[0]+14,ch[1]-2),(86-4*w,168-8*w),(122-3*w,98),(130,58),(114,8),(125,-44),(118,-150),(20,-236),(-110,-210)]);cel(f,F,P['skin'],P['skinS'],P['skinL'],5,off=off,rim=rim,rimoff=rimoff)
    # nose: shadow plane + one stroke
    f.c.drawPath(blob([(52,22,1),(66,58),(80,88,1),(62,103),(44,98,1),(56,78)]),pt(P['skinS'],.75));stroke(f,[(58,40),(74,76),(82,92),(66,105)],P['skinL'],4);
    f.c.drawPath(blob([(-78,80),(-34,72),(0,86),(-34,98),(-74,96)]),pt(P['blush'],.22))
    ir='#8a5a2a' if not J else '#2f9a78';h=62 if not J else 66
    eye(f,P,-28,8,98,h,ir,look,lid);eye_far=(88,10,60,h*.96);f.save();[q.translate(eye_far[0]*2,0) or q.scale(-1,1) for q in(f.c,f.e)];eye(f,P,eye_far[0],eye_far[1],eye_far[2],eye_far[3],ir,-look*1.3,lid);f.restore()
    b={'calm':(0,0),'tense':(12,-6),'soft':(-6,3)}[mood];bw=1. if not J else .62;by=-52 if not J else -58
    f.c.drawPath(blob([(-92,by+8,1),(-50,by-14-b[1]),(12,by+2+b[0],1),(12,by+2+15*bw+b[0],1),(-46,by+3-b[1])]),pt(P['samS'] if not J else P['juneS']));f.c.drawPath(blob([(60,by+4+b[0],1),(94,by-10-b[1]),(122,by+6,1),(96,by+5-b[1]),(62,by+4+14*bw+b[0],1)]),pt(P['samS'] if not J else P['juneS']))
    if mouth:
        m=blob([(14,146,1),(44,140),(76,146,1),(66,146+30*mouth),(40,150+36*mouth)]);f.c.drawPath(m,pt('#5a1420'));inside(f,m,lambda:(f.c.drawPath(rect(10,138,70,16),pt(P['white'])),f.c.drawPath(oval(44,172+18*mouth,24,16),pt('#c8505a'))));f.c.drawPath(m,ln(P['skinL'],4))
    else:
        up=-5 if mood=='soft' else 2;stroke(f,[(10,150+up),(30,153),(48,151),(74,148+up)],P['skinL'],5);
        if J:f.c.drawPath(blob([(20,153,1),(46,153),(66,151,1),(46,164)]),pt('#c0504e',.75))
        stroke(f,[(34,172),(54,171)],P['skinS'],5)
    if not J:
        for x,y,a in((-78,112,-12),(-60,124,-8)):stroke(f,[(x,y),(x+38,y+a)],'#4a3038',9,.45)
def lock(a,b,tip,w=22):return blob([(a[0],a[1],1),((a[0]+tip[0])/2-w*.4,(a[1]+tip[1])/2),(tip[0],tip[1],1),((b[0]+tip[0])/2+w*.5,(b[1]+tip[1])/2-w*.2),(b[0],b[1],1)])
def ring(f,cap,pts,col):  # angel ring with zigzag lower edge
    f.c.save();f.c.clipPath(cap,skia.ClipOp.kIntersect,True);n=len(pts)*3-2;I=lambda t:tuple(pts[int(t)][q]+(pts[min(len(pts)-1,int(t)+1)][q]-pts[int(t)][q])*(t%1) for q in(0,1))
    for i in range(n):
        if i%5==3:continue
        a,b=I(i/3),I(min(len(pts)-1.001,(i+.86)/3));l=(16,34,22,40)[i%4];f.c.drawPath(poly([a,b,((a[0]+b[0])/2-3,(a[1]+b[1])/2+l)]),pt(col,.9))
    f.c.restore()
def hair_back(f,P,who,sway=0):
    if who=='sam':cel(f,blob([(-120,-226),(-206,-150),(-222,-40),(-206,70),(-172,122,1),(-160,60),(-120,40),(60,-60),(60,-240)]),P['samS'],None,P['hl'],4)
    else:
        cel(f,blob([(-120,-190),(-214,-150),(-262-sway,-40),(-300-sway,90),(-282-sway*1.6,200),(-318-sway*2,286,1),(-236-sway,240),(-196-sway*.6,130),(-206,20),(-150,-60)]),P['june'],P['juneS'],P['hl'],4,off=(-18,14))
        cel(f,blob([(-120,-226),(-196,-140),(-200,-20),(-176,84),(-160,120,1),(-130,40),(60,-60),(60,-240)]),P['juneS'],None,P['hl'],4)
def hair_front(f,P,who,off=(-20,14),rimoff=(5,-4)):
    c,s,h=(P['sam'],P['samS'],P['samH']) if who=='sam' else (P['june'],P['juneS'],P['juneH'])
    if who=='sam':
        cap=blob([(-190,40,1),(-214,-30),(-252,-52,1),(-216,-88),(-262,-150,1),(-204,-176),(-206,-226,1),(-150,-242),(-96,-312,1),(-52,-286),(20,-330,1),(44,-284),(116,-292,1),(128,-244),(190,-214,1),(160,-176),(168,-120),(148,-48,1),(130,-96),(112,-138),(116,-70,1),(84,-112),(62,-146),(38,-92),(44,-28,1),(0,-74),(-14,-136),(-44,-84),(-58,-26,1),(-88,-78),(-96,-128),(-118,-70),(-134,-8),(-140,56,1),(-160,6)])
        pts=[(-176,-156),(-120,-196),(-50,-216),(30,-218),(100,-198),(146,-172)]
    else:
        cap=blob([(-188,20,1),(-204,-70),(-190,-170),(-120,-246),(-20,-276),(80,-254),(134,-190),(146,-90),(134,10),(150,96,1),(114,40),(118,-50),(88,-130),(52,-168),(20,-110),(-50,-62),(-112,-48,1),(-88,-88),(-128,-50),(-146,10),(-138,120),(-160,190,1),(-172,100)])
        pts=[(-190,-120),(-140,-168),(-80,-192),(-10,-204),(60,-190),(136,-140)]
    cel(f,cap,c,s,P['hl'],5,off=off,rim=P['rim'],rimoff=rimoff);ring(f,cap,pts,h)
    for a in(((-110,-262),(-150,-190),(-150,-110)),((-20,-272),(-66,-210),(-92,-130)),((50,-270),(10,-210),(-12,-140)),((104,-262),(96,-200),(64,-148))) if who=='sam' else (((52,-168),(-20,-200),(-110,-160)),((52,-168),(30,-226),(-40,-250)),((60,-168),(104,-190),(126,-110))):stroke(f,a,P['hl'],3.5,.7)
def head(f,P,who,x,y,k=1,rot=0,flip=False,sway=0,**a):
    """whole head. key light side is set by a['off'] in unflipped space"""
    at(f,x,y,k,rot,flip);hair_back(f,P,who,sway);face(f,P,who,**a);hair_front(f,P,who,(a.get('off',(-34,16))[0]*.6,a.get('off',(-34,16))[1]*.6));f.restore()
def bust(f,P,who,x,y,k=1,flip=False,off=(-30,14),low=900):
    """neck, shoulders, jacket. x,y = same anchor as the head"""
    at(f,x,y,k,0,flip);J=who=='june';A,B,C=(P['teal'],P['tealS'],P['tealL']) if J else (P['tan'],P['tanS'],P['tanL']);s=.88 if J else 1.
    cel(f,blob([(-120,60),(-122,200),(-150,300),(90,300),(56,200),(50,140)]),P['skin'],P['skinS'],P['skinL'],5,off=(-60,46))
    B1=blob([(-128*s,214,1),(-250*s,262),(-352*s,350),(-392*s,560),(-400*s,low,1),(330*s,low,1),(312*s,540),(262*s,340),(170*s,262),(64*s,214,1),(0,330)]);cel(f,B1,A,B,C,6,off=off,rim=P['rim'],rimoff=(6,-3))
    stroke(f,[(-262*s,470),(-250*s,620),(-262*s,low)],C,5);stroke(f,[(222*s,460),(214*s,620),(230*s,low)],C,5);stroke(f,[(16,370),(10,600),(14,low)],C,6)
    if J:
        cel(f,blob([(-134,190,1),(-190,232),(-168,330),(-60,392),(10,400,1),(-30,330),(-88,268)]),mix(A,'#ffffff',.16),B,C,5,off=(-12,10));cel(f,blob([(62,196,1),(118,240),(100,330),(14,402,1),(20,330),(48,262)]),A,B,C,5,off=(-12,10))
        cel(f,poly([(-236,268),(-186,246),(-150,560),(-140,low),(-196,low),(-206,560)]),'#6a4436','#3a2436','#1c0f1c',4,off=(-10,6))
        for yy in(470,570,670):f.c.drawPath(oval(14,yy,9,9),pt(P['teel']))
    else:
        cel(f,blob([(-146,196,1),(-226,250),(-190,356),(-96,420,1),(-70,330)]),A,B,C,5,off=(-14,10));cel(f,blob([(66,206,1),(150,256),(130,352),(56,420,1),(40,330)]),A,B,C,5,off=(-14,10))
        cel(f,blob([(-140,190,1),(-40,236),(70,196,1),(92,250),(44,318),(8,392,1),(-54,330),(-130,264)]),P['red'],P['redS'],P['redL'],5,off=(-22,16));stroke(f,[(-104,232),(-40,280),(4,350)],P['redL'],4);stroke(f,[(60,232),(24,280),(8,330)],P['redL'],4)
        cel(f,rect(-236,520,150,150,10),A,B,C,5,off=(-8,8));stroke(f,[(-236,560),(-86,560)],C,4)
    f.restore()
def dog(f,P,x,y,k=1,flip=False,off=(-22,12),rot=0,open_=0,body=True,alert=1):
    """MOSS, head and chest, muzzle pointing right"""
    at(f,x,y,k,0,flip);L=P['blkS']
    if body:
        cel(f,blob([(-150,60),(-220,220),(-270,460),(-290,1500,1),(180,1500,1),(150,500),(128,300),(90,130)]),P['blk'],P['blkS'],L,5,off=off,rim=P['rim'],rimoff=(6,-3))
        cel(f,blob([(20,130),(110,200),(142,340),(150,520),(112,640,1),(84,560),(62,650,1),(28,540),(-6,600,1),(-20,420),(-30,260)]),P['fur'],P['furS'],L,4,off=off)
        cel(f,blob([(-146,116),(-30,196),(104,152),(118,206),(-20,262),(-168,176)]),P['red'],P['redS'],P['redL'],5,off=(-14,10));f.c.drawPath(oval(36,240,20,22),pt('#e8b850'));f.c.drawPath(oval(36,240,20,22),ln(L,4))
    [q.rotate(rot) for q in(f.c,f.e)]
    cel(f,blob([(10,-110,1),(28,-206),(64,-286,1),(96,-200),(92,-104,1)]),P['blk'],P['blkS'],L,5,off=(-10,6),rim=P['rim'],rimoff=(5,-2))      # far ear, up
    skull=blob([(-140,-60),(-110,-130),(-20,-158),(70,-136),(112,-84),(128,-40),(206,-14),(256,14),(262,52),(232,84),(140,104),(70,128),(-20,168),(-64,214,1),(-84,150),(-126,184,1),(-138,100),(-172,110,1),(-160,20)]);cel(f,skull,P['blk'],P['blkS'],L,5,off=off,rim=P['rim'],rimoff=(5,-3))
    inside(f,skull,lambda:cel(f,blob([(60,-54),(96,-52),(130,-22),(200,-2),(280,30),(280,120),(120,140),(20,190),(-60,170),(-70,60),(-10,30),(30,16),(62,-12)]),P['fur'],P['furS'],None,off=off))
    f.c.drawPath(blob([(34,-86),(66,-96),(86,-78),(58,-70)]),pt(P['fur']))
    if open_:cel(f,blob([(120,96,1),(226,84,1),(206,132),(150,150),(112,130)]),'#7a1e2c',None,L,4);f.c.drawPath(blob([(140,112),(200,104),(196,150),(168,176),(146,150)]),pt('#e06a70'))
    else:stroke(f,[(238,72),(180,84),(128,86),(104,74)],L,5)
    cel(f,blob([(212,-14),(250,-10),(272,16),(256,40),(226,34)]),'#241822',None,'#0c0610',3);f.c.drawPath(oval(238,2,10,5),pt('#c8b0c0'))
    f.c.drawPath(blob([(36,-42,1),(62,-66),(92,-54),(98,-30,1),(66,-24)]),pt('#100a14'));f.c.drawPath(oval(70,-43,17,17),pt('#ffb52e'));f.c.drawPath(oval(74,-42,9,10),pt('#160a10'));f.c.drawPath(oval(66,-51,5,5),pt('#ffffff'))
    cel(f,blob([(-100,-96,1),(-126,-196),(-90,-256),(-50,-232),(4,-186),(38,-128,1),(-6,-146),(-40,-140),(-30,-104,1)]),P['blk'],P['blkS'],L,5,off=(-10,8),rim=P['rim'],rimoff=(4,-4));f.c.drawPath(blob([(-52,-226),(4,-186),(38,-128,1),(-8,-150),(-44,-168)]),pt(P['furS']));stroke(f,[(-54,-226),(-40,-170),(-6,-148)],L,4)     # near ear, folded
    for a in(((-60,60),(-84,90),(-90,130)),((-20,96),(-34,126),(-36,158)),((-104,20),(-122,46),(-128,74))):stroke(f,a,L,4,.7)
    f.restore()
def hand(f,P,x,y,k=1,rot=0,flip=False,off=(-8,8),grab=0.):
    """open reaching hand pointing right, wrist at the origin"""
    at(f,x,y,k,rot,flip);a=(P['skin'],P['skinS'],P['skinL'],4)
    cel(f,blob([(40,20),(66,58),(100,82),(124,84),(120,64),(92,40),(76,10)]),*a,off=off)
    for i,(yy,l,d) in enumerate(((-34,112,-22),(-14,130,-10),(6,124,4),(24,100,16))):cel(f,blob([(84,yy-11),(84+l*.55,yy-13+d*.5-6),(84+l,yy-9+d+grab*20),(84+l+10,yy+1+d+grab*22),(84+l-4,yy+10+d+grab*20),(84+l*.5,yy+11+d*.5-4),(84,yy+13)]),*a,off=(-4,6))
    cel(f,blob([(-24,-30),(40,-42),(92,-48),(108,-10),(100,34),(56,44),(-24,30)]),P['skin'],P['skinS'],None,off=off);stroke(f,[(-24,-30),(40,-42),(88,-46)],P['skinL'],4);stroke(f,[(98,36),(56,44),(-24,30)],P['skinL'],4);f.restore()
def limb(f,pts,wid,fill,shade,line,off=(-10,8),rim=None):  # sleeve or leg: tapered tube along a centre line
    L=[];R=[]
    for i,(x,y) in enumerate(pts):
        a=pts[max(0,i-1)];b=pts[min(len(pts)-1,i+1)];d=math.hypot(b[0]-a[0],b[1]-a[1]);nx,ny=-(b[1]-a[1])/d,(b[0]-a[0])/d;w=wid[i];e=(1,) if i in(0,len(pts)-1) else ();L.append((x+nx*w,y+ny*w)+e);R.append((x-nx*w,y-ny*w)+e)
    cel(f,blob(L+R[::-1]),fill,shade,line,5,off=off,rim=rim)
def zombie(f,x,y,k=1,seed=0,col='#1a1030',rim='#5a3a8a',eyes='#ff4a3a',flip=False):
    """hunched silhouette reaching right, feet at y, about 620 tall"""
    r=random.Random(seed);j=lambda a:r.uniform(-a,a);at(f,x,y,k*r.uniform(.9,1.1),0,flip);ar=j(70)
    for s in(-1,1):limb(f,[(s*34,-300),(s*50+j(20),-160),(s*66+j(30),6)],[44,32,26],col,None,None,rim=rim)
    limb(f,[(-10,-500),(110,-470+j(30)),(228,-500+ar)],[30,22,15],col,None,None,rim=rim)
    [f.c.drawPath(blob([(222,-506+ar),(262+j(10),-520+ar+i*14),(228,-490+ar)]),pt(col)) for i in range(4)]
    cel(f,blob([(-84,-280),(-104,-430),(-66,-540),(20,-570),(84,-520),(86,-400),(76,-290),(40,-256,1),(14,-290),(-20,-250,1),(-44,-284)]),col,None,None,rim=rim)
    limb(f,[(40,-500),(120,-400+j(40)),(214,-410-ar*.5)],[30,22,14],mix(col,rim,.16),None,None,rim=rim)
    hy=-600+j(14);cel(f,blob([(8,hy-60),(60,hy-72),(108,hy-40),(116,hy+10),(100,hy+40),(84,hy+74),(48,hy+64),(14,hy+36),(-6,hy-10)]),mix(col,rim,.10),None,None,rim=rim)
    for ex in(66,98):light(f,oval(ex,hy-2,8,6),eyes);light(f,oval(ex,hy-2,18,14),eyes,a=.25,blur=8)
    f.restore()
def june_run(f,P,x,y,k=1):
    """full figure running right, both arms out; hips at (x,y). hand ends near (x+530k, y-430k)"""
    at(f,x,y,k,0);b=(P['jean'],P['jeanS'],'#120e28')
    limb(f,[(-20,0),(-120,150),(-300,180)],[62,46,30],mix(b[0],'#000010',.35),b[1],b[2]);cel(f,blob([(-290,140),(-346,120),(-380,190),(-352,262),(-320,240),(-306,212)]),'#5a3a3a','#2a1a2c','#120814',4)
    limb(f,[(10,-10),(180,90),(190,310)],[68,50,32],*b,rim=P['rim']);cel(f,blob([(160,300),(222,300),(236,340),(306,366),(306,392),(160,392)]),'#7a4c44','#38203a','#120814',4)
    limb(f,[(120,-330),(250,-380),(400,-372)],[44,34,28],P['tealS'],None,P['tealL']);hand(f,P,398,-372,.62,-2)
    T=blob([(-86,10),(-70,-150),(-20,-300),(50,-392),(140,-396),(172,-320),(130,-160),(92,20,1)]);cel(f,blob([(-90,-80),(-150,-160),(-140,-290),(-60,-370),(10,-360),(-20,-200)]),'#6a4436','#3a2436','#1c0f1c',4);cel(f,T,P['teal'],P['tealS'],P['tealL'],5,off=(14,-10),rim=P['rim']);limb(f,[(20,-370),(-20,-260),(10,-140)],[14,14,14],'#6a4436','#3a2436','#1c0f1c')
    cel(f,poly([(80,-400),(130,-392),(150,-470),(84,-470)]),P['skin'],P['skinS'],P['skinL'],4)
    head(f,P,'june',124,-548,.50,-4,sway=60,mood='tense',mouth=.8,off=(24,-22),look=.16,lid=0,rimoff=(8,-3))
    limb(f,[(70,-330),(230,-350),(420,-428)],[48,38,29],P['teal'],P['tealS'],P['tealL'],off=(8,-12),rim=P['rim']);hand(f,P,416,-430,.70,-16,off=(6,-8));f.restore()
def fire(f,d,x0,x1,y0,y1,seed=1):   # open firebox: painted glow, three flat flame colours, controlled light
    f.c.drawPath(d,skia.Paint(Shader=lin(0,y0,0,y1,((0,'#8a1e10'),(.5,'#e8541a'),(1,'#ff9a2a')))));f.e.drawPath(d,pt('#c0400c',.55));r=random.Random(seed)
    def go():
        for col,h,n,e in(('#ff7a1e',.86,7,0),('#ffb030',.62,8,.12),('#fff0a8',.36,7,.28)):
            for i in range(n):
                w=(x1-x0)/n*.62;x=x0+(x1-x0)*(i+.5+r.uniform(-.2,.2))/n;hh=(y1-y0)*h*r.uniform(.7,1.05);b=r.uniform(-w,w)*.8;p=blob([(x-w,y1+20),(x-w*.9,y1-hh*.35),(x-w*.25+b*.3,y1-hh*.65),(x+b,y1-hh,1),(x+w*.45+b*.2,y1-hh*.55),(x+w*.95,y1-hh*.3),(x+w,y1+20)]);f.c.drawPath(p,pt(col));f.e.drawPath(p,pt(col,e)) if e else None
        for i in range(9):f.c.drawPath(oval(x0+(x1-x0)*i/8,y1+6,(x1-x0)/13,34),pt('#3a1018'))
    inside(f,d,go)
# ------------------------------------------------ mock shots
def cab_wall(f,a,b,seed=1):
    grad(f,((0,a),(.5,b),(1,'#0a0612')));r=random.Random(seed)
    for x in range(0,W+1,330):f.c.drawPath(rect(x-5,0,10,H),pt('#080410',.55));[ (f.c.drawPath(oval(x+24,y,8,8),pt('#080410',.6)),f.c.drawPath(oval(x+22,y-2,4,4),pt('#8a6a72',.5))) for y in range(40,H,120)]
    f.c.drawPath(rect(0,330,W,16),pt('#080410',.5))
def gauge(f,x,y,r,v,s):
    cel(f,oval(x,y,r,r),'#c8923c','#6a3a2c','#2a1420',5,off=(-10,8),hi='#ffe09a');f.c.drawPath(oval(x,y,r*.78,r*.78),pt('#f4e2b8'));f.c.drawPath(oval(x,y,r*.78,r*.78),ln('#2a1420',4))
    for i in range(9):t=math.radians(140+i*32.5);f.c.drawLine(x+r*.6*math.cos(t),y+r*.6*math.sin(t),x+r*.72*math.cos(t),y+r*.72*math.sin(t),ln('#c0281e' if i<2 else '#2a1420',5))
    t=math.radians(140+260*v);f.c.drawLine(x,y,x+r*.6*math.cos(t),y+r*.6*math.sin(t),ln('#c0281e',7));f.c.drawCircle(x,y,9,pt('#2a1420'));text(f,s,x,y+r*.52,r*.26,'#2a1420',out=None)
def s2(f):
    P=FIRE;cab_wall(f,'#1a1428','#43222c')
    win=rect(560,330,680,720,46)
    def view():
        f.c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=lin(0,300,0,1050,((0,'#0c1238'),(.6,'#2a3f7c'),(1,'#5f7fae')))));moon(f,1090,480,54,'#e6f2ff');ridge(f,860,50,('#26386a','#141c40'),4);pines(f,1080,8,440,('#101a3a','#060818'),5,540,1300)
    inside(f,win,view);f.c.drawPath(win,ln('#1a0c18',44));f.c.drawPath(win,ln('#7a4a3e',22));f.c.drawPath(win,ln('#c88a5a',5));f.c.drawLine(900,330,900,1050,ln('#3a1f28',20))
    gauge(f,170,560,104,.30,'STEAM');gauge(f,400,470,76,.18,'WATER')
    for x0 in(170,400):f.c.drawPath(blob([(x0,(664 if x0<200 else 546)),(x0+10,800),(x0-60,960)],False),ln('#8a5230',18))
    # firebox glow
    air(f,60,1900,1100,'#ff7a22',.75,1.1);air(f,40,2050,620,'#ffc04a',.8,1,.35)
    dog(f,P,960,1330,.98,off=(-26,20),rot=-6)
    bust(f,P,'sam',470,1120,1.12,off=(-44,30),low=1700)
    head(f,P,'sam',470,1090,1.12,2,mood='calm',off=(-46,30),look=.14)
    f.c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=lin(0,1700,0,H,((0,'#0a0612',0),(.45,'#0a0612',.80),(1,'#0a0612',.96)))))
    # lever and firebox door low in frame
    f.c.drawPath(blob([(1190,2500),(1160,2200),(1080,1900)],False),ln('#1a0c18',44));f.c.drawPath(blob([(1190,2500),(1160,2200),(1080,1900)],False),ln('#8a5a4a',24));cel(f,oval(1078,1880,42,42),'#c8342c','#701a2c','#2a0c18',5)
    d=rect(80,2300,620,420,60);pass;f.c.drawPath(d,ln('#1a0c18',36))
    for i in range(26):r=random.Random(i);x,y=r.uniform(30,700),r.uniform(1300,2300);light(f,oval(x,y,r.uniform(3,7),r.uniform(3,7)),'#ffb040')
    caption(f,[['This','is','Moss.','He','hears'],['them','before','I','do.']],2)
def s7(f):
    P=NIGHT;grad(f,((0,'#080824'),(.25,'#1e1550'),(.5,'#5a2468'),(.62,'#a8405e'),(1,'#0a0618')))
    beam(f,250,340,1500,-140,1500,560,'#ffe6a0',.75);beam(f,250,340,-500,120,-500,620,'#ffe6a0',.35)
    for x in(190,310):f.c.drawPath(poly([(250,430),(x-8,1500),(x+12,1500)]),pt('#0c0820'))
    for y in range(520,1400,150):f.c.drawLine(250-(y-430)*.056,y,250+(y-430)*.056,y+110,ln('#0c0820',9));f.c.drawLine(250+(y-430)*.056,y,250-(y-430)*.056,y+110,ln('#0c0820',9))
    f.c.drawPath(rect(172,300,156,130,10),pt('#0c0820'));light(f,rect(192,318,116,62,8),'#fff0b0');f.c.drawPath(poly([(160,304),(250,240),(340,304)]),pt('#0c0820'))
    ridge(f,1330,40,('#2a1648','#140a28'),6);speed(f,720,1290,70,620,'#ffd9c0',.20)
    [zombie(f,-60+i*150,1560,.74,60+i,'#3a1c50','#6a3070','#c8402a') for i in range(7)];[zombie(f,(20,400,560,720,860)[i],1650+(i%2)*30,(.95,.86,1.02,.90,.98)[i],i,'#1e1036','#b0487a') for i in range(5)]
    wash(f,poly([(0,1640),(W,1590),(W,H),(0,H)]),((0,'#4a3052'),(.3,'#24163a'),(1,'#080412')),0,1600,0,H)
    for i in range(7):f.c.drawLine(-200+i*300,H,560+i*60,1610,ln('#120a24',9,.8))
    for i in range(2):zombie(f,-90+i*120,1840+i*20,1.35,31+i,'#160c28','#c0507a')
    # rail car on the right with a warm doorway
    f.c.drawPath(rect(900,470,600,1230),pt('#5a2230'));f.e.drawPath(rect(900,470,600,1230),pt('#000000'))
    for x in range(900,W,64):f.c.drawLine(x,470,x,1700,ln('#2c0f22',6))
    f.c.drawPath(rect(880,430,600,54),pt('#2c1024'));f.c.drawPath(rect(880,1690,600,70),pt('#1a0a1c'));door=rect(1000,640,420,1050);f.c.drawPath(door,skia.Paint(Shader=lin(0,640,0,1690,((0,'#7a2e1e'),(.6,'#e8802e'),(1,'#ffc060')))));f.e.drawPath(door,pt('#ff8a30',.32));f.c.drawPath(door,ln('#1a0a1c',26))
    for x in(960,1240):cel(f,oval(x,1850,104,104),'#3a2a4a','#1a1030','#0c0618',6,off=(-10,-8),rim='#ff9a50');f.c.drawPath(oval(x,1850,40,40),pt('#8a6a7a'))
    f.c.drawPath(rect(0,1950,W,20),pt('#8a7090'))
    june_run(f,P,236,1560,1.0)
    # moss below, sam leaning out
    
    inside(f,rect(1000,0,420,1690),lambda:bust(f,dict(P,rim='#ffb050'),'sam',1150,860,.72,flip=True,off=(26,-20),low=1300))
    head(f,dict(P,rim='#ffb050'),'sam',1130,850,.70,6,flip=True,mood='tense',mouth=.6,off=(30,-20),look=.16,lid=0)
    inside(f,rect(0,0,W,1690),lambda:dog(f,P,1120,1500,.66,flip=True,off=(20,-10),rot=4,open_=1));limb(f,[(1262,1040),(1200,1090),(1080,1140),(948,1150)],[40,60,50,38],P['tan'],P['tanS'],P['tanL'],off=(-6,-14),rim='#ffd080');hand(f,P,952,1150,.80,3,flip=True,off=(-6,-10))
    f.c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=lin(0,1850,0,H,((0,'#080412',0),(.3,'#080412',.55),(1,'#080412',.92)))))
    for i in range(16):r=random.Random(i);x,y=r.uniform(-100,W),r.uniform(1700,2800);f.c.drawLine(x,y,x+r.uniform(200,600),y,ln('#c89ad0',r.uniform(3,8),.28))
    caption(f,[['I','got','one','hand.']],3)
def s8(f):
    P=dict(FIRE,rim='#ffb45a');cab_wall(f,'#140e22','#3a1a28',3)
    w=rect(440,250,440,360,30);inside(f,w,lambda:(f.c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=lin(0,250,0,610,((0,'#0a1036'),(1,'#33508a'))))),[f.e.drawCircle(x,y,3,pt('#ffffff')) or f.c.drawCircle(x,y,4,pt('#dfeaff')) for x,y in((500,320),(600,290),(720,360),(810,300),(560,420))],pines(f,640,6,240,('#101a3a','#060818'),8,430,900)));f.c.drawPath(w,ln('#1a0c18',36));f.c.drawPath(w,ln('#8a5444',14))
    air(f,660,2050,1500,'#ff6a1e',.62,1);air(f,660,2150,760,'#ffc04a',.7,1,.25)
    bust(f,P,'june',330,1010,.92,off=(34,34),low=1400);head(f,P,'june',330,980,.92,4,mood='soft',off=(32,34),look=.10,lid=.10)
    bust(f,P,'sam',1000,960,.95,flip=True,off=(34,34),low=1400);head(f,P,'sam',1000,930,.95,3,flip=True,mood='soft',off=(32,34),look=.10,lid=.12)
    for pts,x in(([(236,1206,1),(110,1236),(-10,1330),(-70,1520),(-70,2100,1),(330,2100,1),(250,1800),(196,1560),(206,1370)],0),([(404,1214,1),(520,1270),(600,1390),(640,1600),(660,2100,1),(420,2100,1),(470,1800),(452,1560),(416,1380)],1)):
        B=blob(pts);cel(f,B,'#a8543c','#5e2438','#2a0f20',6,off=(26,26),rim='#ffb45a');inside(f,B,lambda:[stroke(f,[(-80,1450+q*150),(300,1520+q*150),(700,1440+q*150)],'#f0b060',10,.75) for q in range(5)]);f.c.drawPath(B,ln('#2a0f20',6))
    for pts in([(1096,1160,1),(1230,1200),(1340,1300),(1400,1500),(1400,2100,1),(1010,2100,1),(1080,1800),(1140,1540),(1130,1330)],[(930,1170,1),(820,1230),(740,1350),(716,1560),(700,2100,1),(930,2100,1),(880,1800),(890,1540),(920,1340)]):
        B=blob(pts);cel(f,B,'#4a5a86','#262a52','#120e28',6,off=(-26,26),rim='#ffb45a');inside(f,B,lambda:[stroke(f,[(660,1430+q*150),(1050,1500+q*150),(1420,1420+q*150)],'#9ab0d8',10,.6) for q in range(5)]);f.c.drawPath(B,ln('#120e28',6))
    dog(f,P,650,1640,.70,off=(0,30),rot=6)
    # june's mug
    cel(f,rect(250,1560,150,160,14),'#a8a6b4','#5c5272','#241a30',5,off=(22,14),hi=None);f.c.drawPath(oval(325,1562,75,18),pt('#3a2030'));f.c.drawPath(oval(325,1562,75,18),ln('#241a30',5));f.c.drawPath(blob([(250,1600),(200,1610),(204,1670),(250,1680)],False),ln('#241a30',22));f.c.drawPath(blob([(250,1600),(200,1610),(204,1670),(250,1680)],False),ln('#a8a6b4',11));limb(f,[(500,1800),(480,1740),(440,1700)],[60,52,44],P['teal'],P['tealS'],P['tealL']);hand(f,P,446,1700,.74,196,off=(-10,-10))
    [air(f,325+20*math.sin(i),1500-i*46,44+i*8,'#ffe0c0',.12) for i in range(6)]
    f.c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=lin(0,1760,0,2350,((0,'#12060e',0),(.4,'#12060e',.72),(1,'#12060e',.9)))))
    f.c.drawPath(rect(-10,2180,W+20,700),skia.Paint(Shader=lin(0,2180,0,H,((0,'#3a1c26'),(1,'#120810')))));f.c.drawPath(rect(-10,2180,W+20,14),pt('#ff9a4a',.8));d=rect(210,2290,900,520,70);fire(f,d,210,1110,2290,2810,4);f.c.drawPath(d,ln('#1a0c18',44));f.c.drawPath(d,ln('#6a3a34',12))
    for i in range(30):r=random.Random(i+50);x,y=r.uniform(200,1100),r.uniform(1500,2300);light(f,oval(x,y,r.uniform(3,6),r.uniform(3,6)),'#ffb040')
    caption(f,[['Her','name','is','June.']],3)
if __name__=='__main__':
    for n in sys.argv[1:]:test(globals()['s'+n],f'{HERE}/out/mock/{n}.jpg')
