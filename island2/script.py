"""Walls vs. Wheels, Episode 2: Winter Decides (Day 181-365). Every count comes from island/sim.json. The last line runs straight into the first."""
REF='2-true-crime-host.wav'
S=[('winter',"Winter. And one of these two groups is about to run out of food."),
('recap',"Six months ago, two hundred people got trapped on this island. A hundred built a wall. A hundred kept moving. And the infected couldn't finish either one."),
('count',"Day one hundred eighty one. Ninety six behind the wall, with forty days of food. Seventy two on the road, with twenty one."),
('ice',"Then the river freezes. It was the one thing slowing the infected down. Now they just walk across."),
('cough',"Day two hundred four. Somebody inside the gate starts coughing. A wall can't stop that. Two people die."),
('buses',"Day two hundred eleven. About a hundred infected find the buses in the snow. One person doesn't make it back on board."),
('empty',"The Walls cut every plate by more than a third. But on day two hundred forty seven, the last potato is gone. And people start to starve."),
('drive',"The Wheels can still drive to food. But by day two hundred seventy three, they're down to one day left. Two more go out on a run. They don't come back."),
('spring',"Then the snow melts, and the Walls plant again. But potatoes take a hundred and five days. The year ends two weeks before they're ready."),
('horde',"Day three hundred. Thirteen hundred infected hit the wall, in the dark. The people behind it are starving. And they still hold it."),
('road',"But out on the road, the buses are stuck in the mud. Sixteen people are gone by morning."),
('hide',"So now, we're hiding the count. Because the Wheels are finding food again. And the Walls are losing somebody every three days."),
('final',"Day three hundred sixty five. The Wheels. Thirty seven alive. The Walls. Fifty."),
('runs',"We ran it a thousand times. At six months, the Walls were ahead in nine hundred ninety nine. By the end, only seven hundred twenty two."),
('why',"And here's the thing. All year, the infected killed just four people behind that wall. Hunger killed forty one."),
('end',"So the wall wins. But next time, before anyone cuts a single log, they'll fill a barn. Because now they all know what's coming. It's")]
SAY={}
B='confident, warm, upbeat, cinematic storytelling'
STY=dict(winter='gripping, ominous, excited',recap='energetic, fast recap',ice='tense, ominous',cough='quiet, uneasy',empty='tense, then quiet and heavy',drive='hopeful, then sad',spring='hopeful, then worried',horde='urgent, dramatic, then triumphant',road='tense, sad',hide='low, suspenseful',final='slow, suspenseful, then triumphant',runs='amazed',why='surprised, revealing',end='warm, building, mid-sentence, leading into what comes next')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
if __name__=='__main__':print(len(S),'lines',sum(len(x.split()) for _,x in S),'words')
