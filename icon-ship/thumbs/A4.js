// A4: the ship sailing out of a phone, with an invented live-stream screen. The phone is the frame.
import{T,R,world,camera,water,solo,shot,full,back,frame,burst,title,sticker,ship,boat,g,rr,FR,add,bx,cy,sp,grp,tex,plane,m}from'./kit.js';
const sun=new T.Vector3(.35,.75,.8);const W=world({top:'#1668c9',mid:'#56b0ee',low:'#dff5fb',sun,key:2.9,tg:[2,0,0]});
const S=grp();ship(S);const cam=camera(66,[11.6,3.5,3.6],[2.7,.75,.05],0,0,-185);const w=water(W,cam,{amp:.045,freq:1.5,deep:'#045a86',shallow:'#2cc3cb'});const b1=boat(8.0,2.2,1.1),b2=boat(4.4,3.4,1.2,'#ffc531',.4);
w.mirror();const all=shot(W,cam),up=solo(W,cam,[S],[new T.Plane(new T.Vector3(0,1,0),.0),new T.Plane(new T.Vector3(1,0,0),1.2)]);
back('#7dffd0','#13b8a0','#06506b');
const F=[190,600,700,1000,70];// phone body
const[x,y,wd,h,r]=F;g.save();g.shadowColor='#000c';g.shadowBlur=90*devicePixelRatio;g.shadowOffsetY=50*devicePixelRatio;g.fillStyle='#111827';rr(x-34,y-34,wd+68,h+68,r+34);g.fill();g.restore();
frame(()=>{full(all);g.fillStyle='#0a0f1a';rr(x+wd/2-95,y+18,190,44,22);g.fill();g.fillStyle='#ff2b3d';rr(x+36,y+84,128,58,14);g.fill();g.font='700 44px B';g.fillStyle='#fff';g.textAlign='center';g.fillText('LIVE',x+100,y+129);g.fillStyle='#0008';rr(x+178,y+84,300,58,14);g.fill();g.fillStyle='#fff';g.fillText('1 WHALE WATCHING',x+328,y+128,280);},F);
g.save();const q=g.createLinearGradient(x-34,0,x+wd+34,0);q.addColorStop(0,'#5b6780');q.addColorStop(.08,'#1a2233');q.addColorStop(.92,'#1a2233');q.addColorStop(1,'#050910');g.fillStyle=q;g.beginPath();g.roundRect(x-34,y-34,wd+68,h+68,r+34);g.roundRect(x,y,wd,h,r);g.fill('evenodd');g.lineWidth=6;g.strokeStyle='#93a2bd';rr(x-31,y-31,wd+62,h+62,r+31);g.stroke();g.restore();
title([['WOULD YOU',178,'#ffffff','#0d3f86'],['LIVE ON IT?',190,'#ffe14a','#b3300c']],240);
burst(up,F);
const bub=(s,a,b,c,f,ro)=>{g.save();g.translate(a,b);g.rotate(ro);g.font='700 58px B';g.textAlign='center';const k=g.measureText(s).width+64;g.shadowColor='#0008';g.shadowBlur=30*devicePixelRatio;g.shadowOffsetY=18*devicePixelRatio;g.fillStyle=c;g.beginPath();g.roundRect(-k/2,-50,k,100,44);g.fill();g.beginPath();g.moveTo(-k/2+50,40);g.lineTo(-k/2+36,84);g.lineTo(-k/2+104,44);g.fill();g.shadowColor='transparent';g.fillStyle=f;g.fillText(s,0,21);g.restore()};
bub('IT HAS A PARK?!',300,1475,'#ffffff','#10243e',-.05);bub('MOM, I MOVED OUT',430,1610,'#ffe14a','#10243e',.03);
