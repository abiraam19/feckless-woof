// One shared world for every shot. 1 unit = 25 m. Every sail is a true patch of the same sphere, R = 3 (75 m).
import{T,S,rn,pick,m,add,bx,cy,sp,tube,grp,tex,man}from'../lib.js';
export const Rs=3,OR='#ff6a2b',BASE='#c79c82',INKC='#16263a';const be=.05,V=(x,y,z)=>new T.Vector3(x,y,z);
// a rib leaves the foot of the sail along a great circle and stops at the ridge (x = 0)
const top_=(w,ph)=>{let a=0,b=1.5;for(let i=0;i<30;i++){const t=(a+b)/2,x=w+Rs*(Math.cos(be)*(Math.cos(t)-1)-Math.sin(be)*Math.sin(t)*Math.cos(ph));x>0?a=t:b=t}return a};
export const pt=(w,ph,t)=>V(w+Rs*(Math.cos(be)*(Math.cos(t)-1)-Math.sin(be)*Math.sin(t)*Math.cos(ph)),Rs*(Math.sin(be)*(Math.cos(t)-1)+Math.cos(be)*Math.cos(ph)*Math.sin(t)),Rs*Math.sin(ph)*Math.sin(t));
export const ctr=w=>V(w-Rs*Math.cos(be),-Rs*Math.sin(be),0);
const tileT=tex(1024,1024,(g,W,H)=>{g.fillStyle='#efeadf';g.fillRect(0,0,W,H);for(let i=0;i<16;i++)for(let j=0;j<22;j++){g.strokeStyle='#d9d0be';g.lineWidth=3;g.beginPath();g.moveTo(i*64,j*48+26);g.lineTo(i*64+32,j*48);g.lineTo(i*64+64,j*48+26);g.stroke();if((i+j)%3==0){g.fillStyle='#ffffff';g.beginPath();g.moveTo(i*64+4,j*48+28);g.lineTo(i*64+32,j*48+5);g.lineTo(i*64+60,j*48+28);g.lineTo(i*64+60,j*48+44);g.lineTo(i*64+32,j*48+21);g.lineTo(i*64+4,j*48+44);g.fill()}}g.strokeStyle='#c9bfab';g.lineWidth=4;for(let i=0;i<=16;i++){g.beginPath();g.moveTo(i*64,0);g.lineTo(i*64,H);g.stroke()}});
const tile=()=>new T.MeshStandardMaterial({map:tileT,side:2,roughness:.38,envMapIntensity:.5});
export const patch=(w,f,b,mt,sg=1,n=26,k=22,off=0)=>{const p=[],u=[],id=[];for(let i=0;i<=n;i++){const ph=f+(b-f)*i/n,te=top_(w,ph);for(let j=0;j<=k;j++){const q=pt(w,ph,te*j/k);if(off){const c=ctr(w);q.sub(c).multiplyScalar(1+off).add(c)}p.push(q.x*sg,q.y,q.z);u.push(i/n,j/k)}}for(let i=0;i<n;i++)for(let j=0;j<k;j++){const a=i*(k+1)+j,c=a+k+1;id.push(a,c,a+1,a+1,c,c+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));g.setIndex(id);g.computeVertexNormals();return new T.Mesh(g,mt)};
const sh=q=>{q.castShadow=q.receiveShadow=true;return q};
const glass=(w,f,P)=>{const p=[],id=[],N=22;for(let j=0;j<=N;j++){const te=top_(w,f),q=pt(w,f-.06,top_(w,f-.06)*j/N);for(let i=0;i<=8;i++){const x=q.x*(1-i/4);p.push(x,q.y,q.z-.03+.12*(1-j/N)*(1-(i/4-1)**2))}}for(let j=0;j<N;j++)for(let i=0;i<8;i++){const a=j*9+i;id.push(a,a+1,a+9,a+1,a+10,a+9)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setIndex(id);g.computeVertexNormals();P.add(sh(new T.Mesh(g,new T.MeshStandardMaterial({color:'#7c5a3c',side:2,roughness:.15,metalness:.35}))));for(let i=1;i<8;i++){const L=[];for(let j=0;j<=N;j+=2){const q=pt(w,f-.06,top_(w,f-.06)*j/N);L.push([q.x*(1-i/4),q.y,q.z+.12*(1-j/N)*(1-(i/4-1)**2)-.01])}tube(L,.008,'#3a2a1f',P,.5)}};
export const ribs=(w,f,b,n,P,o={})=>{for(let i=0;i<n;i++)for(const s of o.sides||[1,-1]){const ph=f+(b-f)*i/(n-1),te=top_(w,ph)*(o.len?.(i,s)??1);if(te<.02)continue;const L=[];for(let j=0;j<=12;j++){const q=pt(w,ph,te*j/12);L.push([q.x*s,q.y,q.z])}tube(L,o.r||.035,o.c?.(i,s)||'#e6e0d4',P,.5)}};
// sails: [x, z, width, front lean, back sweep, facing]
export const SAIL=[[-1.15,1.75,.62,.42,-1.05,1],[-1.15,.55,1.0,.4,-1.12,1],[-1.15,-.75,.78,.36,-1.0,1],[-1.15,-1.75,.6,.4,-1.0,-1],[1.15,1.5,.52,.42,-1.05,1],[1.15,.5,.84,.4,-1.1,1],[1.15,-.6,.66,.36,-1.0,1],[1.15,-1.5,.52,.4,-1.0,-1],[-2.75,-2.75,.34,.42,-1.05,1],[-2.75,-2.95,.34,.42,-1.05,-1]];
const PY=.42;export const place=(q,P=S)=>{const g=grp(q[0],PY,q[1],P);g.rotation.y=(q[5]<0?Math.PI:0)+(q[0]<0?.1:-.1)*(q[5]);return g};
export const sail=(q,P=S)=>{const g=place(q,P);for(const s of[1,-1])g.add(sh(patch(q[2],q[3],q[4],tile(),s)));glass(q[2],q[3],g);tube([...Array(13)].map((_,i)=>{const ph=q[3]+(q[4]-q[3])*i/12,p=pt(q[2],ph,top_(q[2],ph));return[0,p.y+.012,p.z]}),.022,'#efe9dc',g,.5);return g};
export function podium(){
 // podium with the great steps on the city side
 bx(5.3,.44,5.7,BASE,-.1,0,.35,.04);bx(4.8,.08,4.9,'#d3ac93',-.1,.38,.2,.02);for(let i=0;i<11;i++)bx(5.2,.04,.1,i%2?'#cfa88f':'#dfbda7',-.1,.4-i*.04,-2.55-i*.1);for(const z of[1,2,2.8])bx(5.33,.07,.35,'#5d4636',-.1,.17,z);
}
export function bridge(){let G;
 {const g=grp(0,0,0);G=g;const N=22,L=10,A=(i,h,b)=>[-L/2+L*i/N,b+h*(1-(2*i/N-1)**2),0];for(const z of[-.35,.35]){const c1=[],c2=[];for(let i=0;i<=N;i++){const a=A(i,2.6,.5),b=A(i,2.3,0.1);a[2]=b[2]=z;c1.push(a);c2.push(b);if(i)tube([a,b],.025,'#8fa1b1',g);if(i%1==0&&b[1]>1.0)tube([b,[b[0],1.0,z]],.018,'#9fb0be',g)}tube(c1,.06,'#8496a6',g,.5);tube(c2,.06,'#8496a6',g,.5)}bx(16,.1,.9,'#a3b1bd',0,.95,0,0,g);for(const x of[-5.2,5.2])for(const z of[-.55,.55])bx(.6,2.1,.4,'#d8c9b2',x,-.1,z,.03,g)}
return G}
