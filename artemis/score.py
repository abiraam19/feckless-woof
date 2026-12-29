"""The orchestra: an original symphonic score written as MIDI and played by sampled instruments (MuseScore General, MIT licence). The bars divide the film exactly, so the last bar resolves into the first."""
import mido,json,os,subprocess,random
H=os.path.dirname(os.path.abspath(__file__));J=json.load(open(H+'/timeline.json'));LN={l['id']:l for l in J['lines']};O=[l['id'] for l in J['lines']];D=J['dur'];BPM=J['bpm'];NB=round(D*BPM/240);BAR=D/NB;TPB=480;random.seed(4)
C_={k:(LN[k]['a']-.45 if n else 0) for n,k in enumerate(O)}
def sec(b):
    r=O[0]
    for k in O:
        if (b+.45)*BAR>=C_[k]:r=k
    return r
#      ostinato, sustained strings, brass, choir, drums, theme, sparkle   (0..1)
LV=dict(home=(.8,.8,.8,.7,.9,1,.2),launch=(.9,.7,.8,.5,.9,0,0),stage=(1,.9,1,.8,1,1,.2),orbit=(.35,.7,.2,.25,0,.6,.7),tli=(.7,.8,.5,.4,.45,0,.4),coast=(.15,.65,.0,.5,0,0,.8),moon=(0,.55,.0,.75,.12,0,.5),record=(.2,.95,.55,.95,.45,.8,.5),free=(.55,.8,.35,.5,.25,.7,.6),problem=(.45,.55,.6,.2,.5,0,0),layers=(.4,.35,.0,.15,.2,0,.6),under=(.5,.45,.15,.2,.3,0,.5),why=(.6,.6,.5,.25,.5,0,0),fix=(.7,.8,.5,.45,.5,.6,.4),sep=(.85,.8,.75,.6,.85,0,.1),fire=(1,.9,1,1,1,1,0),cabin=(0,.5,0,.45,0,0,.8),chute=(.6,.95,.8,.8,.6,.9,.5),splash=(.7,1,.9,.9,.7,1,.6),end=(.85,.95,.8,.8,.75,1,.4))
CH=[(38,(62,65,69)),(34,(62,65,70)),(41,(60,65,69)),(36,(60,64,67)),(38,(62,65,69)),(34,(62,65,70)),(43,(62,67,70)),(33,(61,64,69))]
TH=[[(0,1.5,74),(1.5,.5,69),(2,1,74),(3,1,76)],[(0,3,77),(3,.5,76),(3.5,.5,74)],[(0,2,72),(2,1,69),(3,1,72)],[(0,3,76),(3,1,74)],[(0,1.5,77),(1.5,.5,76),(2,1,77),(3,1,81)],[(0,2,82),(2,1,81),(3,1,77)],[(0,2,79),(2,1,77),(3,1,74)],[(0,2,76),(2,2,73)]]
PR=dict(st=48,sp=48,vc=42,cb=43,hn=60,tp=56,tb=57,ch=52,hp=46,ti=47,ce=8,fl=73,pn=0,tr=44,pz=45);PAN=dict(st=48,sp=40,vc=88,cb=96,hn=50,tp=74,tb=84,ch=64,hp=34,ti=70,ce=44,fl=58,pn=60,tr=52,pz=80);ALT={'hn':'brass'}
EV={k:[] for k in [*PR,'dr']}
def n(k,b,o,d,m,v):
    if v<=.04:return
    t=int((b*4+o)*TPB+random.uniform(-6,6));EV[k].append((max(0,t),1,m,int(min(120,24+92*v))));EV[k].append((max(1,t+int(d*TPB)),0,m,0))
for b in range(NB+0):
    k=sec(b);os_,su,br,co,dr,th,sp=LV[k];R,c=CH[(b-NB)%8]
    if k in('cabin',):R,c=CH[(2,3,0,1)[b%4]]
    nx=sec(b+1) if b+1<NB else 'home';up=max(LV[nx][4]-dr,0)
    for m in c:n('st',b,0,4.05,m+(12 if su>.7 else 0),su*.62)
    n('st',b,0,4.05,c[1],su*.5);n('vc',b,0,4,R+12,su*.7);n('cb',b,0,4,R,su*.75)
    if su>.8:n('tr',b,0,4,c[2]+12,su*.45)
    if os_:                                      # driving eighths and sixteenths, low strings answered by high
        pat=(0,2,1,2,0,2,1,2) if os_<.65 else (0,1,2,1,0,1,2,1)
        for q in range(8):n('sp' if os_>=.45 else 'pz',b,q*.5,.24,c[pat[q]]+(0 if q%2 else 0),os_*(.8 if q%4==0 else .55))
        if os_>=.6:
            for q in range(16):n('vc',b,q*.25,.18,R+12+(0 if q%4 else 0)+(7 if q%8==6 else 0),os_*(.8 if q%4==0 else .45))
    if br:
        for m in c:n('hn',b,0,3.8,m-0,br*.62)
        n('tb',b,0,3.8,R+12,br*.72);n('tb',b,0,3.8,R+19,br*.55)
        if br>.7:
            for o in(0,1.5,3):n('tb',b,o,.4,R+12,br*.9);n('hn',b,o,.4,c[0],br*.85)
    if co:
        for m in c:n('ch',b,0,4.1,m+(12 if co>.6 else 0),co*.75)
        n('ch',b,0,4.1,c[0],co*.6)
    if dr:
        n('ti',b,0,.9,R+(12 if R<41 else 0),dr*.95);n('dr',b,0,.5,36,dr*.9)
        if dr>.4:n('ti',b,1.5,.4,R+(12 if R<41 else 0),dr*.7);n('ti',b,3,.4,R+(12 if R<41 else 0),dr*.75);n('dr',b,2,.5,36,dr*.6)
        if dr>.8:
            for q in(.5,1,2.5,3.5,3.75):n('ti',b,q,.2,R+(12 if R<41 else 0),dr*.6);n('dr',b,q,.3,41,dr*.7)
    if up>.25:
        for q in range(16):n('ti',b,q*.25,.22,R+(12 if R<41 else 0),.2+.6*q/16*up*1.4)
        n('dr',b,2,2,49,.18)
    if sec(b-1)!=k and dr>.55:n('dr',b,0,3,49,dr*.8);n('dr',b,0,3,57,dr*.5)
    if th:
        for o,d,m in TH[(b-NB)%8]:
            if br>.7:n('tp',b,o,d*.96,m,th*.66);n('hn',b,o,d*.96,m-12,th*.8)
            n('st',b,o,d,m+(12 if th>.9 else 0),th*.72)
            if br<.6:n('fl',b,o,d,m+12,th*.55);n('hn',b,o,d,m-12,th*.5)
    if sp:
        a=[c[0],c[1],c[2],c[0]+12,c[1]+12,c[2]+12,c[1]+12,c[0]+12]
        for q in range(8):n('hp',b,q*.5,1.2,a[q]+(0 if sp<.75 else 0),sp*(.62 if q%4==0 else .45))
        if sp>=.6:
            for q in((0,1.5,2.5) if b%2 else (.5,2,3)):n('ce',b,q,1.4,c[int(q*2)%3]+24,sp*.5)
    if k=='cabin':
        for o,d,m in((0,2,c[2]+0),(2,1,c[1]),(3,1,c[0])):n('pn',b,o,d,m+12,.5)
        n('pn',b,0,4,R+12,.42)
out=H+'/out/stem';os.makedirs(out,exist_ok=True);PS=[]
for k,ev in EV.items():
    if not ev:continue
    f=mido.MidiFile(ticks_per_beat=TPB);t=mido.MidiTrack();f.tracks.append(t);c=9 if k=='dr' else 0;t.append(mido.MetaMessage('set_tempo',tempo=int(60e6/BPM)));t.append(mido.Message('program_change',channel=c,program=48 if k=='dr' else PR[k]))
    if k!='dr':t.append(mido.Message('control_change',channel=c,control=10,value=PAN[k]))
    l=0
    for tm,on,m,v in sorted(ev,key=lambda e:(e[0],e[1])):t.append(mido.Message('note_on' if on else 'note_off',channel=c,note=m,velocity=v,time=tm-l));l=tm
    f.save(f'{out}/{k}.mid');PS.append(subprocess.Popen(['fluidsynth','-ni','-q','-g','.5','-r','48000','-o','synth.reverb.active=0','-o','synth.chorus.active=0','-F',f'{out}/{k}.wav','/usr/share/sounds/sf3/MuseScore_General_Full.sf3',f'{out}/{k}.mid'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL))
    if len(PS)>=4:PS.pop(0).wait()
for p in PS:p.wait()
print('bars',NB,'bpm',round(BPM,2),'stems',len(EV))
