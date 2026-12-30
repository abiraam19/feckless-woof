"""One Dose a Day, Episode 1: Patient Zero. Every count comes from sim.py (seed 321)."""
REF='2-true-crime-host.wav'
S=[('open',"Three villages. One hundred people in each. And only one dose a day."),
('island',"They share one island, built around an old volcano. Same houses, same walls, and the same tiny lab with one light on."),
('rules',"Here's how it works. If you're infected, you look fine for two days. Then you get sick. And in about a week, you turn."),
('dose',"But once a day, each lab makes a single dose. It can cure one sick person, or protect one healthy person for good. By morning, it spoils."),
('trader',"Day one. A trader walks the ring road, through all three gates. He sells some rope, and shakes a few hands. And he's already infected."),
('web',"By sunset, he's passed it to three people in every village. We can see the lines. They can't."),
('choose',"So each village has to pick one rule, and stick to it."),
('red',"Red gives the dose to whoever is sickest. It's the kind choice. But for three days, nobody looks sick. So three doses go in the bin."),
('blue',"Blue protects its guards first. Because everyone who turns walks out of the gate, and comes back at night."),
('gold',"Gold does something strange. It counts handshakes. And its very first dose goes to a healthy baker, because she meets more people than anyone else."),
('boy',"Day five. The same boy is sick in all three villages. In Red, he gets the dose. And he lives."),
('wait',"In Blue, that dose goes to a guard. In Gold, it goes to a woman at the market. And the boy keeps waiting."),
('night',"At night, the others come down from the forest. Only eight of them, so far. And the walls hold."),
('dawn',"Day eight. Before sunrise, a gate opens in Blue, and three people walk out. Then the same three, in Gold."),
('count',"But in Red, all one hundred are still home. Red looks like a genius."),
('next',"Now look closer. One day later, thirteen people in Red are carrying it, and they feel completely fine. In episode two, the lines catch up.")]
SAY={}
B='warm, cinematic night-time storytelling, confident, slightly upbeat'
STY=dict(open='gripping, confident hook',rules='clear, explaining the game',trader='curious, then ominous',web='hushed, ominous',gold='curious, amused, intrigued',boy='gentle, hopeful',wait='quiet, uneasy',night='tense, low',dawn='quiet, sad, tense',count='impressed, upbeat',next='hushed, teasing, building')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
if __name__=='__main__':print(sum(len(x.split()) for _,x in S),'words')
