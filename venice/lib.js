import*as T from'three';import{RoundedBoxGeometry as RB}from'three/addons/geometries/RoundedBoxGeometry.js';import{RoomEnvironment}from'three/addons/environments/RoomEnvironment.js';
export{T};export const INK='#10243e',CORAL='#ff6b4a',YEL='#ffc531',TEAL='#19b5b0',BLUE='#2f7de1',SEA='#0f8fb3',WHITE='#ffffff',PINK='#ff9fb0',CREAM='#fff1dc',STEEL='#b9c6d3';
export let S=new T.Scene();export const use=s=>{S=s};
let seed=7;export const rn=()=>(seed=seed*16807%2147483647)/2147483647,pick=a=>a[rn()*a.length|0];
const mc={};export const m=(c,o={})=>{const k=c+JSON.stringify(o);return mc[k]??=new T.MeshStandardMaterial({color:c,roughness:.6,envMapIntensity:.26,...o})};
export const add=(g,mt,x=0,y=0,z=0,p=S)=>{const q=new T.Mesh(g,typeof mt=='string'?m(mt):mt);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;p.add(q);return q};
const gc={};const bg=(w,h,d,r)=>gc[[w,h,d,r]]??=r?new RB(w,h,d,3,Math.min(r,w/2.01,h/2.01,d/2.01)):new T.BoxGeometry(w,h,d);
export const bx=(w,h,d,c,x,y,z,r=0,p=S)=>add(bg(w,h,d,r),c,x,y+h/2,z,p);
export const cy=(r,h,c,x,y,z,p=S,r2=r)=>add(new T.CylinderGeometry(r2,r,h,36),c,x,y+h/2,z,p);
export const sp=(r,c,x,y,z,p=S)=>add(new T.SphereGeometry(r,28,20),c,x,y,z,p);
export const tube=(pts,r,c,p=S,k=.08)=>add(new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(a=>new T.Vector3(...a)),false,'catmullrom',k),160,r,14),c,0,0,0,p);
export const grp=(x=0,y=0,z=0,p=S)=>{const g=new T.Group();g.position.set(x,y,z);p.add(g);return g};
export const tex=(w,h,f)=>{const v=document.createElement('canvas');v.width=w;v.height=h;f(v.getContext('2d'),w,h);const t=new T.CanvasTexture(v);t.colorSpace=T.SRGBColorSpace;t.anisotropy=16;return t};
export const plane=(w,h,t,x,y,z,o={},p=S)=>{const q=add(new T.PlaneGeometry(w,h),new T.MeshStandardMaterial({map:t,transparent:true,roughness:.7,...o}),x,y,z,p);q.castShadow=false;return q};
const SK=['#f3c19b','#c98a5e','#8a5638','#ffd9b8'],HR=['#2b1b12','#6b3f1d','#e0a83a','#171717'],CL=[CORAL,YEL,BLUE,TEAL,WHITE,PINK];
export const man=(x,y,z,s=1,p=S,c=pick(CL),hat)=>{const g=grp(x,y,z,p);g.scale.setScalar(s);g.rotation.y=rn()*1.2-.1;const k=pick(SK);
 bx(.13,.34,.15,INK,-.09,0,0,.04,g);bx(.13,.34,.15,INK,.09,0,0,.04,g);bx(.4,.42,.26,c,0,.32,0,.1,g);bx(.1,.34,.13,c,-.25,.38,0,.05,g).rotation.z=-.2;bx(.1,.34,.13,c,.25,.38,0,.05,g).rotation.z=.2;sp(.19,k,0,.92,0,g);
 const h=add(new T.SphereGeometry(.205,24,14,0,7,0,1.5),hat||pick(HR),0,.95,-.02,g);if(hat)cy(.25,.03,hat,0,.95,.05,g);return g};
export const arrow=(x,y,z,len,r,c,up,p=S)=>{const g=grp(x,y,z,p),mt=m(c,{emissive:c,emissiveIntensity:.35});const s=up?1:-1;const a=add(new T.CylinderGeometry(r,r,len-r*2.6,28),mt,0,s*(len-r*2.6)/2,0,g),b=add(new T.ConeGeometry(r*2.3,r*3,32),mt,0,s*(len-r*1.4),0,g);if(!up)b.rotation.x=Math.PI;return g};
export function stage(hw,target,az=45,el=35.264,cy0=0){const R=new T.WebGLRenderer({canvas:document.querySelector('canvas'),antialias:true,alpha:true,preserveDrawingBuffer:true});R.setPixelRatio(devicePixelRatio);R.setSize(1080,1920,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.NoToneMapping;
 const pm=new T.PMREMGenerator(R);S.environment=pm.fromScene(new RoomEnvironment(),.04).texture;
 const hh=hw*16/9,cam=new T.OrthographicCamera(-hw,hw,hh-cy0,-hh-cy0,.1,200),A=az*Math.PI/180,E=el*Math.PI/180;cam.position.set(target[0]+50*Math.sin(A)*Math.cos(E),target[1]+50*Math.sin(E),target[2]+50*Math.cos(A)*Math.cos(E));cam.lookAt(...target);cam.updateMatrixWorld();
 S.add(new T.HemisphereLight('#ffffff','#9fb4d8',.62));const l=new T.DirectionalLight('#fff2e0',1.5);l.position.set(target[0]-7,target[1]+17,target[2]+13);l.target.position.set(...target);S.add(l,l.target);l.castShadow=true;l.shadow.mapSize.set(8192,8192);const q=hw*1.7;Object.assign(l.shadow.camera,{left:-q,right:q,top:q,bottom:-q,near:.1,far:70});l.shadow.bias=-.0004;l.shadow.normalBias=.012;l.shadow.radius=3;
 return{R,cam,px:(x,y,z)=>{const p=new T.Vector3(x,y,z).project(cam);return[(p.x+1)*540,(1-p.y)*960]}}}
export const html=h=>document.body.insertAdjacentHTML('beforeend',h);
// label chip with a leader line from a 3D point to a screen position
export const tag=(st,p3,sx,sy,h,cls='')=>{const[x,y]=st.px(...p3);document.querySelector('#ln').insertAdjacentHTML('beforeend',`<path d="M${x} ${y}L${sx} ${sy}" stroke="#10243e" stroke-width="4" fill="none"/><circle cx="${x}" cy="${y}" r="9" fill="#fff" stroke="#10243e" stroke-width="4"/>`);html(`<div class="l ${cls}" style="left:${sx}px;top:${sy}px">${h}</div>`)};
