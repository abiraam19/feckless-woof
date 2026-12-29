"""The Camera the Size of Earth. SAY respells names for the voice only."""
REF='2-true-crime-host.wav'
S=[('hook',"This is a real picture of a black hole. The first one ever made. And the camera that took it was the size of our planet."),
('target',"It hides in the heart of a galaxy called M87, fifty-five million light-years away. It weighs as much as six and a half billion suns. The orbits of all our planets would fit inside it, with room to spare."),
('problem',"But seen from Earth, it's as tiny as an orange on the Moon. To see that, you'd need a telescope dish as wide as the Earth itself."),
('trick',"So scientists tried something wild. They linked eight telescopes into one. Chile. Mexico. Arizona. Hawaii. Spain. And the South Pole. And as the Earth turned, each pair swept out another piece of a giant, invisible dish."),
('night',"In April 2017, the skies finally cleared. Every telescope started recording, and atomic clocks stamped every wave. It was millions of gigabytes, far too much to send online. So they flew it, on about a thousand hard drives."),
('pole',"But one set was stuck. Winter had closed the South Pole, and no planes could land for months. The last drives didn't arrive until December."),
('image',"Then supercomputers lined up the waves. But the picture was still full of gaps, like a song with missing notes. So four teams filled them in, each working alone, for seven weeks. And when they compared, all four had found the same thing. A ring of light."),
('end',"That glow is burning hot gas, racing around the edge. And the darkness in the middle is where light falls in, and never comes back. It crossed space for fifty-five million years. And it took a telescope the size of Earth to catch it.")]
SAY={'M87':'M eighty-seven','2017':'twenty seventeen'}
B='tense, intrigued, cinematic storytelling, natural pauses'
STY=dict(hook='hushed, amazed, cinematic, natural pauses',end='awed, warm, slow, landing it, cinematic',trick='excited, building, cinematic storytelling',pole='tense, worried, cinematic storytelling')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
