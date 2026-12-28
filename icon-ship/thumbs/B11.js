// B11: the Opera House alone in the middle of a bright blue harbour, with the bridge behind.
import{T,R,world,camera,full,g,add,bx,cy,sp,grp,tex,plane,m}from'./kit.js';import{layer}from'./ink.js';import{man,rn,pick,tube}from'../lib.js';import*as P from'./props.js';import{SAIL,sail,podium,bridge,ribs,place}from'./opera.js';
const sun=new T.Vector3(.35,.75,.95);const W=world({top:'#fff',mid:'#fff',low:'#fff',cloud:0,sun,sunl:'#fffaf0',key:2.7,tg:[4,0,0],hemi:1.0,hs:'#f2f9ff',hg:'#5f86b8',sh:13});W.sky.visible=false;W.s.environment=null;
const cam=camera(70,[12.7,1.75,4.9],[3.1,1.05,.25],0,-10,-55);cam.near=.2;cam.far=700;cam.updateProjectionMatrix();P.setCam(cam);const{at,MID,FG,FAR,F,G}=P;
// hero: every sail from the film's true sphere model, mirrored to match the real building
const n0=W.s.children.length;podium();SAIL.forEach(q=>sail(q));const S=grp(4.3,0,1.1);W.s.children.slice(n0,-1).forEach(k=>S.add(k));S.scale.set(-.82,.82,.82);S.rotation.y=1.62;
for(let i=0;i<150;i++){const e=i%3;const p=man(...(e==0?[-2.5+rn()*4.9,.45,2.75+rn()*.3]:e==1?[2.35+rn()*.2,.45,-2.2+rn()*5]:[-2.6+rn()*5,.45,2.1+rn()*.9]),.085,S)}
bx(6.3,.1,6.9,'#e6d3bd',-.1,-.02,.25,.05,S);for(let i=0;i<70;i++)man(...(i%2?[-3.1+rn()*6,.08,3.4+rn()*.2]:[2.75+rn()*.25,.08,-3+rn()*6.4]),.085,S);
for(let i=0;i<11;i++){bx(.34,.13,.03,'#4a2f33',-2.5+i*.48,.2,3.19,.01,S);bx(.03,.13,.34,'#4a2f33',2.54,.2,-2.2+i*.48,.01,S)}
// far: skyline and the harbour bridge
P.skyline(30);{const b=bridge();FAR.push(b);b.position.set(-8.6,-.25,-6.6);b.rotation.y=1.2;b.scale.setScalar(1.9)}
P.gulls(17);MID.forEach(q=>P.flash(q));
// green and cream harbour ferry with its wake, and a few sailing boats
const ferry=(x,z,ry,s)=>{const q=grp(x,0,z);MID.push(q);q.scale.setScalar(s);q.rotation.y=ry;const h=add(new T.CapsuleGeometry(.2,1.1,8,24),'#1f7a4d',0,.03,0,q);h.rotation.z=1.571;h.scale.set(.7,1,1.1);bx(1.25,.05,.4,'#ffd23f',0,.12,0,.02,q);bx(1.1,.17,.36,'#fff1cf',0,.17,0,.03,q);bx(1.14,.03,.4,'#1f7a4d',0,.34,0,.01,q);bx(.85,.15,.32,'#fff1cf',0,.37,0,.03,q);bx(.9,.03,.36,'#1f7a4d',0,.52,0,.01,q);for(let i=0;i<8;i++){bx(.085,.08,.375,'#28305a',-.45+i*.13,.22,0,.005,q);if(i<6)bx(.085,.07,.335,'#28305a',-.32+i*.13,.41,0,.005,q)}for(const e of[-.34,.34])bx(.16,.11,.18,'#fff1cf',e,.55,0,.02,q);cy(.05,.2,'#ffd23f',0,.55,0,q);cy(.052,.04,'#1c1030',0,.72,0,q);for(let i=0;i<170;i++){const u=rn(),k=rn()<.5?1:-1;const f=sp((.012+rn()*.026)*(1.25-u*.6),'#f7fdff',.72-u*1.75,.0,k*(.215+u*.2+rn()*.035),q);f.scale.y=.6}};ferry(8.95,4.02,.45,.6);
const yacht=(x,z,s,c,ry)=>{const q=grp(x,.02,z);MID.push(q);q.scale.setScalar(s);q.rotation.y=ry;const h=sp(.2,'#ffffff',0,0,0,q);h.scale.set(1.9,.55,.7);bx(.3,.05,.13,'#c98a50',-.06,.08,0,.01,q);cy(.01,1.0,'#1c1030',0,.05,0,q);const t=(p,k)=>{const z=new T.Shape();z.moveTo(0,0);z.lineTo(p,0);z.quadraticCurveTo(p*.5,Math.abs(p)*.9,0,Math.abs(p)*1.85);add(new T.ShapeGeometry(z),m(k,{side:2}),Math.sign(p)*.02,.16,0,q)};t(.45,c);t(-.3,'#ffffff')};yacht(9.6,2.3,.72,'#ffffff',.45);yacht(9.1,1.45,.55,'#ffd23f',.2);
const sea=P.ocean(['vec3(.004,.10,.30)','vec3(.008,.18,.46)','vec3(.02,.34,.66)','vec3(.32,.74,.90)','vec3(.45,.84,.95)','vec3(.95,1.,1.)','vec3(.42,.74,.90)'],'length(max(abs(w.xz-vec2(4.45,1.1))-vec2(2.61,2.48),0.))','.2');sea.scale.setScalar(5);
// ---------- picture, back to front
const HZ=P.horizon();P.sky([[0,'#0f5fc4'],[.4,'#2f97ea'],[.78,'#8ed3f7'],[1,'#fff3d6']]);
g.save();for(const[r,a]of[[330,.22],[235,.35],[150,.8]]){g.globalAlpha=a;g.fillStyle='#fff6cf';g.beginPath();g.arc(880,800,r,0,7);g.fill()}g.restore();
const TP=['#5fa6dc','#a9d6f4','#ffffff','#123a75'],MD=['#7db9e6','#c4e5f8','#ffffff','#1b4a86'];
P.cloud(150,95,640,10,TP,1,3);P.cloud(930,80,620,10,TP,1,5);P.cloud(30,440,430,8,MD,1,21);P.cloud(1050,470,430,8,MD,1,22);
full(layer(W,cam,FAR.slice(0,30),{mono:['#5a93c8','#8fc0e6','#cfe8f8'],ink:'#3a72ab',la:.75,lw:.8,far:30}));P.mist(HZ-330,HZ,'#e9f6fb');
P.cloud(-10,760,380,7,MD,1,31);P.cloud(1090,770,360,7,MD,1,34);
full(layer(W,cam,FAR.slice(30),{mono:['#2c5f98','#5b93c6','#a5cfea'],ink:'#173f73',la:1,lw:1.05,far:26}));P.mist(HZ-150,HZ,'#e9f6fb');
full(layer(W,cam,[sea],{la:0}));P.haze(HZ,'#eaf7fb');
const Q_=new URLSearchParams(location.search).get('v'),K1=Q_=='2'?['#f2fffb','#8ffbea','#3fe8d8','#12b9bd']:['#fff0c2','#ffb648','#ff8f1f','#ff6a14'],E1=Q_=='2'?'#0b4a63':'#9c2c06';P.line('SYDNEY',540,276,960,'Luckiest',K1,E1,'#12204a');P.line('OPERA HOUSE',738,158,985,'Luckiest',K1,E1,'#12204a');
R.clippingPlanes=[new T.Plane(new T.Vector3(0,1,0),.004)];full(layer(W,cam,[S,...MID,...FG],{ink:'#0c1730',lw:1.25,far:9}));R.clippingPlanes=[];
