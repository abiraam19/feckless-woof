q=lambda i,*a:w('e'+EP+'_'+i,*a);a0=lambda i:LN['e'+EP+'_'+i]['a'];b0=lambda i:LN['e'+EP+'_'+i]['b'];CAM=json.load(open(H+f'/out/cam{EP}.json'));C_A=np.array(CAM)
# the camera: air that follows every dive and climb
nf=len(CAM);dz=np.abs(np.gradient(C_A[:,3]))*30;pn_=np.hypot(np.gradient(C_A[:,0]),np.gradient(C_A[:,2]))*30/np.exp(C_A[:,3]);k_=np.clip(dz/2.0+pn_/3.0,0,1.2);k_=uniform_filter1d(k_,7);up=np.interp(np.arange(N)/SR,np.arange(nf)/30,k_);nn=rg.normal(size=N);wb=flt(nn,'band',[90,650])*1.1*up**1.4+flt(rg.normal(size=N),'band',[700,5000])*.40*up**1.9;put(np.stack([wb,np.roll(wb,500)],1),0,-14,'dry')
def roar(v,d,db,f=62,p=0,hi=1.):                      # a big animal: growl under a torn, rising and falling cry
    t=tt(d);c=1+.55*np.sin(np.pi*np.minimum(1,t/d*1.25))-.35*(t/d);y=np.zeros(len(t))
    for m,g in((1,1),(1.51,.7),(2.02,.6),(2.97,.45),(4.1,.3)):y+=g*np.sin(ph(f*m*c*(1+.03*np.sin(pi2*7*t+m))))
    r=nz(d,120,900)*(.6+.4*np.sin(ph(f*.5*c)));y=np.tanh(2.6*y*(1+.7*np.sin(ph(np.full(len(t),31.)*c)))+1.6*r);y=flt(y,'band',[45,1500])+.55*hi*flt(np.tanh(3*np.sin(ph(f*8.2*c))*nz(d,300,3500)),'band',[600,4200]);put(y*env(d,.10,d*.45),v,db,'hall',p)
def rapt(v,db,p=0,f=620):                              # raptor: bark, click, shriek
    d=U(.28,.6);t=tt(d);c=1+.5*np.sin(np.pi*t/d);y=np.tanh(3*np.sin(ph(f*c))*(1+.8*np.sin(pi2*U(55,85)*t)))+.35*nz(d,900,5200);put(flt(y,'band',[350,4800])*env(d,.02,.15),v,db,'hall',p)
def purr(a,z,db,p=0):d=z-a;t=tt(d);put(flt(np.sign(np.sin(pi2*24*t))*nz(d,90,700),'band',[80,900])*env(d,.2,.3),a,db,'room',p)
def low(v,d,db,f=95,p=0):t=tt(d);y=np.sin(ph(f*(1+.18*np.sin(np.pi*t/d))))+.5*np.sin(ph(2.01*f*(1+.18*np.sin(np.pi*t/d))))+.2*nz(d,100,500);put(np.tanh(1.5*y)*env(d,.25,.5),v,db,'hall',p)
def tread(a,z,db,g=.62,f=52):
    x=a;s=1
    while x<z:thud(x,db,.55,f*1.6,f*.55);clack(x+.02,db-13,220,.25*s);s=-s;x+=g
def rain_(a,z,db):d=z-a;put(st(lambda:nz(d,900,9000)+.4*nz(d,200,900))*env(d,min(1.6,d/3),min(1.6,d/3))[:,None],a,db,'dry')
def thunder(v,db,d=4.2):air(v,v+.12,db+3,900,9000,.004,.09,1.5,.1);boom(v+.03,db+4,3);t=tt(d);y=st(lambda:np.tanh(2*nz(d,24,160)*(.4+.9*uniform_filter1d(wob(d,0,1,5),4000))));put(y*(np.exp(-t*.9)*np.minimum(1,t/.05))[:,None],v+.05,db+1,'dry')
def surf(a,z,db):d=z-a;t=tt(d);put(st(lambda:nz(d,120,1600)*(.35+.65*np.sin(np.pi*((t+U(0,3))%5.4)/5.4)**2))*env(d,min(.8,d/3),min(.8,d/3))[:,None],a,db,'dry')
def birds(a,z,db):
    x=a
    while x<z:
        f=U(2100,3700);p=U(-.8,.8)
        for j in range(int(U(2,5))):t=tt(.09);put(np.sin(ph(f*(1+.25*np.sin(np.pi*t/.09))))*env(.09,.01,.04),x+j*.12,db,'hall',p)
        x+=U(.4,1.1)
def crowd(a,z,db):d=z-a;put(st(lambda:nz(d,260,1300)*(.5+.5*uniform_filter1d(wob(d,0,1,6),3000)))*env(d,min(.4,d/3),min(.5,d/3))[:,None],a,db,'room')
def shout(x,db,p=0):d=U(.25,.55);t=tt(d);f=U(190,360);y=np.sign(np.sin(ph(f*(1.15-.3*t/d))))*.5;y=flt(y,'band',[500,1200])+.6*flt(y,'band',[1600,2700]);put(y*env(d,.03,.15),x,db,'hall',p)
def hum_(a,z,db,f=100):d=z-a;t=tt(d);put((np.sin(pi2*f*t)+.5*np.sin(pi2*2*f*t)+.3*np.sin(pi2*3*f*t)+.15*np.sin(pi2*7*f*t))*(1+.12*np.sin(pi2*3.1*t))*env(d,min(.5,d/3),min(.12,d/3)),a,db,'dry')
def wind_(a,z,db):d=z-a;put(st(lambda:nz(d,180,1200)*(.45+.55*uniform_filter1d(wob(d,0,1,1.1),15000)))*env(d,min(1,d/3),min(1,d/3))[:,None],a,db,'dry')
def fire_(a,z,db):
    air(a,z,db-6,120,800,.3,.3,1.2,.3);x=a
    while x<z:clack(x,db+U(-7,0),U(1400,3600),U(-.4,.4));x+=rg.exponential(.08)+.02
def splash_(at,d,db,p=0):t=tt(d);put(nz(d,350,7000)*np.minimum(1,t/.04)*np.exp(-t*3.2/d)*(1+.35*np.sin(pi2*9*t)),at,db,'hall',p)
def crack(v,db,p=0):clack(v,db,U(1800,3200),p);t=tt(.5);put(np.sin(ph(U(700,1500)*np.exp(-t*7)+90))*np.exp(-t*8),v,db-4,'hall',p);thud(v,db-5,.5,120,40)
def step_(x,db,p=0):thud(x,db,.12,150,80);clack(x,db-2,U(300,600),p)
def hit(v,db=-7):thud(v,db,1.6,64,24);clack(v,db-4,420)
