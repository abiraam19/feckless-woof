"""Real 3D space for every shot. Units are METRES: x right, y up, z away from the camera's start side. Nothing is sized by eye.
True sizes (the only ones allowed): man 1.80, June 1.68, Moss 0.62 at the shoulder (0.95 to the ear tips), the dead 1.75, rail gauge 1.44, driving wheel 1.40 across,
car floor 1.20 above the rail, door 2.0 high, cab roof 3.9, chimney top 4.3, engine 8.2 long, tender 4.4, car 11.5, platform 1.0 high, pine 14-22, trestle deck 43, fire tower 26."""
from cel import *
def v3(*a):return np.array(a,float)
class Cam:
    def __init__(s,pos,look,fov=50,cy=H*.5,roll=0):      # fov = vertical field of view over the full 2868 px; cy = screen height of the look point
        s.p=v3(*pos);f=v3(*look)-s.p;s.f=f/np.linalg.norm(f);r=np.cross(v3(0,1,0),s.f);s.r=r/np.linalg.norm(r);s.u=np.cross(s.f,s.r);s.k=H/2/math.tan(math.radians(fov/2));s.cy=cy
        if roll:c,q=math.cos(math.radians(roll)),math.sin(math.radians(roll));s.r,s.u=s.r*c+s.u*q,s.u*c-s.r*q
    def view(s,P):d=v3(*P)-s.p;return np.array([d@s.r,d@s.u,d@s.f])
    def scr(s,q):return (W/2+s.k*q[0]/q[2],s.cy-s.k*q[1]/q[2])
    def pr(s,P):q=s.view(P);z=max(q[2],.05);return (W/2+s.k*q[0]/z,s.cy-s.k*q[1]/z,q[2])      # screen x, y, depth in metres
    def ppm(s,P):return s.k/max(.05,s.view(P)[2])                                                # pixels per metre at that place
def clip(Q,n=.25):
    o=[]
    for i,a in enumerate(Q):
        b=Q[(i+1)%len(Q)]
        if a[2]>=n:o.append(a)
        if (a[2]>=n)!=(b[2]>=n):t=(n-a[2])/(b[2]-a[2]);o.append(a+(b-a)*t)
    return o
class Space:
    """collects things, then draws far to near. sun = direction TOWARD the light. fog=(colour, start m, end m)."""
    def __init__(s,f,cam,sun=(-.5,.8,-.4),fog=None,dark=.45,line='#120a20'):s.f=f;s.c=cam;L=v3(*sun);s.sun=L/np.linalg.norm(L);s.fog=fog;s.dark=dark;s.line=line;s.L=[]
    def fogged(s,col,d):return col if not s.fog else mix(col,s.fog[0],max(0,min(.96,(d-s.fog[1])/(s.fog[2]-s.fog[1]))))
    def add(s,d,fn):s.L.append((d,len(s.L),fn))
    def shade(s,col,n,two=True):k=float(n@s.sun);return col if k>.45 else mix(col,'#0a0420',s.dark*.55) if k>.0 else mix(col,'#0a0420',s.dark)      # three flat cel tones
    def path(s,P):
        Q=clip([s.c.view(p) for p in P]);return (poly([s.c.scr(q) for q in Q]),min(q[2] for q in Q),sum(q[2] for q in Q)/len(Q)) if len(Q)>2 else None
    def face(s,P,col,lw=.012,glow=None,flat=False,cull=True,d=None,line=True,now=False):   # polygon, counter-clockwise seen from outside; glow = it shines
        P=[v3(*p) for p in P];n=np.cross(P[1]-P[0],P[2]-P[0]);l=np.linalg.norm(n);n=n/l if l else n
        if cull and n@(s.c.p-P[0])<=0:
            return
        r=s.path(P)
        if not r:return
        p,_,m=r;c=s.fogged(col if (flat or glow) else s.shade(col,n if n@(s.c.p-P[0])>0 else -n),m);w=max(1.2,min(6,lw*s.c.k/m))
        def dr():s.f.c.drawPath(p,pt(c));s.f.e.drawPath(p,pt(glow or '#000000',.9 if glow else 1));line and s.f.c.drawPath(p,ln(s.fogged(s.line,m),w))
        dr() if now else s.add(d or m,dr)
    def solid(s,faces,col,d=None,**k):    # convex solid: list of faces, drawn together at the depth of its centre
        C=sum(v3(*p) for f in faces for p in f)/sum(len(f) for f in faces);D=d or float(np.linalg.norm(C-s.c.p));cs=col if isinstance(col,(list,tuple)) else [col]*len(faces)
        def dr():
            for fc,c in zip(faces,cs):
                P=[v3(*p) for p in fc];n=np.cross(P[1]-P[0],P[2]-P[0])
                if n@(sum(P)/len(P)-C)<0:P=P[::-1]
                s.face(P,c,now=True,**k)
        s.add(D,dr)
    def box(s,a,b,col,T=None,**k):
        T=T or(lambda *p:p);x,y,z=zip(a,b);q=lambda i,j,l:T(x[i],y[j],z[l]);s.solid([[q(0,0,0),q(1,0,0),q(1,1,0),q(0,1,0)],[q(0,0,1),q(1,0,1),q(1,1,1),q(0,1,1)],[q(0,0,0),q(0,1,0),q(0,1,1),q(0,0,1)],[q(1,0,0),q(1,1,0),q(1,1,1),q(1,0,1)],[q(0,1,0),q(1,1,0),q(1,1,1),q(0,1,1)],[q(0,0,0),q(1,0,0),q(1,0,1),q(0,0,1)]],col,**k)
    def tube(s,a,b,r0,r1,col,T=None,n=16,cap=None,**k):    # cylinder or cone from a to b
        T=T or(lambda *p:p);a,b=v3(*a),v3(*b);w=(b-a)/np.linalg.norm(b-a);u=np.cross(w,v3(0,1,0) if abs(w[1])<.9 else v3(1,0,0));u/=np.linalg.norm(u);v=np.cross(w,u);R=lambda c,r:[T(*(c+r*(math.cos(t)*u+math.sin(t)*v))) for t in np.linspace(0,2*math.pi,n,endpoint=False)];A,B=R(a,r0),R(b,r1)
        s.solid([[A[i],A[(i+1)%n],B[(i+1)%n],B[i]] for i in range(n)]+[A,B],[col]*n+[cap or col]*2,line=False,**k);
        for c,q in((A,a),(B,b)):s_=[v3(*p) for p in c];nrm=np.cross(s_[1]-s_[0],s_[2]-s_[0]);out=v3(*T(*q))-v3(*T(*((a+b)/2)));nrm=nrm if nrm@out>0 else -nrm;C=sum(s_)/n;vis=nrm@(s.c.p-C)>0;r=s.path(c);r and vis and s.add(float(np.linalg.norm((v3(*T(*a))+v3(*T(*b)))/2-s.c.p))-.001,lambda r=r:s.f.c.drawPath(r[0],ln(s.fogged(s.line,r[2]),max(1.2,min(5,.012*s.c.k/r[2])))))
    def line3(s,P,col,w=.05,glow=0,d=None,minw=2.,a=1.):     # 3D polyline, width in metres
        Q=[s.c.view(p) for p in P]
        for p,q in zip(Q,Q[1:]):
            if p[2]<.25 and q[2]<.25:continue
            if p[2]<.25:p=p+(q-p)*((.25-p[2])/(q[2]-p[2]))
            if q[2]<.25:q=q+(p-q)*((.25-q[2])/(p[2]-q[2]))
            m=(p[2]+q[2])/2;A,B=s.c.scr(p),s.c.scr(q);wa=max(minw,w*s.c.k/p[2])/2;wb=max(minw,w*s.c.k/q[2])/2;L=math.hypot(B[0]-A[0],B[1]-A[1]) or 1;nx,ny=-(B[1]-A[1])/L,(B[0]-A[0])/L
            pp=poly([(A[0]+nx*wa,A[1]+ny*wa),(A[0]-nx*wa,A[1]-ny*wa),(B[0]-nx*wb,B[1]-ny*wb),(B[0]+nx*wb,B[1]+ny*wb)]);s.add(d if d is not None else m,lambda pp=pp,m=m:(s.f.c.drawPath(pp,pt(s.fogged(col,m) if not glow else col,a)),s.f.e.drawPath(pp,pt(col,glow) if glow else pt('#000000'))))
    def stand(s,P,fn,d=0):       # a drawn figure standing at world point P: fn(f, screen x, screen y of the feet, pixels per metre). Size follows from distance only.
        x,y,z=s.c.pr(P)
        if z>.4:s.add(z+d,lambda:fn(s.f,x,y,s.c.k/z))
    def pine(s,x,z,h=17,y=0,cols=('#2a2050','#120c2c'),seed=1):
        q=s.c.pr((x,y,z))
        if q[2]>1.5:c=[s.fogged(k,q[2]) for k in cols];s.add(q[2],lambda:pines(s.f,q[1],1,h*s.c.k/q[2],c,seed,q[0]-.01,q[0]+.01,0))
    def ground(s,col0,col1,y=0,near='#0a0718'):      # flat ground to the horizon, drawn first
        hz=s.c.pr(s.c.p+v3(s.c.f[0],0,s.c.f[2])*900-v3(0,s.c.p[1]-y,0))[1];wash(s.f,rect(-10,hz,W+20,H-hz+20),((0,col0),(.35,col1),(1,near)),0,hz,0,H);return hz
    def track(s,T,l0,l1,y=0,step=.62,rail='#c9b6d8',tie='#3c2840',glow=0):   # ties and rails along the train's own axis
        for l in np.arange(l0,l1,step):s.box((l-.11,y-.22,-1.25),(l+.11,y-.06,1.25),tie,T,d=float(np.linalg.norm(v3(*T(l,y,0))-s.c.p))+4)
        n=max(2,int((l1-l0)/3));[s.line3([T(l0+(l1-l0)*i/n,y,w) for i in range(n+1)],rail,.075,glow) for w in(-.72,.72)]
    def draw(s):
        for _,_,fn in sorted(s.L,key=lambda q:(-q[0],q[1])):fn()
        s.L=[]
def heading(x,y,z,deg):      # train-local (l forward, y up, w to its left) -> world. deg 0 = facing +x (right), -90 = toward the camera (-z), 90 = away
    c,q=math.cos(math.radians(deg)),math.sin(math.radians(deg));return lambda l,h,w:(x+l*c-w*q,y+h,z+l*q+w*c)
NV,DR,BR_,RD,GR='#34406c','#1c2040','#d8a648','#b03a36','#6f6a80'
def train3d(S,T,cars=1,door=False,lit='#ffd27a',lamp=True,pal={},white=False,parts=None,wheel=None,coal=1.):
    """the engine: front of the plow at l=0, everything behind it is negative l; rail top y=0. white=True: plain white scale model (for projection). returns lamp screen position
    wheel = metres rolled so far (turns wheels and rods). coal = how full the tender is, 0..1.
    parts: subset of plow chassis boiler cab tender car. Pieces of one section are painted in a fixed order worked out from where the camera is, so they never flicker."""
    base=dict(boiler=NV,cab='#3a4676',roof='#7a3038',red=RD,brass=BR_,dark=DR,car='#7c2f3a',steel=GR,coal='#17121f');c=lambda k:('#b4b0c0' if k in('dark','coal') else '#e9e6ee') if white else pal.get(k,base[k]);on=lambda k:parts is None or k in parts
    f=S.f;dist=lambda l,y,w:float(np.linalg.norm(v3(*T(l,y,w))-S.c.p));O=v3(*T(0,0,0));ax=[v3(*T(*e))-O for e in((1,0,0),(0,1,0),(0,0,1))];cl,ch,cw=[float((S.c.p-O)@a) for a in ax];ns=1 if cw>0 else -1      # camera in train space; ns = near side
    st=[0,0.]
    def sect(l,y=2):st[0]=dist(l,y,0);st[1]=0
    def o():st[1]+=.004;return st[0]-st[1]
    X=lambda a,b,k,**q:S.box(a,b,c(k) if len(k)<7 and k[0]!='#' else k,T,d=o(),**q)
    lw=lambda m,w=.012:max(1.2,min(6,w*S.c.k/m));inkc=S.line if not white else '#6e6a80'
    def tub(a,b,r0,r1,k,cap=None,n=18,ends=True):
        a,b=v3(*a),v3(*b);w=(b-a)/np.linalg.norm(b-a);u=np.cross(w,v3(0,1,0) if abs(w[1])<.9 else v3(1,0,0));u/=np.linalg.norm(u);v=np.cross(w,u);R=lambda q,r:[T(*(q+r*(math.cos(t)*u+math.sin(t)*v))) for t in np.linspace(0,2*math.pi,n,endpoint=False)];A,B=R(a,r0),R(b,r1)
        F=[[A[i],A[(i+1)%n],B[(i+1)%n],B[i]] for i in range(n)]+([A,B] if ends else []);C=(v3(*T(*a))+v3(*T(*b)))/2;D=o()
        def edge():
            for P in F:
                P3=[v3(*p) for p in P];nn=np.cross(P3[1]-P3[0],P3[2]-P3[0]);nn=nn if nn@(sum(P3)/len(P3)-C)>0 else -nn
                if nn@(S.c.p-P3[0])>0:
                    r=S.path(P)
                    if r:f.c.drawPath(r[0],ln(S.fogged(inkc,r[2]),2*lw(r[2])))
        S.add(D,edge);col=c(k);S.solid(F,[col]*n+[c(cap or k)]*2,d=D-.0005,line=False)
        for q,e in(((A,a),(B,b)) if ends else ()):
            P3=[v3(*p) for p in q];out=v3(*T(*e))-C
            if out@(S.c.p-v3(*T(*e)))>0:
                r=S.path(q);r and S.add(D-.001,lambda r=r:f.c.drawPath(r[0],ln(S.fogged(inkc,r[2]),lw(r[2]))))
    def quad(P,col,glow=None,**q):S.face([T(*p) for p in P],col,glow=glow,cull=False,d=o(),**q)
    def edge3(P,col,w=.03,minw=1.2):S.line3([T(*p) for p in P],col,w,minw=minw,d=o())
    def decal(P4,s,col,name='black'):        # text painted on a flat side: corners top-left, top-right, bottom-right, bottom-left
        q=[S.c.pr(T(*p)) for p in P4]
        if min(z[2] for z in q)<.4:return
        def dr():
            F=font(name,100);w=F.measureText(s);M=skia.Matrix();M.setPolyToPoly([skia.Point(0,0),skia.Point(w,0),skia.Point(w,76),skia.Point(0,76)],[skia.Point(z[0],z[1]) for z in q]);f.c.save();f.c.concat(M);f.c.drawString(s,0,74,F,pt(S.fogged(col,q[0][2])));f.c.restore()
        S.add(o(),dr)
    def whl(l,r,side,k='red',n=10,rot=.3):      # spoked wheel, side = -1 / +1
        rot=rot-(wheel or 0)/r
        w=side*(.62 if r<.6 else .68);D=o();cir=lambda rr,ww:[T(l+rr*math.cos(t),r+rr*math.sin(t),ww) for t in np.linspace(0,2*math.pi,22,endpoint=False)];face=w+(.13*side if (cw-w)*side>0 else 0);back=2*w+.13*side-face
        def dr():
            r0=S.path(cir(r,face))
            if not r0 or not S.path(cir(r*.27,face)) or not S.path(cir(r*.13,face)) or not S.path(cir(r*.86,face)) or S.c.pr(T(l,r,face))[2]<.4:return
            m=r0[2];g=lambda q:S.fogged(q,m);z=S.c.k/m
            for i in range(4):
                p=S.path(cir(r,back+(face-back)*i/3));p and(f.e.drawPath(p[0],pt('#000000')),f.c.drawPath(p[0],pt(g(mix(c('steel'),'#0a0420',.5)))),f.c.drawPath(p[0],ln(g(inkc),lw(m))) if i==0 else None)
            f.c.drawPath(r0[0],pt(g(mix(c('steel'),'#ffffff',.18))));f.c.drawPath(r0[0],ln(g(inkc),lw(m)));q=S.path(cir(r*.86,face));f.c.drawPath(q[0],pt(g('#140d22' if not white else '#8a869a')))
            H_=S.c.pr(T(l,r,face));wd=max(1.5,r*.10*z)
            for i in range(n):a=rot+i*2*math.pi/n;p=S.c.pr(T(l+r*.86*math.cos(a),r+r*.86*math.sin(a),face));f.c.drawLine(H_[0],H_[1],p[0],p[1],ln(g(c(k)),wd))
            f.c.drawPath(q[0],ln(g(c(k)),max(1.5,r*.08*z)));p=S.path(cir(r*.27,face));f.c.drawPath(p[0],pt(g(c(k))));f.c.drawPath(p[0],ln(g(inkc),lw(m)));p=S.path(cir(r*.13,face));f.c.drawPath(p[0],pt(g(c('brass'))))
        S.add(D,dr)
    # ---------- engine: far wheels, frame, near wheels, boards, cab / boiler, plow (order flips when seen from behind)
    def plow():
        P=[T(*p) for p in((-.95,.18,-1.25),(-.95,.18,1.25),(0,.12,0),(-.95,1.02,-1.25),(-.95,1.02,1.25),(-.62,1.0,0))];S.solid([[P[0],P[2],P[5],P[3]],[P[1],P[2],P[5],P[4]],[P[0],P[1],P[4],P[3]],[P[3],P[4],P[5]]],c('red'),d=o())
        for s in(-1,1) if cl>-.5 else(ns,):
            nn=np.cross(v3(-.95,.18,s*1.25)-v3(0,.12,0),v3(-.62,1.,0)-v3(0,.12,0));nn=nn if nn[0]>0 else -nn
            if nn@(v3(cl,ch,cw)-v3(0,.12,0))>0:[edge3([(-.95*t,.16,s*1.25*t),(-.62-.33*t,1.01,s*1.25*t)],c('dark') if not white else '#a8a4b6',.055) for t in(.1,.28,.46,.64,.82,.97)];edge3([(0,.12,0),(-.95,.18,s*1.25)],'#c8c2d8' if not white else '#a8a4b6',.07)
        X((-1.25,.75,-1.4),(-.95,1.15,1.4),'red')
        if cl>-.95:[quad([(-.945,.82,w-.08),(-.945,.82,w+.08),(-.945,1.08,w+.08),(-.945,1.08,w-.08)],c('brass'),line=False) for w in(-1.2,1.2)]
    def rods(rod):
        if wheel is None:X((-6.5,.52,ns*.9-.05),(-3.3,.66,ns*.9+.05),rod);X((-4.95,.60,ns*1.0-.04),(-2.7,.74,ns*1.0+.04),rod);return
        a=-wheel/.7;px,py=.3*math.cos(a),.3*math.sin(a);X((-6.55+px,.62+py,ns*.9-.05),(-3.35+px,.78+py,ns*.9+.05),rod);q=ns*1.01
        for l in(-6.4,-4.95,-3.5):quad([(l+px+.11*math.cos(z),.7+py+.11*math.sin(z),ns*.96) for z in np.linspace(0,6.28,12,endpoint=False)],c('brass'))
        x0,y0,x1,y1=-4.95+px,.7+py,-3.05+px,.87;X((-3.4,.8,ns*1.0-.03),(-2.65,.94,ns*1.0+.03),'steel');quad([(x0-.09,y0-.08,q),(x1,y1-.055,q),(x1,y1+.055,q),(x0-.09,y0+.08,q)],rod)
    def chassis():
        [whl(l,r,-ns,n=8 if r<.6 else 12) for l,r in sorted(((-1.95,.42),(-3.5,.7),(-4.95,.7),(-6.4,.7)),key=lambda q:-abs(q[0]-cl))];X((-8.0,.72,-.55),(-1.2,1.05,.55),'red');X((-2.7,.55,-ns*1.05-.24),(-1.75,1.2,-ns*1.05+.24),'steel')
        [whl(l,r,ns,n=8 if r<.6 else 12) for l,r in sorted(((-1.95,.42),(-3.5,.7),(-4.95,.7),(-6.4,.7)),key=lambda q:-abs(q[0]-cl))]
        rod='#d8d4e4' if not white else '#cfcbd8';rods(rod);X((-2.7,.55,ns*1.05-.26),(-1.75,1.2,ns*1.05+.26),'steel');quad([(-2.6,.62,ns*1.315),(-1.85,.62,ns*1.315),(-1.85,.74,ns*1.315),(-2.6,.74,ns*1.315)],c('brass'),line=False)
    def boiler():
        X((-6.4,1.42,-1.32),(-1.35,1.5,1.32),'dark');tub((-6.4,2.3,0),(-1.35,2.3,0),.82,.82,'boiler','dark',22);[tub((l-.05,2.3,0),(l+.05,2.3,0),.845,.845,'brass',n=22,ends=False) for l in sorted((-2.75,-4.4,-6.0),key=lambda q:-abs(q-cl))]
        def top(l):
            if l==-2.1:tub((l,3.02,0),(l,3.85,0),.2,.24,'dark');tub((l,3.85,0),(l,4.3,0),.26,.46,'dark','coal')
            elif l==-4.4:X((l-.05,3.05,-.2),(l+.05,3.5,-.14),'steel');X((l-.05,3.05,.14),(l+.05,3.5,.2),'steel');tub((l,3.18,0),(l,3.42,0),.17,.09,'brass',n=12)
            elif l==-1.4:X((-1.7,3.02,-.26),(-1.15,3.5,.26),'dark')
            else:r=.36 if l==-3.6 else .32;tub((l,3.02,0),(l,3.42,0),r,r*.9,'brass',n=14);tub((l,3.42,0),(l,3.6,0),r*.9,r*.35,'brass',n=14)
        [top(l) for l in sorted((-1.4,-2.1,-3.6,-4.4,-5.2),key=lambda q:-abs(q-cl))];edge3([(-6.3,2.72,ns*.80),(-1.6,2.72,ns*.80)],'#d8d4e4' if not white else '#a8a4b6',.045)
        if cl>-1.35:
            tub((-1.35,2.3,0),(-1.22,2.3,0),.66,.58,'steel');[quad([(-1.215,2.3+.5*math.sin(a)-.03,.5*math.cos(a)-.03),(-1.215,2.3+.5*math.sin(a)-.03,.5*math.cos(a)+.03),(-1.215,2.3+.5*math.sin(a)+.03,.5*math.cos(a)+.03),(-1.215,2.3+.5*math.sin(a)+.03,.5*math.cos(a)-.03)],'#c9b48a' if not white else '#a8a4b6',line=False) for a in np.arange(0,6.28,.52)];tub((-1.22,2.3,0),(-1.14,2.3,0),.12,.1,'brass',n=10)
    def cab():
        X((-8.15,1.25,-1.4),(-6.4,3.7,1.4),'cab');g='#cfcad8' if white else lit;gl=None if white else lit
        if cl>-6.4:[(quad([(-6.39,2.72,w-.26),(-6.39,2.72,w+.26),(-6.39,3.42,w+.26),(-6.39,3.42,w-.26)],g,gl)) for w in(-1.05,1.05)]
        w=ns*1.41
        if abs(cw)>1.4:quad([(-7.8,2.45,w),(-6.8,2.45,w),(-6.8,3.4,w),(-7.8,3.4,w)],g,gl);edge3([(-7.3,2.45,w*1.004),(-7.3,3.4,w*1.004)],inkc,.05);a,b=((-7.75,-6.8) if ns<0 else(-6.8,-7.75));decal([(a,2.22,w*1.004),(b,2.22,w*1.004),(b,1.5,w*1.004),(a,1.5,w*1.004)],'79','#ffd98a' if not white else '#bdb9ca')
        X((-8.4,3.7,-1.55),(-6.2,3.9,1.55),'roof')
    if any(on(k) for k in('plow','chassis','boiler','cab')):
        sect(-4.2);q=[('chassis',chassis),('cab',cab),('boiler',boiler)] if cl>-6.4 else [('chassis',chassis),('boiler',boiler),('cab',cab)];q=q+[('plow',plow)] if cl>-1.2 else [('plow',plow)]+q
        for k,fn in q:
            if on(k):fn()
    if on('tender'):
        sect(-10.8);[whl(l,.44,-ns,n=8) for l in(-9.4,-10.4,-11.4,-12.3)];X((-12.9,.8,-.55),(-8.7,1.0,.55),'red');[whl(l,.44,ns,n=8) for l in(-9.4,-10.4,-11.4,-12.3)];X((-13.0,1.0,-1.3),(-8.6,2.6,1.3),'boiler');w=ns*1.31
        if abs(cw)>1.3 and not white:
            [quad([(l,y,w),(l+.05,y,w),(l+.05,y+.05,w),(l,y+.05,w)],'#c9b48a',line=False) for l in np.arange(-12.9,-8.7,.35) for y in(1.08,2.47)]
            for a,b,y0,y1,t in((-12.6,-11.3,1.35,2.2,.06),(-10.3,-9.2,1.3,2.25,-.05)):quad([(a,y0,w*1.01),(b,y0+t,w*1.01),(b-.04,y1+t,w*1.01),(a+.05,y1,w*1.01)],'#7c6a62');[quad([(l,y,w*1.02),(l+.07,y,w*1.02),(l+.07,y+.07,w*1.02),(l,y+.07,w*1.02)],'#c9b48a',line=False) for l in(a+.1,b-.17) for y in(y0+.1,y1-.14)]
        
        if coal>=.99:X((-12.8,2.6,-1.15),(-8.8,2.8,1.15),'coal');X((-12.1,2.8,-.8),(-9.5,3.0,.8),'coal')
        else:quad([(-12.85,2.61,-1.15),(-8.75,2.61,-1.15),(-8.75,2.61,1.15),(-12.85,2.61,1.15)],'#07050e')
        r=random.Random(5)
        L=[(r.uniform(-12.6,-9.0),r.uniform(-1.0,1.0),r.uniform(.14,.26),r.random()*3) for _ in range(46)][:max(0,int(46*coal))]
        for l,w_,s,a in sorted(L,key=lambda q:-dist(q[0],3,q[1])):
            y=2.78-.25*(1-coal)+.22*max(0,1-abs(l+10.8)/1.5)*(abs(w_)<.8);c_,s_=math.cos(a),math.sin(a);S.box((-s,-s*.6,-s),(s,s*.9,s*.8),'#2a2436' if not white else c('coal'),lambda x,yy,z,l=l,w_=w_,y=y:T(l+x*c_-z*s_,y+yy+.25*x,w_+x*s_+z*c_),d=o())
    if on('car'):
        for i in range(cars):
            g0=-13.6-12.2*i;sect(g0-5.7);[whl(g0+l,.44,-ns,n=8) for l in(-1.3,-2.5,-9.0,-10.2)];X((g0-11.3,.85,-1.2),(g0-.2,1.1,1.2),'dark');[whl(g0+l,.44,ns,n=8) for l in(-1.3,-2.5,-9.0,-10.2)];X((g0-11.5,1.1,-1.4),(g0,3.55,1.4),'car');w=ns*1.41
            if abs(cw)>1.4:
                [edge3([(l,1.12,w),(l,3.5,w)],mix(c('car'),'#0a0420',.35) if not white else '#c4c0ce',.025,1) for l in np.arange(g0-11.2,g0-.1,.42)]
                for l in(-1.2,-2.7,-8.6,-10.1):
                    q=[(g0+l-.5,2.1,w*1.004),(g0+l+.5,2.1,w*1.004),(g0+l+.5,3.0,w*1.004),(g0+l-.5,3.0,w*1.004)];quad(q,'#cfcad8' if white else lit,None if white else lit);not white and [edge3([(g0+l-.55,y,w*1.01),(g0+l+.55,y+.08,w*1.01)],'#6a4a3c',.13) for y in(2.3,2.68)]
                if door:quad([(g0-6.8,1.2,w*1.004),(g0-4.7,1.2,w*1.004),(g0-4.7,3.2,w*1.004),(g0-6.8,3.2,w*1.004)],'#ff9a48','#ff9a48')
            X((g0-11.7,3.55,-1.55),(g0+.2,3.8,1.55),'dark' if not white else 'roof')
    p=S.c.pr(T(-1.14,3.26,0));fw=v3(*T(1,0,0))-O;face=(S.c.p-v3(*T(-1.1,3.2,0)))@fw>0
    if lamp and on('boiler') and p[2]>.3 and not white:r=.2*S.c.k/p[2];S.add(dist(-4.2,2,0)-1.2,lambda:(air(f,p[0],p[1],r*7,'#ffe9b0',.6,light=.5),light(f,oval(p[0],p[1],r if face else r*.5,r),'#fff6dc')))
    return p
def dead(f,X,Y,k,seed=0,pose='reach',flip=1,rim='#ff5a4a',body='#1a1230'):     # one of the dead, 1.75 m, feet at (X,Y), k = pixels per metre. pose: reach, walk, climb
    try:from people3 import dead as D
    except ImportError:D=None
    if D:return D(f,X,Y,k,seed,pose,flip,rim,body)
    import places;places.zombie(f,X,Y,1.75*k,seed,body=body,rim=rim,flip=flip,climb=pose=='climb')
