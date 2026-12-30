"""One Dose a Day, Episode 3: One Thousand Outbreaks. Every count comes from dose/sim.py (seed 321) and dose3/onedose.py."""
REF='2-true-crime-host.wav'
S=[('open',"Nine nights left. No more doses. And one hundred sixty seven of them, waiting outside the walls."),
('red',"Red breaks first. By day twenty three, it has three guards left. And that night, twenty two people are bitten."),
('blue',"Blue's wall still stands. Nineteen guards, every single night. But behind them, the last windows go dark."),
('gold',"And Gold is bleeding too. But the market is still open. And as long as it's open, people eat."),
('boy',"And in Red, one small light is still on. It's the boy who got the dose on day five."),
('dawn',"Then, day thirty. The sun comes up. The forest goes quiet. And three gates open."),
('out1',"In Red, sixteen people walk out."),
('out2',"In Blue, nineteen. And every single one of them is a guard. They saved the wall, and lost the village."),
('out3',"In Gold, thirty five."),
('count',"Now count the doses. Red gave out sixteen, and saved sixteen people. Blue gave out nineteen, and saved nineteen."),
('free',"But Gold gave out twenty, and saved thirty five. Fifteen people are alive who never got a dose at all."),
('why',"Because one dose doesn't just protect one person. It cuts every line that runs through them."),
('rewind',"So we went looking for the one that mattered most. We rewound the month, took the doses away one at a time, and ran it all again."),
('found',"And here it is. Day four, in Gold. A flower seller, at the market. She isn't even sick."),
('gone',"Take away that one dose, and eighteen more people are gone by day thirty."),
('thousand',"Then we ran a thousand new outbreaks. Blue's rule won fifteen. Red's won one hundred forty two. Gold's won eight hundred fourteen."),
('end',"So in our simulation, the most important person to save wasn't the sickest, or the strongest. It was the one who knew everybody.")]
SAY={}
B='warm, cinematic storytelling, confident'
STY=dict(open='low, tense, gripping hook',red='urgent, tense',blue='grim, quiet',gold='tired but hopeful',boy='gentle, quiet, tender',dawn='hushed, awed, slowly brightening',out1='quiet, moved',out2='slow, sad, reflective',out3='warm, relieved, proud',count='clear, curious, revealing',free='amazed, excited',why='warm, insightful',rewind='intrigued, building',found='hushed, excited discovery',gone='stunned, quiet',thousand='confident, building, triumphant',end='warm, heartfelt, satisfying conclusion')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
if __name__=='__main__':print(sum(len(x.split()) for _,x in S),'words')
