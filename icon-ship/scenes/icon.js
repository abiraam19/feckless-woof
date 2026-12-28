// Whole ship in its real proportions: 1 unit = 25 m (365 m long, 48.5 m hull beam, 9.25 m draft)
import{T,S,rn,pick,m,add,bx,cy,sp,tube,grp,tex,plane,man,INK,CORAL,YEL,TEAL,BLUE,WHITE}from'../lib.js';
const B=.97,Y0=-.37,YH=.62,XS=-7.25,DH=.118,ND=12,Y1=.9;const NAVY='#12325c',GL='#1d3f5e',DECK='#b98d5e';
const stem=y=>7.32+Math.max(0,y)*.1,half=(x,y)=>{const e=stem(y),x0=3.1+y*.9,f=x<=x0?1:Math.pow(Math.max(0,1-Math.pow((x-x0)/(e-x0),2.2)),.78);const r=.2,d=y<Y0+r?Math.sqrt(Math.max(0,1-((Y0+r-y)/r)**2)):1;return B*f*(.4+.6*d)};
const inst=(g,mt,L,P)=>{const q=new T.InstancedMesh(g,typeof mt=='string'?m(mt):mt,L.length),o=new T.Object3D();L.forEach((a,i)=>{o.position.set(a[0],a[1],a[2]);o.rotation.set(0,a[3]||0,0);o.scale.set(a[4]||1,a[5]||1,a[6]||1);o.updateMatrix();q.setMatrixAt(i,o.matrix);if(a[7])q.setColorAt(i,new T.Color(a[7]))});q.castShadow=q.receiveShadow=true;P.add(q);return q};
function hullSide(sg){const p=[],c=[],id=[],n=160,M=60,w=new T.Color(WHITE),b=new T.Color('#1d4f86'),l=new T.Color('#6fb4e2'),r=new T.Color('#b5432f');for(let j=0;j<=M;j++){const y=Y0+(YH-Y0)*j/M;for(let i=0;i<=n;i++){const x=XS+(stem(y)-XS)*i/n;p.push(x,y,sg*half(x,y));const q=y<.03?r:y<.075?b:y<YH-.05?l:w;c.push(q.r,q.g,q.b)}}for(let j=0;j<M;j++)for(let i=0;i<n;i++){const a=j*(n+1)+i;id.push(a,a+1,a+n+2,a,a+n+2,a+n+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('color',new T.Float32BufferAttribute(c,3));g.setIndex(id);g.computeVertexNormals();return g}
const planShape=(x0,x1,b,nose)=>{const s=new T.Shape();s.moveTo(x0,-b);s.lineTo(x1-nose,-b);s.bezierCurveTo(x1-nose*.35,-b,x1,-b*.6,x1,0);s.bezierCurveTo(x1,b*.6,x1-nose*.35,b,x1-nose,b);s.lineTo(x0,b);s.closePath();return s};
const slab=(sh,h,c,y,P)=>{const q=add(new T.ExtrudeGeometry(sh,{depth:h,bevelEnabled:false,curveSegments:28}),c,0,y,0,P);q.rotation.x=-Math.PI/2;return q};
export function icon(P=S){const hm=new T.MeshStandardMaterial({vertexColors:true,side:2,roughness:.4,envMapIntensity:.3});add(hullSide(1),hm,0,0,0,P);add(hullSide(-1),hm,0,0,0,P);bx(.05,YH-Y0-.12,B*1.9,WHITE,XS,Y0+.12,0,0,P);
 // name on the bow and rows of hull windows
 for(const s of[1,-1]){const t=plane(1.75,.16,tex(1400,128,g=>{g.fillStyle='#12325c';g.font='700 112px B';g.textAlign='center';g.letterSpacing='8px';g.fillText('ICON OF THE SEAS',700,104)}),4.45,.5,s*(half(4.45,.5)+.03),{},P);t.rotation.y=s>0?.07:Math.PI-.07}
 {const L=[];for(let j=0;j<2;j++)for(let i=0;i<72;i++){const x=-6.9+i*.142,y=.31+j*.13;L.push([x,y,half(x,y)+.002],[x,y,-half(x,y)-.002])}inst(new T.BoxGeometry(.075,.05,.012),GL,L,P)}
 // fore deck with helipad
 {const s=new T.Shape(),N=50,X=i=>XS+(stem(YH)-XS)*i/N;for(let i=0;i<=N;i++)s[i?'lineTo':'moveTo'](X(i),-half(X(i),YH));for(let i=N;i>=0;i--)s.lineTo(X(i),half(X(i),YH));slab(s,.03,'#e9e4da',YH-.02,P);cy(.34,.015,'#2f8f6a',6.25,YH+.012,0,P);plane(.5,.5,tex(128,128,g=>{g.strokeStyle='#fff';g.lineWidth=8;g.beginPath();g.arc(64,64,54,0,7);g.stroke();g.fillStyle='#fff';g.font='700 74px B';g.textAlign='center';g.fillText('H',64,90)}),6.25,YH+.035,0,{},P).rotation.set(-Math.PI/2,0,Math.PI/2)}
 // lifeboat deck: dark recess, boats
 slab(planShape(XS+.15,4.9,B-.16,.7),Y1-YH,GL,YH,P);{const L=[],K=[],D=[];for(let i=0;i<17;i++)for(const s of[1,-1]){const x=-6.1+i*.58;if(Math.abs(x+.3)<.5)continue;L.push([x,YH+.1,s*(B-.05)]);K.push([x,YH+.175,s*(B-.05)]);D.push([x-.28,YH+.14,s*(B-.06)])}const g=new T.CapsuleGeometry(.07,.32,6,14);g.rotateZ(Math.PI/2);inst(g,'#f4a21d',K.map(a=>[a[0],a[1]-.02,a[2]]),P);const g2=new T.CapsuleGeometry(.072,.33,6,14);g2.rotateZ(Math.PI/2);g2.scale(1,.75,1);inst(g2,WHITE,L.map(a=>[a[0],a[1]-.0,a[2]]),P);inst(new T.BoxGeometry(.025,.28,.05),WHITE,D,P)}
 // the Pearl window amidships
 for(const s of[1,-1]){bx(.95,.27,.03,m('#8fdcf5',{emissive:'#58c8ec',emissiveIntensity:.35}),-.3,YH+.01,s*(B-.02),0,P);for(let i=0;i<6;i++)bx(.015,.27,.04,WHITE,-.75+i*.18,YH+.01,s*(B-.015),0,P)}
 // cabin towers: port and starboard, open in the middle and at the stern
 const top=Y1+ND*DH,XF=4.25;for(const s of[1,-1])bx(XF-(-6.95),top-Y1,.5,GL,(XF-6.95)/2,Y1,s*(B-.32),0,P);bx(XF+.6,top-Y1,1,'#f3efe8',(XF-.6)/2+.0+1.45,Y1,0,0,P).scale.x=.42;bx(3.1,top-Y1,1,'#f3efe8',-3.75,Y1,0,0,P);bx(12,.05,1.7,'#8d9aa8',-1.2,Y1-.02,0,0,P);
 {const D=[],V=[],R=[],n=92,w=(XF+6.95)/n;for(let j=0;j<=ND;j++)for(const s of[1,-1])D.push([(XF-6.95)/2,Y1+j*DH,s*(B-.04)]);for(let j=0;j<ND;j++)for(const s of[1,-1])for(let i=0;i<=n;i++){V.push([-6.95+i*w,Y1+(j+.5)*DH,s*(B-.045)]);if(i<n&&rn()<.42)R.push([-6.95+(i+.5)*w,Y1+(j+.45)*DH,s*(B-.066),0,1,1,1,pick(['#ffd88a','#f7efe0','#8fc4dd','#ffd88a'])])}inst(new T.BoxGeometry(XF+6.95,.022,.085),WHITE,D,P);inst(new T.BoxGeometry(.016,DH,.075),WHITE,V,P);inst(new T.BoxGeometry(w*.7,DH*.6,.01),new T.MeshStandardMaterial({color:'#fff'}),R,P);
  const rl=[];for(let j=0;j<ND;j++)for(const s of[1,-1])rl.push([(XF-6.95)/2,Y1+j*DH+.028,s*(B+.004)]);const q=inst(new T.BoxGeometry(XF+6.95,.032,.006),m('#9fd3e8',{transparent:true,opacity:.6,roughness:.1}),rl,P);q.castShadow=false;
  // stern ends of the towers
  const E=[],F=[];for(let j=0;j<=ND;j++)for(const s of[1,-1])E.push([-7.0,Y1+j*DH,s*(B-.38)]);inst(new T.BoxGeometry(.18,.026,.6),WHITE,E,P)}
 // rounded front with window bands, bridge and wings
 for(let j=0;j<ND-1;j++){slab(planShape(XF-.1,5.35-j*.018,B-.06,1),DH*.52,j%1?WHITE:WHITE,Y1+j*DH,P);slab(planShape(XF-.1,5.32-j*.018,B-.085,1),DH*.48,j==7?'#0d2238':GL,Y1+(j+.52)*DH,P)}slab(planShape(YH,5.42,B-.05,1),.29,WHITE,YH,P);
 {const y=Y1+7*DH;bx(.42,.12,2.62,WHITE,4.75,y,0,.03,P);bx(.44,.07,2.64,'#0d2238',4.75,y+.045,0,.02,P);bx(.44,.03,2.66,WHITE,4.75,y+.12,0,.01,P)}
 // AquaDome: tall glass shell across the front, in white ribs
 const yd=Y1+(ND-1)*DH;slab(planShape(3.1,5.22,B+.02,1.05),.07,WHITE,yd,P);{const G=grp(4.02,yd+.07,0,P);G.scale.set(1.12,.86,.96);const g=add(new T.SphereGeometry(1,48,24,0,7,0,1.5708),new T.MeshPhysicalMaterial({color:'#7fcfe6',transparent:true,opacity:.55,roughness:.06,envMapIntensity:1.1,side:2}),0,0,0,G);g.castShadow=false;const rb=m(WHITE);for(let i=0;i<9;i++){const t=add(new T.TorusGeometry(1.004,.013,8,60,Math.PI),rb,0,0,0,G);t.rotation.y=i*Math.PI/9}for(const a of[.28,.58,.9,1.2]){const t=add(new T.TorusGeometry(1.004*Math.cos(a),.011,8,70),rb,0,1.004*Math.sin(a),0,G);t.rotation.x=Math.PI/2}
  cy(.42,.04,'#1f7fd0',.1,.01,0,G);const cap=add(new T.SphereGeometry(1.012,40,12,0,7,0,.36),WHITE,0,0,0,G)}
 // top deck
 const yt=top;const D=bx(8.7,.045,1.96,DECK,-1.35+.05,yt,0,.02,P);bx(8.72,.05,.02,'#a9d8ea',-1.3,yt+.05,.99,0,P);bx(8.72,.05,.02,'#a9d8ea',-1.3,yt+.05,-.99,0,P);const y=yt+.045;
 // Central Park: green opening
 bx(1.5,.012,.5,'#2d7d4a',.1,y,0,0,P);for(let i=0;i<26;i++)sp(.05+rn()*.045,pick(['#2fae6d','#3b9b58','#4fc27e']),-.6+rn()*1.4,y+.03,-.2+rn()*.4,P);for(const s of[1,-1])bx(1.56,.05,.03,WHITE,.1,y,s*.27,0,P);
 // pools
 const W=m('#19bfe0',{roughness:.08,envMapIntensity:.8});const pool=(x,z,w,d,r=.08)=>{bx(w+.07,.045,d+.07,WHITE,x,y,z,r,P);bx(w,.05,d,W,x,y+.003,z,r*.8,P)};pool(2.35,.52,.95,.5);pool(2.35,-.52,.95,.5);pool(1.35,.66,.5,.36);pool(1.35,-.66,.5,.36);pool(-1.25,.62,.62,.34);
 {const L=[],U=[];for(let i=0;i<150;i++){const x=-1.6+rn()*4.6,s=rn()<.5?1:-1,z=s*(.36+rn()*.56);if(Math.abs(x-2.35)<.55&&Math.abs(z)<.82)continue;L.push([x,y+.018,z,rn()*.3,1,1,1,pick([WHITE,'#3aa7d8',WHITE,YEL])]);if(rn()<.2)U.push([x,y+.13,z,0,1,1,1,pick([WHITE,CORAL,YEL,TEAL])])}inst(new T.BoxGeometry(.1,.02,.04),new T.MeshStandardMaterial({color:'#fff'}),L,P);inst(new T.ConeGeometry(.075,.04,14),new T.MeshStandardMaterial({color:'#fff'}),U,P);for(let i=0;i<60;i++)man(-1.7+rn()*4.7,y+.01,(rn()<.5?1:-1)*(.3+rn()*.6),.085,P)}
 // funnels
 for(const s of[1,-1]){const G=grp(-2.05,y,s*.42,P);const f=bx(.52,.62,.3,NAVY,0,0,0,.08,G);f.rotation.z=.12;bx(.55,.07,.33,WHITE,-.03,.4,0,.03,G).rotation.z=.12;for(let i=0;i<3;i++)cy(.045,.2,'#c9d3dc',-.2+i*.14,.6,0,G)}
 bx(.35,.32,.95,WHITE,-1.72,y,0,.04,P);cy(.018,.7,WHITE,-1.72,y+.3,0,P);sp(.09,WHITE,-1.72,y+.42,.3,P);sp(.09,WHITE,-1.72,y+.42,-.3,P);bx(.03,.03,.36,WHITE,-1.72,y+.8,0,0,P);
 // Thrill Island water slides
 bx(.24,.95,.24,WHITE,-3.35,y,0,.02,P);bx(.42,.04,.42,'#8d5cf0',-3.35,y+.95,0,.02,P);for(const[a,b]of[[.1,.1],[.1,-.1],[-.1,.1],[-.1,-.1]])cy(.012,.3,INK,-3.35+a,y+.97,b,P);add(new T.ConeGeometry(.33,.18,4),CORAL,-3.35,y+1.33,0,P).rotation.y=Math.PI/4;
 [['#ffc531',.3,0,1],['#ff5d6c',.42,1.6,1],['#19b5b0',.52,3.1,-1],['#8d5cf0',.6,4.5,1],['#ff8a2b',.36,5.4,-1],['#2f7de1',.48,.8,-1]].forEach(([c,r,o,d],n)=>{const p=[];for(let i=0;i<=34;i++){const t=i/34,a=o+d*t*(8+n*.7);p.push([-3.35+Math.cos(a)*r*(1+.25*t)-(n%3-1)*.45*t,y+.93-t*.86,Math.sin(a)*r*.95])}tube(p,.042,c,P,.5)});pool(-3.35,.72,.9,.2,.05);
 // sports court, mini golf, climbing wall
 bx(.95,.02,.62,'#2f7de1',-4.95,y,-.4,.01,P);bx(.6,.022,.4,'#ff8a5c',-4.95,y,-.4,.01,P);bx(.95,.015,.55,'#4fb866',-4.95,y,.45,.01,P);for(let i=0;i<5;i++){cy(.006,.16,WHITE,-5.3+i*.17,y,.3+(i%2)*.3,P);bx(.05,.03,.005,CORAL,-5.27+i*.17,y+.13,.3+(i%2)*.3,0,P)}
 for(const s of[1,-1])bx(1.35,.045,.56,DECK,-6.3,yt,s*(B-.33),.02,P);
 // stern: open U with the family pool deck and a pool on the end
 bx(1.7,.05,1,'#f0c78e',-6.25,Y1+.02,0,0,P);bx(.6,.06,.5,W,-6.45,Y1+.05,0,.04,P);for(let j=0;j<5;j++)bx(.32,.03,.95,WHITE,-5.42-j*.06,Y1+.3+j*DH*1.6,0,0,P);
 return{top}}
