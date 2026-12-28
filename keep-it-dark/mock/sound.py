import sys,os,json;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../kit');from sound import *
C=json.load(open(H+'/out/shots-motion.json'))['CUE'];m=Mix(15.2);
wind(m,0,9.0,-27);wind(m,11.9,15.2,-33);drone(m,0,6.1,-29)
for q in C['STEPS']:step(m,q['t'],q['d'],q['pan']);joints(m,q['t']-.66,q['d'],q['pan'])
motor(m,C['BODY']);groan(m,3.2,.9,-29);groan(m,6.5,.8,-26,66,40)
breath(m,.3,.7,-34);breath(m,5.2,.6,-31,.2)
for x in(5.82,5.92,6.0):click(m,x,-29,1500,.3)
click(m,6.15,-17,2300,.3);bell(m,81,6.2,-31,.3);breath(m,6.42,.32,-22,-.3)
m.put(nz(.3,300,2400)*env(.3,.03,.2),6.98,-24,-.1);click(m,7.35,-24,1700,.2)
[heart(m,x,-15) for x in(7.62,8.2,8.72,9.12)]
servo(m,8.95,.42,-14,300,900);groan(m,8.96,.5,-13,120,60);click(m,9.36,-11,420);servo(m,9.45,.6,-23,900,1500)
for i in range(7):click(m,9.62+i*.16,-23,900+80*i,.25*(-1)**i);bell(m,(57,60,63,66,69,72,75)[i],9.62+i*.16,-30,.3*(-1)**i)
riser(m,9.5,11.82,-9);drone(m,9.4,11.82,-14,(26,27,38),14);call(m,10.3,1.5,-8);groan(m,9.9,1.9,-20,60,95)
click(m,11.82,-9,1900);bell(m,57,12.6,-23);bell(m,56,13.7,-25);m.put(np.sin(ph(np.full(int(2.4*SR),36.)))*env(2.4,.4,1.2),12.5,-19)
voice(m,H+'/dub/a.wav',.75);voice(m,H+'/dub/b.wav',4.55)
m.out(H+'/out/mix.wav',silent=((7.4,7.58),(11.86,12.5)))
