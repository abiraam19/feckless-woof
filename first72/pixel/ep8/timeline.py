"""Cleans each voice clip (keeps every word's full ending, tightens odd silences inside sentences) into dub2/, then times the film."""
import json,os,numpy as np,soundfile as sf,script as M
from scipy.ndimage import uniform_filter1d as uf
H=os.path.dirname(os.path.abspath(__file__));os.makedirs(H+'/dub2',exist_ok=True)
GAP=dict(n1=1.1,n2=2.7,n3=2.8,n4=4.4,n5=1.5,n6=2.8,r1=3.4,n7=3.6,n8=4.6,h1=3.4,n9=3.0,n10=6.3,n11=1.5,n12=4.2,n13=3.4,n14=1.7,n15=5.6,n16=7.6)
HOLD=dict(n1=.6,n2=.6,n3=.6,n4=.6,n5=.6,n6=.6,r1=.6,n7=.6,n8=.5,h1=.5,n9=.7,n10=.7,n11=.6,n12=.5,n13=.6,n14=.6,n15=.7,n16=.5)
EXTRA=dict(n1={'knocks.':.8,'thing.':1.0},n2={'turn.':1.2,'Halfway.':1.3},n3={'Eyes.':.55,'Hands.':.55,'Legs.':.8},n4={'Station.':.8,'track.':.6,'clock.':.8},n5={'opened.':1.2,'running.':.8,'one.':1.0,'line.':1.0},n6={'were.':.7,'did.':.9},r1={'Mara.':.7,'edge.':.9},n7={'did.':1.2,'dead.':.9},n9={'spoken.':1.0,'her.':.9},n10={'knocks.':.6,'Eli.':1.0,'away.':.7},n11={'jumped.':.7,'Hale.':.7},n13={'said.':1.0},n14={'driver.':.7,'passengers.':.8,'radio.':.7,'microphone.':.8},n15={'said.':1.1})
import difflib,re
NUM={'213':'twothirteen','60':'sixty','10':'ten','6':'six','3':'three','2':'two','214':'twofourteen','12':'twelve','40':'forty','4':'four','36':'thirtysix','72':'seventytwo','mr':'mister','24':'twentyfour','48':'fortyeight','1':'one','100':'onehundred','mr':'mister'};nr=lambda w:NUM.get(re.sub('[^a-z0-9]','',w.lower()),re.sub('[^a-z0-9]','',w.lower()))
def align(W,text):      # the words as written in the script, on the times heard
    T=text.split();o=[]
    for tag,a,b,c,d in difflib.SequenceMatcher(None,[nr(w[0]) for w in W],[nr(x) for x in T],autojunk=False).get_opcodes():
        if c==d:continue
        if a==b:p=W[a-1][2] if a else 0;o+=[[x,p,p+.1] for x in T[c:d]];continue
        for k in range(d-c):
            if b-a==d-c:o.append([T[c+k],W[a+k][1],W[a+k][2]])
            else:p,q=W[a][1],W[b-1][2];o.append([T[c+k],p+(q-p)*k/(d-c),p+(q-p)*(k+1)/(d-c)])
        if tag=='replace':print('heard',[w[0] for w in W[a:b]],'script',T[c:d])
    return o
KEEP=2.6;t=2.1;L=[];seg=[]
for pid,ref,_,ls in M.PASS:
    W=[]
    for w in json.load(open(f'{H}/dub/{pid}.json'))['words']:
        if w[0][0] in ',.':W[-1]=[W[-1][0]+w[0],W[-1][1],w[2]]
        else:W.append(list(w))
    W=align(W,ls[0][1])
    x,sr=sf.read(f'{H}/dub/{pid}.wav');
    for a,b in reversed(list(zip(W,W[1:]))):
        if a[0][-1] in '.!,' and (a[0][-1]!=',' or b[1]-a[2]>.2):
            c=int(a[2]*sr);z=max(c+int(.05*sr),int(b[1]*sr)+int(.06*sr));p=np.sqrt(uf(x[c-int(.04*sr):z]**2,int(.03*sr)).clip(0));m=c-int(.04*sr)+int(p.argmin())
            if p.min()>.03*np.abs(x).max():continue
            g=np.flatnonzero(p<.05*np.abs(x).max());n=int(max(0,EXTRA.get(pid,{}).get(a[0],HOLD[pid])*(1 if a[0][-1]!=',' else .7)-len(g)/sr)*sr)
            if n>0:
                th=b[1]-1e-6
                f=int(.01*sr);y1=x[:m].copy();y2=x[m:].copy();y1[-f:]*=np.linspace(1,0,f);y2[:f]*=np.linspace(0,1,f);x=np.concatenate([y1,np.zeros(n),y2])
                for w in W:
                    if w[1]>=th:w[1]+=n/sr;w[2]+=n/sr
    e=np.sqrt(uf(x**2,int(.02*sr)).clip(0));q=e<np.percentile(e,95)*.04;on=np.flatnonzero(~q);a0=max(0,on[0]-int(.03*sr));z0=min(len(x),on[-1]+int(.16*sr))
    d=np.flatnonzero(np.diff(np.r_[0,q.astype(int),0]));cuts=[]
    for a,b in zip(d[::2],d[1::2]):
        if a>on[0] and b<on[-1] and (b-a)/sr>KEEP+.05:m=(a+b)//2;h=int(((b-a)/sr-KEEP)/2*sr);cuts.append((m-h,m+h))
    out=[];p=a0;f=int(.008*sr)
    for a,b in cuts+[(z0,z0)]:
        y=x[p:a].copy()
        if out:y[:f]*=np.linspace(0,1,f)
        y[-f:]*=np.linspace(1,0,f);out.append(y);p=b
    y=np.concatenate(out);k=int(.09*sr);y[-k:]*=np.linspace(1,0,k)**1.5;
    if pid in('r1','r2'):      # the voice in the radio: narrow, a little torn, still easy to understand
        from scipy.signal import butter,sosfilt
        g=np.abs(y).max();q=sosfilt(butter(3,[320,3400],'band',fs=sr,output='sos'),y);q=np.tanh(3*q/g);n=np.random.default_rng(3).normal(size=len(y))*.012;y=(.8*q/np.abs(q).max()+.25*y/g+sosfilt(butter(2,[900,4000],'band',fs=sr,output='sos'),n))*g*.85
    if pid=='h1':      # Mr. Hale: the first word of a dry throat, lower and torn
        from scipy.signal import resample_poly
        g=np.abs(y).max();q=resample_poly(y,121,100);n=np.random.default_rng(5).normal(size=len(q));ev=uf(np.abs(q),int(.012*sr));y=np.tanh(1.8*q/np.abs(q).max())*.8+n*ev/np.abs(ev).max()*.16;y=y/np.abs(y).max()*g
    if pid=='zz':
        from scipy.signal import butter,sosfilt
        g=np.abs(y).max();q=sosfilt(butter(2,[260,4200],'band',fs=sr,output='sos'),y);y=(.75*q/np.abs(q).max()+.3*y/g)*g*.9
    sf.write(f'{H}/dub2/{pid}.wav',y,sr)
    mp=lambda s:max(0,(min(s*sr,z0)-a0-sum(min(max(s*sr-a,0),b-a) for a,b in cuts))/sr);W=[(w[0],mp(w[1]),mp(w[2])) for w in W];W=[(w[0],w[1]*1.21,w[2]*1.21) for w in W] if pid=='h1' else W;dur=len(y)/sr
    seg.append(dict(p=pid,s=0,e=dur,at=t));L.append(dict(id=ls[0][0],text=' '.join(w[0] for w in W),a=round(t,3),b=round(t+dur-.1,3),w=[round(t+w[1],3) for w in W],e=[round(t+w[2],3) for w in W],t=[w[0] for w in W]));t+=dur-.1+GAP[pid]
O=dict(dur=round(t,2),seg=seg,lines=L);json.dump(O,open(H+'/timeline.json','w'));open(H+'/timeline.js','w').write('const TL='+json.dumps(O));print('dur',round(t,2))
