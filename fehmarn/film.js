// The Tunnel Lowered Onto the Seabed. Every frame is a pure function of time; word times come from timeline.json.
import{T,G,P,S,sheet,poly,newScene,bake,free,show,render,mv,op,img,cam,W,H}from'./film-paper.js';
await Promise.all(['600 40px P','400 40px D','500 40px M','600 40px B'].map(f=>document.fonts.load(f)));
const J=await(await fetch('timeline.json')).json(),LN={};J.lines.forEach(l=>LN[l.id]=l);const nw=w=>w.toLowerCase().replace(/[^a-z0-9-]/g,'');
const io=x=>{x=cl(x);return x*x*x*(x*(x*6-15)+10)},cl=x=>Math.max(0,Math.min(1,x));
const ids=J.lines.map(l=>l.id),CT=ids.map((id,i)=>i?LN[id].a-.42:0);window.CT=CT;
const E={cl,io,out:x=>1-(1-cl(x))**3,mix:(a,b,k)=>a+(b-a)*k,k:(t,a,d=.5,f=io)=>f((t-a)/d),pop:(t,a)=>{const u=t-a;return u<=0?.0001:Math.max(.0001,1-Math.exp(-u*9)*Math.cos(u*13))},a:id=>LN[id].a,cut:id=>CT[ids.indexOf(id)],W:(id,w,n=0)=>{const l=LN[id];let c=0;for(let i=0;i<l.t.length;i++)if(nw(l.t[i]).startsWith(w)&&c++==n)return l.w[i];console.log('error no word',id,w,n);return l.a}};
const I={};for(const[k,f]of[['ph','space2026'],['ph19','space2019'],['sink','sink'],['float','float'],['factory','factory']])I[k]=await img(`photos/${f}.jpg`);I.g=await(await fetch('photos/geo.json')).json();
const MOD=await Promise.all([1,2,3,4,5,6,7,8].map(i=>import(`./s${i}.js`)));
const GR=[{uV:.42,uB:.42},{},{uB:.4},{uB:.42},{uB:.42},{uB:.4},{uB:.45,uSat:1.1},{}];
let cur=-1,sc=null,upd=null;const load=i=>{if(i==cur)return;if(sc){upd.free?.();free(sc)}cur=i;sc=newScene();upd=MOD[i].default(E,I);bake(sc)};
// paper wipes between the scenes
const wp=newScene();G.uKey.value=.55;const wv=(z,c,k)=>sheet(z,x=>{const p=[[-700,2900],[-700,-160]];for(let i=-700;i<=W+700;i+=8)p.push([i,-160+k*(26*Math.sin(i/97+z*9)+14*Math.sin(i/37+z*5))]);p.push([W+700,2900]);p.push([W+700,2060]);for(let i=W+700;i>=-700;i-=8)p.push([i,2060+k*(26*Math.sin(i/83+z*7)+14*Math.sin(i/41))]);poly(x,p,c)},{box:[-700,-220,W+700,2140],k:.6,tr:.1,rimK:1.6});const WS=[wv(.9,'#e8963a',1),wv(1.2,'#0f4a63',1.2),wv(1.5,'#0a2233',1.1)];bake(wp);op(WS[0],1,2.6);op(WS[1],1,1.7);op(WS[2],1,1.5);const ANG=[0,0,1.5708,0,3.1416,-1.5708,0,3.1416,0];
// captions: short phrases, each word group on its first word
const CP=[];for(const l of J.lines){let b=[],s=0;const fl=e=>{if(b.length)CP.push([l.w[s],e,b.join(' ')]);b=[]};l.t.forEach((w,i)=>{if(!b.length)s=i;b.push(w.replace(/[.,]$/,''));const n=b.join(' ').length,x=l.t[i+1],end=/[.,?]$/.test(w);const last=x&&/[.,?]$/.test(x);if(!x||end||(n+x.length>17||b.length>=4)&&!(last&&n+x.length<21))fl(x?Math.min(l.w[i+1],l.e[i]+.5):l.e[i]+.35)})}window.CP=CP;
const cap=document.querySelector('#cap');
window.frame=t=>{let i=CT.length-1;while(i>0&&t<CT[i])i--;load(i);for(const k of['uV','uB','uSat','uE'])P[k].value=GR[i][k]??{uV:.5,uB:.42,uSat:1.08,uE:1.05}[k];P.uT.value=(t*24%97)*.013;upd(t);
 let ex=null,j=CT.findIndex((c,n)=>n&&Math.abs(t-c)<.5);if(j>0){const u=(t-CT[j])/.5;wp.g.rotation.z=ANG[j];WS.forEach((m,n)=>{const v=u<0?-E.out(1+u+.0-(u<-.02?n*.05:0))+1:0,o=u>=0?io(Math.max(0,u-(2-n)*.05)):0;mv(m,0,v*2500-o*2500)});ex=wp}
 show(sc);render(sc,ex);const c=CP.find(q=>t>=q[0]-.03&&t<q[1]);cap.textContent=c?c[2]:'';if(c){const v=E.out((t-c[0]+.03)/.14);cap.style.opacity=.3+.7*v;cap.style.transform=`translateY(${(1-v)*14}px) scale(${.96+.04*v})`}
 const f=Math.min(1,E.k(t,0,.35))*(1-E.k(t,J.dur-.7,.6));document.querySelector('#fade').style.opacity=1-f};
window.done=1;
