"""Walls vs. Wheels, Episode 1: The First 180 Days. Every count comes from sim.py. The last line runs straight into the first."""
REF='2-true-crime-host.wav'
S=[('one',"Day one. Two hundred people wake up on this island. And the only bridge out is gone."),
('split',"Half of them say, build a wall. The other half say, keep moving. So they split. One hundred each, with the same forty days of food."),
('rules',"We simulated every single day. The food, the water, the wounds, and the infected. Four hundred on day one. And every night, more of them wash ashore."),
('water',"Day three. The taps run dry. A hundred people need three hundred liters a day, just to drink. The Walls catch rain off their roofs. The Wheels take it from the river, and boil it."),
('wall',"Day six. The Walls start digging. First a trench. Then a ring of sharpened logs, twice as tall as a man."),
('bus',"The Wheels weld steel onto three old buses. And they never sleep in the same place twice."),
('raid',"But on day thirty five, a supply run goes wrong. Four of them don't come back."),
('farm',"Behind the wall, they're planting potatoes. But potatoes need more than a hundred days. And the food won't last that long."),
('hunger',"By day one hundred eleven, the Walls have one day of food left. One. And then, the harvest comes in."),
('power',"Now they get bold. A water wheel on the river gives them light. But it also makes noise. And the infected follow noise."),
('horde',"Day one hundred fifty. Thirteen hundred of them hit the wall, in the dark. And the wall holds."),
('river',"But the Wheels have no wall. Fourteen hundred catch them at the river. Eleven people don't make it across."),
('snow',"Day one hundred eighty. The first snow. Seventy two are left on the road. Ninety six are left behind the wall."),
('runs',"We ran it a thousand times. The Walls were ahead in nine hundred ninety nine."),
('twist',"But look at their food. Forty days left. And winter lasts ninety."),
('end',"Half a year down, half a year to go. And it all started on")]
SAY={}
B='confident, warm, upbeat, cinematic storytelling'
STY=dict(one='gripping, ominous, excited',rules='excited, explaining the game',raid='tense, then quiet',hunger='desperate, then relieved',horde='urgent, dramatic, then triumphant',river='tense, sad',snow='quiet, cold, dramatic',runs='amazed',twist='low, ominous',end='building, mid-sentence, leading into what comes next')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
if __name__=='__main__':print(sum(len(x.split()) for _,x in S),'words')
