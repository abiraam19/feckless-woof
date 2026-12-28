// D9: what the reel explains. The city above the water, its forest of logs in the mud below, and the flood gates up.
import{T,R,world,camera,full,g,add,bx,cy,sp,grp,tex,plane,m}from'./kit.js';import{layer}from'./ink.js';import{man,rn,pick,tube}from'../lib.js';import*as P from'./props.js';import*as V from'./venice.js';
const sun=new T.Vector3(.35,.75,.95);const W=world({top:'#fff',mid:'#fff',low:'#fff',cloud:0,sun,sunl:'#fff4e0',key:2.7,tg:[4,0,0],hemi:1.0,hs:'#e6fff8',hg:'#3f8a8a',sh:13});W.sky.visible=false;W.s.environment=null;
const cam=camera(70,[11.5,.14,4.35],[2.6,.14,.05],0,-6,-250);cam.near=.2;cam.far=140;cam.updateProjectionMatrix();P.setCam(cam);const{at,face,MID,FG,FAR,F,G}=P;const HZ=1210;
// hero: the film's finished city, lifted so the logs under it show
V.frame(V.times.rest+.4);const K=.36,LV=1.5,S=grp(3.05,-LV*K,.1);S.scale.setScalar(K);S.rotation.y=.27;const drop=new Set([V.wA.q,V.wB.q,V.sA.q,V.sB.q,V.sC.q,...V.mud,V.VS.children[V.VS.children.indexOf(V.mud[3])+1],V.GEO,...V.GT,...V.GN.map(a=>a[0]),...V.SB.map(a=>a[0]),...V.brd.map(a=>a[0]),V.bub,V.spl,V.rain,...V.GL.flatMap(a=>[a[0],a[1]])]);[...V.VS.children].forEach(k=>{if(!k.isLight&&!drop.has(k)&&!(k.isLine))S.add(k)});V.pile.scale.y=1;
// gondolas from the film, now cruising around it
V.GN.forEach(([q],i)=>{const[x,z,ry,s]=[[7.9,2.55,.5,.62],[5.6,3.5,.2,.6],[7.0,-2.6,-.6,.55],[2.6,3.9,.15,.6],[8.3,.4,1.2,.6]][i];q.position.set(x,-.01,z);q.rotation.set(0,ry,0);q.scale.setScalar(s);W.s.add(q);MID.push(q)});
P.gulls();MID.forEach(q=>{if(q.position.y>2)P.flash(q)});
// far: domes and bell towers in the mist
for(let i=0;i<34;i++){const q=F(-26+rn()*20,-24+i*1.25+rn()*.8),h=1.4+rn()*2.8,w=1.5+rn()*1.5;bx(w,h,w,pick(['#dddddd','#bbbbbb','#a5a5a5']),0,0,0,0,q);for(let k=0;k<3;k++)for(let j=0;j<h*1.4;j++)bx(.05,.3,.22,'#666666',w/2,.3+j*.62,(k-1)*w*.3,0,q);const t=i%5;if(t==1){cy(w*.36,.7,'#cccccc',0,h,0,q);const d=sp(w*.42,'#e6e6e6',0,h+.7,0,q);d.scale.y=1.1;cy(.12,.6,'#bbbbbb',0,h+1.1+w*.35,0,q);sp(.13,'#ffffff',0,h+1.8+w*.35,0,q)}else if(t==3){bx(.9,5.2,.9,'#cfcfcf',0,h,0,0,q);bx(1.05,.2,1.05,'#888888',0,h+5.2,0,0,q);bx(.75,.8,.75,'#dddddd',0,h+5.4,0,0,q);const c=add(new T.ConeGeometry(.68,1.7,4),'#8a8a8a',0,h+7.0,0,q);c.rotation.y=.785}else{const c=add(new T.ConeGeometry(w*.75,.7,4),'#999999',0,h+.35,0,q);c.rotation.y=.785}}
for(const[x,z]of[[8.6,1.6],[8.75,1.3],[6.4,3.1]]){const q=grp(x,0,z);MID.push(q);for(let i=0;i<8;i++)cy(.032,.1,i%2?'#ffffff':'#2f6fd8',0,i*.1-.1,0,q);sp(.05,'#ffd23f',0,.75,0,q)}
// the yellow flood gates, raised from the seabed
for(let i=0;i<5;i++){const q=grp(4.4-i*.62,-.55,4.75+i*.12);MID.push(q);q.rotation.set(0,.12,-.0);const t=grp(0,0,0,q);t.rotation.x=.5;bx(.56,1.35,.12,'#ffc51f',0,0,0,.02,t);for(const y of[.25,.75,1.2])bx(.57,.07,.14,'#e39a12',0,y,0,.005,t);for(const x of[-.18,.18])bx(.05,1.3,.15,'#e8a817',x,.02,0,.005,t)}
// new logs sinking into place
for(const[X,Y,r]of[[90,1330,.1],[205,1395,-.08],[985,1345,.06],[905,1430,-.05]]){const q=face(X,Y,5.6,.8,0,0,r,FG);cy(.075,.95,'#c98a50',0,-.45,0,q,.075);add(new T.ConeGeometry(.075,.16,20),'#a8683c',0,-.53,0,q).rotation.x=Math.PI;cy(.06,.012,'#f0c890',0,.5,0,q)}
// ---------- picture, back to front
let q=g.createLinearGradient(0,0,0,HZ);[[0,'#04303f'],[.35,'#0b6a74'],[.7,'#3fb5a8'],[.9,'#b5ead0'],[1,'#ffe9c4']].forEach(([p,k])=>q.addColorStop(p,k));g.fillStyle=q;g.fillRect(0,0,1080,1920);
g.save();g.fillStyle='#fff3c9';g.globalAlpha=.4;g.beginPath();g.arc(560,930,350,0,7);g.fill();g.globalAlpha=.6;g.beginPath();g.arc(560,930,260,0,7);g.fill();g.restore();
const DK=['#04313f','#0a4a58','#14707a','#021a24'],MD=['#0f6470','#2a918f','#6cc9b6','#04303a'],LT=['#58b3a6','#a6e3cf','#f3fff2','#0d4a52'];
P.cloud(180,80,760,11,DK,1,3);P.cloud(880,60,820,11,DK,1,5);P.cloud(560,14,900,12,DK,1,8);P.cloud(60,480,450,8,MD,1,21);P.cloud(1020,500,450,8,MD,1,22);
full(layer(W,cam,FAR,{mono:['#1b6e74','#4fa8a0','#a8e0c8'],ink:'#0a4650',la:.85,lw:.9,far:28}));P.mist(HZ-330,HZ,'#e6f5d8');P.cloud(10,830,400,7,LT,1,31);P.cloud(1080,830,400,7,LT,1,34);
const WV=[['#1a7f86','#0f6470','#4fc0b6','#effffa','#04303a'],['#137078','#0b565f','#38aaa6','#f4fffb','#04242c']];P.ridge(HZ-6,46,300,WV[0],1.2);P.ridge(HZ+16,40,380,WV[1],2.9);
const K1=['#ffd9d0','#ff8478','#ff5257','#ee2f50'];P.line('VENICE',536,268,960,'Abril',K1,'#7a0f2e','#3d0719');P.line('DOESN’T SINK',738,150,985,'Abril',K1,'#7a0f2e','#3d0719');
const WY=HZ+26,I0={ink:'#06222c',lw:1.25,far:10};R.clippingPlanes=[new T.Plane(new T.Vector3(0,1,0),.03)];full(layer(W,cam,[S,...MID],I0));
// below the water: logs, then the mud drawn over them so they stand inside it
const px=p=>{const v=new T.Vector3(...p).project(cam);return[(v.x+1)*540,(1-v.y)*960]},MY=px([6.2,-1.5*K,1.6])[1]+6;
P.below(WY,()=>{P.deep(WY,['#4fd0c4','#1a939a','#05323f']);R.clippingPlanes=[new T.Plane(new T.Vector3(0,-1,0),.08)];full(layer(W,cam,[S,...MID],I0));R.clippingPlanes=[];
 const my=(x,d,a=1)=>MY+d+a*(10*Math.sin(x*.011+d)+5*Math.sin(x*.027+d*2)),band=(d,c,al,ink)=>{g.save();g.globalAlpha=al;g.fillStyle=c;g.beginPath();g.moveTo(-10,1930);for(let x=-10;x<=1090;x+=6)g.lineTo(x,my(x,d));g.lineTo(1090,1930);g.fill();g.restore();g.lineWidth=ink;g.strokeStyle='#2c160f';g.beginPath();for(let x=-10;x<=1090;x+=6)g[x<0?'moveTo':'lineTo'](x,my(x,d));g.stroke()};band(0,'#b98a5c',.5,7);band(118,'#8d5f3c',.38,4);band(255,'#5e3b28',.55,4);band(400,'#3c2419',.92,5);
 for(let i=0;i<90;i++){const x=rn()*1080,y=MY+30+rn()*(1910-MY),r=3+rn()*9;g.fillStyle=pick(['#d9b184','#7a5236','#c49a6a','#55331f']);g.strokeStyle='#2c160f';g.lineWidth=2.5;g.beginPath();g.ellipse(x,y,r*1.3,r,rn()*3,0,7);g.fill();g.stroke()}
 P.fishes(9,40,330,WY+50,MY-20,.7);P.fishes(6,820,1050,WY+50,MY-20,.7);P.bubs(34,30,1050,WY+40,MY)});
P.surface(WY,'#04303a');P.below(WY+30,()=>full(layer(W,cam,FG,{ink:'#1c0f0a',lw:1.3,far:7})));
P.chip('LOGS IN MUD FOR CENTURIES',540,1640,56,'#ff5257','#fff');P.chip('FLOOD GATES',150,1120,40,'#ffc51f');
