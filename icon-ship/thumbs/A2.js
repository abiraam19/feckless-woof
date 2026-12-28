// A2: the ship parked in a city street at night, between buildings covered in made-up billboards.
import{T,R,world,camera,water,solo,shot,full,back,frame,burst,title,sticker,ship,g,add,bx,cy,sp,grp,tex,plane,m}from'./kit.js';import{man,rn,pick}from'../lib.js';
const sun=new T.Vector3(.75,.42,.55);const W=world({top:'#0b1140',mid:'#5b2f9e',low:'#ff7d5e',cc:'#ff9f8a',cs:'#4a2a86',cloud:.7,sun,sunc:'#ff9a6a',sunl:'#ffb48a',key:2.1,tg:[4,1,0],hemi:.75,hs:'#8f86ff',hg:'#ff6fae',env:.8});
const S=grp(1.75,.4,.12);S.rotation.y=.07;ship(S);const cam=camera(80,[11.75,.13,.95],[5.6,1.2,-.2],0,0,-150);
water(W,cam,{road:1,amp:.0035,freq:9,deep:'#23263c',shallow:'#ffd45e',hull:0,haze:.006,t:8}).name='road';const road=W.s.children.at(-1);
const rain=['#ff3d81','#23d5ff','#ffd21f','#7dff6a','#ff7a2e','#a06bff'];
const win=(c1,c2)=>tex(512,1024,(q,w,h)=>{q.fillStyle=c1;q.fillRect(0,0,w,h);for(let y=0;y<32;y++)for(let x=0;x<16;x++){q.fillStyle=rn()<.34?pick(['#ffd98a','#fff1c4','#8fd8ff','#ffb870']):c2;q.fillRect(x*32+6,y*32+6,20,21)}});
const T_=[win('#1c2348','#0d1230'),win('#2c1d46','#150c28'),win('#17304a','#0a1a2c')];
const B=(x,z,w,d,h,i)=>{const t=T_[i%3].clone();t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(Math.max(1,Math.round(w*1.1)),h/2.2);t.needsUpdate=true;const q=add(new T.BoxGeometry(w,h,d),new T.MeshStandardMaterial({map:t,emissive:'#ffffff',emissiveMap:t,emissiveIntensity:.42,roughness:.35}),x,h/2,z);bx(w+.06,.08,d+.06,'#39406b',x,h,z);return q};
for(const s of[1,-1])for(let i=0;i<13;i++){const x=10.2-i*1.55-(s>0?.5:0),h=2.6+rn()*3.8;B(x,s*(2.5+rn()*.12),1.4,1.4,h,i+(s>0?1:0));for(let k=0;k<2;k++)B(x+k*.3,s*(4.2+rn()),1.5,1.4,4+rn()*4,i+k)}
// sidewalks
for(const s of[1,-1])bx(40,.03,.42,'#6a6f96',-6,0,s*1.72,.01);
// billboards
const bb=(w,h,x,y,z,ry,f,c)=>{const t=tex(1024,Math.round(1024*h/w),(q,W_,H_)=>{q.textAlign='center';f(q,W_,H_);q.fillStyle='#0000001c';for(let y=0;y<H_;y+=6)q.fillRect(0,y,W_,2)});const G=grp(x,y,z);G.rotation.y=ry;bx(w+.09,h+.09,.07,'#0c0f22',0,-h/2-.045,-.04,.02,G);const p=add(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:t,toneMapped:false}),0,0,.004,G);p.castShadow=false;const l=new T.PointLight(c,3.2,4,1.6);l.position.set(0,0,.6);G.add(l);return G};
const T2=(q,s,x,y,z,c)=>{q.font=`700 ${z}px B`;q.fillStyle=c;q.fillText(s,x,y)};
const r=Math.PI/2;
const LO=bb(1.25,1.65,7.2,1.5,-1.86,.5,(q,w,h)=>{const a=q.createLinearGradient(0,0,0,h);a.addColorStop(0,'#ff2f7e');a.addColorStop(1,'#ff8a2a');q.fillStyle=a;q.fillRect(0,0,w,h);T2(q,'LOST',w/2,300,300,'#fff');T2(q,'ONE OCEAN',w/2,500,190,'#ffe14a');q.fillStyle='#fff';q.fillRect(110,600,804,470);q.fillStyle='#19a5d5';q.fillRect(140,630,744,410);q.fillStyle='#fff';for(let i=0;i<4;i++){q.beginPath();q.ellipse(240+i*180,850+(i%2)*80,100,26,0,0,7);q.fill()}T2(q,'IF FOUND, CALL US',w/2,1210,120,'#fff')},'#ff4a90');
bb(1.2,.8,5.4,2.45,-1.74,.4,(q,w,h)=>{q.fillStyle='#071a4a';q.fillRect(0,0,w,h);T2(q,'7 POOLS',w/2,290,270,'#2fe0ff');T2(q,'0 PARKING SPOTS',w/2,520,150,'#ffe14a')},'#22c8ff');
bb(1.2,1.0,5.3,1.35,-1.74,.4,(q,w,h)=>{q.fillStyle='#1fbf5a';q.fillRect(0,0,w,h);T2(q,'TAXI?',w/2,360,330,'#fff');T2(q,'FITS 7,600',w/2,640,220,'#ffe14a')},'#45ff8a');
bb(1.1,1.7,3.7,2.2,-1.74,.35,(q,w,h)=>{q.fillStyle='#ffd21f';q.fillRect(0,0,w,h);T2(q,'WET',w/2,500,430,'#141414');T2(q,'FLOOR',w/2,880,360,'#141414');T2(q,'EVERY FLOOR',w/2,1200,170,'#d3260f')},'#ffd21f');
const DK=bb(1.3,1.5,7.9,1.95,1.95,Math.PI-.75,(q,w,h)=>{q.fillStyle='#6a35ff';q.fillRect(0,0,w,h);T2(q,'NOW',w/2,300,280,'#fff');T2(q,'DOCKING',w/2,560,270,'#7dff6a');T2(q,'ON 5TH AVE',w/2,820,200,'#fff')},'#8a5cff');
bb(1.2,1.5,6.6,1.9,1.74,Math.PI-.45,(q,w,h)=>{q.fillStyle='#ff3b2f';q.fillRect(0,0,w,h);T2(q,'20',w/2,560,620,'#fff');T2(q,'DECKS',w/2,900,300,'#ffe14a')},'#ff5a4a');
// taxis, people, no parking sign
const cars=[];const taxi=(x,z,ry,c='#ffc414')=>{const G=grp(x,0,z);G.rotation.y=ry;G.scale.setScalar(1.12);bx(.2,.045,.085,c,0,.016,0,.02,G);bx(.115,.04,.075,'#10182c',-.008,.055,0,.016,G);bx(.1,.008,.07,c,-.008,.092,0,.004,G);if(c=='#ffc414')bx(.03,.014,.02,m('#ffffff',{emissive:'#ffffff',emissiveIntensity:1}),-.008,.1,0,.004,G);for(const a of[-.062,.062])for(const b of[-.04,.04]){const w=add(new T.CylinderGeometry(.02,.02,.014,20),'#0a0a0f',a,.02,b,G);w.rotation.x=r}for(const b of[-.028,.028]){sp(.0085,m('#fffbe0',{emissive:'#fff3b0',emissiveIntensity:3}),.1,.04,b,G);sp(.0075,m('#ff2a1a',{emissive:'#ff2010',emissiveIntensity:2.4}),-.1,.042,b,G)}cars.push(G);return G};
taxi(10.15,.62,.3);taxi(9.75,-.98,-.35,'#ff4a5e');taxi(9.0,1.25,0,'#2fa8ff');taxi(8.2,-1.35,0);taxi(8.0,1.3,0);taxi(9.0,-1.25,0,'#ffffff');
const ppl=[];for(let i=0;i<26;i++){const x=10.1-rn()*3.4,z=(rn()<.7?-1:1)*(1.6+rn()*.12);const p=man(x,.03,z,.062);p.rotation.y=rn()*6;ppl.push(p)}for(const[x,z]of[[9.6,.2],[9.75,.33],[9.9,-.32],[10.05,-.2]]){const p=man(x,0,z,.066);p.rotation.y=-1.8+rn()*.6;ppl.push(p)}
const sg=grp(10.35,0,-.42);cy(.006,.33,'#c8d0dd',0,0,0,sg);const sp_=plane(.17,.21,tex(512,632,(q,w,h)=>{q.fillStyle='#fff';q.beginPath();q.roundRect(0,0,w,h,60);q.fill();q.strokeStyle='#e0261a';q.lineWidth=16;q.beginPath();q.roundRect(20,20,w-40,h-40,46);q.stroke();q.textAlign='center';T2(q,'NO',w/2,190,180,'#e0261a');T2(q,'SHIP',w/2,360,170,'#e0261a');T2(q,'PARKING',w/2,520,126,'#e0261a')}),.008,.3,0,{side:2,emissive:'#ffffff',emissiveIntensity:.0},sg);sp_.rotation.y=1.25;
road.mirror();const all=shot(W,cam),up=solo(W,cam,[S],[new T.Plane(new T.Vector3(1,0,0),-1.5)]),fg=solo(W,cam,[cars[0],...ppl.slice(-4),sg,LO]);
back('#ff5fa8','#b3268f','#3b0f6b');frame(()=>full(all));title([['WHO PARKED',178,'#ffffff','#5a1a8c'],['THIS HERE?!',178,'#ffe14a','#b3300c']],262);burst(up);burst(fg,undefined,6,12);
