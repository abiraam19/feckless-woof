"""The Path Home (Artemis II). The last line runs straight into the first."""
REF='2-true-crime-host.wav'
S=[('home',"Four people rode a fireball home from the Moon. This is the path they flew, day by day."),
('launch',"April first, 2026. Florida. Eight point eight million pounds of thrust."),
('stage',"Two minutes up, the boosters fall away. Eight minutes, and the giant orange core is gone."),
('orbit',"But they don't go to the Moon yet. For a day, they loop high around the Earth, testing the ship that keeps them alive."),
('tli',"Then one burn, almost six minutes long, bends their path toward the Moon."),
('coast',"Four days of coasting. Earth shrinks to a marble, and the Moon fills the window."),
('moon',"April sixth. They swing behind the Moon, four thousand miles above it. Forty minutes of radio silence."),
('record',"More than two hundred and fifty-two thousand miles from home, no human has ever been farther."),
('free',"No big engine brings them back. The Moon's gravity bends their path, and sends them home."),
('problem',"But the hardest part is waiting. On the last flight, with nobody on board, the heat shield lost chunks in a hundred and three places."),
('layers',"So let's open it up. A hundred and eighty-six blocks of Avcoat, made to burn away slowly."),
('under',"Under that, a skin of carbon fiber. And behind it, a skeleton of titanium."),
('why',"The trouble was gas, trapped inside the hot blocks. Pressure built, and pieces cracked off."),
('fix',"The new shield was already built. So NASA changed the path instead. A shorter, more direct dive."),
('sep',"April tenth. The service module lets go. Twenty minutes later, they hit the air at almost twenty-five thousand miles an hour."),
('fire',"The air ahead turns to glowing plasma. The shield passes four thousand degrees Fahrenheit. That's hotter than molten steel."),
('cabin',"And right behind it, four people sit in a cabin that stays cool."),
('chute',"Then the parachutes open, and twenty-five thousand miles an hour becomes nineteen."),
('splash',"Splashdown. And this time, the shield was damaged in only nine spots."),
('end',"Nine days. About seven hundred thousand miles. And that's how, in April 2026,")]
SAY={}
B='confident, warm, upbeat, cinematic storytelling, awe'
STY=dict(home='wide-eyed, gripping, excited',launch='building excitement',record='hushed, awed',fire='intense, thrilling',cabin='quiet, warm, amazed',splash='joyful, relieved',end='awed, building, mid-sentence, leading into what comes next')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
if __name__=='__main__':print(sum(len(x.split()) for _,x in S),'words')
