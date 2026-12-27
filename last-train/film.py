"""Last Train, the whole film. Shots live in sa.py..se.py as name(f,t,d,K): t = seconds into the shot, d = its length,
K(line,i=0) = shot time when word i of that line is spoken, K.e(line) = when the line ends. film.py cuts them together, adds captions and tape.
usage: film.py still <shot> <t> [out.jpg] | sheet <shot> [n] | chunk <first frame> <last frame> <out.mp4> | list"""
import json,re,subprocess,importlib
from cel import *
FPS=24
CUT=[ # shot, module, first line, lead seconds before that line
('hook','sb','a1',None),('cab','sa','b1',.35),('highway','sc','b3',.15),('run','sb','b5',.25),('exploded','sb','c1',.45),('map3d','sc','d1',.4),('forest','sb','e1',.35),('bridge','sc','e2',.25),('climb','sc','e4',.35),
('supplies','sb','f1',.5),('stare','sa','g1',.5),('tower','sc','g2',.3),('brake','sb','g4',.3),('reach','sa','h1',.6),('fire','sd','i1',.6),('talk','sd','j1',.25),('plan','sc','k1',.45),('yard','sd','k3',.35),('roof','sb','l1',.3),('valve','sd','l2',.25),('wheels','sb','l3',.4),
('family','sd','m1',.5),('dawn','sc','m2',.3),('ears','sa','n1',.45),('behind','sc','n2',.35),('end','sc','n3',.3)]
J=json.load(open(HERE+'/timeline.json'));LN={l['id']:l for l in J['lines']};D=J['dur'];NF=int(D*FPS)
SH=[]
for i,(n,m,l,q) in enumerate(CUT):SH.append([n,m,0. if q is None else round((LN[l]['a']-q)*FPS)/FPS,D])
for a,b in zip(SH,SH[1:]):a[3]=b[2]
class Key:
    def __init__(s,t0):s.t0=t0
    def __call__(s,l,i=0):w=LN[l]['w'];return w[min(i,len(w)-1)]-s.t0
    def e(s,l):return LN[l]['b']-s.t0
CAPY=dict()     # caption height per shot when the default (1990) would cover something
# captions: up to 4 words / 22 letters per page, breaking at punctuation
PG=[]
for l in J['lines']:
    W_=l['text'].split();c=[];pg=[]
    for i,w in enumerate(W_):
        c.append(i)
        if w[-1] in '.?!,' or len(c)==5 or (len(c)>=3 and sum(len(W_[j]) for j in c)>17):pg.append(c);c=[]
    if c:pg.append(c)
    q=[]
    for c in pg:
        if q and len(c)==1 and len(q[-1])<4 and W_[q[-1][-1]][-1] not in '.?!':q[-1]=q[-1]+c
        else:q.append(c)
    for k,c in enumerate(q):PG.append((l['w'][c[0]]-.06,l['w'][q[k+1][0]]-.06 if k+1<len(q) else l['b']+.28,[W_[j] for j in c],[l['w'][j] for j in c],l['id']))
for i in range(len(PG)-1):PG[i]=(PG[i][0],min(PG[i][1],PG[i+1][0]),*PG[i][2:])
JUNE=('h1','j1','j3','l1')
def captions(f,T,y):
    for a,b,W_,S,l in PG:
        if a<=T<b:
            hot=max([i for i,s in enumerate(S) if T>=s-.05] or [0]);n=len(W_);L=sum(map(len,W_))+n;rows=[W_] if L<=20 else [W_[:(n+1)//2],W_[(n+1)//2:]];u=min(1,(T-a)/.12);k=1+.10*(1-u)**2;size=100;yy=y-(56 if len(rows)>1 else 0);i=0;f.c.save();f.c.translate(W/2,y);f.c.scale(k,k);f.c.translate(-W/2,-y)
            for r,ro in enumerate(rows):
                F=font('bold',size);sp=size*.24;w=sum(F.measureText(v) for v in ro)+sp*(len(ro)-1);x=W/2-w/2
                for v in ro:x+=text(f,v,x,yy+r*112,size,('#ff8fb0' if l in JUNE else '#ffc53d') if i==hot else ('#ffe6f0' if l in JUNE else '#fff4d0'),'l')+sp;i+=1
            f.c.restore();return
_yg=np.arange(H,dtype=np.float32)[:,None];_V=1-.30*((np.arange(W,dtype=np.float32)[None]/W-.5)**2*1.6+(_yg/H-.5)**2*1.8);_SL=(_yg%4>=2).astype(np.float32);_NZ=[np.random.default_rng(i).normal(0,2.4,(H//2,W//2)).astype(np.float32).repeat(2,0).repeat(2,1) for i in range(5)]
def tape(f,seed,glitch=0.):      # same look as cel.finish, written for speed; glitch 0..1 tears the picture
    E=f.E.makeImageSnapshot();w4,h4=W//4,H//4;s=skia.Surface(w4,h4);lin_=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear);c=s.getCanvas()
    for sig,tint in((3,'#b0b0b0'),(12,'#a08890'),(38,'#a0604c')):
        if sig>20:
            s2=skia.Surface(w4//4,h4//4);c2=s2.getCanvas();c2.clear(0xff000000);c2.drawImageRect(E,skia.Rect.MakeWH(w4//4,h4//4),lin_,skia.Paint(ImageFilter=skia.ImageFilters.Blur(sig/4,sig/4)));I=s2.makeImageSnapshot()
        else:c.clear(0xff000000);c.drawImageRect(E,skia.Rect.MakeWH(w4,h4),lin_,skia.Paint(ImageFilter=skia.ImageFilters.Blur(sig,sig)));I=s.makeImageSnapshot()
        f.c.drawImageRect(I,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(BlendMode=skia.BlendMode.kPlus,ColorFilter=skia.ColorFilters.Blend(rgb(tint).toColor(),skia.BlendMode.kModulate)))
    a=f.S.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3].astype(np.float32);Y=a[...,0]*.299+a[...,1]*.587+a[...,2]*.114;C=a[:,::2]-Y[:,::2,None];C=(C+np.roll(C,1,1)+np.roll(C,2,1)+np.roll(C,-1,1))*.27;C=C.repeat(2,1)
    m=(1-.10*_SL*(1-.6*Y/255))*_V;a=((Y+_NZ[seed%5])[...,None]+C)*m[...,None]+3
    if glitch>0:
        r=np.random.default_rng(seed)
        for _ in range(int(3+9*glitch)):y=int(r.integers(0,H-90));h=int(r.integers(8,90));a[y:y+h]=np.roll(a[y:y+h],int(r.normal(0,70*glitch)),1)
        g=int(14*glitch);a[...,0]=np.roll(a[...,0],g,1);a[...,2]=np.roll(a[...,2],-g,1)
    return np.clip(a,0,255).astype(np.uint8)
GLITCH=[]     # (film time, length) of tape tears
def shot_at(T):return next(s for s in reversed(SH) if T>=s[2]-1e-6)
def frame(n,cap=True):
    T=n/FPS;nm,mod,a,b=shot_at(T);f=Frame();getattr(importlib.import_module(mod),nm)(f,T-a,b-a,Key(a))
    if cap:captions(f,T,CAPY.get(nm,1990))
    g=max([1-abs(T-x)/w for x,w in GLITCH if abs(T-x)<w] or [0]);return tape(f,n,g)
if __name__=='__main__':
    from PIL import Image
    v=sys.argv[1]
    if v=='list':[print(f'{n:9s} {m} {a:7.2f} -> {b:7.2f}  {b-a:5.2f}s  lines',*[l['id'] for l in J['lines'] if a<=l['a']<b]) for n,m,a,b in SH]
    elif v=='still':s=next(s for s in SH if s[0]==sys.argv[2]);import time;t=time.time();Image.fromarray(frame(int((s[2]+float(sys.argv[3]))*FPS))).resize((660,1434),3).save(sys.argv[4] if len(sys.argv)>4 else f'/tmp/bf/{s[0]}.jpg',quality=88);print(round(time.time()-t,2),'s')
    elif v=='sheet':       # n moments of a shot side by side
        s=next(s for s in SH if s[0]==sys.argv[2]);k=int(sys.argv[3]) if len(sys.argv)>3 else 5;S_=Image.new('RGB',(k*440,956));import time;t=time.time()
        for i in range(k):S_.paste(Image.fromarray(frame(int((s[2]+(s[3]-s[2])*(i+.5)/k)*FPS))).resize((436,948),3),(i*440,0))
        S_.save(f'/tmp/bf/{s[0]}.jpg',quality=88);print(s[0],f'{s[3]-s[2]:.1f}s long,',round((time.time()-t)/k,2),'s per frame')
    elif v=='chunk':
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-threads','2','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-movflags','+faststart','-f','mp4',o+'.part'],stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename(o+'.part',o)
