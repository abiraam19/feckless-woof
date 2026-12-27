"""Last Train: what is said, by whom, and the silence after each line (seconds)."""
SAM,JUNE='2-true-crime-host.wav','5-thriller-narrator.wav'
q='low, close, tense, a tired young survivor telling his story by a campfire, natural pauses'
PASS=[ # passage id, voice, style, lines
('P1',SAM,'very low and close, slow, deadly serious, full stops between sentences',[('a1','If this train stops, we die.'),('a2',"That's rule one."),('a3','There is no rule two.')]),
('P2',SAM,q,[('b1','My name is Sam.'),('b2','This is Moss. He hears them before I do.'),('b3','Eleven weeks ago, the dead got up and started walking.'),('b4','Everyone we knew ran for the highways.'),('b5','We found a train.')]),
('P3',SAM,'low, steady, confident, explaining how something works, a little proud, darker at the end',[('c1',"She's a hundred years old, and she runs on three things. Fire. Water. Steam."),('c2','The firebox burns the coal. The boiler turns water into pressure. Pressure pushes the pistons, and the pistons turn the wheels.'),('c3','The plow clears whatever is standing on the track.'),('c4','And the tender carries it all. When the tender runs empty, this is just a very loud coffin.')]),
('P4',SAM,q,[('d1','There is one line still open. Straight through the Appalachians.'),('d2',"The dead walk three miles an hour. That's slow. But they never sleep."),('d3','Stop for one hour, and they are three miles closer.')]),
('P5',SAM,'tense, hushed, building dread, whispering the last sentence',[('e1',"So we don't stop. Not in the forest. Not in the tunnels."),('e2','Not even here. A wooden bridge, a hundred and forty feet up.'),('e3','Halfway across, Moss started growling.'),('e4','Something was climbing.')]),
('P6',SAM,'exhausted, quiet, worried, counting what is left',[('f1','Day seventy nine. One can of beans. A quarter tank of water. Coal for forty miles.'),('f2','After that, the fire goes out.')]),
('P7',SAM,'hushed, disbelief slowly turning into hope',[('g1',"That night, Moss stared into the dark, and wouldn't look away."),('g2','A tower. And on it, a light.'),('g3','Three short. Three long. Three short. Somebody was still alive.')]),
('P8',SAM,'quiet, decided, a little afraid',[('g4','Rule one says never stop. So I slowed down.')]),
('J1',JUNE,'screaming in panic while running, out of breath, desperate, loud',[('h1',"Don't stop! Just don't stop!")]),
('P9',SAM,'fast, breathless, high stakes',[('h2','Four miles an hour. She had one chance. And I got one hand.')]),
('P10',SAM,'warm, relieved, tired, a small smile',[('i1','Her name is June. Nineteen days, alone in that tower.'),('i2','She ate half the beans. Then she told us something.')]),
('J2',JUNE,'tired, quiet, leaning in, hopeful',[('j1',"There's a coal yard, twelve miles north. Enough to get us out of these mountains.")]),
('P11',SAM,'low, wary',[('j2','And the bad news?')]),
('J3',JUNE,'very quiet, grim, close',[('j3',"It's full of them.")]),
('P12',SAM,'low, focused, laying out a plan, then dread in the last sentence',[('k1','So here was the plan. The dead walk toward sound. We blow the whistle at one end, and they all go there.'),('k2','That buys us six minutes, to fill the tender.'),('k3','It took us seven.')]),
('J4',JUNE,'shouting a terrified warning, loud',[('l1',"Sam! They're on the roof!")]),
('P13',SAM,'urgent, gritted teeth, then huge relief',[('l2','So I opened the steam valve. Two hundred pounds of pressure, straight in their faces.'),('l3','And then, finally, the wheels began to turn.')]),
('P14',SAM,'warm, reflective, exhausted, quietly emotional',[('m1','We made it. Three of us, by the fire. Full tender. Full speed.'),('m2','I used to think we were looking for somewhere safe.'),('m3',"There isn't one. There's just the next mile.")]),
('P15',SAM,'whispering, dread returning',[('n1','Then Moss lifted his head.'),('n2','And behind us, in the dark, I heard another whistle.')]),
('P16',SAM,'low, direct, speaking straight to the viewer',[('n3','Would you have slowed down for her? Follow, for part two.')])]
GAP=dict(a1=.5,a2=.45,a3=1.3,b2=.35,b3=.3,b4=.3,b5=1.5,c1=.5,c2=.4,c3=.4,c4=.8,d1=.4,d2=.4,d3=.8,e1=.7,e2=.5,e3=.8,e4=1.6,f1=.4,f2=1.1,g1=.6,g2=.6,g3=.6,g4=.9,h1=.4,h2=2.7,i1=.4,i2=.35,j1=.4,j2=.35,j3=1.1,k1=.3,k2=.6,k3=1.8,l1=.6,l2=.7,l3=1.2,m1=.6,m2=.4,m3=1.7,n1=.7,n2=1.5,n3=2.6)
START=.9
