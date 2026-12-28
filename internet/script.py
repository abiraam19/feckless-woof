REF='2-true-crime-host.wav'
S=[('hook',"How far away is the edge of the internet? Start with one pixel on your phone."),
('chip',"Dive in. Past the glass, past the copper wires, into the chip. Down here, transistors have parts just a few nanometers wide. That's close to the width of DNA."),
('out',"Now pull back. Out of the phone. Out of your living room. Into a glass fiber as thin as a hair, under the street, and across the ocean floor, to a giant building full of computers."),
('orbit',"Look up. Internet satellites fly five hundred and fifty kilometers above you. Others sit almost thirty-six thousand kilometers away. And the farthest machine we still talk to? Voyager One. About one light-day from home."),
('end',"From a few nanometers, to twenty-six trillion meters. One continuous line.")]
STY=dict(hook='intrigued, bright, storytelling',end='amazed, warm, landing it')
PASS=[(i,REF,STY.get(i,'positive, friendly, upbeat, storytelling, natural pauses'),[(i,x)]) for i,x in S]
