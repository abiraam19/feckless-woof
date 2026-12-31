"""The orchestra: an original symphonic score written as MIDI and played by sampled instruments (MuseScore General, MIT licence). The bars divide the film exactly, so the last bar resolves into the first."""
import mido,json,os,subprocess,random
H=os.path.dirname(os.path.abspath(__file__));EP=os.environ['EP'];J=json.load(open(H+f'/t{EP}.json'));LN={l['id']:l for l in J['lines']};O=[l['id'] for l in J['lines']];D=J['dur'];BPM=J['bpm'];NB=round(D*BPM/240);BAR=D/NB;TPB=480;random.seed(4)
C_={k:(LN[k]['a']-.2 if n else 0) for n,k in enumerate(O)}
def sec(b):
    r=O[0]
    for k in O:
        if (b+.2)*BAR>=C_[k]:r=k
    return r
#      ostinato, sustained strings, brass, choir, drums, theme, sparkle   (0..1)
LV={'e1_open': (0.5, 0.6, 0.25, 0.4, 0.45, 0.5, 0.4), 'e1_fence': (0.3, 0.7, 0.4, 0.6, 0.5, 0, 0.2), 'e1_dinos': (0.6, 0.85, 0.75, 0.6, 0.65, 1, 0.5), 'e1_red': (0.65, 0.55, 0.3, 0.15, 0.5, 0.5, 0.3), 'e1_blue': (0.6, 0.5, 0.2, 0.2, 0.4, 0.4, 0.5), 'e1_gold': (0.55, 0.65, 0.15, 0.35, 0.35, 0.6, 0.9), 'e1_peace': (0.4, 0.7, 0.1, 0.4, 0.2, 0.6, 0.8), 'e1_storm': (0.3, 0.7, 0.2, 0.55, 0.3, 0, 0.1), 'e1_bolt': (0.7, 0.7, 0.5, 0.4, 0.75, 0, 0), 'e1_dark': (0.2, 0.6, 0.1, 0.6, 0.15, 0, 0), 'e1_claw': (0.65, 0.6, 0.3, 0.45, 0.45, 0, 0), 'e1_swim': (0.75, 0.65, 0.4, 0.4, 0.7, 0.2, 0), 'e1_gate': (0.85, 0.7, 0.6, 0.4, 0.85, 0.2, 0), 'e1_warn': (0.85, 0.75, 0.7, 0.4, 0.9, 0.5, 0), 'e1_gap': (0.55, 0.85, 0.75, 0.7, 0.65, 0.8, 0.2), 'e1_beach': (0.35, 0.8, 0.5, 0.7, 0.4, 0.5, 0.2), 'e1_end': (0.5, 0.75, 0.6, 0.6, 0.55, 0.4, 0.3), 'e2_open': (0.5, 0.65, 0.2, 0.4, 0.4, 0.4, 0.3), 'e2_ice': (0.5, 0.6, 0.3, 0.4, 0.4, 0.2, 0.6), 'e2_leaves': (0.5, 0.65, 0.2, 0.4, 0.35, 0.5, 0.6), 'e2_fly': (0.8, 0.75, 0.7, 0.4, 0.85, 0, 0), 'e2_work': (0.7, 0.55, 0.3, 0.1, 0.5, 0.4, 0.3), 'e2_snow': (0.2, 0.7, 0.05, 0.6, 0.05, 0.5, 0.9), 'e2_one': (0.5, 0.6, 0.2, 0.4, 0.3, 0, 0.5), 'e2_four': (0.75, 0.65, 0.4, 0.4, 0.65, 0, 0.1), 'e2_nights': (0.85, 0.7, 0.65, 0.3, 0.9, 0.3, 0), 'e2_herd': (0.55, 0.85, 0.75, 0.6, 0.65, 0.7, 0.1), 'e2_lean': (0.75, 0.75, 0.7, 0.5, 0.85, 0, 0), 'e2_run': (0.9, 0.75, 0.6, 0.45, 0.9, 0.4, 0), 'e2_hatch': (0.5, 0.75, 0.3, 0.55, 0.4, 0.3, 0.2), 'e2_let': (0.3, 0.9, 0.3, 0.7, 0.2, 0.9, 0.6), 'e2_sleep': (0.2, 0.8, 0.05, 0.5, 0.05, 0.8, 0.8), 'e2_scratch': (0.2, 0.55, 0.05, 0.6, 0.15, 0, 0), 'e2_end': (0.7, 0.75, 0.7, 0.6, 0.75, 0.2, 0.1), 'e3_open': (0.4, 0.75, 0.7, 0.6, 0.6, 0.4, 0.1), 'e3_below': (0.85, 0.7, 0.6, 0.4, 0.85, 0, 0), 'e3_doors': (0.75, 0.65, 0.5, 0.4, 0.7, 0, 0), 'e3_plan': (0.7, 0.65, 0.35, 0.3, 0.55, 0.6, 0.5), 'e3_agree': (0.6, 0.85, 0.6, 0.6, 0.6, 0.9, 0.4), 'e3_out': (0.75, 0.75, 0.5, 0.5, 0.7, 0.5, 0.3), 'e3_drill': (0.85, 0.6, 0.4, 0.3, 0.75, 0.3, 0.2), 'e3_close': (0.8, 0.75, 0.7, 0.5, 0.85, 0, 0), 'e3_lamp': (0.35, 0.8, 0.2, 0.7, 0.25, 0.8, 0.8), 'e3_time': (0.85, 0.75, 0.6, 0.4, 0.9, 0.2, 0.1), 'e3_boom': (0.85, 0.95, 0.95, 0.8, 0.95, 1, 0.3), 'e3_flood': (0.8, 0.8, 0.8, 0.6, 0.85, 0.4, 0), 'e3_turn': (0.25, 0.85, 0.3, 0.7, 0.2, 0.8, 0.5), 'e3_spring': (0.5, 0.8, 0.2, 0.4, 0.3, 0.9, 0.9), 'e3_count': (0.25, 0.85, 0.15, 0.65, 0.1, 0.6, 0.5), 'e3_after': (0.5, 0.9, 0.4, 0.5, 0.4, 1, 0.9), 'e3_end': (0.35, 0.8, 0.55, 0.7, 0.45, 0.3, 0.2)}
CH=[(38,(62,65,69)),(34,(62,65,70)),(43,(62,67,70)),(33,(61,64,69)),(38,(62,65,69)),(41,(60,65,69)),(43,(62,67,70)),(33,(61,64,69))]
TH=[[(0,1.5,78),(1.5,.5,76),(2,2,74)],[(0,1,73),(1,1,76),(2,2,81)],[(0,1.5,78),(1.5,.5,79),(2,1,78),(3,1,74)],[(0,3,79),(3,1,78)],[(0,1.5,81),(1.5,.5,78),(2,2,74)],[(0,2,73),(2,2,78)],[(0,1.5,79),(1.5,.5,78),(2,1,76),(3,1,74)],[(0,2,76),(2,2,73)]]
TH=[[(a,b,m-(m%12 in(6,11))) for a,b,m in t] for t in TH]
PR=dict(st=48,sp=48,vc=42,cb=43,hn=60,tp=56,tb=57,ch=52,hp=46,ti=47,ce=8,fl=73,pn=0,tr=44,pz=107);PAN=dict(st=48,sp=40,vc=88,cb=96,hn=50,tp=74,tb=84,ch=64,hp=34,ti=70,ce=44,fl=58,pn=60,tr=52,pz=80);ALT={'hn':'brass'}
EV={k:[] for k in [*PR,'dr']}
def n(k,b,o,d,m,v):
    if v<=.04:return
    t=int((b*4+o)*TPB+random.uniform(-6,6));EV[k].append((max(0,t),1,m,int(min(120,24+92*v))));EV[k].append((max(1,t+int(d*TPB)),0,m,0))
for b in range(NB+0):
    k=sec(b);os_,su,br,co,dr,th,sp=LV[k];R,c=CH[(b-NB)%8]
    if False:R,c=CH[(2,3,0,1)[b%4]]
    nx=sec(b+1) if b+1<NB else O[-1];up=max(LV[nx][4]-dr,0)
    for m in c:n('st',b,0,4.05,m+(12 if su>.7 else 0),su*.62)
    n('st',b,0,4.05,c[1],su*.5);n('vc',b,0,4,R+12,su*.7);n('cb',b,0,4,R,su*.75)
    if su>.8:n('tr',b,0,4,c[2]+12,su*.45)
    if os_:                                      # driving eighths and sixteenths, low strings answered by high
        pat=(0,2,1,2,0,2,1,2) if os_<.65 else (0,1,2,1,0,1,2,1)
        for q in range(8):n('sp' if os_>=.62 else 'pz',b,q*.5,.4,c[pat[q]]+(0 if q%2 else 0),os_*(.8 if q%4==0 else .55))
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
    if os_>=.62 and b%2==0:
        for o,d,m in((0,.6,c[2]+12),(1.5,.5,c[1]+12),(2,.5,c[0]+12),(3,.8,c[1]+12)):n('pz',b,o,d,m,.62)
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
    if sp>=.6:
        for o,d,m in((0,2,c[2]+0),(2,1,c[1]),(3,1,c[0])):n('pn',b,o,d,m+12,.5)
        n('pn',b,0,4,R+12,.42)
out=H+'/out/stem'+EP;os.makedirs(out,exist_ok=True);PS=[]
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
