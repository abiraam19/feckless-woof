"""Shot 9: the coal-yard plan, drawn like an 80s war-room screen."""
from cel import *
from places import smalltrain,zombie
def yard(f):
    grad(f,((0,'#0a0826'),(.5,'#15104a'),(1,'#080618')));g='#4a3fa8'
    for x in range(-600,1960,120):
        q=skia.Path();q.moveTo(W/2+(x-W/2)*.62,560);q.lineTo(W/2+(x-W/2)*1.5,2868);f.c.drawPath(q,ln(g,2,.45))
    for i in range(22):y=560+2300*(i/21)**1.35;f.c.drawLine(0,y,W,y,ln(g,2,.45))
    text(f,'THE PLAN',W/2,430,130,'#5ff2ff',glow='#5ff2ff')
    A,B=(280,1500),(1060,820)
    for p,c,w in(([(-40,1610),(280,1500),(640,1290),(1000,1010),(1360,700)],'#5ff2ff',9),([(-40,1660),(280,1550),(640,1340),(1000,1060),(1360,750)],'#5ff2ff',9)):q=blob(p,False);f.c.drawPath(q,ln('#0a0820',w+12));f.c.drawPath(q,ln(c,w));f.e.drawPath(q,ln(c,w,.5))
    for i in range(17):u=i/16;x=-20+1340*u;y=1640-930*u**1.12;f.c.drawLine(x-14,y-34,x+16,y+40,ln('#3aa8c0',6,.8))
    # whistle end: rings of sound, the dead walking to it
    wx,wy=1010,790
    for i in range(5):r=70+i*62;[q.drawPath(oval(wx,wy,r,r*.62),ln('#ffd45a',8-i,a*(1-i*.17))) for q,a in((f.c,1),(f.e,.7))]
    cel(f,blob([(wx-26,wy+34,1),(wx-26,wy-30),(wx,wy-52),(wx+26,wy-30),(wx+26,wy+34,1)]),'#d8a848','#8a5c24','#1a0f22',5);cel(f,rect(wx-36,wy+30,72,18,4),'#8a5c24',None,'#1a0f22',5);cel(f,rect(wx-20,wy-14,40,14),'#2a1a18')
    r=random.Random(4)
    for i in range(15):zombie(f,560+r.random()*420,930+r.random()*200+i*6,150,i+3,body='#2a1030',rim='#ff5a6a')
    # coal tower end
    tx,ty=300,1230;[cel(f,rect(tx+d,ty,16,210),'#3a2c68','#1c1440','#0a0718',4) for d in(-90,-30,30,74)];cel(f,rect(tx-120,ty-210,240,220,6),'#5a4698','#2c2160','#0a0718',5,off=(-40,0));cel(f,poly([(tx-140,ty-206),(tx,ty-300),(tx+140,ty-206)]),'#7a3a5a','#421c34','#0a0718',5);cel(f,poly([(tx-34,ty+6),(tx+34,ty+6),(tx+12,ty+74),(tx-12,ty+74)]),'#2a2050',None,'#0a0718',4)
    for i in range(12):cel(f,oval(tx+r.uniform(-26,26),ty+90+i*13,11,9),'#15101f','#07050d')
    smalltrain(f,560,1512,.86,body='#23206a',hi='#8a7ae0',cars=0)
    callout(f,'1. BLOW THE WHISTLE','they walk to the sound',640,560,wx,wy-60,'#ffd45a',size=60)
    callout(f,'2. FILL THE TENDER','June shovels, I drive',90,800,tx-60,ty-140,size=60)
    text(f,'6:00',900,1610,190,'#ff5a4a',glow='#ff3a30');text(f,'before they come back',900,1690,54,'#ffd98a',name='semi')
    caption(f,[['That','buys','us'],['six','minutes.']],3)
if __name__=='__main__':test(yard,f'{HERE}/out/mock/9.jpg')
