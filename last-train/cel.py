"""80s cel anime kit: painted (airbrushed) backgrounds, flat hard-shadowed cels, a separate light layer that blooms, videotape finish.
Frame f has two canvases: f.c = paint/cels, f.e = light only (black = no light). Coordinates are always the full 1320x2868 frame.
Key action and text stay inside y 300..2500 and x 70..1250 (that is also what a 9:16 crop keeps)."""
import skia,numpy as np,math,os,sys,random
W,H=1320,2868;HERE=os.path.dirname(os.path.abspath(__file__))
def rgb(h,a=1.):h=h.lstrip('#');return skia.Color4f(int(h[0:2],16)/255,int(h[2:4],16)/255,int(h[4:6],16)/255,a)
def mix(a,b,t):A,B=rgb(a),rgb(b);return '#%02x%02x%02x'%tuple(int(255*max(0,min(1,x+(y-x)*t))) for x,y in((A.fR,B.fR),(A.fG,B.fG),(A.fB,B.fB)))
def pt(col,a=1.,**k):return skia.Paint(Color4f=rgb(col,a),AntiAlias=True,**k)
def ln(col,w,a=1.):return skia.Paint(Color4f=rgb(col,a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
def svg(s):return skia.Path.Make if 0 else skia.ParsePath.FromSVGString(s) if hasattr(skia,'ParsePath') else None
def poly(pts,close=True):p=skia.Path();p.addPoly([skia.Point(*q) for q in pts],close);return p
def blob(pts,close=True,k=1.):      # smooth curve through points (Catmull-Rom); a point given as (x,y,1) is a sharp corner
    n=len(pts);p=skia.Path();g=lambda i:pts[i%n] if close else pts[max(0,min(n-1,i))];p.moveTo(*pts[0][:2])
    for i in range(n if close else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2);sb=len(b)>2;sc=len(c)>2
        q=(b[0]+(0 if sb else (c[0]-a[0])*k/6),b[1]+(0 if sb else (c[1]-a[1])*k/6));r=(c[0]-(0 if sc else (d[0]-b[0])*k/6),c[1]-(0 if sc else (d[1]-b[1])*k/6));p.cubicTo(*q,*r,*c[:2])
    if close:p.close()
    return p
def oval(x,y,rx,ry):p=skia.Path();p.addOval(skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry));return p
def rect(x,y,w,h,r=0):p=skia.Path();p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r));return p
def lin(x0,y0,x1,y1,stops):return skia.GradientShader.MakeLinear([skia.Point(x0,y0),skia.Point(x1,y1)],[rgb(s[1],s[2] if len(s)>2 else 1).toColor() for s in stops],[s[0] for s in stops])
def rad(x,y,r,stops):return skia.GradientShader.MakeRadial(skia.Point(x,y),r,[rgb(s[1],s[2] if len(s)>2 else 1).toColor() for s in stops],[s[0] for s in stops])
class Frame:
    def __init__(s):s.S=skia.Surface(W,H);s.E=skia.Surface(W,H);s.c=s.S.getCanvas();s.e=s.E.getCanvas();s.c.clear(0xff000000);s.e.clear(0xff000000)
    def both(s,fn):fn(s.c);fn(s.e)
    def save(s):s.c.save();s.e.save()
    def restore(s):s.c.restore();s.e.restore()
    def move(s,x=0,y=0,k=1,rot=0):
        for q in(s.c,s.e):q.translate(x,y);q.rotate(rot);q.scale(k,k)
def grad(f,stops,y0=0,y1=H):f.c.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Shader=lin(0,y0,0,y1,stops),Dither=True))
def air(f,x,y,r,col,a=.5,sy=1.,light=0):     # airbrush puff; light>0 also glows
    for q,b in((f.c,a),(f.e,a*light)):
        if b>0:q.save();q.translate(x,y);q.scale(1,sy);q.drawCircle(0,0,r,skia.Paint(Shader=rad(0,0,r,((0,col,b),(.45,col,b*.55),(1,col,0))),AntiAlias=True));q.restore()
def wash(f,path,stops,x0,y0,x1,y1,blur=0):   # painted (gradient) shape for backgrounds, blocks light behind it
    p=skia.Paint(Shader=lin(x0,y0,x1,y1,stops),AntiAlias=True)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    f.c.drawPath(path,p);f.e.drawPath(path,pt('#000000'))
def cel(f,path,fill,shade=None,line=None,lw=4,off=(-14,-14),hi=None,hioff=None,rim=None,rimoff=(5,-3)):
    """flat cel: hard shadow on the side away from the light. off = direction TOWARD the light. rim = neon/fire edge light colour."""
    c=f.c;f.e.drawPath(path,pt('#000000'));c.drawPath(path,pt(fill))
    def edge(dx,dy,col,a=1):c.save();c.clipPath(path,skia.ClipOp.kIntersect,True);q=skia.Path(path);q.offset(dx,dy);c.clipPath(q,skia.ClipOp.kDifference,True);c.drawPath(path,pt(col,a));c.restore()
    if shade:edge(off[0],off[1],shade)
    if hi:h=hioff or(-off[0]*.45,-off[1]*.45);edge(h[0],h[1],hi)
    if rim:edge(-rimoff[0],-rimoff[1],rim);f.e.save();f.e.clipPath(path,skia.ClipOp.kIntersect,True);q=skia.Path(path);q.offset(-rimoff[0],-rimoff[1]);f.e.clipPath(q,skia.ClipOp.kDifference,True);f.e.drawPath(path,pt(rim,.35));f.e.restore()
    if line:c.drawPath(path,ln(line,lw))
def inside(f,path,fn):f.save();[q.clipPath(path,skia.ClipOp.kIntersect,True) for q in(f.c,f.e)];fn();f.restore()
def light(f,path,col,core='#ffffff',a=1.,blur=0):  # something that shines (window, lamp, eye)
    p=pt(col,a)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    f.c.drawPath(path,p);f.e.drawPath(path,p)
def beam(f,x,y,x1,y1,x2,y2,col,a=.5):     # soft light cone from (x,y) to the edge (x1,y1)-(x2,y2)
    m=((x1+x2)/2,(y1+y2)/2)
    for q,k in((f.c,1),(f.e,.35)):q.drawPath(poly([(x,y),(x1,y1),(x2,y2)]),skia.Paint(Shader=lin(x,y,*m,((0,col,a*k),(1,col,0))),AntiAlias=True,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14)))
def pines(f,y,n,h,cols,seed=1,x0=-60,x1=W+60,var=.5):    # row of painted conifers; cols = (top colour, bottom colour)
    r=random.Random(seed)
    for i in range(n):
        x=x0+(x1-x0)*(i+r.random()*.8)/n;hh=h*(1-var*r.random());w=hh*.2;L=[];R=[];m=9
        for j in range(m):v=j/m;yy=y-hh*(1-v);ww=w*(v+.05)*(1+.25*r.random());L.append((x-ww,yy+hh*.10));L.append((x-ww*.45,yy+hh*.075));R.append((x+ww*(.9+.3*r.random()),yy+hh*.10));R.append((x+ww*.45,yy+hh*.075))
        wash(f,poly([(x,y-hh*1.05)]+R+[(x+w*.2,y+20),(x-w*.2,y+20)]+L[::-1]),((0,cols[0]),(1,cols[1])),0,y-hh,0,y)
def ridge(f,y,amp,cols,seed=1,step=70,depth=900):   # painted mountain ridge line
    r=random.Random(seed);p=[];v=0
    for i in range(int((W+200)/step)+2):v=v*.75+r.uniform(-1,1)*.6;p.append((-100+i*step,y+amp*v))
    q=blob(p,False);q.lineTo(W+200,y+depth);q.lineTo(-200,y+depth);q.close();wash(f,q,((0,cols[0]),(1,cols[1])),0,y-amp,0,y+depth);return p
def moon(f,x,y,r,col='#ffe9c4'):air(f,x,y,r*4.5,col,.30);f.c.drawCircle(x,y,r,pt(col));f.e.drawCircle(x,y,r,pt(col,.45));f.c.drawCircle(x-r*.3,y+r*.2,r*.16,pt(mix(col,'#8f7f9f',.35)));f.c.drawCircle(x+r*.25,y-r*.3,r*.22,pt(mix(col,'#8f7f9f',.25)))
FT={}
def font(name,size):
    if name not in FT:FT[name]=skia.Typeface.MakeFromFile(f'{HERE}/fonts/{name}.ttf')
    return skia.Font(FT[name],size)
def text(f,s,x,y,size,col='#fff4d0',align='c',name='bold',out='#1a0f22',ow=None,glow=None,skew=0,sp=0):   # single line with a thick dark outline
    F=font(name,size);F.setSkewX(-skew);w=F.measureText(s);x=x-(w/2 if align=='c' else w if align=='r' else 0);b=skia.TextBlob(s,F)
    if out:q=ln(out,ow or size*.2);f.c.drawTextBlob(b,x,y,q);f.e.drawTextBlob(b,x,y,ln('#000000',ow or size*.2))
    f.c.drawTextBlob(b,x,y,pt(col) if not hasattr(col,'getColor') else col)
    if glow:f.e.drawTextBlob(b,x,y,pt(glow,.8))
    return w
def caption(f,words,hot=-1,y=1990,size=92):   # words = list of lines, each a list of words; hot = highlighted word index
    i=0
    for k,l in enumerate(words):
        F=font('bold',size);sp=size*.24;w=sum(F.measureText(v) for v in l)+sp*(len(l)-1);x=W/2-w/2
        for v in l:x+=text(f,v,x,y+k*size*1.12,size,'#ffc53d' if i==hot else '#fff4d0','l')+sp;i+=1
def title(f,s,x,y,size,align='c',glow='#ff4fa0'):   # chrome gradient italic title
    F=font('black',size);F.setSkewX(-.2);w=F.measureText(s);X=x-(w/2 if align=='c' else 0);b=skia.TextBlob(s,F);f.c.drawTextBlob(b,X,y,ln('#1a0726',size*.24));f.c.drawTextBlob(b,X,y,ln(glow,size*.10));f.c.drawTextBlob(b,X,y,ln('#1a0726',size*.045));f.e.drawTextBlob(b,X,y,ln(glow,size*.10,.55))
    f.c.drawTextBlob(b,X,y,skia.Paint(AntiAlias=True,Shader=lin(0,y-size*.74,0,y,((0,'#6fc3ff'),(.42,'#eafaff'),(.50,'#ffffff'),(.53,'#5a2a86'),(.72,'#ff6db0'),(1,'#ffd77a')))))
def callout(f,s,sub,x,y,tx,ty,col='#5ff2ff',align='l',size=62):   # explainer label at (x,y) with a neon leader line to the part at (tx,ty)
    F=font('bold',size);w=F.measureText(s);x0=x if align=='l' else x-w;ex=x0+w if align=='l' else x0
    for q,a in((f.c,1),(f.e,.75)):p=skia.Path();p.moveTo(x0-6,y+18);p.lineTo(x0+w+6,y+18);q.drawPath(p,ln(col,5,a));p=skia.Path();p.moveTo((x0+w+6) if tx>x0+w/2 else x0-6,y+18);p.lineTo(tx,ty);q.drawPath(p,ln(col,5,a));q.drawCircle(tx,ty,13,pt(col,a));q.drawCircle(tx,ty,26,ln(col,4,a))
    text(f,s,x0,y,size,'#ffffff','l');text(f,sub,x0,y+18+size*.80,size*.66,'#ffd98a','l',name='semi') if sub else None
def speed(f,cx,cy,n=90,r0=700,col='#ffffff',a=.5,seed=3):   # radial speed lines
    r=random.Random(seed)
    for _ in range(n):t=r.uniform(0,2*math.pi);s=r0*r.uniform(.9,1.5);w=r.uniform(.004,.016);f.c.drawPath(poly([(cx+s*math.cos(t),cy+s*1.5*math.sin(t)),(cx+3500*math.cos(t-w),cy+3500*math.sin(t-w)),(cx+3500*math.cos(t+w),cy+3500*math.sin(t+w))]),pt(col,a*r.uniform(.3,1)))
def finish(f,out=None,tape=1.,seed=0):      # bloom + videotape: chroma bleed, scanlines, soft corners, noise
    import numpy as np
    E=f.E.makeImageSnapshot();w4,h4=W//4,H//4;s=skia.Surface(w4,h4)
    def bl(sig,tint):
        c=s.getCanvas();c.clear(0xff000000);c.drawImageRect(E,skia.Rect.MakeWH(w4,h4),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),skia.Paint(ImageFilter=skia.ImageFilters.Blur(sig,sig)));I=s.makeImageSnapshot();f.c.drawImageRect(I,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(BlendMode=skia.BlendMode.kPlus,ColorFilter=skia.ColorFilters.Blend(rgb(tint).toColor(),skia.BlendMode.kModulate)))
    bl(3,'#b0b0b0');bl(12,'#a08890');bl(38,'#a0604c')
    a=f.S.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3].astype(np.float32);Y=a@np.array([.299,.587,.114],np.float32);C=a-Y[...,None];k=7;K=np.cumsum(np.pad(C,((0,0),(k+3,k-3),(0,0)),mode='edge'),1);C=(K[:,2*k:]-K[:,:-2*k])/(2*k)
    if C.shape[1]!=W:C=C[:,:W]
    y=np.arange(H)[:,None];sl=1-tape*.10*(y%4>=2)*(1-.6*Y/255);v=1-.30*((np.arange(W)[None]/W-.5)**2*1.6+(y/H-.5)**2*1.8);n=np.random.default_rng(seed).normal(0,2.6*tape,(H//2,W//2)).repeat(2,0).repeat(2,1);a=np.clip(((Y+n)[...,None]+C*1.08)*(sl*v)[...,None]+3,0,255).astype(np.uint8)
    if out:from PIL import Image;Image.fromarray(a).save(out,quality=93)
    return a
def test(fn,out,w=660):    # draw one shot and save it (plus a small preview for looking at)
    f=Frame();fn(f);a=finish(f,out);from PIL import Image;Image.fromarray(a).resize((w,int(w*H/W)),3).save(out.rsplit('.',1)[0]+'-s.jpg',quality=88)
