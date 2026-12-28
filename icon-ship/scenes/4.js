import{T,S,stage,add,bx,cy,sp,html,tag,grp,rn,m,man,plane,arrow,tex,INK,WHITE,YEL,CORAL,TEAL,BLUE,PINK}from'../lib.js';
document.body.style.background='linear-gradient(#152453,#3a4d9b 40%,#7d8fe0 75%,#b9c4ff)';
const st=stage(5.6,[0,1.1,0],24,22,.45);const A=-14*Math.PI/180; // lean to the right
const hb=2.9,dr=1.15,top=1.55;
// rounded box hull section, drawn in the ship's own axes, water level at y=0 when upright
const hull=(b,d,t,r=.55)=>{const s=new T.Shape();s.moveTo(-b,t);s.lineTo(-b,-d+r);s.quadraticCurveTo(-b,-d,-b+r,-d);s.lineTo(b-r,-d);s.quadraticCurveTo(b,-d,b,-d+r);s.lineTo(b,t);s.closePath();return s};
const zf=1.5,G=grp();G.rotation.z=A;const ex=(s,d,c,z)=>add(new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:false}),c,0,0,z,G);
{const o=hull(hb,dr,top);o.holes.push(hull(hb-.1,dr-.1,top-.02,.5));ex(o,3,WHITE,-1.5);ex(hull(hb-.02,dr-.02,top-.02),.1,'#ffd9c2',-1.5)}
const fz=zf-.75,dz=.5;const cols=['#ffab8a','#7fd6d6','#ffd469','#9db9ff','#ffa3ba','#a5dd9b'];
let n4=0;const cell=(x,y,w,h,c)=>{bx(w-.04,h-.04,.05,c,x,y,1.05,0,G);bx(w,.05,.42,WHITE,x,y-.05,1.27,0,G);bx(.05,h,.42,WHITE,x-w/2,y-.05,1.27,0,G);bx(.05,h,.42,WHITE,x+w/2,y-.05,1.27,0,G);if((n4++)%2){bx(.22,.09,.2,WHITE,x-.06,y,1.3,.02,G);bx(.13,.1,.21,cols[(n4+2)%6],x-.02,y,1.3,.02,G)}else man(x+.02,y,1.36,.27,G)};
// low engine space, then decks; superstructure narrower with an open centre
bx(5.3,.05,1,'#5b6b80',0,-1.04,1,0,G);for(const x of[-1.7,0,1.7]){bx(.95,.38,.7,CORAL,x,-.99,1,.06,G);for(let i=0;i<3;i++){cy(.08,.16,'#eef3f7',x-.27+i*.27,-.62,1.05,G)}}
for(let j=0;j<4;j++)for(let i=0;i<10;i++)cell(-2.52+i*.56,-.4+j*.48,.56,.48,cols[(i*5+j*3)%6]);
bx(5.8,.08,3,'#e9d3ae',0,top,0,0,G);
for(const s of[-1,1]){bx(1.7,2.4,2.5,WHITE,s*1.95,top+.08,-.25,0,G);for(let j=0;j<5;j++)for(let i=0;i<3;i++){const x=s*1.95-.56+i*.56;cell(x,top+.13+j*.48,.56,.48,cols[(i+j*2+(s>0?3:0))%6]);}bx(1.78,.08,2.9,'#e9d3ae',s*1.95,top+2.53,.05,0,G);bx(1.1,.05,1.3,'#22b4dc',s*1.95,top+2.6,.2,.02,G)}
for(let i=0;i<6;i++){const x=-.8+i*.32,z=.2+(i%3)*.4;cy(.03,.25,'#7a4b28',x,top+.08,z,G);sp(.17,'#2fae6d',x,top+.46,z,G)}

// sea, open where the hull sits; surface stays level
const W=8,D=2.7;const toW=(x,y)=>[x*Math.cos(A)-y*Math.sin(A),x*Math.sin(A)+y*Math.cos(A)];
const L=[],pts=hull(hb,dr,top).getPoints(16);const poly=pts.map(p=>toW(p.x,p.y));
// waterline crossings
const cr=[];for(let i=0;i<poly.length;i++){const a=poly[i],b=poly[(i+1)%poly.length];if((a[1]>0)!=(b[1]>0)){cr.push([a[0]+(b[0]-a[0])*a[1]/(a[1]-b[1]),0])}}cr.sort((a,b)=>a[0]-b[0]);
const under=poly.filter(p=>p[1]<=0),wet=[cr[0],...under,cr[1]];
let ar=0,mx=0,my=0;for(let i=0;i<wet.length;i++){const a=wet[i],b=wet[(i+1)%wet.length],c=a[0]*b[1]-b[0]*a[1];ar+=c;mx+=(a[0]+b[0])*c;my+=(a[1]+b[1])*c}const CB=[mx/3/ar,my/3/ar];
const Gp=toW(0,.35);console.log('B',CB,'G',Gp);
const sh=new T.Shape();sh.moveTo(-W,0);wet.forEach(p=>sh.lineTo(...p));sh.lineTo(W,0);sh.lineTo(W,-D);sh.lineTo(-W,-D);const ft=tex(8,512,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#33cbe0');q.addColorStop(1,'#0b4f8a');g.fillStyle=q;g.fillRect(0,0,w,h)});
const sg=new T.ShapeGeometry(sh);{const p=sg.attributes.position,u=sg.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,.5,1+p.getY(i)/D)}add(sg,new T.MeshStandardMaterial({map:ft,roughness:.4}),0,0,zf+.01).castShadow=false;
const sf=(x0,x1,z0,z1)=>{const q=add(new T.PlaneGeometry(x1-x0,z1-z0),m('#2bbfd6',{roughness:.2}),(x0+x1)/2,0,(z0+z1)/2);q.rotation.x=-Math.PI/2};sf(-W,cr[0][0],-1.5,zf);sf(cr[1][0],W,-1.5,zf);sf(-W,W,-5,-1.5);
for(let i=0;i<60;i++){const x=-W+rn()*2*W,z=-4.8+rn()*6.1;if(x>cr[0][0]-.5&&x<cr[1][0]+.5&&z>-1.6)continue;const q=bx(.3+rn()*.5,.012,.03,'#c9f6fb',x,0,z)}
// forces: weight through G, water push through the shifted centre of the underwater shape
sp(.17,INK,Gp[0],Gp[1],zf+.35);arrow(Gp[0],Gp[1],zf+.35,2,.14,CORAL,false);
sp(.17,INK,CB[0],CB[1],zf+.35);arrow(CB[0],CB[1],zf+.35,2,.14,YEL,true);
st.R.render(S,st.cam);
html(`<h1 style="color:#fff">THE SEA PUSHES<br><span style="color:#ffc531">IT BACK UP</span></h1>`);
tag(st,[CB[0],CB[1]+1.85,zf+.35],850,640,'Water pushes up','y');tag(st,[Gp[0],Gp[1]-1.9,zf+.35],230,1300,'Weight pulls down','c');
tag(st,[cr[1][0],-.35,zf],830,1300,'Low side sinks deeper');
// righting curve computed for this same box-shaped section, G as drawn
const gz=d=>{const a=-d*Math.PI/180,T1=(x,y)=>[x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a)],P=hull(hb,dr,top).getPoints(16).map(p=>T1(p.x,p.y));const cut=h=>{const o=[];for(let i=0;i<P.length;i++){const p=P[i],q=P[(i+1)%P.length];if(p[1]<=h)o.push(p);if((p[1]>h)!=(q[1]>h)){const t=(h-p[1])/(q[1]-p[1]);o.push([p[0]+(q[0]-p[0])*t,h])}}let A=0,X=0;for(let i=0;i<o.length;i++){const p=o[i],q=o[(i+1)%o.length],c=p[0]*q[1]-q[0]*p[1];A+=c;X+=(p[0]+q[0])*c}return[Math.abs(A/2),X/3/A]};
 if(!gz.a){gz.a=1;const s=A0();gz.t=s}let lo=-4,hi=4;for(let i=0;i<50;i++){const h=(lo+hi)/2;cut(h)[0]<gz.t?lo=h:hi=h}return cut(lo)[1]-T1(0,.35)[0]};
function A0(){const P=hull(hb,dr,0).getPoints(16);let A=0;P.forEach((p,i)=>{const q=P[(i+1)%P.length];A+=p.x*q.y-q.x*p.y});return Math.abs(A/2)}
const N=[...Array(41)].map((_,i)=>[i,gz(i)]);console.log('gz',N.filter(n=>n[0]%10==0).map(n=>n[1].toFixed(2)).join());const mxg=Math.max(...N.map(n=>n[1]))*1.12,X=d=>60+d*16.5,Y=v=>165-v/mxg*140;
html(`<div class=card style="left:140px;width:800px;top:1568px;padding:18px 30px 14px"><div style="font:700 36px B">Lean further, get pushed back harder</div><div style="font:600 21px I;opacity:.7;margin:2px 0 4px">Worked out for this simple hull, not Icon’s own data</div><svg viewBox="0 0 740 205" width="740" style="display:block"><path d="M60 15V165H725" stroke="#10243e" stroke-width="4" fill="none"/><path d="M${N.map(([d,v])=>X(d)+' '+Y(v)).join('L')}L${X(40)} 165L60 165Z" fill="#ffc53155"/><path d="M${N.map(([d,v])=>X(d)+' '+Y(v)).join('L')}" stroke="#f0a800" stroke-width="8" fill="none"/><circle cx="${X(14)}" cy="${Y(gz(14))}" r="13" fill="#ff6b4a" stroke="#fff" stroke-width="5"/><g font-family="I" font-size="23" fill="#10243e">${[0,10,20,30,40].map(d=>`<text x="${X(d)}" y="195" text-anchor="middle">${d}°</text>`).join('')}<text x="${X(14)+22}" y="${Y(gz(14))+16}" font-weight="600">you are here</text><text transform="translate(40 150) rotate(-90)">Push back</text></g></svg></div>`);
html(`<div class=cap>And <b>shoves it back up.</b></div>`);
