"""Sculpts the dinosaurs: smooth bodies blended from tapered limbs, a skeleton, skin weights and painted hides. Units are metres, facing +z."""
import sys;sys.path.append('/tmp/sk')
import numpy as np,json,os
from skimage.measure import marching_cubes
rng=np.random.default_rng(5)
def cap(b,p,r,q,s,sx=1.,k=None):return('c',b,np.array(p,float),r,np.array(q,float),s,sx,k)
def ell(b,c,r,k=None,rx=0):return('e',b,np.array(c,float),np.array(r,float),rx,None,1,k)
def sd(pr,X):
    t=pr[0]
    if t=='c':
        _,b,p,r,q,s,sx,_=pr;c=(p[0]+q[0])/2 if abs(p[0]-q[0])<1e-6 else 0;Y=X.copy();Y[...,0]=(Y[...,0]-p[0])/sx+p[0];d=q-p;h=np.clip(((Y-p)@d)/(d@d+1e-9),0,1);return (np.linalg.norm(Y-p-h[...,None]*d,axis=-1)-(r+(s-r)*h))*min(1,sx)
    _,b,c,r,rx,*_=pr;Y=X-c
    if rx:
        cs,sn=np.cos(rx),np.sin(rx);y=Y[...,1]*cs+Y[...,2]*sn;z=-Y[...,1]*sn+Y[...,2]*cs;Y=np.stack([Y[...,0],y,z],-1)
    k0=np.linalg.norm(Y/r,axis=-1);k1=np.linalg.norm(Y/(r*r),axis=-1)+1e-9;return k0*(k0-1)/k1
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def mir(L):
    o=[]
    for p in L:
        o.append(p)
        if p[1].endswith('L'):
            q=list(p);q[1]=p[1][:-1]+'R';q[2]=p[2]*np.array([-1,1,1]);
            if p[0]=='c':q[4]=p[4]*np.array([-1,1,1])
            o.append(tuple(q))
    return o
def noise(P,f,s=0):
    x=P*f+s;return (np.sin(x[:,0]*1.7+1.3*np.sin(x[:,1]*1.1))+np.sin(x[:,1]*2.1+1.7*np.sin(x[:,2]*.9))+np.sin(x[:,2]*1.9+1.1*np.sin(x[:,0]*1.4+x[:,1])))/3
def cone(p,d,r,h,n=6,flat=1.):
    p=np.array(p,float);d=np.array(d,float);d/=np.linalg.norm(d);u=np.cross(d,[0.3,1,.2]);u/=np.linalg.norm(u);v=np.cross(d,u);V=[p+r*(np.cos(a)*u+flat*np.sin(a)*v) for a in np.linspace(0,2*np.pi,n,endpoint=False)]+[p+d*h];return np.array(V),np.array([[i,(i+1)%n,n] for i in range(n)])
def horn(p,d,r,h,bend=(0,0,0),n=8,m=6):
    p=np.array(p,float);d=np.array(d,float)/np.linalg.norm(d);b=np.array(bend,float);V=[];F=[]
    for j in range(m+1):
        t=j/m;c=p+d*h*t+b*h*t*t;w=d+2*b*t;w/=np.linalg.norm(w);u=np.cross(w,[0.3,1,.25]);u/=np.linalg.norm(u);v=np.cross(w,u);rr=max(r*(1-t)**.8,.004)
        for a in np.linspace(0,2*np.pi,n,endpoint=False):V.append(c+rr*(np.cos(a)*u+np.sin(a)*v))
        if j<m:
            for i in range(n):a0=j*n+i;a1=j*n+(i+1)%n;F+=[[a0,a1,a0+n],[a1,a1+n,a0+n]]
    return np.array(V),np.array(F)
def ball(c,r,n=8,m=6):
    V=[];F=[]
    for j in range(m+1):
        for i in range(n):a=np.pi*j/m;b=2*np.pi*i/n;V.append(np.array(c)+r*np.array([np.sin(a)*np.cos(b),np.cos(a),np.sin(a)*np.sin(b)]))
    for j in range(m):
        for i in range(n):a0=j*n+i;a1=j*n+(i+1)%n;F+=[[a0,a1,a0+n],[a1,a1+n,a0+n]]
    return np.array(V),np.array(F)
def slab(pts,t,ax):   # a flat plate with a thick middle: outline points, thickness along ax
    P=np.array(pts,float);c=P.mean(0);n=len(P);a=np.array(ax,float);V=np.concatenate([P,[c+a*t],[c-a*t]]);F=[[i,(i+1)%n,n] for i in range(n)]+[[(i+1)%n,i,n+1] for i in range(n)];return V,np.array(F)
OUT={};BIN=bytearray()
def shell(prims,ym,up,step,k,paint,gum=(.30,.055,.05)):   # half a mouth: a blended lump cut flat along the bite line, wet and red inside
    lo=np.min([np.minimum(p[2],p[4] if p[0]=='c' else p[2])-(max(p[3],p[5]) if p[0]=='c' else max(p[3])) for p in prims],0)-step*3;hi=np.max([np.maximum(p[2],p[4] if p[0]=='c' else p[2])+(max(p[3],p[5]) if p[0]=='c' else max(p[3])) for p in prims],0)+step*3
    n=np.ceil((hi-lo)/step).astype(int)+1;X=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*step for i in range(3)],indexing='ij'),-1)
    def f(X):
        d=None
        for p in prims:e=sd(p,X);d=e if d is None else smin(d,e,p[7] or k)
        return np.maximum(d,(ym(X[...,2])-X[...,1])*(1 if up else -1))
    V,F,_,_=marching_cubes(f(X),0,spacing=(step,)*3);V=V+lo;fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);N=np.zeros_like(V)
    for q in range(3):np.add.at(N,F[:,q],fn)
    N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;g=np.stack([f(V+np.eye(3)[i]*step*.5)-f(V-np.eye(3)[i]*step*.5) for i in range(3)],-1)
    if (g*N).sum()<0:N=-N;F=F[:,::-1]
    m=(np.abs(V[:,1]-ym(V[:,2]))<step*.8)&((N[:,1]<-.55) if up else (N[:,1]>.55));C=paint(V,N);C[m]=np.array(gum)*(.7+.5*rng.random(m.sum()))[:,None];return (V,F),C
def build(name,bones,prims,parts,paint,step,k,sig):
    names=[b[0] for b in bones];pos=np.array([b[2] for b in bones],float);prims=mir(prims);lo=np.full(3,1e9);hi=-lo
    for p in prims:
        if p[0]=='c':m=max(p[3],p[5]);lo=np.minimum(lo,np.minimum(p[2],p[4])-m);hi=np.maximum(hi,np.maximum(p[2],p[4])+m)
        else:m=max(p[3]);lo=np.minimum(lo,p[2]-p[3]*1.05);hi=np.maximum(hi,p[2]+p[3]*1.05)
    lo-=step*3;hi+=step*3;n=np.ceil((hi-lo)/step).astype(int)+1;ax=[lo[i]+np.arange(n[i])*step for i in range(3)];X=np.stack(np.meshgrid(*ax,indexing='ij'),-1)
    def field(X):
        d=None
        for p in prims:
            e=sd(p,X);d=e if d is None else smin(d,e,p[7] or k)
        return d
    d=field(X);V,F,_,_=marching_cubes(d,0,spacing=(step,)*3);V=V+lo;F=F[:,::-1] if True else F
    # lower limit: feet stand on the ground
    V[:,1]=np.maximum(V[:,1],0.0 if name!='ptera' else -9)
    e=step*.6;N=np.stack([field(V+np.eye(3)[i]*e)-field(V-np.eye(3)[i]*e) for i in range(3)],-1);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    f0=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);flip=(f0*N[F[:,0]]).sum(1).mean()<0
    if flip:F=F[:,::-1]
    # skin: how close each point is to each bone's flesh
    W=np.full((len(V),len(names)),1e3)
    for p in prims:
        i=names.index(p[1]);W[:,i]=np.minimum(W[:,i],sd(p,V))
    W=np.exp(-(W-W.min(1)[:,None])/sig);I=np.argsort(-W,axis=1)[:,:4];w=np.take_along_axis(W,I,1);w[w<.02]=0;w/=w.sum(1)[:,None]
    # soft shading in the folds
    ao=np.clip(field(V+N*step*3.5)/(step*3.5),0,1)*.45+.55
    C=paint(V,N)*ao[:,None]
    Vs,Ns,Cs,Is,Ws,Fs=[V],[N],[C],[I],[w],[F];c0=len(V)
    for g,b,col in parts:
        v,f=g;fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);vn=np.zeros_like(v)
        for q in range(3):np.add.at(vn,f[:,q],fn)
        c=v.mean(0)
        if ((v[f].mean(1)-c)*fn).sum()<0:f=f[:,::-1];vn=-vn
        vn/=np.linalg.norm(vn,axis=1)[:,None]+1e-9;bi=np.zeros((len(v),4),int);bw=np.zeros((len(v),4))
        if isinstance(b,str):bi[:,0]=names.index(b);bw[:,0]=1
        else:
            for q,(bn,fw) in enumerate(b):bi[:,q]=names.index(bn);bw[:,q]=fw(v)
            bw/=bw.sum(1)[:,None]+1e-9
        Vs.append(v);Ns.append(vn);Cs.append(np.tile(col,(len(v),1)) if not callable(col) and np.ndim(col)==1 else col if not callable(col) else col(v));Is.append(bi);Ws.append(bw);Fs.append(f+c0);c0+=len(v)
    V=np.concatenate(Vs).astype('<f4');N=np.concatenate(Ns).astype('<f4');C=np.concatenate(Cs).clip(0,1).astype('<f4');I=np.concatenate(Is).astype('<u2');W=np.concatenate(Ws).astype('<f4');F=np.concatenate(Fs).astype('<u4')
    o={}
    for key,a in(('p',V),('n',N),('c',C),('i',I),('w',W),('f',F)):
        while len(BIN)%4:BIN.append(0)
        o[key]=[len(BIN),int(a.size)];BIN.extend(a.tobytes())
    OUT[name]=dict(bones=[[b[0],b[1],list(map(float,b[2]))] for b in bones],**o);print(name,len(V),'verts',len(F),'tris',np.round(V.min(0),1),np.round(V.max(0),1))
c3=lambda *a:np.array(a,float)
def hide(back,belly,yb,yt,stripe=None,sf=3.,sa=.5,spot=0,f=2.,zs=1.):
    def g(V,N):
        n=noise(V,f);h=np.clip((V[:,1]-yb)/(yt-yb),0,1);m=np.clip(h*.75+N[:,1]*.35+.12+n*.10,0,1)[:,None];c=c3(*belly)*(1-m)+c3(*back)*m;c=c*(1+.16*n+.10*noise(V,f*4,9))[:,None]
        if stripe is not None:s=np.clip((np.sin(V[:,2]*sf+1.6*noise(V,f*.7,3)*2)-.35)*2.4,0,1)*np.clip((h-.25)*2,0,1)*np.clip(N[:,1]+.75,0,1);c=c*(1-sa*s)[:,None]+c3(*stripe)*(sa*s)[:,None]
        if spot:q=np.clip((noise(V,f*3.4,4)-.42)*6,0,1)*np.clip(h*1.6,0,1);c=c*(1-spot*q)[:,None]
        return c
    return g
IV=c3(.72,.63,.46);DK=c3(.035,.03,.028)
def teeth(b,x,y0,y1,z0,z1,n,h,dn,r):
    o=[]
    for s in(-1,1):
        for i in range(n):t=i/(n-1);w=x*(1-.55*t**2);o.append((cone([s*w,y0+(y1-y0)*t,z0+(z1-z0)*t],[0,dn,.12],r,h*(.75+.5*np.sin(t*5+1)**2),5),b,IV))
    return o
def eyes(b,x,y,z,r,col=(.75,.45,.05)):return [(ball([s*x,y,z],r),b,c3(*col)) for s in(-1,1)]+[(ball([s*(x+r*.62),y,z+r*.15],r*.55),b,DK) for s in(-1,1)]
def claws(L,r,h,col=DK):return [(cone([s*p[0],p[1],p[2]],[s*d[0],d[1],d[2]],r,h,6),b+('L' if s>0 else 'R'),col) for b,p,d in L for s in(1,-1)]
def theropod(hip,L):pass
# ---------------- Tyrannosaurus rex: 12.3 m, hips 3.6 m
def biped(name,s,q,paint,step,k,sig,extra=lambda s:([],[]),jaw=True):
    # q: dictionary of proportions, already in metres
    B=[('root',-1,(0,q['hy'],0)),('spine','root',q['sp']),('chest','spine',q['ch']),('neck1','chest',q['n1']),('neck2','neck1',q['n2']),('head','neck2',q['hd']),('jaw','head',q['jw'])]
    T_=q['tail']
    for i in range(1,len(T_)-1):B.append((f'tail{i}','root' if i==1 else f'tail{i-1}',T_[i][:3]))
    for S,x in(('L',1),('R',-1)):
        m=lambda p:(p[0]*x,p[1],p[2]);B+=[('thigh'+S,'root',m(q['leg'][0])),('shin'+S,'thigh'+S,m(q['leg'][1])),('meta'+S,'shin'+S,m(q['leg'][2])),('foot'+S,'meta'+S,m(q['leg'][3])),('arm'+S,'chest',m(q['arm'][0])),('fore'+S,'arm'+S,m(q['arm'][1]))]
    P=[cap('root',(0,q['hy'],-.3*s),q['r'][0],(0,q['sp'][1],q['sp'][2]*.6),q['r'][1],q['sx']),cap('spine',(0,q['sp'][1],q['sp'][2]*.5),q['r'][1],q['ch'],q['r'][2],q['sx']),cap('chest',q['ch'],q['r'][2],q['n1'],q['r'][3],q['sx']),cap('neck1',q['n1'],q['r'][3],q['n2'],q['r'][4],.92),cap('neck2',q['n2'],q['r'][4],q['hd'],q['r'][5],.92)]
    for i in range(len(T_)-1):P.append(cap(f'tail{max(1,i)}' if i else 'root',T_[i][:3],T_[i][3],T_[i+1][:3],T_[i+1][3],.88))
    g,rr=q['leg'],q['lr'];P+=[cap('thighL',g[0],rr[0],g[1],rr[1],.72),cap('shinL',(g[1]),rr[1]*.96,g[2],rr[2],.9),cap('metaL',g[2],rr[2]*.95,g[3],rr[3])]
    for a in(-.42,0,.42):P.append(cap('footL',g[3],rr[3]*.95,(g[3][0]+np.sin(a)*q['toe'],rr[4]*.8,g[3][2]+np.cos(a)*q['toe']),rr[4],k=k*.4))
    a,ar=q['arm'],q['ar'];P+=[cap('armL',a[0],ar[0],a[1],ar[1],k=k*.6),cap('foreL',a[1],ar[1],a[2],ar[2],k=k*.4)]
    pr,pa=extra(s);f=g[3];pa=pa+claws([('foot',(f[0]+np.sin(t)*(q['toe']+rr[4]*.5),rr[4]*.75,f[2]+np.cos(t)*(q['toe']+rr[4]*.5)),(np.sin(t),-.35,np.cos(t))) for t in(-.42,0,.42)],rr[4]*.62,rr[4]*1.9)+claws([('fore',(a[2][0]+o,a[2][1]-ar[2]*.6,a[2][2]+ar[2]*.5),(o*2,-.8,.7)) for o in q.get('fing',(-.03,.03))],ar[2]*.5,ar[2]*q.get('fl',2.4))
    build(name,B,P+pr,pa,paint,step,k,sig)
REXH=hide((.17,.125,.085),(.40,.32,.23),4.2,5.3,(.075,.055,.042),1.9,.5,.25,1.6)
def jawset(sk,jw,ym,step,k,paint,xw,z0,z1,nt,h,r,tong):
    a,ca=shell(sk,ym,True,step,k,paint);b,cb=shell(jw,ym,False,step,k,paint);o=[(a,'head',ca),(b,'jaw',cb)]
    for s in(-1,1):
        for i in range(nt):
            t=i/(nt-1);z=z0+(z1-z0)*t;x=s*xw(z);q=.62+.55*np.sin(np.pi*min(1,t*1.15))**1.2;y=float(ym(np.array(z)))
            o.append((cone([x*.87,y+h*.12,z],[s*.05,-1,-.10],r*q*1.15,h*q*1.18,6),'head',IV))
            if i%1==0 and i<nt-1:zz=z+(z1-z0)/(nt-1)*.5;o.append((cone([s*xw(zz)*.80,float(ym(np.array(zz)))-h*.10,zz],[s*.03,1,-.08],r*q,h*q*.85,6),'jaw',IV))
    p,w,l,th=tong;V,F=ball((0,0,0),1,10,8);V=V*np.array([w,th,l])+np.array(p);o.append(((V,F),'jaw',c3(.42,.12,.11)));return o
def xr(s):
    ym=lambda z:4.735-.055*(z-3.9)+.05*np.sin((z-3.9)*3.1)
    sk=[cap('head',(0,5.06,3.72),.50,(0,4.98,4.32),.43,.86),cap('head',(0,4.96,4.32),.42,(0,4.86,5.22),.30,.72),cap('head',(0,5.20,4.35),.17,(0,5.06,5.22),.16,.95),ell('head',(.31,5.36,4.16),(.10,.10,.24),.09),ell('head',(-.31,5.36,4.16),(.10,.10,.24),.09),ell('head',(.35,4.98,3.74),(.17,.36,.30),.14),ell('head',(-.35,4.98,3.74),(.17,.36,.30),.14),ell('head',(.13,5.09,5.32),(.07,.05,.08),.06),ell('head',(-.13,5.09,5.32),(.07,.05,.08),.06)]
    jw=[cap('jaw',(0,4.74,3.72),.36,(0,4.68,4.40),.30,1.02),cap('jaw',(0,4.68,4.40),.30,(0,4.64,5.16),.235,.92),ell('jaw',(0,4.52,4.95),(.17,.14,.28),.10)]
    xw=lambda z:np.interp(z,[4.0,4.4,4.9,5.25,5.44],[.335,.305,.255,.195,.09])
    P=jawset(sk,jw,ym,.042,.12,REXH,xw,4.05,5.42,13,.165,.036,((0,4.68,4.55),.15,.55,.07))
    P+=eyes('head',.375,5.24,4.20,.070)+[(ball([s*.150,5.10,5.405],.024),'head',DK) for s in(-1,1)]
    return [],P
biped('rex',1,dict(hy=3.55,sp=(0,3.65,1.0),ch=(0,3.75,1.9),n1=(0,4.15,2.65),n2=(0,4.62,3.15),hd=(0,4.95,3.6),jw=(0,4.66,3.72),r=(1.0,1.02,1.0,.74,.60,.52),sx=.80,tail=[(0,3.55,-.4,.92),(0,3.50,-1.4,.72),(0,3.42,-2.7,.52),(0,3.40,-4.0,.35),(0,3.48,-5.3,.20),(0,3.62,-6.9,.05)],leg=[(.52,3.35,.05),(.66,2.10,.62),(.62,1.00,-.32),(.62,.26,.12)],lr=(.80,.45,.23,.21,.13),toe=.62,arm=[(.48,3.20,2.42),(.60,2.82,2.36),(.54,2.72,2.68)],ar=(.15,.10,.07),fl=2.2),hide((.17,.125,.085),(.44,.36,.26),1.6,4.9,(.075,.055,.042),1.9,.62,.25,.9),.082,.30,.13,xr)
# ---------------- Velociraptor, the film kind: 4 m long, 1.8 m tall
RAPH=hide((.30,.155,.07),(.60,.45,.28),1.62,1.86,(.06,.035,.03),13,.6,0,5)
def xv(s):
    ym=lambda z:1.742-.05*(z-1.1)
    sk=[cap('head',(0,1.81,1.0),.115,(0,1.795,1.16),.092,.84),cap('head',(0,1.79,1.16),.086,(0,1.755,1.50),.050,.72),ell('head',(.068,1.872,1.13),(.026,.024,.06),.02),ell('head',(-.068,1.872,1.13),(.026,.024,.06),.02),ell('head',(.075,1.79,1.02),(.04,.075,.07),.03),ell('head',(-.075,1.79,1.02),(.04,.075,.07),.03)]
    jw=[cap('jaw',(0,1.74,1.01),.078,(0,1.725,1.18),.060,1.0),cap('jaw',(0,1.725,1.18),.060,(0,1.715,1.47),.042,.9)]
    xw=lambda z:np.interp(z,[1.1,1.25,1.4,1.52],[.066,.054,.041,.018]);P=[];HD=jawset(sk,jw,ym,.0105,.028,RAPH,xw,1.13,1.52,11,.036,.0085,((0,1.728,1.22),.030,.13,.014))
    sick=[(horn((x*.17,.13,.20),(0,.75,.55),.026,.17,(0,-.9,.35),6,5),b,DK) for x,b in((1,'footL'),(-1,'footR'))]
    return P,HD+eyes('head',.082,1.835,1.15,.024,(.85,.62,.08))+sick
biped('raptor',.33,dict(hy=1.12,sp=(0,1.16,.28),ch=(0,1.24,.52),n1=(0,1.40,.72),n2=(0,1.62,.84),hd=(0,1.78,.98),jw=(0,1.73,1.02),r=(.225,.225,.215,.15,.10,.10),sx=.76,tail=[(0,1.12,-.1,.20),(0,1.13,-.42,.14),(0,1.15,-.85,.090),(0,1.18,-1.3,.062),(0,1.23,-1.8,.040),(0,1.30,-2.45,.014)],leg=[(.13,1.05,.02),(.18,.68,.24),(.17,.38,-.12),(.17,.085,.02)],lr=(.20,.105,.055,.050,.034),toe=.17,arm=[(.14,1.08,.62),(.21,.88,.58),(.17,.83,.82)],ar=(.060,.042,.034),fing=(-.025,0,.025),fl=2.8),hide((.30,.155,.07),(.62,.47,.30),.35,1.75,(.06,.035,.03),13,.88,0,3.2),.030,.085,.040,xv)
def xg(s):
    P=[cap('head',(0,2.62,1.12),.085,(0,2.58,1.42),.032,.8,.03),cap('jaw',(0,2.555,1.14),.035,(0,2.545,1.38),.018,1,.012)]
    return P,eyes('head',.062,2.635,1.17,.026,(.2,.12,.05))
biped('galli',.5,dict(hy=1.75,sp=(0,1.80,.35),ch=(0,1.86,.62),n1=(0,2.0,.82),n2=(0,2.36,.92),hd=(0,2.60,1.08),jw=(0,2.565,1.12),r=(.30,.30,.27,.15,.085,.08),sx=.78,tail=[(0,1.76,-.1,.26),(0,1.78,-.6,.17),(0,1.80,-1.2,.10),(0,1.82,-1.9,.06),(0,1.85,-2.6,.035),(0,1.88,-3.4,.012)],leg=[(.17,1.66,.02),(.21,1.15,.34),(.19,.66,-.12),(.19,.10,.02)],lr=(.25,.13,.055,.048,.036),toe=.19,arm=[(.16,1.70,.74),(.22,1.40,.70),(.18,1.28,.95)],ar=(.055,.038,.03),fl=2.),hide((.33,.22,.15),(.66,.55,.42),.7,2.3,(.16,.10,.08),6,.5,0,2.2),.045,.10,.05,xg)
# ---------------- four-legged giants
def quad(name,q,paint,step,k,sig,extra):
    B=[('root',-1,(0,q['hy'],q['hz'])),('spine','root',q['sp']),('chest','spine',q['ch'])];nk=q['neck']
    for i,p in enumerate(nk[:-1]):B.append((f'neck{i+1}','chest' if i==0 else f'neck{i}',p[:3]))
    B+=[('head',f'neck{len(nk)-1}',nk[-1][:3]),('jaw','head',q['jw'])];T_=q['tail']
    for i in range(1,len(T_)-1):B.append((f'tail{i}','root' if i==1 else f'tail{i-1}',T_[i][:3]))
    for S,x in(('L',1),('R',-1)):
        m=lambda p:(p[0]*x,p[1],p[2]);h,f=q['hind'],q['fore'];B+=[('thigh'+S,'root',m(h[0])),('shin'+S,'thigh'+S,m(h[1])),('foot'+S,'shin'+S,m(h[2])),('arm'+S,'chest',m(f[0])),('fore'+S,'arm'+S,m(f[1])),('hand'+S,'fore'+S,m(f[2]))]
    P=[ell('root',(0,q['hy'],q['hz']),q['b0']),ell('spine',(0,q['bm'][0],q['bm'][1]),q['b1']),ell('chest',q['ch'],q['b2']),cap('chest',q['ch'],q['b2'][0]*.8,nk[0][:3],nk[0][3],.95)]
    for i in range(len(nk)-1):P.append(cap(f'neck{i+1}',nk[i][:3],nk[i][3],nk[i+1][:3],nk[i+1][3],.92))
    for i in range(len(T_)-1):P.append(cap(f'tail{max(1,i)}' if i else 'root',T_[i][:3],T_[i][3],T_[i+1][:3],T_[i+1][3],.88))
    for a,n in((q['hind'],('thighL','shinL','footL')),(q['fore'],('armL','foreL','handL'))):
        P+=[cap(n[0],a[0],a[4][0],a[1],a[4][1],.8),cap(n[1],a[1],a[4][1],a[2],a[4][2]),cap(n[2],a[2],a[4][2],(a[2][0],a[4][3]*.75,a[3][2]),a[4][3],k=k*.5)]
    pr,pa=extra();
    for a,n in((q['hind'],'foot'),(q['fore'],'hand')):
        r=a[4][3];pa=pa+claws([(n,(a[2][0]+np.sin(t)*r*.8,r*.35,a[3][2]+np.cos(t)*r*.85),(np.sin(t),-.1,np.cos(t))) for t in(-.7,0,.7)],r*.30,r*.42,c3(.16,.14,.12))
    build(name,B,P+pr,pa,paint,step,k,sig)
def xt():
    P=[cap('head',(0,2.05,3.0),.52,(0,1.72,3.75),.33,.80,.15),cap('head',(0,1.70,3.75),.27,(0,1.45,4.25),.13,.62,.10),cap('jaw',(0,1.50,3.15),.24,(0,1.32,4.0),.12,.8,.05),ell('head',(0,2.80,2.62),(1.16,1.05,.15),.10,-.62),ell('head',(.30,2.12,3.45),(.12,.12,.18),.08),ell('head',(-.30,2.12,3.45),(.12,.12,.18),.08)]
    h=[(horn((s*.30,2.25,3.42),(s*.16,.62,.80),.125,1.15,(0,-.10,.18)),'head',c3(.74,.66,.50)) for s in(-1,1)]+[(horn((0,2.02,4.0),(0,.8,.55),.11,.36),'head',c3(.70,.62,.47))]
    for a in np.linspace(-1.25,1.25,13):h.append((cone((1.13*np.sin(a),2.80+1.0*np.cos(a)*.82,2.62-1.0*np.cos(a)*.58),(np.sin(a),np.cos(a)*.8,-np.cos(a)*.5),.10,.17,5),'head',c3(.62,.54,.42)))
    return P,h+eyes('head',.36,2.02,3.42,.06,(.5,.3,.08))
def ptr(V,N):
    c=hide((.235,.195,.15),(.46,.40,.31),.8,2.7,(.13,.10,.08),2.6,.35,.2,1.2)(V,N);f=((V[:,1]>2.15)&(V[:,2]<3.25)&(V[:,2]>1.5)&(np.abs(V[:,0])<1.25)&(V[:,1]>2.9-.45*(V[:,2]-1.9)));r=np.hypot(V[:,0],(V[:,1]-2.8));g=np.clip((np.sin(np.arctan2(V[:,0],V[:,1]-2.3)*9)-.1)*2,0,1)*f*np.clip((r-.35)*2,0,1);return c*(1-.55*g)[:,None]+c3(.50,.17,.06)*(.55*g)[:,None]
quad('trike',dict(hy=2.05,hz=-.9,sp=(0,2.1,-.1),ch=(0,1.95,1.15),bm=(1.95,.15),b0=(.92,.95,1.15),b1=(1.12,1.05,1.45),b2=(.90,.92,.95),neck=[(0,2.0,1.95,.68),(0,2.05,2.75,.55)],jw=(0,1.62,3.0),tail=[(0,2.0,-1.7,.70),(0,1.75,-2.5,.46),(0,1.45,-3.3,.28),(0,1.25,-4.3,.06)],hind=[(.55,1.75,-.95),(.68,1.05,-.60),(.66,.42,-1.05),(0,0,-.90),(.62,.36,.24,.27)],fore=[(.62,1.55,1.25),(.76,.92,1.10),(.68,.36,1.28),(0,0,1.40),(.42,.28,.20,.23)]),ptr,.088,.24,.11,xt)
def xb():
    P=[cap('head',(0,12.35,6.35),.30,(0,12.18,6.85),.24,.85,.10),cap('head',(0,12.12,6.85),.22,(0,12.02,7.15),.17,1.0,.08),ell('head',(0,12.66,6.55),(.20,.20,.28),.12),cap('jaw',(0,12.02,6.45),.15,(0,11.86,7.05),.11,1.0,.04)]
    return P,eyes('head',.28,12.40,6.50,.05,(.25,.14,.06))
quad('brach',dict(hy=5.0,hz=-1.9,sp=(0,5.3,-.6),ch=(0,5.85,1.5),bm=(5.2,-.1),b0=(1.35,1.45,1.7),b1=(1.72,1.75,2.3),b2=(1.45,1.6,1.6),neck=[(0,6.6,2.7,1.0),(0,8.0,3.7,.70),(0,9.6,4.7,.54),(0,11.1,5.5,.43),(0,12.25,6.2,.34)],jw=(0,12.05,6.35),tail=[(0,4.9,-3.1,1.15),(0,4.4,-4.7,.78),(0,3.8,-6.6,.50),(0,3.4,-8.6,.30),(0,3.3,-10.8,.15),(0,3.4,-13,.04)],hind=[(.85,4.4,-2.0),(.98,2.5,-1.7),(.95,.85,-2.05),(0,0,-1.9),(.95,.56,.42,.46)],fore=[(.95,4.9,1.8),(1.10,2.7,1.65),(1.0,.8,1.75),(0,0,1.85),(.72,.48,.36,.40)]),hide((.215,.225,.185),(.47,.45,.36),2.2,7.6,(.13,.145,.12),1.2,.35,.25,.55),.19,.5,.25,xb)
def xs():
    P=[cap('head',(0,1.15,3.10),.17,(0,1.02,3.62),.09,.8,.05),cap('jaw',(0,1.02,3.12),.09,(0,.93,3.52),.05,1,.02)];h=[]
    prof=[(-3.0,1.75,.28),(-2.35,2.10,.42),(-1.7,2.62,.62),(-1.05,3.02,.84),(-.35,3.22,.98),(.35,3.05,.90),(.95,2.72,.70),(1.45,2.35,.50),(1.9,1.98,.36),(2.3,1.68,.26)];bn=['tail2','tail1','root','root','spine','spine','chest','chest','neck1','neck1']
    for i,((z,y,s),b) in enumerate(zip(prof,bn)):
        x=.10*(1 if i%2 else -1);o=[(x,y-.18,z-.32*s),(x*1.4,y+.42*s,z-.52*s),(x*1.8,y+1.12*s,z-.10*s),(x*1.4,y+.48*s,z+.44*s),(x,y-.18,z+.32*s)]
        h.append((slab(o,.07*s+.02,(1,0,0)),b,lambda v,y0=y,s0=s:np.array([c3(.20,.17,.10)*(1-t)+c3(.66,.23,.05)*t for t in np.clip((v[:,1]-y0+.1)/(s0*1.1),0,1)])))
    for s in(-1,1):
        for z in(-3.85,-4.25):h.append((horn((s*.06,1.55,z),(s*.9,.55,-.35),.065,.72),'tail3',c3(.74,.67,.52)))
    return P,h+eyes('head',.125,1.20,3.22,.03,(.3,.18,.06))
quad('stego',dict(hy=2.25,hz=-.9,sp=(0,2.35,-.1),ch=(0,1.75,1.15),bm=(2.0,.05),b0=(.72,.92,1.0),b1=(.86,1.02,1.4),b2=(.62,.75,.85),neck=[(0,1.55,1.9,.42),(0,1.30,2.5,.26),(0,1.15,3.0,.18)],jw=(0,1.05,3.05),tail=[(0,2.1,-1.6,.55),(0,1.75,-2.4,.36),(0,1.55,-3.2,.22),(0,1.50,-4.0,.13),(0,1.55,-4.7,.04)],hind=[(.45,1.95,-.9),(.55,1.15,-.62),(.52,.42,-1.0),(0,0,-.86),(.52,.30,.19,.22)],fore=[(.45,1.30,1.2),(.58,.75,1.02),(.50,.30,1.22),(0,0,1.32),(.30,.20,.15,.18)]),hide((.17,.19,.105),(.46,.42,.27),.7,2.9,(.10,.12,.06),3.2,.5,.2,1.4),.085,.22,.10,xs)
def xp():
    P=[cap('head',(0,3.40,3.05),.25,(0,3.22,3.55),.18,.78,.07),cap('head',(0,3.18,3.55),.15,(0,3.04,3.95),.11,1.15,.06),cap('jaw',(0,3.12,3.10),.11,(0,2.92,3.82),.07,1.2,.03),cap('head',(0,3.62,3.10),.13,(0,4.02,2.45),.095,.7,.06),cap('head',(0,4.02,2.45),.095,(0,4.20,1.85),.07,.7,.05)]
    return P,eyes('head',.185,3.44,3.16,.04,(.6,.35,.08))
def ppa(V,N):
    c=hide((.30,.225,.11),(.62,.53,.36),1.0,3.1,(.12,.13,.08),4.2,.55,0,1.4)(V,N);m=np.clip((V[:,1]-3.55)*3,0,1)*(V[:,2]>1.2);return c*(1-.7*m)[:,None]+c3(.55,.15,.05)*(.7*m)[:,None]
quad('para',dict(hy=2.55,hz=-.6,sp=(0,2.60,.1),ch=(0,2.45,1.15),bm=(2.45,.3),b0=(.68,.85,1.05),b1=(.78,.90,1.3),b2=(.60,.72,.85),neck=[(0,2.65,1.85,.42),(0,2.95,2.4,.32),(0,3.32,2.9,.25)],jw=(0,3.18,3.0),tail=[(0,2.5,-1.4,.60),(0,2.4,-2.3,.42),(0,2.3,-3.4,.27),(0,2.25,-4.6,.15),(0,2.3,-5.9,.04)],hind=[(.42,2.25,-.55),(.55,1.35,-.10),(.50,.60,-.62),(0,0,-.35),(.56,.32,.17,.20)],fore=[(.40,1.95,1.35),(.50,1.20,1.10),(.42,.36,1.35),(0,0,1.45),(.23,.14,.09,.12)]),ppa,.088,.22,.10,xp)
def xk():
    P=[cap('head',(0,1.10,2.55),.30,(0,.98,3.0),.22,1.1,.08),cap('jaw',(0,.90,2.6),.17,(0,.82,2.95),.12,1.1,.03),ell('tail3',(0,.95,-3.75),(.42,.26,.48),.08)];h=[]
    for z in np.arange(-2.1,2.2,.42):
        for x,sz in((.22,.10),(.62,.13),(1.0,.19)):
            for s in(-1,1):
                w=1-.10*abs(z)**1.3;yy=1.0+.78*np.sqrt(max(0,1-(x/1.28)**2))*(1-.05*z*z);h.append((cone((s*x*w,yy-.05,z),(s*x*1.1,1-.55*x,-.18),sz*.9,sz*(1.4 if x<.9 else 2.1),5),'root' if z<-.4 else 'spine' if z<.9 else 'chest',c3(.50,.43,.32)))
    for s in(-1,1):h+=[(cone((s*.28,1.25,2.38),(s*.9,.5,-.5),.09,.26,5),'head',c3(.5,.43,.32)),(cone((s*.32,1.0,2.40),(s*1,-.2,-.4),.08,.22,5),'head',c3(.5,.43,.32))]
    return P,h+eyes('head',.27,1.14,2.76,.035,(.4,.22,.06))
quad('ankyl',dict(hy=1.15,hz=-.9,sp=(0,1.2,-.1),ch=(0,1.08,1.05),bm=(1.10,0),b0=(1.12,.72,1.15),b1=(1.28,.78,1.35),b2=(1.0,.66,.95),neck=[(0,1.10,1.8,.42),(0,1.12,2.35,.32)],jw=(0,.98,2.5),tail=[(0,1.1,-1.7,.48),(0,1.0,-2.4,.28),(0,.95,-3.1,.17),(0,.95,-3.5,.15),(0,.95,-3.8,.14)],hind=[(.72,.95,-.95),(.86,.60,-.75),(.80,.26,-1.0),(0,0,-.9),(.38,.25,.18,.20)],fore=[(.72,.90,1.05),(.88,.55,.95),(.78,.24,1.08),(0,0,1.16),(.30,.21,.16,.19)]),hide((.225,.17,.11),(.48,.40,.28),.3,1.8,(.13,.095,.065),3,.4,.3,1.6),.075,.18,.09,xk)
# ---------------- Pteranodon: 6.5 m across the wings
def pter():
    B=[('root',-1,(0,0,0)),('chest','root',(0,.02,.3)),('neck1','chest',(0,.08,.55)),('head','neck1',(0,.22,.95)),('jaw','head',(0,.16,1.05)),('thighL','root',(.10,-.05,-.25)),('thighR','root',(-.10,-.05,-.25))]
    for S,x in(('L',1),('R',-1)):B+=[('arm'+S,'chest',(x*.16,.06,.32)),('fore'+S,'arm'+S,(x*.62,.10,.18)),('wing'+S,'fore'+S,(x*1.35,.10,.42)),('tip'+S,'wing'+S,(x*2.35,.08,.0))]
    P=[cap('root',(0,0,-.35),.13,(0,.02,.1),.20,1.),cap('chest',(0,.02,.1),.20,(0,.05,.42),.17,1.1),cap('neck1',(0,.07,.45),.10,(0,.20,.90),.065),cap('head',(0,.22,.92),.085,(0,.19,1.25),.05,.7),cap('head',(0,.19,1.25),.045,(0,.13,1.95),.012,.6),cap('jaw',(0,.14,1.05),.035,(0,.09,1.85),.010,.6,.01),cap('head',(0,.27,.92),.05,(0,.52,.35),.018,.45),cap('thighL',(.10,-.05,-.3),.055,(.16,-.04,-.95),.02),cap('armL',(.14,.06,.32),.075,(.62,.10,.18),.045),cap('foreL',(.62,.10,.18),.045,(1.35,.10,.42),.034),cap('wingL',(1.35,.10,.42),.032,(2.35,.08,0),.020),cap('tipL',(2.35,.08,0),.020,(3.25,.05,-.62),.008)]
    pa=[]
    for x,S in((1,'L'),(-1,'R')):
        up=[(.14,.05,.30),(.62,.10,.18),(1.35,.10,.42),(1.85,.09,.22),(2.35,.08,0),(2.85,.065,-.32),(3.25,.05,-.62)];dn=[(.14,-.03,-.75),(.62,.02,-.72),(1.25,.04,-.52),(1.75,.05,-.42),(2.3,.055,-.42),(2.8,.055,-.52),(3.25,.05,-.62)];V=np.array([(x*a,b,c) for a,b,c in up]+[(x*(a+d)/2,(b+e)/2-.03,(c+f)/2) for (a,b,c),(d,e,f) in zip(up,dn)]+[(x*a,b,c) for a,b,c in dn]);F=[]
        for r in(0,7):
            for i in range(6):F+=[[r+i,r+i+1,r+i+7],[r+i+1,r+i+8,r+i+7]]
        F=np.array(F);F=np.concatenate([F]);wf=lambda a,b,x=x:(lambda v:np.clip(1-np.abs(np.abs(v[:,0])-a)/b,0,1)+1e-6)
        pa.append(((V,F),[('chest',lambda v:np.clip(1-np.abs(v[:,0])/.35,0,1)+1e-6),('fore'+S,wf(.95,.6)),('wing'+S,wf(1.8,.6)),('tip'+S,lambda v:np.clip((np.abs(v[:,0])-2.0)/.5,0,1)+1e-6)],lambda v:np.array([c3(.34,.22,.13)*(.75+.5*((i*7)%5)/5) for i in range(len(v))])))
    build('ptera',B,P,pa+eyes('head',.065,.24,1.0,.018),hide((.25,.165,.10),(.60,.50,.37),-.2,.3,None,1,0,0,3),.032,.05,.05)
pter()
json.dump(OUT,open('assets/dino.json','w'));open('assets/dino.bin','wb').write(bytes(BIN));print(len(BIN)/1e6,'MB')
