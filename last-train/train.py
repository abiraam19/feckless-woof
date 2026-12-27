"""The engine, its exploded view, and the three train/explainer mock shots. Local units: origin at rail level, 1 unit = 1 px at k=1."""
import sys;from cel import *
INK='#0c0a1e';BO,BS,BH='#2b3a63','#151b3b','#5b78b0';RD,RS='#a8352f','#5e1a2a';BR,BRS,BRH='#d99a3c','#8a4f24','#ffe08a';ST,STS='#6b7088','#3c3f5a';WARM='#ffb347'
def bolts(f,pts,r=5,col='#c9b48a'):
    for x,y in pts:f.c.drawCircle(x,y,r,pt(col));f.c.drawCircle(x+1.5,y+1.5,r*.55,pt('#4a3a3a'))
def band(f,x,y0,y1,w=12):cel(f,rect(x-w/2,y0,w,y1-y0),BR,BRS,INK,2.5,off=(0,-(y1-y0)*.35),hi=BRH,hioff=(-w*.45,0))
def plate(f,pts,col='#7c6a62',sh='#4a3a44'):cel(f,poly(pts),col,sh,INK,3.5,off=(-6,-10),hi='#b89a80',hioff=(3,3));cx=sum(p[0] for p in pts)/len(pts);cy=sum(p[1] for p in pts)/len(pts);bolts(f,[(p[0]*.84+cx*.16,p[1]*.84+cy*.16) for p in pts],4.5)
def barbed(f,x0,y0,x1,y1,n=7,sag=10,w=4):
    p=skia.Path();p.moveTo(x0,y0)
    for i in range(1,n*8+1):t=i/(n*8);p.lineTo(x0+(x1-x0)*t,y0+(y1-y0)*t+sag*math.sin(math.pi*t)+7*math.sin(t*n*2*math.pi))
    f.c.drawPath(p,ln(INK,w+3));f.c.drawPath(p,ln('#a9adc4',w*.7))
    for i in range(n):t=(i+.5)/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t+sag*math.sin(math.pi*t);[f.c.drawLine(x-a,y-b,x+a,y+b,ln('#c9cde0',w*.7)) for a,b in((9,11),(-9,11))]
def wheel(f,x,y,r,rot=0,spokes=10):
    cel(f,oval(x,y,r,r),'#8d93ab','#4a4e6a',INK,5,off=(-r*.10,-r*.12));cel(f,oval(x,y,r*.86,r*.86),RD,RS,INK,3,off=(-r*.10,-r*.12))
    f.c.drawCircle(x,y,r*.70,pt('#120d22'))
    for i in range(spokes):a=rot+i*2*math.pi/spokes;X,Y=x+r*.74*math.cos(a),y+r*.74*math.sin(a);f.c.drawLine(x,y,X,Y,ln(INK,r*.17));f.c.drawLine(x,y,X,Y,ln(RD if math.sin(a-.7)<.2 else RS,r*.105))
    q=skia.Path();q.addArc(skia.Rect.MakeLTRB(x-r*.62,y-r*.62,x+r*.62,y+r*.62),math.degrees(rot)+25,75);q.close();cel(f,q,RD,RS,INK,3,off=(-4,-5));cel(f,oval(x,y,r*.22,r*.22),RD,RS,INK,3,off=(-4,-5));f.c.drawCircle(x,y,r*.09,pt(BR))
def flames(f,x,y,w,h,seed=1,n=5):
    r=random.Random(seed)
    for cols,s in(('#ff5a1f',1.),('#ffa52a',.72),('#fff0a0',.40)):
        p=[(x-w/2*s,y,1)]
        for i in range(n):cx=x+w*s*((i+.5)/n-.5);hh=h*s*r.uniform(.65,1.05);p+=[(cx-w*s*.05,y-hh*.55),(cx+r.uniform(-8,8),y-hh,1),(cx+w*s*.05,y-hh*.5)]+([(cx+w*s*.1,y-hh*.22)] if i<n-1 else [])
        light(f,blob(p+[(x+w/2*s,y,1)]),cols)
def headlight(f,x,y,r,on=1.):
    cel(f,rect(x-r*1.5,y-r*1.05,r*1.7,r*2.1,8),BO,BS,INK,4,off=(-4,-8));cel(f,oval(x+r*.25,y,r*.42,r*1.08),BR,BRS,INK,3.5);light(f,oval(x+r*.32,y,r*.28,r*.85),'#fff1c0') if on else None
def loco_side(f,x,y,k=1.,explode=0.,rot=.4,armour=True):
    """Side view facing right; engine spans local x -390..600, tender -820..-430. explode 0..1 pulls the parts apart. Returns {part:(X,Y)} in frame coordinates for labels."""
    e=explode;O=dict(boiler=(0,-531),core=(10,-222),cab=(-15,-405),wheels=(0,0),cyl=(55,-55),pilot=(62,48),tender=(335,392));A={}
    def part(n,fn,anchor):
        dx,dy=O[n][0]*e,O[n][1]*e;f.save();f.move(x+dx*k,y+dy*k,k);fn();f.restore();A[n]=(x+(anchor[0]+dx)*k,y+(anchor[1]+dy)*k)
    def tender():
        cel(f,rect(-815,-128,385,26),RD,RS,INK,4,off=(0,-8));[wheel(f,q,-50,50,rot,8) for q in(-772,-673,-574,-475)]
        coal=blob([(-790,-262,1),(-740,-318),(-690,-345),(-630,-372),(-570,-350),(-520,-330),(-470,-300),(-450,-262,1)]);cel(f,coal,'#2a2440','#120e22',INK,4,off=(-10,-16),hi='#6a5f8a',hioff=(5,7))
        r=random.Random(4)
        for _ in range(26):a,b=r.uniform(-770,-470),r.uniform(-335,-268);s=r.uniform(9,17);inside(f,coal,lambda:cel(f,poly([(a-s,b),(a-s*.3,b-s),(a+s*.8,b-s*.6),(a+s,b+s*.4),(a,b+s*.9)]),'#3a3358','#15102a',INK,2,off=(-4,-5),hi='#8f86b8',hioff=(2,2)))
        cel(f,rect(-820,-272,392,146,10),BO,BS,INK,5,off=(-6,-46),hi=BH,hioff=(0,7));[bolts(f,[(-808+i*26,h) for i in range(15)],3.5,'#93a3cc') for h in(-258,-140)]
        if e>.3:w=rect(-802,-196,356,52,6);cel(f,w,'#1c86b8','#125a8a','#0a2a4a',3);inside(f,w,lambda:light(f,blob([(-810,-186),(-740,-196),(-660,-184),(-580,-196),(-500,-184),(-430,-194),(-430,-182),(-810,-176)]),'#8ff0ff',a=.8))
        if armour:plate(f,[(-700,-268),(-560,-262),(-566,-205 if e>.3 else -150),(-694,-204 if e>.3 else -158)]);barbed(f,-815,-284,-432,-284,7,4)
    def cab():
        cel(f,poly([(-372,-452),(-192,-452),(-192,-130),(-372,-130)]),BO,BS,INK,5,off=(-30,-10),hi=BH,hioff=(6,0));cel(f,blob([(-402,-450,1),(-395,-480),(-285,-505),(-175,-482),(-165,-450,1)]),'#4a2a3c','#2a1428',INK,5,off=(-8,-14),hi='#8a5a6a',hioff=(3,5))
        w=rect(-345,-415,122,108,8);cel(f,w,'#ffc866','#e07a3a',INK,6,off=(-20,-26));light(f,rect(-338,-408,108,94,6),'#ffcf70',a=.85);f.c.drawLine(-284,-415,-284,-307,ln(INK,6))
        cel(f,rect(-352,-300,136,14),BR,BRS,INK,3,off=(0,-5));text(f,'79',-282,-200,74,BRH,out=INK,ow=8)
        if armour:plate(f,[(-376,-190),(-300,-196),(-296,-128),(-374,-126)]);[f.c.drawLine(-330+i*30,-415,-330+i*30,-307,ln('#5a5f7c',5)) for i in range(4)]
    def core():   # what is inside: firebox with the fire, tubes and hot water
        s=rect(-60,-382,392,176,14);cel(f,s,'#123a5c','#0c2440','#8fdcff',4)
        inside(f,s,lambda:light(f,blob([(-70,-352),(0,-360),(80,-348),(170,-360),(260,-350),(340,-358),(340,-200),(-70,-200)]),'#1f8fc0',a=.55))
        for i in range(5):h=-336+i*28;cel(f,rect(-62,h,396,15,7),'#d9743a','#8a3a2a',INK,2.5,off=(0,-6),hi='#ffc080',hioff=(0,4))
        r=random.Random(2);[(f.c.drawCircle(a,b,q,ln('#c9f6ff',2.5))) for a,b,q in((r.uniform(-40,315),r.uniform(-350,-212),r.uniform(4,9)) for _ in range(24))]
        fb=rect(-205,-372,150,232,10);cel(f,fb,'#3a1822','#1c0c18',INK,6);cel(f,rect(-190,-356,120,186,6),'#5a1a1a','#2c0e18',INK,3);inside(f,fb,lambda:(air(f,-130,-215,130,'#ff7a20',.9,light=.7),flames(f,-130,-172,112,160,3)))
        for i in range(6):cel(f,rect(-190+i*21,-174,13,16,3),ST,STS,INK,2)
        cel(f,rect(322,-392,20,196,4),ST,STS,INK,4);cel(f,rect(-64,-392,16,196,4),ST,STS,INK,4)
    def boiler():
        cel(f,rect(-190,-392,632,204,26),BO,BS,INK,6,off=(0,-78),hi=BH,hioff=(0,16));f.c.drawRect(skia.Rect.MakeXYWH(-160,-362,470,7),pt('#a9c8f0',.8));cel(f,rect(325,-396,122,212,14),'#20223c','#0f0f24',INK,5,off=(0,-80),hi='#54587c',hioff=(0,14))
        [band(f,b,-393,-187) for b in(-120,30,180,318)]
        cel(f,poly([(362,-392),(368,-470),(350,-528),(426,-528),(408,-470),(414,-392)]),'#24263f','#11112a',INK,5,off=(-16,0),hi='#5f6488',hioff=(7,0));cel(f,rect(342,-540,92,18,6),BR,BRS,INK,3.5,off=(-6,-6))
        for b,s in((60,1.),(238,.8)):cel(f,blob([(b-48*s,-388,1),(b-40*s,-430*s-390*(1-s)-6),(b,-458*s-390*(1-s)),(b+40*s,-430*s-390*(1-s)-6),(b+48*s,-388,1)]),BR,BRS,INK,4.5,off=(-14,-8),hi=BRH,hioff=(6,5))
        cel(f,poly([(126,-392),(132,-436),(172,-436),(178,-392)]),'#33385c',BS,INK,3);cel(f,blob([(130,-404,1),(138,-430),(152,-442),(166,-430),(174,-404,1)]),'#f0b84a',BRS,INK,3.5,off=(-6,-5),hi='#fff2b0',hioff=(4,3))
        headlight(f,452,-425,32)
        p=skia.Path();p.moveTo(-180,-330);p.lineTo(330,-330);f.c.drawPath(p,ln(INK,11));f.c.drawPath(p,ln(BR,6))
        if armour:plate(f,[(-90,-318),(8,-326),(14,-216),(-84,-208)]);plate(f,[(200,-300),(296,-292),(292,-205),(206,-212)],'#6a5f74','#3c3450');barbed(f,-180,-404,20,-404,4,2);barbed(f,190,-404,330,-404,3,2)
    def wheels():
        cel(f,rect(-385,-142,860,30),RD,RS,INK,4,off=(0,-10))
        for q in(-150,60,270):wheel(f,q,-95,95,rot)
        wheel(f,420,-50,50,rot,8);cx,cy=52*math.cos(rot),52*math.sin(rot);cel(f,rect(-172+cx,-108+cy,464,26,12),'#b9bed2','#6f7590',INK,4,off=(0,-9),hi='#f2f5ff',hioff=(0,4))
        [f.c.drawCircle(q+cx,-95+cy,12,pt(BR)) for q in(-150,60,270)]
        a=(270+cx,-95+cy);b=(385,-128);f.c.drawLine(*a,*b,ln(INK,24));f.c.drawLine(*a,*b,ln('#c9cee0',15))
    def cyl():
        cel(f,rect(290,-136,90,13,5),'#e2e6f2','#8a90a8',INK,3);cel(f,rect(368,-190,118,102,12),BO,BS,INK,5,off=(0,-36),hi=BH,hioff=(0,9));[band(f,b,-191,-87,10) for b in(382,472)]
        if e>.3:w=rect(394,-168,66,58,4);cel(f,w,'#ffe6c0','#e8a070',INK,3);cel(f,rect(414,-168,16,58),ST,STS,INK,3)
    def pilot():
        cel(f,rect(452,-138,46,44,4),RD,RS,INK,4);b=poly([(470,-112),(505,-112),(622,-14),(470,-14)]);cel(f,b,RD,RS,INK,5,off=(-10,-16),hi='#ff8a6a',hioff=(-6,6))
        [(f.c.drawLine(480+i*9,-104,482+i*25,-18,ln('#2c0c1c',9)),f.c.drawLine(477+i*9,-104,478+i*25,-18,ln('#ff8a6a',2.5))) for i in range(1,6)]
        cel(f,poly([(505,-112),(520,-120),(650,-10),(622,-10)]),ST,STS,INK,4,off=(-4,-6),hi='#c9cee0',hioff=(-3,4))
    part('tender',tender,(-520,-215));part('core',core,(-130,-200)) if e>.05 else None
    part('cab',cab,(-285,-360));part('boiler',boiler,(-20,-290));part('cyl',cyl,(428,-139)) if e<=.05 else None;part('wheels',wheels,(60,-95));part('cyl',cyl,(428,-139)) if e>.05 else None;part('pilot',pilot,(560,-60))
    return A
def loco_front(f,x,y,k=1.,lit=1.):   # head-on from the ground: huge plow, boiler face towering over us
    f.save();f.move(x,y,k);rim='#8a7bff'
    cel(f,poly([(-330,-900),(330,-900),(360,-250),(-360,-250)]),'#1c2444','#0e1128',INK,6,off=(20,-10),rim=rim);cel(f,blob([(-370,-890,1),(-340,-945),(0,-1000),(340,-945),(370,-890,1)]),'#3a1c34','#1e0e22',INK,6,off=(0,-20),rim=rim)
    for s in(-1,1):light(f,poly([(s*318,-860),(s*250,-868),(s*250,-740),(s*326,-732)]),'#ffb850');f.c.drawPath(poly([(s*318,-860),(s*250,-868),(s*250,-740),(s*326,-732)]),ln(INK,8));f.c.drawLine(s*286,-864,s*288,-736,ln(INK,7))
    cel(f,poly([(-66,-860),(-60,-985),(-96,-1070),(96,-1070),(60,-985),(66,-860)]),'#262a4a','#12122a',INK,6,off=(-34,0),hi='#646a94',hioff=(9,0),rim=rim);cel(f,rect(-104,-1090,208,28,10),BR,BRS,INK,5,off=(-20,-8),hi=BRH,hioff=(0,5))
    cel(f,oval(0,-630,262,262),BO,BS,INK,8,off=(-26,-40),hi=BH,hioff=(9,12),rim='#b06aff',rimoff=(8,-5));cel(f,oval(0,-630,214,214),'#20223e','#101026',INK,6,off=(-20,-30));bolts(f,[(238*math.cos(i*math.pi/10),-630+238*math.sin(i*math.pi/10)) for i in range(20)],9)
    [cel(f,rect(-190,-690+i*90,120,18,6),ST,STS,INK,4,off=(0,-6)) for i in(0,1)];p=skia.Path();p.addArc(skia.Rect.MakeLTRB(-150,-790,150,-490),20,140);f.c.drawPath(p,ln(INK,18));f.c.drawPath(p,ln(BR,10))
    # bell on the shoulder, barbed wire crown
    cel(f,blob([(150,-830,1),(160,-890),(190,-912),(220,-890),(232,-830,1)]),'#f0b84a',BRS,INK,5,off=(-9,-8),hi='#fff2b0',hioff=(5,5));barbed(f,-250,-840,-70,-905,5,-14,6)
    for s in(-1,1):
        cel(f,rect(s*330-95,-400,190,210,26),BO,BS,INK,7,off=(-14,-60),hi=BH,hioff=(0,12),rim=rim);cel(f,oval(s*330,-296,72,72),ST,STS,INK,5,off=(-10,-14));cel(f,oval(s*330,-296,24,24),BR,BRS,INK,4)
        plate(f,[(s*205,-560),(s*395,-600),(s*410,-430),(s*225,-405)],'#74626a','#40324a')
    cel(f,rect(-420,-245,840,74,8),RD,RS,INK,7,off=(0,-24),hi='#ff8a6a',hioff=(0,9));text(f,'79',-330,-184,66,BRH,out=INK,ow=8);text(f,'79',330,-184,66,BRH,out=INK,ow=8);barbed(f,-420,-258,420,-258,12,6,6)
    # plow
    cel(f,poly([(-250,-172),(250,-172),(430,20),(0,70),(-430,20)]),'#3a1024','#1e0818',INK,7)
    for i in range(-6,7):a=(i*38,-172);b=(i*68,62-abs(i)*7.5);f.c.drawLine(*a,*b,ln(INK,30));f.c.drawLine(*a,*b,ln(RD if i<=1 else '#7e2430',20));f.c.drawLine(a[0]-5,a[1],b[0]-6,b[1],ln('#ff8a6a',4))
    cel(f,poly([(-440,8),(0,52),(440,8),(446,48),(0,100),(-446,48)]),ST,STS,INK,6,off=(0,-16),hi='#d4d9ee',hioff=(0,7))
    r=random.Random(8);[f.c.drawPath(blob([(a,b),(a+14,b+8),(a+9,b+46*q),(a-2,b+30*q)]),pt('#6e1030')) for a,b,q in((r.uniform(-330,330),r.uniform(-120,20),r.uniform(.5,1.3)) for _ in range(10))]
    # the lamp
    cel(f,oval(0,-640,112,112),BR,BRS,INK,8,off=(-14,-18),hi=BRH,hioff=(7,9));light(f,oval(0,-640,86,86),'#ffdf90');light(f,oval(0,-640,62,62),'#fffbe8')
    f.restore()
    if lit:
        X,Y=x,y-640*k
        for r_,c,a in((760*k,'#ffb050',.42),(400*k,'#ffd890',.60),(190*k,'#fff6dc',.75)):air(f,X,Y,r_,c,a,light=.35)
        for q,a in((f.c,.8),(f.e,.4)):[q.drawPath(poly([(X-L,Y+t),(X,Y-w),(X+L,Y+t),(X,Y+w)]),pt('#fff0c0',a*b)) for L,w,t,b in((620*k,7,0,.8),(330*k,14,0,.7))];q.drawPath(poly([(X,Y-430*k),(X-7,Y),(X,Y+430*k),(X+7,Y)]),pt('#fff0c0',a*.6))
def zed(f,x,y,k=1.,flip=1,pose=0,col='#0b0818',rim='#ffb347',reach=0):   # hunched silhouette, back-lit; feet at (x,y), about 640 units tall
    f.save();f.move(x,y,k)
    for q in(f.c,f.e):q.scale(flip,1)
    r=dict(rim=rim,rimoff=(7,-5)) if rim else {}
    leg=lambda a,b:blob([(a-42,-330),(a+38,-330),(b+34,-190),(b+52,-120,1),(b+26,-138,1),(b+22,-60),(b+24,-14),(b+70,6,1),(b-24,8,1),(b-14,-70),(b-20,-132,1),(b-44,-104,1),(b-36,-190)]);cel(f,leg(-32,-70),col,**r);cel(f,leg(30,48),col,**r)
    cel(f,blob([(-34,-520),(-90,-470),(-112,-330),(-120,-190),(-140,-130),(-112,-86),(-104,-128),(-88,-84),(-84,-140),(-66,-190),(-50,-330)]),col,**r)
    cel(f,blob([(-88,-430),(-70,-520),(-6,-560),(70,-548),(98,-500),(86,-400),(78,-290),(92,-250,1),(52,-268,1),(36,-240,1),(4,-272,1),(-30,-244,1),(-60,-280,1),(-74,-330)]),col,**r)
    a=[(70,-530),(150,-520+pose),(236,-560+pose-reach),(268,-590+pose-reach),(300,-584+pose-reach),(270,-562+pose-reach),(304,-548+pose-reach),(266,-538+pose-reach),(240,-520+pose-reach),(150,-468+pose),(66,-450)] if pose or reach else [(70,-520),(118,-440),(128,-300),(150,-220),(132,-176),(120,-214),(104,-172),(98,-226),(84,-310),(60,-440)]
    cel(f,blob(a),col,**r)
    cel(f,blob([(26,-545),(22,-590),(30,-628),(62,-652),(104,-646),(126,-618),(128,-596),(142,-580,1),(126,-574),(130,-558,1),(120,-552),(124,-528),(104,-514),(80,-520),(64,-536)]),col,**r)      # skull, slack jaw
    cel(f,poly([(118,-640),(96,-664),(90,-650),(70,-676),(62,-656),(36,-668),(38,-646),(8,-644),(22,-622),(0,-606),(18,-594),(4,-566),(30,-560),(40,-600),(70,-630)]),col,**r)      # matted hair
    light(f,oval(108,-600,6,4.5),'#ff4a3a');f.restore()
def rails(f,x,y0,y1,w0,w1,col='#ffcf90'):   # track in one-point perspective, near end lit by the lamp
    for i in range(15):t=(i/14)**2.2;y=y0+(y1-y0)*t;w=(w0+(w1-w0)*t)*.78;h=5+58*t;cel(f,poly([(x-w,y),(x+w,y),(x+w*1.03,y+h),(x-w*1.03,y+h)]),mix('#5a3040','#241428',t),mix('#3a1c30','#120a1c',t),off=(0,-h*.4))
    for s in(-1,1):f.c.drawPath(poly([(x+s*w0*.5-3,y0),(x+s*w0*.5+3,y0),(x+s*(w1*.52+34),y1),(x+s*(w1*.52-34),y1)]),pt('#2a1a34'));f.c.drawPath(poly([(x+s*w0*.5-2,y0),(x+s*w0*.5+2,y0),(x+s*(w1*.52+13),y1),(x+s*(w1*.52-15),y1)]),skia.Paint(Shader=lin(0,y0,0,y1,((0,col),(.45,'#c07a90'),(1,'#4a3a78'))),AntiAlias=True))
def shot1(f):
    grad(f,((0,'#070724'),(.22,'#1a1250'),(.40,'#4a1f78'),(.52,'#a8327e'),(.60,'#e0587a'),(.66,'#40184a'),(1,'#0a0618')))
    r=random.Random(5);[f.c.drawCircle(r.uniform(0,W),r.uniform(0,900),r.uniform(1.2,3.4),pt('#ffffff',r.uniform(.3,.9))) for _ in range(110)];moon(f,1110,235,78,'#e4dcff')
    ridge(f,1330,70,('#5c2a80','#2a1248'),4);pines(f,1640,15,560,('#38205e','#160c30'),6,var=.35)
    for i,(a,b,q) in enumerate(((560,640,190),(440,520,240),(700,470,260),(330,400,250),(820,330,300),(230,300,260),(960,220,280),(90,210,260))):air(f,a,b+230,q,('#c89ae0','#8a6ac0')[i%2],.42,.8);air(f,a-50,b+280,q*.6,'#ffd0b0',.30,.8)      # smoke, lit from below
    wash(f,poly([(-10,1620),(W+10,1620),(W+10,H+10),(-10,H+10)]),((0,'#3a1c46'),(.25,'#1c1030'),(1,'#080512')),0,1620,0,H)
    pines(f,1830,4,1350,('#1e1640','#08061a'),12,-190,330,.25);pines(f,1830,4,1350,('#1e1640','#08061a'),21,1010,1540,.25)
    air(f,660,1760,900,'#ff9a50',.5,.32);rails(f,660,1640,H+80,330,1700)
    loco_front(f,660,1735,.93)
    for a,b,q in((190,1650,230),(1130,1650,230),(90,1720,250),(1230,1710,260),(300,1740,170),(1010,1745,170)):air(f,a,b,q,'#ffd9c8',.5,.6);air(f,a,b+40,q*.8,'#b88ae0',.35,.6)
    zed(f,250,1850,.62,1,1,'#1a0f2c','#ffc070',30);zed(f,1085,1860,.62,-1,1,'#1a0f2c','#ffc070',10)
    zed(f,75,2300,1.12,1,1,reach=60,rim='#ff9a4a');zed(f,1255,2320,1.14,-1,0,rim='#ff9a4a')
    zed(f,330,2960,1.05,1,1,'#080512','#c04a90',20);zed(f,1000,2990,1.08,-1,1,'#080512','#c04a90',50);zed(f,660,3080,1.05,1,0,'#080512','#c04a90')
    title(f,'LAST TRAIN',W/2,560,230);caption(f,[['If','this','train','stops,'],['we','die.']],5)
def grid(f,c0='#0c0b2e',c1='#060518',g='#4a4ad0'):
    grad(f,((0,c1),(.35,c0),(.7,c0),(1,c1)))
    for i in range(0,W+1,66):f.c.drawLine(i,0,i,H,ln(g,2 if i%264 else 3.5,.22 if i%264 else .42))
    for j in range(0,H+1,66):f.c.drawLine(0,j,W,j,ln(g,2 if j%264 else 3.5,.22 if j%264 else .42))
def dash(f,x0,y0,x1,y1,col='#ff6ad0',a=.9):
    for q,b in((f.c,a),(f.e,a*.4)):p=ln(col,4,b);p.setPathEffect(skia.DashPathEffect.Make([18,16],0));q.drawLine(x0,y0,x1,y1,p)
def tag(f,s,sub,x,y,tx,ty,end='r',up=False,col='#5ff2ff',size=66):   # label whose rule spans both lines, so the leader never crosses its own words. up: rule above the text
    A=font('bold',size).measureText(s);B=font('semi',size*.66).measureText(sub);w=max(A,B);ry=y-size*.95 if up else y+size*.92;ex=x+w+8 if end=='r' else x-8
    for q,a in((f.c,1),(f.e,.7)):p=skia.Path();p.moveTo(x-8,ry);p.lineTo(x+w+8,ry);q.drawPath(p,ln(col,5,a));q.drawLine(ex,ry,tx,ty,ln(col,5,a));q.drawCircle(tx,ty,12,pt(col,a));q.drawCircle(tx,ty,25,ln(col,4,a))
    text(f,s,x,y,size,'#ffffff','l');text(f,sub,x,y+size*.70,size*.66,'#ffd98a','l',name='semi')
def header(f,s,y=430,size=84,col='#ffd98a'):w=text(f,s,W/2,y,size,col,glow=mix(col,'#000000',.6));[(q.drawLine(W/2-w/2,y+28,W/2+w/2,y+28,ln('#ff4fa0',5,a))) for q,a in((f.c,1),(f.e,.7))]
def shot3(f):
    grid(f);header(f,'HOW SHE KEEPS US ALIVE');X,Y,k=560,1500,.95
    for q in(-128,185,318):dash(f,X+q*k,830,X+q*k,1330)
    dash(f,X+440*k,1385,X+520*k,1480);dash(f,300,1590,300,1500)
    A=loco_side(f,X,Y,k,1.)
    tag(f,'BOILER','turns water into steam',90,540,A['boiler'][0]+30,A['boiler'][1]-70,'r')
    tag(f,'FIREBOX','burns coal at 2,000°F',75,1235,A['core'][0]-10,A['core'][1]-20,'r',True)
    tag(f,'PISTON','steam pushes the wheels',820,1150,A['cyl'][0],A['cyl'][1]-10,'l')
    tag(f,'PLOW','clears the track',905,1690,A['pilot'][0]+20,A['pilot'][1]+20,'r',True)
    tag(f,'TENDER','coal + water',590,1810,A['tender'][0]+20,A['tender'][1]+20,'l',True)
    caption(f,[['Fire.','Water.','Steam.']],0)
def gauge(f,x,y,r,v,col='#ff4a4a'):   # brass dial, needle at v (0..1), red low zone
    cel(f,oval(x,y,r,r),BR,BRS,INK,6,off=(-14,-18),hi=BRH,hioff=(7,9));cel(f,oval(x,y,r*.86,r*.86),'#17143a','#0d0a26',INK,5,off=(-10,-12));P=lambda t,q:(x+r*q*math.cos(math.pi*(.8+1.4*t)),y+r*q*math.sin(math.pi*(.8+1.4*t)))
    for q,a in((f.c,1),(f.e,.6)):
        p=skia.Path();p.addArc(skia.Rect.MakeLTRB(x-r*.68,y-r*.68,x+r*.68,y+r*.68),144,64);q.drawPath(p,ln(col,r*.11,a));p=skia.Path();p.addArc(skia.Rect.MakeLTRB(x-r*.68,y-r*.68,x+r*.68,y+r*.68),214,182);q.drawPath(p,ln('#3ad0d8',r*.05,a*.8))
    [f.c.drawLine(*P(i/10,.70),*P(i/10,.80),ln('#ffe9c0',6 if i%5==0 else 3)) for i in range(11)];text(f,'E',*(lambda p:(p[0],p[1]+r*.10))(P(0,.48)),r*.26,'#ff8a7a',out=None);text(f,'F',*(lambda p:(p[0],p[1]+r*.10))(P(1,.48)),r*.26,'#9fe8ea',out=None)
    a,b=P(v,.66),P(v+.5 if v<.5 else v-.5,.0);[(q.drawLine(x,y,*a,ln('#fff2d0',9,z))) for q,z in((f.c,1),(f.e,.8))];cel(f,oval(x,y,r*.12,r*.12),BR,BRS,INK,4)
def coal_scuttle(f,x,y,k=1.):
    f.save();f.move(x,y,k);p=skia.Path();p.addArc(skia.Rect.MakeLTRB(-118,-190,118,30),180,180);f.c.drawPath(p,ln(INK,18));f.c.drawPath(p,ln('#b9bed2',9))
    r=random.Random(3);[cel(f,poly([(a-s,b),(a-s*.3,b-s),(a+s*.8,b-s*.6),(a+s,b+s*.4),(a,b+s*.9)]),'#3a3358','#15102a',INK,4,off=(-7,-8),hi='#a79ed6',hioff=(4,4)) for a,b,s in((-40,-62,32),(28,-66,36),(-4,-88,28))]
    cel(f,poly([(-122,-58),(122,-58),(92,112),(-92,112)]),'#4a5a86','#262e58',INK,6,off=(-40,-8),hi='#8fa6dc',hioff=(10,0));cel(f,rect(-130,-70,260,26,10),'#6d80b4','#39446e',INK,5,off=(0,-9));f.restore()
def bottle(f,x,y,k=1.):
    f.save();f.move(x,y,k);b=blob([(-34,-130,1),(-36,-96),(-72,-52),(-74,20),(-70,104),(-56,116),(56,116),(70,104),(74,20),(72,-52),(36,-96),(34,-130,1)]);cel(f,b,'#2c5a86','#1c3a66',INK,6,off=(-16,-10))
    inside(f,b,lambda:(light(f,blob([(-90,66),(-40,58),(10,70),(60,60),(90,68),(90,140),(-90,140)]),'#4fd8ff',a=.9),f.c.drawPath(rect(-52,-40,14,130,7),pt('#c9f2ff',.75))));f.c.drawPath(b,ln(INK,6));cel(f,rect(-42,-164,84,40,8),RD,RS,INK,5,off=(-8,-8),hi='#ff8a6a',hioff=(4,4));f.restore()
def beans(f,x,y,k=1.):
    f.save();f.move(x,y,k);b=blob([(-86,-104,1),(-86,96,1),(-60,116),(0,124),(60,116),(86,96,1),(86,-104,1)]);cel(f,b,'#c9cede','#7a8098',INK,6,off=(-34,0),hi='#ffffff',hioff=(10,0));l=blob([(-86,-66,1),(0,-50),(86,-66,1),(86,70,1),(0,92),(-86,70,1)]);cel(f,l,'#d8452e','#8a2032',INK,4,off=(-34,0),hi='#ff9a6a',hioff=(10,0))
    cel(f,oval(0,-104,86,24),'#e4e8f4','#9aa0b8',INK,6,off=(-6,-6));text(f,'BEANS',0,34,58,'#fff2c0',ow=12);f.restore()
def shot5(f):
    grid(f,'#160a30','#07040f','#7a3ad0');air(f,660,1100,1100,'#ff2a4a',.20);header(f,'DAY 79',440,130,'#ff7a6a')
    for i,(n,s,v,o) in enumerate((('COAL','40 miles left',.13,coal_scuttle),('WATER','1/4 tank',.24,bottle),('FOOD','1 can of beans',.05,beans))):
        y=660+i*320;p=rect(80,y-140,1160,280,26);cel(f,p,'#1d1442','#120b2e','#ff4a5a',5,off=(0,-120));f.e.drawPath(p,ln('#ff4a5a',5,.55));o(f,235,y+10,.92);gauge(f,1070,y,118,v)
        text(f,n,410,y-2,112,'#ffffff','l');text(f,s,412,y+72,62,'#ff8a7a','l',glow='#7a2020')
        light(f,poly([(868,y-104),(898,y-50),(838,y-50)]),'#ffb030');text(f,'!',868,y-58,42,'#2a0f1a',out=None)
    y=1700
    for q,a in((f.c,1),(f.e,.4)):[q.drawLine(90,y+d,1230,y+d,ln('#9a8ad8',5,a)) for d in(-13,13)]
    [f.c.drawLine(105+i*40,y-24,105+i*40,y+24,ln('#6a5aa8',6)) for i in range(29)]
    air(f,190,y-20,260,'#ff2030',.75,.7,light=.6);[zed(f,75+i*44+(i%2)*8,y+22-(i%3)*7,.20+.02*(i%3),1,1 if i%2 else 0,'#2a0614','#ff4a4a',30) for i in range(7)]
    loco_side(f,1000,y-8,.24);air(f,1140,y-100,150,'#ffd890',.5,light=.3)
    for q,a in((f.c,1),(f.e,.7)):q.drawLine(410,y-78,770,y-78,ln('#5ff2ff',5,a));q.drawPath(poly([(400,y-78),(428,y-94),(428,y-62)]),pt('#5ff2ff',a));q.drawPath(poly([(782,y-78),(754,y-94),(754,y-62)]),pt('#5ff2ff',a))
    text(f,'3 miles behind us',592,y+98,66,'#ff8a7a',glow='#7a2020');caption(f,[['Coal','for','forty','miles.']],2)
if __name__=='__main__':
    for n in sys.argv[1:] or('1','3','5'):test(globals()['shot'+n],f'{HERE}/out/mock/{n}.jpg')
