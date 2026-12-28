import{T,S,rn,pick,m,add,bx,cy,sp,tube,grp,tex,plane,man,INK,CORAL,YEL,TEAL,BLUE,SEA,WHITE,PINK,CREAM,STEEL}from'../lib.js';
export const B=1.75,Y0=-1.35,YH=1.65,XS=-6.3,CX0=-5.5,CX1=2.7;
const stem=y=>5.9+(y-Y0)*.28,half=(x,y)=>{const e=stem(y),x0=2.4,f=x<=x0?1:Math.pow(Math.max(0,1-Math.pow((x-x0)/(e-x0),2.3)),.75);const r=.45,d=y<Y0+r?Math.sqrt(Math.max(0,1-Math.pow((Y0+r-y)/r,2))):1;return B*f*(.35+.65*d)*(x<-5.6?1-(-5.6-x)*.12:1)};
function side(sg,x0,x1,n=90,mm=40){const p=[],c=[],id=[],w=new T.Color(WHITE),t=new T.Color('#17a7b8'),r=new T.Color('#e4553a');for(let j=0;j<=mm;j++){const y=Y0+(YH-Y0)*j/mm;for(let i=0;i<=n;i++){const xe=x1==null?stem(y):x1,x=x0+(xe-x0)*i/n;p.push(x,y,sg*half(x,y));const wav=.55+.28*Math.sin(x*.62+1);const q=y<.06?r:y<wav?t:w;c.push(q.r,q.g,q.b)}}
 for(let j=0;j<mm;j++)for(let i=0;i<n;i++){const a=j*(n+1)+i,b=a+1,d=a+n+1,e=d+1;id.push(a,b,e,a,e,d)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('color',new T.Float32BufferAttribute(c,3));g.setIndex(id);g.computeVertexNormals();return g}
const cabTex=(w,h)=>tex(w*170,h*170,(g,W,H)=>{g.fillStyle='#fff';g.fillRect(0,0,W,H);const dh=.3*170,cw=.3*170;for(let y=0;y<H-8;y+=dh)for(let x=0;x<W-8;x+=cw){g.fillStyle=pick(['#1d5f86','#247299','#184f73','#2b7fa6','#ffd27a','#1d5f86']);g.fillRect(x+6,y+9,cw-12,dh-20);g.fillStyle='#bfe6ef';g.fillRect(x+6,y+dh-20,cw-12,8)}});
export function ship(cut=true,P=S){const hm=new T.MeshStandardMaterial({vertexColors:true,side:2,roughness:.35,envMapIntensity:.6});
 add(side(-1,XS,null),hm,0,0,0,P);if(cut){add(side(1,CX1,null),hm,0,0,0,P);add(side(1,XS,CX0,10),hm,0,0,0,P)}else add(side(1,XS,null),hm,0,0,0,P);
 bx(.06,YH-Y0-.4,B*1.84,WHITE,XS,Y0+.4,0,0,P);
 // foredeck
 {const sh=new T.Shape();sh.moveTo(CX1-.3,-B);for(let i=0;i<=40;i++){const x=CX1-.3+(stem(YH)-CX1+.3)*i/40;sh.lineTo(x,-half(x,YH))}for(let i=40;i>=0;i--){const x=CX1-.3+(stem(YH)-CX1+.3)*i/40;sh.lineTo(x,half(x,YH))}const f=add(new T.ExtrudeGeometry(sh,{depth:.06,bevelEnabled:false}),'#e9d3ae',0,YH-.02,0,P);f.rotation.x=-Math.PI/2;
  cy(.55,.05,'#2f9e6e',5.35,YH+.04,0,P);plane(.7,.7,tex(128,128,g=>{g.strokeStyle='#fff';g.lineWidth=9;g.beginPath();g.arc(64,64,50,0,7);g.stroke();g.fillStyle='#fff';g.font='700 76px B';g.textAlign='center';g.fillText('H',64,91)}),5.35,YH+.1,0,{},P).rotation.set(-Math.PI/2,0,Math.PI/4)}
 // superstructure: stern block, far wall, bow block
 const top=4.35,H=top-YH;const block=(x0,x1,z0,z1,h=H)=>{const w=x1-x0,d=z1-z0;const b=bx(w,h,d,WHITE,(x0+x1)/2,YH,(z0+z1)/2,0,P);plane(w,h,cabTex(w,h),(x0+x1)/2,YH+h/2,z1+.012,{},P);const q=plane(d,h,cabTex(d,h),x1+.012,YH+h/2,(z0+z1)/2,{},P);q.rotation.y=Math.PI/2};
 block(CX1,3.9,-B,B);block(XS+.1,CX0,-B,B);bx(CX1-CX0,H,.1,WHITE,(CX0+CX1)/2,YH,-B,0,P);
 bx(.5,.42,B*1.7,INK,3.95,3.5,0,.1,P);bx(.7,.12,B*2+1,WHITE,3.75,3.42,0,.05,P); // bridge
 // glass dome
 const gl=new T.MeshPhysicalMaterial({color:'#9fe8f5',transparent:true,opacity:.42,roughness:.08,metalness:.1,envMapIntensity:1.6,side:2});const dm=add(new T.SphereGeometry(1.42,40,20,0,7,0,1.57),gl,2.95,top+.02,0,P);dm.scale.set(.92,.95,1.12);dm.castShadow=false;
 const rib=m(WHITE);for(let i=0;i<8;i++){const t=add(new T.TorusGeometry(1.43,.022,8,50,Math.PI),rib,2.95,top+.02,0,P);t.scale.set(1,.95,1);t.rotation.y=i*Math.PI/8}[.45,.9].forEach(a=>{const t=add(new T.TorusGeometry(1.43*Math.cos(a),.02,8,60),rib,2.95,top+1.36*Math.sin(a),0,P);t.rotation.x=Math.PI/2});cy(.75,.06,BLUE,2.95,top+.03,0,P);for(let i=0;i<7;i++)man(2.95+Math.cos(i)*1,top+.03,Math.sin(i)*1,.26,P);
 // top deck
 const dk=.08;bx(CX1-XS-.1,dk,B*2+.1,'#e9d3ae',(CX1+XS+.1)/2,top,0,0,P);bx(CX1-XS-.1,.16,.03,'#bfe6ef',(CX1+XS+.1)/2,top+dk,B+.03,0,P);const ty=top+dk;
 [[.7,.5,1.1,.85],[-.75,-.55,1,.8],[-.9,.95,1.1,.6]].forEach(([x,z,w,d])=>{bx(w+.14,.05,d+.14,WHITE,x,ty,z,.02,P);bx(w,.06,d,m('#22c3e6',{roughness:.1}),x,ty+.01,z,.02,P)});
 for(let i=0;i<34;i++){const x=-2+rn()*3.6,z=-1.5+rn()*3;if(rn()<.45){cy(.012,.28,WHITE,x,ty,z,P);add(new T.ConeGeometry(.17,.1,14),pick([CORAL,YEL,WHITE,TEAL]),x,ty+.3,z,P)}else man(x,ty+.04,z,.24,P)}
 // slides
 [[CORAL,0],[YEL,.5],[TEAL,1],['#8d5cf0',1.5]].forEach(([c,o],n)=>{const pts=[];for(let i=0;i<=26;i++){const a=i*.62+o*2;pts.push([-3.9+Math.cos(a)*(.45+n*.13)+i*.012,ty+1.75-i*.062,-.1+Math.sin(a)*(.5+n*.16)])}tube(pts,.075,c,P,.5)});bx(.34,1.8,.34,WHITE,-3.9,ty,-.1,.03,P);bx(.7,.08,.7,INK,-3.9,ty+1.8,-.1,.03,P);cy(.02,.5,INK,-3.9,ty+1.88,-.1,P);
 [-5.2,-5.7].forEach(x=>{const f=bx(.36,.95,.7,TEAL,x,ty,0,.1,P);bx(.38,.16,.72,WHITE,x,ty+.62,0,.04,P);f.castShadow=true});
 if(cut)inside(P);return{top}}
function inside(P){const zf=B-.04,zb=-.15,d=zf-zb,zc=(zf+zb)/2,W=CX1-CX0,xc=(CX0+CX1)/2;
 const room=(x0,x1,y,h,wall,fl='#e8dcc8',zb=-.15)=>{const d=zf-zb,zc=(zf+zb)/2;bx(x1-x0,.035,d,fl,(x0+x1)/2,y,zc,0,P);bx(x1-x0,h,.03,wall,(x0+x1)/2,y,zb,0,P);bx(.035,h,d,'#f6f1ea',x0,y,zc,0,P)};
 bx(W,.09,d+.02,CORAL,xc,Y0-.03,zc,0,P);
 // engines (six in two rooms), fuel tanks, water plant
 const em=(x,z,c)=>{bx(.38,.3,.62,c,x,Y0+.1,z,.04,P);for(let i=0;i<3;i++){cy(.055,.13,STEEL,x-.1,Y0+.4,z-.2+i*.2,P);cy(.055,.13,STEEL,x+.1,Y0+.4,z-.2+i*.2,P)}cy(.05,.5,'#d6dee6',x,Y0+.52,z-.24,P)};
 room(CX0,-3.75,Y0+.05,1.3,'#ffb35c','#5b6b80');room(-3.75,-2,Y0+.05,1.3,'#ffc77d','#5b6b80');[-5.05,-4.55,-4.05,-3.3,-2.8,-2.3].forEach((x,i)=>em(x,1.05,i<3?CORAL:YEL));
 room(-2,.55,Y0+.05,1.3,'#9fd4ea','#5b6b80');[.62,1.22].forEach((z,i)=>{const t=add(new T.CapsuleGeometry(.3,1.6,10,26),m(WHITE,{roughness:.25,metalness:.2}),-.72,Y0+.45+i*0,z,P);t.rotation.z=Math.PI/2;[-.55,0,.55].forEach(o=>{const r=add(new T.TorusGeometry(.305,.025,8,30),TEAL,-.72+o,Y0+.45,z,P);r.rotation.y=Math.PI/2})});
 room(.55,CX1,Y0+.05,1.3,'#bdeff0','#5b6b80');for(let j=0;j<4;j++)for(let i=0;i<2;i++){const t=add(new T.CylinderGeometry(.085,.085,1.25,18),m(j%2?BLUE:'#5fc9ee',{roughness:.25}),1.4,Y0+.3+j*.21,.85+i*.4,P);t.rotation.z=Math.PI/2}cy(.24,.95,'#22a9dc',2.35,Y0+.08,1.1,P);man(.8,Y0+.09,1.4,.33,P,YEL,YEL);man(-3.55,Y0+.09,1.45,.33,P,WHITE,CORAL);man(-1.85,Y0+.09,1.45,.33,P,WHITE,YEL);
 // crew road
 room(CX0,CX1,0,.4,'#c9d5e2','#8494a8');for(let i=0;i<15;i++){const x=CX0+.3+i*.54;rn()<.65?man(x,.035,1.3,.27,P,WHITE):bx(.2,.17,.26,pick([CORAL,YEL,TEAL,BLUE]),x,.035,1.3,.02,P)}
 // promenade with pearl
 bx(W,.05,d,'#f0c9a0',xc,.4,zc,0,P);bx(W,1.25,.03,'#ff9f80',xc,.4,.72,0,P);const pr=sp(.5,new T.MeshPhysicalMaterial({color:'#ffe9f2',roughness:.18,metalness:.25,iridescence:1,envMapIntensity:1.5}),-1.35,.96,1.24,P);
 for(let i=0;i<13;i++){const x=CX0+.35+i*.63;if(Math.abs(x+1.35)<.75)continue;const c=pick([CORAL,TEAL,YEL,BLUE,'#8d5cf0']);bx(.5,.62,.3,'#fff7ec',x,.45,.82,.02,P);bx(.38,.3,.02,'#ffd35c',x,.52,.98,0,P);const a=bx(.52,.05,.24,c,x,.93,1.08,.01,P);a.rotation.x=.35;man(x+.1,.45,1.3+rn()*.3,.3,P);if(rn()<.6)man(x-.17,.45,1.3+rn()*.3,.3,P);if(i%3==1){cy(.02,.3,'#7a4b28',x+.3,.45,1.45,P);sp(.13,'#2fae6d',x+.3,.84,1.45,P)}}
 // cabins and central park
 const n=9,dh=(4.35-YH)/n,cw=(CX1-CX0)/20;const wl=['#ffab8a','#7fd6d6','#ffd469','#9db9ff','#ffa3ba','#a5dd9b'];for(let j=0;j<n;j++){const y=YH+j*dh;for(let i=0;i<20;i++){const x0=CX0+i*cw,x=x0+cw/2;if(j>=2&&j<5&&i>=8&&i<15)continue;room(x0,x0+cw,y,dh,pick(wl),'#e8dcc8',1.32);bx(.2,.07,.22,WHITE,x-.06,y+.03,1.5,.02,P);bx(.12,.075,.225,pick([CORAL,TEAL,BLUE,YEL,PINK]),x-.02,y+.034,1.5,.02,P);if(rn()<.4)man(x+.13,y+.035,1.6,.2,P);if(rn()<.45)bx(.1,.09,.02,pick([m('#ffe08a',{emissive:'#ffb52e',emissiveIntensity:.6}),m('#8fd8ef'),m('#e86a50')]),x+.02,y+.16,1.345,0,P)}}
 {const x0=CX0+8*cw,x1=CX0+15*cw,y=YH+2*dh;room(x0,x1,y,3*dh,'#8fdcf2','#4bb05f',.6);bx(.035,3*dh,d,'#f6f1ea',x1,y,zc,0,P);for(let i=0;i<9;i++){const x=x0+.25+i*.3,z=.8+rn()*.6;cy(.025,.25,'#7a4b28',x,y,z,P);sp(.13+rn()*.07,pick(['#2fae6d','#3fc47f','#1f9158']),x,y+.38,z,P);if(i%2)man(x+.12,y+.035,1.45,.22,P)}}
 bx(.05,4.35-Y0,d,CORAL,CX1,Y0,zc,0,P);bx(.05,4.35-Y0,d,CORAL,CX0,Y0,zc,0,P);bx(W,.05,.05,CORAL,xc,4.33,B,0,P)}
export function sea(x0,x1,z0,z1,dep){const w=x1-x0,d=z1-z0;const t=tex(1024,1024,(g,W,H)=>{g.fillStyle='#1295b5';g.fillRect(0,0,W,H);for(let i=0;i<420;i++){g.strokeStyle=pick(['#ffffff44','#7fe3ee66','#0c86a455']);g.lineWidth=3+rn()*4;const x=rn()*W,y=rn()*H,l=20+rn()*50;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+l/2,y-9,x+l,y);g.stroke()}});
 const s=plane(w,d,t,(x0+x1)/2,0,(z0+z1)/2,{opacity:.93,roughness:.25});s.rotation.x=-Math.PI/2;
 const ft=tex(64,512,(g,W,H)=>{const q=g.createLinearGradient(0,0,0,H);q.addColorStop(0,'#2cc4d8');q.addColorStop(1,'#0a5a86');g.fillStyle=q;g.fillRect(0,0,W,H)});return{ft,face(sh){const g=new T.ShapeGeometry(sh,40);const u=g.attributes.uv,p=g.attributes.position;for(let i=0;i<p.count;i++)u.setXY(i,.5,1+p.getY(i)/dep);return g},half}}
