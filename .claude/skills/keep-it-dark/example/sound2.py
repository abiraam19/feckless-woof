import sys,os,json;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../kit');from sound import *
C=json.load(open(H+'/out/shots-motion2.json'))['CUE'];m=Mix(25.6);IN=lambda t:6<t<11.7
wind(m,0,6,-27);wind(m,5.9,11.8,-39);wind(m,11.7,25.6,-29);motor(m,C['BODY'])
for q in C['STEPS']:
    step(m,q['t'],q['d'],q['pan']);joints(m,q['t']-.66,q['d'],q['pan'])
    if IN(q['t']):      # inside the room: window panes buzz, plaster dust falls, the lamp rattles
        m.put(nz(.7,1700,5200)*np.exp(-tt(.7)*6)*(.5+.5*np.sign(np.sin(pi2*31*tt(.7)))),q['t']+.03,-27,.3,.1);m.put(nz(1.2,3000,9000)*env(1.2,.2,.8),q['t']+.2,-41,-.2);[click(m,q['t']+.05+i*.045,-31-i*2,1300,-.4) for i in range(5)]
q=C['smash'];groan(m,8.45,1.0,-20,62,46);servo(m,9.0,.55,-22,160,320)
for i in range(5):click(m,9.42+i*.07,-27,700+60*i,.2)
crash(m,q['t']+.02,14,q['pan'],.3,-4,1);servo(m,10.75,.35,-17,420,240);click(m,11.05,-17,900,-.3);bell(m,88,11.05,-30,-.3);groan(m,11.2,1.3,-19,50,84);servo(m,12.9,.4,-24,300,500);bell(m,81,13.1,-31,.1)
servo(m,13.45,.8,-21,140,300);q=C['crush'];crash(m,q['t']-.32,24,q['pan'],1.,1)
groan(m,17.3,1.4,-24,58,44);[heart(m,x,-17) for x in(17.6,18.35,19.1,19.8)];breath(m,18.9,.7,-27,.1)
call(m,24.0,1.4,-9,85,-.5)
voice(m,H+'/dub/a.wav',.3);voice(m,H+'/dub/c.wav',20.75)
m.out(H+'/out/mix2.wav',silent=((9.86,10.17),))
