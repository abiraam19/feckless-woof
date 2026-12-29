"""Fehmarnbelt tunnel reel. SAY respells names for the voice only; captions use the real spelling."""
REF='2-true-crime-host.wav'
S=[('space',"This is a real photo from space. Denmark up top, Germany below, and eleven miles of sea between them. Now look at the same coast in 2026. Those white bars are pieces of a tunnel, each as long as two football fields. And those two tiny ships? They're lowering one to the seabed."),
('why',"Today, crossing takes a forty-five minute ferry ride. One day, a highway and a railway will run under the water. But they're not drilling this tunnel. They're sinking it, piece by piece."),
('build',"First, ships dug a trench across the seabed, from one country to the other, up to a hundred and thirty feet below the waves. Then a giant factory on the shore began casting the tunnel in concrete. Eighty-nine pieces."),
('plan',"Here's the plan for one piece. Two tubes for cars. Two for trains. And a narrow one between the roads, for crews and emergencies. It weighs over seventy thousand tonnes. But seal the ends, and it floats."),
('sink',"Tugboats pull it out to sea. Two special ships lower it on steel cables. The first one took about fourteen hours, and landed within millimeters."),
('seal',"Now the clever part. A thick rubber ring sits where two pieces meet. Crews pump out the water trapped in the gap, and the sea itself squeezes them together. The water that could flood the tunnel is what seals it."),
('future',"Now jump to the future. You're driving from Germany to Denmark, under the Baltic Sea, at almost seventy miles an hour. Behind that wall, a train flies by at a hundred and twenty-five. In the design, the lights change color as you go. Purple. Blue. Green. Then yellow, right at the halfway point. And on the wall, birds made of light fly beside your car."),
('end',"Because up above, real birds make this same trip every year. Ten minutes, and you're in Denmark. Five pieces are already down there. Eighty-four to go.")]
SAY={'2026':'twenty twenty-six','Baltic':'Ball-tick'}
STY=dict(space='intrigued, bright, amazed, storytelling, natural pauses',seal='excited, friendly, upbeat, explaining, natural pauses',future='excited, amazed, upbeat, storytelling, natural pauses',end='warm, amazed, landing it')
PASS=[(i,REF,STY.get(i,'positive, friendly, upbeat, storytelling, natural pauses'),[(i,x)]) for i,x in S]
