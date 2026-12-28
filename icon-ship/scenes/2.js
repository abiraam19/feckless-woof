import{T,S,stage,add,bx,cy,sp,tube,html,tag,rn,m,man,plane,tex,INK,WHITE,YEL,CORAL,TEAL,BLUE,STEEL}from'../lib.js';
document.body.style.background='linear-gradient(#0e2a52,#17427a 45%,#1f6ea6 100%)';
const st=stage(6.15,[0,1.2,0],45,35.264,.3);
bx(9.4,.35,7.2,'#ff8a5c',0,-.75,0,.12);bx(9.1,.4,6.9,'#33506f',0,-.4,0,.08);
bx(9.1,2.2,.14,'#ff9d6b',0,0,-3.4);bx(.14,2.2,6.9,'#ffc074',-4.5,0,0);for(let i=0;i<8;i++){bx(.09,2.2,.1,'#e5774a',-3.9+i*1.12,0,-3.28);const w=cy(.26,.05,'#9fe3f5',-3.35+i*1.12,1.2,-3.3);w.rotation.x=Math.PI/2}
for(let i=0;i<9;i++)bx(9,.012,.03,'#46678a',0,0,-3+i*.8);
// six engines, block length and bar height follow the rated power (bars start at zero)
const lab=(t,c)=>tex(400,200,(g,w,h)=>{g.fillStyle=c;g.font='700 170px B';g.textAlign='center';g.fillText(t,w/2,160)});
[16.03,16.03,16.03,13.74,13.74,13.74].forEach((p,i)=>{const big=i<3,c=big?CORAL:YEL,x=-3.45+i*1.38,z=-.75,n=big?7:6,L=n*.38;
 bx(1.02,.14,L+.4,INK,x,0,z,.04);bx(.86,.62,L+.1,c,x,.14,z,.08);
 for(let j=0;j<n;j++)for(const s of[-1,1]){const y=cy(.14,.4,'#eef3f7',x+s*.24,.7,z-L/2+.22+j*.38);y.rotation.z=-s*.42;const q=cy(.155,.07,INK,x+s*.32,1.03,z-L/2+.22+j*.38);q.rotation.z=-s*.42}
 const pipe=cy(.1,L,STEEL,x,.98-L/2+.06,z);pipe.rotation.x=Math.PI/2;tube([[x,1.05,z-L/2],[x,1.7,z-L/2-.12],[x,2.75,z-L/2-.12]],.11,STEEL);
 const gz=z+L/2+.42;const G=cy(.4,.55,'#dfe7ee',x,.52-.275,gz);G.rotation.x=Math.PI/2;const gc=cy(.41,.1,TEAL,x,.52-.05,gz+.12);gc.rotation.x=Math.PI/2;
 tube([[x,.4,gz+.25],[x,.07,gz+.55],[x,.07,2.35]],.055,m('#ffe14d',{emissive:'#ffd000',emissiveIntensity:.9}));});
tube([[-4.2,.08,2.4],[0,.08,2.4],[4.55,.08,2.4]],.1,m('#ffe14d',{emissive:'#ffd000',emissiveIntensity:.9}));
// cars
const car=(x,y,z,c,g)=>{bx(.5,.13,.26,c,x,y+.05,z,.05,g);bx(.27,.11,.22,'#cfeefa',x-.02,y+.17,z,.04,g);for(const a of[-.15,.15]){const w=cy(.06,.28,INK,x+a,y-.08,z,g);w.rotation.x=Math.PI/2}};
let nc=0;for(let j=0;j<4;j++)for(let i=0;i<10;i++)for(let k=0;k<4;k++){const g=new T.Group();g.scale.setScalar(.72);g.position.set(-3.9+i*.4,.07+j*.215,2.52+k*.235);S.add(g);car(0,0,0,[CORAL,TEAL,YEL,BLUE,WHITE][(i*3+j*2+k)%5],g);nc++}console.log('cars',nc);
man(4,0,1.55,.85,S,WHITE,YEL);man(1.6,0,2.95,.85,S,CORAL,YEL);
st.R.render(S,st.cam);
html(`<h1 style="color:#fff">SIX ENGINES.<br><span style="color:#ffc531">ONE POWER PLANT.</span></h1>`);
tag(st,[-3.45,.55,1.2],175,760,'3 bigger engines','c');tag(st,[2.07,1.1,-1.2],850,650,'3 smaller engines','y');
tag(st,[4.3,.12,2.4],880,1290,'Electricity out');tag(st,[-1.9,.5,3.3],250,1290,'160 small cars<small>= 1 bigger engine</small>');
// graph
const b=(v,c,n)=>`<div style="display:flex;align-items:center;gap:16px;margin-top:10px"><span style="font:600 25px I;width:118px">${n}</span><i style="display:block;height:38px;width:${v*27}px;background:${c};border-radius:8px"></i><span style="font:700 42px B">${v.toFixed(1)}</span></div>`;
html(`<div class=card style="left:190px;width:700px;top:1590px"><div style="font:700 36px B">Power per engine, in megawatts</div>${b(16.03,'#ff6b4a','3 bigger')}${b(13.74,'#ffc531','3 smaller')}</div>`);
html(`<div class=cap style="background:#fff;color:#10243e">They make <span style="color:#d8401f">electricity.</span></div>`);
