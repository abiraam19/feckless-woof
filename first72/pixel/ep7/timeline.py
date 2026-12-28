"""Cleans each voice clip (keeps every word's full ending, tightens odd silences inside sentences) into dub2/, then times the film."""
import json,os,numpy as np,soundfile as sf,script as M
from scipy.ndimage import uniform_filter1d as uf
H=os.path.dirname(os.path.abspath(__file__));os.makedirs(H+'/dub2',exist_ok=True)
GAP=dict(n1=2.5,n2=1.5,e1=1.0,n3=2.2,n4=.8,e2=2.6,n5=.8,n6=4.1,n7=7.2,e3=8.4,n8=6.2,r1=.9,n9=1.5,n10=2.0,n11=5.4,n14=2.6,n15=5.6)
HOLD=dict(n1=.5,n2=.5,e1=.5,n3=.5,n4=.5,e2=.4,n5=.5,n6=.6,n7=.5,e3=.3,n8=.5,r1=.6,n9=.5,n10=.5,n11=.55,n14=.6,n15=.6)
EXTRA=dict(n1={'turned.':2.0,'tracks,':.35},n2={'away.':.7,'waist.':.7,'them.':.7},e1={'you.':.7},n3={'nurse.':.6,'fever.':.7,'hours.':.8},n4={'rest.':.7},n5={'first.':.7,'hands.':.7,'takes.':.6},n6={'feet.':.9},n8={'gate.':.7,'steel.':.6,'side.':.8},r1={'Mara.':.9,'sorry.':.8},n10={'him.':.7},n11={'gate.':.6,'house.':.8,'train.':1.1},n14={'softly.':1.2},n15={'down.':.7})
import difflib,re
NUM={'60':'sixty','10':'ten','6':'six','3':'three','2':'two','214':'twofourteen','12':'twelve','40':'forty','4':'four','36':'thirtysix','72':'seventytwo','mr':'mister','24':'twentyfour','48':'fortyeight','1':'one','100':'onehundred','mr':'mister'};nr=lambda w:NUM.get(re.sub('[^a-z0-9]','',w.lower()),re.sub('[^a-z0-9]','',w.lower()))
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
KEEP=2.6;t=1.25;L=[];seg=[]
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
    if pid=='e1':      # a voice message on a phone: a little narrow, still clear; it stops dead when the line drops
        from scipy.signal import butter,sosfilt
        g=np.abs(y).max();q=sosfilt(butter(2,[260,4200],'band',fs=sr,output='sos'),y);y=(.75*q/np.abs(q).max()+.3*y/g)*g*.9
    sf.write(f'{H}/dub2/{pid}.wav',y,sr)
    mp=lambda s:max(0,(min(s*sr,z0)-a0-sum(min(max(s*sr-a,0),b-a) for a,b in cuts))/sr);W=[(w[0],mp(w[1]),mp(w[2])) for w in W];dur=len(y)/sr
    seg.append(dict(p=pid,s=0,e=dur,at=t));L.append(dict(id=ls[0][0],text=' '.join(w[0] for w in W),a=round(t,3),b=round(t+dur-.1,3),w=[round(t+w[1],3) for w in W],e=[round(t+w[2],3) for w in W],t=[w[0] for w in W]));t+=dur-.1+GAP[pid]
O=dict(dur=round(t,2),seg=seg,lines=L);json.dump(O,open(H+'/timeline.json','w'));open(H+'/timeline.js','w').write('const TL='+json.dumps(O));print('dur',round(t,2))
