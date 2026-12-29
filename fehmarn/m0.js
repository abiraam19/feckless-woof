// The real place: satellite photo, the tunnel's true line cut through it, every piece at its true length
import{T,G,P,seed,rn,rr,pick,sheet,led,render,img,poly,strip,cave,timed,W,H}from'./paper.js';
const ph=await img('photos/space2026.jpg'),g=await(await fetch('photos/geo.json')).json(),M=70,q=.5;seed(3);
G.uKey.value=.62;G.uAmb.value=.3;led(0,560,760,420,.55,'#bfe6ff',-1);led(1,700,420,300,.35,'#fff0d8',-1);led(2,400,1180,300,.35,'#fff0d8',-1);
const a=[g.dk[0]*q,g.dk[1]*q],b=[g.de[0]*q,g.de[1]*q],D=Math.hypot(b[0]-a[0],b[1]-a[1]),ux=(b[0]-a[0])/D,uy=(b[1]-a[1])/D,pm=.05; // screen px per metre
const pcs=[];{let s=60;const sp=new Set([5,14,23,32,41,50,59,68,77,86]);for(let i=1;i<=89;i++){const L=sp.has(i)?39:217;pcs.push([s,L,i]);s+=L}}
const k=(D/pm-60)/(pcs[88][0]+pcs[88][1]-60);
const piece=(x,[s,L],w)=>{const p=(60+(s-60)*k)*pm,l=L*k*pm,t=.9;poly(x,[[a[0]+ux*(p+t)-uy*w,a[1]+uy*(p+t)+ux*w],[a[0]+ux*(p+l-t)-uy*w,a[1]+uy*(p+l-t)+ux*w],[a[0]+ux*(p+l-t)+uy*w,a[1]+uy*(p+l-t)-ux*w],[a[0]+ux*(p+t)+uy*w,a[1]+uy*(p+t)-ux*w]],x.fillStyle)};
sheet(-1.4,x=>{x.fillStyle='#7a4a18';x.fillRect(-M,-M,W+2*M,H+2*M)},{cast:0,gl:1.5,glow:x=>{for(const p of pcs){x.fillStyle=p[2]<=5?'#ffd27a':'#a8641c';piece(x,p,7)}}});
sheet(-.9,x=>{x.filter='brightness(1.38) contrast(1.05) saturate(1.12)';x.drawImage(ph,0,0,W,H);x.filter='none';x.fillStyle='#0c1c20';x.fillRect(-M,-M,W+2*M,M);x.fillRect(-M,H,W+2*M,M);x.fillRect(-M,-M,M,H+2*M);x.fillRect(W,-M,M,H+2*M);x.globalCompositeOperation='destination-out';x.fillStyle='#000';for(const p of pcs)piece(x,p,3.6)},{tr:.35,flat:.55,th:2.2,rimK:.5});
// loupe on the building site: same photo, seven times closer
const lx=806,ly=770,lr=212,cx=1700-226,cy=775+33,z=1.72;
sheet(-.35,x=>{x.strokeStyle='#f1e7d2';x.lineWidth=5;x.beginPath();x.moveTo(cx*q-26,cy*q+22);x.lineTo(lx-120,ly-175);x.moveTo(cx*q+34,cy*q+10);x.lineTo(lx+60,ly-205);x.stroke();x.lineWidth=4;x.strokeRect(cx*q-36,cy*q-34,72,68)},{th:2});
sheet(-.2,x=>{x.fillStyle='#f1e7d2';x.beginPath();x.arc(lx,ly,lr+13,0,7);x.fill();x.save();x.beginPath();x.arc(lx,ly,lr,0,7);x.clip();x.filter='brightness(1.12) contrast(1.05) saturate(1.1)';const w=lr/z;x.imageSmoothingQuality='high';x.drawImage(ph,cx-w,cy-w,2*w,2*w,lx-lr,ly-lr,2*lr,2*lr);x.filter='none';x.restore();
 const L=(X,Y)=>[lx+(X-cx)*z,ly+(Y-cy)*z],s=L((g.s1[0]+g.s2[0])/2,(g.s1[1]+g.s2[1])/2);x.strokeStyle='#ffc45a';x.lineWidth=4;x.beginPath();x.arc(s[0],s[1],30,0,7);x.stroke()},{box:[lx-240,ly-240,lx+240,ly+240],tr:.5,flat:.5,th:5});
sheet(.1,x=>{strip(x,690,150,'DENMARK',{fs:52,r:.02});strip(x,300,1318,'GERMANY',{fs:52,r:-.02});strip(x,392,760,'11 MILES  ·  18 KM',{fs:34,r:-1.119+.0,bg:'#e8963a',c:'#1b1206'});strip(x,790,1012,'TWO SHIPS LOWERING PIECE NO. 4',{fs:27,p:26,r:-.012});strip(x,790,1058,'Satellite photo, 27 September 2026',{fs:22,p:22,bg:'#17303a',c:'#eaf4f2',r:-.012});
 // north arrow and a true scale bar: 5 miles = 8047 m
 const bx=600,by=1236,l=8047*pm;x.fillStyle='#f1e7d2';x.fillRect(bx-14,by-44,l+28,70);x.fillStyle='#17202b';x.fillRect(bx,by+2,l,8);for(let i=0;i<=5;i++)x.fillRect(bx+i*l/5-1.5,by-6,3,16);x.font='600 25px B';x.textBaseline='middle';x.fillText('5 MILES',bx,by-22);x.textAlign='right';x.fillText('8 KM',bx+l,by-22);
 x.fillStyle='#f1e7d2';x.beginPath();x.arc(100,190,46,0,7);x.fill();poly(x,[[100,154],[116,196],[100,187],[84,196]],'#c8302a');x.fillStyle='#17202b';x.font='600 26px B';x.textAlign='center';x.fillText('N',100,216)},{tr:.22,rimK:.5});
cave(.3,'#0a1216',[-16,20,1096,1904],.006,2.2,{e:.08,tr:.05,rimK:.5});
document.querySelector('#cap').style.top='1440px';document.querySelector('#cap').innerHTML='eleven miles of sea';
P.uV.value=.42;P.uB.value=.42;timed('m0');
