import{T,S,stage,add,bx,cy,sp,tube,html,tag,grp,rn,m,man,INK,WHITE,YEL,CORAL,TEAL,BLUE,STEEL}from'../lib.js';
document.body.style.background='linear-gradient(#08a4ab,#35c6c0 45%,#a9ecdd 100%)';
const st=stage(5.7,[0,1.5,0],45,35.264,.2);
bx(9.4,.35,6,'#0b6f86',0,-.75,0,.12);bx(9.1,.4,5.7,'#f2b880',0,-.4,0,.08);
const drop=new T.MeshPhysicalMaterial({color:'#2f8df0',roughness:.08,envMapIntensity:1.2}),salt=m('#ffffff',{roughness:.3}),sea=m('#0c7fae',{transparent:true,opacity:.62,roughness:.1}),glass=o=>m('#d9fbff',{transparent:true,opacity:o,roughness:.05,envMapIntensity:1.4});
const nos=q=>{q.castShadow=false;q.renderOrder=3;return q};const cube=(x,y,z,s=.17)=>{const q=bx(s,s,s,salt,x,y,z,.025);q.rotation.set(rn()*2,rn()*2,0)};
// 1 seawater tank
for(let i=0;i<30;i++){const x=-3.5+(rn()-.5)*1.4,y=.15+rn()*1.7,z=(rn()-.5)*2;rn()<.5?cube(x,y,z,.15):sp(.11,drop,x,y,z)}nos(bx(1.9,2,2.5,sea,-3.5,.02,0));nos(bx(2,2.5,2.6,glass(.2),-3.5,0,0));bx(2.1,.1,2.7,TEAL,-3.5,-.02,0,.03);
// pump
bx(.9,.16,1.1,INK,-1.85,0,0,.04);const pm=cy(.42,.8,CORAL,-1.85,.62-.4,0);pm.rotation.z=Math.PI/2;cy(.1,.5,STEEL,-1.85,.95,0);sp(.13,YEL,-1.85,1.5,0);tube([[-2.6,.5,0],[-2.2,.6,0]],.15,STEEL);tube([[-1.5,.62,0],[-1.2,.85,0],[-1,1.05,0]],.15,STEEL);
// 2 pressure tube cut open with a membrane
const y=1.1;const half=add(new T.CylinderGeometry(.98,.98,3.4,60,1,true,Math.PI*.98,Math.PI*1.02),m('#1d4d7a',{side:2,roughness:.45}),.75,y,0);half.rotation.z=Math.PI/2;
nos(add(new T.CylinderGeometry(.98,.98,3.4,60,1,true),glass(.16),.75,y,0)).rotation.z=Math.PI/2;
for(const x of[-.95,2.45]){const r=add(new T.TorusGeometry(.98,.11,14,60),CORAL,x,y,0);r.rotation.y=Math.PI/2}for(const x of[-.4,1.9])bx(.25,.35,1.6,INK,x,0,0,.05);
const mem=(add(new T.CylinderGeometry(.94,.94,.13,50),m('#ffc531',{}),.85,y,0));mem.rotation.z=Math.PI/2;
for(let a=0;a<40;a++){const r=.82*Math.sqrt((a+.5)/40),t=a*2.4;const h=cy(.036,.02,'#7a4a00',.925,y+r*Math.sin(t)-.01,r*Math.cos(t));h.rotation.z=Math.PI/2}
for(let i=0;i<34;i++){const r=.75*Math.sqrt(rn()),t=rn()*7,x=-.75+rn()*1.35;cube(x,y+r*Math.sin(t)-.08,r*Math.cos(t))}for(let i=0;i<14;i++){const r=.75*Math.sqrt(rn()),t=rn()*7;sp(.13,drop,-.75+rn()*1.35,y+r*Math.sin(t),r*Math.cos(t))}
for(let i=0;i<26;i++){const r=.75*Math.sqrt(rn()),t=rn()*7;sp(.13,drop,1.1+rn()*1.2,y+r*Math.sin(t),r*Math.cos(t))}
// 3 fresh tank filled to 93 percent
tube([[2.5,1.1,0],[2.9,1.1,0]],.17,STEEL);const H=2.8;nos(cy(.86,H*.93,m('#37a5ff',{transparent:true,opacity:.8,roughness:.1}),3.65,.03,0));nos(cy(.95,H,glass(.22),3.65,0,0));cy(1,.1,TEAL,3.65,-.03,0);const tr=add(new T.TorusGeometry(.95,.05,10,50),TEAL,3.65,H,0);tr.rotation.x=Math.PI/2;
// 4 shower
bx(1.5,.08,1.4,'#7fd6d6',3.55,0,2.05,.04);bx(1.5,2.3,.09,'#ffab8a',3.55,.05,1.38);for(let i=0;i<5;i++)for(let j=0;j<7;j++)bx(.26,.28,.03,(i+j)%2?'#ffd2bf':'#fff',2.97+i*.29,.12+j*.31,1.44,.01);
tube([[3.55,.6,1.0],[3.55,2.55,1.0],[3.55,2.55,1.9],[3.55,2.4,2]],.05,STEEL,S);cy(.2,.07,STEEL,3.55,2.25,2);const u=man(3.55,.08,2.05,1.35,S,TEAL);u.rotation.y=.6;for(let i=0;i<26;i++){const q=sp(.035,drop,3.55+(rn()-.5)*.55,.4+rn()*1.8,2+(rn()-.5)*.55);q.scale.y=2.2}
man(-1.7,0,1.9,1,S,CORAL,YEL);man(-2.6,0,2.3,1,S,BLUE,YEL);
st.R.render(S,st.cam);
html(`<h1 style="color:#fff">IT TURNS SEA<br><span style="color:#10243e">INTO SHOWERS</span></h1>`);
tag(st,[-3.5,2.3,0],190,640,'Seawater');tag(st,[.85,2.05,0],560,600,'Membrane','y');tag(st,[-.1,1.4,.75],270,1210,'Salt gets stuck','c');tag(st,[3.65,2.7,0],880,820,'93% of its<br>fresh water','d');
const g=(w0,w,c,n,v)=>`<div style="display:flex;align-items:center;gap:16px;margin-top:10px"><span style="font:600 25px I;width:150px">${n}</span><i style="display:block;height:38px;width:${w0*5}px;background:${c};border-radius:6px"></i><i style="display:block;height:38px;margin-left:-22px;width:${w*5}px;background:repeating-linear-gradient(45deg,${c} 0 9px,#fff0 9px 16px);border-radius:0 8px 8px 0"></i><span style="font:700 42px B">${v}</span></div>`;
html(`<div class=card style="left:130px;width:820px;top:1590px"><div style="font:700 36px B">Pressure, in bar</div>${g(2.3,0,'#ff6b4a','Car tire','2.3')}${g(55,25,'#2f7de1','Seawater filter','55 to 80')}</div>`);
html(`<div class=cap>Water squeezes <b>through.</b></div>`);
