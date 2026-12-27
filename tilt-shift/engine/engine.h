// Miniature-world software renderer: visibility buffer, shadow maps, AO, light beams, tilt-shift lens, grade. One thread per process.
#pragma once
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <string>
#include <map>
#include <algorithm>
#include <functional>
#include <fstream>
#include <sstream>
using namespace std;
struct V3{float x=0,y=0,z=0;V3(){}V3(float a,float b,float c):x(a),y(b),z(c){}explicit V3(float a):x(a),y(a),z(a){}};
inline V3 operator+(V3 a,V3 b){return{a.x+b.x,a.y+b.y,a.z+b.z};}inline V3 operator-(V3 a,V3 b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
inline V3 operator*(V3 a,float s){return{a.x*s,a.y*s,a.z*s};}inline V3 operator*(V3 a,V3 b){return{a.x*b.x,a.y*b.y,a.z*b.z};}inline V3 operator-(V3 a){return{-a.x,-a.y,-a.z};}
inline V3&operator+=(V3&a,V3 b){a=a+b;return a;}
inline float dot(V3 a,V3 b){return a.x*b.x+a.y*b.y+a.z*b.z;}inline V3 cross(V3 a,V3 b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
inline float len(V3 a){return sqrtf(dot(a,a));}inline V3 norm(V3 a){return a*(1.f/sqrtf(dot(a,a)+1e-20f));}
inline float clamp(float x,float a=0,float b=1){return x<a?a:x>b?b:x;}inline float mix(float a,float b,float t){return a+(b-a)*t;}inline V3 mix(V3 a,V3 b,float t){return a+(b-a)*t;}
inline float sst(float a,float b,float x){x=clamp((x-a)/(b-a));return x*x*(3-2*x);}inline float ease(float x){x=clamp(x);return x*x*x*(x*(x*6-15)+10);}
inline V3 hex(unsigned c){auto g=[](float v){return powf(v/255.f,2.2f);};return{g(c>>16&255),g(c>>8&255),g(c&255)};}
inline uint32_t hsh(uint32_t x){x^=x>>16;x*=0x7feb352d;x^=x>>15;x*=0x846ca68b;x^=x>>16;return x;}
inline float rnd(uint32_t s){return(hsh(s*2654435761u+12345u)>>8)/16777216.f;}inline float rnd2(int a,int b){return rnd(hsh((uint32_t)a*73856093u)^(uint32_t)b*19349663u);}
struct M4{V3 x{1,0,0},y{0,1,0},z{0,0,1},t;V3 pt(V3 p)const{return x*p.x+y*p.y+z*p.z+t;}V3 vec(V3 p)const{return x*p.x+y*p.y+z*p.z;}};
inline M4 operator*(const M4&a,const M4&b){M4 r;r.x=a.vec(b.x);r.y=a.vec(b.y);r.z=a.vec(b.z);r.t=a.pt(b.t);return r;}
inline M4 Tr(float x,float y,float z){M4 m;m.t={x,y,z};return m;}inline M4 Tr(V3 p){return Tr(p.x,p.y,p.z);}
inline M4 Ry(float a){M4 m;float c=cosf(a),s=sinf(a);m.x={c,0,-s};m.z={s,0,c};return m;}inline M4 Rx(float a){M4 m;float c=cosf(a),s=sinf(a);m.y={0,c,s};m.z={0,-s,c};return m;}
inline M4 Rz(float a){M4 m;float c=cosf(a),s=sinf(a);m.x={c,s,0};m.y={-s,c,0};return m;}inline M4 Sc(float a,float b,float c){M4 m;m.x.x=a;m.y.y=b;m.z.z=c;return m;}inline M4 Sc(float a){return Sc(a,a,a);}
// ---------- tileable noise ----------
const int NS=512;static float NT[NS*NS];
static void noiseInit(){vector<float>a(NS*NS,0);float tot=0;for(int o=0;o<6;o++){int c=8<<o;float g=powf(.62f,o);tot+=g;for(int y=0;y<NS;y++)for(int x=0;x<NS;x++){float u=x*(float)c/NS,v=y*(float)c/NS;int i=u,j=v;float fx=u-i,fy=v-j;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);auto r=[&](int p,int q){return rnd2((p%c)+o*977,(q%c)+o*131);};a[y*NS+x]+=g*mix(mix(r(i,j),r(i+1,j),fx),mix(r(i,j+1),r(i+1,j+1),fx),fy);}}
 float mn=1e9,mx=-1e9;for(float v:a){mn=min(mn,v);mx=max(mx,v);}for(int i=0;i<NS*NS;i++)NT[i]=(a[i]-mn)/(mx-mn);}
inline float nz(float u,float v){u*=NS;v*=NS;float fu=floorf(u),fv=floorf(v);int i=(int)fu&(NS-1),j=(int)fv&(NS-1),i1=(i+1)&(NS-1),j1=(j+1)&(NS-1);u-=fu;v-=fv;const float*a=NT+j*NS,*b=NT+j1*NS;return(a[i]*(1-u)+a[i1]*u)*(1-v)+(b[i]*(1-u)+b[i1]*u)*v;}
// ---------- materials ----------
enum{PLAIN,PLASTER,SHINGLE,GRASS,ASPHALT,WOOD,WATER,ROCK,GLASS,CLOTH,STONE,BRICK,WET,PLANK};
struct Mat{V3 c;int tex=PLAIN;float rough=.6f,spec=.04f,em=0,sc=1;};
static vector<Mat>MT;static int mat(V3 c,int tex=PLAIN,float rough=.6f,float spec=.04f,float em=0,float sc=1){Mat m;m.c=c;m.tex=tex;m.rough=rough;m.spec=spec;m.em=em;m.sc=sc;MT.push_back(m);return MT.size()-1;}
static int mat(unsigned c,int tex=PLAIN,float rough=.6f,float spec=.04f,float em=0,float sc=1){return mat(hex(c),tex,rough,spec,em,sc);}
// ---------- mesh builder ----------
struct Mesh{vector<V3>p,n;vector<unsigned>ix;vector<int>mt;M4 cur;vector<M4>st;int m=0;
 void push(const M4&x){st.push_back(cur);cur=cur*x;}void pop(){cur=st.back();st.pop_back();}
 int v(V3 a,V3 nn){p.push_back(cur.pt(a));V3 q=cur.x*(nn.x/max(1e-12f,dot(cur.x,cur.x)))+cur.y*(nn.y/max(1e-12f,dot(cur.y,cur.y)))+cur.z*(nn.z/max(1e-12f,dot(cur.z,cur.z)));n.push_back(norm(q));return p.size()-1;}
 void t(int a,int b,int c){ix.push_back(a);ix.push_back(b);ix.push_back(c);mt.push_back(m);}
 void quad(V3 a,V3 b,V3 c,V3 d){V3 nn=norm(cross(b-a,d-a));int i=v(a,nn);v(b,nn);v(c,nn);v(d,nn);t(i,i+1,i+2);t(i,i+2,i+3);}
 void tri(V3 a,V3 b,V3 c){V3 nn=norm(cross(b-a,c-a));int i=v(a,nn);v(b,nn);v(c,nn);t(i,i+1,i+2);}
 void box(float cx,float y0,float cz,float w,float h,float d,int skip=0){float a=cx-w/2,b=cx+w/2,c=cz-d/2,e=cz+d/2,y1=y0+h;quad({a,y0,e},{b,y0,e},{b,y1,e},{a,y1,e});quad({b,y0,c},{a,y0,c},{a,y1,c},{b,y1,c});quad({b,y0,e},{b,y0,c},{b,y1,c},{b,y1,e});quad({a,y0,c},{a,y0,e},{a,y1,e},{a,y1,c});quad({a,y1,e},{b,y1,e},{b,y1,c},{a,y1,c});if(!skip)quad({a,y0,c},{b,y0,c},{b,y0,e},{a,y0,e});}
 void lathe(const vector<pair<float,float>>&q,int seg,float a0=0,float a1=6.2831853f){int base=p.size(),N=q.size();for(int i=0;i<=seg;i++){float a=a0+(a1-a0)*i/seg,c=cosf(a),s=sinf(a);for(int j=0;j<N;j++){int u=max(0,j-1),w=min(N-1,j+1);float dr=q[w].first-q[u].first,dy=q[w].second-q[u].second;V3 nn=norm({dy*c,-dr,dy*s});v({q[j].first*c,q[j].second,q[j].first*s},nn);}}for(int i=0;i<seg;i++)for(int j=0;j<N-1;j++){int a=base+i*N+j,b=a+N;t(a,b,a+1);t(b,b+1,a+1);}}
 void cyl(V3 c,float r0,float r1,float h,int seg=10,bool cap=true){push(Tr(c));int b=p.size();float k=(r0-r1)/h;for(int i=0;i<=seg;i++){float a=6.2831853f*i/seg,x=cosf(a),z=sinf(a);V3 nn=norm({x,k,z});v({r0*x,0,r0*z},nn);v({r1*x,h,r1*z},nn);}for(int i=0;i<seg;i++){int a=b+i*2;t(a,a+2,a+1);t(a+2,a+3,a+1);}if(cap)for(int s=0;s<2;s++){float r=s?r1:r0,y=s?h:0;if(r<1e-4f)continue;int o=v({0,y,0},{0,s?1.f:-1.f,0});for(int i=0;i<=seg;i++){float a=6.2831853f*i/seg;v({r*cosf(a),y,r*sinf(a)},{0,s?1.f:-1.f,0});}for(int i=0;i<seg;i++)t(o,o+1+i,o+2+i);}pop();}
 void ball(V3 c,V3 r,int seg=12,float jit=0,int seed=0){push(Tr(c));int R=max(4,seg*2/3),b=p.size();for(int j=0;j<=R;j++)for(int i=0;i<=seg;i++){float a=6.2831853f*i/seg,f=3.14159265f*j/R;V3 d{sinf(f)*cosf(a),cosf(f),sinf(f)*sinf(a)};float k=1+(jit?jit*(rnd2(seed*131+(i%seg),(j==0||j==R)?777+j:j)-.5f):0);V3 q=d*k;v({q.x*r.x,q.y*r.y,q.z*r.z},{d.x/r.x,d.y/r.y,d.z/r.z});}for(int j=0;j<R;j++)for(int i=0;i<seg;i++){int a=b+j*(seg+1)+i,e=a+seg+1;t(a,a+1,e);t(a+1,e+1,e);}pop();}
 void tube(const vector<V3>&q,const vector<float>&r,int seg=8){int N=q.size(),b=p.size();V3 u{0,1,0};V3 d0=norm(q[1]-q[0]);if(fabsf(d0.y)>.9f)u={1,0,0};V3 s=norm(cross(d0,u));for(int i=0;i<N;i++){V3 d=norm(q[min(N-1,i+1)]-q[max(0,i-1)]);s=norm(s-d*dot(s,d));V3 w=cross(d,s);for(int k=0;k<=seg;k++){float a=6.2831853f*k/seg;V3 nn=s*cosf(a)+w*sinf(a);v(q[i]+nn*r[i],nn);}}for(int i=0;i<N-1;i++)for(int k=0;k<seg;k++){int a=b+i*(seg+1)+k,e=a+seg+1;t(a,a+1,e);t(a+1,e+1,e);}}
 void cap(V3 a,V3 b,float r0,float r1,int seg=8){V3 d=norm(b-a);vector<V3>q;vector<float>r;for(int i=0;i<=3;i++){float f=1.5708f*i/3;q.push_back(a-d*(r0*cosf(f)));r.push_back(max(1e-3f*r0,r0*sinf(f)));}for(int i=0;i<=3;i++){float f=1.5708f*i/3;q.push_back(b+d*(r1*sinf(f)));r.push_back(max(1e-3f*r1,r1*cosf(f)));}tube(q,r,seg);}
 void add(const Mesh&o,const M4&x,int ov=-1){M4 k=cur*x;int b=p.size();float s2=1/max(1e-12f,dot(k.x,k.x));(void)s2;for(size_t i=0;i<o.p.size();i++){p.push_back(k.pt(o.p[i]));n.push_back(norm(k.vec(o.n[i])));}for(unsigned i:o.ix)ix.push_back(b+i);for(int q:o.mt)mt.push_back(ov<0?q:ov);}
};
// ---------- scene ----------
struct Inst{const Mesh*m;M4 x;float em=1;bool sh=true;int ov=-1;};
struct PLight{V3 p,c;float r;};
struct Spot{V3 p,d,c;float ci=.9f,co=.8f,r0=50;bool shadow=false;float vol=0;int map=-1;float volLen=300;};
struct Pt{V3 a,b;float w;V3 c;};
struct Cam{V3 p{0,50,80},t;float fov=28,roll=0;float focus=0,band=.45f,bw=.10f,amp=22,aper=14;};
struct Scene{vector<Inst>in;vector<PLight>pl;vector<Spot>sp;vector<Pt>pt;Cam cam;
 V3 sunD{.5f,.8f,.3f},sunC{3.2f,2.9f,2.4f};bool sun=true;V3 sunAt;float sunR=130;float sunSoft=1;
 V3 skyT{.25f,.45f,.9f},skyH{.7f,.8f,.95f},gnd{.35f,.3f,.24f};float amb=1;
 V3 fogC{.6f,.7f,.8f};float fogD=0,fogH=60,fogY=0;float stars=0;V3 moonD;V3 moonC;float clouds=0;
 float expo=1,sat=1.15f,con=1.06f,vig=.35f,grain=.012f;V3 tint{1,1,1};float black=0;float white=0;float lid=0;V3 lift;float time=0;float aoR=2.5f,aoK=1.1f;float bloom=.10f;float nearZ=.5f;float winEm=1;
 void add(const Mesh&m,M4 x=M4(),float em=1,bool sh=true,int ov=-1){in.push_back({&m,x,em,sh,ov});}};
struct GT{unsigned a,b,c;int mt;unsigned in;};
struct SMap{int n=0;vector<float>z;bool ortho=true;V3 o,r,u,f;float s=1,bias=0;};
struct Rend{int W,H,w2,h2;vector<float>zb;vector<uint32_t>id;vector<V3>P,N;vector<GT>G;vector<unsigned>off;vector<V3>hdr,half,blur;vector<float>coc2,z2,ao;vector<SMap>maps;vector<uint8_t>out;Scene*S;V3 cr,cu,cf;float fl,cx,cy;
 Rend(int w,int h):W(w),H(h),w2(w/2),h2(h/2){zb.resize(W*H);id.resize(W*H);hdr.resize(W*H);half.resize(w2*h2);blur.resize(w2*h2);coc2.resize(w2*h2);z2.resize(w2*h2);ao.resize(w2*h2);out.resize(W*H*3);}
 // span rasterizer; value v is larger = nearer and linear on screen
 template<bool ID>static void rast(float*zb,uint32_t*id,int W,int H,const double*X,const double*Y,const double*Z,uint32_t tid){double ar=(X[1]-X[0])*(Y[2]-Y[0])-(X[2]-X[0])*(Y[1]-Y[0]);if(fabs(ar)<1e-9)return;double mny=min(Y[0],min(Y[1],Y[2])),mxy=max(Y[0],max(Y[1],Y[2]));int y0=max(0,(int)ceil(mny-.5)),y1=min(H-1,(int)floor(mxy-.5));if(y0>y1)return;double mnx=min(X[0],min(X[1],X[2])),mxx=max(X[0],max(X[1],X[2]));if(mxx<0||mnx>W)return;
  double s=ar>0?1:-1;double A[3],B[3],C[3];for(int i=0;i<3;i++){int j=(i+1)%3;A[i]=-(Y[j]-Y[i])*s;B[i]=(X[j]-X[i])*s;C[i]=-(A[i]*X[i]+B[i]*Y[i]);}
  double dzx=((Z[1]-Z[0])*(Y[2]-Y[0])-(Z[2]-Z[0])*(Y[1]-Y[0]))/ar,dzy=((Z[2]-Z[0])*(X[1]-X[0])-(Z[1]-Z[0])*(X[2]-X[0]))/ar;
  for(int y=y0;y<=y1;y++){double yc=y+.5,lo=mnx-.5,hi=mxx-.5;bool ok=true;for(int i=0;i<3;i++){double k=B[i]*yc+C[i];if(A[i]>1e-12)lo=max(lo,-k/A[i]-.5);else if(A[i]<-1e-12)hi=min(hi,-k/A[i]-.5);else if(k<0)ok=false;}if(!ok)continue;int a=max(0,(int)ceil(lo)),b=min(W-1,(int)floor(hi));if(a>b)continue;float z0=Z[0]+dzx*(a+.5-X[0])+dzy*(yc-Y[0]),dz=dzx;float*zz=zb+(size_t)y*W+a;int n=b-a+1;
   if(ID){uint32_t*ii=id+(size_t)y*W+a;for(int i=0;i<n;i++){float z=z0+dz*i;bool c=z>zz[i];zz[i]=c?z:zz[i];ii[i]=c?tid:ii[i];}}else for(int i=0;i<n;i++){float z=z0+dz*i;zz[i]=z>zz[i]?z:zz[i];}}}
 template<bool ID>void draw(float*zb,uint32_t*id,int W,int H,V3 o,V3 r,V3 u,V3 f,float fl,float cx,float cy,bool ortho,float nr,bool shOnly,V3 cen,float R){vector<V3>C(P.size());for(size_t i=0;i<P.size();i++){V3 q=P[i]-o;C[i]={dot(q,r),dot(q,u),dot(q,f)};}
  for(size_t k=0;k<G.size();k++){const GT&g=G[k];if(shOnly&&!S->in[g.in].sh)continue;V3 v[4]={C[g.a],C[g.b],C[g.c]};double X[4],Y[4],Z[4];
   if(ortho){for(int i=0;i<3;i++){X[i]=cx+v[i].x*fl;Y[i]=cy-v[i].y*fl;Z[i]=-v[i].z;}rast<ID>(zb,id,W,H,X,Y,Z,k+1);continue;}
   int nin=(v[0].z>nr)+(v[1].z>nr)+(v[2].z>nr);if(!nin)continue;int n=3;if(nin<3){V3 q[4];n=0;for(int i=0;i<3;i++){V3 a=v[i],b=v[(i+1)%3];if(a.z>nr)q[n++]=a;if((a.z>nr)!=(b.z>nr))q[n++]=mix(a,b,(nr-a.z)/(b.z-a.z));}for(int i=0;i<n;i++)v[i]=q[i];}
   for(int i=0;i<n;i++){double iz=1./v[i].z;X[i]=cx+v[i].x*iz*fl;Y[i]=cy-v[i].y*iz*fl;Z[i]=iz;}
   rast<ID>(zb,id,W,H,X,Y,Z,k+1);if(n==4){double x[3]={X[0],X[2],X[3]},y[3]={Y[0],Y[2],Y[3]},z[3]={Z[0],Z[2],Z[3]};rast<ID>(zb,id,W,H,x,y,z,k+1);}}}
 static void basis(V3 f,V3&r,V3&u){V3 up=fabsf(f.y)>.995f?V3(0,0,-1):V3(0,1,0);r=norm(cross(f,up));u=cross(r,f);}
 float shad(const SMap&m,V3 p,V3 n)const{V3 q=p-m.o;float x,y,v,tx;if(m.ortho){q=q+n*(m.bias*1.6f);x=dot(q,m.r)*m.s+m.n*.5f;y=m.n*.5f-dot(q,m.u)*m.s;v=-dot(q,m.f)+m.bias*1.2f;}else{float d=dot(q,m.f);if(d<.01f)return 1;q=q+n*(d/m.s*2.2f);d=dot(q,m.f);x=dot(q,m.r)/d*m.s+m.n*.5f;y=m.n*.5f-dot(q,m.u)/d*m.s;v=1/d*1.004f;}
  (void)tx;x-=.5f;y-=.5f;int i=(int)floorf(x),j=(int)floorf(y);if(i<2||j<2||i>=m.n-4||j>=m.n-4)return 1;float fx=x-i,fy=y-j,wx[4]={1-fx,1,1,fx},wy[4]={1-fy,1,1,fy},a=0;for(int b=0;b<4;b++){const float*z=&m.z[(size_t)(j-1+b)*m.n+i-1];a+=wy[b]*((z[0]<v)*wx[0]+(z[1]<v)*wx[1]+(z[2]<v)*wx[2]+(z[3]<v)*wx[3]);}return a/9;}
 V3 envc(V3 d)const{return d.y>0?mix(S->skyH,S->skyT,powf(d.y,.5f)):mix(S->skyH,S->gnd,clamp(-d.y*4));}
 V3 sky(V3 d)const{V3 c=mix(S->skyH,S->skyT,powf(clamp(d.y),.55f));if(S->clouds>0&&d.y>.01f){float k=1/(d.y+.12f),n=nz(d.x*k*.06f+S->time*.0012f,d.z*k*.06f)*.6f+nz(d.x*k*.17f,d.z*k*.17f+S->time*.002f)*.4f;c=mix(c,S->skyH*1.15f+S->moonC*.06f,sst(.45f,.75f,n)*S->clouds*sst(0,.15f,d.y));}
  if(S->stars>0&&d.y>0){int a=(int)floorf(atan2f(d.x,d.z)*160),b=(int)floorf(d.y*200);float r=rnd2(a,b);if(r>.988f)c+=V3(1,1,1.1f)*(S->stars*(r-.988f)*60);}
  if(S->moonC.x>0){float m=dot(d,S->moonD);c+=S->moonC*(sst(.9988f,.9992f,m)*.9f+powf(clamp(m),300)*.10f);}return c;}
 V3 shade(int x,int y,uint32_t t){float px=(x+.5f-cx)/fl,py=(cy-y-.5f)/fl;V3 dir=cf+cr*px+cu*py;const Scene&s=*S;V3 V=norm(dir);if(!t)return sky(V);const GT&g=G[t-1];float iz=zb[(size_t)y*W+x];V3 p=s.cam.p+dir*(1/iz);
  V3 a=P[g.a],e0=P[g.b]-a,e1=P[g.c]-a,q=p-a;float d00=dot(e0,e0),d01=dot(e0,e1),d11=dot(e1,e1),d20=dot(q,e0),d21=dot(q,e1),dn=d00*d11-d01*d01,b=clamp((d11*d20-d01*d21)/(dn+1e-20f)),c=clamp((d00*d21-d01*d20)/(dn+1e-20f)),w=1-b-c;
  V3 n=norm(N[g.a]*w+N[g.b]*b+N[g.c]*c);if(dot(n,V)>0)n=-n;const Inst&in=s.in[g.in];const Mesh&m=*in.m;unsigned o=off[g.in];V3 la=m.p[g.a-o],lb=m.p[g.b-o],lc=m.p[g.c-o],l=la*w+lb*b+lc*c;V3 gn=cross(lb-la,lc-la);float ax=fabsf(gn.x),ay=fabsf(gn.y),az=fabsf(gn.z);float u,v;bool top=false;if(ay>ax&&ay>az){u=l.x;v=l.z;top=true;}else if(ax>az){u=l.z;v=l.y;}else{u=l.x;v=l.y;}
  const Mat&M=MT[g.mt];u*=M.sc;v*=M.sc;V3 col=M.c;float ro=M.rough,sp=M.spec;V3 bump;float hh=l.y*M.sc;
  switch(M.tex){
   case PLASTER:{float k=nz(u*.05f,v*.05f),k2=nz(u*.31f,v*.31f);col=col*(.80f+.26f*k+.12f*k2);if(!top)col=col*mix(.66f,1,sst(0,1.6f,hh+k*.7f));break;}
   case SHINGLE:{float r=hh*3.4f+(top?0:0);float row=floorf(r),f=r-row,cl=(ax>az?l.z:l.x)*M.sc*2.2f+row*.5f,cc=floorf(cl);float k=rnd2((int)row,(int)cc);col=col*(.68f+.45f*k)*(f<.16f?.55f:1)*(cl-cc<.06f?.75f:1)*(.8f+.35f*nz(u*.06f,v*.06f));break;}
   case GRASS:{float k=nz(u*.33f,v*.33f),k2=nz(u*.028f,v*.028f),k3=nz(u*1.3f,v*1.3f);col=col*(.45f+.75f*k*(.6f+.8f*k3))*mix(V3(1.12f,1,.6f),V3(.8f,1.02f,.95f),k2);bump={(k3-.5f)*1.0f+(k-.5f),0,(nz(u*1.3f+.37f,v*1.3f)-.5f)*1.2f};break;}
   case ASPHALT:{float k=nz(u*.9f,v*.9f),k2=nz(u*.03f,v*.03f);col=col*(.68f+.42f*k)*(.75f+.45f*k2);ro=.55f+.3f*k2;break;}
   case WOOD:{float k=nz(u*.012f,v*.16f),k2=nz(u*.05f,v*.9f);col=col*(.6f+.55f*k+.2f*k2);ro=.35f+.3f*k;break;}
   case PLANK:{float b2=v*1.0f,r=floorf(b2),f=b2-r;float k=nz(u*.03f+r*.37f,v*.31f),k3=rnd2((int)r,5);col=col*(.55f+.35f*k+.35f*k3)*(f<.07f?.3f:1);break;}
   case ROCK:{float k=nz((l.x+l.y*.6f)*M.sc*.05f,(l.z-l.y*.8f)*M.sc*.05f),k2=nz(u*.27f,v*.27f);col=col*(.45f+.6f*k+.35f*k2);col=mix(col*V3(.55f,.62f,.55f),col,sst(.2f,3.f,l.y*M.sc+k*3));bump={(k2-.5f)*1.6f,(nz(u*.27f+.4f,v*.27f)-.5f)*1.6f,(nz(u*.27f,v*.27f+.4f)-.5f)*1.6f};break;}
   case STONE:{float ry=v*1.4f,r=floorf(ry),rx=u*.7f+.5f*((int)r&1),cc=floorf(rx);float k=rnd2((int)r,(int)cc);bool gr=ry-r<.07f||rx-cc<.035f;col=col*(gr?.45f:.72f+.35f*k)*(.65f+.6f*nz(u*.07f,v*.07f));break;}
   case BRICK:{float ry=v*4.2f,r=floorf(ry),rx=u*1.9f+.5f*((int)r&1),cc=floorf(rx);float k=rnd2((int)r,(int)cc);bool gr=ry-r<.14f||rx-cc<.06f;col=gr?mix(col,V3(.5f,.47f,.42f),.55f):col*(.65f+.5f*k);col=col*(.7f+.45f*nz(u*.05f,v*.05f));if(!top)col=col*mix(.65f,1,sst(0,1.8f,hh));break;}
   case WET:{float k=nz(u*.06f,v*.06f),k2=nz(u*.33f,v*.33f);col=col*(.5f+.7f*k);ro=.18f+.35f*k2;bump={(k2-.5f)*1.1f,(nz(u*.33f+.3f,v*.33f)-.5f)*1.1f,(k-.5f)*.6f};break;}
   case CLOTH:{float k=nz(u*.6f,v*.6f);col=col*(.82f+.3f*k);break;}
   case WATER:{float T=s.time;float h=1/(1+.006f/iz);float g1=nz(p.x*.021f+T*.010f,p.z*.021f+T*.006f),g1x=nz(p.x*.021f+.006f+T*.010f,p.z*.021f+T*.006f),g1z=nz(p.x*.021f+T*.010f,p.z*.021f+.006f+T*.006f),g2=nz(p.x*.09f-T*.02f,p.z*.09f+T*.015f),g2x=nz(p.x*.09f+.008f-T*.02f,p.z*.09f+T*.015f),g2z=nz(p.x*.09f-T*.02f,p.z*.09f+.008f+T*.015f);bump={((g1-g1x)*5+(g2-g2x)*3.2f)*h,0,((g1-g1z)*5+(g2-g2z)*3.2f)*h};float fo=sst(.62f,.9f,g1*.55f+g2*.45f+clamp(l.y*M.sc*.16f));col=mix(col,V3(.55f,.62f,.62f),fo*.5f);ro=mix(.12f,.6f,fo);sp=.04f;break;}
   case GLASS:ro=.08f;sp=.08f;break;
   default:{float k=nz(u*.11f,v*.11f);col=col*(.88f+.2f*k);}}
  if(bump.x||bump.y||bump.z){V3 bb=in.x.vec(bump);float z=len(bb);if(z>0)bb=bb*(len(bump)/z);n=norm(n+bb*.5f);if(dot(n,V)>.0f)n=norm(n-V*(dot(n,V)+.02f));}
  float A=ao[(size_t)min(h2-1,y/2)*w2+min(w2-1,x/2)];float nv=clamp(-dot(n,V),.02f,1);V3 am=mix(s.gnd,mix(s.skyH,s.skyT,.5f),n.y*.5f+.5f)*(s.amb*A);V3 L=col*am;float a2=ro*ro;a2*=a2;a2=max(a2,.0008f);
  float fr=sp+(1-sp)*powf(1-nv,5)*(1-ro*.85f);V3 rd=V+n*(2*nv);L+=envc(rd)*(fr*A*s.amb*(1-ro*.7f));
  auto lit=[&](V3 ld,V3 lc){float nl=dot(n,ld);if(nl<=0)return;V3 h=norm(ld-V);float nh=clamp(dot(n,h)),D=a2/(3.1416f*powf(nh*nh*(a2-1)+1,2)+1e-7f),F=sp+(1-sp)*powf(1-clamp(dot(h,ld)),5);L+=(col*(1/3.1416f)*(1-F)+V3(min(D*F*.25f/(max(.15f,nv)),14.f)))*lc*nl;};
  if(s.sun){float nl=dot(n,s.sunD);if(nl>0)lit(s.sunD,s.sunC*shad(maps[0],p,n));}
  for(auto&k:s.sp){V3 r=k.p-p;float d=len(r);r=r*(1/d);float co=-dot(r,k.d);if(co<k.co)continue;float at=sst(k.co,k.ci,co)/(1+d*d/(k.r0*k.r0));if(at<.001f)continue;if(k.map>=0)at*=shad(maps[k.map],p,n);if(at>.001f)lit(r,k.c*at);}
  for(auto&k:s.pl){V3 r=k.p-p;float d2=dot(r,r),R2=k.r*k.r*9;if(d2>R2)continue;float d=sqrtf(d2),f=1-d2/R2;lit(r*(1/(d+1e-4f)),k.c*(f*f/(1+d2/(k.r*k.r*.2f))));}
  if(M.em>0)L+=M.c*(M.em*in.em*(M.tex==GLASS?s.winEm:1));
  if(s.fogD>0){float d=1/iz,hf=expf(-max(0.f,p.y-s.fogY)/s.fogH),f=1-expf(-s.fogD*d*mix(hf,1,.25f));L=mix(L,s.fogC,f);}
  return L;}
 void frame(Scene&s){S=&s;P.clear();N.clear();G.clear();off.clear();maps.clear();for(size_t k=0;k<s.in.size();k++){auto&i=s.in[k];unsigned o=P.size();off.push_back(o);const Mesh&m=*i.m;for(size_t j=0;j<m.p.size();j++){P.push_back(i.x.pt(m.p[j]));N.push_back(norm(i.x.vec(m.n[j])));}for(size_t j=0;j<m.mt.size();j++)G.push_back({o+m.ix[j*3],o+m.ix[j*3+1],o+m.ix[j*3+2],i.ov>=0?i.ov:m.mt[j],(unsigned)k});}
  cf=norm(s.cam.t-s.cam.p);basis(cf,cr,cu);if(s.cam.roll){V3 r=cr*cosf(s.cam.roll)+cu*sinf(s.cam.roll);cu=cu*cosf(s.cam.roll)-cr*sinf(s.cam.roll);cr=r;}fl=H*.5f/tanf(s.cam.fov*.00872665f);cx=W*.5f;cy=H*.5f;
  fill(zb.begin(),zb.end(),0.f);fill(id.begin(),id.end(),0u);draw<true>(zb.data(),id.data(),W,H,s.cam.p,cr,cu,cf,fl,cx,cy,false,s.nearZ,false,V3(),0);
  if(s.sun){SMap m;m.n=W>=2000?4096:2560;m.z.assign((size_t)m.n*m.n,-1e9f);m.f=-norm(s.sunD);basis(m.f,m.r,m.u);m.o=s.sunAt;m.s=m.n*.5f/s.sunR;m.bias=2*s.sunR/m.n;s.sunD=norm(s.sunD);draw<false>(m.z.data(),nullptr,m.n,m.n,m.o,m.r,m.u,m.f,m.s,m.n*.5f,m.n*.5f,true,0,true,V3(),0);maps.push_back(move(m));}
  for(auto&k:s.sp){k.d=norm(k.d);k.map=-1;if(!k.shadow)continue;SMap m;m.n=W>=2000?3072:2048;m.ortho=false;m.z.assign((size_t)m.n*m.n,0);m.f=k.d;basis(m.f,m.r,m.u);m.o=k.p;m.s=m.n*.5f/tanf(acosf(k.co)*1.02f);draw<false>(m.z.data(),nullptr,m.n,m.n,m.o,m.r,m.u,m.f,m.s,m.n*.5f,m.n*.5f,false,s.nearZ,true,V3(),0);k.map=maps.size();maps.push_back(move(m));}
  // half-res depth and lens blur size
  float foc=s.cam.focus>0?s.cam.focus:len(s.cam.t-s.cam.p),K=W/1080.f*.5f;for(int y=0;y<h2;y++){float dy=fabsf((y+.5f)/h2-s.cam.band)-s.cam.bw,bd=dy>0?s.cam.amp*powf(dy/.5f,1.15f):0;for(int x=0;x<w2;x++){float iz=max(max(zb[(size_t)y*2*W+x*2],zb[(size_t)y*2*W+x*2+1]),max(zb[(size_t)(y*2+1)*W+x*2],zb[(size_t)(y*2+1)*W+x*2+1]));z2[(size_t)y*w2+x]=iz;float ph=s.cam.aper*fabsf(1-foc*iz);coc2[(size_t)y*w2+x]=min(30.f,max(ph,0.f)*.75f+bd)*K*2;}}
  // ambient occlusion
  {vector<float>r(w2*h2,1.f);static const float ox[8]={.2f,-.45f,.1f,.7f,-.75f,-.15f,.55f,-.5f},oy[8]={.15f,.1f,-.55f,.35f,-.35f,.8f,-.7f,.62f};float f2=fl*.5f;for(int y=0;y<h2;y++)for(int x=0;x<w2;x++){size_t i=(size_t)y*w2+x;float iz=z2[i];if(iz<=0)continue;uint32_t t=id[(size_t)y*2*W+x*2];if(!t)continue;float R=s.aoR*iz*f2;if(R<1.2f)continue;R=min(R,90.f);const GT&g=G[t-1];V3 n=norm(cross(P[g.b]-P[g.a],P[g.c]-P[g.a]));V3 d0=cf+cr*((x+.5f-w2*.5f)/f2)+cu*((h2*.5f-y-.5f)/f2);if(dot(n,d0)>0)n=-n;V3 p=d0*(1/iz);float an=((x&3)*4+(y&3)*7%16)*.3927f,ca=cosf(an),sa=sinf(an);float oc=0;for(int k=0;k<8;k++){int X=x+(int)((ox[k]*ca-oy[k]*sa)*R),Y=y+(int)((ox[k]*sa+oy[k]*ca)*R);if(X<0||Y<0||X>=w2||Y>=h2)continue;float jz=z2[(size_t)Y*w2+X];if(jz<=0)continue;V3 q=(cf+cr*((X+.5f-w2*.5f)/f2)+cu*((h2*.5f-Y-.5f)/f2))*(1/jz)-p;float d2=dot(q,q),dt=dot(q,n);if(dt>0)oc+=max(0.f,dt/sqrtf(d2+1e-9f)-.12f)*max(0.f,1-d2/(s.aoR*s.aoR*1.6f));}r[i]=1-min(.92f,oc*s.aoK*.27f);}
   for(int y=0;y<h2;y++)for(int x=0;x<w2;x++){size_t i=(size_t)y*w2+x;float iz=z2[i],a=0,w=1e-6f;for(int v=-2;v<2;v++)for(int u=-2;u<2;u++){int X=clamp(x+u,0,w2-1),Y=clamp(y+v,0,h2-1);size_t j=(size_t)Y*w2+X;if(fabsf(z2[j]-iz)<iz*.03f+1e-6f){a+=r[j];w++;}}ao[i]=w>.5f?a/w:r[i];}}
  // shading: full rate where sharp, one sample per 2x2 where the lens blurs it anyway
  for(int y=0;y<h2;y++)for(int x=0;x<w2;x++){size_t i=(size_t)y*w2+x,a=(size_t)y*2*W+x*2;if(coc2[i]>2.6f*K*2){V3 c=shade(x*2+(y&1),y*2+(x&1),id[a+(y&1)+(x&1)*(size_t)W]);hdr[a]=hdr[a+1]=hdr[a+W]=hdr[a+W+1]=half[i]=c;}else{V3 q[4];for(int k=0;k<4;k++){size_t j=a+(k&1)+(k>>1)*(size_t)W;hdr[j]=q[k]=shade(x*2+(k&1),y*2+(k>>1),id[j]);}half[i]=(q[0]+q[1]+q[2]+q[3])*.25f;}}
  volumes();dof();particles();post();}
 void volumes(){const Scene&s=*S;bool any=false;for(auto&k:s.sp)any|=k.vol>0;if(!any)return;int D=4,w=w2/D,h=h2/D;vector<V3>v(w*h);for(int y=0;y<h;y++)for(int x=0;x<w;x++){int X=x*D+D/2,Y=y*D+D/2;V3 d=cf+cr*((X-w2*.5f)/(fl*.5f))+cu*((h2*.5f-Y)/(fl*.5f));float iz=z2[(size_t)Y*w2+X],dl=len(d),zm=iz>0?1/iz*dl:1e5f;d=d*(1/dl);V3 L;for(auto&k:s.sp)if(k.vol>0){V3 oc=k.p-s.cam.p;float tc=dot(oc,d),t0=max(s.nearZ,tc-k.volLen),t1=min(zm,tc+k.volLen);if(t1<=t0)continue;const int n=40;float dt=(t1-t0)/n,j=rnd2(x*3+1,y*7+(int)(s.time*24)*0);float acc=0;for(int i=0;i<n;i++){V3 p=s.cam.p+d*(t0+(i+j)*dt),r=p-k.p;float q=len(r);if(q>k.volLen)continue;float co=dot(r,k.d)/(q+1e-4f);if(co<k.co)continue;float at=sst(k.co,k.ci,co)/(1+q*q/(k.r0*k.r0))*(1-q/k.volLen);at*=.65f+.7f*nz(p.x*.008f+s.time*.012f,(p.z+p.y)*.008f);if(k.map>=0)at*=shad(maps[k.map],p,V3());acc+=at;}L+=k.c*(acc*dt*k.vol);}v[y*w+x]=L;}
  auto bl=[&](vector<V3>&a){vector<V3>b=a;for(int y=0;y<h;y++)for(int x=0;x<w;x++){V3 c;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++)c+=b[(size_t)clamp(y+j,0,h-1)*w+(int)clamp(x+i,0,w-1)];a[y*w+x]=c*(1/9.f);}};bl(v);bl(v);
  auto sm=[&](float x,float y){x=clamp(x,0,w-1.001f);y=clamp(y,0,h-1.001f);int i=x,j=y;float a=x-i,b=y-j;const V3*q=&v[j*w+i];int dx=i+1<w,dy=j+1<h?w:0;return mix(mix(q[0],q[dx],a),mix(q[dy],q[dy+dx],a),b);};
  for(int y=0;y<h2;y++)for(int x=0;x<w2;x++){V3 c=sm((x+.5f)/D-.5f,(y+.5f)/D-.5f);half[(size_t)y*w2+x]+=c;size_t a=(size_t)y*2*W+x*2;hdr[a]+=c;hdr[a+1]+=c;hdr[a+W]+=c;hdr[a+W+1]+=c;}}
 void dof(){int T=16,tw=(w2+T-1)/T,th=(h2+T-1)/T;vector<float>tm(tw*th,0);for(int y=0;y<h2;y++)for(int x=0;x<w2;x++){float&m=tm[(size_t)(y/T)*tw+x/T];m=max(m,coc2[(size_t)y*w2+x]);}vector<float>t2=tm;for(int y=0;y<th;y++)for(int x=0;x<tw;x++){float m=0;for(int j=-2;j<=2;j++)for(int i=-2;i<=2;i++){int X=x+i,Y=y+j;if(X<0||Y<0||X>=tw||Y>=th)continue;float c=tm[(size_t)Y*tw+X];if(c>max(abs(i)-1,abs(j)-1)*(float)T)m=max(m,c);}t2[(size_t)y*tw+x]=m;}
  for(int y=0;y<h2;y++)for(int x=0;x<w2;x++){size_t i=(size_t)y*w2+x;float R=t2[(size_t)(y/T)*tw+x/T];V3 c=half[i];if(R<1.f){blur[i]=c;continue;}float cs=coc2[i],cz=z2[i];int n=R<4?12:R<10?22:R<20?36:48;float tot=1,jit=rnd2(x&7,(y&7)+9)*6.28f;c=c*1.f;for(int k=0;k<n;k++){float r=sqrtf((k+.7f)/n)*R,a=k*2.3999632f+jit;int X=x+(int)lrintf(cosf(a)*r),Y=y+(int)lrintf(sinf(a)*r);if(X<0)X=0;if(Y<0)Y=0;if(X>=w2)X=w2-1;if(Y>=h2)Y=h2-1;size_t j=(size_t)Y*w2+X;float ss=coc2[j];if(z2[j]<cz*.98f)ss=min(ss,cs*1.6f);float m=clamp((ss-r)*.8f+.9f);V3 q=half[j];c+=mix(c*(1/tot),q,m);tot+=1;}blur[i]=c*(1/tot);}
  vector<V3>b=blur;for(int y=1;y<h2-1;y++)for(int x=1;x<w2-1;x++){size_t i=(size_t)y*w2+x;if(coc2[i]<3&&t2[(size_t)(y/T)*tw+x/T]<3)continue;blur[i]=(b[i]*4+(b[i-1]+b[i+1]+b[i-w2]+b[i+w2])*2+b[i-w2-1]+b[i-w2+1]+b[i+w2-1]+b[i+w2+1])*(1/16.f);}}
 vector<V3>add;void particles(){add.clear();if(S->pt.empty())return;add.assign(w2*h2,V3());float f2=fl*.5f,foc=S->cam.focus>0?S->cam.focus:len(S->cam.t-S->cam.p),K=W/1080.f;for(auto&q:S->pt){V3 a=q.a-S->cam.p,b=q.b-S->cam.p;float za=dot(a,cf),zb_=dot(b,cf);if(za<S->nearZ||zb_<S->nearZ)continue;float ax=w2*.5f+dot(a,cr)/za*f2,ay=h2*.5f-dot(a,cu)/za*f2,bx=w2*.5f+dot(b,cr)/zb_*f2,by=h2*.5f-dot(b,cu)/zb_*f2;float r0=q.w/za*f2*.5f,cc=min(18.f,S->cam.aper*.6f*fabsf(1-foc/za))*K*.5f;float r=max(.6f*K*.5f+.3f,r0+cc);float g=min(1.f,(r0*r0+.15f)/(r*r));int x0=max(0,(int)(min(ax,bx)-r-1)),x1=min(w2-1,(int)(max(ax,bx)+r+1)),y0=max(0,(int)(min(ay,by)-r-1)),y1=min(h2-1,(int)(max(ay,by)+r+1));float dx=bx-ax,dy=by-ay,dd=dx*dx+dy*dy+1e-6f,iz=1/za;if((x1-x0)>400||(y1-y0)>900)continue;for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float t=clamp(((x-ax)*dx+(y-ay)*dy)/dd),ex=x-ax-dx*t,ey=y-ay-dy*t,d=sqrtf(ex*ex+ey*ey);if(d>r+.5f)continue;size_t i=(size_t)y*w2+x;if(z2[i]>iz)continue;float e=clamp(1-d*d/(r*r));add[i]+=q.c*(g*(q.w>.8f?e*e:clamp(r+.5f-d)));}}}
 void post(){const Scene&s=*S;if(!add.empty())for(size_t i=0;i<blur.size();i++)blur[i]+=add[i];int bw=w2/4,bh=h2/4;vector<V3>b0(bw*bh);for(int y=0;y<bh;y++)for(int x=0;x<bw;x++){V3 c;for(int j=0;j<4;j++)for(int i=0;i<4;i++){V3 q=blur[(size_t)(y*4+j)*w2+x*4+i];float m=max(q.x,max(q.y,q.z));c+=q*(min(1.f,12/(m+1e-3f))*sst(.5f,2.2f,m*s.expo));}b0[y*bw+x]=c*(1/16.f);}
  auto gs=[&](vector<V3>&a,int r){vector<V3>t(a.size());for(int pass=0;pass<2;pass++)for(int k=0;k<2;k++){int A=k?bh:bw,B=k?bw:bh,sa=k?bw:1,sb=k?1:bw;for(int j=0;j<B;j++){V3 c;for(int i=-r;i<=r;i++)c+=a[(size_t)clamp(i,0,A-1)*sa+j*(size_t)sb];for(int i=0;i<A;i++){t[(size_t)i*sa+j*(size_t)sb]=c*(1.f/(2*r+1));c+=a[(size_t)min(A-1,i+r+1)*sa+j*(size_t)sb]-a[(size_t)max(0,i-r)*sa+j*(size_t)sb];}}a.swap(t);}};
  vector<V3>b1=b0,b2;gs(b1,max(1,bw/90));b2=b1;gs(b2,bw/22);for(size_t i=0;i<b1.size();i++)b1[i]=b1[i]*.55f+b2[i]*.75f;
  static uint8_t*lut=nullptr;if(!lut){lut=new uint8_t[8192];for(int i=0;i<8192;i++){float x=i/8191.f;lut[i]=(uint8_t)i,lut[i]=(uint8_t)(255*powf(x,1/2.2f)+.5f);}}
  static vector<float>gl;if(gl.empty()){gl.resize(8193);for(int i=0;i<=8192;i++)gl[i]=255*powf(i/8192.f,1/2.2f);}int fr=(int)lrintf(s.time*1000);float K=W/1080.f*.5f*2;
  auto bs=[&](float x,float y){x=clamp(x,0,bw-1.001f);y=clamp(y,0,bh-1.001f);int i=x,j=y;float a=x-i,b=y-j;const V3*q=&b1[j*bw+i];int dx=i+1<bw,dy=j+1<bh?bw:0;return mix(mix(q[0],q[dx],a),mix(q[dy],q[dy+dx],a),b);};
  for(int y=0;y<H;y++){float sy=clamp((y+.5f)*.5f-.5f,0,h2-1.001f);int j=sy;float fy=sy-j;float vy=(y+.5f)/H*2-1;for(int x=0;x<W;x++){float sx=clamp((x+.5f)*.5f-.5f,0,w2-1.001f);int i=sx;float fx=sx-i;size_t q=(size_t)j*w2+i;V3 bl=mix(mix(blur[q],blur[q+1],fx),mix(blur[q+w2],blur[q+w2+1],fx),fy);float co=coc2[(size_t)(y/2)*w2+x/2];float k=sst(.7f*K,2.0f*K,co);V3 c=k>=1?bl:mix(hdr[(size_t)y*W+x]+(add.empty()?V3():add[(size_t)(y/2)*w2+x/2]),bl,k);c+=bs((x+.5f)/8-.5f,(y+.5f)/8-.5f)*s.bloom;
    c=c*s.tint*s.expo+s.lift;float vx=(x+.5f)/W*2-1,vg=1-s.vig*sst(.45f,1.5f,vx*vx*.55f+vy*vy*.8f);c=c*vg;float l=dot(c,V3(.2126f,.7152f,.0722f));c=V3(max(0.f,l+(c.x-l)*s.sat),max(0.f,l+(c.y-l)*s.sat),max(0.f,l+(c.z-l)*s.sat));
    auto tm=[](float v){v*=.82f;return clamp((v*(2.51f*v+.03f))/(v*(2.43f*v+.59f)+.14f));};V3 o(tm(c.x),tm(c.y),tm(c.z));float g=(rnd2(x>>1,(y>>1)*3+fr)-.5f)*s.grain*255*1.6f+(rnd2(x+fr,y)-.5f)*.9f;uint8_t*w=&out[((size_t)y*W+x)*3];float bk=(1-s.black);if(s.lid>0){float ed=(1-s.lid)*1.4f*(1-.16f*vx*vx);bk*=1-sst(ed-.22f,ed,fabsf(vy+.12f));}const float*cc=&o.x;for(int e=0;e<3;e++){float v=gl[(int)(cc[e]*8192)];v=(v-118)*s.con+118;v=max(0.f,v)+s.white*(255-v);v=(v+g*(.35f+v/255))*bk;w[e]=(uint8_t)clamp(v+.5f,0,255);}}}
  // edge smoothing in the sharp zone
  vector<uint8_t>src;int y0=H,y1=0;for(int y=0;y<h2;y++){float dy=fabsf((y+.5f)/h2-s.cam.band)-s.cam.bw;if(dy<.12f){y0=min(y0,y*2);y1=max(y1,y*2+1);}}y0=max(2,y0);y1=min(H-3,y1);if(y0<y1){src.assign(out.begin()+(size_t)(y0-2)*W*3,out.begin()+(size_t)(y1+3)*W*3);auto lu=[&](int x,int y){const uint8_t*p=&src[((size_t)(y-y0+2)*W+x)*3];return p[0]*77+p[1]*150+p[2]*29;};auto px=[&](int x,int y){return &src[((size_t)(y-y0+2)*W+x)*3];};
   for(int y=y0;y<=y1;y++)for(int x=2;x<W-2;x++){int m=lu(x,y),nn=lu(x,y-1),ss=lu(x,y+1),e=lu(x+1,y),w=lu(x-1,y);int mx=max(m,max(max(nn,ss),max(e,w))),mn=min(m,min(min(nn,ss),min(e,w)));if(mx-mn<max(2600,mx/7))continue;int nw=lu(x-1,y-1),ne=lu(x+1,y-1),sw=lu(x-1,y+1),se=lu(x+1,y+1);float dx=-((nw+ne)-(sw+se)),dy=((nw+sw)-(ne+se));float r=1/(min(fabsf(dx),fabsf(dy))+max((nw+ne+sw+se)*.03f,2.f));dx=clamp(dx*r,-4,4);dy=clamp(dy*r,-4,4);auto sm=[&](float X,float Y,float*o){X=clamp(X,1,W-2.01f);Y=clamp(Y,y0-1,y1+.99f);int i=X,j=Y;float a=X-i,b=Y-j;const uint8_t*p=px(i,j),*q=px(i,j+1);for(int c=0;c<3;c++)o[c]=(p[c]*(1-a)+p[c+3]*a)*(1-b)+(q[c]*(1-a)+q[c+3]*a)*b;};float A[3],B[3];sm(x-dx/6,y-dy/6,A);sm(x+dx/6,y+dy/6,B);uint8_t*o=&out[((size_t)y*W+x)*3];for(int c=0;c<3;c++)o[c]=(uint8_t)((A[c]+B[c])*.5f+.5f);}}}
};
// ---------- timing ----------
struct TL{float dur=0;map<string,pair<float,float>>L;map<string,vector<float>>w;void load(const string&f){ifstream i(f);string s;while(getline(i,s)){stringstream q(s);string k;q>>k;if(k=="dur")q>>dur;else if(!k.empty()){float a,b;q>>a>>b;L[k]={a,b};float x;while(q>>x)w[k].push_back(x);}}}
 float T(const char*k){auto i=L.find(k);if(i==L.end()){fprintf(stderr,"no line %s\n",k);exit(1);}return i->second.first;}float E(const char*k){T(k);return L[k].second;}float W(const char*k,int n){T(k);auto&v=w[k];return v[min<int>(n,v.size()-1)];}};
static TL tl;
// ---------- captions and signs, drawn ahead of time by overlay.py ----------
struct Ov{float a,b,fi,fo;int x,y,w,h;string f;float pop;};static vector<Ov>ovs;static map<string,vector<uint8_t>>ovc;
static void loadOv(const string&d){ifstream i(d+"/list.txt");Ov o;string f;while(i>>o.a>>o.b>>o.fi>>o.fo>>o.x>>o.y>>o.w>>o.h>>o.pop>>f){o.f=d+"/"+f;ovs.push_back(o);}}
static void drawOv(Rend&R,float t){float k=R.W/2160.f;for(auto&o:ovs){if(t<o.a||t>=o.b){if(t>o.b+1)ovc.erase(o.f);continue;}float al=clamp(o.fi>0?(t-o.a)/o.fi:1)*clamp(o.fo>0?(o.b-t)/o.fo:1);if(al<=0)continue;auto&px=ovc[o.f];if(px.empty()){px.resize((size_t)o.w*o.h*4);FILE*f=fopen(o.f.c_str(),"rb");if(!f||fread(px.data(),1,px.size(),f)!=px.size()){fprintf(stderr,"overlay %s\n",o.f.c_str());exit(1);}fclose(f);}
  float sc=1+o.pop*powf(1-clamp((t-o.a)/.16f),2),ccx=(o.x+o.w*.5f)*k,ccy=(o.y+o.h*.5f)*k,hw=o.w*.5f*k*sc,hh=o.h*.5f*k*sc;int x0=max(0,(int)(ccx-hw)),x1=min(R.W-1,(int)(ccx+hw)),y0=max(0,(int)(ccy-hh)),y1=min(R.H-1,(int)(ccy+hh));for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float u=(x+.5f-ccx)/(k*sc)+o.w*.5f-.5f,v=(y+.5f-ccy)/(k*sc)+o.h*.5f-.5f;int i=floorf(u),j=floorf(v);float a=u-i,b=v-j;float c[4]={0,0,0,0};for(int q=0;q<4;q++){int X=i+(q&1),Y=j+(q>>1);if(X<0||Y<0||X>=o.w||Y>=o.h)continue;float w=(q&1?a:1-a)*(q>>1?b:1-b);const uint8_t*s=&px[((size_t)Y*o.w+X)*4];for(int e=0;e<4;e++)c[e]+=w*s[e];}float A=c[3]/255*al;if(A<=.002f)continue;uint8_t*d=&R.out[((size_t)y*R.W+x)*3];for(int e=0;e<3;e++)d[e]=(uint8_t)clamp(d[e]*(1-A)+c[e]*al+.5f,0,255);}}}
// ---------- main ----------
static int runMain(int argc,char**argv,const string&dir,function<void()>build,function<void(Scene&,float)>film,int FPS=24){noiseInit();tl.load(dir+"/timeline.txt");build();loadOv(dir+"/overlay");string mode=argc>1?argv[1]:"";
 if(mode=="still"){int W=atoi(argv[3]);W&=~15;Rend R(W,(W*16/9)&~7);for(int i=4;i<argc;i++){float t=atof(argv[i]);Scene s;s.time=t;film(s,t);R.frame(s);drawOv(R,t);char n[300];snprintf(n,300,"%s_%07.2f.ppm",argv[2],t);FILE*f=fopen(n,"wb");fprintf(f,"P6\n%d %d\n255\n",R.W,R.H);fwrite(R.out.data(),1,R.out.size(),f);fclose(f);fprintf(stderr,"%.2f tris %zu\n",t,R.G.size());}return 0;}
 if(mode=="run"){int W=atoi(argv[2]),a=atoi(argv[3]),b=atoi(argv[4]);int H=W*16/9;Rend R(W,H);vector<uint8_t>yuv((size_t)W*H*3/2);int N=(int)ceilf(tl.dur*FPS);b=min(b,N);for(int f=a;f<b;f++){float t=f/(float)FPS;Scene s;s.time=t;film(s,t);R.frame(s);drawOv(R,t);uint8_t*Y=yuv.data(),*U=Y+(size_t)W*H,*V=U+(size_t)W*H/4;const uint8_t*o=R.out.data();for(size_t i=0;i<(size_t)W*H;i++)Y[i]=(uint8_t)((o[i*3]*11966+o[i*3+1]*40254+o[i*3+2]*4064+32768*33)>>16);for(int y=0;y<H/2;y++)for(int x=0;x<W/2;x++){size_t q=((size_t)y*2*W+x*2)*3;int r=o[q]+o[q+3]+o[q+W*3]+o[q+W*3+3],g=o[q+1]+o[q+4]+o[q+W*3+1]+o[q+W*3+4],bb=o[q+2]+o[q+5]+o[q+W*3+2]+o[q+W*3+5];U[(size_t)y*W/2+x]=(uint8_t)((-6596*r-22189*g+28784*bb+(128<<18)+131072)>>18);V[(size_t)y*W/2+x]=(uint8_t)((28784*r-26145*g-2639*bb+(128<<18)+131072)>>18);}if(fwrite(yuv.data(),1,yuv.size(),stdout)!=yuv.size())return 1;}return 0;}
 fprintf(stderr,"still <prefix> <width> t... | run <width> <first> <last>\n");return 1;}
