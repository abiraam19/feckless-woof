// Mockup 3: the lock staircase, cut open. Lake water runs down through tunnels and lifts the ship.
import{T,R,S,C,rn,pick,Kit,lights,view,px,flat,mesh,grp,water,man,ship,tree,tag,cap}from'./kit.js';
document.body.style.background='linear-gradient(#3f9fd8,#a9dcec 52%,#ffe9c4)';lights({q:13,k:2.7,h:1.15});
const ST=1.05,X=[-5.4,-2.0,1.4,4.8],F=-1.5,ZF=2.2,ZB=-5.2,XL=-9.2,XR=9.4,CN='#fbf3e0',CN2='#efe3c8';const K=new Kit;
const lev=i=>.25+ST*i;// water level of step i
// ground slabs: soil layers visible on the cut face
const soil=(x0,x1,top)=>{const w=x1-x0,c=(x0+x1)/2,ly=[['#86b96b',.16],['#b98d5f',.75],['#95704c',.9],['#77563c',9]];let y=top;for(const[k,h]of ly){const b=Math.max(-3.4,y-h);K.box(w,y-b,.02+(-2.55-ZB),k,c,b,(-2.55+ZB)/2,0,0,0,.02);y=b;if(y<=-3.4)break}};
soil(X[0],X[1],lev(1)+.35);soil(X[1],X[2],lev(2)+.35);soil(X[2],XR,lev(3)+.3);soil(XL,X[0],.55);
// base rock under everything
for(const[y,h,c]of[[-2.3,.8,'#95704c'],[-3.1,.8,'#77563c'],[-3.9,.8,'#5f4431']])K.box(XR-XL,h,ZF-ZB,c,(XL+XR)/2,y,(ZF+ZB)/2,0,0,0,.02);
// chambers: floor, back wall, middle wall; two lanes, front lane cut open
for(let i=0;i<3;i++){const x0=X[i],x1=X[i+1],w=x1-x0,c=(x0+x1)/2,top=lev(i+1)+.42,fl=lev(i)-1.05;K.box(w,fl-F+.0,4.75,CN2,c,F,-.18,0,0,0,.02);for(const[z,d]of[[-2.4,.32],[-.12,.55]])K.box(w,top-fl,d,CN,c,fl,z,0,0,0,.03);for(let k=0;k<6;k++)K.box(.03,top-fl-.2,.02,'#cdbf9f',x0+.3+k*w/6,fl+.05,.165);K.box(w,.05,.12,'#ffc531',c,top,.1).box(w,.03,.05,'#6d7a88',c,top,-.08).box(w,.03,.05,'#6d7a88',c,top,-.22);
 K.box(.4,top-fl+.05,.34,CN,x0,fl,ZF-.17).box(.4,top-fl+.05,.34,CN,x0,fl,-.12);}
K.box(.4,lev(3)+.42-lev(2)+1.05,.34,CN,X[3],lev(2)-1.05,ZF-.17);K.box(XR-X[3],lev(3)-1.0-F,4.75,'#b98d5f',(XR+X[3])/2,F,-.18,0,0,0,.02);K.box(.5,1.42,.55,CN,X[3]+.25,lev(3)-1.0,-.12);K.box(X[0]-XL,.4,4.75,'#c9a878',(XL+X[0])/2,F,-.18);
// culvert tunnel along the cut face
const tz=ZF-.02;for(let i=0;i<3;i++){const fl=lev(i)-1.05,x0=X[i],x1=X[i+1];K.box(x1-x0-.1,.36,.06,'#4a5b6d',(x0+x1)/2,fl-.52,ZF-.0)}
K.to();
const W='#3fb9cc';// water: sea, three chambers (middle one filling), lake, back lane
water(XL,X[0],-2.5,ZF,lev(0),F+.4,'#2f9fc0');for(let i=0;i<3;i++){const y=i==1?lev(1)+.62:lev(i);water(X[i]+.05,X[i+1]-.05,.17,ZF,y,lev(i)-1.05,W);water(X[i]+.05,X[i+1]-.05,-2.24,-.4,i==1?lev(2):lev(i+(i==0?1:0)),lev(i)-1.05,W)}water(X[3]+.05,XR,-2.5,ZF,lev(3),lev(3)-1.0,'#49c0c4');
// glowing flow with arrows
const gl=flat({color:'#7fe9ff',emissive:'#38cfff',emissiveIntensity:.75});for(let i=0;i<3;i++){const fl=lev(i)-1.05,b=mesh(new T.BoxGeometry(X[i+1]-X[i]-.3,.2,.05),gl);b.position.set((X[i]+X[i+1])/2,fl-.34,ZF+.03);b.castShadow=false}
const ar=(x,y,r,s=1)=>{const h=new T.Shape();h.moveTo(-.3,-.07);h.lineTo(.02,-.07);h.lineTo(.02,-.17);h.lineTo(.3,0);h.lineTo(.02,.17);h.lineTo(.02,.07);h.lineTo(-.3,.07);h.closePath();const q=mesh(new T.ExtrudeGeometry(h,{depth:.05,bevelEnabled:false}),flat({color:'#ffffff',emissive:'#ffffff',emissiveIntensity:.35}));q.position.set(x,y,ZF+.07);q.rotation.z=r;q.scale.setScalar(s);q.castShadow=false};for(const x of[4.1,3.0,2.0])ar(x,lev(2)-1.05-.34,Math.PI);ar(1.42,lev(1)-.55,-2.0,.9);for(const x of[.6,-.4,-1.4])ar(x,lev(1)-1.05-.34,Math.PI);for(const x of[.7,-.3,-1.3])ar(x,lev(1)-.72,Math.PI/2,1.15);
// mitre gates: steel, riveted, slightly angled
const gate=(x,y0,h,z0,z1)=>{const m=(z0+z1)/2,d=(z1-z0)/2;for(const s of[-1,1]){const k=grp(S,x+.12,y0,m+s*d/2,s*.2),G=new Kit;G.box(.14,h,d*1.03,'#5d7f96',0,0,0);for(let i=0;i<Math.floor(h/.3);i++)G.box(.19,.045,d*1.03,'#44647c',0,.08+i*.3,0);G.box(.24,.05,d*1.03,'#d9e2e8',0,h,0).box(.03,.16,d,'#ffc531',.1,h+.05,0);G.to(k)}};for(let i=0;i<4;i++){const y0=lev(Math.max(0,i-1))-1.05,t=lev(i)+.25;for(const[a,b]of[[.17,ZF-.02],[-2.24,-.4]])gate(X[i],y0,t-y0,a,b)}
// ships, locomotives
ship(S,-.3,lev(1)+.62,1.18,0,.9);ship(S,7.3,lev(3),1.05,0,.8,{c:'#2f7f74'});ship(S,-7.6,lev(0),1.1,0,.78,{c:'#8a3b32'});ship(S,3.1,lev(2),-1.32,Math.PI,.78,{c:'#5a4a8a'});
const mule=(x,y,z)=>{const g=grp(S,x,y,z);new Kit().box(.5,.17,.22,'#e9ecef',0,.06,0).box(.13,.15,.2,'#28405e',-.17,.2,0).box(.13,.15,.2,'#28405e',.17,.2,0).box(.52,.04,.24,'#ff8a2b',0,.04,0).cyl(.05,.05,.06,8,'#444c5a',0,.23,0).to(g)};for(const[x,i]of[[-1.35,1],[.75,1],[2.2,2],[4.2,2],[-4.6,0]])mule(x,lev(i+1)+.44,-.15);
const rope=(a,b)=>{const c=new T.LineCurve3(new T.Vector3(...a),new T.Vector3(...b));mesh(new T.TubeGeometry(c,1,.012,5),flat({color:'#3a4250'}))};rope([.75,lev(2)+.6,-.1],[.95,lev(1)+1.0,.9]);rope([-1.35,lev(2)+.6,-.1],[-1.4,lev(1)+1.0,.95]);
// control house, dam and spillway in the back, jungle
{const y=lev(2)+.35,B=new Kit;B.box(1.5,.75,.85,'#f6f0e1',-.3,y,-3.5).box(1.05,.5,.7,'#f6f0e1',-.3,y+.75,-3.5);for(let i=0;i<6;i++)B.box(.14,.36,.03,'#3d6a8a',-.88+i*.23,y+.2,-3.07);for(let i=0;i<5;i++)B.box(.14,.26,.03,'#3d6a8a',-.72+i*.21,y+.88,-3.14);for(const[q,h,w,d]of[[y+.72,.2,1.8,1.15],[y+1.22,.24,1.35,1.0]])B.add(new T.ConeGeometry(.72,1,4),'#d2603f',-.3,q+h/2,-3.5,Math.PI/4,0,0).g.at(-1).scale(1,1,1);B.g.splice(-2);for(const[q,h,w,d]of[[y+.72,.22,1.75,1.1],[y+1.22,.3,1.3,.95]]){const c=new T.ConeGeometry(.7071,1,4);c.rotateY(Math.PI/4);c.scale(w,h,d);B.add(c,'#d2603f',-.3,q+h/2,-3.5)}
 for(let i=0;i<150;i++){const x=XL+.3+rn()*(XR-XL-.6),z=ZB+.25+rn()*(-2.95-ZB);if(Math.abs(x+.3)<1.25&&z>-4.3)continue;const t=x<X[0]?.55:x<X[1]?lev(1)+.35:x<X[2]?lev(2)+.35:lev(3)+.3;tree(B,x,t,z,.75+rn()*.75)}B.to()}
// people: line handlers, inspectors, visitors
for(let i=0;i<30;i++){const s=i%3,x=X[s]+.35+rn()*2.8;man(S,x,lev(s+1)+.42,(rn()<.5?-.32:-2.42)+rn()*.08,1.25)}man(S,-.25,lev(2)+.42,.06,1.4,{r:.2,c:'#ff8a2b',arm:-2.4});for(let i=0;i<8;i++)man(S,-1.2+rn()*1.9,lev(2)+.35,-2.95+rn()*.25,1.2,{hat:0});for(let i=0;i<4;i++)man(S,X[1]-.1+rn()*.2,lev(2)+.3,.5+i*.35,.8);
// low-poly clouds drifting past, gulls over the lake
{const c=(x,y,z,k)=>{const Q=new Kit;for(const[a,b,d,r]of[[0,0,0,.8],[.85,-.12,.1,.6],[-.85,-.14,.05,.62],[.35,.35,-.1,.55],[-.4,.3,.1,.5],[1.5,-.25,0,.38],[-1.5,-.25,0,.36]])Q.ico(r,'#ffffff',a,b,d,1);const g=grp(S,x,y,z,-.65,k);const q=Q.to(g);q.castShadow=false};c(-5.6,8.2,-5,.85);c(6.0,9.4,-4,1.0);c(.6,11.2,-7,.8);c(-1.2,-6.9,4.2,.75);c(5.6,-4.6,4.4,.9)}
for(let i=0;i<8;i++){const Q=new Kit,g=grp(S,3+rn()*5,6.2+rn()*1.6,-2+rn()*2,rn()*6,.9);for(const s of[-1,1])Q.add(new T.ConeGeometry(.05,.34,3),'#ffffff',s*.15,0,0,0,0,s*1.75);Q.to(g).castShadow=false}
view(6.55,[.25,1.15,-.6],-37,30,-.2);R.render(S,C);
tag([5.6,lev(3),1.4],800,455,'Lake: 85 ft up');tag([2.9,lev(2)-1.4,2.3],800,1262,'Tunnels. No pumps.','o');tag([-1.55,lev(1)+.62,1.95],250,1330,'About 10 minutes');
cap('the ship rises');
