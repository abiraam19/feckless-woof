# the whole sound of Episode 1. Distances come from the picture (out/shots-index.json), nothing is placed by ear or guess
import sys,os,json;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/../kit');import importlib.util as iu
sp=iu.spec_from_file_location('kitsound',H+'/../kit/sound.py');K=iu.module_from_spec(sp);sp.loader.exec_module(K);globals().update({k:v for k,v in vars(K).items() if not k.startswith('__')})
J=json.load(open(H+'/out/shots-index.json'));C=J['CUE'];SH={n:(a,z) for n,a,z in J['SH']};E0=C['E0'];D=J['SH'][-1][2];m=Mix(D)
A=lambda n,u=0:SH[n][0]+u;ST=lambda n,s:SH[n][0]+(s-E0[n])      # story second s inside shot n
INS=('bed','faces','count','awake','awake2','table','lampout','gold','ceiling','doorway','hand','new','fold','ask')
for n,(a,z) in SH.items():
    if n=='title':continue
    wind(m,a,min(z+.15,D),{'open':-27,'day':-32,'friday':-34,'road':-30,'dawn':-29,'move':-31}.get(n,-40 if n in INS else -31))
motor(m,C['BODY'])
for q in C['STEPS']:
    step(m,q['t'],q['d'],q['pan']);joints(m,q['t']-.66,q['d'],q['pan'])
    if q['shot'] in INS:      # indoors: glasses shiver, window panes buzz
        g=-31-22*np.log10(max(q['d'],12)/22);m.put(nz(.7,1700,5200)*np.exp(-tt(.7)*6)*(.5+.5*np.sign(np.sin(pi2*31*tt(.7)))),q['t']+.03,g,.3,.1);[click(m,q['t']+.05+i*.05,g-6-i*2,2300,-.4) for i in range(5)]
# the clock: one tick a second in the bedroom, so everybody can count along
for n in('bed','faces','count','awake','awake2'):
    t=np.ceil(A(n));
    while t<SH[n][1]-.1:click(m,t,-33 if n!='awake2' else -30,1500 if int(t)%2 else 1150,-.5);t+=1
def boots(a,z,rate,db,pan=0):
    t=a
    while t<z:m.put(nz(.13,500,3800)*np.exp(-tt(.13)*24),t,db,pan,.05);t+=rate*rg.uniform(.92,1.08)
boots(A('day',.1),SH['day'][1]-.4,.42,-25,.1);m.put(np.sin(ph(np.full(int(.5*SR),1180.)))*np.exp(-tt(.5)*9),SH['day'][1]-.12,-23,-.1,.3)      # the saucepan lands on Friday's head
for u in(0,1.5):m.put(np.sin(pi2*2100*tt(.12))*np.exp(-tt(.12)*40),A('table',.35+u),-31,.2,.2)      # spoon on tin
for n in('table','lampout'):
    for t in np.arange(A(n),SH[n][1],.37):click(m,t+rg.uniform(0,.3),-39-6*rg.random(),700,-.6)      # the stove
m.put(nz(.3,300,2500)*np.exp(-tt(.3)*14),SH['lampout'][1]-1.1,-24,.1,.1)      # the lamp is blown out
m.put(nz(.6,200,900)*env(.6,.2,.3),A('awake',.4),-34,-.1);breath(m,SH['awake'][1]-.75,.7,-28,.1);breath(m,SH['awake2'][1]-.8,.8,-31)
for i,u in enumerate((0,.5,1.0)):groan(m,A('gold',.5+u*1.7),.35,-33,150-i*9,120)      # floorboards
boots(A('run'),SH['run'][1],.2,-20,-.1);boots(A('run',.07),SH['run'][1],.17,-24,.1);[breath(m,t,.32,-23) for t in np.arange(A('run',.2),SH['run'][1],.62)]
m.put(nz(1.4,200,2600)*wob(1.4,.1,1,7)*env(1.4,.1,.3),A('crawl',.2),-22,.1);m.put(nz(1.5,200,2600)*wob(1.5,.1,1,6)*env(1.5,.1,.3),A('crawl',1.0),-23,-.1)
for n in('under','watch'):[breath(m,t,.5,-28,.1) for t in np.arange(A(n,.3),SH[n][1]-.4,1.15)]
groan(m,ST('stop',7.6),1.2,-19,66,48,-.4);servo(m,ST('stop',8.6),.7,-23,160,320,-.4)
s=ST('hand',C['SMASH']);[click(m,s-.62+i*.08,-26,700+60*i,.2) for i in range(5)];crash(m,s+.02,12,.2,.32,-3,1);servo(m,s+.4,.35,-17,420,240);g=ST('hand',C['GRAB']);click(m,g,-16,900,-.3);bell(m,88,g,-29,-.3);groan(m,g+.12,1.1,-18,50,84)
c=ST('house',C['CRUSH']);servo(m,c-1.2,.8,-20,140,300);d=next((q for q in C['STEPS'] if q['crush']),dict(d=24,pan=-.1));crash(m,c-.32,d['d'],d['pan'],1.,2);crash(m,c+.5,d['d'],d['pan'],.6,-4)
groan(m,A('bend',.1),1.6,-20,64,42,-.1);servo(m,A('bend',1.3),1.0,-22,120,260,-.1)
q=ST('roof',C['TOUCH']);servo(m,q-.7,.5,-20,300,180,.1)
for i in range(4):
    t=tt(.9);m.put(sum(np.sin(pi2*f*t)*np.exp(-t*(4+k*2))/(k+1) for k,f in enumerate((212+i*13,341,587,906)))*.6+.4*nz(.9,300,3000)*np.exp(-t*26),q+i*.085,-13-i*1.5,.1,.35)      # four metal fingers on the roof
t=tt(.8);groan(m,q+.42,.7,-22,170,120,.1)
L=A('light')
for x in(.35,1.2,2.0,2.75):heart(m,L+x,-15)
SIL=(L+3.05,ST('light',C['LIFT'])-.05)      # then nothing at all
servo(m,ST('light',C['LIFT'])+.05,.5,-19,200,420);groan(m,ST('light',C['LIFT'])+.3,1.0,-22,48,70)
call(m,A('leave',2.3),1.3,-10,60,-.1)
boots(A('move'),SH['move'][1]-.2,.44,-27);boots(A('move',.2),SH['move'][1]-.2,.36,-30)
f=A('fold');groan(m,f+.1,2.6,-19,60,34,0);servo(m,f+.8,1.4,-25,260,120);crash(m,f+2.9,24,0,.35,-9);bell(m,83,f+4.05,-24,.1);click(m,f+4.0,-20,1700,.1)
e=A('eye');heart(m,e+.1,-17);heart(m,e+.65,-15);servo(m,e+.85,.6,-15,300,620);m.put(nz(.2,800,6000)*np.exp(-tt(.2)*20),e+.92,-14);call(m,e+1.35,1.1,-5,16)
# score: few notes, always under the voice
drone(m,A('open'),SH['open'][1],-27,(28,35,40),5);bell(m,76,A('open',.2),-28);bell(m,71,A('faces',.3),-31,.2)
for u,n in((0,76),(1.1,79),(2.2,83),(3.6,81),(5.2,79),(6.6,76),(8.6,74),(10.2,71),(12.2,72),(13.7,67)):
    if A('day',u)<SH['road'][1]:bell(m,n,A('day',u),-29,(-1)**n*.25)
drone(m,A('road'),SH['road'][1],-33,(40,47,52),2)
for u,n in((.3,71),(2.4,76),(4.6,74),(6.8,67)):bell(m,n,A('table',u),-31)
drone(m,A('lampout'),SH['lampout'][1],-32,(33,40,45),4);drone(m,A('awake',2),SH['awake2'][1],-33,(35,42,47),4);bell(m,83,A('awake2',.2),-31)
riser(m,A('gold',2),SH['ceiling'][1],-24);drone(m,A('doorway'),SH['doorway'][1],-29,(33,34,45),6)
for i,t in enumerate(np.arange(A('run'),SH['crawl'][0],.42)):heart(m,t,-19)
drone(m,A('run'),SH['crawl'][1],-27,(33,34,46),8);drone(m,A('under'),ST('hand',C['SMASH'])-.35,-29,(28,29,40),10);drone(m,A('feet'),A('light')+2.9,-28,(28,29,41),9)
for u,n in((.6,64),(2.2,67),(3.8,71),(5.6,69)):bell(m,n,A('dawn',u),-29)
drone(m,A('dawn'),SH['move'][1],-33,(40,47,55),3);bell(m,76,A('move',1),-31);bell(m,74,A('move',3.2),-31)
drone(m,A('new'),SH['ask'][1],-28,(33,34,45),9);riser(m,A('eye',-.2),e+.88,-22)
z=A('title');m.put(np.sin(ph(30+40*np.exp(-tt(3)*6)))*np.exp(-tt(3)*1.6),z+.3,-9,0,.5);bell(m,64,z+.4,-22);bell(m,71,z+1.3,-26,.2);drone(m,z+.3,D,-30,(28,35,40),-6)
for v in C['VO']:
    p=f"{H}/dub/{v['id']}.wav"
    if os.path.exists(p):
        if v['id']=='p2':continue
        quiet=not any(abs(q['t']-v['t']-v['d']/2)<v['d']/2+.8 for q in C['STEPS']);voice(m,p,v['t']-.05,(1.5 if quiet else 0)-(0 if v['who']=='nell' else .5))
w=json.load(open(H+'/dub/p2.json'))['words'];x,r=sf.read(H+'/dub/p2.wav')
for i,u in enumerate((.6,1.55,2.5)):      # One. Two. Three. each on its beat
    k=i if len(w)==3 else i;a0,b0=w[k][1],w[k][2];y=x[int(max(0,a0-.04)*r):int((b0+.12)*r)].copy();f=int(.02*r);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);sf.write(H+f'/out/c{i}.wav',y,r);voice(m,H+f'/out/c{i}.wav',A('count',u+.08),0)
# real silences: before the window breaks, under the truck, before the eye opens
m.out(H+'/out/mix.wav',silent=((s-.33,s-.02),SIL,(e+.62,e+.84)))
