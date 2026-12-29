"""The Light Across the Water, Episode 1: The Island With Food. Every count comes from sim.py. The last line runs straight into the first."""
REF='2-true-crime-host.wav'
S=[('light',"Every night, at the same time, a light blinks on the island across the water."),
('farm',"On this side, one hundred people live on a farm. They have fields, goats, and five months of food. What they don't have is clean water, power, or medicine."),
('rules',"So we simulated one full year. Every meal, every fever, and every infected that washes in with the tide."),
('water',"Day nine. The well is bad, and fifteen people are already sick. So they catch the rain, and push it through sand and charcoal."),
('wind',"There's no power, so a windmill does the pumping. And there's no fridge, so a smokehouse does that job."),
('tide',"Then comes the big tide. When the moon is full, the sea climbs up the beach. And the infected walk right out of it."),
('tower',"So they build a fence, and a watchtower. And from the top, they can finally see that light properly. Short. Long. Long."),
('vote',"Some of them want to answer it. Most of them think it's a trap. So they vote, and every window goes dark."),
('winter',"Then winter comes. The rain tanks freeze, the cough spreads, and in ninety days they lose thirty people."),
('boat',"Day two hundred. Thick fog. A boat comes out of it, straight for the beach. They set it on fire before it can land."),
('box',"Whoever was rowing jumps, and swims back into the dark. And a few white boxes float away."),
('spring',"Then the fields turn green again. But there are only thirty eight people left to work them."),
('book',"One day, a girl finds an old radio book in the barn. And on the last page, there's an alphabet made of dots and dashes."),
('code',"So that night, she writes down every single flash. One letter at a time."),
('msg',"Day three hundred sixty five. We have medicine. That's all it ever said. We have medicine."),
('end',"Twenty three people are left. Fifty eight died of something a hospital could treat. And the whole time,")]
SAY={}
B='warm, hushed, cinematic night-time storytelling, confident'
STY=dict(light='hushed, mysterious, gripping',rules='confident, explaining the game',tide='ominous, building',tower='curious, quiet, amazed',vote='tense, low',winter='cold, quiet, sad',boat='urgent, tense, dramatic',box='quiet, uneasy',spring='gentle, bittersweet',book='hopeful, curious',code='hushed, excited',msg='stunned, emotional, slow',end='quiet, emotional, mid-sentence, leading into what comes next')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
if __name__=='__main__':print(sum(len(x.split()) for _,x in S),'words')
