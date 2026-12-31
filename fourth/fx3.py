exec(open(H+'/fxlib.py').read())
def snowstep(x,db,p=0):t=tt(.13);put(nz(.13,500,4500)*np.exp(-t*26)*(1+.6*np.sin(pi2*90*t)),x,db,'room',p)
def runs(a,z,db,r=.10):
    x=a
    while x<z:snowstep(x,db+U(-4,0),U(-.7,.7));x+=U(.5,1.3)*r
wind_(0,a0('spring')+.6,-22);v=q('open','takes');purr(.2,v,-20);tread(v+.1,b0('open')+1,-5,.62,42);[crack(v+.3+j*.45,-12-j,U(-.5,.5)) for j in range(6)];boom(.3,-10,2.4)
a=a0('below');v=q('below','breaks');x=a
while x<v:air(x,x+.07,-14,900,5200,.01,.05,2,-.5);x+=.13
hit(v,-3);[clack(v+j*.05,-9-U(0,6),U(200,900),U(-.7,.7)) for j in range(20)];air(v,v+1.5,-13,100,1800,.05,1.2,1.4,-.3);[rapt(v+.3+j*.33,-9-U(0,4),U(-.7,.4)) for j in range(9)]
a=a0('doors');v=q('doors','nine')
x=a+.4
while x<v:thud(x,-7,.7,110,46);metal(x,.6,-15,260,.02,.005,-.2);x+=U(.5,.9)
[shout(a+j*.45,-21,U(-.2,.8)) for j in range(9)];metal(v,1.6,-6,190,.02,.003);thud(v+.35,-3,1.5,80,28);[rapt(v+.4+j*.4,-13,-.3) for j in range(5)]
a=a0('plan');hum_(a,b0('plan'),-30,60);crowd(a,b0('plan'),-28);v=q('plan','dynamite');hit(v,-8);ding(v,74,-15);ding(q('plan','red'),70,-17);clack(q('plan','weak'),-14,500);ding(q('plan','gold'),79,-17)
a=a0('agree');hit(a+.2,-10);v=q('agree','night');bell2=lambda x:put(sum(g*np.sin(pi2*330*m*tt(2.4))*np.exp(-tt(2.4)*k) for m,g,k in((1,1,1.6),(2.76,.5,3),(5.4,.2,7))),x,-13,'hall');bell2(v);bell2(v+.9)
a=a0('out');lock(a-.3,-7,170);wind_(a-.3,a0('boom'),-21);runs(a+.4,q('drill','one')+.4,-17,.06);[shout(a+.6+j*.5,-21,U(-.8,.8)) for j in range(9)];air(q('out','sleds')-.2,q('out','sleds')+1.7,-15,400,2600,.4,.6,1.6,.1)
a=a0('drill');x=a+.4
while x<q('close','last')+2.4:
    d=U(.3,.5);t=tt(d);put(flt(np.sign(np.sin(pi2*38*t))*nz(d,500,5000),'band',[300,5000])*env(d,.05,.1),x,-17-U(0,4),'room',U(-.7,.7));x+=U(.12,.3)
ding(q('drill','one'),72,-17);ding(q('drill','stick'),76,-17)
a=a0('close');tread(a+.2,a0('lamp')+2.6,-6,.62,42);roar(a+1.0,1.9,-4,54,0,1.);hit(q('close','last'),-7)
a=a0('lamp');v=q('lamp','lights');clack(v,-12,1600);fire_(v+.1,a0('time'),-22)
x=q('lamp','swing');k=0
while x<b0('lamp'):metal(x,.5,-19,720,.02,.004,.5*(-1)**k);tine(79+(k%2)*5,x,-21);x+=1.21;k+=1
v=q('lamp','stops');thud(v+.1,-5,1.2,60,24);purr(v+.2,b0('lamp')+.3,-13);low(q('lamp','turns')+.2,1.6,-13,70)
a=a0('time');x=a
while x<a0('boom')-.1:clack(x,-13,2100,.2);clack(x+.13,-17,1600,-.2);x+=.27
air(a+1,a0('boom'),-14,2500,9000,1.2,.05,2.4,0);riser(a+.8,a0('boom')-.02,-11);[shout(q('time','need')+.3+j*.2,-19,U(-.8,.8)) for j in range(9)];runs(q('time','need')+.3,a0('boom')+1,-14,.05)
v=a0('boom')+.02
for j in range(13):thud(v+j*.045,-7-j*.3,1.4,92-j*2,26);air(v+j*.045,v+j*.045+1.2,-15-j*.4,120,3000,.01,1.0,1.3,.7*(-1)**j)
boom(v,-4,4);thunder(v+.05,-10,4.5);[crack(v+.5+j*.17,-13-j*.4,U(-.8,.8)) for j in range(20)];[splash_(v+.9+j*.14,1.2,-18-U(0,4),U(-.8,.8)) for j in range(22)];roar(q('boom','thirty')-.5,2.8,-9,56,0,1.);[hit(q('boom',k),-9) for k in('ten','thirty','hundred')];[shout(v+1.4+j*.2,-20,U(-.8,.8)) for j in range(12)]
a=a0('flood');air(a-.2,a0('turn')+.4,-13,90,3000,.6,1.2,1.2,-.2);[splash_(a+.3+j*.2,.9,-12-U(0,4),U(-.6,.6)) for j in range(20)];[rapt(q('flood','raptors')+j*.4,-15,-.2) for j in range(4)];v=q('flood','holds');thud(v,-3,1.6,70,26);metal(v,1.8,-9,150,.02,.004);groan(v+.2,1.4,-12,60)
a=a0('turn');surf(a-.3,a0('spring')+1,-20);purr(a+.3,q('turn','then'),-18);v=q('turn','turns');low(v-.3,1.5,-14,66);tread(v,a0('spring')-.2,-9,.72,44)
a=a0('spring');birds(a,a0('end')+1,-26);surf(a,D,-24);[crack(a+j*.3,-21,U(-.6,.6)) for j in range(5)];v=q('spring','fence');hum_(v-.1,v+2.6,-17);zap(v,.3,-20);ding(v,79,-17);tread(a+.5,b0('spring'),-21,.4,58)
a=a0('count');hit(q('count','two'),-9);[ding(q('count','two')+.1*j,67+(0,3,7,12)[j],-18) for j in range(4)];crowd(q('count','two')-.5,b0('after')+.4,-24)
a=a0('after');bell2(a+.1);lock(q('after','blue'),-13,240);v=q('after','gold');[clack(v+j*.09,-17,1100-j*40,.3) for j in range(12)];ding(v,81,-17)
a=a0('end');wind_(a,D,-23);hum_(a,D,-27);v=q('end','beach');tread(q('end','fourth')-.1,q('end','waiting')-.4,-8,.68,44);purr(q('end','waiting')-.6,D-.6,-14);boom(D-2.0,-7,2.6)
