"""The Time Machine in the Ice."""
REF='2-true-crime-host.wav'
S=[('hook',"This ice is a time machine. Trapped inside it are bubbles of air more than a million years old."),
('place',"To find it, scientists went to one of the coldest places on Earth. A lonely camp in Antarctica called Little Dome C."),
('snow',"Here, snow has piled up for over a million years. Every layer seals in the air of its day."),
('drill',"So they drilled, just a few meters at a time. Past the last ice age. Past the first humans like us. Deeper and deeper."),
('rock',"In January 2025, they hit solid rock. Two thousand eight hundred meters down."),
('metre',"Near the bottom, a single meter of ice can hold thirteen thousand years."),
('ship',"Then came the hard part. Keeping it frozen, all the way to Europe."),
('lab',"In the lab, the bubbles open, and ancient air comes out. It shows carbon dioxide rising and falling with every ice age."),
('end',"Today's level is far above anything in that long record. And the oldest ice is still being read. It has so much left to tell us.")]
SAY={'2025':'twenty twenty-five'}
B='intrigued, warm, positive, cinematic storytelling'
STY=dict(hook='hushed, amazed, cinematic',end='awed, warm, hopeful, landing it')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
