import{T,S,stage,add,bx,sp,html,tag,grp,rn,m,WHITE,YEL,CORAL}from'../lib.js';import{ship,sea,B,Y0,CX0,CX1}from'./ship.js';
document.body.style.background='linear-gradient(#ff7450,#ffa566 38%,#ffd9a0 70%,#ffe9c9)';
const st=stage(7.35,[.1,1.2,0],45,35.264,.35);ship();const X0=-7.7,X1=7.9,Z0=-3.6,D=4.6;const w=sea(X0,X1,Z0,B,D);
const fm=o=>new T.MeshStandardMaterial({map:w.ft,transparent:true,opacity:o,roughness:.4,side:2});
// front water wall, with the open part of the hull left clear
const sh=new T.Shape();sh.moveTo(X0,0);sh.lineTo(CX0,0);sh.lineTo(CX0,Y0-.04);sh.lineTo(CX1,Y0-.04);sh.lineTo(CX1,0);sh.lineTo(X1,0);sh.lineTo(X1,-D);sh.lineTo(X0,-D);add(w.face(sh),fm(.9),0,0,B+.005).castShadow=false;
const s2=new T.Shape();s2.moveTo(0,0);s2.lineTo(B-Z0,0);s2.lineTo(B-Z0,-D);s2.lineTo(0,-D);const q=add(w.face(s2),fm(1),X1,0,B);q.rotation.y=Math.PI/2;
for(let i=0;i<26;i++)sp(.03+rn()*.05,m('#d8fbff',{transparent:true,opacity:.7}),X0+rn()*15,-.3-rn()*4,B+.03);
[[-6.6,-1.2,YEL],[4.2,-1.75,CORAL],[5.6,-1,YEL],[-2,-2.6,CORAL],[-5.2,-2.7,YEL],[2.2,-3.6,YEL],[-3.6,-3.9,CORAL],[6.9,-3.1,CORAL]].forEach(([x,y,c])=>{const f=sp(.16,c,x,y,B+.08);f.scale.set(1.5,.8,.4);const t=add(new T.ConeGeometry(.12,.18,4),c,x-.28,y,B+.08);t.rotation.z=-Math.PI/2});
st.R.render(S,st.cam);
html(`<h1 style="color:#10243e">WHY DOESN’T IT<br><span style="color:#fff">FALL OVER?</span></h1>`);
const dim=(x,y0,y1)=>{const a=st.px(x,y0,B),b=st.px(x,y1,B);document.querySelector('#ln').insertAdjacentHTML('beforeend',`<path d="M${a[0]-16} ${a[1]-9}l32 18M${b[0]-16} ${b[1]-9}l32 18M${a}L${b}" stroke="#fff" stroke-width="7" fill="none"/>`)};dim(3.35,0,Y0);
tag(st,[CX0-.35,3.9,B],150,535,'20 decks');tag(st,[CX0+.9,-.9,B],180,1290,'Six engines','y');tag(st,[1.7,-.95,B],470,1395,'Makes its own water','y');tag(st,[3.2,5.45,0],860,610,'363-ton dome');
{const[x,y]=st.px(3.35,Y0*.5,B);html(`<div class="l c" style="left:${x+165}px;top:${y+62}px">30 ft deep<small style="opacity:1">9.25 metres</small></div>`)}
html(`<div class=cap>Let’s cut it <b>open.</b></div><div class=src style="color:#10243e;background:#ffffffd9">Icon of the Seas. Simplified model, not to scale.</div>`);