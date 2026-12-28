"""Cleans each voice clip (keeps every word's full ending, tightens odd silences inside sentences) into dub2/, then times the film."""
import json,os,numpy as np,soundfile as sf,script as M
from scipy.ndimage import uniform_filter1d as uf
H=os.path.dirname(os.path.abspath(__file__));os.makedirs(H+'/dub2',exist_ok=True)
GAP=dict(n1=.85,e1=1.75,n2=.75,n3=.55,n4=1.55,r1=1.35,n5=4.3)
FIX=dict(n1=[('6,','six,'),('once,','once.'),('then','Then'),('left','left.'),('and','And')],e1=[("don't—","don't"),("don't-","don't")],n2=[('again,','again.'),('and','And'),('ring,','ring.'),('two','Two')],n3=[('Mr.','Mister'),('hours,','hours.'),('but','But')],n4=[('anyway,','anyway.'),('and','And'),('stopped,','stopped.'),('hands','Hands'),('glass,','glass.'),('listening.','Listening.')],r1=[('off!','off.')],n5=[('6','Six'),('66','Sixty-six'),('go!','go.')])
HOLD=dict(n1=.6,e1=.4,n2=.6,n3=.6,n4=.6,r1=.75,n5=.7)
EXTRA=dict(n1={'dead.':1.45,'once.':.8},n2={'him.':1.35,'ring.':1.4,'what?':.8},n3={'phone.':1.5,'her.':.5},n4={'anyway.':1.75,'stopped.':1.2,'glass.':.9},r1={'Mara.':.9,'you.':1.0})
KEEP=2.6;t=.12;L=[];seg=[]
for pid,ref,_,ls in M.PASS:
    W=[]
    for w in json.load(open(f'{H}/dub/{pid}.json'))['words']:
        if w[0][0] in ',.':W[-1]=[W[-1][0]+w[0],W[-1][1],w[2]]
        else:W.append(list(w))
    for i,w in enumerate(W):
        for a,b in FIX.get(pid,[]):
            if w[0]==a and (a!='it' or i==1):w[0]=b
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
    if pid in('r1',):      # the voice in the radio: narrow, a little torn, still easy to understand
        from scipy.signal import butter,sosfilt
        g=np.abs(y).max();q=sosfilt(butter(3,[320,3400],'band',fs=sr,output='sos'),y);q=np.tanh(3*q/g);n=np.random.default_rng(3).normal(size=len(y))*.012;y=(.8*q/np.abs(q).max()+.25*y/g+sosfilt(butter(2,[900,4000],'band',fs=sr,output='sos'),n))*g*.85
    if pid=='e1':      # a voice message on a phone: a little narrow, still clear; it stops dead when the line drops
        from scipy.signal import butter,sosfilt
        g=np.abs(y).max();q=sosfilt(butter(2,[260,4200],'band',fs=sr,output='sos'),y);y=(.75*q/np.abs(q).max()+.3*y/g)*g*.9
    sf.write(f'{H}/dub2/{pid}.wav',y,sr)
    mp=lambda s:max(0,(min(s*sr,z0)-a0-sum(min(max(s*sr-a,0),b-a) for a,b in cuts))/sr);W=[(w[0],mp(w[1]),mp(w[2])) for w in W];dur=len(y)/sr
    seg.append(dict(p=pid,s=0,e=dur,at=t));L.append(dict(id=ls[0][0],text=' '.join(w[0] for w in W),a=round(t,3),b=round(t+dur-.1,3),w=[round(t+w[1],3) for w in W],e=[round(t+w[2],3) for w in W],t=[w[0] for w in W]));t+=dur-.1+GAP[pid]
O=dict(dur=round(t,2),seg=seg,lines=L);json.dump(O,open(H+'/timeline.json','w'));open(H+'/timeline.js','w').write('const TL='+json.dumps(O));print('dur',round(t,2))
