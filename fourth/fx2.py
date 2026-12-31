exec(open(H+'/fxlib.py').read())
def snowstep(x,db,p=0):t=tt(.13);put(nz(.13,500,4500)*np.exp(-t*26)*(1+.6*np.sin(pi2*90*t)),x,db,'room',p)
def runs(a,z,db,r=.10):
    x=a
    while x<z:snowstep(x,db+U(-4,0),U(-.7,.7));x+=U(.5,1.3)*r
def flap(v,db,p=0):air(v,v+.24,db,90,900,.05,.16,1.6,p)
def ptc(v,db,p=0):d=U(.4,.7);t=tt(d);put(flt(np.tanh(2.5*np.sin(ph(1150*(1+.35*np.sin(np.pi*t/d)-.3*t/d))))+.4*nz(d,1500,6000),'band',[700,6500])*env(d,.03,.25),v,db,'hall',p)
surf(0,a0('snow')+2,-24);wind_(0,a0('snow'),-26);boom(.3,-11,2.4)
for i,k in enumerate((q('open','ninety'),q('open','one'),q('open','one',1))):ding(k,67+3*i,-18);thud(k,-13,.7,80,34)
a=a0('ice');v=q('ice','four');hit(v,-10);[crack(v+.5+j*.5,-20,U(-.6,.6)) for j in range(3)];v=q('ice','tyranno');tread(v-.3,v+.8,-13,.6,46);roar(v+.3,2.0,-12,54,0,.5);hit(q('ice','nineteen')-.2,-6)
a=a0('leaves');birds(a,q('leaves','now'),-29);wind_(a,b0('leaves'),-19);air(q('leaves','down')-.3,q('leaves','down')+2.2,-19,2500,9000,.6,1.4,2.2,.2);v=q('leaves','fly')
for j in range(16):flap(v-1.2+j*.26,-15,U(-.7,.7))
for j in range(8):ptc(v-.8+j*.42,-13-U(0,4),U(-.8,.8))
[shout(v+.2+j*.19,-20,U(-.8,.8)) for j in range(12)];hit(a0('fly')+.2,-7);hit(q('fly','four'),-7)
v=q('work','double')-.8
for j in range(12):thud(v+j*.15,-13,.25,180,80);clack(v+j*.15,-14,U(400,700),U(-.6,.6))
v=q('work','dig');
for j in range(7):metal(v+j*.27,.2,-19,1300,.01,.002,U(-.4,.4));clack(v+j*.27,-14,900);air(v+j*.27+.05,v+j*.27+.2,-20,300,2500,.02,.1,1.5)
a=a0('snow');wind_(a-.5,a0('nights'),-22);t=tt(3);v=q('snow','snows');[tine(84+k,v+i*.22,-21) for i,k in enumerate((0,3,7,12,10,7,3,0))]
a=a0('one');[crack(a-.6+j*.33,-14+U(-4,0),U(-.7,.7)) for j in range(9)];groan(q('one','boats')-.2,1.6,-14,72);ding(q('one','one'),62,-17)
a=a0('four');hit(a+.1,-8);runs(a+.2,b0('four')+.5,-17,.09);[rapt(q('four','raptors')+j*.36,-13,U(-.8,.8)) for j in range(8)]
a=a0('nights');z=a0('herd');fire_(a-.4,z,-17);[rapt(a+j*.31,-12-U(0,5),U(-.8,.8),560+U(0,200)) for j in range(16)];[shout(a+.2+j*.27,-18,U(-.8,.8)) for j in range(18)];x=a
while x<z-.3:thud(x,-13,.2,150,70);clack(x,-13,U(400,1400),U(-.6,.6));x+=U(.18,.4)
a=a0('herd');wind_(a,a0('run'),-23);tread(a+.6,q('herd','red')+1,-12,.21,58);[low(a+1+j*1.35,1.2,-13,120+30*(j%3),U(-.6,.6)) for j in range(5)];ding(q('herd','hay'),74,-19)
a=a0('lean');F_=q('lean','built')+.55
for j in range(5):thud(a+.75+j*1.42*.95,-6,1.1,74,30);groan(a+.8+j*1.35,1.1,-12,66+4*j,U(-.4,.4))
[low(a+1+j*1.2,.9,-15,140,U(-.6,.6)) for j in range(3)];groan(F_-.3,1.1,-7,58)
for j in range(34):clack(F_+j*.035+U(0,.03),-9-U(0,6),U(260,900),U(-.8,.8));thud(F_+j*.035,-14,.3,140,60)
hit(F_+.55,-3);boom(F_+.6,-5,3);air(F_+.3,F_+2.6,-11,90,2000,.2,1.8,1.4,.2)
a=a0('run');runs(a-.2,a0('hatch')+2.2,-21,.06);[shout(a+j*.3,-26,U(-.8,.8)) for j in range(16)];[rapt(a+1.2+j*.55,-22,-.6) for j in range(8)];wind_(a,a0('sleep'),-21);tread(a,a+1.6,-20,.25,56)
a=a0('hatch');crowd(a+1.5,a0('let'),-21);v=q('hatch','door');thud(v+.2,-9,.5,150,60);thud(v+.5,-9,.5,150,60);thud(v+.8,-9,.5,150,60)
v=a0('let');groan(v+.75,1.0,-14,110);lock(v+.6,-10,200);ding(v+.5,72,-15);ding(v+.62,79,-17);crowd(v+.4,a0('sleep')+.5,-20);lock(a0('sleep')-.1,-6,160);boom(a0('sleep')-.1,-11,1.5)
a=a0('sleep');hum_(a,b0('end'),-31,60);[purr(a+1.5+j*1.4,a+2.3+j*1.4,-31,U(-.5,.5)) for j in range(4)];[tine(72+k,a+2+j*.8,-25) for j,k in enumerate((0,4,7,12,7,4))]
a=a0('scratch');x=a-.3
while x<q('end','outside')-.3:
    for j in range(3):air(x+j*.09,x+j*.09+.07,-15+(4 if x>a0('end') else 0),900,5200,.01,.05,2,-.5)
    clack(x+.3,-24,900,-.5);x+=U(.42,.7)
hit(q('scratch','side'),-9);v=a0('end');rapt(v+.3,-12,-.4);rapt(v+1.6,-13,-.5);hit(v,-8);purr(v,v+3,-20,-.4)
v=q('end','outside');wind_(v-.5,D,-17);tread(v,q('end','nineteen')+.4,-9,.58,44);v=q('end','nineteen');[crack(v+.3+j*.4,-12-j,U(-.5,.5)) for j in range(5)];hit(v,-6);roar(D-2.25,2.2,-3,55,0,1.);boom(D-2.2,-7,2.4)
