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
CAPY=dict(map3d=2110,fire=2050,family=2050,tower=2120,dawn=2120)     # caption height per shot when the default (1990) would cover something
# captions: up to 4 words / 22 letters per page, breaking at punctuation
PG=[]
WEAK=set('the a an and of to we she so i in at on her his is are was who by when this there two one just for then into quarter got it they dead steam hundred'.split())
def share(w,c,n):      # split a clause into n pages of similar length, never ending a page on a word that belongs to the next
    if n==1:return [c]
    import itertools
    T=sum(len(x)+1 for x in w)/n;best=min((sum((sum(len(w[j])+1 for j in range(a,b))-T)**2 for a,b in zip((0,)+k,k+(len(c),)))+sum(60*(w[b-1].lower() in WEAK) for b in k)+sum(200*(b-a==1) for a,b in zip((0,)+k,k+(len(c),))),k) for k in itertools.combinations(range(1,len(c)),n-1))[1]
    return [c[a:b] for a,b in zip((0,)+best,best+(len(c),))]
for l in J['lines']:
    W_=l['text'].split();cl=[[]]
    for i,w in enumerate(W_):
        cl[-1].append(i)
        if w[-1] in '.?!,':cl.append([])
    q=[]
    for c in cl:       # each clause is shared out evenly, so no word is left alone on its own page
        if not c:continue
        n=max(1,-(-len(c)//5),math.ceil(sum(len(W_[j])+1 for j in c)/27));q+=share([W_[j] for j in c],c,n)
    r=[]
    for c in q:
        if r and len(c)==1 and len(r[-1])<4 and W_[r[-1][-1]][-1]==',':r[-1]=r[-1]+c
        else:r.append(c)
    q=r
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
    E=f.E.makeImageSnapshot();w4,h4=W//4,H//4;lin_=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear);L1=skia.SamplingOptions(skia.FilterMode.kLinear);R4=skia.Rect.MakeWH(w4,h4)
    def sm(w,h,src,sig):s=skia.Surface(w,h);c=s.getCanvas();c.clear(0xff000000);c.drawImageRect(src,skia.Rect.MakeWH(w,h),lin_,skia.Paint(ImageFilter=skia.ImageFilters.Blur(sig,sig)) if sig else None);return s.makeImageSnapshot()
    q=sm(w4,h4,E,0);acc=skia.Surface(w4,h4);c=acc.getCanvas();c.clear(0xff000000)
    for I,tint in((sm(w4,h4,q,3),'#b0b0b0'),(sm(w4//2,h4//2,q,6),'#a08890'),(sm(w4//4,h4//4,q,9.5),'#a0604c')):c.drawImageRect(I,R4,L1,skia.Paint(BlendMode=skia.BlendMode.kPlus,ColorFilter=skia.ColorFilters.Blend(rgb(tint).toColor(),skia.BlendMode.kModulate)))
    f.c.drawImageRect(acc.makeImageSnapshot(),skia.Rect.MakeWH(W,H),L1,skia.Paint(BlendMode=skia.BlendMode.kPlus))
    a=f.S.toarray(colorType=skia.kRGBA_8888_ColorType);Y=a[...,0]*np.float32(.2126)+a[...,1]*np.float32(.7152)+a[...,2]*np.float32(.0722)
    s2=skia.Surface(W//2,H//2);s2.getCanvas().drawImageRect(f.S.makeImageSnapshot(),skia.Rect.MakeWH(W//2,H//2),skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(ImageFilter=skia.ImageFilters.Blur(1.3,.01)));h=s2.toarray(colorType=skia.kRGBA_8888_ColorType)
    y2=h[...,0]*np.float32(.2126)+h[...,1]*np.float32(.7152)+h[...,2]*np.float32(.0722);U=(h[...,2]-y2)*np.float32(1.07/1.8556);V=(h[...,0]-y2)*np.float32(1.07/1.5748);U*=_V[::2,::2];V*=_V[::2,::2]     # colour runs a little sideways, as on tape
    Y+=_NZ[seed%5];Y*=(1-.10*_SL*(1-Y*np.float32(.6/255)))*_V;Y+=3
    if glitch>0:
        r=np.random.default_rng(seed)
        for _ in range(int(3+9*glitch)):
            y=int(r.integers(0,H//2-45))*2;k=int(r.integers(4,45))*2;q=int(r.normal(0,35*glitch));Y[y:y+k]=np.roll(Y[y:y+k],q*2,1);U[y//2:(y+k)//2]=np.roll(U[y//2:(y+k)//2],q,1);V[y//2:(y+k)//2]=np.roll(V[y//2:(y+k)//2],q,1)
        g=int(8*glitch);U=np.roll(U,-g,1);V=np.roll(V,g,1)
    q=lambda x,k,o:np.clip(x*np.float32(k)+np.float32(o),0,255).astype(np.uint8)
    return q(Y.clip(0,255),219/255,16.5),q(U,224/255,128.5),q(V,224/255,128.5)
def rgbim(p):      # planes -> RGB, for looking at stills
    Y,U,V=[x.astype(np.float32) for x in p];Y=(Y-16)*255/219;U=((U-128)*255/224).repeat(2,0).repeat(2,1);V=((V-128)*255/224).repeat(2,0).repeat(2,1);return np.clip(np.stack([Y+1.5748*V,Y-.1873*U-.4681*V,Y+1.8556*U],2),0,255).astype(np.uint8)
GLITCH=[(h['t'],.16) for h in json.load(open(HERE+'/hits.json')) if h['k']>=.8] if os.path.exists(HERE+'/hits.json') else []     # tape tears on the biggest hits
def shot_at(T):return next(s for s in reversed(SH) if T>=s[2]-1e-6)
def frame(n,cap=True):
    T=n/FPS;nm,mod,a,b=shot_at(T);f=Frame();getattr(importlib.import_module(mod),nm)(f,T-a,b-a,Key(a))
    if cap:captions(f,T,CAPY.get(nm,1990))
    g=max([1-abs(T-x)/w for x,w in GLITCH if abs(T-x)<w] or [0]);return tape(f,n,g)
if __name__=='__main__':
    from PIL import Image
    v=sys.argv[1]
    if v=='list':[print(f'{n:9s} {m} {a:7.2f} -> {b:7.2f}  {b-a:5.2f}s  lines',*[l['id'] for l in J['lines'] if a<=l['a']<b]) for n,m,a,b in SH]
    elif v=='still':s=next(s for s in SH if s[0]==sys.argv[2]);import time;t=time.time();Image.fromarray(rgbim(frame(int((s[2]+float(sys.argv[3]))*FPS)))).resize((660,1434),3).save(sys.argv[4] if len(sys.argv)>4 else f'/tmp/bf/{s[0]}.jpg',quality=88);print(round(time.time()-t,2),'s')
    elif v=='sheet':       # n moments of a shot side by side
        s=next(s for s in SH if s[0]==sys.argv[2]);k=int(sys.argv[3]) if len(sys.argv)>3 else 5;S_=Image.new('RGB',(k*440,956));import time;t=time.time()
        for i in range(k):S_.paste(Image.fromarray(rgbim(frame(int((s[2]+(s[3]-s[2])*(i+.5)/k)*FPS)))).resize((436,948),3),(i*440,0))
        S_.save(f'/tmp/bf/{s[0]}.jpg',quality=88);print(s[0],f'{s[3]-s[2]:.1f}s long,',round((time.time()-t)/k,2),'s per frame')
    elif v=='chunk':
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','yuv420p','-color_range','tv','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-threads','2','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart','-f','mp4',o+'.part'],stdin=subprocess.PIPE)
        for n in range(a,b):[p.stdin.write(x.tobytes()) for x in frame(n)]
        p.stdin.close();assert p.wait()==0;os.rename(o+'.part',o)
