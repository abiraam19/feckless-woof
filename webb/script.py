"""The Telescope That Couldn't Fail Once. The last line runs straight into the first."""
REF='2-true-crime-host.wav'
S=[('hook',"Three hundred and forty-four things that had to go right. If one failed, a ten billion dollar telescope could be lost."),
('why',"This is the James Webb Space Telescope. To see the first galaxies, it needed a mirror too wide for any rocket."),
('fold',"So engineers did something wild. They built it like origami, to fold up for launch, and open itself in space."),
('gold',"Eighteen mirrors, each coated in gold. Stretch the whole mirror across America, and its tallest bumps would stand just inches high."),
('test',"Then they tried to break it. They shook it, blasted it with sound, and froze it in a giant vacuum chamber."),
('launch',"On Christmas Day, 2021, it rode a rocket out of the jungle, and we saw it for the last time."),
('road',"It was heading a million miles out. Four times farther than the Moon, where no astronaut could come to fix it."),
('heat',"Webb doesn't see light the way we do. It sees heat. So to catch the faintest glow in the universe, it has to stay incredibly cold."),
('shield',"First came the sunshield. Five layers, each about as thin as a human hair, and together the size of a tennis court."),
('pins',"A hundred and seven pins had to let go. Hundreds of pulleys had to turn. Motors pulled every sheet tight."),
('cold',"The side facing the Sun is hotter than any desert. The other side drops to minus three hundred and eighty-eight degrees."),
('wings',"Then the golden wings swung into place. Two weeks after launch, the telescope was fully open."),
('align',"At first, one star showed up eighteen times. So each mirror was nudged, in steps ten thousand times thinner than a hair."),
('reveal',"And then, it opened its eyes. A patch of sky the size of a grain of sand, filled with thousands of galaxies."),
('past',"Some of that light left home over thirteen billion years ago, long before the Earth or the Sun even existed."),
('cliffs',"It showed us glowing cliffs of gas, seven light years tall, where brand new stars are being born."),
('air',"It even read the air of a giant planet circling another star, and found the signature of water."),
('end',"And every star, every galaxy, every picture it will ever send us, all came down to")]
SAY={'2021':'twenty twenty-one'}
B='intrigued, warm, upbeat, cinematic storytelling'
STY=dict(hook='hushed, gripping, cinematic',launch='thrilled, cinematic',reveal='hushed, amazed',end='awed, building, mid-sentence, leading into what comes next')
PASS=[(i,REF,STY.get(i,B),[(i,x)]) for i,x in S]
if __name__=='__main__':print(sum(len(x.split()) for _,x in S),'words')
