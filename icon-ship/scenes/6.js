import{T,S,stage,add,bx,cy,sp,html,tag,grp,rn,m,tex,plane,WHITE,YEL,CORAL,INK}from'../lib.js';import{icon}from'../film/icon.js';import{seaChart,U}from'./sea.js';
document.body.style.background='#04315a';
const st=stage(6.15,[0,.9,0],45,35.264,-.55);const G=grp();icon(G);seaChart();
// compass rose printed on the sea, turning slowly
const rose=plane(4.6,4.6,tex(1024,1024,g=>{g.translate(512,512);g.strokeStyle=g.fillStyle='#dff8ff';g.lineWidth=5;for(const r of[490,440,250]){g.beginPath();g.arc(0,0,r,0,7);g.stroke()}for(let i=0;i<72;i++){g.save();g.rotate(i*Math.PI/36);g.fillRect(-2,-490,4,i%6?22:50);g.restore()}for(let i=0;i<8;i++){g.save();g.rotate(i*Math.PI/4);const l=i%2?250:430;g.beginPath();g.moveTo(0,-l);g.lineTo(46,-60);g.lineTo(0,0);g.closePath();g.fill();g.beginPath();g.moveTo(0,-l);g.lineTo(-46,-60);g.lineTo(0,0);g.closePath();g.stroke();g.restore()}}),-1.2,.012,7.1,{opacity:.3,depthWrite:false});rose.rotation.x=-Math.PI/2;
// small sailing boats for scale
const boat=(x,z,c)=>{const g=grp(x,0,z);const h=sp(.1,WHITE,0,.02,0,g);h.scale.set(1.7,.6,.7);cy(.006,.42,INK,0,.05,0,g);const s=new T.Shape();s.moveTo(0,0);s.lineTo(.2,0);s.lineTo(0,.36);const q=add(new T.ShapeGeometry(s),m(c,{side:2}),-.01,.1,0,g);const k=new T.Shape();k.moveTo(0,0);k.lineTo(-.14,0);k.lineTo(0,.28);add(new T.ShapeGeometry(k),m(WHITE,{side:2}),-.02,.1,0,g);return g};const bt=[boat(3.4,5.6,CORAL),boat(-7.6,2.8,YEL),boat(4.6,-6.2,YEL)];
// dolphins
const dol=[0,1,2].map(i=>{const g=grp();const b=sp(.1,m('#5f8fb0'),0,0,0,g);b.scale.set(2,.62,.62);const f=add(new T.ConeGeometry(.035,.1,4),m('#4c7a9b'),0,.08,0,g);const t=add(new T.ConeGeometry(.07,.12,4),m('#4c7a9b'),-.22,0,0,g);t.rotation.z=-1.57;t.scale.z=1.6;t.scale.x=.4;return g});
// clouds between camera and sea, at the edges only
const ct=tex(512,512,(g,W)=>{for(let i=0;i<46;i++){const a=rn()*7,r=rn()*130,x=W/2+Math.cos(a)*r*1.25,y=W/2+Math.sin(a)*r*.6,q=40+rn()*62;const d=g.createRadialGradient(x,y,0,x,y,q);d.addColorStop(0,'#ffffff4a');d.addColorStop(1,'#ffffff00');g.fillStyle=d;g.fillRect(0,0,W,W)}});
const cl=[[-9.4,5,9,3.4],[8.4,6,-5.4,4],[1.2,5,-12.2,4.6],[4.6,5,12.5,4]].map(([x,y,z,s])=>{const q=new T.Sprite(new T.SpriteMaterial({map:ct,transparent:true,opacity:.85,depthTest:false}));q.position.set(x,y,z);q.scale.set(s*1.5,s,1);S.add(q);return[q,x,z]});
html(`<h1 style="color:#fff;top:205px;text-shadow:0 4px 0 #04253f55">WHY DOESN’T IT<br><span style="color:#ffc531">FALL OVER?</span></h1>`);
tag(st,[3.75,2.75,0],835,640,'363-ton glass dome');tag(st,[-4.35,2.8,0],215,520,'Water slides','y');tag(st,[-5,1.6,1],160,1010,'20 decks');tag(st,[1.2,.3,.98],300,1290,'365 metres long<small>about 1,200 ft</small>');tag(st,[7,.02,.3],850,1385,'Only 30 ft underwater<small style="opacity:1">9.25 metres</small>','c');
html(`<div class=cap>Twenty decks <b>tall.</b></div><div class=src style="color:#fff">Icon of the Seas, simplified 3D model</div>`);
document.querySelectorAll('#ln path').forEach(p=>p.setAttribute('stroke','#fff'));
export function frame(t){U.t.value=t+20;G.position.y=Math.sin(t*.8)*.018;G.rotation.x=Math.sin(t*.6)*.006;rose.rotation.z=t*.03;bt.forEach((b,i)=>{b.position.x+=0;b.rotation.x=Math.sin(t*1.3+i)*.07;b.position.y=Math.sin(t*1.1+i*2)*.02;b.position.x=[3.4,-7.6,4.6][i]-t*.09});
 dol.forEach((g,i)=>{const p=((t*.33+i*.17+.2)%1.0),a=p*Math.PI*1.0;g.visible=p<.62;const q=p/.62;g.position.set(2.2+q*1.3-i*.35,Math.sin(q*Math.PI)*.42-.07,3.3+i*.38);g.rotation.z=Math.cos(q*Math.PI)*.8});
 cl.forEach(([q,x,z],i)=>{q.position.x=x+t*.05;q.position.z=z-t*.05});st.R.render(S,st.cam)}
frame(+new URLSearchParams(location.search).get('t')||0);
