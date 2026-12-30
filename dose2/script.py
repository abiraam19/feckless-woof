"""One Dose a Day, Episode 2: The Spread. Every count comes from dose/sim.py (seed 321)."""
REF='2-true-crime-host.wav'
S=[('recap',"Three villages, one dose a day. And eight days in, Red hasn't lost a single person."),
('lines',"But every handshake draws a line. And by day eleven, eighteen people in Red are sick at the same time."),
('queue',"There's still only one dose. So one goes in, and seventeen go home."),
('wall',"Blue's wall is perfect. Nineteen guards stand on it, every night, and nothing gets over."),
('homes',"But behind that wall, the windows are going dark. By day fourteen, eighteen people have walked out of the gate."),
('market',"Gold spent its doses on the people who run the market. So when a line reaches them, it just stops."),
('chart',"Same day, same luck. Thirty eight people infected in Blue. Twenty eight in Red. And only nineteen in Gold."),
('argue',"It isn't easy to watch. Sick people sit outside Gold's lab, while healthy ones walk in."),
('gate',"Day thirteen. Red's gate opens for the first time. One person leaves. The next day, one more. Then three. Then eight."),
('guards',"And Red's own guards are falling sick. It started with twenty. Now it has eleven."),
('storm',"Day sixteen. The storm comes in, and so do they. Twenty five at Red. Twenty nine at Gold. Forty three at Blue."),
('breach',"All three walls break. Three people bitten in Red, four in Gold, and six in Blue."),
('cross',"Day nineteen. Red has seventy two people left. Gold has seventy three. The strange rule just took the lead."),
('dark',"And then, the lights go out. In all three labs, the people who make the dose are sick, or gone."),
('left',"There are nine nights left. No more doses. And one hundred sixty seven of them, outside the walls."),
('next',"But somewhere in these lines, one single dose changed everything. In episode three, we find it.")]
SAY={}
B='warm, cinematic night-time storytelling, confident'
STY=dict(recap='confident, gripping hook',lines='ominous, building',queue='quiet, sad',wall='proud, confident',homes='hushed, uneasy',market='curious, impressed',chart='clear, excited, revealing',argue='quiet, conflicted',gate='slow, tense, counting',guards='worried, low',storm='urgent, dramatic, tense',breach='urgent, breathless',cross='amazed, excited',dark='hushed, shocked',left='low, tense',next='hushed, teasing, building')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
if __name__=='__main__':print(sum(len(x.split()) for _,x in S),'words')
