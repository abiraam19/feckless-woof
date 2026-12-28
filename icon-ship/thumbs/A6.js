// A6: no frame. The bow towers straight at the viewer and hides part of the giant word behind it.
import{T,R,world,camera,water,solo,shot,full,title,sticker,ship,boat,g,add,bx,cy,sp,grp,tex,plane,m}from'./kit.js';
const sun=new T.Vector3(.35,.34,.55);const W=world({top:'#0f4fb8',mid:'#4aa9ee',low:'#ffe3b0',cs:'#8fb0d8',cloud:1,sun,sunc:'#ffd08a',sunl:'#ffe0b0',key:3.1,tg:[4,1,0],hemi:.55});
const S=grp();ship(S);S.rotation.x=.10;const cam=camera(96,[9.0,.14,.72],[4.4,1.5,-.16],.05,0,-120);
const w=water(W,cam,{amp:.05,freq:1.5,deep:'#04486e',shallow:'#22b7c2'});const b=boat(8.0,1.45,.8);const b2=boat(7.9,-1.05,.7,'#ffc531',.5);w.mirror();
const all=shot(W,cam);const up=solo(W,cam,[S],[new T.Plane(new T.Vector3(0,1,0),-.12)]);
full(all);title([['WHY',400,'#ffe14a','#b3300c']],262,{w:1000});title([['DOESN’T IT TIP?',150,'#ffffff','#0d3f86']],1440,{w:940});
const q=g.createLinearGradient(0,0,0,1920);g.save();g.shadowColor='rgba(0,14,44,.55)';g.shadowBlur=40*devicePixelRatio;g.shadowOffsetX=18*devicePixelRatio;g.shadowOffsetY=30*devicePixelRatio;g.beginPath();g.rect(0,0,1080,860);g.clip();full(up);g.restore();full(up);title([['DOESN’T IT TIP?',150,'#ffffff','#0d3f86']],1440,{w:940});
