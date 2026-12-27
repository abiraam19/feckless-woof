"""Painted places, the dead, and the train seen small."""
from cel import *
def zombie(f,x,y,h,seed=0,body='#1a1230',rim='#ff5a4a',eyes='#ff3b30',arms=True,flip=1,climb=False):   # hunched silhouette, feet at (x,y)
    r=random.Random(seed);k=h/400;L=r.uniform(-.10,.22);f.save();f.move(x,y,k);[q.scale(flip,1) for q in(f.c,f.e)];f.move(rot=L*(8 if climb else 30))
    hx,hy=48+r.uniform(-14,26),-362+r.uniform(-14,20);s=r.uniform(-16,16)
    leg=lambda a,b:blob([(-22+a,-190),(14+a,-190),(20+b,-95),(12+b*1.5,-12),(42+b*1.5,0,1),(-14+b*1.5,2,1),(-16+b*1.2,-90)])
    for p in(leg(-14,-34+s),leg(18,30+s)):cel(f,p,mix(body,'#000000',.25),line=None,rim=rim,rimoff=(4,-2))
    cel(f,blob([(-44,-180,1),(-52,-262),(-26,-326),(14,-338),(44,-318),(48,-250),(38,-176,1),(22,-196,1),(6,-172,1),(-16,-194,1)]),body,mix(body,'#000000',.45),rim=rim,rimoff=(5,-3))
    if climb:
        for x0,x1,y1,d in((-30,-58,-500,.15),(30,64,-448,0)):cel(f,blob([(x0-15,-300),(x1-20,(y1-300)/2),(x1-10,y1),(x1-24,y1-30,1),(x1-6,y1-20,1),(x1+2,y1-40,1),(x1+10,y1-18,1),(x1+24,y1-28,1),(x1+12,y1+8),(x1+16,(y1-300)/2),(x0+16,-280)]),mix(body,'#000000',d),rim=rim,rimoff=(4,-3))
    elif arms:
        for d,yy in((0,-300),(1,-284)):a=r.uniform(-50,40);cel(f,blob([(8,yy-16),(70,yy-8+a*.3),(138,yy+a-10),(172,yy+a-20,1),(166,yy+a-4,1),(184,yy+a+2,1),(164,yy+a+10,1),(172,yy+a+22,1),(132,yy+a+14),(62,yy+20+a*.3),(6,yy+22)]),mix(body,'#000000',.2*d),rim=rim,rimoff=(4,-3))
    cel(f,blob([(hx-34,hy+8),(hx-28,hy-34),(hx+4,hy-46),(hx+34,hy-26),(hx+36,hy+6),(hx+26,hy+34),(hx+4,hy+44),(hx-18,hy+32)]),body,mix(body,'#000000',.4),rim=rim,rimoff=(5,-3))
    for i in range(5):q=hx-34+i*9;l=r.uniform(26,62);cel(f,blob([(q,hy-34+abs(i-3)*3,1),(q+9,hy-38,1),(q+4-r.random()*9,hy-34+l,1)]),mix(body,'#000000',.35))
    cel(f,blob([(hx+14,hy+16,1),(hx+31,hy+14,1),(hx+27,hy+40),(hx+13,hy+42)]),'#05030c')
    light(f,oval(hx+16,hy-4,6,4.5),eyes);light(f,oval(hx+31,hy-3,4,4),eyes);f.restore()
def horde(f,x0,x1,y,n,h,seed=1,flip=1,**k):
    r=random.Random(seed)
    for i in range(n):zombie(f,x0+(x1-x0)*(i+r.random())/n,y+r.uniform(-.06,.10)*h,h*r.uniform(.84,1.12),seed*97+i,flip=flip,**k)
def smoke(f,x,y,n,dx,dy,r0,r1,col,lit,seed=1,a=.55):
    r=random.Random(seed)
    for i in range(n):u=i/n;R=r0+(r1-r0)*u;X=x+dx*u+r.uniform(-.25,.25)*R;Y=y+dy*u**.8+r.uniform(-.3,.3)*R;air(f,X,Y,R,col,a*(1-u*.8));air(f,X-R*.2,Y+R*.35,R*.6,lit,a*.55*(1-u))
def cloud(f,x,y,w,top,under,seed=1,n=26):
    r=random.Random(seed)
    for i in range(n):u=r.uniform(-1,1);R=w*.20*(1.15-abs(u))*r.uniform(.6,1.1);air(f,x+u*w*.5,y-R*.45*r.random(),R,top,.42,.62)
    for i in range(n//2):u=r.uniform(-1,1);air(f,x+u*w*.46,y+w*.05,w*.11*(1.1-abs(u)),under,.40,.40)
def smalltrain(f,x,y,k,fire='#ff9a3c',body='#1b1836',hi='#5a4f8c',cars=2):   # side view, engine facing right, rail level at y, x = front of engine
    f.save();f.move(x,y,k);ol='#0a0718'
    def wheel(q,r):cel(f,oval(q,-r,r,r),'#7a2a34','#4a1622',ol,3);cel(f,oval(q,-r,r*.35,r*.35),'#c9a050',None,ol,2)
    for i in range(cars):
        X=-430-190*(i+1)-10*i;cel(f,rect(X,-128,180,104,6),'#5c2636','#361426',ol,4,hi='#8a3c48');cel(f,rect(X-6,-140,192,16,6),'#2a2146',None,ol,4)
        for j in range(4):light(f,rect(X+16+j*40,-108,26,36,3),'#ffd27a')
        for q in(30,60,120,150):wheel(X+q,15)
    cel(f,poly([(-420,-110),(-300,-110),(-296,-24),(-424,-24)]),body,'#0d0b20',ol,4,hi=hi);cel(f,blob([(-414,-110,1),(-390,-134),(-350,-128),(-320,-138),(-304,-110,1)]),'#15101f','#07050d',ol,3)
    for q in(-400,-370,-340,-315):wheel(q,15)
    cel(f,rect(-286,-172,86,146,4),body,'#0d0b20',ol,4,hi=hi);cel(f,poly([(-298,-172),(-188,-172),(-196,-188),(-290,-188)]),'#3a2c5c',None,ol,4);light(f,rect(-270,-152,52,48,4),fire)
    cel(f,rect(-204,-124,176,72,20),body,'#0d0b20',ol,4,off=(0,-24),hi=hi,hioff=(0,14));cel(f,rect(-36,-130,34,84,8),'#2a2450','#15122c',ol,4)
    for q in(-170,-120,-74):cel(f,rect(q,-126,7,76),'#c9a050','#7c5a28')
    cel(f,poly([(-46,-128),(-20,-128),(-12,-186),(-54,-186)]),body,'#0d0b20',ol,4,hi=hi);cel(f,blob([(-128,-122,1),(-126,-150),(-108,-160),(-90,-150),(-88,-122,1)]),'#c9a050','#7c5a28',ol,3)
    for q in(-262,-204,-146):wheel(q,30)
    wheel(-60,17);cel(f,rect(-270,-36,180,9,4),'#b8b4c8','#6a6680',ol,2);cel(f,poly([(-8,-50),(8,-46),(44,-4),(-8,-4)]),'#a03038','#5c1822',ol,4);light(f,oval(6,-108,13,16),'#fff0c0');f.restore();return x+6*k,y-108*k
def stars(f,n,y1,seed=4):
    r=random.Random(seed)
    for _ in range(n):x,y,s=r.random()*W,r.random()**1.5*y1,r.choice((1.5,2,2,3,4));f.c.drawCircle(x,y,s,pt('#fff2dc',r.uniform(.35,1)));f.e.drawCircle(x,y,s,pt('#fff2dc',.5))
def trestle(f,y,x0,x1,ybot,cols,step=150,seed=2):    # timber trestle: bents, sway braces, deck at y
    bk=pt('#000000')
    def beam_(a,b,c,d,w,col):p=poly([(a-w/2,b),(a+w/2,b),(c+w/2,d),(c-w/2,d)]) if abs(d-b)>abs(c-a)*.4 else poly([(a,b-w/2),(c,d-w/2),(c,d+w/2),(a,b+w/2)]);wash(f,p,((0,cols[0]),(1,cols[1])),0,y,0,ybot);f.c.drawPath(p,ln('#120a20',2.5))
    n=int((x1-x0)/step)
    for i in range(n+1):
        x=x0+i*step
        for d in(-1,1):beam_(x+d*16,y,x+d*46,ybot,15,cols[0])
        beam_(x,y,x,ybot,13,cols[0]);lv=y+30;j=0
        while lv<ybot-60:beam_(x-30,lv,x+30,lv,14,cols[0]);(beam_(x,lv,x+step,lv+200,9,cols[0]),beam_(x+step,lv,x,lv+200,9,cols[0]),beam_(x,lv,x+step,lv,10,cols[0])) if i<n else None;lv+=200
    wash(f,rect(x0-60,y-10,x1-x0+120,30),((0,mix(cols[0],'#ffb070',.35)),(1,cols[0])),0,y-10,0,y+20)
def bridge(f):     # shot 4
    grad(f,((0,'#1a1246'),(.20,'#5a2a7a'),(.36,'#d2507a'),(.47,'#ff9a62'),(.55,'#ffd79a'),(1,'#ffd79a')));stars(f,60,500)
    air(f,980,1330,520,'#fff0c0',.8,light=.5);f.c.drawCircle(980,1330,120,pt('#fff6d8'));f.e.drawCircle(980,1330,120,pt('#ffd890',.7))
    cloud(f,300,640,760,'#7a4a92','#ff8a7a',2);cloud(f,1020,860,900,'#a0588e','#ffb27a',5);cloud(f,240,1040,620,'#c06a86','#ffd09a',8)
    ridge(f,1330,90,('#c4688e','#e89a92'),3);air(f,500,1520,700,'#ffc9a0',.5,.3);ridge(f,1480,110,('#8a4684','#c26a84'),7);air(f,800,1700,800,'#f0a090',.45,.28);ridge(f,1650,130,('#5a3074','#8a4a7c'),12);air(f,300,1890,800,'#d8808a',.45,.25)
    pines(f,2080,22,330,('#4a2868','#6a3a70'),5);air(f,700,2130,900,'#c07088',.5,.22);wash(f,rect(-10,2060,W+20,900),((0,'#6a3a70'),(.5,'#2c1a4a'),(1,'#0c081c')),0,2060,0,2868);pines(f,2380,17,470,('#33205a','#472a62'),8)
    trestle(f,1390,-40,1360,2560,('#4a2440','#25142e'));smoke(f,1010,1140,46,-1150,-430,50,250,'#3a2456','#ffa884',4,.95)
    X=smalltrain(f,1060,1382,1.22,body='#2a1f4a',hi='#ff9a6a');beam(f,*X,1500,1230,1500,1440,'#fff0b0',.6)
    for i,(x,y,h,fl) in enumerate(((300,1690,235,1),(700,1770,250,-1),(1060,1700,240,-1),(500,1880,250,1),(905,1890,240,1),(160,2330,300,1),(420,2430,310,-1),(740,2350,300,1),(1000,2450,320,-1),(1230,2330,300,-1))):zombie(f,x,y,h,i+40,body='#1c0f28',rim='#ff8a5a',flip=fl,climb=True)
    pines(f,2920,12,520,('#1c1236','#0a0718'),21);air(f,660,2900,900,'#120a26',.7,.3)
    caption(f,[['Halfway','across,'],['something','was','climbing.']],4)
def tower(f):      # shot 6
    grad(f,((0,'#050418'),(.3,'#111044'),(.55,'#33246e'),(.68,'#7a3a86'),(.76,'#c8587e')));stars(f,220,1500,9)
    tx,ty=850,760
    for a,b,c,d,al in((-900,420,-900,900,.75),(2300,-60,2300,330,.55)):beam(f,tx,ty,a,b,c,d,'#fff2b8',al)
    cloud(f,250,1240,900,'#33286a','#a04a86',4);cloud(f,1150,1420,800,'#3c2c70','#c05a86',6);ridge(f,1700,120,('#33246a','#4a2c70'),4);air(f,600,1900,900,'#8a4a8a',.4,.25);pines(f,2080,20,380,('#1f1a50','#2a1c50'),6)
    st='#201844';dk='#120d2c';L=lambda a,b,c,d,w:(wash(f,poly([(a-w,b),(a+w,b),(c+w,d),(c-w,d)]),((0,st),(1,dk)),0,900,0,2100),f.c.drawPath(poly([(a+w-3,b),(a+w,b),(c+w,d),(c+w-3,d)]),pt('#8a7ad0',.8)))
    for s in(-1,1):L(tx+s*78,930,tx+s*190,2140,11);L(tx+s*40,930,tx+s*80,2140,7)
    for i in range(6):y=960+i*195;u=(y-930)/1210;v=(y+195-930)/1210;a,b=78+112*u,78+112*v;[f.c.drawLine(tx-q*a,y,tx+q*b,y+195,ln(st,9)) for q in(-1,1)];f.c.drawLine(tx-a,y,tx+a,y,ln(st,12));f.c.drawLine(tx-a,y-5,tx+a,y-5,ln('#6a5cb0',2.5))
    air(f,tx,ty+20,460,'#ffe9a0',.75,light=.6);cel(f,rect(tx-122,900,244,34,4),'#3a2c68','#1c1440','#0a0718',5);cel(f,rect(tx-98,742,196,160,4),'#4a3678','#241a4c','#0a0718',5,off=(-30,0));light(f,rect(tx-84,762,168,96,4),'#fff0b0')
    for q in(-42,0,42):f.c.drawLine(tx+q,762,tx+q,858,ln('#2a1c50',7));f.e.drawLine(tx+q,762,tx+q,858,ln('#000000',7))
    cel(f,poly([(tx-138,744),(tx,640),(tx+138,744)]),'#5a2c5e','#30163a','#0a0718',5,rim='#ff9ad0');light(f,oval(tx,ty+46,44,44),'#ffffff')
    s='#1a1030';cel(f,blob([(tx-14,858,1),(tx-24,822),(tx-12,794),(tx+10,792),(tx+22,818),(tx+14,858,1)]),s);cel(f,oval(tx,778,17,20),s);cel(f,blob([(tx+10,804),(tx+42,776),(tx+52,744),(tx+60,750),(tx+50,788),(tx+18,824)]),s)   # someone waving
    for i,(x,y) in enumerate(((-110,1500),(96,1330),(-60,1190),(140,1690))):zombie(f,tx+x,y,190,i+60,body='#140d2a',rim='#ffb0a0',flip=1 if x<0 else -1,climb=True)
    pines(f,2330,14,400,('#141040','#0c0a26'),11);wash(f,rect(-10,2270,W+20,700),((0,'#2a1f58'),(.35,'#14103a'),(1,'#060414')),0,2270,0,2868);horde(f,560,1330,2420,11,330,3,body='#140d2a',rim='#d8509a',flip=-1)
    X=smalltrain(f,540,2560,1.45,body='#1c1940',hi='#6a5cb8',cars=1);beam(f,*X,1400,2180,1400,2560,'#ffe9a0',.6);smoke(f,470,2290,22,-420,-190,34,130,'#3a2f74','#a86aa8',3,.6);[f.c.drawLine(-10,2564+q,W+10,2564+q,ln('#8a7ad0' if q==0 else '#2a2058',6)) for q in(0,11)];[wash(f,rect(x*70-20,2580,44,14,3),((0,'#3a2c68'),(1,'#1a1238')),0,2580,0,2594) for x in range(20)];pines(f,2990,9,330,('#0c0a26','#04030c'),31)
    text(f,'S',330,560,120,'#5ff2ff',glow='#5ff2ff');text(f,'O',420,560,120,'#5ff2ff',glow='#5ff2ff');text(f,'S',510,560,120,'#5ff2ff',glow='#5ff2ff');[light(f,rect(x,600,w,12,6),'#5ff2ff') for x,w in((296,12),(318,12),(340,12),(376,26),(408,26),(440,26),(482,12),(504,12),(526,12))]
    caption(f,[['A','tower.','And','on','it,'],['a','light.']],6,y=1960)
def ending(f):     # shot 10
    grad(f,((0,'#10103a'),(.22,'#3a2a78'),(.40,'#a04a8e'),(.52,'#f07a70'),(.60,'#ffc27a')));stars(f,90,700,3);cloud(f,980,560,900,'#5a3c8a','#ff8a8a',3);cloud(f,250,900,800,'#8a4a90','#ffb080',9)
    ridge(f,1430,130,('#7a3f86','#d07a86'),15);air(f,660,1640,900,'#ffb090',.5,.25);ridge(f,1600,120,('#4a2a70','#8a4a80'),18);vx,vy=640,1640
    wash(f,rect(-10,vy-10 if 0 else 1630,W+20,1300),((0,'#5a3670'),(1,'#0a0718')),0,1630,0,2700)
    for s,sd in((-1,3),(1,8)):
        r=random.Random(sd)
        for i in range(11):u=(i/10)**1.7;x=vx+s*(110+u*640);y=vy+20+u*900;f.save();pines(f,y,1,260+u*1150,(mix('#4a2a6a','#120c2c',u),mix('#5a3270','#080616',u)),sd*10+i,x-40,x+40,.1);f.restore()
    wash(f,poly([(vx-40,vy),(vx+40,vy),(1500,2900),(-220,2900)]),((0,'#5a3670'),(1,'#100a24')),0,vy,0,2700)
    for i in range(20):u=(i/19)**2.1;y=vy+12+u*1250;w=34+u*760;wash(f,rect(vx-w/2,y,w,5+u*46,4),((0,'#6a4468'),(1,'#2a1836')),0,y,0,y+50)
    for s in(-1,1):p=poly([(vx+s*9,vy),(vx+s*12,vy),(vx+s*300,2900),(vx+s*262,2900)]);wash(f,p,((0,'#ffd0a0'),(1,'#6a5a90')),0,vy,0,2900);f.c.drawPath(p,ln('#1a1030',3))
    horde(f,vx-250,vx+250,1850,9,170,5,body='#22123a',rim='#ff8a6a');smoke(f,vx,vy-100,24,150,-620,40,190,'#4a2c5c','#ff9a80',6,.6)
    air(f,vx,vy-30,420,'#ff5a4a',.75,light=.7);cel(f,rect(vx-62,vy-112,124,120,40),'#140c22','#08050f',None,rim='#ff6a5a');light(f,oval(vx,vy-52,36,36),'#ffe0d0');light(f,oval(vx,vy-52,20,20),'#ffffff');[light(f,oval(vx+q,vy-6,7,7),'#ff4a3a') for q in(-44,44)]
    text(f,'BEHIND US',vx,1260,110,'#ffffff',out='#7a1420',glow='#ff3a30');caption(f,[['Then','I','heard'],['another','whistle.']],4,y=2010)
if __name__=='__main__':
    for n,fn in((4,bridge),(6,tower),(10,ending)):
        if len(sys.argv)<2 or str(n) in sys.argv[1:]:test(fn,f'{HERE}/out/mock/{n}.jpg')
