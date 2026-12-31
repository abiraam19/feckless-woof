exec(open(H+'/fxlib.py').read())
surf(0,a0('fence')+1,-25);birds(0,a0('dinos'),-32);boom(.3,-11,2.6);v=q('open','fourth');hit(v,-9)
hum_(a0('fence')-.4,a0('dinos')+.4,-24);zap(a0('fence')+.4,.25,-24);zap(a0('fence')+1.3,.18,-25);roar(b0('fence')-.5,1.6,-22,58,.4,.5)
v=q('dinos','brach');low(v+.5,2.0,-13,82,-.4);low(v+2.2,1.6,-18,104,.4);tread(v,q('dinos','trice'),-19,.8,44);birds(v,q('dinos','trice'),-31);v=q('dinos','trice');tread(v,v+2.4,-17,.27,64);low(v+.6,.9,-17,150,.4);low(v+1.6,.8,-19,170,-.4)
v=q('dinos','one');tread(v-.5,v+.7,-10,.55,46);roar(v+.28,2.7,-4,56,0,1.);thud(v+.3,-9,1.4,60,26);tread(q('dinos','forty'),q('dinos','forty')+1.8,-15,.7,46)
a=a0('red');crowd(a+.3,b0('red'),-29);v=q('red','wall');hit(v,-11)
for j in range(10):thud(v+j*.13,-15,.2,190,90);clack(v+j*.13,-16,480+j*20,U(-.6,.6))
v=q('red','twenty');ding(v,72,-17)
v=q('blue','forty');air(v-.8,v+.4,-10,60,700,.3,.7,1.3,0);thud(v+.1,-7,1.6,58,24);groan(v-.4,1.2,-15,54);crowd(v,b0('blue'),-25);hum_(v,b0('blue')+.2,-31,60)
for j,k in enumerate(('beds','water','food')):ding(q('blue',k),67+j*5,-18);clack(q('blue',k),-12,500+j*200)
a=a0('gold');birds(a-.2,b0('gold')+1,-26);wind_(a,b0('gold'),-27);v=q('gold','rope')
for j in range(7):metal(v+j*.17,.25,-27,300,.03,.01,U(-.5,.5));clack(v+j*.17,-20,300)
ding(q('gold','sixty'),79,-17)
a=a0('peace');hum_(q('peace','fence')-.4,q('peace','sea')+.3,-20);surf(q('peace','sea')-.5,a0('storm')+2,-21)
a=a0('storm');rain_(a+.6,q('gate','sunrise')+.5,-22);wind_(a,a0('swim'),-23);thunder(a+1.7,-15,3.5);hum_(a+1.5,q('bolt','humming')+.25,-19)
v=q('bolt','lightning');thunder(v,-3,4.6);zap(v,.5,-10);zap(v+.3,.3,-14);v=q('bolt','humming')+.25;t=tt(1.3);put((np.sin(ph(100*np.exp(-t*1.6)))+.5*np.sin(ph(200*np.exp(-t*1.6))))*env(1.3,.02,.6),v,-14,'dry');thud(v+.9,-9,1.8,52,22)
v=q('dark','something');purr(v,q('claw','tonight'),-18,.2);rapt(v+1.45,-13,.1,560);rapt(v+2.6,-20,-.5,700)
a=a0('claw')
for j in range(6):metal(a+.3+j*.62,.5,-19,900+60*j,.02,.004,U(-.5,.5));clack(a+.3+j*.62,-16,1500)
thunder(a+2.4,-16,3);v=q('claw','tonight');groan(v+.2,1.6,-11,95);metal(v+.9,1.6,-11,340,.02,.003);hit(v+1.5,-8)
for j in range(5):rapt(v+.6+j*.35,-16,U(-.7,.7),600+j*30)
v=a0('swim');surf(v-.5,a0('gate')+1,-20);x=v+.4
while x<q('swim','everyone',1)+1.2:splash_(x,.6,-18+U(-3,1),U(-.6,.6));x+=U(.16,.3)
v=q('swim','everyone',1);hit(v,-6);riser(v-1.2,v,-18);[rapt(v+.5+j*.3,-17,U(-.7,.7)) for j in range(3)]
a=a0('gate');x=a
while x<q('gate','until'):step_(x,-20,U(-.5,.5));x+=.11
purr(a,q('gate','until')+1,-21,-.3);v=q('gate','until');[rapt(v+.9+j*.33,-10-U(0,5),U(-.8,.8),560+U(0,200)) for j in range(9)];[shout(v+1.5+j*.17,-20,U(-.8,.8)) for j in range(12)];hit(v+1.1,-7);v=q('gate','nine');hit(v,-6);ding(v,62,-15)
a=a0('warn');v=a;air(v,v+1.6,-11,90,2400,.05,1.2,1.6,.3);fire_(v,q('warn','blue')+.3,-16);bell_=lambda x,db,f=440:put(sum(g*np.sin(pi2*f*m*tt(1.8))*np.exp(-tt(1.8)*k) for m,g,k in((1,1,2.2),(2.76,.5,4),(5.4,.25,8))),x,db,'hall');[bell_(v+.2+j*.42,-17) for j in range(9)]
v=q('warn','hatch');groan(q('warn','blue')+.1,.7,-15,130);lock(v+.1,-5,170);boom(v+.1,-9,1.6);v=q('warn','pulls');[clack(v+j*.09,-17,700+j*40,.3) for j in range(12)]
a=a0('gap');tread(a+.3,b0('gap'),-13,.34,58);low(a+1,1.2,-15,140,-.5);low(a+2.4,1.4,-16,98,.5);v=q('gap','last');tread(v-.3,a0('beach')+1.2,-7,.62,44);roar(v+1.2,1.5,-16,50,.2,.3);birds(a,v,-31)
a=a0('beach');surf(a-1,a0('end')+1,-17)
for j in range(5):splash_(a+.2+j*.45,1.1,-11,U(-.4,.4));thud(a+.2+j*.45,-9,.8,58,24)
v=q('beach','current');air(v,v+1.6,-12,100,1500,.3,.9,1.4,-.3);roar(v+.95,2.0,-5,54,0,1.)
a=a0('end');wind_(a,D,-22);surf(a,D,-26);v=q('end','sea');[crack(v+.2+j*.55,-21+j*1.5,U(-.6,.6)) for j in range(6)];hit(D-2.3,-6);boom(D-2.3,-8,2.4)
