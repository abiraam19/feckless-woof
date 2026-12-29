"""The Light Across the Water, Episode 2: The Island With Power. Every count comes from light/sim.json. The last line runs straight into the first."""
REF='2-true-crime-host.wav'
S=[('light',"This island has been flashing the same three words across the water, every single night. And nobody answers."),
('works',"One hundred people live here, at the old waterworks. They have a dam, power, clean water, and a hospital. What they don't have is soil."),
('rules',"So we ran our simulation from this side. Same year, same tides, same infected. And this time, the clock is food."),
('shelf',"Day one ends with ninety four days of food on the shelf. They count every tin twice."),
('signal',"From the dam, they can see green fields on the other island. So a nurse climbs up with a lamp. Short. Long. Long."),
('fish',"While they wait, they fish. The nets bring in a little over a third of what they eat."),
('dark',"Then one night, every window on the other island goes dark. They fear the worst. And they keep flashing anyway."),
('greens',"Day seventy. Plenty of power, no soil. So they hang lamps in the turbine hall, and grow greens in trays of water."),
('ration',"Then winter shrinks the catch. By day one hundred twenty one, there's twenty five days of food left. So every plate gets cut by a third."),
('hold',"But it works. Day two hundred, and all one hundred are still alive."),
('boat',"So in thick fog, the nurse loads a boat and rows for the other side. And in every box are those three words. We have medicine."),
('fire',"They burn her boat before it can land. She swims all the way home. And that night, she lights the lamp again."),
('hunger',"By July, the shelves are empty. Before the year is out, hunger takes twenty six people. And right across the water, the farm has a full year of food."),
('answer',"Then, day three hundred sixty five. A light comes on across the water. Somebody is finally answering. We have food."),
('shared',"So we ran the year again, but this time, they answer on night one. Apart, ninety five people live. Together, one hundred seventy nine."),
('end',"We tried it a thousand times, and sharing won every single time. All it ever took was one answer. Because since the very first night,")]
SAY={}
B='warm, hushed, cinematic night-time storytelling, confident'
STY=dict(light='hushed, mysterious, gripping',rules='confident, explaining the game',signal='hopeful, curious',dark='low, uneasy, then determined',greens='bright, impressed',ration='cold, quiet, tense',hold='relieved, proud',boat='hushed, brave, building',fire='dramatic, then quiet and tender',hunger='sad, quiet, slow',answer='stunned, hopeful, emotional',shared='emotional, amazed, slow',end='warm, uplifting, mid-sentence, leading into what comes next')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
if __name__=='__main__':print(sum(len(x.split()) for _,x in S),'words')
