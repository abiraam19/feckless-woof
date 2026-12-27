import json
# id, speed, gap after, text, caption override
L=[("h1",.98,.25,"The world ends on a Tuesday."),("h2",1.0,.35,"You have ten minutes... and one door."),
("i1",1.05,.2,"This bunker keeps you alive for ten years."),("i2",1.05,.4,"Stay to the end. One mistake kills everyone inside."),
("m1",1.05,.12,"Start with a mountain."),("m2",1.08,.1,"Solid rock above."),("m3",1.08,.1,"Thick forest for cover."),("m4",1.08,.35,"A lake and a dam, for water and power."),
("d1",1.08,.15,"Now drill in sideways, not straight down."),("d2",1.1,.3,"Slope the tunnel, so water drains away from you."),
("c1",1.05,.15,"Blast out the chambers."),("c2",1.05,.12,"Bolt the rock."),("c3",1.1,.35,"Then spray on a foot of reinforced concrete."),
("e1",1.1,.15,"The entrance bends ninety degrees, to break a blast wave."),("e2",1.05,.1,"Then, two steel doors."),("e3",1.05,.35,"Never open both at once."),
("a1",1.05,.15,"Level one. Decontamination."),("a2",1.12,.12,"Fans push air through HEPA and carbon filters."),("a3",1.12,.3,"Higher pressure inside means nothing leaks in."),
("b1",1.05,.12,"Level two. Living quarters."),("b2",1.05,.06,"Bunks."),("b3",1.05,.06,"Kitchen."),("b4",1.05,.12,"Medical bay."),("b5",1.05,.3,"And warm light, because the dark breaks minds first."),
("f1",1.05,.12,"Level three. Food."),("f2",1.12,.12,"Rice, beans and wheat, sealed without oxygen, can last thirty years."),("f3",1.1,.3,"Grow racks add fresh greens."),
("w1",1.05,.12,"Level four. Water and power."),("w2",1.1,.12,"Lake water is filtered, then stored deep."),("w3",1.12,.4,"A small turbine at the dam charges the batteries, day and night."),
("s1",1.02,.2,"Scenario one. The horde finds your door."),("s2",.95,.35,"Kill the lights. Stay silent."),("s3",.98,.35,"They lose interest... and move on."),
("t1",1.05,.15,"Scenario two. The turbine dies."),("t2",1.12,.35,"Batteries take over instantly. Diesel backs them up."),
("x1",1.08,.12,"Scenario three. The door is breached!"),("x2",1.15,.4,"Seal level one. Take the escape tunnel, out the far side."),
("p1",.92,.35,"And that one mistake?"),("p2",.88,.6,"Telling anyone it exists."),
("z1",1.05,.12,"Would you survive? Comment the first thing you'd pack."),("z2",1.05,.9,"Follow for part two.")]
if __name__=="__main__":json.dump([dict(id=a,text=d,voice="am_fenrir",speed=b) for a,b,c,d in L],open("lines.json","w"))
